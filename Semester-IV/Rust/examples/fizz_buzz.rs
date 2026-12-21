// NOT EXECUTED in this environment: rustc/cargo are unavailable.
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

fn main() {
    for output in fizz_buzz(15) {
        println!("{output}");
    }
}
