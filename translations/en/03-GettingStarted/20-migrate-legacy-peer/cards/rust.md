# Rust migration card

> This lesson targets [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Use this card to move a Rust MCP peer from the 2025-11-25 revision to
2026-07-28 with the official SDK, `rmcp` 3.12.1. It covers how a client
selects a revision, the MRTR-aware response types, and where server state
lives. It has no extension exercises.

Source links point at the
[`rmcp-v3.12.1` tag](https://github.com/modelcontextprotocol/rust-sdk/tree/rmcp-v3.12.1/crates/rmcp/src).
Paths are relative to `crates/rmcp/src`.

## Choose the entry point

- **Client.** `ServiceExt::serve` still runs the legacy `initialize`
  handshake (`service/client.rs`, line 746). To speak 2026-07-28, call
  `ClientServiceExt::serve_with_lifecycle` (line 768) with a
  `ClientLifecycleMode` (lines 749–762). The
  [rmcp-v3.0.0 release notes](https://github.com/modelcontextprotocol/rust-sdk/releases/tag/rmcp-v3.0.0)
  say clients "opt into this lifecycle with `serve_with_lifecycle` and
  `ClientLifecycleMode::Discover` or `Auto`".
- **Server.** Return the versions you support from
  `ServerHandler::supported_protocol_versions`. If the list has no version
  with a handshake, rmcp rejects `initialize` with `-32022`
  (`service/server.rs`, `negotiate_protocol_version`, lines 478–505). Over
  HTTP, use `StreamableHttpServerConfig::with_legacy_session_mode(false)`
  (renamed from `with_stateful_mode` in
  [#999](https://github.com/modelcontextprotocol/rust-sdk/pull/999)).

## How Discover and Auto select a revision

Both modes send `server/discover` first, through `discover_startup`
(`service/client.rs`, lines 1070–1190):

- The request's `_meta` names each entry of `preferred_versions` in turn.
  The version in `ClientConfig::with_protocol_version` isn't used here.
- On a `DiscoverResult`, rmcp picks the first preferred version that the
  server lists (`select_protocol_version`, line 326). If none match, it
  returns `NoCompatibleProtocolVersion` (line 1126). An empty
  `preferred_versions` returns `NoPreferredProtocolVersion` (line 1083).
- On `-32022`, rmcp retries with the next preferred version that the error's
  `data.supported` lists, or returns `NoCompatibleProtocolVersion`
  (line 1169).
- A success that isn't a `DiscoverResult`, such as `{}`, returns
  `ExpectedInitResult` (line 1143). Neither mode falls back.
- Any other correlated JSON-RPC error marks the peer as legacy (line 1187),
  except `-32021` and `-32020`, which are modern rejections
  (`is_modern_rejection_code`, line 973). Transport errors are returned, not
  treated as legacy.
- Over Streamable HTTP, a 4xx reply to `server/discover` becomes a correlated
  JSON-RPC error. rmcp keeps the server's own error, or synthesizes `-32600`
  for an empty or plain-text body. 401 and 403 stay transport errors
  (`transport/streamable_http_client.rs`, `legacy_discover_response`,
  lines 412–454).

The modes differ only in what happens next (`service/client.rs`,
lines 886–964):

- **`Initialize`** never sends `server/discover`. It runs the `initialize`
  handshake with the `ClientConfig` version.
- **`Discover { preferred_versions }`** returns a legacy peer's error:
  "Discover mode does not fall back" (line 902). It has no built-in timeout,
  so it keeps waiting on a silent peer.
- **`Auto { preferred_versions, legacy_version }`** runs `initialize` after a
  legacy reply. If that fails, it returns `LegacyFallbackFailed` with both
  errors (lines 924–937). It also falls back if the peer doesn't reply within
  10 seconds (`DEFAULT_AUTO_DISCOVER_TIMEOUT`, line 764), and then ignores a
  late discover reply (lines 939–951). The fallback `initialize` uses
  `legacy_version` if it's `Some`, else the `ClientConfig` version
  (lines 926–928 and 941–943).

The `ClientConfig` version defaults to `ProtocolVersion::LATEST`, which is
2026-07-28 (`model.rs`, lines 156–159 and 176). That revision has no
handshake, so an unpinned `Auto` fallback sends `initialize` with
`"protocolVersion": "2026-07-28"`. Pin it with
`legacy_version: Some(ProtocolVersion::LATEST_WITH_INITIALIZE)` (2025-11-25,
`model.rs`, line 201). The 10-second timeout isn't configurable through
`serve_with_lifecycle` (line 862).

### Measured selection

We ran every mode against the lesson's frozen peers with the `lifecycle`
example in the
[Rust stateless core solution](../../17-stateless-core/solution/rust/README.md).
The first five rows use `legacy_peer.py --discover-error <reply>`. The HTTP
rows use `http_peer.py --discover-status <status>`. A date is the revision
that `peer_info().protocol_version` reported; anything else is the startup
error. `Auto` gave the same result with and without a pinned
`legacy_version`.

| Peer reply | `Initialize` | `Discover` | `Auto` |
| --- | --- | --- | --- |
| `method-not-found` | 2025-11-25 | `-32601` | 2025-11-25 |
| `invalid-params` | 2025-11-25 | `-32602` | 2025-11-25 |
| `implementation-defined` | 2025-11-25 | `-32000` | 2025-11-25 |
| `empty-result` | 2025-11-25 | `ExpectedInitResult` | `ExpectedInitResult` |
| `silent` | 2025-11-25 | No result after 20 s | 2025-11-25 after 10 s |
| HTTP 400, empty body | 2025-11-25 | `-32600` | 2025-11-25 |
| HTTP 401 | 2025-11-25 | `AuthRequired` | `AuthRequired` |
| HTTP 403 | 2025-11-25 | `InsufficientScope` | `InsufficientScope` |
| `modern_peer.py` | 2025-11-25 | 2026-07-28 | 2026-07-28 |
| Rust 17 server | `-32022` | 2026-07-28 | 2026-07-28 |

Pinning matters on the wire, not in this table. On fallback, unpinned `Auto`
sends `initialize` with `"protocolVersion": "2026-07-28"`, and pinned `Auto`
sends 2025-11-25.

What this means for your client:

- `Auto` downgrades on any legacy-looking error, including `-32602` and
  `-32000`, and on a slow peer. After startup, check
  `peer_info().protocol_version` and log or refuse a downgrade.
- `Auto` doesn't downgrade on HTTP 401 or 403, so an auth front can't push it
  onto the legacy handshake.
- `Discover` never downgrades, but it doesn't time out on a silent peer.
  Wrap `serve_with_lifecycle` in `tokio::time::timeout`.
- An `Initialize` client can't reach a 2026-07-28-only server.

## The existing Rust HTTP client uses Discover

[`calculator-httpclient`](../../../../../03-GettingStarted/06-http-streaming/solution/rust/calculator-httpclient/src/main.rs)
in lesson 06 calls `serve_with_lifecycle` with
`ClientLifecycleMode::Discover { preferred_versions: vec![V_2026_07_28] }`
over `StreamableHttpClientTransport` (lines 20–27). It prints the selected
revision from `peer_info()` (lines 32 and 40). Its
`with_protocol_version(V_2026_07_28)` call (lines 14–18) doesn't affect
Discover selection.

Because it has no fallback, it fails against every legacy peer. Against
`http_peer.py`, it exits with `-32600` for an empty 400, `AuthRequired` for
401, and `InsufficientScope` for 403. Its smoke test checks that the
requests are `server/discover`, `tools/list`, then `tools/call`, with
`Mcp-Method`, `Mcp-Protocol-Version: 2026-07-28`, per-request `_meta`, and no
`Mcp-Session-Id`.

## MRTR-aware response types

- **Server.** `ServerHandler::call_tool` returns `CallToolResponse`, not
  `CallToolResult` (`handler/server.rs`, line 639). `get_prompt` and
  `read_resource` return `GetPromptResponse` and `ReadResourceResponse`
  (lines 511 and 553). `CallToolResponse` is `Complete`, `InputRequired`, or
  `Task` (`model/mrtr.rs`, lines 105–113), and `CallToolResult` converts with
  `.into()` (line 115). rmcp sends `input_required` only to 2026-07-28 peers
  (`handler/server.rs`, lines 86–113).
- **Client.** `RunningService::call_tool` answers `input_required` rounds
  through your `ClientHandler`, up to `DEFAULT_MRTR_MAX_ROUNDS` (10), and
  returns a final `CallToolResult` (`service/client.rs`, line 2417;
  `model/mrtr.rs`, line 53). `Peer::call_tool` sends one round and treats an
  MRTR or task reply as unexpected (line 1832). To inspect the raw reply, use
  `call_tool_once` (line 1583).

The lesson 17 server returns `Complete` results only. It doesn't exercise
`InputRequired` or `Task`.

## Keep state outside the per-request handler

The rmcp-v3.0.0 release notes say: "RMCP creates a fresh handler per
request, so persistent state must live outside the handler." The
`StreamableHttpServerConfig` docs add that 2026-07-28 requests "are always
served statelessly" whatever the legacy session setting
(`transport/streamable_http_server/tower.rs`, lines 227–230).

The lesson 17 server keeps its baskets in a `Store` (an
`Arc<Mutex<HashMap>>`) and clones it into each handler in the service factory
(`replica_app` in
[`src/lib.rs`](../../../../../03-GettingStarted/17-stateless-core/solution/rust/src/lib.rs)):

```rust
let service = StreamableHttpService::new(
    move || Ok(BasketServer::new(store.clone(), replica)),
    LocalSessionManager::default().into(),
    config,
);
```

Each handle is bound to the caller that created it, so a client that moves
between replicas keeps its basket and other callers can't use it.

## Tier and extensions

Rust is Tier 1 on the [SDK list](https://modelcontextprotocol.io/docs/sdk).
The [SDK tiers page](https://modelcontextprotocol.io/community/sdk-tiers)
says Tier 1 SDKs "implement every non-experimental feature" and that
"protocol extensions (such as Tasks and MCP Apps) are not required for any
tier". rmcp 3.12.1 has types for the `io.modelcontextprotocol/tasks`
extension, but this lesson doesn't test them. Don't claim Rust extension
support from this card.

## Run the old-peer exercise

The [Rust old-peer exercise](../solution/rust/README.md) runs the lesson's
old-peer/modern-peer tests against the frozen Python peers. From
`03-GettingStarted\20-migrate-legacy-peer\solution\rust`, run
`cargo test --locked` and expect 13 passing tests in four binaries.

The tests confirm the measured selection table and add:

- **`Discover`** returns the legacy peer's error after sending only
  `server/discover`, so it never downgrades silently.
- **`Auto`** sends `initialize` and selects 2025-11-25 for `-32601`,
  `-32602`, `-32000`, an empty HTTP 400, and 10 seconds of silence. It also
  falls back on `-32010` from the probe. Against a strict modern peer, that
  ends in `LegacyFallbackFailed` with both errors.
- After `Auto` falls back, `initialize` has no timeout, so wrap startup in
  `tokio::time::timeout` in both modes.
- rmcp doesn't validate `structuredContent` against `outputSchema` on the
  client, so the exercise's `try_tool` does.

## Run the parity check

Use Rust 1.100.1 and Python 3.13.17 with `mcp==2.3.0`. From
`03-GettingStarted\17-stateless-core\solution\rust`:

```powershell
cargo build --locked
cargo test --locked
python -W error ..\..\test_protocol.py -- target\debug\server
python -W error ..\..\test_transcript.py -- target\debug\server
```

Expect:

- **Cargo:** `4 passed` (unit tests) and `2 passed` (`tests/wire.rs`).
- **Protocol test:** `Ran 5 tests` and `OK`.
- **Transcript test:** `Ran 1 test` and `OK`. The test replays all nine steps
  of the shared wire transcript.

To reproduce a row of the selection table, run the `lifecycle` example with a
mode (`initialize`, `discover`, `auto`, or `auto-pinned`) and a peer:

```powershell
cargo run --locked --quiet --example lifecycle -- auto `
  python ..\..\..\20-migrate-legacy-peer\solution\python\legacy_peer.py `
  --discover-error invalid-params
```

Expect `CONNECTED after 0.2s: protocol 2025-11-25; tools/list -> Ok(1)`. With
`discover`, expect `ERROR after 0.1s: JSON-RPC error: -32602: Invalid request
parameters` and exit code 1. Timings vary.

For an HTTP peer, start `http_peer.py` in one terminal. It prints
`Serving http://127.0.0.1:<port>/mcp`. In a second terminal, pass that URL:

```powershell
python ..\..\..\20-migrate-legacy-peer\solution\python\http_peer.py `
  --discover-status 400
```

```powershell
cargo run --locked --quiet --example lifecycle -- auto `
  http http://127.0.0.1:<port>/mcp
```

To run the lesson 06 client's smoke test, from
`03-GettingStarted\06-http-streaming\solution\rust\calculator-httpclient`:

```powershell
cargo test --locked
```

Expect `1 passed` from `tests/smoke.rs`.

These checks cover discovery, the per-request envelope and version errors,
cache hints with a fixed tool order, a handle bound to the caller across two
replicas, and lifecycle selection against frozen peers. They don't cover
MRTR `input_required` rounds, `subscriptions/listen`, resources, or any
extension.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
This document has been translated using AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). While we strive for accuracy, please be aware that automated translations may contain errors or inaccuracies. The original document in its native language should be considered the authoritative source. For critical information, professional human translation is recommended. We are not liable for any misunderstandings or misinterpretations arising from the use of this translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->