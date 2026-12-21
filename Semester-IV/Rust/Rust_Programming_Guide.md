::: {.cover}
# RUST PROGRAMMING
## Systems programming, standard library and practical projects

**Track:** Personal learning roadmap · Arch Linux  
**Background:** C/C++ systems programming; Python familiarity  
**Version baseline:** Rust stable 1.100.0 · Rust 2024 edition  
**Scope source:** `2_Rust_prompt.md` from the supplied `MAKEPDF.zip`, refined by the learner's later progress notes  
**Prepared:** 21 December 2026  
**Build pipeline:** Pandoc → HTML/CSS → WeasyPrint → PyMuPDF  
**Execution status:** Rust compiler and Cargo are unavailable in this build environment. Rust examples are **NOT EXECUTED**; only the Python reference checker is executable here.

**Focus:** ownership, borrowing, lifetimes, idiomatic error handling, the standard library, concurrency, networking, terminal applications and systems projects.

![Ownership moves from one binding to another; borrowing creates a temporary reference.](diagrams/cover_ownership.svg){width=100%}
:::

## How this guide is organized

This is a **learning reference**, not a university examination syllabus. It follows all thirteen modules in the supplied `2_Rust_prompt.md`, including the required C++ comparisons, compiler-error-first teaching, mini-projects, Rustlings practice, five-question quizzes and cheat tables. The standard-library reference is an additional section. The prompt originally said “from zero”; the starting point has been adjusted to the learner's later work with `std`, I/O, filesystem paths, collections, `HashMap`, networking and terminal UI. Foundational modules remain quick refreshers; the main emphasis is on ownership, errors, lifetimes and practical systems use.

**Version baseline:** Rust 1.100.0 was announced on 12 November 2026. Examples use the Rust 2024 edition. The official Rust Book currently documents Rust 1.98.0 or later with edition 2024; the 1.100.0 baseline is newer than that minimum [R1, R2].

**Verification policy:** The build environment did not have `rustc`, `cargo`, `rustfmt`, `clippy` or `rust-analyzer`. Therefore Rust code examples and the accompanying Cargo project are marked **NOT EXECUTED**. Representative compiler diagnostics are teaching examples, not captured build logs. A Python script checks the sample word-count fixture and independent numeric invariants; it does not validate Rust syntax or compilation.

## Your current learning baseline

| Area | Current starting assumption | How this guide treats it |
|---|---|---|
| C/C++ | Comfortable with pointers, memory, RAII concepts, OpenGL and DSA | Use C++ comparisons, but explain Rust-specific rules precisely |
| Rust basics / Cargo | Already started learning Rust syntax and project structure | Short recap; do not spend many pages on beginner syntax |
| Ownership / borrowing / lifetimes | Important learning goals; depth should be tested, not assumed | Full explanations with compiler-error-first examples and memory diagrams |
| `std` / I/O / paths | Recent study includes `std`, I/O, filesystem and paths | Main reference section explains module paths and common APIs |
| Collections | `Vec`, arrays, `HashMap` and related structures are active topics | Detailed selection table, ownership behavior and exercises |
| Errors | A requested next topic | Dedicated `Result`, `Option`, `?`, propagation and custom-error module |
| Terminal applications | You have used Crossterm and Ratatui | Explain the separation between terminal backend/input and UI rendering |
| Systems work | CLI, networking, security tooling and graphics/GPU interest | Finish with practical project paths, not a toy-only curriculum |

Treat “started” as a starting point, not proof of mastery. Use the quizzes and project acceptance criteria to decide what to revisit.

### Recommended next sequence for the standard library

You have already covered the `io`, `fs`, `Path` / `PathBuf`, collection and `HashMap` foundations. Use the reference section in this order rather than reading the entire standard library alphabetically:

`net` → `thread` → `sync` → `future` → `fmt` → `cmp` → `error` → `convert` → `mem` → `process` → `time`.

For each module, identify its main types, the ownership/borrowing shape of its API, one minimal program, and one failure mode. The tables in Module 13 follow this route.

## Roadmap

| # | Module | Scope | First build |
|---:|---|---|---|
| 0 | Setup / Cargo | rustup, Cargo, rustfmt, Clippy | Hello + tests |
| 1 | Basics | bindings, types, flow, strings/slices | Converter + FizzBuzz |
| 2 | Ownership | move, Copy/Clone, borrows, slices | C++ function rewrites |
| 3 | Data modelling | structs, enums, Option/Result, match | Inventory / bank account |
| 4 | Errors / collections | Vec, maps, iterators, ?, custom errors | Word counter |
| 5 | Traits / generics | bounds, impl/dyn Trait, derives | Shapes + generic stack |
| 6 | Lifetimes | elision, annotations, borrowed structs | Text parser |
| 7 | Closures / iterators | Fn*, captures, lazy adapters | Data pipeline |
| 8 | Smart pointers | Box, Rc/Arc, RefCell/Mutex, Weak | Tree / graph model |
| 9 | Modules / testing | visibility, workspaces, tests, docs | Reusable library |
| 10 | Concurrency / async | threads, channels, Send/Sync, Tokio | Parallel scanner |
| 11 | Unsafe / FFI | pointers, invariants, C ABI, bindgen | Call a C function |
| 12 | Systems projects | CLI, TCP, shell, HTTP, ray tracer, game | Two portfolio projects |

**Suggested order:** do not skip ownership or lifetimes; they explain the rest of Rust. After a fast basics refresh, spend the most time on Modules 2, 4, 6, 8 and 10. The `std` module reference later in this guide can be read alongside the relevant module rather than memorized in one sitting.


# Module 0 — Setup, toolchain and Cargo

## 0.1 Rust is a toolchain, not only a compiler

Rust development normally uses several tools:

| Tool | Role |
|---|---|
| `rustc` | Compiles Rust source code |
| `cargo` | Creates projects, resolves dependencies, builds, tests and runs |
| `rustup` | Installs and selects Rust toolchains and components |
| `rustfmt` | Formats Rust source consistently |
| Clippy | Runs additional lints and suggests idiomatic improvements |
| rust-analyzer | Provides IDE language intelligence, diagnostics and navigation |
| Rustlings | Small guided exercises for learning Rust |

On Arch Linux, install the toolchain manager and native build prerequisites from the official repositories:

```bash
sudo pacman -Syu rustup base-devel
rustup default stable
rustup update stable
rustup component add rustfmt clippy rust-analyzer
```

Check the installed toolchain:

```bash
rustc --version
cargo --version
rustup show active-toolchain
rustup component list --installed
```

The target baseline for this guide is `rustc 1.100.0` with `edition = "2024"`. `rustup default stable` selects the current stable channel at installation time; it is not a command that permanently pins 1.100.0. To reproduce this guide's baseline exactly, select the named version with `rustup toolchain install 1.100.0` and run commands through `cargo +1.100.0 ...` [R1, R3, R4].

If Cargo binaries are not found by your shell, ensure `~/.cargo/bin` is in `PATH`:

```bash
export PATH="$HOME/.cargo/bin:$PATH"
```

Add that line to the startup file for the shell you actually use (`~/.zshrc`, `~/.bashrc` or the equivalent). Do not add multiple conflicting Rust installations to `PATH`.

## 0.2 Cargo project lifecycle

```bash
cargo new hello_rust
cd hello_rust
cargo run
cargo check
cargo test
cargo fmt
cargo clippy --all-targets --all-features -- -D warnings
```

| Command | Meaning |
|---|---|
| `cargo new name` | Create a package with a binary target by default |
| `cargo init` | Initialize a package in an existing directory |
| `cargo check` | Check code without producing a final executable |
| `cargo build` | Compile the package (debug profile by default) |
| `cargo run` | Build and execute a selected binary |
| `cargo test` | Compile and run tests |
| `cargo fmt` | Format with rustfmt |
| `cargo clippy` | Run Clippy lints |
| `cargo doc --open` | Build documentation and open it |
| `cargo add crate_name` | Add a dependency to `Cargo.toml` (Cargo version supports this command) |

### Standard package layout

```text
hello_rust/
├── Cargo.toml       # package metadata and dependencies
├── Cargo.lock       # exact resolved dependency versions for applications
├── src/
│   ├── main.rs      # binary crate root
│   └── lib.rs       # library crate root, when present
├── tests/           # integration tests
├── examples/        # runnable example targets
└── README.md
```

**Package vs crate vs module:** a *package* is Cargo's unit of distribution/build configuration. A *crate* is a Rust compilation unit (library or binary). A *module* organizes names and visibility inside a crate. A package can contain a library crate, several binary crates and examples.

## 0.3 Rustlings

Install the official exercise tool and initialize its exercise directory [R5]:

```bash
cargo install rustlings --locked
rustlings init
cd rustlings
rustlings
```

Run an exercise, edit its source, and rerun Rustlings. Keep Rustlings parallel to the official Rust Book; it is practice, not a replacement for explanations [R5, R6].

**Arch PATH fix:** if Rustlings is installed but the shell says `command not found`, check `~/.cargo/bin/rustlings` before reinstalling. Cargo-installed executables normally live in `~/.cargo/bin`; ensure that directory is on `PATH` [R5]:

```bash
ls -l "$HOME/.cargo/bin/rustlings"
export PATH="$HOME/.cargo/bin:$PATH"
# Add the export to ~/.bashrc, ~/.zshrc or the startup file for your shell.
rustlings --version
```

**Compiler-error habit:** when a build fails, read the first error, identify the named value/type/trait and the source span, then inspect the relevant compiler suggestion. Do not blindly apply a suggestion before understanding the ownership or type rule.

### C++ vs Rust

| C++ workflow | Rust workflow |
|---|---|
| Compiler + build system selected separately | `rustc` is commonly driven by Cargo |
| `clang-format` / `clang-tidy` often configured separately | `rustfmt` and Clippy are standard toolchain components |
| Dependency setup varies by project | Cargo manifest and lockfile define dependencies |

**Mini-project:** create `hello_rust`, run it, add one unit test, format it and run Clippy. **Acceptance:** all four commands complete without warnings or errors on your installed stable toolchain.

**Quiz — Module 0**
1. What does rustup manage?
2. What is Cargo's role compared with rustc?
3. What is the difference between `cargo check` and `cargo build`?
4. What is the purpose of `Cargo.lock` in an application?
5. What does Clippy add beyond compilation?

| Cheat item | Recall |
|---|---|
| Compiler | `rustc` |
| Project/build manager | Cargo |
| Toolchain manager | rustup |
| Formatter | rustfmt |
| Lints | Clippy |
| Exercises | Rustlings |


# Module 1 — Language basics (quick refresh)

## 1.1 Mutability, binding and shadowing

Rust bindings are immutable by default. `let mut` permits mutation of the value bound to that name. Shadowing declares a new binding with the same name; it is not the same as changing a mutable variable.

```rust
let score = 10;
let score = score + 5; // shadowing: a new binding
let mut attempts = 0;
attempts += 1;         // mutation of the same binding
```

| Concept | Example | Meaning |
|---|---|---|
| Immutable binding | `let x = 5;` | Cannot assign a new value to `x` |
| Mutable binding | `let mut x = 5;` | Can assign/update `x` |
| Shadowing | `let x = x + 1;` | New binding hides the previous one |
| Constant | `const LIMIT: usize = 100;` | Compile-time constant; type annotation required |

### Compiler-error-first: immutable binding

The assignment below is rejected because `score` is an immutable binding:

```text
error: cannot assign twice to immutable variable `score`
```

