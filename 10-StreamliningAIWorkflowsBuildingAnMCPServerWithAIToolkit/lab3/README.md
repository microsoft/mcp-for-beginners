# Lab 3: Build and debug a weather server

Publish a typed weather tool, resource, and prompt with MCP SDK **2.3.0**,
then inspect their behavior over stdio and Streamable HTTP.
This lesson targets [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Allow about 20 minutes.

## Learning objectives

- Declare input constraints and structured tool outputs.
- Distinguish tool execution errors from JSON-RPC protocol errors.
- Expose a resource and prompt alongside a tool.
- Debug a current-protocol server without the legacy handshake.
- Connect a compatible desktop host without assuming generated Toolkit files.

## Prerequisites

Complete [Lab 2](../lab2/README.md). Use CPython **3.13.17**, optional
debugpy **1.8.22**, and optional Inspector **2.17.0** with Node.js **26.14.0 LTS**.
All install/run commands are in the [weather sample README](code/weather_mcp/README.md).

## Examine the server

Open [src/server.py](code/weather_mcp/src/server.py).
`MCPServer` is the high-level server class in SDK 2.x; it replaces the 1.x
`FastMCP` name. The `get_weather` function accepts a bounded, nonempty
location and returns a Pydantic `Weather` model. The SDK generates both input
and output schemas and produces `structuredContent`.

The tool returns deterministic teaching data rather than a random forecast.
Its `source` field says the result isn't live weather. Empty or whitespace-only
locations raise errors; an error isn't returned as a successful string.

The `weather://guide` resource documents this limitation. The `weather_report`
prompt asks the model to disclose it. List and call all three capability types
with Inspector; don't confuse a prompt template with an instruction to run
a tool automatically.

## Run and connect

Follow [sample setup](code/weather_mcp/README.md#install-and-run).
The entry point supports `stdio`, `http`, and the `streamable-http` alias.
HTTP listens at `http://127.0.0.1:3001/mcp`, with explicit Host/Origin checks,
JSON responses, and stateless requests.

In a current-protocol Toolkit Agent Builder, add this endpoint as a custom
Streamable HTTP MCP server and select an available model deployment. Ask:
`What does the Seattle weather fixture say, and is it a live forecast?`
Verify that the answer discloses the synthetic data.

The checked-in sample has no `.aitk` files, automatic Agent Builder launch,
or preconfigured **Debug in Agent Builder** compound. Generated template
layouts vary by extension version. Use the manual connection rather than
copying nonexistent task files or old `/sse` settings.

## Debug and verify

Use [Inspector source setup and CLI commands](../inspector/README.md).
Discover the server, list tools/resources/prompts, call `get_weather`, read
`weather://guide`, and retrieve `weather_report` with a location argument.
Inspect `resultType: "complete"`, structured tool content, and list cache hints.

The [sample debugging instructions](code/weather_mcp/README.md#debug-and-test)
start debugpy only on loopback. Set a breakpoint in `get_weather`, attach
VS Code, and call it from your client. A debugger process starting is not
proof that a visual host connected.

From the module-root validation environment, run:

```powershell
& $python -m pytest -q tests\test_protocol.py tests\test_tools.py
```

These are real SDK routes, not calls to the Python function alone. Tests cover
current metadata and routing headers, resources/prompts, invalid inputs,
missing-resource error `-32602`, and independent HTTP requests without
initialization or a session ID.

Continue to [Lab 4: Automate a development workflow](../lab4/README.md).
