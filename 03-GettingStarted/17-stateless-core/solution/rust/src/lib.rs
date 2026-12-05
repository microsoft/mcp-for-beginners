//! Application state, MCP handler, and local HTTP topology for the 3.17
//! stateless basket lesson. Two rmcp replicas share one store, never a session.

use std::{
    borrow::Cow,
    collections::HashMap,
    error::Error,
    io::{self, Write},
    sync::{
        Arc, Mutex, PoisonError,
        atomic::{AtomicUsize, Ordering},
    },
    time::{Duration, Instant},
};

use axum::{
    Router,
    extract::{Request, State},
    http::{HeaderMap, HeaderName, HeaderValue, StatusCode, header},
    middleware::{self, Next},
    response::{IntoResponse, Response},
};
use base64::{Engine, engine::general_purpose::URL_SAFE_NO_PAD};
use rmcp::{
    ErrorData, ServerHandler, ServiceExt,
    model::{
        CacheScope, CallToolRequestParams, CallToolResponse, CallToolResult, ContentBlock,
        Implementation, JsonObject, ListToolsResult, PaginatedRequestParams, ProtocolVersion,
        ServerCapabilities, ServerConfig, Tool,
    },
    service::{RequestContext, RoleServer},
    transport::{
        stdio,
        streamable_http_server::{
            StreamableHttpServerConfig, StreamableHttpService, session::local::LocalSessionManager,
        },
    },
};
use serde_json::{Value, json};
use tokio::{net::TcpListener, task::JoinSet};

pub const VERSION: ProtocolVersion = ProtocolVersion::V_2026_07_28;
const SUPPORTED: &[ProtocolVersion] = &[ProtocolVersion::V_2026_07_28];
const GUIDE: &str = "Pass document keys explicitly; the server controls access.";
const BASKET_TTL: Duration = Duration::from_secs(300);
const MAX_BASKETS: usize = 100;
const MAX_BODY_BYTES: usize = 1_048_576;

struct Basket {
    owner: String,
    expires: Instant,
    documents: Vec<String>,
}

/// Shared application storage. A fleet of separate processes would need a database.
#[derive(Clone, Default)]
pub struct Store {
    baskets: Arc<Mutex<HashMap<String, Basket>>>,
}

impl Store {
    pub fn create_basket(&self, owner: &str) -> Result<String, &'static str> {
        self.create_basket_at(owner, Instant::now())
    }

    pub fn add_document(
        &self,
        owner: &str,
        basket_id: &str,
        document: &str,
    ) -> Result<Vec<String>, &'static str> {
        self.add_document_at(owner, basket_id, document, Instant::now())
    }

    fn create_basket_at(&self, owner: &str, now: Instant) -> Result<String, &'static str> {
        let mut bytes = [0u8; 24];
        getrandom::fill(&mut bytes).map_err(|_| "Could not create a basket handle")?;
        let handle = URL_SAFE_NO_PAD.encode(bytes);
        let mut baskets = self.baskets.lock().unwrap_or_else(PoisonError::into_inner);
        baskets.retain(|_, basket| basket.expires > now);
        if baskets.len() >= MAX_BASKETS {
            return Err("Basket limit reached; wait for expiry");
        }
        baskets.insert(
            handle.clone(),
            Basket {
                owner: owner.to_owned(),
                expires: now + BASKET_TTL,
                documents: Vec::new(),
            },
        );
        Ok(handle)
    }

    fn add_document_at(
        &self,
        owner: &str,
        basket_id: &str,
        document: &str,
        now: Instant,
    ) -> Result<Vec<String>, &'static str> {
        let mut baskets = self.baskets.lock().unwrap_or_else(PoisonError::into_inner);
        let basket = baskets
            .get_mut(basket_id)
            .filter(|basket| basket.owner == owner && basket.expires > now)
            .ok_or("Basket unavailable")?;
        if document != "guide" {
            return Err("Unknown document key; choose guide");
        }
        // Idempotent addition makes a lost-response retry safe.
        if !basket.documents.iter().any(|existing| existing == document) {
            basket.documents.push(document.to_owned());
        }
        Ok(basket.documents.clone())
    }
}

/// Caller identity that the HTTP boundary attaches to each request.
#[derive(Clone, Debug)]
pub struct Caller(pub String);

#[derive(Clone)]
pub struct BasketServer {
    store: Store,
    replica: Arc<str>,
}

impl BasketServer {
    pub fn new(store: Store, replica: &str) -> Self {
        Self {
            store,
            replica: replica.into(),
        }
    }

