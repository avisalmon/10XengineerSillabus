"""Build the classroom model that runs inside lessons/lesson-07-slides.html.

1. Generate a small TinyStories-like corpus from a story grammar. It is synthetic on purpose: small
   enough for a tiny model to learn in about a minute on a CPU, and full of the regularities that
   attention has to resolve (pronouns that agree with their subject, feelings that cause actions,
   names and toys that recur).
2. Train a word-level GPT: 2 layers, 4 heads, width 64, context 64, about 114,000 parameters.
3. Export the weights, the loss curve, sampled text at checkpoints and a 2D projection of the
   embeddings, and write them into the slides as window.TINY.

Run from the repository root:  python tools/lesson07_tiny_model.py   (needs torch and numpy)
The slides' JavaScript forward pass must match the Block and GPT classes below.
"""
import base64
import json
import math
import os
import re
import time
import random

import numpy as np
import torch
import torch.nn as nn
import torch.nn.functional as F

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SLIDES = os.path.join(ROOT, "lessons", "lesson-07-slides.html")

import random

R = random.Random(7)

NAMED = [  # (name, kind, pronoun)
    ("lily", "girl", "she"), ("mia", "girl", "she"), ("sara", "girl", "she"), ("anna", "girl", "she"),
    ("tom", "boy", "he"), ("ben", "boy", "he"), ("sam", "boy", "he"), ("max", "boy", "he"),
]
ANIMALS = ["dog", "cat", "bird", "bunny", "duck", "frog", "fox", "bear"]
ADJ = ["little", "small", "big", "happy", "kind", "brave", "funny", "shy"]
COLORS = ["red", "blue", "green", "yellow", "pink", "white"]
TOYS = ["ball", "kite", "car", "doll", "hat", "box", "boat", "book"]
PLACES = ["park", "garden", "forest", "house", "yard", "beach", "farm", "school"]
FOODS = ["apple", "cake", "cookie", "carrot", "banana", "sandwich"]
FRIENDS = ["mom", "dad", "friend", "teacher", "grandma"]
LIKE = ["play", "run", "jump", "sing", "dance", "swim"]

FEEL = {  # feeling -> (reason clauses, consequence verb phrases)
    "tired": (["played all day", "ran for a long time", "walked very far"],
              ["went to sleep", "took a nap", "went to bed"]),
    "hungry": (["did not eat all morning", "played for a long time", "smelled the food"],
               ["ate a {food}", "asked for a {food}", "had a big {food}"]),
    "sad": (["lost the {toy}", "could not find the {toy}", "broke the {toy}"],
            ["cried", "went to {friend}", "sat alone"]),
    "happy": (["found the {toy}", "got a new {toy}", "won the game"],
              ["smiled", "laughed", "jumped up and down"]),
    "scared": (["heard a loud noise", "saw a big shadow", "was alone in the dark"],
               ["ran to {friend}", "hid under the bed", "called for {friend}"]),
}


def fill(s, ctx):
    return s.format(**ctx)


