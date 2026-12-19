# Truyền tiến trình MCP qua HTTP

Bài học này hướng đến [đặc tả MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Chạy một máy chủ và ứng dụng khách HTTP cục bộ báo cáo tiến trình trong khi gọi công cụ.

## Bạn sẽ học được gì

Nhận thông báo tiến trình theo từng yêu cầu qua Streamable HTTP.
Các thông báo này thuộc về yêu cầu công cụ đã kích hoạt chúng.

## Điều kiện tiên quyết

Sử dụng CPython **3.13.17** và **mcp==2.3.0**.

## Thiết lập và chạy

Từ thư mục này:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python server.py
```

Trên macOS hoặc Linux, kích hoạt bằng `source .venv/bin/activate`.
Trong một cửa sổ dòng lệnh thứ hai dùng cùng môi trường, chạy `python client.py`.
Điểm cuối là `http://127.0.0.1:8000/mcp`.
Mong đợi các báo cáo tiến trình tăng dần `1.0/3.0`, `2.0/3.0`, `3.0/3.0`, tiếp theo là
tên các tệp đã xử lý và thông báo `hello`.

## Điều bạn học được

`process_files` mô phỏng công việc; nó không đọc tệp từ đĩa.
`ctx.report_progress` gửi thông báo dưới dạng Server-Sent Events (SSE) trong
phản hồi HTTP POST. Một tuyến FastAPI thông thường `/stream` không phải là một phần triển khai MCP
và không được dùng ở đây. Tuyến cũ `welcome.html` không được phục vụ bởi
mẫu này.

Máy chủ không trạng thái: mỗi yêu cầu mang theo ngữ cảnh giao thức riêng. Máy chủ
chỉ liên kết với loopback (máy cục bộ) và xác thực các tiêu đề Host và Origin
để giới hạn địa chỉ và nguồn gốc trình duyệt được chấp nhận.
Ứng dụng khách dùng cơ chế khám phá hiện đại và siêu dữ liệu theo từng yêu cầu. Nó không gửi
`initialize`, không dùng tiêu đề phiên và không mở luồng GET độc lập.
Đừng bật `json_response=True` khi bạn cần truyền tiến trình theo luồng.
Bài học cục bộ không xác thực này không phải là một bản triển khai trên internet; hãy tiếp tục đến
bài học về ủy quyền trước khi cho người dùng khác truy cập điểm cuối.

Chạy [các bài kiểm thử Python dùng chung](../../../tests/python/README.md) từ
thư mục gốc của kho lưu trữ. Chúng xác minh tiến trình HTTP thực tế, tiêu đề định tuyến, lỗi phiên bản
và các giá trị Host/Origin bị từ chối.

Các mẫu mã nguồn: [tiến trình SDK](https://py.sdk.modelcontextprotocol.io/handlers/progress/)
và [Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http).

## Khắc phục sự cố

Nếu ứng dụng khách không thể kết nối, hãy kiểm tra xem máy chủ vẫn đang chạy trong cửa sổ dòng lệnh
đầu tiên và cổng 8000 chưa được sử dụng. Nếu không thể nhập mô-đun, hãy
kích hoạt môi trường mà bạn đã cài đặt các gói phụ thuộc.

## Kiểm tra mức độ hiểu

có `process_files` đọc tệp từ đĩa không? Không. Nó mô phỏng công việc và báo cáo
tiến trình cho các tên được cung cấp.

## Tóm tắt

Ứng dụng khách nhận tiến trình theo từng yêu cầu trong khi máy chủ HTTP cục bộ chạy.

## Tiếp theo là gì

Tiếp tục với [MCP Inspector](../../../13-mcp-inspector/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Tuyên bố miễn trừ trách nhiệm**:
Tài liệu này đã được dịch bằng dịch vụ dịch thuật AI [Co-op Translator](https://github.com/Azure/co-op-translator). Mặc dù chúng tôi cố gắng đảm bảo độ chính xác, xin lưu ý rằng bản dịch tự động có thể chứa lỗi hoặc sai sót. Tài liệu gốc bằng ngôn ngữ gốc nên được coi là nguồn tin chính thức. Đối với thông tin quan trọng, nên sử dụng dịch vụ dịch thuật chuyên nghiệp bởi con người. Chúng tôi không chịu trách nhiệm về bất kỳ hiểu lầm hoặc giải thích sai nào phát sinh từ việc sử dụng bản dịch này.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->