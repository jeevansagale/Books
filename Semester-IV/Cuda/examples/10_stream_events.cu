// NOT EXECUTED: no nvcc/GPU in the build container.
// Demonstrates stream-ordered async copies and event timing on pinned host buffers.
// Build: nvcc -O2 -std=c++17 -arch=sm_120 10_stream_events.cu -o streams
#include "cuda_check.cuh"
#include <cstdio>

__global__ void scale_kernel(const float* input, float* output, int n, float scale) {
    const int i = blockIdx.x * blockDim.x + threadIdx.x;
    if (i < n) output[i] = input[i] * scale;
}

int main() {
    constexpr int N = 1 << 20, BLOCK = 256;
    const size_t bytes = static_cast<size_t>(N) * sizeof(float);
    float *h_in = nullptr, *h_out = nullptr;
    float *d_in = nullptr, *d_out = nullptr;
    cudaStream_t stream{};
    cudaEvent_t start{}, stop{};

    CUDA_CHECK(cudaHostAlloc(&h_in, bytes, cudaHostAllocDefault));
    CUDA_CHECK(cudaHostAlloc(&h_out, bytes, cudaHostAllocDefault));
    CUDA_CHECK(cudaMalloc(&d_in, bytes));
    CUDA_CHECK(cudaMalloc(&d_out, bytes));
    CUDA_CHECK(cudaStreamCreate(&stream));
    CUDA_CHECK(cudaEventCreate(&start));
    CUDA_CHECK(cudaEventCreate(&stop));
    for (int i = 0; i < N; ++i) h_in[i] = static_cast<float>(i) * 0.5f;

    CUDA_CHECK(cudaEventRecord(start, stream));
    CUDA_CHECK(cudaMemcpyAsync(d_in, h_in, bytes, cudaMemcpyHostToDevice, stream));
    scale_kernel<<<(N + BLOCK - 1) / BLOCK, BLOCK, 0, stream>>>(d_in, d_out, N, 2.0f);
    CUDA_LAUNCH_CHECK();
    CUDA_CHECK(cudaMemcpyAsync(h_out, d_out, bytes, cudaMemcpyDeviceToHost, stream));
    CUDA_CHECK(cudaEventRecord(stop, stream));
    CUDA_CHECK(cudaEventSynchronize(stop));
    float elapsed_ms = 0.0f;
    CUDA_CHECK(cudaEventElapsedTime(&elapsed_ms, start, stop));

    bool correct = true;
    for (int i = 0; i < N; ++i) {
        if (h_out[i] != h_in[i] * 2.0f) { correct = false; break; }
    }
    if (!correct) {
        std::fprintf(stderr, "Output validation failed.\n");
        return 1;
    }
    std::printf("PASS: async H2D + kernel + D2H; stream elapsed %.4f ms\n", elapsed_ms);

    CUDA_CHECK(cudaEventDestroy(start));
    CUDA_CHECK(cudaEventDestroy(stop));
    CUDA_CHECK(cudaStreamDestroy(stream));
    CUDA_CHECK(cudaFree(d_in));
    CUDA_CHECK(cudaFree(d_out));
    CUDA_CHECK(cudaFreeHost(h_in));
    CUDA_CHECK(cudaFreeHost(h_out));
}
