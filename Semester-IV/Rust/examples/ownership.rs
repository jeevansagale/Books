// NOT EXECUTED in this environment: rustc/cargo are unavailable.
fn take_ownership(value: String) {
    println!("received: {value}");
}

fn print_length(value: &str) {
    println!("length: {}", value.len());
}

fn append_suffix(value: &mut String) {
    value.push_str(" language");
}

fn main() {
    let title = String::from("Rust");
    print_length(&title); // shared borrow: caller keeps ownership
    take_ownership(title.clone()); // clone creates a separate owned String

    let mut phrase = String::from("systems");
    append_suffix(&mut phrase); // one mutable borrow
    println!("{phrase}");
}
