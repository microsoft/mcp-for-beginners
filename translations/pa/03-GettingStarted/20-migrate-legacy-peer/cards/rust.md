# Rust ਮਾਈਗ੍ਰੇਸ਼ਨ ਕਾਰਡ

> ਇਹ ਪਾਠ ਨਿਸ਼ਾਨਾ ਬਣਾਉਂਦਾ ਹੈ [MCP ਨਿਰਧਾਰਨ 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

ਇਸ ਕਾਰਡ ਦੀ ਵਰਤੋਂ 2025-11-25 ਰਿਵਿਜ਼ਨ ਤੋਂ Rust MCP ਪੀਅਰ ਨੂੰ ਅਧਿਕਾਰਤ SDK ਨਾਲ
2026-07-28 ਵਿੱਚ ਤਬਦੀਲ ਕਰਨ ਲਈ ਕਰੋ, `rmcp` 3.12.1। ਇਹ ਦੱਸਦਾ ਹੈ ਕਿ ਕਲਾਇੰਟ ਕਿਵੇਂ
ਰਿਵਿਜ਼ਨ ਚੁਣਦਾ ਹੈ, MRTR-ਅਵੇਅਰ ਜਵਾਬ ਕਿਸਮਾਂ ਕੀ ਹਨ, ਅਤੇ ਸਰਵਰ ਦੀ ਸਥਿਤੀ ਕਿੱਥੇ
ਰਹਿੰਦੀ ਹੈ। ਇਸ ਵਿੱਚ ਐਕਸਟੈਂਸ਼ਨ ਅਭਿਆਸ ਨਹੀਂ ਹਨ।

ਸਰੋਤ ਲਿੰਕ
[`rmcp-v3.12.1` ਟੈਗ](https://github.com/modelcontextprotocol/rust-sdk/tree/rmcp-v3.12.1/crates/rmcp/src).
ਦੇ ਅਨੁਸਾਰ ਹਨ। ਪਾਥ `crates/rmcp/src`.

## ਐਂਟਰੀ ਪੁਆਇੰਟ ਚੁਣੋ

- **ਕਲਾਇੰਟ.** `ServiceExt::serve` ਅਜੇ ਵੀ ਪੁਰਾਣਾ `initialize`
  ਹੈਂਡਸ਼ੇਕ (`service/client.rs`, ਲਾਈਨ 746)ਚਲਾਉਂਦਾ ਹੈ। 2026-07-28 ਨਾਲ ਗੱਲ ਕਰਨ ਲਈ, ਕਾਲ ਕਰੋ
  `ClientServiceExt::serve_with_lifecycle` (ਲਾਈਨ 768) ਨਾਲ
  `ClientLifecycleMode` (ਲਾਈਨਾਂ 749–762)।
  [rmcp-v3.0.0 ਰਿਲੀਜ਼ ਨੋਟਸ](https://github.com/modelcontextprotocol/rust-sdk/releases/tag/rmcp-v3.0.0)
  ਦੱਸਦੇ ਹਨ ਕਿ ਕਲਾਇੰਟ ਇਸ ਜੀਵਨ-ਚੱਕਰ ਵਿੱਚ ਸ਼ਾਮਲ ਹੋਣ ਲਈ `serve_with_lifecycle` ਅਤੇ
  `ClientLifecycleMode::Discover` ਜਾਂ `Auto`".
- **ਸਰਵਰ.** ਤੋਂ ਆਪਣੇ ਸਮਰਥਿਤ ਵਰਜਨ ਵਾਪਸ ਕਰੋ
  `ServerHandler::supported_protocol_versions`। ਜੇ ਸੂਚੀ ਵਿੱਚ ਕੋਈ ਵਰਜਨ ਨਹੀਂ ਹੈ
  ਹੈਂਡਸ਼ੇਕ ਨਾਲ, ਤਾਂ rmcp ਰੱਦ ਕਰ ਦਿੰਦਾ ਹੈ `initialize` ਨੂੰ `-32022`
  (`service/server.rs`, `negotiate_protocol_version`, ਲਾਈਨਾਂ 478–505)।
  HTTP ਉੱਤੇ, ਵਰਤੋ `StreamableHttpServerConfig::with_legacy_session_mode(false)`
  (ਦਾ ਨਾਂ ਬਦਲ ਕੇ `with_stateful_mode` ਵਿੱਚ
  [#999](https://github.com/modelcontextprotocol/rust-sdk/pull/999)).

## Discover ਅਤੇ Auto ਰਿਵਿਜ਼ਨ ਕਿਵੇਂ ਚੁਣਦੇ ਹਨ

ਦੋਵੇਂ ਮੋਡ ਪਹਿਲਾਂ ਭੇਜਦੇ ਹਨ `server/discover` ਰਾਹੀਂ `discover_startup`
(`service/client.rs`, ਲਾਈਨਾਂ 1070–1190):

- ਬੇਨਤੀ ਦਾ `_meta` ਹਰ ਐਂਟਰੀ ਦਾ ਨਾਂ ਦਿੰਦਾ ਹੈ `preferred_versions` ਵਾਰੀ-ਵਾਰੀ।
  ਵਰਜਨ `ClientConfig::with_protocol_version` ਇੱਥੇ ਵਰਤਿਆ ਨਹੀਂ ਜਾਂਦਾ।
- ਕਿਸੇ `DiscoverResult`ਉੱਤੇ, rmcp ਪਹਿਲਾ ਪਸੰਦੀਦਾ ਵਰਜਨ ਚੁਣਦਾ ਹੈ ਜਿਸ ਨੂੰ
  ਸਰਵਰ ਸੂਚੀਬੱਧ ਕਰਦਾ ਹੈ (`select_protocol_version`, ਲਾਈਨ 326)। ਜੇ ਕੋਈ ਮੇਲ ਨਹੀਂ ਖਾਂਦਾ, ਤਾਂ ਇਹ
  ਵਾਪਸ ਕਰਦਾ ਹੈ `NoCompatibleProtocolVersion` (ਲਾਈਨ 1126)। ਖਾਲੀ
  `preferred_versions` ਵਾਪਸ ਕਰਦਾ ਹੈ `NoPreferredProtocolVersion` (ਲਾਈਨ 1083).
- ਉੱਤੇ `-32022`ਲਈ, rmcp ਉਸ ਅਗਲੇ ਪਸੰਦੀਦਾ ਵਰਜਨ ਨਾਲ ਮੁੜ ਕੋਸ਼ਿਸ਼ ਕਰਦਾ ਹੈ ਜਿਸ ਨੂੰ ਗਲਤੀ ਦਾ
  `data.supported` ਜ਼ਿਕਰ ਹੈ, ਜਾਂ ਵਾਪਸ ਕਰਦਾ ਹੈ `NoCompatibleProtocolVersion`
  (ਲਾਈਨ 1169).
- ਜੋ ਸਫਲ ਜਵਾਬ `DiscoverResult`ਨਹੀਂ ਹੈ, ਜਿਵੇਂ ਕਿ `{}`ਵਾਪਸ ਕਰਦਾ ਹੈ
  `ExpectedInitResult` (ਲਾਈਨ 1143)। ਕੋਈ ਵੀ ਮੋਡ ਮੁੜ ਪੁਰਾਣੇ ਢੰਗ 'ਤੇ ਨਹੀਂ ਜਾਂਦਾ।
- ਹੋਰ ਕੋਈ ਵੀ ਸੰਬੰਧਿਤ JSON-RPC ਗਲਤੀ ਪੀਅਰ ਨੂੰ ਪੁਰਾਣਾ ਦਰਸਾਉਂਦੀ ਹੈ (ਲਾਈਨ 1187),
  ਸਿਵਾਏ `-32021` ਅਤੇ `-32020`ਦੇ, ਜੋ ਆਧੁਨਿਕ ਅਸਵੀਕਾਰ ਹਨ
  (`is_modern_rejection_code`, ਲਾਈਨ 973)। ਟ੍ਰਾਂਸਪੋਰਟ ਗਲਤੀਆਂ ਵਾਪਸ ਕੀਤੀਆਂ ਜਾਂਦੀਆਂ ਹਨ, ਨਾ ਕਿ
  ਪੁਰਾਣੀਆਂ ਗਲਤੀਆਂ ਮੰਨੀਆਂ ਜਾਂਦੀਆਂ ਹਨ।
- Streamable HTTP ਉੱਤੇ, `server/discover` ਨੂੰ 4xx ਜਵਾਬ ਇੱਕ ਸੰਬੰਧਿਤ
  JSON-RPC ਗਲਤੀ ਵਿੱਚ ਬਦਲ ਜਾਂਦਾ ਹੈ। rmcp ਸਰਵਰ ਦੀ ਆਪਣੀ ਗਲਤੀ ਰੱਖਦਾ ਹੈ, ਜਾਂ ਖਾਲੀ ਜਾਂ ਸਾਦੇ ਟੈਕਸਟ ਵਾਲੀ ਬਾਡੀ ਲਈ `-32600`
  ਬਣਾਉਂਦਾ ਹੈ। 401 ਅਤੇ 403 ਟ੍ਰਾਂਸਪੋਰਟ ਗਲਤੀਆਂ ਹੀ ਰਹਿੰਦੀਆਂ ਹਨ
  (`transport/streamable_http_client.rs`, `legacy_discover_response`,
  ਲਾਈਨਾਂ 412–454).

ਮੋਡ ਸਿਰਫ਼ ਇਸ ਗੱਲ ਵਿੱਚ ਵੱਖਰੇ ਹਨ ਕਿ ਅੱਗੇ ਕੀ ਹੁੰਦਾ ਹੈ (`service/client.rs`,
ਲਾਈਨਾਂ 886–964):

- **`Initialize`** ਕਦੇ ਨਹੀਂ ਭੇਜਦਾ `server/discover`। ਇਹ `initialize`
  ਹੈਂਡਸ਼ੇਕ ਨੂੰ `ClientConfig` ਵਰਜਨ ਨਾਲ ਚਲਾਉਂਦਾ ਹੈ।
- **`Discover { preferred_versions }`** ਪੁਰਾਣੇ ਪੀਅਰ ਦੀ ਗਲਤੀ ਵਾਪਸ ਕਰਦਾ ਹੈ:
  "Discover ਮੋਡ ਮੁੜ ਪੁਰਾਣੇ ਢੰਗ 'ਤੇ ਨਹੀਂ ਜਾਂਦਾ" (ਲਾਈਨ 902)। ਇਸ ਵਿੱਚ ਅੰਦਰੂਨੀ ਸਮਾਂ-ਸੀਮਾ ਨਹੀਂ ਹੈ,
  ਇਸ ਲਈ ਇਹ ਜਵਾਬ ਨਾ ਦੇਣ ਵਾਲੇ ਪੀਅਰ ਦੀ ਉਡੀਕ ਕਰਦਾ ਰਹਿੰਦਾ ਹੈ।
- **`Auto { preferred_versions, legacy_version }`** ਨੂੰ `initialize` ਪੁਰਾਣਾ ਜਵਾਬ ਮਿਲਣ ਤੋਂ ਬਾਅਦ ਚਲਾਉਂਦਾ ਹੈ।
  ਜੇ ਇਹ ਅਸਫਲ ਹੁੰਦਾ ਹੈ, ਤਾਂ ਇਹ `LegacyFallbackFailed` ਦੋਵੇਂ
  ਗਲਤੀਆਂ ਨਾਲ (ਲਾਈਨਾਂ 924–937)ਵਾਪਸ ਕਰਦਾ ਹੈ। ਇਹ ਉਸ ਵੇਲੇ ਵੀ ਮੁੜ ਪੁਰਾਣੇ ਢੰਗ 'ਤੇ ਜਾਂਦਾ ਹੈ ਜੇ ਪੀਅਰ
  10 ਸਕਿੰਟਾਂ (`DEFAULT_AUTO_DISCOVER_TIMEOUT`ਦੇ ਅੰਦਰ ਜਵਾਬ ਨਾ ਦੇਵੇ, ਲਾਈਨ 764); ਫਿਰ ਇਹ
  ਦੇਰ ਨਾਲ ਆਏ Discover ਜਵਾਬ ਨੂੰ (ਅਣਡਿੱਠਾ ਕਰ ਦਿੰਦਾ ਹੈ, ਲਾਈਨਾਂ 939–951)। ਮੁੜ ਪੁਰਾਣੇ ਢੰਗ ਦੀ ਕੋਸ਼ਿਸ਼ `initialize` ਵਰਤਦੀ ਹੈ
  `legacy_version` ਜੇ ਇਹ `Some`ਹੋਵੇ, ਨਹੀਂ ਤਾਂ `ClientConfig` ਵਰਜਨ
  (ਲਾਈਨਾਂ 926–928 ਅਤੇ 941–943).

ਡਿਫ਼ਾਲਟ `ClientConfig` ਵਰਜਨ `ProtocolVersion::LATEST`ਹੈ
2026-07-28 (`model.rs`, ਲਾਈਨਾਂ 156–159 ਅਤੇ 176)। ਉਸ ਰਿਵਿਜ਼ਨ ਵਿੱਚ
ਹੈਂਡਸ਼ੇਕ ਨਹੀਂ ਹੈ, ਇਸ ਲਈ ਬਿਨਾਂ ਪਿੰਨ ਕੀਤਾ `Auto` ਫਾਲਬੈਕ ਭੇਜਦਾ ਹੈ `initialize` ਨਾਲ
`"protocolVersion": "2026-07-28"`ਇਸ ਨੂੰ ਪਿੰਨ ਕਰੋ
`legacy_version: Some(ProtocolVersion::LATEST_WITH_INITIALIZE)` (2025-11-25,
`model.rs`, ਲਾਈਨ 201)। 10 ਸਕਿੰਟਾਂ ਦੀ ਸਮਾਂ-ਸੀਮਾ ਇਸ ਰਾਹੀਂ ਸੰਰਚਿਤ ਨਹੀਂ ਕੀਤੀ ਜਾ ਸਕਦੀ
`serve_with_lifecycle` (ਲਾਈਨ 862).

### ਚੋਣ ਦੀ ਮਾਪੀ ਗਈ ਕਾਰਗੁਜ਼ਾਰੀ

ਅਸੀਂ ਪਾਠ ਦੇ ਫ੍ਰੀਜ਼ ਕੀਤੇ ਪੀਅਰਾਂ ਉੱਤੇ ਹਰ ਮੋਡ ਚਲਾਇਆ, ਨਾਲ `lifecycle`
ਵਿੱਚ ਦਿੱਤੀ ਉਦਾਹਰਨ
[Rust ਸਟੇਟਲੈੱਸ ਕੋਰ ਹੱਲ](../../17-stateless-core/solution/rust/README.md).
ਪਹਿਲੀਆਂ ਪੰਜ ਕਤਾਰਾਂ ਵਰਤਦੀਆਂ ਹਨ `legacy_peer.py --discover-error <reply>`। HTTP
ਕਤਾਰਾਂ ਵਰਤਦੀਆਂ ਹਨ `http_peer.py --discover-status <status>`। ਮਿਤੀ ਉਸ ਰਿਵਿਜ਼ਨ ਦੀ ਹੈ
ਜਿਸ ਦੀ ਰਿਪੋਰਟ `peer_info().protocol_version` ਕੀਤੀ ਗਈ; ਹੋਰ ਕੋਈ ਵੀ ਚੀਜ਼ ਸ਼ੁਰੂਆਤੀ
ਗਲਤੀ ਹੈ। `Auto` ਨੇ ਪਿੰਨ ਕੀਤੇ ਵਰਜਨ ਨਾਲ ਅਤੇ ਬਿਨਾਂ, ਇੱਕੋ ਨਤੀਜਾ ਦਿੱਤਾ
`legacy_version`.

| ਪੀਅਰ ਦਾ ਜਵਾਬ | `Initialize` | `Discover` | `Auto` |
| --- | --- | --- | --- |
| `method-not-found` | 2025-11-25 | `-32601` | 2025-11-25 |
| `invalid-params` | 2025-11-25 | `-32602` | 2025-11-25 |
| `implementation-defined` | 2025-11-25 | `-32000` | 2025-11-25 |
| `empty-result` | 2025-11-25 | `ExpectedInitResult` | `ExpectedInitResult` |
| `silent` | 2025-11-25 | 20 ਸਕਿੰਟਾਂ ਬਾਅਦ ਕੋਈ ਨਤੀਜਾ ਨਹੀਂ | 10 ਸਕਿੰਟਾਂ ਬਾਅਦ 2025-11-25 |
| HTTP 400, ਖਾਲੀ ਬਾਡੀ | 2025-11-25 | `-32600` | 2025-11-25 |
| HTTP 401 | 2025-11-25 | `AuthRequired` | `AuthRequired` |
| HTTP 403 | 2025-11-25 | `InsufficientScope` | `InsufficientScope` |
| `modern_peer.py` | 2025-11-25 | 2026-07-28 | 2026-07-28 |
| Rust ਸਰਵਰ 17 | `-32022` | 2026-07-28 | 2026-07-28 |

ਪਿੰਨ ਕਰਨ ਦਾ ਅਸਰ ਤਾਰ ਉੱਤੇ ਹੁੰਦਾ ਹੈ, ਇਸ ਸਾਰਣੀ ਉੱਤੇ ਨਹੀਂ। ਫਾਲਬੈਕ ਦੌਰਾਨ, ਬਿਨਾਂ ਪਿੰਨ ਕੀਤਾ `Auto`
ਭੇਜਦਾ ਹੈ `initialize` ਨਾਲ `"protocolVersion": "2026-07-28"`; ਅਤੇ ਪਿੰਨ ਕੀਤਾ `Auto`
2025-11-25 ਭੇਜਦਾ ਹੈ।

ਤੁਹਾਡੇ ਕਲਾਇੰਟ ਲਈ ਇਸ ਦਾ ਮਤਲਬ:

- `Auto` ਕਿਸੇ ਵੀ ਪੁਰਾਣੀ ਲੱਗਣ ਵਾਲੀ ਗਲਤੀ ਉੱਤੇ ਡਾਊਨਗ੍ਰੇਡ ਕਰਦਾ ਹੈ, ਜਿਸ ਵਿੱਚ `-32602` ਅਤੇ
  `-32000`ਵੀ ਸ਼ਾਮਲ ਹਨ, ਅਤੇ ਹੌਲੀ ਪ੍ਰਤੀਕਿਰਿਆ ਦੇਣ ਵਾਲੇ ਪੀਅਰ ਉੱਤੇ ਵੀ। ਸ਼ੁਰੂਆਤ ਤੋਂ ਬਾਅਦ ਜਾਂਚੋ
  `peer_info().protocol_version` ਅਤੇ ਡਾਊਨਗ੍ਰੇਡ ਨੂੰ ਲੌਗ ਕਰੋ ਜਾਂ ਰੱਦ ਕਰੋ।
- `Auto` HTTP 401 ਜਾਂ 403 ਉੱਤੇ ਡਾਊਨਗ੍ਰੇਡ ਨਹੀਂ ਕਰਦਾ, ਇਸ ਲਈ ਪ੍ਰਮਾਣਿਕਤਾ ਵਾਲਾ ਫਰੰਟ ਇਸ ਨੂੰ
  ਪੁਰਾਣੇ ਹੈਂਡਸ਼ੇਕ ਵੱਲ ਨਹੀਂ ਧੱਕ ਸਕਦਾ।
- `Discover` ਕਦੇ ਡਾਊਨਗ੍ਰੇਡ ਨਹੀਂ ਕਰਦਾ, ਪਰ ਜਵਾਬ ਨਾ ਦੇਣ ਵਾਲੇ ਪੀਅਰ ਲਈ ਸਮਾਂ-ਸੀਮਾ ਵੀ ਨਹੀਂ ਰੱਖਦਾ।
  ਨੂੰ `serve_with_lifecycle` ਵਿੱਚ ਲਪੇਟੋ `tokio::time::timeout`.
- ਕੋਈ `Initialize` ਕਲਾਇੰਟ ਸਿਰਫ਼ 2026-07-28 ਦਾ ਸਮਰਥਨ ਕਰਨ ਵਾਲੇ ਸਰਵਰ ਤੱਕ ਨਹੀਂ ਪਹੁੰਚ ਸਕਦਾ।

## ਮੌਜੂਦਾ Rust HTTP ਕਲਾਇੰਟ Discover ਵਰਤਦਾ ਹੈ

[`calculator-httpclient`](../../../../../03-GettingStarted/06-http-streaming/solution/rust/calculator-httpclient/src/main.rs)
ਪਾਠ 06 ਵਿੱਚ `serve_with_lifecycle` ਨੂੰ ਕਾਲ ਕਰਦਾ ਹੈ
`ClientLifecycleMode::Discover { preferred_versions: vec![V_2026_07_28] }`
ਉੱਤੇ `StreamableHttpClientTransport` (ਲਾਈਨਾਂ 20–27)। ਇਹ ਚੁਣਿਆ ਹੋਇਆ
ਰਿਵਿਜ਼ਨ ਛਾਪਦਾ ਹੈ `peer_info()` (ਲਾਈਨਾਂ 32 ਅਤੇ 40)ਤੋਂ
`with_protocol_version(V_2026_07_28)` ਦੀ (ਲਾਈਨਾਂ 14–18) ਦਾ Discover ਚੋਣ ਉੱਤੇ ਕੋਈ ਅਸਰ ਨਹੀਂ ਪੈਂਦਾ।
ਕਿਉਂਕਿ ਇਸ ਵਿੱਚ ਫਾਲਬੈਕ ਨਹੀਂ ਹੈ, ਇਹ ਹਰ ਪੁਰਾਣੇ ਪੀਅਰ ਨਾਲ ਅਸਫਲ ਹੁੰਦਾ ਹੈ।

ਦੇ ਮੁਕਾਬਲੇ
`http_peer.py`ਨਾਲ ਬੰਦ ਹੋ ਜਾਂਦਾ ਹੈ `-32600` ਖਾਲੀ 400 ਲਈ, `AuthRequired` ਲਈ
401 ਲਈ, ਅਤੇ `InsufficientScope` 403 ਲਈ। ਇਸ ਦਾ ਸਮੋਕ ਟੈਸਟ ਜਾਂਚਦਾ ਹੈ ਕਿ
ਬੇਨਤੀਆਂ `server/discover`, `tools/list`ਹਨ, ਫਿਰ `tools/call`;
`Mcp-Method`, `Mcp-Protocol-Version: 2026-07-28`ਹਰ ਬੇਨਤੀ ਲਈ `_meta`ਨਾਲ, ਅਤੇ ਕੋਈ
`Mcp-Session-Id`.

## MRTR-ਅਵੇਅਰ ਜਵਾਬ ਕਿਸਮਾਂ

- **ਸਰਵਰ.** `ServerHandler::call_tool` ਵਾਪਸ ਕਰਦਾ ਹੈ `CallToolResponse`ਨਹੀਂ
  `CallToolResult` (`handler/server.rs`ਲਾਈਨ 639). `get_prompt` ਅਤੇ
  `read_resource` ਵਾਪਸ ਕਰਦੇ ਹਨ `GetPromptResponse` ਅਤੇ `ReadResourceResponse`
  (ਲਾਈਨਾਂ 511 ਅਤੇ 553). `CallToolResponse` ਹੈ `Complete`, `InputRequired`, ਜਾਂ
  `Task` (`model/mrtr.rs`ਲਾਈਨਾਂ 105–113)ਅਤੇ `CallToolResult` ਨਾਲ ਤਬਦੀਲ ਕਰਦਾ ਹੈ
  `.into()` (ਲਾਈਨ 115)। rmcp ਭੇਜਦਾ ਹੈ `input_required` ਸਿਰਫ਼ 2026-07-28 ਵਾਲੇ ਪੀਅਰਾਂ ਨੂੰ
  (`handler/server.rs`ਲਾਈਨਾਂ 86–113).
- **ਕਲਾਇੰਟ.** `RunningService::call_tool` ਜਵਾਬ ਦਿੰਦਾ ਹੈ `input_required` ਚੱਕਰਾਂ ਵਿੱਚ
  ਤੁਹਾਡੇ `ClientHandler`ਤੱਕ, ਅਤੇ `DEFAULT_MRTR_MAX_ROUNDS` (10)ਤੱਕ
  ਅੰਤਿਮ ਜਵਾਬ `CallToolResult` (`service/client.rs`ਵਾਪਸ ਕਰਦਾ ਹੈ, ਲਾਈਨ 2417;
  `model/mrtr.rs`ਲਾਈਨ 53). `Peer::call_tool` ਇੱਕ ਚੱਕਰ ਭੇਜਦਾ ਹੈ ਅਤੇ
  MRTR ਜਾਂ ਟਾਸਕ ਜਵਾਬ ਨੂੰ ਅਣਉਮੀਦਿਆ ਮੰਨਦਾ ਹੈ (ਲਾਈਨ 1832)। ਕੱਚਾ ਜਵਾਬ ਵੇਖਣ ਲਈ ਵਰਤੋ
  `call_tool_once` (ਲਾਈਨ 1583).

ਪਾਠ 17 ਦਾ ਸਰਵਰ ਸਿਰਫ਼ `Complete` ਨਤੀਜੇ ਵਾਪਸ ਕਰਦਾ ਹੈ। ਇਹ
`InputRequired` ਜਾਂ `Task`.

## ਹਰ ਬੇਨਤੀ ਦੇ ਹੈਂਡਲਰ ਤੋਂ ਬਾਹਰ ਸਥਿਤੀ ਸੰਭਾਲੋ

rmcp-v3.0.0 ਰਿਲੀਜ਼ ਨੋਟਸ ਕਹਿੰਦੇ ਹਨ: "RMCP ਹਰ
ਬੇਨਤੀ ਲਈ ਨਵਾਂ ਹੈਂਡਲਰ ਬਣਾਉਂਦਾ ਹੈ, ਇਸ ਲਈ ਲਗਾਤਾਰ ਰਹਿਣ ਵਾਲੀ ਸਥਿਤੀ ਹੈਂਡਲਰ ਤੋਂ ਬਾਹਰ ਰੱਖਣੀ ਲਾਜ਼ਮੀ ਹੈ।"
`StreamableHttpServerConfig` ਦਸਤਾਵੇਜ਼ ਅੱਗੇ ਦੱਸਦੇ ਹਨ ਕਿ 2026-07-28 ਦੀਆਂ ਬੇਨਤੀਆਂ "ਹਮੇਸ਼ਾ
ਸਟੇਟਲੈੱਸ ਢੰਗ ਨਾਲ ਸੰਭਾਲੀਆਂ ਜਾਂਦੀਆਂ ਹਨ", ਪੁਰਾਣੀ ਸੈਸ਼ਨ ਸੈਟਿੰਗ ਜੋ ਵੀ ਹੋਵੇ
(`transport/streamable_http_server/tower.rs`ਲਾਈਨਾਂ 227–230).

ਪਾਠ 17 ਦਾ ਸਰਵਰ ਆਪਣੀਆਂ ਟੋਕਰੀਆਂ ਇੱਕ `Store` (ਵਿੱਚ ਰੱਖਦਾ ਹੈ
`Arc<Mutex<HashMap>>`) ਅਤੇ ਸਰਵਿਸ ਫੈਕਟਰੀ ਵਿੱਚ ਹਰ ਹੈਂਡਲਰ ਨੂੰ ਉਸ ਦੀ ਕਾਪੀ ਦਿੰਦਾ ਹੈ
(`replica_app` ਵਿੱਚ
[`src/lib.rs`](../../../../../03-GettingStarted/17-stateless-core/solution/rust/src/lib.rs)):

```rust
let service = StreamableHttpService::new(
    move || Ok(BasketServer::new(store.clone(), replica)),
    LocalSessionManager::default().into(),
    config,
);
```

ਹਰ ਹੈਂਡਲ ਉਸ ਨੂੰ ਬਣਾਉਣ ਵਾਲੇ ਕਾਲਰ ਨਾਲ ਜੁੜਿਆ ਹੁੰਦਾ ਹੈ, ਇਸ ਲਈ ਇੱਕ ਕਲਾਇੰਟ ਜੋ ਵੱਖ-ਵੱਖ ਰੈਪਲਿਕਾਵਾਂ ਵਿਚਕਾਰ ਜਾਂਦਾ ਹੈ, ਆਪਣੀ ਟੋਕਰੀ ਰੱਖਦਾ ਹੈ ਅਤੇ ਹੋਰ ਕਾਲਰ ਇਸ ਦੀ ਵਰਤੋਂ ਨਹੀਂ ਕਰ ਸਕਦੇ।
ਹੋਰ ਕਾਲਰ ਇਸ ਦੀ ਵਰਤੋਂ ਨਹੀਂ ਕਰ ਸਕਦੇ।

## ਟੀਅਰ ਅਤੇ ਐਕਸਟੈਂਸ਼ਨ

Rust ਨੂੰ [SDK ਸੂਚੀ](https://modelcontextprotocol.io/docs/sdk).
ਵਿੱਚ ਟੀਅਰ 1 ਦਰਜਾ ਮਿਲਿਆ ਹੈ। [SDK ਟੀਅਰ ਪੰਨਾ](https://modelcontextprotocol.io/community/sdk-tiers)
ਕਹਿੰਦਾ ਹੈ ਕਿ ਟੀਅਰ 1 SDK "ਹਰ ਗੈਰ-ਪ੍ਰਯੋਗਾਤਮਕ ਵਿਸ਼ੇਸ਼ਤਾ ਲਾਗੂ ਕਰਦੇ ਹਨ" ਅਤੇ
"ਪ੍ਰੋਟੋਕੋਲ ਐਕਸਟੈਂਸ਼ਨ (ਜਿਵੇਂ Tasks ਅਤੇ MCP Apps,) ਕਿਸੇ ਵੀ
ਟੀਅਰ ਲਈ ਲਾਜ਼ਮੀ ਨਹੀਂ ਹਨ"। rmcp 3.12.1 ਵਿੱਚ `io.modelcontextprotocol/tasks`
ਐਕਸਟੈਂਸ਼ਨ ਦੀਆਂ ਕਿਸਮਾਂ ਹਨ, ਪਰ ਇਹ ਪਾਠ ਉਹਨਾਂ ਦੀ ਜਾਂਚ ਨਹੀਂ ਕਰਦਾ। ਇਸ ਕਾਰਡ ਦੇ ਆਧਾਰ 'ਤੇ Rust ਐਕਸਟੈਂਸ਼ਨ
ਸਮਰਥਨ ਦਾ ਦਾਅਵਾ ਨਾ ਕਰੋ।

## ਪੁਰਾਣੇ ਪੀਅਰ ਵਾਲਾ ਅਭਿਆਸ ਚਲਾਓ

ਪਾਠ ਦਾ [Rust ਪੁਰਾਣੇ-ਪੀਅਰ ਵਾਲਾ ਅਭਿਆਸ](../solution/rust/README.md) ਚਲਾਉਂਦਾ ਹੈ
ਪੁਰਾਣੇ-ਪੀਅਰ ਅਤੇ/ਆਧੁਨਿਕ-ਪੀਅਰ ਟੈਸਟਾਂ ਨੂੰ ਫ੍ਰੀਜ਼ ਕੀਤੇ Python ਪੀਅਰਾਂ ਦੇ ਖ਼ਿਲਾਫ਼।
`03-GettingStarted\20-migrate-legacy-peer\solution\rust`ਤੋਂ, ਚਲਾਓ
`cargo test --locked` ਅਤੇ ਚਾਰ ਬਾਈਨਰੀਆਂ ਵਿੱਚ 13 ਟੈਸਟ ਪਾਸ ਹੋਣ ਦੀ ਉਮੀਦ ਕਰੋ।

ਟੈਸਟ ਮਾਪੀ ਗਈ ਚੋਣ ਸਾਰਣੀ ਦੀ ਪੁਸ਼ਟੀ ਕਰਦੇ ਹਨ ਅਤੇ ਇਹ ਵੀ ਦਿਖਾਉਂਦੇ ਹਨ:

- **`Discover`** ਸਿਰਫ਼
  `server/discover`ਭੇਜਣ ਤੋਂ ਬਾਅਦ ਪੁਰਾਣੇ ਪੀਅਰ ਦੀ ਗਲਤੀ ਵਾਪਸ ਕਰਦਾ ਹੈ, ਇਸ ਲਈ ਇਹ ਕਦੇ ਵੀ ਚੁੱਪਚਾਪ ਡਾਊਨਗ੍ਰੇਡ ਨਹੀਂ ਕਰਦਾ।
- **`Auto`** ਭੇਜਦਾ ਹੈ `initialize` ਅਤੇ 2025-11-25 ਨੂੰ ਇਸ ਲਈ ਚੁਣਦਾ ਹੈ `-32601`,
  `-32602`, `-32000`, ਇੱਕ ਖਾਲੀ HTTP 400, ਅਤੇ 10 ਸਕਿੰਟਾਂ ਦੀ ਚੁੱਪ। ਇਹ ਇਹ ਵੀ
  ਵਾਪਸ ਆਉਂਦਾ ਹੈ `-32010` ਪ੍ਰੋਬ ਤੋਂ। ਇੱਕ ਸਖ਼ਤ ਆਧੁਨਿਕ ਪੀਅਰ ਦੇ ਮੁਕਾਬਲੇ, ਇਹ
  ਖ਼ਤਮ ਹੁੰਦਾ ਹੈ `LegacyFallbackFailed` ਦੋਵੇਂ ਗਲਤੀਆਂ ਨਾਲ।
- ਦੇ ਬਾਅਦ `Auto` ਵਾਪਸ ਆਉਂਦਾ ਹੈ, `initialize` ਦਾ ਕੋਈ ਟਾਈਮਆਉਟ ਨਹੀਂ ਹੈ, ਇਸ ਲਈ ਸ਼ੁਰੂਆਤ ਨੂੰ ਇਸ ਵਿੱਚ ਲਪੇਟੋ
  `tokio::time::timeout` ਦੋਵਾਂ ਮੋਡਾਂ ਵਿੱਚ।
- rmcp ਜਾਂਚ ਨਹੀਂ ਕਰਦਾ `structuredContent` ਦੇ ਖ਼ਿਲਾਫ਼ `outputSchema` ਕਲਾਇੰਟ 'ਤੇ
  ਇਸ ਲਈ ਅਭਿਆਸ ਦੀ `try_tool` ਜਾਂਚ ਕਰਦਾ ਹੈ।

## ਸਮਾਨਤਾ ਜਾਂਚ ਚਲਾਓ

Rust 1.100.1 ਅਤੇ Python 3.13.17 ਵਰਤੋ, ਨਾਲ `mcp==2.3.0`। ਤੋਂ
`03-GettingStarted\17-stateless-core\solution\rust`:

```powershell
cargo build --locked
cargo test --locked
python -W error ..\..\test_protocol.py -- target\debug\server
python -W error ..\..\test_transcript.py -- target\debug\server
```

ਉਮੀਦ ਕਰੋ:

- **Cargo:** `4 passed` (ਯੂਨਿਟ ਟੈਸਟ) ਅਤੇ `2 passed` (`tests/wire.rs`).
- **ਪ੍ਰੋਟੋਕੋਲ ਟੈਸਟ:** `Ran 5 tests` ਅਤੇ `OK`.
- **ਟ੍ਰਾਂਸਕ੍ਰਿਪਟ ਟੈਸਟ:** `Ran 1 test` ਅਤੇ `OK`। ਇਹ ਟੈਸਟ ਸਾਰੇ ਨੌਂ ਕਦਮ ਦੁਹਰਾਉਂਦਾ ਹੈ
  ਸਾਂਝੇ ਵਾਇਰ ਟ੍ਰਾਂਸਕ੍ਰਿਪਟ ਦੇ।

ਚੋਣ ਸਾਰਣੀ ਦੀ ਇੱਕ ਕਤਾਰ ਨੂੰ ਦੁਹਰਾਉਣ ਲਈ, ਚਲਾਓ `lifecycle` ਉਦਾਹਰਨ ਨੂੰ ਇੱਕ
ਮੋਡ (`initialize`, `discover`, `auto`, ਜਾਂ `auto-pinned`) ਅਤੇ ਇੱਕ ਪੀਅਰ:

```powershell
cargo run --locked --quiet --example lifecycle -- auto `
  python ..\..\..\20-migrate-legacy-peer\solution\python\legacy_peer.py `
  --discover-error invalid-params
```

ਉਮੀਦ ਕਰੋ `CONNECTED after 0.2s: protocol 2025-11-25; tools/list -> Ok(1)`। ਨਾਲ
`discover`, ਉਮੀਦ ਕਰੋ `ERROR after 0.1s: JSON-RPC error: -32602: Invalid request
parameters` ਅਤੇ ਐਗਜ਼ਿਟ ਕੋਡ 1। ਸਮਾਂ ਵੱਖਰਾ ਹੋ ਸਕਦਾ ਹੈ।

HTTP ਪੀਅਰ ਲਈ, ਸ਼ੁਰੂ ਕਰੋ `http_peer.py` ਇੱਕ ਟਰਮੀਨਲ ਵਿੱਚ। ਇਹ ਪ੍ਰਿੰਟ ਕਰਦਾ ਹੈ
`Serving http://127.0.0.1:<port>/mcp`। ਦੂਜੇ ਟਰਮੀਨਲ ਵਿੱਚ, ਉਹ URL ਦਿਓ:

```powershell
python ..\..\..\20-migrate-legacy-peer\solution\python\http_peer.py `
  --discover-status 400
```

```powershell
cargo run --locked --quiet --example lifecycle -- auto `
  http http://127.0.0.1:<port>/mcp
```

lesson 06 ਕਲਾਇੰਟ ਦਾ ਸਮੋਕ ਟੈਸਟ ਚਲਾਉਣ ਲਈ, ਇੱਥੋਂ
`03-GettingStarted\06-http-streaming\solution\rust\calculator-httpclient`:

```powershell
cargo test --locked
```

ਉਮੀਦ ਕਰੋ `1 passed` ਤੋਂ `tests/smoke.rs`.

ਇਹ ਜਾਂਚਾਂ ਖੋਜ, ਹਰ ਬੇਨਤੀ ਦੇ ਲਿਫ਼ਾਫ਼ੇ ਅਤੇ ਵਰਜਨ ਦੀਆਂ ਗਲਤੀਆਂ,
ਇੱਕ ਨਿਸ਼ਚਿਤ ਟੂਲ ਕ੍ਰਮ ਨਾਲ ਕੈਸ਼ ਸੰਕੇਤ, ਦੋ
ਰਿਪਲਿਕਾਵਾਂ ਵਿੱਚ ਕਾਲਰ ਨਾਲ ਬੱਝਿਆ ਹੈਂਡਲ, ਅਤੇ ਜੰਮੇ ਹੋਏ ਪੀਅਰਾਂ ਦੇ ਮੁਕਾਬਲੇ ਜੀਵਨਚੱਕਰ ਚੋਣ ਨੂੰ ਕਵਰ ਕਰਦੀਆਂ ਹਨ। ਇਹ ਕਵਰ ਨਹੀਂ ਕਰਦੀਆਂ
MRTR `input_required` ਰਾਊਂਡਾਂ, `subscriptions/listen`ਸਰੋਤਾਂ, ਜਾਂ ਕਿਸੇ ਵੀ
ਐਕਸਟੈਂਸ਼ਨ ਨੂੰ।

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ਅਸਵੀਕਾਰੋਪਣ**:
ਇਸ ਦਸਤਾਵੇਜ਼ ਦਾ ਅਨੁਵਾਦ ਏਆਈ ਅਨੁਵਾਦ ਸੇਵਾ [Co-op Translator](https://github.com/Azure/co-op-translator) ਦੀ ਵਰਤੋਂ ਕਰਕੇ ਕੀਤਾ ਗਿਆ ਹੈ। ਜਦੋਂ ਕਿ ਅਸੀਂ ਸਹੀਤਾਵਾਂ ਲਈ ਯਤਨਸ਼ੀਲ ਹਾਂ, ਕਿਰਪਾ ਕਰਕੇ ਧਿਆਨ ਰੱਖੋ ਕਿ ਸਵੈਚਾਲਿਤ ਅਨੁਵਾਦਾਂ ਵਿੱਚ ਗਲਤੀਆਂ ਜਾਂ ਅਸਮੱਤਿਆਵਾਂ ਹੋ ਸਕਦੀਆਂ ਹਨ। ਮੂਲ ਦਸਤਾਵੇਜ਼ ਆਪਣੀ ਮੂਲ ਭਾਸ਼ਾ ਵਿੱਚ ਅਧਿਕਾਰਕ ਸਰੋਤ ਮੰਨਿਆ ਜਾਣਾ ਚਾਹੀਦਾ ਹੈ। ਜਰੂਰੀ ਜਾਣਕਾਰੀ ਲਈ, ਪੇਸ਼ੇਵਰ ਮਨੁੱਖੀ ਅਨੁਵਾਦ ਦੀ ਸਿਫ਼ਾਰਸ਼ ਕੀਤੀ ਜਾਂਦੀ ਹੈ। ਅਸੀਂ ਇਸ ਅਨੁਵਾਦ ਦੇ ਉਪਯੋਗ ਤੋਂ ਪੈਦਾ ਹੋਣ ਵਾਲੀਆਂ ਕਿਸੇ ਵੀ ਗਲਤਫਹਿਮੀਆਂ ਜਾਂ ਗਲਤ ਵਿਆਖਿਆਵਾਂ ਲਈ ਜਵਾਬਦੇਹ ਨਹੀਂ ਹਾਂ।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->