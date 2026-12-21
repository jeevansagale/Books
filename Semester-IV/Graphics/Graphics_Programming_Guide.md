::: {.cover}
<p class="cover-kicker">COMPUTER GRAPHICS / FIELD GUIDE 02</p>
# GRAPHICS PROGRAMMING
## From API call to rendered pixel

**Scope:** 12-module self-learning roadmap and project workbook    
**Starting point:** Basic C++ OpenGL and raylib; strong C/C++ fundamentals  
**Platform:** Arch Linux  
**Core stack:** C++20 · OpenGL 4.6 Core concepts · GLSL 4.60  
**Next API route:** Vulkan 1.4 or Rust/wgpu  
**Edition:** 2.1 · 21 December 2026  
**Authoring:** Pandoc 3.1.11.1 · HTML/CSS · WeasyPrint 68.0  

**Outcome:** understand the mathematics, stages and resource rules behind graphics APIs; implement a CPU rasterizer and path tracer; then use those models to build a real-time renderer.

<div class="cover-art"><img class="cover-motif" src="diagrams/cover_motif.png" alt="A triangle transformed from object space through clip space to raster samples"></div>
:::

## How to use this guide

This is a **learning route, not a graphics glossary**. Each module connects a mathematical model to a pipeline stage, then to an implementation task and a visible test. Start from the first concept you cannot explain or reproduce; the diagnostic in Module 0 is intended to skip material you already know.

**Prerequisites:** C++ functions, structs, arrays, pointers/references, basic DSA, a working raylib/OpenGL project, and comfort compiling with CMake. The guide does not re-teach general C++ or beginner game-loop concepts.

**Learning outcomes:**

- Trace a vertex from CPU memory through coordinate transforms to framebuffer samples.
- Derive and implement vector, matrix, projection, barycentric, ray-intersection and BRDF expressions.
- Build a CPU triangle rasterizer and a CPU path tracer, and explain their limitations.
- Write and debug GLSL stages, textures, lighting, shadows and post-processing passes.
- Load a real scene, organize transforms/resources, and choose a capstone architecture.
- Explain what raylib abstracts, what OpenGL exposes, and what Vulkan/wgpu make explicit.

**Reading pattern:** concept → diagram/equation → worked trace → code or command → expected image/state → failure modes → five checks → stretch task. Code blocks labelled **NOT EXECUTED** are illustrative or require a graphics runtime that was unavailable during this PDF build.

**Scope boundary:** the CPU demos are executable teaching projects. OpenGL, shader, Vulkan and wgpu sections teach the API model and provide starter material; they are not represented as a complete Vulkan renderer or a production PBR engine.


> **Baseline note:** This guide does not restart from “what is a game loop?” You already have basic C++ OpenGL and raylib experience. Module 0 is a short diagnostic and environment audit; move past anything you can already explain and reproduce.

## 1. Route map

The order matters: math explains transforms; transforms explain the pipeline; the pipeline explains rasterization; rasterization and shading explain lighting; the same geometry and material ideas later reappear in ray tracing and PBR.

| # | Module | Main outcome | Suggested hours |
|---:|---|---|---:|
| 0 | Audit + Arch setup | Reproducible CMake/OpenGL project and diagnostics | 2 |
| 1 | Graphics math | Own `vec3` / `mat4`; understand spaces and quaternions | 8 |
| 2 | Pipeline deep dive | Explain and debug vertex-to-framebuffer flow | 6 |
| 3 | Software rasterizer | Triangle fill, z-buffer, barycentrics, perspective interpolation | 10 |
| 4 | Shaders + GLSL | Write vertex/fragment shaders and post effects | 6 |
| 5 | Lighting | Lambert, Phong, shadows and PCF | 8 |
| 6 | Real scenes | Load models, camera, scene graph, instancing and FBOs | 8 |
| 7 | Ray tracing | Sphere hits, materials, anti-aliasing, BVH and threads | 12 |
| 8 | PBR + advanced | BRDF, GGX, IBL, HDR and tone mapping | 8 |
| 9 | Modern APIs | Understand Vulkan's explicit model; build a triangle or wgpu cube | 10 |
| 10 | Engine thinking | ECS, render graph, resource lifetime, particles and UI | 6 |
| 11 | Capstone | A polished renderer/demo with tests, captures and a repo | 14–18 |
| | **Total** | **Approximate guided workload** | **98–100 h** |

These are planning estimates, not guaranteed completion times. A difficult module should be split into smaller sessions rather than rushed.

**Dependency path:** math → coordinate transforms → hardware pipeline → software rasterization → shader/texture data → lighting and scene assets → ray tracing → PBR → explicit API/engine architecture → capstone. Module 3 is deliberately placed before more complex lighting so visibility and interpolation are understood rather than hidden by the GPU.

## 2. The pipeline at a glance

![Figure 1. Simplified real-time graphics pipeline](diagrams/pipeline.svg){width=100%}

The CPU prepares resources and submits draw commands. The GPU consumes vertex/index data, executes programmable stages, converts primitives into fragments, shades those fragments, and conditionally updates framebuffer attachments. A fragment is not exactly the same thing as a final pixel: multisampling can produce multiple sample fragments associated with one pixel.

**Where to look when debugging:** wrong geometry often begins before/inside vertex fetch or transforms; a missing triangle can be clipping/culling/viewport state; a black surface can be shader, texture, normal or lighting state; incorrect overlap is usually depth/state; halos and jagged edges can involve shadow bias, filtering or sampling.

## 3. Module 0 — Audit and Arch setup

**Pipeline position:** before the graphics stages - platform, context, driver and diagnostic setup.

### 3.1 Eight-question diagnostic

Answer these without looking them up. The goal is to identify the next useful topic, not to grade you harshly.

1. What state does a VAO remember, and what does a VBO store?
2. Why does a perspective projection use a 4D homogeneous position?
3. What is the difference between clip space and normalized device coordinates (NDC)?
4. Why does a non-uniformly scaled object need a normal matrix?
5. What is the depth buffer testing, and why is it cleared each frame?
6. Why can a `vec3` passed from a vertex shader to a fragment shader have a different value at every fragment?
7. What does a framebuffer object let you render to that the default framebuffer does not?
8. Why does `glEnable(GL_DEPTH_TEST)` not itself create a depth buffer?

**Interpretation:** questions 1–3 diagnose vertex setup/transforms; 4–6 diagnose lighting/interpolation; 7–8 diagnose render targets and state. Any unclear item becomes a short review, not a reason to repeat the whole course.

### 3.2 Runtime and driver audit

Use the actual machine as the authority. An NVIDIA model name or CUDA installation does not prove that a particular OpenGL context/profile is available.

```bash
# COMMANDS NOT EXECUTED in this PDF build environment; shown for your Arch workstation.
# Arch Linux: install common development and inspection tools.
sudo pacman -S --needed base-devel cmake ninja pkgconf glfw glm assimp \
  mesa-utils renderdoc vulkan-tools vulkan-headers glslang spirv-tools

# Identify the active OpenGL implementation and renderer.
glxinfo -B

# Inspect Vulkan devices and installed loader/driver support.
vulkaninfo --summary

# Record compiler/build-system versions.
g++ --version
cmake --version
ninja --version
```

The command installs repository packages only; it does not replace or configure your NVIDIA driver. Review pacman output before accepting package changes. On a hybrid laptop, check whether the application is using the integrated or discrete GPU.

| Check | What it establishes | What it does not establish |
|---|---|---|
| `glxinfo -B` | Current GL vendor, renderer, version and profile details | That every optional extension is supported |
| `vulkaninfo --summary` | Vulkan loader and visible physical devices | That your app's synchronization is correct |
| `glGetString(GL_VERSION)` | Version of the current GL context | Version supported by every GPU in the system |
| `glGetString(GL_RENDERER)` | Active renderer label | Performance or correct PRIME/offload selection |
| RenderDoc capture | Resource/state/draw-event visibility for a supported capture | A guarantee that every driver/context can be captured |

**GLFW initialization rule:** initialize GLFW before most GLFW calls; request a context; create a window; make the context current; load OpenGL entry points; only then call GL functions. Terminate GLFW after destroying window resources [R5, R6].

**Diagnostic answer key (brief):** a VAO stores vertex-input format and buffer references; a VBO stores attribute bytes; homogeneous `w` supports affine transforms and perspective divide; clip space is before clipping/divide while NDC is after divide; non-uniform scale requires inverse-transpose normals; depth testing compares fragment/sample depth with an attachment; vertex outputs are interpolated over covered samples; an FBO routes rendering to attachments; enabling depth test does not allocate a depth attachment.

### 3.3 Project layout

```text
graphics-lab/
├── CMakeLists.txt
├── src/
│   ├── main.cpp
│   ├── renderer/
│   ├── scene/
│   └── platform/
├── shaders/
│   ├── basic.vert
│   └── basic.frag
├── assets/
├── external/       # generated GL loader or vendored dependencies
└── captures/
```

Keep the window/platform layer separate from renderer logic. A renderer should not need to know how a keyboard key was translated into an input event.

**GLAD note:** OpenGL function loading is generated for the API/profile/version you choose. The optional GLFW starter in `examples/opengl_starter/` expects GLAD 2 headers/source generated for OpenGL 4.6 Core; generated loader files are intentionally not bundled. Add the generated source to your app target. Do not copy arbitrary loader files from a different version/profile.

### API lens — setup responsibility

| Layer | What it handles | What remains yours |
|---|---|---|
| raylib | Window, input, context creation and compact drawing API | Verify the selected renderer/context and inspect errors when leaving the high-level path |
| Raw OpenGL | Rendering commands after a context exists | Create the window/context (usually GLFW), load entry points, own GL objects/state and check errors |
| Vulkan | Core API does not create a window; surface support is an integration layer | Select instance/device/queues, create swapchain/resources, record/submit commands, synchronize and manage lifetime |

**Build check:** expected result is a startup log with renderer, API/GLSL version and framebuffer size. Common failure: loading GL functions before a current context. Exercise: move the loader call earlier and observe the failure. **Why?** An OpenGL function pointer belongs to the active implementation; it is not a portable CPU function guaranteed to exist before context setup.

**Module 0 acceptance:** the compiler and CMake work; `glxinfo -B` records the actual GL context support; one window clears to a known color; the GL version/renderer are printed; shader compile/link errors are visible; a RenderDoc capture can be opened if the environment supports it.

