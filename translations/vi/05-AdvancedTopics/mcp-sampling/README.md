# Gọi trực tiếp một mô hình

Bài học này nhắm đến [đặc tả MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Sử dụng Python **3.13.17**, `mcp` **2.3.0**, `openai` **3.65.0**, và
`azure-identity` **1.27.1**, được ghim trong [requirements.txt](../../../../05-AdvancedTopics/requirements.txt).

**Giai đoạn 5 · Nâng cao · Ước tính 60–120 phút**, không tính thời gian thiết lập, tải xuống,
và cấp phát tài nguyên trên đám mây. Hoàn thành [Mô-đun 09](../../09-CaseStudy/README.md)
và chuẩn bị [môi trường kiểm thử cục bộ](../README.md#run-and-validate).
Nhà cung cấp mô hình cung cấp dịch vụ tạo ra phản hồi của mô hình.
Responses API là giao diện của nhà cung cấp được dùng ở đây để yêu cầu tạo nội dung.

## Mục tiêu học tập

- Chọn tham số tạo nội dung cho việc trích xuất, giải thích và lên ý tưởng.
- Giới hạn kích thước đầu vào, kích thước đầu ra, độ trễ và chi phí.
- Tích hợp trực tiếp với nhà cung cấp thay vì dùng MCP Sampling đã lỗi thời.
- Phân biệt mục tiêu về khả năng tái lập với những đảm bảo mà dịch vụ mô hình không đưa ra.
- Giữ việc phê duyệt của con người và thông tin xác thực của nhà cung cấp bên ngoài đầu vào mô hình không đáng tin cậy.

## Kiến trúc

Máy chủ [tạo nội dung](../../../../05-AdvancedTopics/samples/generation_server.py) cung cấp một `generate`
công cụ thông qua SDK MCP chính thức. Công cụ này gọi một bản triển khai mô hình Microsoft Foundry đã cấu hình
thông qua Responses API tương thích với OpenAI. MCP truyền tải yêu cầu và kết quả của công cụ; nó không chọn hoặc chạy mô hình.
MCP truyền tải yêu cầu và kết quả của công cụ; nó không chọn hoặc chạy mô hình.

| Tác vụ | Mức độ suy luận | Số token đầu ra tối đa |
| --- | --- | --- |
| `extract` | `none` | 256 |
| `explain` | `low` | 512 |
| `brainstorm` | `medium` | 768 |

Đây là các cấu hình sẵn ở cấp ứng dụng, không phải trường MCP hay tham số mô hình được hỗ trợ phổ quát
Mẫu này dùng mức độ suy luận GPT-5 thông qua Responses API;
hãy chọn một bản triển khai hỗ trợ cả hai. Mức độ cao hơn có thể làm tăng độ trễ và
mức sử dụng token suy luận. Giới hạn `max_output_tokens` bao gồm cả suy luận và
đầu ra hiển thị, vì vậy phản hồi có thể không đầy đủ nếu ngân sách quá nhỏ.
Các tham số không được hỗ trợ phải báo lỗi rõ ràng; đừng âm thầm thử lại bằng một
mô hình khác hoặc loại bỏ các biện pháp kiểm soát.

Mức độ suy luận kiểm soát lượng suy luận của mô hình; đây không phải là một
biện pháp kiểm soát tính ngẫu nhiên và **không đảm bảo đầu ra xác định**. Các thay đổi về phiên bản nhà cung cấp
hạ tầng và các thao tác không xác định có thể làm thay đổi phản hồi.
Hãy ghim phiên bản bản triển khai nếu được hỗ trợ, ghi lại đầu vào đánh giá và mã định danh của nhà cung cấp
rồi so sánh các chỉ số chất lượng thay vì hứa hẹn khả năng
tái tạo từng byte.

## Chạy với bản triển khai của bạn

Việc gọi mô hình đã cấu hình có thể phát sinh phí; hãy sử dụng một bản triển khai được cấp quyền
và ngân sách phù hợp.

Từ `05-AdvancedTopics`, cài đặt các gói phụ thuộc đã ghim, đăng nhập bằng
`az login`, và đặt điểm cuối cùng **tên bản triển khai thực tế của bạn**:

```powershell
$env:FOUNDRY_INFERENCE_ENDPOINT = "https://YOUR-RESOURCE.openai.azure.com/openai/v1/"
$env:FOUNDRY_MODEL_DEPLOYMENT = "YOUR-DEPLOYMENT-NAME"
python samples\generation_server.py
```

Điểm cuối phải dùng HTTPS và kết thúc bằng `/openai/v1/`. `DefaultAzureCredential`
lấy mã thông báo cho dịch vụ Foundry; không đưa khóa API hay mã thông báo truy cập của người dùng
vào đối số của công cụ. Chỉ cấp vai trò cần thiết để gọi mô hình.
Chạy tiến trình stdio này từ máy chủ MCP hoặc cấu hình máy chủ để khởi chạy tiến trình.
Đừng gửi lời nhắc dạng tự do có chứa thông tin xác thực hoặc dữ liệu cá nhân.

Máy chủ xác thực độ dài đầu vào và enum tác vụ, chuyển tiếp một bản triển khai tường minh cùng cấu hình sẵn có giới hạn,
đồng thời từ chối phản hồi chưa hoàn chỉnh hoặc rỗng từ nhà cung cấp.
Lỗi từ nhà cung cấp trở thành lỗi của công cụ MCP thay vì một câu trả lời bịa đặt.
Hãy xem xét chính sách lỗi và thử lại trước khi thêm tính năng tự động thử lại cho
một thao tác có tính phí.

## Kiểm thử khi không có quyền truy cập đám mây

```powershell
python -m pytest tests\test_providers.py -q
```

Các bài kiểm thử đưa vào một nhà cung cấp giả lập và xác nhận các tham số yêu cầu SDK thực tế,
cách xử lý phản hồi chưa hoàn chỉnh và việc truyền lỗi. Chúng không kiểm thử trực tiếp
khả năng tạo nội dung trên Foundry, vốn cần một bản triển khai đã cấu hình và thông tin xác thực.
Các bài kiểm thử giả lập không xác nhận khả năng cung cấp theo khu vực, khả năng hỗ trợ mô hình hay
quyền truy cập thực tế.

## Quyền kiểm soát của con người

Cài đặt tạo nội dung không đồng nghĩa với sự đồng ý, và việc gọi mô hình không miễn phí. Hãy tách riêng ba
vấn đề:

| Vấn đề | Nội dung được hướng dẫn ở đâu |
| --- | --- |
| **Chi phí**: giới hạn token, độ trễ, mức đồng thời và chi tiêu cho nhà cung cấp | [Mở rộng quy mô: giới hạn chi phí nhà cung cấp](../mcp-scaling/README.md) và các cấu hình sẵn ở trên |
| **Sự đồng ý**: phê duyệt trước khi công cụ gửi tin nhắn, tiêu tiền hoặc sửa đổi dữ liệu | [Thực hành bảo mật: đánh giá yêu cầu của công cụ](../../02-Security/README.md#practice-assess-a-tool-request) |
| **Thiếu đầu vào**: máy chủ cần một giá trị không nhạy cảm từ người dùng | [yêu cầu nhiều lượt 3.18](../../03-GettingStarted/18-multi-round-trip/README.md) |

Chỉ dùng 3.18 để thu thập thông tin đầu vào còn thiếu. Máy chủ trả về
`resultType: "input_required"` cùng với một yêu cầu gợi ý nhập liệu, rồi máy khách
thử lại lệnh gọi ban đầu với câu trả lời của người dùng. Câu trả lời đó là đầu vào, không phải
sự phê duyệt để tiêu tiền, và đó không phải MCP Sampling: bài học này gọi trực tiếp
nhà cung cấp mô hình.
Dùng stderr hoặc OpenTelemetry cho nhật ký vận hành; nếu duy trì
ghi nhật ký giao thức, hãy tuân theo giá trị
`io.modelcontextprotocol/logLevel` cho mỗi yêu cầu của bên gọi và không xuất nhật ký giao thức nếu thiếu giá trị đó.

## Bài tập

Thêm một cấu hình sẵn cho tác vụ tóm tắt, có kiểm thử và ngân sách đầu ra nhỏ hơn. Đánh giá
cấu hình đó trên cùng các đầu vào như `explain`, đo độ trễ và chất lượng câu trả lời, rồi
ghi lại phiên bản bản triển khai. Giải thích vì sao thay đổi mức độ suy luận không phải là
đảm bảo về tính chính xác hay tính xác định.

## Ghi chú về tính năng cũ

MCP Sampling không còn được khuyến nghị trong `2026-07-28`; các triển khai mới nên gọi trực tiếp
API của nhà cung cấp. Trong quá trình duy trì khả năng tương thích, các yêu cầu sampling
dùng MRTR thay vì các lệnh gọi `sampling/createMessage` không được yêu cầu. Đừng thêm khả năng
sampling vào ví dụ.

## Kiểm tra và tóm tắt

Việc đặt mức độ suy luận thành `none` có đảm bảo lần nào cũng nhận được cùng một câu trả lời không?
Không. Bản triển khai và nhà cung cấp vẫn có thể tạo ra kết quả khác nhau. MCP truyền tải
yêu cầu công cụ; nhà cung cấp đã cấu hình thực hiện việc tạo nội dung và phải áp dụng
các biện pháp kiểm soát quyền truy cập và chi phí của riêng mình.

## Tài liệu tham khảo

- [Các tính năng không còn được khuyến nghị](https://modelcontextprotocol.io/specification/2026-07-28/deprecated)
- [Điểm cuối tương thích với OpenAI của Foundry](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/switching-endpoints)

## Tiếp theo

**Trước:** [định tuyến](../mcp-routing/README.md) ·
**Tiếp:** [mở rộng quy mô](../mcp-scaling/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Tuyên bố miễn trừ trách nhiệm**:
Tài liệu này đã được dịch bằng dịch vụ dịch thuật AI [Co-op Translator](https://github.com/Azure/co-op-translator). Mặc dù chúng tôi cố gắng đảm bảo độ chính xác, xin lưu ý rằng bản dịch tự động có thể chứa lỗi hoặc sai sót. Tài liệu gốc bằng ngôn ngữ gốc nên được coi là nguồn tin chính thức. Đối với thông tin quan trọng, nên sử dụng dịch vụ dịch thuật chuyên nghiệp bởi con người. Chúng tôi không chịu trách nhiệm về bất kỳ hiểu lầm hoặc giải thích sai nào phát sinh từ việc sử dụng bản dịch này.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->