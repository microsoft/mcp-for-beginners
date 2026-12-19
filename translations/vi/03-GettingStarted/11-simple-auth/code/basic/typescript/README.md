# Xác thực bearer cục bộ

Bài học này hướng đến [đặc tả MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Chạy máy chủ cục bộ được bảo vệ bằng thông tin xác thực bearer.

## Bạn sẽ học được gì

Gửi một mã thông báo dùng để hướng dẫn kèm theo yêu cầu và quan sát yêu cầu bị từ chối khi mã thông báo không hợp lệ.

## Điều kiện tiên quyết

Sử dụng Node.js 26.14.0 LTS. Đây là thông tin xác thực cục bộ dùng để hướng dẫn, không phải máy chủ ủy quyền OAuth
hay thiết kế xác thực dành cho môi trường production. Các triển khai từ xa
cần HTTPS và quy trình ủy quyền theo đặc tả.
Trước tiên, hãy xem lại [bài học về xác thực](../../../README.md) .

## Thiết lập và chạy

Từ thư mục này, hãy cài đặt các phần phụ thuộc và biên dịch mẫu:

```sh
npm ci
npm run build
```

Trong PowerShell, tạo một mã thông báo ngẫu nhiên dùng để hướng dẫn rồi khởi động máy chủ:

```powershell
$env:MCP_TOKEN = [Convert]::ToHexString([System.Security.Cryptography.RandomNumberGenerator]::GetBytes(32))
$env:MCP_TOKEN
npm start
```

Sao chép mã thông báo đang hiển thị và giữ riêng tư; đừng commit mã đó hoặc chia sẻ đầu ra của terminal.
Trong cửa sổ PowerShell thứ hai tại thư mục này, hãy đặt
`$env:MCP_TOKEN = "<the-token-from-the-first-terminal>"` và chạy
`npm run client`.
Máy khách được ghim phiên bản sẽ tự tìm máy chủ và gọi `get-current-time`.
Đầu ra liệt kê công cụ đó và bao gồm thời gian UTC hiện tại; thời gian sẽ thay đổi.
Máy chủ chỉ liên kết với `127.0.0.1:8000`, kiểm tra Host và Origin, đồng thời xác thực
thông tin xác thực bearer trong mọi yêu cầu. Máy chủ không tạo phiên MCP.

Thay đổi giá trị môi trường của máy khách để xác minh `401 Unauthorized`. Thiếu
thông tin xác thực và thông tin xác thực không có tiền tố `Bearer` cũng bị từ chối.

## Khái niệm

Thông tin xác thực bearer cấp quyền truy cập cho bất kỳ ai cung cấp nó. Hãy giữ riêng tư.
Mẫu này so sánh một mã thông báo cục bộ; nó không cấp hoặc xác thực mã thông báo OAuth.

## Khắc phục sự cố

Nếu máy khách không thể kết nối, hãy kiểm tra xem máy chủ có còn chạy không, cả hai
terminal có sử dụng cùng một mã thông báo không và cổng 8000 có bị tiến trình khác chiếm dụng không.

## Kiểm tra mức độ hiểu bài

Mã thông báo dùng để hướng dẫn có phải là một triển khai OAuth dành cho production không? Không. Ví dụ này
sử dụng thông tin xác thực bearer cục bộ và không triển khai máy chủ ủy quyền.

## Tóm tắt

Máy khách gửi mã thông báo cục bộ dùng để hướng dẫn kèm theo mỗi yêu cầu đến máy chủ.

## Tiếp theo

Tiếp tục với [giải pháp xác thực](../../../solution/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Tuyên bố miễn trừ trách nhiệm**:
Tài liệu này đã được dịch bằng dịch vụ dịch thuật AI [Co-op Translator](https://github.com/Azure/co-op-translator). Mặc dù chúng tôi cố gắng đảm bảo độ chính xác, xin lưu ý rằng bản dịch tự động có thể chứa lỗi hoặc sai sót. Tài liệu gốc bằng ngôn ngữ gốc nên được coi là nguồn tin chính thức. Đối với thông tin quan trọng, nên sử dụng dịch vụ dịch thuật chuyên nghiệp bởi con người. Chúng tôi không chịu trách nhiệm về bất kỳ hiểu lầm hoặc giải thích sai nào phát sinh từ việc sử dụng bản dịch này.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->