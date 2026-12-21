---
title: "Neural Networks & Machine Learning"
subtitle: "A practical field guide from classical ML to tiny Transformers"
author: "Computing Field Notes"
date: "21 December 2026"
---

# How to use this guide

This is a **practical study handbook**, not a short overview. It follows the supplied ten-module roadmap and assumes that linear regression and the basic data pipeline have already been studied. It starts at classification, then moves from classical ML to a NumPy MLP, PyTorch, CNNs, sequence models, Transformers and modern workflows.

The learning loop is deliberately repeated:

1. **Intuition** - what problem the idea solves.
2. **Mechanism and maths** - only the equations needed to reason about it.
3. **Shapes and data flow** - what enters, what changes shape, what comes out.
4. **Implementation** - a small runnable example or a link to a complete companion script.
5. **Failure analysis** - what breaks, how it looks, and how to debug it.
6. **Practice** - a mini-project, acceptance checks and five questions.

The complete scripts are in `examples/`. The PDF contains focused excerpts and real output from scripts that were executed in the build environment. Where a dataset download or optional library was unavailable, the guide says so.

## Scope and boundaries

| Included | Explicit boundary |
|---|---|
| Modules 0-9 from the supplied NN/ML roadmap | Regression is treated as completed; only the connection to classification is reviewed. |
| NumPy MLP and backpropagation | The model's forward/backward/training operations use NumPy. The optional MNIST loader uses scikit-learn to retrieve data. |
| PyTorch, CNNs, RNN/LSTM/GRU, attention and Transformer | Focus is on understanding tensor flow and implementing small models, not reproducing large-scale foundation-model training. |
| Generative models, LLMs, LoRA, RL and MLOps | These are overview-to-practical-entry topics, not production certifications or exhaustive research surveys. |
| Arch Linux, CPU and NVIDIA/AMD compute options | Exact GPU install command is selected from the official PyTorch installer for the machine at install time. The build container itself was CPU-only. |

This guide does **not** claim to be the university Neural Networks & Fuzzy Logic syllabus. It is the separate practical NN/ML learning roadmap provided in the uploaded prompt.

## Learner baseline and prerequisites

Assumed knowledge: Python basics; arrays and functions; loading, cleaning, splitting and evaluating a dataset; linear regression completed. C/C++ experience helps with loops, memory, performance and understanding why vectorized tensor operations matter. Classification, neural-network mathematics and deep-learning training are treated as new.

Before Module 3, be comfortable with vector/matrix multiplication, partial derivatives and the chain rule. Before Module 5, understand the NumPy MLP forward and backward pass. Before Module 7, understand tensor dimensions and basic matrix multiplication.

## Roadmap and suggested study time

The hours are planning estimates, not official durations. They include reading, coding, debugging and the module mini-project.

| Module | Focus | Estimated hours | Deliverable |
|---:|---|---:|---|
| 0 | Arch environment and reproducibility | 2-3 | Verified environment report |
| 1 | Math used by ML | 7-9 | NumPy math-drill notebook |
| 2 | Classical ML completion | 12-16 | Leakage-safe model comparison |
| 3 | NumPy neural network from scratch | 16-22 | Two-layer MLP + gradient check |
| 4 | Training craft | 8-10 | Controlled regularization/optimizer ablation |
| 5 | PyTorch workflow | 10-14 | Rebuild the MLP using `nn.Module` |
| 6 | CNNs | 10-14 | Image classifier with error analysis |
| 7 | Sequences and Transformers | 14-20 | Character-level decoder-only model |
| 8 | Modern ML overview | 8-12 | VAE, LoRA, RL and serving prototypes |
| 9 | Capstone | 18-30 | Public repository, reproducible run and demo |

**Suggested total:** approximately 105-150 hours. Increase the estimate if you choose an image or language-model capstone rather than a tabular project.

## Ten-question diagnostic

Answer without looking at the key. This is a placement check, not an exam grade.

1. A feature matrix has 500 rows and 12 columns. What does each dimension represent?
2. What is the shape of `X @ W` when `X` is `(B, D)` and `W` is `(D, H)`?
3. What does the gradient of a scalar loss with respect to a parameter tell you?
4. Why must a scaler be fitted on training data only?
5. A classifier has 99% accuracy on a dataset with 99% negative examples. Why may this be useless?
6. What is the difference between a logit and a probability?
7. In a two-layer MLP, why is the derivative of the loss propagated through the second layer before the first?
8. Why does `CrossEntropyLoss` in PyTorch receive logits rather than probabilities?
9. What does a causal attention mask prevent a language model from doing?
10. Name one reason a model can have low training loss but poor validation performance.

### Diagnostic answer key

1. 500 examples/samples and 12 features per example.
2. `(B, H)`; the inner `D` dimensions contract.
3. Local sensitivity: how the loss changes for a small parameter change; its negative points toward local decrease for gradient descent.
4. Otherwise test/validation statistics leak into the transformation and make evaluation optimistic.
5. Predicting the majority class already gets 99%; recall for the rare class may be zero. Inspect confusion matrix, precision/recall and the task's error costs.
6. A logit is an unnormalized model score. A probability is a normalized value, usually after sigmoid or softmax.
7. The chain rule follows the computational graph in reverse order, from the loss back to earlier operations.
8. The loss applies a numerically stable log-softmax internally; supplying already-softmaxed probabilities is incorrect for this interface.
9. It blocks access to future token positions during autoregressive training/inference.
10. Overfitting, train/validation distribution mismatch, leakage, wrong labels, or an evaluation bug.

**Placement:** if Q1-Q4 are difficult, give Module 1 more time. If Q1-Q6 are comfortable but Q7-Q9 are not, focus on Modules 3 and 7. Regression is not repeated as a full module.

# MODULE 0 - Arch Linux environment and reproducibility

A useful ML environment is not just a list of packages. It is an isolated Python interpreter, a known package set, a verified compute backend, a dataset path and a repeatable experiment command.

## 0.1 Create an isolated project environment

On Arch, use a project directory and a virtual environment. Do not install project dependencies into the system Python managed by `pacman`. **The commands below are setup instructions for the reader; they were not executed during this build.** The actual build-container runtime was probed with `examples/00_environment_check.py`; its output is recorded below.

```bash
mkdir -p ~/Projects/nnml-field-guide
cd ~/Projects/nnml-field-guide

# Standard-library venv; works with the active Python interpreter.
python -m venv .venv
source .venv/bin/activate
python --version
python -m pip install --upgrade pip
```

An alternative is `uv`, which can create the virtual environment and install packages quickly:

```bash
uv venv --python 3.13 .venv
source .venv/bin/activate
uv pip install numpy pandas matplotlib scikit-learn scipy xgboost jupyterlab
```

Install PyTorch separately using the official [Start Locally selector, R2]. Select Linux, pip, Python, and the compute platform that matches the machine. The CPU command is the fallback; an NVIDIA or ROCm command must come from the selector, not from copying a command from another machine.

```bash
# After selecting the correct PyTorch build from the official installer:
python -m pip install torch torchvision
```

For notebooks:

```bash
python -m pip install jupyterlab ipykernel
python -m ipykernel install --user --name nnml --display-name "Python (nnml)"
jupyter lab
```

### Why the virtual environment matters

A Python virtual environment has its own package installation directory while using a base Python interpreter. This isolates project dependencies from system packages and other projects. It does not make system libraries or GPU drivers independent; those remain machine-level dependencies [R1].

## 0.2 Verify Python, libraries and compute backend

The full script is `examples/00_environment_check.py`. It was executed in the build environment:

```text
python=3.13.5 executable=/opt/pyvenv/bin/python
numpy=2.3.5 pandas=2.2.3 scikit-learn=1.8.0
torch=2.10.0+cpu cuda_available=False
device=cpu (valid for small examples; CUDA path not tested here)
environment_check=PASS
```

This is the host's actual runtime result, not a statement about your separate Arch/NVIDIA machine. Run the same script there after selecting the matching PyTorch build.

**Interpretation:** `torch.cuda.is_available()` asks whether the installed PyTorch build can currently use CUDA. It is not a general test that an NVIDIA card exists. A CPU-only PyTorch wheel returns `False` even on a machine with an NVIDIA GPU. Record `torch.__version__`, `torch.version.cuda`, driver output and device name together.

For an NVIDIA system, `nvidia-smi` reports the driver and GPU state. The CUDA compatibility value shown by `nvidia-smi` is not necessarily the CUDA toolkit installed in `/usr/local/cuda`, and it is not the same thing as the CUDA runtime bundled/selected for a PyTorch wheel. Use the official installer and verify from Python after installation [R2].

## 0.3 CPU, CUDA and ROCm are compute backends

| Backend | Typical hardware | Key idea |
|---|---|---|
| CPU | x86-64 / ARM CPUs | Broad compatibility; adequate for small models and debugging |
| CUDA | NVIDIA GPUs | GPU kernels and libraries exposed through CUDA-enabled frameworks |
| ROCm | Supported AMD GPUs | AMD's GPU compute software stack; support is device/OS/version-specific |

Do not install CUDA toolkit packages just because a prebuilt PyTorch wheel uses CUDA. The wheel may bundle the user-space CUDA libraries it needs; the host still needs a compatible NVIDIA driver. Building custom CUDA extensions has additional toolkit/compiler requirements.

**Important PyTorch API detail:** a ROCm/HIP build intentionally reuses the `torch.cuda` namespace and `torch.device("cuda")`; do not write `torch.device("rocm")`. Use `torch.version.hip` to identify a HIP build and `torch.version.cuda` to identify a CUDA build. In either GPU build, `torch.cuda.is_available()` reports whether the installed PyTorch process can access its GPU backend [R21].

**Arch-specific safe procedure:** check the active kernel, installed driver stack and relevant vendor utility (`nvidia-smi` for NVIDIA; `rocminfo`/`rocm-smi` where provided for AMD); create the Python venv; use the official PyTorch selector; install the matching wheel; then run `torch.cuda.is_available()`, print both version fields and execute a real tensor operation. Avoid blindly installing multiple driver packages or mixing system GPU libraries with wheel-provided libraries.

## 0.4 Reproducibility checklist

- Record Python and package versions (`python -m pip freeze > requirements-lock.txt`).
- Set seeds for Python, NumPy and PyTorch.
- Record the split seed, stratification/group/time policy and data version.
- Store model configuration, optimizer, learning rate, batch size and epochs.
- Store code commit hash and the exact command used for the run.
- Record device, driver/backend, precision and batch size.
- Save the best validation checkpoint separately from the final test result.
- Do not assume every GPU kernel is bitwise deterministic across hardware/software versions.

```python
import random
import numpy as np
import torch

SEED = 42
random.seed(SEED)
np.random.seed(SEED)
torch.manual_seed(SEED)
if torch.cuda.is_available():
    torch.cuda.manual_seed_all(SEED)
```

A seed controls pseudo-random streams; it does not guarantee complete determinism for all kernels, multi-worker data loading or different hardware/software environments.

### Module 0 checkpoint - five questions

1. Why use a venv instead of system Python?
2. What does `torch.cuda.is_available()` actually verify?
3. Why must the CUDA install command match the selected build?
4. What is the difference between a random seed and a fully deterministic run?
5. Which items belong in an experiment log?

**Answers:** isolated package set; usable CUDA backend in that installed PyTorch process; binary/runtime compatibility; a seed is one control, determinism depends on more factors; versions, data/split, config, seed, device, code revision, metrics and artefacts.

| Module 0 cheat sheet | Use |
|---|---|
| `python -m venv .venv` | Create isolated environment |
| `source .venv/bin/activate` | Activate it in a shell |
| `python -m pip freeze` | Record dependency versions |
| `nvidia-smi` | Inspect NVIDIA driver/GPU status |
| `torch.cuda.is_available()` | Verify CUDA availability inside PyTorch |
| `torch.device("cuda" if ... else "cpu")` | Select device with a CPU fallback |

# MODULE 1 - Mathematics used by ML

The goal is not to turn this into a full mathematics course. The goal is to make tensor operations, gradients, loss functions and uncertainty understandable enough that model code is not treated as magic.

## 1.1 Vectors, matrices and tensors

A **scalar** is one number. A **vector** is an ordered collection of numbers. A **matrix** is a two-dimensional array. A **tensor** is the general n-dimensional array abstraction used by libraries such as NumPy and PyTorch.

In supervised learning, a common convention is:

- `N`: number of examples in a dataset.
- `B`: number of examples in one mini-batch.
- `D`: number of input features.
- `H`: hidden-layer width.
- `C`: number of classes.

Then the dataset feature matrix is usually `(N, D)`, a mini-batch is `(B, D)`, and the target labels for multiclass classification are `(B,)`. The model's output logits are `(B, C)`.

The shape is not decoration. It determines which operations are mathematically valid.

## 1.2 Dot products and matrix multiplication

For vectors \(a,b\in\mathbb{R}^D\), the dot product is

\[
a^\top b=\sum_{j=1}^{D}a_jb_j.
\]

Geometrically, it measures the component of one vector aligned with another, scaled by their lengths. If vectors point in similar directions the dot product is positive; if they are perpendicular it is zero; if they point in opposite directions it is negative.

![Dot-product geometry. The projection makes the alignment interpretation visible.](figures/dot_product_geometry.pdf){ width=82% }

For a batch of examples \(X\in\mathbb{R}^{B\times D}\) and a weight matrix \(W\in\mathbb{R}^{D\times H}\),

\[
Z=XW\quad\Rightarrow\quad Z\in\mathbb{R}^{B\times H}.
\]

The `D` dimension is contracted. Each output column corresponds to one output unit; each row corresponds to one example.

### Shape-tracking examples

| Expression | Input shapes | Output shape |
|---|---|---|
| `X @ W` | `(B,D) @ (D,H)` | `(B,H)` |
| `X + b` | `(B,H) + (1,H)` | `(B,H)` via broadcasting |
| `A @ W2` | `(B,H) @ (H,C)` | `(B,C)` |
| `sum(axis=0)` | `(B,H)` | `(H,)` |
| `sum(axis=1)` | `(B,H)` | `(B,)` |

NumPy broadcasting aligns dimensions from the right. Two dimensions are compatible when they are equal or one of them is 1. Broadcasting can avoid Python loops, but it can also accidentally create a large intermediate array; inspect shapes and memory [R3].

## 1.3 Gradients and partial derivatives

For a scalar function \(f(w_1,w_2,\ldots,w_n)\), the gradient is the vector of partial derivatives:

\[
\nabla f(w)=\begin{bmatrix}\frac{\partial f}{\partial w_1}&\cdots&\frac{\partial f}{\partial w_n}\end{bmatrix}^{\top}.
\]

Each component measures how the function changes when one parameter changes while the others are held fixed. The gradient points in the direction of steepest local increase under the Euclidean metric. Therefore gradient descent moves in the negative-gradient direction:

\[
w_{t+1}=w_t-\eta\nabla J(w_t),
\]

where \(\eta>0\) is the learning rate.

