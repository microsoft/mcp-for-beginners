# Máy chủ Weather MCP

Tìm hiểu các công cụ, tài nguyên và lời nhắc có kiểu dữ liệu.
Bài học này hướng đến [đặc tả MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Sử dụng CPython **3.13.17**, MCP SDK **2.3.0**, debugpy tùy chọn **1.8.22**,
và Inspector tùy chọn **2.18.0**. Dữ liệu thời tiết là dữ liệu mẫu xác định,
không phải dự báo trực tiếp; không cần tài khoản dịch vụ thời tiết bên ngoài.

Đây là tài liệu đồng hành có thể chạy được cho [Lab 3](../../README.md). Một công cụ thực thi
việc tra cứu thời tiết, một tài nguyên giải thích dữ liệu mẫu và một lời nhắc cung cấp
yêu cầu có thể tái sử dụng cho mô hình.

## Cài đặt và chạy

Trong PowerShell, từ thư mục này:

```powershell
python -m venv "$env:TEMP\mcp10-weather"
$python = "$env:TEMP\mcp10-weather\Scripts\python.exe"
& $python -m pip install --require-hashes -r requirements.lock
& $python .\src\__init__.py http
```

Hãy để máy chủ tiếp tục chạy. Điểm cuối của máy chủ là `http://127.0.0.1:3001/mcp`.
Thay vào đó, để dùng stdio, hãy chạy `& $python .\src\__init__.py stdio` thông qua một
ứng dụng khách MCP; stdout dành riêng cho các thông điệp giao thức. Dừng máy chủ HTTP bằng
Ctrl+C khi hoàn tất.

Với uv, hãy đặt `UV_PROJECT_ENVIRONMENT` thành một đường dẫn chuyên biệt ngắn, chẳng hạn như
`$env:TEMP\mcp10-weather-uv`. Để sử dụng cấu hình phân giải bắc cầu đã được commit, hãy chạy
`uv sync --frozen --extra dev
--python 3.13.17`, sau đó `uv run --frozen python src/__init__.py http`.
Xem [ghi chú thiết lập và nền tảng của mô-đun](../../../README.md#install-and-test-the-complete-module).

## Thử tất cả các khả năng

Làm theo [hướng dẫn thiết lập Inspector dùng chung](../../../inspector/README.md) thay vì
cài gói phụ thuộc Inspector 2.0 cũ. Đây là tùy chọn và không phải là
một phần trong các phụ thuộc thời gian chạy của máy chủ.

| Thao tác | Đầu vào | Kết quả mong đợi |
| --- | --- | --- |
| `server/discover` | Không có đối số | Bao gồm `2026-07-28` và danh tính máy chủ |
| `tools/list` | Không có đối số | `get_weather` cùng với lược đồ đầu vào và đầu ra |
| `tools/call` | `get_weather`, Seattle | `temperature_c: 21`, `condition: Sunny`, và nguồn dữ liệu tổng hợp |
| `resources/read` | `weather://guide` | Giải thích dữ liệu mẫu |
| `prompts/get` | `weather_report`, Seattle | Lưu ý về dữ liệu tổng hợp |

Liệt kê tài nguyên và lời nhắc trước khi đọc chúng. Vị trí trống sẽ tạo ra một
kết quả công cụ với `isError: true`; tài nguyên không tồn tại sẽ dùng lỗi JSON-RPC
`-32602`. SDK cung cấp các thành phần bắt buộc `resultType`, siêu dữ liệu nhận dạng và
gợi ý bộ nhớ đệm mà không cần tự tuần tự hóa giao thức.

Đối với Agent Builder, hãy thêm thủ công điểm cuối Streamable HTTP cục bộ và
chọn một bản triển khai sẵn có của riêng bạn. Không có `.aitk` cấu hình hay kết nối tự động
nào được cung cấp. Một tác nhân lưu trữ trên đám mây không thể truy cập máy chủ loopback của bạn.

## Gỡ lỗi và kiểm thử

Dừng trình nghe hiện có, chọn môi trường này trong VS Code và khởi động:

```powershell
& $python -m debugpy --listen 127.0.0.1:5678 --wait-for-client `
    .\src\__init__.py http
```

Gắn Python Debugger vào `127.0.0.1:5678`, đặt điểm ngắt trong `get_weather`,
và kết nối Inspector riêng. Không có cấu hình khởi chạy tổ hợp nào được thiết lập sẵn
. Để xác thực tự động, hãy cài đặt môi trường kiểm thử ở
[thư mục gốc mô-đun](../../../README.md#install-and-test-the-complete-module),
rồi chạy từ thư mục mô-đun:

```powershell
& $python -m pytest -q tests\test_protocol.py tests\test_tools.py
```

Các bài kiểm thử bao quát công cụ thời tiết, tài nguyên và lời nhắc thông qua SDK thực.
Gỡ lỗi trực quan và kết nối Agent Builder cần được kiểm tra tương tác.

## Cấu hình HTTP an toàn

Đặt `PORT` trước khi khởi động để chọn cổng khác, rồi cập nhật URL ứng dụng khách.
Máy chủ chỉ chấp nhận Host loopback tương ứng/và Origin. Máy chủ không có
xác thực: đừng công khai máy chủ qua tunnel hoặc liên kết nó với địa chỉ công khai.
Để biết về ủy quyền, TLS, cách ly và quyền theo từng người dùng trong môi trường sản xuất, hãy xem
tài liệu [ranh giới triển khai](../../../README.md#connect-and-deploy-safely).

## Khắc phục sự cố

- Nếu không thể khởi động trình nghe vì cổng 3001 đang được sử dụng, hãy dừng máy chủ khác
  hoặc đặt `PORT` rồi cập nhật URL ứng dụng khách.
- Nếu Inspector không thể kết nối, hãy kiểm tra máy chủ đang chạy và bạn
  đã chọn HTTP cho URL loopback hoặc stdio cho lệnh Python.
- Nếu công cụ báo vị trí không hợp lệ, hãy cung cấp chuỗi không trống có tối đa
  120 ký tự. Tài nguyên không tồn tại là lỗi giao thức, không phải dữ liệu thời tiết.

Quay lại [Lab 3](../../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Tuyên bố miễn trừ trách nhiệm**:
Tài liệu này đã được dịch bằng dịch vụ dịch thuật AI [Co-op Translator](https://github.com/Azure/co-op-translator). Mặc dù chúng tôi cố gắng đảm bảo độ chính xác, xin lưu ý rằng bản dịch tự động có thể chứa lỗi hoặc sai sót. Tài liệu gốc bằng ngôn ngữ gốc nên được coi là nguồn tin chính thức. Đối với thông tin quan trọng, nên sử dụng dịch vụ dịch thuật chuyên nghiệp bởi con người. Chúng tôi không chịu trách nhiệm về bất kỳ hiểu lầm hoặc giải thích sai nào phát sinh từ việc sử dụng bản dịch này.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->