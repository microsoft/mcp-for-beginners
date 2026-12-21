# 建立客戶端

本課程以 [MCP 規格 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**程度:** 初級。 **預計時間:** 45–90 分鐘，不包括設定時間。
**先修課程:** [你的第一個伺服器](../01-first-server/README.md).

**學習路徑:** [上一課：第一個伺服器](../01-first-server/README.md) |
[下一課：具備 LLM 的客戶端](../03-llm-client/README.md).

客戶端是自訂應用程式或指令碼，會直接與 MCP 伺服器通訊，以要求資源、工具及提示。與提供圖形介面以便與伺服器互動的檢查器工具不同，編寫自己的客戶端可讓你以程式方式自動互動。這讓開發人員能將 MCP 功能整合至自己的工作流程、自動執行工作，並建置符合特定需求的自訂方案。

## 概覽

本課程會介紹 Model Context Protocol (MCP) 生態系統中的客戶端概念。你將學習如何編寫自己的客戶端，並讓它連接至 MCP 伺服器。

## 學習目標

完成本課程後，你將能夠：

- 了解客戶端可以執行哪些工作。
- 編寫自己的客戶端。
- 連接客戶端與 MCP 伺服器並進行測試，以確保伺服器如預期般運作。

## 編寫客戶端需要哪些工作？

編寫客戶端時，你需要完成以下工作：

- <strong>匯入正確的程式庫</strong>. 你會使用與之前相同的程式庫，只是採用不同的建構方式。
- <strong>實例化客戶端</strong>. 這包括建立客戶端實例，並將其連接至所選的傳輸方式。
- <strong>決定要列出哪些資源</strong>. 你的 MCP 伺服器提供資源、工具和提示，你需要決定要列出哪些項目。
- <strong>將客戶端整合至主應用程式</strong>. 了解伺服器的功能後，你需要將其整合至主應用程式，讓使用者輸入提示或其他命令時，能呼叫相應的伺服器功能。

現在我們已大致了解接下來要做的事，讓我們看看下一個範例。

### 哪個要求會最先發出？

在 `2026-07-28` 中，沒有 `initialize` 交握，也沒有規定必須先發出哪項呼叫。
每項要求都會在 `_meta`,
中攜帶其通訊協定版本和客戶端功能，因此以下兩種都可以作為第一個要求：

| 第一個要求 | 客戶端選擇它時 | 伺服器的回應 |
| --- | --- | --- |
| `server/discover` | 它想先取得支援的版本和伺服器功能，再進行其他操作。 | `supportedVersions`、功能和伺服器資訊。 |
| `tools/list` (或任何其他一般要求) | 它已知道自己要使用的版本。 | 一般結果；如果版本不正確，則會 `-32022` 提供支援的版本。 |

伺服器必須實作 `server/discover`；客戶端則可以呼叫它。以下的若干
範例會先進行探索；這是那些客戶端的選擇，不是
通訊協定規定。 `first-request-without-discovery` 步驟位於
[3.17 線上通訊記錄](../../../../03-GettingStarted/17-stateless-core/wire-transcript.json) 證明了
另一種次序在實際伺服器上也可行。

如要選做本機程式碼和程序權限相關的練習，請試試
[Python stdio 程式碼查找練習](./solution/python/code-lookup/README.md).
此練習會使用一次性儲存庫，無需模型或雲端帳戶。

### 客戶端範例

讓我們看看這個客戶端範例：

### TypeScript

這個完整的客戶端會從 `solution/typescript` 執行，位於 `npm ci` 之後，並且 `npm run build`:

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

已簽入版本的客戶端會 `for...in` 迴圈列印資源索引，而非資源
名稱。如果伺服器沒有列出任何具體
資源，它便不會列印資源索引；範本會另外列出。

## 練習：編寫客戶端

如上所述，讓我們逐步講解程式碼；你也可以一邊跟着編寫。
選擇一種語言。以下程式碼片段會互相承接；如使用 Python，請將列出和呼叫的程式碼片段
放在已連線的 `async with`
區塊內，並置於程式結束之前。連結中的解答提供完整檔案。

### -1- 匯入程式庫

匯入客戶端和傳輸程式庫。使用 **stdio**, 時，客戶端會啟動一個
本機伺服器，並透過標準輸入和輸出交換訊息。
如要連接獨立託管的伺服器，請參閱
[Streamable HTTP](../06-http-streaming/README.md)。舊式 HTTP+SSE
傳輸方式已棄用；請勿用於新的實作。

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

Java 部分會建立一個客戶端，連接至上一個練習中的 MCP 伺服器。使用相同的 Java Spring Boot 專案結構，參閱 [開始使用 MCP 伺服器](../../../../03-GettingStarted/01-first-server/solution/java)，建立一個名為 `SDKClient` 的新 Java 類別，並在 `src/main/java/com/microsoft/mcp/sample/client/` 資料夾中加入以下匯入項目：

```java
import java.util.Map;
import io.modelcontextprotocol.modern.client.McpClient;
import io.modelcontextprotocol.modern.client.transport.HttpClientMcpTransport;
import io.modelcontextprotocol.modern.client.transport.McpClientTransport;
import io.modelcontextprotocol.modern.McpSchema.CallToolResult;
import io.modelcontextprotocol.modern.McpSchema.ListToolsResult;
```

#### Rust

你需要在 `Cargo.toml` 檔案中加入以下相依項目。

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

接着，你可以在客戶端程式碼中匯入所需的程式庫。

```rust
use rmcp::{
    RmcpError,
    model::{CallToolRequestParams, ClientConfig, ProtocolVersion},
    service::{ClientLifecycleMode, ClientServiceExt},
    transport::{ConfigureCommandExt, TokioChildProcess},
};
use tokio::process::Command;
```

接下來看看如何實例化。

### -2- 實例化客戶端和傳輸方式

我們需要建立傳輸方式和客戶端的實例：

#### TypeScript

明確固定版本。 `connect()` 會執行 `server/discover`；若伺服器不支援此版本，便會失敗，而非靜默降級。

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

在此範例中， `StdioServerParameters` 會識別伺服器程序。
`main` 會連接客戶端、傳送探索要求、驗證回應，
並採用伺服器公布的功能。進入點會以 `main`
執行 `asyncio.run`.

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

在上述程式碼中，我們已：

- 匯入所需的程式庫。
- 建立 stdio 傳輸方式及客戶端 `mcpClient`。之後我們會用它來列出及呼叫 MCP 伺服器的功能。

此引數指向已編譯的伺服器 DLL。執行此客戶端之前，請先建置同級的
[伺服器專案](./solution/server/README.md) 。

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

在上述程式碼中，我們已：

- 建立一個主方法，設定指向 `http://localhost:8080`的 Streamable HTTP 傳輸方式；它會與伺服器的預設 MCP 端點通訊。 `/mcp`.
- 建立一個以傳輸方式作為建構函式參數的客戶端類別。
- 使用官方 SDK 的 `io.modelcontextprotocol.modern` 套件建立同步客戶端並進行探索 `2026-07-28`.
- 使用 `HttpClientMcpTransport` 進行逐項要求的 Streamable HTTP 通訊，不使用舊式初始化或通訊協定工作階段。

#### Rust

已簽入版本的 Rust 客戶端會從 `03-GettingStarted/01-first-server/solution/rust`啟動伺服器，並使用探索功能，且只將 `2026-07-28` 設為偏好的版本。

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

### -3- 列出伺服器功能

現在我們有一個在執行程式時可以連接的客戶端。不過，它還沒有列出伺服器的功能，接下來就來處理這部分：

#### TypeScript

檢視伺服器公布的功能：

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

在此我們會列出可用的資源， `list_resources()` 以及工具， `list_tools` 並將其列印出來。

#### .NET

```csharp
Console.WriteLine("Listing tools");
var tools = await mcpClient.ListToolsAsync();
foreach (var tool in tools)
{
    Console.WriteLine($"Connected to server with tools: {tool.Name}");
}
```

以上示範了如何列出伺服器上的工具。接着，我們會列印每項工具的名稱。

#### Java

```java
// List and demonstrate tools
ListToolsResult toolsList = client.tools().list();
System.out.println("Available Tools = " + toolsList);
```

在上述程式碼中，我們已：

- 呼叫 `client.tools().list()` 以取得伺服器的工具。
- 收到一個 `ListToolsResult` ，其中包含所有工具的資訊，包括其名稱、說明和輸入結構描述。

通訊協定已不再定義 `ping`。如需檢查版本支援或功能，請呼叫 `server/discover`.

太好了，現在我們已取得所有功能。接下來要問的是：何時使用它們？這個客戶端相當簡單，意思是我們需要在想使用功能時明確呼叫它們。在下一章，我們會建立一個更進階的客戶端，讓它能使用自己的大型語言模型（LLM）。不過現在，先來看看如何呼叫伺服器上的功能：

#### Rust

在 `main` 函式中，連接客戶端後，讀取伺服器資訊並列出部分功能。此處沒有 `initialize` 交握；每項要求都會攜帶自己的通訊協定中繼資料。

```rust
let server_info = client.peer_info();
println!("Server info: {:?}", server_info);

// List tools
let tools = client.list_tools(Default::default()).await?;
println!("Available tools: {:?}", tools);
```

### -4- 呼叫功能

如要呼叫功能，我們需要確保指定正確的引數；某些情況下，還要指定想呼叫的項目名稱。

#### TypeScript

讀取問候語、取得審閱提示，並呼叫加法工具：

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

在上述程式碼中，我們已：

- 呼叫名為 `greeting` 的資源，使用 `read_resource`.
- 呼叫名為 `add` 的工具，使用 `call_tool`.

#### .NET

1. 讓我們加入一些呼叫工具的程式碼：

  ```csharp
  var result = await mcpClient.CallToolAsync(
      "add",
      new Dictionary<string, object?>() { ["a"] = 1, ["b"] = 3  },
      cancellationToken:CancellationToken.None);
  ```

1. 以下是處理並列印結果的程式碼：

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

在上述程式碼中，我們已：

- 使用新式 SDK 的 `client.tool(...).arguments(...).call()` 建構函式呼叫計算工具。
- 每次工具呼叫都會指定工具名稱，以及一個 `Map` ，其中包含該工具所需的引數。
- 伺服器工具預期收到特定的參數名稱 (，例如數學運算所用的「a」和「b」。).
- 結果會以 `CallToolResult` 物件傳回，其中包含伺服器的回應。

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

### -5- 執行客戶端

如要執行客戶端，請在終端機輸入以下命令：

#### TypeScript

在 `solution/typescript`中執行：

```sh
npm ci
npm run build
npm run client
```

客戶端會啟動同級的 `build/index.js` 伺服器；無需另外開啟伺服器終端機。

#### Python

在 `solution/python`中，按照其
[設定說明](./solution/python/README.md)，然後執行：

```sh
python client.py
```

#### .NET

建置同級的 [伺服器專案](./solution/server/README.md)，然後執行
此客戶端，位置在 `solution/dotnet`:

```sh
dotnet run
```

#### Java

首先，確保 MCP 伺服器正在 `http://localhost:8080`執行。然後執行客戶端：

```bash
# Build you project
./mvnw clean compile

# Run the client
./mvnw exec:java -Dexec.mainClass="com.microsoft.mcp.sample.client.SDKClient"
```

你也可以執行解答資料夾中提供的完整客戶端專案 `03-GettingStarted\02-client\solution\java`:

```bash
# Navigate to the solution directory
cd 03-GettingStarted/02-client/solution/java

# Build and run the JAR
./mvnw clean package
java -jar target/calculator-client-0.0.1-SNAPSHOT.jar
```

#### Rust

在 `solution/rust`中，按照
[Rust 設定指南](./solution/rust/README.md)，然後執行：

```bash
cargo fmt
cargo run
```

## 作業

在本作業中，你會運用所學知識建立客戶端，並親自編寫一個客戶端。

你可以使用以下伺服器，並透過客戶端程式碼呼叫它。試試看能否為伺服器加入更多功能，讓它更有趣。

### TypeScript

使用這個現有伺服器完成作業。加入另一項工具，然後擴充已固定版本的客戶端來呼叫它：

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

請參閱官方範例，了解如何加入 [提示](https://github.com/modelcontextprotocol/csharp-sdk/tree/main/samples/EverythingServer.Core/Prompts) 和 [資源](https://github.com/modelcontextprotocol/csharp-sdk/tree/main/samples/EverythingServer.Core/Resources).

另外，也可參閱此連結，了解如何呼叫 [提示和資源](https://github.com/modelcontextprotocol/csharp-sdk/tree/main/src/ModelContextProtocol.Core/Client).

### Rust

在 [上一節](../../../../03-GettingStarted/01-first-server)中，你已學習如何使用 Rust 建立簡單的 MCP 伺服器。你可以繼續擴充該伺服器，或參閱此連結，查看更多以 Rust 為基礎的 MCP 伺服器範例： [MCP 伺服器範例](https://github.com/modelcontextprotocol/rust-sdk/tree/main/examples/servers)

## 解答

此 <strong>解答資料夾</strong> 包含各種語言的客戶端。有些會啟動
本機伺服器，而 Java 客戶端則會連接至獨立執行的伺服器。
各語言的功能和設定各有不同；請按照對應語言的 README 操作。

### 📁 解答結構

請在 [解答索引](./solution/README.md)中選擇一種語言。每個解答
都有自己的專案檔案和設定指南。 `solution/server` 目錄
則包含一個額外的 .NET 伺服器。

### 🚀 各解答包含的內容

每種語言的解答都包含一個專案或指令碼，以及一份 README
，內有設定和執行說明。

### 📖 使用解答

按照所選語言的 README 安裝相依項目、建置並執行
客戶端。 **TypeScript 範例輸出** 包含一個提示物件和一則問候語
範本、資源文字及工具結果。例如：

```text
Prompt:  { type: 'text', text: 'Please review this code:\n\nconsole.log("hello");' }
Resource template:  greeting
Resource:  Hello, hello!
Tool result:  { _meta: ..., content: [ { type: 'text', text: '9' } ] }
```

如需完整文件及逐步指引，請參閱： **[📖 解決方案文件](./solution/README.md)**

## 🎯 完整範例

這些獨立範例展示了不同的用戶端操作。它們並非
全部實作相同功能或使用相同傳輸方式。

### 可用的完整範例

| 語言 | 檔案 | 說明 |
|----------|------|-------------|
| **Java** | [`client_example_java.java`](../../../../03-GettingStarted/02-client/client_example_java.java) | 使用 Streamable HTTP 的 Java 用戶端 |
| **C#** | [`client_example_csharp.cs`](../../../../03-GettingStarted/02-client/client_example_csharp.cs) | 完整的 C# 用戶端，使用 stdio 傳輸方式並自動啟動伺服器 |
| **TypeScript** | [`client_example_typescript.ts`](../../../../03-GettingStarted/02-client/client_example_typescript.ts) | 展示工具、資源及提示的 TypeScript 用戶端 |
| **Python** | [`client_example_python.py`](../../../../03-GettingStarted/02-client/client_example_python.py) | 按照分頁游標列出所有可用工具的非同步 Python 用戶端 |
| **Rust** | [`solution/rust/README.md`](./solution/rust/README.md) | 使用 Tokio 進行非同步操作的現行 Rust 用戶端 |

**取代了甚麼:** 已移除重複的 Rust 清單，因為它使用了
舊版生命週期及不存在的同級伺服器路徑。請使用可執行的
[Rust 解決方案](./solution/rust/README.md)，它會選擇現代探索方式。
請參閱 [2026-07-28 變更記錄](https://modelcontextprotocol.io/specification/2026-07-28/changelog)
以了解已移除的握手程序。

### 開始使用完整範例

1. <strong>選擇你偏好的語言</strong> （見上表）
2. <strong>檢視完整範例檔案</strong> 以了解完整實作
3. <strong>執行範例</strong> 使用 [`complete_examples.md`](./complete_examples.md)
   或 Rust 解決方案指南
4. <strong>修改及擴充</strong> 範例，以配合你的特定使用情境

如需有關執行及自訂這些範例的詳細文件，請參閱： **[📖 完整範例文件](./complete_examples.md)**

### 💡 解決方案與完整範例

| <strong>解決方案資料夾</strong> | <strong>完整範例</strong> |
|--------------------|--------------------- |
| 包含建置檔案的完整專案結構 | 單一檔案實作 |
| 連同相依項目即可執行 | 重點程式碼範例 |
| 特定語言的專案 | 教學參考資料 |
| 特定語言的工具 | 跨語言比較 |

兩種方式各有價值——使用 <strong>解決方案資料夾</strong> 取得完整專案，並使用 <strong>完整範例</strong> 作為學習及參考。

## 重點摘要

本章關於用戶端的重點如下：

- 可用於探索及呼叫伺服器上的功能。
- 可在啟動自身的同時啟動伺服器 (（如本章所示），) 但用戶端亦可連線至正在執行的伺服器。
- 是測試伺服器功能的絕佳方式，也可與上一章所述的 Inspector 等替代方案一併使用。

## 檢查你的理解

為甚麼要先列出工具再呼叫其中一個？清單會告知用戶端有哪些工具
可用，以及每個工具所需的輸入內容。

## 其他資源

- [在 MCP 中建置用戶端](https://modelcontextprotocol.io/quickstart/client)

## 範例

- [Java 計算機](../samples/java/calculator/README.md)
- [.NET 計算機](../../../../03-GettingStarted/samples/csharp)
- [JavaScript 計算機](../samples/javascript/README.md)
- [TypeScript 計算機](../samples/typescript/README.md)
- [Python 計算機](../../../../03-GettingStarted/samples/python)
- [Rust 計算機](../../../../03-GettingStarted/samples/rust)

## 下一步

- 下一步： [使用 LLM 建立用戶端](../03-llm-client/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們力求準確，但請注意，自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議尋求專業人工翻譯。我們不對因使用本翻譯而引起的任何誤解或曲解承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->