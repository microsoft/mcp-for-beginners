# Bảo mật và đa thuê bao

Bài học này hướng đến [Đặc tả MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Sử dụng CPython **3.13.17**, **mcp 2.3.0**, và Inspector tùy chọn **2.18.0**.
Đọc các [yêu cầu ủy quyền](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)
và [các biện pháp bảo mật tốt nhất](https://modelcontextprotocol.io/docs/2026-07-28/tutorials/security/security_best_practices)
cùng với [ứng dụng có thể chạy](../solution/README.md).
Dành 45–90 phút, không tính thời gian thiết lập và tải xuống. Trước tiên hãy đọc
[bài thực hành về kiến trúc](../01-Architecture/README.md) ; phần kiểm tra cô lập trực tiếp cũng yêu cầu cơ sở dữ liệu chuyên dụng từ
bài thực hành 04 [Kiểm soát RLS](../04-Database/README.md).

## Mục tiêu học tập

- Triển khai và xác minh RLS để cô lập dữ liệu giữa các bên thuê.
- Thiết kế xác thực và ủy quyền bằng Microsoft Entra ID.
- Cấu hình ghi nhật ký kiểm tra với biện pháp bảo vệ dữ liệu phù hợp.
- Áp dụng phòng thủ nhiều lớp trong toàn bộ ứng dụng và cơ sở dữ liệu.
- Xác thực các biện pháp kiểm soát thông qua kiểm thử có hệ thống.
- Giám sát các sự kiện bảo mật và xác định quy trình ứng phó.

## Thiết lập ranh giới tin cậy

Ứng dụng được cung cấp **chỉ hỗ trợ stdio**. Người vận hành cục bộ đáng tin cậy cung cấp
`DATABASE_URL` và `ALLOWED_STORES`. Đối số công cụ, phản hồi yêu cầu cung cấp thông tin,
siêu dữ liệu máy khách và văn bản sản phẩm được truy xuất đều không đáng tin cậy. Không yếu tố nào trong số đó có thể thêm cửa hàng
vào danh sách cho phép của danh tính chính. Sử dụng một tiến trình riêng và thông tin xác thực cơ sở dữ liệu bị giới hạn
cho mỗi ranh giới bảo mật cục bộ.

`Principal.authorize` chạy trước mọi thao tác công cụ, trước khi truy cập cơ sở dữ liệu thông qua/nhà cung cấp
. MRTR chỉ lấy lựa chọn cửa hàng còn thiếu; nó không bao giờ cấp quyền truy cập.
Bên gọi có thể gửi phản hồi yêu cầu cung cấp thông tin tùy ý, vì vậy việc ủy quyền được chạy
lại sau khi lựa chọn. Không có lời gọi công cụ, phản hồi khám phá, kết nối
hay trạng thái tiếp diễn không rõ ràng nào trước đó có thể dùng làm bằng chứng về danh tính.

## Phân lớp các biện pháp kiểm soát cơ sở dữ liệu

Xem lại [schema.sql](../../../../11-MCPServerHandsOnLabs/solution/schema.sql) và
[`PostgresRepository`](../../../../11-MCPServerHandsOnLabs/solution/retail.py).

1. Sử dụng thông tin đăng nhập thời gian chạy không phải chủ sở hữu, không phải siêu người dùng và không có quyền kế thừa `mcp_reader`,
   không có `BYPASSRLS`và không có quyền ghi hoặc tạo lược đồ.
1. Bật và bắt buộc RLS trên mọi bảng thuộc sở hữu của bên thuê, bao gồm các bảng embedding
   và dòng mục hàng. Khóa ngoại tổng hợp bao gồm khóa bên thuê.
1. Sử dụng chính sách SELECT với thiết lập đóng an toàn khi thiếu/thiết lập cửa hàng rỗng.
1. Mở giao dịch chỉ đọc trước khi thiết lập ngữ cảnh bằng
   `set_config('app.store_id', $1, true)`.
1. Liên kết giá trị cho mọi truy vấn. Cung cấp các thao tác có tên, không cung cấp SQL do bên gọi gửi hoặc tùy ý
   tên bảng/hoặc tên cột.
1. Giới hạn phạm vi ngày, số lượng kết quả, kích thước nhóm kết nối và thời gian thực thi.

Thiết lập PostgreSQL tùy chỉnh **không phải là cơ chế xác thực**. Bất kỳ ai nắm giữ
thông tin đăng nhập cơ sở dữ liệu đều có thể thiết lập nó. Ứng dụng phải giữ kín
thông tin xác thực cơ sở dữ liệu, từ chối các cửa hàng không được phép và không cung cấp tuyến
SQL tùy ý. Để tăng cường bảo vệ trước trường hợp ứng dụng bị xâm phạm, hãy sử dụng
thông tin xác thực riêng cho từng bên thuê,/cơ sở dữ liệu hoặc ánh xạ danh tính được cơ sở dữ liệu thực thi.

`FORCE ROW LEVEL SECURITY` không giới hạn siêu người dùng hoặc `BYPASSRLS` vai trò.
Việc cấp phép và nạp dữ liệu sử dụng quyền hạn riêng của người vận hành. Không bao giờ đưa các
thông tin xác thực đó vào cấu hình máy chủ MCP. Mẫu chỉ đọc tên khách hàng tổng hợp; việc bổ sung dữ liệu cá nhân
(PII) đòi hỏi phải xem xét phân loại và lưu giữ dữ liệu.

## Thiết kế ranh giới ủy quyền HTTP từ xa

Danh tính cục bộ không đủ cho Azure Container Apps hoặc một máy chủ HTTP dùng chung
máy chủ. OAuth ủy quyền truy cập bằng mã thông báo; một **nhà phát hành** tạo mã thông báo và
trường **đối tượng nhận** xác định người nhận dự kiến. Proof Key for Code
Exchange (PKCE) liên kết mã ủy quyền với máy khách đã yêu cầu mã đó.
Giả mạo yêu cầu liên trang (CSRF) lừa trình duyệt gửi một yêu cầu không mong muốn;
giả mạo yêu cầu phía máy chủ (SSRF) lừa máy chủ truy xuất một
địa chỉ đích không mong muốn. Tấn công tái liên kết DNS thay đổi kết quả phân giải tên để chuyển hướng
yêu cầu đến một địa chỉ ngoài dự kiến. Bảo mật tầng truyền tải (TLS) bảo vệ
lưu lượng mạng. Hãy hoàn tất các biện pháp kiểm soát sau trước khi công khai một điểm cuối:

| Phạm vi | Thiết kế bắt buộc |
| --- | --- |
| Khám phá tài nguyên được bảo vệ | Công bố siêu dữ liệu RFC 9728 và một `WWW-Authenticate` thử thách hữu ích; máy khách khám phá siêu dữ liệu máy chủ ủy quyền đáng tin cậy qua RFC 8414 hoặc cơ chế khám phá OpenID Connect. |
| Luồng cấp mã ủy quyền | Sử dụng OAuth 2.1, PKCE với S256, so khớp URI chuyển hướng chính xác, bảo vệ CSRF và trạng thái dùng một lần, có thời hạn ngắn. |
| Chỉ báo tài nguyên | Đưa RFC 8707 `resource` vào cả yêu cầu ủy quyền lẫn yêu cầu mã thông báo để chỉ định URI máy chủ MCP chính tắc. |
| Xác minh mã thông báo | Trên mọi yêu cầu, xác thực chữ ký,/thuật toán, nhà phát hành đáng tin cậy, đối tượng nhận là máy chủ MCP, thời hạn hết hạn/thời điểm bắt đầu hiệu lực và phạm vi theo từng thao tác; ánh xạ danh tính đã xác minh sang các cửa hàng ở phía máy chủ. |
| Xác thực phản hồi của nhà phát hành | Ghi lại nhà phát hành dự kiến đã được xác thực cùng với yêu cầu PKCE. So sánh mọi giá trị `iss` nếu có một cách chính xác, kể cả trong phản hồi lỗi, trước khi gửi mã đến điểm cuối mã thông báo. Từ chối nếu thiếu `iss` nếu siêu dữ liệu có công bố `authorization_response_iss_parameter_supported=true`; nếu không được công bố và không có giá trị này, đặc tả cho phép tiếp tục. Không chuẩn hóa chuỗi nhà phát hành. |
| Đăng ký máy khách | Ưu tiên Tài liệu siêu dữ liệu ID máy khách (CIMD) hoặc đăng ký trước nếu được hỗ trợ. Đăng ký máy khách động đã bị khuyến nghị ngừng sử dụng, không phải lựa chọn mặc định của mẫu mới. Coi siêu dữ liệu đã tải về là không đáng tin cậy và phòng chống SSRF cũng như tái liên kết DNS. |
| Thông tin xác thực cho dịch vụ phía sau | Không bao giờ chuyển tiếp mã thông báo truy cập MCP của máy khách đến PostgreSQL hoặc Foundry. Lấy riêng một mã thông báo dịch vụ phía sau với phạm vi phù hợp/thông tin xác thực. |
| Ranh giới mạng | Sử dụng TLS, xác thực Host và Origin theo danh sách cho phép rõ ràng, từ chối Origin không hợp lệ, bảo vệ quá trình phân giải DNS và chỉ gắn các trình lắng nghe cục bộ vào loopback. Origin bị thiếu không phải là xác thực. |
| Sự đồng ý và phạm vi | Yêu cầu quyền tối thiểu và chỉ nâng cấp quyền cho thao tác hiện tại. Proxy cần có sự đồng ý của người dùng cho từng máy khách trước khi ủy quyền bên thứ ba. |

Sử dụng hỗ trợ Streamable HTTP phi trạng thái hiện tại của SDK và các máy khách
dùng giao thức hiện tại. Các yêu cầu HTTP thô phải có các tiêu đề định tuyến khớp nhau (`Mcp-Method`,
và `Mcp-Name` cho các thao tác có tên), siêu dữ liệu phiên bản và Authorization trên
mọi yêu cầu. Không đưa trở lại bắt tay, ID phiên, điểm cuối SSE cũ
hoặc một thiết lập `logging/setLevel` bền vững.

Bài học này mô tả ranh giới từ xa; ứng dụng không bao gồm bộ xác minh mã thông báo
hoặc điểm cuối đám mây. Kiểm thử khả năng tương tác giữa máy chủ ủy quyền, cổng và Entra
trong một triển khai thực tế, bao gồm cả kiểm thử âm tính.

## Kiểm tra và xác thực

Lưu giữ các sự kiện kiểm tra dành cho người vận hành về việc từ chối ủy quyền, kết quả công cụ, thời lượng
và mã tương quan không nhạy cảm. Hạn chế quyền truy cập và thời gian lưu giữ.
Không ghi nhật ký mã thông báo bearer, chuỗi kết nối, toàn bộ đối số, embedding sản phẩm
hoặc dữ liệu khách hàng. Thông báo nhật ký là bằng chứng phục vụ điều tra,
không phải bằng chứng cho thấy PostgreSQL đã từ chối quyền truy cập.

Chạy [các bài kiểm thử ngoại tuyến](../solution/README.md#run-without-external-services)
để kiểm tra cửa hàng bị từ chối và việc hủy MRTR. Chạy
[bài kiểm thử cơ sở dữ liệu trực tiếp](../solution/README.md#verify-real-postgresql-isolation)
để kiểm tra RLS thực tế, việc tái sử dụng nhóm kết nối, rollback và quyền chỉ đọc. Mock chỉ kiểm thử
hợp đồng của ứng dụng; kiểm thử phân tích SQL chỉ kiểm tra cú pháp.

## Thực hành

Tạo bảng mối đe dọa, bao gồm bên gọi công cụ không đáng tin cậy, máy chủ bị xâm phạm, mô tả sản phẩm độc hại,
thông tin xác thực cơ sở dữ liệu bị rò rỉ và vai trò người vận hành bị gán nhầm.
Với từng trường hợp, xác định biện pháp phòng ngừa, phát hiện, rủi ro còn lại và người chịu trách nhiệm.

Đối với ủy quyền từ xa, bổ sung kế hoạch kiểm thử âm tính cho đối tượng nhận sai, mã thông báo hết hạn,
nhà phát hành sai, giá trị `iss`không khớp dù đã được cung cấp, thiếu giá trị được công bố `iss`,
Origin không đáng tin cậy, quyền truy cập cửa hàng bị thu hồi và tái sử dụng mã tham chiếu giữa các bên thuê. Ghi lại
lỗi giao thức HTTP/dự kiến và xác nhận rằng không có lời gọi dịch vụ phía sau nào xảy ra.

Hãy kiểm tra bảng mối đe dọa: thông tin xác thực cơ sở dữ liệu thời gian chạy bị rò rỉ là rủi ro còn lại
vì riêng thiết lập cơ sở dữ liệu không xác thực được cửa hàng. Một lời gọi công cụ bị từ chối
không nên đi đến kho lưu trữ hoặc nhà cung cấp.

Khi xảy ra sự cố, hạn chế quyền truy cập, bảo toàn bằng chứng đã được loại bỏ thông tin nhạy cảm, thu hồi thông tin xác thực bị ảnh hưởng
và mã tham chiếu/theo quy trình được phê duyệt, xác minh ranh giới giữa các bên thuê,
và tuân theo [chính sách bảo mật](../../SECURITY.md)của kho mã. Không công bố
công khai chi tiết về lỗ hổng chưa được tiết lộ.

## Những điều đã học

Xác thực xác định ai đang gọi; ủy quyền giới hạn các thao tác;
RLS cung cấp một biện pháp kiểm soát bổ sung ở cấp cơ sở dữ liệu.
[Trước: kiến trúc](../01-Architecture/README.md) |
[Tiếp theo: thiết lập môi trường](../03-Setup/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Tuyên bố miễn trừ trách nhiệm**:
Tài liệu này đã được dịch bằng dịch vụ dịch thuật AI [Co-op Translator](https://github.com/Azure/co-op-translator). Mặc dù chúng tôi cố gắng đảm bảo độ chính xác, xin lưu ý rằng bản dịch tự động có thể chứa lỗi hoặc sai sót. Tài liệu gốc bằng ngôn ngữ gốc nên được coi là nguồn tin chính thức. Đối với thông tin quan trọng, nên sử dụng dịch vụ dịch thuật chuyên nghiệp bởi con người. Chúng tôi không chịu trách nhiệm về bất kỳ hiểu lầm hoặc giải thích sai nào phát sinh từ việc sử dụng bản dịch này.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->