def story():
    if R.random() < 0.5:
        name, kind, pro = R.choice(NAMED)
        intro = f"once upon a time , there was a {R.choice(ADJ)} {kind} named {name} ."
        ref = name
        subj = lambda: name if R.random() < 0.6 else pro
        poss = "her" if pro == "she" else "his"
    else:
        animal = R.choice(ANIMALS)
        intro = f"once upon a time , there was a {R.choice(ADJ)} {animal} ."
        ref = f"the {animal}"
        pro = "it"
        subj = lambda: ref if R.random() < 0.6 else "it"
        poss = "its"
    ctx = {"toy": R.choice(TOYS), "food": R.choice(FOODS), "friend": R.choice(FRIENDS),
           "place": R.choice(PLACES), "color": R.choice(COLORS)}
    out = [intro]
    out.append(f"{ref} liked to {R.choice(LIKE)} in the {ctx['place']} .")
    out.append(fill(f"one day , {ref} found a {{color}} {{toy}} .", ctx))
    if R.random() < 0.7:
        out.append(fill(f"{subj()} played with the {{toy}} in the {{place}} .", ctx))
    if R.random() < 0.4:
        out.append(fill(f"{subj()} showed the {{toy}} to {poss} {{friend}} .", ctx))
    for _ in range(R.randint(1, 3)):
        feel = R.choice(list(FEEL))
        reasons, results = FEEL[feel]
        ctx["toy"] = ctx["toy"]  # keep the same toy through the story
        ctx["food"] = R.choice(FOODS)
        ctx["friend"] = R.choice(FRIENDS)
        r = fill(R.choice(reasons), ctx)
        c = fill(R.choice(results), ctx)
        form = R.random()
        if form < 0.45:
            out.append(f"{ref} was {feel} , so {pro} {c} .")
        elif form < 0.8:
            out.append(f"{subj()} {r} . {ref} was very {feel} , so {pro} {c} .")
        else:
            out.append(f"{ref} {r} , so {pro} was {feel} . then {pro} {c} .")
    out.append(R.choice(["the end .", f"{ref} was happy again . the end .",
                         f"after that , {ref} smiled . the end ."]))
    return " ".join(out)




def build_corpus(n=40000):
    return [story().replace(" a apple", " an apple") for _ in range(n)]


