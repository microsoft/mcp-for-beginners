# Chính sách gateway bằng Python

> Bài học này hướng đến [đặc tả MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Chạy một gateway chính sách, một máy chủ MCP và một bộ giả lập nhà cung cấp trên loopback, sau đó
quan sát ứng dụng máy khách trên host phản chiếu các tiêu đề, nâng cấp phạm vi quyền, mang theo dấu vết và thử lại một
lần ghi bị mất một cách an toàn. Trước tiên, hãy đọc [tổng quan bài học](../../README.md) .

## Điều kiện tiên quyết và thiết lập

Sử dụng Python 3.13.17. Trong thư mục này:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

Trên macOS/Linux, kích hoạt bằng `source .venv/bin/activate` thay vào đó.
Gói duy nhất được ghim phiên bản là MCP SDK 2.3.0. Phòng thực hành cũng nhập `mcp-types`, `httpx2`,
`uvicorn`, `starlette`, `pydantic`, `pyjwt`và `opentelemetry-api`, những gói
được bản phát hành SDK đó cài đặt.

## Chạy

```powershell
python -W error client.py
```

Máy khách khởi chạy nhà cung cấp, máy chủ MCP và gateway trên các cổng loopback còn trống, chạy một lượt hướng dẫn và in ra năm dòng JSON. Hãy so sánh chúng
với
đầu ra dự kiến [Để giữ cho stack tiếp tục chạy để bạn có thể gửi yêu cầu của riêng mình, hãy chạy](../../README.md#run-the-lab).

Nó in URL của gateway và bên phát hành của phòng thực hành,
`python gateway.py --port 8765`và tiếp tục chạy cho đến khi bạn nhấn Ctrl+C. Trong một terminal khác ở thư mục này, hãy tạo token phòng thực hành cho gateway đó:
Gửi token đó dưới dạng
cùng với các tiêu đề định tuyến mà

```powershell
python -c "import tokens; print(tokens.mint('alice', ['forecast:read'], audience='http://127.0.0.1:8765/mcp'))"
```

bài học mô tả. Gateway sẽ từ chối mọi yêu cầu có `Authorization: Bearer <token>` tiêu đề,
vì vậy hãy dùng một ứng dụng khách không phải trình duyệt, chẳng hạn như `Origin` Tệp
Nội dung `curl`.

## Gateway chính sách,

| trợ giúp và lỗi phản hồi bị loại bỏ. | với |
| --- | --- |
| `gateway.py` | và `running_stack()` , cùng với |
| `server.py` | `MCPServer` và `get_forecast` , thao tác `book_slot`bất biến `BookingStore`và `ProviderStub`. |
| `client.py` | `HostClient`: phản chiếu tiêu đề, nâng cấp phạm vi quyền có giới hạn, ngữ cảnh dấu vết và thử lại an toàn. |
| `tokens.py` | Bên phát hành của phòng thực hành: token HS256, hệ phân cấp phạm vi quyền, sự đồng ý và trao đổi mã với `iss`. |
| `tracing.py` | phân tích `traceparent` , lọc baggage và nhật ký span trong bộ nhớ. |
| `test_gateway.py` | 44 bài kiểm thử được nhóm theo tiêu chí. |

## Xác minh

```powershell
python -W error -m unittest -v test_gateway
```

Kỳ vọng 44 bài kiểm thử đều đạt. Chúng chạy ngoại tuyến và chỉ liên kết với `127.0.0.1` trên
các cổng tạm thời. `python -m pytest -q` chạy cùng các bài kiểm thử đó.

| Lớp kiểm thử | Tiêu chí |
| --- | --- |
| `RoutingHeaderTests` | `Mcp-Method`, `Mcp-Name`, và phiên bản giao thức khớp với phần thân; `tools/list` không có `Mcp-Name` đạt. |
| `McpParamTests` | Một `Region` chú giải hợp lệ, chú giải không hợp lệ và các trường tiêu đề/không khớp với phần thân. |
| `AuthorizationTests` | Các lỗi bên phát hành, đối tượng nhận, thời hạn và chữ ký (401) được tách biệt với lỗi phạm vi quyền (403); tiêu đề không bao giờ cấp quyền. |
| `StepUpTests` | Thử thách, sự đồng ý, hợp nhất phạm vi quyền, một lần thử lại, từ chối, thử lại có giới hạn và RFC 9207 `iss`. |
| `TraceTests` | Cùng ID dấu vết và các liên kết cha xuyên suốt nhà cung cấp, được giữ `tracestate`, baggage nhạy cảm bị loại bỏ. |
| `DroppedResponseTests` | Một ID yêu cầu mới với cùng khóa thao tác chỉ tạo một lượt đặt chỗ. |
| `DemoTests` | `client.py` in ra đầu ra được ghi trong bài học. |

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Tuyên bố miễn trừ trách nhiệm**:
Tài liệu này đã được dịch bằng dịch vụ dịch thuật AI [Co-op Translator](https://github.com/Azure/co-op-translator). Mặc dù chúng tôi cố gắng đảm bảo độ chính xác, xin lưu ý rằng bản dịch tự động có thể chứa lỗi hoặc sai sót. Tài liệu gốc bằng ngôn ngữ gốc nên được coi là nguồn tin chính thức. Đối với thông tin quan trọng, nên sử dụng dịch vụ dịch thuật chuyên nghiệp bởi con người. Chúng tôi không chịu trách nhiệm về bất kỳ hiểu lầm hoặc giải thích sai nào phát sinh từ việc sử dụng bản dịch này.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->