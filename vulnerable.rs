// vulnerable.rs
use std::process::Command;

// ❌ VULNERABLE: Command injection
fn run_command(user_input: &str) {
    Command::new(user_input).spawn().unwrap();
}

// ❌ VULNERABLE: Unsafe block
fn unsafe_operation(ptr: *mut i32) {
    unsafe {
        *ptr = 42;
    }
}

// ❌ VULNERABLE: unwrap() can panic
fn risky_unwrap(value: Option<i32>) -> i32 {
    value.unwrap()
}

// ❌ VULNERABLE: expect() can panic
fn risky_expect(value: Result<i32, &str>) -> i32 {
    value.expect("This should not happen")
}

// ❌ VULNERABLE: transmute is dangerous
fn dangerous_transmute(x: u64) -> f64 {
    unsafe { std::mem::transmute(x) }
}

fn main() {
    println!("Vulnerable Rust code for testing");
}
