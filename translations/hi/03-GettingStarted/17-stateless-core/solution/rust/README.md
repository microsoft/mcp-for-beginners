# Rust में स्टेटलेस कोर

> यह पाठ लक्षित करता है [MCP विनिर्देश 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

खोज, प्रति-कॉल मेटाडेटा, स्पष्ट हैंडल और क्रॉस-रेप्लिका
आधिकारिक Rust SDK के साथ प्राधिकरण (`rmcp`)पढ़ें
[पाठ और केवल-स्थानीय पहचान संबंधी चेतावनी](../../README.md) HTTP मोड चलाने से पहले
इस पोर्ट में Python,
TypeScript और C# समाधानों जैसे ही टूल, वायर व्यवहार और परीक्षण हैं।

## पूर्वापेक्षाएँ और सेटअप

Rust 1.100.1 का उपयोग करें (edition 2024, `rust-version = "1.100"`)। क्रेट में
`rmcp = "=3.12.1"`; `Cargo.lock` कमिट किया गया है, इसलिए हमेशा पास करें `--locked`। इस
डायरेक्टरी में:

```powershell
cargo build --locked
```

क्लाइंट चलाने से पहले बिल्ड करें: यह साथ वाली `server` बाइनरी शुरू करता है
उसी `target` फ़ोल्डर से। Python 3.13.17 केवल `mcp==2.3.0` के लिए आवश्यक है
साझा प्रोटोकॉल परीक्षणों में [सत्यापित करें](#verify).

## चलाएँ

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

HTTP के लिए, इस सर्वर को चालू रखें। यह प्रिंट करता है
`{"url":"http://127.0.0.1:8017/mcp"}`; एक अस्थायी पोर्ट के लिए पास करें `--port 0` ।

```powershell
cargo run --locked --quiet --bin server -- --http
```

दूसरे टर्मिनल में:

```powershell
cargo run --locked --quiet --bin client -- --url http://127.0.0.1:8017/mcp
```

इन्हीं पंक्तियों की अपेक्षा करें, बस `Created on A; continued on B` (क्रम
उलटा हो सकता है)। Ctrl+C से सर्वर रोकें।

## सत्यापित करें

इस फ़ोल्डर से इन्हें चलाएँ `cargo build --locked`। macOS या Linux पर,
उपयोग करें `target/debug/server`.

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

अपेक्षा करें `4 passed` (यूनिट) और `2 passed` (`tests/wire.rs`) Cargo से, पाँच
पास हुए प्रोटोकॉल परीक्षण, एक पास हुआ ट्रांसक्रिप्ट परीक्षण (वायर चरण)और दो
सूचीबद्ध टूल। `tools/call` परिणाम में `basket_id` और
`"replica": "stdio"`.

Python हार्नेस को बनी हुई बाइनरी पर सेट करें, `cargo run`पर नहीं। हर हार्नेस
प्रत्येक उत्तर के लिए 15 सेकंड प्रतीक्षा करता है, और ठंडा `cargo run` इस समय-सीमा में गिना जाता है
।

## यहाँ rmcp क्या करता है और क्या नहीं

इस उदाहरण में बिना किसी अतिरिक्त कोड के rmcp 3.12.1 ये सुविधाएँ देता है:

- `server/discover` और प्रति-अनुरोध `_meta` जाँचें। असमर्थित संस्करण
  लौटाता है `-32022`; मेटाडेटा न होने पर लौटाता है `-32602`
  (`crates/rmcp/src/handler/server.rs`, `validate_request_meta`).
- `resultType: "complete"`, कैश-संकेत फ़ील्ड और `Mcp-Method`/`Mcp-Name`
  हेडर सत्यापन (`-32020`).
- क्लाइंट का जीवनचक्र, प्रति-अनुरोध मेटाडेटा,
  `RunningService::call_tool`में MRTR राउंड और मानक HTTP हेडर।
- लूपबैक `Host` और `Origin` जाँचें; केवल `localhost` और `127.0.0.1` ऑरिजिन
  जो HTTP का उपयोग करते हैं, स्वीकार किए जाते हैं।

यह उदाहरण लागू करता है:

- **टूल क्रम.** `ToolRouter::list_all()` टूल को नाम के अनुसार क्रमबद्ध करता है
  (`handler/server/router/tool.rs`), इसलिए `list_tools` को हाथ से लिखा गया है ताकि
  `create_basket` से पहले रहे `add_document`। यह सेट करता है `ttlMs: 0` और
  `cacheScope: "private"`.
- **जानबूझकर किया गया `1900-01-01` प्रोब.** STDIO पर, क्लाइंट एक अनुरोध के लिए
  `_meta` को इससे ओवरराइड करता है `PeerRequestOptions::with_meta`। HTTP पर, यह
  एक रॉ POST भेजता है: SDK ट्रांसपोर्ट जोड़ता है `Mcp-Method` केवल
  2026-07-28 या बाद के संस्करणों के लिए (`transport/streamable_http_client.rs`,
  `build_request_headers`).
- **पहचान, प्रतिकृतियाँ और गेटवे.** axum मिडलवेयर निम्नलिखित लागू करता है
  प्रदर्शन हेतु टोकन और केवल लूपबैक Origins स्वीकार करता है। rmcp HTTP अनुरोध
  `Parts` को अनुरोध संदर्भ में कॉपी करता है, जहाँ से हैंडलर कॉलर को पढ़ता है।
  दो प्रतिकृतियाँ और राउंड-रॉबिन गेटवे axum हैं, rmcp नहीं।
- **हैंडल.** स्टोर, 24-बाइट के यादृच्छिक हैंडल, पाँच मिनट की समय-सीमा और
  100-बास्केट की सीमा `Store`में हैं, और एक `Arc`.

यह उदाहरण रिसोर्स उपलब्ध नहीं कराता, इसलिए यह जाँचता नहीं कि `resources/read`
लौटाता है `-32602` गायब रिसोर्स के लिए। यह MRTR
`input_required` नतीजों, `subscriptions/listen`या Tasks एक्सटेंशन को भी नहीं आज़माता। rmcp
इन सभी के लिए प्रकार रखता है, लेकिन यह पाठ इनकी पुष्टि नहीं करता।

### Windows GNU टूलचेन के नोट

हमने सत्यापन किया `x86_64-pc-windows-gnu`क्योंकि MSVC टूलचेन के लिए
Visual Studio Build Tools आवश्यक हैं। GNU टूलचेन के साथ:

- निर्भरता `windows-link` को आवश्यकता है `dlltool`, जिसके लिए असेंबलर
  (`as.exe`) चाहिए, जो Rust GNU टूलचेन के साथ नहीं आता। टूलचेन का
  `dlltool` चलता है `as` अपने फ़ोल्डर से, न कि `PATH`से, इसलिए MinGW-w64
  binutils `as.exe` (और DLLs को उसके पास) कॉपी करें
  `<toolchain>\lib\rustlib\x86_64-pc-windows-gnu\bin\self-contained`। दोबारा चलाने पर
  जिसमें `as.exe` को केवल `PATH` पर रखने से यह त्रुटि आई `CreateProcess`.
- MinGW `dlltool` 260 वर्णों से लंबे पाथ पर विफल होता है। यदि बिल्ड
  रिपोर्ट करे `Can't open def file`, तो एक छोटा `CARGO_TARGET_DIR`सेट करें, जैसे
  `C:\t`। तब बाइनरी `target\debug`.

की बजाय वहीं रहेंगी। ये चरण केवल Windows GNU टूलचेन पर लागू होते हैं। Linux, macOS और MSVC
बिल्ड इस उदाहरण के लिए नहीं चलाए गए।

## माइग्रेशन में अंतर

यहाँ 2025-11-25 के आसपास के rmcp 2.x सर्वर और क्लाइंट से इस
2026-07-28 के उदाहरण तक हुए बदलाव दिए गए हैं। 2026-07-28 समर्थन वाला पहला रिलीज़ rmcp 3.0.0 था।

- **क्लाइंट शुरू करना.** rmcp 2.x में, `client_config.serve(transport)` चलता है
  `initialize`, फिर `notifications/initialized`। यह क्लाइंट कॉल करता है
  `serve_with_lifecycle` के साथ
  `ClientLifecycleMode::Discover { preferred_versions: vec![V_2026_07_28] }`.
  यह भेजता है `server/discover` और सर्वर द्वारा सूचीबद्ध पहले पसंदीदा संस्करण का चयन करता है
  ।
- **हैंडशेक.** 2025-11-25 सत्र का बातचीत द्वारा एक बार निर्धारण होता है। 2026-07-28 में कोई
  हैंडशेक नहीं है। यह सर्वर केवल 2026-07-28 सूचीबद्ध करता है, इसलिए rmcp पुराने
  `initialize` को अस्वीकार करता है `-32022`.
- **अनुरोध मेटाडेटा.** 2025-11-25 में, सत्र संस्करण और
  क्षमताएँ वहन करता है। अब हर अनुरोध में `_meta` प्रोटोकॉल संस्करण के साथ,
  क्लाइंट की जानकारी और क्लाइंट क्षमताएँ होती हैं। सर्वर असमर्थित
  संस्करण (`-32022`) या अनुपस्थित फ़ील्ड को (`-32602`).
- **HTTP.** 2025-11-25 सर्वर उपयोग करते हैं `Mcp-Session-Id`, GET स्ट्रीम और
  `with_stateful_mode`। यह सर्वर कोई सेशन हेडर नहीं भेजता। यह उपयोग करता है
  `with_legacy_session_mode(false)` (जिसका नाम बदलकर `with_stateful_mode`) और
  `with_stateless_protocol_metadata_required(true)`.
- **सर्वर स्थिति.** हैंडलर की स्थिति पहले एक सत्र तक रहती थी। HTTP पर rmcp
  अब हर अनुरोध के लिए नया हैंडलर बनाता है, इसलिए बास्केट स्टोर उसके
  बाहर रहता है।
- **टूल के नतीजे.** `call_tool` पहले लौटाते थे `CallToolResult`। अब यह
  MRTR-जागरूक `CallToolResponse`; `.into()` लौटाता है और एक
  `CallToolResult`.
- **संस्करण नीति.** संस्करण पहले निहित होता था। अब
  `supported_protocol_versions()` और `get_info().with_protocol_version(...)`
  2026-07-28 निर्दिष्ट करते हैं। क्लाइंट उपयोग करता है `Discover`, न कि `Auto`, इसलिए पुराना पीयर
  चुपचाप डाउनग्रेड होने के बजाय त्रुटि देता है।

कैसे `Discover` और `Auto` प्रोटोकॉल चुनते हैं, इसके लिए देखें
[Rust माइग्रेशन कार्ड](../../../20-migrate-legacy-peer/cards/rust.md)।
मोड की स्वयं तुलना करने के लिए, चलाएँ `lifecycle` किसी पीयर के विरुद्ध उदाहरण:

```powershell
cargo run --locked --quiet --example lifecycle -- discover target\debug\server
```

अपेक्षा करें `CONNECTED after ...: protocol 2026-07-28; tools/list -> Ok(2)`।
मोड हैं `initialize`, `discover`, `auto`, और `auto-pinned`। HTTP
पीयर के लिए, पास करें `http <url>` किसी कमांड के बजाय।

स्रोत:

- [rmcp-v3.0.0 रिलीज़ नोट्स](https://github.com/modelcontextprotocol/rust-sdk/releases/tag/rmcp-v3.0.0)
  और [RMCP 3.0 माइग्रेशन गाइड](https://github.com/modelcontextprotocol/rust-sdk/discussions/969)
- [rmcp-v3.12.1 रिलीज़](https://github.com/modelcontextprotocol/rust-sdk/releases/tag/rmcp-v3.12.1)
  और उसका [चेंजलॉग](https://github.com/modelcontextprotocol/rust-sdk/blob/rmcp-v3.12.1/crates/rmcp/CHANGELOG.md)
- विनिर्देश [चेंजलॉग](https://modelcontextprotocol.io/specification/2026-07-28/changelog),
  [जीवनचक्र](https://modelcontextprotocol.io/specification/2026-07-28/basic/lifecycle),
  और [Streamable HTTP ट्रांसपोर्ट](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
इस दस्तावेज़ का अनुवाद AI अनुवाद सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) का उपयोग करके किया गया है। जबकि हम सटीकता के लिए प्रयास करते हैं, कृपया ध्यान दें कि स्वचालित अनुवादों में त्रुटियाँ या अशुद्धियाँ हो सकती हैं। मूल दस्तावेज़ अपनी मूल भाषा में ही प्रामाणिक स्रोत माना जाना चाहिए। महत्वपूर्ण जानकारी के लिए, पेशेवर मानव अनुवाद की सिफारिश की जाती है। इस अनुवाद के उपयोग से उत्पन्न किसी भी गलतफहमी या गलत व्याख्या के लिए हम उत्तरदायी नहीं हैं।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->