use rmcp::{
    RmcpError,
    model::{CallToolRequestParams, ClientConfig, ProtocolVersion},
    service::{ClientLifecycleMode, ClientServiceExt},
    transport::{ConfigureCommandExt, TokioChildProcess},
};
use tokio::process::Command;

#[tokio::main]
async fn main() -> Result<(), Box<dyn std::error::Error>> {
    let server_dir = std::path::Path::new(env!("CARGO_MANIFEST_DIR"))
        .join("../../../01-first-server/solution/rust");

    let client = ClientConfig::default()
        .with_protocol_version(ProtocolVersion::V_2026_07_28)
        .serve_with_lifecycle(
            TokioChildProcess::new(Command::new("cargo").configure(|cmd| {
                cmd.args(["run", "--quiet", "--locked"])
                    .current_dir(server_dir);
            }))
            .map_err(RmcpError::transport_creation::<TokioChildProcess>)?,
            ClientLifecycleMode::Discover {
                preferred_versions: vec![ProtocolVersion::V_2026_07_28],
            },
        )
        .await?;

    let server_info = client.peer_info();
    match server_info {
        Some(info) => {
            println!("🔗 Connected to server:");
            if let Some(identity) = &info.server_info {
                println!("   Name: {}", identity.name);
                println!("   Version: {}", identity.version);
            }
            println!("   Protocol: {:?}", info.protocol_version);
            if let Some(instructions) = &info.instructions {
                println!("    Instructions: {}", instructions);
            }

            // Display capabilities
            println!("   Capabilities:");
            if info.capabilities.tools.is_some() {
                println!("   • Tools support enabled");
            }
            if info.capabilities.resources.is_some() {
                println!("   • Resources support enabled");
            }
            if info.capabilities.prompts.is_some() {
                println!("   • Prompts support enabled");
            }
            if info.capabilities.completions.is_some() {
                println!("   • Completions support enabled");
            }
            if info.capabilities.logging.is_some() {
                println!("   • Logging support enabled");
            }
        }
        None => {
            println!("🔗 Connected to server (no info available)");
        }
    }

    // List tools
    let tools = client.list_tools(Default::default()).await?;
    println!("📋 Available tools: {}", tools.tools.len());
    for tool in &tools.tools {
        println!(
            "   • {} - {}",
            tool.name,
            tool.description.as_deref().unwrap_or("No description")
        );
    }

    // Call add tool with arguments = {"a": 3, "b": 2}
    let a = 3;
    let b = 2;

    println!("\n🧮 Calculating {} + {}...", a, b);
    let tool_result = client
        .call_tool(
            CallToolRequestParams::new("add").with_arguments(
                serde_json::json!({ "a": a, "b": b })
                    .as_object()
                    .cloned()
                    .unwrap_or_default(),
            ),
        )
        .await?;

    if tool_result.is_error.unwrap_or(false) {
        return Err(format!("Tool reported an error: {:?}", tool_result.content).into());
    }

    // Parse and display result
    match tool_result.content.first() {
        Some(content) => match content.as_text() {
            Some(text_content) => println!("✅ Result: {}", text_content.text),
            None => println!("✅ Result: {:?}", content),
        },
        None => {
            return Err("No result returned from tool".into());
        }
    }

    client.cancel().await?;
    Ok(())
}
