# Rust माइग्रेसन कार्ड

> यो पाठले लक्षित गर्छ [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

आधिकारिक SDK प्रयोग गरेर Rust MCP peer लाई 2025-11-25 संशोधनबाट
2026-07-28 मा सार्न यो कार्ड प्रयोग गर्नुहोस्, `rmcp` 3.12.1। यसले क्लाइन्टले संशोधन कसरी
छान्छ, MRTR-अनुकूल प्रतिक्रिया प्रकारहरू, र सर्भरको अवस्था
कहाँ रहन्छ भन्नेबारे बताउँछ। यसमा एक्सटेन्सन अभ्यासहरू छैनन्।

स्रोत लिङ्कहरू
[`rmcp-v3.12.1` ट्याग](https://github.com/modelcontextprotocol/rust-sdk/tree/rmcp-v3.12.1/crates/rmcp/src).
को सापेक्ष रहेका पथहरू हुन् `crates/rmcp/src`.

## प्रवेश बिन्दु छान्नुहोस्

- **क्लाइन्ट.** `ServiceExt::serve` अझै पनि पुरानो `initialize`
  ह्यान्डशेक (`service/client.rs`, पङ्क्ति 746)चलाउँछ। 2026-07-28 मा सञ्चार गर्न, कल गर्नुहोस्
  `ClientServiceExt::serve_with_lifecycle` (पङ्क्ति 768) सँग
  `ClientLifecycleMode` (पङ्क्ति 749–762)।
  [rmcp-v3.0.0 का रिलिज नोटहरू](https://github.com/modelcontextprotocol/rust-sdk/releases/tag/rmcp-v3.0.0)
  क्लाइन्टहरूले यो जीवनचक्रमा सहभागी हुन `serve_with_lifecycle` र
  `ClientLifecycleMode::Discover` वा `Auto`".
- **सर्भर.** तपाईंले समर्थन गर्ने संस्करणहरू यहाँबाट फर्काउनुहोस्
  `ServerHandler::supported_protocol_versions`। सूचीमा कुनै संस्करण नभए
  ह्यान्डशेक गर्दा rmcp ले अस्वीकार गर्छ `initialize` लाई `-32022`
  (`service/server.rs`, `negotiate_protocol_version`, पङ्क्तिहरू 478–505)।
  HTTP मा, प्रयोग गर्नुहोस् `StreamableHttpServerConfig::with_legacy_session_mode(false)`
  (को नाम परिवर्तन गरी `with_stateful_mode` मा राखिएको
  [#999](https://github.com/modelcontextprotocol/rust-sdk/pull/999)).

## Discover र Auto ले संशोधन कसरी छान्छन्

दुवै मोडले पहिले `server/discover` पठाउँछन्, `discover_startup`
(`service/client.rs`, पङ्क्तिहरू 1070–1190):

- अनुरोधको `_meta` ले प्रत्येक प्रविष्टिलाई `preferred_versions` क्रमशः नाम दिन्छ।
  मा भएको संस्करण `ClientConfig::with_protocol_version` यहाँ प्रयोग हुँदैन।
- मा `DiscoverResult`rmcp ले सर्भरले सूचीबद्ध गरेको पहिलो प्राथमिकतायुक्त संस्करण छान्छ
  सर्भरले सूचीबद्ध गर्छ (`select_protocol_version`, पङ्क्ति 326)। कुनै पनि मेल नखाएमा यसले
  फर्काउँछ `NoCompatibleProtocolVersion` (पङ्क्ति 1126)। खाली
  `preferred_versions` ले `NoPreferredProtocolVersion` (फर्काउँछ).
- मा `-32022`rmcp ले त्रुटिको
  `data.supported` सूचीमा रहेको अर्को प्राथमिकतायुक्त संस्करण प्रयोग गरेर पुनः प्रयास गर्छ, वा फर्काउँछ `NoCompatibleProtocolVersion`
  (पङ्क्ति 1169).
- सफल प्रतिक्रिया जुन `DiscoverResult`होइन, जस्तै `{}`ले
  `ExpectedInitResult` (फर्काउँछ)पङ्क्ति 1143
- अन्य कुनै पनि सम्बन्धित JSON-RPC त्रुटिले peer पुरानो भएको जनाउँछ (पङ्क्ति 1187),
  बाहेक `-32021` र `-32020`आधुनिक अस्वीकारहरू हुन्
  (`is_modern_rejection_code`, पङ्क्ति 973)। यातायात त्रुटिहरू फर्काइन्छन्, पुरानो peer का रूपमा
  मानिँदैनन्।
- Streamable HTTP मा, `server/discover` लाई दिइएको 4xx प्रतिक्रियाबाट सम्बन्धित
  JSON-RPC त्रुटि बन्छ। rmcp ले सर्भरको आफ्नै त्रुटि राख्छ, वा खाली अथवा साधारण-पाठको मुख्य भाग भए `-32600`
  बनाउँछ। 401 र 403 यातायात त्रुटिकै रूपमा रहन्छन्
  (`transport/streamable_http_client.rs`, `legacy_discover_response`,
  पङ्क्तिहरू 412–454).

मोडहरू त्यसपछि के हुन्छ भन्ने कुरामा मात्र फरक छन् (`service/client.rs`,
पङ्क्तिहरू 886–964):

- **`Initialize`** कहिल्यै पठाउँदैन `server/discover`। यसले `initialize`
  ह्यान्डशेक `ClientConfig` संस्करणसँग चलाउँछ।
- **`Discover { preferred_versions }`** पुरानो peer को त्रुटि फर्काउँछ:
  “Discover मोडले वैकल्पिक विधि अपनाउँदैन” (पङ्क्ति 902)। यसमा अन्तर्निर्मित टाइमआउट छैन,
  त्यसैले मौन peer भए पनि पर्खिरहन्छ।
- **`Auto { preferred_versions, legacy_version }`** चलाउँछ `initialize` पुरानो
  प्रतिक्रियापछि। त्यो असफल भए, यसले `LegacyFallbackFailed` दुवै
  त्रुटिसहित (पङ्क्तिहरू 924–937)फर्काउँछ। peer ले
  10 सेकेन्ड (`DEFAULT_AUTO_DISCOVER_TIMEOUT`भित्र जवाफ नदिएमा पनि यसले वैकल्पिक विधि अपनाउँछ), पङ्क्ति 764
  र त्यसपछि ढिलो आएको (Discover प्रतिक्रियालाई बेवास्ता गर्छ)पङ्क्तिहरू 939–951 `initialize` । वैकल्पिक विधिले
  `legacy_version` प्रयोग गर्छ `Some`यदि यो `ClientConfig` संस्करण
  (हो भने; नभए).

संस्करण `ClientConfig` संस्करण पूर्वनिर्धारित रूपमा `ProtocolVersion::LATEST`हुन्छ
2026-07-28 (`model.rs`, पङ्क्तिहरू 156–159 र 176)। त्यो संशोधनमा
ह्यान्डशेक हुँदैन, त्यसैले संस्करण नतोकिएको `Auto` वैकल्पिक प्रक्रियाले `initialize` पठाउँछ
`"protocolVersion": "2026-07-28"`सँग
`legacy_version: Some(ProtocolVersion::LATEST_WITH_INITIALIZE)` (2025-11-25,
`model.rs`, पङ्क्ति 201)तोक्नुहोस्
`serve_with_lifecycle` (पङ्क्ति 862).

### चयनको मापन

हामीले पाठका स्थिर peer हरूविरुद्ध प्रत्येक मोड चलायौँ, जहाँ `lifecycle`
उदाहरण
[Rust stateless core solution](../../17-stateless-core/solution/rust/README.md).
पहिला पाँच पङ्क्तिले `legacy_peer.py --discover-error <reply>`प्रयोग गर्छन्। HTTP
पङ्क्तिहरूले `http_peer.py --discover-status <status>`प्रयोग गर्छन्। मिति त्यो संशोधन हो जुन
ले `peer_info().protocol_version` फर्काएको थियो; अन्य कुनै पनि कुरा सुरुआती
त्रुटि हो। `Auto` तोकिएको संस्करण राख्दा वा नराख्दा पनि उही नतिजा दियो
`legacy_version`.

| Peer को प्रतिक्रिया | `Initialize` | `Discover` | `Auto` |
| --- | --- | --- | --- |
| `method-not-found` | 2025-11-25 | `-32601` | 2025-11-25 |
| `invalid-params` | 2025-11-25 | `-32602` | 2025-11-25 |
| `implementation-defined` | 2025-11-25 | `-32000` | 2025-11-25 |
| `empty-result` | 2025-11-25 | `ExpectedInitResult` | `ExpectedInitResult` |
| `silent` | 2025-11-25 | 20 सेकेन्डपछि कुनै नतिजा आएन | 10 सेकेन्डपछि 2025-11-25 |
| HTTP 400, खाली मुख्य भाग | 2025-11-25 | `-32600` | 2025-11-25 |
| HTTP 401 | 2025-11-25 | `AuthRequired` | `AuthRequired` |
| HTTP 403 | 2025-11-25 | `InsufficientScope` | `InsufficientScope` |
| `modern_peer.py` | 2025-11-25 | 2026-07-28 | 2026-07-28 |
| Rust 17 सर्भर | `-32022` | 2026-07-28 | 2026-07-28 |

संस्करण तोक्नुले तारमा प्रभाव पार्छ, यो तालिकामा होइन। वैकल्पिक प्रक्रियामा संस्करण नतोकिएको भए `Auto`
ले `initialize` सँग `"protocolVersion": "2026-07-28"`पठाउँछ, र संस्करण तोकिएको भए `Auto`
ले 2025-11-25 पठाउँछ।

तपाईंको क्लाइन्टका लागि यसको अर्थ:

- `Auto` पुरानो देखिने कुनै पनि त्रुटिमा, जसमा `-32602` र
  `-32000`पर्छन्, साथै ढिलो peer मा पनि, संस्करण घटाउँछ। सुरु भएपछि, जाँच गर्नुहोस्
  `peer_info().protocol_version` र संस्करण घटाएको कुरा लग गर्नुहोस् वा अस्वीकार गर्नुहोस्।
- `Auto` HTTP 401 वा 403 मा संस्करण घटाउँदैन, त्यसैले प्रमाणीकरण अगाडिको प्रणालीले यसलाई
  पुरानो ह्यान्डशेकतर्फ धकेल्न सक्दैन।
- `Discover` कहिल्यै संस्करण घटाउँदैन, तर मौन peer हुँदा टाइमआउट पनि हुँदैन।
  लाई बेर्नुहोस् `serve_with_lifecycle` मा `tokio::time::timeout`.
- क्लाइन्ट `Initialize` 2026-07-28-मात्र समर्थन गर्ने सर्भरसम्म पुग्न सक्दैन।

## अवस्थित Rust HTTP क्लाइन्टले Discover प्रयोग गर्छ

[`calculator-httpclient`](../../../../../03-GettingStarted/06-http-streaming/solution/rust/calculator-httpclient/src/main.rs)
पाठ 06 मा `serve_with_lifecycle` लाई
`ClientLifecycleMode::Discover { preferred_versions: vec![V_2026_07_28] }`
मार्फत `StreamableHttpClientTransport` (पङ्क्तिहरू 20–27)कल गर्छ। यसले चयन गरिएको
संशोधन `peer_info()` (पङ्क्तिहरू 32 र 40 बाट)छाप्छ। यसको
`with_protocol_version(V_2026_07_28)` कलले (पङ्क्तिहरू 14–18) Discover चयनलाई असर गर्दैन।
Discover चयनमा प्रभाव पार्दैन।

यसमा वैकल्पिक प्रक्रिया नभएकाले, हरेक पुरानो peer सँग असफल हुन्छ।
`http_peer.py`विरुद्ध, यो खाली 400 का लागि `-32600` सहित `AuthRequired` ,
401 का लागि, र `InsufficientScope` 403 का लागि बाहिरिन्छ। यसको smoke test ले जाँच्छ कि
अनुरोधहरू `server/discover`, `tools/list`छन्, त्यसपछि `tools/call`छन्,
`Mcp-Method`, `Mcp-Protocol-Version: 2026-07-28`प्रति-अनुरोध `_meta`छन्, र
`Mcp-Session-Id`.

## MRTR-अनुकूल प्रतिक्रिया प्रकारहरू

- **सर्भरले.** `ServerHandler::call_tool` फर्काउँछ `CallToolResponse`होइन
  `CallToolResult` (`handler/server.rs`, पङ्क्ति 639). `get_prompt` र
  `read_resource` फर्काउँछन् `GetPromptResponse` र `ReadResourceResponse`
  (पङ्क्तिहरू 511 र 553). `CallToolResponse` हुन्छ `Complete`, `InputRequired`, वा
  `Task` (`model/mrtr.rs`, पङ्क्तिहरू 105–113)र `CallToolResult` मार्फत रूपान्तरण गर्छ
  `.into()` (पङ्क्ति 115)। rmcp ले पठाउँछ `input_required` केवल 2026-07-28 peer हरूलाई
  (`handler/server.rs`, पङ्क्तिहरू 86–113).
- **क्लाइन्टले.** `RunningService::call_tool` जवाफ दिन्छ `input_required` चक्रहरू
  तपाईंको `ClientHandler`मार्फत, बढीमा `DEFAULT_MRTR_MAX_ROUNDS` (10)सम्म, र
  अन्तिम `CallToolResult` (`service/client.rs`फर्काउँछ
  `model/mrtr.rs`, पङ्क्ति 2417;). `Peer::call_tool` , पङ्क्ति 53
  एउटा चक्र पठाउँछ र (MRTR वा task प्रतिक्रियालाई अप्रत्याशित ठान्छ)पङ्क्ति 1832
  `call_tool_once` (। कच्चा प्रतिक्रिया जाँच्न, प्रयोग गर्नुहोस्).

पाठ 17 को सर्भरले `Complete` नतिजा मात्र फर्काउँछ। यसले अभ्यास गर्दैन
`InputRequired` वा `Task`.

## प्रति-अनुरोध ह्यान्डलरबाहिर अवस्था राख्नुहोस्

rmcp-v3.0.0 का रिलिज नोटहरू भन्छन्: “RMCP ले प्रत्येक अनुरोधका लागि
नयाँ ह्यान्डलर बनाउँछ, त्यसैले स्थायी अवस्था ह्यान्डलरबाहिर राख्नुपर्छ।”
`StreamableHttpServerConfig` कागजातमा थपिएको छ कि 2026-07-28 का अनुरोधहरू “सधैँ
stateless रूपमा सेवा गरिन्छन्”, पुरानो session सेटिङ जे भए पनि
(`transport/streamable_http_server/tower.rs`, पङ्क्तिहरू 227–230).

पाठ 17 को सर्भरले आफ्ना टोकरीहरू `Store` (मा
`Arc<Mutex<HashMap>>`) राख्छ र सेवा कारखानामा प्रत्येक ह्यान्डलरमा यसको प्रतिलिपि बनाउँछ
(`replica_app` मा
[`src/lib.rs`](../../../../../03-GettingStarted/17-stateless-core/solution/rust/src/lib.rs)):

```rust
let service = StreamableHttpService::new(
    move || Ok(BasketServer::new(store.clone(), replica)),
    LocalSessionManager::default().into(),
    config,
);
```

प्रत्येक ह्यान्डल त्यसलाई सिर्जना गर्ने कलरसँग बाँधिएको हुन्छ, त्यसैले प्रतिकृतिहरूबीच सर्ने क्लाइन्टले
आफ्नो टोकरी राखिरहन्छ र अन्य कलरहरूले त्यसलाई प्रयोग गर्न सक्दैनन्।

## स्तर र एक्सटेन्सनहरू

Rust, [SDK सूचीमा](https://modelcontextprotocol.io/docs/sdk).
को [SDK स्तर पृष्ठ](https://modelcontextprotocol.io/community/sdk-tiers)
ले Tier 1 SDK हरूले “हरेक गैर-प्रयोगात्मक सुविधा कार्यान्वयन गर्छन्” र
“प्रोटोकल एक्सटेन्सनहरू (जस्तै Tasks र MCP Apps) कुनै पनि
स्तरका लागि आवश्यक छैनन्” भन्छ। rmcp 3.12.1 मा `io.modelcontextprotocol/tasks`
एक्सटेन्सनका प्रकारहरू छन्, तर यस पाठले तिनको परीक्षण गर्दैन। यो कार्डका आधारमा Rust ले एक्सटेन्सन
समर्थन गर्छ भनेर दाबी नगर्नुहोस्।

## पुरानो-peer अभ्यास चलाउनुहोस्

यो [Rust पुरानो-peer अभ्यासले](../solution/rust/README.md) पाठका
पुरानो-peer र आधुनिक-peer परीक्षणहरू स्थिर Python peer हरूविरुद्ध/चलाउँछ।
`03-GettingStarted\20-migrate-legacy-peer\solution\rust`बाट, चलाउनुहोस्
`cargo test --locked` र चारवटा बाइनरीमा 13 वटा परीक्षण उत्तीर्ण हुने अपेक्षा गर्नुहोस्।

परीक्षणहरूले मापन गरिएको चयन तालिका पुष्टि गर्छन् र थप रूपमा यो देखाउँछन्:

- **`Discover`** ले केवल
  `server/discover`पठाएपछि पुरानो peer को त्रुटि फर्काउँछ, त्यसैले यसले चुपचाप संस्करण घटाउँदैन।
- **`Auto`** पठाउँछ `initialize` र 2025-11-25 लाई चयन गर्छ `-32601`,
  `-32602`, `-32000`खाली HTTP 400, र 10 सेकेन्डको मौनता। यसले
  वैकल्पिक रूपमा प्रयोग गर्छ `-32010` प्रोबबाट प्राप्त। कडा आधुनिक पियरसँग, त्यसको
  अन्त्य हुन्छ `LegacyFallbackFailed` दुवै त्रुटिसहित।
- पछि `Auto` वैकल्पिक रूपमा प्रयोग गर्छ, `initialize` मा टाइमआउट हुँदैन, त्यसैले सुरुआतलाई यसमा बेर्नुहोस्
  `tokio::time::timeout` दुवै मोडमा।
- rmcp ले प्रमाणीकरण गर्दैन `structuredContent` विरुद्ध `outputSchema` मा रहेको
  क्लाइन्टमा, त्यसैले अभ्यासको `try_tool` गर्छ।

## समानता जाँच चलाउनुहोस्

Rust 1.100.1 र Python 3.13.17 प्रयोग गर्नुहोस्, र `mcp==2.3.0`बाट।
`03-GettingStarted\17-stateless-core\solution\rust`:

```powershell
cargo build --locked
cargo test --locked
python -W error ..\..\test_protocol.py -- target\debug\server
python -W error ..\..\test_transcript.py -- target\debug\server
```

अपेक्षा गर्नुहोस्:

- **Cargo:** `4 passed` (युनिट परीक्षणहरू) र `2 passed` (`tests/wire.rs`).
- **प्रोटोकल परीक्षण:** `Ran 5 tests` र `OK`.
- **ट्रान्सक्रिप्ट परीक्षण:** `Ran 1 test` र `OK`। परीक्षणले साझा वायर ट्रान्सक्रिप्टका सबै नौ चरणहरू
  पुनः चलाउँछ।

चयन तालिकाको कुनै पङ्क्ति पुनः सिर्जना गर्न, `lifecycle` उदाहरणलाई
मोड (`initialize`, `discover`, `auto`सँग, वा `auto-pinned`) र पियरसँग चलाउनुहोस्:

```powershell
cargo run --locked --quiet --example lifecycle -- auto `
  python ..\..\..\20-migrate-legacy-peer\solution\python\legacy_peer.py `
  --discover-error invalid-params
```

अपेक्षा गर्नुहोस् `CONNECTED after 0.2s: protocol 2025-11-25; tools/list -> Ok(1)`सँग।
`discover`अपेक्षा गर्नुहोस् `ERROR after 0.1s: JSON-RPC error: -32602: Invalid request
parameters` र एक्जिट कोड 1। समय फरक हुन सक्छ।

HTTP पियरका लागि, सुरु गर्नुहोस् `http_peer.py` एउटा टर्मिनलमा। यसले प्रिन्ट गर्छ
`Serving http://127.0.0.1:<port>/mcp`। दोस्रो टर्मिनलमा, त्यो URL दिनुहोस्:

```powershell
python ..\..\..\20-migrate-legacy-peer\solution\python\http_peer.py `
  --discover-status 400
```

```powershell
cargo run --locked --quiet --example lifecycle -- auto `
  http http://127.0.0.1:<port>/mcp
```

पाठ 06 को क्लाइन्टको स्मोक परीक्षण चलाउन,
`03-GettingStarted\06-http-streaming\solution\rust\calculator-httpclient`:

```powershell
cargo test --locked
```

अपेक्षा गर्नुहोस् `1 passed` बाट `tests/smoke.rs`.

यी जाँचहरूले डिस्कभरी, प्रत्येक अनुरोधको एनभेलप र संस्करणसम्बन्धी त्रुटिहरू,
निश्चित टुल क्रमसहितका क्यास सङ्केतहरू, दुईवटा
प्रतिकृतिमा कलरमा बाँधिएको ह्यान्डल, र स्थिर पियरहरूविरुद्ध लाइफसाइकल चयन समेट्छन्। तिनले
MRTR `input_required` राउन्डहरू, `subscriptions/listen`स्रोतहरू, वा कुनै पनि
एक्सटेन्सन समेट्दैनन्।

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
यो दस्तावेज़ AI अनुवाद सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) प्रयोग गरेर अनुवाद गरिएको हो। हामी सही हुन प्रयास गर्छौं, तर कृपया जानकार हुनुस् कि स्वचालित अनुवादमा त्रुटिहरू वा अशुद्धताहरू हुन सक्छन्। मूल दस्तावेज़ यसको मूल भाषामा आधिकारिक स्रोत मानिनुपर्छ। महत्वपूर्ण जानकारीका लागि व्यावसायिक मानव अनुवाद सिफारिस गरिन्छ। यस अनुवादको प्रयोगबाट उत्पन्न कुनै पनि गलत बुझाइ वा त्रुटिको लागि हामी जिम्मेवार छैनौं।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->