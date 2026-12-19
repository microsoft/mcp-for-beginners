# Bài 3.14 đã được chuyển đến đâu: yêu cầu người dùng hoặc mô hình

Bài học này hướng đến [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Các ví dụ độc lập về tóm tắt blog và mô tả sản phẩm đã bị
xóa. Sampling đã bị khai tử theo SEP-2577, ngay cả khi payload của nó được gửi
thông qua một yêu cầu nhiều lượt khứ hồi (MRTR). Các phần triển khai mới nên sử dụng
API trực tiếp của nhà cung cấp mô hình. Xem [danh mục tính năng không còn được khuyến nghị](https://modelcontextprotocol.io/specification/2026-07-28/deprecated)
và [nhật ký thay đổi phiên bản](https://modelcontextprotocol.io/specification/2026-07-28/changelog).

## Nội dung này được thay thế bằng gì

Chọn hàng phù hợp với điều bạn muốn thực hiện:

| Bạn muốn… | Đi đến | Lý do |
| --- | --- | --- |
| **Yêu cầu người dùng** một giá trị còn thiếu, không nhạy cảm | [3.18 yêu cầu nhiều lượt khứ hồi](../18-multi-round-trip/README.md) | Máy chủ trả về một `input_required` kết quả kèm theo yêu cầu elicitation, rồi client thử lại với câu trả lời của người dùng. Có thể chạy các ví dụ bằng Python, TypeScript và C# có thể chạy được. |
| **Yêu cầu mô hình** tạo văn bản từ máy chủ của bạn | [5.6 Gọi trực tiếp mô hình](../../05-AdvancedTopics/mcp-sampling/README.md) | Máy chủ quản lý cấu hình nhà cung cấp, giới hạn chi phí và thông tin xác thực. Cách này cũng thay thế phần so sánh LLM trực tiếp đã bị xóa. |
| **Yêu cầu mô hình** từ client hoặc host của bạn | [3.3 Client LLM](../03-llm-client/README.md) | Client giữ thông tin xác thực của nhà cung cấp, lựa chọn mô hình và quyền phê duyệt công cụ. Các ví dụ bao gồm Python, TypeScript, C#, Java và Rust. |
| **Cung cấp ngữ cảnh cho máy chủ**, chẳng hạn như tài liệu cần dùng | [3.17 lõi không trạng thái](../17-stateless-core/README.md) và [5.4 ngữ cảnh tường minh](../../05-AdvancedTopics/mcp-root-contexts/README.md) | Dùng các tham số được đưa vào danh sách cho phép, URI tài nguyên và handle gắn với bên gọi thay vì một khả năng Roots. |

Giữ trạng thái tiếp diễn ở dạng opaque và phản hồi lại nguyên trạng. Tính toàn vẹn và
thời hạn hết hiệu lực của trạng thái không thay thế việc ủy quyền cho bên gọi hoặc ngăn ghi trùng lặp:
hãy ủy quyền cho từng lần thử lại và dùng cơ chế idempotency bền vững, gắn với bên gọi cho các thao tác đột biến.
Các [kiểm tra Python dùng chung](../tests/python/README.md#protocol-and-security-checks)
vẫn bao gồm kiểm thử giả mạo, hết hạn, yêu cầu/ràng buộc bên gọi và phát lại, với một
fixture kiểm thử chỉ dành cho elicitation.

Lộ trình này vẫn được giữ lại dưới dạng ghi chú thay thế cho các dấu trang hiện có. Không còn
phần giao việc Sampling hay ví dụ Sampling có thể chạy được ở đây.

## Tiếp theo là gì

Tiếp tục với [MCP Apps](../15-mcp-apps/README.md) hoặc quay lại
[lộ trình học tập](../README.md#your-learning-path).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Tuyên bố miễn trừ trách nhiệm**:
Tài liệu này đã được dịch bằng dịch vụ dịch thuật AI [Co-op Translator](https://github.com/Azure/co-op-translator). Mặc dù chúng tôi cố gắng đảm bảo độ chính xác, xin lưu ý rằng bản dịch tự động có thể chứa lỗi hoặc sai sót. Tài liệu gốc bằng ngôn ngữ gốc nên được coi là nguồn tin chính thức. Đối với thông tin quan trọng, nên sử dụng dịch vụ dịch thuật chuyên nghiệp bởi con người. Chúng tôi không chịu trách nhiệm về bất kỳ hiểu lầm hoặc giải thích sai nào phát sinh từ việc sử dụng bản dịch này.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->