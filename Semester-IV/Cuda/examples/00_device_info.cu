// NOT EXECUTED: the build container has no nvcc, NVIDIA driver tools or GPU.
// Target environment: Arch Linux + CUDA Toolkit 13.5.x + RTX 5050 Laptop.
#include "cuda_check.cuh"
#include <cstdio>

int main() {
    int device_count = 0;
    CUDA_CHECK(cudaGetDeviceCount(&device_count));
    std::printf("CUDA devices: %d\n", device_count);

    for (int id = 0; id < device_count; ++id) {
        cudaDeviceProp p{};
        CUDA_CHECK(cudaGetDeviceProperties(&p, id));
        std::printf("Device %d: %s\n", id, p.name);
        std::printf("Compute capability: %d.%d\n", p.major, p.minor);
        std::printf("SM count: %d | Warp size: %d\n", p.multiProcessorCount, p.warpSize);
        std::printf("Global memory: %.2f GiB\n",
                    static_cast<double>(p.totalGlobalMem) / (1024.0 * 1024.0 * 1024.0));
        std::printf("Max threads/block: %d | Shared memory/block: %zu bytes\n",
                    p.maxThreadsPerBlock, p.sharedMemPerBlock);
    }
}
