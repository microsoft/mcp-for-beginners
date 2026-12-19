# 创建使用 LLM 的客户端

本课面向 [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**级别:** 初级。 **预计时长:** 45–90 分钟，不包括设置
和服务配置。 **先决条件:** [创建客户端](../02-client/README.md).
有些示例需要外部模型服务和凭据。

**学习路线:** [上一步：创建客户端](../02-client/README.md) |
[下一步：VS Code](../04-vscode/README.md).

> [!NOTE]
> Java 客户端示例通过 Streamable HTTP 连接，使用
> `http://127.0.0.1:8080/mcp`。Java 计算器服务器通过现代发现机制协商 MCP
> `2026-07-28` ，不提供旧版回退机制。

到目前为止，你已经创建了一个服务器和一个可直接调用它的客户端。在本
课中，你将向客户端添加一个大型语言模型 (LLM) 。该模型可以
解读自然语言请求并建议调用 MCP 工具；随后客户端
将该工具调用发送给服务器。在允许执行有副作用的操作之前，请先审核工具调用。Python、TypeScript、.NET、Java 和 Rust
解决方案会请求批准。本练习中仅使用可信且无破坏性的工具。
下面的教学代码片段并非都包含这些批准检查；请使用
链接的完整解决方案，而不要直接复制未经保护的代码片段。
提示、工具定义，以及某些示例中的工具结果，都会发送给模型提供商。
请勿使用敏感数据，并查看其条款和费用。
请勿使用敏感数据，并查看其条款和费用。

## 概述

了解客户端如何向模型提供服务器工具，以及如何处理模型建议的
工具调用。

## 学习目标

完成本课后，你将能够：

- 创建使用 LLM 的客户端。
- 使用 LLM 与 MCP 服务器无缝交互。
- 改善客户端的最终用户体验。

## 方法

客户端将按以下方式与服务器交互：

1. 连接服务器并列出其工具及输入架构。
1. 将用户请求和工具定义发送给模型。
1. 如果模型建议调用工具，则将该调用发送给服务器。
1. 检查服务器返回的结果。

## 练习：创建使用 LLM 的客户端

在本练习中，我们将学习如何向客户端添加 LLM。
选择一种语言，并按照其链接的解决方案指南了解依赖项、
命令、预期行为和故障排除。代码片段用于演示
每个步骤；它们并非都是可独立运行的程序。

### 配置模型提供商

TypeScript、.NET 和 Rust 示例使用 Microsoft Foundry。
[Python 示例](./solution/python/README.md) 使用兼容 OpenAI 的
提供商，下面的 Java 示例使用 MiniMax。仅配置
所选语言所需的提供商。

对于 TypeScript、.NET 或 Rust，请创建 Microsoft Foundry 资源，
部署一个处于活动状态的模型，例如 `gpt-5.1`，并设置以下环境变量：

```bash
export AZURE_OPENAI_ENDPOINT="https://<resource-name>.openai.azure.com"
export AZURE_OPENAI_API_KEY="<api-key>"
export AZURE_OPENAI_DEPLOYMENT="gpt-5.1"
```

在 API 调用中使用部署名称。它可能与底层模型名称
不同。选择模型前，请查看
[Microsoft Foundry 模型停用计划](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule)
。

GitHub Models 已于 2026 年 7 月 30 日停用。

### -1- 连接到服务器

首先创建客户端：

#### TypeScript

请使用 [可运行的 TypeScript 解决方案](solution/typescript/README.md) ，运行环境为 Node.js 26.14.0。它使用 `@modelcontextprotocol/client@2.4.0` 并固定为现代发现机制：

```typescript
import { Client } from "@modelcontextprotocol/client";
import { StdioClientTransport } from "@modelcontextprotocol/client/stdio";

const client = new Client({ name: "example-client", version: "1.0.0" }, {
  versionNegotiation: { mode: { pin: "2026-07-28" } },
});
await client.connect(new StdioClientTransport({ command: process.execPath, args: ["build/index.js"] }));
```

#### Python

请使用 [Python 解决方案指南](./solution/python/README.md) 来安装
依赖项、配置提供商并运行完整客户端。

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

在前面的代码中，我们：

- 导入了 MCP 所需的库
- 创建了客户端

#### .NET

请使用 [.NET 解决方案指南](./solution/dotnet/README.md) 来构建
服务器和客户端，然后运行示例。

```csharp
using ModelContextProtocol.Client;
using ModelContextProtocol.Protocol;
using OpenAI;
using OpenAI.Chat;
using System.ClientModel;
using System.Text.Json;

var endpoint = Environment.GetEnvironmentVariable("AZURE_OPENAI_ENDPOINT");
var apiKey = Environment.GetEnvironmentVariable("AZURE_OPENAI_API_KEY");
var deployment = Environment.GetEnvironmentVariable("AZURE_OPENAI_DEPLOYMENT") ?? "gpt-5.1";
if (string.IsNullOrWhiteSpace(endpoint) || string.IsNullOrWhiteSpace(apiKey))
{
    Console.WriteLine("Please set AZURE_OPENAI_ENDPOINT and AZURE_OPENAI_API_KEY.");
    return;
}

var client = new ChatClient(
    model: deployment,
    credential: new ApiKeyCredential(apiKey),
    options: new OpenAIClientOptions
    {
        Endpoint = new Uri($"{endpoint.TrimEnd('/')}/openai/v1/")
    });

var clientTransport = new StdioClientTransport(new()
{
    Name = "Demo Server",
    Command = Environment.GetEnvironmentVariable("DOTNET_HOST_PATH") ?? "dotnet",
    Arguments = [Path.GetFullPath(Path.Combine(AppContext.BaseDirectory,
        "../../../../../../02-client/solution/server/bin/Debug/net10.0/server.dll"))],
    InheritEnvironmentVariables = false,
    EnvironmentVariables = new Dictionary<string, string?>
    {
        ["DOTNET_ROOT"] = Environment.GetEnvironmentVariable("DOTNET_ROOT")
    },
});

await using var mcpClient = await McpClient.CreateAsync(clientTransport,
    new McpClientOptions { ProtocolVersion = "2026-07-28" });
```

#### Java

按照
[Java 解决方案指南](./solution/java/README.md).

中的说明启动计算器服务器。首先，你需要将 LangChain4j 依赖项添加到 `pom.xml` 文件中。添加以下依赖项以启用 MCP 集成和兼容 OpenAI 的 MiniMax API：

```xml
<properties>
    <java.version>25</java.version>
    <langchain4j.version>1.24.1</langchain4j.version>
</properties>

<!-- The LangChain4j BOM pins every LangChain4j module to the matching release -->
<dependencyManagement>
    <dependencies>
        <dependency>
            <groupId>dev.langchain4j</groupId>
            <artifactId>langchain4j-bom</artifactId>
            <version>${langchain4j.version}</version>
            <type>pom</type>
            <scope>import</scope>
        </dependency>
    </dependencies>
</dependencyManagement>

<dependencies>
    <!-- LangChain4j MCP Integration (the BOM selects the matching version) -->
    <dependency>
        <groupId>dev.langchain4j</groupId>
        <artifactId>langchain4j-mcp</artifactId>
    </dependency>

    <!-- OpenAI Official API Client (the BOM selects the matching version) -->
    <dependency>
        <groupId>dev.langchain4j</groupId>
        <artifactId>langchain4j-open-ai-official</artifactId>
    </dependency>

    <!-- Spring Boot Starter (optional, for production apps) -->
    <dependency>
        <groupId>org.springframework.boot</groupId>
        <artifactId>spring-boot-starter-actuator</artifactId>
    </dependency>
</dependencies>
```

设置你的 MiniMax API 密钥；也可以选择设置端点和模型。
默认模型为 `MiniMax-M3.1-Flash`；其他 `MiniMax-M3` 当前模型请使用
。显式指定的旧版或自定义 `MINIMAX_MODEL_ID` 值会原样传递；是否可用取决于你的端点。如果未设置
，则 `OPENAI_BASE_URL`
支持 `MINIMAX_REGION` 和 `global_en` 。 `cn_zh`.

```bash
export OPENAI_API_KEY=your_minimax_api_key_here
export OPENAI_BASE_URL=https://api.minimax.io/v1
export MINIMAX_MODEL_ID=MiniMax-M3.1-Flash
```

如果要改为按区域选择端点，请省略 `OPENAI_BASE_URL`:

```bash
unset OPENAI_BASE_URL
export MINIMAX_REGION=cn_zh
```

然后创建 Java 客户端类：

```java
import dev.langchain4j.mcp.McpToolProvider;
import dev.langchain4j.mcp.client.DefaultMcpClient;
import dev.langchain4j.mcp.client.McpClient;
import dev.langchain4j.mcp.client.transport.McpTransport;
import dev.langchain4j.mcp.client.transport.http.StreamableHttpMcpTransport;
import dev.langchain4j.model.chat.ChatModel;
import dev.langchain4j.model.openaiofficial.OpenAiOfficialChatModel;
import dev.langchain4j.service.AiServices;
import dev.langchain4j.service.tool.ToolProvider;

import java.time.Duration;
import java.util.List;
import java.util.Map;
import java.util.TreeSet;

public class LangChain4jClient {

    private static final String DEFAULT_BASE_URL = "https://api.minimax.io/v1";
    private static final String DEFAULT_MODEL_ID = "MiniMax-M3.1-Flash";
    private static final Map<String, String> REGIONAL_BASE_URLS = Map.of(
            "global_en", "https://api.minimax.io/v1",
            "cn_zh", "https://api.minimaxi.com/v1");

    public static void main(String[] args) throws Exception {
        ChatModel model = OpenAiOfficialChatModel.builder()
                .baseUrl(resolveBaseUrl())
                .apiKey(requireEnv("OPENAI_API_KEY"))
                .timeout(Duration.ofSeconds(60))
                .modelName(resolveModelName())
                .build();

        // Create MCP transport for connecting to server
        McpTransport transport = StreamableHttpMcpTransport.builder()
                .url("http://127.0.0.1:8080/mcp")
                .timeout(Duration.ofSeconds(60))
                .build();

        // Create MCP client
        McpClient mcpClient = new DefaultMcpClient.Builder()
                .protocolVersion("2026-07-28")
                .subscribeToToolListChanges(false)
                .transport(transport)
                .build();
    }

    private static String resolveBaseUrl() {
        String baseUrl = System.getenv("OPENAI_BASE_URL");
        if (baseUrl != null && !baseUrl.isBlank()) {
            return baseUrl;
        }

        String region = System.getenv("MINIMAX_REGION");
        if (region == null || region.isBlank()) {
            return DEFAULT_BASE_URL;
        }

        String regionalBaseUrl = REGIONAL_BASE_URLS.get(region);
        if (regionalBaseUrl == null) {
            throw new IllegalArgumentException("Unsupported MINIMAX_REGION value: " + region
                    + ". Supported values: " + new TreeSet<>(REGIONAL_BASE_URLS.keySet()));
        }
        return regionalBaseUrl;
    }

    private static String resolveModelName() {
        String modelId = System.getenv("MINIMAX_MODEL_ID");
        if (modelId == null || modelId.isBlank()) {
            return DEFAULT_MODEL_ID;
        }
        // Preserve explicit legacy and custom model IDs.
        return modelId;
    }

    private static String requireEnv(String name) {
        String value = System.getenv(name);
        if (value == null || value.isBlank()) {
            throw new IllegalStateException(name + " environment variable is not set");
        }
        return value;
    }
}
```

在前面的代码中，我们：

- **添加了 LangChain4j 依赖项**: 这是 MCP 集成和兼容 OpenAI 的 MiniMax API 所必需的
- **导入了 LangChain4j 库**: 用于 MCP 集成和 OpenAI 聊天模型功能
- **创建了一个 `ChatModel`**: 配置为使用 MiniMax，以及你的 MiniMax API 密钥、端点和受支持的模型 ID
- **设置了 HTTP 传输**: 通过 Streamable HTTP 连接到 MCP 服务器 `http://127.0.0.1:8080/mcp` 。
- **创建了 MCP 客户端**: 用于处理与服务器的通信
- **使用了 LangChain4j 内置的 MCP 支持**: 从而简化 LLM 与 MCP 服务器之间的集成

#### Rust

仓库中提供的 [Rust 解决方案](./solution/rust/README.md) 会启动
[first-server Rust 示例](../01-first-server/solution/rust/README.md) 作为
子进程。其项目已包含以下依赖项：

```toml
[dependencies]
async-openai = { version = "0.29.0", features = ["byot"] }
rmcp = { version = "3.12.1", features = ["client", "transport-child-process"] }
serde_json = "1.0.141"
tokio = { version = "1.46.1", features = ["rt-multi-thread"] }
```

> [!NOTE]
> 虽然没有官方的 Rust OpenAI 库，但 `async-openai` crate 是一个 [由社区维护的库](https://docs.rs/async-openai/latest/async_openai/) ，并且得到了广泛使用。

打开 `src/main.rs` 文件，并将其内容替换为以下代码：

```rust
use async_openai::{Client, config::OpenAIConfig};
use rmcp::{
    RmcpError,
    model::{CallToolRequestParams, ClientConfig, ListToolsResult, ProtocolVersion},
    service::{ClientLifecycleMode, ClientServiceExt, RoleClient, RunningService},
    transport::{ConfigureCommandExt, TokioChildProcess},
};
use serde_json::{Value, json};
use std::error::Error;
use tokio::process::Command;

#[tokio::main]
async fn main() -> Result<(), Box<dyn Error>> {
    // Initial message
    let mut messages = vec![json!({"role": "user", "content": "What is the sum of 3 and 2?"})];

    // Setup OpenAI client
    let endpoint = std::env::var("AZURE_OPENAI_ENDPOINT")?;
    let api_key = std::env::var("AZURE_OPENAI_API_KEY")?;
    let openai_client = Client::with_config(
        OpenAIConfig::new()
            .with_api_base(format!("{}/openai/v1", endpoint.trim_end_matches('/')))
            .with_api_key(api_key),
    );

    // Setup MCP client (point to 01-first-server/solution/rust)
    let server_dir = std::path::Path::new(env!("CARGO_MANIFEST_DIR"))
        .parent() // solution
        .and_then(|p| p.parent()) // 03-llm-client
        .and_then(|p| p.parent()) // 03-GettingStarted
        .map(|p| p.join("01-first-server/solution/rust"))
        .expect("Failed to resolve server directory path");

    let mcp_client = ClientConfig::default()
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

    // TODO: Get MCP tool listing 

    // TODO: LLM conversation with tool calls

    Ok(())
}
```

这段代码设置了一个 Rust 应用程序，该程序连接到 MCP 服务器和
Microsoft Foundry 模型部署，以进行 LLM 交互。

> [!IMPORTANT]
> 设置 `AZURE_OPENAI_ENDPOINT`, `AZURE_OPENAI_API_KEY`、
> `AZURE_OPENAI_DEPLOYMENT` ，然后再运行应用程序。

很好，接下来我们来列出服务器的功能。

### -2- 列出服务器功能

现在我们将连接到服务器并请求其功能：

#### TypeScript

获取完整的工具架构。不要只将工具的 `properties` 发送给模型：

```typescript
const toolsResult = await client.listTools();
const tools = toolsResult.tools.map(tool => ({
  type: "function" as const,
  function: { name: tool.name, description: tool.description, parameters: tool.inputSchema },
}));
```

#### Python

```python
resources = await client.list_resources()
print([str(resource.uri) for resource in resources.resources])
tools = await client.list_tools()
for tool in tools.tools:
    print(tool.name, tool.input_schema)
```

我们添加了以下内容：

- 列出了资源和工具并打印出来。对于工具，我们还会列出 `input_schema` (工具的 `inputSchema` （MCP 协议中的内容），) 稍后会用到它。

#### .NET

```csharp
async Task<List<ChatTool>> GetMcpTools()
{
    Console.WriteLine("Listing tools");
    var tools = await mcpClient.ListToolsAsync();

    List<ChatTool> toolDefinitions = [];

    foreach (var tool in tools)
    {
        Console.WriteLine($"Connected to server with tools: {tool.Name}");
        Console.WriteLine($"Tool description: {tool.Description}");
        Console.WriteLine($"Tool parameters: {tool.JsonSchema}");

        // TODO: convert tool definition from MCP tool to LLm tool     
    }

    return toolDefinitions;
}
```

在前面的代码中，我们：

- 列出了 MCP 服务器上可用的工具
- 对于每个工具，列出其名称、描述和架构。稍后我们将使用架构来调用工具。

#### Java

此教学代码片段不会请求批准。
[Java 解决方案](./solution/java/README.md) 会封装提供商，以便在执行模型建议的工具前要求
批准。

```java
// Create a tool provider that automatically discovers MCP tools
ToolProvider toolProvider = McpToolProvider.builder()
        .mcpClients(List.of(mcpClient))
        .build();

// The MCP tool provider automatically handles:
// - Listing available tools from the MCP server
// - Converting MCP tool schemas to LangChain4j format
// - Managing tool execution and responses
```

在前面的代码中，我们：

- 创建了一个 `McpToolProvider` ，它会自动发现并注册 MCP 服务器中的所有工具
- 工具提供程序会在内部处理 MCP 工具架构与 LangChain4j 工具格式之间的转换
- 这种方法抽象掉了手动列出工具和进行转换的过程

#### Rust

使用 `list_tools` 方法从 MCP 服务器获取工具。在你的 `main` 函数中，设置 MCP 客户端后，添加以下代码：

```rust
// Get MCP tool listing 
let tools = mcp_client.list_tools(Default::default()).await?;
```

### -3- 将服务器功能转换为 LLM 工具

列出服务器功能后，下一步是将其转换为 LLM 能理解的格式。完成后，我们就可以将这些功能作为工具提供给 LLM。

#### TypeScript

将完整的 MCP `inputSchema` 作为模型函数的 `parameters`。保留 `type`, `properties`, `required`以及任何嵌套约束：

```typescript
import type { Tool } from "@modelcontextprotocol/client";

function openAiToolAdapter(tool: Tool) {
  return {
    type: "function" as const,
    function: { name: tool.name, description: tool.description, parameters: tool.inputSchema },
  };
}
```

#### Python

1. 首先，创建以下转换器函数

    ```python
    def convert_to_llm_tool(tool):
        return {
            "type": "function",
            "function": {
                "name": tool.name,
                "description": tool.description or tool.name,
                "parameters": tool.input_schema,
            },
        }
    ```

    在上面的函数中， `convert_to_llm_tools` 我们会将 MCP 工具响应转换为 LLM 能理解的格式。

2. 接下来，像这样更新客户端代码以使用此函数：

    ```python
    functions = [convert_to_llm_tool(tool) for tool in tools.tools]
    ```

    这里，我们添加了对 `convert_to_llm_tool` 的调用，以便将 MCP 工具响应转换为稍后可提供给 LLM 的内容。

#### .NET

1. 我们来添加代码，将 MCP 工具响应转换为 LLM 能理解的内容

```csharp
ChatTool ConvertFrom(string name, string description, JsonElement jsonElement)
{ 
    return ChatTool.CreateFunctionTool(
        functionName: name,
        functionDescription: description,
        functionParameters: BinaryData.FromString(jsonElement.GetRawText()));
}
```

在前面的代码中，我们：

- 创建了一个函数 `ConvertFrom` ，它接收名称、描述和输入架构。
- 创建了一个 OpenAI `ChatTool` ，它根据 MCP 工具的 JSON 架构生成。

2. 接下来看看如何更新一些现有代码来利用上面的函数：

    ```csharp
    async Task<List<ChatTool>> GetMcpTools()
    {
        Console.WriteLine("Listing tools");
        var tools = await mcpClient.ListToolsAsync();

        List<ChatTool> toolDefinitions = [];

        foreach (var tool in tools)
        {
            Console.WriteLine($"Connected to server with tools: {tool.Name}");
            Console.WriteLine($"Tool description: {tool.Description}");
            Console.WriteLine($"Tool parameters: {tool.JsonSchema}");

            var def = ConvertFrom(tool.Name, tool.Description, tool.JsonSchema);
            Console.WriteLine($"Tool definition: {def}");
            toolDefinitions.Add(def);
        }

        return toolDefinitions;
    }
    ```

在前面的代码中，我们：

- 更新函数，将 MCP 工具响应转换为 LLM 工具。下面重点说明新增的代码：

   ```csharp
   var def = ConvertFrom(tool.Name, tool.Description, tool.JsonSchema);
   Console.WriteLine($"Tool definition: {def}");
   toolDefinitions.Add(def);
   ```

传递完整的 `Tool.JsonSchema` 给 `ConvertFrom`，包括 `type`, `properties`和 `required`。仅传递 `properties` 会丢失验证约束。本地模型测试样例会验证此完整架构。

#### Java

```java
// Create a Bot interface for natural language interaction
public interface Bot {
    String chat(String prompt);
}

// Configure the AI service with LLM and MCP tools
Bot bot = AiServices.builder(Bot.class)
        .chatModel(model)
        .toolProvider(toolProvider)
        .build();
```

在前面的代码中，我们：

- 定义了一个简单的 `Bot` 接口，用于自然语言交互
- 使用了 LangChain4j 的 `AiServices` ，以便自动将 LLM 与 MCP 工具提供程序绑定
- 该框架会在后台自动处理工具架构转换和函数调用
- 这种方法无需手动转换工具——LangChain4j 会处理将 MCP 工具转换为兼容 LLM 格式的所有复杂工作

#### Rust

为了将 MCP 工具响应转换为 LLM 能理解的格式，我们将添加一个辅助函数来格式化工具列表。将以下代码添加到你的 `main.rs` 文件中，放在 `main` 函数下方。发起 LLM 请求时会调用此函数：

```rust
fn format_tools(tools: &ListToolsResult) -> Result<Vec<Value>, Box<dyn Error>> {
    let tools_json = serde_json::to_value(tools)?;
    let tools_array = tools_json["tools"]
        .as_array()
        .ok_or("Missing MCP tools list")?;

    let formatted_tools = tools_array
        .iter()
        .map(|tool| {
            json!({
                "type": "function",
                "function": {
                    "name": tool["name"],
                    "description": tool["description"],
                    "parameters": tool["inputSchema"]
                }
            })
        })
        .collect();

    Ok(formatted_tools)
}
```

很好，我们已经准备好处理用户请求了，接下来就来完成这部分。

### -4- 处理用户提示请求

在这部分代码中，我们将处理用户请求。

#### TypeScript

请参阅 [TypeScript 解决方案](./solution/typescript/README.md) ，它会验证模型提供的参数并请求
批准。下面的教学代码片段会自动调用工具；请勿将它用于有副作用的工具。运行
，以使用本地模型测试样例；实时 Azure OpenAI 调用需要
`npm test` 凭据，该测试不包含这些调用。
凭据，该测试不包含这些调用。

```typescript
import { Client, type Tool } from "@modelcontextprotocol/client";
import { StdioClientTransport } from "@modelcontextprotocol/client/stdio";
import type { Transport } from "@modelcontextprotocol/client";
import OpenAI from "openai";
import { z } from "zod"; // Import zod for schema validation

class MyClient {
    private openai: OpenAI;
    private client: Client;
    constructor(){
      const endpoint = process.env.AZURE_OPENAI_ENDPOINT;
      const apiKey = process.env.AZURE_OPENAI_API_KEY;
      if (!endpoint || !apiKey) {
        throw new Error("AZURE_OPENAI_ENDPOINT and AZURE_OPENAI_API_KEY are required");
      }

        this.openai = new OpenAI({
        baseURL: `${endpoint.replace(/\/$/, "")}/openai/v1/`,
        apiKey,
        });



        this.client = new Client(
            {
                name: "example-client",
                version: "1.0.0"
            },
            {
              capabilities: {},
              versionNegotiation: { mode: { pin: "2026-07-28" } }
            }
            );    
    }

    async connectToServer(transport: Transport) {
        await this.client.connect(transport);
        console.error("MCPClient started on stdin/stdout");
        try {
          await this.run();
        } finally {
          // Close the connection so the process can exit
          await this.client.close();
        }
    }

    openAiToolAdapter(tool: Tool) {
          return {
            type: "function" as const, // Explicitly set type to "function"
            function: {
              name: tool.name,
              description: tool.description,
              parameters: tool.inputSchema,
            },
          };
    }

    async callTools(
        tool_calls: OpenAI.Chat.Completions.ChatCompletionMessageToolCall[]
      ) {
        for (const tool_call of tool_calls) {
          if (tool_call.type !== "function") {
            throw new Error(`Unsupported tool call type: ${tool_call.type}`);
          }
          const toolName = tool_call.function.name;
          const args = tool_call.function.arguments;

          console.log(`Calling tool ${toolName} with args ${JSON.stringify(args)}`);


          // 2. Call the server's tool 
          const toolResult = await this.client.callTool({
            name: toolName,
            arguments: z.record(z.string(), z.unknown()).parse(JSON.parse(args)),
          });

          console.log("Tool result: ", toolResult);

          // 3. Do something with the result
          // TODO  

         }
    }

    async run() {
        console.log("Asking server for available tools");
        const toolsResult = await this.client.listTools();
        const tools = toolsResult.tools.map((tool) => {
            return this.openAiToolAdapter({
              name: tool.name,
              description: tool.description,
              inputSchema: tool.inputSchema,
            });
        });

        const messages: OpenAI.Chat.Completions.ChatCompletionMessageParam[] = [
            {
                role: "user",
                content: "What is the sum of 2 and 3?",
            },
        ];

        console.log("Querying LLM: ", messages[0].content);
        let response = this.openai.chat.completions.create({
          model: process.env.AZURE_OPENAI_DEPLOYMENT ?? "gpt-5.1",
          max_completion_tokens: 1000,
            messages,
            tools: tools,
        });    

        // 1. Go through the LLM response, for each choice, check if it has tool calls
        for (const choice of (await response).choices) {
          const message = choice.message;
          if (message.tool_calls) {
              console.log("Making tool call")
              await this.callTools(message.tool_calls);
          }
        }
    }

}

let client = new MyClient();
 const transport = new StdioClientTransport({
            command: "node",
            args: ["./build/index.js"]
        });

await client.connectToServer(transport);
```

#### Python

1. 我们来添加调用 LLM 所需的一些导入项

    ```python
    import json
    import os
    from openai import AsyncOpenAI
    ```

2. 接下来，添加调用 LLM 的函数。此教学代码片段会
    自动执行调用；而
    [Python 解决方案](./solution/python/README.md) 会要求先批准。
    此示例使用
    处于活动状态的 `gpt-5.1` 模型。选择模型时，请查看
    [Microsoft Foundry 模型停用计划](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule)
    ，以便为应用程序选择模型。

    ```python
    async def answer(client: Client, provider: AsyncOpenAI, model: str, prompt: str) -> str:
        """Return tool results to the model before requesting its final answer."""
        tools = (await client.list_tools()).tools
        definitions = [
            {"type": "function", "function": {
                "name": tool.name,
                "description": tool.description or tool.name,
                "parameters": tool.input_schema,
            }}
            for tool in tools
        ]
        allowed = {tool.name for tool in tools}
        messages = [{"role": "user", "content": prompt}]
        response = await provider.chat.completions.create(model=model, messages=messages, tools=definitions)
        message = response.choices[0].message
        messages.append(message.model_dump(exclude_none=True))
        for call in message.tool_calls or []:
            if call.type != "function" or call.function.name not in allowed:
                raise ValueError("Provider requested an unadvertised tool")
            arguments = json.loads(call.function.arguments)
            if not isinstance(arguments, dict):
                raise ValueError("Tool arguments must be a JSON object")
            result = await client.call_tool(call.function.name, arguments)
            messages.append({
                "role": "tool",
                "tool_call_id": call.id,
                "content": result.model_dump_json(by_alias=True, exclude_none=True),
            })
        if message.tool_calls:
            response = await provider.chat.completions.create(model=model, messages=messages)
            message = response.choices[0].message
        if not message.content:
            raise RuntimeError("The provider returned no final answer")
        return message.content
    ```

    在前面的代码中，我们：

    - Passed our functions, that we found on the MCP server and converted, to the LLM.
    - Then we called the LLM with said functions.
    - Then, we're inspecting the result to see what functions we should call, if any.
    - Finally, we pass an array of functions to call.

3. 最后一步，更新主代码：

    ```python
    # Inside the connected Client block; configure these values in .env.
    async with AsyncOpenAI(
        base_url=os.environ["OPENAI_BASE_URL"], api_key=os.environ["OPENAI_API_KEY"],
    ) as provider:
        print(await answer(client, provider, os.environ["OPENAI_MODEL"], "Add 2 to 20"))
    ```

    就这样，最后一步。在上面的代码中，我们：

    - Calling an MCP tool via `call_tool` using a function that the LLM thought we should call based on our prompt.
    - Printing the result of the tool call to the MCP Server.

#### .NET

以下教学片段会在未经批准的情况下执行建议的工具。
使用 [.NET 解决方案](./solution/dotnet/README.md) 来审核并批准
执行前的工具名称和参数。

1. 我们来看一些用于发起 LLM 提示请求的代码：

    ```csharp
    var tools = await GetMcpTools();

    for (int i = 0; i < tools.Count; i++)
    {
        var tool = tools[i];
        Console.WriteLine($"MCP Tools def: {i}: {tool}");
    }

    // 0. Define the chat history and the user message
    var userMessage = "add 2 and 4";

    chatHistory.Add(new UserChatMessage(userMessage));


    // 2. Define options, including the tools
    var options = new ChatCompletionOptions
    {
        Tools = { tools[0] }
    };

    // 3. Call the model  

    ChatCompletion response = await client.CompleteChatAsync(chatHistory, options);
    var content = response.Content.FirstOrDefault()?.Text;

    ```

    在前面的代码中，我们：

    - Fetched tools from the MCP server, `var tools = await GetMcpTools()`.
    - Defined a user prompt `userMessage`.
    - Constructor an options object specifying model and tools.
    - Made a request towards the LLM.

2. 最后一步，看看 LLM 是否认为我们应该调用某个函数：

    ```csharp
    // 4. Check if the response contains a function call
    for (int i = 0; i < response.ToolCalls.Count; i++)
    {
        var call = response.ToolCalls[i];
        Console.WriteLine($"Tool call {i}: {call.FunctionName} with arguments {call.FunctionArguments}");
        //Tool call 0: add with arguments {"a":2,"b":4}

        var dict = JsonSerializer.Deserialize<Dictionary<string, object>>(call.FunctionArguments);
        var result = await mcpClient.CallToolAsync(
            call.FunctionName,
            dict!,
            cancellationToken: CancellationToken.None
        );

        var textBlock = result.Content.OfType<TextContentBlock>().FirstOrDefault();
        if (textBlock != null)
        {
            Console.WriteLine(textBlock.Text);
        }

    }
    ```

    在前面的代码中，我们：

    - Looped through a list of function calls.
    - For each tool call, parse out name and arguments and call the tool on the MCP server using the MCP client. Finally we print the results.

完整代码如下：

```csharp
using ModelContextProtocol.Client;
using ModelContextProtocol.Protocol;
using OpenAI;
using OpenAI.Chat;
using System.ClientModel;
using System.Text.Json;

var endpoint = Environment.GetEnvironmentVariable("AZURE_OPENAI_ENDPOINT");
var apiKey = Environment.GetEnvironmentVariable("AZURE_OPENAI_API_KEY");
var deployment = Environment.GetEnvironmentVariable("AZURE_OPENAI_DEPLOYMENT") ?? "gpt-5.1";
if (string.IsNullOrWhiteSpace(endpoint) || string.IsNullOrWhiteSpace(apiKey))
{
    Console.WriteLine("Please set AZURE_OPENAI_ENDPOINT and AZURE_OPENAI_API_KEY.");
    return;
}

var client = new ChatClient(
    model: deployment,
    credential: new ApiKeyCredential(apiKey),
    options: new OpenAIClientOptions
    {
        Endpoint = new Uri($"{endpoint.TrimEnd('/')}/openai/v1/")
    });
var chatHistory = new List<ChatMessage>
{
    new SystemChatMessage("You are a helpful assistant that knows about AI")
};

var clientTransport = new StdioClientTransport(new()
{
    Name = "Demo Server",
    Command = Environment.GetEnvironmentVariable("DOTNET_HOST_PATH") ?? "dotnet",
    Arguments = [Path.GetFullPath(Path.Combine(AppContext.BaseDirectory,
        "../../../../../../02-client/solution/server/bin/Debug/net10.0/server.dll"))],
    InheritEnvironmentVariables = false,
    EnvironmentVariables = new Dictionary<string, string?>
    {
        ["DOTNET_ROOT"] = Environment.GetEnvironmentVariable("DOTNET_ROOT")
    },
});

Console.WriteLine("Setting up stdio transport");

await using var mcpClient = await McpClient.CreateAsync(clientTransport,
    new McpClientOptions { ProtocolVersion = "2026-07-28" });

ChatTool ConvertFrom(string name, string description, JsonElement jsonElement)
{ 
    return ChatTool.CreateFunctionTool(
        functionName: name,
        functionDescription: description,
        functionParameters: BinaryData.FromString(jsonElement.GetRawText()));
}

async Task<List<ChatTool>> GetMcpTools()
{
    Console.WriteLine("Listing tools");
    var tools = await mcpClient.ListToolsAsync();

    List<ChatTool> toolDefinitions = [];

    foreach (var tool in tools)
    {
        Console.WriteLine($"Connected to server with tools: {tool.Name}");
        Console.WriteLine($"Tool description: {tool.Description}");
        Console.WriteLine($"Tool parameters: {tool.JsonSchema}");

        var def = ConvertFrom(tool.Name, tool.Description, tool.JsonSchema);
        Console.WriteLine($"Tool definition: {def}");
        toolDefinitions.Add(def);
    }

    return toolDefinitions;
}

// 1. List tools on mcp server

var tools = await GetMcpTools();
for (int i = 0; i < tools.Count; i++)
{
    var tool = tools[i];
    Console.WriteLine($"MCP Tools def: {i}: {tool}");
}

// 2. Define the chat history and the user message
var userMessage = "add 2 and 4";

chatHistory.Add(new UserChatMessage(userMessage));

// 3. Define options, including the tools
var options = new ChatCompletionOptions
{
    Tools = { tools[0] }
};

// 4. Call the model  

ChatCompletion response = await client.CompleteChatAsync(chatHistory, options);
var content = response.Content.FirstOrDefault()?.Text;

// 5. Check if the response contains a function call
for (int i = 0; i < response.ToolCalls.Count; i++)
{
    var call = response.ToolCalls[i];
    Console.WriteLine($"Tool call {i}: {call.FunctionName} with arguments {call.FunctionArguments}");
    //Tool call 0: add with arguments {"a":2,"b":4}

    var dict = JsonSerializer.Deserialize<Dictionary<string, object>>(call.FunctionArguments);
    var result = await mcpClient.CallToolAsync(
        call.FunctionName,
        dict!,
        cancellationToken: CancellationToken.None
    );

    var textBlock = result.Content.OfType<TextContentBlock>().FirstOrDefault();
    if (textBlock != null)
    {
        Console.WriteLine(textBlock.Text);
    }

}

// 6. Print the generic response
Console.WriteLine($"Assistant response: {content}");
```

#### Java

```java
try {
    // Execute natural language requests that automatically use MCP tools
    String response = bot.chat("Calculate the sum of 24.5 and 17.3 using the calculator service");
    System.out.println(response);

    response = bot.chat("What's the square root of 144?");
    System.out.println(response);

    response = bot.chat("Show me the help for the calculator service");
    System.out.println(response);
} finally {
    mcpClient.close();
}
```

在前面的代码中，我们：

- 使用简单的自然语言提示与 MCP 服务器工具交互
- LangChain4j 框架会自动处理：
  - 需要时将用户提示转换为工具调用
  - 根据 LLM 的决定调用适当的 MCP 工具
  - 管理 LLM 与 MCP 服务器之间的对话流程
- 该 `bot.chat()` 方法会返回自然语言响应，其中可能包含 MCP 工具执行的结果
- 这种方式能为用户带来无缝体验，用户无需了解底层 MCP 实现

如需查看完整客户端（包括 `Bot` 接口），请参阅
[Java 解决方案指南](./solution/java/README.md).

#### Rust

大部分工作都在这里完成。我们将使用初始用户提示调用 LLM，然后处理响应，检查是否需要调用任何工具。如果需要，我们就调用这些工具，并继续与 LLM 对话，直到不再需要调用工具并获得最终响应。

以下教学片段会在未经批准的情况下执行建议的工具。
使用 [Rust 解决方案](./solution/rust/README.md) 来审核并批准
执行前的工具名称和参数。

我们将多次调用 LLM，因此先定义一个用于处理 LLM 调用的函数。将以下函数添加到你的 `main.rs` 文件中：

```rust
async fn call_llm(
    client: &Client<OpenAIConfig>,
    messages: &[Value],
    tools: &ListToolsResult,
) -> Result<Value, Box<dyn Error>> {
    let model = std::env::var("AZURE_OPENAI_DEPLOYMENT").unwrap_or_else(|_| "gpt-5.1".to_string());
    let response = client
        .chat()
        .create_byot(json!({
            "messages": messages,
            "model": model,
            "tools": format_tools(tools)?,
        }))
        .await?;
    Ok(response)
}
```

此函数接收 LLM 客户端、消息列表 (（包括用户提示）)、MCP 服务器提供的工具，并向 LLM 发送请求，然后返回响应。

LLM 的响应将包含一个 `choices`。我们需要处理结果，检查是否存在任何 `tool_calls` 。这能让我们知道 LLM 是否请求使用参数调用特定工具。将以下代码添加到你的 `main.rs` 文件底部，以定义一个处理 LLM 响应的函数：

```rust
async fn process_llm_response(
    llm_response: &Value,
    mcp_client: &RunningService<RoleClient, ClientConfig>,
    openai_client: &Client<OpenAIConfig>,
    mcp_tools: &ListToolsResult,
    messages: &mut Vec<Value>,
) -> Result<(), Box<dyn Error>> {
    let Some(message) = llm_response
        .get("choices")
        .and_then(|c| c.as_array())
        .and_then(|choices| choices.first())
        .and_then(|choice| choice.get("message"))
    else {
        return Err("Model response is missing choices[0].message".into());
    };

    // Print content if available
    if let Some(content) = message.get("content").and_then(|c| c.as_str()) {
        println!("🤖 {}", content);
    }

    // Handle tool calls
    if let Some(tool_calls) = message.get("tool_calls").and_then(|tc| tc.as_array()) {
        messages.push(message.clone()); // Add assistant message

        // Execute each tool call
        for tool_call in tool_calls {
            let (tool_id, name, args) = extract_tool_call_info(tool_call)?;
            println!("⚡ Calling tool: {}", name);

            let result =
                mcp_client
                    .call_tool(CallToolRequestParams::new(name).with_arguments(
                        serde_json::from_str::<serde_json::Map<String, Value>>(&args)?,
                    ))
                    .await?;

            // Add tool result to messages
            messages.push(json!({
                "role": "tool",
                "tool_call_id": tool_id,
                "content": serde_json::to_string_pretty(&result)?
            }));
        }

        // Continue conversation with tool results
        let response = call_llm(openai_client, messages, mcp_tools).await?;
        Box::pin(process_llm_response(
            &response,
            mcp_client,
            openai_client,
            mcp_tools,
            messages,
        ))
        .await?;
    }
    Ok(())
}
```

如果 `tool_calls` 存在，它会提取工具信息，使用工具请求调用 MCP 服务器，并将结果添加到对话消息中。然后继续与 LLM 对话，并使用助手响应和工具调用结果更新消息。

为了提取 LLM 返回的、用于 MCP 调用的工具调用信息，我们将添加另一个辅助函数来提取调用所需的所有内容。将以下代码添加到你的 `main.rs` 文件底部：

```rust
fn extract_tool_call_info(tool_call: &Value) -> Result<(String, String, String), Box<dyn Error>> {
    let tool_id = tool_call
        .get("id")
        .and_then(|id| id.as_str())
        .filter(|value| !value.is_empty())
        .ok_or("Missing tool call id")?
        .to_string();
    let function = tool_call.get("function").ok_or("Missing function")?;
    let name = function
        .get("name")
        .and_then(|n| n.as_str())
        .filter(|value| !value.is_empty())
        .ok_or("Missing tool name")?
        .to_string();
    let args = function
        .get("arguments")
        .and_then(|a| a.as_str())
        .ok_or("Missing tool arguments")?
        .to_string();
    Ok((tool_id, name, args))
}
```

准备好所有部分后，我们现在可以处理初始用户提示并调用 LLM。更新你的 `main` 函数以包含以下代码：

```rust
// LLM conversation with tool calls
let response = call_llm(&openai_client, &messages, &tools).await?;
process_llm_response(
    &response,
    &mcp_client,
    &openai_client,
    &tools,
    &mut messages,
)
.await?;
mcp_client.cancel().await?;
```

这将使用要求计算两个数字之和的初始用户提示查询 LLM，并处理响应以动态处理工具调用。

太棒了，你做到了!

## 练习

使用练习中的代码扩展服务器，添加更多工具。然后像练习中那样创建一个带有 LLM 的客户端，并使用不同的提示进行测试，确保服务器中的所有工具都能被动态调用。这种构建客户端的方式能为最终用户带来良好的体验：他们可以使用提示，而不是精确的客户端命令，并且无需知道有 MCP 服务器被调用。

## 解决方案

[解决方案](./solution/README.md)

## 要点

- 在客户端中添加 LLM，可以为用户提供更好的方式来与 MCP 服务器交互。
- 你需要将 MCP 服务器的响应转换为 LLM 能够理解的内容。

## 检查你的理解

模型会直接执行 MCP 工具吗？不会。客户端会接收
模型选择的工具并调用服务器。一些客户端会将结果返回给
模型；TypeScript 和 .NET 示例则会打印结果。

## 示例

- [Java 计算器](../samples/java/calculator/README.md)
- [.NET 计算器](../../../../03-GettingStarted/samples/csharp)
- [JavaScript 计算器](../samples/javascript/README.md)
- [TypeScript 计算器](../samples/typescript/README.md)
- [Python 计算器](../../../../03-GettingStarted/samples/python)
- [Rust 计算器](../../../../03-GettingStarted/samples/rust)

## 更多资源

## 接下来

- 下一步： [使用 Visual Studio Code 调用服务器](../04-vscode/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免责声明**：
本文件由 AI 翻译服务 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻译完成。尽管我们力求准确，但请注意，自动翻译可能包含错误或不准确之处。原始语言版文件应视为权威来源。对于重要信息，建议使用专业人工翻译。我们对因使用本翻译而产生的任何误解或误释不承担责任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->