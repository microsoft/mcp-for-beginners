# Các phương pháp hay nhất và tối ưu hóa

Bài học này hướng đến [đặc tả MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Sử dụng CPython **3.13.17**, **mcp 2.3.0**, và Inspector tùy chọn **2.18.0**.
Hoàn thiện [giải pháp dùng chung](../solution/README.md) trước phần capstone.
Dành 45–90 phút, không bao gồm thiết lập và cấp phát tài nguyên. Hãy xem lại trước tiên các
bài thực hành trước đó. Các tác vụ truy xuất trực tiếp, cơ sở dữ liệu, đóng gói và đám mây yêu cầu
các phần phụ thuộc tùy chọn tương ứng.

## Mục tiêu học tập

- Áp dụng các tối ưu hóa hiệu năng dựa trên số liệu đo lường.
- Củng cố ranh giới ứng dụng, danh tính, mạng và cơ sở dữ liệu.
- Thiết kế các mô hình triển khai có khả năng mở rộng.
- Thiết lập quy trình giám sát, bảo trì và khôi phục.
- Kiểm soát chi phí mà không che giấu sự cố.
- Đóng góp các cải tiến có thể tái lập cho cộng đồng MCP.

## Tối ưu hóa dựa trên bằng chứng

Giữ nguyên các ranh giới của named-query và tenant khi tinh chỉnh. Bắt đầu với
kế hoạch truy vấn, thời gian chờ của pool và độ trễ của provider trên một tập dữ liệu đã biết. Bảo toàn chính xác
kết quả và khả năng cô lập tenant khi so sánh thay đổi về chỉ mục, bộ nhớ đệm hoặc xếp hạng.

Đừng tắt quét tuần tự trên toàn hệ thống, đặt các thiết lập máy chủ yêu cầu đặc quyền trên
các lượt mượn kết nối thông thường từ pool, hoặc chỉ dựa vào số lõi CPU để tăng giới hạn pool. Hãy tính đến
mọi bản sao, tiến trình nhập dữ liệu, tác vụ bảo trì và hạn mức của các hệ thống phía sau.
Các thao tác hết thời gian chờ và hủy phải hoàn tác giao dịch và giải phóng kết nối.

Bộ nhớ đệm tạo ra một ranh giới dữ liệu mới. Hãy khóa kết quả theo tenant, xét đến khía cạnh ủy quyền của
danh tính/phiên bản chính sách, đối số truy vấn và mô hình/phiên bản kho ngữ liệu khi áp dụng.
Giới hạn kích thước và thời gian tồn tại của bộ nhớ đệm. Việc thu hồi quyền và cập nhật dữ liệu cần có cơ chế vô hiệu hóa.
Ứng dụng giảng dạy cố ý tránh một bộ nhớ đệm kết quả/bộ nhớ đệm embedding,
để không có bộ nhớ đệm ẩn nào làm rò rỉ kết quả của kho lưu trữ này sang kho lưu trữ khác.

## Giữ nguyên mô hình bảo mật

Hãy xem lại [phòng thí nghiệm bảo mật](../02-Security/README.md) trước khi công khai bất kỳ
điểm cuối mạng. Danh sách kiểm tra dành cho môi trường production bao gồm siêu dữ liệu OAuth hiện hành/PKCE/resource
chỉ báo, xác thực chính xác phản hồi của issuer, kiểm tra audience, không có token
chuyển tiếp, Host/Origin/bảo vệ DNS, quyền tối thiểu, SQL được tham số hóa,
khóa an toàn cho từng tenant và các bài kiểm tra phủ định RLS thực tế.

Không mô hình/đối số công cụ nào cấp quyền truy cập kho lưu trữ. Một mã tiếp tục phải là
tường minh, gắn với bên gọi, giới hạn phạm vi, có thời hạn và có thể thu hồi, đồng thời quyền truy cập
được kiểm tra lại mỗi khi sử dụng. Không bao giờ biến requestState, cơ chế khám phá, một thiết lập cơ sở dữ liệu,
hoặc một kết nối liên tục thành thông tin xác thực danh tính.

Giữ riêng các danh tính dùng cho thời gian chạy, nhập dữ liệu, di chuyển, sao lưu và triển khai.
Xoay vòng thông tin xác thực theo quy trình vận hành được phê duyệt và xác minh rằng các thông tin xác thực cũ
thông tin xác thực/handle không còn hoạt động. Đừng xoay vòng thông tin xác thực thực tế hoặc làm suy yếu
các cài đặt bảo mật trong lệnh kiểm thử mặc định của hướng dẫn.

## Lập kế hoạch vận hành đáng tin cậy

Chuyển tiếp các tạo tác bất biến kèm theo bản sửa đổi mã nguồn, quá trình phân giải phụ thuộc,
bằng chứng kiểm thử đã thực thi và các khoảng trống đã biết. Kiểm tra lại hành vi giao thức sau khi nâng cấp SDK: khám phá, các kiểu kết quả bắt buộc, lỗi phiên bản, MRTR và siêu dữ liệu yêu cầu
là hành vi có thể quan sát được, không phải một ô đánh dấu phiên bản gói.
.

Duy trì một quy trình sao lưu đã được kiểm thử/khôi phục, kế hoạch chuyển đổi dự phòng, cấu phần hoàn tác,
người phụ trách trực, chính sách lưu giữ và chính sách thử lại có giới hạn. Dự trù ngân sách cho nhật ký,
lưu trữ cơ sở dữ liệu/chỉ mục, embedding, mạng và dung lượng nhàn rỗi. Một nhà cung cấp
gặp lỗi không có nghĩa là được phép trả về embedding bịa đặt hoặc tuyên bố có một kết quả
thành công nhưng rỗng.

Triển khai trên đám mây, khả năng tương tác giữa các máy chủ và các mục tiêu cấp dịch vụ đòi hỏi
các bước kiểm tra trong môi trường tương ứng.

## Bài đánh giá cuối khóa

| Tác vụ | Bằng chứng nghiệm thu |
| --- | --- |
| Khởi chạy ứng dụng chính thức | Khám phá hiện tại cùng báo cáo có cấu trúc với tổng seed dự kiến |
| Trình diễn MRTR | Vòng hỏi đáp không thao tác DB; kết quả chấp nhận và hủy |
| Từ chối kho lưu trữ không được ủy quyền | Không có repository/lệnh gọi provider và lỗi rõ ràng |
| Xác minh ràng buộc SQL/context | Kiểm thử hợp đồng ngoại tuyến cùng kiểm thử RLS thực tế với pool một kết nối |
| So sánh truy xuất | ngữ nghĩa được ủy quyền/kết quả hybrid và tập liên quan được đo lường bằng embedding thực |
| Tinh chỉnh truy vấn | Trước/kế hoạch sau đó, cùng tính đúng đắn, dữ liệu độ trễ thực tế |
| Đóng gói ứng dụng | Nội dung image đã được rà soát, runtime không phải root, không nhúng thông tin xác thực |
| Thiết kế triển khai từ xa | Token đã kiểm thử/Origin/ranh giới tenant trước khi để lộ ingress |
| Thực hành vận hành | Kết quả khôi phục, tiêu chí rollback, người phụ trách cảnh báo và telemetry đã lược bỏ dữ liệu nhạy cảm |

Hoàn thành mọi bước kiểm tra áp dụng trước khi xem đồ án tổng kết là hoàn tất.
Chỉ vượt qua bộ kiểm thử ngoại tuyến không chứng minh được cơ sở dữ liệu trực tiếp/hành vi đám mây
hoặc mức độ sẵn sàng cho môi trường sản xuất.

## Đóng góp có trách nhiệm

Mở các thay đổi kèm theo bản tái hiện tối thiểu, SDK hiện tại/phiên bản đặc tả, rõ ràng
lệnh kiểm thử và nguồn của từng ví dụ. Hãy dùng kho lưu trữ
[hướng dẫn đóng góp](../../CONTRIBUTING.md) và
[chính sách bảo mật](../../SECURITY.md) để sử dụng kênh báo cáo phù hợp.

Để tiếp tục công việc, hãy thêm một báo cáo nghiệp vụ có phạm vi giới hạn hoặc đánh giá một chiến lược
truy xuất khác. Đừng mở rộng máy chủ để hỗ trợ SQL tùy ý chỉ nhằm làm cho
bản demo linh hoạt hơn.

## Những gì bạn đã học

các cơ chế MCP hiện tại, quyền hạn rõ ràng và một mô hình
cơ sở dữ liệu mạch lạc, các bộ điều hợp truy xuất thực tế và hoạt động dựa trên bằng chứng kết hợp thành lộ trình hoàn chỉnh.
[Trước: giám sát](../11-Monitoring/README.md) |
[Tiếp theo: mô-đun 12](../../12-tooling/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Tuyên bố miễn trừ trách nhiệm**:
Tài liệu này đã được dịch bằng dịch vụ dịch thuật AI [Co-op Translator](https://github.com/Azure/co-op-translator). Mặc dù chúng tôi cố gắng đảm bảo độ chính xác, xin lưu ý rằng bản dịch tự động có thể chứa lỗi hoặc sai sót. Tài liệu gốc bằng ngôn ngữ gốc nên được coi là nguồn tin chính thức. Đối với thông tin quan trọng, nên sử dụng dịch vụ dịch thuật chuyên nghiệp bởi con người. Chúng tôi không chịu trách nhiệm về bất kỳ hiểu lầm hoặc giải thích sai nào phát sinh từ việc sử dụng bản dịch này.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->