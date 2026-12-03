use axum::{Json, Router, http::HeaderMap, routing::post};
use serde_json::{Value, json};
use std::sync::{Arc, Mutex};
use tokio::{
    net::TcpListener,
    process::Command,
    time::{Duration, timeout},
};

#[tokio::test]
async fn client_sends_request_context_and_standard_headers_without_handshake() {
    let listener = TcpListener::bind("127.0.0.1:0").await.unwrap();
    let uri = format!("http://{}/mcp", listener.local_addr().unwrap());
    let methods = Arc::new(Mutex::new(Vec::new()));
    let seen = methods.clone();
    let router = Router::new().route("/mcp", post(move |headers: HeaderMap, Json(body): Json<Value>| {
        let seen = seen.clone();
        async move {
            let method = body["method"].as_str().unwrap();
            assert_eq!(headers["mcp-method"], method);
            assert_eq!(headers["mcp-protocol-version"], "2026-07-28");
            assert!(!headers.contains_key("mcp-session-id"));
            assert_eq!(body["params"]["_meta"]["io.modelcontextprotocol/protocolVersion"], "2026-07-28");
            assert!(body["params"]["_meta"]["io.modelcontextprotocol/clientCapabilities"].is_object());
            seen.lock().unwrap().push(method.to_string());
            let result = match method {
                "server/discover" => json!({"resultType":"complete","supportedVersions":["2026-07-28"],"capabilities":{"tools":{}},"ttlMs":0,"cacheScope":"private"}),
                "tools/list" => json!({"resultType":"complete","tools":[{"name":"add","description":"Adds a and b","inputSchema":{"type":"object","properties":{"a":{"type":"number"},"b":{"type":"number"}},"required":["a","b"]}}],"ttlMs":0,"cacheScope":"private"}),
                "tools/call" => {
                    assert_eq!(headers["mcp-name"], "add");
                    assert_eq!(body["params"]["arguments"], json!({"a":3,"b":2}));
                    json!({"resultType":"complete","content":[{"type":"text","text":"5"}],"isError":false})
                }
                other => panic!("Unexpected method: {other}"),
            };
            Json(json!({"jsonrpc":"2.0","id":body["id"],"result":result}))
        }
    }));
    let server = tokio::spawn(async move { axum::serve(listener, router).await.unwrap() });
    let output = timeout(
        Duration::from_secs(30),
        Command::new(env!("CARGO_BIN_EXE_calculator-client"))
            .arg(uri)
            .kill_on_drop(true)
            .output(),
    )
    .await
    .unwrap()
    .unwrap();
    server.abort();
    assert!(
        output.status.success(),
        "{}",
        String::from_utf8_lossy(&output.stderr)
    );
    let stdout = String::from_utf8(output.stdout).unwrap();
    assert!(stdout.contains("Result: 5"), "{stdout}");
    assert_eq!(
        *methods.lock().unwrap(),
        ["server/discover", "tools/list", "tools/call"]
    );
}
