# Các khái niệm kiến trúc cốt lõi

Bài học này hướng đến [đặc tả MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Sử dụng CPython **3.13.17**, **mcp 2.3.0**, và Inspector tùy chọn **2.18.0**.
Đây là bài học kiến trúc dành cho [ứng dụng dùng chung](../solution/README.md),
không phải một máy chủ độc lập thứ hai.
Dành 45–90 phút, không tính thời gian cài đặt và tải xuống. Trước tiên, hãy đọc
[phần giới thiệu](../00-Introduction/README.md) ; bài tập ngoại tuyến
cũng yêu cầu [thiết lập lời giải](../solution/README.md#run-without-external-services).

## Mục tiêu học tập

- Phân tích các lớp giao thức, nghiệp vụ, dữ liệu và hạ tầng.
- Giải thích trách nhiệm của từng thành phần.
- Thiết kế lược đồ quan hệ nhiều bên thuê.
- Triển khai việc gộp kết nối và quản lý vòng đời tài nguyên.
- Áp dụng các mẫu xử lý lỗi và ghi nhật ký.
- Đánh giá các đánh đổi về kiến trúc.

## Theo dõi đồ thị phụ thuộc

| Tệp | Trách nhiệm | Đọc để tìm hiểu |
| --- | --- | --- |
| [server.py](../../../../11-MCPServerHandsOnLabs/solution/server.py) | `MCPServer`, các công cụ, kiểm tra principal, MRTR | Ranh giới yêu cầu |
| [retail.py](../../../../11-MCPServerHandsOnLabs/solution/retail.py) | Cài đặt, các giao thức repository và embedder, bộ điều hợp thực tế | Vòng đời tài nguyên và SQL |
| [schema.sql](../../../../11-MCPServerHandsOnLabs/solution/schema.sql) | Các bảng bán lẻ, khóa, RLS và chỉ mục | Tính toàn vẹn dữ liệu |
| [client.py](../../../../11-MCPServerHandsOnLabs/solution/client.py) | Client chính thức, khám phá và gọi tường minh | Luồng giao thức phía host |
| [ingest.py](../../../../11-MCPServerHandsOnLabs/solution/ingest.py) | Nạp embedding chỉ dành cho người vận hành | Tách biệt quyền đọc và quyền ghi |

`create_server(repository, embedder, principal)` kết hợp SDK chính thức với
các phụ thuộc bên ngoài được tiêm vào. Trong môi trường production, các bộ điều hợp thực tế được khởi tạo tại
`dependencies`; các bài kiểm thử khởi tạo đối tượng giả trong gói test. Không có biến môi trường production nào
vô hiệu hóa bảo mật hoặc thay cơ sở dữ liệu bằng dữ liệu giả.

Vòng đời production mở một pool và một HTTP client, sau đó đóng chúng khi
tắt ứng dụng. Mỗi thao tác cơ sở dữ liệu tự lấy kết nối và giao dịch riêng.
Không bao giờ giữ một kết nối đã lấy từ pool, lựa chọn cửa hàng hoặc bearer token trên một
đối tượng "người dùng hiện tại" toàn cục của tiến trình.

## Tách vòng đời truyền tải khỏi quyền hạn

Các yêu cầu MCP 2026-07-28 đều tự chứa. Việc dùng lại kết nối HTTP hoặc đường ống stdio
không xác thực một thao tác mới. Principal của tiến trình cục bộ được
người vận hành đáng tin cậy cố định, còn mỗi lệnh gọi công cụ cung cấp cửa hàng và
các tham số truy vấn.

Đối với hoạt động nhiều người dùng từ xa, hãy lấy principal từ token được xác thực trên
**mỗi yêu cầu HTTP**, sau đó dùng principal trong phạm vi yêu cầu đó ở cùng một
ranh giới dịch vụ. Đừng để `ALLOWED_STORES` client kiểm soát, hoặc dùng một header được chuyển tiếp
làm danh tính nếu không có hợp đồng gateway được bảo vệ và xác thực.

Không cần một handle ứng dụng dùng chung giữa các lần gọi cho những truy vấn giới hạn này. Nếu bạn
bổ sung phân trang hoặc một tác vụ báo cáo, hãy làm cho handle đó tường minh, không thể đoán, có thời hạn ngắn,
có thể thu hồi và gắn với người gọi đã xác thực, bên thuê, thao tác và
các đối số đã chuẩn hóa. Hãy xác thực lại quyền cho mỗi lần tra cứu. Handle không phải là
thông tin xác thực bearer hay quyền thay đổi cửa hàng.

## Thiết kế lớp cơ sở dữ liệu

Mọi bảng thuộc về một bên thuê đều bao gồm `store_id`. Khóa ngoại tổng hợp ngăn
một mục hàng trong cửa hàng này tham chiếu đến sản phẩm hoặc giao dịch bán của cửa hàng khác.
Các truy vấn bao gồm điều kiện cửa hàng tường minh **và** dùng RLS như một lớp phòng thủ bổ sung.

`PostgresRepository.connection` mở `transaction(readonly=True)` và gọi
`set_config('app.store_id', $1, true)`. Cuối cùng, `true` giúp ngữ cảnh có phạm vi
trong giao dịch. Cả commit, rollback và hủy đều phải giải phóng
kết nối mà không để cửa hàng của người gọi tiếp theo bị gắn vào đó.

Vai trò runtime không phải chủ sở hữu bảng, superuser hay `BYPASSRLS` vai trò. Nó chỉ có quyền
SELECT. Pool giới hạn số kết nối đồng thời ở mức năm và
áp dụng thời hạn lệnh mười giây/cho câu lệnh. Đây là các giới hạn ví dụ,
không phải khuyến nghị định cỡ phù hợp với mọi trường hợp.

## Chọn lỗi và telemetry hữu ích

Các lỗi dự kiến về đầu vào, quyền hạn và phụ thuộc sẽ trở thành lỗi công cụ,
không phải báo cáo thành công nhưng rỗng. Chi tiết từ/nhà cung cấp cơ sở dữ liệu chỉ xuất hiện trong
chẩn đoán dành cho người vận hành dưới dạng các loại lỗi đã được làm sạch. Tên công cụ và thời gian đã trôi qua là
nhãn vận hành an toàn; prompt thô, giá trị SQL, token và các hàng dữ liệu khách hàng
thì không.

Công cụ báo cáo ghi số hàng đã được làm sạch vào stderr thông qua
`logging` module của Python. Công cụ không gửi thông báo ghi nhật ký MCP: việc ghi nhật ký giao thức
(`logging/setLevel`, `notifications/message`) đã lỗi thời trong phiên bản 2026-07-28, vì vậy
mẫu này không phụ thuộc vào hàm trợ giúp ghi nhật ký đã lỗi thời của SDK. Một yêu cầu
cung cấp khóa metadata `io.modelcontextprotocol/logLevel` vẫn không nhận được thông báo ghi nhật ký
giao thức nào. Nhật ký dành cho người vận hành được ghi vào stderr để stdout vẫn giữ nguyên định dạng MCP
JSON-RPC.

## Bài tập

Chạy [bộ kiểm thử ngoại tuyến](../solution/README.md#run-without-external-services).
Theo dõi một báo cáo thành công và một lỗi cơ sở dữ liệu qua mã nguồn và
các bài kiểm thử. Sau đó, tự vẽ ranh giới lớp của bạn cho một
principal từ xa được xác thực bằng token mà không thay đổi giao diện repository.

So sánh thiết kế RLS dùng chung lược đồ với cơ sở dữ liệu riêng cho từng bên thuê. Thảo luận về
số lượng kết nối, quá trình di trú, khôi phục bản sao lưu, sai sót của người vận hành và
phạm vi ảnh hưởng. Giải thích vì sao ép quét chỉ mục hoặc tăng kích thước pool mà không đo lường
có thể làm hiệu năng kém đi.

Kiểm tra câu trả lời: thiết lập cửa hàng ở phạm vi giao dịch sẽ kết thúc cùng giao dịch,
trong khi pool có thể tái sử dụng kết nối. Cơ sở dữ liệu riêng cho từng bên thuê tạo ra
một ranh giới cách ly khác, nhưng làm tăng công việc cấp phát và di trú.

## Bạn đã học được gì

Dùng chung hạ tầng, không dùng chung quyền hạn người dùng ngầm định.
[Trước: phần giới thiệu](../00-Introduction/README.md) |
[Tiếp theo: bảo mật và nhiều bên thuê](../02-Security/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Tuyên bố miễn trừ trách nhiệm**:
Tài liệu này đã được dịch bằng dịch vụ dịch thuật AI [Co-op Translator](https://github.com/Azure/co-op-translator). Mặc dù chúng tôi cố gắng đảm bảo độ chính xác, xin lưu ý rằng bản dịch tự động có thể chứa lỗi hoặc sai sót. Tài liệu gốc bằng ngôn ngữ gốc nên được coi là nguồn tin chính thức. Đối với thông tin quan trọng, nên sử dụng dịch vụ dịch thuật chuyên nghiệp bởi con người. Chúng tôi không chịu trách nhiệm về bất kỳ hiểu lầm hoặc giải thích sai nào phát sinh từ việc sử dụng bản dịch này.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->