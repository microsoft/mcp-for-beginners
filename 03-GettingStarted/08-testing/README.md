# Testing and debugging

This lesson targets [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Level:** Intermediate. **Planning estimate:** 45–90 minutes, excluding setup.
**Prerequisite:** [Inspector](../13-mcp-inspector/README.md) and the security
stage described in [the learning path](../README.md#your-learning-path).

**Journey:** [Previous: Microsoft Entra security](../../05-AdvancedTopics/mcp-security-entra/README.md) |
[Next: Deployment](../09-deployment/README.md).

Before you begin testing your MCP server, it's important to understand the available tools and best practices for debugging. Effective testing ensures your server behaves as expected and helps you quickly identify and resolve issues. The following section outlines recommended approaches for validating your MCP implementation.

## Overview

This lesson covers how to select the right testing approach and the most effective testing tool.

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

We've described the usage of this tool in previous lessons but let's talk about it a bit at high level. It's a tool built in Node.js and you can use it by calling the `npx` executable which will download and install the tool itself temporarily and will clean itself up once it's done running your request.

The [MCP Inspector](https://github.com/modelcontextprotocol/inspector) helps you:

- **Discover Server Capabilities**: Automatically detect available resources, tools, and prompts
- **Test Tool Execution**: Try different parameters and see responses in real-time
- **View Server Metadata**: Examine server info, schemas, and configurations

A typical run of the tool looks like so:

```bash
npx @modelcontextprotocol/inspector@2.17.0 node build/index.js
```

The above command starts an MCP and its visual interface and launches a local web interface in your browser. You can expect to see a dashboard displaying your registered MCP servers, their available tools, resources, and prompts. The interface allows you to interactively test tool execution, inspect server metadata, and view real-time responses, making it easier to validate and debug your MCP server implementations.

Here's what it can look like: ![Inspector](../01-first-server/assets/connect.png)

You can also run this tool in CLI mode in which case you add `--cli` attribute. Here's an example of running the tool in "CLI" mode which lists all the tools on the server:

```sh
npx @modelcontextprotocol/inspector@2.17.0 --cli node build/index.js --protocol-era modern --method tools/list
```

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

Have a look at the [full file here](https://github.com/modelcontextprotocol/python-sdk/blob/main/tests/client/test_list_methods_cursor.py)

Given the above file, you can test your own server to ensure capabilities are created as they should.

All major SDKs have similar testing sections so you can adjust to your chosen runtime.

## Check your understanding

Why test an invalid tool argument? It checks that invalid input produces an
error rather than being mistaken for a successful result.

## Samples 

- [Java Calculator](../samples/java/calculator/README.md)
- [.NET Calculator](../samples/csharp/)
- [JavaScript Calculator](../samples/javascript/README.md)
- [TypeScript Calculator](../samples/typescript/README.md)
- [Python Calculator](../samples/python/) 

## Additional Resources

- [Python SDK](https://github.com/modelcontextprotocol/python-sdk)

## What's Next

- Next: [Deployment](../09-deployment/README.md)
