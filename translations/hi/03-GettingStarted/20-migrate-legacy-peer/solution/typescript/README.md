# TypeScript में पुराने peer का परीक्षण

> यह पाठ लक्षित करता है [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

यह पाठ का TypeScript संस्करण है: पुराने peer का/आधुनिक peer का परीक्षण।
आप आधिकारिक TypeScript client को उन्हीं स्थिर peers से जोड़ते हैं जिनका उपयोग
[Python समाधान](../../../../../../03-GettingStarted/20-migrate-legacy-peer/solution/python) करता है, फिर wire trace से साबित करते हैं कि कौन-सा protocol
revision चला। परीक्षण दिखाते हैं कि SDK 2.4.0 कहाँ 2025-11-25 पर वापस जाता है, कहाँ
इसे अस्वीकार करता है, और बिना सूचना के downgrade को विफल कैसे किया जाए।

पहले पढ़ें [पाठ](../../README.md) और
[TypeScript migration card](../../cards/typescript.md) । वे बताते हैं कि
इस suite में किन नियमों की जाँच होती है।

## आपको क्या चाहिए

- Node.js 26.14.0।
- आपके सिस्टम पर Python 3.10 या बाद का संस्करण `PATH` के रूप में `python`। Peers केवल
  Python standard library का उपयोग करते हैं, इसलिए उन्हें चलाने के लिए आपको कुछ भी इंस्टॉल नहीं करना पड़ता। यदि आपका
  interpreter कहलाता है `python3`, तो सेट करें `PYTHON=python3` उन्हें चलाने से पहले
  परीक्षण।

Client का संस्करण `@modelcontextprotocol/client` 2.4.0 पर नियत है। TypeScript का संस्करण
6.0.3 पर और `@types/node` का संस्करण 26.0.0 पर नियत है। `cross-spawn` override,
अपस्ट्रीम 7.1.1 रिलीज़ commit को `f408280b07671b1c24d22c7282259016da80403a`,
उसी repository convention पर नियत करता है जिसका उपयोग [stateless core समाधान](../../../17-stateless-core/solution/typescript/README.md)
करता है। npm lockfile के archive की integrity जाँचता है।

## परीक्षण चलाएँ

इस फ़ोल्डर से:

```powershell
npm ci
npm run build
npm test
```

अपेक्षा करें `tests 30`, `pass 30` और `fail 0` को 15 सेकंड से कम में पूरा होने की। प्रत्येक परीक्षण
अपनी peer प्रक्रिया शुरू करता है और परीक्षण समाप्त होने पर उसे रोक देता है।

## suite कैसे काम करता है

परीक्षणों में MCP server शामिल नहीं है। वे यहाँ से Python peers शुरू करते हैं
`../python` से `python <peer>.py`:

| Peer | यह क्या है |
| --- | --- |
| `auth_error_peer.py` | एक सख्त 2026-07-28 stdio server। `get_forecast` को चाहिए `WEATHER_TOKEN=let-me-in`, अन्यथा यह लौटाता है `-32010`। यह जवाब देता है `initialize` के साथ `-32022`. |
| `legacy_peer.py` | एक स्थिर 2025-11-25 stdio server। `--discover-error` तय करता है कि यह कैसे जवाब देता है `server/discover`. |
| `broken_peer.py` | एक बंद peer, जो कोई जवाब नहीं देता या कचरा लिखता है। |
| `http_peer.py` | एक स्थिर 2025-11-25 Streamable HTTP server, जो जवाब देता है `server/discover` 400, 401 या 403 के साथ। |

के सहायक `src` लैब का काम करते हैं:

- `trace.ts` हर JSON-RPC संदेश दर्ज करता है, stdio पर (`recordTransport`) या
  HTTP पर (`recordingFetch`). `proveRevision()` केवल trace से तय करता है
  कि कौन-सा revision चला। `requireModern()` त्रुटि देता है `SilentDowngradeError` जब तक
  trace में सफल `server/discover` और बाद के हर अनुरोध में
  हो `2026-07-28` के साथ `_meta`। इसे CI guard के रूप में इस्तेमाल करें।
- `peers.ts` peers शुरू करता है। `InPlaceStdioClientTransport` एक रिक्त
  का उपवर्ग `StdioClientTransport`है। SDK 2.4.0 stdio probe को केवल base class के लिए
  अल्पकालिक sibling process पर चलाता है, इसलिए subclass
  probe को session की प्रक्रिया पर रखता है, जहाँ trace उसे देख सकता है।
- `outcomes.ts` रिपोर्ट करता है `unsupported` जब peer किसी
  क्षमता का विज्ञापन न करे या किसी tool की सूची न दे—बिना अनुरोध भेजे। यह रिपोर्ट करता है
  `failed` जब अनुरोध भेजा गया और विफल हुआ।
- `policy.ts` में लैब का अनुमति नियम है, जिसका वर्णन यहाँ किया गया है
  [देखे गए SDK व्यवहार में](#observed-sdk-behavior).

## हर परीक्षण क्या साबित करता है

परीक्षणों के नाम इस रूप में दिखाए गए हैं `suite > test`.

| परीक्षण | यह क्या साबित करता है | नियम |
| --- | --- | --- |
| auto mode में 2026-07-28 peer > 2026-07-28 खोजता है, initialize कभी नहीं भेजता, और schema-valid संरचित सामग्री प्राप्त करता है | `mode: 'auto'` देता है `getProtocolEra() === 'modern'` और `2026-07-28`। Trace `server/discover`, `tools/list`, `tools/call`है, हर अनुरोध में `2026-07-28` है `_meta`और `requireModern()` सफल होता है। | stdio: दो युगों के अनुरूप client "**चाहिए** के साथ probe करना `server/discover` कोई अन्य अनुरोध भेजने से पहले" ([stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)) |
| auto mode में 2026-07-28 peer > base StdioClientTransport के साथ sibling process पर probe करता है, इसलिए session trace युग को साबित नहीं कर सकता | base `StdioClientTransport`के साथ, session trace की शुरुआत `tools/list`से होती है, इसलिए `proveRevision()` कहता है `unproven` और `requireModern()` त्रुटि देता है, जबकि `getProtocolEra()` कहता है `modern`. | अभ्यास: अपने दर्ज किए गए wire trace से युग साबित करें |
| auto mode में 2025-11-25 peer > initialize पर वापस जाता है, जब server का/discover method-not-found, invalid-params, implementation-defined या खाली परिणाम देता है (4 परीक्षण) | `-32601`, `-32602`, `-32000` और खाली परिणाम—सभी पर वापस जाते हैं `initialize` पर `2025-11-25`। कॉल फिर भी काम करता है, और `requireModern()` त्रुटि देता है। | stdio: "Fallback **नहीं होना चाहिए** किसी एक विशिष्ट error code पर निर्भर" |
| auto mode में 2025-11-25 peer > initialize दिखाता है, लेकिन probe नहीं, जब base StdioClientTransport sibling process पर probe करता है | sibling probe के साथ, session trace दिखाता है `initialize` और `notifications/initialized` और कोई `server/discover`. | ऊपर की तरह अभ्यास |
| बिना सूचना का downgrade विफल होता है > pin mode initialize से पहले 2025-11-25 peer को अस्वीकार करता है | `{ pin: '2026-07-28' }` अस्वीकार करता है, कोड `SdkError` के साथ `EraNegotiationFailed`। केवल `server/discover` भेजा गया। | [Versioning](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#compatibility-matrix): पुराने server के विरुद्ध आधुनिक client: "stdio पर, clients **चाहिए** भेजना `server/discover` पहले, ताकि निश्चित रूप से विफल हो" |
| बिना सूचना का downgrade विफल होता है > sibling probe वाला pin mode session की अपनी प्रक्रिया कभी शुरू नहीं करता | sibling probe के साथ, pin mode session प्रक्रिया के कुछ भी भेजने से पहले विफल होता है। | Versioning, ऊपर जैसा |
| बिना सूचना का downgrade विफल होता है > डिफ़ॉल्ट mode बिना probe के 2025-11-25 बोलता है, और trace guard इसे पकड़ लेता है | डिफ़ॉल्ट mode (`'legacy'`) भेजता है `initialize` पहले, इससे जुड़ता है `2025-11-25`पर, और कॉल काम करता है। केवल `requireModern()` ध्यान देता है। | अभ्यास: लैब का trace guard |
| बिना सूचना का downgrade विफल होता है > डिफ़ॉल्ट mode केवल 2026-07-28 वाले peer के सामने ज़ोरदार ढंग से विफल होता है | सख्त peer अस्वीकार करता है `initialize` के साथ `UnsupportedProtocolVersionError` (`-32022`) और `supported: ['2026-07-28']`इसलिए `connect()` अस्वीकार करता है। | [Versioning](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#compatibility-matrix): आधुनिक server के विरुद्ध पुराना client विफल होता है, और error code implementation-defined है। केवल-आधुनिक server "**चाहिए** लौटाई गई किसी भी त्रुटि में समर्थित protocol versions के नाम बताने `initialize` वाले अनुरोध के लिए" |
| ऐसा peer जो probe का कभी जवाब नहीं देता > auto mode में 500 ms probe timeout के बाद stdio पर legacy माना जाता है | इस समय के भीतर कोई जवाब नहीं `probe.timeoutMs` पर वापस जाता है `initialize`. | stdio: "उचित timeout के भीतर जवाब नहीं देता: server legacy है" |
| ऐसा peer जो probe का कभी जवाब नहीं देता > वापस जाने के बजाय pin mode में विफल होता है | वही चुप्पी pin mode में इसे अस्वीकार करती है, कोड `EraNegotiationFailed` के साथ। | Versioning, ऊपर जैसा: निश्चित रूप से विफल करें |
| ऐसा peer जो probe का कभी जवाब नहीं देता > peer बंद होने पर निर्धारित समय-सीमा के भीतर विफल होता है (चुप, कचरा) | बंद peer अस्वीकार होता है, कोड `SdkError` के साथ `RequestTimeout` probe और अनुरोध के timeouts के भीतर। Trace `unproven`. | अभ्यास: हर प्रतीक्षा की समय-सीमा तय करें |
| Streamable HTTP पर auth कभी कोई युग नहीं चुनता > probe पर 401, connect को अस्वीकार करता है() और initialize कभी नहीं भेजता | 401 अस्वीकार होता है, कोड `SdkHttpError` के साथ `ClientHttpAuthentication`, status 401। HTTP पर केवल probe का आदान-प्रदान होता है। | अभ्यास: 401 और 403 आते हैं [authorization](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)से, versioning से नहीं |
| Streamable HTTP पर auth कभी कोई युग नहीं चुनता > probe पर 403 के साथ insufficient_scope InsufficientScopeError के रूप में सामने आता है और initialize कभी नहीं भेजता | 403 के साथ `WWW-Authenticate: Bearer error="insufficient_scope"` अस्वीकार होता है `InsufficientScopeError`, जो कोई `SdkError`नहीं है। कोई `initialize`. | ऊपर जैसा |
| Streamable HTTP पर auth कभी कोई युग नहीं चुनता > probe पर साधारण 403, ClientHttpForbidden के साथ अस्वीकार होता है | उस header के बिना 403 अस्वीकार होता है, कोड `SdkHttpError` के साथ `ClientHttpForbidden`। परीक्षण स्थानीय `fetch` stub से जवाब देता है। | ऊपर जैसा |
| Streamable HTTP पर सेवा बाधित होना युग का प्रमाण नहीं है > probe पर 500, EraNegotiationFailed के साथ अस्वीकार होता है | 500 अस्वीकार होता है, कोड `SdkHttpError` के साथ `EraNegotiationFailed`, status 500। stub का उपयोग करता है। | अभ्यास: सेवा बाधित होना युग का प्रमाण नहीं है |
| Streamable HTTP पर सेवा बाधित होना युग का प्रमाण नहीं है > probe timeout के भीतर जवाब न मिलने पर RequestTimeout के साथ अस्वीकार होता है | अटके हुए probe को अस्वीकार किया जाता है, कोड `SdkError` के साथ `RequestTimeout` HTTP पर। यह fallback नहीं करता। stub का उपयोग करता है। | ऊपर जैसा |
| probe पर खाली 400 > auto mode में 2025-11-25 पर वापस जाता है | खाली 400 पर वापस जाता है `initialize`, फिर `tools/list` और `tools/call` काम करते हैं। | Streamable HTTP: 400 पर, client "**चाहिए** जवाब की body जाँचनी"; खाली body का मतलब है "वापस जाएँ `initialize`" ([Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#backward-compatibility)) |
| probe पर खाली 400 > वापस जाने के बजाय pin mode में विफल होता है | वही 400 अस्वीकार होता है `EraNegotiationFailed` pin mode में। | ऊपर जैसा |
| unsupported का अर्थ failed नहीं है > अनुपलब्ध capability और tool को अनुरोध भेजे बिना unsupported के रूप में रिपोर्ट करता है | `resources` और `get_alerts` हैं `unsupported`। इनमें से कोई भी `resources/list` या `tools/call` भेजा नहीं जाता। | अभ्यास: unsupported और failed के लिए अलग-अलग सुधार चाहिए |
| अनुमति की त्रुटि विफलता है, कभी downgrade नहीं > अस्वीकृत tools/कॉल विफल होता है, और session 2026-07-28 पर बना रहता है | `-32010` पर `tools/call` है `failed`, युग बना रहता है `modern`पर, और कोई `initialize` नहीं भेजा जाता। Token के साथ, कॉल `ok`. | अभ्यास: credentials ठीक करें, कभी downgrade न करें |
| अनुमति की त्रुटि विफलता है, कभी downgrade नहीं > SDK 2.4.0 auto mode अस्वीकृत stdio probe को legacy मानता है और initialize भेजता है | के साथ `--guard-discover`, probe को मिलता है `-32010`, और `'auto'` फिर भी भेजता है। `initialize` SDK का व्यवहार दर्ज करता है। | शब्दशः stdio: "कोई अन्य त्रुटि ... server legacy है" |
| अनुमति की त्रुटि विफलता है, कभी downgrade नहीं > लैब guard अस्वीकृत stdio probe को initialize से पहले रोकता है | `refusePermissionFallback()` अस्वीकार करता है `connect()` के साथ `PermissionDeniedError` इससे पहले कि `initialize` भेजा जाए। | अभ्यास: शब्दशः नियम से लैब का जानबूझकर विचलन |
| अनुमति की त्रुटि विफलता है, कभी downgrade नहीं > pin mode भी अस्वीकृत stdio probe को initialize से पहले रोकता है | Pin mode अस्वीकार करता है, कोड `EraNegotiationFailed`के साथ, और केवल `server/discover` भेजा गया। | Versioning, ऊपर जैसा: निश्चित रूप से विफल करें |
| ऐसी संरचित सामग्री जो आउटपुट स्कीमा से मेल नहीं खाती > क्लाइंट द्वारा अस्वीकार कर दी जाती है और विफल के रूप में रिपोर्ट की जाती है (आधुनिक, विरासत) | के साथ `--bad-output`, `callTool()` त्रुटि देता है `ProtocolError` `-32602` "Structured content does not match the tool's output schema", दोनों दौरों में। खराब सामग्री वायर पर मौजूद होती है, इसलिए टूल चला था। | [टूल](https://modelcontextprotocol.io/specification/2026-07-28/server/tools#output-schema): "सर्वर **MUST** इस स्कीमा के अनुरूप संरचित परिणाम प्रदान करें" और "क्लाइंट **SHOULD** इस स्कीमा के विरुद्ध संरचित परिणामों को मान्य करें" |
| ऐसी संरचित सामग्री जो आउटपुट स्कीमा से मेल नहीं खाती > जब callTool, listTools से पहले() चलता है, तब SDK 2.4.0 इसकी जाँच नहीं करता() | पहले के `listTools()`, `callTool()` यह खराब सामग्री बिना किसी त्रुटि के लौटाता है। SDK के व्यवहार को दर्ज करता है। | ऊपर जैसा ही |

## देखा गया SDK व्यवहार

ये 2026-12-05 को SDK 2.4.0, Node.js 26.14.0
और Windows पर Python 3.13.14 के साथ किए गए परीक्षणों से प्राप्त हुए हैं।

- **stdio जाँच एक सहोदर प्रक्रिया में चलती है.** मूल
  `StdioClientTransport` एक अल्पकालिक दूसरी प्रक्रिया में जाँच चलाता है, इसलिए आपका
  सत्र का ट्रेस कभी नहीं दिखाता `server/discover`. यदि आपको जाँच उसी ट्रेस में चाहिए, तो एक सबक्लास का उपयोग करें, जैसे
  `InPlaceStdioClientTransport`।
- **HTTP पर प्रमाणीकरण कभी किसी दौर का चयन नहीं करता.** 401 से
  `SdkHttpError(ClientHttpAuthentication)` और बिना विवरण वाला 403 देता है
  `SdkHttpError(ClientHttpForbidden)`। ऐसा 403 जिसमें
  `error="insufficient_scope"` यह देता है `InsufficientScopeError` इसके बजाय:
  ट्रांसपोर्ट का scope step-up पथ इसे तब त्रुटि के रूप में देता है, जब आपने कोई
  OAuth प्रदाता कॉन्फ़िगर नहीं किया हो, और त्रुटि पहुँचती है `connect()` बिना बदलाव के। यदि
  आप 403 को संभालते हैं, तो दोनों को पकड़ें। Python SDK 2.3.0 एक बिना विवरण वाले 401 पर फ़ॉलबैक करता है; TypeScript SDK
  2.4.0 ऐसा नहीं करता।
- **stdio जाँच में अनुमति त्रुटि किसी दौर का चयन करती है.** `'auto'`
  इसे `-32010` किसी भी अन्य अपरिचित त्रुटि की तरह मानता है और भेजता है `initialize`.
  यह stdio नियम के शाब्दिक अर्थ के अनुरूप है, लेकिन असली समस्या छिपा देता है।
  पिन मोड या इसके जैसा कोई गार्ड इस्तेमाल करें `refusePermissionFallback()`.
- **आउटपुट सत्यापन के लिए कैश का पहले से तैयार होना ज़रूरी है.** `callTool()` जाँचता है
  `structuredContent` उसके विरुद्ध, जिसे `outputSchema` पहले की किसी
  `listTools()`ने कैश किया हो; दोनों दौरों में। उस कॉल के बिना यह सत्यापन नहीं करता। यही
  कारण है कि `tryTool()` पहले टूल सूचीबद्ध करता है।
- **stdio का मृत सहकर्मी पहुँचता है `initialize`.** stdio जाँच में कोई प्रतिक्रिया न मिलना
  का अर्थ विरासत है, इसलिए `'auto'` भेजता है `initialize` और फिर इसके साथ समय सीमा पार होने तक प्रतीक्षा करता है
  `RequestTimeout`पास करें `{ timeout }` को `connect()` उस प्रतीक्षा की सीमा तय करने के लिए।

## इसमें शामिल नहीं

**असत्यापित:**

- **Linux और macOS.** सुइट केवल Windows पर चला। नमूना CI इसे
  Linux पर चलाता है, और अब तक किसी CI रन ने इसे निष्पादित नहीं किया है।
- **इस `-32022` सुधारात्मक पुनःप्रयास.** Python सुइट यह जाँचता है कि क्लाइंट
  इसके बाद पारस्परिक संस्करण पर एक बार पुनःप्रयास करता है `-32022`। यह पोर्ट ऐसा नहीं करता, क्योंकि
  इसके लिए ऐसे क्लाइंट की ज़रूरत होगी जो पहले कोई अज्ञात संस्करण प्रस्तुत करे। SDK का
  `supportedProtocolVersions` विकल्प शायद इसकी अनुमति दे, लेकिन इसकी जाँच नहीं की गई।
- **`-32020` और `-32021` जाँच में.** कोई स्थिर पीयर उन्हें नहीं भेजता, इसलिए
  SDK द्वारा उन्हें संभालने का परीक्षण नहीं किया गया।
- **सार्वजनिक `npm ci`.** लॉकफ़ाइल में उस आंतरिक npm प्रॉक्सी का उल्लेख है जिसका उपयोग
  अन्य कमिट की गई लॉकफ़ाइलें करती हैं। `npm ci` सार्वजनिक रजिस्ट्री से प्राप्त संस्करण नहीं
  चलाया गया।

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
इस दस्तावेज़ का अनुवाद AI अनुवाद सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) का उपयोग करके किया गया है। जबकि हम सटीकता के लिए प्रयास करते हैं, कृपया ध्यान दें कि स्वचालित अनुवादों में त्रुटियाँ या अशुद्धियाँ हो सकती हैं। मूल दस्तावेज़ अपनी मूल भाषा में ही प्रामाणिक स्रोत माना जाना चाहिए। महत्वपूर्ण जानकारी के लिए, पेशेवर मानव अनुवाद की सिफारिश की जाती है। इस अनुवाद के उपयोग से उत्पन्न किसी भी गलतफहमी या गलत व्याख्या के लिए हम उत्तरदायी नहीं हैं।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->