# Java में पुराने-peer का अभ्यास

> यह पाठ लक्षित करता है [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

यह पुराने-peer अभ्यास का Java संस्करण है/आधुनिक-peer अभ्यास। आप
आधिकारिक
[MCP Java SDK 2.2.0](https://github.com/modelcontextprotocol/java-sdk/releases/tag/v2.2.0)
को उन्हीं स्थिर peers से जोड़ते हैं जिन्हें [Python समाधान](../python/README.md) इस्तेमाल करता है,
फिर वायर से साबित करते हैं कि कौन-सा protocol revision चला। इसमें केवल मुख्य सुविधाएँ शामिल हैं
Java के लिए कोई extension अभ्यास नहीं हैं।

Java SDK 2.2.0 में स्वचालित fallback नहीं है। इसका आधुनिक client
(`io.modelcontextprotocol.modern.client`) केवल 2026-07-28 बोलता है और कभी नहीं
भेजता `initialize`। इसका legacy client (`io.modelcontextprotocol.client`)
2025 revisions बोलता है और हमेशा शुरुआत करता है `initialize`से। इनमें से कोई भी
दूसरे पर स्विच नहीं करता। इसलिए यह समाधान downgrade को स्पष्ट,
वैकल्पिक विकल्प बनाता है, और परीक्षण दिखाते हैं कि 2026-07-28 की आवश्यकता वाला client
पुराने peer पर चुपचाप 2025-11-25 चलाने के बजाय साफ़ तौर पर विफल होता है।

पहले पढ़ें [पाठ](../../README.md) और
[Java migration card](../../cards/java.md) । इनमें वे नियम समझाए गए हैं जिन्हें यह
suite जाँचता है।

## पूर्वापेक्षाएँ

- Temurin JDK 25 (25.0.5.1+2 के साथ जाँचा गया) और Maven 3.9.x (जाँचा गया
  3.9.11).
- Python 3.10 या बाद का संस्करण `PATH` पर `python`के रूप में। Peers केवल
  Python की standard library का उपयोग करते हैं, इसलिए उनके लिए आपको कुछ भी इंस्टॉल नहीं करना होगा। यदि आपके
  interpreter का नाम अलग है, तो `PYTHON` environment variable सेट करें, उदाहरण
  के लिए `$env:PYTHON = "python3"`.

परियोजना में निर्धारित है `io.modelcontextprotocol.sdk:mcp` 2.2.0, `slf4j-simple`
लॉग के लिए 2.0.20 और JUnit 6.1.3।

## परीक्षण चलाएँ

इस फ़ोल्डर से:

```powershell
mvn -B -ntp verify
```

अपेक्षा करें `Tests run: 19, Failures: 0, Errors: 0, Skipped: 0` और
`BUILD SUCCESS` लगभग 20 सेकंड में। हर परीक्षण अपनी peer प्रक्रिया शुरू करता है
और परीक्षण समाप्त होने पर उसे रोक देता है। कोई एक class चलाने के लिए जोड़ें
`-Dtest=SilentDowngradeTest`.

चलाने पर जानबूझकर SDK की कुछ log lines भी दिखाई जाती हैं। ये अपेक्षित हैं:

- `DiscoverResult: missing required fields during deserialization;
  substituting defaults`: legacy peer ने probe का उत्तर `{}`.
- `Ignoring a malformed message from the server` और
  `Error processing inbound message for line: <html>502 Bad Gateway</html>`:
  garbage peer ने दिया, जैसा कि पहले modern और फिर legacy transport ने देखा।
- `Tool call result validation failed`: legacy client ने अस्वीकार किया
  `--bad-output`.
- `MCP server process failed with code 1`: Windows यह exit code दिखाता है
  जब legacy client किसी peer को रोकता है।

## यह suite कैसे काम करती है

इस suite में MCP server शामिल नहीं है। परीक्षण Python peers शुरू करते हैं
से `../python` के साथ `python -u <peer>.py`:

<!-- markdownlint-disable MD013 -->
| Peer | यह क्या है |
| --- | --- |
| `auth_error_peer.py` | एक सख़्त 2026-07-28 stdio server। `get_forecast` को चाहिए `WEATHER_TOKEN=let-me-in`या यह लौटाता है `-32010`। यह उत्तर देता है `initialize` के साथ `-32022`। Token के साथ, यह आधुनिक peer है। |
| `legacy_peer.py` | एक स्थिर 2025-11-25 stdio server। `--discover-error` तय करता है कि यह कैसे उत्तर देता है `server/discover`: `-32601`, `-32602`, `-32000`, `{}`या चुप रहता है। |
| `broken_peer.py` | एक बंद peer जो चुप रहता है या garbage लिखता है। |
| `http_peer.py` | एक स्थिर 2025-11-25 Streamable HTTP server, जो उत्तर देता है `server/discover` 400, 401 या 403 के साथ। |
<!-- markdownlint-enable MD013 -->

में मौजूद classes `src/main/java/com/microsoft/mcp/sample/migration` प्रयोगशाला का काम
करती हैं:

- `Negotiator` connection policy है। यह `server/discover`
  के ज़रिए modern client से probe करता है और उत्तर के आधार पर युग तय करता है। यह केवल तभी
  legacy client पर वापस जाता है जब `Options.allowLegacy()` true हो।
  `Options.strict()` कभी fallback नहीं करता।
- `RecordingTransport` और `RecordingLegacyTransport` SDK के अपने
  transports को wrap करते हैं और हर JSON-RPC message को एक `WireTrace`.
- `RevisionProof.prove()` से दर्ज करते हैं और केवल trace से तय करता है कि कौन-सा revision चला।
  `requireModern()` त्रुटि देता है `SilentDowngrade` जब तक trace में कोई
  सफल `server/discover` और उसके बाद के हर अनुरोध में `2026-07-28`
  न हो `_meta`। इसे CI guard के रूप में इस्तेमाल करें।
- `Exercise.tryTool()` और `tryResources()` लौटाते हैं `Outcome`:
  `unsupported` जब peer किसी capability या tool की सूची का विज्ञापन नहीं करता
  (कुछ नहीं भेजा जाता), `failed` जब अनुरोध भेजा गया और विफल हुआ, या `ok`.
- `NegotiationException` में policy के प्रत्येक परिणाम के लिए एक subclass है:
  `DowngradeRefused`, `NoMutualVersion`, `ModernPeer`, `PermissionDenied`,
  `PeerUnavailable`, और `SilentDowngrade`। परीक्षण केवल यह नहीं, बल्कि प्रकार की पुष्टि करते हैं
  कि कुछ विफल हुआ।

### वायर रिकॉर्ड कैसे होता है

दोनों SDK clients ऐसा transport लेते हैं जिसे आप बनाकर पास करते हैं। आधुनिक
`McpClientTransport` में एक method है, `exchange()`इसलिए `RecordingTransport`
अनुरोध को वास्तविक transport तक पहुँचाने से पहले हर अनुरोध रिकॉर्ड करता है, और
वापस आने वाले हर message को रिकॉर्ड करता है। `RecordingLegacyTransport` legacy के लिए भी
यही करता है `sendMessage()` और `connect()` methods।

client द्वारा भेजा गया हर message wrapper से होकर गुजरता है, इसलिए भेजे गए
methods की सूची पूरी है। जब कोई परीक्षण पुष्टि करता है कि client ने ठीक
`server/discover`, `tools/list`, और `tools/call`भेजा, तो यह साबित होता है कि कोई
`initialize` नहीं गया। Peer को सहयोग करने की ज़रूरत नहीं है।

## हर परीक्षण क्या साबित करता है

परीक्षण के नाम इस रूप में दिखाए गए हैं `Class.method`। हर class Python class की ही प्रतिकृति है
में [`test_migration.py`](../../../../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/test_migration.py) जिसके नाम का अंत
`Tests` के बजाय `Test`से होता है। उदाहरण के लिए, `StdioCompatibilityTest` की प्रतिकृति है
`StdioCompatibilityTests`.

<!-- markdownlint-disable MD013 -->
| परीक्षण | यह क्या साबित करता है | नियम |
| --- | --- | --- |
| `StdioCompatibilityTest.discoverSuccessRunsModern` | आधुनिक peer के विरुद्ध, एक सख़्त client बातचीत करता है `2026-07-28`। Client ठीक `server/discover`, `tools/list`, `tools/call`भेजता है, इसलिए कोई `initialize`. `structuredContent` से मेल खाता है `outputSchema`और `requireModern()` सफल होता है। | दोनों युगों का समर्थन करने वाला client "**चाहिए** किसी भी अन्य अनुरोध को भेजने से पहले `server/discover` के साथ probe करना चाहिए" ([stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)) |
| `StdioCompatibilityTest.unsupportedVersionErrorRetriesWithoutFallback` | एक `-32022` जो सूचीबद्ध करता है `2026-07-28` SDK से दोबारा प्रयास करवाता है `server/discover` एक बार। परिणाम आधुनिक होता है और कोई fallback नहीं होता, भले ही legacy की अनुमति हो। Stub transport का उपयोग करता है। | "Client को **चाहिए** से पारस्परिक रूप से समर्थित version चुनना `supported` और अनुरोध फिर से आज़माना चाहिए" ([versioning](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#protocol-version-negotiation)) |
| `StdioCompatibilityTest.noMutualVersionNeverFallsBack` | एक `-32022` जो केवल `2099-01-01` त्रुटि देता है `NoMutualVersion`, भले ही legacy की अनुमति हो। Stub का उपयोग करता है। | Versioning: "यदि कोई संगत version मौजूद न हो तो उपयोगकर्ता को त्रुटि दिखाएँ"; stdio: " **नहीं** पर वापस जाएँ `initialize`" |
| `StdioCompatibilityTest.otherModernErrorsNeverFallBack` | `-32020` और `-32021` त्रुटि देता है `ModernPeer`। Stub का उपयोग करता है। | "एक पहचानी गई modern JSON-RPC त्रुटि ... किसी modern server की पहचान करती है" ([versioning](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#backward-compatibility-with-initialization-based-versions)) |
| `StdioCompatibilityTest.unrecognizedLegacyRepliesFallBackWhenAllowed` | `-32601`, `-32602`, `-32000`, और `{}` सभी वापस जाते हैं `initialize` पर `2025-11-25` जब legacy की अनुमति हो। Trace `server/discover`, `initialize`, `notifications/initialized`, `tools/list`है, और `requireModern()` इसे अस्वीकार करता है `legacy`. | "Fallback **नहीं होना चाहिए** किसी एक विशिष्ट error code पर निर्भर" (stdio) |
| `StdioCompatibilityTest.silentPeerTimesOutThenFallsBackWhenAllowed` | 1 सेकंड के probe timeout के भीतर उत्तर न मिलने पर, अनुमति होने पर fallback होता है। सख़्त client त्रुटि देता है `DowngradeRefused` ("server से कोई उत्तर नहीं/1 सेकंड में discover करने के लिए") इसके बजाय। | "उचित समय-सीमा के भीतर उत्तर नहीं देता: server legacy है" (stdio) |
| `StdioCompatibilityTest.deadPeerFailsWithinTheBound` | चुप या garbage भेजने वाला peer त्रुटि देता है `PeerUnavailable` 7 सेकंड के भीतर, fallback के बाद भी। Trace बना रहता है `unproven`. | अभ्यास: हर प्रतीक्षा की समय-सीमा तय करें |
| `SilentDowngradeTest.clientRequiringModernFailsLoudlyOnOldPeer` | के विरुद्ध सख़्त client `legacy_peer` (`-32601` और `-32000`) त्रुटि देता है `DowngradeRefused` इस संदेश के साथ "server/discover -32601 के साथ विफल हुआ (Method not found)। Peer 2025-11-25 server हो सकता है, लेकिन इस client को 2026-07-28 चाहिए और यह initialize पर fallback नहीं करेगा।" केवल `server/discover` भेजा गया। | Legacy server के विरुद्ध modern client: "stdio पर, clients को **चाहिए** भेजना `server/discover` ताकि विफलता निश्चित हो; फिर client उपयोगकर्ता को कार्रवाई योग्य त्रुटि दिखाता है" ([versioning](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#compatibility-matrix)) |
| `SilentDowngradeTest.sdkPinnedModeSkipsTheProbeSoTheTraceGuardCatchesIt` | बिना probe वाला एक साधारण modern client, भेजता है `tools/call` को `legacy_peer`। Peer इसे 2025 के नियमों के तहत चलाता है और SDK बिना किसी त्रुटि के forecast लौटा देता है। केवल `requireModern()` यह नोट करता है: "trace में अप्रमाणित दिखता है: अनुरोधों के उत्तर मिले, लेकिन handshake या discovery सफल नहीं हुआ"। | "probe करना अब भी **अनुशंसित है**: कुछ legacy servers ... युग-अस्पष्ट method को संसाधित करेंगे (जैसे `tools/call`) legacy semantics के तहत" (stdio) |
| `SilentDowngradeTest.legacyClientIsADeliberateChoice` | SDK का legacy client भेजता है `initialize` और `notifications/initialized` और इसे मिलता है `2025-11-25`। 2025 का उपयोग आप केवल तभी करते हैं जब वह package चुनते हैं। `requireModern()` फिर भी trace को इस रूप में अस्वीकार करता है `legacy`. | अभ्यास: downgrade को स्पष्ट विकल्प बनाएँ |
| `SilentDowngradeTest.traceGuardRejectsMixedEras` | ऐसा trace जिसमें दोनों `server/discover` और `initialize` सफल हुए हों, यह साबित करता है `conflict`, और `requireModern()` इसे अस्वीकार करता है। | अभ्यास: प्रयोगशाला का trace guard |
| `PermissionTest.permissionErrorOnTheProbeNeverFallsBack` | `-32010` probe पर (`--guard-discover`) त्रुटि देता है `PermissionDenied`, भले ही legacy की अनुमति हो। | यह प्रयोगशाला specification के अक्षरशः निर्देश से जानबूझकर अलग है; देखें [तय करें कि fallback कब करना है](../../README.md#decide-when-to-fall-back) |
| `PermissionTest.permissionErrorOnACallFailsWithoutDowngrading` | Token के बिना, युग modern ही रहता है और `get_forecast` है `failed` "JSON-RPC error -32010: Permission denied: सेट करें WEATHER_TOKEN". `requireModern()` फिर भी सफल होता है। | अभ्यास: credentials ठीक करें, downgrade कभी न करें |
| `PermissionTest.http401And403NeverTriggerDowngrade` | Probe पर HTTP 401 और 403 त्रुटि देते हैं `PermissionDenied`, और केवल `server/discover` भेजा गया। SDK का `McpHttpStatusException` बरकरार रखता है `WWW-Authenticate` चुनौती (`resource_metadata=` या `insufficient_scope`). | अभ्यास: 401 और 403 आते हैं [authorization](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)से, versioning से नहीं |
| `PermissionTest.httpEmpty400FallsBackOnlyWhenAllowed` | एक खाली 400 के कारण strict क्लाइंट अपवाद फेंकता है `DowngradeRefused`. जब legacy की अनुमति होती है, तो legacy HTTP क्लाइंट उसी URL पर fallback करता है, और `get_forecast` बिना किसी credentials के भी काम करता है। इसलिए fallback वैकल्पिक है। | "इसके मामले `400 Bad Request`में, क्लाइंट **SHOULD** fallback करने से पहले response body का निरीक्षण करना चाहिए"; "यदि body खाली है या पहचानी गई modern JSON-RPC त्रुटि नहीं है, तो fallback करें `initialize`" ([Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#backward-compatibility)) |
| `OutputSchemaTest.structuredContentMatchesTheOutputSchema` | वैध `structuredContent` है `ok` दोनों युगों में। | "सर्वरों **MUST** ऐसे संरचित परिणाम देने चाहिए जो इस schema के अनुरूप हों" ([टूल](https://modelcontextprotocol.io/specification/2026-07-28/server/tools#output-schema)) |
| `OutputSchemaTest.structuredContentThatBreaksTheSchemaIsRejected` | के साथ `--bad-output`, आधुनिक क्लाइंट अमान्य सामग्री को बिना जांचे लौटाता है, इसलिए `Exercise` इसका सत्यापन करता है और रिपोर्ट करता है `failed` ("Invalid structured content: ..."). Legacy क्लाइंट इसे स्वयं अस्वीकार करता है ("Tool call result validation failed"). अमान्य सामग्री wire पर मौजूद है, इसलिए टूल वास्तव में चला। | "क्लाइंटों **SHOULD** इस schema के अनुसार संरचित परिणामों का सत्यापन करना चाहिए" (टूल) |
| `UnsupportedFeatureTest.unsupportedFeatureIsReportedNotFailed` | दोनों युगों में, `resources` और `get_alerts` टूल `unsupported`हैं। कनेक्ट होने के बाद भेजा जाने वाला एकमात्र अनुरोध है `tools/list`; न तो `resources/list` और न ही `tools/call` भेजा जाता है। | व्यवहार में: unsupported और failed के लिए अलग-अलग समाधान चाहिए; देखें [Unsupported, failed नहीं है](../../README.md#unsupported-isnt-failed) |
| `TraceTest.committedTracesProveOldAndNew` | Java trace guard, में मौजूद transcripts पर Python guard से सहमत है `../python/traces`: `before` है `legacy` पर `2025-11-25`, `after` पास होता है `requireModern()` बिना किसी `initialize`के, और `fallback` है `legacy` एक probe reply के `-32601` बाद। | व्यवहार में: हर भाषा को एक ही transcript के विरुद्ध जांचें |
<!-- markdownlint-enable MD013 -->

## देखा गया SDK व्यवहार

ये 2026-12-05 को Java SDK 2.2.0, JDK
25.0.5.1+2, Maven 3.9.11 और Windows पर Python 3.13.14 के साथ किए गए परीक्षणों से प्राप्त हुए हैं।

- **कोई स्वचालित fallback नहीं.** आधुनिक क्लाइंट कभी नहीं भेजता `initialize`, और
  आप इसकी version सूची नहीं बदल सकते: `protocolVersions()` builder method
  package-private है (`McpClient.java` L165)और सूची का default मान है
  `[2026-07-28]` (L91). Legacy क्लाइंट हमेशा भेजता है। दोनों युगों का `initialize`समर्थन करने के लिए,
  आपका कोड क्लाइंट चुनता है, जैसा कि `Negotiator` भी करता है।
- **कोई स्वचालित probe नहीं.** आधुनिक क्लाइंट कॉल करता है `server/discover` केवल तभी जब
  आप कॉल करते हैं `discover()`इसके बिना, पुराने peer को किया गया कॉल सफल हो सकता है
  बिना कोई सूचना दिए, जैसा कि `sdkPinnedModeSkipsTheProbeSoTheTraceGuardCatchesIt` दिखाता है।
- **अनुपस्थित `resultType` के रूप में गिना जाता है `complete`.** 2025 के reply में
  `resultType`नहीं है, और आधुनिक क्लाइंट उसे स्वीकार करता है।
  [पाठ 18 का Java README](../../../18-multi-round-trip/solution/java/README.md#what-the-java-sdk-does-and-doesnt-do-here)
  इसी कमी का वर्णन करता है।
- **एक `{}` reply का decode होकर यह बनता है `DiscoverResult`.** SDK default मान भर देता है
  और चेतावनी लॉग करता है। `Negotiator` मूल reply में जांचता है कि
  `supportedVersions`मौजूद है या नहीं, इसलिए `{}` को legacy माना जाता है।
- **आधुनिक क्लाइंट जांचता नहीं है `outputSchema`.** `Exercise` सत्यापन करता है
  `structuredContent` SDK के अपने `JsonSchemaValidator`
  (`McpJsonDefaults.getSchemaValidator()`).
- **Legacy क्लाइंट जांचता है `outputSchema`** जब आप चालू करते हैं
  `enableCallToolSchemaCaching(true)`. इसके बाद यह अपवाद फेंकता है
  `IllegalArgumentException` ("Tool call result validation failed"). जब
  caching चालू होती है, तो यह भी भेजता है `tools/list` के भीतर `initialize()`, इसीलिए
  fallback trace का अंत इससे होता है `tools/list`.
- **`-32022` को एक बार फिर आज़माया जाता है** क्लाइंट के उस version के साथ जो सबसे पहले ऐसा है
  जिसकी error की `supported` सूची में शामिल है। अन्यथा क्लाइंट अपवाद फेंकता है
  `McpException`. `-32021` के रूप में आता है `McpMissingClientCapabilityException`,
  का एक subclass `McpException`.
- **HTTP त्रुटियों का विवरण बना रहता है.** `McpHttpStatusException` में यह होता है
  `statusCode()`, `headers()`, और `body()`, इसलिए आप पढ़ सकते हैं
  `WWW-Authenticate` challenge और auth flow शुरू कर सकते हैं।
- **आधुनिक stdio transport उन पंक्तियों को हटा देता है जो JSON-RPC नहीं हैं**, इसलिए
  कचरा भेजने वाला peer भी ऐसा दिखता है मानो चुप हो: probe का अंत इससे होता है
  `McpTimeoutException`.
- **stdio fallback peer को फिर से शुरू करता है.** दोनों क्लाइंट एक ही
  transport साझा नहीं करते, इसलिए legacy क्लाइंट एक नई प्रक्रिया शुरू करता है। HTTP पर, यह
  URL का दोबारा उपयोग करता है।

## अपेक्षित रूप से unsupported

ये ऐसी सुविधाएँ हैं जो Java SDK 2.2.0 में उपलब्ध नहीं हैं। परीक्षण इन्हें
अपेक्षित मानते हैं, विफलताएँ नहीं:

- **स्वचालित दो-युग मोड.** Python के `mode="auto"` और TypeScript के
  `versionNegotiation: { mode: 'auto' }` का Java में कोई समकक्ष नहीं है;
  इसका प्रमाण यहां है [देखा गया SDK व्यवहार](#observed-sdk-behavior). इसलिए
  Python के `test_sdk_auto_mode_downgrades_on_a_bare_401` का Java में
  कोई समकक्ष नहीं है: downgrade करने के लिए कोई auto mode नहीं है।
- **आधुनिक क्लाइंट पर protocol version चुनना.**
- **आधुनिक क्लाइंट पर output-schema validation.** `Exercise` यही करता है।
- **अनुपस्थित को अस्वीकार करना `resultType`.** डिकोड किए गए परिणाम से यह पता नहीं चलता
  कि field अनुपस्थित था या नहीं, इसलिए trace guard ही एकमात्र जांच है।
- **Extensions, जिनमें Tasks भी शामिल हैं.** देखें
  [कार्ड](../../cards/java.md#tier-and-extensions).

## आधिकारिक SDK, LangChain4j नहीं

यह suite उपयोग करता है `io.modelcontextprotocol.sdk:mcp`, जो आधिकारिक Java SDK है
पर मौजूद [SDK सूची](https://modelcontextprotocol.io/docs/sdk). LangChain4j
आधिकारिक MCP SDK नहीं है, और LangChain4j का कोई नमूना 2026-07-28 के अनुरूपता को नहीं दर्शाता
. Spring AI 2.1.0 आधिकारिक SDK पर आधारित है, लेकिन यह तब तक
legacy protocol पर ही रहता है जब तक आप इसे सेट न करें `protocol: MODERN`; देखें
[कार्ड](../../cards/java.md#choose-the-library).

## असत्यापित

- **नमूना CI.** फ़ोल्डर पंजीकृत है `.github/samples.json`, और
  `python .github/scripts/samples_ci.py --run` स्थानीय रूप से पास हुआ (19 परीक्षण).
  इसे अभी तक GitHub Actions में नहीं चलाया गया है। peers शुरू करने के लिए Maven job को
  runner पर Python की आवश्यकता है।
- **macOS और Linux.** केवल Windows पर चलाया गया। peers और timeouts
  ऑपरेटिंग सिस्टम पर निर्भर नहीं करते, लेकिन लॉग की पंक्तियाँ अलग हो सकती हैं।
- **Spring AI `protocol: MODERN`.** यह suite सीधे SDK का उपयोग करता है।
- **`-32022`, `-32020`, और `-32021` किसी वास्तविक peer से.** कोई स्थिर peer उन्हें नहीं भेजता
  , इसलिए ये परीक्षण stub transport का उपयोग करते हैं।
- **HTTP 5xx, 405, 3xx और HTTP timeouts.** `Negotiator` को एक
  सेवा बाधित होने की स्थिति (`PeerUnavailable`)मानता है, लेकिन कोई स्थिर peer इन्हें नहीं भेजता, इसलिए कोई परीक्षण
  इनकी जांच नहीं करता।
- **trace में garbage वाली पंक्ति.** आधुनिक stdio transport इसे हटा देता है
  इससे पहले कि `RecordingTransport` इसे देख सके, इसलिए trace इसे दिखा नहीं सकता।
- **`modern_peer.py`.** इसके लिए Python SDK की आवश्यकता है। यह suite उपयोग करता है
  standard-library का `auth_error_peer.py` जिसमें token को modern peer के रूप में रखा जाता है, इसलिए
  Python के लिए आपको कुछ भी इंस्टॉल नहीं करना पड़ता।
- **Python की अन्य जांचें.** `RegistrationTests` Python server के
  `x-mcp-header` पंजीकरण की जांच करती हैं, और
  `test_fresh_captures_match_the_committed_traces` transcripts को फिर से रिकॉर्ड करती हैं
  Python SDK के साथ। यह suite केवल client की जांच करता है और इसमें ये दोनों नहीं हैं।

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
इस दस्तावेज़ का अनुवाद AI अनुवाद सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) का उपयोग करके किया गया है। जबकि हम सटीकता के लिए प्रयास करते हैं, कृपया ध्यान दें कि स्वचालित अनुवादों में त्रुटियाँ या अशुद्धियाँ हो सकती हैं। मूल दस्तावेज़ अपनी मूल भाषा में ही प्रामाणिक स्रोत माना जाना चाहिए। महत्वपूर्ण जानकारी के लिए, पेशेवर मानव अनुवाद की सिफारिश की जाती है। इस अनुवाद के उपयोग से उत्पन्न किसी भी गलतफहमी या गलत व्याख्या के लिए हम उत्तरदायी नहीं हैं।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->