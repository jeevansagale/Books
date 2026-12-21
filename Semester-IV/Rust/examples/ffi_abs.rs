// NOT EXECUTED in this environment: rustc/cargo are unavailable.
use std::ffi::c_int;

// Rust 2024 requires an unsafe extern block.
#[link(name = "c")]
unsafe extern "C" {
    // The C abs function accepts and returns a C int.
    unsafe fn abs(value: c_int) -> c_int;
}

fn main() {
    // SAFETY: -42 is representable after taking its absolute value.
    let absolute = unsafe { abs(-42) };
    println!("{absolute}");
}
