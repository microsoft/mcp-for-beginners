# Rust మైగ్రేషన్ కార్డ్

> ఈ పాఠం లక్ష్యంగా పెట్టుకున్నది [MCP స్పెసిఫికేషన్ 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

ఈ కార్డుతో 2025-11-25 రివిజన్‌లోని Rust MCP పీర్‌ను
అధికారిక SDKతో 2026-07-28కి మార్చండి, `rmcp` client ఎలా
రివిజన్‌ను ఎంచుకుంటుంది, MRTR-aware response types ఏమిటి, అలాగే server state
ఎక్కడ ఉంటుందో వివరిస్తుంది. ఇందులో extension వ్యాయామాలు లేవు.

మూల లింకులు ఈ
[`rmcp-v3.12.1` tag](https://github.com/modelcontextprotocol/rust-sdk/tree/rmcp-v3.12.1/crates/rmcp/src).
లోని మార్గాలకు సంబంధించి ఉంటాయి `crates/rmcp/src`.

## ప్రవేశ మార్గాన్ని ఎంచుకోండి

- **Client.** `ServiceExt::serve` ఇప్పటికీ పాత `initialize`
  handshake (`service/client.rs`, పంక్తి 746). 2026-07-28తో మాట్లాడటానికి, కాల్ చేయండి
  `ClientServiceExt::serve_with_lifecycle` (పంక్తి 768) తో
  `ClientLifecycleMode` (పంక్తులు 749–762).
  [rmcp-v3.0.0 విడుదల గమనికలు](https://github.com/modelcontextprotocol/rust-sdk/releases/tag/rmcp-v3.0.0)
  ఈ lifecycleలో చేరడానికి clients వీటిని ఉపయోగిస్తాయని చెబుతున్నాయి: `serve_with_lifecycle` మరియు
  `ClientLifecycleMode::Discover` లేదా `Auto`".
- **Server.** మీరు మద్దతిచ్చే versionsను ఇక్కడి నుంచి తిరిగి ఇవ్వండి
  `ServerHandler::supported_protocol_versions`. జాబితాలో ఏ version లేకపోతే
  handshakeతో, rmcp తిరస్కరిస్తుంది `initialize` దీనిని `-32022`
  (`service/server.rs`, `negotiate_protocol_version`, పంక్తులు 478–505).
  HTTPలో, ఉపయోగించండి `StreamableHttpServerConfig::with_legacy_session_mode(false)`
  (దీని నుంచి పేరు మార్చబడింది `with_stateful_mode` లో
  [#999](https://github.com/modelcontextprotocol/rust-sdk/pull/999)).

## Discover మరియు Auto రివిజన్‌ను ఎలా ఎంచుకుంటాయి

రెండు modes మొదట `server/discover` ద్వారా పంపుతాయి `discover_startup`
(`service/client.rs`, పంక్తులు 1070–1190):

- అభ్యర్థనలోని `_meta` లోని ప్రతి entryకి పేరు పెడుతుంది `preferred_versions` తర్వాతి వరుసగా.
  లోని version `ClientConfig::with_protocol_version` ఇక్కడ ఉపయోగించబడదు.
- ఒక `DiscoverResult`పై, rmcp మొదటి ప్రాధాన్య versionను ఎంచుకుంటుంది, దాన్ని
  server జాబితా చేస్తుంది (`select_protocol_version`, పంక్తి 326). ఏవీ సరిపోకపోతే, అది
  తిరిగి ఇస్తుంది `NoCompatibleProtocolVersion` (పంక్తి 1126). ఖాళీ
  `preferred_versions` తిరిగి ఇస్తుంది `NoPreferredProtocolVersion` (పంక్తి 1083).
- పై `-32022`లో, rmcp తదుపరి ప్రాధాన్య versionతో మళ్లీ ప్రయత్నిస్తుంది, దానిని error
  `data.supported` జాబితా చేస్తుంది, లేదా తిరిగి ఇస్తుంది `NoCompatibleProtocolVersion`
  (పంక్తి 1169).
- ఇది `DiscoverResult`కాని ఏదైనా విజయం, ఉదాహరణకు `{}`, తిరిగి ఇస్తుంది
  `ExpectedInitResult` (పంక్తి 1143). ఏ mode కూడా fallback చేయదు.
- మిగతా ఏదైనా సంబంధిత JSON-RPC error, పీర్‌ను legacyగా గుర్తిస్తుంది (పంక్తి 1187),
  మినహా `-32021` మరియు `-32020`, ఇవి ఆధునిక తిరస్కరణలు
  (`is_modern_rejection_code`, పంక్తి 973). Transport errors తిరిగి ఇవ్వబడతాయి; వాటిని
  legacyగా పరిగణించరు.
- Streamable HTTPలో, దీనికి వచ్చే 4xx ప్రత్యుత్తరం `server/discover` సంబంధిత
  JSON-RPC errorగా మారుతుంది. rmcp server ఇచ్చిన errorనే ఉంచుతుంది, లేదా ఖాళీ లేదా సాధారణ-టెక్స్ట్ bodyకి `-32600`
  ను సృష్టిస్తుంది. 401, 403 మాత్రం transport errorsగానే ఉంటాయి
  (`transport/streamable_http_client.rs`, `legacy_discover_response`,
  పంక్తులు 412–454).

తర్వాత ఏమి జరుగుతుందనే విషయంలోనే modes మధ్య తేడా ఉంటుంది (`service/client.rs`,
పంక్తులు 886–964):

- **`Initialize`** ఎప్పుడూ పంపదు `server/discover`. ఇది `initialize`
  తో handshakeను అమలు చేస్తుంది `ClientConfig` version.
- **`Discover { preferred_versions }`** legacy peer ఇచ్చిన errorను తిరిగి ఇస్తుంది:
  "Discover mode fallback చేయదు" (పంక్తి 902). దీనిలో అంతర్నిర్మిత timeout లేదు,
  కాబట్టి నిశ్శబ్ద peer నుంచి స్పందన కోసం వేచి ఉంటుంది.
- **`Auto { preferred_versions, legacy_version }`** అమలు చేస్తుంది `initialize` legacy ప్రత్యుత్తరం తర్వాత.
  అది విఫలమైతే, ఇది తిరిగి ఇస్తుంది `LegacyFallbackFailed` రెండు
  errorsతో (పంక్తులు 924–937). peer స్పందించకపోతే కూడా ఇది fallback చేస్తుంది
  10 సెకన్లలోపు (`DEFAULT_AUTO_DISCOVER_TIMEOUT`, పంక్తి 764), ఆపై ఆలస్యంగా వచ్చిన
  Discover ప్రత్యుత్తరాన్ని పట్టించుకోదు (పంక్తులు 939–951). fallback `initialize` ఉపయోగిస్తుంది
  `legacy_version` అది `Some`అయితే; లేకపోతే `ClientConfig` versionను
  (పంక్తులు 926–928 మరియు 941–943).

ఈ `ClientConfig` version డిఫాల్ట్‌గా `ProtocolVersion::LATEST`గా ఉంటుంది, అది
2026-07-28 (`model.rs`, పంక్తులు 156–159 మరియు 176). ఆ రివిజన్‌లో
handshake లేదు, కాబట్టి pin చేయని `Auto` fallback పంపుతుంది `initialize` తో
`"protocolVersion": "2026-07-28"`దీంతో pin చేయండి
`legacy_version: Some(ProtocolVersion::LATEST_WITH_INITIALIZE)` (2025-11-25,
`model.rs`, పంక్తి 201). 10-సెకన్ల timeoutను దీని ద్వారా కాన్ఫిగర్ చేయలేరు
`serve_with_lifecycle` (పంక్తి 862).

### ఎంపికను కొలిచిన ఫలితాలు

పాఠంలోని స్థిరీకరించిన peersపై ప్రతి modeను, దీనిలోని `lifecycle`
ఉదాహరణను ఉపయోగించి పరీక్షించాము
[Rust stateless core పరిష్కారం](../../17-stateless-core/solution/rust/README.md).
మొదటి ఐదు వరుసలు ఉపయోగించేది `legacy_peer.py --discover-error <reply>`. HTTP
వరుసలు ఉపయోగించేది `http_peer.py --discover-status <status>`. తేదీ అంటే ఆ peer
నివేదించిన రివిజన్; మిగతావన్నీ ప్రారంభపు `peer_info().protocol_version` error
అవుతాయి. `Auto` pin చేసిన
`legacy_version`.

| పీర్ ప్రత్యుత్తరం | `Initialize` | `Discover` | `Auto` |
| --- | --- | --- | --- |
| `method-not-found` | 2025-11-25 | `-32601` | 2025-11-25 |
| `invalid-params` | 2025-11-25 | `-32602` | 2025-11-25 |
| `implementation-defined` | 2025-11-25 | `-32000` | 2025-11-25 |
| `empty-result` | 2025-11-25 | `ExpectedInitResult` | `ExpectedInitResult` |
| `silent` | 2025-11-25 | 20 సెకన్ల తర్వాత ఫలితం లేదు | 10 సెకన్ల తర్వాత 2025-11-25 |
| HTTP 400, ఖాళీ body | 2025-11-25 | `-32600` | 2025-11-25 |
| HTTP 401 | 2025-11-25 | `AuthRequired` | `AuthRequired` |
| HTTP 403 | 2025-11-25 | `InsufficientScope` | `InsufficientScope` |
| `modern_peer.py` | 2025-11-25 | 2026-07-28 | 2026-07-28 |
| Rust 17 server | `-32022` | 2026-07-28 | 2026-07-28 |

Pin చేయడం ఈ పట్టికలో కాదు, నెట్‌వర్క్‌లో ముఖ్యం. Fallback సమయంలో, pin చేయని `Auto`
పంపుతుంది `initialize` తో `"protocolVersion": "2026-07-28"`, pin చేసినది `Auto`
2025-11-25ను పంపుతుంది.

మీ clientకు దీని అర్థం:

- `Auto` ఏ legacyలా కనిపించే error వచ్చినా downgrade చేస్తుంది; ఇందులో `-32602` మరియు
  `-32000`ఉంటాయి, అలాగే నెమ్మదిగా స్పందించే peer కూడా. ప్రారంభమైన తర్వాత, తనిఖీ చేసి
  `peer_info().protocol_version` downgradeను log చేయండి లేదా తిరస్కరించండి.
- `Auto` HTTP 401 లేదా 403 వచ్చినప్పుడు downgrade చేయదు, కాబట్టి authentication front దాన్ని
  legacy handshakeకు మళ్లించలేదు.
- `Discover` ఎప్పుడూ downgrade చేయదు, కానీ నిశ్శబ్ద peerపై timeout కూడా విధించదు.
  చుట్టండి `serve_with_lifecycle` ను `tokio::time::timeout`.
- ఒక `Initialize` client 2026-07-28 మాత్రమే మద్దతిచ్చే serverను చేరుకోలేడు.

## ఇప్పటికే ఉన్న Rust HTTP client Discoverను ఉపయోగిస్తుంది

[`calculator-httpclient`](../../../../../03-GettingStarted/06-http-streaming/solution/rust/calculator-httpclient/src/main.rs)
పాఠం 06లోని కాల్ `serve_with_lifecycle` ను
`ClientLifecycleMode::Discover { preferred_versions: vec![V_2026_07_28] }`
ద్వారా `StreamableHttpClientTransport` (పంక్తులు 20–27). ఇది ఎంచుకున్న
రివిజన్‌ను ఇక్కడి నుంచి ముద్రిస్తుంది `peer_info()` (పంక్తులు 32 మరియు 40). దాని
`with_protocol_version(V_2026_07_28)` కాల్ (పంక్తులు 14–18) దీనిపై ప్రభావం చూపదు
Discover ఎంపిక.

Fallback లేకపోవడంతో, ప్రతి legacy peerతో ఇది విఫలమవుతుంది. దీనితో
`http_peer.py`, ఇది `-32600` ఖాళీ 400కి `AuthRequired` ,
401కి, మరియు `InsufficientScope` 403కి నిష్క్రమిస్తుంది. దాని smoke test ఈ
అభ్యర్థనలు `server/discover`, `tools/list`అని, ఆపై `tools/call`అని,
`Mcp-Method`, `Mcp-Protocol-Version: 2026-07-28`ప్రతి అభ్యర్థనకు `_meta`ఉందని, అలాగే
`Mcp-Session-Id`.

## లేదని తనిఖీ చేస్తుంది

- **Server.** `ServerHandler::call_tool` తిరిగి ఇస్తుంది `CallToolResponse`, కానీ
  `CallToolResult` (`handler/server.rs`, పంక్తి 639). `get_prompt` మరియు
  `read_resource` తిరిగి ఇస్తాయి `GetPromptResponse` మరియు `ReadResourceResponse`
  (పంక్తులు 511 మరియు 553). `CallToolResponse` ఉంటుంది `Complete`, `InputRequired`, లేదా
  `Task` (`model/mrtr.rs`, పంక్తులు 105–113), అలాగే `CallToolResult` దీనితో మారుస్తుంది
  `.into()` (పంక్తి 115). rmcp వీటిని పంపుతుంది `input_required` 2026-07-28 peersకే
  (`handler/server.rs`, పంక్తులు 86–113).
- **Client.** `RunningService::call_tool` స్పందిస్తుంది `input_required` roundsకు
  మీ `ClientHandler`ద్వారా, గరిష్ఠంగా `DEFAULT_MRTR_MAX_ROUNDS` (10)వరకు, మరియు
  చివరి `CallToolResult` (`service/client.rs`ను తిరిగి ఇస్తుంది
  `model/mrtr.rs`పంక్తి 2417;). `Peer::call_tool` పంపుతుంది
  MRTR లేదా task ప్రత్యుత్తరాన్ని ఊహించనిదిగా పరిగణిస్తుంది (పంక్తి 1832). అసలు ప్రత్యుత్తరాన్ని పరిశీలించడానికి, ఉపయోగించండి
  `call_tool_once` (పంక్తి 1583).

పాఠం 17లోని server `Complete` ఫలితాలనే తిరిగి ఇస్తుంది. ఇది వీటిని పరీక్షించదు
`InputRequired` లేదా `Task`.

## ప్రతి అభ్యర్థన handler వెలుపల stateను ఉంచండి

rmcp-v3.0.0 విడుదల గమనికలు ఇలా చెబుతున్నాయి: "ప్రతి
అభ్యర్థనకూ RMCP కొత్త handlerను సృష్టిస్తుంది, కాబట్టి నిలకడగా ఉండే state handler వెలుపల ఉండాలి."
`StreamableHttpServerConfig` డాక్యుమెంటేషన్ ఇంకా చెబుతున్నదేమిటంటే, 2026-07-28 అభ్యర్థనలు
legacy session setting ఏదైనా సరే, "ఎల్లప్పుడూ statelessగా నిర్వహించబడతాయి"
(`transport/streamable_http_server/tower.rs`, పంక్తులు 227–230).

పాఠం 17లోని server తన basketsను ఒక `Store` (లో ఉంచుతుంది;
`Arc<Mutex<HashMap>>`) service factoryలో handlerకు దాన్ని clone చేస్తుంది
(`replica_app` లో
[`src/lib.rs`](../../../../../03-GettingStarted/17-stateless-core/solution/rust/src/lib.rs)):

```rust
let service = StreamableHttpService::new(
    move || Ok(BasketServer::new(store.clone(), replica)),
    LocalSessionManager::default().into(),
    config,
);
```

ప్రతి handleనూ దాన్ని సృష్టించిన callerతో బంధిస్తారు. అందువల్ల replicas మధ్య మారే client తన basketను అలాగే ఉంచుకుంటుంది; ఇతర callers దాన్ని ఉపయోగించలేరు.
ప్రతి handle దాన్ని సృష్టించిన callerకే కట్టుబడి ఉంటుంది; అందువల్ల replicas మధ్య మారే client తన basketను అలాగే ఉంచుకుంటుంది, ఇతర callers దాన్ని ఉపయోగించలేరు.

## స్థాయి మరియు extensions

ఈ [SDK జాబితాలో Rust Tier 1 స్థాయిలో ఉంది](https://modelcontextprotocol.io/docs/sdk).
ఈ [SDK స్థాయిల పేజీ](https://modelcontextprotocol.io/community/sdk-tiers)
Tier 1 SDKలు "ప్రయోగాత్మకం కాని ప్రతి లక్షణాన్నీ అమలు చేస్తాయి" అని, అలాగే
"protocol extensions (Tasks మరియు MCP Apps వంటివి) ఏ
స్థాయికీ తప్పనిసరి కావు" అని చెబుతుంది. rmcp 3.12.1లో ఈ `io.modelcontextprotocol/tasks`
extensionకు types ఉన్నాయి, కానీ ఈ పాఠం వాటిని పరీక్షించదు. ఈ కార్డు ఆధారంగా Rust extension
మద్దతు ఉందని చెప్పవద్దు.

## పాత peer వ్యాయామాన్ని అమలు చేయండి

ఈ [Rust పాత-peer వ్యాయామం](../solution/rust/README.md) పాఠంలోని
పాత-peer/పరీక్షలను స్థిరీకరించిన Python peersపై అమలు చేస్తుంది. ఇక్కడి నుంచి
`03-GettingStarted\20-migrate-legacy-peer\solution\rust`అమలు చేయండి
`cargo test --locked` మరియు నాలుగు binariesలో మొత్తం 13 పరీక్షలు ఉత్తీర్ణమవుతాయని ఆశించండి.

ఈ పరీక్షలు కొలిచిన ఎంపిక పట్టికను నిర్ధారించడంతో పాటు, ఇవి కూడా చూపిస్తాయి:

- **`Discover`** ఒక్క
  `server/discover`మాత్రమే పంపిన తర్వాత legacy peer యొక్క errorను తిరిగి ఇస్తుంది; కాబట్టి ఎప్పుడూ నిశ్శబ్దంగా downgrade చేయదు.
- **`Auto`** పంపుతుంది `initialize` మరియు దేనికోసం 2025-11-25ను ఎంచుకుంటుంది `-32601`,
  `-32602`, `-32000`, ఖాళీ HTTP 400, మరియు 10 సెకన్ల నిశ్శబ్దాన్ని. ఇది ఇంకా
  దీనిపై ఆధారపడుతుంది `-32010` ప్రోబ్ నుండి. కఠినమైన ఆధునిక పీర్‌తో పోలిస్తే, అది
  దీనితో ముగుస్తుంది `LegacyFallbackFailed` రెండు లోపాలతో.
- తర్వాత `Auto` దీనిపై ఆధారపడుతుంది, `initialize` టైమ్‌అవుట్ లేదు, కాబట్టి ప్రారంభాన్ని దీనిలో చుట్టండి
  `tokio::time::timeout` రెండు మోడ్‌లలోనూ.
- rmcp ధృవీకరించదు `structuredContent` దీనితో పోల్చి `outputSchema` పై
  క్లయింట్‌లో, కాబట్టి ఈ వ్యాయామం యొక్క `try_tool` ధృవీకరిస్తుంది.

## సమానత్వ తనిఖీని అమలు చేయండి

Rust 1.100.1 మరియు Python 3.13.17లను ఉపయోగించి `mcp==2.3.0`. నుండి
`03-GettingStarted\17-stateless-core\solution\rust`:

```powershell
cargo build --locked
cargo test --locked
python -W error ..\..\test_protocol.py -- target\debug\server
python -W error ..\..\test_transcript.py -- target\debug\server
```

ఆశించండి:

- **Cargo:** `4 passed` (యూనిట్ పరీక్షలు) మరియు `2 passed` (`tests/wire.rs`).
- **ప్రోటోకాల్ పరీక్ష:** `Ran 5 tests` మరియు `OK`.
- **ట్రాన్స్‌క్రిప్ట్ పరీక్ష:** `Ran 1 test` మరియు `OK`. ఈ పరీక్ష మొత్తం తొమ్మిది దశలను మళ్లీ అమలు చేస్తుంది
  భాగస్వామ్య వైర్ ట్రాన్స్‌క్రిప్ట్‌లోని.

ఎంపిక పట్టికలోని ఒక వరుసను మళ్లీ రూపొందించడానికి, ఈ `lifecycle` ఉదాహరణను ఒక
మోడ్‌తో (`initialize`, `discover`, `auto`లేదా `auto-pinned`) మరియు ఒక పీర్‌తో:

```powershell
cargo run --locked --quiet --example lifecycle -- auto `
  python ..\..\..\20-migrate-legacy-peer\solution\python\legacy_peer.py `
  --discover-error invalid-params
```

ఆశించండి `CONNECTED after 0.2s: protocol 2025-11-25; tools/list -> Ok(1)`. దీనితో
`discover`, ఆశించండి `ERROR after 0.1s: JSON-RPC error: -32602: Invalid request
parameters` మరియు నిష్క్రమణ కోడ్ 1. సమయాలు మారవచ్చు.

HTTP పీర్ కోసం, దీన్ని ప్రారంభించండి `http_peer.py` ఒక టెర్మినల్‌లో. ఇది ముద్రిస్తుంది
`Serving http://127.0.0.1:<port>/mcp`. రెండవ టెర్మినల్‌లో, ఆ URLను అందించండి:

```powershell
python ..\..\..\20-migrate-legacy-peer\solution\python\http_peer.py `
  --discover-status 400
```

```powershell
cargo run --locked --quiet --example lifecycle -- auto `
  http http://127.0.0.1:<port>/mcp
```

పాఠం 06 క్లయింట్ స్మోక్ పరీక్షను అమలు చేయడానికి, ఈ స్థానం నుండి
`03-GettingStarted\06-http-streaming\solution\rust\calculator-httpclient`:

```powershell
cargo test --locked
```

ఆశించండి `1 passed` నుండి `tests/smoke.rs`.

ఈ తనిఖీలు డిస్కవరీని, ప్రతి అభ్యర్థనలోని ఎన్‌వలప్‌ను మరియు వెర్షన్ లోపాలను,
స్థిరమైన టూల్ క్రమంతో క్యాష్ సూచనలను, రెండు రెప్లికాల అంతటా కాలర్‌కు బంధించిన హ్యాండిల్‌ను,
మరియు ఫ్రీజ్ చేసిన పీర్‌లతో లైఫ్‌సైకిల్ ఎంపికను కవర్ చేస్తాయి. ఇవి కవర్ చేయవు
MRTR `input_required` రౌండ్‌లను, `subscriptions/listen`, వనరులను లేదా ఏదైనా
ఎక్స్‌టెన్షన్‌ను.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**అస్వీకరణ**:
ఈ పత్రం AI అనువాద సేవ [Co-op Translator](https://github.com/Azure/co-op-translator) ఉపయోగించి అనువదించబడింది. మేము ఖచ్చితత్వానికి ప్రయత్నిస్తున్నప్పటికీ, ఆటోమేటెడ్ అనువాదాలు తప్పులు లేదా అసమగ్రతలను కలిగి ఉండవచ్చు. దాని స్వదేశ భాషలో ఉన్న అసలు పత్రాన్ని అధికారం కలిగిన మూలంగా పరిగణించాలి. కీలకమైన సమాచారం కోసం, ప్రొఫెషనల్ మానవ అనువాదాన్ని సిఫారసు చేస్తాము. ఈ అనువాదం ఉపయోగం వల్ల కలిగే ఏవైనా అపార్థాలు లేదా తప్పుదారులు కోసం మేము బాధ్యత వహించము.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->