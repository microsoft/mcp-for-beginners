# Javaയിലെ പഴയ peer അഭ്യാസം

> ഈ പാഠം ലക്ഷ്യമിടുന്നത് [MCP സ്പെസിഫിക്കേഷൻ 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

പാഠത്തിലെ പഴയ peer അഭ്യാസത്തിന്റെ Java പതിപ്പാണിത്/ആധുനിക peer അഭ്യാസം. നിങ്ങൾ
ഔദ്യോഗിക
[MCP Java SDK 2.2.0](https://github.com/modelcontextprotocol/java-sdk/releases/tag/v2.2.0)
അതേ സ്ഥിരമാക്കിയ peer-ുകളുമായി ബന്ധിപ്പിക്കുന്നു; അവയാണ് [Python പരിഹാരം](../python/README.md) ഉപയോഗിക്കുന്നത്,
തുടർന്ന് ഏത് പ്രോട്ടോക്കോൾ പതിപ്പാണ് പ്രവർത്തിച്ചതെന്ന് wire-ൽ നിന്ന് തെളിയിക്കുന്നു. ഇതിൽ അടിസ്ഥാന സവിശേഷതകൾ മാത്രമേ ഉൾപ്പെടൂ
Javaയ്ക്കായി extension അഭ്യാസങ്ങളൊന്നുമില്ല.

Java SDK 2.2.0-ൽ സ്വയമേവ fallback ഇല്ല. അതിന്റെ ആധുനിക client
(`io.modelcontextprotocol.modern.client`) 2026-07-28 മാത്രം സംസാരിക്കുന്നു; ഒരിക്കലും
അയയ്ക്കുന്നില്ല `initialize`. അതിന്റെ legacy client (`io.modelcontextprotocol.client`)
2025-ലെ പതിപ്പുകൾ സംസാരിക്കുന്നു; എല്ലായ്പ്പോഴും ഇതോടെയാണ് ആരംഭിക്കുന്നത് `initialize`. ഇവയിലൊന്നും
മറ്റൊന്നിലേക്ക് മാറുന്നില്ല. അതിനാൽ ഈ പരിഹാരം downgrade വ്യക്തമായി
തിരഞ്ഞെടുക്കാവുന്ന രീതിയിലാക്കുന്നു; 2026-07-28 ആവശ്യപ്പെടുന്ന client പഴയ peer-ിൽ
2025-11-25 നിശ്ശബ്ദമായി പ്രവർത്തിക്കുന്നതിന് പകരം വ്യക്തമായി പരാജയപ്പെടുന്നുവെന്ന് പരിശോധനകൾ കാണിക്കുന്നു.

ആദ്യം വായിക്കുക: [പാഠവും](../../README.md) കൂടാതെ
[Java migration കാർഡും](../../cards/java.md) ഇവയാണ് ഈ
സ്യൂട്ട് പരിശോധിക്കുന്ന നിയമങ്ങൾ വിശദീകരിക്കുന്നത്.

## മുൻവ്യവസ്ഥകൾ

- Temurin JDK 25 (25.0.5.1+2 ഉപയോഗിച്ച് പരിശോധിച്ചത്) കൂടാതെ Maven 3.9.x (ഇത് ഉപയോഗിച്ച് പരിശോധിച്ചത്
  3.9.11).
- നിങ്ങളുടെ സിസ്റ്റത്തിൽ Python 3.10 അല്ലെങ്കിൽ അതിനുശേഷമുള്ള പതിപ്പ് `PATH` ആയി `python`ആയിരിക്കണം. peer-ുകൾ
  Python സ്റ്റാൻഡേർഡ് ലൈബ്രറി മാത്രം ഉപയോഗിക്കുന്നതിനാൽ, അവയ്ക്കായി ഒന്നും ഇൻസ്റ്റാൾ ചെയ്യേണ്ടതില്ല. നിങ്ങളുടെ
  ഇന്റർപ്രിറ്ററിന് മറ്റൊരു പേരാണെങ്കിൽ, സജ്ജമാക്കുക `PYTHON` എൻവയൺമെന്റ് വേരിയബിൾ; ഉദാഹരണത്തിന്
  ഇങ്ങനെ `$env:PYTHON = "python3"`.

പ്രോജക്റ്റിൽ സ്ഥിരപ്പെടുത്തിയിരിക്കുന്നത് `io.modelcontextprotocol.sdk:mcp` 2.2.0, `slf4j-simple`
ലോഗുകൾക്കായി 2.0.20-ഉം, JUnit 6.1.3-ഉം ആണ്.

## പരിശോധനകൾ പ്രവർത്തിപ്പിക്കുക

ഈ ഫോൾഡറിൽ നിന്ന്:

```powershell
mvn -B -ntp verify
```

പ്രതീക്ഷിക്കുക `Tests run: 19, Failures: 0, Errors: 0, Skipped: 0` കൂടാതെ
`BUILD SUCCESS` ഏകദേശം 20 സെക്കൻഡിനുള്ളിൽ. ഓരോ പരിശോധനയും അതിന്റേതായ peer പ്രോസസ് ആരംഭിക്കുന്നു
പരിശോധന അവസാനിക്കുമ്പോൾ അത് നിർത്തുകയും ചെയ്യുന്നു. ഒരു ക്ലാസ് മാത്രം പ്രവർത്തിപ്പിക്കാൻ, ചേർക്കുക
`-Dtest=SilentDowngradeTest`.

ഈ പ്രവർത്തനം ഉദ്ദേശ്യപൂർവം ചില SDK ലോഗ് വരികളും പ്രിന്റ് ചെയ്യുന്നു. ഇവ പ്രതീക്ഷിക്കാവുന്നവയാണ്:

- `DiscoverResult: missing required fields during deserialization;
  substituting defaults`: ഒരു legacy peer probe-ന് മറുപടി നൽകി `{}`.
- `Ignoring a malformed message from the server` കൂടാതെ
  `Error processing inbound message for line: <html>502 Bad Gateway</html>`:
  modern-നും തുടർന്ന് legacy-ക്കും ഉള്ള transport-ുകൾ കണ്ട garbage peer.
- `Tool call result validation failed`: legacy client നിരസിക്കുന്നു
  `--bad-output`.
- `MCP server process failed with code 1`: Windows ഈ exit code റിപ്പോർട്ട് ചെയ്യുന്നു
  legacy client ഒരു peer നിർത്തുമ്പോൾ.

## സ്യൂട്ട് എങ്ങനെ പ്രവർത്തിക്കുന്നു

സ്യൂട്ടിൽ MCP server ഉൾപ്പെടുത്തിയിട്ടില്ല. പരിശോധനകൾ Python peer-ുകളെ ആരംഭിക്കുന്നു
ഇതിൽ നിന്ന് `../python` ഉപയോഗിച്ച് `python -u <peer>.py`:

<!-- markdownlint-disable MD013 -->
| Peer | അതിന്റെ സ്വഭാവം |
| --- | --- |
| `auth_error_peer.py` | കർശനമായ 2026-07-28 stdio server. `get_forecast` ആവശ്യപ്പെടുന്നു `WEATHER_TOKEN=let-me-in`, അല്ലെങ്കിൽ `-32010`മറുപടി നൽകുന്നു. ഇത് `initialize` ഉപയോഗിച്ച് മറുപടി നൽകുന്നു `-32022`. token ഉണ്ടെങ്കിൽ, ഇതാണ് ആധുനിക peer. |
| `legacy_peer.py` | സ്ഥിരമാക്കിയ 2025-11-25 stdio server. `--discover-error` എങ്ങനെ മറുപടി നൽകണമെന്ന് തിരഞ്ഞെടുക്കുന്നു `server/discover`: `-32601`, `-32602`, `-32000`, `{}`, അല്ലെങ്കിൽ നിശ്ശബ്ദത പാലിക്കുന്നു. |
| `broken_peer.py` | നിശ്ശബ്ദമായോ garbage എഴുതിയോ ഇരിക്കുന്ന, പ്രവർത്തനരഹിതമായ peer. |
| `http_peer.py` | സ്ഥിരമാക്കിയ 2025-11-25 Streamable HTTP server; ഇത് `server/discover` 400, 401, അല്ലെങ്കിൽ 403 ഉപയോഗിച്ച് മറുപടി നൽകുന്നു. |
<!-- markdownlint-enable MD013 -->

ക്ലാസുകൾ `src/main/java/com/microsoft/mcp/sample/migration` ലാബിന്റെ
പ്രവർത്തനങ്ങൾ നിർവഹിക്കുന്നു:

- `Negotiator` കണക്ഷൻ നയമാണ്. ഇത് probe ചെയ്യുന്നത് `server/discover`
  modern client വഴി; മറുപടിയിൽ നിന്ന് ഏത് കാലഘട്ടമാണെന്ന് തീരുമാനിക്കുന്നു. ഇത്
  സത്യമാണെങ്കിൽ മാത്രമേ `Options.allowLegacy()` legacy client-ലേക്ക് fallback ചെയ്യൂ.
  `Options.strict()` ഒരിക്കലും fallback ചെയ്യുന്നില്ല.
- `RecordingTransport` കൂടാതെ `RecordingLegacyTransport` SDK-യുടെ സ്വന്തം
  transport-ുകളെ പൊതിഞ്ഞ്, എല്ലാ JSON-RPC സന്ദേശങ്ങളും ഒരൊറ്റതിൽ രേഖപ്പെടുത്തുന്നു `WireTrace`.
- `RevisionProof.prove()` trace മാത്രം നോക്കി ഏത് പതിപ്പാണ് പ്രവർത്തിച്ചതെന്ന് തീരുമാനിക്കുന്നു.
  `requireModern()` എറിയുന്നു `SilentDowngrade` trace-ൽ ഒരു
  വിജയകരമായ `server/discover` ഉം അതിനുശേഷമുള്ള എല്ലാ അഭ്യർത്ഥനകളിലും `2026-07-28`
  ഉണ്ടെന്നും `_meta`കാണിച്ചില്ലെങ്കിൽ. CI പരിശോധനാ കവചമായി ഇത് ഉപയോഗിക്കുക.
- `Exercise.tryTool()` കൂടാതെ `tryResources()` ഒരു `Outcome`:
  `unsupported` peer ഒരു കഴിവ് പരസ്യപ്പെടുത്താതിരിക്കുകയോ ഒരു tool പട്ടികപ്പെടുത്താതിരിക്കുകയോ ചെയ്യുമ്പോൾ
  (ഒന്നും അയയ്ക്കില്ല), `failed` ഒരു അഭ്യർത്ഥന അയച്ച് അത് പരാജയപ്പെട്ടാൽ, അല്ലെങ്കിൽ `ok`.
- `NegotiationException` നയത്തിന്റെ ഓരോ ഫലത്തിനും ഓരോ subclass വീതം ഉണ്ട്:
  `DowngradeRefused`, `NoMutualVersion`, `ModernPeer`, `PermissionDenied`,
  `PeerUnavailable`, കൂടാതെ `SilentDowngrade`. പരിശോധനകൾ വെറും പരാജയം സംഭവിച്ചോ എന്നല്ല, അതിന്റെ തരം തന്നെയാണ് ഉറപ്പാക്കുന്നത്
  എന്തെങ്കിലും പരാജയപ്പെട്ടുവെന്നതുമാത്രമല്ല.

### wire എങ്ങനെ രേഖപ്പെടുത്തുന്നു

രണ്ട് SDK client-ുകൾക്കും നിങ്ങൾ നിർമ്മിച്ച് നൽകുന്ന transport ഉപയോഗിക്കാം. modern client-ിന്
`McpClientTransport` ഒരു method മാത്രമേയുള്ളൂ, `exchange()`അതിനാൽ `RecordingTransport`
യഥാർഥ transport-ിലേക്ക് കൈമാറുന്നതിന് മുമ്പ് ഓരോ അഭ്യർത്ഥനയും രേഖപ്പെടുത്തുന്നു; കൂടാതെ
തിരികെ വരുന്ന ഓരോ സന്ദേശവും രേഖപ്പെടുത്തുന്നു. `RecordingLegacyTransport` legacy client-ിനും
അതേ കാര്യം ചെയ്യുന്നു `sendMessage()` കൂടാതെ `connect()` method-ുകൾക്കായി.

ഒരു client അയയ്ക്കുന്ന എല്ലാ സന്ദേശങ്ങളും wrapper-ിലൂടെ കടന്നുപോകുന്നതിനാൽ, അയച്ച
method-ുകളുടെ പട്ടിക പൂർണ്ണമാണ്. client കൃത്യമായി അയച്ചത്
`server/discover`, `tools/list`ഉം `tools/call`ഉം മാത്രമാണെന്ന് ഒരു പരിശോധന ഉറപ്പാക്കുമ്പോൾ, അതിലൂടെ
`initialize` ഒന്നും അയച്ചിട്ടില്ലെന്ന് തെളിയുന്നു. peer സഹകരിക്കേണ്ടതില്ല.

## ഓരോ പരിശോധനയും തെളിയിക്കുന്നത്

പരിശോധനാ പേരുകൾ `Class.method`എന്ന രീതിയിലാണ് കാണിച്ചിരിക്കുന്നത്. ഓരോ ക്ലാസും Python ക്ലാസിനോട് പൊരുത്തപ്പെടുന്നു
ഇതിലെ [`test_migration.py`](../../../../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/test_migration.py) പേരിന്റെ അവസാനം
`Tests` എന്നതിന് പകരം `Test`എന്ന് വരുന്നത്. ഉദാഹരണത്തിന്, `StdioCompatibilityTest` ഇതിനോട് പൊരുത്തപ്പെടുന്നു
`StdioCompatibilityTests`.

<!-- markdownlint-disable MD013 -->
| പരിശോധന | അത് തെളിയിക്കുന്നത് | നിയമം |
| --- | --- | --- |
| `StdioCompatibilityTest.discoverSuccessRunsModern` | modern peer-ിനെതിരെ, കർശനമായ client ചർച്ച ചെയ്യുന്നത് `2026-07-28`ആണ്. client കൃത്യമായി അയയ്ക്കുന്നത് `server/discover`, `tools/list`, `tools/call`ആണ്; അതിനാൽ `initialize`. `structuredContent` എന്നത് `outputSchema`പൊരുത്തപ്പെടുന്നു; കൂടാതെ `requireModern()` വിജയിക്കുന്നു. | രണ്ട് കാലഘട്ടങ്ങളിലും പ്രവർത്തിക്കുന്ന client "**ചെയ്യേണ്ടതാണ്** ഉപയോഗിച്ച് probe ചെയ്യുക `server/discover` മറ്റേതെങ്കിലും അഭ്യർത്ഥന അയയ്ക്കുന്നതിന് മുമ്പ്" ([stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)) |
| `StdioCompatibilityTest.unsupportedVersionErrorRetriesWithoutFallback` | ഒരു `-32022` എന്ന് പട്ടികപ്പെടുത്തുന്ന `2026-07-28` SDK വീണ്ടും ശ്രമിക്കാൻ ഇടയാക്കുന്നു `server/discover` ഒരു തവണ. legacy അനുവദിച്ചിരിക്കുമ്പോഴും fallback ഇല്ലാതെ ഫലം ആധുനികമായിരിക്കും. stub transport ഉപയോഗിക്കുന്നു. | "client **ചെയ്യേണ്ടതാണ്** ഇതിൽ നിന്ന് പരസ്പരം പിന്തുണയ്ക്കുന്ന ഒരു പതിപ്പ് തിരഞ്ഞെടുക്കുക `supported` പട്ടിക; തുടർന്ന് അഭ്യർത്ഥന വീണ്ടും ശ്രമിക്കുക" ([പതിപ്പ് ക്രമീകരണം](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#protocol-version-negotiation)) |
| `StdioCompatibilityTest.noMutualVersionNeverFallsBack` | ഒരു `-32022` മാത്രം പട്ടികപ്പെടുത്തുന്ന `2099-01-01` എറിയുന്നു `NoMutualVersion`, legacy അനുവദിച്ചിരിക്കുമ്പോഴും. stub ഉപയോഗിക്കുന്നു. | പതിപ്പ് ക്രമീകരണം: "അല്ലെങ്കിൽ അനുയോജ്യമായ പതിപ്പൊന്നുമില്ലെങ്കിൽ ഉപയോക്താവിന് പിശക് കാണിക്കുക"; stdio: "ചെയ്യരുത് **തിരികെ** ലേക്ക് fallback ചെയ്യുക `initialize`" |
| `StdioCompatibilityTest.otherModernErrorsNeverFallBack` | `-32020` കൂടാതെ `-32021` എറിയുക `ModernPeer`. stub ഉപയോഗിക്കുന്നു. | "തിരിച്ചറിയപ്പെട്ട ആധുനിക JSON-RPC പിശക് ... ഒരു ആധുനിക server-നെ തിരിച്ചറിയിക്കുന്നു" ([പതിപ്പ് ക്രമീകരണം](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#backward-compatibility-with-initialization-based-versions)) |
| `StdioCompatibilityTest.unrecognizedLegacyRepliesFallBackWhenAllowed` | `-32601`, `-32602`, `-32000`, കൂടാതെ `{}` എല്ലാം fallback ചെയ്യുന്നത് `initialize` ലേക്കാണ് `2025-11-25` legacy അനുവദിച്ചിരിക്കുമ്പോൾ. trace `server/discover`, `initialize`, `notifications/initialized`, `tools/list`ആണ്; കൂടാതെ `requireModern()` അതിനെ ഇങ്ങനെ നിരസിക്കുന്നു `legacy`. | "Fallback **പാടില്ല** ഒരു പ്രത്യേക പിശക് കോഡിനെ മാത്രം ആശ്രയിച്ചിരിക്കാൻ" (stdio) |
| `StdioCompatibilityTest.silentPeerTimesOutThenFallsBackWhenAllowed` | 1-സെക്കൻഡ് probe timeout-നുള്ളിൽ മറുപടിയൊന്നും ലഭിച്ചില്ലെങ്കിൽ, അനുവദിച്ചിരിക്കുമ്പോൾ fallback ചെയ്യും. കർശനമായ client എറിയുന്നത് `DowngradeRefused` ("server-ിൽ നിന്ന് മറുപടിയില്ല;/1 സെക്കൻഡിനുള്ളിൽ കണ്ടെത്താൻ ശ്രമിക്കുക") എന്നതിന് പകരം. | "ന്യായമായ timeout-നുള്ളിൽ പ്രതികരിക്കുന്നില്ല: server legacy ആണ്" (stdio) |
| `StdioCompatibilityTest.deadPeerFailsWithinTheBound` | നിശ്ശബ്ദമോ garbage-ഓ ആയ peer എറിയുന്നത് `PeerUnavailable` fallback ചെയ്ത ശേഷവും 7 സെക്കൻഡിനുള്ളിൽ. trace മാറ്റമില്ലാതെ തുടരും `unproven`. | മികച്ച രീതി: ഓരോ കാത്തിരിപ്പിനും സമയപരിധി നിശ്ചയിക്കുക |
| `SilentDowngradeTest.clientRequiringModernFailsLoudlyOnOldPeer` | കർശനമായ client ഇതിനെതിരെ `legacy_peer` (`-32601` കൂടാതെ `-32000`) എറിയുന്നത് `DowngradeRefused` "server എന്ന സന്ദേശത്തോടെയാണ്/discover പരാജയപ്പെട്ടു: -32601 (Method not found)". peer ഒരു 2025-11-25 server ആയിരിക്കാം, പക്ഷേ ഈ client-ിന് 2026-07-28 ആവശ്യമാണ്; initialize ചെയ്യാൻ fallback ചെയ്യില്ല." പുറപ്പെട്ടത് `server/discover` മാത്രമാണ്. | legacy server-ിനെതിരായ modern client: "stdio-യിൽ client-ുകൾ **ചെയ്യേണ്ടതാണ്** അയയ്ക്കുക `server/discover` സ്ഥിരമായി പരാജയപ്പെടാൻ ആദ്യം; തുടർന്ന് client ഉപയോക്താവിന് നടപടിയെടുക്കാൻ സഹായിക്കുന്ന പിശക് കാണിക്കുന്നു" ([പതിപ്പ് ക്രമീകരണം](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#compatibility-matrix)) |
| `SilentDowngradeTest.sdkPinnedModeSkipsTheProbeSoTheTraceGuardCatchesIt` | probe ഇല്ലാത്ത ഒരു സാധാരണ modern client അയയ്ക്കുന്നത് `tools/call` ലേക്കാണ് `legacy_peer`. peer 2025 നിയമപ്രകാരം അത് പ്രവർത്തിപ്പിക്കുന്നു; പിശകില്ലാതെ SDK പ്രവചനവും തിരികെ നൽകുന്നു. ശ്രദ്ധിക്കുന്നത് `requireModern()` മാത്രമാണ്: "trace-ൽ തെളിയിക്കപ്പെടാത്തതായി കാണുന്നു: അഭ്യർത്ഥനകൾക്ക് മറുപടി ലഭിച്ചു, പക്ഷേ handshake-ഓ discovery-യോ വിജയിച്ചില്ല". | "probe ചെയ്യുന്നത് ഇപ്പോഴും **ശുപാർശ ചെയ്യപ്പെടുന്നു**: ചില legacy server-ുകൾ ... ഒരു കാലഘട്ടത്തിൽ മാത്രം അർത്ഥമുള്ള method കൈകാര്യം ചെയ്തേക്കാം (ഉദാഹരണത്തിന് `tools/call`) legacy semantics പ്രകാരം" (stdio) |
| `SilentDowngradeTest.legacyClientIsADeliberateChoice` | SDK-യുടെ legacy client അയയ്ക്കുന്നത് `initialize` കൂടാതെ `notifications/initialized` എന്നിവയാണ്; മറുപടിയായി ലഭിക്കുന്നത് `2025-11-25`ആണ്. ആ പാക്കേജ് തിരഞ്ഞെടുക്കുന്നതിലൂടെ മാത്രമേ 2025 ലഭിക്കൂ. `requireModern()` എന്നായാലും trace നിരസിക്കുന്നു `legacy`. | മികച്ച രീതി: downgrade തിരഞ്ഞെടുപ്പ് വ്യക്തമായി കാണിക്കുക |
| `SilentDowngradeTest.traceGuardRejectsMixedEras` | രണ്ടും `server/discover` ഉം `initialize` വിജയിച്ചതായി കാണിക്കുന്ന ഒരു trace തെളിയിക്കുന്നത് `conflict`ആണെന്നാണ്; കൂടാതെ `requireModern()` അത് നിരസിക്കുന്നു. | മികച്ച രീതി: ലാബിന്റെ trace guard |
| `PermissionTest.permissionErrorOnTheProbeNeverFallsBack` | `-32010` probe-ിൽ (`--guard-discover`) എറിയുന്നു `PermissionDenied`, legacy അനുവദിച്ചിരിക്കുമ്പോഴും. | സ്പെസിഫിക്കേഷന്റെ അക്ഷരാർഥത്തിൽ നിന്ന് ലാബ് മനഃപൂർവം വ്യതിചലിക്കുന്നത്; കാണുക: [എപ്പോൾ fallback ചെയ്യണമെന്ന് തീരുമാനിക്കുക](../../README.md#decide-when-to-fall-back) |
| `PermissionTest.permissionErrorOnACallFailsWithoutDowngrading` | token ഇല്ലെങ്കിൽ, കാലഘട്ടം modern ആയി തുടരും; കൂടാതെ `get_forecast` ഇത് `failed` "JSON-RPC പിശക് -32010: അനുമതി നിഷേധിച്ചു: സജ്ജമാക്കുക WEATHER_TOKEN". `requireModern()` എന്നിരിക്കെയും വിജയിക്കുന്നു. | മികച്ച രീതി: credentials ശരിയാക്കുക; ഒരിക്കലും downgrade ചെയ്യരുത് |
| `PermissionTest.http401And403NeverTriggerDowngrade` | probe-ിലെ HTTP 401, 403 എന്നിവ എറിയുന്നത് `PermissionDenied`ആണ്; പുറത്തുപോയത് `server/discover` മാത്രമാണ്. SDK-യുടെ `McpHttpStatusException` challenge-നെ `WWW-Authenticate` അതേപടി നിലനിർത്തുന്നു (`resource_metadata=` അല്ലെങ്കിൽ `insufficient_scope`). | മികച്ച രീതി: 401, 403 എന്നിവ വരുന്നത് [അധികാരപരിശോധനയിൽ](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)നിന്നാണ്; പതിപ്പ് ക്രമീകരണത്തിൽ നിന്നല്ല |
| `PermissionTest.httpEmpty400FallsBackOnlyWhenAllowed` | 400 എന്ന ശൂന്യമായ പ്രതികരണം കർശനമായ ക്ലയന്റിനെ പിശക് ഉയർത്താൻ ഇടയാക്കുന്നു `DowngradeRefused`. ലെഗസി ഉപയോഗിക്കാൻ അനുവദിച്ചാൽ, ലെഗസി HTTP ക്ലയന്റ് അതേ URL-ൽ പകരം ഉപയോഗിക്കപ്പെടുകയും `get_forecast` യാതൊരു ക്രെഡൻഷ്യലുകളും ഇല്ലാതെയും പ്രവർത്തിക്കുകയും ചെയ്യും. അതുകൊണ്ടാണ് ഈ പകരംവയ്ക്കൽ ഓപ്റ്റ്-ഇൻ ആയിരിക്കുന്നത്. | “ഓൺ `400 Bad Request`, ക്ലയന്റ് **ചെയ്യണം** പകരംവയ്ക്കുന്നതിന് മുമ്പ് പ്രതികരണ ബോഡി പരിശോധിക്കുക”; “ബോഡി ശൂന്യമാണെങ്കിൽ, അല്ലെങ്കിൽ തിരിച്ചറിയാവുന്ന ആധുനിക JSON-RPC പിശകല്ലെങ്കിൽ, ഇതിലേക്ക് പകരംവയ്ക്കുക `initialize`" ([Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#backward-compatibility)) |
| `OutputSchemaTest.structuredContentMatchesTheOutputSchema` | സാധുവാണ് `structuredContent` ആണ് `ok` രണ്ട് കാലഘട്ടങ്ങളിലും. | “സെർവറുകൾ **നിർബന്ധമായും** ഈ സ്കീമയോട് പൊരുത്തപ്പെടുന്ന ഘടനാപരമായ ഫലങ്ങൾ നൽകണം” ([ടൂളുകൾ](https://modelcontextprotocol.io/specification/2026-07-28/server/tools#output-schema)) |
| `OutputSchemaTest.structuredContentThatBreaksTheSchemaIsRejected` | ഇതിൽ `--bad-output`, ആധുനിക ക്ലയന്റ് തെറ്റായ ഉള്ളടക്കം പരിശോധിക്കാതെ തിരികെ നൽകുന്നു; അതിനാൽ `Exercise` അത് സാധൂകരിക്കുകയും ഈ സന്ദേശം നൽകുകയും ചെയ്യുന്നു `failed` (“അസാധുവായ ഘടനാപരമായ ഉള്ളടക്കം: ...”). ലെഗസി ക്ലയന്റ് തന്നെ അത് നിരസിക്കുന്നു (“ടൂൾ കോൾ ഫലത്തിന്റെ സാധൂകരണം പരാജയപ്പെട്ടു”). തെറ്റായ ഉള്ളടക്കം വയറിൽ ലഭ്യമാണ്, അതിനാൽ ടൂൾ പ്രവർത്തിച്ചു. | “ക്ലയന്റുകൾ **ചെയ്യണം** ഈ സ്കീമയുമായി താരതമ്യം ചെയ്ത് ഘടനാപരമായ ഫലങ്ങൾ സാധൂകരിക്കുക” (ടൂളുകൾ) |
| `UnsupportedFeatureTest.unsupportedFeatureIsReportedNotFailed` | രണ്ട് കാലഘട്ടങ്ങളിലും, `resources` യും `get_alerts` ടൂളും `unsupported`. കണക്റ്റ് ചെയ്തശേഷം അയയ്ക്കുന്ന ഏക അഭ്യർത്ഥന `tools/list`ആണ്; `resources/list` യോ `tools/call` യോ അയയ്ക്കപ്പെടുന്നില്ല. | പ്രായോഗിക നിർദേശം: പിന്തുണയില്ലാത്തതും പരാജയപ്പെട്ടതും വ്യത്യസ്ത പരിഹാരങ്ങൾ ആവശ്യപ്പെടുന്നു; കാണുക: [പിന്തുണയില്ലാത്തത് പരാജയപ്പെട്ടതല്ല](../../README.md#unsupported-isnt-failed) |
| `TraceTest.committedTracesProveOldAndNew` | ലഭ്യമായ ട്രാൻസ്ക്രിപ്റ്റുകളിൽ Java ട്രേസ് ഗാർഡ് Python ഗാർഡിനോട് യോജിക്കുന്നു; `../python/traces`: `before` ആണ് `legacy` ൽ `2025-11-25`, `after` വിജയിക്കുന്നു `requireModern()` ഒന്നുമില്ലാതെ `initialize`ഉം `fallback` ആണ് `legacy` ഒരു `-32601` പ്രോബ് മറുപടിക്ക് ശേഷം. | പ്രായോഗിക നിർദേശം: ഓരോ ഭാഷയും ഒരേ ട്രാൻസ്ക്രിപ്റ്റ് ഉപയോഗിച്ച് പരിശോധിക്കുക |
<!-- markdownlint-enable MD013 -->

## നിരീക്ഷിച്ച SDK പെരുമാറ്റം

2026-12-05-ന് Java SDK 2.2.0, JDK
25.0.5.1+2, Maven 3.9.11, Windows-ലെ Python 3.13.14 എന്നിവ ഉപയോഗിച്ച് നടത്തിയ ടെസ്റ്റ് റണ്ണുകളിൽ നിന്നുള്ളവയാണ് ഇവ.

- **സ്വയമേവ പകരംവയ്ക്കൽ ഇല്ല.** ആധുനിക ക്ലയന്റ് ഒരിക്കലും അയയ്ക്കുന്നില്ല `initialize`, കൂടാതെ
  അതിന്റെ പതിപ്പുകളുടെ പട്ടിക മാറ്റാനാവില്ല: `protocolVersions()` ബിൽഡർ രീതി
  പാക്കേജിനകത്ത് മാത്രമേ ലഭ്യമാകൂ (`McpClient.java` L165), കൂടാതെ പട്ടികയുടെ ഡീഫോൾട്ട് മൂല്യം
  `[2026-07-28]` (L91)ആണ്. ലെഗസി ക്ലയന്റ് എപ്പോഴും അയയ്ക്കുന്നു `initialize`. രണ്ട് കാലഘട്ടങ്ങളെയും
  പിന്തുണയ്ക്കാൻ, നിങ്ങളുടെ കോഡ് ക്ലയന്റ് തിരഞ്ഞെടുക്കുന്നു; അതുപോലെ `Negotiator` ചെയ്യുന്നു.
- **സ്വയമേവ പ്രോബ് ചെയ്യില്ല.** ആധുനിക ക്ലയന്റ് വിളിക്കുന്നത് `server/discover` നിങ്ങൾ വിളിക്കുമ്പോൾ മാത്രമാണ്
  വിളിക്കുന്നത് `discover()`. അതില്ലെങ്കിൽ, പഴയ പിയറിലേക്കുള്ള കോൾ വിജയിച്ചേക്കാം
  നിശ്ശബ്ദമായി; അത് `sdkPinnedModeSkipsTheProbeSoTheTraceGuardCatchesIt` കാണിക്കുന്നു.
- **ഇല്ലാത്തൊരു `resultType` ആയി കണക്കാക്കപ്പെടുന്നു `complete`.** 2025-ലെ മറുപടിയിൽ
  `resultType`ഇല്ല, ആധുനിക ക്ലയന്റ് അത് സ്വീകരിക്കുന്നു. ഈ
  [പാഠം 18-ലെ Java README](../../../18-multi-round-trip/solution/java/README.md#what-the-java-sdk-does-and-doesnt-do-here)
  അതേ വിടവ് വിവരിക്കുന്നു.
- **ഒരു `{}` മറുപടി ഇങ്ങനെ ഡീകോഡ് ചെയ്യപ്പെടുന്നു: `DiscoverResult`.** SDK ഡീഫോൾട്ട് മൂല്യങ്ങൾ പൂരിപ്പിക്കുകയും
  മുന്നറിയിപ്പ് ലോഗ് ചെയ്യുകയും ചെയ്യുന്നു. `Negotiator` അസംസ്കൃത മറുപടിയിൽ ഇത് പരിശോധിക്കുന്നു:
  `supportedVersions`, അതിനാൽ `{}` ലെഗസി ആയി കണക്കാക്കപ്പെടുന്നു.
- **ആധുനിക ക്ലയന്റ് പരിശോധിക്കുന്നില്ല `outputSchema`.** `Exercise` സാധൂകരിക്കുന്നു
  `structuredContent` SDK-യുടെ സ്വന്തം `JsonSchemaValidator`
  (`McpJsonDefaults.getSchemaValidator()`).
- **ലെഗസി ക്ലയന്റ് പരിശോധിക്കുന്നു `outputSchema`** നിങ്ങൾ ഇത് ഓൺ ആക്കുമ്പോൾ
  `enableCallToolSchemaCaching(true)`. തുടർന്ന് അത് ഈ പിശക് ഉയർത്തുന്നു
  `IllegalArgumentException` (“ടൂൾ കോൾ ഫലത്തിന്റെ സാധൂകരണം പരാജയപ്പെട്ടു”).
  കാഷിംഗ് ഓൺ ആണെങ്കിൽ, ഇത് ഇതും അയയ്ക്കുന്നു `tools/list` അകത്ത് `initialize()`, അതുകൊണ്ടാണ്
  പകരംവയ്ക്കൽ ട്രേസ് ഇതോടെ അവസാനിക്കുന്നത് `tools/list`.
- **`-32022` ഒരിക്കൽ വീണ്ടും ശ്രമിക്കുന്നു** ക്ലയന്റിന്റെ പതിപ്പുകളിൽ ആദ്യത്തേതിനൊപ്പം, അതിൽ
  പിശകിന്റെ `supported` പട്ടിക ഉൾപ്പെടുന്നു. അല്ലെങ്കിൽ ക്ലയന്റ് ഈ പിശക് ഉയർത്തുന്നു
  `McpException`. `-32021` ഇങ്ങനെ ലഭിക്കുന്നു `McpMissingClientCapabilityException`,
  ന്റെ ഒരു ഉപവർഗമായി `McpException`.
- **HTTP പിശകുകളുടെ വിശദാംശങ്ങൾ നിലനിൽക്കും.** `McpHttpStatusException` ഇതിലുണ്ട്
  `statusCode()`, `headers()`, കൂടാതെ `body()`, അതിനാൽ നിങ്ങൾക്ക്
  `WWW-Authenticate` ചലഞ്ച് വായിച്ച് പ്രാമാണീകരണ പ്രവാഹം ആരംഭിക്കാം.
- **JSON-RPC അല്ലാത്ത വരികൾ ആധുനിക stdio ട്രാൻസ്പോർട്ട് ഒഴിവാക്കുന്നു**, അതുകൊണ്ട്
  തകരാറുള്ള പിയർ നിശ്ശബ്ദമായ പിയറിനെപ്പോലെ തോന്നുന്നു: പ്രോബ് ഇതോടെ അവസാനിക്കുന്നു
  `McpTimeoutException`.
- **stdio പകരംവയ്ക്കൽ പിയറിനെ വീണ്ടും ആരംഭിക്കുന്നു.** രണ്ട് ക്ലയന്റുകളും ഒരേ
  ട്രാൻസ്പോർട്ട് പങ്കിടുന്നില്ല; അതിനാൽ ലെഗസി ക്ലയന്റ് പുതിയ പ്രോസസ് ആരംഭിക്കുന്നു. HTTP-യിൽ അത്
  അതേ URL വീണ്ടും ഉപയോഗിക്കുന്നു.

## പ്രതീക്ഷിച്ച പിന്തുണയില്ലായ്മകൾ

Java SDK 2.2.0 നൽകാത്ത കാര്യങ്ങളാണിവ. ടെസ്റ്റുകൾ ഇവയെ
പരാജയങ്ങളായി കാണാതെ പ്രതീക്ഷിച്ചതായി കണക്കാക്കുന്നു:

- **രണ്ട് കാലഘട്ടങ്ങൾക്കുമായുള്ള സ്വയമേവ പ്രവർത്തിക്കുന്ന മോഡ്.** Python-ന്റെ `mode="auto"` യും TypeScript-ന്റെ
  `versionNegotiation: { mode: 'auto' }` നും Java-യിൽ തുല്യമായ സൗകര്യമില്ല;
  തെളിവ് ലഭിക്കുന്നത് [നിരീക്ഷിച്ച SDK പെരുമാറ്റം](#observed-sdk-behavior)ൽ നിന്നാണ്. അതിനാൽ
  Python-ന്റെ `test_sdk_auto_mode_downgrades_on_a_bare_401` ന് Java-യിൽ
  തുല്യമായ സൗകര്യമില്ല: താഴ്ന്ന പ്രോട്ടോക്കോളിലേക്ക് മാറുന്ന സ്വയമേവ മോഡ് ഇല്ല.
- **ആധുനിക ക്ലയന്റിൽ പ്രോട്ടോക്കോൾ പതിപ്പ് തിരഞ്ഞെടുക്കൽ.**
- **ആധുനിക ക്ലയന്റിൽ ഔട്ട്പുട്ട് സ്കീമ സാധൂകരണം.** `Exercise` അത് ചെയ്യുന്നു.
- **ഇല്ലാത്തൊരു `resultType`.** ഡീകോഡ് ചെയ്ത ഫലം പറയുന്നില്ല
  ഫീൽഡ് ഇല്ലായിരുന്നോ എന്ന്; അതിനാൽ ട്രേസ് ഗാർഡ് മാത്രമാണ് പരിശോധന.
- **ടാസ്‌കുകൾ ഉൾപ്പെടെയുള്ള വിപുലീകരണങ്ങൾ.** കാണുക
  [കാർഡ്](../../cards/java.md#tier-and-extensions).

## LangChain4j അല്ല, ഔദ്യോഗിക SDK

ഇത് ഉപയോഗിക്കുന്നത് `io.modelcontextprotocol.sdk:mcp`ഔദ്യോഗിക Java SDK ആയ
യുടെ [SDK പട്ടിക](https://modelcontextprotocol.io/docs/sdk)ലാണ്. LangChain4j
ഔദ്യോഗിക MCP SDK അല്ല; LangChain4j ഉദാഹരണം 2026-07-28-ലെ അനുസൃതത തെളിയിക്കുന്നുമില്ല.
Spring AI 2.1.0 ഔദ്യോഗിക SDK-യെ അടിസ്ഥാനമാക്കിയുള്ളതാണ്, എന്നാൽ നിങ്ങൾ
സജ്ജമാക്കുന്നില്ലെങ്കിൽ ഇത് ലെഗസി പ്രോട്ടോക്കോളിൽ തന്നെ തുടരുന്നു `protocol: MODERN`; കാണുക
[കാർഡ്](../../cards/java.md#choose-the-library).

## സ്ഥിരീകരിച്ചിട്ടില്ല

- **സാമ്പിൾ CI.** ഫോൾഡർ രജിസ്റ്റർ ചെയ്തിരിക്കുന്നത് `.github/samples.json`ലാണ്, കൂടാതെ
  `python .github/scripts/samples_ci.py --run` പ്രാദേശികമായി വിജയിച്ചു (19 ടെസ്റ്റുകൾ).
  ഇത് ഇതുവരെ GitHub Actions-ൽ പ്രവർത്തിപ്പിച്ചിട്ടില്ല. പിയറുകൾ ആരംഭിക്കാൻ Maven ജോബിന്
  റണ്ണറിൽ Python ആവശ്യമാണ്.
- **macOS, Linux.** Windows-ൽ മാത്രമാണ് പ്രവർത്തിപ്പിച്ചത്. പിയറുകളും സമയപരിധികളും
  OS-നെ ആശ്രയിക്കുന്നില്ല, പക്ഷേ ലോഗ് വരികൾ വ്യത്യാസപ്പെടാം.
- **Spring AI `protocol: MODERN`.** ഈ സ്യൂട്ട് SDK നേരിട്ട് ഉപയോഗിക്കുന്നു.
- **`-32022`, `-32020`, കൂടാതെ `-32021` യഥാർത്ഥ പിയറിൽ നിന്ന്.** അവ അയയ്ക്കുന്ന ഫ്രോസൺ പിയർ ഒന്നുമില്ല
  ; അതിനാൽ ഈ ടെസ്റ്റുകൾ സ്റ്റബ് ട്രാൻസ്പോർട്ട് ഉപയോഗിക്കുന്നു.
- **HTTP 5xx, 405, 3xx, HTTP സമയപരിധി അതിക്രമങ്ങൾ.** `Negotiator` അവയെ ഒരു
  സേവനതടസ്സമായി (`PeerUnavailable`)കണക്കാക്കുന്നു, എന്നാൽ ഫ്രോസൺ പിയർ ഒന്നും അവ അയയ്ക്കുന്നില്ല; അതിനാൽ ഒരു ടെസ്റ്റും
  അവ ഉൾക്കൊള്ളുന്നില്ല.
- **ട്രേസിലെ തകരാറുള്ള വരി.** ആധുനിക stdio ട്രാൻസ്പോർട്ട് അത് ഒഴിവാക്കുന്നു
  അത് `RecordingTransport` കാണുന്നതിന് മുമ്പ്; അതിനാൽ ട്രേസിൽ അത് കാണിക്കാനാവില്ല.
- **`modern_peer.py`.** ഇതിന് Python SDK ആവശ്യമാണ്. ഈ സ്യൂട്ട്
  സ്റ്റാൻഡേർഡ് ലൈബ്രറിയിലെ `auth_error_peer.py` ടോക്കൺ ആധുനിക പിയറായി ഉപയോഗിക്കുന്നു; അതിനാൽ
  Python-നായി ഒന്നും ഇൻസ്റ്റാൾ ചെയ്യേണ്ടതില്ല.
- **Python-ന്റെ മറ്റ് പരിശോധനകൾ.** `RegistrationTests` ഒരു Python സെർവറിന്റെ
  `x-mcp-header` രജിസ്ട്രേഷൻ പരിശോധിക്കുകയും
  `test_fresh_captures_match_the_committed_traces` ട്രാൻസ്ക്രിപ്റ്റുകൾ വീണ്ടും രേഖപ്പെടുത്തുകയും ചെയ്യുന്നു
  Python SDK ഉപയോഗിച്ച്. ഈ സ്യൂട്ട് ക്ലയന്റ്-മാത്രമാണ്; ഇവ രണ്ടും ഇതിലില്ല.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**അറിയിപ്പ്**:
ഈ രേഖ AI പരിഭാഷാ സേവനം [Co-op Translator](https://github.com/Azure/co-op-translator) ഉപയോഗിച്ച് പരിഭാഷപ്പെടുത്തിയതാണ്. ഞങ്ങൾ കൃത്യതയ്ക്കായി ശ്രമിക്കുന്നുവെങ്കിലും, ഓട്ടോമേറ്റഡ് പരിഭാഷകളിൽ പിഴവുകൾ അല്ലെങ്കിൽ തെറ്റായ വിവരങ്ങൾ ഉണ്ടാകാൻ സാധ്യതയുണ്ട്. അതിന്റെ സ്വാഭാവിക ഭാഷയിലുള്ള അസൽ രേഖയാണ് പ്രാമാണികമായ ഉറവിടമായി പരിഗണിക്കേണ്ടത്. നിർണായകമായ വിവരങ്ങൾക്ക്, പ്രൊഫഷണൽ മനുഷ്യ പരിഭാഷ ശുപാർശ ചെയ്യുന്നു. ഈ പരിഭാഷ ഉപയോഗിച്ച് ഉണ്ടാകുന്ന തെറ്റിദ്ധാരണകൾ അല്ലെങ്കിൽ തെറ്റായ വ്യാഖ്യാനങ്ങൾക്കായി ഞങ്ങൾ ഉത്തരവാദികളല്ല.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->