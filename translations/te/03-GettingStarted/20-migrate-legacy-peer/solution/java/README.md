# జావాలో పాత-పీర్ వ్యాయామం

> ఈ పాఠం లక్ష్యంగా పెట్టుకున్నది [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

ఇది పాఠంలోని పాత-పీర్/ఆధునిక-పీర్ వ్యాయామానికి జావా రూపం. మీరు
అధికారిక
[MCP Java SDK 2.2.0](https://github.com/modelcontextprotocol/java-sdk/releases/tag/v2.2.0)
ను [Python పరిష్కారం](../python/README.md) ఉపయోగించే
అదే స్థిరపరిచిన పీర్‌లకు కనెక్ట్ చేసి, ఏ ప్రోటోకాల్ రివిజన్ అమలైందో వైర్ ఆధారంగా నిరూపిస్తారు. ఇందులో ప్రధాన ఫీచర్లు మాత్రమే ఉన్నాయి
జావా కోసం ఎలాంటి ఎక్స్‌టెన్షన్ వ్యాయామాలు లేవు.

Java SDK 2.2.0లో ఆటోమేటిక్ ఫాల్‌బ్యాక్ లేదు. దాని ఆధునిక క్లయింట్
(`io.modelcontextprotocol.modern.client`) 2026-07-28 మాత్రమే మాట్లాడుతుంది; ఎప్పటికీ
పంపదు `initialize`. దాని లెగసీ క్లయింట్ (`io.modelcontextprotocol.client`)
2025 రివిజన్‌లనే మాట్లాడుతుంది, అలాగే ఎల్లప్పుడూ దీనితో ప్రారంభమవుతుంది `initialize`. వీటిలో ఏదీ మరొకదానికి
మారదు. కాబట్టి ఈ పరిష్కారం డౌన్‌గ్రేడ్‌ను స్పష్టమైన,
ఎంచుకుని అమలు చేసే ఎంపికగా చేస్తుంది. 2026-07-28 అవసరమయ్యే క్లయింట్ పాత పీర్‌తో
నిశ్శబ్దంగా 2025-11-25లో నడవకుండా, స్పష్టంగా విఫలమవుతుందని పరీక్షలు చూపిస్తాయి.

ముందుగా చదవండి: [పాఠాన్ని](../../README.md) మరియు
[Java మైగ్రేషన్ కార్డును](../../cards/java.md) ఇవి ఈ
సూట్ తనిఖీ చేసే నియమాలను వివరిస్తాయి.

## ముందస్తు అవసరాలు

- Temurin JDK 25 (25.0.5.1+2తో తనిఖీ చేయబడింది) మరియు Maven 3.9.x (దీనితో తనిఖీ చేయబడింది
  3.9.11).
- మీ కంప్యూటరులో Python 3.10 లేదా తదుపరిది `PATH` వంటి `python`. పీర్‌లు
  Python స్టాండర్డ్ లైబ్రరీని మాత్రమే ఉపయోగిస్తాయి కాబట్టి, వాటి కోసం మీరు ఏదీ ఇన్‌స్టాల్ చేయనవసరం లేదు. మీ
  ఇంటర్‌ప్రిటర్‌కు వేరే పేరు ఉంటే, `PYTHON` ఎన్విరాన్‌మెంట్ వేరియబుల్‌ను సెట్ చేయండి, ఉదాహరణకు
  ఇలా `$env:PYTHON = "python3"`.

ఈ ప్రాజెక్ట్ లాగ్‌ల కోసం `io.modelcontextprotocol.sdk:mcp` 2.2.0, `slf4j-simple`
2.0.20ను, అలాగే JUnit 6.1.3ను స్థిరంగా ఉపయోగిస్తుంది.

## పరీక్షలను అమలు చేయండి

ఈ ఫోల్డర్ నుంచి:

```powershell
mvn -B -ntp verify
```

సుమారు 20 సెకన్లలో `Tests run: 19, Failures: 0, Errors: 0, Skipped: 0` మరియు
`BUILD SUCCESS` అమలవుతాయని ఆశించండి. ప్రతి పరీక్ష దాని స్వంత పీర్ ప్రాసెస్‌ను ప్రారంభించి
పరీక్ష ముగిసినప్పుడు దాన్ని ఆపుతుంది. ఒక క్లాస్‌ను మాత్రమే అమలు చేయడానికి, దీన్ని జోడించండి
`-Dtest=SilentDowngradeTest`.

అమలులో ఉద్దేశపూర్వకంగా కొన్ని SDK లాగ్ లైన్‌లు కూడా ముద్రితమవుతాయి. ఇవి ఆశించినవే:

- `DiscoverResult: missing required fields during deserialization;
  substituting defaults`: లెగసీ పీర్ ప్రోబ్‌కు `{}`.
- `Ignoring a malformed message from the server` తో సమాధానమిచ్చింది; అలాగే
  `Error processing inbound message for line: <html>502 Bad Gateway</html>`:
  గార్బేజ్ పీర్‌ను ఆధునిక, ఆ తర్వాత లెగసీ ట్రాన్స్‌పోర్ట్ చూసిన విధంగా.
- `Tool call result validation failed`: లెగసీ క్లయింట్ తిరస్కరిస్తోంది
  `--bad-output`.
- `MCP server process failed with code 1`: Windows ఈ ఎగ్జిట్ కోడ్‌ను నివేదిస్తుంది
  లెగసీ క్లయింట్ పీర్‌ను ఆపినప్పుడు.

## సూట్ ఎలా పనిచేస్తుంది

ఈ సూట్‌లో MCP సర్వర్ ఉండదు. పరీక్షలు Python పీర్‌లను ప్రారంభిస్తాయి
నుంచి `../python` తో `python -u <peer>.py`:

<!-- markdownlint-disable MD013 -->
| పీర్ | దాని స్వరూపం |
| --- | --- |
| `auth_error_peer.py` | కఠినమైన 2026-07-28 stdio సర్వర్. `get_forecast` దీనికి `WEATHER_TOKEN=let-me-in`అవసరం, లేకపోతే ఇది `-32010`తిరిగి ఇస్తుంది. ఇది `initialize` తో సమాధానమిస్తుంది `-32022`. టోకెన్‌తో ఇది ఆధునిక పీర్ అవుతుంది. |
| `legacy_peer.py` | స్థిరపరిచిన 2025-11-25 stdio సర్వర్. `--discover-error` ఇది ఎలా సమాధానమివ్వాలో ఎంచుకుంటుంది `server/discover`: `-32601`, `-32602`, `-32000`, `{}`, లేదా మౌనంగా ఉంటుంది. |
| `broken_peer.py` | మౌనంగా ఉండే లేదా గార్బేజ్ రాసే డెడ్ పీర్. |
| `http_peer.py` | స్థిరపరిచిన 2025-11-25 Streamable HTTP సర్వర్. ఇది `server/discover` తో సమాధానమిస్తుంది: 400, 401 లేదా 403. |
<!-- markdownlint-enable MD013 -->

లోని క్లాస్‌లు `src/main/java/com/microsoft/mcp/sample/migration` ల్యాబ్ పనిని
చేస్తాయి:

- `Negotiator` కనెక్షన్ విధానం. ఇది `server/discover`
  ను ఆధునిక క్లయింట్ ద్వారా ప్రోబ్ చేసి, వచ్చిన సమాధానం ఆధారంగా యుగాన్ని నిర్ణయిస్తుంది. ఇది
  నిజం అయినప్పుడు మాత్రమే `Options.allowLegacy()` లెగసీ క్లయింట్‌కు తిరిగి వెళ్తుంది.
  `Options.strict()` ఎప్పుడూ ఫాల్‌బ్యాక్ చేయదు.
- `RecordingTransport` మరియు `RecordingLegacyTransport` SDK సొంత
  ట్రాన్స్‌పోర్ట్‌లను చుట్టి, ప్రతి JSON-RPC సందేశాన్ని ఒకే `WireTrace`.
- `RevisionProof.prove()` లో నమోదు చేస్తాయి; ట్రేస్‌ను మాత్రమే చూసి ఏ రివిజన్ అమలైందో నిర్ణయిస్తుంది.
  `requireModern()` విఫలమవుతుంది `SilentDowngrade` ట్రేస్‌లో
  విజయవంతమైన `server/discover` మరియు ఆ తర్వాతి ప్రతి అభ్యర్థనలో `2026-07-28`
  ఉన్నాయని నిరూపితమైనప్పుడే `_meta`. దీన్ని CI గార్డ్‌గా ఉపయోగించండి.
- `Exercise.tryTool()` మరియు `tryResources()` ఒక `Outcome`:
  `unsupported` పీర్ సామర్థ్యాన్ని ప్రకటించకపోయినా లేదా టూల్‌ను జాబితా చేయకపోయినా
  (ఏదీ పంపబడదు), `failed` అభ్యర్థన పంపబడి విఫలమైనప్పుడు, లేదా `ok`.
- `NegotiationException` విధానం ఫలితాల్లో ప్రతిదానికి ఒక సబ్‌క్లాస్‌ను కలిగి ఉంటుంది:
  `DowngradeRefused`, `NoMutualVersion`, `ModernPeer`, `PermissionDenied`,
  `PeerUnavailable`, మరియు `SilentDowngrade`. పరీక్షలు కేవలం
  ఏదో ఒకటి విఫలమైందని మాత్రమే కాక, దాని రకాన్ని కూడా నిర్ధారిస్తాయి.

### వైర్ డేటా ఎలా నమోదు చేయబడుతుంది

రెండు SDK క్లయింట్లకూ మీరు నిర్మించి అందించే ట్రాన్స్‌పోర్ట్‌ను ఉపయోగించవచ్చు. ఆధునిక క్లయింట్
`McpClientTransport` కు ఒకే మెథడ్ ఉంది, `exchange()`కాబట్టి `RecordingTransport`
అభ్యర్థనను నిజమైన ట్రాన్స్‌పోర్ట్‌కు అందించే ముందు దాన్ని నమోదు చేస్తుంది; అలాగే
తిరిగి వచ్చే ప్రతి సందేశాన్నీ నమోదు చేస్తుంది. `RecordingLegacyTransport` లెగసీ
క్లయింట్‌ కోసం కూడా ఇదే `sendMessage()` మరియు `connect()` మెథడ్‌లను చేస్తుంది.

క్లయింట్ పంపే ప్రతి సందేశం ఈ రాపర్ గుండా వెళుతుంది కాబట్టి, పంపిన
మెథడ్‌ల జాబితా సంపూర్ణంగా ఉంటుంది. క్లయింట్ కచ్చితంగా
`server/discover`, `tools/list`మరియు `tools/call`పంపిందని పరీక్ష నిర్ధారించినప్పుడు, ఏ
`initialize` పంపబడలేదని అది నిరూపిస్తుంది. పీర్ సహకరించాల్సిన అవసరం లేదు.

## ప్రతి పరీక్ష ఏమి నిరూపిస్తుంది

పరీక్ష పేర్లు `Class.method`గా చూపబడ్డాయి. ప్రతి క్లాస్ Python క్లాస్‌ను పోలి ఉంటుంది
లో [`test_migration.py`](../../../../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/test_migration.py) పేరు ముగిసే
`Tests` కు బదులుగా `Test`. ఉదాహరణకు, `StdioCompatibilityTest` దీనికి సరిపోతుంది
`StdioCompatibilityTests`.

<!-- markdownlint-disable MD013 -->
| పరీక్ష | అది నిరూపించేది | నియమం |
| --- | --- | --- |
| `StdioCompatibilityTest.discoverSuccessRunsModern` | ఆధునిక పీర్‌తో, కఠినమైన క్లయింట్ `2026-07-28`ను చర్చించి అంగీకరిస్తుంది. క్లయింట్ కచ్చితంగా `server/discover`, `tools/list`, `tools/call`ను పంపుతుంది; అందువల్ల ఏ `initialize`. `structuredContent` ను కూడా `outputSchema`తో సరిపోల్చి, `requireModern()` విజయవంతమవుతుంది. | రెండు యుగాల క్లయింట్ "**చేయాలి** తో ప్రోబ్ చేయడం `server/discover` మరే ఇతర అభ్యర్థననైనా పంపే ముందు" ([stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)) |
| `StdioCompatibilityTest.unsupportedVersionErrorRetriesWithoutFallback` | అభ్యర్థనల జాబితాలో `-32022` ఉన్న `2026-07-28` SDKను మళ్లీ ప్రయత్నించేలా చేస్తుంది `server/discover` ఒకసారి. లెగసీ అనుమతించినప్పటికీ, ఫలితం ఆధునికమే; ఫాల్‌బ్యాక్ జరగదు. స్టబ్ ట్రాన్స్‌పోర్ట్‌ను ఉపయోగిస్తుంది. | క్లయింట్ **చేయాలి** నుంచి పరస్పరం మద్దతిచ్చే వెర్షన్‌ను ఎంచుకుని, అభ్యర్థనను మళ్లీ ప్రయత్నించడం" `supported` వెర్షనింగ్ ([వెర్షనింగ్](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#protocol-version-negotiation)) |
| `StdioCompatibilityTest.noMutualVersionNeverFallsBack` | ఒక `-32022` మాత్రమే జాబితా చేసే `2099-01-01` విఫలమవుతుంది `NoMutualVersion`, లెగసీ అనుమతించినప్పటికీ. స్టబ్‌ను ఉపయోగిస్తుంది. | వెర్షనింగ్: "అనుకూల వెర్షన్ ఏదీ లేకపోతే వినియోగదారుకు లోపాన్ని చూపించండి"; stdio: " **వద్దు** కు ఫాల్‌బ్యాక్ కావడం `initialize`" |
| `StdioCompatibilityTest.otherModernErrorsNeverFallBack` | `-32020` మరియు `-32021` విఫలమవుతుంది `ModernPeer`. స్టబ్‌ను ఉపయోగిస్తుంది. | "గుర్తించబడిన ఆధునిక JSON-RPC లోపం ... ఆధునిక సర్వర్‌ను గుర్తిస్తుంది" ([వెర్షనింగ్](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#backward-compatibility-with-initialization-based-versions)) |
| `StdioCompatibilityTest.unrecognizedLegacyRepliesFallBackWhenAllowed` | `-32601`, `-32602`, `-32000`, మరియు `{}` అన్నీ ఫాల్‌బ్యాక్ అయ్యేది `initialize` కు `2025-11-25` లెగసీ అనుమతించినప్పుడు. ట్రేస్ `server/discover`, `initialize`, `notifications/initialized`, `tools/list`గా ఉంటుంది; అలాగే `requireModern()` దాన్ని `legacy`. | ఫాల్‌బ్యాక్ **కూడదు** ఒక నిర్దిష్ట ఎర్రర్ కోడ్‌పై ఆధారపడటం" (stdio) |
| `StdioCompatibilityTest.silentPeerTimesOutThenFallsBackWhenAllowed` | 1-సెకను ప్రోబ్ టైమ్‌అవుట్‌లో సమాధానం రాకపోతే, అనుమతి ఉన్నప్పుడు ఫాల్‌బ్యాక్ అవుతుంది. కఠినమైన క్లయింట్ విఫలమయ్యే బదులు `DowngradeRefused` ("సర్వర్‌ను/1 సెకనులో కనుగొనడానికి సమాధానం లేదు") అనే సందేశాన్ని ఇస్తుంది. | "సహేతుకమైన టైమ్‌అవుట్‌లో స్పందించకపోతే: సర్వర్ లెగసీది" (stdio) |
| `StdioCompatibilityTest.deadPeerFailsWithinTheBound` | మౌనంగా ఉండే లేదా గార్బేజ్ పీర్ `PeerUnavailable` ఫాల్‌బ్యాక్ తర్వాత కూడా 7 సెకన్లలోపు విఫలమవుతుంది. ట్రేస్ `unproven`. | అభ్యాసం: ప్రతి నిరీక్షణకు పరిమితి విధించండి |
| `SilentDowngradeTest.clientRequiringModernFailsLoudlyOnOldPeer` | దీనికి ఎదురుగా ఉన్న కఠినమైన క్లయింట్ `legacy_peer` (`-32601` మరియు `-32000`) విఫలమై `DowngradeRefused` "సర్వర్/కనుగొనడం -32601తో విఫలమైంది (మెథడ్ కనుగొనబడలేదు)" అనే సందేశాన్ని ఇస్తుంది. పీర్ 2025-11-25 సర్వర్ అయి ఉండవచ్చు, కానీ ఈ క్లయింట్‌కు 2026-07-28 అవసరం; initializeకు ఫాల్‌బ్యాక్ కాదు." కేవలం `server/discover` మాత్రమే పంపబడింది. | లెగసీ సర్వర్‌తో ఆధునిక క్లయింట్: "stdioలో, క్లయింట్లు **చేయాలి** పంపడం `server/discover` ముందుగా, తద్వారా ఫలితం స్థిరంగా విఫలమవుతుంది; ఆ తర్వాత క్లయింట్ వినియోగదారుకు సమస్యను పరిష్కరించేందుకు ఉపయోగపడే లోపాన్ని చూపిస్తుంది" ([వెర్షనింగ్](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#compatibility-matrix)) |
| `SilentDowngradeTest.sdkPinnedModeSkipsTheProbeSoTheTraceGuardCatchesIt` | ప్రోబ్ లేని సాధారణ ఆధునిక క్లయింట్, `tools/call` ను `legacy_peer`కు పంపుతుంది. పీర్ దాన్ని 2025 నియమాల ప్రకారం అమలు చేస్తుంది; SDK ఎలాంటి లోపం లేకుండా వాతావరణ అంచనాను తిరిగి ఇస్తుంది. కేవలం `requireModern()` మాత్రమే దీనిని గుర్తిస్తుంది: "అభ్యర్థనలకు సమాధానం వచ్చింది, కానీ హ్యాండ్‌షేక్ లేదా డిస్కవరీ ఏదీ విజయవంతం కాలేదు; ట్రేస్ ఇంకా నిరూపితం కాలేదు". | "ప్రోబ్ చేయడం ఇప్పటికీ **సిఫార్సు చేయబడింది**: కొన్ని లెగసీ సర్వర్లు ... యుగం అస్పష్టంగా ఉన్న ఒక మెథడ్‌ను అమలు చేస్తాయి (ఉదాహరణకు `tools/call`) ను లెగసీ అర్థాల ప్రకారం" (stdio) |
| `SilentDowngradeTest.legacyClientIsADeliberateChoice` | SDK యొక్క లెగసీ క్లయింట్ పంపేది `initialize` మరియు `notifications/initialized` దీనికి `2025-11-25`సమాధానం పొందుతుంది. ఆ ప్యాకేజీని ఎంచుకుంటేనే 2025ను పొందుతారు. `requireModern()` అయినా ట్రేస్‌ను ఇలా తిరస్కరిస్తుంది: `legacy`. | అభ్యాసం: డౌన్‌గ్రేడ్‌ను స్పష్టమైన ఎంపికగా చేయండి |
| `SilentDowngradeTest.traceGuardRejectsMixedEras` | రెండూ ఉన్న ట్రేస్ `server/discover` మరియు `initialize` విజయవంతమయ్యాయని నిరూపిస్తుంది `conflict`, అలాగే `requireModern()` దాన్ని తిరస్కరిస్తుంది. | అభ్యాసం: ల్యాబ్ ట్రేస్ గార్డ్ |
| `PermissionTest.permissionErrorOnTheProbeNeverFallsBack` | `-32010` ప్రోబ్‌పై (`--guard-discover`) విఫలమవుతుంది `PermissionDenied`, లెగసీకి అనుమతి ఉన్నప్పటికీ. | స్పెసిఫికేషన్‌లోని పదప్రయోగం నుంచి ల్యాబ్ ఉದ್ದేశపూర్వకంగా వైదొలిగింది; చూడండి: [ఫాల్‌బ్యాక్ ఎప్పుడు చేయాలో నిర్ణయించండి](../../README.md#decide-when-to-fall-back) |
| `PermissionTest.permissionErrorOnACallFailsWithoutDowngrading` | టోకెన్ లేకపోతే, యుగం ఆధునికంగానే ఉంటుంది; అలాగే `get_forecast` ఇది `failed` "JSON-RPC లోపం -32010: అనుమతి నిరాకరించబడింది: దీన్ని సెట్ చేయండి WEATHER_TOKEN". `requireModern()` అయినా విజయవంతమవుతుంది. | అభ్యాసం: ఆధారాలను సరిచేయండి, ఎప్పుడూ డౌన్‌గ్రేడ్ చేయవద్దు |
| `PermissionTest.http401And403NeverTriggerDowngrade` | ప్రోబ్‌పై HTTP 401, 403 వచ్చినప్పుడు `PermissionDenied`విఫలమవుతుంది; కేవలం `server/discover` మాత్రమే పంపబడింది. SDK యొక్క `McpHttpStatusException` ను అలాగే ఉంచుతుంది `WWW-Authenticate` ఛాలెంజ్‌ను (`resource_metadata=` లేదా `insufficient_scope`). | అభ్యాసం: 401, 403 లోపాలు వస్తాయి [ఆథరైజేషన్](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)నుంచి, వెర్షనింగ్ నుంచి కాదు. |
| `PermissionTest.httpEmpty400FallsBackOnlyWhenAllowed` | ఖాళీ 400 స్పందన కఠినమైన క్లయింట్‌లో ఎక్సెప్షన్‌ను కలిగిస్తుంది `DowngradeRefused`. పాత విధానాన్ని అనుమతించినప్పుడు, పాత HTTP క్లయింట్ అదే URL వద్ద ప్రత్యామ్నాయంగా పనిచేస్తుంది, అలాగే `get_forecast` ఎలాంటి క్రెడెన్షియల్స్ లేకుండానే పనిచేస్తుంది. అందుకే ఈ ప్రత్యామ్నాయాన్ని స్పష్టంగా ప్రారంభించాలి. | "పై `400 Bad Request`, క్లయింట్ **తప్పనిసరిగా** ప్రత్యామ్నాయానికి మారే ముందు స్పందన బాడీని పరిశీలించాలి"; "బాడీ ఖాళీగా ఉంటే లేదా గుర్తించబడిన ఆధునిక JSON-RPC లోపం కాకపోతే, దీనికి ప్రత్యామ్నాయంగా మారండి `initialize`" ([Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#backward-compatibility)) |
| `OutputSchemaTest.structuredContentMatchesTheOutputSchema` | చెల్లుబాటు అయ్యేది `structuredContent` ఉంది `ok` రెండు కాలాల్లోనూ. | "సర్వర్లు **తప్పనిసరిగా** ఈ స్కీమాకు అనుగుణమైన నిర్మిత ఫలితాలను అందించాలి" ([టూల్స్](https://modelcontextprotocol.io/specification/2026-07-28/server/tools#output-schema)) |
| `OutputSchemaTest.structuredContentThatBreaksTheSchemaIsRejected` | ఉన్నప్పుడు `--bad-output`, ఆధునిక క్లయింట్ తప్పు కంటెంట్‌ను తనిఖీ చేయకుండానే తిరిగి ఇస్తుంది, కాబట్టి `Exercise` దాన్ని ధృవీకరించి ఇలా నివేదిస్తుంది `failed` ("Invalid structured content: ..."). పాత క్లయింట్ దాన్ని స్వయంగా తిరస్కరిస్తుంది ("Tool call result validation failed"). తప్పు కంటెంట్ వైర్‌పై ఉంది, కాబట్టి టూల్ నిజంగానే అమలైంది. | "క్లయింట్లు **చేయాలి** ఈ స్కీమాతో నిర్మిత ఫలితాలను ధృవీకరించాలి" (టూల్స్) |
| `UnsupportedFeatureTest.unsupportedFeatureIsReportedNotFailed` | రెండు కాలాల్లోనూ, `resources` మరియు `get_alerts` టూల్ `unsupported`తో అనుసంధానమైన తర్వాత, పంపబడే ఏకైక అభ్యర్థన `tools/list`గానీ `resources/list` గానీ `tools/call` పంపబడవు. | ఆచరణలో: మద్దతు లేనివి, విఫలమైనవి వేర్వేరు పరిష్కారాలు అవసరం చేస్తాయి; చూడండి [మద్దతు లేనిది విఫలమైనది కాదు](../../README.md#unsupported-isnt-failed) |
| `TraceTest.committedTracesProveOldAndNew` | Java ట్రేస్ గార్డ్, ఈ ట్రాన్స్క్రిప్ట్‌లపై Python దానితో ఏకీభవిస్తుంది `../python/traces`: `before` ఉంది `legacy` వద్ద `2025-11-25`, `after` విజయవంతమవుతుంది `requireModern()` ఏమీ లేకుండా `initialize`, మరియు `fallback` ఉంది `legacy` తర్వాత `-32601` ప్రోబ్ స్పందన. | ఆచరణలో: ప్రతి భాషను ఒకే ట్రాన్స్క్రిప్ట్‌తో తనిఖీ చేయండి |
<!-- markdownlint-enable MD013 -->

## గమనించిన SDK ప్రవర్తన

ఇవి 2026-12-05న Java SDK 2.2.0, JDK
25.0.5.1+2, Maven 3.9.11, మరియు Windowsలో Python 3.13.14తో చేసిన పరీక్షా పరుగుల ఫలితాలు.

- **స్వయంచాలక ప్రత్యామ్నాయం లేదు.** ఆధునిక క్లయింట్ ఎప్పుడూ పంపదు `initialize`, మరియు
  దాని వెర్షన్‌ల జాబితాను మార్చలేరు: `protocolVersions()` బిల్డర్ మెథడ్
  ప్యాకేజీ-ప్రైవేట్ (`McpClient.java` L165), మరియు జాబితా డిఫాల్ట్‌గా
  `[2026-07-28]` (L91)కు సెట్ అవుతుంది. పాత క్లయింట్ ఎల్లప్పుడూ పంపుతుంది `initialize`.
  రెండు కాలాలకూ మద్దతివ్వడానికి, మీ కోడ్ క్లయింట్‌ను ఎంచుకుంటుంది; `Negotiator` కూడా అలాగే చేస్తుంది.
- **స్వయంచాలక ప్రోబ్ లేదు.** ఆధునిక క్లయింట్ కాల్ చేస్తుంది `server/discover` మీరు కాల్ చేసినప్పుడే
  దాన్ని `discover()`. అది లేకుండా, పాత పీర్‌కు చేసిన కాల్ విజయవంతం కావచ్చు
  నిశ్శబ్దంగా; `sdkPinnedModeSkipsTheProbeSoTheTraceGuardCatchesIt` చూపించినట్లుగా.
- **లేని `resultType` గా పరిగణించబడుతుంది `complete`.** 2025 స్పందనలో
  `resultType`లేదు, అయినప్పటికీ ఆధునిక క్లయింట్ దాన్ని అంగీకరిస్తుంది. అదే
  [lesson 18 Java README](../../../18-multi-round-trip/solution/java/README.md#what-the-java-sdk-does-and-doesnt-do-here)
  అదే లోటును వివరిస్తుంది.
- **ఒక `{}` స్పందన డీకోడ్ అయి `DiscoverResult`.** SDK డిఫాల్ట్ విలువలను నింపుతుంది
  మరియు హెచ్చరికను లాగ్ చేస్తుంది. `Negotiator` ముడి స్పందనలో
  `supportedVersions`కోసం తనిఖీ చేస్తుంది, కాబట్టి `{}` దాన్ని పాతదిగా పరిగణిస్తుంది.
- **ఆధునిక క్లయింట్ తనిఖీ చేయదు `outputSchema`.** `Exercise` దీన్ని ధృవీకరిస్తుంది
  `structuredContent` SDKలోని స్వంత `JsonSchemaValidator`
  (`McpJsonDefaults.getSchemaValidator()`).
- **పాత క్లయింట్ తనిఖీ చేస్తుంది `outputSchema`** మీరు ప్రారంభించినప్పుడు
  `enableCallToolSchemaCaching(true)`. ఆ తర్వాత అది విసురుతుంది
  `IllegalArgumentException` ("Tool call result validation failed").
  క్యాషింగ్ ప్రారంభించి ఉంటే, అది కూడా పంపుతుంది `tools/list` లోపల `initialize()`, అందుకే
  ప్రత్యామ్నాయ ట్రేస్ ముగుస్తుంది `tools/list`.
- **`-32022` ఒకసారి మళ్లీ ప్రయత్నించబడుతుంది** క్లయింట్ వెర్షన్‌లలో మొదటిదానితో
  లోపంలోని `supported` జాబితాలో ఉంటుంది. లేకపోతే క్లయింట్ విసురుతుంది
  `McpException`. `-32021` గా వస్తుంది `McpMissingClientCapabilityException`,
  యొక్క ఉపతరగతి `McpException`.
- **HTTP లోపాలు వాటి వివరాలను అలాగే ఉంచుతాయి.** `McpHttpStatusException` కలిగి ఉంది
  `statusCode()`, `headers()`, మరియు `body()`, కాబట్టి మీరు
  `WWW-Authenticate` ఛాలెంజ్‌ను చదివి ఆత్ ఫ్లోను ప్రారంభించవచ్చు.
- **JSON-RPC కాని పంక్తులను ఆధునిక stdio ట్రాన్స్‌పోర్ట్ వదిలేస్తుంది**, కాబట్టి
  చెత్త డేటా పంపే పీర్, నిశ్శబ్ద పీర్‌లా కనిపిస్తుంది: ప్రోబ్ ముగుస్తుంది
  `McpTimeoutException`.
- **stdio ప్రత్యామ్నాయం పీర్‌ను మళ్లీ ప్రారంభిస్తుంది.** రెండు క్లయింట్లు ఒకే
  ట్రాన్స్‌పోర్ట్‌ను పంచుకోవు, కాబట్టి పాత క్లయింట్ కొత్త ప్రాసెస్‌ను ప్రారంభిస్తుంది. HTTPలో అది
  అదే URLను మళ్లీ ఉపయోగిస్తుంది.

## మద్దతు లేనివిగా ఆశించబడినవి

Java SDK 2.2.0 అందించని అంశాలు ఇవి. పరీక్షలు వీటిని
వైఫల్యాలుగా కాకుండా ఆశించినవిగా పరిగణిస్తాయి:

- **స్వయంచాలక ద్వి-కాల మోడ్.** Python యొక్క `mode="auto"` మరియు TypeScript యొక్క
  `versionNegotiation: { mode: 'auto' }` లకు Javaలో సమానమైనవి లేవు;
  ఆధారం ఉంది [గమనించిన SDK ప్రవర్తనలో](#observed-sdk-behavior). కాబట్టి
  Python యొక్క `test_sdk_auto_mode_downgrades_on_a_bare_401` కు Javaలో
  ప్రతిరూపం లేదు: పాత విధానానికి దిగజార్చే స్వయంచాలక మోడ్ లేదు.
- **ఆధునిక క్లయింట్‌లో ప్రోటోకాల్ వెర్షన్‌ను ఎంచుకోవడం.**
- **ఆధునిక క్లయింట్‌లో అవుట్‌పుట్-స్కీమా ధృవీకరణ.** `Exercise` అది చేస్తుంది.
- **లేని దాన్ని తిరస్కరించడం `resultType`.** డీకోడ్ చేసిన ఫలితం, ఆ ఫీల్డ్ లేదని తెలియజేయదు
  కాబట్టి ట్రేస్ గార్డ్ మాత్రమే తనిఖీగా ఉంటుంది.
- **Tasks సహా పొడిగింపులు.** చూడండి
  [కార్డ్](../../cards/java.md#tier-and-extensions).

## అధికారిక SDK, LangChain4j కాదు

ఈ పరీక్షా సమాహారం ఉపయోగించేది `io.modelcontextprotocol.sdk:mcp`, దీనిపై ఉన్న అధికారిక Java SDK
లోని [SDK జాబితా](https://modelcontextprotocol.io/docs/sdk). LangChain4j
అధికారిక MCP SDK కాదు; LangChain4j ఉదాహరణ 2026-07-28 నాటి అనుగుణతను చూపదు
. Spring AI 2.1.0 అధికారిక SDKపై నిర్మించబడింది, కానీ మీరు
ను సెట్ చేయకపోతే ఇది పాత ప్రోటోకాల్‌లోనే ఉంటుంది; చూడండి `protocol: MODERN`;
[కార్డ్](../../cards/java.md#choose-the-library).

## ధృవీకరించబడలేదు

- **నమూనా CI.** ఈ ఫోల్డర్ నమోదు చేయబడింది `.github/samples.json`, మరియు
  `python .github/scripts/samples_ci.py --run` స్థానికంగా ఉత్తీర్ణమైంది (19 పరీక్షలు).
  ఇది ఇంకా GitHub Actionsలో నడపబడలేదు. పీర్‌లను ప్రారంభించడానికి Maven జాబ్‌కు రన్నర్‌లో
  Python అవసరం.
- **macOS మరియు Linux.** Windowsలో మాత్రమే నడిపారు. పీర్‌లు, టైమ్‌అవుట్‌లు OSపై
  ఆధారపడవు, కానీ లాగ్ పంక్తులు మారవచ్చు.
- **Spring AI `protocol: MODERN`.** ఈ పరీక్షా సమాహారం నేరుగా SDKను ఉపయోగిస్తుంది.
- **`-32022`, `-32020`, మరియు `-32021` నిజమైన పీర్‌ నుంచి.** వాటిని పంపే స్థిరీకరించిన పీర్ ఏదీ లేదు
  కాబట్టి ఈ పరీక్షలు స్టబ్ ట్రాన్స్‌పోర్ట్‌ను ఉపయోగిస్తాయి.
- **HTTP 5xx, 405, 3xx, మరియు HTTP టైమ్‌అవుట్‌లను.** `Negotiator` ఇలా పరిగణిస్తుంది:
  సేవా అంతరాయం (`PeerUnavailable`), కానీ వాటిని పంపే స్థిరీకరించిన పీర్ ఏదీ లేదు, కాబట్టి పరీక్ష ఏదీ
  వాటిని కవర్ చేయదు.
- **ట్రేస్‌లోని చెత్త పంక్తిని.** ఆధునిక stdio ట్రాన్స్‌పోర్ట్ వదిలేస్తుంది
  దాన్ని `RecordingTransport` చూడకముందే, కాబట్టి ట్రేస్‌లో అది కనిపించదు.
- **`modern_peer.py`.** దీనికి Python SDK అవసరం. ఈ పరీక్షా సమాహారం
  ప్రామాణిక లైబ్రరీని `auth_error_peer.py` ఆధునిక పీర్‌గా టోకెన్‌తో ఉపయోగిస్తుంది, కాబట్టి
  Python కోసం ఏదీ ఇన్‌స్టాల్ చేయనవసరం లేదు.
- **Python యొక్క ఇతర తనిఖీలు.** `RegistrationTests` Python సర్వర్‌ యొక్క
  `x-mcp-header` నమోదును తనిఖీ చేస్తాయి, మరియు
  `test_fresh_captures_match_the_committed_traces` ట్రాన్స్క్రిప్ట్‌లను మళ్లీ రికార్డ్ చేస్తాయి
  Python SDKతో. ఈ పరీక్షా సమాహారం క్లయింట్-మాత్రమే, కాబట్టి వీటిలో ఏదీ లేదు.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**అస్వీకరణ**:
ఈ పత్రం AI అనువాద సేవ [Co-op Translator](https://github.com/Azure/co-op-translator) ఉపయోగించి అనువదించబడింది. మేము ఖచ్చితత్వానికి ప్రయత్నిస్తున్నప్పటికీ, ఆటోమేటెడ్ అనువాదాలు తప్పులు లేదా అసమగ్రతలను కలిగి ఉండవచ్చు. దాని స్వదేశ భాషలో ఉన్న అసలు పత్రాన్ని అధికారం కలిగిన మూలంగా పరిగణించాలి. కీలకమైన సమాచారం కోసం, ప్రొఫెషనల్ మానవ అనువాదాన్ని సిఫారసు చేస్తాము. ఈ అనువాదం ఉపయోగం వల్ల కలిగే ఏవైనా అపార్థాలు లేదా తప్పుదారులు కోసం మేము బాధ్యత వహించము.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->