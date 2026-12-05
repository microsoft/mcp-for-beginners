//! Client for the 3.17 stateless basket server. With no arguments it starts the
//! sibling `server` binary over STDIO; with `--url URL` it uses Streamable HTTP.

use std::{env, error::Error, time::Duration};

use rmcp::{
    RoleClient, ServiceError,
    model::{
        CacheScope, CallToolRequestParams, CallToolResult, ClientCapabilities, ClientConfig,
        ClientRequest, DiscoverRequest, DiscoverRequestParams, ErrorCode, Implementation,
        ProtocolVersion, RequestMetaObject,
    },
    service::{ClientLifecycleMode, ClientServiceExt, PeerRequestOptions, RunningService},
    transport::{
        StreamableHttpClientTransport, TokioChildProcess,
        streamable_http_client::StreamableHttpClientTransportConfig,
    },
};
use serde_json::{Map, Value, json};

type BoxError = Box<dyn Error + Send + Sync>;
type Client = RunningService<RoleClient, ClientConfig>;

const VERSION: ProtocolVersion = ProtocolVersion::V_2026_07_28;
const UNSUPPORTED: &str = "1900-01-01";
const TOKEN: &str = "local-alice";

fn identity() -> Implementation {
    Implementation::new("stateless-basket-rust-client", "1.0.0")
}

fn config() -> ClientConfig {
    ClientConfig::new(ClientCapabilities::default(), identity()).with_protocol_version(VERSION)
}

fn modern() -> ClientLifecycleMode {
    // Discover never falls back to `initialize`; Auto would.
    ClientLifecycleMode::Discover {
        preferred_versions: vec![VERSION],
    }
}

/// STDIO probe: rmcp merges explicit `_meta` after the negotiated metadata,
/// so this request really carries the unsupported version.
async fn probe_stdio(client: &Client) -> Result<ErrorCode, BoxError> {
    let meta = RequestMetaObject::with_client_context(
        serde_json::from_value(json!(UNSUPPORTED))?,
        identity(),
        ClientCapabilities::default(),
    );
    let request = ClientRequest::DiscoverRequest(DiscoverRequest::new(DiscoverRequestParams {}));
    let handle = client
        .send_request_with_option(request, PeerRequestOptions::no_options().with_meta(meta))
        .await?;
    match handle.await_response().await {
        Err(ServiceError::McpError(error)) => Ok(error.code),
        other => Err(format!("expected a version error, got {other:?}").into()),
    }
}

/// HTTP probe: rmcp's HTTP client adds `Mcp-Method` only for 2026-07-28 and
/// later, so an old-version probe is sent as one raw POST with every header.
async fn probe_http(url: &str) -> Result<ErrorCode, BoxError> {
    let body = json!({
        "jsonrpc": "2.0",
        "id": "unsupported-version-probe",
        "method": "server/discover",
        "params": {"_meta": {
            "io.modelcontextprotocol/protocolVersion": UNSUPPORTED,
            "io.modelcontextprotocol/clientCapabilities": {},
            "io.modelcontextprotocol/clientInfo": identity(),
        }}
    });
    let reply = reqwest::Client::builder()
        .no_proxy()
        .timeout(Duration::from_secs(10))
        .build()?
        .post(url)
        .header("content-type", "application/json")
        .header("accept", "application/json, text/event-stream")
        .header("authorization", format!("Bearer {TOKEN}"))
        .header("mcp-method", "server/discover")
        .header("mcp-protocol-version", UNSUPPORTED)
        .body(serde_json::to_vec(&body)?)
        .send()
        .await?
        .bytes()
        .await?;
    let reply: Value = serde_json::from_slice(&reply)?;
    let code = reply["error"]["code"]
        .as_i64()
        .ok_or_else(|| format!("expected a JSON-RPC error, got {reply}"))?;
    Ok(ErrorCode(i32::try_from(code)?))
}

fn arguments(value: Value) -> Map<String, Value> {
    match value {
        Value::Object(map) => map,
        _ => Map::new(),
    }
}

async fn call(client: &Client, name: &'static str, args: Value) -> Result<Value, BoxError> {
    let result: CallToolResult = client
        .call_tool(CallToolRequestParams::new(name).with_arguments(arguments(args)))
        .await?;
    if result.is_error == Some(true) {
        return Err(format!("{name} failed: {:?}", result.content).into());
    }
    result
        .structured_content
        .ok_or_else(|| format!("{name} returned no structuredContent").into())
}

fn text(value: &Value, key: &str) -> Result<String, BoxError> {
    value[key]
        .as_str()
        .map(str::to_owned)
        .ok_or_else(|| format!("missing string {key}").into())
}

async fn run(client: Client, unsupported: ErrorCode) -> Result<(), BoxError> {
    let selected = client
        .peer_info()
        .map(|info| info.protocol_version.to_string())
        .unwrap_or_default();
    println!("Selected {selected} with server/discover");
    println!("Unsupported version rejected: {}", unsupported.0);

    let discovered = client.discover(RequestMetaObject::new()).await?;
    println!("Discovered {VERSION}: {}", discovered.result_type);

    let listed = client.list_tools(None).await?;
    let names: Vec<_> = listed.tools.iter().map(|tool| tool.name.as_ref()).collect();
    if names != ["create_basket", "add_document"] {
        return Err(format!("unexpected tools: {names:?}").into());
    }
    let scope = match listed.cache_scope {
        Some(CacheScope::Private) => "private",
        Some(CacheScope::Public) => "public",
        _ => "absent",
    };
    let ttl = listed.ttl_ms.map_or("absent".to_owned(), |ttl| ttl.to_string());
    println!("Cache hints: ttlMs={ttl}, cacheScope={scope}");

    let created = call(&client, "create_basket", json!({})).await?;
    let basket_id = text(&created, "basket_id")?;
    let added = call(
        &client,
        "add_document",
        json!({"basket_id": basket_id, "document": "guide"}),
    )
    .await?;
    println!(
        "Created on {}; continued on {}",
        text(&created, "replica")?,
        text(&added, "replica")?
    );
    let documents: Vec<_> = added["documents"]
        .as_array()
        .into_iter()
        .flatten()
        .filter_map(Value::as_str)
        .collect();
    println!("Documents: {}", documents.join(", "));
    client.cancel().await?;
    Ok(())
}

async fn over_http(url: &str) -> Result<(), BoxError> {
    let http = reqwest::Client::builder().no_proxy().build()?;
    let transport = StreamableHttpClientTransport::with_client(
        http,
        StreamableHttpClientTransportConfig::with_uri(url).auth_header(TOKEN),
    );
    let client = config().serve_with_lifecycle(transport, modern()).await?;
    let unsupported = probe_http(url).await?;
    run(client, unsupported).await
}

async fn over_stdio() -> Result<(), BoxError> {
    let server = env::current_exe()?.with_file_name(format!("server{}", env::consts::EXE_SUFFIX));
    let transport = TokioChildProcess::new(tokio::process::Command::new(server))?;
    let client = config().serve_with_lifecycle(transport, modern()).await?;
    let unsupported = probe_stdio(&client).await?;
    run(client, unsupported).await
}

#[tokio::main]
async fn main() -> Result<(), BoxError> {
    let args: Vec<String> = env::args().skip(1).collect();
    match args.as_slice() {
        [] => over_stdio().await,
        [flag, url] if flag == "--url" => over_http(url).await,
        _ => Err("Usage: client [--url http://127.0.0.1:8017/mcp]".into()),
    }
}