Failing example:

```rust
let score = 10;
score += 1; // rejected: binding is immutable
```

Fix it only when mutation is genuinely required:

```rust
let mut score = 10;
score += 1;
println!("{score}"); // 11
```

The distinction is about the binding, not whether the underlying type is “mutable” in the C++ sense. Shadowing (`let score = ...`) creates a new binding instead.

## 1.2 Types, functions and expressions

Rust is statically typed. The compiler often infers types from the expression, but explicit types matter at API boundaries and when inference is ambiguous. A block can produce a value: its final expression has no semicolon. A semicolon turns an expression into a statement and discards its value.

```rust
fn square(value: i32) -> i32 {
    value * value // returned expression; no `return` required
}

fn main() {
    let result = square(6);
    println!("{result}");
}
```

Expected output (illustrative; Rust not executed here): `36`.

## 1.3 Scalars, tuples, arrays, slices and strings

| Type | Size/ownership | Typical use |
|---|---|---|
| `i32`, `u64`, `f64`, `bool`, `char` | Scalar values; many implement `Copy` | Numbers, flags and Unicode scalar values |
| `(T, U)` | Fixed heterogeneous tuple | Small grouped return values |
| `[T; N]` | Fixed-size array | Known number of same-typed elements |
| `&[T]` | Borrowed slice | Read-only view over a contiguous sequence |
| `Vec<T>` | Growable owned sequence | Dynamic collection |
| `String` | Owned growable UTF-8 text | Text whose storage the value owns |
| `&str` | Borrowed string slice | View into UTF-8 text |

A Rust `char` is a Unicode scalar value, not a one-byte C `char`. Rust strings are UTF-8; indexing a `String` by integer is not supported because a byte index may fall inside a multibyte character. Use `.chars()`, `.char_indices()`, `.bytes()` or a known UTF-8 boundary.

## 1.4 Control flow

```rust
let label = if score >= 50 { "pass" } else { "retry" };

for value in 0..5 {
    println!("{value}"); // 0, 1, 2, 3, 4
}

let category = match score {
    0..=39 => "low",
    40..=69 => "medium",
    _ => "high",
};
```

`match` must be exhaustive. Use `_` only when the remaining cases truly share the same behavior; named patterns are often clearer. `loop`, `while`, `for`, `break` and `continue` provide iteration control. `break value` can return a value from a loop.

### C++ vs Rust

| C++ | Rust |
|---|---|
| `const` / non-const object semantics | Binding mutability is expressed with `let` / `let mut` |
| `std::string` | `String` owns UTF-8 bytes; `&str` borrows a string slice |
| `std::array<T, N>` | `[T; N]` |
| `std::vector<T>` | `Vec<T>` |
| `switch` with language-specific fallthrough rules | Exhaustive `match`; no implicit fallthrough |

**Mini-project A — temperature converter:** convert Celsius and Fahrenheit in both directions. **Acceptance:** parse user input, reject invalid values with an error message, and test boundary values.

**Mini-project B — FizzBuzz:** iterate from 1 through N; print `FizzBuzz` for multiples of 15, `Fizz` for multiples of 3, `Buzz` for multiples of 5, and the number otherwise. Check multiples of 15 first so they are not consumed by the earlier conditions. **Acceptance:** test 3, 5, 15, 30 and a number matching none of the rules.

```rust
// NOT EXECUTED: rustc/cargo are unavailable in the PDF build environment.
fn fizz_buzz(n: u32) -> Vec<String> {
    (1..=n)
        .map(|value| match (value % 3, value % 5) {
            (0, 0) => "FizzBuzz".to_string(),
            (0, _) => "Fizz".to_string(),
            (_, 0) => "Buzz".to_string(),
            _ => value.to_string(),
        })
        .collect()
}
```

**Quiz — Module 1**
1. What is the difference between mutability and shadowing?
2. What does the final expression of a function body determine?
3. Why is `String` different from `&str`?
4. What is the difference between `[T; N]` and `&[T]`?
5. Why must a `match` expression be exhaustive?

| Cheat item | Recall |
|---|---|
| Mutable binding | `let mut x = ...` |
| Shadowing | `let x = ...` again |
| Fixed array | `[T; N]` |
| Dynamic array | `Vec<T>` |
| Owned text | `String` |
| Borrowed text | `&str` |


# Module 2 — Ownership, moves and borrowing

**CORE CONCEPT**

## 2.1 Compiler error first: use after move

Representative compiler diagnostic (not captured from a local Rust run):

```text
error[E0382]: borrow of moved value: `name`
```

Failing code:

```rust
let name = String::from("Rust");
let second = name;              // ownership moves to `second`
println!("{name}");             // error: `name` was moved
```

**Why:** `String` owns a heap allocation. Rust does not implicitly duplicate that allocation when one `String` is assigned to another. Ownership moves to `second`; the old binding is no longer valid.

Correct alternatives:

```rust
let name = String::from("Rust");
let second = name;              // move ownership
println!("{second}");           // use the new owner

let original = String::from("Rust");
let copy = original.clone();    // explicit heap-data clone
println!("{original} / {copy}");
```

## 2.2 What ownership guarantees

Each value has one owner at a time. When the owner goes out of scope, its value is dropped. Assigning or passing a non-`Copy` value can move ownership. This prevents multiple owners from independently freeing the same resource.

![Figure 1: Ownership move diagram](diagrams/rust_lifecycle.svg){width=100%}

A simplified `String` representation:

```text
Stack                         Heap
name: String                  ┌────────────────────┐
 ├─ pointer ─────────────────>│ r u s t (bytes)    │
 ├─ length = 4                └────────────────────┘
 └─ capacity >= 4
```

The exact internal layout is an implementation detail; reason about `String` as an owner of a UTF-8 buffer, not as a mandated three-field ABI.

## 2.3 `Copy`, `Clone` and move

| Trait/operation | Meaning | Example |
|---|---|---|
| Move | Transfer ownership; old binding becomes unusable | `let b = a;` for `String` |
| `Copy` | Copy value implicitly; source remains usable | `let y = x;` for `i32` |
| `Clone` | Explicitly duplicate a value according to its implementation | `let b = a.clone();` |

Primitive numeric types and small value types often implement `Copy`. `String`, `Vec<T>`, and most resource-owning types do not. `Copy` is not simply “small” or “stored on the stack”; a type implements it only when its semantics permit duplication without a move.

## 2.4 Borrowing: references do not take ownership

A reference lets a function or expression access a value without becoming its owner. Rust checks references at compile time.

Borrowing rules for safe Rust, at a given point in a value's lifetime:

- Any number of shared references (`&T`), **or**
- One exclusive mutable reference (`&mut T`).
- A mutable reference must be exclusive: no conflicting shared or mutable borrow may be used at the same time.

![Figure 2: Borrowing rules](diagrams/borrow_rules.svg){width=82%}

Compiler-error-first example:

```text
error[E0502]: cannot borrow `value` as mutable because it is also borrowed as immutable
```

```rust
let mut value = String::from("rust");
let shared = &value;
let mutable = &mut value; // rejected while `shared` is still used
println!("{shared} {mutable}");
```

Fix by ending the shared borrow before the mutable one:

```rust
let mut value = String::from("rust");
{
    let shared = &value;
    println!("{shared}");
} // shared borrow ends here
let mutable = &mut value;
mutable.push_str(" language");
```

Non-lexical lifetimes allow a borrow to end after its last use, rather than always at the closing brace. The compiler still needs a provable point where conflicting access cannot overlap.

## 2.5 Function parameters: move or borrow?

```rust
fn print_name(name: &str) {          // borrows text; caller keeps ownership
    println!("{name}");
}

fn consume_name(name: String) {      // takes ownership
    println!("{name}");
} // `name` is dropped here

fn append_suffix(name: &mut String) { // borrows mutably
    name.push_str("!");
}
```

Prefer `&str` over `&String` for a read-only text parameter when the function needs only string-slice operations. `&str` accepts both borrowed `String` content and string literals.

## 2.6 Slices

A slice is a view into a contiguous sequence without owning it. `&[T]` is a borrowed slice of elements; `&str` is a borrowed slice of UTF-8 text. Slices carry a pointer and length conceptually, so a callee knows the accessible range without owning the backing allocation.

```rust
fn first_word(text: &str) -> &str {
    match text.find(' ') {
        Some(index) => &text[..index],
        None => text,
    }
}
```

### C++ vs Rust

| C++ | Rust |
|---|---|
| Raw pointer can be copied freely | References have compiler-checked validity and borrowing rules |
| `std::unique_ptr<T>` expresses unique ownership | Most owned Rust values have one owner by default |
| `std::shared_ptr<T>` | `Rc<T>` or `Arc<T>` when shared ownership is needed |
| `const T&` | Usually `&T` |
| `T&` | Usually `&mut T`, with exclusivity enforced |
| Manual `delete` / destructor reasoning | Scope-based `Drop` and ownership |

**Mini-project:** rewrite three C++-style functions: one that consumes a `String`, one that reads it, and one that mutates it. Draw the owner/reference state before and after each call. **Acceptance:** no unnecessary clone; no use-after-move; no overlapping mutable/shared borrows.

**Rustlings:** ownership, move semantics, references and slices exercises.

**Quiz — Module 2**
1. Why does assigning a `String` to another variable move it?
2. What changes when a type implements `Copy`?
3. Why can `clone()` cost more than copying an integer?
4. State the shared/mutable borrowing rule.
5. When should a function accept `&str` instead of `String`?

| Cheat item | Recall |
|---|---|
| Move | Ownership transfers |
| Copy | Implicit value duplication; source remains valid |
| Clone | Explicit duplication |
| Shared borrow | `&T` |
| Mutable borrow | `&mut T` |
| Slice | Borrowed contiguous view |


# Module 3 — Structs, enums and pattern matching

## 3.1 Structs and `impl`

A `struct` groups related fields under one type. An `impl` block defines associated functions and methods for that type. A method takes `self`, `&self` or `&mut self` depending on whether it consumes, reads or mutates the receiver.

```rust
#[derive(Debug)]
struct Account {
    owner: String,
    balance_cents: u64,
}

impl Account {
    fn new(owner: String) -> Self {
        Self { owner, balance_cents: 0 }
    }

    fn deposit(&mut self, cents: u64) {
        self.balance_cents += cents;
    }

    fn balance(&self) -> u64 {
        self.balance_cents
    }
}
```

`Self` names the implementing type. `new` is a conventional associated function, not a language-mandated constructor. Rust does not have C++-style constructors/destructors; initialization is explicit and cleanup is normally handled by `Drop` when needed.

## 3.2 Enums and data-carrying variants

An enum defines one of several possible variants. Variants may carry data, making enums useful for state machines and domain modelling.

```rust
enum Message {
    Quit,
    Move { x: i32, y: i32 },
    Write(String),
    ChangeColor(u8, u8, u8),
}
```

`match` destructures the variant and binds its data. This is more expressive than a numeric tag plus a manually managed union.

## 3.3 `Option<T>` and `Result<T, E>`

| Type | Represents | Variants |
|---|---|---|
| `Option<T>` | Value may be absent | `Some(T)`, `None` |
| `Result<T, E>` | Operation may succeed or fail | `Ok(T)`, `Err(E)` |

Use `Option` for absence that is part of the normal domain. Use `Result` for an operation whose failure needs an error explanation or propagation.

