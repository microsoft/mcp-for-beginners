# Rust‌లో స్థితిలేని కోర్

> ఈ పాఠం లక్ష్యంగా పెట్టుకున్నది [MCP స్పెసిఫికేషన్ 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

సర్వీస్ డిస్కవరీ, ప్రతి కాల్‌కు సంబంధించిన మెటాడేటా, స్పష్టమైన హ్యాండిళ్లు, మరియు ప్రతిరూపాల మధ్య
అధికారిక Rust SDKతో ఆథరైజేషన్ (`rmcp`). చదవండి
[పాఠం మరియు స్థానిక-మాత్రమే గుర్తింపు హెచ్చరికను](../../README.md) HTTP మోడ్‌ను అమలు చేయడానికి ముందు
మోడ్. ఈ పోర్ట్‌లో Python,
TypeScript మరియు C భాషల# పరిష్కారాల్లో ఉన్నట్లే టూల్స్, వైర్ ప్రవర్తన, మరియు పరీక్షలు ఉన్నాయి.

## ముందస్తు అవసరాలు మరియు సెటప్

Rust 1.100.1 ను ఉపయోగించండి (ఎడిషన్ 2024తో, `rust-version = "1.100"`). క్రేట్‌లో
`rmcp = "=3.12.1"`; `Cargo.lock` కమిట్ చేయబడింది, కాబట్టి ఎల్లప్పుడూ `--locked`.
ఈ డైరెక్టరీలో:

```powershell
cargo build --locked
```

క్లయింట్‌ను అమలు చేయడానికి ముందు బిల్డ్ చేయండి: ఇది పక్కనే ఉన్న `server` బైనరీని
అదే `target` ఫోల్డర్ నుంచి ప్రారంభిస్తుంది. Python 3.13.17తో `mcp==2.3.0` అవసరం, అది కూడా
షేర్ చేసిన ప్రోటోకాల్ పరీక్షల కోసం మాత్రమే [ధృవీకరించండి](#verify).

## అమలు చేయండి

```powershell
cargo run --locked --quiet --bin client
```

ఆశించవలసిన అవుట్‌పుట్:

```text
Selected 2026-07-28 with server/discover
Unsupported version rejected: -32022
Discovered 2026-07-28: complete
Cache hints: ttlMs=0, cacheScope=private
Created on stdio; continued on stdio
Documents: guide
```

HTTP కోసం, ఈ సర్వర్‌ను నడుస్తూనే ఉంచండి. ఇది
`{"url":"http://127.0.0.1:8017/mcp"}`ను ప్రింట్ చేస్తుంది; తాత్కాలిక పోర్ట్ కోసం `--port 0` ను పాస్ చేయండి.

```powershell
cargo run --locked --quiet --bin server -- --http
```

మరో టెర్మినల్‌లో:

```powershell
cargo run --locked --quiet --bin client -- --url http://127.0.0.1:8017/mcp
```

ఇదే పంక్తులు కనిపిస్తాయి, అయితే `Created on A; continued on B` (క్రమం
తిరగబడవచ్చు). Ctrl+Cతో సర్వర్‌ను ఆపండి.

## ధృవీకరించండి

ఈ ఫోల్డర్ నుంచి వీటిని అమలు చేయండి, `cargo build --locked`తర్వాత. macOS లేదా Linuxలో,
ఉపయోగించండి `target/debug/server`.

```powershell
cargo test --locked
python -W error ..\..\test_protocol.py -- target\debug\server
python -W error ..\..\test_transcript.py -- target\debug\server
npx --yes @modelcontextprotocol/inspector@2.18.0 --cli --protocol-era modern `
  --transport stdio --method tools/list target\debug\server
npx --yes @modelcontextprotocol/inspector@2.18.0 --cli --protocol-era modern `
  --transport stdio --method tools/call --tool-name create_basket `
  target\debug\server
```

ఆశించవలసినవి `4 passed` (యూనిట్) మరియు `2 passed` (`tests/wire.rs`) Cargo నుంచి, ఐదు
ఉత్తీర్ణమైన ప్రోటోకాల్ పరీక్షలు, ఒకటి ఉత్తీర్ణమైన ట్రాన్స్‌క్రిప్ట్ పరీక్ష (తొమ్మిది వైర్ దశలు), మరియు రెండు
జాబితా చేసిన టూల్స్. ఫలితంలో `tools/call` ఒకటి ఉంటుంది `basket_id` మరియు
`"replica": "stdio"`.

Python హార్నెస్‌లను బిల్డ్ చేసిన బైనరీకి సూచించండి, `cargo run`కు కాదు. ప్రతి హార్నెస్
ప్రతి సమాధానానికి 15 సెకన్లు వేచి ఉంటుంది, అలాగే కొత్తగా `cargo run` కంపైల్ చేయడమూ ఆ సమయ పరిమితిలో
లెక్కించబడుతుంది.

## ఇక్కడ rmcp ఏమి చేస్తుంది, ఏమి చేయదు

ఈ నమూనాలో అదనపు కోడ్ లేకుండానే rmcp 3.12.1 అందించేవి:

- `server/discover` మరియు ప్రతి అభ్యర్థనకు సంబంధించిన `_meta` తనిఖీలు. మద్దతు లేని వెర్షన్
  తిరిగి ఇస్తుంది `-32022`; మెటాడేటా లేనప్పుడు తిరిగి ఇస్తుంది `-32602`
  (`crates/rmcp/src/handler/server.rs`, `validate_request_meta`).
- `resultType: "complete"`, క్యాష్-హింట్ ఫీల్డ్‌లు, మరియు `Mcp-Method`/`Mcp-Name`
  హెడర్ ధృవీకరణ (`-32020`).
- క్లయింట్ జీవచక్రం, ప్రతి అభ్యర్థనకు సంబంధించిన మెటాడేటా, లోని MRTR రౌండ్‌లు
  `RunningService::call_tool`మరియు ప్రామాణిక HTTP హెడర్లు.
- లూప్‌బ్యాక్ `Host` మరియు `Origin` తనిఖీలు; వీటిని మాత్రమే `localhost` మరియు `127.0.0.1` ఆరిజిన్‌లను
  HTTP ఉపయోగించినప్పుడు అంగీకరిస్తుంది.

ఈ నమూనా అమలు చేసేవి:

- **టూల్స్ క్రమం.** `ToolRouter::list_all()` టూల్స్‌ను పేరును బట్టి క్రమబద్ధీకరిస్తుంది
  (`handler/server/router/tool.rs`), కాబట్టి `list_tools` ను చేతితో రాస్తారు, తద్వారా
  `create_basket` దానికి ముందు ఉంటుంది `add_document`. ఇది సెట్ చేస్తుంది `ttlMs: 0` మరియు
  `cacheScope: "private"`.
- **ఉద్దేశపూర్వకమైన `1900-01-01` ప్రోబ్.** STDIOలో, క్లయింట్ ఒక అభ్యర్థన కోసం
  `_meta` ను దీనితో భర్తీ చేస్తుంది `PeerRequestOptions::with_meta`. HTTPలో, ఇది
  ముడి POSTను పంపుతుంది: SDK ట్రాన్స్‌పోర్ట్ జతచేసేది `Mcp-Method` దీనికి మాత్రమే
  2026-07-28 లేదా ఆ తర్వాత (`transport/streamable_http_client.rs`,
  `build_request_headers`).
- **గుర్తింపు, ప్రతిరూపాలు, మరియు గేట్‌వే.** axum మిడిల్‌వేర్ అమలు చేసేది
  బోధనా టోకెన్‌లను, అలాగే లూప్‌బ్యాక్ Origins‌ను మాత్రమే అంగీకరిస్తుంది. rmcp HTTP అభ్యర్థనను కాపీ చేస్తుంది
  `Parts` అభ్యర్థన సందర్భంలోకి; దీని ద్వారానే హ్యాండ్లర్ అభ్యర్థిని చదువుతుంది.
  రెండు ప్రతిరూపాలు మరియు రౌండ్-రాబిన్ గేట్‌వే rmcpవి కాదు, axumవి.
- **హ్యాండిళ్లు.** స్టోర్, 24-బైట్ ర్యాండమ్ హ్యాండిళ్లు, ఐదు నిమిషాల గడువు, మరియు
  100 బాస్కెట్ల పరిమితి ఇక్కడ ఉన్నాయి `Store`, ఒక `Arc`.

ఈ నమూనా రిసోర్సులను చూపదు, కాబట్టి అది తనిఖీ చేయదు: `resources/read`
తిరిగి ఇస్తుందా అని `-32602` రిసోర్స్ లేనప్పుడు. ఇది MRTR
`input_required` ఫలితాలను, `subscriptions/listen`ను, లేదా Tasks ఎక్స్‌టెన్షన్‌ను కూడా పరీక్షించదు. rmcp
వీటన్నింటికీ టైప్‌లను కలిగి ఉంది, కానీ ఈ పాఠం వాటిని ధృవీకరించదు.

### Windows GNU టూల్‌చెయిన్ గమనికలు

మేము ధృవీకరించినది `x86_64-pc-windows-gnu`తో, ఎందుకంటే MSVC టూల్‌చెయిన్‌కు
Visual Studio Build Tools అవసరం. GNU టూల్‌చెయిన్‌తో:

- ఈ `windows-link` డిపెండెన్సీకి అవసరమయ్యేది `dlltool`, దానికి అసెంబ్లర్ అవసరం
  (`as.exe`) దాన్ని Rust GNU టూల్‌చెయిన్ అందించదు. టూల్‌చెయిన్‌లోని
  `dlltool` అమలవుతుంది `as` దాని స్వంత ఫోల్డర్ నుంచి, `PATH`నుంచి కాదు; అందువల్ల MinGW-w64
  binutils `as.exe` (మరియు DLLలను దాని పక్కన) లోకి
  `<toolchain>\lib\rustlib\x86_64-pc-windows-gnu\bin\self-contained`కాపీ చేయండి. మళ్లీ అమలు చేసినప్పుడు
  దీన్ని ఉంచిన `as.exe` ను మాత్రమే `PATH` పై ఉంచినప్పుడు విఫలమైంది `CreateProcess`.
- MinGW `dlltool` 260 అక్షరాలకంటే పొడవైన పాత్‌లపై విఫలమవుతుంది. బిల్డ్
  అని నివేదిస్తే, `Can't open def file`చిన్నదైన `CARGO_TARGET_DIR`సెట్ చేయండి; ఉదాహరణకు
  `C:\t`. అప్పుడు బైనరీలు దాని బదులు అక్కడ ఉంటాయి `target\debug`.

ఈ దశలు Windows GNU టూల్‌చెయిన్‌కు మాత్రమే వర్తిస్తాయి. Linux, macOS, మరియు MSVC
బిల్డ్‌లను ఈ నమూనా కోసం అమలు చేయలేదు.

## మైగ్రేషన్‌లోని మార్పులు

2025-11-25 కాలం నాటి rmcp 2.x సర్వర్, క్లయింట్ నుంచి ఈ
2026-07-28 నమూనాకు చేసిన మార్పులు ఇవి. 2026-07-28కు మద్దతిచ్చిన మొదటి విడుదల rmcp 3.0.0.

- **క్లయింట్ ప్రారంభం.** rmcp 2.xలో, `client_config.serve(transport)` అమలవుతుంది
  `initialize`, ఆపై `notifications/initialized`. ఈ క్లయింట్ పిలిచేది
  `serve_with_lifecycle` దీనితో
  `ClientLifecycleMode::Discover { preferred_versions: vec![V_2026_07_28] }`.
  ఇది పంపుతుంది `server/discover` మరియు సర్వర్ జాబితా చేసిన మొదటి ప్రాధాన్య వెర్షన్‌ను ఎంచుకుంటుంది
  .
- **హ్యాండ్‌షేక్.** 2025-11-25 సెషన్ ఒక్కసారి నెగోషియేట్ అవుతుంది. 2026-07-28లో
  హ్యాండ్‌షేక్ ఉండదు. ఈ సర్వర్ 2026-07-28ను మాత్రమే జాబితా చేస్తుంది, కాబట్టి rmcp పాత
  `initialize` ను దీనితో తిరస్కరిస్తుంది `-32022`.
- **అభ్యర్థన మెటాడేటా.** 2025-11-25లో, సెషన్ వెర్షన్‌ను మరియు
  సామర్థ్యాలను కలిగి ఉంటుంది. ఇప్పుడు ప్రతి అభ్యర్థనలో `_meta` ప్రోటోకాల్ వెర్షన్‌తో పాటు,
  క్లయింట్ సమాచారం, క్లయింట్ సామర్థ్యాలు ఉంటాయి. మద్దతు లేని
  వెర్షన్‌ను (`-32022`) లేదా లేని ఫీల్డ్‌లను (`-32602`).
- **HTTP.** 2025-11-25 సర్వర్లు ఉపయోగించేవి `Mcp-Session-Id`, ఒక GET స్ట్రీమ్, మరియు
  `with_stateful_mode`. ఈ సర్వర్ సెషన్ హెడర్‌ను పంపదు. ఇది ఉపయోగించేది
  `with_legacy_session_mode(false)` (దీని నుంచి పేరు మార్చబడినది `with_stateful_mode`) మరియు
  `with_stateless_protocol_metadata_required(true)`.
- **సర్వర్ స్థితి.** హ్యాండ్లర్ స్థితి ఒక సెషన్ అంతవరకూ ఉండేది. HTTPలో, rmcp
  ఇప్పుడు ప్రతి అభ్యర్థనకు కొత్త హ్యాండ్లర్‌ను సృష్టిస్తుంది, కాబట్టి బాస్కెట్ స్టోర్ దాని
  బయట ఉంటుంది.
- **టూల్ ఫలితాలు.** `call_tool` గతంలో తిరిగి ఇచ్చేవి `CallToolResult`. ఇప్పుడు అది
  MRTRకు అనుగుణమైనదాన్ని తిరిగి ఇస్తుంది `CallToolResponse`; `.into()` ఒకదాన్ని మారుస్తుంది
  `CallToolResult`.
- **వెర్షన్ విధానం.** గతంలో వెర్షన్ అంతర్లీనంగా నిర్ణయించబడేది. ఇప్పుడు
  `supported_protocol_versions()` మరియు `get_info().with_protocol_version(...)`
  2026-07-28 అని పేర్కొంటాయి. క్లయింట్ ఉపయోగించేది `Discover`, కాదు `Auto`, కాబట్టి పాత పీర్
  నిశ్శబ్దంగా వెర్షన్ తగ్గించబడటం కాదు, లోపంగా పరిగణించబడుతుంది.

ఎలా `Discover` మరియు `Auto` ప్రోటోకాల్‌ను ఎంచుకుంటాయో తెలుసుకోవడానికి, ఈ
[Rust మైగ్రేషన్ కార్డ్‌ను చూడండి](../../../20-migrate-legacy-peer/cards/rust.md). మీరే
మోడ్‌లను పోల్చి చూడటానికి, ఈ `lifecycle` ఉదాహరణను ఒక పీర్‌తో అమలు చేయండి:

```powershell
cargo run --locked --quiet --example lifecycle -- discover target\debug\server
```

ఆశించవలసినవి `CONNECTED after ...: protocol 2026-07-28; tools/list -> Ok(2)`.
మోడ్‌లు ఇవి: `initialize`, `discover`, `auto`, మరియు `auto-pinned`. HTTP
పీర్ కోసం, కమాండ్‌కు బదులుగా `http <url>` ను పాస్ చేయండి.

మూలాలు:

- [rmcp-v3.0.0 విడుదల గమనికలు](https://github.com/modelcontextprotocol/rust-sdk/releases/tag/rmcp-v3.0.0)
  మరియు [RMCP 3.0 మైగ్రేషన్ గైడ్](https://github.com/modelcontextprotocol/rust-sdk/discussions/969)
- [rmcp-v3.12.1 విడుదల](https://github.com/modelcontextprotocol/rust-sdk/releases/tag/rmcp-v3.12.1)
  మరియు దాని [చేంజ్‌లాగ్](https://github.com/modelcontextprotocol/rust-sdk/blob/rmcp-v3.12.1/crates/rmcp/CHANGELOG.md)
- స్పెసిఫికేషన్ [చేంజ్‌లాగ్](https://modelcontextprotocol.io/specification/2026-07-28/changelog),
  [జీవచక్రం](https://modelcontextprotocol.io/specification/2026-07-28/basic/lifecycle),
  మరియు [Streamable HTTP ట్రాన్స్‌పోర్ట్](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**అస్వీకరణ**:
ఈ పత్రం AI అనువాద సేవ [Co-op Translator](https://github.com/Azure/co-op-translator) ఉపయోగించి అనువదించబడింది. మేము ఖచ్చితత్వానికి ప్రయత్నిస్తున్నప్పటికీ, ఆటోమేటెడ్ అనువాదాలు తప్పులు లేదా అసమగ్రతలను కలిగి ఉండవచ్చు. దాని స్వదేశ భాషలో ఉన్న అసలు పత్రాన్ని అధికారం కలిగిన మూలంగా పరిగణించాలి. కీలకమైన సమాచారం కోసం, ప్రొఫెషనల్ మానవ అనువాదాన్ని సిఫారసు చేస్తాము. ఈ అనువాదం ఉపయోగం వల్ల కలిగే ఏవైనా అపార్థాలు లేదా తప్పుదారులు కోసం మేము బాధ్యత వహించము.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->