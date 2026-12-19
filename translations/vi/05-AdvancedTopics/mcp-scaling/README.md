# Mở rộng ứng dụng MCP không trạng thái

Bài học này sử dụng [đặc tả MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Các ví dụ có thể chạy được sử dụng Python **3.13.17**, `mcp` **2.3.0**, và các
[phụ thuộc được ghim phiên bản của mô-đun](../../../../05-AdvancedTopics/requirements.txt).

**Giai đoạn 5 · Nâng cao · Ước tính 60–120 phút**, không tính thời gian thiết lập, tải xuống
và cấp phát tài nguyên đám mây. Hãy hoàn thành [Mô-đun 09](../../09-CaseStudy/README.md)
và chuẩn bị [môi trường kiểm thử cục bộ](../README.md#run-and-validate).
Mở rộng quy mô bằng cách bổ sung tài nguyên hoặc bản sao dịch vụ (bản sao).
Ví dụ: độ trễ p95 là thời gian phản hồi mà 95% số
yêu cầu được đo hoàn tất trong khoảng thời gian đó hoặc ngắn hơn.
Thời gian tồn tại (TTL) là khoảng thời gian có thể tái sử dụng kết quả đã lưu trong bộ nhớ đệm.
Một thao tác có tính lũy đẳng có thể được lặp lại mà không gây thêm tác động.
Sự kiện do máy chủ gửi (SSE) truyền các sự kiện của máy chủ qua HTTP. JSON-RPC là
định dạng thông điệp dùng cho các yêu cầu và phản hồi.

## Mục tiêu học tập

- Mở rộng quy mô các bản sao mà không phụ thuộc vào trạng thái kết nối MCP.
- Giới hạn CPU, I/O, mức độ đồng thời và chi phí nhà cung cấp.
- Sử dụng gợi ý bộ nhớ đệm mà không vượt qua ranh giới phân quyền.
- Thiết kế cách xử lý lỗi và đo thông lượng cùng độ trễ ở đuôi phân phối.

## Bắt đầu từ giao thức thực tế

Sử dụng [http_server.py](../../../../05-AdvancedTopics/samples/http_server.py). Ứng dụng này cung cấp một công cụ số học
sử dụng Streamable HTTP và
chỉ liên kết với loopback, đồng thời kiểm tra Host và Origin.

Từ `05-AdvancedTopics`:

```powershell
python samples\http_server.py
```

Máy chủ lắng nghe trên `http://127.0.0.1:8000` và tiếp tục chạy cho đến khi bạn
nhấn Ctrl+C. Chỉ riêng việc một tiến trình đang chạy không chứng minh được khả năng mở rộng. Nếu
cổng đang được sử dụng, hãy dừng dịch vụ cục bộ kia hoặc chọn một cổng còn trống trong
bản sao của ví dụ rồi thử lại.

Đây là một bộ dữ liệu giả lập **cục bộ công khai**, không phải một bản triển khai đã xác thực.
Đối với khối lượng công việc được bảo vệ, hãy bắt đầu từ
[ví dụ OAuth](../mcp-oauth2-demo/README.md) và xem xét
[các yêu cầu bảo mật](../mcp-security/README.md) trước khi đưa dịch vụ ra bên ngoài.

## Mở rộng theo chiều ngang và chiều dọc

Mỗi yêu cầu hiện tại mang theo phiên bản giao thức và các khả năng của máy khách;
không có bắt tay khởi tạo hay `Mcp-Session-Id`. Các bản sao
không trạng thái có thể xử lý các yêu cầu độc lập. Việc khám phá không tạo ra phiên gắn kết,
và danh sách danh mục không thay đổi theo kết nối.

Lưu trạng thái ứng dụng trong một dịch vụ dùng chung có phân quyền, được tham chiếu bằng
các mã định danh tường minh do máy chủ cấp. Bộ dữ liệu giả lập
[ngữ cảnh](../../../../05-AdvancedTopics/samples/advanced_server.py) cố ý lưu các mã định danh
có thời hạn ngắn trong một tiến trình: nó minh họa quyền sở hữu và thời hạn hết hiệu lực,
**chứ** không phải một kho lưu trữ phân tán. Nếu đưa nó ra sau bộ cân bằng tải mà không
thay thế kho lưu trữ đó, các mã định danh sẽ không khả dụng trên những bản sao khác.

Để mở rộng theo chiều dọc, hãy tái sử dụng kết nối nhà cung cấp, làm cho I/O có khả năng hủy,
tránh chặn vòng lặp sự kiện và giới hạn khối lượng công việc mỗi lần gọi. Máy chủ tìm kiếm
tái sử dụng một máy khách HTTP; `stream_observations` chỉ chấp nhận từ 1 đến 10 bản ghi.
Hãy dùng một nhóm worker có giới hạn cho các tác vụ nặng về CPU thay vì tạo
số lượng tác vụ không giới hạn.

## Bộ nhớ đệm

Hoạt động khám phá, danh sách và đọc tài nguyên có kèm `ttlMs` và `cacheScope`.
Tuân thủ TTL bằng không và phân biệt dữ liệu bộ nhớ đệm công khai với dữ liệu riêng tư.
Khóa bộ nhớ đệm cho nội dung được bảo vệ phải bao gồm ngữ cảnh phân quyền và
các tham số liên quan; chỉ dùng URI chung là chưa đủ.

Trả về các công cụ theo thứ tự ổn định và chủ động làm mất hiệu lực dữ liệu đã lưu trong bộ nhớ đệm.
Không bao giờ lưu thời gian chờ của dịch vụ thượng nguồn hoặc lỗi phân quyền thành kết quả rỗng
nhưng thành công. Tuân thủ yêu cầu về độ mới dữ liệu và giấy phép của nhà cung cấp.

## Độ tin cậy và khả năng quan sát

Đặt thời hạn cho toàn bộ quá trình và thời gian chờ cho từng nhà cung cấp. Giới hạn số lần thử lại, thêm độ lệch ngẫu nhiên
khi thích hợp và yêu cầu tính lũy đẳng ở cấp ứng dụng đối với các tác động phụ được thử lại. Một phản hồi bị ngắt kết nối không chứng minh rằng thao tác đã không chạy.
Việc phản hồi bị ngắt kết nối không chứng minh rằng thao tác đã không chạy.
Mã sự kiện SSE và `Last-Event-ID` việc gửi lại không thuộc giao thức truyền tải
hiện tại; hãy gửi lại một yêu cầu phù hợp với ID JSON-RPC mới.

Đo tốc độ yêu cầu, tỷ lệ lỗi, độ dài hàng đợi, mức sử dụng tài nguyên và độ trễ p50/p95/p99
Giữ token và dữ liệu công cụ riêng tư ngoài dữ liệu đo lường từ xa. Phân biệt
lỗi tiếp nhận, lỗi nhà cung cấp và lỗi giao thức.

## Kiểm thử và bằng chứng

```powershell
python -m pytest tests\test_advanced.py tests\test_search.py -q
```

Đây là các kiểm tra chức năng, không phải phép đo chuẩn năng lực. Hãy thiết kế bài kiểm thử tải
với khối lượng công việc cố định, giới hạn mức đồng thời, độ trễ mục tiêu và ngân sách lỗi.
Chạy thử trên hai bản sao được bảo vệ cùng một kho lưu trữ ngữ cảnh dùng chung. Các kiểm tra
cục bộ không xác lập được tải phân tán, khả năng tự động mở rộng hay chuyển đổi dự phòng trên đám mây; những điều đó
cần một bản triển khai đã được cấp phát tài nguyên và các phép đo.

## Kiểm tra và ôn tập

Hai bản sao có thể dùng chung các mã định danh ngữ cảnh của bộ dữ liệu giả lập này một cách an toàn như hiện tại không? Không.
Các mã định danh được lưu trong một tiến trình. Bản triển khai nhiều bản sao cần một
kho lưu trữ dùng chung có phân quyền, kiểm tra mỗi lần sử dụng và đo lường năng lực thay vì
giả định rằng các kiểm thử chức năng đã xác lập được mục tiêu thông lượng.

## Tiếp theo

**Trước đó:** [gọi trực tiếp một mô hình](../mcp-sampling/README.md) ·
**Tiếp theo:** [bảo mật](../mcp-security/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Tuyên bố miễn trừ trách nhiệm**:
Tài liệu này đã được dịch bằng dịch vụ dịch thuật AI [Co-op Translator](https://github.com/Azure/co-op-translator). Mặc dù chúng tôi cố gắng đảm bảo độ chính xác, xin lưu ý rằng bản dịch tự động có thể chứa lỗi hoặc sai sót. Tài liệu gốc bằng ngôn ngữ gốc nên được coi là nguồn tin chính thức. Đối với thông tin quan trọng, nên sử dụng dịch vụ dịch thuật chuyên nghiệp bởi con người. Chúng tôi không chịu trách nhiệm về bất kỳ hiểu lầm hoặc giải thích sai nào phát sinh từ việc sử dụng bản dịch này.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->