```rust
fn find_user(id: u64) -> Option<String> {
    if id == 1 { Some("Aditi".to_string()) } else { None }
}

fn parse_port(text: &str) -> Result<u16, std::num::ParseIntError> {
    text.parse::<u16>()
}
```

## 3.4 `match`, `if let` and `let else`

```rust
match find_user(1) {
    Some(name) => println!("user: {name}"),
    None => println!("no user"),
}

if let Some(name) = find_user(1) {
    println!("{name}");
}

let Some(name) = find_user(1) else {
    return;
};
println!("{name}");
```

Use `match` when multiple cases need distinct handling. Use `if let` for one pattern of interest. Use `let else` when a function should exit early unless a pattern matches. Pattern matching can destructure tuples, structs, enum variants, references and nested data.

### Compiler-error-first: non-exhaustive handling

A `match` that omits a possible variant produces a non-exhaustive-patterns diagnostic. Add the missing cases or a suitable wildcard arm. Do not use `_ => {}` merely to silence a warning if the omitted state should be handled explicitly.

### C++ vs Rust

| C++ | Rust |
|---|---|
| `struct` / `class` | `struct` plus `impl` blocks |
| `enum` plus external payload storage | Enum variants can directly carry data |
| `std::optional<T>` | `Option<T>` |
| Exceptions / error codes / expected-like types | `Result<T, E>` is explicit in the function signature |
| `switch` | Exhaustive `match` and pattern matching |

**Mini-project A — inventory:** model `Product` and a `StockChange` enum; implement `Result`-returning updates. Reject negative stock and test valid and invalid changes.

**Mini-project B — bank account:** model an account with an owner and balance in integer minor units (paise/cents), not floating-point currency. Make `deposit` and `withdraw` return `Result`; reject zero-value operations, insufficient funds and integer overflow.

```rust
// NOT EXECUTED: rustc/cargo are unavailable in the PDF build environment.
#[derive(Debug, PartialEq)]
enum AccountError { ZeroAmount, InsufficientFunds, Overflow }
struct BankAccount { balance_minor: u64 }

impl BankAccount {
    fn deposit(&mut self, n: u64) -> Result<(), AccountError> {
        if n == 0 { return Err(AccountError::ZeroAmount); }
        self.balance_minor = self.balance_minor.checked_add(n)
            .ok_or(AccountError::Overflow)?;
        Ok(())
    }
    fn withdraw(&mut self, n: u64) -> Result<(), AccountError> {
        if n == 0 { return Err(AccountError::ZeroAmount); }
        if n > self.balance_minor { return Err(AccountError::InsufficientFunds); }
        self.balance_minor -= n;
        Ok(())
    }
}
```

**Acceptance:** a successful deposit/withdraw changes the balance exactly; invalid withdrawals leave the balance unchanged; overflow is surfaced as an error.

**Rustlings:** structs, enums, `match`, `Option` and `Result` exercises.

**Quiz — Module 3**
1. What does `impl Account` define?
2. What is the difference between `self`, `&self` and `&mut self`?
3. When should you use `Option<T>`?
4. How is `Result<T, E>` different from `Option<T>`?
5. When is `let else` useful?

| Cheat item | Recall |
|---|---|
| Group fields | `struct` |
| Alternative states | `enum` |
| Associated impl type | `Self` |
| Optional value | `Option<T>` |
| Fallible value | `Result<T, E>` |
| Destructure | `match`, `if let`, `let else` |


# Module 4 — Error handling and collections

**CURRENT FOCUS**

## 4.1 Errors are values, not surprises

Rust separates recoverable failures from unrecoverable program bugs. A function that can fail should normally expose that in its return type, commonly `Result<T, E>`. A function that can legitimately have no answer may return `Option<T>`.

![Figure 3: Result flow](diagrams/result_flow.svg){width=100%}

### Compiler-error-first: `?` needs a compatible return type

Representative diagnostic:

```text
error[E0277]: the `?` operator can only be used in a function that returns
`Result` or `Option` (or another type that implements the required residual conversion)
```

Failing pattern:

```rust
fn load() {
    let text = std::fs::read_to_string("config.txt")?;
}
```

Fix by returning the error-capable type:

```rust
fn load() -> std::io::Result<String> {
    let text = std::fs::read_to_string("config.txt")?;
    Ok(text)
}
```

`?` means: if the expression is `Ok(value)`, extract `value`; if it is an error, return early after the compatible error conversion. It does not mean “ignore this error”.

## 4.2 `unwrap`, `expect`, `match`, `map` and propagation

| Tool | Behavior | Use |
|---|---|---|
| `match` | Explicitly handles all variants | When success and failure need different logic |
| `if let Err(e)` | Handles one failure branch | A short local error branch |
| `unwrap()` | Returns value or panics | Tests/prototypes when panic is intentional |
| `expect("reason")` | Like unwrap, with a message | Invariant that should never fail |
| `unwrap_or(default)` | Returns value or default | Safe domain default exists |
| `map` | Transforms successful value | Convert `Ok(T)` to `Ok(U)` |
| `map_err` | Transforms error type/value | Add context or adapt error |
| `and_then` | Chains another fallible operation | Result-returning pipeline |
| `?` | Propagates compatible error | Most ordinary application code |

Do not use `unwrap()` simply because it makes an example shorter. Ask whether the failure is recoverable and whether the caller needs context.

## 4.3 Custom errors

A small application may define its own error enum and implement `Display`, `Error` and conversions from lower-level errors. For real projects, `thiserror` is useful for library error types; `anyhow` is useful for application-level error propagation with context. These crates are optional dependencies, not part of `std` [R7, R8].

```rust
use std::{error::Error, fmt, fs, path::Path};

#[derive(Debug)]
enum ConfigError {
    MissingPath,
    Io(std::io::Error),
}

impl fmt::Display for ConfigError {
    fn fmt(&self, f: &mut fmt::Formatter<'_>) -> fmt::Result {
        match self {
            Self::MissingPath => write!(f, "configuration path was not supplied"),
            Self::Io(error) => write!(f, "could not read configuration: {error}"),
        }
    }
}

impl Error for ConfigError {
    fn source(&self) -> Option<&(dyn Error + 'static)> {
        match self {
            Self::MissingPath => None,
            Self::Io(error) => Some(error),
        }
    }
}

impl From<std::io::Error> for ConfigError {
    fn from(error: std::io::Error) -> Self { Self::Io(error) }
}

fn load_config(path: Option<&Path>) -> Result<String, ConfigError> {
    let path = path.ok_or(ConfigError::MissingPath)?;
    Ok(fs::read_to_string(path)?)
}
```

## 4.4 Arrays, slices, `Vec<T>` and `VecDeque<T>`

| Type | Ownership / size | Operations and use |
|---|---|---|
| `[T; N]` | Fixed length, stored inline as part of its containing value | Known-size data |
| `&[T]` | Borrowed view | Accept a sequence without taking ownership |
| `Vec<T>` | Owned growable contiguous sequence | `push`, `pop`, `get`, `iter`, `retain`, `sort` |
| `VecDeque<T>` | Owned growable ring buffer | Efficient operations at both ends; queue/deque |

```rust
let fixed: [i32; 3] = [10, 20, 30];
let mut values: Vec<i32> = vec![10, 20, 30];
values.push(40);

let first: Option<&i32> = values.get(0); // safe lookup
let view: &[i32] = &values[1..3];        // borrowed slice
println!("{fixed:?} {first:?} {view:?}");
```

Indexing `values[100]` panics if the index is out of bounds. `get(100)` returns `None`. Prefer `get` when the index is not already guaranteed valid.

## 4.5 Maps and sets

| Collection | Key property | Use |
|---|---|---|
| `HashMap<K, V>` | Hash-based lookup; no sorted iteration guarantee | Key → value lookup, counters, caches |
| `BTreeMap<K, V>` | Keys stored in sorted order | Range queries and ordered traversal |
| `HashSet<T>` | Unique values; no sorted iteration guarantee | Membership / deduplication |
| `BTreeSet<T>` | Unique sorted values | Ordered unique values |
| `BinaryHeap<T>` | Max-heap by default | Priority queue; repeatedly access largest item |
| `LinkedList<T>` | Doubly linked list | Specialized cases; usually prefer `Vec` / `VecDeque` |

### `HashMap::entry` pattern

```rust
use std::collections::HashMap;

let mut counts: HashMap<String, usize> = HashMap::new();
for word in ["rust", "systems", "rust"] {
    *counts.entry(word.to_string()).or_insert(0) += 1;
}
```

`entry(key)` provides an entry API. `or_insert(default)` returns a mutable reference to the existing or inserted value. The `*` dereferences that mutable reference so it can be incremented.

HashMap keys must satisfy the `Eq` and `Hash` requirements. A key's hash/equality behavior must remain stable while it is in the map. Do not mutate a key in a way that changes its hash/equality while stored.

## 4.6 Collection iteration and ownership

| Expression | Item passed to closure / loop | Ownership effect |
|---|---|---|
| `collection.iter()` | `&T` | Borrow each item immutably |
| `collection.iter_mut()` | `&mut T` | Borrow each item mutably |
| `collection.into_iter()` | `T` for owned collections | Consumes collection and yields owned items |

The exact `IntoIterator` behavior depends on the receiver type and whether it is owned, borrowed or mutably borrowed. Make the receiver explicit when ownership is unclear.

## 4.7 Standard collection choice

```text
Need a sequence?
  fixed element count known -> [T; N]
  growable + append/pop at end -> Vec<T>
  frequent push/pop at both ends -> VecDeque<T>
Need key/value lookup?
  fast general lookup, order irrelevant -> HashMap<K,V>
  sorted keys / ranges -> BTreeMap<K,V>
Need uniqueness only?
  order irrelevant -> HashSet<T>
  sorted -> BTreeSet<T>
Need priority queue? -> BinaryHeap<T>
```

The standard library's collection guide makes similar recommendations and cautions against reaching for `LinkedList` by default [R9].

### C++ vs Rust

| C++ | Rust |
|---|---|
| `std::vector<T>` | `Vec<T>` |
| `std::array<T, N>` | `[T; N]` |
| `std::unordered_map<K,V>` | `HashMap<K,V>` |
| `std::map<K,V>` | `BTreeMap<K,V>` |
| Exceptions / `std::expected` | `Result<T, E>` and `?` |
| `std::optional<T>` | `Option<T>` |
| Range-for / iterators | `for`, `iter`, `iter_mut`, `into_iter` |

**Mini-project:** word-frequency counter. Read a file, split text, normalize words, count with `HashMap`, sort output, handle missing files and invalid arguments. **Acceptance:** no panic for expected I/O failures; empty file works; case and punctuation are normalized; unit tests cover the counter.

The accompanying `examples/word_count/` Cargo project implements this in one std-only binary. Its `sample.txt` fixture has 17 words and 14 distinct normalized words. The following top-ten output was computed independently with Python; it is an **expected reference**, not output from a Rust execution:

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

**Rustlings:** `vecs`, `hashmaps`, `options`, `errors` and iterator exercises.

**Quiz — Module 4**
1. When should a function return `Option<T>` versus `Result<T, E>`?
2. What does `?` do on `Ok` and `Err`?
3. Why is `Vec::get` safer than unchecked indexing for an uncertain index?
4. When is `BTreeMap` preferable to `HashMap`?
5. Explain `entry(...).or_insert(0)`.

