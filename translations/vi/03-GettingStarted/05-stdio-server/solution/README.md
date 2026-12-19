# Các giải pháp máy chủ MCP stdio

Bài học này hướng đến [đặc tả MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Sau [bài học về stdio](../README.md), hãy chọn một giải pháp. Mỗi hướng dẫn giải thích
các điều kiện tiên quyết về môi trường chạy và cách chạy giải pháp đó. Stdio (đầu vào và đầu ra tiêu chuẩn)
kết nối ứng dụng khách với một tiến trình cục bộ. Hãy dùng Streamable HTTP cho máy chủ được lưu trữ riêng; HTTP+SSE cũ đã không còn được khuyến nghị.
HTTP+SSE cũ đã không còn được khuyến nghị.

Chọn môi trường chạy:

- [TypeScript](./typescript/README.md)
- [Python](./python/README.md)
- [.NET](./dotnet/README.md)

Các giải pháp minh họa việc dùng công cụ qua stdio. Stdio không cần trình lắng nghe HTTP cục bộ
nhưng không thay thế việc triển khai công cụ an toàn hoặc cơ chế cấp quyền. Hãy làm theo
hướng dẫn của từng giải pháp để dùng với ứng dụng khách hỗ trợ giao thức mục tiêu.

## Tiếp theo là gì

Tiếp tục với [Streamable HTTP](../../06-http-streaming/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Tuyên bố miễn trừ trách nhiệm**:
Tài liệu này đã được dịch bằng dịch vụ dịch thuật AI [Co-op Translator](https://github.com/Azure/co-op-translator). Mặc dù chúng tôi cố gắng đảm bảo độ chính xác, xin lưu ý rằng bản dịch tự động có thể chứa lỗi hoặc sai sót. Tài liệu gốc bằng ngôn ngữ gốc nên được coi là nguồn tin chính thức. Đối với thông tin quan trọng, nên sử dụng dịch vụ dịch thuật chuyên nghiệp bởi con người. Chúng tôi không chịu trách nhiệm về bất kỳ hiểu lầm hoặc giải thích sai nào phát sinh từ việc sử dụng bản dịch này.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->