# Máy chủ stdio Python cấp thấp

Bài học này hướng đến [đặc tả MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Khám phá một máy chủ xử lý các yêu cầu công cụ MCP qua đầu vào và đầu ra tiêu chuẩn.
Máy chủ chủ sẽ khởi chạy máy chủ dưới dạng tiến trình con và trao đổi thông điệp JSON-RPC
(các yêu cầu và phản hồi có cấu trúc) qua những luồng đó.

## Bạn sẽ học được gì

Sử dụng các trình xử lý cấp thấp để liệt kê công cụ và xác thực lệnh gọi.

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
Máy chủ chờ trên stdin. Kết nối một máy chủ MCP hiện đại bằng
trình thông dịch Python của môi trường này và đường dẫn tuyệt đối đến `server.py`.
Giữ đầu ra chẩn đoán trên stderr: stdout chỉ chứa JSON-RPC.
Máy chủ ghi lại các tên và số được cung cấp vào stderr. Hãy dùng các
giá trị ví dụ không nhạy cảm và xem lại nhật ký trước khi chia sẻ.

## Bạn sẽ học được gì

Cấp thấp `Server` nhận `on_list_tools` và `on_call_tool` các trình xử lý,
chứ không phải các decorator kiểu cũ. Nó cung cấp `add`, `multiply`, `get_greeting`, và
`get_server_info`. Không giống `MCPServer`, trình xử lý cấp thấp phải xác thực
các đối số; ví dụ này xác thực từng lệnh gọi theo JSON Schema được công bố.
Lược đồ mô tả tên và kiểu đối số được mong đợi.
Đối số không hợp lệ và công cụ không xác định sẽ tạo ra kết quả lỗi rõ ràng.
Ví dụ: gọi `add` với `{"a": 5, "b": 3}` sẽ trả về văn bản `8`.

Chạy [các bài kiểm thử Python dùng chung](../../../tests/python/README.md) từ
thư mục gốc của kho lưu trữ. Các bài kiểm thử tìm tiến trình con thực tế, gọi mọi công cụ và
kiểm tra siêu dữ liệu kết quả hiện đại cùng lỗi phiên bản không được hỗ trợ.

Mẫu mã nguồn: [hướng dẫn chính thức về máy chủ cấp thấp](https://py.sdk.modelcontextprotocol.io/advanced/low-level-server/).

## Thử máy chủ

Sau khi cài đặt các yêu cầu kiểm thử dùng chung, hãy chạy lệnh này từ thư mục
gốc trong cùng môi trường Python:

```sh
python -m pytest -q 03-GettingStarted/tests/python/test_protocol.py -k 05-stdio-server
```

Các bài kiểm thử đã chọn sẽ chạy thành công. Chúng tự khởi chạy tiến trình con của máy chủ, vì vậy
hãy dừng máy chủ trong thiết bị đầu cuối đầu tiên khi hoàn tất.

## Khắc phục sự cố

Nếu không thể nhập mô-đun, hãy kích hoạt môi trường chứa mẫu và các
yêu cầu kiểm thử dùng chung. Nếu quá trình khám phá bị hết thời gian chờ trên Windows, hãy thử thiết lập
`PYTHONUNBUFFERED=1` trong thiết bị đầu cuối kiểm thử trước khi chạy lại lệnh.
Trong PowerShell, thiết lập bằng `$env:PYTHONUNBUFFERED = "1"`.

## Kiểm tra mức độ hiểu bài

Trình xử lý cấp thấp này phải làm gì với các đối số của công cụ? Xác thực chúng theo
lược đồ được công bố trước khi chạy công cụ.

## Tóm tắt

Máy chủ xác thực dữ liệu đầu vào của công cụ và trao đổi thông điệp MCP qua stdio.

## Tiếp theo

Tiếp tục với [HTTP truyền tải luồng](../../../06-http-streaming/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Tuyên bố miễn trừ trách nhiệm**:
Tài liệu này đã được dịch bằng dịch vụ dịch thuật AI [Co-op Translator](https://github.com/Azure/co-op-translator). Mặc dù chúng tôi cố gắng đảm bảo độ chính xác, xin lưu ý rằng bản dịch tự động có thể chứa lỗi hoặc sai sót. Tài liệu gốc bằng ngôn ngữ gốc nên được coi là nguồn tin chính thức. Đối với thông tin quan trọng, nên sử dụng dịch vụ dịch thuật chuyên nghiệp bởi con người. Chúng tôi không chịu trách nhiệm về bất kỳ hiểu lầm hoặc giải thích sai nào phát sinh từ việc sử dụng bản dịch này.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->