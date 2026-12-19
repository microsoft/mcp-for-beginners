# Java मधील जुन्या peer साठीचा सराव

> हा धडा लक्ष्य करतो [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

हा धडा जुन्या peer साठीच्या/आधुनिक peer साठीच्या सरावाची Java आवृत्ती आहे. तुम्ही
अधिकृत
[MCP Java SDK 2.2.0](https://github.com/modelcontextprotocol/java-sdk/releases/tag/v2.2.0)
त्याच स्थिर peers शी जोडता, जे [Python solution](../python/README.md) वापरते,
आणि मग wire वरून कोणती protocol revision चालली हे सिद्ध करता. यात फक्त मुख्य वैशिष्ट्ये आहेत
Java साठी extension exercises नाहीत.

Java SDK 2.2.0 मध्ये स्वयंचलित fallback नाही. त्याचा आधुनिक client
(`io.modelcontextprotocol.modern.client`) फक्त 2026-07-28 शी संवाद साधतो आणि कधीही
पाठवत `initialize`. त्याचा legacy client (`io.modelcontextprotocol.client`)
2025 revisions शी संवाद साधतो आणि नेहमी याने सुरू होतो `initialize`. दोघांपैकी कुणीही
दुसऱ्याकडे switch करत नाही. त्यामुळे हे solution downgrade हा स्पष्ट,
opt-in पर्याय बनवते, आणि tests दाखवतात की 2026-07-28 आवश्यक असलेला client
जुन्या peer वर शांतपणे 2025-11-25 चालवण्याऐवजी स्पष्टपणे अपयशी ठरतो.

आधी वाचा [धडा](../../README.md) आणि
[Java migration card](../../cards/java.md) आधी. ते या
suite मध्ये तपासलेले नियम स्पष्ट करतात.

## पूर्वतयारी

- Temurin JDK 25 (25.0.5.1+2 सह तपासलेले) आणि Maven 3.9.x (यासह तपासलेले
  3.9.11).
- तुमच्या संगणकावर Python 3.10 किंवा नंतरची आवृत्ती `PATH` म्हणून `python`. Peers फक्त
  Python standard library वापरतात, त्यामुळे त्यांच्यासाठी तुम्हाला काहीही install करण्याची गरज नाही. तुमच्या
  interpreter चे नाव वेगळे असल्यास, हे सेट करा `PYTHON` environment variable, उदाहरणार्थ
  उदाहरण `$env:PYTHON = "python3"`.

प्रकल्पात `io.modelcontextprotocol.sdk:mcp` 2.2.0, `slf4j-simple`
logs साठी 2.0.20, आणि JUnit 6.1.3 निश्चित केले आहेत.

## tests चालवा

या folder मधून:

```powershell
mvn -B -ntp verify
```

अपेक्षा करा `Tests run: 19, Failures: 0, Errors: 0, Skipped: 0` आणि
`BUILD SUCCESS` सुमारे 20 सेकंदांत. प्रत्येक test स्वतःची peer process सुरू करतो
आणि test संपल्यावर ती थांबवतो. एक class चालवण्यासाठी, जोडा
`-Dtest=SilentDowngradeTest`.

हे run मुद्दाम SDK log lines देखील छापते. त्या अपेक्षित आहेत:

- `DiscoverResult: missing required fields during deserialization;
  substituting defaults`: legacy peer ने probe ला यासह उत्तर दिले `{}`.
- `Ignoring a malformed message from the server` आणि
  `Error processing inbound message for line: <html>502 Bad Gateway</html>`:
  garbage peer, प्रथम modern आणि नंतर legacy transport मधून दिसल्याप्रमाणे.
- `Tool call result validation failed`: legacy client ने नाकारले
  `--bad-output`.
- `MCP server process failed with code 1`: legacy client peer थांबवतो तेव्हा Windows हा exit code दाखवतो
  जेव्हा legacy client peer थांबवतो.

## suite कसे कार्य करते

suite मध्ये MCP server नाही. Tests Python peers सुरू करतात
येथून `../python` सह `python -u <peer>.py`:

<!-- markdownlint-disable MD013 -->
| Peer | ते काय आहे |
| --- | --- |
| `auth_error_peer.py` | कडक 2026-07-28 stdio server. `get_forecast` याची गरज असते `WEATHER_TOKEN=let-me-in`, अन्यथा ते परत करते `-32010`. ते उत्तर देते `initialize` यासह `-32022`. Token असल्यास, तो आधुनिक peer असतो. |
| `legacy_peer.py` | स्थिर 2025-11-25 stdio server. `--discover-error` ते कशा प्रकारे उत्तर देते हे निवडते `server/discover`: `-32601`, `-32602`, `-32000`, `{}`, किंवा शांत राहते. |
| `broken_peer.py` | शांत असलेला किंवा garbage लिहिणारा निष्क्रिय peer. |
| `http_peer.py` | स्थिर 2025-11-25 Streamable HTTP server, जे उत्तर देते `server/discover` 400, 401 किंवा 403 सह. |
<!-- markdownlint-enable MD013 -->

मधील classes `src/main/java/com/microsoft/mcp/sample/migration` प्रयोगशाळेचे
काम करतात:

- `Negotiator` connection policy आहे. ती `server/discover`
  आधुनिक client द्वारे probe करते आणि उत्तरावरून era ठरवते. ती
  फक्त तेव्हाच legacy client कडे fallback `Options.allowLegacy()` करते, जेव्हा हे true असते.
  `Options.strict()` कधीही fallback करत नाही.
- `RecordingTransport` आणि `RecordingLegacyTransport` SDK चे स्वतःचे transports गुंडाळतात
  आणि प्रत्येक JSON-RPC message एकाच ठिकाणी नोंदवतात `WireTrace`.
- `RevisionProof.prove()` फक्त trace वरून कोणती revision चालली हे ठरवते.
  `requireModern()` throw करते `SilentDowngrade` जोपर्यंत trace मध्ये एक
  यशस्वी `server/discover` आणि त्यानंतरच्या प्रत्येक request मध्ये हे असल्याचे दिसत नाही `2026-07-28`
  मध्ये `_meta`. CI guard म्हणून वापरा.
- `Exercise.tryTool()` आणि `tryResources()` परत करतात `Outcome`:
  `unsupported` जेव्हा peer capability जाहीर करत नाही किंवा tool ची यादी देत नाही
  (काहीही पाठवले जात नाही), `failed` जेव्हा request पाठवली जाते आणि ती अयशस्वी होते, किंवा `ok`.
- `NegotiationException` policy च्या प्रत्येक परिणामासाठी एक subclass आहे:
  `DowngradeRefused`, `NoMutualVersion`, `ModernPeer`, `PermissionDenied`,
  `PeerUnavailable`, आणि `SilentDowngrade`.
  काहीतरी अयशस्वी झाले एवढेच नव्हे, तर त्याचा type तपासतात.

### wire वरील नोंद कशी केली जाते

दोन्ही SDK clients तुम्ही तयार करून त्यांना देता असा transport स्वीकारतात. आधुनिक
`McpClientTransport` मध्ये एक method आहे, `exchange()`, त्यामुळे `RecordingTransport`
request प्रत्यक्ष transport कडे देण्यापूर्वी प्रत्येक request नोंदवते, आणि
परत येणारा प्रत्येक message नोंदवते. `RecordingLegacyTransport` legacy client साठीही
हेच करते `sendMessage()` आणि `connect()` methods.

client पाठवतो तो प्रत्येक message wrapper मधून जातो, त्यामुळे पाठवलेल्या
methods ची यादी पूर्ण असते. Test मध्ये client ने नेमके
`server/discover`, `tools/list`, आणि `tools/call`पाठवले, असे assert केल्यास, कोणताही
`initialize` बाहेर गेला नाही हे सिद्ध होते.

## प्रत्येक test काय सिद्ध करतो

Test ची नावे अशी दाखवली आहेत `Class.method`. प्रत्येक class ही Python मधील त्या class शी जुळते
मध्ये [`test_migration.py`](../../../../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/test_migration.py) जिच्या नावाचा शेवट
`Tests` ऐवजी `Test`असा होतो. उदाहरणार्थ, `StdioCompatibilityTest` ही जुळते
`StdioCompatibilityTests`.

<!-- markdownlint-disable MD013 -->
| Test | ते काय सिद्ध करते | नियम |
| --- | --- | --- |
| `StdioCompatibilityTest.discoverSuccessRunsModern` | आधुनिक peer विरुद्ध strict client यशस्वीपणे negotiate करतो `2026-07-28`. Client ने नेमके `server/discover`, `tools/list`, `tools/call`पाठवले, त्यामुळे कोणताही `initialize`. `structuredContent` जुळतो `outputSchema`, आणि `requireModern()` यशस्वी होते. | दुहेरी-era client "**करणे आवश्यक आहे** probe `server/discover` इतर कोणतीही request पाठवण्यापूर्वी" ([stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)) |
| `StdioCompatibilityTest.unsupportedVersionErrorRetriesWithoutFallback` | एक `-32022` ज्यात यादी आहे `2026-07-28` SDK ला पुन्हा प्रयत्न करायला लावते `server/discover` एकदा. परिणाम आधुनिक असतो, fallback न करता—legacy ला परवानगी असली तरी. Stub transport वापरतो. | "Client ने **करणे आवश्यक आहे** मधून परस्पर समर्थित आवृत्ती निवडावी `supported` यादी आणि request पुन्हा पाठवावी" ([versioning](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#protocol-version-negotiation)) |
| `StdioCompatibilityTest.noMutualVersionNeverFallsBack` | एक `-32022` ज्यात फक्त यादी आहे `2099-01-01` throw करते `NoMutualVersion`, legacy ला परवानगी असली तरी. Stub वापरतो. | Versioning: "सुसंगत आवृत्ती उपलब्ध नसल्यास वापरकर्त्याला त्रुटी दाखवा"; stdio: " **नको** यावर fallback `initialize`" |
| `StdioCompatibilityTest.otherModernErrorsNeverFallBack` | `-32020` आणि `-32021` throw करते `ModernPeer`. Stub वापरतो. | "ओळखलेली modern JSON-RPC त्रुटी ... modern server ओळखते" ([versioning](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#backward-compatibility-with-initialization-based-versions)) |
| `StdioCompatibilityTest.unrecognizedLegacyRepliesFallBackWhenAllowed` | `-32601`, `-32602`, `-32000`, आणि `{}` सर्व fallback करतात `initialize` येथे `2025-11-25` legacy ला परवानगी असताना. Trace `server/discover`, `initialize`, `notifications/initialized`, `tools/list`, आणि `requireModern()` ते असे म्हणून नाकारते `legacy`. | "Fallback **मुळीच नसावा** एका विशिष्ट error code वर अवलंबून" (stdio) |
| `StdioCompatibilityTest.silentPeerTimesOutThenFallsBackWhenAllowed` | 1-second probe timeout मध्ये उत्तर न मिळाल्यास, परवानगी असताना fallback होते. Strict client असे throw करते `DowngradeRefused` ("server कडून उत्तर नाही/1s मध्ये शोधण्यासाठी") त्याऐवजी. | "वाजवी timeout मध्ये प्रतिसाद देत नाही: server legacy आहे" (stdio) |
| `StdioCompatibilityTest.deadPeerFailsWithinTheBound` | शांत किंवा garbage peer 7 सेकंदांच्या आत `PeerUnavailable` throw करते, fallback झाल्यानंतरही. Trace तशीच राहते `unproven`. | सराव: प्रत्येक प्रतीक्षेला मर्यादा घाला |
| `SilentDowngradeTest.clientRequiringModernFailsLoudlyOnOldPeer` | याच्या विरुद्ध strict client `legacy_peer` (`-32601` आणि `-32000`) असा throw करते `DowngradeRefused` "server/discover अयशस्वी झाले: -32601 (Method not found)" असा संदेश. Peer हा 2025-11-25 server असू शकतो, पण या client ला 2026-07-28 आवश्यक आहे आणि तो initialize साठी fallback करणार नाही." फक्त `server/discover` बाहेर गेले. | Legacy server विरुद्ध आधुनिक client: "stdio वर, clients ने **करणे आवश्यक आहे** पाठवावे `server/discover` निश्चितपणे अपयशी होण्यासाठी आधी; त्यानंतर client वापरकर्त्याला कृतीयोग्य त्रुटी दाखवतो" ([versioning](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#compatibility-matrix)) |
| `SilentDowngradeTest.sdkPinnedModeSkipsTheProbeSoTheTraceGuardCatchesIt` | मूळ आधुनिक client probe न करता पाठवतो `tools/call` कडे `legacy_peer`. Peer ते 2025 च्या नियमांनुसार चालवतो, आणि SDK forecast कोणतीही त्रुटी न देता परत करते. फक्त `requireModern()` हे लक्षात आणते: "trace मध्ये अप्रमाणित असे दिसते: requests ना उत्तरे मिळाली, पण handshake किंवा discovery यशस्वी झाले नाही." | "probe करणे अजूनही **शिफारस केलेले आहे**: काही legacy servers ... era-अस्पष्ट method हाताळतील (उदाहरणार्थ `tools/call`) legacy semantics अंतर्गत" (stdio) |
| `SilentDowngradeTest.legacyClientIsADeliberateChoice` | SDK चा legacy client पाठवतो `initialize` आणि `notifications/initialized` आणि मिळवतो `2025-11-25`. 2025 वापरण्यासाठी फक्त ते package निवडा. `requireModern()` तरीही trace नाकारते `legacy`. | सराव: downgrade हा स्पष्ट पर्याय बनवा |
| `SilentDowngradeTest.traceGuardRejectsMixedEras` | ज्या trace मध्ये दोन्ही `server/discover` आणि `initialize` यशस्वी झाले, ती सिद्ध करते `conflict`, आणि `requireModern()` ते नाकारते. | सराव: प्रयोगशाळेचा trace guard |
| `PermissionTest.permissionErrorOnTheProbeNeverFallsBack` | `-32010` probe वर (`--guard-discover`) throw करते `PermissionDenied`, legacy ला परवानगी असली तरी. | spec च्या शब्दशः मजकुरापासून प्रयोगशाळेने जाणूनबुजून केलेला बदल; पहा [fallback कधी करायचे ते ठरवा](../../README.md#decide-when-to-fall-back) |
| `PermissionTest.permissionErrorOnACallFailsWithoutDowngrading` | Token नसल्यास, era आधुनिकच राहतो आणि `get_forecast` असतो `failed` "JSON-RPC error -32010: परवानगी नाकारली: सेट करा WEATHER_TOKEN". `requireModern()` तरीही यशस्वी होते. | सराव: credentials दुरुस्त करा, downgrade कधीही करू नका |
| `PermissionTest.http401And403NeverTriggerDowngrade` | Probe वरील HTTP 401 आणि 403 मुळे throw होते `PermissionDenied`, आणि फक्त `server/discover` बाहेर गेले. SDK चे `McpHttpStatusException` challenge तसेच ठेवते `WWW-Authenticate` challenge (`resource_metadata=` किंवा `insufficient_scope`). | सराव: 401 आणि 403 येतात [authorization](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)कडून, versioning मुळे नाही |
| `PermissionTest.httpEmpty400FallsBackOnlyWhenAllowed` | रिकामा 400 strict क्लायंटकडून exception फेकायला लावतो `DowngradeRefused`. legacy वापरण्याची परवानगी असल्यास, legacy HTTP क्लायंट त्याच URL वर fallback करतो, आणि `get_forecast` कोणतीही credentials नसतानाही कार्य करतो. म्हणूनच fallback ऐच्छिक आहे. | "वर `400 Bad Request`, क्लायंटने **SHOULD** fallback करण्यापूर्वी प्रतिसादाचा मजकूर तपासावा"; "मजकूर रिकामा असल्यास किंवा तो ओळखता येणारी modern JSON-RPC त्रुटी नसल्यास, fallback करा `initialize`" ([Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#backward-compatibility)) |
| `OutputSchemaTest.structuredContentMatchesTheOutputSchema` | वैध `structuredContent` आहे `ok` दोन्ही कालखंडांत. | "सर्व्हरनी **MUST** या स्कीमाशी जुळणारे संरचित निकाल द्यावेत" ([टूल्स](https://modelcontextprotocol.io/specification/2026-07-28/server/tools#output-schema)) |
| `OutputSchemaTest.structuredContentThatBreaksTheSchemaIsRejected` | च्या बाबतीत `--bad-output`, modern क्लायंट खराब मजकूर कोणतीही तपासणी न करता परत करतो, त्यामुळे `Exercise` त्याची पडताळणी करतो आणि ही त्रुटी नोंदवतो `failed` ("अवैध संरचित मजकूर: ..."). legacy क्लायंट तो स्वतःच नाकारतो ("टूल कॉल निकालाची पडताळणी अयशस्वी झाली"). खराब मजकूर वायरवर पाठवला जातो, म्हणजे टूल प्रत्यक्ष चालले. | "क्लायंटनी **SHOULD** या स्कीमाच्या आधारे संरचित निकालांची पडताळणी करावी" (टूल्स) |
| `UnsupportedFeatureTest.unsupportedFeatureIsReportedNotFailed` | दोन्ही कालखंडांत, `resources` आणि `get_alerts` टूल `unsupported`आहेत. कनेक्ट झाल्यानंतर पाठवली जाणारी एकमेव विनंती म्हणजे `tools/list`; यापैकी कोणतेही `resources/list` किंवा `tools/call` पाठवले जात नाही. | प्रत्यक्ष वापरात: unsupported आणि failed यांच्यासाठी वेगवेगळे उपाय आवश्यक आहेत; पाहा [Unsupported म्हणजे failed नाही](../../README.md#unsupported-isnt-failed) |
| `TraceTest.committedTracesProveOldAndNew` | Java मधील trace guard, येथे दिलेल्या transcripts बाबत Python मधील guard शी सहमत आहे `../python/traces`: `before` आहे `legacy` येथे `2025-11-25`, `after` यशस्वी होते `requireModern()` शिवाय `initialize`, आणि `fallback` असते `legacy` नंतर `-32601` probe च्या प्रतिसादानंतर. | प्रत्यक्ष वापरात: प्रत्येक भाषेची एका transcript शी तुलना करा |
<!-- markdownlint-enable MD013 -->

## SDK चे निरीक्षण केलेले वर्तन

हे 2026-12-05 रोजी Java SDK 2.2.0, JDK
25.0.5.1+2, Maven 3.9.11 आणि Windows वरील Python 3.13.14 वापरून केलेल्या चाचण्यांमधून मिळाले आहे.

- **स्वयंचलित fallback नाही.** modern क्लायंट कधीही पाठवत नाही `initialize`, आणि
  त्याच्या version यादीत बदल करू शकत नाही: `protocolVersions()` builder पद्धत
  package-private आहे (`McpClient.java` L165), आणि यादीचा default
  `[2026-07-28]` (L91)आहे. legacy क्लायंट नेहमी पाठवतो `initialize`. दोन्ही कालखंडांना
  समर्थन देण्यासाठी, तुमचा कोड क्लायंट निवडतो, जसे `Negotiator` देखील करतो.
- **स्वयंचलित probe नाही.** modern क्लायंट फक्त तेव्हाच कॉल करतो `server/discover` जेव्हा
  तुम्ही कॉल करता `discover()`. हे न केल्यास, जुन्या peer ला केलेला कॉल
  यशस्वी होऊ शकतो, हे `sdkPinnedModeSkipsTheProbeSoTheTraceGuardCatchesIt` दाखवते.
- **अनुपस्थित `resultType` म्हणजे `complete`.** 2025 च्या प्रतिसादात
  `resultType`नाही, आणि modern क्लायंट तो स्वीकारतो.
  [धडा 18 मधील Java README](../../../18-multi-round-trip/solution/java/README.md#what-the-java-sdk-does-and-doesnt-do-here)
  हीच तफावत स्पष्ट करतो.
- **एक `{}` प्रतिसादाचे डीकोडिंग `DiscoverResult`.** SDK default मूल्ये भरतो
  आणि इशारा नोंदवतो. `Negotiator` कच्च्या प्रतिसादात तपासतो
  `supportedVersions`, त्यामुळे `{}` legacy म्हणून गणले जाते.
- **modern क्लायंट तपासणी करत नाही `outputSchema`.** `Exercise` SDK च्या स्वतःच्या
  `structuredContent` सह पडताळणी करतो `JsonSchemaValidator`
  (`McpJsonDefaults.getSchemaValidator()`).
- **legacy क्लायंट तपासतो `outputSchema`** तुम्ही सुरू केल्यावर
  `enableCallToolSchemaCaching(true)`. त्यानंतर तो ही त्रुटी फेकतो
  `IllegalArgumentException` ("टूल कॉल निकालाची पडताळणी अयशस्वी झाली").
  कॅशिंग सुरू असल्यास, तो हे देखील पाठवतो `tools/list` मध्ये `initialize()`, म्हणूनच
  fallback trace चा शेवट याने होतो `tools/list`.
- **`-32022` एकदा पुन्हा प्रयत्न केला जातो** क्लायंटच्या आवृत्त्यांपैकी पहिल्या आवृत्तीसह, जी
  त्रुटीच्या `supported` यादीत आहे. अन्यथा क्लायंट ही त्रुटी फेकतो
  `McpException`. `-32021` हे म्हणून येते `McpMissingClientCapabilityException`,
  चा उपवर्ग `McpException`.
- **HTTP त्रुटींमधील तपशील कायम राहतात.** `McpHttpStatusException` आहे
  `statusCode()`, `headers()`, आणि `body()`, त्यामुळे तुम्ही
  `WWW-Authenticate` challenge वाचून authentication प्रक्रिया सुरू करू शकता.
- **modern stdio transport JSON-RPC नसलेल्या ओळी काढून टाकतो**, म्हणून
  खराब peer शांत peer सारखा दिसतो: probe चा शेवट याने होतो
  `McpTimeoutException`.
- **stdio fallback peer पुन्हा सुरू करतो.** दोन्ही क्लायंट एकच
  transport वापरत नाहीत, त्यामुळे legacy क्लायंट नवीन process सुरू करतो. HTTP वर तो
  तोच URL पुन्हा वापरतो.

## अपेक्षेप्रमाणे unsupported

या गोष्टी Java SDK 2.2.0 मध्ये उपलब्ध नाहीत. चाचण्यांमध्ये त्यांना
अपयश नव्हे, तर अपेक्षित मानले आहे:

- **स्वयंचलित dual-era मोड.** Python मधील `mode="auto"` आणि TypeScript मधील
  `versionNegotiation: { mode: 'auto' }` यांना Java मध्ये समकक्ष पर्याय नाही;
  पुरावा येथे आहे [SDK चे निरीक्षण केलेले वर्तन](#observed-sdk-behavior). म्हणून
  Python मधील `test_sdk_auto_mode_downgrades_on_a_bare_401` ला Java मध्ये
  समकक्ष पर्याय नाही: downgrade करण्यासाठी कोणताही स्वयंचलित मोड नाही.
- **modern क्लायंटवर protocol आवृत्ती निवडणे.**
- **modern क्लायंटवर output schema ची पडताळणी.** `Exercise` ते करतो.
- **अनुपस्थित असलेले नाकारणे `resultType`.** डीकोड केलेल्या निकालावरून
  फील्ड अनुपस्थित होते की नाही हे कळत नाही, त्यामुळे trace guard हीच एकमेव तपासणी आहे.
- **Tasks सह extensions.** पाहा
  [कार्ड](../../cards/java.md#tier-and-extensions).

## अधिकृत SDK, LangChain4j नव्हे

या चाचणी संचात वापरले आहे `io.modelcontextprotocol.sdk:mcp`, जो अधिकृत Java SDK आहे
वरील [SDK यादी](https://modelcontextprotocol.io/docs/sdk). LangChain4j हा
अधिकृत MCP SDK नाही आणि LangChain4j चे उदाहरण 2026-07-28 च्या अनुरूपतेचा पुरावा देत नाही.
Spring AI 2.1.0 अधिकृत SDK वर आधारित आहे, परंतु तुम्ही
सेट न केल्यास ते legacy protocol वरच राहते `protocol: MODERN`; पाहा
[कार्ड](../../cards/java.md#choose-the-library).

## अप्रमाणित

- **नमुना CI.** फोल्डरची नोंद येथे केली आहे `.github/samples.json`, आणि
  `python .github/scripts/samples_ci.py --run` स्थानिक पातळीवर यशस्वी झाले (19 चाचण्या).
  हे अद्याप GitHub Actions मध्ये चालवलेले नाही. peer सुरू करण्यासाठी Maven job ला
  runner वर Python आवश्यक आहे.
- **macOS आणि Linux.** फक्त Windows वर चालवले. peer आणि timeout
  OS वर अवलंबून नाहीत, पण log च्या ओळी वेगळ्या असू शकतात.
- **Spring AI `protocol: MODERN`.** चाचणी संच थेट SDK वापरतो.
- **`-32022`, `-32020`, आणि `-32021` प्रत्यक्ष peer कडून.** ते पाठवणारा कोणताही frozen peer नाही
  , म्हणून या चाचण्यांमध्ये stub transport वापरला आहे.
- **HTTP 5xx, 405, 3xx आणि HTTP timeout.** `Negotiator` यांना
  सेवा खंडित होणे (`PeerUnavailable`)मानतो, पण कोणताही frozen peer ते पाठवत नाही, त्यामुळे कोणतीही चाचणी
  त्यांचा समावेश करत नाही.
- **trace मधील खराब ओळ.** modern stdio transport ती काढून टाकतो
  ती `RecordingTransport` पाहण्यापूर्वी, त्यामुळे trace मध्ये ती दिसू शकत नाही.
- **`modern_peer.py`.** यासाठी Python SDK आवश्यक आहे. हा चाचणी संच
  standard-library `auth_error_peer.py` आधुनिक peer म्हणून token सह वापरतो, त्यामुळे
  Python साठी काहीही install करण्याची गरज नाही.
- **Python च्या इतर तपासण्या.** `RegistrationTests` Python सर्व्हरची
  `x-mcp-header` नोंदणी तपासतात, आणि
  `test_fresh_captures_match_the_committed_traces` transcripts पुन्हा नोंदवतात
  Python SDK वापरून. हा चाचणी संच फक्त client-साठी आहे आणि यात या दोन्ही गोष्टी नाहीत.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
हा दस्तऐवज AI भाषांतर सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) चा वापर करून अनुवादित केला आहे. जरी आम्ही अचूकतेसाठी प्रयत्न करतो, तरी कृपया लक्षात घ्या की स्वयंचलित भाषांतरांमध्ये त्रुटी किंवा अचूकतेची कमतरता असू शकते. मूळ दस्तऐवज त्याच्या मूळ भाषेत अधिकृत स्रोत मानला पाहिजे. महत्त्वाची माहिती असल्यास, व्यावसायिक मानवी भाषांतराची शिफारस केली जाते. या भाषांतराच्या वापरामुळे उद्भवणाऱ्या कोणत्याही गैरसमज किंवा चुकीच्या अर्थलावणीसाठी आम्ही जबाबदार नाही.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->