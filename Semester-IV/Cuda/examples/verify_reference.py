#!/usr/bin/env python3
"""CPU-side correctness oracles for the CUDA pilot's deterministic examples.

This validates expected mathematics and array indexing. It does NOT compile
or execute CUDA kernels and must not be read as GPU benchmark output.
"""
from collections import Counter
from math import isclose

# 1) Vector addition.
a = [1.0, 2.5, -3.0, 8.0]
b = [3.0, -0.5, 4.0, 2.0]
vector_sum = [x + y for x, y in zip(a, b)]
assert vector_sum == [4.0, 2.0, 1.0, 10.0]

# 2) RGB inversion.
rgb = [0, 10, 128, 255, 64, 1]
inverted = [255 - x for x in rgb]
assert inverted == [255, 245, 127, 0, 191, 254]

# 3) Rectangular transpose: input is 2 rows x 3 columns.
source = [[1, 2, 3], [4, 5, 6]]
transposed = [list(row) for row in zip(*source)]
assert transposed == [[1, 4], [2, 5], [3, 6]]

# 4) Reduction.
values = [1.25, -2.0, 3.5, 4.25, -1.0]
reduced = sum(values)
assert isclose(reduced, 6.0)

# 5) Inclusive scan.
scan_input = [2, 1, 3, 2, 4]
scan_output = []
acc = 0
for value in scan_input:
    acc += value
    scan_output.append(acc)
assert scan_output == [2, 3, 6, 8, 12]

# 6) Histogram.
histogram = Counter([0, 1, 1, 2, 2, 2, 255, 0])
assert [histogram.get(i, 0) for i in range(4)] == [2, 2, 3, 0]
assert histogram[255] == 1

# 7) Three-point stencil with zero-valued boundaries.
stencil_input = [1, 2, 3, 4]
stencil_output = [
    (stencil_input[i - 1] if i > 0 else 0)
    + stencil_input[i]
    + (stencil_input[i + 1] if i + 1 < len(stencil_input) else 0)
    for i in range(len(stencil_input))
]
assert stencil_output == [3, 6, 9, 7]

# 8) Matrix multiplication: A(2x3) * B(3x2).
A = [[1, 2, 3], [4, 5, 6]]
B = [[7, 8], [9, 10], [11, 12]]
C = [[sum(A[r][k] * B[k][c] for k in range(3)) for c in range(2)] for r in range(2)]
assert C == [[58, 64], [139, 154]]

# 8b) Small square GEMM example used for the worked CUDA derivation.
A2 = [[1, 2], [3, 4]]
B2 = [[5, 6], [7, 8]]
C2 = [[sum(A2[r][k] * B2[k][c] for k in range(2)) for c in range(2)] for r in range(2)]
assert C2 == [[19, 22], [43, 50]]
assert C2[0][0] == 1 * 5 + 2 * 7
assert C2[1][1] == 3 * 6 + 4 * 8

# 8c) The 2D CUDA launch-index trace used in Module 1.
width, height = 640, 480
block_x, block_y = 16, 16
grid_x, grid_y = (width + block_x - 1) // block_x, (height + block_y - 1) // block_y
block_idx_x, block_idx_y = 2, 1
thread_idx_x, thread_idx_y = 5, 7
pixel_x = block_idx_x * block_x + thread_idx_x
pixel_y = block_idx_y * block_y + thread_idx_y
pixel_index = pixel_y * width + pixel_x
rgb_offset = pixel_index * 3
assert (grid_x, grid_y) == (40, 30)
assert (pixel_x, pixel_y, pixel_index, rgb_offset) == (37, 23, 14_757, 44_271)

# 9) GPU/CPU algorithm invariants for examples.
source_balance, destination_balance, amount = 5000, 2000, 750
assert (source_balance - amount, destination_balance + amount) == (4250, 2750)
assert (source_balance - amount) + (destination_balance + amount) == source_balance + destination_balance

# 10) Arithmetic intensity for a square FP32 GEMM (2*N^3 FLOPs, 3*N^2 floats).
N = 64
flops = 2 * N**3
minimum_bytes = 3 * N**2 * 4
intensity = flops / minimum_bytes
assert isclose(intensity, N / 6)

