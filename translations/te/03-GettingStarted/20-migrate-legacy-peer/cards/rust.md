# Rust మైగ్రేషన్ కార్డ్

> ఈ పాఠం లక్ష్యంగా చేసుకునేది [MCP స్పెసిఫికేషన్ 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

2025-11-25 రివిజన్ నుంచి Rust MCP పీర్‌ను
అధికారిక SDKతో 2026-07-28కి మార్చడానికి ఈ కార్డ్‌ను ఉపయోగించండి, `rmcp` 3.12.1. ఇందులో క్లయింట్ ఎలా
ఒక రివిజన్‌ను ఎంచుకుంటుంది, MRTR-అవేర్ ప్రతిస్పందన రకాలు ఏమిటి, సర్వర్ స్థితి
ఎక్కడ ఉంటుందో వివరించబడింది. ఇందులో ఎక్స్‌టెన్షన్ వ్యాయామాలు లేవు.

మూల లింకులు ఈ
[`rmcp-v3.12.1` ట్యాగ్‌ను సూచిస్తాయి](https://github.com/modelcontextprotocol/rust-sdk/tree/rmcp-v3.12.1/crates/rmcp/src).
పాత్‌లు వీటికి సంబంధించి ఉంటాయి `crates/rmcp/src`.

## ప్రవేశ మార్గాన్ని ఎంచుకోండి

- **క్లయింట్.** `ServiceExt::serve` ఇప్పటికీ పాత `initialize`
  హ్యాండ్‌షేక్‌ను నడుపుతుంది (`service/client.rs`, లైన్ 746)2026-07-28తో మాట్లాడటానికి, దీన్ని కాల్ చేయండి
  `ClientServiceExt::serve_with_lifecycle` (లైన్ 768) తో
  `ClientLifecycleMode` (లైన్లు 749–762).
  [rmcp-v3.0.0 విడుదల గమనికలు](https://github.com/modelcontextprotocol/rust-sdk/releases/tag/rmcp-v3.0.0)
  క్లయింట్లు ఈ లైఫ్‌సైకిల్‌లోకి ప్రవేశించడానికి ఇవి ఉపయోగిస్తారని చెబుతున్నాయి `serve_with_lifecycle` మరియు
  `ClientLifecycleMode::Discover` లేదా `Auto`".
- **సర్వర్.** మీరు మద్దతిచ్చే సంస్కరణలను వీటి నుంచి తిరిగి ఇవ్వండి
  `ServerHandler::supported_protocol_versions`జాబితాలో సంస్కరణ లేకపోతే
  హ్యాండ్‌షేక్‌తో, rmcp దీన్ని తిరస్కరిస్తుంది `initialize` తో `-32022`
  (`service/server.rs`, `negotiate_protocol_version`, లైన్లు 478–505). అంతటా
  HTTPలో, ఉపయోగించండి `StreamableHttpServerConfig::with_legacy_session_mode(false)`
  (దీని పేరు మార్చబడింది `with_stateful_mode` లో
  [#999](https://github.com/modelcontextprotocol/rust-sdk/pull/999)).

## Discover మరియు Auto సంస్కరణను ఎలా ఎంచుకుంటాయి

రెండు మోడ్‌లూ ముందుగా `server/discover` ద్వారా పంపుతాయి `discover_startup`
(`service/client.rs`, లైన్లు 1070–1190):

- అభ్యర్థనలోని `_meta` లోని ప్రతి ఎంట్రీని వరుసగా పేరుపెడుతుంది `preferred_versions` .
  లోని సంస్కరణ `ClientConfig::with_protocol_version` ఇక్కడ ఉపయోగించబడదు.
- ఒక `DiscoverResult`పై, సర్వర్ జాబితా చేసిన ప్రాధాన్య సంస్కరణల్లో మొదటిదాన్ని rmcp ఎంచుకుంటుంది
  సర్వర్ జాబితా చేస్తుంది (`select_protocol_version`, లైన్ 326). ఏదీ సరిపోకపోతే, అది
  తిరిగి ఇస్తుంది `NoCompatibleProtocolVersion` (లైన్ 1126). ఖాళీ
  `preferred_versions` తిరిగి ఇస్తుంది `NoPreferredProtocolVersion` (లైన్ 1083).
- పై `-32022`లో, లోపంలోని
  `data.supported` జాబితా చేసిన తదుపరి ప్రాధాన్య సంస్కరణతో rmcp మళ్లీ ప్రయత్నిస్తుంది లేదా తిరిగి ఇస్తుంది `NoCompatibleProtocolVersion`
  (లైన్ 1169).
- ఇది `DiscoverResult`కాని విజయవంతమైన ప్రతిస్పందన, ఉదాహరణకు `{}`, తిరిగి ఇస్తుంది
  `ExpectedInitResult` (లైన్ 1143). ఏ మోడ్‌లోనూ ప్రత్యామ్నాయానికి వెళ్ళదు.
- సంబంధిత ఇతర JSON-RPC లోపం ఏదైనా పీర్ పాతదని సూచిస్తుంది (లైన్ 1187),
  మినహా `-32021` మరియు `-32020`, ఇవి ఆధునిక తిరస్కరణలు
  (`is_modern_rejection_code`, లైన్ 973). రవాణా లోపాలు తిరిగి ఇవ్వబడతాయి; వాటిని పాత పీర్‌గా
  పరిగణించరు.
- Streamable HTTPలో, దీనికి 4xx ప్రతిస్పందన `server/discover` సంబంధిత
  JSON-RPC లోపంగా మారుతుంది. rmcp సర్వర్ స్వంత లోపాన్ని అలాగే ఉంచుతుంది లేదా ఖాళీ లేదా సాధారణ-టెక్స్ట్ బాడీకి `-32600`
  ను సృష్టిస్తుంది. 401, 403 రవాణా లోపాలుగానే ఉంటాయి
  (`transport/streamable_http_client.rs`, `legacy_discover_response`,
  లైన్లు 412–454).

తర్వాత ఏమి జరుగుతుందనే విషయంలో మాత్రమే మోడ్‌లు వేర్వేరుగా ఉంటాయి (`service/client.rs`,
లైన్లు 886–964):

- **`Initialize`** ఎప్పుడూ పంపదు `server/discover`. ఇది `initialize`
  హ్యాండ్‌షేక్‌ను `ClientConfig` సంస్కరణతో నడుపుతుంది.
- **`Discover { preferred_versions }`** పాత పీర్ లోపాన్ని తిరిగి ఇస్తుంది:
  "Discover మోడ్ ప్రత్యామ్నాయానికి వెళ్లదు" (లైన్ 902). దీనిలో అంతర్నిర్మిత గడువు సమయం లేదు,
  కాబట్టి మౌనంగా ఉన్న పీర్ కోసం వేచి ఉంటుంది.
- **`Auto { preferred_versions, legacy_version }`** ను నడుపుతుంది `initialize` పాత
  ప్రతిస్పందన తర్వాత. అది విఫలమైతే, ఇది తిరిగి ఇస్తుంది `LegacyFallbackFailed` రెండు
  లోపాలతో (లైన్లు 924–937). పీర్ ప్రతిస్పందించకపోతే కూడా ఇది ప్రత్యామ్నాయానికి వెళుతుంది
  10 సెకన్లలో (`DEFAULT_AUTO_DISCOVER_TIMEOUT`, లైన్ 764), ఆపై
  ఆలస్యంగా వచ్చిన Discover ప్రతిస్పందనను పట్టించుకోదు (లైన్లు 939–951). ప్రత్యామ్నాయం `initialize` ను ఉపయోగిస్తుంది
  `legacy_version` అది ఉంటే `Some`, లేకపోతే `ClientConfig` సంస్కరణను
  (లైన్లు 926–928 మరియు 941–943).

ది `ClientConfig` సంస్కరణ డిఫాల్ట్‌గా `ProtocolVersion::LATEST`కు ఉంటుంది, అది
2026-07-28 (`model.rs`, లైన్లు 156–159 మరియు 176). ఆ రివిజన్‌లో
హ్యాండ్‌షేక్ లేదు, కాబట్టి పిన్ చేయని `Auto` ప్రత్యామ్నాయం పంపుతుంది `initialize` తో
`"protocolVersion": "2026-07-28"`. దీనితో పిన్ చేయండి
`legacy_version: Some(ProtocolVersion::LATEST_WITH_INITIALIZE)` (2025-11-25,
`model.rs`, లైన్ 201). 10-సెకన్ల గడువు సమయాన్ని దీని ద్వారా కాన్ఫిగర్ చేయలేరు
`serve_with_lifecycle` (లైన్ 862).

### కొలిచిన ఎంపిక

పాఠంలోని స్థిరీకరించిన పీర్‌లతో ప్రతి మోడ్‌ను ఈ `lifecycle`
ఉదాహరణను ఉపయోగించి నడిపాము
[Rust స్టేట్‌లెస్ కోర్ పరిష్కారం](../../17-stateless-core/solution/rust/README.md).
మొదటి ఐదు వరుసలు ఉపయోగించేది `legacy_peer.py --discover-error <reply>`. HTTP
వరుసలు ఉపయోగించేది `http_peer.py --discover-status <status>`. తేదీ అనేది
నివేదించిన రివిజన్; మిగతా ఏదైనా ప్రారంభ `peer_info().protocol_version` లోపం.
లోపం. `Auto` పిన్ చేసిన
`legacy_version`.

| పీర్ ప్రతిస్పందన | `Initialize` | `Discover` | `Auto` |
| --- | --- | --- | --- |
| `method-not-found` | 2025-11-25 | `-32601` | 2025-11-25 |
| `invalid-params` | 2025-11-25 | `-32602` | 2025-11-25 |
| `implementation-defined` | 2025-11-25 | `-32000` | 2025-11-25 |
| `empty-result` | 2025-11-25 | `ExpectedInitResult` | `ExpectedInitResult` |
| `silent` | 2025-11-25 | 20 సెకన్ల తర్వాత ఫలితం లేదు | 10 సెకన్ల తర్వాత 2025-11-25 |
| HTTP 400, ఖాళీ బాడీ | 2025-11-25 | `-32600` | 2025-11-25 |
| HTTP 401 | 2025-11-25 | `AuthRequired` | `AuthRequired` |
| HTTP 403 | 2025-11-25 | `InsufficientScope` | `InsufficientScope` |
| `modern_peer.py` | 2025-11-25 | 2026-07-28 | 2026-07-28 |
| Rust 17 సర్వర్ | `-32022` | 2026-07-28 | 2026-07-28 |

ఈ పట్టికలో కాదు, నెట్‌వర్క్‌లో పిన్ చేయడం ముఖ్యం. ప్రత్యామ్నాయ సమయంలో, పిన్ చేయని `Auto`
పంపుతుంది `initialize` తో `"protocolVersion": "2026-07-28"`, పిన్ చేసినది `Auto`
2025-11-25ను పంపుతుంది.

మీ క్లయింట్‌కు దీని అర్థం:

- `Auto` ఏ పాతదిగా కనిపించే లోపానికైనా, వీటితో సహా, దిగువ సంస్కరణకు వెళుతుంది `-32602` మరియు
  `-32000`, అలాగే నెమ్మదిగా స్పందించే పీర్ విషయంలోనూ. ప్రారంభమైన తర్వాత, తనిఖీ చేయండి
  `peer_info().protocol_version` మరియు దిగువ సంస్కరణకు మారిన విషయాన్ని లాగ్ చేయండి లేదా తిరస్కరించండి.
- `Auto` HTTP 401 లేదా 403పై దిగువ సంస్కరణకు మారదు, కాబట్టి ప్రమాణీకరణ ముందు పొర దాన్ని
  పాత హ్యాండ్‌షేక్‌కు మళ్లించలేదు.
- `Discover` ఎప్పుడూ దిగువ సంస్కరణకు మారదు, కానీ మౌనంగా ఉన్న పీర్‌కు గడువు సమయం విధించదు.
  ను చుట్టండి `serve_with_lifecycle` లో `tokio::time::timeout`.
- ఒక `Initialize` క్లయింట్ 2026-07-28-మాత్రమే మద్దతిచ్చే సర్వర్‌ను చేరుకోలేదు.

## ఇప్పటికే ఉన్న Rust HTTP క్లయింట్ Discoverను ఉపయోగిస్తుంది

[`calculator-httpclient`](../../../../../03-GettingStarted/06-http-streaming/solution/rust/calculator-httpclient/src/main.rs)
పాఠం 06లోని కాల్ చేస్తుంది `serve_with_lifecycle` తో
`ClientLifecycleMode::Discover { preferred_versions: vec![V_2026_07_28] }`
ద్వారా `StreamableHttpClientTransport` (లైన్లు 20–27). ఇది ఎంచుకున్న
రివిజన్‌ను `peer_info()` (లైన్లు 32 మరియు 40 నుంచి)ముద్రిస్తుంది.
`with_protocol_version(V_2026_07_28)` దాని (లైన్లు 14–18లోని) కాల్
Discover ఎంపికను ప్రభావితం చేయదు.

ప్రత్యామ్నాయం లేనందున, ప్రతి పాత పీర్‌తోనూ ఇది విఫలమవుతుంది. దీనితో
`http_peer.py`, ఇది నిష్క్రమించి `-32600` ఖాళీ 400కు `AuthRequired` ,
401కు, `InsufficientScope` 403కు ఇస్తుంది. దాని స్మోక్ టెస్ట్
అభ్యర్థనలు `server/discover`, `tools/list`అని, ఆపై `tools/call`అని,
`Mcp-Method`, `Mcp-Protocol-Version: 2026-07-28`తో, ప్రతి అభ్యర్థనకు `_meta`తో, మరియు
`Mcp-Session-Id`.

## MRTR-అవేర్ ప్రతిస్పందన రకాలు

- **సర్వర్.** `ServerHandler::call_tool` తిరిగి ఇస్తుంది `CallToolResponse`, కాదు
  `CallToolResult` (`handler/server.rs`, లైన్ 639). `get_prompt` మరియు
  `read_resource` తిరిగి ఇస్తాయి `GetPromptResponse` మరియు `ReadResourceResponse`
  (లైన్లు 511 మరియు 553). `CallToolResponse` అనేది `Complete`, `InputRequired`, లేదా
  `Task` (`model/mrtr.rs`, లైన్లు 105–113), మరియు `CallToolResult` దీనితో మారుస్తుంది
  `.into()` (లైన్ 115). rmcp పంపేది `input_required` 2026-07-28 పీర్‌లకే
  (`handler/server.rs`, లైన్లు 86–113).
- **క్లయింట్.** `RunningService::call_tool` సమాధానమిస్తుంది `input_required` చక్రాలకు
  ద్వారా `ClientHandler`వరకు `DEFAULT_MRTR_MAX_ROUNDS` (10), మరియు
  చివరి `CallToolResult` (`service/client.rs`ను తిరిగి ఇస్తుంది, లైన్ 2417;
  `model/mrtr.rs`, లైన్ 53). `Peer::call_tool` ఒక చక్రాన్ని పంపి, ఒక
  MRTR లేదా టాస్క్ ప్రతిస్పందనను ఊహించని దానిగా పరిగణిస్తుంది (లైన్ 1832). ముడి ప్రతిస్పందనను పరిశీలించడానికి, ఉపయోగించండి
  `call_tool_once` (లైన్ 1583).

పాఠం 17 సర్వర్ తిరిగి ఇచ్చేది `Complete` ఫలితాలు మాత్రమే. ఇది
`InputRequired` లేదా వాటిని పరీక్షించదు `Task`.

## ప్రతి అభ్యర్థన హ్యాండ్లర్‌కు వెలుపల స్థితిని ఉంచండి

rmcp-v3.0.0 విడుదల గమనికలు ఇలా చెబుతున్నాయి: "ప్రతి
అభ్యర్థనకు RMCP కొత్త హ్యాండ్లర్‌ను సృష్టిస్తుంది, కాబట్టి నిలకడైన స్థితిని హ్యాండ్లర్‌కు వెలుపల ఉంచాలి."
`StreamableHttpServerConfig` పత్రాలు ఇంకా చెబుతున్నదేమిటంటే, 2026-07-28 అభ్యర్థనలు
పాత సెషన్ సెట్టింగ్ ఏదైనా సరే, "ఎల్లప్పుడూ స్టేట్‌లెస్‌గా అందించబడతాయి"
(`transport/streamable_http_server/tower.rs`, లైన్లు 227–230).

పాఠం 17 సర్వర్ తన బాస్కెట్‌లను ఒక `Store` (లో ఉంచుతుంది
`Arc<Mutex<HashMap>>`) ను, సర్వీస్ ఫ్యాక్టరీలోని ప్రతి హ్యాండ్లర్‌లోకి క్లోన్ చేస్తుంది
(`replica_app` లో
[`src/lib.rs`](../../../../../03-GettingStarted/17-stateless-core/solution/rust/src/lib.rs)):

```rust
let service = StreamableHttpService::new(
    move || Ok(BasketServer::new(store.clone(), replica)),
    LocalSessionManager::default().into(),
    config,
);
```

ప్రతి హ్యాండిల్ దాన్ని సృష్టించిన కాలర్‌కే కట్టుబడి ఉంటుంది. కాబట్టి రెప్లికాల మధ్య మారే క్లయింట్
తన బాస్కెట్‌ను అలాగే ఉంచుకుంటుంది; ఇతర కాలర్‌లు దాన్ని ఉపయోగించలేరు.

## టియర్ మరియు ఎక్స్‌టెన్షన్‌లు

Rust, ఈ [SDK జాబితాలో Tier 1 స్థాయిలో ఉంది](https://modelcontextprotocol.io/docs/sdk).
ది [SDK టియర్‌ల పేజీ](https://modelcontextprotocol.io/community/sdk-tiers)
Tier 1 SDKలు "ప్రయోగాత్మకం కాని ప్రతి ఫీచర్‌ను అమలు చేస్తాయి" అని,
"ప్రోటోకాల్ ఎక్స్‌టెన్షన్‌లు (Tasks మరియు MCP Apps వంటివి) ఏ
టియర్‌కూ తప్పనిసరి కావు" అని చెబుతుంది. rmcp 3.12.1లో ఈ `io.modelcontextprotocol/tasks`
ఎక్స్‌టెన్షన్‌కు రకాలు ఉన్నాయి, కానీ ఈ పాఠం వాటిని పరీక్షించదు. ఈ కార్డ్ ఆధారంగా Rust ఎక్స్‌టెన్షన్
మద్దతు ఉందని చెప్పవద్దు.

## పాత-పీర్ వ్యాయామాన్ని నడపండి

ది [Rust పాత-పీర్ వ్యాయామం](../solution/rust/README.md) పాఠంలోని
పాత-పీర్/పరీక్షలను స్థిరీకరించిన Python పీర్‌లతో నడుపుతుంది. దీని నుంచి
`03-GettingStarted\20-migrate-legacy-peer\solution\rust`, నడపండి
`cargo test --locked` మరియు నాలుగు బైనరీలలో 13 పరీక్షలు ఉత్తీర్ణమవుతాయని ఆశించండి.

పరీక్షలు కొలిచిన ఎంపిక పట్టికను నిర్ధారిస్తాయి; ఇంకా ఇవి కూడా చూపిస్తాయి:

- **`Discover`** ఒక
  `server/discover`మాత్రమే పంపిన తర్వాత, పాత పీర్ లోపాన్ని తిరిగి ఇస్తుంది; కాబట్టి నిశ్శబ్దంగా దిగువ సంస్కరణకు ఎప్పుడూ మారదు.
- **`Auto`** పంపుతుంది `initialize` మరియు 2025-11-25ను ఎంచుకుంటుంది `-32601`,
  `-32602`, `-32000`, ఖాళీ HTTP 400 ప్రతిస్పందన, అలాగే 10 సెకన్ల నిశ్శబ్దం. ఇది కూడా
  fallbackగా ఉపయోగిస్తుంది `-32010` ప్రోబ్ నుంచి. కఠినమైన ఆధునిక peer‌తో పోలిస్తే, అది
  ముగుస్తుంది `LegacyFallbackFailed` రెండు లోపాలతో.
- తర్వాత `Auto` fallback అయినప్పుడు, `initialize` దానికి timeout లేదు, కాబట్టి startup‌ను
  `tokio::time::timeout` రెండు మోడ్‌లలోనూ.
- rmcp ధృవీకరించదు `structuredContent` తో పోల్చి `outputSchema` లోని
  క్లయింట్‌లో, కాబట్టి ఈ exercise యొక్క `try_tool` ధృవీకరిస్తుంది.

## సమానత్వ తనిఖీని అమలు చేయండి

Rust 1.100.1 మరియు Python 3.13.17తో `mcp==2.3.0`. దీని నుంచి
`03-GettingStarted\17-stateless-core\solution\rust`:

```powershell
cargo build --locked
cargo test --locked
python -W error ..\..\test_protocol.py -- target\debug\server
python -W error ..\..\test_transcript.py -- target\debug\server
```

ఆశించబడేది:

- **Cargo:** `4 passed` (యూనిట్ పరీక్షలు) మరియు `2 passed` (`tests/wire.rs`).
- **ప్రోటోకాల్ పరీక్ష:** `Ran 5 tests` మరియు `OK`.
- **ట్రాన్స్‌క్రిప్ట్ పరీక్ష:** `Ran 1 test` మరియు `OK`. ఈ పరీక్ష మళ్లీ అమలు చేసే మొత్తం తొమ్మిది దశలు
  భాగస్వామ్య wire transcript‌లోనివి.

ఎంపిక పట్టికలోని ఒక వరుసను మళ్లీ రూపొందించడానికి, `lifecycle` ఉదాహరణను
మోడ్‌తో (`initialize`, `discover`, `auto`, లేదా `auto-pinned`) మరియు peer‌తో:

```powershell
cargo run --locked --quiet --example lifecycle -- auto `
  python ..\..\..\20-migrate-legacy-peer\solution\python\legacy_peer.py `
  --discover-error invalid-params
```

ఆశించబడేది `CONNECTED after 0.2s: protocol 2025-11-25; tools/list -> Ok(1)`. దీనితో
`discover`, ఆశించండి `ERROR after 0.1s: JSON-RPC error: -32602: Invalid request
parameters` మరియు exit code 1. సమయాలు మారవచ్చు.

HTTP peer కోసం, ప్రారంభించండి `http_peer.py` ఒక టెర్మినల్‌లో. అది ప్రింట్ చేసేది
`Serving http://127.0.0.1:<port>/mcp`. రెండో టెర్మినల్‌లో, ఆ URL‌ను ఇవ్వండి:

```powershell
python ..\..\..\20-migrate-legacy-peer\solution\python\http_peer.py `
  --discover-status 400
```

```powershell
cargo run --locked --quiet --example lifecycle -- auto `
  http http://127.0.0.1:<port>/mcp
```

పాఠం 06 క్లయింట్ smoke test‌ను అమలు చేయడానికి,
`03-GettingStarted\06-http-streaming\solution\rust\calculator-httpclient`:

```powershell
cargo test --locked
```

ఆశించబడేది `1 passed` నుంచి `tests/smoke.rs`.

ఈ తనిఖీలు discovery, ప్రతి అభ్యర్థనకు సంబంధించిన envelope మరియు version లోపాలు,
స్థిరమైన tool క్రమంతో కూడిన cache సూచనలు, రెండు replicas‌లో caller‌కు కట్టుబడి ఉండే handle, అలాగే స్తంభింపజేసిన peers‌కు వ్యతిరేకంగా lifecycle ఎంపికను కవర్ చేస్తాయి. ఇవి కవర్ చేయనివి
MRTR
రౌండ్‌లు, `input_required` resources, లేదా ఏవైనా `subscriptions/listen`extension
.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**అస్వీకరణ**:
ఈ పత్రం AI అనువాద సేవ [Co-op Translator](https://github.com/Azure/co-op-translator) ఉపయోగించి అనువదించబడింది. మేము ఖచ్చితత్వానికి ప్రయత్నిస్తున్నప్పటికీ, ఆటోమేటెడ్ అనువాదాలు తప్పులు లేదా అసమగ్రతలను కలిగి ఉండవచ్చు. దాని స్వదేశ భాషలో ఉన్న అసలు పత్రాన్ని అధికారం కలిగిన మూలంగా పరిగణించాలి. కీలకమైన సమాచారం కోసం, ప్రొఫెషనల్ మానవ అనువాదాన్ని సిఫారసు చేస్తాము. ఈ అనువాదం ఉపయోగం వల్ల కలిగే ఏవైనా అపార్థాలు లేదా తప్పుదారులు కోసం మేము బాధ్యత వహించము.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->