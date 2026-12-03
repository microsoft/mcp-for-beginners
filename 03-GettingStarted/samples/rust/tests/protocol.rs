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
async fn official_client_discovers_and_calls_every_tool() {
    let client = ClientConfig::default()
        .with_protocol_version(ProtocolVersion::V_2026_07_28)
        .serve_with_lifecycle(
            TokioChildProcess::new(Command::new(env!("CARGO_BIN_EXE_calculator"))).unwrap(),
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
    let discovery = client.discover(Default::default()).await.unwrap();
    assert_eq!(
        discovery.supported_versions,
        [ProtocolVersion::V_2026_07_28]
    );
    let tools = client.list_tools(Default::default()).await.unwrap();
    let names: Vec<_> = tools.tools.iter().map(|tool| tool.name.as_ref()).collect();
    assert_eq!(names, ["add", "divide", "multiply", "subtract"]);
    for (name, b, expected, is_error) in [
        ("add", 2, "8", false),
        ("subtract", 2, "4", false),
        ("multiply", 2, "12", false),
        ("divide", 2, "3", false),
        ("divide", 0, "Division by zero", true),
    ] {
        let result = client
            .call_tool(
                CallToolRequestParams::new(name)
                    .with_arguments(json!({"a": 6, "b": b}).as_object().unwrap().clone()),
            )
            .await
            .unwrap();
        assert_eq!(result.content[0].as_text().unwrap().text, expected);
        assert_eq!(result.is_error.unwrap_or(false), is_error);
    }
    client.cancel().await.unwrap();
}

#[tokio::test]
async fn wire_results_are_complete_and_version_mismatches_are_explicit() {
    let mut child = Command::new(env!("CARGO_BIN_EXE_calculator"))
        .stdin(std::process::Stdio::piped())
        .stdout(std::process::Stdio::piped())
        .kill_on_drop(true)
        .spawn()
        .unwrap();
    let mut input = child.stdin.take().unwrap();
    let mut output = BufReader::new(child.stdout.take().unwrap()).lines();
    for (id, method, name, version) in [
        (1, "server/discover", None, "2026-07-28"),
        (2, "tools/list", None, "2026-07-28"),
        (3, "tools/call", Some("add"), "2026-07-28"),
        (4, "tools/call", Some("subtract"), "2026-07-28"),
        (5, "tools/call", Some("multiply"), "2026-07-28"),
        (6, "tools/call", Some("divide"), "2026-07-28"),
        (7, "tools/list", None, "2099-01-01"),
    ] {
        let mut params = json!({"_meta":{
            "io.modelcontextprotocol/protocolVersion":version,
            "io.modelcontextprotocol/clientCapabilities":{}
        }});
        if let Some(name) = name {
            params["name"] = json!(name);
            params["arguments"] = json!({"a":6,"b":2});
        }
        let request = json!({"jsonrpc":"2.0","id":id,"method":method,"params":params});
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
        if id == 7 {
            assert_eq!(response["error"]["code"], -32022);
            assert_eq!(
                response["error"]["data"]["supported"],
                json!(["2026-07-28"])
            );
        } else {
            assert_eq!(response["result"]["resultType"], "complete", "{response}");
            if method == "tools/list" {
                assert!(response["result"]["ttlMs"].is_number());
                assert!(response["result"]["cacheScope"].is_string());
            }
        }
    }
    child.kill().await.unwrap();
}
