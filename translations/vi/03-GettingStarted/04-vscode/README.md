# Sử dụng máy chủ trong chế độ Tác tử GitHub Copilot

Bài học này áp dụng [Đặc tả MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Cấp độ:** Người mới bắt đầu. **Thời lượng dự kiến:** 45–90 phút, không tính thời gian thiết lập.
**Điều kiện tiên quyết:** [Tạo một ứng dụng khách](../02-client/README.md), một MCP cục bộ
server, Visual Studio Code và tiện ích mở rộng GitHub Copilot.
Bài tập sử dụng Node.js 26.14.0 LTS và một bản sao đầy đủ của kho lưu trữ.

**Lộ trình:** [Trước đó: Ứng dụng khách có LLM](../03-llm-client/README.md) |
[Tiếp theo: Truyền tải stdio](../05-stdio-server/README.md).

Visual Studio Code cùng GitHub Copilot là một máy chủ MCP. Máy chủ tạo một
ứng dụng khách MCP cho mỗi máy chủ, giúp các công cụ của máy chủ đó khả dụng trong
trình soạn thảo của bạn. Ví dụ: máy chủ GitHub MCP có thể cho phép bạn làm việc với GitHub thông qua
lời nhắc thay vì phải nhập từng lệnh trong terminal.

## Tổng quan

Bài học này trình bày cách kết nối máy chủ MCP với phiên Copilot trong
Visual Studio Code.

## Mục tiêu học tập

Sau khi hoàn thành bài học này, bạn sẽ có thể:

- Sử dụng máy chủ MCP thông qua Visual Studio Code.
- Chạy các chức năng như công cụ thông qua GitHub Copilot.
- Cấu hình Visual Studio Code để tìm và quản lý máy chủ MCP của bạn.

## Cách sử dụng

Sử dụng giao diện VS Code để thêm máy chủ vào phiên Copilot. Xem xét lệnh và quyền
của máy chủ trước khi khởi chạy.

### Các ví dụ giao diện trước đây

Những ảnh chụp màn hình này minh họa giao diện trước đây. Hãy làm theo các bước hiện tại
bên dưới dành cho phiên Copilot.

![Menu chế độ trò chuyện trước đây, với chế độ Tác tử được chọn.](../../../../translated_images/vi/chat-mode-agent.729a22473f822216.webp)
![Bộ chọn công cụ trước đây, liệt kê các công cụ của máy chủ fetch và memory.](../../../../translated_images/vi/agent-mode-select-tools.522c7ba5df0848f8.webp)
![Danh sách máy chủ trước đây, hiển thị các máy chủ fetch và memory đã dừng.](../../../../translated_images/vi/mcp-list-servers.fce89eefe3f30032.webp)

Trong các phần tiếp theo, chúng ta sẽ tìm hiểu thêm về cách sử dụng giao diện trực quan.

## Phương pháp

Sau đây là cách tiếp cận tổng quát:

- Cấu hình một tệp để tìm máy chủ MCP của chúng ta.
- Khởi động/Kết nối với máy chủ đó để liệt kê các chức năng của nó.
- Sử dụng các chức năng đó thông qua giao diện GitHub Copilot Chat.

Tuyệt, giờ đã hiểu quy trình, hãy thử sử dụng máy chủ MCP thông qua Visual Studio Code trong một bài tập.

## Bài tập: Sử dụng máy chủ

Trong bài tập này, chúng ta sẽ cấu hình Visual Studio Code để tìm máy chủ MCP của bạn, nhờ đó có thể sử dụng máy chủ từ giao diện GitHub Copilot Chat.

### -1- Tạo máy chủ

Ví dụ này giả định rằng bạn đã mở kho lưu trữ này trong VS Code; ví dụ bắt đầu bằng
[máy chủ đầu tiên viết bằng TypeScript](../01-first-server/solution/typescript/README.md).
Trước tiên, hãy tạo máy chủ đó trong thư mục dự án riêng của nó:

```bash
cd 03-GettingStarted/01-first-server/solution/typescript
npm install
npm run build
```

### -2- Thêm máy chủ vào Copilot

1. Trong phiên trò chuyện VS Code, chọn **Copilot** làm đích của phiên.
1. Mở Command Palette, chạy **MCP: Add Server**, và chọn **Command
   (stdio)**.
1. Nhập `node` rồi đến đường dẫn tuyệt đối tới
   `01-first-server/solution/typescript/build/index.js` tệp trong bản sao kho lưu trữ của bạn.
   Đặt đường dẫn trong dấu ngoặc kép nếu đường dẫn có chứa khoảng trắng.
1. Đặt tên cho máy chủ `hello-mcp`, rồi chọn **Global** > **Copilot Global**.
   Xem xét lời nhắc xác nhận độ tin cậy của máy chủ trước khi chấp nhận.

Quy trình thiết lập có hướng dẫn sử dụng cấu hình gốc của Copilot. Định dạng cũ hơn
`.vscode/mcp.json` `servers` do trình soạn thảo quản lý và thuộc về
harness Local không còn được dùng; các mục hiện có đủ điều kiện có thể được chuyển tiếp, nhưng
không nên dùng làm mặc định cho một thiết lập Copilot mới. Xem
[tài liệu tham khảo về cấu hình](https://code.visualstudio.com/docs/agents/reference/mcp-configuration)
để biết cách chia sẻ trong không gian làm việc và khả năng tương thích.

### -3- Chạy một công cụ

1. Yêu cầu Copilot sử dụng công cụ `hello-mcp` cộng để cộng 22 và 1.
1. Xem xét và phê duyệt lệnh gọi công cụ nếu được nhắc. Kiểm tra chi tiết lệnh gọi công cụ
   để xác nhận rằng công cụ đã sử dụng `add` và trả về 23.

Nếu máy chủ không khởi động, hãy kiểm tra đường dẫn tuyệt đối, xác nhận rằng `node` có trong
PATH của bạn, rồi kiểm tra đầu ra của máy chủ thông qua **MCP: List Servers**. Để
được trợ giúp thêm, hãy xem [hướng dẫn khắc phục sự cố MCP](https://code.visualstudio.com/docs/agents/run/manage-mcp-servers).

## Bài tập

Thêm máy chủ vào Copilot, gọi công cụ `add` của nó và kiểm tra kết quả.
Sau đó, tắt máy chủ khi bạn không còn cần đến nó.

## Lời giải

[Lời giải](./solution/README.md)

## Điểm chính cần ghi nhớ

Sau đây là những điểm chính cần ghi nhớ từ chương này:

- Visual Studio Code cùng GitHub Copilot là một máy chủ, tạo ứng dụng khách cho
  mỗi máy chủ MCP mà nó kết nối.
- Giao diện GitHub Copilot Chat là nơi bạn tương tác với các máy chủ.
- Cấu hình gốc của Copilot khác với định dạng cũ do trình soạn thảo quản lý.
  Không đưa khóa API vào các tệp cấu hình được chia sẻ.

## Kiểm tra mức độ hiểu bài

Tại sao cần kiểm tra cả lệnh gọi công cụ lẫn phản hồi trò chuyện? Chi tiết lệnh gọi công cụ
cho biết công cụ MCP nào đã được gọi và công cụ đó trả về kết quả gì.

## Ví dụ

- [Máy tính Java](../samples/java/calculator/README.md)
- [.NET Calculator](../samples/csharp/README.md)
- [Máy tính JavaScript](../samples/javascript/README.md)
- [Máy tính TypeScript](../samples/typescript/README.md)
- [Máy tính Python](../samples/python/README.md)

## Tài nguyên bổ sung

- [Tài liệu Visual Studio](https://code.visualstudio.com/docs/copilot/chat/mcp-servers)

## Tiếp theo là gì

- Tiếp theo: [Tạo máy chủ stdio](../05-stdio-server/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Tuyên bố miễn trừ trách nhiệm**:
Tài liệu này đã được dịch bằng dịch vụ dịch thuật AI [Co-op Translator](https://github.com/Azure/co-op-translator). Mặc dù chúng tôi cố gắng đảm bảo độ chính xác, xin lưu ý rằng bản dịch tự động có thể chứa lỗi hoặc sai sót. Tài liệu gốc bằng ngôn ngữ gốc nên được coi là nguồn tin chính thức. Đối với thông tin quan trọng, nên sử dụng dịch vụ dịch thuật chuyên nghiệp bởi con người. Chúng tôi không chịu trách nhiệm về bất kỳ hiểu lầm hoặc giải thích sai nào phát sinh từ việc sử dụng bản dịch này.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->