# Rust माइग्रेशन कार्ड

> यह पाठ लक्षित करता है [MCP विनिर्देश 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

इस कार्ड का उपयोग Rust MCP peer को 2025-11-25 संशोधन से
आधिकारिक SDK के साथ 2026-07-28 पर ले जाने के लिए करें, `rmcp` 3.12.1। इसमें बताया गया है कि क्लाइंट कैसे
संशोधन चुनता है, MRTR-अवेयर प्रतिक्रिया प्रकार क्या हैं, और सर्वर की स्थिति
कहाँ रहती है। इसमें कोई एक्सटेंशन अभ्यास नहीं है।

स्रोत लिंक इस
[`rmcp-v3.12.1` टैग](https://github.com/modelcontextprotocol/rust-sdk/tree/rmcp-v3.12.1/crates/rmcp/src).
के सापेक्ष पथों पर ले जाते हैं `crates/rmcp/src`.

## प्रवेश बिंदु चुनें

- **क्लाइंट.** `ServiceExt::serve` अब भी पुराने `initialize`
  हैंडशेक (`service/client.rs`को चलाता है, पंक्ति 746)। 2026-07-28 पर बात करने के लिए, कॉल करें
  `ClientServiceExt::serve_with_lifecycle` (पंक्ति 768) को
  `ClientLifecycleMode` (पंक्तियाँ 749–762)।
  [rmcp-v3.0.0 रिलीज़ नोट्स](https://github.com/modelcontextprotocol/rust-sdk/releases/tag/rmcp-v3.0.0)
  कहते हैं कि क्लाइंट इस जीवनचक्र को स्पष्ट रूप से चुनते हैं `serve_with_lifecycle` और
  `ClientLifecycleMode::Discover` या `Auto`".
- **सर्वर.** आप जिन संस्करणों का समर्थन करते हैं, उन्हें यहाँ से लौटाएँ
  `ServerHandler::supported_protocol_versions`। यदि सूची में कोई संस्करण न हो
  हैंडशेक के साथ, तो rmcp अस्वीकार करता है `initialize` को `-32022`
  (`service/server.rs`, `negotiate_protocol_version`, पंक्तियाँ 478–505)से अधिक
  HTTP पर, उपयोग करें `StreamableHttpServerConfig::with_legacy_session_mode(false)`
  (से बदला गया `with_stateful_mode` में
  [#999](https://github.com/modelcontextprotocol/rust-sdk/pull/999)).

## Discover और Auto किस तरह संशोधन चुनते हैं

दोनों मोड पहले भेजते हैं `server/discover` के ज़रिए `discover_startup`
(`service/client.rs`, पंक्तियाँ 1070–1190):

- अनुरोध का `_meta` बारी-बारी से, इसके प्रत्येक प्रविष्टि का नाम बताता है `preferred_versions` ।
  में मौजूद संस्करण `ClientConfig::with_protocol_version` यहाँ उपयोग नहीं होता।
- एक `DiscoverResult`पर, rmcp पहला पसंदीदा संस्करण चुनता है जिसे
  सर्वर सूचीबद्ध करता है (`select_protocol_version`, पंक्ति 326)। यदि कोई मेल न मिले, तो यह
  लौटाता है `NoCompatibleProtocolVersion` (पंक्ति 1126)। खाली
  `preferred_versions` लौटाता है `NoPreferredProtocolVersion` (पंक्ति 1083).
- पर `-32022`rmcp, त्रुटि में सूचीबद्ध अगले पसंदीदा संस्करण के साथ फिर से प्रयास करता है
  `data.supported` या लौटाता है `NoCompatibleProtocolVersion`
  (पंक्ति 1169).
- ऐसी सफलता जो `DiscoverResult`न हो, जैसे `{}`लौटाती है
  `ExpectedInitResult` (पंक्ति 1143)। कोई भी मोड फ़ॉलबैक नहीं करता।
- कोई भी अन्य संबद्ध JSON-RPC त्रुटि peer को पुराने संस्करण वाला चिह्नित करती है (पंक्ति 1187),
  को छोड़कर `-32021` और `-32020`जो आधुनिक अस्वीकृतियाँ हैं
  (`is_modern_rejection_code`, पंक्ति 973)। परिवहन त्रुटियाँ लौटाई जाती हैं, उन्हें पुराने संस्करण वाला
  नहीं माना जाता।
- Streamable HTTP पर, `server/discover` को 4xx उत्तर मिलने पर, वह एक संबद्ध
  JSON-RPC त्रुटि बन जाता है। rmcp सर्वर की अपनी त्रुटि रखता है, या खाली अथवा सादे-पाठ वाले मुख्य भाग के लिए `-32600`
  बनाता है। 401 और 403 परिवहन त्रुटियाँ ही रहते हैं
  (`transport/streamable_http_client.rs`, `legacy_discover_response`,
  पंक्तियाँ 412–454).

मोड केवल इस बात में अलग हैं कि आगे क्या होता है (`service/client.rs`,
पंक्तियाँ 886–964):

- **`Initialize`** कभी नहीं भेजता `server/discover`। यह `initialize`
  हैंडशेक को `ClientConfig` संस्करण के साथ चलाता है।
- **`Discover { preferred_versions }`** पुराने संस्करण वाले peer की त्रुटि लौटाता है:
  "Discover मोड फ़ॉलबैक नहीं करता" (पंक्ति 902)। इसमें कोई अंतर्निहित टाइमआउट नहीं है,
  इसलिए यह बिना जवाब देने वाले peer की प्रतीक्षा करता रहता है।
- **`Auto { preferred_versions, legacy_version }`** चलाता है `initialize` पुराने संस्करण वाले उत्तर के बाद। यदि वह विफल हो, तो यह लौटाता है
  जिसमें दोनों `LegacyFallbackFailed` त्रुटियाँ शामिल होती हैं
  पंक्तियाँ 924–937 (। यदि peer)10 सेकंड
  के भीतर जवाब न दे, तब भी यह फ़ॉलबैक करता है (`DEFAULT_AUTO_DISCOVER_TIMEOUT`, पंक्ति 764)और फिर
  देर से आए Discover उत्तर को अनदेखा कर देता है (पंक्तियाँ 939–951)। फ़ॉलबैक `initialize` का उपयोग करता है
  `legacy_version` यदि यह `Some`है, अन्यथा `ClientConfig` संस्करण का
  (पंक्तियाँ 926–928 और 941–943).

संस्करण डिफ़ॉल्ट रूप से `ClientConfig` पर सेट होता है `ProtocolVersion::LATEST`जो
2026-07-28 (`model.rs`है, पंक्तियाँ 156–159 और 176)। उस संशोधन में
हैंडशेक नहीं है, इसलिए बिना पिन किया गया `Auto` फ़ॉलबैक भेजता है `initialize` के साथ
`"protocolVersion": "2026-07-28"`इसे पिन करें
`legacy_version: Some(ProtocolVersion::LATEST_WITH_INITIALIZE)` (2025-11-25,
`model.rs`, पंक्ति 201)। 10 सेकंड का टाइमआउट इसके ज़रिए कॉन्फ़िगर नहीं किया जा सकता
`serve_with_lifecycle` (पंक्ति 862).

### मापा गया चयन

हमने पाठ के स्थिर peers के विरुद्ध हर मोड को चलाया, साथ में `lifecycle`
उदाहरण का उपयोग करते हुए
[Rust स्टेटलेस कोर समाधान](../../17-stateless-core/solution/rust/README.md).
पहली पाँच पंक्तियाँ उपयोग करती हैं `legacy_peer.py --discover-error <reply>`। HTTP
पंक्तियाँ उपयोग करती हैं `http_peer.py --discover-status <status>`तारीख वह संशोधन है
जिसकी सूचना दी गई; अन्य कोई भी परिणाम स्टार्टअप `peer_info().protocol_version` त्रुटि है।
ने पिन किए हुए और बिना पिन किए हुए `Auto` संस्करण, दोनों के साथ समान परिणाम दिया
`legacy_version`.

| Peer का उत्तर | `Initialize` | `Discover` | `Auto` |
| --- | --- | --- | --- |
| `method-not-found` | 2025-11-25 | `-32601` | 2025-11-25 |
| `invalid-params` | 2025-11-25 | `-32602` | 2025-11-25 |
| `implementation-defined` | 2025-11-25 | `-32000` | 2025-11-25 |
| `empty-result` | 2025-11-25 | `ExpectedInitResult` | `ExpectedInitResult` |
| `silent` | 2025-11-25 | 20 सेकंड बाद कोई परिणाम नहीं | 10 सेकंड बाद 2025-11-25 |
| HTTP 400, खाली मुख्य भाग | 2025-11-25 | `-32600` | 2025-11-25 |
| HTTP 401 | 2025-11-25 | `AuthRequired` | `AuthRequired` |
| HTTP 403 | 2025-11-25 | `InsufficientScope` | `InsufficientScope` |
| `modern_peer.py` | 2025-11-25 | 2026-07-28 | 2026-07-28 |
| Rust 17 सर्वर | `-32022` | 2026-07-28 | 2026-07-28 |

वायर पर पिन करना मायने रखता है, इस तालिका में नहीं। फ़ॉलबैक पर, बिना पिन किया हुआ `Auto`
भेजता है `initialize` के साथ `"protocolVersion": "2026-07-28"`और पिन किया हुआ `Auto`
2025-11-25 भेजता है।

आपके क्लाइंट के लिए इसका अर्थ:

- `Auto` पुराने संस्करण जैसा दिखने वाली किसी भी त्रुटि पर डाउनग्रेड करता है, जिसमें शामिल हैं `-32602` और
  `-32000`तथा धीमे peer पर भी। स्टार्टअप के बाद, जाँचें
  `peer_info().protocol_version` और डाउनग्रेड को लॉग करें या अस्वीकार करें।
- `Auto` HTTP 401 या 403 पर डाउनग्रेड नहीं करता, इसलिए प्रमाणीकरण फ्रंट इसे
  पुराने हैंडशेक पर नहीं भेज सकता।
- `Discover` कभी डाउनग्रेड नहीं करता, लेकिन बिना जवाब देने वाले peer के लिए टाइमआउट नहीं होता।
  को लपेटें `serve_with_lifecycle` में `tokio::time::timeout`.
- क्लाइंट 2026-07-28-only सर्वर तक नहीं पहुँच सकता। `Initialize` मौजूदा Rust HTTP क्लाइंट Discover का उपयोग करता है

## पाठ 06 में

[`calculator-httpclient`](../../../../../03-GettingStarted/06-http-streaming/solution/rust/calculator-httpclient/src/main.rs)
को कॉल करता है `serve_with_lifecycle` के साथ
`ClientLifecycleMode::Discover { preferred_versions: vec![V_2026_07_28] }`
के ज़रिए `StreamableHttpClientTransport` (पंक्तियाँ 20–27)। यह चुना गया
संशोधन यहाँ से प्रिंट करता है `peer_info()` (पंक्तियाँ 32 और 40)। इसका
`with_protocol_version(V_2026_07_28)` कॉल (पंक्तियाँ 14–18) Discover चयन को प्रभावित नहीं करता।
चूँकि इसमें फ़ॉलबैक नहीं है, यह हर पुराने peer के विरुद्ध विफल होता है।

के विरुद्ध, यह खाली 400 के लिए
`http_peer.py`के साथ बाहर निकलता है, `-32600` 401 के लिए `AuthRequired` और
403 के लिए। इसका स्मोक परीक्षण जाँचता है कि `InsufficientScope` अनुरोध
हैं, फिर `server/discover`, `tools/list`और उसके बाद `tools/call`प्रति-अनुरोध
`Mcp-Method`, `Mcp-Protocol-Version: 2026-07-28`के साथ `_meta`और कोई
`Mcp-Session-Id`.

## MRTR-अवेयर प्रतिक्रिया प्रकार

- **सर्वर.** `ServerHandler::call_tool` लौटाता है `CallToolResponse`न कि
  `CallToolResult` (`handler/server.rs`, पंक्ति 639). `get_prompt` और
  `read_resource` लौटाते हैं `GetPromptResponse` तथा `ReadResourceResponse`
  (पंक्तियाँ 511 और 553). `CallToolResponse` है `Complete`, `InputRequired`या
  `Task` (`model/mrtr.rs`, पंक्तियाँ 105–113)और `CallToolResult` के साथ रूपांतरित करता है
  `.into()` (पंक्ति 115)। rmcp इन्हें भेजता है `input_required` केवल 2026-07-28 peers को
  (`handler/server.rs`, पंक्तियाँ 86–113).
- **क्लाइंट.** `RunningService::call_tool` जवाब देता है `input_required` चक्रों तक
  आपके `ClientHandler`के ज़रिए, अधिकतम `DEFAULT_MRTR_MAX_ROUNDS` (10)तक, और
  अंतिम लौटाता है `CallToolResult` (`service/client.rs`, पंक्ति 2417;
  `model/mrtr.rs`, पंक्ति 53). `Peer::call_tool` एक चक्र भेजता है और
  MRTR या task उत्तर को अप्रत्याशित मानता है (पंक्ति 1832)। मूल उत्तर देखने के लिए उपयोग करें
  `call_tool_once` (पंक्ति 1583).

पाठ 17 का सर्वर केवल `Complete` परिणाम लौटाता है। यह इनका परीक्षण नहीं करता
`InputRequired` या `Task`.

## प्रति-अनुरोध हैंडलर के बाहर स्थिति रखें

rmcp-v3.0.0 रिलीज़ नोट्स कहते हैं: "RMCP हर
अनुरोध के लिए नया हैंडलर बनाता है, इसलिए स्थायी स्थिति हैंडलर के बाहर रहनी चाहिए।"
`StreamableHttpServerConfig` दस्तावेज़ यह भी कहते हैं कि 2026-07-28 अनुरोधों को
हमेशा स्टेटलेस रूप से सेवा दी जाती है", भले ही पुरानी सत्र सेटिंग कुछ भी हो
(`transport/streamable_http_server/tower.rs`, पंक्तियाँ 227–230).

पाठ 17 का सर्वर अपनी टोकरियाँ एक `Store` (में रखता है,
`Arc<Mutex<HashMap>>`) और सेवा फ़ैक्टरी में उसे हर हैंडल में क्लोन करता है
(`replica_app` में
[`src/lib.rs`](../../../../../03-GettingStarted/17-stateless-core/solution/rust/src/lib.rs)):

```rust
let service = StreamableHttpService::new(
    move || Ok(BasketServer::new(store.clone(), replica)),
    LocalSessionManager::default().into(),
    config,
);
```

हर हैंडल उसे बनाने वाले कॉलर से जुड़ा होता है, इसलिए एक क्लाइंट जो प्रतिकृतियों के बीच जाता है
अपनी टोकरी बनाए रखता है और दूसरे कॉलर उसका उपयोग नहीं कर सकते।

## टियर और एक्सटेंशन

Rust, [SDK सूची में Tier 1 पर है](https://modelcontextprotocol.io/docs/sdk).
। [SDK टियर पृष्ठ](https://modelcontextprotocol.io/community/sdk-tiers)
कहता है कि Tier 1 SDKs "हर गैर-प्रायोगिक सुविधा लागू करते हैं" और
"प्रोटोकॉल एक्सटेंशन (जैसे Tasks और MCP Apps) किसी भी
टियर के लिए आवश्यक नहीं हैं"। rmcp 3.12.1 में `io.modelcontextprotocol/tasks`
एक्सटेंशन के प्रकार हैं, लेकिन यह पाठ उनका परीक्षण नहीं करता। इस कार्ड के आधार पर Rust के एक्सटेंशन
समर्थन का दावा न करें।

## पुराने-peer का अभ्यास चलाएँ

यह [Rust पुराने-peer अभ्यास](../solution/rust/README.md) पाठ के
पुराने-peer/और आधुनिक-peer परीक्षणों को स्थिर Python peers के विरुद्ध चलाता है।
`03-GettingStarted\20-migrate-legacy-peer\solution\rust`से, चलाएँ
`cargo test --locked` और चार बाइनरी में कुल 13 सफल परीक्षणों की अपेक्षा करें।

परीक्षण मापी गई चयन तालिका की पुष्टि करते हैं और यह भी दिखाते हैं:

- **`Discover`** केवल
  `server/discover`भेजने के बाद पुराने peer की त्रुटि लौटाता है, इसलिए यह चुपचाप कभी डाउनग्रेड नहीं करता।
- **`Auto`** भेजता है `initialize` और 2025-11-25 को चुनता है `-32601`,
  `-32602`, `-32000`एक खाली HTTP 400 और 10 सेकंड की चुप्पी। यह
  वापस फ़ॉलबैक करता है `-32010` प्रोब से। किसी सख्त आधुनिक पीयर के साथ, इसका
  अंत `LegacyFallbackFailed` दोनों त्रुटियों के साथ होता है।
- के बाद `Auto` फ़ॉलबैक होने पर, `initialize` कोई टाइमआउट नहीं होता, इसलिए स्टार्टअप को इसमें लपेटें
  `tokio::time::timeout` दोनों मोड में।
- rmcp मान्य नहीं करता `structuredContent` के विरुद्ध `outputSchema` पर मौजूद
  क्लाइंट, इसलिए अभ्यास का `try_tool` ऐसा करता है।

## समतुल्यता जाँच चलाएँ

Rust 1.100.1 और Python 3.13.17 का उपयोग करें `mcp==2.3.0`. यहाँ से
`03-GettingStarted\17-stateless-core\solution\rust`:

```powershell
cargo build --locked
cargo test --locked
python -W error ..\..\test_protocol.py -- target\debug\server
python -W error ..\..\test_transcript.py -- target\debug\server
```

अपेक्षित परिणाम:

- **Cargo:** `4 passed` (यूनिट परीक्षण) और `2 passed` (`tests/wire.rs`).
- **प्रोटोकॉल परीक्षण:** `Ran 5 tests` और `OK`.
- **ट्रांसक्रिप्ट परीक्षण:** `Ran 1 test` और `OK`. यह परीक्षण साझा वायर ट्रांसक्रिप्ट के सभी नौ चरणों को फिर से चलाता है
  के।

चयन तालिका की किसी पंक्ति को दोहराने के लिए, चलाएँ `lifecycle` इस उदाहरण को एक
मोड (`initialize`, `discover`, `auto`के साथ, या `auto-pinned`) एक पीयर के साथ:

```powershell
cargo run --locked --quiet --example lifecycle -- auto `
  python ..\..\..\20-migrate-legacy-peer\solution\python\legacy_peer.py `
  --discover-error invalid-params
```

अपेक्षित परिणाम `CONNECTED after 0.2s: protocol 2025-11-25; tools/list -> Ok(1)`. इसके साथ
`discover`, अपेक्षा करें `ERROR after 0.1s: JSON-RPC error: -32602: Invalid request
parameters` और निकास कोड 1। समय अलग-अलग हो सकता है।

HTTP पीयर के लिए, शुरू करें `http_peer.py` एक टर्मिनल में। यह प्रिंट करता है
`Serving http://127.0.0.1:<port>/mcp`. दूसरे टर्मिनल में, वह URL दें:

```powershell
python ..\..\..\20-migrate-legacy-peer\solution\python\http_peer.py `
  --discover-status 400
```

```powershell
cargo run --locked --quiet --example lifecycle -- auto `
  http http://127.0.0.1:<port>/mcp
```

पाठ 06 क्लाइंट का स्मोक परीक्षण चलाने के लिए, यहाँ से
`03-GettingStarted\06-http-streaming\solution\rust\calculator-httpclient`:

```powershell
cargo test --locked
```

अपेक्षित परिणाम `1 passed` से `tests/smoke.rs`.

इन जाँचों में डिस्कवरी, हर अनुरोध का एनवेलप और संस्करण संबंधी त्रुटियाँ शामिल हैं,
एक निश्चित टूल क्रम के साथ कैश संकेत, दो प्रतिकृतियों में कॉलर से बँधा हैंडल,
और फ़्रीज़ किए गए पीयर के विरुद्ध जीवनचक्र चयन शामिल हैं। इनमें यह शामिल नहीं है
MRTR `input_required` राउंड, `subscriptions/listen`, संसाधन या कोई
एक्सटेंशन।

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
इस दस्तावेज़ का अनुवाद AI अनुवाद सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) का उपयोग करके किया गया है। जबकि हम सटीकता के लिए प्रयास करते हैं, कृपया ध्यान दें कि स्वचालित अनुवादों में त्रुटियाँ या अशुद्धियाँ हो सकती हैं। मूल दस्तावेज़ अपनी मूल भाषा में ही प्रामाणिक स्रोत माना जाना चाहिए। महत्वपूर्ण जानकारी के लिए, पेशेवर मानव अनुवाद की सिफारिश की जाती है। इस अनुवाद के उपयोग से उत्पन्न किसी भी गलतफहमी या गलत व्याख्या के लिए हम उत्तरदायी नहीं हैं।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->