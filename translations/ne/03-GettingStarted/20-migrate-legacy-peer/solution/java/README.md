# Java मा पुरानो-पियर अभ्यास

> यो पाठ लक्षित गर्छ [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

यो पाठमा पुरानो-पियर/आधुनिक-पियर अभ्यासको Java संस्करण छ। तपाईं
आधिकारिक
[MCP Java SDK 2.2.0](https://github.com/modelcontextprotocol/java-sdk/releases/tag/v2.2.0)
लाई उही स्थिर पियरहरूसँग [Python समाधान](../python/README.md) ले प्रयोग गर्छ,
त्यसपछि तारबाट कुन प्रोटोकल संशोधन चल्यो भनेर प्रमाणित गर्छ। यसले मुख्य सुविधाहरू
मात्र समेट्छ। Java का लागि extension अभ्यासहरू छैनन्।

Java SDK 2.2.0 मा स्वचालित fallback छैन। यसको आधुनिक client
(`io.modelcontextprotocol.modern.client`) 2026-07-28 मा मात्र संवाद गर्छ र कहिल्यै
पठाउँदैन `initialize`। यसको legacy client (`io.modelcontextprotocol.client`)
2025 का संशोधनहरूसँग संवाद गर्छ र सधैँ यसबाट सुरु गर्छ `initialize`। यीमध्ये कुनैले पनि
अर्कोमा परिवर्तन गर्दैन। त्यसैले यो समाधानले downgrade लाई स्पष्ट,
वैकल्पिक छनोट बनाउँछ, र परीक्षणहरूले 2026-07-28 आवश्यक ठान्ने client
पुरानो पियरमा चुपचाप 2025-11-25 चलाउनुको सट्टा स्पष्ट रूपमा असफल हुन्छ भन्ने देखाउँछन्।

पहिले [पाठ](../../README.md) र
[Java migration card](../../cards/java.md) पढ्नुहोस्। तिनले यस
suite ले जाँच्ने नियमहरू व्याख्या गर्छन्।

## पूर्वापेक्षाहरू

- Temurin JDK 25 (25.0.5.1+2 बाट जाँचिएको) र Maven 3.9.x (बाट जाँचिएको
  3.9.11).
- तपाईंको प्रणालीमा Python 3.10 वा पछिल्लो संस्करण `PATH` रूपमा `python`। पियरहरूले केवल
  Python को standard library प्रयोग गर्छन्, त्यसैले तिनका लागि केही स्थापना गर्नु पर्दैन। यदि तपाईंको
  interpreter को नाम फरक छ भने, यो `PYTHON` environment variable
  उदाहरणका लागि `$env:PYTHON = "python3"`.

परियोजनाले `io.modelcontextprotocol.sdk:mcp` 2.2.0, `slf4j-simple`
लगहरूका लागि 2.0.20 र JUnit 6.1.3 निश्चित गर्छ।

## परीक्षणहरू चलाउनुहोस्

यो फोल्डरबाट:

```powershell
mvn -B -ntp verify
```

अपेक्षा गर्नुहोस् `Tests run: 19, Failures: 0, Errors: 0, Skipped: 0` र
`BUILD SUCCESS` करिब 20 सेकेन्डमा। प्रत्येक परीक्षणले आफ्नै पियर प्रक्रिया सुरु गर्छ
र परीक्षण सकिँदा त्यसलाई बन्द गर्छ। एउटा class मात्र चलाउन, यो थप्नुहोस्
`-Dtest=SilentDowngradeTest`.

यो चलाउँदा केही SDK लग लाइनहरू पनि जानाजानी देखिन्छन्। यी अपेक्षित हुन्:

- `DiscoverResult: missing required fields during deserialization;
  substituting defaults`: legacy पियरले probe को जवाफ यसबाट दियो `{}`.
- `Ignoring a malformed message from the server` र
  `Error processing inbound message for line: <html>502 Bad Gateway</html>`:
  garbage पियर, पहिले आधुनिक र त्यसपछि legacy transport ले देखेअनुसार।
- `Tool call result validation failed`: legacy client ले अस्वीकार गरेको
  `--bad-output`.
- `MCP server process failed with code 1`: Windows ले यो exit code देखाउँछ
  जब legacy client ले पियर बन्द गर्छ।

## suite कसरी काम गर्छ

suite मा MCP server समावेश छैन। परीक्षणहरूले Python पियरहरू सुरु गर्छन्
बाट `../python` सहित `python -u <peer>.py`:

<!-- markdownlint-disable MD013 -->
| पियर | यसको काम |
| --- | --- |
| `auth_error_peer.py` | कडा 2026-07-28 stdio server। `get_forecast` आवश्यक हुन्छ `WEATHER_TOKEN=let-me-in`, नत्र यसले फर्काउँछ `-32010`। यसले जवाफ दिन्छ `initialize` सहित `-32022`। token हुँदा, यो आधुनिक पियर हो। |
| `legacy_peer.py` | स्थिर 2025-11-25 stdio server। `--discover-error` यसले जवाफ दिने तरिका छान्छ `server/discover`: `-32601`, `-32602`, `-32000`, `{}`, अथवा मौन रहन्छ। |
| `broken_peer.py` | मौन रहने वा garbage लेख्ने निष्क्रिय पियर। |
| `http_peer.py` | स्थिर 2025-11-25 Streamable HTTP server, जसले जवाफ दिन्छ `server/discover` 400, 401, वा 403 सहित। |
<!-- markdownlint-enable MD013 -->

मा रहेका classes `src/main/java/com/microsoft/mcp/sample/migration` प्रयोगशालाको काम
गर्छन्:

- `Negotiator` जडान नीति हो। यसले `server/discover`
  आधुनिक client मार्फत probe गर्छ र जवाफबाट युग निर्धारण गर्छ। यसले
  सत्य हुँदा मात्र legacy client मा `Options.allowLegacy()` फर्कन्छ।
  `Options.strict()` कहिल्यै fallback गर्दैन।
- `RecordingTransport` र `RecordingLegacyTransport` SDK का आफ्नै
  transport हरूलाई wrapper गर्छन् र प्रत्येक JSON-RPC सन्देशलाई एउटैमा अभिलेख गर्छन् `WireTrace`.
- `RevisionProof.prove()` केवल trace बाट कुन संशोधन चल्यो भनेर निर्धारण गर्छ।
  `requireModern()` त्रुटि दिन्छ `SilentDowngrade` जबसम्म trace ले एउटा
  सफल `server/discover` र त्यसपछिका प्रत्येक अनुरोधमा `2026-07-28`
  रहेको देखाउँदैन `_meta`। यसलाई CI guard का रूपमा प्रयोग गर्नुहोस्।
- `Exercise.tryTool()` र `tryResources()` फिर्ता गर्छन् `Outcome`:
  `unsupported` जब पियरले capability वा tool सूचीको विज्ञापन गर्दैन
  (केही पनि पठाइँदैन), `failed` जब अनुरोध पठाइयो र असफल भयो, वा `ok`.
- `NegotiationException` मा नीतिको प्रत्येक परिणामका लागि एउटा subclass छ:
  `DowngradeRefused`, `NoMutualVersion`, `ModernPeer`, `PermissionDenied`,
  `PeerUnavailable`, र `SilentDowngrade`। परीक्षणहरूले केही असफल भयो भन्ने मात्र होइन, प्रकार जाँच गर्छन्
  कि केही असफल भयो।

### तार कसरी अभिलेख गरिन्छ

दुवै SDK client ले तपाईंले बनाएर पठाएको transport लिन्छन्। आधुनिक
`McpClientTransport` मा एउटा method छ, `exchange()`त्यसैले `RecordingTransport`
वास्तविक transport मा अनुरोध पठाउनुअघि हरेक अनुरोध अभिलेख गर्छ, र
फर्केर आएको प्रत्येक सन्देश अभिलेख गर्छ। `RecordingLegacyTransport` ले
legacy `sendMessage()` का `connect()` method हरूमा पनि यही

गर्‍यो।
client ले पठाउने हरेक सन्देश wrapper बाट जान्छ, त्यसैले पठाइएका method हरूको सूची पूर्ण छ। जब कुनै परीक्षणले client ले ठ्याक्कै
`server/discover`, `tools/list`र `tools/call`पठायो भनेर पुष्टि गर्छ, यसले कुनै
`initialize` नपठाइएको प्रमाणित गर्छ। पियरले सहकार्य गर्नुपर्दैन।

## प्रत्येक परीक्षणले के प्रमाणित गर्छ

परीक्षणका नामहरू `Class.method`का रूपमा देखाइएका छन्। प्रत्येक class ले Python class
मा [`test_migration.py`](../../../../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/test_migration.py) जसको नाम
`Tests` को सट्टा `Test`मा अन्त्य हुन्छ, त्यसैसँग मेल खान्छ। उदाहरणका लागि, `StdioCompatibilityTest` सँग मेल खान्छ
`StdioCompatibilityTests`.

<!-- markdownlint-disable MD013 -->
| परीक्षण | यसले के प्रमाणित गर्छ | नियम |
| --- | --- | --- |
| `StdioCompatibilityTest.discoverSuccessRunsModern` | आधुनिक पियरविरुद्ध, कडा client ले सम्झौता गर्छ `2026-07-28`। client ले ठ्याक्कै `server/discover`, `tools/list`, `tools/call`पठाउँछ, त्यसैले कुनै `initialize`. `structuredContent` ले `outputSchema`सँग मेल खान्छ, र `requireModern()` उत्तीर्ण हुन्छ। | दुवै युगमा चल्ने client ले "**गर्नुपर्छ** पहिले probe गर्नु `server/discover` अरू कुनै अनुरोध पठाउनुअघि ([stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)) |
| `StdioCompatibilityTest.unsupportedVersionErrorRetriesWithoutFallback` | एउटा `-32022` सूची दिने `2026-07-28` ले SDK लाई `server/discover` एक पटक पुनः प्रयास गराउँछ। नतिजा आधुनिक हुन्छ र legacy अनुमति दिइएको भए पनि fallback हुँदैन। Stub transport प्रयोग गर्छ। | client ले **गर्नुपर्छ** बाट पारस्परिक रूपमा समर्थित संस्करण चयन गर्नु `supported` र अनुरोध पुनः प्रयास गर्नु ([versioning](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#protocol-version-negotiation)) |
| `StdioCompatibilityTest.noMutualVersionNeverFallsBack` | एउटा `-32022` केवल `2099-01-01` सूची दिने `NoMutualVersion`ले | फाल्छ, legacy अनुमति दिइएको भए पनि। Stub प्रयोग गर्छ। **Versioning: “कुनै मिल्दो संस्करण नभए प्रयोगकर्तालाई त्रुटि देखाउनुहोस्”; stdio: “** मा `initialize`" |
| `StdioCompatibilityTest.otherModernErrorsNeverFallBack` | `-32020` फर्किनुहोस् `-32021` र `ModernPeer`फाल्नुहोस् | ।” Stub प्रयोग गर्छ। ([“पहिचान गरिएको आधुनिक JSON-RPC त्रुटि ... ले आधुनिक server पहिचान गर्छ”](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#backward-compatibility-with-initialization-based-versions)) |
| `StdioCompatibilityTest.unrecognizedLegacyRepliesFallBackWhenAllowed` | `-32601`, `-32602`, `-32000`versioning `{}` , र `initialize` सबै यसमा फर्कन्छन् `2025-11-25` जब legacy अनुमति हुन्छ। Trace `server/discover`, `initialize`, `notifications/initialized`, `tools/list`छ, र `requireModern()` यसलाई `legacy`. | भनी अस्वीकार गर्छ **fallback** कुनै एउटा खास त्रुटि कोडमा आधारित हुनुहुँदैन (stdio) |
| `StdioCompatibilityTest.silentPeerTimesOutThenFallsBackWhenAllowed` | १-सेकेन्डको probe timeout भित्र जवाफ नआएमा अनुमति भएको अवस्थामा fallback हुन्छ। कडा client ले `DowngradeRefused` (“server discovery को जवाफ आएन/१ सेकेन्डभित्र”) भनी त्यसको सट्टा त्रुटि दिन्छ। | “उचित समयभित्र जवाफ दिँदैन: server legacy हो” (stdio) |
| `StdioCompatibilityTest.deadPeerFailsWithinTheBound` | मौन वा garbage पियरले `PeerUnavailable` ७ सेकेन्डभित्र त्रुटि दिन्छ, fallback पछि समेत। Trace यथावत् `unproven`. | अभ्यास: प्रत्येक प्रतीक्षाको समयसीमा तोक्नुहोस् |
| `SilentDowngradeTest.clientRequiringModernFailsLoudlyOnOldPeer` | विरुद्धको कडा client `legacy_peer` (`-32601` र `-32000`) ले त्रुटि दिन्छ `DowngradeRefused` “server सन्देशसहित/discovery -32601 सहित असफल भयो (Method not found)। पियर 2025-11-25 server हुन सक्छ, तर यो client लाई 2026-07-28 आवश्यक छ र initialize मा fallback गर्दैन।” केवल `server/discover` पठाइयो। | Legacy server विरुद्ध आधुनिक client: “stdio मा, client हरूले **गर्नुपर्छ** निश्चित रूपमा असफल हुन पहिले `server/discover` पठाउनु; त्यसपछि client ले प्रयोगकर्तालाई काम लाग्ने त्रुटि देखाउँछ” ([versioning](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#compatibility-matrix)) |
| `SilentDowngradeTest.sdkPinnedModeSkipsTheProbeSoTheTraceGuardCatchesIt` | बिना probe चल्ने सामान्य आधुनिक client ले पठाउँछ `tools/call` लाई `legacy_peer`। पियरले यसलाई 2025 का नियमअनुसार चलाउँछ, र SDK ले कुनै त्रुटिबिना पूर्वानुमान फर्काउँछ। केवल `requireModern()` ले मात्र यो देख्छ: “trace मा प्रमाणित नभएको देखिन्छ: अनुरोधहरूको जवाफ दिइयो, तर handshake वा discovery सफल भएन।” | “probe गर्नु अझै पनि **सिफारिस गरिन्छ**: केही legacy server हरूले ... युग अस्पष्ट भएको method लाई प्रशोधन गर्नेछन् (जस्तै `tools/call`) लाई legacy अर्थमा” (stdio) |
| `SilentDowngradeTest.legacyClientIsADeliberateChoice` | SDK को legacy client ले पठाउँछ `initialize` र `notifications/initialized` र पाउँछ `2025-11-25`। यो package रोजेपछि मात्र 2025 प्रयोग हुन्छ। `requireModern()` तैपनि trace लाई `legacy`. | भनी अस्वीकार गर्छ |
| `SilentDowngradeTest.traceGuardRejectsMixedEras` | अभ्यास: downgrade लाई स्पष्ट छनोट बनाउनुहोस् `server/discover` दुवै `initialize` सफल भएको `conflict`र `requireModern()` प्रमाणित गर्ने trace लाई अस्वीकार गर्छ। | अभ्यास: प्रयोगशालाको trace guard |
| `PermissionTest.permissionErrorOnTheProbeNeverFallsBack` | `-32010` probe मा (`--guard-discover`) त्रुटि दिन्छ `PermissionDenied`legacy अनुमति दिइएको भए पनि। | विशिष्टताको शब्दशः प्रावधानबाट प्रयोगशालाले गरेको जानाजानी विचलन; हेर्नुहोस् [fallback कहिले गर्ने निर्णय गर्नुहोस्](../../README.md#decide-when-to-fall-back) |
| `PermissionTest.permissionErrorOnACallFailsWithoutDowngrading` | token बिना, युग आधुनिक नै रहन्छ र `get_forecast` हो `failed` “JSON-RPC त्रुटि -32010: अनुमति अस्वीकृत: सेट गर्नुहोस् WEATHER_TOKEN". `requireModern()` तैपनि उत्तीर्ण हुन्छ। | अभ्यास: प्रमाणपत्रहरू ठीक गर्नुहोस्, downgrade कहिल्यै नगर्नुहोस् |
| `PermissionTest.http401And403NeverTriggerDowngrade` | probe मा HTTP 401 र 403 ले त्रुटि दिन्छन् `PermissionDenied`, र केवल `server/discover` पठाइयो। SDK को `McpHttpStatusException` ले `WWW-Authenticate` challenge (`resource_metadata=` वा `insufficient_scope`). | अभ्यास: 401 र 403 आउँछन् [प्रमाणीकरणबाट](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization), versioning बाट होइन। |
| `PermissionTest.httpEmpty400FallsBackOnlyWhenAllowed` | खाली 400 ले strict client लाई त्रुटि फ्याँक्न लगाउँछ `DowngradeRefused`. Legacy लाई अनुमति दिँदा, legacy HTTP client उही URL मा fallback हुन्छ, र `get_forecast` कुनै पनि credentials बिना काम गर्छ। त्यसैले fallback पूर्वनिर्धारित रूपमा बन्द हुन्छ। | " `400 Bad Request`मा, client ले **गर्नुपर्छ** fallback हुनुअघि response body जाँच्न"; "यदि body खाली छ वा पहिचान गरिएको modern JSON-RPC त्रुटि होइन भने, fallback गर्नुहोस् `initialize`" ([Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#backward-compatibility)) |
| `OutputSchemaTest.structuredContentMatchesTheOutputSchema` | मान्य `structuredContent` हुन्छ `ok` दुवै युगमा। | "Servers ले **अनिवार्य रूपमा** यस schema अनुरूप संरचित नतिजा उपलब्ध गराउनुपर्छ" ([औजारहरू](https://modelcontextprotocol.io/specification/2026-07-28/server/tools#output-schema)) |
| `OutputSchemaTest.structuredContentThatBreaksTheSchemaIsRejected` | सँग `--bad-output`हुँदा, modern client ले खराब content लाई जाँच नगरी फर्काउँछ, त्यसैले `Exercise` यसलाई जाँच्छ र रिपोर्ट गर्छ `failed` ("अमान्य संरचित content: ...")। Legacy client ले आफैँ यसलाई अस्वीकार गर्छ ("औजार कलको नतिजा प्रमाणीकरण असफल भयो")। खराब content तारमार्गमा आएको छ, त्यसैले औजार चलेको थियो। | "Clients ले **गर्नुपर्छ** यस schema अनुसार संरचित नतिजा प्रमाणीकरण गर्न" (औजारहरू) |
| `UnsupportedFeatureTest.unsupportedFeatureIsReportedNotFailed` | दुवै युगमा, `resources` र `get_alerts` औजार `unsupported`छन्। जडान भएपछि पठाइने एक मात्र अनुरोध `tools/list`हो; न त `resources/list` नै `tools/call` बाहिर पठाइन्छ। | अभ्यास: असमर्थित र असफल अवस्थाका समाधान फरक हुन्छन्; हेर्नुहोस् [असमर्थित हुनु असफल हुनु होइन](../../README.md#unsupported-isnt-failed) |
| `TraceTest.committedTracesProveOldAndNew` | Java trace guard ले `../python/traces`: `before` हो `legacy` मा `2025-11-25`, `after` उत्तीर्ण हुन्छ `requireModern()` बिना `initialize`, र `fallback` हुन्छ `legacy` पछि `-32601` जवाफ। | अभ्यास: प्रत्येक भाषालाई एउटै transcript सँग जाँच्नुहोस् |
<!-- markdownlint-enable MD013 -->

## SDK को देखिएको व्यवहार

यी नतिजाहरू Java SDK 2.2.0, JDK
25.0.5.1+2, Maven 3.9.11, र Windows मा Python 3.13.14 प्रयोग गरी 2026-12-05 मा गरिएका परीक्षणबाट आएका हुन्।

- **स्वचालित fallback छैन.** Modern client ले कहिल्यै पठाउँदैन `initialize`, र
  तपाईं यसको version सूची परिवर्तन गर्न सक्नुहुन्न: `protocolVersions()` builder method
  package-private हो (`McpClient.java` L165), र सूचीको पूर्वनिर्धारित मान
  `[2026-07-28]` (L91)। Legacy client ले सधैँ पठाउँछ `initialize`।
  दुवै युगलाई समर्थन गर्न, तपाईंको code ले client छान्छ, जसरी `Negotiator` गर्छ।
- **स्वचालित probe छैन.** Modern client ले `server/discover` तब मात्र कल गर्छ जब
  तपाईं कल गर्नुहुन्छ `discover()`। यो नगरेमा, पुरानो peer लाई गरिएको कल सफल हुन सक्छ
  चुपचाप, जसरी `sdkPinnedModeSkipsTheProbeSoTheTraceGuardCatchesIt` देखाउँछ।
- **अनुपस्थित `resultType` को रूपमा गनिन्छ `complete`.** 2025 को जवाफमा
  `resultType`छैन, र modern client ले त्यसलाई स्वीकार गर्छ।
  [Java README को पाठ 18](../../../18-multi-round-trip/solution/java/README.md#what-the-java-sdk-does-and-doesnt-do-here)
  ले उही कमीको वर्णन गर्छ।
- **एउटा `{}` जवाफलाई `DiscoverResult`.** को रूपमा decode गरिन्छ। SDK ले पूर्वनिर्धारित मानहरू भर्छ
  र चेतावनी लग गर्छ। `Negotiator` ले कच्चा जवाफमा
  `supportedVersions`जाँच्छ, त्यसैले `{}` लाई legacy मानिन्छ।
- **Modern client ले जाँच गर्दैन `outputSchema`.** `Exercise` प्रमाणीकरण गर्छ
  `structuredContent` SDK को आफ्नै `JsonSchemaValidator`
  (`McpJsonDefaults.getSchemaValidator()`).
- **Legacy client ले जाँच्छ `outputSchema`** तपाईंले सक्रिय गर्दा
  `enableCallToolSchemaCaching(true)`। त्यसपछि यसले फ्याँक्छ
  `IllegalArgumentException` ("औजार कलको नतिजा प्रमाणीकरण असफल भयो")।
  Caching सक्रिय हुँदा, यसले `tools/list` भित्र पनि पठाउँछ `initialize()`, त्यसैले
  fallback trace को अन्त्य यसरी हुन्छ `tools/list`.
- **`-32022` एक पटक पुनः प्रयास गरिन्छ** client का version मध्ये पहिलोसँग, जुन
  त्रुटिको `supported` सूचीमा हुन्छ। अन्यथा client ले फ्याँक्छ
  `McpException`. `-32021` को रूपमा आउँछ `McpMissingClientCapabilityException`,
  को उपवर्ग `McpException`.
- **HTTP त्रुटिहरूले आफ्ना विवरण कायम राख्छन्.** `McpHttpStatusException` छ
  `statusCode()`, `headers()`, र `body()`, त्यसैले तपाईं पढ्न सक्नुहुन्छ
  `WWW-Authenticate` challenge र प्रमाणीकरण प्रक्रिया सुरु गर्न सक्नुहुन्छ।
- **Modern stdio transport ले JSON-RPC नभएका पङ्क्तिहरू हटाउँछ**, त्यसैले
  कचरा पठाउने peer पनि मौन peer जस्तै देखिन्छ: probe को अन्त्य
  `McpTimeoutException`.
- **Stdio fallback ले peer पुनः सुरु गर्छ.** दुवै client ले एउटै
  transport साझा गर्दैनन्, त्यसैले legacy client ले नयाँ process सुरु गर्छ। HTTP मा यसले
  URL पुनः प्रयोग गर्छ।

## अपेक्षित रूपमा असमर्थित

यी Java SDK 2.2.0 ले उपलब्ध नगराउने सुविधाहरू हुन्। परीक्षणहरूले तिनलाई
असफलता नभई अपेक्षित अवस्थाका रूपमा लिन्छन्:

- **स्वचालित दोहोरो-युग मोड.** Python को `mode="auto"` र TypeScript को
  `versionNegotiation: { mode: 'auto' }` Java मा समकक्ष छैन;
  प्रमाण यहाँ छ [SDK को देखिएको व्यवहार](#observed-sdk-behavior). त्यसैले
  Python को `test_sdk_auto_mode_downgrades_on_a_bare_401` को Java मा
  समकक्ष छैन: downgrade गर्ने स्वचालित मोड छैन।
- **Modern client मा protocol version छनोट.**
- **Modern client मा output-schema प्रमाणीकरण.** `Exercise` ले गर्छ।
- **अनुपस्थित `resultType`.** डिकोड गरिएको नतिजाले
  field अनुपस्थित थियो कि थिएन भन्ने बताउँदैन, त्यसैले trace guard नै एकमात्र जाँच हो।
- **Tasks लगायतका extensions.** हेर्नुहोस्
  [कार्ड](../../cards/java.md#tier-and-extensions).

## LangChain4j होइन, आधिकारिक SDK

यो suite ले प्रयोग गर्छ `io.modelcontextprotocol.sdk:mcp`, आधिकारिक Java SDK, जुन
मा छ [SDK सूची](https://modelcontextprotocol.io/docs/sdk)। LangChain4j
आधिकारिक MCP SDK होइन, र LangChain4j को नमुनाले 2026-07-28 को अनुरूपता देखाउँदैन
। Spring AI 2.1.0 आधिकारिक SDK मा आधारित छ, तर तपाईंले
सेट नगरेसम्म यो legacy protocol मै रहन्छ `protocol: MODERN`; हेर्नुहोस्
[कार्ड](../../cards/java.md#choose-the-library).

## अपुष्ट

- **नमुना CI.** फोल्डर दर्ता गरिएको छ `.github/samples.json`, र
  `python .github/scripts/samples_ci.py --run` स्थानीय रूपमा उत्तीर्ण भयो (१९ परीक्षणहरू).
  यो अझै GitHub Actions मा चलेको छैन। Peer हरू सुरु गर्न Maven job लाई
  runner मा Python चाहिन्छ।
- **macOS र Linux.** Windows मा मात्र चलाइएको थियो। Peer हरू र timeout हरू
  OS मा निर्भर गर्दैनन्, तर log का पङ्क्तिहरू फरक हुन सक्छन्।
- **Spring AI `protocol: MODERN`.** यो suite ले SDK प्रत्यक्ष प्रयोग गर्छ।
- **`-32022`, `-32020`, र `-32021` वास्तविक peer बाट.** कुनै पनि स्थिर peer ले ती पठाउँदैन
  त्यसैले यी परीक्षणहरूले stub transport प्रयोग गर्छन्।
- **HTTP 5xx, 405, 3xx, र HTTP timeout हरू.** `Negotiator` लाई
  सेवा अवरोध (`PeerUnavailable`)का रूपमा लिन्छ, तर कुनै पनि स्थिर peer ले ती पठाउँदैन, त्यसैले कुनै परीक्षणले
  तिनलाई समेट्दैन।
- **Trace मा रहेको कचरा पङ्क्ति.** Modern stdio transport ले त्यसलाई
  त्यसअघि `RecordingTransport` ले देख्छ, त्यसैले trace ले त्यो देखाउन सक्दैन।
- **`modern_peer.py`.** यसका लागि Python SDK चाहिन्छ। यो suite ले
  standard-library `auth_error_peer.py` लाई token सहित modern peer का रूपमा प्रयोग गर्छ, त्यसैले
  Python का लागि केही पनि install गर्नु पर्दैन।
- **Python का अन्य जाँचहरू.** `RegistrationTests` ले Python server को
  `x-mcp-header` दर्ता जाँच्छ, र
  `test_fresh_captures_match_the_committed_traces` transcript हरू फेरि रेकर्ड गर्छ
  Python SDK प्रयोग गरेर। यो suite client-मात्र हो, त्यसैले यी दुवै यसमा छैनन्।

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
यो दस्तावेज़ AI अनुवाद सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) प्रयोग गरेर अनुवाद गरिएको हो। हामी सही हुन प्रयास गर्छौं, तर कृपया जानकार हुनुस् कि स्वचालित अनुवादमा त्रुटिहरू वा अशुद्धताहरू हुन सक्छन्। मूल दस्तावेज़ यसको मूल भाषामा आधिकारिक स्रोत मानिनुपर्छ। महत्वपूर्ण जानकारीका लागि व्यावसायिक मानव अनुवाद सिफारिस गरिन्छ। यस अनुवादको प्रयोगबाट उत्पन्न कुनै पनि गलत बुझाइ वा त्रुटिको लागि हामी जिम्मेवार छैनौं।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->