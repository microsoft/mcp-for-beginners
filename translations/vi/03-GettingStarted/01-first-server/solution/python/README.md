# Máy chủ MCP đầu tiên bằng Python

Bài học này nhắm đến [đặc tả MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Tạo một máy chủ cục bộ cung cấp các công cụ số học và một tài nguyên lời chào.
Máy chủ sử dụng đầu vào và đầu ra tiêu chuẩn (stdio) để trao đổi các thông điệp có cấu trúc
JSON-RPC với một ứng dụng khách.

## Bạn sẽ học được gì

Khởi chạy máy chủ stdio và kết nối ứng dụng khách với các công cụ và tài nguyên của máy chủ.

## Điều kiện tiên quyết

Sử dụng CPython **3.13.17** và SDK Python chính thức **mcp==2.3.0**.

## Thiết lập và chạy

Từ thư mục này, hãy tạo và kích hoạt môi trường ảo:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python server.py
```

Trên macOS hoặc Linux, thay vào đó hãy kích hoạt bằng `source .venv/bin/activate` thay thế.
Máy chủ chờ JSON-RPC trên stdin; việc thiết bị đầu cuối không hoạt động là bình thường.
Nhấn Ctrl+C để dừng máy chủ. Để thử ứng dụng khách mẫu, hãy mở một thiết bị đầu cuối thứ hai,
kích hoạt cùng môi trường ảo và chạy lệnh sau từ thư mục này:

```sh
python ../../../02-client/client_example_python.py
```

Ứng dụng khách tự khởi chạy máy chủ, tìm kiếm máy chủ, gọi `add` và `subtract`,
và đọc `greeting://World`. Kết quả của ứng dụng bao gồm các kết quả `8` và `6` cùng với
lời chào `Hello, World!`. Ứng dụng xác định đường dẫn máy chủ độc lập với
thư mục hiện tại. Khi xong, hãy dừng riêng máy chủ đầu tiên.

## Điều bạn học được

`MCPServer` suy ra lược đồ công cụ từ gợi ý kiểu và đăng ký một
mẫu tài nguyên. Lược đồ mô tả các đầu vào mà một công cụ mong đợi; mẫu tài nguyên
bao gồm một biến, chẳng hạn như `{name}` trong `greeting://{name}`. Gợi ý kiểu
chẳng hạn như `a: int`, khai báo kiểu giá trị Python mong đợi. SDK xử lý
việc khám phá, siêu dữ liệu yêu cầu (thông tin đi kèm một yêu cầu)và lỗi.
Không cần bộ chuyển đổi luồng giao thức tùy chỉnh hay bắt tay khởi tạo.

Từ thư mục gốc của kho lưu trữ, hãy làm theo
[hướng dẫn kiểm thử Python dùng chung](../../../tests/python/README.md).
Các hướng dẫn này kiểm thử máy chủ stdio thực tế, cả hai công cụ, mẫu tài nguyên,
đối số không hợp lệ, danh sách xác định, gợi ý bộ nhớ đệm và các phiên bản không được hỗ trợ.

Mẫu mã nguồn: [các bước đầu tiên với SDK chính thức](https://py.sdk.modelcontextprotocol.io/get-started/first-steps/).

## Khắc phục sự cố

Nếu ứng dụng khách không thể nhập `mcp`, hãy kích hoạt môi trường mà bạn đã cài đặt
các phần phụ thuộc. Nếu máy chủ có vẻ không hoạt động thì đó là điều bình thường cho đến khi ứng dụng khách
gửi một yêu cầu qua stdio.

## Kiểm tra mức độ hiểu bài

Ứng dụng khách mẫu có cần máy chủ mà bạn đã khởi chạy trong thiết bị đầu cuối đầu tiên không?
Không. Ứng dụng tự khởi chạy tiến trình máy chủ riêng.

## Tóm tắt

Máy chủ cung cấp các công cụ số học và một tài nguyên lời chào qua stdio.

## Tiếp theo

Tiếp tục với [ứng dụng khách đầu tiên của bạn](../../../02-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Tuyên bố miễn trừ trách nhiệm**:
Tài liệu này đã được dịch bằng dịch vụ dịch thuật AI [Co-op Translator](https://github.com/Azure/co-op-translator). Mặc dù chúng tôi cố gắng đảm bảo độ chính xác, xin lưu ý rằng bản dịch tự động có thể chứa lỗi hoặc sai sót. Tài liệu gốc bằng ngôn ngữ gốc nên được coi là nguồn tin chính thức. Đối với thông tin quan trọng, nên sử dụng dịch vụ dịch thuật chuyên nghiệp bởi con người. Chúng tôi không chịu trách nhiệm về bất kỳ hiểu lầm hoặc giải thích sai nào phát sinh từ việc sử dụng bản dịch này.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->