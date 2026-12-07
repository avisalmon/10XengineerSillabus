"""Lesson 6: a complete neural network for handwritten digits in about 40 lines.

Run:  python lesson-06-mnist.py            (trains for two epochs on the CPU)
      python lesson-06-mnist.py --export weights.json   (also saves the weights
      for the in-browser demo in lesson-06-slides.html)

The MNIST dataset is downloaded on first run (about 11 MB).
"""
import sys, json, base64
import torch
import torch.nn as nn
from torch.utils.data import DataLoader
from torchvision import datasets, transforms

# 1. Data: 60,000 training images and 10,000 test images, each 28x28 grey pixels
to_tensor = transforms.ToTensor()
train_set = datasets.MNIST("data", train=True, download=True, transform=to_tensor)
test_set = datasets.MNIST("data", train=False, download=True, transform=to_tensor)
train_loader = DataLoader(train_set, batch_size=64, shuffle=True)
test_loader = DataLoader(test_set, batch_size=1000)

# 2. Model: 784 inputs -> 32 hidden neurons -> 10 outputs (one per digit)
class Net(nn.Module):
    def __init__(self):
        super().__init__()
        self.hidden = nn.Linear(28 * 28, 32)
        self.output = nn.Linear(32, 10)

    def forward(self, x):
        x = x.view(-1, 28 * 28)          # flatten the image into 784 numbers
        x = torch.relu(self.hidden(x))   # weighted sum, then activation
        return self.output(x)            # 10 scores, one per digit

model = Net()
loss_fn = nn.CrossEntropyLoss()
optimizer = torch.optim.SGD(model.parameters(), lr=0.05, momentum=0.9)

# 3. Training loop: show examples, measure the loss, step downhill
for epoch in range(2):
    for images, labels in train_loader:
        scores = model(images)           # forward pass
        loss = loss_fn(scores, labels)   # how wrong were we?
        optimizer.zero_grad()
        loss.backward()                  # gradient of the loss for every weight
        optimizer.step()                 # one step of gradient descent
    print(f"epoch {epoch + 1}: last batch loss {loss.item():.3f}")

# 4. Evaluation: predict on images the model has never seen
correct = 0
with torch.no_grad():
    for images, labels in test_loader:
        predicted = model(images).argmax(dim=1)
        correct += (predicted == labels).sum().item()
print(f"test accuracy: {100 * correct / len(test_set):.1f}%")

# Optional: export the weights as 8-bit integers for the slide deck demo
if "--export" in sys.argv:
    out = {}
    for name, tensor in model.state_dict().items():
        values = tensor.flatten()
        scale = values.abs().max().item() / 127
        ints = torch.round(values / scale).to(torch.int8)
        out[name] = {"shape": list(tensor.shape), "scale": scale,
                     "data": base64.b64encode(ints.numpy().tobytes()).decode()}
    # also one example test image per digit, so the demo works without drawing
    out["samples"] = []
    for digit in range(10):
        i = next(i for i, (_, y) in enumerate(test_set) if y == digit)
        pixels = (test_set[i][0] * 255).to(torch.uint8).flatten().numpy().tobytes()
        out["samples"].append(base64.b64encode(pixels).decode())
    path = sys.argv[sys.argv.index("--export") + 1]
    json.dump(out, open(path, "w"))
    print(f"weights written to {path}")
