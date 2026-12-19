# Cẩm nang học tập MCP dành cho người mới bắt đầu

Theo năm giai đoạn, từ tìm hiểu MCP đến xây dựng, bảo mật và áp dụng
tích hợp của riêng bạn. Bắt đầu từ [README chính](./README.md), dùng
bản đồ bài học bên dưới để lên kế hoạch học tập và giữ
[bảng thuật ngữ](./00-Introduction/glossary.md) ở gần để tra cứu những thuật ngữ chưa quen.

Bài học này hướng đến [đặc tả MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Đặc tả và các điểm bắt đầu chương trình học được liên kết đã được kiểm tra vào
ngày 3 tháng 12 năm 2026. Bản sửa đổi mục tiêu của bài học không đảm bảo mọi
máy chủ hoặc dịch vụ bên ngoài đều hỗ trợ; hãy làm theo ghi chú về khả năng tương thích của bài học đó.

## Chọn lộ trình của bạn

- **Mới tìm hiểu MCP:** Bắt đầu với [Tìm hiểu](#stage-1-understand), sau đó hoàn thành
  [Xây dựng](#stage-2-build), [Bảo mật](#stage-3-secure), rồi
  [Áp dụng](#stage-4-apply) trước khi chọn chủ đề [Tìm hiểu sâu hơn](#stage-5-go-further) .
- **Lộ trình nhanh tùy chọn:** [00](./00-Introduction/README.md) ->
  [01](./01-CoreConcepts/README.md) ->
  [03.01](./03-GettingStarted/01-first-server/README.md) ->
  [03.02](./03-GettingStarted/02-client/README.md) ->
  [03.13](./03-GettingStarted/13-mcp-inspector/README.md) ->
  [02](./02-Security/README.md).
  **Ước tính 180-345 phút (khoảng 3-6 giờ), chưa tính thời gian thiết lập.** Lộ trình này
  bỏ qua các bài học Xây dựng; hãy quay lại học chúng từ [Giai đoạn 2](#stage-2-build) trước khi
  dựa vào các ứng dụng khách LLM, tích hợp máy chủ hoặc phương thức truyền tải từ xa.
- **Đã xây dựng máy chủ cục bộ:** Kiểm tra các mốc Tìm hiểu và Xây dựng,
  sau đó bắt đầu ở Bảo mật. Chọn một ngôn ngữ, không cần thử mọi cách triển khai.
- **Khám phá mà không cần truy cập đám mây:** Học Tìm hiểu và các bài tập máy chủ
  và/ứng dụng khách cục bộ trong phần Xây dựng. Các bài tập về nhà cung cấp mô hình, nhà cung cấp danh tính và
  triển khai có các điều kiện tiên quyết riêng; đừng cấp phát dịch vụ
  chỉ để đọc chương trình học.

## Trước khi bắt đầu

Phần Tìm hiểu không yêu cầu kinh nghiệm về MCP hay tài khoản đám mây. Với phần Xây dựng, hãy biết cách
chỉnh sửa tệp và chạy lệnh trong terminal bằng một ngôn ngữ được hỗ trợ.
Dùng [Bắt đầu](./03-GettingStarted/README.md) để chuẩn bị
môi trường chạy, trình quản lý gói và trình soạn thảo cho ngôn ngữ đó. README của mỗi ví dụ cung cấp
các phần phụ thuộc và lệnh riêng.

Một [máy chủ](./00-Introduction/glossary.md#host) quản lý quyền truy cập mô hình và quyền hạn;
các [ứng dụng khách](./00-Introduction/glossary.md#client) của máy chủ
[giao tiếp với](./00-Introduction/glossary.md#server). Mô hình có thể đề xuất một
[công cụ](./00-Introduction/glossary.md#tool) , nhưng bản thân nó không phải là ứng dụng khách MCP.
Hãy bắt đầu với máy tính cục bộ trước khi kết nối dữ liệu thực hoặc công cụ có khả năng ghi.

**Các cấp độ mô tả kỹ năng đầu vào:** Người mới bắt đầu nghĩa là chưa từng làm việc với MCP;
trung cấp nghĩa là bạn có thể xây dựng và kiểm tra một công cụ cục bộ; nâng cao nghĩa là bạn
cũng có thể kiểm thử và giải thích các ranh giới phân quyền của công cụ.

**Tất cả thời lượng đều là ước tính để lập kế hoạch, không phải thời gian hoàn thành đã đo.** Dự kiến
20-40 phút để đọc khái niệm hoặc nghiên cứu tình huống, 45-90 phút cho một bài học thực hành thông thường
và 60-120 phút cho một tích hợp nâng cao. Các ngoại lệ được
ghi bên dưới. Thời lượng không tính cài đặt môi trường chạy, tải xuống, cấp phát tài nguyên đám mây
và khắc phục sự cố. Chỉ mục điều hướng và lời giải bằng ngôn ngữ thay thế
không được tính là bài học có thời lượng bổ sung.

## Lộ trình học tập gồm năm giai đoạn

| Giai đoạn | Mục tiêu | Sẵn sàng chuyển tiếp khi bạn có thể... |
| --- | --- | --- |
| [1. Tìm hiểu](#stage-1-understand) | Giải thích giao thức và các ranh giới của giao thức | Phân biệt máy chủ, ứng dụng khách, máy chủ MCP, công cụ, tài nguyên và câu lệnh. |
| [2. Xây dựng](#stage-2-build) | Chạy và kiểm tra máy chủ cùng ứng dụng khách cục bộ | Gọi một công cụ, kiểm tra đối số và kết quả của công cụ, đồng thời giải thích phương thức truyền tải. |
| [3. Bảo mật](#stage-3-secure) | Bảo vệ quyền truy cập trước khi chia sẻ tích hợp | Phân biệt xác thực với phân quyền và từ chối thao tác không được phép. |
| [4. Áp dụng](#stage-4-apply) | Kiểm thử và sử dụng tích hợp trong tình huống thực tế | Trình bày một bài kiểm thử thành công, giải thích lỗi và nêu lý do cho các biện pháp kiểm soát triển khai. |
| [5. Tìm hiểu sâu hơn](#stage-5-go-further) | Chọn một chuyên ngành hoặc đóng góp | Hoàn thành một nhánh đã chọn và ghi lại các giả định cùng giới hạn của nhánh đó. |

Mỗi bài học có một **giai đoạn chính** bên dưới. Số thứ tự thư mục được giữ ổn định:
thứ tự học không đơn thuần trùng với thứ tự thư mục. README của các mẫu hỗ trợ và lời giải
thuộc cùng giai đoạn với bài học chính. Bạn có thể xem lại tài liệu tham khảo và
bảng thuật ngữ ở bất kỳ giai đoạn nào.

## Giai đoạn 1: Tìm hiểu

**Điều kiện đầu vào:** Không cần kinh nghiệm về MCP. **Cấp độ:** Người mới bắt đầu.
Đọc theo thứ tự này; dùng bảng thuật ngữ để tra cứu thay vì cố học thuộc.

| Thứ tự | Bài học | Thời lượng ước tính |
| --- | --- | --- |
| 1 | [00 Giới thiệu](./00-Introduction/README.md) | 20-40 phút |
| 2 | [01 Các khái niệm cốt lõi](./01-CoreConcepts/README.md) | 20-40 phút |
| 3 | [Đặc tả 2026-07-28](./01-CoreConcepts/mcp-2026-07-28.md) | 20-40 phút |

**Điểm kiểm tra:** Mô tả cách máy chủ sử dụng ứng dụng khách để gọi máy chủ MCP, đồng thời nêu
mỗi loại một ví dụ về [tài nguyên](./00-Introduction/glossary.md#resource),
[câu lệnh](./00-Introduction/glossary.md#prompt)và công cụ. Giải thích vì sao phần mô tả công cụ
không cấp quyền thực thi công cụ đó. Tiếp tục sang phần Xây dựng.

## Giai đoạn 2: Xây dựng

**Điều kiện đầu vào:** Hoàn thành điểm kiểm tra Tìm hiểu và có một môi trường lập trình đã cấu hình.
**Cấp độ:** Người mới bắt đầu. Hãy bắt đầu với phần
[thiết lập môi trường](./03-GettingStarted/README.md)rồi làm theo thứ tự cốt lõi.
Ứng dụng khách LLM cần cấu hình nhà cung cấp được mô tả trong bài học đó;
không đặt thông tin xác thực trong các tệp mã nguồn.

| Thứ tự | Bài học | Thời lượng ước tính |
| --- | --- | --- |
| 1 | [03.01 Máy chủ đầu tiên của bạn](./03-GettingStarted/01-first-server/README.md) | 45-90 phút |
| 2 | [03.02 Ứng dụng khách](./03-GettingStarted/02-client/README.md) | 45-90 phút |
| 3 | [03.03 Ứng dụng khách với LLM](./03-GettingStarted/03-llm-client/README.md) | 45-90 phút |
| 4 | [03.04 Tích hợp VS Code](./03-GettingStarted/04-vscode/README.md) | 45-90 phút |
| 5 | [03.05 Phương thức truyền tải stdio](./03-GettingStarted/05-stdio-server/README.md) | 45-90 phút |
| 6 | [03.06 Streamable HTTP](./03-GettingStarted/06-http-streaming/README.md) | 45-90 phút |
| 7 | [03.13 MCP Inspector](./03-GettingStarted/13-mcp-inspector/README.md) | 30-45 phút |
| Tùy chọn | [03.07 Bộ công cụ Microsoft Foundry](./03-GettingStarted/07-aitk/README.md) | 45-90 phút |
| Tùy chọn | [03.12 Cấu hình máy chủ MCP](./03-GettingStarted/12-mcp-hosts/README.md) | 45-90 phút |
| Tùy chọn – cần có đám mây | [03.16 Foundry Toolbox là gì?](./03-GettingStarted/16-foundry-toolbox/README.md) (Azure, tài nguyên trả phí) | 30-45 phút |

Với 03.02, các [ví dụ ứng dụng khách đầy đủ](./03-GettingStarted/02-client/complete_examples.md)
là tài liệu hỗ trợ tùy chọn, không phải một bước cốt lõi khác có thời lượng riêng.

Các bài học tùy chọn là phần thực hành thay thế về công cụ/máy chủ, không phải điều kiện tiên quyết
cho mọi bài học sau này. Hãy xem yêu cầu về trình soạn thảo và tài khoản được liệt kê.
Nếu bạn không có tài khoản nhà cung cấp mô hình, trước tiên hãy hoàn thành bài tập/máy chủ
và phương thức truyền tải cục bộ, rồi quay lại bài tập LLM sau.

Với Inspector, hãy dùng bản phát hành 2.18.0 đã vá và chọn giao thức hiện đại.
Nếu kho gói của bạn không có phiên bản đó,
[hướng dẫn Inspector](./03-GettingStarted/13-mcp-inspector/README.md) liên kết đến một
giải pháp thay thế CLI được biên dịch từ mã nguồn. Đừng thay bằng bản phát hành 2.17.0 bị ảnh hưởng.

**Điểm kiểm tra:** Thực hiện một lệnh gọi máy tính qua ứng dụng khách, kiểm tra kết quả
và giải thích sự khác nhau giữa [stdio](./00-Introduction/glossary.md#stdio) và
[Streamable HTTP](./00-Introduction/glossary.md#streamable-http).
Nếu thấy hữu ích, hãy thực hành các bước kiểm tra cục bộ trong [03.08 Kiểm thử](./03-GettingStarted/08-testing/README.md)
ngay bây giờ; giai đoạn chính của bài học này là Áp dụng. Giữ các ví dụ chưa xác thực ở môi trường cục bộ,
sau đó tiếp tục sang Bảo mật trước khi dùng dữ liệu nhạy cảm hoặc chia sẻ máy chủ.

## Giai đoạn 3: Bảo mật

**Điều kiện đầu vào:** Hoàn thành điểm kiểm tra Xây dựng. **Cấp độ:** Trung cấp đối với phần thực hành;
phần tổng quan về bảo mật phù hợp với người mới bắt đầu. Các tài liệu đọc hỗ trợ
có cấp độ riêng được ghi bên dưới.
Đọc phần tổng quan trước khi thêm thông tin xác thực vào ứng dụng.

| Thứ tự | Bài học | Thời lượng ước tính |
| --- | --- | --- |
| 1 | [02 Tổng quan về bảo mật](./02-Security/README.md) | 20-40 phút |
| 2 | [03.11 Xác thực đơn giản](./03-GettingStarted/11-simple-auth/README.md) | 60-120 phút |
| 3 | [05 Phân quyền OAuth](./05-AdvancedTopics/mcp-oauth2-demo/README.md) | 60-120 phút |
| 4 | [05 Microsoft Entra ID](./05-AdvancedTopics/mcp-security-entra/README.md) | 60-120 phút |

Bài tập Entra cần cấu hình ứng dụng/cho đối tượng thuê được mô tả trong
README. Nếu không có quyền truy cập, hãy đọc thiết kế mà không cần cấp phát tài nguyên.
Xác thực cơ bản hoặc một ví dụ minh họa
[JWT](./00-Introduction/glossary.md#json-web-token-jwt) độc lập không thể thay thế
luồng phân quyền HTTP của MCP.

Hãy dùng các tài liệu đọc hỗ trợ này khi cần; tất cả đều thuộc phần Bảo mật. Các
danh sách kiểm tra dành cho doanh nghiệp là tài liệu tham khảo tùy chọn, không phải điều kiện tiên quyết để chạy máy chủ cục bộ đầu tiên.

| Tài liệu đọc hoặc bài tập | Cấp độ | Thời lượng ước tính |
| --- | --- | --- |
| [Các phương pháp bảo mật tốt nhất](./02-Security/mcp-security-best-practices.md) | Trung cấp đến nâng cao | 30 phút |
| [Các biện pháp kiểm soát bảo mật](./02-Security/mcp-security-controls.md) | Nâng cao | 40 phút |
| [Tài liệu tham khảo nhanh về các phương pháp tốt nhất](./02-Security/mcp-best-practices.md) | Trung cấp | 30 phút |
| [Các khái niệm về Azure Content Safety](./02-Security/azure-content-safety.md) | Người mới bắt đầu đến trung cấp | 20 phút |
| [Triển khai Azure Content Safety](./02-Security/azure-content-safety-implementation.md) (tài liệu tham khảo thiết kế) | Trung cấp | 20 phút |
| [So sánh CIMD và DCR cũ](./02-Security/samples/cimd-dcr-auth/README.md) | Nâng cao | 60-120 phút |

[CIMD](./00-Introduction/glossary.md#client-id-metadata-document-cimd) mô tả
siêu dữ liệu ứng dụng khách; [DCR](./00-Introduction/glossary.md#dynamic-client-registration-dcr)
là phương án đăng ký thay thế đã lỗi thời.

**Điểm kiểm tra:** Giải thích sự khác nhau giữa [xác thực](./00-Introduction/glossary.md#authentication)
và [phân quyền](./00-Introduction/glossary.md#authorization), xác định
dịch vụ nào là đối tượng dự kiến của mã thông báo truy cập, và chứng minh rằng một yêu cầu
không được phép bị từ chối trong bài tập cục bộ. Các bài học OAuth và Entra nằm
ở đây dù được lưu trong mô-đun 05. Hãy xem lại chúng trước bài học
triển khai và mọi tích hợp Tìm hiểu sâu hơn phụ thuộc vào danh tính.

## Giai đoạn 4: Áp dụng

**Điều kiện đầu vào:** Hoàn thành điểm kiểm tra Bảo mật. **Cấp độ:** Trung cấp.
Quay lại mô-đun 03 để học kiểm thử và triển khai, sau đó áp dụng các kỹ năng đó trong
mô-đun 04, xem lại độ tin cậy trong mô-đun 08 và chọn một nghiên cứu tình huống từ mô-đun 09.
Triển khai cần có các điều kiện tiên quyết riêng theo nền tảng được nêu trong bài học và có thể
phát sinh chi phí; một thiết kế triển khai không chứng minh rằng môi trường đã sẵn sàng.

| Thứ tự | Bài học | Thời lượng ước tính |
| --- | --- | --- |
| 1 | [03.08 Kiểm thử](./03-GettingStarted/08-testing/README.md) | 45-90 phút |
| 2 | [03.09 Triển khai](./03-GettingStarted/09-deployment/README.md) | 60-120 phút |
| 3 | [04 Triển khai thực tiễn](./04-PracticalImplementation/README.md) | 60-120 phút |
| 4 | [04 Phân trang](./04-PracticalImplementation/pagination/README.md) | 45-90 phút |
| Thực hành tùy chọn | [04 Bộ nhớ đệm](./04-PracticalImplementation/caching/README.md) | 30-45 phút |
| 5 | [08 Các phương pháp tốt nhất](./08-BestPractices/README.md) | 20-40 phút |
| Thực hành tùy chọn | [08 Sidecar về độ tin cậy](./08-BestPractices/reliability-sidecars/README.md) | 60-120 phút |
| Thực hành tùy chọn | [08 Thiết kế công cụ](./08-BestPractices/tool-design/README.md) | 60-90 phút |
| 6 | [09 Tổng quan nghiên cứu tình huống](./09-CaseStudy/README.md) | 20-40 phút |

Hãy chọn một nghiên cứu tình huống sau phần thực hành cốt lõi. Đây là các phương án thay thế, không phải
yêu cầu phải triển khai mọi dịch vụ được đề cập:

| Nghiên cứu tình huống | Thời lượng ước tính |
| --- | --- |
| [Đại lý du lịch](./09-CaseStudy/travelagentsample.md) | 20-40 phút |
| [Azure DevOps và YouTube](./09-CaseStudy/UpdateADOItemsFromYT.md) | 20-40 phút |
| [Truy xuất tài liệu, kế hoạch học tập và tích hợp trình soạn thảo](./09-CaseStudy/docs-mcp/README.md) | 45-90 phút |
| [Azure API Management](./09-CaseStudy/apimsample.md) | 20–40 phút |
| [GitHub MCP Registry](./09-CaseStudy/README.md#7-github-mcp-registry--accelerating-agentic-integration) | 20–40 phút |
| [Đăng nội dung lên mạng xã hội](./09-CaseStudy/publora-social-publishing.md) | 20–40 phút |

**Điểm kiểm tra:** Chạy các bước kiểm tra cho mẫu bạn đã chọn, giải thích một lỗi dự kiến
và xác định các yêu cầu về dịch vụ bên ngoài cũng như quyền hạn.
Trước khi chia sẻ, hãy quay lại mục Bảo mật và chạy lại Kiểm thử sau khi thay đổi cấu hình
Tiếp tục với một nhánh Tìm hiểu thêm; bạn không cần hoàn thành mọi nhánh.

## Giai đoạn 5: Tìm hiểu thêm

**Điều kiện đầu vào:** Áp dụng điểm kiểm tra, cùng với các điều kiện tiên quyết của nhánh bên dưới.
Hãy chọn các chủ đề phù hợp với mục tiêu thay vì đọc tất cả bài học nâng cao
theo thứ tự trong thư mục. Mục [chỉ mục chủ đề nâng cao](./05-AdvancedTopics/README.md)
và [chỉ mục mẫu](./05-AdvancedTopics/samples/README.md) kết nối các bài đọc với
phần triển khai tương ứng. OAuth và Entra vẫn thuộc phần Bảo mật.

### Mở rộng phần triển khai của bạn

**Cấp độ:** Nâng cao. Bắt đầu với máy chủ cục bộ đã kiểm thử của bạn.
Các chủ đề dựa trên nhà cung cấp yêu cầu thông tin xác thực và tài nguyên được nêu trong từng
bài học; tạo trực tiếp từ nhà cung cấp không phải là tính năng MCP Sampling đã lỗi thời.
Với bài tập tạo trực tiếp, hãy chọn một bản triển khai được hỗ trợ và tương thích
với Responses API cùng các thiết lập mức độ suy luận. Kiểm tra các điều kiện tiên quyết và chi phí
của bài học; kiểm thử cục bộ không yêu cầu tài khoản đám mây.

| Bài học | Điều kiện tiên quyết bổ sung hoặc trọng tâm | Thời lượng ước tính |
| --- | --- | --- |
| [03.10 Sử dụng máy chủ nâng cao](./03-GettingStarted/10-advanced/README.md) | Công cụ, tài nguyên và lời nhắc | 60–120 phút |
| [03.14 Hỏi người dùng hoặc mô hình (đã chuyển)](./03-GettingStarted/14-sampling/README.md) | Được giữ lại cho dấu trang cũ; trỏ đến 3.18 (hỏi người dùng) và 5.6 hoặc 3.3 (hỏi mô hình) | 5 phút |
| [03.15 MCP Apps](./03-GettingStarted/15-mcp-apps/README.md) | Máy chủ tương thích có hỗ trợ Apps | 60–120 phút |
| [03.16 Foundry Toolbox là gì?](./03-GettingStarted/16-foundry-toolbox/README.md) (tùy chọn – cần đám mây) | Đăng ký Azure và một dự án Foundry có toolbox (tài nguyên tính phí) | 30–45 phút |
| [03.17 Yêu cầu phi trạng thái và handle tường minh](./03-GettingStarted/17-stateless-core/README.md) | Các bài học về máy chủ/và máy khách đầu tiên; Python, TypeScript hoặc C# (Các bản chuyển thể Java và Rust chỉ bao quát phần trao đổi cốt lõi); không phụ thuộc đám mây | 45–60 phút |
| [03.18 Đầu vào người dùng qua nhiều lượt trao đổi](./03-GettingStarted/18-multi-round-trip/README.md) | Yêu cầu phi trạng thái; Python, TypeScript hoặc C#; đầu vào cục bộ không nhạy cảm; chế độ URL trong Python, có máy khách Java tương thích chế độ URL | 45–60 phút |
| [03.19 Đăng ký và sự kiện thay đổi](./03-GettingStarted/19-subscriptions/README.md) | Yêu cầu phi trạng thái và bài thực hành bộ nhớ đệm; chỉ Python; không phụ thuộc đám mây | 30–45 phút |
| [03.20 Di chuyển một peer phiên bản tháng 11 và chứng minh giao thức nào đã chạy](./03-GettingStarted/20-migrate-legacy-peer/README.md) | Yêu cầu phi trạng thái; bài thực hành Python, cùng thẻ di chuyển cho Python, TypeScript, C#, Java và Rust; không phụ thuộc đám mây | 60–75 phút |
| [05 Tích hợp Azure](./05-AdvancedTopics/mcp-integration/README.md) | Cấu hình Azure cho công việc thực tế | 60–120 phút |
| [05 Đa phương thức](./05-AdvancedTopics/mcp-multi-modality/README.md) | Hỗ trợ của nhà cung cấp/mô hình đối với phương tiện đã chọn | 60–120 phút |
| [05 Phụ lục thiết kế triển khai OAuth](./05-AdvancedTopics/mcp-oauth2-demo/apimoauth.md) (tùy chọn) | [Bài học OAuth cục bộ](./05-AdvancedTopics/mcp-oauth2-demo/README.md) và [nghiên cứu tình huống](./09-CaseStudy/README.md) | 60–120 phút |
| [05 Ngữ cảnh tường minh](./05-AdvancedTopics/mcp-root-contexts/README.md) | URI tài nguyên và quyền hạn | 60–120 phút |
| [05 Định tuyến](./05-AdvancedTopics/mcp-routing/README.md) | Xử lý yêu cầu và lược đồ công cụ | 60–120 phút |
| [05 Gọi trực tiếp mô hình](./05-AdvancedTopics/mcp-sampling/README.md) | Cấu hình nhà cung cấp mô hình tường minh, giới hạn chi phí và sự đồng thuận | 60–120 phút |
| [05 Mở rộng quy mô](./05-AdvancedTopics/mcp-scaling/README.md) | Áp dụng các bài học về độ tin cậy và triển khai | 60–120 phút |
| [05 Tăng cường bảo mật](./05-AdvancedTopics/mcp-security/README.md) | Trước tiên, xem lại phần Bảo mật | 60–120 phút |
| [05 Mẫu công cụ tìm kiếm trên web](./05-AdvancedTopics/web-search-mcp/README.md) | Thông tin xác thực SerpAPI để tìm kiếm trực tiếp | 60–120 phút |
| [05 Truyền phát thời gian thực](./05-AdvancedTopics/mcp-realtimestreaming/README.md) | HTTP có thể truyền phát và hủy | 60–120 phút |
| [05 Tìm kiếm thời gian thực](./05-AdvancedTopics/mcp-realtimesearch/README.md) | Quy trình tìm kiếm và xử lý kết quả | 60–120 phút |
| [05 Tích hợp tác tử Foundry](./05-AdvancedTopics/mcp-foundry-agent-integration/README.md) | Cấu hình Foundry để tích hợp trực tiếp | 60–120 phút |
| [05 Thiết kế ngữ cảnh](./05-AdvancedTopics/mcp-contextengineering/README.md) | Ngữ cảnh tường minh và kết quả công cụ | 60–120 phút |
| [05 Bộ truyền tải tùy chỉnh](./05-AdvancedTopics/mcp-transport/README.md) | Bộ truyền tải tiêu chuẩn và JSON-RPC | 60–120 phút |
| [05 Tính năng giao thức](./05-AdvancedTopics/mcp-protocol-features/README.md) | Khám phá, siêu dữ liệu và lỗi | 60–120 phút |
| [05 Lập luận đa tác tử đối kháng](./05-AdvancedTopics/mcp-adversarial-agents/README.md) | Điều phối tác tử và quyền truy cập công cụ có giới hạn | 60–120 phút |
| [05.18 Tác tử được lưu trữ cùng Foundry Toolbox](./05-AdvancedTopics/mcp-foundry-toolbox/README.md) (tùy chọn – cần đám mây) | Bài học 03.16; đăng ký Azure, dự án Foundry có toolbox và mô hình đã triển khai (tài nguyên tính phí); chỉ Python hoặc .NET | 60–90 phút |
| [05.19 Phần mở rộng beta: Skills, Server Cards và Events](./05-AdvancedTopics/mcp-beta-extensions/README.md) (tự chọn) | Tính năng giao thức; chỉ Python; bộ giả lập Events ở chế độ thăm dò cục bộ | 45–60 phút |
| [05.20 Phần mở rộng Tasks: trả về một tác vụ, không phải lời hứa](./05-AdvancedTopics/mcp-tasks/README.md) | Tính năng giao thức; Python hoặc C#; kho tác vụ cục bộ | 60–75 phút |
| [05.21 Chính sách gateway: cấp quyền cho yêu cầu mà gateway thực sự chuyển tiếp](./05-AdvancedTopics/mcp-gateway-policy/README.md) | Yêu cầu phi trạng thái và kiến thức cơ bản về OAuth; Python hoặc TypeScript; bên phát hành cục bộ; chính sách APIM tùy chọn không được áp dụng | 75–90 phút |
| [05.22 Xác thực doanh nghiệp: ai đã cấp token này và token dành cho ai?](./05-AdvancedTopics/mcp-enterprise-auth/README.md) | Kiến thức cơ bản về OAuth và [bài học bảo mật](./02-Security/README.md); Python hoặc TypeScript; chỉ dùng bên phát hành cục bộ, không cần tenant Entra hoặc Okta | 60–90 phút |

### Tìm hiểu từ cộng đồng

**Cấp độ:** Trung cấp. Hãy mang theo câu hỏi cụ thể hoặc một thay đổi nhỏ để thảo luận.
Đọc mục 06, sau đó đến mục 07; dùng hướng dẫn về máy chủ để tham khảo, không phải để xác nhận
mọi tích hợp được liệt kê.

| Bài học | Thời lượng ước tính |
| --- | --- |
| [06 Đóng góp cho cộng đồng](./06-CommunityContributions/README.md) | 20–40 phút |
| [06 Khám phá không đồng nghĩa với tin cậy](./06-CommunityContributions/discover-vs-trust/README.md) | 45–60 phút |
| [07 Bài học từ giai đoạn áp dụng ban đầu](./07-LessonsfromEarlyAdoption/README.md) | 20–40 phút |
| [07 Hướng dẫn máy chủ MCP của Microsoft](./07-LessonsfromEarlyAdoption/microsoft-mcp-servers.md) | 20–40 phút |

### Xây dựng quy trình làm việc hoàn chỉnh

**Cấp độ:** Trung cấp. Làm theo
[các điều kiện tiên quyết của mô-đun 10](./10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/README.md)
về Python, Git, trình soạn thảo và các bài tập mô hình trên trình duyệt đã chọn/.
Hoàn thành các bài thực hành này theo thứ tự:

| Bài thực hành | Thời lượng ước tính |
| --- | --- |
| [10.1 Khám phá mô hình và tác tử](./10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab1/README.md) | 45–90 phút |
| [10.2 Kết nối tác tử trình duyệt](./10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab2/README.md) | 45–90 phút |
| [10.3 Xây dựng máy chủ thời tiết](./10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab3/README.md) | 45–90 phút |
| [10.4 Tự động hóa quy trình phát triển](./10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab4/README.md) | 45–90 phút |

### Thêm khả năng truy xuất cơ sở dữ liệu

**Cấp độ:** Nâng cao. Dùng
[tổng quan bài thực hành cơ sở dữ liệu và RAG](./11-MCPServerHandsOnLabs/README.md)
để chọn bài tập ngoại tuyến hoặc công việc PostgreSQL đã cấu hình trên/Azure.
Tìm hiểu [RAG](./00-Introduction/glossary.md#retrieval-augmented-generation-rag)
và [embeddings](./00-Introduction/glossary.md#embedding) dưới góc độ khái niệm ứng dụng,
không phải các thành phần nguyên thủy MCP bổ sung. Làm theo thứ tự các bài thực hành; chúng cùng xây dựng một ứng dụng.

| Bài thực hành | Thời lượng ước tính |
| --- | --- |
| [11.00 Giới thiệu](./11-MCPServerHandsOnLabs/00-Introduction/README.md) | 45–90 phút |
| [11.01 Kiến trúc](./11-MCPServerHandsOnLabs/01-Architecture/README.md) | 45–90 phút |
| [11.02 Bảo mật](./11-MCPServerHandsOnLabs/02-Security/README.md) | 45–90 phút |
| [11.03 Thiết lập](./11-MCPServerHandsOnLabs/03-Setup/README.md) | 45–90 phút |
| [11.04 Cơ sở dữ liệu](./11-MCPServerHandsOnLabs/04-Database/README.md) | 45–90 phút |
| [11.05 Máy chủ MCP](./11-MCPServerHandsOnLabs/05-MCP-Server/README.md) | 45–90 phút |
| [11.06 Công cụ](./11-MCPServerHandsOnLabs/06-Tools/README.md) | 45–90 phút |
| [11.07 Tìm kiếm ngữ nghĩa](./11-MCPServerHandsOnLabs/07-Semantic-Search/README.md) | 45–90 phút |
| [11.08 Kiểm thử](./11-MCPServerHandsOnLabs/08-Testing/README.md) | 45–90 phút |
| [11.09 VS Code](./11-MCPServerHandsOnLabs/09-VS-Code/README.md) | 45–90 phút |
| [11.10 Triển khai](./11-MCPServerHandsOnLabs/10-Deployment/README.md) | 45–90 phút |
| [11.10 Tự chọn: hai bản sao thực tế](./11-MCPServerHandsOnLabs/10-Deployment/two-replicas/README.md) | 45–60 phút |
| [11.11 Giám sát](./11-MCPServerHandsOnLabs/11-Monitoring/README.md) | 45–90 phút |
| [11.12 Các phương pháp hay nhất](./11-MCPServerHandsOnLabs/12-Best-Practices/README.md) | 45–90 phút |

### Khám phá một máy chủ khác

**Cấp độ:** Trung cấp. Dùng
[tổng quan về công cụ](./12-tooling/README.md) và kiểm tra phiên bản giao thức được máy chủ hỗ trợ
cùng mô hình quyền hạn trước khi kết nối máy chủ.

| Bài học | Thời lượng ước tính |
| --- | --- |
| [12.01 MCP trong ứng dụng GitHub Copilot](./12-tooling/01-copilot-app/README.md) | 45–90 phút |

**Điểm kiểm tra:** Giải thích nhánh bạn đã chọn bổ sung điều gì, thực hiện lại bài
tập cục bộ nếu có, và phân biệt bộ giả lập cục bộ với hành vi của nhà cung cấp
trực tiếp. Quay lại mục Kiểm thử và Bảo mật mỗi khi bạn thay đổi bộ truyền tải,
thông tin xác thực, quyền truy cập dữ liệu hoặc tác dụng phụ.

## Tiếp tục học

Dùng [bảng thuật ngữ](./00-Introduction/glossary.md) để tra định nghĩa,
[tài liệu MCP chính thức](https://modelcontextprotocol.io/) để xem hướng dẫn về giao thức
và [tổ chức MCP trên GitHub](https://github.com/modelcontextprotocol)
để theo dõi quá trình phát triển SDK và đặc tả.

Để đóng góp một cải tiến nhỏ, hãy làm theo hướng dẫn
[Đóng góp cho cộng đồng](./06-CommunityContributions/README.md).
Chương trình học bao gồm các mẫu dành riêng cho từng ngôn ngữ, hình minh họa mã nguồn và
bản dịch được tạo tự động; hãy dùng bài học tiếng Anh và README mẫu tương ứng
làm điểm khởi đầu cho thay đổi mã nguồn.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Tuyên bố miễn trừ trách nhiệm**:
Tài liệu này đã được dịch bằng dịch vụ dịch thuật AI [Co-op Translator](https://github.com/Azure/co-op-translator). Mặc dù chúng tôi cố gắng đảm bảo độ chính xác, xin lưu ý rằng bản dịch tự động có thể chứa lỗi hoặc sai sót. Tài liệu gốc bằng ngôn ngữ gốc nên được coi là nguồn tin chính thức. Đối với thông tin quan trọng, nên sử dụng dịch vụ dịch thuật chuyên nghiệp bởi con người. Chúng tôi không chịu trách nhiệm về bất kỳ hiểu lầm hoặc giải thích sai nào phát sinh từ việc sử dụng bản dịch này.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->