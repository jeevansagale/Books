# QA report — Neural Networks & Machine Learning handbook

**Final artefact:** `NNML_Study_Guide.pdf`  
**Build date:** 21 December 2026  
**PDF:** 56 A4 pages; 21,015 extracted words; 782,928 bytes at final build; 82 outline/bookmark entries; 21 external links.  
**Authoring source:** `NNML_Study_Guide.md`  
**Pipeline:** Markdown → Pandoc → XeLaTeX, using `templates/header.tex` and local embedded fonts.

## Scope and coverage

- Scope source: `original_prompt.md`, the supplied Neural Networks & ML roadmap Modules 0–9.
- Learner baseline: linear regression is treated as completed; the guide begins with the classification and evaluation foundations needed next.
- This is a practical field handbook, not a replacement for the separate university Neural Network & Fuzzy Logic syllabus.
- Coverage matrix: 66 requirements; 59 covered; 7 partial; 0 silently excluded.
- Page numbers in `coverage_matrix.json` were updated against the final PDF's 82-entry outline. `coverage_validation.md` records the validator result.

### Explicit partial items

| Requirement | Reason it remains partial |
|---|---|
| M0.3 — GPU backends | Build host has CPU-only PyTorch; CUDA and ROCm execution were unavailable. Device selection and verification steps are documented. |
| M3.8 — NumPy MLP on MNIST | The full NumPy MLP ran on scikit-learn's local 8×8 digits dataset. The optional MNIST/OpenML download path was not run. |
| M5.5 — PyTorch GPU execution | CPU training, evaluation and checkpoint reload were tested; GPU execution was not available. |
| M6.4 — Transfer learning | Architecture and fine-tuning method are taught, but pretrained weights were not downloaded or trained in this environment. |
| M6.5 — CIFAR-10 project | A complete CIFAR-10 training script is supplied; dataset download and training were not run. |
| M8.4 — LoRA fine-tuning | A runnable template is supplied; Transformers, PEFT and a model checkpoint were not available. |
| M8.6 — MLOps / ONNX | FastAPI demo and tests ran. TensorBoard/W&B service integration and ONNX export/runtime validation were not run because optional dependencies/services were unavailable. |

## Code execution record

The following companion programs were run on the recorded CPU-only environment. Their actual console outputs are stored in `build/run-logs/`.

| Script | Result | Scope of the run |
|---|---|---|
| `00_environment_check.py` | PASS | Runtime/library and device detection; CUDA unavailable |
| `00_math_drills.py` | PASS | Matrix shape, dot product, mean/variance and finite-difference gradient check |
| `01_classical_ml.py` | PASS | Logistic regression, kNN, RBF SVM, random forest, histogram gradient boosting, XGBoost and NumPy logistic baseline; validation selection followed by untouched holdout evaluation |
| `02_numpy_mlp.py` | PASS | NumPy backpropagation on sklearn 8×8 digits; worst relative gradient-check error `4.019e-10` |
| `03_pytorch_training.py` | PASS | CPU training, validation selection, checkpoint save/reload and identical-logit check |
| `04_cnn_digits.py` | PASS | CPU CNN on sklearn digits with shape trace and test accuracy |
| `05_tiny_transformer.py` | PASS | Small decoder-only character model; training/validation loss and output-shape assertions |
| `06_vae_toy.py` | PASS | 2-D Gaussian-mixture VAE with finite generated samples and loss checks |
| `07_qlearning_grid.py` | PASS | Tabular Q-learning grid environment; greedy policy reaches goal |
| `08_fastapi_demo.py` | PASS | Local health, prediction and invalid-input response tests |
| `12_titanic_pipeline.py` | PASS, synthetic fixture only | scikit-learn preprocessing/models and NumPy logistic baseline against the included synthetic Titanic-schema fixture; **not** official Kaggle Titanic data |

All `examples/*.py` files passed `py_compile`. The optional LoRA, ONNX and CIFAR-10 scripts are templates, not executed runs. A passing syntax check is not treated as proof of model training or runtime correctness.

## Build and visual QA

- `build/build_assets.py`: generated 10 Matplotlib vector figures and 9 Graphviz vector diagrams; every referenced figure exists before PDF build.
- `build/build_pdf.sh`: completed; final export is A4 and searchable/selectable.
- `pdfinfo`: 56 pages, A4 geometry, non-zero file size.
- `pdffonts`: fonts are embedded in the PDF.
- `PyMuPDF`: 82 bookmarks and 21 external links detected.
- `audit_pdf.py`: rendered all 56 pages at 150 DPI and created `build/qa-final/contact-sheet.png`.
- The contact sheet was inspected for document rhythm and orphaned pages. Individual pages flagged by the audit were opened at readable scale. The sparse Module 6 cheat-sheet-only page was fixed by allowing Module 7 to flow after it; the final PDF is 56 pages.
- The audit tool still reports 56 warnings: 52 `text_block_overlap`, 2 `dense_page`, and 2 `tiny_text`. The reported overlap cases were visually checked on their page images; they arise from extraction bounding boxes around equations, figure text, and table cells and did not appear as visible text collisions. The two dense pages are the contents pages and remain legible. The two tiny-text warnings are diagram-heavy pages; labels were inspected in the rendered pages and remain readable at page scale.
- Automated warnings are retained in `build/qa-final/qa_report.md` rather than suppressed. They are not represented as “zero warnings”.
- Text extraction checks found no stray `undefined`, `TODO`, Markdown-bold residue, or broken `extsoftmax` token. `NaN` appears intentionally in the debugging/failure-mode teaching sections (for example, “loss becomes NaN”), not as an unresolved build artefact.

## Environment

See `environment-lock.txt`. The relevant tested stack includes Python 3.13.5, NumPy 2.3.5, pandas 2.2.3, scikit-learn 1.8.0, XGBoost 3.1.3, PyTorch 2.10.0+cpu and torchvision 0.25.0+cpu. The build host had no CUDA or ROCm runtime. These are observed build-container versions, not a recommendation to install the CPU-only PyTorch build on an NVIDIA workstation.

## Reproduction

Read `README.md`. Run the examples first, then `python build/build_assets.py`, then `./build/build_pdf.sh`. `build/run_verified_examples.sh` runs the verified CPU subset and saves fresh logs. Optional dataset/model downloads are intentionally separate and require user-provided data or suitable network/model access.
