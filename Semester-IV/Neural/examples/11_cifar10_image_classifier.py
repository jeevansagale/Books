#!/usr/bin/env python3
"""CIFAR-10 CNN training template with train-only augmentation and validation selection.

Downloads CIFAR-10 only when --download is passed. This template was not executed
in the offline handbook build environment.
"""
from __future__ import annotations
import argparse
from pathlib import Path

import torch
from torch import nn
from torch.utils.data import DataLoader, Subset
from torchvision import datasets, transforms


class SmallCIFARNet(nn.Module):
    def __init__(self, classes=10):
        super().__init__()
        self.features = nn.Sequential(
            nn.Conv2d(3, 64, 3, padding=1), nn.BatchNorm2d(64), nn.ReLU(),
            nn.Conv2d(64, 64, 3, padding=1), nn.ReLU(), nn.MaxPool2d(2),
            nn.Conv2d(64, 128, 3, padding=1), nn.BatchNorm2d(128), nn.ReLU(),
            nn.Conv2d(128, 128, 3, padding=1), nn.ReLU(), nn.MaxPool2d(2),
            nn.Conv2d(128, 256, 3, padding=1), nn.BatchNorm2d(256), nn.ReLU(),
            nn.AdaptiveAvgPool2d(1),
        )
        self.head = nn.Linear(256, classes)
    def forward(self, x): return self.head(self.features(x).flatten(1))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--download", action="store_true")
    ap.add_argument("--data", type=Path, default=Path("data/cifar10"))
    ap.add_argument("--epochs", type=int, default=12)
    ap.add_argument("--out", type=Path, default=Path("outputs/cifar10"))
    args = ap.parse_args(); args.out.mkdir(parents=True, exist_ok=True)
    if not args.download and not (args.data / "cifar-10-batches-py").exists():
        raise SystemExit("CIFAR-10 cache not found. Re-run with --download after reviewing dataset terms.")

    mean, std = (0.4914, 0.4822, 0.4465), (0.2470, 0.2435, 0.2616)
    train_tf = transforms.Compose([
        transforms.RandomCrop(32, padding=4), transforms.RandomHorizontalFlip(),
        transforms.ToTensor(), transforms.Normalize(mean, std),
    ])
    eval_tf = transforms.Compose([transforms.ToTensor(), transforms.Normalize(mean, std)])
    base_train = datasets.CIFAR10(args.data, train=True, download=args.download, transform=train_tf)
    eval_train = datasets.CIFAR10(args.data, train=True, download=args.download, transform=eval_tf)
    test_set = datasets.CIFAR10(args.data, train=False, download=args.download, transform=eval_tf)
    generator = torch.Generator().manual_seed(42)
    permutation = torch.randperm(len(base_train), generator=generator).tolist()
    val_ids, train_ids = permutation[:5000], permutation[5000:]
    train_set = Subset(base_train, train_ids)
    val_set = Subset(eval_train, val_ids)
    train_loader = DataLoader(train_set, batch_size=128, shuffle=True, num_workers=2, pin_memory=True)
    val_loader = DataLoader(val_set, batch_size=256, shuffle=False, num_workers=2)
    test_loader = DataLoader(test_set, batch_size=256, shuffle=False, num_workers=2)

    device = torch.device("cuda" if torch.cuda.is_available() else "cpu")
    model = SmallCIFARNet().to(device)
    opt = torch.optim.AdamW(model.parameters(), lr=1e-3, weight_decay=1e-4)
    loss_fn = nn.CrossEntropyLoss()
    best_acc, best_state = -1.0, None
    for epoch in range(1, args.epochs + 1):
        model.train()
        for xb, yb in train_loader:
            xb, yb = xb.to(device, non_blocking=True), yb.to(device, non_blocking=True)
            opt.zero_grad(set_to_none=True); loss = loss_fn(model(xb), yb); loss.backward(); opt.step()
        model.eval(); correct = total = 0
        with torch.inference_mode():
            for xb, yb in val_loader:
                pred = model(xb.to(device)).argmax(1).cpu()
                correct += (pred == yb).sum().item(); total += len(yb)
        val_acc = correct / total
        print(f"epoch={epoch:02d} val_accuracy={val_acc:.4f}")
        if val_acc > best_acc:
            best_acc = val_acc
            best_state = {k: v.detach().cpu().clone() for k, v in model.state_dict().items()}
    assert best_state is not None
    model.load_state_dict(best_state); model.eval()
    correct = total = 0
    with torch.inference_mode():
        for xb, yb in test_loader:
            pred = model(xb.to(device)).argmax(1).cpu()
            correct += (pred == yb).sum().item(); total += len(yb)
    torch.save({"state_dict": best_state, "class_to_idx": test_set.class_to_idx}, args.out / "best_cifar10.pt")
    print(f"best_validation_accuracy={best_acc:.4f} test_accuracy={correct / total:.4f}")


if __name__ == "__main__": main()
