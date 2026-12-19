# Lập kế hoạch triển khai MCP được bảo vệ bằng OAuth với Azure

Bài học này hướng đến [đặc tả MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Azure Container Apps lưu trữ container; Azure API Management (APIM) là
cổng nằm trước điểm cuối MCP của ứng dụng.

**Giai đoạn 5 · Nâng cao · Ước tính 60–120 phút**, không tính thiết lập, tải xuống,
và cấp phát tài nguyên đám mây. Trước tiên hãy hoàn thành [Bảo mật Mô-đun 02](../../02-Security/README.md),
bài học OAuth [cục bộ](README.md), và [Mô-đun 09](../../09-CaseStudy/README.md).
APIM là một cổng có thể xác thực và định tuyến các yêu cầu trước khi chúng đến
phần phụ trợ của bạn; nó không thay thế các bước kiểm tra ủy quyền ở phần phụ trợ.
Chia sẻ tài nguyên giữa các nguồn gốc (CORS) kiểm soát những nguồn gốc trình duyệt nào có thể đọc
phản hồi; đây không phải là giải pháp thay thế cho việc ủy quyền.
OpenID Connect (OIDC) là một lớp định danh được xây dựng trên OAuth.

> [!IMPORTANT]
> Phụ lục này là danh sách kiểm tra thiết kế triển khai, không phải hướng dẫn triển khai Azure đã được thử nghiệm.
> Bản demo cục bộ chưa chỉnh sửa
> chưa sẵn sàng để mở cổng truy cập công khai. Các bài kiểm tra cục bộ không sử dụng Container App, chính sách APIM, nhà cung cấp danh tính bên ngoài
> hay thông tin xác thực đám mây nào.

## Bạn sẽ học được gì

- Xác định tài nguyên MCP công khai và nhà phát hành của máy chủ ủy quyền.
- Mô tả các bước kiểm tra cần thiết ở cổng và phần phụ trợ.
- Lập kế hoạch kiểm thử nghiệm thu trước khi tuyên bố một bản triển khai đã sẵn sàng cho môi trường sản xuất.

## Phiên bản mục tiêu và mã nguồn đã kiểm thử

| Thành phần | Mục tiêu |
|---|---|
| Đặc tả MCP | 2026-07-28 |
| Java LTS | Temurin 25.0.5.1+2 |
| Maven | 3.9.16 |
| Spring Boot | Xem [pom.xml](../../../../05-AdvancedTopics/mcp-oauth2-demo/pom.xml) |
| Spring AI | 2.1.0 |
| MCP Java SDK | 2.2.0 |
| MCP Inspector | 2.18.0 |
| Node.js cho Inspector | 26.14.0 |

Bắt đầu với [hướng dẫn thiết lập cục bộ và Inspector](README.md). Phần
triển khai thực tế, thay vì một ví dụ cấu hình thứ hai, mới là tài liệu tham chiếu:

- [Application.java](../../../../05-AdvancedTopics/mcp-oauth2-demo/src/main/java/com/example/mcp/Application.java) đăng ký
  công cụ greeting và các danh sách cho phép Host/và Origin trên loopback.
- [SecurityConfiguration.java](../../../../05-AdvancedTopics/mcp-oauth2-demo/src/main/java/com/example/mcp/SecurityConfiguration.java)
  tách biệt bộ lọc máy chủ ủy quyền và máy chủ tài nguyên, công bố
  siêu dữ liệu tài nguyên được bảo vệ, đồng thời xác thực nhà phát hành, đối tượng người nhận tài nguyên và phạm vi.
- [application.properties](../../../../05-AdvancedTopics/mcp-oauth2-demo/src/main/resources/application.properties) định nghĩa
  nhà phát hành, tài nguyên và cổng cục bộ.
- [OAuthMcpProtocolTest.java](../../../../05-AdvancedTopics/mcp-oauth2-demo/src/test/java/com/example/mcp/OAuthMcpProtocolTest.java)
  kiểm thử việc cấp mã thông báo cục bộ, siêu dữ liệu, các lệnh gọi MCP đã xác thực và
  các trường hợp từ chối truyền tải.
- [SecurityConfigurationTest.java](../../../../05-AdvancedTopics/mcp-oauth2-demo/src/test/java/com/example/mcp/SecurityConfigurationTest.java)
  kiểm tra cấu hình máy khách và từ chối nhà phát hành cũng như đối tượng người nhận JWT không chính xác.

Các bài kiểm thử đó không chứng minh rằng một cổng sẽ giữ nguyên hành vi tương tự.
Bài thực hành này không cung cấp chính sách APIM có thể triển khai.

## Chọn tài nguyên công khai và nhà phát hành

Mục **nhà phát hành** xác định máy chủ ủy quyền ký mã thông báo.
Mục **đối tượng người nhận tài nguyên** xác định API mà mã thông báo có thể truy cập. ID máy khách
xác định ứng dụng gọi; nó không phải đối tượng người nhận tài nguyên MCP.

Ví dụ sau đây là các giá trị giữ chỗ cho thiết kế, không phải điểm cuối đã triển khai:

| Thiết lập | Ví dụ | Thỏa thuận cần thiết |
|---|---|---|
| Tài nguyên MCP công khai | `https://mcp.example.com/mcp` | Tham số `resource` của máy khách, đối tượng người nhận JWT, kiểm tra đối tượng người nhận của APIM và kiểm tra đối tượng người nhận ở phần phụ trợ |
| Nhà phát hành của máy chủ ủy quyền | `https://login.example.com/tenant` | Siêu dữ liệu nhà cung cấp, nhà phát hành JWT, độ tin cậy của APIM và độ tin cậy của phần phụ trợ |
| Quyền cần thiết | `mcp.access` | Quyền của mã thông báo và các quy tắc ủy quyền ở cả/cổng lẫn phần phụ trợ |
| Siêu dữ liệu tài nguyên được bảo vệ | URL HTTPS công khai được thông báo trong thử thách MCP | Mục `resource` trong siêu dữ liệu là tài nguyên MCP công khai; `authorization_servers` xác định nhà phát hành đáng tin cậy |

Dùng URI tài nguyên MCP công khai làm đối tượng người nhận, kể cả khi APIM truy cập một
tên máy chủ phần phụ trợ riêng khác. Giữ cho các giá trị này nhất quán thay vì
nới lỏng xác thực để chấp nhận ID máy khách hoặc mã thông báo của một API không liên quan.

Mẫu sử dụng quy trình cấp thông tin xác thực máy khách cục bộ, một danh mục máy khách trong bộ nhớ
và các khóa ký được tạo khi khởi động. Thay đổi `DEMO_OAUTH_ISSUER` hoặc
`DEMO_OAUTH_RESOURCE` sẽ thay đổi địa chỉ demo; việc đó không tích hợp với nhà cung cấp
danh tính bên ngoài, lưu trữ khóa lâu dài hay cấu hình độ tin cậy cho môi trường sản xuất.

Đối với môi trường sản xuất, hãy triển khai và xác thực tích hợp riêng với máy chủ ủy quyền
cùng quy trình luân chuyển khóa và quản lý thông tin xác thực bền vững trước khi
triển khai. Máy khách tương tác cần dùng quy trình mã ủy quyền OAuth 2.1 với
PKCE, xác thực nhà phát hành của phản hồi ủy quyền và các yêu cầu đăng ký máy khách
hiện hành, ưu tiên CIMD thay cho DCR đã lỗi thời. Bản demo máy-máy cục bộ
không triển khai các luồng tương tác đó. Hãy làm theo
[các yêu cầu ủy quyền MCP hiện hành](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization).

## Chuẩn bị ranh giới Container App

Dùng một ứng dụng container độc lập cho máy chủ Java tùy chỉnh này. Việc lưu trữ container
không tự động bổ sung hay nâng cấp khả năng ủy quyền MCP.

1. Tạo bản dựng và xác minh dự án cục bộ bằng cách sử dụng [README](README.md), sau đó
   tạo bản dựng từ [Dockerfile](../../../../05-AdvancedTopics/mcp-oauth2-demo/Dockerfile) trong môi trường có Docker. Việc
   thực thi container không nằm trong phạm vi các bài kiểm thử Maven cục bộ.
2. Lập kế hoạch cổng đích ingress là **8081**, để khớp với mẫu này. Cấu hình mặc định của mẫu
   `SERVER_ADDRESS=127.0.0.1` không thể truy cập thông qua chuyển tiếp cổng container.
   Việc liên kết bên trong container bằng `SERVER_ADDRESS=0.0.0.0` là cần thiết cho
   ingress nhưng không khiến ứng dụng sẵn sàng sử dụng công khai.
3. Giữ trình xác thực tiêu đề SDK. Thay các danh sách cho phép chỉ dùng cục bộ bằng
   các giá trị Host phần phụ trợ được xem xét rõ ràng,/cùng các Origin trình duyệt được phê duyệt cho cấu trúc liên kết đã chọn. Đừng xóa bước xác thực hoặc dùng ký tự đại diện
   không giới hạn để khiến định tuyến hoạt động. Chỉ tin cậy các tiêu đề chuyển tiếp từ
   cổng mà bạn kiểm soát.
   Hãy chỉ tin cậy các tiêu đề chuyển tiếp từ cổng mà bạn kiểm soát.
4. Ưu tiên phần phụ trợ riêng tư mà APIM có thể truy cập, hoặc giới hạn ingress của phần phụ trợ trong
   mạng cổng dự kiến. Đừng khiến Container App có thể truy cập công khai
   chỉ để đơn giản hóa cấu hình cổng.
5. Yêu cầu HTTPS tại ranh giới công khai và xác thực chứng chỉ TLS của phần phụ trợ.
   Lưu thông tin xác thực trong kho bí mật được quản lý hoặc Key Vault, không lưu trong các lớp ảnh,
   lệnh hay tệp mã nguồn.
6. Giải quyết vấn đề lưu trữ khóa lâu dài và tích hợp nhà cung cấp trước khi thêm bản sao.
   Các khóa ký theo từng tiến trình trong bản demo chưa chỉnh sửa không phải là một dịch vụ
   định danh dùng chung và sẽ thay đổi khi dịch vụ khởi động lại.

Để biết các lựa chọn lưu trữ và ingress được hỗ trợ, hãy xem
[MCP trên Container Apps](https://learn.microsoft.com/azure/container-apps/mcp-overview)
và [ingress của Container Apps](https://learn.microsoft.com/azure/container-apps/ingress-overview).

## Cấu hình ranh giới APIM

Dùng APIM để bảo vệ và định tuyến điểm cuối HTTP MCP hiện có. Đừng cho rằng
việc bật tính năng MCP được quản lý sẽ nâng cấp giao thức của phần phụ trợ.

**Xác thực ở cả hai ranh giới.** Cấu hình một chính sách xác thực mã thông báo phù hợp
để kiểm tra chữ ký đáng tin cậy, nhà phát hành, thời hạn, đối tượng người nhận MCP công khai
và quyền bắt buộc trước khi định tuyến các yêu cầu gọi công cụ. Khớp với định dạng khai báo phạm vi
hoặc quyền ứng dụng thực tế của nhà cung cấp. Giữ nguyên việc xác thực JWT và
quyền ở phần phụ trợ, kể cả khi APIM xác thực cùng yêu cầu đó.

Chính sách `validate-jwt` của APIM có thể dùng tài liệu khám phá OpenID Connect của nhà cung cấp
để tìm khóa ký. Dùng siêu dữ liệu và cấu hình luân chuyển khóa được nhà cung cấp thực tế hỗ trợ.
Bản demo này không bật tính năng khám phá OIDC:
đừng giả định rằng `/.well-known/openid-configuration` tồn tại, và đừng nhầm lẫn
việc khám phá máy chủ ủy quyền với siêu dữ liệu tài nguyên MCP được bảo vệ.

**Giữ cho tính năng khám phá có thể truy cập.** Định tuyến siêu dữ liệu tài nguyên được bảo vệ mà không
yêu cầu mã thông báo truy cập mà máy khách đang cố lấy. Giữ nguyên
`WWW-Authenticate` thử thách 401 cùng `resource_metadata` URL của thử thách. Thử thách
và siêu dữ liệu phải chứa các URL HTTPS công khai có thể truy cập, không phải địa chỉ loopback hay
địa chỉ container riêng. Nếu APIM từ chối yêu cầu trước khi yêu cầu đến
phần phụ trợ, phản hồi 401 của chính APIM phải cung cấp thử thách siêu dữ liệu thích hợp.
Để việc khám phá máy chủ ủy quyền và các điểm cuối mã thông báo nằm ngoài yêu cầu mã thông báo truy cập của
tuyến công cụ MCP; điểm cuối mã thông báo vẫn yêu cầu xác thực máy khách
của nhà cung cấp đó.

Bản demo cục bộ kết hợp tạo thử thách siêu dữ liệu từ nhà phát hành cục bộ
vì cả hai vai trò dùng chung một nguồn gốc. Việc tách máy chủ ủy quyền
khỏi tài nguyên MCP đòi hỏi phải điều chỉnh logic đó và kiểm thử qua
cổng; chỉ thay đổi các thuộc tính địa chỉ là chưa đủ.

**Giữ nguyên giao thức.** Chuyển tiếp POST `/mcp`, phần thân JSON bao gồm
mỗi yêu cầu `_meta`, `MCP-Protocol-Version`, `Mcp-Method`, `Mcp-Name`, cùng các
tiêu đề thương lượng nội dung bắt buộc. Giữ nguyên lỗi JSON-RPC và phản hồi POST dạng luồng
mà không thay bằng HTML đăng nhập, đệm tiến trình cho đến khi hoàn tất
hoặc áp dụng thời gian chờ không phù hợp. Đừng thêm bắt tay khởi động,
tiêu đề phiên hay truyền tải GET có thể tiếp tục. Đừng dùng chung bộ nhớ đệm cho kết quả
MCP đã xác thực giữa các bên gọi.

**Đừng chuyển tiếp các mã thông báo không liên quan.** Cùng một mã thông báo bearer gắn với tài nguyên MCP
có thể đi qua APIM đến phần phụ trợ MCP của chính tài nguyên đó, nơi mã này được xác thực lại.
Đó là chuyển tiếp qua cổng cho một tài nguyên logic, không phải quyền chấp nhận
mã thông báo được cấp cho API khác hay chuyển tiếp mã đó đến dịch vụ hạ nguồn. Hãy lấy
thông tin xác thực được ủy quyền riêng và nhắm đúng đối tượng cho các lệnh gọi hạ nguồn.
Không bao giờ tắt xác thực ở phần phụ trợ hoặc thay thế kiểm tra đối tượng người nhận để khiến mã thông báo
được chấp nhận.

Xem [bảo vệ quyền truy cập MCP trong APIM](https://learn.microsoft.com/azure/api-management/secure-mcp-servers)
và tài liệu tham khảo về chính sách [validate-jwt](https://learn.microsoft.com/azure/api-management/validate-jwt-policy).

## Danh sách kiểm tra nghiệm thu triển khai

Chạy các bước kiểm tra này đối với cổng công khai và ghi lại các lệnh
cùng kết quả thực tế trước khi mô tả bản triển khai là hoạt động tốt:

- Yêu cầu thiếu mã thông báo trả về 401 kèm thử thách siêu dữ liệu tài nguyên được bảo vệ có thể truy cập;
  siêu dữ liệu xác định tài nguyên công khai và nhà phát hành đáng tin cậy.
- Nhà phát hành, đối tượng người nhận hoặc quyền sai, mã thông báo hết hạn và chữ ký không hợp lệ
  đều bị APIM và phần phụ trợ từ chối. Không có tuyến thay thế nào bỏ qua bước kiểm tra.
- Máy khách dùng giao thức hiện hành đã được cấp quyền có thể khám phá máy chủ, liệt kê và gọi
  `hello`, đồng thời nhận được lời chào mong đợi qua APIM.
- Phản hồi thô giữ nguyên `resultType`; phiên bản không được hỗ trợ sẽ bị từ chối;
  các biện pháp bảo vệ Origin/và Host cùng hành vi chỉ cho phép POST vẫn có hiệu lực.
- Nếu có dùng truyền tải dạng luồng, tiến trình và việc hoàn tất vẫn được giữ nguyên. Bộ nhớ đệm của cổng,
  CORS, chính sách lỗi và thời gian chờ không làm thay đổi hợp đồng MCP.
- Các bài kiểm thử khởi động lại, luân chuyển khóa ký và bản sao giữ nguyên hành vi
  ủy quyền dự kiến mà không làm lộ mã thông báo trong nhật ký.

Kết quả Java và Inspector cục bộ chỉ áp dụng cho mẫu cục bộ; chúng không
chứng minh hành vi triển khai trên Azure. Hãy xác minh tài nguyên Azure, định tuyến, chính sách,
độ tin cậy của nhà cung cấp và chi phí triển khai theo cấu hình triển khai của riêng bạn.

## Kiểm tra và bước tiếp theo

Nếu một cổng xác thực mã thông báo, phần phụ trợ có thể bỏ qua việc tự kiểm tra đối tượng người nhận và
quyền của nó không? Không. Hãy áp dụng và xác minh việc ủy quyền ở cả hai ranh giới.
Phụ lục này là bài tập thiết kế, không phải hướng dẫn triển khai. Hãy quay lại
[mục lục các chủ đề nâng cao](../README.md) để chọn một chủ đề Giai đoạn 5 khác.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Tuyên bố miễn trừ trách nhiệm**:
Tài liệu này đã được dịch bằng dịch vụ dịch thuật AI [Co-op Translator](https://github.com/Azure/co-op-translator). Mặc dù chúng tôi cố gắng đảm bảo độ chính xác, xin lưu ý rằng bản dịch tự động có thể chứa lỗi hoặc sai sót. Tài liệu gốc bằng ngôn ngữ gốc nên được coi là nguồn tin chính thức. Đối với thông tin quan trọng, nên sử dụng dịch vụ dịch thuật chuyên nghiệp bởi con người. Chúng tôi không chịu trách nhiệm về bất kỳ hiểu lầm hoặc giải thích sai nào phát sinh từ việc sử dụng bản dịch này.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->