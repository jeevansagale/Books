// NOT EXECUTED in this environment: rustc/cargo are unavailable.
#[derive(Debug)]
struct Stack<T> {
    items: Vec<T>,
}

impl<T> Stack<T> {
    fn new() -> Self {
        Self { items: Vec::new() }
    }

    fn push(&mut self, value: T) {
        self.items.push(value);
    }

    fn pop(&mut self) -> Option<T> {
        self.items.pop()
    }

    fn peek(&self) -> Option<&T> {
        self.items.last()
    }

    fn is_empty(&self) -> bool {
        self.items.is_empty()
    }
}

fn main() {
    let mut values = Stack::new();
    values.push("ownership");
    values.push("borrowing");
    println!("top: {:?}", values.peek());
    println!("pop: {:?}", values.pop());
}

#[cfg(test)]
mod tests {
    use super::Stack;

    #[test]
    fn is_lifo_and_handles_empty() {
        let mut stack = Stack::new();
        assert_eq!(stack.pop(), None);
        stack.push(10);
        stack.push(20);
        assert_eq!(stack.peek(), Some(&20));
        assert_eq!(stack.pop(), Some(20));
        assert_eq!(stack.pop(), Some(10));
        assert!(stack.is_empty());
    }
}
