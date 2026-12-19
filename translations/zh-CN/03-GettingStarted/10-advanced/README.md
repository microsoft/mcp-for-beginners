# 高级服务器用法

本课程面向 [MCP 规范 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**难度:** 高级；选修。 **预计时长:** 60–120 分钟，不包括
环境设置。 **前置要求:** 在
[核心学习路径](../README.md#your-learning-path).

**选修路径:** 从 [学习路径](../README.md#your-learning-path);
然后返回，或探索
[MRTR 引导式征询](../../05-AdvancedTopics/mcp-protocol-features/README.md).

## 你将学到什么

比较高级注册方式与底层处理器，并使用 Pydantic 或 Zod 验证工具
参数。

以下代码片段展示了实现中的各个部分。
如需完整的设置说明和可运行示例，请选择
[Python 或 TypeScript 指南](./code/README.md).

MCP SDK 提供两种不同类型的服务器：常规服务器和底层服务器。通常，你会使用常规服务器为其添加功能。不过，在某些情况下，你可能需要依赖底层服务器，例如：

- 更好的架构。常规服务器和底层服务器都可以构建出清晰的架构，不过也可以说，使用底层服务器会稍微容易一些。
- 协议控制。底层服务器会直接公开带类型的请求处理器
  。对于由客户端发起的模型调用，请使用
  [直接调用提供商的 LLM 客户端](../03-llm-client/README.md)，而不是已弃用的
  采样。对于不敏感的用户输入，请使用
  [MRTR 引导式征询](../../05-AdvancedTopics/mcp-protocol-features/README.md).

## 常规服务器与底层服务器

下面展示了如何使用常规服务器创建 MCP Server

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

关键在于，你要显式添加服务器需要具备的每个工具、资源或提示。这样做并没有问题。  

### 底层服务器方式

使用底层方式时，你需要直接处理协议方法。对于本例中的
工具，请定义两个处理器：

- 列出所有工具。一个函数负责处理所有列出工具的请求。
- 处理所有工具调用。这里也只需一个函数来处理工具调用。

听起来工作量可能更少，对吧？这样一来，我不必注册工具，只需确保列出所有工具时会列出它，并且收到调用工具的请求时会调用它。 

来看看现在的代码：

**Python:** 在 SDK 2.x 中 (`mcp>=2.3.0,<3`)，将异步处理器传递给
`Server` 构造函数。每个处理器都会接收请求上下文和带类型的参数
并返回完整的结果对象。本练习展示了
[列表处理器](#-3--handle-tool-listing).

以及 [TypeScript 列表处理器](#-3--handle-tool-listing) 也出现在同一个
练习中。

这些处理器会返回工具定义。每个工具都有名称和输入
架构；Python 练习中还包含描述。定义可以
放在单独的文件夹中，例如：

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

太好了，这样我们的架构就可以设计得相当清晰。

那么调用工具也是同样的思路吗？也就是用一个处理器调用任意工具？没错，下面是相应代码：

**Python:** 请参阅 [调用处理器](#-4--handle-calling-a-tool) ，见练习。
它会选择指定名称的工具，验证其参数，并返回工具结果。

而 [TypeScript 示例](#-3--handle-tool-listing) 包含两个处理器：它
会查找指定名称的工具、验证参数并调用其回调函数。

## 通过验证改进处理方式

工具处理器还必须验证收到的参数。本例中 Python 使用
Pydantic，TypeScript 使用 Zod。思路是：

- 将创建功能的逻辑 (（工具、资源或提示）) 移至其专属文件夹。
- 添加一种机制，用于验证收到的请求，例如调用工具的请求。

### 创建功能

不同功能有不同的必填字段。 [工具练习](#-2--creating-a-tool)
定义了一个 `add` 工具及其输入架构。Python 处理器使用 Pydantic 验证其
参数；如果验证失败，调用处理器会将错误报告给客户端。
。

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

这个 [TypeScript 调用处理器](#-3--handle-tool-listing) 会在调用回调函数之前，使用工具的 Zod 架构解析传入的
参数。这样就将验证和工具逻辑从服务器的请求处理器中
分离出来。

## 练习：创建底层服务器

在本练习中，我们将完成以下工作：

1. 创建一个底层服务器，用于处理工具列表和工具调用。
1. 实现一种可供后续扩展的架构。
1. 添加验证，确保工具调用经过正确验证。

### -1- 创建架构

首先，我们需要解决架构问题，以便随着功能增加而扩展。架构如下：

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

现在，我们已经搭建好架构，可以轻松地在 tools 文件夹中添加新工具。你也可以参照这种方式，为资源和提示添加子目录。

### -2- 创建工具

接下来看看如何创建工具。首先，需要在其 <em>工具</em> 子目录中创建，例如：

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

这个 `add` 字典包含名称、描述、输入架构和处理器。

此外还有 *schema.py* 用于定义工具所使用的输入架构：

```python
from pydantic import BaseModel

class AddInputModel(BaseModel):

    a: float

    b: float
```

我们还需要填充 *__init__.py* ，以确保 tools 目录被视为一个模块。此外，还需要像这样公开其中的模块：

```python
from .add import add

tools = {
  add["name"] : add
}
```

添加更多工具时，我们可以继续扩展此文件。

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

这里我们创建了一个包含以下属性的字典：

- name，即工具的名称。
- rawSchema，即 Zod 架构，用于验证调用此工具的传入请求。
- inputSchema，即列出工具时向客户端公布的 JSON 架构。
- callback，用于调用工具。

这个 `schema.ts` 文件定义了输入架构：

```typescript
import { z } from 'zod';

export const MathInputSchema = z.object({ a: z.number(), b: z.number() });
```

这个 `index.ts` 文件汇集了服务器使用的工具：

```typescript
import addTool from "./add.js";
import subtractTool from "./subtract.js";
import type { Tool } from "./tool.js";

export const tools: Tool[] = [addTool, subtractTool];
```

很好，接下来我们继续处理工具列表。

### -3- 处理工具列表

接下来，要处理工具列表，我们需要为此设置一个请求处理器。下面是需要添加到服务器文件中的内容：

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

这里，我们实现函数 `handle_list_tools` ，然后将其作为 `on_list_tools=handle_list_tools`传递给服务器。在此函数中，我们需要生成工具列表。请注意，每个工具都需要有名称、描述和输入架构 (`input_schema` 在 Python 中， `inputSchema` 在线传输时). `convert_to_json` 会将 Pydantic 模型转换为 JSON 架构，具体实现请参见 [server.py](../../../../03-GettingStarted/10-advanced/code/python/server.py) 。   

**TypeScript**

使用 `setRequestHandler` 以及方法字符串 `"tools/list"` 来安装列表处理器：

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

很好，现在工具列表这部分已经完成，接下来看看如何调用工具。

### -4- 处理工具调用

要调用工具，我们需要设置另一个请求处理器，专门处理指定要调用哪项功能以及使用哪些参数的请求。

**Python**

我们来实现一个类似 `handle_call_tool` 的函数，并将其作为 `on_call_tool=handle_call_tool`传递给服务器。在该函数中，我们需要解析工具名称及其参数，并确保参数符合相应工具的要求。我们可以在此函数中验证参数，也可以在下游的实际工具中验证。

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

具体过程如下：

- 工具名称及其参数来自请求参数， `params.name` 并且 `params.arguments`.

- 工具会通过 `result = await tool["handler"](../../../../03-GettingStarted/10-advanced/arguments)`调用。参数验证在 `handler` 属性中执行，该属性指向一个函数；如果验证失败，就会引发异常。 

这样，我们就完整了解了如何使用底层服务器列出和调用工具。

请参阅 [完整示例](./code/README.md) 。

## 作业

向 tools 目录及其索引中添加一个工具。对于资源或提示，
也添加相应的处理器和注册项。

以 [完整示例](./code/README.md) 作为起点。

## 总结

本章介绍了底层服务器方式的工作原理，以及它如何帮助我们创建易于持续扩展的清晰架构。我们还讨论了验证，并展示了如何使用验证库创建输入验证架构。

## 检查你的理解

为什么要在底层处理器中验证参数？调用方可能会发送无效输入；
处理器必须拒绝这些输入，而不能假设它们符合公布的架构。

## 下一步

返回 [学习路径](../README.md#your-learning-path) 或探索
[MRTR 引导式征询。](../../05-AdvancedTopics/mcp-protocol-features/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免责声明**：
本文件由 AI 翻译服务 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻译完成。尽管我们力求准确，但请注意，自动翻译可能包含错误或不准确之处。原始语言版文件应视为权威来源。对于重要信息，建议使用专业人工翻译。我们对因使用本翻译而产生的任何误解或误释不承担责任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->