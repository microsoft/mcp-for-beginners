use std::{env, process::ExitCode};

const USAGE: &str = "Usage: server [--http] [--port PORT]";

#[tokio::main]
async fn main() -> ExitCode {
    let mut http = false;
    let mut port: u16 = 8017;
    let mut args = env::args().skip(1);
    while let Some(arg) = args.next() {
        match arg.as_str() {
            "--http" => http = true,
            "--port" => match args.next().and_then(|value| value.parse().ok()) {
                Some(value) => port = value,
                None => {
                    eprintln!("{USAGE}");
                    return ExitCode::from(2);
                }
            },
            _ => {
                eprintln!("{USAGE}");
                return ExitCode::from(2);
            }
        }
    }
    let result = if http {
        stateless_basket::serve_http(port)
            .await
            .map_err(|error| error.to_string())
    } else {
        stateless_basket::serve_stdio()
            .await
            .map_err(|error| error.to_string())
    };
    match result {
        Ok(()) => ExitCode::SUCCESS,
        Err(error) => {
            eprintln!("Server error: {error}");
            ExitCode::FAILURE
        }
    }
}
