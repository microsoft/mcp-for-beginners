# MCP trong thực tế: Các nghiên cứu tình huống thực tế

[![MCP trong thực tế: Các nghiên cứu tình huống thực tế](../../../translated_images/vi/10.3262cc80b4de5071.webp)](https://youtu.be/IxshWb2Az5w)

_(Nhấp vào hình ảnh phía trên để xem video bài học này)_

Model Context Protocol (MCP) đang thay đổi cách các ứng dụng AI tương tác với dữ liệu, công cụ và dịch vụ. Phần này trình bày các nghiên cứu tình huống thực tế, cho thấy những ứng dụng thiết thực của MCP trong nhiều bối cảnh doanh nghiệp.

## Tổng quan

Phần này giới thiệu các ví dụ cụ thể về việc triển khai MCP, nêu bật cách các tổ chức tận dụng giao thức này để giải quyết những thách thức kinh doanh phức tạp. Qua việc xem xét các nghiên cứu tình huống này, bạn sẽ hiểu rõ hơn về tính linh hoạt, khả năng mở rộng và lợi ích thiết thực của MCP trong các tình huống thực tế.

Bài học này hướng đến [đặc tả MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Các máy chủ bên ngoài có thể hỗ trợ một bản sửa đổi khác; hãy kiểm tra khả năng tương thích của chúng
trước khi kết nối. Ví dụ tài liệu cục bộ hỗ trợ bản sửa đổi mục tiêu.

## Lộ trình của bạn qua các tình huống

Sau [mô-đun 8](../08-BestPractices/README.md), hãy bắt đầu với
[tình huống tài liệu](./docs-mcp/README.md): bài thực hành ngoại tuyến này cần Python
nhưng không cần tài khoản đám mây. Sau đó, hãy chọn một tình huống mà bạn quan tâm. Các tình huống còn lại
chủ yếu là những khảo sát về thiết kế; quy trình trực tiếp tùy chọn của chúng cần
các dịch vụ bên ngoài và có thể phát sinh chi phí.

| Tình huống | Bạn sẽ thực hành gì | Cấp độ và thời lượng |
|---|---|---|
| [Truy xuất tài liệu](./docs-mcp/README.md) | Chạy một ứng dụng khách cục bộ và so sánh kết quả ngoại tuyến với tài liệu trực tiếp. | Trung cấp, 45–90 phút |
| [Đại lý du lịch](./travelagentsample.md) | Theo dõi một yêu cầu qua ứng dụng và các công cụ MCP. | Trung cấp, 20–40 phút |
| [Azure DevOps và YouTube](./UpdateADOItemsFromYT.md) | Thiết kế một bản cập nhật đã được phê duyệt và kiểm tra bản sửa đổi. | Trung cấp, 20–40 phút |
| [API Management](./apimsample.md) | Cung cấp một thao tác REST dưới dạng công cụ và xem xét các biện pháp kiểm soát truy cập. | Trung cấp, 20–40 phút |
| [Đăng nội dung lên mạng xã hội](./publora-social-publishing.md) | Thiết kế các biện pháp bảo vệ cho một công cụ làm thay đổi dữ liệu bên ngoài. | Trung cấp, 20–40 phút |
| [Thư mục GitHub MCP](#7-github-mcp-registry--accelerating-agentic-integration) | Đánh giá một tích hợp trước khi tin cậy nó. | Trung cấp, 20–40 phút |

Các ước tính không bao gồm cài đặt, tải xuống, thiết lập tài khoản và cấp phát tài nguyên
trên đám mây. Danh mục này dùng để điều hướng, không phải một bài học có thời lượng bổ sung.
Trước khi bắt đầu, hãy hoàn thành các bài thực hành cốt lõi về máy chủ và ứng dụng khách trong
[mô-đun 3](../03-GettingStarted/README.md) và xem lại
[bảo mật](../02-Security/README.md). Một *máy chủ chủ* MCP là ứng dụng
sử dụng ứng dụng khách MCP để giao tiếp với máy chủ; một *công cụ* là một thao tác mà
máy chủ cung cấp. Xem [các khái niệm cốt lõi](../01-CoreConcepts/README.md) để ôn lại.

## Mục tiêu học tập chính

Qua việc tìm hiểu các nghiên cứu tình huống này, bạn sẽ:

- Hiểu cách áp dụng MCP để giải quyết các vấn đề kinh doanh cụ thể
- Tìm hiểu các mẫu tích hợp và phương pháp kiến trúc khác nhau
- Nhận biết các phương pháp hay nhất để triển khai MCP trong môi trường doanh nghiệp
- Hiểu rõ những thách thức và giải pháp gặp phải trong các triển khai thực tế
- Xác định cơ hội áp dụng các mẫu tương tự trong dự án của chính bạn

## Các nghiên cứu tình huống nổi bật

### 1. [Đại lý du lịch Azure AI – Triển khai tham chiếu](./travelagentsample.md)

Theo dõi một yêu cầu du lịch qua bộ điều phối ứng dụng và các công cụ MCP
được lưu trữ độc lập. Bộ điều phối phối hợp các tác nhân; MCP cung cấp ranh giới
công cụ giữa ứng dụng khách và máy chủ.

### 2. [Cập nhật mục Azure DevOps từ dữ liệu YouTube](./UpdateADOItemsFromYT.md)

Lập kế hoạch cập nhật một mục công việc Azure DevOps đã được phê duyệt bằng số lượt xem
trên YouTube. Xem lại nguồn, số lượt xem, dấu thời gian và bản sửa đổi của mục trước khi ghi dữ liệu.

### 3. [Truy xuất tài liệu theo thời gian thực bằng MCP](./docs-mcp/README.md)

Chạy một ứng dụng khách Python trên máy chủ tài liệu được tuyển chọn cục bộ. Tùy chọn,
so sánh kết quả với tìm kiếm trực tiếp trên Microsoft Learn bằng chế độ tương thích
cũ được chỉ định rõ.

### 4. [Trình tạo kế hoạch học tập tương tác với MCP](./docs-mcp/README.md)

Trong cùng tình huống tài liệu, nhập một chủ đề và thời lượng để tạo các phần học hàng tuần
từ kết quả tìm kiếm. Kết quả không phải là câu trả lời do LLM tạo ra hay
đề cương chứng chỉ đã được xác minh.

### 5. [Tài liệu trong trình soạn thảo với máy chủ MCP trong VS Code](./docs-mcp/README.md)

Tình huống tài liệu tương tự có hướng dẫn thực hành VS Code tùy chọn. Cấu hình
máy chủ từ xa, yêu cầu tìm kiếm chỉ đọc và kiểm tra các nguồn.

### 6. [Tạo máy chủ MCP APIM](./apimsample.md)

Chọn một thao tác API để cung cấp dưới dạng công cụ và xem xét các biện pháp kiểm soát truy cập.
Một hướng dẫn thực hành tùy chọn sử dụng Azure API Management (APIM), có thể phát sinh chi phí.

### 7. [Sổ đăng ký GitHub MCP — Thúc đẩy tích hợp theo tác nhân](https://github.com/mcp)

Thư mục GitHub MCP giúp bạn tìm các tích hợp máy chủ.

#### Tổng quan
Máy chủ kết nối ứng dụng với các công cụ và dữ liệu bên ngoài. Một thư mục có thể giúp
bạn tìm các lựa chọn; nhưng không xác nhận độ an toàn hay khả năng tương thích của chúng.

#### Mô tả vấn đề
Máy chủ khác nhau về nhà phát hành, quyền hạn, chất lượng và phiên bản giao thức được hỗ trợ.
Cần xem xét một tích hợp chưa quen thuộc trước khi kết nối.

#### Kiến trúc giải pháp
Kiểm tra danh sách cùng nguồn và hướng dẫn thiết lập của nhà phát hành. Kiểm tra
các quyền được yêu cầu và khả năng tương thích với ứng dụng khách trước khi kết nối.

#### Lợi ích tiềm năng
Các danh sách có thể giúp bạn dễ tìm thông tin cấu hình hơn. Chúng là những điểm
khởi đầu để đánh giá, không phải sự chứng thực.

#### Giá trị chiến lược
Ghi lại phiên bản và các quyền mà bạn đã xem xét để người khác có thể
lặp lại quá trình đánh giá.

#### Thử ngay: Đánh giá một mục

Mở [thư mục GitHub MCP](https://github.com/mcp), chọn một mục,
và ghi lại nhà phát hành, kho lưu trữ nguồn, các quyền được yêu cầu và
phiên bản giao thức được ghi trong tài liệu. Đừng cài đặt mục đó trong bài thực hành này. Nếu thiếu bất kỳ
chi tiết nào trong số đó, hãy đánh dấu là chưa rõ và xem tài liệu của nhà phát hành
trước khi kết nối. Danh sách trong thư mục chỉ hỗ trợ khám phá, không phải
bằng chứng rằng máy chủ an toàn hay hỗ trợ một bản sửa đổi giao thức cụ thể.

### 8. [Đăng lên mạng xã hội từ một tác nhân](./publora-social-publishing.md)

Nghiên cứu tình huống này tìm hiểu một **máy chủ MCP từ xa có khả năng ghi** — tức là máy chủ có các công cụ
có thể thực hiện hành động bên ngoài — với ví dụ thực hành về đăng nội dung lên mạng xã hội. Tình huống
này xem xét bản nháp, sự phê duyệt của con người và việc lên lịch mà không cần đăng bài thật.

Hãy cân nhắc việc cấp quyền, sự phê duyệt của con người, thử lại an toàn và kiểm thử trong môi trường cô lập.
Chú thích công cụ chỉ mang tính gợi ý, không thực thi quyền hạn.

## Kết luận

Các tình huống này cho thấy những cách sử dụng MCP khác nhau: đọc tài liệu, kết nối
các API hiện có và điều phối công việc có thể làm thay đổi dữ liệu bên ngoài. Hãy dùng các
mẫu này làm điểm khởi đầu, không phải chứng nhận sẵn sàng cho môi trường sản xuất.
Xác minh bản sửa đổi giao thức, SDK, hành vi của nhà cung cấp và quyền hạn
trong môi trường nơi bạn định chạy từng tích hợp.

## Tài nguyên bổ sung

- [Kho lưu trữ GitHub của Azure AI Travel Agents](https://github.com/Azure-Samples/azure-ai-travel-agents)
- [Công cụ MCP Azure DevOps](https://github.com/microsoft/azure-devops-mcp)
- [Công cụ MCP Playwright](https://github.com/microsoft/playwright-mcp)
- [Máy chủ MCP Microsoft Docs](https://github.com/MicrosoftDocs/mcp)
- [Sổ đăng ký GitHub MCP — Thúc đẩy tích hợp theo tác nhân](https://github.com/mcp)
- [Ví dụ từ cộng đồng MCP](https://github.com/microsoft/mcp)

## Kiểm tra mức độ hiểu bài

Chọn một tình huống và giải thích ứng dụng nào điều phối công việc, thao tác nào
là công cụ MCP và công cụ đó cần quyền gì. Ví dụ, trong
tình huống tài liệu, ứng dụng khách Python gọi một công cụ tìm kiếm chỉ đọc;
máy chủ không điều phối kế hoạch học tập.

## Tiếp theo

- Trước đó: [Mô-đun 8: Các phương pháp hay nhất](../08-BestPractices/README.md)
- Bắt đầu: [Truy xuất tài liệu](./docs-mcp/README.md)
- Sau các tình huống: [Mô-đun 5: Chủ đề nâng cao](../05-AdvancedTopics/README.md)
- Bài thực hành tùy chọn sau này: [Mô-đun 10: Quy trình làm việc AI](../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Tuyên bố miễn trừ trách nhiệm**:
Tài liệu này đã được dịch bằng dịch vụ dịch thuật AI [Co-op Translator](https://github.com/Azure/co-op-translator). Mặc dù chúng tôi cố gắng đảm bảo độ chính xác, xin lưu ý rằng bản dịch tự động có thể chứa lỗi hoặc sai sót. Tài liệu gốc bằng ngôn ngữ gốc nên được coi là nguồn tin chính thức. Đối với thông tin quan trọng, nên sử dụng dịch vụ dịch thuật chuyên nghiệp bởi con người. Chúng tôi không chịu trách nhiệm về bất kỳ hiểu lầm hoặc giải thích sai nào phát sinh từ việc sử dụng bản dịch này.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->