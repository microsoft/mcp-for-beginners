# Rust में स्टेटलेस कोर

> यह पाठ लक्षित करता है [MCP विनिर्देश 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

डिस्कवरी, प्रति-कॉल मेटाडेटा, स्पष्ट हैंडल और प्रतिकृति-पार
आधिकारिक Rust SDK के साथ प्राधिकरण (`rmcp`)। पढ़ें
[पाठ और केवल-स्थानीय पहचान संबंधी चेतावनी](../../README.md) HTTP
मोड चलाने से पहले। इस पोर्ट में Python,
TypeScript और C# समाधानों जैसे ही टूल, वायर व्यवहार और परीक्षण हैं।

## पूर्वापेक्षाएँ और सेटअप

Rust 1.100.1 का उपयोग करें (edition 2024, `rust-version = "1.100"`)। क्रेट में
`rmcp = "=3.12.1"`; `Cargo.lock` कमिट किया गया है, इसलिए हमेशा `--locked`पास करें।
इस डायरेक्टरी में:

```powershell
cargo build --locked
```

क्लाइंट चलाने से पहले बिल्ड करें: यह साथ वाली `server` बाइनरी को
उसी `target` फ़ोल्डर से शुरू करता है। Python 3.13.17 और `mcp==2.3.0` की ज़रूरत केवल
में साझा प्रोटोकॉल परीक्षणों के लिए है [सत्यापित करें](#verify).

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
`{"url":"http://127.0.0.1:8017/mcp"}`; अस्थायी पोर्ट के लिए `--port 0` पास करें।

```powershell
cargo run --locked --quiet --bin server -- --http
```

दूसरे टर्मिनल में:

```powershell
cargo run --locked --quiet --bin client -- --url http://127.0.0.1:8017/mcp
```

इसी तरह की पंक्तियों की अपेक्षा करें, बस `Created on A; continued on B` (क्रम
उलटा)हो सकता है। सर्वर रोकने के लिए Ctrl+C दबाएँ।

## सत्यापित करें

इस फ़ोल्डर से इन्हें चलाएँ, `cargo build --locked`के बाद। macOS या Linux पर,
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
पास हुए प्रोटोकॉल परीक्षण, एक पास हुआ ट्रांसक्रिप्ट परीक्षण, (नौ वायर चरण), और दो
सूचीबद्ध टूल। `tools/call` परिणाम में एक `basket_id` और
`"replica": "stdio"`.

Python हार्नेस को निर्मित बाइनरी पर इंगित करें, `cargo run`पर नहीं। हर हार्नेस
हर उत्तर के लिए 15 सेकंड प्रतीक्षा करता है, और धीमा `cargo run` कम्पाइल समय भी
उस प्रतीक्षा में गिना जाता है।

## यहाँ rmcp क्या करता है और क्या नहीं

इस नमूने में बिना किसी अतिरिक्त कोड के rmcp 3.12.1 ये सुविधाएँ देता है:

- `server/discover` और प्रति-अनुरोध `_meta` जाँचें। असमर्थित संस्करण पर
  लौटाता है; `-32022`गुम मेटाडेटा पर लौटाता है `-32602`
  (`crates/rmcp/src/handler/server.rs`, `validate_request_meta`).
- `resultType: "complete"`, कैश-संकेत फ़ील्ड और `Mcp-Method`/`Mcp-Name`
  हेडर सत्यापन (`-32020`).
- क्लाइंट जीवनचक्र, प्रति-अनुरोध मेटाडेटा,
  `RunningService::call_tool`में MRTR राउंड और मानक HTTP हेडर।
- लूपबैक `Host` और `Origin` जाँचें; केवल `localhost` और `127.0.0.1` ओरिजिन
  जो HTTP का उपयोग करते हैं, स्वीकार किए जाते हैं।

यह नमूना लागू करता है:

- **टूल क्रम.** `ToolRouter::list_all()` टूल को नाम के अनुसार क्रमबद्ध करता है
  (`handler/server/router/tool.rs`), इसलिए `list_tools` को हाथ से लिखा गया है ताकि
  `create_basket` से पहले `add_document`आए। यह `ttlMs: 0` और
  `cacheScope: "private"`.
- **जानबूझकर किया गया `1900-01-01` प्रोब.** STDIO पर, क्लाइंट एक अनुरोध के लिए
  `_meta` को ओवरराइड करके `PeerRequestOptions::with_meta`करता है। HTTP पर, यह
  एक रॉ POST भेजता है: SDK ट्रांसपोर्ट जोड़ता है `Mcp-Method` केवल
  2026-07-28 या उसके बाद के लिए (`transport/streamable_http_client.rs`,
  `build_request_headers`).
- **पहचान, प्रतिकृतियाँ और गेटवे.** axum मिडलवेयर इनका प्रवर्तन करता है
  शिक्षण टोकन और केवल लूपबैक Origins स्वीकार करता है। rmcp HTTP अनुरोध को अनुरोध संदर्भ
  `Parts` में कॉपी करता है, जहाँ से हैंडलर कॉलर की जानकारी पढ़ता है।
  दो प्रतिकृतियाँ और राउंड-रॉबिन गेटवे axum हैं, rmcp नहीं।
- **हैंडल.** स्टोर, 24-बाइट के यादृच्छिक हैंडल, पाँच मिनट की समय-सीमा और
  100-बास्केट की सीमा `Store`में रहते हैं और एक `Arc`.

यह नमूना संसाधन उपलब्ध नहीं कराता, इसलिए यह जाँचता नहीं कि `resources/read`
लौटाता है `-32602` गुम संसाधन के लिए। यह MRTR
`input_required` परिणामों, `subscriptions/listen`या Tasks एक्सटेंशन को भी आज़माता नहीं है। rmcp
इन सभी के लिए प्रकार उपलब्ध कराता है, लेकिन यह पाठ उनका सत्यापन नहीं करता।

### Windows GNU टूलचेन संबंधी टिप्पणियाँ

हमने सत्यापन किया `x86_64-pc-windows-gnu`के साथ, क्योंकि MSVC टूलचेन के लिए
Visual Studio Build Tools चाहिए। GNU टूलचेन के साथ:

- इस `windows-link` निर्भरता को चाहिए `dlltool`, जिसके लिए एक असेंबलर चाहिए
  (`as.exe`) जो Rust GNU टूलचेन के साथ नहीं आता। टूलचेन का
  `dlltool` चलता है `as` अपनी डायरेक्टरी से, न कि `PATH`से, इसलिए MinGW-w64
  binutils `as.exe` (और उसके DLLs को उसके बगल में) कॉपी करें।
  `<toolchain>\lib\rustlib\x86_64-pc-windows-gnu\bin\self-contained`। दोबारा चलाने पर
  जिसने `as.exe` को केवल `PATH` पर रखा, वह `CreateProcess`.
- के साथ विफल हुआ। `dlltool` MinGW
  260 वर्णों से लंबे पथों पर विफल होता है। यदि बिल्ड `Can't open def file`की रिपोर्ट करता है, तो एक छोटा `CARGO_TARGET_DIR`सेट करें, जैसे
  `C:\t`। बाइनरी तब वहाँ रहती हैं, `target\debug`.

इन चरणों का उपयोग केवल Windows GNU टूलचेन पर लागू होता है। Linux, macOS और MSVC
बिल्ड इस नमूने के लिए नहीं चलाए गए।

## माइग्रेशन में बदलाव

ये 2025-11-25 के आसपास के rmcp 2.x सर्वर और क्लाइंट से इस
2026-07-28 नमूने में किए गए बदलाव हैं। 2026-07-28 के समर्थन वाला पहला रिलीज़ rmcp 3.0.0 था।

- **क्लाइंट शुरू करना.** rmcp 2.x में, `client_config.serve(transport)` चलाता है
  `initialize`, फिर `notifications/initialized`। यह क्लाइंट
  `serve_with_lifecycle` को
  `ClientLifecycleMode::Discover { preferred_versions: vec![V_2026_07_28] }`.
  के साथ कॉल करता है `server/discover` भेजता है और सर्वर द्वारा सूचीबद्ध पहला पसंदीदा संस्करण चुनता है।
  ।
- **हैंडशेक.** 2025-11-25 सत्र पर एक बार बातचीत होती है। 2026-07-28 में कोई
  हैंडशेक नहीं है। यह सर्वर केवल 2026-07-28 सूचीबद्ध करता है, इसलिए rmcp पुराने
  `initialize` को `-32022`.
- **के साथ अस्वीकार करता है।.** अनुरोध मेटाडेटा
  2025-11-25 में, सत्र में संस्करण और `_meta` क्षमताएँ होती हैं। अब हर अनुरोध में
  प्रोटोकॉल संस्करण,
  क्लाइंट जानकारी और क्लाइंट क्षमताओं के साथ आता है। सर्वर असमर्थित (`-32022`) संस्करण या गुम फ़ील्ड को अस्वीकार करता है (`-32602`).
- **HTTP.** 2025-11-25 सर्वर उपयोग करते हैं `Mcp-Session-Id`, GET स्ट्रीम और
  `with_stateful_mode`। यह सर्वर कोई सत्र हेडर नहीं भेजता। यह उपयोग करता है
  `with_legacy_session_mode(false)` (जिसका नाम बदलकर `with_stateful_mode`) और
  `with_stateless_protocol_metadata_required(true)`.
- **सर्वर स्थिति.** हैंडलर की स्थिति पहले एक सत्र तक रहती थी। HTTP पर, rmcp
  अब हर अनुरोध के लिए नया हैंडलर बनाता है, इसलिए बास्केट स्टोर उसके बाहर
  रहता है।
- **टूल परिणाम.** `call_tool` पहले लौटाते थे `CallToolResult`। अब यह
  MRTR-जागरूक `CallToolResponse`; `.into()` लौटाता है
  `CallToolResult`.
- **संस्करण नीति.** संस्करण पहले अंतर्निहित होता था। अब
  `supported_protocol_versions()` और `get_info().with_protocol_version(...)`
  2026-07-28 निर्दिष्ट करते हैं। क्लाइंट उपयोग करता है `Discover`, न कि `Auto`, इसलिए पुराने पीयर के साथ
  त्रुटि होती है, चुपचाप डाउनग्रेड नहीं।

यह जानने के लिए कि `Discover` और `Auto` प्रोटोकॉल कैसे चुनते हैं, देखें
[Rust माइग्रेशन कार्ड](../../../20-migrate-legacy-peer/cards/rust.md)।
मोडों की स्वयं तुलना करने के लिए, `lifecycle` उदाहरण को किसी पीयर के विरुद्ध चलाएँ:

```powershell
cargo run --locked --quiet --example lifecycle -- discover target\debug\server
```

अपेक्षा करें `CONNECTED after ...: protocol 2026-07-28; tools/list -> Ok(2)`।
मोड हैं `initialize`, `discover`, `auto`, और `auto-pinned`। HTTP
पीयर के लिए, `http <url>` किसी कमांड के बजाय पास करें।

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