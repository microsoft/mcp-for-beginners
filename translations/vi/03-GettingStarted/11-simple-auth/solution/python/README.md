# Xác minh mã thông báo truy cập OAuth có phạm vi

Bài học này hướng đến [đặc tả MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Chạy máy chủ MCP cục bộ chấp nhận các mã thông báo có phạm vi từ một bên phát hành đáng tin cậy.

## Bạn sẽ học được gì

Xác minh chữ ký và các thông tin xác nhận của mã thông báo, đồng thời yêu cầu một phạm vi cụ thể.

## Điều kiện tiên quyết

Sử dụng CPython **3.13.17**, **mcp==2.3.0**, và **PyJWT==2.15.1**.
Bạn cần một bên phát hành đáng tin cậy có thể cấp mã thông báo truy cập cho tài nguyên cục bộ này.
Để tìm hiểu thuật ngữ JWT, RS256 và JWKS, hãy xem
[bài thực hành JWT](../../code/jwt-lab/python/README.md).

## Thiết lập và chạy

Từ thư mục này:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
if (-not (Test-Path .env)) { Copy-Item .env.example .env }
```

Trên macOS hoặc Linux, dùng `source .venv/bin/activate` và
`[ -e .env ] || cp .env.example .env`. Thao tác sao chép giữ nguyên tệp
`.env` hiện có.
Đặt `OAUTH_ISSUER`, `OAUTH_JWKS_URL`, và `MCP_RESOURCE` cho
máy chủ ủy quyền đáng tin cậy của bạn và điểm cuối cục bộ. Tài nguyên phải là
`http://127.0.0.1:8000/mcp` cho lệnh khởi chạy này.
Lấy mã thông báo truy cập với tài nguyên/đối tượng và phạm vi chính xác
`Admin.Write`; đặt `MCP_ACCESS_TOKEN`. Bộ xác minh yêu cầu `iss`, `aud`,
`exp`, `iat`, `sub`, `client_id`, và một chuỗi `scope` được phân tách bằng dấu cách.
Giữ cấu hình bên phát hành nhất quán với URL bên phát hành chính xác của mã thông báo.
Sử dụng HTTPS cho bên phát hành và JWKS ngoài môi trường phát triển cục bộ.

```powershell
python server.py
```

Trong một cửa sổ dòng lệnh khác, với cùng môi trường, hãy chạy `python client.py`.
Kết quả chứa thời gian hiện tại với độ lệch `+00:00` UTC.
Không bao giờ commit `.env`. `util.py` xác minh mã thông báo; giờ đây nó không còn tạo
mã thông báo hoặc ghi thông tin xác thực vào `.env`.

## Những gì bạn sẽ học và xác minh

Máy chủ xác thực chữ ký RS256 thông qua URL JWKS đã cấu hình,
bên phát hành, đối tượng, thời hạn hết hạn, thông tin xác nhận danh tính và việc mã thông báo thuộc chính xác phạm vi yêu cầu.
SDK `AuthSettings(validate_token_resource=True)` bổ sung ràng buộc tài nguyên.
SDK cung cấp siêu dữ liệu tài nguyên được bảo vệ theo RFC 9728 và các phản hồi thử thách 401;
RFC 8707 ràng buộc mã thông báo được cấp với tài nguyên này.
Máy chủ không chuyển tiếp mã thông báo truy cập đến dịch vụ khác.

Giai đoạn [cơ bản](../../code/basic/python/README.md) dùng chung bộ xác minh này nhưng
yêu cầu `mcp:read`; giai đoạn này minh họa một chính sách ủy quyền khác.
Bài [thực hành JWT](../../code/jwt-lab/python/README.md) giải thích về chữ ký, chứ không phải việc
cấp OAuth. Không giai đoạn nào thay thế được một máy chủ ủy quyền thực sự.

Chạy [các bài kiểm thử Python dùng chung](../../../tests/python/README.md) từ thư mục gốc của
kho lưu trữ. Chúng kiểm tra một trình lắng nghe HTTP thực và bên phát hành JWKS chỉ dùng cho kiểm thử,
các tiêu đề bearer sai định dạng, chữ ký không hợp lệ, bên phát hành,/đối tượng,/thời hạn hết hạn,
các lỗi, kiểm tra phạm vi chính xác, siêu dữ liệu, dấu thời gian UTC và các kiểm tra/Origin và Host.
Các bài kiểm thử ngoại tuyến này không xác nhận khả năng tích hợp với bên phát hành bên ngoài hoặc quy trình
đăng nhập/tương tác bằng PKCE; những việc đó cần một máy chủ ủy quyền được cấu hình riêng.

Mẫu tham khảo: [cơ chế ủy quyền của SDK chính thức](https://py.sdk.modelcontextprotocol.io/run/authorization/).

## Kiểm tra mức độ hiểu bài

Máy chủ này có cấp mã thông báo không? Không. Máy chủ xác thực mã thông báo truy cập từ một
máy chủ ủy quyền đã cấu hình.

## Khắc phục sự cố

Nếu ứng dụng khách không thể kết nối, hãy kiểm tra xem máy chủ có đang chạy trên cổng 8000 không.
Nếu gặp lỗi 401 hoặc 403, hãy xác nhận bên phát hành, đối tượng, thời hạn hết hạn của mã thông báo và
`Admin.Write` phạm vi có khớp với các cài đặt không. Đừng chia sẻ mã thông báo hoặc nhật ký có chứa
mã đó.

## Tóm tắt

Máy chủ xác thực mã thông báo do bên phát hành cung cấp và thực thi phạm vi bắt buộc.

## Tiếp theo

Tiếp tục đến [OAuth](../../../../05-AdvancedTopics/mcp-oauth2-demo/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Tuyên bố miễn trừ trách nhiệm**:
Tài liệu này đã được dịch bằng dịch vụ dịch thuật AI [Co-op Translator](https://github.com/Azure/co-op-translator). Mặc dù chúng tôi cố gắng đảm bảo độ chính xác, xin lưu ý rằng bản dịch tự động có thể chứa lỗi hoặc sai sót. Tài liệu gốc bằng ngôn ngữ gốc nên được coi là nguồn tin chính thức. Đối với thông tin quan trọng, nên sử dụng dịch vụ dịch thuật chuyên nghiệp bởi con người. Chúng tôi không chịu trách nhiệm về bất kỳ hiểu lầm hoặc giải thích sai nào phát sinh từ việc sử dụng bản dịch này.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->