# Rust मा स्टेटलेस कोर

> यो पाठ लक्षित छ [MCP विनिर्देशन 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

खोज, प्रति-कल मेटाडेटा, स्पष्ट ह्यान्डलहरू र प्रतिकृति-पार
आधिकारिक Rust SDK प्रयोग गरी प्राधिकरण (`rmcp`)। चलाउनु अघि
[पाठ र स्थानीय-मात्र पहिचानसम्बन्धी चेतावनी](../../README.md) HTTP चलाउनु अघि
मोडमा। यो पोर्टमा Python,
TypeScript र C# समाधानहरूमा जस्तै उपकरणहरू, वायर व्यवहार र परीक्षणहरू छन्।

## पूर्वापेक्षा र सेटअप

Rust 1.100.1 प्रयोग गर्नुहोस् (संस्करण 2024 `rust-version = "1.100"`)। क्रेटले
`rmcp = "=3.12.1"`; `Cargo.lock` कमिट गरिएको छ, त्यसैले सधैँ पास गर्नुहोस् `--locked`। यो
डाइरेक्टरीमा:

```powershell
cargo build --locked
```

क्लाइन्ट चलाउनुअघि बिल्ड गर्नुहोस्: यसले छेउको `server` बाइनरी चलाउँछ
त्यही `target` फोल्डरबाट। Python 3.13.17 र `mcp==2.3.0` आवश्यक पर्छ, तर
मा रहेका साझा प्रोटोकल परीक्षणहरूका लागि मात्र [जाँच गर्नुहोस्](#verify).

## चलाउनुहोस्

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

HTTP का लागि, यो सर्भर चलिरहन दिनुहोस्। यसले प्रिन्ट गर्छ
`{"url":"http://127.0.0.1:8017/mcp"}`; पास गर्नुहोस् `--port 0` इफिमरल पोर्टका लागि।

```powershell
cargo run --locked --quiet --bin server -- --http
```

अर्को टर्मिनलमा:

```powershell
cargo run --locked --quiet --bin client -- --url http://127.0.0.1:8017/mcp
```

यी बाहेक उही लाइनहरू अपेक्षा गर्नुहोस् `Created on A; continued on B` (क्रम
उल्टो हुन सक्छ)। Ctrl+C थिचेर सर्भर बन्द गर्नुहोस्।

## जाँच गर्नुहोस्

चलाउनुहोस्; यस फोल्डरबाट `cargo build --locked`पछि। macOS वा Linux मा,
प्रयोग गर्नुहोस् `target/debug/server`.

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

अपेक्षा गर्नुहोस् `4 passed` (युनिट) र `2 passed` (`tests/wire.rs`) Cargo बाट, पाँच
पास भएका प्रोटोकल परीक्षणहरू, एउटा पास भएको ट्रान्सक्रिप्ट परीक्षण (वायर चरणहरू), र दुई
सूचीबद्ध उपकरणहरू। `tools/call` नतिजामा `basket_id` र
`"replica": "stdio"`.

Python harness हरूलाई बिल्ड गरिएको बाइनरीतर्फ देखाउनुहोस्, `cargo run`तर्फ होइन। प्रत्येक harness
प्रत्येक जवाफका लागि 15 सेकेन्ड पर्खन्छ, र चिसो `cargo run` कम्पाइल पनि
त्यही प्रतीक्षा अवधिमा गनिन्छ।

## यहाँ rmcp ले के गर्छ र के गर्दैन

rmcp 3.12.1 ले यस नमुनामा अतिरिक्त कोडबिना यी सुविधा दिन्छ:

- `server/discover` र प्रति-अनुरोध `_meta` जाँचहरू। असमर्थित संस्करणले
  फर्काउँछ `-32022`; मेटाडेटा नभएमा `-32602`
  (`crates/rmcp/src/handler/server.rs`, `validate_request_meta`).
- `resultType: "complete"`फर्काउँछ, क्यास-सङ्केत क्षेत्रहरू र `Mcp-Method`/`Mcp-Name`
  हेडर प्रमाणीकरण (`-32020`).
- क्लाइन्टको जीवनचक्र, प्रति-अनुरोध मेटाडेटा,
  `RunningService::call_tool`मा MRTR चरणहरू र मानक HTTP हेडरहरू।
- लुपब्याक `Host` र `Origin` जाँचहरू; HTTP प्रयोग गर्ने `localhost` र `127.0.0.1` उत्पत्तिहरू
  मात्र स्वीकार गरिन्छन्।

यो नमुनाले यी कुरा कार्यान्वयन गर्छ:

- **उपकरण क्रम.** `ToolRouter::list_all()` उपकरणहरूलाई नामअनुसार क्रमबद्ध गर्छ
  (`handler/server/router/tool.rs`), त्यसैले `list_tools` लाई कायम राख्न हातैले लेखिएको छ
  `create_basket` अगाडि `add_document`। यसले सेट गर्छ `ttlMs: 0` र
  `cacheScope: "private"`.
- **जानाजानी गरिएको `1900-01-01` जाँच.** STDIO मा, क्लाइन्टले एउटा अनुरोधका लागि
  `_meta` लाई `PeerRequestOptions::with_meta`मा बदल्छ। HTTP मा, यसले
  कच्चा POST पठाउँछ: SDK ट्रान्सपोर्टले थप्छ `Mcp-Method` मात्र
  2026-07-28 वा त्यसपछिका संस्करणका लागि (`transport/streamable_http_client.rs`,
  `build_request_headers`).
- **पहिचान, प्रतिकृतिहरू र गेटवे.** axum मिडलवेयरले लागू गर्छ
  शिक्षणका लागि बनाइएका टोकनहरू र लुपब्याक Origins मात्र स्वीकार गर्छ। rmcp ले HTTP अनुरोधलाई
  `Parts` अनुरोध सन्दर्भमा प्रतिलिपि गर्छ, जसबाट ह्यान्डलरले कल गर्ने पक्ष पढ्छ।
  दुई प्रतिकृति र राउन्ड-रोबिन गेटवे axum का हुन्, rmcp का होइनन्।
- **ह्यान्डलहरू.** स्टोर, 24-बाइटका अनियमित ह्यान्डलहरू, पाँच-मिनेटको म्याद र
  100-बास्केटको सीमा `Store`मा छन्, र एउटा `Arc`.

यो नमुनाले रिसोर्सहरू उपलब्ध गराउँदैन, त्यसैले यसले जाँच गर्दैन कि `resources/read`
फर्काउँछ कि `-32602` हराएको रिसोर्सका लागि। यसले MRTR
`input_required` नतिजाहरू, `subscriptions/listen`वा Tasks एक्सटेन्सन पनि परीक्षण गर्दैन। rmcp
यी सबैका प्रकारहरू छन्, तर यो पाठले तिनलाई जाँच गर्दैन।

### Windows GNU टुलचेनसम्बन्धी टिप्पणीहरू

हामीले प्रमाणीकरण गर्‍यौँ `x86_64-pc-windows-gnu`सँग, किनभने MSVC टुलचेनलाई
Visual Studio Build Tools चाहिन्छ। GNU टुलचेनसँग:

- निर्भरताका लागि `windows-link` आवश्यक पर्छ `dlltool`, जसलाई एसेम्बलर चाहिन्छ
  (`as.exe`) जुन Rust GNU टुलचेनसँग आउँदैन। टुलचेनको
  `dlltool` चल्छ `as` आफ्नै फोल्डरबाट, `PATH`बाट होइन, त्यसैले MinGW-w64
  binutils `as.exe` (र DLL हरू त्यसको छेउमा) मा प्रतिलिपि गर्नुहोस्।
  `<toolchain>\lib\rustlib\x86_64-pc-windows-gnu\bin\self-contained`पुनः चलाउँदा
  राखिएको `as.exe` लाई मात्र `PATH` भएमा `CreateProcess`.
- MinGW `dlltool` 260 वर्णभन्दा लामो पथहरूमा असफल हुन्छ। यदि बिल्डले
  भने `Can't open def file`छोटो `CARGO_TARGET_DIR`सेट गर्नुहोस्, जस्तै
  `C:\t`। त्यसपछि बाइनरीहरू `target\debug`.

को सट्टा त्यहाँ राखिन्छन्। यी चरणहरू Windows GNU टुलचेनमा मात्र लागू हुन्छन्। Linux, macOS र MSVC
बिल्डहरू यस नमुनाका लागि चलाइएका थिएनन्।

## माइग्रेसनमा भएका भिन्नताहरू

यी 2025-11-25 समयतिरको rmcp 2.x सर्भर र क्लाइन्टबाट यस
2026-07-28 नमुनामा भएका परिवर्तनहरू हुन्। 2026-07-28 समर्थन भएको पहिलो संस्करण rmcp 3.0.0 थियो।

- **क्लाइन्ट सुरु गर्नु.** rmcp 2.x मा, `client_config.serve(transport)` चल्छ
  `initialize`, त्यसपछि `notifications/initialized`। यो क्लाइन्टले कल गर्छ
  `serve_with_lifecycle` सँग
  `ClientLifecycleMode::Discover { preferred_versions: vec![V_2026_07_28] }`.
  । यसले पठाउँछ `server/discover` र सर्भरले सूचीबद्ध गरेको पहिलो प्राथमिकतायुक्त संस्करण छान्छ।
  ।
- **ह्यान्डशेक.** 2025-11-25 सत्रमा एकपटक सम्झौता गरिन्छ। 2026-07-28 मा
  ह्यान्डशेक हुँदैन। यो सर्भरले 2026-07-28 मात्र सूचीबद्ध गर्छ, त्यसैले rmcp ले पुरानो
  `initialize` लाई `-32022`.
- **अनुरोध मेटाडेटा.** 2025-11-25 मा, सत्रमा संस्करण र
  क्षमताहरू हुन्थे। अहिले प्रत्येक अनुरोधमा `_meta` प्रोटोकल संस्करणसहित
  क्लाइन्टको जानकारी र क्लाइन्टका क्षमताहरू हुन्छन्। सर्भरले असमर्थित
  संस्करण (`-32022`) वा हराइरहेका क्षेत्रहरू (`-32602`).
- **HTTP.** 2025-11-25 का सर्भरहरूले `Mcp-Session-Id`, GET स्ट्रिम र
  `with_stateful_mode`प्रयोग गर्छन्। यो सर्भरले कुनै सत्र हेडर पठाउँदैन। यसले प्रयोग गर्छ
  `with_legacy_session_mode(false)` (को नयाँ नाम `with_stateful_mode`) र
  `with_stateless_protocol_metadata_required(true)`.
- **सर्भरको अवस्था.** ह्यान्डलरको अवस्था सत्रभर कायम रहन्थ्यो। HTTP मा, rmcp
  अहिले प्रत्येक अनुरोधका लागि नयाँ ह्यान्डलर बनाउँछ, त्यसैले बास्केट स्टोर त्यसको बाहिर
  रहन्छ।
- **उपकरणका नतिजाहरू.** `call_tool` पहिले फर्काउँथ्यो `CallToolResult`। अहिले यसले
  MRTR-अनुकूल नतिजा फर्काउँछ `CallToolResponse`; `.into()` ले एउटा
  `CallToolResult`.
- **संस्करण नीति.** पहिले संस्करण अप्रत्यक्ष हुन्थ्यो। अहिले
  `supported_protocol_versions()` र `get_info().with_protocol_version(...)`
  ले 2026-07-28 जनाउँछन्। क्लाइन्टले प्रयोग गर्छ `Discover`, होइन `Auto`, त्यसैले पुरानो पियर
  लाई चुपचाप निम्न संस्करणमा झार्नुको सट्टा त्रुटि मानिन्छ।

कसरी `Discover` र `Auto` ले प्रोटोकल छान्छन् भन्नेबारे, हेर्नुहोस्
[Rust माइग्रेसन कार्ड](../../../20-migrate-legacy-peer/cards/rust.md)।
मोडहरू आफैँ तुलना गर्न, चलाउनुहोस् `lifecycle` कुनै पियरविरुद्धको उदाहरण:

```powershell
cargo run --locked --quiet --example lifecycle -- discover target\debug\server
```

अपेक्षा गर्नुहोस् `CONNECTED after ...: protocol 2026-07-28; tools/list -> Ok(2)`।
मोडहरू `initialize`, `discover`, `auto`र `auto-pinned`हुन्। HTTP
पियरका लागि, पास गर्नुहोस् `http <url>` आदेशको सट्टा।

स्रोतहरू:

- [rmcp-v3.0.0 का संस्करण टिप्पणीहरू](https://github.com/modelcontextprotocol/rust-sdk/releases/tag/rmcp-v3.0.0)
  र [RMCP 3.0 माइग्रेसन गाइड](https://github.com/modelcontextprotocol/rust-sdk/discussions/969)
- [rmcp-v3.12.1 संस्करण](https://github.com/modelcontextprotocol/rust-sdk/releases/tag/rmcp-v3.12.1)
  र यसको [परिवर्तन सूची](https://github.com/modelcontextprotocol/rust-sdk/blob/rmcp-v3.12.1/crates/rmcp/CHANGELOG.md)
- विनिर्देशनको [परिवर्तन सूची](https://modelcontextprotocol.io/specification/2026-07-28/changelog),
  [जीवनचक्र](https://modelcontextprotocol.io/specification/2026-07-28/basic/lifecycle),
  र [Streamable HTTP ट्रान्सपोर्ट](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
यो दस्तावेज़ AI अनुवाद सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) प्रयोग गरेर अनुवाद गरिएको हो। हामी सही हुन प्रयास गर्छौं, तर कृपया जानकार हुनुस् कि स्वचालित अनुवादमा त्रुटिहरू वा अशुद्धताहरू हुन सक्छन्। मूल दस्तावेज़ यसको मूल भाषामा आधिकारिक स्रोत मानिनुपर्छ। महत्वपूर्ण जानकारीका लागि व्यावसायिक मानव अनुवाद सिफारिस गरिन्छ। यस अनुवादको प्रयोगबाट उत्पन्न कुनै पनि गलत बुझाइ वा त्रुटिको लागि हामी जिम्मेवार छैनौं।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->