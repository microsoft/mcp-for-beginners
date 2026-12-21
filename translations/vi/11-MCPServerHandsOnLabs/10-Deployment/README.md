# Chiến lược triển khai

Bài học này hướng đến [đặc tả MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Sử dụng CPython **3.13.17**, **mcp 2.3.0**, và Inspector tùy chọn **2.18.0**.
Giai đoạn này đóng gói [ứng dụng cục bộ dùng chung](../solution/README.md)rồi
xác định một bài tập nghiệm thu triển khai từ xa riêng.
Dành 45–90 phút, không tính thời gian thiết lập và cấp phát. Hãy đọc
[kiểm thử](../08-Testing/README.md) trước. Để dựng image tùy chọn cần có
Docker; để truy cập cơ sở dữ liệu thực cần lab 04. Triển khai từ xa là một bài tập
thiết kế cần triển khai bổ sung và tài nguyên Azure được phê duyệt.

## Mục tiêu học tập

- Đóng gói máy chủ bằng bản dựng container nhiều giai đoạn.
- Lập kế hoạch triển khai Azure Container Apps với mạng an toàn.
- Cấu hình tính sẵn sàng và khả năng phục hồi của PostgreSQL.
- Thiết kế pipeline triển khai và các cổng kiểm soát khi thăng cấp.
- Mở rộng quy mô dựa trên giới hạn tài nguyên đã đo lường.
- Giám sát quá trình triển khai và thực hành khôi phục phiên bản.

## Đóng gói ứng dụng stdio

Đọc [Dockerfile](../../../../11-MCPServerHandsOnLabs/solution/Dockerfile) và
[.dockerignore](../../../../11-MCPServerHandsOnLabs/solution/.dockerignore). Bản dựng sử dụng CPython 3.13.17,
cài đặt các phần phụ thuộc trực tiếp đã ghim phiên bản trong môi trường ảo ở giai đoạn dựng,
và chỉ sao chép mã nguồn cần cho thời gian chạy vào image cuối không chạy bằng root. Image loại trừ `.env`,
các tệp kiểm thử, bộ nhớ đệm và môi trường ảo cục bộ.

Từ `solution`, trên máy mà bạn đã chọn cài đặt Docker:

```powershell
docker build --tag zava-mcp:lab .
docker run --rm --interactive --env DATABASE_URL --env ALLOWED_STORES zava-mcp:lab
```

Lệnh thứ hai khởi chạy một tiến trình stdio đang chờ ứng dụng khách MCP. Lệnh này không
mở cổng hay tạo dịch vụ HTTP. Hãy để một máy chủ tương thích khởi chạy tiến trình
`docker run --rm --interactive` với tính năng chuyển tiếp biến môi trường, hoặc gửi yêu cầu cho tiến trình
thông qua ứng dụng khách kiểm thử. Đừng dùng pseudo-TTY vì nó có thể làm hỏng định dạng khung stdio.

Đường kết nối cơ sở dữ liệu phải truy cập được **từ bên trong container**; container không phải là trình lắng nghe PostgreSQL trên máy chủ.
`localhost` Hãy sử dụng kết nối riêng tư được phê duyệt
và cấu hình TLS phù hợp. Đừng mở cơ sở dữ liệu dùng chung trên
mọi giao diện mạng chỉ để ví dụ có thể kết nối.

các công cụ/lược đồ sales/kiểm tra tình trạng không cần thông tin xác thực của nhà cung cấp. Tìm kiếm trong container
cũng cần thông tin xác thực Entra không tương tác đã được phê duyệt hoặc
danh tính được quản lý trên máy chủ phù hợp. Đăng nhập Azure CLI trên máy của nhà phát triển
không tự động có trong image. Không bao giờ nhúng thông tin xác thực vào các lớp image.

Hãy dựng, chạy và quét container trong môi trường của bạn. Dockerfile hợp lệ về cú pháp
không chứng minh rằng image nền, các gói wheel nhị phân hoặc mạng container
sẽ hoạt động trên mọi nền tảng.

## Thiết kế triển khai từ xa trên Container Apps

Azure Container Apps yêu cầu một workload có bộ lắng nghe/cho ingress; một tiến trình stdio
không phải là máy chủ mạng. Đừng triển khai image này sau ingress công khai rồi
gọi đó là một điểm cuối MCP hoạt động. **Ingress** là tuyến đường mà các yêu cầu mạng
đi vào một dịch vụ; bộ **lắng nghe** tiếp nhận các yêu cầu đó trên một cổng.

Đối với bài tập mở rộng từ xa, trước tiên hãy triển khai và kiểm thử
[ranh giới xác thực HTTP](../02-Security/README.md#design-a-remote-http-authorization-boundary).
Sử dụng ứng dụng Streamable HTTP phi trạng thái hiện hành của SDK chính thức cùng danh tính
theo phạm vi từng yêu cầu. Để metadata xác thực ở chế độ công khai theo yêu cầu, bảo vệ các tuyến công cụ
và xác thực Host/và Origin ở lớp thích hợp. Đừng dùng tính năng
duy trì kết nối với cùng một máy chủ, cookie phiên hoặc thông tin tenant toàn cục ở cấp instance để mang theo quyền truy cập.

Sử dụng công cụ Azure đã được phê duyệt và mẫu hạ tầng đã qua thẩm định:

1. Chọn subscription/resource group, khu vực, mạng riêng,
   registry và ngân sách dự kiến. Xem xét các thay đổi đề xuất trước khi tạo tài nguyên.
1. Dựng/và quét image cho phần mở rộng HTTP có xác thực; ghi lại
   digest bất biến, quá trình phân giải phần phụ thuộc, phiên bản mã nguồn và bằng chứng giao thức.
1. Cấp phát PostgreSQL Flexible Server bằng kết nối riêng tư và TLS,
   bật phiên bản phần mở rộng pgvector được phê duyệt, đồng thời tách biệt các danh tính
   cấp phát, nạp dữ liệu và chỉ đọc trong thời gian chạy.
1. Cấu hình danh tính được quản lý để truy cập Azure OpenAI và tham chiếu bí mật cho
   mọi thông tin xác thực còn lại. Đừng lưu chuỗi kết nối trong hệ thống quản lý mã nguồn.
1. Cấu hình bộ lắng nghe Container Apps/với cổng đích, chính sách ingress tường minh,
   thời gian chờ yêu cầu, giới hạn tài nguyên và metadata máy chủ xác thực.
1. Triển khai vào môi trường staging bị giới hạn và chạy các kiểm thử giao thức, token,
   Origin/Host, cách ly tenant, hủy yêu cầu và lỗi phụ thuộc.
1. Chỉ thăng cấp sau khi các kiểm tra đó đạt yêu cầu; giữ lại image và cấu hình/trước đó
   để khôi phục phiên bản. Xóa các tài nguyên bài tập không còn dùng theo quy trình đã được phê duyệt.

Đây là các tác vụ có người vận hành hướng dẫn, không phải lệnh cấp phát đã được thực thi hay
mẫu hạ tầng sẵn sàng cho môi trường production. Các bài kiểm thử lab mặc định không tạo tài nguyên Azure hay
triển khai tính phí nào.

## Giới hạn khả năng mở rộng và tính sẵn sàng

Tính tổng số kết nối tối đa có thể phát sinh bằng **số lượng replica nhân với giới hạn tối đa của pool**,
và chừa dư địa cho quản trị, di chuyển dữ liệu và nạp dữ liệu. Hãy mở rộng dựa
trên khối lượng công việc đồng thời, thời gian chờ pool, độ trễ và hạn ngạch nhà cung cấp đã đo lường, chứ không chỉ dựa vào
mức sử dụng CPU. Tránh bão thử lại sau khi nhà cung cấp giới hạn tốc độ hoặc cơ sở dữ liệu chuyển đổi dự phòng.

Bật tính sẵn sàng cao PostgreSQL theo yêu cầu của tổ chức (HA),
khôi phục tại một thời điểm,
khung thời gian bảo trì và thời hạn lưu giữ bản sao lưu bắt buộc. Kiểm thử khôi phục và chuyển đổi dự phòng trên
tầng dịch vụ thực tế; tính sẵn sàng cao không đảm bảo ứng dụng
hoạt động chính xác. Các giao dịch chỉ đọc của ứng dụng vẫn cần chính sách thử lại an toàn và
hủy yêu cầu.

## Xác định pipeline triển khai

Dùng CI để cài đặt/và kiểm thử ứng dụng, phân tích cấu hình SQL/cũng như dựng và quét
image rồi xuất bản một hiện vật bất biến. Giữ bước triển khai trong một giai đoạn được bảo vệ
với phê duyệt môi trường rõ ràng, danh tính có phạm vi quyền hạn giới hạn và tiêu chí khôi phục phiên bản.
Đừng chuyển bí mật được bảo vệ cho các tác vụ chạy mã không đáng tin cậy.

Sau khi triển khai, hãy giám sát tỷ lệ lỗi công cụ, độ trễ p95, thời gian chờ pool cơ sở dữ liệu,
việc nhà cung cấp giới hạn tốc độ và các lần từ chối do cách ly kho dữ liệu. Xác minh lại phiên bản giao thức
tại ingress thực tế; kiểm thử SDK cục bộ không chứng minh được hành vi của gateway.

## Thực hành

Viết biên bản nghiệm thu cho một lần triển khai staging: phiên bản mã nguồn, digest image,
cấu hình dịch vụ, nhà phát hành xác thực/đối tượng người nhận/phạm vi quyền, vai trò cơ sở dữ liệu, giới hạn replica
và kết nối, các kiểm thử âm tính đã chạy, bằng chứng khôi phục và
người phụ trách khôi phục phiên bản. Đừng mô tả lần triển khai là sẵn sàng cho production cho đến khi
hoàn tất các kiểm tra bắt buộc.

Kiểm tra mức độ hiểu bài: image được cung cấp sử dụng stdio và không có bộ lắng nghe
HTTP. Chỉ riêng ingress công khai không thể biến image thành máy chủ MCP có xác thực.

## Tự chọn: chạy cùng một lời gọi trên hai replica thực

[Chạy cùng một lời gọi trên hai replica thực](two-replicas/README.md) (45–60 phút)
khởi chạy hai tiến trình máy chủ riêng biệt phía sau proxy luân phiên yêu cầu, dùng chung một
kho dữ liệu. Bạn khởi động lại một replica giữa chuỗi thao tác, thử lại an toàn bằng khóa
thao tác, lần theo một dấu vết W3C qua cả hai replica và chuyển các số liệu đã đo
thành dữ liệu đầu vào để tính chi phí. Mẫu Azure Container Apps là tùy chọn và
có giới hạn ngân sách; các bước kiểm tra được đánh giá chạy cục bộ.

## Những gì bạn đã học

Đóng gói, phục vụ qua mạng, xác thực và vận hành đám mây là những
tác vụ khác nhau. [Trước: tích hợp VS Code](../09-VS-Code/README.md) |
[Tiếp theo: giám sát](../11-Monitoring/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Tuyên bố miễn trừ trách nhiệm**:
Tài liệu này đã được dịch bằng dịch vụ dịch thuật AI [Co-op Translator](https://github.com/Azure/co-op-translator). Mặc dù chúng tôi cố gắng đảm bảo độ chính xác, xin lưu ý rằng bản dịch tự động có thể chứa lỗi hoặc sai sót. Tài liệu gốc bằng ngôn ngữ gốc nên được coi là nguồn tin chính thức. Đối với thông tin quan trọng, nên sử dụng dịch vụ dịch thuật chuyên nghiệp bởi con người. Chúng tôi không chịu trách nhiệm về bất kỳ hiểu lầm hoặc giải thích sai nào phát sinh từ việc sử dụng bản dịch này.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->