# 使用 LLM 建立客戶端

本課程以 [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**程度:** 初級。 **預計時間:** 45–90 分鐘，不包括設定
及佈建服務。 **先修課程:** [建立客戶端](../02-client/README.md).
部分範例需要外部模型服務及憑證。

**學習路線:** [上一課：建立客戶端](../02-client/README.md) |
[下一課：VS Code](../04-vscode/README.md).

> [!NOTE]
> Java 客戶端範例透過 Streamable HTTP 連線，並使用
> `http://127.0.0.1:8080/mcp`。Java 計算機伺服器透過現代探索機制協商 MCP
> `2026-07-28` ，不設舊版後備方案。

到目前為止，你已建立伺服器及可直接呼叫該伺服器的客戶端。在本
課程中，你會在客戶端加入大型語言模型 (LLM) 。模型可以
解讀自然語言要求，並建議使用 MCP 工具；客戶端
接着會將該工具呼叫傳送至伺服器。允許會產生副作用的
操作前，請先檢視工具呼叫。Python、TypeScript、.NET、Java 及 Rust
方案都會要求核准。練習時只使用可信且不具破壞性的工具。
以下教學程式碼片段並非全部包含這些核准檢查；請使用
連結中的完整方案，而不要複製未設防的程式碼片段。
提示、工具定義，以及部分範例中的工具結果，都會傳送至
模型供應商。請勿使用敏感資料，並查閱其條款及費用。

## 概覽

了解客戶端如何將伺服器工具提供給模型，以及如何處理模型建議的
工具呼叫。

## 學習目標

完成本課程後，你將能夠：

- 使用 LLM 建立客戶端。
- 使用 LLM 與 MCP 伺服器無縫互動。
- 改善客戶端一側的終端使用者體驗。

## 方法

以下是客戶端與伺服器互動的方式：

1. 連線至伺服器，並列出其工具及輸入結構描述。
1. 將使用者要求及工具定義傳送至模型。
1. 如果模型建議呼叫工具，便將該呼叫傳送至伺服器。
1. 檢視伺服器傳回的結果。

## 練習：使用 LLM 建立客戶端

在本練習中，我們會學習如何在客戶端加入 LLM。
選擇一種語言，並按照其連結的方案指南安裝相依項目、執行
指令、預期行為及疑難排解。程式碼片段展示
每個步驟；它們並非全部都是可獨立執行的程式。

### 設定模型供應商

TypeScript、.NET 及 Rust 範例使用 Microsoft Foundry。
[Python 範例](./solution/python/README.md) 則使用與 OpenAI 相容的
供應商，而以下 Java 範例使用 MiniMax。只設定所選語言
所需的供應商。

如使用 TypeScript、.NET 或 Rust，請建立 Microsoft Foundry 資源，
部署一個啟用中的模型，例如 `gpt-5.1`，並設定以下環境變數：

```bash
export AZURE_OPENAI_ENDPOINT="https://<resource-name>.openai.azure.com"
export AZURE_OPENAI_API_KEY="<api-key>"
export AZURE_OPENAI_DEPLOYMENT="gpt-5.1"
```

在 API 呼叫中使用部署名稱。它可能與底層模型
名稱不同。選擇模型前，請查閱
[Microsoft Foundry 模型退役時間表](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule)
。

GitHub Models 已於 2026 年 7 月 30 日退役。

### -1- 連線至伺服器

首先建立客戶端：

#### TypeScript

請使用 [可執行的 TypeScript 方案](solution/typescript/README.md) 及 Node.js 26.14.0。它會使用 `@modelcontextprotocol/client@2.4.0` 並固定使用現代探索機制：

```typescript
import { Client } from "@modelcontextprotocol/client";
import { StdioClientTransport } from "@modelcontextprotocol/client/stdio";

const client = new Client({ name: "example-client", version: "1.0.0" }, {
  versionNegotiation: { mode: { pin: "2026-07-28" } },
});
await client.connect(new StdioClientTransport({ command: process.execPath, args: ["build/index.js"] }));
```

#### Python

請按照 [Python 方案指南](./solution/python/README.md) 安裝
相依項目、設定供應商，並執行完整客戶端。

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

在上述程式碼中，我們已：

- 匯入 MCP 所需的程式庫
- 建立客戶端

#### .NET

請按照 [.NET 方案指南](./solution/dotnet/README.md) 建置
伺服器及客戶端，然後執行範例。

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
[Java 方案指南](./solution/java/README.md).

首先，你需要在 `pom.xml` 檔案中加入 LangChain4j 相依項目。加入以下相依項目，以啟用 MCP 整合及與 OpenAI 相容的 MiniMax API：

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

設定你的 MiniMax API 金鑰，以及（可選）端點和模型。
預設模型為 `MiniMax-M3.1-Flash`；如要使用另一個 `MiniMax-M3` 現行模型，請使用
明確指定的舊版或自訂 `MINIMAX_MODEL_ID` 值會原樣傳遞
；是否可用視乎你的端點。如果 `OPENAI_BASE_URL`
未有設定， `MINIMAX_REGION` 則支援 `global_en` 及 `cn_zh`.

```bash
export OPENAI_API_KEY=your_minimax_api_key_here
export OPENAI_BASE_URL=https://api.minimax.io/v1
export MINIMAX_MODEL_ID=MiniMax-M3.1-Flash
```

如要改為按地區選擇端點，請省略 `OPENAI_BASE_URL`:

```bash
unset OPENAI_BASE_URL
export MINIMAX_REGION=cn_zh
```

然後建立 Java 客戶端類別：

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

在上述程式碼中，我們已：

- **加入 LangChain4j 相依項目**: 這些相依項目是 MCP 整合及與 OpenAI 相容的 MiniMax API 所必需
- **匯入 LangChain4j 程式庫**: 用於 MCP 整合及 OpenAI 聊天模型功能
- **建立了 `ChatModel`**: 設定為使用 MiniMax，以及你的 MiniMax API 金鑰、端點和受支援的模型 ID
- **設定 HTTP 傳輸**: 透過 Streamable HTTP 連線至 MCP 伺服器 `http://127.0.0.1:8080/mcp` 。
- **建立 MCP 客戶端**: 用來處理與伺服器的通訊
- **使用 LangChain4j 內置的 MCP 支援**: 簡化 LLM 與 MCP 伺服器之間的整合

#### Rust

已提交至程式碼庫的 [Rust 方案](./solution/rust/README.md) 會啟動
[first-server Rust 範例](../01-first-server/solution/rust/README.md) 作為
子程序。其專案已包含以下相依項目：

```toml
[dependencies]
async-openai = { version = "0.29.0", features = ["byot"] }
rmcp = { version = "3.12.1", features = ["client", "transport-child-process"] }
serde_json = "1.0.141"
tokio = { version = "1.46.1", features = ["rt-multi-thread"] }
```

> [!NOTE]
> 雖然沒有官方 Rust OpenAI 程式庫，但 `async-openai` crate 是一個 [由社群維護的程式庫](https://docs.rs/async-openai/latest/async_openai/) ，而且常用於此用途。

開啟 `src/main.rs` 檔案，並將其內容替換為以下程式碼：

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

此程式碼會設定 Rust 應用程式，連線至 MCP 伺服器及
Microsoft Foundry 模型部署，以進行 LLM 互動。

> [!IMPORTANT]
> 執行應用程式前，請設定 `AZURE_OPENAI_ENDPOINT`, `AZURE_OPENAI_API_KEY`、以及
> `AZURE_OPENAI_DEPLOYMENT` 。

很好，下一步來列出伺服器的功能。

### -2- 列出伺服器功能

現在連線至伺服器並查詢其功能：

#### TypeScript

取得完整工具結構描述。不要只將它們的 `properties` 傳送至模型：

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

以下是我們新增的內容：

- 列出資源和工具並印出結果。對於工具，我們亦會列出 `input_schema` (工具在 MCP 通訊協定中的 `inputSchema` ，稍後會用到。) 。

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

在上述程式碼中，我們已：

- 列出 MCP 伺服器上可用的工具
- 對於每個工具，列出名稱、描述及其結構描述。我們稍後會用後者呼叫工具。

#### Java

此教學程式碼片段不會要求核准。
[Java 方案](./solution/java/README.md) 會包裝供應商，以要求在執行模型建議的工具前
先取得核准。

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

在上述程式碼中，我們已：

- 建立一個 `McpToolProvider` ，會自動探索並註冊 MCP 伺服器中的所有工具
- 工具供應商會在內部處理 MCP 工具結構描述與 LangChain4j 工具格式之間的轉換
- 此方法抽象化手動列出及轉換工具的程序

#### Rust

使用 `list_tools` 方法從 MCP 伺服器取得工具。在你的 `main` 函式中，設定 MCP 客戶端後，加入以下程式碼：

```rust
// Get MCP tool listing 
let tools = mcp_client.list_tools(Default::default()).await?;
```

### -3- 將伺服器功能轉換為 LLM 工具

列出伺服器功能後，下一步是將它們轉換為 LLM 能理解的格式。完成後，我們便可將這些功能作為工具提供給 LLM。

#### TypeScript

將完整的 MCP `inputSchema` 作為模型函式的 `parameters`傳入。保留 `type`, `properties`, `required`及任何巢狀限制條件：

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

1. 首先，建立以下轉換函式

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

    在上述函式中， `convert_to_llm_tools` 我們會將 MCP 工具回應轉換為 LLM 能理解的格式。

2. 接着，更新客戶端程式碼以使用此函式，如下所示：

    ```python
    functions = [convert_to_llm_tool(tool) for tool in tools.tools]
    ```

    在此，我們加入了對 `convert_to_llm_tool` 的呼叫，將 MCP 工具回應轉換為稍後可提供給 LLM 的內容。

#### .NET

1. 加入程式碼，將 MCP 工具回應轉換為 LLM 能理解的內容

```csharp
ChatTool ConvertFrom(string name, string description, JsonElement jsonElement)
{ 
    return ChatTool.CreateFunctionTool(
        functionName: name,
        functionDescription: description,
        functionParameters: BinaryData.FromString(jsonElement.GetRawText()));
}
```

在上述程式碼中，我們已：

- 建立函式 `ConvertFrom` ，接收名稱、描述及輸入結構描述。
- 建立 OpenAI `ChatTool` ，並使用 MCP 工具的 JSON 結構描述。

2. 接下來看看如何更新現有程式碼，以使用上述函式：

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

在上述程式碼中，我們已：

- 更新函式，將 MCP 工具回應轉換為 LLM 工具。以下列出我們新增的程式碼：

   ```csharp
   var def = ConvertFrom(tool.Name, tool.Description, tool.JsonSchema);
   Console.WriteLine($"Tool definition: {def}");
   toolDefinitions.Add(def);
   ```

傳入完整的 `Tool.JsonSchema` 至 `ConvertFrom`，包括 `type`, `properties`及 `required`。若只傳入 `properties` ，便會失去驗證限制。本機模型固定資料會驗證此完整結構描述。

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

在上述程式碼中，我們已：

- 定義簡單的 `Bot` 介面，用於自然語言互動
- 使用 LangChain4j 的 `AiServices` ，自動將 LLM 與 MCP 工具供應商綁定
- 框架會在幕後自動處理工具結構描述轉換及函式呼叫
- 此方法毋須手動轉換工具；LangChain4j 會處理將 MCP 工具轉換為相容 LLM 格式的所有複雜工作

#### Rust

為了將 MCP 工具回應轉換為 LLM 能理解的格式，我們會加入一個輔助函式，用來格式化工具清單。將以下程式碼加入你的 `main.rs` 檔案，在 `main` 函式下方。呼叫 LLM 時會使用此函式：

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

很好，我們已準備好處理使用者要求，接下來就來完成這部分。

### -4- 處理使用者提示要求

在這部分程式碼中，我們會處理使用者要求。

#### TypeScript

此 [TypeScript 方案](./solution/typescript/README.md) 會驗證模型提供的引數，並要求
核准。以下教學程式碼片段
會自動呼叫工具；請勿將它用於會產生副作用的工具。執行
`npm test` 以使用本機模型固定資料；即時 Azure OpenAI 呼叫需要
憑證，而該測試並不涵蓋這些呼叫。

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

1. 加入呼叫 LLM 所需的匯入項目

    ```python
    import json
    import os
    from openai import AsyncOpenAI
    ```

2. 接着加入呼叫 LLM 的函式。此教學程式碼片段
    會自動執行呼叫；
    [Python 方案](./solution/python/README.md) 則會要求核准。
    此範例使用
    啟用中的 `gpt-5.1` 模型。選擇應用程式的模型時，請查閱
    [Microsoft Foundry 模型退役時間表](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule)
    。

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

    在上述程式碼中，我們已：

    - Passed our functions, that we found on the MCP server and converted, to the LLM.
    - Then we called the LLM with said functions.
    - Then, we're inspecting the result to see what functions we should call, if any.
    - Finally, we pass an array of functions to call.

3. 最後一步，讓我們更新主要程式碼：

    ```python
    # Inside the connected Client block; configure these values in .env.
    async with AsyncOpenAI(
        base_url=os.environ["OPENAI_BASE_URL"], api_key=os.environ["OPENAI_API_KEY"],
    ) as provider:
        print(await answer(client, provider, os.environ["OPENAI_MODEL"], "Add 2 to 20"))
    ```

    就這樣，最後一步完成了；在上面的程式碼中，我們：

    - Calling an MCP tool via `call_tool` using a function that the LLM thought we should call based on our prompt.
    - Printing the result of the tool call to the MCP Server.

#### .NET

以下教學程式碼片段會在未經核准的情況下執行建議的工具。
使用 [.NET 解決方案](./solution/dotnet/README.md) 以檢視並核准
工具名稱和引數，然後才執行。

1. 讓我們看看如何編寫程式碼來提出 LLM 提示要求：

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

    在前面的程式碼中，我們：

    - Fetched tools from the MCP server, `var tools = await GetMcpTools()`.
    - Defined a user prompt `userMessage`.
    - Constructor an options object specifying model and tools.
    - Made a request towards the LLM.

2. 最後一步，讓我們看看 LLM 是否認為應該呼叫函式：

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

    在前面的程式碼中，我們：

    - Looped through a list of function calls.
    - For each tool call, parse out name and arguments and call the tool on the MCP server using the MCP client. Finally we print the results.

以下是完整程式碼：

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

在前面的程式碼中，我們：

- 使用簡單的自然語言提示與 MCP 伺服器工具互動
- LangChain4j 架構會自動處理：
  - 在需要時將使用者提示轉換為工具呼叫
  - 根據 LLM 的決定呼叫適當的 MCP 工具
  - 管理 LLM 與 MCP 伺服器之間的對話流程
- 該 `bot.chat()` 方法會傳回自然語言回應，其中可能包括執行 MCP 工具所得的結果
- 這種做法能帶來流暢的使用體驗，使用者無須了解底層的 MCP 實作

如要查看完整用戶端，包括 `Bot` 介面，請參閱
[Java 解決方案指南](./solution/java/README.md).

#### Rust

大部分工作都在這裡進行。我們會使用最初的使用者提示呼叫 LLM，然後處理回應，查看是否需要呼叫任何工具。如果需要，我們便會呼叫這些工具，並繼續與 LLM 對話，直至不再需要呼叫工具並取得最終回應。

以下教學程式碼片段會在未經核准的情況下執行建議的工具。
使用 [Rust 解決方案](./solution/rust/README.md) 以檢視並核准
工具名稱和引數，然後才執行。

我們會多次呼叫 LLM，因此先定義一個負責處理 LLM 呼叫的函式。將以下函式加入你的 `main.rs` 檔案：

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

此函式會接收 LLM 用戶端、一組訊息 (（包括使用者提示）)以及來自 MCP 伺服器的工具，然後傳送要求給 LLM 並傳回回應。

LLM 的回應會包含一個 `choices`。我們需要處理結果，查看是否有任何 `tool_calls` 存在。這表示 LLM 正要求使用特定引數呼叫某個工具。將以下程式碼加入你的 `main.rs` 檔案底部，以定義處理 LLM 回應的函式：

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

如果存在 `tool_calls` ，程式碼便會擷取工具資訊，根據工具要求呼叫 MCP 伺服器，並將結果加入對話訊息。然後程式會繼續與 LLM 對話，並以助理的回應及工具呼叫結果更新訊息。

為了擷取 LLM 傳回、用於 MCP 呼叫的工具呼叫資訊，我們會加入另一個輔助函式，擷取呼叫所需的所有內容。將以下程式碼加入你的 `main.rs` 檔案底部：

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

所有部分準備就緒後，我們現在可以處理最初的使用者提示並呼叫 LLM。更新你的 `main` 函式，加入以下程式碼：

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

這會使用最初的使用者提示向 LLM 查詢兩個數字的總和，並處理回應以動態處理工具呼叫。

太好了，你完成了!

## 習作

使用練習中的程式碼，擴充伺服器並加入更多工具。然後按照練習中的做法，建立一個配備 LLM 的用戶端，並使用不同提示進行測試，確保伺服器上的所有工具都能動態呼叫。這種建立用戶端的方式能帶來良好的使用體驗，讓終端使用者可以使用提示，而非精確的用戶端指令，而且無須知道背後有 MCP 伺服器被呼叫。

## 解決方案

[解決方案](./solution/README.md)

## 重點摘要

- 在用戶端加入 LLM，能讓使用者以更理想的方式與 MCP 伺服器互動。
- 你需要將 MCP 伺服器的回應轉換成 LLM 能理解的內容。

## 檢查你對內容的理解

模型會直接執行 MCP 工具嗎？不會。用戶端會接收
模型選擇的工具，並呼叫伺服器。有些用戶端會將結果傳回
模型；TypeScript 和 .NET 範例則會將結果印出。

## 範例

- [Java 計算機](../samples/java/calculator/README.md)
- [.NET 計算機](../../../../03-GettingStarted/samples/csharp)
- [JavaScript 計算機](../samples/javascript/README.md)
- [TypeScript 計算機](../samples/typescript/README.md)
- [Python 計算機](../../../../03-GettingStarted/samples/python)
- [Rust 計算機](../../../../03-GettingStarted/samples/rust)

## 其他資源

## 下一步

- 下一篇： [使用 Visual Studio Code 使用伺服器](../04-vscode/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件由 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻譯而成。雖然我們致力於確保準確性，但請注意，機器自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議進行專業人工翻譯。我們不對因使用本翻譯而產生的任何誤解或誤釋承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->