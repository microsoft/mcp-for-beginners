# Testing and debugging

Dis lesson dey target [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Level:** Intermediate. **Estimated planning time:** 45–90 minutes, no include setup.
**Wetin you need know first:** [Inspector](../13-mcp-inspector/README.md) and security
wey dem describe for [di learning path](../README.md#your-learning-path).

**Journey:**
[Previous: Entra](../../05-AdvancedTopics/mcp-security-entra/README.md) |
[Next: Deployment](../09-deployment/README.md).

Before you start testing your MCP server, e important make you understand di tools wey dey available and di best ways to debug. Good testing make sure say your server dey behave as expected and e help you quickly find and fix problems. Di next section explain di recommended ways to check say your MCP implementation dey work well.

## Overview

Dis lesson cover how to choose di right testing approach and di most effective testing tool.

Di [upstream gate wey dem pin](../../.github/conformance/README.md) now dey test
both roles: 37 required server scenarios and 32 required Python SDK client
scenarios, with negative controls and saved wire evidence. Server job wey pass
with baseline still dey report di failures wey e already know about; e no be clean
conformance pass. Di client gate no get failure baseline, and di documented
legacy-mock exception no be July wire evidence.

## Learning Objectives

By di time wey you finish dis lesson, you go fit:

- Explain different ways to test.
- Use different tools to test your code well.


## Testing MCP Servers

MCP get tools wey go help you test and debug your servers:

- **MCP Inspector**: Na command line tool wey you fit run as CLI tool and as visual tool.
- **Manual testing**: You fit use tool like curl to send web requests, but any tool wey fit run HTTP go work.
- **Unit testing**: You fit use any testing framework wey you prefer to test features for both server and client.

### Using MCP Inspector

Dem build Inspector with Node.js. Di `npx` command fit download one package
if e never dey available for your computer; npm fit keep di downloaded package for cache.

Di [MCP Inspector](https://github.com/modelcontextprotocol/inspector) fit help you to:

- **Find out server capabilities**: Automatically find available resources, tools, and prompts
- **Test tool execution**: Try different parameters and see responses as dem happen
- **View server metadata**: Check server info, schemas, and configurations

Build di [first TypeScript server](../01-first-server/solution/typescript/README.md)
and run di following command from di server directory:

```bash
npx @modelcontextprotocol/inspector@2.18.0 node build/index.js
```

Di command go start Inspector and di local server wey you select. Follow di
link wey show up go di web interface, select di modern protocol era, then
connect to inspect di server tools, resources, and prompts.

Di image wey follow show Inspector 0.10.2 before e connect to local server;
di interface fit don change by now.

![Earlier Inspector showing a disconnected Node stdio server.](../../../../translated_images/pcm/connect.141db0b2bd05f096.webp)

You fit also run dis tool for CLI mode. For dat case, add `--cli` attribute. Na example of how to run di tool for "CLI" mode to list all di tools wey dey for di server:

```sh
npx @modelcontextprotocol/inspector@2.18.0 --cli node build/index.js --protocol-era modern --method tools/list
```

If your npm registry no fit find Inspector 2.18.0, use di
[instructions to build from source](../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/inspector/README.md#build-the-official-cli)
as another option wey only dey use CLI.

### Manual Testing

Apart from running di inspector tool to test server capabilities, another similar way na to run client wey fit use HTTP, like curl for example.

Modern HTTP requests no depend on each other. No initialization handshake or
protocol session ID dey. Start di [basic TypeScript server wey need authentication](../11-simple-auth/code/basic/typescript/README.md)
for `http://127.0.0.1:8000/mcp`, and set `MCP_TOKEN` to one secret wey you generate locally
for both shells. Di Bash example wey follow dey use curl; for PowerShell,
use `curl.exe` and di matching environment-variable syntax.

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

Successful wire results get `resultType: "complete"`. Discovery and lists
get cache metadata too, like `ttlMs` and `cacheScope`. Inspector and SDK
convenience methods fit remove or change dese fields: inspect raw responses
when you dey check di wire contract. Revisions wey no dey supported return error
`-32022`. If credentials dey miss, e return HTTP 401; if Hosts and Origins get rejected,
e return 403. Di example no provide standalone GET stream.

Use di [automated JS/TS protocol suite](../tests/javascript/README.md) to
check dese contracts again and again without cloud credentials.

### Unit Testing

Create unit tests for your tools and resources to make sure say dem dey work as expected. Na some example testing code be dis.
Install di [shared Python test requirements](../tests/python/README.md),
save dis example as `test_example.py`, and run am for di same environment:

```sh
python -m pytest -q test_example.py
```

If e pass, e go report one test.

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

Di code wey come before dey do dis:

- E use pytest framework wey let you create tests as functions and use assert statements.
- E create MCP server wey get one `add` tool.
- E use `assert` statement to check say certain conditions don meet.

For more examples, see di [Python SDK list-method tests](https://github.com/modelcontextprotocol/python-sdk/blob/main/tests/client/test_list_methods_cursor.py).

With di file above, you fit test your own server to make sure say e dey create capabilities as e suppose.

All major SDKs get similar testing sections, so you fit adjust am for di runtime wey you choose.

### Three tools, three questions

One green result from one tool no answer di question of another tool:

| Evidence | Di question wey e answer | Wetin e no prove |
| --- | --- | --- |
| One successful call with Inspector 2.18.0 | Dis client fit reach dis server and get result one time? | Wich protocol revision run, or how di server handle bad input |
| One package restore | Di pinned SDK version install? | Say di code dey use di modern API or negotiate `2026-07-28` |
| One passing upstream conformance scenario | Di server meet one named spec requirement? | Say your tools dey correct, or say scenarios wey you never run go pass |

Dis repository dey run one upstream conformance gate wey dem pin for CI. Di
[guide for di conformance gate](../../.github/conformance/README.md) name di exact
package version, commit, and scenarios, and e include one server wey dem break on purpose
wey must make di job fail. Use am as model for your own CI: pin di
suite, record di scenarios wey run, and keep one negative fixture.

## Check wetin you don understand

Why test invalid tool argument? E check say invalid input go produce one
error instead of making person think say na successful result.

## Summary

Use Inspector to explore interactively, raw HTTP to check wire details, and
automated tests to run checks wey you fit repeat.

## Samples 

- [Java Calculator](../samples/java/calculator/README.md)
- [.NET Calculator](../samples/csharp/README.md)
- [JavaScript Calculator](../samples/javascript/README.md)
- [TypeScript Calculator](../samples/typescript/README.md)
- [Python Calculator](../samples/python/README.md)

## Extra Resources

- [Python SDK](https://github.com/modelcontextprotocol/python-sdk)

## Wetin Next

- Next: [Deployment](../09-deployment/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dis document don translate wit AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). Even tho we dey try make am correct, abeg make you know say automated translation fit get errors or mistakes. Di original document for dia own language na im be di correct source. For important info, make person wey sabi human translation do am. We no go responsible for any misunderstanding or wrong understanding wey fit happen because of dis translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->