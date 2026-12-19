# Các ví dụ MCP nâng cao có thể chạy

Các ví dụ này nhắm đến [đặc tả MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Sử dụng Python **3.13.17**, `mcp` **2.3.0**, `openai` **3.44.0**,
`azure-identity` **1.27.0**, `azure-ai-projects` **2.10.0**, và
`azure-ai-ml` **1.35.2**, với các phiên bản ghim đầy đủ trong
[requirements.txt](../../../../05-AdvancedTopics/requirements.txt). Các bài kiểm thử sử dụng `pytest` **9.2.0**.
Yêu cầu nhiều vòng trao đổi (MRTR) cho phép máy chủ yêu cầu dữ liệu đầu vào trước khi ứng dụng khách
thử lại một thao tác với phản hồi.

Làm theo [hướng dẫn thiết lập mô-đun](../README.md#run-and-validate) để tạo và kích hoạt
môi trường ảo. Từ `05-AdvancedTopics`chạy:

```powershell
python -m pip install -r requirements-test.txt
python -m pytest tests -q
python samples\advanced_client.py
python samples\queue_transport.py
```

| Nguồn | Bài học | Dịch vụ bên ngoài |
| --- | --- | --- |
| [advanced_server.py](../../../../05-AdvancedTopics/samples/advanced_server.py) và [ứng dụng khách](../../../../05-AdvancedTopics/samples/advanced_client.py) | Trình xử lý ngữ cảnh, định tuyến, nội dung đa phương tiện, tiến độ, tài nguyên, lời nhắc, MRTR | Không có; dữ liệu giả lập tổng hợp công khai |
| [http_server.py](../../../../05-AdvancedTopics/samples/http_server.py) | HTTP truyền luồng không trạng thái, kiểm tra Host/kiểm tra Origin | Không có; chỉ dùng phép tính số học, chạy cục bộ và không cần xác thực |
| [queue_transport.py](../../../../05-AdvancedTopics/samples/queue_transport.py) | Bộ điều hợp luồng có giới hạn và dọn dẹp | Không có; hàng đợi SDK trong cùng tiến trình |
| [generation_server.py](../../../../05-AdvancedTopics/samples/generation_server.py) | Thay thế trực tiếp nhà cung cấp cho Sampling | Triển khai mô hình Foundry đã cấu hình |
| [ml_server.py](../../../../05-AdvancedTopics/samples/ml_server.py) | Công cụ tác vụ Azure ML và mô hình đã đăng ký được rà soát | Không gian làm việc, tác vụ và mô hình đã cấu hình |
| [debate.py](../../../../05-AdvancedTopics/samples/debate.py) | Hai tác tử đối lập cùng một giám khảo dựa trên bằng chứng MCP dùng chung | Ứng dụng khách của nhà cung cấp được đưa vào |
| [Máy chủ tìm kiếm](../../../../05-AdvancedTopics/web-search-mcp/server.py) | Bốn công cụ SerpAPI | Khóa SerpAPI để chạy trực tiếp |
| [Cầu nối Foundry](../../../../05-AdvancedTopics/mcp-foundry-agent-integration/foundry_bridge.py) | Các lời gọi hàm của tác tử được phê duyệt thông qua MCP hiện đại | Dự án Foundry đã cấu hình |

Các bài kiểm thử mô phỏng các nhà cung cấp trả phí/đám mây tại ranh giới của họ, không bao giờ dùng làm phương án dự phòng trong môi trường sản xuất
phương án dự phòng. Các bài kiểm thử cục bộ không kiểm tra Azure trực tiếp/Foundry, SerpAPI hoặc
các trình trung gian phân tán; những hệ thống đó cần tài nguyên được cấp phát và thông tin xác thực. Không có
bài kiểm thử cục bộ nào chạy thành công được xem là khẳng định về quyền truy cập hoặc dung lượng trên đám mây.

Việc liên kết danh tính của máy chủ ngữ cảnh dựa trên người dùng hệ điều hành khởi chạy, chỉ phù hợp
với stdio cục bộ. Đừng đưa nó ra làm dịch vụ HTTP dùng chung. Hãy dùng
[ví dụ OAuth](../mcp-oauth2-demo/README.md) và
[hướng dẫn bảo mật](../mcp-security/README.md) cho các tài nguyên từ xa được bảo vệ.

Để tìm hiểu các API SDK nền tảng, hãy xem
[SDK Python](https://github.com/modelcontextprotocol/python-sdk/tree/v2.3.0),
[gọi hàm Foundry](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/function-calling),
và [SDK Azure ML](https://learn.microsoft.com/python/api/overview/azure/ai-ml-readme).

Quay lại [chỉ mục mô-đun](../README.md) để chọn một bài học và bài tập của bài đó.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Tuyên bố miễn trừ trách nhiệm**:
Tài liệu này đã được dịch bằng dịch vụ dịch thuật AI [Co-op Translator](https://github.com/Azure/co-op-translator). Mặc dù chúng tôi cố gắng đảm bảo độ chính xác, xin lưu ý rằng bản dịch tự động có thể chứa lỗi hoặc sai sót. Tài liệu gốc bằng ngôn ngữ gốc nên được coi là nguồn tin chính thức. Đối với thông tin quan trọng, nên sử dụng dịch vụ dịch thuật chuyên nghiệp bởi con người. Chúng tôi không chịu trách nhiệm về bất kỳ hiểu lầm hoặc giải thích sai nào phát sinh từ việc sử dụng bản dịch này.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->