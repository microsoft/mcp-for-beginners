# Rust माइग्रेशन कार्ड

> यह पाठ लक्ष्य करता है [MCP विनिर्देश 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

इस कार्ड का उपयोग 2025-11-25 संशोधन से Rust MCP peer को
आधिकारिक SDK के साथ 2026-07-28 पर ले जाने के लिए करें, `rmcp` 3.12.1। इसमें बताया गया है कि क्लाइंट
संशोधन कैसे चुनता है, MRTR-अवेयर response types कौन-से हैं, और सर्वर की स्थिति
कहाँ रहती है। इसमें extension के अभ्यास नहीं हैं।

स्रोत लिंक इस पर जाते हैं
[`rmcp-v3.12.1` टैग](https://github.com/modelcontextprotocol/rust-sdk/tree/rmcp-v3.12.1/crates/rmcp/src).
पाथ इसके सापेक्ष हैं `crates/rmcp/src`.

## एंट्री पॉइंट चुनें

- **क्लाइंट.** `ServiceExt::serve` अब भी पुराने `initialize`
  handshake को चलाता है (`service/client.rs`पंक्ति 746)। 2026-07-28 पर बात करने के लिए, कॉल करें
  `ClientServiceExt::serve_with_lifecycle` (पंक्ति 768) के साथ
  `ClientLifecycleMode` (पंक्तियाँ 749–762)।
  [rmcp-v3.0.0 रिलीज़ नोट्स](https://github.com/modelcontextprotocol/rust-sdk/releases/tag/rmcp-v3.0.0)
  कहते हैं कि क्लाइंट इस lifecycle में शामिल होने के लिए `serve_with_lifecycle` और
  `ClientLifecycleMode::Discover` या `Auto`".
- **सर्वर.** आपके समर्थित versions यहाँ से लौटाएँ
  `ServerHandler::supported_protocol_versions`। यदि सूची में कोई version नहीं है
  तो handshake के साथ, rmcp अस्वीकार करता है `initialize` को `-32022`
  (`service/server.rs`, `negotiate_protocol_version`पंक्तियाँ 478–505)।
  HTTP पर, उपयोग करें `StreamableHttpServerConfig::with_legacy_session_mode(false)`
  (का नाम बदलकर `with_stateful_mode` में
  [#999](https://github.com/modelcontextprotocol/rust-sdk/pull/999)).

## Discover और Auto संशोधन कैसे चुनते हैं

दोनों मोड पहले `server/discover` भेजते हैं, इसके माध्यम से `discover_startup`
(`service/client.rs`पंक्तियाँ 1070–1190):

- अनुरोध का `_meta` बारी-बारी से प्रत्येक प्रविष्टि का नाम बताता है `preferred_versions` ।
  में दिया गया version `ClientConfig::with_protocol_version` यहाँ उपयोग नहीं होता।
- एक `DiscoverResult`पर, rmcp पहला पसंदीदा version चुनता है जिसे
  सर्वर सूचीबद्ध करता है (`select_protocol_version`पंक्ति 326)। यदि कोई मेल नहीं खाता, तो यह
  लौटाता है `NoCompatibleProtocolVersion` (पंक्ति 1126)। एक खाली
  `preferred_versions` लौटाता है `NoPreferredProtocolVersion` (पंक्ति 1083).
- पर `-32022`rmcp उस अगले पसंदीदा version के साथ फिर कोशिश करता है जिसे त्रुटि का
  `data.supported` सूचीबद्ध करता है, या लौटाता है `NoCompatibleProtocolVersion`
  (पंक्ति 1169).
- ऐसी सफलता जो `DiscoverResult`नहीं है, जैसे `{}`लौटाती है
  `ExpectedInitResult` (पंक्ति 1143)। कोई भी मोड fallback नहीं करता।
- कोई अन्य संबद्ध JSON-RPC त्रुटि peer को legacy के रूप में चिह्नित करती है (पंक्ति 1187),
  इसके सिवाय `-32021` और `-32020`जो आधुनिक अस्वीकृतियाँ हैं
  (`is_modern_rejection_code`पंक्ति 973)। Transport त्रुटियाँ लौटाई जाती हैं, उन्हें
  legacy नहीं माना जाता।
- Streamable HTTP पर, `server/discover` के जवाब में 4xx प्रतिक्रिया संबद्ध
  JSON-RPC त्रुटि बन जाती है। rmcp सर्वर की अपनी त्रुटि रखता है, या खाली अथवा सादे-पाठ वाले body के लिए `-32600`
  बनाता है। 401 और 403 transport त्रुटियाँ ही रहते हैं
  (`transport/streamable_http_client.rs`, `legacy_discover_response`,
  पंक्तियाँ 412–454).

मोड केवल इस बात में अलग हैं कि आगे क्या होता है (`service/client.rs`,
पंक्तियाँ 886–964):

- **`Initialize`** कभी नहीं भेजता `server/discover`। यह `initialize`
  handshake को `ClientConfig` version के साथ चलाता है।
- **`Discover { preferred_versions }`** legacy peer की त्रुटि लौटाता है:
  "Discover मोड fallback नहीं करता" (पंक्ति 902)। इसमें कोई अंतर्निहित timeout नहीं है,
  इसलिए यह जवाब न देने वाले peer की प्रतीक्षा करता रहता है।
- **`Auto { preferred_versions, legacy_version }`** चलाता है `initialize` legacy जवाब के बाद। यदि वह विफल होता है, तो यह लौटाता है
  दोनों `LegacyFallbackFailed` त्रुटियों के साथ
  पंक्तियाँ 924–937 (। यदि peer)10 सेकंड
  के भीतर जवाब नहीं देता, तो यह fallback भी करता है (`DEFAULT_AUTO_DISCOVER_TIMEOUT`पंक्ति 764)और फिर देर से आए Discover जवाब को
  अनदेखा करता है (पंक्तियाँ 939–951)। fallback `initialize` का उपयोग करता है
  `legacy_version` यदि यह `Some`है, अन्यथा `ClientConfig` version का
  (पंक्तियाँ 926–928 और 941–943).

यह `ClientConfig` version डिफ़ॉल्ट रूप से `ProtocolVersion::LATEST`होता है, जो
2026-07-28 (`model.rs`है)। उस संशोधन में कोई
handshake नहीं है, इसलिए बिना pin किए किया गया `Auto` fallback भेजता है `initialize` के साथ
`"protocolVersion": "2026-07-28"`इसे pin करें
`legacy_version: Some(ProtocolVersion::LATEST_WITH_INITIALIZE)` (2025-11-25,
`model.rs`पंक्ति 201)। 10 सेकंड का timeout इनके माध्यम से कॉन्फ़िगर नहीं किया जा सकता
`serve_with_lifecycle` (पंक्ति 862).

### मापा गया चयन

हमने पाठ के स्थिर peers के विरुद्ध हर मोड को चलाया, जिसमें `lifecycle`
उदाहरण का उपयोग किया गया था
[Rust stateless core solution](../../17-stateless-core/solution/rust/README.md).
पहली पाँच पंक्तियों में `legacy_peer.py --discover-error <reply>`का उपयोग होता है। HTTP
पंक्तियों में `http_peer.py --discover-status <status>`तारीख उस संशोधन को दर्शाती है
जिसकी सूचना दी गई; बाकी सब startup `peer_info().protocol_version` त्रुटि है।
ने pin किए गए `Auto` version के साथ और उसके बिना समान परिणाम दिया
`legacy_version`.

| Peer का जवाब | `Initialize` | `Discover` | `Auto` |
| --- | --- | --- | --- |
| `method-not-found` | 2025-11-25 | `-32601` | 2025-11-25 |
| `invalid-params` | 2025-11-25 | `-32602` | 2025-11-25 |
| `implementation-defined` | 2025-11-25 | `-32000` | 2025-11-25 |
| `empty-result` | 2025-11-25 | `ExpectedInitResult` | `ExpectedInitResult` |
| `silent` | 2025-11-25 | 20 सेकंड बाद कोई परिणाम नहीं | 10 सेकंड बाद 2025-11-25 |
| HTTP 400, खाली body | 2025-11-25 | `-32600` | 2025-11-25 |
| HTTP 401 | 2025-11-25 | `AuthRequired` | `AuthRequired` |
| HTTP 403 | 2025-11-25 | `InsufficientScope` | `InsufficientScope` |
| `modern_peer.py` | 2025-11-25 | 2026-07-28 | 2026-07-28 |
| Rust 17 सर्वर | `-32022` | 2026-07-28 | 2026-07-28 |

Pin करना wire पर मायने रखता है, इस तालिका में नहीं। Fallback के समय, बिना pin किया गया `Auto`
भेजता है `initialize` के साथ `"protocolVersion": "2026-07-28"`और pin किया गया `Auto`
2025-11-25 भेजता है।

आपके क्लाइंट के लिए इसका अर्थ:

- `Auto` किसी भी legacy-जैसी त्रुटि पर downgrade करता है, जिसमें `-32602` और
  `-32000`शामिल हैं, और धीमे peer पर भी। Startup के बाद, जाँचें
  `peer_info().protocol_version` और downgrade को log करें या अस्वीकार करें।
- `Auto` HTTP 401 या 403 पर downgrade नहीं करता, इसलिए auth front इसे
  legacy handshake पर नहीं धकेल सकता।
- `Discover` कभी downgrade नहीं करता, लेकिन जवाब न देने वाले peer पर timeout नहीं होता।
  को लपेटें `serve_with_lifecycle` में `tokio::time::timeout`.
- एक `Initialize` क्लाइंट 2026-07-28-only सर्वर तक नहीं पहुँच सकता।

## मौजूदा Rust HTTP क्लाइंट Discover का उपयोग करता है

[`calculator-httpclient`](../../../../../03-GettingStarted/06-http-streaming/solution/rust/calculator-httpclient/src/main.rs)
पाठ 06 में `serve_with_lifecycle` को कॉल करता है
`ClientLifecycleMode::Discover { preferred_versions: vec![V_2026_07_28] }`
पर `StreamableHttpClientTransport` (पंक्तियाँ 20–27)। यह चुना गया
संशोधन यहाँ से प्रिंट करता है `peer_info()` (पंक्तियाँ 32 और 40)। इसका
`with_protocol_version(V_2026_07_28)` कॉल (पंक्तियाँ 14–18) Discover चयन को प्रभावित नहीं करता।
क्योंकि इसमें fallback नहीं है, यह हर legacy peer के साथ विफल होता है। इनके विरुद्ध

यह
`http_peer.py`के साथ बाहर निकलता है `-32600` खाली 400 के लिए, `AuthRequired` के साथ
401 के लिए, और `InsufficientScope` 403 के लिए। इसका smoke test जाँचता है कि
अनुरोध `server/discover`, `tools/list`हैं, फिर `tools/call`हैं, साथ में
`Mcp-Method`, `Mcp-Protocol-Version: 2026-07-28`प्रति-अनुरोध `_meta`और कोई
`Mcp-Session-Id`.

## MRTR-अवेयर response types

- **सर्वर.** `ServerHandler::call_tool` लौटाता है `CallToolResponse`न कि
  `CallToolResult` (`handler/server.rs`पंक्ति 639). `get_prompt` और
  `read_resource` लौटाते हैं `GetPromptResponse` और `ReadResourceResponse`
  (पंक्तियाँ 511 और 553). `CallToolResponse` है `Complete`, `InputRequired`या
  `Task` (`model/mrtr.rs`पंक्तियाँ 105–113)और `CallToolResult` के साथ रूपांतरित करता है
  `.into()` (पंक्ति 115)। rmcp इसे भेजता है `input_required` केवल 2026-07-28 peers को
  (`handler/server.rs`पंक्तियाँ 86–113).
- **क्लाइंट.** `RunningService::call_tool` जवाब देता है `input_required` राउंड तक
  के माध्यम से `ClientHandler`तक, और `DEFAULT_MRTR_MAX_ROUNDS` (10)लौटाता है
  अंतिम `CallToolResult` (`service/client.rs`पंक्ति 2417;
  `model/mrtr.rs`पंक्ति 53). `Peer::call_tool` एक राउंड भेजता है और
  MRTR या task जवाब को अप्रत्याशित मानता है (पंक्ति 1832)। कच्चा जवाब देखने के लिए, उपयोग करें
  `call_tool_once` (पंक्ति 1583).

पाठ 17 का सर्वर केवल `Complete` परिणाम लौटाता है। यह
`InputRequired` या `Task`.

## प्रति-अनुरोध handler के बाहर स्थिति बनाए रखें

rmcp-v3.0.0 रिलीज़ नोट्स कहते हैं: "RMCP प्रत्येक
अनुरोध के लिए नया handler बनाता है, इसलिए स्थायी स्थिति handler के बाहर रहनी चाहिए।"
`StreamableHttpServerConfig` दस्तावेज़ यह भी कहते हैं कि 2026-07-28 अनुरोध "हमेशा
stateless तरीके से संभाले जाते हैं", legacy session सेटिंग चाहे जो हो
(`transport/streamable_http_server/tower.rs`पंक्तियाँ 227–230).

पाठ 17 का सर्वर अपनी टोकरियाँ एक `Store` (में रखता है
`Arc<Mutex<HashMap>>`) और service factory में इसे हर handler में clone करता है
(`replica_app` में
[`src/lib.rs`](../../../../../03-GettingStarted/17-stateless-core/solution/rust/src/lib.rs)):

```rust
let service = StreamableHttpService::new(
    move || Ok(BasketServer::new(store.clone(), replica)),
    LocalSessionManager::default().into(),
    config,
);
```

हर handle उसे बनाने वाले caller से जुड़ा होता है, इसलिए replicas के बीच जाने वाला क्लाइंट
अपनी टोकरी बनाए रखता है और अन्य callers उसका उपयोग नहीं कर सकते।

## टियर और extensions

Rust, [SDK सूची](https://modelcontextprotocol.io/docs/sdk).
पर Tier 1 में है। [SDK tiers पेज](https://modelcontextprotocol.io/community/sdk-tiers)
कहता है कि Tier 1 SDKs "हर गैर-प्रायोगिक सुविधा लागू करते हैं" और
"प्रोटोकॉल extensions (जैसे Tasks और MCP Apps) किसी भी
टियर के लिए आवश्यक नहीं हैं"। rmcp 3.12.1 में `io.modelcontextprotocol/tasks`
extension के types हैं, लेकिन यह पाठ उनका परीक्षण नहीं करता। इस कार्ड के आधार पर Rust extension
समर्थन का दावा न करें।

## पुराने-peer का अभ्यास चलाएँ

यह [Rust old-peer अभ्यास](../solution/rust/README.md) पाठ के
पुराने-peer/और आधुनिक-peer परीक्षणों को स्थिर Python peers के विरुद्ध चलाता है।
`03-GettingStarted\20-migrate-legacy-peer\solution\rust`से, चलाएँ
`cargo test --locked` और चार binaries में 13 सफल परीक्षणों की अपेक्षा करें।

परीक्षण मापी गई चयन तालिका की पुष्टि करते हैं और यह भी जोड़ते हैं:

- **`Discover`** केवल
  `server/discover`भेजने के बाद legacy peer की त्रुटि लौटाता है, इसलिए यह कभी चुपचाप downgrade नहीं करता।
- **`Auto`** भेजता है `initialize` और 2025-11-25 को चुनता है `-32601`,
  `-32602`, `-32000`, एक खाली HTTP 400, और 10 सेकंड की ख़ामोशी। यह
  ... पर वापस जाता है `-32010` जाँच से। किसी सख़्त आधुनिक पीयर के साथ, यह
  ... में समाप्त होता है `LegacyFallbackFailed` दोनों त्रुटियों के साथ।
- इसके बाद `Auto` वापस जाने पर, `initialize` के पास कोई टाइमआउट नहीं है, इसलिए स्टार्टअप को
  `tokio::time::timeout` दोनों मोड में।
- rmcp सत्यापन नहीं करता `structuredContent` के विरुद्ध `outputSchema` पर
  इस अभ्यास का `try_tool` करता है।

## समता जाँच चलाएँ

Rust 1.100.1 और Python 3.13.17 का उपयोग करें `mcp==2.3.0`से।
`03-GettingStarted\17-stateless-core\solution\rust`:

```powershell
cargo build --locked
cargo test --locked
python -W error ..\..\test_protocol.py -- target\debug\server
python -W error ..\..\test_transcript.py -- target\debug\server
```

अपेक्षा करें:

- **Cargo:** `4 passed` (यूनिट परीक्षण) और `2 passed` (`tests/wire.rs`).
- **प्रोटोकॉल परीक्षण:** `Ran 5 tests` और `OK`.
- **ट्रांसक्रिप्ट परीक्षण:** `Ran 1 test` और `OK`। यह परीक्षण सभी नौ चरणों को फिर से चलाता है
  साझा वायर ट्रांसक्रिप्ट के।

चयन तालिका की किसी पंक्ति को दोहराने के लिए, यह चलाएँ `lifecycle` उदाहरण को एक
मोड (`initialize`, `discover`, `auto`, या `auto-pinned`) और एक पीयर के साथ:

```powershell
cargo run --locked --quiet --example lifecycle -- auto `
  python ..\..\..\20-migrate-legacy-peer\solution\python\legacy_peer.py `
  --discover-error invalid-params
```

अपेक्षा करें `CONNECTED after 0.2s: protocol 2025-11-25; tools/list -> Ok(1)`के साथ।
`discover`अपेक्षा करें `ERROR after 0.1s: JSON-RPC error: -32602: Invalid request
parameters` और निकास कोड 1। समय अलग-अलग हो सकता है।

HTTP पीयर के लिए, शुरू करें `http_peer.py` एक टर्मिनल में। यह प्रिंट करता है
`Serving http://127.0.0.1:<port>/mcp`। दूसरे टर्मिनल में, वह URL दें:

```powershell
python ..\..\..\20-migrate-legacy-peer\solution\python\http_peer.py `
  --discover-status 400
```

```powershell
cargo run --locked --quiet --example lifecycle -- auto `
  http http://127.0.0.1:<port>/mcp
```

पाठ 06 क्लाइंट का स्मोक टेस्ट चलाने के लिए, यहाँ से
`03-GettingStarted\06-http-streaming\solution\rust\calculator-httpclient`:

```powershell
cargo test --locked
```

अपेक्षा करें `1 passed` से `tests/smoke.rs`.

ये जाँच खोज, प्रति-अनुरोध एन्वलप और संस्करण की त्रुटियों को कवर करती हैं,
एक निश्चित टूल क्रम के साथ कैश संकेत, दो प्रतिकृतियों में कॉलर से बँधा हैंडल, और फ़्रीज़ किए गए पीयर्स के विरुद्ध लाइफ़साइकल चयन। ये कवर नहीं करतीं
। ये कवर नहीं करतीं
MRTR `input_required` राउंड, `subscriptions/listen`, संसाधन, या कोई भी
एक्सटेंशन।

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
इस दस्तावेज़ का अनुवाद AI अनुवाद सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) का उपयोग करके किया गया है। जबकि हम सटीकता के लिए प्रयास करते हैं, कृपया ध्यान दें कि स्वचालित अनुवादों में त्रुटियाँ या अशुद्धियाँ हो सकती हैं। मूल दस्तावेज़ अपनी मूल भाषा में ही प्रामाणिक स्रोत माना जाना चाहिए। महत्वपूर्ण जानकारी के लिए, पेशेवर मानव अनुवाद की सिफारिश की जाती है। इस अनुवाद के उपयोग से उत्पन्न किसी भी गलतफहमी या गलत व्याख्या के लिए हम उत्तरदायी नहीं हैं।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->