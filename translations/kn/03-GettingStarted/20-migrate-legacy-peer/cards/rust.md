# Rust ವಲಸೆ ಮಾರ್ಗದರ್ಶಿ

> ಈ ಪಾಠವು ಗುರಿಯಾಗಿರಿಸುವುದು [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

2025-11-25 ಪರಿಷ್ಕರಣೆಯಿಂದ Rust MCP ಪೀರ್ ಅನ್ನು ಸ್ಥಳಾಂತರಿಸಲು ಈ ಮಾರ್ಗದರ್ಶಿ ಬಳಸಿ
ಅಧಿಕೃತ SDK ಬಳಸಿ 2026-07-28ಕ್ಕೆ, `rmcp` 3.12.1. ಇದು ಕ್ಲೈಂಟ್ ಹೇಗೆ
ಪರಿಷ್ಕರಣೆಯನ್ನು ಆಯ್ಕೆಮಾಡುತ್ತದೆ, MRTR-aware ಪ್ರತಿಕ್ರಿಯೆ ಪ್ರಕಾರಗಳು ಮತ್ತು ಸರ್ವರ್ ಸ್ಥಿತಿ
ಎಲ್ಲಿರುತ್ತದೆ ಎಂಬುದನ್ನು ಒಳಗೊಂಡಿದೆ. ಇದರಲ್ಲಿ extension ಅಭ್ಯಾಸಗಳಿಲ್ಲ.

ಮೂಲ ಲಿಂಕ್‌ಗಳು ಇಲ್ಲಿನ
[`rmcp-v3.12.1` ಟ್ಯಾಗ್‌ಗೆ](https://github.com/modelcontextprotocol/rust-sdk/tree/rmcp-v3.12.1/crates/rmcp/src).
ಪಥಗಳು ಇವುಗಳಿಗೆ ಸಾಪೇಕ್ಷವಾಗಿವೆ `crates/rmcp/src`.

## ಪ್ರವೇಶ ಬಿಂದುವನ್ನು ಆಯ್ಕೆಮಾಡಿ

- **ಕ್ಲೈಂಟ್.** `ServiceExt::serve` ಇನ್ನೂ ಹಳೆಯ `initialize`
  ಹ್ಯಾಂಡ್‌ಶೇಕ್‌ನ್ನು (`service/client.rs`ಸಾಲು 746)ಚಲಾಯಿಸುತ್ತದೆ. 2026-07-28 ಅನ್ನು ಬಳಸಲು, ಕರೆ ಮಾಡಿ
  `ClientServiceExt::serve_with_lifecycle` (ಸಾಲು 768) ನಲ್ಲಿ
  `ClientLifecycleMode` (ಸಾಲುಗಳು 749–762)ಅನ್ನು ಬಳಸಿ. ಬಿಡುಗಡೆಯ
  [rmcp-v3.0.0 ಟಿಪ್ಪಣಿಗಳು](https://github.com/modelcontextprotocol/rust-sdk/releases/tag/rmcp-v3.0.0)
  ಕ್ಲೈಂಟ್‌ಗಳು ಈ ಜೀವನಚಕ್ರಕ್ಕೆ ಸ್ಪಷ್ಟವಾಗಿ ಆಯ್ಕೆಮಾಡುತ್ತಾರೆ ಎಂದು ಹೇಳುತ್ತವೆ: `serve_with_lifecycle` ಮತ್ತು
  `ClientLifecycleMode::Discover` ಅಥವಾ `Auto`".
- **ಸರ್ವರ್.** ನೀವು ಬೆಂಬಲಿಸುವ ಆವೃತ್ತಿಗಳನ್ನು ಇಲ್ಲಿಂದ ಹಿಂತಿರುಗಿಸಿ
  `ServerHandler::supported_protocol_versions`ಪಟ್ಟಿಯಲ್ಲಿ ಯಾವುದೇ ಆವೃತ್ತಿ ಇಲ್ಲದಿದ್ದರೆ,
  ಹ್ಯಾಂಡ್‌ಶೇಕ್‌ನೊಂದಿಗೆ ಮಾಡಿದ ವಿನಂತಿಯನ್ನು rmcp ತಿರಸ್ಕರಿಸುತ್ತದೆ `initialize` ಇದನ್ನು `-32022`
  (`service/server.rs`, `negotiate_protocol_version`ಸಾಲುಗಳು 478–505)ನಲ್ಲಿ ಬಳಸುತ್ತದೆ. ಇದರ ಬದಲಿಗೆ
  HTTP ಮೂಲಕ, ಬಳಸಿ `StreamableHttpServerConfig::with_legacy_session_mode(false)`
  (ಇಂದ ಮರುಹೆಸರಿಸಲಾಗಿದೆ `with_stateful_mode` ರಲ್ಲಿ
  [#999](https://github.com/modelcontextprotocol/rust-sdk/pull/999)).

## Discover ಮತ್ತು Auto ಪರಿಷ್ಕರಣೆಯನ್ನು ಹೇಗೆ ಆಯ್ಕೆಮಾಡುತ್ತವೆ

ಎರಡೂ ವಿಧಾನಗಳು ಮೊದಲು `server/discover` ಅನ್ನು ಕಳುಹಿಸುತ್ತವೆ; ಇದರ ಮೂಲಕ `discover_startup`
(`service/client.rs`ಸಾಲುಗಳು 1070–1190):

- ವಿನಂತಿಯ `_meta` ಪ್ರತಿಯೊಂದು ನಮೂದಿನ ಹೆಸರನ್ನು `preferred_versions` ಕ್ರಮವಾಗಿ
  ಇದರಲ್ಲಿನ ಆವೃತ್ತಿಯನ್ನು `ClientConfig::with_protocol_version` ಇಲ್ಲಿ ಬಳಸುವುದಿಲ್ಲ.
- ಒಂದು `DiscoverResult`ನಲ್ಲಿ, rmcp, ಸರ್ವರ್ ಪಟ್ಟಿ ಮಾಡಿರುವ ಆದ್ಯತೆಯ ಆವೃತ್ತಿಗಳಲ್ಲಿ ಮೊದಲನೆಯದನ್ನು ಆಯ್ಕೆಮಾಡುತ್ತದೆ
  ಆವೃತ್ತಿಗಳಿಂದ (`select_protocol_version`ಸಾಲು 326)ಹೊಂದಾಣಿಕೆಯ ಯಾವುದೂ ಇಲ್ಲದಿದ್ದರೆ, ಅದು
  ಹಿಂತಿರುಗಿಸುತ್ತದೆ `NoCompatibleProtocolVersion` (ಸಾಲು 1126)ಖಾಲಿ
  `preferred_versions` ಹಿಂತಿರುಗಿಸುತ್ತದೆ `NoPreferredProtocolVersion` (ಸಾಲು 1083).
- ನಲ್ಲಿ `-32022`rmcp, ದೋಷದ
  `data.supported` ಪಟ್ಟಿಯಲ್ಲಿರುವ ಮುಂದಿನ ಆದ್ಯತೆಯ ಆವೃತ್ತಿಯೊಂದಿಗೆ ಮತ್ತೆ ಪ್ರಯತ್ನಿಸುತ್ತದೆ, ಇಲ್ಲವೇ ಹಿಂತಿರುಗಿಸುತ್ತದೆ `NoCompatibleProtocolVersion`
  (ಸಾಲು 1169).
- ಯಶಸ್ಸಿನ ಪ್ರತಿಕ್ರಿಯೆಯು `DiscoverResult`ಆಗಿರದಿದ್ದರೆ, ಉದಾಹರಣೆಗೆ `{}`ಹಿಂತಿರುಗಿಸುತ್ತದೆ
  `ExpectedInitResult` (ಸಾಲು 1143)ಎರಡೂ ವಿಧಾನಗಳು ಹಳೆಯ ಆವೃತ್ತಿಗೆ ಹಿಂತಿರುಗುವುದಿಲ್ಲ.
- ಇತರ ಯಾವುದೇ ಸಂಬಂಧಿತ JSON-RPC ದೋಷವು ಪೀರ್ ಹಳೆಯದು ಎಂದು ಸೂಚಿಸುತ್ತದೆ (ಸಾಲು 1187),
  ಇದನ್ನು ಹೊರತುಪಡಿಸಿ `-32021` ಮತ್ತು `-32020`ಇವು ಆಧುನಿಕ ನಿರಾಕರಣೆಗಳಾಗಿವೆ
  (`is_modern_rejection_code`ಸಾಲು 973). ಸಾರಿಗೆ ದೋಷಗಳನ್ನು ಹಿಂತಿರುಗಿಸಲಾಗುತ್ತದೆ; ಅವುಗಳನ್ನು ಹಳೆಯ ಪೀರ್ ಎಂದು
  ಪರಿಗಣಿಸುವುದಿಲ್ಲ.
- Streamable HTTP ಮೂಲಕ, `server/discover` ಗೆ ಬರುವ 4xx ಪ್ರತಿಕ್ರಿಯೆಯು ಸಂಬಂಧಿತ
  JSON-RPC ದೋಷವಾಗುತ್ತದೆ. rmcp ಸರ್ವರ್‌ನ ಸ್ವಂತ ದೋಷವನ್ನು ಉಳಿಸಿಕೊಳ್ಳುತ್ತದೆ, ಇಲ್ಲವೇ ಖಾಲಿ ಅಥವಾ ಸರಳ ಪಠ್ಯದ ಮುಖ್ಯಭಾಗಕ್ಕೆ `-32600`
  ಅನ್ನು ಸೃಷ್ಟಿಸುತ್ತದೆ. 401 ಮತ್ತು 403 ಸಾರಿಗೆ ದೋಷಗಳಾಗಿಯೇ ಉಳಿಯುತ್ತವೆ
  (`transport/streamable_http_client.rs`, `legacy_discover_response`,
  ಸಾಲುಗಳು 412–454).

ಮುಂದೆ ಏನಾಗುತ್ತದೆ ಎಂಬುದರಲ್ಲಷ್ಟೇ ವಿಧಾನಗಳು ಭಿನ್ನವಾಗಿವೆ (`service/client.rs`,
ಸಾಲುಗಳು 886–964):

- **`Initialize`** ಎಂದಿಗೂ ಕಳುಹಿಸುವುದಿಲ್ಲ `server/discover`ಇದು `initialize`
  ಆವೃತ್ತಿಯೊಂದಿಗೆ ಹ್ಯಾಂಡ್‌ಶೇಕ್‌ನ್ನು `ClientConfig` ಚಲಾಯಿಸುತ್ತದೆ.
- **`Discover { preferred_versions }`** ಹಳೆಯ ಪೀರ್‌ನ ದೋಷವನ್ನು ಹಿಂತಿರುಗಿಸುತ್ತದೆ:
  "Discover ವಿಧಾನವು ಹಳೆಯ ಆವೃತ್ತಿಗೆ ಹಿಂತಿರುಗುವುದಿಲ್ಲ" (ಸಾಲು 902). ಇದರಲ್ಲಿ ಅಂತರ್ನಿರ್ಮಿತ ಕಾಲಮಿತಿ ಇಲ್ಲ,
  ಆದ್ದರಿಂದ ಮೌನವಾಗಿರುವ ಪೀರ್‌ನ ಪ್ರತಿಕ್ರಿಯೆಗಾಗಿ ಕಾಯುತ್ತಲೇ ಇರುತ್ತದೆ.
- **`Auto { preferred_versions, legacy_version }`** ಇದನ್ನು ಚಲಾಯಿಸುತ್ತದೆ `initialize` ಹಳೆಯ
  ಪ್ರತಿಕ್ರಿಯೆಯ ನಂತರ. ಅದು ವಿಫಲವಾದರೆ, ಇದು ಹಿಂತಿರುಗಿಸುತ್ತದೆ `LegacyFallbackFailed` ಎರಡೂ
  ದೋಷಗಳೊಂದಿಗೆ (ಸಾಲುಗಳು 924–937)ಪೀರ್ ಪ್ರತಿಕ್ರಿಯಿಸದಿದ್ದರೂ ಇದು ಹಳೆಯ ಆವೃತ್ತಿಗೆ ಹಿಂತಿರುಗುತ್ತದೆ; ಕಾಯುವ ಅವಧಿ
  10 ಸೆಕೆಂಡುಗಳು (`DEFAULT_AUTO_DISCOVER_TIMEOUT`ಸಾಲು 764)ಆಗಿದೆ; ನಂತರ ತಡವಾಗಿ ಬಂದ
  Discover ಪ್ರತಿಕ್ರಿಯೆಯನ್ನು ನಿರ್ಲಕ್ಷಿಸುತ್ತದೆ (ಸಾಲುಗಳು 939–951). ಹಳೆಯ ಆವೃತ್ತಿಗೆ ಹಿಂತಿರುಗುವಾಗ `initialize` ಇದನ್ನು ಬಳಸುತ್ತದೆ
  `legacy_version` ಅದು ಇದ್ದರೆ `Some`, ಇಲ್ಲದಿದ್ದರೆ `ClientConfig` ಆವೃತ್ತಿಯನ್ನು
  (ಸಾಲುಗಳು 926–928 ಮತ್ತು 941–943).

ಡೀಫಾಲ್ಟ್ `ClientConfig` ಆವೃತ್ತಿ `ProtocolVersion::LATEST`ಆಗಿರುತ್ತದೆ; ಅದು
2026-07-28 (`model.rs`ಸಾಲುಗಳು 156–159 ಮತ್ತು 176)ಆ ಪರಿಷ್ಕರಣೆಯಲ್ಲಿ
ಹ್ಯಾಂಡ್‌ಶೇಕ್ ಇಲ್ಲ; ಆದ್ದರಿಂದ ಆವೃತ್ತಿ ನಿಗದಿಪಡಿಸದ `Auto` ಹಳೆಯ ಆವೃತ್ತಿಗೆ ಹಿಂತಿರುಗುವ ವಿನಂತಿ ಇದನ್ನು ಕಳುಹಿಸುತ್ತದೆ `initialize` ಜೊತೆಗೆ
`"protocolVersion": "2026-07-28"`ಇದನ್ನು ಬಳಸಿ ಆವೃತ್ತಿಯನ್ನು ನಿಗದಿಪಡಿಸಿ
`legacy_version: Some(ProtocolVersion::LATEST_WITH_INITIALIZE)` (2025-11-25,
`model.rs`ಸಾಲು 201). 10 ಸೆಕೆಂಡುಗಳ ಕಾಲಮಿತಿಯನ್ನು
`serve_with_lifecycle` (ಸಾಲು 862).

### ಮೂಲಕ ಬದಲಾಯಿಸಲಾಗುವುದಿಲ್ಲ

ಈ ಪಾಠದ ಸ್ಥಿರಗೊಳಿಸಿದ ಪೀರ್‌ಗಳ ವಿರುದ್ಧ ಪ್ರತಿಯೊಂದು ವಿಧಾನವನ್ನೂ ನಾವು ಪರೀಕ್ಷಿಸಿದೆವು; ಇದರಲ್ಲಿ `lifecycle`
ಉದಾಹರಣೆಯನ್ನು ಬಳಸಿದೆವು
[Rust stateless core ಪರಿಹಾರ](../../17-stateless-core/solution/rust/README.md).
ಮೊದಲ ಐದು ಸಾಲುಗಳು ಬಳಸುವುದು `legacy_peer.py --discover-error <reply>`HTTP
ಸಾಲುಗಳು ಬಳಸುವುದು `http_peer.py --discover-status <status>`ದಿನಾಂಕವು ವರದಿ ಮಾಡಿದ
ಪರಿಷ್ಕರಣೆ; ಬೇರೆ ಯಾವುದಾದರೂ ಇದ್ದರೆ ಅದು ಪ್ರಾರಂಭದ `peer_info().protocol_version` ದೋಷ
ಆಗಿರುತ್ತದೆ. `Auto` ನಿಗದಿಪಡಿಸಿದ ಆವೃತ್ತಿಯಿದ್ದರೂ ಇಲ್ಲದಿದ್ದರೂ ಒಂದೇ ಫಲಿತಾಂಶ ನೀಡಿತು
`legacy_version`.

| ಪೀರ್‌ನ ಪ್ರತಿಕ್ರಿಯೆ | `Initialize` | `Discover` | `Auto` |
| --- | --- | --- | --- |
| `method-not-found` | 2025-11-25 | `-32601` | 2025-11-25 |
| `invalid-params` | 2025-11-25 | `-32602` | 2025-11-25 |
| `implementation-defined` | 2025-11-25 | `-32000` | 2025-11-25 |
| `empty-result` | 2025-11-25 | `ExpectedInitResult` | `ExpectedInitResult` |
| `silent` | 2025-11-25 | 20 ಸೆಕೆಂಡುಗಳ ನಂತರವೂ ಫಲಿತಾಂಶವಿಲ್ಲ | 10 ಸೆಕೆಂಡುಗಳ ನಂತರ 2025-11-25 |
| HTTP 400, ಖಾಲಿ ಮುಖ್ಯಭಾಗ | 2025-11-25 | `-32600` | 2025-11-25 |
| HTTP 401 | 2025-11-25 | `AuthRequired` | `AuthRequired` |
| HTTP 403 | 2025-11-25 | `InsufficientScope` | `InsufficientScope` |
| `modern_peer.py` | 2025-11-25 | 2026-07-28 | 2026-07-28 |
| Rust 17 ಸರ್ವರ್ | `-32022` | 2026-07-28 | 2026-07-28 |

ಆವೃತ್ತಿಯನ್ನು ನಿಗದಿಪಡಿಸುವುದು ಈ ಕೋಷ್ಟಕದಲ್ಲಿ ಅಲ್ಲ, ವಿನಿಮಯವಾಗುವ ದತ್ತಾಂಶದಲ್ಲಿ ಮುಖ್ಯ. ಹಳೆಯ ಆವೃತ್ತಿಗೆ ಹಿಂತಿರುಗುವಾಗ, ಆವೃತ್ತಿ ನಿಗದಿಪಡಿಸದಿದ್ದರೆ `Auto`
ಕಳುಹಿಸುತ್ತದೆ `initialize` ಜೊತೆಗೆ `"protocolVersion": "2026-07-28"`, ಮತ್ತು ಆವೃತ್ತಿ ನಿಗದಿಪಡಿಸಿದ್ದರೆ `Auto`
2025-11-25 ಅನ್ನು ಕಳುಹಿಸುತ್ತದೆ.

ನಿಮ್ಮ ಕ್ಲೈಂಟ್‌ಗೆ ಇದರ ಅರ್ಥ:

- `Auto` ಹಳೆಯದಾಗಿ ಕಾಣುವ ಯಾವುದೇ ದೋಷದ ಸಂದರ್ಭದಲ್ಲಿ, ಇವುಗಳನ್ನೂ ಒಳಗೊಂಡಂತೆ, ಹಳೆಯ ಆವೃತ್ತಿಗೆ ಹಿಂತಿರುಗುತ್ತದೆ `-32602` ಮತ್ತು
  `-32000`, ಹಾಗೆಯೇ ನಿಧಾನಗತಿಯ ಪೀರ್‌ನ ಸಂದರ್ಭದಲ್ಲಿಯೂ. ಪ್ರಾರಂಭದ ನಂತರ, ಪರಿಶೀಲಿಸಿ
  `peer_info().protocol_version` ಮತ್ತು ಆವೃತ್ತಿ ಇಳಿಕೆಯನ್ನು ದಾಖಲಿಸಿ ಅಥವಾ ನಿರಾಕರಿಸಿ.
- `Auto` HTTP 401 ಅಥವಾ 403 ಸಂದರ್ಭದಲ್ಲಿ ಹಳೆಯ ಆವೃತ್ತಿಗೆ ಹಿಂತಿರುಗುವುದಿಲ್ಲ; ಆದ್ದರಿಂದ ದೃಢೀಕರಣದ ಮುಂಭಾಗದ ವ್ಯವಸ್ಥೆಯು ಅದನ್ನು
  ಹಳೆಯ ಹ್ಯಾಂಡ್‌ಶೇಕ್‌ಗೆ ತಳ್ಳಲು ಸಾಧ್ಯವಿಲ್ಲ.
- `Discover` ಎಂದಿಗೂ ಹಳೆಯ ಆವೃತ್ತಿಗೆ ಹಿಂತಿರುಗುವುದಿಲ್ಲ; ಆದರೆ ಮೌನ ಪೀರ್‌ಗೆ ಕಾಲಮಿತಿ ವಿಧಿಸುವುದಿಲ್ಲ.
  ಇದನ್ನು ಸುತ್ತಿ `serve_with_lifecycle` ನಲ್ಲಿ `tokio::time::timeout`.
- ಆವೃತ್ತಿ ನಿಗದಿಪಡಿಸದ `Initialize` ಕ್ಲೈಂಟ್‌ಗೆ 2026-07-28 ಮಾತ್ರ ಬೆಂಬಲಿಸುವ ಸರ್ವರ್ ತಲುಪಲು ಸಾಧ್ಯವಿಲ್ಲ.

## ಈಗಿರುವ Rust HTTP ಕ್ಲೈಂಟ್ Discover ಅನ್ನು ಬಳಸುತ್ತದೆ

[`calculator-httpclient`](../../../../../03-GettingStarted/06-http-streaming/solution/rust/calculator-httpclient/src/main.rs)
ಪಾಠ 06 ರಲ್ಲಿನ ಕರೆ `serve_with_lifecycle` ಅನ್ನು
`ClientLifecycleMode::Discover { preferred_versions: vec![V_2026_07_28] }`
ಮೂಲಕ ಬಳಸುತ್ತದೆ `StreamableHttpClientTransport` (ಸಾಲುಗಳು 20–27). ಇದು ಆಯ್ಕೆಮಾಡಿದ
ಪರಿಷ್ಕರಣೆಯನ್ನು `peer_info()` (ಸಾಲುಗಳು 32 ಮತ್ತು 40)ರಿಂದ ಮುದ್ರಿಸುತ್ತದೆ.
`with_protocol_version(V_2026_07_28)` ಇದರ (ಸಾಲುಗಳು 14–18) ಕರೆ
Discover ಆಯ್ಕೆಯ ಮೇಲೆ ಪರಿಣಾಮ ಬೀರುವುದಿಲ್ಲ.

ಇದರಲ್ಲಿ ಹಳೆಯ ಆವೃತ್ತಿಗೆ ಹಿಂತಿರುಗುವಿಕೆ ಇಲ್ಲದ ಕಾರಣ, ಪ್ರತಿಯೊಂದು ಹಳೆಯ ಪೀರ್‌ನ ವಿರುದ್ಧವೂ ಇದು ವಿಫಲವಾಗುತ್ತದೆ. ಇದರ ವಿರುದ್ಧ
`http_peer.py`ಇದರಿಂದ ನಿರ್ಗಮಿಸುತ್ತದೆ `-32600` ಖಾಲಿ 400 ಪ್ರತಿಕ್ರಿಯೆಗೆ `AuthRequired` ಪ್ರತಿಕ್ರಿಯೆ
401 ಪ್ರತಿಕ್ರಿಯೆಗೆ, ಮತ್ತು `InsufficientScope` 403 ಪ್ರತಿಕ್ರಿಯೆಗೆ. ಇದರ ಹೊಗೆ ಪರೀಕ್ಷೆಯು
ವಿನಂತಿಗಳು `server/discover`, `tools/list`ಆಗುತ್ತವೆ ಎಂದು ಪರಿಶೀಲಿಸುತ್ತದೆ; ನಂತರ `tools/call`ಆಗುತ್ತವೆ, ಜೊತೆಗೆ
`Mcp-Method`, `Mcp-Protocol-Version: 2026-07-28`ಪ್ರತಿ ವಿನಂತಿಗೆ ಒಂದೊಂದು `_meta`ಮತ್ತು ಯಾವುದೇ
`Mcp-Session-Id`.

## MRTR-aware ಪ್ರತಿಕ್ರಿಯೆ ಪ್ರಕಾರಗಳು

- **ಸರ್ವರ್.** `ServerHandler::call_tool` ಹಿಂತಿರುಗಿಸುತ್ತದೆ `CallToolResponse`ಅಲ್ಲ,
  `CallToolResult` (`handler/server.rs`ಸಾಲು 639). `get_prompt` ಮತ್ತು
  `read_resource` ಹಿಂತಿರುಗಿಸುತ್ತವೆ `GetPromptResponse` ಮತ್ತು `ReadResourceResponse`
  (ಸಾಲುಗಳು 511 ಮತ್ತು 553). `CallToolResponse` ಆಗಿದೆ `Complete`, `InputRequired`, ಅಥವಾ
  `Task` (`model/mrtr.rs`ಸಾಲುಗಳು 105–113), ಮತ್ತು `CallToolResult` ಇದನ್ನು ಬಳಸಿ ಪರಿವರ್ತಿಸುತ್ತದೆ
  `.into()` (ಸಾಲು 115). rmcp ಇದನ್ನು ಕಳುಹಿಸುತ್ತದೆ `input_required` 2026-07-28 ಪೀರ್‌ಗಳಿಗೆ ಮಾತ್ರ
  (`handler/server.rs`ಸಾಲುಗಳು 86–113).
- **ಕ್ಲೈಂಟ್.** `RunningService::call_tool` ಪ್ರತಿಕ್ರಿಯಿಸುತ್ತದೆ `input_required` ಸುತ್ತುಗಳಿಗೆ
  ನಿಮ್ಮ `ClientHandler`ವರೆಗೆ, ಗರಿಷ್ಠ `DEFAULT_MRTR_MAX_ROUNDS` (10), ಮತ್ತು
  ಅಂತಿಮ `CallToolResult` (`service/client.rs`ಅನ್ನು ಹಿಂತಿರುಗಿಸುತ್ತದೆ; ಸಾಲು 2417;
  `model/mrtr.rs`ಸಾಲು 53). `Peer::call_tool` ಒಂದು ಸುತ್ತನ್ನು ಕಳುಹಿಸುತ್ತದೆ ಮತ್ತು
  MRTR ಅಥವಾ task ಪ್ರತಿಕ್ರಿಯೆಯನ್ನು ಅನಿರೀಕ್ಷಿತವೆಂದು ಪರಿಗಣಿಸುತ್ತದೆ (ಸಾಲು 1832). ಮೂಲ ಪ್ರತಿಕ್ರಿಯೆಯನ್ನು ಪರಿಶೀಲಿಸಲು, ಬಳಸಿ
  `call_tool_once` (ಸಾಲು 1583).

ಪಾಠ 17 ರ ಸರ್ವರ್ ಹಿಂತಿರುಗಿಸುವುದು `Complete` ಫಲಿತಾಂಶಗಳನ್ನು ಮಾತ್ರ. ಇದು
`InputRequired` ಅಥವಾ `Task`.

## ಪ್ರತಿ ವಿನಂತಿಯ ಹ್ಯಾಂಡ್ಲರ್‌ನ ಹೊರಗೆ ಸ್ಥಿತಿಯನ್ನು ಇರಿಸಿ

rmcp-v3.0.0 ಬಿಡುಗಡೆಯ ಟಿಪ್ಪಣಿಗಳು ಹೀಗೆ ಹೇಳುತ್ತವೆ: "RMCP ಪ್ರತಿ
ವಿನಂತಿಗೂ ಹೊಸ ಹ್ಯಾಂಡ್ಲರ್ ಅನ್ನು ರಚಿಸುತ್ತದೆ; ಆದ್ದರಿಂದ ಶಾಶ್ವತ ಸ್ಥಿತಿಯನ್ನು ಹ್ಯಾಂಡ್ಲರ್‌ನ ಹೊರಗೆ ಇರಿಸಬೇಕು."
`StreamableHttpServerConfig` ದಸ್ತಾವೇಜುಗಳು ಮತ್ತಷ್ಟು ಹೇಳುವುದೇನೆಂದರೆ, 2026-07-28 ರ ವಿನಂತಿಗಳನ್ನು
ಯಾವುದೇ ಹಳೆಯ ಸೆಷನ್ ಸೆಟ್ಟಿಂಗ್ ಇದ್ದರೂ, ಯಾವಾಗಲೂ ಸ್ಥಿತಿರಹಿತವಾಗಿ ನಿರ್ವಹಿಸಲಾಗುತ್ತದೆ
(`transport/streamable_http_server/tower.rs`ಸಾಲುಗಳು 227–230).

ಪಾಠ 17 ರ ಸರ್ವರ್ ತನ್ನ ಬುಟ್ಟಿಗಳನ್ನು `Store` (ಒಂದು
`Arc<Mutex<HashMap>>`) ನಲ್ಲಿ ಇರಿಸುತ್ತದೆ ಮತ್ತು ಸೇವಾ ಫ್ಯಾಕ್ಟರಿಯಲ್ಲಿ ಪ್ರತಿ ಹ್ಯಾಂಡ್ಲರ್‌ಗೆ ಅದನ್ನು ಕ್ಲೋನ್ ಮಾಡುತ್ತದೆ
(`replica_app` ನಲ್ಲಿ
[`src/lib.rs`](../../../../../03-GettingStarted/17-stateless-core/solution/rust/src/lib.rs)):

```rust
let service = StreamableHttpService::new(
    move || Ok(BasketServer::new(store.clone(), replica)),
    LocalSessionManager::default().into(),
    config,
);
```

ಪ್ರತಿ ಹ್ಯಾಂಡಲ್ ಅದನ್ನು ರಚಿಸಿದ ಕರೆಮಾಡುವವರಿಗೇ ಬಂಧಿತವಾಗಿರುತ್ತದೆ; ಆದ್ದರಿಂದ ಪ್ರತಿಕೃತಿಗಳ ನಡುವೆ ಚಲಿಸುವ ಕ್ಲೈಂಟ್ ತನ್ನ ಬುಟ್ಟಿಯನ್ನು ಉಳಿಸಿಕೊಳ್ಳುತ್ತದೆ ಮತ್ತು ಇತರ ಕರೆಮಾಡುವವರು ಅದನ್ನು ಬಳಸಲಾಗುವುದಿಲ್ಲ.
ಮತ್ತು ಇತರ ಕರೆಮಾಡುವವರು ಅದನ್ನು ಬಳಸಲಾಗುವುದಿಲ್ಲ.

## ಶ್ರೇಣಿ ಮತ್ತು ವಿಸ್ತರಣೆಗಳು

Rust, ಇದರಲ್ಲಿನ Tier 1 ಆಗಿದೆ [SDK ಪಟ್ಟಿ](https://modelcontextprotocol.io/docs/sdk).
ಇದರ [SDK tiers ಪುಟ](https://modelcontextprotocol.io/community/sdk-tiers)
Tier 1 SDKಗಳು "ಪ್ರಾಯೋಗಿಕವಲ್ಲದ ಪ್ರತಿಯೊಂದು ವೈಶಿಷ್ಟ್ಯವನ್ನೂ ಅಳವಡಿಸುತ್ತವೆ" ಎಂದು ಹೇಳುತ್ತದೆ; ಹಾಗೆಯೇ
"ಪ್ರೋಟೋಕಾಲ್ ವಿಸ್ತರಣೆಗಳು (ಉದಾಹರಣೆಗೆ Tasks ಮತ್ತು MCP Apps) ಯಾವುದೇ ಶ್ರೇಣಿಗೆ ಕಡ್ಡಾಯವಲ್ಲ" ಎಂದೂ ಹೇಳುತ್ತದೆ. rmcp 3.12.1 ನಲ್ಲಿ
ವಿಸ್ತರಣೆಗೆ ಪ್ರಕಾರಗಳಿವೆ, ಆದರೆ ಈ ಪಾಠವು ಅವುಗಳನ್ನು ಪರೀಕ್ಷಿಸುವುದಿಲ್ಲ. ಈ ಮಾರ್ಗದರ್ಶಿಯ ಆಧಾರದಲ್ಲಿ Rust ವಿಸ್ತರಣೆಗಳ `io.modelcontextprotocol/tasks`
ಬೆಂಬಲವಿದೆ ಎಂದು ಹೇಳಬೇಡಿ.
ಬೆಂಬಲವಿದೆ ಎಂದು ಹೇಳಬೇಡಿ.

## ಹಳೆಯ ಪೀರ್ ಅಭ್ಯಾಸವನ್ನು ಚಲಾಯಿಸಿ

ಇದರ [Rust ಹಳೆಯ-ಪೀರ್ ಅಭ್ಯಾಸ](../solution/rust/README.md) ಪಾಠದ
ಹಳೆಯ-ಪೀರ್ ಮತ್ತು ಆಧುನಿಕ-ಪೀರ್ ಪರೀಕ್ಷೆಗಳನ್ನು ಸ್ಥಿರಗೊಳಿಸಿದ Python ಪೀರ್‌ಗಳ ವಿರುದ್ಧ ಚಲಾಯಿಸುತ್ತದೆ. ಇಲ್ಲಿಂದ/ಪರೀಕ್ಷೆಗಳನ್ನು ಸ್ಥಿರಗೊಳಿಸಿದ Python ಪೀರ್‌ಗಳ ವಿರುದ್ಧ ಚಲಾಯಿಸುತ್ತದೆ. ಇಲ್ಲಿಂದ
`03-GettingStarted\20-migrate-legacy-peer\solution\rust`ಚಲಾಯಿಸಿ
`cargo test --locked` ಮತ್ತು ನಾಲ್ಕು ಬೈನರಿಗಳಲ್ಲಿ 13 ಪರೀಕ್ಷೆಗಳು ಯಶಸ್ವಿಯಾಗುತ್ತವೆ ಎಂದು ನಿರೀಕ್ಷಿಸಿ.

ಅಳೆಯಲಾದ ಆಯ್ಕೆ ಕೋಷ್ಟಕವನ್ನು ಪರೀಕ್ಷೆಗಳು ದೃಢಪಡಿಸುತ್ತವೆ ಮತ್ತು ಇವುಗಳನ್ನು ಸೇರಿಸುತ್ತವೆ:

- **`Discover`** ಒಂದನ್ನು ಮಾತ್ರ ಕಳುಹಿಸಿದ ನಂತರ ಹಳೆಯ ಪೀರ್‌ನ ದೋಷವನ್ನು ಹಿಂತಿರುಗಿಸುತ್ತದೆ
  `server/discover`ಆದ್ದರಿಂದ ಮೌನವಾಗಿ ಹಳೆಯ ಆವೃತ್ತಿಗೆ ಎಂದಿಗೂ ಹಿಂತಿರುಗುವುದಿಲ್ಲ.
- **`Auto`** ಕಳುಹಿಸುತ್ತದೆ `initialize` ಮತ್ತು ಇದಕ್ಕಾಗಿ 2025-11-25 ಅನ್ನು ಆಯ್ಕೆಮಾಡುತ್ತದೆ `-32601`,
  `-32602`, `-32000`, ಖಾಲಿ HTTP 400 ಪ್ರತಿಕ್ರಿಯೆ, ಮತ್ತು 10 ಸೆಕೆಂಡುಗಳ ಮೌನ. ಇದು ಇದನ್ನೂ
  ಇದಕ್ಕೆ ಹಿಂತಿರುಗುತ್ತದೆ `-32010` ಪ್ರೋಬ್‌ನಿಂದ. ಕಟ್ಟುನಿಟ್ಟಾದ ಆಧುನಿಕ ಪೀರ್ ಎದುರಾದಾಗ, ಅದು
  ಇದರೊಂದಿಗೆ ಕೊನೆಗೊಳ್ಳುತ್ತದೆ `LegacyFallbackFailed` ಎರಡೂ ದೋಷಗಳೊಂದಿಗೆ.
- ನಂತರ `Auto` ಹಿಂತಿರುಗಿದಾಗ, `initialize` ಯಾವುದೇ ಸಮಯ ಮಿತಿಯಿಲ್ಲ, ಆದ್ದರಿಂದ ಪ್ರಾರಂಭವನ್ನು ಇದರಲ್ಲಿ ಸುತ್ತಿಕೊಳ್ಳಿ
  `tokio::time::timeout` ಎರಡೂ ಮೋಡ್‌ಗಳಲ್ಲಿ.
- rmcp ಮಾನ್ಯಗೊಳಿಸುವುದಿಲ್ಲ `structuredContent` ಇದಕ್ಕೆ ವಿರುದ್ಧವಾಗಿ `outputSchema` ಇದರ ಮೇಲೆ ಇರುವ
  ಕ್ಲೈಂಟ್, ಆದ್ದರಿಂದ ಈ ಅಭ್ಯಾಸದ `try_tool` ಮಾನ್ಯಗೊಳಿಸುತ್ತದೆ.

## ಸಮಾನತೆ ಪರಿಶೀಲನೆಯನ್ನು ಚಲಾಯಿಸಿ

Rust 1.100.1 ಮತ್ತು Python 3.13.17 ಅನ್ನು ಬಳಸಿ `mcp==2.3.0`. ಇದರಿಂದ
`03-GettingStarted\17-stateless-core\solution\rust`:

```powershell
cargo build --locked
cargo test --locked
python -W error ..\..\test_protocol.py -- target\debug\server
python -W error ..\..\test_transcript.py -- target\debug\server
```

ನಿರೀಕ್ಷಿತ ಫಲಿತಾಂಶ:

- **Cargo:** `4 passed` (ಘಟಕ ಪರೀಕ್ಷೆಗಳು) ಮತ್ತು `2 passed` (`tests/wire.rs`).
- **ಪ್ರೋಟೋಕಾಲ್ ಪರೀಕ್ಷೆ:** `Ran 5 tests` ಮತ್ತು `OK`.
- **ಟ್ರಾನ್ಸ್ಕ್ರಿಪ್ಟ್ ಪರೀಕ್ಷೆ:** `Ran 1 test` ಮತ್ತು `OK`. ಪರೀಕ್ಷೆಯು ಹಂಚಿಕೊಂಡ ವೈರ್ ಟ್ರಾನ್ಸ್ಕ್ರಿಪ್ಟ್‌ನ ಎಲ್ಲಾ ಒಂಬತ್ತು ಹಂತಗಳನ್ನು ಮರುಚಲಾಯಿಸುತ್ತದೆ
  ಅನ್ನು.

ಆಯ್ಕೆ ಕೋಷ್ಟಕದ ಒಂದು ಸಾಲನ್ನು ಪುನರುತ್ಪಾದಿಸಲು, ಈ ಉದಾಹರಣೆಯನ್ನು ಚಲಾಯಿಸಿ `lifecycle` ಒಂದು
ಮೋಡ್‌ನೊಂದಿಗೆ (`initialize`, `discover`, `auto`, ಅಥವಾ `auto-pinned`) ಮತ್ತು ಒಂದು ಪೀರ್‌ನೊಂದಿಗೆ:

```powershell
cargo run --locked --quiet --example lifecycle -- auto `
  python ..\..\..\20-migrate-legacy-peer\solution\python\legacy_peer.py `
  --discover-error invalid-params
```

ನಿರೀಕ್ಷಿತ ಫಲಿತಾಂಶ `CONNECTED after 0.2s: protocol 2025-11-25; tools/list -> Ok(1)`. ಇದರೊಂದಿಗೆ
`discover`, ನಿರೀಕ್ಷಿಸಿ `ERROR after 0.1s: JSON-RPC error: -32602: Invalid request
parameters` ಮತ್ತು ನಿರ್ಗಮನ ಕೋಡ್ 1. ಸಮಯಗಳು ಬದಲಾಗಬಹುದು.

HTTP ಪೀರ್‌ಗಾಗಿ, ಇದನ್ನು ಪ್ರಾರಂಭಿಸಿ `http_peer.py` ಒಂದು ಟರ್ಮಿನಲ್‌ನಲ್ಲಿ. ಅದು ಇದನ್ನು ಮುದ್ರಿಸುತ್ತದೆ
`Serving http://127.0.0.1:<port>/mcp`. ಎರಡನೇ ಟರ್ಮಿನಲ್‌ನಲ್ಲಿ, ಆ URL ಅನ್ನು ಒದಗಿಸಿ:

```powershell
python ..\..\..\20-migrate-legacy-peer\solution\python\http_peer.py `
  --discover-status 400
```

```powershell
cargo run --locked --quiet --example lifecycle -- auto `
  http http://127.0.0.1:<port>/mcp
```

ಪಾಠ 06 ಕ್ಲೈಂಟ್‌ನ ಸ್ಮೋಕ್ ಪರೀಕ್ಷೆಯನ್ನು ಚಲಾಯಿಸಲು, ಇಲ್ಲಿಂದ
`03-GettingStarted\06-http-streaming\solution\rust\calculator-httpclient`:

```powershell
cargo test --locked
```

ನಿರೀಕ್ಷಿತ ಫಲಿತಾಂಶ `1 passed` ಇಂದ `tests/smoke.rs`.

ಈ ಪರಿಶೀಲನೆಗಳು ಪತ್ತೆಹಚ್ಚುವಿಕೆ, ಪ್ರತಿ-ವಿನಂತಿಯ ಎನ್‌ವೆಲಪ್ ಮತ್ತು ಆವೃತ್ತಿ ದೋಷಗಳು,
ನಿಗದಿತ ಟೂಲ್ ಕ್ರಮದೊಂದಿಗೆ ಕ್ಯಾಶ್ ಸೂಚನೆಗಳು, ಎರಡು ಪ್ರತಿಕೃತಿಗಳಾದ್ಯಂತ ಕರೆ ಮಾಡಿದವರೊಂದಿಗೆ ಬದ್ಧವಾಗಿರುವ ಹ್ಯಾಂಡಲ್,
ಮತ್ತು ಸ್ಥಿರಗೊಳಿಸಿದ ಪೀರ್‌ಗಳ ವಿರುದ್ಧದ ಲೈಫ್‌ಸೈಕಲ್ ಆಯ್ಕೆಯನ್ನು ಒಳಗೊಂಡಿವೆ. ಇವು ಒಳಗೊಂಡಿಲ್ಲ
MRTR `input_required` ಸುತ್ತುಗಳು, `subscriptions/listen`, ಸಂಪನ್ಮೂಲಗಳು, ಅಥವಾ ಯಾವುದೇ
ವಿಸ್ತರಣೆಯನ್ನು.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ಅಸ್ವೀಕಾರ**:
ಈ ದಸ್ತಾವೇಜು AI ಅನುವಾದ ಸೇವೆ [Co-op Translator](https://github.com/Azure/co-op-translator) ಬಳಸಿ ಅನುವಾದಿಸಲಾಗಿದೆ. ನಾವು ನಿಖರತೆಯನ್ನು ಸಾಧಿಸಲು ಪ್ರಯತ್ನಿಸುತ್ತಿದ್ದರೂ, ದಯವಿಟ್ಟು ಗಮನಿಸಿ, ಸ್ವಯಂಚಾಲಿತ ಅನುವಾದಗಳಲ್ಲಿ ದೋಷಗಳು ಅಥವಾ ಅಸಡ್ಡೆಗಳು ಇರಬಹುದು. ಮೂಲ ಭಾಷೆಯಲ್ಲಿರುವ ಮೂಲ ದಸ್ತಾವೇಜು ಪ್ರಾಮಾಣಿಕ ಮೂಲವೆಂದು ಪರಿಗಣಿಸಬೇಕು. ಪ್ರಮುಖ ಮಾಹಿತಿಗಾಗಿ, ವೃತ್ತಿಪರ ಮಾನವ ಅನುವಾದವನ್ನು ಶಿಫಾರಸು ಮಾಡಲಾಗುತ್ತದೆ. ಈ ಅನುವಾದವನ್ನು ಬಳಸುವ ಮೂಲಕ ಉಂಟಾಗುವ ಯಾವುದೇ ತಪ್ಪು ಅರ್ಥಗಳ ಅಥವಾ ತಪ್ಪು ವ್ಯಾಖ್ಯಾನಗಳ ಬಗ್ಗೆ ನಾವು ಹೊಣೆಗಾರರಲ್ಲ.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->