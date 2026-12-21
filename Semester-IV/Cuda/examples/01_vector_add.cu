// NOT EXECUTED: the document-build environment has no nvcc or visible NVIDIA GPU.
// Build: nvcc -O2 -std=c++17 -arch=sm_120 01_vector_add.cu -o vector_add
// Target: RTX 5050 Laptop (CC 12.0), based on the last reported user environment.
#include "cuda_check.cuh"
#include <algorithm>
#include <chrono>
#include <cmath>
#include <cstdio>
#include <cstdlib>
#include <vector>

__global__ void vector_add(const float* a, const float* b, float* c, int n) {
    const int i = blockIdx.x * blockDim.x + threadIdx.x;
    if (i < n) c[i] = a[i] + b[i]; // One thread owns one output element.
}

// Keep the CPU kernel in a separate non-inlined call so repeated benchmark
// iterations cannot simply be collapsed into one identical final write pass.
#if defined(__GNUC__) || defined(__clang__)
__attribute__((noinline))
#endif
void cpu_vector_add(const float* a, const float* b, float* c, int n) {
    for (int i = 0; i < n; ++i) c[i] = a[i] + b[i];
}

double median_ms(std::vector<double> samples) {
    std::sort(samples.begin(), samples.end());
    const size_t middle = samples.size() / 2;
    if (samples.size() % 2 != 0) return samples[middle];
    return 0.5 * (samples[middle - 1] + samples[middle]);
}

bool matches(const std::vector<float>& actual, const std::vector<float>& expected) {
    for (size_t i = 0; i < actual.size(); ++i) {
        if (std::fabs(actual[i] - expected[i]) > 1e-6f) return false;
    }
    return true;
}

