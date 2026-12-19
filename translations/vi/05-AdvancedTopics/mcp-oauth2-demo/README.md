# Lời chào MCP được bảo vệ bằng OAuth

Bài học này hướng đến [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Sử dụng Java 25 LTS (Temurin 25.0.5.1+2), Maven 3.9.16, Spring AI 2.1.0,
và MCP Java SDK 2.2.0. Tìm phiên bản Spring Boot trong [pom.xml](../../../../05-AdvancedTopics/mcp-oauth2-demo/pom.xml).

**Giai đoạn 3 · Trung cấp · Thời lượng ước tính 60–120 phút**, không tính thời gian thiết lập,
tải xuống và cấp phát tài nguyên đám mây. Trước tiên, hãy hoàn thành [Mô-đun 02 về bảo mật](../../02-Security/README.md)
và [xác thực đơn giản](../../03-GettingStarted/11-simple-auth/README.md).

OAuth cho phép ứng dụng khách lấy mã truy cập cho một tài nguyên được bảo vệ. Ở đây,
tài nguyên là điểm cuối MCP và đối tượng nhận của mã thông báo xác định
điểm cuối đó. Ví dụ này sử dụng quy trình cấp thông tin xác thực ứng dụng khách cho một chương trình tự
hoạt động; ví dụ không minh họa người dùng đăng nhập.
Mã truy cập là Mã thông báo Web JSON (JWT): một tập hợp xác nhận đã ký, bao gồm
nhà phát hành, đối tượng nhận dự kiến và quyền. Phạm vi nêu tên một quyền
mà ứng dụng khách yêu cầu.

Máy chủ **phát hành** là máy chủ ủy quyền phát hành mã thông báo. Một
**mã thông báo bearer** được ứng dụng khách gửi để truy cập tài nguyên dành cho nó,
vì vậy hãy giữ bí mật mã này. Siêu dữ liệu tài nguyên được bảo vệ cho ứng dụng khách biết tài nguyên nào
được bảo vệ và tìm máy chủ ủy quyền ở đâu.

> [!WARNING]
> Đây là ví dụ học tập cục bộ giữa các máy, không phải nhà cung cấp danh tính
> dùng trong môi trường sản xuất. Ứng dụng khách và mã thông báo được lưu trong bộ nhớ, còn khóa ký thay đổi
> khi khởi động. Không bao giờ triển khai bí mật ứng dụng khách dùng chung hoặc được lưu trong mã nguồn.

## Bạn sẽ học được gì

- Phát hành mã truy cập bằng quy trình cấp thông tin xác thực ứng dụng khách OAuth.
- Khám phá siêu dữ liệu tài nguyên được bảo vệ bằng RFC 9728.
- Yêu cầu mã thông báo cho tài nguyên MCP bằng `resource` của RFC 8707.
- Xác thực nhà phát hành JWT, đối tượng nhận và `mcp.access` phạm vi trong các yêu cầu MCP.
- Gọi một công cụ MCP thực tế bằng SDK chính thức và xác thực bearer.

Công cụ `hello` MCP khả dụng tại `/mcp`. Không có phiên hoặc bước bắt tay khi khởi động
. SDK cung cấp siêu dữ liệu và tiêu đề HTTP cho từng yêu cầu.

## Thiết lập

Mở PowerShell trong `05-AdvancedTopics\mcp-oauth2-demo`. Đặt
`OAUTH_CLIENT_SECRET` thành một giá trị cục bộ duy nhất, không đưa giá trị này vào mã nguồn
hoặc lịch sử shell. Nhập giá trị khi được nhắc:

```powershell
$secret = Read-Host "Local client secret" -AsSecureString
$env:OAUTH_CLIENT_SECRET = [System.Net.NetworkCredential]::new("", $secret).Password
```

`.env.example` liệt kê các cài đặt;
Spring Boot không tự động tải `.env` các tệp.

```powershell
mvn clean verify
```

Các bài kiểm thử cung cấp một bí mật cục bộ tạm thời, khởi động trên một cổng cục bộ ngẫu nhiên, lấy
mã thông báo và dùng SDK chính thức để khám phá rồi gọi công cụ greeting.
Không sử dụng thông tin xác thực Azure hay nhà cung cấp ủy quyền bên ngoài.
Quá trình dựng sẽ kết thúc bằng `BUILD SUCCESS`. Nếu không tìm thấy Maven hoặc Java,
hãy cài đặt các phiên bản nêu trên rồi mở lại cửa sổ dòng lệnh; nếu quá trình dựng thất bại,
hãy đọc lỗi Maven đầu tiên thay vì tiếp tục chạy lệnh khởi động máy chủ.

## Chạy cục bộ

Từ thư mục này, khi đã đặt `OAUTH_CLIENT_SECRET` :

```powershell
mvn spring-boot:run
```

Dịch vụ liên kết với `127.0.0.1:8081`. Giao vận MCP chỉ cho phép tiêu đề Host và Origin của địa chỉ loopback
. Thiếu mã thông báo bearer sẽ trả về 401 cùng một
`WWW-Authenticate` thử thách dẫn đến siêu dữ liệu tài nguyên được bảo vệ:

```powershell
curl.exe -i http://127.0.0.1:8081/mcp
curl.exe http://127.0.0.1:8081/.well-known/oauth-protected-resource
```

Trong một cửa sổ dòng lệnh PowerShell khác, đặt cùng giá trị cục bộ `OAUTH_CLIENT_SECRET`,
rồi yêu cầu mã thông báo mà không ghi vào tệp:

```powershell
$credentials = [Convert]::ToBase64String([Text.Encoding]::UTF8.GetBytes("mcp-client:$env:OAUTH_CLIENT_SECRET"))
$response = Invoke-RestMethod -Method Post -Uri http://127.0.0.1:8081/oauth2/token `
    -Headers @{ Authorization = "Basic $credentials" } `
    -Body @{ grant_type = "client_credentials"; scope = "mcp.access"; resource = "http://127.0.0.1:8081/mcp" }
$token = $response.access_token
```

Máy chủ ủy quyền từ chối khi thiếu chỉ báo tài nguyên hoặc chỉ báo khác với giá trị yêu cầu.
Máy chủ tài nguyên chỉ chấp nhận JWT được ký bằng khóa của bản minh họa này, có
nhà phát hành đã cấu hình, tài nguyên MCP làm đối tượng nhận và phạm vi bắt buộc.

`OAuthMcpProtocolTest.java` minh họa cách đính kèm mã thông báo vào mọi yêu cầu của
SDK chính thức:

```java
var transport = HttpClientMcpTransport.builder(base + "/mcp")
        .requestCustomizer(McpHttpRequestCustomizer.fromSync(
                (request, headers, context) -> headers.set("Authorization", "Bearer " + token)))
        .build();
```

Gọi `client.discover()`, `client.tools().list()`, sau đó
`client.tool("hello").arguments(Map.of()).call()`. Lời chào là
`Hello from MCP OAuth2 Demo!`; kết quả công cụ có `resultType: "complete"`.
Tài nguyên và lời nhắc đều trống.

Với cùng giá trị `$token`trong bộ nhớ, hãy kiểm tra lời chào qua Inspector:
Bước tùy chọn này yêu cầu Node.js **26.14.0** và kết nối mạng để tải
gói Inspector được chỉ định.

```powershell
npx @modelcontextprotocol/inspector@2.18.0 --cli http://127.0.0.1:8081/mcp --transport http --protocol-era modern --connect-timeout 15000 --stored-auth-only --method tools/call --tool-name hello --header "Authorization: Bearer $token"
```

Chỉ định rõ phiên bản giao thức và không để mã thông báo trong tệp hay mã nguồn
. `--stored-auth-only` ngăn việc đăng nhập tương tác ngoài dự kiến; lệnh này
cung cấp trực tiếp mã thông báo bearer thay vì dùng OAuth qua trình duyệt.
Kết quả mong đợi là `Hello from MCP OAuth2 Demo!` trong một kết quả gọi công cụ hoàn tất. Nếu nhận được
401, hãy kiểm tra máy chủ đang chạy, cả hai cửa sổ dòng lệnh dùng cùng một bí mật
và mã thông báo được yêu cầu cho `http://127.0.0.1:8081/mcp`. Dừng máy chủ
bằng Ctrl+C khi hoàn tất.

## Kiểm tra mức độ hiểu bài

Tại sao mã truy cập dành cho một API khác lại không đủ ở đây? Máy chủ
đối chiếu đối tượng nhận của mã thông báo với tài nguyên MCP của chính nó. Ví dụ cục bộ
xác thực ranh giới đó; nó không thiết lập dịch vụ danh tính dùng trong môi trường sản xuất.

## Bộ chứa

```powershell
docker build -t mcp-oauth2-demo .
docker run --rm -p 127.0.0.1:8081:8081 -e SERVER_ADDRESS=0.0.0.0 -e OAUTH_CLIENT_SECRET mcp-oauth2-demo
```

Bộ chứa sử dụng Java 25. Cổng máy chủ được công bố chỉ liên kết với loopback.
Việc chạy trong bộ chứa tách biệt với các bài kiểm thử Maven. Hãy chạy lệnh trong cửa sổ dòng lệnh
mà `OAUTH_CLIENT_SECRET` vẫn được đặt, rồi dừng bằng Ctrl+C.

Sau bài thực hành cục bộ hoặc tùy chọn với bộ chứa, hãy xóa các biến và
cài đặt môi trường trong từng cửa sổ dòng lệnh PowerShell:

```powershell
Remove-Variable secret, credentials, response, token -ErrorAction SilentlyContinue
Remove-Item Env:\OAUTH_CLIENT_SECRET -ErrorAction SilentlyContinue
```

## Đăng nhập trong môi trường sản xuất và tương tác

Dùng máy chủ ủy quyền OAuth 2.1 bên ngoài cho ứng dụng khách tương tác, với
mã ủy quyền kèm PKCE, kiểm tra nhà phát hành, khóa lưu trữ lâu dài, mã thông báo
gắn với tài nguyên và có thời hạn ngắn, cùng thông tin xác thực được quản lý. Quy trình cấp thông tin xác thực ứng dụng khách của ví dụ này
không triển khai đăng nhập qua trình duyệt, PKCE, CIMD hoặc DCR.
Đăng ký ứng dụng khách động (DCR) đăng ký ứng dụng khách với một máy chủ
ủy quyền. Bản minh họa này không chuyển tiếp mã thông báo của nhà cung cấp mô hình đến máy chủ MCP.
PKCE gắn mã ủy quyền với ứng dụng khách đã yêu cầu mã đó; phương thức S256
tạo thử thách bằng hàm băm SHA-256. CIMD
(Tài liệu siêu dữ liệu ID ứng dụng khách) mô tả ứng dụng khách thông qua siêu dữ liệu được công bố.
Bài học về [Entra](../mcp-security-entra/README.md) giải thích quy trình tương tác
chi tiết hơn.

Nếu thay đổi địa chỉ cục bộ, hãy cấu hình `DEMO_OAUTH_ISSUER` và
`DEMO_OAUTH_RESOURCE` nhất quán với yêu cầu mã thông báo và siêu dữ liệu, đồng thời
xem lại danh sách cho phép HTTP. Đừng đưa máy chủ ủy quyền chạy trong tiến trình này
vào sử dụng như một dịch vụ sản xuất. Các quy trình Entra ID trực tiếp, nhà cung cấp bên ngoài, triển khai Azure
và bộ chứa vẫn là những bước xác thực riêng, phụ thuộc vào thông tin xác thực.

Xem [các yêu cầu ủy quyền hiện hành](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization).

## Tiếp theo

**Trước:** [xác thực đơn giản](../../03-GettingStarted/11-simple-auth/README.md) ·
**Tiếp:** [Microsoft Entra ID và ủy quyền MCP](../mcp-security-entra/README.md).
Thiết kế [triển khai Azure](./apimoauth.md) là nội dung ôn tập nâng cao tùy chọn.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Tuyên bố miễn trừ trách nhiệm**:
Tài liệu này đã được dịch bằng dịch vụ dịch thuật AI [Co-op Translator](https://github.com/Azure/co-op-translator). Mặc dù chúng tôi cố gắng đảm bảo độ chính xác, xin lưu ý rằng bản dịch tự động có thể chứa lỗi hoặc sai sót. Tài liệu gốc bằng ngôn ngữ gốc nên được coi là nguồn tin chính thức. Đối với thông tin quan trọng, nên sử dụng dịch vụ dịch thuật chuyên nghiệp bởi con người. Chúng tôi không chịu trách nhiệm về bất kỳ hiểu lầm hoặc giải thích sai nào phát sinh từ việc sử dụng bản dịch này.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->