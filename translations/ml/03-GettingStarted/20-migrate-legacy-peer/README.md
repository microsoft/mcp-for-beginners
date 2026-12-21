# നവംബർ കാലത്തെ ഒരു പിയറിലേക്ക് മൈഗ്രേറ്റ് ചെയ്ത് ഏത് പ്രോട്ടോക്കോളാണ് പ്രവർത്തിച്ചതെന്ന് തെളിയിക്കുക

> ഈ പാഠം ലക്ഷ്യമിടുന്നത് [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

ഒരു SDK അപ്‌ഗ്രേഡ് ചെയ്യുന്നതുകൊണ്ട് നിങ്ങളുടെ കണക്ഷൻ ഏത് പ്രോട്ടോക്കോളാണ് ഉപയോഗിക്കുന്നതെന്ന് വ്യക്തമാകില്ല. ഒരു
2026-07-28-നായി നിർമ്മിച്ച ക്ലയന്റിന് പഴയ
സെർവറുമായി 2025-11-25 പ്രോട്ടോക്കോളിൽ തന്നെ ആശയവിനിമയം നടത്തേണ്ടിവരാം; ഒന്നും പരാജയപ്പെടുകയുമില്ല. ഈ ലാബിൽ, പഴയതും പുതിയതുമായ പിയറുകളെ പരിശോധിക്കുകയും, നിങ്ങൾ അനുവദിച്ചിട്ടുള്ളപ്പോൾ മാത്രം നവംബർ പതിപ്പിലേക്ക് മടങ്ങുകയും, പ്രവർത്തിച്ച പതിപ്പ് തെളിയിക്കുന്ന
വയർ ട്രേസ് രേഖപ്പെടുത്തുകയും
ചെയ്യുന്നു.

ഇതിനെ ഇങ്ങനെ കരുതുക: “പുതിയ ഭാഷാഭേദം അറിയാമോ?” എന്ന് ചോദിച്ചുകൊണ്ട് തുടങ്ങുന്ന ഒരു ഫോൺകോൾ. അവർ അതിൽ മറുപടി നൽകിയാൽ സംഭാഷണം തുടരാം. “അറിയാം, പക്ഷേ ഈ പതിപ്പുകൾ മാത്രം” എന്ന് പറഞ്ഞാൽ, അവയിൽ ഒന്ന് തിരഞ്ഞെടുത്ത് പുതിയ ഭാഷാഭേദം തന്നെ ഉപയോഗിക്കുക. അവർക്ക് ആശയക്കുഴപ്പമാകുകയോ മറുപടി നൽകാതിരിക്കുകയോ ചെയ്താൽ, പഴയ ഭാഷാഭേദത്തിലേക്ക് മാറുക; എന്നാൽ അതിന് നിങ്ങൾക്ക്
അനുമതിയുണ്ടെങ്കിൽ മാത്രം. “ഈ നമ്പറിലേക്ക് വിളിക്കാൻ നിങ്ങൾക്ക് അനുവാദമില്ല” എന്നാണ് അവർ പറയുന്നതെങ്കിൽ, ഭാഷാഭേദം മാറ്റരുത്. പോയി അനുമതി നേടുക.
ലേണിങ് ഒബ്ജക്റ്റീവുകൾ
2025-11-25 കണക്ഷനും 2026-07-28 കണക്ഷനും വയറിൽ താരതമ്യം ചെയ്യുക.
പരിശോധിക്കുക
കൂടാതെ സ്പെസിഫിക്കേഷൻ നിർവചിച്ച എല്ലാ ഫലങ്ങളും കൈകാര്യം ചെയ്യുക.

## മുൻവ്യവസ്ഥകൾ

- ആദ്യം പൂർത്തിയാക്കുക
- സ്റ്റേറ്റ്ലെസ് അഭ്യർത്ഥനകളും വ്യക്തമായ ഹാൻഡിലുകളും `server/discover` ഇത് പരിചയപ്പെടുത്തുന്നത്
- ഓരോ അഭ്യർത്ഥനയ്ക്കുമുള്ള
- പങ്കിട്ട
- ഈ ലാബ് വീണ്ടും ഉപയോഗിക്കുന്ന വയർ ട്രേസ്.
- ഭാഷ#യുടെ
  ഓരോന്നും ഒരേ പങ്കിട്ട വയർ ട്രാൻസ്ക്രിപ്റ്റുമായി താരതമ്യം ചെയ്യുക.

## റൺടൈം

പിൻ ചെയ്ത SDK [നിർദ്ദേശങ്ങൾ](../17-stateless-core/README.md)
പൈത്തൺ പരിഹാരം `server/discover`ടൈപ്‌സ്‌ക്രിപ്റ്റ് `_meta`ടൈപ്‌സ്‌ക്രിപ്റ്റ് പരിഹാരം
C

| പരിഹാരം | റസ്റ്റ് | റസ്റ്റ് പരിഹാരം | ജാവ |
| --- | --- | --- | --- |
| ജാവ പരിഹാരം | ലാബ് ഓഫ്‌ലൈനിലാണ്. ഓരോ പിയറും ഒരു ലോക്കൽ പ്രോസസ്സാണ്; ക്ലൗഡ് വിഭവങ്ങളോ | `mcp==2.3.0` | [ക്രെഡൻഷ്യലുകളോ ആവശ്യമില്ല. പ്രധാന ട്രാക്ക് പൈത്തണാണ്; ഫ്രീസ് ചെയ്ത പൈത്തൺ പിയറുകൾ](solution/python/README.md) |
| ഇൽ | എല്ലാ ഭാഷകൾക്കും സേവനം നൽകുന്നു. ടൈപ്‌സ്‌ക്രിപ്റ്റ്, | `@modelcontextprotocol/client` 2.4.0 | [C](solution/typescript/README.md) |
| റസ്റ്റ്, ജാവ പരിഹാരങ്ങൾ അതേ പിയറുകളെ സ്വന്തം SDK ഉപയോഗിച്ച് പ്രവർത്തിപ്പിക്കുകയും സ്വന്തം ട്രേസ്# | രേഖപ്പെടുത്തുകയും ചെയ്യുന്നു. ജാവ SDK 2.2.0-ൽ സ്വയമേവ fallback ഇല്ല; അതിനാൽ ജാവ | `ModelContextProtocol` 2.4.1 | [പരിഹാരം# downgrade വ്യക്തമായി തിരഞ്ഞെടുക്കുന്നു. ഓരോ ഭാഷയ്ക്കും ഒരു](solution/csharp/README.md) |
| മൈഗ്രേഷൻ കാർഡും ലഭിക്കും | . Go ഒരു റഫറൻസ് കുറിപ്പ് മാത്രമാണ്. | `rmcp` 3.12.1 | [പതിപ്പുകൾക്കിടയിൽ എന്താണ് മാറിയത്](solution/rust/README.md) |
| 2026-07-28 ചേഞ്ച്‌ലോഗ് | നീക്കം ചെയ്യുന്നത് | `io.modelcontextprotocol.sdk:mcp` 2.2.0 | [ഹാൻഡ്‌ഷേക്കും സെഷനുകളും](solution/java/README.md) |

SEP-2575, SEP-2567
ആണ്. വയറിൽ കാണാൻ കഴിയുന്ന മാറ്റങ്ങൾ ഇവയാണ്:
മുമ്പ് [`solution/python`](../../../../03-GettingStarted/20-migrate-legacy-peer/solution/python) ശേഷം
തുറക്കൽ#പിന്നെ
ഐച്ഛികം
പ്രോബ്
[പതിപ്പ് എവിടെയാണ് സൂക്ഷിച്ചിരിക്കുന്നത്](#language-deltas)ഓരോ കണക്ഷനിലും ഒരിക്കൽ, ഹാൻഡ്‌ഷേക്കിൽ

## ഓരോ അഭ്യർത്ഥനയിലും

സെർവർ ഐഡന്റിറ്റി [ഫലത്തിൽ](https://modelcontextprotocol.io/specification/2026-07-28/changelog)
ഫലത്തിൽ `initialize` ഓരോ കണക്ഷനും ഒരു സെഷൻ (HTTP-യിൽ)ഒന്നുമില്ല; ഓരോ അഭ്യർത്ഥനയും സ്വതന്ത്രമാണ്
ലൈഫ്‌സൈക്കിൾ

| | 2025-11-25 (ഫലങ്ങൾ) | 2026-07-28 (പ്ലെയിൻ ഫല ഒബ്ജക്റ്റുകൾ) |
| --- | --- | --- |
| കൊണ്ടുപോകുന്നത് | `initialize`പോലുള്ളവ `notifications/initialized` | ലിസ്റ്റ് ഫലങ്ങളും കൊണ്ടുപോകുന്നത് `server/discover` പോലുള്ളവയാണ് |
| പതിപ്പ് പൊരുത്തക്കേട് | സെർവർ മറുപടിയിൽ ഒരു പതിപ്പ് തിരഞ്ഞെടുക്കുന്നു | പതിപ്പിങ് `_meta` പൈത്തണിൽ സെർവർ മാറ്റം ചെറുതാണ്. |
| മാറ്റിസ്ഥാപിക്കുന്നു | `serverInfo` അതേ പ്രോസസ്സ് പഴയ ക്ലയന്റിന്റെ ഹാൻഡ്‌ഷേക്കും ഇപ്പോഴും സ്വീകരിക്കുന്നു. അതുകൊണ്ടാണ് ഒരേ സെർവർ `initialize` രണ്ടും സൃഷ്ടിച്ചത് | `io.modelcontextprotocol/serverInfo` താഴെ കാണുന്ന മുമ്പത്തെയും ശേഷത്തെയും ട്രേസുകൾ: `_meta` |
| downgrade മറഞ്ഞിരിക്കുന്നിടം ക്ലയന്റ് മാറ്റത്തിലാണ്. കൈകൊണ്ട് നിർമ്മിച്ച ലെയറുകൾ ഇപ്പോഴും | SDK 2.3.0-ൽ 2025-11-25 ഉപയോഗിക്കുന്നു. (`Mcp-Session-Id` സ്ഥിരസ്ഥിതിയായി പ്രോബ് ചെയ്യുന്നു:) | പൈത്തൺ കാർഡിൽ ([മുമ്പത്തെയും ശേഷത്തെയും പൂർണ്ണ വിവരങ്ങളുണ്ട്; കൂടാതെ](https://modelcontextprotocol.io/specification/2026-07-28/basic/lifecycle)) |
| മോഡ് പട്ടികയും പകർത്തിയ ട്രേസുകളും. | വയർ വായിക്കുക: മുമ്പ്, ശേഷം, fallback | ഇത് ലാബിന്റെ കുറിപ്പുകളോടുകൂടിയ ട്രാൻസ്ക്രിപ്റ്റാണ്. ഇതിന് അടിസ്ഥാനമായത് `resultType`ഇലുള്ള മൂന്ന് കമ്മിറ്റ് ചെയ്ത ട്രേസുകളാണ് `"complete"` (. ഓരോ)ലൈൻ അല്ലെങ്കിൽ `ttlMs` ലൈൻ എന്നത് ഒരു JSON-RPC സന്ദേശമാണ്; ചുരുക്കിയ രൂപത്തിൽ, `cacheScope` (ഫീൽഡുകൾ ഒഴിവാക്കിയിരിക്കുന്നിടത്ത് ഇത് സൂചിപ്പിക്കുന്നു.) |
| ക്ലയന്റിൽ നിന്ന് സെർവറിലേക്കുള്ളതും | സെർവറിൽ നിന്ന് ക്ലയന്റിലേക്കുള്ളതുമാണ്. | `-32022` `UnsupportedProtocolVersionError` ട്രേസ് ഫയലുകളിൽ `data.supported` ([പോലുള്ള റെക്കോർഡുകളും അടങ്ങിയിരിക്കുന്നു](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning)) |

അവ ക്ലയന്റിന്റെ കുറിപ്പുകളാണ്, വയർ സന്ദേശങ്ങളല്ല. `MCPServer` അവയെ അവഗണിച്ച് `FastMCP`സന്ദേശങ്ങൾ മാത്രം നോക്കി കാലഘട്ടം തീരുമാനിക്കുന്നു.
ഈ ട്രാൻസ്ക്രിപ്റ്റ് വായിക്കാനുള്ളതാണ്. മെഷീൻ പരിശോധിക്കുന്ന പതിപ്പ്
[`modern_peer.py`](../../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/modern_peer.py)സ്റ്റേറ്റ്ലെസ് കോർ പാഠത്തിൽ
ഉണ്ട്.

```python
from mcp.server import MCPServer

server = MCPServer("modern-weather", version="2.0.0")
```

ഏത് ഭാഷയിലുള്ള സെർവറിനോടും ഇത് വീണ്ടും പ്രവർത്തിപ്പിക്കുന്നത്
ആണ്; അതിന്റെ ഉദാഹരണം `Client` ഓരോ ഭാഷയെയും ഒരേ ട്രാൻസ്ക്രിപ്റ്റുമായി പരിശോധിക്കുക

```python
# Before: always 2025-11-25, even on SDK 2.3.0
async with stdio_client(params) as (read, write):
    async with ClientSession(read, write) as session:
        await session.initialize()

# After: probes server/discover first (mode="auto")
async with Client(params) as client:
    print(client.protocol_version)  # 2026-07-28 against modern_peer.py
```

എപ്പോൾ fallback ചെയ്യണമെന്ന് തീരുമാനിക്കുക [stdio backward-compatibility നിയമങ്ങൾ](cards/python.md) പറയുന്നത്, രണ്ട് കാലഘട്ടങ്ങളും പിന്തുണയ്ക്കുന്ന ക്ലയന്റ്
മറ്റേതെങ്കിലും അഭ്യർത്ഥനയ്ക്കു മുമ്പ്

## ഉപയോഗിച്ച് പ്രോബ് ചെയ്യണം എന്നാണ്. ഫലം ഏത് കാലഘട്ടം ഉപയോഗിക്കണമെന്ന് തീരുമാനിക്കുന്നു:

fallback
ഒരു പ്രത്യേക പിശക് കോഡിനെ ആശ്രയിച്ചാകരുത്; കാരണം പഴയ [`solution/python/traces`](../../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/traces)സെർവറുകൾ പരിചയമില്ലാത്ത പ്രീ- `→` അഭ്യർത്ഥനയ്ക്ക് “നടപ്പാക്കൽ നിർവചിച്ച `←`
പിശകുകൾ `…` പലപ്പോഴും
`→` അല്ലെങ്കിൽ `←` ഒട്ടും മറുപടി നൽകാതിരിക്കുക” എന്നിങ്ങനെ പ്രതികരിക്കാം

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

stdio `event` stdio ഫലങ്ങൾ `probe` പ്രോബ് ഫലം `negotiated`.
സ്പെക് വിധി `prove_revision()` ഈ ലാബിലെ
SDK 2.3.0

> [!TIP]
> പരിശോധന
> [`wire-transcript.json`](../../../../03-GettingStarted/17-stateless-core/wire-transcript.json) ഒരു
> ആധുനികം. പതിപ്പ് തിരഞ്ഞെടുക്കുക [`test_transcript.py`](../../../../03-GettingStarted/17-stateless-core/test_transcript.py)
> ആധുനികം
> [ആധുനികം](#check-every-language-against-one-transcript).

## b

പരസ്പരം പിന്തുണയ്ക്കുന്ന പതിപ്പുള്ള [ആധുനികം. പട്ടികയിലുള്ള പതിപ്പ് ഉപയോഗിക്കുക; fallback ചെയ്യരുത്.](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)
ആ പതിപ്പിൽ ഒരിക്കൽ വീണ്ടും ശ്രമിക്കുന്നു **ഒരിക്കൽ വീണ്ടും ശ്രമിക്കുന്നു** c `server/discover`
പരസ്പരം പിന്തുണയ്ക്കുന്ന പതിപ്പില്ല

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

ആധുനികം. fallback ചെയ്യരുത്. **ഇവയാണെങ്കിൽ ഉയർത്തുന്നു** ആധുനിക പതിപ്പുകൾ മാത്രം പട്ടികപ്പെടുത്തിയിരിക്കുന്നു; അല്ലെങ്കിൽ fallback ചെയ്യുന്നു
അല്ലെങ്കിൽ`initialize` തിരിച്ചറിയപ്പെട്ട ആധുനിക പിശകുകൾ ആധുനിക സെർവറാണെന്ന് തിരിച്ചറിയിക്കുന്നു
fallback ചെയ്യുന്നു (d `-32601` മറ്റൊരു പിശക്, അല്ലെങ്കിൽ `-32602`) അല്ലാത്ത ഫലം
([പഴയത്. fallback ചെയ്യുക.](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)).

### അനുവദിച്ചാൽ മാത്രം fallback ചെയ്യുന്നു

| fallback ചെയ്യുന്നു | അനുമതി പിശക് | ഈ ലാബ് ഉപയോഗിക്കുന്ന നടപ്പാക്കൽ നിർവചിച്ച കോഡ് `negotiate()` | കത്തിലെ അർത്ഥത്തിൽ “മറ്റേതെങ്കിലും പിശക്”; അതിനാൽ പഴയ പതിപ്പ് `mode="auto"` | ; ഒരിക്കലും fallback ചെയ്യുന്നില്ല |
| --- | --- | --- | --- | --- |
| (fallback ചെയ്യുന്നു) `DiscoverResult` | SDK കോളത്തിലെ വിവരം ലഭിച്ചത് `supportedVersions`. | ഇൽ നിന്നാണ് | L52-114 | `test_discover_success_runs_modern` |
| (. പരസ്പരം പിന്തുണയ്ക്കുന്ന പതിപ്പുണ്ടെങ്കിൽ SDK വീണ്ടും ശ്രമിക്കുന്നു) `-32022` L72-77 | കൂടാതെ | മറ്റെല്ലാ JSON-RPC പിശകുകൾക്കും അയയ്ക്കുന്നു | L80-81 | `test_unsupported_version_error_retries_without_fallback` |
| `-32022`. അതിന്റെ പ്രോബ് | ടൈംഔട്ട് | `NoMutualVersionError` | L68 `supported` അനുമതി വരി സ്പെക്കിന്റെ അക്ഷരാർത്ഥത്തിൽ നിന്ന് ലാബ് മനഃപൂർവം വ്യതിചലിക്കുന്ന ഏക ഇടമാണ്. | `test_no_mutual_version_never_falls_back` |
| `-32020` പതിപ്പിങ് പേജ് `-32021` | തിരിച്ചറിയപ്പെട്ട ആധുനിക പിശകല്ലാത്തതെല്ലാം “പഴയ സെർവറിനെ തിരിച്ചറിയിക്കുന്നു” എന്ന് പറയുന്നു. ലാബ് അനുമതി പിശകിനെ ഒരു വശത്തേക്കുമുള്ള തെളിവായി കാണാതെ | `ModernPeerError` | നിർത്തുന്നു. ക്ലയന്റിന് എപ്പോഴും ഇങ്ങനെ ചെയ്യാം: ആധുനിക പതിപ്പ് മാത്രം പിന്തുണയ്ക്കുന്ന ക്ലയന്റ് എന്തായാലും ഇവിടെ പരാജയപ്പെടും; കൂടാതെ | `test_other_modern_errors_never_fall_back` |
| (അനുമതിയില്ലാതെ അയച്ചത്) `-32601`, `-32602`അനുമതി പ്രശ്നം പരിഹരിക്കുകയുമില്ല. `DiscoverResult` | Streamable HTTP ഫലങ്ങൾ | HTTP-യിൽ, രണ്ട് കാലഘട്ടങ്ങളും പിന്തുണയ്ക്കുന്ന ക്ലയന്റ് | ആദ്യം ഒരു ആധുനിക അഭ്യർത്ഥന പരീക്ഷിക്കാം. എന്നാൽ | `test_unrecognized_legacy_replies_fall_back_when_allowed` |
| (അപ്പോൾ) ബോഡി പരിശോധിക്കണം: തിരിച്ചറിയപ്പെട്ട ആധുനിക പിശകാണെങ്കിൽ അഭ്യർത്ഥന വീണ്ടും ശ്രമിക്കുകയോ ശരിയാക്കുകയോ വേണം; ശൂന്യമോ തിരിച്ചറിയാനാകാത്തതോ ആയ ബോഡിയാണെങ്കിൽ | fallback ചെയ്യുക | Streamable HTTP | പ്രതികരണം | `test_silent_peer_times_out_then_falls_back_when_allowed` |
| ഈ ലാബ് (`-32010`പരിശോധന) | ശൂന്യ ബോഡിയുള്ള 400 | `PermissionDeniedError`പഴയ പതിപ്പാകാനുള്ള സാധ്യത. അനുവദിച്ചാൽ മാത്രം fallback ചെയ്യുന്നു. | 401 അല്ലെങ്കിൽ 403 | `test_permission_error_on_the_probe_never_falls_back` |

പഴയ പതിപ്പ് അനുവദിച്ചിട്ടുണ്ടെങ്കിലും `negotiate_auto` 5xx, 405, 3xx, അല്ലെങ്കിൽ ടൈംഔട്ട്
`mcp/client/_probe.py` (. സേവനതടസ്സം കാലഘട്ടത്തിന്റെ തെളിവല്ല.)നയ കോഡ് ഇതിനെ കൈകാര്യം ചെയ്യുന്നു; ഫ്രീസ് ചെയ്ത പിയർ ഇല്ല `-32022` (HTTP നിയമം ബോഡികളെക്കുറിച്ചാണ്.)
ഒരു `initialize` അല്ലെങ്കിൽ (എന്നിവ വരുന്നത്)ഓതറൈസേഷനിൽ നിന്നാണ്
പതിപ്പിങ്ങിൽ നിന്നല്ല; അതിനാൽ ലാബ് അവയെ കാലഘട്ടത്തിന്റെ സൂചനയായി ഒരിക്കലും കണക്കാക്കുന്നില്ല. ടൈപ്‌സ്‌ക്രിപ്റ്റ് SDK-യുടെ `DISCOVER_TIMEOUT_SECONDS = 10.0` (`mcp/client/session.py` പ്രോബ് നയവും ഇതേ തീരുമാനമെടുക്കുന്നു. SDK 2.3.0-യുടെ).

അങ്ങനെ ചെയ്യുന്നില്ല: HTTP-യിൽ,
വെറും 401 ഒരു JSON-RPC പിശകായി മാറുകയും ക്ലയന്റ് downgrade ചെയ്യുകയും ചെയ്യുന്നു.
[ആ പെരുമാറ്റം രേഖപ്പെടുത്തുന്നത്](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#backward-compatibility-with-initialization-based-versions)
ലാബ് അതിനെ എന്തുകൊണ്ട് പൊതിയുന്നു എന്ന്
നിങ്ങൾക്ക് കാണാനാണ്.
ടോക്കൺ ഇല്ലാത്തതിനാൽ സംഭവിക്കുന്ന downgrade യഥാർത്ഥ പ്രശ്നം മറയ്ക്കുന്നു. ക്ലയന്റ്
2025-11-25-ൽ കണക്റ്റ് ചെയ്ത ശേഷം പിന്നീട് പരാജയപ്പെടാം, അല്ലെങ്കിൽ കുറച്ച് സവിശേഷതകളോടെ പ്രവർത്തിക്കാം; എന്നിട്ടും `initialize` ആരും ക്രെഡൻഷ്യലുകൾ പരിശോധിക്കില്ല. കാലഘട്ടത്തെക്കുറിച്ച് ആലോചിക്കുന്നതിന് മുമ്പ്
അനുമതി പിശകുകൾ ഉയർത്തുക.

### നിശ്ശബ്ദ downgrade പരാജയപ്പെടുത്തുക

ആധുനിക ക്ലയന്റ് പഴയ സെർവറിനെ സമീപിക്കുമ്പോൾ പരാജയപ്പെടുമെന്ന് സ്പെക്കിന്റെ പൊരുത്തക്ഷമതാ മാട്രിക്സ് പറയുന്നു; ക്ലയന്റ് **ആദ്യം പ്രോബ് ചെയ്യണം, അങ്ങനെ അത്** നിശ്ചിതമായി പരാജയപ്പെടുകയും “ഉപയോക്താവിന് ചെയ്യാവുന്ന വ്യക്തമായ നടപടി നിർദേശിക്കുന്ന പിശക് കാണിക്കുകയും”
`400 Bad Request`പതിപ്പിങ്ങ് **ചെയ്യുന്നു. ലാബ് ഇത് രണ്ട് തവണ ഉറപ്പാക്കുന്നു:** കണക്റ്റ് ചെയ്യുന്ന സമയത്ത്
പഴയ പതിപ്പാണെന്ന് പ്രോബ് സൂചിപ്പിച്ചാൽ ഉയർത്തുന്നു.
ട്രേസിൽ നിന്ന്
([വയറിൽ വിജയകരമായ](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#backward-compatibility)).

| കാണുന്നില്ലെങ്കിൽ ഉയർത്തുന്നു; കൂടാതെ പിന്നീടുള്ള ഓരോ | അഭ്യർത്ഥനയും | ഇൽ വഹിച്ചിട്ടില്ലെങ്കിൽ ഉയർത്തുന്നു |
| --- | --- | --- |
| . CI ഗാർഡായി ഇത് ഉപയോഗിക്കുക. | ഇരുവശങ്ങളും പരിശോധിക്കുന്നു. | `test_http_empty_400_falls_back_only_when_allowed` |
| രണ്ടാമത്തെ ഗാർഡ് എന്തുകൊണ്ട് പ്രധാനമാണെന്ന് | `PermissionDeniedError`കാണിക്കുന്നു: | `test_http_401_and_403_never_trigger_downgrade` |
| പ്രോബ് അയയ്ക്കുന്നില്ല; അതിനാൽ | `PeerUnavailableError`SDK മറുപടി നിരസിക്കുന്നതിന് മുമ്പ് പഴയ പിയർ | പ്രവർത്തിപ്പിക്കുന്നു. ട്രേസ് കാണിക്കുന്നത് കോൾ പ്രവർത്തിച്ചു എന്നാണ്; |

അത് സൂചിപ്പിക്കുന്നു. `400` പിന്തുണയ്ക്കാത്തത് പരാജയപ്പെട്ടതല്ല `401` ഒരു പിയർ ഒരു ശേഷി പരസ്യപ്പെടുത്തുന്നില്ലെങ്കിലോ ടൂൾ പട്ടികയിൽ ഉൾപ്പെടുത്തിയിട്ടില്ലെങ്കിലോ, ലാബ് `403` അത്
[പിന്തുണയ്ക്കാത്തത് പരാജയപ്പെട്ടതല്ല](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization),
ഇരുവശങ്ങളും പരിശോധിക്കുന്നു.
എന്തുകൊണ്ടാണ് രണ്ടാമത്തെ ഗാർഡ് പ്രധാനമെന്ന് കാണിക്കുന്നു: `mode="auto"` പ്രോബ് അയയ്ക്കുന്നില്ല; അതിനാൽ
SDK മറുപടി നിരസിക്കുന്നതിന് മുമ്പ് പഴയ പിയർ
`test_sdk_auto_mode_downgrades_on_a_bare_401` പ്രവർത്തിപ്പിക്കുന്നു. ട്രേസ് കാണിക്കുന്നത് കോൾ പ്രവർത്തിച്ചു എന്നാണ്;
അത് അടയാളപ്പെടുത്തുന്നു.

> [!IMPORTANT]
> ഒരു പിയർ ശേഷി പരസ്യപ്പെടുത്താതിരിക്കുകയോ ടൂൾ പട്ടികയിൽ ഉൾപ്പെടുത്താതിരിക്കുകയോ ചെയ്യുമ്പോൾ, ലാബ്
> അത്
> പിന്തുണയ്ക്കാത്തതായി
> കണക്കാക്കുന്നു.

## പിന്തുണയ്ക്കാത്തത് പരാജയപ്പെട്ടതല്ല

അഥവാ
എന്നതിനർത്ഥം, നിങ്ങൾക്ക് അത് ഉപയോഗിക്കാനാകില്ലെന്നല്ല; അതിന് വേറൊരു കൈകാര്യം വേണം. **സെർവർ ഒരു കഴിവ് പരസ്യപ്പെടുത്തുന്നില്ലെങ്കിൽ, അത് ആവശ്യപ്പെടുന്ന ക്ലയന്റ് പരാജയപ്പെടാം; എന്നാൽ സെർവർ തെറ്റായി പ്രവർത്തിച്ചുവെന്നല്ല അതിന്റെ അർത്ഥം.** ലാബ് ഈ വ്യത്യാസം
വ്യക്തമാക്കുന്നു.
([പിന്തുണയ്ക്കാത്ത സവിശേഷതകളെ പ്രവർത്തനസമയ പിശകുകളായി കാണാതെ, പിന്തുണ ലഭ്യമല്ലെന്ന് റിപ്പോർട്ട് ചെയ്യുക.](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#backward-compatibility-with-initialization-based-versions)).
പിയർ ശേഷി പരസ്യപ്പെടുത്തുന്നില്ലെങ്കിൽ, ക്ലയന്റ് അത് ഉപയോഗിക്കില്ല; അതിനാൽ അഭ്യർത്ഥന അയയ്ക്കില്ല.

1. **പിന്തുണയ്ക്കാത്ത ടൂൾ ആവശ്യപ്പെട്ടാൽ, സെർവർക്ക് അത് കണ്ടെത്താനാവില്ലെന്ന് റിപ്പോർട്ട് ചെയ്യാം..** `negotiate(allow_legacy=False)` പ്രോട്ടോക്കോളിൽ, ശേഷിയില്ലായ്മയും പ്രവർത്തന പരാജയവും വ്യത്യസ്ത സാഹചര്യങ്ങളാണ്.
   `DowngradeRefusedError` പിന്തുണയ്ക്കാത്തത് പരാജയപ്പെട്ടതല്ല
2. **സെർവർ ഒരു ശേഷി പരസ്യപ്പെടുത്തുന്നില്ലെങ്കിൽ, അത് അഭ്യർത്ഥിക്കരുത്..** `require_modern(records)` ടൂൾ ലിസ്റ്റിൽ ഇല്ലെങ്കിൽ, അത് വിളിക്കരുത്. `SilentDowngradeError`
   അത്തരം കേസുകൾ ശരിയായി റിപ്പോർട്ട് ചെയ്യുക; മറ്റൊരു പതിപ്പിലേക്ക് മാറരുത്. `server/discover` സവിശേഷത ലഭ്യമല്ലാത്തതും പ്രവർത്തനം പരാജയപ്പെട്ടതും തമ്മിലുള്ള വ്യത്യാസം കാത്തുസൂക്ഷിക്കുക.
   പരിശോധനകൾ `2026-07-28` ഈ പാഠത്തിൽ വിശദീകരിച്ച നയങ്ങൾ നടപ്പാക്കുക. `_meta`ട്രേസ് ഉപയോഗിച്ച്

`test_client_requiring_modern_fails_loudly_on_old_peer` അഭ്യർത്ഥനകൾ തെളിയിക്കുക.
`test_sdk_pinned_mode_skips_the_probe_so_the_trace_guard_catches_it` കാലഘട്ടം
തെളിവിന്റെ അടിസ്ഥാനത്തിൽ തീരുമാനിക്കുക. `Client(mode="2026-07-28")` സ്വയം
downgrade ചെയ്യരുത്. `tools/call` അനുമതി പ്രശ്നങ്ങൾ
മുൻകൂട്ടി കൈകാര്യം ചെയ്യുക. `require_modern` ഈ

## പാഠം

പിന്തുണയ്ക്കാത്ത ശേഷികളും പരാജയപ്പെട്ട പ്രവർത്തനങ്ങളും വേർതിരിക്കാൻ നിങ്ങളെ സഹായിക്കുന്നു.
റിപ്പോർട്ട് ചെയ്യുന്നു `unsupported` ഒന്നും അയയ്ക്കുന്നില്ല. ഒരു `failed` ഫലം എന്നാൽ അഭ്യർത്ഥന
പുറത്തേക്ക് പോയെങ്കിലും എന്തോ തകരാറിലായി എന്നർത്ഥം: JSON-RPC പിശക്, `isError`അല്ലെങ്കിൽ
ഉപകരണത്തിന്റെ `outputSchema`ലംഘിക്കുന്ന ഫലം. ഈ രണ്ടിനും വ്യത്യസ്ത പരിഹാരങ്ങളാണ് വേണ്ടത്. പിന്തുണയില്ലാത്തതാണെങ്കിൽ
മറ്റൊരു മാർഗം തിരഞ്ഞെടുക്കണം. പരാജയപ്പെട്ടതാണെങ്കിൽ കാരണം അന്വേഷിക്കണം.

tools specification [tools specification](https://modelcontextprotocol.io/specification/2026-07-28/server/tools)
സെർവറുകൾ **MUST** ഔട്ട്‌പുട്ട് സ്കീമയോട് പൊരുത്തപ്പെടുന്ന ഘടനാപരമായ ഫലങ്ങൾ നൽകണമെന്ന് പറയുന്നു, കൂടാതെ ക്ലയന്റുകൾ
കൂടാതെ ക്ലയന്റുകൾ **SHOULD** അവ സാധൂകരിക്കണം. SDK 2.3.0-ൽ ഇത് സാധൂകരിക്കുന്നത്
`call_tool` (`ClientSession.validate_tool_result`, `mcp/client/session.py`
L1118) എന്നിടത്താണ്; കൂടാതെ "ഉപകരണം തിരികെ നൽകിയ ഘടനാപരമായ ഉള്ളടക്കം അസാധുവാണ്" എന്ന പിശക് ഉയർത്തുന്നു (L1154)എന്നിടത്താണ്. ലാബ് ഇതിനെ
എന്നായി റിപ്പോർട്ട് ചെയ്യുന്നു `failed`രണ്ട് കാലഘട്ടങ്ങളിലും.

| സാഹചര്യം | ഫലം | പരിശോധന |
| --- | --- | --- |
| `structuredContent` പൊരുത്തപ്പെടുന്നു `outputSchema` | `ok` | `test_structured_content_matches_the_output_schema` |
| `structuredContent` ലംഘിക്കുന്നു `outputSchema` | `failed` | `test_structured_content_that_breaks_the_schema_is_rejected` |
| resources ശേഷി ഇല്ലാത്ത പഴയ peer | `unsupported` | `test_unsupported_feature_is_reported_not_failed` |

## ഭാഷാ വ്യത്യാസങ്ങൾ

ഓരോ SDK-യും എവിടെയെങ്കിലും 2025-11-25-നെ സ്ഥിരസ്ഥിതിയായി നിലനിർത്തുന്നു; അതിനാൽ അപ്‌ഗ്രേഡ് മാത്രം ചെയ്താൽ
നിങ്ങൾ പഴയ പതിപ്പിൽ തന്നെ തുടരാം. എന്താണ് മാറ്റേണ്ടതെന്ന് ഈ പട്ടിക കാണിക്കുന്നു. ഓരോ കാർഡിലും
വിശദാംശങ്ങളും ഉറവിട വരികളും ഉണ്ട്.

| ഭാഷ | മുമ്പ് (2025-11-25 ശൈലി) | ശേഷം (2026-07-28) | പഴയതിലേക്ക് മടങ്ങാനുള്ള കെണി | ഉറവിടം | കാർഡ് |
| --- | --- | --- | --- | --- | --- |
| Python | `FastMCP`; `stdio_client` + `ClientSession` + `initialize()` | `MCPServer`; `Client(target)` സഹിതം `mode="auto"` അല്ലെങ്കിൽ `mode="2026-07-28"` | HTTP വഴിയാണെങ്കിൽ, `mode="auto"` സാധാരണ 401 വന്നാൽ പഴയ പതിപ്പിലേക്ക് മടങ്ങും; പതിപ്പ് പിൻ ചെയ്താൽ പരിശോധനയൊന്നും അയയ്ക്കില്ല | [v2-ലേക്ക് മാറൽ](https://py.sdk.modelcontextprotocol.io/migration/) | [Python](cards/python.md) |
| TypeScript | `@modelcontextprotocol/sdk` 1.x; `server.connect(new StdioServerTransport())`; `client.connect(transport)` | Client, server, core എന്നിവ 2.4.0-ലും `@modelcontextprotocol/node` 2.1.2; `serveStdio()` അല്ലെങ്കിൽ `createMcpHandler()` സഹിതം `toNodeHandler()`; `versionNegotiation: { mode: 'auto' }` | സ്ഥിരസ്ഥിതി `connect()` ഇപ്പോഴും 2025-ലെ ഹാൻഡ്‌ഷേക്ക് ആണ് | [2026-07-28 പിന്തുണ](https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/docs/migration/support-2026-07-28.md) | [TypeScript](cards/typescript.md) |
| C# | Stateful HTTP; `ProtocolVersion` മുമ്പത്തെ പതിപ്പിൽ തന്നെ തുടരുന്നു | `ProtocolVersion = "2026-07-28"` സെർവർ, ക്ലയന്റ് ഓപ്ഷനുകളിൽ; `WithHttpTransport(o => o.Stateless = true)` | പതിപ്പ് പിൻ ചെയ്യാത്ത ക്ലയന്റ് 5 സെക്കൻഡിനുശേഷം പഴയ പതിപ്പിലേക്ക് മടങ്ങും `DiscoverProbeTimeout`ഇത് തണുത്ത തുടക്കത്തിൽ നഷ്ടപ്പെടാം | [v2.0.0 റിലീസ്](https://github.com/modelcontextprotocol/csharp-sdk/releases/tag/v2.0.0) | [C#](cards/csharp.md) |
| Java | `io.modelcontextprotocol.server` കൂടാതെ `.client`പഴയ stateless സെർവർ ഉൾപ്പെടെ | `io.modelcontextprotocol.modern.server.McpServer` കൂടാതെ `.modern.client.McpClient`; Spring AI `protocol=MODERN` | പഴയ stateless പതിപ്പ് 2026-07-28 അല്ല; ക്രമീകരണം ഇല്ലെങ്കിൽ Spring AI പഴയ പതിപ്പിൽ തന്നെ തുടരും | [v2.2.0 റിലീസ്](https://github.com/modelcontextprotocol/java-sdk/releases/tag/v2.2.0) | [Java](cards/java.md) |
| Rust | `ServiceExt::serve`; `with_stateful_mode` | `serve_with_lifecycle` സഹിതം `ClientLifecycleMode::Discover` അല്ലെങ്കിൽ `Auto`; `with_legacy_session_mode(false)` | `serve()` ഇപ്പോഴും പ്രവർത്തിക്കുന്നു `initialize` | [rmcp-v3.0.0 റിലീസ്](https://github.com/modelcontextprotocol/rust-sdk/releases/tag/rmcp-v3.0.0) | [Rust](cards/rust.md) |

Go-യും Ruby-യും ഈ കോഴ്‌സിലെ പഠനപാതകളല്ല. ഇവയുടെ
[Go, Ruby റഫറൻസ് കുറിപ്പുകൾ](cards/reference-go-ruby.md) Go 1.9.0-ന്റെ
`StreamableHTTPOptions.Stateless` യും Ruby 1.13.0-ന്റെ subscription bus-ഉം വിശദീകരിക്കുന്നു.

> [!NOTE]
> ഓരോ SDK-യുടെയും ടാഗ് ചെയ്ത റിലീസ് കുറിപ്പുകളിൽനിന്നും സോഴ്‌സിൽനിന്നുമാണ് വ്യത്യാസങ്ങളുടെ വരികൾ എടുത്തത്. താഴെയുള്ള
> പൊതുവായ ട്രാൻസ്‌ക്രിപ്റ്റ് 2026-12-04-ന് എല്ലാ ഭാഷകളിലും പ്രവർത്തിപ്പിച്ചു. ഓരോ കാർഡിലും
> അത് എഴുതിയ ആൾ പരീക്ഷിച്ച മറ്റു സ്നിപ്പറ്റുകൾ സൂചിപ്പിക്കുന്നു.

### ഓരോ ഭാഷയും ഒരേ ട്രാൻസ്‌ക്രിപ്റ്റിൽ പരിശോധിക്കുക

ഓരോ ഭാഷയിലെയും stateless core സെർവർ ഒരേ ഒൻപത് ഘട്ടങ്ങളുള്ളത് വീണ്ടും പ്രവർത്തിപ്പിക്കുന്നു
[`wire-transcript.json`](../../../../03-GettingStarted/17-stateless-core/wire-transcript.json) സഹിതം
[`test_transcript.py`](../../../../03-GettingStarted/17-stateless-core/test_transcript.py). ഓരോന്നും പ്രവർത്തിപ്പിക്കുക
`03-GettingStarted/17-stateless-core/solution/<language>`:

| ഭാഷ | ഫോൾഡർ | ബിൽഡ് | ട്രാൻസ്‌ക്രിപ്റ്റ് പരിശോധന | ഇവിടെ പ്രവർത്തിപ്പിക്കുക |
| --- | --- | --- | --- | --- |
| Python | `python` | `python -m pip install -r requirements.txt` | `python -W error ..\..\test_transcript.py -- python -W error server.py` | ഉണ്ട്: `Ran 1 test`, `OK` |
| TypeScript | `typescript` | `npm ci` തുടർന്ന് `npm run build` | `python -W error ..\..\test_transcript.py -- node build\server.js` | ഉണ്ട്; stdio-യ്ക്ക് താൽക്കാലിക പരിഹാരത്തോടെ (താഴെ കാണുക) |
| C# | `dotnet` | `dotnet restore` തുടർന്ന് `dotnet build --no-restore` | `python -W error ..\..\test_transcript.py -- dotnet bin\Debug\net10.0\Stateless.dll` | ഉണ്ട്: `Ran 1 test`, `OK` |
| Java | `java` | `mvn -B -ntp clean verify` | `python -W error ..\..\test_transcript.py -- java -jar target\server.jar` | ഉണ്ട്: `Ran 1 test`, `OK` |
| Rust | `rust` | `cargo build --locked` | `python -W error ..\..\test_transcript.py -- target\debug\server` | ഉണ്ട്: `Ran 1 test`, `OK` |

കമാൻഡുകളിൽ Windows പാതകളാണ് ഉപയോഗിച്ചിരിക്കുന്നത്. macOS അല്ലെങ്കിൽ Linux-ൽ മുന്നോട്ടുള്ള സ്ലാഷുകൾ ഉപയോഗിക്കുക.
അഞ്ച് ഭാഷകൾക്കുമുള്ള അതേ ട്രാൻസ്‌ക്രിപ്റ്റ് Sample CI പ്രവർത്തിപ്പിക്കുന്നു.

ട്രാൻസ്‌ക്രിപ്റ്റിൽ ഒരു SDK വ്യതിയാനം കണ്ടെത്തി. TypeScript SDK 2.4.0-ന്റെ `serveStdio`
ആദ്യത്തെ ആധുനിക അഭ്യർത്ഥനയ്ക്കുശേഷം പ്രോട്ടോക്കോൾ പതിപ്പ് പരിശോധിക്കുന്നത് നിർത്തുന്നു; അതിനാൽ
പിന്തുണയില്ലാത്ത പതിപ്പ് സെർവറിലെത്തി; പകരം തിരികെ നൽകേണ്ടത് `-32022`ആയിരുന്നു. ഇതിന്
TypeScript പരിഹാരം ഓരോ അഭ്യർത്ഥനയിലും ലേബൽ നൽകിയ പരിശോധന ചേർക്കുന്നു. വിശദീകരണം
[TypeScript കാർഡിൽ](cards/typescript.md#known-issue-sdk-240-stdio-checks-the-version-only-while-opening)
ഉണ്ട്.

സവിശേഷതാ [ശേഷി മാട്രിക്സ്](capability-matrix.md) ഓരോ സവിശേഷതയ്ക്കും
ഭാഷയ്ക്കുമായി അത് തെളിയിക്കുന്ന പരിശോധനയും പിന്തുണയില്ലാത്തതായിരിക്കുമെന്ന് പ്രതീക്ഷിക്കുന്ന സാഹചര്യങ്ങളും സെൽ UNVERIFIED ആയതിന്റെ കാരണവും
നൽകുന്നു.

ഐച്ഛികമായ [തീയതി രേഖപ്പെടുത്തിയ വിദൂര നിരീക്ഷണം](remote-observations/README.md) കാണിക്കുന്നത്
ഈ വ്യത്യാസം എന്തുകൊണ്ട് പ്രധാനമാണെന്നതാണ്: ഡിസംബർ 5-ന് Microsoft Learn ആധുനിക
കണ്ടെത്തൽ നിരസിച്ചു; പ്രത്യേകം തിരഞ്ഞെടുത്ത പഴയ കണക്ഷൻ 2025-06-18-ൽ ഹാൻഡ്‌ഷേക്ക് നടത്തി.
ഈ രേഖകൾ കോഴ്‌സിന്റെ ജൂലൈ ലക്ഷ്യത്തെ മാറ്റുന്നില്ല. സാധാരണ ലാബ് ഓഫ്‌ലൈനിൽ തന്നെ പ്രവർത്തിക്കുന്നു.

## ടിയറുകളും ടൂളുകളും വ്യത്യസ്ത ചോദ്യങ്ങൾക്കുള്ള ഉത്തരങ്ങളാണ്

- **SDK ടിയറുകൾ.** SDK [പട്ടികയിൽ](https://modelcontextprotocol.io/docs/sdk),
  Rust-ഉം Ruby-യും Tier 1-ലും Java Tier 2-ലുമാണ്. ഒരു ടിയർ
  എക്സ്റ്റൻഷൻ പിന്തുണ ഉറപ്പുനൽകുന്നില്ല: [SDK ടിയറുകളുടെ പേജ്](https://modelcontextprotocol.io/community/sdk-tiers)
  Tasks പോലുള്ള എക്സ്റ്റൻഷനുകൾ "ഒരു ടിയറിനും നിർബന്ധമല്ല" എന്ന് പറയുന്നു.
- **മൂന്ന് പരിശോധനകൾ, മൂന്ന് ചോദ്യങ്ങൾ.** ഒരു പാക്കേജ് പുനഃസ്ഥാപിക്കൽ "പിൻ ചെയ്ത
  പതിപ്പുകൾ പരിഹരിക്കപ്പെടുന്നുണ്ടോ?" എന്നതിന് ഉത്തരം നൽകുന്നു. ഒരു [Inspector 2.18.0](https://github.com/modelcontextprotocol/inspector/releases/tag/2.18.0)
  വിജയം "ഈ സെർവർ ഈ ഒരു ക്ലയന്റിന് മറുപടി നൽകിയോ?" എന്നതിന് ഉത്തരം നൽകുന്നു. വിജയിച്ച
  [അപ്‌സ്ട്രീം അനുസരണ](https://github.com/modelcontextprotocol/conformance)
  സാഹചര്യം "ആ സാഹചര്യം പ്രതീക്ഷിക്കുന്ന രീതിയിൽ സെർവർ പെരുമാറുന്നുണ്ടോ?" എന്നതിന് ഉത്തരം നൽകുന്നു.
  Conformance v0.1.16 പ്രസിദ്ധീകരിച്ചത് 2026-03-27-നാണ്; 2026-07-28
  പതിപ്പിന് മുമ്പ്. അതിനാൽ നിങ്ങൾ ലക്ഷ്യമിടുന്ന പതിപ്പിനെ ഒരു സാഹചര്യം ഉൾക്കൊള്ളുന്നുണ്ടെന്ന് പരിശോധിക്കുക. ഈ മൂന്ന് കാര്യങ്ങളിൽ ഒന്നും
  ഒരു നിർദ്ദിഷ്ട കണക്ഷൻ ഏത് പതിപ്പാണ് ഉപയോഗിച്ചതെന്ന് അറിയിക്കില്ല. അത് ട്രേസ്
  ചെയ്യും.

## ലാബ് പ്രവർത്തിപ്പിക്കുക

ഇതിൽനിന്ന് [`solution/python`](solution/python/README.md)പിൻ ചെയ്ത SDK ഇൻസ്റ്റാൾ ചെയ്യുക
ആധുനിക peer പരീക്ഷിച്ചശേഷം പഴയതും പരീക്ഷിക്കുക:

```powershell
python -m pip install -r requirements.txt
python -W error probe_client.py --peer modern
python -W error probe_client.py --peer legacy
python -W error probe_client.py --peer legacy --allow-legacy
```

പ്രതീക്ഷിക്കുന്ന ഔട്ട്‌പുട്ട്:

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

രണ്ടാമത്തെ കമാൻഡ് ഉദ്ദേശ്യപൂർവം എക്സിറ്റ് കോഡ് 1-ൽ അവസാനിക്കുന്നു. ഈ
[Python പരിഹാരം](solution/python/README.md) മറുപടിയൊന്നും നൽകാത്തത്, കുഴപ്പം നിറഞ്ഞത്, അനുമതി പിശകോടെ നിരസിക്കുന്നത് എന്നിങ്ങനെയുള്ള മറ്റു peer-ുകളെയും
വിവരിക്കുന്നു.

## പരിശോധിക്കുക

ഇതിൽനിന്ന് `solution/python`പ്രവർത്തിപ്പിക്കുക:

```powershell
python -W error -m unittest -v test_migration
```

പ്രതീക്ഷിക്കുക `Ran 25 tests` കൂടാതെ `OK`. സ്യൂട്ടിന് നെറ്റ്‌വർക്ക് ആവശ്യമില്ല; പരിശോധനകൾ
മറുപടിയില്ലാത്ത peer-നായി കാത്തിരിക്കുമ്പോൾ ഉറങ്ങിക്കിടക്കുന്നതിനുപകരം 0.5 സെക്കൻഡ് സമയപരിധി കടന്നാൽ വിജയിക്കുന്നു. ഇത്
ഇവയും പരിശോധിക്കുന്നു:

- കമ്മിറ്റ് ചെയ്ത before, after, fallback ട്രേസുകൾ 2025-11-25,
  2026-07-28, ഉദ്ദേശ്യപൂർവമുള്ള പഴയ പതിപ്പിലേക്കുള്ള മടക്കം എന്നിവ തെളിയിക്കുന്നു; പുതിയൊരു ക്യാപ്‌ചറും ഇവയോട് പൊരുത്തപ്പെടുന്നു
  (`test_committed_traces_prove_old_and_new`,
  `test_fresh_captures_match_the_committed_traces`).
- SDK 2.3.0 നിരസിക്കുന്നത് `x-mcp-header` ഒരു annotation `float` ഒരു parameter-ൽ ഉള്ളപ്പോൾ
  നിങ്ങൾ tool രജിസ്റ്റർ ചെയ്യുമ്പോൾ (`test_x_mcp_header_is_validated_at_registration`).
  tools specification [tools specification](https://modelcontextprotocol.io/specification/2026-07-28/server/tools)
  ആ annotation integer, string, boolean parameter-ുകളിൽ മാത്രമേ അനുവദിക്കുന്നുള്ളൂ.

Python പരിഹാരത്തിന്റെ [README](solution/python/README.md#verify) എല്ലാ 25
പരിശോധനകളും തെളിയിക്കുന്ന കാര്യങ്ങളുമായി ബന്ധിപ്പിക്കുന്നു.

## ഉറവിടങ്ങളുടെ തെളിവുകൾ

- സ്പെസിഫിക്കേഷൻ 2026-07-28:
  [stdio പിന്നോട്ടുള്ള പൊരുത്തക്ഷമത](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility),
  [Streamable HTTP പിന്നോട്ടുള്ള പൊരുത്തക്ഷമത](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#backward-compatibility),
  [പതിപ്പുനിർണ്ണയം](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning),
  [ജീവിതചക്രം](https://modelcontextprotocol.io/specification/2026-07-28/basic/lifecycle),
  [`server/discover`](https://modelcontextprotocol.io/specification/2026-07-28/server/discover),
  [ടൂളുകൾ](https://modelcontextprotocol.io/specification/2026-07-28/server/tools),
  കൂടാതെ [മാറ്റങ്ങളുടെ രേഖ](https://modelcontextprotocol.io/specification/2026-07-28/changelog).
- `modelcontextprotocol/python-sdk@v2.3.0`: `src/mcp/client/client.py`,
  `src/mcp/client/_probe.py`, `src/mcp/client/session.py`യും
  `src/mcp/server/mcpserver/tools/base.py`യും. v2.3.0 റിലീസ് കുറിപ്പുകൾ രജിസ്ട്രേഷൻ സമയത്തെ
  [v2.3.0 റിലീസ് കുറിപ്പുകൾ](https://github.com/modelcontextprotocol/python-sdk/releases/tag/v2.3.0)
  സാധൂകരണം `x-mcp-header` എന്ന് വിവരിക്കുന്നു (#3620).
- TypeScript, C#-ന്റെയും Java, Rust, Go, Ruby എന്നിവയുടെയും സോഴ്‌സുകൾ ഓരോ
  [കാർഡിലും](#language-deltas).
- ൽ ഉള്ള ഫ്രീസ് ചെയ്ത peer-ുകൾ `solution/python` വയർ ബൈറ്റുകൾക്കായി സ്റ്റാൻഡേർഡ് ലൈബ്രറി മാത്രം ഉപയോഗിക്കുന്നു; അതിനാൽ SDK അപ്‌ഗ്രേഡ് അവ അയയ്ക്കുന്ന ഉള്ളടക്കം മാറ്റില്ല.
  അതിനാൽ SDK അപ്‌ഗ്രേഡ് അവ അയയ്ക്കുന്ന ഉള്ളടക്കം മാറ്റില്ല.

മടങ്ങുക: [മൊഡ്യൂളിന്റെ പഠനപാത](../README.md#your-learning-path).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**അറിയിപ്പ്**:
ഈ രേഖ AI പരിഭാഷാ സേവനം [Co-op Translator](https://github.com/Azure/co-op-translator) ഉപയോഗിച്ച് പരിഭാഷപ്പെടുത്തിയതാണ്. ഞങ്ങൾ കൃത്യതയ്ക്കായി ശ്രമിക്കുന്നുവെങ്കിലും, ഓട്ടോമേറ്റഡ് പരിഭാഷകളിൽ പിഴവുകൾ അല്ലെങ്കിൽ തെറ്റായ വിവരങ്ങൾ ഉണ്ടാകാൻ സാധ്യതയുണ്ട്. അതിന്റെ സ്വാഭാവിക ഭാഷയിലുള്ള അസൽ രേഖയാണ് പ്രാമാണികമായ ഉറവിടമായി പരിഗണിക്കേണ്ടത്. നിർണായകമായ വിവരങ്ങൾക്ക്, പ്രൊഫഷണൽ മനുഷ്യ പരിഭാഷ ശുപാർശ ചെയ്യുന്നു. ഈ പരിഭാഷ ഉപയോഗിച്ച് ഉണ്ടാകുന്ന തെറ്റിദ്ധാരണകൾ അല്ലെങ്കിൽ തെറ്റായ വ്യാഖ്യാനങ്ങൾക്കായി ഞങ്ങൾ ഉത്തരവാദികളല്ല.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->