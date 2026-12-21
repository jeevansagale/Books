#!/usr/bin/env python3
"""A small CNN trained on sklearn's offline 8x8 digits dataset."""
from __future__ import annotations
import argparse
import csv
from pathlib import Path

import numpy as np
import torch
from torch import nn
from torch.utils.data import TensorDataset, DataLoader
from sklearn.datasets import load_digits
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score


class DigitsCNN(nn.Module):
    def __init__(self):
        super().__init__()
        self.features = nn.Sequential(
            nn.Conv2d(1, 16, kernel_size=3, padding=1), nn.ReLU(), nn.MaxPool2d(2),
            nn.Conv2d(16, 32, kernel_size=3, padding=1), nn.ReLU(), nn.MaxPool2d(2),
        )
        self.classifier = nn.Sequential(nn.Flatten(), nn.Linear(32 * 2 * 2, 10))

    def forward(self, x):
        return self.classifier(self.features(x))


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--epochs", type=int, default=24)
    ap.add_argument("--out", type=Path, default=Path("outputs/cnn_digits"))
    args = ap.parse_args(); args.out.mkdir(parents=True, exist_ok=True)
    np.random.seed(42); torch.manual_seed(42)
    device = torch.device("cuda" if torch.cuda.is_available() else "cpu")
    ds = load_digits()
    X = (ds.images[:, None, :, :] / 16.0).astype(np.float32)
    y = ds.target.astype(np.int64)
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, stratify=y, random_state=42)
    train_loader = DataLoader(TensorDataset(torch.tensor(X_train), torch.tensor(y_train)), batch_size=64, shuffle=True)
    test_loader = DataLoader(TensorDataset(torch.tensor(X_test), torch.tensor(y_test)), batch_size=256, shuffle=False)

    model = DigitsCNN().to(device)
    sample = torch.zeros((2, 1, 8, 8), device=device)
    with torch.inference_mode():
        s1 = model.features[0](sample)
        s2 = model.features[2](model.features[1](s1))
        output = model(sample)
    shape_trace = [tuple(sample.shape), tuple(s1.shape), tuple(s2.shape), tuple(output.shape)]
    assert shape_trace == [(2, 1, 8, 8), (2, 16, 8, 8), (2, 16, 4, 4), (2, 10)]

    optimizer = torch.optim.Adam(model.parameters(), lr=1e-3, weight_decay=1e-4)
    loss_fn = nn.CrossEntropyLoss()
    history = []
    for epoch in range(1, args.epochs + 1):
        model.train(); total_loss = 0.0; total = 0
        for xb, yb in train_loader:
            xb, yb = xb.to(device), yb.to(device)
            optimizer.zero_grad(set_to_none=True)
            loss = loss_fn(model(xb), yb)
            loss.backward(); optimizer.step()
            total_loss += loss.item() * len(xb); total += len(xb)
        model.eval(); pred, true = [], []
        with torch.inference_mode():
            for xb, yb in test_loader:
                pred.extend(model(xb.to(device)).argmax(1).cpu().tolist()); true.extend(yb.tolist())
        acc = accuracy_score(true, pred)
        history.append({"epoch": epoch, "train_loss": total_loss / total, "val_accuracy": acc})
    test_accuracy = history[-1]["val_accuracy"]
    with (args.out / "history.csv").open("w", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=history[0].keys())
        writer.writeheader(); writer.writerows(history)
    torch.save({"state_dict": model.state_dict(), "input_shape": [1, 8, 8]}, args.out / "cnn_digits.pt")
    print(f"device={device} samples={len(X)} train={len(X_train)} test={len(X_test)}")
    print(f"shape_trace={shape_trace}")
    print(f"final_test_accuracy={test_accuracy:.4f} epochs={args.epochs}")
    assert test_accuracy > 0.85
    print("Assertions: PASS")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
