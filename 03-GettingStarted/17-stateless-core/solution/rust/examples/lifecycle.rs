//! Shows which protocol revision each rmcp client lifecycle mode selects.
//!
//! Usage: `lifecycle <initialize|discover|auto|auto-pinned> <peer command [args...] | http URL>`

use std::{
    env,
    future::Future,
    process::ExitCode,
    time::{Duration, Instant},
};

use rmcp::{
    RoleClient,
    model::{ClientCapabilities, ClientConfig, Implementation, ProtocolVersion},
    service::{ClientInitializeError, ClientLifecycleMode, ClientServiceExt, RunningService},
    transport::{StreamableHttpClientTransport, TokioChildProcess},
};

const USAGE: &str =
    "usage: lifecycle <initialize|discover|auto|auto-pinned> <peer command [args...] | http URL>";

#[tokio::main]
async fn main() -> ExitCode {
    let args: Vec<String> = env::args().skip(1).collect();
    if args.len() < 2 || (args[1] == "http" && args.len() != 3) {
        eprintln!("{USAGE}");
        return ExitCode::from(2);
    }
    let modern = vec![ProtocolVersion::V_2026_07_28];
    let lifecycle = match args[0].as_str() {
        "initialize" => ClientLifecycleMode::Initialize,
        "discover" => ClientLifecycleMode::Discover { preferred_versions: modern },
        "auto" => ClientLifecycleMode::Auto { preferred_versions: modern, legacy_version: None },
        "auto-pinned" => ClientLifecycleMode::Auto {
            preferred_versions: modern,
            legacy_version: Some(ProtocolVersion::LATEST_WITH_INITIALIZE),
        },
        other => {
            eprintln!("unknown mode {other}");
            return ExitCode::from(2);
        }
    };

    let config = ClientConfig::new(
        ClientCapabilities::default(),
        Implementation::new("lifecycle-probe", "1.0.0"),
    )
    .with_protocol_version(ProtocolVersion::V_2026_07_28);

    if args[1] == "http" {
        let transport = StreamableHttpClientTransport::from_uri(args[2].clone());
        return report(config.serve_with_lifecycle(transport, lifecycle)).await;
    }
    let mut command = tokio::process::Command::new(&args[1]);
    command.args(&args[2..]);
    match TokioChildProcess::new(command) {
        Ok(transport) => report(config.serve_with_lifecycle(transport, lifecycle)).await,
        Err(error) => {
            eprintln!("cannot start peer: {error}");
            ExitCode::from(2)
        }
    }
}

async fn report(
    startup: impl Future<Output = Result<RunningService<RoleClient, ClientConfig>, ClientInitializeError>>,
) -> ExitCode {
    let started = Instant::now();
    // Discover mode has no startup timeout of its own, so bound it here.
    match tokio::time::timeout(Duration::from_secs(20), startup).await {
        Err(_) => {
            println!("HANG: no startup result after 20 s");
            ExitCode::FAILURE
        }
        Ok(Err(error)) => {
            println!("ERROR after {:.1}s: {error}", started.elapsed().as_secs_f32());
            ExitCode::FAILURE
        }
        Ok(Ok(client)) => {
            let version = client
                .peer_info()
                .map(|info| info.protocol_version.to_string())
                .unwrap_or_default();
            let tools = client.list_tools(None).await.map(|result| result.tools.len());
            println!(
                "CONNECTED after {:.1}s: protocol {version}; tools/list -> {tools:?}",
                started.elapsed().as_secs_f32()
            );
            let _ = client.cancel().await;
            ExitCode::SUCCESS
        }
    }
}
