# Xác thực doanh nghiệp trong Python

> Bài học này nhắm đến [đặc tả MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Chạy ủy quyền người dùng, phần mở rộng thông tin xác thực máy khách và Ủy quyền được quản lý bởi doanh nghiệp
dựa trên một IdP cục bộ, một máy chủ ủy quyền MCP cục bộ và hai
máy chủ MCP cục bộ. Hãy đọc [tổng quan bài học](../../README.md) trước tiên.

> [!CAUTION]
> Đây là các mô hình minh họa, không phải mã dùng trong môi trường sản xuất. Chúng ký token bằng
> các khóa ES256 tạm thời được tạo trong bộ nhớ, sử dụng đồng hồ cố định và định tuyến
> các yêu cầu “HTTP” thông qua lệnh gọi hàm. Chúng không công bố JWKS, luân chuyển
> khóa, lưu trữ bí mật an toàn hoặc mở socket. Khi triển khai thực tế, hãy sử dụng nhà cung cấp danh tính của bạn và
> hỗ trợ OAuth của MCP SDK.

## Điều kiện tiên quyết và thiết lập

Sử dụng Python 3.13.17. Trong thư mục này:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

Trên macOS/Linux, hãy kích hoạt bằng `source .venv/bin/activate` thay vào đó.
Ghim phiên bản duy nhất là MCP SDK 2.3.0. Gói này cũng cài đặt PyJWT và `cryptography`, vốn được
các mô hình minh họa dùng để ký token. Để chạy kiểm thử bằng pytest, hãy cài đặt thêm
`"pytest>=9.2.0,<10"`. Trình chạy `unittest` của thư viện chuẩn cũng hoạt động.

## Chạy

```powershell
python -W error demo.py
```

Bản minh họa chạy tám tình huống và in ra một báo cáo JSON. Báo cáo không bao giờ
chứa token. Hãy so sánh với
[đầu ra dự kiến](../../README.md#expected-output).

Để tạo lại các bản ghi HTTP trong `../../transcripts`, hãy chạy:

```powershell
python -W error demo.py --write-transcripts
```

Một bài kiểm thử so sánh các bản ghi đã lưu với đầu ra mới, vì vậy hãy tạo lại chúng
bất cứ khi nào bạn thay đổi mô hình minh họa.

## Xác minh

```powershell
python -W error -m pytest -q
```

Hoặc, không dùng pytest:

```powershell
python -W error -m unittest -v test_enterprise_auth
```

Kỳ vọng có 33 bài kiểm thử thành công. Chúng không cần mạng: một bài kiểm thử vô hiệu hóa socket và
chạy mọi tình huống. Mỗi bài kiểm thử kết thúc bằng một cuộc kiểm tra nhật ký, đối chiếu từng token được cấp hoặc
chấp nhận với các giới hạn lấy từ cấu hình, vì vậy nếu một luồng mở rộng
quyền truy cập thì bài kiểm thử chạy luồng đó sẽ thất bại. Xem
[Xác minh hành vi](../../README.md#verify-the-behavior) để biết các bài kiểm thử được ánh xạ
với từng tiêu chí.

## Thư mục này có gì

| Tệp | Chức năng |
| --- | --- |
| `idp.py` | IdP doanh nghiệp. Đăng nhập cho người dùng, sau đó đổi ID token lấy ID-JAG (RFC 8693) theo chính sách nhóm. |
| `authorization_server.py` | Máy chủ ủy quyền MCP có issuer chứa đường dẫn. Hỗ trợ `authorization_code` với PKCE, `refresh_token`, `client_credentials`, và grant JWT bearer dành cho ID-JAG. Từ chối refresh token trừ khi được cấu hình. |
| `resource_server.py` | Lớp HTTP của máy chủ MCP. Kiểm tra `typ`, `iss`, `aud`, phạm vi và các `Mcp-Method` và `Mcp-Name` header, đồng thời cung cấp siêu dữ liệu tài nguyên được bảo vệ. |
| `discovery.py` | Tạo URL siêu dữ liệu theo thứ tự SEP-2351 và kiểm tra siêu dữ liệu `issuer`. |
| `client.py` | Ba máy khách: ủy quyền người dùng, dịch vụ và tác tử EMA. Ngoài ra còn có kiểm tra RFC 9207, thương lượng phần mở rộng, phương án dự phòng và thông tin xác thực được khóa theo issuer. |
| `world.py` | Kết nối các bên thành một thế giới trong bộ nhớ, định tuyến yêu cầu theo máy chủ và đường dẫn, đồng thời từ chối mọi máy chủ mà nó không sở hữu. |
| `tokens.py` | Các hàm trợ giúp ký và xác minh JWT chỉ dùng cho mục đích giảng dạy. |
| `wire.py` | Các kiểu yêu cầu và phản hồi dạng HTTP đơn giản. |
| `asgi.py` | Bộ chuyển đổi ASGI để các nhà cung cấp OAuth của MCP SDK có thể gọi các mô hình minh họa trong cùng tiến trình. |
| `demo.py` | Chạy các tình huống, in báo cáo và tạo các bản ghi. |
| `test_enterprise_auth.py` | Các bài kiểm thử. |

## Thử thay đổi thiết lập của mô hình minh họa

`world.build_world()` nhận các đối số từ khóa để thay đổi từng thứ một.
Ví dụ, tắt cấu hình hồ sơ ID-JAG trong siêu dữ liệu của máy chủ ủy quyền
và cung cấp cho tác tử EMA một máy khách dự phòng. Trong thư mục này, hãy chạy:

```powershell
python -W error -c "import demo, world; w = world.build_world(advertise_id_jag=False); agent = demo.ema_agent(w, fallback=demo.desktop(w)); print(agent.call('https://mcp.example.com/notes', 'list_my_notes').status, agent.steps)"
```

Đầu ra dự kiến:

```text
200 ['fallback:authorization_code']
```

Nếu không có `fallback=`, tác tử sẽ phát sinh lỗi `ExtensionUnavailable` trước khi gửi
bất kỳ yêu cầu token nào. Đọc `build_world` trong `world.py` để biết các thiết lập khác, chẳng hạn
như `metadata_location`, `issue_refresh_tokens`, `include_iss`, và
`support_client_credentials`.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Tuyên bố miễn trừ trách nhiệm**:
Tài liệu này đã được dịch bằng dịch vụ dịch thuật AI [Co-op Translator](https://github.com/Azure/co-op-translator). Mặc dù chúng tôi cố gắng đảm bảo độ chính xác, xin lưu ý rằng bản dịch tự động có thể chứa lỗi hoặc sai sót. Tài liệu gốc bằng ngôn ngữ gốc nên được coi là nguồn tin chính thức. Đối với thông tin quan trọng, nên sử dụng dịch vụ dịch thuật chuyên nghiệp bởi con người. Chúng tôi không chịu trách nhiệm về bất kỳ hiểu lầm hoặc giải thích sai nào phát sinh từ việc sử dụng bản dịch này.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->