| Cheat item | Recall |
|---|---|
| Possible absence | `Option<T>` |
| Fallible operation | `Result<T, E>` |
| Propagate failure | `?` |
| Growable sequence | `Vec<T>` |
| Queue/deque | `VecDeque<T>` |
| Hash map | `HashMap<K, V>` |
| Sorted map | `BTreeMap<K, V>` |
| Unique membership | `HashSet<T>` |


# Module 5 — Traits and generics

## 5.1 Generics

Generics allow code to work with multiple types while preserving compile-time type checking. A generic function does not need to duplicate the algorithm for `i32`, `f64` and other types.

```rust
fn first<T>(items: &[T]) -> Option<&T> {
    items.first()
}
```

The compiler requires every operation on `T` to be supported by a trait bound. A generic type is not automatically printable, comparable or cloneable.

### Compiler-error-first: missing trait bound

Representative diagnostic:

```text
error[E0277]: `T` doesn't implement `std::fmt::Display`
```

Failing function:

```rust
fn show<T>(value: T) {
    println!("{value}"); // Display is required
}
```

Fix by adding the bound:

```rust
use std::fmt::Display;

fn show<T: Display>(value: T) {
    println!("{value}");
}
```

## 5.2 Traits

A trait describes behavior through required/provided methods and associated items. A type implements a trait to promise that behavior.

```rust
trait Summary {
    fn summary(&self) -> String;
}

struct Article { title: String }

impl Summary for Article {
    fn summary(&self) -> String {
        format!("Article: {}", self.title)
    }
}
```

Traits can have default method bodies, associated types, generic parameters and supertraits. A trait implementation is not inheritance of stored fields; it is a behavior contract.

## 5.3 Static vs dynamic dispatch

| Form | Meaning | Dispatch |
|---|---|---|
| `fn f<T: Trait>(x: T)` | Generic type constrained by a trait | Usually monomorphized (static dispatch) |
| `fn f(x: &impl Trait)` | Argument-position syntax for a generic bound | Usually static dispatch |
| `fn f(x: &dyn Trait)` | Trait object with dynamic dispatch | Runtime vtable dispatch |
| `Box<dyn Trait>` | Owned heap allocation with a trait-object value | Dynamic dispatch |

Trait objects require dyn compatibility (often called object safety in older terminology). Generic methods and some uses of `Self` make a trait non-dyn-compatible.

## 5.4 Derives and standard traits

| Trait | Purpose |
|---|---|
| `Debug` | Developer-oriented formatting with `{:?}` |
| `Display` | User-facing formatting with `{}` |
| `Clone` | Explicit value duplication |
| `Copy` | Implicit bitwise-style value copying, subject to trait rules |
| `Default` | Default value construction |
| `PartialEq`, `Eq` | Equality comparisons |
| `PartialOrd`, `Ord` | Partial / total ordering |
| `Hash` | Hashing support for hash-based collections |
| `From`, `Into`, `TryFrom`, `TryInto` | Conversions |

Derive macros implement supported traits automatically when all relevant fields meet their requirements. `Debug` and `Display` are separate; do not expect `#[derive(Debug)]` to implement `Display`.

## 5.5 Operator overloading

Operators such as `+` can be overloaded by implementing traits such as `std::ops::Add`. Use operator overloading when the operation is mathematically or semantically natural. A named method is clearer for surprising behavior.

### C++ vs Rust

| C++ | Rust |
|---|---|
| Templates | Generics |
| Concepts / constraints | Trait bounds |
| Virtual function / interface | `dyn Trait` for runtime polymorphism |
| Compile-time template instantiation | Monomorphization for many generic uses |
| `operator+` | `std::ops::Add` |

**Mini-project A — shapes:** implement `Shape`/`Area` for `Circle` and `Rectangle`; add a generic function that sums areas for a slice of values implementing the trait. **Acceptance:** both shapes are tested and no unnecessary `dyn` is used.

**Mini-project B — generic stack:** implement `Stack<T>` over `Vec<T>`. `push` transfers a value into the stack; `pop` returns `Option<T>`; `peek` borrows the last element without removing it.

```rust
// NOT EXECUTED: rustc/cargo are unavailable in the PDF build environment.
#[derive(Debug)]
struct Stack<T>(Vec<T>);

impl<T> Stack<T> {
    fn push(&mut self, value: T) { self.0.push(value); }
    fn pop(&mut self) -> Option<T> { self.0.pop() }
    fn peek(&self) -> Option<&T> { self.0.last() }
}
```

**Acceptance:** test empty `pop`, push two values, observe the last value through `peek`, pop in LIFO order, and show that `peek` does not transfer ownership.

**Rustlings:** generics, traits, trait bounds and standard traits.

**Quiz — Module 5**
1. What problem do generics solve?
2. What does a trait define?
3. Why might a generic function fail to compile when it uses `{}`?
4. Compare `impl Trait` and `dyn Trait`.
5. What does `#[derive(Debug)]` provide, and what does it not provide?

| Cheat item | Recall |
|---|---|
| Generic parameter | `<T>` |
| Trait constraint | `T: Trait` |
| Static dispatch | Generic / concrete type |
| Dynamic dispatch | `dyn Trait` |
| Debug formatting | `{:?}` |
| Display formatting | `{}` |


# Module 6 — Lifetimes

**CORE CONCEPT**

## 6.1 Compiler error first: returned reference has no known input lifetime

Representative diagnostic:

```text
error[E0106]: missing lifetime specifier
```

Failing example:

```rust
fn longer(left: &str, right: &str) -> &str {
    if left.len() > right.len() { left } else { right }
}
```

The compiler cannot tell how the returned reference relates to the two input references. The function returns one of the inputs, so the output lifetime must express that relationship.

Fix:

```rust
fn longer<'a>(left: &'a str, right: &'a str) -> &'a str {
    if left.len() > right.len() { left } else { right }
}
```

`'a` is a lifetime parameter. It does not extend the memory's life; it describes a relationship the compiler must enforce.

## 6.2 What a lifetime means

A lifetime is the region during which a reference is valid. The borrow checker ensures that a reference cannot outlive the data it points to. Most lifetime annotations describe relationships between input and output references; they do not specify exact runtime durations.

```text
source String lives:  |--------------------------------|
borrowed &str lives:       |------------------|
                               must fit inside
```

## 6.3 Lifetime elision

Rust infers lifetimes in common function signatures using elision rules. For example, `fn first_word(text: &str) -> &str` is accepted because there is one input reference lifetime, so the output is tied to it. When multiple input references are present and the output could be borrowed from more than one, an explicit relationship may be required.

## 6.4 Structs that store references

```rust
struct TextExcerpt<'a> {
    part: &'a str,
}

fn main() {
    let source = String::from("Rust owns this text");
    let excerpt = TextExcerpt { part: &source[..4] };
    println!("{}", excerpt.part);
}
```

`TextExcerpt<'a>` cannot outlive the string slice stored in `part`. A struct with a reference field must expose the relevant lifetime relationship in its type.

## 6.5 `'static` — read carefully

Two common appearances:

- `&'static str`: a string slice valid for the entire program, such as a string literal.
- `T: 'static`: the type contains no borrowed data with a shorter lifetime. An owned `String` satisfies this bound; the value itself can still be dropped immediately.

`'static` does **not** mean “leak this object forever” in every context. It is a validity bound.

## 6.6 Common lifetime errors

| Symptom | Cause | Direction |
|---|---|---|
| Returning local reference | Local value is dropped at function exit | Return owned data or borrow from an input with a valid relationship |
| Struct reference outlives owner | Borrowed field remains after source is dropped | Adjust ownership or struct lifetime |
| Need many lifetime parameters | Relationships differ between references | Name only the relationships that matter |
| Add `'static` to silence error | The actual API may require owned/thread-safe data | Diagnose why the borrow cannot be carried; do not add `'static` blindly |

### C++ vs Rust

| C++ | Rust |
|---|---|
| Reference lifetime is mostly a programmer discipline | Lifetime relationships are checked by the compiler |
| Dangling reference may compile and become runtime UB | Safe Rust rejects invalid lifetime relationships |
| `std::string_view` borrows text | `&str` borrows UTF-8 text |
| Template/lifetime annotations not comparable directly | Lifetime parameters annotate borrowing relationships; they are not runtime objects |

**Mini-project:** write a parser that returns borrowed tokens/slices from an input string. **Acceptance:** no cloned token strings in the borrowed parser; the compiler prevents the parsed view from outliving its input; add a separate owned-result variant.

**Rustlings:** lifetimes, structs holding references and function signatures.

**Quiz — Module 6**
1. What does `'a` represent?
2. Do lifetime annotations extend the lifetime of a value?
3. Why does a struct with `&str` usually need a lifetime parameter?
4. What does `T: 'static` mean?
5. When should you return `String` instead of `&str`?

| Cheat item | Recall |
|---|---|
| Lifetime parameter | `<'a>` |
| Reference tied to `'a` | `&'a T` |
| Borrowed struct field | `struct View<'a> { x: &'a T }` |
| Static string literal | `&'static str` |
| Return owned value | `String`, `Vec<T>`, or owned struct |


# Module 7 — Closures and iterators

## 7.1 Closures

Closures are anonymous functions that can capture values from their surrounding environment. The compiler infers parameter and return types in many contexts.

```rust
let threshold = 10;
let is_large = |value: &i32| *value > threshold;
```

The closure captures `threshold` by shared borrow because that is sufficient. The three closure traits describe how the closure uses captured values:

| Trait | Capture behavior |
|---|---|
| `Fn` | Calls through shared access; can be called repeatedly |
| `FnMut` | May mutate captured state; called through mutable access |
| `FnOnce` | May consume captured values; call may move them out |

A closure can implement more than one of these traits. `FnOnce` is the broadest call capability; `Fn` is the most restrictive capture behavior.

### Compiler-error-first: calling a mutating closure

A closure that mutates captured state implements `FnMut`. The closure binding must itself be mutable so it can be called through mutable access.

Failing example:

```rust
let mut total = 0;
let add_one = || total += 1;
add_one(); // rejected: closure binding must be mutable
```

Fix:

```rust
let mut total = 0;
let mut add_one = || total += 1;
add_one();
add_one();
println!("{total}"); // 2
```

This is separate from whether the captured variable is mutable: both the captured state and the closure binding need the correct mutability.

## 7.2 Iterators are lazy

Calling `map`, `filter` or `take` generally constructs an iterator adapter; it does not immediately process all items. A consuming method such as `collect`, `sum`, `count`, `for_each` or a `for` loop drives iteration.

```rust
let squares: Vec<i32> = [1, 2, 3, 4, 5].iter()
    .filter(|&&value| value % 2 == 1)
    .map(|&value| value * value)
    .collect();
```

Result: `[1, 9, 25]` (expected; Rust code not executed in this environment).

| Adapter group | Purpose |
|---|---|
| `map`, `filter`, `filter_map` | Transform, retain matches, or produce optional outputs |
| `enumerate`, `zip`, `take`, `skip` | Attach indexes, pair streams, and bound iteration |
| `fold`, `collect`, `flat_map` | Accumulate, build a collection, or flatten mapped iterables |

## 7.3 Avoid unnecessary allocations

Compare collecting into a new vector with borrowing or folding directly. Use a new collection when the result must be stored/reused; otherwise, keep the pipeline lazy where possible. Benchmark before optimizing; iterator syntax is not automatically faster in every design, though the compiler can optimize many adapters.

### C++ vs Rust

| C++ | Rust |
|---|---|
| Lambdas | Closures |
| `std::function` / callable templates | `Fn`, `FnMut`, `FnOnce` bounds or generic closures |
| Ranges/views and algorithms | Lazy iterator adapters, consumed by `for`, `fold` or `collect` |

