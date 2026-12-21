# .NET Streamable HTTP server

Bài học này hướng đến [đặc tả MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28) với SDK C# chính thức 2.4.1.

Chạy máy chủ máy tính cục bộ qua Streamable HTTP.

## Bạn sẽ học được gì

Khám phá và gọi công cụ cộng của máy chủ HTTP.

## Điều kiện tiên quyết

Sử dụng [.NET 10 SDK 10.0.404](https://dotnet.microsoft.com/download/dotnet/10.0) (runtime 10.0.15) và [Node.js 26.14.0 LTS](https://nodejs.org/) (cho Inspector 2.18.0).
Chạy các lệnh bên dưới từ thư mục này.
Xem lại [bài học Streamable HTTP](../../README.md).

SDK xử lý các yêu cầu không trạng thái với `server/discover`, siêu dữ liệu phiên bản và khả năng cho từng yêu cầu, cùng các `resultType` trường. Các máy khách HTTP hiện tại gửi `Mcp-Method` và, đối với các lệnh gọi công cụ, gửi `Mcp-Name`; không có bước bắt tay khởi tạo hay phiên giao thức.

## -1- Cài đặt các phần phụ thuộc

```bash
dotnet restore
```

## -2- Chạy mẫu

```bash
dotnet run
```

Theo mặc định, máy chủ liên kết với `127.0.0.1:3001` và phục vụ MCP qua Streamable
HTTP tại `/mcp`. Danh sách cho phép Host mặc định chỉ chấp nhận tên loopback và địa chỉ
. Các yêu cầu không có tiêu đề `Origin` sẽ được chấp nhận; nếu có cung cấp
`Origin` thì giá trị phải khớp chính xác với lược đồ và thẩm quyền của yêu cầu. Bản
minh họa cục bộ này không có xác thực. Hãy thêm HTTPS và cơ chế phân quyền, đồng thời cấu hình
`AllowedHosts` cho tên máy chủ triển khai của bạn trước khi công khai từ xa.

## -3- Kiểm thử mẫu

Mở một cửa sổ dòng lệnh riêng trước khi chạy lệnh bên dưới ((để bảo đảm máy chủ vẫn đang chạy).).

Khi máy chủ đang chạy trong một cửa sổ dòng lệnh, hãy mở cửa sổ khác và chạy lệnh sau:

```bash
npx @modelcontextprotocol/inspector@2.18.0 http://127.0.0.1:3001/mcp
```

Thao tác này sẽ khởi chạy một máy chủ web với giao diện trực quan cho phép bạn kiểm thử mẫu.

> Chọn **Streamable HTTP** làm loại truyền tải và đặt URL thành `http://127.0.0.1:3001/mcp`.

Sau khi máy chủ kết nối: 

- thử liệt kê các công cụ và chạy `add_numbers`, với các đối số 2 và 4; kết quả trả về sẽ là 6.

> [!NOTE]
> Phương thức C# được gọi là `AddNumbers`; SDK MCP C# công bố phương thức đó trong snake_case dưới dạng `add_numbers`.

### Kiểm thử ở chế độ CLI

Bạn có thể khởi chạy trực tiếp ở chế độ CLI bằng cách chạy lệnh sau:

```bash
npx @modelcontextprotocol/inspector@2.18.0 --cli http://127.0.0.1:3001/mcp --transport http --method tools/list --protocol-era modern
```

Danh sách sẽ bao gồm `add_numbers` với đầu vào kiểu số nguyên `a` và `b`. Các
phản hồi đầy đủ cũng bao gồm `resultType`, `ttlMs`, và `cacheScope`.

Để gọi một công cụ, hãy nhập:

```bash
npx @modelcontextprotocol/inspector@2.18.0 --cli http://127.0.0.1:3001/mcp --transport http --method tools/call --tool-name add_numbers --tool-arg a=1 b=2 --protocol-era modern
```

Kết quả của công cụ phải chứa `3`.

> [!TIP]
> Tìm hiểu thêm về [MCP Inspector](https://github.com/modelcontextprotocol/inspector).

### Kiểm thử giao thức tự động

Từ bản sao đầy đủ của kho lưu trữ, hãy làm theo [hướng dẫn kiểm thử .NET](../../../tests/dotnet/README.md). Bộ kiểm thử kiểm tra khả năng khám phá, liệt kê, `add_numbers`, lỗi phiên bản không được hỗ trợ, tiêu đề siêu dữ liệu HTTP, việc không có phiên giao thức, và khả năng từ chối các nguồn gốc không đáng tin cậy, máy chủ không nằm trong danh sách cho phép và luồng GET độc lập.

Nếu registry npm của bạn không có bản phát hành Inspector đã ghim,
hướng dẫn kiểm thử được liên kết sẽ giải thích cách dựng công cụ này từ mã nguồn. Hãy giữ
`--protocol-era modern` để tránh giá trị mặc định cũ của CLI.

## Khắc phục sự cố

Nếu Inspector không thể kết nối, hãy kiểm tra xem máy chủ có đang chạy trên cổng 3001 không và
bạn đã chọn Streamable HTTP cùng điểm cuối như hiển thị ở trên chưa.

## Kiểm tra mức độ hiểu bài

Bản minh họa loopback này có xác thực người gọi không? Không. Hãy thêm cơ chế phân quyền phù hợp
và các biện pháp kiểm soát triển khai trước khi cho phép truy cập từ xa.

## Tóm tắt

Máy chủ cục bộ xử lý các lệnh gọi công cụ máy tính qua Streamable HTTP.

## Tiếp theo

Tiếp tục với [MCP Inspector](../../../13-mcp-inspector/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Tuyên bố miễn trừ trách nhiệm**:
Tài liệu này đã được dịch bằng dịch vụ dịch thuật AI [Co-op Translator](https://github.com/Azure/co-op-translator). Mặc dù chúng tôi cố gắng đảm bảo độ chính xác, xin lưu ý rằng bản dịch tự động có thể chứa lỗi hoặc sai sót. Tài liệu gốc bằng ngôn ngữ gốc nên được coi là nguồn tin chính thức. Đối với thông tin quan trọng, nên sử dụng dịch vụ dịch thuật chuyên nghiệp bởi con người. Chúng tôi không chịu trách nhiệm về bất kỳ hiểu lầm hoặc giải thích sai nào phát sinh từ việc sử dụng bản dịch này.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->