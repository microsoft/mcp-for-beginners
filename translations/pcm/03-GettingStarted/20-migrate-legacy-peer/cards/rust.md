# Rust migration card

> Dis lesson target [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Use dis card to move one Rust MCP peer from di 2025-11-25 revision go
2026-07-28 wit di official SDK, `rmcp` 3.12.1. E cover how client
dey choose revision, di MRTR-aware response types, and where server state
dey stay. E no get extension exercises.

Source links dey point to di
[`rmcp-v3.12.1` tag](https://github.com/modelcontextprotocol/rust-sdk/tree/rmcp-v3.12.1/crates/rmcp/src).
Paths dey relative to `crates/rmcp/src`.

## Choose where to start

- **Client.** `ServiceExt::serve` still dey run di old `initialize`
  handshake (`service/client.rs`, line 746). To talk 2026-07-28, call
  `ClientServiceExt::serve_with_lifecycle` (line 768) wit
  `ClientLifecycleMode` (lines 749–762). Di
  [rmcp-v3.0.0 release notes](https://github.com/modelcontextprotocol/rust-sdk/releases/tag/rmcp-v3.0.0)
  talk say clients “opt into dis lifecycle wit `serve_with_lifecycle` and
  `ClientLifecycleMode::Discover` or `Auto`".
- **Server.** Return di versions wey you support from
  `ServerHandler::supported_protocol_versions`. If di list no get any version
  wit handshake, rmcp reject am `initialize` wit `-32022`
  (`service/server.rs`, `negotiate_protocol_version`, lines 478–505). For
  HTTP, use `StreamableHttpServerConfig::with_legacy_session_mode(false)`
  (wey dem rename from `with_stateful_mode` inside
  [#999](https://github.com/modelcontextprotocol/rust-sdk/pull/999)).

## How Discover and Auto dey choose revision

Both modes first send `server/discover` through `discover_startup`
(`service/client.rs`, lines 1070–1190):

- Di request `_meta` name each entry for `preferred_versions` one after di other.
  Di version for `ClientConfig::with_protocol_version` no dey use here.
- For `DiscoverResult`, rmcp choose di first preferred version wey di
  server list (`select_protocol_version`, line 326). If dem no match, e
  return `NoCompatibleProtocolVersion` (line 1126). An empty
  `preferred_versions` return `NoPreferredProtocolVersion` (line 1083).
- For `-32022`, rmcp try again wit di next preferred version wey di error
  `data.supported` list, or return `NoCompatibleProtocolVersion`
  (line 1169).
- One successful response wey no be `DiscoverResult`, like `{}`, return
  `ExpectedInitResult` (line 1143). No mode dey fall back.
- Any oda correlated JSON-RPC error mean say di peer na legacy (line 1187),
  except `-32021` and `-32020`, wey be modern rejections
  (`is_modern_rejection_code`, line 973). Dem return transport errors; dem no
  treat dem as legacy.
- For Streamable HTTP, 4xx reply to `server/discover` turn to correlated
  JSON-RPC error. rmcp keep di server own error, or create `-32600`
  for empty or plain-text body. 401 and 403 remain transport errors
  (`transport/streamable_http_client.rs`, `legacy_discover_response`,
  lines 412–454).

Di modes differ only for wetin happen next (`service/client.rs`,
lines 886–964):

- **`Initialize`** no dey ever send `server/discover`. E run di `initialize`
  handshake wit di `ClientConfig` version.
- **`Discover { preferred_versions }`** return legacy peer error:
  “Discover mode does not fall back” (line 902). E no get timeout wey dem build inside,
  so e go keep waiting if peer no talk.
- **`Auto { preferred_versions, legacy_version }`** run `initialize` after one
  legacy reply. If dat one fail, e return `LegacyFallbackFailed` wit both
  errors (lines 924–937). E also fall back if peer no reply within
  10 seconds (`DEFAULT_AUTO_DISCOVER_TIMEOUT`, line 764), then e ignore one
  late discover reply (lines 939–951). Di fallback `initialize` use
  `legacy_version` if e dey `Some`, if not, use di `ClientConfig` version
  (lines 926–928 and 941–943).

Di `ClientConfig` version dey default to `ProtocolVersion::LATEST`, wey be
2026-07-28 (`model.rs`, lines 156–159 and 176). Dat revision no get
handshake, so fallback wey no pin `Auto` send `initialize` wit
`"protocolVersion": "2026-07-28"`. Pin am wit
`legacy_version: Some(ProtocolVersion::LATEST_WITH_INITIALIZE)` (2025-11-25,
`model.rs`, line 201). You no fit configure di 10-second timeout through
`serve_with_lifecycle` (line 862).

### Measured selection

We run every mode against di frozen peers for dis lesson wit di `lifecycle`
example wey dey inside di
[Rust stateless core solution](../../17-stateless-core/solution/rust/README.md).
Di first five rows use `legacy_peer.py --discover-error <reply>`. Di HTTP
rows use `http_peer.py --discover-status <status>`. Date na di revision wey
dem `peer_info().protocol_version` report; any oda thing na di startup
error. `Auto` give di same result whether dem pin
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

Pinning matter for wetin go through di wire, no be for dis table. For fallback, if you no pin `Auto`
send `initialize` wit `"protocolVersion": "2026-07-28"`, but if you pin am `Auto`
send 2025-11-25.

Wetin dis mean for your client:

- `Auto` downgrade for any error wey look like legacy, including `-32602` and
  `-32000`, and if peer slow. After startup, check
  `peer_info().protocol_version` and log am or refuse downgrade.
- `Auto` no downgrade for HTTP 401 or 403, so auth front no fit force am
  to use legacy handshake.
- `Discover` no dey downgrade at all, but e no timeout if peer no talk.
  Wrap `serve_with_lifecycle` inside `tokio::time::timeout`.
- One `Initialize` client no fit reach server wey only support 2026-07-28.

## Di existing Rust HTTP client dey use Discover

[`calculator-httpclient`](../../../../../03-GettingStarted/06-http-streaming/solution/rust/calculator-httpclient/src/main.rs)
for lesson 06 call `serve_with_lifecycle` wit
`ClientLifecycleMode::Discover { preferred_versions: vec![V_2026_07_28] }`
over `StreamableHttpClientTransport` (lines 20–27). E print di selected
revision from `peer_info()` (lines 32 and 40). E own
`with_protocol_version(V_2026_07_28)` call (lines 14–18) no affect
Discover selection.

As e no get fallback, e fail against every legacy peer. Against
`http_peer.py`, e exit wit `-32600` for empty 400, `AuthRequired` for
401, and `InsufficientScope` for 403. E smoke test check say di
requests dey `server/discover`, `tools/list`, den `tools/call`, wit
`Mcp-Method`, `Mcp-Protocol-Version: 2026-07-28`, per-request `_meta`, and no
`Mcp-Session-Id`.

## MRTR-aware response types

- **Server.** `ServerHandler::call_tool` return `CallToolResponse`, no be
  `CallToolResult` (`handler/server.rs`, line 639). `get_prompt` and
  `read_resource` return `GetPromptResponse` and `ReadResourceResponse`
  (lines 511 and 553). `CallToolResponse` na `Complete`, `InputRequired`, or
  `Task` (`model/mrtr.rs`, lines 105–113), and `CallToolResult` convert am wit
  `.into()` (line 115). rmcp send `input_required` only to peers wey use 2026-07-28
  (`handler/server.rs`, lines 86–113).
- **Client.** `RunningService::call_tool` answer `input_required` rounds
  through your `ClientHandler`, reach `DEFAULT_MRTR_MAX_ROUNDS` (10), and
  return one final `CallToolResult` (`service/client.rs`, line 2417;
  `model/mrtr.rs`, line 53). `Peer::call_tool` send one round and treat any
  MRTR or task reply as unexpected (line 1832). To check di raw reply, use
  `call_tool_once` (line 1583).

Di lesson 17 server return `Complete` results only. E no test
`InputRequired` or `Task`.

## Keep state outside di per-request handler

Di rmcp-v3.0.0 release notes talk say: “RMCP dey create fresh handler for each
request, so persistent state must dey outside di handler.” Di
`StreamableHttpServerConfig` docs add say requests for 2026-07-28 “always dey
serve without state” no matter di legacy session setting
(`transport/streamable_http_server/tower.rs`, lines 227–230).

Di lesson 17 server keep its baskets inside one `Store` (an
`Arc<Mutex<HashMap>>`) and clone am inside each handler for di service factory
(`replica_app` inside
[`src/lib.rs`](../../../../../03-GettingStarted/17-stateless-core/solution/rust/src/lib.rs)):

```rust
let service = StreamableHttpService::new(
    move || Ok(BasketServer::new(store.clone(), replica)),
    LocalSessionManager::default().into(),
    config,
);
```

Each handle belong to di caller wey create am, so client wey move
between replicas go keep its basket and other callers no fit use am.

## Tier and extensions

Rust na Tier 1 for di [SDK list](https://modelcontextprotocol.io/docs/sdk).
Di [SDK tiers page](https://modelcontextprotocol.io/community/sdk-tiers)
talk say Tier 1 SDKs “implement every non-experimental feature” and say
“protocol extensions (like Tasks and MCP Apps) no dey required for any
tier”. rmcp 3.12.1 get types for di `io.modelcontextprotocol/tasks`
extension, but dis lesson no test dem. No claim say Rust support extension
based on dis card.

## Run di old-peer exercise

Di [Rust old-peer exercise](../solution/rust/README.md) run di lesson
old-peer/and modern-peer tests against di frozen Python peers. From
`03-GettingStarted\20-migrate-legacy-peer\solution\rust`, run
`cargo test --locked` and expect 13 tests to pass for four binaries.

Di tests confirm di measured selection table and add say:

- **`Discover`** return di legacy peer error after e send only
  `server/discover`, so e no dey ever downgrade without tell you.
- **`Auto`** dey send `initialize` and dey choose 2025-11-25 for `-32601`,
  `-32602`, `-32000`, one empty HTTP 400, and 10 seconds wey no sound. E still
  dey fall back to `-32010` from the probe. If e meet one strict modern peer, that
  go end for `LegacyFallbackFailed` with both errors.
- After `Auto` e fall back, `initialize` no get timeout, so wrap startup inside
  `tokio::time::timeout` for both modes.
- rmcp no dey validate `structuredContent` against `outputSchema` for the
  client, so wetin the exercise get `try_tool` dey do am.

## Run the parity check

Use Rust 1.100.1 and Python 3.13.17 with `mcp==2.3.0`. From
`03-GettingStarted\17-stateless-core\solution\rust`:

```powershell
cargo build --locked
cargo test --locked
python -W error ..\..\test_protocol.py -- target\debug\server
python -W error ..\..\test_transcript.py -- target\debug\server
```

Wetin you suppose see:

- **Cargo:** `4 passed` (unit tests) and `2 passed` (`tests/wire.rs`).
- **protocol test:** `Ran 5 tests` and `OK`.
- **transcript test:** `Ran 1 test` and `OK`. The test dey play all nine steps again
  of the shared wire transcript.

To reproduce one row for the selection table, run the `lifecycle` example with one
mode (`initialize`, `discover`, `auto`, or `auto-pinned`) and one peer:

```powershell
cargo run --locked --quiet --example lifecycle -- auto `
  python ..\..\..\20-migrate-legacy-peer\solution\python\legacy_peer.py `
  --discover-error invalid-params
```

Wetin you suppose see `CONNECTED after 0.2s: protocol 2025-11-25; tools/list -> Ok(1)`. With
`discover`, expect `ERROR after 0.1s: JSON-RPC error: -32602: Invalid request
parameters` and exit code 1. Timings fit change.

For one HTTP peer, start `http_peer.py` for one terminal. E go print
`Serving http://127.0.0.1:<port>/mcp`. For one second terminal, pass that URL:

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

Wetin you suppose see `1 passed` from `tests/smoke.rs`.

These checks cover discovery, the per-request envelope and version errors,
cache hints with one fixed tool order, one handle wey dey tied to the caller across two
replicas, and lifecycle selection against frozen peers. Dem no cover
MRTR `input_required` rounds, `subscriptions/listen`, resources, or any
extension.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dis document don translate wit AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). Even tho we dey try make am correct, abeg make you know say automated translation fit get errors or mistakes. Di original document for dia own language na im be di correct source. For important info, make person wey sabi human translation do am. We no go responsible for any misunderstanding or wrong understanding wey fit happen because of dis translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->