A large learning rate can overshoot a minimum; a small learning rate can make progress very slow. If the loss is non-convex, the gradient is only local information and does not guarantee a global minimum.

![Gradient descent on an anisotropic quadratic surface. Each marker is one parameter update.](figures/gradient_descent_path.pdf){ width=82% }

## 1.4 The chain rule and computational graphs

If \(y=f(u)\) and \(u=g(x)\), then

\[
\frac{dy}{dx}=\frac{dy}{du}\frac{du}{dx}.
\]

The chain rule lets us differentiate a long composition by differentiating one local operation at a time. A neural network is a composition of matrix multiplies, bias additions and nonlinear functions. Backpropagation is the efficient reverse traversal of those local derivatives.

For example, let \(z=wx+b\), \(a=\sigma(z)\), and \(L=\tfrac12(a-y)^2\). Then

\[
\frac{\partial L}{\partial w}
=\frac{\partial L}{\partial a}
\frac{\partial a}{\partial z}
\frac{\partial z}{\partial w}
=(a-y)\,\sigma(z)(1-\sigma(z))\,x.
\]

Notice the derivative is built from three local pieces: loss-to-activation, activation-to-preactivation, and preactivation-to-weight.

## 1.5 Probability, mean and variance

A probability distribution describes uncertainty about a random variable. Its expectation is the long-run average:

\[
\mathbb{E}[X]=\sum_x xP(X=x)\quad\text{(discrete)},
\qquad
\mathbb{E}[X]=\int x p(x)\,dx\quad\text{(continuous)}.
\]

Variance measures squared spread around the mean:

\[
\operatorname{Var}(X)=\mathbb{E}[(X-\mu)^2]
=\mathbb{E}[X^2]-\mu^2,
\qquad \sigma=\sqrt{\operatorname{Var}(X)}.
\]

For a dataset of values, distinguish the population variance from the sample variance. NumPy's `np.var` defaults to `ddof=0`; the sample estimator commonly uses `ddof=1`. The choice affects the denominator, not the data itself.

## 1.6 Normal distribution

A Gaussian/normal random variable is parameterized by mean \(\mu\) and variance \(\sigma^2\):

\[
p(x)=\frac{1}{\sqrt{2\pi\sigma^2}}
\exp\left(-\frac{(x-\mu)^2}{2\sigma^2}\right).
\]

The mean controls location; the standard deviation controls spread. The familiar 68-95-99.7 rule is an approximation for a normal distribution: roughly 68% of values lie within one standard deviation, 95% within two, and 99.7% within three.

Normality is not a universal assumption for ML features or residuals. It appears in some modelling and initialization assumptions, but tree models, neural networks and empirical datasets do not require every feature to be Gaussian.

## 1.7 NumPy math drills

Run `python examples/00_math_drills.py`. It checks matrix shape flow, a dot product, population variance and a finite-difference derivative. Actual output:

```text
X.shape=(4, 3) W.shape=(3, 2) (X@W).shape=(4, 2)
dot=4.0 norm_v=3.0
mean=5.0 population_variance=4.0
gradient_analytic=-2.400000 gradient_finite_difference=-2.400000
math_drills=PASS
```

The full implementation is included in `examples/00_math_drills.py`; modify shapes or the finite-difference step and rerun it.

For new code, prefer `np.random.default_rng(seed)` over legacy global random functions. It creates an explicit random-number generator whose state can be controlled [R4].

### Module 1 checkpoint - five questions

1. What does the shape `(B,D)` represent in a batch?
2. Why is `(B,D) @ (D,H)` valid but `(B,D) @ (B,H)` generally not?
3. What does a gradient component measure?
4. Why does gradient descent subtract rather than add the gradient?
5. What changes when `ddof=0` is replaced with `ddof=1`?

**Answers:** B examples with D features; the inner matrix dimensions must match; local sensitivity to a parameter; the gradient points toward local increase; sample variance uses `N-1` rather than `N` in the denominator.

### Module 1 - mathematics quick sheet

| Concept | Formula / rule | Interpretation |
|---|---|---|
| Batch features | \(X\in\mathbb{R}^{B\times D}\) | B rows, D features per example |
| Dot product | \(a^Tb=\sum_j a_jb_j\) | scalar similarity / weighted sum |
| Matrix product | `(B,D) @ (D,H) -> (B,H)` | D contracts; B and H remain |
| Bias broadcast | `(B,H) + (1,H) -> (B,H)` | one bias vector is reused per row |
| Gradient | \(\nabla f=[\partial f/\partial w_j]_j\) | local sensitivity to each parameter |
| Gradient descent | \(w\leftarrow w-\eta\nabla J(w)\) | move against local increase |
| Chain rule | \(dy/dx=(dy/du)(du/dx)\) | multiply local derivatives along the path |
| Expectation | \(\mathbb{E}[X]=\sum_x xP(X=x)\) | probability-weighted long-run mean |
| Variance | \(\mathbb{E}[(X-\mu)^2]\) | squared spread about the mean |
| Standard deviation | \(\sigma=\sqrt{\operatorname{Var}(X)}\) | spread in the original units |
| Gaussian | \(X\sim\mathcal{N}(\mu,\sigma^2)\) | mean sets location; sigma sets scale |

**Shape pattern to memorize**

| Operation | Input shape | Output shape |
|---|---|---|
| Linear layer | `X(B,D), W(D,H), b(1,H)` | `Z(B,H)` |
| Second layer | `A(B,H), W2(H,C), b2(1,C)` | `logits(B,C)` |
| Row reduction | `X(B,D), axis=1` | `(B,)` |
| Column reduction | `X(B,D), axis=0` | `(D,)` |

**NumPy checks:** use `np.random.default_rng(seed)` for a local reproducible generator; use `axis=0` for per-feature statistics across examples; use `ddof=0` for population variance and `ddof=1` for the usual unbiased sample-variance estimator. Check every matrix multiplication by matching the inner dimensions before running it.


# MODULE 2 - Classical ML completion

Regression is already completed in the learner baseline. This module finishes the classification/evaluation side and builds a reliable baseline workflow before introducing neural networks. Classical ML remains important: on many tabular datasets, boosted trees and random forests can be stronger and cheaper baselines than a neural network.

## 2.1 Classification: from scores to decisions

A classifier maps an input feature vector \(x\) to a score or probability for one or more classes. In binary classification, logistic regression commonly models

\[
z=w^Tx+b,\qquad p(y=1\mid x)=\sigma(z)=\frac{1}{1+e^{-z}}.
\]

The model produces a probability estimate \(p\). A decision threshold \(t\) turns that probability into a hard label:

\[
\hat y=\begin{cases}1 & p\geq t\\0 & p<t.\end{cases}
\]

The common default threshold 0.5 is not a law. If missing a positive case is very costly, the threshold may be lowered to increase recall; if false alarms are expensive, it may be raised to increase precision. Threshold selection belongs on validation data, not the final test set.

**Logit versus probability:** the logit \(z\) is an unbounded score. Sigmoid maps a binary logit to a number in \((0,1)\). Softmax maps a vector of class logits to a probability distribution whose entries sum to one. The classifier's predicted class is usually `argmax(logits)`.

## 2.2 Logistic regression and gradient descent from scratch

Logistic regression is a linear decision function followed by a sigmoid. Its name contains “regression”, but it is used for classification because the output is a probability of class membership.

For one binary-labelled example \((x_i,y_i)\), where \(y_i\in\{0,1\}\), binary cross-entropy is

\[
\ell_i=-y_i\log p_i-(1-y_i)\log(1-p_i).
\]

For a batch of \(N\) examples:

\[
J(w,b)=\frac{1}{N}\sum_{i=1}^{N}\ell_i.
\]

Using \(p_i=\sigma(w^Tx_i+b)\), the gradients are

\[
\frac{\partial J}{\partial w}=\frac{1}{N}X^T(p-y),
\qquad
\frac{\partial J}{\partial b}=\frac{1}{N}\sum_{i=1}^{N}(p_i-y_i).
\]

The derivation uses \(d\ell/dz=p-y\), which follows from combining sigmoid with binary cross-entropy. This cancellation is one reason logistic regression is a clean first gradient-descent classifier.

### Minimal NumPy implementation

```python
import numpy as np

def sigmoid(z):
    z = np.clip(z, -40.0, 40.0)   # avoid exp overflow
    return 1.0 / (1.0 + np.exp(-z))

# X has shape (N, D), y has shape (N,).
w = np.zeros(X.shape[1])
b = 0.0
for step in range(1200):
    p = sigmoid(X @ w + b)         # (N,)
    dw = X.T @ (p - y) / len(y)    # (D,)
    db = np.mean(p - y)            # scalar
    w -= 0.2 * dw
    b -= 0.2 * db
```

A production-quality implementation should add stable log-loss computation, validation monitoring, regularization, input checking and convergence criteria. The companion `examples/01_classical_ml.py` includes an L2 term and uses a train/validation/test split.

## 2.3 Bias, variance and model capacity

**Underfitting (high bias):** the model is too restricted to represent the main pattern. Both training and validation errors tend to remain high. **Overfitting (high variance):** the model fits training-specific detail/noise; training error is low while validation error is much worse.

Model capacity is affected by depth, number of parameters, tree depth, regularization, features and training duration. More capacity is not automatically better. It creates the ability to represent more complex functions but also gives the learner more ways to fit noise.

![Conceptual bias-variance curves. These curves are illustrative, not measurements from a dataset.](figures/bias_variance_curves.pdf){ width=86% }

The practical diagnostic is not a formula alone. Plot training and validation metrics against epochs or model complexity. If both are poor, investigate data/features, optimization and model capacity. If training improves while validation degrades, use stronger regularization, more representative data, augmentation, early stopping or a simpler model.

## 2.4 L1 and L2 regularization

Regularization adds a penalty to the training objective to discourage certain parameter configurations.

\[
J_{L2}=J+\lambda\sum_jw_j^2,
\qquad
J_{L1}=J+\lambda\sum_j|w_j|.
\]

- **L2:** penalizes large weights smoothly. It tends to shrink coefficients toward zero without usually making them exactly zero. In linear models it is ridge-style regularization; in neural networks it is commonly related to weight decay.
- **L1:** uses absolute values and can drive some coefficients exactly to zero, giving sparse solutions. It is useful when a sparse feature representation is meaningful.
- **\(\lambda\):** controls penalty strength. Larger values usually increase bias and reduce variance. Tune it on validation data or within cross-validation.

Do not regularize the intercept automatically without reason. For neural networks, dropout, augmentation, early stopping and weight decay are different mechanisms; they are not interchangeable, even though each can reduce overfitting.

## 2.5 Train, validation and test: the evaluation contract

Use three distinct roles:

| Partition | Purpose | May guide model/threshold/hyperparameter choice? |
|---|---|---:|
| Training | Fit model parameters and preprocessing statistics | Yes |
| Validation | Choose model family, hyperparameters, epoch, threshold and design | Yes |
| Test | Estimate performance after decisions are frozen | No; evaluate at the end |

For a small independent-and-identically-distributed (i.i.d.) dataset, a stratified split preserves approximate class proportions in each partition. `StratifiedKFold` preserves class ratios across folds; for time series or grouped observations, use time-aware or group-aware validation instead of random folds [R6].

### Data leakage

Leakage occurs when information unavailable at prediction time enters training or model selection. Common forms:

- Fit a scaler or imputer on the full dataset before splitting.
- Select features using test labels.
- Use future/time-after-event information to predict the past.
- Split rows that share a patient, device, user or duplicate entity across train and test.
- Tune repeatedly on the test set and then report it as if untouched.

Correct: split first, then fit transformations inside a `Pipeline`. During cross-validation the pipeline fits each transform on that fold's training part only [R7].

```python
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import cross_val_score, StratifiedKFold

pipe = make_pipeline(StandardScaler(), LogisticRegression(max_iter=2000))
cv = StratifiedKFold(n_splits=5, shuffle=True, random_state=42)
scores = cross_val_score(pipe, X_train, y_train, cv=cv, scoring="f1")
print(scores.mean(), scores.std())
```

## 2.6 Classification metrics: choose the metric from the cost of errors

For binary classification:

| | Predicted positive | Predicted negative |
|---|---:|---:|
| Actual positive | True positive (TP) | False negative (FN) |
| Actual negative | False positive (FP) | True negative (TN) |

The standard metrics are:

\[
\text{Accuracy}=\frac{TP+TN}{TP+TN+FP+FN},
\quad
\text{Precision}=\frac{TP}{TP+FP},
\quad
\text{Recall}=\frac{TP}{TP+FN}.
\]

\[
F_1=2\frac{\text{Precision}\cdot\text{Recall}}{\text{Precision}+\text{Recall}}.
\]

- Accuracy answers: how many predictions were correct overall?
- Precision answers: among predicted positives, how many were actually positive?
- Recall answers: among actual positives, how many did we find?
- F1 balances precision and recall using their harmonic mean.

**Example:** a disease-screening model with 100 actual positive cases predicts 80 as positive, 20 as negative, and raises 30 false alarms among negative cases. Then TP=80, FN=20, FP=30. Precision = 80/110 = 0.727; recall = 80/100 = 0.800; F1 is approximately 0.762. The F1 score hides the exact error counts, so always inspect the confusion matrix too.

### ROC curve and ROC-AUC

The ROC curve plots true-positive rate (recall) against false-positive rate as the probability threshold moves. ROC-AUC summarizes the ranking ability across thresholds. AUC is not a thresholded accuracy and does not establish calibration. For highly imbalanced classes, also inspect precision-recall curves and the positive-class prevalence. Scikit-learn provides the classification metrics and score functions [R8].

![Confusion matrix for the held-out test set in the executed classical-ML example.](figures/confusion_matrix.pdf){ width=66% }

![ROC curve for the validation-selected KNN model, evaluated on the untouched test partition.](figures/roc_curve.pdf){ width=65% }

**MSE reminder:** mean squared error is primarily a regression loss/metric. It measures the squared difference between a numeric target and prediction. It is not a default classification metric for hard labels. For a classifier, use log loss or classification metrics appropriate to the task.

## 2.7 Classical model families

| Model | Core mechanism | Strength | Main failure / trade-off |
|---|---|---|---|
| k-nearest neighbours (kNN) | Predict from labels of nearby training points | Simple nonlinear baseline; little training cost | Prediction cost and memory scale with data; distance is sensitive to scaling and irrelevant features |
| Decision tree | Repeatedly split feature space to reduce impurity/loss | Interpretable rule-like structure; nonlinear interactions | Deep trees overfit; small data changes can alter structure |
| Random forest | Average many decorrelated trees trained on bootstrap samples / feature subsets | Strong tabular baseline; reduces variance of a single tree | Less transparent; large forests use memory; extrapolation is poor |
| Gradient boosting | Add weak learners sequentially to correct current residual/error signal | Strong tabular performance; flexible losses | Sensitive to depth, learning rate and iteration count; can overfit |
| XGBoost | Optimized gradient-boosted tree system with regularization and engineering improvements | Efficient, strong tabular model | Requires tuning; can obscure data leakage or validation mistakes rather than fix them |
| Support vector machine (SVM) | Maximize margin; kernel can represent nonlinear similarity | Effective in high-dimensional and moderate-sized data | Feature scaling and hyperparameter choices matter; large datasets can be expensive |
| k-means | Alternate cluster assignment and centroid updates | Simple unsupervised grouping baseline | Assumes Euclidean, roughly compact clusters; needs `k`; sensitive to scale/outliers/initialization |
| PCA | Find orthogonal directions of maximum variance | Compression, visualization, decorrelation | High variance is not necessarily predictive; scale and interpretability matter |

