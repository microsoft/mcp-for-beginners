# Rust मधील स्टेटलेस कोर

> या धड्याचे लक्ष्य आहे [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

शोध, प्रत्येक कॉलचे मेटाडेटा, स्पष्ट handles आणि प्रतिकृतींमध्ये
अधिकृत Rust SDK वापरून प्रमाणीकरण (`rmcp`). वाचा
[धडा आणि फक्त स्थानिक ओळखीबद्दलची सूचना](../../README.md) HTTP मोड चालवण्यापूर्वी
हा पोर्ट Python,
TypeScript आणि C# उपायांप्रमाणेच साधने, wire वर्तन आणि चाचण्या वापरतो.

## पूर्वतयारी आणि सेटअप

Rust 1.100.1 वापरा (edition 2024, `rust-version = "1.100"`). क्रेटमध्ये
`rmcp = "=3.12.1"`; `Cargo.lock` कमिट केले आहे, त्यामुळे नेहमी पास करा `--locked`. या
डिरेक्टरीमध्ये:

```powershell
cargo build --locked
```

क्लायंट चालवण्यापूर्वी बिल्ड करा: तो शेजारील `server` बायनरी
त्याच `target` फोल्डरमधून चालवतो. Python 3.13.17 आणि `mcp==2.3.0` फक्त
मधील सामायिक प्रोटोकॉल चाचण्यांसाठी आवश्यक आहे [पडताळा](#verify).

## चालवा

```powershell
cargo run --locked --quiet --bin client
```

अपेक्षित आउटपुट:

```text
Selected 2026-07-28 with server/discover
Unsupported version rejected: -32022
Discovered 2026-07-28: complete
Cache hints: ttlMs=0, cacheScope=private
Created on stdio; continued on stdio
Documents: guide
```

HTTP साठी, हा सर्व्हर चालू ठेवा. तो छापतो
`{"url":"http://127.0.0.1:8017/mcp"}`; तात्पुरत्या पोर्टसाठी पास करा `--port 0` .

```powershell
cargo run --locked --quiet --bin server -- --http
```

दुसऱ्या टर्मिनलमध्ये:

```powershell
cargo run --locked --quiet --bin client -- --url http://127.0.0.1:8017/mcp
```

याच ओळी अपेक्षित आहेत; फक्त `Created on A; continued on B` (क्रम
उलटा असू शकतो). Ctrl+C ने सर्व्हर थांबवा.

## पडताळा

या फोल्डरमधून, `cargo build --locked`नंतर, या कमांड चालवा. macOS किंवा Linux वर,
वापरा `target/debug/server`.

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

अपेक्षा `4 passed` (युनिट) आणि `2 passed` (`tests/wire.rs`) Cargo कडून, पाच
उत्तीर्ण प्रोटोकॉल चाचण्या, एक उत्तीर्ण ट्रान्स्क्रिप्ट चाचणी (नऊ वायर पायऱ्या)आणि दोन
सूचीत असलेली साधने. परिणामात `tools/call` आणि `basket_id` असलेला निकाल
`"replica": "stdio"`.

बिल्ट बायनरीकडे Python harnesses निर्देशित करा, `cargo run`कडे नाही. प्रत्येक harness
प्रत्येक उत्तरासाठी 15 सेकंद थांबतो आणि थंड `cargo run` कंपाइलचा वेळ
त्या प्रतीक्षा वेळेत धरला जातो.

## येथे rmcp काय करते आणि काय करत नाही

या नमुन्यात कोणताही अतिरिक्त कोड न लिहिता rmcp 3.12.1 हे पुरवते:

- `server/discover` आणि प्रत्येक विनंतीसाठीच्या `_meta` तपासण्या. असमर्थित आवृत्ती
  परत करते `-32022`; मेटाडेटा नसल्यास परत करते `-32602`
  (`crates/rmcp/src/handler/server.rs`, `validate_request_meta`).
- `resultType: "complete"`, cache-hint फील्ड्स आणि `Mcp-Method`/`Mcp-Name`
  हेडरची पडताळणी (`-32020`).
- क्लायंटचा जीवनचक्र, प्रत्येक विनंतीचे मेटाडेटा, मधील MRTR फेऱ्या
  `RunningService::call_tool`, आणि मानक HTTP हेडर्स.
- लूपबॅक `Host` आणि `Origin` तपासण्या; फक्त `localhost` आणि `127.0.0.1` origin
  HTTP वापरणारे स्वीकारले जातात.

हा नमुना पुढील गोष्टी लागू करतो:

- **साधनांचा क्रम.** `ToolRouter::list_all()` नावानुसार साधनांची क्रमवारी लावतो
  (`handler/server/router/tool.rs`), म्हणून `list_tools` हे हाताने लिहिले आहे, जेणेकरून
  `create_basket` च्या आधी `add_document`. ते सेट करते `ttlMs: 0` आणि
  `cacheScope: "private"`.
- **जाणीवपूर्वक केलेली `1900-01-01` चाचणी.** STDIO वर, क्लायंट एका विनंतीसाठी
  `_meta` ची जागा `PeerRequestOptions::with_meta`ने घेतो. HTTP वर, तो
  कच्चा POST पाठवतो: SDK transport जोडतो `Mcp-Method` फक्त
  2026-07-28 किंवा त्यानंतरच्या आवृत्त्यांसाठी (`transport/streamable_http_client.rs`,
  `build_request_headers`).
- **ओळख, प्रतिकृती आणि gateway.** axum middleware खालील गोष्टी लागू करते
  शिकवणीसाठीचे tokens आणि फक्त loopback Origins स्वीकारते. rmcp HTTP विनंती
  `Parts` विनंतीच्या संदर्भात प्रत बनवते; त्यातूनच handler ला caller वाचता येतो.
  दोन प्रतिकृती आणि round-robin gateway हे axum आहेत, rmcp नाही.
- **Handles.** स्टोअर, 24-बाइटचे यादृच्छिक handles, पाच मिनिटांची मुदत आणि
  100-बास्केटची मर्यादा यात आहेत `Store`, आणि ती एका `Arc`.

या नमुन्यात resources उघड केलेले नाहीत, त्यामुळे तो तपासत नाही की `resources/read`
परत करते `-32602` गहाळ resource साठी. तो MRTR
`input_required` परिणामांची `subscriptions/listen`किंवा Tasks विस्ताराचीही चाचणी घेत नाही. rmcp
या सर्वांसाठीचे types पुरवते, पण या धड्यात त्यांची पडताळणी केली जात नाही.

### Windows GNU टूलचेनविषयीच्या नोंदी

आम्ही याच्या साहाय्याने पडताळणी केली `x86_64-pc-windows-gnu`, कारण MSVC टूलचेनसाठी
Visual Studio Build Tools आवश्यक आहेत. GNU टूलचेनसह:

- ही `windows-link` अवलंबित्वासाठी `dlltool`आवश्यक आहे; त्यासाठी assembler
  (`as.exe`) लागतो, जो Rust GNU टूलचेनसोबत येत नाही. टूलचेनचा
  `dlltool` चालतो `as` त्याच्या स्वतःच्या फोल्डरमधून, `PATH`मधून नाही; म्हणून MinGW-w64
  binutils `as.exe` (आणि त्याच्या बाजूला DLLs) मध्ये कॉपी करा
  `<toolchain>\lib\rustlib\x86_64-pc-windows-gnu\bin\self-contained`. पुन्हा बिल्ड
  ज्यात ठेवले `as.exe` फक्त `PATH` वर अयशस्वी झाले `CreateProcess`.
- MinGW `dlltool` 260 वर्णांपेक्षा मोठ्या पाथवर अयशस्वी होते. बिल्डमध्ये
  असे कळवल्यास `Can't open def file`, लहान `CARGO_TARGET_DIR`सेट करा, उदाहरणार्थ
  `C:\t`. त्यानंतर बायनरी `target\debug`.

ऐवजी तिथेच तयार होतील. या पायऱ्या फक्त Windows GNU टूलचेनसाठी लागू आहेत. Linux, macOS आणि MSVC
बिल्ड या नमुन्यासाठी चालवलेले नाहीत.

## स्थलांतरातील बदल

2025-11-25 च्या आसपासच्या rmcp 2.x सर्व्हर आणि क्लायंटपासून या
2026-07-28 नमुन्यापर्यंत झालेले हे बदल आहेत. 2026-07-28 समर्थन असलेले rmcp 3.0.0 हे पहिले प्रकाशन होते.

- **क्लायंटची सुरुवात.** rmcp 2.x मध्ये, `client_config.serve(transport)` चालते
  `initialize`, त्यानंतर `notifications/initialized`. हा क्लायंट कॉल करतो
  `serve_with_lifecycle` च्या साहाय्याने
  `ClientLifecycleMode::Discover { preferred_versions: vec![V_2026_07_28] }`.
  तो पाठवतो `server/discover` आणि सर्व्हरने सूचीबद्ध केलेल्या पसंतीच्या आवृत्त्यांमधून पहिली निवडतो.
  सर्व्हर सूचीबद्ध करतो.
- **हँडशेक.** 2025-11-25 चे सत्र एकदाच वाटाघाटी करून ठरवले जाते. 2026-07-28 मध्ये
  हँडशेक नाही. हा सर्व्हर फक्त 2026-07-28 सूचीबद्ध करतो, त्यामुळे rmcp जुन्या
  `initialize` ला `-32022`.
- **विनंतीचे मेटाडेटा.** 2025-11-25 मध्ये, सत्रात आवृत्ती आणि
  क्षमता असत. आता प्रत्येक विनंतीसोबत `_meta` प्रोटोकॉल आवृत्ती,
  क्लायंटची माहिती आणि क्लायंटची क्षमता असते. सर्व्हर असमर्थित
  आवृत्ती (`-32022`) किंवा गहाळ फील्ड्स (`-32602`).
- **HTTP.** 2025-11-25 चे सर्व्हर वापरतात `Mcp-Session-Id`, GET stream आणि
  `with_stateful_mode`. हा सर्व्हर session header पाठवत नाही. तो वापरतो
  `with_legacy_session_mode(false)` (चे नाव बदलून `with_stateful_mode`) आणि
  `with_stateless_protocol_metadata_required(true)`.
- **सर्व्हरची स्थिती.** Handler ची स्थिती पूर्वी एका सत्रापुरती टिकत असे. HTTP वर, rmcp
  आता प्रत्येक विनंतीसाठी नवीन handler तयार करते, म्हणून बास्केटचे स्टोअर त्याच्या
  बाहेर राहते.
- **साधनांचे परिणाम.** `call_tool` पूर्वी परत करत असे `CallToolResult`. आता ते
  MRTR-जाणकार परिणाम परत करते `CallToolResponse`; `.into()` चे रूपांतर करते
  `CallToolResult`.
- **आवृत्ती धोरण.** आवृत्ती पूर्वी अंतर्निहित असे. आता
  `supported_protocol_versions()` आणि `get_info().with_protocol_version(...)`
  2026-07-28 दर्शवतात. क्लायंट वापरतो `Discover`, `Auto`ऐवजी; त्यामुळे जुना peer
  मूकपणे खालच्या आवृत्तीवर जाण्याऐवजी त्रुटी ठरतो.

कसे `Discover` आणि `Auto` प्रोटोकॉल निवडतात, यासाठी
[Rust migration card](../../../20-migrate-legacy-peer/cards/rust.md)पहा. स्वतः
मोडांची तुलना करण्यासाठी, हे `lifecycle` उदाहरण peer विरुद्ध चालवा:

```powershell
cargo run --locked --quiet --example lifecycle -- discover target\debug\server
```

अपेक्षा `CONNECTED after ...: protocol 2026-07-28; tools/list -> Ok(2)`.
मोड्स आहेत `initialize`, `discover`, `auto`, आणि `auto-pinned`. HTTP
peer साठी, पास करा `http <url>` कमांडऐवजी.

स्रोत:

- [rmcp-v3.0.0 प्रकाशन नोंदी](https://github.com/modelcontextprotocol/rust-sdk/releases/tag/rmcp-v3.0.0)
  आणि [RMCP 3.0 स्थलांतर मार्गदर्शक](https://github.com/modelcontextprotocol/rust-sdk/discussions/969)
- [rmcp-v3.12.1 प्रकाशन](https://github.com/modelcontextprotocol/rust-sdk/releases/tag/rmcp-v3.12.1)
  आणि त्याचा [बदलनोंद](https://github.com/modelcontextprotocol/rust-sdk/blob/rmcp-v3.12.1/crates/rmcp/CHANGELOG.md)
- विशिष्टता [बदलनोंद](https://modelcontextprotocol.io/specification/2026-07-28/changelog),
  [जीवनचक्र](https://modelcontextprotocol.io/specification/2026-07-28/basic/lifecycle),
  आणि [Streamable HTTP transport](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
हा दस्तऐवज AI भाषांतर सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) चा वापर करून अनुवादित केला आहे. जरी आम्ही अचूकतेसाठी प्रयत्न करतो, तरी कृपया लक्षात घ्या की स्वयंचलित भाषांतरांमध्ये त्रुटी किंवा अचूकतेची कमतरता असू शकते. मूळ दस्तऐवज त्याच्या मूळ भाषेत अधिकृत स्रोत मानला पाहिजे. महत्त्वाची माहिती असल्यास, व्यावसायिक मानवी भाषांतराची शिफारस केली जाते. या भाषांतराच्या वापरामुळे उद्भवणाऱ्या कोणत्याही गैरसमज किंवा चुकीच्या अर्थलावणीसाठी आम्ही जबाबदार नाही.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->