def main():
    torch.manual_seed(0); random.seed(0)
    torch.set_num_threads(2)
    text = build_corpus()
    words = sorted(set(w for line in text for w in line.split()))
    vocab = ["<eos>"] + words
    stoi = {w: i for i, w in enumerate(vocab)}
    ids = []
    for line in text:
        if line.strip():
            ids += [stoi[w] for w in line.split()] + [0]
    data = torch.tensor(ids)
    n = int(len(data) * 0.95)
    train, val = data[:n], data[n:]
    V, T, D, H, L = len(vocab), 64, 64, 4, 2
    print("vocab", V, "tokens", len(data))


    class Block(nn.Module):
        def __init__(s):
            super().__init__()
            s.ln1 = nn.LayerNorm(D); s.qkv = nn.Linear(D, 3 * D); s.proj = nn.Linear(D, D)
            s.ln2 = nn.LayerNorm(D); s.fc = nn.Linear(D, 4 * D); s.out = nn.Linear(4 * D, D)

        def forward(s, x, ret=False):
            B, t, _ = x.shape
            q, k, v = s.qkv(s.ln1(x)).split(D, dim=2)
            q, k, v = [z.view(B, t, H, D // H).transpose(1, 2) for z in (q, k, v)]
            att = (q @ k.transpose(-2, -1)) / math.sqrt(D // H)
            att = att.masked_fill(torch.triu(torch.ones(t, t, dtype=torch.bool), 1), float("-inf"))
            att = att.softmax(-1)
            y = (att @ v).transpose(1, 2).reshape(B, t, D)
            x = x + s.proj(y)
            x = x + s.out(F.gelu(s.fc(s.ln2(x)), approximate="tanh"))
            return (x, att) if ret else x


    class GPT(nn.Module):
        def __init__(s):
            super().__init__()
            s.tok = nn.Embedding(V, D); s.pos = nn.Embedding(T, D)
            s.blocks = nn.ModuleList([Block() for _ in range(L)]); s.lnf = nn.LayerNorm(D)

        def forward(s, idx):
            x = s.tok(idx) + s.pos(torch.arange(idx.shape[1]))
            for b in s.blocks: x = b(x)
            return s.lnf(x) @ s.tok.weight.T  # tied output


    m = GPT()
    for name, p in m.named_parameters():
        if p.dim() == 2: nn.init.normal_(p, 0, 0.02)
        elif "ln" not in name: nn.init.zeros_(p)
    print("params", sum(p.numel() for p in m.parameters()))
    opt = torch.optim.AdamW(m.parameters(), lr=3e-3, weight_decay=0.01)


    def batch(src, B=32):
        ix = torch.randint(len(src) - T - 1, (B,))
        return torch.stack([src[i:i + T] for i in ix]), torch.stack([src[i + 1:i + T + 1] for i in ix])


    @torch.no_grad()
    def sample(prompt, n=40, temp=0.8):
        m.eval()
        idx = torch.tensor([[stoi[w] for w in prompt.split()]])
        for _ in range(n):
            lo = m(idx[:, -T:])[0, -1] / temp
            nx = torch.multinomial(lo.softmax(-1), 1)
            if nx.item() == 0: break
            idx = torch.cat([idx, nx[None]], 1)
        m.train()
        return " ".join(vocab[i] for i in idx[0].tolist())


    PROMPT = "once upon a time , there was a little dog ."
    checkpoints, curve = [], []
    steps = 4000
    torch.manual_seed(1)
    checkpoints.append({"step": 0, "text": sample(PROMPT)})
    t0 = time.time()
    for step in range(1, steps + 1):
        lr = 3e-3 * min(1, step / 100) * (0.1 + 0.9 * 0.5 * (1 + math.cos(math.pi * step / steps)))
        for g in opt.param_groups: g["lr"] = lr
        x, y = batch(train)
        loss = F.cross_entropy(m(x).view(-1, V), y.view(-1))
        opt.zero_grad(); loss.backward(); opt.step()
        if step % 25 == 0 or step < 25:
            curve.append([step, round(loss.item(), 4)])
        if step in (50, 150, 300, 600, 1200, 2000, 4000):
            torch.manual_seed(step)
            checkpoints.append({"step": step, "loss": round(loss.item(), 3), "text": sample(PROMPT)})
            print(step, round(loss.item(), 3), round(time.time() - t0), checkpoints[-1]["text"][:160])

    with torch.no_grad():
        x, y = batch(val, 256)
        print("val loss", F.cross_entropy(m(x).view(-1, V), y.view(-1)).item())


    sd = {k: v.detach() for k, v in m.state_dict().items()}
    meta = {"vocab": vocab, "checkpoints": checkpoints, "curve": curve, "cfg": [V, T, D, H, L]}
    order = list(sd.keys())
    blob = np.concatenate([sd[k].numpy().astype(np.float32).ravel() for k in order])
    meta["tensors"] = [[k, list(sd[k].shape)] for k in order]
    meta["weights"] = base64.b64encode(blob.tobytes()).decode()
    groups = {"animal": ["dog", "cat", "bird", "bunny", "duck", "frog", "fox", "bear"], "color": ["red", "blue", "green", "yellow", "pink", "white"],
              "toy": ["ball", "kite", "car", "doll", "hat", "boat", "book"], "place": ["park", "garden", "forest", "beach", "farm", "school"],
              "food": ["apple", "cake", "cookie", "carrot", "banana", "sandwich"], "name": ["lily", "mia", "sara", "anna", "tom", "ben", "sam", "max"],
              "feeling": ["tired", "hungry", "sad", "happy", "scared"]}
    E = sd["tok.weight"].numpy()
    items = [(w, g) for g, l in groups.items() for w in l]
    X = np.stack([E[vocab.index(w)] for w, _ in items]); X = X - X.mean(0)
    _, _, Vt = np.linalg.svd(X, full_matrices=False); P = X @ Vt[:2].T
    meta["pca"] = [[w, g, round(float(P[i, 0]), 3), round(float(P[i, 1]), 3)] for i, (w, g) in enumerate(items)]
    html = open(SLIDES, encoding="utf-8").read()
    html, n = re.subn(r"window\.TINY = .*?;\n", lambda _: "window.TINY = " + json.dumps(meta, separators=(",", ":")) + ";\n", html, count=1, flags=re.S)
    assert n == 1, "window.TINY not found in the slides"
    open(SLIDES, "w", encoding="utf-8").write(html)
    print("wrote", SLIDES)


if __name__ == "__main__":
    main()
