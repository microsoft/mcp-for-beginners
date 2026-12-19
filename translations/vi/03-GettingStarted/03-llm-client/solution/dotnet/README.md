# Chạy ví dụ này

Bài học này hướng đến [đặc tả MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28) với SDK C# chính thức# 2.4.1.

Chạy một ứng dụng khách .NET kết nối mô hình với máy chủ máy tính cục bộ.

## Bạn sẽ học được gì

Chuyển đổi các công cụ MCP thành định nghĩa công cụ cho mô hình và thực thi công cụ được chọn.

## Điều kiện tiên quyết

> [!NOTE]
> Triển khai một mô hình đang hoạt động, chẳng hạn như `gpt-5.1` trong Microsoft Foundry và cấu hình
> điểm cuối, khóa API và tên triển khai của mô hình.
>
> ```bash
> # zsh/bash
> export AZURE_OPENAI_ENDPOINT="https://<resource-name>.openai.azure.com"
> export AZURE_OPENAI_API_KEY="<api-key>"
> export AZURE_OPENAI_DEPLOYMENT="gpt-5.1"
> ```
>
> ```powershell
> # PowerShell
> $env:AZURE_OPENAI_ENDPOINT = "https://<resource-name>.openai.azure.com"
> $env:AZURE_OPENAI_API_KEY = "<api-key>"
> $env:AZURE_OPENAI_DEPLOYMENT = "gpt-5.1"
> ```

Sử dụng [SDK .NET 10 phiên bản 10.0.404](https://dotnet.microsoft.com/download/dotnet/10.0) (môi trường chạy 10.0.15).
Sử dụng bản sao đầy đủ của kho lưu trữ và chạy các lệnh từ thư mục này. Các yêu cầu đến nhà cung cấp
có thể phát sinh phí. Lời nhắc phép tính cố định và các định nghĩa công cụ
được gửi đến nhà cung cấp mô hình; hãy dùng ví dụ không nhạy cảm nếu bạn thay đổi chúng.
Các đối số gọi công cụ sẽ được in ra, vì vậy hãy xem lại đầu ra trước khi chia sẻ.

Ứng dụng khách MCP cố định phiên bản giao thức `2026-07-28` để quá trình khám phá và siêu dữ liệu của từng yêu cầu không âm thầm chuyển về cơ chế bắt tay cũ. Ứng dụng khách OpenAI gọi trực tiếp mô hình; ví dụ này không sử dụng tính năng lấy mẫu MCP do máy chủ khởi tạo.

## Xây dựng máy chủ

Ứng dụng khách khởi chạy máy chủ .NET đã biên dịch từ `02-client/solution/server`, vì vậy hãy xây dựng máy chủ trước:

```sh
cd ../../../02-client/solution/server
dotnet build
cd ../../../03-llm-client/solution/dotnet
```

## Cài đặt thư viện

```sh
dotnet restore
```

Thao tác này cài đặt ứng dụng khách OpenAI .NET và SDK Model Context Protocol.

## Chạy

```sh
dotnet run
```

Với một mô hình chọn công cụ `add` công cụ, hãy xem lại tên và các đối số của công cụ rồi
nhập `y` để phê duyệt. Từ chối hoặc nhập liệu không tương tác sẽ khiến thao tác bị từ chối an toàn. Đầu ra
có thể giống như sau; lựa chọn và phản hồi của mô hình có thể khác nhau.

```text
Setting up stdio transport
Listing tools
Connected to server with tools: add
Tool description: Adds two numbers
Tool parameters: {"type":"object","properties":{"a":{"type":"integer"},"b":{"type":"integer"}},"required":["a","b"]}
Tool definition: OpenAI.Chat.ChatTool
MCP Tools def: 0: OpenAI.Chat.ChatTool
Approve tool call {"tool":"add","arguments":{"a":2,"b":4}}? [y/N] y
Sum 6
```

Ứng dụng khách liệt kê các công cụ của máy chủ, cung cấp định nghĩa của chúng cho mô hình
và in kết quả khi mô hình chọn một công cụ. Ví dụ này không gửi
kết quả của công cụ trở lại mô hình để nhận phản hồi tiếp theo.

## Kiểm thử không cần thông tin xác thực đám mây

Từ bản sao đầy đủ của kho lưu trữ, hãy làm theo [hướng dẫn kiểm thử .NET](../../../tests/dotnet/README.md). Bộ kiểm thử khởi chạy một điểm cuối mô hình giả lập cục bộ, kiểm tra định nghĩa công cụ được tạo ra và xác minh rằng lệnh gọi công cụ không tương tác sẽ bị từ chối. Bộ kiểm thử không gọi dịch vụ đám mây và không cần thông tin xác thực.

Để chạy trực tiếp trên Microsoft Foundry, cần có thông tin xác thực và một triển khai đang hoạt động.
Mô hình giả lập không xác thực quyền truy cập đám mây hoặc tình trạng khả dụng của mô hình.

## Khắc phục sự cố

Nếu ứng dụng khách không thể khởi chạy máy chủ, hãy kiểm tra xem `dotnet build` đã hoàn tất trong
thư mục máy chủ chưa. Nếu gặp lỗi từ nhà cung cấp, hãy kiểm tra điểm cuối, tên triển khai
và khóa API trong cùng cửa sổ dòng lệnh; đừng chia sẻ khóa.

## Kiểm tra mức độ hiểu bài

Mô hình giả lập ngoại tuyến có xác minh quyền truy cập vào triển khai đám mây của bạn không? Không. Mô hình này kiểm thử
ứng dụng khách và máy chủ MCP mà không gửi yêu cầu lên đám mây.

## Tóm tắt

Ứng dụng khách cung cấp định nghĩa công cụ MCP cho mô hình và gọi máy chủ.

## Tiếp theo

Tiếp tục với [sử dụng máy chủ trong VS Code](../../../04-vscode/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Tuyên bố miễn trừ trách nhiệm**:
Tài liệu này đã được dịch bằng dịch vụ dịch thuật AI [Co-op Translator](https://github.com/Azure/co-op-translator). Mặc dù chúng tôi cố gắng đảm bảo độ chính xác, xin lưu ý rằng bản dịch tự động có thể chứa lỗi hoặc sai sót. Tài liệu gốc bằng ngôn ngữ gốc nên được coi là nguồn tin chính thức. Đối với thông tin quan trọng, nên sử dụng dịch vụ dịch thuật chuyên nghiệp bởi con người. Chúng tôi không chịu trách nhiệm về bất kỳ hiểu lầm hoặc giải thích sai nào phát sinh từ việc sử dụng bản dịch này.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->