# Bài tập ứng dụng oẳn tù tì

Bài học này hướng đến [Đặc tả MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Đây là bộ khởi đầu stdio, không phải tập hợp các tệp để sao chép vào một dự án khác.

## Những gì bạn sẽ học

Mở rộng cách trình bày kết quả của một công cụ trong ứng dụng MCP.

## Điều kiện tiên quyết

Ôn lại [bài học MCP Apps](../../README.md) và sử dụng Node.js 26.14.0 LTS
với bản sao đầy đủ của kho lưu trữ.

## Xây dựng và chạy

Từ thư mục này:

```sh
cd my-app
npm ci
npm run build
```

Từ `my-app`, hãy cấu hình một máy chủ hiện đại hỗ trợ MCP Apps để khởi động máy chủ
bằng `node --import tsx main.ts`, hoặc dùng Inspector để khởi động và gọi máy chủ:

```sh
npx @modelcontextprotocol/inspector@2.18.0 --cli node --import tsx main.ts \
  --protocol-era modern --method tools/call --tool-name play-rps \
  --tool-arg choice=rock
```

Kết quả cho biết thắng, thua hoặc hòa; lựa chọn của máy chủ là ngẫu nhiên.
Host hoặc Inspector khởi chạy máy chủ thông qua đầu vào và đầu ra tiêu chuẩn
(stdio), vì vậy đừng chạy một `npm start` cho kết nối đó.

## Mở rộng ứng dụng

Công cụ `play-rps` liên kết đến gói `ui://get-time/mcp-app.html` tài nguyên đi kèm.
Mở rộng phần trình bày kết quả trong `src/mcp-app.ts`, rồi dựng lại. Hãy dùng
[ví dụ HTTP hoàn chỉnh](../../code/typescript/README.md) để kết nối với
máy chủ trình duyệt đi kèm thay vì cấu hình máy chủ stdio trên máy tính.

## Khắc phục sự cố

Nếu không thể tải tài nguyên giao diện người dùng, hãy tạo lại từ `my-app` để tạo HTML cho nó.
Nếu không thể cài đặt Inspector từ registry của bạn, hãy xem
[phương án thay thế bằng cách biên dịch từ mã nguồn](../../../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/inspector/README.md).

## Kiểm tra mức độ hiểu của bạn

Bộ khởi tạo stdio này có bao gồm máy chủ trình duyệt không? Không. Hãy dùng HTTP được liên kết
làm ví dụ và máy chủ của nó để kiểm thử trên trình duyệt.

## Tóm tắt

Máy chủ hiển thị một tài nguyên ứng dụng được liên kết với `play-rps` công cụ.

## Tiếp theo là gì

So sánh các thay đổi của bạn với [ví dụ HTTP hoàn chỉnh](../../code/typescript/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Tuyên bố miễn trừ trách nhiệm**:
Tài liệu này đã được dịch bằng dịch vụ dịch thuật AI [Co-op Translator](https://github.com/Azure/co-op-translator). Mặc dù chúng tôi cố gắng đảm bảo độ chính xác, xin lưu ý rằng bản dịch tự động có thể chứa lỗi hoặc sai sót. Tài liệu gốc bằng ngôn ngữ gốc nên được coi là nguồn tin chính thức. Đối với thông tin quan trọng, nên sử dụng dịch vụ dịch thuật chuyên nghiệp bởi con người. Chúng tôi không chịu trách nhiệm về bất kỳ hiểu lầm hoặc giải thích sai nào phát sinh từ việc sử dụng bản dịch này.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->