# Rustలో పాత-పీర్ వ్యాయామం

> ఈ పాఠం లక్ష్యంగా పెట్టుకుంది [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

ఈ Cargo ప్రాజెక్ట్ పాఠంలోని పాత-పీర్/ఆధునిక-పీర్ వ్యాయామాన్ని
అధికారిక Rust SDK, `rmcp` 3.12.1. పరీక్షలు స్తంభింపజేసిన Python పీర్‌లను ప్రారంభించి
[`../python`](../../../../../../03-GettingStarted/20-migrate-legacy-peer/solution/python)ప్రతి rmcp lifecycle modeతో కనెక్ట్ చేసి, రికార్డ్ చేస్తాయి
ప్రతి JSON-RPC సందేశాన్ని. ఏ revision అమలైందో అవి నిరూపిస్తాయి, నిశ్శబ్ద
downgrade జరిగితే విఫలమవుతాయి, అలాగే మద్దతు లేని featureను విఫలమైన దానికంటే భిన్నంగా నివేదిస్తాయి.
ముందుగా [పాఠాన్ని](../../README.md) మరియు
[Rust migration cardను](../../cards/rust.md) చదవండి.

## ముందస్తు అవసరాలు

- Rust 1.100.1 (edition 2024, `rust-version = "1.100"`). ఈ crate
  `rmcp = "=3.12.1"`, మరియు `Cargo.lock` commit చేయబడి ఉంది, కాబట్టి ఎల్లప్పుడూ
  `--locked`.
- లో Python 3.13ను `PATH` గా `python`ఉపయోగించండి. పీర్‌లు ప్రామాణిక లైబ్రరీని మాత్రమే ఉపయోగిస్తాయి,
  కాబట్టి ఏదీ ఇన్‌స్టాల్ చేయాల్సిన అవసరం లేదు. వేరే interpreterను ఉపయోగించడానికి, దాని pathకు `PYTHON`
  environment variableను సెట్ చేయండి.

HTTP పరీక్షలు TLS లేకుండా rmcp యొక్క reqwest transportను ఉపయోగిస్తాయి, కాబట్టి buildకు
C compiler అవసరం లేదు. Windows GNU toolchainలో, పాఠం 17లోని
[Windows GNU toolchain గమనికలను](../../../17-stateless-core/solution/rust/README.md#windows-gnu-toolchain-notes)
అనుసరించండి.

## పరీక్షలను అమలు చేయండి

ఈ ఫోల్డర్‌ నుంచి:

```powershell
cargo test --locked
```

ప్రతి test binaryకి ఒకటి చొప్పున, నాలుగు ఫలిత పంక్తులు కనిపించాలి:

```text
test result: ok. 2 passed; 0 failed; ... (src\lib.rs unit tests)
test result: ok. 2 passed; 0 failed; ... (tests\http.rs)
test result: ok. 4 passed; 0 failed; ... (tests\outcomes.rs)
test result: ok. 5 passed; 0 failed; ... (tests\selection.rs)
```

`tests\selection.rs` దీనికి సుమారు 13 సెకన్లు పడుతుంది, ఎందుకంటే `Auto` 10 సెకన్లు వేచి ఉంటుంది
నిశ్శబ్ద పీర్ కోసం, ఆపై ఫాల్‌బ్యాక్ అవుతుంది. ప్రతి ప్రారంభం సమయ పరిమితిలో నడుస్తుంది,
కాబట్టి పాడైన పీర్ పరీక్షను విఫలం చేస్తుంది, పరీక్షను నిరవధికంగా నిలిపివేయదు.

## ప్రాజెక్ట్‌లో ఏముంది

- [`src/lib.rs`](../../../../../../03-GettingStarted/20-migrate-legacy-peer/solution/rust/src/lib.rs) సహాయకాలు ఇందులో ఉన్నాయి. అవి
  [`probe_client.py`](../../../../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/probe_client.py):
  - `Recording` ఏ rmcp client transportనైనా చుట్టి, ప్రతి సందేశాన్ని
    `Trace`లో వ్రాస్తుంది, అదే `{"dir", "message"}` Python traceల ఆకృతిలో.
  - `connect` అమలు చేస్తుంది `serve_with_lifecycle` లో `tokio::time::timeout`.
  - `refuse_downgrade` rmcp 2026-07-28ను ఎంచుకోకపోతే విఫలమవుతుంది.
  - `prove_revision` మరియు `require_modern` trace ఒక్కటినే బట్టి ఏ
    revision అమలైందో నిర్ణయిస్తాయి.
  - `try_tool` మరియు `try_resources` తిరిగి ఇస్తాయి `ok`, `unsupported`, లేదా `failed`.
  - `check_output` తనిఖీ చేస్తుంది `structuredContent` tool యొక్క
    `outputSchema`తో. ఇందులో `type`, `properties`, `required`, మరియు `items`,
    ఈ పాఠంలోని toolకు ఇది సరిపోతుంది. productionలో పూర్తి JSON Schema validatorను
    ఉపయోగించండి.
- [`tests/selection.rs`](../../../../../../03-GettingStarted/20-migrate-legacy-peer/solution/rust/tests/selection.rs) ఎలా అనేది వివరిస్తుంది `Discover` మరియు `Auto`
  ఒక revisionను ఎంచుకుంటాయి.
- [`tests/http.rs`](../../../../../../03-GettingStarted/20-migrate-legacy-peer/solution/rust/tests/http.rs) Streamable HTTP ప్రత్యుత్తరాలను వివరిస్తుంది.
- [`tests/outcomes.rs`](../../../../../../03-GettingStarted/20-migrate-legacy-peer/solution/rust/tests/outcomes.rs) మద్దతు లేని మరియు విఫలమైన
  ఫలితాలు, అలాగే output schemaను వివరిస్తుంది.

పీర్‌లు ఇవి:

| పీర్ | ప్రవర్తన |
| --- | --- |
| `auth_error_peer.py` తో `WEATHER_TOKEN=let-me-in` | కఠినమైన 2026-07-28 సర్వర్. ఇది `initialize` తో `-32022`ను తిరస్కరిస్తుంది. token లేకపోతే, `get_forecast` తిరిగి ఇస్తుంది `-32010`. |
| `legacy_peer.py --discover-error <reply>` | లోని స్తంభింపజేసిన 2025-11-25 సర్వర్; ఇందులో `tools` సామర్థ్యం మాత్రమే ఉంటుంది. `<reply>` అది ఎలా సమాధానం ఇస్తుందో సెట్ చేస్తుంది `server/discover`. |
| `broken_peer.py --mode silent` | అభ్యర్థనలను చదువుతుంది, కానీ ఎప్పుడూ సమాధానం ఇవ్వదు. |
| `http_peer.py --discover-status <status>` | తో సమాధానమిచ్చే స్తంభింపజేసిన 2025-11-25 Streamable HTTP సర్వర్ `server/discover` తో `<status>`. |

## ప్రతి పరీక్ష నిరూపించేది

| పరీక్ష | అది నిరూపించేది | స్పెసిఫికేషన్ నియమం |
| --- | --- | --- |
| `discover_runs_2026_07_28_against_a_modern_peer` | `Discover` 2026-07-28ను ఎంచుకుంటుంది. wireలో `server/discover`, `tools/list`, `tools/call`ఉంటుంది, కానీ `initialize`. `get_forecast` తిరిగి ఇస్తుంది `structuredContent` దాని `outputSchema`కు సరిపోతుంది, మరియు `require_modern` traceను అంగీకరిస్తుంది. | రెండు కాలాలకు అనుకూలమైన client "**చేయాలి** తో probe చేయాలి `server/discover` ఇతర అభ్యర్థన ఏదైనా పంపే ముందు" ([stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)). |
| `auto_falls_back_where_discover_fails_loudly` | కు వ్యతిరేకంగా `-32601`, `-32602`, మరియు `-32000`, `Discover` మాత్రమే పంపిన తర్వాత పీర్‌ యొక్క errorను తిరిగి ఇస్తుంది `server/discover`. `Auto` పంపుతుంది `initialize` ను 2025-11-25గా ఎంచుకుంటుంది, మరియు `refuse_downgrade` దాన్ని గుర్తిస్తుంది. ఒక `{}` ఫలితం రెండు modeలనూ `ExpectedInitResult`తో ఆపుతుంది. ఆధునిక పీర్‌కు వ్యతిరేకంగా, `Auto` 2026-07-28ను కూడా ఎంచుకుంటుంది. | "ఫాల్‌బ్యాక్ **చేయకూడదు** ఒక నిర్దిష్ట error codeపై ఆధారపడేలా" ([stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)). ఆధునిక-మాత్రమే client పాత సర్వర్‌కు వ్యతిరేకంగా విఫలమవుతుంది: "stdioలో, clientలు **చేయాలి** పంపాలి `server/discover` ముందుగా; దాంతో client నిర్ణయాత్మకంగా విఫలమవుతుంది, ఆపై వినియోగదారుకు అమలు చేయదగిన errorను చూపిస్తుంది" ([versioning](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#backward-compatibility-with-initialization-based-versions)). |
| `unpinned_auto_asks_initialize_for_2026_07_28` | లేకుండా `legacy_version`, ఫాల్‌బ్యాక్ `initialize` 2026-07-28 కోసం అడుగుతుంది, ఇది `ClientConfig` version. పాత పీర్ ఇప్పటికీ 2025-11-25కు సమాధానమిస్తుంది. | SDK ప్రవర్తన. చూడండి [కార్డును](../../cards/rust.md#how-discover-and-auto-select-a-revision). |
| `require_modern_rejects_a_legacy_trace` | tool call విజయవంతమైనప్పటికీ, trace guard 2025-11-25 traceను తిరస్కరిస్తుంది. విఫలమైన `Discover` నిరూపించబడని traceను వదిలేస్తుంది; దానినీ guard తిరస్కరిస్తుంది. | అదే versioning నియమం: అమలు చేయదగిన errorను చూపించాలి; నిశ్శబ్దంగా కొనసాగకూడదు. |
| `silent_peers_are_bounded` | `Auto` 10 సెకన్ల నిశ్శబ్దం తర్వాత ఫాల్‌బ్యాక్ అవుతుంది. `Discover` స్వయంగా ఎప్పటికీ తిరిగి రాదు, కాబట్టి caller యొక్క పరిమితి (ఇక్కడ 3 సెకన్లు) దాన్ని ఆపుతుంది. తర్వాత `Auto` ఫాల్‌బ్యాక్ అవుతుంది, అది `initialize` పై ఎలాంటి పరిమితి లేకుండా వేచి ఉంటుంది; కాబట్టి స్పందించని పీర్‌ను caller పరిమితి మాత్రమే ఆపుతుంది (ఇక్కడ 13 సెకన్లు). | "సహేతుకమైన సమయ పరిమితిలో స్పందించని" పీర్ పాతది ([stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)). |
| `http_401_and_403_stop_both_modes_without_a_fallback` | లో 401 లేదా 403 `server/discover` రెండు modeలనూ ఆపుతుంది; ఇందులో `WWW-Authenticate` నుంచి challenge ఉంటుంది `auth_challenge()`. ఏదీ పంపదు `initialize`. | 401 మరియు 403లు వీటి నుంచి వస్తాయి [authorization](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization), versioning నుంచి కాదు; అందువల్ల అవి కాలానికి సంబంధించిన ఆధారాలు కావు (పాఠ విధానం). |
| `http_empty_400_fails_discover_and_lets_auto_fall_back` | rmcp ఖాళీ 400ను `-32600`. `Discover` గా మారుస్తుంది; `Auto` 2025-11-25కు ఫాల్‌బ్యాక్ అవుతుంది. | రెండు కాలాలకు అనుకూలమైన client "**చేయవచ్చు** ముందుగా ఆధునిక అభ్యర్థనను ప్రయత్నించడం ద్వారా సర్వర్ ఏ కాలాన్ని అమలు చేస్తుందో గుర్తించవచ్చు. దీనిపై `400 Bad Request`, client **చేయాలి** ఫాల్‌బ్యాక్ అవ్వడానికి ముందు response bodyని పరిశీలించాలి" ([Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#backward-compatibility)). |
| `missing_features_are_unsupported_and_never_sent` | పాత పీర్‌కు `resources` సామర్థ్యం లేదు, అలాగే `get_alerts` tool కూడా లేదు. రెండూ `unsupported`వు, మరియు wireలో `resources/list` మరియు ఒక్క `tools/call`మాత్రమే ఉన్నాయి, `get_forecast`. | రెండు పక్షాలూ **తప్పనిసరిగా** "విజయవంతంగా చర్చించి అంగీకరించిన సామర్థ్యాలనే ఉపయోగించాలి" ([2025-11-25 lifecycle](https://modelcontextprotocol.io/specification/2025-11-25/basic/lifecycle#operation)). |
| `a_call_error_is_a_failure_not_a_downgrade` | token లేకుండా, `get_forecast` తిరిగి ఇస్తుంది `-32010`. ఫలితం `failed`గా ఉంటుంది, client 2026-07-28లోనే ఉంటుంది, మరియు ఏదీ పంపదు `initialize`, రెండు modeలలోనూ. | ఏ కాలమో probe మాత్రమే నిర్ణయిస్తుంది. విఫలమైన call అనేది పరిశీలించలేకపోవడమే (పాఠ విధానం). |
| `a_guarded_discover_fails_both_modes` | పీర్ తిరస్కరించినప్పుడు `server/discover` తో `-32010`, `Discover` తిరిగి ఇస్తుంది `-32010`. `Auto` దాన్ని పాతదిగా పరిగణించి, పంపుతుంది `initialize`, మరియు తిరిగి ఇస్తుంది `LegacyFallbackFailed` తో `-32010` మరియు కఠినమైన పీర్‌ యొక్క `-32022`. | గుర్తించబడిన ఆధునిక error కాకుండా మరేదైనా "పాత సర్వర్‌ను గుర్తిస్తుంది" ([versioning](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#backward-compatibility-with-initialization-based-versions)). అనుమతి సంబంధిత error వచ్చినప్పుడు పాఠ విధానం ఫాల్‌బ్యాక్ అవ్వదు; Rustలో, దాని కోసం `Discover` ను ఉపయోగించండి. |
| `output_that_breaks_the_schema_is_a_failure` | తో `--bad-output`, rmcp యొక్క `call_tool` తప్పు `structuredContent` ను విజయంగా పరిగణిస్తుంది. `try_tool` నివేదిస్తుంది `failed`, రెండు కాలాల్లోనూ. | "సర్వర్లు **తప్పనిసరిగా** ఈ schemaకు అనుగుణమైన నిర్మిత ఫలితాలను అందించాలి. Clientలు **చేయాలి** ఈ schemaకు అనుగుణంగా నిర్మిత ఫలితాలను ధృవీకరించాలి" ([tools](https://modelcontextprotocol.io/specification/2026-07-28/server/tools)). |

లోని రెండు unit testలు `src/lib.rs` తనిఖీ చేస్తాయి `check_output` మరియు
`prove_revision` 2026-07-28 `_meta` version లేని అభ్యర్థనను గుర్తిస్తుంది.

## rmcp ఏమి చేస్తుంది, ఏమి చేయదు

rmcp 3.12.1లో ఈ ప్రవర్తనలను గమనించాము. Source పంక్తులు ఇక్కడ ఉన్నాయి:
[Rust migration card](../../cards/rust.md).

- `Discover` ఎప్పుడూ ఫాల్‌బ్యాక్ అవ్వదు. ఇది పీర్ యొక్క errorను తిరిగి ఇస్తుంది; దీనికి స్వంతంగా
  సమయ పరిమితి లేదు.
- `Auto` ఆధునిక
  errorలు `-32022`, `-32021`మరియు `-32020`మినహా, probeకు వచ్చిన ఏ JSON-RPC errorపైనైనా ఫాల్‌బ్యాక్ అవుతుంది. పరీక్షలు దీన్ని `-32601`,
  `-32602`, `-32000`, `-32600` (HTTP)లో, అలాగే `-32010`లోనూ చూపిస్తాయి. ఇది ఫాల్‌బ్యాక్ అవుతుంది
  10 సెకన్ల నిశ్శబ్దం తర్వాత కూడా. ఆ సమయ పరిమితిని కాన్ఫిగర్ చేయలేరు.
- తర్వాత `Auto` ఫాల్‌బ్యాక్ అవుతుంది, `initialize` అభ్యర్థనకు సమయ పరిమితి ఉండదు. చుట్టండి
  ప్రారంభాన్ని `tokio::time::timeout` రెండు modeలలోనూ.
- ఒక విజయవంతమైన ప్రతిస్పందన, అది `DiscoverResult`కాకపోతే, ఉదాహరణకు `{}`రెండు modeలనూ ఆపుతుంది
  తో `ExpectedInitResult`. పాఠంలోని stdio పట్టిక ఆ ప్రతిస్పందనను
  పాతదిగా పరిగణిస్తుంది, కాబట్టి `Auto` ఫాల్‌బ్యాక్ అవ్వడానికి అనుమతి ఉన్న చోట కూడా ఫాల్‌బ్యాక్ అవ్వదు.
- HTTP ద్వారా, 401 లేదా 403 transport errorగానే ఉంటుంది, కాబట్టి `Auto` కు
  downgrade జరగదు. `auth_challenge()` తిరిగి ఇస్తుంది `WWW-Authenticate` విలువను రెండింటికీ,
  కానీ `is_authorization_required()` అనేది `true` 401కు మాత్రమే.
- rmcp తనిఖీ చేయదు `structuredContent` కు వ్యతిరేకంగా `outputSchema` పై
  client. దీన్ని మీరే ధృవీకరించండి, అలాగే `try_tool` కూడా అలాగే చేస్తుంది.

## ధృవీకరించబడలేదు

- **ఇతర ప్లాట్‌ఫారమ్‌లు.** తో Windowsలో మాత్రమే పరీక్షలను అమలు చేశాము
  `x86_64-pc-windows-gnu` toolchain. Linux, macOS, మరియు MSVC buildలను
  అమలు చేయలేదు.
- **Formatting మరియు lintలు.** `rustfmt` మరియు `clippy` ధృవీకరణ toolchainలో ఇన్‌స్టాల్ చేయబడలేదు, కాబట్టి
  మరియు `cargo fmt --check` ను `cargo clippy` అమలు చేయలేదు.
  అమలు చేయలేదు.
- **చేర్చనివి.** పరీక్షలు ఒక `-32022` retry,
  `-32020` లేదా `-32021` probeపై, MRTR `input_required` రౌండ్‌లు, లేదా
  Tasks extensionను పరీక్షించవు. ఈ పాఠంలోని స్తంభింపజేసిన పీర్ ఆ ప్రత్యుత్తరాలను ఏవీ ఉత్పత్తి చేయదు.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**అస్వీకరణ**:
ఈ పత్రం AI అనువాద సేవ [Co-op Translator](https://github.com/Azure/co-op-translator) ఉపయోగించి అనువదించబడింది. మేము ఖచ్చితత్వానికి ప్రయత్నిస్తున్నప్పటికీ, ఆటోమేటెడ్ అనువాదాలు తప్పులు లేదా అసమగ్రతలను కలిగి ఉండవచ్చు. దాని స్వదేశ భాషలో ఉన్న అసలు పత్రాన్ని అధికారం కలిగిన మూలంగా పరిగణించాలి. కీలకమైన సమాచారం కోసం, ప్రొఫెషనల్ మానవ అనువాదాన్ని సిఫారసు చేస్తాము. ఈ అనువాదం ఉపయోగం వల్ల కలిగే ఏవైనా అపార్థాలు లేదా తప్పుదారులు కోసం మేము బాధ్యత వహించము.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->