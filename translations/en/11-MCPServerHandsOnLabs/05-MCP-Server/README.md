# MCP server implementation

This lesson targets [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Use CPython **3.13.17**, **mcp 2.3.0**, and optional Inspector **2.17.0**.
The [shared source](../../../../11-MCPServerHandsOnLabs/solution/server.py) uses the official SDK's
high-level `MCPServer` class.
Allow 45–90 minutes, excluding setup. Complete [lab 04](../04-Database/README.md)
and configure the restricted database login to run the real client. The
offline protocol tests need only the [local setup](../solution/README.md#run-without-external-services).

## Learning objectives

- Build an organized MCP server with the current official SDK.
- Integrate connection pooling and explicit error handling.
- Create schema-introspection and query-execution tools.
- Scope RLS context to a single operation.
- Add health checks and observability.
- Test locally and connect a compatible VS Code host.

## Read the composition roots

The [server factory](../../../../11-MCPServerHandsOnLabs/solution/server.py) accepts a `Repository`, an
`Embedder`, and a trusted `Principal`. It registers five tools in a stable order.
The production `main` constructs those dependencies within the SDK lifespan;
tests inject external boundaries but still use the real SDK router.

The two key imports, copied from the tested source, are:

```python
from mcp import types
from mcp.server.mcpserver import Context, MCPServer
```

`Context` is request-scoped. It provides current protocol metadata and MRTR
input responses. It isn't a place to retain a user/store selection for future
calls, and its protocol log-notification helpers are deprecated in
2026-07-28; log through Python's `logging` module to stderr instead.

`dependencies` in [retail.py](../../../../11-MCPServerHandsOnLabs/solution/retail.py) opens and closes the asyncpg
pool, Entra credential, and HTTP client. Startup rejects superuser and
`BYPASSRLS` runtime roles. Follow [lab 04](../04-Database/README.md) to ensure
the role is also a non-owner with only the intended grants.

## Discover before calling tools

Run [client.py](../../../../11-MCPServerHandsOnLabs/solution/client.py), not a legacy initialization sequence.
It uses `Client(..., mode="2026-07-28")` and explicitly sends
`client.session.send_discover("2026-07-28")` before `client.call_tool`.
It validates the response with `types.DiscoverResult.model_validate`, adopts
that result, and checks `client.session.protocol_version` is `2026-07-28`.
In SDK 2.3.0, fixed mode preloads synthetic discovery: calling
`client.session.discover()` alone can return that cache without contacting the
server. Sending the request explicitly establishes actual server support.

The SDK constructs per-request reserved metadata and serializes Python
snake_case fields to protocol names. Successful wire responses contain
`resultType: "complete"`; MRTR responses contain `resultType: "input_required"`.
Unsupported versions fail with `-32022`, as observed by the wire test.

Don't add connection/session initialization options. Store and date arguments
belong to each request. The app deliberately uses stdio for a local exercise;
remote Streamable HTTP needs the separate
[authorization boundary](../02-Security/README.md#design-a-remote-http-authorization-boundary).

## Run the application

Complete [setup](../solution/README.md) and provision a database first.
From `solution`, with trusted environment values supplied:

```powershell
.\.venv\Scripts\python.exe client.py
```

This launches the server as a child process, discovers it, and requests the
Seattle report for `[2026-01-01, 2027-01-01)`. With the synthetic seed data,
the report contains Rain jacket, two units, revenue `"160.00"`. Errors cause
the client to fail rather than print an empty "successful" result.

To let another host launch the process, configure it to execute `server.py`
with the same virtual environment. Don't manually print banners or diagnostic
data to stdout; the stdio transport owns stdout. Logging uses stderr.

## Inspect health and failures

`health(store_id)` authorizes the store and checks the database using the same
transaction-scoped path as the data tools. It isn't a public unauthenticated
administration endpoint. `schema(store_id)` returns table/column metadata
visible to the restricted role, not the contents of customer records.

Run the offline protocol tests before connecting external services:

```powershell
.\.venv\Scripts\python.exe -m pytest -q tests\test_protocol.py tests\test_stdio.py
```

The tests execute every tool through official SDK routing and check the raw
stdio protocol independently. They don't certify live database readiness.

## Exercise

Trace the `sales_summary` decorator, schema, argument validation, principal
check, repository call, and serialized result. From `solution`, run the
existing invalid-request test:

```powershell
.\.venv\Scripts\python.exe -m pytest -q tests\test_protocol.py -k invalid_or_unauthorized
```

Inspect its date-range case and confirm the test asserts no dependency calls.
Compare a tool error with a protocol error for an unsupported revision.

Check your understanding: an invalid date range is a tool error; an unsupported
protocol version is rejected at the protocol boundary with `-32022`.

## What you learned

The SDK supplies protocol mechanics; application code supplies bounded
operations and authorization. [Previous: database design](../04-Database/README.md) |
[Next: tool development](../06-Tools/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
This document has been translated using AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). While we strive for accuracy, please be aware that automated translations may contain errors or inaccuracies. The original document in its native language should be considered the authoritative source. For critical information, professional human translation is recommended. We are not liable for any misunderstandings or misinterpretations arising from the use of this translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->