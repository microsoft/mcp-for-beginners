# Java ഉപയോഗിച്ചുള്ള സ്റ്റേറ്റ്ലെസ് കോർ

> ഈ പാഠം ലക്ഷ്യമിടുന്നത് [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

കണ്ടെത്തൽ, ഓരോ അഭ്യർത്ഥനയിലുമുള്ള മെറ്റാഡാറ്റ, വ്യക്തമായ ഹാൻഡിലുകൾ, കൂടാതെ ഒന്നിലധികം replica-കളിലുടനീളമുള്ള
ഔദ്യോഗിക MCP Java SDK ഉപയോഗിച്ചുള്ള അംഗീകാരം. വായിക്കുക
[പാഠവും ലോക്കൽ-മാത്രം ഐഡന്റിറ്റി മുന്നറിയിപ്പും](../../README.md) HTTP പ്രവർത്തിപ്പിക്കുന്നതിന് മുമ്പ്
മോഡ്.

ഈ പോർട്ട് SDK-യുടെ ആധുനിക API മാത്രം ഉപയോഗിക്കുന്നു, `io.modelcontextprotocol.modern`. ഇത്
പഴയ `io.modelcontextprotocol.server` അല്ലെങ്കിൽ
`io.modelcontextprotocol.client` പാക്കേജുകളോ Spring-ഓ ഉപയോഗിക്കുന്നില്ല. ഇത് Python,
TypeScript, C# പരിഹാരങ്ങളോട് സമാനമായി പ്രവർത്തിക്കുകയും ഭാഷാനിരപേക്ഷമായ അതേ പരിശോധനകൾ വിജയിക്കുകയും ചെയ്യുന്നു.

## മുൻവ്യവസ്ഥകളും സജ്ജീകരണവും

സ്റ്റാൻഡേർഡ് ലൈബ്രറി ടെസ്റ്റ് റണ്ണറുകൾക്കായി Eclipse Temurin JDK 25.0.5.1+2, Apache Maven 3.9.x, Python 3.13.17 എന്നിവ ഉപയോഗിക്കുക.
ഈ ഡയറക്ടറിയിൽ:

```powershell
mvn -B -ntp clean verify
```

ഇത് കംപൈൽ ചെയ്യുന്നത് `--release 25`, മൂന്ന് JUnit ടെസ്റ്റുകൾ പ്രവർത്തിപ്പിക്കുകയും രണ്ട്
പ്രവർത്തിപ്പിക്കാവുന്ന JAR-കൾ നിർമ്മിക്കുകയും ചെയ്യുന്നു: `target\server.jar` കൂടാതെ `target\client.jar`. കംപൈലേഷൻ
മുന്നറിയിപ്പുകളെ പിശകുകളായി കണക്കാക്കുന്നു.

പിനുകൾ ഇവയാണ്:

- `io.modelcontextprotocol.sdk:mcp` 2.2.0 (`mcp-core` കൂടാതെ Jackson 3 JSON
  മാപ്പർ).
- `tomcat-embed-core` 11.0.29, SDK പ്രവർത്തിപ്പിക്കുന്ന servlet കണ്ടെയ്നർ
  `HttpServletMcpTransport`.
- `slf4j-simple` 2.0.20, ഇത് STDIO വൃത്തിയായി നിലനിർത്താൻ stderr-ലേക്ക് ലോഗ് ചെയ്യുന്നു.
- JUnit 6.1.3.

SDK തന്നെ കൊണ്ടുവരുന്നത് `reactor-core` 3.9.0-RC1 ആണ്; ഇതാണ് പതിപ്പ്
`mcp-core` 2.2.0 പ്രഖ്യാപിക്കുന്നത്. ഈ ഉദാഹരണം ഇത് override ചെയ്യുന്നില്ല.

സോഴ്‌സ് ഫയലുകൾ ഇവിടെയാണ് `src\main\java\com\microsoft\mcp\sample\stateless\`:

- `BasketTools.java` രണ്ട് ടൂളുകളും പങ്കിടുന്ന basket store-ഉം ഇതിലുണ്ട്:
  കോളറുമായി ബന്ധിപ്പിച്ച സെർവർ നൽകിയ ഹാൻഡിലുകൾ, 300-സെക്കൻഡ് കാലാവധി, കൂടാതെ
  പരമാവധി 100 ബാസ്കറ്റുകൾ.
- `StatelessServer.java` ഒരു SDK `McpServer` STDIO-യിൽ പ്രവർത്തിപ്പിക്കുന്നു, അല്ലെങ്കിൽ `--http`
  ഗേറ്റ്‌വേയ്ക്കു പിന്നിൽ രണ്ട് Tomcat replica-കൾ പ്രവർത്തിപ്പിക്കുന്നു.
- `LocalBoundary.java` Origin, Host, കൂടാതെ
  അധ്യാപന ടോക്കൺ പരിശോധനകളുള്ള servlet filter ആണ്. ഇത് transport വഴി caller-നെ SDK-ക്ക് കൈമാറുന്നു
  context.
- `Gateway.java` round-robin HTTP gateway ആണ്; ഇത് ഒരു `X-Replica` header
  ഓരോ പ്രതികരണത്തിലും ചേർക്കുന്നു.
- `StatelessClient.java` SDK client ആണ്: കണ്ടെത്തൽ, പിന്തുണയില്ലാത്ത പതിപ്പ്
  പരിശോധന, cache സൂചനകൾ, കൂടാതെ മറ്റൊരു replica-യിലും തുടർന്നുപയോഗിക്കാവുന്ന handle.

## പ്രവർത്തിപ്പിക്കുക

```powershell
java -jar target\client.jar
```

ക്ലയന്റ് ആരംഭിക്കുന്നത് `target\server.jar` STDIO വഴി, കൂടാതെ ഇത് പ്രിന്റ് ചെയ്യുന്നു:

```text
Discovered 2026-07-28: complete
Unsupported version rejected: -32022
Cache hints: ttlMs=0, cacheScope=private
Created on stdio; continued on stdio
Documents: guide
```

ക്ലയന്റ് revision pin ചെയ്യുകയും യഥാർത്ഥ discovery നടത്തുകയും ചെയ്യുന്നു; പഴയ
fallback ഇല്ല.

HTTP-ക്കായി, ഈ സെർവർ പ്രവർത്തിച്ചുകൊണ്ടിരിക്കട്ടെ:

```powershell
java -jar target\server.jar --http
```

ഇത് പ്രിന്റ് ചെയ്യുന്നത് `{"url":"http://127.0.0.1:8017/mcp"}`. തിരഞ്ഞെടുക്കാൻ ഉപയോഗിക്കുക `--port 0` ഒരു
ലഭ്യമായ പോർട്ട്. മറ്റൊരു ടെർമിനലിൽ:

```powershell
java -jar target\client.jar --url http://127.0.0.1:8017/mcp
```

പ്രതീക്ഷിക്കുക `Created on A; continued on B` (അല്ലെങ്കിൽ `B` തുടർന്ന് `A`) കൂടാതെ
`Documents: guide`. Ctrl+C ഉപയോഗിച്ച് സെർവർ നിർത്തുക.

## പരിശോധിക്കുക

```powershell
mvn -B -ntp clean verify
python -W error ..\..\test_protocol.py -- java -jar target\server.jar
python -W error ..\..\test_transcript.py -- java -jar target\server.jar
$inspector = "@modelcontextprotocol/inspector@2.18.0"
npx --yes $inspector --cli --protocol-era modern --transport stdio `
  --method tools/list java -jar target\server.jar
npx --yes $inspector --cli --protocol-era modern --transport stdio `
  --method tools/call --tool-name create_basket java -jar target\server.jar
```

പ്രതീക്ഷിക്കുക:

- **Maven:** `Tests run: 3, Failures: 0, Errors: 0, Skipped: 0`.
- **പ്രോട്ടോക്കോൾ പരിശോധന:** അഞ്ച് ടെസ്റ്റുകൾ വിജയിച്ചു.
- **ട്രാൻസ്ക്രിപ്റ്റ് പരിശോധന:** പങ്കിട്ട wire transcript-ന്റെ ഒമ്പത് ഘട്ടങ്ങളും replay ചെയ്യുന്ന ഒരു വിജയകരമായ ടെസ്റ്റ്
  ആണ്.
- **ഇൻസ്പെക്ടർ:** ക്രമത്തിൽ പട്ടികപ്പെടുത്തിയ രണ്ട് ടൂളുകൾ: `create_basket` തുടർന്ന്
  `add_document`.

പരിശോധനകൾ സ്വന്തം സെർവറുകൾ ആരംഭിക്കുകയും നിർത്തുകയും ചെയ്യുന്നു. API ഉറവിടവും തെളിവുകളുടെ
പരിധികളും ഇവിടെയുണ്ട് [പാഠം](../../README.md#inspector-and-source-provenance).

## ഇവിടെ Java SDK ചെയ്യുന്നതും ചെയ്യാത്തതും

SDK പ്രോട്ടോക്കോൾ കോർ കൈകാര്യം ചെയ്യുന്നു. ഈ ഉദാഹരണം ഇതിന് ആശ്രയിക്കുന്നത്:

- `server/discover` കൂടാതെ ഓരോ അഭ്യർത്ഥനയിലുമുള്ള `_meta` envelope. ഇത് ഇല്ലാത്ത അഭ്യർത്ഥന
  `_meta` Invalid Params ലഭിക്കുന്നു (`-32602`). പിന്തുണയില്ലാത്ത പതിപ്പിന് ലഭിക്കുന്നത്
  `-32022`, പിന്തുണയ്ക്കുന്ന പതിപ്പുകൾ പട്ടികപ്പെടുത്തിയിരിക്കുന്നത് `data.supported`.
- കാഷെ സൂചനകൾ. `ToolsFeature.ofSync` സ്ഥിരമായി `tools/list` ആകുന്നത് `ttlMs=0` കൂടാതെ
  `cacheScope=private`. repository ടൂളുകൾ നിശ്ചിത ക്രമത്തിൽ മടക്കിനൽകുന്നു.
- പരിശോധിക്കുന്നത് `Mcp-Method` കൂടാതെ `Mcp-Name` headers-ഉം body-യുമായി പൊരുത്തപ്പെടുന്നുണ്ടോ എന്നാണ്; ഒരു
  `-32020` പൊരുത്തക്കേടുണ്ടായാൽ.
- ഓരോ ടൂളിന്റെയും input
  ഉം output schema-കളും അനുസരിച്ച് ടൂൾ ആർഗ്യുമെന്റുകളും ഘടനാപരമായ ഫലങ്ങളും സാധൂകരിക്കുന്നു.
- വഴിയുള്ള Host-header പരിശോധനകൾ `DefaultServerTransportSecurityValidator`.
- HTTP-യിൽ session header ഇല്ല. ഓരോ അഭ്യർത്ഥനയും സ്വതന്ത്രമായി കൈകാര്യം ചെയ്യപ്പെടുന്നതിനാൽ
  ഗേറ്റ്‌വേയ്ക്ക് അത് ഏതെങ്കിലും replica-യിലേക്ക് അയയ്ക്കാം.

ഉദാഹരണം ചില കാര്യങ്ങൾ സ്വയം ചേർക്കുന്നു; ചില ഭാഗങ്ങൾ നടപ്പാക്കിയിട്ടില്ല:

- **Origin സാധൂകരണം.** പാഠം സ്വീകരിക്കുന്നത് `http` Origins മാത്രം
  `localhost` അല്ലെങ്കിൽ `127.0.0.1`; ശൂന്യവും loopback അല്ലാത്തതുമായ origin-കൾക്ക് 403 ലഭിക്കും.
- **Caller ഐഡന്റിറ്റി.** bearer-token-to-caller mapping ഉദാഹരണ കോഡാണ്, കൂടാതെ
  രേഖപ്പെടുത്തിയിരിക്കുന്ന രണ്ട് ലോക്കൽ അധ്യാപന ടോക്കണുകൾ മാത്രം സ്വീകരിക്കുന്നു. caller-നെ tools-ലേക്ക് കൈമാറാനുള്ള
  `contextExtractor` hook SDK നൽകുന്നു. STDIO-യിൽ
  headers ഇല്ലാത്തതിനാൽ caller `local-process`.
- **പിന്തുണയില്ലാത്ത പതിപ്പ് പരിശോധന.** SDK client എല്ലായ്പ്പോഴും സ്വന്തം protocol
  version അയയ്ക്കുന്നു. ക്ലയന്റ് `1900-01-01` request envelope കൈകൊണ്ട് നിർമ്മിക്കുകയും
  SDK transport-ന്റെ `exchange` method വഴി അയയ്ക്കുകയും ചെയ്യുന്നു.
- **Replica-കളും ഗേറ്റ്‌വേയും.** രണ്ട് replica-കളും ഒരേ JVM-ൽ പ്രവർത്തിക്കുകയും basket
  store-വും, ഒന്നിലധികം round-trip-കളിലെ അഭ്യർത്ഥനാ നില സംരക്ഷിക്കുന്ന key-യും പങ്കിടുന്നു. വേർതിരിച്ച
  പ്രോസസ്സുകളുടെ ഒരു fleet-ന് ഡാറ്റാബേസും ക്രമീകരിച്ച പങ്കിട്ട key-യും വേണം. ഗേറ്റ്‌വേ
  SDK-യുടെ ഭാഗമല്ല, ഉദാഹരണ കോഡാണ്.
- **പരിശോധിക്കാത്തത്.** ഒന്നിലധികം round-trip അഭ്യർത്ഥനകൾ (`input_required`),
  `subscriptions/listen`, കൂടാതെ resources SDK പിന്തുണയ്ക്കുന്നുണ്ടെങ്കിലും ഉപയോഗിക്കുന്നില്ല
  ഈ പാഠത്തിൽ, അതിനാൽ പരിശോധനകൾ അവയെ പരിശോധിക്കുന്നില്ല.
- **പിന്തുണയില്ല.** Tasks വിപുലീകരണം Java SDK 2.2.0 പിന്തുണയ്ക്കുന്നില്ല
  ([സെർവർ](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/docs/server-modern.md#not-yet-supported),
  [ക്ലയന്റ്](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/docs/client-modern.md#not-yet-supported)).
  ഈ ഉദാഹരണം വിപുലീകരണ പിന്തുണയുണ്ടെന്ന് അവകാശപ്പെടുന്നില്ല.
- **API സ്ഥിരത.** ആധുനിക API 3.0 വരെയുള്ള മൈനർ റിലീസുകളിൽ മാറാം.
- **താൽക്കാലിക ഡയറക്ടറികൾ.** Tomcat ശൂന്യമായ താൽക്കാലിക ഡയറക്ടറികൾ സൃഷ്ടിക്കുന്നു
  `%TEMP%\mcp-for-beginners-17-java`. ഒരു റൺ കഴിഞ്ഞ് അവ ഇല്ലാതാക്കാം.

## മൈഗ്രേഷൻ വ്യത്യാസം

2025-11-25 revision-നായി എഴുതിയ Java സെർവറിൽ നിന്നുള്ള മാറ്റങ്ങളാണിവ.
ഉറവിടങ്ങൾ:
[Java SDK 2.2.0 റിലീസ് കുറിപ്പുകൾ](https://github.com/modelcontextprotocol/java-sdk/releases/tag/v2.2.0),
[CHANGELOG](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/CHANGELOG.md),
[MCP സെർവർ (2026-07-28)](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/docs/server-modern.md),
[MCP ക്ലയന്റ് (2026-07-28)](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/docs/client-modern.md),
കൂടാതെ [സ്പെസിഫിക്കേഷൻ changelog](https://modelcontextprotocol.io/specification/2026-07-28/changelog).
2.x നിരയിലെ API മാറ്റങ്ങൾക്കായി, കാണുക
[MIGRATION-2.0.md](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/MIGRATION-2.0.md).

- **API തിരഞ്ഞെടുക്കൽ.** 2025-11-25 കാലഘട്ടത്തിലെ സെർവർ പഴയ
  `io.modelcontextprotocol.server.McpServer`ഉപയോഗിക്കുന്നു. ഈ സെർവർ ഉപയോഗിക്കുന്നത്
  `io.modelcontextprotocol.modern.server.McpServer`ആണ്. പ്രോട്ടോക്കോൾ തിരഞ്ഞെടുക്കുന്നത്
  പാക്കേജ് തിരഞ്ഞെടുക്കുന്നതിലൂടെയാണ്; ഒന്നും സ്വയമേവ മാറുന്നില്ല.
- **ഹാൻഡ്‌ഷേക്ക്.** ഈ `initialize` കൂടാതെ `notifications/initialized` കൈമാറ്റം
  ഇല്ലാതാക്കി. ആധുനിക സെർവർ നിരസിക്കുന്നത് `initialize` പിന്തുണയില്ലാത്ത പതിപ്പ്
  പിശകാണ്. ക്ലയന്റുകൾ വിളിക്കുന്നത് `server/discover`അല്ലെങ്കിൽ നേരിട്ട് അഭ്യർത്ഥന അയയ്ക്കുന്നു.
- **സവിശേഷതകളും പതിപ്പും.** ഇവ ഓരോ കണക്ഷനിലും ഒരിക്കൽ ചർച്ച ചെയ്തിരുന്നു. ഇപ്പോൾ
  ഓരോ അഭ്യർത്ഥനയിലും അവ ഉൾപ്പെടുന്നു `_meta`
  (`io.modelcontextprotocol/protocolVersion`, `clientCapabilities`, കൂടാതെ
  `clientInfo`).
- **സെഷനുകൾ.** ഇനി `Mcp-Session-Id` header-ഉം ഓരോ സെഷനുമുള്ള state-ഉം ഇല്ല.
  സെർവർ session header അയയ്ക്കുന്നില്ല. നില സെർവർ നൽകിയ ഹാൻഡിലുകളിൽ സൂക്ഷിക്കുന്നു
  caller-നോട് ബന്ധിപ്പിച്ച്.
- **HTTP headers.** ക്ലയന്റുകൾ അയയ്ക്കുന്നത് `Mcp-Method` കൂടാതെ `Mcp-Name`ആണ്; സെർവർ
  അവ body-യുമായി പൊരുത്തപ്പെടുന്നുണ്ടോ പരിശോധിക്കുന്നു.
- **കാറ്റലോഗുകൾ.** സെർവറിൽ രജിസ്റ്റർ ചെയ്ത സ്പെസിഫിക്കേഷനുകൾക്ക് പകരം
  നിങ്ങൾ നടപ്പാക്കുന്ന repositories വരുന്നു, ഉദാഹരണത്തിന് `McpSyncToolRepository`cache
  സൂചനകളോടെ.
- **സെർവറിൽ നിന്ന് ക്ലയന്റിലേക്കുള്ള അഭ്യർത്ഥനകൾ.** sampling, elicitation, roots, ping എന്നിവയ്ക്ക് പകരം
  ഫലങ്ങൾ വരുന്നു. Roots, sampling, logging എന്നിവ `input_required` ഇപ്പോൾ
  ഒഴിവാക്കാൻ നിർദേശിച്ചവയാണ്.

പഴയ stateless ഓപ്ഷൻ (`McpStatelessSyncServer` ഉപയോഗിക്കുന്ന
`HttpServletStatelessServerTransport`) 2026-07-28 പ്രോട്ടോക്കോൾ അല്ല. അത് ഇപ്പോഴും
2025-11-25-ഉം അതിനു മുമ്പുള്ള revision-കളും സംസാരിക്കുന്നു. ആധുനിക
പാക്കേജ് നിലനിൽക്കുന്നത് "ഈ 'ആധുനിക, stateless' പ്രോട്ടോക്കോളിനെ
'പഴയ, stateless' implementation-ൽ നിന്ന് വേർതിരിക്കാനാണ്" എന്ന് 2.2.0 റിലീസ് കുറിപ്പുകൾ പറയുന്നു. Spring AI 2.1.0 ഉപയോഗിക്കുന്നുവെങ്കിൽ,
`MODERN` മോഡ് വ്യക്തമായി തിരഞ്ഞെടുക്കുക; പഴയ ഡിഫോൾട്ട് ഒരു സെർവറിനെ 2026-07-28 പ്രോട്ടോക്കോളിനോട് പൊരുത്തപ്പെടുന്നതാക്കുന്നില്ല.
2026-07-28.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**അറിയിപ്പ്**:
ഈ രേഖ AI പരിഭാഷാ സേവനം [Co-op Translator](https://github.com/Azure/co-op-translator) ഉപയോഗിച്ച് പരിഭാഷപ്പെടുത്തിയതാണ്. ഞങ്ങൾ കൃത്യതയ്ക്കായി ശ്രമിക്കുന്നുവെങ്കിലും, ഓട്ടോമേറ്റഡ് പരിഭാഷകളിൽ പിഴവുകൾ അല്ലെങ്കിൽ തെറ്റായ വിവരങ്ങൾ ഉണ്ടാകാൻ സാധ്യതയുണ്ട്. അതിന്റെ സ്വാഭാവിക ഭാഷയിലുള്ള അസൽ രേഖയാണ് പ്രാമാണികമായ ഉറവിടമായി പരിഗണിക്കേണ്ടത്. നിർണായകമായ വിവരങ്ങൾക്ക്, പ്രൊഫഷണൽ മനുഷ്യ പരിഭാഷ ശുപാർശ ചെയ്യുന്നു. ഈ പരിഭാഷ ഉപയോഗിച്ച് ഉണ്ടാകുന്ന തെറ്റിദ്ധാരണകൾ അല്ലെങ്കിൽ തെറ്റായ വ്യാഖ്യാനങ്ങൾക്കായി ഞങ്ങൾ ഉത്തരവാദികളല്ല.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->