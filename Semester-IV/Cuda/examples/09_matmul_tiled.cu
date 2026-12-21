// NOT EXECUTED: no nvcc/GPU in the build container.
// Tiled GEMM: global -> shared tile -> register accumulator.
// Build: nvcc -O2 -std=c++17 -arch=sm_120 09_matmul_tiled.cu -o matmul_tiled
#include "cuda_check.cuh"
#include <cmath>
#include <cstdio>
#include <vector>

constexpr int TILE = 16;

__global__ void matmul_tiled(const float* A, const float* B, float* C,
                             int M, int N, int K) {
    __shared__ float As[TILE][TILE];
    __shared__ float Bs[TILE][TILE];

    const int row = blockIdx.y * TILE + threadIdx.y;
    const int col = blockIdx.x * TILE + threadIdx.x;
    float accumulator = 0.0f; // Each thread owns one C element.

    const int tiles = (K + TILE - 1) / TILE;
    for (int tile = 0; tile < tiles; ++tile) {
        const int a_col = tile * TILE + threadIdx.x;
        const int b_row = tile * TILE + threadIdx.y;

        As[threadIdx.y][threadIdx.x] =
            (row < M && a_col < K) ? A[row * K + a_col] : 0.0f;
        Bs[threadIdx.y][threadIdx.x] =
            (b_row < K && col < N) ? B[b_row * N + col] : 0.0f;
        __syncthreads(); // Ensure tile loads are visible to the block.

        for (int k = 0; k < TILE; ++k)
            accumulator += As[threadIdx.y][k] * Bs[k][threadIdx.x];
        __syncthreads(); // Do not overwrite shared tiles before all reads finish.
    }

    if (row < M && col < N) C[row * N + col] = accumulator;
}

int main() {
    constexpr int M = 129, N = 117, K = 131; // Exercise partial edge tiles.
    std::vector<float> A(M * K), B(K * N), C(M * N), reference(M * N, 0.0f);
    for (int i = 0; i < M * K; ++i) A[i] = static_cast<float>((i % 11) - 5) * 0.1f;
    for (int i = 0; i < K * N; ++i) B[i] = static_cast<float>((i % 7) - 3) * 0.2f;
    for (int r = 0; r < M; ++r)
        for (int c = 0; c < N; ++c)
            for (int k = 0; k < K; ++k)
                reference[r * N + c] += A[r * K + k] * B[k * N + c];

    float *d_A = nullptr, *d_B = nullptr, *d_C = nullptr;
    CUDA_CHECK(cudaMalloc(&d_A, A.size() * sizeof(float)));
    CUDA_CHECK(cudaMalloc(&d_B, B.size() * sizeof(float)));
    CUDA_CHECK(cudaMalloc(&d_C, C.size() * sizeof(float)));
    CUDA_CHECK(cudaMemcpy(d_A, A.data(), A.size() * sizeof(float), cudaMemcpyHostToDevice));
    CUDA_CHECK(cudaMemcpy(d_B, B.data(), B.size() * sizeof(float), cudaMemcpyHostToDevice));

    const dim3 block(TILE, TILE);
    const dim3 grid((N + TILE - 1) / TILE, (M + TILE - 1) / TILE);
    matmul_tiled<<<grid, block>>>(d_A, d_B, d_C, M, N, K);
    CUDA_LAUNCH_CHECK();
    CUDA_CHECK(cudaDeviceSynchronize());
    CUDA_CHECK(cudaMemcpy(C.data(), d_C, C.size() * sizeof(float), cudaMemcpyDeviceToHost));

    for (size_t i = 0; i < C.size(); ++i) {
        if (std::fabs(C[i] - reference[i]) > 1e-3f) {
            std::fprintf(stderr, "Mismatch at output index %zu\n", i);
            return 1;
        }
    }
    std::printf("PASS: tiled GEMM C[%d x %d] verified.\n", M, N);
    CUDA_CHECK(cudaFree(d_A));
    CUDA_CHECK(cudaFree(d_B));
    CUDA_CHECK(cudaFree(d_C));
}
