# Rust‌లో స్టేట్‌లెస్ కోర్

> ఈ పాఠం లక్ష్యంగా పెట్టుకున్నది [MCP స్పెసిఫికేషన్ 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

డిస్కవరీ, ప్రతి కాల్‌కు సంబంధించిన మెటాడేటా, స్పష్టమైన హ్యాండిళ్లు, అలాగే ప్రతిరూపాల మధ్య
అధికారిక Rust SDKతో ఆథరైజేషన్ (`rmcp`).
[పాఠం మరియు స్థానిక-మాత్రమే ఐడెంటిటీ హెచ్చరికను](../../README.md) HTTP
మోడ్‌ను అమలు చేయడానికి ముందు చదవండి. ఈ పోర్ట్‌లో Python, TypeScript, మరియు C
పరిష్కారాల మాదిరిగానే టూల్స్, వైర్ ప్రవర్తన, పరీక్షలు ఉన్నాయి.# పరిష్కారాలు.

## ముందస్తు అవసరాలు మరియు సెటప్

Rust 1.100.1ను ఉపయోగించండి (ఎడిషన్ 2024, `rust-version = "1.100"`). క్రేట్‌లో
`rmcp = "=3.12.1"`; `Cargo.lock` కమిట్ చేయబడింది, కాబట్టి ఎల్లప్పుడూ `--locked`ను పాస్ చేయండి. ఈ
డైరెక్టరీలో:

```powershell
cargo build --locked
```

క్లయింట్‌ను అమలు చేయడానికి ముందు బిల్డ్ చేయండి: ఇది పక్కనే ఉన్న `server` బైనరీని
అదే `target` ఫోల్డర్ నుంచి ప్రారంభిస్తుంది. Python 3.13.17తో `mcp==2.3.0` అవసరం, అది
లోని భాగస్వామ్య ప్రోటోకాల్ పరీక్షల కోసం మాత్రమే [ధృవీకరించండి](#verify).

## అమలు చేయండి

```powershell
cargo run --locked --quiet --bin client
```

ఆశించిన అవుట్‌పుట్:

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

అదే పంక్తులు కనిపిస్తాయి; అయితే `Created on A; continued on B` (క్రమం
తారుమారు కావచ్చు). Ctrl+Cతో సర్వర్‌ను ఆపండి.

## ధృవీకరించండి

ఈ ఫోల్డర్‌లో నుంచి, `cargo build --locked`తర్వాత వీటిని అమలు చేయండి. macOS లేదా Linuxలో,
ను ఉపయోగించండి `target/debug/server`.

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

ఆశించేది `4 passed` (యూనిట్) మరియు `2 passed` (`tests/wire.rs`) Cargo నుంచి, ఐదు
ప్రోటోకాల్ పరీక్షలు విజయవంతం, ఒక ట్రాన్స్‌క్రిప్ట్ పరీక్ష విజయవంతం (వైర్ దశలు), మరియు రెండు
జాబితా చేసిన టూల్స్. ఫలితంలో `tools/call` ఒక `basket_id` మరియు
`"replica": "stdio"`.

నిర్మించిన బైనరీని Python హార్నెస్‌లకు సూచించండి, `cargo run`ను కాదు. ప్రతి హార్నెస్
ప్రతి ప్రత్యుత్తరం కోసం 15 సెకన్లు వేచి ఉంటుంది; చల్లని `cargo run` కంపైల్ కూడా
ఆ గడువులో లెక్కించబడుతుంది.

## ఇక్కడ rmcp ఏమి చేస్తుంది, ఏమి చేయదు

ఈ నమూనాలో అదనపు కోడ్ లేకుండానే rmcp 3.12.1 అందించేవి:

- `server/discover` మరియు ప్రతి అభ్యర్థనకు సంబంధించిన `_meta` తనిఖీలు. మద్దతు లేని వెర్షన్
  ను తిరిగి ఇస్తుంది `-32022`; మెటాడేటా లేనప్పుడు తిరిగి ఇచ్చేది `-32602`
  (`crates/rmcp/src/handler/server.rs`, `validate_request_meta`).
- `resultType: "complete"`, క్యాష్-హింట్ ఫీల్డ్‌లు, మరియు `Mcp-Method`/`Mcp-Name`
  హెడర్ ధృవీకరణ (`-32020`).
- క్లయింట్ లైఫ్‌సైకిల్, ప్రతి అభ్యర్థనకు సంబంధించిన మెటాడేటా, లోని MRTR రౌండ్‌లు
  `RunningService::call_tool`, మరియు ప్రామాణిక HTTP హెడర్‌లు.
- లూప్‌బ్యాక్ `Host` మరియు `Origin` తనిఖీలు; కేవలం `localhost` మరియు `127.0.0.1` ఆరిజిన్‌లు
  HTTPను ఉపయోగించేవి మాత్రమే ఆమోదించబడతాయి.

ఈ నమూనా అమలు చేసేవి:

- **టూల్ క్రమం.** `ToolRouter::list_all()` టూల్స్‌ను పేర్ల వారీగా క్రమబద్ధం చేస్తుంది
  (`handler/server/router/tool.rs`), అందువల్ల `list_tools` ను చేతితో రాస్తారు, తద్వారా
  `create_basket` కు ముందు `add_document`ఉంటుంది. ఇది `ttlMs: 0` మరియు
  `cacheScope: "private"`.
- **ఉద్దేశపూర్వకమైన `1900-01-01` ప్రోబ్.** STDIOపై, ఒక అభ్యర్థన కోసం క్లయింట్ దీనిని భర్తీ చేస్తుంది
  `_meta` తో `PeerRequestOptions::with_meta`. HTTPపై, ఇది
  ముడి POSTను పంపుతుంది: SDK ట్రాన్స్‌పోర్ట్ జతచేసేది `Mcp-Method` కేవలం
  2026-07-28 లేదా తదుపరి వెర్షన్‌ల కోసం (`transport/streamable_http_client.rs`,
  `build_request_headers`).
- **ఐడెంటిటీ, ప్రతిరూపాలు, మరియు గేట్‌వే.** axum మిడిల్‌వేర్ ఈ క్రింది వాటిని అమలు చేస్తుంది
  బోధనా టోకెన్‌లను, అలాగే లూప్‌బ్యాక్ ఆరిజిన్‌లను మాత్రమే ఆమోదిస్తుంది. rmcp HTTP అభ్యర్థనను అభ్యర్థన కాంటెక్స్ట్‌లోకి కాపీ చేస్తుంది; అందువల్ల హ్యాండ్లర్ కాలర్‌ను చదువుతుంది.
  `Parts` రెండు ప్రతిరూపాలు, రౌండ్-రాబిన్ గేట్‌వే rmcpవి కాదు, axumవి.
  హ్యాండిళ్లు
- **స్టోర్, 24-బైట్ యాదృచ్ఛిక హ్యాండిళ్లు, ఐదు నిమిషాల గడువు, మరియు.** 100 బాస్కెట్‌ల పరిమితి
  లో ఉన్నాయి; ఇవి ఒక `Store`ద్వారా పంచుకోబడతాయి `Arc`.

ఈ నమూనా రిసోర్సులను బహిర్గతం చేయదు, కాబట్టి అది తనిఖీ చేయదు `resources/read`
లేని రిసోర్స్ కోసం `-32602` ను తిరిగి ఇస్తుందో లేదో. ఇది MRTR
`input_required` ఫలితాలు, `subscriptions/listen`, లేదా Tasks ఎక్స్‌టెన్షన్‌ను కూడా పరీక్షించదు. rmcp
వీటన్నింటికీ టైప్‌లను కలిగి ఉంది, కానీ ఈ పాఠం వాటిని ధృవీకరించదు.

### Windows GNU టూల్‌చెయిన్ గమనికలు

మేము ధృవీకరించినది `x86_64-pc-windows-gnu`తో; ఎందుకంటే MSVC టూల్‌చెయిన్‌కు
Visual Studio Build Tools అవసరం. GNU టూల్‌చెయిన్‌తో:

- ఈ `windows-link` డిపెండెన్సీకి `dlltool`అవసరం; దానికి అసెంబ్లర్ కావాలి
  (`as.exe`) దాన్ని Rust GNU టూల్‌చెయిన్ అందించదు. టూల్‌చెయిన్‌లోని
  `dlltool` దీన్ని అమలు చేస్తుంది `as` తన స్వంత ఫోల్డర్ నుంచి, `PATH`నుంచి కాదు; కాబట్టి MinGW-w64
  binutils `as.exe` (మరియు DLLలను దాని పక్కన) కు కాపీ చేయండి. మళ్లీ అమలు
  `<toolchain>\lib\rustlib\x86_64-pc-windows-gnu\bin\self-contained`చేయడం
  ను ఉంచినప్పుడు `as.exe` పై మాత్రమే `PATH` తో విఫలమైంది `CreateProcess`.
- MinGW `dlltool` 260 అక్షరాల కంటే పొడవైన పాత్‌ల వద్ద విఫలమవుతుంది. బిల్డ్
  అని నివేదిస్తే `Can't open def file`, చిన్న `CARGO_TARGET_DIR`ను సెట్ చేయండి, ఉదాహరణకు
  `C:\t`. అప్పుడు బైనరీలు `target\debug`.

లో కాకుండా అక్కడ ఉంటాయి. ఈ దశలు Windows GNU టూల్‌చెయిన్‌కు మాత్రమే వర్తిస్తాయి. Linux, macOS, మరియు MSVC
బిల్డ్‌లను ఈ నమూనా కోసం అమలు చేయలేదు.

## మైగ్రేషన్‌లో తేడాలు

2025-11-25 కాలానికి చెందిన rmcp 2.x సర్వర్, క్లయింట్ నుంచి ఈ
2026-07-28 నమూనాకు చేసిన మార్పులు ఇవి. 2026-07-28 మద్దతు కలిగిన మొదటి విడుదల rmcp 3.0.0.

- **క్లయింట్ ప్రారంభం.** rmcp 2.xలో, `client_config.serve(transport)` అమలు చేస్తుంది
  `initialize`, ఆ తర్వాత `notifications/initialized`. ఈ క్లయింట్
  `serve_with_lifecycle` ను
  `ClientLifecycleMode::Discover { preferred_versions: vec![V_2026_07_28] }`.
  తో పిలుస్తుంది. ఇది `server/discover` ను పంపి, సర్వర్ జాబితా చేసిన ప్రాధాన్య వెర్షన్‌లలో మొదటిదాన్ని ఎంచుకుంటుంది.
  హ్యాండ్‌షేక్
- **2025-11-25 సెషన్‌ను ఒకసారి చర్చించి నిర్ణయిస్తారు. 2026-07-28లో.** హ్యాండ్‌షేక్ లేదు. ఈ సర్వర్ 2026-07-28ను మాత్రమే జాబితా చేస్తుంది, కాబట్టి rmcp పాత
  ను తిరస్కరిస్తుంది
  `initialize` తో `-32022`.
- **అభ్యర్థన మెటాడేటా.** 2025-11-25లో, సెషన్ వెర్షన్‌ను మరియు
  సామర్థ్యాలను కలిగి ఉంటుంది. ఇప్పుడు ప్రతి అభ్యర్థనలో `_meta` ప్రోటోకాల్ వెర్షన్‌తో పాటు,
  క్లయింట్ సమాచారం, క్లయింట్ సామర్థ్యాలు ఉంటాయి. మద్దతు లేని
  వెర్షన్‌ను (`-32022`) లేదా లేని ఫీల్డ్‌లను సర్వర్ తిరస్కరిస్తుంది (`-32602`).
- **HTTP.** 2025-11-25 సర్వర్‌లు ఉపయోగించేవి `Mcp-Session-Id`, ఒక GET స్ట్రీమ్, మరియు
  `with_stateful_mode`. ఈ సర్వర్ సెషన్ హెడర్‌ను పంపదు. ఇది ఉపయోగించేది
  `with_legacy_session_mode(false)` (దీని పేరు మార్చబడినది `with_stateful_mode`) మరియు
  `with_stateless_protocol_metadata_required(true)`.
- **సర్వర్ స్థితి.** హ్యాండ్లర్ స్థితి ఒక సెషన్ వరకే ఉండేది. HTTPపై, rmcp
  ఇప్పుడు ప్రతి అభ్యర్థనకు కొత్త హ్యాండ్లర్‌ను సృష్టిస్తుంది; కాబట్టి బాస్కెట్ స్టోర్ దాని వెలుపల ఉంటుంది
  .
- **టూల్ ఫలితాలు.** `call_tool` గతంలో తిరిగి ఇచ్చేవి `CallToolResult`. ఇప్పుడు ఇది
  MRTRను పరిగణించే `CallToolResponse`; `.into()` ను తిరిగి ఇస్తుంది
  `CallToolResult`.
- **వెర్షన్ విధానం.** గతంలో వెర్షన్ అంతర్లీనంగా నిర్ణయించబడేది. ఇప్పుడు
  `supported_protocol_versions()` మరియు `get_info().with_protocol_version(...)`
  2026-07-28 అని సూచిస్తాయి. క్లయింట్ ఉపయోగించేది `Discover`, `Auto`ను కాదు; కాబట్టి పాత పీర్
  నిశ్శబ్దంగా పాత వెర్షన్‌కు తగ్గించబడకుండా, లోపంగా పరిగణించబడుతుంది.

ఎలా `Discover` మరియు `Auto` ప్రోటోకాల్‌ను ఎంచుకుంటాయో తెలుసుకోవడానికి, చూడండి
[Rust మైగ్రేషన్ కార్డ్](../../../20-migrate-legacy-peer/cards/rust.md). మీరే
మోడ్‌లను పోల్చి చూడటానికి, ఈ `lifecycle` ఉదాహరణను పీర్‌తో అమలు చేయండి:

```powershell
cargo run --locked --quiet --example lifecycle -- discover target\debug\server
```

ఆశించేది `CONNECTED after ...: protocol 2026-07-28; tools/list -> Ok(2)`.
మోడ్‌లు `initialize`, `discover`, `auto`మరియు `auto-pinned`గా ఉంటాయి. HTTP
పీర్ కోసం, ఒక కమాండ్‌కు బదులుగా `http <url>` ను పాస్ చేయండి.

మూలాలు:

- [rmcp-v3.0.0 విడుదల గమనికలు](https://github.com/modelcontextprotocol/rust-sdk/releases/tag/rmcp-v3.0.0)
  మరియు [RMCP 3.0 మైగ్రేషన్ గైడ్](https://github.com/modelcontextprotocol/rust-sdk/discussions/969)
- [rmcp-v3.12.1 విడుదల](https://github.com/modelcontextprotocol/rust-sdk/releases/tag/rmcp-v3.12.1)
  మరియు దాని [చేంజ్‌లాగ్](https://github.com/modelcontextprotocol/rust-sdk/blob/rmcp-v3.12.1/crates/rmcp/CHANGELOG.md)
- స్పెసిఫికేషన్ [చేంజ్‌లాగ్](https://modelcontextprotocol.io/specification/2026-07-28/changelog),
  [లైఫ్‌సైకిల్](https://modelcontextprotocol.io/specification/2026-07-28/basic/lifecycle),
  మరియు [Streamable HTTP ట్రాన్స్‌పోర్ట్](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**అస్వీకరణ**:
ఈ పత్రం AI అనువాద సేవ [Co-op Translator](https://github.com/Azure/co-op-translator) ఉపయోగించి అనువదించబడింది. మేము ఖచ్చితత్వానికి ప్రయత్నిస్తున్నప్పటికీ, ఆటోమేటెడ్ అనువాదాలు తప్పులు లేదా అసమగ్రతలను కలిగి ఉండవచ్చు. దాని స్వదేశ భాషలో ఉన్న అసలు పత్రాన్ని అధికారం కలిగిన మూలంగా పరిగణించాలి. కీలకమైన సమాచారం కోసం, ప్రొఫెషనల్ మానవ అనువాదాన్ని సిఫారసు చేస్తాము. ఈ అనువాదం ఉపయోగం వల్ల కలిగే ఏవైనా అపార్థాలు లేదా తప్పుదారులు కోసం మేము బాధ్యత వహించము.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->