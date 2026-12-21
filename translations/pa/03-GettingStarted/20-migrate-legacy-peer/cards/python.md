# Python ਮਾਈਗ੍ਰੇਸ਼ਨ ਕਾਰਡ

> ਇਹ ਪਾਠ ਇਸ ਨੂੰ ਧਿਆਨ ਵਿੱਚ ਰੱਖਦਾ ਹੈ [MCP ਸਪੈਸੀਫਿਕੇਸ਼ਨ 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Python MCP ਸਰਵਰ ਅਤੇ ਕਲਾਇੰਟ ਨੂੰ SDK 1.x ਤੋਂ ਅੱਪਗ੍ਰੇਡ ਕਰਨ ਲਈ ਇਸ ਕਾਰਡ ਦੀ ਵਰਤੋਂ ਕਰੋ
(2025-11-25 ਅਤੇ ਇਸ ਤੋਂ ਪਹਿਲਾਂ) ਤੋਂ MCP Python SDK 2.3.0 ਤੱਕ (2026-07-28). Python ਹੈ
ਲੈਬ ਦਾ ਚਲਾਉਣਯੋਗ ਟ੍ਰੈਕ। ਇੱਥੇ ਹਰ ਸਨਿੱਪਟ ਅਤੇ ਟ੍ਰੇਸ ਨੂੰ ਇਸ ਨਾਲ ਚਲਾਇਆ ਗਿਆ ਸੀ `mcp==2.3.0`
Python 3.13 ਉੱਤੇ। ਅਧਿਕਾਰਕ ਗਾਈਡ ਹੈ
[v2 ਵਿੱਚ ਮਾਈਗ੍ਰੇਟ ਕਰਨਾ](https://py.sdk.modelcontextprotocol.io/migration/).

## ਸਰਵਰ: `FastMCP` ਬਣ ਜਾਂਦਾ ਹੈ `MCPServer`

ਗਾਈਡ ਦਾ
[FastMCP ਦਾ ਨਾਮ ਬਦਲ ਕੇ MCPServer ਕੀਤਾ ਗਿਆ](https://py.sdk.modelcontextprotocol.io/migration/#fastmcp-renamed-to-mcpserver)
ਭਾਗ ਨਾਮ ਬਦਲਣ ਬਾਰੇ ਦੱਸਦਾ ਹੈ। `mcp.server.fastmcp` ਪੈਕੇਜ ਹੁਣ ਮੌਜੂਦ ਨਹੀਂ ਹੈ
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

ਇੱਕ ਟੂਲ ਦੇ ਅੰਦਰ, `ctx.fastmcp` ਹੁਣ ਹੈ `ctx.mcp_server`। ਤੁਹਾਡੇ `@server.tool()`
ਫੰਕਸ਼ਨਾਂ ਵਿੱਚ ਹੋਰ ਕੋਈ ਤਬਦੀਲੀ ਨਹੀਂ ਹੁੰਦੀ। stdio ਉੱਤੇ, `server.run()` ਜਵਾਬ ਦਿੰਦਾ ਹੈ
`server/discover` ਅਤੇ ਹਰ ਬੇਨਤੀ ਲਈ `_meta` 2026-07-28 ਲਈ, ਅਤੇ ਇਹ ਹਾਲੇ ਵੀ ਸਵੀਕਾਰ ਕਰਦਾ ਹੈ
ਇੱਕ `initialize` ਪੁਰਾਣੇ ਕਲਾਇੰਟ ਤੋਂ ਹੈਂਡਸ਼ੇਕ। ਇਸੇ ਲਈ ਇੱਕ ਪ੍ਰਕਿਰਿਆ ਹੇਠਾਂ ਦਿੱਤੇ ਪਹਿਲਾਂ ਅਤੇ ਬਾਅਦ ਦੇ ਦੋਵੇਂ ਟ੍ਰੇਸ ਤਿਆਰ ਕਰ ਸਕਦੀ ਹੈ
।

## ਕਲਾਇੰਟ: ਸਪਸ਼ਟ ਲੇਅਰਿੰਗ ਹੁਣ ਬਣ ਜਾਂਦੀ ਹੈ `Client(target)`

1.x ਵਿੱਚ, ਤੁਸੀਂ ਤਿੰਨ ਲੇਅਰਾਂ ਆਪ ਬਣਾਉਂਦੇ ਸੀ: ਇੱਕ ਟ੍ਰਾਂਸਪੋਰਟ, ਇੱਕ ਸੈਸ਼ਨ ਅਤੇ ਇੱਕ
`initialize` ਹੈਂਡਸ਼ੇਕ। ਇਹ ਲੇਅਰਿੰਗ 2.3.0 ਉੱਤੇ ਵੀ ਚੱਲਦੀ ਹੈ ਅਤੇ ਹਾਲੇ ਵੀ ਇਸ ਪ੍ਰੋਟੋਕੋਲ ਵਿੱਚ ਸੰਚਾਰ ਕਰਦੀ ਹੈ
2025-11-25। ਲੈਬ ਇਸ ਤਰ੍ਹਾਂ ਪਹਿਲਾਂ ਵਾਲਾ ਟ੍ਰੇਸ ਕੈਪਚਰ ਕਰਦੀ ਹੈ (`capture_before` ਵਿੱਚ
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

2.3.0 ਵਿੱਚ, `Client` ਤਿੰਨੇ ਲੇਅਰਾਂ ਸੰਭਾਲਦਾ ਹੈ ਅਤੇ ਪ੍ਰੋਟੋਕੋਲ ਚੁਣਦਾ ਹੈ `mode`
([ਕਲਾਇੰਟ ਦਾ ਮੋਡ='auto' ਮੂਲ ਰੂਪ ਵਿੱਚ ਹੁੰਦਾ ਹੈ](https://py.sdk.modelcontextprotocol.io/migration/#client-defaults-to-modeauto)):

```python
# After: one object, and you choose how it negotiates
from mcp import Client, StdioServerParameters

params = StdioServerParameters(command="python", args=["modern_peer.py"])
async with Client(params) as client:  # mode="auto"
    result = await client.call_tool("get_forecast", {"city": "Seattle"})
    print(client.protocol_version, result.structured_content)
```

| `mode` | ਸਭ ਤੋਂ ਪਹਿਲਾਂ ਵਾਇਰ ਉੱਤੇ ਕੀ ਜਾਂਦਾ ਹੈ | ਇਸ ਦੇ ਮੁਕਾਬਲੇ `modern_peer.py` |
| --- | --- | --- |
| `"auto"` (ਮੂਲ) | `server/discover`। ਪੁਰਾਣੇ ਜਵਾਬ ਉੱਤੇ, ਇਹ ਵਾਪਸ `initialize`. | `2026-07-28` |
| `"2026-07-28"` | ਕੋਈ ਨਹੀਂ। ਕਲਾਇੰਟ ਬਿਨਾਂ ਜਾਂਚ ਦੇ ਵਰਜਨ ਅਪਣਾ ਲੈਂਦਾ ਹੈ। | `2026-07-28` |
| `"legacy"` | `initialize`, ਬਾਈਟ-ਦਰ-ਬਾਈਟ 1.x ਵਾਂਗ। | `2025-11-25` |

ਤੀਜੇ ਕਾਲਮ ਵਿੱਚ ਚਲਾਉਣ ਨਾਲ ਛਪਿਆ ਹੋਇਆ `client.protocol_version` ਦਿਖਾਇਆ ਗਿਆ ਹੈ
ਹਰ ਮੋਡ ਨਾਲ ਸਨਿੱਪਟ। `mode` ਫੀਲਡ ਅਤੇ ਇਸ ਦੀ ਡੌਕਸਟ੍ਰਿੰਗ ਇੱਥੇ ਹਨ
`mcp/client/client.py` L335-342 ਉੱਤੇ, ਅਤੇ `Client.__aenter__` (L452-475) ਇਸ ਦੇ ਅਨੁਸਾਰ ਸ਼ਾਖਾਵਾਂ ਬਣਾਉਂਦਾ ਹੈ:
ਇਸ ਉੱਤੇ `"legacy"` ਕਾਲ ਕਰਦਾ ਹੈ `initialize`, `"auto"` ਕਾਲ ਕਰਦਾ ਹੈ `negotiate_auto`, ਅਤੇ ਇੱਕ
ਪਿੰਨ ਕਾਲ ਕਰਦਾ ਹੈ `adopt` ਬਿਨਾਂ ਜਾਂਚ ਦੇ (L467).

### ਇਨ੍ਹਾਂ ਮੂਲ ਵਿਹਾਰਾਂ ਉੱਤੇ ਭਰੋਸਾ ਕਰਨ ਤੋਂ ਪਹਿਲਾਂ ਜਾਣ ਲਵੋ

- **`mode="auto"` ਲਗਭਗ ਹਰ ਗਲਤੀ ਉੱਤੇ ਵਾਪਸ ਜਾਂਦਾ ਹੈ.** `negotiate_auto`
  (`mcp/client/_probe.py` L52-114) ਕਾਲ ਕਰਦਾ ਹੈ `initialize()` ਹਰ JSON-RPC
  ਗਲਤੀ ਲਈ, ਸਿਵਾਏ ਉਸ -32022 ਦੇ ਜਿਸ ਵਿੱਚ ਕੋਈ ਸਾਂਝਾ ਵਰਜਨ ਨਾ ਹੋਵੇ (L71-81)। HTTP ਉੱਤੇ,
  ਟ੍ਰਾਂਸਪੋਰਟ ਇੱਕ ਸਧਾਰਨ 401 ਨੂੰ JSON-RPC ਗਲਤੀ ਵਿੱਚ ਬਦਲ ਦਿੰਦਾ ਹੈ, ਇਸ ਲਈ ਗੁੰਮ ਟੋਕਨ
  ਕਨੈਕਸ਼ਨ ਨੂੰ ਡਾਊਨਗ੍ਰੇਡ ਕਰ ਦਿੰਦਾ ਹੈ। ਟੈਸਟ
  `test_sdk_auto_mode_downgrades_on_a_bare_401` ਇਸ ਨੂੰ ਦਰਜ ਕਰਦਾ ਹੈ। ਲੈਬ ਦਾ
  `negotiate()` ਹੋਰ ਸਖ਼ਤ ਹੈ: ਇਜਾਜ਼ਤ ਦੀ ਗਲਤੀ ਜਾਂ HTTP 401/403 ਕਦੇ ਵੀ
  ਯੁੱਗ ਨਹੀਂ ਚੁਣਦਾ।
- **ਇੱਕ ਪਿੰਨ ਕੀਤਾ ਹੋਇਆ `mode` ਕੋਈ ਜਾਂਚ ਨਹੀਂ ਭੇਜਦਾ.** ਉਸ ਪੁਰਾਣੇ ਸਰਵਰ ਦੇ ਮੁਕਾਬਲੇ ਜੋ ਜਾਂਚ ਨਹੀਂ ਕਰਦਾ
  ਲਈ `initialize`ਪਹਿਲੀ ਬੇਨਤੀ ਤੁਹਾਡੀ ਅਸਲ `tools/call`ਹੈ, ਅਤੇ ਪੁਰਾਣਾ
  ਸਰਵਰ ਇਸ ਨੂੰ ਚਲਾਉਂਦਾ ਹੈ। SDK ਬਾਅਦ ਵਿੱਚ ਜਵਾਬ ਰੱਦ ਕਰ ਦਿੰਦਾ ਹੈ, ਕਿਉਂਕਿ ਨਤੀਜੇ ਵਿੱਚ
  ਨਹੀਂ ਹੈ `resultType`। ਟੈਸਟ
  `test_sdk_pinned_mode_skips_the_probe_so_the_trace_guard_catches_it` ਦਿਖਾਉਂਦਾ ਹੈ ਕਿ
  ਕਲਾਇੰਟ ਨੂੰ ਪਤਾ ਲੱਗਣ ਤੋਂ ਪਹਿਲਾਂ ਕਾਲ ਚੱਲ ਗਈ ਸੀ। ਜੇ ਸਾਈਡ ਇਫੈਕਟ ਮਹੱਤਵਪੂਰਨ ਹਨ, ਤਾਂ ਪਹਿਲਾਂ ਜਾਂਚ ਕਰੋ
  ਨਾਲ `negotiate()` ਇਸ ਲੈਬ ਵਿੱਚ, ਜਾਂ ਵਰਤੋ `mode="auto"` ਆਪਣੀ ਪ੍ਰਮਾਣਿਕਤਾ
  ਸੰਭਾਲਣ ਦੇ ਨਾਲ।

ਵਿੱਚ ਜਾਂਚ ਦਾ ਸਮਾਂ-ਮੁੱਕਣ `mode="auto"` ਹੈ `DISCOVER_TIMEOUT_SECONDS = 10.0`
(`mcp/client/session.py` L68)। ਇਹ `Client` ਆਰਗੂਮੈਂਟ ਨਹੀਂ ਹੈ, ਇਸ ਲਈ ਲੈਬ ਦਾ
`negotiate()` ਇਸ ਦੀ ਬਜਾਏ ਲੈਂਦਾ ਹੈ `probe_timeout` , ਅਤੇ ਟੈਸਟ 0.5 ਸਕਿੰਟ ਪਾਸ ਕਰਦੇ ਹਨ।

## ਕੈਪਚਰ ਕੀਤਾ ਟ੍ਰੇਸ

ਇੱਥੇ ਉਹੀ `get_forecast` ਕਾਲ ਉਸੇ `modern_peer.py`ਦੇ ਮੁਕਾਬਲੇ, ਇੱਥੋਂ
ਕਮਿਟ ਕੀਤੇ ਟ੍ਰੇਸ। ਲਾਈਨਾਂ ਨੂੰ ਇੱਥੇ ਛੋਟਾ ਕੀਤਾ ਗਿਆ ਹੈ `…`.

**ਪਹਿਲਾਂ** (`traces/before-2025-11-25.jsonl`): ਇੱਕ ਹੈਂਡਸ਼ੇਕ, ਫਿਰ ਸਧਾਰਨ ਬੇਨਤੀਆਂ।

```json
{"seq": 1, "dir": "client->server", "message": {"jsonrpc": "2.0", "id": 1, "method": "initialize", "params": {"protocolVersion": "2025-11-25", "capabilities": {}, "clientInfo": {"name": "migration-lab", "version": "1.0.0"}}}}
{"seq": 2, "dir": "server->client", "message": {"jsonrpc": "2.0", "id": 1, "result": {"capabilities": {…}, "protocolVersion": "2025-11-25", "serverInfo": {"name": "modern-weather", "version": "2.0.0"}}}}
{"seq": 3, "dir": "client->server", "message": {"jsonrpc": "2.0", "method": "notifications/initialized"}}
{"seq": 7, "dir": "client->server", "message": {"jsonrpc": "2.0", "id": 3, "method": "tools/call", "params": {"name": "get_forecast", "arguments": {"city": "Seattle"}}}}
{"seq": 8, "dir": "server->client", "message": {"jsonrpc": "2.0", "id": 3, "result": {"content": […], "isError": false, "structuredContent": {"city": "Seattle", "temperature_c": 21.5, "conditions": "sunny"}}}}
```

**ਬਾਅਦ** (`traces/after-2026-07-28.jsonl`): ਇੱਕ ਜਾਂਚ, ਫਿਰ ਹਰ ਬੇਨਤੀ
ਆਪਣਾ `_meta`ਨਾਲ ਲੈ ਕੇ ਜਾਂਦੀ ਹੈ, ਅਤੇ ਹਰ ਨਤੀਜੇ ਵਿੱਚ ਇੱਕ `resultType`.

```json
{"seq": 2, "dir": "client->server", "message": {"jsonrpc": "2.0", "id": 1, "method": "server/discover", "params": {"_meta": {"io.modelcontextprotocol/protocolVersion": "2026-07-28", "io.modelcontextprotocol/clientInfo": {"name": "migration-lab", "version": "1.0.0"}, "io.modelcontextprotocol/clientCapabilities": {}}}}}
{"seq": 3, "dir": "server->client", "message": {"jsonrpc": "2.0", "id": 1, "result": {"cacheScope": "private", "capabilities": {…}, "resultType": "complete", "supportedVersions": ["2026-07-28"], "ttlMs": 0, "_meta": {"io.modelcontextprotocol/serverInfo": {"name": "modern-weather", "version": "2.0.0"}}}}}
{"seq": 7, "dir": "client->server", "message": {"jsonrpc": "2.0", "id": 3, "method": "tools/call", "params": {"name": "get_forecast", "arguments": {"city": "Seattle"}, "_meta": {"io.modelcontextprotocol/protocolVersion": "2026-07-28", …}}}}
{"seq": 8, "dir": "server->client", "message": {"jsonrpc": "2.0", "id": 3, "result": {"content": […], "isError": false, "resultType": "complete", "structuredContent": {"city": "Seattle", "temperature_c": 21.5, "conditions": "sunny"}, "_meta": {…}}}}
```

ਨਾਮ ਬਦਲੇ ਹੋਏ ਇੰਪੋਰਟਾਂ ਨਾਲ ਇਹ ਕੁਝ ਨਹੀਂ ਦਿਸਦਾ। ਟ੍ਰੇਸ ਇਹ ਦਿਖਾਉਂਦਾ ਹੈ: ਕੋਈ `initialize`ਨਹੀਂ, ਕੋਈ
`notifications/initialized`ਨਹੀਂ, ਅਤੇ ਹਰ ਬੇਨਤੀ ਉੱਤੇ ਇੱਕ ਵਰਜਨ। `prove_revision()`
ਵਿੱਚ `probe_client.py` ਇੱਕ ਟ੍ਰੇਸ ਪੜ੍ਹਦਾ ਹੈ ਅਤੇ ਵਾਪਸ ਦਿੰਦਾ ਹੈ `legacy 2025-11-25` ਲਈ
ਪਹਿਲੀ ਫਾਈਲ ਅਤੇ `modern 2026-07-28` ਦੂਜੀ ਲਈ।
`test_committed_traces_prove_old_and_new` ਇਸ ਦੀ ਜਾਂਚ ਕਰਦਾ ਹੈ, ਅਤੇ
`test_fresh_captures_match_the_committed_traces` ਜੇ ਨਵਾਂ ਕੈਪਚਰ
ਕਮਿਟ ਕੀਤੀਆਂ ਫਾਈਲਾਂ ਤੋਂ ਵੱਖਰਾ ਹੋਵੇ ਤਾਂ ਅਸਫਲ ਹੁੰਦਾ ਹੈ।

## SDK 2.3 ਦੀਆਂ ਜਾਂਚਾਂ `x-mcp-header` ਜਦੋਂ ਤੁਸੀਂ ਕੋਈ ਟੂਲ ਰਜਿਸਟਰ ਕਰਦੇ ਹੋ

2026-07-28 ਦੇ ਟੂਲ ਪੰਨੇ ਵਿੱਚ ਕਿਹਾ ਗਿਆ ਹੈ `x-mcp-header` “ਕੇਵਲ ਉਹਨਾਂ ਉੱਤੇ ਲਾਗੂ ਕੀਤਾ ਜਾਣਾ ਲਾਜ਼ਮੀ ਹੈ
ਜਿਨ੍ਹਾਂ ਦੇ ਪੈਰਾਮੀਟਰ ਮੁੱਢਲੀਆਂ ਕਿਸਮਾਂ ਦੇ ਹੋਣ (integer, string, boolean)। ਜਿਨ੍ਹਾਂ ਪੈਰਾਮੀਟਰਾਂ ਦੀ
ਕਿਸਮ number ਹੈ, ਉਹ ਮਨਜ਼ੂਰ ਨਹੀਂ ਹਨ”
([ਟੂਲ ਪਰਿਭਾਸ਼ਾਵਾਂ](https://modelcontextprotocol.io/specification/2026-07-28/server/tools)).
2.3.0 ਤੋਂ, SDK ਇਹ ਜਾਂਚ ਟੂਲ ਰਜਿਸਟਰ ਕਰਦੇ ਸਮੇਂ ਕਰਦਾ ਹੈ, ਨਾ ਕਿ ਜਦੋਂ ਕੋਈ ਕਲਾਇੰਟ
ਇਸ ਨੂੰ ਕਾਲ ਕਰਦਾ ਹੈ।
[2.3.0 ਰਿਲੀਜ਼ ਨੋਟਸ](https://github.com/modelcontextprotocol/python-sdk/releases/tag/v2.3.0)
ਕਹਿੰਦੇ ਹਨ `@mcp.tool()`, `add_tool`, ਅਤੇ `Tool.from_function` ਉਠਾਉਂਦੇ ਹਨ
`InvalidSignature` (PR #3620)। ਇੰਸਟਾਲ ਕੀਤੇ SDK ਵਿੱਚ, ਇਹ raise ਇੱਥੇ ਹੈ
`mcp/server/mcpserver/tools/base.py` L109 ਉੱਤੇ, ਅਤੇ ਨਿਯਮ ਇੱਥੇ ਹਨ
`mcp/shared/inbound.py` L191-232 ਉੱਤੇ।

```python
from typing import Annotated

from pydantic import Field

@server.tool()  # raises InvalidSignature: ... invalid x-mcp-header annotation ...
def by_number(region: Annotated[float, Field(json_schema_extra={"x-mcp-header": "Region"})]) -> str:
    return str(region)
```

`test_x_mcp_header_is_validated_at_registration` ਇਹ ਸਾਬਤ ਕਰਦਾ ਹੈ: `float`
ਪੈਰਾਮੀਟਰ ਡੈਕੋਰੇਟਰ ਉੱਤੇ ਹੀ ਗਲਤੀ ਪੈਦਾ ਕਰਦਾ ਹੈ, ਜਦਕਿ ਉਹੀ ਐਨੋਟੇਸ਼ਨ `str`
ਪੈਰਾਮੀਟਰ ਨੂੰ ਰਜਿਸਟਰ ਕਰਦੀ ਹੈ। ਜੇ 1.x ਸਰਵਰ ਵਿੱਚ `float`,
`str | None`ਪੈਰਾਮੀਟਰ ਦੇ ਤੌਰ 'ਤੇ ਹੈਡਰ ਐਨੋਟੇਸ਼ਨ, ਲਿਸਟ ਜਾਂ enum ਸੀ, ਤਾਂ ਹੁਣ ਇਹ ਇੰਪੋਰਟ ਸਮੇਂ ਹੀ ਅਸਫਲ ਹੋ ਜਾਂਦਾ ਹੈ। ਕਿਸੇ
ਵਿਕਲਪੀ ਹੈਡਰ ਲਈ, ਰਿਲੀਜ਼ ਨੋਟਸ ਦੱਸਦੇ ਹਨ
`Annotated[str | None, WithJsonSchema({"type": "string", "x-mcp-header": "Region"})] = None`.

## ਹੋਰ ਨਾਮ-ਬਦਲਾਅ ਜਿਨ੍ਹਾਂ ਦਾ ਤੁਹਾਨੂੰ ਸਾਹਮਣਾ ਹੋਵੇਗਾ

ਤੋਂ [ਮਾਈਗ੍ਰੇਸ਼ਨ ਗਾਈਡ](https://py.sdk.modelcontextprotocol.io/migration/):

- `McpError` ਹੁਣ ਹੈ `MCPError`
  ([McpError ਦਾ ਨਾਮ ਬਦਲਿਆ ਗਿਆ](https://py.sdk.modelcontextprotocol.io/migration/#mcperror-renamed-to-mcperror)).
- `streamablehttp_client` ਹਟਾ ਦਿੱਤਾ ਗਿਆ ਹੈ। ਇਸ ਦੀ ਥਾਂ ਵਰਤੋ `streamable_http_client`, ਜਾਂ ਇੱਕ
  URL ਸਤਰ ਨੂੰ ਦਿਓ `Client`
  ([streamablehttp_client ਹਟਾਇਆ ਗਿਆ](https://py.sdk.modelcontextprotocol.io/migration/#streamablehttp_client-removed)).
- `httpx` ਅਤੇ `httpx-sse` ਦੀ ਥਾਂ ਵਰਤੇ ਜਾਂਦੇ ਹਨ `httpx2`
  ([httpx2 ਦੀ ਤਬਦੀਲੀ](https://py.sdk.modelcontextprotocol.io/migration/#httpx-and-httpx-sse-replaced-by-httpx2)).
- ਜੇ ਤੁਹਾਡਾ stdio ਵਰਕਫਲੋ ਸਰਵਰ ਵੱਲੋਂ ਸ਼ੁਰੂ ਕੀਤੇ sampling, elicitation ਜਾਂ
  roots ਉੱਤੇ ਨਿਰਭਰ ਕਰਦਾ ਹੈ, ਤਾਂ ਗਾਈਡ ਮੁਤਾਬਕ ਇਹ ਦਿਓ `mode="legacy"`। 2026-07-28 ਦਾ ਕਨੈਕਸ਼ਨ
  ਇਨ੍ਹਾਂ ਨੂੰ ਇਸ ਨਾਲ ਰੱਦ ਕਰਦਾ ਹੈ `NoBackChannelError`.

## ਸਾਂਝਾ ਟ੍ਰਾਂਸਕ੍ਰਿਪਟ ਚਲਾਓ

ਇਸ [ਸਟੇਟਲੈੱਸ ਕੋਰ ਪਾਠ](../../17-stateless-core/README.md) ਵਿੱਚ ਇੱਕ
[ਵਾਇਰ ਟ੍ਰਾਂਸਕ੍ਰਿਪਟ ਹੈ](../../../../../03-GettingStarted/17-stateless-core/wire-transcript.json) ਜਿਸ ਨੂੰ ਹਰ
ਭਾਸ਼ਾ ਦੇ ਸਰਵਰ ਨੇ ਮੁੜ ਚਲਾਉਣਾ ਹੈ। ਇੱਥੋਂ
`03-GettingStarted\17-stateless-core\solution\python`:

```powershell
python -m pip install -r requirements.txt
python -W error ..\..\test_transcript.py -- python -W error server.py
```

ਇਹ ਉਮੀਦ ਕਰੋ `Ran 1 test` ਅਤੇ `OK`। ਇਹ ਨਤੀਜਾ ਇਸ ਕਾਰਡ ਲਈ ਦੇਖਿਆ ਗਿਆ ਸੀ।

ਫਿਰ ਇਸ ਲੈਬ ਦਾ ਟੈਸਟ-ਸੂਟ ਇੱਥੋਂ ਚਲਾਓ
`03-GettingStarted\20-migrate-legacy-peer\solution\python` (ਇਸ ਦਾ ਵੇਰਵਾ ਵੇਖਣ ਲਈ
[README](../solution/python/README.md)):

```powershell
python -W error -m unittest -v test_migration
```

ਇਹ ਉਮੀਦ ਕਰੋ `Ran 20 tests` ਅਤੇ `OK`.

ਵੱਲ ਵਾਪਸ ਜਾਓ [ਪਾਠ ਦੀ ਝਲਕ](../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ਅਸਵੀਕਾਰੋਪਣ**:
ਇਸ ਦਸਤਾਵੇਜ਼ ਦਾ ਅਨੁਵਾਦ ਏਆਈ ਅਨੁਵਾਦ ਸੇਵਾ [Co-op Translator](https://github.com/Azure/co-op-translator) ਦੀ ਵਰਤੋਂ ਕਰਕੇ ਕੀਤਾ ਗਿਆ ਹੈ। ਜਦੋਂ ਕਿ ਅਸੀਂ ਸਹੀਤਾਵਾਂ ਲਈ ਯਤਨਸ਼ੀਲ ਹਾਂ, ਕਿਰਪਾ ਕਰਕੇ ਧਿਆਨ ਰੱਖੋ ਕਿ ਸਵੈਚਾਲਿਤ ਅਨੁਵਾਦਾਂ ਵਿੱਚ ਗਲਤੀਆਂ ਜਾਂ ਅਸਮੱਤਿਆਵਾਂ ਹੋ ਸਕਦੀਆਂ ਹਨ। ਮੂਲ ਦਸਤਾਵੇਜ਼ ਆਪਣੀ ਮੂਲ ਭਾਸ਼ਾ ਵਿੱਚ ਅਧਿਕਾਰਕ ਸਰੋਤ ਮੰਨਿਆ ਜਾਣਾ ਚਾਹੀਦਾ ਹੈ। ਜਰੂਰੀ ਜਾਣਕਾਰੀ ਲਈ, ਪੇਸ਼ੇਵਰ ਮਨੁੱਖੀ ਅਨੁਵਾਦ ਦੀ ਸਿਫ਼ਾਰਸ਼ ਕੀਤੀ ਜਾਂਦੀ ਹੈ। ਅਸੀਂ ਇਸ ਅਨੁਵਾਦ ਦੇ ਉਪਯੋਗ ਤੋਂ ਪੈਦਾ ਹੋਣ ਵਾਲੀਆਂ ਕਿਸੇ ਵੀ ਗਲਤਫਹਿਮੀਆਂ ਜਾਂ ਗਲਤ ਵਿਆਖਿਆਵਾਂ ਲਈ ਜਵਾਬਦੇਹ ਨਹੀਂ ਹਾਂ।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->