    fn call(&self, request: &CallToolRequestParams, owner: &str) -> Result<CallToolResult, ErrorData> {
        let replica = &*self.replica;
        match request.name.as_ref() {
            "create_basket" => Ok(match self.store.create_basket(owner) {
                Ok(basket_id) => {
                    CallToolResult::structured(json!({"basket_id": basket_id, "replica": replica}))
                }
                Err(message) => tool_error(message),
            }),
            "add_document" => {
                let arguments = request.arguments.as_ref();
                let text = |key: &str| arguments.and_then(|args| args.get(key)).and_then(Value::as_str);
                let (Some(basket_id), Some(document)) = (text("basket_id"), text("document")) else {
                    return Ok(tool_error("add_document needs string basket_id and document"));
                };
                Ok(match self.store.add_document(owner, basket_id, document) {
                    Ok(documents) => CallToolResult::structured(
                        json!({"documents": documents, "text": GUIDE, "replica": replica}),
                    ),
                    Err(message) => tool_error(message),
                })
            }
            other => Err(ErrorData::invalid_params(format!("Unknown tool: {other}"), None)),
        }
    }
}

fn tool_error(message: &str) -> CallToolResult {
    CallToolResult::error(vec![ContentBlock::text(message.to_owned())])
}

fn schema(value: Value) -> Arc<JsonObject> {
    match value {
        Value::Object(map) => Arc::new(map),
        _ => unreachable!("tool schemas are JSON objects"),
    }
}

/// Tools in a fixed order so repeated `tools/list` calls are identical.
pub fn tools() -> Vec<Tool> {
    vec![
        Tool::new(
            "create_basket",
            "Create a short-lived basket belonging to the current caller.",
            schema(json!({"type": "object", "properties": {}})),
        )
        .with_raw_output_schema(schema(json!({
            "type": "object",
            "properties": {"basket_id": {"type": "string"}, "replica": {"type": "string"}},
            "required": ["basket_id", "replica"]
        }))),
        Tool::new(
            "add_document",
            "Add an allowlisted document key, never a client-provided path.",
            schema(json!({
                "type": "object",
                "properties": {"basket_id": {"type": "string"}, "document": {"type": "string"}},
                "required": ["basket_id", "document"]
            })),
        )
        .with_raw_output_schema(schema(json!({
            "type": "object",
            "properties": {
                "documents": {"type": "array", "items": {"type": "string"}},
                "text": {"type": "string"},
                "replica": {"type": "string"}
            },
            "required": ["documents", "text", "replica"]
        }))),
    ]
}

/// STDIO has one local process caller. Over HTTP, rmcp injects the request
/// `Parts`, whose extensions carry the caller set by [`local_boundary`].
fn caller(context: &RequestContext<RoleServer>) -> Result<String, ErrorData> {
    match context.extensions.get::<http::request::Parts>() {
        None => Ok("local-process".to_owned()),
        Some(parts) => parts
            .extensions
            .get::<Caller>()
            .map(|caller| caller.0.clone())
            .ok_or_else(|| ErrorData::internal_error("HTTP request has no caller", None)),
    }
}

impl ServerHandler for BasketServer {
    fn get_info(&self) -> ServerConfig {
        ServerConfig::new(ServerCapabilities::builder().enable_tools().build())
            .with_protocol_version(VERSION)
            .with_server_info(Implementation::new(
                format!("Stateless basket {}", self.replica),
                "1.0.0",
            ))
    }

    fn supported_protocol_versions(&self) -> Cow<'static, [ProtocolVersion]> {
        Cow::Borrowed(SUPPORTED)
    }

    async fn list_tools(
        &self,
        _request: Option<PaginatedRequestParams>,
        _context: RequestContext<RoleServer>,
    ) -> Result<ListToolsResult, ErrorData> {
        Ok(ListToolsResult::with_all_items(tools())
            .with_ttl_ms(0)
            .with_cache_scope(CacheScope::Private))
    }

    async fn call_tool(
        &self,
        request: CallToolRequestParams,
        context: RequestContext<RoleServer>,
    ) -> Result<CallToolResponse, ErrorData> {
        let owner = caller(&context)?;
        self.call(&request, &owner).map(Into::into)
    }

    fn get_tool(&self, name: &str) -> Option<Tool> {
        tools().into_iter().find(|tool| tool.name == name)
    }
}

pub async fn serve_stdio() -> Result<(), Box<dyn Error + Send + Sync>> {
    let service = BasketServer::new(Store::default(), "stdio")
        .serve(stdio())
        .await?;
    service.waiting().await?;
    Ok(())
}