### kNN

For a query point, compute distances to training examples, select the `k` closest, and use majority vote or distance-weighted vote. Small `k` can be noisy; large `k` smooths boundaries and may underfit. Standardize features when their units/ranges differ because Euclidean distance otherwise lets large-range features dominate.

### Decision trees and random forests

A decision tree chooses splits that improve an impurity objective. For classification, common criteria include Gini impurity and entropy:

\[
Gini=1-\sum_{c=1}^{C}p_c^2,
\qquad
H=-\sum_{c=1}^{C}p_c\log p_c.
\]

A tree recursively partitions the feature space. Limit depth, leaf size or number of features to reduce overfitting. A random forest aggregates many trees; averaging decorrelated models reduces variance. It does not guarantee the best performance on every tabular task.

### Gradient boosting and XGBoost

Boosting builds an additive model. At step \(m\), the next weak learner is fitted to improve the current ensemble's objective. The learning rate scales each new learner's contribution:

\[
F_m(x)=F_{m-1}(x)+\eta h_m(x).
\]

Small learning rates commonly need more boosting rounds. Tree depth controls interaction complexity. `subsample` and column sampling add stochasticity. XGBoost provides a scikit-learn-style `XGBClassifier` interface and additional regularization controls [R9].

```python
from xgboost import XGBClassifier

model = XGBClassifier(
    n_estimators=300,
    max_depth=3,
    learning_rate=0.05,
    subsample=0.85,
    colsample_bytree=0.85,
    reg_lambda=1.0,
    eval_metric="logloss",
    random_state=42,
)
model.fit(X_train, y_train)
```

For early stopping, provide a dedicated validation set and inspect the documented API for the installed XGBoost version. Do not pass the final test set as the early-stopping set.

### Support vector machines

An SVM chooses a separating boundary with a large margin. Support vectors are the training examples that constrain that margin. A kernel computes similarity in an implicit feature space. Common choices include linear and radial-basis-function (RBF) kernels. Standardization is usually important; tune `C` and `gamma` inside validation.

### k-means and PCA

k-means assigns each point to a centroid and recomputes centroids as cluster means. It minimizes within-cluster squared distance (inertia), but low inertia does not prove that clusters correspond to meaningful labels.

PCA centers data and finds orthogonal directions of maximum variance. If \(X_c\) is the centered data matrix, PCA can be described through an eigendecomposition of the covariance matrix or singular value decomposition. Explained-variance ratio reports how much total variance each retained component represents. Fit PCA only on training data inside a pipeline if it is part of a predictive model.

## 2.8 Classical ML mini-project: model comparison without leakage

The full script `examples/01_classical_ml.py` uses a generated two-moons dataset. It splits 60% training, 20% validation and 20% final test; fits logistic regression, kNN, RBF SVM, random forest, histogram gradient boosting and XGBoost; adds a NumPy logistic-regression baseline; and performs five-fold cross-validation only on the training partition.

**Executed output (environment: NumPy 2.3.5, scikit-learn 1.8.0, XGBoost 3.1.3):**

```text
model                       val_accuracy   val_F1   val_ROC-AUC
logistic                           0.870    0.870        0.947
knn                                0.980    0.980        0.997
rbf_svm                            0.970    0.970        0.996
random_forest                      0.975    0.975        0.994
hist_gradient_boosting             0.945    0.946        0.993
xgboost                            0.955    0.954        0.993
numpy_logistic                     0.870    0.870        0.948
logistic train-only 5-fold F1: mean=0.861, std=0.026
selected_by_validation_F1=knn
untouched_test: accuracy=0.935 F1=0.934 ROC-AUC=0.984
```

This synthetic dataset is intentionally easy to visualize; the scores are **not** a benchmark for real-world data. The test result belongs to this fixed generated dataset and random seed. Do not compare it with results from another dataset as if they were directly comparable.

![Logistic regression and RBF SVM decision boundaries on validation observations.](figures/decision_boundaries.pdf){ width=94% }

### Titanic workflow: a real tabular classification project

The synthetic two-moons experiment above isolates model behavior and gives a clean decision-boundary plot. It is not a replacement for a real-data workflow. The official Kaggle *Titanic - Machine Learning from Disaster* competition provides a labelled `train.csv` with 891 passenger records and an unlabelled `test.csv` with 418 records; the required submission contains `PassengerId` and binary `Survived` [R20]. Download the files from Kaggle after accepting the competition rules. The script deliberately does not download them automatically.

**Companion implementation:** `examples/12_titanic_pipeline.py`.

```bash
# NOT EXECUTED end-to-end here: the licensed Kaggle competition CSVs are not present.
python examples/12_titanic_pipeline.py \
  --train data/titanic/train.csv \
  --kaggle-test data/titanic/test.csv
```

The script uses a deterministic stratified 60/20/20 split of the labelled file. It compares logistic regression, random forest, histogram gradient boosting and a NumPy logistic-regression implementation. The scikit-learn preprocessing pipeline imputes missing numeric values using training medians, standardizes numeric columns, imputes categorical values using the training mode and one-hot encodes categories. Because preprocessing is inside each pipeline, the validation and holdout partitions do not contribute to fitted imputation/scaling/category statistics.

**Data flow and boundaries**

| Stage | Data used | Allowed decision |
|---|---|---|
| Fit | 60% labelled training split | Learn preprocessing parameters and model weights |
| Validation | 20% labelled validation split | Compare model families; select by F1, then recall and accuracy |
| Holdout test | 20% labelled test split | One final internal estimate after model selection |
| Kaggle submission | Official unlabelled `test.csv` | After selection, refit selected model on all labelled rows and produce `PassengerId,Survived` |

The NumPy baseline uses the same preprocessing fitted on the 60% training split, but its weights and bias are learned with explicit gradient descent. The internal holdout test is not used to select a model. If the optional Kaggle test file is supplied, the chosen estimator is refitted on all labelled competition rows before creating the submission file.

**Feature scope:** `Pclass`, `Sex`, `Age`, `SibSp`, `Parch`, `Fare` and `Embarked`. `PassengerId` is retained only for the submission; it is not treated as a predictive feature. `Name`, `Ticket` and `Cabin` are intentionally omitted in this baseline, not because they are useless, but to keep the first pipeline inspectable. Feature engineering (family size, title extraction, ticket groups, cabin/deck handling) is a later experiment and must be evaluated without leakage.

**Execution status:** the complete pipeline script was executed against a generated 240-row CSV fixture matching the required Titanic column schema. This checks preprocessing, model fitting, model comparison and holdout reporting, but it is **not the real Titanic dataset** and its metrics are not a competition score. The official Kaggle CSV workflow and submission remain **not executed** because those competition files were not provided. The actual dataset download is subject to Kaggle's competition rules and should be performed by the learner [R20].

**Synthetic schema-fixture output (not Kaggle data):**

```text
model                 f1    recall  accuracy  roc_auc
logistic             0.622   0.636     0.646    0.664
numpy_logistic       0.622   0.636     0.646    0.668
random_forest        0.500   0.455     0.583    0.607
hist_gradient_boosting 0.439 0.409     0.521    0.491
selected_by_validation_f1=logistic
internal_holdout: accuracy=0.688 F1=0.706 ROC-AUC=0.815
titanic_pipeline=PASS
```

The generated fixture is included at `examples/fixtures/titanic_schema_fixture.csv` and is explicitly synthetic.

**Acceptance checks**

- Training script rejects missing required columns and invalid labels.
- Split preserves the class distribution using `stratify`.
- Imputers, scalers and encoders are fitted only on the training split.
- Model choice is based on validation F1; the final internal test is used once.
- Submission has exactly `PassengerId` and `Survived` columns and only 0/1 predictions.
- Compare the selected model's errors by class; do not chase a leaderboard score without validating leakage and generalization.

### Mini-project acceptance criteria

- Split before fitting a scaler, imputer, selector or PCA.
- Compare at least one linear and two nonlinear model families.
- Use stratified cross-validation on development data.
- Select the candidate using a declared validation metric.
- Evaluate the selected model once on an untouched test set.
- Report confusion matrix, precision, recall, F1 and ROC-AUC where applicable.
- Explain why the chosen model fits the validation error profile and what it might fail on.

### Module 2 checkpoint - five questions

1. Why is logistic regression a classifier even though its name contains regression?
2. Which metric is most directly related to false negatives?
3. Why can 99% accuracy be misleading?
4. Why should `StandardScaler` live inside a cross-validation pipeline?
5. What is the difference between random forest and gradient boosting?

**Answers:** sigmoid probability plus decision threshold; recall; majority-class imbalance can hide failure on the minority class; each fold must fit scaling only on its training fold; random forest aggregates mostly independent/decorrelated trees, while boosting builds learners sequentially to improve the current ensemble.

| Module 2 cheat sheet | Recall |
|---|---|
| Logistic probability | \(\sigma(w^Tx+b)\) |
| Binary cross-entropy | \(-y\log p-(1-y)\log(1-p)\) |
| Precision | \(TP/(TP+FP)\) |
| Recall | \(TP/(TP+FN)\) |
| F1 | Harmonic mean of precision and recall |
| ROC-AUC | Ranking quality across thresholds; not calibration |
| Leakage rule | Split first; fit preprocessing on training folds only |
| kNN | Distance-based vote; scale features |
| Random forest | Bagged/decorrelated trees |
| Boosting | Sequential additive learners |
| SVM | Margin + kernel; scale features |
| k-means | Unsupervised centroid clustering |
| PCA | Orthogonal directions of maximum variance |


\clearpage
# MODULE 3 - Build a neural network with NumPy

This module removes the framework abstraction. You will implement a small multilayer perceptron (MLP), derive its gradients, verify those gradients numerically, and train it with mini-batch stochastic gradient descent. The companion file is `examples/02_numpy_mlp.py`.

## 3.1 From a neuron to an MLP

A neuron receives a feature vector, forms a weighted sum, adds a bias and applies a nonlinearity:

\[
z=\mathbf{x}^{\top}\mathbf{w}+b,\qquad a=\phi(z).
\]

The weights decide how strongly inputs contribute. The bias shifts the activation threshold. The activation function makes the mapping nonlinear. Without nonlinear activations between layers, stacking affine layers is still only one affine transformation:

\[
W_2(W_1x+b_1)+b_2=(W_2W_1)x+(W_2b_1+b_2).
\]

That is why a hidden activation is not optional decoration: it gives a multilayer network the capacity to represent nonlinear decision boundaries.

A **multilayer perceptron** is a feed-forward network of fully connected layers. Data travels from input to hidden layers to output; there are no recurrent connections in a basic MLP.

![Forward and reverse gradient paths through a two-layer MLP, with the batch/hidden/class shapes shown at each stage.](diagrams/mlp_backprop.pdf){ width=98% }

For a batch, use row-major examples:

| Symbol | Shape | Meaning |
|---|---:|---|
| \(X\) | \((B,D)\) | batch of B examples, D features |
| \(W_1\) | \((D,H)\) | input-to-hidden weights |
| \(b_1\) | \((1,H)\) | hidden bias, broadcast across rows |
| \(Z_1,A_1\) | \((B,H)\) | hidden pre-activations / activations |
| \(W_2\) | \((H,C)\) | hidden-to-output weights |
| \(b_2\) | \((1,C)\) | output bias |
| \(Z_2\) | \((B,C)\) | output logits |
| \(Y\) | \((B,C)\) | one-hot targets for C classes |

The batch dimension remains the first dimension throughout. This convention makes each row one example and allows the matrix operations to process an entire batch.

## 3.2 Activation functions: mechanism and trade-offs

An activation maps a pre-activation \(z\) to an output \(a\). Its derivative determines how the gradient flows backward.

| Function | Definition | Derivative | Typical role / limitation |
|---|---|---|---|
| Sigmoid | \(1/(1+e^{-z})\) | \(\sigma(z)(1-\sigma(z))\) | Binary output probability; saturates for large \(|z|\) |
| Tanh | \((e^z-e^{-z})/(e^z+e^{-z})\) | \(1-\tanh^2 z\) | Zero-centred hidden activation; still saturates |
| ReLU | \(\max(0,z)\) | 1 if \(z>0\), else 0 (subgradient at 0) | Cheap hidden activation; units can become inactive |
| Softmax | \(e^{z_i}/\sum_j e^{z_j}\) | Jacobian \(p_i(\delta_{ij}-p_j)\) | Converts class logits into a probability distribution |

![Sigmoid, tanh, ReLU and softmax-independent activation curves.](figures/activation_functions.pdf){ width=92% }

For softmax, subtract the maximum logit before exponentiating:

\[
p_i=\frac{e^{z_i-m}}{\sum_j e^{z_j-m}},\quad m=\max_j z_j.
\]

Subtracting the same constant from all logits does not change the resulting probabilities, but prevents unnecessary overflow. In practice, use a framework's fused log-softmax/cross-entropy operation when available rather than manually taking `log(softmax(x))`.

**Output-layer choice:** use one sigmoid logit for binary classification, C logits with softmax for single-label multiclass classification, and independent sigmoid outputs for multi-label classification. Do not use softmax for multi-label targets because two classes may both be true.

## 3.3 Loss functions and what they penalize

A loss converts model output and target into a scalar training signal.

**Mean squared error (MSE):**

\[
L_{MSE}=\frac{1}{B}\sum_{i=1}^{B}(\hat y_i-y_i)^2.
\]

It is standard for regression with continuous targets. It heavily penalizes large residuals quadratically and is sensitive to outliers.

**Binary cross-entropy (BCE):** for a target \(y\in\{0,1\}\) and predicted probability \(p\),

\[
L_{BCE}=-\left[y\log p+(1-y)\log(1-p)\right].
\]

It penalizes confident wrong probabilities strongly. A stable implementation combines logits and BCE rather than calculating probabilities and clipping by hand.

**Categorical cross-entropy:** for one-hot target \(y\) and softmax probability \(p\),

\[
L_{CE}=-\sum_{c=1}^{C}y_c\log p_c.
\]

Because only one class is true in single-label classification, this becomes the negative log probability assigned to the correct class. For a batch, average across examples.

For logits \(z\), the softmax-cross-entropy derivative simplifies to

\[
\frac{\partial L}{\partial z}=p-y
\]

for one example, or \((P-Y)/B\) for a mean batch loss. This cancellation is a central reason cross-entropy with softmax is convenient.

## 3.4 Backpropagation derivation for a two-layer MLP

