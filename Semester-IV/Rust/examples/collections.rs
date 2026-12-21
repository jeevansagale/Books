// NOT EXECUTED in this environment: rustc/cargo are unavailable.
use std::collections::{HashMap, HashSet, VecDeque};

fn main() {
    let mut values = vec![10, 20, 30];
    values.push(40);
    let first = values.first(); // Option<&i32>; no indexing panic

    let mut queue = VecDeque::new();
    queue.push_back("first");
    queue.push_back("second");
    queue.push_back("third");
    let next = queue.pop_front();

    let unique: HashSet<&str> = ["rust", "systems", "rust"].into_iter().collect();

    let mut frequencies = HashMap::new();
    for word in ["rust", "systems", "rust"] {
        *frequencies.entry(word).or_insert(0usize) += 1;
    }

    println!("first={first:?}; next={next:?}; unique={unique:?}; counts={frequencies:?}");
}