fn owner_for(value: Option<&HeaderValue>) -> Option<&'static str> {
    // Public teaching credentials, valid only on these loopback listeners.
    match value?.to_str().ok()? {
        "Bearer local-alice" => Some("alice"),
        "Bearer local-bob" => Some("bob"),
        _ => None,
    }
}

fn is_local_host(headers: &HeaderMap) -> bool {
    let Some(host) = headers.get(header::HOST).and_then(|value| value.to_str().ok()) else {
        return false;
    };
    let name = match host.rsplit_once(':') {
        Some((name, port)) if !name.contains(':') && port.bytes().all(|b| b.is_ascii_digit()) => {
            name
        }
        _ => host,
    };
    matches!(name.to_ascii_lowercase().as_str(), "127.0.0.1" | "localhost")
}

fn is_local_origin(value: &HeaderValue) -> bool {
    let Ok(value) = value.to_str() else {
        return false;
    };
    let Some((scheme, authority)) = value.split_once("://") else {
        return false;
    };
    if scheme != "http"
        || authority.is_empty()
        || authority
            .chars()
            .any(|character| matches!(character, '/' | '?' | '#' | '@'))
    {
        return false;
    }
    let Ok(origin) = value.parse::<axum::http::Uri>() else {
        return false;
    };
    matches!(origin.scheme_str(), Some("http"))
        && matches!(
            origin.host().map(str::to_ascii_lowercase).as_deref(),
            Some("127.0.0.1" | "localhost")
        )
        && origin
            .authority()
            .is_some_and(|parsed_authority| parsed_authority.as_str() == authority)
}

/// Allow loopback origins and assign fixed local teaching identities.
pub async fn local_boundary(mut request: Request, next: Next) -> Response {
    if request
        .headers()
        .get(header::ORIGIN)
        .is_some_and(|origin| !is_local_origin(origin))
        || !is_local_host(request.headers())
    {
        return (StatusCode::FORBIDDEN, "Use a loopback host and origin").into_response();
    }
    let Some(owner) = owner_for(request.headers().get(header::AUTHORIZATION)) else {
        return (StatusCode::UNAUTHORIZED, "Use a documented local teaching credential")
            .into_response();
    };
    request.extensions_mut().insert(Caller(owner.to_owned()));
    next.run(request).await
}

fn replica_app(store: Store, replica: &'static str) -> Router {
    let config = StreamableHttpServerConfig::default()
        .with_legacy_session_mode(false)
        .with_stateless_protocol_metadata_required(true)
        .with_json_response(true);
    let service = StreamableHttpService::new(
        move || Ok(BasketServer::new(store.clone(), replica)),
        LocalSessionManager::default().into(),
        config,
    );
    Router::new()
        .route_service("/mcp", service)
        .layer(middleware::from_fn(local_boundary))
}

struct Gateway {
    replicas: Vec<(String, &'static str)>,
    next: AtomicUsize,
    http: reqwest::Client,
}

/// Round-robin each request so consecutive calls land on different replicas.
async fn forward(State(gateway): State<Arc<Gateway>>, request: Request) -> Response {
    let index = gateway.next.fetch_add(1, Ordering::Relaxed) % gateway.replicas.len();
    let (base, name) = &gateway.replicas[index];
    let (parts, body) = request.into_parts();
    let Ok(body) = axum::body::to_bytes(body, MAX_BODY_BYTES).await else {
        return (StatusCode::PAYLOAD_TOO_LARGE, "Request body is too large").into_response();
    };
    let mut headers = parts.headers;
    for hop in [
        header::HOST,
        header::CONTENT_LENGTH,
        header::CONNECTION,
        header::TRANSFER_ENCODING,
    ] {
        headers.remove(hop);
    }
    let reply = gateway
        .http
        .request(parts.method, format!("{base}{}", parts.uri.path()))
        .headers(headers)
        .body(body)
        .send()
        .await;
    let Ok(reply) = reply else {
        return (StatusCode::BAD_GATEWAY, "Replica unavailable").into_response();
    };
    let status = reply.status();
    let content_type = reply
        .headers()
        .get(header::CONTENT_TYPE)
        .cloned()
        .unwrap_or_else(|| HeaderValue::from_static("text/plain"));
    let Ok(bytes) = reply.bytes().await else {
        return (StatusCode::BAD_GATEWAY, "Replica response failed").into_response();
    };
    (
        status,
        [
            (header::CONTENT_TYPE, content_type),
            (HeaderName::from_static("x-replica"), HeaderValue::from_static(name)),
        ],
        bytes,
    )
        .into_response()
}

/// Start replicas A and B on ephemeral ports, then a gateway on `port`.
/// The first stdout line is `{"url": ...}` so a test can find the gateway.
pub async fn serve_http(port: u16) -> io::Result<()> {
    let store = Store::default();
    let mut tasks = JoinSet::new();
    let mut replicas = Vec::new();
    for name in ["A", "B"] {
        let listener = TcpListener::bind(("127.0.0.1", 0)).await?;
        replicas.push((format!("http://{}", listener.local_addr()?), name));
        let app = replica_app(store.clone(), name);
        tasks.spawn(async move { axum::serve(listener, app).await });
    }
    let http = reqwest::Client::builder()
        .no_proxy()
        .build()
        .map_err(io::Error::other)?;
    let gateway = Arc::new(Gateway {
        replicas,
        next: AtomicUsize::new(0),
        http,
    });
    let listener = TcpListener::bind(("127.0.0.1", port)).await?;
    let url = format!("http://{}/mcp", listener.local_addr()?);
    let app = Router::new()
        .fallback(forward)
        .with_state(gateway)
        .layer(middleware::from_fn(local_boundary));
    tasks.spawn(async move { axum::serve(listener, app).await });
    let mut stdout = io::stdout().lock();
    writeln!(stdout, "{}", json!({"url": url}))?;
    stdout.flush()?;
    drop(stdout);
    match tasks.join_next().await {
        Some(Ok(result)) => result,
        Some(Err(error)) => Err(io::Error::other(error)),
        None => Ok(()),
    }
}

#[cfg(test)]
mod tests {
    use super::*;

