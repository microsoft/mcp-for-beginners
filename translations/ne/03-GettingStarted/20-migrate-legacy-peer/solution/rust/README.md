# Rust मा पुरानो-पियर अभ्यास

> यो पाठले लक्षित गर्छ [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

यो Cargo परियोजनाले पाठको पुरानो-पियर/आधुनिक-पियर अभ्यास चलाउँछ
आधिकारिक Rust SDK, `rmcp` 3.12.1। परीक्षणहरूले स्थिर Python पियरहरू सुरु गर्छन्
[`../python`](../../../../../../03-GettingStarted/20-migrate-legacy-peer/solution/python), प्रत्येक rmcp lifecycle mode मा जडान हुन्छन्, र अभिलेख राख्छन्
प्रत्येक JSON-RPC सन्देश। तिनले कुन revision चलेको थियो प्रमाणित गर्छन्, मौन
downgrade हुँदा असफल हुन्छन्, र असमर्थित सुविधा र असफल सुविधाबीच फरक देखाउँछन्।
पढ्नुहोस् [पाठ](../../README.md) र
[Rust migration card](../../cards/rust.md) पहिले।

## पूर्वापेक्षाहरू

- Rust 1.100.1 (edition 2024, `rust-version = "1.100"`)। crate ले
  `rmcp = "=3.12.1"`पिन गर्छ, र `Cargo.lock` कमिट गरिएको छ, त्यसैले सधैँ पास गर्नुहोस्
  `--locked`.
- Python 3.13 अन `PATH` को रूपमा `python`। पियरहरूले केवल standard library प्रयोग गर्छन्,
  त्यसैले केही स्थापना गर्नुपर्दैन। अर्को interpreter प्रयोग गर्न, यसको पथमा सेट गर्नुहोस् `PYTHON`
  वातावरण चर।

HTTP परीक्षणहरूले TLS बिना rmcp को reqwest transport प्रयोग गर्छन्, त्यसैले build का लागि
C compiler आवश्यक पर्दैन। Windows GNU toolchain मा, पालना गर्नुहोस्
[Windows GNU toolchain सम्बन्धी टिप्पणीहरू](../../../17-stateless-core/solution/rust/README.md#windows-gnu-toolchain-notes)
पाठ 17 बाट।

## परीक्षणहरू चलाउनुहोस्

यो फोल्डरबाट:

```powershell
cargo test --locked
```

प्रत्येक test binary का लागि एउटा गरी चारवटा नतिजा पङ्क्ति देखिनुपर्छ:

```text
test result: ok. 2 passed; 0 failed; ... (src\lib.rs unit tests)
test result: ok. 2 passed; 0 failed; ... (tests\http.rs)
test result: ok. 4 passed; 0 failed; ... (tests\outcomes.rs)
test result: ok. 5 passed; 0 failed; ... (tests\selection.rs)
```

`tests\selection.rs` ले करिब १३ सेकेन्ड लिन्छ, किनकि `Auto` मौन पियरका लागि १० सेकेन्ड
कुर्छ र त्यसपछि fallback गर्छ। प्रत्येक startup समयसीमाभित्र चल्छ,
त्यसैले बिग्रिएको पियरले परीक्षणलाई अड्काउनुको सट्टा असफल बनाउँछ।

## परियोजनामा के छ

- [`src/lib.rs`](../../../../../../03-GettingStarted/20-migrate-legacy-peer/solution/rust/src/lib.rs) मा सहायकहरू छन्। तिनले नक्कल गर्छन्
  [`probe_client.py`](../../../../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/probe_client.py):
  - `Recording` कुनै पनि rmcp client transport लाई wrap गर्छ र प्रत्येक सन्देशलाई एउटा
    `Trace`मा लेख्छ, Python trace कै `{"dir", "message"}` ढाँचामा।
  - `connect` ले भित्र `serve_with_lifecycle` लाई कल गर्छ `tokio::time::timeout`.
  - `refuse_downgrade` rmcp ले 2026-07-28 चयन नगरेसम्म असफल हुन्छ।
  - `prove_revision` र `require_modern` के चलेको थियो भन्ने कुरा trace बाट मात्रै निर्धारण गर्छन्
    revision।
  - `try_tool` र `try_resources` फर्काउँछन् `ok`, `unsupported`, वा `failed`.
  - `check_output` ले जाँच गर्छ `structuredContent` उपकरणको
    `outputSchema`अनुसार। यसले समेट्छ `type`, `properties`, `required`, र `items`,
    जुन यस पाठको उपकरणका लागि पर्याप्त छ। उत्पादनमा पूर्ण JSON Schema validator प्रयोग गर्नुहोस्
    ।
- [`tests/selection.rs`](../../../../../../03-GettingStarted/20-migrate-legacy-peer/solution/rust/tests/selection.rs) ले समेट्छ कसरी `Discover` र `Auto`
  revision चयन गर्छन्।
- [`tests/http.rs`](../../../../../../03-GettingStarted/20-migrate-legacy-peer/solution/rust/tests/http.rs) ले Streamable HTTP जवाफहरू समेट्छ।
- [`tests/outcomes.rs`](../../../../../../03-GettingStarted/20-migrate-legacy-peer/solution/rust/tests/outcomes.rs) ले असमर्थित र असफल
  नतिजा तथा output schema समेट्छ।

पियरहरू यी हुन्:

| पियर | व्यवहार |
| --- | --- |
| `auth_error_peer.py` सँग `WEATHER_TOKEN=let-me-in` | कडा 2026-07-28 server। यसले अस्वीकार गर्छ `initialize` सँग `-32022`। token बिना, `get_forecast` फर्काउँछ `-32010`. |
| `legacy_peer.py --discover-error <reply>` | केवल `tools` क्षमता भएको स्थिर 2025-11-25 server। `<reply>` यसले जवाफ दिने तरिका निर्धारण गर्छ `server/discover`. |
| `broken_peer.py --mode silent` | अनुरोधहरू पढ्छ र कहिल्यै जवाफ दिँदैन। |
| `http_peer.py --discover-status <status>` | जवाफ दिने स्थिर 2025-11-25 Streamable HTTP server `server/discover` सँग `<status>`. |

## प्रत्येक परीक्षणले के प्रमाणित गर्छ

| परीक्षण | यसले के प्रमाणित गर्छ | Spec नियम |
| --- | --- | --- |
| `discover_runs_2026_07_28_against_a_modern_peer` | `Discover` ले 2026-07-28 चयन गर्छ। wire मा `server/discover`, `tools/list`, `tools/call`हुन्छ, कुनै `initialize`. `get_forecast` फर्काउँछ `structuredContent` यसको `outputSchema`सँग मेल खाने, र `require_modern` trace स्वीकार गर्छ। | दुवै युगसँग मिल्ने client "**गर्नुपर्छ** जाँच गर्न `server/discover` कुनै पनि अर्को अनुरोध पठाउनुअघि" ([stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)). |
| `auto_falls_back_where_discover_fails_loudly` | विरुद्ध `-32601`, `-32602`, र `-32000`, `Discover` केवल `server/discover`. `Auto` पठाएपछि पियरको त्रुटि फर्काउँछ `initialize` 2025-11-25 मा, र 2025-11-25 चयन गर्छ, अनि `refuse_downgrade` यसलाई समात्छ। एउटा `{}` नतिजाले दुवै mode रोक्छ `ExpectedInitResult`। आधुनिक पियरविरुद्ध, `Auto` ले 2026-07-28 पनि चयन गर्छ। | "Fallback **हुनुहुँदैन** एउटै निश्चित error code मा निर्भर" ([stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility))। पुरानो server विरुद्ध आधुनिक-मात्र client असफल हुन्छ: "stdio मा, clientहरूले **गर्नुपर्छ** पहिले पठाउन `server/discover` निश्चित रूपमा असफल हुन; त्यसपछि client ले प्रयोगकर्तालाई काम लाग्ने त्रुटि देखाउँछ" ([versioning](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#backward-compatibility-with-initialization-based-versions)). |
| `unpinned_auto_asks_initialize_for_2026_07_28` | बिना `legacy_version`, fallback ले `initialize` 2026-07-28 माग्छ, जुन `ClientConfig` version हो। पुरानो पियरले अझै 2025-11-25 मा जवाफ दिन्छ। | SDK को व्यवहार। हेर्नुहोस् [कार्ड](../../cards/rust.md#how-discover-and-auto-select-a-revision). |
| `require_modern_rejects_a_legacy_trace` | trace guard ले उपकरण कल सफल भए पनि 2025-11-25 trace अस्वीकार गर्छ। असफल `Discover` ले अप्रमाणित trace छोड्छ, जसलाई guard ले पनि अस्वीकार गर्छ। | उही versioning नियम: काम लाग्ने त्रुटि देखाउनुहोस्, चुपचाप नचलाउनुहोस्। |
| `silent_peers_are_bounded` | `Auto` १० सेकेन्डको मौनतापछि fallback गर्छ। `Discover` आफैँ कहिल्यै फर्काउँदैन, त्यसैले कल गर्ने पक्षको समयसीमा (यहाँ ३ सेकेन्ड) यसलाई रोक्छ। पछि `Auto` fallback भएपछि, यसले कुर्छ `initialize` आफ्नै समयसीमा नभएको, त्यसैले मृत पियरलाई कल गर्ने पक्षको समयसीमा (यहाँ १३ सेकेन्ड). | भित्र जवाफ नदिने" पियर पुरानो हो ([stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)). |
| `http_401_and_403_stop_both_modes_without_a_fallback` | मा 401 वा 403 `server/discover` दुवै mode रोक्छ, जसमा `WWW-Authenticate` बाट आएको चुनौती `auth_challenge()`। कुनैले पनि पठाउँदैन `initialize`. | 401 र 403 यीबाट आउँछन् [प्राधिकरण](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization), versioning बाट होइन, त्यसैले ती युगको प्रमाण होइनन् (पाठको नीति). |
| `http_empty_400_fails_discover_and_lets_auto_fall_back` | rmcp ले खाली 400 लाई `-32600`. `Discover` फर्काउँछ; `Auto` 2025-11-25 मा fallback गर्छ। | दुवै युगसँग मिल्ने client "**सक्छ** पहिले आधुनिक अनुरोध प्रयास गरेर server ले कुन युग लागू गर्छ पत्ता लगाउन। `400 Bad Request`मा, client ले **गर्नुपर्छ** fallback गर्नुअघि जवाफको body जाँच्न" ([Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#backward-compatibility)). |
| `missing_features_are_unsupported_and_never_sent` | पुरानो पियरसँग छैन `resources` क्षमता र छैन `get_alerts` उपकरण। दुवै `unsupported`छन्, र wire मा छैन `resources/list` र एउटा मात्र `tools/call`, का लागि `get_forecast`. | दुवै पक्षले **गर्नैपर्छ** "सफलतापूर्वक negotiate गरिएका क्षमताहरू मात्र प्रयोग गर्नुहोस्" ([2025-11-25 lifecycle](https://modelcontextprotocol.io/specification/2025-11-25/basic/lifecycle#operation)). |
| `a_call_error_is_a_failure_not_a_downgrade` | token बिना, `get_forecast` फर्काउँछ `-32010`। नतिजा `failed`हो, client 2026-07-28 मै रहन्छ, र कुनैले पनि पठाउँदैन `initialize`, दुवै mode मा। | युगको निर्णय probe ले मात्र गर्छ। असफल call भनेको अनुसन्धान गर्न नसक्नु हो (पाठको नीति). |
| `a_guarded_discover_fails_both_modes` | पियरले अस्वीकार गर्दा `server/discover` सँग `-32010`, `Discover` फर्काउँछ `-32010`. `Auto` यसलाई पुरानो ठान्छ, पठाउँछ `initialize`, र फर्काउँछ `LegacyFallbackFailed` लाई `-32010` र कडा पियरको `-32022`. | चिनिएको आधुनिक त्रुटिबाहेक अरू कुनै पनि कुरा "पुरानो server पहिचान गर्छ" ([versioning](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#backward-compatibility-with-initialization-based-versions))। पाठको नीतिले अनुमति त्रुटिमा fallback गर्दैन; Rust मा यसको सट्टा प्रयोग गर्नुहोस् `Discover` । |
| `output_that_breaks_the_schema_is_a_failure` | सँग `--bad-output`, rmcp ले `call_tool` गलत `structuredContent` लाई सफलताको रूपमा फर्काउँछ। `try_tool` रिपोर्ट गर्छ `failed`, दुवै युगमा। | "Serverहरूले **गर्नैपर्छ** यस schema अनुरूपका संरचित नतिजा दिन। Clientहरूले **गर्नुपर्छ** यस schema अनुसार संरचित नतिजाहरू प्रमाणित गर्न" ([tools](https://modelcontextprotocol.io/specification/2026-07-28/server/tools)). |

का दुई unit test `src/lib.rs` ले जाँच्छन् `check_output` र त्यो
`prove_revision` ले 2026-07-28 `_meta` version नभएको अनुरोध चिनाउँछ।

## rmcp ले के गर्छ र के गर्दैन

हामीले यी व्यवहारहरू rmcp 3.12.1 मा अवलोकन गर्‍यौँ। स्रोतका पङ्क्तिहरू
[Rust migration card](../../cards/rust.md).

- `Discover` कहिल्यै fallback गर्दैन। यसले पियरको त्रुटि फर्काउँछ, र यसको आफ्नै
  समयसीमा छैन।
- `Auto` आधुनिक
  त्रुटिबाहेक probe मा आउने कुनै पनि JSON-RPC त्रुटिमा fallback गर्छ `-32022`, `-32021`, र `-32020`। परीक्षणहरूले यो देखाउँछन् `-32601`,
  `-32602`, `-32000`, `-32600` (HTTP)मा, र `-32010`। यसले पनि fallback गर्छ
  १० सेकेन्डको मौनतापछि। यो समयसीमा कन्फिगर गर्न सकिँदैन।
- पछि `Auto` fallback भएपछि, `initialize` अनुरोधमा समयसीमा हुँदैन।
  मा wrap गर्नुहोस् `tokio::time::timeout` दुवै mode मा।
- नभएको सफलता `DiscoverResult`जस्तै `{}`ले दुवै mode रोक्छ
  सँग `ExpectedInitResult`। पाठको stdio तालिकाले त्यो जवाफलाई
  पुरानो मान्छ, त्यसैले `Auto` पाठले अनुमति दिएको अवस्थामा fallback गर्दैन।
- HTTP मा, 401 वा 403 transport error कै रूपमा रहन्छ, त्यसैले `Auto` ले
  downgrade गर्दैन। `auth_challenge()` ले `WWW-Authenticate` दुवैका लागि मान
  फर्काउँछ, तर `is_authorization_required()` केवल `true` 401 का लागि हो।
- rmcp ले जाँच गर्दैन `structuredContent` लाई `outputSchema` मा
  client। पाठ आफैँ प्रमाणित गर्नुहोस्, जसरी `try_tool` ले गर्छ।

## अप्रमाणित

- **अन्य प्लेटफर्महरू.** हामीले परीक्षणहरू केवल Windows मा
  `x86_64-pc-windows-gnu` toolchain प्रयोग गरेर चलायौँ। Linux, macOS, र MSVC build हरू
  चलाइएनन्।
- **Formatting र lint.** `rustfmt` र `clippy` validation toolchain मा स्थापना गरिएका थिएनन्, त्यसैले
  र `cargo fmt --check` चलाइएनन्। `cargo clippy` र
  चलाइएनन्।
- **समेटिएको छैन.** परीक्षणहरूले एउटा `-32022` retry,
  `-32020` वा `-32021` probe मा MRTR `input_required` rounds, वा
  Tasks extension परीक्षण गर्दैनन्। यस पाठको कुनै पनि स्थिर पियरले ती जवाफहरू दिँदैन।

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
यो दस्तावेज़ AI अनुवाद सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) प्रयोग गरेर अनुवाद गरिएको हो। हामी सही हुन प्रयास गर्छौं, तर कृपया जानकार हुनुस् कि स्वचालित अनुवादमा त्रुटिहरू वा अशुद्धताहरू हुन सक्छन्। मूल दस्तावेज़ यसको मूल भाषामा आधिकारिक स्रोत मानिनुपर्छ। महत्वपूर्ण जानकारीका लागि व्यावसायिक मानव अनुवाद सिफारिस गरिन्छ। यस अनुवादको प्रयोगबाट उत्पन्न कुनै पनि गलत बुझाइ वा त्रुटिको लागि हामी जिम्मेवार छैनौं।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->