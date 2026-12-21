::: {.cover}
# CUDA GPU PROGRAMMING
## From vector addition to optimized GPU kernels

**Track:** GPU Programming · CUDA C++ · Architecture / Systems / HPC  
**Audience:** Computer Engineering · strong C/C++ background  
**Platform:** Arch Linux · NVIDIA GeForce RTX 5050 Laptop  
**Target toolkit:** CUDA Toolkit 13.5.x · **Target architecture:** compute capability 12.0 (`sm_120`)  
**Starting point:** vector-add kernel already completed  
**Version:** 1.3 · **Prepared:** 21 December 2026  
**Production method:** `create_pdf.zip` educational-PDF workflow · coverage matrix · rendered-page QA  
**Execution status:** CPU reference checks executed; CUDA source files not compiled or run in this document-build environment (no `nvcc`, NVIDIA driver tools or visible GPU).

**Outcome:** understand the GPU execution and memory model, write correct kernels, measure them properly, optimize with profiler evidence, and connect CUDA to graphics and ML workloads.
:::

## How to use this guide

Follow the modules in order. Your vector-add kernel is treated as prior knowledge, so setup is a verification step—not a beginner reset. Every module ends with a small build target and five interview checks. The accompanying `examples/` directory contains CUDA C++ source files; `verify_reference.py` independently checks the mathematics and indexing on the CPU. It does **not** execute CUDA kernels.

## Your starting environment

The last reported machine state used for this guide was Arch Linux, an NVIDIA RTX 5050 Laptop GPU with 8 GiB VRAM, driver 620.73.04 and `nvcc` 13.5.79. NVIDIA's current compute-capability table lists the GeForce RTX 5050 under **compute capability 12.0** [R2]. These are the last reported values, not a fresh probe of your laptop; re-run the commands in Module 0 before compiling.

| Item | Target / last reported value | Verify |
|---|---|---|
| GPU | GeForce RTX 5050 Laptop | `nvidia-smi` |
| Compute capability | 12.0 (`sm_120`) | `deviceQuery` / `cudaGetDeviceProperties` |
| Driver | 620.73.04 (last reported) | `nvidia-smi` |
| CUDA compiler | 13.5.79 (last reported) | `nvcc --version` |
| Linux | Arch Linux | `uname -r` |
| Main language | CUDA C++ / C++17 examples | `nvcc -std=c++17 ...` |

**Version distinction:** `nvidia-smi`'s `CUDA Version` field reports the highest CUDA version supported by the installed driver; it does not prove which toolkit/compiler is installed. Use `nvcc --version` to identify the compiler toolkit. CUDA 13.5 release notes list the CUDA 13.5 driver branch as R620 [R1].

## Roadmap and coverage

| Module | Core topics | Study estimate | Mini-project / acceptance |
|---:|---|---:|---|
| 0 | Arch setup, compiler, driver, tools | 2–3 h | Hello kernel; print device properties |
| 1 | SIMT, threads, blocks, grids, indexing, warps | 3–4 h | Vector add review; 2D RGB image inversion |
| 2 | Registers, global/shared/constant/local memory, coalescing, banks, pinned and managed memory | 5–7 h | Naive vs tiled matrix transpose; exact output match |
| 3 | Map, reduction, scan, histogram, stencil, atomics | 4–6 h | Reduction, one-block scan, 256-bin histogram |
| 4 | Naive GEMM, tiled GEMM, register reuse, arithmetic intensity, Roofline | 6–8 h | Compare correct matrix products; benchmark against cuBLAS later |
| 5 | Profiling, divergence, occupancy, streams, events, async copies | 5–7 h | Optimize one measured bottleneck; retain profiler evidence |
| 6 | Warp shuffles, Cooperative Groups, Tensor Cores, CUDA Graphs, multi-GPU | 4–6 h | Fast softmax/layernorm or a graph-captured repeated pipeline |
| 7 | Thrust, CUB, cuBLAS, cuDNN, Triton, PyTorch custom ops | 3–4 h | Replace a hand-written primitive with a library baseline |
| 8 | OpenGL/Vulkan compute, CUDA–OpenGL interop | 3–5 h | CUDA-updated particle or vertex buffer |
| 9 | Capstone and portfolio engineering | 6–10 h | Image-processing pipeline, N-body or ray-tracing component; CPU/GPU benchmarks |

**Planning estimate:** approximately 41–60 focused hours for the modules, excluding extended driver/toolchain troubleshooting and capstone polish. Your vector-add baseline is already complete; treat Module 0 as an environment verification pass, not a beginner reset.

---

# Module 0 — Verify the CUDA environment

> **Module outcome:** Verify a working CUDA installation without disturbing the NVIDIA driver; identify the host, device, compiler, and target architecture.


## 0.1 What runs where?

CUDA is a heterogeneous programming platform. The **host** is the CPU and its system memory. The **device** is the GPU and its device memory. Host code allocates and transfers data, launches kernels and synchronizes. A **kernel** is a function launched for execution by many GPU threads [R3].

![Figure 1. Heterogeneous CPU and GPU system](diagrams/hardware.svg){width=100%}

| Layer | Responsibility |
|---|---|
| C++ host program | Input generation, allocation, copies, launch configuration, validation |
| CUDA Runtime API | `cudaMalloc`, `cudaMemcpy`, events, streams, synchronization |
| NVCC | Compiles host and device portions of CUDA C++ |
| NVIDIA driver | Loads and schedules device work, manages device access |
| GPU | Executes thread blocks on its SMs |

## 0.2 Arch Linux verification commands

Do not replace a working driver/toolkit just to follow a tutorial's version. First inspect the current installation and package state:

```bash
nvidia-smi
nvcc --version
nvcc --list-gpu-arch
nvcc --list-gpu-code
pacman -Q cuda nvidia-utils nvidia-open nsight-compute nsight-systems 2>/dev/null
command -v compute-sanitizer nsys ncu cuda-gdb

# Optional portability tools (only relevant when testing AMD/HIP code)
command -v hipcc rocprof rocprofv3
```

On Arch Linux, `cuda` is available in the official **Extra** repository. The package installs the toolkit under `/opt/cuda`; the ArchWiki documents the driver/runtime separation and development setup [R16, R17]. As checked on 21 December 2026, Arch lists `cuda` 13.5.1-1; the package version is not the same notation as the compiler version printed by `nvcc --version` [R16].

If the toolkit is genuinely missing and your NVIDIA driver is already installed and compatible, the official-repository install command is:

```bash
# Install only after reviewing the package transaction.
sudo pacman -S cuda
```

`nsight-compute` and `nsight-systems` are optional packages in Arch's CUDA packaging; install them only when you are ready to profile because they are large tools [R18, R19]. Do not change kernel modules or driver packages just to make a tutorial build. Avoid AUR alternatives when the official package is available. If `compute-sanitizer`, `nsys` or `ncu` is missing, record it as unavailable rather than assuming it is on `PATH`.

### Architecture targeting

For the RTX 5050 (CC 12.0), the examples target `sm_120`:

```bash
nvcc -O2 -std=c++17 -arch=sm_120 examples/00_hello_kernel.cu -o hello_kernel
./hello_kernel
```

Expected shape of output (the exact device name and reported properties depend on the machine):

```text
Hello from the GPU: block 0, thread 0
```

If NVCC rejects `sm_120`, inspect `nvcc --list-gpu-arch` and the installed toolkit release before changing flags. Do not silently compile for a different architecture and assume the same feature/performance behavior. The `hipcc`/`rocprofv3` checks above are optional portability probes; they are not part of this NVIDIA CUDA build.

### Build all examples with CMake

```bash
cmake -S . -B out/cmake-build \
  -DCMAKE_BUILD_TYPE=Release \
  -DCMAKE_CUDA_ARCHITECTURES=120
cmake --build out/cmake-build -j
```

The source files are separate executables. Run `00_device_info` first, then `01_vector_add`.

## 0.3 The first CUDA program

Important launch syntax:

```cpp
kernel<<<grid, block, dynamic_shared_bytes, stream>>>(arguments);
```

| Part | Meaning |
|---|---|
| `grid` | Number/dimensions of blocks |
| `block` | Number/dimensions of threads in each block |
| `dynamic_shared_bytes` | Optional dynamic shared-memory bytes per block |
| `stream` | Optional CUDA stream; omitted means default stream behavior |
| `arguments` | Kernel parameters, usually pointers and sizes |

`__global__` marks a kernel entry point callable from host code (and, in supported cases, device code). `__device__` marks device-callable functions. `__host__` marks host functions. These annotations affect where a function executes and where it can be called [R3].