**Mini-project:** read measurements, filter invalid values, convert units and compute min/average/max. **Acceptance:** handle empty input; test filtering and aggregation; avoid unnecessary intermediate vectors.

**Rustlings:** closures, iterators and collection exercises.

**Quiz — Module 7**
1. What is captured by a closure?
2. Compare `Fn`, `FnMut` and `FnOnce`.
3. Why does `map()` not necessarily run immediately?
4. What does `collect()` do?
5. When is `fold()` useful?

| Cheat item | Recall |
|---|---|
| Call/capture contract | `Fn` (shared), `FnMut` (mutable), `FnOnce` (consume) |
| Lazy transforms | `map`, `filter`, `filter_map` |
| Drive the iterator | `for`, `for_each`, `fold`, `collect` |


# Module 8 — Smart pointers and interior mutability

## 8.1 Why smart pointers exist

A smart pointer is a value that manages access to another value and often its allocation/lifetime. Rust uses ownership first; smart pointers introduce specific alternative ownership and mutation patterns when ordinary borrowing is insufficient.

| Type | Ownership model | Thread-safe? | Main use |
|---|---|---:|---|
| `Box<T>` | Unique owning pointer | If `T` satisfies relevant bounds | Heap allocation, recursive types |
| `Rc<T>` | Shared reference-counted ownership | No | Shared ownership on one thread |
| `Arc<T>` | Atomically reference-counted shared ownership | Yes for reference-counting; data still needs safe synchronization | Share ownership across threads |
| `RefCell<T>` | Single-thread interior mutability, borrow rules checked at runtime | No | Mutability behind shared reference in single-thread code |
| `Mutex<T>` | Mutual exclusion for shared access | Yes under trait bounds | Protect mutable shared state between threads |
| `RwLock<T>` | Many readers or one writer | Yes under trait bounds | Read-heavy shared state |
| `Weak<T>` | Non-owning reference to `Rc`/`Arc` allocation | Matching pointer family | Break ownership cycles / observe without keeping alive |

### Compiler-error-first: `Rc<T>` is not for cross-thread sharing

`Rc<T>` uses a non-atomic reference count. Moving an `Rc<T>` into `thread::spawn` is rejected because `Rc<T>` does not implement `Send`.

Failing example:

```rust
use std::rc::Rc;
use std::thread;

let value = Rc::new(42);
thread::spawn(move || println!("{value}")); // rejected: Rc is not Send
```

Use `Arc<T>` for shared ownership across threads. If the data must also be mutated, combine it with a synchronization type such as `Mutex<T>` or `RwLock<T>`:

```rust
use std::sync::{Arc, Mutex};
let value = Arc::new(Mutex::new(42));
```

`Arc` makes reference counting thread-safe; it does not make arbitrary interior mutation safe by itself.

## 8.2 `Box<T>`

`Box<T>` owns a value stored on the heap. It is useful for recursive structures whose size is not known directly from the type definition.

```rust
enum List {
    Cons(i32, Box<List>),
    Nil,
}
```

Without indirection, the compiler cannot determine a finite size for a recursive enum that directly contains itself. `Box<List>` has a known pointer-sized representation, so the recursive type has a finite layout.

## 8.3 `Rc<T>` and `Arc<T>`

`Rc<T>` shares ownership within one thread. `Arc<T>` uses atomic reference counting so ownership can be shared across threads. Cloning an `Arc` increments a reference count; it does not deep-copy the inner value. `Arc<T>` alone does not make arbitrary inner mutation safe; use a synchronization primitive where mutation is required [R10].

## 8.4 `RefCell<T>`: runtime borrow checking

`RefCell<T>` enforces the same broad borrowing exclusivity rule at runtime. `borrow()` returns a shared borrow guard; `borrow_mut()` returns a mutable guard. Violating the rule causes a panic rather than a compile-time error. Use it only when runtime-checked interior mutability is appropriate.

## 8.5 `Mutex<T>` and `Arc<Mutex<T>>`

A `Mutex<T>` allows one thread at a time to access its protected value. `Arc<Mutex<T>>` combines shared ownership with exclusive locking. The lock guard unlocks when dropped, including on early return or unwinding. Lock poisoning is reported through the `Result` returned from `lock()`; decide how your application handles it [R11].

## 8.6 `Drop` and RAII

The `Drop` trait lets a type run cleanup logic when its value is dropped. Rust automatically drops values when their owners leave scope, and containers recursively drop their owned contents. This is the basis of RAII-style resource management: a file handle, lock guard or owned resource is released when its owner is dropped. Do not call `drop` as a method; use `std::mem::drop(value)` when you intentionally need to end a value's lifetime early. A custom `Drop` implementation should perform cleanup, not surprising business logic.

### C++ vs Rust

| C++ | Rust |
|---|---|
| `std::unique_ptr<T>` | `Box<T>` |
| `std::shared_ptr<T>` | `Rc<T>` or `Arc<T>` |
| `std::weak_ptr<T>` | `Weak<T>` |
| `std::mutex` + RAII lock | `Mutex<T>` + `MutexGuard` |
| `mutable` / mutable through const | `Cell<T>` / `RefCell<T>` for deliberate interior mutability |

**Mini-project:** implement a tree with `Box` for ownership; then model a shared graph with `Rc<RefCell<Node>>` and a `Weak` parent link. **Acceptance:** explain who owns each node, why the parent is weak and how cycles are avoided. Do not reach for `Rc<RefCell<_>>` without a reason.

**Rustlings:** smart pointers, interior mutability and reference cycles.

**Quiz — Module 8**
1. Why use `Box<T>` for recursive types?
2. What is the difference between `Rc` and `Arc`?
3. Does `Arc<T>` automatically make `T` mutable?
4. When can `RefCell` panic?
5. Why use `Weak` in a parent/child graph?

| Cheat item | Recall |
|---|---|
| Heap unique owner | `Box<T>` |
| Shared single-thread | `Rc<T>` |
| Shared cross-thread | `Arc<T>` |
| Runtime borrow checking | `RefCell<T>` |
| Thread lock | `Mutex<T>` |
| Non-owning counted reference | `Weak<T>` |


# Module 9 — Modules, crates, Cargo workspaces and testing

## 9.1 Modules and visibility

A module groups related items and controls name visibility. `pub` exposes an item; without `pub`, it is private to the relevant module visibility rules. `use` brings a path into scope; it does not duplicate the item.

```rust
mod math {
    pub fn square(value: i32) -> i32 {
        value * value
    }
}

fn main() {
    println!("{}", math::square(5));
}
```

In larger applications, split modules into files (`src/math.rs` or `src/math/mod.rs` depending on style and project layout). Prefer modules organized around domain responsibilities rather than one huge file per arbitrary line count.

### Compiler-error-first: module privacy

A parent module cannot access a private item declared inside a child module.

Failing example:

```rust
mod config {
    struct Settings;
}

fn main() {
    let _settings = config::Settings; // rejected: Settings is private
}
```

Fix the visibility at the narrowest boundary that needs it:

```rust
mod config {
    pub struct Settings;
}

fn main() {
    let _settings = config::Settings;
}
```

`pub` exposes the item to the crate's other modules; `pub(crate)` is narrower when the item should remain internal to the current crate.

## 9.2 Crates and workspaces

A crate is a compilation unit. Cargo packages manage manifests and targets. A workspace groups related packages that share a lockfile and build output. Use a workspace when multiple binaries/libraries need coordinated versions or shared development.

```toml
[workspace]
resolver = "3"
members = ["crates/core", "apps/cli"]
```

Cargo resolver and workspace configuration are version-sensitive; use the Cargo Book for the exact manifest syntax supported by the installed Cargo [R12].

## 9.3 Tests

| Test type | Location | Purpose |
|---|---|---|
| Unit test | Same source file in `#[cfg(test)] mod tests` | Test private implementation details and small units |
| Integration test | `tests/*.rs` | Test public crate behavior as an external user would |
| Doc test | Rust code in documentation comments | Ensure examples in API docs compile/run as tests |
| Benchmark | Benchmark target / benchmarking tool | Measure performance; distinguish stable APIs from nightly-only or external tooling |

```rust
#[cfg(test)]
mod tests {
    use super::square;

    #[test]
    fn squares_a_value() {
        assert_eq!(square(5), 25);
    }
}
```

Useful commands:

```bash
cargo test
cargo test squares_a_value
cargo test --doc
cargo test --all-targets
cargo fmt --check
cargo clippy --all-targets -- -D warnings
```

## 9.4 Documentation and publishing readiness

Use `///` for public API documentation and `//!` for module/crate-level documentation. Document what a function guarantees, its inputs, output, error cases, panics, safety requirements and examples. A release-ready repository should include README, license, tests, formatting, lint checks, examples and a reproducible dependency lockfile for applications.

### C++ vs Rust

| C++ | Rust |
|---|---|
| Header/source namespace organization | Modules and crate roots |
| Libraries linked through build configuration | Cargo package dependencies and crate targets |
| CMake / other build systems | Cargo workspaces and manifests |
| GoogleTest / Catch2 etc. | Built-in `#[test]`, plus ecosystem test crates |

**Mini-project:** extract the word-counter logic into a library crate and keep the CLI in a binary crate. **Acceptance:** integration tests can use the public library API; unit tests cover internals; documentation examples are meaningful.

**Rustlings:** modules, visibility, tests and documentation exercises.

**Quiz — Module 9**
1. What is the difference between a package and a crate?
2. What does `pub` control?
3. Why use a workspace?
4. How do integration tests differ from unit tests?
5. What is the difference between `///` and `//!`?

| Cheat item | Recall |
|---|---|
| Organize names | `mod` |
| Expose item | `pub` |
| Import path | `use` |
| Unit tests | `#[cfg(test)]` |
| One test | `#[test]` |
| Run all tests | `cargo test` |


# Module 10 — Threads, synchronization and async

**ADVANCED CONCEPT**

## 10.1 Threads

A thread is an operating-system execution thread. `std::thread::spawn` starts a concurrent task and returns a `JoinHandle`. Joining waits for completion and returns the thread's result (or panic information).

```rust
use std::thread;

fn main() {
    let worker = thread::spawn(|| {
        println!("running in a worker thread");
    });

    worker.join().expect("worker panicked");
}
```

The closure passed to `thread::spawn` generally must satisfy `'static` because it may outlive the caller. `thread::scope` is useful when a spawned thread should borrow data that is guaranteed to outlive the scope.

### Compiler-error-first: a spawned thread cannot borrow a short-lived local

`thread::spawn` requires its closure to be `Send + 'static`, because the new thread may outlive the current stack frame.

Failing example:

```rust
use std::thread;
let message = String::from("hello");
let worker = thread::spawn(|| println!("{message}")); // borrowed value may not live long enough
worker.join().unwrap();
```

Move ownership into the thread when the worker should own the value:

```rust
use std::thread;
let message = String::from("hello");
let worker = thread::spawn(move || println!("{message}"));
worker.join().unwrap();
```

If a worker needs to borrow stack data, consider `thread::scope`, whose scope guarantees that scoped threads finish before borrowed data leaves scope.

## 10.2 Message passing with channels

Message passing transfers owned values between threads. The standard library's `mpsc` channel means multiple producers, single consumer. Sending an owned value moves it into the channel; it is not a shared reference into the sender's local stack.

