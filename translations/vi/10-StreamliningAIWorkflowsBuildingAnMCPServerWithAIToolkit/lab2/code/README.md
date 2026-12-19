# Ví dụ tác tử trình duyệt

Dùng CPython **3.13.17**, SDK MCP **2.3.0**, Playwright **1.65.2**,
SDK OpenAI **3.59.0**, và debugpy tùy chọn **1.8.22**.
Bài học này hướng đến [Đặc tả MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Máy chủ bọc trực tiếp Playwright thay vì khởi chạy một
máy chủ MCP bên ngoài chưa ghim phiên bản.

Đây là phần đi kèm có thể chạy được của [Bài thực hành 2](../README.md). Phần này khởi chạy một máy chủ MCP
cho một trang được đóng gói sẵn và một máy khách gọi công cụ chỉ đọc duy nhất của máy chủ.
Cài đặt Python 3.13.17 trước khi chạy các lệnh bên dưới.

## Cài đặt và chạy

Trong thư mục này, mở PowerShell:

```powershell
python -m venv "$env:TEMP\mcp10-browser"
$python = "$env:TEMP\mcp10-browser\Scripts\python.exe"
& $python -m pip install --require-hashes -r requirements.lock
& $python -m playwright install chromium
& $python .\agent.py
```

Cấu hình mặc định không cần thông tin xác thực sử dụng stdio. Cấu hình này phát hiện máy chủ một cách tường minh,
in ra phiên bản giao thức `2026-07-28`, và trả về bản tóm tắt trang gồm tiêu đề
`MCP browser lesson` và ba tiêu đề mục. Chromium điều hướng
`https://lesson.invalid/`, nhưng Playwright hoàn tất yêu cầu đó từ
`lesson.html`; mọi yêu cầu mạng khác đều bị hủy.

Với uv, hãy đặt `UV_PROJECT_ENVIRONMENT` thành đường dẫn chuyên dụng ngắn
`$env:TEMP\mcp10-browser-uv` trước khi đồng bộ. Chạy các lệnh sau:

```powershell
$env:UV_PROJECT_ENVIRONMENT = "$env:TEMP\mcp10-browser-uv"
uv sync --frozen --extra dev --python 3.13.17
uv run --frozen python -m playwright install chromium
uv run --frozen python agent.py
```

Xem
[ghi chú thiết lập và nền tảng của mô-đun](../../README.md#install-and-test-the-complete-module).

## Dùng Streamable HTTP

Trong một cửa sổ dòng lệnh, quay lại thư mục ví dụ này và đặt `$python` thành
trình thông dịch cho môi trường bạn đã tạo. Với pip:

```powershell
$python = "$env:TEMP\mcp10-browser\Scripts\python.exe"
```

Với uv, hãy đặt môi trường dự án thành cùng đường dẫn bạn đã dùng cho `uv sync`:

```powershell
$env:UV_PROJECT_ENVIRONMENT = "$env:TEMP\mcp10-browser-uv"
$python = "$env:UV_PROJECT_ENVIRONMENT\Scripts\python.exe"
```

Khởi động máy chủ:

```powershell
& $python .\browser_server.py http
```

Trong cửa sổ dòng lệnh thứ hai, quay lại thư mục ví dụ này và đặt `$python` thành
trình thông dịch cho môi trường bạn đã tạo. Với pip:

```powershell
$python = "$env:TEMP\mcp10-browser\Scripts\python.exe"
```

Với uv, hãy đặt môi trường dự án thành cùng đường dẫn bạn đã dùng cho `uv sync`:

```powershell
$env:UV_PROJECT_ENVIRONMENT = "$env:TEMP\mcp10-browser-uv"
$python = "$env:UV_PROJECT_ENVIRONMENT\Scripts\python.exe"
```

Sau đó khởi động máy khách bằng một trong hai môi trường:

```powershell
& $python .\agent.py --url http://127.0.0.1:3001/mcp
```

`PORT` thay đổi đồng thời địa chỉ lắng nghe và danh sách cho phép Host/và Origin. Cập nhật cả URL
của máy khách. Máy chủ chỉ liên kết với loopback; đừng công khai máy chủ hướng dẫn
không có xác thực này. Dừng máy chủ bằng Ctrl+C khi hoàn tất.

## Suy luận tùy chọn bằng Microsoft Foundry

Dùng một triển khai hiện có hỗ trợ công cụ. Điểm cuối phải là URL cơ sở HTTPS
của tài nguyên, không phải URL dự án hoặc URL đã kết thúc bằng `/openai/v1/`.
Đặt thông tin xác thực trong cửa sổ dòng lệnh hoặc trình quản lý bí mật được phê duyệt, tuyệt đối không đặt trong mã nguồn
quản lý phiên bản. Ví dụ:

```powershell
$env:AZURE_OPENAI_ENDPOINT = "https://YOUR-RESOURCE.openai.azure.com"
$env:AZURE_OPENAI_DEPLOYMENT = "YOUR-DEPLOYMENT-NAME"
# Set AZURE_OPENAI_API_KEY through your approved secret-injection mechanism.
$question = "Inspect the lesson page and summarize its headings."
& $python .\agent.py --model --question $question
```

Thao tác này chọn dùng suy luận có tính phí. Máy khách gọi
[API hoàn tất cuộc trò chuyện v1](https://learn.microsoft.com/azure/foundry/openai/api-version-lifecycle)
bằng tên triển khai của bạn, các lệnh gọi bất đồng bộ, không tự động thử lại suy luận,
và vòng lặp công cụ có giới hạn. Tính năng này không dùng MCP Sampling hoặc điểm cuối GitHub Models
đã ngừng hoạt động. Hãy báo lỗi từ nhà cung cấp thay vì thay thế thông tin xác thực còn thiếu
hoặc các triển khai không khả dụng bằng một mô hình được mã hóa cứng.

## Kiểm tra, gỡ lỗi và thử nghiệm

Dùng [hướng dẫn Inspector dùng chung](../../inspector/README.md) với
`browser_server.py stdio` hoặc điểm cuối HTTP. Gọi `inspect_lesson_page`
với `{}`. Nếu thiếu Chromium, công cụ sẽ báo lỗi: hãy chạy lệnh cài đặt trình duyệt
thay vì cho rằng trình duyệt hệ thống tương thích.

Để đặt điểm ngắt Python, hãy chọn môi trường ảo này trong VS Code và
khởi chạy tập lệnh bằng Python Debugger, hoặc chạy:

```powershell
& $python -m debugpy --listen 127.0.0.1:5678 --wait-for-client `
    .\browser_server.py http
```

Gắn trình gỡ lỗi vào cổng 5678 và kết nối máy khách riêng.
Không có cấu hình gỡ lỗi Toolkit được thiết lập sẵn.

Đối với mọi bài kiểm thử, hãy tạo [môi trường xác thực ở thư mục gốc mô-đun](../../README.md#install-and-test-the-complete-module),
rồi chạy từ thư mục mô-đun:

```powershell
& $python -m pytest -q tests
```

Các bài kiểm thử này bao quát việc chạy trình duyệt thực tế, stdio hiện đại,/khám phá HTTP và siêu dữ liệu trên dây
, thông điệp công cụ có kiểu của nhà cung cấp và các lệnh gọi nhà cung cấp không hợp lệ. Suy luận Foundry trực tiếp
và các máy chủ trực quan cần được xác thực tương tác riêng.

## Khắc phục sự cố

- Nếu công cụ trình duyệt báo thiếu Chromium, hãy chạy
  `& $python -m playwright install chromium` trong cùng môi trường.
- Nếu không thể kết nối HTTP, hãy khởi động máy chủ trước, kiểm tra URL và cổng,
  đồng thời dừng mọi máy chủ khác đang sử dụng cổng đó.
- Nếu `server/discover` hết thời gian chờ, hãy kiểm tra phiên bản Python đã chọn và
  môi trường, đồng thời tìm lỗi từ máy chủ. Hết thời gian chờ có nghĩa là quá trình khám phá chưa
  hoàn tất; đừng coi đó là lần chạy thành công hoặc âm thầm dùng giao thức
  cũ hơn. Nếu stdio vẫn không khả dụng, hãy thử các bước
  [dùng Streamable HTTP tại máy cục bộ](#use-streamable-http) thay thế.
- Nếu `--model` báo thiếu biến môi trường, hãy đặt ba
  `AZURE_OPENAI_...` giá trị được mô tả ở trên. Kiểm tra quyền truy cập triển khai và
  chi tiết lỗi từ nhà cung cấp thay vì đưa thông tin xác thực vào tệp mã nguồn.

Quay lại [Bài thực hành 2](../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Tuyên bố miễn trừ trách nhiệm**:
Tài liệu này đã được dịch bằng dịch vụ dịch thuật AI [Co-op Translator](https://github.com/Azure/co-op-translator). Mặc dù chúng tôi cố gắng đảm bảo độ chính xác, xin lưu ý rằng bản dịch tự động có thể chứa lỗi hoặc sai sót. Tài liệu gốc bằng ngôn ngữ gốc nên được coi là nguồn tin chính thức. Đối với thông tin quan trọng, nên sử dụng dịch vụ dịch thuật chuyên nghiệp bởi con người. Chúng tôi không chịu trách nhiệm về bất kỳ hiểu lầm hoặc giải thích sai nào phát sinh từ việc sử dụng bản dịch này.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->