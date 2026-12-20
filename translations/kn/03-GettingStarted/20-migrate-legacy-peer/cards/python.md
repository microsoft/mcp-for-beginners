# Python ವಲಸೆ ಕಾರ್ಡ್

> ಈ ಪಾಠವು [MCP specification 2026-07-28 ಅನ್ನು ಗುರಿಯಾಗಿಸುತ್ತದೆ](https://modelcontextprotocol.io/specification/2026-07-28).

Python MCP server ಮತ್ತು client ಅನ್ನು SDK 1.x ನಿಂದ ಸ್ಥಳಾಂತರಿಸಲು ಈ ಕಾರ್ಡ್ ಬಳಸಿ
(2025-11-25 ಮತ್ತು ಅದಕ್ಕಿಂತ ಹಿಂದಿನ) MCP Python SDK 2.3.0 ಗೆ (2026-07-28). Python
ಪ್ರಯೋಗಾಲಯದ ಕಾರ್ಯಗತಗೊಳಿಸಬಹುದಾದ ಟ್ರ್ಯಾಕ್ ಆಗಿದೆ. ಇಲ್ಲಿನ ಪ್ರತಿಯೊಂದು ಸ್ನಿಪೆಟ್ ಮತ್ತು ಟ್ರೇಸ್ ಅನ್ನು `mcp==2.3.0`
Python 3.13 ನಲ್ಲಿ ಚಲಾಯಿಸಲಾಗಿದೆ. ಅಧಿಕೃತ ಮಾರ್ಗದರ್ಶಿ
[v2 ಗೆ ವಲಸೆ](https://py.sdk.modelcontextprotocol.io/migration/).

## Server: `FastMCP` ಆಗುತ್ತದೆ `MCPServer`

ಮಾರ್ಗದರ್ಶಿಯ
[FastMCP ಅನ್ನು MCPServer ಎಂದು ಮರುಹೆಸರಿಸಲಾಗಿದೆ](https://py.sdk.modelcontextprotocol.io/migration/#fastmcp-renamed-to-mcpserver)
ವಿಭಾಗವು ಮರುಹೆಸರನ್ನು ವಿವರಿಸುತ್ತದೆ. ಇನ್ನು `mcp.server.fastmcp` ಪ್ಯಾಕೇಜ್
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

ಒಂದು tool ಒಳಗೆ, `ctx.fastmcp` ಈಗ `ctx.mcp_server`. ನಿಮ್ಮ `@server.tool()`
ಫಂಕ್ಷನ್‌ಗಳು ಬೇರೆ ರೀತಿಯಲ್ಲಿ ಬದಲಾಗುವುದಿಲ್ಲ. stdio ನಲ್ಲಿ, `server.run()` ಉತ್ತರಿಸುತ್ತದೆ
`server/discover` ಮತ್ತು ಪ್ರತಿ ವಿನಂತಿಗೆ `_meta` 2026-07-28 ಗಾಗಿ, ಮತ್ತು ಅದು ಇನ್ನೂ ಸ್ವೀಕರಿಸುತ್ತದೆ
ಒಂದು `initialize` ಹಳೆಯ client‌ನಿಂದ handshake. ಅದಕ್ಕಾಗಿಯೇ ಒಂದು ಪ್ರಕ್ರಿಯೆಯು
ಕೆಳಗಿನ ಹಿಂದಿನ ಮತ್ತು ನಂತರದ ಎರಡೂ ಟ್ರೇಸ್‌ಗಳನ್ನು ಉತ್ಪಾದಿಸಬಹುದು.

## Client: ಸ್ಪಷ್ಟ ಪದರೀಕರಣವು ಹೀಗೆ ಆಗುತ್ತದೆ `Client(target)`

1.x ನಲ್ಲಿ, ನೀವೇ ಮೂರು ಪದರಗಳನ್ನು ನಿರ್ಮಿಸುತ್ತಿದ್ದಿರಿ: ಒಂದು transport, ಒಂದು session ಮತ್ತು ಒಂದು
`initialize` handshake. ಆ ಪದರೀಕರಣವು 2.3.0 ನಲ್ಲಿಯೂ ಕಾರ್ಯನಿರ್ವಹಿಸುತ್ತದೆ ಮತ್ತು ಅದು ಇನ್ನೂ
2025-11-25 ಅನ್ನು ಬಳಸುತ್ತದೆ. ಪ್ರಯೋಗಾಲಯವು ಹಿಂದಿನ ಟ್ರೇಸ್ ಅನ್ನು ಹೀಗೆ ಸೆರೆಹಿಡಿಯುತ್ತದೆ (`capture_before` ನಲ್ಲಿ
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

2.3.0 ನಲ್ಲಿ, `Client` ಮೂರು ಪದರಗಳನ್ನೂ ನಿರ್ವಹಿಸುತ್ತದೆ ಮತ್ತು ಪ್ರೋಟೋಕಾಲ್ ಅನ್ನು ಇದರ ಮೂಲಕ ಆಯ್ಕೆಮಾಡುತ್ತದೆ `mode`
([Client‌ನ ಡೀಫಾಲ್ಟ್ mode='auto' ಆಗಿದೆ](https://py.sdk.modelcontextprotocol.io/migration/#client-defaults-to-modeauto)):

```python
# After: one object, and you choose how it negotiates
from mcp import Client, StdioServerParameters

params = StdioServerParameters(command="python", args=["modern_peer.py"])
async with Client(params) as client:  # mode="auto"
    result = await client.call_tool("get_forecast", {"city": "Seattle"})
    print(client.protocol_version, result.structured_content)
```

| `mode` | ಮೊದಲಿಗೆ wire ಮೂಲಕ ಏನು ಹೋಗುತ್ತದೆ | ಇದರ ವಿರುದ್ಧ `modern_peer.py` |
| --- | --- | --- |
| `"auto"` (ಡೀಫಾಲ್ಟ್) | `server/discover`. ಹಳೆಯ ಉತ್ತರ ಬಂದರೆ, ಇದಕ್ಕೆ ಹಿಂತಿರುಗುತ್ತದೆ `initialize`. | `2026-07-28` |
| `"2026-07-28"` | ಏನೂ ಇಲ್ಲ. ಪ್ರೋಬ್ ಇಲ್ಲದೆಯೇ client ಆ ಆವೃತ್ತಿಯನ್ನು ಸ್ವೀಕರಿಸುತ್ತದೆ. | `2026-07-28` |
| `"legacy"` | `initialize`, 1.x ನಲ್ಲಿದ್ದಂತೆಯೇ byte-for-byte. | `2025-11-25` |

ಮೂರನೇ ಕಾಲಮ್, ಚಲಾಯಿಸಿದಾಗ ಮುದ್ರಿತವಾಗುವ `client.protocol_version` ನಿಂದ
ಪ್ರತಿಯೊಂದು mode‌ನೊಂದಿಗೆ ಸ್ನಿಪೆಟ್ ಅನ್ನು ಚಲಾಯಿಸಿದಾಗ. ಈ `mode` field ಮತ್ತು ಅದರ docstring ಇವೆ
`mcp/client/client.py` L335-342 ನಲ್ಲಿ, ಮತ್ತು `Client.__aenter__` (L452-475) ಶಾಖೆಗಳು
ಅದರ ಆಧಾರದಲ್ಲಿ ಕಾರ್ಯನಿರ್ವಹಿಸುತ್ತವೆ: `"legacy"` ಕರೆಮಾಡುತ್ತದೆ `initialize`, `"auto"` ಕರೆಮಾಡುತ್ತದೆ `negotiate_auto`, ಮತ್ತು ಒಂದು
pin ಕರೆಮಾಡುತ್ತದೆ `adopt` ಪ್ರೋಬ್ ಇಲ್ಲದೆ (L467).

### ಅವುಗಳನ್ನು ಅವಲಂಬಿಸುವ ಮೊದಲು ತಿಳಿಯಬೇಕಾದ ಎರಡು ಡೀಫಾಲ್ಟ್‌ಗಳು

- **`mode="auto"` ಬಹುತೇಕ ಯಾವುದೇ ದೋಷ ಬಂದಾಗ ಹಿಂತಿರುಗುತ್ತದೆ.** `negotiate_auto`
  (`mcp/client/_probe.py` L52-114) ಕರೆಮಾಡುತ್ತದೆ `initialize()` ಪ್ರತಿಯೊಂದು JSON-RPC
  ಪರಸ್ಪರ ಹೊಂದುವ ಆವೃತ್ತಿ ಇಲ್ಲದ -32022 ಹೊರತುಪಡಿಸಿದ ದೋಷ (L71-81). HTTP ಮೂಲಕ,
  transport ಖಾಲಿ 401 ಅನ್ನು JSON-RPC ದೋಷವಾಗಿ ಪರಿವರ್ತಿಸುತ್ತದೆ; ಆದ್ದರಿಂದ token ಇಲ್ಲದಿದ್ದರೆ
  ಸಂಪರ್ಕವು ಕಡಿಮೆ ಸಾಮರ್ಥ್ಯದ ವಿಧಾನಕ್ಕೆ ಇಳಿಯುತ್ತದೆ. ಪರೀಕ್ಷೆಯು
  `test_sdk_auto_mode_downgrades_on_a_bare_401` ಅದನ್ನು ದಾಖಲಿಸುತ್ತದೆ. ಪ್ರಯೋಗಾಲಯದ
  `negotiate()` ಹೆಚ್ಚು ಕಟ್ಟುನಿಟ್ಟಾಗಿದೆ: permission ದೋಷ ಅಥವಾ HTTP 401/403 ಎಂದಿಗೂ ಯಾವುದೇ ಆವೃತ್ತಿಯನ್ನು ಆಯ್ಕೆಮಾಡುವುದಿಲ್ಲ.
  ಯಾವುದೇ ಆವೃತ್ತಿಯನ್ನು ಆಯ್ಕೆಮಾಡುವುದಿಲ್ಲ.
- **ಒಂದು pin ಮಾಡಿದ `mode` ಯಾವುದೇ ಪ್ರೋಬ್ ಕಳುಹಿಸುವುದಿಲ್ಲ.** ಪರಿಶೀಲಿಸದ ಹಳೆಯ server ವಿರುದ್ಧ
  ಇದಕ್ಕಾಗಿ `initialize`ಮೊದಲ ವಿನಂತಿಯೇ ನಿಮ್ಮ ನಿಜವಾದ `tools/call`ಆಗಿರುತ್ತದೆ, ಮತ್ತು ಹಳೆಯ
  server ಅದನ್ನು ಕಾರ್ಯಗತಗೊಳಿಸುತ್ತದೆ. ಫಲಿತಾಂಶದಲ್ಲಿ
  ಇಲ್ಲದ ಕಾರಣ, SDK ನಂತರ ಉತ್ತರವನ್ನು ತಿರಸ್ಕರಿಸುತ್ತದೆ `resultType`. ಪರೀಕ್ಷೆಯು
  `test_sdk_pinned_mode_skips_the_probe_so_the_trace_guard_catches_it` ಕ್ಲೈಂಟ್‌ಗೆ ಅರಿವಾಗುವ ಮೊದಲು ಕರೆ ನಡೆದಿರುವುದನ್ನು ತೋರಿಸುತ್ತದೆ. ಪರಿಣಾಮಕಾರಿ ಬದಲಾವಣೆಗಳಿದ್ದರೆ, ಮೊದಲು ಪ್ರೋಬ್ ಮಾಡಿ
  ಕ್ಲೈಂಟ್‌ಗೆ ಅರಿವಾಗುವ ಮೊದಲು ಕರೆ ನಡೆದಿರುವುದನ್ನು ತೋರಿಸುತ್ತದೆ. ಪರಿಣಾಮಕಾರಿ ಬದಲಾವಣೆಗಳಿದ್ದರೆ, ಮೊದಲು ಪ್ರೋಬ್ ಮಾಡಿ
  ಇದರೊಂದಿಗೆ `negotiate()` ಈ ಪ್ರಯೋಗಾಲಯದಲ್ಲಿ, ಅಥವಾ ಬಳಸಿ `mode="auto"` ನಿಮ್ಮದೇ auth
  ನಿರ್ವಹಣೆಯೊಂದಿಗೆ.

ಪ್ರೋಬ್‌ನ ಕಾಲಾವಧಿ ಮಿತಿ `mode="auto"` ಇದೆ `DISCOVER_TIMEOUT_SECONDS = 10.0`
(`mcp/client/session.py` L68). ಅದು `Client` ಆರ್ಗ್ಯುಮೆಂಟ್ ಅಲ್ಲ, ಆದ್ದರಿಂದ ಪ್ರಯೋಗಾಲಯದ
`negotiate()` ಇದರ ಬದಲಿಗೆ ತೆಗೆದುಕೊಳ್ಳುತ್ತದೆ `probe_timeout` ಮತ್ತು ಪರೀಕ್ಷೆಗಳು 0.5 ಸೆಕೆಂಡುಗಳನ್ನು ಪಾಸ್ ಮಾಡುತ್ತವೆ.

## ಸೆರೆಹಿಡಿದ ಟ್ರೇಸ್

ಇದೇ `get_forecast` ಕರೆ, ಇದೇ `modern_peer.py`ಯಿಂದ
ಕಮಿಟ್ ಮಾಡಿದ ಟ್ರೇಸ್‌ಗಳಿಂದ. ಸಾಲುಗಳನ್ನು ಇದರ ಮೂಲಕ ಸಂಕ್ಷಿಪ್ತಗೊಳಿಸಲಾಗಿದೆ `…`.

**ಮೊದಲು** (`traces/before-2025-11-25.jsonl`): ಒಂದು handshake, ನಂತರ ಸರಳ ವಿನಂತಿಗಳು.

```json
{"seq": 1, "dir": "client->server", "message": {"jsonrpc": "2.0", "id": 1, "method": "initialize", "params": {"protocolVersion": "2025-11-25", "capabilities": {}, "clientInfo": {"name": "migration-lab", "version": "1.0.0"}}}}
{"seq": 2, "dir": "server->client", "message": {"jsonrpc": "2.0", "id": 1, "result": {"capabilities": {…}, "protocolVersion": "2025-11-25", "serverInfo": {"name": "modern-weather", "version": "2.0.0"}}}}
{"seq": 3, "dir": "client->server", "message": {"jsonrpc": "2.0", "method": "notifications/initialized"}}
{"seq": 7, "dir": "client->server", "message": {"jsonrpc": "2.0", "id": 3, "method": "tools/call", "params": {"name": "get_forecast", "arguments": {"city": "Seattle"}}}}
{"seq": 8, "dir": "server->client", "message": {"jsonrpc": "2.0", "id": 3, "result": {"content": […], "isError": false, "structuredContent": {"city": "Seattle", "temperature_c": 21.5, "conditions": "sunny"}}}}
```

**ನಂತರ** (`traces/after-2026-07-28.jsonl`): ಒಂದು ಪ್ರೋಬ್, ನಂತರ ಪ್ರತಿಯೊಂದು ವಿನಂತಿ
ತನ್ನದೇ `_meta`ಅನ್ನು ಹೊಂದಿರುತ್ತದೆ, ಮತ್ತು ಪ್ರತಿಯೊಂದು ಫಲಿತಾಂಶದಲ್ಲೂ ಒಂದು `resultType`.

```json
{"seq": 2, "dir": "client->server", "message": {"jsonrpc": "2.0", "id": 1, "method": "server/discover", "params": {"_meta": {"io.modelcontextprotocol/protocolVersion": "2026-07-28", "io.modelcontextprotocol/clientInfo": {"name": "migration-lab", "version": "1.0.0"}, "io.modelcontextprotocol/clientCapabilities": {}}}}}
{"seq": 3, "dir": "server->client", "message": {"jsonrpc": "2.0", "id": 1, "result": {"cacheScope": "private", "capabilities": {…}, "resultType": "complete", "supportedVersions": ["2026-07-28"], "ttlMs": 0, "_meta": {"io.modelcontextprotocol/serverInfo": {"name": "modern-weather", "version": "2.0.0"}}}}}
{"seq": 7, "dir": "client->server", "message": {"jsonrpc": "2.0", "id": 3, "method": "tools/call", "params": {"name": "get_forecast", "arguments": {"city": "Seattle"}, "_meta": {"io.modelcontextprotocol/protocolVersion": "2026-07-28", …}}}}
{"seq": 8, "dir": "server->client", "message": {"jsonrpc": "2.0", "id": 3, "result": {"content": […], "isError": false, "resultType": "complete", "structuredContent": {"city": "Seattle", "temperature_c": 21.5, "conditions": "sunny"}, "_meta": {…}}}}
```

ಮರುಹೆಸರಿಸಿದ import‌ಗಳಲ್ಲಿ ಇವು ಯಾವುದೂ ಕಾಣಿಸುವುದಿಲ್ಲ. ಟ್ರೇಸ್‌ನಲ್ಲಿ ಕಾಣುವುದು: `initialize`, ಇಲ್ಲ
`notifications/initialized`, ಮತ್ತು ಪ್ರತಿಯೊಂದು ವಿನಂತಿಯಲ್ಲೂ ಒಂದು ಆವೃತ್ತಿ. `prove_revision()`
ಇಲ್ಲಿರುವ `probe_client.py` ಟ್ರೇಸ್ ಅನ್ನು ಓದಿ ಹಿಂತಿರುಗಿಸುತ್ತದೆ `legacy 2025-11-25` ಗಾಗಿ
ಮೊದಲ ಫೈಲ್‌ಗೆ ಮತ್ತು `modern 2026-07-28` ಎರಡನೇ ಫೈಲ್‌ಗೆ.
`test_committed_traces_prove_old_and_new` ಅದನ್ನು ಪರಿಶೀಲಿಸುತ್ತದೆ, ಮತ್ತು
`test_fresh_captures_match_the_committed_traces` ಹೊಸ ಸೆರೆಹಿಡಿಯುವಿಕೆಯು
ಕಮಿಟ್ ಮಾಡಿದ ಫೈಲ್‌ಗಳಿಂದ ಭಿನ್ನವಾಗಿದ್ದರೆ ವಿಫಲವಾಗುತ್ತದೆ.

## SDK 2.3 ನಲ್ಲಿ ಪರಿಶೀಲನೆಗಳು `x-mcp-header` ನೀವು tool ಅನ್ನು ನೋಂದಾಯಿಸುವಾಗ

2026-07-28 ರ tools ಪುಟವು ಹೀಗೆ ಹೇಳುತ್ತದೆ `x-mcp-header` “ಇವುಗಳಿಗೆ ಮಾತ್ರ ಅನ್ವಯಿಸಲೇಬೇಕು
primitive ಪ್ರಕಾರಗಳಿರುವ ಪ್ಯಾರಾಮೀಟರ್‌ಗಳಿಗೆ (integer, string, boolean). ಇವುಳ್ಳ ಪ್ಯಾರಾಮೀಟರ್‌ಗಳು
type number ಅನುಮತಿಸಲ್ಪಡುವುದಿಲ್ಲ”
([Tool ವ್ಯಾಖ್ಯಾನಗಳು](https://modelcontextprotocol.io/specification/2026-07-28/server/tools)).
2.3.0 ರಿಂದ, client ಅದನ್ನು
ಕರೆಮಾಡುವಾಗಲ್ಲ, ನೀವು tool ಅನ್ನು ನೋಂದಾಯಿಸುವಾಗಲೇ SDK ಇದನ್ನು ಜಾರಿಗೊಳಿಸುತ್ತದೆ. ಈ
[2.3.0 ಬಿಡುಗಡೆ ಟಿಪ್ಪಣಿಗಳು](https://github.com/modelcontextprotocol/python-sdk/releases/tag/v2.3.0)
ಹೇಳುವಂತೆ `@mcp.tool()`, `add_tool`, ಮತ್ತು `Tool.from_function` raise
`InvalidSignature` (PR #3620). ಸ್ಥಾಪಿಸಿದ SDK ಯಲ್ಲಿ, raise ಇರುವ ಸ್ಥಳ
`mcp/server/mcpserver/tools/base.py` L109, ಮತ್ತು ನಿಯಮಗಳು ಇರುವುದು
`mcp/shared/inbound.py` L191-232 ನಲ್ಲಿ.

```python
from typing import Annotated

from pydantic import Field

@server.tool()  # raises InvalidSignature: ... invalid x-mcp-header annotation ...
def by_number(region: Annotated[float, Field(json_schema_extra={"x-mcp-header": "Region"})]) -> str:
    return str(region)
```

`test_x_mcp_header_is_validated_at_registration` ಇದನ್ನು ಸಾಬೀತುಪಡಿಸುತ್ತದೆ: `float`
ಪ್ಯಾರಾಮೀಟರ್ decorator ಸಮಯದಲ್ಲಿ raise ಮಾಡುತ್ತದೆ, ಆದರೆ ಅದೇ annotation ಇರುವ `str`
ಪ್ಯಾರಾಮೀಟರ್ ನೋಂದಾಯಿಸುತ್ತದೆ. 1.x server‌ನಲ್ಲಿ header annotation ಇದ್ದ `float`,
`str | None`list ಅಥವಾ enum ಪ್ಯಾರಾಮೀಟರ್ ಈಗ import ಸಮಯದಲ್ಲೇ ವಿಫಲವಾಗುತ್ತದೆ. ಐಚ್ಛಿಕ header‌ಗಾಗಿ,
ಬಿಡುಗಡೆ ಟಿಪ್ಪಣಿಗಳು ಸೂಚಿಸುವುದು
`Annotated[str | None, WithJsonSchema({"type": "string", "x-mcp-header": "Region"})] = None`.

## ನೀವು ಎದುರಿಸುವ ಇತರ ಮರುಹೆಸರುಗಳು

ಇಂದ [ವಲಸೆ ಮಾರ್ಗದರ್ಶಿ](https://py.sdk.modelcontextprotocol.io/migration/):

- `McpError` ಈಗ `MCPError`
  ([McpError ಮರುಹೆಸರಿಸಲಾಗಿದೆ](https://py.sdk.modelcontextprotocol.io/migration/#mcperror-renamed-to-mcperror)).
- `streamablehttp_client` ತೆಗೆದುಹಾಕಲಾಗಿದೆ. ಇದನ್ನು ಬಳಸಿ `streamable_http_client`, ಅಥವಾ ಒಂದು
  URL string ಅನ್ನು ಒದಗಿಸಿ `Client`
  ([streamablehttp_client ತೆಗೆದುಹಾಕಲಾಗಿದೆ](https://py.sdk.modelcontextprotocol.io/migration/#streamablehttp_client-removed)).
- `httpx` ಮತ್ತು `httpx-sse` ಇವುಗಳಿಂದ ಬದಲಾಯಿಸಲ್ಪಟ್ಟಿವೆ `httpx2`
  ([httpx2 swap](https://py.sdk.modelcontextprotocol.io/migration/#httpx-and-httpx-sse-replaced-by-httpx2)).
- ನಿಮ್ಮ stdio workflow server-initiated sampling, elicitation ಅಥವಾ
  roots ಅನ್ನು ಅವಲಂಬಿಸಿದ್ದರೆ, ಮಾರ್ಗದರ್ಶಿಯು ಇದನ್ನು ಒದಗಿಸಲು ಹೇಳುತ್ತದೆ `mode="legacy"`. 2026-07-28 ರ ಸಂಪರ್ಕವು
  ಅವುಗಳನ್ನು ನಿರಾಕರಿಸುತ್ತದೆ `NoBackChannelError`.

## ಹಂಚಿದ transcript ಅನ್ನು ಚಲಾಯಿಸಿ

ಈ [stateless core ಪಾಠ](../../17-stateless-core/README.md) ಒಂದನ್ನು ಹೊಂದಿದೆ
[wire transcript](../../../../../03-GettingStarted/17-stateless-core/wire-transcript.json) ಅದನ್ನು ಪ್ರತಿಯೊಂದು
ಭಾಷೆಯ server ಮರುಚಲಾಯಿಸಬೇಕು. ಇದರಿಂದ
`03-GettingStarted\17-stateless-core\solution\python`:

```powershell
python -m pip install -r requirements.txt
python -W error ..\..\test_transcript.py -- python -W error server.py
```

ನಿರೀಕ್ಷಿಸಿ `Ran 1 test` ಮತ್ತು `OK`. ಈ ಕಾರ್ಡ್‌ಗಾಗಿ ಆ ಫಲಿತಾಂಶವನ್ನು ಗಮನಿಸಲಾಗಿದೆ.

ನಂತರ ಈ ಪ್ರಯೋಗಾಲಯದ suite ಅನ್ನು ಇಲ್ಲಿಂದ ಚಲಾಯಿಸಿ
`03-GettingStarted\20-migrate-legacy-peer\solution\python` (ಅದರ
[README](../solution/python/README.md)):

```powershell
python -W error -m unittest -v test_migration
```

ನಿರೀಕ್ಷಿಸಿ `Ran 20 tests` ಮತ್ತು `OK`.

ಗೆ ಹಿಂತಿರುಗಿ [ಪಾಠದ ಅವಲೋಕನ](../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ಅಸ್ವೀಕಾರ**:
ಈ ದಸ್ತಾವೇಜು AI ಅನುವಾದ ಸೇವೆ [Co-op Translator](https://github.com/Azure/co-op-translator) ಬಳಸಿ ಅನುವಾದಿಸಲಾಗಿದೆ. ನಾವು ನಿಖರತೆಯನ್ನು ಸಾಧಿಸಲು ಪ್ರಯತ್ನಿಸುತ್ತಿದ್ದರೂ, ದಯವಿಟ್ಟು ಗಮನಿಸಿ, ಸ್ವಯಂಚಾಲಿತ ಅನುವಾದಗಳಲ್ಲಿ ದೋಷಗಳು ಅಥವಾ ಅಸಡ್ಡೆಗಳು ಇರಬಹುದು. ಮೂಲ ಭಾಷೆಯಲ್ಲಿರುವ ಮೂಲ ದಸ್ತಾವೇಜು ಪ್ರಾಮಾಣಿಕ ಮೂಲವೆಂದು ಪರಿಗಣಿಸಬೇಕು. ಪ್ರಮುಖ ಮಾಹಿತಿಗಾಗಿ, ವೃತ್ತಿಪರ ಮಾನವ ಅನುವಾದವನ್ನು ಶಿಫಾರಸು ಮಾಡಲಾಗುತ್ತದೆ. ಈ ಅನುವಾದವನ್ನು ಬಳಸುವ ಮೂಲಕ ಉಂಟಾಗುವ ಯಾವುದೇ ತಪ್ಪು ಅರ್ಥಗಳ ಅಥವಾ ತಪ್ಪು ವ್ಯಾಖ್ಯಾನಗಳ ಬಗ್ಗೆ ನಾವು ಹೊಣೆಗಾರರಲ್ಲ.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->