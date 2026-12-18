# Testing and debugging

This lesson targets [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Level:** Intermediate. **Planning estimate:** 45–90 minutes, excluding setup.
**Prerequisite:** [Inspector](../13-mcp-inspector/README.md) and the security
stage described in [the learning path](../README.md#your-learning-path).

**Journey:**
[Previous: Entra](../../05-AdvancedTopics/mcp-security-entra/README.md) |
[Next: Deployment](../09-deployment/README.md).

Before you begin testing your MCP server, it's important to understand the available tools and best practices for debugging. Effective testing ensures your server behaves as expected and helps you quickly identify and resolve issues. The following section outlines recommended approaches for validating your MCP implementation.

## Overview

This lesson covers how to select the right testing approach and the most effective testing tool.

The [pinned upstream gate](../../.github/conformance/README.md) now exercises
both roles: 37 required server scenarios and 32 required Python SDK client
scenarios, with negative controls and retained wire evidence. A passing
baseline-aware server job still reports its known failures; it isn't a clean
conformance pass. The client gate has no failure baseline, and its documented
legacy-mock exception is not July wire evidence.

## Learning Objectives

By the end of this lesson, you will be able to:

- Describe various approaches for testing.
- Use different tools to effectively test your code.


## Testing MCP Servers

MCP provides tools to help you test and debug your servers:

- **MCP Inspector**: A command line tool that can be run both as a CLI tool and as a visual tool.
- **Manual testing**: You can use a tool like curl to run web requests, but any tool capable of running HTTP will do.
- **Unit testing**: It's possible to use your preferred testing framework to test the features of both server and client.

### Using MCP Inspector

Inspector is built with Node.js. The `npx` command can download a package
when it isn't already available locally; npm may cache the downloaded package.

The [MCP Inspector](https://github.com/modelcontextprotocol/inspector) helps you:

- **Discover Server Capabilities**: Automatically detect available resources, tools, and prompts
- **Test Tool Execution**: Try different parameters and see responses in real-time
- **View Server Metadata**: Examine server info, schemas, and configurations

Build the [TypeScript first server](../01-first-server/solution/typescript/README.md)
and run the following command from its directory:

```bash
npx @modelcontextprotocol/inspector@2.18.0 node build/index.js
```

The command starts Inspector and the selected local server. Follow the
displayed link to the web interface, select the modern protocol era, and
connect to inspect the server's tools, resources, and prompts.

The following image shows Inspector 0.10.2 before connecting a local server;
the current interface may differ.

![Earlier Inspector showing a disconnected Node stdio server.](../01-first-server/assets/connect.png)

You can also run this tool in CLI mode in which case you add `--cli` attribute. Here's an example of running the tool in "CLI" mode which lists all the tools on the server:

```sh
npx @modelcontextprotocol/inspector@2.18.0 --cli node build/index.js --protocol-era modern --method tools/list
```

If your npm registry can't find Inspector 2.18.0, use the
[source-build instructions](../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/inspector/README.md#build-the-official-cli)
for a CLI-only alternative.

### Manual Testing

Apart from running the inspector tool to test server capabilities, another similar approach is to run a client capable of using HTTP like for example curl.

Modern HTTP requests are independent. There is no initialization handshake or
protocol session ID. Start the [basic authenticated TypeScript server](../11-simple-auth/code/basic/typescript/README.md)
at `http://127.0.0.1:8000/mcp`, setting `MCP_TOKEN` to a locally generated
secret in both shells. The following Bash example uses curl; in PowerShell,
use `curl.exe` and the corresponding environment-variable syntax.

```bash
# Discovery, including the mandatory per-request metadata.
curl --fail-with-body http://127.0.0.1:8000/mcp \
  -H "Authorization: Bearer $MCP_TOKEN" \
  -H "Content-Type: application/json" \
  -H "Accept: application/json, text/event-stream" \
  -H "MCP-Protocol-Version: 2026-07-28" \
  -H "Mcp-Method: server/discover" \
  -d '{"jsonrpc":"2.0","id":1,"method":"server/discover","params":{"_meta":{"io.modelcontextprotocol/protocolVersion":"2026-07-28","io.modelcontextprotocol/clientCapabilities":{},"io.modelcontextprotocol/clientInfo":{"name":"curl","version":"1.0.0"}}}}'

curl --fail-with-body http://127.0.0.1:8000/mcp \
  -H "Authorization: Bearer $MCP_TOKEN" \
  -H "Content-Type: application/json" \
  -H "Accept: application/json, text/event-stream" \
  -H "MCP-Protocol-Version: 2026-07-28" \
  -H "Mcp-Method: tools/list" \
  -d '{"jsonrpc":"2.0","id":2,"method":"tools/list","params":{"_meta":{"io.modelcontextprotocol/protocolVersion":"2026-07-28","io.modelcontextprotocol/clientCapabilities":{},"io.modelcontextprotocol/clientInfo":{"name":"curl","version":"1.0.0"}}}}'

curl --fail-with-body http://127.0.0.1:8000/mcp \
  -H "Authorization: Bearer $MCP_TOKEN" \
  -H "Content-Type: application/json" \
  -H "Accept: application/json, text/event-stream" \
  -H "MCP-Protocol-Version: 2026-07-28" \
  -H "Mcp-Method: tools/call" \
  -H "Mcp-Name: get-current-time" \
  -d '{"jsonrpc":"2.0","id":3,"method":"tools/call","params":{"name":"get-current-time","arguments":{},"_meta":{"io.modelcontextprotocol/protocolVersion":"2026-07-28","io.modelcontextprotocol/clientCapabilities":{},"io.modelcontextprotocol/clientInfo":{"name":"curl","version":"1.0.0"}}}}'
```

Successful wire results contain `resultType: "complete"`. Discovery and lists
also carry cache metadata such as `ttlMs` and `cacheScope`. Inspector and SDK
convenience methods can normalize these fields away: inspect raw responses
when validating the wire contract. Unsupported revisions return error
`-32022`. Missing credentials return HTTP 401; rejected Hosts and Origins
return 403. The sample doesn't expose a standalone GET stream.

Use the [automated JS/TS protocol suite](../tests/javascript/README.md) to
check these contracts reproducibly without cloud credentials.

### Unit Testing

Create unit tests for your tools and resources to ensure they work as expected. Here's some example testing code.
Install the [shared Python test requirements](../tests/python/README.md),
save this example as `test_example.py`, and run it in the same environment:

```sh
python -m pytest -q test_example.py
```

A passing run reports one test.

```python
from mcp.types import DiscoverResult
import pytest
from mcp import Client
from mcp.server import MCPServer

@pytest.fixture
def anyio_backend():
    return "asyncio"

@pytest.mark.anyio
async def test_modern_tools():
    server = MCPServer("test")

    @server.tool()
    def add(a: int, b: int) -> int:
        return a + b

    async with Client(server, mode="2026-07-28") as client:
        discovery = DiscoverResult.model_validate(await client.session.send_discover("2026-07-28"))
        client.session.adopt(discovery)
        assert "2026-07-28" in discovery.supported_versions
        first = await client.list_tools()
        second = await client.list_tools()
        assert [tool.name for tool in first.tools] == ["add"]
        assert first.model_dump() == second.model_dump()
        result = await client.call_tool("add", {"a": 2, "b": 3})
        assert not result.is_error
        assert result.structured_content == {"result": 5}
        assert (await client.call_tool("add", {"a": "invalid", "b": 3})).is_error
```

The preceding code does the following:

- Leverages pytest framework which lets you create tests as functions and use assert statements.
- Creates an MCP server with an `add` tool.
- Uses `assert` statement to check that certain conditions are fulfilled.

For more examples, see the [Python SDK list-method tests](https://github.com/modelcontextprotocol/python-sdk/blob/main/tests/client/test_list_methods_cursor.py).

Given the above file, you can test your own server to ensure capabilities are created as they should.

All major SDKs have similar testing sections so you can adjust to your chosen runtime.

### Optional exercise: Can a schema catch a swapped description?

A JSON Schema describes the shape of a tool's inputs. It does not say whether
the tool's description matches what the tool actually does. In this exercise,
predict what the client test reports before running it: the `add` and
`multiply` descriptions are swapped, but both tools take two integers.

Save this as `test_tool_descriptions.py` and run it in the shared Python test
environment:

```python
from mcp import Client
from mcp.server import MCPServer
from mcp.types import DiscoverResult
import pytest

VERSION = "2026-07-28"
server = MCPServer("description-check")

@server.tool(description="Multiply two integers.")
def add(a: int, b: int) -> int:
    return a + b

@server.tool(description="Add two integers.")
def multiply(a: int, b: int) -> int:
    return a * b

@pytest.fixture
def anyio_backend():
    return "asyncio"

@pytest.mark.anyio
async def test_tool_inputs_and_named_results():
    async with Client(server, mode=VERSION) as client:
        discovery = DiscoverResult.model_validate(
            await client.session.send_discover(VERSION)
        )
        client.session.adopt(discovery)
        listed = await client.list_tools()
        tools = {tool.name: tool for tool in listed.tools}
        add_schema = tools["add"].input_schema
        multiply_schema = tools["multiply"].input_schema
        assert add_schema["type"] == multiply_schema["type"] == "object"
        assert add_schema["properties"] == multiply_schema["properties"]
        assert add_schema["required"] == multiply_schema["required"] == ["a", "b"]

        for name, expected in (("add", 5), ("multiply", 6)):
            result = await client.call_tool(name, {"a": 2, "b": 3})
            assert not result.is_error
            assert result.structured_content == {"result": expected}
            assert (
                await client.call_tool(name, {"a": "two", "b": 3})
            ).is_error
```

Run `python -m pytest -q test_tool_descriptions.py`. The check passes even
though the descriptions are wrong: both schemas have matching `type`,
`properties`, and `required` constraints, and both tools return results for
two integers while rejecting a string. The SDK may assign different top-level
`title` values because it names generated input models after their functions,
so compare the input constraints rather than the whole schema. The test does
not check whether a description matches the function. Repair only the
`description` values: set `add` to "Add two integers." and `multiply` to
"Multiply two integers." Then rerun the test; the constraints and results stay
the same.

The test calls each tool by name to check its result; it does not show which
tool a model would select. To observe model-connected tool selection, test a
client connected to a model and inspect the tool it chooses.

### Three tools, three questions

A green result from one tool doesn't answer another tool's question:

| Evidence | Question it answers | What it doesn't prove |
| --- | --- | --- |
| A successful call in Inspector 2.18.0 | Can this client reach this server and get a result once? | Which protocol revision ran, or how the server handles bad input |
| A package restore | Did the pinned SDK version install? | That the code uses the modern API or negotiates `2026-07-28` |
| A passing upstream conformance scenario | Does the server meet one named spec requirement? | That your tools are correct, or that scenarios you didn't run pass |

This repository runs a pinned upstream conformance gate in CI. The
[conformance gate guide](../../.github/conformance/README.md) names the exact
package version, commit, and scenarios, and includes a deliberately broken
server that must make the job fail. Use it as a model for your own CI: pin the
suite, record which scenarios ran, and keep one negative fixture.

## Check your understanding

Why test an invalid tool argument? It checks that invalid input produces an
error rather than being mistaken for a successful result.

## Summary

Use Inspector for interactive exploration, raw HTTP for wire details, and
automated tests for repeatable checks.

## Samples 

- [Java Calculator](../samples/java/calculator/README.md)
- [.NET Calculator](../samples/csharp/README.md)
- [JavaScript Calculator](../samples/javascript/README.md)
- [TypeScript Calculator](../samples/typescript/README.md)
- [Python Calculator](../samples/python/README.md)

## Additional Resources

- [Python SDK](https://github.com/modelcontextprotocol/python-sdk)

## What's Next

- Next: [Deployment](../09-deployment/README.md)
