# Advanced server usage

This lesson targets [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Level:** Advanced; optional. **Planning estimate:** 60–120 minutes, excluding
setup. **Prerequisite:** Build and test a server in the
[core learning path](../README.md#your-learning-path).

**Optional path:** From [the learning path](../README.md#your-learning-path);
then return to it or explore [model requests](../14-sampling/README.md).

## What you'll learn

Compare high-level registration with low-level handlers and validate tool
arguments using Pydantic or Zod.

The code fragments below illustrate individual parts of the implementation.
For complete setup and runnable examples, choose the
[Python or TypeScript guide](./code/README.md).

There are two different types of servers exposed in the MCP SDK, your normal server and the low-level server. Normally, you would use the regular server to add features to it. For some cases though, you want to rely on the low-level server such as:

- Better architecture. It's possible to create a clean architecture with both the regular server and a low-level server but it can be argued that it's slightly easier with a low-level server.
- Protocol control. A low-level server exposes typed request handlers
  directly. For client-owned model input, use the
  [MRTR replacement lesson](../14-sampling/README.md), not the deprecated
  Sampling backchannel.

## Regular server vs low-level server

Here's what the creation of an MCP Server looks like with the regular server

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

The point being is that you explicitly add each tool, resource or prompt that you want the server to have. Nothing wrong with that.  

### Low-level server approach

However, when you use the low-level server approach you need to think about it differently. Instead of registering each tool, you instead create two handlers per feature type (tools, resources or prompts). So for example tools then only have two functions like so:

- Listing all tools. One function would be responsible for all attempts to list tools.
- handle calling all tools. Here also, there's only one function handling calls to a tool

That sounds like potentially less work right? So instead of registering a tool, I just need to make sure the tool is listed when I list all tools and that it's called when there's an incoming request to call a tool. 

Let's have a look at how the code now looks:

**Python**

```python
import mcp.types as types

from mcp.server import Server, ServerRequestContext

async def handle_list_tools(

    ctx: ServerRequestContext, params: types.PaginatedRequestParams | None

) -> types.ListToolsResult:

    """List available tools."""

    return types.ListToolsResult(tools=[

        types.Tool(

            name="add",

            description="Add two numbers",

            input_schema={

                "type": "object",

                "properties": {

                    "a": {"type": "number", "description": "number to add"},

                    "b": {"type": "number", "description": "number to add"}

                },

                "required": ["a", "b"],

            },

        )

    ])
```

> In the Python SDK 2.x (`mcp>=2.3.0,<3`), low-level handlers are plain async functions that you pass to the `Server` constructor, for example `Server("demo", on_list_tools=handle_list_tools, on_call_tool=handle_call_tool)`. Each handler receives a request context and the typed request parameters, and returns the full result object (such as `ListToolsResult`).

**TypeScript**

```typescript
server.server.setRequestHandler("tools/list", async () => ({
    tools: tools.map(tool => ({
      name: tool.name, inputSchema: {
        ...tool.inputSchema,
        type: "object" as const,
        properties: z.record(z.string(), z.json()).parse(tool.inputSchema.properties),
      },
    })),
  }));
```

Here we now have a function that returns a list of features. Each entry in the tools list now has fields like `name`, `description` and `inputSchema` to adhere to the return type. This enables us to put our tools and feature definition elsewhere. We can now create all our tools in a tools folder and the same goes for all your features so your project can suddenly be organized like so:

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

That's great, our architecture can be made to look quite clean.

What about calling tools, is it the same idea then, one handler to call a tool, whichever tool? Yes, exactly, here's the code for that:

**Python**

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
        result = await tool["handler"](arguments)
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

server = Server("demo", on_list_tools=handle_list_tools, on_call_tool=handle_call_tool)
```

**TypeScript**

```typescript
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
```

As you can see from above code, we need to parse out the tool to call, and with what arguments, and then we need to proceed to calling the tool.

## Improving the approach with validation

So far, you've seen how all your registrations to add tools, resources and prompts can be replaced with these two handlers per feature type. What else do we need to do? Well, we should add some form of validation to ensure that the tool is called with right arguments. Each runtime has their own solution for this, for example Python uses Pydantic and TypeScript uses Zod. The idea is that we do the following:

- Move the logic for creating a feature (tool, resource or prompt) to its dedicated folder.
- Add a way to validate an incoming request asking to for example call a tool.

### Create a feature

To create a feature, we will need to create a file for that feature and make sure it has the mandatory fields required of that feature. Which fields differ a bit between tools, resources and prompts.

**Python**

```python
# tools/schema.py
from pydantic import BaseModel

class AddInputModel(BaseModel):
    a: float
    b: float

# tools/add.py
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

here you can see how we do the following:

- Create a schema using Pydantic `AddInputModel` with fields `a` and `b` in file *schema.py*.
- Validate the incoming request as an `AddInputModel`. If the arguments don't
  match, validation raises an error that the call handler reports to the client:

   ```python
   input_model = AddInputModel.model_validate(args)
   ```

You can choose whether to put this parsing logic in the tool call itself or in the handler function.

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

```typescript
// tools/add.ts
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

- In the handler dealing with all tool calls, we now try to parse the incoming request into the tool's defined schema:

    ```typescript
    const input = tool.rawSchema.parse(request.params.arguments);
    ```

    if that works then we proceed to call the actual tool:

    ```typescript
    const result = await tool.callback(input);
    ```

As you can see, this approach creates a great architecture as everything has its place, the *server.ts* is a very small file that only wires up the request handlers and each feature is in their respective folder i.e tools/, resources/ or /prompts.

Great, let's try to build this next. 

## Exercise: Creating a low-level server

In this exercise, we will do the following:

1. Create a low-level server handling listing of tools and calling of tools.
1. Implement an architecture you can build upon.
1. Add validation to ensure your tool calls are properly validated.

### -1- Create an architecture

The first thing we need to address is an architecture that helps us scale as we add more features, here's what it looks like:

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

Now we have set up an architecture that ensures we can easily add new tools in a tools folder. Feel free to follow this to add subdirectories for resources and prompts.

### -2- Creating a tool

Let's see what creating a tool looks like next. First, it needs to be created in its *tool* subdirectory like so:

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

The `add` dictionary contains the name, description, input schema, and handler.

There's also *schema.py* that's used to define the input schema used by our tool:

```python
from pydantic import BaseModel

class AddInputModel(BaseModel):

    a: float

    b: float
```

We also need to populate *__init__.py* to ensure the tools directory is treated as a module. Additionally, we need to expose the modules within it like so:

```python
from .add import add

tools = {
  add["name"] : add
}
```

We can keep adding to this file as we add more tools.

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

Here we create a dictionary consisting of properties:

- name, this is the name of the tool.
- rawSchema, this is the Zod schema, it will be used to validate incoming requests to call this tool.
- inputSchema, this schema will be used by the handler.
- callback, this is used to invoke the tool.

The `schema.ts` file defines the input schema:

```typescript
import { z } from 'zod';

export const MathInputSchema = z.object({ a: z.number(), b: z.number() });
```

The `index.ts` file collects the tools for the server:

```typescript
import addTool from "./add.js";
import subtractTool from "./subtract.js";
import type { Tool } from "./tool.js";

export const tools: Tool[] = [addTool, subtractTool];
```

Great, let's proceed to handle the listing of our tools next.

### -3- Handle tool listing

Next, to handle listing our tools, we need to set up a request handler for that. Here's what we need to add to our server file:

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

Here, we implement the function `handle_list_tools` and later pass it to the server as `on_list_tools=handle_list_tools`. In this function, we need to produce a list of tools. Note how each tool needs to have a name, description and input schema (`input_schema` in Python, `inputSchema` on the wire). `convert_to_json` turns the Pydantic model into a JSON schema, see [server.py](./code/python/server.py) for its implementation.   

**TypeScript**

Use `setRequestHandler` with the method string `"tools/list"` to install the listing handler:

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

Great, now we have solved the piece of listing tools, let's look at how we could be calling tools next.

### -4- Handle calling a tool

To call a tool, we need set up another request handler, this time focused on dealing with a request specifying which feature to call and with what arguments.

**Python**

Let's implement a function like `handle_call_tool` and pass it to the server as `on_call_tool=handle_call_tool`. Within that function, we need to parse out the tool name, its argument and ensure the arguments are valid for the tool in question. We can either validate the arguments in this function or downstream in the actual tool.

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
        result = await tool["handler"](arguments)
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

Here's what goes on:

- The tool name and its arguments come from the request parameters, `params.name` and `params.arguments`.

- The tool is called with `result = await tool["handler"](arguments)`. The validation of the arguments happens in the `handler` property which points to a function, if that fails it will raise an exception. 

There, now we have a full understanding of listing and calling tools using a low-level server.

See the [full example](./code/README.md) here

## Assignment

Add a tool to the tools directory and its index. For resources or prompts,
add the corresponding handlers and registrations as well.

Use the [complete examples](./code/README.md) as a starting point.

## Summary

In this chapter, we saw how low-level server approach worked and how that can help us create a nice architecture we can keep building on. We also discussed validation and you were shown how to work with validation libraries to create schemas for input validation.

## Check your understanding

Why validate arguments in a low-level handler? A caller can send invalid input;
the handler must reject it instead of assuming it matches the advertised schema.

## What's Next

Return to [the learning path](../README.md#your-learning-path) or explore
[client-owned model requests](../14-sampling/README.md).
