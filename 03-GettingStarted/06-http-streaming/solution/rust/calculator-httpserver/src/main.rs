use rmcp::{
    ServerHandler,
    handler::server::{router::tool::ToolRouter, wrapper::Parameters},
    model::*,
    schemars, tool, tool_handler, tool_router,
    transport::streamable_http_server::{
        StreamableHttpServerConfig, StreamableHttpService, session::local::LocalSessionManager,
    },
};
use std::error::Error;

const BIND_ADDRESS: &str = "127.0.0.1:8000";

#[derive(Debug, Clone)]
pub struct Calculator {
    tool_router: ToolRouter<Self>,
}

#[derive(Debug, serde::Deserialize, schemars::JsonSchema)]
pub struct CalculatorRequest {
    pub a: f64,
    pub b: f64,
}

impl Default for Calculator {
    fn default() -> Self {
        Self::new()
    }
}

#[tool_router]
impl Calculator {
    pub fn new() -> Self {
        Self {
            tool_router: Self::tool_router(),
        }
    }

    #[tool(description = "Adds a and b")]
    async fn add(
        &self,
        Parameters(CalculatorRequest { a, b }): Parameters<CalculatorRequest>,
    ) -> String {
        (a + b).to_string()
    }
}

#[tool_handler(router = self.tool_router)]
impl ServerHandler for Calculator {
    fn get_info(&self) -> ServerConfig {
        ServerConfig::new(ServerCapabilities::builder().enable_tools().build())
            .with_protocol_version(ProtocolVersion::V_2026_07_28)
            .with_instructions("A simple calculator tool")
    }

    fn supported_protocol_versions(&self) -> std::borrow::Cow<'static, [ProtocolVersion]> {
        std::borrow::Cow::Borrowed(&[ProtocolVersion::V_2026_07_28])
    }
}

fn app() -> axum::Router {
    let config = StreamableHttpServerConfig::default()
        .with_legacy_session_mode(false)
        .with_stateless_protocol_metadata_required(true)
        .with_json_response(true)
        .enforce_origin_validation();
    let service = StreamableHttpService::new(
        || Ok(Calculator::new()),
        LocalSessionManager::default().into(),
        config,
    );

    axum::Router::new().route_service("/mcp", service)
}

#[tokio::main]
async fn main() -> Result<(), Box<dyn Error>> {
    let tcp_listener = tokio::net::TcpListener::bind(BIND_ADDRESS).await?;

    println!("Streamable HTTP server is running on {}", BIND_ADDRESS);
    axum::serve(tcp_listener, app())
        .with_graceful_shutdown(async { tokio::signal::ctrl_c().await.unwrap() })
        .await?;

    Ok(())
}

#[cfg(test)]
mod tests {
    use super::*;
    use rmcp::{
        service::{ClientLifecycleMode, ClientServiceExt},
        transport::StreamableHttpClientTransport,
    };
    use serde_json::json;

    #[tokio::test]
    async fn http_client_and_raw_requests_use_stateless_protocol() {
        let listener = tokio::net::TcpListener::bind("127.0.0.1:0").await.unwrap();
        let uri = format!("http://{}/mcp", listener.local_addr().unwrap());
        let server = tokio::spawn(async move { axum::serve(listener, app()).await.unwrap() });
        let client = ClientConfig::default()
            .serve_with_lifecycle(
                StreamableHttpClientTransport::from_uri(uri.clone()),
                ClientLifecycleMode::Discover {
                    preferred_versions: vec![ProtocolVersion::V_2026_07_28],
                },
            )
            .await
            .unwrap();
        let discovery = client.discover(Default::default()).await.unwrap();
        assert_eq!(
            discovery.supported_versions,
            [ProtocolVersion::V_2026_07_28]
        );
        let tools = client.list_tools(Default::default()).await.unwrap();
        assert_eq!(tools.tools[0].name, "add");
        let result = client
            .call_tool(
                CallToolRequestParams::new("add")
                    .with_arguments(json!({"a": -1.5, "b": 2}).as_object().unwrap().clone()),
            )
            .await
            .unwrap();
        assert_eq!(result.content[0].as_text().unwrap().text, "0.5");
        client.cancel().await.unwrap();

        let http = reqwest::Client::new();
        for (method, name) in [
            ("server/discover", None),
            ("tools/list", None),
            ("tools/call", Some("add")),
        ] {
            let mut params = json!({"_meta":{
                "io.modelcontextprotocol/protocolVersion":"2026-07-28",
                "io.modelcontextprotocol/clientCapabilities":{}
            }});
            if let Some(name) = name {
                params["name"] = json!(name);
                params["arguments"] = json!({"a":2,"b":4});
            }
            let mut request = http
                .post(&uri)
                .header("Accept", "application/json, text/event-stream")
                .header("MCP-Protocol-Version", "2026-07-28")
                .header("Mcp-Method", method);
            if let Some(name) = name {
                request = request.header("Mcp-Name", name);
            }
            let response = request
                .json(&json!({"jsonrpc":"2.0","id":1,"method":method,"params":params}))
                .send()
                .await
                .unwrap();
            assert!(response.status().is_success());
            assert!(response.headers().get("Mcp-Session-Id").is_none());
            let body: serde_json::Value = response.json().await.unwrap();
            assert_eq!(body["result"]["resultType"], "complete", "{body}");
            if method == "tools/list" {
                assert!(body["result"]["ttlMs"].is_number());
                assert!(body["result"]["cacheScope"].is_string());
            }
        }
        let wrong_version = http
            .post(&uri)
            .header("Accept", "application/json, text/event-stream")
            .header("MCP-Protocol-Version", "2099-01-01")
            .header("Mcp-Method", "tools/list")
            .json(
                &json!({"jsonrpc":"2.0","id":2,"method":"tools/list","params":{"_meta":{
                    "io.modelcontextprotocol/protocolVersion":"2099-01-01",
                    "io.modelcontextprotocol/clientCapabilities":{}
                }}}),
            )
            .send()
            .await
            .unwrap();
        let error: serde_json::Value = wrong_version.json().await.unwrap();
        assert_eq!(error["error"]["code"], -32022, "{error}");
        assert_eq!(http.get(&uri).send().await.unwrap().status(), 405);
        assert_eq!(
            http.post(&uri)
                .header("Origin", "https://example.invalid")
                .send()
                .await
                .unwrap()
                .status(),
            403
        );
        assert_eq!(
            http.post(&uri)
                .header("Host", "example.invalid")
                .send()
                .await
                .unwrap()
                .status(),
            403
        );
        server.abort();
    }
}
