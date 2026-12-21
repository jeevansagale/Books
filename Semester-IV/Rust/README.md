# Rust Programming Guide — deliverables

## Main files

- `Rust_Programming_Guide.pdf` — 57-page A4 guide with contents, page numbers and PDF bookmarks.
- `Rust_Programming_Guide.md` — editable source.
- `Rust_Programming_Guide.html` — generated HTML source.
- `coverage_matrix.json` — machine-readable source-to-guide coverage map (20 tracked requirements).
- `coverage_report.md` — readable topic-to-page evidence report.
- `coverage_validation.md` — structural coverage validator output.

## Examples and diagrams

- `examples/word_count/` — standard-library-only Cargo project for file I/O, paths, `HashMap`, borrowing, `Result`, `?`, sorting and unit tests.
- `examples/*.rs` — standalone examples for ownership, collections, errors, lifetimes, traits, threads, TCP, async, FFI, FizzBuzz, bank account and generic stack.
- `examples/verify_reference.py` — Python-only reference calculation for the word-count fixture. It does not compile or execute Rust.
- `diagrams/*.svg` and `diagrams/*.dot` — static diagrams and editable Graphviz sources.

## Coverage and production method

This revision applies the `create_pdf.zip` educational-PDF workflow: explicit coverage matrix before content, syllabus-to-page evidence, teaching-oriented examples, labelled diagrams, visual editorial design, PDF bookmarks, full-page rendering and automated PDF/coverage checks. See `coverage_report.md` and `coverage_validation.md` for the recorded evidence.

The design uses warm ivory paper, charcoal text, rust-red and sage accents, serif display headings, readable sans-serif body text and dark code panels. The PDF was rebuilt using Pandoc 3.1.11.1 → HTML/CSS → WeasyPrint 68.0 → PyMuPDF 1.26.7 (Path B). The PDF is 57 A4 pages with 21 bookmarks.

## Rust baseline and execution status

- Rust stable 1.100.0
- Rust 2024 edition
- The Word Count package declares Rust 1.85 as its minimum compiler baseline.

The build container did not contain `rustc`, `cargo`, `rustfmt`, Clippy or rust-analyzer. **Rust examples and Cargo tests were not compiled or executed.** The coverage matrix records executable Rust verification as `partial` for this reason. Python reference checks, JavaScript syntax checks, diagram validation, PDF rendering, text extraction and PDF/coverage validation were run separately. Python results are not Rust compiler/test results.

## Arch Linux setup

Inspect the existing environment first:

```bash
rustc --version
cargo --version
rustup show active-toolchain
```

If the toolchain is missing:

```bash
sudo pacman -Syu rustup base-devel
rustup default stable
rustup component add rustfmt clippy rust-analyzer
```

If Cargo-installed commands are not found, ensure `~/.cargo/bin` is on `PATH`.

Rustlings:

```bash
cargo install rustlings --locked
rustlings init
cd rustlings
rustlings
```

## Run the word-count project

```bash
cd examples/word_count
cargo fmt --check
cargo clippy --all-targets --all-features -- -D warnings
cargo test
cargo run -- sample.txt
```

The expected output is documented in the guide and independently calculated with Python; it was not captured from a Rust run in this environment.

## Rebuild and audit the PDF

Prerequisites: Python 3.13, Pandoc 3.1.11.1, packages in `requirements-build.txt`, DejaVu fonts; Graphviz is needed only if regenerating the `.dot` diagrams.

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements-build.txt
python build/build_pdf.py
python build/update_coverage.py Rust_Programming_Guide.pdf coverage_matrix.json --report coverage_report.md
python build/validate_coverage.py coverage_matrix.json --allow-partial --report coverage_validation.md
python build/audit_pdf.py Rust_Programming_Guide.pdf --out-dir qa_final
python examples/verify_reference.py
```

The PDF is static; diagrams are pre-rendered SVGs. `audit_pdf.py` is a preflight tool: its bounding-box warnings still require visual review and are not proof of text collision.
