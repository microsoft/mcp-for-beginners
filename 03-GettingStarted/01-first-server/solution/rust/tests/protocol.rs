use rmcp::{
    model::{CallToolRequestParams, ClientConfig, ProtocolVersion},
    service::{ClientLifecycleMode, ClientServiceExt},
    transport::TokioChildProcess,
};
use serde_json::{Value, json};
use tokio::{
    io::{AsyncBufReadExt, AsyncWriteExt, BufReader},
    process::Command,
    time::{Duration, timeout},
};

#[tokio::test]
async fn official_client_discovers_and_calls_add() {
    let client = ClientConfig::default()
        .with_protocol_version(ProtocolVersion::V_2026_07_28)
        .serve_with_lifecycle(
            TokioChildProcess::new(Command::new(env!("CARGO_BIN_EXE_calculator-server"))).unwrap(),
            ClientLifecycleMode::Discover {
                preferred_versions: vec![ProtocolVersion::V_2026_07_28],
            },
        )
        .await
        .unwrap();
    assert_eq!(
        client.peer_info().unwrap().protocol_version,
        ProtocolVersion::V_2026_07_28
    );
    let discovered = client.discover(Default::default()).await.unwrap();
    assert_eq!(
        discovered.supported_versions,
        [ProtocolVersion::V_2026_07_28]
    );
    let tools = client.list_tools(Default::default()).await.unwrap();
    assert_eq!(tools.tools.len(), 1);
    assert_eq!(tools.tools[0].name, "add");
    let result = client
        .call_tool(
            CallToolRequestParams::new("add")
                .with_arguments(json!({"a": 3, "b": 2}).as_object().unwrap().clone()),
        )
        .await
        .unwrap();
    assert_eq!(result.content[0].as_text().unwrap().text, "5");
    client.cancel().await.unwrap();
}

#[tokio::test]
async fn wire_requests_need_no_handshake_and_reject_wrong_version() {
    let mut child = Command::new(env!("CARGO_BIN_EXE_calculator-server"))
        .stdin(std::process::Stdio::piped())
        .stdout(std::process::Stdio::piped())
        .kill_on_drop(true)
        .spawn()
        .unwrap();
    let mut input = child.stdin.take().unwrap();
    let mut output = BufReader::new(child.stdout.take().unwrap()).lines();
    for (id, method, version) in [
        (1, "server/discover", "2026-07-28"),
        (2, "tools/list", "2026-07-28"),
        (3, "tools/call", "2026-07-28"),
        (4, "tools/list", "2099-01-01"),
    ] {
        let mut params = json!({"_meta": {
            "io.modelcontextprotocol/protocolVersion": version,
            "io.modelcontextprotocol/clientCapabilities": {}
        }});
        if method == "tools/call" {
            params["name"] = json!("add");
            params["arguments"] = json!({"a": 1, "b": 2});
        }
        let request = json!({"jsonrpc":"2.0", "id":id, "method":method, "params":params});
        input
            .write_all(format!("{request}\n").as_bytes())
            .await
            .unwrap();
        let line = timeout(Duration::from_secs(10), output.next_line())
            .await
            .unwrap()
            .unwrap()
            .unwrap();
        let response: Value = serde_json::from_str(&line).unwrap();
        assert_eq!(response["id"], id);
        if id == 4 {
            assert_eq!(response["error"]["code"], -32022);
            assert_eq!(
                response["error"]["data"]["supported"],
                json!(["2026-07-28"])
            );
        } else {
            assert_eq!(response["result"]["resultType"], "complete");
            if method == "tools/list" {
                assert!(response["result"]["ttlMs"].is_number());
                assert!(response["result"]["cacheScope"].is_string());
            }
        }
    }
    child.kill().await.unwrap();
}