```rust
use std::sync::mpsc;
use std::thread;

fn main() {
    let (sender, receiver) = mpsc::channel();
    let worker = thread::spawn(move || {
        sender.send(String::from("done")).expect("receiver dropped");
    });

    let message = receiver.recv().expect("sender disconnected");
    worker.join().expect("worker panicked");
    println!("{message}");
}
```

## 10.3 Shared state: `Arc<Mutex<T>>`

![Figure 4: Threads, channels and shared state](diagrams/concurrency.svg){width=100%}

Use channels when messages/events are a natural boundary. Use shared state with synchronization when multiple threads must access the same state. These are design alternatives, not mutually exclusive rules.

```rust
use std::sync::{Arc, Mutex};
use std::thread;

fn main() {
    let counter = Arc::new(Mutex::new(0_u32));
    let mut workers = Vec::new();

    for _ in 0..4 {
        let shared = Arc::clone(&counter);
        workers.push(thread::spawn(move || {
            let mut value = shared.lock().expect("mutex poisoned");
            *value += 1;
        }));
    }

    for worker in workers {
        worker.join().expect("worker panicked");
    }

    println!("{}", *counter.lock().expect("mutex poisoned"));
}
```

Expected final counter: `4`. The lock ensures one writer at a time. `Arc` permits shared ownership across threads; `Mutex` protects the mutation [R10, R11].

## 10.4 `Send` and `Sync`

- `Send`: ownership of a value can be transferred safely to another thread.
- `Sync`: a shared reference `&T` can be sent safely between threads; equivalently, `T` is safe to share by reference.

The compiler uses these auto traits to reject unsafe cross-thread sharing. `Rc<T>` is not thread-safe because its reference count is non-atomic; `Arc<T>` is designed for thread-safe shared ownership, subject to the contained type's constraints.

## 10.5 Async is not the same as multithreading

An `async fn` returns a `Future`. Calling it constructs a future; its body is polled when an executor/runtime drives it. `.await` suspends the current async task when the awaited future is pending, allowing the executor to schedule other work. It does not automatically create an OS thread [R13].

![Figure 5: Async future state flow](diagrams/async_state.svg){width=100%}

The core `Future` trait has `poll(self: Pin<&mut Self>, cx: &mut Context<'_>) -> Poll<Self::Output>`. Most application code does not implement or call `poll` directly; it uses `async`, `.await` and a runtime [R13].

### Standard library vs Tokio

| `std` | Tokio |
|---|---|
| OS threads, channels, blocking TCP/file I/O | Async task runtime, async I/O, timers and scheduling |
| `std::net::TcpStream` blocks the calling thread for blocking operations | `tokio::net::TcpStream` integrates with async runtime |
| No general built-in executor for arbitrary futures | Provides an executor/runtime |
| Good for simple tools and thread-based work | Useful for many concurrent I/O tasks and async services |

Tokio is a runtime crate, not a replacement for the Rust language or standard library. Async code needs an executor; the runtime also provides nonblocking I/O drivers, scheduling and timers [R14].

### C++ vs Rust

| C++ | Rust |
|---|---|
| `std::thread` | `std::thread` |
| `std::mutex` / lock guards | `Mutex<T>` and `MutexGuard` |
| `std::shared_ptr` | `Arc<T>` |
| Thread-safe callable constraints | `Send` / `Sync` trait bounds |
| C++20 coroutines + runtime/library | `async`/`await` + `Future` + chosen runtime such as Tokio |

**Mini-project:** multithreaded file scanner. Split independent paths across workers, count matches and send result messages back to one consumer. **Acceptance:** no data races; errors are returned/reported; workers are joined; result ordering is deterministic after collection/sort.

**Rustlings:** threads, channels, `Arc`, `Mutex`, `Send` / `Sync` and async basics.

**Quiz — Module 10**
1. What does `JoinHandle::join` do?
2. Why does `thread::spawn` require captured values to be safe for the spawned thread's lifetime?
3. What does mpsc stand for?
4. Compare `Send` and `Sync`.
5. Does `async fn` automatically start a thread?

| Cheat item | Recall |
|---|---|
| Spawn thread | `thread::spawn` |
| Wait for thread | `.join()` |
| Scoped threads | `thread::scope` |
| Channel | `std::sync::mpsc` |
| Shared ownership | `Arc<T>` |
| Exclusive lock | `Mutex<T>` |
| Async computation | `Future` |
| Runtime | Tokio or another executor |


# Module 11 — Unsafe Rust and FFI

## 11.1 `unsafe` does not mean “turn off Rust safety”

`unsafe` permits a limited set of operations that the compiler cannot fully verify, such as dereferencing raw pointers, calling unsafe functions, accessing certain mutable statics and implementing unsafe traits. It does **not** suspend all borrow checking, type checking or drop behavior. The programmer must uphold the safety invariants and keep safe callers from triggering undefined behavior [R15].

### Compiler-error-first: raw pointer dereference

A raw pointer cannot be dereferenced in safe Rust. The operation must appear in an `unsafe` block, but placing it there does not prove the pointer is valid.

```rust
let value = 42;
let pointer: *const i32 = &value;

// NOT EXECUTED: unsafe operation example
let copied = unsafe { *pointer };
println!("{copied}");
```

The programmer must guarantee that the pointer is aligned, valid for reads, points to an initialized value and is not used in a way that violates aliasing/mutability rules. The Rust Reference's undefined-behavior list is not a complete checklist; unsafe code must be reviewed carefully [R15].

## 11.2 Raw pointers

| Type | Meaning |
|---|---|
| `*const T` | Raw pointer to `T` through a const-qualified pointer |
| `*mut T` | Raw mutable pointer to `T` |
| `&T` | Valid shared reference with compiler-enforced rules |
| `&mut T` | Valid exclusive mutable reference with compiler-enforced rules |

Raw pointers may be null or dangling; creating a raw pointer is not the same as dereferencing it. Keep raw-pointer logic small and isolate it behind a safe API with documented invariants.

## 11.3 FFI and the C ABI

Foreign Function Interface (FFI) allows Rust code to call functions written in C or another compatible ABI. The signature, calling convention, data layout, ownership, nullability, string encoding and error behavior must match the foreign function exactly.

Rust 2024 requires `unsafe extern` blocks. Individual declarations may be marked `safe` only when calling them is safe for every input satisfying the declared type; otherwise callers must use `unsafe` [R16].

```rust
use std::ffi::c_int;

#[link(name = "c")]
unsafe extern "C" {
    // C abs is safe for this example input (-42), not for every possible c_int:
    // C abs(INT_MIN) is not representable and has undefined behavior.
    unsafe fn abs(value: c_int) -> c_int;
}

fn main() {
    let result = unsafe { abs(-42) };
    println!("{result}");
}
```

The exact FFI declaration must match the platform's C library. The example uses the C `abs` function only to illustrate syntax. Do not copy the signature for unrelated APIs without checking the header and ABI. **bindgen** can generate Rust declarations from C headers, but generated bindings still require review: it cannot prove that ownership, nullability, thread-safety and semantic contracts are correct.

### C++ vs Rust

| C++ | Rust |
|---|---|
| Raw pointer operations are broadly available | Raw-pointer dereference is confined to `unsafe` |
| C-compatible declarations / `extern "C"` | `unsafe extern "C"` in Rust 2024 |
| Undefined behavior is a language-level failure | Same; `unsafe` does not make UB acceptable |
| Manual wrapper discipline | Prefer a small safe wrapper around a reviewed unsafe boundary |

**Mini-project:** call one well-documented C library function. **Acceptance:** signature checked against the header; C ABI is correct; pointer/string ownership is explicit; unsafe block is minimal; safe wrapper documents preconditions.

**Rustlings:** unsafe operations and FFI only after the safe ownership model is solid.

**Quiz — Module 11**
1. What operations does `unsafe` permit?
2. Does `unsafe` disable the borrow checker?
3. What must be true before dereferencing a raw pointer?
4. What does `extern "C"` specify?
5. Why are Rust 2024 extern blocks marked `unsafe`?

| Cheat item | Recall |
|---|---|
| Raw const pointer | `*const T` |
| Raw mutable pointer | `*mut T` |
| Explicit unsafe operation region | `unsafe { ... }` |
| Foreign ABI | `extern "C"` |
| Rust 2024 extern block | `unsafe extern "C" { ... }` |


# Module 12 — Systems projects and architecture choices

### Compiler-error-first: using a method without the required trait

A project may fail to compile because an operation is available only when a trait is implemented and in scope. For example, sorting a slice requires the element type to implement `Ord`:

```rust
#[derive(Debug)]
struct Process { priority: u8 }

let mut jobs = [Process { priority: 2 }, Process { priority: 1 }];
jobs.sort(); // rejected: Process does not implement Ord
```

For a domain type, define the intended ordering explicitly rather than deriving it without considering semantics:

```rust
#[derive(Debug, Eq, PartialEq, Ord, PartialOrd)]
struct Process { priority: u8 }
```

This example orders by `priority` because it is the only field. For multi-field types, a manual comparison may be clearer and safer.

## 12.1 Project ladder

| Project | Main Rust concepts | Acceptance criteria |
|---|---|---|
| Mini grep | CLI args, files, `Path`, iterators, errors | Search recursively or in one file; case option; useful error messages; tests |
| Word-count CLI | `std::env`, `fs`, `HashMap`, borrowing, sort | Included project; deterministic top-N output; tested count logic |
| TCP echo/chat server | `std::net`, threads/channels, framing, errors | Loopback-only first; clients handled safely; explicit shutdown/error behavior |
| Tiny shell | `std::process::Command`, paths, parsing | Execute programs with argument arrays; no shell-string injection |
| HTTP server | TCP, parsing, protocol correctness; later Tokio/Axum | Request limits, proper response framing, tests |
| Ray tracer | ownership, traits, math, parallelism | deterministic render tests; benchmark; no unnecessary clones |
| Terminal app | Crossterm, Ratatui, events, state management | Raw/alternate screen restored on exit or error |
| GPU/graphics app | wgpu, buffers, shaders, async resource setup | Validate adapter/device, buffer lifetime, shader errors and frame loop |

## 12.2 Your Crossterm + Ratatui mental model

Your earlier analogy is close, with one refinement:

- **Crossterm** provides terminal control and event handling: raw mode, alternate screen, keyboard/mouse events, cursor commands and terminal operations.
- **Ratatui** is the UI layout/rendering library: it builds widgets and draws them through a backend abstraction.
- **`CrosstermBackend`** is the adapter that lets Ratatui render through Crossterm. It is a Ratatui backend implementation, not the whole Crossterm crate [R17, R18].

```text
Application state / event loop
       |                         keyboard / mouse events
       v                                  ^
Ratatui Terminal + widgets                 | Crossterm event API
       |
CrosstermBackend
       |
Terminal emulator
```

Ratatui's backend abstraction can also target other backends. The application usually manages raw mode, alternate screen and event reads through Crossterm while Ratatui handles layout and drawing [R17]. Use a cleanup guard or reliable error-handling path so the terminal is restored if the application exits unexpectedly.

## 12.3 Crates to know

A **crate** is compiled Rust code; a **library crate** provides APIs, and an application crate uses dependencies through Cargo. A “framework” is an architectural style of library/ecosystem, not a separate Rust language construct.