print("Vector add: PASS ->", vector_sum)
print("RGB inversion: PASS ->", inverted)
print("Rectangular transpose: PASS ->", transposed)
print("Reduction: PASS ->", reduced)
print("Inclusive scan: PASS ->", scan_output)
print("Histogram: PASS -> bins 0..3 =", [histogram.get(i, 0) for i in range(4)])
print("Three-point stencil: PASS ->", stencil_output)
print("Matrix multiply (2x3 by 3x2): PASS ->", C)
print("Worked 2x2 GEMM: PASS ->", C2)
print(f"2D CUDA index trace: PASS -> grid=({grid_x},{grid_y}), pixel=({pixel_x},{pixel_y}), index={pixel_index}, RGB byte={rgb_offset}")
print("Transfer invariant: PASS -> balances 4250 and 2750; total 7000")
print(f"GEMM arithmetic-intensity model: PASS -> {intensity:.4f} FLOP/byte (minimum traffic model)")
print("All CPU reference assertions: PASS")

# Workload-level oracles matching the deterministic CUDA example sizes.
# These are CPU-only reference checks, not CUDA kernel executions.

# 11) Vector-add example shape and first output.
N_VECTOR = 1 << 20
vector_a = [(i % 101) * 0.25 for i in range(N_VECTOR)]
vector_b = [(i % 37) * 0.50 for i in range(N_VECTOR)]
vector_reference = [x + y for x, y in zip(vector_a, vector_b)]
first_vector_result = vector_reference[0]
assert N_VECTOR == 1_048_576 and first_vector_result == 0.0
assert len(vector_reference) == N_VECTOR
assert all(value == vector_a[i] + vector_b[i] for i, value in enumerate(vector_reference))

# 12) Image inversion workload: validate every byte in the deterministic pattern.
W_IMAGE, H_IMAGE, CHANNELS = 640, 480, 3
image_bytes = W_IMAGE * H_IMAGE * CHANNELS
assert image_bytes == 921_600
for i in range(image_bytes):
    source_byte = i % 256
    inverted_byte = 255 - source_byte
    assert 0 <= inverted_byte <= 255 and 255 - inverted_byte == source_byte

# 13) Rectangular transpose coordinate mapping is a bijection for the full shape.
W_TRANSPOSE, H_TRANSPOSE = 1003, 777
seen = bytearray(W_TRANSPOSE * H_TRANSPOSE)
for y in range(H_TRANSPOSE):
    for x in range(W_TRANSPOSE):
        source_index = y * W_TRANSPOSE + x
        destination_index = x * H_TRANSPOSE + y
        assert 0 <= source_index < len(seen)
        assert 0 <= destination_index < len(seen)
        assert seen[destination_index] == 0
        seen[destination_index] = 1
assert all(seen)

