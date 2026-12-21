// NOT EXECUTED in this environment: rustc/cargo are unavailable.
// The returned reference cannot outlive either input reference.
fn longer<'a>(left: &'a str, right: &'a str) -> &'a str {
    if left.len() >= right.len() { left } else { right }
}

struct TextExcerpt<'a> {
    part: &'a str,
}

fn main() {
    let source = String::from("borrowed text from an owned String");
    let excerpt = TextExcerpt { part: &source[..8] };
    println!("{}", longer(excerpt.part, "Rust"));
}
