# HTTP có thể truyền luồng với Model Context Protocol (MCP)

Bài học này áp dụng cho [Đặc tả MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Cấp độ:** Người mới bắt đầu. **Thời lượng dự kiến:** 45–90 phút, không bao gồm thời gian thiết lập.
**Điều kiện tiên quyết:** [Giao vận stdio](../05-stdio-server/README.md) và
kiến thức cơ bản về HTTP.

**Lộ trình:** [Trước: giao vận stdio](../05-stdio-server/README.md) |
[Tiếp theo: MCP Inspector](../13-mcp-inspector/README.md).

Bài học này giới thiệu tính năng truyền luồng bằng Streamable HTTP. Các ví dụ cục bộ sử dụng
HTTP trên loopback; triển khai từ xa cần HTTPS, cơ chế ủy quyền phù hợp
và các biện pháp kiểm soát mạng. Bạn sẽ tìm hiểu về giao vận, thông báo tiến độ và
quá trình chuyển đổi từ giao vận HTTP+SSE cũ.

## Bạn sẽ học được

- Chọn giữa stdio và Streamable HTTP cho một triển khai.
- Giải thích thông báo tiến độ trong phạm vi từng yêu cầu.
- Chạy ví dụ HTTP cục bộ và xác định các biện pháp kiểm soát cần thiết khi triển khai từ xa.

> [!NOTE]
> Các giải pháp có trong kho mã nhắm đến **Đặc tả MCP `2026-07-28`**.
> Các yêu cầu Streamable HTTP hiện tại đều tự chứa
> các yêu cầu POST có `MCP-Protocol-Version` và `Mcp-Method` header, cùng với
> `Mcp-Name` khi cần. Xem
> [Có gì thay đổi trong MCP: Đặc tả 2026-07-28](../../01-CoreConcepts/mcp-2026-07-28.md)
> trước khi dùng các ví dụ này trong một phần triển khai mới.

## Cơ chế giao vận và truyền luồng trong MCP

Phần này tìm hiểu các cơ chế giao vận khác nhau có trong MCP và vai trò của chúng trong việc hỗ trợ khả năng truyền luồng để giao tiếp thời gian thực giữa máy khách và máy chủ.

### Cơ chế giao vận là gì?

Cơ chế giao vận xác định cách trao đổi dữ liệu giữa máy khách và máy chủ. MCP hỗ trợ nhiều loại giao vận để đáp ứng các môi trường và yêu cầu khác nhau:

- **stdio**: Đầu vào tiêu chuẩn/và đầu ra tiêu chuẩn, phù hợp với các công cụ cục bộ và dựa trên CLI. Đơn giản nhưng không phù hợp với web hoặc đám mây.
- **HTTP+SSE**: Giao vận từ xa cũ, đã bị phản đối trong MCP `2025-03-26`
    và được thay thế bằng Streamable HTTP. Không dùng cho các bản triển khai mới.
- **Streamable HTTP**: Giao vận truyền luồng hiện đại dựa trên HTTP, hỗ trợ thông báo và khả năng mở rộng tốt hơn. Được khuyến nghị cho hầu hết các trường hợp sản xuất và đám mây.

### Bảng so sánh

Hãy xem bảng so sánh bên dưới để hiểu sự khác biệt giữa các cơ chế giao vận này:

| Giao vận | Trạng thái | Thông báo | Cách sử dụng điển hình |
|---|---|---|---|
| stdio | Hiện hành | Có | Tiến trình con cục bộ |
| HTTP+SSE | Đã bị phản đối | Có | Các bản triển khai từ xa cũ |
| Streamable HTTP | Hiện hành | Có | Máy chủ từ xa và trên đám mây |

> **Mẹo:** Việc chọn giao vận phù hợp ảnh hưởng đến hiệu năng, khả năng mở rộng và trải nghiệm người dùng. **Streamable HTTP** được khuyến nghị cho các ứng dụng hiện đại, có khả năng mở rộng và sẵn sàng cho đám mây.

Các giao vận tiêu chuẩn là stdio và Streamable HTTP. HTTP+SSE chỉ xuất hiện trong
các ví dụ cũ.

## Truyền luồng: Khái niệm và lý do

Hiểu các khái niệm cơ bản và lý do đằng sau việc truyền luồng là điều thiết yếu để triển khai các hệ thống giao tiếp thời gian thực hiệu quả.

**Truyền luồng** là một kỹ thuật trong lập trình mạng cho phép gửi và nhận dữ liệu theo các phần nhỏ, dễ quản lý hoặc dưới dạng một chuỗi sự kiện, thay vì chờ toàn bộ phản hồi sẵn sàng. Điều này đặc biệt hữu ích cho:

- Tệp hoặc tập dữ liệu lớn.
- Cập nhật theo thời gian thực (ví dụ: trò chuyện, thanh tiến độ).
- Các phép tính chạy lâu mà bạn muốn cập nhật cho người dùng.

Sau đây là những điều bạn cần biết về truyền luồng ở mức tổng quan:

- Dữ liệu được phân phối dần dần, không phải cùng lúc.
- Máy khách có thể xử lý dữ liệu ngay khi dữ liệu đến.
- Giảm độ trễ cảm nhận được và cải thiện trải nghiệm người dùng.

### Tại sao nên dùng truyền luồng?

Các lý do sử dụng truyền luồng như sau:

- Người dùng nhận được phản hồi ngay lập tức, không phải đợi đến cuối
- Hỗ trợ các ứng dụng thời gian thực và giao diện người dùng phản hồi nhanh
- Sử dụng tài nguyên mạng và tính toán hiệu quả hơn

### Ví dụ: truyền luồng HTTP tổng quát và MCP hiện tại

Ví dụ Python sử dụng MCP hiện tại. Phần so sánh ngắn với Java WebFlux
bên dưới là HTTP tổng quát, **không phải một bản triển khai MCP**: điểm cuối GET của nó
không triển khai khám phá, công cụ hoặc siêu dữ liệu yêu cầu. Để có các bản triển khai
MCP Java hiện tại hoàn chỉnh, hãy dùng [hướng dẫn về máy chủ và máy khách](solution/java/README.md),
có báo cáo tiến độ trong `calculate` lần gọi công cụ.

#### Python

**Máy chủ (Python, sử dụng ứng dụng HTTP MCP chính thức):**

```python
"""Stateless MCP Streamable HTTP with request-scoped progress."""

import asyncio

from mcp.server import MCPServer
from mcp.server.mcpserver import Context
from mcp.server.transport_security import TransportSecuritySettings

mcp = MCPServer("File processing")
security = TransportSecuritySettings(
    enable_dns_rebinding_protection=True,
    allowed_hosts=["127.0.0.1:*", "localhost:*"],
    allowed_origins=["http://127.0.0.1:*", "http://localhost:*"],
)


@mcp.tool()
async def process_files(message: str, ctx: Context) -> dict[str, object]:
    """Simulate processing three files and stream increasing progress."""
    files = [f"file_{index}.txt" for index in range(1, 4)]
    for completed, name in enumerate(files, 1):
        await asyncio.sleep(0.05)
        await ctx.report_progress(completed, total=len(files), message=f"Processed {name}")
    return {"files": files, "message": message}


app = mcp.streamable_http_app(
    stateless_http=True, transport_security=security, host="127.0.0.1",
)


if __name__ == "__main__":
    import uvicorn

    uvicorn.run(app, host="127.0.0.1", port=8000)
```

**Máy khách (Python, sử dụng máy khách MCP chính thức):**

```python
"""Consume MCP progress on the POST response, without a legacy GET stream."""

import asyncio

from mcp import Client
from mcp.types import DiscoverResult


async def show_progress(progress: float, total: float | None, message: str | None) -> None:
    print(f"{progress}/{total}: {message}")


async def main() -> None:
    async with Client("http://127.0.0.1:8000/mcp", mode="2026-07-28") as client:
        discovery = DiscoverResult.model_validate(await client.session.send_discover("2026-07-28"))
        client.session.adopt(discovery)
        result = await client.call_tool(
            "process_files", {"message": "hello"}, progress_callback=show_progress,
        )
        if result.is_error:
            raise RuntimeError(str(result.content))
        print(result.structured_content)


if __name__ == "__main__":
    asyncio.run(main())
```

Máy chủ báo cáo ba thông báo tiến độ trước khi trả về một kết quả công cụ hoàn chỉnh.
SDK quản lý luồng phản hồi POST và liên kết tiến độ
với hàm callback của lần gọi. Không cần `requests` hoặc phần phụ thuộc FastAPI.

#### Java

**Máy chủ (Java, sử dụng Spring Boot và Server-Sent Events):**

```java
@RestController
public class CalculatorController {

    @GetMapping(value = "/calculate", produces = MediaType.TEXT_EVENT_STREAM_VALUE)
    public Flux<ServerSentEvent<String>> calculate(@RequestParam double a,
                                                   @RequestParam double b,
                                                   @RequestParam String op) {
        
        double result;
        switch (op) {
            case "add": result = a + b; break;
            case "sub": result = a - b; break;
            case "mul": result = a * b; break;
            case "div": result = b != 0 ? a / b : Double.NaN; break;
            default: result = Double.NaN;
        }

        return Flux.<ServerSentEvent<String>>just(
                    ServerSentEvent.<String>builder()
                        .event("info")
                        .data("Calculating: " + a + " " + op + " " + b)
                        .build(),
                    ServerSentEvent.<String>builder()
                        .event("result")
                        .data(String.valueOf(result))
                        .build()
                )
                .delayElements(Duration.ofSeconds(1));
    }
}
```

**Máy khách (Java, sử dụng WebClient của Spring WebFlux):**

```java
@SpringBootApplication
public class CalculatorClientApplication implements CommandLineRunner {

    private final WebClient client = WebClient.builder()
            .baseUrl("http://localhost:8080")
            .build();

    @Override
    public void run(String... args) {
        client.get()
                .uri(uriBuilder -> uriBuilder
                        .path("/calculate")
                        .queryParam("a", 7)
                        .queryParam("b", 5)
                        .queryParam("op", "mul")
                        .build())
                .accept(MediaType.TEXT_EVENT_STREAM)
                .retrieve()
                .bodyToFlux(String.class)
                .doOnNext(System.out::println)
                .blockLast();
    }
}
```

**Ghi chú về bản triển khai Java:**

- Sử dụng ngăn xếp reactive của Spring Boot với `Flux` để truyền luồng
- `ServerSentEvent` cung cấp tính năng truyền luồng sự kiện có cấu trúc với các loại sự kiện
- `WebClient` với `bodyToFlux()` cho phép tiêu thụ luồng reactive
- `delayElements()` mô phỏng thời gian xử lý giữa các sự kiện
- Sự kiện có thể có các loại (`info`, `result`) để máy khách xử lý tốt hơn

### So sánh: Truyền luồng cổ điển và truyền luồng MCP

Có thể mô tả sự khác biệt giữa cách truyền luồng hoạt động theo kiểu “cổ điển” và cách hoạt động trong MCP như sau:

| Tính năng                | Truyền luồng HTTP cổ điển         | Truyền luồng MCP (Thông báo)      |
|------------------------|-------------------------------|-------------------------------------|
| Phản hồi chính          | Theo khối                       | Một lần, ở cuối                      |
| Cập nhật tiến độ       | Gửi dưới dạng khối dữ liệu           | Gửi dưới dạng thông báo               |
| Yêu cầu đối với máy khách    | Phải xử lý luồng           | Callback tiến độ của SDK cho từng lần gọi      |
| Trường hợp sử dụng               | Tệp lớn, luồng token AI | Tiến độ trong phạm vi yêu cầu             |

### Khuyến nghị

Chọn giữa một điểm cuối HTTP tổng quát, chẳng hạn như phần `/calculate`
so sánh Java, và MCP dựa trên hợp đồng máy khách. Điểm cuối tổng quát có thể phù hợp với
luồng dữ liệu đơn giản; thông báo tiến độ MCP giúp báo cáo trạng thái của các lần gọi công cụ
chạy lâu mà vẫn giữ riêng kết quả cuối cùng.

## Truyền luồng trong MCP

Trong MCP, phản hồi công cụ cuối cùng vẫn là một kết quả JSON-RPC hoàn chỉnh.
Khi một yêu cầu đang chạy, luồng phản hồi của nó có thể mang
`notifications/progress` các thông báo liên kết với token tiến độ của yêu cầu đó.

### Cách hoạt động

Kết quả chính vẫn được gửi dưới dạng một phản hồi duy nhất. Tuy nhiên, trong quá trình xử lý, thông báo có thể được gửi dưới dạng các thông điệp riêng biệt để cập nhật cho máy khách theo thời gian thực. Máy khách phải có khả năng xử lý và hiển thị các thông báo này.

### Bài tập: tiếp nhận tiến độ trong phạm vi yêu cầu

Khởi chạy [máy chủ Python cục bộ](./solution/python/README.md). Máy khách này
sử dụng `process_files` công cụ có trong kho mã thay vì giả định một
dịch vụ lưu trữ bên ngoài hỗ trợ đặc tả hiện tại. Không có dữ liệu nào rời khỏi loopback.

Khi đã kích hoạt môi trường ảo với CPython 3.13.17, hãy cài đặt SDK:

```sh
python -m pip install "mcp==2.3.0"
```

Lưu nội dung này thành `progress_client.py` và chạy `python progress_client.py`:

```python
"""Consume MCP progress on the POST response, without a legacy GET stream."""

import asyncio

from mcp import Client
from mcp.types import DiscoverResult


async def show_progress(progress: float, total: float | None, message: str | None) -> None:
    print(f"{progress}/{total}: {message}")


async def main() -> None:
    async with Client("http://127.0.0.1:8000/mcp", mode="2026-07-28") as client:
        discovery = DiscoverResult.model_validate(await client.session.send_discover("2026-07-28"))
        client.session.adopt(discovery)
        result = await client.call_tool(
            "process_files", {"message": "hello"}, progress_callback=show_progress,
        )
        if result.is_error:
            raise RuntimeError(str(result.content))
        print(result.structured_content)


if __name__ == "__main__":
    asyncio.run(main())
```

Kết quả dự kiến là ba lần cập nhật tiến độ tăng dần, sau đó là kết quả tệp hoàn chỉnh.
Tập lệnh kiểm tra `is_error` vì công cụ có thể thất bại ngay cả khi HTTP thành công.
Tiến độ thuộc về phản hồi POST này; không cần phiên giao thức liên tục,
luồng GET độc lập hoặc mã định danh phiên.

## Thông báo là gì?

Chúng ta đã nói “Thông báo”; điều đó có nghĩa gì trong ngữ cảnh MCP?

Thông báo là một thông điệp JSON-RPC không có `id` và không
nhận phản hồi. MCP dùng thông báo cho tiến độ, hủy và
các sự kiện một chiều khác.

MCP `2026-07-28` không có bắt tay khởi tạo hoặc
`notifications/initialized`. SDK gửi siêu dữ liệu yêu cầu riêng
trong mỗi thao tác.

Thông báo có dạng một thông điệp JSON như sau:

```json
{
  "jsonrpc": "2.0",
  "method": "notifications/progress",
  "params": {
    "progressToken": "request-42",
    "progress": 1,
    "total": 3,
    "message": "Processed file 1"
  }
}
```

Máy khách cung cấp token tiến độ trong siêu dữ liệu của yêu cầu khởi tạo.
Dùng callback tiến độ của SDK thay vì tự tạo token.
Tiến độ không phải là kênh ngoài luồng: nó thuộc về yêu cầu đang hoạt động.
Để chẩn đoán, hãy dùng stderr với stdio hoặc khả năng quan sát có cấu trúc như
OpenTelemetry, không dùng tính năng Logging của giao thức đã bị phản đối.

## Triển khai thông báo trong MCP

Để triển khai thông báo trong MCP, bạn cần thiết lập cả phía máy chủ lẫn máy khách để xử lý các cập nhật theo thời gian thực. Nhờ đó, ứng dụng có thể cung cấp phản hồi tức thì cho người dùng trong các thao tác chạy lâu.

### Phía máy chủ: Gửi thông báo

Hãy bắt đầu từ phía máy chủ. Trong MCP, bạn định nghĩa các công cụ có thể gửi thông báo trong khi xử lý yêu cầu. Máy chủ dùng đối tượng ngữ cảnh (thường là `ctx`) để gửi thông điệp đến máy khách.

#### Python

```python
from mcp.server.mcpserver import Context

@mcp.tool()
async def process_files(message: str, ctx: Context) -> dict[str, object]:
    """Simulate processing three files and stream increasing progress."""
    files = [f"file_{index}.txt" for index in range(1, 4)]
    for completed, name in enumerate(files, 1):
        await asyncio.sleep(0.05)
        await ctx.report_progress(completed, total=len(files), message=f"Processed {name}")
    return {"files": files, "message": message}
```

Công cụ `process_files` báo cáo tiến độ khi xử lý tệp.
`ctx.report_progress(...)` gửi `notifications/progress`; công cụ không dùng
callback ghi nhật ký đã bị phản đối.

Hãy bật truyền luồng phản hồi HTTP để có tiến độ và cung cấp một
`progress_callback` khi gọi công cụ. Máy chủ có trong kho mã chạy như sau:

```python
# app was built with stateless_http=True and Host/Origin checks.
import uvicorn
uvicorn.run(app, host="127.0.0.1", port=8000)
```

#### .NET

```csharp
using System.ComponentModel;
using ModelContextProtocol;
using ModelContextProtocol.Server;

[McpServerToolType]
public sealed class FileTools
{
    [McpServerTool, Description("A tool that sends progress notifications")]
    public static async Task<string> ProcessFiles(
        string message,
        IProgress<ProgressNotificationValue> progress,
        CancellationToken cancellationToken)
    {
        for (int i = 1; i <= 3; i++)
        {
            progress.Report(new ProgressNotificationValue
            {
                Progress = i,
                Total = 3,
                Message = $"Processing file {i}/3..."
            });
            await Task.Delay(500, cancellationToken);
        }

        return $"Done: {message}";
    }
}
```

Trong ví dụ .NET này, công cụ `ProcessFiles` được đánh dấu bằng thuộc tính `[McpServerTool]` và gửi ba thông báo tiến độ đến máy khách khi xử lý từng tệp. SDK tự động chèn tham số `IProgress<ProgressNotificationValue>` một cách tự động (tham số này không xuất hiện trong lược đồ đầu vào của công cụ), và mỗi lần gọi `progress.Report(...)` gửi một thông điệp `notifications/progress` đến máy khách.

Để bật thông báo trong máy chủ MCP .NET, hãy đảm bảo bạn đang dùng giao vận Streamable HTTP từ gói `ModelContextProtocol.AspNetCore` :

```csharp
var builder = WebApplication.CreateBuilder(args);
builder.Configuration["AllowedHosts"] = "localhost;127.0.0.1;[::1]";
builder.WebHost.UseUrls("http://127.0.0.1:5000");

builder.Services
    .AddMcpServer()
    .WithHttpTransport(options => options.Stateless = true)
    .WithTools<FileTools>();

var app = builder.Build();
app.Use(async (context, next) =>
{
    var origin = context.Request.Headers.Origin;
    if (origin.Count > 0 &&
        (origin.Count != 1 || !string.Equals(origin[0],
            $"{context.Request.Scheme}://{context.Request.Host}", StringComparison.OrdinalIgnoreCase)))
    {
        context.Response.StatusCode = StatusCodes.Status403Forbidden;
        return;
    }
    await next(context);
});
app.MapMcp("/mcp");
app.Run();
```

### Phía máy khách: Nhận thông báo

Máy khách phải triển khai trình xử lý thông điệp để xử lý và hiển thị thông báo ngay khi chúng đến.

#### Python

Trong [máy khách của bài tập](#exercise-consume-request-scoped-progress),
`show_progress` xử lý tiến độ của lần gọi. Việc khám phá trên dây một cách tường minh cài đặt
các khả năng của máy chủ trước khi `call_tool`; SDK liên kết các cập nhật với
yêu cầu khởi tạo.

#### .NET

```csharp
using ModelContextProtocol;
using ModelContextProtocol.Client;
using ModelContextProtocol.Protocol;

var transport = new HttpClientTransport(new()
{
    Endpoint = new Uri("http://127.0.0.1:5000/mcp")
});

await using var client = await McpClient.CreateAsync(transport,
    new McpClientOptions { ProtocolVersion = "2026-07-28" });

// Handle progress notifications as they arrive
var progress = new Progress<ProgressNotificationValue>(p =>
    Console.WriteLine($"NOTIFICATION: {p.Progress}/{p.Total} {p.Message}"));

var result = await client.CallToolAsync(
    "process_files",
    new Dictionary<string, object?> { ["message"] = "hello" },
    progress);

Console.WriteLine(result.Content.OfType<TextContentBlock>().First().Text);
```

Trong ví dụ .NET này, máy khách truyền một trình xử lý `IProgress<ProgressNotificationValue>`
đến `CallToolAsync`. SDK đính kèm token tiến độ vào yêu cầu
và định tuyến các thông điệp `notifications/progress` khớp với trình xử lý đó.
Việc lập lịch callback có thể ảnh hưởng đến thời điểm đầu ra xuất hiện. Đối với các loại thông báo
khác, bạn có thể đăng ký trình xử lý bằng `client.RegisterNotificationHandler(...)`.

Với Streamable HTTP, hãy bật truyền luồng phản hồi và cung cấp callback tiến độ
trên yêu cầu. Stdio cũng hỗ trợ thông báo.

## Thông báo tiến độ và các tình huống

Phần này giải thích khái niệm thông báo tiến độ trong MCP, lý do chúng quan trọng và cách triển khai bằng Streamable HTTP. Bạn cũng sẽ tìm thấy một bài tập thực tế để củng cố kiến thức.

Thông báo tiến độ là các thông điệp thời gian thực được gửi từ máy chủ đến máy khách trong các thao tác chạy lâu. Thay vì chờ toàn bộ quá trình hoàn tất, máy chủ liên tục cập nhật cho máy khách về trạng thái hiện tại. Điều này cải thiện tính minh bạch, trải nghiệm người dùng và giúp gỡ lỗi dễ dàng hơn.

**Ví dụ:**

```text

"Processing document 1/10"
"Processing document 2/10"
...
"Processing complete!"

```

### Cách triển khai thông báo tiến độ

Sau đây là cách bạn có thể triển khai thông báo tiến độ trong MCP:

- **Trên máy chủ:** Dùng `ctx.report_progress(progress, total, message)` khi
  xử lý từng mục, trước khi trả về kết quả cuối cùng.
- **Trên máy khách:** Triển khai một trình xử lý thông điệp để lắng nghe và hiển thị thông báo ngay khi chúng đến. Trình xử lý này phân biệt thông báo với kết quả cuối cùng.

Bài [tập](#exercise-consume-request-scoped-progress) có kèm một máy khách Python hoàn chỉnh
và liên kết đến máy chủ của bài.

## Các cân nhắc về bảo mật

Bảo mật phải là ưu tiên hàng đầu khi triển khai bất kỳ máy chủ nào, đặc biệt khi sử dụng các giao vận dựa trên HTTP như Streamable HTTP trong MCP.

Khi triển khai máy chủ MCP với các giao vận dựa trên HTTP, bảo mật trở thành mối quan tâm tối quan trọng, đòi hỏi chú ý cẩn thận đến nhiều kiểu tấn công và cơ chế bảo vệ.

### Tổng quan

Bảo mật là yếu tố then chốt khi cung cấp máy chủ MCP qua HTTP. Streamable HTTP tạo ra các bề mặt tấn công mới và cần được cấu hình cẩn thận.

Sau đây là một số cân nhắc quan trọng về bảo mật:

- **Xác thực Host và Origin**: Xác thực host HTTP và mọi header `Origin`
  theo yêu cầu của giao vận để giúp phòng chống DNS rebinding.
  Kiểm tra Origin không phải là xác thực; máy khách không phải trình duyệt có thể bỏ qua header này.
- **Gắn kết với loopback**: Khi phát triển cục bộ, hãy gắn kết với một địa chỉ loopback
  chẳng hạn như `127.0.0.1` thay vì một giao diện công khai.
- **Xác thực**: Triển khai xác thực (ví dụ: khóa API, OAuth) cho các môi trường triển khai sản xuất.
- **CORS**: Cấu hình Chia sẻ tài nguyên giữa các nguồn (CORS) để hạn chế quyền truy cập.
- **HTTPS**: Dùng HTTPS trong môi trường sản xuất để mã hóa lưu lượng.

### Các phương pháp hay nhất

Ngoài ra, đây là một số phương pháp hay nhất cần tuân theo khi triển khai bảo mật cho máy chủ truyền luồng MCP:

- Không bao giờ tin tưởng các yêu cầu đến nếu chưa xác thực.
- Theo dõi quyền truy cập và lỗi mà không ghi nhật ký thông tin xác thực hoặc dữ liệu đầu vào nhạy cảm.
- Thường xuyên cập nhật các phần phụ thuộc để vá lỗ hổng bảo mật.

### Thách thức

Bạn sẽ gặp một số thách thức khi triển khai bảo mật cho máy chủ truyền luồng MCP:

- Cân bằng giữa bảo mật và sự thuận tiện trong phát triển
- Đảm bảo khả năng tương thích với nhiều môi trường máy khách khác nhau

## Nâng cấp từ SSE lên Streamable HTTP

Đối với các ứng dụng sử dụng phương thức truyền tải HTTP+SSE cũ, hãy chuyển sang Streamable
HTTP. Sự kiện do máy chủ gửi (SSE) vẫn là định dạng phản hồi trong Streamable HTTP.

### Tại sao nên nâng cấp?

Hãy sử dụng Streamable HTTP hiện đại cho các máy chủ MCP từ xa. SSE vẫn có thể gửi
tiến trình trong phản hồi POST; đó không phải là lý do để tiếp tục dùng phương thức truyền tải
HTTP+SSE độc lập đã lỗi thời hoặc một phiên giao thức.

### Các bước chuyển đổi

Sau đây là cách chuyển từ HTTP+SSE sang Streamable HTTP:

- **Cập nhật máy chủ** thành ứng dụng HTTP không trạng thái được trình bày trong giải pháp đi kèm.
- **Ghim phiên bản ứng dụng khách** vào `2026-07-28` và chủ động khám phá các khả năng thực tế.
- **Gắn hàm callback tiến trình** cho mỗi lần gọi công cụ chạy lâu.
- **Kiểm tra hợp đồng trên đường truyền**: siêu dữ liệu yêu cầu, tiêu đề định tuyến, kết quả hoàn chỉnh,
  lỗi phiên bản không được hỗ trợ và các bước kiểm tra Host/Origin.

### Duy trì khả năng tương thích

Các ví dụ này từ chối thương lượng theo cách cũ thay vì âm thầm hạ cấp.
Hãy chuyển đổi ứng dụng khách và máy chủ cùng lúc. Nếu cần một điểm cuối tương thích
riêng cho môi trường sản xuất, hãy cô lập và ghi rõ thời điểm ngừng sử dụng; điểm cuối đó không phải là một phần
của các ví dụ tuân theo đặc tả hiện hành này.

### Thách thức

Hãy đảm bảo bạn giải quyết các thách thức sau trong quá trình chuyển đổi:

- Đảm bảo tất cả ứng dụng khách đều được cập nhật
- Xử lý khác biệt trong cách gửi thông báo

### Bài tập: Tự xây dựng ứng dụng MCP truyền phát

**Kịch bản:**
Xây dựng một máy chủ MCP và ứng dụng khách, trong đó máy chủ xử lý một danh sách các mục (ví dụ: tệp hoặc tài liệu) và gửi thông báo cho từng mục đã xử lý. Ứng dụng khách cần hiển thị từng thông báo ngay khi nhận được.

**Các bước:**

1. Triển khai một công cụ phía máy chủ để xử lý danh sách và gửi thông báo cho từng mục.
2. Triển khai ứng dụng khách có hàm callback tiến trình cho từng lần gọi để hiển thị các cập nhật.
3. Kiểm tra phần triển khai bằng cách chạy cả máy chủ lẫn ứng dụng khách, rồi quan sát các thông báo.

[Giải pháp](./solution/README.md)

## Tóm tắt

Streamable HTTP gửi các yêu cầu độc lập và có thể trả về thông báo tiến trình
trong khi yêu cầu đang chạy. Các ví dụ vòng lặp cục bộ cần có
các biện pháp kiểm soát bảo mật bổ sung trước khi triển khai từ xa.

## Kiểm tra mức độ hiểu bài

Thông báo tiến trình trong phạm vi yêu cầu được gửi đến đâu? Đến luồng phản hồi
của yêu cầu tạo ra chúng, trước khi có phản hồi cuối cùng.

## Đọc thêm & Bước tiếp theo?

Để tiếp tục tìm hiểu về MCP truyền phát và mở rộng kiến thức, phần này cung cấp thêm tài nguyên cùng các bước tiếp theo được đề xuất để xây dựng những ứng dụng nâng cao hơn.

### Đọc thêm

- [Microsoft: Đọc luồng phản hồi HTTP trong .NET](https://learn.microsoft.com/dotnet/fundamentals/networking/http/httpclient#handle-an-http-response)
- [Microsoft: Sự kiện do máy chủ gửi (SSE)](https://learn.microsoft.com/azure/application-gateway/for-containers/server-sent-events?tabs=server-sent-events-gateway-api&WT.mc_id=%3Fwt.mc_id%3DMVP_452430)
- [Microsoft: CORS trong ASP.NET Core](https://learn.microsoft.com/aspnet/core/security/cors?view=aspnetcore-8.0&WT.mc_id=%3Fwt.mc_id%3DMVP_452430)
- [Python requests: Yêu cầu truyền phát](https://requests.readthedocs.io/en/latest/user/advanced/#streaming-requests)

### Tiếp theo là gì?

- Hãy thử xây dựng các công cụ MCP nâng cao hơn sử dụng truyền phát cho phân tích thời gian thực, trò chuyện hoặc chỉnh sửa cộng tác.
- Tìm hiểu cách tích hợp MCP truyền phát với các framework giao diện người dùng (React, Vue, v.v.) để cập nhật giao diện người dùng trực tiếp.
- Tiếp theo: [Gỡ lỗi bằng MCP Inspector](../13-mcp-inspector/README.md).
- Tùy chọn: [Sử dụng Microsoft Foundry Toolkit](../07-aitk/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Tuyên bố miễn trừ trách nhiệm**:
Tài liệu này đã được dịch bằng dịch vụ dịch thuật AI [Co-op Translator](https://github.com/Azure/co-op-translator). Mặc dù chúng tôi cố gắng đảm bảo độ chính xác, xin lưu ý rằng bản dịch tự động có thể chứa lỗi hoặc sai sót. Tài liệu gốc bằng ngôn ngữ gốc nên được coi là nguồn tin chính thức. Đối với thông tin quan trọng, nên sử dụng dịch vụ dịch thuật chuyên nghiệp bởi con người. Chúng tôi không chịu trách nhiệm về bất kỳ hiểu lầm hoặc giải thích sai nào phát sinh từ việc sử dụng bản dịch này.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->