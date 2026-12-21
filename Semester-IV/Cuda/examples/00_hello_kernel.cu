// NOT EXECUTED: no nvcc/GPU in the build container.
// Build: nvcc -O2 -std=c++17 -arch=sm_120 00_hello_kernel.cu -o hello_kernel
#include "cuda_check.cuh"
#include <cstdio>

__global__ void hello_kernel() {
    if (blockIdx.x == 0 && threadIdx.x == 0)
        printf("Hello from the GPU: block %d, thread %d\n", blockIdx.x, threadIdx.x);
}

int main() {
    hello_kernel<<<1, 32>>>();
    CUDA_LAUNCH_CHECK();
    CUDA_CHECK(cudaDeviceSynchronize()); // Device printf is asynchronous until completion.
}
