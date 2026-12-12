"""Lesson 7 lab: train a small GPT-style transformer on TinyStories.

The model is the one from the lecture slides, line for line: token and position embeddings,
a stack of pre-norm transformer blocks (causal multi-head attention and a feed-forward network,
each added to the residual stream), a final layer norm, and an output layer that reuses the
embedding table.

Requirements:
    pip install torch tokenizers

Typical use:
    python lesson-07-tinygpt.py                       # download, train with defaults, sample
    python lesson-07-tinygpt.py --layers 2 --width 64 # a smaller model, for comparison
    python lesson-07-tinygpt.py --sample "Once upon a time, there was a cat"
    python lesson-07-tinygpt.py --attention "The dog was tired, so it" --layer 0 --head 1

On a laptop CPU the default settings take roughly 20 to 40 minutes. With a GPU, a few minutes.
"""
import argparse
import math
import os
import time
import urllib.request

import torch
import torch.nn as nn
import torch.nn.functional as F

URL = "https://huggingface.co/datasets/roneneldan/TinyStories/resolve/main/TinyStories-valid.txt"
EOS = "<|endoftext|>"


# ---------------------------------------------------------------------------------------------
# Data and tokenizer
# ---------------------------------------------------------------------------------------------

def get_text(path):
    """Return the training text. Downloads the TinyStories validation split (about 19 MB,
    roughly 22,000 stories) if no file is given. It is small enough to train on a laptop."""
    if path is None:
        path = "TinyStories-valid.txt"
        if not os.path.exists(path):
            print("downloading", URL)
            urllib.request.urlretrieve(URL, path)
    with open(path, encoding="utf-8") as f:
        return f.read()


def get_tokenizer(text, vocab_size, path):
    """Train a byte-level BPE tokenizer on the text (Lecture 8 explains how BPE works),
    or load it if it was trained before."""
    from tokenizers import Tokenizer, models, pre_tokenizers, decoders, trainers
    if os.path.exists(path):
        return Tokenizer.from_file(path)
    tok = Tokenizer(models.BPE())
    tok.pre_tokenizer = pre_tokenizers.ByteLevel(add_prefix_space=False)
    tok.decoder = decoders.ByteLevel()
    trainer = trainers.BpeTrainer(vocab_size=vocab_size, special_tokens=[EOS],
                                  initial_alphabet=pre_tokenizers.ByteLevel.alphabet())
    tok.train_from_iterator(text.split(EOS), trainer)
    tok.save(path)
    return tok


def encode_corpus(text, tok):
    eos = tok.token_to_id(EOS)
    ids = []
    stories = [s.strip() for s in text.split(EOS) if s.strip()]
    for enc in tok.encode_batch(stories):
        ids.extend(enc.ids)
        ids.append(eos)
    return torch.tensor(ids, dtype=torch.long)


# ---------------------------------------------------------------------------------------------
# The model
# ---------------------------------------------------------------------------------------------

