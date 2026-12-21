#!/usr/bin/env python3
"""Two-layer MLP written with NumPy; supports offline sklearn digits and optional MNIST."""
from __future__ import annotations
import argparse
import csv
from pathlib import Path

import numpy as np
from sklearn.datasets import load_digits, fetch_openml
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score


def softmax(z: np.ndarray) -> np.ndarray:
    shifted = z - z.max(axis=1, keepdims=True)
    exp = np.exp(shifted)
    return exp / exp.sum(axis=1, keepdims=True)


def one_hot(y: np.ndarray, classes: int) -> np.ndarray:
    out = np.zeros((len(y), classes), dtype=np.float64)
    out[np.arange(len(y)), y.astype(int)] = 1.0
    return out


def init_params(input_dim: int, hidden: int, classes: int, rng: np.random.Generator):
    return {
        "W1": rng.normal(0.0, np.sqrt(2.0 / input_dim), size=(input_dim, hidden)),
        "b1": np.zeros((1, hidden)),
        "W2": rng.normal(0.0, np.sqrt(2.0 / hidden), size=(hidden, classes)),
        "b2": np.zeros((1, classes)),
    }


def forward(X: np.ndarray, p: dict[str, np.ndarray]):
    Z1 = X @ p["W1"] + p["b1"]
    A1 = np.maximum(Z1, 0.0)
    Z2 = A1 @ p["W2"] + p["b2"]
    P = softmax(Z2)
    return Z1, A1, Z2, P


def loss_and_grads(X: np.ndarray, y: np.ndarray, p: dict[str, np.ndarray]):
    Z1, A1, Z2, P = forward(X, p)
    Y = one_hot(y, P.shape[1])
    B = len(X)
    loss = -np.log(np.clip(P[np.arange(B), y], 1e-12, 1.0)).mean()
    dZ2 = (P - Y) / B
    dW2 = A1.T @ dZ2
    db2 = dZ2.sum(axis=0, keepdims=True)
    dA1 = dZ2 @ p["W2"].T
    dZ1 = dA1 * (Z1 > 0.0)
    dW1 = X.T @ dZ1
    db1 = dZ1.sum(axis=0, keepdims=True)
    return float(loss), {"W1": dW1, "b1": db1, "W2": dW2, "b2": db2}


def gradient_check() -> float:
    rng = np.random.default_rng(4)
    X = rng.normal(size=(5, 4))
    y = np.array([0, 1, 2, 1, 0])
    p = init_params(4, 6, 3, rng)
    # Keep ReLU away from zero to avoid checking a nondifferentiable point.
    p["b1"] += 0.4
    _, grads = loss_and_grads(X, y, p)
    eps = 1e-5
    worst = 0.0
    for key, index in [("W1", (0, 0)), ("W1", (2, 3)), ("b1", (0, 2)), ("W2", (1, 1)), ("b2", (0, 0))]:
        original = p[key][index]
        p[key][index] = original + eps
        plus = loss_and_grads(X, y, p)[0]
        p[key][index] = original - eps
        minus = loss_and_grads(X, y, p)[0]
        p[key][index] = original
        numeric = (plus - minus) / (2 * eps)
        analytic = grads[key][index]
        rel = abs(numeric - analytic) / max(1e-8, abs(numeric) + abs(analytic))
        worst = max(worst, float(rel))
    assert worst < 1e-6, worst
    return worst


def load_data(dataset: str, data_dir: Path):
    if dataset == "digits":
        ds = load_digits()
        X = ds.data.astype(np.float64) / 16.0
        y = ds.target.astype(np.int64)
        name = "sklearn digits 8x8"
    else:
        # OpenML download is optional; no hidden download occurs in the default offline run.
        ds = fetch_openml("mnist_784", version=1, as_frame=False, data_home=data_dir, parser="auto")
        X = ds.data.astype(np.float64) / 255.0
        y = ds.target.astype(np.int64)
        name = "MNIST 28x28"
    return X, y, name


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--dataset", choices=["digits", "mnist"], default="digits")
    ap.add_argument("--epochs", type=int, default=35)
    ap.add_argument("--out", type=Path, default=Path("outputs/numpy_mlp"))
    ap.add_argument("--data-dir", type=Path, default=Path("data/openml"))
    args = ap.parse_args()
    args.out.mkdir(parents=True, exist_ok=True)
    X, y, dataset_name = load_data(args.dataset, args.data_dir)
    X_train, X_rest, y_train, y_rest = train_test_split(X, y, test_size=0.4, stratify=y, random_state=42)
    X_val, X_test, y_val, y_test = train_test_split(X_rest, y_rest, test_size=0.5, stratify=y_rest, random_state=43)
    rng = np.random.default_rng(42)
    params = init_params(X.shape[1], 128, int(y.max()) + 1, rng)
    initial_val = accuracy_score(y_val, forward(X_val, params)[-1].argmax(axis=1))
    history = []
    lr, batch_size = 0.12, 64
    for epoch in range(1, args.epochs + 1):
        order = rng.permutation(len(X_train))
        batch_losses = []
        for start in range(0, len(order), batch_size):
            idx = order[start:start + batch_size]
            loss, grads = loss_and_grads(X_train[idx], y_train[idx], params)
            for key in params:
                params[key] -= lr * grads[key]
            batch_losses.append(loss)
        val_pred = forward(X_val, params)[-1].argmax(axis=1)
        val_acc = accuracy_score(y_val, val_pred)
        history.append({"epoch": epoch, "mean_batch_loss": float(np.mean(batch_losses)), "val_accuracy": float(val_acc)})
    test_pred = forward(X_test, params)[-1].argmax(axis=1)
    test_acc = accuracy_score(y_test, test_pred)
    worst = gradient_check()
    with (args.out / "history.csv").open("w", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=history[0].keys())
        writer.writeheader(); writer.writerows(history)
    np.savez(args.out / "model.npz", **params)
    print(f"dataset={dataset_name} | input_dim={X.shape[1]} | hidden=128 | classes={int(y.max()) + 1}")
    print(f"initial_val_acc={initial_val:.4f} final_test_acc={test_acc:.4f}")
    print(f"gradient_check_worst_relative_error={worst:.3e}")
    assert test_acc > 0.80 and np.isfinite(test_acc)
    print("Assertions: PASS")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