**Cheat table:** `glfwInit` initializes GLFW; `glfwWindowHint` configures the next context/window; `glfwCreateWindow` creates it; `glfwMakeContextCurrent` binds it to the calling thread; `gladLoadGL` loads entry points; `glfwSwapBuffers` presents the back buffer; `glfwPollEvents` processes events.

**Five checks:** What must happen before `glfwCreateWindow`? Why load GL functions after a current context exists? What is the difference between GL version and GLSL version? What does a loader generate? Which command shows the active renderer?

**Stretch:** write a startup log that records vendor, renderer, GL version, GLSL version, framebuffer size and enabled debug output.

## 4. Module 1 — Graphics math

**Pipeline position:** primarily CPU-side; produces transforms consumed by the vertex shader and directions consumed by lighting/shading.

### 4.1 Vectors

A vector represents a direction or quantity with magnitude. Positions are points; do not treat every `vec3` as the same semantic type even if both are stored as three floats.

| Operation | Formula | Graphics use |
|---|---|---|
| Dot | `a · b = ax bx + ay by + az bz` | Angle relation, facing, diffuse lighting |
| Cross | `a × b` | Perpendicular vector, triangle normal, tangent frame |
| Length | `|v| = sqrt(v · v)` | Distance and normalization |
| Normalize | `v / |v|` | Unit normal/view/light direction |
| Reflection | `r = i - 2(i·n)n` for unit n | Mirror ray and specular response |

The dot product gives `|a||b|cosθ`; for unit vectors it is directly `cosθ`. A cross product depends on operand order: `x × y = +z` in a right-handed coordinate system, while `y × x = -z`.

**Worked example.** Let `a = (1, 2, 0)` and `b = (3, 0, 4)`. Then `a·b = 1·3 + 2·0 + 0·4 = 3`. The cross product is `(8, -4, -6)`. Their lengths are `|a| = √5` and `|b| = 5`, so `cos θ = 3/(5√5) ≈ 0.2683` and `θ ≈ 74.44°`. The cross product is perpendicular to both inputs; its magnitude is the parallelogram area `|a||b|sin θ ≈ 10.77`.

**Normalizing zero is invalid.** Guard against tiny magnitudes. NaNs often begin with division by zero, invalid square roots or a bad inverse—not with “the GPU being random”.

### 4.2 Matrix transforms and homogeneous coordinates

The convention used in this guide is **column vectors** and left multiplication: `p' = M p`. A point uses `w = 1`; a direction uses `w = 0`, so translation affects points but not directions.

![Figure 2. Coordinate-space transform chain](diagrams/coordinate_spaces.svg){width=100%}


glTF is right-handed, +Y up, +Z forward, metres for linear units, radians for angles. OpenGL camera space commonly looks down -Z. These are related asset/camera conventions, not an instruction to assume every imported model has been authored in the same space [R8].

The transform chain is:

<figure class="equation"><img src="equations/clip_transform.svg" alt="p clip equals P times V times M times p local" /></figure>

- `M` (model): local/object space to world space.
- `V` (view): world space to camera/eye space.
- `P` (projection): view space to clip space.
- Divide `xyz` by clip `w` to obtain NDC, after clipping.
- Viewport mapping converts NDC to window/framebuffer coordinates.

**Order matters.** `P V M` means the rightmost operation happens first. Swapping `M` and `V` changes the transform. Matrix multiplication is not commutative.

**Worked example (column vectors).** Apply `S = scale(2,1,1)`, then a 90° counter-clockwise Z rotation `R`, then translation `T = (2,0,0)` to point `p = (1,1,0,1)`. `S p = (2,1,0,1)`, `R S p = (-1,2,0,1)`, and `T R S p = (1,2,0,1)`. Therefore `M = T R S`; writing `S R T` would describe a different transform. The included C++ math tests assert the column-major storage and column-vector composition convention.

### 4.3 Perspective projection

For a right-handed OpenGL-style projection (default NDC depth -1 to +1), the perspective matrix is commonly written:

<pre class="matrix">P = | 1 / (a tan(theta/2))     0                0                 0 |
    | 0                       1 / tan(theta/2) 0                 0 |
    | 0                       0               -(f+n)/(f-n)     -2fn/(f-n) |
    | 0                       0               -1                0 |</pre>

`a` is aspect ratio, `θ` vertical field of view, `n` near distance and `f` far distance. The output has `w_clip = -z_view`; the perspective divide creates depth-dependent scaling. A wider FOV shows more of the scene and makes perspective distortion more noticeable.

**Where the matrix comes from.** Let `q = cot(θ/2)`. The vertical scale is `q`; the horizontal scale is `q/a`, preserving the chosen vertical FOV when the aspect ratio changes. The fourth row creates `w_clip = -z_view`, which causes distant points to shrink after division. The z coefficients are selected so that camera-space `z=-n` maps to NDC `-1` and `z=-f` maps to NDC `+1`. The sample math test evaluates both endpoints; it does not merely compare matrix entries.

**Depth precision:** perspective depth is non-linear after projection; values are concentrated toward the near plane. A very small near plane and extremely distant far plane can waste precision. Move the near plane outward when possible; do not set it to zero.

### 4.4 Normals, Euler angles and quaternions

Normals are directions perpendicular to a surface. Under a non-uniform scale, transforming a normal with the model matrix generally does not preserve perpendicularity. Use the inverse-transpose of the upper-left 3×3 transform:

<figure class="equation"><img src="equations/normal_matrix.svg" alt="Normal matrix equals inverse transpose of the model 3 by 3 matrix" /></figure>

Euler angles are intuitive but can suffer from gimbal lock and order dependence. Quaternions represent rotations without the same Euler singularity; normalize them and use spherical interpolation (`slerp`) for smooth interpolation between orientations. A quaternion is not a replacement for every matrix operation; it is a rotation representation.

### 4.5 GLM quick reference

```cpp
// NOT EXECUTED here: GLM headers are not installed in the PDF build environment.
#include <glm/glm.hpp>
#include <glm/gtc/matrix_transform.hpp>

using glm::vec3;
using glm::mat4;
vec3 forward = glm::normalize(target - eye);
mat4 model = glm::translate(mat4(1.0f), position);
model = glm::rotate(model, angleRadians, axis);
model = glm::scale(model, scale);
mat4 view = glm::lookAt(eye, target, up);
mat4 projection = glm::perspective(glm::radians(60.0f), aspect, 0.1f, 100.0f);
mat4 mvp = projection * view * model;
```

GLM is a header-only C++ mathematics library with GLSL-like types and conventions. Its transform functions expect radians for FOV/rotation parameters in the relevant APIs; convert degrees using `glm::radians` [R7]. The included `math.hpp` is a deliberately small teaching implementation with explicit column-major storage; it is not a replacement for a production math library.

**Compare the abstraction:** raylib's `Camera3D` and model functions hide much of the view/projection construction; raw OpenGL receives your matrix uniform but does not choose your camera semantics; Vulkan also needs matrices, but the depth/viewport conventions must be chosen consistently. The maths is not an OpenGL-only feature.

### API lens — who owns the math?

| Layer | What it handles | What remains yours |
|---|---|---|
| raylib | `Vector3`, `Matrix`, `Quaternion`, `Camera3D` helpers | Know coordinate conventions and inspect matrices when a model appears mirrored or clipped |
| Raw OpenGL | Accepts matrix/vector values through uniforms and vertex data | Construct transforms, choose multiplication convention, transform normals and keep depth conventions consistent |
| Vulkan | Does not prescribe a scene-math library | Same transforms, but account for Vulkan clip/depth convention and viewport |

**Build check:** expected result is the worked point `(1,2,0,1)` after `T·R·S`. Common failures: wrong matrix order, mixed row/column conventions, and degrees passed to a radians API. Exercise: transform the point by `R·T·S` and compare. **Why?** Matrix multiplication is not commutative, so changing the order changes the sequence of coordinate-space operations.

**Module 1 acceptance:** transform a point through model/view/projection; prove that `x × y = z`; build a camera basis; compare Euler and quaternion interpolation; verify near/far NDC mapping with a test.

**Five checks:** Why are points and directions represented with different `w`? Why is `P V M` right-to-left? What does the dot product say about two unit vectors? Why is a normal matrix inverse-transpose? What failure can Euler angles encounter?

**Cheat table:** point=`w=1`; direction=`w=0`; clip→NDC=`xyz/w`; `dot` measures alignment; `cross` gives perpendicular direction; normalize before using cosine-based lighting; GLM angle inputs are radians.

**Stretch:** implement `lookAt`, quaternion normalization and `slerp`, then compare the resulting camera rotation to Euler interpolation.

## 5. Module 2 — Pipeline, buffers and draw calls

**Pipeline position:** vertex fetch through per-sample processing - this module traces the complete raster pipeline.

### 5.1 Vertex input: VAO, VBO, EBO

![Figure 3. VAO, VBO and EBO relationships](diagrams/vao_buffers.svg){width=86%}

| Object | Stores / describes | Does not mean |
|---|---|---|
| VBO | Vertex attribute bytes in a buffer object | A complete mesh by itself |
| EBO/IBO | Vertex indices used by indexed drawing | A vertex array format |
| VAO | Vertex input format, enabled attributes and references/bindings to buffers; element-buffer binding is VAO state | A copy of the vertex data |
| Program | Linked shader stages and uniform state | Vertex geometry |
| FBO | Attachments and draw/read buffer routing | The texture/image data itself in every case |

```cpp {.keep-together}
// NOT EXECUTED here: illustrative OpenGL setup; GL/GLFW/GLAD headers are unavailable.
// Conceptual setup: 3 floats position + 3 floats color per vertex.
glBindVertexArray(vao);
glBindBuffer(GL_ARRAY_BUFFER, vbo);
glBufferData(GL_ARRAY_BUFFER, sizeof(vertices), vertices, GL_STATIC_DRAW);
glVertexAttribPointer(0, 3, GL_FLOAT, GL_FALSE, 6 * sizeof(float), (void*)0);
glEnableVertexAttribArray(0);
glVertexAttribPointer(1, 3, GL_FLOAT, GL_FALSE, 6 * sizeof(float), (void*)(3 * sizeof(float)));
glEnableVertexAttribArray(1);
```

`glVertexAttribPointer(index, size, type, normalized, stride, offset)` tells GL how to decode an attribute from the bound array buffer. The VAO remembers the format and buffer association. An indexed draw uses the EBO indices to reuse vertex records [R3].

### 5.2 Stage order and what actually happens

