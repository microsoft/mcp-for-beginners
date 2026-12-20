# റസ്റ്റ് മൈഗ്രേഷൻ കാർഡ്

> ഈ പാഠം ലക്ഷ്യമിടുന്നത് [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

2025-11-25 റിവിഷനിൽ നിന്ന് ഒരു റസ്റ്റ് MCP പിയറിനെ മാറ്റാൻ ഈ കാർഡ് ഉപയോഗിക്കുക
ഔദ്യോഗിക SDK ഉപയോഗിച്ച് `rmcp` 3.12.1. ഒരു ക്ലയന്റ് എങ്ങനെ
ഒരു റിവിഷൻ തിരഞ്ഞെടുക്കുന്നു, MRTR-aware പ്രതികരണ തരങ്ങൾ, സെർവർ നില
എവിടെയാണ് നിലനിൽക്കുന്നത് എന്നിവ ഇതിൽ ഉൾപ്പെടുന്നു. വിപുലീകരണ അഭ്യാസങ്ങളൊന്നുമില്ല.

ഉറവിട ലിങ്കുകൾ സൂചിപ്പിക്കുന്നത്
[`rmcp-v3.12.1` ടാഗ്](https://github.com/modelcontextprotocol/rust-sdk/tree/rmcp-v3.12.1/crates/rmcp/src).
പാതകൾ ഇതിനെ അപേക്ഷിച്ചുള്ളതാണ് `crates/rmcp/src`.

## പ്രവേശന പോയിന്റ് തിരഞ്ഞെടുക്കുക

- **ക്ലയന്റ്.** `ServiceExt::serve` പഴയ `initialize`
  ഹാൻഡ്‌ഷേക്ക് (`service/client.rs`, വരി 746). 2026-07-28 ഉപയോഗിക്കാൻ, വിളിക്കുക
  `ClientServiceExt::serve_with_lifecycle` (വരി 768) ഉപയോഗിച്ച്
  `ClientLifecycleMode` (വരികൾ 749–762).
  [rmcp-v3.0.0 റിലീസ് കുറിപ്പുകൾ](https://github.com/modelcontextprotocol/rust-sdk/releases/tag/rmcp-v3.0.0)
  ക്ലയന്റുകൾ ഈ ലൈഫ്‌സൈക്കിളിലേക്ക് "ഓപ്റ്റ് ഇൻ ചെയ്യുന്നത് `serve_with_lifecycle` ഉം
  `ClientLifecycleMode::Discover` അല്ലെങ്കിൽ `Auto`".
- **സെർവർ.** നിങ്ങൾ പിന്തുണയ്ക്കുന്ന പതിപ്പുകൾ ഇതിൽ നിന്ന് തിരികെ നൽകുക
  `ServerHandler::supported_protocol_versions`പട്ടികയിൽ ഒരു പതിപ്പും ഇല്ലെങ്കിൽ
  ഒരു ഹാൻഡ്‌ഷേക്കിനൊപ്പം, rmcp നിരസിക്കുന്നു `initialize` ഇതിനെ `-32022`
  (`service/server.rs`, `negotiate_protocol_version`, വരികൾ 478–505).
  HTTP-യിൽ, ഉപയോഗിക്കുക `StreamableHttpServerConfig::with_legacy_session_mode(false)`
  (ഇതിൽ നിന്ന് പുനർനാമകരണം ചെയ്തത് `with_stateful_mode` ഇൽ
  [#999](https://github.com/modelcontextprotocol/rust-sdk/pull/999)).

## Discover-ഉം Auto-യും ഒരു റിവിഷൻ എങ്ങനെ തിരഞ്ഞെടുക്കുന്നു

രണ്ട് മോഡുകളും ആദ്യം അയയ്ക്കുന്നത് `server/discover` ഇതിലൂടെ `discover_startup`
(`service/client.rs`, വരികൾ 1070–1190):

- അഭ്യർത്ഥനയിലെ `_meta` ഇതിലെ ഓരോ എൻട്രിയുടെയും പേര് നൽകുന്നു `preferred_versions` ക്രമമായി.
  ഇതിലെ പതിപ്പ് `ClientConfig::with_protocol_version` ഇവിടെ ഉപയോഗിക്കുന്നില്ല.
- ഒരു `DiscoverResult`ൽ, rmcp സെർവർ പട്ടികപ്പെടുത്തുന്ന ആദ്യ മുൻഗണനാ പതിപ്പ് തിരഞ്ഞെടുക്കുന്നു
  സെർവർ (`select_protocol_version`, വരി 326). ഒന്നും പൊരുത്തപ്പെടുന്നില്ലെങ്കിൽ, അത്
  തിരികെ നൽകുന്നു `NoCompatibleProtocolVersion` (വരി 1126). ശൂന്യമായ
  `preferred_versions` തിരികെ നൽകുന്നു `NoPreferredProtocolVersion` (വരി 1083).
- ൽ `-32022`ൽ, പിശകിന്റെ
  `data.supported` പട്ടികയിലെ അടുത്ത മുൻഗണനാ പതിപ്പിൽ വീണ്ടും ശ്രമിക്കുന്നു, അല്ലെങ്കിൽ തിരികെ നൽകുന്നു `NoCompatibleProtocolVersion`
  (വരി 1169).
- ഒരു `DiscoverResult`അല്ലാത്ത വിജയപ്രതികരണം, ഉദാഹരണത്തിന് `{}`, തിരികെ നൽകുന്നു
  `ExpectedInitResult` (വരി 1143). ഒരു മോഡും ഫാൾബാക്ക് ചെയ്യുന്നില്ല.
- മറ്റേതെങ്കിലും ബന്ധപ്പെടുത്തിയ JSON-RPC പിശക് പിയർ ലെഗസി ആണെന്ന് സൂചിപ്പിക്കുന്നു (വരി 1187),
  ഒഴികെ `-32021` കൂടാതെ `-32020`, ഇവ ആധുനിക നിരാകരണങ്ങളാണ്
  (`is_modern_rejection_code`, വരി 973). ട്രാൻസ്‌പോർട്ട് പിശകുകൾ തിരികെ നൽകുന്നു; അവയെ
  ലെഗസി ആയി കണക്കാക്കുന്നില്ല.
- Streamable HTTP-യിൽ, ഇതിനുള്ള 4xx മറുപടി `server/discover` ബന്ധപ്പെടുത്തിയ
  JSON-RPC പിശകായി മാറുന്നു. rmcp സെർവറിന്റെ സ്വന്തം പിശക് നിലനിർത്തുന്നു, അല്ലെങ്കിൽ ശൂന്യമായോ പ്ലെയിൻ-ടെക്സ്റ്റായോ ഉള്ള ബോഡിക്ക് `-32600`
  സൃഷ്ടിക്കുന്നു. 401-ഉം 403-ഉം ട്രാൻസ്‌പോർട്ട് പിശകുകളായി തന്നെ തുടരുന്നു
  (`transport/streamable_http_client.rs`, `legacy_discover_response`,
  വരികൾ 412–454).

അടുത്തതായി സംഭവിക്കുന്ന കാര്യത്തിൽ മാത്രമാണ് മോഡുകൾ തമ്മിലുള്ള വ്യത്യാസം (`service/client.rs`,
വരികൾ 886–964):

- **`Initialize`** ഒരിക്കലും അയയ്ക്കുന്നില്ല `server/discover`. ഇത് `initialize`
  ഹാൻഡ്‌ഷേക്ക് പ്രവർത്തിപ്പിക്കുന്നത് `ClientConfig` പതിപ്പിലാണ്.
- **`Discover { preferred_versions }`** ലെഗസി പിയറിന്റെ പിശക് തിരികെ നൽകുന്നു:
  "Discover മോഡ് ഫാൾബാക്ക് ചെയ്യുന്നില്ല" (വരി 902). ഇതിന് ബിൽറ്റ്-ഇൻ ടൈംഔട്ടില്ല,
  അതിനാൽ പ്രതികരിക്കാത്ത പിയറിനായി കാത്തിരിച്ചുകൊണ്ടിരിക്കും.
- **`Auto { preferred_versions, legacy_version }`** പ്രവർത്തിപ്പിക്കുന്നു `initialize` ഒരു
  ലെഗസി മറുപടിക്കുശേഷം. അതും പരാജയപ്പെട്ടാൽ, ഇത് തിരികെ നൽകുന്നത് `LegacyFallbackFailed` രണ്ട്
  പിശകുകളും (വരികൾ 924–937)പിയർ മറുപടി നൽകാതിരുന്നാലും ഇത് ഫാൾബാക്ക് ചെയ്യും
  10 സെക്കൻഡിനുള്ളിൽ (`DEFAULT_AUTO_DISCOVER_TIMEOUT`, വരി 764), തുടർന്ന് അവഗണിക്കുന്നു
  വൈകിയ Discover മറുപടി (വരികൾ 939–951). ഫാൾബാക്ക് `initialize` ഉപയോഗിക്കുന്നത്
  `legacy_version` ആണെങ്കിൽ `Some`, അല്ലെങ്കിൽ `ClientConfig` പതിപ്പ്
  (വരികൾ 926–928, 941–943).

ഈ `ClientConfig` പതിപ്പിന്റെ ഡിഫോൾട്ട് `ProtocolVersion::LATEST`3.12.1
2026-07-28 (`model.rs`, വരികൾ 156–159, 176). ആ റിവിഷനിൽ
ഹാൻഡ്‌ഷേക്ക് ഇല്ലാത്തതിനാൽ, പിൻ ചെയ്യാത്ത `Auto` ഫാൾബാക്ക് അയയ്ക്കുന്നത് `initialize` ഉപയോഗിച്ചാണ്
`"protocolVersion": "2026-07-28"`ഇത് പിൻ ചെയ്യുക
`legacy_version: Some(ProtocolVersion::LATEST_WITH_INITIALIZE)` (2025-11-25,
`model.rs`, വരി 201). 10 സെക്കൻഡ് ടൈംഔട്ട് ഇതിലൂടെ കോൺഫിഗർ ചെയ്യാനാവില്ല
`serve_with_lifecycle` (വരി 862).

### തിരഞ്ഞെടുപ്പ് അളന്നുനോക്കിയത്

പാഠത്തിലെ ഫ്രീസ് ചെയ്ത പിയറുകൾക്കെതിരെ എല്ലാ മോഡുകളും ഞങ്ങൾ പ്രവർത്തിപ്പിച്ചു; ഉപയോഗിച്ചത് `lifecycle`
ഉദാഹരണമാണ്
[റസ്റ്റ് സ്റ്റേറ്റ്ലെസ് കോർ പരിഹാരം](../../17-stateless-core/solution/rust/README.md).
ആദ്യത്തെ അഞ്ച് വരികൾ ഉപയോഗിക്കുന്നത് `legacy_peer.py --discover-error <reply>`HTTP
വരികൾ ഉപയോഗിക്കുന്നത് `http_peer.py --discover-status <status>`ഒരു തീയതി എന്നത്
റിപ്പോർട്ട് ചെയ്ത റിവിഷനാണ്; മറ്റെന്തും സ്റ്റാർട്ടപ്പ് `peer_info().protocol_version` പിശകാണ്.
പിന്നീട് `Auto` പിൻ ചെയ്താലും ഇല്ലെങ്കിലും ഒരേ ഫലം നൽകി
`legacy_version`.

| പിയറിന്റെ മറുപടി | `Initialize` | `Discover` | `Auto` |
| --- | --- | --- | --- |
| `method-not-found` | 2025-11-25 | `-32601` | 2025-11-25 |
| `invalid-params` | 2025-11-25 | `-32602` | 2025-11-25 |
| `implementation-defined` | 2025-11-25 | `-32000` | 2025-11-25 |
| `empty-result` | 2025-11-25 | `ExpectedInitResult` | `ExpectedInitResult` |
| `silent` | 2025-11-25 | 20 സെക്കൻഡിനുശേഷവും ഫലമില്ല | 10 സെക്കൻഡിനുശേഷം 2025-11-25 |
| HTTP 400, ശൂന്യമായ ബോഡി | 2025-11-25 | `-32600` | 2025-11-25 |
| HTTP 401 | 2025-11-25 | `AuthRequired` | `AuthRequired` |
| HTTP 403 | 2025-11-25 | `InsufficientScope` | `InsufficientScope` |
| `modern_peer.py` | 2025-11-25 | 2026-07-28 | 2026-07-28 |
| റസ്റ്റ് 17 സെർവർ | `-32022` | 2026-07-28 | 2026-07-28 |

പിൻ ചെയ്യുന്നത് വയറിൽ അയയ്ക്കുന്ന കാര്യത്തിലാണ് പ്രധാനം; ഈ പട്ടികയിൽ അല്ല. ഫാൾബാക്കിൽ, പിൻ ചെയ്യാത്തത് `Auto`
അയയ്ക്കുന്നത് `initialize` ഉപയോഗിച്ചാണ് `"protocolVersion": "2026-07-28"`, പിൻ ചെയ്തതാകട്ടെ `Auto`
2025-11-25 അയയ്ക്കുന്നു.

നിങ്ങളുടെ ക്ലയന്റിന് ഇതിന്റെ അർത്ഥം:

- `Auto` ലെഗസി പോലുള്ള ഏത് പിശകിലും ഡൗൺഗ്രേഡ് ചെയ്യുന്നു; അതിൽ ഉൾപ്പെടുന്നത് `-32602` ഉം
  `-32000`ഉം, മന്ദഗതിയിലുള്ള പിയറിലും. സ്റ്റാർട്ടപ്പിനുശേഷം പരിശോധിക്കുക
  `peer_info().protocol_version` കൂടാതെ ഡൗൺഗ്രേഡ് രേഖപ്പെടുത്തുകയോ നിരസിക്കുകയോ ചെയ്യുക.
- `Auto` HTTP 401 അല്ലെങ്കിൽ 403-ൽ ഡൗൺഗ്രേഡ് ചെയ്യുന്നില്ല; അതിനാൽ ഒരു ഓത്ത് ഫ്രണ്ട് ഇതിനെ നിർബന്ധിച്ച്
  ലെഗസി ഹാൻഡ്‌ഷേക്കിലേക്ക് മാറ്റാനാവില്ല.
- `Discover` ഒരിക്കലും ഡൗൺഗ്രേഡ് ചെയ്യുന്നില്ല; പക്ഷേ പ്രതികരിക്കാത്ത പിയറിൽ ടൈംഔട്ട് ഉണ്ടാകില്ല.
  ഇതിനെ പൊതിയുക `serve_with_lifecycle` ൽ `tokio::time::timeout`.
- ഒരു `Initialize` ക്ലയന്റിന് 2026-07-28 മാത്രം പിന്തുണയ്ക്കുന്ന സെർവറിലെത്താനാവില്ല.

## നിലവിലുള്ള റസ്റ്റ് HTTP ക്ലയന്റ് Discover ഉപയോഗിക്കുന്നു

[`calculator-httpclient`](../../../../../03-GettingStarted/06-http-streaming/solution/rust/calculator-httpclient/src/main.rs)
പാഠം 06-ൽ വിളിക്കുന്നത് `serve_with_lifecycle` ഉപയോഗിച്ചാണ്
`ClientLifecycleMode::Discover { preferred_versions: vec![V_2026_07_28] }`
വഴി `StreamableHttpClientTransport` (വരികൾ 20–27). ഇത് തിരഞ്ഞെടുത്ത
റിവിഷൻ പ്രിന്റ് ചെയ്യുന്നത് `peer_info()` (വരികൾ 32, 40)ൽ നിന്നാണ്.
`with_protocol_version(V_2026_07_28)` ന്റെ കോൾ (വരികൾ 14–18) Discover തിരഞ്ഞെടുപ്പിനെ ബാധിക്കുന്നില്ല
.

ഇതിന് ഫാൾബാക്കില്ലാത്തതിനാൽ, എല്ലാ ലെഗസി പിയറുകളോടും ഇത് പരാജയപ്പെടുന്നു. ഇതിനെതിരെ
`http_peer.py`ൽ, ഇത് പുറത്തുകടക്കുന്നത് `-32600` ശൂന്യമായ 400-ന് `AuthRequired` ഉം
401-ന്, `InsufficientScope` 403-ന്. ഇതിന്റെ സ്മോക്ക് ടെസ്റ്റ് പരിശോധിക്കുന്നത്
അഭ്യർത്ഥനകൾ `server/discover`, `tools/list`ആണെന്നും, തുടർന്ന് `tools/call`എന്നും
`Mcp-Method`, `Mcp-Protocol-Version: 2026-07-28`ഓരോ അഭ്യർത്ഥനയ്ക്കും `_meta`എന്നും, കൂടാതെ
`Mcp-Session-Id`.

## MRTR-aware പ്രതികരണ തരങ്ങൾ

- **സെർവർ.** `ServerHandler::call_tool` തിരികെ നൽകുന്നത് `CallToolResponse`അല്ല;
  `CallToolResult` (`handler/server.rs`വരി 639). `get_prompt` ഉം
  `read_resource` തിരികെ നൽകുന്നത് `GetPromptResponse` ഉം `ReadResourceResponse`
  (വരികൾ 511, 553). `CallToolResponse` ആണ് `Complete`, `InputRequired`, അല്ലെങ്കിൽ
  `Task` (`model/mrtr.rs`, വരികൾ 105–113), കൂടാതെ `CallToolResult` ഉപയോഗിച്ച് പരിവർത്തനം ചെയ്യുന്നു
  `.into()` (വരി 115). rmcp അയയ്ക്കുന്നത് `input_required` 2026-07-28 പിയറുകൾക്ക് മാത്രം
  (`handler/server.rs`, വരികൾ 86–113).
- **ക്ലയന്റ്.** `RunningService::call_tool` മറുപടി നൽകുന്നത് `input_required` റൗണ്ടുകൾക്ക്
  നിങ്ങളുടെ `ClientHandler`വഴിയാണ്, പരമാവധി `DEFAULT_MRTR_MAX_ROUNDS` (10), കൂടാതെ
  അവസാനത്തെ `CallToolResult` (`service/client.rs`തിരികെ നൽകുന്നു; വരി 2417;
  `model/mrtr.rs`, വരി 53). `Peer::call_tool` ഒരു റൗണ്ട് അയയ്ക്കുകയും
  MRTR അല്ലെങ്കിൽ ടാസ്‌ക് മറുപടിയെ അപ്രതീക്ഷിതമായി കണക്കാക്കുകയും ചെയ്യുന്നു (വരി 1832). അസംസ്കൃത മറുപടി പരിശോധിക്കാൻ, ഉപയോഗിക്കുക
  `call_tool_once` (വരി 1583).

പാഠം 17-ലെ സെർവർ തിരികെ നൽകുന്നത് `Complete` ഫലങ്ങൾ മാത്രം. ഇത് പരീക്ഷിക്കുന്നില്ല
`InputRequired` അല്ലെങ്കിൽ `Task`.

## ഓരോ അഭ്യർത്ഥന ഹാൻഡ്‌ലറിനും പുറത്തായി നില സൂക്ഷിക്കുക

rmcp-v3.0.0 റിലീസ് കുറിപ്പുകൾ പറയുന്നത്: "ഓരോ
അഭ്യർത്ഥനയ്ക്കും RMCP പുതിയൊരു ഹാൻഡ്‌ലർ സൃഷ്ടിക്കുന്നു; അതിനാൽ സ്ഥിരമായ നില ഹാൻഡ്‌ലറിന് പുറത്തായിരിക്കണം."
`StreamableHttpServerConfig` ഡോക്യുമെന്റേഷനിൽ കൂട്ടിച്ചേർക്കുന്നത്, 2026-07-28-ലെ അഭ്യർത്ഥനകൾ "എപ്പോഴും
സ്റ്റേറ്റ്ലെസ് രീതിയിലാണ് കൈകാര്യം ചെയ്യുന്നത്"; ലെഗസി സെഷൻ ക്രമീകരണം എന്തായാലും
(`transport/streamable_http_server/tower.rs`, വരികൾ 227–230).

പാഠം 17-ലെ സെർവർ അതിന്റെ ബാസ്‌ക്കറ്റുകൾ സൂക്ഷിക്കുന്നത് ഒരു `Store` (യിൽ
`Arc<Mutex<HashMap>>`) ആണ്; സർവീസ് ഫാക്ടറിയിൽ ഓരോ ഹാൻഡ്‌ലറിലേക്കും അതിന്റെ പകർപ്പ് നൽകുന്നു
(`replica_app` ൽ
[`src/lib.rs`](../../../../../03-GettingStarted/17-stateless-core/solution/rust/src/lib.rs)):

```rust
let service = StreamableHttpService::new(
    move || Ok(BasketServer::new(store.clone(), replica)),
    LocalSessionManager::default().into(),
    config,
);
```

ഓരോ ഹാൻഡിലും അത് സൃഷ്ടിച്ച കോളറുമായി ബന്ധിപ്പിച്ചിരിക്കുന്നു; അതിനാൽ റെപ്ലിക്കകൾക്കിടയിൽ മാറുന്ന ക്ലയന്റിന് ബാസ്‌ക്കറ്റും നിലനിർത്താം, മറ്റ് കോളർമാർക്ക് അത് ഉപയോഗിക്കാനുമാവില്ല.
മറ്റ് കോളർമാർക്ക് അത് ഉപയോഗിക്കാനുമാവില്ല.

## ടിയറും വിപുലീകരണങ്ങളും

റസ്റ്റ് Tier 1 ആണ് [SDK പട്ടികയിൽ](https://modelcontextprotocol.io/docs/sdk).
ൽ [SDK ടിയറുകളുടെ പേജ്](https://modelcontextprotocol.io/community/sdk-tiers)
പറയുന്നത് Tier 1 SDK-കൾ "പരീക്ഷണാത്മകമല്ലാത്ത എല്ലാ സവിശേഷതകളും നടപ്പാക്കുന്നു" എന്നും
"പ്രോട്ടോക്കോൾ വിപുലീകരണങ്ങൾ (Tasks, MCP Apps എന്നിവ പോലുള്ളവ) ഏതെങ്കിലും
ടിയറിനും നിർബന്ധമല്ല" എന്നുമാണ്. rmcp 3.12.1-ൽ `io.modelcontextprotocol/tasks`
വിപുലീകരണത്തിനുള്ള തരങ്ങളുണ്ട്; എന്നാൽ ഈ പാഠം അവ പരീക്ഷിക്കുന്നില്ല. ഈ കാർഡിൽ നിന്ന് റസ്റ്റ് വിപുലീകരണ
പിന്തുണയുണ്ടെന്ന് അവകാശപ്പെടരുത്.

## പഴയ പിയർ അഭ്യാസം നടത്തുക

ൽ [റസ്റ്റ് പഴയ-പിയർ അഭ്യാസം](../solution/rust/README.md) പാഠത്തിലെ
പഴയ പിയർ/ഫ്രീസ് ചെയ്ത പൈത്തൺ പിയറുകൾക്കെതിരെ ആധുനിക പിയർ ടെസ്റ്റുകൾ പ്രവർത്തിപ്പിക്കുന്നു. ഇതിൽ നിന്ന്
`03-GettingStarted\20-migrate-legacy-peer\solution\rust`ൽ, പ്രവർത്തിപ്പിക്കുക
`cargo test --locked` ; നാല് ബൈനറികളിലായി 13 ടെസ്റ്റുകൾ വിജയിക്കുമെന്ന് പ്രതീക്ഷിക്കുക.

അളന്നെടുത്ത തിരഞ്ഞെടുപ്പ് പട്ടിക ശരിയാണെന്ന് ടെസ്റ്റുകൾ സ്ഥിരീകരിക്കുകയും കൂടാതെ ഇത് ചേർക്കുകയും ചെയ്യുന്നു:

- **`Discover`** ലെഗസി പിയറിന്റെ പിശക് തിരികെ നൽകുന്നത്, ഇത് മാത്രം അയച്ചശേഷമാണ്
  `server/discover`, അതിനാൽ ഇത് ഒരിക്കലും നിശ്ശബ്ദമായി ഡൗൺഗ്രേഡ് ചെയ്യുന്നില്ല.
- **`Auto`** അയയ്ക്കുകയും `initialize` കൂടാതെ 2025-11-25 തിരഞ്ഞെടുക്കുകയും ചെയ്യുന്നു `-32601`,
  `-32602`, `-32000`, ശൂന്യമായ HTTP 400 പ്രതികരണവും 10 സെക്കൻഡ് മൗനവും. ഇത് കൂടാതെ
  ഇതിൽ നിന്ന് fallback ചെയ്യുന്നു `-32010` പ്രോബിൽ നിന്ന്. കർശനമായ ഒരു ആധുനിക peer-നെ നേരിടുമ്പോൾ, അത്
  ഇതിൽ അവസാനിക്കുന്നു `LegacyFallbackFailed` രണ്ട് പിശകുകളോടെയും.
- ശേഷം `Auto` fallback ചെയ്താൽ, `initialize` ടൈംഔട്ട് ഇല്ല; അതിനാൽ startup ഇതിൽ പൊതിയുക
  `tokio::time::timeout` രണ്ട് മോഡുകളിലും.
- rmcp സാധുത പരിശോധിക്കുന്നില്ല `structuredContent` ഇതിനെതിരെ `outputSchema` ക്ലയന്റിലെ
  client-നെ; അതിനാൽ ഈ അഭ്യാസത്തിന്റെ `try_tool` അത് ചെയ്യുന്നു.

## സമാനതാ പരിശോധന നടത്തുക

Rust 1.100.1-ഉം Python 3.13.17-ഉം ഉപയോഗിക്കുക `mcp==2.3.0`. ഇതിൽ നിന്ന്
`03-GettingStarted\17-stateless-core\solution\rust`:

```powershell
cargo build --locked
cargo test --locked
python -W error ..\..\test_protocol.py -- target\debug\server
python -W error ..\..\test_transcript.py -- target\debug\server
```

പ്രതീക്ഷിക്കുക:

- **Cargo:** `4 passed` (യൂണിറ്റ് പരിശോധനകൾ) കൂടാതെ `2 passed` (`tests/wire.rs`).
- **പ്രോട്ടോക്കോൾ പരിശോധന:** `Ran 5 tests` കൂടാതെ `OK`.
- **ട്രാൻസ്ക്രിപ്റ്റ് പരിശോധന:** `Ran 1 test` കൂടാതെ `OK`. ഈ പരിശോധന പങ്കിട്ട വയർ ട്രാൻസ്ക്രിപ്റ്റിലെ ഒൻപത് ഘട്ടങ്ങളും വീണ്ടും നടപ്പിലാക്കുന്നു
  .

തിരഞ്ഞെടുപ്പ് പട്ടികയിലെ ഒരു വരി വീണ്ടും സൃഷ്ടിക്കാൻ, ഇത് പ്രവർത്തിപ്പിക്കുക `lifecycle` ഒരു
മോഡ് (`initialize`, `discover`, `auto`, അല്ലെങ്കിൽ `auto-pinned`) ഒരു peer-നോടൊപ്പം:

```powershell
cargo run --locked --quiet --example lifecycle -- auto `
  python ..\..\..\20-migrate-legacy-peer\solution\python\legacy_peer.py `
  --discover-error invalid-params
```

പ്രതീക്ഷിക്കുക `CONNECTED after 0.2s: protocol 2025-11-25; tools/list -> Ok(1)`. ഇതോടെ
`discover`, പ്രതീക്ഷിക്കുക `ERROR after 0.1s: JSON-RPC error: -32602: Invalid request
parameters` കൂടാതെ എക്സിറ്റ് കോഡ് 1. സമയദൈർഘ്യങ്ങൾ വ്യത്യാസപ്പെടാം.

ഒരു HTTP peer-നായി, ആരംഭിക്കുക `http_peer.py` ഒരു ടെർമിനലിൽ. അത് പ്രിന്റ് ചെയ്യുന്നത്
`Serving http://127.0.0.1:<port>/mcp`. രണ്ടാമത്തെ ടെർമിനലിൽ, ആ URL നൽകുക:

```powershell
python ..\..\..\20-migrate-legacy-peer\solution\python\http_peer.py `
  --discover-status 400
```

```powershell
cargo run --locked --quiet --example lifecycle -- auto `
  http http://127.0.0.1:<port>/mcp
```

lesson 06 ക്ലയന്റിന്റെ smoke test പ്രവർത്തിപ്പിക്കാൻ, ഇതിൽ നിന്ന്
`03-GettingStarted\06-http-streaming\solution\rust\calculator-httpclient`:

```powershell
cargo test --locked
```

പ്രതീക്ഷിക്കുക `1 passed` ഇതിൽ നിന്ന് `tests/smoke.rs`.

ഈ പരിശോധനകൾ discovery, ഓരോ അഭ്യർത്ഥനയിലുമുള്ള envelope-ഉം version പിശകുകളും,
സ്ഥിരമായ tool ക്രമത്തിലുള്ള cache സൂചനകളും, രണ്ട് replica-കളിലുടനീളം വിളിക്കുന്നയാളുമായി ബന്ധിപ്പിച്ചിരിക്കുന്ന handle-ഉം, മരവിപ്പിച്ച peer-കൾക്കെതിരായ lifecycle തിരഞ്ഞെടുപ്പും ഉൾക്കൊള്ളുന്നു. ഇവ ഉൾക്കൊള്ളാത്തത്
ഇവയാണ്
MRTR `input_required` റൗണ്ടുകൾ, `subscriptions/listen`, റിസോഴ്‌സുകൾ, അല്ലെങ്കിൽ ഏതെങ്കിലും
വിപുലീകരണം.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**അറിയിപ്പ്**:
ഈ രേഖ AI പരിഭാഷാ സേവനം [Co-op Translator](https://github.com/Azure/co-op-translator) ഉപയോഗിച്ച് പരിഭാഷപ്പെടുത്തിയതാണ്. ഞങ്ങൾ കൃത്യതയ്ക്കായി ശ്രമിക്കുന്നുവെങ്കിലും, ഓട്ടോമേറ്റഡ് പരിഭാഷകളിൽ പിഴവുകൾ അല്ലെങ്കിൽ തെറ്റായ വിവരങ്ങൾ ഉണ്ടാകാൻ സാധ്യതയുണ്ട്. അതിന്റെ സ്വാഭാവിക ഭാഷയിലുള്ള അസൽ രേഖയാണ് പ്രാമാണികമായ ഉറവിടമായി പരിഗണിക്കേണ്ടത്. നിർണായകമായ വിവരങ്ങൾക്ക്, പ്രൊഫഷണൽ മനുഷ്യ പരിഭാഷ ശുപാർശ ചെയ്യുന്നു. ഈ പരിഭാഷ ഉപയോഗിച്ച് ഉണ്ടാകുന്ന തെറ്റിദ്ധാരണകൾ അല്ലെങ്കിൽ തെറ്റായ വ്യാഖ്യാനങ്ങൾക്കായി ഞങ്ങൾ ഉത്തരവാദികളല്ല.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->