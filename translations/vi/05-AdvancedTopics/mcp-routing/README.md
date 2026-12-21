# Định tuyến các yêu cầu công cụ MCP

Bài học này hướng đến [đặc tả MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Dùng Python **3.13.17** và `mcp` **2.3.0** trong
[các yêu cầu](../../../../05-AdvancedTopics/requirements.txt).

**Giai đoạn 5 · Nâng cao · Thời lượng ước tính 60–120 phút**, không tính thời gian thiết lập, tải xuống,
và cấp phát dịch vụ đám mây. Hoàn thành [Mô-đun 09](../../09-CaseStudy/README.md)
và chuẩn bị [môi trường kiểm thử cục bộ](../README.md#run-and-validate).
Định tuyến chọn đích xử lý một yêu cầu.
Điều tiết ngược làm chậm hoặc từ chối công việc mới khi dịch vụ đạt đến giới hạn năng lực.
Một thao tác có tính lũy đẳng có thể được lặp lại mà không gây thêm tác động.

## Mục tiêu học tập

- Triển khai định tuyến dựa trên nội dung đến các dịch vụ đã biết.
- Phân biệt định tuyến ứng dụng với định tuyến theo phương thức HTTP/định tuyến theo tên.
- Lập kế hoạch cân bằng tải với thời hạn, kiểm tra tình trạng hoạt động và điều tiết ngược.
- Áp dụng ủy quyền trước khi chọn một máy chủ phụ trợ.

## Chạy ví dụ

Máy chủ [nâng cao](../../../../05-AdvancedTopics/samples/advanced_server.py) cung cấp
`route_query` công cụ thông qua MCP SDK chính thức. Enum chủ đề của nó chọn
một trong hai máy chủ phụ trợ đã biết, `weather` hoặc `security`, đồng thời trả về cả văn bản lẫn
mã định danh nguồn. Các đích không được hỗ trợ sẽ không qua được bước xác thực lược đồ.

Từ `05-AdvancedTopics`:

```powershell
python samples\advanced_client.py
python -m pytest tests\test_advanced.py -q
```

Máy khách in ra thông tin khám phá giao thức và các tài liệu mẫu; nó không
gọi `route_query`. Bài kiểm thử gọi công cụ đó với `security` và kiểm tra rằng
kết quả `source` là `security`; đồng thời cũng kiểm tra rằng một URL tùy ý sẽ bị
từ chối. Kết quả tóm tắt đạt và/trượt của pytest. Nếu không thể nhập `mcp` vào,
hãy kích hoạt môi trường trong phần [thiết lập mô-đun](../README.md#run-and-validate).

Cầu nối [Foundry](../../../../05-AdvancedTopics/mcp-foundry-agent-integration/foundry_bridge.py)
cho thấy một mô hình chọn công cụ này, với danh sách cho phép rõ ràng và bước phê duyệt
trước khi máy chủ thực hiện lệnh gọi. Mô hình không thể cung cấp một URL đích tùy ý
hoặc thay đổi những công cụ nào được phép sử dụng.

## Các lớp định tuyến

| Lớp | Trách nhiệm |
| --- | --- |
| Truyền tải HTTP của MCP | Khớp `Mcp-Method`/`Mcp-Name` với thao tác |
| Chính sách ứng dụng | Kiểm tra danh tính, quyền, dữ liệu đầu vào và đích |
| Bộ định tuyến nội dung | Chọn một máy chủ phụ trợ đủ điều kiện cho chủ đề được yêu cầu |
| Bộ cân bằng tải | Chọn một bản sao đang hoạt động trong máy chủ phụ trợ được phép |
| Máy khách nhà cung cấp | Giới hạn số lượng yêu cầu; dùng thông tin xác thực riêng cho từng dịch vụ |

Tiêu đề định tuyến không phải là xác nhận danh tính. Đừng dùng tiêu đề do mô hình tạo ra
để vượt qua chính sách. Chủ đề hoặc tên tài liệu chọn ngữ cảnh, không phải quyền hạn.

## Mở rộng quy mô quyết định một cách an toàn

Dùng các quy tắc định tuyến rõ ràng trước khi đưa vào bộ phân loại dựa trên mô hình.
Đo lường lỗi phân loại, độ trễ và chi phí dựa trên các truy vấn đã gán nhãn. Nếu
bộ phân loại không thể đưa ra lựa chọn với độ tin cậy cao, hãy trả về yêu cầu không được hỗ trợ một cách rõ ràng
hoặc yêu cầu làm rõ thông qua yêu cầu
[nhiều lượt khứ hồi (MRTR)](../mcp-protocol-features/README.md). Trong một
MRTR, máy chủ yêu cầu thông tin đầu vào và máy khách gửi lại yêu cầu kèm theo phản hồi.
Đừng âm thầm gửi dữ liệu nhạy cảm đến một nhà cung cấp khác.

Trong một máy chủ phụ trợ được phép, hãy dùng độ sâu hàng đợi, độ trễ và tình trạng hoạt động đã đo được
để cân bằng tải. Giới hạn mức đồng thời và số lần thử lại; một lệnh gọi công cụ có tác dụng phụ bên ngoài
cần có tính lũy đẳng trước khi chuyển đổi dự phòng. Bộ ngắt mạch phải báo cáo
dịch vụ không khả dụng, chứ không trả về kết quả bịa đặt.

MCP không còn cung cấp phiên giao thức để duy trì tính ổn định. Hãy đặt trạng thái cần thiết giữa các
lần gọi trong một máy chủ phụ trợ dùng chung được cho phép và truyền một
[mã tham chiếu do máy chủ tạo](../mcp-root-contexts/README.md). Danh mục khám phá và công cụ
không được thay đổi theo kết nối.

## Thực hành

Thêm một chủ đề thứ ba vào danh sách cho phép, sau đó kiểm thử tuyến của nó và việc từ chối một
URL tùy ý. Thiết kế máy chủ phụ trợ gồm hai bản sao và xác định thời hạn,
giới hạn mức đồng thời, chính sách tình trạng hoạt động và quy tắc thử lại. Ví dụ cục bộ không
đo tải hoặc kiểm tra chuyển đổi dự phòng phân tán; hãy kiểm thử những yếu tố đó trên
hệ thống triển khai của bạn trước khi dựa vào chúng.

## Kiểm tra và ôn tập

Trong ví dụ này, mô hình có thể chọn URL máy chủ phụ trợ tùy ý không? Không. Công cụ
chỉ chấp nhận các chủ đề `weather` và `security` . Định tuyến chọn một
đích sau khi kiểm tra chính sách; bản thân lựa chọn định tuyến không phải là ủy quyền.

## Tiếp theo là gì

**Trước:** [ngữ cảnh rõ ràng](../mcp-root-contexts/README.md) ·
**Tiếp:** [gọi trực tiếp một mô hình](../mcp-sampling/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Tuyên bố miễn trừ trách nhiệm**:
Tài liệu này đã được dịch bằng dịch vụ dịch thuật AI [Co-op Translator](https://github.com/Azure/co-op-translator). Mặc dù chúng tôi cố gắng đảm bảo độ chính xác, xin lưu ý rằng bản dịch tự động có thể chứa lỗi hoặc sai sót. Tài liệu gốc bằng ngôn ngữ gốc nên được coi là nguồn tin chính thức. Đối với thông tin quan trọng, nên sử dụng dịch vụ dịch thuật chuyên nghiệp bởi con người. Chúng tôi không chịu trách nhiệm về bất kỳ hiểu lầm hoặc giải thích sai nào phát sinh từ việc sử dụng bản dịch này.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->