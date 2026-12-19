# Bảo vệ một điểm cuối MCP

Bài học này nhắm đến [đặc tả MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Kết nối một ứng dụng khách MCP cục bộ với máy chủ được bảo vệ bằng token do nhà phát hành cung cấp.

## Bạn sẽ học được gì

Cấu hình xác minh token và phân biệt giữa xác thực với việc phát hành token.

## Điều kiện tiên quyết

Sử dụng CPython **3.13.17**, **mcp==2.3.0**, và **PyJWT==2.15.1**.
Bạn cần một nhà phát hành đáng tin cậy có thể cấp token truy cập cho tài nguyên cục bộ này.
Để tìm hiểu thuật ngữ JWT, RS256 và JWKS, hãy xem [bài thực hành JWT](../../jwt-lab/python/README.md).

## Thiết lập và chạy

Trong thư mục này:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
if (-not (Test-Path .env)) { Copy-Item .env.example .env }
```

Trên macOS hoặc Linux, hãy dùng `source .venv/bin/activate` và
`[ -e .env ] || cp .env.example .env`. Bước sao chép giữ nguyên tệp
`.env` đang tồn tại.
Đặt `OAUTH_ISSUER` và `OAUTH_JWKS_URL` thành nhà phát hành đáng tin cậy của bạn và URL bộ khóa công khai của nhà phát hành đó, đồng thời đặt
URL bộ khóa, và đặt
`MCP_RESOURCE=http://127.0.0.1:8000/mcp`.
Lấy token truy cập RS256 từ nhà phát hành đó với đối tượng nhận/và tài nguyên bằng
thành `MCP_RESOURCE` và phạm vi chính xác `mcp:read`. Đặt token vào `MCP_ACCESS_TOKEN`.
Hãy dùng HTTPS cho nhà phát hành và JWKS bên ngoài môi trường phát triển cục bộ.

```powershell
python server.py
```

Chạy `python client.py` trong một cửa sổ dòng lệnh thứ hai, dùng cùng môi trường.
Ứng dụng khách khám phá máy chủ hiện đại rồi gọi `get_time`, hàm này trả về
dấu thời gian theo UTC có thông tin múi giờ. Tuyệt đối không đưa `.env` vào kho mã hoặc dùng khóa API của nhà cung cấp làm
token truy cập MCP.

## Những điều bạn học được

của SDK chính thức `TokenVerifier` và `AuthSettings` thực thi việc xác thực,
các phạm vi chính xác và ràng buộc tài nguyên. Giai đoạn này dùng chung
[`JWTVerifier`](../../../../../../../03-GettingStarted/11-simple-auth/solution/python/util.py), thành phần kiểm tra chữ ký RS256
dựa trên JWKS, nhà phát hành, đối tượng nhận, các yêu cầu về danh tính và thời hạn hết hiệu lực. Giai đoạn giải pháp yêu cầu
thay vì `Admin.Write` Không còn token cố định hoặc phần mềm trung gian tùy chỉnh để phân tích tiêu đề. `mcp:read`.
SDK công bố

RFC 9728 `/.well-known/oauth-protected-resource/mcp` (Các lệnh gọi chưa xác thực nhận phản hồi 401 kèm theo).
và một con trỏ siêu dữ liệu `WWW-Authenticate` . Token hợp lệ nhưng thiếu phạm vi bắt buộc sẽ nhận phản hồi 403.
Yêu cầu token cho đúng tài nguyên tuân theo RFC 8707.
Mẫu này sử dụng token hiện có; không trình bày quy trình
đăng nhập tương tác, chấp thuận hoặc PKCE.
Chạy

các bài kiểm thử Python dùng chung [từ](../../../../tests/python/README.md) thư mục gốc của kho mã. Chúng sử dụng một nhà phát hành JWKS cục bộ chỉ dành cho kiểm thử, với chữ ký RSA thực
, không dùng trình xác minh bỏ qua kiểm tra. Tích hợp với nhà phát hành bên ngoài cần có
thông tin xác thực và một nhà phát hành đáng tin cậy.
Mẫu mã nguồn:

ủy quyền của SDK chính thức [Kiểm tra mức độ hiểu bài](https://py.sdk.modelcontextprotocol.io/run/authorization/).

## Mẫu này có phát hành token truy cập không? Không. Mẫu xác thực token từ một nhà phát hành đáng tin cậy.

Nhà phát hành.
Khắc phục sự cố

## Nếu ứng dụng khách không thể kết nối, hãy kiểm tra xem máy chủ có đang chạy trên cổng 8000 hay không.

Nếu gặp lỗi 401 hoặc 403, hãy xác nhận nhà phát hành, đối tượng nhận, thời hạn hết hiệu lực và
phạm vi của token có khớp với các thiết lập hay không. Đừng chia sẻ token hoặc nhật ký có chứa token. `mcp:read`
Tóm tắt

## Máy chủ xác thực token do nhà phát hành cung cấp trước khi xử lý yêu cầu.

Tiếp theo là gì

## Tiếp tục với

giải pháp xác thực [giải pháp xác thực](../../../solution/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Tuyên bố miễn trừ trách nhiệm**:
Tài liệu này đã được dịch bằng dịch vụ dịch thuật AI [Co-op Translator](https://github.com/Azure/co-op-translator). Mặc dù chúng tôi cố gắng đảm bảo độ chính xác, xin lưu ý rằng bản dịch tự động có thể chứa lỗi hoặc sai sót. Tài liệu gốc bằng ngôn ngữ gốc nên được coi là nguồn tin chính thức. Đối với thông tin quan trọng, nên sử dụng dịch vụ dịch thuật chuyên nghiệp bởi con người. Chúng tôi không chịu trách nhiệm về bất kỳ hiểu lầm hoặc giải thích sai nào phát sinh từ việc sử dụng bản dịch này.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->