Consider a network with ReLU hidden layer and softmax output:

\[
Z_1=XW_1+b_1,\quad A_1=\operatorname{ReLU}(Z_1),
\]
\[
Z_2=A_1W_2+b_2,\quad P=\operatorname{softmax}(Z_2).
\]

The average cross-entropy loss for a batch of B examples is

\[
L=-\frac{1}{B}\sum_{i=1}^{B}\sum_{c=1}^{C}Y_{ic}\log P_{ic}.
\]

Backpropagation applies the chain rule from the output back toward the input. It reuses intermediate derivatives; it does not independently differentiate the entire expression for every parameter.

**Step 1: output logits.** Softmax plus cross-entropy gives:

\[
dZ_2=\frac{P-Y}{B}\quad (B,C).
\]

**Step 2: output weights and bias.** Since \(Z_2=A_1W_2+b_2\),

\[
dW_2=A_1^T dZ_2\quad (H,C),\qquad db_2=\sum_{i=1}^{B}dZ_{2,i}\quad (1,C).
\]

**Step 3: gradient entering the hidden activation.**

\[
dA_1=dZ_2W_2^T\quad (B,H).
\]

**Step 4: pass through ReLU.** ReLU derivative is 1 for positive pre-activation and 0 for negative pre-activation:

\[
dZ_1=dA_1\odot\mathbb{1}[Z_1>0]\quad (B,H).
\]

**Step 5: input-to-hidden parameters.**

\[
dW_1=X^TdZ_1\quad (D,H),\qquad db_1=\sum_{i=1}^{B}dZ_{1,i}\quad (1,H).
\]

Finally, update each parameter using the selected optimizer. The derivative of the loss with respect to X is unnecessary if X is not itself a learnable parameter; it is needed if this network is part of a larger differentiable computation.

### Shape audit: every backward operation

| Quantity | Operation | Shape |
|---|---|---:|
| \(dZ_2\) | \((P-Y)/B\) | \((B,C)\) |
| \(dW_2\) | \(A_1^T dZ_2\) | \((H,B)(B,C)=(H,C)\) |
| \(db_2\) | sum rows of \(dZ_2\) | \((1,C)\) |
| \(dA_1\) | \(dZ_2W_2^T\) | \((B,C)(C,H)=(B,H)\) |
| \(dZ_1\) | \(dA_1\odot\mathbb{1}[Z_1>0]\) | \((B,H)\) |
| \(dW_1\) | \(X^TdZ_1\) | \((D,B)(B,H)=(D,H)\) |
| \(db_1\) | sum rows of \(dZ_1\) | \((1,H)\) |

A common implementation bug is summing the wrong axis for the bias gradient. Since each bias is shared by every sample in the batch, sum over the batch axis (axis 0), not the feature/unit axis.

## 3.5 Vectorized NumPy implementation and mini-batch training

The full implementation is `examples/02_numpy_mlp.py`. It uses NumPy for the parameter arrays, forward pass, loss, gradients, initialization and updates. It supports the scikit-learn 8×8 digits dataset by default; it can optionally request MNIST through `fetch_openml` with `--dataset mnist` when network access is available.

The essential vectorized operations are:

```python
# NOT EXECUTED as an isolated snippet; the complete script is executed.
Z1 = X @ W1 + b1
A1 = np.maximum(Z1, 0.0)
Z2 = A1 @ W2 + b2
P = stable_softmax(Z2)

# dZ2 = (P - one_hot_targets) / batch_size
# Matrix products accumulate per-example contributions.
dW2 = A1.T @ dZ2
db2 = dZ2.sum(axis=0, keepdims=True)
dA1 = dZ2 @ W2.T
dZ1 = dA1 * (Z1 > 0)
dW1 = X.T @ dZ1
db1 = dZ1.sum(axis=0, keepdims=True)
```

**Mini-batch SGD:** shuffle the training indices each epoch; select a batch; compute forward and backward; update parameters; discard batch gradients before the next batch. If batch size is B, each batch estimate uses B examples. Small batches produce noisy gradient estimates but frequent updates; large batches make updates smoother and require more memory.

### Weight initialization

If all weights in a layer start identically, symmetric neurons receive the same gradients and learn the same feature. Random initialization breaks this symmetry.

- **Xavier/Glorot** initialization is commonly used with tanh-like activations. A common uniform form has bounds based on \(\sqrt{6/(fan_{in}+fan_{out})}\).
- **He/Kaiming** initialization is designed for ReLU-like activations, with variance commonly set to \(2/fan_{in}\) for a linear layer using ReLU after it.

These are scale rules, not guarantees. The actual variance depends on activation, layer fan-in/fan-out and implementation convention.

## 3.6 Gradient checking with finite differences

An analytic derivative can be wrong while the training loss still decreases. Gradient checking compares an analytic gradient with a numerical approximation:

\[
\frac{\partial L}{\partial w_j}\approx
\frac{L(w_j+\epsilon)-L(w_j-\epsilon)}{2\epsilon}.
\]

For each tested parameter, perturb it slightly in the positive and negative directions, evaluate the loss, and compute the central difference. Compare using relative error:

\[
\text{relative error}=\frac{|g_{analytic}-g_{numeric}|}
{\max(10^{-8},|g_{analytic}|+|g_{numeric}|)}.
\]

Use a tiny batch, float64, deterministic operations and a moderate \(\epsilon\) such as \(10^{-5}\). Do not use ReLU at exactly zero for a gradient-check test because it is not differentiable there. Gradient checking every parameter is expensive; checking a representative subset is usually sufficient.

**Executed result from the full script:**

```text
 dataset=sklearn digits 8x8 | input_dim=64 | hidden=128 | classes=10
initial_val_acc=0.0947 final_test_acc=0.9500
gradient_check_worst_relative_error=4.019e-10
Assertions: PASS
```

The gradient check is a stronger implementation check than simply observing a falling training loss. The digits dataset is not MNIST; it is a small offline dataset used so the example can run without downloading files.

## 3.7 NumPy-only MLP project: handwritten digit classification

**Objective:** classify a 64-feature, 10-class digit image with a two-layer MLP, using NumPy for the network itself.

**Procedure:**

1. Load the 8×8 digits dataset and scale pixel values.
2. Stratify into training, validation and test partitions.
3. Initialize \(W_1,W_2\) with a suitable fan-in-aware scheme.
4. Train using mini-batch SGD and categorical cross-entropy.
5. Record epoch-level training loss and validation accuracy.
6. Select a final training duration from validation behaviour.
7. Evaluate the test set once and inspect misclassified examples.

**Acceptance checks:** the output shape is `(batch, 10)`; each softmax row sums to approximately one; gradients pass a finite-difference check; loss declines from its initial value; the test metric is recorded only after the validation decision.

**MNIST extension:** run `python examples/02_numpy_mlp.py --dataset mnist` only when the data source can be reached. This download path was **not executed** during this build. The logged 0.9500 test accuracy is for sklearn's 8×8 digits dataset, not MNIST.

### Module 3 checkpoint - five questions

1. Why must an MLP contain a nonlinear activation between affine layers?
2. Why does softmax plus categorical cross-entropy produce \(dZ=(P-Y)/B\)?
3. Why are bias gradients summed over axis 0?
4. What does finite-difference gradient checking detect?
5. Why is identical initialization for all hidden neurons problematic?

**Answers:** stacked affine maps collapse to one affine map; the cross-entropy derivative cancels the softmax Jacobian into the probability-minus-target form; bias is shared across examples so contributions sum over the batch; analytic derivative/implementation mistakes; symmetry makes neurons receive identical updates and learn identical features.

| Module 3 cheat sheet | Recall |
|---|---|
| Neuron | \(a=\phi(x^Tw+b)\) |
| Hidden layer | \(Z_1=XW_1+b_1,\ A_1=ReLU(Z_1)\) |
| Output logits | \(Z_2=A_1W_2+b_2\) |
| Softmax | Stable row-wise exponentials divided by row sum |
| CE gradient | \(dZ_2=(P-Y)/B\) |
| Weight gradients | Input activations transpose × local gradient |
| Bias gradients | Sum local gradient over batch axis |
| ReLU derivative | Indicator that pre-activation is positive |
| Gradient check | Central finite difference vs analytic gradient |
| He init | Variance near \(2/fan_{in}\) for ReLU |

\clearpage
# MODULE 4 - Training craft: make optimization behave

A network can have a correct forward/backward pass and still train poorly. The optimizer, learning rate, normalization, regularization, batch construction and experiment discipline determine whether the model learns a useful solution and generalizes beyond its training data.

## 4.1 Diagnose bias and variance with learning curves

**High bias / underfitting:** both training and validation error remain high. The model may be too simple, too heavily regularized, trained too briefly or supplied with weak features.

**High variance / overfitting:** training error is low but validation error is materially higher. The model fits training-specific details that do not transfer. Collecting better data, regularizing, reducing capacity or using appropriate augmentation may help.

**Healthy fit:** training and validation error both decrease and remain reasonably close, with validation performance stable on unseen examples.

![Conceptual underfit, healthy fit and overfit curves. These are illustrative curves, not measured model runs.](figures/bias_variance_curves.pdf){ width=94% }

Do not diagnose overfitting from one training/validation metric pair alone. Inspect curves over epochs, the size and representativeness of the validation set, label noise, data leakage and whether the chosen metric matches the task.

## 4.2 Regularization: L1, L2, dropout, early stopping and augmentation

**L2 regularization / weight decay:** adds a squared-weight penalty to the objective:

\[
J(w)=L_{data}(w)+\frac{\lambda}{2}\|w\|_2^2.
\]

Its gradient contributes \(\lambda w\), discouraging unnecessarily large weights. In optimizers with decoupled weight decay (such as AdamW), the decay update is applied separately from the gradient transformation; that is not exactly identical to adding an L2 penalty for every adaptive optimizer.

**L1 regularization:**

\[
J(w)=L_{data}(w)+\lambda\|w\|_1.
\]

The absolute-value penalty can encourage exact zeros under suitable optimization conditions, giving sparse parameter vectors. Its derivative is not defined at zero; subgradient methods use a valid value from the subdifferential.

**Dropout:** during training, randomly masks activations and scales retained units according to the chosen dropout convention. It discourages co-adaptation. During evaluation, dropout is disabled and the model uses the full network. Inverted dropout implementations scale during training so the expected activation magnitude is maintained.

**Early stopping:** monitor a validation metric and retain the best checkpoint. Stop after a patience window with no meaningful improvement. Do not choose the stopping epoch from the final test set.

**Data augmentation:** create label-preserving variations such as crops, flips, small rotations or color jitter. Augmentation must respect task semantics: horizontal flips can invalidate left/right labels or text; aggressive crops can remove the object. Split the data before deriving augmented training samples; validation/test should represent the intended deployment distribution.

| Method | What it controls | Common failure |
|---|---|---|
| L1 | coefficient sparsity | too much penalty removes useful features |
| L2 / weight decay | parameter magnitude | excessive shrinkage underfits |
| Dropout | co-adaptation | too much dropout slows or prevents fitting |
| Early stopping | training duration | noisy validation may stop too early |
| Augmentation | nuisance variation | transforms change labels or create unrealistic data |

## 4.3 Optimizers: SGD, momentum and Adam

Let \(g_t=\nabla_\theta L_t\) be the current mini-batch gradient.

**Stochastic gradient descent (SGD):**

\[
\theta_{t+1}=\theta_t-\eta g_t.
\]

It is simple, easy to reason about and still a strong choice for many vision tasks. Its update direction can fluctuate because each mini-batch is a noisy estimate of the full-data gradient.

**Momentum:** keeps an exponentially weighted moving average of recent gradients:

\[
v_t=\beta v_{t-1}+g_t,\qquad \theta_{t+1}=\theta_t-\eta v_t.
\]

Some implementations use a slightly different buffer convention and learning-rate placement. Conceptually, momentum accelerates consistent directions and smooths some oscillation. It does not guarantee escape from every saddle or local region.

**Adam:** tracks first and second moments:

\[
m_t=\beta_1m_{t-1}+(1-\beta_1)g_t,
\]
\[
v_t=\beta_2v_{t-1}+(1-\beta_2)g_t^2.
\]

It applies bias corrections:

\[
\hat m_t=\frac{m_t}{1-\beta_1^t},\quad
\hat v_t=\frac{v_t}{1-\beta_2^t},
\]

then updates approximately as

\[
\theta_{t+1}=\theta_t-\eta\frac{\hat m_t}{\sqrt{\hat v_t}+\epsilon}.
\]

Adam adapts the step scale per parameter. AdamW decouples weight decay from this adaptive gradient update. Adam often converges quickly, but it is not automatically the best generalization choice for every vision or tabular task.

| Optimizer | Internal state | Useful starting point |
|---|---|---|
| SGD | none beyond parameters | controlled baseline |
| SGD + momentum | velocity buffer | vision models and smooth progress |
| Adam | first and second moments | general-purpose starting baseline |
| AdamW | Adam moments + decoupled decay | common modern deep-learning baseline |

## 4.4 Learning-rate schedules

The learning rate sets the scale of parameter updates. A schedule changes it during training.

- **Step decay:** reduce learning rate at fixed epochs or steps.
- **Exponential decay:** multiply by a fixed factor over time.
- **Cosine decay:** gradually reduce from an initial rate toward a minimum using a cosine curve.
- **Reduce on plateau:** reduce when a monitored validation quantity stops improving.
- **Warm-up:** begin with a smaller rate and ramp up before the main schedule, useful in some large-batch and Transformer training regimes.

A schedule is not a replacement for tuning. Plot the learning rate alongside training/validation losses. If the initial learning rate is already unstable, a schedule that reduces it late may not repair early divergence.

## 4.5 Batch normalization, gradient instability and clipping

For a feature/channel activation over a mini-batch, batch normalization computes batch statistics:

\[
\mu_B=\frac{1}{m}\sum_i x_i,\qquad
\sigma_B^2=\frac{1}{m}\sum_i(x_i-\mu_B)^2,
\]

then normalizes and applies learnable scale/shift:

\[
\hat x_i=\frac{x_i-\mu_B}{\sqrt{\sigma_B^2+\epsilon}},\qquad y_i=\gamma\hat x_i+\beta.
\]

During training it uses mini-batch statistics and updates running estimates. During evaluation it normally uses stored running statistics. Small or highly correlated batches can make batch statistics noisy. The exact axes depend on whether the tensor is a dense activation or a channel-first image tensor.

**Vanishing gradients:** repeated chain-rule products with magnitudes below one can shrink upstream gradients toward zero. Earlier layers learn very slowly. Sigmoid/tanh saturation and long recurrent chains can contribute.

**Exploding gradients:** repeated products or unstable updates can make gradient norms grow rapidly, producing huge updates, `inf` or `NaN` losses.

**Mitigations:** sensible initialization, ReLU-family activations for suitable architectures, normalization, residual paths, appropriate learning rate, gated recurrent cells and gradient clipping. These are context-dependent tools, not universal guarantees.

