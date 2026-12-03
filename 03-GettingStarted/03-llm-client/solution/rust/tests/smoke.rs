use axum::{Json, Router, routing::post};
use serde_json::{Value, json};
use tokio::{net::TcpListener, process::Command};

#[tokio::test]
async fn mocked_model_tool_call_is_denied_without_interactive_input() {
    let listener = TcpListener::bind("127.0.0.1:0").await.unwrap();
    let address = listener.local_addr().unwrap();
    let router = Router::new().route(
        "/openai/v1/chat/completions",
        post(|Json(body): Json<Value>| async move {
            let messages = body["messages"].as_array().unwrap();
            assert_eq!(body["tools"][0]["function"]["name"], "add");
            let message = if messages.len() == 1 {
                json!({"role":"assistant", "tool_calls":[{
                    "id":"call_add", "type":"function",
                    "function":{"name":"add", "arguments":"{\"a\":3,\"b\":2}"}
                }]})
            } else {
                let result: Value =
                    serde_json::from_str(messages.last().unwrap()["content"].as_str().unwrap())
                        .unwrap();
                assert_eq!(result["content"][0]["text"], "5");
                json!({"role":"assistant", "content":"The sum is 5."})
            };
            Json(json!({"choices":[{"message":message}]}))
        }),
    );
    let server = tokio::spawn(async move { axum::serve(listener, router).await.unwrap() });
    let output = tokio::time::timeout(
        std::time::Duration::from_secs(180),
        Command::new(env!("CARGO_BIN_EXE_calculator-client-with-llm"))
            .env("AZURE_OPENAI_ENDPOINT", format!("http://{address}"))
            .env("AZURE_OPENAI_API_KEY", "local-test-placeholder")
            .env("AZURE_OPENAI_DEPLOYMENT", "test-deployment")
            .kill_on_drop(true)
            .output(),
    )
    .await
    .unwrap()
    .unwrap();
    server.abort();
    assert!(!output.status.success());
    let stderr = String::from_utf8(output.stderr).unwrap();
    assert!(stderr.contains("Tool call was not approved"), "{stderr}");
    let stdout = String::from_utf8(output.stdout).unwrap();
    assert!(!stdout.contains("Calling tool: add"), "{stdout}");
}
