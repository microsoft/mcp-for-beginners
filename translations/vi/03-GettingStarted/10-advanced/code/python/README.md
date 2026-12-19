# Đăng ký công cụ Python bằng lược đồ

Bài học này áp dụng cho [đặc tả MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Chạy máy chủ Python cấp thấp mô tả và xác thực các đối số của công cụ.
Lược đồ mô tả tên và kiểu đối số dự kiến.

## Bạn sẽ học được gì

Đăng ký công cụ bằng lược đồ và gọi công cụ đó từ ứng dụng khách MCP.

## Điều kiện tiên quyết

Sử dụng CPython **3.13.17** và **mcp==2.3.0**.

## Thiết lập và chạy

Từ thư mục này:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python client.py
```

Trên macOS hoặc Linux, kích hoạt bằng `source .venv/bin/activate`.
Ứng dụng khách khởi chạy máy chủ stdio cấp thấp và gọi `add(5, 3)`.
Đầu ra liệt kê `add` công cụ và nội dung kết quả chứa `8.0`.

## Nội dung bài học

`tools/schema.py` định nghĩa mô hình đầu vào bằng Pydantic, một thư viện Python dùng để
xác thực dữ liệu;
`tools/add.py` ghép lược đồ với trình xử lý tương ứng. Máy chủ công bố
đầy đủ `model_json_schema()` thay vì tự dựng lại một lược đồ bị thiếu thông tin.
Máy chủ đăng ký các trình xử lý `on_*` của SDK và trả về lỗi công cụ khi đầu vào không hợp lệ.

Chạy [các bài kiểm thử Python dùng chung](../../../tests/python/README.md) từ
thư mục gốc của kho lưu trữ. Chúng xác minh khả năng khám phá, các lệnh gọi hợp lệ và không hợp lệ, tính ổn định của danh sách
và việc thực thi từ ứng dụng khách bên ngoài thư mục này.

Mẫu mã nguồn: [hướng dẫn chính thức về máy chủ cấp thấp](https://py.sdk.modelcontextprotocol.io/advanced/low-level-server/).

## Khắc phục sự cố

Nếu Python không thể nhập `mcp` hoặc `pydantic`, hãy kích hoạt môi trường ảo và
chạy lại `python -m pip install -r requirements.txt` từ thư mục này.

## Kiểm tra mức độ hiểu bài

Vì sao cần cung cấp lược đồ đầu vào đầy đủ? Lược đồ cho ứng dụng khách biết các đối số mà công cụ
chấp nhận và hỗ trợ xác thực.

## Tóm tắt

Máy chủ xác thực các đối số của công cụ theo lược đồ và xử lý từng lệnh gọi.

## Tiếp theo

Quay lại [bài học về máy chủ nâng cao](../../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Tuyên bố miễn trừ trách nhiệm**:
Tài liệu này đã được dịch bằng dịch vụ dịch thuật AI [Co-op Translator](https://github.com/Azure/co-op-translator). Mặc dù chúng tôi cố gắng đảm bảo độ chính xác, xin lưu ý rằng bản dịch tự động có thể chứa lỗi hoặc sai sót. Tài liệu gốc bằng ngôn ngữ gốc nên được coi là nguồn tin chính thức. Đối với thông tin quan trọng, nên sử dụng dịch vụ dịch thuật chuyên nghiệp bởi con người. Chúng tôi không chịu trách nhiệm về bất kỳ hiểu lầm hoặc giải thích sai nào phát sinh từ việc sử dụng bản dịch này.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->