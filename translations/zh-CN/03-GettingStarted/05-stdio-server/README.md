# 使用 stdio 传输的 MCP 服务器

本课程适用于 [MCP 规范 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**级别:** 初级。 **预计时长:** 45–90 分钟，不含设置时间。
**先修课程:** [你的第一个服务器](../01-first-server/README.md).

**学习路径:** [上一课：VS Code](../04-vscode/README.md) |
[下一课：Streamable HTTP](../06-http-streaming/README.md).

在客户端启动本地服务器进程时，使用 **stdio** 。对于单独托管的服务器，请使用
**Streamable HTTP** 并进行身份验证
和 HTTP 安全控制。两种传输方式都不是在所有情况下都更安全
或更快；应根据部署边界进行选择。

stdio 传输通过子进程的标准输入和标准输出传递 MCP 消息。
旧版 HTTP+SSE 传输已弃用；这并不意味着
当前 Streamable HTTP 中的 SSE 响应格式也已弃用。

## 概述

本课程介绍如何使用 stdio 传输构建和使用 MCP 服务器。

## 学习目标

完成本课程后，你将能够：

- 使用 stdio 传输构建 MCP 服务器。
- 使用 Inspector 调试 MCP 服务器。
- 使用 Visual Studio Code 接入 MCP 服务器。
- 为客户端管理的本地进程选择 stdio，为托管服务器选择 HTTP。


## stdio 传输——工作原理

stdio 传输是 MCP 规范中的两种标准传输方式之一
`2026-07-28`。其工作原理如下：

- <strong>简单通信</strong>: 服务器从标准输入读取 JSON-RPC 消息 (`stdin`) 并将消息发送到标准输出 (`stdout`).
- <strong>基于进程</strong>: 客户端将 MCP 服务器作为子进程启动。
- <strong>消息格式</strong>: 消息是单独的 JSON-RPC 请求、通知或响应，以换行符分隔。
- <strong>日志记录</strong>: 服务器可以向标准错误写入 UTF-8 字符串 (`stderr`) 以用于日志记录。

### 关键要求：
- 消息必须以换行符分隔，且不得包含嵌入的换行符
- 服务器不得向 `stdout` 写入任何非有效 MCP 消息的内容
- 客户端不得向服务器的 `stdin` 写入任何非有效 MCP 消息的内容

### TypeScript

该 [TypeScript 示例](#typescript-stdio-server-example) 使用现代的
服务入口，而不是旧版握手连接。

### Python

该 [Python 实验](#step-1-create-a-basic-stdio-server) 会创建一个 `MCPServer`
(，名为 `FastMCP` （适用于 SDK 1.x）)，使用装饰器注册工具并启动
stdio 传输，使用 `server.run(transport="stdio")`.

### .NET

此片段配置了传输方式；下面的完整示例还会
定义 `Tools` 类。

```csharp
using Microsoft.Extensions.DependencyInjection;
using Microsoft.Extensions.Hosting;
using Microsoft.Extensions.Logging;
using ModelContextProtocol.Server;

var builder = Host.CreateApplicationBuilder(args);

builder.Services
    .AddMcpServer()
    .WithStdioServerTransport()
    .WithTools<Tools>();

// The console logger writes to stdout by default; stdout carries the JSON-RPC
// messages, so send all log output to stderr instead
builder.Logging.AddConsole(options => options.LogToStandardErrorThreshold = LogLevel.Trace);

var app = builder.Build();
await app.RunAsync();
```

与使用旧版 HTTP+SSE 传输的服务器不同，stdio 服务器：

- 不需要设置 Web 服务器或 HTTP 端点
- 由客户端作为子进程启动
- 通过 stdin/和 stdout 流进行通信
- 实现和调试更简单

## 练习：创建 stdio 服务器

创建服务器时，需要牢记两点：

- 客户端会将服务器作为子进程启动，并通过 stdin/和 stdout 与其通信，因此无需 Web 服务器或 HTTP 端点。
- stdout 专用于 JSON-RPC 消息，因此所有日志都必须写入 stderr。

## 实验：创建一个简单的 MCP stdio 服务器

在本实验中，创建一个本地 stdio 服务器，其中包含可供 MCP 客户端调用的工具。

### 先决条件

- Python 3.10 或更高版本
- MCP Python SDK： `pip install "mcp[cli]>=2.3.0,<3"`
- 具备异步编程的基础知识

## 与已弃用的 SSE 方案的主要区别

此处所说的已弃用方案是指旧版 HTTP+SSE 传输，而不是
Streamable HTTP 使用的 SSE 响应格式。

**stdio 传输 (当前标准):**

- 简单的子进程模型——客户端将服务器作为子进程启动
- 通过 stdin/和 stdout 使用 JSON-RPC 消息进行通信
- 无需设置 HTTP 服务器
- 本地服务器进程无需网络监听器
- 更易于调试和开发

**HTTP+SSE 传输** (自
[MCP 2025-03-26 起已弃用](https://modelcontextprotocol.io/specification/2025-03-26/basic/transports#backwards-compatibility)):

- 需要配备 SSE 端点的 HTTP 服务器
- 需要更复杂的 Web 服务器基础设施设置
- HTTP 端点还会带来额外的安全考量
- 现在，Web 场景已由 Streamable HTTP 取代

### 创建使用 stdio 传输的服务器

要创建 stdio 服务器，我们需要：

1. <strong>导入所需库</strong> - 需要 MCP 服务器组件和 stdio 传输
2. <strong>创建服务器实例</strong> - 定义服务器及其功能
3. <strong>定义工具</strong> - 添加我们想要公开的功能
4. <strong>设置传输方式</strong> - 配置 stdio 通信
5. <strong>运行服务器</strong> - 启动服务器并处理消息

我们一步步来构建：

### 第 1 步：创建基本的 stdio 服务器

```python
import logging

from mcp.server import MCPServer

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# Create the server
server = MCPServer("example-stdio-server")

@server.tool()
def get_greeting(name: str) -> str:
    """Generate a personalized greeting"""
    return f"Hello, {name}! Welcome to MCP stdio server."

if __name__ == "__main__":
    # Run the server over the stdio transport
    server.run(transport="stdio")
```

### 第 2 步：添加更多工具

将这些函数添加到 `server.py` 之前，位于 `if __name__ == "__main__"`
代码块之前。否则服务器会在它们注册之前启动。

```python
@server.tool()
def calculate_sum(a: int, b: int) -> int:
    """Calculate the sum of two numbers"""
    return a + b

@server.tool()
def calculate_product(a: int, b: int) -> int:
    """Calculate the product of two numbers"""
    return a * b

@server.tool()
def get_server_info() -> dict:
    """Get information about this MCP server"""
    return {
        "server_name": "example-stdio-server",
        "version": "1.0.0",
        "transport": "stdio",
        "capabilities": ["tools"]
    }
```

### 第 3 步：运行服务器

将代码保存为 `server.py` 并从命令行运行：

```bash
python server.py
```

服务器将启动并等待来自 stdin 的输入。它会通过 stdio 传输使用 JSON-RPC 消息进行通信。

### 第 4 步：使用 Inspector 测试

你可以使用 MCP Inspector 测试服务器：

1. 启动 Inspector： `npx @modelcontextprotocol/inspector@2.18.0 python server.py`
2. 选择 <strong>现代</strong> 协议版本，并连接到服务器
3. 测试已创建的工具

## 调试 stdio 服务器

### 使用 MCP Inspector

MCP Inspector 是调试和测试 MCP 服务器的实用工具。下面介绍如何将它用于 stdio 服务器：

1. **运行 Inspector**:
   ```bash
   npx @modelcontextprotocol/inspector@2.18.0 python server.py
   ```

2. <strong>选择现代协议模式并连接</strong>, 然后测试服务器：
   - 查看服务器功能
   - 使用不同参数测试工具
   - 监控 JSON-RPC 消息
   - 调试连接问题

如果你的 npm 注册表中没有 Inspector 2.18.0，请参阅
[CLI 源代码构建替代方案](../13-mcp-inspector/README.md#installation).

### 使用 VS Code

Inspector 会启动自己的服务器进程。单独启动 VS Code 调试
会启动另一个进程，因此其中的断点无法监视 Inspector 的
服务器。请使用 stderr 日志，或将调试器附加到由客户端启动的
进程。

### 常见调试技巧

- 使用 `stderr` 记录日志——绝不要写入 `stdout` ，因为它专用于 MCP 消息
- 确保所有 JSON-RPC 消息都以换行符分隔
- 先使用简单工具进行测试，再添加复杂功能
- 使用 Inspector 验证消息格式

<!-- markdownlint-disable-next-line MD033 -->
<a id="consuming-your-stdio-server-in-vs-code"></a>

## 将 stdio 服务器连接到 Claude Desktop

构建 MCP stdio 服务器后，可以将它作为单独的主机连接到 Claude Desktop，
前提是其 MCP 客户端支持该服务器的协议版本。
要在使用 Copilot 的 VS Code 中操作，请参阅
[VS Code 课程](../04-vscode/README.md) 。

### 配置

1. **将 MCP 服务器条目添加** 到 `%APPDATA%\Claude\claude_desktop_config.json`
   (Windows) 或 `~/Library/Application Support/Claude/claude_desktop_config.json`
   (Mac)的配置中。如果文件不存在，请创建文件，并保留现有条目。
   将示例路径替换为服务器的绝对路径：

   ```json
   {
     "mcpServers": {
       "example-stdio-server": {
         "command": "python",
         "args": ["path/to/your/server.py"]
       }
     }
   }
   ```

   将 `command` 设置为安装了服务器依赖项的环境中的 Python 可执行文件。
   在 Windows 路径中转义反斜杠，
   在 JSON 中应写作 `\\` 。

2. **重启 Claude**: 关闭并重新打开 Claude，以加载新的服务器配置。

3. <strong>测试连接</strong>: 与 Claude 开始对话，并尝试使用服务器的工具：
   - “可以用问候工具向我问好吗？”
   - “计算 15 和 27 的和”
   - “服务器信息是什么？”

### TypeScript stdio 服务器示例

已检入的 [TypeScript 解决方案](solution/typescript/README.md) 实现了这四个工具。其完整入口点如下：

```typescript
#!/usr/bin/env node
import { McpServer } from "@modelcontextprotocol/server";
import { serveStdio } from "@modelcontextprotocol/server/stdio";
import { z } from "zod";

function createServer(): McpServer {
  const server = new McpServer({ name: "example-stdio-server", version: "1.0.0" });
  const numbers = z.object({
    a: z.number().describe("First number"),
    b: z.number().describe("Second number"),
  });
  server.registerTool("add", { description: "Add two numbers", inputSchema: numbers },
    async ({ a, b }) => ({ content: [{ type: "text", text: `${a} + ${b} = ${a + b}` }] }));
  server.registerTool("multiply", { description: "Multiply two numbers", inputSchema: numbers },
    async ({ a, b }) => ({ content: [{ type: "text", text: `${a} * ${b} = ${a * b}` }] }));
  server.registerTool("get_greeting", {
    description: "Generate a personalized greeting",
    inputSchema: z.object({ name: z.string() }),
  }, async ({ name }) => ({
    content: [{ type: "text", text: `Hello, ${name}! Welcome to the MCP stdio server.` }],
  }));
  server.registerTool("get_server_info", { description: "Get information about this server" }, async () => ({
    content: [{ type: "text", text: JSON.stringify({
      server_name: "example-stdio-server",
      version: "1.0.0",
      transport: "stdio",
      protocol: "2026-07-28",
    }) }],
  }));
  return server;
}

serveStdio(createServer, { legacy: "reject", onerror: console.error });
console.error("MCP server serving modern stdio (2026-07-28)");
```

### .NET stdio 服务器示例

```csharp
using Microsoft.Extensions.DependencyInjection;
using Microsoft.Extensions.Hosting;
using Microsoft.Extensions.Logging;
using ModelContextProtocol.Server;
using System.ComponentModel;

var builder = Host.CreateApplicationBuilder(args);

builder.Logging.AddConsole(options => options.LogToStandardErrorThreshold = LogLevel.Trace);

builder.Services
    .AddMcpServer()
    .WithStdioServerTransport()
    .WithTools<Tools>();

var app = builder.Build();
await app.RunAsync();

[McpServerToolType]
public class Tools
{
    [McpServerTool, Description("Get a personalized greeting")]
    public string GetGreeting(string name)
    {
        return $"Hello, {name}! Welcome to MCP stdio server.";
    }

    [McpServerTool, Description("Calculate the sum of two numbers")]
    public int CalculateSum(int a, int b)
    {
        return a + b;
    }
}
```

## 总结

在本次更新的课程中，你学习了如何：

- 使用当前的 **stdio 传输构建本地 MCP 服务器**
- 区分已弃用的 HTTP+SSE 传输、stdio 和 Streamable HTTP
- 创建可由 MCP 客户端调用的工具
- 使用 MCP Inspector 调试服务器
- 将 stdio 服务器集成到 VS Code 和 Claude 中

对于本地子进程，stdio 无需打开 HTTP 监听器。但它
不能取代授权、安全的工具设计，或用于远程部署的现代 HTTP 传输。
。


## 练习：测试 stdio 服务器

现在你已经构建了 stdio 服务器，接下来测试一下，确保它能正常工作。

### 先决条件

1. 准备好 Node.js 和 npm，以便使用 Inspector 2.18.0。
2. 将服务器代码保存为 `server.py`.

### 使用 Inspector 测试

1. **使用你的服务器启动 Inspector**:
   ```bash
   npx @modelcontextprotocol/inspector@2.18.0 python server.py
   ```

2. **打开 Web 界面，**, 选择现代协议模式，然后连接。

3. <strong>测试工具</strong>: 
   - 尝试使用不同名称调用 `get_greeting` 工具
   - 测试 `calculate_sum` 工具的不同数字参数
   - 调用 `get_server_info` 工具以查看服务器元数据

4. <strong>监控通信</strong>: Inspector 会显示客户端与服务器之间交换的 JSON-RPC 消息。

### 你应该看到的内容

服务器正确启动后，你应该会看到：
- Inspector 中列出的服务器功能
- 可供测试的工具
- 成功交换的 JSON-RPC 消息
- 界面中显示的工具响应

### 常见问题和解决方案

**服务器无法启动:**
- 检查是否已安装所有依赖项： `pip install "mcp[cli]>=2.3.0,<3"`
- 检查 Python 语法和缩进
- 查看控制台中的错误消息

**工具未显示:**
- 确保存在 `@server.tool()` 装饰器
- 检查工具函数是否在 `main()`
- 之前定义

**确认服务器配置正确:**
- 连接问题
- 确保服务器正确使用 stdio 传输
- 检查是否有其他进程造成干扰

## 验证 Inspector 命令语法

作业
为服务器添加一个本地工具，并使用多个输入进行测试。如果你
选择调用外部 API，请避免发送敏感数据，并将其响应视为不可信内容。
## 解决方案

[解决方案](./solution/README.md) 下面是一个可运行代码的解决方案示例。

## 要点回顾

本章要点如下：

- stdio 传输是本地 MCP 服务器的推荐机制。
- stdio 传输通过标准输入和输出流，让 MCP 服务器与客户端能够顺畅通信。
- 你可以使用 Inspector 和 Visual Studio Code 直接接入 stdio 服务器，使调试和集成变得简单。

## 检查理解情况

stdio 服务器应将诊断日志写到哪里？使用 stderr；stdout 用于传递
发往客户端的 MCP 消息。

## 示例 

- [Java 计算器](../samples/java/calculator/README.md)
- [.NET 计算器](../../../../03-GettingStarted/samples/csharp)
- [JavaScript 计算器](../samples/javascript/README.md)
- [TypeScript 计算器](../samples/typescript/README.md)
- [Python 计算器](../../../../03-GettingStarted/samples/python) 

## 接下来

现在你已经学习了如何使用 stdio 传输构建 MCP 服务器，可以继续探索更高级的主题：

- <strong>下一步</strong>: [使用 MCP 进行 HTTP 流式传输 (Streamable HTTP)](../06-http-streaming/README.md) - 了解另一种受支持的远程服务器传输机制
- <strong>进阶</strong>: [MCP 安全最佳实践](../../02-Security/README.md) - 在 MCP 服务器中实施安全措施
- <strong>生产环境</strong>: [部署策略](../09-deployment/README.md) - 将服务器部署到生产环境

## 其他资源

- [SSE](https://developer.mozilla.org/en-US/docs/Web/API/Server-sent_events)
- [MCP 规范 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28/) - 当前规范
- [MCP SDK 文档](https://github.com/modelcontextprotocol) - 所有语言的 SDK 参考
- [社区示例](../../06-CommunityContributions/README.md) - 更多社区提供的服务器示例

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免责声明**：
本文件由 AI 翻译服务 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻译完成。尽管我们力求准确，但请注意，自动翻译可能包含错误或不准确之处。原始语言版文件应视为权威来源。对于重要信息，建议使用专业人工翻译。我们对因使用本翻译而产生的任何误解或误释不承担责任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->