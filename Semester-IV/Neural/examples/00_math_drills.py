#!/usr/bin/env python3
"""Small NumPy checks for shapes, dot products, variance and derivatives."""
from __future__ import annotations
import numpy as np


def main() -> int:
    rng = np.random.default_rng(7)
    X = rng.normal(size=(4, 3))
    W = rng.normal(size=(3, 2))
    product = X @ W
    assert product.shape == (4, 2)

    a = np.array([1.0, 2.0, 2.0])
    b = np.array([2.0, 0.0, 1.0])
    dot = float(a @ b)
    norm_v = float(np.linalg.norm(np.array([1.0, 2.0, 2.0])))

    values = np.array([3.0, 3.0, 7.0, 7.0])
    mean = float(values.mean())
    population_variance = float(values.var(ddof=0))

    # f(w)=(w-2)^2 has derivative 2(w-2).
    w, eps = 0.8, 1e-6
    loss = lambda z: (z - 2.0) ** 2
    analytic = 2.0 * (w - 2.0)
    numeric = (loss(w + eps) - loss(w - eps)) / (2.0 * eps)
    assert np.isclose(analytic, numeric, rtol=1e-7, atol=1e-7)
    assert dot == 4.0 and norm_v == 3.0
    assert mean == 5.0 and population_variance == 4.0

    print(f"X.shape={X.shape} W.shape={W.shape} (X@W).shape={product.shape}")
    print(f"dot={dot:.1f} norm_v={norm_v:.1f}")
    print(f"mean={mean:.1f} population_variance={population_variance:.1f}")
    print(f"gradient_analytic={analytic:.6f} gradient_finite_difference={numeric:.6f}")
    print("math_drills=PASS")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
