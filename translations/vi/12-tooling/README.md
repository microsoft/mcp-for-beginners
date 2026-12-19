# Công cụ MCP

Bài học này hướng đến [đặc tả MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

## Giai đoạn cuối: Tiến xa hơn

**Trước:** [Các phòng thực hành về cơ sở dữ liệu MCP và RAG](../11-MCPServerHandsOnLabs/README.md)

**Cấp độ:** Trung cấp. **Thời lượng:** 20–40 phút để khám phá phần tổng quan này và
các tài nguyên của phần này, không tính thời gian cài đặt, tải xuống và cấp phát đám mây.

Hãy sử dụng giai đoạn cuối tùy chọn này sau các bài thực hành cơ sở dữ liệu và RAG để kết nối các máy chủ MCP
với một ứng dụng chủ: một
chương trình cung cấp các công cụ của máy chủ cho một tác nhân AI. Bạn không cần một
bản triển khai Azure hoặc cơ sở dữ liệu đang chạy cho các bài tập ở đây.

Bạn hẳn đã hiểu về máy khách, máy chủ, công cụ và cách sử dụng công cụ an toàn từ
[các khái niệm cốt lõi](../01-CoreConcepts/README.md) và
[bảo mật](../02-Security/README.md). Nếu bạn chưa quen thuộc với bất kỳ thuật ngữ nào trong số đó,
hãy xem lại các mô-đun đó trước.

## Chọn bước tiếp theo

1. Làm theo [Sử dụng máy chủ MCP trong ứng dụng GitHub Copilot](./01-copilot-app/README.md)
   để kết nối một máy chủ tài liệu công khai và một máy tính cục bộ, rồi kiểm tra
   kết quả công cụ thực tế. Hướng dẫn này mất 45–90 phút, không tính thời gian thiết lập.
2. So sánh hành vi của ứng dụng host và máy chủ với đặc tả hiện hành. Một
   lần gọi công cụ thành công không chứng minh được phiên bản giao thức nào đã được sử dụng.
3. Dùng các tài nguyên bên dưới để tìm hiểu một máy chủ phù hợp với công việc của bạn. Hãy xem xét
   nhà phát hành, quyền và hướng dẫn bảo mật của máy chủ đó trước khi kết nối.

## Kiểm tra mức độ hiểu của bạn

Trước khi tiếp tục, hãy giải thích sự khác biệt giữa câu trả lời của AI và một công cụ
kết quả. Một câu trả lời có thể được tạo ra mà không cần gọi máy chủ; kết quả của công cụ
cho thấy một lần gọi máy chủ và dữ liệu được trả về.

## Tài nguyên MCP chính thức

- 📘 [Tài liệu MCP](https://modelcontextprotocol.io/) –
  Hướng dẫn chi tiết và hướng dẫn sử dụng
- 📜 [Đặc tả MCP (2026-07-28)](https://modelcontextprotocol.io/specification/2026-07-28/)
  Kiến trúc giao thức và tài liệu tham khảo kỹ thuật
- 🧑‍💻 [Tổ chức GitHub MCP](https://github.com/modelcontextprotocol) –
  SDK mã nguồn mở, công cụ và mã mẫu
- 🌐 [Cộng đồng MCP](https://modelcontextprotocol.io/community/communication) –
  Tham gia thảo luận và đóng góp cho cộng đồng
- 🔒 [Hướng dẫn bảo mật MCP Azure](https://microsoft.github.io/mcp-azure-security-guide/mcp/)
  Các phương pháp bảo mật tốt nhất và biện pháp giảm thiểu rủi ro

## Cộng đồng và hỗ trợ

### Nhận trợ giúp

- **Azure AI Discord**: [Tham gia để được chuyên gia hỗ trợ](https://discord.com/invite/ByRwuEEgH4)
- **Cộng đồng MCP**: [Tham gia các cuộc thảo luận rộng hơn về MCP](https://modelcontextprotocol.io/community/communication)

## Hoàn thành hành trình

Sau phần hướng dẫn, hãy chọn một tác vụ bạn muốn cải thiện bằng MCP, xác định
các công cụ và dữ liệu tối thiểu mà tác vụ cần, rồi xem xét quyền của chúng trước khi kết nối
một máy chủ. Quay lại [trang chủ chương trình học](../README.md) để xem lại một chủ đề hoặc
chia sẻ những gì bạn đã học với cộng đồng ở trên.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Tuyên bố miễn trừ trách nhiệm**:
Tài liệu này đã được dịch bằng dịch vụ dịch thuật AI [Co-op Translator](https://github.com/Azure/co-op-translator). Mặc dù chúng tôi cố gắng đảm bảo độ chính xác, xin lưu ý rằng bản dịch tự động có thể chứa lỗi hoặc sai sót. Tài liệu gốc bằng ngôn ngữ gốc nên được coi là nguồn tin chính thức. Đối với thông tin quan trọng, nên sử dụng dịch vụ dịch thuật chuyên nghiệp bởi con người. Chúng tôi không chịu trách nhiệm về bất kỳ hiểu lầm hoặc giải thích sai nào phát sinh từ việc sử dụng bản dịch này.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->