1. **Vertex fetch:** read attributes according to VAO state.
2. **Vertex shader:** run once per vertex invocation; compute `gl_Position` and varyings.
3. **Optional tessellation/geometry stages:** subdivide patches or process primitives when enabled.
4. **Post-processing and primitive assembly:** clipping, perspective divide, viewport transform and facing determination are part of the relevant fixed-function post-processing/assembly sequence.
5. **Rasterization:** convert primitives into fragments and interpolate shader outputs.
6. **Fragment shader:** compute fragment outputs such as color and optional depth.
7. **Per-sample processing:** scissor/stencil/depth tests, blending, write masks and framebuffer updates.

The authoritative OpenGL 4.6 specification and Khronos pipeline overview describe the full sequence and optional stages [R1, R2].

**Why clipping is before rasterization.** A primitive partly outside the clip volume must be clipped to the visible volume; otherwise vertices behind the camera or beyond the near plane can create invalid perspective divides and enormous screen-space triangles. After clipping, perspective division produces NDC. The viewport transform then maps NDC x/y to framebuffer coordinates. Face winding is evaluated under the configured front-face convention; culling can reject a face before fragment work.

### 5.3 Shader interface

```glsl
// NOT EXECUTED here: no GLSL compiler or OpenGL context is installed.
// Vertex shader output is interpolated for the fragment stage.
out vec3 vWorldNormal;
out vec2 vUV;

// Fragment shader inputs use matching names/types.
in vec3 vWorldNormal;
in vec2 vUV;
```

Interpolation qualifiers matter: `smooth` (the default) uses perspective-correct interpolation; `noperspective` is linear in screen space; `flat` carries one provoking-vertex value across the primitive. Integer attributes must be handled with appropriate integer attribute formats and `flat` shader inputs where required.

### 5.4 Depth, stencil, blending and MSAA

- Depth testing compares a fragment/sample depth to the depth attachment. A common setup clears depth to 1 and uses `GL_LESS`; the choice must match the projection/depth convention.
- Stencil is an integer-like per-sample mask/value used for region tests, outlines and more complex effects.
- Blending combines a new source output with the existing destination. Standard alpha blending uses source alpha and one-minus-source-alpha, but alpha is not automatically a physically correct transparency solution for every draw order.
- MSAA stores multiple coverage/depth samples per pixel to reduce geometric edge aliasing; shader shading may still occur at fewer than one invocation per sample unless sample shading is used.

### 5.5 Debugging draw calls

| Symptom | Inspect first |
|---|---|
| Nothing drawn | Context current? Program linked? VAO bound? Attribute locations/stride correct? Draw count correct? |
| Triangle distorted | Wrong stride/offset/type, interleaved layout mismatch, index type mismatch |
| Object behind everything | Depth clear value, depth func, depth write mask, projection convention |
| Back side disappears | Winding order, `glFrontFace`, `glCullFace`, negative scale |
| Shader output all black | Program active, uniforms bound, texture unit/sampler correct, fragment output assigned |
| Flickering surfaces | Z-fighting, duplicate geometry, depth precision, polygon offset where appropriate |

### API lens — vertex data and draw submission

| Layer | What it handles | What remains yours |
|---|---|---|
| raylib | Mesh structures, uploads and calls such as `DrawMesh` / `DrawModel` | Define mesh/material data; inspect uploads when debugging |
| Raw OpenGL | VAO/VBO/EBO formats, shader program, uniforms and draw call | Ensure stride, offset, index type, VAO and program agree with the CPU layout |
| Vulkan | Buffers, memory allocation, vertex-input descriptions, pipeline state and recorded draws | Track resource lifetime, descriptor/pipeline compatibility, queue submission and synchronization |

**Build check:** expected result is an indexed triangle whose positions and colours match the CPU arrays. Common failures: incorrect stride/offset, wrong VAO, wrong index type or drawing before uploads complete. Exercise: add a UV attribute and inspect it as colour. **Why?** The GPU does not infer a C++ struct layout; vertex-input state defines how bytes become shader attributes.

**Module 2 acceptance:** draw a colored triangle, indexed cube, wireframe view and depth-tested overlapping objects; capture the frame and explain each important draw state.

**Five checks:** What does a VAO remember? What does the EBO index? Which stage writes clip-space position? Why is a fragment different from a pixel? Which tests can prevent a framebuffer write?

**Cheat table:** `glBufferData` allocates/uploads; `glVertexAttribPointer` defines layout; `glEnableVertexAttribArray` activates it; `glUseProgram` binds the shader program; `glDrawArrays` uses sequential vertices; `glDrawElements` uses indices; `glViewport` defines the viewport mapping.

**Stretch:** inspect a captured draw in RenderDoc and annotate the bound pipeline/program, vertex buffers, index buffer, textures, uniforms and output attachments.

## 6. Module 3 — Software rasterizer

**Pipeline position:** CPU implementation of clipping/triangle setup, rasterization, interpolation, depth and color output.

The GPU rasterizer is hardware, but the core mathematics can be written on the CPU. This is the most direct way to understand triangle coverage, barycentric coordinates, depth and interpolation.

### 6.1 Line rasterization: Bresenham

A line is continuous geometry, but a framebuffer is a discrete grid. Bresenham chooses the next pixel using an integer error term rather than calculating a floating-point distance to the ideal line for every pixel. A symmetric all-octant form is:

```cpp
int dx = abs(x1 - x0), sx = x0 < x1 ? 1 : -1;
int dy = -abs(y1 - y0), sy = y0 < y1 ? 1 : -1;
int error = dx + dy;
while (true) {
    plot(x0, y0);
    if (x0 == x1 && y0 == y1) break;
    int twice = 2 * error;
    if (twice >= dy) { error += dy; x0 += sx; }
    if (twice <= dx) { error += dx; y0 += sy; }
}
```

The error accumulator tracks which candidate pixel best approximates the ideal line. This avoids floating-point slope handling and works for horizontal, vertical, steep, shallow and reversed-direction lines. The provided rasterizer uses this routine to draw the triangle outline.

### 6.2 From triangle to pixels

![Figure 4. Barycentric coordinate idea](diagrams/raster_math.svg){width=72%}

For triangle vertices `A`, `B`, `C`, a point `P` inside the triangle can be written:

<figure class="equation"><img src="equations/barycentric.svg" alt="P equals alpha A plus beta B plus gamma C, with weights summing to one and non-negative" /></figure>

The weights are barycentric coordinates. They can be computed using signed edge functions/areas. If any weight is negative (under a consistent orientation test), the sample lies outside. The sample point is normally pixel-centred at `(x+0.5, y+0.5)`.

**Worked example.** For the right triangle `A=(0,0)`, `B=(4,0)`, `C=(0,4)`, sample `P=(1,1)` has barycentric weights `(α,β,γ)=(0.5,0.25,0.25)`. They are all non-negative and sum to one, so P is inside. If a scalar attribute is `q(A)=0.2`, `q(B)=0.4`, `q(C)=0.6`, its affine screen-space value is `0.5(0.2)+0.25(0.4)+0.25(0.6)=0.35`. For perspective-correct UVs, use the reciprocal-w expression in the next subsection instead.

### 6.3 Z-buffer

For every pixel/sample, store the nearest depth found so far. When a new fragment arrives, compare its depth to the stored depth; if it is nearer, update both depth and color. Clear depth at frame start. The exact comparison and depth range depend on the chosen convention (standard depth versus reversed-Z). In standard OpenGL depth, the default NDC z range `[-1,+1]` is mapped to window depth `[0,1]`; with a conventional clear value 1 and `GL_LESS`, smaller depth wins. A reversed-Z setup deliberately changes projection, clear value and comparison together; do not change only the comparison function.

**Shared-edge rule.** Adjacent triangles must agree on which triangle owns a sample exactly on their common edge. A top-left (or equivalent API-defined) fill convention prevents cracks and double coverage. The teaching rasterizer does not implement clipping or a complete API-equivalent top-left setup; its limits are documented next to the code output.

### 6.4 Perspective-correct interpolation

Screen-space barycentric coordinates are not sufficient for perspective-correct UV interpolation. If `w_i` are the original clip-space w values, interpolate:

<div class="equation-display" role="math" aria-label="Perspective-correct UV interpolation">
  <span>uv(P) = </span>
  <span class="fraction"><span>Σ<sub>i</sub> λ<sub>i</sub> (uv<sub>i</sub> / w<sub>i</sub>)</span><span>Σ<sub>i</sub> λ<sub>i</sub> / w<sub>i</sub></span></span>
</div>

Depth in NDC is linearly interpolated in screen space; generic smooth varyings use reciprocal-w correction. This is why a texture can look warped when UVs are interpolated naively after perspective projection.

**Worked UV trace.** Use screen barycentrics `(0.5,0.25,0.25)`, clip-space w values `(1,2,4)` and UV vertices `(0,0)`, `(1,0)`, `(0,1)`. The denominator is `0.5/1 + 0.25/2 + 0.25/4 = 0.6875`. The corrected UV is `(0.125/0.6875, 0.0625/0.6875) ≈ (0.1818, 0.0909)`. The naive affine UV would be `(0.25,0.25)`, which is different. This example is also reproduced by the independent Python check in the build project.

### 6.5 What the included rasterizer does

`examples/software_rasterizer.cpp` draws a triangle into a CPU color buffer, draws an outline with Bresenham, computes barycentric coordinates at pixel centres, performs a depth test, corrects UV interpolation with reciprocal clip-w, and writes a binary PPM image. It deliberately starts from screen-space vertices: clipping, viewport transform, triangle setup and top-left edge rules are separate extensions to implement next.

![Figure 5. Output from the CPU software rasterizer](rasterizer.png){width=82%}

**Current limitation:** this is a one-triangle teaching rasterizer, not a drop-in OpenGL implementation. It maps already-defined screen-space vertices, uses an edge/barycentric test, interpolates UVs and writes a checker texture. Shared-edge consistency needs a top-left fill convention; robust clipping is needed before rasterizing arbitrary triangles; interpolation and depth must follow the selected clip-space convention. A full CPU model viewer additionally needs mesh import, homogeneous clipping, viewport mapping, culling, texture formats/filtering and a robust depth convention.

### API lens — rasterization ownership

| Layer | What it handles | What remains yours |
|---|---|---|
| raylib | Hardware rasterization hidden behind mesh draw calls | Reason about coverage, depth and interpolation when diagnosing artefacts |
| Raw OpenGL | Fixed-function clipping/rasterization/interpolation after shader stages | Supply clip-space positions and state; you normally do not write a CPU pixel loop |
| Vulkan | Hardware rasterization through explicit pipeline state | Configure rasterization, multisampling, depth/stencil and attachment formats |

