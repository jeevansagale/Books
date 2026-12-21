#!/usr/bin/env python3
"""Leakage-aware Titanic comparison with sklearn pipelines and NumPy logistic regression.

Provide the official Kaggle train.csv and optional unlabelled test.csv yourself.
The script does not download competition files or accept competition rules on your behalf.
"""
from __future__ import annotations
import argparse
from pathlib import Path

import numpy as np
import pandas as pd
from sklearn.compose import ColumnTransformer
from sklearn.ensemble import RandomForestClassifier, HistGradientBoostingClassifier
from sklearn.impute import SimpleImputer
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score, f1_score, precision_score, recall_score, roc_auc_score
from sklearn.model_selection import train_test_split
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import OneHotEncoder, StandardScaler

FEATURES = ["Pclass", "Sex", "Age", "SibSp", "Parch", "Fare", "Embarked"]
NUMERIC = ["Pclass", "Age", "SibSp", "Parch", "Fare"]
CATEGORICAL = ["Sex", "Embarked"]


def make_preprocessor() -> ColumnTransformer:
    num = Pipeline([("impute", SimpleImputer(strategy="median")), ("scale", StandardScaler())])
    cat = Pipeline([
        ("impute", SimpleImputer(strategy="most_frequent")),
        ("onehot", OneHotEncoder(handle_unknown="ignore", sparse_output=False)),
    ])
    return ColumnTransformer([("num", num, NUMERIC), ("cat", cat, CATEGORICAL)], remainder="drop")


def sigmoid(z):
    z = np.clip(z, -40.0, 40.0)
    return 1.0 / (1.0 + np.exp(-z))


def fit_numpy_logistic(X, y, steps=2500, lr=0.08, l2=1e-3):
    w = np.zeros(X.shape[1], dtype=np.float64); b = 0.0
    for _ in range(steps):
        p = sigmoid(X @ w + b)
        w -= lr * ((X.T @ (p - y) / len(y)) + l2 * w)
        b -= lr * np.mean(p - y)
    return w, b


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--train", type=Path, required=True)
    ap.add_argument("--kaggle-test", type=Path)
    ap.add_argument("--out", type=Path, default=Path("outputs/titanic"))
    args = ap.parse_args(); args.out.mkdir(parents=True, exist_ok=True)
    if not args.train.is_file(): raise SystemExit(f"Training CSV not found: {args.train}")
    frame = pd.read_csv(args.train)
    required = set(FEATURES + ["Survived", "PassengerId"])
    missing = sorted(required - set(frame.columns))
    if missing: raise SystemExit(f"Training CSV missing required columns: {missing}")
    if frame["Survived"].isna().any() or not set(frame["Survived"].unique()).issubset({0, 1}):
        raise SystemExit("Survived must contain non-null binary labels 0/1")
    X, y = frame[FEATURES].copy(), frame["Survived"].astype(int).to_numpy()
    X_train, X_rest, y_train, y_rest = train_test_split(X, y, test_size=0.4, stratify=y, random_state=42)
    X_val, X_holdout, y_val, y_holdout = train_test_split(X_rest, y_rest, test_size=0.5, stratify=y_rest, random_state=43)

    candidates = {
        "logistic": Pipeline([("prep", make_preprocessor()), ("model", LogisticRegression(max_iter=3000, C=1.0, class_weight=None))]),
        "random_forest": Pipeline([("prep", make_preprocessor()), ("model", RandomForestClassifier(n_estimators=400, min_samples_leaf=2, random_state=42, n_jobs=-1))]),
        "hist_gradient_boosting": Pipeline([("prep", make_preprocessor()), ("model", HistGradientBoostingClassifier(max_iter=150, learning_rate=0.06, l2_regularization=0.2, random_state=42))]),
    }
    metrics = []
    fitted = {}
    for name, model in candidates.items():
        model.fit(X_train, y_train)
        fitted[name] = model
        score = model.predict_proba(X_val)[:, 1]
        pred = (score >= 0.5).astype(int)
        metrics.append({"model": name, "f1": f1_score(y_val, pred), "recall": recall_score(y_val, pred),
                        "accuracy": accuracy_score(y_val, pred), "roc_auc": roc_auc_score(y_val, score)})

    # Fit transformations only on the training split before the NumPy from-scratch baseline.
    numpy_prep = make_preprocessor()
    Xt = numpy_prep.fit_transform(X_train)
    Xv = numpy_prep.transform(X_val)
    w, b = fit_numpy_logistic(Xt, y_train)
    numpy_scores = sigmoid(Xv @ w + b)
    numpy_pred = (numpy_scores >= 0.5).astype(int)
    metrics.append({"model": "numpy_logistic", "f1": f1_score(y_val, numpy_pred),
                    "recall": recall_score(y_val, numpy_pred), "accuracy": accuracy_score(y_val, numpy_pred),
                    "roc_auc": roc_auc_score(y_val, numpy_scores)})

    selected = max(metrics, key=lambda row: (row["f1"], row["recall"], row["accuracy"]))["model"]
    if selected == "numpy_logistic":
        Xh = numpy_prep.transform(X_holdout)
        hold_scores = sigmoid(Xh @ w + b)
    else:
        hold_scores = fitted[selected].predict_proba(X_holdout)[:, 1]
    hold_pred = (hold_scores >= 0.5).astype(int)

    metric_frame = pd.DataFrame(metrics).sort_values(["f1", "recall", "accuracy"], ascending=False)
    metric_frame.to_csv(args.out / "validation_metrics.csv", index=False)
    print(metric_frame.to_string(index=False, float_format=lambda v: f"{v:.3f}"))
    print(f"selected_by_validation_f1={selected}")
    print(f"internal_holdout: accuracy={accuracy_score(y_holdout, hold_pred):.3f} F1={f1_score(y_holdout, hold_pred):.3f} ROC-AUC={roc_auc_score(y_holdout, hold_scores):.3f}")

    if args.kaggle_test:
        competition_test = pd.read_csv(args.kaggle_test)
        missing_test = sorted((set(FEATURES + ["PassengerId"]) - set(competition_test.columns)))
        if missing_test: raise SystemExit(f"Kaggle test CSV missing required columns: {missing_test}")
        if selected == "numpy_logistic":
            final_prep = make_preprocessor()
            Xall = final_prep.fit_transform(X)
            final_w, final_b = fit_numpy_logistic(Xall, y)
            Xtst = final_prep.transform(competition_test[FEATURES])
            submission_pred = (sigmoid(Xtst @ final_w + final_b) >= 0.5).astype(int)
        else:
            final_model = candidates[selected]
            final_model.fit(X, y)
            submission_pred = final_model.predict(competition_test[FEATURES]).astype(int)
        submission = pd.DataFrame({"PassengerId": competition_test["PassengerId"], "Survived": submission_pred})
        assert list(submission.columns) == ["PassengerId", "Survived"]
        assert set(submission["Survived"].unique()).issubset({0, 1})
        submission.to_csv(args.out / "submission.csv", index=False)
        print(f"submission={args.out / 'submission.csv'} rows={len(submission)}")
    print("titanic_pipeline=PASS")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
