# Python മൈഗ്രേഷൻ ഗൈഡ്

> ഈ പാഠം ലക്ഷ്യമിടുന്നത് [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Python MCP സെർവറും ക്ലയന്റും SDK 1.x-ൽ നിന്ന് മാറ്റാൻ ഈ ഗൈഡ് ഉപയോഗിക്കുക
(2025-11-25-നും അതിന് മുമ്പും) MCP Python SDK 2.3.0-ലേക്ക് (2026-07-28). Python ആണ്
ലാബിന്റെ പ്രവർത്തിപ്പിക്കാവുന്ന പതിപ്പ്. ഇവിടെയുള്ള എല്ലാ സ്നിപ്പറ്റുകളും ട്രേസുകളും `mcp==2.3.0`
Python 3.13-ൽ ഉപയോഗിച്ച് പ്രവർത്തിപ്പിച്ചതാണ്. ഔദ്യോഗിക ഗൈഡ്
[v2-ലേക്ക് മൈഗ്രേറ്റ് ചെയ്യൽ](https://py.sdk.modelcontextprotocol.io/migration/).

## സെർവർ: `FastMCP` ആകുന്നു `MCPServer`

ഗൈഡിലെ
[FastMCP-നെ MCPServer എന്ന് പുനർനാമകരണം ചെയ്തു](https://py.sdk.modelcontextprotocol.io/migration/#fastmcp-renamed-to-mcpserver)
വിഭാഗമാണ് ഈ പേര് മാറ്റം നൽകുന്നത്. ഇനി `mcp.server.fastmcp` പാക്കേജ് നിലവിലില്ല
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

ഒരു ടൂളിനുള്ളിൽ, `ctx.fastmcp` ഇപ്പോൾ `ctx.mcp_server`ആണ്. നിങ്ങളുടെ `@server.tool()`
ഫംഗ്ഷനുകൾക്ക് മറ്റ് മാറ്റങ്ങളൊന്നും വേണ്ട. stdio-യിൽ, `server.run()` മറുപടി നൽകുന്നത്
`server/discover` ഓരോ അഭ്യർത്ഥനയ്ക്കുമുള്ള `_meta` 2026-07-28-നായി, അതേസമയം ഇത് സ്വീകരിക്കുന്നത്
ഒരു `initialize` പഴയ ക്ലയന്റിൽ നിന്നുള്ള ഹാൻഡ്‌ഷേക്ക്. അതിനാലാണ് ഒരേ പ്രോസസിന് താഴെ കാണുന്ന പഴയതും പുതിയതുമായ ട്രേസുകൾ
രണ്ടും സൃഷ്ടിക്കാനാകുന്നത്.

## ക്ലയന്റ്: വ്യക്തമായ ലെയറിംഗ് മാറുന്നത് `Client(target)`

1.x-ൽ, നിങ്ങൾ മൂന്ന് ലെയറുകൾ സ്വയം നിർമ്മിച്ചിരുന്നു: ഒരു ട്രാൻസ്‌പോർട്ട്, ഒരു സെഷൻ, ഒരു
`initialize` ഹാൻഡ്‌ഷേക്ക്. ആ ലെയറിംഗ് 2.3.0-ലും പ്രവർത്തിക്കുന്നു; അത് ഇപ്പോഴും സംസാരിക്കുന്നത്
2025-11-25 ആണ്. ഇങ്ങനെയാണ് ലാബ് പഴയ ട്രേസ് പകർത്തുന്നത് (`capture_before` എന്നതിൽ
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
([Client-ന്റെ ഡീഫോൾട്ട് mode='auto' ആണ്](https://py.sdk.modelcontextprotocol.io/migration/#client-defaults-to-modeauto)):

```python
# After: one object, and you choose how it negotiates
from mcp import Client, StdioServerParameters

params = StdioServerParameters(command="python", args=["modern_peer.py"])
async with Client(params) as client:  # mode="auto"
    result = await client.call_tool("get_forecast", {"city": "Seattle"})
    print(client.protocol_version, result.structured_content)
```

| `mode` | ആദ്യം വയറിലൂടെ പോകുന്നത് | ഇതുമായി താരതമ്യപ്പെടുത്തുമ്പോൾ `modern_peer.py` |
| --- | --- | --- |
| `"auto"` (ഡീഫോൾട്ട്) | `server/discover`ആണ്. ലെഗസി മറുപടി ലഭിക്കുമ്പോൾ, ഇതിലേക്ക് മടങ്ങുന്നു `initialize`. | `2026-07-28` |
| `"2026-07-28"` | ഒന്നുമില്ല. അന്വേഷണമില്ലാതെ തന്നെ ക്ലയന്റ് പതിപ്പ് സ്വീകരിക്കുന്നു. | `2026-07-28` |
| `"legacy"` | `initialize`, 1.x-ലെ പോലെ തന്നെ ബൈറ്റ്-പ്രതി-ബൈറ്റ്. | `2025-11-25` |

മൂന്നാം കോളത്തിൽ പ്രിന്റ് ചെയ്തിരിക്കുന്ന `client.protocol_version` ഓരോ മോഡിലും സ്നിപ്പറ്റ് പ്രവർത്തിപ്പിച്ചതിൽ നിന്നുള്ള
ആണ്. ഈ `mode` ഫീൽഡും അതിന്റെ ഡോക്‌സ്ട്രിങ്ങും ഇവിടെയാണ്:
`mcp/client/client.py` L335-342; കൂടാതെ `Client.__aenter__` (L452-475) ഇതിനെ അടിസ്ഥാനമാക്കിയാണ് ശാഖകൾ പ്രവർത്തിക്കുന്നത്:
അതനുസരിച്ച് `"legacy"` വിളിക്കുന്നു `initialize`, `"auto"` വിളിക്കുന്നു `negotiate_auto`, കൂടാതെ
പിൻ ചെയ്താൽ വിളിക്കുന്നത് `adopt` അന്വേഷണമില്ലാതെയാണ് (L467).

### ആശ്രയിക്കുന്നതിന് മുമ്പ് അറിഞ്ഞിരിക്കേണ്ട രണ്ട് ഡീഫോൾട്ടുകൾ

- **`mode="auto"` മിക്കവാറും ഏത് പിശകുണ്ടായാലും മടങ്ങുന്നു.** `negotiate_auto`
  (`mcp/client/_probe.py` L52-114) വിളിക്കുന്നത് `initialize()` ഓരോ JSON-RPC
  പിശകിനും; പരസ്പരം പൊരുത്തപ്പെടുന്ന പതിപ്പൊന്നുമില്ലാത്ത -32022 ഒഴികെ (L71-81). HTTP-യിൽ,
  ട്രാൻസ്‌പോർട്ട് വെറും 401-നെ JSON-RPC പിശകാക്കി മാറ്റുന്നു; അതിനാൽ ടോക്കൺ ഇല്ലെങ്കിൽ
  കണക്ഷൻ താഴ്ന്ന പതിപ്പിലേക്ക് മാറുന്നു. ടെസ്റ്റ്
  `test_sdk_auto_mode_downgrades_on_a_bare_401` അത് രേഖപ്പെടുത്തുന്നു. ലാബിലെ
  `negotiate()` കൂടുതൽ കർശനമാണ്: അനുമതി പിശകോ HTTP 401/403-ഓ ഒരിക്കലും തിരഞ്ഞെടുക്കില്ല
  ഒരു കാലഘട്ടവും.
- **പിൻ ചെയ്ത `mode` അന്വേഷണ അഭ്യർത്ഥന അയയ്ക്കുന്നില്ല.** പരിശോധിക്കാത്ത ഒരു പഴയ സെർവറുമായി ആശയവിനിമയം നടത്തുമ്പോൾ
  എന്നതിനായി `initialize`ആദ്യ അഭ്യർത്ഥന നിങ്ങളുടെ യഥാർത്ഥ `tools/call`ആണ്; പഴയ
  സെർവർ അത് പ്രവർത്തിപ്പിക്കും. ഫലം
  ഇല്ലാത്തതിനാൽ SDK പിന്നീട് മറുപടി നിരസിക്കുന്നു `resultType`ടെസ്റ്റ്
  `test_sdk_pinned_mode_skips_the_probe_so_the_trace_guard_catches_it` ഇത് കാണിക്കുന്നു
  ക്ലയന്റ് തിരിച്ചറിയുന്നതിനു മുമ്പ് കോൾ പ്രവർത്തിച്ചുവെന്ന്. പാർശ്വഫലങ്ങൾ പ്രധാനമാണെങ്കിൽ, ആദ്യം അന്വേഷിക്കുക
  ഉപയോഗിച്ച് `negotiate()` ഈ ലാബിൽ; അല്ലെങ്കിൽ ഉപയോഗിക്കുക `mode="auto"` നിങ്ങളുടെ സ്വന്തം ഓത്ത്
  കൈകാര്യം ചെയ്യലോടൊപ്പം.

ഇതിലെ അന്വേഷണ സമയപരിധി `mode="auto"` ആണ് `DISCOVER_TIMEOUT_SECONDS = 10.0`
(`mcp/client/session.py` L68). ഇത് `Client` ആർഗ്യുമെന്റല്ല; അതിനാൽ ലാബിലെ
`negotiate()` പകരം എടുക്കുന്നത് `probe_timeout` ആണ്; ടെസ്റ്റുകൾ 0.5 സെക്കൻഡ് നൽകുന്നു.

## പകർത്തിയ ട്രേസ്

ഇതേ `get_forecast` കോൾ അതേ `modern_peer.py`നെതിരെ നടത്തിയത് ഇതാ,
കമ്മിറ്റ് ചെയ്ത ട്രേസുകളിൽ നിന്ന്. വരികൾ ട്രിം ചെയ്യുന്നത് `…`.

**മുമ്പ്** (`traces/before-2025-11-25.jsonl`): ഒരു ഹാൻഡ്‌ഷേക്ക്, തുടർന്ന് വെറും അഭ്യർത്ഥനകൾ.

```json
{"seq": 1, "dir": "client->server", "message": {"jsonrpc": "2.0", "id": 1, "method": "initialize", "params": {"protocolVersion": "2025-11-25", "capabilities": {}, "clientInfo": {"name": "migration-lab", "version": "1.0.0"}}}}
{"seq": 2, "dir": "server->client", "message": {"jsonrpc": "2.0", "id": 1, "result": {"capabilities": {…}, "protocolVersion": "2025-11-25", "serverInfo": {"name": "modern-weather", "version": "2.0.0"}}}}
{"seq": 3, "dir": "client->server", "message": {"jsonrpc": "2.0", "method": "notifications/initialized"}}
{"seq": 7, "dir": "client->server", "message": {"jsonrpc": "2.0", "id": 3, "method": "tools/call", "params": {"name": "get_forecast", "arguments": {"city": "Seattle"}}}}
{"seq": 8, "dir": "server->client", "message": {"jsonrpc": "2.0", "id": 3, "result": {"content": […], "isError": false, "structuredContent": {"city": "Seattle", "temperature_c": 21.5, "conditions": "sunny"}}}}
```

**ശേഷം** (`traces/after-2026-07-28.jsonl`): ഒരു അന്വേഷണം, തുടർന്ന് ഓരോ അഭ്യർത്ഥനയും
സ്വന്തമായ `_meta`വഹിക്കുന്നു; ഓരോ ഫലത്തിനും ഒരു `resultType`.

```json
{"seq": 2, "dir": "client->server", "message": {"jsonrpc": "2.0", "id": 1, "method": "server/discover", "params": {"_meta": {"io.modelcontextprotocol/protocolVersion": "2026-07-28", "io.modelcontextprotocol/clientInfo": {"name": "migration-lab", "version": "1.0.0"}, "io.modelcontextprotocol/clientCapabilities": {}}}}}
{"seq": 3, "dir": "server->client", "message": {"jsonrpc": "2.0", "id": 1, "result": {"cacheScope": "private", "capabilities": {…}, "resultType": "complete", "supportedVersions": ["2026-07-28"], "ttlMs": 0, "_meta": {"io.modelcontextprotocol/serverInfo": {"name": "modern-weather", "version": "2.0.0"}}}}}
{"seq": 7, "dir": "client->server", "message": {"jsonrpc": "2.0", "id": 3, "method": "tools/call", "params": {"name": "get_forecast", "arguments": {"city": "Seattle"}, "_meta": {"io.modelcontextprotocol/protocolVersion": "2026-07-28", …}}}}
{"seq": 8, "dir": "server->client", "message": {"jsonrpc": "2.0", "id": 3, "result": {"content": […], "isError": false, "resultType": "complete", "structuredContent": {"city": "Seattle", "temperature_c": 21.5, "conditions": "sunny"}, "_meta": {…}}}}
```

പുനർനാമകരണം ചെയ്ത ഇംപോർട്ടുകളിൽ ഇതൊന്നും കാണാനാവില്ല. ട്രേസ് കാണിക്കുന്നത്: `initialize`ഇല്ല,
`notifications/initialized`ഇല്ല, ഓരോ അഭ്യർത്ഥനയിലും പതിപ്പുണ്ട്. `prove_revision()`
ഇൽ `probe_client.py` ഒരു ട്രേസ് വായിച്ച് നൽകുന്നത് `legacy 2025-11-25` ആണ്
ആദ്യ ഫയലിനും `modern 2026-07-28` രണ്ടാമത്തേതിന്
`test_committed_traces_prove_old_and_new` ഇത് പരിശോധിക്കുന്നു; കൂടാതെ
`test_fresh_captures_match_the_committed_traces` പുതിയൊരു പകർത്തിയ ട്രേസ്
കമ്മിറ്റ് ചെയ്ത ഫയലുകളിൽ നിന്ന് വ്യത്യസ്തമാണെങ്കിൽ പരാജയപ്പെടുന്നു.

## SDK 2.3-ലെ പരിശോധനകൾ `x-mcp-header` ഒരു ടൂൾ രജിസ്റ്റർ ചെയ്യുമ്പോൾ

2026-07-28-ലെ ടൂൾസ് പേജ് പറയുന്നത് `x-mcp-header` "ഇവയിൽ മാത്രമേ പ്രയോഗിക്കാവൂ
പ്രിമിറ്റീവ് തരങ്ങളുള്ള പരാമീറ്ററുകൾക്ക് (integer, string, boolean). ഇതിന്റെ തരമുള്ള പരാമീറ്ററുകൾ
number അനുവദനീയമല്ല"
([ടൂൾ നിർവചനങ്ങൾ](https://modelcontextprotocol.io/specification/2026-07-28/server/tools)).
2.3.0 മുതൽ, ഒരു ക്ലയന്റ്
വിളിക്കുമ്പോഴല്ല, ടൂൾ രജിസ്റ്റർ ചെയ്യുമ്പോഴാണ് SDK ഇത് നടപ്പിലാക്കുന്നത്. ഇതിലെ
[2.3.0 റിലീസ് കുറിപ്പുകൾ](https://github.com/modelcontextprotocol/python-sdk/releases/tag/v2.3.0)
പറയുന്നത് `@mcp.tool()`, `add_tool`എന്നും `Tool.from_function` ഉയർത്തുന്നത്
`InvalidSignature` (PR #3620)ആണെന്നുമാണ്. ഇൻസ്റ്റാൾ ചെയ്ത SDK-യിൽ, ഈ raise ഉള്ളത്
`mcp/server/mcpserver/tools/base.py` L109-ലും നിയമങ്ങൾ
`mcp/shared/inbound.py` L191-232-ലുമാണ്.

```python
from typing import Annotated

from pydantic import Field

@server.tool()  # raises InvalidSignature: ... invalid x-mcp-header annotation ...
def by_number(region: Annotated[float, Field(json_schema_extra={"x-mcp-header": "Region"})]) -> str:
    return str(region)
```

`test_x_mcp_header_is_validated_at_registration` ഇത് തെളിയിക്കുന്നു: `float`
പരാമീറ്റർ ഡെക്കറേറ്ററിൽ തന്നെ പിശക് ഉയർത്തുന്നു; അതേ അനോട്ടേഷനുള്ള `str`
പരാമീറ്റർ രജിസ്റ്റർ ചെയ്യുന്നു. 1.x സെർവറിൽ ഒരു ഹെഡർ അനോട്ടേഷൻ ഉണ്ടായിരുന്നെങ്കിൽ `float`,
`str | None`പട്ടികയോ enum തരത്തിലുള്ള പരാമീറ്ററിനോ, ഇപ്പോൾ ഇംപോർട്ട് സമയത്ത് തന്നെ പരാജയപ്പെടും. ഒരു
ഐച്ഛിക ഹെഡറിനായി, റിലീസ് കുറിപ്പുകൾ നൽകുന്നത്
`Annotated[str | None, WithJsonSchema({"type": "string", "x-mcp-header": "Region"})] = None`.

## നിങ്ങൾ നേരിടാനിടയുള്ള മറ്റ് പേരുമാറ്റങ്ങൾ

ഇതിൽ നിന്ന് [മൈഗ്രേഷൻ ഗൈഡ്](https://py.sdk.modelcontextprotocol.io/migration/):

- `McpError` ഇപ്പോൾ `MCPError`
  ([McpError-നെ പുനർനാമകരണം ചെയ്തു](https://py.sdk.modelcontextprotocol.io/migration/#mcperror-renamed-to-mcperror)).
- `streamablehttp_client` നീക്കം ചെയ്തു. ഉപയോഗിക്കുക `streamable_http_client`, അല്ലെങ്കിൽ ഒരു
  URL സ്ട്രിംഗ് നൽകുക `Client`
  ([streamablehttp_client നീക്കം ചെയ്തു](https://py.sdk.modelcontextprotocol.io/migration/#streamablehttp_client-removed)).
- `httpx` എന്നതും `httpx-sse` ഇവ ഉപയോഗിച്ച് മാറ്റിസ്ഥാപിച്ചു `httpx2`
  ([httpx2-ലേക്ക് മാറ്റുക](https://py.sdk.modelcontextprotocol.io/migration/#httpx-and-httpx-sse-replaced-by-httpx2)).
- നിങ്ങളുടെ stdio പ്രവാഹം സെർവർ ആരംഭിക്കുന്ന sampling, elicitation, അല്ലെങ്കിൽ
  roots എന്നിവയെ ആശ്രയിക്കുന്നുവെങ്കിൽ, ഗൈഡ് നൽകാൻ പറയുന്നത് `mode="legacy"`ആണ്. 2026-07-28-ലെ കണക്ഷൻ
  അവ നിരസിക്കുന്നത് `NoBackChannelError`.

## പങ്കിട്ട ട്രാൻസ്‌ക്രിപ്റ്റ് പ്രവർത്തിപ്പിക്കുക

ഈ [stateless core പാഠത്തിൽ](../../17-stateless-core/README.md) ഒരു
[വയർ ട്രാൻസ്‌ക്രിപ്റ്റ്](../../../../../03-GettingStarted/17-stateless-core/wire-transcript.json) ഓരോ
ഭാഷയിലുമുള്ള സെർവർ വീണ്ടും പ്ലേ ചെയ്യണം. ഇതിൽ നിന്ന്
`03-GettingStarted\17-stateless-core\solution\python`:

```powershell
python -m pip install -r requirements.txt
python -W error ..\..\test_transcript.py -- python -W error server.py
```

പ്രതീക്ഷിക്കുക `Ran 1 test` എന്നും `OK`എന്നും. ഈ ഗൈഡിനായി ആ ഫലം നിരീക്ഷിച്ചതാണ്.

തുടർന്ന് ഈ ലാബിന്റെ ടെസ്റ്റ് സ്യൂട്ട് ഇവിടെ നിന്ന് പ്രവർത്തിപ്പിക്കുക:
`03-GettingStarted\20-migrate-legacy-peer\solution\python` (അതിന്റെ
[README](../solution/python/README.md)):

```powershell
python -W error -m unittest -v test_migration
```

പ്രതീക്ഷിക്കുക `Ran 20 tests` എന്നും `OK`.

തിരികെ പോകുക: [പാഠത്തിന്റെ അവലോകനം](../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**അറിയിപ്പ്**:
ഈ രേഖ AI പരിഭാഷാ സേവനം [Co-op Translator](https://github.com/Azure/co-op-translator) ഉപയോഗിച്ച് പരിഭാഷപ്പെടുത്തിയതാണ്. ഞങ്ങൾ കൃത്യതയ്ക്കായി ശ്രമിക്കുന്നുവെങ്കിലും, ഓട്ടോമേറ്റഡ് പരിഭാഷകളിൽ പിഴവുകൾ അല്ലെങ്കിൽ തെറ്റായ വിവരങ്ങൾ ഉണ്ടാകാൻ സാധ്യതയുണ്ട്. അതിന്റെ സ്വാഭാവിക ഭാഷയിലുള്ള അസൽ രേഖയാണ് പ്രാമാണികമായ ഉറവിടമായി പരിഗണിക്കേണ്ടത്. നിർണായകമായ വിവരങ്ങൾക്ക്, പ്രൊഫഷണൽ മനുഷ്യ പരിഭാഷ ശുപാർശ ചെയ്യുന്നു. ഈ പരിഭാഷ ഉപയോഗിച്ച് ഉണ്ടാകുന്ന തെറ്റിദ്ധാരണകൾ അല്ലെങ്കിൽ തെറ്റായ വ്യാഖ്യാനങ്ങൾക്കായി ഞങ്ങൾ ഉത്തരവാദികളല്ല.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->