**Build check:** expected result is a triangle with no holes, correct depth ordering and a checker texture that does not swim under perspective. Common failures: inconsistent edge rules, wrong winding, linear screen-space UV interpolation and depth-clear mismatch. Exercise: render UV, barycentric weights and depth as debug images. **Why?** Pixel coverage and attribute interpolation are separate problems; correct coverage alone does not guarantee perspective-correct texture coordinates.

**Module 3 acceptance:** render multiple triangles; add a top-left rule; clip a triangle against the near plane; display a depth visualization; then add perspective-correct normals and texture filtering.

**Five checks:** What does a barycentric weight represent? What condition means a point is inside? Why use pixel centres? Why do UVs need reciprocal-w correction? Why must the depth buffer be cleared?

**Cheat table:** bounding box limits work; barycentric weights test coverage; z-buffer resolves visibility; reciprocal-w corrects smooth varyings; top-left rule avoids cracks/double coverage on shared edges.

**Stretch:** load a simple OBJ mesh and rasterize it without OpenGL; output depth, UV and normal debug images.

## 7. Module 4 — Shaders and GLSL

**Pipeline position:** programmable vertex and fragment stages, plus full-screen post-processing passes.

GLSL is a programming language for GPU shader stages. A shader is compiled, stages are linked into a program, and that program is bound for drawing. The full GLSL 4.60 language specification is the reference for language rules [R4].

### 7.1 Vertex and fragment shader

The included `shaders/basic.vert` receives position and color attributes, multiplies the point by `uMVP`, and passes color to the fragment shader. `shaders/basic.frag` writes that interpolated color to the framebuffer.

**Minimal complete pair (GLSL 4.60):**

```glsl {.keep-together}
// NOT EXECUTED here: requires a current OpenGL 4.6 Core context and driver compiler.
// basic.vert
#version 460 core
layout(location = 0) in vec3 aPosition;
layout(location = 1) in vec3 aColor;
uniform mat4 uMVP;
out vec3 vColor;
void main() {
    gl_Position = uMVP * vec4(aPosition, 1.0);
    vColor = aColor;
}
```

```glsl {.keep-together}
// NOT EXECUTED here: matching fragment stage for basic.vert.
// basic.frag
#version 460 core
in vec3 vColor;
layout(location = 0) out vec4 outColor;
void main() {
    outColor = vec4(vColor, 1.0);
}
```

The vertex shader writes clip-space position and a per-vertex colour. The rasterizer interpolates `vColor` for covered samples using the declared interpolation mode. The fragment shader receives that value and writes an RGBA output. If the attribute locations, types or shader interfaces do not match the VAO/program setup, the result may be constant, undefined for the intended design, or visibly wrong; inspect both compile and link logs.

| GLSL item | Role |
|---|---|
| `in` | Input from previous stage / vertex attributes |
| `out` | Output to next stage / framebuffer |
| `uniform` | Program parameter shared across shader invocations for a draw state |
| `layout(location=...)` | Explicit attribute/output binding location |
| `sampler2D` | Opaque texture sampler referencing a texture unit |
| `texture(sampler, uv)` | Sample a texture using sampler state |
| `discard` | Discard the current fragment |
| `gl_Position` | Clip-space vertex position output |
| `gl_FragCoord` | Fragment window-space coordinate input |

### 7.2 Textures and sampling

A texture object stores image levels and format; a sampler controls filtering/wrap/compare behavior (depending on how it is configured). Texture coordinates are not pixel coordinates. UVs commonly use a normalized range, but address modes define what happens outside it.

- Nearest filtering selects a texel; linear filtering blends nearby texels.
- Mipmaps store progressively smaller levels to reduce aliasing at distance/oblique angles.
- Anisotropic filtering improves oblique texture sampling but costs additional work.
- Normal maps encode tangent-space normal directions; they are not ordinary color textures. Decode from `[0,1]` to `[-1,1]`, transform through a valid TBN basis, normalize, then light.

### 7.3 Post-processing

Render the scene to a texture attached to an FBO, then draw a full-screen triangle/quad sampling that texture. Grayscale, blur, bloom, edge detection, vignette and tone mapping are examples. The included `grayscale.frag` gives a simple luminance conversion. The luminance coefficients assume linear RGB values and a Rec.709-style weighting; a full color-managed display path needs the correct transfer function. Bloom typically thresholds bright radiance, blurs the extracted image at one or more scales, and composites it with the scene. A separable blur applies a horizontal kernel then a vertical kernel; for a square `k × k` kernel this reduces work from roughly `k²` samples per output pixel to `2k`, when the kernel is separable.

**Color-space rule:** lighting, blending in a linear workflow, and physically meaningful averages should operate on linear-light values. Convert sRGB texture colour inputs to linear before lighting; encode the final display output once. Normal/roughness/metallic maps are data textures, not sRGB colour inputs.

**Debugging shader failure:** read the compile log, link log, bind the intended program, verify uniform locations and update timing, check texture-unit mapping, output a constant color first, then add calculations one at a time. Visualize normals as `N*0.5+0.5`; use wireframe and RenderDoc to isolate geometry vs shading.

### API lens — shader lifecycle

| Layer | What it handles | What remains yours |
|---|---|---|
| raylib | Shader loading, uniform setters and common material integration | Match shader inputs to mesh data and inspect compile/link logs |
| Raw OpenGL | GLSL compilation/linking, uniforms, texture units and framebuffer passes | Manage interfaces, bindings, sampler state and pass ordering |
| Vulkan | Shader modules (commonly SPIR-V), descriptor layouts, pipeline layouts and explicit pipeline creation | Compile/validate shader binaries, keep layouts compatible and manage resource transitions |

**Build check:** expected result is a textured object whose UVs and normal map can be visualized independently; grayscale/blur affects only the intended render target. Common failures: mismatched varyings, wrong sampler unit, sRGB treated as linear, or sampling the same attachment being written. Exercise: make a UV-gradient shader, then a separable blur. **Why?** A shader stage only sees declared inputs; resource state and colour encoding are part of the algorithm.

**Module 4 acceptance:** build a shader playground with hot reload, uniform controls, checker texture, normal map, grayscale and blur. Display compile/link logs in the UI.

**Five checks:** Difference between `in` and `uniform`? What does `gl_Position` contain? Why use mipmaps? Why decode a normal map? Why is `discard` not the same as writing alpha zero?

**Cheat table:** compile shader → inspect log → attach stages → link program → inspect link log → bind program → set uniforms → draw. Never assume compilation succeeded merely because a program object exists.

**Stretch:** implement separable Gaussian blur (horizontal then vertical) and compare it to a single large 2D kernel.

## 8. Module 5 — Lighting

**Pipeline position:** mostly fragment shading; shadow maps add an earlier light-view depth pass.

Lighting is a model of how surface orientation, material parameters, incoming light and view direction produce an outgoing color. Start with local models so the geometry is clear; move to energy-based BRDF/PBR models later.

### 8.1 Lambert diffuse

For normalized normal `N` and light direction `L`:

<figure class="equation"><img src="equations/lambert.svg" alt="Lambert diffuse intensity equals diffuse coefficient times light intensity times max of normal dot light and zero" /></figure>

`N·L` is the cosine of the angle between the surface normal and incoming light direction. The max prevents negative contribution on the back side. This is a simple diffuse model; the physically based Lambert BRDF includes a `1/π` normalization factor.

**Worked example.** Let `N=(0,1,0)` and let the normalized light direction be `L=(0,√2/2,√2/2)`. Then `N·L=√2/2≈0.7071`; the diffuse term is 70.7% of the unoccluded face-on value before multiplying by material and light intensity. If the light moves behind the surface so `N·L<0`, `max(N·L,0)` makes the direct diffuse contribution zero.

### 8.2 Phong and Blinn–Phong

Phong reflection adds an ambient approximation, diffuse term and specular term based on reflected light direction `R` and view direction `V`. Blinn–Phong uses the halfway direction `H = normalize(L+V)` and `max(N·H,0)^shininess`. Increasing shininess narrows the highlight. These are convenient legacy/teaching models, not full physical material models.

**Terminology:** the *Phong reflection model* is a lighting equation; *Phong shading* describes interpolating normals and evaluating lighting per fragment. They are not the same term.

### 8.3 Light types

| Light | Direction/attenuation idea | Common use |
|---|---|---|
| Directional | Same direction for all points; no distance attenuation in the simple model | Sun / distant source |
| Point | Direction from surface to light position; attenuation with distance | Bulb |
| Spot | Point light with a cone/cutoff | Torch / lamp |
| Area | Finite emitter surface; samples/integration approximate soft shadows | Window / panel |

A common simple point attenuation is `1/(kc + kl d + kq d²)`, but physical inverse-square attenuation is proportional to `1/d²` for point-source irradiance in free space.

### 8.4 Shadow mapping

1. Render scene depth from the light's point of view into a depth texture.
2. Render the scene from the camera.
3. Transform the surface point into light clip/texture coordinates.
4. Compare its light-space depth against the stored depth.
5. Apply a bias to reduce self-shadowing; filter several comparisons with PCF to soften aliasing.

Shadow acne comes from self-comparison precision; peter-panning comes from too much bias. PCF filters comparisons, not the underlying geometry. Cascaded shadow maps split a camera frustum into depth ranges for large outdoor scenes. Screen-space ambient occlusion estimates local occlusion from depth/normal buffers; it is an approximation, not true global illumination.

### API lens — lighting data and visibility

| Layer | What it handles | What remains yours |
|---|---|---|
| raylib | Basic material/light helpers can hide uniform setup and common shading code | Understand the selected lighting model; inspect normals and parameters |
| Raw OpenGL | Executes the lighting shader and shadow passes you write | Supply consistent spaces, light uniforms, shadow maps, bias and filtering |
| Vulkan | Runs the same shading mathematics under explicit passes/pipelines and synchronization | Allocate shadow resources, transition layouts, bind descriptors and synchronize reads |

**Build check:** expected result is diffuse response changing with `max(N·L,0)` and a shadow edge softened by PCF. Common failures: unnormalized vectors, mismatched coordinate spaces, excessive bias and double colour conversion. Exercise: rotate the normal through 0°, 45° and 90° to the light with ambient terms disabled. **Why?** Lambert response measures projected incoming light onto a unit normal.

