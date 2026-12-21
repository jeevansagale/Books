# Coverage report — Rust Programming — Systems Programming and Standard Library

Scope source: 2_Rust_prompt.md from the supplied MAKEPDF.zip, refined by later progress notes; standard-library sequence from conversation context

| ID | Required item | Status | PDF page(s) | Evidence |
|---|---|---|---:|---|
| M00 | Module 0 — Setup and Cargo | covered | 5 | Section 0.1 toolchain map and Arch commands; Cargo lifecycle; Rustlings installation/PATH recovery; Hello Cargo mini-project and 5-question quiz/cheat table. |
| M01 | Module 1 — Basics | covered | 8 | Sections 1.1–1.4; immutable-binding compiler diagnostic/fix; scalar/compound/string table; temperature converter and FizzBuzz implementations; C++ comparison, Rustlings, quiz and cheat table. |
| M02 | Module 2 — Ownership | covered | 11 | Section 2.1 E0382 move error and fix; ownership lifecycle and borrow-rules SVGs; Copy/Clone, function parameters and slices; C++ rewrite project, Rustlings and quiz. |
| M03 | Module 3 — Structs, enums and pattern matching | covered | 15 | Sections 3.1–3.4; struct/impl, enum/Option/Result and pattern matching examples; inventory and bank-account projects; AccountError and checked arithmetic example; quiz and cheat table. |
| M04 | Module 4 — Collections and errors | covered | 18 | Sections 4.1–4.7; Result-flow SVG; ? propagation, custom errors, Vec/HashMap/HashSet, word-count Cargo project and Python reference output; Rustlings, quiz and cheat table. |
| M05 | Module 5 — Traits and generics | covered | 23 | Sections 5.1–5.5; missing-trait-bound compiler error/fix; traits, generics, dispatch and derives; Shape/Area and Stack<T> examples; quiz and cheat table. |
| M06 | Module 6 — Lifetimes | covered | 26 | Sections 6.1–6.6; missing-lifetime diagnostic, elision rules, borrowed structs, static distinction and borrowed-text parser exercise; quiz and cheat table. |
| M07 | Module 7 — Closures and iterators | covered | 29 | Sections 7.1–7.3; Fn/FnMut/FnOnce diagnostic/fix, lazy iterator execution, adapters and data pipeline project; quiz and cheat table. |
| M08 | Module 8 — Smart pointers | covered | 31 | Sections 8.1–8.6; Box/Rc/Arc/RefCell/Mutex/RwLock/Weak table; Rc-not-Send diagnostic/fix; Arc<Mutex<T>>, Drop and RAII; quiz and cheat table. |
| M09 | Module 9 — Modules, crates, workspaces and testing | covered | 34 | Sections 9.1–9.4; module privacy diagnostic/fix; mod/pub, crates/workspaces, unit/integration tests, docs and publish-readiness checklist; quiz and cheat table. |
| M10 | Module 10 — Concurrency and async | covered | 37 | Sections 10.1–10.5; thread lifetime diagnostic/fix; channels, Arc<Mutex<T>>, Send/Sync, async/Future/Tokio comparison and concurrency diagrams; quiz and cheat table. |
| M11 | Module 11 — Unsafe Rust and FFI | covered | 41 | Sections 11.1–11.4; raw-pointer safety invariants, Rust 2024 unsafe extern blocks, C abs FFI example and bindgen review; quiz and cheat table. |
| M12 | Module 12 — Systems projects | covered | 43 | Sections 12.1–12.4; method/Ord diagnostic/fix; project ladder, Ratatui/Crossterm architecture diagram, crate selection and CLI/file-indexer/TUI/TCP/game capstones; quiz and cheat table. |
| STD | Standard library map | covered | 47 | Sections 13.1–13.6; std/core/alloc distinctions; module index/table for io/fs/path/collections/net/thread/sync/future/fmt/cmp/error/convert/mem/process/time; Path/PathBuf and C++ mapping. |
| X01 | Compiler-error-first teaching | covered | 3, 8, 11, 13, 16, 18, 23, 26, 29, 31, 34, 37, 41, 43 | Representative compiler-error-first sections across Modules 1–12, with failing snippets, explanation and repair. |
| X02 | C++ versus Rust comparisons | covered | 7, 10, 14, 16, 21, 25, 27, 30, 32, 36, 40, 42, 46 | C++ vs Rust comparison tables in Modules 0–12 and Standard Library Reference. |
| X03 | Rustlings practice and module close | covered | 7, 10, 14, 17, 22, 25, 28, 30, 33, 36, 40, 42, 46, 53 | Five explicit quiz questions and a cheat table at the end of Modules 0–12 and the standard-library reference. |
| X04 | Memory diagrams and ownership mental models | covered | 7, 12, 13, 18, 38, 39, 45, 47, 55 | Cover ownership diagram plus labelled SVGs for ownership lifecycle, borrow rules, Result flow, concurrency/channels, async future state and Rust path anatomy. |
| X05 | Mini-project ladder and capstones | covered | 3, 7, 10, 14, 17, 22, 25, 28, 30, 33, 36, 40, 42, 53, 55 | Module-specific mini-projects with acceptance criteria, plus systems capstones and accompanying sample source files. |
| X06 | Executable Rust code verification | partial | 56 | The document states that Rust source files are not executed in this build environment; Python reference checks are executed separately. |

## Outstanding limitation

Rust source snippets and the Cargo example were not compiled or executed because the container lacked `rustc`, `cargo`, `rustfmt` and Clippy. Python-only reference checks were executed.
