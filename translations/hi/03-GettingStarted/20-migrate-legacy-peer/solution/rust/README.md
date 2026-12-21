# Rust में पुराने peer का अभ्यास

> यह पाठ लक्षित करता है [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

यह Cargo प्रोजेक्ट पाठ के पुराने peer का/आधुनिक peer वाले अभ्यास को
आधिकारिक Rust SDK, `rmcp` 3.12.1 के साथ चलाता है। परीक्षण स्थिर Python peers को शुरू करते हैं
[`../python`](../../../../../../03-GettingStarted/20-migrate-legacy-peer/solution/python)से जुड़ते हैं, प्रत्येक rmcp lifecycle mode का उपयोग करते हैं और रिकॉर्ड करते हैं
हर JSON-RPC संदेश। वे साबित करते हैं कि कौन-सा revision चला, चुपचाप
downgrade होने पर विफल होते हैं और असमर्थित सुविधा को विफल सुविधा से अलग बताते हैं।
पहले पढ़ें [पाठ](../../README.md) और
[Rust migration card](../../cards/rust.md) ।

## आवश्यकताएँ

- Rust 1.100.1 (edition 2024, `rust-version = "1.100"`)। crate में pin किया गया है
  `rmcp = "=3.12.1"`, और `Cargo.lock` कमिट किया गया है, इसलिए हमेशा पास करें
  `--locked`.
- Python 3.13 को `PATH` के रूप में `python`। peers केवल standard library का उपयोग करते हैं,
  इसलिए इंस्टॉल करने के लिए कुछ नहीं है। किसी दूसरे interpreter का उपयोग करने के लिए, `PYTHON`
  environment variable को उसके पथ पर सेट करें।

HTTP परीक्षण बिना TLS के rmcp के reqwest transport का उपयोग करते हैं, इसलिए build को
C compiler की आवश्यकता नहीं है। Windows GNU toolchain पर,
[Windows GNU toolchain के नोट्स](../../../17-stateless-core/solution/rust/README.md#windows-gnu-toolchain-notes)
पाठ 17 से देखें।

## परीक्षण चलाएँ

इस फ़ोल्डर से:

```powershell
cargo test --locked
```

चार परिणाम पंक्तियों की अपेक्षा करें, प्रत्येक test binary के लिए एक:

```text
test result: ok. 2 passed; 0 failed; ... (src\lib.rs unit tests)
test result: ok. 2 passed; 0 failed; ... (tests\http.rs)
test result: ok. 4 passed; 0 failed; ... (tests\outcomes.rs)
test result: ok. 5 passed; 0 failed; ... (tests\selection.rs)
```

`tests\selection.rs` लगभग 13 सेकंड लेता है, क्योंकि `Auto` 10 सेकंड तक प्रतीक्षा करता है
चुप रहने वाले peer के लिए, फिर fallback करता है। हर startup समय-सीमा के भीतर चलता है,
इसलिए खराब peer, परीक्षण को अनिश्चित समय तक अटकाने के बजाय विफल करता है।

## प्रोजेक्ट में क्या है

- [`src/lib.rs`](../../../../../../03-GettingStarted/20-migrate-legacy-peer/solution/rust/src/lib.rs) में helpers हैं। वे इनकी नकल करते हैं
  [`probe_client.py`](../../../../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/probe_client.py):
  - `Recording` किसी भी rmcp client transport को wrap करता है और प्रत्येक संदेश को एक
    `Trace`में लिखता है, उसी `{"dir", "message"}` रूप में जैसे Python traces में।
  - `connect` कॉल करता है `serve_with_lifecycle` के भीतर `tokio::time::timeout`.
  - `refuse_downgrade` तब तक विफल रहता है जब तक rmcp 2026-07-28 का चयन न करे।
  - `prove_revision` और `require_modern` केवल trace से तय करते हैं कि कौन-सा
    revision चला।
  - `try_tool` और `try_resources` लौटाते हैं `ok`, `unsupported`, या `failed`.
  - `check_output` जाँचता है `structuredContent` tool के
    `outputSchema`के विरुद्ध। इसमें `type`, `properties`, `required`, और `items`,
    शामिल हैं, जो इस पाठ के tool के लिए पर्याप्त है। Production में पूर्ण JSON Schema validator
    का उपयोग करें।
- [`tests/selection.rs`](../../../../../../03-GettingStarted/20-migrate-legacy-peer/solution/rust/tests/selection.rs) इस बात को कवर करता है कि कैसे `Discover` और `Auto`
  किसी revision का चयन करते हैं।
- [`tests/http.rs`](../../../../../../03-GettingStarted/20-migrate-legacy-peer/solution/rust/tests/http.rs) Streamable HTTP replies को कवर करता है।
- [`tests/outcomes.rs`](../../../../../../03-GettingStarted/20-migrate-legacy-peer/solution/rust/tests/outcomes.rs) असमर्थित और विफल
  परिणामों तथा output schema को कवर करता है।

Peers हैं:

| Peer | व्यवहार |
| --- | --- |
| `auth_error_peer.py` के साथ `WEATHER_TOKEN=let-me-in` | सख्त 2026-07-28 server। यह अस्वीकार करता है `initialize` के साथ `-32022`। token के बिना, `get_forecast` लौटाता है `-32010`. |
| `legacy_peer.py --discover-error <reply>` | स्थिर 2025-11-25 server, जिसमें केवल `tools` क्षमता है। `<reply>` तय करता है कि यह कैसे जवाब देता है `server/discover`. |
| `broken_peer.py --mode silent` | अनुरोध पढ़ता है और कभी जवाब नहीं देता। |
| `http_peer.py --discover-status <status>` | स्थिर 2025-11-25 Streamable HTTP server, जो जवाब देता है `server/discover` के साथ `<status>`. |

## हर परीक्षण क्या साबित करता है

| परीक्षण | यह क्या साबित करता है | Spec नियम |
| --- | --- | --- |
| `discover_runs_2026_07_28_against_a_modern_peer` | `Discover` 2026-07-28 का चयन करता है। Wire में `server/discover`, `tools/list`, `tools/call`है, बिना `initialize`. `get_forecast` लौटाता है `structuredContent` जो इसके `outputSchema`से मेल खाता है, और `require_modern` trace स्वीकार करता है। | दोनों युगों का समर्थन करने वाला client "**करना चाहिए** के साथ जाँच करना `server/discover` कोई अन्य अनुरोध भेजने से पहले" ([stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)). |
| `auto_falls_back_where_discover_fails_loudly` | के विरुद्ध `-32601`, `-32602`, और `-32000`, `Discover` केवल `server/discover`. `Auto` भेजने के बाद peer की त्रुटि लौटाता है `initialize` 2025-11-25 पर भेजता है और 2025-11-25 का चयन करता है, और `refuse_downgrade` इसे पकड़ता है। एक `{}` परिणाम दोनों modes को रोकता है `ExpectedInitResult`। आधुनिक peer के विरुद्ध, `Auto` 2026-07-28 का भी चयन करता है। | "Fallback **नहीं होना चाहिए** किसी एक विशिष्ट error code पर निर्भर" ([stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility))। पुराने server के विरुद्ध केवल आधुनिक client विफल होता है: "stdio पर, clients **करना चाहिए** पहले भेजना `server/discover` ताकि निश्चित रूप से विफल हो; फिर client उपयोगकर्ता को कार्रवाई योग्य त्रुटि दिखाता है" ([versioning](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#backward-compatibility-with-initialization-based-versions)). |
| `unpinned_auto_asks_initialize_for_2026_07_28` | के बिना `legacy_version`fallback `initialize` 2026-07-28 माँगता है, जो `ClientConfig` version है। पुराना peer फिर भी 2025-11-25 का जवाब देता है। | SDK का व्यवहार। देखें [कार्ड](../../cards/rust.md#how-discover-and-auto-select-a-revision). |
| `require_modern_rejects_a_legacy_trace` | Trace guard 2025-11-25 trace को अस्वीकार करता है, भले ही tool call सफल रहा हो। विफल `Discover` एक अप्रमाणित trace छोड़ता है, जिसे guard भी अस्वीकार करता है। | वही versioning नियम: कार्रवाई योग्य त्रुटि दिखाएँ, चुपचाप न चलाएँ। |
| `silent_peers_are_bounded` | `Auto` 10 सेकंड तक कोई जवाब न मिलने पर fallback करता है। `Discover` अपने आप कभी वापस नहीं आता, इसलिए caller की समय-सीमा (यहाँ 3 सेकंड) इसे रोकती है। इसके बाद `Auto` fallback करता है, तो यह प्रतीक्षा करता है `initialize` पर, जिसकी अपनी कोई समय-सीमा नहीं है, इसलिए रुके हुए peer को केवल caller की समय-सीमा (यहाँ 13 सेकंड). | द्वारा रोका जाता है। जो peer "उचित समय-सीमा के भीतर जवाब नहीं देता", वह पुराना है ([stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)). |
| `http_401_and_403_stop_both_modes_without_a_fallback` | पर 401 या 403 `server/discover` दोनों modes को रोकता है, और `WWW-Authenticate` से challenge `auth_challenge()`। कोई भी नहीं भेजता `initialize`. | 401 और 403 आते हैं [authorization](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)से, versioning से नहीं, इसलिए ये युग का प्रमाण नहीं हैं (पाठ की नीति). |
| `http_empty_400_fails_discover_and_lets_auto_fall_back` | rmcp खाली 400 को `-32600`. `Discover` में बदल देता है; `Auto` 2025-11-25 पर fallback करता है। | दोनों युगों का समर्थन करने वाला client "**कर सकता है** पहले आधुनिक अनुरोध का प्रयास करके पता लगा सकता है कि server कौन-सा युग लागू करता है। `400 Bad Request`पर, client **करना चाहिए** fallback करने से पहले response body की जाँच" ([Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#backward-compatibility)). |
| `missing_features_are_unsupported_and_never_sent` | पुराने peer में `resources` क्षमता नहीं है और `get_alerts` tool नहीं है। दोनों `unsupported`हैं, और wire में कोई `resources/list` नहीं तथा केवल एक `tools/call`है, जो `get_forecast`. | दोनों पक्षों को **करना अनिवार्य है** "केवल उन्हीं क्षमताओं का उपयोग करें जिनका सफलतापूर्वक negotiation हुआ हो" ([2025-11-25 lifecycle](https://modelcontextprotocol.io/specification/2025-11-25/basic/lifecycle#operation)). |
| `a_call_error_is_a_failure_not_a_downgrade` | token के बिना, `get_forecast` लौटाता है `-32010`। परिणाम `failed`है, client 2026-07-28 पर बना रहता है, और कोई भी `initialize`दोनों modes में नहीं भेजता। | युग का निर्णय केवल probe करता है। विफल call, जाँच करने में विफलता है (पाठ की नीति). |
| `a_guarded_discover_fails_both_modes` | जब peer अस्वीकार करता है `server/discover` के साथ `-32010`, `Discover` लौटाता है `-32010`. `Auto` इसे पुराना मानता है, भेजता है `initialize`, और लौटाता है `LegacyFallbackFailed` के साथ `-32010` और सख्त peer का `-32022`. | पहचानी गई आधुनिक त्रुटि के अलावा कोई भी चीज़ "पुराने server की पहचान करती है" ([versioning](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#backward-compatibility-with-initialization-based-versions))। पाठ की नीति अनुमति संबंधी त्रुटि पर fallback नहीं करती; Rust में, इसके लिए `Discover` का उपयोग करें। |
| `output_that_breaks_the_schema_is_a_failure` | के साथ `--bad-output`, rmcp `call_tool` खराब `structuredContent` को सफलता के रूप में लौटाता है। `try_tool` रिपोर्ट करता है `failed`, दोनों युगों में। | "Servers को **अवश्य** इस schema के अनुरूप structured results देने चाहिए। Clients को **चाहिए** कि structured results को इस schema के विरुद्ध validate करें" ([tools](https://modelcontextprotocol.io/specification/2026-07-28/server/tools)). |

के दो unit tests `src/lib.rs` जाँचते हैं `check_output` और यह कि
`prove_revision` 2026-07-28 `_meta` version के बिना अनुरोध को चिह्नित करता है।

## rmcp क्या करता है और क्या नहीं

हमने rmcp 3.12.1 में ये व्यवहार देखे। Source lines यहाँ हैं:
[Rust migration card](../../cards/rust.md).

- `Discover` कभी fallback नहीं करता। यह peer की त्रुटि लौटाता है और इसकी अपनी कोई
  समय-सीमा नहीं है।
- `Auto` आधुनिक
  त्रुटियों `-32022`, `-32021`और `-32020`को छोड़कर, probe पर किसी भी JSON-RPC त्रुटि के लिए fallback करता है। परीक्षण इसे दिखाते हैं `-32601`,
  `-32602`, `-32000`, `-32600` (HTTP)और `-32010`के लिए। यह
  10 सेकंड तक कोई जवाब न मिलने के बाद भी fallback करता है। यह timeout कॉन्फ़िगर नहीं किया जा सकता।
- के बाद `Auto` fallback करता है, तो `initialize` अनुरोध की कोई timeout नहीं होती।
  में startup को wrap करें `tokio::time::timeout` दोनों modes में।
- ऐसी सफलता जो `DiscoverResult`न हो, जैसे `{}`, दोनों modes को रोक देती है
  के साथ `ExpectedInitResult`। पाठ की stdio तालिका उस जवाब को
  पुराना मानती है, इसलिए `Auto` वहाँ fallback नहीं करता जहाँ पाठ के अनुसार ऐसा कर सकता है।
- HTTP पर, 401 या 403 transport error ही रहता है, इसलिए `Auto` downgrade
  नहीं करता। `auth_challenge()` लौटाता है `WWW-Authenticate` दोनों के लिए value,
  लेकिन `is_authorization_required()` केवल 401 के लिए है। `true` केवल 401 के लिए है।
- rmcp जाँच नहीं करता `structuredContent` के विरुद्ध `outputSchema` पर
  client। इसे स्वयं validate करें, जैसा कि `try_tool` करता है।

## असत्यापित

- **अन्य प्लेटफ़ॉर्म.** हमने परीक्षण केवल Windows पर
  `x86_64-pc-windows-gnu` toolchain के साथ चलाए। Linux, macOS और MSVC builds
  नहीं
- **Formatting और lints.** `rustfmt` और `clippy` validation toolchain में इंस्टॉल नहीं थे, इसलिए
  और `cargo fmt --check` को `cargo clippy` नहीं
  चलाया गया।
- **इसमें शामिल नहीं.** परीक्षण किसी `-32022` retry,
  `-32020` या `-32021` probe पर, MRTR `input_required` rounds, अथवा
  Tasks extension का परीक्षण नहीं करते। इस पाठ में कोई भी स्थिर peer ऐसे replies उत्पन्न नहीं करता।

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
इस दस्तावेज़ का अनुवाद AI अनुवाद सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) का उपयोग करके किया गया है। जबकि हम सटीकता के लिए प्रयास करते हैं, कृपया ध्यान दें कि स्वचालित अनुवादों में त्रुटियाँ या अशुद्धियाँ हो सकती हैं। मूल दस्तावेज़ अपनी मूल भाषा में ही प्रामाणिक स्रोत माना जाना चाहिए। महत्वपूर्ण जानकारी के लिए, पेशेवर मानव अनुवाद की सिफारिश की जाती है। इस अनुवाद के उपयोग से उत्पन्न किसी भी गलतफहमी या गलत व्याख्या के लिए हम उत्तरदायी नहीं हैं।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->