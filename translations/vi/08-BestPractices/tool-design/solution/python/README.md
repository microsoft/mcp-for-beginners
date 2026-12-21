# Thiết kế công cụ trong Python

> Bài học này nhắm đến [đặc tả MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Xây dựng một quầy xử lý đơn hàng với các công cụ mà mô hình có thể lựa chọn và ứng dụng khách có thể
kiểm tra trước khi tin cậy chúng. Hãy đọc [tổng quan bài học](../../README.md) trước tiên.

## Điều kiện tiên quyết và thiết lập

Sử dụng Python 3.13.17. Trong thư mục này:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

Trên macOS//Linux, kích hoạt bằng `source .venv/bin/activate` thay vào đó.
`requirements.txt` ghim phiên bản MCP SDK 2.3.0, cùng với Pydantic và các `jsonschema`
phiên bản được phân giải thành, để các lược đồ được tạo và hàm băm trong
`tool_pins.json` luôn ổn định.

## Chạy

```powershell
python -W error demo.py
python pin_tools.py --check
```

Bản minh họa kết nối với `server.py` và `untrusted_server.py` trong cùng tiến trình rồi in ra
một báo cáo JSON. Hãy so sánh với [đầu ra mong đợi](../../README.md#run-the-lab).
Kiểm tra phiên bản ghim in ra `All 4 tool definitions match their pins.` và thoát với mã
0. Thoát với mã 1 nếu có bất kỳ định nghĩa công cụ hoặc thứ tự công cụ nào thay đổi.

Để chạy quầy xử lý đơn hàng qua stdio, chẳng hạn với MCP Inspector, hãy dùng:

```powershell
python server.py
```

Nếu cố ý thay đổi tên, tiêu đề, mô tả, lược đồ hoặc chú giải của một công cụ
hãy xem lại định nghĩa mới, rồi chạy `python pin_tools.py` để viết lại
`tool_pins.json`.

## Xác minh

```powershell
python -W error -m unittest -v test_tool_design
```

Kỳ vọng có 37 bài kiểm thử đạt. Hầu hết kết nối trực tiếp với máy chủ trong cùng tiến trình. Một bài
khởi chạy `server.py` hai lần dưới dạng tiến trình con stdio để kiểm tra rằng danh sách công cụ
vẫn giống nhau sau khi khởi động lại. Bài kiểm thử mạng chặn các truy vấn DNS, kết nối socket không phải loopback
và việc tải URL trong khi kiểm tra từ xa các `$ref` giá trị.

Nếu bạn đã `pytest` cài đặt, nó sẽ chạy cùng bộ kiểm thử:

```powershell
python -m pytest -q test_tool_design.py
```

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Tuyên bố miễn trừ trách nhiệm**:
Tài liệu này đã được dịch bằng dịch vụ dịch thuật AI [Co-op Translator](https://github.com/Azure/co-op-translator). Mặc dù chúng tôi cố gắng đảm bảo độ chính xác, xin lưu ý rằng bản dịch tự động có thể chứa lỗi hoặc sai sót. Tài liệu gốc bằng ngôn ngữ gốc nên được coi là nguồn tin chính thức. Đối với thông tin quan trọng, nên sử dụng dịch vụ dịch thuật chuyên nghiệp bởi con người. Chúng tôi không chịu trách nhiệm về bất kỳ hiểu lầm hoặc giải thích sai nào phát sinh từ việc sử dụng bản dịch này.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->