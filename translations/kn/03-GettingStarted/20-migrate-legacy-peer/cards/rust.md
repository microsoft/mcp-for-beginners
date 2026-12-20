# Rust ವಲಸೆ ಮಾರ್ಗದರ್ಶಿ

> ಈ ಪಾಠವು ಗುರಿಯಾಗಿರಿಸುವುದು [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

2025-11-25 ಪರಿಷ್ಕರಣೆಯಿಂದ Rust MCP ಪೀರ್ ಅನ್ನು ಸ್ಥಳಾಂತರಿಸಲು ಈ ಮಾರ್ಗದರ್ಶಿಯನ್ನು ಬಳಸಿ
ಅಧಿಕೃತ SDK ಬಳಸಿ 2026-07-28ಕ್ಕೆ, `rmcp` 3.12.1. ಇದು ಕ್ಲೈಂಟ್ ಹೇಗೆ
ಪರಿಷ್ಕರಣೆಯನ್ನು ಆಯ್ಕೆಮಾಡುತ್ತದೆ, MRTR-aware ಪ್ರತಿಕ್ರಿಯೆ ಪ್ರಕಾರಗಳು ಯಾವುವು ಮತ್ತು ಸರ್ವರ್ ಸ್ಥಿತಿ
ಎಲ್ಲಿರುತ್ತದೆ ಎಂಬುದನ್ನು ಒಳಗೊಂಡಿದೆ. ಇದರಲ್ಲಿ ವಿಸ್ತರಣೆಯ ಅಭ್ಯಾಸಗಳಿಲ್ಲ.

ಮೂಲ ಲಿಂಕ್‌ಗಳು ಸೂಚಿಸುವುದು
[`rmcp-v3.12.1` ಟ್ಯಾಗ್](https://github.com/modelcontextprotocol/rust-sdk/tree/rmcp-v3.12.1/crates/rmcp/src).
ಇಲ್ಲಿಗೆ ಸಂಬಂಧಿಸಿದ ಮಾರ್ಗಗಳು `crates/rmcp/src`.

## ಪ್ರವೇಶ ಬಿಂದುವನ್ನು ಆರಿಸಿ

- **ಕ್ಲೈಂಟ್.** `ServiceExt::serve` ಇನ್ನೂ ಹಳೆಯ `initialize`
  ಹ್ಯಾಂಡ್‌ಶೇಕ್‌ನ್ನೇ (`service/client.rs`, ಸಾಲು 746). 2026-07-28 ಜೊತೆ ಸಂವಹನ ನಡೆಸಲು, ಕರೆಮಾಡಿ
  `ClientServiceExt::serve_with_lifecycle` (ಸಾಲು 768) ಜೊತೆಗೆ
  `ClientLifecycleMode` (ಸಾಲುಗಳು 749–762).
  [rmcp-v3.0.0 ಬಿಡುಗಡೆ ಟಿಪ್ಪಣಿಗಳು](https://github.com/modelcontextprotocol/rust-sdk/releases/tag/rmcp-v3.0.0)
  ಕ್ಲೈಂಟ್‌ಗಳು ಈ ಜೀವನಚಕ್ರಕ್ಕೆ ಆಯ್ಕೆಯಾಗಿ ಸೇರುತ್ತವೆ ಎಂದು ಹೇಳುತ್ತವೆ `serve_with_lifecycle` ಮತ್ತು
  `ClientLifecycleMode::Discover` ಅಥವಾ `Auto`".
- **ಸರ್ವರ್.** ನೀವು ಬೆಂಬಲಿಸುವ ಆವೃತ್ತಿಗಳನ್ನು ಇಲ್ಲಿಂದ ಹಿಂತಿರುಗಿಸಿ
  `ServerHandler::supported_protocol_versions`ಪಟ್ಟಿಯಲ್ಲಿ ಯಾವುದೇ ಆವೃತ್ತಿಯೂ ಇಲ್ಲದಿದ್ದರೆ
  ಹ್ಯಾಂಡ್‌ಶೇಕ್‌ನೊಂದಿಗೆ, rmcp ತಿರಸ್ಕರಿಸುತ್ತದೆ `initialize` ಜೊತೆಗೆ `-32022`
  (`service/server.rs`, `negotiate_protocol_version`, ಸಾಲುಗಳು 478–505). ಮೂಲಕ
  HTTP, ಬಳಸಿ `StreamableHttpServerConfig::with_legacy_session_mode(false)`
  (ಇದರಿಂದ ಮರುಹೆಸರಿಸಲಾಗಿದೆ `with_stateful_mode` ಇನ್
  [#999](https://github.com/modelcontextprotocol/rust-sdk/pull/999)).

## Discover ಮತ್ತು Auto ಹೇಗೆ ಪರಿಷ್ಕರಣೆಯನ್ನು ಆಯ್ಕೆಮಾಡುತ್ತವೆ

ಎರಡೂ ವಿಧಾನಗಳು ಮೊದಲು ಕಳುಹಿಸುತ್ತವೆ `server/discover` ಮೂಲಕ `discover_startup`
(`service/client.rs`, ಸಾಲುಗಳು 1070–1190):

- ವಿನಂತಿಯ `_meta` ಯಲ್ಲಿನ ಪ್ರತಿಯೊಂದು ನಮೂದಿಗೆ ಹೆಸರಿಡುತ್ತದೆ `preferred_versions` ಪ್ರತಿಯೊಂದಾಗಿ.
  ನಲ್ಲಿರುವ ಆವೃತ್ತಿಯನ್ನು `ClientConfig::with_protocol_version` ಇಲ್ಲಿ ಬಳಸುವುದಿಲ್ಲ.
- ನಲ್ಲಿ `DiscoverResult`, rmcp ಸರ್ವರ್ ಪಟ್ಟಿ ಮಾಡಿರುವ ಮೊದಲ ಆದ್ಯತೆಯ ಆವೃತ್ತಿಯನ್ನು ಆಯ್ಕೆಮಾಡುತ್ತದೆ
  ಸರ್ವರ್ (`select_protocol_version`, ಸಾಲು 326). ಯಾವುದೂ ಹೊಂದಿಕೆಯಾಗದಿದ್ದರೆ, ಅದು
  ಹಿಂತಿರುಗಿಸುತ್ತದೆ `NoCompatibleProtocolVersion` (ಸಾಲು 1126). ಖಾಲಿ
  `preferred_versions` ಹಿಂತಿರುಗಿಸುತ್ತದೆ `NoPreferredProtocolVersion` (ಸಾಲು 1083).
- ನಲ್ಲಿ `-32022`, rmcp ದೋಷದ
  `data.supported` ಪಟ್ಟಿಯಲ್ಲಿರುವ ಮುಂದಿನ ಆದ್ಯತೆಯ ಆವೃತ್ತಿಯೊಂದಿಗೆ ಮರುಪ್ರಯತ್ನಿಸುತ್ತದೆ, ಇಲ್ಲವೇ ಹಿಂತಿರುಗಿಸುತ್ತದೆ `NoCompatibleProtocolVersion`
  (ಸಾಲು 1169).
- ಯಶಸ್ವಿಯಾದರೂ ಅದು `DiscoverResult`ಅಲ್ಲದಿದ್ದರೆ, ಉದಾಹರಣೆಗೆ `{}`, ಹಿಂತಿರುಗಿಸುತ್ತದೆ
  `ExpectedInitResult` (ಸಾಲು 1143). ಎರಡೂ ವಿಧಾನಗಳು ಹಳೆಯ ಆವೃತ್ತಿಗೆ ಹಿಂತಿರುಗುವುದಿಲ್ಲ.
- ಬೇರೆ ಯಾವುದೇ ಸಂಬಂಧಿತ JSON-RPC ದೋಷವು ಪೀರ್ ಹಳೆಯ ಆವೃತ್ತಿಯದ್ದೆಂದು ಸೂಚಿಸುತ್ತದೆ (ಸಾಲು 1187),
  ಹೊರತುಪಡಿಸಿ `-32021` ಮತ್ತು `-32020`, ಇವು ಆಧುನಿಕ ನಿರಾಕರಣೆಗಳು
  (`is_modern_rejection_code`, ಸಾಲು 973). ಸಾರಿಗೆ ದೋಷಗಳನ್ನು ಹಿಂತಿರುಗಿಸಲಾಗುತ್ತದೆ; ಅವುಗಳನ್ನು
  ಹಳೆಯ ಆವೃತ್ತಿಯೆಂದು ಪರಿಗಣಿಸುವುದಿಲ್ಲ.
- Streamable HTTP ಮೂಲಕ, 4xx ಪ್ರತಿಕ್ರಿಯೆಯು `server/discover` ಸಂಬಂಧಿತ
  JSON-RPC ದೋಷವಾಗುತ್ತದೆ. rmcp ಸರ್ವರ್‌ನ ಸ್ವಂತ ದೋಷವನ್ನು ಉಳಿಸಿಕೊಳ್ಳುತ್ತದೆ, ಇಲ್ಲವೇ ಖಾಲಿ ಅಥವಾ ಸರಳ ಪಠ್ಯದ ಪ್ರತಿಕ್ರಿಯೆಗಾಗಿ `-32600`
  ಸೃಷ್ಟಿಸುತ್ತದೆ. 401 ಮತ್ತು 403 ಸಾರಿಗೆ ದೋಷಗಳಾಗಿಯೇ ಉಳಿಯುತ್ತವೆ
  (`transport/streamable_http_client.rs`, `legacy_discover_response`,
  ಸಾಲುಗಳು 412–454).

ಮುಂದೆ ಏನಾಗುತ್ತದೆ ಎಂಬುದರಲ್ಲಷ್ಟೇ ವಿಧಾನಗಳು ಭಿನ್ನವಾಗಿವೆ (`service/client.rs`,
ಸಾಲುಗಳು 886–964):

- **`Initialize`** ಎಂದಿಗೂ ಕಳುಹಿಸುವುದಿಲ್ಲ `server/discover`. ಇದು `initialize`
  ಹ್ಯಾಂಡ್‌ಶೇಕ್ ಅನ್ನು `ClientConfig` ಆವೃತ್ತಿಯೊಂದಿಗೆ ನಡೆಸುತ್ತದೆ.
- **`Discover { preferred_versions }`** ಹಳೆಯ ಪೀರ್‌ನ ದೋಷವನ್ನು ಹಿಂತಿರುಗಿಸುತ್ತದೆ:
  "Discover ವಿಧಾನವು ಹಳೆಯ ಆವೃತ್ತಿಗೆ ಹಿಂತಿರುಗುವುದಿಲ್ಲ" (ಸಾಲು 902). ಇದರಲ್ಲಿ ಅಂತರ್ನಿರ್ಮಿತ ಸಮಯ ಮಿತಿ ಇಲ್ಲ,
  ಆದ್ದರಿಂದ ಮೌನವಾಗಿರುವ ಪೀರ್‌ನಿಂದ ಪ್ರತಿಕ್ರಿಯೆಗಾಗಿ ಕಾಯುತ್ತಲೇ ಇರುತ್ತದೆ.
- **`Auto { preferred_versions, legacy_version }`** ನಡೆಸುತ್ತದೆ `initialize` ಹಳೆಯ
  ಪ್ರತಿಕ್ರಿಯೆಯ ನಂತರ. ಅದು ವಿಫಲವಾದರೆ, ಹಿಂತಿರುಗಿಸುತ್ತದೆ `LegacyFallbackFailed` ಎರಡೂ
  ದೋಷಗಳೊಂದಿಗೆ (ಸಾಲುಗಳು 924–937). ಪೀರ್ ಪ್ರತಿಕ್ರಿಯಿಸದಿದ್ದರೆ ಸಹ ಹಳೆಯ ಆವೃತ್ತಿಗೆ ಹಿಂತಿರುಗುತ್ತದೆ
  10 ಸೆಕೆಂಡುಗಳ (`DEFAULT_AUTO_DISCOVER_TIMEOUT`, ಸಾಲು 764), ನಂತರ
  ತಡವಾಗಿ ಬಂದ Discover ಪ್ರತಿಕ್ರಿಯೆಯನ್ನು (ನಿರ್ಲಕ್ಷಿಸುತ್ತದೆ)ಸಾಲುಗಳು 939–951 `initialize` . ಹಳೆಯ ಆವೃತ್ತಿಗೆ ಹಿಂತಿರುಗುವಾಗ
  `legacy_version` ಬಳಸುತ್ತದೆ `Some`ಅದು ಇದ್ದರೆ `ClientConfig` ಆವೃತ್ತಿಯನ್ನು
  (ಸಾಲುಗಳು 926–928 ಮತ್ತು 941–943).

ಡೀಫಾಲ್ಟ್ `ClientConfig` ಆವೃತ್ತಿ `ProtocolVersion::LATEST`ಆಗಿರುತ್ತದೆ
2026-07-28 (`model.rs`, ಸಾಲುಗಳು 156–159 ಮತ್ತು 176). ಆ ಪರಿಷ್ಕರಣೆಯಲ್ಲಿ
ಹ್ಯಾಂಡ್‌ಶೇಕ್ ಇಲ್ಲ, ಆದ್ದರಿಂದ ಆವೃತ್ತಿ ನಿಗದಿಪಡಿಸದ `Auto` ಹಳೆಯ ಆವೃತ್ತಿಗೆ ಹಿಂತಿರುಗುವಿಕೆಯು ಕಳುಹಿಸುತ್ತದೆ `initialize` ಜೊತೆಗೆ
`"protocolVersion": "2026-07-28"`ಇದನ್ನು ನಿಗದಿಪಡಿಸಿ
`legacy_version: Some(ProtocolVersion::LATEST_WITH_INITIALIZE)` (2025-11-25,
`model.rs`, ಸಾಲು 201). 10 ಸೆಕೆಂಡುಗಳ ಸಮಯ ಮಿತಿಯನ್ನು ಇದರಿಂದ ಸಂರಚಿಸಲಾಗುವುದಿಲ್ಲ
`serve_with_lifecycle` (ಸಾಲು 862).

### ಆಯ್ಕೆಯ ಅಳತೆಗಳು

ಪಾಠದಲ್ಲಿ ಸ್ಥಿರಗೊಳಿಸಿದ ಪೀರ್‌ಗಳ ವಿರುದ್ಧ ನಾವು ಪ್ರತಿಯೊಂದು ವಿಧಾನವನ್ನೂ ನಡೆಸಿದೆವು; ಇದರೊಂದಿಗೆ `lifecycle`
ಉದಾಹರಣೆಯನ್ನು ಬಳಸಿ
[Rust ಸ್ಥಿತಿರಹಿತ ಕೋರ್ ಪರಿಹಾರ](../../17-stateless-core/solution/rust/README.md).
ಮೊದಲ ಐದು ಸಾಲುಗಳು ಬಳಸುವುದು `legacy_peer.py --discover-error <reply>`. HTTP
ಸಾಲುಗಳು ಬಳಸುವುದು `http_peer.py --discover-status <status>`. ದಿನಾಂಕವು ಆ ಪರಿಷ್ಕರಣೆಯಾಗಿದೆ, ಅದನ್ನು
ವರದಿ ಮಾಡಿದೆ `peer_info().protocol_version` ; ಬೇರೆ ಯಾವುದಾದರೂ ಆರಂಭಿಕ
ದೋಷವಾಗಿದೆ. `Auto` ನಿಗದಿಪಡಿಸಿದ ಆವೃತ್ತಿಯಿದ್ದರೂ ಇಲ್ಲದಿದ್ದರೂ ಒಂದೇ ಫಲಿತಾಂಶ ನೀಡಿತು
`legacy_version`.

| ಪೀರ್‌ನ ಪ್ರತಿಕ್ರಿಯೆ | `Initialize` | `Discover` | `Auto` |
| --- | --- | --- | --- |
| `method-not-found` | 2025-11-25 | `-32601` | 2025-11-25 |
| `invalid-params` | 2025-11-25 | `-32602` | 2025-11-25 |
| `implementation-defined` | 2025-11-25 | `-32000` | 2025-11-25 |
| `empty-result` | 2025-11-25 | `ExpectedInitResult` | `ExpectedInitResult` |
| `silent` | 2025-11-25 | 20 ಸೆಕೆಂಡುಗಳ ನಂತರವೂ ಫಲಿತಾಂಶವಿಲ್ಲ | 10 ಸೆಕೆಂಡುಗಳ ನಂತರ 2025-11-25 |
| HTTP 400, ಖಾಲಿ ಪ್ರತಿಕ್ರಿಯೆ | 2025-11-25 | `-32600` | 2025-11-25 |
| HTTP 401 | 2025-11-25 | `AuthRequired` | `AuthRequired` |
| HTTP 403 | 2025-11-25 | `InsufficientScope` | `InsufficientScope` |
| `modern_peer.py` | 2025-11-25 | 2026-07-28 | 2026-07-28 |
| Rust 17 ಸರ್ವರ್ | `-32022` | 2026-07-28 | 2026-07-28 |

ನಿಗದಿಪಡಿಸುವುದರಿಂದ ವೈರ್‌ನಲ್ಲಷ್ಟೇ ವ್ಯತ್ಯಾಸವಾಗುತ್ತದೆ; ಈ ಕೋಷ್ಟಕದಲ್ಲಿ ಅಲ್ಲ. ಹಳೆಯ ಆವೃತ್ತಿಗೆ ಹಿಂತಿರುಗುವಾಗ, ನಿಗದಿಪಡಿಸದಿದ್ದರೆ `Auto`
ಕಳುಹಿಸುತ್ತದೆ `initialize` ಜೊತೆಗೆ `"protocolVersion": "2026-07-28"`, ಮತ್ತು ನಿಗದಿಪಡಿಸಿದರೆ `Auto`
2025-11-25 ಅನ್ನು ಕಳುಹಿಸುತ್ತದೆ.

ನಿಮ್ಮ ಕ್ಲೈಂಟ್‌ಗೆ ಇದರ ಅರ್ಥ:

- `Auto` ಹಳೆಯ ಆವೃತ್ತಿಗೆ ಹೋಲುವ ಯಾವುದೇ ದೋಷ ಬಂದಾಗ ಆವೃತ್ತಿಯನ್ನು ಇಳಿಸುತ್ತದೆ; ಇದರಲ್ಲಿ `-32602` ಮತ್ತು
  `-32000`ಹಾಗೂ ನಿಧಾನ ಪ್ರತಿಕ್ರಿಯೆಯ ಪೀರ್ ಕೂಡ ಸೇರಿವೆ. ಆರಂಭದ ನಂತರ, ಪರಿಶೀಲಿಸಿ
  `peer_info().protocol_version` ಮತ್ತು ಆವೃತ್ತಿ ಇಳಿಕೆಯನ್ನು ದಾಖಲಿಸಿ ಅಥವಾ ನಿರಾಕರಿಸಿ.
- `Auto` HTTP 401 ಅಥವಾ 403 ಬಂದಾಗ ಆವೃತ್ತಿಯನ್ನು ಇಳಿಸುವುದಿಲ್ಲ; ಆದ್ದರಿಂದ ದೃಢೀಕರಣದ ಮುಂಭಾಗದ ವ್ಯವಸ್ಥೆಯು ಅದನ್ನು ಒತ್ತಾಯಿಸಿ
  ಹಳೆಯ ಹ್ಯಾಂಡ್‌ಶೇಕ್‌ಗೆ ಕಳುಹಿಸಲಾಗುವುದಿಲ್ಲ.
- `Discover` ಎಂದಿಗೂ ಆವೃತ್ತಿಯನ್ನು ಇಳಿಸುವುದಿಲ್ಲ, ಆದರೆ ಮೌನವಾಗಿರುವ ಪೀರ್‌ಗೆ ಸಮಯ ಮಿತಿಯೂ ವಿಧಿಸುವುದಿಲ್ಲ.
  ಇದನ್ನು ಸುತ್ತುವರಿಯಿರಿ `serve_with_lifecycle` ಇನ್ `tokio::time::timeout`.
- ಒಂದು `Initialize` ಕ್ಲೈಂಟ್‌ಗೆ 2026-07-28 ಮಾತ್ರ ಬೆಂಬಲಿಸುವ ಸರ್ವರ್ ಅನ್ನು ತಲುಪಲಾಗುವುದಿಲ್ಲ.

## ಈಗಿರುವ Rust HTTP ಕ್ಲೈಂಟ್ Discover ಅನ್ನು ಬಳಸುತ್ತದೆ

[`calculator-httpclient`](../../../../../03-GettingStarted/06-http-streaming/solution/rust/calculator-httpclient/src/main.rs)
ಪಾಠ 06 ರಲ್ಲಿನ ಕರೆ `serve_with_lifecycle` ಜೊತೆಗೆ
`ClientLifecycleMode::Discover { preferred_versions: vec![V_2026_07_28] }`
ಇದನ್ನು ಬಳಸುತ್ತದೆ `StreamableHttpClientTransport` (ಸಾಲುಗಳು 20–27). ಇದು ಆಯ್ಕೆಮಾಡಿದ
ಪರಿಷ್ಕರಣೆಯನ್ನು `peer_info()` (ಸಾಲುಗಳು 32 ಮತ್ತು 40ರಿಂದ)ಮುದ್ರಿಸುತ್ತದೆ.
`with_protocol_version(V_2026_07_28)` ಕರೆ (ಸಾಲುಗಳು 14–18) ಇದರ ಮೇಲೆ ಪರಿಣಾಮ ಬೀರುವುದಿಲ್ಲ
Discover ಆಯ್ಕೆ.

ಇದರಲ್ಲಿ ಹಳೆಯ ಆವೃತ್ತಿಗೆ ಹಿಂತಿರುಗುವಿಕೆ ಇಲ್ಲದ ಕಾರಣ, ಪ್ರತಿಯೊಂದು ಹಳೆಯ ಪೀರ್‌ನ ವಿರುದ್ಧವೂ ಇದು ವಿಫಲವಾಗುತ್ತದೆ. ವಿರುದ್ಧವಾಗಿ
`http_peer.py`, ಇದು ನಿರ್ಗಮಿಸುತ್ತದೆ; `-32600` ಖಾಲಿ 400 ಗಾಗಿ `AuthRequired` ,
401 ಗಾಗಿ, ಮತ್ತು `InsufficientScope` 403 ಗಾಗಿ. ಇದರ ಸ್ಮೋಕ್ ಪರೀಕ್ಷೆಯು
ವಿನಂತಿಗಳು `server/discover`, `tools/list`ಎಂದು ಪರಿಶೀಲಿಸುತ್ತದೆ; ನಂತರ `tools/call`, ಜೊತೆಗೆ
`Mcp-Method`, `Mcp-Protocol-Version: 2026-07-28`, ಪ್ರತಿ ವಿನಂತಿಗೆ `_meta`, ಮತ್ತು ಯಾವುದೇ
`Mcp-Session-Id`.

## MRTR-aware ಪ್ರತಿಕ್ರಿಯೆ ಪ್ರಕಾರಗಳು

- **ಸರ್ವರ್.** `ServerHandler::call_tool` ಹಿಂತಿರುಗಿಸುತ್ತದೆ `CallToolResponse`, ಅಲ್ಲ
  `CallToolResult` (`handler/server.rs`, ಸಾಲು 639). `get_prompt` ಮತ್ತು
  `read_resource` ಹಿಂತಿರುಗಿಸುತ್ತವೆ `GetPromptResponse` ಮತ್ತು `ReadResourceResponse`
  (ಸಾಲುಗಳು 511 ಮತ್ತು 553). `CallToolResponse` ಆಗಿದೆ `Complete`, `InputRequired`, ಅಥವಾ
  `Task` (`model/mrtr.rs`, ಸಾಲುಗಳು 105–113), ಮತ್ತು `CallToolResult` ಇದನ್ನು ಪರಿವರ್ತಿಸುತ್ತದೆ
  `.into()` (ಸಾಲು 115). rmcp ಇದನ್ನು ಕಳುಹಿಸುತ್ತದೆ `input_required` 2026-07-28 ಪೀರ್‌ಗಳಿಗೆ ಮಾತ್ರ
  (`handler/server.rs`, ಸಾಲುಗಳು 86–113).
- **ಕ್ಲೈಂಟ್.** `RunningService::call_tool` ಪ್ರತಿಕ್ರಿಯಿಸುತ್ತದೆ `input_required` ಸುತ್ತುಗಳಿಗೆ
  ನಿಮ್ಮ `ClientHandler`ವರೆಗೆ, ಗರಿಷ್ಠ `DEFAULT_MRTR_MAX_ROUNDS` (10), ಮತ್ತು
  ಅಂತಿಮವನ್ನು ಹಿಂತಿರುಗಿಸುತ್ತದೆ `CallToolResult` (`service/client.rs`, ಸಾಲು 2417;
  `model/mrtr.rs`, ಸಾಲು 53). `Peer::call_tool` ಒಂದು ಸುತ್ತನ್ನು ಕಳುಹಿಸುತ್ತದೆ ಮತ್ತು
  MRTR ಅಥವಾ ಕಾರ್ಯದ ಪ್ರತಿಕ್ರಿಯೆಯನ್ನು ಅನಿರೀಕ್ಷಿತವೆಂದು ಪರಿಗಣಿಸುತ್ತದೆ (ಸಾಲು 1832). ಕಚ್ಚಾ ಪ್ರತಿಕ್ರಿಯೆಯನ್ನು ಪರಿಶೀಲಿಸಲು, ಬಳಸಿ
  `call_tool_once` (ಸಾಲು 1583).

ಪಾಠ 17 ರ ಸರ್ವರ್ ಹಿಂತಿರುಗಿಸುವುದು `Complete` ಫಲಿತಾಂಶಗಳನ್ನು ಮಾತ್ರ. ಇದು
`InputRequired` ಅಥವಾ ಅನ್ನು ಪರೀಕ್ಷಿಸುವುದಿಲ್ಲ `Task`.

## ಪ್ರತಿ ವಿನಂತಿಯ ಹ್ಯಾಂಡ್ಲರ್‌ನ ಹೊರಗೆ ಸ್ಥಿತಿಯನ್ನು ಇರಿಸಿ

rmcp-v3.0.0 ಬಿಡುಗಡೆ ಟಿಪ್ಪಣಿಗಳಲ್ಲಿ ಹೀಗೆ ಹೇಳಲಾಗಿದೆ: "RMCP ಪ್ರತಿ
ವಿನಂತಿಗೂ ಹೊಸ ಹ್ಯಾಂಡ್ಲರ್ ರಚಿಸುತ್ತದೆ; ಆದ್ದರಿಂದ ಶಾಶ್ವತ ಸ್ಥಿತಿಯನ್ನು ಹ್ಯಾಂಡ್ಲರ್‌ನ ಹೊರಗೆ ಇರಿಸಬೇಕು."
`StreamableHttpServerConfig` ದಾಖಲೆಗಳು ಇನ್ನೂ ಹೇಳುವಂತೆ, 2026-07-28ರ ವಿನಂತಿಗಳನ್ನು
ಹಳೆಯ ಸೆಷನ್ ಸೆಟ್ಟಿಂಗ್ ಏನೇ ಇದ್ದರೂ, ಸ್ಥಿತಿರಹಿತವಾಗಿಯೇ ನಿರ್ವಹಿಸಲಾಗುತ್ತದೆ"
(`transport/streamable_http_server/tower.rs`, ಸಾಲುಗಳು 227–230).

ಪಾಠ 17 ರ ಸರ್ವರ್ ತನ್ನ ಬುಟ್ಟಿಗಳನ್ನು ಇರಿಸುವುದು `Store` (ಒಂದು
`Arc<Mutex<HashMap>>`) ಮತ್ತು ಸೇವಾ ಫ್ಯಾಕ್ಟರಿಯಲ್ಲಿ ಅದನ್ನು ಪ್ರತಿ ಹ್ಯಾಂಡ್ಲರ್‌ಗೆ ನಕಲಿಸುತ್ತದೆ
(`replica_app` ನಲ್ಲಿ
[`src/lib.rs`](../../../../../03-GettingStarted/17-stateless-core/solution/rust/src/lib.rs)):

```rust
let service = StreamableHttpService::new(
    move || Ok(BasketServer::new(store.clone(), replica)),
    LocalSessionManager::default().into(),
    config,
);
```

ಪ್ರತಿಯೊಂದು ಹ್ಯಾಂಡಲ್ ಅನ್ನು ಅದನ್ನು ರಚಿಸಿದ ಕಾಲರ್‌ಗೆ ಬಂಧಿಸಲಾಗುತ್ತದೆ; ಆದ್ದರಿಂದ ಬೇರೆ ರೆಪ್ಲಿಕಾಗಳ ನಡುವೆ ಚಲಿಸುವ ಕ್ಲೈಂಟ್
ತನ್ನ ಬುಟ್ಟಿಯನ್ನು ಉಳಿಸಿಕೊಳ್ಳುತ್ತದೆ ಮತ್ತು ಇತರ ಕಾಲರ್‌ಗಳು ಅದನ್ನು ಬಳಸಲಾಗುವುದಿಲ್ಲ.

## ಶ್ರೇಣಿ ಮತ್ತು ವಿಸ್ತರಣೆಗಳು

Rust, ಇಲ್ಲಿನ [SDK ಪಟ್ಟಿಯಲ್ಲಿ Tier 1 ಆಗಿದೆ](https://modelcontextprotocol.io/docs/sdk).
ಈ [SDK ಶ್ರೇಣಿಗಳ ಪುಟವು](https://modelcontextprotocol.io/community/sdk-tiers)
Tier 1 SDKಗಳು "ಪ್ರಾಯೋಗಿಕವಲ್ಲದ ಪ್ರತಿಯೊಂದು ವೈಶಿಷ್ಟ್ಯವನ್ನೂ ಅಳವಡಿಸುತ್ತವೆ" ಮತ್ತು
"ಪ್ರೋಟೋಕಾಲ್ ವಿಸ್ತರಣೆಗಳು (ಉದಾಹರಣೆಗೆ Tasks ಮತ್ತು MCP Apps) ಯಾವುದೇ ಶ್ರೇಣಿಗೆ ಕಡ್ಡಾಯವಲ್ಲ" ಎಂದು ಹೇಳುತ್ತದೆ. rmcp 3.12.1 ನಲ್ಲಿ
ವಿಸ್ತರಣೆಗೆ ಪ್ರಕಾರಗಳಿವೆ, ಆದರೆ ಈ ಪಾಠ ಅವುಗಳನ್ನು ಪರೀಕ್ಷಿಸುವುದಿಲ್ಲ. ಈ ಮಾರ್ಗದರ್ಶಿಯ ಆಧಾರದಲ್ಲಿ Rust ವಿಸ್ತರಣೆಗಳ `io.modelcontextprotocol/tasks`
ಬೆಂಬಲವಿದೆ ಎಂದು ಹೇಳಬೇಡಿ.
ಈ ಮಾರ್ಗದರ್ಶಿಯಿಂದ.

## ಹಳೆಯ ಪೀರ್ ಅಭ್ಯಾಸವನ್ನು ನಡೆಸಿ

ಈ [Rust ಹಳೆಯ-ಪೀರ್ ಅಭ್ಯಾಸವು](../solution/rust/README.md) ಪಾಠದ
ಹಳೆಯ-ಪೀರ್ ಮತ್ತು ಆಧುನಿಕ-ಪೀರ್ ಪರೀಕ್ಷೆಗಳನ್ನು ಸ್ಥಿರಗೊಳಿಸಿದ Python ಪೀರ್‌ಗಳ ವಿರುದ್ಧ ನಡೆಸುತ್ತದೆ. ಇಲ್ಲಿಂದ/ಹಳೆಯ-ಪೀರ್ ಮತ್ತು ಆಧುನಿಕ-ಪೀರ್ ಪರೀಕ್ಷೆಗಳನ್ನು ಸ್ಥಿರಗೊಳಿಸಿದ Python ಪೀರ್‌ಗಳ ವಿರುದ್ಧ ನಡೆಸುತ್ತದೆ. ಇಲ್ಲಿಂದ
`03-GettingStarted\20-migrate-legacy-peer\solution\rust`ನಡೆಸಿ
`cargo test --locked` ಮತ್ತು ನಾಲ್ಕು ಬೈನರಿಗಳಲ್ಲಿ 13 ಪರೀಕ್ಷೆಗಳು ಉತ್ತೀರ್ಣವಾಗುತ್ತವೆ ಎಂದು ನಿರೀಕ್ಷಿಸಿ.

ಅಳತೆ ಮಾಡಿದ ಆಯ್ಕೆ ಕೋಷ್ಟಕವನ್ನು ಪರೀಕ್ಷೆಗಳು ದೃಢಪಡಿಸುತ್ತವೆ ಮತ್ತು ಇನ್ನೂ ಇವುಗಳನ್ನು ಸೇರಿಸುತ್ತವೆ:

- **`Discover`** ಒಮ್ಮೆ ಮಾತ್ರ ಕಳುಹಿಸಿದ ನಂತರ ಹಳೆಯ ಪೀರ್‌ನ ದೋಷವನ್ನು ಹಿಂತಿರುಗಿಸುತ್ತದೆ
  `server/discover`, ಆದ್ದರಿಂದ ಮೌನವಾಗಿ ಆವೃತ್ತಿಯನ್ನು ಎಂದಿಗೂ ಇಳಿಸುವುದಿಲ್ಲ.
- **`Auto`** ಕಳುಹಿಸುತ್ತದೆ `initialize` ಮತ್ತು 2025-11-25 ಅನ್ನು ಆಯ್ಕೆಮಾಡುತ್ತದೆ `-32601`,
  `-32602`, `-32000`, ಖಾಲಿ HTTP 400, ಮತ್ತು 10 ಸೆಕೆಂಡುಗಳ ಮೌನವನ್ನು ಉಂಟುಮಾಡುತ್ತದೆ. ಇದು ಕೂಡ
  ಇದನ್ನು fallback ಆಗಿ ಬಳಸುತ್ತದೆ `-32010` probe ನಿಂದ. ಕಟ್ಟುನಿಟ್ಟಿನ ಆಧುನಿಕ peer ಎದುರು, ಅದು
  ಇದರೊಂದಿಗೆ ಕೊನೆಗೊಳ್ಳುತ್ತದೆ `LegacyFallbackFailed` ಎರಡೂ ದೋಷಗಳೊಂದಿಗೆ.
- ನಂತರ `Auto` fallback ಆಗುತ್ತದೆ, `initialize` ಗೆ ಯಾವುದೇ timeout ಇಲ್ಲ, ಆದ್ದರಿಂದ ಆರಂಭವನ್ನು ಇದರಲ್ಲಿ ಸುತ್ತಿ
  `tokio::time::timeout` ಎರಡೂ ವಿಧಾನಗಳಲ್ಲಿ.
- rmcp ಮೌಲ್ಯೀಕರಿಸುವುದಿಲ್ಲ `structuredContent` ವಿರುದ್ಧವಾಗಿ `outputSchema` ನಲ್ಲಿ
  client, ಆದ್ದರಿಂದ exercise‌ನ `try_tool` ಮೌಲ್ಯೀಕರಿಸುತ್ತದೆ.

## ಸಮಾನತೆಯ ಪರಿಶೀಲನೆಯನ್ನು ಚಲಾಯಿಸಿ

Rust 1.100.1 ಮತ್ತು Python 3.13.17 ಅನ್ನು ಬಳಸಿ, ಜೊತೆಗೆ `mcp==2.3.0`. ಇಂದ
`03-GettingStarted\17-stateless-core\solution\rust`:

```powershell
cargo build --locked
cargo test --locked
python -W error ..\..\test_protocol.py -- target\debug\server
python -W error ..\..\test_transcript.py -- target\debug\server
```

ನಿರೀಕ್ಷಿಸಿ:

- **Cargo:** `4 passed` (ಯೂನಿಟ್ ಪರೀಕ್ಷೆಗಳು) ಮತ್ತು `2 passed` (`tests/wire.rs`).
- **ಪ್ರೋಟೋಕಾಲ್ ಪರೀಕ್ಷೆ:** `Ran 5 tests` ಮತ್ತು `OK`.
- **ಟ್ರಾನ್ಸ್‌ಕ್ರಿಪ್ಟ್ ಪರೀಕ್ಷೆ:** `Ran 1 test` ಮತ್ತು `OK`. ಈ ಪರೀಕ್ಷೆಯು ಹಂಚಿಕೊಂಡ wire ಟ್ರಾನ್ಸ್‌ಕ್ರಿಪ್ಟ್‌ನ ಎಲ್ಲಾ ಒಂಬತ್ತು ಹಂತಗಳನ್ನು ಮರುಚಲಾಯಿಸುತ್ತದೆ
  ಹಂಚಿಕೊಂಡ wire ಟ್ರಾನ್ಸ್‌ಕ್ರಿಪ್ಟ್‌ನ.

ಆಯ್ಕೆ ಕೋಷ್ಟಕದ ಒಂದು ಸಾಲನ್ನು ಮರುಸೃಷ್ಟಿಸಲು, ಈ `lifecycle` ಉದಾಹರಣೆಯನ್ನು ಒಂದು
ವಿಧಾನದಲ್ಲಿ (`initialize`, `discover`, `auto`, ಅಥವಾ `auto-pinned`) ಮತ್ತು ಒಂದು peer ಬಳಸಿ:

```powershell
cargo run --locked --quiet --example lifecycle -- auto `
  python ..\..\..\20-migrate-legacy-peer\solution\python\legacy_peer.py `
  --discover-error invalid-params
```

ನಿರೀಕ್ಷಿಸಿ `CONNECTED after 0.2s: protocol 2025-11-25; tools/list -> Ok(1)`. ಇದರೊಂದಿಗೆ
`discover`, ನಿರೀಕ್ಷಿಸಿ `ERROR after 0.1s: JSON-RPC error: -32602: Invalid request
parameters` ಮತ್ತು ನಿರ್ಗಮನ ಕೋಡ್ 1. ಸಮಯಗಳು ಬದಲಾಗಬಹುದು.

HTTP peer ಗಾಗಿ, ಇದನ್ನು ಪ್ರಾರಂಭಿಸಿ `http_peer.py` ಒಂದು ಟರ್ಮಿನಲ್‌ನಲ್ಲಿ. ಇದು ಮುದ್ರಿಸುತ್ತದೆ
`Serving http://127.0.0.1:<port>/mcp`. ಎರಡನೇ ಟರ್ಮಿನಲ್‌ನಲ್ಲಿ, ಆ URL ಅನ್ನು ನೀಡಿ:

```powershell
python ..\..\..\20-migrate-legacy-peer\solution\python\http_peer.py `
  --discover-status 400
```

```powershell
cargo run --locked --quiet --example lifecycle -- auto `
  http http://127.0.0.1:<port>/mcp
```

ಪಾಠ 06ರ client‌ನ smoke test ಚಲಾಯಿಸಲು, ಇಲ್ಲಿಂದ
`03-GettingStarted\06-http-streaming\solution\rust\calculator-httpclient`:

```powershell
cargo test --locked
```

ನಿರೀಕ್ಷಿಸಿ `1 passed` ಇಂದ `tests/smoke.rs`.

ಈ ಪರಿಶೀಲನೆಗಳು discovery, ಪ್ರತಿ-ವಿನಂತಿಯ envelope ಮತ್ತು version ದೋಷಗಳನ್ನು ಒಳಗೊಳ್ಳುತ್ತವೆ,
ನಿಗದಿತ tool ಕ್ರಮದ cache ಸೂಚನೆಗಳು, ಎರಡು ಪ್ರತಿಗಳಾದ್ಯಂತ caller‌ಗೆ ಬದ್ಧವಾಗಿರುವ handle,
ಮತ್ತು ಸ್ಥಿರಗೊಳಿಸಿದ peer‌ಗಳ ವಿರುದ್ಧ lifecycle ಆಯ್ಕೆಯನ್ನು ಒಳಗೊಳ್ಳುತ್ತವೆ. ಇವು ಒಳಗೊಳ್ಳದವು
MRTR `input_required` ಸುತ್ತುಗಳು, `subscriptions/listen`, ಸಂಪನ್ಮೂಲಗಳು ಅಥವಾ ಯಾವುದೇ
ವಿಸ್ತರಣೆ.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ಅಸ್ವೀಕಾರ**:
ಈ ದಸ್ತಾವೇಜು AI ಅನುವಾದ ಸೇವೆ [Co-op Translator](https://github.com/Azure/co-op-translator) ಬಳಸಿ ಅನುವಾದಿಸಲಾಗಿದೆ. ನಾವು ನಿಖರತೆಯನ್ನು ಸಾಧಿಸಲು ಪ್ರಯತ್ನಿಸುತ್ತಿದ್ದರೂ, ದಯವಿಟ್ಟು ಗಮನಿಸಿ, ಸ್ವಯಂಚಾಲಿತ ಅನುವಾದಗಳಲ್ಲಿ ದೋಷಗಳು ಅಥವಾ ಅಸಡ್ಡೆಗಳು ಇರಬಹುದು. ಮೂಲ ಭಾಷೆಯಲ್ಲಿರುವ ಮೂಲ ದಸ್ತಾವೇಜು ಪ್ರಾಮಾಣಿಕ ಮೂಲವೆಂದು ಪರಿಗಣಿಸಬೇಕು. ಪ್ರಮುಖ ಮಾಹಿತಿಗಾಗಿ, ವೃತ್ತಿಪರ ಮಾನವ ಅನುವಾದವನ್ನು ಶಿಫಾರಸು ಮಾಡಲಾಗುತ್ತದೆ. ಈ ಅನುವಾದವನ್ನು ಬಳಸುವ ಮೂಲಕ ಉಂಟಾಗುವ ಯಾವುದೇ ತಪ್ಪು ಅರ್ಥಗಳ ಅಥವಾ ತಪ್ಪು ವ್ಯಾಖ್ಯಾನಗಳ ಬಗ್ಗೆ ನಾವು ಹೊಣೆಗಾರರಲ್ಲ.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->