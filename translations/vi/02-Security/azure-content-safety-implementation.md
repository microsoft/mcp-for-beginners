# Triển khai Azure Content Safety với MCP

Bài học này hướng đến [Đặc tả MCP 2026-07-28][mcp-spec].
Áp dụng các yêu cầu hiện hành về [ủy quyền](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)
và [các phương pháp hay nhất chính thức về bảo mật](https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices).
Bài học mô tả một mô hình tích hợp, không phải là một bản triển khai Azure SDK có thể chạy được.
Không có tài nguyên Azure nào được triển khai bằng mẫu ủy quyền cục bộ đi kèm.

[mcp-spec]: https://modelcontextprotocol.io/specification/2026-07-28/

**Cấp độ:** Tài liệu tham khảo thiết kế trung cấp. **Thời gian ước tính:** 20 phút,
không bao gồm thời gian thiết lập.

**Điều kiện tiên quyết:** Đọc [các khái niệm về Azure Content Safety](./azure-content-safety.md)
và hoàn thành [bài học bảo mật](./README.md). **Phần mềm trung gian** là đoạn mã
chạy trong quá trình xử lý yêu cầu; một **bộ phân loại** phân tích nội dung để tìm
các rủi ro tiềm ẩn. Kết quả của bộ phân loại không cấp quyền. Xem
[các thuật ngữ nâng cao](./README.md#terms-for-the-advanced-references) về OAuth
các thuật ngữ về yêu cầu. Trang này mô tả nơi cần đặt các bước kiểm tra; đây không phải là thứ có thể chạy dưới dạng
bản triển khai Azure SDK. Hãy sử dụng hướng dẫn bắt đầu nhanh Azure được liên kết để thiết lập dịch vụ.

## Mục tiêu học tập

Sau khi đọc tài liệu tham khảo thiết kế này, bạn sẽ có thể:

- Đặt việc kiểm tra nội dung và cấp quyền trong luồng yêu cầu.
- Mô tả cách xử lý khi bước kiểm tra nội dung bắt buộc hết thời gian chờ.

> **Rủi ro OWASP MCP được giải quyết**: [MCP06 - Intent Flow Subversion](https://microsoft.github.io/mcp-azure-security-guide/mcp/mcp06-prompt-injection/)

Để tăng cường bảo mật MCP chống lại tấn công tiêm nhắc lệnh, đầu độc công cụ và các lỗ hổng đặc thù AI khác, việc tích hợp Azure Content Safety được khuyến nghị mạnh mẽ. Hướng dẫn triển khai này phù hợp với [Hội nghị Thượng đỉnh Bảo mật MCP (Sherpa)](https://azure-samples.github.io/sherpa/) Trại 3: Bảo mật I/O.

## Tích hợp với MCP Server

Để tích hợp Azure Content Safety với máy chủ MCP của bạn, thêm bộ lọc content safety như middleware trong pipeline xử lý yêu cầu:

1. Khởi tạo bộ lọc trong quá trình khởi động máy chủ.
2. Xác thực từng yêu cầu, xác minh phạm vi và đối số, đồng thời kiểm tra các
   `Host`, `Origin`, dành riêng `_meta`, và các tiêu đề HTTP được phản chiếu.
3. Kiểm tra nội dung không đáng tin cậy trước khi thực thi công cụ. Giữ quyền thực hiện thao tác
   độc lập với quyết định của bộ phân loại nội dung.
4. Kiểm tra nội dung gửi đi trước khi trả về, bao gồm cả nội dung thu được
   từ các công cụ phía sau. Giữ nguyên `resultType` khung bao giao thức.
5. Ghi lại các sự kiện an toàn đã lược bỏ thông tin nhạy cảm và cảnh báo về các vi phạm chính sách mà không
   ghi nhật ký token, dữ liệu cá nhân hoặc nội dung nhạy cảm thô.
6. Khi kiểm tra thất bại, dừng hành động được bảo vệ và trả về một lỗi
   rõ ràng. Không bao giờ tiếp tục như thể bước kiểm tra an toàn đã thành công.

MCP `2026-07-28` không có bắt tay khởi tạo hay phiên giao thức. Hãy dùng
`server/discover` và các đối số tường minh hoặc handle được ràng buộc với principal. Đối với
MRTR, hãy xác thực lại và kiểm tra nội dung trong mỗi lần thử lại; xác minh
`requestState` trước khi sử dụng.
[danh sách kiểm tra mô hình yêu cầu](./README.md#secure-the-current-request-model).

Việc kiểm tra nội dung có thể giúp xác định văn bản không an toàn hoặc có tính đối kháng, nhưng không thể
đảm bảo phát hiện hành vi đầu độc công cụ, đánh cắp dữ liệu hoặc nội dung gây hại.
Hãy sử dụng các biện pháp kiểm tra tính toàn vẹn của công cụ, kiểm soát quyền truy cập và xử lý đầu ra như những biện pháp
phòng vệ riêng biệt.

## Kiểm tra một đường dẫn lỗi

Giả sử dịch vụ kiểm tra hết thời gian chờ trước khi một công cụ thực hiện hành động
mà chính sách của bạn yêu cầu phải kiểm tra. Hãy dừng hành động đó và trả về một
lỗi rõ ràng thay vì coi việc hết thời gian chờ là kết quả đạt yêu cầu. Chỉ thử lại
sau khi yêu cầu mới được cấp phép và việc kiểm tra thành công.

## Thực hành tốt nhất để tích hợp Azure Content Safety

1. **Danh sách chặn tùy chỉnh**: Tạo danh sách chặn tùy chỉnh dành riêng cho các mẫu tiêm nhiễm MCP
2. **Điều chỉnh mức độ nghiêm trọng**: Điều chỉnh ngưỡng mức độ nghiêm trọng dựa trên trường hợp sử dụng cụ thể và mức độ chấp nhận rủi ro của bạn
3. **Phạm vi bao phủ toàn diện**: Áp dụng các bước kiểm tra an toàn nội dung cho mọi dữ liệu đầu vào và đầu ra
4. **Bộ nhớ đệm**: Định khóa kết quả kiểm tra theo nội dung, chính sách/phiên bản mô hình và
   ranh giới tenant. Tuân thủ `ttlMs`/`cacheScope` đối với kết quả MCP; không sử dụng lại
   nội dung được lưu trong bộ nhớ đệm hoặc quyết định ủy quyền của một chủ thể khác.
5. **Cách xử lý khi xảy ra lỗi**: Mặc định từ chối đối với các thao tác cần kiểm tra
   khi dịch vụ hết thời gian chờ hoặc không khả dụng; trả về lỗi rõ ràng
6. **Phản hồi cho người dùng**: Cung cấp phản hồi rõ ràng cho người dùng khi nội dung bị chặn do lo ngại về an toàn
7. **Cải tiến liên tục**: Thường xuyên cập nhật danh sách chặn và các mẫu dựa trên những mối đe dọa mới nổi

Bộ phân loại không thể ngăn chặn đáng tin cậy mọi cuộc tấn công chèn lời nhắc. Hãy coi nội dung được chấp nhận
là không đáng tin cậy, áp dụng nguyên tắc đặc quyền tối thiểu, khóa quyền truy cập hệ thống tệp sau khi
phân giải liên kết tượng trưng và yêu cầu con người phê duyệt các hành động nhạy cảm.

## Tài nguyên bổ sung

### Hướng dẫn bảo mật OWASP MCP
- [Hướng dẫn bảo mật OWASP MCP Azure](https://microsoft.github.io/mcp-azure-security-guide/) - Bộ OWASP MCP Top 10 toàn diện với triển khai Azure  
- [MCP06 - Tiêm nhắc lệnh](https://microsoft.github.io/mcp-azure-security-guide/mcp/mcp06-prompt-injection/) - Mẫu giảm thiểu tiêm nhắc lệnh chi tiết  
- [Hội nghị Bảo mật MCP](https://azure-samples.github.io/sherpa/) - Trại thực hành Trại 3: Bảo mật I/O bao gồm content safety  

### Tài liệu của Azure
- [Tổng quan Azure Content Safety](https://learn.microsoft.com/azure/ai-services/content-safety/)  
- [Tài liệu Prompt Shields](https://learn.microsoft.com/azure/ai-services/content-safety/concepts/jailbreak-detection)  
- [Bắt đầu nhanh Azure AI Content Safety](https://learn.microsoft.com/azure/ai-services/content-safety/quickstart-text)  

## Điểm chính

Kiểm tra nội dung ở một lớp riêng biệt và dừng các hành động được bảo vệ nếu việc kiểm tra bắt buộc
không thành công. Tiếp tục cho phép các yêu cầu và hạn chế quyền truy cập vào công cụ.

## Tiếp theo

- Trước đó: [Các khái niệm về Azure Content Safety](./azure-content-safety.md)
- Quay lại: [Bài học bảo mật](./README.md)
- Tiếp tục hành trình cốt lõi: [Xác thực đơn giản](../03-GettingStarted/11-simple-auth/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Tuyên bố miễn trừ trách nhiệm**:
Tài liệu này đã được dịch bằng dịch vụ dịch thuật AI [Co-op Translator](https://github.com/Azure/co-op-translator). Mặc dù chúng tôi cố gắng đảm bảo độ chính xác, xin lưu ý rằng bản dịch tự động có thể chứa lỗi hoặc sai sót. Tài liệu gốc bằng ngôn ngữ gốc nên được coi là nguồn tin chính thức. Đối với thông tin quan trọng, nên sử dụng dịch vụ dịch thuật chuyên nghiệp bởi con người. Chúng tôi không chịu trách nhiệm về bất kỳ hiểu lầm hoặc giải thích sai nào phát sinh từ việc sử dụng bản dịch này.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->