# Java-യിലെ പഴയ-പിയർ വ്യായാമം

> ഈ പാഠം ലക്ഷ്യമിടുന്നത് [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

പാഠത്തിലെ പഴയ-പിയർ/ആധുനിക-പിയർ വ്യായാമത്തിന്റെ Java പതിപ്പാണിത്. നിങ്ങൾ
ഔദ്യോഗികമായ
[MCP Java SDK 2.2.0](https://github.com/modelcontextprotocol/java-sdk/releases/tag/v2.2.0)
ഇതേ നിശ്ചലമാക്കിയ പിയറുകളുമായി ബന്ധിപ്പിക്കുന്നു; [Python പരിഹാരം](../python/README.md) ഉപയോഗിക്കുന്നവയുമായി,
തുടർന്ന് ഏത് പ്രോട്ടോക്കോൾ പതിപ്പാണ് പ്രവർത്തിച്ചതെന്ന് വയറിൽ നിന്ന് തെളിയിക്കുന്നു. ഇതിൽ പ്രധാന സവിശേഷതകൾ മാത്രമേ ഉൾപ്പെടുന്നുള്ളൂ.
Java-യ്ക്കായി വിപുലീകരണ വ്യായാമങ്ങളൊന്നുമില്ല.

Java SDK 2.2.0-ൽ സ്വയമേവ fallback ഇല്ല. അതിന്റെ ആധുനിക ക്ലയന്റ്
(`io.modelcontextprotocol.modern.client`) 2026-07-28 മാത്രമേ സംസാരിക്കൂ; ഒരിക്കലും
അയയ്ക്കില്ല `initialize`. അതിന്റെ ലെഗസി ക്ലയന്റ് (`io.modelcontextprotocol.client`)
2025-ലെ പതിപ്പുകളാണ് സംസാരിക്കുന്നത്; എല്ലായ്‌പ്പോഴും ഇതോടെയാണ് ആരംഭിക്കുന്നത് `initialize`. ഇവയിലൊന്നും മറ്റൊന്നിലേക്ക്
മാറുന്നില്ല. അതിനാൽ ഈ പരിഹാരം downgrade വ്യക്തമായി
തിരഞ്ഞെടുക്കാവുന്ന രീതിയിലാക്കുന്നു; 2026-07-28 ആവശ്യപ്പെടുന്ന ക്ലയന്റ് പഴയ പിയറിൽ
2025-11-25 നിശ്ശബ്ദമായി പ്രവർത്തിക്കുന്നതിനുപകരം വ്യക്തമായ പിശക് നൽകുന്നുവെന്ന് പരിശോധനകൾ കാണിക്കുന്നു.

ആദ്യം [പാഠവും](../../README.md) ഒപ്പം
[Java മൈഗ്രേഷൻ കാർഡും](../../cards/java.md) വായിക്കുക. ഈ
പരിശോധനാസമുച്ചയം പരിശോധിക്കുന്ന നിയമങ്ങൾ അവ വിശദീകരിക്കുന്നു.

## മുൻവ്യവസ്ഥകൾ

- Temurin JDK 25 (25.0.5.1+2 ഉപയോഗിച്ച് പരിശോധിച്ചു) Maven 3.9.x-ഉം (ഇതുപയോഗിച്ച് പരിശോധിച്ചു
  3.9.11).
- നിങ്ങളുടെ സിസ്റ്റത്തിൽ Python 3.10 അല്ലെങ്കിൽ അതിനുശേഷമുള്ള പതിപ്പ് `PATH` ആയി `python`. പിയറുകൾ ഉപയോഗിക്കുന്നത്
  Python-ന്റെ സ്റ്റാൻഡേർഡ് ലൈബ്രറി മാത്രമാണ്; അതിനാൽ അവയ്ക്കായി ഒന്നും ഇൻസ്റ്റാൾ ചെയ്യേണ്ടതില്ല. നിങ്ങളുടെ
  ഇന്റർപ്രിറ്ററിന് മറ്റൊരു പേരാണെങ്കിൽ, `PYTHON` എൻവയൺമെന്റ് വേരിയബിൾ സജ്ജമാക്കുക; ഉദാഹരണത്തിന്
  ഉദാഹരണത്തിന് `$env:PYTHON = "python3"`.

പ്രോജക്റ്റ് പിൻ ചെയ്യുന്നത് `io.modelcontextprotocol.sdk:mcp` 2.2.0, `slf4j-simple`
ലോഗുകൾക്കായി 2.0.20-ഉം JUnit 6.1.3-ഉം ആണ്.

## പരിശോധനകൾ പ്രവർത്തിപ്പിക്കുക

ഈ ഫോൾഡറിൽ നിന്ന്:

```powershell
mvn -B -ntp verify
```

പ്രതീക്ഷിക്കുക `Tests run: 19, Failures: 0, Errors: 0, Skipped: 0` ഒപ്പം
`BUILD SUCCESS` ഏകദേശം 20 സെക്കൻഡിനുള്ളിൽ. ഓരോ പരിശോധനയും അതിന്റേതായ പിയർ പ്രോസസ് ആരംഭിക്കുന്നു
പരിശോധന അവസാനിക്കുമ്പോൾ അത് നിർത്തുകയും ചെയ്യുന്നു. ഒരു ക്ലാസ് മാത്രം പ്രവർത്തിപ്പിക്കാൻ, ചേർക്കുക
`-Dtest=SilentDowngradeTest`.

പ്രവർത്തനത്തിനിടെ SDK-യുടെ ചില ലോഗ് വരികളും ഉദ്ദേശ്യപൂർവം അച്ചടിക്കും. ഇവ പ്രതീക്ഷിക്കാവുന്നതാണ്:

- `DiscoverResult: missing required fields during deserialization;
  substituting defaults`: ഒരു ലെഗസി പിയർ പ്രോബ്-ന് മറുപടി നൽകിയത് `{}`.
- `Ignoring a malformed message from the server` ഒപ്പം
  `Error processing inbound message for line: <html>502 Bad Gateway</html>`:
  ഗാർബേജ് പിയർ; ആദ്യം ആധുനികവും തുടർന്ന് ലെഗസി ട്രാൻസ്‌പോർട്ടും അത് കണ്ടു.
- `Tool call result validation failed`: ലെഗസി ക്ലയന്റ് നിരസിക്കുന്നത്
  `--bad-output`.
- `MCP server process failed with code 1`: Windows ഈ എക്സിറ്റ് കോഡ് റിപ്പോർട്ട് ചെയ്യുന്നു
  ലെഗസി ക്ലയന്റ് ഒരു പിയർ നിർത്തുമ്പോൾ.

## പരിശോധനാസമുച്ചയം എങ്ങനെ പ്രവർത്തിക്കുന്നു

പരിശോധനാസമുച്ചയത്തിൽ MCP സെർവർ ഉൾപ്പെടുത്തിയിട്ടില്ല. പരിശോധനകൾ Python പിയറുകൾ ആരംഭിക്കുന്നു
ഇതിൽ നിന്ന് `../python` ഉപയോഗിച്ച് `python -u <peer>.py`:

<!-- markdownlint-disable MD013 -->
| പിയർ | അത് എന്താണ് |
| --- | --- |
| `auth_error_peer.py` | കർശനമായ 2026-07-28 stdio സെർവർ. `get_forecast` ആവശ്യമാണ് `WEATHER_TOKEN=let-me-in`, അല്ലെങ്കിൽ അത് മടക്കിനൽകും `-32010`. ഇത് മറുപടി നൽകുന്നത് `initialize` ഉപയോഗിച്ചാണ് `-32022`. ടോക്കൺ ഉണ്ടെങ്കിൽ, ഇതാണ് ആധുനിക പിയർ. |
| `legacy_peer.py` | നിശ്ചലമാക്കിയ 2025-11-25 stdio സെർവർ. `--discover-error` മറുപടി നൽകുന്ന രീതി തിരഞ്ഞെടുക്കുന്നത് `server/discover`: `-32601`, `-32602`, `-32000`, `{}`, അല്ലെങ്കിൽ നിശ്ശബ്ദത. |
| `broken_peer.py` | നിശ്ശബ്ദമായോ ഗാർബേജ് എഴുതിയോ പ്രവർത്തിക്കുന്ന ഒരു നിർജ്ജീവ പിയർ. |
| `http_peer.py` | 400, 401, അല്ലെങ്കിൽ 403 ഉപയോഗിച്ച് മറുപടി നൽകുന്ന നിശ്ചലമാക്കിയ 2025-11-25 Streamable HTTP സെർവർ. `server/discover` ഉപയോഗിച്ച് മറുപടി നൽകുന്നു |
<!-- markdownlint-enable MD013 -->

ഇതിലുള്ള ക്ലാസുകളാണ് `src/main/java/com/microsoft/mcp/sample/migration` ലാബിന്റെ
പ്രവർത്തനം ചെയ്യുന്നത്:

- `Negotiator` കണക്ഷൻ നയം ഇതാണ്. ഇത് `server/discover`
  ആധുനിക ക്ലയന്റിലൂടെ പ്രോബ് നടത്തി മറുപടിയിൽ നിന്ന് കാലഘട്ടം തീരുമാനിക്കുന്നു. ഇത്
  ലെഗസി ക്ലയന്റിലേക്ക് മാത്രമേ മടങ്ങൂ, `Options.allowLegacy()` ശരിയാണെങ്കിൽ.
  `Options.strict()` ഒരിക്കലും fallback ചെയ്യില്ല.
- `RecordingTransport` ഒപ്പം `RecordingLegacyTransport` SDK-യുടെ സ്വന്തം
  ട്രാൻസ്‌പോർട്ടുകളെ പൊതിഞ്ഞ് എല്ലാ JSON-RPC സന്ദേശങ്ങളും ഒരൊറ്റ `WireTrace`.
- `RevisionProof.prove()` ട്രേസിൽ നിന്ന് മാത്രം ഏത് പതിപ്പാണ് പ്രവർത്തിച്ചതെന്ന് തീരുമാനിക്കുന്നു.
  `requireModern()` എറിയുന്നു `SilentDowngrade` ട്രേസിൽ ഒരു വിജയകരമായ
  വിജയകരമായ `server/discover` ഉം പിന്നീട് അയച്ച എല്ലാ അഭ്യർത്ഥനകളിലും `2026-07-28`
  ഉം ഉണ്ടെന്ന് തെളിയുന്നില്ലെങ്കിൽ `_meta`. CI ഗാർഡായി ഇത് ഉപയോഗിക്കുക.
- `Exercise.tryTool()` ഒപ്പം `tryResources()` മടക്കിനൽകുന്നത് ഒരു `Outcome`:
  `unsupported` പിയർ ഒരു കഴിവ് പരസ്യപ്പെടുത്താതെയോ ടൂൾ ലിസ്റ്റ് നൽകാതെയോ ഇരിക്കുമ്പോൾ
  (ഒന്നും അയയ്ക്കുന്നില്ല), `failed` അഭ്യർത്ഥന അയച്ചെങ്കിലും പരാജയപ്പെട്ടപ്പോൾ, അല്ലെങ്കിൽ `ok`.
- `NegotiationException` നയത്തിന്റെ ഓരോ ഫലത്തിനും ഓരോ ഉപക്ലാസ് വീതം ഉണ്ട്:
  `DowngradeRefused`, `NoMutualVersion`, `ModernPeer`, `PermissionDenied`,
  `PeerUnavailable`, ഒപ്പം `SilentDowngrade`. പരിശോധനകൾ പരാജയം സംഭവിച്ചു എന്നതുമാത്രമല്ല, തരം തന്നെയാണ് ഉറപ്പാക്കുന്നത്
  എന്തെങ്കിലും പരാജയപ്പെട്ടു എന്നതുമാത്രമല്ല.

### വയറിലെ ആശയവിനിമയം എങ്ങനെ രേഖപ്പെടുത്തുന്നു

രണ്ട് SDK ക്ലയന്റുകൾക്കും നിങ്ങൾ നിർമ്മിച്ച് കൈമാറുന്ന ഒരു ട്രാൻസ്‌പോർട്ട് സ്വീകരിക്കാം. ആധുനിക
`McpClientTransport` ഇതിന് ഒരു മെത്തേഡ് മാത്രമുണ്ട്, `exchange()`അതിനാൽ `RecordingTransport`
യഥാർത്ഥ ട്രാൻസ്‌പോർട്ടിലേക്ക് അഭ്യർത്ഥന കൈമാറുന്നതിനു മുമ്പ് ഓരോ അഭ്യർത്ഥനയും രേഖപ്പെടുത്തുന്നു; കൂടാതെ
തിരികെ വരുന്ന ഓരോ സന്ദേശവും രേഖപ്പെടുത്തുന്നു. `RecordingLegacyTransport` ഇതും
ലെഗസി `sendMessage()` ക്ലയന്റിനും `connect()` മെത്തേഡുകൾക്കും ഇതേ കാര്യം ചെയ്യുന്നു.

ക്ലയന്റ് അയയ്ക്കുന്ന ഓരോ സന്ദേശവും റാപ്പറിലൂടെ കടന്നുപോകുന്നതിനാൽ, അയച്ച
മെത്തേഡുകളുടെ പട്ടിക പൂർണ്ണമാണ്. ക്ലയന്റ് കൃത്യമായി അയച്ചതായി ഒരു പരിശോധന ഉറപ്പാക്കുമ്പോൾ
`server/discover`, `tools/list`, ഒപ്പം `tools/call`, അതുവഴി ഒന്നും
`initialize` പുറത്തുപോയിട്ടില്ലെന്ന് തെളിയുന്നു. പിയർ സഹകരിക്കേണ്ടതില്ല.

## ഓരോ പരിശോധനയും എന്താണ് തെളിയിക്കുന്നത്

പരിശോധനകളുടെ പേരുകൾ `Class.method`എന്ന രൂപത്തിൽ കാണിച്ചിരിക്കുന്നു. ഓരോ ക്ലാസും Python ക്ലാസിനോട് സാമ്യമുള്ളതാണ്
ഇതിലുള്ള [`test_migration.py`](../../../../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/test_migration.py) പേരിന്റെ അവസാനം
`Tests` എന്നതിനുപകരം `Test`എന്ന് വരുന്ന `StdioCompatibilityTest` ഇതിനോട് സാമ്യമുള്ളതാണ്
`StdioCompatibilityTests`.

<!-- markdownlint-disable MD013 -->
| പരിശോധന | അത് തെളിയിക്കുന്നത് | നിയമം |
| --- | --- | --- |
| `StdioCompatibilityTest.discoverSuccessRunsModern` | ആധുനിക പിയറിനെതിരെ, കർശന ക്ലയന്റ് `2026-07-28`ചർച്ച ചെയ്ത് തീരുമാനിക്കുന്നു. ക്ലയന്റ് കൃത്യമായി അയയ്ക്കുന്നത് `server/discover`, `tools/list`, `tools/call`, അതിനാൽ `initialize`. `structuredContent` എന്നത് `outputSchema`നിബന്ധനയുമായി പൊരുത്തപ്പെടുന്നു; `requireModern()` വിജയിക്കുന്നു. | രണ്ട് കാലഘട്ടങ്ങളിലും പ്രവർത്തിക്കുന്ന ക്ലയന്റ് "**തീർച്ചയായും** ഉപയോഗിച്ച് പ്രോബ് ചെയ്യണം `server/discover` മറ്റേതെങ്കിലും അഭ്യർത്ഥന അയയ്ക്കുന്നതിന് മുമ്പ്” ([stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)) |
| `StdioCompatibilityTest.unsupportedVersionErrorRetriesWithoutFallback` | ഒരു `-32022` എന്ന് പട്ടികപ്പെടുത്തുന്ന `2026-07-28` SDK-യെ വീണ്ടും ശ്രമിക്കാൻ പ്രേരിപ്പിക്കുന്നു `server/discover` ഒരിക്കൽ. ലെഗസി അനുവദിച്ചിട്ടുണ്ടെങ്കിലും fallback ഇല്ലാതെ ഫലം ആധുനികമാണ്. സ്റ്റബ് ട്രാൻസ്‌പോർട്ട് ഉപയോഗിക്കുന്നു. | “ക്ലയന്റ് **തീർച്ചയായും** ഇതിൽ നിന്ന് പരസ്പരം പിന്തുണയ്ക്കുന്ന പതിപ്പ് `supported` തിരഞ്ഞെടുക്കുകയും അഭ്യർത്ഥന വീണ്ടും ശ്രമിക്കുകയും വേണം” ([പതിപ്പ് നിയന്ത്രണം](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#protocol-version-negotiation)) |
| `StdioCompatibilityTest.noMutualVersionNeverFallsBack` | ഒരു `-32022` മാത്രം പട്ടികപ്പെടുത്തുന്ന `2099-01-01` എറിയുന്നു `NoMutualVersion`, ലെഗസി അനുവദിച്ചിട്ടുണ്ടെങ്കിലും. സ്റ്റബ് ഉപയോഗിക്കുന്നു. | പതിപ്പ് നിയന്ത്രണം: “അല്ലെങ്കിൽ അനുയോജ്യമായ പതിപ്പൊന്നും ഇല്ലെങ്കിൽ ഉപയോക്താവിന് പിശക് കാണിക്കുക”; stdio: “ **ചെയ്യരുത്** fallback ചെയ്യാൻ `initialize`" |
| `StdioCompatibilityTest.otherModernErrorsNeverFallBack` | `-32020` ഒപ്പം `-32021` എറിയുന്നു `ModernPeer`. സ്റ്റബ് ഉപയോഗിക്കുന്നു. | “തിരിച്ചറിയാവുന്ന ആധുനിക JSON-RPC പിശക് ... ഒരു ആധുനിക സെർവറിനെ തിരിച്ചറിയിക്കുന്നു” ([പതിപ്പ് നിയന്ത്രണം](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#backward-compatibility-with-initialization-based-versions)) |
| `StdioCompatibilityTest.unrecognizedLegacyRepliesFallBackWhenAllowed` | `-32601`, `-32602`, `-32000`, ഒപ്പം `{}` എല്ലാം fallback ചെയ്യുന്നത് `initialize` ഇൽ `2025-11-25` ലെഗസി അനുവദിച്ചിരിക്കുമ്പോൾ. ട്രേസ് `server/discover`, `initialize`, `notifications/initialized`, `tools/list`ആണ്, കൂടാതെ `requireModern()` അത് ഇങ്ങനെ നിരസിക്കുന്നു `legacy`. | “fallback **പാടില്ല** ഒരു പ്രത്യേക പിശക് കോഡിനെ മാത്രം ആശ്രയിച്ചാകാൻ” (stdio) |
| `StdioCompatibilityTest.silentPeerTimesOutThenFallsBackWhenAllowed` | 1-സെക്കൻഡ് പ്രോബ് സമയപരിധിക്കുള്ളിൽ മറുപടിയില്ലെങ്കിൽ, അനുവദിച്ചിരിക്കുമ്പോൾ fallback ചെയ്യും. കർശന ക്ലയന്റ് എറിയുന്നത് `DowngradeRefused` (“സെർവർ മറുപടിയില്ല/1 സെക്കൻഡിനുള്ളിൽ കണ്ടെത്തുക”) എന്നതിനുപകരമാണ്. | “യുക്തിസഹമായ സമയപരിധിക്കുള്ളിൽ പ്രതികരിക്കുന്നില്ല: സെർവർ ലെഗസിയാണ്” (stdio) |
| `StdioCompatibilityTest.deadPeerFailsWithinTheBound` | നിശ്ശബ്ദമോ ഗാർബേജോ ആയ പിയർ എറിയുന്നത് `PeerUnavailable` fallback ചെയ്ത ശേഷവും 7 സെക്കൻഡിനുള്ളിൽ. ട്രേസ് `unproven`. | മികച്ച രീതി: ഓരോ കാത്തിരിപ്പിനും സമയപരിധി നിശ്ചയിക്കുക |
| `SilentDowngradeTest.clientRequiringModernFailsLoudlyOnOldPeer` | എന്നതിനെതിരെയുള്ള കർശന ക്ലയന്റ് `legacy_peer` (`-32601` ഒപ്പം `-32000`) എറിയുന്നത് `DowngradeRefused` “സെർവർ എന്ന സന്ദേശത്തോടെ/കണ്ടെത്തൽ -32601 ഉപയോഗിച്ച് പരാജയപ്പെട്ടു (മെത്തേഡ് കണ്ടെത്തിയില്ല)”. പിയർ 2025-11-25 സെർവറായിരിക്കാം; എന്നാൽ ഈ ക്ലയന്റിന് 2026-07-28 ആവശ്യമാണ്, അതിനാൽ initialize-ലേക്ക് fallback ചെയ്യില്ല.” പുറത്ത് പോയത് `server/discover` മാത്രമാണ്. | ലെഗസി സെർവറിനെതിരെയുള്ള ആധുനിക ക്ലയന്റ്: “stdio-യിൽ ക്ലയന്റുകൾ **തീർച്ചയായും** അയയ്ക്കണം `server/discover` ആദ്യം, അങ്ങനെ പരാജയം നിർണായകമാകും; തുടർന്ന് ക്ലയന്റ് ഉപയോക്താവിന് ചെയ്യാവുന്ന നടപടിയുള്ള പിശക് കാണിക്കും” ([പതിപ്പ് നിയന്ത്രണം](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#compatibility-matrix)) |
| `SilentDowngradeTest.sdkPinnedModeSkipsTheProbeSoTheTraceGuardCatchesIt` | പ്രോബ് ഇല്ലാത്ത സാധാരണ ആധുനിക ക്ലയന്റ് അയയ്ക്കുന്നത് `tools/call` ലേക്ക് `legacy_peer`. പിയർ അത് 2025 നിയമങ്ങൾ പ്രകാരം പ്രവർത്തിപ്പിക്കുന്നു; SDK പിശകില്ലാതെ കാലാവസ്ഥാ പ്രവചനം നൽകുന്നു. ശ്രദ്ധിക്കുന്നത് `requireModern()` മാത്രമാണ്: “ഉറപ്പിക്കാത്തതായി ട്രേസ് കാണിക്കുന്നു: അഭ്യർത്ഥനകൾക്ക് മറുപടി ലഭിച്ചെങ്കിലും കൈമാറ്റമോ കണ്ടെത്തലോ വിജയിച്ചില്ല.” | “പ്രോബ് ചെയ്യുന്നത് ഇപ്പോഴും **ശുപാർശ ചെയ്യപ്പെടുന്നു**: ചില ലെഗസി സെർവറുകൾ ... കാലഘട്ടം വ്യക്തമല്ലാത്ത ഒരു മെത്തേഡ് പ്രവർത്തിപ്പിച്ചേക്കാം (ഉദാഹരണത്തിന് `tools/call`) ലെഗസി അർത്ഥപ്രകാരം” (stdio) |
| `SilentDowngradeTest.legacyClientIsADeliberateChoice` | SDK-യുടെ ലെഗസി ക്ലയന്റ് അയയ്ക്കുന്നത് `initialize` ഒപ്പം `notifications/initialized` ഇവയാണ്; അതിന് ലഭിക്കുന്നത് `2025-11-25`. ആ പാക്കേജ് തിരഞ്ഞെടുക്കുന്നതിലൂടെ മാത്രമേ 2025 ലഭിക്കൂ. `requireModern()` എന്നിരുന്നാലും ട്രേസിനെ ഇങ്ങനെ നിരസിക്കുന്നു `legacy`. | മികച്ച രീതി: downgrade തിരഞ്ഞെടുക്കുന്നത് വ്യക്തമായി കാണിക്കുക |
| `SilentDowngradeTest.traceGuardRejectsMixedEras` | ഒപ്പം `server/discover` വിജയിച്ച ഒരു ട്രേസ് തെളിയിക്കുന്നത് `initialize` ആണെന്ന്; കൂടാതെ `conflict`അത് നിരസിക്കുന്നു. `requireModern()` മികച്ച രീതി: ലാബിന്റെ ട്രേസ് ഗാർഡ് | പ്രോബിൽ |
| `PermissionTest.permissionErrorOnTheProbeNeverFallsBack` | `-32010` എറിയുന്നു (`--guard-discover`) , ലെഗസി അനുവദിച്ചിട്ടുണ്ടെങ്കിലും. `PermissionDenied`സ്പെസിഫിക്കേഷന്റെ അക്ഷരാർത്ഥത്തിൽ നിന്ന് ലാബ് ഉദ്ദേശ്യപൂർവം മാറുന്നിടം; കാണുക | എപ്പോൾ fallback ചെയ്യണമെന്ന് തീരുമാനിക്കുക [ടോക്കൺ ഇല്ലെങ്കിൽ, കാലഘട്ടം ആധുനികമായി തുടരും; കൂടാതെ](../../README.md#decide-when-to-fall-back) |
| `PermissionTest.permissionErrorOnACallFailsWithoutDowngrading` | ആണ് `get_forecast` “JSON-RPC പിശക് -32010: അനുമതി നിഷേധിച്ചു: സജ്ജമാക്കുക” എന്ന സന്ദേശത്തോടെ `failed` എന്നിരുന്നാലും വിജയിക്കുന്നു. WEATHER_TOKEN". `requireModern()` മികച്ച രീതി: ക്രെഡൻഷ്യലുകൾ ശരിയാക്കുക; ഒരിക്കലും downgrade ചെയ്യരുത് | പ്രോബിൽ HTTP 401, 403 എന്നിവ ലഭിച്ചാൽ എറിയുന്നത് |
| `PermissionTest.http401And403NeverTriggerDowngrade` | ആണ്; പുറത്തുപോയത് `PermissionDenied`മാത്രമാണ്. SDK-യുടെ `server/discover` ചലഞ്ച് `McpHttpStatusException` നിലനിർത്തുന്നു `WWW-Authenticate` അല്ലെങ്കിൽ (`resource_metadata=` മികച്ച രീതി: 401, 403 എന്നിവ വരുന്നത് `insufficient_scope`). | അംഗീകാരത്തിൽ നിന്നാണ് [ൽ നിന്ന്](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization), പതിപ്പ് നിയന്ത്രണത്തിൽ നിന്നല്ല |
| `PermissionTest.httpEmpty400FallsBackOnlyWhenAllowed` | ശൂന്യമായ 400 strict client-നെ exception എറിയാൻ ഇടയാക്കുന്നു `DowngradeRefused`. പഴയ രീതി അനുവദിച്ചാൽ, legacy HTTP client അതേ URL-ൽ fallback ചെയ്യുകയും `get_forecast` യാതൊരു credentials-ഉം ഇല്ലാതെ പ്രവർത്തിക്കുകയും ചെയ്യും. അതിനാലാണ് fallback ഐച്ഛികമാക്കിയിരിക്കുന്നത്. | “ `400 Bad Request`ൽ, client **ചെയ്യണം** fallback ചെയ്യുന്നതിന് മുമ്പ് response body പരിശോധിക്കണം”; “body ശൂന്യമോ തിരിച്ചറിയാവുന്ന modern JSON-RPC പിശകല്ലാത്തതോ ആണെങ്കിൽ, fallback ചെയ്യുക `initialize`" ([Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#backward-compatibility)) |
| `OutputSchemaTest.structuredContentMatchesTheOutputSchema` | സാധുവായ `structuredContent` ആണ് `ok` രണ്ട് കാലഘട്ടങ്ങളിലും. | “Servers **നിർബന്ധമായും** ഈ schema-യോട് പൊരുത്തപ്പെടുന്ന ഘടനാപരമായ ഫലങ്ങൾ നൽകണം” ([tools](https://modelcontextprotocol.io/specification/2026-07-28/server/tools#output-schema)) |
| `OutputSchemaTest.structuredContentThatBreaksTheSchemaIsRejected` | ഇതിൽ `--bad-output`, modern client തെറ്റായ ഉള്ളടക്കം പരിശോധിക്കാതെ തിരികെ നൽകുന്നു; അതിനാൽ `Exercise` അത് പരിശോധിച്ച് റിപ്പോർട്ട് ചെയ്യുന്നു `failed` (“ഘടനാപരമായ ഉള്ളടക്കം അസാധുവാണ്: ...”). legacy client അത് സ്വയം നിരസിക്കുന്നു (“Tool call ഫലത്തിന്റെ validation പരാജയപ്പെട്ടു”). തെറ്റായ ഉള്ളടക്കം wire-ൽ ഉണ്ട്; അതിനാൽ tool പ്രവർത്തിച്ചു. | “Clients **ചെയ്യണം** ഈ schema-യുമായി താരതമ്യം ചെയ്ത് ഘടനാപരമായ ഫലങ്ങൾ validate ചെയ്യണം” (tools) |
| `UnsupportedFeatureTest.unsupportedFeatureIsReportedNotFailed` | രണ്ട് കാലഘട്ടങ്ങളിലും, `resources` യും `get_alerts` tool-ഉം `unsupported`ആണ്. കണക്റ്റ് ചെയ്തതിനുശേഷം അയക്കുന്ന ഏക request `tools/list`ആണ്; `resources/list` യോ `tools/call` യോ പുറത്തേക്ക് അയയ്ക്കുന്നില്ല. | പ്രായോഗികമായി: പിന്തുണയില്ലാത്തതും പരാജയപ്പെട്ടതും പരിഹരിക്കേണ്ട വിധം വ്യത്യസ്തമാണ്; കാണുക [പിന്തുണയില്ലാത്തത് പരാജയപ്പെട്ടതല്ല](../../README.md#unsupported-isnt-failed) |
| `TraceTest.committedTracesProveOldAndNew` | Java trace guard, `../python/traces`: `before` ൽ കാണുന്ന transcripts-ൽ Python guard-നോട് പൊരുത്തപ്പെടുന്നു `legacy` ആണ് `2025-11-25`, `after` കടന്നുപോകുന്നു `requireModern()` ഇല്ലാതെ `initialize`, കൂടാതെ `fallback` ആണ് `legacy` ഒരു `-32601` probe മറുപടിക്കുശേഷം. | പ്രായോഗികമായി: ഓരോ ഭാഷയും ഒരേ transcript-ുമായി താരതമ്യം ചെയ്ത് പരിശോധിക്കുക |
<!-- markdownlint-enable MD013 -->

## നിരീക്ഷിച്ച SDK പെരുമാറ്റം

ഇവ 2026-12-05-ന് Java SDK 2.2.0, JDK
25.0.5.1+2, Maven 3.9.11, Python 3.13.14 എന്നിവ ഉപയോഗിച്ച് Windows-ൽ നടത്തിയ test run-ുകളിൽ നിന്നുള്ളവയാണ്.

- **സ്വയമേവ fallback ഇല്ല.** modern client ഒരിക്കലും അയയ്ക്കുന്നില്ല `initialize`, കൂടാതെ
  അതിന്റെ version list മാറ്റാൻ നിങ്ങൾക്ക് കഴിയില്ല: `protocolVersions()` builder method
  package-private ആണ് (`McpClient.java` L165), കൂടാതെ list-ന്റെ default മൂല്യം
  `[2026-07-28]` (L91)ആണ്. legacy client എല്ലായ്പ്പോഴും അയയ്ക്കുന്നത് `initialize`ആണ്. രണ്ട് കാലഘട്ടങ്ങളെയും
  പിന്തുണയ്ക്കാൻ, client തിരഞ്ഞെടുക്കുന്നത് നിങ്ങളുടെ code ആണ്; `Negotiator` യും അങ്ങനെ ചെയ്യുന്നു.
- **സ്വയമേവ probe ഇല്ല.** modern client വിളിക്കുന്നത് `server/discover` നിങ്ങൾ
  വിളിക്കുമ്പോൾ മാത്രമാണ് `discover()`. അത് ഇല്ലെങ്കിൽ, പഴയ peer-ലേക്കുള്ള ഒരു call വിജയിച്ചേക്കാം
  നിശ്ശബ്ദമായി; ഇത് `sdkPinnedModeSkipsTheProbeSoTheTraceGuardCatchesIt` കാണിക്കുന്നു.
- **ഇല്ലാത്ത `resultType` ആയി കണക്കാക്കുന്നു `complete`.** 2025-ലെ മറുപടിയിൽ
  `resultType`ഇല്ല; modern client അത് സ്വീകരിക്കുന്നു. അതേ
  [പാഠം 18-ലെ Java README](../../../18-multi-round-trip/solution/java/README.md#what-the-java-sdk-does-and-doesnt-do-here)
  യും ഈ വിടവ് വിവരിക്കുന്നു.
- **ഒരു `{}` മറുപടി ഒരു `DiscoverResult`.** ആയി decode ചെയ്യപ്പെടുന്നു. SDK സ്വതേ മൂല്യങ്ങൾ പൂരിപ്പിക്കുകയും
  ഒരു മുന്നറിയിപ്പ് രേഖപ്പെടുത്തുകയും ചെയ്യുന്നു. `Negotiator` raw മറുപടിയിൽ പരിശോധിക്കുന്നത്
  `supportedVersions`ആണ്; അതിനാൽ `{}` legacy ആയി കണക്കാക്കപ്പെടുന്നു.
- **modern client പരിശോധിക്കുന്നില്ല `outputSchema`.** `Exercise` SDK-യുടെ സ്വന്തം
  `structuredContent` ഉപയോഗിച്ച് validate ചെയ്യുന്നു `JsonSchemaValidator`
  (`McpJsonDefaults.getSchemaValidator()`).
- **legacy client പരിശോധിക്കുന്നത് `outputSchema`** നിങ്ങൾ ഇത് ഓണാക്കുമ്പോഴാണ്
  `enableCallToolSchemaCaching(true)`. തുടർന്ന് അത് എറിയുന്നത്
  `IllegalArgumentException` (“Tool call ഫലത്തിന്റെ validation പരാജയപ്പെട്ടു”)എന്നതാണ്. ഇതോടൊപ്പം
  caching ഓണായിരിക്കുമ്പോൾ, അത് അയയ്ക്കുകയും ചെയ്യുന്നു `tools/list` അകത്ത് `initialize()`, അതുകൊണ്ടാണ്
  fallback trace അവസാനിക്കുന്നത് `tools/list`.
- **`-32022` ഒരിക്കൽ വീണ്ടും ശ്രമിക്കുന്നു** client-ന്റെ version-ുകളിൽ ആദ്യം ഉള്ളതുപയോഗിച്ച്, അതിൽ
  പിശകിന്റെ `supported` list ഉൾപ്പെട്ടിരിക്കുന്നു. അല്ലാത്തപക്ഷം client എറിയുന്നത്
  `McpException`. `-32021` ആയി വരുന്നു `McpMissingClientCapabilityException`,
  ന്റെ ഒരു subclass `McpException`.
- **HTTP പിശകുകളുടെ വിശദാംശങ്ങൾ നിലനിൽക്കും.** `McpHttpStatusException` ഉണ്ട്
  `statusCode()`, `headers()`, കൂടാതെ `body()`, അതിനാൽ നിങ്ങൾക്ക്
  `WWW-Authenticate` challenge വായിച്ച് auth flow ആരംഭിക്കാം.
- **JSON-RPC അല്ലാത്ത വരികൾ modern stdio transport ഒഴിവാക്കുന്നു**, അതിനാൽ
  പ്രശ്നകരമായ peer നിശ്ശബ്ദമായ peer പോലെയാണ് കാണപ്പെടുന്നത്: probe അവസാനിക്കുന്നത്
  `McpTimeoutException`.
- **stdio fallback peer-നെ വീണ്ടും ആരംഭിക്കുന്നു.** രണ്ട് client-ുകളും ഒരേ
  transport പങ്കിടുന്നില്ല; അതിനാൽ legacy client ഒരു പുതിയ process ആരംഭിക്കുന്നു. HTTP-യിൽ അത്
  URL വീണ്ടും ഉപയോഗിക്കുന്നു.

## പ്രതീക്ഷിക്കപ്പെടുന്ന പിന്തുണയില്ലാത്ത സവിശേഷതകൾ

Java SDK 2.2.0 നൽകാത്ത കാര്യങ്ങളാണിവ. ടെസ്റ്റുകൾ ഇവയെ പരാജയങ്ങളായി കാണാതെ
പ്രതീക്ഷിക്കപ്പെടുന്നവയായി കണക്കാക്കുന്നു:

- **സ്വയമേവ രണ്ട് കാലഘട്ടങ്ങൾ പിന്തുണയ്ക്കുന്ന mode.** Python-ന്റെ `mode="auto"` യും TypeScript-ന്റെ
  `versionNegotiation: { mode: 'auto' }` യ്ക്കും Java-യിൽ തുല്യമായൊരു സംവിധാനം ഇല്ല;
  തെളിവ് കാണുന്നത് [നിരീക്ഷിച്ച SDK പെരുമാറ്റം](#observed-sdk-behavior)ലാണ്. അതിനാൽ
  Python-ന്റെ `test_sdk_auto_mode_downgrades_on_a_bare_401` ന് Java-യിൽ
  തുല്യമായൊന്നില്ല: സ്വയമേവ downgrade ചെയ്യുന്ന mode ഇല്ല.
- **modern client-ൽ protocol version തിരഞ്ഞെടുക്കൽ.**
- **modern client-ൽ output schema validation.** `Exercise` അത് ചെയ്യുന്നു.
- **ഇല്ലാത്ത `resultType`.** decode ചെയ്ത ഫലം
  field ഇല്ലായിരുന്നുവെന്ന് സൂചിപ്പിക്കുന്നില്ല; അതിനാൽ trace guard മാത്രമാണ് ഏക പരിശോധന.
- **Tasks ഉൾപ്പെടെയുള്ള വിപുലീകരണങ്ങൾ.** കാണുക
  [കാർഡ്](../../cards/java.md#tier-and-extensions).

## LangChain4j അല്ല, ഔദ്യോഗിക SDK

ഈ suite ഉപയോഗിക്കുന്നത് `io.modelcontextprotocol.sdk:mcp`ആണ്; ഇത്
ലെ ഔദ്യോഗിക Java SDK ആണ് [SDK പട്ടിക](https://modelcontextprotocol.io/docs/sdk). LangChain4j
ഔദ്യോഗിക MCP SDK അല്ല; LangChain4j-ന്റെ ഒരു ഉദാഹരണം 2026-07-28-ലെ conformance തെളിയിക്കുന്നില്ല
. Spring AI 2.1.0 ഔദ്യോഗിക SDK-യെ അടിസ്ഥാനമാക്കിയാണെങ്കിലും, നിങ്ങൾ
സജ്ജമാക്കുന്നില്ലെങ്കിൽ അത് legacy protocol-ൽ തന്നെ തുടരും `protocol: MODERN`; കാണുക
[കാർഡ്](../../cards/java.md#choose-the-library).

## പരിശോധിച്ചുറപ്പിച്ചിട്ടില്ല

- **Sample CI.** ഈ ഫോൾഡർ രജിസ്റ്റർ ചെയ്തിരിക്കുന്നത് `.github/samples.json`ലാണ്, കൂടാതെ
  `python .github/scripts/samples_ci.py --run` പ്രാദേശികമായി വിജയിച്ചു (19 ടെസ്റ്റുകൾ).
  ഇതുവരെ GitHub Actions-ൽ ഇത് പ്രവർത്തിപ്പിച്ചിട്ടില്ല. peer-കൾ ആരംഭിക്കാൻ Maven job-ന്
  runner-ൽ Python ആവശ്യമാണ്.
- **macOS, Linux.** പരിശോധിച്ചത് Windows-ൽ മാത്രമാണ്. peer-കളും timeout-ുകളും
  OS-നെ ആശ്രയിക്കുന്നില്ലെങ്കിലും, log വരികൾ വ്യത്യസ്തമായേക്കാം.
- **Spring AI `protocol: MODERN`.** ഈ suite നേരിട്ട് SDK ഉപയോഗിക്കുന്നു.
- **`-32022`, `-32020`, കൂടാതെ `-32021` ഒരു യഥാർത്ഥ peer-ൽ നിന്ന്.** ഒന്നും അവ അയയ്ക്കുന്നില്ല
  ; അതിനാൽ ഈ ടെസ്റ്റുകൾ ഒരു stub transport ഉപയോഗിക്കുന്നു.
- **HTTP 5xx, 405, 3xx, HTTP timeout-ുകൾ.** `Negotiator` അവയെ ഒരു
  സേവനത്തകരാറായി (`PeerUnavailable`)കണക്കാക്കുന്നു; എന്നാൽ ഒരു frozen peer-ും അവ അയയ്ക്കുന്നില്ല, അതിനാൽ ഒരു ടെസ്റ്റും
  അവയെ പരിശോധിക്കുന്നില്ല.
- **trace-ലെ പ്രശ്നകരമായ വരി.** modern stdio transport അത് ഒഴിവാക്കുന്നു
  അത് `RecordingTransport` കാണുന്നതിന് മുമ്പ്; അതിനാൽ trace-ൽ അത് കാണിക്കാനാവില്ല.
- **`modern_peer.py`.** ഇതിന് Python SDK ആവശ്യമാണ്. ഈ suite ഉപയോഗിക്കുന്നത്
  സ്റ്റാൻഡേർഡ് ലൈബ്രറിയിലെ `auth_error_peer.py` ആണ്; token ഉപയോഗിച്ച് modern peer ആയി പ്രവർത്തിക്കുന്നതിനാൽ
  Python-നായി ഒന്നും ഇൻസ്റ്റാൾ ചെയ്യേണ്ടതില്ല.
- **Python-ന്റെ മറ്റ് പരിശോധനകൾ.** `RegistrationTests` ഒരു Python server-ന്റെ
  `x-mcp-header` registration പരിശോധിക്കുകയും
  `test_fresh_captures_match_the_committed_traces` transcripts വീണ്ടും രേഖപ്പെടുത്തുകയും ചെയ്യുന്നു
  Python SDK ഉപയോഗിച്ച്. ഈ suite client-ഭാഗം മാത്രമാണ്; ഇവ രണ്ടും ഇതിലില്ല.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**അറിയിപ്പ്**:
ഈ രേഖ AI പരിഭാഷാ സേവനം [Co-op Translator](https://github.com/Azure/co-op-translator) ഉപയോഗിച്ച് പരിഭാഷപ്പെടുത്തിയതാണ്. ഞങ്ങൾ കൃത്യതയ്ക്കായി ശ്രമിക്കുന്നുവെങ്കിലും, ഓട്ടോമേറ്റഡ് പരിഭാഷകളിൽ പിഴവുകൾ അല്ലെങ്കിൽ തെറ്റായ വിവരങ്ങൾ ഉണ്ടാകാൻ സാധ്യതയുണ്ട്. അതിന്റെ സ്വാഭാവിക ഭാഷയിലുള്ള അസൽ രേഖയാണ് പ്രാമാണികമായ ഉറവിടമായി പരിഗണിക്കേണ്ടത്. നിർണായകമായ വിവരങ്ങൾക്ക്, പ്രൊഫഷണൽ മനുഷ്യ പരിഭാഷ ശുപാർശ ചെയ്യുന്നു. ഈ പരിഭാഷ ഉപയോഗിച്ച് ഉണ്ടാകുന്ന തെറ്റിദ്ധാരണകൾ അല്ലെങ്കിൽ തെറ്റായ വ്യാഖ്യാനങ്ങൾക്കായി ഞങ്ങൾ ഉത്തരവാദികളല്ല.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->