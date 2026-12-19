# Máy chủ MCP stdio - giải pháp .NET

Bài học này hướng đến [đặc tả MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28) với SDK C# chính thức 2.4.1.

## Tổng quan

Giải pháp này giao tiếp qua đầu vào và đầu ra tiêu chuẩn thay vì mở trình lắng nghe HTTP. SDK triển khai tính năng khám phá, siêu dữ liệu phiên bản và khả năng theo từng yêu cầu, cùng các trường `resultType` .

## Bạn sẽ học được

Khởi chạy máy chủ stdio và kiểm tra bốn công cụ của máy chủ.

## Điều kiện tiên quyết

- [SDK .NET 10 10.0.404](https://dotnet.microsoft.com/download/dotnet/10.0) (runtime 10.0.15)
- [Node.js 26.14.0 LTS](https://nodejs.org/) dành cho Inspector 2.18.0
- Hiểu biết cơ bản về dependency injection của .NET
- Xem lại [bài học về stdio](../../README.md).

## Hướng dẫn thiết lập

Chạy các lệnh này từ thư mục hiện tại.

### Bước 1: Khôi phục các phần phụ thuộc

```bash
dotnet restore
```

### Bước 2: Biên dịch dự án

```bash
dotnet build
```

## Chạy máy chủ

Máy chủ stdio chạy khác với máy chủ dựa trên HTTP cũ. Thay vì khởi chạy máy chủ web, máy chủ giao tiếp qua stdin/stdout:

```bash
dotnet run
```

**Quan trọng**: Máy chủ có vẻ như bị treo — điều này là bình thường! Máy chủ đang chờ thông điệp JSON-RPC từ stdin.
Máy chủ ghi các tên và số được cung cấp vào stderr. Hãy dùng các ví dụ
không nhạy cảm và xem lại nhật ký trước khi chia sẻ.

## Kiểm thử máy chủ

Để chạy các bước kiểm tra tự động, hãy làm theo [hướng dẫn kiểm thử .NET](../../../tests/dotnet/README.md) trong bản sao đầy đủ của kho lưu trữ. Các hướng dẫn này cố định phiên bản giao thức `2026-07-28` và kiểm tra tính năng khám phá cùng cả bốn công cụ.

### Phương pháp 1: Sử dụng MCP Inspector (Được đề xuất)

```powershell
npx @modelcontextprotocol/inspector@2.18.0 dotnet .\bin\Debug\net10.0\mcp-stdio-server.dll
```

Thao tác này sẽ:
1. Khởi chạy máy chủ của bạn dưới dạng tiến trình con
2. Mở giao diện web để kiểm thử
3. Cho phép bạn kiểm thử tương tác tất cả công cụ của máy chủ

### Phương pháp 2: Kiểm thử trực tiếp bằng dòng lệnh

Liệt kê các công cụ mà không mở giao diện tương tác:

```powershell
npx @modelcontextprotocol/inspector@2.18.0 --cli dotnet .\bin\Debug\net10.0\mcp-stdio-server.dll --method tools/list --protocol-era modern
```

Nếu kho npm của bạn không có bản phát hành Inspector được ghim phiên bản,
[hướng dẫn kiểm thử .NET](../../../tests/dotnet/README.md) giải thích cách
biên dịch từ mã nguồn. Hãy giữ `--protocol-era modern` để tránh dùng giá trị mặc định cũ
của CLI.

### Các công cụ hiện có

Máy chủ cung cấp các công cụ sau:

- **add_numbers(a, b)**: Cộng hai số với nhau
- **multiply_numbers(a, b)**: Nhân hai số với nhau
- **get_greeting(name)**: Tạo lời chào được cá nhân hóa
- **get_server_info()**: Lấy thông tin về máy chủ

Các phương thức C# được gọi là `AddNumbers`, `MultiplyNumbers`, vân vân; SDK MCP C# công bố chúng dưới dạng snake_case, vì vậy hãy dùng những tên này khi gọi các công cụ.

### Kiểm thử với Claude Desktop

Để sử dụng máy chủ này với Claude Desktop, hãy thêm cấu hình sau vào `claude_desktop_config.json`:

```json
{
  "mcpServers": {
    "example-stdio-server": {
      "command": "dotnet",
      "args": ["/absolute/path/to/mcp-stdio-server.dll"]
    }
  }
}
```

Trước tiên, hãy biên dịch và dùng đường dẫn tuyệt đối đến DLL đã biên dịch, vì Claude
Desktop không khởi chạy máy chủ từ thư mục này. Điều này cũng giúp giữ đầu ra của quá trình biên dịch
không bị lẫn vào luồng giao thức stdio.

## Cấu trúc dự án

```text
dotnet/
├── Program.cs           # Main server setup and configuration
├── Tools.cs            # Tool implementations
├── server.csproj       # Project file with dependencies
├── server.sln         # Solution file
└── README.md          # This file
```

## Lựa chọn phương thức truyền tải

Ứng dụng bảng điều khiển này sử dụng `Host.CreateApplicationBuilder()` và `WithStdioServerTransport()`. Đối với dịch vụ mạng, hãy dùng mẫu riêng [Streamable HTTP](../../../06-http-streaming/solution/dotnet/README.md), sử dụng ASP.NET Core và `app.MapMcp()`.

**Lưu ý về phiên bản cũ:** HTTP+SSE đã lỗi thời. Streamable HTTP vẫn được hỗ trợ; đây không phải là phương thức truyền tải HTTP+SSE đã lỗi thời.

## Các tính năng phát triển

- **Dependency Injection**: Hỗ trợ DI đầy đủ cho dịch vụ và ghi nhật ký
- **Ghi nhật ký có cấu trúc**: Ghi nhật ký đúng cách vào stderr bằng `ILogger<T>`
- **Thuộc tính công cụ**: Định nghĩa công cụ gọn gàng bằng các thuộc tính `[McpServerTool]` thuộc tính
- **Hỗ trợ bất đồng bộ**: Tất cả công cụ đều hỗ trợ các thao tác bất đồng bộ
- **Xử lý lỗi**: Xử lý lỗi và ghi nhật ký một cách uyển chuyển

## Mẹo phát triển

- Dùng `ILogger` để ghi nhật ký (không bao giờ ghi trực tiếp vào stdout)
- Biên dịch bằng `dotnet build` trước khi kiểm thử
- Kiểm thử bằng Inspector để gỡ lỗi trực quan
- Tất cả nhật ký đều được ghi vào stderr: `Program.cs` đặt `LogToStandardErrorThreshold = LogLevel.Trace` cho trình ghi nhật ký trên bảng điều khiển, nơi đích mặc định là stdout
- Máy chủ xử lý các tín hiệu tắt một cách uyển chuyển

Giải pháp này minh họa phương thức truyền tải stdio bằng .NET và đặc tả MCP
hiện hành.

## Khắc phục sự cố

Nếu Inspector không thể khởi chạy máy chủ, hãy kiểm tra xem `dotnet build` đã hoàn tất và
DLL đã biên dịch có tồn tại ở đường dẫn nêu trên hay không.

## Kiểm tra mức độ hiểu bài

Vì sao nhật ký của máy chủ nên được ghi vào stderr? Stdout truyền các thông điệp MCP đến máy khách.

## Tóm tắt

Máy chủ xử lý các lệnh gọi công cụ qua stdio mà không mở cổng HTTP.

## Tiếp theo

Tiếp tục với [Streamable HTTP](../../../06-http-streaming/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Tuyên bố miễn trừ trách nhiệm**:
Tài liệu này đã được dịch bằng dịch vụ dịch thuật AI [Co-op Translator](https://github.com/Azure/co-op-translator). Mặc dù chúng tôi cố gắng đảm bảo độ chính xác, xin lưu ý rằng bản dịch tự động có thể chứa lỗi hoặc sai sót. Tài liệu gốc bằng ngôn ngữ gốc nên được coi là nguồn tin chính thức. Đối với thông tin quan trọng, nên sử dụng dịch vụ dịch thuật chuyên nghiệp bởi con người. Chúng tôi không chịu trách nhiệm về bất kỳ hiểu lầm hoặc giải thích sai nào phát sinh từ việc sử dụng bản dịch này.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->