| Crate / ecosystem | Use it for | When to learn it |
|---|---|---|
| `clap` | CLI parsing, help and subcommands | After the std-only CLI works |
| `serde` | Serialization / deserialization | Config, JSON, network protocols |
| `thiserror` | Derive structured library errors | When hand-written error boilerplate grows |
| `anyhow` | Application-level error context | CLI/application boundaries |
| `tracing` | Structured logs and spans | Services and async apps |
| `tokio` | Async runtime, async I/O and tasks | Networking and concurrent I/O |
| `axum` | HTTP services on Tokio ecosystem | After understanding TCP/HTTP basics |
| `reqwest` | HTTP client | API clients and integrations |
| `ratatui` + `crossterm` | Terminal user interfaces | Your current TUI direction |
| `rayon` | Data-parallel iterators | CPU-bound parallel workloads |
| `wgpu` | Cross-platform GPU API | After resource, buffer and shader fundamentals |
| `criterion` | Microbenchmarks | When a performance question exists |
| `proptest` | Property-based testing | Algorithm/data-structure correctness |

Avoid adding a crate just because it is popular. First build the smallest correct version with `std`, then identify what the crate removes or improves. Pin resolved dependencies in `Cargo.lock` for reproducible application builds. Use `cargo add` and `cargo tree` to inspect dependency choices; consult the crate's current docs before relying on a version-specific API.

## 12.4 Suggested capstones

**Capstone A — local file indexer**

- Walk a directory tree using `std::fs` and `std::path`.
- Filter extensions and ignore configured folders.
- Process files in worker threads.
- Return results through a channel.
- Store an index in `HashMap` or `BTreeMap`.
- Add JSON export with Serde after the std-only core works.
- Add tests for unreadable paths, empty folders and duplicate terms.

**Capstone B — terminal process monitor**

- Use a loop/event architecture.
- Crossterm handles terminal mode and events.
- Ratatui renders tables, bars and status widgets.
- Separate application state from drawing code.
- Ensure terminal cleanup occurs on success, error and panic.
- Add keyboard navigation and a search/filter feature.

**Optional capstone C — small game (Macroquad or Bevy)**

- Start with a minimal 2D game loop; do not begin with a large 3D architecture.
- Separate input, world state, update logic and rendering.
- Use owned game entities/components; avoid shared mutable state until required.
- Add deterministic tests for movement, collisions or score rules.
- Use Macroquad for a smaller immediate-mode 2D start, or Bevy when learning an ECS architecture is itself a goal.

**Optional capstone D — TCP chat server**

- Start with `std::net::TcpListener` on loopback.
- Define message framing and line limits.
- Add one worker per client or a bounded worker pool.
- Use channels for server events.
- Later compare a thread-per-connection design with Tokio async I/O.

### C++ vs Rust

| C++ | Rust |
|---|---|
| CLI: CLI11 / `getopt` / custom parser | `clap` |
| JSON: nlohmann/json | `serde` + `serde_json` |
| Async: Asio | Tokio ecosystem |
| Terminal: ncurses / FTXUI | Ratatui + backend such as Crossterm |
| GPU: Vulkan / CUDA wrappers | `wgpu`, CUDA bindings or native FFI depending on requirement |

**Quiz — Module 12**
1. Why should a CLI parse arguments rather than hard-code file paths?
2. Why is a TCP server a systems project rather than just a loop over strings?
3. Which crate handles Ratatui rendering through Crossterm?
4. When is Tokio preferable to blocking `std::net`?
5. Why should a portfolio project include tests, README and a clear build command?

| Cheat item | Recall |
|---|---|
| CLI and serialization | `clap`, `serde` |
| Async and network | `tokio`, `axum`, `reqwest` |
| Terminal interface | `ratatui` + `crossterm` |
| Parallel CPU and GPU | `rayon`, `wgpu` |

---

# Standard library reference — understand `std` before memorizing modules

## 13.1 What exactly is `std`?

`std` is Rust's **standard library crate**. It provides modules, types, traits, functions, macros and constants commonly needed by applications. A module is a namespace/organization boundary inside a crate. A type is a data definition; a trait describes behavior; a function performs an operation.

![Figure 6: Rust path anatomy](diagrams/std_map.svg){width=78%}

For example:

```rust
use std::collections::HashMap;

let mut scores: HashMap<String, u32> = HashMap::new();
scores.insert("Aditi".to_string(), 95);
```

Read the path as:

| Part | Meaning |
|---|---|
| `std` | Standard-library crate |
| `collections` | Module inside `std` |
| `HashMap` | Public type inside that module |
| `HashMap::new()` | Associated function used to construct a value |
| `scores.insert(...)` | Method called on a value |

`std::num` is a **module**, not a separate crate and not one type. It contains numeric-related types, traits and utilities such as `Wrapping`, `Saturating`, `ParseIntError`, `NonZero*` types, and numeric trait support. Use the module index to inspect its current contents [R19].

### `core`, `alloc` and `std`

| Crate | Purpose |
|---|---|
| `core` | Fundamental language/library types that do not require heap allocation or OS services |
| `alloc` | Heap allocation and allocation-backed types such as `Vec` and `String` |
| `std` | `core` + allocation support + OS-facing facilities such as files, threads and networking |

A `no_std` program does not automatically mean “no heap”; it can use `alloc` if the platform supplies an allocator. It means the normal `std` crate is not linked.

## 13.2 Main modules — in your current study order

| Order | Module | What it contains | Common types / functions | Use it when |
|---:|---|---|---|---|
| 1 | `std::io` (quick recap) | Input/output traits and helpers | `Read`, `Write`, `BufRead`, `BufReader`, `BufWriter`, `stdin`, `stdout` | Console, files, streams and byte I/O |
| 2 | `std::fs` (quick recap) | Filesystem operations | `File`, `read_to_string`, `write`, `read_dir`, `metadata` | Read/write files and directories |
| 3 | `std::path` (quick recap) | Platform-aware path handling | `Path`, `PathBuf`, `Component` | Join paths and inspect path components |
| 4 | `std::collections` (quick recap) | General data structures | `VecDeque`, `HashMap`, `HashSet`, `BTreeMap`, `BTreeSet`, `BinaryHeap` | Store and query groups of values |
| 5 | `std::net` | Blocking TCP/UDP primitives | `TcpListener`, `TcpStream`, `UdpSocket`, `SocketAddr` | Simple network clients and servers |
| 6 | `std::thread` | OS thread APIs | `spawn`, `scope`, `JoinHandle`, `sleep`, `current` | Parallel work and blocking concurrency |
| 7 | `std::sync` | Synchronization primitives | `Arc`, `Mutex`, `RwLock`, `Condvar`, `OnceLock`, `mpsc` | Safe shared state and message passing |
| 8 | `std::future` | Core async abstraction | `Future`, `Ready`, `poll_fn` | Understand async computations; not a runtime |
| 9 | `std::fmt` | Formatting traits | `Display`, `Debug`, `Formatter`, `Write` | Custom formatting and error messages |
| 10 | `std::cmp` | Comparisons and ordering | `Ordering`, `PartialEq`, `Eq`, `PartialOrd`, `Ord`, `min`, `max` | Sorting and comparison contracts |
| 11 | `std::error` | Error interfaces | `Error` | Custom errors and source chains |
| 12 | `std::convert` | Conversion traits | `From`, `Into`, `TryFrom`, `TryInto`, `AsRef`, `AsMut` | Convert between related types |
| 13 | `std::mem` | Memory-related utilities | `size_of`, `align_of`, `swap`, `replace`, `take`, `needs_drop` | Move values, inspect layout and control drop behavior |
| 14 | `std::process` | Process management | `Command`, `Child`, `Stdio`, `exit` | Launch and control external programs |
| 15 | `std::time` | Time and duration | `Duration`, `Instant`, `SystemTime` | Measure elapsed time and represent durations |

## 13.3 `io`, `fs` and `path` work together

```rust {.keep}
use std::fs;
use std::io;
use std::path::Path;

fn load_text(path: &Path) -> io::Result<String> {
    fs::read_to_string(path)
}
```

- `Path` is a borrowed path view; it does not own the path string.
- `PathBuf` owns a path buffer and can be modified with methods such as `push`.
- `fs::read_to_string` reads a file as UTF-8 text and returns an I/O `Result`.
- `File` plus `BufReader` is preferable when processing a large file incrementally rather than reading the entire file into memory.
- `Read` reads bytes; `BufRead` adds buffered operations such as `read_line`; `Write` sends bytes to a destination [R20, R21].

## 13.4 Other important modules

| Module | Useful items | What to remember |
|---|---|---|
| `std::env` | `args`, `args_os`, `var`, `current_dir` | Environment and command-line inputs |
| `std::string` | `String`, `FromUtf8Error` | Owned UTF-8 strings |
| `std::str` | string-slice utilities and parsing | Operations on `str` / `&str` |
| `std::iter` | `Iterator`, `IntoIterator`, `FromIterator` | Iterator behavior and adapters |
| `std::option` | `Option`, `Some`, `None` | Optional values |
| `std::result` | `Result`, `Ok`, `Err` | Fallible computations |
| `std::num` | `NonZero*`, `Wrapping`, `Saturating`, parse error types | Numeric helper types and checked/wrapped operations |
| `std::ops` | `Deref`, `Drop`, `Add`, `Index`, range types | Operator and dereference behavior |
| `std::rc` | `Rc`, `Weak` | Single-thread shared ownership |
| `std::cell` | `Cell`, `RefCell`, `OnceCell` | Single-thread interior mutability |
| `std::pin` | `Pin` | Pinning guarantees needed by some self-referential/future types |
| `std::task` | `Context`, `Poll`, `Waker` | Async task polling interface |
| `std::ffi` | `c_char`, `c_int`, `CString`, `CStr`, `OsStr` | Interoperability with C and OS strings |
| `std::ptr` | Raw-pointer utilities | Low-level pointer operations; unsafe rules apply |
| `std::hash` | `Hash`, `Hasher` | Hash-based collection requirements |
| `std::marker` | `Copy`, `Send`, `Sync`, `PhantomData` | Marker traits/types used by the type system |
| `std::os` | OS-specific extensions | Platform-specific APIs under target modules |
| `std::panic` | `catch_unwind`, panic hooks | Panic boundary and diagnostics; not general error handling |

### Important distinction: `String` vs `str`, `PathBuf` vs `Path`

| Owned type | Borrowed view | Why two forms exist |
|---|---|---|
| `String` | `str` / `&str` | A value owns UTF-8 storage; a slice views existing storage |
| `PathBuf` | `Path` / `&Path` | A value owns path data; a path slice views it |
| `Vec<T>` | `[T]` / `&[T]` | A value owns resizable storage; a slice views a range |

The borrowed form is often the better function parameter because the caller can pass an owned object or a slice without transferring ownership.

## 13.5 `fmt`, `cmp`, `error`, `convert` and `mem`

### Formatting — `std::fmt`

- `Debug` (`{:?}`) is for programmer inspection.
- `Display` (`{}`) is for user-facing output.
- Implement `Display` for your error type; implement `Error` when it participates in an error chain.
- Formatting macros include `format!`, `write!`, `writeln!`, `print!`, `println!`, `eprint!` and `eprintln!`.

### Comparisons — `std::cmp`

`PartialEq` / `Eq` express equality. `PartialOrd` / `Ord` express ordering. A total order must consistently compare all values; floating-point values have NaN, so `f32` / `f64` implement `PartialOrd`, not `Ord`. `Ordering` has `Less`, `Equal` and `Greater`.

### Errors — `std::error`