**Mini-project:** run `00_device_info.cu` and save the output in `notes/device-info.txt`. Acceptance: device count, name, compute capability, SM count and total global memory are recorded.

**Module 0 cheat table:**

| Need | Command / API |
|---|---|
| Driver + device | `nvidia-smi` |
| Toolkit compiler | `nvcc --version` |
| Target architecture | `-arch=sm_120` |
| Device properties | `cudaGetDeviceProperties` |
| Optional AMD compiler | `hipcc --version` (only for HIP portability work) |
| Optional AMD profiler | `rocprofv3 --help` (tool availability/version varies) |

**Interview checks:** What does `nvcc` compile? What does `nvidia-smi`'s CUDA Version mean? What is the host? What is a kernel? Why select `sm_120` explicitly?

### Read the version reports correctly

Do not compare the version strings from these tools as if they reported the same component:

| Check | What it tells you | What it does not prove |
|---|---|---|
| `nvidia-smi` → CUDA Version | Highest CUDA driver API level reported as supported by the installed driver | Which toolkit compiler is installed |
| `nvcc --version` | Installed CUDA compiler/toolkit release | That the driver supports every binary target you might request |
| `nvcc --list-gpu-code` | GPU code-generation targets accepted by this compiler | That your physical GPU is present or accessible |

Record the actual command output in your lab notes. Never copy a version string from another machine or infer toolkit version from the `nvidia-smi` CUDA label.

---

# Module 1 — SIMT execution model

> **Module outcome:** Trace a launch from grid to warp to thread; calculate 1D/2D indices; select a safe launch shape and synchronize correctly.


## 1.1 Grid → block → warp → thread

A kernel launch creates a **grid** of **thread blocks**. Each block contains threads. Hardware groups threads into **warps of 32 lanes** for SIMT execution. A block runs on one SM; blocks are independently scheduled, and ordinary blocks must not assume an execution order [R4].

![Figure 2. CUDA execution hierarchy](diagrams/execution.svg){width=98%}

| Level | CUDA identifier | Role |
|---|---|---|
| Grid | `gridDim` / `blockIdx` | All blocks created by one kernel launch |
| Block | `blockDim` / `blockIdx` | Cooperative group scheduled on one SM |
| Thread | `threadIdx` | Own instruction state and per-thread data |
| Warp | 32 lanes | Hardware scheduling/execution group under SIMT |
| SM | Hardware multiprocessor | Schedules resident warps and executes instructions |

**SIMT** means Single Instruction, Multiple Threads. Threads in a warp execute the same instruction stream when their paths agree, but each thread has its own registers and logical state. If lanes take different branches, the warp may execute the different paths with inactive lanes masked. This is **warp divergence**; it is not automatically a correctness error, but it can reduce useful work per issued instruction [R4].

## 1.2 One-dimensional indexing

The standard one-dimensional global index is:

**Global index:** `i = blockIdx.x * blockDim.x + threadIdx.x`

Example: `blockDim.x = 256`, `blockIdx.x = 2`, `threadIdx.x = 7` gives `i = 519`. The first thread in block 2 begins at index 512.

Grid size for N elements:

**Grid size:** `blocks = (N + threadsPerBlock - 1) / threadsPerBlock` (integer division).

Always guard the tail:

```cpp
const int i = blockIdx.x * blockDim.x + threadIdx.x;
if (i < n) output[i] = input[i];
```

For N = 1000 and 256 threads per block, the grid has 4 blocks and launches 1024 logical threads. The last 24 lanes are out of range and must not access the arrays.

## 1.3 Two-dimensional indexing

For an image or matrix:

```cpp
const int x = blockIdx.x * blockDim.x + threadIdx.x;
const int y = blockIdx.y * blockDim.y + threadIdx.y;
if (x < width && y < height) {
    const int index = y * width + x; // row-major
}
```

`x` moves across columns; `y` moves down rows. For RGB bytes, the byte offset is `(y * width + x) * 3`.

**Worked trace — 640 × 480 RGB image:** with `block=(16,16)`, the grid is `(40,30)`. For `blockIdx=(2,1)` and `threadIdx=(5,7)`, the pixel is `x=2×16+5=37`, `y=1×16+7=23`. Its row-major pixel index is `23×640+37=14,757`; its first RGB byte is at offset `14,757×3=44,271`. This thread owns exactly that pixel; adjacent `threadIdx.x` lanes own adjacent pixels.

## 1.4 Launch configuration and occupancy basics

The launch configuration chooses the shape of a grid and each block. For a flat array of N elements, choose a block width B and compute `grid.x = ceil(N / B)`. A common starting experiment is 128 or 256 threads per block, but the best choice depends on register use, shared-memory use, workload size and the GPU. For a 2D image, use a 2D block such as `dim3(16, 16)` and compute grid dimensions independently for width and height.

A block is assigned to one SM. The number of blocks that can be resident at once is constrained by maximum resident blocks, threads and warps, registers allocated per thread/block, and shared memory per block. **Occupancy** is the ratio of active warps on an SM to the maximum supported active warps. It helps describe latency-hiding capacity, but maximizing occupancy is not the same as maximizing speed. Measure the kernel and use the occupancy calculator/profiler when resource limits matter [R5, R9].

| Launch decision | First check | Why |
|---|---|---|
| Block size | Work per thread and warp alignment | Affects scheduling granularity and resource allocation |
| Grid size | Enough blocks to cover N and expose parallel work | Too few blocks can leave SMs idle |
| Shared memory | Bytes per block, including padding | Can limit resident blocks |
| Registers | Compiler register count per thread | High register use can reduce resident warps or spill |

**Example:** for N = 1000 and B = 256, use `grid.x = (1000 + 255) / 256 = 4`. The kernel launches 1024 logical threads; 24 tail threads fail the bounds check and do no load/store. A launch does not guarantee that all blocks execute simultaneously or in block-index order. The GEMM example also uses two-dimensional launch geometry; a volume kernel extends the same rule independently across x, y and z.

## 1.5 Synchronization scope

`__syncthreads()` is a block-wide barrier: every non-exited thread in the block must reach the same barrier point before any participating thread proceeds. It also orders prior shared/global memory accesses as specified for the block barrier. It does not synchronize arbitrary blocks in a grid. A block cannot wait for another ordinary block and assume it has already run; the scheduler is free to choose block order [R3, R4].

**Critical rule:** every non-exited thread in a block must reach the same block barrier in a valid, convergent way. Do not put `__syncthreads()` inside a branch that only some block threads take. For kernels using barriers, mask invalid work instead of returning early before the barrier.

## 1.6 Code: 2D image inversion

`02_image_invert.cu` assigns one thread to one pixel. It inverts each of the three colour channels: `out = 255 - in`. The `x/y` bounds check handles partial blocks such as a 640×480 image when the block shape does not divide the dimensions exactly.

```bash
nvcc -O2 -std=c++17 -arch=sm_120 examples/02_image_invert.cu -o image_invert
./image_invert
```

Expected output: `PASS: 640x480 RGB image inverted (921600 bytes).` This is an expected result from the deterministic test logic, not a GPU execution result from this document build.

**Mini-project:** modify the kernel to convert RGB to grayscale using `0.299R + 0.587G + 0.114B`; clamp/round to an 8-bit output and verify against a CPU implementation.

**Module 1 cheat table:**

| Identifier | Meaning |
|---|---|
| `threadIdx` | Thread coordinate inside a block |
| `blockIdx` | Block coordinate inside a grid |
| `blockDim` | Threads per block |
| `gridDim` | Blocks per grid |

**Interview checks:** What is a warp? How is `i` calculated? Why use ceiling division? Can blocks assume a fixed launch order? What does `__syncthreads()` synchronize?

---

# Module 2 — CUDA memory model

> **Module outcome:** Choose memory spaces by scope and lifetime; reason about coalescing and bank conflicts; implement and validate a tiled transpose.


## 2.1 The mental model

CUDA exposes memory spaces with different **scope**, **lifetime**, **capacity** and **access cost**. Do not memorize only a speed ranking; understand who can access a space and how long its contents remain valid [R5].

![Figure 3. CUDA memory spaces and scope](diagrams/memory.svg){width=98%}

| Space | Scope / lifetime | Typical use | Important detail |
|---|---|---|---|
| Registers | One thread / kernel | Scalars, accumulators, indices | Fast on-chip storage; register pressure limits active warps |
| Shared | One block / kernel | Reuse data, tile exchange, block reduction | On-chip scratchpad shared by block threads; synchronize accesses |
| Global | Grid / allocation lifetime | Main arrays and tensors | Large device-memory space visible to device threads |
| Constant | Grid / application allocation | Read-only parameters shared across threads | Efficient when lanes read the same address; update from host between uses |
| Local | One thread / kernel | Per-thread arrays or register spills | Logical scope is private, but physical storage is generally device memory—not a fast per-thread SRAM |
| Texture / read-only path | Device read access | Spatial or cached read patterns | Use only when its access behavior matches the workload |
| Managed memory | Unified address space | Simplified CPU/GPU data sharing | Runtime manages migration; convenience does not guarantee best performance |