**Module 5 acceptance:** lit rotating model with directional + point + spot lights, normal visualization, a shadow map and PCF controls. Include a no-light/white-albedo debug view.

**Five checks:** What does `max(N·L,0)` do? Difference between Phong reflection and Phong shading? Why use light-space depth? What causes acne? Why is SSAO approximate?

**Cheat table:** normalize `N`, `L`, `V`; clamp diffuse cosine; keep colors linear while lighting; use normal matrix under non-uniform scale; check shadow coordinates/bias before blaming PCF.

**Stretch:** implement a simple PCF kernel and compare hard shadows, 3×3 PCF and 5×5 PCF with fixed capture conditions.

## 9. Module 6 — Real scenes and model viewing

**Pipeline position:** asset ingestion and CPU scene preparation feed vertex input, multiple passes and final composition.

A real scene is more than a mesh. It contains transforms, cameras, materials, textures, lights, hierarchy, animation and render state.

### 9.1 Model loading

A loader such as Assimp converts multiple asset formats to a common scene representation. glTF 2.0 is especially useful for runtime asset interchange: it defines scenes/nodes, meshes, accessors/buffers, textures, cameras, animations and a metallic-roughness material model [R8].

**glTF rules to notice:** right-handed coordinates; +Y up; +Z forward; metres; radians; material `pbrMetallicRoughness`; node transforms compose through the hierarchy. An imported asset may still require application-specific conversion if your engine's basis differs.

### 9.2 Scene graph

A node has a local transform and children. A child's world transform depends on the parent:

<figure class="equation"><img src="equations/scene_graph.svg" alt="Child world matrix equals parent world matrix times child local matrix" /></figure>

Use hierarchy for articulated models, camera rigs, lights attached to objects and object group transforms. A scene graph is a transform/organization structure; it is not the same thing as ECS or a render graph.

### 9.3 Cameras and visibility

- FPS camera: yaw/pitch orientation, position and movement in camera basis.
- Orbit camera: target, radius, azimuth/elevation; useful for model viewers.
- Frustum culling: reject bounding volumes fully outside clip planes.
- Instancing: submit repeated geometry with per-instance transforms/attributes.
- Skybox: draw an environment background, usually with translation removed from the view transform.
- FBO: render to texture for post effects, mirrors, minimaps, shadow maps or UI composition.
- MSAA: use multisample attachments and resolve to a single-sample target before sampling normally.

### API lens — scene and asset ownership

| Layer | What it handles | What remains yours |
|---|---|---|
| raylib | `Model`, `Mesh`, `Material`, camera and render-texture helpers | Choose asset conventions, update transforms and decide when to unload resources |
| Raw OpenGL | Mesh buffers, textures, samplers, FBOs and draw submission | Build scene graph, import mapping, culling, instancing and ownership |
| Vulkan | Explicit images/buffers, descriptors, pipeline and command-buffer resources | Scene organization plus GPU memory/lifetime and synchronization policy |

**Build check:** expected result is a loaded model with a controllable camera, visible hierarchy transforms and render-to-texture preview. Common failures: applying a parent transform twice, ignoring node transforms, forgetting units, or destroying an in-flight resource. Exercise: render each node's local axes and bounding box. **Why?** A scene graph composes parent and local transforms; it does not flatten every object into unrelated world constants.

**Module 6 acceptance:** load one glTF model; show orbit camera, wireframe, bounding box, normal visualization, directional light, environment background, frustum-culling toggle and an instanced object row.

**Five checks:** Why does node hierarchy multiply parent and local transforms? What does a frustum culler test? What does instancing reduce? What does an FBO attach? Why is glTF's coordinate convention important?

**Cheat table:** asset load → validate buffers/accessors → build GPU mesh → build material/texture bindings → traverse nodes → update transforms → cull → submit draw calls.

**Stretch:** create a small asset viewer with a material inspector and screenshot capture; record the model's coordinate conversion instead of hiding it in unexplained constants.

## 10. Module 7 — Ray tracing and path tracing

**Pipeline position:** an alternative visibility/shading path; rays intersect scene geometry and write radiance to an image, bypassing triangle rasterization for primary visibility.

Rasterization asks which primitives cover samples; ray tracing asks which scene surfaces a ray intersects. It is a different visibility strategy, but it uses the same vectors, camera transforms, geometry and materials.

![Figure 6. Ray/path tracing loop](diagrams/ray_trace.svg){width=100%}

### 10.1 Camera ray

For each pixel, construct a ray:

<figure class="equation"><img src="equations/ray.svg" alt="Ray r of t equals origin plus t times direction, for t non-negative" /></figure>

`o` is the ray origin; `d` is its direction. Test scene primitives and keep the nearest valid positive `t` inside the interval. Shoot multiple jittered rays per pixel and average them for anti-aliasing.

### 10.2 Ray–sphere intersection

For sphere center `C`, radius `r`, ray origin `O`, direction `D`:

<figure class="equation"><img src="equations/sphere.svg" alt="Ray and sphere intersection equation: norm of O plus t D minus C squared equals radius squared" /></figure>

Expanding gives `a t² + 2h t + c = 0`, where `a=D·D`, `h=(O-C)·D`, and `c=|O-C|²-r²`. A non-negative discriminant means a real intersection. Try the smaller root first; reject roots outside the allowed `[t_min,t_max]` interval.

### 10.3 Materials and paths

- Diffuse: scatter into a hemisphere around the surface normal.
- Metal: reflect the incoming direction, optionally perturb it by roughness.
- Dielectric glass: choose reflection or refraction using Fresnel probability; total internal reflection forces reflection.
- Environment: if a ray misses all geometry, return background/environment radiance.
- Path throughput: multiply the sampled material response along bounces; for the included cosine-weighted Lambertian sampling, the BRDF × cosine / PDF factor reduces to the albedo. Stop at a maximum depth or use Russian roulette to terminate low-contribution paths.

The rendering equation is an integral over incoming directions. A path tracer estimates it with Monte Carlo samples; more samples reduce variance but cost more time. Importance sampling makes samples more likely in directions that contribute strongly, but the estimator must divide by the sampling probability density (PDF). Russian roulette terminates low-throughput paths; to keep the estimator unbiased, surviving paths must be divided by the survival probability. Importance sampling and a BVH are major next steps. Peter Shirley's freely available series walks through a brute-force path tracer, then BVHs and further features [R10, R11].

### 10.4 BVH and parallel rendering

A Bounding Volume Hierarchy is a tree of axis-aligned bounding boxes (AABBs). First test the ray against a node box; only descend to child boxes/objects if it intersects. The included `examples/bvh_demo.cpp` constructs a median-split tree over 96 deterministic AABBs, traces 400 deterministic rays, and asserts that the nearest hit matches brute force. It reports node and leaf-box test counts. This isolates the acceleration structure from the path tracer's four-sphere scene, where a hierarchy would not be meaningful. A median split is easier to implement; a surface-area heuristic (SAH) spends more build work to seek lower expected traversal cost. Neither is universally best: static scenes can justify a slower higher-quality build, while frequently moving geometry may need cheaper rebuilds or refitting.

Pixels/samples can often be parallelized because each output pixel is independent once scene data is immutable. The included CPU tracer uses a small atomic tile counter: a worker claims the next 8-row tile, renders every pixel in that tile, and writes only to those pixel slots. Every pixel derives its own `std::mt19937` seed from a stable pixel ID, so scheduling order does not change the random sequence for that pixel. The atomic protects tile allocation; it does not protect image writes, which are safe because tiles do not overlap. Join all workers before writing the image to disk.

```cpp
// C++20 scheduling excerpt from examples/raytracer.cpp
std::atomic<int> nextTile{0};
workers.emplace_back([&] {
    for (;;) {
        const int y0 = nextTile.fetch_add(tileHeight, std::memory_order_relaxed);
        if (y0 >= height) break;
        const int y1 = std::min(y0 + tileHeight, height);
        for (int y = y0; y < y1; ++y)
            render_disjoint_row(y); // pixel RNG seeded from stable pixel ID
    }
});
for (auto& worker : workers) worker.join();
```

This is a scheduling excerpt; the complete, compiled rendering and per-pixel RNG implementation is in `examples/raytracer.cpp`.

Use a work-stealing queue only after a simple tile split is correct; measure load imbalance before adding scheduling complexity. The included program reports worker count and elapsed time, but one run is not evidence of a speedup: compare repeated runs, serial and parallel versions, warm-up, CPU affinity, resolution and sample count before making a performance claim.

**GPU-port bridge (connect this to the CUDA track):** first flatten scene geometry/materials into device-friendly arrays; then port one ray–sphere or ray–AABB test; dispatch one thread per ray/pixel; validate against the CPU result; finally add a BVH traversal stack and measure divergence, memory coalescing and stack pressure. A CPU BVH and a GPU traversal layout may differ because SIMD/SIMT execution and memory traffic change the cost model. Do not start by translating every CPU class into a GPU class.

![Figure 7. Output from the included CPU path tracer](raytracer.png){width=100%}

### API lens — ray generation and traversal

| Layer | What it handles | What remains yours |
|---|---|---|
| raylib | Basic drawing API does not provide a general path-tracing integrator | Build CPU ray logic or use a dedicated ray-tracing backend |
| Raw OpenGL | Rasterization pipeline; compute shaders can execute custom ray tests | Implement ray generation/traversal/shading in CPU or compute code and manage buffers/dispatch |
| Vulkan | Compute/graphics queues and optional ray-tracing extensions when supported | Choose supported features, build acceleration structures when used, synchronize build/trace/readback |

**Build check:** expected result is a repeatable fixed-seed image with diffuse, metal and dielectric objects distinguishable. Common failures: selecting a negative root, not offsetting the next ray origin, invalid refraction at total internal reflection and incorrect Russian-roulette compensation. Exercise: compare primitive-test counts before/after a BVH. **Why?** A BVH rejects whole bounds while preserving the closest-hit result.

**Module 7 acceptance:** render diffuse, metal and dielectric spheres; add anti-aliasing; verify deterministic tiled multithread output; run the BVH/brute-force correctness demo; then integrate the hierarchy into the path tracer and compare intersection counts.

**Five checks:** Why use nearest positive `t`? What is total internal reflection? Why average samples? What does a BVH bound? Why does path throughput multiply across bounces?

**Cheat table:** ray=`origin+ t*direction`; nearest root wins; orient normal against ray; diffuse=hemisphere; metal=reflect; dielectric=Fresnel reflect/refract; BVH=hierarchical rejection; average samples then apply display transfer/tone mapping.

