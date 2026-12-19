# Bảo mật MCP nâng cao với Azure Content Safety

Bài học này hướng đến [đặc tả MCP 2026-07-28][mcp-spec].
Hãy áp dụng các [yêu cầu về ủy quyền](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)
và [biện pháp thực hành tốt nhất về bảo mật](https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices)
trước khi bổ sung việc kiểm tra nội dung. Lọc nội dung là một lớp phòng thủ,
không phải bằng chứng cho thấy một thao tác được ủy quyền hoặc đầu ra của công cụ an toàn.

[mcp-spec]: https://modelcontextprotocol.io/specification/2026-07-28/

**Trình độ:** Khái niệm từ cơ bản đến trung cấp. **Thời gian ước tính:** 20 phút,
không bao gồm thời gian thiết lập.

**Điều kiện tiên quyết:** Hoàn thành [bài học về bảo mật](./README.md) trước. Một
**nỗ lực jailbreak** cố gắng khiến một hệ thống AI bỏ qua các biện pháp bảo vệ.
Việc kiểm tra nội dung rà soát văn bản để tìm rủi ro; việc này không quyết định liệu người gọi
có quyền hay không. Khái niệm này không cần tài khoản Azure hoặc triển khai.

## Mục tiêu học tập

Sau khi đọc khái niệm này, bạn sẽ có thể:

- Mô tả cách việc kiểm tra nội dung có thể giúp xác định văn bản tiềm ẩn rủi ro.
- Giải thích vì sao kết quả kiểm tra đạt yêu cầu không thể thay thế việc cấp quyền.