# 14) Reduction example's exact deterministic input sum.
N_REDUCE = 1 << 20
integer_period_sum = sum((i % 17) - 8 for i in range(17))
integer_remainder_sum = sum((i % 17) - 8 for i in range(N_REDUCE % 17))
reduction_reference = (N_REDUCE // 17 * integer_period_sum + integer_remainder_sum) * 0.25
assert integer_period_sum == 0
assert N_REDUCE % 17 == 16
assert reduction_reference == -2.0

# 15) The one-block scan's full 256-element workload.
scan_values = [(i % 5) + 1 for i in range(256)]
scan_last_prefix = sum(scan_values)
assert scan_last_prefix == 766

# 16) The 256-bin histogram workload has a uniform, exactly divisible input.
N_HIST = 1 << 20
hist_counts = [N_HIST // 256 for _ in range(256)]
assert N_HIST % 256 == 0 and len(hist_counts) == 256
assert all(count == 4096 for count in hist_counts)
assert sum(hist_counts) == N_HIST

# 17) Full stencil reference checks for N=100003, with zero-valued boundaries.
N_STENCIL = 100_003
stencil_data = [float(i % 13) for i in range(N_STENCIL)]
stencil_ref = [
    (stencil_data[i - 1] if i > 0 else 0.0)
    + stencil_data[i]
    + (stencil_data[i + 1] if i + 1 < N_STENCIL else 0.0)
    for i in range(N_STENCIL)
]
assert len(stencil_ref) == N_STENCIL
assert stencil_ref[0] == 1.0
assert stencil_ref[-1] == float((N_STENCIL - 2) % 13 + (N_STENCIL - 1) % 13)
assert sum(stencil_ref) == 1_799_985.0

# 18) Full CPU reference GEMM for the naive and tiled CUDA dimensions.
def reference_gemm(m: int, n: int, k: int) -> list[float]:
    a = [((i % 11) - 5) * 0.1 for i in range(m * k)]
    b = [((i % 7) - 3) * 0.2 for i in range(k * n)]
    c = [0.0] * (m * n)
    for row in range(m):
        row_offset = row * k
        out_offset = row * n
        for col in range(n):
            acc = 0.0
            for inner in range(k):
                acc += a[row_offset + inner] * b[inner * n + col]
            c[out_offset + col] = acc
    return c

naive_gemm = reference_gemm(127, 113, 131)
tiled_gemm = reference_gemm(129, 117, 131)
assert len(naive_gemm) == 127 * 113
assert len(tiled_gemm) == 129 * 117
assert all(value == value for value in naive_gemm + tiled_gemm)  # no NaNs
from math import fsum
for m, n, k, c in ((127, 113, 131, naive_gemm), (129, 117, 131, tiled_gemm)):
    a = [((i % 11) - 5) * 0.1 for i in range(m * k)]
    b = [((i % 7) - 3) * 0.2 for i in range(k * n)]
    for row, col in ((0, 0), (m // 2, n // 2), (m - 1, n - 1)):
        independent = fsum(a[row * k + inner] * b[inner * n + col] for inner in range(k))
        assert abs(c[row * n + col] - independent) < 1e-10

# 19) Stream example: scale a pinned-host input by 2.0 and validate every value.
N_STREAM = 1 << 20
stream_output_sum = sum((i * 0.5) * 2.0 for i in range(N_STREAM))
stream_expected_sum = (N_STREAM - 1) * N_STREAM / 2
assert stream_output_sum == stream_expected_sum
assert all((i * 0.5) * 2.0 == float(i) for i in range(N_STREAM))
assert (0.0 * 2.0, (N_STREAM - 1) * 0.5 * 2.0) == (0.0, 1_048_575.0)

# 20) 3D row-major flattening is a bijection for a non-cubic test volume.
VOL_W, VOL_H, VOL_D = 7, 5, 3
volume_indices = {
    (z * VOL_H + y) * VOL_W + x
    for z in range(VOL_D)
    for y in range(VOL_H)
    for x in range(VOL_W)
}
assert len(volume_indices) == VOL_W * VOL_H * VOL_D
assert min(volume_indices) == 0 and max(volume_indices) == VOL_W * VOL_H * VOL_D - 1

print(f"Vector-add workload: PASS -> N={N_VECTOR}; first result={first_vector_result:.2f}")
print(f"Image inversion workload: PASS -> {W_IMAGE}x{H_IMAGE} RGB; {image_bytes} bytes")
print(f"Transpose workload: PASS -> {W_TRANSPOSE}x{H_TRANSPOSE}; all {len(seen)} destinations covered once")
print(f"Reduction workload: PASS -> N={N_REDUCE}; reference sum={reduction_reference:.2f}")
print(f"Scan workload: PASS -> N=256; last prefix={scan_last_prefix}")
print(f"Histogram workload: PASS -> 256 bins; each count={hist_counts[0]}; total={sum(hist_counts)}")
print(f"Stencil workload: PASS -> N={N_STENCIL}; output sum={sum(stencil_ref):.0f}")
print(f"GEMM CPU references: PASS -> naive 127x113x131; tiled 129x117x131")
print(f"Stream workload: PASS -> N={N_STREAM}; output sum={stream_output_sum:.0f}")
print(f"3D indexing: PASS -> {VOL_W}x{VOL_H}x{VOL_D}; {len(volume_indices)} unique offsets")
