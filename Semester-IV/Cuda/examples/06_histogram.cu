// NOT EXECUTED: no nvcc/GPU in the build container.
// Build: nvcc -O2 -std=c++17 -arch=sm_120 06_histogram.cu -o histogram
#include "cuda_check.cuh"
#include <cstdio>
#include <vector>

constexpr int BINS = 256;
constexpr int BLOCK = 256;

__global__ void histogram_u8(const unsigned char* input, unsigned int* histogram, int n) {
    __shared__ unsigned int local[BINS];
    const int tid = threadIdx.x;
    local[tid] = 0;
    __syncthreads();

    const int first = blockIdx.x * blockDim.x + tid;
    const int stride = gridDim.x * blockDim.x;
    for (int i = first; i < n; i += stride)
        atomicAdd(&local[input[i]], 1u); // Threads may collide on popular bins.
    __syncthreads();

    // Merge one local counter per bin into global memory.
    atomicAdd(&histogram[tid], local[tid]);
}

int main() {
    constexpr int N = 1 << 20;
    const int blocks = (N + BLOCK - 1) / BLOCK;
    std::vector<unsigned char> input(N);
    for (int i = 0; i < N; ++i) input[i] = static_cast<unsigned char>(i % BINS);

    unsigned char* d_input = nullptr;
    unsigned int* d_hist = nullptr;
    CUDA_CHECK(cudaMalloc(&d_input, N * sizeof(unsigned char)));
    CUDA_CHECK(cudaMalloc(&d_hist, BINS * sizeof(unsigned int)));
    CUDA_CHECK(cudaMemcpy(d_input, input.data(), N, cudaMemcpyHostToDevice));
    CUDA_CHECK(cudaMemset(d_hist, 0, BINS * sizeof(unsigned int)));

    histogram_u8<<<blocks, BLOCK>>>(d_input, d_hist, N);
    CUDA_LAUNCH_CHECK();
    CUDA_CHECK(cudaDeviceSynchronize());

    std::vector<unsigned int> histogram(BINS);
    CUDA_CHECK(cudaMemcpy(histogram.data(), d_hist, BINS * sizeof(unsigned int), cudaMemcpyDeviceToHost));
    for (int bin = 0; bin < BINS; ++bin) {
        if (histogram[bin] != N / BINS) {
            std::fprintf(stderr, "Bin %d mismatch: %u\n", bin, histogram[bin]);
            return 1;
        }
    }
    std::printf("PASS: %d-bin histogram; each bin count = %u\n", BINS, histogram[0]);
    CUDA_CHECK(cudaFree(d_input));
    CUDA_CHECK(cudaFree(d_hist));
}