Để biết về JWT và MRTR, hãy xem [các thuật ngữ nâng cao](./README.md#terms-for-the-advanced-references).

> **Rủi ro MCP do OWASP đề cập**: [MCP06 - Intent Flow Subversion](https://microsoft.github.io/mcp-azure-security-guide/mcp/mcp06-prompt-injection/)

Azure Content Safety cung cấp nhiều công cụ mạnh mẽ có thể tăng cường bảo mật cho các triển khai MCP của bạn. Để có trải nghiệm triển khai thực tế, xem [Hội thảo An ninh MCP (Sherpa)](https://azure-samples.github.io/sherpa/) Trại 3: An ninh I/O.

## Prompt Shields

AI Prompt Shields của Microsoft giúp phát hiện các nỗ lực chèn lời nhắc trực tiếp và gián tiếp
thông qua:

1. **Phát hiện nâng cao**: Sử dụng học máy để xác định các hướng dẫn độc hại được nhúng trong nội dung.
2. **Spotlighting**: Chuyển đổi văn bản nhập vào để giúp các hệ thống AI phân biệt giữa các hướng dẫn hợp lệ và các đầu vào bên ngoài.
3. **Bộ phân cách và Đánh dấu dữ liệu**: Đánh dấu ranh giới giữa dữ liệu tin cậy và không tin cậy.
4. **Tích hợp Content Safety**: Hoạt động với Azure AI Content Safety để phát hiện các cố gắng jailbreak và nội dung tổn hại.
5. **Cập nhật liên tục**: Microsoft thường xuyên cập nhật các cơ chế bảo vệ trước các mối đe dọa mới nổi.

## Triển khai Azure Content Safety với MCP

Một ứng dụng có thể kết hợp nhiều điều khiển:
- Quét đầu vào trước khi xử lý
- Xác thực đầu ra trước khi trả về
- Sử dụng danh sách chặn cho các mẫu độc hại đã biết
- Tận dụng các mô hình content safety của Azure luôn được cập nhật

## Bảo vệ ranh giới yêu cầu và ranh giới tin cậy

Ủy quyền cho từng yêu cầu một cách độc lập. Xác thực các `_meta` trường
và HTTP `MCP-Protocol-Version`, `Mcp-Method`, và áp dụng `Mcp-Name`
tiêu đề trước khi gửi đi. Không có bước bắt tay MCP hay phiên giao thức nào.
Sử dụng `server/discover`, các đối số công cụ tường minh và trạng thái gắn với chủ thể
trình xử lý như được mô tả trong [danh sách kiểm tra mô-đun](./README.md#secure-the-current-request-model).

Coi tài liệu được truy xuất và đầu ra của công cụ là dữ liệu không đáng tin cậy, ngay cả sau khi một
bộ phân loại chấp nhận chúng. Hạn chế quyền của công cụ, cô lập quyền truy cập hệ thống tệp,
và yêu cầu phê duyệt cho các hành động nhạy cảm. Bộ phát hiện có thể bỏ sót một cuộc tấn công chèn lệnh;
nó tuyệt đối không được cấp quyền mới hoặc thay thế việc xác thực JWT/phạm vi.
Các lần thử lại MRTR cần được cấp phép lại và kiểm tra nội dung.

## Kiểm tra mức độ hiểu của bạn

Một người gọi được ủy quyền yêu cầu tóm tắt một tài liệu được truy xuất. Một dịch vụ kiểm tra nội dung
không đánh dấu tài liệu, nhưng tài liệu chứa một chỉ dẫn
gửi các tệp khác đến nơi khác. Trợ lý có nên gửi chúng không?

**Câu trả lời:** Không. Công cụ phát hiện có thể bỏ sót một cuộc tấn công, và kết quả kiểm tra đạt yêu cầu không
cấp quyền gửi tệp. Hãy coi tài liệu là không đáng tin cậy và hãy cấp phép riêng
cho hành động được đề xuất, đồng thời, nếu thích hợp, yêu cầu phê duyệt.

## Tài nguyên Azure Content Safety

Để tìm hiểu thêm về triển khai Azure Content Safety với các máy chủ MCP của bạn, hãy tham khảo các tài nguyên chính thức này:

1. [Tài liệu Azure AI Content Safety](https://learn.microsoft.com/azure/ai-services/content-safety/) - Tài liệu chính thức về Azure Content Safety.
2. [Tài liệu Prompt Shield](https://learn.microsoft.com/azure/ai-services/content-safety/concepts/jailbreak-detection) - Tìm hiểu cách ngăn chặn các cuộc tấn công chèn lời nhắc.
3. [Tài liệu tham khảo API Content Safety](https://learn.microsoft.com/rest/api/contentsafety/operation-groups) - Tài liệu tham khảo API chi tiết để triển khai Content Safety.
4. [Bắt đầu nhanh: Azure Content Safety với C#](https://learn.microsoft.com/azure/ai-services/content-safety/quickstart-text?pivots=programming-language-csharp) - Hướng dẫn triển khai nhanh bằng C#.
5. [Thư viện máy khách Content Safety](https://learn.microsoft.com/azure/ai-services/content-safety/quickstart-text) - Thư viện máy khách cho nhiều ngôn ngữ lập trình.
6. [Phát hiện các nỗ lực jailbreak](https://learn.microsoft.com/azure/ai-services/content-safety/concepts/jailbreak-detection) - Hướng dẫn cụ thể về cách phát hiện và ngăn chặn các nỗ lực jailbreak.
7. [Các phương pháp bảo mật tốt nhất cho Azure AI](https://learn.microsoft.com/azure/security/fundamentals/ai-security-best-practices) - Hướng dẫn phòng thủ chuyên sâu, bao gồm lọc nội dung và Prompt Shields.

Để triển khai chi tiết hơn, xem hướng dẫn [Triển khai Azure Content Safety](./azure-content-safety-implementation.md) của chúng tôi.

## Điểm chính

Việc kiểm tra nội dung giúp nhận diện văn bản có rủi ro nhưng không biến nội dung không đáng tin cậy
thành một chỉ dẫn được ủy quyền.

## Tiếp theo

- Trước đó: [Bài học về bảo mật](./README.md)
- Tiếp theo (không bắt buộc): [Mẫu triển khai Azure Content Safety](./azure-content-safety-implementation.md)
- Quay lại: [Tổng quan mô-đun bảo mật](./README.md)
- Tiếp tục lộ trình chính: [Xác thực đơn giản](../03-GettingStarted/11-simple-auth/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Tuyên bố miễn trừ trách nhiệm**:
Tài liệu này đã được dịch bằng dịch vụ dịch thuật AI [Co-op Translator](https://github.com/Azure/co-op-translator). Mặc dù chúng tôi cố gắng đảm bảo độ chính xác, xin lưu ý rằng bản dịch tự động có thể chứa lỗi hoặc sai sót. Tài liệu gốc bằng ngôn ngữ gốc nên được coi là nguồn tin chính thức. Đối với thông tin quan trọng, nên sử dụng dịch vụ dịch thuật chuyên nghiệp bởi con người. Chúng tôi không chịu trách nhiệm về bất kỳ hiểu lầm hoặc giải thích sai nào phát sinh từ việc sử dụng bản dịch này.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->