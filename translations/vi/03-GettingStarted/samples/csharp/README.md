# Dịch vụ MCP Máy tính Cơ bản

Bài học này hướng đến [đặc tả MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28) với SDK C chính thức# 2.4.1.

Dịch vụ này cung cấp các phép tính cơ bản thông qua Model Context Protocol (MCP). Dịch vụ được thiết kế làm ví dụ đơn giản cho người mới tìm hiểu về cách triển khai MCP.

Để biết thêm thông tin, hãy xem [SDK# C](https://github.com/modelcontextprotocol/csharp-sdk)

## Bạn sẽ học được gì

Kết nối một máy chủ với máy tính cục bộ và kiểm tra kết quả của một công cụ.

## Điều kiện tiên quyết và kiểm thử tự động

Sử dụng [.NET 10 SDK 10.0.404](https://dotnet.microsoft.com/download/dotnet/10.0) (runtime 10.0.15). Từ bản sao đầy đủ của kho lưu trữ, hãy làm theo [hướng dẫn kiểm thử .NET](../../tests/dotnet/README.md) để biên dịch ví dụ và chạy các bài kiểm thử đơn vị số học cùng một bài kiểm thử khói `2026-07-28` stdio nghiêm ngặt.
Xem lại [bài học về máy chủ đầu tiên](../../01-first-server/README.md).

SDK xử lý việc khám phá, siêu dữ liệu theo từng yêu cầu và các gói kết quả. Bài kiểm thử khói gọi mọi công cụ và xác minh rằng phép chia cho số không trả về lỗi công cụ.

## Tính năng

Dịch vụ máy tính này cung cấp các khả năng sau:

1. **Các phép tính số học cơ bản**:
   - Cộng hai số
   - Trừ một số cho số khác
   - Nhân hai số
   - Chia một số cho số khác (với kiểm tra chia cho số không)

## Cấu hình

Để bắt đầu một phiên Copilot mới, hãy làm theo [bài học về VS Code](../../04-vscode/README.md)
để thêm một máy chủ **lệnh (stdio)** . Sử dụng `dotnet run --project` theo sau là
đường dẫn tuyệt đối đến `03-GettingStarted/samples/csharp/src/calculator.csproj`
trong bản sao kho lưu trữ của bạn. Đặt đường dẫn trong dấu ngoặc kép nếu có khoảng trắng.

Cấu hình do trình soạn thảo quản lý sau đây dành cho
harness Local đã lỗi thời. Lời nhắc đầu vào của nó không thể được chuyển tiếp đến Copilot. Xem
[tài liệu tham khảo về cấu hình](https://code.visualstudio.com/docs/agents/reference/mcp-configuration)
trước khi sử dụng lại.

1. **Cấu hình máy chủ MCP cũ**:
   - Mở không gian làm việc của bạn trong VS Code.
   - Tạo một `.vscode/mcp.json` tệp trong thư mục không gian làm việc để cấu hình máy chủ MCP. Ví dụ về cấu hình:

     ```jsonc
     {
       "inputs": [
         {
           "type": "promptString",
           "id": "repository-root",
           "description": "The absolute path to the repository root"
         }
       ],
       "servers": {
         "calculator-mcp-dotnet": {
           "type": "stdio",
           "command": "dotnet",
           "args": [
             "run",
             "--project",
             "${input:repository-root}/03-GettingStarted/samples/csharp/src/calculator.csproj"
           ]
         }
       }
     }
     ```

   - Bạn sẽ được yêu cầu nhập thư mục gốc của kho lưu trữ GitHub; có thể lấy đường dẫn này từ lệnh, `git rev-parse --show-toplevel`.

## Sử dụng dịch vụ

Dịch vụ cung cấp các điểm cuối API sau thông qua giao thức MCP:

- `add(numberA, numberB)`: Cộng hai số với nhau
- `subtract(numberA, numberB)`: Lấy số thứ hai trừ số thứ nhất
- `multiply(numberA, numberB)`: Nhân hai số
- `divide(numberA, numberB)`: Chia số thứ nhất cho số thứ hai (với kiểm tra chia cho số không)
- `is_prime(number)`: Kiểm tra xem một số có phải là số nguyên tố hay không

## Kiểm thử bằng Github Copilot Chat trong VS Code

1. Hãy thử gửi yêu cầu đến dịch vụ bằng giao thức MCP. Ví dụ, bạn có thể hỏi:
   - "Cộng 5 và 3"
   - "Lấy 10 trừ 4"
   - "Nhân 6 với 7"
   - "Chia 8 cho 2"
   - "37854 có phải là số nguyên tố không?"
2. Chọn các công cụ của máy chủ máy tính đã cấu hình trong Copilot. Xem lại
   chi tiết lệnh gọi công cụ và kết quả để xác nhận công cụ đã chạy.


## Phiên bản đóng gói trong container

Giải pháp trước đó rất phù hợp khi bạn đã cài đặt .NET SDK và có đủ mọi thành phần phụ thuộc. Tuy nhiên, nếu muốn chia sẻ giải pháp hoặc chạy giải pháp trong một môi trường khác, bạn có thể sử dụng phiên bản đóng gói trong container.

1. Khởi động Docker và đảm bảo Docker đang chạy.
1. Từ một cửa sổ dòng lệnh, chuyển đến thư mục `03-GettingStarted\samples\csharp\src` 
1. Để tạo ảnh Docker cục bộ cho dịch vụ máy tính, hãy chạy:
   ```bash
   docker build -t mcp-calculator .
   ``` 

Việc phát hành ảnh là tùy chọn và cần có registry cùng quyền truy cập phù hợp.
Ví dụ cục bộ không yêu cầu tải ảnh lên.

## Sử dụng phiên bản Docker với cấu hình cũ

Cấu hình sau đây `servers` và `envFile` là ví dụ do trình soạn thảo quản lý, không phải cấu hình Copilot
nguyên bản. Để bắt đầu một phiên Copilot mới, hãy thêm lệnh
`docker run --rm -i mcp-calculator` bằng cách sử dụng **MCP: Thêm máy chủ** thay thế.

1. Trong tệp `.vscode/mcp.json` , hãy thay cấu hình máy chủ bằng cấu hình sau:
   ```json
    {
      "servers": {
        "mcp-calculator": {
          "command": "docker",
          "args": [
            "run",
            "--rm",
            "-i",
            "mcp-calculator"
          ],
          "envFile": "",
          "env": {}
        }
      }
    }
   ```
   Cờ `--rm` sẽ xóa container sau khi dừng, còn `-i` giữ
   đầu vào tiêu chuẩn luôn mở để nhận thông điệp MCP. Đối số cuối cùng là ảnh cục bộ.

## Kiểm thử phiên bản Docker

Trong cấu hình cũ do trình soạn thảo quản lý, hãy khởi động máy chủ bằng thao tác
**Bắt đầu** . Trong phiên Copilot, hãy sử dụng lệnh đã cấu hình.
Sau đó, yêu cầu máy tính thực hiện một phép tính và kiểm tra kết quả của công cụ.

## Khắc phục sự cố

Nếu máy chủ không khởi động, hãy kiểm tra đường dẫn dự án và .NET SDK đã chọn.
Với tùy chọn container, hãy xác minh Docker đang chạy và ảnh cục bộ
đã được tạo thành công.

## Kiểm tra mức độ hiểu bài

Tại sao lệnh Docker lại sử dụng `-i`? Cờ này giữ đầu vào tiêu chuẩn luôn mở để nhận
thông điệp MCP.

## Tóm tắt

Máy tính cục bộ cung cấp các công cụ tính toán số học và kiểm tra số nguyên tố qua stdio.

## Tiếp theo

Tiếp tục với [ứng dụng khách đầu tiên của bạn](../../02-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Tuyên bố miễn trừ trách nhiệm**:
Tài liệu này đã được dịch bằng dịch vụ dịch thuật AI [Co-op Translator](https://github.com/Azure/co-op-translator). Mặc dù chúng tôi cố gắng đảm bảo độ chính xác, xin lưu ý rằng bản dịch tự động có thể chứa lỗi hoặc sai sót. Tài liệu gốc bằng ngôn ngữ gốc nên được coi là nguồn tin chính thức. Đối với thông tin quan trọng, nên sử dụng dịch vụ dịch thuật chuyên nghiệp bởi con người. Chúng tôi không chịu trách nhiệm về bất kỳ hiểu lầm hoặc giải thích sai nào phát sinh từ việc sử dụng bản dịch này.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->