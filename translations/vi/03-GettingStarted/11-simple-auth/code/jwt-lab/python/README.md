# Tìm hiểu các claim JWT được ký

Bài học này hướng đến [đặc tả MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Ký và xác minh một token dùng trong bài học ở máy cục bộ mà không khởi chạy máy chủ MCP.

## Bạn sẽ học được gì

Nhận biết các claim JWT phổ biến và giải thích chữ ký xác minh điều gì.

## Điều kiện tiên quyết

Sử dụng CPython **3.13.17** và **PyJWT[crypto]==2.15.1**.
Các ví dụ MCP xung quanh sử dụng **mcp==2.3.0**; bài thực hành điều kiện tiên quyết này không
cung cấp endpoint MCP.

## Thiết lập và chạy

Trong thư mục này:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python lab.py
```

Trên macOS hoặc Linux, kích hoạt bằng `source .venv/bin/activate`.
Chương trình tạo khóa RSA tạm thời, ký JWT RS256 có thời hạn năm phút,
rồi xác minh chữ ký, nhà phát hành, đối tượng nhận và thời hạn trước khi in các claim.
Khóa và token không được ghi ra đĩa.

Đầu ra là một từ điển Python chứa `iss` (nhà phát hành), `aud` (đối tượng
nhận), `sub` (chủ thể), `client_id`, `scope`, `iat` (thời điểm phát hành), và
`exp` (hết hạn). Thời gian thay đổi mỗi lần chạy.

## Những điều bạn học được

Mã thông báo web JSON (JWT) chứa các claim: những khẳng định như ai đã phát hành token và
người dùng dự kiến của nó. RS256 là thuật toán chữ ký sử dụng khóa riêng
để ký và khóa công khai để xác minh. JWKS là tập hợp khóa công khai được công bố mà
trình xác minh có thể dùng để kiểm tra chữ ký.

Việc ký JWT minh họa tính toàn vẹn, không phải quy trình đăng nhập OAuth hay máy chủ
cấp quyền. Khóa được tạo trong ví dụ chỉ dành cho việc học; đừng dùng bài thực hành này
để tạo token cho máy chủ được bảo vệ.
Máy chủ [MCP cơ bản](../../basic/python/README.md) thay vào đó tin cậy một
JWKS của nhà phát hành bên ngoài và yêu cầu token truy cập gắn với tài nguyên.

Chạy [các bài kiểm thử Python dùng chung](../../../../tests/python/README.md) từ
thư mục gốc kho lưu trữ để chạy bài thực hành và kiểm tra các trường hợp lỗi của trình xác minh HTTP thực tế.
Đăng nhập tương tác và PKCE không được triển khai trong bài thực hành này.

Tài liệu tham khảo: [cách sử dụng PyJWT](https://pyjwt.readthedocs.io/en/stable/usage.html).

## Khắc phục sự cố

Nếu Python không thể nhập `jwt` hoặc `cryptography`, hãy kích hoạt môi trường ảo
và chạy lại `python -m pip install -r requirements.txt` từ thư mục này.

## Kiểm tra mức độ hiểu của bạn

Việc ký JWT có triển khai đăng nhập OAuth không? Không. Việc ký minh họa tính toàn vẹn;
đăng nhập và cấp quyền cần các cơ chế bổ sung.

## Tóm tắt

Chữ ký JWT bảo vệ các claim khỏi bị sửa đổi mà không bị phát hiện; nó không
triển khai đăng nhập.

## Tiếp theo

Tiếp tục với [máy chủ MCP cơ bản](../../basic/python/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Tuyên bố miễn trừ trách nhiệm**:
Tài liệu này đã được dịch bằng dịch vụ dịch thuật AI [Co-op Translator](https://github.com/Azure/co-op-translator). Mặc dù chúng tôi cố gắng đảm bảo độ chính xác, xin lưu ý rằng bản dịch tự động có thể chứa lỗi hoặc sai sót. Tài liệu gốc bằng ngôn ngữ gốc nên được coi là nguồn tin chính thức. Đối với thông tin quan trọng, nên sử dụng dịch vụ dịch thuật chuyên nghiệp bởi con người. Chúng tôi không chịu trách nhiệm về bất kỳ hiểu lầm hoặc giải thích sai nào phát sinh từ việc sử dụng bản dịch này.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->