**Stretch:** create a Cornell-box-like scene with an area-light approximation, BVH and 64+ samples/pixel; produce a reproducible benchmark table.

## 11. Module 8 — PBR and advanced rendering

**Pipeline position:** fragment/material evaluation and environment-lighting passes, followed by HDR post-processing.

Physically Based Rendering aims for consistent material behavior under different lighting. It does not mean every surface simulation is physically exact; it means the shading model uses parameters and energy behavior grounded in physical approximations.

### 11.1 Metallic–roughness workflow

Common material inputs: base color, metallic factor, roughness factor, normal, occlusion and emissive. glTF 2.0 uses a metallic-roughness model for its standard PBR material representation [R8].

![Figure 8. PBR shading inputs and outputs](diagrams/pbr.svg){width=100%}

### 11.2 Cook–Torrance microfacet BRDF

A common microfacet specular term is:

<figure class="equation"><img src="equations/cook_torrance.svg" alt="Cook Torrance specular BRDF microfacet equation with distribution, Fresnel and geometry terms" /></figure>

- `D`: normal distribution function (e.g. GGX/Trowbridge–Reitz) describing microfacet orientation.
- `F`: Fresnel term (often Schlick approximation) describing reflectance by angle.
- `G`: geometry/masking-shadowing term describing microfacet visibility.
- `h`: halfway vector between light and view directions.

The common specular term is `f_spec = D·F·G / (4 (N·L)(N·V))`, with positive dot products required. For GGX, with `α = roughness²`, one common normal-distribution form is `D = α² / {π[(N·H)²(α²−1)+1]²}`. Schlick Fresnel is `F = F0 + (1−F0)(1−V·H)^5`. Exact geometry/visibility approximations vary; keep the chosen convention consistent and compare against a known reference.

In the metallic-roughness workflow, dielectric `F0` is commonly around 0.04 in linear reflectance; metal base colour becomes the coloured `F0` and its diffuse lobe is suppressed. A common energy split is `kS=F` and `kD=(1−kS)(1−metallic)`. Roughness controls the microfacet distribution width, not simply “blur the final image”. The glTF specification defines the material factors and texture channels used by its metallic-roughness representation [R8].

### 11.3 IBL, HDR and tone mapping

Image-Based Lighting samples an environment map for indirect illumination and prefiltered specular reflections. A common split-sum approximation stores diffuse irradiance and a roughness-dependent specular prefilter; a BRDF lookup texture accounts for view/roughness terms. HDR buffers store values above display white. Exposure scales scene radiance, and tone mapping compresses it to display range; then the correct display transfer function/sRGB conversion is applied. Do not gamma-correct every intermediate calculation—do lighting in linear space.

### 11.4 Deferred shading, SSAO and MSAA

Deferred shading writes surface properties (position/depth, normal, albedo/material data) to a G-buffer in a geometry pass, then computes lighting in a later pass. It can reduce repeated light evaluation over hidden geometry in many-light scenes, but uses memory bandwidth and complicates transparency/MSAA. SSAO estimates local occlusion from screen-space data. Bloom usually extracts bright areas, blurs them and composites back; it is not a light-transport model.

### API lens — material model and render passes

| Layer | What it handles | What remains yours |
|---|---|---|
| raylib | Basic materials and shader loading; not a complete glTF/IBL PBR renderer by default | Implement/select a BRDF, environment lighting and tone mapping |
| Raw OpenGL | Shader stages, textures, FBOs and pass execution | Implement microfacet BRDF, prefiltered environment maps, HDR targets and pass order |
| Vulkan | Explicit images, formats, pipelines, descriptors and barriers | Manage HDR/IBL resources, attachment layouts, pass dependencies and formats |

**Build check:** expected result is a metallic/roughness grid whose highlight width changes with roughness and whose metals show coloured reflections. Common failures: lighting in sRGB, missing `1/π` in Lambertian diffuse BRDF, energy double-counting and wrong roughness remapping. Exercise: hold light/camera fixed and sweep roughness from 0.05 to 1.0. **Why?** The microfacet distribution changes the statistical orientation of surface facets and therefore the specular lobe.

**Module 8 acceptance:** render a grid of metallic/roughness spheres under direct lighting and an environment map; show HDR exposure/tone-mapping controls; compare forward and deferred lighting for a simple scene.

**Five checks:** What do D, F and G represent? Why does roughness change highlight width? What is IBL? Why tone map HDR? Why should lighting calculations be linear?

**Cheat table:** base color=reflectance input; metallic=dielectric/metal mix; roughness=microsurface distribution; IBL=environment illumination; HDR=scene intensity range; tone mapping=display mapping; sRGB=display transfer.

**Stretch:** implement GGX distribution, Schlick Fresnel and Smith geometry; compare your result with the glTF metallic-roughness reference asset.

## 12. Module 9 — Modern APIs: Vulkan and wgpu

**Pipeline position:** API-level resource creation, pipeline state, command recording, submission and synchronization around the GPU stages.

OpenGL is stateful: the application configures context/global/object state and submits draws. Vulkan exposes more explicit control over device objects, memory, command recording, queues and synchronization. That explicitness can improve predictability and control, but adds substantial responsibility. Do not jump to Vulkan before you can explain resource lifetime, render passes/dynamic rendering, barriers and frame overlap.

| Concern | raylib | Raw OpenGL | Vulkan |
|---|---|---|---|
| Window/input | Included | Usually GLFW/SDL | Usually GLFW/SDL surface integration |
| Buffer creation | High-level mesh/model API | GL object/state APIs | Explicit buffer/memory objects |
| Shaders | Shader loading API; hides much setup | GLSL program compile/link | SPIR-V modules/pipeline state typically |
| Draw submission | High-level drawing calls | GL draw calls | Record command buffers, submit queues |
| Synchronization | Mostly hidden | Driver/context semantics; explicit sync objects when needed | Explicit semaphores, fences and barriers |
| Memory control | Mostly hidden | Buffer/storage APIs and usage hints | Explicit allocation/binding/lifetime |

![Figure 9. Vulkan host-to-device submission and synchronization roles](diagrams/vulkan_submission.svg){width=100%}

**How to read the figure:** command buffers record work; a queue submission schedules it; semaphores express device/queue dependencies; a fence lets the host observe completion; a pipeline barrier makes an execution/memory dependency inside a queue explicit. These objects solve different synchronization problems; they are not interchangeable.

**Vulkan concepts:** instance → physical device → logical device/queues → surface/swapchain → images/views → render target/pipeline → descriptor sets → command buffers → queue submission → synchronization/presentation. The Vulkan 1.4 specification defines command buffers as recorded command sequences submitted to queues; barriers/synchronization specify resource dependencies. The registry text checked for this edition was version 1.4.372, published on 18 December 2026 [R9].

**Important coordinate difference:** default OpenGL clip-depth/NDC convention is `z ∈ [-1,+1]`; Vulkan's default depth clip volume maps to `z ∈ [0,+1]`. Vulkan viewport origin/height can also change framebuffer orientation. Do not paste an OpenGL projection matrix into Vulkan without accounting for the chosen depth and viewport convention [R1, R12].

**wgpu route:** wgpu provides a safer cross-platform Rust API with explicit resource/pipeline/pass concepts, but it is not “OpenGL with Rust syntax”. Learn `Instance`, `Adapter`, `Device`, `Queue`, buffers/textures, bind groups, render pipelines, command encoders, surface configuration and shader interface layout. WGSL is the common portable shader route. This edition uses the wgpu 31.0.1 API documentation as a reference point; crate APIs evolve, so pin a crate version in `Cargo.toml` when you start the project [R20]. The Rust track can connect here after ownership and async basics are comfortable.

### 12.1 Compute shaders and GPU work

A compute shader is dispatched as workgroups, not as triangle primitives. Each invocation can identify itself with `gl_GlobalInvocationID`; applications must ensure writes are in bounds and synchronize before another GPU stage consumes the results.

```glsl
// NOT EXECUTED here: no GLSL compiler or OpenGL context is installed.
#version 460 core
layout(local_size_x = 256) in;
layout(std430, binding = 0) buffer Values { float values[]; };
uniform uint elementCount;
void main() {
    uint i = gl_GlobalInvocationID.x;
    if (i >= elementCount) return;
    values[i] = values[i] * 2.0;
}
```

```cpp
// NOT EXECUTED here: requires an OpenGL 4.3+ compute-capable context.
// After binding the compute program and storage buffer:
glDispatchCompute((elementCount + 255u) / 256u, 1, 1);
glMemoryBarrier(GL_SHADER_STORAGE_BARRIER_BIT |
                GL_VERTEX_ATTRIB_ARRAY_BARRIER_BIT);
```

`local_size_x` defines the number of local invocations in a workgroup dimension; the dispatch count is in workgroups, not total invocations. For `N=1000` values and `local_size_x=256`, dispatch `ceil(1000/256)=4` workgroups, producing 1024 invocations; the `i >= elementCount` guard safely rejects the final 24. The barrier bits must describe the later access path. Do not assume that dispatch completion makes every later access coherent without the required memory dependency. Vulkan expresses these dependencies through pipeline/access scopes and barriers rather than this OpenGL call.

### API lens — explicitness gradient

| Layer | What it handles | What remains yours |
|---|---|---|
| raylib | Hides most context, command-recording and synchronization details | Focus on frame structure and shader/resource concepts first |
| Raw OpenGL | Driver manages much scheduling/state validation; app controls object/state binding | Track resource usage, context ownership, explicit sync where needed and captures |
| Vulkan | Exposes device selection, command buffers, queues, semaphores/fences, barriers and memory lifetime | Design synchronization and resource lifetime deliberately; validation layers do not prove correctness |

**Build check:** expected result is a triangle with validation clean and no resource hazard; compute dispatch is four workgroups for 1,000 elements at 256 invocations each. Common failures: confusing fence/semaphore, dispatching elements instead of workgroups, or specifying the wrong consumer access in a barrier. Exercise: write a dependency table for upload → compute → vertex read. **Why?** Vulkan makes ordering and visibility explicit because independent GPU queues/stages do not inherit all implicit assumptions of immediate-mode drawing.

**Module 9 acceptance:** explain one frame's resource and synchronization dependencies; build a triangle using Vulkan Tutorial or Learn Wgpu; validate with Vulkan validation layers; do not proceed until the frame loop is stable.

