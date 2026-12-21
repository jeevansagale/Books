// NOT EXECUTED in this environment: rustc/cargo are unavailable.
use std::io::{self, BufRead, BufReader, Write};
use std::net::{TcpListener, TcpStream};

fn handle_client(mut stream: TcpStream) -> io::Result<()> {
    let reader_stream = stream.try_clone()?;
    let mut reader = BufReader::new(reader_stream);
    let mut line = String::new();

    while reader.read_line(&mut line)? != 0 {
        stream.write_all(line.as_bytes())?;
        line.clear();
    }

    Ok(())
}

fn main() -> io::Result<()> {
    // Bind only to loopback for a local learning exercise.
    let listener = TcpListener::bind("127.0.0.1:7878")?;
    println!("echo server listening on 127.0.0.1:7878");

    for connection in listener.incoming() {
        handle_client(connection?)?;
    }

    Ok(())
}
