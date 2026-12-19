# Trả về nội dung MCP đa phương thức

Bài học này hướng đến [đặc tả MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Sử dụng Python **3.13.17** và `mcp` **2.3.0**, được cố định phiên bản trong
[requirements.txt](../../../../05-AdvancedTopics/requirements.txt).

**Giai đoạn 5 · Nâng cao · Ước tính 60–120 phút**, không tính thời gian thiết lập, tải xuống
và cấp phát tài nguyên đám mây. Hãy hoàn thành [Mô-đun 09](../../09-CaseStudy/README.md),
rồi chuẩn bị [môi trường kiểm thử cục bộ](../README.md#run-and-validate).
Nội dung đa phương thức kết hợp các định dạng như văn bản, hình ảnh và âm thanh.
Kiểu MIME xác định định dạng nội dung, chẳng hạn như `image/png`.
Giả mạo yêu cầu phía máy chủ (SSRF) khiến máy chủ truy xuất một
địa chỉ mạng không mong muốn.
Điều chế mã xung (PCM) biểu diễn âm thanh dưới dạng một chuỗi mẫu kỹ thuật số.

## Mục tiêu học tập

- Phân biệt phương thức truyền tải hình ảnh/và âm thanh với việc phân tích hoặc tạo nội dung bằng mô hình.
- Trả về nhiều khối nội dung có kiểu khác nhau từ một công cụ.
- Giữ nguyên các kiểu MIME và xác thực kích thước cũng như nguồn gốc của tải trọng.
- Thiết kế nội dung thay thế bằng văn bản có thể truy cập cho đầu ra phi văn bản.

## Chạy ví dụ

Công cụ `media_preview` trong [advanced_server.py](../../../../05-AdvancedTopics/samples/advanced_server.py)
trả về một `CallToolResult` thực sự chứa văn bản, một PNG được mã hóa base64 và
một tệp WAV PCM ngắn. SDK tuần tự hóa `mimeType` cùng trường
`resultType: "complete"` bắt buộc.

Phương tiện này được xác định rõ là **tổng hợp**: một hình ảnh một pixel và 0,1 giây
im lặng. Đây không phải là tuyên bố về khả năng hiểu hình ảnh, nhận dạng giọng nói hoặc tạo nội dung trực tiếp từ
nhà cung cấp. Văn bản đi kèm mô tả chính xác nội dung được trả về.

Từ `05-AdvancedTopics`, hãy chạy:

```powershell
python -m pytest tests\test_advanced.py -q
```

Máy khách SDK chính thức gọi công cụ; bài kiểm thử giải mã hình ảnh
và WAV được trả về, kiểm tra chữ ký PNG và đọc số khung âm thanh. Để khám phá
máy chủ theo cách tương tác, hãy cấu hình máy chủ MCP của bạn để chạy
`samples\advanced_server.py` bằng cùng môi trường Python.
Hãy xem phần tổng kết số bài kiểm thử đạt/và không đạt của pytest; bài kiểm thử đạt xác nhận các tải trọng của
fixture này, chứ không xác nhận rằng mô hình hiểu được chúng. Nếu không thể `mcp` nhập
được, hãy kích hoạt môi trường trong phần [thiết lập mô-đun](../README.md#run-and-validate).

## Ranh giới giữa phân tích và tạo nội dung

Các khối nội dung MCP truyền tải dữ liệu có kiểu. Nhà cung cấp vẫn phải thực hiện phân tích
hình ảnh, phiên âm hoặc tổng hợp. Hãy sử dụng một cấu hình triển khai
hỗ trợ phương thức đó và API được tài liệu hóa. Đừng cho rằng mọi mô hình chat hoặc
Responses đều hỗ trợ tạo âm thanh hoặc hình ảnh.

Bài học [về nhà cung cấp trực tiếp](../mcp-sampling/README.md) minh họa việc cô lập thông tin xác thực
và đưa nhà cung cấp vào bằng một công cụ tạo văn bản đã được kiểm thử. Hãy áp dụng
các ranh giới đó khi bổ sung nhà cung cấp phương tiện: kiểm thử chính xác cấu trúc yêu cầu,
mô hình/khả năng của bản triển khai, chuyển đổi phản hồi và đường dẫn xử lý lỗi. Ví dụ cục bộ
không kiểm thử việc phân tích hoặc tạo hình ảnh hay âm thanh trực tiếp; những việc đó
cần có nhà cung cấp được cấu hình.

## Bảo mật và khả năng sử dụng

Chỉ cho phép các kiểu MIME được hỗ trợ và giải mã,/xác thực tải trọng trước khi xử lý.
Đặt giới hạn cho kích thước dữ liệu đã mã hóa, kích thước hình ảnh sau giải mã, thời lượng âm thanh và chi phí
nhà cung cấp. Không tải các đường dẫn tùy ý hoặc truy cập URL phương tiện do mô hình cung cấp nếu chưa có
ủy quyền và biện pháp kiểm soát SSRF. Quét hoặc cô lập các bộ giải mã không đáng tin cậy theo yêu cầu
của bản triển khai.

Coi văn bản nhúng và lời nói đã phiên âm là dữ liệu đầu vào không đáng tin cậy. Chúng có thể chứa
chỉ dẫn, nhưng các chỉ dẫn đó không được ưu tiên hơn chính sách ứng dụng.
Không đưa phương tiện nhạy cảm vào nhật ký và hãy xin sự đồng ý trước khi gửi cho một nhà cung cấp
bên ngoài. Trả về nội dung thay thế bằng văn bản có ý nghĩa và giữ nguyên thông tin ghi nhận
nguồn cùng dấu thời gian khi phù hợp.

## Bài thực hành

Thay hình ảnh tổng hợp bằng một fixture cục bộ nằm trong danh sách cho phép. Thêm giới hạn kích thước
và kiểm thử tải trọng cùng kiểu MIME không hợp lệ. Sau đó thiết kế một công cụ phiên âm
dựa trên nhà cung cấp, với các yêu cầu rõ ràng về lưu giữ dữ liệu và phê duyệt;
đừng gắn nhãn đã xác minh cho công cụ trước khi kiểm thử API trực tiếp.

## Kiểm tra và ôn tập

Nhận được một khối nội dung PNG có nghĩa là mô hình đã diễn giải hình ảnh đó sao? Không.
MCP truyền tải nội dung có kiểu; một mô hình hoặc nhà cung cấp riêng biệt sẽ thực hiện
việc phân tích. Fixture chứa một pixel tổng hợp, âm thanh im lặng và một phần văn bản
mô tả chúng.

## Tiếp theo

**Trước:** [tích hợp](../mcp-integration/README.md) ·
**Tiếp:** [ngữ cảnh rõ ràng](../mcp-root-contexts/README.md).
Để ôn lại về xác thực, hãy xem lại [bài học OAuth Giai đoạn 3](../mcp-oauth2-demo/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Tuyên bố miễn trừ trách nhiệm**:
Tài liệu này đã được dịch bằng dịch vụ dịch thuật AI [Co-op Translator](https://github.com/Azure/co-op-translator). Mặc dù chúng tôi cố gắng đảm bảo độ chính xác, xin lưu ý rằng bản dịch tự động có thể chứa lỗi hoặc sai sót. Tài liệu gốc bằng ngôn ngữ gốc nên được coi là nguồn tin chính thức. Đối với thông tin quan trọng, nên sử dụng dịch vụ dịch thuật chuyên nghiệp bởi con người. Chúng tôi không chịu trách nhiệm về bất kỳ hiểu lầm hoặc giải thích sai nào phát sinh từ việc sử dụng bản dịch này.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->