    #[test]
    fn handles_are_bound_to_owner_and_allowlist() {
        let store = Store::default();
        let basket = store.create_basket("alice").unwrap();
        assert_eq!(basket.len(), 32, "24 random bytes encode to 32 base64url characters");
        assert_ne!(basket, store.create_basket("alice").unwrap());
        assert_eq!(store.add_document("bob", &basket, "guide"), Err("Basket unavailable"));
        assert_eq!(store.add_document("alice", "missing", "guide"), Err("Basket unavailable"));
        assert_eq!(
            store.add_document("alice", &basket, "../private.txt"),
            Err("Unknown document key; choose guide")
        );
        assert_eq!(store.add_document("alice", &basket, "guide").unwrap(), ["guide"]);
        assert_eq!(store.add_document("alice", &basket, "guide").unwrap(), ["guide"]);
    }

    #[test]
    fn baskets_expire_and_the_limit_recovers_after_expiry() {
        let store = Store::default();
        let start = Instant::now();
        let basket = store.create_basket_at("alice", start).unwrap();
        for _ in 1..MAX_BASKETS {
            store.create_basket_at("alice", start).unwrap();
        }
        assert_eq!(
            store.create_basket_at("alice", start),
            Err("Basket limit reached; wait for expiry")
        );
        let later = start + BASKET_TTL + Duration::from_secs(1);
        assert_eq!(
            store.add_document_at("alice", &basket, "guide", later),
            Err("Basket unavailable")
        );
        assert!(store.create_basket_at("alice", later).is_ok());
    }

    #[test]
    fn boundary_accepts_only_documented_tokens_and_loopback_hosts() {
        assert_eq!(owner_for(Some(&HeaderValue::from_static("Bearer local-alice"))), Some("alice"));
        assert_eq!(owner_for(Some(&HeaderValue::from_static("Bearer local-bob"))), Some("bob"));
        assert_eq!(owner_for(Some(&HeaderValue::from_static("Bearer local-unknown"))), None);
        assert_eq!(owner_for(None), None);
        let host = |value: &'static str| {
            let mut headers = HeaderMap::new();
            headers.insert(header::HOST, HeaderValue::from_static(value));
            is_local_host(&headers)
        };
        assert!(host("127.0.0.1:8017"));
        assert!(host("localhost"));
        assert!(!host("example.com:8017"));
        assert!(!host("[::1]:8017"));
        assert!(!is_local_host(&HeaderMap::new()));
    }

    #[test]
    fn origin_policy_accepts_loopback_and_rejects_other_origins() {
        for origin in ["http://localhost", "http://127.0.0.1"] {
            assert!(is_local_origin(&HeaderValue::from_str(origin).unwrap()), "{origin}");
        }
        for origin in [
            "",
            "https://example.com",
            "http://localhost.example",
            "http://localhost/",
            "file:///",
        ] {
            assert!(!is_local_origin(&HeaderValue::from_str(origin).unwrap()), "{origin}");
        }
    }

    #[test]
    fn tools_are_listed_in_a_fixed_order() {
        let names: Vec<_> = tools().into_iter().map(|tool| tool.name).collect();
        assert_eq!(names, ["create_basket", "add_document"]);
    }
}
