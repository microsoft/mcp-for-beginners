# MCP server wey dem implement

Dis lesson dey target [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Use CPython **3.13.17**, **mcp 2.3.0**, and optional Inspector **2.18.0**.
Di [shared source](../../../../11-MCPServerHandsOnLabs/solution/server.py) dey use the official SDK
high-level `MCPServer` class.
Make we allow 45–90 minutes, no count setup. Complete [lab 04](../04-Database/README.md)
and set up the restricted database login make e run the real client. The
offline protocol tests need only the [local setup](../solution/README.md#run-without-external-services).

## Wetin you go learn

- Build MCP server wey dey organized wit the current official SDK.
- Connect connection pooling and clear error handling.
- Create tools to inspect schema and run queries.
- Limit RLS context to one operation.
- Add health checks and observability.
- Test am locally and connect compatible VS Code host.

## Read the composition roots

The [server factory](../../../../11-MCPServerHandsOnLabs/solution/server.py) dey accept `Repository`, wan
`Embedder`, and one trusted `Principal`. E register five tools in stable order.
The production `main` dey build those dependencies inside the SDK lifespan;
tests inject external boundaries but still use the real SDK router.

The two key imports, copied from the tested source, be:

```python
from mcp import types
from mcp.server.mcpserver import Context, MCPServer
```

`Context` dey apply to one request. E provide current protocol metadata and MRTR
input responses. E no be place to keep one user/store selection for future
calls, and dem don deprecate its protocol log-notification helpers for
2026-07-28; log through Python's `logging` module to stderr instead.

`dependencies` inside [retail.py](../../../../11-MCPServerHandsOnLabs/solution/retail.py) dey open and close the asyncpg
pool, Entra credential, and HTTP client. Startup no go allow superuser and
`BYPASSRLS` runtime roles. Follow [lab 04](../04-Database/README.md) make sure
say the role no be owner too, and e get only the intended grants.

## Discover before you call tools

Run [client.py](../../../../11-MCPServerHandsOnLabs/solution/client.py), no use old initialization sequence.
E dey use `Client(..., mode="2026-07-28")` and e send
`client.session.send_discover("2026-07-28")` before `client.call_tool`.
E check the response with `types.DiscoverResult.model_validate`, use
that result, and check say `client.session.protocol_version` na `2026-07-28`.
For SDK 2.3.0, fixed mode preload synthetic discovery: if you call
`client.session.discover()` by itself, e fit return that cache without contacting the
server. Sending the request directly confirm say the server really support am.

The SDK dey build per-request reserved metadata and serialize Python
snake_case fields to protocol names. Successful wire responses get
`resultType: "complete"`; MRTR responses get `resultType: "input_required"`.
Unsupported versions fail wit `-32022`, as the wire test show.

No add connection/session initialization options. Store and date arguments
belong to each request. The app deliberately use stdio for local exercise;
remote Streamable HTTP need the separate
[authorization boundary](../02-Security/README.md#design-a-remote-http-authorization-boundary).

## Run the application

Complete [setup](../solution/README.md) and prepare a database first.
From `solution`, with trusted environment values supplied:

```powershell
.\.venv\Scripts\python.exe client.py
```

Dis start the server as child process, discover am, and request the
Seattle report for `[2026-01-01, 2027-01-01)`. With the synthetic seed data,
the report get Rain jacket, two units, revenue `"160.00"`. Errors make
the client fail instead of printing empty "successful" result.

To make another host launch the process, set am up to run `server.py`
wit the same virtual environment. No print banners or diagnostic
data to stdout by hand; the stdio transport dey control stdout. Logging use stderr.

## Check health and failures

`health(store_id)` authorizes the store and check the database using the same
transaction-scoped path wey the data tools dey use. E no be public endpoint for
administration wey no need authentication. `schema(store_id)` dey return table/column metadata
wey the restricted role fit see, no be customer record contents.

Run the offline protocol tests before you connect external services:

```powershell
.\.venv\Scripts\python.exe -m pytest -q tests\test_protocol.py tests\test_stdio.py
```

The tests run every tool through official SDK routing and check the raw
stdio protocol on its own. Dem no confirm say live database dey ready.

## Practice

Trace the `sales_summary` decorator, schema, argument validation, principal
check, repository call, and serialized result. From `solution`, run the
existing invalid-request test:

```powershell
.\.venv\Scripts\python.exe -m pytest -q tests\test_protocol.py -k invalid_or_unauthorized
```

Check its date-range case and confirm say the test expect no dependency calls.
Compare tool error wit protocol error for unsupported revision.

Check wetin you understand: invalid date range na tool error; unsupported
protocol version dey rejected for protocol boundary wit `-32022`.

## Wetin you don learn

The SDK provide protocol mechanics; application code provide bounded
operations and authorization. [Previous: database design](../04-Database/README.md) |
[Next: tool development](../06-Tools/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dis document don translate wit AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). Even tho we dey try make am correct, abeg make you know say automated translation fit get errors or mistakes. Di original document for dia own language na im be di correct source. For important info, make person wey sabi human translation do am. We no go responsible for any misunderstanding or wrong understanding wey fit happen because of dis translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->