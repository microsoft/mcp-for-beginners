# Rust स्थलांतर कार्ड

> हा धडा लक्ष्य करतो [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

2025-11-25 आवृत्तीवरून Rust MCP पीअरला हलवण्यासाठी हे कार्ड वापरा
अधिकृत SDK वापरून 2026-07-28 वर, `rmcp` 3.12.1. यात क्लायंट
आवृत्ती कशी निवडतो, MRTR-सजग प्रतिसाद प्रकार आणि सर्व्हरची स्थिती
कुठे राहते हे समाविष्ट आहे. यात विस्तारावरील सराव नाहीत.

स्रोत दुवे येथे निर्देश करतात
[`rmcp-v3.12.1` टॅगकडे](https://github.com/modelcontextprotocol/rust-sdk/tree/rmcp-v3.12.1/crates/rmcp/src).
मार्ग हे याच्या सापेक्ष आहेत `crates/rmcp/src`.

## प्रवेशबिंदू निवडा

- **क्लायंट.** `ServiceExt::serve` अजूनही जुना `initialize`
  हँडशेक (`service/client.rs`, ओळ 746)चालवतो. 2026-07-28 शी संवाद साधण्यासाठी, कॉल करा
  `ClientServiceExt::serve_with_lifecycle` (ओळ 768) सह
  `ClientLifecycleMode` (ओळी 749–762).
  [rmcp-v3.0.0 च्या प्रकाशन नोंदी](https://github.com/modelcontextprotocol/rust-sdk/releases/tag/rmcp-v3.0.0)
  सांगतात की क्लायंट या जीवनचक्रात सहभागी होतात `serve_with_lifecycle` आणि
  `ClientLifecycleMode::Discover` किंवा `Auto`".
- **सर्व्हर.** तुम्ही समर्थित करत असलेल्या आवृत्त्या येथून परत करा
  `ServerHandler::supported_protocol_versions`. सूचीमध्ये आवृत्ती नसल्यास
  हँडशेकसह, rmcp नकार देते `initialize` यासह `-32022`
  (`service/server.rs`, `negotiate_protocol_version`, ओळी 478–505).
  HTTP वर, वापरा `StreamableHttpServerConfig::with_legacy_session_mode(false)`
  (याचे नाव बदलून `with_stateful_mode` मध्ये
  [#999](https://github.com/modelcontextprotocol/rust-sdk/pull/999)).

## Discover आणि Auto आवृत्ती कशी निवडतात

दोन्ही मोड आधी पाठवतात `server/discover` , याद्वारे `discover_startup`
(`service/client.rs`, ओळी 1070–1190):

- विनंतीतील `_meta` यातील प्रत्येक नोंदीला नाव देते `preferred_versions` आळीपाळीने.
  मधील आवृत्ती `ClientConfig::with_protocol_version` येथे वापरली जात नाही.
- एखाद्या `DiscoverResult`वेळी, rmcp सर्व्हरने सूचीबद्ध केलेली पहिली पसंतीची आवृत्ती निवडते
  सर्व्हर सूचीबद्ध करतो (`select_protocol_version`, ओळ 326). जुळणारी आवृत्ती नसल्यास, ते
  परत करते `NoCompatibleProtocolVersion` (ओळ 1126). रिकामी
  `preferred_versions` परत करते `NoPreferredProtocolVersion` (ओळ 1083).
- वर `-32022`वेळी, rmcp त्रुटीतील पुढील पसंतीच्या आवृत्तीसह पुन्हा प्रयत्न करते
  `data.supported` सूचीबद्ध करते, किंवा परत करते `NoCompatibleProtocolVersion`
  (ओळ 1169).
- यशस्वी प्रतिसाद जो `DiscoverResult`नसतो, उदाहरणार्थ `{}`, परत करतो
  `ExpectedInitResult` (ओळ 1143). कोणताही मोड पर्यायी आवृत्ती वापरत नाही.
- इतर कोणतीही संबंधित JSON-RPC त्रुटी पीअर जुना असल्याचे दर्शवते (ओळ 1187),
  वगळता `-32021` आणि `-32020`, जे आधुनिक नकार आहेत
  (`is_modern_rejection_code`, ओळ 973). ट्रान्सपोर्ट त्रुटी परत केल्या जातात; त्यांना
  जुना प्रतिसाद मानले जात नाही.
- Streamable HTTP वर, याला दिलेले 4xx उत्तर `server/discover` संबंधित
  JSON-RPC त्रुटी बनते. rmcp सर्व्हरची स्वतःची त्रुटी ठेवते, किंवा रिकाम्या अथवा साध्या मजकूराच्या प्रतिसादासाठी `-32600`
  तयार करते. 401 आणि 403 या ट्रान्सपोर्ट त्रुटीच राहतात
  (`transport/streamable_http_client.rs`, `legacy_discover_response`,
  ओळी 412–454).

पुढे काय होते यातच मोड वेगळे आहेत (`service/client.rs`,
ओळी 886–964):

- **`Initialize`** कधीही पाठवत नाही `server/discover`. ते `initialize`
  हँडशेक चालवते, `ClientConfig` आवृत्तीसह.
- **`Discover { preferred_versions }`** जुन्या पीअरची त्रुटी परत करते:
  "Discover मोड पर्यायी आवृत्ती वापरत नाही" (ओळ 902). यात अंगभूत कालमर्यादा नाही,
  म्हणून प्रतिसाद न देणाऱ्या पीअरची वाट पाहत राहतो.
- **`Auto { preferred_versions, legacy_version }`** चालवते `initialize` जुन्या प्रतिसादानंतर.
  ते अयशस्वी झाल्यास, ते परत करते `LegacyFallbackFailed` दोन्ही
  त्रुटींसह (ओळी 924–937). पीअरने याच्या आत प्रतिसाद न दिल्यासही ते पर्यायी आवृत्ती वापरते
  10 सेकंद (`DEFAULT_AUTO_DISCOVER_TIMEOUT`, ओळ 764), आणि नंतर दुर्लक्ष करते
  उशिरा आलेल्या Discover प्रतिसादाकडे (ओळी 939–951). पर्यायी आवृत्ती `initialize` वापरते
  `legacy_version` ते असल्यास `Some`, अन्यथा `ClientConfig` आवृत्ती
  (ओळी 926–928 आणि 941–943).

ही `ClientConfig` आवृत्ती डीफॉल्टने `ProtocolVersion::LATEST`असते, जी
2026-07-28 (`model.rs`, ओळी 156–159 आणि 176)आहे. त्या आवृत्तीत
हँडशेक नसतो, त्यामुळे आवृत्ती निश्चित न केलेली `Auto` पर्यायी विनंती पाठवते `initialize` सह
`"protocolVersion": "2026-07-28"`याद्वारे आवृत्ती निश्चित करा
`legacy_version: Some(ProtocolVersion::LATEST_WITH_INITIALIZE)` (2025-11-25,
`model.rs`, ओळ 201). 10 सेकंदांची कालमर्यादा यामार्फत कॉन्फिगर करता येत नाही
`serve_with_lifecycle` (ओळ 862).

### निवड मोजून पाहिली

धड्यातील गोठवलेल्या पीअर्सविरुद्ध आम्ही प्रत्येक मोड चालवला, वापरून `lifecycle`
मधील उदाहरण
[Rust स्टेटलेस कोअर सोल्यूशन](../../17-stateless-core/solution/rust/README.md).
पहिल्या पाच ओळी वापरतात `legacy_peer.py --discover-error <reply>`. HTTP
ओळी वापरतात `http_peer.py --discover-status <status>`. तारीख ही ती आवृत्ती दर्शवते
जी `peer_info().protocol_version` कळवली; अन्य काहीही स्टार्टअप
त्रुटी आहे. `Auto` निश्चित केलेल्या आवृत्तीसह आणि त्याशिवायही समान परिणाम दिला
`legacy_version`.

| पीअरचे उत्तर | `Initialize` | `Discover` | `Auto` |
| --- | --- | --- | --- |
| `method-not-found` | 2025-11-25 | `-32601` | 2025-11-25 |
| `invalid-params` | 2025-11-25 | `-32602` | 2025-11-25 |
| `implementation-defined` | 2025-11-25 | `-32000` | 2025-11-25 |
| `empty-result` | 2025-11-25 | `ExpectedInitResult` | `ExpectedInitResult` |
| `silent` | 2025-11-25 | 20 सेकंदांनंतर कोणताही परिणाम नाही | 10 सेकंदांनंतर 2025-11-25 |
| HTTP 400, रिकामा प्रतिसाद | 2025-11-25 | `-32600` | 2025-11-25 |
| HTTP 401 | 2025-11-25 | `AuthRequired` | `AuthRequired` |
| HTTP 403 | 2025-11-25 | `InsufficientScope` | `InsufficientScope` |
| `modern_peer.py` | 2025-11-25 | 2026-07-28 | 2026-07-28 |
| Rust 17 सर्व्हर | `-32022` | 2026-07-28 | 2026-07-28 |

आवृत्ती निश्चित करण्याचा परिणाम वायरवर दिसतो, या तक्त्यात नाही. पर्यायी आवृत्ती वापरताना, निश्चित न केलेले `Auto`
पाठवते `initialize` सह `"protocolVersion": "2026-07-28"`, आणि निश्चित केलेले `Auto`
2025-11-25 पाठवते.

याचा तुमच्या क्लायंटसाठी अर्थ:

- `Auto` जुन्या प्रकारची दिसणारी कोणतीही त्रुटी आल्यास खालच्या आवृत्तीवर जाते, यात `-32602` आणि
  `-32000`यांचाही समावेश आहे; तसेच पीअरचा प्रतिसाद उशिरा आल्यासही. स्टार्टअपनंतर, तपासा
  `peer_info().protocol_version` आणि खालच्या आवृत्तीची नोंद करा किंवा ती नाकारा.
- `Auto` HTTP 401 किंवा 403 वर खालच्या आवृत्तीवर जात नाही, त्यामुळे प्रमाणीकरणासाठीचा फ्रंट त्याला
  जुन्या हँडशेककडे ढकलू शकत नाही.
- `Discover` कधीही खालच्या आवृत्तीवर जात नाही, पण प्रतिसाद न देणाऱ्या पीअरच्या बाबतीत कालमर्यादा संपत नाही.
  गुंडाळा `serve_with_lifecycle` मध्ये `tokio::time::timeout`.
- एखादा `Initialize` क्लायंट केवळ 2026-07-28 समर्थित करणाऱ्या सर्व्हरपर्यंत पोहोचू शकत नाही.

## विद्यमान Rust HTTP क्लायंट Discover वापरतो

[`calculator-httpclient`](../../../../../03-GettingStarted/06-http-streaming/solution/rust/calculator-httpclient/src/main.rs)
धडा 06 मधील कॉल करतो `serve_with_lifecycle` सह
`ClientLifecycleMode::Discover { preferred_versions: vec![V_2026_07_28] }`
यावर `StreamableHttpClientTransport` (ओळी 20–27). तो निवडलेली
आवृत्ती येथून छापतो `peer_info()` (ओळी 32 आणि 40). त्याचा
`with_protocol_version(V_2026_07_28)` कॉल (ओळी 14–18) यावर परिणाम करत नाही
Discover निवडीवर.

त्यात पर्यायी आवृत्ती नसल्यामुळे, प्रत्येक जुन्या पीअरसमोर तो अयशस्वी होतो. याच्याशी संवाद साधताना
`http_peer.py`, तो बाहेर पडतो आणि देतो `-32600` रिकाम्या 400 साठी `AuthRequired` ,
401 साठी, आणि `InsufficientScope` 403 साठी. त्याची स्मोक चाचणी तपासते की
विनंत्या `server/discover`, `tools/list`आहेत, त्यानंतर `tools/call`,
`Mcp-Method`, `Mcp-Protocol-Version: 2026-07-28`प्रत्येक विनंतीसाठी `_meta`, आणि कोणतेही
`Mcp-Session-Id`.

## MRTR-सजग प्रतिसाद प्रकार

- **सर्व्हर.** `ServerHandler::call_tool` परत करतो `CallToolResponse`, नव्हे
  `CallToolResult` (`handler/server.rs`, ओळ 639). `get_prompt` आणि
  `read_resource` परत करतात `GetPromptResponse` आणि `ReadResourceResponse`
  (ओळी 511 आणि 553). `CallToolResponse` असे `Complete`, `InputRequired`, किंवा
  `Task` (`model/mrtr.rs`, ओळी 105–113), आणि `CallToolResult` याद्वारे रूपांतरित करतो
  `.into()` (ओळ 115). rmcp पाठवते `input_required` फक्त 2026-07-28 पीअर्सनाच
  (`handler/server.rs`, ओळी 86–113).
- **क्लायंट.** `RunningService::call_tool` उत्तर देतो `input_required` फेऱ्यांना
  यामार्फत, कमाल `ClientHandler`पर्यंत `DEFAULT_MRTR_MAX_ROUNDS` (10), आणि
  अंतिम `CallToolResult` (`service/client.rs`परत करतो, ओळ 2417;
  `model/mrtr.rs`, ओळ 53). `Peer::call_tool` एक फेरी पाठवतो आणि
  MRTR किंवा टास्क प्रतिसाद अनपेक्षित मानतो (ओळ 1832). मूळ प्रतिसाद तपासण्यासाठी, वापरा
  `call_tool_once` (ओळ 1583).

धडा 17 मधील सर्व्हर फक्त `Complete` परिणाम परत करतो. तो यांची चाचणी करत नाही
`InputRequired` किंवा `Task`.

## प्रति-विनंती हँडलरच्या बाहेर स्थिती ठेवा

rmcp-v3.0.0 च्या प्रकाशन नोंदी सांगतात: "RMCP प्रत्येक
विनंतीसाठी नवीन हँडलर तयार करते, त्यामुळे टिकाऊ स्थिती हँडलरच्या बाहेर ठेवली पाहिजे."
`StreamableHttpServerConfig` दस्तऐवजांमध्ये असेही म्हटले आहे की 2026-07-28 च्या विनंत्या "नेहमी
स्टेटलेस पद्धतीने हाताळल्या जातात", जुनी सत्र-सेटिंग काहीही असली तरी
(`transport/streamable_http_server/tower.rs`, ओळी 227–230).

धडा 17 मधील सर्व्हर आपल्या बास्केट्स ठेवतो `Store` (एक
`Arc<Mutex<HashMap>>`) आणि सेवा फॅक्टरीमध्ये प्रत्येक हँडलरला त्याची प्रत देतो
(`replica_app` मध्ये
[`src/lib.rs`](../../../../../03-GettingStarted/17-stateless-core/solution/rust/src/lib.rs)):

```rust
let service = StreamableHttpService::new(
    move || Ok(BasketServer::new(store.clone(), replica)),
    LocalSessionManager::default().into(),
    config,
);
```

प्रत्येक हँडल तो तयार करणाऱ्या कॉलरशी जोडलेला असतो, त्यामुळे प्रतिकृती बदलणारा क्लायंट
आपली बास्केट टिकवून ठेवतो आणि इतर कॉलर ती वापरू शकत नाहीत.

## स्तर आणि विस्तार

Rust हा [SDK सूचीमध्ये Tier 1 आहे](https://modelcontextprotocol.io/docs/sdk).
या [SDK tiers पृष्ठावर](https://modelcontextprotocol.io/community/sdk-tiers)
असे म्हटले आहे की Tier 1 SDKs "प्रायोगिक नसलेली प्रत्येक सुविधा लागू करतात" आणि
"प्रोटोकॉल विस्तार (उदाहरणार्थ Tasks आणि MCP Apps) कोणत्याही
स्तरासाठी आवश्यक नाहीत". rmcp 3.12.1 मध्ये `io.modelcontextprotocol/tasks`
विस्तारासाठी प्रकार आहेत, पण हा धडा त्यांची चाचणी करत नाही. या कार्डावरून Rust च्या विस्तार-
समर्थनाचा दावा करू नका.

## जुन्या पीअरचा सराव चालवा

हा [Rust जुन्या पीअरचा सराव](../solution/rust/README.md) धड्यातील
जुना पीअर/चाचण्या गोठवलेल्या Python पीअर्सविरुद्ध चालवतो. येथून
`03-GettingStarted\20-migrate-legacy-peer\solution\rust`, चालवा
`cargo test --locked` आणि चार बायनरींमध्ये 13 चाचण्या उत्तीर्ण होण्याची अपेक्षा ठेवा.

चाचण्या मोजून पाहिलेल्या निवड तक्त्याची पुष्टी करतात आणि पुढील बाबीही दाखवतात:

- **`Discover`** फक्त
  `server/discover`पाठवल्यानंतर, जुन्या पीअरची त्रुटी परत करतो; त्यामुळे तो कधीही शांतपणे खालच्या आवृत्तीवर जात नाही.
- **`Auto`** पाठवते `initialize` आणि ... साठी 2025-11-25 निवडते `-32601`,
  `-32602`, `-32000`, रिकामा HTTP 400 प्रतिसाद आणि 10 सेकंदांची शांतता. तसेच ते
  ... वर फॉलबॅक करते `-32010` प्रोबमधून. कठोर आधुनिक पीअरशी संवाद साधताना, त्याचा
  शेवट `LegacyFallbackFailed` दोन्ही त्रुटींसह होतो.
- ... नंतर `Auto` फॉलबॅक होते, `initialize` याला टाइमआउट नसतो, त्यामुळे स्टार्टअपला
  `tokio::time::timeout` दोन्ही मोडमध्ये गुंडाळा.
- rmcp पडताळणी करत नाही `structuredContent` च्या विरुद्ध `outputSchema` वरील
  क्लायंटमध्ये, त्यामुळे या सरावाची `try_tool` पडताळणी करते.

## समतुल्यता तपासणी चालवा

Rust 1.100.1 आणि Python 3.13.17 वापरा, सोबत `mcp==2.3.0`. येथून
`03-GettingStarted\17-stateless-core\solution\rust`:

```powershell
cargo build --locked
cargo test --locked
python -W error ..\..\test_protocol.py -- target\debug\server
python -W error ..\..\test_transcript.py -- target\debug\server
```

अपेक्षित परिणाम:

- **Cargo:** `4 passed` (युनिट चाचण्या) आणि `2 passed` (`tests/wire.rs`).
- **प्रोटोकॉल चाचणी:** `Ran 5 tests` आणि `OK`.
- **ट्रान्सक्रिप्ट चाचणी:** `Ran 1 test` आणि `OK`. ही चाचणी सामायिक वायर ट्रान्सक्रिप्टमधील सर्व नऊ पायऱ्या पुन्हा चालवते
  .

निवड तक्त्यातील एखादी ओळ पुन्हा तयार करण्यासाठी, `lifecycle` उदाहरण
मोड (`initialize`, `discover`, `auto`, किंवा `auto-pinned`) आणि पीअर देऊन चालवा:

```powershell
cargo run --locked --quiet --example lifecycle -- auto `
  python ..\..\..\20-migrate-legacy-peer\solution\python\legacy_peer.py `
  --discover-error invalid-params
```

अपेक्षित परिणाम `CONNECTED after 0.2s: protocol 2025-11-25; tools/list -> Ok(1)`.
`discover`, अपेक्षित आहे `ERROR after 0.1s: JSON-RPC error: -32602: Invalid request
parameters` आणि एक्झिट कोड 1. वेळा बदलू शकतात.

HTTP पीअरकरिता, सुरू करा `http_peer.py` एका टर्मिनलमध्ये. ते छापते
`Serving http://127.0.0.1:<port>/mcp`. दुसऱ्या टर्मिनलमध्ये, तो URL द्या:

```powershell
python ..\..\..\20-migrate-legacy-peer\solution\python\http_peer.py `
  --discover-status 400
```

```powershell
cargo run --locked --quiet --example lifecycle -- auto `
  http http://127.0.0.1:<port>/mcp
```

लेसन 06 क्लायंटची स्मोक चाचणी चालवण्यासाठी, येथून
`03-GettingStarted\06-http-streaming\solution\rust\calculator-httpclient`:

```powershell
cargo test --locked
```

अपेक्षित परिणाम `1 passed` येथून `tests/smoke.rs`.

या तपासण्यांमध्ये शोध, प्रत्येक विनंतीचा एन्व्हलप आणि आवृत्ती त्रुटी यांचा समावेश आहे,
निश्चित टूल क्रमासह कॅशे सूचना, दोन प्रतिकृतींमध्ये कॉलरशी जोडलेले हँडल,
आणि गोठवलेल्या पीअरविरुद्ध जीवनचक्र निवड यांचाही समावेश आहे. मात्र, यात
MRTR `input_required` फेऱ्या, `subscriptions/listen`, संसाधने किंवा कोणतेही
विस्तार समाविष्ट नाही.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
हा दस्तऐवज AI भाषांतर सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) चा वापर करून अनुवादित केला आहे. जरी आम्ही अचूकतेसाठी प्रयत्न करतो, तरी कृपया लक्षात घ्या की स्वयंचलित भाषांतरांमध्ये त्रुटी किंवा अचूकतेची कमतरता असू शकते. मूळ दस्तऐवज त्याच्या मूळ भाषेत अधिकृत स्रोत मानला पाहिजे. महत्त्वाची माहिती असल्यास, व्यावसायिक मानवी भाषांतराची शिफारस केली जाते. या भाषांतराच्या वापरामुळे उद्भवणाऱ्या कोणत्याही गैरसमज किंवा चुकीच्या अर्थलावणीसाठी आम्ही जबाबदार नाही.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->