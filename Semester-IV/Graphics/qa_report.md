# Graphics Programming PDF — Release QA

**Release:** Edition 2.1 · 21 December 2026  
**Source:** user-provided `5_Graphics_Programming_prompt.md` in `MAKEPDF.zip`  
**PDF:** `Graphics_Programming_Guide.pdf`

## Document checks

| Check | Result |
|---|---:|
| A4 pages | 41 |
| PDF bookmarks | 31 |
| Extracted words | 13,970 |
| Syllabus/roadmap matrix | 54 / 54 covered; 0 excluded |
| Automated PDF layout warnings | 0 |
| PDF rendering | 160 DPI, all pages rendered |
| Visual inspection | All 41 pages inspected in page contact sheets; dense diagrams/code pages reviewed individually |
| References | 21 entries |

The coverage validator reports the matrix structurally valid. It is a traceability aid, not an independent proof of the teaching quality of each explanation.

## Build path

Path B was used: Pandoc 3.1.11.1 → HTML/CSS → WeasyPrint 68.0 → PDF → PyMuPDF 1.26.7 for metadata and bookmarks. Graphviz 2.42.4 produced static SVG diagrams. Chromium/Playwright was not used because the environment blocked both file and local-server navigation. No JavaScript or CDN rendering is required for this PDF.

## Executed verification

Toolchain: GCC 14.2.0, CMake 3.31.6, Ninja, C++20, Python 3.13.5.

- Clean CMake/Ninja build completed with the configured warning flags.
- CTest: 3/3 passed (`math_tests`, `bvh_correctness`, `worked_math_examples`).
- Vector, matrix composition, barycentric, perspective-correct UV, ray/sphere, Lambert and compute-dispatch worked examples were independently calculated with Python assertions.
- CPU software rasterizer executed: 640×420 PPM/PNG, triangle fill, Bresenham outline, z-buffer and perspective-correct UV interpolation.
- Tiled multithreaded CPU path tracer executed: 320×180, 32 samples/pixel, diffuse/metal/dielectric materials, 8-row tiles, deterministic per-pixel seed. Two runs in this host environment produced identical output hashes; this is not a cross-platform determinism guarantee.
- Separate median-split AABB BVH correctness demonstration executed: 96 AABBs, 400 rays; nearest-hit results matched brute force. The comparison is a deterministic synthetic test, not a general performance claim. The BVH is not integrated into the sphere path tracer.
- Both generated images passed dimensions, RGB-mode, color-count and nonblank-content checks.
- All DOT sources regenerated; all SVG diagrams parsed as XML.

## Not executed

- GLFW/OpenGL interactive starter: no GLFW/OpenGL development headers or generated GLAD loader in the build environment.
- GLSL shader/compute compilation: no `glslangValidator` or `glslc` available.
- Vulkan and wgpu: included as explanatory/API roadmap material; no runnable Vulkan/wgpu backend project is included.
- User workstation GPU/driver capability was not inspected or claimed. The environment's CPU build does not prove local GL/Vulkan support.

These limitations are stated in the guide and README. Code or operations that were not run are not presented as executed output.

## Visual and content review

- Cover, two-column contents, page headers/footers and section bookmarks inspected.
- Complex pipeline, transform, VAO/VBO/EBO, barycentric, ray-tracing, PBR, render-graph and Vulkan submission figures checked at print resolution.
- The perspective-correct UV display equation is text-based in the final PDF to avoid clipping from the original generated SVG.
- GLSL vertex and fragment examples are kept intact on one page and marked `NOT EXECUTED`.
- References start on a dedicated final page; code blocks and figures were checked for clipping/stranded content.
- PDF text extraction, page geometry, bookmarks, citations and placeholder/error-marker checks were completed. The context-aware scan retained legitimate teaching references to `NaN` and undefined shader results; no TODO placeholders or formatting residue were found.

## Known scope limits

The included rasterizer begins with screen-space triangle vertices; it is a teaching implementation, not a complete OpenGL-equivalent rasterizer. The CPU path tracer uses a small sphere scene; its BVH correctness demo is separate. Full OBJ/model loading, robust homogeneous clipping, full top-left edge rules, integrated BVH, texture-rich PBR, GPU particles and Vulkan/wgpu backends are capstone extensions rather than completed implementations.