Global-norm clipping rescales the gradient if its norm exceeds a maximum \(c\):

\[
g\leftarrow g\cdot\min\left(1,\frac{c}{\|g\|_2+\epsilon}\right).
\]

Clipping changes the gradient magnitude but not its direction (for a single concatenated gradient vector). It can protect recurrent/sequence models from occasional extreme updates; frequent clipping may indicate deeper instability.

## 4.6 Read training curves as evidence

![Training histories from the executed NumPy MLP, PyTorch MLP and CNN examples.](figures/training_curves.pdf){ width=96% }

| Curve pattern | Likely interpretation | Next diagnostic |
|---|---|---|
| Train and validation loss both high | underfit, bad preprocessing or optimization failure | verify labels/shapes; increase capacity or train longer |
| Train falls, validation rises | overfit | regularization, augmentation, fewer epochs, more representative data |
| Both losses oscillate strongly | learning rate too high, noisy batches | reduce LR; inspect batch/gradient norms |
| Loss is `NaN` early | invalid data, overflow, unstable logits/updates | check finite inputs, stable loss, LR and gradient norms |
| Accuracy stuck at chance | wrong labels, output/target mismatch, broken gradient | inspect one batch and overfit a tiny subset |
| Training loss falls but predictions collapse to one class | imbalance, threshold, label or class-index issue | confusion matrix, class counts, per-class recall |

**One-change-at-a-time ablation:** set a baseline; change one factor (e.g. optimizer or dropout); use the same split and random seed where possible; record the selected validation metric; repeat if variance is high. Do not change architecture, augmentation, learning rate and optimizer simultaneously and then infer which caused the improvement.

**Connection to executed runs:** the NumPy MLP, PyTorch MLP and CNN runs produced the loss/validation traces plotted in `figures/training_curves.pdf`. They are different datasets and architectures, so compare the shape of each curve (decrease, plateau, gap, instability), not their absolute metric values.

### Module 4 checkpoint - five questions

1. What pattern distinguishes underfitting from overfitting?
2. How does L1 differ from L2 in its effect on coefficients?
3. What moving statistics does Adam maintain, and why correct them?
4. Why must dropout be disabled at evaluation?
5. What does global gradient clipping change, and what does it not fix?

**Answers:** both errors high versus low training/high validation error; L1 can encourage sparsity while L2 shrinks magnitude smoothly; first and second moments, corrected for their zero initialization; evaluation uses the full network and should not randomly drop activations; it limits update magnitude but cannot fix wrong labels, leakage or a broken loss.

| Module 4 cheat sheet | Recall |
|---|---|
| L1 | \(L+\lambda\|w\|_1\) |
| L2 | \(L+\frac{\lambda}{2}\|w\|_2^2\) |
| Momentum | exponential moving average of gradients |
| Adam | first/second moments + bias correction |
| AdamW | decoupled weight decay |
| Early stopping | checkpoint selected by validation metric |
| BatchNorm | normalize using batch stats, then \(\gamma,\beta\) |
| Vanishing | gradients shrink through deep/recurrent chain |
| Exploding | gradients grow; monitor norm and finite values |
| Clipping | cap gradient norm, not repair all instability |

# MODULE 5 - PyTorch: from arrays to a training system

PyTorch provides tensors, automatic differentiation, neural-network modules, optimizers and data-loading abstractions. The objective here is not to memorize API calls; it is to understand the training loop well enough to write, inspect and debug it. The companion script `examples/03_pytorch_training.py` rebuilds a small classification experiment.

## 5.1 Tensor, dtype, shape and device

A PyTorch tensor is a typed multidimensional array. It has a shape, dtype, device, stride and (when participating in autograd) gradient-history metadata.

| Property | Example | Why it matters |
|---|---|---|
| Shape | `(B, D)` | operations must have compatible dimensions |
| dtype | `torch.float32`, `torch.int64` | model values and class-index targets need appropriate types |
| Device | `cpu`, `cuda:0` | parameters and inputs used together must be on compatible devices |
| `requires_grad` | `True` / `False` | marks tensors whose operations are tracked for autograd |
| stride | memory step between dimensions | affects view/reshape/contiguous behavior |

A common classification convention: feature tensors are floating-point `(B,D)`; class-index targets are integer `(B,)` with dtype `torch.int64`; model logits are floating-point `(B,C)`. `CrossEntropyLoss` expects class indices for the standard classification form, or valid class-probability/soft-label targets in supported modes--do not accidentally send one-hot float targets while assuming the class-index path.

```python
# NOT EXECUTED as an isolated snippet; see examples/03_pytorch_training.py.
import torch
x = torch.randn(32, 10, dtype=torch.float32)
y = torch.randint(0, 3, (32,), dtype=torch.int64)
model_device = torch.device("cuda" if torch.cuda.is_available() else "cpu")
x, y = x.to(model_device), y.to(model_device)
```

## 5.2 Autograd: computation graph and gradients

When operations involve tensors that require gradients, PyTorch records a dynamic computation graph. Calling `loss.backward()` traverses the graph in reverse and accumulates derivatives into leaf tensors' `.grad` fields.

For scalar loss \(L\), autograd applies the chain rule to calculate \(\partial L/\partial\theta\) for tracked parameters. It does not choose the optimizer or update parameters by itself. The optimizer update is a separate step.

**Critical lifecycle:**

1. Clear old gradients (`optimizer.zero_grad(...)`).
2. Compute model output (`logits = model(x)`).
3. Compute scalar loss.
4. Backpropagate (`loss.backward()`).
5. Update parameters (`optimizer.step()`).

Gradients accumulate by default. Forgetting `zero_grad` means the next backward pass adds to previous gradients, changing the intended update.

## 5.3 `nn.Module`, logits and a complete training loop

A class derived from `nn.Module` defines layers in `__init__` and the forward computation in `forward`. The module registers parameters and child modules so optimizers, device movement and `state_dict()` can find them.

```python
# NOT EXECUTED as an isolated snippet; complete training script is executed.
import torch
from torch import nn

class SmallMLP(nn.Module):
    def __init__(self, features: int, classes: int):
        super().__init__()
        self.layers = nn.Sequential(
            nn.Linear(features, 64), nn.ReLU(),
            nn.Linear(64, classes)
        )

    def forward(self, x):
        return self.layers(x)  # raw logits, no softmax here
```

For single-label multiclass classification, pass raw logits to `nn.CrossEntropyLoss`. It combines a numerically stable log-softmax and negative log-likelihood. Applying softmax first is redundant and produces the wrong input scale for this loss.

The full training loop in `examples/03_pytorch_training.py` uses `Dataset`, `DataLoader`, `nn.Module`, AdamW, validation tracking and one final test evaluation. The script also saves a checkpoint and reloads it to confirm equivalent inference output.

![A minimal PyTorch training/validation loop.](diagrams/pytorch_loop.pdf){ width=72% height=0.78\textheight }

## 5.4 Dataset and DataLoader

A `Dataset` defines how an item is retrieved from the underlying data. A `DataLoader` batches items and can shuffle, run data-loading workers and use a custom collation function.

| Object | Responsibility | Common mistake |
|---|---|---|
| Dataset | `__len__` and `__getitem__` / sample access | returning features and labels with inconsistent types |
| DataLoader | batching and iteration | forgetting to shuffle training data when appropriate |
| Sampler | controls index order/selection | using an ordinary random sampler when groups/time need special split semantics |
| Collate function | combines samples into a batch | trying to stack variable-length data without padding/packing |

Shuffle the training loader for ordinary i.i.d. classification. Validation/test loaders generally do not need shuffling. Do not randomly split time-series or grouped observations without considering temporal/group leakage.

## 5.5 GPU execution, evaluation mode and checkpointing

A simple device selection:

```python
# NOT EXECUTED as a standalone GPU test in this CPU-only build environment.
device = torch.device("cuda" if torch.cuda.is_available() else "cpu")
model = SmallMLP(10, 3).to(device)
x = x.to(device)
```

Moving a model to CUDA does not automatically move input batches. Move both. If a tensor is on CPU and parameters are on GPU, operations generally fail with a device mismatch. Avoid repeated CPU↔GPU copies inside a tight training loop; move batches at the loop boundary.

Use `model.train()` for training behaviour (e.g. dropout active, batch norm updates running statistics). Use `model.eval()` for evaluation/inference behaviour. `torch.no_grad()` disables gradient calculation in a context; `torch.inference_mode()` is a more restrictive inference context that can reduce additional autograd overhead. Neither replaces `model.eval()`; the mode and gradient-tracking context are separate controls.

**Checkpointing:** `state_dict()` stores parameter/buffer tensors. For resumable training, also save optimizer state, scheduler state, epoch, best validation metric, random states, configuration and class mapping. A weights-only checkpoint is sufficient for inference only if the model architecture and preprocessing contract are also known.

```python
# NOT EXECUTED as a standalone snippet; same pattern used by the script.
torch.save({
    "model_state": model.state_dict(),
    "optimizer_state": optimizer.state_dict(),
    "epoch": epoch,
    "config": config,
}, "checkpoint.pt")
```

**Executed output (PyTorch 2.10 CPU build):**

```text
torch=2.10.0+cpu device=cpu epochs=20
best_val_accuracy=0.9500 test_accuracy=0.9437
checkpoint=outputs/pytorch_moons/best_checkpoint.pt reload_max_abs_error=0.000e+00
Assertions: PASS
```

The synthetic two-moons data is a controlled demonstration of the training loop, not a generalization benchmark. CUDA was not tested in this build container.

## 5.6 Experiment tracking: TensorBoard and Weights & Biases

Tracking is more than plotting loss. A useful experiment record includes run ID, code version, dataset/version, split seed, model configuration, optimizer, schedule, metrics by epoch, hardware, duration and saved artefact references.

| TensorBoard | Weights & Biases (W&B) |
|---|---|
| local event files and dashboard | hosted or self-managed experiment platform |
| scalars, histograms, graphs, images | metrics, configs, artefacts, tables and reports |
| useful local debugging | convenient cross-run comparison/collaboration |
| logging via `SummaryWriter` | logging via `wandb.init()` / `wandb.log()` |

Minimal TensorBoard usage:

```python
# NOT EXECUTED: tensorboard package is not installed in the build environment.
from torch.utils.tensorboard import SummaryWriter
writer = SummaryWriter("runs/experiment-001")
writer.add_scalar("loss/train", train_loss, epoch)
writer.add_scalar("accuracy/validation", val_acc, epoch)
writer.close()
```

Record metrics and configs without uploading sensitive datasets, credentials or personal information. W&B use requires account/network setup and should follow organizational privacy policy.

### Module 5 checkpoint - five questions

1. Why does PyTorch accumulate gradients by default?
2. What is the correct input to `CrossEntropyLoss` for ordinary multiclass classification?
3. What is the difference between `model.eval()` and `torch.no_grad()`?
4. Why must both model and input tensors be moved to the chosen device?
5. What should a resumable checkpoint contain beyond model weights?

**Answers:** multiple backward contributions may be intended, so clearing is explicit; raw logits plus integer class-index labels; eval changes module behaviour, no-grad disables gradient tracking; device mismatch prevents tensor operations; optimizer/scheduler state, epoch, config, RNG and preprocessing/class mapping as needed.

| Module 5 cheat sheet | Recall |
|---|---|
| `nn.Module` | register layers and define `forward` |
| Autograd | dynamic graph + reverse chain rule |
| Training order | zero → forward → loss → backward → step |
| Multiclass CE | raw logits + integer class indices |
| Dataset | retrieve one sample |
| DataLoader | batch, shuffle and iterate |
| GPU | move model and each batch to same device |
| Training mode | `model.train()` |
| Evaluation mode | `model.eval()` |
| Inference | `torch.inference_mode()` / `no_grad()` |
| Checkpoint | model + optimizer + training state/config |


# MODULE 6 - Convolutional neural networks

A fully connected layer can classify images, but it does not encode the spatial structure of an image. A convolutional neural network (CNN) uses local filters that slide across spatial dimensions. The same filter weights are reused at many locations, giving a CNN local connectivity and parameter sharing.

## 6.1 Convolution, channels, stride, padding and dilation

A grayscale image can be represented as \((H,W)\). A batch of grayscale images is normally \((B,1,H,W)\) in PyTorch's channel-first convention. RGB images use 3 channels: \((B,3,H,W)\).

A convolutional layer contains a bank of learnable filters. Each filter spans the input-channel dimension and a spatial kernel. At each position it forms a weighted sum plus bias. The result is one output feature map; many filters produce many output channels.

In common deep-learning libraries, the operation called convolution is technically cross-correlation (the kernel is not flipped). The learned parameters can represent edge, texture and higher-level patterns; filters are not manually assigned edge detectors.

For one spatial dimension, the output size is

\[
H_{out}=\left\lfloor\frac{H_{in}+2p-d(k-1)-1}{s}+1\right\rfloor,
\]

where \(p\) is padding, \(d\) dilation, \(k\) kernel size and \(s\) stride. Apply the same formula independently to width.

**Worked shape calculation:** input \((B,3,32,32)\); 16 filters; kernel 3; stride 1; padding 1; dilation 1. Then

\[
H_{out}=\lfloor(32+2-2-1)/1+1\rfloor=32.
\]

Output is \((B,16,32,32)\). If stride becomes 2 with the same padding, output becomes \((B,16,16,16)\).

| Parameter | Effect | Trade-off |
|---|---|---|
| Kernel size | spatial neighborhood per filter | larger receptive field, more weights/compute |
| Stride | step between filter locations | reduces spatial resolution and compute |
| Padding | values added around borders | controls edge coverage and output shape |
| Dilation | spacing between kernel taps | enlarges receptive field without increasing kernel parameter count |
| Input channels | depth the filter spans | RGB has 3; intermediate features have learned channels |
| Output channels | number of learned filters | more feature maps and parameters |

**Parameter count:** for `Conv2d(C_in, C_out, kH, kW)` with bias,

\[
C_{out}(C_{in}k_Hk_W+1).
\]

The bias is one per output channel. If bias is disabled, omit the `+1`.

## 6.2 Pooling, flattening and shape tracing

**Max pooling** keeps the maximum value in each local window. **Average pooling** averages the local values. Pooling is a fixed downsampling operation; it has no trainable kernel weights. Strided convolution can also downsample while learning the downsampling filters.

A typical sequence for a CIFAR-sized RGB batch might be:

| Operation | Output shape | Explanation |
|---|---:|---|
| Input | `(B,3,32,32)` | RGB images |
| Conv 3×3, 32 filters, p=1 | `(B,32,32,32)` | spatial size preserved |
| MaxPool 2×2 | `(B,32,16,16)` | halve H and W |
| Conv 3×3, 64 filters, p=1 | `(B,64,16,16)` | more feature channels |
| MaxPool 2×2 | `(B,64,8,8)` | downsample again |
| AdaptiveAvgPool `(1,1)` | `(B,64,1,1)` | one pooled value per channel |
| Flatten | `(B,64)` | dense feature vector |
| Linear to 10 classes | `(B,10)` | class logits |

