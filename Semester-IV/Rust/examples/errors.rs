// NOT EXECUTED in this environment: rustc/cargo are unavailable.
use std::error::Error;
use std::fmt;
use std::fs;
use std::path::Path;

#[derive(Debug)]
enum ConfigError {
    MissingPath,
    Io(std::io::Error),
}

impl fmt::Display for ConfigError {
    fn fmt(&self, formatter: &mut fmt::Formatter<'_>) -> fmt::Result {
        match self {
            Self::MissingPath => write!(formatter, "configuration path was not supplied"),
            Self::Io(error) => write!(formatter, "could not read configuration: {error}"),
        }
    }
}

impl Error for ConfigError {
    fn source(&self) -> Option<&(dyn Error + 'static)> {
        match self {
            Self::MissingPath => None,
            Self::Io(error) => Some(error),
        }
    }
}

impl From<std::io::Error> for ConfigError {
    fn from(error: std::io::Error) -> Self {
        Self::Io(error)
    }
}

fn load_config(path: Option<&Path>) -> Result<String, ConfigError> {
    let path = path.ok_or(ConfigError::MissingPath)?;
    let contents = fs::read_to_string(path)?;
    Ok(contents)
}

fn main() {
    match load_config(Some(Path::new("config.toml"))) {
        Ok(contents) => println!("{} bytes loaded", contents.len()),
        Err(error) => eprintln!("{error}"),
    }
}
