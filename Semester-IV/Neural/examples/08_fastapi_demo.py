#!/usr/bin/env python3
"""Test a tiny FastAPI inference service without opening a network port."""
from __future__ import annotations
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field
from fastapi.testclient import TestClient
import numpy as np
from sklearn.datasets import make_moons
from sklearn.linear_model import LogisticRegression

X, y = make_moons(n_samples=500, noise=0.22, random_state=42)
MODEL = LogisticRegression(max_iter=1000).fit(X, y)
MODEL_NAME = "toy-logistic-demo"

app = FastAPI(title="NNML inference example", version="1.0.0")


class PredictRequest(BaseModel):
    features: list[float] = Field(min_length=2, max_length=2)


@app.get("/health")
def health():
    return {"status": "ok", "model": MODEL_NAME}


@app.post("/predict")
def predict(request: PredictRequest):
    values = np.asarray(request.features, dtype=np.float64).reshape(1, -1)
    if not np.isfinite(values).all():
        raise HTTPException(status_code=422, detail="features must be finite")
    probs = MODEL.predict_proba(values)[0]
    return {"class_id": int(np.argmax(probs)), "probabilities": probs.round(4).tolist()}


def main() -> int:
    client = TestClient(app)
    health = client.get("/health")
    response = client.post("/predict", json={"features": [0.2, 0.5]})
    invalid = client.post("/predict", json={"features": [0.2]})
    assert health.status_code == 200 and health.json()["status"] == "ok"
    assert response.status_code == 200 and len(response.json()["probabilities"]) == 2
    assert invalid.status_code == 422
    print(f"GET /health: {health.status_code} | status={health.json()['status']} | model={health.json()['model']}")
    print(f"POST /predict: {response.status_code} | class_id={response.json()['class_id']} | probabilities={response.json()['probabilities']}")
    print(f"invalid input: {invalid.status_code}")
    print("Assertions: PASS")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
