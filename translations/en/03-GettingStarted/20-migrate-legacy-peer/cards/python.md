# Python migration card

> This lesson targets [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Use this card to move a Python MCP server and client from SDK 1.x
(2025-11-25 and earlier) to MCP Python SDK 2.3.0 (2026-07-28). Python is the
lab's runnable track. Every snippet and trace here was run with `mcp==2.3.0`
on Python 3.13. The official guide is
[Migrating to v2](https://py.sdk.modelcontextprotocol.io/migration/).

## Server: `FastMCP` becomes `MCPServer`

The guide's
[FastMCP renamed to MCPServer](https://py.sdk.modelcontextprotocol.io/migration/#fastmcp-renamed-to-mcpserver)
section gives the rename. The `mcp.server.fastmcp` package no longer exists in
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

Inside a tool, `ctx.fastmcp` is now `ctx.mcp_server`. Your `@server.tool()`
functions don't otherwise change. On stdio, `server.run()` answers
`server/discover` and per-request `_meta` for 2026-07-28, and it still accepts
an `initialize` handshake from an older client. That's why one process can
produce both the before and the after traces below.

## Client: explicit layering becomes `Client(target)`

In 1.x, you built three layers yourself: a transport, a session, and an
`initialize` handshake. That layering still runs on 2.3.0, and it still speaks
2025-11-25. That's how the lab captures the before trace (`capture_before` in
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

In 2.3.0, `Client` owns all three layers and picks the protocol with `mode`
([Client defaults to mode='auto'](https://py.sdk.modelcontextprotocol.io/migration/#client-defaults-to-modeauto)):

```python
# After: one object, and you choose how it negotiates
from mcp import Client, StdioServerParameters

params = StdioServerParameters(command="python", args=["modern_peer.py"])
async with Client(params) as client:  # mode="auto"
    result = await client.call_tool("get_forecast", {"city": "Seattle"})
    print(client.protocol_version, result.structured_content)
```

| `mode` | What goes on the wire first | Against `modern_peer.py` |
| --- | --- | --- |
| `"auto"` (default) | `server/discover`. On a legacy answer, falls back to `initialize`. | `2026-07-28` |
| `"2026-07-28"` | Nothing. The client adopts the version without a probe. | `2026-07-28` |
| `"legacy"` | `initialize`, byte-for-byte like 1.x. | `2025-11-25` |

The third column is the printed `client.protocol_version` from running the
snippet with each mode. The `mode` field and its docstring are at
`mcp/client/client.py` L335-342, and `Client.__aenter__` (L452-475) branches
on it: `"legacy"` calls `initialize`, `"auto"` calls `negotiate_auto`, and a
pin calls `adopt` with no probe (L467).

### Two defaults to know before you rely on them

- **`mode="auto"` falls back on almost any error.** `negotiate_auto`
  (`mcp/client/_probe.py` L52-114) calls `initialize()` for every JSON-RPC
  error except a -32022 with no mutual version (L71-81). Over HTTP, the
  transport turns a bare 401 into a JSON-RPC error, so a missing token
  downgrades the connection. The test
  `test_sdk_auto_mode_downgrades_on_a_bare_401` records that. The lab's
  `negotiate()` is stricter: a permission error or HTTP 401/403 never selects
  an era.
- **A pinned `mode` sends no probe.** Against an old server that doesn't check
  for `initialize`, the first request is your real `tools/call`, and the old
  server runs it. The SDK rejects the reply afterward, because the result has
  no `resultType`. The test
  `test_sdk_pinned_mode_skips_the_probe_so_the_trace_guard_catches_it` shows
  the call ran before the client noticed. If side effects matter, probe first
  with `negotiate()` in this lab, or use `mode="auto"` with your own auth
  handling.

The probe timeout in `mode="auto"` is `DISCOVER_TIMEOUT_SECONDS = 10.0`
(`mcp/client/session.py` L68). It isn't a `Client` argument, so the lab's
`negotiate()` takes `probe_timeout` instead, and the tests pass 0.5 seconds.

## The captured trace

Here's the same `get_forecast` call against the same `modern_peer.py`, from
the committed traces. Lines are trimmed with `…`.

**Before** (`traces/before-2025-11-25.jsonl`): a handshake, then bare requests.

```json
{"seq": 1, "dir": "client->server", "message": {"jsonrpc": "2.0", "id": 1, "method": "initialize", "params": {"protocolVersion": "2025-11-25", "capabilities": {}, "clientInfo": {"name": "migration-lab", "version": "1.0.0"}}}}
{"seq": 2, "dir": "server->client", "message": {"jsonrpc": "2.0", "id": 1, "result": {"capabilities": {…}, "protocolVersion": "2025-11-25", "serverInfo": {"name": "modern-weather", "version": "2.0.0"}}}}
{"seq": 3, "dir": "client->server", "message": {"jsonrpc": "2.0", "method": "notifications/initialized"}}
{"seq": 7, "dir": "client->server", "message": {"jsonrpc": "2.0", "id": 3, "method": "tools/call", "params": {"name": "get_forecast", "arguments": {"city": "Seattle"}}}}
{"seq": 8, "dir": "server->client", "message": {"jsonrpc": "2.0", "id": 3, "result": {"content": […], "isError": false, "structuredContent": {"city": "Seattle", "temperature_c": 21.5, "conditions": "sunny"}}}}
```

**After** (`traces/after-2026-07-28.jsonl`): one probe, then every request
carries its own `_meta`, and every result has a `resultType`.

```json
{"seq": 2, "dir": "client->server", "message": {"jsonrpc": "2.0", "id": 1, "method": "server/discover", "params": {"_meta": {"io.modelcontextprotocol/protocolVersion": "2026-07-28", "io.modelcontextprotocol/clientInfo": {"name": "migration-lab", "version": "1.0.0"}, "io.modelcontextprotocol/clientCapabilities": {}}}}}
{"seq": 3, "dir": "server->client", "message": {"jsonrpc": "2.0", "id": 1, "result": {"cacheScope": "private", "capabilities": {…}, "resultType": "complete", "supportedVersions": ["2026-07-28"], "ttlMs": 0, "_meta": {"io.modelcontextprotocol/serverInfo": {"name": "modern-weather", "version": "2.0.0"}}}}}
{"seq": 7, "dir": "client->server", "message": {"jsonrpc": "2.0", "id": 3, "method": "tools/call", "params": {"name": "get_forecast", "arguments": {"city": "Seattle"}, "_meta": {"io.modelcontextprotocol/protocolVersion": "2026-07-28", …}}}}
{"seq": 8, "dir": "server->client", "message": {"jsonrpc": "2.0", "id": 3, "result": {"content": […], "isError": false, "resultType": "complete", "structuredContent": {"city": "Seattle", "temperature_c": 21.5, "conditions": "sunny"}, "_meta": {…}}}}
```

Renamed imports don't show any of this. The trace does: no `initialize`, no
`notifications/initialized`, and a version on every request. `prove_revision()`
in `probe_client.py` reads a trace and returns `legacy 2025-11-25` for the
first file and `modern 2026-07-28` for the second.
`test_committed_traces_prove_old_and_new` checks that, and
`test_fresh_captures_match_the_committed_traces` fails if a new capture
differs from the committed files.

## SDK 2.3 checks `x-mcp-header` when you register a tool

The 2026-07-28 tools page says `x-mcp-header` "MUST only be applied to
parameters with primitive types (integer, string, boolean). Parameters with
type number are not permitted"
([Tool definitions](https://modelcontextprotocol.io/specification/2026-07-28/server/tools)).
From 2.3.0, the SDK enforces that when you register the tool, not when a client
calls it. The
[2.3.0 release notes](https://github.com/modelcontextprotocol/python-sdk/releases/tag/v2.3.0)
say `@mcp.tool()`, `add_tool`, and `Tool.from_function` raise
`InvalidSignature` (PR #3620). In the installed SDK, the raise is at
`mcp/server/mcpserver/tools/base.py` L109, and the rules are in
`mcp/shared/inbound.py` L191-232.

```python
from typing import Annotated

from pydantic import Field

@server.tool()  # raises InvalidSignature: ... invalid x-mcp-header annotation ...
def by_number(region: Annotated[float, Field(json_schema_extra={"x-mcp-header": "Region"})]) -> str:
    return str(region)
```

`test_x_mcp_header_is_validated_at_registration` proves it: the `float`
parameter raises at the decorator, and the same annotation on a `str`
parameter registers. If a 1.x server had a header annotation on a `float`,
`str | None`, list, or enum parameter, it now fails at import time. For an
optional header, the release notes give
`Annotated[str | None, WithJsonSchema({"type": "string", "x-mcp-header": "Region"})] = None`.

## Other renames you'll hit

From the [migration guide](https://py.sdk.modelcontextprotocol.io/migration/):

- `McpError` is now `MCPError`
  ([McpError renamed](https://py.sdk.modelcontextprotocol.io/migration/#mcperror-renamed-to-mcperror)).
- `streamablehttp_client` is removed. Use `streamable_http_client`, or pass a
  URL string to `Client`
  ([streamablehttp_client removed](https://py.sdk.modelcontextprotocol.io/migration/#streamablehttp_client-removed)).
- `httpx` and `httpx-sse` are replaced by `httpx2`
  ([httpx2 swap](https://py.sdk.modelcontextprotocol.io/migration/#httpx-and-httpx-sse-replaced-by-httpx2)).
- If your stdio workflow relies on server-initiated sampling, elicitation, or
  roots, the guide says to pass `mode="legacy"`. A 2026-07-28 connection
  refuses them with `NoBackChannelError`.

## Run the shared transcript

The [stateless core lesson](../../17-stateless-core/README.md) has one
[wire transcript](../../../../../03-GettingStarted/17-stateless-core/wire-transcript.json) that every
language's server must replay. From
`03-GettingStarted\17-stateless-core\solution\python`:

```powershell
python -m pip install -r requirements.txt
python -W error ..\..\test_transcript.py -- python -W error server.py
```

Expect `Ran 1 test` and `OK`. That result was observed for this card.

Then run this lab's suite from
`03-GettingStarted\20-migrate-legacy-peer\solution\python` (see its
[README](../solution/python/README.md)):

```powershell
python -W error -m unittest -v test_migration
```

Expect `Ran 20 tests` and `OK`.

Return to the [lesson overview](../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
This document has been translated using AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). While we strive for accuracy, please be aware that automated translations may contain errors or inaccuracies. The original document in its native language should be considered the authoritative source. For critical information, professional human translation is recommended. We are not liable for any misunderstandings or misinterpretations arising from the use of this translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->