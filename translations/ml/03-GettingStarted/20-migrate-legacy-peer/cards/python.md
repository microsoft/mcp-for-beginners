# Python മൈഗ്രേഷൻ കാർഡ്

> ഈ പാഠം ലക്ഷ്യമിടുന്നത് [MCP സ്പെസിഫിക്കേഷൻ 2026-07-28 ആണ്](https://modelcontextprotocol.io/specification/2026-07-28).

SDK 1.x-ൽ നിന്ന് Python MCP സെർവറും ക്ലയന്റും മാറ്റാൻ ഈ കാർഡ് ഉപയോഗിക്കുക
(2025-11-25-നും അതിന് മുമ്പും) MCP Python SDK 2.3.0-ലേക്ക് (2026-07-28). Python ആണ്
ലാബിലെ പ്രവർത്തിപ്പിക്കാവുന്ന ട്രാക്ക്. ഇവിടെയുള്ള എല്ലാ സ്നിപ്പറ്റുകളും ട്രേസുകളും പ്രവർത്തിപ്പിച്ചത് `mcp==2.3.0`
Python 3.13-ലാണ്. ഔദ്യോഗിക ഗൈഡ്
[v2-ലേക്ക് മൈഗ്രേറ്റ് ചെയ്യൽ](https://py.sdk.modelcontextprotocol.io/migration/).

## സെർവർ: `FastMCP` ആയിത്തീരുന്നു `MCPServer`

ഗൈഡിലെ
[FastMCP-നെ MCPServer എന്ന് പുനർനാമകരണം ചെയ്തു](https://py.sdk.modelcontextprotocol.io/migration/#fastmcp-renamed-to-mcpserver)
വിഭാഗം പുനർനാമകരണം വിശദീകരിക്കുന്നു. ഇനി `mcp.server.fastmcp` പാക്കേജ് നിലവിലില്ല
2.3.0.

```python
# Before: SDK 1.x
from mcp.server.fastmcp import FastMCP

server = FastMCP("modern-weather")
```

```python
# After: SDK 2.3.0 (solution/python/modern_peer.py)
from mcp.server import MCPServer

server = MCPServer("modern-weather", version="2.0.0")
```

ഒരു ടൂളിനുള്ളിൽ, `ctx.fastmcp` ഇപ്പോൾ `ctx.mcp_server`. നിങ്ങളുടെ `@server.tool()`
ഫംഗ്ഷനുകൾക്ക് മറ്റൊരു മാറ്റവുമില്ല. stdio-യിൽ, `server.run()` മറുപടി നൽകുന്നത്
`server/discover` ഓരോ അഭ്യർത്ഥനയ്ക്കുമുള്ള `_meta` 2026-07-28-നുള്ളതും, ഇപ്പോഴും സ്വീകരിക്കുന്നതും
ഒരു `initialize` പഴയ ക്ലയന്റിൽ നിന്നുള്ള ഹാൻഡ്‌ഷേക്ക്. അതുകൊണ്ടാണ് ഒരേ പ്രോസസിന് താഴെ കാണുന്ന പഴയതും പുതിയതുമായ ട്രേസുകൾ രണ്ടും സൃഷ്ടിക്കാനാകുന്നത്.
താഴെ കാണുന്ന പഴയതും പുതിയതുമായ ട്രേസുകൾ രണ്ടും സൃഷ്ടിക്കാനാകുന്നത്.

## ക്ലയന്റ്: വ്യക്തമായ ലെയറിംഗ് മാറി `Client(target)`

1.x-ൽ, മൂന്ന് ലെയറുകൾ നിങ്ങൾ സ്വയം സൃഷ്ടിച്ചു: ഒരു ട്രാൻസ്‌പോർട്ട്, ഒരു സെഷൻ, ഒരു
`initialize` ഹാൻഡ്‌ഷേക്ക്. ആ ലെയറിംഗ് 2.3.0-ലും പ്രവർത്തിക്കുന്നു; അത് ഇപ്പോഴും സംസാരിക്കുന്നത്
2025-11-25-നോടാണ്. ലാബിൽ പഴയ ട്രേസ് പകർത്തുന്നത് ഇങ്ങനെയാണ് (`capture_before` ൽ
`probe_client.py`).

```python
# Before: explicit transport, session, and handshake
from mcp import ClientSession, StdioServerParameters, stdio_client

params = StdioServerParameters(command="python", args=["modern_peer.py"])
async with stdio_client(params) as (read, write):
    async with ClientSession(read, write) as session:
        init = await session.initialize()  # always 2025-11-25 here
        result = await session.call_tool("get_forecast", {"city": "Seattle"})
```

2.3.0-ൽ, `Client` മൂന്ന് ലെയറുകളും കൈകാര്യം ചെയ്യുകയും പ്രോട്ടോക്കോൾ തിരഞ്ഞെടുക്കുകയും ചെയ്യുന്നത് `mode`
([ക്ലയന്റ് സ്വതവേ mode='auto' ഉപയോഗിക്കുന്നു](https://py.sdk.modelcontextprotocol.io/migration/#client-defaults-to-modeauto)):

```python
# After: one object, and you choose how it negotiates
from mcp import Client, StdioServerParameters

params = StdioServerParameters(command="python", args=["modern_peer.py"])
async with Client(params) as client:  # mode="auto"
    result = await client.call_tool("get_forecast", {"city": "Seattle"})
    print(client.protocol_version, result.structured_content)
```

| `mode` | ആദ്യം വയറിൽ പോകുന്നത് | ഇതുമായി താരതമ്യപ്പെടുത്തുമ്പോൾ `modern_peer.py` |
| --- | --- | --- |
| `"auto"` (സ്വതവേയുള്ളത്) | `server/discover`. പഴയ രീതിയിലുള്ള മറുപടി ലഭിച്ചാൽ, ഇതിലേക്ക് മടങ്ങുന്നു `initialize`. | `2026-07-28` |
| `"2026-07-28"` | ഒന്നുമില്ല. ഒരു പ്രോബ് നടത്താതെ തന്നെ ക്ലയന്റ് പതിപ്പ് സ്വീകരിക്കുന്നു. | `2026-07-28` |
| `"legacy"` | `initialize`, 1.x-ലെപ്പോലെ ബൈറ്റ്-ടു-ബൈറ്റ്. | `2025-11-25` |

മൂന്നാം കോളത്തിൽ പ്രിന്റ് ചെയ്തിരിക്കുന്നത് `client.protocol_version` പ്രവർത്തിപ്പിച്ചതിൽ നിന്ന്
ഓരോ മോഡിലും സ്നിപ്പറ്റ്. ആ `mode` ഫീൽഡും അതിന്റെ ഡോക്‌സ്ട്രിങ്ങും ഇവിടെയുണ്ട്
`mcp/client/client.py` L335-342-ൽ, കൂടാതെ `Client.__aenter__` (L452-475) അതിനെ ആശ്രയിച്ചാണ് ബ്രാഞ്ച് ചെയ്യുന്നത്:
അതിനെ ആശ്രയിച്ചാണ് ബ്രാഞ്ച് ചെയ്യുന്നത്: `"legacy"` വിളിക്കുന്നു `initialize`, `"auto"` വിളിക്കുന്നു `negotiate_auto`, കൂടാതെ ഒരു
പിൻ ചെയ്യുന്നത് വിളിക്കുന്നു `adopt` പ്രോബ് ഒന്നുമില്ലാതെ (L467-ൽ).

### വിശ്വസിക്കുന്നതിന് മുമ്പ് അറിയേണ്ട രണ്ട് സ്വതവേയുള്ള പെരുമാറ്റങ്ങൾ

- **`mode="auto"` മിക്കവാറും ഏത് പിശകുണ്ടായാലും തിരികെ പോകുന്നു.** `negotiate_auto`
  (`mcp/client/_probe.py` L52-114-ൽ) വിളിക്കുന്നു `initialize()` ഓരോ JSON-RPC
  പരസ്പര പൊരുത്തമുള്ള പതിപ്പ് ഇല്ലാത്ത -32022 ഒഴികെയുള്ള പിശക് (L71-81-ൽ). HTTP-യിൽ,
  ട്രാൻസ്‌പോർട്ട് സാധാരണ 401-നെ JSON-RPC പിശകാക്കി മാറ്റുന്നു; അതിനാൽ ടോക്കൺ ഇല്ലാത്തത്
  കണക്ഷനെ താഴ്ന്ന പതിപ്പിലേക്ക് മാറ്റുന്നു. ടെസ്റ്റ്
  `test_sdk_auto_mode_downgrades_on_a_bare_401` അത് രേഖപ്പെടുത്തുന്നു. ലാബിലെ
  `negotiate()` കൂടുതൽ കർശനമാണ്: അനുമതി പിശകോ HTTP 401/403-ഓ ഒരിക്കലും തിരഞ്ഞെടുക്കില്ല
  ഒരു കാലഘട്ടം.
- **ഒരു പിൻ ചെയ്ത പതിപ്പ് `mode` പ്രോബ് അയയ്ക്കുന്നില്ല.** പരിശോധിക്കാത്ത പഴയ സെർവറിനെ സമീപിക്കുമ്പോൾ
  ക്കായി `initialize`ആദ്യ അഭ്യർത്ഥന നിങ്ങളുടെ യഥാർഥ `tools/call`ആണ്, പഴയ
  സെർവർ അത് പ്രവർത്തിപ്പിക്കുന്നു. ഫലം ഇല്ലാത്തതിനാൽ SDK പിന്നീട് മറുപടി നിരസിക്കുന്നു
  ഒരു `resultType`. ടെസ്റ്റ്
  `test_sdk_pinned_mode_skips_the_probe_so_the_trace_guard_catches_it` കാണിക്കുന്നത്
  ക്ലയന്റിന് കാര്യം മനസ്സിലാകുന്നതിന് മുമ്പ് കോൾ പ്രവർത്തിച്ചുവെന്നാണ്. പാർശ്വഫലങ്ങൾ പ്രധാനമാണെങ്കിൽ, ആദ്യം പ്രോബ് ചെയ്യുക
  ഉപയോഗിച്ച് `negotiate()` ഈ ലാബിൽ, അല്ലെങ്കിൽ ഉപയോഗിക്കുക `mode="auto"` നിങ്ങളുടെ സ്വന്തം പ്രാമാണീകരണ
  കൈകാര്യം ചെയ്യലോടെ.

ഇതിലെ പ്രോബ് സമയപരിധി `mode="auto"` ആണ് `DISCOVER_TIMEOUT_SECONDS = 10.0`
(`mcp/client/session.py` L68-ൽ). ഇത് `Client` ആർഗ്യുമെന്റ് അല്ല; അതിനാൽ ലാബിലെ
`negotiate()` പകരം സ്വീകരിക്കുന്നത് `probe_timeout` ആണ്, കൂടാതെ ടെസ്റ്റുകൾക്ക് 0.5 സെക്കൻഡ് നൽകുന്നു.

## പകർത്തിയ ട്രേസ്

ഇതേ `get_forecast` കോൾ അതേ `modern_peer.py`നെതിരെ,
കമ്മിറ്റ് ചെയ്ത ട്രേസുകളിൽ നിന്ന്. വരികൾ ചുരുക്കിയത് `…`.

**മുമ്പ്** (`traces/before-2025-11-25.jsonl`): ആദ്യം ഒരു ഹാൻഡ്‌ഷേക്ക്, തുടർന്ന് സാധാരണ അഭ്യർത്ഥനകൾ.

```json
{"seq": 1, "dir": "client->server", "message": {"jsonrpc": "2.0", "id": 1, "method": "initialize", "params": {"protocolVersion": "2025-11-25", "capabilities": {}, "clientInfo": {"name": "migration-lab", "version": "1.0.0"}}}}
{"seq": 2, "dir": "server->client", "message": {"jsonrpc": "2.0", "id": 1, "result": {"capabilities": {…}, "protocolVersion": "2025-11-25", "serverInfo": {"name": "modern-weather", "version": "2.0.0"}}}}
{"seq": 3, "dir": "client->server", "message": {"jsonrpc": "2.0", "method": "notifications/initialized"}}
{"seq": 7, "dir": "client->server", "message": {"jsonrpc": "2.0", "id": 3, "method": "tools/call", "params": {"name": "get_forecast", "arguments": {"city": "Seattle"}}}}
{"seq": 8, "dir": "server->client", "message": {"jsonrpc": "2.0", "id": 3, "result": {"content": […], "isError": false, "structuredContent": {"city": "Seattle", "temperature_c": 21.5, "conditions": "sunny"}}}}
```

**ശേഷം** (`traces/after-2026-07-28.jsonl`): ആദ്യം ഒരു പ്രോബ്, തുടർന്ന് എല്ലാ അഭ്യർത്ഥനകളും
സ്വന്തമായ `_meta`ഉൾക്കൊള്ളുന്നു, ഓരോ ഫലത്തിനും ഒരു `resultType`.

```json
{"seq": 2, "dir": "client->server", "message": {"jsonrpc": "2.0", "id": 1, "method": "server/discover", "params": {"_meta": {"io.modelcontextprotocol/protocolVersion": "2026-07-28", "io.modelcontextprotocol/clientInfo": {"name": "migration-lab", "version": "1.0.0"}, "io.modelcontextprotocol/clientCapabilities": {}}}}}
{"seq": 3, "dir": "server->client", "message": {"jsonrpc": "2.0", "id": 1, "result": {"cacheScope": "private", "capabilities": {…}, "resultType": "complete", "supportedVersions": ["2026-07-28"], "ttlMs": 0, "_meta": {"io.modelcontextprotocol/serverInfo": {"name": "modern-weather", "version": "2.0.0"}}}}}
{"seq": 7, "dir": "client->server", "message": {"jsonrpc": "2.0", "id": 3, "method": "tools/call", "params": {"name": "get_forecast", "arguments": {"city": "Seattle"}, "_meta": {"io.modelcontextprotocol/protocolVersion": "2026-07-28", …}}}}
{"seq": 8, "dir": "server->client", "message": {"jsonrpc": "2.0", "id": 3, "result": {"content": […], "isError": false, "resultType": "complete", "structuredContent": {"city": "Seattle", "temperature_c": 21.5, "conditions": "sunny"}, "_meta": {…}}}}
```

പുനർനാമകരണം ചെയ്ത ഇംപോർട്ടുകളിൽ ഇതൊന്നും കാണാനാകില്ല. ട്രേസിൽ കാണാം: ഇല്ല `initialize`, ഇല്ല
`notifications/initialized`, കൂടാതെ ഓരോ അഭ്യർത്ഥനയിലും ഒരു പതിപ്പുണ്ട്. `prove_revision()`
ലെ `probe_client.py` ഒരു ട്രേസ് വായിച്ച് നൽകുന്നത് `legacy 2025-11-25` ആണ്
ആദ്യ ഫയലിനും `modern 2026-07-28` രണ്ടാമത്തേതിന്
`test_committed_traces_prove_old_and_new` ഇത് പരിശോധിക്കുന്നു, കൂടാതെ
`test_fresh_captures_match_the_committed_traces` പുതിയൊരു പകർപ്പ്
കമ്മിറ്റ് ചെയ്ത ഫയലുകളിൽ നിന്ന് വ്യത്യസ്തമാണെങ്കിൽ പരാജയപ്പെടുന്നു.

## SDK 2.3 പരിശോധനകൾ `x-mcp-header` ഒരു ടൂൾ രജിസ്റ്റർ ചെയ്യുമ്പോൾ

2026-07-28-ലെ ടൂളുകൾക്കായുള്ള പേജ് പറയുന്നത് `x-mcp-header` "ഇവയ്ക്ക് മാത്രമേ പ്രയോഗിക്കാവൂ
പ്രിമിറ്റീവ് തരങ്ങളുള്ള പാരാമീറ്ററുകൾക്ക് (integer, string, boolean)തരത്തിലുള്ള പാരാമീറ്ററുകൾ
അനുവദനീയമല്ല" എന്നാണ്
([ടൂൾ നിർവചനങ്ങൾ](https://modelcontextprotocol.io/specification/2026-07-28/server/tools)).
2.3.0 മുതൽ, ക്ലയന്റ്
വിളിക്കുമ്പോഴല്ല, ടൂൾ രജിസ്റ്റർ ചെയ്യുമ്പോഴാണ് SDK ഇത് നടപ്പാക്കുന്നത്. 2.3.0-ന്റെ
[റിലീസ് കുറിപ്പുകൾ](https://github.com/modelcontextprotocol/python-sdk/releases/tag/v2.3.0)
പറയുന്നത് `@mcp.tool()`, `add_tool`ആണ്, കൂടാതെ `Tool.from_function` ഉയർത്തുന്നു
`InvalidSignature` (PR #3620)ൽ. ഇൻസ്റ്റാൾ ചെയ്ത SDK-യിൽ, ആ raise ഇവിടെയാണ്
`mcp/server/mcpserver/tools/base.py` L109-ൽ, നിയമങ്ങൾ L191-232-ലുമാണ്.
`mcp/shared/inbound.py` ഇത് തെളിയിക്കുന്നു:

```python
from typing import Annotated

from pydantic import Field

@server.tool()  # raises InvalidSignature: ... invalid x-mcp-header annotation ...
def by_number(region: Annotated[float, Field(json_schema_extra={"x-mcp-header": "Region"})]) -> str:
    return str(region)
```

`test_x_mcp_header_is_validated_at_registration` തെളിയിക്കുന്നു: `float`
പാരാമീറ്റർ ഡെക്കറേറ്ററിൽ പിശക് ഉയർത്തുന്നു; അതേ അനോട്ടേഷൻ ഒരു `str`
പാരാമീറ്ററിൽ രജിസ്റ്റർ ചെയ്യുന്നു. 1.x സെർവറിൽ ഹെഡർ അനോട്ടേഷൻ ഉള്ള `float`,
`str | None`അറേ, ലിസ്റ്റ്, അല്ലെങ്കിൽ enum പാരാമീറ്റർ ഉണ്ടായിരുന്നെങ്കിൽ, ഇപ്പോൾ ഇംപോർട്ട് സമയത്ത് തന്നെ അത് പരാജയപ്പെടും. ഐച്ഛിക ഹെഡറിനായി, റിലീസ് കുറിപ്പുകൾ നൽകുന്നത്
ആണ്
`Annotated[str | None, WithJsonSchema({"type": "string", "x-mcp-header": "Region"})] = None`.

## നിങ്ങൾ നേരിടാനിടയുള്ള മറ്റ് പുനർനാമകരണങ്ങൾ

ഇതിൽ നിന്ന് [മൈഗ്രേഷൻ ഗൈഡ്](https://py.sdk.modelcontextprotocol.io/migration/):

- `McpError` ഇപ്പോൾ ഇതാണ് `MCPError`
  ([McpError-ന്റെ പുതിയ പേര്](https://py.sdk.modelcontextprotocol.io/migration/#mcperror-renamed-to-mcperror)).
- `streamablehttp_client` നീക്കം ചെയ്തു. ഉപയോഗിക്കുക `streamable_http_client`, അല്ലെങ്കിൽ ഒരു
  URL സ്ട്രിംഗ് നൽകുക `Client`
  ([streamablehttp_client നീക്കം ചെയ്തു](https://py.sdk.modelcontextprotocol.io/migration/#streamablehttp_client-removed)).
- `httpx` കൂടാതെ `httpx-sse` ഇവ ഉപയോഗിച്ച് മാറ്റിസ്ഥാപിച്ചു `httpx2`
  ([httpx2 മാറ്റം](https://py.sdk.modelcontextprotocol.io/migration/#httpx-and-httpx-sse-replaced-by-httpx2)).
- നിങ്ങളുടെ stdio വർക്ക്ഫ്ലോ സെർവർ ആരംഭിക്കുന്ന sampling, elicitation, അല്ലെങ്കിൽ
  roots എന്നിവയെ ആശ്രയിക്കുന്നുവെങ്കിൽ, നൽകണമെന്ന് ഗൈഡ് പറയുന്നു `mode="legacy"`. 2026-07-28-ലെ ഒരു കണക്ഷൻ
  അവ നിരസിക്കുന്നത് `NoBackChannelError`.

## പങ്കിട്ട ട്രാൻസ്ക്രിപ്റ്റ് പ്രവർത്തിപ്പിക്കുക

ഇതിൽ [സ്റ്റേറ്റ്ലെസ് കോർ പാഠത്തിന്](../../17-stateless-core/README.md) ഒരു
[വയർ ട്രാൻസ്ക്രിപ്റ്റ്](../../../../../03-GettingStarted/17-stateless-core/wire-transcript.json) ഓരോ
ഭാഷയിലെയും സെർവർ വീണ്ടും പ്ലേ ചെയ്യണം. ഇതിൽ നിന്ന്
`03-GettingStarted\17-stateless-core\solution\python`:

```powershell
python -m pip install -r requirements.txt
python -W error ..\..\test_transcript.py -- python -W error server.py
```

പ്രതീക്ഷിക്കുക `Ran 1 test` കൂടാതെ `OK`. ഈ കാർഡിനായി ആ ഫലം നിരീക്ഷിച്ചതാണ്.

തുടർന്ന്, ഈ ലാബിന്റെ ടെസ്റ്റ് സ്യൂട്ട് ഇവിടെ നിന്ന് പ്രവർത്തിപ്പിക്കുക
`03-GettingStarted\20-migrate-legacy-peer\solution\python` (അതിന്റെ
[README](../solution/python/README.md)):

```powershell
python -W error -m unittest -v test_migration
```

പ്രതീക്ഷിക്കുക `Ran 20 tests` കൂടാതെ `OK`.

തിരികെ പോകുക [പാഠത്തിന്റെ അവലോകനത്തിലേക്ക്](../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**അറിയിപ്പ്**:
ഈ രേഖ AI പരിഭാഷാ സേവനം [Co-op Translator](https://github.com/Azure/co-op-translator) ഉപയോഗിച്ച് പരിഭാഷപ്പെടുത്തിയതാണ്. ഞങ്ങൾ കൃത്യതയ്ക്കായി ശ്രമിക്കുന്നുവെങ്കിലും, ഓട്ടോമേറ്റഡ് പരിഭാഷകളിൽ പിഴവുകൾ അല്ലെങ്കിൽ തെറ്റായ വിവരങ്ങൾ ഉണ്ടാകാൻ സാധ്യതയുണ്ട്. അതിന്റെ സ്വാഭാവിക ഭാഷയിലുള്ള അസൽ രേഖയാണ് പ്രാമാണികമായ ഉറവിടമായി പരിഗണിക്കേണ്ടത്. നിർണായകമായ വിവരങ്ങൾക്ക്, പ്രൊഫഷണൽ മനുഷ്യ പരിഭാഷ ശുപാർശ ചെയ്യുന്നു. ഈ പരിഭാഷ ഉപയോഗിച്ച് ഉണ്ടാകുന്ന തെറ്റിദ്ധാരണകൾ അല്ലെങ്കിൽ തെറ്റായ വ്യാഖ്യാനങ്ങൾക്കായി ഞങ്ങൾ ഉത്തരവാദികളല്ല.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->