**L1 and L2:** L1 is associated with an SM; L2 is shared across the GPU. Shared memory and L1 use related on-chip resources on current NVIDIA architectures. Exact capacities/configuration depend on compute capability [R5].

## 2.2 Global-memory coalescing

A warp's memory requests are most efficient when adjacent lanes access adjacent addresses. Consider 32 lanes loading `A[base + lane]`: the addresses form a contiguous region and can be served with fewer memory transactions than a large-stride access pattern. The exact transaction count depends on access size, alignment, cache state and architecture.

| Pattern | Addresses by lanes | Likely effect |
|---|---|---|
| Contiguous | `A[0], A[1], A[2], ...` | Coalesced access |
| Strided | `A[0], A[32], A[64], ...` | More memory sectors/transactions may be required |
| Broadcast | All lanes read `constant[0]` | Constant cache can broadcast one address efficiently |

## 2.3 Shared memory and bank conflicts

Shared memory is a programmer-managed block-local scratchpad. Threads load a tile from global memory, synchronize, reuse the tile, synchronize before overwriting it, then move to the next tile. If multiple lanes access different words in the same memory bank, a bank conflict may serialize service. The layout and exact behavior depend on the access width and architecture.

For a 32-bank shared-memory layout with 32-bit words, a warp reading `tile[lane][fixed_column]` from a row-major `tile[32][32]` accesses addresses separated by 32 words. Those addresses map to the same bank, creating a 32-way conflict. Changing the second dimension to 33 makes the stride 33 words; `(lane × 33 + fixed_column) mod 32` visits distinct banks. The transpose example therefore uses `tile[TILE][TILE + 1]` rather than a square tile. This classic padding fixes that access pattern; it is not a universal magic constant for every layout or data width [R5].

## 2.4 Pinned and managed memory

- **Pinned/page-locked host memory** stays resident in physical RAM for the allocation lifetime. It is useful for DMA transfers and is required for host-memory transfers to overlap asynchronously in the usual `cudaMemcpyAsync` path. It is a scarce system resource; do not pin huge allocations unnecessarily [R6].
- **Unified/managed memory** (for example `cudaMallocManaged`) gives CPU and GPU code a unified pointer address and lets the runtime manage data migration/coherence. It can simplify correctness and prototyping. Explicit device memory and copies may still be preferable for predictable high-performance pipelines [R7].
- **Local memory** is not the same as host stack memory and is not guaranteed to be on-chip. Large per-thread arrays or excessive register use can spill to local memory, increasing traffic.

## 2.5 Code: naive vs tiled transpose

A naive transpose reads rows contiguously but writes columns with a stride. The tiled version loads a small tile into shared memory, synchronizes, then writes the transposed tile with contiguous output lanes. The example uses a 1003×777 input to test non-divisible edges.

```bash
nvcc -O2 -std=c++17 -arch=sm_120 examples/03_transpose_tiled.cu -o transpose
./transpose
```

The source includes both `transpose_naive` and `transpose_tiled`; switch the launched kernel to compare them. Record both kernel time and correctness. Do not assume the tiled version is faster for every matrix size—small workloads may be launch-bound.

**Mini-project:** implement a 2D box blur twice: direct global loads, then a shared-memory tile with halo pixels. Compare outputs exactly (for integer arithmetic) or within tolerance (for floating-point arithmetic).

**Module 2 cheat table:**

| Pattern | Preferred memory idea |
|---|---|
| Per-thread scalar | Registers |
| Reuse inside a block | Shared memory |
| Large arrays / tensors | Global memory |
| Async H2D/D2H | Pinned host memory + stream |

**Interview checks:** Which memory is private to a thread? What is the lifetime of shared memory? What is coalescing? Why can shared-memory banks conflict? Why can pinned memory help `cudaMemcpyAsync`?

---

# Module 3 — Core parallel patterns

> **Module outcome:** Recognize map, reduction, scan, histogram, stencil, scatter/gather, and atomic-update patterns; explain their synchronization needs.


Most CUDA kernels are compositions of a few reusable patterns. Recognizing the pattern is more valuable than memorizing one kernel.

| Pattern | Input → output | Common examples |
|---|---|---|
| Map | Each item transforms independently | Vector add, image transform |
| Reduction | Many values → one/few summaries | Sum, min/max, norm, dot product |
| Scan | Each position gets a prefix result | Prefix sum, compaction offsets |
| Histogram | Values → counts per bin | Pixel histogram, token counts |
| Stencil | Each output uses a local neighborhood | Blur, finite difference, convolution |
| Scatter/gather | Threads write/read indexed destinations | Sparse operations, graph traversal |
| Atomics | Serialized update to one shared location | Histogram counters, work queues |

## 3.1 Reduction

A sum reduction combines values in stages. A block first loads values into shared memory, then pairs threads to combine partial sums. The number of active participants halves each round. Each block emits one partial sum; a second stage combines those partials. The supplied example performs the block stage on GPU and combines the small partial array on CPU so the code stays focused.

```text
Input:  [a0 a1 a2 a3 a4 a5 a6 a7]
Stage1: [a0+a1, a2+a3, a4+a5, a6+a7]
Stage2: [(a0+a1)+(a2+a3), (a4+a5)+(a6+a7)]
Stage3: [total]
```

`04_reduce_sum.cu` uses shared memory and `__syncthreads()`. It chooses a power-of-two block size to simplify the reduction tree. Production code should consider warp-level primitives or CUB, and should handle larger multi-stage reductions on the GPU.

## 3.2 Scan / prefix sum

An **inclusive scan** outputs `y[i] = x[0] + ... + x[i]`. An **exclusive scan** outputs `y[i] = x[0] + ... + x[i-1]`, with an identity at position 0. The example `05_block_scan.cu` implements a simple Hillis–Steele scan for one block (N ≤ 256) using two shared-memory buffers. It is for learning, not a scalable multi-block implementation. For production device-wide scan, use CUB `DeviceScan` or Thrust scan primitives [R8].

## 3.3 Histogram and atomics

A histogram increments the bin associated with each input value. Many threads may target the same bin, creating a write race if they use ordinary `hist[bin]++`. `atomicAdd` makes the update indivisible with respect to other atomic updates to that location. Heavy contention can still serialize updates. The example builds a per-block shared histogram first, then merges its 256 counters into global memory using atomics.

## 3.4 Stencil

A stencil computes each output from its neighborhood. `07_stencil_1d.cu` computes `out[i] = in[i-1] + in[i] + in[i+1]`, treating out-of-range neighbors as zero. The first version uses simple global loads. Optimize only after profiling; a shared-memory halo tile is the next step.

**Mini-project:** create a grayscale histogram with 256 bins and validate that the sum of the bin counts equals the number of pixels. Try global atomics, then block-local shared histograms; compare correctness and timings.

**Module 3 cheat table:**

| Pattern | Core operation |
|---|---|
| Map | One/few independent outputs per thread |
| Reduction | Combine many values |
| Scan | Prefix results at every position |
| Histogram | Count values per bin |
| Stencil | Reuse a local neighborhood |

**Interview checks:** What is the difference between reduction and scan? Why does `hist[bin]++` race? What does `atomicAdd` guarantee? What is a stencil halo? Why might CUB beat a first custom scan?

---

# Module 4 — Matrix multiplication and tiled GEMM

> **Module outcome:** Derive a matrix product; understand tiled data reuse, register accumulators, arithmetic intensity, and Roofline limits.


## 4.1 The operation

For row-major matrices `A[M,K]` and `B[K,N]`, the output is `C[M,N]`:

**Element definition:** `C[row, col] = sum(k = 0..K-1) A[row, k] * B[k, col]`.

A direct implementation assigns one thread to each output element. That thread loops through K and accumulates the dot product. It is easy to reason about, but the same A and B values are loaded repeatedly by different output threads.

**Worked 2×2 example:**

```text
A = [[1, 2], [3, 4]]
B = [[5, 6], [7, 8]]

C[0,0] = 1*5 + 2*7 = 19
C[0,1] = 1*6 + 2*8 = 22
C[1,0] = 3*5 + 4*7 = 43
C[1,1] = 3*6 + 4*8 = 50

C = A * B = [[19, 22], [43, 50]]
```

This is the mathematical contract both the naive and tiled kernels must satisfy. The CPU verifier independently computes and asserts this matrix before any CUDA implementation is trusted.

