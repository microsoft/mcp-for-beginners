# Thiết kế tìm kiếm thời gian thực nhận biết ngữ cảnh

Bài học này hướng đến [đặc tả MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Sử dụng Python **3.13.17** và `mcp` **2.3.0**. Tìm `httpx` phiên bản trong
[requirements.txt](../../../../05-AdvancedTopics/requirements.txt).

**Giai đoạn 5 · Nâng cao · Ước tính 60–120 phút**, không bao gồm thiết lập, tải xuống,
và cấp phát tài nguyên đám mây. Hoàn thành [Mô-đun 09](../../09-CaseStudy/README.md)
và [bài học tìm kiếm web](../web-search-mcp/README.md). Tìm kiếm trực tiếp yêu cầu
tài khoản SerpAPI; các bài kiểm thử giả lập thì không.
Xếp hạng ngữ nghĩa so sánh ý nghĩa; xếp hạng kết hợp phối hợp ngữ nghĩa và
các tín hiệu dựa trên từ khóa.
Giả mạo yêu cầu phía máy chủ (SSRF) khiến máy chủ truy xuất một
đích mạng ngoài dự kiến.

## Mục tiêu học tập

- Kết nối một nhà cung cấp dịch vụ tìm kiếm thông qua các công cụ MCP hiện hành.
- Phân biệt thời điểm truy vấn, thời điểm xuất bản, độ trễ lập chỉ mục và mức độ uy tín của nguồn.
- Xây dựng các lượt tìm kiếm theo từng giai đoạn, nhận biết ngữ cảnh và có đầu vào rõ ràng.
- Đánh giá độ trễ, phạm vi bao phủ, nguồn gốc, chi phí và khả năng chống tiêm nhiễm.

## Chạy ví dụ

Sử dụng [máy chủ tìm kiếm web](../../../../05-AdvancedTopics/web-search-mcp/server.py) và
[ứng dụng khách](../../../../05-AdvancedTopics/web-search-mcp/client.py) thay thế. Chúng hỗ trợ truy xuất tổng quát, tin tức,
sản phẩm và bằng chứng cho câu trả lời thông qua SerpAPI, đồng thời sử dụng các cơ chế
khám phá hiện đại và SDK MCP chính thức.

Làm theo [hướng dẫn thiết lập tìm kiếm](../web-search-mcp/README.md) để cung cấp khóa của nhà cung cấp
mà không đưa khóa vào kho mã. Từ `05-AdvancedTopics`:

```powershell
python web-search-mcp\client.py --interactive
```

Máy chủ chủ sẽ khởi chạy máy chủ stdio của riêng mình. Nó không gọi `initialize()` hoặc
giả vờ rằng một phiên giao thức MCP lưu trữ ngữ cảnh nghiên cứu của người dùng.

## Quy trình tìm kiếm

Bắt đầu bằng câu hỏi của người dùng và các ràng buộc rõ ràng, chẳng hạn như chủ đề, khoảng
thời gian và loại nguồn được chấp nhận. Gọi công cụ tìm kiếm phù hợp trong danh sách cho phép,
kiểm tra bằng chứng trả về và chỉ gửi truy vấn đã tinh chỉnh khi
tập kết quả đầu tiên còn thiếu một thông tin cụ thể.

Lưu lại truy vấn, thời điểm truy xuất, URL nguồn, ngày xuất bản nếu có
và luận điểm mà mỗi nguồn hỗ trợ. Thứ tự kết quả tìm kiếm không chứng minh
được độ mới hay tính chính xác. Nếu thiếu ngày, hãy giữ nguyên là chưa biết, đừng
thay bằng thời điểm truy xuất. Hộp trả lời của nhà cung cấp là bằng chứng,
không phải câu trả lời cuối cùng đã được xác minh độc lập.

Để lưu trạng thái nghiên cứu giữa các lần gọi, hãy dùng đối số tường minh hoặc một
[mã tham chiếu được ủy quyền](../mcp-root-contexts/README.md). Chỉ lưu tùy chọn
khi có sự đồng ý và chính sách lưu giữ phù hợp; bản thân MCP không học từ
người dùng hay duy trì hồ sơ cá nhân.

## Hiệu năng và tìm kiếm liên kết

Giới hạn độ dài truy vấn, số kết quả, thời gian chờ yêu cầu và tổng số lượt
tinh chỉnh. Tái sử dụng kết nối tới nhà cung cấp và thông báo lỗi hạn mức
thay vì âm thầm thay bằng dữ liệu cũ. Nếu thêm bộ nhớ đệm, hãy đưa
tham số truy vấn, chính sách độ mới và quyền của bên gọi vào khóa bộ nhớ đệm.

Tìm kiếm liên kết cần chuẩn hóa và loại bỏ trùng lặp theo nguồn chuẩn,
không chỉ đơn thuần nối thứ hạng từ các nhà cung cấp. Giữ lại danh tính nhà cung cấp và
dấu thời gian. Nếu một nhà cung cấp chậm hoặc lỗi, hãy báo phần phạm vi bao phủ bị thiếu;
đừng thay thế bằng bằng chứng bịa đặt.

Đánh giá xếp hạng ngữ nghĩa hoặc kết hợp trên các câu hỏi đã gán nhãn, bao gồm cả
các mẫu âm tính khó. So sánh độ bao phủ, tính chính xác của trích dẫn, độ mới, độ trễ
và chi phí. Kiểm thử quy trình nhiều giai đoạn trên cùng một tập dữ liệu cố định để mỗi
lượt tìm kiếm bổ sung đều xứng đáng với độ phức tạp của nó.

## Ranh giới tin cậy

Coi các đoạn trích và trang được liên kết là nội dung không đáng tin cậy, kể cả những chỉ dẫn
yêu cầu tác tử bỏ qua chính sách. Máy chủ tìm kiếm chỉ truy vấn một điểm cuối nhà cung cấp cố định;
nó không truy xuất các URL kết quả tùy ý. Nếu thêm công cụ truy xuất trang, hãy thực thi chính sách về
kích thước, MIME, chuyển hướng, DNS và đích mạng
để ngăn SSRF.

Không bao giờ ghi nhật ký khóa nhà cung cấp, URL yêu cầu hoàn chỉnh có chứa thông tin xác thực hoặc
ngoại lệ thô từ nhà cung cấp. Không gửi tài liệu riêng tư của người dùng cho nhà cung cấp dịch vụ tìm kiếm
nếu chưa được ủy quyền rõ ràng.

## Thực hành và bằng chứng

```powershell
python -m pytest tests\test_search.py -q
```

Các bài kiểm thử với nhà cung cấp giả lập kiểm thử mọi công cụ tìm kiếm thông qua một ứng dụng khách MCP
thực, bao gồm giới hạn, phản hồi sai định dạng, thời gian chờ, giới hạn tốc độ và
che thông tin nhạy cảm. Các bài kiểm thử này không xác nhận kết quả SerpAPI trực tiếp hoặc thứ hạng
và độ mới trong thực tế. Hãy đánh giá những yếu tố đó bằng thông tin xác thực và một tập đánh giá.

Thêm bộ lọc ngày đã được kiểm thử, tiến hành điều tra hai giai đoạn và trích dẫn hai
nguồn độc lập. Giải thích những luận điểm nào vẫn chưa chắc chắn ngay cả sau khi
gọi công cụ thành công.

## Kiểm tra và tóm tắt

Dấu thời gian truy xuất có thể thay thế ngày xuất bản bị thiếu không? Không. Ghi
ngày xuất bản là chưa biết và giữ nguyên URL nguồn. Các bài kiểm thử giả lập
kiểm thử ranh giới tìm kiếm MCP, chứ không kiểm tra độ mới của kết quả trực tiếp.

## Tiếp theo là gì

**Trước:** [truyền phát thời gian thực](../mcp-realtimestreaming/README.md) ·
**Tiếp theo:** [tích hợp tác tử Foundry](../mcp-foundry-agent-integration/README.md).
Để ôn lại về ủy quyền, hãy xem lại [Entra ID giai đoạn 3](../mcp-security-entra/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Tuyên bố miễn trừ trách nhiệm**:
Tài liệu này đã được dịch bằng dịch vụ dịch thuật AI [Co-op Translator](https://github.com/Azure/co-op-translator). Mặc dù chúng tôi cố gắng đảm bảo độ chính xác, xin lưu ý rằng bản dịch tự động có thể chứa lỗi hoặc sai sót. Tài liệu gốc bằng ngôn ngữ gốc nên được coi là nguồn tin chính thức. Đối với thông tin quan trọng, nên sử dụng dịch vụ dịch thuật chuyên nghiệp bởi con người. Chúng tôi không chịu trách nhiệm về bất kỳ hiểu lầm hoặc giải thích sai nào phát sinh từ việc sử dụng bản dịch này.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->