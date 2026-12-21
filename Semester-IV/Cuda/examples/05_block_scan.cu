// NOT EXECUTED: no nvcc/GPU in the build container.
// Demonstrates an inclusive scan for one block only (N <= BLOCK).
// Build: nvcc -O2 -std=c++17 -arch=sm_120 05_block_scan.cu -o block_scan
#include "cuda_check.cuh"
#include <cstdio>
#include <vector>

constexpr int BLOCK = 256;

__global__ void inclusive_scan_one_block(const int* input, int* output, int n) {
    __shared__ int buffer[2][BLOCK];
    const int tid = threadIdx.x;
    buffer[0][tid] = (tid < n) ? input[tid] : 0;
    __syncthreads();

    int src = 0, dst = 1;
    for (int offset = 1; offset < BLOCK; offset <<= 1) {
        int value = buffer[src][tid];
        if (tid >= offset) value += buffer[src][tid - offset];
        buffer[dst][tid] = value;
        __syncthreads(); // Every thread reaches every barrier.
        const int old_src = src;
        src = dst;
        dst = old_src;
    }
    if (tid < n) output[tid] = buffer[src][tid];
}

int main() {
    constexpr int N = 256;
    std::vector<int> input(N), output(N), reference(N);
    for (int i = 0; i < N; ++i) {
        input[i] = (i % 5) + 1;
        reference[i] = input[i] + (i ? reference[i - 1] : 0);
    }
    int *d_input = nullptr, *d_output = nullptr;
    CUDA_CHECK(cudaMalloc(&d_input, N * sizeof(int)));
    CUDA_CHECK(cudaMalloc(&d_output, N * sizeof(int)));
    CUDA_CHECK(cudaMemcpy(d_input, input.data(), N * sizeof(int), cudaMemcpyHostToDevice));

    inclusive_scan_one_block<<<1, BLOCK>>>(d_input, d_output, N);
    CUDA_LAUNCH_CHECK();
    CUDA_CHECK(cudaDeviceSynchronize());
    CUDA_CHECK(cudaMemcpy(output.data(), d_output, N * sizeof(int), cudaMemcpyDeviceToHost));
    if (output != reference) {
        std::fprintf(stderr, "Scan mismatch.\n");
        return 1;
    }
    std::printf("PASS: one-block inclusive scan; last prefix = %d\n", output.back());
    CUDA_CHECK(cudaFree(d_input));
    CUDA_CHECK(cudaFree(d_output));
}
