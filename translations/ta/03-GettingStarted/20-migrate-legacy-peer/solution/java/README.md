# Java-இல் பழைய peer பயிற்சி

> இந்தப் பாடம் இலக்காகக் கொள்வது [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

இது பாடத்தின் பழைய-peer/நவீன-peer பயிற்சியின் Java பதிப்பு. நீங்கள்
அதிகாரப்பூர்வமான
[MCP Java SDK 2.2.0](https://github.com/modelcontextprotocol/java-sdk/releases/tag/v2.2.0)
அதே நிலைப்படுத்தப்பட்ட peers-க்கு இணைக்கிறது; அவற்றையே [Python தீர்வு](../python/README.md) பயன்படுத்துகிறது,
பிறகு எந்த protocol revision இயங்கியது என்பதை wire-இலிருந்து நிரூபிக்கிறது. இதில் முக்கிய அம்சங்கள் மட்டுமே இடம்பெறுகின்றன
Java-க்கான extension பயிற்சிகள் இதில் இல்லை.

Java SDK 2.2.0-இல் தானியங்கி fallback இல்லை. அதன் நவீன client
(`io.modelcontextprotocol.modern.client`) 2026-07-28-ஐ மட்டுமே பேசும்; ஒருபோதும்
அனுப்பாது `initialize`. அதன் பழைய client (`io.modelcontextprotocol.client`)
2025 revision-களைப் பேசும்; எப்போதும் இதிலிருந்து தொடங்கும் `initialize`. இவற்றில் எதுவும்
மற்றொன்றுக்கு மாறாது. எனவே இந்தத் தீர்வு downgrade-ஐ வெளிப்படையான,
விருப்பமாகத் தேர்ந்தெடுக்கும் செயலாக ஆக்குகிறது; மேலும் 2026-07-28 தேவைப்படும் client
2025-11-25-ஐ அமைதியாக இயக்குவதற்குப் பதிலாக, பழைய peer-இல் தெளிவாகத் தோல்வியடைகிறது என்பதைச் சோதனைகள் காட்டுகின்றன.

முதலில் படிக்கவும்: [பாடத்தையும்](../../README.md) மற்றும்
[Java migration அட்டையையும்](../../cards/java.md) இவை இந்தத்
தொகுப்பு சரிபார்க்கும் விதிகளை விளக்குகின்றன.

## முன்தேவைகள்

- Temurin JDK 25 (25.0.5.1+2 பதிப்பில் சரிபார்க்கப்பட்டது) மற்றும் Maven 3.9.x (இதில் சரிபார்க்கப்பட்டது
  3.9.11).
- உங்கள் கணினியில் Python 3.10 அல்லது அதற்குப் பிந்தைய பதிப்பு `PATH` இவ்வாறு `python`. peers,
  Python-இன் நிலையான நூலகத்தை மட்டுமே பயன்படுத்துகின்றன; ஆகவே அவற்றுக்காக எதையும் நிறுவ வேண்டியதில்லை. உங்கள்
  interpreter-க்கு வேறு பெயர் இருந்தால், `PYTHON` சூழல் மாறியை அமைக்கவும்; உதாரணமாக,
  எடுத்துக்காட்டாக `$env:PYTHON = "python3"`.

இந்தத் திட்டம் `io.modelcontextprotocol.sdk:mcp` 2.2.0, `slf4j-simple`
பதிவுகளுக்கு 2.0.20-ஐயும், JUnit 6.1.3-ஐயும் நிர்ணயித்துள்ளது.

## சோதனைகளை இயக்கவும்

இந்தக் கோப்புறையிலிருந்து:

```powershell
mvn -B -ntp verify
```

எதிர்பார்க்கப்படுவது `Tests run: 19, Failures: 0, Errors: 0, Skipped: 0` மற்றும்
`BUILD SUCCESS` சுமார் 20 வினாடிகளில். ஒவ்வொரு சோதனையும் தனக்கான peer செயல்முறையைத் தொடங்கி,
சோதனை முடிந்ததும் அதை நிறுத்துகிறது. ஒரு வகுப்பை மட்டும் இயக்க, இதைச் சேர்க்கவும்:
`-Dtest=SilentDowngradeTest`.

இயக்கத்தின்போது சில SDK பதிவு வரிகளும் திட்டமிட்டே அச்சிடப்படும். இவை எதிர்பார்க்கப்படுபவையே:

- `DiscoverResult: missing required fields during deserialization;
  substituting defaults`: பழைய peer, probe-க்கு இதனுடன் பதிலளித்தது `{}`.
- `Ignoring a malformed message from the server` மற்றும்
  `Error processing inbound message for line: <html>502 Bad Gateway</html>`:
  நவீன transport-ஐத் தொடர்ந்து பழைய transport பார்த்த garbage peer.
- `Tool call result validation failed`: பழைய client இதை நிராகரிக்கிறது
  `--bad-output`.
- `MCP server process failed with code 1`: பழைய client peer-ஐ நிறுத்தும்போது Windows இந்த exit code-ஐத் தெரிவிக்கிறது
  பழைய client peer-ஐ நிறுத்தும்போது.

## தொகுப்பு எவ்வாறு செயல்படுகிறது

இந்தத் தொகுப்பில் MCP server இல்லை. சோதனைகள் Python peers-ஐத் தொடங்குகின்றன
இதிலிருந்து `../python` உடன் `python -u <peer>.py`:

<!-- markdownlint-disable MD013 -->
| Peer | அதன் தன்மை |
| --- | --- |
| `auth_error_peer.py` | கண்டிப்பான 2026-07-28 stdio server. `get_forecast` இதற்கு `WEATHER_TOKEN=let-me-in`தேவை; இல்லையெனில் இது `-32010`ஐத் திருப்பும். இது `initialize` உடன் பதிலளிக்கும் `-32022`. Token இருந்தால், இது நவீன peer. |
| `legacy_peer.py` | நிலைப்படுத்தப்பட்ட 2025-11-25 stdio server. `--discover-error` இது எவ்வாறு பதிலளிக்க வேண்டும் என்பதைத் தேர்ந்தெடுக்கிறது `server/discover`: `-32601`, `-32602`, `-32000`, `{}`, அல்லது அமைதியாக இருக்கும். |
| `broken_peer.py` | அமைதியாக இருக்கும் அல்லது garbage எழுதும் செயலிழந்த peer. |
| `http_peer.py` | நிலைப்படுத்தப்பட்ட 2025-11-25 Streamable HTTP server; இது `server/discover` 400, 401 அல்லது 403-உடன் பதிலளிக்கும். |
<!-- markdownlint-enable MD013 -->

இதிலுள்ள வகுப்புகள் `src/main/java/com/microsoft/mcp/sample/migration` சோதனைப்
பணிகளைச் செய்கின்றன:

- `Negotiator` இணைப்புக் கொள்கையாகும். இது `server/discover`
  நவீன client வழியாக probe செய்து, பதிலின் அடிப்படையில் காலகட்டத்தைத் தீர்மானிக்கிறது. அது
  உண்மையாக இருக்கும்போது மட்டுமே பழைய client-க்கு `Options.allowLegacy()` மாறுகிறது.
  `Options.strict()` ஒருபோதும் fallback செய்யாது.
- `RecordingTransport` மற்றும் `RecordingLegacyTransport` SDK-இன் சொந்த
  transport-களைச் சுற்றி, ஒவ்வொரு JSON-RPC செய்தியையும் ஒரே `WireTrace`.
- `RevisionProof.prove()` சுவட்டிலிருந்து மட்டுமே எந்த revision இயங்கியது என்பதைத் தீர்மானிக்கிறது.
  `requireModern()` வீசுகிறது `SilentDowngrade` சுவட்டில் ஒரு
  வெற்றிகரமான `server/discover` பின்னர் வந்த ஒவ்வொரு கோரிக்கையிலும் `2026-07-28`
  இருப்பது `_meta`என்பது காட்டப்படாவிட்டால். இதை CI guard-ஆகப் பயன்படுத்தவும்.
- `Exercise.tryTool()` மற்றும் `tryResources()` ஒரு `Outcome`:
  `unsupported` ஐத் திருப்பும்; peer திறனை விளம்பரப்படுத்தாவிட்டால் அல்லது கருவியைப் பட்டியலிடாவிட்டால்
  (எதுவும் அனுப்பப்படாது), `failed` ஒரு கோரிக்கை அனுப்பப்பட்டு தோல்வியடைந்தால், அல்லது `ok`.
- `NegotiationException` கொள்கையின் ஒவ்வொரு முடிவுக்கும் ஒரு துணை வகுப்பைக் கொண்டுள்ளது:
  `DowngradeRefused`, `NoMutualVersion`, `ModernPeer`, `PermissionDenied`,
  `PeerUnavailable`, மற்றும் `SilentDowngrade`. சோதனைகள், ஏதோ ஒன்று தோல்வியடைந்தது என்பதை மட்டும் அல்லாமல், வகையையும் சரிபார்க்கின்றன
  .

### Wire பதிவுசெய்யப்படும் விதம்

இரண்டு SDK client-களும் நீங்கள் உருவாக்கி வழங்கும் transport-ஐ ஏற்கின்றன. நவீன
`McpClientTransport` ஒரே ஒரு method-ஐக் கொண்டுள்ளது, `exchange()`எனவே `RecordingTransport`
உண்மையான transport-க்கு கோரிக்கையை வழங்கும் முன் ஒவ்வொரு கோரிக்கையையும் பதிவுசெய்கிறது; மேலும்
திரும்ப வரும் ஒவ்வொரு செய்தியையும் பதிவுசெய்கிறது. `RecordingLegacyTransport` இதுவும்
பழைய client-இன் `sendMessage()` மற்றும் `connect()` method-களுக்கு அதையே செய்கிறது.

client அனுப்பும் ஒவ்வொரு செய்தியும் wrapper வழியாகச் செல்வதால், அனுப்பப்பட்ட
method-களின் பட்டியல் முழுமையானது. client சரியாக
`server/discover`, `tools/list`மற்றும் `tools/call`மட்டுமே அனுப்பியதாக ஒரு சோதனை உறுதிப்படுத்தினால், எந்த
`initialize` உம் வெளியே செல்லவில்லை என்பது நிரூபிக்கப்படுகிறது. peer ஒத்துழைக்க வேண்டியதில்லை.

## ஒவ்வொரு சோதனையும் நிரூபிப்பது

சோதனைப் பெயர்கள் `Class.method`எனக் காட்டப்படுகின்றன. ஒவ்வொரு வகுப்பும் Python வகுப்பை ஒத்துள்ளது
இதில் [`test_migration.py`](../../../../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/test_migration.py) என முடியும் பெயரைக் கொண்டுள்ளது
`Tests` என்பதற்குப் பதிலாக `Test`. எடுத்துக்காட்டாக, `StdioCompatibilityTest` இதனை ஒத்துள்ளது
`StdioCompatibilityTests`.

<!-- markdownlint-disable MD013 -->
| சோதனை | அது நிரூபிப்பது | விதி |
| --- | --- | --- |
| `StdioCompatibilityTest.discoverSuccessRunsModern` | நவீன peer-க்கு எதிராக, கண்டிப்பான client `2026-07-28`ஐப் பேசி ஒப்புக்கொள்கிறது. client சரியாக `server/discover`, `tools/list`, `tools/call`ஐ அனுப்புவதால், எந்த `initialize`. `structuredContent` உம் இதனுடன் பொருந்துகிறது `outputSchema`, மேலும் `requireModern()` தேர்ச்சி பெறுகிறது. | இரு காலகட்டங்களிலும் இயங்கும் client "**செய்ய வேண்டும்** என probe செய்து `server/discover` வேறு எந்தக் கோரிக்கையையும் அனுப்புவதற்கு முன்" ([stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)) |
| `StdioCompatibilityTest.unsupportedVersionErrorRetriesWithoutFallback` | ஒரு `-32022` என்று பட்டியலிடும் `2026-07-28` SDK-ஐ மீண்டும் முயற்சிக்கச் செய்கிறது `server/discover` ஒருமுறை. பழைய பதிப்பைப் பயன்படுத்த அனுமதிக்கப்பட்டிருந்தாலும், fallback இன்றி நவீன முடிவு கிடைக்கிறது. Stub transport-ஐப் பயன்படுத்துகிறது. | client **செய்ய வேண்டும்** இதிலிருந்து ஒன்றுக்கொன்று ஆதரவான பதிப்பைத் தேர்ந்தெடுக்க `supported` பட்டியலிட்டு, கோரிக்கையை மீண்டும் முயற்சிக்க வேண்டும்" ([பதிப்பு நிர்ணயம்](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#protocol-version-negotiation)) |
| `StdioCompatibilityTest.noMutualVersionNeverFallsBack` | ஒரு `-32022` மட்டுமே பட்டியலிடும் `2099-01-01` வீசுகிறது `NoMutualVersion`, பழைய பதிப்பைப் பயன்படுத்த அனுமதிக்கப்பட்டிருந்தாலும். Stub-ஐப் பயன்படுத்துகிறது. | பதிப்பு நிர்ணயம்: "பொருந்தக்கூடிய பதிப்பு எதுவும் இல்லையெனில் பயனருக்குப் பிழையைக் காட்டவும்"; stdio: "இதைச் செய்யக் **கூடாது** க்கு fallback `initialize`" |
| `StdioCompatibilityTest.otherModernErrorsNeverFallBack` | `-32020` செய்யவும்; மேலும் `-32021` வீசவும் `ModernPeer`. Stub-ஐப் பயன்படுத்துகிறது. | "அங்கீகரிக்கப்பட்ட நவீன JSON-RPC பிழை ... நவீன server-ஐ அடையாளம் காட்டுகிறது" ([பதிப்பு நிர்ணயம்](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#backward-compatibility-with-initialization-based-versions)) |
| `StdioCompatibilityTest.unrecognizedLegacyRepliesFallBackWhenAllowed` | `-32601`, `-32602`, `-32000`, மேலும் `{}` அனைத்தும் fallback செய்து `initialize` இல் `2025-11-25` பழைய பதிப்பைப் பயன்படுத்த அனுமதிக்கப்பட்டால். சுவடு `server/discover`, `initialize`, `notifications/initialized`, `tools/list`, மேலும் `requireModern()` அதை `legacy`. | fallback **கூடாது** ஒரு குறிப்பிட்ட பிழைக் குறியீட்டை மட்டும் அடிப்படையாகக் கொண்டிருக்கக் (stdio) |
| `StdioCompatibilityTest.silentPeerTimesOutThenFallsBackWhenAllowed` | 1-வினாடி probe timeout-க்குள் பதில் வராவிட்டால், அனுமதிக்கப்பட்டபோது fallback செய்கிறது. கண்டிப்பான client `DowngradeRefused` ("1 வினாடிக்குள் server-இன்/கண்டறிதலுக்குப் பதில் இல்லை") என்பதை | "நியாயமான timeout-க்குள் பதிலளிக்கவில்லை: server பழையது" (stdio) |
| `StdioCompatibilityTest.deadPeerFailsWithinTheBound` | அமைதியான அல்லது garbage அனுப்பும் peer `PeerUnavailable` fallback செய்த பிறகும், 7 வினாடிகளுக்குள் வீசுகிறது. சுவடு `unproven`. | நடைமுறை: ஒவ்வொரு காத்திருப்புக்கும் காலவரம்பு அமைக்கவும் |
| `SilentDowngradeTest.clientRequiringModernFailsLoudlyOnOldPeer` | இதற்கு எதிரான கண்டிப்பான client `legacy_peer` (`-32601` மற்றும் `-32000`) வீசுகிறது `DowngradeRefused` "server/கண்டறிதல் -32601 என்ற பிழையுடன் தோல்வியடைந்தது (Method not found)என்ற செய்தியுடன். Peer 2025-11-25 server-ஆக இருக்கலாம்; ஆனால் இந்த client-க்கு 2026-07-28 தேவை, மேலும் initialize செய்ய fallback செய்யாது." வெளியே சென்றது `server/discover` மட்டுமே. | பழைய server-க்கு எதிரான நவீன client: "stdio-வில், client-கள் **வேண்டும்** அனுப்ப `server/discover` முன்கூட்டியே கணிக்கக்கூடிய வகையில் தோல்வியடைய; பின்னர் client பயனருக்குச் செயல்படுத்தக்கூடிய பிழையை வழங்க வேண்டும்" ([பதிப்பு நிர்ணயம்](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#compatibility-matrix)) |
| `SilentDowngradeTest.sdkPinnedModeSkipsTheProbeSoTheTraceGuardCatchesIt` | probe செய்யாத ஒரு சாதாரண நவீன client, `tools/call` ஐ `legacy_peer`க்கு அனுப்புகிறது. Peer அதை 2025 விதிகளின்படி இயக்குகிறது; SDK எந்தப் பிழையும் இன்றி முன்னறிவிப்பைத் திருப்புகிறது. இதை `requireModern()` மட்டுமே கவனிக்கிறது: "சுவட்டில் உறுதிப்படுத்தப்படாதது எனக் காட்டுகிறது: கோரிக்கைகளுக்குப் பதிலளிக்கப்பட்டது; ஆனால் handshake அல்லது discovery வெற்றிபெறவில்லை". | "probe செய்வது இன்னமும் **பரிந்துரைக்கப்படுகிறது**: சில பழைய server-கள் ... காலகட்டம் தெளிவில்லாத method-ஐச் செயல்படுத்தக்கூடும் (அதாவது `tools/call`) ஐ, பழைய பதிப்பின் பொருள்பாட்டின்படி" (stdio) |
| `SilentDowngradeTest.legacyClientIsADeliberateChoice` | SDK-இன் பழைய client `initialize` மற்றும் `notifications/initialized` ஐ அனுப்பி, பெறுகிறது `2025-11-25`. அந்த package-ஐத் தேர்ந்தெடுத்தால் மட்டுமே 2025 கிடைக்கும். `requireModern()` இன்னும் சுவட்டை இவ்வாறு நிராகரிக்கிறது: `legacy`. | நடைமுறை: downgrade-ஐ வெளிப்படையான தேர்வாக்கவும் |
| `SilentDowngradeTest.traceGuardRejectsMixedEras` | மற்றும் `server/discover` இரண்டும் `initialize` வெற்றிபெற்ற சுவடு, இதை நிரூபிக்கிறது `conflict`, மேலும் `requireModern()` அதை நிராகரிக்கிறது. | நடைமுறை: ஆய்வகத்தின் trace guard |
| `PermissionTest.permissionErrorOnTheProbeNeverFallsBack` | `-32010` probe-இல் (`--guard-discover`) வீசுகிறது `PermissionDenied`, பழைய பதிப்பைப் பயன்படுத்த அனுமதிக்கப்பட்டிருந்தாலும். | விவரக்குறிப்பின் எழுத்துப்பூர்வ விதியிலிருந்து ஆய்வகம் திட்டமிட்டு விலகும் இடம்; பார்க்கவும் [எப்போது fallback செய்வது என்பதைத் தீர்மானிக்கவும்](../../README.md#decide-when-to-fall-back) |
| `PermissionTest.permissionErrorOnACallFailsWithoutDowngrading` | Token இல்லாதபோது, காலகட்டம் நவீனமாகவே இருக்கும்; மேலும் `get_forecast` என்பது `failed` "JSON-RPC பிழை -32010: அனுமதி மறுக்கப்பட்டது: அமைக்கவும் WEATHER_TOKEN". `requireModern()` இன்னும் தேர்ச்சி பெறுகிறது. | நடைமுறை: சான்றுகளைச் சரிசெய்யவும்; ஒருபோதும் downgrade செய்யாதீர்கள் |
| `PermissionTest.http401And403NeverTriggerDowngrade` | probe-இல் HTTP 401 மற்றும் 403 வந்தால் `PermissionDenied`வீசுகிறது; மேலும் `server/discover` மட்டுமே வெளியே சென்றது. SDK-இன் `McpHttpStatusException` அந்தச் சவாலை `WWW-Authenticate` வைத்திருக்கிறது (`resource_metadata=` அல்லது `insufficient_scope`). | நடைமுறை: 401 மற்றும் 403 ஆகியவை இதிலிருந்து வருகின்றன [அங்கீகாரம்](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)இலிருந்து; பதிப்பு நிர்ணயத்திலிருந்து அல்ல |
| `PermissionTest.httpEmpty400FallsBackOnlyWhenAllowed` | வெறுமையான 400 பதில் வந்தால் strict கிளையண்ட் விதிவிலக்கு எழுப்பும் `DowngradeRefused`. Legacy அனுமதிக்கப்பட்டால், legacy HTTP கிளையண்ட் அதே URL-இல் மாற்று முறையைப் பயன்படுத்தும்; மேலும் `get_forecast` எந்தச் சான்றுகளும் இல்லாமலேயே செயல்படும். அதனால்தான் மாற்று முறை விருப்பத் தேர்வாக உள்ளது. | " `400 Bad Request`இல், கிளையண்ட் **கட்டாயம்** மாற்று முறைக்குச் செல்வதற்கு முன் பதிலின் உள்ளடக்கத்தைப் பரிசோதிக்க வேண்டும்"; "உள்ளடக்கம் காலியாக இருந்தாலோ, அங்கீகரிக்கப்பட்ட நவீன JSON-RPC பிழையாக இல்லாவிட்டாலோ, இதற்குச் செல் `initialize`" ([Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#backward-compatibility)) |
| `OutputSchemaTest.structuredContentMatchesTheOutputSchema` | செல்லுபடியானது `structuredContent` இருக்கிறது `ok` இரு காலங்களிலும். | "சேவையகங்கள் **கட்டாயம்** இந்த schema-வுடன் பொருந்தும் கட்டமைக்கப்பட்ட முடிவுகளை வழங்க வேண்டும்" ([கருவிகள்](https://modelcontextprotocol.io/specification/2026-07-28/server/tools#output-schema)) |
| `OutputSchemaTest.structuredContentThatBreaksTheSchemaIsRejected` | இல் `--bad-output`நவீன கிளையண்ட் தவறான உள்ளடக்கத்தைச் சரிபார்க்காமலேயே திருப்பித் தருகிறது; எனவே `Exercise` அதைச் சரிபார்த்து, இந்தப் பிழையைப் புகாரளிக்கிறது `failed` ("Invalid structured content: ..."). Legacy கிளையண்ட் அதைத் தானாகவே நிராகரிக்கிறது ("Tool call result validation failed"). தவறான உள்ளடக்கம் கம்பி வழியாக அனுப்பப்பட்டுள்ளது; ஆகவே கருவி இயங்கியது. | "கிளையண்டுகள் **பரிந்துரைக்கப்படுகின்றன** இந்த schema-வுடன் ஒப்பிட்டு கட்டமைக்கப்பட்ட முடிவுகளைச் சரிபார்க்க" (கருவிகள்) |
| `UnsupportedFeatureTest.unsupportedFeatureIsReportedNotFailed` | இரு காலங்களிலும், `resources` மற்றும் `get_alerts` கருவியும் `unsupported`இணைத்த பிறகு, அனுப்பப்படும் ஒரே கோரிக்கை `tools/list`உம் `resources/list` உம் `tools/call` அனுப்பப்படுவதில்லை. | நடைமுறை: ஆதரிக்கப்படாதது மற்றும் தோல்வியடைந்தது ஆகியவற்றுக்கு வெவ்வேறு தீர்வுகள் தேவை; பார்க்கவும் [ஆதரிக்கப்படாதது என்பது தோல்வியடைந்தது அல்ல](../../README.md#unsupported-isnt-failed) |
| `TraceTest.committedTracesProveOldAndNew` | இல் உள்ள உரையாடல் பதிவுகளைப் பொறுத்தவரை, Java-வின் trace guard, Python-இன் trace guard-உடன் ஒத்துப்போகிறது `../python/traces`: `before` உள்ளது `legacy` இல் `2025-11-25`, `after` தேர்ச்சி பெறுகிறது `requireModern()` எதுவுமின்றி `initialize`உடன், மேலும் `fallback` உள்ளது `legacy` ஒரு `-32601` ஆய்வுப் பதிலுக்குப் பிறகு. | நடைமுறை: ஒவ்வொரு மொழியையும் ஒரே உரையாடல் பதிவுடன் சரிபார்க்கவும் |
<!-- markdownlint-enable MD013 -->

## கவனிக்கப்பட்ட SDK நடத்தை

இவை 2026-12-05 அன்று Java SDK 2.2.0, JDK
25.0.5.1+2, Maven 3.9.11, மற்றும் Windows-இல் Python 3.13.14 ஆகியவற்றைப் பயன்படுத்தி நடத்தப்பட்ட சோதனைகளிலிருந்து பெறப்பட்டவை.

- **தானியங்கு மாற்று முறை இல்லை.** நவீன கிளையண்ட் ஒருபோதும் அனுப்புவதில்லை `initialize`, மேலும்
  அதன் பதிப்புப் பட்டியலை மாற்ற முடியாது: `protocolVersions()` builder முறை
  package-private (`McpClient.java` L165), மேலும் பட்டியல் இயல்பாகவே
  `[2026-07-28]` (L91)ஆக அமைக்கப்பட்டுள்ளது. Legacy கிளையண்ட் எப்போதும் அனுப்பும் `initialize`. இரு காலங்களையும்
  ஆதரிக்க, உங்கள் குறியீடு கிளையண்டைத் தேர்ந்தெடுக்கிறது; அதுபோல `Negotiator` செய்கிறது.
- **தானியங்கு ஆய்வு இல்லை.** நவீன கிளையண்ட் அழைப்பது `server/discover` நீங்கள் அழைக்கும் போது மட்டுமே
  அதை `discover()`செய்கிறீர்கள். அது இல்லாமல், பழைய peer-க்கான அழைப்பு வெற்றியடையலாம்
  அமைதியாக; இதை `sdkPinnedModeSkipsTheProbeSoTheTraceGuardCatchesIt` காட்டுகிறது.
- **இல்லாத `resultType` எனக் கருதப்படுகிறது `complete`.** 2025 பதிலில்
  `resultType`இல்லை; இருப்பினும் நவீன கிளையண்ட் அதை ஏற்றுக்கொள்கிறது. இந்த
  [பாடம் 18-இன் Java README](../../../18-multi-round-trip/solution/java/README.md#what-the-java-sdk-does-and-doesnt-do-here)
  அதே இடைவெளியை விவரிக்கிறது.
- **ஒரு `{}` பதில் இவ்வாறு decode ஆகிறது `DiscoverResult`.** SDK இயல்புநிலை மதிப்புகளை நிரப்பி
  எச்சரிக்கையையும் பதிவு செய்கிறது. `Negotiator` மூலப் பதிலில் இதைச் சரிபார்க்கிறது
  `supportedVersions`, ஆகவே `{}` legacy எனக் கருதப்படுகிறது.
- **நவீன கிளையண்ட் சரிபார்ப்பதில்லை `outputSchema`.** `Exercise` SDK-இன் சொந்த
  `structuredContent` ஐப் பயன்படுத்திச் சரிபார்க்கிறது `JsonSchemaValidator`
  (`McpJsonDefaults.getSchemaValidator()`).
- **Legacy கிளையண்ட் சரிபார்ப்பது `outputSchema`** நீங்கள் இயக்கும்போது
  `enableCallToolSchemaCaching(true)`. அதன் பிறகு அது இந்தப் பிழையை எழுப்புகிறது
  `IllegalArgumentException` ("Tool call result validation failed").
  கேச்சிங் இயக்கப்பட்டிருந்தால், அதுவும் அனுப்பும் `tools/list` இதற்குள் `initialize()`, அதனால்தான்
  மாற்று முறை trace இதனுடன் முடிகிறது `tools/list`.
- **`-32022` ஒருமுறை மீண்டும் முயற்சிக்கப்படுகிறது** கிளையண்டின் பதிப்புகளில் முதலில் உள்ள பதிப்புடன்
  பிழையின் `supported` பட்டியலில் உள்ளது. இல்லையெனில் கிளையண்ட் இந்தப் பிழையை எழுப்பும்
  `McpException`. `-32021` இவ்வாறு வருகிறது `McpMissingClientCapabilityException`,
  இன் துணைவகையாக `McpException`.
- **HTTP பிழைகள் அவற்றின் விவரங்களைத் தக்கவைத்துக்கொள்கின்றன.** `McpHttpStatusException` கொண்டுள்ளது
  `statusCode()`, `headers()`, மற்றும் `body()`, எனவே நீங்கள்
  `WWW-Authenticate` சவாலைப் படித்து அங்கீகாரச் செயல்முறையைத் தொடங்கலாம்.
- **JSON-RPC அல்லாத வரிகளை நவீன stdio போக்குவரத்து கைவிடுகிறது**, எனவே
  குப்பைத் தரவை அனுப்பும் peer, பதிலளிக்காத peer போலத் தோன்றும்: ஆய்வு இதனுடன் முடிகிறது
  `McpTimeoutException`.
- **stdio மாற்று முறை peer-ஐ மீண்டும் தொடங்குகிறது.** இரு கிளையண்டுகளும் ஒரே
  போக்குவரத்தைப் பகிர்வதில்லை; ஆகவே legacy கிளையண்ட் ஒரு புதிய செயல்முறையைத் தொடங்குகிறது. HTTP வழியாக அது
  URL-ஐ மீண்டும் பயன்படுத்துகிறது.

## எதிர்பார்க்கப்படும் ஆதரவின்மை

இவை Java SDK 2.2.0 வழங்காத அம்சங்கள். சோதனைகள் இவற்றை
தோல்விகளாக அல்ல, எதிர்பார்க்கப்பட்டவையாகக் கருதுகின்றன:

- **தானியங்கு இரு-கால முறை.** Python-இன் `mode="auto"` மற்றும் TypeScript-இன்
  `versionNegotiation: { mode: 'auto' }` ஆகியவற்றுக்கு Java-வில் இணையானவை இல்லை;
  இதற்கான சான்று [கவனிக்கப்பட்ட SDK நடத்தை](#observed-sdk-behavior)இல் உள்ளது. ஆகவே
  Python-இன் `test_sdk_auto_mode_downgrades_on_a_bare_401` க்கு Java-வில்
  இணையானது இல்லை: தானியங்கு முறையில் பின்நிலைக்குச் செல்ல வழியில்லை.
- **நவீன கிளையண்டில் நெறிமுறைப் பதிப்பைத் தேர்ந்தெடுத்தல்.**
- **நவீன கிளையண்டில் வெளியீட்டுச் schema சரிபார்ப்பு.** `Exercise` அதையே செய்கிறது.
- **இல்லாததை நிராகரித்தல் `resultType`.** decode செய்யப்பட்ட முடிவில்
  அந்தப் புலம் இல்லாதிருந்ததா என்பது தெரியாது; எனவே trace guard மட்டுமே சரிபார்ப்பாகும்.
- **Tasks உள்ளிட்ட நீட்டிப்புகள்.** பார்க்கவும்
  [அட்டையை](../../cards/java.md#tier-and-extensions).

## LangChain4j அல்ல, அதிகாரப்பூர்வ SDK

இந்தச் சோதனைத் தொகுப்பு பயன்படுத்துவது `io.modelcontextprotocol.sdk:mcp`அதிகாரப்பூர்வ Java SDK ஆன
ஐ [SDK பட்டியலில்](https://modelcontextprotocol.io/docs/sdk). LangChain4j
அதிகாரப்பூர்வ MCP SDK அல்ல; LangChain4j எடுத்துக்காட்டு 2026-07-28 இணக்கத்தன்மையை நிரூபிப்பதில்லை.
Spring AI 2.1.0 அதிகாரப்பூர்வ SDK-ஐ அடிப்படையாகக் கொண்டது; ஆனால்
நீங்கள் இதை அமைக்காவிட்டால், அது legacy நெறிமுறையிலேயே இருக்கும் `protocol: MODERN`; பார்க்கவும்
[அட்டையை](../../cards/java.md#choose-the-library).

## சரிபார்க்கப்படவில்லை

- **மாதிரி CI.** இந்தக் கோப்புறை இதில் பதிவு செய்யப்பட்டுள்ளது `.github/samples.json`, மேலும்
  `python .github/scripts/samples_ci.py --run` உள்ளூரில் தேர்ச்சி பெற்றது (19 சோதனைகள்).
  இது இன்னும் GitHub Actions-இல் இயங்கவில்லை. peer-களைத் தொடங்க Maven பணிக்கு
  runner-இல் Python தேவை.
- **macOS மற்றும் Linux.** Windows மட்டும் சோதிக்கப்பட்டது. peer-களும் நேரமுடிவுகளும்
  OS-ஐச் சார்ந்தவை அல்ல; ஆனால் பதிவு வரிகள் வேறுபடலாம்.
- **Spring AI `protocol: MODERN`.** இந்தச் சோதனைத் தொகுப்பு SDK-ஐ நேரடியாகப் பயன்படுத்துகிறது.
- **`-32022`, `-32020`, மேலும் `-32021` உண்மையான peer-இலிருந்து.** அவற்றை அனுப்பும் உறையவைக்கப்பட்ட peer எதுவும் இல்லை
  ; எனவே இந்தச் சோதனைகள் stub போக்குவரத்தைப் பயன்படுத்துகின்றன.
- **HTTP 5xx, 405, 3xx, மற்றும் HTTP நேரமுடிவுகள்.** `Negotiator` அவற்றை ஒரு
  சேவைத் தடையாகக் கருதுகிறது (`PeerUnavailable`), ஆனால் உறையவைக்கப்பட்ட peer எதுவும் அவற்றை அனுப்புவதில்லை; எனவே எந்தச் சோதனையும்
  அவற்றை உள்ளடக்கவில்லை.
- **trace-இல் உள்ள குப்பை வரியை.** நவீன stdio போக்குவரத்து கைவிடுகிறது
  அதைப் பார்ப்பதற்கு `RecordingTransport` முன்பே; எனவே trace-இல் அதைக் காட்ட முடியாது.
- **`modern_peer.py`.** இதற்கு Python SDK தேவை. இந்தச் சோதனைத் தொகுப்பு
  நிலையான நூலகத்தையும் `auth_error_peer.py` நவீன peer ஆக token-ஐயும் பயன்படுத்துகிறது; எனவே
  Python-க்காக எதையும் நிறுவ வேண்டியதில்லை.
- **Python-இன் பிற சரிபார்ப்புகள்.** `RegistrationTests` Python சேவையகத்தின் பதிவைச் சரிபார்க்கின்றன
  `x-mcp-header` , மேலும்
  `test_fresh_captures_match_the_committed_traces` உரையாடல் பதிவுகளை மீண்டும் பதிவு செய்கின்றன
  Python SDK-ஐப் பயன்படுத்தி. இந்தச் சோதனைத் தொகுப்பு கிளையண்ட்-மட்டுமே கொண்டது; இவை இரண்டும் இதில் இல்லை.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**மறுப்பு**:
இந்த ஆவணம் AI மொழிபெயர்ப்பு சேவை [Co-op Translator](https://github.com/Azure/co-op-translator) பயன்படுத்தி மொழிபெயர்க்கப்பட்டுள்ளது. நாங்கள் துல்லியத்திற்காக முயற்சி செய்துள்ளோம், ஆனால் தானாக செய்யப்படும் மொழிபெயர்ப்புகளில் பிழைகள் அல்லது தவறுகள் இருக்கலாம் என்பதை கவனத்தில் கொள்ளவும். அசல் ஆவணம் அதன் தாய்மொழியில் அதிகாரப்பூர்வ ஆதாரமாக கருதப்பட வேண்டும். முக்கியமான தகவல்களுக்கு, தொழில்நுட்பமான மனித மொழிபெயர்ப்பு பரிந்துரைக்கப்படுகிறது. இந்த மொழிபெயர்ப்பைப் பயன்படுத்துவதால் ஏற்படும் எந்த தவறான புரிதல்கள் அல்லது தவறான விளக்கத்திற்கும் நாங்கள் பொறுப்பில்வில்லை.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->