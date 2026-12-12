# Rust മൈഗ്രേഷൻ ഗൈഡ്

> ഈ പാഠം ലക്ഷ്യമിടുന്നത് [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

ഈ കാർഡ് ഉപയോഗിച്ച് Rust MCP പിയറിനെ 2025-11-25 പതിപ്പിൽ നിന്ന്
ഔദ്യോഗിക SDK ഉപയോഗിച്ച് 2026-07-28-ലേക്ക് മാറ്റാം, `rmcp` 3.12.1. ഒരു ക്ലയന്റ് എങ്ങനെ
പതിപ്പ് തിരഞ്ഞെടുക്കുന്നു, MRTR-aware പ്രതികരണ തരങ്ങൾ, സെർവർ അവസ്ഥ
എവിടെയാണ് സൂക്ഷിക്കേണ്ടത് എന്നിവ ഇതിൽ ഉൾപ്പെടുന്നു. വിപുലീകരണ അഭ്യാസങ്ങളൊന്നുമില്ല.

സ്രോതസ്സിലേക്കുള്ള ലിങ്കുകൾ സൂചിപ്പിക്കുന്നത്
[`rmcp-v3.12.1` ടാഗിനെയാണ്](https://github.com/modelcontextprotocol/rust-sdk/tree/rmcp-v3.12.1/crates/rmcp/src).
പാതകൾ ഇതിനെ അടിസ്ഥാനമാക്കിയുള്ളതാണ് `crates/rmcp/src`.

## പ്രവേശന പോയിന്റ് തിരഞ്ഞെടുക്കുക

- **ക്ലയന്റ്.** `ServiceExt::serve` ഇപ്പോഴും പഴയ `initialize`
  ഹാൻഡ്‌ഷേക്ക് (`service/client.rs`നടത്തുന്നു, വരി 746)ആണ്. 2026-07-28 പതിപ്പിൽ സംസാരിക്കാൻ, വിളിക്കുക
  `ClientServiceExt::serve_with_lifecycle` (വരി 768) ഉപയോഗിച്ച്
  `ClientLifecycleMode` (വരികൾ 749–762)എന്നിവയിൽ.
  [rmcp-v3.0.0 റിലീസ് കുറിപ്പുകളിൽ](https://github.com/modelcontextprotocol/rust-sdk/releases/tag/rmcp-v3.0.0)
  ക്ലയന്റുകൾ ഈ ലൈഫ്‌സൈക്കിളിലേക്ക് "ഓപ്റ്റ് ഇൻ ചെയ്യുന്നത് `serve_with_lifecycle` ഉം
  `ClientLifecycleMode::Discover` അല്ലെങ്കിൽ `Auto`".
- **സെർവർ.** നിങ്ങൾ പിന്തുണയ്ക്കുന്ന പതിപ്പുകൾ തിരികെ നൽകുക
  `ServerHandler::supported_protocol_versions`പതിപ്പുകളുടെ പട്ടികയിൽ പൊരുത്തപ്പെടുന്ന പതിപ്പില്ലെങ്കിൽ
  ഹാൻഡ്‌ഷേക്ക് ഉപയോഗിച്ച്, rmcp അഭ്യർത്ഥന നിരസിക്കുന്നു `initialize` എന്ന സന്ദേശത്തോടെ `-32022`
  (`service/server.rs`, `negotiate_protocol_version`വരികൾ 478–505)എന്നിവയിൽ.
  HTTP-യിൽ, ഉപയോഗിക്കുക `StreamableHttpServerConfig::with_legacy_session_mode(false)`
  (എന്നതിൽ നിന്ന് പുനർനാമകരണം ചെയ്തത് `with_stateful_mode` എന്നതിലേക്ക്
  [#999](https://github.com/modelcontextprotocol/rust-sdk/pull/999)).

## Discover, Auto എന്നിവ ഒരു പതിപ്പ് എങ്ങനെ തിരഞ്ഞെടുക്കുന്നു

രണ്ട് മോഡുകളും ആദ്യം അയയ്ക്കുന്നത് `server/discover` ആണ്; ഇതുവഴി `discover_startup`
(`service/client.rs`വരികൾ 1070–1190):

- അഭ്യർത്ഥനയിലെ `_meta` ഓരോ എൻട്രിയെയും സൂചിപ്പിക്കുന്നു `preferred_versions` എന്ന ക്രമത്തിൽ.
  ലെ പതിപ്പ് `ClientConfig::with_protocol_version` ഇവിടെ ഉപയോഗിക്കുന്നില്ല.
- ഒരു `DiscoverResult`ൽ, സെർവർ പട്ടികപ്പെടുത്തിയിട്ടുള്ള, മുൻഗണനാക്രമത്തിലുള്ള ആദ്യ പതിപ്പാണ് rmcp തിരഞ്ഞെടുക്കുന്നത്
  സെർവർ പട്ടികപ്പെടുത്തുന്ന (`select_protocol_version`വരി 326)ആണ്. ഒന്നും പൊരുത്തപ്പെടുന്നില്ലെങ്കിൽ, അത്
  തിരികെ നൽകുന്നു `NoCompatibleProtocolVersion` (വരി 1126)എന്ന സന്ദേശം. ശൂന്യമായ
  `preferred_versions` തിരികെ നൽകുന്നത് `NoPreferredProtocolVersion` (വരി 1083).
- ഒരു `-32022`ൽ, പിശകിന്റെ
  `data.supported` പട്ടികയിൽ പറയുന്ന അടുത്ത മുൻഗണനാപതിപ്പ് ഉപയോഗിച്ച് rmcp വീണ്ടും ശ്രമിക്കുന്നു; അല്ലെങ്കിൽ തിരികെ നൽകുന്നു `NoCompatibleProtocolVersion`
  (വരി 1169).
- പ്രതികരണം വിജയകരമാണെങ്കിലും അത് `DiscoverResult`അല്ലെങ്കിൽ, ഉദാഹരണത്തിന് `{}`ആണെങ്കിൽ, തിരികെ നൽകുന്നത്
  `ExpectedInitResult` (വരി 1143)എന്നതാണ്. ഒരു മോഡും പഴയ പതിപ്പിലേക്ക് മടങ്ങുന്നില്ല.
- മറ്റേതെങ്കിലും പരസ്പരബന്ധിത JSON-RPC പിശക് പിയർ പഴയ പതിപ്പിലാണെന്ന് സൂചിപ്പിക്കുന്നു (വരി 1187),
  ഒഴികെ `-32021` യും `-32020`യും; ഇവ ആധുനിക നിരാകരണങ്ങളാണ്
  (`is_modern_rejection_code`വരി 973)എന്നിവയിൽ. ട്രാൻസ്‌പോർട്ട് പിശകുകൾ പഴയ പതിപ്പായി
  കണക്കാക്കാതെ തിരികെ നൽകുന്നു.
- Streamable HTTP-യിൽ, `server/discover` ന് ലഭിക്കുന്ന 4xx പ്രതികരണം പരസ്പരബന്ധിത
  JSON-RPC പിശകായി മാറുന്നു. സെർവറിന്റെ സ്വന്തം പിശക് rmcp നിലനിർത്തുന്നു; ശൂന്യമോ പ്ലെയിൻ-ടെക്സ്റ്റോ ആയ ബോഡിക്കായി പിശക് സൃഷ്ടിക്കുന്നു `-32600`
  എന്നിവ. 401, 403 എന്നിവ ട്രാൻസ്‌പോർട്ട് പിശകുകളായി തുടരുന്നു
  (`transport/streamable_http_client.rs`, `legacy_discover_response`,
  വരികൾ 412–454).

അടുത്തതായി എന്ത് സംഭവിക്കുന്നു എന്നതിൽ മാത്രമാണ് മോഡുകൾ തമ്മിലുള്ള വ്യത്യാസം (`service/client.rs`,
വരികൾ 886–964):

- **`Initialize`** ഒരിക്കലും അയയ്ക്കില്ല `server/discover`. ഇത് `initialize`
  ഹാൻഡ്‌ഷേക്ക് നടത്തുന്നത് `ClientConfig` പതിപ്പുപയോഗിച്ചാണ്.
- **`Discover { preferred_versions }`** ലെഗസി പിയറിന്റെ പിശക് തിരികെ നൽകുന്നു:
  "Discover mode does not fall back" (വരി 902)എന്നതിൽ. ഇതിൽ ബിൽറ്റ്-ഇൻ സമയപരിധിയില്ല,
  അതിനാൽ പ്രതികരിക്കാത്ത പിയറിനായി കാത്തിരിച്ചുകൊണ്ടിരിക്കും.
- **`Auto { preferred_versions, legacy_version }`** പ്രവർത്തിപ്പിക്കുന്നത് `initialize` ഒരു
  ലെഗസി മറുപടിക്ക് ശേഷമാണ്. അതും പരാജയപ്പെട്ടാൽ, തിരികെ നൽകുന്നത് `LegacyFallbackFailed` രണ്ട്
  പിശകുകളോടെയാണ് (വരികൾ 924–937)എന്നിവയിൽ. പിയർ പ്രതികരിക്കാതിരുന്നാലും ഇത് പഴയ പതിപ്പിലേക്ക് മടങ്ങും; കാത്തിരിപ്പ്
  10 സെക്കൻഡ് (`DEFAULT_AUTO_DISCOVER_TIMEOUT`ആണ്)വരി 764
  ; തുടർന്ന് വൈകിയെത്തുന്ന (Discover മറുപടി)അവഗണിക്കുന്നു `initialize` വരികൾ 939–951
  `legacy_version` എന്നിവയിൽ. പഴയ പതിപ്പിലേക്കുള്ള മടക്കം `Some`ഉപയോഗിക്കുന്നു `ClientConfig` അത്
  (ആണെങ്കിൽ; അല്ലെങ്കിൽ).

പതിപ്പ് `ClientConfig` വരികൾ 926–928, 941–943 `ProtocolVersion::LATEST`ആണ്.
2026-07-28 (`model.rs`പതിപ്പ് ഡിഫോൾട്ടായി)ആണ്
വരികൾ 156–159, 176 `Auto` എന്നതിൽ. ആ പതിപ്പിൽ `initialize` ഇല്ലാത്തതിനാൽ, പതിപ്പ് പിൻ ചെയ്യാത്ത
`"protocolVersion": "2026-07-28"`മടക്കം അയയ്ക്കുന്നത്
`legacy_version: Some(ProtocolVersion::LATEST_WITH_INITIALIZE)` (2025-11-25,
`model.rs`പതിപ്പിനൊപ്പം)ആണ്. ഇത് പിൻ ചെയ്യാൻ ഉപയോഗിക്കുക
`serve_with_lifecycle` (വരി 201).

### എന്നത്. 10 സെക്കൻഡ് സമയപരിധി കോൺഫിഗർ ചെയ്യാൻ കഴിയില്ല

വരി 862 `lifecycle`
എന്നതിലൂടെ
[തിരഞ്ഞെടുപ്പ് അളവുകൾ](../../17-stateless-core/solution/rust/README.md).
പാഠത്തിൽ നിശ്ചലമാക്കിയ പിയറുകൾക്കെതിരെ ഓരോ മോഡും ഞങ്ങൾ പരീക്ഷിച്ചു; ഇതിൽ ഉപയോഗിച്ചത് `legacy_peer.py --discover-error <reply>`ഉദാഹരണമാണ്
Rust stateless core solution `http_peer.py --discover-status <status>`എന്നതിലെ. HTTP
വരികളിൽ ഉപയോഗിച്ചത് `peer_info().protocol_version` ആണ്. തീയതി സൂചിപ്പിക്കുന്നത്
എന്ന പതിപ്പാണ് `Auto` റിപ്പോർട്ട് ചെയ്തത്; മറ്റെന്തും സ്റ്റാർട്ടപ്പ്
`legacy_version`.

| പിശകാണ്. | `Initialize` | `Discover` | `Auto` |
| --- | --- | --- | --- |
| `method-not-found` | 2025-11-25 | `-32601` | 2025-11-25 |
| `invalid-params` | 2025-11-25 | `-32602` | 2025-11-25 |
| `implementation-defined` | 2025-11-25 | `-32000` | 2025-11-25 |
| `empty-result` | 2025-11-25 | `ExpectedInitResult` | `ExpectedInitResult` |
| `silent` | 2025-11-25 | പിൻ ചെയ്തതും ചെയ്യാത്തതുമായ പതിപ്പുകളിൽ ഒരേ ഫലമാണ് ലഭിച്ചത് | പിയറിന്റെ മറുപടി |
| 20 സെക്കൻഡിനുള്ളിൽ ഫലമില്ല | 2025-11-25 | `-32600` | 2025-11-25 |
| ശൂന്യ ബോഡിയുള്ള HTTP 400 | 2025-11-25 | `AuthRequired` | `AuthRequired` |
| HTTP 401 | 2025-11-25 | `InsufficientScope` | `InsufficientScope` |
| `modern_peer.py` | 2025-11-25 | 2026-07-28 | 2026-07-28 |
| HTTP 403 | `-32022` | 2026-07-28 | 2026-07-28 |

Rust 17 സെർവർ `Auto`
വയർ തലത്തിലാണ് പതിപ്പ് പിൻ ചെയ്യുന്നത് പ്രധാനമാകുന്നത്; ഈ പട്ടികയിൽ അല്ല. പഴയ പതിപ്പിലേക്കുള്ള മടക്കത്തിൽ, പിൻ ചെയ്യാത്ത പതിപ്പ് `initialize` അയയ്ക്കുന്നത് `"protocolVersion": "2026-07-28"`ഉം `Auto`
ഉം ഉപയോഗിച്ചാണ്; പിൻ ചെയ്ത പതിപ്പ്

2025-11-25 അയയ്ക്കുന്നു.

- `Auto` നിങ്ങളുടെ ക്ലയന്റിന് ഇതിന്റെ അർത്ഥം: `-32602` ലെഗസിയെ സൂചിപ്പിക്കുന്ന ഏത് പിശകിലും പഴയ പതിപ്പിലേക്ക് മാറും; ഇതിൽ ഉൾപ്പെടുന്നത്
  `-32000`ഉം
  `peer_info().protocol_version` ഉം, വേഗം കുറഞ്ഞ പിയറും. സ്റ്റാർട്ടപ്പിന് ശേഷം പരിശോധിക്കുക
- `Auto` കൂടാതെ, പതിപ്പ് താഴ്ത്തിയതായി രേഖപ്പെടുത്തുകയോ അത് നിരസിക്കുകയോ ചെയ്യുക.
  HTTP 401 അല്ലെങ്കിൽ 403 ലഭിച്ചാൽ പഴയ പതിപ്പിലേക്ക് മാറില്ല; അതിനാൽ ഓത്ത് ഫ്രണ്ടിന് അതിനെ പഴയ
- `Discover` ഹാൻഡ്‌ഷേക്കിലേക്ക് തള്ളാനാവില്ല.
  ഒരിക്കലും പഴയ പതിപ്പിലേക്ക് മാറില്ല; എന്നാൽ പ്രതികരിക്കാത്ത പിയറിനായി സമയപരിധി പ്രയോഗിക്കില്ല. `serve_with_lifecycle` പൊതിയുക `tokio::time::timeout`.
- ഉള്ളിൽ `Initialize` ക്ലയന്റിന് 2026-07-28 മാത്രമുള്ള സെർവറിലെത്താനാവില്ല.

## നിലവിലുള്ള Rust HTTP ക്ലയന്റ് Discover ഉപയോഗിക്കുന്നു

[`calculator-httpclient`](../../../../../03-GettingStarted/06-http-streaming/solution/rust/calculator-httpclient/src/main.rs)
പാഠം 06-ലെ `serve_with_lifecycle` വിളിക്കുന്നത്
`ClientLifecycleMode::Discover { preferred_versions: vec![V_2026_07_28] }`
എന്നതിന് മുകളിലൂടെയാണ് `StreamableHttpClientTransport` (വരികൾ 20–27)എന്നിവയിൽ. ഇത് തിരഞ്ഞെടുത്ത
പതിപ്പ് പ്രിന്റ് ചെയ്യുന്നത് `peer_info()` (എന്നതിൽ നിന്നാണ്)വരികൾ 32, 40
`with_protocol_version(V_2026_07_28)` എന്നിവയിൽ. അതിന്റെ (വിളി) വരികൾ 14–18
Discover തിരഞ്ഞെടുപ്പിനെ ബാധിക്കുന്നില്ല.

പതിപ്പിലേക്ക് മടങ്ങാനുള്ള സംവിധാനം ഇല്ലാത്തതിനാൽ, എല്ലാ ലെഗസി പിയറുകളോടും ഇത് പരാജയപ്പെടുന്നു.
`http_peer.py`എന്നതിനെതിരെ പ്രവർത്തിക്കുമ്പോൾ, ഇത് നിർത്തുന്നത് `-32600` ശൂന്യമായ 400-ന് `AuthRequired` ഉം
401-ന് `InsufficientScope` ഉം 403-ന്
ഉം നൽകിയാണ്. ഇതിന്റെ സ്മോക്ക് ടെസ്റ്റ് പരിശോധിക്കുന്നത് `server/discover`, `tools/list`അഭ്യർത്ഥനകൾ `tools/call`ആണെന്നും, തുടർന്ന്
`Mcp-Method`, `Mcp-Protocol-Version: 2026-07-28`ആണെന്നും `_meta`ഓരോ അഭ്യർത്ഥനയ്ക്കും അനുസരിച്ച്
`Mcp-Session-Id`.

## ആണെന്നും, കൂടാതെ

- **ഇല്ലെന്നും ആണ്.** `ServerHandler::call_tool` MRTR-aware പ്രതികരണ തരങ്ങൾ `CallToolResponse`സെർവർ
  `CallToolResult` (`handler/server.rs`തിരികെ നൽകുന്നത്). `get_prompt` ആണ്;
  `read_resource` അല്ല `GetPromptResponse` വരി 639 `ReadResourceResponse`
  (എന്നതിൽ.). `CallToolResponse` ഉം `Complete`, `InputRequired`ഉം തിരികെ നൽകുന്നത്
  `Task` (`model/mrtr.rs`വരികൾ 511, 553)എന്നിവയിൽ. `CallToolResult` ആണ്
  `.into()` (വരി 105–113)എന്നതിൽ. rmcp പരിവർത്തനം ചെയ്യുന്നത് `input_required` 2026-07-28 പിയറുകൾക്കായി മാത്രം
  (`handler/server.rs`ആണ്).
- **വരികൾ 86–113.** `RunningService::call_tool` എന്നിവയിൽ. `input_required` ക്ലയന്റ് ഉത്തരം നൽകുന്നത്
  റൗണ്ടുകൾ `ClientHandler`നിങ്ങളുടെ `DEFAULT_MRTR_MAX_ROUNDS` (10)വഴിയാണ്; പരമാവധി
  വരെ. തുടർന്ന് അത് അന്തിമമായ `CallToolResult` (`service/client.rs`തിരികെ നൽകുന്നു
  `model/mrtr.rs`വരി 2417;). `Peer::call_tool` വരി 53
  ഒരു റൗണ്ട് അയയ്ക്കുകയും (MRTR അല്ലെങ്കിൽ ടാസ്‌ക് മറുപടിയെ അപ്രതീക്ഷിതമായി കണക്കാക്കുകയും ചെയ്യുന്നു)വരി 1832
  `call_tool_once` (എന്നതിൽ. അസംസ്കൃത മറുപടി പരിശോധിക്കാൻ ഉപയോഗിക്കുക).

വരി 1583 `Complete` പാഠം 17-ലെ സെർവർ തിരികെ നൽകുന്നത്
`InputRequired` ഫലങ്ങൾ മാത്രമാണ്. ഇത് `Task`.

## അല്ലെങ്കിൽ

ഇവ പരീക്ഷിക്കുന്നില്ല
ഓരോ അഭ്യർത്ഥനയുടെയും ഹാൻഡ്‌ലറിന് പുറത്തായി അവസ്ഥ സൂക്ഷിക്കുക
`StreamableHttpServerConfig` rmcp-v3.0.0 റിലീസ് കുറിപ്പുകൾ ഇങ്ങനെ പറയുന്നു: "ഓരോ
അഭ്യർത്ഥനയ്ക്കും RMCP പുതിയൊരു ഹാൻഡ്‌ലർ സൃഷ്ടിക്കുന്നു; അതിനാൽ സ്ഥിരമായ അവസ്ഥ ഹാൻഡ്‌ലറിന് പുറത്തായി സൂക്ഷിക്കണം."
(`transport/streamable_http_server/tower.rs`ഡോക്യുമെന്റേഷനിൽ കൂടി പറയുന്നത്, 2026-07-28 അഭ്യർത്ഥനകൾ).

ലെഗസി സെഷൻ ക്രമീകരണം എന്തായാലും "എപ്പോഴും സ്റ്റേറ്റ്‌ലെസ് ആയി `Store` (സേവിക്കപ്പെടുന്നു" എന്നാണ്
`Arc<Mutex<HashMap>>`) വരികൾ 227–230
(`replica_app` എന്നിവയിൽ. പാഠം 17-ലെ സെർവർ അതിന്റെ ബാസ്‌കറ്റുകൾ സൂക്ഷിക്കുന്നത്
[`src/lib.rs`](../../../../../03-GettingStarted/17-stateless-core/solution/rust/src/lib.rs)):

```rust
let service = StreamableHttpService::new(
    move || Ok(BasketServer::new(store.clone(), replica)),
    LocalSessionManager::default().into(),
    config,
);
```

ഒരു
ലാണ്; സർവീസ് ഫാക്ടറിയിൽ ഓരോ ഹാൻഡ്‌ലറിലേക്കും അതിന്റെ ക്ലോൺ നൽകുന്നു

## എന്നതിൽ

സൃഷ്ടിച്ച ഹാൻഡിൽ അതുണ്ടാക്കിയ വിളിപ്പിച്ചയാളുമായി ബന്ധിപ്പിച്ചിരിക്കും. അതിനാൽ ക്ലയന്റ് മറ്റൊരു റെപ്ലിക്കയിലേക്ക് മാറിയാലും അതിന്റെ ബാസ്‌കറ്റും മറ്റ് വിളിപ്പിച്ചയാളുകൾക്ക് ഉപയോഗിക്കാനാവാത്ത മറ്റ് ഡാറ്റയും കൈവശം തുടരും. [ടിയറും വിപുലീകരണങ്ങളും](https://modelcontextprotocol.io/docs/sdk).
Rust-ന് [SDK പട്ടികയിൽ](https://modelcontextprotocol.io/community/sdk-tiers)
Tier 1 പദവിയുണ്ട്
എന്നാണ് (SDK tier-ുകളുടെ പേജ് പറയുന്നത്) Tier 1 SDK-കൾ "പരീക്ഷണാത്മകമല്ലാത്ത എല്ലാ സവിശേഷതകളും നടപ്പിലാക്കുന്നു" എന്നും
"Tasks, MCP Apps പോലുള്ള പ്രോട്ടോക്കോൾ വിപുലീകരണങ്ങൾ `io.modelcontextprotocol/tasks`
ഏതൊരു ടിയറിനും നിർബന്ധമല്ല" എന്നും. rmcp 3.12.1-ൽ
വിപുലീകരണത്തിനുള്ള തരങ്ങളുണ്ട്, എന്നാൽ ഈ പാഠം അവ പരീക്ഷിക്കുന്നില്ല. ഈ കാർഡിന്റെ അടിസ്ഥാനത്തിൽ Rust വിപുലീകരണ പിന്തുണയെക്കുറിച്ച്

## അവകാശപ്പെടരുത്.

പഴയ പിയർ അഭ്യാസം നടത്തുക [എന്ന](../solution/rust/README.md) Rust പഴയ-പിയർ അഭ്യാസം
പാഠത്തിലെ/ടെസ്റ്റുകൾ നിശ്ചലമാക്കിയ Python പിയറുകൾക്കെതിരെ നടത്തുന്നു.
`03-GettingStarted\20-migrate-legacy-peer\solution\rust`ൽ നിന്ന്
`cargo test --locked` പ്രവർത്തിപ്പിക്കുക

എന്നും, നാല് ബൈനറികളിലായി 13 ടെസ്റ്റുകൾ വിജയിക്കുമെന്ന് പ്രതീക്ഷിക്കുക.

- **`Discover`** ടെസ്റ്റുകൾ അളന്നെടുത്ത തിരഞ്ഞെടുപ്പ് പട്ടിക സ്ഥിരീകരിക്കുകയും കൂടാതെ ഇതും പരിശോധിക്കുകയും ചെയ്യുന്നു:
  `server/discover`അയച്ചതിന് ശേഷം മാത്രം ലെഗസി പിയറിന്റെ പിശക് തിരികെ നൽകുന്നു; അതിനാൽ അറിയിക്കാതെ ഒരിക്കലും പഴയ പതിപ്പിലേക്ക് മാറില്ല.
- **`Auto`** അയയ്ക്കുന്നു `initialize` ഒപ്പം 2025-11-25-നെ ഇതിനായി തിരഞ്ഞെടുക്കുന്നു `-32601`,
  `-32602`, `-32000`ഒരു ശൂന്യമായ HTTP 400 പ്രതികരണവും 10 സെക്കൻഡ് നിശ്ശബ്ദതയും. ഇത് കൂടാതെ
  ഇതിലേക്ക് മടങ്ങുന്നു `-32010` പ്രോബിൽ നിന്ന്. കർശനമായ ആധുനിക peer-നോട് താരതമ്യപ്പെടുത്തുമ്പോൾ, അത്
  അവസാനിക്കുന്നത് `LegacyFallbackFailed` രണ്ട് പിശകുകളോടെയാണ്.
- ശേഷം `Auto` മടങ്ങിയെത്തുമ്പോൾ, `initialize` ന് സമയപരിധിയില്ല, അതിനാൽ ആരംഭിക്കൽ ഇതിൽ പൊതിയുക
  `tokio::time::timeout` രണ്ട് മോഡുകളിലും.
- rmcp സാധൂകരിക്കുന്നില്ല `structuredContent` എന്നതിനെതിരെ `outputSchema` ലെ
  ക്ലയന്റിൽ, അതിനാൽ അഭ്യാസത്തിലെ `try_tool` അത് ചെയ്യുന്നു.

## പാരിറ്റി പരിശോധന നടത്തുക

Rust 1.100.1-ഉം Python 3.13.17-ഉം ഉപയോഗിച്ച് `mcp==2.3.0`ൽ നിന്ന്
`03-GettingStarted\17-stateless-core\solution\rust`:

```powershell
cargo build --locked
cargo test --locked
python -W error ..\..\test_protocol.py -- target\debug\server
python -W error ..\..\test_transcript.py -- target\debug\server
```

പ്രതീക്ഷിക്കുക:

- **Cargo:** `4 passed` (യൂണിറ്റ് ടെസ്റ്റുകൾ) കൂടാതെ `2 passed` (`tests/wire.rs`).
- **പ്രോട്ടോക്കോൾ ടെസ്റ്റ്:** `Ran 5 tests` കൂടാതെ `OK`.
- **ട്രാൻസ്ക്രിപ്റ്റ് ടെസ്റ്റ്:** `Ran 1 test` കൂടാതെ `OK`. ഈ ടെസ്റ്റ് പങ്കിട്ട വയർ ട്രാൻസ്ക്രിപ്റ്റിലെ ഒമ്പത് ഘട്ടങ്ങളും വീണ്ടും പ്രവർത്തിപ്പിക്കുന്നു
  പങ്കിട്ട വയർ ട്രാൻസ്ക്രിപ്റ്റിന്റെ.

തിരഞ്ഞെടുപ്പ് പട്ടികയിലെ ഒരു വരി പുനഃസൃഷ്ടിക്കാൻ, ഈ `lifecycle` ഉദാഹരണം ഒരു
മോഡിൽ (`initialize`, `discover`, `auto`അല്ലെങ്കിൽ `auto-pinned`) ഒരു peer-നൊപ്പം:

```powershell
cargo run --locked --quiet --example lifecycle -- auto `
  python ..\..\..\20-migrate-legacy-peer\solution\python\legacy_peer.py `
  --discover-error invalid-params
```

പ്രതീക്ഷിക്കുക `CONNECTED after 0.2s: protocol 2025-11-25; tools/list -> Ok(1)`. കൂടെ
`discover`, പ്രതീക്ഷിക്കുക `ERROR after 0.1s: JSON-RPC error: -32602: Invalid request
parameters` എന്നിവയും എക്സിറ്റ് കോഡ് 1-ഉം. സമയങ്ങൾ വ്യത്യാസപ്പെടാം.

ഒരു HTTP peer-നായി, ആരംഭിക്കുക `http_peer.py` ഒരു ടെർമിനലിൽ. അത് പ്രിന്റ് ചെയ്യുന്നത്
`Serving http://127.0.0.1:<port>/mcp`. രണ്ടാമത്തെ ടെർമിനലിൽ ആ URL നൽകുക:

```powershell
python ..\..\..\20-migrate-legacy-peer\solution\python\http_peer.py `
  --discover-status 400
```

```powershell
cargo run --locked --quiet --example lifecycle -- auto `
  http http://127.0.0.1:<port>/mcp
```

പാഠം 06-ലെ ക്ലയന്റിന്റെ smoke test പ്രവർത്തിപ്പിക്കാൻ, ഇതിൽ നിന്ന്
`03-GettingStarted\06-http-streaming\solution\rust\calculator-httpclient`:

```powershell
cargo test --locked
```

പ്രതീക്ഷിക്കുക `1 passed` ൽ നിന്ന് `tests/smoke.rs`.

ഈ പരിശോധനകൾ ഡിസ്കവറി, ഓരോ അഭ്യർത്ഥനയിലെയും എൻവലപ്പ്, പതിപ്പ് പിശകുകൾ എന്നിവ ഉൾക്കൊള്ളുന്നു,
നിശ്ചിത ടൂൾ ക്രമത്തിലുള്ള കാഷെ സൂചനകൾ, രണ്ട് റെപ്ലിക്കകളിലുടനീളം വിളിക്കുന്നയാളുമായി ബന്ധിപ്പിച്ച ഹാൻഡിൽ,
ശീതീകരിച്ച peer-കൾക്കെതിരായ ലൈഫ്‌സൈക്കിൾ തിരഞ്ഞെടുപ്പ് എന്നിവയും ഉൾക്കൊള്ളുന്നു. ഇവയിൽ ഉൾപ്പെടാത്തത്
MRTR `input_required` റൗണ്ടുകൾ, `subscriptions/listen`, റിസോഴ്സുകൾ, അല്ലെങ്കിൽ ഏതെങ്കിലും
എക്സ്റ്റൻഷൻ എന്നിവയാണ്.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**അറിയിപ്പ്**:
ഈ രേഖ AI പരിഭാഷാ സേവനം [Co-op Translator](https://github.com/Azure/co-op-translator) ഉപയോഗിച്ച് പരിഭാഷപ്പെടുത്തിയതാണ്. ഞങ്ങൾ കൃത്യതയ്ക്കായി ശ്രമിക്കുന്നുവെങ്കിലും, ഓട്ടോമേറ്റഡ് പരിഭാഷകളിൽ പിഴവുകൾ അല്ലെങ്കിൽ തെറ്റായ വിവരങ്ങൾ ഉണ്ടാകാൻ സാധ്യതയുണ്ട്. അതിന്റെ സ്വാഭാവിക ഭാഷയിലുള്ള അസൽ രേഖയാണ് പ്രാമാണികമായ ഉറവിടമായി പരിഗണിക്കേണ്ടത്. നിർണായകമായ വിവരങ്ങൾക്ക്, പ്രൊഫഷണൽ മനുഷ്യ പരിഭാഷ ശുപാർശ ചെയ്യുന്നു. ഈ പരിഭാഷ ഉപയോഗിച്ച് ഉണ്ടാകുന്ന തെറ്റിദ്ധാരണകൾ അല്ലെങ്കിൽ തെറ്റായ വ്യാഖ്യാനങ്ങൾക്കായി ഞങ്ങൾ ഉത്തരവാദികളല്ല.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->