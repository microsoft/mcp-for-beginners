# Python ವಲಸೆ ಮಾರ್ಗಸೂಚಿ

> ಈ ಪಾಠವು ಗುರಿಯಾಗಿರಿಸುವುದು [MCP ನಿರ್ದಿಷ್ಟತೆ 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Python MCP ಸರ್ವರ್ ಮತ್ತು ಕ್ಲೈಂಟ್ ಅನ್ನು SDK 1.x ನಿಂದ ಸ್ಥಳಾಂತರಿಸಲು ಈ ಮಾರ್ಗಸೂಚಿಯನ್ನು ಬಳಸಿ
(2025-11-25 ಮತ್ತು ಅದಕ್ಕಿಂತ ಹಿಂದಿನ ಆವೃತ್ತಿಗಳು) MCP Python SDK 2.3.0 ಗೆ (2026-07-28). Python ಇದರ
ಪ್ರಯೋಗಾಲಯದ ಕಾರ್ಯಗತಗೊಳಿಸಬಹುದಾದ ಟ್ರ್ಯಾಕ್. ಇಲ್ಲಿರುವ ಪ್ರತಿಯೊಂದು ತುಣುಕು ಮತ್ತು ಟ್ರೇಸ್ ಅನ್ನು `mcp==2.3.0`
Python 3.13 ನಲ್ಲಿ ಚಲಾಯಿಸಲಾಗಿದೆ. ಅಧಿಕೃತ ಮಾರ್ಗದರ್ಶಿ
[v2 ಗೆ ಸ್ಥಳಾಂತರಿಸುವುದು](https://py.sdk.modelcontextprotocol.io/migration/).

## ಸರ್ವರ್: `FastMCP` ಆಗುತ್ತದೆ `MCPServer`

ಮಾರ್ಗದರ್ಶಿಯ
[FastMCP ಅನ್ನು MCPServer ಎಂದು ಮರುಹೆಸರಿಸಲಾಗಿದೆ](https://py.sdk.modelcontextprotocol.io/migration/#fastmcp-renamed-to-mcpserver)
ವಿಭಾಗವು ಮರುಹೆಸರನ್ನು ವಿವರಿಸುತ್ತದೆ. `mcp.server.fastmcp` ಪ್ಯಾಕೇಜ್ ಇನ್ನು ಮುಂದೆ ಇಲ್ಲಿ ಅಸ್ತಿತ್ವದಲ್ಲಿಲ್ಲ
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

ಟೂಲ್‌ನ ಒಳಗೆ, `ctx.fastmcp` ಈಗ `ctx.mcp_server`. ಉಳಿದಂತೆ ನಿಮ್ಮ `@server.tool()`
ಫಂಕ್ಷನ್‌ಗಳು ಬದಲಾಗುವುದಿಲ್ಲ. stdio ನಲ್ಲಿ, `server.run()` ಉತ್ತರಿಸುತ್ತದೆ
`server/discover` ಮತ್ತು ಪ್ರತಿ ವಿನಂತಿಗೆ ಬಳಸುವ `_meta` 2026-07-28 ಗಾಗಿ, ಮತ್ತು ಇನ್ನೂ ಇದನ್ನು ಸ್ವೀಕರಿಸುತ್ತದೆ
ಒಂದು `initialize` ಹಳೆಯ ಕ್ಲೈಂಟ್‌ನ ಹ್ಯಾಂಡ್‌ಶೇಕ್. ಅದಕ್ಕಾಗಿಯೇ ಒಂದೇ ಪ್ರಕ್ರಿಯೆಯು ಕೆಳಗಿನ ಹಿಂದಿನ ಮತ್ತು ನಂತರದ ಟ್ರೇಸ್‌ಗಳನ್ನು
ರಚಿಸಬಹುದು.

## ಕ್ಲೈಂಟ್: ಸ್ಪಷ್ಟ ಪದರೀಕರಣವು ಇದಾಗುತ್ತದೆ `Client(target)`

1.x ನಲ್ಲಿ, ನೀವು ಮೂರು ಪದರಗಳನ್ನು ನೀವೇ ನಿರ್ಮಿಸುತ್ತಿದ್ದಿರಿ: ಒಂದು ಟ್ರಾನ್ಸ್‌ಪೋರ್ಟ್, ಒಂದು ಸೆಷನ್ ಮತ್ತು ಒಂದು
`initialize` ಹ್ಯಾಂಡ್‌ಶೇಕ್. ಆ ಪದರೀಕರಣವು 2.3.0 ನಲ್ಲಿಯೂ ಕಾರ್ಯನಿರ್ವಹಿಸುತ್ತದೆ, ಮತ್ತು ಅದು ಇನ್ನೂ ಇದನ್ನು ಬಳಸುತ್ತದೆ
2025-11-25. ಪ್ರಯೋಗಾಲಯವು ಹಿಂದಿನ ಟ್ರೇಸ್ ಅನ್ನು ಹೀಗೆ ಸೆರೆಹಿಡಿಯುತ್ತದೆ (`capture_before` ನಲ್ಲಿ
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

2.3.0 ನಲ್ಲಿ, `Client` ಮೂರು ಪದರಗಳನ್ನೂ ನಿರ್ವಹಿಸುತ್ತದೆ ಮತ್ತು ಪ್ರೋಟೋಕಾಲ್ ಅನ್ನು ಇದರಿಂದ ಆಯ್ಕೆಮಾಡುತ್ತದೆ `mode`
([ಕ್ಲೈಂಟ್‌ನ ಡೀಫಾಲ್ಟ್ mode='auto' ಆಗಿದೆ](https://py.sdk.modelcontextprotocol.io/migration/#client-defaults-to-modeauto)):

```python
# After: one object, and you choose how it negotiates
from mcp import Client, StdioServerParameters

params = StdioServerParameters(command="python", args=["modern_peer.py"])
async with Client(params) as client:  # mode="auto"
    result = await client.call_tool("get_forecast", {"city": "Seattle"})
    print(client.protocol_version, result.structured_content)
```

| `mode` | ಮೊದಲು ವೈರ್‌ನಲ್ಲಿ ಏನು ಹೋಗುತ್ತದೆ | ಇದರ ವಿರುದ್ಧ `modern_peer.py` |
| --- | --- | --- |
| `"auto"` (ಡೀಫಾಲ್ಟ್) | `server/discover`. ಹಳೆಯ ರೀತಿಯ ಉತ್ತರ ಬಂದರೆ, ಇದಕ್ಕೆ ಹಿಂತಿರುಗುತ್ತದೆ `initialize`. | `2026-07-28` |
| `"2026-07-28"` | ಏನೂ ಇಲ್ಲ. ಯಾವುದೇ ಪ್ರೋಬ್ ಇಲ್ಲದೆ ಕ್ಲೈಂಟ್ ಆ ಆವೃತ್ತಿಯನ್ನು ಅಳವಡಿಸಿಕೊಳ್ಳುತ್ತದೆ. | `2026-07-28` |
| `"legacy"` | `initialize`, 1.x ನಂತೆಯೇ ಬೈಟ್-ಟು-ಬೈಟ್. | `2025-11-25` |

ಮೂರನೇ ಕಾಲಮ್‌ನಲ್ಲಿ ಮುದ್ರಿತ `client.protocol_version` ಇದನ್ನು ಚಲಾಯಿಸಿದಾಗ ಸಿಗುವುದನ್ನು ತೋರಿಸಲಾಗಿದೆ
ಪ್ರತಿ ಮೋಡ್‌ನಲ್ಲಿನ ತುಣುಕು. ಇದರ `mode` ಫೀಲ್ಡ್ ಮತ್ತು ಅದರ ಡಾಕ್‌ಸ್ಟ್ರಿಂಗ್ ಇವೆ
`mcp/client/client.py` L335-342 ನಲ್ಲಿ, ಮತ್ತು `Client.__aenter__` (L452-475) ಶಾಖೆಗಳು
ಅದರ ಮೇಲೆ: `"legacy"` ಕರೆ ಮಾಡುತ್ತದೆ `initialize`, `"auto"` ಕರೆ ಮಾಡುತ್ತದೆ `negotiate_auto`, ಮತ್ತು ಒಂದು
ಪಿನ್ ಕರೆ ಮಾಡುತ್ತದೆ `adopt` ಪ್ರೋಬ್ ಇಲ್ಲದೆ (L467).

### ಅವಲಂಬಿಸುವ ಮೊದಲು ತಿಳಿದಿರಬೇಕಾದ ಎರಡು ಡೀಫಾಲ್ಟ್‌ಗಳು

- **`mode="auto"` ಬಹುತೇಕ ಯಾವುದೇ ದೋಷ ಬಂದಾಗ ಹಿಂತಿರುಗುತ್ತದೆ.** `negotiate_auto`
  (`mcp/client/_probe.py` L52-114) ಕರೆ ಮಾಡುತ್ತದೆ `initialize()` ಪ್ರತಿ JSON-RPC
  ಪರಸ್ಪರ ಹೊಂದಾಣಿಕೆಯ ಆವೃತ್ತಿಯಿಲ್ಲದ -32022 ಹೊರತುಪಡಿಸಿ ಎಲ್ಲಾ ದೋಷಗಳಿಗೆ (L71-81). HTTP ಮೂಲಕ,
  ಟ್ರಾನ್ಸ್‌ಪೋರ್ಟ್ ಖಾಲಿ 401 ಅನ್ನು JSON-RPC ದೋಷವನ್ನಾಗಿ ಪರಿವರ್ತಿಸುತ್ತದೆ; ಆದ್ದರಿಂದ ಟೋಕನ್ ಇಲ್ಲದಿದ್ದರೆ
  ಸಂಪರ್ಕವು ಹಳೆಯ ಆವೃತ್ತಿಗೆ ಇಳಿಯುತ್ತದೆ. ಪರೀಕ್ಷೆಯು
  `test_sdk_auto_mode_downgrades_on_a_bare_401` ಅದನ್ನು ದಾಖಲಿಸುತ್ತದೆ. ಪ್ರಯೋಗಾಲಯದ
  `negotiate()` ಹೆಚ್ಚು ಕಟ್ಟುನಿಟ್ಟಾಗಿದೆ: ಅನುಮತಿ ದೋಷ ಅಥವಾ HTTP 401/403 ಎಂದಿಗೂ ಆವೃತ್ತಿಯನ್ನು ಆಯ್ಕೆಮಾಡುವುದಿಲ್ಲ
  .
- **ಪಿನ್ ಮಾಡಿದ `mode` ಯಾವುದೇ ಪ್ರೋಬ್ ಕಳುಹಿಸುವುದಿಲ್ಲ.** ಪರಿಶೀಲಿಸದ ಹಳೆಯ ಸರ್ವರ್ ಎದುರು
  ಗಾಗಿ `initialize`, ಮೊದಲ ವಿನಂತಿಯೇ ನಿಮ್ಮ ನಿಜವಾದ `tools/call`, ಮತ್ತು ಹಳೆಯ
  ಸರ್ವರ್ ಅದನ್ನು ಕಾರ್ಯಗತಗೊಳಿಸುತ್ತದೆ. ಫಲಿತಾಂಶದಲ್ಲಿ
  ಇಲ್ಲದಿರುವುದರಿಂದ, SDK ನಂತರ ಉತ್ತರವನ್ನು ತಿರಸ್ಕರಿಸುತ್ತದೆ `resultType`. ಪರೀಕ್ಷೆಯು
  `test_sdk_pinned_mode_skips_the_probe_so_the_trace_guard_catches_it` ಕರೆ ಮೊದಲು ನಡೆಯಿತು ಎಂಬುದನ್ನು ತೋರಿಸುತ್ತದೆ
  ಕ್ಲೈಂಟ್‌ಗೆ ಅದು ತಿಳಿಯುವ ಮೊದಲು. ಪರಿಣಾಮಗಳು ಮುಖ್ಯವಾಗಿದ್ದರೆ, ಮೊದಲು ಪ್ರೋಬ್ ಮಾಡಿ
  ಇದರೊಂದಿಗೆ `negotiate()` ಈ ಪ್ರಯೋಗಾಲಯದಲ್ಲಿ, ಅಥವಾ ಬಳಸಿ `mode="auto"` ನಿಮ್ಮದೇ ದೃಢೀಕರಣ
  ನಿರ್ವಹಣೆಯೊಂದಿಗೆ.

ಇಲ್ಲಿನ ಪ್ರೋಬ್ ಸಮಯ ಮಿತಿ `mode="auto"` ಆಗಿದೆ `DISCOVER_TIMEOUT_SECONDS = 10.0`
(`mcp/client/session.py` L68). ಇದು `Client` ಆರ್ಗ್ಯುಮೆಂಟ್ ಅಲ್ಲ, ಆದ್ದರಿಂದ ಪ್ರಯೋಗಾಲಯದ
`negotiate()` ಇದನ್ನು ತೆಗೆದುಕೊಳ್ಳುತ್ತದೆ `probe_timeout` ಬದಲಿಗೆ, ಮತ್ತು ಪರೀಕ್ಷೆಗಳು 0.5 ಸೆಕೆಂಡ್‌ಗಳನ್ನು ಪಾಸ್ ಮಾಡುತ್ತವೆ.

## ಸೆರೆಹಿಡಿದ ಟ್ರೇಸ್

ಇದೇ `get_forecast` ಕರೆ, ಅದೇ `modern_peer.py`ವಿರುದ್ಧ, ಇಲ್ಲಿಂದ
ಕಮಿಟ್ ಮಾಡಿದ ಟ್ರೇಸ್‌ಗಳು. ಸಾಲುಗಳನ್ನು ಇದರಿಂದ ಸಂಕ್ಷಿಪ್ತಗೊಳಿಸಲಾಗಿದೆ `…`.

**ಮೊದಲು** (`traces/before-2025-11-25.jsonl`): ಹ್ಯಾಂಡ್‌ಶೇಕ್, ನಂತರ ಸರಳ ವಿನಂತಿಗಳು.

```json
{"seq": 1, "dir": "client->server", "message": {"jsonrpc": "2.0", "id": 1, "method": "initialize", "params": {"protocolVersion": "2025-11-25", "capabilities": {}, "clientInfo": {"name": "migration-lab", "version": "1.0.0"}}}}
{"seq": 2, "dir": "server->client", "message": {"jsonrpc": "2.0", "id": 1, "result": {"capabilities": {…}, "protocolVersion": "2025-11-25", "serverInfo": {"name": "modern-weather", "version": "2.0.0"}}}}
{"seq": 3, "dir": "client->server", "message": {"jsonrpc": "2.0", "method": "notifications/initialized"}}
{"seq": 7, "dir": "client->server", "message": {"jsonrpc": "2.0", "id": 3, "method": "tools/call", "params": {"name": "get_forecast", "arguments": {"city": "Seattle"}}}}
{"seq": 8, "dir": "server->client", "message": {"jsonrpc": "2.0", "id": 3, "result": {"content": […], "isError": false, "structuredContent": {"city": "Seattle", "temperature_c": 21.5, "conditions": "sunny"}}}}
```

**ನಂತರ** (`traces/after-2026-07-28.jsonl`): ಒಂದು ಪ್ರೋಬ್, ನಂತರ ಪ್ರತಿಯೊಂದು ವಿನಂತಿ
ತನ್ನದೇ ಆದ `_meta`ಅನ್ನು ಹೊಂದಿರುತ್ತದೆ, ಮತ್ತು ಪ್ರತಿಯೊಂದು ಫಲಿತಾಂಶದಲ್ಲೂ ಒಂದು `resultType`.

```json
{"seq": 2, "dir": "client->server", "message": {"jsonrpc": "2.0", "id": 1, "method": "server/discover", "params": {"_meta": {"io.modelcontextprotocol/protocolVersion": "2026-07-28", "io.modelcontextprotocol/clientInfo": {"name": "migration-lab", "version": "1.0.0"}, "io.modelcontextprotocol/clientCapabilities": {}}}}}
{"seq": 3, "dir": "server->client", "message": {"jsonrpc": "2.0", "id": 1, "result": {"cacheScope": "private", "capabilities": {…}, "resultType": "complete", "supportedVersions": ["2026-07-28"], "ttlMs": 0, "_meta": {"io.modelcontextprotocol/serverInfo": {"name": "modern-weather", "version": "2.0.0"}}}}}
{"seq": 7, "dir": "client->server", "message": {"jsonrpc": "2.0", "id": 3, "method": "tools/call", "params": {"name": "get_forecast", "arguments": {"city": "Seattle"}, "_meta": {"io.modelcontextprotocol/protocolVersion": "2026-07-28", …}}}}
{"seq": 8, "dir": "server->client", "message": {"jsonrpc": "2.0", "id": 3, "result": {"content": […], "isError": false, "resultType": "complete", "structuredContent": {"city": "Seattle", "temperature_c": 21.5, "conditions": "sunny"}, "_meta": {…}}}}
```

ಇರುತ್ತದೆ. ಮರುಹೆಸರಿಸಿದ ಇಂಪೋರ್ಟ್‌ಗಳು ಈ ಯಾವುದನ್ನೂ ತೋರಿಸುವುದಿಲ್ಲ. ಟ್ರೇಸ್ ತೋರಿಸುತ್ತದೆ: ಇಲ್ಲ `initialize`, ಇಲ್ಲ
`notifications/initialized`, ಮತ್ತು ಪ್ರತಿಯೊಂದು ವಿನಂತಿಯಲ್ಲೂ ಒಂದು ಆವೃತ್ತಿ. `prove_revision()`
ನಲ್ಲಿ `probe_client.py` ಟ್ರೇಸ್ ಅನ್ನು ಓದಿ ಹಿಂತಿರುಗಿಸುತ್ತದೆ `legacy 2025-11-25` ಇದಕ್ಕಾಗಿ
ಮೊದಲ ಫೈಲ್‌ಗೆ ಮತ್ತು `modern 2026-07-28` ಎರಡನೆಯದಕ್ಕೆ.
`test_committed_traces_prove_old_and_new` ಇದನ್ನು ಪರಿಶೀಲಿಸುತ್ತದೆ, ಮತ್ತು
`test_fresh_captures_match_the_committed_traces` ಹೊಸ ಸೆರೆಹಿಡಿತವು
ಕಮಿಟ್ ಮಾಡಿದ ಫೈಲ್‌ಗಳಿಂದ ಭಿನ್ನವಾಗಿದ್ದರೆ ವಿಫಲಗೊಳ್ಳುತ್ತದೆ.

## SDK 2.3 ಪರಿಶೀಲನೆಗಳು `x-mcp-header` ನೀವು ಟೂಲ್ ಅನ್ನು ನೋಂದಾಯಿಸುವಾಗ

2026-07-28 ರ ಟೂಲ್ಸ್ ಪುಟದಲ್ಲಿ ಹೀಗೆ ಹೇಳಲಾಗಿದೆ `x-mcp-header` "ಇವುಗಳಿಗೆ ಮಾತ್ರ ಅನ್ವಯಿಸಬೇಕು
ಪ್ರಿಮಿಟಿವ್ ಪ್ರಕಾರಗಳ ಪ್ಯಾರಾಮೀಟರ್‌ಗಳಿಗೆ (integer, string, boolean). ಇವುಗಳಿರುವ ಪ್ಯಾರಾಮೀಟರ್‌ಗಳು
number ಪ್ರಕಾರಕ್ಕೆ ಅನುಮತಿಸಲಾಗುವುದಿಲ್ಲ"
([ಟೂಲ್ ವ್ಯಾಖ್ಯಾನಗಳು](https://modelcontextprotocol.io/specification/2026-07-28/server/tools)).
2.3.0 ರಿಂದ, ಕ್ಲೈಂಟ್ ಅದನ್ನು ಕರೆಯುವಾಗ ಅಲ್ಲ, ನೀವು ಟೂಲ್ ನೋಂದಾಯಿಸುವಾಗಲೇ SDK ಇದನ್ನು ಜಾರಿಗೊಳಿಸುತ್ತದೆ
.
[2.3.0 ಬಿಡುಗಡೆ ಟಿಪ್ಪಣಿಗಳು](https://github.com/modelcontextprotocol/python-sdk/releases/tag/v2.3.0)
ಹೀಗೆ `@mcp.tool()`, `add_tool`ಎಂದು ಹೇಳುತ್ತವೆ, ಮತ್ತು `Tool.from_function` ಎಬ್ಬಿಸುತ್ತವೆ
`InvalidSignature` (PR #3620). ಇನ್‌ಸ್ಟಾಲ್ ಮಾಡಿದ SDK ನಲ್ಲಿ, ಎಬ್ಬಿಸುವ ಸಾಲು
`mcp/server/mcpserver/tools/base.py` L109 ನಲ್ಲಿ ಇದೆ, ಮತ್ತು ನಿಯಮಗಳು
`mcp/shared/inbound.py` L191-232 ನಲ್ಲಿ ಇವೆ.

```python
from typing import Annotated

from pydantic import Field

@server.tool()  # raises InvalidSignature: ... invalid x-mcp-header annotation ...
def by_number(region: Annotated[float, Field(json_schema_extra={"x-mcp-header": "Region"})]) -> str:
    return str(region)
```

`test_x_mcp_header_is_validated_at_registration` ಇದನ್ನು ಸಾಬೀತುಪಡಿಸುತ್ತದೆ: `float`
ಪ್ಯಾರಾಮೀಟರ್ ಡೆಕೋರೇಟರ್‌ನಲ್ಲೇ ದೋಷ ಎಬ್ಬಿಸುತ್ತದೆ, ಆದರೆ ಅದೇ ಟಿಪ್ಪಣಿಯುಳ್ಳ `str`
ಪ್ಯಾರಾಮೀಟರ್ ನೋಂದಾಯಿಸಿಕೊಳ್ಳುತ್ತದೆ. 1.x ಸರ್ವರ್‌ನಲ್ಲಿ ಹೆಡರ್ ಟಿಪ್ಪಣಿ ಇದ್ದದ್ದು `float`,
`str | None`ಅಥವಾ ಲಿಸ್ಟ್ ಅಥವಾ enum ಪ್ಯಾರಾಮೀಟರ್ ಆಗಿದ್ದರೆ, ಈಗ ಅದು ಇಂಪೋರ್ಟ್ ಸಮಯದಲ್ಲೇ ವಿಫಲಗೊಳ್ಳುತ್ತದೆ. ಐಚ್ಛಿಕ
ಹೆಡರ್‌ಗಾಗಿ, ಬಿಡುಗಡೆ ಟಿಪ್ಪಣಿಗಳು ಹೀಗೆ ಸೂಚಿಸುತ್ತವೆ
`Annotated[str | None, WithJsonSchema({"type": "string", "x-mcp-header": "Region"})] = None`.

## ನೀವು ಎದುರಿಸುವ ಇತರ ಮರುಹೆಸರುಗಳು

ಇದರಿಂದ [ಸ್ಥಳಾಂತರ ಮಾರ್ಗದರ್ಶಿ](https://py.sdk.modelcontextprotocol.io/migration/):

- `McpError` ಈಗ `MCPError`
  ([McpError ಮರುಹೆಸರಿಸಲಾಗಿದೆ](https://py.sdk.modelcontextprotocol.io/migration/#mcperror-renamed-to-mcperror)).
- `streamablehttp_client` ತೆಗೆದುಹಾಕಲಾಗಿದೆ. ಬಳಸಿ `streamable_http_client`, ಅಥವಾ
  ಗೆ URL ಸ್ಟ್ರಿಂಗ್ ನೀಡಿ `Client`
  ([streamablehttp_client ತೆಗೆದುಹಾಕಲಾಗಿದೆ](https://py.sdk.modelcontextprotocol.io/migration/#streamablehttp_client-removed)).
- `httpx` ಮತ್ತು `httpx-sse` ಇವುಗಳ ಬದಲಿಗೆ ಬಳಸಲಾಗುತ್ತದೆ `httpx2`
  ([httpx2 ಬದಲಾವಣೆ](https://py.sdk.modelcontextprotocol.io/migration/#httpx-and-httpx-sse-replaced-by-httpx2)).
- ನಿಮ್ಮ stdio ಕಾರ್ಯವಿಧಾನವು ಸರ್ವರ್ ಪ್ರಾರಂಭಿಸುವ sampling, elicitation ಅಥವಾ
  roots ಮೇಲೆ ಅವಲಂಬಿತವಾಗಿದ್ದರೆ, ಮಾರ್ಗದರ್ಶಿಯು ಇದನ್ನು ಒದಗಿಸಲು ಹೇಳುತ್ತದೆ `mode="legacy"`. 2026-07-28 ರ ಸಂಪರ್ಕವು
  ಇವುಗಳನ್ನು ಇದರಿಂದ ನಿರಾಕರಿಸುತ್ತದೆ `NoBackChannelError`.

## ಹಂಚಿಕೊಂಡ ಟ್ರಾನ್ಸ್‌ಕ್ರಿಪ್ಟ್ ಅನ್ನು ಚಲಾಯಿಸಿ

ಇಲ್ಲಿ ಕಾಣುವ [ಸ್ಥಿತಿರಹಿತ ಕೋರ್ ಪಾಠ](../../17-stateless-core/README.md) ಒಂದು
[ವೈರ್ ಟ್ರಾನ್ಸ್‌ಕ್ರಿಪ್ಟ್ ಹೊಂದಿದೆ](../../../../../03-GettingStarted/17-stateless-core/wire-transcript.json) ಪ್ರತಿಯೊಂದು
ಭಾಷೆಯ ಸರ್ವರ್ ಮರುಚಲಾಯಿಸಬೇಕು. ಇಲ್ಲಿಂದ
`03-GettingStarted\17-stateless-core\solution\python`:

```powershell
python -m pip install -r requirements.txt
python -W error ..\..\test_transcript.py -- python -W error server.py
```

ನಿರೀಕ್ಷಿಸಿ `Ran 1 test` ಮತ್ತು `OK`. ಈ ಮಾರ್ಗಸೂಚಿಗಾಗಿ ಆ ಫಲಿತಾಂಶವನ್ನು ಗಮನಿಸಲಾಗಿದೆ.

ನಂತರ ಈ ಪ್ರಯೋಗಾಲಯದ ಪರೀಕ್ಷಾ ಸಮೂಹವನ್ನು ಇಲ್ಲಿಂದ ಚಲಾಯಿಸಿ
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