**Five checks:** Why is Vulkan explicit? What does a command buffer hold? Difference between semaphore and fence? Why must resource hazards be synchronized? What is the OpenGL/Vulkan NDC depth difference?

**Cheat table:** command buffer=recorded work; queue=execution submission endpoint; fence=host-visible completion; semaphore=GPU submission dependency; barrier=resource memory/execution dependency; descriptor set=shader resource bindings.

**Stretch:** render the same rotating triangle in raw OpenGL and Vulkan/wgpu; document every object and synchronization responsibility that the higher-level API removes or retains.


### 12.2 Same concept across the three API levels

| Concept | raylib | Raw OpenGL | Vulkan |
|---|---|---|---|
| Vectors / matrices | `Vector3`, `Matrix`, `Quaternion` helpers | Your math library/GLM; upload uniforms | Same math, plus deliberate clip/depth convention |
| Mesh storage | `Mesh`, mesh upload helpers | VAO + VBO + EBO | `VkBuffer` + memory allocation + vertex input state |
| Shader | `LoadShader`, `SetShaderValue` | Compile/link GLSL program | Shader modules (commonly SPIR-V) + pipeline layout/state |
| Texture/material | `Texture2D`, `Material`, maps | Texture objects, units/samplers, material uniforms | `VkImage`, image view, sampler, descriptor binding |
| Draw | `DrawModel`, `DrawMesh` | `glDrawArrays` / `glDrawElements` | `vkCmdDraw` / `vkCmdDrawIndexed` recorded in a command buffer |
| Off-screen render | `RenderTexture2D`, `BeginTextureMode` | FBO + texture/renderbuffer attachments | Image attachments in a render pass/dynamic-rendering scope |
| Depth/blend state | High-level state helpers | Context state such as depth func and blend func | Explicit graphics pipeline/dynamic state |
| Scene organization | `Model` and `Transform`; higher scene logic is app-owned | App-owned scene graph/ECS | App-owned scene graph/ECS |
| GPU synchronization | Mostly hidden by the library | Driver/context semantics plus GL sync objects when required | Explicit semaphores, fences and barriers |
| Debugging | Logs, helper inspection and frame capture | GL debug output + RenderDoc | Validation layers + RenderDoc |

raylib reduces setup and keeps the learning loop short. Raw OpenGL exposes more of the rendering state and resource binding. Vulkan exposes lower-level ownership/submission/synchronization responsibilities. The API abstraction changes; the underlying vector, transform, shading and visibility mathematics does not. Raylib's public cheatsheet documents its mesh/model/shader abstractions [R13].

## 13. Module 10 — Engine thinking

**Pipeline position:** CPU-side orchestration of the frame, resource lifetime and dependencies between render passes.

A renderer becomes an engine when it manages many systems and their lifetimes, not merely because it has a window and a cube.

### 13.1 Frame loop responsibilities

```text
poll input/events
  -> update time and simulation
  -> update transforms/animation
  -> build visible set / cull
  -> prepare render graph passes
  -> submit geometry and lighting
  -> post-process / UI / text
  -> present
```

Keep simulation time independent from frame rate. A fixed timestep can stabilize physics/simulation; rendering can interpolate between simulation states.

![Figure 10. Render-graph dependencies in a deferred frame](diagrams/render_graph.svg){width=100%}

The graph is a dependency description, not necessarily a fixed sequence of CPU function calls. A geometry pass writes the G-buffer and depth; lighting reads them and writes HDR colour; later passes load that HDR result; tone mapping writes the display image. A real render graph also records resource formats, subresource ranges, load/store operations, aliasing opportunities and synchronization/barrier requirements.

### 13.2 Architecture vocabulary

| Concept | Responsibility |
|---|---|
| ECS | Separates entities/identity from components/data and systems/behavior |
| Resource manager | Loads, caches, tracks and releases GPU/CPU resources |
| Render graph | Describes passes, dependencies and resource reads/writes |
| Render queue | Sorts draw items by pipeline/material/depth policy |
| Particle system | Updates many small instances with lifetime/velocity/emission rules |
| Text renderer | Glyph atlas, metrics, shaping/layout and draw batching |
| Dear ImGui | Immediate-mode tools/debug UI; useful for renderer controls |

Do not make an ECS solely because it is fashionable. Use it when object composition, system iteration or data-oriented processing becomes clearer than a simpler scene representation.

### 13.3 Resource lifetime

A texture used by a draw must remain alive until the GPU is done reading it. In explicit APIs, this is controlled with fences/timeline synchronization and allocation policy; in OpenGL, driver/context semantics still mean deleting/reusing resources carelessly can cause stalls or invalid access patterns. Track ownership and destruction deliberately.

### API lens — where the engine sits

| Layer | What it handles | What remains yours |
|---|---|---|
| raylib | Window/input, high-level drawing helpers and common resource wrappers | Application architecture, ownership discipline, scene update and render ordering |
| Raw OpenGL | GPU object/state and draw execution | Build engine abstractions, scene representation, resource cache and pass dependencies |
| Vulkan | Explicit device/resource/command execution | Same engine responsibilities plus explicit allocation, synchronization and lifetime management |

**Build check:** expected result is fixed-step simulation, interpolated rendering, a non-duplicating resource cache and explicit render-graph dependencies. Common failures: unbounded variable timestep, destroying in-flight resources and sorting transparent objects like opaque ones. Exercise: render one scene to screen and to an off-screen texture through the same submission path. **Why?** The engine separates game state/render intent from backend commands, so one layer can change without rewriting all others.

**Module 10 acceptance:** implement a fixed update/render loop, resource cache, debug UI, draw sorting, particle emitter and a simple render pass dependency graph.

**Five checks:** What is an entity vs component vs system? Why track resource lifetime? What does a render graph represent? Why sort draw calls? Why can variable timestep affect simulation?

**Cheat table:** update=simulation; cull=visibility; sort=state efficiency; render graph=pass/resource dependency; resource manager=ownership/cache; UI=observability/control.

**Stretch:** build a mini engine where one scene can render to the screen and to an off-screen texture without duplicating scene submission code.

## 14. Module 11 — Capstone choices and acceptance criteria

**Pipeline position:** end-to-end - integrate the stages and systems selected for the capstone.

Pick one capstone. Do not attempt all four at once.

| Capstone | Required features | Acceptance criteria |
|---|---|---|
| PBR renderer | glTF loading, metallic-roughness, IBL, HDR, tone mapping | Material grid; adjustable light/exposure; stable camera; capture of frame and RenderDoc inspection |
| Software rasterizer + BVH ray tracer | OBJ mesh, clipping, z-buffer, texture interpolation, ray/AABB/BVH | Correct depth/texture, reference images, brute-force vs BVH benchmark, deterministic output |
| Voxel / Minecraft-like renderer | chunk mesh, greedy meshing or face culling, camera, frustum/occlusion strategy | Stable chunk streaming, no face cracks, measured draw/triangle counts |
| 3D game / engine demo | scene graph/ECS, input, collision/physics, materials, particles, UI/audio | Polished playable loop, debug overlay, stable frame time and reproducible build |
| GPU compute / fluid or particle simulation | compute shader, buffers, synchronization, stable integration and visualization | Measured CPU vs GPU timings, numerical stability checks, bounded particle counts and no hidden readback stalls |

### API lens — choosing a capstone backend

| Capstone | raylib route | Raw OpenGL route | Vulkan / wgpu route |
|---|---|---|---|
| PBR viewer | Fast asset viewing and controls; custom PBR still needs shaders/resources | Full control over BRDF, IBL and render targets | Explicit resource/synchronization learning; highest setup cost |
| CPU rasterizer / BVH tracer | Display the CPU-produced image | Texture upload/display or compute/GPU port | Upload result or port traversal/compute with explicit memory flow |
| Voxel renderer / 3D game | Fast gameplay iteration | Custom batching, culling, materials and passes | Explicit scheduling/resource experiments |
| Compute simulation | CPU update + raylib visualization is simplest | Compute shader + SSBO and barriers | Compute pipeline + explicit synchronization |

**Capstone review — five questions:** Can a clean checkout build without absolute paths? Can you explain coordinate/depth convention? Are CPU/GPU ownership and resource lifetime explicit? Are benchmarks reproducible with hardware/resolution/settings? Can another person reproduce the demo from the README?

**Cheat table:** quickest iteration = raylib; expose GL state = raw OpenGL; explicit scheduling/memory = Vulkan; cross-platform Rust API = wgpu; numerical ground truth = CPU reference; evidence = tests + captures + reproducible build.

**Stretch:** implement one small scene through two backends and compare resource lifecycle, not only source-line count.

**Repository deliverables:** architecture note; build instructions; dependency/version record; controls; two or more screenshots; demo video; test output; profiling capture; known limitations; license/asset attribution; release build. Record resolution, GPU/driver, compiler, build mode and scene/sample settings next to every performance comparison.

**Quality gates:** clean build on a fresh directory; no hard-coded absolute asset paths; warnings reviewed; deterministic tests where possible; shader errors surfaced; frame capture checked; measurable performance claims accompanied by benchmark method/hardware/resolution.


**Current pilot boundary:** the included C++ project implements a small math library, screen-space rasterizer, tiled CPU sphere path tracer and a separate median-split AABB/BVH correctness demo. The BVH is not integrated into the sphere tracer. The project does not yet implement the full PBR renderer, model loader, Vulkan/wgpu backend or GPU particle/fluid simulation. The table is a capstone specification, not a claim that those completed projects are included.

**Five checks:** What is the chosen capstone's minimum demonstrable result? Which coordinate/depth convention does it use? Which resources can outlive a frame? What benchmark variables must be recorded? Can another person reproduce the build and capture?

**Cheat table:** correctness = tests; visual proof = captures; repeatability = pinned dependencies and settings; performance = measured workload + hardware; delivery = README + licence + limitations.

**Stretch:** publish a tagged release with a clean-build log, demo video, profiling capture and one-page architecture decision record.

## 15. Debugging checklist

