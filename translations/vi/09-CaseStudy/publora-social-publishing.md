# Nghiên cứu trường hợp: Đăng bài lên mạng xã hội từ một Agent với máy chủ MCP từ xa

> **Lời từ chối trách nhiệm:** Có nhiều dịch vụ và dự án mã nguồn mở có thể đăng bài lên mạng xã hội, và một nhóm cũng có thể tích hợp trực tiếp API của từng mạng xã hội. Kịch bản dưới đây được cung cấp như một ví dụ cụ thể về cách một **máy chủ MCP từ xa có khả năng ghi** có thể được thiết kế và sử dụng. Publora là một dịch vụ thương mại có gói miễn phí; các mô hình được mô tả ở đây áp dụng cho bất kỳ máy chủ MCP nào thực hiện các hành động không thể đảo ngược thay mặt người dùng.

## Tổng quan

Bài học này hướng đến [Đặc tả MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Cấp độ:** Trung cấp. **Thời gian:** 20–40 phút, không bao gồm thời gian thiết lập tài khoản.
Hoàn thành [bài tập về tài liệu](./docs-mcp/README.md) và xem xét
[bảo mật](../02-Security/README.md). Đây là bài tập trên giấy; bài tập này
không yêu cầu tài khoản Publora hoặc quyền truy cập vào mạng xã hội.

Một *có khả năng ghi* công cụ sẽ thay đổi dữ liệu hoặc thực hiện hành động bên ngoài. Bản nháp là
không giống với một cổng phê duyệt được thực thi. *Tính lũy đẳng* có nghĩa là việc lặp lại
cùng một yêu cầu chỉ tạo ra hiệu quả mong muốn một lần theo một hợp đồng được ghi rõ.
OAuth là cách để người dùng cấp cho ứng dụng quyền truy cập giới hạn mà không cần
chia sẻ mật khẩu. PKCE (Proof Key for Code Exchange) giúp bảo vệ mã ủy quyền OAuth
khỏi bị chặn bắt.

## Mục tiêu học tập

- Phân biệt bản nháp với ranh giới phê duyệt được máy chủ thực thi.
- Xác định hành vi an toàn khi không chắc chắn về kết quả của yêu cầu xuất bản.

Các khả năng sản phẩm dưới đây được quy cho
[README của nhà cung cấp tại bản sửa đổi baa17aa7](https://github.com/publora/mcp-server/blob/baa17aa7e3ad103abb08973022b6cef752cd84a6/README.md).
Ảnh chụp nhanh mã nguồn và dịch vụ được lưu trữ khác nhau. Giao thức, hoạt động xuất bản của dịch vụ được lưu trữ,
hành vi thử lại và kiểm thử chưa được xác minh ở đây; cả hai
phiên bản đều chưa được xác nhận ở đây là bản triển khai MCP 2026-07-28.

Một tác nhân có thể soạn bài đăng cho nhiều mạng, mỗi mạng có API riêng và
quy tắc về nội dung đa phương tiện. Công cụ xuất bản có thể thực hiện bước tiếp theo, nhưng một lệnh gọi nhầm
có thể khiến nội dung được công khai. Trường hợp này tập trung vào các biện pháp bảo vệ cho thao tác ghi đó.

## Kịch bản

Một nhóm nhỏ mảng quan hệ nhà phát triển soạn thảo bài đăng bên trong một agent (Claude, VS Code, Cursor — client không quan trọng). Họ muốn agent:

- xem tài khoản mạng xã hội nào mà nhóm đã kết nối,
- soạn bài đăng và giữ dưới dạng bản nháp để người dùng phê duyệt,
- đính kèm một hình ảnh,
- lên lịch đăng cho một số mạng xã hội vào thời gian đã chọn,
- và sau đó báo cáo hiệu suất.

Quan trọng là họ muốn agent *không thể* đăng bài một cách vô tình trong khi họ vẫn đang thử nghiệm.

## Công cụ sử dụng

- [Máy chủ MCP Publora](https://github.com/publora/mcp-server) — nhà cung cấp mô tả
  một dịch vụ Streamable HTTP được lưu trữ với các công cụ xuất bản, lên lịch,
  đa phương tiện và tài khoản. README hiện tại của họ cho biết số liệu phân tích LinkedIn
  có sẵn thông qua REST API của họ, **không** phải thông qua MCP được lưu trữ. Các mục trong registry và
  tên công cụ không phải là bằng chứng về sự tuân thủ giao thức hoặc mức độ an toàn trong việc cấp quyền.

## Quy trình làm việc mang tính khái niệm

Chuỗi dưới đây mô tả một quy trình làm việc dự kiến, chứ không phải một lần thực thi trên dịch vụ lưu trữ đã được xác minh
Hãy kiểm tra các lược đồ công cụ và quyền hiện tại trước khi dựa vào
bất kỳ thao tác nào. Trong bài học này, đừng kết nối tài khoản hoặc đăng bài.

1. **Kết nối máy chủ.** Nhà cung cấp mô tả quy trình đăng nhập qua trình duyệt cho các
   ứng dụng OAuth được hỗ trợ và khóa API cho các môi trường khác. Việc chạy không giao diện không
   tự thân đồng nghĩa với việc OAuth không được hỗ trợ. Hãy xác minh khả năng thực tế của ứng dụng và
   máy chủ; không đưa thông tin xác thực vào cấu hình đã commit.
2. **Liệt kê kết nối.** Tác tử gọi `list_connections` và nhận danh sách các tài khoản đã kết nối cùng mã định danh của chúng.
3. **Tạo bản nháp.** Tác tử gọi `create_post` *mà không có* thời gian được lên lịch. Bài đăng được lưu dưới dạng bản nháp — không có gì được đăng.
4. **Đính kèm phương tiện.** URL hình ảnh công khai được truyền trong cùng lệnh gọi; máy chủ tải xuống và xác thực chúng.
5. **Lên lịch.** Sau khi có người phê duyệt, `update_post` đặt trạng thái thành đã lên lịch với thời gian ISO 8601.
6. **Đo lường.** Tìm các công cụ thống kê hiện có cho mạng xã hội của bạn.
   Nhà cung cấp có tài liệu về `post_stats` cho các tài khoản Mastodon và Bluesky được hỗ trợ;
   hãy dùng tài liệu API REST của dịch vụ đó để phân tích LinkedIn thay vì cho rằng
   công cụ cũ hơn `linkedin_post_stats` vẫn còn tồn tại trên dịch vụ được lưu trữ.

## Ví dụ Prompt

```text
Which social accounts do I have connected?
Draft a post announcing our new changelog page, attach the screenshot at
https://example.com/changelog.png, and keep it as a draft — do not publish it.
Once I approve, schedule it to LinkedIn and Bluesky for tomorrow at 09:00 UTC.
```

## Sơ đồ Mermaid

```mermaid
flowchart TD
    A[User prompt in an MCP client] --> B[Client authenticates with the server]
    B --> C[list_connections]
    C --> D{Target networks connected?}
    D -- No --> E[Agent reports which ones are missing]
    D -- Yes --> F[create_post without scheduledTime -> draft]
    F --> G[Human reviews the draft]
    G -- Approved --> H[update_post: status=scheduled]
    G -- Rejected --> I[Stop without scheduling]
    H --> J[Server publishes at the scheduled time]
    J --> K[Use supported statistics tool or documented REST API]
```

## Triển khai kỹ thuật

Các bài học dưới đây là những yêu cầu thiết kế cần được đánh giá trong một
tích hợp có khả năng ghi, chứ không phải khẳng định rằng hành vi của nhà cung cấp chưa được thực thi đã được xác minh.

### Khám phá mở, thực thi có xác thực

Một bản triển khai có thể công khai các lược đồ công cụ nhưng yêu cầu xác thực
để thực thi, hoặc có thể bảo vệ cả hai. Đừng cho rằng Publora cho phép
ẩn danh `tools/list`: bản chụp mã nguồn đã công bố kiểm tra khóa API trước khi xử lý
các yêu cầu MCP
([mã nguồn](https://github.com/publora/mcp-server/blob/baa17aa7e3ad103abb08973022b6cef752cd84a6/src/index.js#L411-L434)).

Đối với một triển khai giao thức hiện hành, hãy sử dụng siêu dữ liệu theo từng yêu cầu và
`server/discover`, chứ không phải một `initialize` quá trình bắt tay. Đối với các thao tác được bảo vệ bằng OAuth,
hãy tuân thủ đặc tả hiện hành về `401` thử thách, siêu dữ liệu tài nguyên được bảo vệ,
và các yêu cầu khám phá máy chủ ủy quyền. Khám phá mở là một lựa chọn triển khai
chứ không phải là quyền gọi một công cụ.

### Đăng ký: đăng ký client động và những gì thay thế nó

Nhà cung cấp có tài liệu về đăng nhập OAuth trên trình duyệt, nhưng siêu dữ liệu được lưu trữ, PKCE,
hành vi của refresh token và các cơ chế đăng ký chưa được xác minh ở đây.
Hãy kiểm tra siêu dữ liệu thực tế của tài nguyên được bảo vệ và máy chủ ủy quyền
liên quan trước khi chọn quy trình đăng ký.

Đăng ký động ứng dụng khách (DCR) cho phép ứng dụng khách đăng ký với một máy chủ để
ủy quyền. Trong MCP 2026-07-28, hãy xem đây là hành vi tương thích đã lỗi thời.
Phương án thay thế được khuyến nghị là Tài liệu siêu dữ liệu ID ứng dụng khách (CIMD): ứng dụng khách
lưu trữ siêu dữ liệu của mình tại một URL HTTPS được dùng làm `client_id`. Việc đăng ký trước
cũng được hỗ trợ. Ứng dụng khách xác thực bên phát hành trong phản hồi ủy quyền, sử dụng PKCE,
và yêu cầu mã thông báo cho tài nguyên dự định sử dụng. Hãy kiểm tra máy chủ thực tế trước khi
cho rằng máy chủ đó hỗ trợ CIMD.

### Chú thích công cụ không phải để trang trí

Đối với phần triển khai của bạn, hãy đặt cho các công cụ tiêu đề hữu ích và gợi ý phù hợp:
`readOnlyHint`, `destructiveHint`, `idempotentHint`, và `openWorldHint`.

Các ứng dụng khách có thể sử dụng những gợi ý này khi hiển thị các lựa chọn xác nhận. Đó là
những gợi ý không đáng tin cậy, không phải cơ chế thực thi ủy quyền hoặc phê duyệt; máy chủ phải thực thi
các quy tắc riêng của mình. Hãy kiểm tra các yêu cầu rà soát hiện hành của từng thư mục connector
thay vì cho rằng có một chính sách chung cho mọi trường hợp.

### Đặt định danh không thể bịa đặt

Sao chép mã định danh nền tảng từ `list_connections` thay vì đoán chúng.
Trên máy chủ của bạn, hãy xác thực các mã định danh đó và quyền sở hữu chúng trước khi chỉnh sửa
hoặc đăng bài viết. Chưa xác minh hành vi từ chối ở phía nhà cung cấp tại đây.

Từ chối các mã định danh không xác định hoặc không được phép thay vì hành động dựa trên giá trị phỏng đoán.

### Lỗi trước khi đăng bài, với thông báo có thể xử lý

Một số mạng xã hội yêu cầu nội dung đa phương tiện. Xác thực các yêu cầu riêng của từng nền tảng trước
khi lên lịch và trả về lỗi nêu rõ yêu cầu còn thiếu.

Ví dụ, “Instagram yêu cầu nội dung đa phương tiện — hãy đính kèm hình ảnh hoặc video” hữu ích hơn
so với một `400` lỗi chung chung.

### Làm cho việc thử lại an toàn

Đừng cho rằng `create_post` hoặc `update_post` chấp nhận hoặc thực thi một
khóa idempotency: hành vi của chúng trên môi trường được lưu trữ chưa được xác minh. Hãy tìm hiểu
các lược đồ hiện tại và đọc hợp đồng về việc thử lại của nhà cung cấp. Nếu hết thời gian chờ khiến kết quả đăng bài
không chắc chắn, hãy kiểm tra bài đăng hiện có trước khi thử lại thay vì tạo
một bài đăng khác.

Đối với máy chủ bạn kiểm soát, hãy chấp nhận khóa idempotency, gắn khóa đó với người gọi và
yêu cầu, từ chối việc tái sử dụng có xung đột và phát lại kết quả đã ghi nhận cho các lần thử lại giống hệt
nhau. Kiểm thử các yêu cầu trùng lặp và đồng thời với một nhà cung cấp dịch vụ xuất bản được đưa vào
trước khi dựa vào đảm bảo đó.

### Cung cấp cách để thử mà không đăng gì

Khi kiểm thử chức năng ghi của, hãy sử dụng môi trường sandbox được nhà cung cấp tài liệu hóa hoặc một publisher được tiêm vào
các đường dẫn. Một chuỗi đích tự đặt không phải là ranh giới an toàn; đừng cho rằng nó
ngăn việc xuất bản.

Đối với máy chủ do bạn kiểm soát, hãy tách biệt thông tin xác thực và đích đến dùng cho kiểm thử khỏi
môi trường sản xuất, kiểm thử việc phê duyệt và xử lý yêu cầu trùng lặp, đồng thời xác nhận rằng
bên phát hành không nhận được yêu cầu nào từ tài khoản thực. Đừng chạy các phép thử thăm dò có khả năng thay đổi dữ liệu chỉ
để tìm hiểu xem có tồn tại một thao tác no-op không được tài liệu hóa hay không.

## Thực hành và kiểm tra

Dựa trên kịch bản ở trên, hãy viết một đề xuất gồm ba bước: hiển thị bản nháp và
đích đến cho con người, ghi nhận phê duyệt, rồi lên lịch nội dung đã được phê duyệt.
Giờ giả sử lệnh gọi lên lịch bị hết thời gian chờ. Đừng mù quáng gửi yêu cầu ghi lần thứ hai:
trước tiên hãy kiểm tra bài đăng hiện có và quy định thử lại của nhà cung cấp. Một lời nhắc
tự nó không đảm bảo việc phê duyệt; một lớp chính sách hoặc thông tin xác thực riêng phải
thực thi điều đó.

Nếu yêu cầu khám phá chỉ đọc thất bại, hãy kiểm tra thông tin xác thực của nhà cung cấp và
tài liệu về giao thức. Đừng thăm dò quyền bằng cách đăng bài lên một
tài khoản thật. Nếu không có môi trường sandbox được tài liệu hóa, hãy thực hiện bài tập này trên giấy.

## Tóm tắt

- Bước xuất bản đã chuyển từ trình duyệt sang chính cuộc trò chuyện nơi nội dung được soạn, và thói quen ưu tiên bản nháp giúp con người luôn tham gia vào quy trình. Cần nói chính xác đó là gì: bản nháp là một quy ước, không phải ranh giới. Cùng một thông tin xác thực có thể lên lịch hoặc xuất bản, vì vậy bất kỳ ai cần một cổng phê duyệt thực sự đều phải thực thi điều đó bên ngoài giao diện công cụ — bằng thông tin xác thực riêng biệt hoặc một lớp chính sách đặt trước máy chủ.
- Các khác biệt giữa từng mạng — yêu cầu về phương tiện, cách đăng chuỗi bài, tùy chọn trả lời — được xử lý một lần ở máy chủ thay vì trong từng tác nhân giao tiếp với máy chủ.
- Nhà cung cấp tài liệu hóa nhiều tích hợp máy khách. Việc một
  tích hợp cụ thể có hỗ trợ tính năng khám phá theo giao thức hiện hành hoặc CIMD hay không cần được kiểm tra
  riêng; cả hai đều chưa được xác minh ở đây.

## Tài liệu tham khảo

- [Máy chủ MCP Publora (mã nguồn)](https://github.com/publora/mcp-server)
- [Tài liệu về API và MCP của Publora](https://docs.publora.com)
- [Mục đăng ký MCP: `com.publora/mcp-server`](https://registry.modelcontextprotocol.io/v0/servers?search=com.publora/mcp-server)
- [Đặc tả MCP — Ủy quyền](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)
- [Đặc tả MCP — Công cụ và chú thích](https://modelcontextprotocol.io/specification/2026-07-28/server/tools)

## Tiếp theo

- Trường hợp tùy chọn trước đó: [Quản lý API](./apimsample.md)
- Quay lại: [Tổng quan nghiên cứu tình huống](./README.md)
- Sau các trường hợp: [Chủ đề nâng cao](../05-AdvancedTopics/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Tuyên bố miễn trừ trách nhiệm**:
Tài liệu này đã được dịch bằng dịch vụ dịch thuật AI [Co-op Translator](https://github.com/Azure/co-op-translator). Mặc dù chúng tôi cố gắng đảm bảo độ chính xác, xin lưu ý rằng bản dịch tự động có thể chứa lỗi hoặc sai sót. Tài liệu gốc bằng ngôn ngữ gốc nên được coi là nguồn tin chính thức. Đối với thông tin quan trọng, nên sử dụng dịch vụ dịch thuật chuyên nghiệp bởi con người. Chúng tôi không chịu trách nhiệm về bất kỳ hiểu lầm hoặc giải thích sai nào phát sinh từ việc sử dụng bản dịch này.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->