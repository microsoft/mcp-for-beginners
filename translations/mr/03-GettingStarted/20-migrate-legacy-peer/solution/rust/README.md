# Rust मधील जुन्या पीअरची चाचणी

> हा धडा लक्ष्य करतो [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

हा Cargo प्रकल्प धड्यातील जुन्या पीअरची/आधुनिक पीअरसोबतची चाचणी
अधिकृत Rust SDK, `rmcp` 3.12.1 चालवतो. चाचण्या गोठवलेले Python पीअर सुरू करतात
[`../python`](../../../../../../03-GettingStarted/20-migrate-legacy-peer/solution/python)प्रत्येक rmcp lifecycle मोडने जोडतात आणि नोंदवतात
प्रत्येक JSON-RPC संदेश. कोणती revision चालली हे त्या सिद्ध करतात, शांतपणे
downgrade झाल्यास अपयशी ठरतात आणि unsupported feature व अपयशी feature यांत फरक दाखवतात.
आधी वाचा [धडा](../../README.md) आणि
[Rust migration card](../../cards/rust.md) प्रथम.

## पूर्वतयारी

- Rust 1.100.1 (edition 2024, `rust-version = "1.100"`). crate मध्ये
  `rmcp = "=3.12.1"`पिन केले आहे आणि `Cargo.lock` commit केलेले आहे, त्यामुळे नेहमी पास करा
  `--locked`.
- Python 3.13 वापरा `PATH` याप्रमाणे `python`. पीअर फक्त standard library वापरतात,
  त्यामुळे काहीही install करण्याची गरज नाही. दुसरा interpreter वापरण्यासाठी, त्याचा path `PYTHON`
  या environment variable मध्ये सेट करा.

HTTP चाचण्या TLS शिवाय rmcp चे reqwest transport वापरतात, त्यामुळे build साठी
C compiler ची गरज नाही. Windows GNU toolchain वर
[Windows GNU toolchain वरील सूचना](../../../17-stateless-core/solution/rust/README.md#windows-gnu-toolchain-notes)
धडा 17 मधील पाळा.

## चाचण्या चालवा

या folder मधून:

```powershell
cargo test --locked
```

प्रत्येक test binary साठी एक याप्रमाणे चार result lines अपेक्षित आहेत:

```text
test result: ok. 2 passed; 0 failed; ... (src\lib.rs unit tests)
test result: ok. 2 passed; 0 failed; ... (tests\http.rs)
test result: ok. 4 passed; 0 failed; ... (tests\outcomes.rs)
test result: ok. 5 passed; 0 failed; ... (tests\selection.rs)
```

`tests\selection.rs` सुमारे 13 सेकंद लागतात, कारण `Auto` शांत पीअरकडून उत्तर येण्याची 10 सेकंद
वाट पाहते आणि मग fallback करते. प्रत्येक startup ला वेळेची मर्यादा असते,
म्हणून बिघडलेला पीअर hang होण्याऐवजी चाचणी fail करतो.

## प्रकल्पात काय आहे

- [`src/lib.rs`](../../../../../../03-GettingStarted/20-migrate-legacy-peer/solution/rust/src/lib.rs) यात helpers आहेत. त्या यांची नक्कल करतात
  [`probe_client.py`](../../../../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/probe_client.py):
  - `Recording` कोणताही rmcp client transport wrap करते आणि प्रत्येक संदेश लिहिते
    `Trace`मध्ये, त्याच `{"dir", "message"}` स्वरूपात ज्यात Python traces असतात.
  - `connect` कॉल करते `serve_with_lifecycle` आत `tokio::time::timeout`.
  - `refuse_downgrade` rmcp ने 2026-07-28 निवडले नाही तर fail होते.
  - `prove_revision` आणि `require_modern` trace वरूनच ठरवतात की कोणती
    revision चालली.
  - `try_tool` आणि `try_resources` परत करतात `ok`, `unsupported`, किंवा `failed`.
  - `check_output` तपासते `structuredContent` tool च्या
    `outputSchema`विरुद्ध. यात समाविष्ट आहे `type`, `properties`, `required`, आणि `items`,
    या धड्यातील tool साठी जे पुरेसे आहे. Production मध्ये संपूर्ण JSON Schema validator
    वापरा.
- [`tests/selection.rs`](../../../../../../03-GettingStarted/20-migrate-legacy-peer/solution/rust/tests/selection.rs) कसे ते समाविष्ट करते `Discover` आणि `Auto`
  revision निवडते.
- [`tests/http.rs`](../../../../../../03-GettingStarted/20-migrate-legacy-peer/solution/rust/tests/http.rs) Streamable HTTP replies समाविष्ट करते.
- [`tests/outcomes.rs`](../../../../../../03-GettingStarted/20-migrate-legacy-peer/solution/rust/tests/outcomes.rs) unsupported आणि failed
  परिणाम तसेच output schema समाविष्ट करते.

पीअर असे आहेत:

| पीअर | वर्तन |
| --- | --- |
| `auth_error_peer.py` सह `WEATHER_TOKEN=let-me-in` | कठोर 2026-07-28 server. तो नाकारतो `initialize` सह `-32022`. token नसल्यास, `get_forecast` परत करतो `-32010`. |
| `legacy_peer.py --discover-error <reply>` | फक्त `tools` capability असलेला गोठवलेला 2025-11-25 server. `<reply>` तो कसे उत्तर देतो ते सेट करते `server/discover`. |
| `broken_peer.py --mode silent` | Requests वाचतो आणि कधीही उत्तर देत नाही. |
| `http_peer.py --discover-status <status>` | गोठवलेला 2025-11-25 Streamable HTTP server, जो उत्तर देतो `server/discover` सह `<status>`. |

## प्रत्येक चाचणी काय सिद्ध करते

| चाचणी | ती काय सिद्ध करते | Spec नियम |
| --- | --- | --- |
| `discover_runs_2026_07_28_against_a_modern_peer` | `Discover` 2026-07-28 निवडते. wire मध्ये `server/discover`, `tools/list`, `tools/call`असते, आणि `initialize`. `get_forecast` परत करतो `structuredContent` त्याच्या `outputSchema`शी जुळणारे, आणि `require_modern` trace स्वीकारतो. | दुहेरी-कालखंडाचा client "**SHOULD** याच्या साहाय्याने probe करणे `server/discover` इतर कोणतीही request पाठवण्यापूर्वी" ([stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)). |
| `auto_falls_back_where_discover_fails_loudly` | याच्या विरुद्ध `-32601`, `-32602`, आणि `-32000`, `Discover` फक्त `server/discover`. `Auto` पाठवल्यानंतर पीअरची error परत करतो `initialize` 2025-11-25 वर `refuse_downgrade` पाठवतो आणि 2025-11-25 निवडतो, तसेच ती पकडतो. एक `{}` result दोन्ही मोड थांबवतो, त्यात `ExpectedInitResult`असते. आधुनिक पीअरच्या विरुद्ध, `Auto` 2026-07-28 देखील निवडतो. | "Fallback **MUST NOT** एका विशिष्ट error code वर अवलंबून असावा" ([stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)). आधुनिक-only client जुन्या server सोबत fail होतो: "stdio वर, clients **SHOULD** पाठवावे `server/discover` सुरुवातीला, जेणेकरून निश्चितपणे fail होईल; त्यानंतर client वापरकर्त्याला कृतीयोग्य error दाखवतो" ([versioning](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#backward-compatibility-with-initialization-based-versions)). |
| `unpinned_auto_asks_initialize_for_2026_07_28` | शिवाय `legacy_version`, fallback `initialize` 2026-07-28 मागतो, जे `ClientConfig` version आहे. जुना पीअर तरीही 2025-11-25 चे उत्तर देतो. | SDK चे वर्तन. पहा [कार्ड](../../cards/rust.md#how-discover-and-auto-select-a-revision). |
| `require_modern_rejects_a_legacy_trace` | tool call यशस्वी झाली तरी trace guard 2025-11-25 trace नाकारतो. अयशस्वी `Discover` अप्रमाणित trace ठेवते, जी guard नाकारतो. | तोच versioning नियम: कृतीयोग्य error दाखवा, शांतपणे पुढे चालू ठेवू नका. |
| `silent_peers_are_bounded` | `Auto` 10 सेकंद उत्तर न मिळाल्यावर fallback करतो. `Discover` स्वतःहून कधीही परत येत नाही, म्हणून caller ची मर्यादा (इथे 3 सेकंद) त्याला थांबवते. यानंतर `Auto` fallback करतो, तेव्हा तो वाट पाहतो `initialize` स्वतःची कोणतीही मर्यादा नसताना, त्यामुळे प्रतिसाद न देणारा पीअर फक्त caller च्या मर्यादेने थांबवला जातो (इथे 13 सेकंद). | "वाजवी timeout मध्ये उत्तर देत नाही" असा पीअर जुना असतो ([stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)). |
| `http_401_and_403_stop_both_modes_without_a_fallback` | वरील 401 किंवा 403 `server/discover` दोन्ही मोड थांबवतो, आणि `WWW-Authenticate` कडून आलेले challenge `auth_challenge()`. दोन्ही `initialize`. | 401 आणि 403 हे [authorization](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)मधून येतात, versioning मधून नाहीत; त्यामुळे ते कालखंडाचा पुरावा नाहीत (धड्याचे धोरण). |
| `http_empty_400_fails_discover_and_lets_auto_fall_back` | rmcp रिकाम्या 400 चे रूपांतर `-32600`. `Discover` मध्ये करतो; `Auto` 2025-11-25 वर fallback करतो. | दुहेरी-कालखंडाचा client "**MAY** आधी आधुनिक request पाठवून server कोणता कालखंड लागू करतो हे ओळखू शकतो. वर `400 Bad Request`, client **SHOULD** fallback करण्यापूर्वी response body तपासणे" ([Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#backward-compatibility)). |
| `missing_features_are_unsupported_and_never_sent` | जुन्या पीअरकडे `resources` capability नाही आणि `get_alerts` tool नाही. दोन्ही `unsupported`नसतात आणि wire मध्ये `resources/list` नसते, तसेच फक्त एक `tools/call`असते, कारण `get_forecast`. | दोन्ही पक्षांनी **MUST** "यशस्वीपणे negotiate केलेल्या capabilities चाच वापर करा" ([2025-11-25 lifecycle](https://modelcontextprotocol.io/specification/2025-11-25/basic/lifecycle#operation)). |
| `a_call_error_is_a_failure_not_a_downgrade` | token नसल्यास, `get_forecast` परत करतो `-32010`. परिणाम `failed`असतो, client 2026-07-28 वरच राहतो आणि काहीही पाठवत नाही `initialize`, दोन्ही मोडमध्ये. | कालखंड फक्त probe ठरवतो. अयशस्वी call म्हणजे तपासणीतील अपयश (धड्याचे धोरण). |
| `a_guarded_discover_fails_both_modes` | पीअर नाकारतो तेव्हा `server/discover` सह `-32010`, `Discover` परत करतो `-32010`. `Auto` त्याला जुना समजतो, `initialize`पाठवतो आणि परत करतो `LegacyFallbackFailed` सह `-32010` आणि कठोर पीअरचा `-32022`. | ओळखल्या गेलेल्या आधुनिक error शिवायची कोणतीही गोष्ट "जुना server ओळखते" ([versioning](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#backward-compatibility-with-initialization-based-versions)). धड्याचे धोरण permission error वर fallback करत नाही; Rust मध्ये यासाठी वापरा `Discover` . |
| `output_that_breaks_the_schema_is_a_failure` | सह `--bad-output`, rmcp चे `call_tool` खराब `structuredContent` यश म्हणून परत करते. `try_tool` नोंदवते `failed`, दोन्ही कालखंडांत. | "Servers **MUST** या schema शी सुसंगत structured results द्यावेत. Clients **SHOULD** structured results या schema शी सुसंगत आहेत का ते validate करावे" ([tools](https://modelcontextprotocol.io/specification/2026-07-28/server/tools)). |

मधील दोन unit tests `src/lib.rs` तपासतात `check_output` आणि ते
`prove_revision` 2026-07-28 `_meta` version शिवायची request असल्याचे दाखवते.

## rmcp काय करते आणि काय करत नाही

rmcp 3.12.1 मध्ये आम्ही हे वर्तन पाहिले. Source lines येथे आहेत
[Rust migration card](../../cards/rust.md).

- `Discover` कधीही fallback करत नाही. ते पीअरची error परत करते आणि त्याला स्वतःची
  timeout मर्यादा नाही.
- `Auto` आधुनिक
  errors वगळता, probe वरील कोणत्याही JSON-RPC error वर fallback करते `-32022`, `-32021`, आणि `-32020`. चाचण्यांमध्ये हे दिसते `-32601`,
  `-32602`, `-32000`, `-32600` (HTTP)मध्ये, आणि `-32010`मध्ये. ती fallback देखील करते
  10 सेकंद उत्तर न मिळाल्यावर. हा timeout configure करता येत नाही.
- यानंतर `Auto` fallback करते, तेव्हा `initialize` request ला timeout नसतो. Wrap करा
  startup ला `tokio::time::timeout` दोन्ही मोडमध्ये.
- एखादे यश जे `DiscoverResult`नसते, उदाहरणार्थ `{}`, दोन्ही मोड थांबवते
  यासह `ExpectedInitResult`. धड्याच्या stdio तक्त्यानुसार तो reply
  जुन्या कालखंडाचा आहे, त्यामुळे `Auto` धड्यानुसार परवानगी असताना fallback करत नाही.
- HTTP वर, 401 किंवा 403 ही transport error राहते, त्यामुळे `Auto` downgrade
  करत नाही. `auth_challenge()` दोन्हींसाठी `WWW-Authenticate` value परत करते,
  पण `is_authorization_required()` फक्त 401 साठीच `true` असते.
- rmcp तपासत नाही `structuredContent` याच्या विरुद्ध `outputSchema` वरील
  client. ते स्वतः validate करा, जसे `try_tool` करते.

## अप्रमाणित

- **इतर प्लॅटफॉर्म.** आम्ही चाचण्या फक्त Windows वर
  `x86_64-pc-windows-gnu` toolchain सह चालवल्या. Linux, macOS आणि MSVC builds
  चालवले नाहीत.
- **Formatting आणि lints.** `rustfmt` आणि `clippy` validation toolchain मध्ये install केलेले नव्हते, त्यामुळे
  ते `cargo fmt --check` आणि `cargo clippy` चालवले
  नाहीत.
- **समाविष्ट नाही.** चाचण्या याची चाचणी करत नाहीत `-32022` retry,
  `-32020` किंवा `-32021` probe वरील, MRTR `input_required` rounds किंवा
  Tasks extension. या धड्यातील कोणताही गोठवलेला पीअर असे replies देत नाही.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
हा दस्तऐवज AI भाषांतर सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) चा वापर करून अनुवादित केला आहे. जरी आम्ही अचूकतेसाठी प्रयत्न करतो, तरी कृपया लक्षात घ्या की स्वयंचलित भाषांतरांमध्ये त्रुटी किंवा अचूकतेची कमतरता असू शकते. मूळ दस्तऐवज त्याच्या मूळ भाषेत अधिकृत स्रोत मानला पाहिजे. महत्त्वाची माहिती असल्यास, व्यावसायिक मानवी भाषांतराची शिफारस केली जाते. या भाषांतराच्या वापरामुळे उद्भवणाऱ्या कोणत्याही गैरसमज किंवा चुकीच्या अर्थलावणीसाठी आम्ही जबाबदार नाही.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->