## 4.2 Why tiling works

A block computes a `TILE × TILE` region of C. It cooperatively loads a tile of A and B into shared memory. Each loaded value is reused by multiple multiply-adds before the next tile is loaded. Each output thread keeps its partial sum in a register.

![Figure 4. Tiled matrix multiplication data reuse](diagrams/tiled_matmul.svg){width=98%}

The tiled kernel uses two barriers per K-tile:

1. after shared loads, so all threads see the loaded tiles;
2. after multiply-accumulate work, so no thread overwrites the shared tiles while another still reads them.

Out-of-range values in partial edge tiles are replaced with zero. This makes dimensions not divisible by TILE safe.

## 4.3 Arithmetic intensity and Roofline

Arithmetic intensity (AI) is work divided by memory traffic:

**Arithmetic intensity:** `AI = floating-point operations / bytes transferred` (FLOP/byte).

A simplified Roofline bound is:

**Simplified Roofline bound:** `P <= min(P_peak, BW_peak * AI)`.

where `P_peak` is peak compute throughput and `BW_peak` is peak memory bandwidth. This is a model, not a measured prediction; real kernels also face occupancy, instruction, launch, cache and synchronization limits. Nsight Compute provides Roofline charts to help compare measured arithmetic intensity with achieved throughput [R10].

For a square FP32 GEMM, if each of A, B and C is transferred once in the idealized minimum-traffic model, the arithmetic intensity is approximately `2N³ / (3N² × 4) = N/6 FLOP/byte`. Actual traffic depends on caching and implementation. The Python checker computes this illustrative value for N=64 as 10.6667 FLOP/byte.

## 4.4 Register blocking: reuse within a thread

The tiled kernel gives each thread one output accumulator. **Register blocking** goes one step further: each thread computes a small rectangle of output values and keeps several accumulators in registers. While a thread holds one A value, it can reuse it across several output columns; while it holds one B value, it can reuse it across several output rows. This reduces repeated operand loads and can increase arithmetic intensity.

A thread tile of `R_M × R_N` requires `R_M × R_N` accumulators, plus operand fragments and indices. That raises register demand. Too large a register tile can reduce the number of active warps or cause spills to local memory. Choose a small tile first, inspect compiler register usage and profiler metrics, then benchmark. The supplied `09_matmul_tiled.cu` is a shared-memory baseline with one output per thread; register blocking is the next optimization, not something that file already implements.

| Kernel stage | Data reused | Where it is held |
|---|---|---|
| Naive GEMM | Little explicit reuse | Registers hold one output accumulator; operands are repeatedly loaded |
| Shared-memory tiled GEMM | A/B tiles reused by threads in a block | Shared memory + one accumulator per thread |
| Register-blocked tiled GEMM | A/B fragments reused across multiple outputs per thread | Shared memory + multiple per-thread register accumulators |

## 4.5 Code progression

**Code progression:** `08_matmul_naive.cu` computes a direct dot product per output thread; `09_matmul_tiled.cu` reuses shared-memory tiles and keeps one output accumulator per thread.
- Next step: compare both against `cublasSgemm` for identical input shapes, data types, layout, and correctness tolerance.

```bash
nvcc -O2 -std=c++17 -arch=sm_120 examples/08_matmul_naive.cu -o matmul_naive
nvcc -O2 -std=c++17 -arch=sm_120 examples/09_matmul_tiled.cu -o matmul_tiled
```

The sample dimensions are deliberately not multiples of 16; this exercises boundary masks. Do not add a performance claim to a README until you have run repeated, synchronized measurements on your GPU.

**Next optimizations:** coalesced loads, register blocking (each thread computes multiple outputs), warp-level matrix instructions/Tensor Cores where appropriate, pipelined tile movement, and shape-specific tuning. Tile size is a resource trade-off: larger tiles may increase reuse but also consume more shared memory/registers and reduce active blocks.

**Mini-project:** benchmark naive and tiled GEMM over several M/N/K shapes. Record the median kernel time, effective GFLOP/s (`2MNK / seconds / 1e9`), correctness error, compiler flags and GPU clock/power state. Compare to cuBLAS as the library baseline.

**Module 4 cheat table:**

| Concept | Recall |
|---|---|
| GEMM | `C = A × B` |
| Tile | Reuse a submatrix in shared memory |
| Accumulator | Partial output kept in registers |
| Roofline | Compute bound vs bandwidth × AI |

**Interview checks:** What is the per-thread work in naive GEMM? Why use shared memory? Why are there two barriers per tile? Define arithmetic intensity. Why is 16×16 not universally optimal?

---

# Module 5 — Performance engineering

> **Module outcome:** Separate CPU, kernel-only, end-to-end, and application timings; profile first and optimize from measured bottlenecks.


The hardware model from Module 0 is the same model you profile: the CPU submits work, the GPU schedules blocks onto SMs, warps issue instructions, and memory movement feeds the arithmetic. Keep this picture in view when diagnosing a slowdown.

![Figure 5. Hardware mental model revisited for profiling](diagrams/hardware.svg){width=92%}

## 5.1 Profile before changing code

Use an evidence-driven loop:

1. establish a correct baseline;
2. measure end-to-end application time;
3. use Nsight Systems to locate CPU gaps, transfers, synchronization and kernel launches;
4. use Nsight Compute on the dominant kernel to inspect memory, compute, occupancy and instruction behavior;
5. change one thing;
6. rerun correctness checks and repeat the same measurement.

NVIDIA's current triage guidance recommends using Nsight Systems first when the limiting kernel/workload is unclear, then Nsight Compute for kernel analysis; focus on the largest measured limiter and re-profile each targeted change [R9].

## 5.2 Correct benchmarking

GPU launches are asynchronous: the host call may return before the kernel finishes. Timing the host launch call alone does not measure device execution.

| Measurement | Include | How |
|---|---|---|
| CPU compute-only | CPU algorithm, same data and output | `std::chrono`; repeat and use median |
| GPU kernel-only | Kernel execution in a stream | CUDA events around launches; sync the stop event |
| GPU end-to-end | H2D + kernel + D2H + required synchronization | Host timer around full pipeline or separate events per stage |
| Application | Allocation, preprocessing, transfers, kernels, postprocessing | Nsight Systems / application timer |

**Required controls:** warm up the GPU, synchronize before stopping the timer, repeat many times, report median or distribution, keep input sizes and precision identical, separate kernel-only from end-to-end, and note clocks/temperature/power. For tiny workloads, launch and transfer overhead may make CPU execution faster. This is a valid result.

CUDA events are designed for stream timing: record a start event, enqueue work, record stop, synchronize stop, then query elapsed time [R11]. `01_vector_add.cu` includes CPU compute-only timing, kernel-only CUDA-event timing and end-to-end H2D+kernel+D2H timing.

## 5.3 Profiling commands

```bash
# Application timeline: CPU, CUDA API, copies, kernels and streams
nsys profile --trace=cuda,nvtx -o reports/vector_add ./vector_add

# Kernel analysis (use a focused run; exact options vary by Nsight version)
ncu --set full -o reports/vector_add_ncu ./vector_add

# Add source line information for source-correlated analysis
nvcc -O2 -lineinfo -std=c++17 -arch=sm_120 examples/09_matmul_tiled.cu -o matmul_tiled
```

Nsight Systems exposes CUDA API and GPU workload traces on a timeline [R12]. Nsight Compute provides kernel-level metrics and guided analysis [R9, R10]. Profiling changes execution behavior; compare absolute kernel/application durations and keep capture settings stable.

## 5.4 Optimization levers

| Bottleneck | Symptom / evidence | Typical experiment |
|---|---|---|
| Low memory efficiency | High memory traffic, poor coalescing | Reorder data mapping; tile/reuse data |
| Low occupancy | Too few resident warps/blocks due to registers or shared memory | Reduce per-thread resources; retune block/tile size |
| Warp divergence | Lanes in a warp follow different paths | Reorganize work/data; reduce divergent control where practical |
| Launch overhead | Many tiny kernels and CPU gaps | Fuse kernels when justified; CUDA Graphs for repeated launch sequences |
| Transfer bottleneck | Copy stages dominate the timeline | Reduce bytes; batch; pinned memory and streams |
| Atomic contention | Many updates target same address | Local aggregation, privatized histograms, hierarchical reduction |
| Instruction bottleneck | Low memory pressure but poor issue/throughput | Simplify operations; inspect generated code and dependencies |

