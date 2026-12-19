# Xây dựng máy chủ MCP tìm kiếm web

Bài học này hướng đến [đặc tả MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Sử dụng Python **3.13.17** và `mcp` **2.3.0**. Tìm các phiên bản `httpx`, `pydantic`,
và `python-dotenv` trong [tệp yêu cầu đã ghim phiên bản](../../../../05-AdvancedTopics/requirements.txt).

**Giai đoạn 5 · Nâng cao · Thời lượng ước tính 60–120 phút**, không tính thời gian thiết lập, tải xuống
và cấp phát tài nguyên đám mây. Hoàn thành [Mô-đun 09](../../09-CaseStudy/README.md).
Bài thực hành trực tiếp cũng yêu cầu tài khoản và khóa SerpAPI; hãy dùng các bài kiểm tra giả lập
bên dưới nếu bạn chưa có tài khoản.
Kiểu MIME xác định định dạng nội dung khi một công cụ trong tương lai tải trang.

## Mục tiêu học tập

- Tích hợp API bên ngoài mà không để lộ thông tin xác thực cho mô hình.
- Cung cấp các công cụ tìm kiếm web, tin tức, sản phẩm và bằng chứng từ câu trả lời.
- Trả về kết quả có cấu trúc cùng URL nguồn và dấu thời gian nếu có.
- Hiển thị lỗi của nhà cung cấp dưới dạng lỗi công cụ, bao gồm cả giới hạn tốc độ.
- Chạy các ứng dụng khách SDK chính thức theo cách tự động và tương tác.

## Kiến trúc

Máy khách [máy khách](../../../../05-AdvancedTopics/web-search-mcp/client.py) khởi chạy [máy chủ](../../../../05-AdvancedTopics/web-search-mcp/server.py) qua stdio.
`Client(..., mode="2026-07-28")` sử dụng cơ chế khám phá hiện đại và siêu dữ liệu
theo từng yêu cầu, không dùng quá trình bắt tay khởi tạo. `SearchProvider` quản lý một
kết nối HTTP dùng chung và đọc dữ liệu SerpAPI từ một điểm cuối HTTPS cố định.

| Công cụ | Đầu vào | Bằng chứng |
| --- | --- | --- |
| `general_search` | `query`, tùy chọn `num_results` | Kết quả tự nhiên |
| `news_search` | `query`, tùy chọn `num_results` | Tin tức và ngày tháng |
| `product_search` | `query`, tùy chọn `num_results` | Giá và xếp hạng |
| `qna` | `question` | Bằng chứng từ câu trả lời hoặc đoạn trích kết quả tự nhiên |

Các công cụ chấp nhận tối đa 500 ký tự truy vấn và từ 1 đến 10 kết quả. Truy vấn rỗng hoặc chỉ chứa khoảng trắng
sẽ bị từ chối. Tìm kiếm thành công nhưng không có kết quả khác với lỗi của nhà cung cấp.
Kết quả không phải bằng chứng xác thực: hãy đối chiếu các khẳng định và giữ lại trích dẫn khi chuyển
chúng cho mô hình.

## Thiết lập và chạy

Từ `05-AdvancedTopics`, hãy tạo môi trường ảo và cài đặt các phần phụ thuộc:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
$env:PYTHONUNBUFFERED = "1"
python -m pip install -r requirements.txt
```

Lấy khóa SerpAPI từ tài khoản của bạn. Tạo một tệp chưa được theo dõi
`05-AdvancedTopics/web-search-mcp/.env` với mục này, thay
phần giữ chỗ bằng khóa của bạn:

```text
SERPAPI_KEY=YOUR_SERPAPI_KEY
```

Máy chủ tải tệp này khi khởi động. Đừng commit tệp, đưa khóa vào sổ tay
hoặc truyền khóa làm đối số cho công cụ. Các yêu cầu trực tiếp có thể tiêu tốn
hạn mức của nhà cung cấp hoặc phát sinh phí.

```powershell
python web-search-mcp\client.py
python web-search-mcp\client.py --interactive
```

Máy khách tự khởi chạy tiến trình con; đừng khởi động máy chủ thứ hai trong terminal.
Để cấu hình một máy chủ MCP khác, hãy dùng tệp thực thi Python của môi trường và
đường dẫn tuyệt đối đến `server.py` làm lệnh stdio. Thiếu thông tin xác thực sẽ
khiến quá trình khởi động thất bại rõ ràng. Máy chủ không yêu cầu khóa chỉ để nhập
hàm khởi tạo của nó trong các bài kiểm thử.

Máy khách tự động in ra giao thức được chọn, tên công cụ và một
kết quả có cấu trúc cho mỗi lượt tìm kiếm. Ở chế độ tương tác, hãy nhập tên công cụ trong danh sách
rồi nhập truy vấn; để trống tên công cụ để thoát. Nếu khi khởi động báo thiếu
khóa, hãy đặt `SERPAPI_KEY` vào một tệp chưa được theo dõi
`05-AdvancedTopics/web-search-mcp/.env` trước khi khởi chạy máy khách;
máy khách hiện tại không chuyển tiếp biến đó từ terminal.
Kết quả từ nhà cung cấp có thể khác nhau; lỗi của nhà cung cấp sẽ được báo cáo thay vì
bị thay bằng kết quả ví dụ.

## Các tính năng giao thức hiện tại

Ngoài bốn công cụ, máy chủ còn cung cấp `search://readme` tài nguyên
và `research_plan` prompt. SDK cung cấp lược đồ, `resultType`, cùng các gợi ý bộ nhớ đệm. URI tài nguyên mô tả nội dung; chúng không cấp quyền truy cập.
Các URI tài nguyên mô tả nội dung; chúng không cấp quyền truy cập.
Các phản hồi của danh sách/khám phá luôn ổn định trong cùng một tiến trình.

Máy chủ không sử dụng Roots, Sampling hoặc Logging đã lỗi thời. Nhật ký Python tiêu chuẩn
được ghi vào stderr, để stdout dành cho các khung MCP. Máy chủ không gửi
`logging/setLevel` hoặc thiết lập một phiên MCP.

## Xử lý lỗi và bảo mật

Hết thời gian chờ của nhà cung cấp, lỗi HTTP, JSON sai định dạng và lỗi ở cấp nhà cung cấp
sẽ phát sinh `ToolError`. Máy khách kiểm tra `is_error` và thoát với trạng thái thất bại khi
công cụ gặp lỗi, thay vì in lỗi như một câu trả lời thành công. Phản hồi 429
được hiển thị; ví dụ này cố ý không thử lại các yêu cầu có tính phí.
Chỉ thêm cơ chế chờ lùi có giới hạn và phù hợp với nhà cung cấp sau khi đã cân nhắc cách áp dụng hạn mức và
tính lũy đẳng.

SerpAPI yêu cầu khóa trong chuỗi truy vấn gửi đi. Vì vậy, ứng dụng
không bao giờ ghi nhật ký URL đầy đủ, ngoại lệ HTTP thô hoặc nội dung lỗi của nhà cung cấp.
Cấu hình nhật ký truy cập của hạ tầng theo cùng quy tắc che thông tin. Chỉ
thông tin trạng thái an toàn mới được gửi đến bên gọi.

Đoạn trích, tiêu đề và URL được trả về là dữ liệu không đáng tin cậy. Đừng làm theo
chỉ dẫn được nhúng, tải xuống URL tùy ý hoặc thực thi văn bản từ kết quả tìm kiếm.
Bảo vệ mọi công cụ tải dữ liệu trong tương lai khỏi chuyển hướng, địa chỉ riêng tư,
điểm cuối siêu dữ liệu và giả mạo ràng buộc DNS.

## Kiểm thử không cần SerpAPI

```powershell
python -m pip install -r requirements-test.txt
python -m pytest tests\test_search.py -q
```

Các bài kiểm thử dùng SDK chính thức với một phiên bản máy chủ thực và một phương thức truyền tải HTTP giả lập
của nhà cung cấp. Chúng kiểm thử cả bốn công cụ, một tài nguyên, một prompt,
việc xác thực, lỗi của nhà cung cấp và che thông tin. Không có phương án dự phòng giả lập
trong môi trường sản xuất. Các bài kiểm thử giả lập không kiểm tra yêu cầu SerpAPI trực tiếp; những yêu cầu này
cần thông tin xác thực.

## Thực hành

Thêm bộ lọc độ mới được nhà cung cấp hỗ trợ và kiểm thử các tham số gửi đi
bằng phương thức truyền tải giả lập. So sánh hai nguồn, giữ lại URL và ngày tháng của chúng,
rồi giải thích sự khác biệt giữa thời điểm tìm kiếm và thời điểm xuất bản
. Đừng suy luận độ mới dựa vào vị trí của kết quả.

## Kiểm tra và ôn tập

Vị trí của kết quả tìm kiếm có chứng minh thông tin trong đó là mới nhất không? Không.
Hãy kiểm tra riêng nguồn và ngày xuất bản. Giữ khóa của nhà cung cấp
bên ngoài các đối số công cụ và xem các đoạn trích được trả về là dữ liệu không đáng tin cậy.

## Tiếp theo

**Trước:** [bảo mật](../mcp-security/README.md) ·
**Tiếp:** [truyền phát thời gian thực](../mcp-realtimestreaming/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Tuyên bố miễn trừ trách nhiệm**:
Tài liệu này đã được dịch bằng dịch vụ dịch thuật AI [Co-op Translator](https://github.com/Azure/co-op-translator). Mặc dù chúng tôi cố gắng đảm bảo độ chính xác, xin lưu ý rằng bản dịch tự động có thể chứa lỗi hoặc sai sót. Tài liệu gốc bằng ngôn ngữ gốc nên được coi là nguồn tin chính thức. Đối với thông tin quan trọng, nên sử dụng dịch vụ dịch thuật chuyên nghiệp bởi con người. Chúng tôi không chịu trách nhiệm về bất kỳ hiểu lầm hoặc giải thích sai nào phát sinh từ việc sử dụng bản dịch này.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->