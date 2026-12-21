// NOT EXECUTED: no nvcc/GPU in the build container.
// Build: nvcc -O2 -std=c++17 -arch=sm_120 02_image_invert.cu -o image_invert
#include "cuda_check.cuh"
#include <cstdio>
#include <vector>

__global__ void invert_rgb(const unsigned char* input, unsigned char* output,
                           int width, int height) {
    const int x = blockIdx.x * blockDim.x + threadIdx.x;
    const int y = blockIdx.y * blockDim.y + threadIdx.y;
    if (x >= width || y >= height) return; // Edge blocks contain inactive threads.

    const int base = (y * width + x) * 3;
    output[base + 0] = 255 - input[base + 0];
    output[base + 1] = 255 - input[base + 1];
    output[base + 2] = 255 - input[base + 2];
}

int main() {
    constexpr int W = 640, H = 480, CHANNELS = 3;
    const size_t bytes = static_cast<size_t>(W) * H * CHANNELS;
    std::vector<unsigned char> input(bytes), output(bytes);
    for (size_t i = 0; i < bytes; ++i) input[i] = static_cast<unsigned char>(i % 256);

    unsigned char *d_in = nullptr, *d_out = nullptr;
    CUDA_CHECK(cudaMalloc(&d_in, bytes));
    CUDA_CHECK(cudaMalloc(&d_out, bytes));
    CUDA_CHECK(cudaMemcpy(d_in, input.data(), bytes, cudaMemcpyHostToDevice));

    const dim3 block(16, 16);
    const dim3 grid((W + block.x - 1) / block.x, (H + block.y - 1) / block.y);
    invert_rgb<<<grid, block>>>(d_in, d_out, W, H);
    CUDA_LAUNCH_CHECK();
    CUDA_CHECK(cudaDeviceSynchronize());
    CUDA_CHECK(cudaMemcpy(output.data(), d_out, bytes, cudaMemcpyDeviceToHost));

    for (size_t i = 0; i < bytes; ++i) {
        if (output[i] != static_cast<unsigned char>(255 - input[i])) {
            std::fprintf(stderr, "Mismatch at byte %zu\n", i);
            return 1;
        }
    }
    std::printf("PASS: %dx%d RGB image inverted (%zu bytes).\n", W, H, bytes);
    CUDA_CHECK(cudaFree(d_in));
    CUDA_CHECK(cudaFree(d_out));
}
