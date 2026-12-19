# Tạo client với LLM

Bài học này hướng đến [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Trình độ:** Người mới bắt đầu. **Thời gian ước tính:** 45–90 phút, không bao gồm thời gian thiết lập
và cấp phát dịch vụ. **Điều kiện tiên quyết:** [Tạo client](../02-client/README.md).
Một số ví dụ yêu cầu dịch vụ mô hình bên ngoài và thông tin xác thực.

**Lộ trình:** [Trước: Tạo client](../02-client/README.md) |
[Tiếp theo: VS Code](../04-vscode/README.md).

> [!NOTE]
> Các ví dụ Java kết nối thông qua Streamable HTTP tại
> `http://127.0.0.1:8080/mcp`. Máy chủ máy tính Java thương lượng MCP
> `2026-07-28` thông qua cơ chế khám phá hiện đại, không có phương án dự phòng cũ.

Đến nay, bạn đã tạo một máy chủ và một client gọi trực tiếp đến máy chủ đó. Trong bài
học này, bạn sẽ thêm một mô hình ngôn ngữ lớn (LLM) vào client. Mô hình có thể
diễn giải yêu cầu bằng ngôn ngữ tự nhiên và đề xuất một công cụ MCP; sau đó client
gửi lệnh gọi công cụ đó đến máy chủ. Hãy xem xét các lệnh gọi công cụ trước khi cho phép
những thao tác có tác dụng phụ. Các giải pháp Python, TypeScript, .NET, Java và Rust
yêu cầu phê duyệt. Chỉ sử dụng các công cụ đáng tin cậy, không phá hoại trong bài tập.
Các đoạn mã hướng dẫn dưới đây không phải đoạn nào cũng có bước kiểm tra phê duyệt này; hãy dùng các
giải pháp hoàn chỉnh được liên kết thay vì sao chép đoạn mã không có biện pháp bảo vệ.
Các lời nhắc, định nghĩa công cụ và, trong một số ví dụ, kết quả công cụ sẽ được gửi đến
nhà cung cấp mô hình. Không sử dụng dữ liệu nhạy cảm và hãy kiểm tra điều khoản cũng như chi phí.

## Tổng quan

Tìm hiểu cách client cung cấp các công cụ của máy chủ cho mô hình và xử lý một
lệnh gọi công cụ được đề xuất.

## Mục tiêu học tập

Kết thúc bài học này, bạn sẽ có thể:

- Tạo client với LLM.
- Tương tác liền mạch với máy chủ MCP bằng LLM.
- Mang lại trải nghiệm người dùng cuối tốt hơn ở phía client.

## Cách tiếp cận

Sau đây là cách client tương tác với máy chủ:

1. Kết nối với máy chủ và liệt kê các công cụ cùng lược đồ đầu vào của chúng.
1. Gửi yêu cầu của người dùng và định nghĩa công cụ cho mô hình.
1. Nếu mô hình đề xuất gọi một công cụ, hãy gửi lệnh gọi đó đến máy chủ.
1. Kiểm tra kết quả do máy chủ trả về.

## Bài tập: Tạo client với LLM

Trong bài tập này, chúng ta sẽ tìm hiểu cách thêm LLM vào client.
Chọn một ngôn ngữ và làm theo hướng dẫn giải pháp được liên kết để cài đặt các phần phụ thuộc,
chạy lệnh, xem hành vi mong đợi và khắc phục sự cố. Các đoạn mã minh họa
từng bước; không phải tất cả đều là chương trình độc lập.

### Cấu hình nhà cung cấp mô hình

Các ví dụ TypeScript, .NET và Rust sử dụng Microsoft Foundry. Ví dụ
[Python](./solution/python/README.md) sử dụng nhà cung cấp tương thích với OpenAI,
còn ví dụ Java bên dưới sử dụng MiniMax. Chỉ cấu hình nhà cung cấp cần thiết cho
ngôn ngữ bạn đã chọn.

Với TypeScript, .NET hoặc Rust, hãy tạo tài nguyên Microsoft Foundry,
triển khai một mô hình đang hoạt động, chẳng hạn như `gpt-5.1`, rồi đặt các biến môi trường sau:

```bash
export AZURE_OPENAI_ENDPOINT="https://<resource-name>.openai.azure.com"
export AZURE_OPENAI_API_KEY="<api-key>"
export AZURE_OPENAI_DEPLOYMENT="gpt-5.1"
```

Sử dụng tên triển khai trong các lệnh gọi API. Tên này có thể khác với tên mô hình
nền tảng. Hãy xem
[lịch ngừng hỗ trợ mô hình Microsoft Foundry](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule)
trước khi chọn mô hình.

GitHub Models đã ngừng hoạt động vào ngày 30 tháng 7 năm 2026.

### -1- Kết nối với máy chủ

Trước tiên, hãy tạo client:

#### TypeScript

Sử dụng [giải pháp TypeScript có thể chạy](solution/typescript/README.md) với Node.js 26.14.0. Giải pháp này sử dụng `@modelcontextprotocol/client@2.4.0` và cố định cơ chế khám phá hiện đại:

```typescript
import { Client } from "@modelcontextprotocol/client";
import { StdioClientTransport } from "@modelcontextprotocol/client/stdio";

const client = new Client({ name: "example-client", version: "1.0.0" }, {
  versionNegotiation: { mode: { pin: "2026-07-28" } },
});
await client.connect(new StdioClientTransport({ command: process.execPath, args: ["build/index.js"] }));
```

#### Python

Sử dụng [hướng dẫn giải pháp Python](./solution/python/README.md) để cài đặt
các phần phụ thuộc, cấu hình nhà cung cấp và chạy client hoàn chỉnh.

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

Trong đoạn mã trước, chúng ta đã:

- Nhập các thư viện cần thiết cho MCP
- Tạo một client

#### .NET

Sử dụng [hướng dẫn giải pháp .NET](./solution/dotnet/README.md) để xây dựng
máy chủ và client trước khi chạy ví dụ.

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

Khởi chạy máy chủ máy tính như mô tả trong
[hướng dẫn giải pháp Java](./solution/java/README.md).

Trước tiên, bạn cần thêm các phần phụ thuộc LangChain4j vào `pom.xml` tệp. Thêm các phần phụ thuộc này để bật tích hợp MCP và API MiniMax tương thích với OpenAI:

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

Đặt khóa API MiniMax và tùy chọn đặt điểm cuối cùng mô hình.
Mô hình mặc định là `MiniMax-M3.1-Flash`; dùng `MiniMax-M3` cho mô hình
hiện tại khác. Các giá trị cũ hoặc tùy chỉnh được chỉ định rõ `MINIMAX_MODEL_ID` sẽ được chuyển tiếp
nguyên trạng; khả năng sử dụng tùy thuộc vào điểm cuối của bạn. Nếu `OPENAI_BASE_URL`
không được đặt, `MINIMAX_REGION` sẽ hỗ trợ `global_en` và `cn_zh`.

```bash
export OPENAI_API_KEY=your_minimax_api_key_here
export OPENAI_BASE_URL=https://api.minimax.io/v1
export MINIMAX_MODEL_ID=MiniMax-M3.1-Flash
```

Để chọn điểm cuối theo khu vực, thay vào đó hãy bỏ qua `OPENAI_BASE_URL`:

```bash
unset OPENAI_BASE_URL
export MINIMAX_REGION=cn_zh
```

Tiếp theo, tạo lớp client Java:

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

Trong đoạn mã trước, chúng ta đã:

- **Thêm các phần phụ thuộc LangChain4j**: Cần thiết cho tích hợp MCP và API MiniMax tương thích với OpenAI
- **Nhập các thư viện LangChain4j**: Dùng cho tích hợp MCP và chức năng mô hình trò chuyện OpenAI
- **Tạo một `ChatModel`**: Được cấu hình để sử dụng MiniMax với khóa API MiniMax, điểm cuối và ID mô hình được hỗ trợ của bạn
- **Thiết lập truyền tải HTTP**: Kết nối với máy chủ MCP tại `http://127.0.0.1:8080/mcp` bằng Streamable HTTP.
- **Tạo client MCP**: Client này sẽ xử lý việc giao tiếp với máy chủ
- **Sử dụng hỗ trợ MCP tích hợp sẵn của LangChain4j**: Giúp đơn giản hóa việc tích hợp giữa LLM và máy chủ MCP

#### Rust

Giải pháp Rust [được lưu trong kho mã](./solution/rust/README.md) khởi chạy
[mẫu Rust first-server](../01-first-server/solution/rust/README.md) dưới dạng một
tiến trình con. Dự án đã có sẵn các phần phụ thuộc sau:

```toml
[dependencies]
async-openai = { version = "0.29.0", features = ["byot"] }
rmcp = { version = "3.12.1", features = ["client", "transport-child-process"] }
serde_json = "1.0.141"
tokio = { version = "1.46.1", features = ["rt-multi-thread"] }
```

> [!NOTE]
> Tuy chưa có thư viện Rust chính thức cho OpenAI, nhưng crate `async-openai` là một thư viện [do cộng đồng duy trì](https://docs.rs/async-openai/latest/async_openai/) được sử dụng phổ biến.

Mở `src/main.rs` tệp và thay thế nội dung bằng đoạn mã sau:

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

Đoạn mã này thiết lập một ứng dụng Rust kết nối với máy chủ MCP và một
triển khai mô hình Microsoft Foundry để tương tác với LLM.

> [!IMPORTANT]
> Đặt `AZURE_OPENAI_ENDPOINT`, `AZURE_OPENAI_API_KEY`, và
> `AZURE_OPENAI_DEPLOYMENT` trước khi chạy ứng dụng.

Tốt, ở bước tiếp theo, hãy liệt kê các khả năng trên máy chủ.

### -2- Liệt kê các khả năng của máy chủ

Bây giờ, chúng ta sẽ kết nối với máy chủ và yêu cầu máy chủ cung cấp các khả năng:

#### TypeScript

Lấy toàn bộ lược đồ công cụ. Không chỉ gửi `properties` cho mô hình:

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

Đây là những gì chúng ta đã thêm:

- Liệt kê các tài nguyên và công cụ rồi in chúng ra. Với các công cụ, chúng ta cũng liệt kê `input_schema` (của công cụ `inputSchema` trong giao thức MCP) mà chúng ta sẽ sử dụng sau.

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

Trong đoạn mã trước, chúng ta đã:

- Liệt kê các công cụ có trên Máy chủ MCP
- Với mỗi công cụ, liệt kê tên, mô tả và lược đồ của nó. Chúng ta sẽ sớm dùng lược đồ này để gọi các công cụ.

#### Java

Đoạn mã hướng dẫn này không yêu cầu phê duyệt. Giải pháp
[Java](./solution/java/README.md) bọc nhà cung cấp để yêu cầu
phê duyệt trước khi thực thi công cụ do mô hình đề xuất.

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

Trong đoạn mã trước, chúng ta đã:

- Tạo một `McpToolProvider` tự động khám phá và đăng ký tất cả công cụ từ máy chủ MCP
- Nhà cung cấp công cụ tự xử lý việc chuyển đổi giữa lược đồ công cụ MCP và định dạng công cụ của LangChain4j
- Cách tiếp cận này trừu tượng hóa quy trình liệt kê và chuyển đổi công cụ thủ công

#### Rust

Việc lấy công cụ từ máy chủ MCP được thực hiện bằng phương thức `list_tools` . Trong hàm `main` , sau khi thiết lập client MCP, hãy thêm đoạn mã sau:

```rust
// Get MCP tool listing 
let tools = mcp_client.list_tools(Default::default()).await?;
```

### -3- Chuyển đổi các khả năng của máy chủ thành công cụ LLM

Sau khi liệt kê các khả năng của máy chủ, bước tiếp theo là chuyển đổi chúng sang định dạng mà LLM hiểu được. Sau đó, chúng ta có thể cung cấp các khả năng này dưới dạng công cụ cho LLM.

#### TypeScript

Truyền đầy đủ MCP `inputSchema` làm `parameters`của hàm mô hình. Giữ nguyên `type`, `properties`, `required`và mọi ràng buộc lồng nhau:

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

1. Trước tiên, hãy tạo hàm chuyển đổi sau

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

    Trong hàm trên `convert_to_llm_tools` chúng ta nhận phản hồi về công cụ MCP và chuyển đổi nó sang định dạng mà LLM có thể hiểu.

2. Tiếp theo, hãy cập nhật mã client để sử dụng hàm này như sau:

    ```python
    functions = [convert_to_llm_tool(tool) for tool in tools.tools]
    ```

    Ở đây, chúng ta thêm lệnh gọi đến `convert_to_llm_tool` để chuyển đổi phản hồi công cụ MCP thành định dạng có thể cung cấp cho LLM sau này.

#### .NET

1. Hãy thêm mã để chuyển đổi phản hồi công cụ MCP thành định dạng mà LLM có thể hiểu

```csharp
ChatTool ConvertFrom(string name, string description, JsonElement jsonElement)
{ 
    return ChatTool.CreateFunctionTool(
        functionName: name,
        functionDescription: description,
        functionParameters: BinaryData.FromString(jsonElement.GetRawText()));
}
```

Trong đoạn mã trước, chúng ta đã:

- Tạo một hàm `ConvertFrom` nhận tên, mô tả và lược đồ đầu vào.
- Tạo một `ChatTool` OpenAI từ lược đồ JSON của công cụ MCP.

2. Hãy xem cách cập nhật một số mã hiện có để tận dụng hàm trên:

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

Trong đoạn mã trước, chúng ta đã:

- Cập nhật hàm để chuyển đổi phản hồi công cụ MCP thành công cụ LLM. Hãy cùng xem phần mã đã thêm:

   ```csharp
   var def = ConvertFrom(tool.Name, tool.Description, tool.JsonSchema);
   Console.WriteLine($"Tool definition: {def}");
   toolDefinitions.Add(def);
   ```

Truyền đầy đủ `Tool.JsonSchema` vào `ConvertFrom`, bao gồm `type`, `properties`và `required`. Chỉ truyền `properties` sẽ làm mất các ràng buộc xác thực. Bộ kiểm thử mô hình cục bộ xác minh toàn bộ lược đồ này.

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

Trong đoạn mã trước, chúng ta đã:

- Định nghĩa một `Bot` giao diện đơn giản cho các tương tác bằng ngôn ngữ tự nhiên
- Sử dụng `AiServices` của LangChain4j để tự động liên kết LLM với nhà cung cấp công cụ MCP
- Khung tự động xử lý việc chuyển đổi lược đồ công cụ và gọi hàm ở phía sau
- Cách tiếp cận này loại bỏ việc chuyển đổi công cụ thủ công — LangChain4j xử lý toàn bộ sự phức tạp khi chuyển đổi công cụ MCP sang định dạng tương thích với LLM

#### Rust

Để chuyển đổi phản hồi công cụ MCP sang định dạng mà LLM có thể hiểu, chúng ta sẽ thêm một hàm trợ giúp định dạng danh sách công cụ. Thêm đoạn mã sau vào `main.rs` tệp, bên dưới hàm `main` . Hàm này sẽ được gọi khi gửi yêu cầu đến LLM:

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

Tốt, chúng ta đã thiết lập xong nhưng chưa xử lý yêu cầu nào của người dùng; hãy chuyển sang bước đó.

### -4- Xử lý yêu cầu lời nhắc của người dùng

Trong phần mã này, chúng ta sẽ xử lý các yêu cầu của người dùng.

#### TypeScript

Giải pháp [TypeScript](./solution/typescript/README.md) xác thực và yêu cầu
phê duyệt các đối số do mô hình cung cấp. Đoạn mã hướng dẫn sau
tự động gọi công cụ; đừng dùng đoạn mã này với các công cụ có tác dụng phụ. Chạy
`npm test` để dùng bộ kiểm thử mô hình cục bộ; các lệnh gọi trực tiếp đến Azure OpenAI yêu cầu
thông tin xác thực và không nằm trong phạm vi của bài kiểm thử đó.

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

1. Hãy thêm một số câu lệnh nhập cần thiết để gọi LLM

    ```python
    import json
    import os
    from openai import AsyncOpenAI
    ```

2. Tiếp theo, hãy thêm hàm gọi LLM. Đoạn mã hướng dẫn này
    tự động thực thi các lệnh gọi; giải pháp
    [Python](./solution/python/README.md) thay vào đó yêu cầu phê duyệt.
    Ví dụ này sử dụng mô hình
    đang hoạt động `gpt-5.1` . Hãy kiểm tra
    [lịch ngừng hỗ trợ mô hình Microsoft Foundry](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule)
    khi chọn mô hình cho ứng dụng của bạn.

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

    Trong đoạn mã trước, chúng ta đã:

    - Passed our functions, that we found on the MCP server and converted, to the LLM.
    - Then we called the LLM with said functions.
    - Then, we're inspecting the result to see what functions we should call, if any.
    - Finally, we pass an array of functions to call.

3. Bước cuối cùng, hãy cập nhật mã chính của chúng ta:

    ```python
    # Inside the connected Client block; configure these values in .env.
    async with AsyncOpenAI(
        base_url=os.environ["OPENAI_BASE_URL"], api_key=os.environ["OPENAI_API_KEY"],
    ) as provider:
        print(await answer(client, provider, os.environ["OPENAI_MODEL"], "Add 2 to 20"))
    ```

    Vậy là xong bước cuối cùng; trong đoạn mã phía trên, chúng ta đang:

    - Calling an MCP tool via `call_tool` using a function that the LLM thought we should call based on our prompt.
    - Printing the result of the tool call to the MCP Server.

#### .NET

Các đoạn hướng dẫn sau đây thực thi những công cụ được đề xuất mà không cần phê duyệt.
Sử dụng [giải pháp .NET](./solution/dotnet/README.md) để xem xét và phê duyệt
tên công cụ và các đối số trước khi thực thi.

1. Hãy xem một đoạn mã thực hiện yêu cầu prompt cho LLM:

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

    Trong đoạn mã trước, chúng ta đã:

    - Fetched tools from the MCP server, `var tools = await GetMcpTools()`.
    - Defined a user prompt `userMessage`.
    - Constructor an options object specifying model and tools.
    - Made a request towards the LLM.

2. Bước cuối cùng, hãy xem LLM có cho rằng chúng ta nên gọi một hàm hay không:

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

    Trong đoạn mã trước, chúng ta đã:

    - Looped through a list of function calls.
    - For each tool call, parse out name and arguments and call the tool on the MCP server using the MCP client. Finally we print the results.

Đây là toàn bộ mã:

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

Trong đoạn mã trước, chúng ta đã:

- Sử dụng các prompt ngôn ngữ tự nhiên đơn giản để tương tác với các công cụ của máy chủ MCP
- Khung LangChain4j tự động xử lý:
  - Chuyển prompt của người dùng thành các lệnh gọi công cụ khi cần
  - Gọi các công cụ MCP thích hợp dựa trên quyết định của LLM
  - Quản lý luồng hội thoại giữa LLM và máy chủ MCP
- Phương thức `bot.chat()` trả về các phản hồi bằng ngôn ngữ tự nhiên, có thể bao gồm kết quả từ những lần thực thi công cụ MCP
- Cách tiếp cận này mang lại trải nghiệm liền mạch cho người dùng, không yêu cầu họ biết về cách triển khai MCP bên dưới

Để xem ứng dụng khách hoàn chỉnh, bao gồm cả `Bot` giao diện, hãy xem
[hướng dẫn giải pháp Java](./solution/java/README.md).

#### Rust

Phần lớn công việc diễn ra ở đây. Chúng ta sẽ gọi LLM bằng prompt ban đầu của người dùng, sau đó xử lý phản hồi để xem có cần gọi công cụ nào không. Nếu có, chúng ta sẽ gọi các công cụ đó và tiếp tục hội thoại với LLM cho đến khi không cần gọi thêm công cụ nào và nhận được phản hồi cuối cùng.

Đoạn hướng dẫn sau đây thực thi công cụ được đề xuất mà không cần phê duyệt.
Sử dụng [giải pháp Rust](./solution/rust/README.md) để xem xét và phê duyệt
tên công cụ và các đối số trước khi thực thi.

Chúng ta sẽ gọi LLM nhiều lần, vì vậy hãy định nghĩa một hàm để xử lý việc gọi LLM. Thêm hàm sau vào `main.rs` tệp của bạn:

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

Hàm này nhận ứng dụng khách LLM, danh sách tin nhắn (bao gồm prompt của người dùng), các công cụ từ máy chủ MCP, rồi gửi yêu cầu đến LLM và trả về phản hồi.

Phản hồi từ LLM sẽ chứa một mảng gồm các `choices`lệnh gọi công cụ. Chúng ta cần xử lý kết quả để xem có `tool_calls` nào hay không. Điều này cho chúng ta biết LLM đang yêu cầu gọi một công cụ cụ thể với các đối số. Thêm đoạn mã sau vào cuối `main.rs` tệp của bạn để định nghĩa hàm xử lý phản hồi của LLM:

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

Nếu có `tool_calls` lệnh gọi công cụ, hàm sẽ trích xuất thông tin về công cụ, gọi máy chủ MCP bằng yêu cầu công cụ đó và thêm kết quả vào các tin nhắn hội thoại. Sau đó, hàm tiếp tục hội thoại với LLM và cập nhật các tin nhắn bằng phản hồi của trợ lý cùng kết quả gọi công cụ.

Để trích xuất thông tin về lệnh gọi công cụ mà LLM trả về cho các lệnh gọi MCP, chúng ta sẽ thêm một hàm trợ giúp khác để trích xuất mọi thông tin cần thiết cho việc gọi công cụ. Thêm đoạn mã sau vào cuối `main.rs` tệp của bạn:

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

Khi đã có đầy đủ các phần, giờ đây chúng ta có thể xử lý prompt ban đầu của người dùng và gọi LLM. Cập nhật hàm `main` của bạn để thêm đoạn mã sau:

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

Đoạn mã này sẽ gửi truy vấn đến LLM bằng prompt ban đầu của người dùng, yêu cầu tính tổng hai số, rồi xử lý phản hồi để xử lý các lệnh gọi công cụ một cách linh hoạt.

Tuyệt vời, bạn đã làm được!

## Bài tập

Lấy mã từ bài tập và bổ sung thêm một số công cụ cho máy chủ. Sau đó tạo một ứng dụng khách có LLM như trong bài tập và thử nghiệm với nhiều prompt khác nhau để đảm bảo tất cả công cụ trên máy chủ đều được gọi một cách linh hoạt. Cách xây dựng ứng dụng khách này mang lại trải nghiệm tuyệt vời cho người dùng cuối: họ có thể sử dụng prompt thay vì các lệnh chính xác của ứng dụng khách, mà không cần biết có máy chủ MCP nào đang được gọi.

## Giải pháp

[Giải pháp](./solution/README.md)

## Điểm chính

- Thêm LLM vào ứng dụng khách giúp người dùng tương tác với các máy chủ MCP thuận tiện hơn.
- Bạn cần chuyển đổi phản hồi của máy chủ MCP thành dạng mà LLM có thể hiểu.

## Kiểm tra mức độ hiểu bài

Mô hình có trực tiếp thực thi công cụ MCP không? Không. Ứng dụng khách nhận
lựa chọn công cụ của mô hình và gọi máy chủ. Một số ứng dụng khách trả kết quả
lại cho mô hình; các ví dụ TypeScript và .NET thay vào đó in kết quả.

## Mẫu

- [Máy tính Java](../samples/java/calculator/README.md)
- [Máy tính .NET](../../../../03-GettingStarted/samples/csharp)
- [Máy tính JavaScript](../samples/javascript/README.md)
- [Máy tính TypeScript](../samples/typescript/README.md)
- [Máy tính Python](../../../../03-GettingStarted/samples/python)
- [Máy tính Rust](../../../../03-GettingStarted/samples/rust)

## Tài nguyên bổ sung

## Tiếp theo là gì

- Tiếp theo: [Sử dụng máy chủ bằng Visual Studio Code](../04-vscode/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Tuyên bố miễn trừ trách nhiệm**:
Tài liệu này đã được dịch bằng dịch vụ dịch thuật AI [Co-op Translator](https://github.com/Azure/co-op-translator). Mặc dù chúng tôi cố gắng đảm bảo độ chính xác, xin lưu ý rằng bản dịch tự động có thể chứa lỗi hoặc sai sót. Tài liệu gốc bằng ngôn ngữ gốc nên được coi là nguồn tin chính thức. Đối với thông tin quan trọng, nên sử dụng dịch vụ dịch thuật chuyên nghiệp bởi con người. Chúng tôi không chịu trách nhiệm về bất kỳ hiểu lầm hoặc giải thích sai nào phát sinh từ việc sử dụng bản dịch này.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->