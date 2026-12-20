# Javaలో పాత పీర్‌తో చేసే వ్యాయామం

> ఈ పాఠం లక్ష్యంగా పెట్టుకున్నది [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

ఇది పాఠంలోని పాత-పీర్/ఆధునిక-పీర్ వ్యాయామం యొక్క Java వెర్షన్. మీరు
అధికారిక
[MCP Java SDK 2.2.0](https://github.com/modelcontextprotocol/java-sdk/releases/tag/v2.2.0)
ను, [Python పరిష్కారం](../python/README.md) ఉపయోగించే అదే స్థిరంగా ఉంచిన పీర్‌లకు
కనెక్ట్ చేసి, ఏ ప్రోటోకాల్ రివిజన్ అమలైందో నెట్‌వర్క్ సందేశాల ఆధారంగా నిరూపిస్తారు. ఇందులో ప్రధాన ఫీచర్లు మాత్రమే ఉన్నాయి
Java కోసం ఎక్స్‌టెన్షన్ వ్యాయామాలు లేవు.

Java SDK 2.2.0లో ఆటోమేటిక్ ఫాల్‌బ్యాక్ లేదు. దాని ఆధునిక క్లయింట్
(`io.modelcontextprotocol.modern.client`) 2026-07-28కు మాత్రమే మద్దతు ఇస్తుంది; ఎప్పటికీ
పంపదు `initialize`. దాని లెగసీ క్లయింట్ (`io.modelcontextprotocol.client`)
2025 రివిజన్‌లకు మద్దతు ఇస్తుంది; ఎల్లప్పుడూ దీనితో ప్రారంభమవుతుంది `initialize`. వీటిలో ఏదీ మరొకదానికి
మారదు. కాబట్టి ఈ పరిష్కారం డౌన్‌గ్రేడ్‌ను స్పష్టంగా,
ఎంపిక చేసుకునేలా చేస్తుంది; అలాగే 2026-07-28 అవసరమైన క్లయింట్ పాత పీర్‌పై
2025-11-25ను నిశ్శబ్దంగా అమలు చేయకుండా, స్పష్టమైన వైఫల్యాన్ని చూపుతుందని పరీక్షలు నిరూపిస్తాయి.

ముందుగా చదవండి: [పాఠాన్ని](../../README.md) మరియు
[Java మైగ్రేషన్ కార్డ్‌ను](../../cards/java.md) ఇవి ఈ
టెస్ట్ సూట్ తనిఖీ చేసే నియమాలను వివరిస్తాయి.

## అవసరమైనవి

- Temurin JDK 25 (25.0.5.1+2తో తనిఖీ చేయబడింది) మరియు Maven 3.9.x (దీనితో తనిఖీ చేయబడింది
  3.9.11).
- మీ వద్ద Python 3.10 లేదా అంతకంటే కొత్త వెర్షన్ `PATH` గా `python`ఉండాలి. పీర్‌లు
  Python ప్రామాణిక లైబ్రరీని మాత్రమే ఉపయోగిస్తాయి, కాబట్టి వాటి కోసం మీరు ఏదీ ఇన్‌స్టాల్ చేయనవసరం లేదు. మీ
  ఇంటర్‌ప్రిటర్‌కు వేరే పేరు ఉంటే, ఈ `PYTHON` ఎన్విరాన్‌మెంట్ వేరియబుల్‌ను సెట్ చేయండి; ఉదాహరణకు
  ఇలా `$env:PYTHON = "python3"`.

ఈ ప్రాజెక్ట్‌లో `io.modelcontextprotocol.sdk:mcp` 2.2.0, `slf4j-simple`
లాగ్‌ల కోసం 2.0.20ను, JUnit 6.1.3ను స్థిరంగా నిర్దేశించారు.

## పరీక్షలను అమలు చేయండి

ఈ ఫోల్డర్‌లో నుంచి:

```powershell
mvn -B -ntp verify
```

ఇవి కనిపిస్తాయని ఆశించండి: `Tests run: 19, Failures: 0, Errors: 0, Skipped: 0` మరియు
`BUILD SUCCESS` సుమారు 20 సెకన్లలో. ప్రతి పరీక్ష తనదైన పీర్ ప్రాసెస్‌ను ప్రారంభించి
పరీక్ష ముగిసినప్పుడు దాన్ని ఆపుతుంది. ఒక క్లాస్‌ను మాత్రమే అమలు చేయడానికి, దీనిని జోడించండి
`-Dtest=SilentDowngradeTest`.

ఈ రన్ ఉద్దేశపూర్వకంగా కొన్ని SDK లాగ్ లైన్‌లను కూడా ముద్రిస్తుంది. ఇవి ఆశించినవే:

- `DiscoverResult: missing required fields during deserialization;
  substituting defaults`: లెగసీ పీర్ ప్రోబ్‌కు దీనితో సమాధానమిచ్చింది `{}`.
- `Ignoring a malformed message from the server` మరియు
  `Error processing inbound message for line: <html>502 Bad Gateway</html>`:
  చెత్త డేటా పంపే పీర్‌ను ఆధునిక, ఆపై లెగసీ ట్రాన్స్‌పోర్ట్ చూసిన విధంగా.
- `Tool call result validation failed`: లెగసీ క్లయింట్ తిరస్కరించినప్పుడు
  `--bad-output`.
- `MCP server process failed with code 1`: Windows ఈ ఎగ్జిట్ కోడ్‌ను నివేదిస్తుంది
  లెగసీ క్లయింట్ పీర్‌ను ఆపినప్పుడు.

## టెస్ట్ సూట్ ఎలా పనిచేస్తుంది

ఈ సూట్‌లో MCP సర్వర్ లేదు. పరీక్షలు Python పీర్‌లను ప్రారంభిస్తాయి
దీని నుంచి `../python` తో `python -u <peer>.py`:

<!-- markdownlint-disable MD013 -->
| పీర్ | దాని వివరాలు |
| --- | --- |
| `auth_error_peer.py` | కఠినమైన 2026-07-28 stdio సర్వర్. `get_forecast` కు `WEATHER_TOKEN=let-me-in`అవసరం; లేకపోతే ఇది `-32010`ని తిరిగి ఇస్తుంది. ఇది `initialize` తో సమాధానమిస్తుంది `-32022`. టోకెన్‌తో ఇది ఆధునిక పీర్ అవుతుంది. |
| `legacy_peer.py` | స్థిరంగా ఉంచిన 2025-11-25 stdio సర్వర్. `--discover-error` ఇది ఎలా సమాధానమివ్వాలో నిర్ణయిస్తుంది `server/discover`: `-32601`, `-32602`, `-32000`, `{}`లేదా నిశ్శబ్దంగా ఉంటుంది. |
| `broken_peer.py` | నిశ్శబ్దంగా ఉండే లేదా చెత్త డేటా రాసే నిలిచిపోయిన పీర్. |
| `http_peer.py` | స్థిరంగా ఉంచిన 2025-11-25 Streamable HTTP సర్వర్; ఇది `server/discover` ను తిరిగి ఇస్తుంది: 400, 401 లేదా 403. |
<!-- markdownlint-enable MD013 -->

లోని క్లాస్‌లు `src/main/java/com/microsoft/mcp/sample/migration` ల్యాబ్ పనిని
చేస్తాయి:

- `Negotiator` కనెక్షన్ విధానం. ఇది ఆధునిక క్లయింట్ ద్వారా దీనితో ప్రోబ్ చేసి `server/discover`
  సమాధానం ఆధారంగా ప్రోటోకాల్ యుగాన్ని నిర్ణయిస్తుంది. ఇది కేవలం
  నిజం అయినప్పుడే లెగసీ క్లయింట్‌కు `Options.allowLegacy()` తిరిగి వెళ్తుంది.
  `Options.strict()` ఎప్పటికీ ఫాల్‌బ్యాక్ కాదు.
- `RecordingTransport` మరియు `RecordingLegacyTransport` SDK స్వంత
  ట్రాన్స్‌పోర్ట్‌లను చుట్టి, ప్రతి JSON-RPC సందేశాన్ని ఒకే `WireTrace`.
- `RevisionProof.prove()` లో నమోదు చేస్తాయి; ట్రేస్‌ను మాత్రమే చూసి ఏ రివిజన్ అమలైందో నిర్ణయిస్తుంది.
  `requireModern()` విసురుతుంది `SilentDowngrade` ట్రేస్‌లో
  విజయవంతమైన `server/discover` మరియు ఆ తర్వాతి ప్రతి అభ్యర్థనలో `2026-07-28`
  ఉన్నట్లు చూపించకపోతే `_meta`. దీన్ని CI గార్డ్‌గా ఉపయోగించండి.
- `Exercise.tryTool()` మరియు `tryResources()` ను తిరిగి ఇస్తాయి `Outcome`:
  `unsupported` పీర్ సామర్థ్యాన్ని ప్రకటించనప్పుడు లేదా టూల్‌ను జాబితా చేయనప్పుడు
  (ఏదీ పంపబడదు), `failed` అభ్యర్థన పంపబడి విఫలమైనప్పుడు, లేదా `ok`.
- `NegotiationException` విధానం ఇచ్చే ప్రతి ఫలితానికి ఒక సబ్‌క్లాస్‌ను కలిగి ఉంటుంది:
  `DowngradeRefused`, `NoMutualVersion`, `ModernPeer`, `PermissionDenied`,
  `PeerUnavailable`, మరియు `SilentDowngrade`. పరీక్షలు కేవలం ఏదో ఒకటి విఫలమైందని కాకుండా, దాని రకాన్ని
  తనిఖీ చేస్తాయి.

### నెట్‌వర్క్ సందేశాలను ఎలా నమోదు చేస్తారు

మీరు నిర్మించి అందించే ట్రాన్స్‌పోర్ట్‌ను రెండు SDK క్లయింట్‌లూ తీసుకుంటాయి. ఆధునిక
`McpClientTransport` కు ఒకే మెథడ్ ఉంది, `exchange()`కాబట్టి `RecordingTransport`
అభ్యర్థనను నిజమైన ట్రాన్స్‌పోర్ట్‌కు అందించే ముందు ప్రతి అభ్యర్థనను నమోదు చేస్తుంది; అలాగే
తిరిగి వచ్చే ప్రతి సందేశాన్ని నమోదు చేస్తుంది. `RecordingLegacyTransport` అదే పని
లెగసీ క్లయింట్‌లోని `sendMessage()` మరియు `connect()` మెథడ్‌ల కోసం కూడా చేస్తుంది.

క్లయింట్ పంపే ప్రతి సందేశం ఈ ర్యాపర్ గుండా వెళ్తుంది, కాబట్టి పంపిన
మెథడ్‌ల జాబితా సంపూర్ణంగా ఉంటుంది. క్లయింట్ కచ్చితంగా
`server/discover`, `tools/list`, మరియు `tools/call`లను పంపిందని పరీక్ష నిర్ధారించినప్పుడు, ఏ
`initialize` పంపబడలేదని అది నిరూపిస్తుంది. పీర్ సహకరించాల్సిన అవసరం లేదు.

## ప్రతి పరీక్ష ఏమి నిరూపిస్తుంది

పరీక్ష పేర్లు ఇలా చూపబడతాయి `Class.method`. ప్రతి క్లాస్ Python క్లాస్‌ను పోలి ఉంటుంది
లోని [`test_migration.py`](../../../../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/test_migration.py) పేరులో చివరగా ఉండే
`Tests` కు బదులుగా `Test`. ఉదాహరణకు, `StdioCompatibilityTest` దీనికి సమానం
`StdioCompatibilityTests`.

<!-- markdownlint-disable MD013 -->
| పరీక్ష | ఇది నిరూపించేది | నియమం |
| --- | --- | --- |
| `StdioCompatibilityTest.discoverSuccessRunsModern` | ఆధునిక పీర్‌తో, కఠిన క్లయింట్ `2026-07-28`ను నెగోషియేట్ చేస్తుంది. క్లయింట్ కచ్చితంగా `server/discover`, `tools/list`, `tools/call`ను పంపుతుంది, కాబట్టి `initialize`. `structuredContent` నియమం సరిపోతుంది; `outputSchema`మరియు `requireModern()` విజయవంతమవుతుంది. | రెండు యుగాలకూ పనిచేసే క్లయింట్ "**చేయాలి** తో ప్రోబ్ చేయాలి `server/discover` మరే ఇతర అభ్యర్థనను పంపకముందు" ([stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)) |
| `StdioCompatibilityTest.unsupportedVersionErrorRetriesWithoutFallback` | ఒక `-32022` ను జాబితా చేసే `2026-07-28` SDKను మళ్లీ ప్రయత్నించేలా చేస్తుంది `server/discover` ఒకసారి. లెగసీ అనుమతించినప్పటికీ, ఫలితం ఆధునికంగానే ఉంటుంది; ఫాల్‌బ్యాక్ ఉండదు. స్టబ్ ట్రాన్స్‌పోర్ట్‌ను ఉపయోగిస్తుంది. | క్లయింట్ **చేయాలి** దీనిలోని `supported` జాబితా నుంచి పరస్పరం మద్దతున్న వెర్షన్‌ను ఎంచుకుని, అభ్యర్థనను మళ్లీ ప్రయత్నించాలి" ([వెర్షనింగ్](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#protocol-version-negotiation)) |
| `StdioCompatibilityTest.noMutualVersionNeverFallsBack` | ఒక `-32022` మాత్రమే జాబితా చేసే `2099-01-01` విసురుతుంది `NoMutualVersion`, లెగసీ అనుమతించినప్పటికీ. స్టబ్‌ను ఉపయోగిస్తుంది. | వెర్షనింగ్: "అనుకూలమైన వెర్షన్ ఏదీ లేకపోతే, వినియోగదారునికి లోపాన్ని తెలియజేయండి"; stdio: "ఇలా **చేయవద్దు** కు ఫాల్‌బ్యాక్ అవ్వడం `initialize`" |
| `StdioCompatibilityTest.otherModernErrorsNeverFallBack` | `-32020` మరియు `-32021` విసురుతుంది `ModernPeer`. స్టబ్‌ను ఉపయోగిస్తుంది. | "గుర్తించబడిన ఆధునిక JSON-RPC లోపం ... ఆధునిక సర్వర్‌ను గుర్తిస్తుంది" ([వెర్షనింగ్](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#backward-compatibility-with-initialization-based-versions)) |
| `StdioCompatibilityTest.unrecognizedLegacyRepliesFallBackWhenAllowed` | `-32601`, `-32602`, `-32000`, మరియు `{}` అన్నీ ఫాల్‌బ్యాక్ అయి `initialize` కు చేరుతాయి `2025-11-25` లెగసీ అనుమతించబడినప్పుడు. ట్రేస్‌లో `server/discover`, `initialize`, `notifications/initialized`, `tools/list`ఉంటుంది, మరియు `requireModern()` దాన్ని ఇలా తిరస్కరిస్తుంది `legacy`. | ఫాల్‌బ్యాక్ **చేయకూడదు** ఒక నిర్దిష్ట ఎర్రర్ కోడ్‌పై ఆధారపడకూడదు" (stdio) |
| `StdioCompatibilityTest.silentPeerTimesOutThenFallsBackWhenAllowed` | 1-సెకను ప్రోబ్ టైమ్‌అవుట్‌లో సమాధానం రాకపోతే, అనుమతి ఉన్నప్పుడు ఫాల్‌బ్యాక్ అవుతుంది. కఠిన క్లయింట్ ఇలా విసురుతుంది `DowngradeRefused` ("సర్వర్‌ను/1 సెకనులో కనుగొనడానికి సమాధానం రాలేదు") అని బదులుగా. | "సహేతుకమైన టైమ్‌అవుట్‌లో స్పందించదు: సర్వర్ లెగసీది" (stdio) |
| `StdioCompatibilityTest.deadPeerFailsWithinTheBound` | నిశ్శబ్దంగా ఉండే లేదా చెత్త డేటా పంపే పీర్ `PeerUnavailable` 7 సెకన్లలో విసురుతుంది; ఫాల్‌బ్యాక్ జరిగిన తర్వాత కూడా. ట్రేస్ అలాగే ఉంటుంది `unproven`. | ఉత్తమ పద్ధతి: ప్రతి నిరీక్షణకు గడువు పెట్టండి |
| `SilentDowngradeTest.clientRequiringModernFailsLoudlyOnOldPeer` | వ్యతిరేకంగా కఠిన క్లయింట్ `legacy_peer` (`-32601` మరియు `-32000`) విసురుతుంది `DowngradeRefused` ఈ సందేశంతో: "సర్వర్/కనుగొనడం -32601తో విఫలమైంది (మెథడ్ కనుగొనబడలేదు)". పీర్ 2025-11-25 సర్వర్ అయి ఉండవచ్చు; కానీ ఈ క్లయింట్‌కు 2026-07-28 అవసరం, மேலும் initialize-க்கு ఫాల్‌బ్యాక్ అవదు." బయటకు వెళ్లింది కేవలం `server/discover` మాత్రమే. | లెగసీ సర్వర్‌తో ఆధునిక క్లయింట్: "stdioలో, క్లయింట్లు **చేయాలి** ముందుగా పంపి, నిర్ణయాత్మకంగా విఫలమవ్వాలి; ఆపై క్లయింట్ వినియోగదారునికి చర్య తీసుకోదగిన లోపాన్ని చూపిస్తుంది" `server/discover` " ([వెర్షనింగ్](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#compatibility-matrix)) |
| `SilentDowngradeTest.sdkPinnedModeSkipsTheProbeSoTheTraceGuardCatchesIt` | ప్రోబ్ లేని సాధారణ ఆధునిక క్లయింట్ పంపేది `tools/call` కు `legacy_peer`. పీర్ 2025 నియమాల ప్రకారం దాన్ని అమలు చేస్తుంది; SDK ఎలాంటి లోపం లేకుండా వాతావరణ సూచనను తిరిగి ఇస్తుంది. కేవలం `requireModern()` మాత్రమే ఇలా గుర్తిస్తుంది: "ట్రేస్‌లో నిరూపితం కాలేదని కనిపిస్తోంది: అభ్యర్థనలకు సమాధానాలు వచ్చాయి, కానీ హ్యాండ్‌షేక్ లేదా డిస్కవరీ విజయవంతం కాలేదు". | "ప్రోబ్ చేయడం ఇప్పటికీ **సిఫార్సు చేయబడింది**: కొన్ని లెగసీ సర్వర్‌లు ... యుగం స్పష్టంగా తెలియని మెథడ్‌ను అమలు చేస్తాయి (ఉదాహరణకు `tools/call`) ను లెగసీ అర్థంతో" (stdio) |
| `SilentDowngradeTest.legacyClientIsADeliberateChoice` | SDK యొక్క లెగసీ క్లయింట్ పంపేది `initialize` మరియు `notifications/initialized` మరియు పొందేది `2025-11-25`. ఆ ప్యాకేజీని ఎంచుకుంటేనే 2025కు వెళ్తారు. `requireModern()` అయినా ట్రేస్‌ను ఇలా తిరస్కరిస్తుంది `legacy`. | ఉత్తమ పద్ధతి: డౌన్‌గ్రేడ్‌ను స్పష్టంగా ఎంచుకునేలా చేయండి |
| `SilentDowngradeTest.traceGuardRejectsMixedEras` | రెండూ `server/discover` మరియు `initialize` విజయవంతమయ్యాయని చూపే ట్రేస్ `conflict`, మరియు `requireModern()` దాన్ని తిరస్కరిస్తుంది. | ఉత్తమ పద్ధతి: ల్యాబ్ యొక్క ట్రేస్ గార్డ్ |
| `PermissionTest.permissionErrorOnTheProbeNeverFallsBack` | `-32010` ప్రోబ్‌పై (`--guard-discover`) విసురుతుంది `PermissionDenied`, లెగసీ అనుమతించినప్పటికీ. | స్పెసిఫికేషన్‌లోని పదబంధాల నుంచి ల్యాబ్ ఉద్దేశపూర్వకంగా భిన్నంగా వ్యవహరించే విషయం; చూడండి [ఫాల్‌బ్యాక్ ఎప్పుడు చేయాలో నిర్ణయించండి](../../README.md#decide-when-to-fall-back) |
| `PermissionTest.permissionErrorOnACallFailsWithoutDowngrading` | టోకెన్ లేకపోతే, ప్రోటోకాల్ యుగం ఆధునికంగానే ఉంటుంది; `get_forecast` ఇది `failed` "JSON-RPC లోపం -32010: అనుమతి నిరాకరించబడింది: దీన్ని సెట్ చేయండి WEATHER_TOKEN". `requireModern()` అయినా విజయవంతమవుతుంది. | ఉత్తమ పద్ధతి: ఆధారాలను సరిచేయండి, ఎప్పుడూ డౌన్‌గ్రేడ్ చేయవద్దు |
| `PermissionTest.http401And403NeverTriggerDowngrade` | ప్రోబ్‌పై HTTP 401, 403 వస్తే `PermissionDenied`విసురుతుంది; కేవలం `server/discover` మాత్రమే బయటకు వెళ్తుంది. SDK యొక్క `McpHttpStatusException` దాన్ని అలాగే ఉంచుతుంది `WWW-Authenticate` సవాలు (`resource_metadata=` లేదా `insufficient_scope`). | ఉత్తమ పద్ధతి: 401, 403 ఇవి ఎక్కడి నుంచి వస్తాయంటే [అధికారీకరణ](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)నుంచి; వెర్షనింగ్ నుంచి కాదు |
| `PermissionTest.httpEmpty400FallsBackOnlyWhenAllowed` | ఖాళీ 400 వల్ల strict client exception విసురుతుంది `DowngradeRefused`. legacy అనుమతించబడితే, legacy HTTP client అదే URL వద్ద fallback అవుతుంది, మరియు `get_forecast` ఎలాంటి credentials లేకుండానే పనిచేస్తుంది. అందుకే fallback opt-in. | "On `400 Bad Request`, client **SHOULD** fallback చేయడానికి ముందు response bodyని పరిశీలించాలి"; "body ఖాళీగా ఉంటే లేదా గుర్తించబడిన modern JSON-RPC error కాకపోతే, fallback చేయాలి `initialize`" ([Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#backward-compatibility)) |
| `OutputSchemaTest.structuredContentMatchesTheOutputSchema` | చెల్లుబాటు అయ్యే `structuredContent` అనేది `ok` రెండు యుగాల్లోనూ. | "Servers **MUST** ఈ schemaకి అనుగుణమైన structured results అందించాలి" ([tools](https://modelcontextprotocol.io/specification/2026-07-28/server/tools#output-schema)) |
| `OutputSchemaTest.structuredContentThatBreaksTheSchemaIsRejected` | లో `--bad-output`, modern client తప్పు contentని తనిఖీ చేయకుండానే తిరిగి ఇస్తుంది, కాబట్టి `Exercise` దాన్ని validate చేసి ఈ సందేశాన్ని నివేదిస్తుంది `failed` ("చెల్లని structured content: ..."). legacy client దానిని స్వయంగా తిరస్కరిస్తుంది ("Tool call result validation failed"). తప్పు content నెట్‌వర్క్ ద్వారా పంపబడింది, కనుక tool నిజంగానే అమలైంది. | "Clients **SHOULD** ఈ schemaకి అనుగుణంగా structured resultsని validate చేయాలి" (tools) |
| `UnsupportedFeatureTest.unsupportedFeatureIsReportedNotFailed` | రెండు యుగాల్లోనూ, `resources` మరియు `get_alerts` tool `unsupported`ఆక్రమించబడ్డాయి. కనెక్ట్ అయిన తర్వాత పంపబడే ఏకైక request `tools/list`; ఇవేవీ `resources/list` లేదా `tools/call` వెళ్లవు. | ఆచరణలో: unsupported, failedలకు వేర్వేరు పరిష్కారాలు అవసరం; చూడండి [Unsupported అంటే failed కాదు](../../README.md#unsupported-isnt-failed) |
| `TraceTest.committedTracesProveOldAndNew` | లోని transcripts విషయంలో Java trace guard, Python దానితో ఏకీభవిస్తుంది `../python/traces`: `before` ఉంది `legacy` వద్ద `2025-11-25`, `after` విజయవంతమవుతుంది `requireModern()` ఏదీ లేకుండా `initialize`, మరియు `fallback` ఉంటుంది `legacy` తర్వాత `-32601` probe ప్రత్యుత్తరం. | ఆచరణలో: ప్రతి భాషను ఒకే transcriptతో తనిఖీ చేయండి |
<!-- markdownlint-enable MD013 -->

## గమనించిన SDK ప్రవర్తన

ఇవి 2026-12-05న Java SDK 2.2.0, JDK
25.0.5.1+2, Maven 3.9.11, మరియు Windowsలో Python 3.13.14తో చేసిన పరీక్షా పరుగు ఫలితాలు.

- **స్వయంచాలక fallback లేదు.** modern client ఎప్పుడూ పంపదు `initialize`, మరియు
  దాని version జాబితాను మీరు మార్చలేరు: `protocolVersions()` బిల్డర్ మెథడ్
  ప్యాకేజీకి మాత్రమే అందుబాటులో ఉంటుంది (`McpClient.java` L165), మరియు జాబితా డిఫాల్ట్‌గా
  `[2026-07-28]` (L91)కు ఉంటుంది. legacy client ఎల్లప్పుడూ పంపుతుంది `initialize`.
  రెండు యుగాలకూ మద్దతివ్వడానికి, మీ కోడ్ clientని ఎంచుకుంటుంది; అలాగే `Negotiator` కూడా చేస్తుంది.
- **స్వయంచాలక probe లేదు.** modern client `server/discover` మీరు పిలిచినప్పుడే
  దాన్ని పిలుస్తారు `discover()`. అది లేకుండా, పాత peerకి చేసిన call విజయవంతం కావచ్చు
  నిశ్శబ్దంగా; ఇదే `sdkPinnedModeSkipsTheProbeSoTheTraceGuardCatchesIt` చూపిస్తుంది.
- **లేని `resultType` గా పరిగణించబడుతుంది `complete`.** 2025 ప్రత్యుత్తరంలో
  `resultType`లేదు, అయినా modern client దాన్ని అంగీకరిస్తుంది. అదే
  [పాఠం 18 Java README](../../../18-multi-round-trip/solution/java/README.md#what-the-java-sdk-does-and-doesnt-do-here)
  అదే లోటును వివరిస్తుంది.
- **ఒక `{}` ప్రత్యుత్తరం ఇలా decode అవుతుంది: `DiscoverResult`.** SDK డిఫాల్ట్ విలువలను నింపుతుంది
  మరియు హెచ్చరికను లాగ్ చేస్తుంది. `Negotiator` raw ప్రత్యుత్తరంలో తనిఖీ చేస్తుంది
  `supportedVersions`, కాబట్టి `{}` legacyగా పరిగణించబడుతుంది.
- **modern client తనిఖీ చేయదు `outputSchema`.** `Exercise` validate చేస్తుంది
  `structuredContent` SDKలోని స్వంత `JsonSchemaValidator`
  (`McpJsonDefaults.getSchemaValidator()`).
- **legacy client తనిఖీ చేస్తుంది `outputSchema`** మీరు ప్రారంభించినప్పుడు
  `enableCallToolSchemaCaching(true)`. ఆ తర్వాత అది ఈ exception విసురుతుంది
  `IllegalArgumentException` ("Tool call result validation failed").
  క్యాషింగ్ ఆన్‌లో ఉంటే, అది `tools/list` లోపల `initialize()`నూ పంపుతుంది; అందుకే
  fallback trace చివర ఇలా ఉంటుంది `tools/list`.
- **`-32022` ఒకసారి మళ్లీ ప్రయత్నించబడుతుంది** దాని versionలలో మొదటిదానితో
  లోపం యొక్క `supported` జాబితాలో ఉంటుంది. లేకపోతే client ఈ exception విసురుతుంది
  `McpException`. `-32021` ఇలా వస్తుంది `McpMissingClientCapabilityException`,
  యొక్క subclassగా `McpException`.
- **HTTP లోపాల వివరాలు అలాగే ఉంటాయి.** `McpHttpStatusException` కలిగి ఉంది
  `statusCode()`, `headers()`, మరియు `body()`, కాబట్టి మీరు
  `WWW-Authenticate` challengeని చదివి auth ప్రవాహాన్ని ప్రారంభించవచ్చు.
- **modern stdio transport, JSON-RPC కాని పంక్తులను విస్మరిస్తుంది**, కాబట్టి
  చెత్త peer నిశ్శబ్ద peerలా కనిపిస్తుంది: probe ఇలా ముగుస్తుంది
  `McpTimeoutException`.
- **stdio fallback peerని మళ్లీ ప్రారంభిస్తుంది.** రెండు clientలకూ ఒకే
  transport ఉండదు, కాబట్టి legacy client కొత్త processని ప్రారంభిస్తుంది. HTTPలో అది
  అదే URLని మళ్లీ ఉపయోగిస్తుంది.

## మద్దతు లేదని భావించినవి

Java SDK 2.2.0 అందించని అంశాలు ఇవి. పరీక్షలు వీటిని
విఫలాలుగా కాకుండా ఆశించిన ప్రవర్తనగా పరిగణిస్తాయి:

- **స్వయంచాలక dual-era mode.** Pythonలోని `mode="auto"` మరియు TypeScriptలోని
  `versionNegotiation: { mode: 'auto' }` వాటికి Javaలో సమానమైనవి లేవు;
  దీనికి ఆధారం [గమనించిన SDK ప్రవర్తన](#observed-sdk-behavior)లో ఉంది. కాబట్టి
  Pythonలోని `test_sdk_auto_mode_downgrades_on_a_bare_401` కు Javaలో
  సమానమైనది లేదు: downgrade చేసే auto mode లేదు.
- **modern clientలో protocol versionను ఎంచుకోవడం.**
- **modern clientలో output-schema validation.** `Exercise` అది చేస్తుంది.
- **లేని దాన్ని తిరస్కరించడం `resultType`.** decode చేసిన ఫలితం
  ఆ ఫీల్డ్ లేదని తెలియజేయదు, కాబట్టి trace guard మాత్రమే తనిఖీగా మిగులుతుంది.
- **Tasks సహా పొడిగింపులు.** చూడండి
  [కార్డ్](../../cards/java.md#tier-and-extensions).

## LangChain4j కాదు, అధికారిక SDK

ఈ test suite ఉపయోగించేది `io.modelcontextprotocol.sdk:mcp`, అధికారిక Java SDK, ఇది
లోని [SDK జాబితాలో](https://modelcontextprotocol.io/docs/sdk)ఉంది. LangChain4j
అధికారిక MCP SDK కాదు; LangChain4j నమూనా 2026-07-28 నాటి అనుగుణతను చూపదు.
Spring AI 2.1.0 అధికారిక SDKపై నిర్మించబడింది, కానీ మీరు
సెట్ చేయకపోతే ఇది legacy protocolనే ఉపయోగిస్తుంది `protocol: MODERN`; చూడండి
[కార్డ్](../../cards/java.md#choose-the-library).

## ధృవీకరించబడలేదు

- **నమూనా CI.** ఈ ఫోల్డర్ నమోదు చేయబడింది `.github/samples.json`, మరియు
  `python .github/scripts/samples_ci.py --run` స్థానికంగా విజయవంతమైంది (19 పరీక్షలు).
  GitHub Actionsలో ఇది ఇంకా అమలు కాలేదు. peerలను ప్రారంభించడానికి Maven jobకి
  runnerలో Python అవసరం.
- **macOS మరియు Linux.** Windowsలో మాత్రమే అమలు చేశారు. peerలు, timeoutలు
  OSపై ఆధారపడవు, కానీ లాగ్ పంక్తులు మారవచ్చు.
- **Spring AI `protocol: MODERN`.** ఈ suite నేరుగా SDKని ఉపయోగిస్తుంది.
- **`-32022`, `-32020`, మరియు `-32021` నిజమైన peer నుంచి.** వాటిని పంపే నిల్వ చేసిన peer ఏదీ లేదు, కాబట్టి ఈ పరీక్షలు stub transportని ఉపయోగిస్తాయి.
  వాటిని
- **HTTP 5xx, 405, 3xx, మరియు HTTP timeoutలను.** `Negotiator` ఒక
  సేవా అంతరాయంగా పరిగణిస్తుంది (`PeerUnavailable`), కానీ నిల్వ చేసిన peer ఏదీ వాటిని పంపదు, కాబట్టి ఏ పరీక్షా
  వాటిని కవర్ చేయదు.
- **traceలోని చెత్త పంక్తిని.** modern stdio transport విస్మరిస్తుంది
  అది `RecordingTransport` చూడకముందే, కాబట్టి traceలో అది కనిపించదు.
- **`modern_peer.py`.** దీనికి Python SDK అవసరం. ఈ suite
  ప్రామాణిక లైబ్రరీని `auth_error_peer.py` modern peerగా tokenతో ఉపయోగిస్తుంది, కాబట్టి
  Python కోసం మీరు ఏదీ ఇన్‌స్టాల్ చేయనవసరం లేదు.
- **Pythonలోని ఇతర తనిఖీలు.** `RegistrationTests` Python server యొక్క
  `x-mcp-header` నమోదును తనిఖీ చేసి,
  `test_fresh_captures_match_the_committed_traces` transcriptలను మళ్లీ రికార్డ్ చేస్తాయి
  Python SDKతో. ఈ suite client-మాత్రమే; ఈ రెండూ ఇందులో లేవు.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**అస్వీకరణ**:
ఈ పత్రం AI అనువాద సేవ [Co-op Translator](https://github.com/Azure/co-op-translator) ఉపయోగించి అనువదించబడింది. మేము ఖచ్చితత్వానికి ప్రయత్నిస్తున్నప్పటికీ, ఆటోమేటెడ్ అనువాదాలు తప్పులు లేదా అసమగ్రతలను కలిగి ఉండవచ్చు. దాని స్వదేశ భాషలో ఉన్న అసలు పత్రాన్ని అధికారం కలిగిన మూలంగా పరిగణించాలి. కీలకమైన సమాచారం కోసం, ప్రొఫెషనల్ మానవ అనువాదాన్ని సిఫారసు చేస్తాము. ఈ అనువాదం ఉపయోగం వల్ల కలిగే ఏవైనా అపార్థాలు లేదా తప్పుదారులు కోసం మేము బాధ్యత వహించము.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->