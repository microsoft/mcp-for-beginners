# Lập luận đối kháng đa tác tử với MCP

Bài học này hướng đến [đặc tả MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Sử dụng Python **3.13.17**, `mcp` **2.3.0**, và `openai` **3.44.0**, được ghim phiên bản trong
[requirements.txt](../../../../05-AdvancedTopics/requirements.txt).

**Giai đoạn 5 · Nâng cao · Ước tính 60–120 phút**, không tính thời gian thiết lập, tải xuống
và cấp phát tài nguyên đám mây. Hãy hoàn thành [Mô-đun 09](../../09-CaseStudy/README.md)
và chuẩn bị [môi trường kiểm thử cục bộ](../README.md#run-and-validate).
Ở đây, đối kháng có nghĩa là các tác tử chủ động xem xét những lập luận đối lập;
điều đó không cho phép chúng vượt qua các biện pháp bảo vệ công cụ.
Đường cơ sở là một phương pháp dùng để so sánh, chẳng hạn như trả lời cùng một câu hỏi
bằng một tác tử, để bạn đánh giá cuộc tranh luận dựa trên đó.

## Mục tiêu học tập

- Giao cho các tác tử độc lập những vai trò lập luận đối lập dựa trên bằng chứng MCP dùng chung.
- Bảo toàn nguồn gốc dữ liệu, đồng thời giữ riêng cuộc hội thoại của từng tác tử.
- Thêm một bước thẩm định có giới hạn để báo cáo mức độ bất định.
- Phân biệt sự đồng thuận trong tranh luận với tính đúng đắn và thực thi chính sách công cụ tập trung.

## Khám phá ví dụ

Hàm [debate](../../../../05-AdvancedTopics/samples/debate.py) sử dụng SDK hiện tại của nhà cung cấp và một
MCP chính thức `Client`. Hàm này truy xuất cùng một bằng chứng chỉ đọc thông qua
`route_query`, rồi gửi bằng chứng đó đến hai lệnh gọi Responses độc lập:

| Vai trò | Chỉ dẫn |
| --- | --- |
| Ủng hộ | Lập luận ủng hộ nhận định, trích dẫn nguồn và nêu rõ điểm chưa chắc chắn |
| Phản đối | Lập luận phản đối nhận định bằng cùng một bằng chứng |
| Thẩm định | So sánh cả hai lập luận với bằng chứng; đồng thuận không phải là bằng chứng |

`asyncio.TaskGroup` giới hạn hai tác vụ lập luận chạy song song và hủy tác vụ
còn lại nếu một tác vụ thất bại. Một lệnh gọi riêng thứ ba đến nhà cung cấp sẽ thẩm định kết quả.
Mỗi lập luận có giới hạn đầu ra 400 token; phần thẩm định có giới hạn 500 token.
Không có việc tạo tác tử đệ quy hay vòng lặp tranh luận không giới hạn.

Bằng chứng đến từ fixture tổng hợp được khai báo rõ ràng trong
[advanced_server.py](../../../../05-AdvancedTopics/samples/advanced_server.py). Fixture này không được trình bày như
thông tin thời tiết trực tiếp hay phương án thay thế khi nhà cung cấp gặp sự cố. Với bài
thực hành nghiên cứu trực tiếp, hãy chủ động thay fixture bằng
[máy chủ tìm kiếm đã được kiểm thử](../web-search-mcp/README.md), đồng thời giữ lại URL và ngày tháng.

## Chạy và kiểm thử

Từ `05-AdvancedTopics`:

```powershell
python -m pytest tests\test_providers.py -q
```

Bài kiểm thử gọi `debate` bằng một ứng dụng MCP hiện đại thực sự và một nhà cung cấp được giả lập.
Bài kiểm thử xác minh bằng chứng dùng chung, các vai trò đối lập, những lệnh gọi riêng biệt,
đầu vào cho bước thẩm định, giới hạn đầu ra và cách xử lý lỗi. Cầu nối
[Foundry](../mcp-foundry-agent-integration/README.md) cung cấp khuôn mẫu
triển khai và thông tin xác thực cho một ứng dụng máy chủ trực tiếp.

Để gọi hàm tranh luận từ máy chủ đó, hãy cung cấp ứng dụng khách nhà cung cấp đã cấu hình,
`Client(..., mode="2026-07-28")`, tên triển khai và một nhận định có giới hạn.
Không đưa thông tin xác thực của nhà cung cấp vào prompt hoặc đối số công cụ.
Các bài kiểm thử cục bộ không kiểm tra những cuộc tranh luận trực tiếp với mô hình hoặc xác lập rằng
chất lượng được cải thiện hay cách tính phí đám mây sẽ diễn ra như thế nào. Để đánh giá những điều đó cần có thông tin xác thực
và một tập dữ liệu đánh giá.

## Giới hạn và an toàn

Hai tác tử có thể cùng chia sẻ một tiền đề sai. Người thẩm định có thể ưu tiên văn phong trôi chảy
hơn bằng chứng. Hãy đánh giá phương pháp này so với đường cơ sở một tác tử bằng cách dùng
các câu hỏi có đáp án xác định, kiểm tra trích dẫn và đánh giá của con người. Hãy đo lường cả
độ trễ và chi phí phát sinh, bên cạnh tỷ lệ lỗi.

Quyền truy cập công cụ vẫn là quyết định chính sách của ứng dụng máy chủ/máy chủ. Các vai trò đối lập không cấp
quyền thực thi mã, truy cập tài nguyên riêng tư hay bỏ qua các bước phê duyệt.
Ví dụ này cố ý không cung cấp công cụ thực thi mã tùy ý.
Văn bản được truy xuất vẫn là dữ liệu không đáng tin cậy, kể cả khi cả hai tác tử đều trích dẫn nó.

MCP không có phiên giao thức tự động chia sẻ lịch sử giữa các tác tử. Hàm này
gửi một gói bằng chứng tường minh đến các lệnh gọi nhà cung cấp riêng biệt.
Nếu lưu lại kết quả tranh luận, hãy liên kết mã tham chiếu với chủ thể đã xác thực,
giới hạn thời gian lưu trữ và xác thực lại khi đọc.

## Bài tập

Tạo một tập đánh giá nhỏ gồm các nhận định mơ hồ và sai. So sánh kết quả của
phương pháp một tác tử, tranh luận và con người thẩm định. Thêm trường hợp nhà cung cấp gặp lỗi
và xác nhận rằng ứng dụng báo lỗi thay vì tự tạo ra một
lập luận hoặc tuyên bố có sự đồng thuận.

## Kiểm tra và ôn tập

Nếu cả hai tác tử đồng ý, điều đó có chứng minh nhận định là đúng không? Không. Chúng có thể cùng chia sẻ một tiền đề sai
hoặc bằng chứng gây hiểu lầm. Hãy kiểm tra độc lập các nguồn và so sánh cuộc tranh luận
với đường cơ sở; máy chủ vẫn thực thi cùng các quyền hạn đối với công cụ.

## Tiếp theo

**Trước:** [các tính năng giao thức](../mcp-protocol-features/README.md) ·
**Tiếp:** quay lại [mục lục chủ đề nâng cao](../README.md) để chọn một chủ đề khác.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Tuyên bố miễn trừ trách nhiệm**:
Tài liệu này đã được dịch bằng dịch vụ dịch thuật AI [Co-op Translator](https://github.com/Azure/co-op-translator). Mặc dù chúng tôi cố gắng đảm bảo độ chính xác, xin lưu ý rằng bản dịch tự động có thể chứa lỗi hoặc sai sót. Tài liệu gốc bằng ngôn ngữ gốc nên được coi là nguồn tin chính thức. Đối với thông tin quan trọng, nên sử dụng dịch vụ dịch thuật chuyên nghiệp bởi con người. Chúng tôi không chịu trách nhiệm về bất kỳ hiểu lầm hoặc giải thích sai nào phát sinh từ việc sử dụng bản dịch này.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->