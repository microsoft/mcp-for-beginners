# 建立用戶端

本課程以 [MCP 規格 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**程度:** 初學者。 **預估時間:** 45–90 分鐘，不含設定時間。
**先備知識:** [你的第一個伺服器](../01-first-server/README.md).

**學習路徑:** [上一課：第一個伺服器](../01-first-server/README.md) |
[下一課：搭配 LLM 的用戶端](../03-llm-client/README.md).

用戶端是直接與 MCP 伺服器通訊，以請求資源、工具和提示的自訂應用程式或指令碼。與提供圖形介面來和伺服器互動的檢查器工具不同，撰寫自己的用戶端，就能以程式化方式自動互動。這讓開發人員能將 MCP 功能整合至自己的工作流程、自動化工作，並建置符合特定需求的自訂解決方案。

## 概覽

本課程將介紹模型上下文協定 (MCP) 生態系統中的用戶端概念。你將學習如何撰寫自己的用戶端，並讓它連線至 MCP 伺服器。

## 學習目標

完成本課程後，你將能夠：

- 了解用戶端能做什麼。
- 撰寫自己的用戶端。
- 將用戶端連線至 MCP 伺服器並進行測試，以確認伺服器運作如預期。

## 撰寫用戶端需要做些什麼？

若要撰寫用戶端，你需要完成以下事項：

- <strong>匯入正確的程式庫</strong>. 你會使用和之前相同的程式庫，只是採用不同的建構方式。
- <strong>建立用戶端實例</strong>. 這會涉及建立用戶端實例，並將其連線至選定的傳輸方式。
- <strong>決定要列出哪些資源</strong>. 你的 MCP 伺服器包含資源、工具和提示，你需要決定要列出哪些項目。
- <strong>將用戶端整合至主控應用程式</strong>. 了解伺服器的功能後，你需要將它整合至主控應用程式，讓使用者輸入提示或其他指令時，能呼叫對應的伺服器功能。

現在我們大致了解接下來要做什麼，接著來看一個範例。

### 哪個請求會先送出？

在 `2026-07-28` 沒有 `initialize` 交握，也沒有必須先送出的呼叫。
每個請求都會帶上協定版本和用戶端功能， `_meta`,
因此以下兩種都可以作為第一個請求：

| 第一個請求 | 用戶端選擇它時 | 伺服器的回應 |
| --- | --- | --- |
| `server/discover` | 它希望先取得支援的版本和伺服器功能，再進行其他操作。 | `supportedVersions`、功能和伺服器資訊。 |
| `tools/list` (或任何其他一般請求) | 它已知道自己要使用的版本。 | 一般結果；若版本不正確，則會 `-32022` 並提供支援的版本。 |

伺服器必須實作 `server/discover`；用戶端可以呼叫它。下方有幾個
範例會先進行探索；這是那些用戶端的選擇，而不是
協定規定。 `first-request-without-discovery` 步驟在
[3.17 線路逐字稿](../../../../03-GettingStarted/17-stateless-core/wire-transcript.json) 證明
另一種順序也能在實際伺服器上運作。

若想練習本機程式碼和程序權限等選用內容，請試試
[Python stdio 程式碼查詢練習](./solution/python/code-lookup/README.md).
它會使用可丟棄的儲存庫，不需要模型或雲端帳戶。

### 用戶端範例

來看看這個用戶端範例：

### TypeScript

這個完整的用戶端會從 `solution/typescript` 之後 `npm ci` 和 `npm run build`:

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

已提交至版本控制的用戶端，其 `for...in` 迴圈會列印資源索引，而非資源
名稱。若伺服器未列出任何具體資源，就不會列印資源索引；範本會另外列出。
範本會另外列出。

## 練習：撰寫用戶端

如上所述，我們會逐步說明程式碼；如果你願意，也可以跟著一起撰寫。
選擇一種語言。以下程式碼片段會逐步延伸；若使用 Python，
請將列出和呼叫的程式碼片段放在已連線的 `async with`
區塊中，並置於區塊結束之前。連結中的解答提供完整檔案。

### -1- 匯入程式庫

匯入用戶端和傳輸程式庫。使用 **stdio**, 時，用戶端會啟動
本機伺服器，並透過標準輸入和輸出交換訊息。
若伺服器託管於其他位置，請參閱
[Streamable HTTP](../06-http-streaming/README.md)。舊版 HTTP+SSE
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

對於 Java，你將建立一個用戶端，連線至上一個練習中的 MCP 伺服器。沿用相同的 Java Spring Boot 專案結構，參閱 [開始使用 MCP 伺服器](../../../../03-GettingStarted/01-first-server/solution/java)，建立名為 `SDKClient` 的新 Java 類別，並在 `src/main/java/com/microsoft/mcp/sample/client/` 資料夾中加入以下匯入項目：

```java
import java.util.Map;
import io.modelcontextprotocol.modern.client.McpClient;
import io.modelcontextprotocol.modern.client.transport.HttpClientMcpTransport;
import io.modelcontextprotocol.modern.client.transport.McpClientTransport;
import io.modelcontextprotocol.modern.McpSchema.CallToolResult;
import io.modelcontextprotocol.modern.McpSchema.ListToolsResult;
```

#### Rust

你需要在 `Cargo.toml` 檔案中加入以下相依性。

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

接著，你就可以在用戶端程式碼中匯入必要的程式庫。

```rust
use rmcp::{
    RmcpError,
    model::{CallToolRequestParams, ClientConfig, ProtocolVersion},
    service::{ClientLifecycleMode, ClientServiceExt},
    transport::{ConfigureCommandExt, TokioChildProcess},
};
use tokio::process::Command;
```

接下來來建立實例。

### -2- 建立用戶端和傳輸方式的實例

我們需要建立傳輸方式和用戶端的實例：

#### TypeScript

明確指定修訂版本。 `connect()` 會執行 `server/discover`；若伺服器不支援此版本，就會失敗，而不是默默降級。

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
`main` 會連線用戶端、傳送探索請求、驗證回應，
並採用伺服器公告的功能。進入點會以 `main`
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
- 建立 stdio 傳輸方式和用戶端 `mcpClient`。稍後會使用後者來列出和呼叫 MCP 伺服器的功能。

此引數指向已編譯的伺服器 DLL。執行此用戶端前，請先建置同層的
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

- 建立一個 main 方法，設定指向 `http://localhost:8080`的 Streamable HTTP 傳輸方式；它會與伺服器的預設 MCP 端點通訊。 `/mcp`.
- 建立一個用戶端類別，並將傳輸方式作為建構函式參數。
- 使用官方 SDK 的 `io.modelcontextprotocol.modern` 套件建立同步用戶端並進行探索 `2026-07-28`.
- 使用 `HttpClientMcpTransport` 進行逐請求的 Streamable HTTP 通訊，不使用舊版初始化或協定工作階段。

#### Rust

已提交至版本控制的 Rust 用戶端會從 `03-GettingStarted/01-first-server/solution/rust`啟動伺服器。它會進行探索，並將 `2026-07-28` 作為唯一偏好的版本。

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

現在我們有了一個在程式執行時可以連線的用戶端。不過，它實際上還不會列出伺服器功能，接下來就來完成這件事：

#### TypeScript

檢視伺服器公告的功能：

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

這裡我們會列出可用的資源、 `list_resources()` 工具， `list_tools` 並將它們列印出來。

#### .NET

```csharp
Console.WriteLine("Listing tools");
var tools = await mcpClient.ListToolsAsync();
foreach (var tool in tools)
{
    Console.WriteLine($"Connected to server with tools: {tool.Name}");
}
```

以上示範了如何列出伺服器上的工具。接著，我們會列印每個工具的名稱。

#### Java

```java
// List and demonstrate tools
ListToolsResult toolsList = client.tools().list();
System.out.println("Available Tools = " + toolsList);
```

在上述程式碼中，我們已：

- 呼叫 `client.tools().list()` 以取得伺服器的工具。
- 收到一個 `ListToolsResult` ，其中包含所有工具的資訊，包括名稱、描述和輸入結構描述。

協定已不再定義 `ping`。若要檢查版本支援或功能，請呼叫 `server/discover`.

太好了，現在我們已取得所有功能。接下來的問題是要在什麼時候使用它們？這個用戶端相當簡單，也就是說，我們需要在想使用功能時明確呼叫它。下一章將會建立更進階的用戶端，讓它能使用自己的大型語言模型（LLM）。不過現在，先來看看如何呼叫伺服器上的功能：

#### Rust

在 `main` 函式中，連線用戶端後，讀取伺服器資訊並列出部分功能。沒有 `initialize` 交握；每個請求都會攜帶自己的協定中繼資料。

```rust
let server_info = client.peer_info();
println!("Server info: {:?}", server_info);

// List tools
let tools = client.list_tools(Default::default()).await?;
println!("Available tools: {:?}", tools);
```

### -4- 呼叫功能

若要呼叫功能，我們需要確保指定正確的引數；在某些情況下，也需要指定要呼叫的項目名稱。

#### TypeScript

讀取問候訊息、取得評論提示，並呼叫加法工具：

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

1. 加入一些呼叫工具的程式碼：

  ```csharp
  var result = await mcpClient.CallToolAsync(
      "add",
      new Dictionary<string, object?>() { ["a"] = 1, ["b"] = 3  },
      cancellationToken:CancellationToken.None);
  ```

1. 若要列印結果，請加入以下程式碼來處理：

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

- 使用新版 SDK 的 `client.tool(...).arguments(...).call()` builder 呼叫計算機工具。
- 每次工具呼叫都會指定工具名稱，以及 `Map` 該工具所需的一組引數。
- 伺服器工具預期使用特定的參數名稱 (例如數學運算所需的「a」、「b」).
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

### -5- 執行用戶端

若要執行用戶端，請在終端機中輸入以下命令：

#### TypeScript

在 `solution/typescript`中執行：

```sh
npm ci
npm run build
npm run client
```

用戶端會啟動同層的 `build/index.js` 伺服器；不需要另外開啟伺服器終端機。

#### Python

從 `solution/python`開始，依照其
[設定說明](./solution/python/README.md)操作，然後執行：

```sh
python client.py
```

#### .NET

建置同層的 [伺服器專案](./solution/server/README.md)，然後執行
此用戶端，路徑為 `solution/dotnet`:

```sh
dotnet run
```

#### Java

首先，確認 MCP 伺服器正在 `http://localhost:8080`上執行。接著執行用戶端：

```bash
# Build you project
./mvnw clean compile

# Run the client
./mvnw exec:java -Dexec.mainClass="com.microsoft.mcp.sample.client.SDKClient"
```

或者，你也可以在解答資料夾中執行提供的完整用戶端專案 `03-GettingStarted\02-client\solution\java`:

```bash
# Navigate to the solution directory
cd 03-GettingStarted/02-client/solution/java

# Build and run the JAR
./mvnw clean package
java -jar target/calculator-client-0.0.1-SNAPSHOT.jar
```

#### Rust

從 `solution/rust`開始，依照
[Rust 設定指南](./solution/rust/README.md)操作，然後執行：

```bash
cargo fmt
cargo run
```

## 作業

在這份作業中，你將運用撰寫用戶端時學到的知識，打造自己的用戶端。

你可以使用以下伺服器，並透過用戶端程式碼呼叫它；試著為伺服器新增更多功能，讓它更有趣。

### TypeScript

使用目前的伺服器完成作業。新增另一個工具，然後擴充已固定版本的用戶端來呼叫它：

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

請參閱官方範例，了解如何新增 [提示](https://github.com/modelcontextprotocol/csharp-sdk/tree/main/samples/EverythingServer.Core/Prompts) 和 [資源](https://github.com/modelcontextprotocol/csharp-sdk/tree/main/samples/EverythingServer.Core/Resources).

另外，也請參閱此連結，了解如何呼叫 [提示和資源](https://github.com/modelcontextprotocol/csharp-sdk/tree/main/src/ModelContextProtocol.Core/Client).

### Rust

在 [上一節](../../../../03-GettingStarted/01-first-server)中，你學會了如何使用 Rust 建立簡單的 MCP 伺服器。你可以繼續擴充該伺服器，或參閱此連結，查看更多以 Rust 為基礎的 MCP 伺服器範例： [MCP 伺服器範例](https://github.com/modelcontextprotocol/rust-sdk/tree/main/examples/servers)

## 解答

此 <strong>解答資料夾</strong> 包含各語言的用戶端。有些用戶端會啟動
本機伺服器，而 Java 用戶端則會連線至另一個正在執行的伺服器。
各解決方案的功能和設定方式有所不同；請依照所選語言的 README 操作。

### 📁 解答結構

請在 [解答索引](./solution/README.md)中選擇一種語言。每個解答
都有自己的專案檔案和設定指南。 `solution/server` 目錄
中包含另一個 .NET 伺服器。

### 🚀 各解答包含的內容

每種語言的解答都包含一個專案或指令碼，以及一份 README，
其中提供設定和執行說明。

### 📖 使用解答

依照所選語言的 README 安裝相依性、建置並執行
用戶端。 **TypeScript 範例輸出** 包含提示物件和問候訊息
範本、資源文字和工具結果。例如：

```text
Prompt:  { type: 'text', text: 'Please review this code:\n\nconsole.log("hello");' }
Resource template:  greeting
Resource:  Hello, hello!
Tool result:  { _meta: ..., content: [ { type: 'text', text: '9' } ] }
```

完整文件與逐步操作說明請參閱： **[📖 解決方案文件](./solution/README.md)**

## 🎯 完整範例

這些獨立範例展示了不同的用戶端操作。它們並非
都實作相同的功能或使用相同的傳輸方式。

### 可用的完整範例

| 語言 | 檔案 | 說明 |
|----------|------|-------------|
| **Java** | [`client_example_java.java`](../../../../03-GettingStarted/02-client/client_example_java.java) | 使用 Streamable HTTP 的 Java 用戶端 |
| **C#** | [`client_example_csharp.cs`](../../../../03-GettingStarted/02-client/client_example_csharp.cs) | 完整的 C# 使用 stdio 傳輸方式的用戶端，並會自動啟動伺服器 |
| **TypeScript** | [`client_example_typescript.ts`](../../../../03-GettingStarted/02-client/client_example_typescript.ts) | 展示工具、資源和提示的 TypeScript 用戶端 |
| **Python** | [`client_example_python.py`](../../../../03-GettingStarted/02-client/client_example_python.py) | 會依循分頁游標列出所有可用工具的非同步 Python 用戶端 |
| **Rust** | [`solution/rust/README.md`](./solution/rust/README.md) | 使用 Tokio 執行非同步操作的最新版 Rust 用戶端 |

**取代項目:** 移除了重複的 Rust 列表項目，因為它使用了
舊版生命週期和不存在的同層伺服器路徑。請改用可執行的
[Rust 解決方案](./solution/rust/README.md)，它會採用現代探索方式。
請參閱 [2026-07-28 變更記錄](https://modelcontextprotocol.io/specification/2026-07-28/changelog)
以了解已移除的交握流程。

### 開始使用完整範例

1. <strong>選擇偏好的語言</strong> （請參閱上表）
2. <strong>檢視完整範例檔案</strong> 以了解完整的實作方式
3. <strong>執行範例</strong> 使用 [`complete_examples.md`](./complete_examples.md)
   或參閱 Rust 解決方案指南
4. <strong>修改並擴充</strong> 範例，以符合您的特定使用情境

如需執行及自訂這些範例的詳細文件，請參閱： **[📖 完整範例文件](./complete_examples.md)**

### 💡 解決方案與完整範例

| <strong>解決方案資料夾</strong> | <strong>完整範例</strong> |
|--------------------|--------------------- |
| 包含建置檔案的完整專案結構 | 單一檔案實作 |
| 附有相依項目，可直接執行 | 聚焦的程式碼範例 |
| 依語言分類的專案 | 教學參考資料 |
| 依語言提供的工具 | 跨語言比較 |

兩種方式都很實用——使用 <strong>解決方案資料夾</strong> 取得完整專案，並使用 <strong>完整範例</strong> 進行學習和參考。

## 重點整理

本章關於用戶端的重點如下：

- 可用於探索伺服器上的功能並呼叫這些功能。
- 可在啟動自身時啟動伺服器 (就像本章中的範例一樣) 但用戶端也可以連線至正在執行的伺服器。
- 這是測試伺服器功能的好方法，也能與 Inspector 等替代方案並列比較，如上一章所述。

## 確認您是否理解

為什麼要先列出工具再呼叫工具？清單會告訴用戶端有哪些工具
可用，以及每個工具預期接收哪些輸入。

## 其他資源

- [在 MCP 中建置用戶端](https://modelcontextprotocol.io/quickstart/client)

## 範例

- [Java 計算機](../samples/java/calculator/README.md)
- [.NET 計算機](../../../../03-GettingStarted/samples/csharp)
- [JavaScript 計算機](../samples/javascript/README.md)
- [TypeScript 計算機](../samples/typescript/README.md)
- [Python 計算機](../../../../03-GettingStarted/samples/python)
- [Rust 計算機](../../../../03-GettingStarted/samples/rust)

## 接下來

- 下一步： [使用 LLM 建立用戶端](../03-llm-client/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
此文件已使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們努力追求準確性，但請注意自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應視為權威來源。對於關鍵資訊，建議採用專業人工翻譯。我們不對因使用此翻譯所產生的任何誤解或誤譯承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->