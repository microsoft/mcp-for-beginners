# 使用 LLM 建立用戶端

本課程以 [MCP 規格 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**程度:** 初學者。 **預估時間:** 45–90 分鐘，不含環境設定
與服務佈建。 **先備條件:** [建立用戶端](../02-client/README.md).
部分範例需要外部模型服務和憑證。

**學習路徑:** [上一課：建立用戶端](../02-client/README.md) |
[下一課：VS Code](../04-vscode/README.md).

> [!NOTE]
> Java 用戶端範例透過 Streamable HTTP 連線，使用
> `http://127.0.0.1:8080/mcp`。Java 計算機伺服器透過新式探索機制協商 MCP
> `2026-07-28` ，不使用舊版回退機制。

到目前為止，你已建立伺服器，以及可直接呼叫該伺服器的用戶端。在本
課程中，你將在用戶端加入大型語言模型 (大型語言模型（LLM）) 。模型可以
解讀自然語言請求並建議 MCP 工具；接著用戶端
會將該工具呼叫傳送給伺服器。允許執行具有副作用的操作前，請先檢查工具呼叫。Python、TypeScript、.NET、Java 和 Rust
的解決方案都會要求核准。練習時請只使用可信任且不具破壞性的工具。
下方的教學程式碼片段並非全都包含這些核准檢查；請使用
連結的完整解決方案，不要直接複製未加防護的程式碼片段。
提示、工具定義，以及部分範例中的工具結果，都會傳送至
模型供應商。請勿使用敏感資料，並確認供應商的條款和費用。
概覽

## 學習如何將伺服器工具提供給模型，並處理模型建議的

工具呼叫。
學習目標

## 完成本課程後，你將能夠：

使用 LLM 建立用戶端。

- 使用 LLM 與 MCP 伺服器無縫互動。
- 在用戶端提供更好的終端使用者體驗。
- 方法

## 以下說明用戶端將如何與伺服器互動：

連線至伺服器，並列出其工具及輸入結構描述。

1. 將使用者請求和工具定義傳送給模型。
1. 如果模型建議呼叫工具，便將該呼叫傳送給伺服器。
1. 檢查伺服器傳回的結果。
1. 練習：使用 LLM 建立用戶端

## 在本練習中，我們將學習如何在用戶端加入 LLM。

選擇一種語言，並依照其連結的解決方案指南安裝相依項目、執行
命令、查看預期行為及進行疑難排解。以下程式碼片段展示
各個步驟；它們並非全都能獨立執行。
設定模型供應商

### TypeScript、.NET 和 Rust 範例使用 Microsoft Foundry。

Python 範例
[使用與 OpenAI 相容的](./solution/python/README.md) 供應商，而下方的 Java 範例則使用 MiniMax。只需設定所選語言
所需的供應商。
若使用 TypeScript、.NET 或 Rust，請建立 Microsoft Foundry 資源，

部署一個可用的模型，例如
，並設定以下環境變數： `gpt-5.1`在 API 呼叫中使用部署名稱。該名稱可能與底層模型

```bash
export AZURE_OPENAI_ENDPOINT="https://<resource-name>.openai.azure.com"
export AZURE_OPENAI_API_KEY="<api-key>"
export AZURE_OPENAI_DEPLOYMENT="gpt-5.1"
```

名稱不同。選擇模型前，請先查看
Microsoft Foundry 模型淘汰時程
[。](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule)
GitHub Models 已於 2026 年 7 月 30 日停止服務。

-1- 連線至伺服器

### 首先建立用戶端：

TypeScript

#### 請使用

可執行的 TypeScript 解決方案 [搭配 Node.js 26.14.0。此方案使用](solution/typescript/README.md) 並固定採用新式探索機制： `@modelcontextprotocol/client@2.4.0` Python

```typescript
import { Client } from "@modelcontextprotocol/client";
import { StdioClientTransport } from "@modelcontextprotocol/client/stdio";

const client = new Client({ name: "example-client", version: "1.0.0" }, {
  versionNegotiation: { mode: { pin: "2026-07-28" } },
});
await client.connect(new StdioClientTransport({ command: process.execPath, args: ["build/index.js"] }));
```

#### 請參閱

Python 解決方案指南 [以安裝](./solution/python/README.md) 相依項目、設定供應商並執行完整的用戶端。
在前面的程式碼中，我們已：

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

匯入 MCP 所需的程式庫

- 建立用戶端
- .NET

#### 請參閱

.NET 解決方案指南 [，並在執行範例前建置](./solution/dotnet/README.md) 伺服器和用戶端。
Java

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

#### 依照

Java 解決方案指南
[中的說明啟動計算機伺服器。](./solution/java/README.md).

首先，你需要將 LangChain4j 相依項目加入 `pom.xml` 檔案。加入以下相依項目，以啟用 MCP 整合和與 OpenAI 相容的 MiniMax API：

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

設定 MiniMax API 金鑰，也可以選擇設定端點和模型。
預設模型為 `MiniMax-M3.1-Flash`；其他 `MiniMax-M3` 目前可用的模型則使用
。明確指定的舊版或自訂 `MINIMAX_MODEL_ID` 值會原樣傳遞
；是否可用取決於你的端點。如果 `OPENAI_BASE_URL`
未設定， `MINIMAX_REGION` 會支援 `global_en` 和 `cn_zh`.

```bash
export OPENAI_API_KEY=your_minimax_api_key_here
export OPENAI_BASE_URL=https://api.minimax.io/v1
export MINIMAX_MODEL_ID=MiniMax-M3.1-Flash
```

若要依區域選擇端點，請改為省略 `OPENAI_BASE_URL`:

```bash
unset OPENAI_BASE_URL
export MINIMAX_REGION=cn_zh
```

接著建立 Java 用戶端類別：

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

在前面的程式碼中，我們已：

- **加入 LangChain4j 相依項目**: 這些項目是 MCP 整合和與 OpenAI 相容的 MiniMax API 所必需的
- **匯入 LangChain4j 程式庫**: 用於 MCP 整合和 OpenAI 聊天模型功能
- **建立了 `ChatModel`**: 設定為使用 MiniMax，並搭配你的 MiniMax API 金鑰、端點和支援的模型 ID
- **設定 HTTP 傳輸**: 透過 Streamable HTTP 連線至位於 `http://127.0.0.1:8080/mcp` 的 MCP 伺服器。
- **建立 MCP 用戶端**: 用來處理與伺服器的通訊
- **使用 LangChain4j 內建的 MCP 支援**: 簡化 LLM 與 MCP 伺服器的整合

#### Rust

已納入版本庫的 [Rust 解決方案](./solution/rust/README.md) 會啟動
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
> 目前沒有官方的 Rust OpenAI 程式庫，不過 `async-openai` 這個 crate 是一個 [由社群維護的程式庫](https://docs.rs/async-openai/latest/async_openai/) ，且廣為使用。

開啟 `src/main.rs` 檔案，並以下列程式碼取代其內容：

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

此程式碼會設定一個 Rust 應用程式，連線至 MCP 伺服器和
Microsoft Foundry 模型部署，以進行 LLM 互動。

> [!IMPORTANT]
> 設定 `AZURE_OPENAI_ENDPOINT`, `AZURE_OPENAI_API_KEY`和
> `AZURE_OPENAI_DEPLOYMENT` 後再執行應用程式。

很好，接下來我們要列出伺服器提供的功能。

### -2- 列出伺服器功能

現在我們要連線至伺服器並要求取得其功能：

#### TypeScript

取得完整的工具結構描述。不要只將工具的 `properties` 傳送給模型：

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

我們新增了以下內容：

- 列出資源和工具並印出結果。對於工具，我們也會列出 `input_schema` (該工具在 MCP 通訊協定中的 `inputSchema` ，稍後會用到。) .NET

#### 在前面的程式碼中，我們已：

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

列出 MCP 伺服器上可用的工具

- 針對每個工具列出名稱、描述和結構描述。稍後呼叫工具時會用到後者。
- Java

#### 這個教學程式碼片段不會要求核准。

Java 解決方案
[會包裝供應商，要求在執行模型建議的工具前先取得](./solution/java/README.md) 核准。
在前面的程式碼中，我們已：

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

建立了

- 會自動探索並註冊 MCP 伺服器中的所有工具 `McpToolProvider` 工具供應者會在內部處理 MCP 工具結構描述與 LangChain4j 工具格式之間的轉換
- 這種做法將手動列出工具及轉換格式的流程抽象化
- Rust

#### 使用

方法從 MCP 伺服器擷取工具。在你的 `list_tools` 函式中設定好 MCP 用戶端後，加入以下程式碼： `main` -3- 將伺服器功能轉換為 LLM 工具

```rust
// Get MCP tool listing 
let tools = mcp_client.list_tools(Default::default()).await?;
```

### 列出伺服器功能後，下一步是將它們轉換成 LLM 能理解的格式。完成後，就能將這些功能作為工具提供給 LLM。

TypeScript

#### 將完整的 MCP

傳遞給模型函式的 `inputSchema` 。請保留 `parameters`以及所有巢狀限制： `type`, `properties`, `required`Python

```typescript
import type { Tool } from "@modelcontextprotocol/client";

function openAiToolAdapter(tool: Tool) {
  return {
    type: "function" as const,
    function: { name: tool.name, description: tool.description, parameters: tool.inputSchema },
  };
}
```

#### 首先，建立以下轉換器函式

1. 在上方的函式中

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

    我們會將 MCP 工具回應轉換成 LLM 能理解的格式。 `convert_to_llm_tools` 接著，更新用戶端程式碼，像這樣使用此函式：

2. 在此，我們加入了對

    ```python
    functions = [convert_to_llm_tool(tool) for tool in tools.tools]
    ```

    的呼叫，將 MCP 工具回應轉換成稍後可提供給 LLM 的內容。 `convert_to_llm_tool` .NET

#### 新增程式碼，將 MCP 工具回應轉換成 LLM 能理解的內容

1. 在前面的程式碼中，我們已：

```csharp
ChatTool ConvertFrom(string name, string description, JsonElement jsonElement)
{ 
    return ChatTool.CreateFunctionTool(
        functionName: name,
        functionDescription: description,
        functionParameters: BinaryData.FromString(jsonElement.GetRawText()));
}
```

建立一個函式

- ，接收名稱、描述和輸入結構描述。 `ConvertFrom` 從 MCP 工具的 JSON 結構描述建立 OpenAI
- 。 `ChatTool` 接著看看如何更新現有程式碼，以運用上述函式：

2. 在前面的程式碼中，我們已：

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

更新函式，將 MCP 工具回應轉換成 LLM 工具。以下來看看新增的程式碼：

- 將完整的

   ```csharp
   var def = ConvertFrom(tool.Name, tool.Description, tool.JsonSchema);
   Console.WriteLine($"Tool definition: {def}");
   toolDefinitions.Add(def);
   ```

傳遞給 `Tool.JsonSchema` ，其中包含 `ConvertFrom`和 `type`, `properties`。只傳遞 `required`會遺失驗證限制。本機模型測試裝置會驗證這份完整的結構描述。 `properties` Java

#### 在前面的程式碼中，我們已：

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

定義簡單的

- 介面，用於自然語言互動 `Bot` 使用 LangChain4j 的
- 自動將 LLM 與 MCP 工具供應者綁定 `AiServices` 此架構會在幕後自動處理工具結構描述轉換和函式呼叫
- 這種做法免除了手動轉換工具的工作——LangChain4j 會處理將 MCP 工具轉換成 LLM 相容格式的所有複雜事項
- Rust

#### 若要將 MCP 工具回應轉換成 LLM 能理解的格式，我們將新增一個輔助函式來格式化工具清單。在你的

檔案中，於 `main.rs` 函式下方加入以下程式碼。發出 LLM 請求時會呼叫此函式： `main` 很好，我們已完成設定，但還無法處理使用者請求，接下來就來處理這部分。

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

-4- 處理使用者提示請求

### 在這部分程式碼中，我們將處理使用者請求。

TypeScript

#### 請使用

TypeScript 解決方案 [驗證模型提供的引數，並要求](./solution/typescript/README.md) 核准。以下教學程式碼片段會自動呼叫工具；請勿將它用於會產生副作用的工具。執行
可搭配本機模型測試裝置使用；若要呼叫 Azure OpenAI 線上服務，則需要
憑證，而該測試不涵蓋這部分。
`npm test` Python
新增呼叫 LLM 所需的匯入項目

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

#### 接著，加入呼叫 LLM 的函式。此教學程式碼片段會

1. 自動執行呼叫；而

    ```python
    import json
    import os
    from openai import AsyncOpenAI
    ```

2. Python 解決方案
    則會要求核准。
    [此範例使用](./solution/python/README.md) 目前可用的
    模型。為應用程式選擇模型時，請查看
    Microsoft Foundry 模型淘汰時程 `gpt-5.1` 。
    [在前面的程式碼中，我們已：](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule)
    新增必要的匯入項目以呼叫 LLM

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

    接下來，加入呼叫 LLM 的函式。

    - Passed our functions, that we found on the MCP server and converted, to the LLM.
    - Then we called the LLM with said functions.
    - Then, we're inspecting the result to see what functions we should call, if any.
    - Finally, we pass an array of functions to call.

3. 最後に、メインコードを更新しましょう。

    ```python
    # Inside the connected Client block; configure these values in .env.
    async with AsyncOpenAI(
        base_url=os.environ["OPENAI_BASE_URL"], api_key=os.environ["OPENAI_API_KEY"],
    ) as provider:
        print(await answer(client, provider, os.environ["OPENAI_MODEL"], "Add 2 to 20"))
    ```

    これで最後の手順です。上記のコードでは、次のことを行っています。

    - Calling an MCP tool via `call_tool` using a function that the LLM thought we should call based on our prompt.
    - Printing the result of the tool call to the MCP Server.

#### .NET

次の学習用コード片では、提案されたツールを承認なしで実行します。
実行前に [.NET ソリューション](./solution/dotnet/README.md) を使って、
ツール名と引数を確認して承認します。

1. LLM にプロンプトを送信するコードを見てみましょう。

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

    直前のコードでは、次のことを行いました。

    - Fetched tools from the MCP server, `var tools = await GetMcpTools()`.
    - Defined a user prompt `userMessage`.
    - Constructor an options object specifying model and tools.
    - Made a request towards the LLM.

2. 最後に、関数を呼び出すべきだと LLM が判断するかどうかを見てみましょう。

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

    直前のコードでは、次のことを行いました。

    - Looped through a list of function calls.
    - For each tool call, parse out name and arguments and call the tool on the MCP server using the MCP client. Finally we print the results.

コード全体は次のとおりです。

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

直前のコードでは、次のことを行いました。

- シンプルな自然言語のプロンプトを使って、MCP サーバーのツールを利用しました。
- LangChain4j フレームワークが次の処理を自動的に行います。
  - 必要に応じて、ユーザーのプロンプトをツール呼び出しに変換する
  - LLM の判断に基づいて、適切な MCP ツールを呼び出す
  - LLM と MCP サーバー間の会話の流れを管理する
- この `bot.chat()` メソッドは、MCP ツールの実行結果を含む場合がある自然言語の応答を返します。
- この方法では、ユーザーがプロンプトを入力するだけでよく、背後で MCP がどのように実装されているかを意識する必要のない、シームレスなユーザー体験を提供できます。

を含むクライアント全体については、 `Bot` インターフェースについても記載されている
[Java ソリューションガイド](./solution/java/README.md).

#### Rust

処理の大部分はここで行われます。最初にユーザーのプロンプトを LLM に渡し、返答を処理して、ツールを呼び出す必要があるかどうかを確認します。必要な場合はツールを呼び出し、ツール呼び出しが不要になって最終的な応答が得られるまで、LLM との会話を続けます。

次の学習用コード片では、提案されたツールを承認なしで実行します。
実行前に [Rust ソリューション](./solution/rust/README.md) を使って、
ツール名と引数を確認して承認します。

LLM を複数回呼び出すため、その呼び出しを処理する関数を定義しましょう。次の関数を `main.rs` ファイルに追加します。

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

この関数は、LLM クライアント、メッセージのリスト (（ユーザーのプロンプトを含む）)、MCP サーバーのツールを受け取り、LLM にリクエストを送信して応答を返します。

LLM からの応答には、 `choices`の配列が含まれます。結果を処理して、 `tool_calls` があるかどうかを確認する必要があります。これにより、LLM が引数を指定して特定のツールを呼び出すよう要求しているかどうかがわかります。次のコードを `main.rs` ファイルの末尾に追加して、LLM の応答を処理する関数を定義します。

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

次のものが `tool_calls` ある場合、ツール情報を取り出して、ツールのリクエストを使って MCP サーバーを呼び出し、その結果を会話メッセージに追加します。その後、LLM との会話を続け、アシスタントの応答とツール呼び出しの結果でメッセージを更新します。

LLM が MCP 呼び出し用に返すツール呼び出し情報を取り出すために、呼び出しに必要な情報をすべて抽出するヘルパー関数をもう 1 つ追加します。次のコードを `main.rs` ファイルの末尾に追加します。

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

必要なものがすべてそろったので、最初のユーザープロンプトを処理して LLM を呼び出せるようになりました。 `main` 関数を更新し、次のコードを追加します。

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

これにより、2 つの数値の合計を求める最初のユーザープロンプトを使って LLM に問い合わせ、その応答を処理してツール呼び出しを動的に処理します。

すばらしい、できました！!

## 課題

演習のコードを使ってサーバーを拡張し、いくつかツールを追加しましょう。次に、演習と同じように LLM を使ったクライアントを作成し、さまざまなプロンプトを試して、サーバーのすべてのツールが動的に呼び出されることを確認してください。この方法でクライアントを構築すると、ユーザーは決まったクライアントコマンドではなくプロンプトを使えるようになり、MCP サーバーが呼び出されていることを意識せずに済むため、優れたユーザー体験を提供できます。

## 解答

[解答](./solution/README.md)

## 重要なポイント

- クライアントに LLM を追加すると、ユーザーが MCP サーバーをより簡単に利用できるようになります。
- MCP サーバーの応答を、LLM が理解できる形式に変換する必要があります。

## 理解度を確認する

モデルは MCP ツールを直接実行しますか？いいえ。クライアントが
モデルによるツールの選択を受け取り、サーバーを呼び出します。一部のクライアントは結果を
モデルに返しますが、TypeScript と .NET の例では結果を出力します。

## サンプル

- [Java 電卓](../samples/java/calculator/README.md)
- [.NET 電卓](../../../../03-GettingStarted/samples/csharp)
- [JavaScript 電卓](../samples/javascript/README.md)
- [TypeScript 電卓](../samples/typescript/README.md)
- [Python 電卓](../../../../03-GettingStarted/samples/python)
- [Rust 電卓](../../../../03-GettingStarted/samples/rust)

## その他のリソース

## 次のステップ

- 次へ： [Visual Studio Code を使ったサーバーの利用](../04-vscode/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
此文件已使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們努力追求準確性，但請注意自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應視為權威來源。對於關鍵資訊，建議採用專業人工翻譯。我們不對因使用此翻譯所產生的任何誤解或誤譯承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->