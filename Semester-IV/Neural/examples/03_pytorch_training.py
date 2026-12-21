#!/usr/bin/env python3
"""End-to-end PyTorch classifier with validation, checkpointing and reload check."""
from __future__ import annotations
import argparse
import csv
from pathlib import Path

import numpy as np
import torch
from torch import nn
from torch.utils.data import TensorDataset, DataLoader
from sklearn.datasets import make_moons
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.metrics import accuracy_score


class MoonMLP(nn.Module):
    def __init__(self, input_dim: int = 2, hidden: int = 64, classes: int = 2):
        super().__init__()
        self.net = nn.Sequential(
            nn.Linear(input_dim, hidden), nn.ReLU(),
            nn.Linear(hidden, hidden), nn.ReLU(),
            nn.Linear(hidden, classes),
        )

    def forward(self, x: torch.Tensor) -> torch.Tensor:
        return self.net(x)


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--epochs", type=int, default=80)
    ap.add_argument("--out", type=Path, default=Path("outputs/pytorch_moons"))
    ap.add_argument("--force-cpu", action="store_true")
    args = ap.parse_args()
    args.out.mkdir(parents=True, exist_ok=True)

    seed = 42
    np.random.seed(seed); torch.manual_seed(seed)
    if torch.cuda.is_available(): torch.cuda.manual_seed_all(seed)
    device = torch.device("cpu" if args.force_cpu or not torch.cuda.is_available() else "cuda")

    X, y = make_moons(n_samples=1600, noise=0.22, random_state=seed)
    X_train, X_rest, y_train, y_rest = train_test_split(X, y, test_size=0.4, stratify=y, random_state=seed)
    X_val, X_test, y_val, y_test = train_test_split(X_rest, y_rest, test_size=0.5, stratify=y_rest, random_state=seed + 1)
    scaler = StandardScaler().fit(X_train)
    X_train = scaler.transform(X_train); X_val = scaler.transform(X_val); X_test = scaler.transform(X_test)

    def ds(a, b):
        return TensorDataset(torch.tensor(a, dtype=torch.float32), torch.tensor(b, dtype=torch.long))

    generator = torch.Generator().manual_seed(seed)
    train_loader = DataLoader(ds(X_train, y_train), batch_size=64, shuffle=True, generator=generator)
    val_loader = DataLoader(ds(X_val, y_val), batch_size=256, shuffle=False)
    test_loader = DataLoader(ds(X_test, y_test), batch_size=256, shuffle=False)

    model = MoonMLP().to(device)
    optimizer = torch.optim.AdamW(model.parameters(), lr=0.01, weight_decay=1e-4)
    criterion = nn.CrossEntropyLoss()
    best_val, best_state, patience, stale = -1.0, None, 12, 0
    history = []

    for epoch in range(1, args.epochs + 1):
        model.train(); running_loss = 0.0; count = 0
        for xb, yb in train_loader:
            xb, yb = xb.to(device), yb.to(device)
            optimizer.zero_grad(set_to_none=True)
            logits = model(xb)
            loss = criterion(logits, yb)
            loss.backward()
            optimizer.step()
            running_loss += loss.item() * len(xb); count += len(xb)
        model.eval(); correct = total = 0
        with torch.inference_mode():
            for xb, yb in val_loader:
                logits = model(xb.to(device))
                correct += (logits.argmax(dim=1).cpu() == yb).sum().item(); total += len(yb)
        val_acc = correct / total
        history.append({"epoch": epoch, "train_loss": running_loss / count, "val_accuracy": val_acc})
        if val_acc > best_val:
            best_val = val_acc
            best_state = {k: v.detach().cpu().clone() for k, v in model.state_dict().items()}
            stale = 0
        else:
            stale += 1
        if stale >= patience:
            break

    assert best_state is not None
    model.load_state_dict(best_state); model.eval()
    preds, targets = [], []
    with torch.inference_mode():
        for xb, yb in test_loader:
            preds.extend(model(xb.to(device)).argmax(dim=1).cpu().tolist())
            targets.extend(yb.tolist())
    test_acc = accuracy_score(targets, preds)

    checkpoint = {
        "model_state_dict": best_state,
        "model_config": {"input_dim": 2, "hidden": 64, "classes": 2},
        "scaler_mean": scaler.mean_.tolist(),
        "scaler_scale": scaler.scale_.tolist(),
        "class_to_index": {"class_0": 0, "class_1": 1},
        "best_validation_accuracy": best_val,
        "epoch_count": len(history),
    }
    ckpt_path = args.out / "best_checkpoint.pt"
    torch.save(checkpoint, ckpt_path)

    reloaded = MoonMLP().to(device)
    loaded = torch.load(ckpt_path, map_location=device, weights_only=True)
    reloaded.load_state_dict(loaded["model_state_dict"]); reloaded.eval()
    test_batch = torch.tensor(X_test[:16], dtype=torch.float32, device=device)
    with torch.inference_mode():
        before = model(test_batch); after = reloaded(test_batch)
    reload_max_abs_error = (before - after).abs().max().item()
    assert reload_max_abs_error < 1e-7

    with (args.out / "history.csv").open("w", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=history[0].keys())
        writer.writeheader(); writer.writerows(history)
    print(f"torch={torch.__version__} device={device} epochs={len(history)}")
    print(f"best_val_accuracy={best_val:.4f} test_accuracy={test_acc:.4f}")
    print(f"checkpoint={ckpt_path} reload_max_abs_error={reload_max_abs_error:.3e}")
    assert test_acc > 0.90
    print("Assertions: PASS")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
