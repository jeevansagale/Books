#!/usr/bin/env python3
"""Leakage-aware comparison of classical classifiers on two-moons data."""
from __future__ import annotations
import argparse
import csv
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from sklearn.datasets import make_moons
from sklearn.ensemble import RandomForestClassifier, HistGradientBoostingClassifier
from sklearn.metrics import accuracy_score, f1_score, roc_auc_score, ConfusionMatrixDisplay, RocCurveDisplay
from sklearn.model_selection import train_test_split, StratifiedKFold, cross_val_score
from sklearn.neighbors import KNeighborsClassifier
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import LogisticRegression
from sklearn.svm import SVC


def sigmoid(z: np.ndarray) -> np.ndarray:
    z = np.clip(z, -40.0, 40.0)
    return 1.0 / (1.0 + np.exp(-z))


def fit_numpy_logistic(X: np.ndarray, y: np.ndarray, steps: int = 1800, lr: float = 0.15, l2: float = 1e-3):
    mean = X.mean(axis=0)
    std = X.std(axis=0) + 1e-8
    Xs = (X - mean) / std
    w = np.zeros(X.shape[1], dtype=np.float64)
    b = 0.0
    for _ in range(steps):
        p = sigmoid(Xs @ w + b)
        dw = Xs.T @ (p - y) / len(y) + l2 * w
        db = float(np.mean(p - y))
        w -= lr * dw
        b -= lr * db
    return (w, b, mean, std)


