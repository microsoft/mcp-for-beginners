# Ủy quyền JWT cục bộ

Bài học này hướng đến [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Chạy máy chủ cục bộ để kiểm tra token đào tạo đã ký và phạm vi của token.

## Bạn sẽ học được gì

Tạo token, gọi một công cụ được bảo vệ và tìm hiểu về phạm vi bị từ chối.

## Điều kiện tiên quyết

Sử dụng Node.js 26.14.0 LTS. Bài thực hành HS256 cục bộ này hướng dẫn xác thực token và
kiểm tra phạm vi, không phải OAuth dùng trong môi trường thực tế. Đừng công khai máy chủ hoặc tái sử dụng
các token đào tạo này.
Trước tiên, hãy xem [bài học về xác thực](../../README.md) .

## Thiết lập và chạy

Trong thư mục này, cài đặt các phần phụ thuộc và build:

```sh
npm ci
npm run build
```

Tạo bí mật ký bằng PowerShell, sau đó tạo một token có thời hạn ngắn:

```powershell
$env:JWT_SECRET = [Convert]::ToHexString([System.Security.Cryptography.RandomNumberGenerator]::GetBytes(32))
npm run generate
npm start
```

Trình tạo lưu token vào `.env.token` tệp bị bỏ qua mà không
in token hoặc thay đổi `.env`. Tạo token mới sẽ thay thế token `.env.token`.
Đừng chia sẻ token hoặc commit tệp. Hạn chế quyền truy cập tệp bằng cách sử dụng
quyền của hệ điều hành. Token hết hạn sau một giờ.
Trên các hệ thống POSIX, trình tạo thiết lập quyền chỉ dành cho chủ sở hữu trước khi ghi,
kể cả khi thay thế tệp hiện có. Trên Windows, hãy tự cấu hình ACL của tệp;
các bit chế độ POSIX không cung cấp tính năng bảo vệ ACL của Windows.
Trong một cửa sổ dòng lệnh thứ hai tại thư mục này, chạy `npm run client`. Máy khách đọc
token này và ghim `2026-07-28`;
máy chủ xác minh HS256, thời hạn, bên phát hành, đối tượng nhận, người dùng và `User.Read` phạm vi
trong mỗi yêu cầu. Đặt cùng giá trị `JWT_SECRET` khi khởi động lại máy chủ.

Máy chủ lắng nghe tại `127.0.0.1:8000/mcp`, từ chối các giá trị Host/và Origin không đáng tin cậy,
đồng thời không duy trì các kết nối phiên. `process-files` nhận danh sách tệp của nó
một cách tường minh thay vì lưu trạng thái ẩn theo từng phiên. Máy khách
báo cáo `Files processed: 3`: ví dụ này đếm các tên được cung cấp; nó không
đọc các tệp đó. Trong `src/server.ts`, thay đổi phạm vi bắt buộc từ `User.Read`
thành `User.Write`, build lại và khởi động lại để thấy `403`. Khi hoàn tất, hãy khôi phục
phạm vi ban đầu và build lại.

## Các khái niệm

JSON Web Token (JWT) chứa các claim như bên phát hành và đối tượng nhận.
HS256 ký token bằng một bí mật dùng chung; phạm vi xác định một quyền.
Bài thực hành cục bộ này không phải là máy chủ ủy quyền OAuth.

## Khắc phục sự cố

Nếu máy khách hoặc tập lệnh kiểm tra token báo lỗi `Run npm run generate first`,
hãy chạy `npm run generate` từ thư mục này để tạo `.env.token`, rồi thử lại.

Nếu máy khách nhận được `401`, hãy tạo token mới bằng cùng `JWT_SECRET`
giá trị mà máy chủ đang chạy sử dụng. Nếu kết nối bị từ chối, hãy kiểm tra xem máy chủ có đang chạy không.
nếu kết nối bị từ chối.

## Chạy các bài kiểm thử hồi quy

Chạy `npm test` từ thư mục này để kiểm thử việc tạo token và các lỗi hồi quy liên quan đến tệp token
. Bộ kiểm thử xác thực JavaScript dùng chung cũng chạy các bài kiểm thử này.
Bài kiểm thử quyền POSIX được bỏ qua trên Windows và không xác thực ACL của Windows.

## Kiểm tra mức độ hiểu bài

Chỉ chữ ký hợp lệ đã đủ để cấp quyền truy cập chưa? Chưa. Máy chủ này cũng kiểm tra
các claim của token và phạm vi bắt buộc.

## Tóm tắt

Máy chủ kiểm tra chữ ký, các claim và phạm vi bắt buộc của token.

## Tiếp theo

Tiếp tục tìm hiểu [OAuth](../../../../05-AdvancedTopics/mcp-oauth2-demo/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Tuyên bố miễn trừ trách nhiệm**:
Tài liệu này đã được dịch bằng dịch vụ dịch thuật AI [Co-op Translator](https://github.com/Azure/co-op-translator). Mặc dù chúng tôi cố gắng đảm bảo độ chính xác, xin lưu ý rằng bản dịch tự động có thể chứa lỗi hoặc sai sót. Tài liệu gốc bằng ngôn ngữ gốc nên được coi là nguồn tin chính thức. Đối với thông tin quan trọng, nên sử dụng dịch vụ dịch thuật chuyên nghiệp bởi con người. Chúng tôi không chịu trách nhiệm về bất kỳ hiểu lầm hoặc giải thích sai nào phát sinh từ việc sử dụng bản dịch này.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->