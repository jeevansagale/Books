// NOT EXECUTED: no nvcc/GPU in the build container.
// Row-major A[M,K] times B[K,N] -> C[M,N].
// Build: nvcc -O2 -std=c++17 -arch=sm_120 08_matmul_naive.cu -o matmul_naive
#include "cuda_check.cuh"
#include <cmath>
#include <cstdio>
#include <vector>

__global__ void matmul_naive(const float* A, const float* B, float* C,
                             int M, int N, int K) {
    const int col = blockIdx.x * blockDim.x + threadIdx.x;
    const int row = blockIdx.y * blockDim.y + threadIdx.y;
    if (row >= M || col >= N) return;

    float sum = 0.0f;
    for (int k = 0; k < K; ++k)
        sum += A[row * K + k] * B[k * N + col];
    C[row * N + col] = sum;
}

int main() {
    constexpr int M = 127, N = 113, K = 131;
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

    const dim3 block(16, 16);
    const dim3 grid((N + block.x - 1) / block.x, (M + block.y - 1) / block.y);
    matmul_naive<<<grid, block>>>(d_A, d_B, d_C, M, N, K);
    CUDA_LAUNCH_CHECK();
    CUDA_CHECK(cudaDeviceSynchronize());
    CUDA_CHECK(cudaMemcpy(C.data(), d_C, C.size() * sizeof(float), cudaMemcpyDeviceToHost));

    for (size_t i = 0; i < C.size(); ++i) {
        if (std::fabs(C[i] - reference[i]) > 1e-3f) {
            std::fprintf(stderr, "Mismatch at output index %zu\n", i);
            return 1;
        }
    }
    std::printf("PASS: naive GEMM C[%d x %d] verified.\n", M, N);
    CUDA_CHECK(cudaFree(d_A));
    CUDA_CHECK(cudaFree(d_B));
    CUDA_CHECK(cudaFree(d_C));
}
