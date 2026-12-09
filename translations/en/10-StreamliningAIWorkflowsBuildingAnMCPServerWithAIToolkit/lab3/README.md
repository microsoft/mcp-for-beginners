# Lab 3: Build and debug a weather server

Publish a typed weather tool, resource, and prompt with MCP SDK **2.3.0**,
then inspect their behavior over stdio and Streamable HTTP.
This lesson targets [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
**Level:** Intermediate. **Time:** 45–90 minutes, excluding setup, downloads,
and cloud provisioning.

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

An MCP **tool** runs an operation, a **resource** supplies data identified by
a URI, and a **prompt** is a reusable message template. A schema describes
the fields and constraints that a client can inspect before calling a tool.

Open [src/server.py](../../../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab3/code/weather_mcp/src/server.py).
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

If you don't have an approved deployment, skip Agent Builder and use
Inspector or the automated tests below. The sample doesn't supply an
automatic Agent Builder launch profile.

## Debug and verify

Use [Inspector source setup and CLI commands](../inspector/README.md).
Discover the server, list tools/resources/prompts, call `get_weather`, read
`weather://guide`, and retrieve `weather_report` with a location argument.
Inspect the structured tool content and available cache hints. Inspector's
CLI may omit the wire envelope's `resultType: "complete"`.
For Seattle, expect `temperature_c` 21, `condition` `Sunny`, and a `source`
that identifies the result as a teaching fixture. The same values aren't a
forecast for any city.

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

## Check and troubleshoot

Why expose both a tool and a resource? The tool returns a structured
observation for a location; the resource explains how to interpret it. The
prompt is a template and doesn't itself call the tool. A blank location is
an error, not a forecast.

If the HTTP port is busy or Inspector can't connect, stop the other listener
and check the URL and transport in the
[sample troubleshooting](code/weather_mcp/README.md#troubleshooting).

You explored all three capability types and their limits. Return to
[the previous lesson: Lab 2](../lab2/README.md), or continue to
[Lab 4: Automate a development workflow](../lab4/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
This document has been translated using AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). While we strive for accuracy, please be aware that automated translations may contain errors or inaccuracies. The original document in its native language should be considered the authoritative source. For critical information, professional human translation is recommended. We are not liable for any misunderstandings or misinterpretations arising from the use of this translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->