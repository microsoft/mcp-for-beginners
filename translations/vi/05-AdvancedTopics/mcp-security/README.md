# Bảo mật một ứng dụng MCP nâng cao

Bài học này hướng đến [đặc tả MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Các ví dụ Python sử dụng **3.13.17** và `mcp` **2.3.0**. Mẫu Java được bảo vệ
sử dụng Java **25.0.5.1+2**, Spring AI **2.1.0**, và MCP Java SDK **2.2.0**.
Xem [các phiên bản Python được ghim](../../../../05-AdvancedTopics/requirements.txt) và
[mẫu OAuth](../mcp-oauth2-demo/README.md) để biết cách thiết lập đầy đủ.

**Giai đoạn 5 · Nâng cao · Ước tính 60–120 phút**, không bao gồm thiết lập, tải xuống
và cấp phát tài nguyên đám mây. Trước tiên, hãy hoàn thành [bảo mật Mô-đun 02](../../02-Security/README.md),
[xác thực đơn giản](../../03-GettingStarted/11-simple-auth/README.md),
và các bài học về [OAuth](../mcp-oauth2-demo/README.md) và
[Entra ID](../mcp-security-entra/README.md) trong Giai đoạn 3.

Một quyết định ủy quyền xác định liệu người gọi đã xác thực có được phép thực hiện
một thao tác hay không. Sự đồng ý ghi nhận quyền được cấp bởi một người; điều đó không thay thế
việc kiểm tra ủy quyền ở phía máy chủ. Giả mạo yêu cầu phía máy chủ (SSRF) xảy ra
khi kẻ tấn công khiến máy chủ truy xuất một đích mạng ngoài dự kiến.
Giả mạo yêu cầu liên trang (CSRF) lừa trình duyệt gửi một
yêu cầu bằng thông tin xác thực hiện có của người dùng.
Yêu cầu nhiều vòng khứ hồi (MRTR) cho phép máy chủ yêu cầu dữ liệu đầu vào trước khi máy khách
thử lại thao tác kèm theo phản hồi.

## Mục tiêu học tập

- Phân biệt xác thực, ủy quyền, sự đồng ý và an toàn mô hình.
- Áp dụng cơ chế khám phá OAuth hiện hành và các yêu cầu về token gắn với tài nguyên.
- Ngăn chặn hành vi đại diện nhầm lẫn, chuyển tiếp token, SSRF và lạm dụng handle.
- Giới hạn việc thực thi công cụ và coi các chỉ dẫn truy xuất được là dữ liệu không đáng tin cậy.
- Lập kế hoạch giám sát vận hành và kiểm soát chuỗi cung ứng mà không phóng đại phạm vi bảo vệ.

## Xác định các ranh giới tin cậy

Một máy chủ MCP chứa các thành phần máy khách giao tiếp với máy chủ. Mô hình có thể
đề xuất một lệnh gọi công cụ, nhưng máy chủ và máy khách vẫn chịu trách nhiệm về chính sách.
Mô tả công cụ, lời nhắc và chú giải đầu ra không phải là cơ chế ủy quyền.
Xác thực người gọi, kiểm tra quyền đối với thao tác, xác thực
các đối số, lấy sự đồng ý cần thiết, rồi mới thực thi.

Với stdio, máy chủ khởi chạy một tiến trình cục bộ và cung cấp thông tin xác thực thông qua
môi trường hoặc cơ chế bí mật của nó. Luồng OAuth qua HTTP không phải là cơ chế
xác thực cho stdio. Tiến trình cục bộ vẫn cần được cách ly hệ thống tệp,
đặc quyền tối thiểu và cấu hình khởi chạy đã được rà soát.

## Danh sách kiểm tra ủy quyền HTTP

Hãy sử dụng
[đặc tả ủy quyền](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)
theo quy chuẩn cùng với
[các phương pháp bảo mật tốt nhất](https://modelcontextprotocol.io/docs/2026-07-28/tutorials/security/security_best_practices).

| Ranh giới | Hành vi triển khai bắt buộc |
| --- | --- |
| Khám phá tài nguyên | siêu dữ liệu RFC 9728 và thử thách 401 công khai |
| Khám phá bên phát hành | Xác thực RFC 8414/siêu dữ liệu bên phát hành OpenID Connect |
| Luồng trình duyệt | PKCE S256, state và URI chuyển hướng đã đăng ký chính xác |
| Định hướng token | RFC 8707 `resource` cho tài nguyên MCP chuẩn tắc |
| Phản hồi ủy quyền | Ràng buộc với bên phát hành dự kiến; xác thực nếu có `iss` |
| Được quảng bá `iss` hỗ trợ | Từ chối nếu thiếu `iss` khi có quảng bá hỗ trợ |
| Xác thực token | Chữ ký, bên phát hành, đối tượng nhận, thời hạn, phạm vi hoặc vai trò |
| Lưu trữ thông tin xác thực | Cách ly thông tin xác thực theo bên phát hành máy chủ ủy quyền |
| Đăng ký máy khách | CIMD hoặc đăng ký trước; DCR đã lỗi thời |

Dùng luồng mã ủy quyền với PKCE S256 cho máy khách tương tác. Gửi
RFC 8707 `resource` trong cả yêu cầu ủy quyền lẫn yêu cầu token. Ghi lại
bên phát hành dự kiến cùng giao dịch PKCE và so sánh mọi phản hồi hiện có
`iss` bằng phép so sánh chuỗi chính xác trước khi đổi mã. Nếu siêu dữ liệu đặt
`authorization_response_iss_parameter_supported: true`, cũng từ chối nếu thiếu
`iss` ở đây. Xác thực token và quyền riêng cho từng thao tác trên mỗi
yêu cầu tài nguyên, không chỉ trong quá trình khám phá.

Ưu tiên Tài liệu siêu dữ liệu ID máy khách (CIMD) nếu được hỗ trợ, hoặc
đăng ký trước. Không dùng lại thông tin xác thực máy khách sau khi bên phát hành thay đổi.

CIMD không khiến siêu dữ liệu HTTPS tùy ý trở nên an toàn. Giới hạn kích thước và thời gian tải xuống,
xác thực chuyển hướng, phân giải rồi xác thực lại địa chỉ đích, và chặn
các đích riêng tư, loopback, link-local và siêu dữ liệu đám mây trừ khi được
một chính sách phát triển cục bộ riêng cho phép rõ ràng. Áp dụng cùng các biện pháp
kiểm soát SSRF cho siêu dữ liệu tài nguyên, siêu dữ liệu bên phát hành và thao tác tìm nạp URL do công cụ thực hiện.

Máy khách công khai không thể giữ bí mật máy khách. Máy khách bảo mật phải bảo vệ
thông tin xác thực của chúng, tốt nhất là thông qua danh tính được quản lý hoặc kho
thông tin xác thực bảo mật. Không dùng khả năng lặp lại một bí mật của mô hình làm cơ chế xác thực.

## Không chuyển tiếp token

Máy chủ MCP phải từ chối các token không được cấp cho đối tượng nhận tài nguyên của chính nó.
Không chấp nhận token dành cho Microsoft Graph hoặc Foundry rồi chuyển tiếp
nguyên trạng. Lấy thông tin xác thực riêng cho hệ thống phía sau thông qua cơ chế được
ủy quyền rõ ràng như trao đổi token, luồng ủy quyền hoặc danh tính khối lượng công việc. Thực thi cả
ủy quyền cho thao tác MCP lẫn ủy quyền của API phía sau.

Khi hoạt động như một proxy OAuth, hãy lấy **sự đồng ý của từng máy khách trước khi** khởi chạy
luồng phía thượng nguồn. Ràng buộc sự đồng ý với người dùng, client ID, phạm vi và URI
chuyển hướng chính xác. Cookie đồng ý hiện có của nhà cung cấp phía thượng nguồn không ủy quyền
cho một máy khách MCP mới đăng ký. Dùng biện pháp bảo vệ CSRF, state chỉ dùng một lần, cookie an toàn
và biện pháp chống nhúng khung cho quy trình đồng ý trên trình duyệt.

## Không trạng thái không có nghĩa là không cần quyền

Trong giao thức lõi hiện tại không có phiên giao thức hay bước bắt tay khởi tạo.
Mỗi yêu cầu đều mang phiên bản và khả năng trong `_meta`; định tuyến HTTP sử dụng
`Mcp-Method` và `Mcp-Name` khi cần. Các trường này là siêu dữ liệu không đáng tin cậy,
không phải danh tính. Không bao giờ ủy quyền dựa trên tên máy khách, ID kết nối hoặc một
phiên được ghi nhớ.

Ví dụ [ngữ cảnh](../../../../05-AdvancedTopics/samples/advanced_server.py) minh họa các handle do máy chủ tạo một cách rõ ràng
có thời hạn hết hiệu lực, khả năng thu hồi và kiểm tra chủ sở hữu. Ràng buộc với người dùng hệ điều hành
chỉ dành cho stdio cục bộ. Máy chủ từ xa phải ràng buộc handle với
danh tính đã được xác thực và ủy quyền lại mỗi lần sử dụng thông qua một kho dữ liệu dùng chung. Khả năng chống
đoán không tự nó là cơ chế ủy quyền.

MRTR `requestState` nằm trong quyền kiểm soát của kẻ tấn công khi được máy khách trả về.
Bảo vệ trạng thái ảnh hưởng đến logic nghiệp vụ bằng cách ràng buộc tính toàn vẹn, danh tính, thao tác,
tham số và thời hạn. Bổ sung cơ chế thực thi chỉ dùng một lần ở phía máy chủ cho
các hành động chỉ được thực hiện một lần. Không diễn giải việc yêu cầu điền biểu mẫu như một phương án thay thế cho
xác thực hoặc phê duyệt tác động phụ.

## Biện pháp kiểm soát giao vận cục bộ

Máy chủ mô phỏng [HTTP](../../../../05-AdvancedTopics/samples/http_server.py) lắng nghe tại `127.0.0.1`
và bật danh sách cho phép Host và Origin rõ ràng. Máy chủ chỉ cung cấp các phép tính số học
và **không phải** là điểm cuối sản xuất an toàn. Kiểm tra loopback và Origin
giảm thiểu DNS rebinding; chúng không thay thế xác thực.

Dùng [lời chào OAuth](../mcp-oauth2-demo/README.md) cho luồng máy-cáy-máy cục bộ được bảo vệ này
. Các bài kiểm tra của nó thực hiện cấp token thực, từ chối tài nguyên sai, kiểm tra bên phát hành và đối tượng nhận, cùng các lệnh gọi công cụ SDK chính thức.
Đây không phải là máy chủ ủy quyền sản xuất hay triển khai đăng nhập trình duyệt.
Đây không phải là máy chủ ủy quyền sản xuất hay triển khai đăng nhập trình duyệt.

## An toàn mô hình và công cụ

Coi các đoạn trích tìm kiếm, tài liệu, đầu ra công cụ và đối số của tác tử là
dữ liệu không đáng tin cậy. Tách biệt chỉ dẫn, giữ nguyên nguồn gốc, cho phép danh sách
công cụ và đích đến, đồng thời yêu cầu phê duyệt rõ ràng đối với các hành động nhạy cảm.
Giới hạn kích thước đầu vào, kích thước đầu ra, mức đồng thời, thời gian thực thi và chi phí nhà cung cấp.
Dùng cách ly/tiến trình và container cho các khối lượng công việc có thể thực thi; không cung cấp
shell không hạn chế hoặc công cụ ghi tệp làm ví dụ cho người mới bắt đầu.

Microsoft Prompt Shields và Azure AI Content Safety có thể bổ sung các tín hiệu
phát hiện; chúng không phải là bằng chứng có thể chống lại việc chèn lời nhắc hay tạo thành một
ranh giới ủy quyền. Kiểm thử kết quả dương tính giả, âm tính giả, sự cố ngừng hoạt động và yêu cầu lưu giữ dữ liệu
trước khi bật chúng. Ở đây không khẳng định có tích hợp Content Safety trực tiếp.
Ở đây không khẳng định có tích hợp Content Safety trực tiếp.

## Giám sát và chuỗi cung ứng

Ghi nhật ký stdio vào stderr và dùng OpenTelemetry hoặc quy trình đo từ xa đã được phê duyệt
cho các bản triển khai. Che thông tin token, khóa API trong chuỗi truy vấn, nội dung cá nhân
và ngoại lệ thô từ nhà cung cấp. Ghi lại tên thao tác, mã trạng thái an toàn,
thời lượng, mã tương quan và quyết định chính sách. Hạn chế
quyền truy cập đo từ xa và chủ động đặt thời hạn lưu giữ.

Ghim phiên bản phụ thuộc, rà soát các bản phát hành thượng nguồn, chạy quét phụ thuộc gốc
và giữ các tệp khóa đã kiểm thử khi hệ sinh thái có sử dụng chúng. Một bài kiểm thử đơn vị đạt
không chứng minh được phạm vi bao phủ của một lần quét phụ thuộc. Rà soát các phát hiện bảo mật được báo cáo
thông qua quy trình bảo mật riêng tư của kho lưu trữ.

## Thực hành và bằng chứng

Từ `05-AdvancedTopics`, hãy chạy:

```powershell
python -m pytest tests -q
```

Kiểm tra các bài kiểm thử tập trung cho trường hợp sai chủ sở hữu/handle hết hạn, Host và
Origin không hợp lệ, lỗi phiên bản giao thức, lỗi nhà cung cấp và phê duyệt Foundry rõ ràng.
Chạy các bài kiểm thử riêng của mẫu Java từ thư mục của mẫu theo tài liệu hướng dẫn.
Đây là các bước kiểm tra hành vi, không phải kiểm thử xâm nhập hay chứng nhận bảo mật.
Các bước kiểm tra này không thực hiện lệnh gọi trực tiếp tới Entra, OAuth bên ngoài, triển khai Azure hoặc
dịch vụ bảo mật; những việc đó cần tài nguyên và thông tin xác thực đã được cấu hình.

## Kiểm tra và ôn lại

Token OAuth dành cho một API khác có đủ để gọi tài nguyên MCP này không? Không.
Xác thực đối tượng nhận mà token hướng đến và quyền cho từng thao tác.
Siêu dữ liệu khám phá và handle do máy khách cung cấp không phải bằng chứng về danh tính.

## Tiếp theo

**Trước:** [mở rộng quy mô](../mcp-scaling/README.md) ·
**Tiếp:** [tìm kiếm web](../web-search-mcp/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Tuyên bố miễn trừ trách nhiệm**:
Tài liệu này đã được dịch bằng dịch vụ dịch thuật AI [Co-op Translator](https://github.com/Azure/co-op-translator). Mặc dù chúng tôi cố gắng đảm bảo độ chính xác, xin lưu ý rằng bản dịch tự động có thể chứa lỗi hoặc sai sót. Tài liệu gốc bằng ngôn ngữ gốc nên được coi là nguồn tin chính thức. Đối với thông tin quan trọng, nên sử dụng dịch vụ dịch thuật chuyên nghiệp bởi con người. Chúng tôi không chịu trách nhiệm về bất kỳ hiểu lầm hoặc giải thích sai nào phát sinh từ việc sử dụng bản dịch này.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->