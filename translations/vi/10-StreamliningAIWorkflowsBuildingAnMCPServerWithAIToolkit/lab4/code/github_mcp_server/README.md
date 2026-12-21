# Máy chủ MCP cho quy trình GitHub

Tìm hiểu cách yêu cầu cấp quyền rõ ràng khi sao chép kho Git và mở trình chỉnh sửa.
Bài học này nhắm đến [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Sử dụng CPython **3.13.17**, MCP SDK **2.3.0**, debugpy tùy chọn **1.8.22**,
và Inspector tùy chọn **2.18.0**. Các công cụ giảng dạy cục bộ này không phải là
dịch vụ sản xuất có xác thực.

Đây là phần bổ trợ có thể chạy được của [Lab 4](../../README.md). Máy chủ cung cấp
hai công cụ, nhưng người vận hành phải cấp quyền rõ ràng cho các tác động phụ của chúng.
Danh sách cho phép là tập hợp các URL kho lưu trữ mà người vận hành cho phép.

## Cài đặt và chạy

Từ thư mục này trong PowerShell:

```powershell
python -m venv "$env:TEMP\mcp10-github"
$python = "$env:TEMP\mcp10-github\Scripts\python.exe"
& $python -m pip install --require-hashes -r requirements.lock
& $python .\src\__init__.py http
```

Điểm cuối là `http://127.0.0.1:3001/mcp`. Với các ứng dụng khách stdio, hãy dùng cùng
trình thông dịch với `src\__init__.py stdio`. Cả hai công cụ đều được liệt kê ngay lập tức,
nhưng các tác động phụ sẽ bị từ chối cho đến khi người vận hành cấu hình quyền.
Nhấn Ctrl+C để dừng máy chủ HTTP khi hoàn tất.

Với uv, hãy đặt `UV_PROJECT_ENVIRONMENT` thành một đường dẫn ngắn dành riêng, chẳng hạn như
`$env:TEMP\mcp10-github-uv`. Để dùng bản phân giải phụ thuộc bắc cầu đã được đưa vào kho lưu trữ, hãy chạy
`uv sync --frozen --extra dev
--python 3.13.17`, sau đó `uv run --frozen python src/__init__.py http`.
Xem [ghi chú thiết lập và nền tảng của mô-đun](../../../README.md#install-and-test-the-complete-module).

## Cấp quyền cho một quy trình cụ thể

Dừng trình lắng nghe trước khi thay đổi môi trường. Trong cửa sổ dòng lệnh của bạn,
chọn một không gian làm việc chuyên dụng đã tồn tại, không phải bản sao của chương trình học.
Dùng kho GitHub qua HTTPS mà bạn được phép đọc:

```powershell
$env:MCP_WORKSPACE = "C:\mcp-workshop"
$env:MCP_ALLOWED_REPOSITORIES = "https://github.com/YOUR-OWNER/YOUR-REPOSITORY"
# Optional, only after approving desktop launches:
$env:MCP_ALLOW_EDITOR = "1"
$env:MCP_VSCODE_EXE = "C:\PATH-TO-TRUSTED-VSCODE\Code.exe"
& $python .\src\__init__.py http
```

Trước tiên, hãy tự tạo `C:\mcp-workshop` ; máy chủ sẽ không tự chọn không gian làm việc
cho bạn. Trên macOS/Linux, hãy dùng đường dẫn tuyệt đối đến tệp thực thi VS Code gốc, không dùng
trình bao bọc shell. Bản Insiders sử dụng `MCP_VSCODE_INSIDERS_EXE` và
`use_insiders: true` đối số công cụ.

| Công cụ | Đối số | Kết quả có cấu trúc thành công |
| --- | --- | --- |
| `git_clone_repo` | `repo_url`, `target_folder` | Thư mục và URL |
| `open_in_vscode` | `folder_path`, `use_insiders` | Thư mục và trình chỉnh sửa |

Dùng URL khớp chính xác với danh sách cho phép và một thư mục đích tương đối mới để sao chép kho.
Việc mở trình chỉnh sửa yêu cầu một thư mục tương đối đã tồn tại và có thể có `use_insiders`.
Có thể phân tách nhiều URL kho lưu trữ được phê duyệt bằng dấu phẩy. Không chấp nhận ký tự đại diện,
thông tin xác thực trong URL, URL Git cục bộ hoặc máy chủ tùy ý.
Không sao chép đệ quy các mô-đun con. Các đối số thư mục phải được phân giải hoàn toàn
bên trong không gian làm việc. Không cấp quyền ghi vào không gian làm việc đó cho người dùng cục bộ
không đáng tin cậy: việc kiểm tra đường dẫn không phải là cơ chế cách ly trước các thay đổi hệ thống tệp đồng thời.

Trước tiên, hãy kiểm tra khả năng phát hiện và từ chối bằng
[hướng dẫn Inspector dùng chung](../../../inspector/README.md). Việc sao chép thực tế
cần người vận hành phê duyệt và có quyền truy cập mạng. Kết quả công cụ xác nhận đã khởi chạy trình chỉnh sửa
không chứng minh rằng giao diện đồ họa của nó đã hiển thị hay dự án đáng tin cậy.
Hãy xem xét mã đã sao chép và sử dụng Workspace Trust của VS Code trước khi bật tiện ích mở rộng,
tác vụ hoặc tập lệnh của dự án.

## Gỡ lỗi và kiểm thử

Dừng trình lắng nghe rồi khởi động nó bằng debugpy:

```powershell
& $python -m debugpy --listen 127.0.0.1:5678 --wait-for-client `
    .\src\__init__.py http
```

Trong VS Code, chọn môi trường rồi đính kèm Python Debugger vào cổng 5678.
Kết nối riêng ứng dụng khách MCP; không có cấu hình khởi chạy Toolkit tự động.

Để thử các công cụ mà không thực hiện thao tác GitHub hoặc trên máy tính để bàn bên ngoài, hãy dùng
[môi trường xác thực ở thư mục gốc của mô-đun](../../../README.md#install-and-test-the-complete-module).
Từ thư mục mô-đun:

```powershell
& $python -m pytest -q tests\test_tools.py tests\test_protocol.py
```

Các bài kiểm thử sử dụng một kho Git tạm thời, một tiến trình trình chỉnh sửa được ghi nhận và thao tác
gọi công cụ MCP thực. Chúng không sao chép từ GitHub, sửa đổi bản sao chương trình học
hay khởi chạy trình chỉnh sửa thực tế.

## Giới hạn triển khai

HTTP liên kết với loopback bằng danh sách cho phép Host/và Origin chính xác. Đặt `PORT` để thay đổi
giá trị này và cập nhật tất cả URL của ứng dụng khách. Đừng công khai trình lắng nghe không có xác thực.
Ưu tiên stdio cho các ứng dụng máy tính để bàn. Việc sử dụng trong môi trường sản xuất cần có các biện pháp
[kiểm soát quyền và cách ly](../../../README.md#connect-and-deploy-safely)
được mô tả trong phần tổng quan mô-đun.

## Khắc phục sự cố

- Nếu thao tác sao chép bị từ chối, hãy kiểm tra xem URL có khớp chính xác với một mục trong
  `MCP_ALLOWED_REPOSITORIES`hay không, và liệu `MCP_WORKSPACE` có tồn tại hay không. Khởi động lại
  máy chủ sau khi thay đổi biến môi trường.
- Nếu đích đã tồn tại, hãy chọn một thư mục tương đối khác. Sau khi
  hết thời gian chờ, hãy kiểm tra mọi đích được tạo dở trước khi thử lại.
- Nếu thao tác mở trình chỉnh sửa bị từ chối, hãy xác nhận rằng bạn đã phê duyệt, `MCP_ALLOW_EDITOR`,
  đường dẫn đến tệp thực thi gốc chính xác và thư mục đã tồn tại. Việc thử khởi chạy
  không chứng minh rằng cửa sổ trình chỉnh sửa đã mở.
- Nếu cổng 3001 đang bận, hãy dừng trình lắng nghe khác hoặc đặt `PORT` rồi cập nhật
  URL của ứng dụng khách.

Quay lại [Lab 4](../../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Tuyên bố miễn trừ trách nhiệm**:
Tài liệu này đã được dịch bằng dịch vụ dịch thuật AI [Co-op Translator](https://github.com/Azure/co-op-translator). Mặc dù chúng tôi cố gắng đảm bảo độ chính xác, xin lưu ý rằng bản dịch tự động có thể chứa lỗi hoặc sai sót. Tài liệu gốc bằng ngôn ngữ gốc nên được coi là nguồn tin chính thức. Đối với thông tin quan trọng, nên sử dụng dịch vụ dịch thuật chuyên nghiệp bởi con người. Chúng tôi không chịu trách nhiệm về bất kỳ hiểu lầm hoặc giải thích sai nào phát sinh từ việc sử dụng bản dịch này.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->