`torch.flatten(x, 1)` preserves the batch dimension and flattens all later dimensions. A frequent bug is flattening from dimension 0, which mixes examples into one vector.

![CNN feature extraction and classification flow.](diagrams/cnn_flow.pdf){ width=92% }

The script `examples/04_cnn_digits.py` prints intermediate shapes and trains on the bundled 8×8 digits dataset. Its output shape trace is from an actual run; it is not a CIFAR-10 run.

**Executed output (PyTorch 2.10.0 CPU build):**

```text
device=cpu samples=1797 train=1437 test=360
shape_trace=[(2, 1, 8, 8), (2, 16, 8, 8), (2, 16, 4, 4), (2, 10)]
final_test_accuracy=0.9639 epochs=24
Assertions: PASS
```

This is the scikit-learn 8×8 digits dataset, not CIFAR-10; it verifies the CNN tensor path and training script without a large image download.

## 6.3 LeNet, VGG and ResNet design patterns

**LeNet-5** is an early CNN for digit recognition. It combines convolution, subsampling/pooling and fully connected layers. Its importance is architectural: local filters learn spatial features; deeper layers combine them into more useful patterns.

**VGG** uses repeated small 3×3 convolutions and pooling stages. Stacking several small kernels can provide a larger effective receptive field while introducing nonlinear transformations between layers. The original VGG configurations are computationally heavy by modern compact-model standards.

**ResNet** introduces identity or projection skip connections. A residual block learns a correction to an input representation:

\[
y=F(x;W)+x
\]

when input and output shapes match. If dimensions differ, a projection such as \(W_sx\) is used. The skip path gives gradients a shorter route through depth and made very deep CNNs easier to optimize. It does not mean the network can never overfit or suffer from optimization issues.

| Family | Core pattern | Useful lesson |
|---|---|---|
| LeNet | conv → pool → dense | spatial feature extraction |
| VGG | repeated small convolutions | depth and hierarchical receptive fields |
| ResNet | residual/skip connections | learn residual mappings and improve gradient flow |

## 6.4 Transfer learning and fine-tuning

Transfer learning starts from weights learned on a source task/dataset and adapts them to a target task. It is useful when target data is limited or training a large model from scratch is expensive.

**Feature extraction:** load a pretrained backbone, freeze its parameters, replace the classification head, and train the new head. **Fine-tuning:** unfreeze some or all backbone layers and train with a smaller learning rate, often with a larger rate for the new head.

```python
# NOT EXECUTED: pretrained weight download and model initialization require network/cache.
from torchvision.models import resnet18, ResNet18_Weights
from torch import nn

weights = ResNet18_Weights.DEFAULT
model = resnet18(weights=weights)
for parameter in model.parameters():
    parameter.requires_grad = False
model.fc = nn.Linear(model.fc.in_features, num_classes)

# Train only the new head first.
optimizer = torch.optim.AdamW(model.fc.parameters(), lr=1e-3)

# Later, unfreeze the final residual stage and use a smaller learning rate.
for parameter in model.layer4.parameters():
    parameter.requires_grad = True
optimizer = torch.optim.AdamW([
    {"params": model.layer4.parameters(), "lr": 1e-4},
    {"params": model.fc.parameters(), "lr": 5e-4},
], weight_decay=1e-4)
```

**Input preprocessing is part of the model contract.** Use the normalization and resize/crop convention expected by the pretrained weights. Incompatible normalization can degrade results even when the model code is correct. Keep a class-index map with the checkpoint.

## 6.5 CIFAR-10 / custom image-classifier project

CIFAR-10 contains 60,000 colour 32×32 images across 10 classes, conventionally partitioned into 50,000 training and 10,000 test examples. It is small enough for learning but still exposes image classification issues such as augmentation, class-wise error and generalization.

The full companion template is `examples/11_cifar10_image_classifier.py`. It defines a convolutional classifier, uses train-only random crop/horizontal flip augmentation, normalizes channels, creates a validation subset from training data, selects a best validation checkpoint and evaluates the official test split once. It requires downloading/caching the dataset and was **NOT EXECUTED** in the build environment. A data loader alone is not evidence that a CIFAR model has been trained.

**Run after network/data access is available:**

```bash
# NOT EXECUTED: requires CIFAR-10 download or an existing torchvision cache.
python examples/11_cifar10_image_classifier.py --download --epochs 12
```

For a custom dataset, use one directory per class with a manifest and stable split. Watch for near-duplicate images or multiple images of one person/object leaking across train and test. If deployment images are captured under different lighting/camera conditions, create a test set representing that distribution.

**Image-project acceptance criteria:** record classes and counts; inspect sample images; define normalization and augmentation; trace tensor shapes; verify logits `(B, number_of_classes)`; track train and validation curves; select a best validation checkpoint; report test accuracy plus per-class precision/recall and confusion matrix; display misclassified images with true/predicted labels.

### Module 6 checkpoint - five questions

1. Why do CNN filters use parameter sharing?
2. Compute the output size of a 32-pixel input with kernel 3, stride 2, padding 1 and dilation 1.
3. What is the purpose of pooling or strided convolution?
4. What does a residual block add to its learned transformation?
5. What must be changed when a pretrained classifier is adapted to a new class count?

**Answers:** the same local pattern can occur at different positions, reducing parameter count and encoding translation-related structure; 16; reduce spatial resolution/receptive field while retaining useful features; identity (or projected) input; replace the classification head and match preprocessing, then train/fine-tune selected layers.

| Module 6 cheat sheet | Recall |
|---|---|
| CNN input | `(B,C,H,W)` |
| Output size | \(\lfloor(H+2p-d(k-1)-1)/s+1\rfloor\) |
| Conv params | \(C_{out}(C_{in}k_Hk_W+1)\) with bias |
| Pooling | fixed spatial downsampling |
| Flatten | preserve B: `flatten(x, 1)` |
| LeNet | early conv/pooling/dense design |
| VGG | repeated small 3×3 conv blocks |
| ResNet | \(F(x)+x\) skip path |
| Feature extraction | freeze backbone; train new head |
| Fine-tune | unfreeze selected layers with smaller LR |

# MODULE 7 - Sequence models, attention and Transformers

Images have spatial neighborhoods; sequences have order. A sequence model must use information from earlier positions to interpret later positions. This module moves from recurrent networks to attention and a small decoder-only character language model.

## 7.1 Sequence data, tokenization and embeddings

A sequence is an ordered list of tokens. Tokens may be characters, subword units, words, events or sensor readings. **Tokenization** maps raw input into token IDs; **detokenization** maps IDs back into a displayable representation.

A vocabulary assigns an integer ID to each token. A sequence of token IDs with length T is an integer tensor `(B,T)` for a batch. An embedding table has shape `(V,E)`, where V is vocabulary size and E is embedding dimension. Looking up token IDs yields `(B,T,E)`.

Embeddings are learned dense vectors. Similar contexts can lead to useful geometric relationships, but an embedding coordinate does not have a fixed human-readable meaning. Tokenization choices affect sequence length, vocabulary, rare-word handling and the model's ability to represent characters/code/multilingual text.

## 7.2 Recurrent neural networks

An RNN processes one time step at a time. A simple recurrent cell can be written:

\[
h_t=\tanh(W_{xh}x_t+W_{hh}h_{t-1}+b_h),
\]

\[
y_t=W_{hy}h_t+b_y.
\]

The hidden state \(h_t\) is a learned summary of the current input and previous state. The same weights are reused at each sequence position. Unrolling the recurrence reveals a chain of repeated cells:

![An RNN unrolled across time steps.](diagrams/rnn_unrolled.pdf){ width=92% }

Training uses **backpropagation through time (BPTT)**: unroll the recurrence over a finite sequence, calculate the loss and propagate derivatives backward through time. The repeated multiplication by recurrent Jacobians can lead to vanishing or exploding gradients, particularly over long dependencies.

## 7.3 LSTM and GRU: gated memory

An LSTM introduces a cell state and gates that control information flow. With input \(x_t\) and prior hidden state \(h_{t-1}\):

\[
i_t=\sigma(W_i[x_t,h_{t-1}]+b_i),\quad
f_t=\sigma(W_f[x_t,h_{t-1}]+b_f),
\]
\[
o_t=\sigma(W_o[x_t,h_{t-1}]+b_o),\quad
\tilde c_t=\tanh(W_c[x_t,h_{t-1}]+b_c),
\]
\[
c_t=f_t\odot c_{t-1}+i_t\odot\tilde c_t,\qquad
h_t=o_t\odot\tanh(c_t).
\]

The forget gate chooses what old cell-state content to retain; the input gate controls candidate information written into the cell; the output gate controls the exposed hidden state.

![An LSTM cell and its gated cell-state path.](diagrams/lstm_cell.pdf){ width=94% }

A GRU combines gating into an update gate and reset gate and does not maintain a separate cell state. It is often simpler and can be competitive with an LSTM. Neither cell type guarantees that arbitrarily long information will be retained.

| Model | State | Main idea |
|---|---|---|
| Vanilla RNN | hidden state | simple recurrent update |
| LSTM | hidden + cell state | input/forget/output gates control memory |
| GRU | hidden state | reset/update gates simplify gated recurrence |

## 7.4 Attention and scaled dot-product self-attention

Attention allows a token to form a weighted combination of value vectors from other positions. It uses **queries** (what this token is looking for), **keys** (what each position offers for matching) and **values** (the content to aggregate). These are learned linear projections of the input representations.

For query matrix Q, key matrix K and value matrix V:

\[
\operatorname{Attention}(Q,K,V)=\text{softmax}\left(\frac{QK^T}{\sqrt{d_k}}+M\right)V.
\]

The dot products measure query-key compatibility. Dividing by \(\sqrt{d_k}\) controls the scale of scores as the key dimension grows, helping avoid softmax saturation. M is an optional mask; masked positions receive a large negative score before softmax.

### Shape trace

For batch B, sequence length T, embedding size E and head dimension \(d_k\):

| Tensor | Shape | Meaning |
|---|---:|---|
| Input X | `(B,T,E)` | token representations |
| Q, K, V | `(B,T,d_k)` for one head | projected token features |
| \(QK^T\) | `(B,T,T)` | query-to-key score for each token pair |
| attention weights | `(B,T,T)` | normalized over key positions |
| weighted values | `(B,T,d_k)` | context representation per query position |

Self-attention uses Q, K and V projections from the same sequence representation. Cross-attention uses queries from one sequence and keys/values from another.

## 7.5 Multi-head attention, causal masks and positional information

Multi-head attention runs several attention heads in parallel, each with its own learned projection. The head outputs are concatenated and projected back to the model dimension. Different heads can learn different relationships, although no head is guaranteed to specialize in a human-interpretable role.

A **causal mask** prevents a position from attending to future positions. For autoregressive next-token prediction, position t may use tokens at positions ≤ t, but not tokens at t+1 or later. A **padding mask** instead prevents attention to padding tokens. These masks solve different problems.

![Causal self-attention mask: past/current positions allowed, future positions blocked.](figures/causal_attention_mask.pdf){ width=72% }

Transformers do not inherently know the sequence order from a plain self-attention set operation. Positional information is added to token representations or injected into attention. Sinusoidal positional encoding uses fixed sine/cosine frequencies:

\[
PE(pos,2i)=\sin\left(pos/10000^{2i/E}\right),
\]
\[
PE(pos,2i+1)=\cos\left(pos/10000^{2i/E}\right).
\]

Learned position embeddings are another option; modern architectures may use rotary or other positional schemes. The correct choice depends on architecture and implementation.

## 7.6 Transformer block and decoder-only language model

A standard Transformer block combines multi-head attention, residual connections, normalization and a position-wise feed-forward network. A decoder-only language model uses causal self-attention so it predicts the next token from the preceding context.

![Transformer block: masked self-attention, residual/normalization and feed-forward path.](diagrams/transformer_block.pdf){ width=83% }

A common pre-normalization block is:

\[
u=x+\operatorname{MHA}(\operatorname{LN}(x)),
\qquad y=u+\operatorname{FFN}(\operatorname{LN}(u)).
\]

A feed-forward sublayer typically expands the embedding dimension, applies a nonlinearity and projects back. Residuals create a direct information/gradient path. Layer normalization stabilizes the scale of feature vectors within each token representation; it does not use batch statistics in the way BatchNorm does.

**Autoregressive language-model objective:** given a token sequence \(x_1,\dots,x_T\), predict each next token:

\[
L=-\sum_{t=1}^{T-1}\log p_\theta(x_{t+1}\mid x_{\le t}).
\]

During training, the input and targets are shifted by one token. A causal mask ensures the representation at position t cannot read future target tokens. During generation, the model samples or selects the next token, appends it, and repeats while respecting a context window.

## 7.7 Tiny character-level Transformer project

The companion `examples/05_tiny_transformer.py` implements a small decoder-only Transformer for a toy character corpus. It includes token/position embeddings, QKV projections, scaled causal self-attention, residual blocks, layer normalization, feed-forward layers, next-token training and sampling.

**Executed output:**

```text
step=000 train_loss=3.2024 val_loss=2.9884
step=100 train_loss=0.2134 val_loss=0.2493
step=200 train_loss=0.1200 val_loss=0.1362
step=300 train_loss=0.1060 val_loss=0.1226
input_shape=(32, 24) logits_shape=(32, 24, 22) vocab=22
sample: neural networks learn patterns from examples. attention mixes information. tokens are
Assertions: PASS
```

The output demonstrates that the tiny model learns statistical patterns in a repetitive synthetic corpus. The generated sample is not coherent general-purpose text and is not evidence of language understanding or GPT-level capability.

**Acceptance checks:** logits have shape `(B,T,V)`; the causal mask blocks future tokens; the loss is calculated between logits at positions `0..T-2` and targets `1..T-1`; training loss falls on the toy corpus; generation appends exactly one selected next token per step; a held-out text split is required before making generalization claims.

### Module 7 checkpoint - five questions

1. What information does the hidden state in a vanilla RNN carry?
2. What does the LSTM forget gate control?
3. Why divide attention scores by \(\sqrt{d_k}\)?
4. What does a causal mask prevent, and how is that different from a padding mask?
5. Why does a Transformer need positional information?

**Answers:** a learned summary of prior/current sequence input; retention of the previous cell state; keeps score scale controlled as key dimension increases; future-token access versus attention to padded positions; self-attention alone does not encode sequence order.

| Module 7 cheat sheet | Recall |
|---|---|
| RNN | \(h_t=f(x_t,h_{t-1})\) |
| BPTT | reverse-mode gradients through unrolled time steps |
| LSTM cell | forget + input + output gates and cell state |
| GRU | reset/update gates, no separate cell state |
| Embedding | token ID lookup in `(V,E)` table |
| Attention | \(softmax(QK^T/\sqrt{d_k}+M)V\) |
| Multi-head | parallel attention projections, concatenate and project |
| Causal mask | disallow future keys |
| Positional signal | communicate token order/position |
| LM loss | next-token cross-entropy on shifted targets |

