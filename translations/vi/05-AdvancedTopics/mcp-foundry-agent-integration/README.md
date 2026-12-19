# Kết nối các tác tử Microsoft Foundry với MCP hiện hành

Bài học này hướng đến [đặc tả MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Sử dụng Python **3.13.17**, `mcp` **2.3.0**, `azure-ai-projects` **2.10.0**,
`azure-identity` **1.27.0**, và `openai` **3.44.0**, được ghim trong
[requirements.txt](../../../../05-AdvancedTopics/requirements.txt).

**Giai đoạn 5 · Nâng cao · Ước tính 60–120 phút**, không bao gồm thời gian thiết lập, tải xuống,
và cấp phát đám mây. Hãy hoàn thành [Mô-đun 09](../../09-CaseStudy/README.md)
và [bài học Entra Giai đoạn 3](../mcp-security-entra/README.md). Các bài kiểm tra ngoại tuyến
không yêu cầu dự án Foundry; cầu nối trực tiếp thì có.
Kiểm soát truy cập dựa trên vai trò (RBAC) cấp quyền thông qua các vai trò được gán.

## Mục tiêu học tập

- Khám phá một máy chủ MCP thực và cung cấp các công cụ của máy chủ đó cho một tác tử Foundry.
- Cấu hình một điểm cuối dự án và một triển khai mô hình hiện có.
- Định tuyến các lệnh gọi hàm của tác tử qua một ứng dụng khách MCP chính thức, được ghim phiên bản.
- Yêu cầu phê duyệt, giữ nguyên dữ liệu nguồn và hiển thị lỗi công cụ.
- Dọn dẹp các cuộc hội thoại và phiên bản tác tử do ứng dụng tạo ra.

## Vì sao nên dùng cầu nối phía máy chủ

Ví dụ này sử dụng **các công cụ hàm Foundry cùng ứng dụng khách MCP chính thức**
để điều phối công cụ, yêu cầu phê duyệt và xử lý phản hồi. Ví dụ không
giả định rằng một trình kết nối MCP gốc được lưu trữ hỗ trợ bản sửa đổi mục tiêu.

Cầu nối [này](../../../../05-AdvancedTopics/mcp-foundry-agent-integration/foundry_bridge.py) tạo một `PromptAgentDefinition` với
`FunctionTool` các lược đồ được phát hiện từ máy chủ MCP. Máy chủ cục bộ thực thi
các lệnh gọi hàm đã được phê duyệt bằng `Client(..., mode="2026-07-28")`, sau đó gửi
`function_call_output` các mục trở lại qua Foundry Responses API. Danh sách
cho phép chỉ chứa công cụ `route_query` chỉ đọc.

Microsoft Foundry là tên sản phẩm; gói Python vẫn giữ tên
`azure-ai-projects`. SDK đã cài đặt sử dụng `agents.create_version` và
`get_openai_client()`, chứ không dùng threads/runs từ Persistent Agents API cũ.
Mỗi yêu cầu Responses bao gồm một `AgentReference` được ghim vào phiên bản
đã tạo. Cầu nối không dùng điểm cuối tác tử chỉ có trong bản xem trước hoặc âm thầm
chuyển sang phiên bản mới nhất do tiến trình khác tạo.

## Cầu nối, Toolkit và Toolbox

Cầu nối trong bài học này là một mẫu hình của khóa học, không phải sản phẩm của Microsoft: mã máy chủ của bạn
cung cấp các công cụ MCP cho tác tử Foundry dưới dạng công cụ hàm và phê duyệt từng
lệnh gọi. [Foundry Toolbox](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/toolbox-overview)
thì khác: đây là một điểm cuối MCP được quản lý trong dự án Foundry. Một công cụ Toolbox
được đánh dấu `require_approval=always` không chặn `tools/call`, vì vậy mã tác tử
vẫn phải hỏi người dùng trước, như cầu nối này thực hiện. Khả năng tương thích của Toolbox với
MCP 2026-07-28 **chưa được kiểm thử**
([#1334](https://github.com/microsoft/mcp-for-beginners/issues/1334)).
[Foundry Toolkit](../../00-Introduction/glossary.md#foundry-toolkit) là
phần mở rộng VS Code. So sánh cả ba trong bài
[Toolkit, Toolbox và cầu nối](../../03-GettingStarted/07-aitk/README.md#toolkit-vs-toolbox-vs-bridge).

## Chạy cầu nối

Việc tạo tác tử và gọi mô hình có thể phát sinh chi phí; hãy sử dụng một
dự án được cấp quyền và có ngân sách.

Từ `05-AdvancedTopics`, cài đặt các yêu cầu đã ghim phiên bản, đăng nhập bằng
`az login`, rồi sử dụng điểm cuối hiển thị trong **dự án** Foundry của bạn:

```powershell
$env:FOUNDRY_PROJECT_ENDPOINT = "https://YOUR-RESOURCE.services.ai.azure.com/api/projects/YOUR-PROJECT"
$env:FOUNDRY_MODEL_DEPLOYMENT = "YOUR-DEPLOYMENT-NAME"
python mcp-foundry-agent-integration\foundry_bridge.py
```

Cấp cho danh tính của bạn các quyền cần thiết đối với dự án và mô hình. Tính khả dụng của mô hình,
công cụ và khu vực có thể khác nhau; hãy kiểm tra trong dự án của bạn thay vì
dựa vào danh sách khu vực cố định hoặc tên mô hình được mã hóa cứng.

Cầu nối khởi chạy [advanced_server.py](../../../../05-AdvancedTopics/samples/advanced_server.py) dưới dạng tiến trình con stdio
cục bộ. Với mỗi công cụ được yêu cầu, hãy kiểm tra chính xác các đối số
và nhập `yes` để phê duyệt. Mọi nội dung nhập khác sẽ từ chối thao tác. Tác tử
không thể mở rộng danh sách cho phép. Vòng lặp dừng sau tối đa sáu phản hồi.

Kết quả công cụ giữ lại trường `source` để truy xuất nguồn gốc. Nhãn nguồn không phải là
trích dẫn bên ngoài; nếu thay vào đó sử dụng tìm kiếm web, hãy giữ lại URL và ngày tháng
đồng thời tự xác minh các nhận định. Đầu ra của công cụ không phải là chỉ dẫn đáng tin cậy.

## Sổ tay

Dùng [sổ tay Python](./mcp_support_python.ipynb) để chạy cùng một cầu nối.
Sổ tay [ngoại tuyến](./mcp_support_local.ipynb) thực hành khám phá, công cụ,
tài nguyên, lời nhắc và MRTR mà không cần thông tin xác thực Azure.

Sổ tay cục bộ hướng dẫn về ranh giới kết nối và điều phối công cụ
trước khi bạn gọi Foundry.

## Kiểm thử các ranh giới

```powershell
python -m pip install -r requirements-test.txt
python -m pytest tests\test_providers.py -q
```

Các bài kiểm thử khởi tạo các kiểu mô hình SDK Foundry hiện hành, giả lập ứng dụng khách đám mây,
và kết nối một ứng dụng khách MCP hiện đại thực sự với máy chủ của bài học. Chúng kiểm tra
việc phê duyệt và từ chối, gửi kết quả, từ chối công cụ không xác định và dọn dẹp.
Chương trình chỉ xóa cuộc hội thoại và phiên bản tác tử mà nó đã tạo.
Lỗi vẫn được hiển thị, kể cả lỗi khi dọn dẹp.

Các bài kiểm thử ngoại tuyến không kiểm tra việc tạo tác tử Foundry trực tiếp, gọi mô hình,
tính phí hoặc quyền Entra; những việc này cần tài nguyên và
thông tin xác thực đã được cấu hình. Các bài kiểm thử cũng không xác lập khả năng tương thích
của bộ điều hợp MCP gốc được lưu trữ. Đừng thay thế cầu nối
bằng một công cụ MCP được lưu trữ cho đến khi bạn xác minh khả năng khám phá, thương lượng phiên bản,
định tuyến HTTP, [các yêu cầu nhiều lượt khứ hồi](../mcp-protocol-features/README.md#mrtr)
(MRTR), và cách thức cấp quyền. MRTR cho phép máy chủ yêu cầu thông tin đầu vào
trước khi ứng dụng khách thử lại thao tác kèm theo phản hồi.

## Bảo mật triển khai

Với stdio, hãy lấy thông tin xác thực của nhà cung cấp từ môi trường hoặc danh tính được quản lý.
Không bao giờ gửi mã thông báo Foundry dưới dạng mã thông báo MCP. Tài nguyên MCP từ xa
cần có thông tin xác thực ràng buộc với đối tượng nhận riêng, siêu dữ liệu tài nguyên được bảo vệ và
các bước kiểm tra cấp quyền; xem [Entra ID](../mcp-security-entra/README.md).
Đừng dùng các tiêu đề Authorization tùy chỉnh không hạn chế hoặc tự động phê duyệt làm
lối tắt.

## Thực hành

Thay công cụ fixture trong danh sách cho phép bằng một trong các công cụ
[tìm kiếm](../web-search-mcp/README.md). Giữ nguyên lược đồ và URL
nguồn, yêu cầu phê duyệt và thêm bài kiểm thử cho các lệnh gọi bị từ chối cũng như lỗi
giới hạn tốc độ. Chỉ thực hiện bài tập trên đám mây với dự án được cấp quyền và có ngân sách.

## Kiểm tra và ôn tập

Yêu cầu dùng công cụ của mô hình có tự động chạy công cụ không? Không. Cầu nối kiểm tra
danh sách cho phép và yêu cầu người dùng phê duyệt chính xác các đối số. Cầu nối gửi một
kết quả riêng về Foundry và dọn dẹp các tài nguyên mà nó đã tạo.

## Tài liệu tham khảo

- [Gọi hàm trong Foundry](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/function-calling)
- [Tác tử lời nhắc Foundry](https://learn.microsoft.com/azure/foundry/agents/concepts/prompt-agents)
- [Python SDK v2.3.0](https://github.com/modelcontextprotocol/python-sdk/tree/v2.3.0)

## Tiếp theo là gì

**Trước:** [tìm kiếm web theo thời gian thực](../mcp-realtimesearch/README.md) ·
**Tiếp:** [kỹ thuật ngữ cảnh](../mcp-contextengineering/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Tuyên bố miễn trừ trách nhiệm**:
Tài liệu này đã được dịch bằng dịch vụ dịch thuật AI [Co-op Translator](https://github.com/Azure/co-op-translator). Mặc dù chúng tôi cố gắng đảm bảo độ chính xác, xin lưu ý rằng bản dịch tự động có thể chứa lỗi hoặc sai sót. Tài liệu gốc bằng ngôn ngữ gốc nên được coi là nguồn tin chính thức. Đối với thông tin quan trọng, nên sử dụng dịch vụ dịch thuật chuyên nghiệp bởi con người. Chúng tôi không chịu trách nhiệm về bất kỳ hiểu lầm hoặc giải thích sai nào phát sinh từ việc sử dụng bản dịch này.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->