//! Helpers for the lesson 3.20 old-peer exercise in Rust.
//!
//! The tests in `tests/` start the lesson's frozen Python peers and connect to
//! them with rmcp 3.12.1. These helpers record every JSON-RPC message, decide
//! from that record which protocol revision ran, and keep "unsupported" apart
//! from "failed". They mirror `probe_client.py` in the Python solution.

use std::{
    collections::{BTreeSet, HashMap},
    fmt,
    future::Future,
    path::PathBuf,
    process::Stdio,
    sync::{Arc, Mutex},
    time::Duration,
};

use rmcp::{
    RoleClient, ServiceError,
    model::{
        CallToolRequestParams, ClientCapabilities, ClientConfig, ClientJsonRpcMessage,
        Implementation, JsonObject, ProtocolVersion, ServerJsonRpcMessage,
    },
    service::{ClientInitializeError, ClientLifecycleMode, ClientServiceExt, RunningService},
    transport::{IntoTransport, TokioChildProcess, Transport},
};
use serde_json::{Value, json};
use tokio::{
    io::{AsyncBufReadExt, BufReader, Lines},
    process::{Child, ChildStdout, Command},
};

pub const MODERN: &str = "2026-07-28";
pub const LEGACY: &str = "2025-11-25";
pub const PROTOCOL_VERSION_KEY: &str = "io.modelcontextprotocol/protocolVersion";
pub const SENT: &str = "client->server";
pub const RECEIVED: &str = "server->client";

/// A connected rmcp client.
pub type Client = RunningService<RoleClient, ClientConfig>;

// --- Recording the wire -------------------------------------------------------

/// Every JSON-RPC message the client sent or received, in order. Each record
/// is `{"dir": ..., "message": ...}`, the same shape as the Python traces.
#[derive(Clone, Default)]
pub struct Trace(Arc<Mutex<Vec<Value>>>);

impl Trace {
    fn push<M: rmcp::serde::Serialize>(&self, dir: &str, message: &M) {
        let message = serde_json::to_value(message).unwrap_or(Value::Null);
        self.0
            .lock()
            .expect("trace lock")
            .push(json!({ "dir": dir, "message": message }));
    }

    pub fn records(&self) -> Vec<Value> {
        self.0.lock().expect("trace lock").clone()
    }

    /// The method of every request and notification the client sent.
    pub fn sent_methods(&self) -> Vec<String> {
        self.sent().iter().filter_map(|m| m["method"].as_str().map(str::to_owned)).collect()
    }

    /// Every message the client sent with this method.
    pub fn sent_with_method(&self, method: &str) -> Vec<Value> {
        self.sent().into_iter().filter(|m| m["method"] == method).collect()
    }

    fn sent(&self) -> Vec<Value> {
        self.records()
            .into_iter()
            .filter(|record| record["dir"] == SENT)
            .map(|record| record["message"].clone())
            .collect()
    }
}

/// Wraps any client transport and records each message as rmcp hands it to,
/// or receives it from, the transport. That's the JSON that goes on the wire.
pub struct Recording<T> {
    inner: T,
    trace: Trace,
}

impl<T> Recording<T> {
    pub fn new(inner: T, trace: Trace) -> Self {
        Self { inner, trace }
    }
}

impl<T: Transport<RoleClient>> Transport<RoleClient> for Recording<T> {
    type Error = T::Error;

    fn send(
        &mut self,
        item: ClientJsonRpcMessage,
    ) -> impl Future<Output = Result<(), Self::Error>> + Send + 'static {
        self.trace.push(SENT, &item);
        self.inner.send(item)
    }

    fn receive(&mut self) -> impl Future<Output = Option<ServerJsonRpcMessage>> + Send {
        let trace = self.trace.clone();
        let next = self.inner.receive();
        async move {
            let message = next.await;
            if let Some(message) = &message {
                trace.push(RECEIVED, message);
            }
            message
        }
    }

    fn close(&mut self) -> impl Future<Output = Result<(), Self::Error>> + Send {
        self.inner.close()
    }
}

// --- Starting the frozen peers -------------------------------------------------

/// The folder that holds the lesson's frozen Python peers.
pub fn peer_dir() -> PathBuf {
    // Resolve links before going up a level. Windows applies `..` to the text
    // of a path, so `..` after a junction or symlink leaves the real folder.
    // Some Windows long paths can't be resolved; the path as given still works.
    let manifest_dir = PathBuf::from(env!("CARGO_MANIFEST_DIR"));
    let manifest = std::fs::canonicalize(&manifest_dir).unwrap_or(manifest_dir);
    let dir = manifest.parent().expect("the solution folder").join("python");
    strip_verbatim_prefix(dir)
}

