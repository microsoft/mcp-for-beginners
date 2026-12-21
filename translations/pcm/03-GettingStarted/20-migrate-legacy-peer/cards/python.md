# Python migration guide

> Dis lesson target [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Use dis guide take move Python MCP server and client from SDK 1.x
(2025-11-25 and before) go MCP Python SDK 2.3.0 (2026-07-28). Python na di
lab wey you fit run. Dem run every snippet and trace wey dey here with `mcp==2.3.0`
for Python 3.13. Di official guide dey
[Migration to v2](https://py.sdk.modelcontextprotocol.io/migration/).

## Server: `FastMCP` turns to `MCPServer`

Di guide
[FastMCP don change name to MCPServer](https://py.sdk.modelcontextprotocol.io/migration/#fastmcp-renamed-to-mcpserver)
section explain di name change. Di `mcp.server.fastmcp` package no dey again for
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

Inside tool, `ctx.fastmcp` na now `ctx.mcp_server`. Your `@server.tool()`
functions no change otherwise. For stdio, `server.run()` dey answer
`server/discover` and for each request `_meta` for 2026-07-28, and e still accept
one `initialize` handshake from old client. Na why one process fit
show both di before and after traces wey dey below.

## Client: clear layering don turn to `Client(target)`

For 1.x, na you build di three layers: transport, session, and
`initialize` handshake. Di layering still dey work for 2.3.0, and e still use
2025-11-25. Na so di lab capture di before trace (`capture_before` inside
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

For 2.3.0, `Client` get all di three layers and choose di protocol with `mode`
([Client default na mode='auto'](https://py.sdk.modelcontextprotocol.io/migration/#client-defaults-to-modeauto)):

```python
# After: one object, and you choose how it negotiates
from mcp import Client, StdioServerParameters

params = StdioServerParameters(command="python", args=["modern_peer.py"])
async with Client(params) as client:  # mode="auto"
    result = await client.call_tool("get_forecast", {"city": "Seattle"})
    print(client.protocol_version, result.structured_content)
```

| `mode` | Wetin go first pass for di wire | Against `modern_peer.py` |
| --- | --- | --- |
| `"auto"` (default) | `server/discover`. For legacy answer, e fall back to `initialize`. | `2026-07-28` |
| `"2026-07-28"` | Nothing. Di client use di version without probe. | `2026-07-28` |
| `"legacy"` | `initialize`, byte-for-byte just like 1.x. | `2025-11-25` |

Di third column na di printed `client.protocol_version` from running di
snippet with each mode. Di `mode` field and im docstring dey for
`mcp/client/client.py` L335-342, and `Client.__aenter__` (L452-475) branches
based on am: `"legacy"` calls `initialize`, `"auto"` calls `negotiate_auto`, and one
pin calls `adopt` wey no get probe (L467).

### Two default settings wey you suppose know before you rely on dem

- **`mode="auto"` fall back for almost any error.** `negotiate_auto`
  (`mcp/client/_probe.py` L52-114) calls `initialize()` for every JSON-RPC
  error, except -32022 when una no get any version wey una both support (L71-81). For HTTP, di
  transport turn bare 401 to JSON-RPC error, so if token no dey
  e downgrade di connection. Di test
  `test_sdk_auto_mode_downgrades_on_a_bare_401` record am. Di lab
  `negotiate()` strict pass: permission error or HTTP 401/403 no ever choose
  any era.
- **One pinned `mode` no dey send probe.** Against old server wey no check
  for `initialize`, di first request na your real `tools/call`, and di old
  server run am. SDK reject di reply afterward, because di result get
  no `resultType`. Di test
  `test_sdk_pinned_mode_skips_the_probe_so_the_trace_guard_catches_it` show say
  di call don run before di client notice. If side effect matter, probe first
  with `negotiate()` for dis lab, or use `mode="auto"` with your own auth
  handling.

Di probe timeout for `mode="auto"` na `DISCOVER_TIMEOUT_SECONDS = 10.0`
(`mcp/client/session.py` L68). E no be `Client` argument, so di lab
`negotiate()` use `probe_timeout` instead, and di tests pass 0.5 seconds.

## Di trace wey dem capture

Na dis same `get_forecast` call against di same `modern_peer.py`, from
di traces wey dem commit. Dem trim di lines with `…`.

**Before** (`traces/before-2025-11-25.jsonl`): handshake, then bare requests.

```json
{"seq": 1, "dir": "client->server", "message": {"jsonrpc": "2.0", "id": 1, "method": "initialize", "params": {"protocolVersion": "2025-11-25", "capabilities": {}, "clientInfo": {"name": "migration-lab", "version": "1.0.0"}}}}
{"seq": 2, "dir": "server->client", "message": {"jsonrpc": "2.0", "id": 1, "result": {"capabilities": {…}, "protocolVersion": "2025-11-25", "serverInfo": {"name": "modern-weather", "version": "2.0.0"}}}}
{"seq": 3, "dir": "client->server", "message": {"jsonrpc": "2.0", "method": "notifications/initialized"}}
{"seq": 7, "dir": "client->server", "message": {"jsonrpc": "2.0", "id": 3, "method": "tools/call", "params": {"name": "get_forecast", "arguments": {"city": "Seattle"}}}}
{"seq": 8, "dir": "server->client", "message": {"jsonrpc": "2.0", "id": 3, "result": {"content": […], "isError": false, "structuredContent": {"city": "Seattle", "temperature_c": 21.5, "conditions": "sunny"}}}}
```

**After** (`traces/after-2026-07-28.jsonl`): one probe, then every request
carry im own `_meta`, and every result get one `resultType`.

```json
{"seq": 2, "dir": "client->server", "message": {"jsonrpc": "2.0", "id": 1, "method": "server/discover", "params": {"_meta": {"io.modelcontextprotocol/protocolVersion": "2026-07-28", "io.modelcontextprotocol/clientInfo": {"name": "migration-lab", "version": "1.0.0"}, "io.modelcontextprotocol/clientCapabilities": {}}}}}
{"seq": 3, "dir": "server->client", "message": {"jsonrpc": "2.0", "id": 1, "result": {"cacheScope": "private", "capabilities": {…}, "resultType": "complete", "supportedVersions": ["2026-07-28"], "ttlMs": 0, "_meta": {"io.modelcontextprotocol/serverInfo": {"name": "modern-weather", "version": "2.0.0"}}}}}
{"seq": 7, "dir": "client->server", "message": {"jsonrpc": "2.0", "id": 3, "method": "tools/call", "params": {"name": "get_forecast", "arguments": {"city": "Seattle"}, "_meta": {"io.modelcontextprotocol/protocolVersion": "2026-07-28", …}}}}
{"seq": 8, "dir": "server->client", "message": {"jsonrpc": "2.0", "id": 3, "result": {"content": […], "isError": false, "resultType": "complete", "structuredContent": {"city": "Seattle", "temperature_c": 21.5, "conditions": "sunny"}, "_meta": {…}}}}
```

Renamed imports no show any of dis. Di trace show am: no `initialize`, no
`notifications/initialized`, and version for every request. `prove_revision()`
inside `probe_client.py` read trace and return `legacy 2025-11-25` for di
first file and `modern 2026-07-28` for di second one.
`test_committed_traces_prove_old_and_new` check am, and
`test_fresh_captures_match_the_committed_traces` fail if any new capture
no match di files wey dem commit.

## SDK 2.3 checks `x-mcp-header` when you register tool

Di tools page for 2026-07-28 talk say `x-mcp-header` "NA ONLY apply am to
parameters wey get primitive types (integer, string, boolean). Parameters wey get
type number no dey allowed"
([Tool definitions](https://modelcontextprotocol.io/specification/2026-07-28/server/tools)).
From 2.3.0, SDK enforce dis when you register di tool, no be when client
call am. Di
[2.3.0 release notes](https://github.com/modelcontextprotocol/python-sdk/releases/tag/v2.3.0)
talk say `@mcp.tool()`, `add_tool`, and `Tool.from_function` raise
`InvalidSignature` (PR #3620). For di SDK wey dem install, di raise dey for
`mcp/server/mcpserver/tools/base.py` L109, and di rules dey for
`mcp/shared/inbound.py` L191-232.

```python
from typing import Annotated

from pydantic import Field

@server.tool()  # raises InvalidSignature: ... invalid x-mcp-header annotation ...
def by_number(region: Annotated[float, Field(json_schema_extra={"x-mcp-header": "Region"})]) -> str:
    return str(region)
```

`test_x_mcp_header_is_validated_at_registration` prove am: di `float`
parameter raise error for di decorator, and di same annotation for `str`
parameter fit register. If 1.x server get header annotation for `float`,
`str | None`, list, or enum parameter, e go fail for import time now. For one
optional header, di release notes give
`Annotated[str | None, WithJsonSchema({"type": "string", "x-mcp-header": "Region"})] = None`.

## Other names wey you go meet

From di [migration guide](https://py.sdk.modelcontextprotocol.io/migration/):

- `McpError` don turn to `MCPError`
  ([McpError don change name](https://py.sdk.modelcontextprotocol.io/migration/#mcperror-renamed-to-mcperror)).
- `streamablehttp_client` don remove. Use `streamable_http_client`, or pass one
  URL string to `Client`
  ([streamablehttp_client don remove](https://py.sdk.modelcontextprotocol.io/migration/#streamablehttp_client-removed)).
- `httpx` and `httpx-sse` dem don replace with `httpx2`
  ([httpx2 swap](https://py.sdk.modelcontextprotocol.io/migration/#httpx-and-httpx-sse-replaced-by-httpx2)).
- If your stdio workflow depend on server-started sampling, elicitation, or
  roots, di guide talk say make you pass `mode="legacy"`. Connection for 2026-07-28
  no accept dem with `NoBackChannelError`.

## Run di shared transcript

Di [stateless core lesson](../../17-stateless-core/README.md) get one
[wire transcript](../../../../../03-GettingStarted/17-stateless-core/wire-transcript.json) wey every
language server must replay. From
`03-GettingStarted\17-stateless-core\solution\python`:

```powershell
python -m pip install -r requirements.txt
python -W error ..\..\test_transcript.py -- python -W error server.py
```

Expect `Ran 1 test` and `OK`. Dem observe dis result for dis guide.

Then run di suite for dis lab from
`03-GettingStarted\20-migrate-legacy-peer\solution\python` (check im
[README](../solution/python/README.md)):

```powershell
python -W error -m unittest -v test_migration
```

Expect `Ran 20 tests` and `OK`.

Go back to di [lesson overview](../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dis document don translate wit AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). Even tho we dey try make am correct, abeg make you know say automated translation fit get errors or mistakes. Di original document for dia own language na im be di correct source. For important info, make person wey sabi human translation do am. We no go responsible for any misunderstanding or wrong understanding wey fit happen because of dis translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->