`Error` is a trait built on `Debug` and `Display`; its `source()` method can expose a lower-level cause. Keep errors meaningful: add context at a boundary, preserve the underlying source when useful, and avoid hiding the original error [R22].

### Conversions — `std::convert`

| Trait | Meaning |
|---|---|
| `From<T> for U` | Infallible conversion from T to U |
| `Into<U> for T` | Consuming conversion into U; often provided through `From` |
| `TryFrom<T> for U` | Fallible conversion into U |
| `TryInto<U> for T` | Fallible conversion; often provided through `TryFrom` |
| `AsRef<T>` | Cheap reference conversion/view |
| `AsMut<T>` | Cheap mutable-reference conversion/view |

Prefer implementing `From<T>` when conversion cannot fail; implement `TryFrom<T>` if validation can fail. Avoid arbitrary `as` casts when range/truncation semantics are not what you intend.

### Memory utilities — `std::mem`

| Item | Purpose |
|---|---|
| `size_of::<T>()` | Size of T in bytes |
| `align_of::<T>()` | Required alignment of T |
| `swap(a, b)` | Exchange values |
| `replace(slot, value)` | Replace a value and return the old one |
| `take(slot)` | Replace with `Default::default()` and return old value |
| `needs_drop::<T>()` | Whether dropping T may need drop glue |
| `drop(value)` | Explicitly end a value's lifetime now |
| `forget(value)` | Prevent destructor execution; can leak resources, so use only with a sound reason |

`size_of::<String>()` is the size of the `String` handle, not the size of its heap buffer. To reason about allocations, measure/inspect the owned data separately.

## 13.6 `net`, `thread`, `sync`, `future`, `process` and `time`

| Module | Starting point | Practical example |
|---|---|---|
| `std::net` | `TcpListener::bind`, `incoming`, `TcpStream::connect` | Local TCP echo server/client |
| `std::thread` | `thread::spawn`, `thread::scope`, `JoinHandle` | Run independent file-processing jobs |
| `std::sync` | `mpsc`, `Arc`, `Mutex`, `RwLock`, `OnceLock` | Send messages or protect shared state |
| `std::future` | `Future`, `Poll`, `Context` | Understand what `.await` drives |
| `std::process` | `Command::new`, `.arg`, `.args`, `.status`, `.output`, `.spawn` | Run a tool and inspect exit/output |
| `std::time` | `Instant::now`, `elapsed`, `Duration` | Measure runtime, enforce timeout calculations |

Use `Command::new(program).args([...])` rather than concatenating untrusted input into a shell command string. Passing program and arguments separately avoids shell parsing/injection behavior in the normal `Command` API.

### C++ standard library vs Rust standard library

| C++ | Rust |
|---|---|
| `<iostream>`, `<fstream>` | `std::io`, `std::fs` |
| `<filesystem>` | `std::path`, `std::fs` |
| `<vector>`, `<deque>` | `Vec<T>`, `VecDeque<T>` |
| `<unordered_map>`, `<map>` | `HashMap<K,V>`, `BTreeMap<K,V>` |
| `<thread>`, `<mutex>` | `std::thread`, `std::sync` |
| `<chrono>` | `std::time` |
| `<format>`, stream formatting | `std::fmt`, formatting macros |
| `<system_error>` / exceptions | `std::io::Error`, `std::error::Error`, `Result<T,E>` |

**Mini-project:** build a file-statistics CLI using `std::env`, `std::path`, `std::fs`, `std::io`, `std::collections` and `std::time`. **Acceptance:** handles a missing path, reports file size and word count, uses `Path`/`PathBuf` correctly, and returns errors rather than panicking on expected I/O failures.

**Quiz — Module 13**
1. What is `std`: a crate, module or type?
2. What does the path `std::collections::HashMap` identify?
3. What is the difference between `Path` and `PathBuf`?
4. What is the role of `std::future`, and why is it not a full runtime?
5. What does `std::num` contain, and why is it not a separate crate?

| Cheat item | Recall |
|---|---|
| Standard library crate | `std` |
| File I/O | `std::fs`, `std::io` |
| Path view / owner | `Path` / `PathBuf` |
| Collections | `std::collections` |
| Network | `std::net` |
| Threads / sync | `std::thread`, `std::sync` |
| Error trait | `std::error::Error` |
| Conversion traits | `std::convert` |
| Memory utilities | `std::mem` |

---

# Quick reference — commands, compiler messages and project checklist

## Cargo command sheet

| Command | Use |
|---|---|
| `cargo new app` | Create a new package |
| `cargo check` | Fast compile/type check |
| `cargo build --release` | Optimized build |
| `cargo run -- arg1` | Run with program arguments |
| `cargo test` | Run tests |
| `cargo test name` | Filter tests by name |
| `cargo fmt` | Format |
| `cargo fmt --check` | Verify formatting without changing files |
| `cargo clippy --all-targets -- -D warnings` | Lints; fail on warnings |
| `cargo tree` | Inspect dependency graph |
| `cargo doc --open` | Generate/open docs |
| `cargo update` | Update lockfile resolution within manifest constraints |
| `rustup update stable` | Update stable toolchain |
| `rustup component add rust-analyzer` | Add editor language server component |

## Compiler diagnostics worth learning

| Code / message family | Usually indicates | First thing to inspect |
|---|---|---|
| E0382 use of moved value | Ownership moved | Find the move; choose borrow, clone or new owner |
| E0502 conflicting borrow | Shared/mutable borrow overlap | Find last use of shared borrow and mutable borrow region |
| E0596 cannot borrow as mutable | Binding/reference not mutable | Check `mut` on binding and `&mut` permission |
| E0106 missing lifetime specifier | Output/reference relationship unclear | Identify which input reference the output borrows from |
| E0277 trait bound not satisfied | Operation requires an unimplemented trait | Add an appropriate bound or choose a supported operation |
| E0308 mismatched types | Expected and actual types differ | Read the expected/found type pair |
| E0499 multiple mutable borrows | More than one mutable borrow overlaps | Reduce borrow scope or change data ownership/API |
| E0599 method not found | Method unavailable for this type / trait not in scope | Check receiver type, trait bounds and imports |

Diagnostic wording can change between compiler releases. Read the whole diagnostic and suggested source span rather than memorizing the prose.

## Project-quality checklist

- [ ] `cargo fmt --check` passes.
- [ ] `cargo clippy --all-targets --all-features -- -D warnings` passes or every exception is explained.
- [ ] `cargo test` passes.
- [ ] Errors are returned or handled intentionally; no unexplained `unwrap()` in expected failure paths.
- [ ] Ownership and lifetimes are simple; clones have a reason.
- [ ] Public APIs have useful documentation.
- [ ] External dependencies are justified and `Cargo.lock` is committed for applications.
- [ ] README explains purpose, build/run commands and examples.
- [ ] Unsafe blocks are minimal and document their safety invariants.
- [ ] Network listeners bind to intended interfaces; local exercises use loopback by default.

## Changelog

| Version / date | Change |
|---|---|
| 1.0 · 20 Dec 2026 | First Rust pilot; follows the supplied 13-module roadmap, adds a current-level starting point, standard-library module reference, Crossterm/Ratatui clarification, code examples, mini-projects, quizzes, and an std-only word-count Cargo project. |
| 1.1 · 21 Dec 2026 | Rebuilt using the supplied `create_pdf.zip` educational-PDF skill: explicit coverage matrix, warm editorial design, larger print type, numbered SVG figures, expanded FizzBuzz/bank-account/generic-stack/game examples, page-level audit, bookmarks, and reproducible build scripts. |

## Limitations and verification register

| Item | Status |
|---|---|
| Roadmap source | Based on the supplied archived `2_Rust_prompt.md` and subsequent Rust-learning context. No separate university Rust syllabus was supplied. Coverage is recorded in `coverage_matrix.json` and `coverage_report.md`. |
| Rust compiler execution | **NOT EXECUTED.** `rustc`, `cargo`, `rustfmt`, Clippy and rust-analyzer were not installed in the build environment. Rust code files are supplied for local compilation. |
| Representative compiler errors | Illustrative diagnostics, not captured outputs from this build. Error codes/messages may vary slightly by compiler release. |
| Python reference check | Executed with Python 3.13.5; verifies sample word-count output and a worker-count invariant only. It does not compile Rust. |
| Crate APIs | Current official docs were consulted for Rustlings, Tokio and Ratatui/Crossterm concepts. External crate versions are deliberately not hard-pinned in the snippets; resolve and lock versions in each project. |
| Rust toolchain version | Rust 1.100.0 stable announced 12 Nov 2026; edition 2024 used. User's installed toolchain must be checked locally. |

## References — official and primary sources

- [R1] Rust Release Team, *Announcing Rust 1.100.0*, 12 Nov 2026. <https://blog.rust-lang.org/2026/11/12/Rust-1.100.0/>
- [R2] *The Rust Programming Language* (The Book), current online edition. <https://doc.rust-lang.org/book/>
- [R3] Rustup, *Install Rust*. <https://rust-lang.org/install>
- [R4] Arch Linux package database, *rustup* (package record dated 18 Dec 2026). <https://archlinux.org/packages/extra/x86_64/rustup/>
- [R5] Rustlings, *Setup and Installation*. <https://rustlings.rust-lang.org/setup/>
- [R6] Rustlings official project. <https://rustlings.rust-lang.org/>
- [R7] Rust standard library, `std::error::Error`. <https://doc.rust-lang.org/std/error/trait.Error.html>
- [R8] `thiserror` and `anyhow` crate documentation. <https://docs.rs/thiserror/latest/thiserror/> · <https://docs.rs/anyhow/latest/anyhow/>
- [R9] Rust standard library, `std::collections`. <https://doc.rust-lang.org/std/collections/>
- [R10] Rust standard library, `std::sync::Arc`. <https://doc.rust-lang.org/std/sync/struct.Arc.html>
- [R11] Rust standard library, `std::sync::Mutex`. <https://doc.rust-lang.org/std/sync/struct.Mutex.html>
- [R12] The Cargo Book. <https://doc.rust-lang.org/cargo/>
- [R13] Rust standard library, `std::future::Future`. <https://doc.rust-lang.org/std/future/trait.Future.html>
- [R14] Tokio, *Tutorial* and async runtime documentation. <https://tokio.rs/tokio/tutorial>
- [R15] The Rust Reference, *Behavior considered undefined*. <https://doc.rust-lang.org/reference/behavior-considered-undefined.html>
- [R16] Rust Edition Guide, *Unsafe extern blocks* (Rust 2024). <https://doc.rust-lang.org/edition-guide/rust-2024/unsafe-extern.html>
- [R17] Ratatui, *Backends*. <https://ratatui.rs/concepts/backends/>
- [R18] `ratatui::backend::CrosstermBackend` documentation. <https://docs.rs/ratatui/latest/ratatui/backend/struct.CrosstermBackend.html>
- [R19] Rust standard library module index. <https://doc.rust-lang.org/std/>
- [R20] Rust standard library, `std::io`. <https://doc.rust-lang.org/std/io/>
- [R21] Rust standard library, `std::net::TcpListener` and `TcpStream`. <https://doc.rust-lang.org/std/net/struct.TcpListener.html> · <https://doc.rust-lang.org/std/net/struct.TcpStream.html>
- [R22] Rust standard library, `std::fmt`. <https://doc.rust-lang.org/std/fmt/>

---

**End of Rust pilot guide.** Start with Module 2 if ownership is still uncertain; otherwise use Module 4 and the Standard Library Reference as the next focused study section.
