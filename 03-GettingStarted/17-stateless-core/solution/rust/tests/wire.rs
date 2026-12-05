use std::{process::Stdio, time::Duration};

use serde_json::{Value, json};
use tokio::{
    io::{AsyncBufReadExt, BufReader},
    process::{Child, Command},
    time::timeout,
};

const VERSION: &str = "2026-07-28";

async fn client(args: &[&str]) -> String {
    let output = timeout(
        Duration::from_secs(30),
        Command::new(env!("CARGO_BIN_EXE_client")).args(args).output(),
    )
    .await
    .expect("client finished in time")
    .expect("client started");
    let stdout = String::from_utf8_lossy(&output.stdout).into_owned();
    assert!(
        output.status.success(),
        "client failed: {stdout}{}",
        String::from_utf8_lossy(&output.stderr)
    );
    stdout
}

async fn http_server() -> (Child, String) {
    let mut child = Command::new(env!("CARGO_BIN_EXE_server"))
        .args(["--http", "--port", "0"])
        .stdout(Stdio::piped())
        .kill_on_drop(true)
        .spawn()
        .expect("server started");
    let mut line = String::new();
    let stdout = child.stdout.take().expect("piped stdout");
    timeout(Duration::from_secs(15), BufReader::new(stdout).read_line(&mut line))
        .await
        .expect("server printed its URL in time")
        .expect("read URL line");
    let url = serde_json::from_str::<Value>(&line).expect("URL JSON")["url"]
        .as_str()
        .expect("url string")
        .to_owned();
    (child, url)
}

async fn post(
    url: &str,
    token: &str,
    origin: Option<&str>,
    name: &str,
    arguments: Value,
) -> reqwest::Response {
    let body = json!({
        "jsonrpc": "2.0",
        "id": 1,
        "method": "tools/call",
        "params": {"name": name, "arguments": arguments, "_meta": {
            "io.modelcontextprotocol/protocolVersion": VERSION,
            "io.modelcontextprotocol/clientCapabilities": {},
            "io.modelcontextprotocol/clientInfo": {"name": "cargo-test", "version": "1.0.0"}
        }}
    });
    let mut request = reqwest::Client::builder()
        .no_proxy()
        .build()
        .unwrap()
        .post(url)
        .header("content-type", "application/json")
        .header("accept", "application/json, text/event-stream")
        .header("authorization", format!("Bearer {token}"))
        .header("mcp-method", "tools/call")
        .header("mcp-name", name)
        .header("mcp-protocol-version", VERSION)
        .body(body.to_string());
    if let Some(origin) = origin {
        request = request.header("origin", origin);
    }
    request.send().await.expect("gateway answered")
}

async fn result(response: reqwest::Response) -> (String, Value) {
    let replica = response.headers()["x-replica"].to_str().unwrap().to_owned();
    let bytes = response.bytes().await.expect("response body");
    let body: Value = serde_json::from_slice(&bytes).expect("JSON-RPC response");
    (replica, body["result"].clone())
}

#[tokio::test]
async fn stdio_client_discovers_and_completes_the_flow() {
    let stdout = client(&[]).await;
    assert!(stdout.contains("Selected 2026-07-28 with server/discover"), "{stdout}");
    assert!(stdout.contains("Unsupported version rejected: -32022"), "{stdout}");
    assert!(stdout.contains("Cache hints: ttlMs=0, cacheScope=private"), "{stdout}");
    assert!(stdout.contains("Created on stdio; continued on stdio"), "{stdout}");
    assert!(stdout.contains("Documents: guide"), "{stdout}");
}

#[tokio::test]
async fn http_gateway_spreads_calls_and_binds_handles_to_callers() {
    let (_server, url) = http_server().await;

    let (created_on, created) = result(post(&url, "local-alice", None, "create_basket", json!({})).await).await;
    let basket = created["structuredContent"]["basket_id"].as_str().unwrap().to_owned();
    let add = json!({"basket_id": basket, "document": "guide"});
    let (added_on, added) = result(post(&url, "local-alice", None, "add_document", add.clone()).await).await;
    assert_ne!(created_on, added_on, "consecutive calls use different replicas");
    assert_eq!(added["structuredContent"]["documents"], json!(["guide"]));

    let (_, stolen) = result(post(&url, "local-bob", None, "add_document", add.clone()).await).await;
    assert_eq!(stolen["isError"], json!(true), "bob cannot use alice's handle");

    let unknown = post(&url, "local-unknown", None, "create_basket", json!({})).await;
    assert_eq!(unknown.status(), 401);
    let browser = post(&url, "local-alice", Some("https://example.com"), "create_basket", json!({})).await;
    assert_eq!(browser.status(), 403);

    let stdout = client(&["--url", &url]).await;
    assert!(stdout.contains("Unsupported version rejected: -32022"), "{stdout}");
    assert!(stdout.contains("Documents: guide"), "{stdout}");
}
