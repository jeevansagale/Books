// NOT EXECUTED: no nvcc/GPU in the build container.
// Build: nvcc -O2 -std=c++17 -arch=sm_120 04_reduce_sum.cu -o reduce_sum
#include "cuda_check.cuh"
#include <cmath>
#include <cstdio>
#include <numeric>
#include <vector>

constexpr int BLOCK = 256; // A power of two simplifies the tree reduction.

__global__ void reduce_sum(const float* input, float* partial, int n) {
    extern __shared__ float shared[]; // One scratch array per block.
    const unsigned int tid = threadIdx.x;
    const unsigned int first = blockIdx.x * (blockDim.x * 2) + tid;

    float value = 0.0f;
    if (first < static_cast<unsigned int>(n)) value += input[first];
    if (first + blockDim.x < static_cast<unsigned int>(n)) value += input[first + blockDim.x];
    shared[tid] = value;
    __syncthreads();

    for (unsigned int offset = blockDim.x / 2; offset > 0; offset >>= 1) {
        if (tid < offset) shared[tid] += shared[tid + offset];
        __syncthreads();
    }
    if (tid == 0) partial[blockIdx.x] = shared[0];
}

int main() {
    constexpr int N = 1 << 20;
    const int blocks = (N + 2 * BLOCK - 1) / (2 * BLOCK);
    std::vector<float> input(N);
    for (int i = 0; i < N; ++i) input[i] = static_cast<float>((i % 17) - 8) * 0.25f;
    const double reference = std::accumulate(input.begin(), input.end(), 0.0);

    float *d_input = nullptr, *d_partial = nullptr;
    CUDA_CHECK(cudaMalloc(&d_input, N * sizeof(float)));
    CUDA_CHECK(cudaMalloc(&d_partial, blocks * sizeof(float)));
    CUDA_CHECK(cudaMemcpy(d_input, input.data(), N * sizeof(float), cudaMemcpyHostToDevice));

    reduce_sum<<<blocks, BLOCK, BLOCK * sizeof(float)>>>(d_input, d_partial, N);
    CUDA_LAUNCH_CHECK();
    CUDA_CHECK(cudaDeviceSynchronize());

    std::vector<float> partial(blocks);
    CUDA_CHECK(cudaMemcpy(partial.data(), d_partial, blocks * sizeof(float), cudaMemcpyDeviceToHost));
    const double result = std::accumulate(partial.begin(), partial.end(), 0.0);
    if (std::fabs(result - reference) > 1e-2) {
        std::fprintf(stderr, "Mismatch: GPU=%f CPU=%f\n", result, reference);
        return 1;
    }
    std::printf("PASS: reduction sum = %.2f (CPU reference %.2f)\n", result, reference);
    CUDA_CHECK(cudaFree(d_input));
    CUDA_CHECK(cudaFree(d_partial));
}