**Occupancy** is the ratio of active warps to the hardware maximum for an SM under the current resource allocation. When one warp waits on a long-latency operation (often memory), the scheduler can issue instructions from another ready warp; this is latency hiding. Higher occupancy can provide more eligible warps, but maximum occupancy is not the goal by itself. A lower-occupancy kernel can win if each thread does more useful work or has better data reuse. Use profiler evidence.

## 5.5 Streams and asynchronous copies

A **stream** is an ordered sequence of CUDA operations. Operations in a stream execute in order; different streams may overlap when hardware and dependencies permit. `cudaMemcpyAsync` can overlap host/device transfers with other work when the host buffers are pinned/page-locked. With pageable host memory, an asynchronous copy may revert to synchronous behavior for the host buffer [R6].

`10_stream_events.cu` demonstrates one stream with pinned host allocations, H2D copy, a scale kernel, D2H copy and event timing. It is a timing/ordering example; it does not prove overlap because it uses one stream and one chunk. A real overlap experiment needs multiple independent chunks/streams and hardware copy-engine support.

**Mini-project:** profile the tiled GEMM. Identify one measured limiter, make one targeted change, and include before/after reports. Acceptance: no correctness regression, repeatable median timing, and an explanation supported by profiler evidence.

**Module 5 cheat table:**

| Tool / method | Use |
|---|---|
| CUDA events | Kernel/stream timing |
| Nsight Systems | Whole-app timeline |
| Nsight Compute | Kernel metrics |
| Compute Sanitizer | Correctness hazards |

**Interview checks:** Why can host timing under-report kernel time? What is the difference between kernel-only and end-to-end? What is occupancy? When does pinned memory matter? Which profiler answers timeline questions and which one answers kernel questions?

### Read profiler evidence without guessing

| Observation | Next question | Avoid this conclusion |
|---|---|---|
| Low achieved memory throughput | Are accesses coalesced? Is the workload large enough? Is the kernel compute-bound? | “The GPU memory is slow.” |
| Low active/eligible warps | Are registers or shared memory limiting residency? Are warps stalled on dependencies? | “Maximum occupancy will always be faster.” |
| High launch/API gaps in Systems | Are kernels too small, serially submitted or synchronizing too often? | “The kernel needs more threads.” |
| High kernel duration in Compute | Which source-correlated stalls, memory operations or instruction groups dominate? | “One metric alone identifies the fix.” |

Use the timeline to locate *where* time goes, then kernel metrics to explain *why*. Change one measured factor and repeat the same correctness and timing protocol.

---

# Module 6 — Advanced CUDA

> **Module outcome:** Explain warp shuffles, Cooperative Groups, Tensor Cores, CUDA Graphs, pipelines, and multi-GPU constraints.


## 6.1 Warp-level primitives

A warp shuffle exchanges register values between lanes without first writing to shared memory. For example, `__shfl_down_sync(mask, value, delta)` reads the value from a lane `delta` positions higher. This supports a tree reduction inside one warp.

```cpp
// Illustrative device snippet; NOT COMPILED in this environment.
// Preconditions: 1-D blockDim.x is a multiple of 32; no lane returns early.
__global__ void warp_partial_sum(const float* input, float* partial, int n) {
    const int i = blockIdx.x * blockDim.x + threadIdx.x;
    const unsigned lane = threadIdx.x & 31u;
    const unsigned warp_in_block = threadIdx.x / 32u;
    const unsigned warp_global = blockIdx.x * (blockDim.x / 32u) + warp_in_block;
    float value = (i < n) ? input[i] : 0.0f; // Tail lanes still participate.
    constexpr unsigned FULL_WARP = 0xffffffffu; // All 32 lanes are active.
    for (int delta = 16; delta > 0; delta >>= 1)
        value += __shfl_down_sync(FULL_WARP, value, delta);
    if (lane == 0) partial[warp_global] = value;
}
```

The mask must correctly describe participating lanes. This example deliberately makes all 32 lanes participate, padding tail values with zero; it does not return early. A second reduction combines the per-warp partials. For arbitrary active-lane sets, derive the mask and lane participation from the actual control flow rather than copying `0xffffffff` blindly [R23].

## 6.2 Cooperative Groups

Cooperative Groups gives a typed handle to a set of cooperating threads. It makes the synchronization scope explicit and provides collectives such as `reduce` and scans. A group collective is a collective operation: all members of the group must participate consistently. It does not make ordinary independent blocks globally synchronizable without a supported cooperative launch or larger group mechanism [R24].

```cpp
// Illustrative block/warp reduction fragment; NOT COMPILED here.
#include <cooperative_groups.h>
namespace cg = cooperative_groups;

__global__ void group_partial_sum(const int* input, int* partial) {
    cg::thread_block block = cg::this_thread_block();
    cg::thread_block_tile<32> warp = cg::tiled_partition<32>(block);
    const int value = input[blockIdx.x * blockDim.x + threadIdx.x];
    const int sum = cg::reduce(warp, value, cg::plus<int>());
    if (warp.thread_rank() == 0) {
        const int warp_id = threadIdx.x / 32;
        partial[blockIdx.x * (blockDim.x / 32) + warp_id] = sum;
    }
}
```

This fragment assumes `blockDim.x` is a multiple of 32 and input bounds are handled by the caller. Use it to make a warp-level group visible in the code; the shuffle example in 6.1 makes the same reduction mechanics explicit.

## 6.3 Tensor Cores

Tensor Cores are specialized matrix multiply-accumulate units. Conceptually, they compute a tile update such as `D = A × B + C` for supported tile shapes and data formats. On compute capability 12.x, the CUDA 13.5 programming guide lists Tensor Core input support for TF32, BF16, FP16, FP8, FP6, FP4, INT8 and INT4; supported modes, shapes, accumulation types and library paths still vary [R25].

The key trade-off is **throughput versus numerical precision**. Lower-precision inputs can increase throughput and reduce memory traffic, but quantization changes the input values. Accumulating in FP32 often improves numerical behavior, but it does not restore information lost during input quantization. For learning, compare FP32 `cublasSgemm` with an appropriate `cublasGemmEx`/cuBLASLt path and measure both performance and numerical error before writing a custom Tensor Core kernel.

## 6.4 CUDA Graphs

A CUDA Graph is a directed acyclic graph of operations—kernel launches, copies, memsets, event dependencies and supported host nodes—plus dependency edges. Its lifecycle is **define/capture → instantiate → launch**. Instantiation performs setup once; repeated graph launches can reduce CPU work-submission overhead when the same sequence runs many times. Graphs do not automatically speed up the kernel instructions themselves [R26].

```cpp
// API sequence (pseudocode-sized; NOT COMPILED here).
cudaGraph_t graph{};
cudaGraphExec_t graph_exec{};
CUDA_CHECK(cudaStreamBeginCapture(stream, cudaStreamCaptureModeGlobal));
first_kernel<<<grid, block, 0, stream>>>(...);
second_kernel<<<grid, block, 0, stream>>>(...);
CUDA_CHECK(cudaStreamEndCapture(stream, &graph));
CUDA_CHECK(cudaGraphInstantiate(&graph_exec, graph, 0));
CUDA_CHECK(cudaGraphLaunch(graph_exec, stream));
CUDA_CHECK(cudaStreamSynchronize(stream));
// Destroy graph_exec and graph after the final launch has completed.
```

A graph is useful when a profile shows repeated launch overhead in a stable operation DAG. If the computation is already one long kernel, a graph may provide little benefit.

## 6.5 Asynchronous copy and pipelines

On supported architectures, asynchronous global-to-shared copies and pipeline/barrier APIs let a block stage the next tile while computing on the current tile. The goal is to overlap data movement with arithmetic, not merely to replace one copy API with another. Correctness depends on buffer lifetime, barrier phases and which threads issue/consume data. Verify the exact feature against the target compute capability and CUDA 13.5 documentation before implementing; do not copy architecture-specific examples onto unsupported hardware.

## 6.6 Multi-GPU basics

Each CUDA device has its own execution context and device-memory allocations. A host application selects devices, partitions work, allocates per-device buffers and coordinates result collection. Peer-to-peer access is topology-dependent: query `cudaDeviceCanAccessPeer()` before attempting `cudaDeviceEnablePeerAccess()`. PCIe layout, platform/IOMMU settings, driver support and GPU capability affect whether peer mappings are available [R27].

For a single RTX 5050 laptop, treat multi-GPU as an architectural concept rather than a local lab target. A useful first design exercise is to divide a large array into two chunks, describe which GPU owns each chunk, identify transferred boundary/output data, and account for communication cost before claiming a speedup.

**Mini-project:** implement warp-level reduction or a repeated small-kernel pipeline using CUDA Graphs. Compare to a shared-memory or normal-launch baseline. Document the hardware/toolkit requirement.

**Module 6 cheat table:**

