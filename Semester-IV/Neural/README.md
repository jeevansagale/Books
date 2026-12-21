# Neural Networks & Machine Learning — practical handbook

**PDF:** `NNML_Study_Guide.pdf` (56 A4 pages)  
**Editable source:** `NNML_Study_Guide.md`  
**Scope:** the supplied practical roadmap, Modules 0–9. Linear regression is treated as completed prior knowledge. This is not the separate university Neural Network & Fuzzy Logic syllabus.

## Contents

- `NNML_Study_Guide.pdf` — final handbook, searchable text, bookmarks and external reference links.
- `NNML_Study_Guide.md` — editable authoring source.
- `coverage_matrix.json` — 66 topic-level requirements, page references, evidence and coverage status.
- `coverage_validation.md` — structural coverage validator output.
- `QA_REPORT.md` — build, execution and visual-QA record.
- `original_prompt.md` — supplied scope prompt retained for traceability.
- `examples/` — standalone implementations and templates.
- `figures/` — generated Matplotlib vector PDFs.
- `diagrams/` — Graphviz vector PDFs plus editable `.dot` sources.
- `outputs/` — selected model checkpoints, training histories and generated result charts.
- `build/run-logs/` — captured outputs from scripts that were actually run.
- `build/build_assets.py` and `build/build_pdf.sh` — reproducible asset and PDF build steps.
- `templates/header.tex` — LaTeX visual system.

## Environment tested

The verification environment was Python 3.13.5, NumPy 2.3.5, pandas 2.2.3, Matplotlib 3.10.8, scikit-learn 1.8.0, SciPy 1.17.0, XGBoost 3.1.3, PyTorch 2.10.0+cpu, torchvision 0.25.0+cpu, FastAPI 0.128.2 and Uvicorn 0.48.0. See `environment-lock.txt` for the full record.

The build container had **no CUDA or ROCm runtime**. The examples auto-select CUDA when `torch.cuda.is_available()` returns true; GPU execution is not claimed as tested here. PyTorch HIP/ROCm builds reuse the `torch.cuda` API namespace, as explained in the handbook. Install the PyTorch build matching your local GPU/driver from the official selector rather than copying the CPU-only test version.

## Arch Linux setup

Use an isolated environment; do not install project packages into Arch's system Python.

```bash
# From this directory
uv venv --python 3.13 .venv
source .venv/bin/activate
uv pip install -r requirements-core.txt
```

Install PyTorch and torchvision separately using the official PyTorch installation selector for the target OS and compute backend: <https://pytorch.org/get-started/locally/>

Then verify the runtime:

```bash
python examples/00_environment_check.py
```

For Jupyter, install `jupyterlab` and `ipykernel` into this environment, then register/select the `.venv` kernel. Optional tools such as TensorBoard, Transformers, PEFT, ONNX and ONNX Runtime are deliberately not part of the core lock; install them only for the matching modules.

## Run the examples

Run individual examples from the project root, or run the verified CPU subset and capture fresh logs with the helper script:

```bash
./build/run_verified_examples.sh
```

The helper script is a convenience wrapper around the examples tested individually during this build. For manual execution, run individual examples:

```bash
python examples/00_math_drills.py
python examples/01_classical_ml.py
python examples/02_numpy_mlp.py
python examples/03_pytorch_training.py
python examples/04_cnn_digits.py
python examples/05_tiny_transformer.py
python examples/06_vae_toy.py
python examples/07_qlearning_grid.py
python examples/08_fastapi_demo.py
```

Run the Titanic pipeline with the included **synthetic schema fixture**:

```bash
python examples/12_titanic_pipeline.py \
  --train examples/fixtures/titanic_schema_fixture.csv \
  --out outputs/titanic_schema_fixture
```

This fixture is only for exercising preprocessing and the from-scratch baseline. It is **not** the official Kaggle Titanic data and its scores must not be compared with a Kaggle leaderboard. For the actual competition, obtain the official files from Kaggle and pass `--train train.csv --kaggle-test test.csv` after reading the competition rules.

### Examples that need extra assets or dependencies

| Script / module | Requirement | Status in this build |
|---|---|---|
| `02_numpy_mlp.py --dataset mnist` | Network access to fetch MNIST via OpenML; otherwise it uses sklearn's local 8×8 digits dataset | MNIST download not run |
| `11_cifar10_image_classifier.py --download` | CIFAR-10 download/cache and a suitable training runtime | Not run |
| `11_cifar10_image_classifier.py` without `--download` | Existing CIFAR-10 cache | Not run |
| Transfer learning | Compatible pretrained weights and model-specific preprocessing | Template/theory only; not trained |
| `09_lora_finetuning_template.py` | `transformers`, `peft`, `accelerate`, model checkpoint, tokenizer and license/network access | Not run |
| `10_onnx_export_template.py` | `onnx`, `onnxscript`, `onnxruntime` | Not run; packages absent |
| TensorBoard / W&B | Optional tracker package; W&B also requires account/network configuration | Code patterns documented; service integration not run |
| CUDA / ROCm | Matching PyTorch build and local driver/runtime | Not run in CPU-only build host |

The companion templates are included so those topics have a concrete starting point, but they are intentionally marked partial in the coverage matrix.

## Rebuild the handbook

Build dependencies: Python packages in `requirements-core.txt`, Graphviz (`dot`), Pandoc, XeLaTeX and the local fonts listed in `design-decisions.md`. Install the system tools through Arch's package manager; the exact TeX package grouping can differ between minimal/full TeX Live installations.

From the project root:

```bash
# Run the source-backed scripts first if regenerating plots/checkpoints.
python examples/01_classical_ml.py
python examples/02_numpy_mlp.py
python examples/03_pytorch_training.py
python examples/04_cnn_digits.py
python examples/05_tiny_transformer.py
OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 python examples/06_vae_toy.py
python examples/12_titanic_pipeline.py \
  --train examples/fixtures/titanic_schema_fixture.csv \
  --out outputs/titanic_schema_fixture

python build/build_assets.py
./build/build_pdf.sh
```

`build/build_assets.py` reuses selected generated model histories and result plots. It therefore follows the example runs. It writes diagrams as vector PDFs and editable Graphviz `.dot` sources. `build/build_pdf.sh` checks every Markdown image reference before invoking Pandoc/XeLaTeX.

## Test boundary

A successful run in this handbook is an observed run in the recorded CPU-only container. A template that compiles with `py_compile` is not thereby a tested training pipeline. Do not treat the sample scores as universal benchmarks; results depend on data, split, seed, device and library versions.
