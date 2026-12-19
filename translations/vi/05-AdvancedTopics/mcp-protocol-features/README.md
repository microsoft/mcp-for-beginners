# Các tính năng giao thức trong ứng dụng MCP không trạng thái

Bài học này hướng đến [đặc tả MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Tất cả ví dụ Python có thể thực thi đều dùng **3.13.17** và `mcp` SDK chính thức
**2.3.0**. Cài đặt [requirements-test.txt](../../../../05-AdvancedTopics/requirements-test.txt) cho
`pytest` **9.2.0** và bộ phụ thuộc được ghim phiên bản.

**Giai đoạn 5 · Nâng cao · Thời lượng ước tính 60–120 phút**, không bao gồm thiết lập, tải xuống,
và cấp phát tài nguyên đám mây. Hoàn thành [Module 09](../../09-CaseStudy/README.md),
rồi chuẩn bị [môi trường kiểm thử cục bộ](../README.md#run-and-validate).
Thời gian tồn tại (TTL) cho biết kết quả đã lưu trong bộ nhớ đệm có thể được dùng lại trong bao lâu.
JSON-RPC là định dạng thông điệp được dùng cho yêu cầu, phản hồi và lỗi.
Sự kiện do máy chủ gửi (SSE) truyền các sự kiện máy chủ qua HTTP.

## Mục tiêu học tập

- Khám phá các khả năng của máy chủ mà không cần bắt tay khởi tạo.
- Thử nghiệm công cụ, tài nguyên, mẫu tài nguyên và lời nhắc.
- Báo cáo tiến độ theo phạm vi yêu cầu và dọn dẹp công việc đã bị hủy.
- Hoàn tất một yêu cầu gồm nhiều lượt trao đổi (MRTR).
- Phân biệt lỗi giao thức với lỗi thực thi công cụ.
- Áp dụng các gợi ý bộ nhớ đệm, quy tắc ghi nhật ký và ranh giới phần mở rộng hiện hành.

## Chạy các ví dụ thực tế

Từ `05-AdvancedTopics`:

```powershell
python samples\advanced_client.py
python -m pytest tests\test_advanced.py -q
```

Mã nguồn của [máy chủ](../../../../05-AdvancedTopics/samples/advanced_server.py) và
[máy khách](../../../../05-AdvancedTopics/samples/advanced_client.py) có thể thực thi và là phần mã nguồn dùng cho bài học này
Bài học này. Máy khách khởi chạy một tiến trình con stdio thực sự bằng `sys.executable`,
dùng `Client(..., mode="2026-07-28")`và gọi các thao tác khám phá, liệt kê công cụ,
đọc tài nguyên, truy xuất lời nhắc và một công cụ yêu cầu cung cấp thông tin. Nó không gọi
`initialize()` hoặc quảng bá Roots, Sampling hay Logging.

Máy khách in ra `Protocol: 2026-07-28 complete`, danh sách công cụ, tài nguyên
và kết quả từ các công cụ brief và observation. Lệnh kiểm thử hiển thị bản tóm tắt
đạt/không đạt. Nếu `mcp` lệnh nhập
thất bại, hãy kích hoạt môi trường từ [phần thiết lập mô-đun](../README.md#run-and-validate) rồi chạy lại các lệnh.

## Khám phá và siêu dữ liệu yêu cầu

`server/discover` công bố các phiên bản được hỗ trợ, khả năng và thông tin nhận dạng máy chủ
. Mỗi yêu cầu mang phiên bản và khả năng của máy khách riêng
trong `_meta`; nên cung cấp thông tin nhận dạng máy khách. SDK
tự động điền các trường này. Khám phá không phải là một phiên đăng nhập đã xác thực hay sự
cấp quyền. Đừng coi siêu dữ liệu nhận dạng máy khách là bằng chứng về người gọi.

Máy khách gọi rõ ràng `client.session.send_discover("2026-07-28")`,
xác thực kết quả trả về `DiscoverResult`và áp dụng kết quả đó. Trong SDK 2.3.0, việc buộc dùng
chế độ hiện đại có thể điền sẵn dữ liệu khám phá tổng hợp; chỉ gọi
`session.discover()` sau đó không chứng minh rằng đã thực hiện dò tìm trên đường truyền.
Việc áp dụng kết quả thực tế cập nhật siêu dữ liệu cục bộ mà không tạo ra một
phiên giao thức.

Các kết quả thông thường thành công có `resultType: "complete"`. Các thao tác khám phá,
liệt kê, đọc tài nguyên và liệt kê mẫu tài nguyên cũng có `ttlMs`
và `cacheScope`. TTL bằng 0 nghĩa là không dùng lại dữ liệu theo thời hạn tươi mới. Dữ liệu riêng tư đã lưu trong bộ nhớ đệm
phải luôn được giới hạn trong phạm vi người gọi được phép truy cập, ngay cả khi URI tài nguyên trùng khớp.
Trả về thứ tự công cụ xác định được; không nhất thiết phải theo thứ tự bảng chữ cái.

## MRTR

Công cụ `prepare_brief` cần một lựa chọn đối tượng không nhạy cảm:

1. Máy khách gọi công cụ với một chủ đề.
2. Máy chủ kiểm tra khả năng yêu cầu cung cấp thông tin của máy khách rồi trả về một
   `InputRequiredResult` cùng với một yêu cầu `elicitation/create` và lược đồ đối tượng.
3. Máy khách thu thập đối tượng rồi gọi lại cùng công cụ với
   `inputResponses`, sử dụng ID yêu cầu JSON-RPC mới.
4. Máy chủ đọc `ctx.input_responses`, xác thực câu trả lời rồi trả về
   bản tóm lược đã hoàn tất.

Cấp độ cao `Client` xử lý việc gọi lại thông qua hàm callback. Bài kiểm thử cũng
dùng `client.session.call_tool(..., allow_input_required=True)` để kiểm tra
kết quả tạm thời và cung cấp câu trả lời một cách tường minh. Hàm trợ giúp kênh ngược cũ của SDK 2.3.0 được
`ctx.elicit()` cố ý **không** dùng trong máy chủ hiện đại
. Không thực hiện công việc có tác dụng phụ trước khi câu trả lời được xác thực.

Giá trị `requestState`mờ đục, nếu có, phải được gửi lại nguyên trạng. Hãy bảo vệ
trạng thái máy chủ ảnh hưởng đến quyền truy cập hoặc logic nghiệp vụ bằng cách ràng buộc trạng thái đó với tính toàn vẹn, danh tính chủ thể,
tham số yêu cầu và thời hạn hết hiệu lực. Các hành động chỉ được thực hiện một lần cũng cần cơ chế
chống phát lại ở phía máy chủ. Ví dụ chỉ đọc về đối tượng này không cần trạng thái tiếp diễn
và không coi yêu cầu cung cấp thông tin là xác thực hay phê duyệt hành động.

## Tiến độ và hủy

`stream_observations` xử lý một lô dữ liệu tổng hợp có giới hạn. Mỗi bản ghi hoàn tất
sẽ tạo ra `ctx.report_progress(...)`; kết quả chỉ được trả về khi
lô đã hoàn tất. Máy khách cung cấp một hàm callback tiến độ để nhận các thông báo
trong phạm vi yêu cầu này.

Dùng các thao tác chờ có hỗ trợ hủy, lô có giới hạn, thời hạn và `finally`
dọn dẹp. Đừng bắt `BaseException` hoặc chặn việc hủy. Việc hủy một
yêu cầu MCP không hoàn tác thao tác ghi ở hệ thống phía sau. Trước khi thử lại một
yêu cầu bị lỗi, hãy xác định xem ứng dụng có cần khóa idempotency hay không.

Thông báo thay đổi tồn tại lâu dài thuộc về `subscriptions/listen`, luồng phản hồi POST cần chủ động đăng ký
, chứ không phải GET độc lập hay kênh SSE dùng chung cho cả phiên.
Tiến độ của một thao tác luôn nằm trên luồng phản hồi của chính thao tác đó.

## Tài nguyên, lời nhắc và lỗi

Máy chủ cung cấp `lesson://catalog`, mẫu
`lesson://documents/{document}`và `review_evidence`. Tham số tài liệu
được giới hạn trong danh sách cho phép, chứ không được diễn giải như một đường dẫn hệ thống tệp. Lời nhắc
tạo đầu vào gợi ý cho mô hình; đó không phải là chính sách cấp quyền thực thi.

| Trường hợp lỗi | Cách xử lý hiện hành |
| --- | --- |
| Phiên bản không được hỗ trợ | JSON-RPC `-32022`, kèm theo các phiên bản được hỗ trợ |
| Định tuyến HTTP/tiêu đề không khớp | JSON-RPC `-32020` |
| Thiếu khả năng bắt buộc | JSON-RPC `-32021` |
| Thiếu tài nguyên hoặc tham số không hợp lệ | JSON-RPC `-32602` |
| Phương thức không xác định | JSON-RPC `-32601` |
| Xác thực công cụ/nhà cung cấp gặp lỗi | Kết quả công cụ có `isError: true` |

Với Streamable HTTP, mã trạng thái cũng mang một phần câu trả lời:

- Một phương thức không được hỗ trợ, chẳng hạn như phương thức đã bị loại bỏ `ping`sẽ trả về HTTP `404` với
  `-32601`. Điều đó khác với một phản hồi `404` trống từ một điểm cuối hoàn toàn không hỗ trợ
  MCP.
- POST thông báo được chấp nhận sẽ trả về `202 Accepted` mà không có phần thân. Bản lõi tháng 7
  không quy định thông báo nào từ máy khách mà ứng dụng HTTP cần gửi; để hủy một
  yêu cầu HTTP, hãy đóng phản hồi của nó.
- Khi một lệnh gọi phát ra tiến độ trước khi hoàn tất, máy chủ gửi một
  `text/event-stream` phản hồi. Máy chủ NÊN gửi `X-Accel-Buffering: no` để
  các proxy không đệm dữ liệu; bình luận SSE định kỳ giúp duy trì kết nối. Một lệnh gọi
  không phát ra gì sẽ trả về JSON thuần.

`test_http_request_contract_and_boundary` và
`test_progress_commits_an_unbuffered_sse_response_and_plain_results_stay_json`
trong [test/test_advanced.py](../../../../05-AdvancedTopics/tests/test_advanced.py) kiểm tra từng trường hợp.

Ném lỗi `ToolError` của SDK đối với các lỗi công cụ được dự kiến; đừng trả về một chuỗi có vẻ thành công nhưng bắt đầu bằng "Error". Đừng để lộ URL
của nhà cung cấp có chứa khóa, token hoặc dữ liệu ngoại lệ thô.
Không để lộ URL của nhà cung cấp có chứa khóa, token hoặc dữ liệu ngoại lệ thô.

## Ghi nhật ký và phần mở rộng

Ghi nhật ký vận hành vào stderr khi dùng stdio, tuyệt đối không ghi vào stdout. Ưu tiên
OpenTelemetry cho hoạt động giám sát khi triển khai. Protocol Logging đã bị đánh dấu không dùng nữa; nếu
vẫn duy trì nó, hãy đặt `io.modelcontextprotocol/logLevel` trên **mỗi** lệnh gọi yêu cầu
và không phát thông điệp giao thức nào đối với các lệnh gọi không yêu cầu nó. `logging/setLevel`
và `ping` đã bị loại bỏ.

Tasks chạy lâu đã được chuyển khỏi phần lõi sang
[phần mở rộng Tasks](https://modelcontextprotocol.io/extensions/tasks).
Thương lượng rõ ràng khả năng hỗ trợ phần mở rộng. Đừng sao chép các ví dụ thử nghiệm trước đây
`tasks/result` hoặc `tasks/list` vào một bản triển khai hiện hành. Mẫu
lõi có giới hạn này không quảng bá Tasks.

## Thực hành

Kiểm tra kết quả MRTR thô trong bài kiểm thử. Từ chối yêu cầu cung cấp thông tin và xác nhận
rằng không có bản tóm lược nào được trả về. Thêm bài kiểm thử hủy xoay quanh một thao tác của nhà cung cấp
mà bạn kiểm soát, bao gồm cả việc dọn dẹp tài nguyên của thao tác đó, thay vì cho rằng việc hủy
sẽ hoàn tác một hành động bên ngoài.

## Kiểm tra và ôn tập

Một kết quả `input_required` có cho phép thực hiện tác dụng phụ không? Không. Nó yêu cầu
thêm thông tin; việc cấp quyền và mọi phê duyệt cần thiết vẫn là các bước riêng biệt.
Khám phá mô tả các khả năng, còn mỗi yêu cầu hiện hành đều mang siêu dữ liệu riêng
thay vì dựa vào một phiên giao thức.

## Tài liệu tham khảo

- [Nhật ký thay đổi phiên bản](https://modelcontextprotocol.io/specification/2026-07-28/changelog)
- [MRTR](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/mrtr)
- [Mã nguồn Python SDK tại v2.3.0](https://github.com/modelcontextprotocol/python-sdk/tree/v2.3.0)

## Tiếp theo là gì

**Trước:** [truyền tải tùy chỉnh](../mcp-transport/README.md) ·
**Tiếp:** [lập luận đối kháng đa tác tử](../mcp-adversarial-agents/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Tuyên bố miễn trừ trách nhiệm**:
Tài liệu này đã được dịch bằng dịch vụ dịch thuật AI [Co-op Translator](https://github.com/Azure/co-op-translator). Mặc dù chúng tôi cố gắng đảm bảo độ chính xác, xin lưu ý rằng bản dịch tự động có thể chứa lỗi hoặc sai sót. Tài liệu gốc bằng ngôn ngữ gốc nên được coi là nguồn tin chính thức. Đối với thông tin quan trọng, nên sử dụng dịch vụ dịch thuật chuyên nghiệp bởi con người. Chúng tôi không chịu trách nhiệm về bất kỳ hiểu lầm hoặc giải thích sai nào phát sinh từ việc sử dụng bản dịch này.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->