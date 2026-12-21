# Kiểm thử cục bộ các mẫu .NET

Bài học này hướng đến [đặc tả MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Bài học sử dụng C chính thức# SDK 2.4.1.

## Bạn sẽ học được gì

Sử dụng tài liệu tham khảo trung cấp tùy chọn này cùng với
[Kiểm thử và gỡ lỗi](../../08-testing/README.md).
Nội dung này nằm trong ước tính 45–90 phút của bài học đó, chưa tính thời gian thiết lập.
Bạn sẽ dựng các mẫu, chạy một lượt kiểm tra cục bộ trên năm máy chủ và phân biệt
kết quả công cụ với kết quả kiểm thử từ một mô hình đang hoạt động.

## Điều kiện tiên quyết

Hoàn thành bài học [Máy chủ đầu tiên với .NET](../../01-first-server/solution/dotnet/README.md).
Để ôn lại về client, công cụ và phương thức truyền tải, hãy xem
[Các khái niệm cốt lõi](../../../01-CoreConcepts/README.md).
Sử dụng bản sao đầy đủ của kho lưu trữ, PowerShell 7 và
[SDK .NET 10 phiên bản 10.0.404](https://dotnet.microsoft.com/download/dotnet/10.0)
(runtime phiên bản 10.0.15). Chỉ có runtime thì không thể dựng các mẫu.

Nếu SDK không có trong `PATH`hãy đặt `DOTNET_HOST_PATH` thành `dotnet`
tệp thực thi của nó và `DOTNET_ROOT` thư mục cài đặt của nó.

## Cách thức kiểm tra

Một *bài kiểm tra nhanh* kiểm tra một vài thao tác thiết yếu từ đầu đến cuối. Bài kiểm tra này khởi chạy
các assembly Debug đã biên dịch (tệp DLL), khám phá các tính năng của từng máy chủ rồi
gọi các công cụ của máy chủ. Một bản thay thế cục bộ phản hồi yêu cầu mô hình; không cần
thông tin xác thực trên đám mây.

## Dựng và chạy

### Bước 1: Dựng các mẫu

Từ thư mục gốc của kho lưu trữ, chạy khối lệnh PowerShell sau:

```powershell
$dotnet = if ($env:DOTNET_HOST_PATH) { $env:DOTNET_HOST_PATH } else { "dotnet" }
$projects = @(
    "03-GettingStarted/01-first-server/solution/dotnet/dotnet.csproj",
    "03-GettingStarted/02-client/solution/server/server.csproj",
    "03-GettingStarted/02-client/solution/dotnet/dotnet.csproj",
    "03-GettingStarted/03-llm-client/solution/dotnet/dotnet.csproj",
    "03-GettingStarted/05-stdio-server/solution/dotnet/server.csproj",
    "03-GettingStarted/06-http-streaming/solution/dotnet/server.csproj",
    "03-GettingStarted/samples/csharp/src/calculator.csproj"
)
foreach ($project in $projects) {
    & $dotnet build $project --configuration Debug
    if ($LASTEXITCODE -ne 0) { throw "Build failed: $project" }
}
```

### Bước 2: Chạy bài kiểm tra nhanh

Trong cùng cửa sổ terminal, chạy:

```powershell
& $dotnet run --project 03-GettingStarted/tests/dotnet/SmokeTests.csproj
if ($LASTEXITCODE -ne 0) { throw "Smoke tests failed" }
```

Hai dòng cuối của một lượt chạy thành công là:

```text
PASS clients: stdio Sum 4; unapproved model tool call rejected (no cloud request).
PASS Module 03: calculator units and five MCP servers, protocol 2026-07-28.
```

Nếu PowerShell không tìm thấy SDK, hãy chạy `& $dotnet --list-sdks` và tìm
`10.0.404`. Nếu thiếu tệp DLL, hãy chạy lại bước 1 từ thư mục gốc của kho lưu trữ:
trình chạy tìm `bin/Debug/net10.0`, chứ không tìm bản dựng Release.

## Các bài kiểm tra bao gồm những gì

Client yêu cầu `2026-07-28` mà không chuyển về một phiên bản cũ hơn.
Client sử dụng `server/discover` để tìm hiểu khả năng được từng máy chủ hỗ trợ, `tools/list`
để liệt kê công cụ của máy chủ và `tools/call` để gọi từng công cụ. Các bài kiểm tra cũng kiểm tra
kiểu kết quả, thông tin bộ nhớ đệm, thứ tự nhất quán và lỗi phiên bản
không được hỗ trợ (`-32022`). Các yêu cầu HTTP tự mang thông tin định tuyến;
chúng không cần quy trình bắt tay khởi tạo kiểu cũ hoặc tiêu đề phiên.

Các bài kiểm thử đơn vị số học kiểm tra trực tiếp máy tính, bao gồm số nguyên tố
và phép chia cho không. Client cơ bản phải in ra `Result: Sum 4`. Với
client mô hình, bản thay thế yêu cầu gọi `add`; nếu không có phê duyệt tương tác
client sẽ từ chối lời gọi trước khi gửi đến máy chủ MCP.

Trình chạy cũng biên dịch `02-client/client_example_csharp.cs`
trong một dự án tạm thời rồi thực thi dự án đó với máy chủ stdio thực.

Ba bước kiểm tra hợp đồng xác định rõ hành vi của SDK mà một lần nâng cấp phiên bản có thể làm thay đổi.
Mỗi bước chạy một máy chủ và client trong cùng tiến trình rồi đọc JSON truyền trên đường truyền:

- **Cố định giao thức.** Một client có `McpClientOptions.ProtocolVersion` được đặt thành
  `2026-07-28` sẽ gửi phiên bản đó trong từng yêu cầu `_meta`. Khi gặp một máy chủ
  chỉ hỗ trợ `2025-11-25`, client sẽ thất bại thay vì chuyển về
  `initialize`.
- **Đầu ra có cấu trúc nullable.** Một `null` thành viên mà lược đồ đầu ra của công cụ yêu cầu
  được ghi dưới dạng `null`, còn kết quả vô hướng `null` được
  chấp nhận. Lược đồ không cho phép `null` sẽ từ chối kết quả đó.
- **Nội dung có chú giải.** Nội dung `annotations` (đối tượng nhận và mức độ ưu tiên) cùng
  liên kết tài nguyên `icons` được giữ nguyên qua lượt chuyển đổi. Vai trò đối tượng nhận không xác định sẽ bị từ chối.

Các bước kiểm tra nullable và có chú giải thất bại trên C# SDK 2.4.0, phiên bản đã loại bỏ các thành viên
bắt buộc `null` và trả về `-32603` cho nội dung có chú giải. Phiên bản
2.4.1 đã khắc phục cả hai vấn đề.

Các máy chủ này công bố công cụ, chứ không phải tài nguyên hay prompt. Bộ kiểm thử không
kiểm tra các lời gọi dịch vụ đám mây thực, Docker, triển khai, trình chỉnh sửa tương tác hoặc việc
xuất bản ahead-of-time (dựng một tệp thực thi độc lập).
Không cần thông tin xác thực hay dịch vụ tính phí.

## Kiểm tra bằng Inspector CLI

Để tự kiểm tra từng kết quả, hãy dùng Node.js 26.14.0 LTS và
[Inspector 2.18.0](https://github.com/modelcontextprotocol/inspector/releases/tag/2.18.0).
Bước tùy chọn này tách biệt với các bài kiểm thử SDK.

Truyền `--protocol-era modern` để kiểm tra giao thức của bài học này. Khởi chạy một
tệp DLL đã biên dịch thay vì `dotnet run` để đầu ra của quá trình dựng không xuất hiện
trên kết nối. Nếu registry của bạn không có phiên bản Inspector đã ghim,
hãy dùng bản phát hành mã nguồn tương ứng thay vì một phiên bản cũ hơn.

Làm theo [hướng dẫn dựng từ mã nguồn Inspector](../../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/inspector/README.md)
cho đến bước kiểm tra phiên bản. Trong phiên PowerShell đó, `$inspector` lưu giữ
đường dẫn tuyệt đối đến tệp CLI đã dựng. Quay lại thư mục gốc của kho lưu trữ này,
sau đó liệt kê công cụ của máy chủ đầu tiên và gọi `add`:

```powershell
$dotnet = if ($env:DOTNET_HOST_PATH) { $env:DOTNET_HOST_PATH } else { "dotnet" }
$assembly = "03-GettingStarted\01-first-server\solution\dotnet\bin\Debug\net10.0\dotnet.dll"
$cli = @($inspector, $dotnet, $assembly)
$options = @("--protocol-era", "modern", "--connect-timeout", "15000",
    "--format", "json")
node @cli --method tools/list @options
node @cli --method tools/call --tool-name add --tool-arg a=2 b=4 @options
```

Danh sách có chứa `add`; lệnh gọi trả về văn bản `Sum 6`. Đối với HTTP, trước tiên hãy khởi động
mẫu HTTP rồi thay các đối số tệp thực thi và DLL bằng
`http://127.0.0.1:3001/mcp --transport http`. Sử dụng tên công cụ `add_numbers`;
văn bản kết quả của nó là `6`. Đầu ra JSON của CLI bao bọc dữ liệu công cụ trong `result`.
Các lệnh này không kiểm tra giao diện Inspector tương tác.

## Quét phần phụ thuộc gốc

Để kiểm tra các dự án và gói mà chúng phụ thuộc, hãy dùng cùng
phiên PowerShell như ở bước 1:

```powershell
foreach ($project in $projects) {
    & $dotnet list $project package --vulnerable --include-transitive
    if ($LASTEXITCODE -ne 0) { throw "NuGet scan failed: $project" }
}
```

Hãy xem cả đầu ra của trình quét lẫn mã thoát của nó. Lệnh chạy thành công vẫn có thể
báo cáo các gói dễ bị tấn công; nguồn thông tin khuyến cáo không khả dụng không đồng nghĩa với việc
quét sạch.

## Kiểm tra mức độ hiểu bài

Vì sao lời gọi mô hình giả lập không chạy công cụ? Bài kiểm tra chạy mà không có
phê duyệt tương tác, nên client từ chối lời gọi được đề xuất.

## Tóm tắt và bước tiếp theo

Các bước kiểm tra cục bộ kết nối một client thực với các mẫu mà không gọi đến một mô hình
đang hoạt động. Quay lại [Kiểm thử và gỡ lỗi](../../08-testing/README.md) để
chọn một bước kiểm tra cho máy chủ của riêng bạn.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Tuyên bố miễn trừ trách nhiệm**:
Tài liệu này đã được dịch bằng dịch vụ dịch thuật AI [Co-op Translator](https://github.com/Azure/co-op-translator). Mặc dù chúng tôi cố gắng đảm bảo độ chính xác, xin lưu ý rằng bản dịch tự động có thể chứa lỗi hoặc sai sót. Tài liệu gốc bằng ngôn ngữ gốc nên được coi là nguồn tin chính thức. Đối với thông tin quan trọng, nên sử dụng dịch vụ dịch thuật chuyên nghiệp bởi con người. Chúng tôi không chịu trách nhiệm về bất kỳ hiểu lầm hoặc giải thích sai nào phát sinh từ việc sử dụng bản dịch này.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->