class Block(nn.Module):
    """One transformer block: x = x + attention(ln(x)); x = x + mlp(ln(x))."""

    def __init__(self, d, heads):
        super().__init__()
        self.d, self.h = d, heads
        self.ln1 = nn.LayerNorm(d)
        self.qkv = nn.Linear(d, 3 * d)      # W_Q, W_K and W_V in one matrix
        self.proj = nn.Linear(d, d)         # joins the heads back together
        self.ln2 = nn.LayerNorm(d)
        self.fc = nn.Linear(d, 4 * d)       # feed-forward: widen
        self.out = nn.Linear(4 * d, d)      # feed-forward: narrow back

    def forward(self, x, return_attention=False):
        B, T, d = x.shape
        q, k, v = self.qkv(self.ln1(x)).split(d, dim=2)                          # Q, K, V
        q, k, v = [z.view(B, T, self.h, d // self.h).transpose(1, 2) for z in (q, k, v)]  # heads
        att = (q @ k.transpose(-2, -1)) / math.sqrt(d // self.h)                 # scores, scaled
        future = torch.triu(torch.ones(T, T, dtype=torch.bool, device=x.device), 1)
        att = att.masked_fill(future, float("-inf"))                             # causal mask
        att = att.softmax(dim=-1)                                                # weights
        y = (att @ v).transpose(1, 2).reshape(B, T, d)                           # weighted sum
        x = x + self.proj(y)                                                     # residual
        x = x + self.out(F.gelu(self.fc(self.ln2(x)), approximate="tanh"))       # residual
        return (x, att) if return_attention else x


class GPT(nn.Module):
    def __init__(self, vocab, context, d, heads, layers):
        super().__init__()
        self.context = context
        self.tok = nn.Embedding(vocab, d)
        self.pos = nn.Embedding(context, d)
        self.blocks = nn.ModuleList([Block(d, heads) for _ in range(layers)])
        self.lnf = nn.LayerNorm(d)
        for name, p in self.named_parameters():
            if p.dim() == 2:
                nn.init.normal_(p, 0.0, 0.02)
            elif "ln" not in name:
                nn.init.zeros_(p)

    def forward(self, idx, return_attention=False):
        T = idx.shape[1]
        x = self.tok(idx) + self.pos(torch.arange(T, device=idx.device))   # embedding + position
        maps = []
        for b in self.blocks:
            if return_attention:
                x, a = b(x, True)
                maps.append(a)
            else:
                x = b(x)
        logits = self.lnf(x) @ self.tok.weight.T                           # score every token
        return (logits, maps) if return_attention else logits

    @torch.no_grad()
    def generate(self, idx, n, temperature=0.8, top_k=40, eos=None):
        for _ in range(n):
            logits = self(idx[:, -self.context:])[:, -1, :] / max(temperature, 1e-5)
            if top_k:
                kth = torch.topk(logits, top_k).values[:, -1:]
                logits[logits < kth] = float("-inf")
            nxt = torch.multinomial(logits.softmax(-1), 1)
            idx = torch.cat([idx, nxt], dim=1)
            if eos is not None and nxt.item() == eos:
                break
        return idx


# ---------------------------------------------------------------------------------------------
# Training
# ---------------------------------------------------------------------------------------------

def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--data", help="text file with stories separated by " + EOS)
    ap.add_argument("--vocab", type=int, default=4096)
    ap.add_argument("--layers", type=int, default=4)
    ap.add_argument("--width", type=int, default=128)
    ap.add_argument("--heads", type=int, default=4)
    ap.add_argument("--context", type=int, default=128)
    ap.add_argument("--batch", type=int, default=32)
    ap.add_argument("--steps", type=int, default=3000)
    ap.add_argument("--lr", type=float, default=3e-3)
    ap.add_argument("--out", default="tinygpt")
    ap.add_argument("--sample", help="only load the trained model and continue this prompt")
    ap.add_argument("--attention", help="only load the model and print attention for this text")
    ap.add_argument("--layer", type=int, default=0)
    ap.add_argument("--head", type=int, default=0)
    args = ap.parse_args()

    torch.manual_seed(0)
    device = "cuda" if torch.cuda.is_available() else "mps" if torch.backends.mps.is_available() else "cpu"
    os.makedirs(args.out, exist_ok=True)
    tok_path, model_path = os.path.join(args.out, "tokenizer.json"), os.path.join(args.out, "model.pt")

    if args.sample or args.attention:
        from tokenizers import Tokenizer
        tok = Tokenizer.from_file(tok_path)
        ck = torch.load(model_path, map_location=device)
        model = GPT(**ck["config"]).to(device)
        model.load_state_dict(ck["weights"])
        model.eval()
        if args.sample:
            idx = torch.tensor([tok.encode(args.sample).ids], device=device)
            out = model.generate(idx, 200, eos=tok.token_to_id(EOS))
            print(tok.decode(out[0].tolist()))
        else:
            enc = tok.encode(args.attention)
            _, maps = model(torch.tensor([enc.ids], device=device), return_attention=True)
            att = maps[args.layer][0, args.head]
            words = [tok.decode([i]) for i in enc.ids]
            print(f"layer {args.layer}, head {args.head}: where each token looks (top 3)")
            for i, w in enumerate(words):
                top = att[i, : i + 1].topk(min(3, i + 1))
                print(f"{w!r:>14} -> " + ", ".join(f"{words[j]!r} {p:.0%}" for p, j in zip(top.values.tolist(), top.indices.tolist())))
        return

    text = get_text(args.data)
    tok = get_tokenizer(text, args.vocab, tok_path)
    data = encode_corpus(text, tok)
    split = int(0.95 * len(data))
    train, val = data[:split], data[split:]
    eos = tok.token_to_id(EOS)
    print(f"{len(data):,} tokens, vocabulary {tok.get_vocab_size():,}, device {device}")

    config = dict(vocab=tok.get_vocab_size(), context=args.context, d=args.width, heads=args.heads, layers=args.layers)
    model = GPT(**config).to(device)
    print(f"{sum(p.numel() for p in model.parameters()):,} parameters")
    opt = torch.optim.AdamW(model.parameters(), lr=args.lr, weight_decay=0.01)

    def batch(src):
        ix = torch.randint(len(src) - args.context - 1, (args.batch,))
        x = torch.stack([src[i: i + args.context] for i in ix])
        y = torch.stack([src[i + 1: i + args.context + 1] for i in ix])   # the next token is the label
        return x.to(device), y.to(device)

    def sample(prompt="Once upon a time"):
        model.eval()
        idx = torch.tensor([tok.encode(prompt).ids], device=device)
        out = tok.decode(model.generate(idx, 80, eos=eos)[0].tolist())
        model.train()
        return out.replace("\n", " ")

    @torch.no_grad()
    def val_loss():
        model.eval()
        losses = [F.cross_entropy(model(x).flatten(0, 1), y.flatten()).item() for x, y in (batch(val) for _ in range(20))]
        model.train()
        return sum(losses) / len(losses)

    print(f"step 0, loss should start near log(vocab) = {math.log(config['vocab']):.2f}")
    t0 = time.time()
    for step in range(1, args.steps + 1):
        warm = min(1.0, step / 100)                                     # short warm-up
        decay = 0.1 + 0.9 * 0.5 * (1 + math.cos(math.pi * step / args.steps))
        for g in opt.param_groups:
            g["lr"] = args.lr * warm * decay
        x, y = batch(train)
        loss = F.cross_entropy(model(x).flatten(0, 1), y.flatten())    # cross-entropy, as in lesson 6
        opt.zero_grad(set_to_none=True)
        loss.backward()
        torch.nn.utils.clip_grad_norm_(model.parameters(), 1.0)
        opt.step()
        if step % 100 == 0:
            print(f"step {step:5d}  train loss {loss.item():.3f}  {time.time() - t0:6.0f}s")
        if step % 500 == 0 or step == args.steps:
            print(f"   val loss {val_loss():.3f}\n   sample: {sample()}")
            torch.save({"config": config, "weights": model.state_dict()}, model_path)
    print("saved", model_path)


if __name__ == "__main__":
    main()
