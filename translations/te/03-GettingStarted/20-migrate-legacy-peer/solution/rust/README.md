# Rustలో పాత-పీర్ వ్యాయామం

> ఈ పాఠం లక్ష్యంగా పెట్టుకున్నది [MCP స్పెసిఫికేషన్ 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

ఈ Cargo ప్రాజెక్ట్ పాఠంలోని పాత-పీర్/ఆధునిక-పీర్ వ్యాయామాన్ని
అధికారిక Rust SDKతో `rmcp` 3.12.1. పరీక్షలు స్థిరపరచిన Python పీర్‌లను ప్రారంభించి
[`../python`](../../../../../../03-GettingStarted/20-migrate-legacy-peer/solution/python)ప్రతి rmcp లైఫ్‌సైకిల్ మోడ్‌తో కనెక్ట్ చేసి, రికార్డ్ చేస్తాయి
ప్రతి JSON-RPC సందేశాన్ని. ఏ రివిజన్ నడిచిందో అవి నిరూపిస్తాయి, నిశ్శబ్ద
డౌన్‌గ్రేడ్ జరిగితే విఫలమవుతాయి, అలాగే మద్దతు లేని ఫీచర్‌ను విఫలమైన ఫీచర్‌ నుంచి వేరుగా నివేదిస్తాయి.
ముందుగా చదవండి [పాఠాన్ని](../../README.md) మరియు
[Rust మైగ్రేషన్ కార్డ్‌ను](../../cards/rust.md) చదవండి.

## అవసరాలు

- Rust 1.100.1 (ఎడిషన్ 2024, `rust-version = "1.100"`). ఈ క్రేట్
  `rmcp = "=3.12.1"`ను నిర్దిష్టంగా ఉపయోగిస్తుంది, అలాగే `Cargo.lock` కమిట్ చేయబడింది, కాబట్టి ఎల్లప్పుడూ పాస్ చేయండి
  `--locked`.
- లో Python 3.13 `PATH` గా `python`. పీర్‌లు ప్రామాణిక లైబ్రరీని మాత్రమే ఉపయోగిస్తాయి,
  కాబట్టి ఇన్‌స్టాల్ చేయడానికి ఏమీ లేదు. వేరే ఇంటర్‌ప్రెటర్ ఉపయోగించాలంటే, దాని పాత్‌ను ఈ `PYTHON`
  ఎన్విరాన్‌మెంట్ వేరియబుల్‌కు సెట్ చేయండి.

HTTP పరీక్షలు TLS లేకుండా rmcp యొక్క reqwest ట్రాన్స్‌పోర్ట్‌ను ఉపయోగిస్తాయి, కాబట్టి బిల్డ్‌కు
C కంపైలర్ అవసరం లేదు. Windows GNU టూల్‌చెయిన్‌లో, పాఠం 17లోని
[Windows GNU టూల్‌చెయిన్ సూచనలను](../../../17-stateless-core/solution/rust/README.md#windows-gnu-toolchain-notes)
అనుసరించండి.

## పరీక్షలను అమలు చేయండి

ఈ ఫోల్డర్ నుంచి:

```powershell
cargo test --locked
```

ప్రతి టెస్ట్ బైనరీకి ఒకటి చొప్పున, నాలుగు ఫలిత పంక్తులు రావాలి:

```text
test result: ok. 2 passed; 0 failed; ... (src\lib.rs unit tests)
test result: ok. 2 passed; 0 failed; ... (tests\http.rs)
test result: ok. 4 passed; 0 failed; ... (tests\outcomes.rs)
test result: ok. 5 passed; 0 failed; ... (tests\selection.rs)
```

`tests\selection.rs` సుమారు 13 సెకన్లు పడుతుంది, ఎందుకంటే `Auto` 10 సెకన్లు వేచి ఉంటుంది
నిశ్శబ్ద పీర్ కోసం, ఆపై ఫాల్‌బ్యాక్ అవుతుంది. ప్రతి ప్రారంభం సమయ పరిమితిలో నడుస్తుంది,
కాబట్టి విఫలమైన పీర్ పరీక్షను నిలిపివేయకుండా, దాన్ని విఫలం చేస్తుంది.

## ప్రాజెక్ట్‌లో ఏముంది

- [`src/lib.rs`](../../../../../../03-GettingStarted/20-migrate-legacy-peer/solution/rust/src/lib.rs) లో సహాయకాలు ఉన్నాయి. అవి
  [`probe_client.py`](../../../../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/probe_client.py):
  - `Recording` ఏదైనా rmcp క్లయింట్ ట్రాన్స్‌పోర్ట్‌ను చుట్టి, ప్రతి సందేశాన్ని ఒక
    `Trace`లో వ్రాస్తుంది; ఇది `{"dir", "message"}` Python ట్రేస్‌ల మాదిరిగానే ఉంటుంది.
  - `connect` పిలుస్తుంది `serve_with_lifecycle` లో `tokio::time::timeout`.
  - `refuse_downgrade` rmcp 2026-07-28ను ఎంచుకోకపోతే విఫలమవుతుంది.
  - `prove_revision` మరియు `require_modern` ట్రేస్‌ను మాత్రమే చూసి ఏ
    రివిజన్ నడిచిందో నిర్ణయిస్తాయి.
  - `try_tool` మరియు `try_resources` తిరిగి ఇస్తాయి `ok`, `unsupported`, లేదా `failed`.
  - `check_output` తనిఖీ చేస్తుంది `structuredContent` టూల్‌కి చెందిన
    `outputSchema`తో. ఇది `type`, `properties`, `required`, మరియు `items`,
    ఈ పాఠంలోని టూల్‌కు సరిపోతుంది. ప్రొడక్షన్‌లో పూర్తి JSON Schema వాలిడేటర్‌ను
    ఉపయోగించండి.
- [`tests/selection.rs`](../../../../../../03-GettingStarted/20-migrate-legacy-peer/solution/rust/tests/selection.rs) ఎలా అనేది వివరిస్తుంది `Discover` మరియు ఒక రివిజన్‌ను ఎంచుకుంటాయి. `Auto`
  రివిజన్‌ను ఎంచుకోవడం గురించి వివరిస్తుంది.
- [`tests/http.rs`](../../../../../../03-GettingStarted/20-migrate-legacy-peer/solution/rust/tests/http.rs) Streamable HTTP ప్రత్యుత్తరాలను వివరిస్తుంది.
- [`tests/outcomes.rs`](../../../../../../03-GettingStarted/20-migrate-legacy-peer/solution/rust/tests/outcomes.rs) మద్దతు లేని మరియు విఫలమైన
  ఫలితాలను, అవుట్‌పుట్ స్కీమాను వివరిస్తుంది.

పీర్‌లు ఇవి:

| పీర్ | ప్రవర్తన |
| --- | --- |
| `auth_error_peer.py` తో `WEATHER_TOKEN=let-me-in` | కఠినమైన 2026-07-28 సర్వర్. ఇది `initialize` ను తిరస్కరిస్తుంది `-32022`తో. టోకెన్ లేకపోతే, `get_forecast` తిరిగి ఇస్తుంది `-32010`. |
| `legacy_peer.py --discover-error <reply>` | స్థిరపరచిన 2025-11-25 సర్వర్; ఇందులో `tools` సామర్థ్యం మాత్రమే ఉంది. `<reply>` ఇది ఎలా సమాధానం ఇస్తుందో నిర్ణయిస్తుంది `server/discover`. |
| `broken_peer.py --mode silent` | అభ్యర్థనలను చదివి, ఎప్పుడూ సమాధానం ఇవ్వదు. |
| `http_peer.py --discover-status <status>` | స్థిరపరచిన 2025-11-25 Streamable HTTP సర్వర్; ఇది సమాధానం ఇస్తుంది `server/discover` తో `<status>`. |

## ప్రతి పరీక్ష ఏమి నిరూపిస్తుంది

| పరీక్ష | అది నిరూపించేది | స్పెక్ నియమం |
| --- | --- | --- |
| `discover_runs_2026_07_28_against_a_modern_peer` | `Discover` 2026-07-28ను ఎంచుకుంటుంది. వైర్‌లో `server/discover`, `tools/list`, `tools/call`ఉంటుంది; `initialize`. `get_forecast` తిరిగి ఇస్తుంది `structuredContent` దాని `outputSchema`కు సరిపోతుంది, అలాగే `require_modern` ట్రేస్‌ను అంగీకరిస్తుంది. | రెండు యుగాల క్లయింట్ "**చేయాలి** తో ప్రోబ్ చేయడం `server/discover` ఇతర అభ్యర్థన ఏదైనా పంపే ముందు" ([stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)). |
| `auto_falls_back_where_discover_fails_loudly` | కు వ్యతిరేకంగా `-32601`, `-32602`, మరియు `-32000`, `Discover` పీర్ లోపాన్ని తిరిగి ఇస్తుంది; పంపేది `server/discover`. `Auto` మాత్రమే `initialize` 2025-11-25 వద్ద, 2025-11-25ను ఎంచుకుంటుంది, అలాగే `refuse_downgrade` దాన్ని గుర్తిస్తుంది. ఒక `{}` ఫలితం రెండు మోడ్‌లనూ నిలిపివేస్తుంది `ExpectedInitResult`. ఆధునిక పీర్‌కు వ్యతిరేకంగా, `Auto` 2026-07-28ను కూడా ఎంచుకుంటుంది. | "ఫాల్‌బ్యాక్ **కూడదు** ఒక నిర్దిష్ట ఎర్రర్ కోడ్‌పైనే ఆధారపడటం" ([stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)). పాత సర్వర్‌కు వ్యతిరేకంగా ఆధునిక-మాత్రమే క్లయింట్ విఫలమవుతుంది: "stdioలో, క్లయింట్లు **చేయాలి** పంపడం `server/discover` ముందుగా, తద్వారా నిర్ణయాత్మకంగా విఫలమవుతుంది; ఆపై క్లయింట్ వినియోగదారునికి చర్య తీసుకోదగిన లోపాన్ని చూపిస్తుంది" ([వర్షనింగ్](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#backward-compatibility-with-initialization-based-versions)). |
| `unpinned_auto_asks_initialize_for_2026_07_28` | లేకుండా `legacy_version`, ఫాల్‌బ్యాక్ `initialize` 2026-07-28ను అడుగుతుంది; `ClientConfig` లెగసీ పీర్ ఇప్పటికీ 2025-11-25కు సమాధానం ఇస్తుంది. | SDK ప్రవర్తన. చూడండి [కార్డ్‌ను](../../cards/rust.md#how-discover-and-auto-select-a-revision). |
| `require_modern_rejects_a_legacy_trace` | టూల్ కాల్ పనిచేసినప్పటికీ, ట్రేస్ గార్డ్ 2025-11-25 ట్రేస్‌ను తిరస్కరిస్తుంది. విఫలమైన `Discover` నిరూపించబడని ట్రేస్‌ను వదిలేస్తుంది; దాన్నీ గార్డ్ తిరస్కరిస్తుంది. | అదే వర్షనింగ్ నియమం: చర్య తీసుకోదగిన లోపాన్ని చూపించండి; నిశ్శబ్దంగా కొనసాగవద్దు. |
| `silent_peers_are_bounded` | `Auto` 10 సెకన్ల నిశ్శబ్దం తర్వాత ఫాల్‌బ్యాక్ అవుతుంది. `Discover` స్వయంగా ఎప్పటికీ తిరిగి రాదు, కాబట్టి కాలర్ యొక్క పరిమితి (ఇక్కడ 3 సెకన్లు) దాన్ని ఆపుతుంది. తర్వాత `Auto` ఫాల్‌బ్యాక్ అయినప్పుడు, అది వేచి ఉంటుంది `initialize` దానికి స్వంత పరిమితి లేదు; కాబట్టి స్పందించని పీర్‌ను కాలర్ పరిమితి మాత్రమే ఆపుతుంది (ఇక్కడ 13 సెకన్లు). | "సహేతుకమైన గడువులో స్పందించని" పీర్ లెగసీ పీర్ ([stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)). |
| `http_401_and_403_stop_both_modes_without_a_fallback` | పై 401 లేదా 403 `server/discover` రెండు మోడ్‌లనూ ఆపుతుంది; `WWW-Authenticate` నుండి వచ్చిన ఛాలెంజ్‌తో `auth_challenge()`. ఏదీ పంపదు `initialize`. | 401, 403లు వీటి నుంచి వస్తాయి [అధికారీకరణ](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization), వర్షనింగ్ నుంచి కాదు; కాబట్టి అవి యుగానికి ఆధారం కావు (పాఠం విధానం). |
| `http_empty_400_fails_discover_and_lets_auto_fall_back` | ఖాళీ 400ను rmcp ఇలా మారుస్తుంది `-32600`. `Discover` దాన్ని తిరిగి ఇస్తుంది; `Auto` 2025-11-25కు ఫాల్‌బ్యాక్ అవుతుంది. | రెండు యుగాల క్లయింట్ "**చేయవచ్చు** ముందుగా ఆధునిక అభ్యర్థనను ప్రయత్నించి, సర్వర్ అమలు చేస్తున్న యుగాన్ని గుర్తించడం. దీనిపై `400 Bad Request`, క్లయింట్ **చేయాలి** ఫాల్‌బ్యాక్ అయ్యే ముందు ప్రతిస్పందన బాడీని పరిశీలించడం" ([Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#backward-compatibility)). |
| `missing_features_are_unsupported_and_never_sent` | లెగసీ పీర్‌కు `resources` సామర్థ్యం లేదు, అలాగే `get_alerts` టూల్ కూడా లేదు. రెండూ `unsupported`లేవు, వైర్‌లో `resources/list` మరియు ఒక్క `tools/call`మాత్రమే ఉన్నాయి `get_forecast`. | రెండు పక్షాలు **తప్పనిసరిగా** "విజయవంతంగా చర్చించి అంగీకరించిన సామర్థ్యాలనే ఉపయోగించాలి" ([2025-11-25 లైఫ్‌సైకిల్](https://modelcontextprotocol.io/specification/2025-11-25/basic/lifecycle#operation)). |
| `a_call_error_is_a_failure_not_a_downgrade` | టోకెన్ లేకుండా, `get_forecast` తిరిగి ఇస్తుంది `-32010`. ఫలితం `failed`గా ఉంటుంది; క్లయింట్ 2026-07-28లోనే ఉంటుంది, మరియు ఏదీ పంపదు `initialize`, రెండు మోడ్‌లలోనూ. | యుగాన్ని నిర్ణయించేది ప్రోబ్ మాత్రమే. కాల్ విఫలమైతే, దర్యాప్తు విఫలమైనట్టే (పాఠం విధానం). |
| `a_guarded_discover_fails_both_modes` | పీర్ తిరస్కరించినప్పుడు `server/discover` తో `-32010`, `Discover` తిరిగి ఇస్తుంది `-32010`. `Auto` దాన్ని లెగసీగా పరిగణించి, పంపుతుంది `initialize`, మరియు తిరిగి ఇస్తుంది `LegacyFallbackFailed` తో `-32010` మరియు కఠినమైన పీర్ యొక్క `-32022`. | గుర్తించిన ఆధునిక లోపం కాకుండా మరేదైనా "లెగసీ సర్వర్‌ను గుర్తిస్తుంది" ([వర్షనింగ్](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#backward-compatibility-with-initialization-based-versions)). పాఠం విధానం అనుమతి లోపం వచ్చినప్పుడు ఫాల్‌బ్యాక్ కాదు; Rustలో, దాని కోసం ఉపయోగించండి `Discover` . |
| `output_that_breaks_the_schema_is_a_failure` | తో `--bad-output`, rmcp `call_tool` తప్పు `structuredContent` ను విజయంగా తిరిగి ఇస్తుంది. `try_tool` నివేదిస్తుంది `failed`, రెండు యుగాల్లోనూ. | "సర్వర్లు **తప్పనిసరిగా** ఈ స్కీమాకు అనుగుణమైన నిర్మిత ఫలితాలను అందించాలి. క్లయింట్లు **చేయాలి** ఈ స్కీమాతో నిర్మిత ఫలితాలను ధృవీకరించడం" ([టూల్స్](https://modelcontextprotocol.io/specification/2026-07-28/server/tools)). |

లోని రెండు యూనిట్ పరీక్షలు `src/lib.rs` తనిఖీ చేస్తాయి `check_output` మరియు
`prove_revision` 2026-07-28 `_meta` వర్షన్ లేని అభ్యర్థనను గుర్తిస్తుంది.

## rmcp ఏమి చేస్తుంది, ఏమి చేయదు

rmcp 3.12.1లో ఈ ప్రవర్తనలను గమనించాం. సోర్స్ లైన్లు ఇక్కడ ఉన్నాయి
[Rust మైగ్రేషన్ కార్డ్‌లో](../../cards/rust.md).

- `Discover` ఎప్పుడూ ఫాల్‌బ్యాక్ అవదు. ఇది పీర్ లోపాన్ని తిరిగి ఇస్తుంది; దీనికి స్వంత
  టైమ్‌అవుట్ లేదు.
- `Auto` ఆధునిక ప్రోబ్‌కు వచ్చే ఏ JSON-RPC లోపంపైనైనా ఫాల్‌బ్యాక్ అవుతుంది; ఆధునిక
  లోపాలు మినహా `-32022`, `-32021`, మరియు `-32020`. పరీక్షలు వీటికి ఇదే చూపిస్తాయి `-32601`,
  `-32602`, `-32000`, `-32600` (HTTP), మరియు `-32010`. ఇది ఫాల్‌బ్యాక్ కూడా అవుతుంది
  10 సెకన్ల నిశ్శబ్దం తర్వాత. ఆ టైమ్‌అవుట్‌ను కాన్ఫిగర్ చేయలేరు.
- తర్వాత `Auto` ఫాల్‌బ్యాక్ అవుతుంది, `initialize` అభ్యర్థనకు టైమ్‌అవుట్ ఉండదు. చుట్టండి
  ప్రారంభాన్ని `tokio::time::timeout` రెండు మోడ్‌లలోనూ.
- ఒక విజయవంతమైన ప్రతిస్పందన, అది `DiscoverResult`కాకపోతే, ఉదాహరణకు `{}`, రెండు మోడ్‌లనూ ఆపుతుంది
  తో `ExpectedInitResult`. పాఠంలోని stdio పట్టిక ఆ ప్రతిస్పందనను ఇలా వర్గీకరిస్తుంది
  లెగసీగా, కాబట్టి `Auto` పాఠం ప్రకారం అనుమతించిన సందర్భంలో ఫాల్‌బ్యాక్ అవదు.
- HTTPలో, 401 లేదా 403 ట్రాన్స్‌పోర్ట్ లోపంగానే ఉంటుంది, కాబట్టి `Auto` డౌన్‌గ్రేడ్
  చేయదు. `auth_challenge()` తిరిగి ఇస్తుంది `WWW-Authenticate` విలువను రెండింటికీ,
  కానీ `is_authorization_required()` అనేది `true` 401కే వర్తిస్తుంది.
- rmcp తనిఖీ చేయదు `structuredContent` ను `outputSchema` పై
  క్లయింట్. దాన్ని మీరే ధృవీకరించండి; `try_tool` కూడా అలాగే చేస్తుంది.

## ధృవీకరించబడలేదు

- **ఇతర ప్లాట్‌ఫారమ్‌లు.** మేము Windowsలో మాత్రమే పరీక్షలను అమలు చేశాం; అందులో
  `x86_64-pc-windows-gnu` టూల్‌చెయిన్ ఉంది. Linux, macOS, మరియు MSVC బిల్డ్‌లు
  అమలు చేయలేదు.
- **ఫార్మాటింగ్ మరియు లింట్లు.** `rustfmt` మరియు `clippy` ధృవీకరణ టూల్‌చెయిన్‌లో ఇన్‌స్టాల్ చేయబడలేదు, కాబట్టి
  అవి `cargo fmt --check` మరియు `cargo clippy` అమలు
  చేయలేదు.
- **పరిధిలో లేనివి.** పరీక్షలు ఒక `-32022` రీట్రై,
  `-32020` లేదా `-32021` ప్రోబ్‌పై, MRTR `input_required` రౌండ్‌లు, లేదా
  Tasks ఎక్స్‌టెన్షన్‌ను పరీక్షించవు. ఈ పాఠంలోని స్థిరపరచిన పీర్‌లలో ఏదీ ఆ ప్రత్యుత్తరాలను ఉత్పత్తి చేయదు.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**అస్వీకరణ**:
ఈ పత్రం AI అనువాద సేవ [Co-op Translator](https://github.com/Azure/co-op-translator) ఉపయోగించి అనువదించబడింది. మేము ఖచ్చితత్వానికి ప్రయత్నిస్తున్నప్పటికీ, ఆటోమేటెడ్ అనువాదాలు తప్పులు లేదా అసమగ్రతలను కలిగి ఉండవచ్చు. దాని స్వదేశ భాషలో ఉన్న అసలు పత్రాన్ని అధికారం కలిగిన మూలంగా పరిగణించాలి. కీలకమైన సమాచారం కోసం, ప్రొఫెషనల్ మానవ అనువాదాన్ని సిఫారసు చేస్తాము. ఈ అనువాదం ఉపయోగం వల్ల కలిగే ఏవైనా అపార్థాలు లేదా తప్పుదారులు కోసం మేము బాధ్యత వహించము.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->