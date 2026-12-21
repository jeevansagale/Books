// NOT EXECUTED in this environment: rustc/cargo are unavailable.
trait Summary {
    fn summary(&self) -> String;
}

struct Article {
    title: String,
    author: String,
}

impl Summary for Article {
    fn summary(&self) -> String {
        format!("{} by {}", self.title, self.author)
    }
}

fn print_summary(item: &impl Summary) {
    println!("{}", item.summary());
}

fn largest<T: Ord>(items: &[T]) -> Option<&T> {
    items.iter().max()
}

fn main() {
    let article = Article {
        title: "Ownership in Practice".into(),
        author: "Rust learner".into(),
    };
    print_summary(&article);
    println!("largest={:?}", largest(&[4, 9, 2]));
}