\clearpage
# MODULE 8 - Modern ML: generative models, LLMs, RL and MLOps

This module is intentionally a map of the modern ecosystem, with a few small executable demonstrations. It does not attempt to train a large GAN, diffusion model or foundation model from scratch. The goal is to understand the objective, architecture and workflow well enough to read papers, select tools and build a small prototype safely.

## 8.1 Autoencoders and variational autoencoders

An **autoencoder** learns an encoder \(z=f_\phi(x)\) and decoder \(\hat x=g_\theta(z)\). The objective minimizes reconstruction error, such as squared error for normalized continuous data or a suitable likelihood loss for other data types. It can learn a compact representation, but a plain autoencoder does not necessarily make its latent space smooth or sampleable.

A **variational autoencoder (VAE)** treats the latent representation probabilistically. The encoder predicts parameters of a distribution, usually mean \(\mu_\phi(x)\) and log variance \(\log\sigma_\phi^2(x)\). It samples a latent vector and the decoder models the observation conditioned on that latent vector.

The evidence lower bound (ELBO) objective can be written as:

\[
\mathcal{L}_{VAE}=\mathbb{E}_{q_\phi(z\mid x)}[-\log p_\theta(x\mid z)]
+D_{KL}(q_\phi(z\mid x)\|p(z)).
\]

The first term is reconstruction negative log-likelihood; the second regularizes the approximate posterior toward a prior, commonly \(N(0,I)\). Minimizing this loss balances reconstruction fidelity and latent regularity.

**Reparameterization trick:** instead of sampling z in a way that blocks gradients, draw \(\epsilon\sim N(0,I)\), then set

\[
z=\mu+\sigma\odot\epsilon.
\]

Gradients can flow through \(\mu\) and \(\sigma\), while randomness is isolated in \(\epsilon\).

![Families of generative modelling approaches.](diagrams/generative_families.pdf){ width=94% }

The executed toy VAE in `examples/06_vae_toy.py` learns a two-dimensional Gaussian-mixture distribution. It uses a reconstruction term plus KL divergence and samples from the learned decoder.

```text
epoch=001 loss=3.5932
epoch=040 loss=0.5295
epoch=080 loss=0.4752
epoch=120 loss=0.4721
epoch=160 loss=0.4628
initial_batch_loss=3.8812 final_epoch_loss=0.4628
Assertions: PASS
```

![Toy 2-D VAE samples compared with the observed mixture.](figures/vae_samples.pdf){ width=92% }

This experiment validates tensor flow and objective reduction on an artificial 2-D dataset. It is not an image-generating VAE and should not be evaluated as one.

## 8.2 Generative adversarial networks

A GAN contains a **generator** \(G\), which maps latent noise z to synthetic data, and a **discriminator** \(D\), which estimates whether a sample is real or generated. The original minimax objective is:

\[
\min_G\max_D\;\mathbb{E}_{x\sim p_{data}}[\log D(x)]
+\mathbb{E}_{z\sim p_z}[\log(1-D(G(z)))].
\]

The discriminator learns to distinguish real from generated samples; the generator learns to produce samples that fool the discriminator. In practical training, the generator objective is often written in a non-saturating form to improve gradients when the discriminator becomes strong.

**Training outline:** sample real batch; generate fake batch; update discriminator using real/fake labels; generate a fresh fake batch; update generator through discriminator's score while freezing discriminator parameters for that step. Alternating updates create a coupled optimization problem.

**Common failure modes:** mode collapse (many latent inputs map to similar outputs), unstable oscillation, discriminator overpowering generator, poor diversity and sensitivity to hyperparameters. Monitor sample grids, diversity and training dynamics; a single scalar loss is not enough to diagnose sample quality.

## 8.3 Diffusion model basics

Diffusion models define a gradual forward noising process and learn a reverse denoising process. In a common variance-preserving formulation, the noisy sample at step t can be expressed directly as:

\[
x_t=\sqrt{\bar\alpha_t}x_0+\sqrt{1-\bar\alpha_t}\epsilon,
\qquad \epsilon\sim N(0,I),
\]

where \(\alpha_t=1-\beta_t\) and \(\bar\alpha_t=\prod_{s=1}^{t}\alpha_s\). As t increases, signal contribution is reduced and noise contribution increases.

A neural network (often a U-Net or Transformer variant depending on model design) is trained to predict noise or another parameterization of the reverse process, conditioned on the time step and possibly text/image conditioning. At sampling time, start from noise and iteratively apply a reverse update to produce a sample.

| Concept | Role |
|---|---|
| Noise schedule \(\beta_t\) | controls how much noise is added at each step |
| Forward noising | known fixed distribution from data to noise |
| Denoiser | predicts noise/score or parameterization needed for reverse step |
| Reverse sampling | iteratively removes noise conditioned on the learned model |
| Conditioning | optional class/text/image signal controls generation |

Diffusion training is not “the network memorizes every noisy image”. It learns a denoising/score relationship across noise levels. The simplified formula above is one common parameterization; implementations differ in prediction target, schedule and sampler.

## 8.4 LLM pretraining, supervised fine-tuning and LoRA

A large language model (LLM) is commonly a Transformer-based model trained on token sequences. **Pretraining** learns general token-prediction structure from a large corpus. **Supervised fine-tuning (SFT)** further trains on examples of desired input/output behavior. Preference optimization or reinforcement-learning-based alignment can be additional stages, but pipelines differ by model and organization.

**Full fine-tuning** updates all or most model parameters. It can be expensive in compute, memory and checkpoint storage. **Parameter-efficient fine-tuning (PEFT)** updates a small set of additional/trainable parameters while keeping most base weights frozen.

**LoRA (Low-Rank Adaptation)** injects a trainable low-rank update into a frozen linear weight matrix:

\[
W'=W+\Delta W,\qquad \Delta W=\frac{\alpha}{r}BA,
\]

where \(A\in\mathbb{R}^{r\times d_{in}}\), \(B\in\mathbb{R}^{d_{out}\times r}\), rank r is much smaller than the original dimensions, and \(\alpha\) scales the update. The trainable parameter count is approximately \(r(d_{in}+d_{out})\), compared with \(d_{in}d_{out}\) for the full matrix.

For a 4096×4096 matrix and rank 8, a full update has 16,777,216 parameters; LoRA uses \(8(4096+4096)=65,536\) trainable parameters for that matrix pair, before accounting for any other layers or biases. This is a parameter-count example, not a measured memory/quality comparison.

The template `examples/09_lora_finetuning_template.py` uses Hugging Face Transformers + PEFT. It is **NOT EXECUTED** because those packages and a compatible licensed model checkpoint were unavailable. Target module names are architecture-dependent: inspect the model's modules rather than assuming every LLM uses `q_proj` and `v_proj`.

**Responsible fine-tuning checklist:** confirm model/data licences; inspect dataset provenance and sensitive data; split train/validation properly; define an evaluation set that tests target behavior; compare against the unmodified base model; record prompt formatting/tokenizer/config; evaluate regressions and unsafe behaviors; publish adapters with base-model requirements and licence information.

## 8.5 Reinforcement learning introduction

Reinforcement learning (RL) studies an agent interacting with an environment. The environment exposes a state, the agent chooses an action, receives a reward and transitions to a new state.

