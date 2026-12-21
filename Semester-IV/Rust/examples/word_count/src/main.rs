// NOT EXECUTED in this environment: rustc/cargo are unavailable.
use std::collections::HashMap;
use std::env;
use std::error::Error;
use std::fs;
use std::io;
use std::path::PathBuf;

fn count_words(contents: &str) -> HashMap<String, usize> {
    let mut counts = HashMap::new();

    for raw_word in contents.split_whitespace() {
        let word = raw_word
            .trim_matches(|character: char| !character.is_alphanumeric())
            .to_lowercase();

        if !word.is_empty() {
            *counts.entry(word).or_insert(0) += 1;
        }
    }

    counts
}

fn run() -> Result<(), Box<dyn Error>> {
    let mut arguments = env::args_os();
    let _program_name = arguments.next();

    let Some(input) = arguments.next() else {
        return Err(io::Error::new(
            io::ErrorKind::InvalidInput,
            "usage: rust_std_toolbox <text-file>",
        )
        .into());
    };

    let path = PathBuf::from(input);
    let contents = fs::read_to_string(&path)?;
    let mut counts: Vec<(String, usize)> = count_words(&contents).into_iter().collect();

    counts.sort_by(|left, right| {
        right
            .1
            .cmp(&left.1)
            .then_with(|| left.0.cmp(&right.0))
    });

    println!("File: {}", path.display());
    for (word, count) in counts.iter().take(10) {
        println!("{count:>4}  {word}");
    }

    Ok(())
}

fn main() {
    if let Err(error) = run() {
        eprintln!("error: {error}");
        std::process::exit(2);
    }
}

#[cfg(test)]
mod tests {
    use super::count_words;

    #[test]
    fn counts_words_without_case_differences() {
        let counts = count_words("Rust rust, ownership!");
        assert_eq!(counts.get("rust"), Some(&2));
        assert_eq!(counts.get("ownership"), Some(&1));
    }

    #[test]
    fn ignores_punctuation_only_tokens() {
        let counts = count_words("... --- Rust!");
        assert_eq!(counts.len(), 1);
        assert_eq!(counts.get("rust"), Some(&1));
    }
}
