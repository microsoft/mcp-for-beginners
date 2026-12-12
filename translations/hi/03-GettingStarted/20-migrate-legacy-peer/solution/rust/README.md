# Rust में पुराने peer का अभ्यास

> यह पाठ लक्षित करता है [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

यह Cargo प्रोजेक्ट पाठ का पुराने-peer/आधुनिक-peer अभ्यास चलाता है
आधिकारिक Rust SDK, `rmcp` 3.12.1 के साथ। परीक्षण इनमें जमे हुए Python peer शुरू करते हैं
[`../python`](../../../../../../03-GettingStarted/20-migrate-legacy-peer/solution/python), हर rmcp lifecycle mode से जुड़ते हैं, और दर्ज करते हैं
हर JSON-RPC संदेश। वे साबित करते हैं कि कौन-सा revision चला, चुपचाप
downgrade होने पर विफल होते हैं, और unsupported feature को विफल feature से अलग बताते हैं।
पहले पढ़ें [पाठ](../../README.md) और
[Rust migration card](../../cards/rust.md) ।

## पूर्वापेक्षाएँ

- Rust 1.100.1 (edition 2024, `rust-version = "1.100"`)। crate में pin किया गया है
  `rmcp = "=3.12.1"`, और `Cargo.lock` commit किया गया है, इसलिए हमेशा इसे पास करें
  `--locked`.
- Python 3.13 `PATH` को `python`। peer केवल standard library का उपयोग करते हैं,
  इसलिए कुछ भी इंस्टॉल करने की ज़रूरत नहीं है। कोई अन्य interpreter उपयोग करने के लिए, सेट करें `PYTHON`
  environment variable को उसके path पर।

HTTP परीक्षण बिना TLS के rmcp के reqwest transport का उपयोग करते हैं, इसलिए build को
C compiler की ज़रूरत नहीं है। Windows GNU toolchain पर, पाठ 17 के
[Windows GNU toolchain संबंधी टिप्पणियों](../../../17-stateless-core/solution/rust/README.md#windows-gnu-toolchain-notes)
का पालन करें।

## परीक्षण चलाएँ

इस फ़ोल्डर से:

```powershell
cargo test --locked
```

चार परिणाम पंक्तियों की अपेक्षा करें, हर test binary के लिए एक:

```text
test result: ok. 2 passed; 0 failed; ... (src\lib.rs unit tests)
test result: ok. 2 passed; 0 failed; ... (tests\http.rs)
test result: ok. 4 passed; 0 failed; ... (tests\outcomes.rs)
test result: ok. 5 passed; 0 failed; ... (tests\selection.rs)
```

`tests\selection.rs` में लगभग 13 सेकंड लगते हैं, क्योंकि `Auto` चुप peer के लिए 10 सेकंड
प्रतीक्षा करता है, फिर fallback करता है। हर startup समय-सीमा के भीतर चलता है,
इसलिए खराब peer परीक्षण को अटकाने के बजाय विफल कर देता है।

## प्रोजेक्ट में क्या है

- [`src/lib.rs`](../../../../../../03-GettingStarted/20-migrate-legacy-peer/solution/rust/src/lib.rs) में helper हैं। वे इसकी प्रतिकृति बनाते हैं
  [`probe_client.py`](../../../../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/probe_client.py):
  - `Recording` किसी भी rmcp client transport को wrap करता है और हर संदेश को एक
    `Trace`में लिखता है, उसी `{"dir", "message"}` रूप में जैसे Python traces में होता है।
  - `connect` कॉल करता है `serve_with_lifecycle` के भीतर `tokio::time::timeout`.
  - `refuse_downgrade` विफल होता है, जब तक rmcp ने 2026-07-28 नहीं चुना हो।
  - `prove_revision` और `require_modern` केवल trace से तय करते हैं कि कौन-सा
    revision चला।
  - `try_tool` और `try_resources` लौटाते हैं `ok`, `unsupported`, या `failed`.
  - `check_output` जाँचता है `structuredContent` tool के
    `outputSchema`के विरुद्ध। इसमें शामिल हैं `type`, `properties`, `required`, और `items`,
    जो इस पाठ के tool के लिए पर्याप्त है। उत्पादन में पूर्ण JSON Schema validator
    का उपयोग करें।
- [`tests/selection.rs`](../../../../../../03-GettingStarted/20-migrate-legacy-peer/solution/rust/tests/selection.rs) बताता है कि कैसे `Discover` revision चुनते हैं। `Auto`
  Streamable HTTP replies को कवर करता है।
- [`tests/http.rs`](../../../../../../03-GettingStarted/20-migrate-legacy-peer/solution/rust/tests/http.rs) unsupported और failed
- [`tests/outcomes.rs`](../../../../../../03-GettingStarted/20-migrate-legacy-peer/solution/rust/tests/outcomes.rs) परिणामों और output schema को कवर करता है।
  परिणामों और output schema को कवर करता है।

peer ये हैं:

| Peer | व्यवहार |
| --- | --- |
| `auth_error_peer.py` के साथ `WEATHER_TOKEN=let-me-in` | सख्त 2026-07-28 server। यह अस्वीकार करता है `initialize` के साथ `-32022`। token के बिना, `get_forecast` लौटाता है `-32010`. |
| `legacy_peer.py --discover-error <reply>` | जमा हुआ 2025-11-25 server, जिसमें केवल `tools` क्षमता है। `<reply>` तय करता है कि यह कैसे जवाब देता है `server/discover`. |
| `broken_peer.py --mode silent` | requests पढ़ता है और कभी जवाब नहीं देता। |
| `http_peer.py --discover-status <status>` | जमा हुआ 2025-11-25 Streamable HTTP server, जो जवाब देता है `server/discover` के साथ `<status>`. |

## हर परीक्षण क्या साबित करता है

| परीक्षण | यह क्या साबित करता है | Spec नियम |
| --- | --- | --- |
| `discover_runs_2026_07_28_against_a_modern_peer` | `Discover` 2026-07-28 चुनता है। wire में है `server/discover`, `tools/list`, `tools/call`, बिना किसी `initialize`. `get_forecast` लौटाता है `structuredContent` जो इसके `outputSchema`से मेल खाता है, और `require_modern` trace को स्वीकार करता है। | दोनों युगों का client "**करना चाहिए** के साथ probe `server/discover` करना चाहिए, कोई अन्य request भेजने से पहले" ([stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)). |
| `auto_falls_back_where_discover_fails_loudly` | के विरुद्ध `-32601`, `-32602`, और `-32000`, `Discover` केवल `server/discover`. `Auto` भेजने के बाद peer की त्रुटि लौटाता है `initialize` 2025-11-25 पर भेजता है और 2025-11-25 चुनता है, तथा `refuse_downgrade` इसे पकड़ता है। एक `{}` परिणाम दोनों modes को रोक देता है `ExpectedInitResult`। आधुनिक peer के विरुद्ध, `Auto` 2026-07-28 भी चुनता है। | "Fallback **नहीं** होना चाहिए कि वह किसी एक खास error code पर निर्भर हो" ([stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility))। पुराने server के विरुद्ध modern-only client विफल होता है: "stdio पर, clients **को** पहले भेजना `server/discover` चाहिए ताकि निश्चित रूप से विफल हो; फिर client उपयोगकर्ता को कार्रवाई योग्य त्रुटि बताता है" ([versioning](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#backward-compatibility-with-initialization-based-versions)). |
| `unpinned_auto_asks_initialize_for_2026_07_28` | के बिना `legacy_version`, fallback `initialize` 2026-07-28 माँगता है, जो `ClientConfig` version है। पुराना peer फिर भी 2025-11-25 का जवाब देता है। | SDK का व्यवहार। देखें [कार्ड](../../cards/rust.md#how-discover-and-auto-select-a-revision). |
| `require_modern_rejects_a_legacy_trace` | trace guard 2025-11-25 trace को अस्वीकार करता है, भले ही tool call सफल रही हो। विफल `Discover` ऐसी trace छोड़ता है जो प्रमाणित नहीं है; guard उसे भी अस्वीकार करता है। | वही versioning नियम: कार्रवाई योग्य त्रुटि दिखाएँ, चुपचाप आगे न बढ़ें। |
| `silent_peers_are_bounded` | `Auto` 10 सेकंड तक कोई जवाब न मिलने पर fallback करता है। `Discover` अपने आप कभी लौटता नहीं, इसलिए caller की समय-सीमा (यहाँ 3 सेकंड) इसे रोकती है। इसके बाद `Auto` fallback करता है, यह प्रतीक्षा करता है `initialize` पर, जिसकी अपनी कोई समय-सीमा नहीं है; इसलिए रुका हुआ peer केवल caller की समय-सीमा से (यहाँ 13 सेकंड). | रुकता है। जो peer "उचित समय-सीमा के भीतर जवाब नहीं देता", वह पुराना है ([stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)). |
| `http_401_and_403_stop_both_modes_without_a_fallback` | पर 401 या 403 `server/discover` दोनों modes को रोकता है, और `WWW-Authenticate` का challenge `auth_challenge()`से। कोई भी `initialize`. | 401 और 403 आते हैं [authorization](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)से, versioning से नहीं, इसलिए वे युग का प्रमाण नहीं हैं (पाठ की नीति). |
| `http_empty_400_fails_discover_and_lets_auto_fall_back` | rmcp खाली 400 को बदल देता है `-32600`. `Discover` उसे लौटाता है; `Auto` 2025-11-25 पर fallback करता है। | दोनों युगों का client "**कर सकता है** कि पहले modern request भेजकर पता लगाए कि server कौन-सा युग लागू करता है। `400 Bad Request`पर, client **को** fallback करने से पहले response body जाँचनी चाहिए" ([Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#backward-compatibility)). |
| `missing_features_are_unsupported_and_never_sent` | पुराने peer में नहीं है `resources` क्षमता, और इसमें नहीं है `get_alerts` tool। दोनों `unsupported`हैं, और wire में नहीं है `resources/list` और केवल एक `tools/call`, के लिए `get_forecast`. | दोनों पक्षों **को** "केवल उन्हीं क्षमताओं का उपयोग करना चाहिए जिन पर सफलतापूर्वक बातचीत हुई हो" ([2025-11-25 lifecycle](https://modelcontextprotocol.io/specification/2025-11-25/basic/lifecycle#operation)). |
| `a_call_error_is_a_failure_not_a_downgrade` | token के बिना, `get_forecast` लौटाता है `-32010`। परिणाम `failed`है, client 2026-07-28 पर बना रहता है, और कुछ भी नहीं भेजता `initialize`, दोनों modes में। | युग का निर्णय केवल probe करता है। विफल call जाँच-पड़ताल की विफलता है (पाठ की नीति). |
| `a_guarded_discover_fails_both_modes` | जब peer अस्वीकार करता है `server/discover` के साथ `-32010`, `Discover` लौटाता है `-32010`. `Auto` उसे पुराना मानता है, भेजता है `initialize`, और लौटाता है `LegacyFallbackFailed` को `-32010` और सख्त peer का `-32022`. | पहचानी गई modern त्रुटि के अलावा कुछ भी "पुराने server की पहचान करता है" ([versioning](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#backward-compatibility-with-initialization-based-versions))। पाठ की नीति permission error पर fallback नहीं करती; Rust में इसके लिए उपयोग करें `Discover` । |
| `output_that_breaks_the_schema_is_a_failure` | के साथ `--bad-output`, rmcp `call_tool` खराब `structuredContent` को सफलता के रूप में लौटाता है। `try_tool` रिपोर्ट करता है `failed`, दोनों युगों में। | "Servers **को** ऐसे structured results देने चाहिए जो इस schema के अनुरूप हों। Clients **को** इस schema के अनुसार structured results की जाँच करनी चाहिए" ([tools](https://modelcontextprotocol.io/specification/2026-07-28/server/tools)). |

दो unit tests `src/lib.rs` जाँचते हैं `check_output` और यह कि
`prove_revision` 2026-07-28 `_meta` version के बिना request को चिह्नित करता है।

## rmcp क्या करता है और क्या नहीं

हमने ये व्यवहार rmcp 3.12.1 में देखे। source की पंक्तियाँ यहाँ हैं
[Rust migration card](../../cards/rust.md).

- `Discover` कभी fallback नहीं करता। यह peer की त्रुटि लौटाता है, और इसकी अपनी
  कोई समय-सीमा नहीं है।
- `Auto` probe पर JSON-RPC की किसी भी त्रुटि पर fallback करता है, सिवाय modern
  त्रुटियों `-32022`, `-32021`के, और `-32020`के। परीक्षण इसे इनके लिए दिखाते हैं `-32601`,
  `-32602`, `-32000`, `-32600` (HTTP)के लिए, और `-32010`के लिए। यह इसके बाद भी fallback करता है
  10 सेकंड तक कोई जवाब न मिलने पर। इस समय-सीमा को कॉन्फ़िगर नहीं किया जा सकता।
- इसके बाद `Auto` fallback करता है, `initialize` request की कोई समय-सीमा नहीं होती। Wrap करें
  startup को `tokio::time::timeout` दोनों modes में।
- ऐसी सफलता जो `DiscoverResult`न हो, जैसे `{}`, दोनों modes को रोक देती है
  के साथ `ExpectedInitResult`। पाठ की stdio तालिका उस जवाब को
  पुराना मानती है, इसलिए `Auto` जहाँ पाठ कहता है कि वह कर सकता है, वहाँ fallback नहीं करता।
- HTTP पर, 401 या 403 transport error बना रहता है, इसलिए `Auto` downgrade
  नहीं करता। `auth_challenge()` लौटाता है `WWW-Authenticate` दोनों के लिए value,
  लेकिन `is_authorization_required()` केवल 401 के लिए है। `true` केवल 401 के लिए है।
- rmcp जाँच नहीं करता `structuredContent` को `outputSchema` पर
  client। इसे स्वयं validate करें, जैसा `try_tool` करता है।

## असत्यापित

- **अन्य प्लेटफ़ॉर्म.** हमने परीक्षण केवल Windows पर
  `x86_64-pc-windows-gnu` toolchain के साथ चलाए। Linux, macOS और MSVC builds नहीं
  चलाए गए।
- **Formatting और lints.** `rustfmt` और `clippy` validation toolchain में इंस्टॉल नहीं थे, इसलिए
  और `cargo fmt --check` को `cargo clippy` नहीं
  चलाया गया।
- **शामिल नहीं.** परीक्षण इसमें कोई `-32022` retry,
  `-32020` या `-32021` probe पर, MRTR `input_required` rounds, या
  Tasks extension का परीक्षण नहीं करते। इस पाठ का कोई भी जमा हुआ peer ऐसे जवाब नहीं देता।

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
इस दस्तावेज़ का अनुवाद AI अनुवाद सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) का उपयोग करके किया गया है। जबकि हम सटीकता के लिए प्रयास करते हैं, कृपया ध्यान दें कि स्वचालित अनुवादों में त्रुटियाँ या अशुद्धियाँ हो सकती हैं। मूल दस्तावेज़ अपनी मूल भाषा में ही प्रामाणिक स्रोत माना जाना चाहिए। महत्वपूर्ण जानकारी के लिए, पेशेवर मानव अनुवाद की सिफारिश की जाती है। इस अनुवाद के उपयोग से उत्पन्न किसी भी गलतफहमी या गलत व्याख्या के लिए हम उत्तरदायी नहीं हैं।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->