# Điều chỉnh một phương thức truyền tải mà không thay đổi MCP

Bài học này hướng đến [đặc tả MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Dùng Python **3.13.17** và `mcp` SDK **2.3.0**, được ghim phiên bản trong
[requirements.txt](../../../../05-AdvancedTopics/requirements.txt).

**Giai đoạn 5 · Nâng cao · Ước tính 60–120 phút**, không tính thời gian thiết lập, tải xuống
và cấp phát tài nguyên đám mây. Hoàn thành [Mô-đun 09](../../09-CaseStudy/README.md)
và chuẩn bị [môi trường kiểm thử cục bộ](../README.md#run-and-validate).
Phương thức truyền tải chuyển các thông điệp MCP giữa máy khách và máy chủ.
Thông điệp độc hại liên tục xử lý thất bại và cần có chính sách
xử lý rõ ràng, thay vì lặp lại vô hạn.
Một thao tác có tính lũy đẳng có thể được lặp lại mà không gây thêm tác động.
Sự kiện do máy chủ gửi (SSE) là cách để máy chủ gửi sự kiện qua HTTP.
JSON-RPC là định dạng thông điệp dùng cho các yêu cầu và phản hồi.
Yêu cầu nhiều lượt trao đổi (MRTR) cho phép máy chủ yêu cầu dữ liệu đầu vào trước khi máy khách
thử lại thao tác với phản hồi.

## Mục tiêu học tập

- Phân biệt JSON-RPC/với ngữ nghĩa MCP và cơ chế chuyển giao của phương thức truyền tải.
- Triển khai hàng đợi có giới hạn, đối chiếu phản hồi và dọn dẹp khi hủy.
- Giữ nguyên siêu dữ liệu theo từng yêu cầu và hành vi khám phá hiện tại.
- Đánh giá các thiết kế Event Grid/và Event Hubs mà không tự đặt ra giao diện SDK.
- Ưu tiên các phương thức truyền tải tiêu chuẩn khi cần kết nối với máy khách có khả năng tương tác.

## Chạy ví dụ

Bản [truyền tải hàng đợi](../../../../05-AdvancedTopics/samples/queue_transport.py) minh họa
ranh giới của bộ điều hợp. Nó sử dụng các `Server` lệnh gọi lại cấp thấp công khai,
luồng bộ nhớ của SDK chính thức và `ClientSession`.

Từ `05-AdvancedTopics`:

```powershell
python samples\queue_transport.py
python -m pytest tests\test_advanced.py -q
```

Ví dụ hàng đợi liệt kê một `echo` công cụ và in ra `Bounded queue transport`.
Các bài kiểm thử báo cáo tóm tắt/đạt/trượt. Nếu `mcp` không thể nhập, hãy kích hoạt
môi trường từ [phần thiết lập mô-đun](../README.md#run-and-validate).

Hai hàng đợi giới hạn, mỗi hàng đợi chứa một thông điệp, truyền `SessionMessage` các đối tượng giữa
máy khách và máy chủ. SDK xử lý ID yêu cầu, việc khám phá, siêu dữ liệu phiên bản,
lược đồ và phong bì phản hồi. Bộ điều hợp khởi chạy máy chủ trong một nhóm
tác vụ và hủy,/đồng thời chờ tác vụ kết thúc khi kết nối đóng. Việc xác thực tải trọng
giới hạn đầu vào echo ở mức 1.000 ký tự.

Đây là một **phương thức truyền tải hướng dẫn chạy trong cùng tiến trình,**, không phải định dạng truyền tải qua môi giới,
hàng đợi bền vững hay cơ chế ủy quyền phân tán. Nó không tuyên bố có khả năng
kết nối với Event Grid, Event Hubs, Kafka hoặc Pulsar. Bộ điều hợp mạng thực tế
phải tự tuần tự hóa và xác thực các khung dữ liệu, cũng như xác thực các đối tác.

## Giữ nguyên hợp đồng hiện tại

Mỗi yêu cầu đều tự chứa; việc khám phá không tạo phiên.
Dùng `server/discover`, phiên bản và khả năng của máy khách theo từng yêu cầu, cùng với
`resultType` trên kết quả. Các danh sách ổn định bao gồm gợi ý bộ nhớ đệm hiện tại. Giữ cho
danh tính thông điệp của phương thức truyền tải khác biệt với ID yêu cầu JSON-RPC.

Gửi thông báo tiến độ và chẩn đoán theo phạm vi yêu cầu cùng với
thao tác khởi phát. Trả về kết quả MRTR `input_required` và xử lý yêu cầu thử lại của
máy khách thay vì tự ý gọi RPC ngược. Xác thực mọi trạng thái tiếp nối và đừng suy
diễn quyền ủy quyền từ phân vùng hàng đợi.

Cơ chế chuyển giao ít nhất một lần của môi giới bền vững không khiến công cụ có tác dụng phụ
trở thành công cụ thực thi đúng một lần. Hãy xác định tính lũy đẳng ở cấp ứng dụng, khử trùng lặp,
thời gian lưu giữ có giới hạn, thời hạn, hủy và cách xử lý thông điệp độc hại. Việc gửi lại
sau một kết quả không chắc chắn không được âm thầm thực thi một thao tác tính phí hai lần.

## Phương án HTTP tiêu chuẩn

Mẫu [HTTP](../../../../05-AdvancedTopics/samples/http_server.py) sử dụng HTTP truyền tải dạng luồng chính thức
và kiểm tra Host vòng lặp cục bộ/Origin. Chạy mẫu này từ thư mục mô-đun:

```powershell
python samples\http_server.py
```

Các yêu cầu POST hiện tại mang theo `Mcp-Method` và `Mcp-Name` khi được yêu cầu.
`MCP-Protocol-Version` và siêu dữ liệu phần thân phải khớp nhau. Luồng GET, ID sự kiện SSE,
việc gửi lại `Last-Event-ID` và các tiêu đề phiên giao thức không thuộc phương thức truyền tải hiện tại. Thông báo thay đổi kéo dài
dùng luồng POST được bật chọn tham gia
`subscriptions/listen` luồng POST.

Máy chủ số học cục bộ cố ý không có xác thực và không chứa
dữ liệu được bảo vệ. Hãy dùng ví dụ [OAuth](../mcp-oauth2-demo/README.md) trước khi
thiết kế một triển khai từ xa có bảo vệ.

## Bài tập thiết kế Event Grid và Event Hubs

Giữ một điểm cuối MCP tiêu chuẩn ở rìa mạng và dùng môi giới phía sau một công cụ,
trừ khi cả máy khách lẫn máy chủ đều chủ ý triển khai cùng một phương thức truyền tải tùy chỉnh. Cách này
duy trì khả năng tương tác của máy khách và tách biệt ngữ nghĩa chuyển giao của môi giới
khỏi hành vi của giao thức.

Với Event Grid, hãy quyết định cách webhook xác nhận đã nhận riêng biệt với
việc hoàn tất công cụ, cách phát hiện sự kiện trùng lặp và nơi có thể
truy xuất phản hồi. Với Event Hubs, hãy xác định khóa phân vùng, điểm kiểm tra của bên tiêu thụ,
thứ tự và thời gian lưu giữ. Trong cả hai thiết kế, hãy dùng thông tin xác thực được quản lý, đặc quyền tối thiểu,
mã hóa, đo từ xa an toàn và ủy quyền theo từng thao tác.

Kiểm thử việc chuyển giao sai thứ tự, chuyển giao trùng lặp, thông điệp quá lớn,
hủy, yêu cầu hết hạn và phản hồi thất lạc. Đo độ trễ và độ sâu hàng đợi
trong điều kiện tải có giới hạn. Các bài kiểm thử của mẫu hàng đợi không chứng minh việc chuyển giao qua môi giới Azure đang hoạt động
, khả năng triển khai hay hiệu năng; những điều đó cần tài nguyên được cấp phát
và các bài kiểm thử riêng.

## Kiểm tra và ôn tập

Ví dụ hàng đợi chạy trong cùng tiến trình có cung cấp khả năng chuyển giao bền vững không? Không. Các hàng đợi có giới hạn của nó
minh họa việc trao đổi thông điệp và dọn dẹp trong một tiến trình. Bộ điều hợp phân tán
cần xác minh độc lập hành vi xác thực, chuyển giao và phát lại,
đồng thời giữ nguyên hợp đồng yêu cầu và phản hồi của MCP.

## Tài liệu tham khảo

- [Yêu cầu về phương thức truyền tải](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports)
- [HTTP truyền tải dạng luồng](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http)
- [Python SDK v2.3.0](https://github.com/modelcontextprotocol/python-sdk/tree/v2.3.0)

## Tiếp theo là gì

**Trước:** [kỹ thuật ngữ cảnh](../mcp-contextengineering/README.md) ·
**Tiếp theo:** [tính năng giao thức](../mcp-protocol-features/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Tuyên bố miễn trừ trách nhiệm**:
Tài liệu này đã được dịch bằng dịch vụ dịch thuật AI [Co-op Translator](https://github.com/Azure/co-op-translator). Mặc dù chúng tôi cố gắng đảm bảo độ chính xác, xin lưu ý rằng bản dịch tự động có thể chứa lỗi hoặc sai sót. Tài liệu gốc bằng ngôn ngữ gốc nên được coi là nguồn tin chính thức. Đối với thông tin quan trọng, nên sử dụng dịch vụ dịch thuật chuyên nghiệp bởi con người. Chúng tôi không chịu trách nhiệm về bất kỳ hiểu lầm hoặc giải thích sai nào phát sinh từ việc sử dụng bản dịch này.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->