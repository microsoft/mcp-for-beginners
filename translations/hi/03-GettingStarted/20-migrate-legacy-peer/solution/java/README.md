# Java में पुराने peer का अभ्यास

> यह पाठ लक्षित करता है [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

यह इस पाठ के पुराने-peer/आधुनिक-peer अभ्यास का Java संस्करण है। आप
आधिकारिक
[MCP Java SDK 2.2.0](https://github.com/modelcontextprotocol/java-sdk/releases/tag/v2.2.0)
को उन्हीं स्थिर peers से जोड़ते हैं जिनका [Python समाधान](../python/README.md) उपयोग करता है,
फिर wire से साबित करते हैं कि कौन-सा protocol revision चला। इसमें केवल मुख्य सुविधाएँ शामिल हैं
। Java के लिए कोई extension अभ्यास नहीं हैं।

Java SDK 2.2.0 में कोई स्वचालित fallback नहीं है। इसका modern client
(`io.modelcontextprotocol.modern.client`) केवल 2026-07-28 पर बात करता है और कभी नहीं
भेजता `initialize`। इसका legacy client (`io.modelcontextprotocol.client`)
2025 revisions पर बात करता है और हमेशा शुरुआत करता है `initialize`से। इनमें से कोई भी
दूसरे पर स्विच नहीं करता। इसलिए यह समाधान downgrade को स्पष्ट,
वैकल्पिक विकल्प बनाता है, और परीक्षण दिखाते हैं कि 2026-07-28 की आवश्यकता वाला client
पुराने peer पर चुपचाप 2025-11-25 चलाने के बजाय स्पष्ट त्रुटि देता है।

पहले पढ़ें [पाठ](../../README.md) और
[Java माइग्रेशन कार्ड](../../cards/java.md) । ये वे नियम समझाते हैं जिन्हें यह
suite जाँचता है।

## आवश्यकताएँ

- Temurin JDK 25 (25.0.5.1+2 के साथ जाँचा गया) और Maven 3.9.x (के साथ जाँचा गया
  3.9.11).
- आपके सिस्टम पर Python 3.10 या बाद का संस्करण `PATH` के रूप में `python`। peers केवल
  Python की मानक लाइब्रेरी का उपयोग करते हैं, इसलिए उनके लिए आपको कुछ भी इंस्टॉल नहीं करना होगा। यदि आपके
  इंटरप्रेटर का नाम अलग है, तो `PYTHON` पर्यावरण चर सेट करें, उदाहरण के
  लिए `$env:PYTHON = "python3"`.

प्रोजेक्ट में निर्धारित है `io.modelcontextprotocol.sdk:mcp` 2.2.0, `slf4j-simple`
लॉग के लिए 2.0.20, और JUnit 6.1.3।

## परीक्षण चलाएँ

इस फ़ोल्डर से:

```powershell
mvn -B -ntp verify
```

अपेक्षा करें `Tests run: 19, Failures: 0, Errors: 0, Skipped: 0` और
`BUILD SUCCESS` लगभग 20 सेकंड में। हर परीक्षण अपनी peer प्रक्रिया शुरू करता है
और परीक्षण समाप्त होने पर उसे रोक देता है। कोई एक class चलाने के लिए जोड़ें
`-Dtest=SilentDowngradeTest`.

चलने पर जानबूझकर कुछ SDK लॉग पंक्तियाँ भी छपती हैं। ये अपेक्षित हैं:

- `DiscoverResult: missing required fields during deserialization;
  substituting defaults`: एक legacy peer ने probe का उत्तर दिया `{}`.
- `Ignoring a malformed message from the server` और
  `Error processing inbound message for line: <html>502 Bad Gateway</html>`:
  garbage peer, जैसा कि पहले modern और फिर legacy transport में दिखाई दिया।
- `Tool call result validation failed`: legacy client ने अस्वीकार किया
  `--bad-output`.
- `MCP server process failed with code 1`: Windows यह exit code रिपोर्ट करता है
  जब legacy client किसी peer को रोकता है।

## suite कैसे काम करता है

suite में MCP server शामिल नहीं है। परीक्षण Python peers शुरू करते हैं
से `../python` के साथ `python -u <peer>.py`:

<!-- markdownlint-disable MD013 -->
| Peer | यह क्या है |
| --- | --- |
| `auth_error_peer.py` | एक सख्त 2026-07-28 stdio server। `get_forecast` को इसकी आवश्यकता है `WEATHER_TOKEN=let-me-in`, अन्यथा यह लौटाता है `-32010`। यह उत्तर देता है `initialize` के साथ `-32022`। token के साथ, यह modern peer है। |
| `legacy_peer.py` | एक स्थिर 2025-11-25 stdio server। `--discover-error` चुनता है कि वह कैसे उत्तर देता है `server/discover`: `-32601`, `-32602`, `-32000`, `{}`, या मौन रहता है। |
| `broken_peer.py` | एक निष्क्रिय peer जो मौन रहता है या garbage लिखता है। |
| `http_peer.py` | एक स्थिर 2025-11-25 Streamable HTTP server जो उत्तर देता है `server/discover` 400, 401 या 403 के साथ। |
<!-- markdownlint-enable MD013 -->

में मौजूद classes `src/main/java/com/microsoft/mcp/sample/migration` प्रयोगशाला का काम करती हैं:
—

- `Negotiator` कनेक्शन नीति है। यह modern client के ज़रिए `server/discover`
  से probe करता है और उत्तर से युग का निर्णय लेता है। यह
  केवल तभी legacy client पर वापस जाता है जब `Options.allowLegacy()` सत्य हो।
  `Options.strict()` कभी fallback नहीं करता।
- `RecordingTransport` और `RecordingLegacyTransport` SDK के अपने
  transports को लपेटते हैं और हर JSON-RPC संदेश को एक `WireTrace`.
- `RevisionProof.prove()` से दर्ज trace के आधार पर अकेले यह तय करता है कि कौन-सा revision चला।
  `requireModern()` त्रुटि देता है `SilentDowngrade` जब तक trace में
  सफल `server/discover` और बाद के हर अनुरोध में `2026-07-28`
  न हो `_meta`। इसे CI guard के रूप में इस्तेमाल करें।
- `Exercise.tryTool()` और `tryResources()` लौटाते हैं `Outcome`:
  `unsupported` जब peer कोई capability घोषित नहीं करता या कोई tool सूचीबद्ध नहीं करता
  (तो कुछ भी नहीं भेजा जाता), `failed` जब कोई अनुरोध भेजा गया और विफल हुआ, या `ok`.
- `NegotiationException` में नीति के हर परिणाम के लिए एक subclass है:
  `DowngradeRefused`, `NoMutualVersion`, `ModernPeer`, `PermissionDenied`,
  `PeerUnavailable`, और `SilentDowngrade`। परीक्षण केवल यह नहीं, बल्कि प्रकार की पुष्टि करते हैं
  कि कुछ विफल हुआ।

### wire कैसे रिकॉर्ड किया जाता है

दोनों SDK clients ऐसा transport लेते हैं जिसे आप बनाकर पास करते हैं। modern
`McpClientTransport` में एक method है, `exchange()`इसलिए `RecordingTransport`
अनुरोध को वास्तविक transport को सौंपने से पहले हर अनुरोध दर्ज करता है, और
वापस आने वाले हर संदेश को दर्ज करता है। `RecordingLegacyTransport` ऐसा ही
legacy के लिए भी करता है `sendMessage()` और `connect()` methods।

client द्वारा भेजा गया हर संदेश wrapper से होकर गुजरता है, इसलिए भेजे गए
methods की सूची पूरी है। जब कोई परीक्षण यह पुष्टि करता है कि client ने ठीक
`server/discover`, `tools/list`और `tools/call`भेजा, तो इससे साबित होता है कि कोई
`initialize` नहीं भेजा गया। peer का सहयोग करना आवश्यक नहीं है।

## हर परीक्षण क्या साबित करता है

परीक्षण के नाम इस तरह दिखाए गए हैं `Class.method`। हर class, Python class
में मौजूद [`test_migration.py`](../../../../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/test_migration.py) जिसके नाम का अंत
`Tests` की बजाय `Test`से होता है। उदाहरण के लिए, `StdioCompatibilityTest` का प्रतिबिंब है
`StdioCompatibilityTests`.

<!-- markdownlint-disable MD013 -->
| परीक्षण | यह क्या साबित करता है | नियम |
| --- | --- | --- |
| `StdioCompatibilityTest.discoverSuccessRunsModern` | modern peer के विरुद्ध, एक सख्त client बातचीत करके तय करता है `2026-07-28`। client ठीक `server/discover`, `tools/list`, `tools/call`भेजता है, इसलिए कोई `initialize`. `structuredContent` नहीं। यह `outputSchema`से मेल खाता है, और `requireModern()` सफल होता है। | दोनों युगों के साथ काम करने वाला client "**चाहिए** को किसी अन्य अनुरोध को भेजने से पहले probe के रूप में इस्तेमाल करे" `server/discover` — ([stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)) |
| `StdioCompatibilityTest.unsupportedVersionErrorRetriesWithoutFallback` | एक `-32022` जो सूचीबद्ध करता है `2026-07-28` SDK से दोबारा प्रयास करवाता है `server/discover` एक बार। परिणाम modern होता है, बिना fallback के, legacy की अनुमति होने पर भी। Stub transport का उपयोग करता है। | "client को **चाहिए** से पारस्परिक रूप से समर्थित संस्करण चुनना `supported` और अनुरोध फिर से भेजना" ([संस्करण-निर्धारण](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#protocol-version-negotiation)) |
| `StdioCompatibilityTest.noMutualVersionNeverFallsBack` | एक `-32022` जो केवल सूचीबद्ध करता है `2099-01-01` त्रुटि देता है `NoMutualVersion`, legacy की अनुमति होने पर भी। Stub का उपयोग करता है। | संस्करण-निर्धारण: "या यदि कोई संगत संस्करण मौजूद न हो तो उपयोगकर्ता को त्रुटि दिखाएँ"; stdio: " **नहीं** पर fallback करें `initialize`" |
| `StdioCompatibilityTest.otherModernErrorsNeverFallBack` | `-32020` और `-32021` त्रुटि दें `ModernPeer`। Stub का उपयोग करता है। | "एक पहचानी गई modern JSON-RPC त्रुटि ... किसी modern server की पहचान करती है" ([संस्करण-निर्धारण](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#backward-compatibility-with-initialization-based-versions)) |
| `StdioCompatibilityTest.unrecognizedLegacyRepliesFallBackWhenAllowed` | `-32601`, `-32602`, `-32000`, और `{}` सभी fallback करके जाते हैं `initialize` पर `2025-11-25` जब legacy की अनुमति हो। Trace `server/discover`, `initialize`, `notifications/initialized`, `tools/list`है, और `requireModern()` इसे इस रूप में अस्वीकार करता है `legacy`. | "Fallback **नहीं होना चाहिए** किसी एक विशिष्ट error code पर निर्भर" (stdio) |
| `StdioCompatibilityTest.silentPeerTimesOutThenFallsBackWhenAllowed` | 1-सेकंड की probe timeout के भीतर उत्तर न मिलने पर, अनुमति होने पर fallback होता है। सख्त client त्रुटि देता है `DowngradeRefused` ("server discovery का उत्तर नहीं मिला/1 सेकंड के भीतर") इसके बजाय। | "उचित समय-सीमा में उत्तर नहीं देता: server legacy है" (stdio) |
| `StdioCompatibilityTest.deadPeerFailsWithinTheBound` | मौन या garbage peer त्रुटि देता है `PeerUnavailable` 7 सेकंड के भीतर, fallback के बाद भी। Trace वैसा ही रहता है `unproven`. | अभ्यास: हर प्रतीक्षा की समय-सीमा तय करें |
| `SilentDowngradeTest.clientRequiringModernFailsLoudlyOnOldPeer` | एक सख्त client, इसके विरुद्ध `legacy_peer` (`-32601` और `-32000`) त्रुटि देता है `DowngradeRefused` इस संदेश के साथ: "server/discovery -32601 के साथ विफल हुआ (Method not found)। Peer 2025-11-25 वाला server हो सकता है, लेकिन इस client को 2026-07-28 की आवश्यकता है और यह initialize पर fallback नहीं करेगा।" केवल `server/discover` भेजा गया। | Legacy server के विरुद्ध modern client: "stdio पर, clients को **चाहिए** भेजना `server/discover` पहले ताकि विफलता निश्चित हो; फिर client उपयोगकर्ता को ऐसी त्रुटि दिखाता है जिस पर कार्रवाई की जा सके" ([संस्करण-निर्धारण](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#compatibility-matrix)) |
| `SilentDowngradeTest.sdkPinnedModeSkipsTheProbeSoTheTraceGuardCatchesIt` | एक सामान्य modern client, बिना probe के, भेजता है `tools/call` को `legacy_peer`। Peer इसे 2025 नियमों के तहत चलाता है, और SDK बिना किसी त्रुटि के forecast लौटाता है। केवल `requireModern()` ध्यान देता है: "trace में अप्रमाणित दिखता है: अनुरोधों के उत्तर मिले, लेकिन कोई handshake या discovery सफल नहीं हुआ"। | "probe करना अब भी **अनुशंसित है**: कुछ legacy servers ... युग-अस्पष्ट method को संसाधित करेंगे (जैसे `tools/call`) legacy अर्थ-विधान के तहत" (stdio) |
| `SilentDowngradeTest.legacyClientIsADeliberateChoice` | SDK का legacy client भेजता है `initialize` और `notifications/initialized` और इसे प्राप्त करता है `2025-11-25`। 2025 वाला व्यवहार आपको केवल वही package चुनने पर मिलता है। `requireModern()` फिर भी trace को इस रूप में अस्वीकार करता है `legacy`. | अभ्यास: downgrade को स्पष्ट विकल्प बनाएँ |
| `SilentDowngradeTest.traceGuardRejectsMixedEras` | ऐसा trace जिसमें दोनों `server/discover` और `initialize` सफल हुए, वह साबित करता है `conflict`, और `requireModern()` इसे अस्वीकार करता है। | अभ्यास: प्रयोगशाला का trace guard |
| `PermissionTest.permissionErrorOnTheProbeNeverFallsBack` | `-32010` probe पर (`--guard-discover`) त्रुटि देता है `PermissionDenied`, legacy की अनुमति होने पर भी। | विनिर्देश के शब्दों से प्रयोगशाला का जानबूझकर किया गया विचलन; देखें [fallback कब करना है, यह तय करें](../../README.md#decide-when-to-fall-back) |
| `PermissionTest.permissionErrorOnACallFailsWithoutDowngrading` | token के बिना, युग modern ही रहता है और `get_forecast` है `failed` इस संदेश के साथ: "JSON-RPC त्रुटि -32010: अनुमति अस्वीकृत: सेट करें WEATHER_TOKEN". `requireModern()` फिर भी सफल होता है। | अभ्यास: credentials ठीक करें, downgrade कभी न करें |
| `PermissionTest.http401And403NeverTriggerDowngrade` | probe पर HTTP 401 और 403 त्रुटि देते हैं `PermissionDenied`, और केवल `server/discover` भेजा गया। SDK का `McpHttpStatusException` challenge को बनाए रखता है `WWW-Authenticate` या (`resource_metadata=` — `insufficient_scope`). | अभ्यास: 401 और 403 आते हैं [प्राधिकरण से](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization), संस्करण-निर्धारण से नहीं |
| `PermissionTest.httpEmpty400FallsBackOnlyWhenAllowed` | खाली 400 एक सख्त क्लाइंट से त्रुटि फेंकवाता है `DowngradeRefused`. जब लीगेसी की अनुमति होती है, तो लीगेसी HTTP क्लाइंट उसी URL पर फ़ॉलबैक करता है, और `get_forecast` बिना किसी क्रेडेंशियल के भी काम करता है। इसलिए फ़ॉलबैक वैकल्पिक है। | “पर `400 Bad Request`, क्लाइंट **चाहिए** फ़ॉलबैक करने से पहले response body की जाँच करे”; “यदि body खाली है या पहचानी गई आधुनिक JSON-RPC त्रुटि नहीं है, तो फ़ॉलबैक करें `initialize`" ([स्ट्रीम करने योग्य HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#backward-compatibility)) |
| `OutputSchemaTest.structuredContentMatchesTheOutputSchema` | मान्य `structuredContent` है `ok` दोनों युगों में। | सर्वर **ज़रूरी है** कि वे इस स्कीमा के अनुरूप संरचित परिणाम दें” ([टूल्स](https://modelcontextprotocol.io/specification/2026-07-28/server/tools#output-schema)) |
| `OutputSchemaTest.structuredContentThatBreaksTheSchemaIsRejected` | के साथ `--bad-output`, आधुनिक क्लाइंट खराब सामग्री को बिना जाँचे लौटा देता है, इसलिए `Exercise` उसकी पुष्टि करता है और यह बताता है `failed` (“अमान्य संरचित सामग्री: ...”)। लीगेसी क्लाइंट इसे स्वयं अस्वीकार करता है (“टूल कॉल परिणाम की पुष्टि विफल रही”)। खराब सामग्री वायर पर मौजूद है, इसलिए टूल चला था। | क्लाइंट **चाहिए** कि वे इस स्कीमा के विरुद्ध संरचित परिणामों की पुष्टि करें” (टूल्स) |
| `UnsupportedFeatureTest.unsupportedFeatureIsReportedNotFailed` | दोनों युगों में, `resources` और `get_alerts` टूल `unsupported`हैं। कनेक्ट होने के बाद, भेजा जाने वाला एकमात्र अनुरोध है `tools/list`; न तो `resources/list` और न ही `tools/call` बाहर भेजा जाता है। | व्यावहारिक सीख: असमर्थित और विफल के लिए अलग-अलग सुधार चाहिए; देखें [असमर्थित का अर्थ विफल नहीं है](../../README.md#unsupported-isnt-failed) |
| `TraceTest.committedTracesProveOldAndNew` | Java ट्रेस गार्ड, में दिए गए ट्रांसक्रिप्ट पर Python वाले से सहमत है `../python/traces`: `before` है `legacy` पर `2025-11-25`, `after` बिना `requireModern()` के पास होता है `initialize`और `fallback` होता है `legacy` के बाद `-32601` प्रोब उत्तर। | व्यावहारिक सीख: हर भाषा को एक ही ट्रांसक्रिप्ट के विरुद्ध जाँचें |
<!-- markdownlint-enable MD013 -->

## देखा गया SDK व्यवहार

ये 2026-12-05 को Java SDK 2.2.0, JDK
25.0.5.1+2, Maven 3.9.11 और Windows पर Python 3.13.14 के साथ किए गए परीक्षणों से प्राप्त हैं।

- **कोई स्वचालित फ़ॉलबैक नहीं.** आधुनिक क्लाइंट कभी नहीं भेजता `initialize`, और
  आप इसकी संस्करण सूची नहीं बदल सकते: `protocolVersions()` बिल्डर विधि
  पैकेज-निजी है (`McpClient.java` L165), और सूची का डिफ़ॉल्ट मान है
  `[2026-07-28]` (L91)। लीगेसी क्लाइंट हमेशा भेजता है `initialize`। दोनों युगों का समर्थन करने के लिए, आपका कोड क्लाइंट चुनता है, जैसा कि
  भी करता है। `Negotiator` है
- **कोई स्वचालित प्रोब नहीं.** आधुनिक क्लाइंट कॉल करता है `server/discover` केवल तभी जब
  आप कॉल करते हैं `discover()`। इसके बिना, किसी पुराने पीयर को किया गया कॉल सफल हो सकता है
  बिना बताए, जैसा कि `sdkPinnedModeSkipsTheProbeSoTheTraceGuardCatchesIt` दिखाता है।
- **अनुपस्थित `resultType` के रूप में गिना जाता है `complete`.** 2025 के उत्तर में
  `resultType`नहीं है, और आधुनिक क्लाइंट इसे स्वीकार करता है।
  [पाठ 18 की Java README](../../../18-multi-round-trip/solution/java/README.md#what-the-java-sdk-does-and-doesnt-do-here)
  इसी कमी का वर्णन करती है।
- **एक `{}` उत्तर का डिकोड होकर रूप बनता है `DiscoverResult`.** SDK डिफ़ॉल्ट मान भर देता है
  और चेतावनी लॉग करता है। `Negotiator` कच्चे उत्तर की जाँच करता है कि उसमें
  `supportedVersions`मौजूद है या नहीं, इसलिए `{}` को लीगेसी माना जाता है।
- **आधुनिक क्लाइंट जाँच नहीं करता `outputSchema`.** `Exercise` पुष्टि करता है
  `structuredContent` SDK के अपने `JsonSchemaValidator`
  (`McpJsonDefaults.getSchemaValidator()`).
- **लीगेसी क्लाइंट जाँच करता है `outputSchema`** जब आप चालू करते हैं
  `enableCallToolSchemaCaching(true)`। फिर यह त्रुटि फेंकता है
  `IllegalArgumentException` (“टूल कॉल परिणाम की पुष्टि विफल रही”)।
  कैशिंग चालू होने पर, यह भी भेजता है `tools/list` के अंदर `initialize()`, इसी वजह से
  फ़ॉलबैक ट्रेस का अंत होता है `tools/list`.
- **`-32022` एक बार फिर प्रयास किया जाता है** क्लाइंट के उन संस्करणों में से पहले के साथ जो
  त्रुटि की `supported` सूची में शामिल होता है। अन्यथा क्लाइंट त्रुटि फेंकता है
  `McpException`. `-32021` के रूप में आता है `McpMissingClientCapabilityException`,
  का एक उपवर्ग `McpException`.
- **HTTP त्रुटियों का विवरण बना रहता है.** `McpHttpStatusException` में है
  `statusCode()`, `headers()`, और `body()`, इसलिए आप पढ़ सकते हैं
  `WWW-Authenticate` चुनौती और प्रमाणीकरण प्रक्रिया शुरू कर सकते हैं।
- **आधुनिक stdio ट्रांसपोर्ट उन पंक्तियों को छोड़ देता है जो JSON-RPC नहीं हैं**, इसलिए
  खराब पीयर किसी मौन पीयर जैसा दिखता है: प्रोब का अंत होता है
  `McpTimeoutException`.
- **stdio फ़ॉलबैक पीयर को फिर से शुरू करता है.** दोनों क्लाइंट एक ही
  ट्रांसपोर्ट साझा नहीं करते, इसलिए लीगेसी क्लाइंट एक नई प्रक्रिया शुरू करता है। HTTP पर, यह
  उसी URL का फिर से उपयोग करता है।

## अपेक्षित असमर्थित सुविधाएँ

ये ऐसी सुविधाएँ हैं जो Java SDK 2.2.0 उपलब्ध नहीं कराता। परीक्षण इन्हें
विफलताओं के बजाय अपेक्षित मानते हैं:

- **स्वचालित दो-युग मोड.** Python का `mode="auto"` और TypeScript का
  `versionNegotiation: { mode: 'auto' }` Java में कोई समकक्ष नहीं है;
  इसका प्रमाण यहाँ है [देखा गया SDK व्यवहार](#observed-sdk-behavior)। इसलिए
  Python के `test_sdk_auto_mode_downgrades_on_a_bare_401` का Java में
  कोई समकक्ष नहीं है: डाउनग्रेड करने का कोई स्वचालित मोड नहीं है।
- **आधुनिक क्लाइंट पर प्रोटोकॉल संस्करण चुनना.**
- **आधुनिक क्लाइंट पर आउटपुट-स्कीमा की पुष्टि.** `Exercise` ऐसा करता है।
- **अनुपस्थित को अस्वीकार करना `resultType`.** डिकोड किया गया परिणाम यह नहीं बताता
  कि फ़ील्ड अनुपस्थित था या नहीं, इसलिए ट्रेस गार्ड ही एकमात्र जाँच है।
- **एक्सटेंशन, जिनमें Tasks भी शामिल हैं.** देखें
  [कार्ड](../../cards/java.md#tier-and-extensions).

## LangChain4j नहीं, आधिकारिक SDK

यह सुइट उपयोग करता है `io.modelcontextprotocol.sdk:mcp`, आधिकारिक Java SDK, जो चलता है
पर [SDK सूची](https://modelcontextprotocol.io/docs/sdk)। LangChain4j
आधिकारिक MCP SDK नहीं है, और LangChain4j का उदाहरण 2026-07-28 के अनुरूपता को नहीं दर्शाता
। Spring AI 2.1.0 आधिकारिक SDK पर आधारित है, लेकिन यह लीगेसी प्रोटोकॉल पर ही रहता है
जब तक आप सेट न करें `protocol: MODERN`; देखें
[कार्ड](../../cards/java.md#choose-the-library).

## असत्यापित

- **नमूना CI.** फ़ोल्डर पंजीकृत है `.github/samples.json`, और
  `python .github/scripts/samples_ci.py --run` स्थानीय रूप से सफल रहा (19 परीक्षण).
  यह अभी तक GitHub Actions में नहीं चला है। पीयर शुरू करने के लिए Maven जॉब को
  रनर पर Python की ज़रूरत है।
- **macOS और Linux.** केवल Windows पर चलाया गया। पीयर और टाइमआउट
  OS पर निर्भर नहीं करते, लेकिन लॉग की पंक्तियाँ अलग हो सकती हैं।
- **Spring AI `protocol: MODERN`.** यह सुइट सीधे SDK का उपयोग करता है।
- **`-32022`, `-32020`, और `-32021` किसी वास्तविक पीयर से.** कोई भी स्थिर पीयर उन्हें नहीं भेजता
  है, इसलिए ये परीक्षण स्टब ट्रांसपोर्ट का उपयोग करते हैं।
- **HTTP 5xx, 405, 3xx और HTTP टाइमआउट.** `Negotiator` को मानता है
  सेवा-बाधा (`PeerUnavailable`), लेकिन कोई स्थिर पीयर उन्हें नहीं भेजता, इसलिए कोई परीक्षण उनकी
  जाँच नहीं करता।
- **ट्रेस में खराब पंक्ति.** आधुनिक stdio ट्रांसपोर्ट उसे छोड़ देता है
  इससे पहले कि `RecordingTransport` उसे देखे, इसलिए ट्रेस उसे नहीं दिखा सकता।
- **`modern_peer.py`.** इसके लिए Python SDK चाहिए। यह सुइट उपयोग करता है
  मानक लाइब्रेरी `auth_error_peer.py` और टोकन को आधुनिक पीयर के रूप में, इसलिए
  Python के लिए आपको कुछ भी इंस्टॉल नहीं करना पड़ता।
- **Python की अन्य जाँचें.** `RegistrationTests` एक Python सर्वर के
  `x-mcp-header` पंजीकरण की जाँच करती हैं, और
  `test_fresh_captures_match_the_committed_traces` ट्रांसक्रिप्ट को फिर से रिकॉर्ड करती हैं
  Python SDK के साथ। यह सुइट केवल क्लाइंट-साइड है और इसमें ये दोनों नहीं हैं।

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
इस दस्तावेज़ का अनुवाद AI अनुवाद सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) का उपयोग करके किया गया है। जबकि हम सटीकता के लिए प्रयास करते हैं, कृपया ध्यान दें कि स्वचालित अनुवादों में त्रुटियाँ या अशुद्धियाँ हो सकती हैं। मूल दस्तावेज़ अपनी मूल भाषा में ही प्रामाणिक स्रोत माना जाना चाहिए। महत्वपूर्ण जानकारी के लिए, पेशेवर मानव अनुवाद की सिफारिश की जाती है। इस अनुवाद के उपयोग से उत्पन्न किसी भी गलतफहमी या गलत व्याख्या के लिए हम उत्तरदायी नहीं हैं।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->