int main() {
    constexpr int N = 1 << 20;
    constexpr int THREADS = 256;
    constexpr int CPU_REPEATS = 8;
    constexpr int GPU_REPEATS = 50;
    constexpr int E2E_REPEATS = 4;
    constexpr int SAMPLES = 7;
    const int blocks = (N + THREADS - 1) / THREADS;
    const size_t bytes = static_cast<size_t>(N) * sizeof(float);

    std::vector<float> a(N), b(N), cpu_out(N), gpu_out(N), reference(N);
    for (int i = 0; i < N; ++i) {
        a[i] = static_cast<float>(i % 101) * 0.25f;
        b[i] = static_cast<float>(i % 37) * 0.50f;
        reference[i] = a[i] + b[i];
    }

    float *d_a = nullptr, *d_b = nullptr, *d_c = nullptr;
    CUDA_CHECK(cudaMalloc(&d_a, bytes));
    CUDA_CHECK(cudaMalloc(&d_b, bytes));
    CUDA_CHECK(cudaMalloc(&d_c, bytes));
    CUDA_CHECK(cudaMemcpy(d_a, a.data(), bytes, cudaMemcpyHostToDevice));
    CUDA_CHECK(cudaMemcpy(d_b, b.data(), bytes, cudaMemcpyHostToDevice));

    // Correctness pass before timing.
    vector_add<<<blocks, THREADS>>>(d_a, d_b, d_c, N);
    CUDA_LAUNCH_CHECK();
    CUDA_CHECK(cudaDeviceSynchronize());
    CUDA_CHECK(cudaMemcpy(gpu_out.data(), d_c, bytes, cudaMemcpyDeviceToHost));
    if (!matches(gpu_out, reference)) {
        std::fprintf(stderr, "Initial GPU correctness check failed.\n");
        return EXIT_FAILURE;
    }

    // CPU compute-only baseline: warm up, then take several samples.
    cpu_vector_add(a.data(), b.data(), cpu_out.data(), N);
    std::vector<double> cpu_samples;
    cpu_samples.reserve(SAMPLES);
    for (int sample = 0; sample < SAMPLES; ++sample) {
        const auto start = std::chrono::steady_clock::now();
        for (int repeat = 0; repeat < CPU_REPEATS; ++repeat)
            cpu_vector_add(a.data(), b.data(), cpu_out.data(), N);
        const auto stop = std::chrono::steady_clock::now();
        const double elapsed = std::chrono::duration<double, std::milli>(stop - start).count();
        cpu_samples.push_back(elapsed / CPU_REPEATS);
    }
    if (!matches(cpu_out, reference)) {
        std::fprintf(stderr, "CPU baseline correctness check failed.\n");
        return EXIT_FAILURE;
    }

    // Warm up the GPU before event timing.
    vector_add<<<blocks, THREADS>>>(d_a, d_b, d_c, N);
    CUDA_LAUNCH_CHECK();
    CUDA_CHECK(cudaDeviceSynchronize());

    cudaEvent_t start_event{}, stop_event{};
    CUDA_CHECK(cudaEventCreate(&start_event));
    CUDA_CHECK(cudaEventCreate(&stop_event));

    // Kernel-only: event time for a batch of launches, divided per launch.
    // Host enqueue gaps can still appear if the CPU submits work too slowly.
    std::vector<double> kernel_samples;
    kernel_samples.reserve(SAMPLES);
    for (int sample = 0; sample < SAMPLES; ++sample) {
        CUDA_CHECK(cudaEventRecord(start_event));
        for (int repeat = 0; repeat < GPU_REPEATS; ++repeat)
            vector_add<<<blocks, THREADS>>>(d_a, d_b, d_c, N);
        CUDA_LAUNCH_CHECK();
        CUDA_CHECK(cudaEventRecord(stop_event));
        CUDA_CHECK(cudaEventSynchronize(stop_event));
        float elapsed_ms = 0.0f;
        CUDA_CHECK(cudaEventElapsedTime(&elapsed_ms, start_event, stop_event));
        kernel_samples.push_back(static_cast<double>(elapsed_ms) / GPU_REPEATS);
    }

    // End-to-end: include both H2D copies, one kernel, completion and D2H.
    std::vector<double> end_to_end_samples;
    end_to_end_samples.reserve(SAMPLES);
    for (int sample = 0; sample < SAMPLES; ++sample) {
        const auto start = std::chrono::steady_clock::now();
        for (int repeat = 0; repeat < E2E_REPEATS; ++repeat) {
            CUDA_CHECK(cudaMemcpy(d_a, a.data(), bytes, cudaMemcpyHostToDevice));
            CUDA_CHECK(cudaMemcpy(d_b, b.data(), bytes, cudaMemcpyHostToDevice));
            vector_add<<<blocks, THREADS>>>(d_a, d_b, d_c, N);
            CUDA_LAUNCH_CHECK();
            CUDA_CHECK(cudaDeviceSynchronize());
            CUDA_CHECK(cudaMemcpy(gpu_out.data(), d_c, bytes, cudaMemcpyDeviceToHost));
        }
        const auto stop = std::chrono::steady_clock::now();
        const double elapsed = std::chrono::duration<double, std::milli>(stop - start).count();
        end_to_end_samples.push_back(elapsed / E2E_REPEATS);
    }
    if (!matches(gpu_out, reference)) {
        std::fprintf(stderr, "End-to-end GPU correctness check failed.\n");
        return EXIT_FAILURE;
    }

    std::printf("PASS: %d elements verified; first result = %.2f\n", N, gpu_out[0]);
    std::printf("CPU compute-only median: %.6f ms\n", median_ms(cpu_samples));
    std::printf("GPU kernel-only median: %.6f ms\n", median_ms(kernel_samples));
    std::printf("GPU end-to-end median: %.6f ms\n", median_ms(end_to_end_samples));
    std::printf("Samples per metric: %d; CPU repeats/sample: %d; GPU launches/sample: %d; end-to-end repeats/sample: %d\n",
                SAMPLES, CPU_REPEATS, GPU_REPEATS, E2E_REPEATS);

    CUDA_CHECK(cudaEventDestroy(start_event));
    CUDA_CHECK(cudaEventDestroy(stop_event));
    CUDA_CHECK(cudaFree(d_a));
    CUDA_CHECK(cudaFree(d_b));
    CUDA_CHECK(cudaFree(d_c));
    return EXIT_SUCCESS;
}
