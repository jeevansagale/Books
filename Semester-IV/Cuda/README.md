# CUDA GPU Programming — field guide and code pack

**38-page A4 guide** based on the supplied `1_GPU_Programming_prompt.md`. It follows the `create_pdf.zip` educational-PDF workflow: source-to-PDF coverage matrix, module-first structure, CUDA-specific visual system, static SVG diagrams, cited technical references, page rendering, structural QA and a page-evidenced coverage report.

## Deliverables

- `CUDA_GPU_Programming_Guide.pdf` — final PDF with table of contents, running headers/footers, bookmarks and references.
- `CUDA_GPU_Programming_Guide.md` — editable Markdown source.
- `CUDA_GPU_Programming_Guide.html` — rendered HTML source.
- `examples/` — 12 CUDA C++ examples, shared error-check header and CPU reference verifier.
- `CMakeLists.txt` — build targets for all CUDA examples.
- `diagrams/` — Graphviz `.dot` sources and pre-rendered SVGs.
- `coverage/coverage-matrix.json` — 29 original-requirement mappings with final PDF pages and evidence.
- `coverage/coverage-report.md` — output from the bundled coverage validator.
- `build/qa-final/` — final page renders, contact sheet and QA report. The ZIP includes the contact sheet and reports; individual PNG renders are retained in the working build folder but not bundled.
- `tools/` — coverage validator and PDF auditor (line-level overlap adaptation documented in `coverage/production-qa.md`).

## Scope

Ten modules: Arch/CUDA environment verification; SIMT execution and indexing; memory hierarchy; parallel patterns; tiled GEMM and Roofline; timing/profiling; advanced CUDA; libraries; OpenGL/Vulkan mapping and CUDA–GL interop; capstone/portfolio. Each module ends with a mini-project, acceptance criteria, cheat table and five interview questions. Debugging, API reference and a guided reading map are included.

## Target machine and versions

The guide uses the last reported environment: Arch Linux, NVIDIA GeForce RTX 5050 Laptop, compute capability 12.0, driver 620.73.04 and NVCC 13.5.79. This is historical user-provided context, not a live check. Re-run `nvidia-smi`, `nvcc --version` and `nvcc --list-gpu-code` before compiling. NVIDIA's compute-capability page lists RTX 5050 as CC 12.0; examples target `sm_120`.

## CUDA execution status

The document-build environment had no `nvcc`, `nvidia-smi`, `compute-sanitizer`, `nsys`, `ncu`, `cuda-gdb` or visible NVIDIA GPU. All CUDA `.cu` examples are **NOT COMPILED / NOT EXECUTED** here. Expected output is labelled as expected shape, not as an observed CUDA run. Python independently verifies reference mathematics and indexing; it does not emulate CUDA.

## Build CUDA examples on the RTX 5050 host

```bash
cmake -S . -B out/cmake-build \
  -DCMAKE_BUILD_TYPE=Release \
  -DCMAKE_CUDA_ARCHITECTURES=120
cmake --build out/cmake-build -j
```

Or compile one example directly:

```bash
nvcc -O2 -std=c++17 -arch=sm_120 examples/01_vector_add.cu -o vector_add
./vector_add
```

Run `00_device_info` before benchmarks. If the installed compiler does not accept `sm_120`, inspect `nvcc --list-gpu-arch` and confirm the current toolkit supports your GPU; do not silently change target architecture.

## Re-run CPU reference checks

```bash
python examples/verify_reference.py
```

The script verifies vector add, image inversion, transpose, reduction, scan, histogram, stencil, matrix multiplication, 2D/3D indexing, transfer arithmetic and an illustrative arithmetic-intensity calculation.

## Debug and profile on a CUDA host

```bash
compute-sanitizer --tool memcheck --leak-check full ./matmul_tiled
compute-sanitizer --tool racecheck ./transpose
compute-sanitizer --tool synccheck ./matmul_tiled
```

Use Nsight Systems to locate application-level gaps/transfers/launches, then Nsight Compute to inspect the dominant kernel. Compare CPU compute-only, GPU kernel-only and GPU end-to-end timing.

## Rebuild the PDF

**Path B** was used: Pandoc creates HTML, Graphviz diagrams are pre-rendered as static SVG, WeasyPrint creates the PDF, and PyMuPDF adds bookmarks and metadata. Chromium was available but its local-file/localhost navigation was blocked by the build environment.

Prerequisites: Python 3.13, Pandoc 3.1.11.1, Graphviz for diagram regeneration, and packages in `requirements-build.txt`.

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements-build.txt
python build_pdf.py
python examples/verify_reference.py
python tools/validate_coverage.py coverage/coverage-matrix.json --report coverage/coverage-report.md
python tools/audit_pdf.py CUDA_GPU_Programming_Guide.pdf --out-dir build/qa-final --dpi 150 --columns 4 --strict
```

## Final QA result

- 38 A4 pages, searchable text, 67 PDF bookmarks.
- 29/29 coverage-matrix requirements marked covered, with page evidence; the validator passed.
- `audit_pdf.py --strict`: zero automated warnings after reviewing the all-page contact sheet and selected dense/diagram pages at full size.
- Python CPU reference verifier: all assertions passed.
- CUDA compilation and execution: pending verification on the target Arch/NVIDIA machine.
