# Tạo client

Bài học này hướng đến [đặc tả MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Cấp độ:** Người mới bắt đầu. **Thời lượng dự kiến:** 45–90 phút, không bao gồm thời gian thiết lập.
**Điều kiện tiên quyết:** [Máy chủ đầu tiên của bạn](../01-first-server/README.md).

**Lộ trình:** [Trước: Máy chủ đầu tiên](../01-first-server/README.md) |
[Tiếp theo: Client có LLM](../03-llm-client/README.md).

Client là các ứng dụng hoặc tập lệnh tùy chỉnh giao tiếp trực tiếp với Máy chủ MCP để yêu cầu tài nguyên, công cụ và lời nhắc. Khác với việc dùng công cụ inspector, cung cấp giao diện đồ họa để tương tác với máy chủ, tự viết client cho phép tương tác theo cách lập trình và tự động hóa. Nhờ đó, nhà phát triển có thể tích hợp các khả năng MCP vào quy trình làm việc của riêng mình, tự động hóa tác vụ và xây dựng giải pháp tùy chỉnh phù hợp với nhu cầu cụ thể.

## Tổng quan

Bài học này giới thiệu khái niệm client trong hệ sinh thái Giao thức Ngữ cảnh Mô hình (MCP) . Bạn sẽ học cách tự viết client và kết nối nó với Máy chủ MCP.

## Mục tiêu học tập

Sau khi hoàn thành bài học này, bạn sẽ có thể:

- Hiểu client có thể làm gì.
- Tự viết client.
- Kết nối và kiểm thử client với máy chủ MCP để đảm bảo máy chủ hoạt động như mong đợi.

## Cần những gì để viết một client?

Để viết một client, bạn cần thực hiện những việc sau:

- **Nhập đúng thư viện**. Bạn sẽ dùng cùng thư viện như trước, chỉ khác các cấu trúc được sử dụng.
- **Khởi tạo client**. Việc này bao gồm tạo một phiên bản client và kết nối nó với phương thức truyền tải đã chọn.
- **Quyết định cần liệt kê tài nguyên nào**. Máy chủ MCP của bạn có tài nguyên, công cụ và lời nhắc; bạn cần quyết định sẽ liệt kê loại nào.
- **Tích hợp client vào ứng dụng máy chủ**. Khi đã biết các khả năng của máy chủ, bạn cần tích hợp chúng vào ứng dụng máy chủ để khi người dùng nhập lời nhắc hoặc lệnh khác, tính năng tương ứng trên máy chủ sẽ được gọi.

Giờ đã hiểu sơ lược những việc sắp làm, hãy xem ví dụ tiếp theo.

### Yêu cầu nào đến trước?

Trong `2026-07-28` không có `initialize` bước bắt tay và không yêu cầu lời gọi đầu tiên cụ thể nào.
Mỗi yêu cầu đều mang theo phiên bản giao thức và các khả năng của client trong `_meta`,
vì vậy cả hai cách sau đều có thể là yêu cầu đầu tiên hợp lệ:

| Yêu cầu đầu tiên | Khi client chọn cách đó | Nội dung máy chủ trả về |
| --- | --- | --- |
| `server/discover` | Client muốn biết các phiên bản được hỗ trợ và khả năng của máy chủ trước khi làm bất cứ việc gì khác. | `supportedVersions`, các khả năng và thông tin máy chủ. |
| `tools/list` (hoặc bất kỳ yêu cầu thông thường nào khác) | Client đã biết phiên bản mình muốn dùng. | Kết quả thông thường, hoặc `-32022` cùng các phiên bản được hỗ trợ nếu phiên bản không hợp lệ. |

Máy chủ BẮT BUỘC triển khai `server/discover`; client CÓ THỂ gọi phương thức này. Một số
ví dụ bên dưới thực hiện khám phá trước; đó là lựa chọn của các client này, không phải
quy tắc giao thức. Bước `first-request-without-discovery` trong
[bản ghi giao tiếp trên dây 3.17](../../../../03-GettingStarted/17-stateless-core/wire-transcript.json) chứng minh rằng
thứ tự còn lại cũng hoạt động với máy chủ thực.

Để thực hành tùy chọn với mã chạy cục bộ và quyền của tiến trình, hãy thử bài tập tra cứu mã bằng
[stdio của Python](./solution/python/code-lookup/README.md).
Bài tập sử dụng một kho mã tạm thời và không cần mô hình hay tài khoản đám mây.

### Client mẫu

Hãy xem client mẫu này:

### TypeScript

Client hoàn chỉnh này chạy từ `solution/typescript` sau `npm ci` và `npm run build`:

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

Client đã được đưa vào kho mã `for...in` in ra các chỉ mục tài nguyên, không phải tên
của chúng. Client không in chỉ mục tài nguyên nào nếu máy chủ không liệt kê
tài nguyên cụ thể nào; các mẫu được liệt kê riêng.

## Bài tập: Viết client

Như đã nói ở trên, hãy cùng tìm hiểu kỹ mã; nếu muốn, bạn cứ viết theo.
Chọn một ngôn ngữ. Các đoạn mã sau xây dựng dựa trên nhau; với Python,
hãy đặt các đoạn liệt kê và gọi bên trong khối đã kết nối `async with`
trước khi khối kết thúc. Các lời giải được liên kết cung cấp các tệp hoàn chỉnh.

### -1- Nhập thư viện

Nhập thư viện client và truyền tải. Với **stdio**, client khởi chạy một
máy chủ cục bộ và trao đổi thông điệp thông qua đầu vào và đầu ra tiêu chuẩn của nó.
Để kết nối với máy chủ được lưu trữ riêng, hãy xem
[HTTP truyền tải được](../06-http-streaming/README.md). Phương thức truyền tải HTTP+SSE cũ
không còn được khuyến nghị; đừng dùng nó cho các bản triển khai mới.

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

Với Java, bạn sẽ tạo client kết nối đến máy chủ MCP từ bài tập trước. Sử dụng cùng cấu trúc dự án Java Spring Boot như trong [Bắt đầu với Máy chủ MCP](../../../../03-GettingStarted/01-first-server/solution/java), tạo một lớp Java mới có tên `SDKClient` trong thư mục `src/main/java/com/microsoft/mcp/sample/client/` và thêm các lệnh nhập sau:

```java
import java.util.Map;
import io.modelcontextprotocol.modern.client.McpClient;
import io.modelcontextprotocol.modern.client.transport.HttpClientMcpTransport;
import io.modelcontextprotocol.modern.client.transport.McpClientTransport;
import io.modelcontextprotocol.modern.McpSchema.CallToolResult;
import io.modelcontextprotocol.modern.McpSchema.ListToolsResult;
```

#### Rust

Bạn cần thêm các phần phụ thuộc sau vào tệp `Cargo.toml` của mình.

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

Sau đó, bạn có thể nhập các thư viện cần thiết vào mã client.

```rust
use rmcp::{
    RmcpError,
    model::{CallToolRequestParams, ClientConfig, ProtocolVersion},
    service::{ClientLifecycleMode, ClientServiceExt},
    transport::{ConfigureCommandExt, TokioChildProcess},
};
use tokio::process::Command;
```

Tiếp theo, hãy khởi tạo client.

### -2- Khởi tạo client và phương thức truyền tải

Chúng ta cần tạo một phiên bản phương thức truyền tải và một phiên bản client:

#### TypeScript

Chỉ định rõ ràng phiên bản sửa đổi. `connect()` thực hiện `server/discover`; nếu máy chủ không cung cấp phiên bản này, thao tác sẽ thất bại thay vì âm thầm hạ cấp phiên bản.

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

Trong ví dụ này, `StdioServerParameters` xác định tiến trình máy chủ.
`main` kết nối client, gửi yêu cầu khám phá, xác thực phản hồi
và tiếp nhận các khả năng mà máy chủ công bố. Điểm vào chạy `main`
với `asyncio.run`.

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

Trong đoạn mã trên, chúng ta đã:

- Nhập các thư viện cần thiết.
- Tạo phương thức truyền tải stdio và tạo một client `mcpClient`. Đây là thành phần chúng ta sẽ dùng để liệt kê và gọi các tính năng trên Máy chủ MCP.

Đối số trỏ đến một tệp DLL máy chủ đã biên dịch. Hãy xây dựng
[dự án máy chủ](./solution/server/README.md) cùng thư mục trước khi chạy client này.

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

Trong đoạn mã trên, chúng ta đã:

- Tạo phương thức main để thiết lập phương thức truyền tải HTTP có thể truyền tải trỏ đến `http://localhost:8080`; phương thức này giao tiếp với điểm cuối MCP mặc định của máy chủ, `/mcp`.
- Tạo lớp client nhận phương thức truyền tải làm tham số hàm khởi tạo.
- Tạo một client đồng bộ từ gói `io.modelcontextprotocol.modern` của SDK chính thức và khám phá `2026-07-28`.
- Dùng `HttpClientMcpTransport` cho HTTP có thể truyền tải theo từng yêu cầu, không cần khởi tạo kiểu cũ hay phiên giao thức.

#### Rust

Client Rust có trong kho mã khởi chạy máy chủ từ `03-GettingStarted/01-first-server/solution/rust`. Client dùng khám phá với `2026-07-28` làm phiên bản ưu tiên duy nhất.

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

### -3- Liệt kê các tính năng của máy chủ

Giờ chúng ta có một client có thể kết nối khi chương trình chạy. Tuy nhiên, client chưa thực sự liệt kê các tính năng của máy chủ, vậy hãy làm điều đó tiếp theo:

#### TypeScript

Kiểm tra các tính năng mà máy chủ công bố:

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

Ở đây, chúng ta liệt kê các tài nguyên hiện có, `list_resources()` cùng các công cụ, `list_tools` và in chúng ra.

#### .NET

```csharp
Console.WriteLine("Listing tools");
var tools = await mcpClient.ListToolsAsync();
foreach (var tool in tools)
{
    Console.WriteLine($"Connected to server with tools: {tool.Name}");
}
```

Trên đây là ví dụ về cách liệt kê các công cụ trên máy chủ. Sau đó, chúng ta in tên của từng công cụ.

#### Java

```java
// List and demonstrate tools
ListToolsResult toolsList = client.tools().list();
System.out.println("Available Tools = " + toolsList);
```

Trong đoạn mã trên, chúng ta đã:

- Gọi `client.tools().list()` để lấy các công cụ của máy chủ.
- Nhận được một `ListToolsResult` chứa thông tin về tất cả công cụ, bao gồm tên, mô tả và lược đồ đầu vào của chúng.

Giao thức không còn định nghĩa `ping`. Khi cần kiểm tra khả năng hỗ trợ phiên bản hoặc các khả năng, hãy gọi `server/discover`.

Tuyệt, giờ chúng ta đã thu thập được tất cả tính năng. Vậy khi nào thì dùng chúng? Client này khá đơn giản, nghĩa là chúng ta cần gọi rõ ràng các tính năng khi muốn dùng. Trong chương tiếp theo, chúng ta sẽ tạo một client nâng cao hơn, có quyền truy cập vào mô hình ngôn ngữ lớn riêng (LLM). Còn bây giờ, hãy xem cách gọi các tính năng trên máy chủ:

#### Rust

Trong hàm `main` , sau khi kết nối client, hãy đọc thông tin máy chủ và liệt kê một số tính năng của máy chủ. Không có bước `initialize` bắt tay; mỗi yêu cầu đều mang siêu dữ liệu giao thức riêng.

```rust
let server_info = client.peer_info();
println!("Server info: {:?}", server_info);

// List tools
let tools = client.list_tools(Default::default()).await?;
println!("Available tools: {:?}", tools);
```

### -4- Gọi các tính năng

Để gọi các tính năng, chúng ta cần đảm bảo chỉ định đúng đối số và trong một số trường hợp là tên của tính năng cần gọi.

#### TypeScript

Đọc lời chào, lấy lời nhắc đánh giá và gọi phép cộng:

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

Trong đoạn mã trên, chúng ta đã:

- Gọi một tài nguyên có tên `greeting` bằng `read_resource`.
- Gọi một công cụ có tên `add` bằng `call_tool`.

#### .NET

1. Hãy thêm một ít mã để gọi công cụ:

  ```csharp
  var result = await mcpClient.CallToolAsync(
      "add",
      new Dictionary<string, object?>() { ["a"] = 1, ["b"] = 3  },
      cancellationToken:CancellationToken.None);
  ```

1. Để in kết quả, hãy dùng đoạn mã sau để xử lý:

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

Trong đoạn mã trên, chúng ta đã:

- Gọi các công cụ máy tính bằng `client.tool(...).arguments(...).call()` builder của SDK hiện đại.
- Mỗi lần gọi công cụ đều chỉ định tên công cụ và một `Map` đối số chứa các đối số cần thiết cho công cụ đó.
- Các công cụ trên máy chủ yêu cầu tên tham số cụ thể (chẳng hạn như "a", "b" cho các phép toán).
- Kết quả được trả về dưới dạng các đối tượng `CallToolResult` chứa phản hồi từ máy chủ.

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

### -5- Chạy client

Để chạy client, hãy nhập lệnh sau trong terminal:

#### TypeScript

Từ `solution/typescript`, hãy chạy:

```sh
npm ci
npm run build
npm run client
```

Client khởi chạy máy chủ `build/index.js` cùng thư mục; không cần mở terminal riêng cho máy chủ.

#### Python

Từ `solution/python`, làm theo
[hướng dẫn thiết lập](./solution/python/README.md)rồi chạy:

```sh
python client.py
```

#### .NET

Hãy xây dựng [dự án máy chủ](./solution/server/README.md)cùng thư mục, rồi chạy
client từ `solution/dotnet`:

```sh
dotnet run
```

#### Java

Trước tiên, hãy đảm bảo máy chủ MCP đang chạy trên `http://localhost:8080`. Sau đó chạy client:

```bash
# Build you project
./mvnw clean compile

# Run the client
./mvnw exec:java -Dexec.mainClass="com.microsoft.mcp.sample.client.SDKClient"
```

Ngoài ra, bạn có thể chạy toàn bộ dự án client được cung cấp trong thư mục lời giải `03-GettingStarted\02-client\solution\java`:

```bash
# Navigate to the solution directory
cd 03-GettingStarted/02-client/solution/java

# Build and run the JAR
./mvnw clean package
java -jar target/calculator-client-0.0.1-SNAPSHOT.jar
```

#### Rust

Từ `solution/rust`, làm theo
[hướng dẫn thiết lập Rust](./solution/rust/README.md)rồi chạy:

```bash
cargo fmt
cargo run
```

## Bài tập

Trong bài tập này, bạn sẽ vận dụng những gì đã học về cách tạo client để tự tạo một client của riêng mình.

Đây là một máy chủ bạn có thể dùng; hãy gọi máy chủ bằng mã client của mình và thử thêm tính năng để máy chủ thú vị hơn.

### TypeScript

Dùng máy chủ hiện tại này cho bài tập. Thêm một công cụ khác, rồi mở rộng client đã ghim phiên bản để gọi công cụ đó:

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

Xem các ví dụ chính thức về cách thêm [lời nhắc](https://github.com/modelcontextprotocol/csharp-sdk/tree/main/samples/EverythingServer.Core/Prompts) và [tài nguyên](https://github.com/modelcontextprotocol/csharp-sdk/tree/main/samples/EverythingServer.Core/Resources).

Ngoài ra, hãy xem liên kết này để biết cách gọi [lời nhắc và tài nguyên](https://github.com/modelcontextprotocol/csharp-sdk/tree/main/src/ModelContextProtocol.Core/Client).

### Rust

Trong [phần trước](../../../../03-GettingStarted/01-first-server), bạn đã học cách tạo một máy chủ MCP đơn giản bằng Rust. Bạn có thể tiếp tục phát triển máy chủ đó hoặc xem liên kết này để tìm thêm ví dụ về máy chủ MCP viết bằng Rust: [Ví dụ về Máy chủ MCP](https://github.com/modelcontextprotocol/rust-sdk/tree/main/examples/servers)

## Lời giải

Thư mục **lời giải** chứa các client dành riêng cho từng ngôn ngữ. Một số client khởi chạy máy chủ
cục bộ, trong khi client Java kết nối với máy chủ đang chạy riêng.
Các khả năng và cách thiết lập khác nhau; hãy làm theo README dành cho ngôn ngữ của bạn.

### 📁 Cấu trúc lời giải

Chọn một ngôn ngữ trong [mục lục lời giải](./solution/README.md). Mỗi lời giải
có các tệp dự án và hướng dẫn thiết lập riêng. Thư mục `solution/server` chứa
một máy chủ .NET bổ sung.

### 🚀 Nội dung của từng lời giải

Mỗi lời giải dành riêng cho một ngôn ngữ đều có dự án hoặc tập lệnh cùng README
với hướng dẫn thiết lập và chạy.

### 📖 Sử dụng các lời giải

Làm theo README của ngôn ngữ đã chọn để cài đặt phần phụ thuộc, xây dựng và chạy
client. **Đầu ra ví dụ TypeScript** bao gồm một đối tượng lời nhắc và một lời chào
mẫu, văn bản tài nguyên và kết quả của công cụ. Ví dụ:

```text
Prompt:  { type: 'text', text: 'Please review this code:\n\nconsole.log("hello");' }
Resource template:  greeting
Resource:  Hello, hello!
Tool result:  { _meta: ..., content: [ { type: 'text', text: '9' } ] }
```

Để xem tài liệu đầy đủ và hướng dẫn từng bước, hãy xem: **[📖 Tài liệu về giải pháp](./solution/README.md)**

## 🎯 Các ví dụ hoàn chỉnh

Các ví dụ độc lập này minh họa những thao tác khác nhau của client. Chúng không
đều triển khai cùng một tính năng hoặc sử dụng cùng một phương thức truyền tải.

### Các ví dụ hoàn chỉnh hiện có

| Ngôn ngữ | Tệp | Mô tả |
|----------|------|-------------|
| **Java** | [`client_example_java.java`](../../../../03-GettingStarted/02-client/client_example_java.java) | Client Java sử dụng HTTP dạng luồng |
| **C#** | [`client_example_csharp.cs`](../../../../03-GettingStarted/02-client/client_example_csharp.cs) | Client C hoàn chỉnh# sử dụng phương thức truyền tải stdio và tự động khởi chạy máy chủ |
| **TypeScript** | [`client_example_typescript.ts`](../../../../03-GettingStarted/02-client/client_example_typescript.ts) | Client TypeScript minh họa các công cụ, tài nguyên và lời nhắc |
| **Python** | [`client_example_python.py`](../../../../03-GettingStarted/02-client/client_example_python.py) | Client Python bất đồng bộ, lần theo các con trỏ phân trang để liệt kê mọi công cụ hiện có |
| **Rust** | [`solution/rust/README.md`](./solution/rust/README.md) | Client Rust hiện tại sử dụng Tokio cho các thao tác bất đồng bộ |

**Nội dung thay thế:** Mục liệt kê Rust trùng lặp đã bị xóa vì sử dụng
vòng đời cũ và đường dẫn máy chủ ngang hàng không tồn tại. Hãy dùng
[giải pháp Rust](./solution/rust/README.md), sử dụng cơ chế khám phá hiện đại.
Xem [nhật ký thay đổi ngày 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28/changelog)
để biết về quy trình bắt tay đã bị xóa.

### Bắt đầu với các ví dụ hoàn chỉnh

1. **Chọn ngôn ngữ bạn muốn** từ bảng ở trên
2. **Xem lại tệp ví dụ hoàn chỉnh** để hiểu toàn bộ cách triển khai
3. **Chạy ví dụ** bằng [`complete_examples.md`](./complete_examples.md)
   hoặc hướng dẫn giải pháp Rust
4. **Sửa đổi và mở rộng** ví dụ cho trường hợp sử dụng cụ thể của bạn

Để biết tài liệu chi tiết về cách chạy và tùy chỉnh các ví dụ này, hãy xem: **[📖 Tài liệu về các ví dụ hoàn chỉnh](./complete_examples.md)**

### 💡 Giải pháp so với ví dụ hoàn chỉnh

| **Thư mục giải pháp** | **Các ví dụ hoàn chỉnh** |
|--------------------|--------------------- |
| Cấu trúc dự án đầy đủ với các tệp build | Triển khai trong một tệp duy nhất |
| Có thể chạy ngay với các phần phụ thuộc | Các ví dụ mã tập trung |
| Dự án dành riêng cho từng ngôn ngữ | Tài liệu tham khảo phục vụ học tập |
| Bộ công cụ dành riêng cho từng ngôn ngữ | So sánh giữa các ngôn ngữ |

Cả hai cách tiếp cận đều hữu ích - hãy dùng **thư mục giải pháp** cho các dự án hoàn chỉnh và **các ví dụ hoàn chỉnh** để học tập và tham khảo.

## Điểm chính cần ghi nhớ

Sau đây là những điểm chính cần ghi nhớ trong chương này về các client:

- Có thể được dùng để khám phá và gọi các tính năng trên máy chủ.
- Có thể khởi chạy máy chủ cùng lúc với chính nó khởi động (như trong chương này) nhưng client cũng có thể kết nối với các máy chủ đang chạy.
- Là một cách tuyệt vời để thử các khả năng của máy chủ bên cạnh những lựa chọn khác như Inspector, như đã mô tả trong chương trước.

## Kiểm tra mức độ hiểu bài

Tại sao phải liệt kê các công cụ trước khi gọi một công cụ? Danh sách cho client biết những công cụ nào
đang có và mỗi công cụ yêu cầu đầu vào nào.

## Tài nguyên bổ sung

- [Xây dựng client trong MCP](https://modelcontextprotocol.io/quickstart/client)

## Mẫu

- [Máy tính Java](../samples/java/calculator/README.md)
- [Máy tính .NET](../../../../03-GettingStarted/samples/csharp)
- [Máy tính JavaScript](../samples/javascript/README.md)
- [Máy tính TypeScript](../samples/typescript/README.md)
- [Máy tính Python](../../../../03-GettingStarted/samples/python)
- [Máy tính Rust](../../../../03-GettingStarted/samples/rust)

## Tiếp theo là gì

- Tiếp theo: [Tạo client bằng LLM](../03-llm-client/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Tuyên bố miễn trừ trách nhiệm**:
Tài liệu này đã được dịch bằng dịch vụ dịch thuật AI [Co-op Translator](https://github.com/Azure/co-op-translator). Mặc dù chúng tôi cố gắng đảm bảo độ chính xác, xin lưu ý rằng bản dịch tự động có thể chứa lỗi hoặc sai sót. Tài liệu gốc bằng ngôn ngữ gốc nên được coi là nguồn tin chính thức. Đối với thông tin quan trọng, nên sử dụng dịch vụ dịch thuật chuyên nghiệp bởi con người. Chúng tôi không chịu trách nhiệm về bất kỳ hiểu lầm hoặc giải thích sai nào phát sinh từ việc sử dụng bản dịch này.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->