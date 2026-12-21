#!/usr/bin/env python3
"""Template to export and numerically verify a PyTorch model with ONNX Runtime."""
from __future__ import annotations
from pathlib import Path
import torch
from torch import nn


class DemoNet(nn.Module):
    def __init__(self):
        super().__init__()
        self.net = nn.Sequential(nn.Linear(8, 32), nn.ReLU(), nn.Linear(32, 3))
    def forward(self, x): return self.net(x)


def main() -> int:
    missing = []
    for name in ("onnx", "onnxscript", "onnxruntime"):
        try: __import__(name)
        except ImportError: missing.append(name)
    if missing:
        raise SystemExit("Not executed: install optional dependencies: pip install " + " ".join(missing))
    import onnx
    import onnxruntime as ort
    torch.manual_seed(7)
    model = DemoNet().eval()
    example = torch.randn(4, 8)
    path = Path("outputs/demo_model.onnx"); path.parent.mkdir(parents=True, exist_ok=True)
    torch.onnx.export(
        model, (example,), str(path), input_names=["features"], output_names=["logits"],
        dynamic_shapes={"x": {0: "batch"}}, dynamo=True,
    )
    onnx.checker.check_model(onnx.load(path))
    session = ort.InferenceSession(str(path), providers=["CPUExecutionProvider"])
    ort_logits = session.run(["logits"], {"features": example.numpy()})[0]
    with torch.inference_mode(): torch_logits = model(example).numpy()
    max_error = float(abs(torch_logits - ort_logits).max())
    assert max_error < 1e-4, max_error
    print(f"export={path} max_abs_error={max_error:.3e} ONNX check=PASS")
    return 0


if __name__ == "__main__":
    main()