| Feature | Primary scope |
|---|---|
| Warp shuffle | Register exchange within a warp |
| Cooperative Groups | Explicit group collectives/sync |
| Tensor Cores | Matrix multiply-accumulate |
| CUDA Graphs | Replay repeated operation DAGs |
| Multi-GPU | Partition and communicate across devices |

**Interview checks:** What does a warp shuffle exchange? What does Cooperative Groups add? Why can Tensor Cores change numerical results? What overhead do CUDA Graphs target? Why is peer access topology-dependent?

---

# Module 7 — CUDA libraries and ecosystem

> **Module outcome:** Choose a proven CUDA library or compiler stack when it is a better baseline than a custom kernel.


Prefer a library when it already implements the operation correctly and efficiently. A custom kernel should earn its complexity through a measured need, fusion opportunity or missing operator.

| Library / tool | Purpose | When to explore |
|---|---|---|
| Thrust | C++ algorithms and containers | `transform`, `reduce`, `scan`, sort |
| CUB | Low-level device-wide/block/warp primitives | Production reductions, scans, radix sort, histograms |
| cuBLAS | Dense linear algebra (GEMM, vector/matrix routines) | Matrix multiplication baseline |
| cuDNN | Deep-learning primitives | Convolution, normalization and neural-network workloads |
| Triton | Python-based GPU kernel language/compiler | Research/ML custom kernels with compiler-managed tiling |
| PyTorch custom operators | Integrate C++/CUDA work into PyTorch | Reuse a custom kernel from a model/training pipeline |

**Learning order:** hand-write map/reduction → compare with Thrust/CUB → call cuBLAS for GEMM → study a small PyTorch custom operator → try Triton for one ML-style kernel. Check the Toolkit 13.5 component/version table before mixing library versions [R1].

**Mini-project:** replace the manual scan/reduction output with CUB or Thrust; compare correctness and time. Acceptance: explain what the library abstracts and why the custom implementation is retained or removed.

**Module 7 cheat table:**

| Library family | Common use |
|---|---|
| Thrust / CUB | Parallel primitives: transform, reduce, scan, sort |
| cuBLAS / cuDNN | Linear algebra and deep-learning primitives |
| Triton / PyTorch extension | Custom GPU kernels and model integration |

**Interview checks:** What does CUB provide? Why benchmark against cuBLAS? What is the role of cuDNN? What is a custom PyTorch operator? What trade-off does Triton make?

---

# Module 8 — Graphics bridge: OpenGL, Vulkan and CUDA

> **Module outcome:** Map CUDA execution concepts to OpenGL/Vulkan compute and manage CUDA–OpenGL resource ownership safely.


CUDA and compute shaders both execute many work items over GPU data, but their APIs, execution models and resource/synchronization rules differ.

| CUDA | OpenGL compute shader / Vulkan compute |
|---|---|
| Kernel launch `<<<grid, block>>>` | `glDispatchCompute` / Vulkan dispatch |
| Thread indices `blockIdx`, `threadIdx` | `gl_GlobalInvocationID` / `gl_LocalInvocationID` |
| `__global__` kernel | GLSL/SPIR-V compute entry point |
| Global/device memory pointers | SSBOs, storage images, Vulkan buffers/images |
| `__shared__` | `shared` workgroup memory / workgroup variables |
| `__syncthreads()` (block scope) | `barrier()` / workgroup synchronization with API-specific memory barriers |

### A minimal compute-shader mental model

This GLSL fragment performs the same per-pixel inversion as Module 1. It is included to compare invocation indexing and resource access; the PDF build does not compile or execute GLSL.

```glsl
// NOT EXECUTED: illustrative OpenGL GLSL 4.60 compute shader.
layout(local_size_x = 16, local_size_y = 16) in;
layout(rgba8, binding = 0) readonly uniform image2D sourceImage;
layout(rgba8, binding = 1) writeonly uniform image2D targetImage;

void main() {
    ivec2 p = ivec2(gl_GlobalInvocationID.xy);
    ivec2 size = imageSize(sourceImage);
    if (p.x >= size.x || p.y >= size.y) return;
    vec4 src = imageLoad(sourceImage, p);
    imageStore(targetImage, p, vec4(vec3(1.0) - src.rgb, src.a));
}
```

The application dispatches `ceil(width/16) × ceil(height/16)` workgroups. Before another OpenGL command reads the written image, issue the appropriate `glMemoryBarrier` bit for the next consumer (for example, image access or texture fetch); a workgroup `barrier()` is not a global dispatch barrier [R20, R21]. Vulkan uses a similar workgroup/invocation model, but explicit command-buffer and pipeline memory dependencies are described by Vulkan's synchronization model [R22].

### CUDA–OpenGL interoperability flow

1. Create an OpenGL buffer/texture while the intended GL context is current.
2. Register it once with `cudaGraphicsGLRegisterBuffer` or `cudaGraphicsGLRegisterImage`.
3. Map the resource before CUDA access.
4. Retrieve the mapped device pointer or CUDA array.
5. Launch a CUDA kernel over it.
6. Unmap before OpenGL uses it again.
7. Unregister/delete when the resource lifetime ends.

NVIDIA documents registration, mapping, kernel access and unmapping as the required lifecycle; accessing a resource from OpenGL while it is mapped to CUDA produces undefined results [R13].

### Portability map: CUDA concepts beyond NVIDIA

The programming ideas transfer, but APIs and synchronization contracts are not drop-in compatible.

| Concept | CUDA / HIP | OpenCL / SYCL / GLSL compute |
|---|---|---|
| Kernel entry | CUDA `__global__`; HIP uses a closely related C++ model | OpenCL `__kernel`; SYCL `parallel_for` lambda; GLSL compute `main()` / SPIR-V entry |
| Execution group | Grid → block → thread | ND-range → work-group → work-item; GL dispatch → workgroup → invocation |
| Thread coordinate | `threadIdx`, `blockIdx`, `blockDim` | OpenCL `get_global_id`; SYCL `nd_item`; GLSL `gl_GlobalInvocationID` |
| Local scratch | `__shared__` memory | OpenCL `__local`; SYCL `local_accessor`; GLSL `shared` storage |
| Group barrier | `__syncthreads()` | OpenCL `barrier`; SYCL `group_barrier`; GLSL `barrier()` plus required API memory barriers |
| Device memory | `cudaMalloc` / `hipMalloc` | OpenCL `cl_mem`; SYCL USM or buffers/accessors; graphics API buffer/image resources |
| Profiling | Nsight Systems / Nsight Compute | ROCm tools or backend/vendor-specific profilers |

**Transferable mental model:** work decomposition, coalesced access, local data reuse, reduction trees and resource limits remain useful. **Non-transferable details:** warp/wavefront/sub-group width, memory hierarchy capacities, subgroup operations, compiler flags, synchronization scopes and supported matrix hardware must be re-checked for each target. HIP is intentionally CUDA-like; OpenCL exposes work-items/work-groups and address spaces; SYCL expresses portable C++ parallelism with an ND-range and backend abstraction; OpenGL/Vulkan use graphics API resource and synchronization models [R17, R20–R22, R24, R25].

**Mini-project:** update a particle/VBO buffer using CUDA, unmap it, then render with OpenGL. Keep GL and CUDA access phases explicitly ordered. This connects directly to a raylib/OpenGL graphics workflow.

**Module 8 cheat table:**

| Step | Interop call / action |
|---|---|
| Register | `cudaGraphicsGLRegisterBuffer` |
| Map | `cudaGraphicsMapResources` |
| Get pointer | `cudaGraphicsResourceGetMappedPointer` |
| Compute | Launch CUDA kernel |
| Release to GL | `cudaGraphicsUnmapResources` |

**Interview checks:** What is a workgroup? What is the CUDA equivalent of an invocation ID? Why must an interop buffer be mapped? Why unmap before rendering? What synchronization responsibilities remain with the application?

---

# Module 9 — Capstone and portfolio delivery

> **Module outcome:** Deliver a reproducible GPU project with correctness evidence, profiler-backed results, and a clear technical README.


Choose one capstone. Start with the smallest version that produces a correct, measurable result.

| Option | First milestone | Advanced milestone |
|---|---|---|
| CUDA image-processing engine | RGB invert + grayscale + Sobel | Tiled blur, histogram, streams, OpenGL viewer |
| N-body simulation | Naive all-pairs force kernel | Tiling, force accumulation, CPU/GPU comparison, visualization |
| CUDA ray-tracing component | Ray–sphere intersection kernel | BVH traversal, material shading, graphics interop |
| Game of Life | One-cell-per-thread update | Shared-memory tile with halo, render via OpenGL |
| Tiny NN inference | Dense layer / activation | Fused layers, reduction, cuBLAS comparison |
| Mandelbrot | One pixel per thread | Divergence-aware mapping and image output |