fn strip_verbatim_prefix(path: PathBuf) -> PathBuf {
    match path.to_str().and_then(|text| text.strip_prefix(r"\\?\")) {
        Some(rest) if !rest.starts_with(r"UNC\") => PathBuf::from(rest),
        _ => path,
    }
}

/// A command that runs one of the Python peers. Set `PYTHON` to use an
/// interpreter other than `python`.
pub fn peer_command(script: &str, args: &[&str]) -> Command {
    let dir = peer_dir();
    let python = std::env::var("PYTHON").unwrap_or_else(|_| "python".to_owned());
    let mut command = Command::new(python);
    command
        .arg("-u")
        .arg(dir.join(script))
        .args(args)
        .current_dir(&dir)
        .env("PYTHONDONTWRITEBYTECODE", "1")
        .env_remove("WEATHER_TOKEN")
        .kill_on_drop(true);
    command
}

/// Starts a stdio peer and returns a recording transport for it.
pub fn spawn_peer(
    script: &str,
    args: &[&str],
    env: &[(&str, &str)],
) -> (Recording<TokioChildProcess>, Trace) {
    let mut command = peer_command(script, args);
    for (key, value) in env {
        command.env(key, value);
    }
    let (process, _) = TokioChildProcess::builder(command)
        .stderr(Stdio::null())
        .spawn()
        .expect("start the Python peer");
    let trace = Trace::default();
    (Recording::new(process, trace.clone()), trace)
}

/// A running `http_peer.py`. Dropping it stops the server.
pub struct HttpPeer {
    pub url: String,
    _child: Child,
    _stdout: Lines<BufReader<ChildStdout>>,
}

/// Starts `http_peer.py`, which answers `server/discover` with `status`, and
/// waits for the URL it prints.
pub async fn start_http_peer(status: u16) -> HttpPeer {
    let status = status.to_string();
    let mut command = peer_command("http_peer.py", &["--discover-status", &status]);
    command.stdin(Stdio::null()).stdout(Stdio::piped()).stderr(Stdio::null());
    let mut child = command.spawn().expect("start http_peer.py");
    let mut stdout = BufReader::new(child.stdout.take().expect("piped stdout")).lines();
    let line = tokio::time::timeout(Duration::from_secs(10), stdout.next_line())
        .await
        .expect("http_peer.py printed its URL in time")
        .expect("read http_peer.py output")
        .expect("http_peer.py printed a line");
    // The line is "Serving http://127.0.0.1:<port>/mcp (Ctrl+C to stop)".
    let url = line
        .split_whitespace()
        .find(|word| word.starts_with("http://"))
        .expect("a URL in the http_peer.py banner")
        .to_owned();
    HttpPeer { url, _child: child, _stdout: stdout }
}

// --- Connecting ----------------------------------------------------------------

pub fn client_config() -> ClientConfig {
    ClientConfig::new(ClientCapabilities::default(), Implementation::new("migration-lab", "1.0.0"))
        .with_protocol_version(ProtocolVersion::V_2026_07_28)
}

/// Modern only: probe with `server/discover` and never fall back.
pub fn discover() -> ClientLifecycleMode {
    ClientLifecycleMode::Discover { preferred_versions: vec![ProtocolVersion::V_2026_07_28] }
}

/// Dual era: probe, then fall back to `initialize` at 2025-11-25.
pub fn auto() -> ClientLifecycleMode {
    ClientLifecycleMode::Auto {
        preferred_versions: vec![ProtocolVersion::V_2026_07_28],
        legacy_version: Some(ProtocolVersion::LATEST_WITH_INITIALIZE),
    }
}

/// Dual era without a pinned legacy version. The fallback `initialize` uses
/// the `ClientConfig` version.
pub fn auto_unpinned() -> ClientLifecycleMode {
    ClientLifecycleMode::Auto {
        preferred_versions: vec![ProtocolVersion::V_2026_07_28],
        legacy_version: None,
    }
}

/// Why `connect` didn't return a client.
#[derive(Debug)]
pub enum StartError {
    /// rmcp returned an error from `serve_with_lifecycle`.
    Init(ClientInitializeError),
    /// Startup didn't finish within the caller's limit.
    TimedOut(Duration),
}

impl StartError {
    /// The peer's JSON-RPC error code, if startup failed with one.
    pub fn json_rpc_code(&self) -> Option<i32> {
        match self {
            Self::Init(ClientInitializeError::JsonRpcError(error)) => Some(error.code.0),
            _ => None,
        }
    }
}

impl fmt::Display for StartError {
    fn fmt(&self, f: &mut fmt::Formatter<'_>) -> fmt::Result {
        match self {
            Self::Init(error) => write!(f, "{error}"),
            Self::TimedOut(limit) => write!(f, "startup didn't finish within {limit:?}"),
        }
    }
}

/// Runs `serve_with_lifecycle` with a time limit. `Discover` has no timeout
/// of its own, and `Auto` has none after it falls back, so always bound it.
pub async fn connect<T, E, A>(
    transport: T,
    mode: ClientLifecycleMode,
    limit: Duration,
) -> Result<Client, StartError>
where
    T: IntoTransport<RoleClient, E, A>,
    E: std::error::Error + Send + Sync + 'static,
{
    match tokio::time::timeout(limit, client_config().serve_with_lifecycle(transport, mode)).await {
        Ok(Ok(client)) => Ok(client),
        Ok(Err(error)) => Err(StartError::Init(error)),
        Err(_) => Err(StartError::TimedOut(limit)),
    }
}

/// The revision rmcp reports after startup.
pub fn negotiated(client: &Client) -> Option<String> {
    client.peer_info().map(|info| info.protocol_version.as_str().to_owned())
}

// --- Failing on a silent downgrade ---------------------------------------------

/// The trace or the client shows a revision other than the one required.
#[derive(Debug, Clone, PartialEq, Eq)]
pub struct SilentDowngrade(pub String);

impl fmt::Display for SilentDowngrade {
    fn fmt(&self, f: &mut fmt::Formatter<'_>) -> fmt::Result {
        f.write_str(&self.0)
    }
}

impl std::error::Error for SilentDowngrade {}

/// Connect-time guard: fail unless rmcp selected 2026-07-28.
pub fn refuse_downgrade(client: &Client) -> Result<(), SilentDowngrade> {
    match negotiated(client) {
        Some(version) if version == MODERN => Ok(()),
        other => Err(SilentDowngrade(format!(
            "expected {MODERN}, but rmcp selected {}",
            other.as_deref().unwrap_or("nothing")
        ))),
    }
}

#[derive(Debug, Clone, Copy, PartialEq, Eq)]
pub enum Era {
    Modern,
    Legacy,
    Unproven,
    Conflict,
}

#[derive(Debug, Clone, PartialEq, Eq)]
pub struct Proof {
    pub era: Era,
    pub version: Option<String>,
    pub detail: String,
}

impl Proof {
    fn new(era: Era, version: Option<String>, detail: impl Into<String>) -> Self {
        Self { era, version, detail: detail.into() }
    }
}

fn meta_version(request: &Value) -> Option<String> {
    request["params"]["_meta"][PROTOCOL_VERSION_KEY].as_str().map(str::to_owned)
}

/// Decides from the wire alone which revision a trace used.
///
/// - Legacy: an `initialize` request got a result, and nothing was discovered.
/// - Modern: a `server/discover` request got a `DiscoverResult`, nothing was
///   initialized, and every later request carried the same `_meta` version.
/// - Unproven: neither the handshake nor discovery succeeded.
pub fn prove_revision(records: &[Value]) -> Proof {
    let mut requests: HashMap<String, &Value> = HashMap::new();
    let mut replies: HashMap<String, &Value> = HashMap::new();
    let mut order: Vec<String> = Vec::new();
    for record in records {
        let message = &record["message"];
        let Some(id) = message.get("id") else { continue };
        let key = id.to_string();
        if record["dir"] == SENT && message.get("method").is_some() {
            requests.insert(key.clone(), message);
            order.push(key);
        } else if record["dir"] == RECEIVED
            && (message.get("result").is_some() || message.get("error").is_some())
        {
            replies.insert(key, message);
        }
    }
    let method = |id: &str| requests[id]["method"].as_str().unwrap_or_default();
    let succeeded = |id: &str| replies.get(id).and_then(|reply| reply.get("result"));

    let initialized: Vec<&String> = order
        .iter()
        .filter(|id| method(id) == "initialize" && succeeded(id).is_some())
        .collect();
    let discovered: Vec<&String> = order
        .iter()
        .filter(|id| {
            method(id) == "server/discover"
                && succeeded(id).is_some_and(|result| result.get("supportedVersions").is_some())
        })
        .collect();

    match (initialized.last(), discovered.last()) {
        (Some(_), Some(_)) => {
            Proof::new(Era::Conflict, None, "both initialize and server/discover succeeded")
        }
        (Some(id), None) => {
            let version = succeeded(id)
                .and_then(|result| result["protocolVersion"].as_str())
                .map(str::to_owned);
            let detail = format!("initialize negotiated {}", version.as_deref().unwrap_or("?"));
            Proof::new(Era::Legacy, version, detail)
        }
        (None, Some(probe)) => {
            let start = order.iter().position(|id| id == *probe).expect("probe in order") + 1;
            let stamped: BTreeSet<Option<String>> = order[start..]
                .iter()
                .filter(|id| method(id) != "server/discover")
                .map(|id| meta_version(requests[id.as_str()]))
                .collect();
            if order[start..].iter().all(|id| method(id) == "server/discover") {
                return Proof::new(
                    Era::Modern,
                    meta_version(requests[probe.as_str()]),
                    "server/discover succeeded; no later requests",
                );
            }
            match stamped.iter().next() {
                Some(Some(version)) if stamped.len() == 1 => Proof::new(
                    Era::Modern,
                    Some(version.clone()),
                    format!("server/discover succeeded and every later request carried {version}"),
                ),
                _ => Proof::new(
                    Era::Conflict,
                    None,
                    format!("later requests carried mixed versions: {stamped:?}"),
                ),
            }
        }
        (None, None) if order.iter().any(|id| replies.contains_key(id)) => Proof::new(
            Era::Unproven,
            None,
            "requests were answered, but no handshake or discovery succeeded",
        ),
        (None, None) => Proof::new(Era::Unproven, None, "the peer never answered"),
    }
}

/// Fails unless the trace proves `version` ran. Use it as a CI guard.
pub fn require_modern(records: &[Value], version: &str) -> Result<Proof, SilentDowngrade> {
    let proof = prove_revision(records);
    if proof.era == Era::Modern && proof.version.as_deref() == Some(version) {
        Ok(proof)
    } else {
        Err(SilentDowngrade(format!(
            "expected {version} on the wire, but the trace shows {:?}: {}",
            proof.era, proof.detail
        )))
    }
}

// --- Unsupported isn't failed --------------------------------------------------

#[derive(Debug, Clone, Copy, PartialEq, Eq)]
pub enum Status {
    /// The request went out and the result is usable.
    Ok,
    /// The peer doesn't offer the feature, so nothing was sent.
    Unsupported,
    /// The request went out and something broke.
    Failed,
}

#[derive(Debug, Clone, PartialEq)]
pub struct Outcome {
    pub status: Status,
    pub detail: String,
    pub structured: Option<Value>,
}

impl Outcome {
    fn new(status: Status, detail: impl Into<String>) -> Self {
        Self { status, detail: detail.into(), structured: None }
    }
}

fn describe(error: &ServiceError) -> String {
    match error {
        ServiceError::McpError(data) => format!("JSON-RPC error {}: {}", data.code.0, data.message),
        other => other.to_string(),
    }
}

/// Calls a tool. A missing capability or tool is unsupported, not failed.
/// rmcp doesn't check `structuredContent` against the tool's `outputSchema`,
/// so this helper does.
pub async fn try_tool(client: &Client, name: &str, arguments: Value) -> Outcome {
    let has_tools = client.peer_info().is_some_and(|info| info.capabilities.tools.is_some());
    if !has_tools {
        return Outcome::new(Status::Unsupported, "the peer doesn't advertise the tools capability");
    }
    let listed = match client.list_tools(None).await {
        Ok(listed) => listed,
        Err(error) => return Outcome::new(Status::Failed, describe(&error)),
    };
    let Some(tool) = listed.tools.into_iter().find(|tool| tool.name == name) else {
        return Outcome::new(
            Status::Unsupported,
            format!("the peer doesn't list a tool named {name:?}"),
        );
    };
    let params = CallToolRequestParams::new(name.to_owned())
        .with_arguments(arguments.as_object().cloned().unwrap_or_default());
    let result = match client.call_tool(params).await {
        Ok(result) => result,
        Err(error) => return Outcome::new(Status::Failed, describe(&error)),
    };
    if result.is_error == Some(true) {
        return Outcome::new(Status::Failed, "the tool reported an error");
    }
    if let Some(schema) = &tool.output_schema
        && let Err(problems) = check_output(schema, result.structured_content.as_ref())
    {
        return Outcome::new(
            Status::Failed,
            format!("structuredContent breaks the output schema: {problems}"),
        );
    }
    Outcome {
        status: Status::Ok,
        detail: "structuredContent matched the output schema".to_owned(),
        structured: result.structured_content,
    }
}

/// Lists resources, or reports unsupported without sending anything.
pub async fn try_resources(client: &Client) -> Outcome {
    let has_resources =
        client.peer_info().is_some_and(|info| info.capabilities.resources.is_some());
    if !has_resources {
        return Outcome::new(
            Status::Unsupported,
            "the peer doesn't advertise the resources capability",
        );
    }
    match client.list_resources(None).await {
        Ok(listed) => Outcome::new(Status::Ok, format!("{} resources", listed.resources.len())),
        Err(error) => Outcome::new(Status::Failed, describe(&error)),
    }
}

// --- A small output-schema check -----------------------------------------------

/// Checks structured content against an output schema. It supports `type`,
/// `properties`, `required`, and `items`, which covers this lesson's tool.
/// Use a full JSON Schema validator for anything bigger.
pub fn check_output(schema: &JsonObject, structured: Option<&Value>) -> Result<(), String> {
    let Some(value) = structured else {
        return Err("the result has no structuredContent".to_owned());
    };
    let mut problems = Vec::new();
    check_value(&Value::Object(schema.clone()), value, "structuredContent", &mut problems);
    if problems.is_empty() { Ok(()) } else { Err(problems.join("; ")) }
}

fn type_matches(expected: &str, value: &Value) -> bool {
    match expected {
        "object" => value.is_object(),
        "array" => value.is_array(),
        "string" => value.is_string(),
        "number" => value.is_number(),
        "integer" => {
            value.is_i64() || value.is_u64() || value.as_f64().is_some_and(|n| n.fract() == 0.0)
        }
        "boolean" => value.is_boolean(),
        "null" => value.is_null(),
        _ => false,
    }
}

fn check_value(schema: &Value, value: &Value, path: &str, problems: &mut Vec<String>) {
    let expected: Vec<&str> = match &schema["type"] {
        Value::String(name) => vec![name.as_str()],
        Value::Array(names) => names.iter().filter_map(Value::as_str).collect(),
        _ => Vec::new(),
    };
    if !expected.is_empty() && !expected.iter().any(|name| type_matches(name, value)) {
        problems.push(format!("{path} should be {}, got {value}", expected.join(" or ")));
        return;
    }
    if let Some(object) = value.as_object() {
        if let Some(properties) = schema["properties"].as_object() {
            for (key, property) in properties {
                if let Some(item) = object.get(key) {
                    check_value(property, item, &format!("{path}.{key}"), problems);
                }
            }
        }
        for key in schema["required"].as_array().into_iter().flatten().filter_map(Value::as_str) {
            if !object.contains_key(key) {
                problems.push(format!("{path} is missing required property {key:?}"));
            }
        }
    }
    if let Some(array) = value.as_array()
        && schema.get("items").is_some()
    {
        for (index, item) in array.iter().enumerate() {
            check_value(&schema["items"], item, &format!("{path}[{index}]"), problems);
        }
    }
}

#[cfg(test)]
mod tests {
    use super::*;

    fn forecast_schema() -> JsonObject {
        json!({
            "type": "object",
            "properties": {
                "city": {"type": "string"},
                "temperature_c": {"type": "number"},
                "conditions": {"type": "string"}
            },
            "required": ["city", "temperature_c", "conditions"]
        })
        .as_object()
        .cloned()
        .expect("an object schema")
    }

    #[test]
    fn check_output_accepts_a_matching_result_and_lists_every_problem() {
        let schema = forecast_schema();
        let good = json!({"city": "Seattle", "temperature_c": 21.5, "conditions": "sunny"});
        assert_eq!(check_output(&schema, Some(&good)), Ok(()));

        let bad = json!({"city": "Seattle", "temperature_c": "warm"});
        let problems = check_output(&schema, Some(&bad)).expect_err("bad output is rejected");
        assert!(
            problems.contains("structuredContent.temperature_c should be number"),
            "{problems}"
        );
        assert!(problems.contains("missing required property \"conditions\""), "{problems}");

        assert!(check_output(&schema, None).is_err(), "a missing result is rejected");
    }

    #[test]
    fn prove_revision_flags_a_request_without_the_modern_meta_version() {
        let discover = json!({"jsonrpc": "2.0", "id": 1, "method": "server/discover",
            "params": {"_meta": {PROTOCOL_VERSION_KEY: MODERN}}});
        let reply = json!({"jsonrpc": "2.0", "id": 1, "result": {"supportedVersions": [MODERN]}});
        let unstamped = json!({"jsonrpc": "2.0", "id": 2, "method": "tools/list"});
        let records = [
            json!({"dir": SENT, "message": discover}),
            json!({"dir": RECEIVED, "message": reply}),
            json!({"dir": SENT, "message": unstamped}),
        ];
        assert_eq!(prove_revision(&records).era, Era::Conflict);
        assert!(require_modern(&records, MODERN).is_err());
    }
}
