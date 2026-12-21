# Microsoft Entra ID và ủy quyền MCP

Bài học này nhắm đến [đặc tả MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Các bài tập Python cục bộ sử dụng Python **3.13.17**, `mcp` **2.3.0**, và
`azure-identity` **1.27.0**. được bảo vệ
[ví dụ Java](../mcp-oauth2-demo/README.md) sử dụng Java **25.0.5.1+2**,
Spring AI **2.1.0**, và MCP Java SDK **2.2.0**.

**Giai đoạn 3 · Trung cấp · Thời lượng ước tính 60–120 phút**, không tính thời gian thiết lập,
tải xuống và cấp phát tài nguyên đám mây. Trước tiên, hãy hoàn thành [bảo mật Mô-đun 02](../../02-Security/README.md),
[xác thực đơn giản](../../03-GettingStarted/11-simple-auth/README.md),
và [bài học OAuth cục bộ](../mcp-oauth2-demo/README.md).

Microsoft Entra ID là một nhà cung cấp danh tính. Dịch vụ này cấp các mã thông báo mà một máy chủ MCP được cấu hình riêng biệt có thể
xác thực; chỉ đăng ký ứng dụng thì không
bảo vệ một điểm cuối.

Luồng bên dưới sử dụng các thuật ngữ sau:

| Thuật ngữ | Ý nghĩa |
| --- | --- |
| Bên phát hành | Máy chủ ủy quyền đã phát hành mã thông báo |
| Đối tượng nhận | Tài nguyên mà mã thông báo được dành cho |
| Phạm vi hoặc vai trò | Quyền được yêu cầu hoặc cấp cho một thao tác |
| JWT | Mã thông báo web JSON chứa các xác nhận đã ký như bên phát hành và đối tượng nhận |
| OIDC | OpenID Connect, một lớp danh tính được xây dựng trên OAuth |
| SSRF | Giả mạo yêu cầu phía máy chủ, trong đó máy chủ bị dụ truy xuất đến một đích không mong muốn |
| PKCE | Proof Key for Code Exchange, cơ chế ràng buộc mã ủy quyền với ứng dụng khách đã yêu cầu mã đó |
| CIMD | Tài liệu siêu dữ liệu ID ứng dụng khách, một cách để công bố thông tin đăng ký ứng dụng khách |
| DCR | Đăng ký ứng dụng khách động, một cơ chế đăng ký đã bị ngừng dùng trong đặc tả MCP hiện hành |

## Mục tiêu học tập

- Phân biệt ứng dụng khách OAuth công khai và bí mật với máy chủ MCP.
- Lập kế hoạch đăng ký Entra cho một tài nguyên MCP từ xa.
- Xác thực đối tượng nhận, bên phát hành, phạm vi và vai trò ứng dụng trên từng thao tác.
- Tách biệt việc ủy quyền MCP khỏi thông tin xác thực Foundry ở hệ thống phía sau.
- Kiểm thử ranh giới ủy quyền cục bộ trước khi triển khai phụ thuộc vào thông tin xác thực.

## Vai trò và luồng

Máy chủ MCP là một tài nguyên được bảo vệ. Ứng dụng khách MCP lấy mã thông báo truy cập
cho tài nguyên đó. Entra ID là nhà cung cấp danh tính và ủy quyền bên ngoài;
mô hình không phải là bất kỳ thành phần nào trong số này.

Ứng dụng máy tính hoặc trình duyệt thường là một **ứng dụng khách công khai**, bất kể
máy chủ MCP là cục bộ hay từ xa. Ứng dụng này không thể lưu trữ an toàn bí mật ứng dụng khách.
Một dịch vụ nền có thông tin xác thực được bảo vệ là một **ứng dụng khách bí mật**. Vị trí của máy chủ
tự nó không quyết định loại ứng dụng khách.

Đối với ứng dụng khách HTTP tương tác:

1. Đọc thử thách 401 của máy chủ và Siêu dữ liệu tài nguyên được bảo vệ RFC 9728.
2. Khám phá máy chủ ủy quyền được chọn thông qua siêu dữ liệu OAuth/OIDC đã được xác thực.
3. Sử dụng ứng dụng khách đã đăng ký trước hoặc CIMD nếu nhà cung cấp hỗ trợ.
4. Yêu cầu mã ủy quyền cùng PKCE S256, có bảo vệ state và
   RFC 8707 `resource` làm chỉ báo cho tài nguyên MCP này.
5. Trước khi đổi mã, hãy so sánh phản hồi ủy quyền nếu có
   `iss` một cách chính xác với bên phát hành đã ghi nhận. Nếu siêu dữ liệu công bố hỗ trợ bên phát hành, hãy từ chối nếu thiếu
   hỗ trợ đó `iss` cũng vậy.
6. Đưa cùng chỉ báo tài nguyên vào yêu cầu mã thông báo.
7. Gửi mã thông báo truy cập ràng buộc với đối tượng nhận trong mọi yêu cầu HTTP MCP.

Không chuẩn hóa bên phát hành trong phản hồi ủy quyền trước khi so sánh.
Lưu thông tin xác thực gắn với máy chủ ủy quyền đã cấp chúng, không chỉ với
tên hiển thị của máy chủ. DCR đã bị ngừng dùng; nếu duy trì để tương thích,
hãy sử dụng đúng `application_type` cơ chế đăng ký được ràng buộc với bên phát hành.

Việc đăng ký ứng dụng Entra và các tham số mã thông báo được hỗ trợ tùy thuộc vào
tenant và luồng đã chọn. Hãy xác thực tích hợp dựa trên hướng dẫn hiện hành của
Entra và MCP; đừng khẳng định tuân thủ giao thức chỉ vì một mã thông báo bearer OAuth
chung hoạt động được.

## Chủ động cấu hình tài nguyên từ xa

Đăng ký ứng dụng tài nguyên và công bố các quyền được ủy quyền có phạm vi hẹp
cùng/hoặc vai trò ứng dụng. Đăng ký riêng ứng dụng khách với loại
công khai/hoặc bí mật phù hợp và URI chuyển hướng chính xác. Sử dụng
bên phát hành đáng tin cậy dành riêng cho tenant, trừ khi bạn đã triển khai và
kiểm thử rõ ràng chính sách tin cậy đa tenant.

Máy chủ tài nguyên phải xác thực chữ ký JWT bằng các khóa đáng tin cậy của bên phát hành,
bên phát hành, đối tượng nhận dự kiến, các xác nhận thời gian và phạm vi hoặc vai trò
cần thiết cho từng công cụ. Chấp nhận mọi mã thông báo từ một tenant quen thuộc là
không đủ. Lưu bộ nhớ đệm khóa an toàn và hỗ trợ xoay vòng; không tắt việc xác thực chữ ký
hoặc thời hạn hiệu lực khi không truy xuất được siêu dữ liệu.

Công bố siêu dữ liệu tài nguyên được bảo vệ chính xác và một thử thách hữu ích thông qua
ứng dụng MCP hoặc cổng kết nối của bạn. Chỉ đăng ký ứng dụng Entra thôi thì không
công bố siêu dữ liệu RFC 9728 cho điểm cuối MCP của bạn.

## Kiểm soát giao thức truyền tải và ứng dụng

Cung cấp các điểm cuối từ xa qua HTTPS. Với HTTP cục bộ, hãy liên kết với `127.0.0.1` và
xác thực Host và Origin dựa trên danh sách cho phép rõ ràng để giảm thiểu việc
tái liên kết DNS. Xem việc tìm nạp siêu dữ liệu OAuth/hoặc CIMD là ranh giới SSRF, bao gồm cả việc kiểm tra
chuyển hướng và phân giải lại DNS.

Không chuyển tiếp mã thông báo Foundry hoặc Graph nhận được cho MCP, cũng không chuyển tiếp nguyên trạng mã thông báo MCP
đến tài nguyên phía sau. Hãy lấy thông tin xác thực riêng đã được ủy quyền cho hệ thống phía sau.
Nếu hoạt động như một proxy OAuth, hãy thực thi sự đồng thuận của người dùng theo từng ứng dụng khách
trước luồng phía thượng nguồn; cookie đồng thuận phía thượng nguồn hiện có là chưa đủ.

MCP là phi trạng thái: siêu dữ liệu ứng dụng khách không phải là danh tính. Khi ứng dụng lưu
trạng thái giữa các yêu cầu, hãy ràng buộc quyền truy cập với bên gọi đã được xác thực và kiểm tra lại
việc ủy quyền mỗi lần sử dụng. Danh sách kiểm tra bảo mật [của Giai đoạn 5](../mcp-security/README.md)
tìm hiểu chi tiết hơn về các handle và yêu cầu qua nhiều lượt.

## Thực hành ranh giới ủy quyền

Sử dụng [lời chào MCP được bảo vệ bằng OAuth](../mcp-oauth2-demo/README.md) để tìm hiểu về siêu dữ liệu,
mã thông báo ràng buộc với tài nguyên, bên phát hành/việc thực thi đối tượng nhận và các lệnh gọi công cụ hiện đại.
Máy chủ ủy quyền chạy trong cùng tiến trình là một cấu phần giả lập cục bộ giữa các máy,
**không phải Entra ID**, và không triển khai PKCE trên trình duyệt hoặc CIMD.

Cầu nối [Foundry](../../../../05-AdvancedTopics/mcp-foundry-agent-integration/foundry_bridge.py)
sử dụng `DefaultAzureCredential` cho kết nối đám mây riêng biệt và một
ứng dụng khách MCP hiện đại chính thức cho tiến trình con cục bộ. Các bài kiểm thử giả lập Foundry
và kiểm tra các ranh giới phê duyệt và dọn dẹp mà không cần thông tin xác thực.

Bài tập cục bộ không bao gồm đăng nhập Entra thực tế, sự đồng thuận của tenant, việc khám phá
máy chủ ủy quyền bên ngoài hoặc triển khai Azure. Những việc này đòi hỏi phải có
tenant và tài nguyên được cấu hình. Hãy hoàn tất các bài kiểm thử đó trước khi mô tả một
bản triển khai là được bảo mật bằng Entra ID.

## Bài tập

Ghi lại bên phát hành dự kiến, URI tài nguyên MCP,/đối tượng nhận, phạm vi được ủy quyền hoặc
vai trò ứng dụng, URI chuyển hướng và loại ứng dụng khách. Kiểm thử trường hợp sai bên phát hành, sai
đối tượng nhận, mã thông báo hết hạn, thiếu phạm vi, siêu dữ liệu thay đổi và bị từ chối đồng thuận.
Không bao giờ dán mã thông báo thật vào mã nguồn, notebook, dữ liệu kiểm thử hoặc nội dung issue.

Để kiểm tra cục bộ, hãy xem lại `mvn clean verify` lệnh
của ví dụ OAuth. Các bài kiểm thử phải kết thúc bằng `BUILD SUCCESS` và minh họa việc ủy quyền
ràng buộc với tài nguyên mà không cần tenant Entra. Nếu kiểm tra cục bộ thất bại, hãy xem lỗi Maven
và các bước khắc phục sự cố trong bài học OAuth trước khi tiếp tục.

## Kiểm tra mức độ hiểu bài

Mã thông báo hợp lệ từ tenant của bạn có tự động cho phép sử dụng mọi công cụ MCP không?
Không. Máy chủ cũng phải xác thực đối tượng nhận dự kiến và kiểm tra các phạm vi
hoặc vai trò cần thiết cho từng thao tác. Bài tập cục bộ không xác minh một
bản triển khai Entra thực tế.

## Tài liệu tham khảo

- [Ủy quyền MCP](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)
- [Các biện pháp bảo mật tốt nhất cho MCP](https://modelcontextprotocol.io/docs/2026-07-28/tutorials/security/security_best_practices)
- [Nền tảng định danh Microsoft](https://learn.microsoft.com/entra/identity-platform/)
- [Xác thực Entra của Foundry](https://learn.microsoft.com/azure/foundry/foundry-models/how-to/configure-entra-id)

## Tiếp theo là gì

**Trước:** [OAuth](../mcp-oauth2-demo/README.md) ·
**Tiếp theo:** [kiểm thử các triển khai MCP](../../03-GettingStarted/08-testing/README.md),
rồi đến triển khai.
Xem lại [tích hợp tác tử Foundry](../mcp-foundry-agent-integration/README.md)
trong Giai đoạn 5.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Tuyên bố miễn trừ trách nhiệm**:
Tài liệu này đã được dịch bằng dịch vụ dịch thuật AI [Co-op Translator](https://github.com/Azure/co-op-translator). Mặc dù chúng tôi cố gắng đảm bảo độ chính xác, xin lưu ý rằng bản dịch tự động có thể chứa lỗi hoặc sai sót. Tài liệu gốc bằng ngôn ngữ gốc nên được coi là nguồn tin chính thức. Đối với thông tin quan trọng, nên sử dụng dịch vụ dịch thuật chuyên nghiệp bởi con người. Chúng tôi không chịu trách nhiệm về bất kỳ hiểu lầm hoặc giải thích sai nào phát sinh từ việc sử dụng bản dịch này.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->