### Required repository structure

```text
cuda-capstone/
├── CMakeLists.txt
├── README.md
├── src/
│   ├── cpu_reference.cpp
│   ├── kernels.cu
│   └── main.cpp
├── include/
├── tests/
├── benchmarks/
│   ├── results.csv
│   └── plots/
└── docs/
    ├── design.md
    └── profiling.md
```

### Acceptance criteria

- Correct CPU reference and GPU result comparison, with a documented numerical tolerance.
- Bounds-safe kernels and explicit synchronization where required.
- Error checks on CUDA Runtime API calls and kernel launches.
- `compute-sanitizer` run with appropriate tools; no unexplained memory/synchronization hazards.
- CPU compute-only, GPU kernel-only and GPU end-to-end timings separated.
- Multiple problem sizes and repeated measurements; report median and environment metadata.
- A profiler-backed optimization narrative: bottleneck → change → new measurement → decision.
- README includes architecture, build/run steps, correctness tests, benchmark table, limitations and diagrams.

**Mini-project:** select the CUDA image-processing engine as the default path if you want to connect GPU programming to your graphics work. Acceptance starts with a working Sobel filter and CPU comparison; advanced features are optional milestones, not prerequisites.

**Module 9 cheat table:**

| Evidence | Required record |
|---|---|
| Correctness | CPU reference + tolerance |
| Performance | Median timings + workload size |
| Diagnosis | Profiler capture + bottleneck |
| Reproducibility | GPU, driver, toolkit, flags |
| Portfolio | README, code, plots, limitations |

**Interview checks:** What makes a benchmark reproducible? Why compare to a CPU reference? Why record both kernel and end-to-end time? What should a profiler-backed claim include? What makes a useful CUDA portfolio README?

---

# Debugging, errors and API reference

## CUDA error-checking pattern

A kernel launch is asynchronous. Check the launch immediately, then synchronize at a meaningful boundary to report execution errors:

```cpp
CUDA_CHECK(cudaMalloc(&d_data, bytes));
kernel<<<grid, block>>>(d_data, n);
CUDA_CHECK(cudaGetLastError());       // launch/configuration error
CUDA_CHECK(cudaDeviceSynchronize());  // asynchronous execution error
CUDA_CHECK(cudaMemcpy(h_data, d_data, bytes, cudaMemcpyDeviceToHost));
CUDA_CHECK(cudaFree(d_data));
```

The project examples define `CUDA_CHECK` in `examples/cuda_check.cuh`; it prints the file/line and `cudaGetErrorString` before exiting. Check every Runtime API return code. A launch can be accepted by the host and fail later during device execution.

## Debugging and correctness tools

```bash
# Precise out-of-bounds/misaligned memory checks and device leak checks
compute-sanitizer --tool memcheck --leak-check full ./matmul_tiled

# Shared-memory access hazards
compute-sanitizer --tool racecheck ./transpose

# Invalid synchronization usage
compute-sanitizer --tool synccheck ./matmul_tiled

# Interactive device debugging
cuda-gdb ./matmul_tiled
```

Compute Sanitizer includes **memcheck**, **racecheck**, **initcheck** and **synccheck**. Memcheck checks memory access errors; racecheck focuses on shared-memory access hazards; initcheck reports uninitialized global-memory accesses; synccheck checks synchronization misuse [R14]. Use memcheck first, then racecheck/synccheck for shared-memory kernels.

## Memory/resource hygiene

- Pair every `cudaMalloc` with `cudaFree` on every normal path.
- Pair `cudaHostAlloc` with `cudaFreeHost`.
- Destroy events and streams after their work completes.
- Do not free/reuse a buffer while a queued asynchronous operation still uses it.
- Check sizes before multiplying dimensions; use `size_t` for byte counts.
- Validate dimensions and pointer arguments before launch.
- Keep host reference implementations for correctness.
- Use RAII wrappers in larger C++ projects so resources are released during exceptions/early returns.

## CUDA API / syntax cheat sheet

| API / syntax | Purpose |
|---|---|
| `__global__` | Define a kernel entry point |
| `__device__` | Define a device-callable function/variable |
| `<<<grid, block>>>` | Launch a kernel |
| `threadIdx`, `blockIdx` | Identify the current thread and block |
| `blockDim`, `gridDim` | Get launch dimensions |
| `cudaMalloc` / `cudaFree` | Allocate/free device memory |
| `cudaMemcpy` | Synchronous copy with a direction flag |
| `cudaMemcpyAsync` | Stream-ordered asynchronous copy; pinned host memory for actual overlap |
| `__shared__` | Declare block-shared memory |
| `__syncthreads()` | Synchronize threads within one block |
| `atomicAdd` | Atomic addition to one memory location |
| `cudaGetLastError` | Read/clear the last launch error state |
| `cudaDeviceSynchronize` | Wait for preceding work on the device |
| `cudaEventRecord` | Insert a timing/dependency event in a stream |
| `cudaEventElapsedTime` | Measure time between recorded events |
| `cudaStreamCreate` | Create a stream |
| `cudaMallocManaged` | Allocate managed/unified memory |

## Common mistakes

| Mistake | Why it fails | Fix |
|---|---|---|
| No bounds check | Tail block accesses beyond N | Guard all indexed loads/stores |
| `cudaDeviceSynchronize` omitted in validation | Host reads result before kernel finishes | Synchronize or wait for a relevant event before host use |
| Assumes blocks run in order | Block scheduling order is unspecified | Use separate kernel launches or supported cooperation for global dependencies |
| Barrier inside divergent branch | Some threads may never reach the barrier | Structure control flow so all block threads reach required barriers |
| Shared memory read before write | Uninitialized/racing tile values | Initialize, synchronize, then consume |
| Strided warp loads | Inefficient memory transactions | Map adjacent lanes to adjacent elements where possible |
| Atomic hot spot | Serialization under contention | Privatize or aggregate updates, then merge |
| Measures host launch only | CUDA work is asynchronous | Use events and synchronization |
| Optimizes occupancy blindly | More active warps do not guarantee more useful work | Measure the limiting resource and kernel duration |
| Assumes local memory is fast | It is a thread-private address space, often backed by device memory | Inspect spills/register use and redesign if needed |
| Claims speedup from one run | Clock, cache, launch and transfer noise | Warm up, repeat, report median and workload details |

## Solved so far / next up

**Starting point recorded:** vector addition has already been completed before this guide. The guide provides the refresher, correctness and benchmarking standard, then moves into image indexing, memory, reduction, scan and GEMM. No new CUDA module is marked completed by this PDF; run the examples and update your own progress log as you verify them.

**Suggested next practical sequence:** `00_device_info` → `00_hello_kernel` → `01_vector_add` → `02_image_invert` → `03_transpose_tiled` → `04_reduce_sum` → `05_block_scan` → `06_histogram` → naive/tiled GEMM → streams and profiling.

---

## Changelog

| Version | Changes |
|---|---|
| 1.0 · 20 Dec 2026 | Initial CUDA pilot based on the uploaded GPU Programming prompt; ten modules, twelve CUDA examples, CMake project, CPU reference checks and official references. |
| 1.1 · 21 Dec 2026 | Added launch/occupancy teaching, register blocking, GLSL compute-shader comparison and Arch package guidance. |
| 1.2 · 21 Dec 2026 | Applied the `create_pdf.zip` educational-PDF workflow: item-level coverage, warm editorial layout, page archetypes, six diagram/caption audit, guided reading map, cross-API portability table, expanded module outcomes and page-by-page QA. |
| 1.3 · 21 Dec 2026 | Added explicit 3D indexing, extended portability mapping to OpenCL and SYCL, clarified softmax reduction scope and GEMM speedup expectations, and expanded CPU checks to match full deterministic example workloads. |

## Verification status and limitations

| Item | Status |
|---|---|
| CPU reference calculations | Executed with Python 3.13.5; all assertions passed, including full deterministic workload dimensions, transpose bijection, reduction (-2), scan (766), 256-bin histogram (4096/bin), stencil (sum 1,799,985), both GEMM reference shapes, stream scaling and 3D flattening. |
| CUDA `.cu` files | **NOT COMPILED / NOT EXECUTED** here: `nvcc`, NVIDIA driver utilities and a visible GPU are absent from the PDF build environment. |
| GPU timings / speedups | No measurements claimed. Capture them on the RTX 5050 host. |
| Target compatibility | `sm_120` follows NVIDIA's current compute-capability table for GeForce RTX 5050 [R2]; re-check with installed `nvcc --list-gpu-code`. |
| Toolkit baseline | CUDA Toolkit 13.5, aligned with the last reported `nvcc 13.5.79`; verify exact local patch level before compiling [R1]. |

