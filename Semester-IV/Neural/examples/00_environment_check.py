#!/usr/bin/env python3
"""Report the active Python/ML stack and verify a real compute operation."""
from __future__ import annotations
import platform
import sys

import numpy as np
import pandas as pd
import sklearn
import torch


def main() -> int:
    print(f"python={platform.python_version()} executable={sys.executable}")
    print(f"numpy={np.__version__} pandas={pd.__version__} scikit-learn={sklearn.__version__}")
    print(f"torch={torch.__version__} cuda_available={torch.cuda.is_available()}")
    if torch.cuda.is_available():
        device = torch.device("cuda")  # CUDA and ROCm builds share this device API.
        backend = "ROCm/HIP" if torch.version.hip else "CUDA" if torch.version.cuda else "GPU build (backend not identified)"
        x = torch.arange(16, dtype=torch.float32, device=device).reshape(4, 4)
        y = x @ x.T
        torch.cuda.synchronize()
        assert y.shape == (4, 4) and torch.isfinite(y).all().item()
        print(f"backend={backend} cuda_runtime={torch.version.cuda} hip_runtime={torch.version.hip}")
        print(f"device={torch.cuda.get_device_name(0)} matrix_check=PASS")
    else:
        device = torch.device("cpu")
        x = torch.arange(16, dtype=torch.float32, device=device).reshape(4, 4)
        y = x @ x.T
        assert y.shape == (4, 4) and torch.isfinite(y).all().item()
        print(f"device=cpu (valid for small examples; GPU path not tested here)")
        print("environment_check=PASS")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
