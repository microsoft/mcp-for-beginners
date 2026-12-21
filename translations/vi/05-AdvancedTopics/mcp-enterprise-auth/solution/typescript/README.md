# Bài thực hành xác thực doanh nghiệp: giải pháp TypeScript

> Bài học này hướng đến [đặc tả MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Bản chuyển này chạy hợp đồng cốt lõi của bài thực hành trong cùng tiến trình, với cùng các nhà phát hành cục bộ,
đối tượng nhận và ID máy khách như trong [giải pháp Python](../python/README.md). Bản chuyển này
không cần MCP SDK, vì nội dung bao quát việc cấp và kiểm tra token thay vì một
giao thức truyền tải MCP. Mỗi lần chạy sẽ tạo khóa ký riêng, vì vậy kho mã không lưu
khóa nào.

## Điều kiện tiên quyết

- Node.js 26.14.0
- Không cần tài nguyên đám mây, tài khoản hay quyền truy cập mạng

## Chạy bài thực hành

Từ thư mục này, hãy chạy:

```powershell
npm ci
npm run build
npm test
```

Kết quả dự kiến là `tests 13`, `pass 13`, và `fail 0`. Để in bản tóm tắt không chứa token của từng kịch bản, hãy chạy
Để in bản tóm tắt không chứa token, hãy chạy `npm start`.

## Các bài kiểm thử chứng minh điều gì

Mỗi bài kiểm thử đều kết thúc bằng một lần kiểm tra nhật ký kiểm toán, trong `src/audit.ts`, để xác minh từng token
đã được cấp hoặc chấp nhận và báo lỗi nếu bất kỳ luồng nào mở rộng quyền truy cập. Luồng bắt buộc phải
dừng lại cũng không có phản hồi token hay kết quả công cụ.

| Tiêu chí | Bài kiểm thử |
| --- | --- |
| Ba đối tượng nhận riêng biệt trong quá trình trao đổi ID-JAG, và máy chủ MCP từ chối một ID-JAG | `EMA ID-JAG exchange has three distinct audiences and the MCP server rejects the ID-JAG` |
| Token thông tin xác thực máy khách không có chủ thể người dùng và không thể gọi công cụ được ủy quyền cho người dùng | `a client credentials token carries no user subject and can't call a user-delegated tool` |
| Token sai đối tượng nhận bị từ chối, đồng thời có một trường hợp đối chứng với đối tượng nhận chính xác | `rejects a token for another resource, and a correctly signed token with the wrong aud` |
| Chuyển sang ủy quyền người dùng khi EMA không được quảng bá | `falls back to standard user delegation when the AS doesn't advertise EMA` |
| Lỗi rõ ràng khi bắt buộc phải có EMA hoặc không có phương án dự phòng | `fails cleanly, with no IdP or token request, when EMA is required or there's no fallback` |
| Một trường hợp không khớp RFC 9207 về `iss` khiến máy khách dừng lại trước mọi yêu cầu cấp token | `rejects an iss mismatch before any token request`, `compares iss as an exact string and allows no iss only when the AS doesn't advertise it` |
| Mã thông báo làm mới bị từ chối sẽ dẫn đến việc ủy quyền lại với cùng các phạm vi | `handles a declined refresh token by re-authorizing with the same scopes` |
| Không có `offline_access` yêu cầu khi AS không liệt kê mục đó | `doesn't ask for offline_access when the AS doesn't list it` |
| Làm mới không bao giờ bổ sung phạm vi | `never lets a refresh add scopes` |
| URL siêu dữ liệu có đường dẫn theo thứ tự SEP-2351 | `builds pathful metadata URLs in SEP-2351 order and tries them in that order` |
| Thông tin xác thực được định danh theo nhà phát hành | `keys credentials by issuer, so tenant 1 credentials never reach tenant 2` |
| Ủy quyền người dùng với PKCE, `resource`, và xác thực tăng cường | `user delegation steps up to notes:write and acts for Alice` |

Nếu bạn xóa phần `iss` đối chiếu khỏi `checkAuthorizationResponse` trong
`src/client.ts`, hai bài kiểm thử RFC 9207 sẽ thất bại.

## Những nội dung bản chuyển này không lặp lại

Bài thực hành Python cũng bao quát các nội dung sau, nhưng bản chuyển này thì không:

- Các nhà cung cấp xác thực MCP Python SDK đối chiếu với bộ dữ liệu kiểm thử
- Đăng ký CIMD và DCR sau khi máy chủ chuyển đi, cùng với DCR `application_type`
- Các bảng về những vi phạm claim ID-JAG và chính sách nhóm của IdP
- Một bài kiểm thử gửi các tiêu đề `Mcp-Method` hoặc `Mcp-Name` không khớp. Máy chủ tài nguyên
  kiểm tra chúng, nhưng không có bài kiểm thử nào trong bản chuyển này gửi giá trị không khớp.
- Các bước kiểm tra tính nhất quán giữa bản ghi và README

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Tuyên bố miễn trừ trách nhiệm**:
Tài liệu này đã được dịch bằng dịch vụ dịch thuật AI [Co-op Translator](https://github.com/Azure/co-op-translator). Mặc dù chúng tôi cố gắng đảm bảo độ chính xác, xin lưu ý rằng bản dịch tự động có thể chứa lỗi hoặc sai sót. Tài liệu gốc bằng ngôn ngữ gốc nên được coi là nguồn tin chính thức. Đối với thông tin quan trọng, nên sử dụng dịch vụ dịch thuật chuyên nghiệp bởi con người. Chúng tôi không chịu trách nhiệm về bất kỳ hiểu lầm hoặc giải thích sai nào phát sinh từ việc sử dụng bản dịch này.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->