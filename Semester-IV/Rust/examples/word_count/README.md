# rust_std_toolbox — word counter

A small standard-library-only Rust CLI that reinforces `std::env`, `std::fs`, `std::path`, `std::collections::HashMap`, borrowing, `Result`, `?`, iterators, sorting and unit tests.

## Target

- Rust stable 1.100.0
- Edition 2024
- Minimum declared Rust version: 1.85 (edition 2024 baseline)

## Run on Arch Linux after installing Rust

```bash
cargo fmt --check
cargo clippy --all-targets --all-features -- -D warnings
cargo test
cargo run -- sample.txt
```

Expected top ten for `sample.txt` are documented in the pilot README. The Rust project was not compiled in the PDF build environment because `rustc` and `cargo` were not installed there. These commands are provided for local verification, not reported as successful runs.

## Expected reference output

The top ten for the included fixture should be:

```text
File: sample.txt
   2  makes
   2  ownership
   2  rust
   1  and
   1  borrowing
   1  explicit
   1  lifetimes
   1  management
   1  memory
   1  programming
```

This expected output was calculated independently by the Python reference checker. It was not captured from a Rust execution.
