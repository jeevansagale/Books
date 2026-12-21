cmake_minimum_required(VERSION 3.24)
project(cuda_learning_pilot LANGUAGES CXX CUDA)

set(CMAKE_CXX_STANDARD 17)
set(CMAKE_CXX_STANDARD_REQUIRED ON)
set(CMAKE_CUDA_STANDARD 17)
set(CMAKE_CUDA_STANDARD_REQUIRED ON)

# NVIDIA GeForce RTX 5050 is listed as compute capability 12.0.
# Override with -DCMAKE_CUDA_ARCHITECTURES=<your-supported-arch> if needed.
set(CMAKE_CUDA_ARCHITECTURES 120 CACHE STRING "CUDA SM architecture")

include_directories(${CMAKE_CURRENT_SOURCE_DIR}/examples)

set(CUDA_EXAMPLES
    00_hello_kernel
    00_device_info
    01_vector_add
    02_image_invert
    03_transpose_tiled
    04_reduce_sum
    05_block_scan
    06_histogram
    07_stencil_1d
    08_matmul_naive
    09_matmul_tiled
    10_stream_events
)

foreach(example IN LISTS CUDA_EXAMPLES)
    add_executable(${example} examples/${example}.cu)
    target_compile_options(${example} PRIVATE
        $<$<COMPILE_LANGUAGE:CUDA>:-lineinfo>
    )
endforeach()