| Symptom | Likely causes | First tests |
|---|---|---|
| Black screen | No current context, invalid shader, empty VAO, wrong draw count, viewport 0×0 | Print GL version; clear to bright color; inspect compile/link logs; draw a known triangle |
| Object disappears at an angle | Back-face culling/winding mismatch, clip plane, wrong transform | Disable culling temporarily; draw wireframe; visualize positions |
| Inside-out lighting | Flipped winding or wrong normal transform | Show normals as RGB; recompute cross product order; check determinant/negative scale |
| Flicker / z-fight | Near/far precision, overlapping coplanar surfaces, wrong depth func | Inspect depth; move near plane; avoid duplicate surfaces; verify depth clear/write |
| Everything too dark | Gamma/sRGB mismatch, normal direction, missing light, wrong color space | Set constant white shader; visualize N; disable tone map; inspect linear output |
| NaN pixels | Normalize zero, bad matrix inverse, divide by zero, invalid sqrt | Add finite checks at CPU boundaries; output magenta where `isnan/isinf`; guard denominators |
| Texture upside down | UV/image origin convention mismatch | Inspect UV gradient; flip exactly once at asset boundary if needed |
| Model huge/tiny | Units, import scale, node transforms, camera clipping | Inspect bounding box; check metres/unit scale; print node transforms |
| Shadows detached | Excessive depth bias | Reduce bias; visualize light depth; adjust slope-scale bias |
| GPU frame stalls | Sync/readback, resource upload in frame, too many state changes | Profile GPU/CPU separately; inspect waits; stage uploads |

### Debug views every renderer should have

- Wireframe and back-face culling toggle.
- Normals as RGB.
- UVs as RGB/gradient.
- Depth grayscale.
- Albedo-only and roughness/metallic-only.
- Bounding boxes and frustum planes.
- Light-space shadow depth.
- Overdraw or draw-call/triangle counters.
- Frame capture with event and resource inspection.

## 16. Core API / math cheat sheet

| Call / symbol | Meaning |
|---|---|
| `glCreateShader` / `glShaderSource` / `glCompileShader` | Create, set source and compile one shader stage |
| `glCreateProgram` / `glAttachShader` / `glLinkProgram` | Create and link shader stages into a program |
| `glGenVertexArrays` / `glBindVertexArray` | Create/bind vertex-input state |
| `glGenBuffers` / `glBindBuffer` / `glBufferData` | Create/bind/upload buffer storage |
| `glVertexAttribPointer` | Define attribute format/stride/offset for floating-point input conversion |
| `glEnableVertexAttribArray` | Enable a vertex attribute array |
| `glDrawArrays` / `glDrawElements` | Submit sequential or indexed primitives |
| `glUniform*` | Update uniform values on the current program (or use direct-state-access variants) |
| `glEnable(GL_DEPTH_TEST)` | Enable depth testing; it does not allocate the attachment |
| `glFramebufferTexture*` | Attach texture images to an FBO |
| `glViewport` | Set NDC-to-window viewport transform |
| `glm::lookAt` | Construct view transform from eye/target/up |
| `glm::perspective` | Construct perspective projection; pass radians |
| `normalize`, `dot`, `cross` | Core vector operations |

## 17. Execution log and supplied examples

The dependency-free C++ examples in `examples/` were compiled and run in this build environment. Their actual output follows:

### Math tests

```text
dot(x,y) = 0
cross(x,y) = (0, 0, 1)
normalize(0,3,4) length = 1
M * (1,1,1,1) = (4, 5, 6, 1)
T*R*S * (1,1,0,1) = (1, 2, 0, 1)
OpenGL perspective near/far NDC z = -1, 1
All math checks: PASS
```

### Independent worked-example calculations

`examples/verify_math_worked_examples.py` independently recomputes the numerical examples used in the explanations; it uses only the Python standard library and asserts the derived answers:

```text
vector dot=3; cross=(8.0, -4.0, -6.0); angle=74.43519 degrees
T*R*S point=(1.0, 2.0, 0.0, 1.0)
barycentric weights=(0.5, 0.25, 0.25)
perspective-correct UV=(0.181818, 0.090909)
ray-sphere roots=(4.0, 6.0)
Lambert N.L=0.707107
compute dispatch=4 groups, 1024 invocations, 24 guarded
All worked-example calculations: PASS
```

### Software rasterizer

```text
Rasterized triangle: 640x420, bounding box [105,65]-[555,365]
Bresenham triangle outline: enabled
Perspective-correct UV interpolation: enabled
Wrote rasterizer.ppm
```

### CPU path tracer

```text
Path-traced spheres: 320x180 @ 32 samples/pixel
Materials: diffuse, metal, dielectric glass
Tile scheduler: 3 worker threads, 8 rows/tile (runtime-dependent)
Deterministic per-pixel RNG seed: 0xC0FFEE
Wrote raytracer.ppm
```

Two consecutive runs in the same build environment produced identical PPM hashes. This checks repeatability for that build/settings, not bitwise portability across compilers or architectures.

### BVH correctness demonstration

`examples/bvh_demo.cpp` builds a median-split AABB hierarchy and checks every nearest-hit result against brute force for the same deterministic ray set:

```text {.keep-together}
BVH median-split correctness: PASS (96 AABBs, 400 rays, 152 hits)
Brute-force object-box tests: 38400
BVH node tests: 8464; leaf object-box tests: 939
Total BVH box tests: 9403 vs 38400 brute-force tests
Note: deterministic synthetic AABB benchmark, not a universal speedup claim.
```

This verifies hierarchy traversal on a synthetic AABB scene. The four-sphere path tracer still uses its simple linear object loop; the BVH demo is not integrated into that tracer.

The included output conversion uses `sqrt(linear)` as a compact gamma-2 approximation. It is not the exact piecewise sRGB transfer function; a colour-managed renderer should encode to sRGB correctly and only once.

### Output-image verification

```text
rasterizer.png: RGB 640x420; 4 colours; content check PASS
raytracer.png: RGB 320x180; 3151 colours; content check PASS
Image output checks: PASS
```

**Not executed here:** the GLFW/OpenGL interactive starter, GLM sample, OpenGL API snippets and GLSL shader/compute examples. The environment used to build this document has no GLFW/OpenGL development headers, GLAD loader or GLSL compiler. The startup code is provided as an integration example and must be built on your Arch workstation after generating GLAD and installing the GPU development packages.

## 18. Changelog and known limitations

| Version | Changes |
|---|---|
| 1.0 · 21 Dec 2026 | Initial guide, CPU demos and six diagrams. |
| 2.0 · 21 Dec 2026 | Educational-PDF skill rebuild; traceable 54-item coverage matrix, expanded derivations and API comparisons, revised diagrams and skill QA. |
| 2.1 · 21 Dec 2026 | Added executed tiled multithreaded path tracing and AABB/BVH correctness demo; improved print diagrams, contents and page evidence. |

- The CPU rasterizer begins with a screen-space triangle; a full implementation still needs clipping, top-left fill rules, indexed mesh loading, robust interpolation, texture filtering and optimized tiling.
- The path tracer uses spheres and a simple material model with an atomic tiled scheduler and per-pixel deterministic RNG. The separate BVH demo verifies median-split AABB traversal against brute force; the BVH is not yet integrated into the path tracer. Area-light sampling, motion blur and textures are also future work.
- **Graphics backend limits:** the OpenGL starter assumes GLAD 2 and OpenGL 4.6 Core, but was not compiled here because GLFW/GL development headers and GLAD were absent. Vulkan/wgpu are roadmap topics only; no backend project is included. Check API/driver capability on the target workstation—the PDF build does not claim access to the user's GPU.

## References — primary and learning sources

- [R1] Khronos Group, *OpenGL 4.6 Core Profile Specification*, especially vertex post-processing, rasterization and fragment operations. <https://registry.khronos.org/OpenGL/specs/gl/glspec46.core.pdf>
- [R2] Khronos OpenGL Wiki, *Rendering Pipeline Overview*. <https://wikis.khronos.org/opengl/Rendering_Pipeline_Overview>
- [R3] Khronos OpenGL Wiki, *Vertex Specification*. <https://wikis.khronos.org/opengl/Vertex_Format>
- [R4] Khronos Group, *OpenGL Shading Language 4.60 Specification*. <https://github.com/KhronosGroup/OpenGL-Registry/blob/main/specs/gl/GLSLangSpec.4.60.pdf>
- [R5] GLFW 3.4 Documentation, *Introduction to the API*. <https://www.glfw.org/docs/3.4/intro_guide.html>
- [R6] GLFW 3.4 Documentation, *Getting Started*. <https://www.glfw.org/docs/3.4/quick.html>
- [R7] G-Truc Creation, *OpenGL Mathematics (GLM) Manual*. <https://github.com/g-truc/glm/blob/master/manual.md>
- [R8] Khronos Group, *glTF 2.0 Specification*, coordinate system, scenes, textures and metallic-roughness material model. <https://registry.khronos.org/glTF/specs/2.0/glTF-2.0.html>
- [R9] Khronos Group, *Vulkan 1.4 Specification*, version 1.4.372 (18 December 2026), including queues, command buffers and synchronization. <https://registry.khronos.org/Vulkan/specs/latest/html/vkspec.html>
- [R10] Peter Shirley et al., *Ray Tracing in One Weekend Series*. <https://raytracing.github.io/>
- [R11] Peter Shirley et al., *Ray Tracing: The Next Week*, BVH and additional ray-tracing topics. <https://raytracing.github.io/books/RayTracingTheNextWeek.html>
- [R12] Khronos Vulkan Guide, *Depth*. <https://github.com/KhronosGroup/Vulkan-Guide/blob/main/chapters/depth.adoc>
- [R13] raylib, *5.5 Cheatsheet*. <https://www.raylib.com/cheatsheet/raylib_cheatsheet_v5.5.pdf>
- [R14] Arch Linux, `glfw` package record. <https://security.archlinux.org/package/glfw>
- [R15] Arch Linux, `glm` package record. <https://archlinux.org/packages/extra/x86_64/glm/>
- [R16] Arch Linux, `assimp` package record. <https://archlinux.org/packages/extra/x86_64/assimp/>
- [R17] Arch Linux, `renderdoc` package record. <https://archlinux.org/packages/extra/x86_64/renderdoc/>
- [R18] Arch Linux, `vulkan-tools` package record. <https://archlinux.org/packages/extra/x86_64/vulkan-tools/>
- [R19] Rust GPU project, *wgpu 31.0.1 API documentation*, including `Instance`, `Adapter`, `Device`, `Queue`, `RenderPipeline` and `CommandEncoder`. <https://docs.rs/wgpu/31.0.1/wgpu/>
- [R20] Matt Pharr, Wenzel Jakob and Greg Humphreys, *Physically Based Rendering: From Theory to Implementation*, 4th ed., MIT Press, 2023. <https://pbr-book.org/4ed/>
- [R21] Khronos Group, *Vulkan Guide: Synchronization*. <https://docs.vulkan.org/guide/latest/synchronization.html>

---

