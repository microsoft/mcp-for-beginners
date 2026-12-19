# Máy chủ MCP với truyền tải stdio

Bài học này hướng đến [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Cấp độ:** Người mới bắt đầu. **Thời lượng dự kiến:** 45–90 phút, chưa tính thời gian thiết lập.
**Điều kiện tiên quyết:** [Máy chủ đầu tiên của bạn](../01-first-server/README.md).

**Lộ trình:** [Trước: VS Code](../04-vscode/README.md) |
[Tiếp theo: Streamable HTTP](../06-http-streaming/README.md).

Dùng **stdio** khi máy khách khởi chạy một tiến trình máy chủ cục bộ. Dùng
**Streamable HTTP** cho máy chủ được lưu trữ riêng, có xác thực
và các biện pháp kiểm soát bảo mật HTTP. Không phương thức truyền tải nào an toàn hơn
hoặc nhanh hơn trong mọi trường hợp; hãy chọn theo ranh giới triển khai của bạn.

Phương thức truyền tải stdio chuyển các thông điệp MCP qua đầu vào và đầu ra tiêu chuẩn
của tiến trình con. Phương thức truyền tải HTTP+SSE cũ đã lỗi thời; điều đó không có nghĩa là
các phản hồi SSE trong Streamable HTTP hiện tại cũng lỗi thời.

## Tổng quan

Bài học này trình bày cách xây dựng và sử dụng Máy chủ MCP bằng phương thức truyền tải stdio.

## Mục tiêu học tập

Sau khi hoàn thành bài học này, bạn sẽ có thể:

- Xây dựng Máy chủ MCP bằng phương thức truyền tải stdio.
- Gỡ lỗi Máy chủ MCP bằng Inspector.
- Sử dụng Máy chủ MCP bằng Visual Studio Code.
- Chọn stdio cho tiến trình cục bộ do máy khách quản lý và HTTP cho máy chủ được lưu trữ.


## Phương thức truyền tải stdio - Cách hoạt động

Phương thức truyền tải stdio là một trong hai phương thức truyền tải tiêu chuẩn trong Đặc tả MCP
`2026-07-28`. Cách thức hoạt động như sau:

- **Giao tiếp đơn giản**: Máy chủ đọc thông điệp JSON-RPC từ đầu vào tiêu chuẩn (`stdin`) và gửi thông điệp đến đầu ra tiêu chuẩn (`stdout`).
- **Dựa trên tiến trình**: Máy khách khởi chạy máy chủ MCP dưới dạng tiến trình con.
- **Định dạng thông điệp**: Thông điệp là các yêu cầu, thông báo hoặc phản hồi JSON-RPC riêng lẻ, được phân tách bằng ký tự xuống dòng.
- **Ghi nhật ký**: Máy chủ CÓ THỂ ghi các chuỗi UTF-8 vào đầu ra lỗi tiêu chuẩn (`stderr`) để ghi nhật ký.

### Yêu cầu chính:
- Thông điệp PHẢI được phân tách bằng ký tự xuống dòng và KHÔNG ĐƯỢC chứa ký tự xuống dòng bên trong
- Máy chủ KHÔNG ĐƯỢC ghi bất kỳ nội dung nào vào `stdout` nếu nội dung đó không phải là thông điệp MCP hợp lệ
- Máy khách KHÔNG ĐƯỢC ghi bất kỳ nội dung nào vào `stdin` của máy chủ nếu nội dung đó không phải là thông điệp MCP hợp lệ

### TypeScript

Ví dụ [TypeScript](#typescript-stdio-server-example) sử dụng cách triển khai phục vụ hiện đại thay vì kết nối bắt tay kiểu cũ.
thay vì một kết nối bắt tay kiểu cũ.

### Python

Bài thực hành [Python](#step-1-create-a-basic-stdio-server) tạo một `MCPServer`
(được gọi là `FastMCP` trong SDK 1.x), đăng ký công cụ bằng decorator và khởi chạy
phương thức truyền tải stdio với `server.run(transport="stdio")`.

### .NET

Đoạn này cấu hình phương thức truyền tải; ví dụ hoàn chỉnh bên dưới cũng
định nghĩa lớp `Tools` .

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

Không giống các máy chủ sử dụng phương thức truyền tải HTTP+SSE kiểu cũ, máy chủ stdio:

- Không cần thiết lập máy chủ web hoặc các điểm cuối HTTP
- Được máy khách khởi chạy dưới dạng tiến trình con
- Giao tiếp qua các luồng stdin/và stdout
- Dễ triển khai và gỡ lỗi hơn

## Bài tập: Tạo máy chủ stdio

Để tạo máy chủ, chúng ta cần lưu ý hai điều:

- Máy khách khởi chạy máy chủ dưới dạng tiến trình con và giao tiếp với máy chủ qua stdin/và stdout, vì vậy không cần máy chủ web hoặc điểm cuối HTTP.
- stdout được dành riêng cho thông điệp JSON-RPC, do đó mọi nhật ký phải được ghi vào stderr.

## Bài thực hành: Tạo máy chủ MCP stdio đơn giản

Trong bài thực hành này, hãy tạo một máy chủ stdio cục bộ với các công cụ mà máy khách MCP có thể gọi.

### Điều kiện tiên quyết

- Python 3.10 trở lên
- MCP Python SDK: `pip install "mcp[cli]>=2.3.0,<3"`
- Hiểu biết cơ bản về lập trình bất đồng bộ

## Các điểm khác biệt chính so với phương thức SSE đã lỗi thời

Ở đây, phương thức đã lỗi thời là phương thức truyền tải HTTP+SSE kiểu cũ, không phải
định dạng phản hồi SSE được Streamable HTTP sử dụng.

**Phương thức truyền tải Stdio (Tiêu chuẩn hiện hành):**

- Mô hình tiến trình con đơn giản - máy khách khởi chạy máy chủ dưới dạng tiến trình con
- Giao tiếp qua stdin/và stdout bằng thông điệp JSON-RPC
- Không cần thiết lập máy chủ HTTP
- Không cần bộ lắng nghe mạng cho tiến trình máy chủ cục bộ
- Dễ gỡ lỗi và phát triển hơn

**Phương thức truyền tải HTTP+SSE** (đã lỗi thời kể từ
[MCP 2025-03-26](https://modelcontextprotocol.io/specification/2025-03-26/basic/transports#backwards-compatibility)):

- Cần máy chủ HTTP với các điểm cuối SSE
- Thiết lập phức tạp hơn, cần hạ tầng máy chủ web
- Cần cân nhắc thêm về bảo mật cho các điểm cuối HTTP
- Hiện đã được thay thế bằng Streamable HTTP cho các tình huống dựa trên web

### Tạo máy chủ bằng phương thức truyền tải stdio

Để tạo máy chủ stdio, chúng ta cần:

1. **Nhập các thư viện cần thiết** - Cần các thành phần máy chủ MCP và phương thức truyền tải stdio
2. **Tạo một thực thể máy chủ** - Định nghĩa máy chủ cùng các khả năng của nó
3. **Định nghĩa công cụ** - Thêm chức năng muốn cung cấp
4. **Thiết lập phương thức truyền tải** - Cấu hình giao tiếp stdio
5. **Chạy máy chủ** - Khởi động máy chủ và xử lý thông điệp

Hãy cùng xây dựng từng bước:

### Bước 1: Tạo máy chủ stdio cơ bản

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

### Bước 2: Thêm các công cụ khác

Thêm các hàm này vào `server.py` trước khối `if __name__ == "__main__"`
. Nếu không, máy chủ sẽ khởi động trước khi các hàm được đăng ký.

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

### Bước 3: Chạy máy chủ

Lưu mã dưới tên `server.py` và chạy từ dòng lệnh:

```bash
python server.py
```

Máy chủ sẽ khởi động và chờ dữ liệu đầu vào từ stdin. Máy chủ giao tiếp bằng thông điệp JSON-RPC qua phương thức truyền tải stdio.

### Bước 4: Kiểm thử bằng Inspector

Bạn có thể kiểm thử máy chủ bằng MCP Inspector:

1. Khởi động Inspector: `npx @modelcontextprotocol/inspector@2.18.0 python server.py`
2. Chọn **kỷ nguyên giao thức hiện đại** và kết nối với máy chủ
3. Kiểm thử các công cụ bạn đã tạo

## Gỡ lỗi máy chủ stdio

### Sử dụng MCP Inspector

MCP Inspector là công cụ hữu ích để gỡ lỗi và kiểm thử máy chủ MCP. Sau đây là cách dùng công cụ này với máy chủ stdio:

1. **Chạy Inspector**:
   ```bash
   npx @modelcontextprotocol/inspector@2.18.0 python server.py
   ```

2. **Chọn chế độ giao thức hiện đại và kết nối**, sau đó kiểm thử máy chủ:
   - Xem các khả năng của máy chủ
   - Kiểm thử công cụ với các tham số khác nhau
   - Theo dõi thông điệp JSON-RPC
   - Gỡ lỗi sự cố kết nối

Nếu kho npm của bạn không cung cấp Inspector 2.18.0, hãy xem
[phương án tự biên dịch từ mã nguồn CLI](../13-mcp-inspector/README.md#installation).

### Sử dụng VS Code

Inspector khởi chạy tiến trình máy chủ riêng. Lệnh chạy gỡ lỗi VS Code riêng
sẽ khởi động một tiến trình khác, vì vậy các điểm ngắt của lệnh đó sẽ không theo dõi
máy chủ của Inspector. Hãy dùng nhật ký stderr hoặc gắn trình gỡ lỗi vào tiến trình do
máy khách khởi chạy.

### Một số mẹo gỡ lỗi thường gặp

- Dùng `stderr` để ghi nhật ký - tuyệt đối không ghi vào `stdout` vì nơi này được dành riêng cho thông điệp MCP
- Đảm bảo mọi thông điệp JSON-RPC đều được phân tách bằng ký tự xuống dòng
- Trước tiên hãy kiểm thử bằng các công cụ đơn giản rồi mới thêm chức năng phức tạp
- Dùng Inspector để xác minh định dạng thông điệp

<!-- markdownlint-disable-next-line MD033 -->
<a id="consuming-your-stdio-server-in-vs-code"></a>

## Kết nối máy chủ stdio với Claude Desktop

Sau khi xây dựng máy chủ MCP stdio, bạn có thể kết nối máy chủ đó với Claude Desktop
như một máy chủ riêng, nếu máy khách MCP của ứng dụng hỗ trợ phiên bản giao thức của máy chủ.
Đối với VS Code có Copilot, hãy làm theo
[bài học về VS Code](../04-vscode/README.md) thay vào đó.

### Cấu hình

1. **Thêm mục máy chủ MCP** vào `%APPDATA%\Claude\claude_desktop_config.json`
   (Windows) hoặc `~/Library/Application Support/Claude/claude_desktop_config.json`
   (Mac). Tạo tệp nếu tệp chưa tồn tại và giữ nguyên các mục hiện có.
   Thay đường dẫn mẫu bằng đường dẫn tuyệt đối đến máy chủ của bạn:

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

   Đặt `command` thành tệp thực thi Python trong môi trường mà bạn
   đã cài đặt các phần phụ thuộc của máy chủ. Với đường dẫn Windows, hãy escape dấu gạch chéo ngược
   thành `\\` trong JSON.

2. **Khởi động lại Claude**: Đóng rồi mở lại Claude để tải cấu hình máy chủ mới.

3. **Kiểm thử kết nối**: Bắt đầu cuộc trò chuyện với Claude và thử dùng các công cụ của máy chủ:
   - "Bạn có thể chào tôi bằng công cụ chào hỏi không?"
   - "Tính tổng của 15 và 27"
   - "Thông tin máy chủ là gì?"

### Ví dụ máy chủ stdio TypeScript

Phần mã nguồn [TypeScript](solution/typescript/README.md) được đưa vào kho này triển khai bốn công cụ. Điểm vào hoàn chỉnh như sau:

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

### Ví dụ máy chủ stdio .NET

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

## Tóm tắt

Trong bài học đã cập nhật này, bạn đã học cách:

- Xây dựng máy chủ MCP cục bộ bằng phương thức truyền tải hiện hành **stdio**
- Phân biệt phương thức truyền tải HTTP+SSE đã lỗi thời với stdio và Streamable HTTP
- Tạo công cụ mà máy khách MCP có thể gọi
- Gỡ lỗi máy chủ bằng MCP Inspector
- Tích hợp máy chủ stdio với VS Code và Claude

Stdio tránh mở bộ lắng nghe HTTP cho tiến trình con cục bộ. Phương thức này không
thay thế yêu cầu về phân quyền, thiết kế công cụ an toàn hoặc phương thức truyền tải HTTP hiện đại cho
các triển khai từ xa.


## Bài tập: Kiểm thử máy chủ stdio

Giờ bạn đã xây dựng máy chủ stdio, hãy kiểm thử để đảm bảo máy chủ hoạt động chính xác.

### Điều kiện tiên quyết

1. Có sẵn Node.js và npm để dùng Inspector 2.18.0.
2. Lưu mã máy chủ dưới tên `server.py`.

### Kiểm thử bằng Inspector

1. **Khởi động Inspector cùng máy chủ**:
   ```bash
   npx @modelcontextprotocol/inspector@2.18.0 python server.py
   ```

2. **Mở giao diện web**, chọn chế độ giao thức hiện đại rồi kết nối.

3. **Kiểm thử các công cụ**: 
   - Thử công cụ `get_greeting` với các tên khác nhau
   - Kiểm thử công cụ `calculate_sum` với nhiều số khác nhau
   - Gọi công cụ `get_server_info` để xem siêu dữ liệu máy chủ

4. **Theo dõi giao tiếp**: Inspector hiển thị các thông điệp JSON-RPC được trao đổi giữa máy khách và máy chủ.

### Những gì bạn sẽ thấy

Khi máy chủ khởi động chính xác, bạn sẽ thấy:
- Các khả năng của máy chủ được liệt kê trong Inspector
- Các công cụ sẵn sàng để kiểm thử
- Các lượt trao đổi thông điệp JSON-RPC thành công
- Phản hồi của công cụ được hiển thị trong giao diện

### Sự cố thường gặp và cách khắc phục

**Máy chủ không khởi động:**
- Kiểm tra xem tất cả phần phụ thuộc đã được cài đặt chưa: `pip install "mcp[cli]>=2.3.0,<3"`
- Xác minh cú pháp Python và thụt lề
- Tìm thông báo lỗi trong bảng điều khiển

**Không thấy công cụ:**
- Đảm bảo có các decorator `@server.tool()` trong mã
- Kiểm tra các hàm công cụ được định nghĩa trước `main()`
- Xác minh máy chủ được cấu hình đúng

**Sự cố kết nối:**
- Đảm bảo máy chủ sử dụng đúng phương thức truyền tải stdio
- Kiểm tra xem có tiến trình khác gây cản trở không
- Xác minh cú pháp lệnh Inspector

## Bài tập

Thêm một công cụ cục bộ vào máy chủ và kiểm thử với nhiều đầu vào. Nếu bạn
chọn gọi API bên ngoài, hãy tránh gửi dữ liệu nhạy cảm và coi phản hồi của API
là dữ liệu không đáng tin cậy.
## Lời giải

[Lời giải](./solution/README.md) Sau đây là một lời giải khả thi với mã hoạt động được.

## Điểm chính cần ghi nhớ

Những điểm chính cần ghi nhớ từ chương này là:

- Phương thức truyền tải stdio là cơ chế được khuyến nghị cho máy chủ MCP cục bộ.
- Phương thức truyền tải stdio cho phép máy chủ và máy khách MCP giao tiếp liền mạch bằng các luồng đầu vào và đầu ra tiêu chuẩn.
- Bạn có thể dùng cả Inspector lẫn Visual Studio Code để trực tiếp sử dụng máy chủ stdio, giúp việc gỡ lỗi và tích hợp trở nên đơn giản.

## Kiểm tra mức độ hiểu bài

Máy chủ stdio nên ghi nhật ký chẩn đoán ở đâu? Dùng stderr; stdout truyền tải
thông điệp MCP đến máy khách.

## Mã mẫu 

- [Máy tính Java](../samples/java/calculator/README.md)
- [Máy tính .NET](../../../../03-GettingStarted/samples/csharp)
- [Máy tính JavaScript](../samples/javascript/README.md)
- [Máy tính TypeScript](../samples/typescript/README.md)
- [Máy tính Python](../../../../03-GettingStarted/samples/python) 

## Tiếp theo là gì

Giờ bạn đã học cách xây dựng máy chủ MCP với phương thức truyền tải stdio, bạn có thể tìm hiểu các chủ đề nâng cao hơn:

- **Tiếp theo**: [Truyền phát HTTP với MCP (Streamable HTTP)](../06-http-streaming/README.md) - Tìm hiểu phương thức truyền tải được hỗ trợ còn lại dành cho máy chủ từ xa
- **Nâng cao**: [Các phương pháp bảo mật MCP tốt nhất](../../02-Security/README.md) - Triển khai bảo mật cho máy chủ MCP
- **Môi trường thực tế**: [Chiến lược triển khai](../09-deployment/README.md) - Triển khai máy chủ để sử dụng trong môi trường thực tế

## Tài nguyên bổ sung

- [SSE](https://developer.mozilla.org/en-US/docs/Web/API/Server-sent_events)
- [MCP Specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28/) - Đặc tả hiện hành
- [Tài liệu MCP SDK](https://github.com/modelcontextprotocol) - Tài liệu tham khảo SDK cho mọi ngôn ngữ
- [Ví dụ từ cộng đồng](../../06-CommunityContributions/README.md) - Thêm ví dụ về máy chủ từ cộng đồng

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Tuyên bố miễn trừ trách nhiệm**:
Tài liệu này đã được dịch bằng dịch vụ dịch thuật AI [Co-op Translator](https://github.com/Azure/co-op-translator). Mặc dù chúng tôi cố gắng đảm bảo độ chính xác, xin lưu ý rằng bản dịch tự động có thể chứa lỗi hoặc sai sót. Tài liệu gốc bằng ngôn ngữ gốc nên được coi là nguồn tin chính thức. Đối với thông tin quan trọng, nên sử dụng dịch vụ dịch thuật chuyên nghiệp bởi con người. Chúng tôi không chịu trách nhiệm về bất kỳ hiểu lầm hoặc giải thích sai nào phát sinh từ việc sử dụng bản dịch này.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->