A Markov decision process (MDP) is commonly specified by states S, actions A, transition probabilities \(P(s'\mid s,a)\), reward function R and discount factor \(\gamma\). A policy \(\pi(a\mid s)\) describes action selection. The return is a discounted sum of future rewards:

\[
G_t=R_{t+1}+\gamma R_{t+2}+\gamma^2R_{t+3}+\cdots.
\]

The value function estimates expected return. The action-value function \(Q^\pi(s,a)\) estimates return after choosing action a in state s and then following policy \(\pi\). The optimal Bellman equation is:

\[
Q^*(s,a)=\mathbb{E}\left[r+\gamma\max_{a'}Q^*(s',a')\mid s,a\right].
\]

**Q-learning** is an off-policy tabular control method. Its update is:

\[
Q(s,a)\leftarrow Q(s,a)+\eta\left[r+\gamma\max_{a'}Q(s',a')-Q(s,a)\right].
\]

The bracketed expression is the temporal-difference (TD) error. Exploration (e.g. epsilon-greedy action selection) is needed so the agent does not only repeat its current best-known action.

![Reinforcement-learning interaction loop.](diagrams/rl_loop.pdf){ width=84% }

The executed grid-world example in `examples/07_qlearning_grid.py` uses tabular Q-learning with an epsilon schedule:

```text
greedy path: [(0, 0), (0, 1), (0, 2), (0, 3), (1, 3), (2, 3), (3, 3)]
reached_goal: True
Assertions: PASS
```

This is a deterministic toy environment with a small discrete state space. It does not demonstrate deep RL, stochastic transitions or transfer to a different environment.

## 8.6 MLOps: tracking, serving and model exchange

MLOps connects model development with reproducible deployment and monitoring. A useful lifecycle is:

![MLOps lifecycle from data and experiments through deployment and monitoring.](diagrams/mlops_lifecycle.pdf){ width=96% }

1. **Data/versioning:** record dataset version, provenance, schema and split strategy.
2. **Experiment tracking:** record code commit, parameters, environment, metrics and artefacts.
3. **Model validation:** test input schema, performance, robustness, latency and resource use.
4. **Packaging:** preserve preprocessing, class mapping, weights and dependency versions.
5. **Serving:** expose a stable interface with request validation and model loading.
6. **Monitoring:** observe errors, latency, input drift, performance where labels arrive, and operational health.
7. **Rollback:** retain a previous model version and a clear way to restore it.

**FastAPI demonstration:** `examples/08_fastapi_demo.py` creates a tiny scikit-learn pipeline and exposes `/health` and `/predict`. It tests the API using FastAPI's `TestClient`:

```text
GET /health: 200 | status=ok | model=toy-logistic-demo
POST /predict: 200 | class_id=0 | probabilities=[0.794, 0.206]
invalid input: 422
Assertions: PASS
```

This is a mechanics test, not a production server. In production, load a previously trained versioned artifact at startup rather than training during module import. Add authentication, rate limits, request-size bounds, structured logs, timeouts, health checks and model rollback. Protect sensitive features and prediction logs.

**ONNX:** Open Neural Network Exchange (ONNX) provides a graph representation used to exchange models between supported tools/runtimes. An exported graph must still be checked for operator coverage, dynamic-shape behavior, numerical agreement, preprocessing parity and target-runtime performance. Export success alone does not prove deployment correctness.

The template `examples/10_onnx_export_template.py` uses the modern PyTorch dynamo exporter shape with `dynamo=True`. It is **NOT EXECUTED** because `onnx`, `onnxscript` and `onnxruntime` were not installed. Install compatible versions, export a fixed test batch, compare PyTorch and ONNX Runtime logits within a chosen tolerance, then benchmark the target environment before using it.

| Tool | Role | Handbook status |
|---|---|---|
| TensorBoard | local metric/graph/image visualizations | API example supplied; package not installed |
| Weights & Biases | hosted/team experiment tracking | concept and logging reference; account not configured |
| FastAPI | HTTP inference interface | health/predict and validation tests executed |
| ONNX | model interchange/runtime deployment | export template supplied; not executed |
| PEFT/LoRA | parameter-efficient adaptation | template supplied; not executed |

### Module 8 checkpoint - five questions

1. What two terms balance the VAE objective?
2. What do the generator and discriminator optimize in a GAN?
3. What is being learned by the denoiser in a diffusion model?
4. How does LoRA reduce trainable parameter count for a large matrix?
5. What does the Q-learning TD error represent?

**Answers:** reconstruction negative log-likelihood and KL divergence to the prior; generator makes fake data difficult to distinguish, discriminator distinguishes real/fake; a noise/score or related reverse-process target conditioned on noisy sample/time; replace a full matrix update with low-rank factors; difference between current Q estimate and reward-plus-discounted next-state target.

| Module 8 cheat sheet | Recall |
|---|---|
| Autoencoder | encode → latent → reconstruct |
| VAE | reconstruction + KL regularization |
| Reparameterization | \(z=\mu+\sigma\odot\epsilon\) |
| GAN | generator vs discriminator minimax game |
| Diffusion | forward noising + learned reverse denoising |
| LLM pretraining | next-token objective over large sequence corpus |
| SFT | supervised adaptation to instruction/output examples |
| LoRA | \(\Delta W=(\alpha/r)BA\) |
| MDP | state, action, transition, reward, discount |
| Q-learning | TD target = reward + discounted max next Q |
| MLOps | version, validate, deploy, monitor, rollback |

# MODULE 9 - Capstones, portfolio and execution plan

A portfolio project is not just a notebook with a high score. It should demonstrate a reproducible problem definition, correct evaluation, an understandable model, error analysis and a usable artefact. Choose a project that you can finish and explain, rather than starting several large models at once.

## 9.1 Project ladder: four-to-five credible options

| Project | Main skills shown | Minimum credible deliverable | Stretch goal |
|---|---|---|---|
| Image classifier app | CNN, augmentation, transfer learning, serving | trained classifier, confusion matrix, API or UI | Grad-CAM/error explanations, ONNX inference |
| Tiny GPT / char language model | tokenization, causal attention, training loop, sampling | reproducible small decoder-only model and loss trace | tokenizer, validation corpus, sampling controls |
| Tabular Kaggle project | leakage-safe pipeline, validation, boosting, interpretation | CV, baseline, selected model, error analysis, submission | Titanic companion script; dataset run requires Kaggle CSVs |
| Game AI | MDP, reward design, Q-learning or policy methods | deterministic environment and learned policy | deep RL with evaluation over multiple seeds |
| ML inference service | packaging, model validation, FastAPI, monitoring | versioned model + tested API + documented input schema | containerization, ONNX Runtime, latency profiling |

The best first capstone is usually the tabular model-comparison project because it can be completed with modest hardware and forces disciplined evaluation. The image classifier is a strong second project because it demonstrates the CNN workflow visually.

## 9.2 Build each project as an engineering deliverable

Use this sequence:

1. **Problem definition:** state user, input, output, success metric and failure cost.
2. **Data audit:** inspect labels, missingness, duplicates, group/time structure, leakage and licence.
3. **Baseline:** implement the simplest reasonable baseline before a complex model.
4. **Evaluation design:** choose split/CV before tuning; reserve an untouched final test set.
5. **Model iteration:** change one meaningful factor at a time and log configuration/seed.
6. **Error analysis:** show confusion matrix, per-class errors, calibration/threshold trade-off or sample failures.
7. **Packaging:** save model, preprocessing, label map, dependency lock and inference interface.
8. **Reproduction:** another person should be able to follow setup and run commands.
9. **Communication:** README, diagrams, metric table, limitations and demo.

## 9.3 Kaggle workflow and competition hygiene

A competition score is meaningful only when local validation approximates the competition test distribution. Read the competition metric and rules before engineering features.

- Create a local development/validation split that matches the task: stratified for ordinary classification, group-aware for grouped observations, time-aware for forecasting.
- Fit all preprocessing within a pipeline or training fold. Do not use the competition test labels (which are not provided) or fit transforms using hidden/test-distribution information unless the rules explicitly permit transductive use.
- Compare simple baseline, linear/tree model and a stronger boosted model.
- Use cross-validation to estimate variation, not merely one lucky split.
- Tune against validation/CV only; make the final submission after decisions are stable.
- Keep private leaderboard scores distinct from public leaderboard feedback. Repeatedly tuning to a public leaderboard can overfit it.
- Read data and submission rules; avoid external labels or prohibited datasets.

**Competition report table:** problem and metric; train/test dimensions; split policy; baseline score; CV mean/std; selected features/model; best validation score; final public score (if available); known leakage checks; error analysis; limitations.

## 9.4 GitHub repository structure

A compact structure is:

```text
project-name/
|-- README.md
|-- pyproject.toml              # or requirements lock
|-- configs/
|   `-- baseline.yaml
|-- data/                       # document retrieval; do not commit restricted data
|-- notebooks/
|   `-- exploration.ipynb
|-- src/project_name/
|   |-- data.py
|   |-- model.py
|   |-- train.py
|   |-- evaluate.py
|   `-- predict.py
|-- tests/
|   |-- test_shapes.py
|   `-- test_preprocessing.py
|-- artifacts/                  # small permitted artefacts or instructions to retrieve them
|-- reports/
|   |-- metrics.json
|   `-- figures/
`-- .gitignore
```

Never commit API keys, private user data, restricted datasets or multi-gigabyte raw data. Record data download instructions, checksums/licences where possible and the exact preprocessing steps. Large model checkpoints can use release assets or an appropriate artifact store; document the source and licence.

### README template

```markdown
# Project name

## Problem
Who needs this, what goes in, and what comes out?

## Dataset and licence
Source, version, size, label definition, known limitations.

## Method
Baseline, model, preprocessing, split and metric.

## Results
Validation/CV table, final test result, confusion matrix and failure examples.

## Reproduce
Environment setup, data command, train command, evaluate command, predict command.

## Demo
Screenshot, API request/response or short recording.

## Limitations and next steps
Where it fails, deployment assumptions and responsible-use notes.
```

## 9.5 Definition of done and project review rubric

| Criterion | Weak | Credible | Strong |
|---|---|---|---|
| Problem/data | unclear labels or data provenance | documented task, source and split | data audit, edge cases and licence considered |
| Evaluation | single unvalidated score | correct validation and held-out test | uncertainty, per-class errors and leakage audit |
| Implementation | code only runs in one notebook state | clean scripts/config and tests | modular CLI/API with reproducible experiment metadata |
| Model reasoning | architecture chosen by trend | baseline and justified model selection | ablation, error analysis and limitations |
| Delivery | screenshot only | README and reproducible command | demo, model/version artefacts and documented deployment |

A project should not be called complete until a clean environment can install dependencies, obtain data, execute the documented command and reproduce a result within an appropriate tolerance.

## 9.6 Suggested progression for this learner

A practical order that respects the stated starting point:

1. Finish the classical classification/evaluation module and retain the comparison report.
2. Build and understand the NumPy MLP, including gradient checking.
3. Port the same model to PyTorch and compare loss/metrics on the same split.
4. Train a small CNN, then move to CIFAR-10 only after the end-to-end image pipeline is understood.
5. Implement self-attention and a tiny character model; use the output as a learning artefact, not a quality language model.
6. Complete one modern workflow prototype (VAE or Q-learning + FastAPI) before attempting LoRA fine-tuning.
7. Choose one capstone and polish it to reproducible portfolio quality.

The estimated roadmap time is 105-150 hours in the planning table. This is an estimate; actual pace depends on debugging time, dataset access and how much mathematics you want to derive independently.

### Module 9 checkpoint - five questions

1. Why does a project need an untouched test set after model selection?
2. When should a group-aware or time-aware split be used instead of random stratification?
3. What must be saved with model weights so predictions can be reproduced?
4. Why can repeated leaderboard tuning overfit a public leaderboard?
5. What makes a portfolio project more credible than a single high metric?

**Answers:** to estimate generalization after choices are finished; when related samples or temporal ordering would leak information across random partitions; preprocessing, label mapping, architecture/config and versioned dependencies; public feedback becomes an adaptive validation signal; reproducible code/data procedure, correct evaluation, error analysis, limitations and a usable demo.

| Module 9 cheat sheet | Deliverable |
|---|---|
| Problem statement | input, output, user, metric, failure cost |
| Data audit | provenance, duplicates, labels, leakage, licence |
| Baseline | simplest defensible comparison |
| Validation | split strategy aligned to data generation |
| Model selection | development data only |
| Final test | untouched until decisions are fixed |
| Error analysis | per-class and representative failure examples |
| Reproducibility | versions, seeds, command, config, artifacts |
| Portfolio | README, metrics, demo, limitations |

\clearpage
# REFERENCE - Debugging, glossary and further study

## Common neural-network and ML failures

| Symptom | Likely causes | First checks |
|---|---|---|
| Loss does not decrease | wrong labels, broken gradient, learning rate, output/target mismatch | overfit 8-32 samples; check one batch and gradient norms |
| Loss becomes NaN/Inf | overflow, invalid input, unstable log, excessive update | check `isfinite`, stable logits loss, lower LR, clipping if appropriate |
| Training accuracy high, validation low | overfit, leakage, distribution shift, split bug | inspect split groups/time, curves, duplicates and preprocessing |
| Accuracy stuck at chance | wrong class mapping, bad last-layer size, detached graph | inspect logits/targets and predictions on one batch |
| Predictions collapse to one class | imbalance, label bug, threshold issue, optimization | class counts, confusion matrix, weighted loss/threshold only after diagnosis |
| Tensor shape mismatch | incorrect axis, flatten dimension, target shape | print shape at every boundary; write expected shape beside each operation |
| CPU/CUDA device mismatch | parameters and batch on different devices | inspect `.device` on model parameters and all batch tensors |
| CUDA out of memory | batch/model/intermediate too large | reduce batch/resolution, use mixed precision after correctness, inspect retained graphs |
| Model trains but reload differs | architecture/preprocessing mismatch, state not loaded | verify config, state_dict key match, `eval()` and deterministic test batch |
| Validation looks suspiciously perfect | leakage, duplicate samples, test-time fitting | audit split and every preprocessing fit/transform boundary |
| CNN overfits quickly | too little image data, weak augmentation, excessive capacity | inspect image duplicates, augmentations, regularization and validation curve |
| Transformer learns nothing | target shift off by one, mask orientation wrong, padding issue | hand-check a 4-token example; inspect causal mask and logits/target shapes |
| VAE outputs one average-like sample | posterior collapse, KL/reconstruction balance, decoder capacity | plot latent means/variance, track KL and reconstruction separately |
| GAN samples collapse | discriminator/generator imbalance, unstable objective | inspect diversity grid, update balance and loss formulation |
| API returns wrong class order | label map not bundled with checkpoint | version and load the exact class-to-index mapping |

## Glossary

| Term | Meaning |
|---|---|
| Activation | nonlinear mapping applied to a layer's pre-activation |
| Autograd | automatic differentiation engine that records and differentiates tensor operations |
| Batch | subset of examples processed in one forward/backward update |
| BatchNorm | activation normalization using batch statistics during training |
| Backpropagation | reverse-mode chain-rule calculation of parameter gradients |
| Bias | additive trainable parameter of an affine layer; distinct from statistical bias |
| Causal mask | attention constraint preventing a token from reading future tokens |
| Checkpoint | saved model/training state for restoration or inference |
| Cross-entropy | negative log-likelihood for categorical targets |
| Data leakage | information unavailable at deployment improperly influences training/evaluation |
| Embedding | learned dense representation indexed by token/item ID |
| Epoch | one full pass over the training examples (subject to sampling strategy) |
| Feature | input variable used by a model |
| Fine-tuning | further training of a pretrained model on target data/task |
| Gradient | vector of partial derivatives of a scalar objective |
| Hyperparameter | training/model setting not directly learned as a model parameter |
| Inference | using a trained model to produce predictions |
| Logit | unnormalized model score before probability normalization |
| Loss | scalar objective optimized during training |
| MLP | feed-forward multilayer perceptron |
| Parameter | trainable model value such as a weight or bias |
| Regularization | method discouraging undesirable complexity/solutions |
| Residual connection | skip path that adds an earlier representation to a transformed one |
| Tensor | multidimensional array with dtype/device/shape and optional gradient metadata |
| Token | vocabulary unit processed by a sequence model |
| Validation set | development data used to select models/hyperparameters |

## Further study resources

| Area | Primary / maintained resource | Use |
|---|---|---|
| Python environment | Python 3.13 `venv` documentation [R1] | isolated environments |
| NumPy | NumPy documentation [R3] | arrays, broadcasting, random generators |
| scikit-learn | User Guide 1.8 [R4] | pipelines, metrics, model selection and pitfalls |
| XGBoost | Python package/API documentation [R5] | gradient-boosted trees |
| PyTorch installation | Official Start Locally selector [R2] | choose compatible CPU/CUDA/ROCm build |
| PyTorch fundamentals | Tutorials and API docs [R6] | tensors, autograd, modules and optimizers |
| PyTorch ROCm semantics | HIP semantics in PyTorch [R21] | device namespace and backend identification |
| Backpropagation | Rumelhart, Hinton and Williams (1986) [R7] | foundational back-propagating errors paper |
| CNN architectures | LeCun et al. (1998) [R8]; Simonyan & Zisserman (2014) [R9]; He et al. (2016) [R10] | LeNet, VGG and residual learning |
| LSTM | Hochreiter & Schmidhuber (1997) [R11] | long short-term memory |
| Attention | Vaswani et al. (2017) [R12] | Transformer architecture |
| VAE | Kingma & Welling (2014) [R13] | variational inference with autoencoders |
| GAN | Goodfellow et al. (2014) [R14] | adversarial generative modelling |
| Diffusion | Ho, Jain & Abbeel (2020) [R15] | denoising diffusion probabilistic models |
| LoRA | Hu et al. (2021) [R16] | low-rank adaptation |
| PEFT | Hugging Face PEFT documentation [R17] | current adapter implementation |
| FastAPI | Official testing/tutorial documentation [R18] | inference APIs and tests |
| ONNX | PyTorch ONNX export docs [R19] | model export and validation |
| Tabular project | Kaggle, *Titanic - Machine Learning from Disaster* [R20] | official data files, target and submission schema |

## References

\begingroup
\small
\setlength{\parskip}{1pt}
\setlist[itemize]{itemsep=0pt,topsep=1pt,parsep=0pt,partopsep=0pt}
\sloppy

\begingroup
\footnotesize
\setlength{\parskip}{0.5pt}
\setlength{\itemsep}{-1pt}

- [R1] Python Software Foundation, *Python 3.13: venv: Creation of virtual environments*. [Python venv docs](https://docs.python.org/3.13/library/venv.html)
- [R2] PyTorch, *Start Locally: Install PyTorch*. [PyTorch installer](https://pytorch.org/get-started/locally/)
- [R3] NumPy, *NumPy 2.3 documentation: absolute beginners, broadcasting and random sampling*. [NumPy documentation](https://numpy.org/doc/2.3/user/absolute_beginners.html)
- [R4] scikit-learn, *User Guide 1.8*. [scikit-learn 1.8 User Guide](https://scikit-learn.org/1.8/user_guide.html)
- [R5] XGBoost, *Python API Reference*. [XGBoost API](https://xgboost.readthedocs.io/en/stable/python/python_api.html)
- [R6] PyTorch, *Learning the Basics: Optimization and Training*. [PyTorch optimization tutorial](https://docs.pytorch.org/tutorials/beginner/basics/optimization_tutorial.html)
- [R7] David E. Rumelhart, Geoffrey E. Hinton and Ronald J. Williams, “Learning representations by back-propagating errors,” *Nature* 323, 533-536 (1986). [DOI](https://doi.org/10.1038/323533a0)
- [R8] Yann LeCun, Léon Bottou, Yoshua Bengio and Patrick Haffner, “Gradient-Based Learning Applied to Document Recognition,” *Proceedings of the IEEE* 86(11), 2278-2324 (1998). [DOI](https://doi.org/10.1109/5.726791)
- [R9] Karen Simonyan and Andrew Zisserman, “Very Deep Convolutional Networks for Large-Scale Image Recognition” (2014). [arXiv:1409.1556](https://arxiv.org/abs/1409.1556)
- [R10] Kaiming He, Xiangyu Zhang, Shaoqing Ren and Jian Sun, “Deep Residual Learning for Image Recognition” (2015/2016). [arXiv:1512.03385](https://arxiv.org/abs/1512.03385)
- [R11] Sepp Hochreiter and Jürgen Schmidhuber, “Long Short-Term Memory,” *Neural Computation* 9(8), 1735-1780 (1997). [DOI](https://doi.org/10.1162/neco.1997.9.8.1735)
- [R12] Ashish Vaswani et al., “Attention Is All You Need” (2017). [arXiv:1706.03762](https://arxiv.org/abs/1706.03762)
- [R13] Diederik P. Kingma and Max Welling, “Auto-Encoding Variational Bayes” (2013/2014). [arXiv:1312.6114](https://arxiv.org/abs/1312.6114)
- [R14] Ian Goodfellow et al., “Generative Adversarial Nets” (2014). [arXiv:1406.2661](https://arxiv.org/abs/1406.2661)
- [R15] Jonathan Ho, Ajay Jain and Pieter Abbeel, “Denoising Diffusion Probabilistic Models” (2020). [arXiv:2006.11239](https://arxiv.org/abs/2006.11239)
- [R16] Edward J. Hu et al., “LoRA: Low-Rank Adaptation of Large Language Models” (2021). [arXiv:2106.09685](https://arxiv.org/abs/2106.09685)
- [R17] Hugging Face, *PEFT documentation: LoRA quicktour*. [PEFT LoRA quicktour](https://huggingface.co/docs/peft/main/quicktour)
- [R18] FastAPI, *Testing*. [FastAPI testing](https://fastapi.tiangolo.com/tutorial/testing/)
- [R19] PyTorch, *ONNX export*. [PyTorch ONNX export](https://docs.pytorch.org/docs/stable/onnx.html)
- [R20] Kaggle, *Titanic - Machine Learning from Disaster*, competition data and submission specification; accessed 21 December 2026. [Competition overview and data](https://www.kaggle.com/competitions/titanic)
- [R21] PyTorch, *HIP (ROCm) semantics*. PyTorch ROCm builds reuse the `torch.cuda` namespace and `torch.device("cuda")`. [PyTorch HIP semantics](https://docs.pytorch.org/docs/stable/notes/hip.html)

\endgroup

**Scope note:** this is an implementation-focused study roadmap, not a full research survey, a university NNFL syllabus, or a guarantee that every architecture/model family can be trained on the build machine. Version and hardware details are recorded in `environment-lock.txt` and `QA_REPORT.md`.
