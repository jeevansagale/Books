#!/usr/bin/env python3
"""Independently recompute numerical examples used in the Graphics guide."""
from math import acos, degrees, isclose, sqrt

# Vector dot/cross, lengths and angle.
a = (1.0, 2.0, 0.0)
b = (3.0, 0.0, 4.0)
dot = sum(x * y for x, y in zip(a, b))
cross = (
    a[1] * b[2] - a[2] * b[1],
    a[2] * b[0] - a[0] * b[2],
    a[0] * b[1] - a[1] * b[0],
)
la = sqrt(sum(x * x for x in a))
lb = sqrt(sum(x * x for x in b))
angle = degrees(acos(dot / (la * lb)))
assert dot == 3.0
assert cross == (8.0, -4.0, -6.0)
assert isclose(la, sqrt(5.0), rel_tol=1e-12)
assert isclose(lb, 5.0, rel_tol=1e-12)
assert isclose(angle, 74.435193338612, abs_tol=1e-10)

# Column-vector T * R(90 degrees) * S applied to (1,1,0,1).
# Apply the right-most transform first.
p = (1.0, 1.0, 0.0, 1.0)
scaled = (2.0 * p[0], p[1], p[2], p[3])
rotated = (-scaled[1], scaled[0], scaled[2], scaled[3])
translated = (rotated[0] + 2.0, rotated[1], rotated[2], rotated[3])
assert translated == (1.0, 2.0, 0.0, 1.0)

# Barycentric weights for A=(0,0), B=(4,0), C=(0,4), P=(1,1).
# In this right triangle: beta=x/4, gamma=y/4, alpha=1-beta-gamma.
beta, gamma = 1.0 / 4.0, 1.0 / 4.0
alpha = 1.0 - beta - gamma
assert (alpha, beta, gamma) == (0.5, 0.25, 0.25)
assert isclose(alpha + beta + gamma, 1.0)

# Perspective-correct UV interpolation: sum(lambda_i * uv_i / w_i) / sum(lambda_i / w_i).
weights = (0.5, 0.25, 0.25)
clip_w = (1.0, 2.0, 4.0)
uvs = ((0.0, 0.0), (1.0, 0.0), (0.0, 1.0))
denominator = sum(lam / w for lam, w in zip(weights, clip_w))
u_num = sum(lam * uv[0] / w for lam, uv, w in zip(weights, uvs, clip_w))
v_num = sum(lam * uv[1] / w for lam, uv, w in zip(weights, uvs, clip_w))
uv = (u_num / denominator, v_num / denominator)
assert isclose(uv[0], 2.0 / 11.0, abs_tol=1e-12)
assert isclose(uv[1], 1.0 / 11.0, abs_tol=1e-12)

# Ray-sphere roots for O=(0,0,0), D=(0,0,-1), C=(0,0,-5), radius=1.
# Solve t^2 - 10t + 24 = 0.
discriminant = 100.0 - 4.0 * 24.0
roots = ((10.0 - sqrt(discriminant)) / 2.0, (10.0 + sqrt(discriminant)) / 2.0)
assert roots == (4.0, 6.0)

# Lambert cosine and compute workgroup arithmetic.
lambert = sqrt(2.0) / 2.0
count, local_size = 1000, 256
workgroups = (count + local_size - 1) // local_size
invocations = workgroups * local_size
assert isclose(lambert, 0.7071067811865476)
assert (workgroups, invocations, invocations - count) == (4, 1024, 24)

print(f"vector dot={dot:g}; cross={cross}; angle={angle:.5f} degrees")
print(f"T*R*S point={translated}")
print(f"barycentric weights={(alpha, beta, gamma)}")
print(f"perspective-correct UV=({uv[0]:.6f}, {uv[1]:.6f})")
print(f"ray-sphere roots={roots}")
print(f"Lambert N.L={lambert:.6f}")
print(f"compute dispatch={workgroups} groups, {invocations} invocations, {invocations-count} guarded")
print("All worked-example calculations: PASS")