def numpy_predict(model, X: np.ndarray) -> np.ndarray:
    w, b, mean, std = model
    return sigmoid(((X - mean) / std) @ w + b)


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--out", type=Path, default=Path("outputs/classical_ml"))
    args = parser.parse_args()
    args.out.mkdir(parents=True, exist_ok=True)

    X, y = make_moons(n_samples=1000, noise=0.24, random_state=42)
    X_train, X_rest, y_train, y_rest = train_test_split(
        X, y, test_size=0.40, random_state=42, stratify=y
    )
    X_val, X_test, y_val, y_test = train_test_split(
        X_rest, y_rest, test_size=0.50, random_state=43, stratify=y_rest
    )

    models = {
        "logistic": make_pipeline(StandardScaler(), LogisticRegression(C=1.0, max_iter=2000, random_state=42)),
        "knn": make_pipeline(StandardScaler(), KNeighborsClassifier(n_neighbors=13, weights="distance")),
        "rbf_svm": make_pipeline(StandardScaler(), SVC(C=2.0, gamma="scale", probability=True, random_state=42)),
        "random_forest": RandomForestClassifier(n_estimators=250, min_samples_leaf=2, random_state=42, n_jobs=-1),
        "hist_gradient_boosting": HistGradientBoostingClassifier(max_iter=150, learning_rate=0.08, l2_regularization=0.1, random_state=42),
    }
    try:
        from xgboost import XGBClassifier
        models["xgboost"] = XGBClassifier(
            n_estimators=160, max_depth=3, learning_rate=0.06,
            subsample=0.9, colsample_bytree=0.9, reg_lambda=1.0,
            eval_metric="logloss", n_jobs=2, random_state=42,
        )
    except Exception as exc:
        print(f"xgboost=SKIPPED ({type(exc).__name__}: {exc})")

    rows = []
    fitted = {}
    for name, model in models.items():
        model.fit(X_train, y_train)
        fitted[name] = model
        if hasattr(model, "predict_proba"):
            scores = model.predict_proba(X_val)[:, 1]
        else:
            raw = model.decision_function(X_val)
            scores = (raw - raw.min()) / (raw.max() - raw.min() + 1e-12)
        pred = (scores >= 0.5).astype(int)
        rows.append({
            "model": name,
            "val_accuracy": accuracy_score(y_val, pred),
            "val_F1": f1_score(y_val, pred),
            "val_ROC_AUC": roc_auc_score(y_val, scores),
        })

    numpy_model = fit_numpy_logistic(X_train, y_train)
    numpy_val_scores = numpy_predict(numpy_model, X_val)
    numpy_val_pred = (numpy_val_scores >= 0.5).astype(int)
    rows.append({
        "model": "numpy_logistic",
        "val_accuracy": accuracy_score(y_val, numpy_val_pred),
        "val_F1": f1_score(y_val, numpy_val_pred),
        "val_ROC_AUC": roc_auc_score(y_val, numpy_val_scores),
    })

    cv = StratifiedKFold(n_splits=5, shuffle=True, random_state=42)
    cv_scores = cross_val_score(models["logistic"], X_train, y_train, cv=cv, scoring="f1", n_jobs=-1)
    selected = max(rows, key=lambda row: (row["val_F1"], row["val_ROC_AUC"]))["model"]
    if selected == "numpy_logistic":
        selected_model = None
        final_scores = numpy_predict(fit_numpy_logistic(X_train, y_train), X_test)
    else:
        selected_model = fitted[selected]
        final_scores = selected_model.predict_proba(X_test)[:, 1]
    final_pred = (final_scores >= 0.5).astype(int)
    final_acc = accuracy_score(y_test, final_pred)
    final_f1 = f1_score(y_test, final_pred)
    final_auc = roc_auc_score(y_test, final_scores)

    with (args.out / "validation_metrics.csv").open("w", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=rows[0].keys())
        writer.writeheader(); writer.writerows(rows)

    fig, ax = plt.subplots(figsize=(4.6, 3.8))
    ConfusionMatrixDisplay.from_predictions(y_test, final_pred, ax=ax, colorbar=False, cmap="Greens")
    ax.set_title(f"Confusion matrix: {selected} on held-out test")
    fig.tight_layout(); fig.savefig(args.out / "confusion_matrix.pdf"); plt.close(fig)

    fig, ax = plt.subplots(figsize=(4.8, 3.8))
    RocCurveDisplay.from_predictions(y_test, final_scores, ax=ax, name=f"{selected} (AUC={final_auc:.3f})")
    ax.plot([0, 1], [0, 1], linestyle="--", color="0.5", label="random ranking")
    ax.set_title("ROC curve on untouched test split")
    ax.legend(loc="lower right", fontsize=8)
    fig.tight_layout(); fig.savefig(args.out / "roc_curve.pdf"); plt.close(fig)

    fig, axes = plt.subplots(1, 2, figsize=(8.3, 3.5))
    x_min, x_max = X[:, 0].min() - 0.45, X[:, 0].max() + 0.45
    y_min, y_max = X[:, 1].min() - 0.45, X[:, 1].max() + 0.45
    gx, gy = np.meshgrid(np.linspace(x_min, x_max, 220), np.linspace(y_min, y_max, 220))
    grid = np.c_[gx.ravel(), gy.ravel()]
    for ax, name in zip(axes, ["logistic", "rbf_svm"]):
        model = fitted[name]
        boundary = model.predict_proba(grid)[:, 1].reshape(gx.shape)
        ax.contourf(gx, gy, boundary, levels=[0, 0.5, 1], alpha=0.22, cmap="coolwarm")
        ax.contour(gx, gy, boundary, levels=[0.5], colors="0.25", linewidths=1)
        ax.scatter(X_val[:, 0], X_val[:, 1], c=y_val, cmap="coolwarm", s=12, edgecolors="white", linewidths=0.2)
        ax.set_title(name.replace("_", " "))
        ax.set_xlabel("feature 1"); ax.set_ylabel("feature 2")
    fig.suptitle("Validation observations with train-fitted decision boundaries")
    fig.tight_layout(); fig.savefig(args.out / "decision_boundaries.pdf"); plt.close(fig)

    print("model                       val_accuracy   val_F1   val_ROC-AUC")
    for row in rows:
        print(f"{row['model']:<28}{row['val_accuracy']:>8.3f}{row['val_F1']:>10.3f}{row['val_ROC_AUC']:>13.3f}")
    print(f"logistic train-only 5-fold F1: mean={cv_scores.mean():.3f}, std={cv_scores.std():.3f}")
    print(f"selected_by_validation_F1={selected}")
    print(f"untouched_test: accuracy={final_acc:.3f} F1={final_f1:.3f} ROC-AUC={final_auc:.3f}")
    assert 0.0 <= final_acc <= 1.0 and np.isfinite(final_auc)
    print("classical_ml=PASS")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
