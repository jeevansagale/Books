// NOT EXECUTED: no nvcc/GPU in the build container.
// Build: nvcc -O2 -std=c++17 -arch=sm_120 03_transpose_tiled.cu -o transpose
#include "cuda_check.cuh"
#include <cstdio>
#include <vector>

constexpr int TILE = 32;

__global__ void transpose_naive(const float* input, float* output, int width, int height) {
    const int x = blockIdx.x * blockDim.x + threadIdx.x;
    const int y = blockIdx.y * blockDim.y + threadIdx.y;
    if (x < width && y < height) output[x * height + y] = input[y * width + x];
}

__global__ void transpose_tiled(const float* input, float* output, int width, int height) {
    // +1 padding changes the shared-memory row stride to reduce bank conflicts.
    __shared__ float tile[TILE][TILE + 1];
    const int x = blockIdx.x * TILE + threadIdx.x;
    const int y = blockIdx.y * TILE + threadIdx.y;

    if (x < width && y < height) tile[threadIdx.y][threadIdx.x] = input[y * width + x];
    __syncthreads(); // All producers finish before any thread reads transposed values.

    const int out_x = blockIdx.y * TILE + threadIdx.x;
    const int out_y = blockIdx.x * TILE + threadIdx.y;
    if (out_x < height && out_y < width)
        output[out_y * height + out_x] = tile[threadIdx.x][threadIdx.y];
}

int main() {
    constexpr int W = 1003, H = 777; // Non-multiples test boundary handling.
    const size_t count = static_cast<size_t>(W) * H;
    std::vector<float> input(count), output(count);
    for (size_t i = 0; i < count; ++i) input[i] = static_cast<float>(i % 997);

    float *d_in = nullptr, *d_out = nullptr;
    CUDA_CHECK(cudaMalloc(&d_in, count * sizeof(float)));
    CUDA_CHECK(cudaMalloc(&d_out, count * sizeof(float)));
    CUDA_CHECK(cudaMemcpy(d_in, input.data(), count * sizeof(float), cudaMemcpyHostToDevice));

    const dim3 block(TILE, TILE);
    const dim3 grid((W + TILE - 1) / TILE, (H + TILE - 1) / TILE);
    transpose_tiled<<<grid, block>>>(d_in, d_out, W, H);
    CUDA_LAUNCH_CHECK();
    CUDA_CHECK(cudaDeviceSynchronize());
    CUDA_CHECK(cudaMemcpy(output.data(), d_out, count * sizeof(float), cudaMemcpyDeviceToHost));

    for (int y = 0; y < H; ++y)
        for (int x = 0; x < W; ++x)
            if (output[x * H + y] != input[y * W + x]) {
                std::fprintf(stderr, "Mismatch at input (%d,%d)\n", x, y);
                return 1;
            }
    std::printf("PASS: tiled transpose %dx%d verified.\n", W, H);
    CUDA_CHECK(cudaFree(d_in));
    CUDA_CHECK(cudaFree(d_out));
}
