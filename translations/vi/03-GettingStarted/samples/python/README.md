# Ví dụ MCP máy tính bằng Python

Bài học này nhắm đến [Đặc tả MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Sử dụng CPython **3.13.17** và **mcp==2.3.0**.

Ví dụ tùy chọn này đi kèm với [máy chủ đầu tiên của bạn](../../01-first-server/README.md).
Ví dụ cung cấp bốn công cụ số học thông qua kết nối stdio cục bộ; ví dụ không
yêu cầu dịch vụ AI hoặc khóa API.

## Bạn sẽ học được gì

Chạy máy tính cục bộ và xác định cách máy tính báo lỗi khi phép chia không hợp lệ.

## Điều kiện tiên quyết

Xem lại bài học về máy chủ đầu tiên ở trên và sử dụng CPython 3.13.17 cùng với
Python SDK của MCP.

## Thiết lập và chạy

Từ thư mục này:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python mcp_calculator_server.py
```

Trên macOS hoặc Linux, kích hoạt bằng `source .venv/bin/activate`.
Máy chủ chờ JSON-RPC trên stdin. Cấu hình một máy chủ MCP hiện đại bằng
tệp thực thi Python của môi trường này và đường dẫn tuyệt đối đến tập lệnh.
Quá trình chờ máy khách thay vì hiển thị trang web là điều bình thường.
Nhấn Ctrl+C để dừng.

## Bạn sẽ học và xác minh được gì

SDK tạo lược đồ cho `add`, `subtract`, `multiply`, và `divide`.
Mỗi lược đồ mô tả đầu vào mà công cụ mong đợi. Stdio nghĩa là máy khách và
máy chủ giao tiếp thông qua đầu vào và đầu ra tiêu chuẩn.
Phép chia cho không tạo ra `isError: true`; đây không phải là một chuỗi trông như thành công.
Ví dụ sử dụng cơ chế khám phá và siêu dữ liệu tích hợp của SDK, chứ không dùng các trình bao bọc luồng tùy chỉnh
để chèn phiên bản hoặc viết lại phản hồi lỗi.

Từ thư mục gốc của kho mã:

```powershell
python -m pip install -r 03-GettingStarted/tests/python/requirements.txt
python -m pytest -q 03-GettingStarted/tests/python 03-GettingStarted/samples/python
```

Xem [ma trận kiểm thử dùng chung](../../tests/python/README.md) để kiểm tra phạm vi truyền tải
và các giới hạn. `test_calculator.py` cũng chạy độc lập bằng pytest.

## Khắc phục sự cố

Nếu Python không thể nhập `mcp`, hãy kích hoạt môi trường ảo và cài đặt
`requirements.txt` từ thư mục mẫu này. Nếu `pytest` bị thiếu, hãy cài đặt
các yêu cầu kiểm thử được nêu ở trên. Máy chủ cần được máy chủ MCP khởi chạy dưới dạng tiến trình con stdio
thay vì kết nối đến một cổng HTTP.

Mẫu mã nguồn: [các công cụ SDK chính thức](https://py.sdk.modelcontextprotocol.io/servers/tools/).

## Kiểm tra mức độ hiểu bài

Điều gì xảy ra khi số chia bằng không? Công cụ trả về kết quả lỗi.

## Tóm tắt

Máy chủ cục bộ cung cấp bốn công cụ số học và từ chối phép chia cho không.

## Tiếp theo

Tiếp tục với [máy khách đầu tiên của bạn](../../02-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Tuyên bố miễn trừ trách nhiệm**:
Tài liệu này đã được dịch bằng dịch vụ dịch thuật AI [Co-op Translator](https://github.com/Azure/co-op-translator). Mặc dù chúng tôi cố gắng đảm bảo độ chính xác, xin lưu ý rằng bản dịch tự động có thể chứa lỗi hoặc sai sót. Tài liệu gốc bằng ngôn ngữ gốc nên được coi là nguồn tin chính thức. Đối với thông tin quan trọng, nên sử dụng dịch vụ dịch thuật chuyên nghiệp bởi con người. Chúng tôi không chịu trách nhiệm về bất kỳ hiểu lầm hoặc giải thích sai nào phát sinh từ việc sử dụng bản dịch này.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->