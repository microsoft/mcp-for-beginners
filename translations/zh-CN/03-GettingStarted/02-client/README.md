# 创建客户端

本课程面向 [MCP 规范 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**级别:** 初级。 **预计时长:** 45–90 分钟，不包括设置时间。
**先修课程:** [你的第一个服务器](../01-first-server/README.md).

**学习路径:** [上一课：第一个服务器](../01-first-server/README.md) |
[下一课：使用 LLM 的客户端](../03-llm-client/README.md).

客户端是直接与 MCP 服务器通信，以请求资源、工具和提示的自定义应用程序或脚本。与提供图形界面以便和服务器交互的检查器工具不同，编写自己的客户端可以实现编程式和自动化交互。这样，开发者便能将 MCP 功能集成到自己的工作流中、自动执行任务，并构建满足特定需求的自定义解决方案。

## 概述

本课程将介绍模型上下文协议 (MCP) 生态系统中的客户端概念。你将学习如何编写自己的客户端，并让它连接到 MCP 服务器。

## 学习目标

完成本课程后，你将能够：

- 了解客户端可以做什么。
- 编写自己的客户端。
- 连接客户端并使用 MCP 服务器进行测试，以确保服务器按预期工作。

## 编写客户端需要做什么？

要编写客户端，你需要完成以下操作：

- <strong>导入正确的库</strong>. 你将使用与之前相同的库，只是使用不同的构造。
- <strong>实例化客户端</strong>. 这包括创建客户端实例，并将其连接到所选的传输方式。
- <strong>决定要列出哪些资源</strong>. 你的 MCP 服务器包含资源、工具和提示，你需要决定列出哪些内容。
- <strong>将客户端集成到宿主应用程序中</strong>. 了解服务器的功能后，你需要将其集成到宿主应用程序中，这样用户输入提示或其他命令时，就会调用相应的服务器功能。

现在我们已经大致了解接下来要做什么，下面来看一个示例。

### 首先发送哪个请求？

在 `2026-07-28` 没有 `initialize` 握手，也没有必须首先发送的调用。
每个请求都会携带其协议版本和客户端功能 `_meta`,
因此，这两种请求都可以作为首个请求：

| 首个请求 | 客户端选择该请求时 | 服务器返回的内容 |
| --- | --- | --- |
| `server/discover` | 它希望在执行任何操作之前，先获取受支持的版本和服务器功能。 | `supportedVersions`、功能和服务器信息。 |
| `tools/list` (或任何其他普通请求) | 它已经知道自己需要的版本。 | 普通结果，或者 `-32022` 如果版本不正确，则返回受支持的版本。 |

服务器必须实现 `server/discover`；客户端可以调用它。下面的若干
示例会先进行发现；这是这些客户端的选择，并非
协议规定。 `first-request-without-discovery` 步骤在
[3.17 线缆跟踪记录](../../../../03-GettingStarted/17-stateless-core/wire-transcript.json) 证明
另一种顺序也能在真实服务器上正常工作。

如果想使用本地代码和进程权限进行选做练习，请尝试
[Python 标准输入输出代码查找练习](./solution/python/code-lookup/README.md).
它使用一次性存储库，不需要模型或云账户。

### 客户端示例

来看看这个客户端示例：

### TypeScript

此完整客户端从 `solution/typescript` 之后 `npm ci` 和 `npm run build`:

```typescript
import { Client } from "@modelcontextprotocol/client";
import { StdioClientTransport } from "@modelcontextprotocol/client/stdio";

const transport = new StdioClientTransport({
  command: "node",
  args: ["./build/index.js"]
});

const client = new Client(
  {
    name: "example-client",
    version: "1.0.0"
  },
  { versionNegotiation: { mode: { pin: "2026-07-28" } } }
);

await client.connect(transport);

// List prompts
const prompts = await client.listPrompts();

// Get a prompt
const prompt = await client.getPrompt({
  name: "review-code",
  arguments: {
    code: "console.log(\"hello\");"
  }
});

console.log("Prompt: ", prompt.messages[0].content);

// List resources
const resources = await client.listResources();
for(let resource in resources.resources) {
  console.log("Resource: ", resource);
}

// List resource templates
const templates = await client.listResourceTemplates();
for(let template of templates.resourceTemplates) {
  console.log("Resource template: ", template.name);
}

// Read a resource
const resource = await client.readResource({
  uri: "greeting://hello"
});
const content = resource.contents[0];
console.log("Resource: ", "text" in content ? content.text : content.blob);

// Call a tool
const result = await client.callTool({
  name: "add",
  arguments: {
    a: 1,
    b: 8
  }
});

console.log("Tool result: ", result);

await client.close();
```

已检入的客户端的 `for...in` 循环会打印资源索引，而不是资源
名称。如果服务器未列出任何具体
资源，则不会打印资源索引；模板会单独列出。

## 练习：编写客户端

如上所述，我们来仔细讲解代码；如果你愿意，也可以跟着一起编写。
选择一种语言。以下代码片段会逐步扩展；对于 Python，
请将列表和调用代码片段放在已连接的 `async with`
代码块中，并在它退出前执行。链接中的解决方案提供了完整文件。

### -1- 导入库

导入客户端和传输库。使用 **stdio**, 时，客户端会启动一个
本地服务器，并通过标准输入和标准输出交换消息。
如果使用单独托管的服务器，请参阅
[Streamable HTTP](../06-http-streaming/README.md)。较旧的 HTTP+SSE
传输已弃用；请勿在新的实现中使用。

#### TypeScript

```typescript
import { Client } from "@modelcontextprotocol/client";
import { StdioClientTransport } from "@modelcontextprotocol/client/stdio";
```

#### Python

```python
from mcp import Client, StdioServerParameters
```

#### .NET

```csharp
using Microsoft.Extensions.Configuration;
using Microsoft.Extensions.Hosting;
using ModelContextProtocol.Client;
using ModelContextProtocol.Protocol;
```

#### Java

对于 Java，你将创建一个客户端，用于连接上一项练习中的 MCP 服务器。使用相同的 Java Spring Boot 项目结构 [开始使用 MCP 服务器](../../../../03-GettingStarted/01-first-server/solution/java)，新建一个名为 `SDKClient` 的 Java 类，并在 `src/main/java/com/microsoft/mcp/sample/client/` 文件夹中添加以下导入语句：

```java
import java.util.Map;
import io.modelcontextprotocol.modern.client.McpClient;
import io.modelcontextprotocol.modern.client.transport.HttpClientMcpTransport;
import io.modelcontextprotocol.modern.client.transport.McpClientTransport;
import io.modelcontextprotocol.modern.McpSchema.CallToolResult;
import io.modelcontextprotocol.modern.McpSchema.ListToolsResult;
```

#### Rust

你需要将以下依赖项添加到你的 `Cargo.toml` 文件中。

```toml
[package]
name = "calculator-client"
version = "0.1.0"
edition = "2024"

[dependencies]
rmcp = { version = "3.12.1", features = ["client", "transport-child-process"] }
serde_json = "1.0.141"
tokio = { version = "1.46.1", features = ["rt-multi-thread"] }
```

然后，你可以在客户端代码中导入所需的库。

```rust
use rmcp::{
    RmcpError,
    model::{CallToolRequestParams, ClientConfig, ProtocolVersion},
    service::{ClientLifecycleMode, ClientServiceExt},
    transport::{ConfigureCommandExt, TokioChildProcess},
};
use tokio::process::Command;
```

接下来进行实例化。

### -2- 实例化客户端和传输

我们需要分别创建传输和客户端的实例：

#### TypeScript

明确指定修订版本。 `connect()` 会执行 `server/discover`；如果服务器不提供此版本，就会失败，而不会静默降级。

```typescript
const transport = new StdioClientTransport({
  command: "node",
  args: ["./build/index.js"]
});

const client = new Client(
  {
    name: "example-client",
    version: "1.0.0"
  },
  { versionNegotiation: { mode: { pin: "2026-07-28" } } }
);

await client.connect(transport);
```

#### Python

```python
from mcp.types import DiscoverResult
import asyncio
from pathlib import Path
import sys
from mcp import Client, StdioServerParameters

async def main() -> None:
    parameters = StdioServerParameters(
        command=sys.executable, args=[str(Path(__file__).with_name("server.py"))],
    )
    async with Client(parameters, mode="2026-07-28") as client:
        discovery = DiscoverResult.model_validate(await client.session.send_discover("2026-07-28"))
        client.session.adopt(discovery)
        print(discovery.supported_versions)

if __name__ == "__main__":
    asyncio.run(main())
```

在此示例中， `StdioServerParameters` 用于标识服务器进程。
`main` 负责连接客户端、发送发现请求、验证响应，
并采用服务器公布的功能。入口点通过 `main`
运行，使用 `asyncio.run`.

#### .NET

```csharp
using Microsoft.Extensions.Configuration;
using Microsoft.Extensions.Hosting;
using ModelContextProtocol.Client;
using ModelContextProtocol.Protocol;

var builder = Host.CreateApplicationBuilder(args);

builder.Configuration
    .AddEnvironmentVariables()
    .AddUserSecrets<Program>();

var clientTransport = new StdioClientTransport(new()
{
    Name = "Demo Server",
    Command = Environment.GetEnvironmentVariable("DOTNET_HOST_PATH") ?? "dotnet",
    Arguments = [Path.GetFullPath(Path.Combine(AppContext.BaseDirectory,
        "../../../../server/bin/Debug/net10.0/server.dll"))],
    InheritEnvironmentVariables = false,
    EnvironmentVariables = new Dictionary<string, string?>
    {
        ["DOTNET_ROOT"] = Environment.GetEnvironmentVariable("DOTNET_ROOT")
    },
});

await using var mcpClient = await McpClient.CreateAsync(clientTransport,
    new McpClientOptions { ProtocolVersion = "2026-07-28" });
```

在前面的代码中，我们已经：

- 导入所需的库。
- 创建了 stdio 传输，并创建了一个客户端 `mcpClient`。之后我们将用它来列出和调用 MCP 服务器上的功能。

该参数指向已编译的服务器 DLL。运行此客户端前，请先构建同级的
[服务器项目](./solution/server/README.md) 。

#### Java

```java
public class SDKClient {
    
    public static void main(String[] args) {
        var transport = HttpClientMcpTransport.builder("http://127.0.0.1:8080/mcp").build();
        new SDKClient(transport).run();
    }
    
    private final McpClientTransport transport;

    public SDKClient(McpClientTransport transport) {
        this.transport = transport;
    }

    public void run() {
        var client = McpClient.sync(this.transport).build();
        System.out.println("Server = " + client.discover());
        
        // Your client logic goes here
    }
}
```

在前面的代码中，我们已经：

- 创建了一个 main 方法，用于设置指向 `http://localhost:8080`的 Streamable HTTP 传输；它会与服务器的默认 MCP 端点通信， `/mcp`.
- 创建了一个以传输为构造函数参数的客户端类。
- 从官方 SDK 的 `io.modelcontextprotocol.modern` 包中创建同步客户端并发现 `2026-07-28`.
- 使用 `HttpClientMcpTransport` 进行逐请求的 Streamable HTTP 通信，不使用旧式初始化或协议会话。

#### Rust

已检入的 Rust 客户端会从 `03-GettingStarted/01-first-server/solution/rust`启动服务器。它会使用发现机制，并将 `2026-07-28` 作为唯一首选版本。

```rust
async fn main() -> Result<(), Box<dyn std::error::Error>> {
    let server_dir = std::path::Path::new(env!("CARGO_MANIFEST_DIR"))
        .join("../../../01-first-server/solution/rust");

    let client = ClientConfig::default()
        .with_protocol_version(ProtocolVersion::V_2026_07_28)
        .serve_with_lifecycle(
            TokioChildProcess::new(Command::new("cargo").configure(|cmd| {
                cmd.args(["run", "--quiet", "--locked"])
                    .current_dir(server_dir);
            }))
            .map_err(RmcpError::transport_creation::<TokioChildProcess>)?,
            ClientLifecycleMode::Discover {
                preferred_versions: vec![ProtocolVersion::V_2026_07_28],
            },
        )
        .await?;

    // Discovery has completed; later requests carry their own protocol context.

    // TODO: List tools

    // TODO: Call add tool with arguments = {"a": 3, "b": 2}

    client.cancel().await?;
    Ok(())
}
```

### -3- 列出服务器功能

现在，我们有了一个可以连接的客户端，只要运行程序即可。不过，它实际上还没有列出服务器的功能，接下来就来完成这一步：

#### TypeScript

检查服务器公布的功能：

```typescript
const tools = await client.listTools();
const resources = await client.listResources();
const templates = await client.listResourceTemplates();
const prompts = await client.listPrompts();
```

#### Python

```python
# Inside the connected Client block:
resources = await client.list_resources()
print([str(resource.uri) for resource in resources.resources])
tools = await client.list_tools()
print([tool.name for tool in tools.tools])
templates = await client.list_resource_templates()
print([template.uri_template for template in templates.resource_templates])
```

这里我们列出可用资源、 `list_resources()` 工具， `list_tools` 并将它们打印出来。

#### .NET

```csharp
Console.WriteLine("Listing tools");
var tools = await mcpClient.ListToolsAsync();
foreach (var tool in tools)
{
    Console.WriteLine($"Connected to server with tools: {tool.Name}");
}
```

上面的示例展示了如何列出服务器上的工具。然后，我们会打印出每个工具的名称。

#### Java

```java
// List and demonstrate tools
ListToolsResult toolsList = client.tools().list();
System.out.println("Available Tools = " + toolsList);
```

在前面的代码中，我们已经：

- 调用了 `client.tools().list()` 以获取服务器上的工具。
- 收到一个 `ListToolsResult` ，其中包含所有工具的信息，包括名称、说明和输入架构。

协议不再定义 `ping`。需要检查版本支持情况或功能时，请调用 `server/discover`.

很好，现在我们已经获取了所有功能。接下来要考虑的是何时使用它们？这个客户端相当简单，也就是说，我们需要在需要时显式调用相应功能。在下一章中，我们会创建一个更高级的客户端，它可以使用自己的大型语言模型（LLM）。不过现在，先来看看如何调用服务器上的功能：

#### Rust

在 `main` 函数中，连接客户端后，读取服务器信息并列出部分功能。这里没有 `initialize` 握手；每个请求都携带自己的协议元数据。

```rust
let server_info = client.peer_info();
println!("Server info: {:?}", server_info);

// List tools
let tools = client.list_tools(Default::default()).await?;
println!("Available tools: {:?}", tools);
```

### -4- 调用功能

要调用这些功能，我们需要确保指定正确的参数，有时还需要指定要调用的功能名称。

#### TypeScript

读取问候语、获取评审提示，并调用加法工具：

```typescript
const resource = await client.readResource({ uri: "greeting://Ada" });
const prompt = await client.getPrompt({ name: "review-code", arguments: { code: "const x = 1;" } });
const result = await client.callTool({ name: "add", arguments: { a: 1, b: 8 } });
console.log(resource.contents, prompt.messages, result.content);
await client.close();
```

#### Python

```python
from mcp.types import TextResourceContents

resource = await client.read_resource("greeting://World")
for content in resource.contents:
    if isinstance(content, TextResourceContents):
        print(content.text)
result = await client.call_tool("add", {"a": 1, "b": 7})
if result.is_error:
    raise RuntimeError(str(result.content))
print(result.structured_content)
```

在前面的代码中，我们已经：

- 调用了名为 `greeting` 的资源，使用 `read_resource`.
- 调用了名为 `add` 的工具，使用 `call_tool`.

#### .NET

1. 添加一些调用工具的代码：

  ```csharp
  var result = await mcpClient.CallToolAsync(
      "add",
      new Dictionary<string, object?>() { ["a"] = 1, ["b"] = 3  },
      cancellationToken:CancellationToken.None);
  ```

1. 下面是一些用于处理并打印结果的代码：

  ```csharp
  Console.WriteLine("Result: " + ((TextContentBlock)result.Content[0]).Text);
  // Result: Sum 4
  ```

#### Java

```java
// Call various calculator tools
CallToolResult resultAdd = client.tool("add").arguments(Map.of("a", 5.0, "b", 3.0)).call();
System.out.println("Add Result = " + resultAdd);

CallToolResult resultSubtract = client.tool("subtract").arguments(Map.of("a", 10.0, "b", 4.0)).call();
System.out.println("Subtract Result = " + resultSubtract);

CallToolResult resultMultiply = client.tool("multiply").arguments(Map.of("a", 6.0, "b", 7.0)).call();
System.out.println("Multiply Result = " + resultMultiply);

CallToolResult resultDivide = client.tool("divide").arguments(Map.of("a", 20.0, "b", 4.0)).call();
System.out.println("Divide Result = " + resultDivide);

CallToolResult resultHelp = client.tool("help").arguments(Map.of()).call();
System.out.println("Help = " + resultHelp);
```

在前面的代码中，我们已经：

- 使用现代 SDK 的 `client.tool(...).arguments(...).call()` 构建器调用了计算器工具。
- 每次工具调用都会指定工具名称和一个 `Map` 包含该工具所需参数的对象。
- 服务器工具需要特定的参数名称 (例如，数学运算中的“a”和“b”).
- 返回结果为 `CallToolResult` 对象，其中包含服务器的响应。

#### Rust

```rust
// Call add tool with arguments = {"a": 3, "b": 2}
let a = 3;
let b = 2;
let tool_result = client
    .call_tool(
        CallToolRequestParams::new("add").with_arguments(
            serde_json::json!({ "a": a, "b": b })
                .as_object()
                .cloned()
                .unwrap_or_default(),
        ),
    )
    .await?;
println!("Result of {:?} + {:?}: {:?}", a, b, tool_result);
```

### -5- 运行客户端

要运行客户端，请在终端中输入以下命令：

#### TypeScript

在 `solution/typescript`中运行：

```sh
npm ci
npm run build
npm run client
```

客户端会启动同级的 `build/index.js` 服务器；无需在单独的终端中启动服务器。

#### Python

在 `solution/python`中，按照其
[设置说明](./solution/python/README.md)操作，然后运行：

```sh
python client.py
```

#### .NET

构建同级的 [服务器项目](./solution/server/README.md)，然后运行
目录中的客户端 `solution/dotnet`:

```sh
dotnet run
```

#### Java

首先，确保 MCP 服务器正在 `http://localhost:8080`上运行。然后运行客户端：

```bash
# Build you project
./mvnw clean compile

# Run the client
./mvnw exec:java -Dexec.mainClass="com.microsoft.mcp.sample.client.SDKClient"
```

或者，也可以运行解决方案文件夹中提供的完整客户端项目 `03-GettingStarted\02-client\solution\java`:

```bash
# Navigate to the solution directory
cd 03-GettingStarted/02-client/solution/java

# Build and run the JAR
./mvnw clean package
java -jar target/calculator-client-0.0.1-SNAPSHOT.jar
```

#### Rust

在 `solution/rust`中，按照
[Rust 设置指南](./solution/rust/README.md)操作，然后运行：

```bash
cargo fmt
cargo run
```

## 作业

在本作业中，你将运用所学知识编写客户端，并创建一个属于自己的客户端。

你可以使用下面的服务器，并通过自己的客户端代码调用它。试着为服务器添加更多功能，让它更有意思。

### TypeScript

作业请使用当前服务器。添加另一个工具，然后扩展已固定版本的客户端以调用它：

```typescript
import { McpServer, ResourceTemplate } from "@modelcontextprotocol/server";
import { serveStdio } from "@modelcontextprotocol/server/stdio";
import { z } from "zod";

function createServer(): McpServer {
const server = new McpServer({
  name: "Demo",
  version: "1.0.0"
});

// Add an addition tool
server.registerTool("add",
  { inputSchema: z.object({ a: z.number(), b: z.number() }) },
  async ({ a, b }) => ({
    content: [{ type: "text", text: String(a + b) }]
  })
);

// Add a dynamic greeting resource
server.registerResource(
  "greeting",
  new ResourceTemplate("greeting://{name}", { list: undefined }),
  { mimeType: "text/plain" },
  async (uri, { name }) => ({
    contents: [{
      uri: uri.href,
      text: `Hello, ${name}!`
    }]
  })
);

server.registerPrompt(
  "review-code",
  { argsSchema: z.object({ code: z.string() }) },
  ({ code }) => ({
    messages: [{
      role: "user",
      content: {
        type: "text",
        text: `Please review this code:\n\n${code}`
      }
    }]
  })
);

return server;
}

serveStdio(createServer, { legacy: "reject", onerror: console.error });
```

### Python

```python
# server.py
from mcp.server import MCPServer

# Create an MCP server
mcp = MCPServer("Demo")


# Add an addition tool
@mcp.tool()
def add(a: int, b: int) -> int:
    """Add two numbers"""
    return a + b


# Add a dynamic greeting resource
@mcp.resource("greeting://{name}")
def get_greeting(name: str) -> str:
    """Get a personalized greeting"""
    return f"Hello, {name}!"


if __name__ == "__main__":
    mcp.run()
```

### .NET

```csharp
using Microsoft.Extensions.DependencyInjection;
using Microsoft.Extensions.Hosting;
using Microsoft.Extensions.Logging;
using ModelContextProtocol.Server;
using System.ComponentModel;

var builder = Host.CreateApplicationBuilder(args);
builder.Logging.AddConsole(consoleLogOptions =>
{
    // Configure all logs to go to stderr
    consoleLogOptions.LogToStandardErrorThreshold = LogLevel.Trace;
});

builder.Services
    .AddMcpServer()
    .WithStdioServerTransport()
    .WithToolsFromAssembly();
await builder.Build().RunAsync();

[McpServerToolType]
public static class CalculatorTool
{
    [McpServerTool, Description("Adds two numbers")]
    public static string Add(int a, int b) => $"Sum {a + b}";
}
```

请参阅官方示例，了解如何添加 [提示](https://github.com/modelcontextprotocol/csharp-sdk/tree/main/samples/EverythingServer.Core/Prompts) 和 [资源](https://github.com/modelcontextprotocol/csharp-sdk/tree/main/samples/EverythingServer.Core/Resources).

此外，请查看此链接，了解如何调用 [提示和资源](https://github.com/modelcontextprotocol/csharp-sdk/tree/main/src/ModelContextProtocol.Core/Client).

### Rust

在 [上一节](../../../../03-GettingStarted/01-first-server)中，你学习了如何使用 Rust 创建一个简单的 MCP 服务器。你可以在此基础上继续构建，也可以通过此链接查看更多基于 Rust 的 MCP 服务器示例： [MCP 服务器示例](https://github.com/modelcontextprotocol/rust-sdk/tree/main/examples/servers)

## 解决方案

该 <strong>解决方案文件夹</strong> 包含针对不同语言的客户端。有些客户端会启动一个
本地服务器，而 Java 客户端则连接到单独运行的服务器。
各语言的功能和设置各不相同；请按照对应语言的 README 操作。

### 📁 解决方案结构

请在 [解决方案索引](./solution/README.md)中选择一种语言。每个解决方案
都有自己的项目文件和设置指南。该 `solution/server` 目录
还包含一个额外的 .NET 服务器。

### 🚀 各解决方案包含的内容

每个针对特定语言的解决方案都包含一个项目或脚本以及一个 README，
其中介绍了设置和运行说明。

### 📖 使用解决方案

按照所选语言的 README 安装依赖项、构建并运行
客户端。 **TypeScript 示例输出** 包含一个提示对象和一条问候语
模板、资源文本和工具结果。例如：

```text
Prompt:  { type: 'text', text: 'Please review this code:\n\nconsole.log("hello");' }
Resource template:  greeting
Resource:  Hello, hello!
Tool result:  { _meta: ..., content: [ { type: 'text', text: '9' } ] }
```

如需完整文档和分步说明，请参阅： **[📖 解决方案文档](./solution/README.md)**

## 🎯 完整示例

这些独立示例展示了不同的客户端操作。它们并未
实现相同的所有功能，也不一定使用相同的传输方式。

### 可用的完整示例

| 语言 | 文件 | 说明 |
|----------|------|-------------|
| **Java** | [`client_example_java.java`](../../../../03-GettingStarted/02-client/client_example_java.java) | 使用 Streamable HTTP 的 Java 客户端 |
| **C#** | [`client_example_csharp.cs`](../../../../03-GettingStarted/02-client/client_example_csharp.cs) | 完整的 C# 客户端，使用 stdio 传输并自动启动服务器 |
| **TypeScript** | [`client_example_typescript.ts`](../../../../03-GettingStarted/02-client/client_example_typescript.ts) | 演示工具、资源和提示的 TypeScript 客户端 |
| **Python** | [`client_example_python.py`](../../../../03-GettingStarted/02-client/client_example_python.py) | 异步 Python 客户端，沿用分页游标列出所有可用工具 |
| **Rust** | [`solution/rust/README.md`](./solution/rust/README.md) | 当前的 Rust 客户端，使用 Tokio 执行异步操作 |

**替代方案:** 已删除重复的 Rust 列表，因为它使用了
旧版生命周期以及不存在的同级服务器路径。请使用可运行的
[Rust 解决方案](./solution/rust/README.md)，它会选择现代发现方式。
请参阅 [2026-07-28 更新日志](https://modelcontextprotocol.io/specification/2026-07-28/changelog)
了解已移除的握手流程。

### 开始使用完整示例

1. <strong>选择你偏好的语言</strong> （见上表）
2. <strong>查看完整示例文件</strong> 以了解完整实现
3. <strong>运行示例</strong> 使用 [`complete_examples.md`](./complete_examples.md)
   或 Rust 解决方案指南
4. <strong>修改并扩展</strong> 示例，以满足你的特定使用场景

有关运行和自定义这些示例的详细文档，请参阅： **[📖 完整示例文档](./complete_examples.md)**

### 💡 解决方案与完整示例

| <strong>解决方案文件夹</strong> | <strong>完整示例</strong> |
|--------------------|--------------------- |
| 包含构建文件的完整项目结构 | 单文件实现 |
| 依赖项齐全，可直接运行 | 重点突出的代码示例 |
| 特定语言的项目 | 教育参考资料 |
| 特定语言的工具 | 跨语言比较 |

两种方式都很有价值——使用 <strong>解决方案文件夹</strong> 来获取完整项目，使用 <strong>完整示例</strong> 进行学习和参考。

## 要点回顾

本章关于客户端的要点如下：

- 可用于发现和调用服务器上的功能。
- 可以在自身启动时启动服务器 (就像本章中那样) 但客户端也可以连接到正在运行的服务器。
- 这是测试服务器功能的好方法，还可以与 Inspector 等替代方案进行比较，正如上一章所述。

## 检查你的理解

为什么要先列出工具再调用工具？列表会告知客户端有哪些工具
可用，以及每个工具需要什么输入。

## 其他资源

- [在 MCP 中构建客户端](https://modelcontextprotocol.io/quickstart/client)

## 示例

- [Java 计算器](../samples/java/calculator/README.md)
- [.NET 计算器](../../../../03-GettingStarted/samples/csharp)
- [JavaScript 计算器](../samples/javascript/README.md)
- [TypeScript 计算器](../samples/typescript/README.md)
- [Python 计算器](../../../../03-GettingStarted/samples/python)
- [Rust 计算器](../../../../03-GettingStarted/samples/rust)

## 接下来

- 下一步： [使用 LLM 创建客户端](../03-llm-client/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免责声明**：
本文件由 AI 翻译服务 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻译完成。尽管我们力求准确，但请注意，自动翻译可能包含错误或不准确之处。原始语言版文件应视为权威来源。对于重要信息，建议使用专业人工翻译。我们对因使用本翻译而产生的任何误解或误释不承担责任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->