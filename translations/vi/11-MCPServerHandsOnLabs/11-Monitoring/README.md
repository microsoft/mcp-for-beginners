# Giám sát và khả năng quan sát

Bài học này hướng đến [đặc tả MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Sử dụng CPython **3.13.17**, **mcp 2.3.0**, và Inspector tùy chọn **2.18.0**.
Bắt đầu với dữ liệu đo từ xa đã được phát ra từ
[server.py](../../../../11-MCPServerHandsOnLabs/solution/server.py) và [retail.py](../../../../11-MCPServerHandsOnLabs/solution/retail.py).
Dành 45–90 phút, không tính thời gian thiết lập và cấp phát tài nguyên. Hoàn thành
[kiểm thử](../08-Testing/README.md); bài tập đám mây tùy chọn cũng cần
một tài nguyên Azure Monitor được phê duyệt và một trình xuất dữ liệu được cấu hình riêng.

## Mục tiêu học tập

- Lập kế hoạch tích hợp Application Insights.
- Thiết kế nhật ký có cấu trúc, chú trọng quyền riêng tư.
- Thu thập các chỉ số hiệu năng có ý nghĩa.
- Cấu hình cảnh báo có thể hành động.
- Xây dựng bảng điều khiển vận hành.
- Thiết lập quy trình xử lý sự cố.

## Quan sát luồng xử lý cục bộ đã triển khai

Trình bao bọc thao tác công cụ đo thời gian đã trôi qua bằng đồng hồ đơn điệu và
ghi nhật ký tên công cụ ổn định cùng thời lượng vào stderr. Các lỗi dự kiến ghi nhật ký một
loại lỗi; các bộ điều hợp cơ sở dữ liệu/che thông tin phản hồi riêng tư khỏi
lỗi hiển thị cho công cụ. Quy trình không bao giờ in thông tin chẩn đoán lên kênh stdout của MCP
.

`tool_finished` có nghĩa là thao tác đã kết thúc, **không** có nghĩa là thao tác thành công. Hãy đối chiếu
với `tool_failed` và kết quả công cụ; đừng dùng số sự kiện đã kết thúc
làm chỉ số thành công. Trình xuất dữ liệu dùng trong môi trường sản xuất nên ghi lại nhãn kết quả có phạm vi giới hạn rõ ràng và thông tin tương quan yêu cầu trong một sự kiện
kết quả/vết.

Công cụ tạo báo cáo cũng ghi số hàng đã được làm sạch (`sales_summary row_count=N`)
vào stderr thông qua cùng trình ghi nhật ký vận hành. Công cụ không gửi thông báo nhật ký giao thức
vì khả năng ghi nhật ký MCP đã bị loại bỏ trong 2026-07-28.
Một yêu cầu cung cấp `io.modelcontextprotocol/logLevel` khóa siêu dữ liệu
vẫn không nhận được gì, và không có thay đổi nào đối với nhật ký vận hành hoặc việc thiết lập
trạng thái ghi nhật ký lâu dài.

Chạy kiểm thử giao thức để quan sát hành vi đó. Kiểm thử thu thập stderr của máy chủ
và xác minh stdout chỉ chứa JSON-RPC:

```powershell
.\.venv\Scripts\python.exe -m pytest -q tests\test_stdio.py
```

Đây là các tín hiệu vận hành, không phải kho lưu trữ sự kiện bền vững đạt chuẩn kiểm toán hay
bằng chứng độc lập về việc cấp quyền. Không bao giờ đưa giá trị SQL, lời nhắc thô,
vector, token, DSN, dữ liệu khách hàng hoặc kết quả công cụ nhạy cảm vào dữ liệu đo từ xa.

## Thêm Application Insights như một bài tập riêng

Một **trình xuất dữ liệu** gửi dữ liệu đo từ xa từ ứng dụng đến dịch vụ quan sát.
Application Insights là dịch vụ Azure được dùng trong bài tập tùy chọn này.
Một **biểu đồ histogram** nhóm các phép đo thành các khoảng, giúp thể hiện phân bố của chúng.

Trong môi trường Azure được phê duyệt, hãy làm theo hướng dẫn hiện hành về
[OpenTelemetry cho Python của Azure Monitor](https://learn.microsoft.com/azure/azure-monitor/app/opentelemetry-enable?tabs=python).
Chọn và ghim phiên bản tương thích của bản phân phối Azure Monitor trong một thay đổi phần phụ thuộc riêng đã được xem xét
rồi cấu hình một lần khi quy trình khởi động. Ứng dụng cục bộ này
không cài đặt trình xuất dữ liệu đám mây hoặc giả vờ đã truyền dữ liệu đo từ xa.

1. Xác định tài nguyên Application Insights đã được phê duyệt và chính sách/truy cập
   . Cung cấp cấu hình trình xuất dữ liệu thông qua các thiết lập quy trình được bảo vệ.
1. Gắn đo lường tại điểm vào/điểm thoát, lúc lấy kết nối từ nhóm, khi thực thi SQL và trong các lời gọi
   với các span cha/và span con. Không ghi lại câu lệnh cơ sở dữ liệu hoặc phần thân yêu cầu
   có chứa giá trị nhạy cảm.
1. Ánh xạ các sự kiện thời lượng/cục bộ thành bộ đếm và biểu đồ histogram với nhãn trạng thái
   công cụ/có phạm vi giới hạn. Đừng đưa mã định danh/khách hàng/cửa hàng hoặc sản phẩm vào nhãn chỉ số.
1. Xác minh việc truyền ngữ cảnh qua các yêu cầu đồng thời và thao tác hủy; không để ngữ cảnh người dùng
   hoặc đối tượng thuê còn gắn với kết nối được tái sử dụng/hay tác vụ.
1. Tạo các trường hợp tổng hợp: thành công, cửa hàng bị từ chối, hết thời gian chờ và lỗi từ nhà cung cấp.
   Xác nhận việc tiếp nhận, che dữ liệu, lấy mẫu và hành vi/xả dữ liệu khi tắt.

Bài tập này yêu cầu bạn cài đặt và cấu hình trình xuất dữ liệu, đồng thời xác nhận
Application Insights nhận được các sự kiện. Hãy làm theo các API hiện hành của
SDK/trình xuất dữ liệu đã cài đặt thay vì sao chép cách đo lường chưa được kiểm chứng.

## Chọn các chỉ số trả lời câu hỏi vận hành

| Câu hỏi | Tín hiệu | Kiểm tra trước khi đặt cảnh báo |
| --- | --- | --- |
| Người dùng có nhận được báo cáo không? | Số lời gọi theo công cụ/kết quả và tỷ lệ lỗi | Số yêu cầu tối thiểu và dữ liệu đo từ xa bị thiếu |
| Cơ sở dữ liệu có đang quá tải không? | Thời gian chờ nhóm kết nối và thời lượng lệnh | Số lượng bản sao, giới hạn tối đa của nhóm kết nối và giới hạn kết nối DB |
| Tìm kiếm có đang chậm lại không? | Độ trễ của nhà cung cấp/Lỗi 429 và thời lượng truy vấn | Hạn ngạch, kích thước kho vector và kế hoạch chỉ mục |
| Có ai đang dò tìm một ranh giới bảo mật không? | Sự kiện cửa hàng bị từ chối/token/và nguồn gốc | Tương quan và cảnh báo sai mà không làm lộ bí mật |
| Bản phát hành có gây thoái lui không? | So sánh độ trễ/và lỗi theo phiên bản | Cơ cấu yêu cầu, khoảng thời gian và cỡ mẫu tương tự |

Bảng điều khiển nên hiển thị lưu lượng yêu cầu, lỗi, các phân vị độ trễ, thời gian chờ
cơ sở dữ liệu, tình trạng giới hạn tốc độ của nhà cung cấp và phiên bản triển khai. Phân biệt hoạt động bằng không
với dữ liệu đo từ xa bị thiếu. Dùng đường cơ sở đã đo và mục tiêu mức dịch vụ,
không dùng các ngưỡng phần trăm độ trễ/bịa đặt hoặc sao chép từ ví dụ.

## Xây dựng quy trình xử lý có thể hành động

Với mỗi cảnh báo, ghi lại dịch vụ bị ảnh hưởng, mức độ nghiêm trọng, người phụ trách, truy vấn phân loại sự cố,
biện pháp giảm thiểu an toàn, tuyến báo cáo và cách xác minh khôi phục.

Khi lỗi công cụ tăng cao, hãy so sánh kết quả công cụ với lỗi từ nhóm kết nối/và nhà cung cấp.
Khi phản hồi chậm, hãy tách riêng thời gian lấy kết nối từ nhóm, thời gian cơ sở dữ liệu, thời gian tạo embedding,
và thời gian của/cổng máy chủ. Nếu có lo ngại về cách ly, hãy giới hạn quyền truy cập theo quy trình
đã phê duyệt và lưu giữ bằng chứng đã được làm sạch; không bao giờ tắt RLS để khôi phục
tính khả dụng.

Lỗi trình xuất dữ liệu không được âm thầm khiến hệ thống trông như đang không hoạt động một cách bình thường. Hãy giám sát
lỗi xuất dữ liệu/và lỗi xả dữ liệu một cách độc lập, đồng thời xác định chính sách loại bỏ dữ liệu khi bộ đệm đạt giới hạn/.
Thông tin xác thực kiểm toán và giám sát phải tuân theo nguyên tắc đặc quyền tối thiểu và thời hạn lưu giữ giới hạn.

## Thực hành

Thu thập một báo cáo cục bộ thành công, một cửa hàng bị từ chối và một lỗi phụ thuộc
mà không ghi lại các đối số riêng tư. Phác thảo bảng điều khiển và quy tắc cảnh báo dựa trên
các trường sự kiện đó. Với bài tập đám mây, quan sát cùng các trường hợp tổng hợp
trong tài nguyên dự kiến.

Kiểm tra mức độ hiểu bài: `tool_finished` bao gồm cả các thao tác thành công lẫn thất bại
. Bản thân nó không thể dùng làm bộ đếm thành công.

## Những gì bạn đã học

Dữ liệu đo từ xa hữu ích khi giữ nguyên ranh giới yêu cầu, quyền riêng tư và ý nghĩa
của kết quả. [Trước: triển khai](../10-Deployment/README.md) |
[Tiếp theo: các phương pháp hay nhất](../12-Best-Practices/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Tuyên bố miễn trừ trách nhiệm**:
Tài liệu này đã được dịch bằng dịch vụ dịch thuật AI [Co-op Translator](https://github.com/Azure/co-op-translator). Mặc dù chúng tôi cố gắng đảm bảo độ chính xác, xin lưu ý rằng bản dịch tự động có thể chứa lỗi hoặc sai sót. Tài liệu gốc bằng ngôn ngữ gốc nên được coi là nguồn tin chính thức. Đối với thông tin quan trọng, nên sử dụng dịch vụ dịch thuật chuyên nghiệp bởi con người. Chúng tôi không chịu trách nhiệm về bất kỳ hiểu lầm hoặc giải thích sai nào phát sinh từ việc sử dụng bản dịch này.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->