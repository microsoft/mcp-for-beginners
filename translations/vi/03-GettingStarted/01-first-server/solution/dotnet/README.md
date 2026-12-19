# Máy chủ .NET đầu tiên

Bài học này nhắm đến [đặc tả MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28) với C# SDK 2.4.1.

Chạy máy chủ .NET cục bộ có cung cấp công cụ phép cộng.

## Bạn sẽ học được gì

Khởi chạy máy chủ qua stdio và kiểm tra công cụ của máy chủ.

## Điều kiện tiên quyết

Sử dụng [.NET 10 SDK 10.0.404](https://dotnet.microsoft.com/download/dotnet/10.0) (runtime 10.0.15). Đối với Inspector 2.18.0, hãy cài đặt [Node.js 26.14.0 LTS](https://nodejs.org/).
Chạy các lệnh dưới đây từ thư mục này.
Xem lại [bài học về máy chủ đầu tiên](../../README.md).

SDK xử lý `server/discover`, siêu dữ liệu phiên bản và khả năng cho từng yêu cầu, cũng như `resultType` các trường. Bài kiểm thử tự động ghim phiên bản giao thức để tránh âm thầm quay về một quá trình bắt tay cũ hơn.

## -1- Cài đặt các phần phụ thuộc

```bash
dotnet restore
```

## -2- Chạy mẫu

```bash
dotnet run
```

Máy chủ sử dụng phương thức truyền tải stdio: máy chủ chờ một client trên stdin và ghi thông báo nhật ký vào stderr. Nhấn `Ctrl+C` để dừng máy chủ.

## -3- Kiểm thử mẫu

Inspector khởi chạy bản sao riêng của máy chủ, vì vậy bạn không cần để máy chủ ở bước 2 tiếp tục chạy. Hãy chạy lệnh sau:

Trước tiên hãy build, sau đó khởi chạy máy chủ đã biên dịch để việc khôi phục gói hoặc đầu ra build không làm ảnh hưởng đến giao thức:

```powershell
dotnet build --configuration Debug
npx @modelcontextprotocol/inspector@2.18.0 dotnet .\bin\Debug\net10.0\dotnet.dll
```

Thao tác này sẽ khởi chạy máy chủ web với giao diện trực quan để bạn kiểm thử mẫu.

Sau khi máy chủ kết nối, hãy thử liệt kê các công cụ và chạy `add`, với các đối số 2 và 4, bạn sẽ thấy `Sum 6` trong kết quả.

### Kiểm thử ở chế độ CLI

Bạn có thể khởi chạy trực tiếp ở chế độ CLI bằng cách chạy lệnh sau:

```powershell
npx @modelcontextprotocol/inspector@2.18.0 --cli dotnet .\bin\Debug\net10.0\dotnet.dll --method tools/list --protocol-era modern
```

Danh sách sẽ bao gồm `add` và các đối số số nguyên của nó `a` và `b`. Các phản hồi
đầy đủ bao gồm những trường giao thức như `resultType`, `ttlMs`, và
`cacheScope`. Nhật ký máy chủ cũng có thể xuất hiện trên stderr.

> [!NOTE]
> Phương thức C# được gọi `Add`, nhưng MCP C# SDK công bố tên công cụ theo snake_case, vì vậy tên công cụ là `add`.

Để gọi một công cụ, hãy nhập:

```powershell
npx @modelcontextprotocol/inspector@2.18.0 --cli dotnet .\bin\Debug\net10.0\dotnet.dll --method tools/call --tool-name add --tool-arg a=1 b=2 --protocol-era modern
```

Kết quả của công cụ phải chứa `Sum 3`.

> [!TIP]
> Đọc thêm về [MCP Inspector](https://github.com/modelcontextprotocol/inspector).

### Kiểm thử giao thức tự động

Từ bản sao đầy đủ của kho lưu trữ, hãy làm theo [hướng dẫn kiểm thử .NET](../../../tests/dotnet/README.md). Các bước này build máy chủ và kiểm tra khả năng khám phá, liệt kê công cụ, `add`, cũng như việc từ chối phiên bản giao thức không được hỗ trợ.

Nếu registry npm của bạn không có bản Inspector đã ghim phiên bản,
hướng dẫn kiểm thử được liên kết giải thích cách build công cụ này từ mã nguồn. Hãy giữ
`--protocol-era modern` để tránh dùng mặc định cũ của CLI.

## Khắc phục sự cố

Nếu Inspector không thể khởi chạy máy chủ, hãy kiểm tra xem `dotnet build` đã hoàn tất chưa và
tệp DLL đã biên dịch có tồn tại tại đường dẫn nêu trên hay không.

## Kiểm tra mức độ hiểu bài

Tại sao cần build trước khi khởi chạy Inspector? Khởi chạy máy chủ đã biên dịch giúp tránh
đưa đầu ra build vào luồng giao thức stdio.

## Tóm tắt

Inspector khởi chạy máy chủ và gọi công cụ phép cộng của máy chủ qua stdio.

## Tiếp theo

Tiếp tục với [client đầu tiên của bạn](../../../02-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Tuyên bố miễn trừ trách nhiệm**:
Tài liệu này đã được dịch bằng dịch vụ dịch thuật AI [Co-op Translator](https://github.com/Azure/co-op-translator). Mặc dù chúng tôi cố gắng đảm bảo độ chính xác, xin lưu ý rằng bản dịch tự động có thể chứa lỗi hoặc sai sót. Tài liệu gốc bằng ngôn ngữ gốc nên được coi là nguồn tin chính thức. Đối với thông tin quan trọng, nên sử dụng dịch vụ dịch thuật chuyên nghiệp bởi con người. Chúng tôi không chịu trách nhiệm về bất kỳ hiểu lầm hoặc giải thích sai nào phát sinh từ việc sử dụng bản dịch này.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->