## What to read next (guided resource map)

| Resource | Read for | How to use it |
|---|---|---|
| NVIDIA CUDA C++ Programming Guide 13.5 [R3] | Execution model, memory model, synchronization, runtime semantics | Treat it as the normative reference when a CUDA behavior or API detail is uncertain. |
| NVIDIA's introductory CUDA technical training courses [R29] | Guided lectures and exercises, especially the CUDA programming model, API and memory model | Use after Modules 0–2; attempt the exercise before reading the solution. |
| NVIDIA CUDA C++ Best Practices Guide [R5] | Coalescing, occupancy, memory reuse, measurement discipline | Read after Modules 2, 4 and 5; compare every optimization suggestion against profiler evidence. |
| Kirk and Hwu, *Programming Massively Parallel Processors* | Parallel decomposition, SIMT reasoning, reductions, scans, memory optimizations | Use it to strengthen the algorithmic and architectural model; work through the examples, not only the summaries. |
| Nsight Systems and Nsight Compute documentation [R9, R10, R12] | Timeline diagnosis and kernel-level metrics | Start with Systems for the application timeline, then use Compute on the kernel that dominates. |
| Simon Boehm, CUDA matrix-multiplication optimization [recommended resource below] | Tiled GEMM, register blocking, profiling-driven iteration | Read alongside Module 4; reproduce the baseline before attempting the advanced kernel. |
| GPU MODE [recommended resource below] | Kernel challenges and performance comparisons | Use as optional practice after your correctness-first implementation works. |
| ROCm/HIP documentation [recommended resource below] | Porting CUDA-like concepts to AMD GPUs | Compare concepts and APIs; do not assume equal performance or identical hardware limits. |

## References

**Primary NVIDIA documentation**

- [R1] NVIDIA, [CUDA Toolkit 13.5 Release Notes](https://docs.nvidia.com/cuda/archive/13.5.0/cuda-toolkit-release-notes/index.html).
- [R2] NVIDIA Developer, [CUDA GPU Compute Capability](https://developer.nvidia.com/cuda/gpus) — lists GeForce RTX 5050 as compute capability 12.0.
- [R3] NVIDIA, [CUDA C++ Programming Guide 13.5](https://docs.nvidia.com/cuda/archive/13.5.0/cuda-programming-guide/index.html) — introduction, CUDA C++ and NVCC.
- [R4] NVIDIA, [CUDA C++ Programming Guide 13.5 — Programming Model](https://docs.nvidia.com/cuda/archive/13.5.0/cuda-programming-guide/01-introduction/programming-model.html) and [Writing SIMT Kernels](https://docs.nvidia.com/cuda/archive/13.5.0/cuda-programming-guide/02-basics/writing-cuda-kernels.html).
- [R5] NVIDIA, [CUDA C++ Best Practices Guide 13.5](https://docs.nvidia.com/cuda/cuda-c-best-practices-guide/) — memory spaces and performance.
- [R6] NVIDIA, [CUDA C++ Programming Guide 13.5 — Asynchronous Execution](https://docs.nvidia.com/cuda/archive/13.5.0/cuda-programming-guide/02-basics/asynchronous-execution.html).
- [R7] NVIDIA, [CUDA C++ Programming Guide 13.5 — Unified and System Memory](https://docs.nvidia.com/cuda/archive/13.5.0/cuda-programming-guide/02-basics/unified-and-system-memory.html).
- [R8] NVIDIA, [CUB documentation](https://docs.nvidia.com/cuda/cub/index.html) and [Thrust documentation](https://nvidia.github.io/cccl/thrust/).
- [R9] NVIDIA Nsight Compute, [Compute Triage Guide](https://docs.nvidia.com/nsight-compute/ComputeTriage/).
- [R10] NVIDIA Nsight Compute, [Profiling Guide — Roofline Charts](https://docs.nvidia.com/nsight-compute/ProfilingGuide/index.html).
- [R11] NVIDIA, [CUDA Runtime API — Event Management](https://docs.nvidia.com/cuda/cuda-runtime-api/group__CUDART__EVENT.html).
- [R12] NVIDIA, [Nsight Systems User Guide — CUDA Trace](https://docs.nvidia.com/nsight-systems/UserGuide/).
- [R13] NVIDIA, [CUDA C++ Programming Guide 13.5 — Graphics Interoperability](https://docs.nvidia.com/cuda/archive/13.5.0/cuda-programming-guide/04-special-topics/graphics-interop.html).
- [R14] NVIDIA, [Compute Sanitizer User Guide](https://docs.nvidia.com/compute-sanitizer/ComputeSanitizer/).
- [R15] NVIDIA, [CUDA 13.5 Toolkit Archive](https://developer.nvidia.com/cuda-toolkit-archive).
- [R16] Arch Linux Package Database, [cuda (Extra)](https://archlinux.org/packages/extra/x86_64/cuda/) — package version and installation metadata checked 21 December 2026.
- [R17] ArchWiki, [CUDA](https://wiki.archlinux.org/title/CUDA) — toolkit path, driver/runtime components and development setup.
- [R18] Arch Linux Package Database, [nsight-compute (Extra)](https://archlinux.org/packages/extra/x86_64/nsight-compute/).
- [R19] Arch Linux Package Database, [nsight-systems (Extra)](https://archlinux.org/packages/extra/x86_64/nsight-systems/).
- [R20] Khronos Group, [OpenGL 4.6 Core Specification — Compute Shaders](https://registry.khronos.org/OpenGL/specs/gl/glspec46.core.pdf) — workgroups, invocations and dispatch semantics.
- [R21] Khronos Group, [OpenGL Shading Language 4.60 Specification](https://registry.khronos.org/OpenGL/specs/GLSLangSpec.4.60.pdf) — compute-shader built-in variables and invocation IDs.
- [R22] Khronos Group, [Vulkan Documentation — Compute Shaders](https://docs.vulkan.org/guide/latest/compute_shaders.html) — dispatch, workgroups and invocation terminology.
- [R23] NVIDIA, [CUDA C++ Programming Guide 13.5 — Warp Shuffle Functions](https://docs.nvidia.com/cuda/archive/13.5.0/cuda-programming-guide/05-appendices/device-callable-apis.html) — shuffle intrinsics and participating-lane semantics.
- [R24] NVIDIA, [CUDA C++ Programming Guide 13.5 — Cooperative Groups](https://docs.nvidia.com/cuda/archive/13.5.0/cuda-programming-guide/04-special-topics/cooperative-groups.html) — group construction, synchronization and collectives.
- [R25] NVIDIA, [CUDA C++ Programming Guide 13.5 — Compute Capabilities](https://docs.nvidia.com/cuda/archive/13.5.0/cuda-programming-guide/05-appendices/compute-capabilities.html) — Tensor Core input formats by compute capability.
- [R26] NVIDIA, [CUDA C++ Programming Guide 13.5 — CUDA Graphs](https://docs.nvidia.com/cuda/archive/13.5.0/cuda-programming-guide/04-special-topics/cuda-graphs.html) — graph definition, instantiation, replay and stream capture.
- [R27] NVIDIA, [CUDA C++ Programming Guide 13.5 — Multi-GPU Systems](https://docs.nvidia.com/cuda/archive/13.5.0/cuda-programming-guide/03-advanced/multi-gpu-systems.html) — device contexts and peer-to-peer access.
- [R28] AMD, [HIP Programming Model](https://rocm.docs.amd.com/projects/HIP/en/latest/understand/programming_model.html) — HIP execution hierarchy and architecture-dependent warp/wavefront width.
- [R29] NVIDIA Developer, [Introductory CUDA Technical Training Courses](https://developer.nvidia.com/educators/existing-courses) — course videos/materials and university course resources.

**Recommended learning resources from the supplied prompt**

- David B. Kirk and Wen-mei W. Hwu, *Programming Massively Parallel Processors: A Hands-on Approach* (textbook).
- Simon Boehm, [How to Optimize a CUDA Matmul Kernel for cuBLAS-like Performance](https://siboehm.com/articles/22/CUDA-MMM).
- [GPU MODE](https://github.com/gpu-mode) — lectures, reference kernels and community.
- [NVIDIA CUDA Samples](https://github.com/NVIDIA/cuda-samples).
- [AMD ROCm / HIP documentation](https://rocm.docs.amd.com/projects/HIP/en/latest/) for conceptual comparison.

---

**End of CUDA pilot guide.** CUDA results should be marked complete only after compiling/running on the local RTX 5050 and saving output plus profiler evidence.
