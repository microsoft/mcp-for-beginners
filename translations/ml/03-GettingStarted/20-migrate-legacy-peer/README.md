# നവംബർ കാലത്തെ ഒരു പിയറിലേക്ക് മൈഗ്രേറ്റ് ചെയ്ത് ഏത് പ്രോട്ടോക്കോൾ പ്രവർത്തിച്ചെന്ന് തെളിയിക്കുക

> ഈ പാഠം ലക്ഷ്യമിടുന്നത് [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

ഒരു SDK അപ്‌ഗ്രേഡ് ചെയ്യുന്നത് നിങ്ങളുടെ കണക്ഷൻ ഏത് പ്രോട്ടോക്കോൾ ഉപയോഗിക്കുന്നു എന്ന് വ്യക്തമാക്കുന്നില്ല. ഒരു
2026-07-28-നായി നിർമ്മിച്ച ക്ലയന്റ് ഇപ്പോഴും പഴയ
സെർവറുമായി 2025-11-25 സംസാരിച്ചേക്കാം; ഒന്നും പരാജയപ്പെടുകയുമില്ല. ഈ ലാബിൽ, നിങ്ങൾ പഴയതും പുതിയതുമായ പിയറുകൾ പരിശോധിക്കുകയും അനുവദിച്ചിട്ടുള്ളപ്പോൾ മാത്രം
നവംബർ പതിപ്പിലേക്ക് മടങ്ങുകയും, ഏത് പതിപ്പാണ് പ്രവർത്തിച്ചതെന്ന് തെളിയിക്കുന്ന ഒരു വയർ ട്രേസ്
രേഖപ്പെടുത്തുകയും ചെയ്യുന്നു.

ഇതിനെ ഒരു ഫോൺ സംഭാഷണമായി കരുതുക: ആദ്യം, “നിങ്ങൾക്ക് പുതിയ
ഭാഷാഭേദം അറിയാമോ?” എന്ന് ചോദിക്കുന്നു. അവർ അതിൽ മറുപടി പറഞ്ഞാൽ, സംഭാഷണം തുടരാം. “അറിയാം, പക്ഷേ ഈ
പതിപ്പുകൾ മാത്രം,” എന്നാണ് അവർ പറയുന്നതെങ്കിൽ, അവയിലൊന്ന് തിരഞ്ഞെടുത്ത് പുതിയ ഭാഷാഭേദം തന്നെ ഉപയോഗിക്കുക. അവർ
ആശയക്കുഴപ്പത്തിലാകുകയോ മറുപടി നൽകാതിരിക്കുകയോ ചെയ്താൽ, പഴയ ഭാഷാഭേദത്തിലേക്ക് മാറുക—അതിന് അനുമതിയുണ്ടെങ്കിൽ മാത്രം. അവർ, “ഈ നമ്പറിലേക്ക് വിളിക്കാൻ നിങ്ങൾക്ക്
അനുമതിയില്ല,” എന്നു പറഞ്ഞാൽ, ഭാഷാഭേദം മാറ്റരുത്. പോയി അനുമതി നേടുക.
അനുമതി നേടുക.

## പഠനലക്ഷ്യങ്ങൾ

- വയറിൽ 2025-11-25 കണക്ഷനെയും 2026-07-28 കണക്ഷനെയും താരതമ്യം ചെയ്യുക.
- ഉപയോഗിച്ച് പരിശോധിക്കുകയും `server/discover` സ്പെക് നിർവചിക്കുന്ന എല്ലാ ഫലങ്ങളും കൈകാര്യം ചെയ്യുകയും ചെയ്യുക.
- 2026-07-28 നിർബന്ധമാക്കുന്ന ഒരു ക്ലയന്റ് ഡൗൺഗ്രേഡ് ചെയ്യാതെ വ്യക്തമായ പിശകോടെ പരാജയപ്പെടുന്നുവെന്ന് ഉറപ്പാക്കുക.
- അനുമതി പിശകുകൾ നിങ്ങളുടെ fallback ലജിക്കിൽ നിന്ന് വേർതിരിച്ചുനിർത്തുക.
- പിന്തുണയില്ലാത്ത സവിശേഷതയെ പരാജയപ്പെട്ട സവിശേഷതയിൽ നിന്ന് വ്യത്യസ്തമായി റിപ്പോർട്ട് ചെയ്യുക.
- Python, TypeScript, C#, Java, Rust എന്നിവയ്‌ക്കായുള്ള മൈഗ്രേഷൻ വ്യത്യാസങ്ങൾ കണ്ടെത്തി
  ഓരോന്നും ഒരേ പങ്കിട്ട വയർ ട്രാൻസ്‌ക്രിപ്റ്റുമായി പരിശോധിക്കുക.

## മുൻവ്യവസ്ഥകൾ

ആദ്യം പൂർത്തിയാക്കുക [സ്റ്റേറ്റ്ലെസ് അഭ്യർത്ഥനകളും വ്യക്തമായി നിർവചിച്ച ഹാൻഡിലുകളും](../17-stateless-core/README.md)
ആ പാഠം പരിചയപ്പെടുത്തുന്നത് `server/discover`ഓരോ അഭ്യർത്ഥനയ്ക്കുമുള്ള `_meta`കൂടാതെ പങ്കിട്ട
ഈ ലാബ് വീണ്ടും ഉപയോഗിക്കുന്ന വയർ ട്രാൻസ്‌ക്രിപ്റ്റുമാണ്.

| ഭാഷ | റൺടൈം | പിൻ ചെയ്ത SDK | നിർദ്ദേശങ്ങൾ |
| --- | --- | --- | --- |
| Python | Python 3.13.17 | `mcp==2.3.0` | [Python പരിഹാരം](solution/python/README.md) |
| TypeScript | Node.js 26.14.0 | `@modelcontextprotocol/client` 2.4.0 | [TypeScript പരിഹാരം](solution/typescript/README.md) |
| C# | .NET SDK 10.0.404 | `ModelContextProtocol` 2.4.1 | [C# പരിഹാരം](solution/csharp/README.md) |
| Rust | Rust 1.100.1 | `rmcp` 3.12.1 | [Rust പരിഹാരം](solution/rust/README.md) |
| Java | Temurin JDK 25.0.5.1+2, Maven 3.9.11 | `io.modelcontextprotocol.sdk:mcp` 2.2.0 | [Java പരിഹാരം](solution/java/README.md) |

ലാബ് ഓഫ്‌ലൈനിലാണ്. ഓരോ പിയറും ഒരു പ്രാദേശിക പ്രോസസാണ്; ക്ലൗഡ് ഉറവിടങ്ങളോ
ക്രെഡൻഷ്യലുകളോ ആവശ്യമില്ല. പ്രധാന ട്രാക്ക് Python ആണ്; ഫ്രീസ് ചെയ്ത Python പിയറുകൾ
എന്നതിലുള്ള [`solution/python`](../../../../03-GettingStarted/20-migrate-legacy-peer/solution/python) എല്ലാ ഭാഷകൾക്കും സേവനം നൽകുന്നു. TypeScript,
C#, Rust, Java പരിഹാരങ്ങൾ സ്വന്തം SDK ഉപയോഗിച്ച് അതേ പിയറുകളെ പ്രവർത്തിപ്പിക്കുകയും സ്വന്തം ട്രേസ് രേഖപ്പെടുത്തുകയും ചെയ്യുന്നു.
Java SDK 2.2.0-ന് ഓട്ടോമാറ്റിക് fallback ഇല്ല; അതിനാൽ Java
പരിഹാരം downgrade ചെയ്യുന്നത് വ്യക്തമായൊരു തിരഞ്ഞെടുപ്പാക്കുന്നു. ഓരോ ഭാഷയ്ക്കും ഒരു
[മൈഗ്രേഷൻ കാർഡും](#language-deltas)ലഭിക്കും. Go ഒരു റഫറൻസ് കുറിപ്പ് മാത്രമാണ്.

## പതിപ്പുകൾക്കിടയിൽ എന്താണ് മാറിയത്

2026-07-28-ലെ [ചേഞ്ച്‌ലോഗ്](https://modelcontextprotocol.io/specification/2026-07-28/changelog)
നീക്കം ചെയ്യുന്നത് `initialize` ഹാൻഡ്‌ഷേക്കും സെഷനുകളുമാണ് (SEP-2575, SEP-2567). ഇവയാണ് വയറിൽ കാണാനാകുന്ന മാറ്റങ്ങൾ:
മാറ്റങ്ങൾ ഇവയാണ്:

| | 2025-11-25 (മുമ്പ്) | 2026-07-28 (ശേഷം) |
| --- | --- | --- |
| ആരംഭിക്കൽ | `initialize`, തുടർന്ന് `notifications/initialized` | ഐച്ഛിക `server/discover` പരിശോധന |
| പതിപ്പ് എവിടെയാണ് | ഹാൻഡ്‌ഷേക്കിൽ, ഓരോ കണക്ഷനിലും ഒരിക്കൽ | എന്നതിൽ `_meta` ഓരോ അഭ്യർത്ഥനയിലും |
| സെർവർ ഐഡന്റിറ്റി | `serverInfo` എന്നതിൽ `initialize` ഫലത്തിൽ | `io.modelcontextprotocol/serverInfo` ഫലത്തിൽ `_meta` |
| അവസ്ഥ | ഓരോ കണക്ഷനും ഒരു സെഷൻ (`Mcp-Session-Id` HTTP-യിൽ) | ഒന്നുമില്ല; ഓരോ അഭ്യർത്ഥനയും സ്വതന്ത്രമാണ് ([ലൈഫ്‌സൈക്കിൾ](https://modelcontextprotocol.io/specification/2026-07-28/basic/lifecycle)) |
| ഫലങ്ങൾ | സാധാരണ ഫല ഒബ്ജക്റ്റുകൾ | ഇവ ഉൾക്കൊള്ളുന്നു `resultType`, ഉദാഹരണത്തിന് `"complete"` (SEP-2322); ലിസ്റ്റ് ഫലങ്ങളിലും `ttlMs` കൂടാതെ `cacheScope` (SEP-2549) |
| പതിപ്പ് പൊരുത്തക്കേട് | സെർവർ തന്റെ മറുപടിയിൽ ഒരു പതിപ്പ് തിരഞ്ഞെടുക്കുന്നു | `-32022` `UnsupportedProtocolVersionError` ഉപയോഗിച്ച് `data.supported` ([പതിപ്പ് നിർണ്ണയം](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning)) |

Python-ൽ സെർവറിലെ മാറ്റം ചെറുതാണ്. `MCPServer` ഇതിന് പകരം വരുന്നത് `FastMCP`, അതേ
പ്രോസസ് ഇപ്പോഴും പഴയ ക്ലയന്റിന്റെ ഹാൻഡ്‌ഷേക്ക് സ്വീകരിക്കുന്നു. അതുകൊണ്ടാണ് ഒരേ സെർവർ
[`modern_peer.py`](../../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/modern_peer.py)മുമ്പും ശേഷവുമുള്ള ട്രേസ് സൃഷ്ടിച്ചത്
താഴെ കാണിച്ചിരിക്കുന്നതുപോലെ:

```python
from mcp.server import MCPServer

server = MCPServer("modern-weather", version="2.0.0")
```

ഡൗൺഗ്രേഡ് മറഞ്ഞുകിടക്കുന്നത് ക്ലയന്റിലെ മാറ്റത്തിലാണ്. കൈകൊണ്ട് നിർമ്മിച്ച ലെയറുകൾ ഇപ്പോഴും
SDK 2.3.0-ൽ 2025-11-25 ഉപയോഗിക്കുന്നു. `Client` സ്ഥിരമായി പരിശോധിക്കുന്നു:

```python
# Before: always 2025-11-25, even on SDK 2.3.0
async with stdio_client(params) as (read, write):
    async with ClientSession(read, write) as session:
        await session.initialize()

# After: probes server/discover first (mode="auto")
async with Client(params) as client:
    print(client.protocol_version)  # 2026-07-28 against modern_peer.py
```

ഇതിൽ [Python കാർഡ്](cards/python.md) മുമ്പത്തെയും ശേഷമുള്ളതുമായ മുഴുവൻ വിവരങ്ങളും മോഡ് പട്ടികയും പകർത്തിയ ട്രേസുകളും ഉണ്ട്.
മോഡ് പട്ടികയും പകർത്തിയ ട്രേസുകളും ഉണ്ട്.

## വയർ വായിക്കുക: മുമ്പ്, ശേഷം, fallback

ഇതാണ് ലാബിന്റെ വ്യാഖ്യാനക്കുറിപ്പുകളോടെയുള്ള ട്രാൻസ്‌ക്രിപ്റ്റ്. കമ്മിറ്റ് ചെയ്ത മൂന്ന്
ട്രേസുകളിൽ [`solution/python/traces`](../../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/traces)നിന്നാണ് ഇത് നിർമ്മിച്ചത്. ഓരോ `→` അല്ലെങ്കിൽ `←`
വരിയും ഒരു JSON-RPC സന്ദേശമാണ്; ചുരുക്കി, `…` ഫീൽഡുകൾ ഒഴിവാക്കിയ ഇടങ്ങൾ സൂചിപ്പിച്ചിരിക്കുന്നു.
`→` ക്ലയന്റിൽ നിന്ന് സെർവറിലേക്കുള്ളതാണ്; `←` സെർവറിൽ നിന്ന് ക്ലയന്റിലേക്കുള്ളതും.

```text
# BEFORE: 2025-11-25 (before-2025-11-25.jsonl)
# [1] A handshake opens the connection. The version appears once, in params.
→ {"jsonrpc":"2.0","id":1,"method":"initialize","params":{"protocolVersion":"2025-11-25","capabilities":{},"clientInfo":{"name":"migration-lab","version":"1.0.0"}}}
# [2] The server fixes the version for the whole connection.
← {"jsonrpc":"2.0","id":1,"result":{"capabilities":{…},"protocolVersion":"2025-11-25","serverInfo":{"name":"modern-weather","version":"2.0.0"}}}
# [3] The client confirms. The connection is now the session.
→ {"jsonrpc":"2.0","method":"notifications/initialized"}
# [4] Later requests carry no version, so this line alone can't prove the era.
→ {"jsonrpc":"2.0","id":3,"method":"tools/call","params":{"name":"get_forecast","arguments":{"city":"Seattle"}}}
# [5] No resultType.
← {"jsonrpc":"2.0","id":3,"result":{"content":[…],"isError":false,"structuredContent":{"city":"Seattle","temperature_c":21.5,"conditions":"sunny"}}}

# AFTER: 2026-07-28 (after-2026-07-28.jsonl), same server, Client(mode="auto")
# [6] No handshake. The probe carries its own _meta.
→ {"jsonrpc":"2.0","id":1,"method":"server/discover","params":{"_meta":{"io.modelcontextprotocol/protocolVersion":"2026-07-28","io.modelcontextprotocol/clientInfo":{…},"io.modelcontextprotocol/clientCapabilities":{}}}}
# [7] A DiscoverResult: supportedVersions, cache hints, and serverInfo in _meta.
← {"jsonrpc":"2.0","id":1,"result":{"cacheScope":"private","capabilities":{…},"resultType":"complete","supportedVersions":["2026-07-28"],"ttlMs":0,"_meta":{"io.modelcontextprotocol/serverInfo":{…}}}}
# [8] Every request repeats the version, so every line is evidence.
→ {"jsonrpc":"2.0","id":3,"method":"tools/call","params":{"name":"get_forecast","arguments":{"city":"Seattle"},"_meta":{"io.modelcontextprotocol/protocolVersion":"2026-07-28",…}}}
# [9] The same structuredContent, now with resultType.
← {"jsonrpc":"2.0","id":3,"result":{"content":[…],"isError":false,"resultType":"complete","structuredContent":{"city":"Seattle","temperature_c":21.5,"conditions":"sunny"},"_meta":{…}}}

# FALLBACK: a frozen 2025-11-25 peer, legacy allowed (fallback-legacy-peer.jsonl)
# [10] The same probe goes out.
→ {"jsonrpc":"2.0","id":1,"method":"server/discover","params":{"_meta":{"io.modelcontextprotocol/protocolVersion":"2026-07-28",…}}}
# [11] The old server doesn't know the method.
← {"jsonrpc":"2.0","id":1,"error":{"code":-32601,"message":"Method not found"}}
# [12] The recorder writes why it fell back, then the handshake runs.
{"event":"fallback","reason":"server/discover failed with -32601 (Method not found)"}
→ {"jsonrpc":"2.0","id":2,"method":"initialize","params":{"protocolVersion":"2025-11-25",…}}
```

ട്രേസ് ഫയലുകളിൽ `event` പോലുള്ള `probe` രേഖകളും ഉണ്ട്. `negotiated`.
അവ ക്ലയന്റിന്റെ കുറിപ്പുകളാണ്, വയർ സന്ദേശങ്ങളല്ല. `prove_revision()` അവയെ
അവഗണിച്ച് സന്ദേശങ്ങളിൽ നിന്ന് മാത്രം കാലഘട്ടം തീരുമാനിക്കുന്നു.

> [!TIP]
> ഈ ട്രാൻസ്‌ക്രിപ്റ്റ് വായിക്കാനുള്ളതാണ്. യന്ത്രം പരിശോധിക്കുന്ന ട്രാൻസ്‌ക്രിപ്റ്റ്
> [`wire-transcript.json`](../../../../03-GettingStarted/17-stateless-core/wire-transcript.json) ഇതിലുണ്ട്
> സ്റ്റേറ്റ്ലെസ് കോർ പാഠത്തിൽ. [`test_transcript.py`](../../../../03-GettingStarted/17-stateless-core/test_transcript.py)
> ഏതൊരു ഭാഷയുടെയും സെർവറിനെതിരെ ഇത് വീണ്ടും പ്രവർത്തിപ്പിക്കുന്നു; അത് കാണിച്ചിരിക്കുന്നത്
> [ഓരോ ഭാഷയും ഒരേ ട്രാൻസ്‌ക്രിപ്റ്റുമായി പരിശോധിക്കുക](#check-every-language-against-one-transcript).

## എപ്പോൾ fallback ചെയ്യണമെന്ന് തീരുമാനിക്കുക

stdio [പിന്നോട്ടുള്ള അനുയോജ്യതാ നിയമങ്ങൾ](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)
പറയുന്നത്, രണ്ട് കാലഘട്ടങ്ങളെയും പിന്തുണയ്ക്കുന്ന ക്ലയന്റ് **ചെയ്യണം** ഇതുപയോഗിച്ച് പരിശോധിക്കാൻ `server/discover`
മറ്റേതെങ്കിലും അഭ്യർത്ഥനയ്ക്ക് മുമ്പ് എന്നാണ്. ഫലം ഏത് കാലഘട്ടം ഉപയോഗിക്കണമെന്ന് തീരുമാനിക്കുന്നു:

```mermaid
flowchart TD
    P["Send server/discover with _meta version 2026-07-28"] --> Q{"What came back?"}
    Q -->|DiscoverResult with a mutual version| M["Modern: use 2026-07-28"]
    Q -->|"-32022 with a supported list"| R{"Mutual modern version?"}
    R -->|Yes, first attempt| P
    R -->|No| N["Fail: no mutual version"]
    Q -->|"-32020 or -32021"| E["Fail: the modern peer refused"]
    Q -->|Permission error, HTTP 401 or 403| A["Fail: fix credentials, never downgrade"]
    Q -->|Any other error, a non-discover result, or stdio silence| L{"Legacy allowed?"}
    L -->|Yes| I["initialize at 2025-11-25"]
    L -->|No| D["Fail loudly: DowngradeRefusedError"]
    M --> T["Trace proves the revision"]
    I --> T
```

fallback **പാടില്ല** ഒരു പ്രത്യേക പിശക് കോഡിനെ മാത്രം അടിസ്ഥാനമാക്കിയുള്ളതാകാൻ; കാരണം പഴയ
സെർവറുകൾ പരിചയമില്ലാത്ത pre-`initialize` അഭ്യർത്ഥനയ്ക്ക് “implementation-defined
പിശകുകൾ” ഉപയോഗിച്ച് മറുപടി നൽകാം; അവ സാധാരണയായി (ഇവയാണ് `-32601` അല്ലെങ്കിൽ `-32602`) ഒട്ടും മറുപടി നൽകാതിരിക്കാം”
([stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)).

### stdio ഫലങ്ങൾ

| പരിശോധനാ ഫലം | സ്പെക് വിധി | ഈ ലാബിലെ `negotiate()` | SDK 2.3.0 `mode="auto"` | പരിശോധന |
| --- | --- | --- | --- | --- |
| (a) `DiscoverResult` | ആധുനികം. ഇതിൽ നിന്ന് ഒരു പതിപ്പ് തിരഞ്ഞെടുക്കുക `supportedVersions`. | ആധുനികം | ആധുനികം | `test_discover_success_runs_modern` |
| (b) `-32022` പരസ്പര പിന്തുണയുള്ള പതിപ്പോടെ | ആധുനികം. പട്ടികപ്പെടുത്തിയ പതിപ്പ് ഉപയോഗിക്കുക; fallback ചെയ്യരുത്. | ആ പതിപ്പിൽ ഒരിക്കൽ വീണ്ടും ശ്രമിക്കുന്നു | ഒരിക്കൽ വീണ്ടും ശ്രമിക്കുന്നു | `test_unsupported_version_error_retries_without_fallback` |
| `-32022`, പരസ്പര പിന്തുണയുള്ള പതിപ്പില്ല | ആധുനികം. fallback ചെയ്യരുത്. | `NoMutualVersionError` | ഇത് ലിസ്റ്റ് ചെയ്തിട്ടുണ്ടെങ്കിൽ പിശക് ഉയർത്തുന്നു `supported` ആധുനിക പതിപ്പുകൾ മാത്രം; അല്ലെങ്കിൽ fallback ചെയ്യുന്നു | `test_no_mutual_version_never_falls_back` |
| `-32020` അല്ലെങ്കിൽ `-32021` | തിരിച്ചറിഞ്ഞ ആധുനിക പിശകുകൾ ആധുനിക സെർവറാണെന്ന് സൂചിപ്പിക്കുന്നു | `ModernPeerError` | fallback ചെയ്യുന്നു | `test_other_modern_errors_never_fall_back` |
| (c) `-32601`, `-32602`, മറ്റൊരു പിശക്, അല്ലെങ്കിൽ `DiscoverResult` | പഴയത്. fallback ചെയ്യുക. | അനുവദിച്ചിട്ടുണ്ടെങ്കിൽ മാത്രം fallback ചെയ്യുന്നു | fallback ചെയ്യുന്നു | `test_unrecognized_legacy_replies_fall_back_when_allowed` |
| (d) ടൈംഔട്ടിനുള്ളിൽ മറുപടിയില്ല | പഴയത്. fallback ചെയ്യുക. | അനുവദിച്ചിട്ടുണ്ടെങ്കിൽ മാത്രം fallback ചെയ്യുന്നു; ടൈംഔട്ട് മാറ്റിവെക്കാവുന്നതാണ് | 10 സെക്കൻഡിനുശേഷം fallback ചെയ്യുന്നു | `test_silent_peer_times_out_then_falls_back_when_allowed` |
| അനുമതി പിശക് (`-32010`, ഈ ലാബ് ഉപയോഗിക്കുന്ന implementation-defined കോഡ്) | വാക്കിന് വാക്ക് എടുത്താൽ “മറ്റേതെങ്കിലും പിശക്”; അതിനാൽ പഴയത് | `PermissionDeniedError`; ഒരിക്കലും fallback ചെയ്യില്ല | fallback ചെയ്യുന്നു | `test_permission_error_on_the_probe_never_falls_back` |

SDK നിരയിലെ വിവരം ലഭിക്കുന്നത് `negotiate_auto` ൽ നിന്നാണ്
`mcp/client/_probe.py` (L52-114). പരസ്പര പിന്തുണയുള്ള `-32022` (L72-77)
ൽ SDK വീണ്ടും ശ്രമിക്കുകയും `initialize` മറ്റെല്ലാ JSON-RPC പിശകുകൾക്കും (L80-81)അയയ്ക്കുകയും ചെയ്യുന്നു. അതിന്റെ പരിശോധനാ
ടൈംഔട്ട് `DISCOVER_TIMEOUT_SECONDS = 10.0` (`mcp/client/session.py` L68).

അനുമതിയുമായി ബന്ധപ്പെട്ട വരി, സ്പെക്കിന്റെ വാക്കുകളിൽ നിന്ന് ലാബ് ഉദ്ദേശ്യപൂർവം വ്യത്യസ്തമാകുന്ന ഏക ഇടമാണ്.
സ്പെക്കിലെ
[പതിപ്പ് നിർണ്ണയ പേജ്](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#backward-compatibility-with-initialization-based-versions)
തിരിച്ചറിഞ്ഞ ആധുനിക പിശക് അല്ലാത്ത എന്തും “പഴയ
സെർവറിനെ തിരിച്ചറിയിക്കുന്നു” എന്നു പറയുന്നു. എന്നാൽ അനുമതി പിശക് ഒരു കാലഘട്ടത്തിനും തെളിവല്ലെന്ന് ലാബ് കണക്കാക്കുന്നു;
അതിനാൽ നിർത്തുന്നു. ഏത് സാഹചര്യത്തിലും ക്ലയന്റിന് ഇങ്ങനെ ചെയ്യാം: ആധുനിക പതിപ്പ് മാത്രമുള്ള ക്ലയന്റ് ഇവിടെ
പരാജയപ്പെടും; കൂടാതെ അനുമതിയില്ലാതെ അയക്കുന്ന `initialize` ഉം
അനുമതി പ്രശ്നം പരിഹരിക്കില്ല.

### Streamable HTTP ഫലങ്ങൾ

HTTP-യിൽ, രണ്ട് കാലഘട്ടങ്ങളെയും പിന്തുണയ്ക്കുന്ന ക്ലയന്റിന് **ചെയ്യാം** ആദ്യം ഒരു ആധുനിക അഭ്യർത്ഥന പരീക്ഷിക്കാൻ. എന്നാൽ
`400 Bad Request`ൽ, അത് **ചെയ്യണം** ബോഡി പരിശോധിക്കാൻ: തിരിച്ചറിഞ്ഞ ആധുനിക പിശക്
അഭ്യർത്ഥന വീണ്ടും അയയ്ക്കുകയോ തിരുത്തുകയോ ചെയ്യണമെന്ന് സൂചിപ്പിക്കുന്നു; ശൂന്യമോ തിരിച്ചറിയാത്തതോ ആയ ബോഡി എന്നാൽ
fallback ചെയ്യുക
([Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#backward-compatibility)).

| മറുപടി | ഈ ലാബ് | പരിശോധന |
| --- | --- | --- |
| ശൂന്യ ബോഡിയുള്ള 400 | പഴയ പതിപ്പാകാം. അനുവദിച്ചിട്ടുണ്ടെങ്കിൽ മാത്രം fallback ചെയ്യുന്നു. | `test_http_empty_400_falls_back_only_when_allowed` |
| 401 അല്ലെങ്കിൽ 403 | `PermissionDeniedError`, പഴയ പതിപ്പ് അനുവദിച്ചിട്ടുണ്ടെങ്കിലും | `test_http_401_and_403_never_trigger_downgrade` |
| 5xx, 405, 3xx, эсвэл ടൈംഔട്ട് | `PeerUnavailableError`. സേവനതടസം കാലഘട്ടത്തിന്റെ തെളിവല്ല. | നയ കോഡിൽ ഉൾപ്പെടുത്തിയിട്ടുണ്ട്; ഫ്രീസ് ചെയ്ത പിയറില്ല |

HTTP നിയമം վերաբերում ചെയ്യുന്നത് `400` ബോഡികളെയാണ്. ഒരു `401` അല്ലെങ്കിൽ `403` ഉത്ഭവിക്കുന്നത്
[അംഗീകാരത്തിൽ നിന്നാണ്](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization),
പതിപ്പ് നിർണ്ണയത്തിൽ നിന്നല്ല; അതിനാൽ ലാബ് അതിനെ ഒരിക്കലും കാലഘട്ടത്തിന്റെ സൂചനയായി കാണുന്നില്ല. TypeScript SDK-യുടെ
പരിശോധനാ നയവും ഇതേ തീരുമാനമാണ് എടുക്കുന്നത്. SDK 2.3.0-ന്റെ `mode="auto"` അങ്ങനെ ചെയ്യുന്നില്ല: HTTP-യിൽ,
ഒരു സാധാരണ 401 JSON-RPC പിശകായി മാറുകയും ക്ലയന്റ് downgrade ചെയ്യുകയും ചെയ്യുന്നു.
`test_sdk_auto_mode_downgrades_on_a_bare_401` ആ പെരുമാറ്റം
രേഖപ്പെടുത്തുന്നതിനാൽ ലാബ് അതിനെ എന്തുകൊണ്ട് പൊതിയുന്നു എന്ന് നിങ്ങൾക്ക് കാണാം.

> [!IMPORTANT]
> ടോക്കൺ ഇല്ലാത്തതിനാൽ ഉണ്ടാകുന്ന downgrade യഥാർത്ഥ പ്രശ്നം മറയ്ക്കുന്നു. ക്ലയന്റ്
> 2025-11-25-ൽ കണക്റ്റ് ചെയ്യുകയും പിന്നീട് പരാജയപ്പെടുകയോ കുറച്ച് സവിശേഷതകളോടെ പ്രവർത്തിക്കുകയോ ചെയ്യുന്നു;
> എന്നാൽ ആരും ക്രെഡൻഷ്യലുകൾ പരിശോധിക്കുന്നില്ല. കാലഘട്ടം പരിഗണിക്കുന്നതിന് മുമ്പ് അനുമതി പിശകുകൾ ഉയർത്തുക.
> കാലഘട്ടം പരിഗണിക്കുക.

## നിശ്ശബ്ദമായ downgrade പരാജയപ്പെടുത്തുക

ആധുനിക പതിപ്പ് മാത്രമുള്ള ക്ലയന്റ് പഴയ സെർവറിനെ സമീപിച്ചാൽ പരാജയപ്പെടുമെന്ന് സ്പെക്കിന്റെ അനുയോജ്യതാ പട്ടിക പറയുന്നു; കൂടാതെ ക്ലയന്റ്
ആദ്യം പരിശോധിക്കണമെന്ന് **ശുപാർശ ചെയ്യുന്നു** അതുവഴി അത്
നിശ്ചിതമായി പരാജയപ്പെടുകയും “ഉപയോക്താവിന് പ്രായോഗികമായി നടപടിയെടുക്കാവുന്ന പിശക് കാണിക്കുകയും” ചെയ്യുന്നു
([പതിപ്പ് നിർണ്ണയം](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#backward-compatibility-with-initialization-based-versions)).
ലാബ് ഇത് രണ്ട് ഘട്ടങ്ങളിൽ ഉറപ്പാക്കുന്നു:

1. **കണക്റ്റ് ചെയ്യുന്ന സമയത്ത്.** `negotiate(allow_legacy=False)` ഉയർത്തുന്നു
   `DowngradeRefusedError` പരിശോധന പഴയ പതിപ്പാണെന്ന് സൂചിപ്പിക്കുമ്പോൾ.
2. **ട്രേസിൽ നിന്ന്.** `require_modern(records)` ഉയർത്തുന്നു `SilentDowngradeError`
   വയറിൽ വിജയകരമായ `server/discover` ഉം അതിനുശേഷമുള്ള എല്ലാ
   അഭ്യർത്ഥനകളും `2026-07-28` ഉൾക്കൊള്ളുന്നതായി കാണിച്ചില്ലെങ്കിൽ `_meta`ഇത് CI ഗാർഡായി ഉപയോഗിക്കുക.

`test_client_requiring_modern_fails_loudly_on_old_peer` രണ്ടും ഉൾക്കൊള്ളുന്നു.
`test_sdk_pinned_mode_skips_the_probe_so_the_trace_guard_catches_it` കാണിക്കുന്നത്
രണ്ടാമത്തെ ഗാർഡ് എന്തുകൊണ്ട് പ്രധാനമാണെന്നാണ്: `Client(mode="2026-07-28")` പരിശോധനയൊന്നും അയയ്ക്കുന്നില്ല; അതിനാൽ
പഴയ പിയർ `tools/call` പ്രവർത്തിപ്പിച്ച ശേഷമാണ് SDK മറുപടി നിരസിക്കുന്നത്. ട്രേസ്
വിളി പ്രവർത്തിച്ചെന്ന് കാണിക്കുകയും `require_modern` അത് ചൂണ്ടിക്കാണിക്കുകയും ചെയ്യുന്നു.

## പിന്തുണയില്ലാത്തത് പരാജയപ്പെട്ടതല്ല

ഒരു പിയർ കഴിവ് പരസ്യപ്പെടുത്താതിരിക്കുകയോ ഒരു ടൂൾ പട്ടികപ്പെടുത്താതിരിക്കുകയോ ചെയ്യുമ്പോൾ, ലാബ്
റിപ്പോർട്ട് ചെയ്യുന്നു `unsupported` ഒന്നും അയയ്ക്കുന്നില്ല. ഒരു `failed` ഫലം എന്നത് അഭ്യർത്ഥന
അയയ്ക്കുകയും എന്തോ തകരാറിലാകുകയും ചെയ്തു എന്നാണ്: JSON-RPC പിശക്, `isError`അല്ലെങ്കിൽ
ടൂളിന്റെ `outputSchema`തകർക്കുന്ന ഫലം. ഇവയ്ക്ക് വ്യത്യസ്ത പരിഹാരങ്ങളാണ് വേണ്ടത്. പിന്തുണയ്ക്കാത്ത
എന്നാൽ മറ്റൊരു മാർഗം തിരഞ്ഞെടുക്കണം എന്നാണ്. പരാജയപ്പെട്ടാൽ അന്വേഷണം നടത്തണം.

ടൂൾസ് [സ്പെസിഫിക്കേഷൻ](https://modelcontextprotocol.io/specification/2026-07-28/server/tools)
സെർവറുകൾ **MUST** ഔട്ട്പുട്ട് സ്കീമയോട് പൊരുത്തപ്പെടുന്ന ഘടനാപരമായ ഫലങ്ങൾ നൽകണം എന്നും ക്ലയന്റുകൾ
എന്നും **SHOULD** അവ സാധൂകരിക്കണം എന്നും പറയുന്നു. SDK 2.3.0-ൽ
`call_tool` (`ClientSession.validate_tool_result`, `mcp/client/session.py`
L1118) സാധൂകരണം നടക്കുകയും "ടൂളിൽ നിന്ന് അസാധുവായ ഘടനാപരമായ ഉള്ളടക്കം ലഭിച്ചു" എന്ന പിശക് ഉയരുകയും ചെയ്യുന്നു (L1154)എന്നിവയിൽ. ഈ
ലാബ് ഇതിനെ `failed`എന്നായി റിപ്പോർട്ട് ചെയ്യുന്നു; രണ്ട് കാലഘട്ടങ്ങളിലും.

| സന്ദർഭം | ഫലം | പരിശോധന |
| --- | --- | --- |
| `structuredContent` പൊരുത്തപ്പെടുന്നു `outputSchema` | `ok` | `test_structured_content_matches_the_output_schema` |
| `structuredContent` തകരാറിലാക്കുന്നു `outputSchema` | `failed` | `test_structured_content_that_breaks_the_schema_is_rejected` |
| resources ശേഷിയില്ലാത്ത ലെഗസി പിയർ | `unsupported` | `test_unsupported_feature_is_reported_not_failed` |

## ഭാഷാ വ്യത്യാസങ്ങൾ

ഓരോ SDK-യും എവിടെയെങ്കിലും 2025-11-25-നെ സ്ഥിരസ്ഥിതിയായി നിലനിർത്തുന്നു; അതിനാൽ അപ്‌ഗ്രേഡ് ചെയ്തതുകൊണ്ടു മാത്രം
നിങ്ങൾ പഴയ റിവിഷനിൽ തുടരാം. മാറ്റേണ്ട കാര്യങ്ങൾ ഈ പട്ടിക കാണിക്കുന്നു. ഓരോ കാർഡിലും
വിശദാംശങ്ങളും സോഴ്‌സ് വരികളും ഉണ്ട്.

| ഭാഷ | മുമ്പ് (2025-11-25 ശൈലി) | ശേഷം (2026-07-28) | ഡൗൺഗ്രേഡ് കെണി | ഉറവിടം | കാർഡ് |
| --- | --- | --- | --- | --- | --- |
| Python | `FastMCP`; `stdio_client` + `ClientSession` + `initialize()` | `MCPServer`; `Client(target)` കൂടെ `mode="auto"` അല്ലെങ്കിൽ `mode="2026-07-28"` | HTTP-യിലൂടെ, `mode="auto"` വെറും 401 ലഭിച്ചാൽ ഡൗൺഗ്രേഡ് ചെയ്യുന്നു; പിൻ ചെയ്താൽ പ്രോബ് അയയ്ക്കില്ല | [v2-ലേക്ക് മാറൽ](https://py.sdk.modelcontextprotocol.io/migration/) | [Python](cards/python.md) |
| TypeScript | `@modelcontextprotocol/sdk` 1.x; `server.connect(new StdioServerTransport())`; `client.connect(transport)` | ക്ലയന്റ്, സെർവർ, കോർ 2.4.0 എന്നിവയും `@modelcontextprotocol/node` 2.1.2; `serveStdio()` അല്ലെങ്കിൽ `createMcpHandler()` സഹിതം `toNodeHandler()`; `versionNegotiation: { mode: 'auto' }` | സ്ഥിരസ്ഥിതി `connect()` ഇപ്പോഴും 2025 ഹാൻഡ്‌ഷേക്ക് ആണ് | [2026-07-28 പിന്തുണ](https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/docs/migration/support-2026-07-28.md) | [TypeScript](cards/typescript.md) |
| C# | സ്റ്റേറ്റ്ഫുൾ HTTP; `ProtocolVersion` മുൻ റിവിഷനിൽ തന്നെ തുടരുന്നു | `ProtocolVersion = "2026-07-28"` സെർവറിന്റെയും ക്ലയന്റിന്റെയും ഓപ്ഷനുകളിൽ; `WithHttpTransport(o => o.Stateless = true)` | പിൻ ചെയ്യാത്ത ക്ലയന്റ് 5 സെക്കൻഡിന് ശേഷം തിരിച്ചുപോകുന്നു `DiscoverProbeTimeout`തണുത്ത തുടക്കത്തിൽ ഇത് നഷ്ടപ്പെടാം | [v2.0.0 റിലീസ്](https://github.com/modelcontextprotocol/csharp-sdk/releases/tag/v2.0.0) | [C#](cards/csharp.md) |
| Java | `io.modelcontextprotocol.server` കൂടാതെ `.client`ലെഗസി സ്റ്റേറ്റ്ലെസ് സെർവർ ഉൾപ്പെടെ | `io.modelcontextprotocol.modern.server.McpServer` കൂടാതെ `.modern.client.McpClient`; Spring AI `protocol=MODERN` | ലെഗസി സ്റ്റേറ്റ്ലെസ് 2026-07-28 അല്ല; ക്രമീകരണം നൽകിയില്ലെങ്കിൽ Spring AI ലെഗസിയായി തുടരുന്നു | [v2.2.0 റിലീസ്](https://github.com/modelcontextprotocol/java-sdk/releases/tag/v2.2.0) | [Java](cards/java.md) |
| Rust | `ServiceExt::serve`; `with_stateful_mode` | `serve_with_lifecycle` കൂടെ `ClientLifecycleMode::Discover` അല്ലെങ്കിൽ `Auto`; `with_legacy_session_mode(false)` | `serve()` ഇപ്പോഴും പ്രവർത്തിക്കുന്നു `initialize` | [rmcp-v3.0.0 റിലീസ്](https://github.com/modelcontextprotocol/rust-sdk/releases/tag/rmcp-v3.0.0) | [Rust](cards/rust.md) |

ഈ കോഴ്‌സിൽ Go, Ruby എന്നിവ ട്രാക്കുകളല്ല. ഇവ
[Go, Ruby റഫറൻസ് കുറിപ്പുകൾ](cards/reference-go-ruby.md) Go 1.9.0-ന്റെ
`StreamableHTTPOptions.Stateless` ഉം Ruby 1.13.0-ന്റെ സബ്സ്ക്രിപ്ഷൻ ബസും ഉൾക്കൊള്ളുന്നു.

> [!NOTE]
> ഓരോ SDK-യുടെയും ടാഗ് ചെയ്ത റിലീസ് കുറിപ്പുകളിൽ നിന്നും സോഴ്‌സിൽ നിന്നുമാണ് വ്യത്യാസങ്ങളുടെ വരികൾ എടുത്തത്. താഴെയുള്ള
> പങ്കിട്ട ട്രാൻസ്ക്രിപ്റ്റ് 2026-12-04-ന് എല്ലാ ഭാഷകളിലും പ്രവർത്തിപ്പിച്ചു. ഓരോ കാർഡും
> അതിന്റെ രചയിതാവ് പ്രവർത്തിപ്പിച്ച മറ്റ് സ്നിപ്പെറ്റുകൾ ഏതൊക്കെയെന്ന് പറയുന്നു.

### ഓരോ ഭാഷയും ഒരേ ട്രാൻസ്ക്രിപ്റ്റുമായി പരിശോധിക്കുക

ഓരോ ഭാഷയിലെയും സ്റ്റേറ്റ്ലെസ് കോർ സെർവർ ഒരേ ഒമ്പത് ഘട്ടങ്ങൾ വീണ്ടും പ്രവർത്തിപ്പിക്കുന്നു
[`wire-transcript.json`](../../../../03-GettingStarted/17-stateless-core/wire-transcript.json) കൂടെ
[`test_transcript.py`](../../../../03-GettingStarted/17-stateless-core/test_transcript.py). ഓരോന്നും പ്രവർത്തിപ്പിക്കാൻ
`03-GettingStarted/17-stateless-core/solution/<language>`:

| ഭാഷ | ഫോൾഡർ | ബിൽഡ് | ട്രാൻസ്ക്രിപ്റ്റ് പരിശോധന | ഇവിടെ പ്രവർത്തിപ്പിക്കുക |
| --- | --- | --- | --- | --- |
| Python | `python` | `python -m pip install -r requirements.txt` | `python -W error ..\..\test_transcript.py -- python -W error server.py` | ഉണ്ട്: `Ran 1 test`, `OK` |
| TypeScript | `typescript` | `npm ci` തുടർന്ന് `npm run build` | `python -W error ..\..\test_transcript.py -- node build\server.js` | ഉണ്ട്, stdio പരിഹാരമാർഗ്ഗത്തോടെ (താഴെ കാണുക) |
| C# | `dotnet` | `dotnet restore` തുടർന്ന് `dotnet build --no-restore` | `python -W error ..\..\test_transcript.py -- dotnet bin\Debug\net10.0\Stateless.dll` | ഉണ്ട്: `Ran 1 test`, `OK` |
| Java | `java` | `mvn -B -ntp clean verify` | `python -W error ..\..\test_transcript.py -- java -jar target\server.jar` | ഉണ്ട്: `Ran 1 test`, `OK` |
| Rust | `rust` | `cargo build --locked` | `python -W error ..\..\test_transcript.py -- target\debug\server` | ഉണ്ട്: `Ran 1 test`, `OK` |

കമാൻഡുകളിൽ Windows പാതകളാണ് ഉപയോഗിക്കുന്നത്. macOS അല്ലെങ്കിൽ Linux-ൽ ഫോർവേഡ് സ്ലാഷുകൾ ഉപയോഗിക്കുക.
സാമ്പിൾ CI അഞ്ച് ഭാഷകൾക്കുമായി ഒരേ ട്രാൻസ്ക്രിപ്റ്റ് പ്രവർത്തിപ്പിക്കുന്നു.

ട്രാൻസ്ക്രിപ്റ്റിൽ ഒരു SDK വ്യതിയാനം കണ്ടെത്തി. TypeScript SDK 2.4.0-ന്റെ `serveStdio`
ആദ്യത്തെ ആധുനിക അഭ്യർത്ഥനയ്ക്കുശേഷം പ്രോട്ടോക്കോൾ പതിപ്പ് പരിശോധിക്കുന്നത് നിർത്തുന്നു; അതിനാൽ
പിന്തുണയ്ക്കാത്ത പതിപ്പ് സെർവറിലെത്തി; പകരം `-32022`തിരികെ ലഭിക്കേണ്ടതായിരുന്നു. ഈ
TypeScript പരിഹാരത്തിൽ ഓരോ അഭ്യർത്ഥനയ്ക്കും ലേബൽ ചെയ്ത പരിശോധന ചേർക്കുന്നു. വിശദീകരണം
[TypeScript കാർഡിൽ](cards/typescript.md#known-issue-sdk-240-stdio-checks-the-version-only-while-opening)
ഉണ്ട്.

ഈ [ശേഷി മാട്രിക്സ്](capability-matrix.md) ഓരോ സവിശേഷതയ്ക്കും ഭാഷയ്ക്കും
അതിനെ തെളിയിക്കുന്ന പരിശോധന, പിന്തുണയ്ക്കില്ലെന്ന് പ്രതീക്ഷിക്കുന്ന സാഹചര്യങ്ങൾ,
ഒരു բջիջ UNVERIFIED ആയിരിക്കുന്നതിന്റെ കാരണം എന്നിവ പട്ടികപ്പെടുത്തുന്നു.

ഐച്ഛികമായ [തീയതിയിട്ട റിമോട്ട് നിരീക്ഷണം](remote-observations/README.md) കാണിക്കുന്നത്
ഈ വ്യത്യാസം എന്തുകൊണ്ട് പ്രധാനമാണെന്നതാണ്: ഡിസംബർ 5-ന് Microsoft Learn ആധുനിക
കണ്ടെത്തൽ നിരസിച്ചു; എന്നാൽ പ്രത്യേകം തിരഞ്ഞെടുത്ത ലെഗസി കണക്ഷൻ 2025-06-18-ൽ ധാരണയിലെത്തി.
ഈ ക്യാപ്ചറുകൾ കോഴ്‌സിന്റെ ജൂലൈ ലക്ഷ്യത്തെ മാറ്റുന്നില്ല. സാധാരണ ലാബ് ഓഫ്‌ലൈനായി തുടരുന്നു.

## ടയറുകളും ടൂളുകളും വ്യത്യസ്ത ചോദ്യങ്ങൾക്ക് ഉത്തരം നൽകുന്നു

- **SDK ടയറുകൾ.** ഈ [SDK പട്ടികയിൽ](https://modelcontextprotocol.io/docs/sdk),
  Rust, Ruby എന്നിവ Tier 1-ലും Java Tier 2-ലുമാണ്. ഒരു ടയർ വിപുലീകരണ പിന്തുണ ഉറപ്പുനൽകുന്നില്ല:
  SDK ടയർസ് പേജ് [വിപുലീകരണങ്ങൾ, ഉദാഹരണത്തിന് Tasks, "ഒരു ടയറിനും നിർബന്ധമല്ല" എന്ന്](https://modelcontextprotocol.io/community/sdk-tiers)
  പറയുന്നു.
- **മൂന്ന് പരിശോധനകൾ, മൂന്ന് ചോദ്യങ്ങൾ.** ഒരു പാക്കേജ് പുനഃസ്ഥാപിക്കൽ ഇതിന് ഉത്തരം നൽകുന്നു: "പിൻ ചെയ്ത
  പതിപ്പുകൾ പരിഹരിക്കപ്പെടുന്നുണ്ടോ?" ഒരു [Inspector 2.18.0](https://github.com/modelcontextprotocol/inspector/releases/tag/2.18.0)
  വിജയം ഇതിന് ഉത്തരം നൽകുന്നു: "ഈ സെർവർ ഈ ഒരു ക്ലയന്റിന് മറുപടി നൽകിയോ?" വിജയിച്ച
  [അപ്‌സ്ട്രീം കോൺഫോർമൻസ്](https://github.com/modelcontextprotocol/conformance)
  സാഹചര്യം ഇതിന് ഉത്തരം നൽകുന്നു: "ആ സാഹചര്യം പ്രതീക്ഷിക്കുന്നതുപോലെ സെർവർ പെരുമാറുന്നുണ്ടോ?"
  Conformance v0.1.16 2026-03-27-ന് പ്രസിദ്ധീകരിച്ചു; 2026-07-28
  റിവിഷനു മുമ്പ്. അതിനാൽ നിങ്ങൾ ലക്ഷ്യമിടുന്ന റിവിഷൻ ഒരു സാഹചര്യം ഉൾക്കൊള്ളുന്നുണ്ടെന്ന് പരിശോധിക്കുക. ഈ മൂന്നിൽ ഒന്നിനും
  ഒരു പ്രത്യേക കണക്ഷൻ ഏത് റിവിഷനാണ് ഉപയോഗിച്ചതെന്ന് പറയാനാവില്ല. ട്രേസ്
  അത് വ്യക്തമാക്കുന്നു.

## ലാബ് പ്രവർത്തിപ്പിക്കുക

ഇതിൽ നിന്ന് [`solution/python`](solution/python/README.md)പിൻ ചെയ്ത SDK ഇൻസ്റ്റാൾ ചെയ്യുക
ആധുനിക പിയറും തുടർന്ന് ലെഗസി പിയറും പരീക്ഷിക്കുക:

```powershell
python -m pip install -r requirements.txt
python -W error probe_client.py --peer modern
python -W error probe_client.py --peer legacy
python -W error probe_client.py --peer legacy --allow-legacy
```

പ്രതീക്ഷിക്കുന്ന ഔട്ട്പുട്ട്:

```text
Negotiated: modern 2026-07-28 (server/discover returned a DiscoverResult)
get_forecast: ok - structured content matched the output schema {'city': 'Seattle', 'temperature_c': 21.5, 'conditions': 'sunny'}
resources/list: ok - 0 resources
Trace proves: modern 2026-07-28 (server/discover succeeded and every later request carried 2026-07-28)

DowngradeRefusedError: server/discover failed with -32601 (Method not found). The peer may be a 2025-11-25 server, but this client requires 2026-07-28 and won't fall back to initialize.
Trace proves: unproven (requests were answered, but no handshake or discovery succeeded)

Negotiated: legacy 2025-11-25 (server/discover failed with -32601 (Method not found))
get_forecast: ok - structured content matched the output schema {'city': 'Seattle', 'temperature_c': 21.5, 'conditions': 'sunny'}
resources/list: unsupported - the peer doesn't advertise the resources capability
Trace proves: legacy 2025-11-25 (initialize negotiated 2025-11-25)
```

രണ്ടാമത്തെ കമാൻഡ് ഉദ്ദേശ്യപൂർവം എക്സിറ്റ് കോഡ് 1 നൽകുന്നു. ഈ
[Python പരിഹാരം](solution/python/README.md) മറ്റ് പിയറുകളെ പട്ടികപ്പെടുത്തുന്നു: നിശ്ശബ്ദമായ ഒന്ന്, കുഴപ്പം സൃഷ്ടിക്കുന്ന ഒന്ന്, അനുമതി പിശകോടെ നിരസിക്കുന്ന ഒന്ന്.
എന്നിവ.

## പരിശോധിക്കുക

ഇതിൽ നിന്ന് `solution/python`പ്രവർത്തിപ്പിക്കുക:

```powershell
python -W error -m unittest -v test_migration
```

ഇവ പ്രതീക്ഷിക്കുക `Ran 25 tests` കൂടാതെ `OK`. സ്യൂട്ടിന് നെറ്റ്‌വർക്ക് ആവശ്യമില്ല; പരിശോധനകൾ
നിശ്ശബ്ദ പിയറിനായി കാത്തിരിക്കുമ്പോൾ ഉറങ്ങിക്കിടക്കുന്നതിനു പകരം 0.5 സെക്കൻഡ് ടൈംഔട്ട് വിജയകരമായി ഉപയോഗിക്കുന്നു. ഇത്
ഇവയും പരിശോധിക്കുന്നു:

- കമ്മിറ്റ് ചെയ്ത മുമ്പത്തെ, ശേഷമുള്ള, തിരിച്ചുപോകൽ ട്രേസുകൾ യഥാക്രമം 2025-11-25,
  2026-07-28, ഉദ്ദേശ്യപൂർവമായ തിരിച്ചുപോക്ക് എന്നിവ തെളിയിക്കുന്നു; പുതിയൊരു ക്യാപ്ചർ അവയുമായി പൊരുത്തപ്പെടുന്നു
  (`test_committed_traces_prove_old_and_new`,
  `test_fresh_captures_match_the_committed_traces`).
- SDK 2.3.0 ഒരു `x-mcp-header` അനോട്ടേഷൻ നിരസിക്കുന്നു, അത് `float` ഒരു പാരാമീറ്ററിൽ നൽകിയാൽ
  ടൂൾ രജിസ്റ്റർ ചെയ്യുമ്പോൾ (`test_x_mcp_header_is_validated_at_registration`).
  ഈ [ടൂൾസ് സ്പെസിഫിക്കേഷൻ](https://modelcontextprotocol.io/specification/2026-07-28/server/tools)
  അനോട്ടേഷൻ അനുവദിക്കുന്നത് integer, string, boolean പാരാമീറ്ററുകളിൽ മാത്രമാണ്.

ഈ [Python പരിഹാരത്തിന്റെ README](solution/python/README.md#verify) 25-ഉം
പരിശോധനകൾ തെളിയിക്കുന്ന കാര്യങ്ങളുമായി ബന്ധിപ്പിക്കുന്നു.

## സോഴ്‌സ് ഉത്ഭവം

- സ്പെസിഫിക്കേഷൻ 2026-07-28:
  [stdio പിന്നോട്ടുള്ള പൊരുത്തം](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility),
  [Streamable HTTP പിന്നോട്ടുള്ള പൊരുത്തം](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#backward-compatibility),
  [പതിപ്പിടൽ](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning),
  [ലൈഫ്‌സൈക്കിൾ](https://modelcontextprotocol.io/specification/2026-07-28/basic/lifecycle),
  [`server/discover`](https://modelcontextprotocol.io/specification/2026-07-28/server/discover),
  [ടൂളുകൾ](https://modelcontextprotocol.io/specification/2026-07-28/server/tools),
  കൂടാതെ [മാറ്റങ്ങളുടെ രേഖ](https://modelcontextprotocol.io/specification/2026-07-28/changelog).
- `modelcontextprotocol/python-sdk@v2.3.0`: `src/mcp/client/client.py`,
  `src/mcp/client/_probe.py`, `src/mcp/client/session.py`, കൂടാതെ
  `src/mcp/server/mcpserver/tools/base.py`.
  [v2.3.0 റിലീസ് കുറിപ്പുകൾ](https://github.com/modelcontextprotocol/python-sdk/releases/tag/v2.3.0)
  രജിസ്ട്രേഷൻ സമയത്തെ `x-mcp-header` സാധൂകരണം (#3620).
- TypeScript, C#, Java, Rust, Go, Ruby എന്നിവയുടെ സോഴ്‌സുകൾ ഓരോ
  [കാർഡിലും](#language-deltas).
- ഉൾപ്പെടുത്തിയിരിക്കുന്നു. `solution/python` യിലെ ഉറപ്പിച്ച പിയറുകൾ
  വയർ ബൈറ്റുകൾക്കായി സ്റ്റാൻഡേർഡ് ലൈബ്രറി മാത്രമേ ഉപയോഗിക്കുന്നുള്ളൂ; അതിനാൽ SDK അപ്‌ഗ്രേഡ് അവർ അയയ്ക്കുന്നതിനെ മാറ്റില്ല.

തിരികെ പോകുക: [മൊഡ്യൂൾ പഠനപാതയ്ക്ക്](../README.md#your-learning-path).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**അറിയിപ്പ്**:
ഈ രേഖ AI പരിഭാഷാ സേവനം [Co-op Translator](https://github.com/Azure/co-op-translator) ഉപയോഗിച്ച് പരിഭാഷപ്പെടുത്തിയതാണ്. ഞങ്ങൾ കൃത്യതയ്ക്കായി ശ്രമിക്കുന്നുവെങ്കിലും, ഓട്ടോമേറ്റഡ് പരിഭാഷകളിൽ പിഴവുകൾ അല്ലെങ്കിൽ തെറ്റായ വിവരങ്ങൾ ഉണ്ടാകാൻ സാധ്യതയുണ്ട്. അതിന്റെ സ്വാഭാവിക ഭാഷയിലുള്ള അസൽ രേഖയാണ് പ്രാമാണികമായ ഉറവിടമായി പരിഗണിക്കേണ്ടത്. നിർണായകമായ വിവരങ്ങൾക്ക്, പ്രൊഫഷണൽ മനുഷ്യ പരിഭാഷ ശുപാർശ ചെയ്യുന്നു. ഈ പരിഭാഷ ഉപയോഗിച്ച് ഉണ്ടാകുന്ന തെറ്റിദ്ധാരണകൾ അല്ലെങ്കിൽ തെറ്റായ വ്യാഖ്യാനങ്ങൾക്കായി ഞങ്ങൾ ഉത്തരവാദികളല്ല.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->