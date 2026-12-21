# How to use server for advanced work

Dis lesson na for [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Level:** Advanced; no be must. **Estimated time to plan:** 60–120 minutes, no include
setup. **Wetin you need know first:** Build and test server for di
[main learning path](../README.md#your-learning-path).

**Optional path:** From [di learning path](../README.md#your-learning-path);
den come back to am or explore
[MRTR elicitation](../../05-AdvancedTopics/mcp-protocol-features/README.md).

## Wetin you go learn

Compare high-level registration wit low-level handlers, and validate tool
arguments wit Pydantic or Zod.

Di code fragments wey dey below show different parts of di implementation.
For complete setup and examples wey you fit run, choose di
[Python or TypeScript guide](./code/README.md).

MCP SDK get two different kinds of server: your normal server and di low-level server. Normally, you go use di regular server to add features. But for some cases, you fit want to use di low-level server, for example:

- Better architecture. You fit create clean architecture wit both regular server and low-level server, but person fit argue say e small easier wit low-level server.
- Protocol control. Low-level server dey show typed request handlers
  directly. For model calls wey client dey own, use
  [direct-provider LLM clients](../03-llm-client/README.md), no use di deprecated
  Sampling. For user input wey no sensitive, use
  [MRTR elicitation](../../05-AdvancedTopics/mcp-protocol-features/README.md).

## Regular server vs low-level server

Na so MCP Server creation dey look wit regular server

**Python**

```python
from mcp.server import MCPServer

mcp = MCPServer("Demo")

# Add an addition tool

@mcp.tool()

def add(a: int, b: int) -> int:

    """Add two numbers"""

    return a + b
```

**TypeScript**

```typescript
import { McpServer } from "@modelcontextprotocol/server";
import { z } from "zod";
const server = new McpServer({ name: "demo-server", version: "1.0.0" });
server.registerTool("add", { inputSchema: z.object({ a: z.number(), b: z.number() }) }, async ({ a, b }) => ({ content: [{ type: "text", text: String(a + b) }] }));
```

Di main point be say you dey add each tool, resource or prompt wey you want make di server get. No be say anything dey wrong wit dat.  

### Low-level server approach

Wit low-level approach, na you dey handle protocol methods directly. For di
tools for dis example, define two handlers:

- List all tools. One function go handle every attempt to list tools.
- Handle calls to all tools. Here too, na one function dey handle calls to any tool

E sound like say e fit reduce work, abi? So instead of registering tool, I just need make sure say di tool dey listed when I list all tools, and say dem call am when request to call tool enter. 

Make we check how di code dey look now:

**Python:** For SDK 2.x (`mcp>=2.3.0,<3`), pass async handlers to di
`Server` constructor. Each one go receive request context and typed parameters
and return complete result object. Di exercise dey show
[di listing handler](#-3--handle-tool-listing).

Di [TypeScript listing handler](#-3--handle-tool-listing) dey inside di same
exercise.

Dis handlers dey return tool definitions. Each tool get name and input
schema; di Python exercise get description too. You fit put definitions
for separate folder, for example:

```text
app
--| tools
----| add
----| substract
--| resources
----| products
----| schemas
--| prompts
----| product-description
```

Na better thing be dat; we fit arrange our architecture make e look clean well well.

Wetin about calling tools? E follow di same idea, one handler to call any tool? Yes, na so. See di code for dat:

**Python:** See [di call handler](#-4--handle-calling-a-tool) for di exercise.
E go choose di tool wey dem name, validate its arguments, and return tool result.

Di [TypeScript example](#-3--handle-tool-listing) get both handlers: e
go find di tool wey dem name, validate di arguments, and call its callback.

## Make di approach better wit validation

Di tool handlers must also validate di arguments wey dem receive. Python dey use
Pydantic for dis example, and TypeScript dey use Zod. Di idea na to:

- Move di logic wey dey create feature (tool, resource or prompt) go inside its own folder.
- Add way to validate request wey enter, for example, request to call tool.

### Create feature

Different features get different fields wey dem need. Di [tool exercise](#-2--creating-a-tool)
dey define `add` tool and its input schema. Di Python handler dey validate its
arguments wit Pydantic; e go report validation error to client through di
call handler.

**TypeScript**

```typescript
// tools/tool.ts
import { z } from 'zod';
import type { CallToolResult } from "@modelcontextprotocol/server";
import { MathInputSchema } from "./schema.js";

export interface Tool {
    name: string;
    inputSchema: z.core.JSONSchema.JSONSchema;
    rawSchema: typeof MathInputSchema;
    callback: (args: z.infer<typeof MathInputSchema>) => Promise<CallToolResult>;
}
```

Di [TypeScript call handler](#-3--handle-tool-listing) dey parse incoming
arguments wit di tool Zod schema before e call its callback. Dis one
separate validation and tool logic from di server request handlers.

## Exercise: Create low-level server

For dis exercise, we go do dis things:

1. Create low-level server wey go handle listing tools and calling tools.
1. Build architecture wey you fit continue to build on.
1. Add validation to make sure say dem validate your tool calls well.

### -1- Create architecture

Di first thing we need handle na architecture wey go help us scale as we dey add more features. See how e go look:

**Python**

```text
server.py
--| tools
----| __init__.py
----| add.py
----| schema.py
client.py
```

**TypeScript**

```text
server.ts
--| tools
----| add.ts
----| schema.ts
client.ts
```

Now we don set up architecture wey go make am easy to add new tools inside tools folder. You fit follow dis pattern to add subdirectories for resources and prompts.

### -2- Create tool

Make we see how to create tool next. First, dem need create am inside its *tool* subdirectory, like dis:

**Python**

```python
from .schema import AddInputModel

async def add_handler(args) -> float:
    """Handler function for the add tool."""
    input_model = AddInputModel.model_validate(args)
    return float(input_model.a) + float(input_model.b)

add = {
    "name": "add",
    "description": "Adds two numbers",
    "input_schema": AddInputModel,
    "handler": add_handler
}
```

Di `add` dictionary get di name, description, input schema, and handler.

We get *schema.py* too; dem dey use am to define input schema for our tool:

```python
from pydantic import BaseModel

class AddInputModel(BaseModel):

    a: float

    b: float
```

We need fill *__init__.py* too, to make sure say dem dey treat di tools directory as module. We also need show di modules wey dey inside am, like dis:

```python
from .add import add

tools = {
  add["name"] : add
}
```

We fit continue to add things to dis file as we dey add more tools.

**TypeScript**

```typescript
import { Tool } from "./tool.js";
import { MathInputSchema } from "./schema.js";
import { z } from "zod";

export default {
    name: "add",
    rawSchema: MathInputSchema,
    inputSchema: z.toJSONSchema(MathInputSchema, { target: "draft-7" }),
    callback: async ({ a, b }) => {
        return {
            content: [{ type: "text", text: String(a + b) }]
        };
    }
} as Tool;
```

Here we dey create dictionary wey get dis properties:

- name, na di name of di tool.
- rawSchema, na di Zod schema; dem go use am to validate requests wey enter to call dis tool.
- inputSchema, na di JSON schema wey clients go see when dem list tools.
- callback, na dis dem dey use to call di tool.

Di `schema.ts` file dey define di input schema:

```typescript
import { z } from 'zod';

export const MathInputSchema = z.object({ a: z.number(), b: z.number() });
```

Di `index.ts` file dey gather di tools for di server:

```typescript
import addTool from "./add.js";
import subtractTool from "./subtract.js";
import type { Tool } from "./tool.js";

export const tools: Tool[] = [addTool, subtractTool];
```

Good, make we continue to handle how to list our tools.

### -3- Handle tool listing

Next, to handle listing our tools, we need set up request handler for am. Na dis we need add to our server file:

**Python**

```python
import sys
import mcp.types as types
from mcp.server import ServerRequestContext
from tools import tools

def convert_to_json(model_cls: type) -> dict:
    return model_cls.model_json_schema()

async def handle_list_tools(
    ctx: ServerRequestContext, params: types.PaginatedRequestParams | None
) -> types.ListToolsResult:
    """List available tools."""
    vm_tools = []
    for tool in tools.values():
        # stdio servers must keep stdout for MCP messages, so log to stderr
        print(f"Registered tool: {tool['name']}", file=sys.stderr)
        vm_tools.append(
            types.Tool(
                name=tool["name"],
                description=tool["description"],
                input_schema=convert_to_json(tool["input_schema"]),
            )
        )
    return types.ListToolsResult(tools=vm_tools)
```

Here, we dey implement di function `handle_list_tools` and later pass am to di server as `on_list_tools=handle_list_tools`. Inside dis function, we need make list of tools. Notice say each tool need get name, description and input schema (`input_schema` for Python, `inputSchema` for di wire). `convert_to_json` dey turn di Pydantic model into JSON schema. Check [server.py](../../../../03-GettingStarted/10-advanced/code/python/server.py) to see how dem implement am.   

**TypeScript**

Use `setRequestHandler` wit method string `"tools/list"` to set up di listing handler:

```typescript
import { McpServer } from "@modelcontextprotocol/server";
import { serveStdio } from "@modelcontextprotocol/server/stdio";
import { tools } from "./tools/index.js";
import { z } from "zod";

function createServer(): McpServer {
  const server = new McpServer({ name: "Demo", version: "1.0.0" }, { capabilities: { tools: {} } });
  server.server.setRequestHandler("tools/list", async () => ({
    tools: tools.map(tool => ({
      name: tool.name, inputSchema: {
        ...tool.inputSchema,
        type: "object" as const,
        properties: z.record(z.string(), z.json()).parse(tool.inputSchema.properties),
      },
    })),
  }));
  server.server.setRequestHandler("tools/call", async request => {
    const tool = tools.find(tool => tool.name === request.params.name);
    if (!tool) {
      return { isError: true, content: [{ type: "text", text: `Tool ${request.params.name} not found.` }] };
    }
    const parsed = tool.rawSchema.safeParse(request.params.arguments);
    if (!parsed.success) {
      return { isError: true, content: [{ type: "text", text: `Invalid arguments: ${parsed.error.message}` }] };
    }
    const input = parsed.data;
    const result = await tool.callback(input);
      return {
        content: [{
          type: "text",
          text: `Tool ${tool.name} called with arguments: ${JSON.stringify(input)}, result: ${JSON.stringify(result)}`,
        }],
      };
  });
  return server;
}

export async function start(): Promise<void> {
  serveStdio(createServer, { legacy: "reject", onerror: console.error });
  console.error("Starting modern MCP server...");
}
```

Good, now we don handle di part wey list tools. Make we see how we fit call tools next.

### -4- Handle calling tool

To call tool, we need set up another request handler. Dis time, e go handle request wey specify which feature to call and di arguments wey to use.

**Python**

Make we implement function like `handle_call_tool` and pass am to di server as `on_call_tool=handle_call_tool`. Inside di function, we need get di tool name and its arguments, and make sure say di arguments valid for di tool. We fit validate di arguments for dis function or later, inside di tool itself.

```python
async def handle_call_tool(
    ctx: ServerRequestContext, params: types.CallToolRequestParams
) -> types.CallToolResult:
    name = params.name
    arguments = params.arguments or {}

    # tools is a dictionary with tool names as keys
    if name not in tools:
        return types.CallToolResult(
            content=[types.TextContent(type="text", text=f"Unknown tool: {name}")],
            is_error=True,
        )

    tool = tools[name]

    try:
        result = await tool["handler"](../../../../03-GettingStarted/10-advanced/arguments)
    except ValueError as e:
        # Report tool failures as a result with is_error set, so the client
        # (and the LLM behind it) sees the message instead of a protocol error
        return types.CallToolResult(
            content=[types.TextContent(type="text", text=f"Error calling tool {name}: {e}")],
            is_error=True,
        )

    return types.CallToolResult(
        content=[types.TextContent(type="text", text=str(result))]
    )

server = Server("example-server", on_list_tools=handle_list_tools, on_call_tool=handle_call_tool)
```

Na wetin dey happen be dis:

- Di request parameters get di tool name and its arguments, `params.name` and `params.arguments`.

- Dem dey call di tool wit `result = await tool["handler"](../../../../03-GettingStarted/10-advanced/arguments)`. Di validation of di arguments dey happen inside di `handler` property wey point to function. If e fail, e go raise exception. 

Now, we don fully understand how to list and call tools wit low-level server.

See di [complete example](./code/README.md) here

## Assignment

Add tool to di tools directory and its index. For resources or prompts,
add their matching handlers and registrations too.

Use di [complete examples](./code/README.md) as starting point.

## Summary

For dis chapter, we see how low-level server approach dey work and how e fit help us create fine architecture wey we fit continue to build on. We also talk about validation, and dem show you how to use validation libraries to create schemas for input validation.

## Check wetin you understand

Why you need validate arguments for low-level handler? Caller fit send input wey no valid;
di handler must reject am instead of assuming say e match di schema wey dem advertise.

## Wetin Next

Go back to [di learning path](../README.md#your-learning-path) or explore
[MRTR elicitation](../../05-AdvancedTopics/mcp-protocol-features/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dis document don translate wit AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). Even tho we dey try make am correct, abeg make you know say automated translation fit get errors or mistakes. Di original document for dia own language na im be di correct source. For important info, make person wey sabi human translation do am. We no go responsible for any misunderstanding or wrong understanding wey fit happen because of dis translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->