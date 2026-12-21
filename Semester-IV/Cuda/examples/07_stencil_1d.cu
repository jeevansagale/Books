// NOT EXECUTED: no nvcc/GPU in the build container.
// Three-point stencil with zero-valued boundaries.
// Build: nvcc -O2 -std=c++17 -arch=sm_120 07_stencil_1d.cu -o stencil
#include "cuda_check.cuh"
#include <cstdio>
#include <vector>

__global__ void stencil3(const float* input, float* output, int n) {
    const int i = blockIdx.x * blockDim.x + threadIdx.x;
    if (i >= n) return;
    const float left  = (i > 0)     ? input[i - 1] : 0.0f;
    const float mid   = input[i];
    const float right = (i + 1 < n) ? input[i + 1] : 0.0f;
    output[i] = left + mid + right;
}

int main() {
    constexpr int N = 100003, BLOCK = 256;
    const int blocks = (N + BLOCK - 1) / BLOCK;
    std::vector<float> input(N), output(N), reference(N);
    for (int i = 0; i < N; ++i) input[i] = static_cast<float>(i % 13);
    for (int i = 0; i < N; ++i)
        reference[i] = input[i] + (i ? input[i - 1] : 0.0f) + (i + 1 < N ? input[i + 1] : 0.0f);

    float *d_input = nullptr, *d_output = nullptr;
    CUDA_CHECK(cudaMalloc(&d_input, N * sizeof(float)));
    CUDA_CHECK(cudaMalloc(&d_output, N * sizeof(float)));
    CUDA_CHECK(cudaMemcpy(d_input, input.data(), N * sizeof(float), cudaMemcpyHostToDevice));
    stencil3<<<blocks, BLOCK>>>(d_input, d_output, N);
    CUDA_LAUNCH_CHECK();
    CUDA_CHECK(cudaDeviceSynchronize());
    CUDA_CHECK(cudaMemcpy(output.data(), d_output, N * sizeof(float), cudaMemcpyDeviceToHost));
    for (int i = 0; i < N; ++i) {
        if (output[i] != reference[i]) {
            std::fprintf(stderr, "Stencil mismatch at %d\n", i);
            return 1;
        }
    }
    std::printf("PASS: three-point stencil over %d elements.\n", N);
    CUDA_CHECK(cudaFree(d_input));
    CUDA_CHECK(cudaFree(d_output));
}
