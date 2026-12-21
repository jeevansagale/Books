// NOT EXECUTED in this environment: rustc/cargo are unavailable.
// Cargo.toml dependency:
// tokio = { version = "1", features = ["macros", "rt-multi-thread", "time"] }

#[tokio::main]
async fn main() {
    let task = async {
        tokio::time::sleep(std::time::Duration::from_millis(100)).await;
        "finished"
    };

    println!("{}", task.await);
}
