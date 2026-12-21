#pragma once
#include <cuda_runtime.h>
#include <cstdio>
#include <cstdlib>

// Check synchronous CUDA Runtime API calls and report the source location.
#define CUDA_CHECK(call)                                                     \
    do {                                                                     \
        const cudaError_t err__ = (call);                                    \
        if (err__ != cudaSuccess) {                                          \
            std::fprintf(stderr, "%s:%d CUDA error: %s\n",                 \
                         __FILE__, __LINE__, cudaGetErrorString(err__));     \
            std::exit(EXIT_FAILURE);                                         \
        }                                                                    \
    } while (0)

// Kernel launches are asynchronous: check launch configuration immediately,
// then synchronize at a deliberate boundary to surface execution failures.
#define CUDA_LAUNCH_CHECK() CUDA_CHECK(cudaGetLastError())
