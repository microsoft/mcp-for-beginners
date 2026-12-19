# Các chủ đề nâng cao về MCP

Bài học này hướng đến [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Các ví dụ Python sử dụng **3.13.17** và chính thức `mcp` SDK **2.3.0**.
Mẫu OAuth sử dụng Java **25.0.5.1+2**, Spring AI **2.1.0**, và MCP Java
SDK **2.2.0**. Xem [các mẫu có thể chạy](./samples/README.md) để biết tất cả các phiên bản được ghim của nhà cung cấp
và [thiết lập OAuth](./mcp-oauth2-demo/README.md) cho các phiên bản Maven và Spring Boot.

[![Advanced MCP: Secure, Scalable, and Multi-modal AI Agents](../../../translated_images/vi/06.42259eaf91fccfc6.webp)](https://youtu.be/4yjmGvJzYdY)

Chọn hình ảnh để xem video bài học.

Khám phá tích hợp đa phương thức, khả năng mở rộng, bảo mật và cấp doanh nghiệp
tích hợp trong Model Context Protocol (MCP) ứng dụng.

## Vị trí của mô-đun này

Số mô-đun không cho biết thứ tự đọc từng bài học. Hãy quay lại
trang mục lục ở hai thời điểm trong hành trình được hướng dẫn:

1. **Giai đoạn 3: ủy quyền.** Hoàn thành [mô-đun Module 02 về bảo mật](../02-Security/README.md)
   và [xác thực đơn giản](../03-GettingStarted/11-simple-auth/README.md).
   Sau đó, hãy tìm hiểu [OAuth](./mcp-oauth2-demo/README.md) và
   [Microsoft Entra ID](./mcp-security-entra/README.md), theo thứ tự đó. Quay lại
   với [việc kiểm thử](../03-GettingStarted/08-testing/README.md) và triển khai.
2. **Giai đoạn 5: chủ đề nâng cao.** Sau khi [Module 09](../09-CaseStudy/README.md),
   hãy quay lại đây và chọn các bài học khác phù hợp với mục tiêu của bạn. Bắt đầu với
   [tích hợp](./mcp-integration/README.md), hoặc chọn một chủ đề trong bảng.

Các bài học về OAuth và Entra ở mức trung cấp; các bài học còn lại ở mức nâng cao.
Hãy dự trù khoảng **60–120 phút cho mỗi bài học**, không bao gồm thiết lập, tải xuống,
và cấp phát tài nguyên đám mây. Mục lục dùng để điều hướng, không phải lịch trình bài học được tính giờ.

## Tổng quan

Dùng các ví dụ cục bộ để tìm hiểu hành vi của giao thức, sau đó đánh giá danh tính,
tính khả dụng của dịch vụ và dung lượng riêng biệt trước khi triển khai.

Các bài học có thể chạy sử dụng cơ chế khám phá hiện đại và siêu dữ liệu theo từng yêu cầu mà không cần
bắt tay khởi tạo hoặc phiên giao thức. Các ví dụ Roots và Sampling đã lỗi thời
được thay thế bằng ngữ cảnh tường minh và các lệnh gọi nhà cung cấp trực tiếp.
Tasks là một phần mở rộng tùy chọn, không phải tính năng cốt lõi đang thử nghiệm.
Một yêu cầu nhiều lượt trao đổi (MRTR) cho phép máy chủ yêu cầu thêm thông tin đầu vào và
máy khách thử lại thao tác với phản hồi đó.

## Mục tiêu học tập

Vào cuối bài học này, bạn sẽ có thể:

- Triển khai các khả năng đa phương thức trong khung MCP
- Thiết kế kiến trúc MCP có khả năng mở rộng cho các kịch bản yêu cầu cao
- Áp dụng các thực tiễn bảo mật tốt nhất phù hợp với các nguyên tắc bảo mật của MCP
- Tích hợp MCP với các hệ thống và khung AI doanh nghiệp
- Tối ưu hiệu suất và độ tin cậy trong môi trường sản xuất

## Bài học và dự án mẫu

| Liên kết | Tiêu đề | Mô tả |
| ------ | ------- | ------------- |
| [5.1 Tích hợp với Azure](./mcp-integration/README.md) | Tích hợp với Azure | Tìm hiểu cách tích hợp MCP Server của bạn trên Azure |
| [5.2 Mẫu đa phương thức](./mcp-multi-modality/README.md) | Các mẫu MCP đa phương thức | Các mẫu về âm thanh, hình ảnh và phản hồi đa phương thức |
| [5.3 Mẫu MCP OAuth2](./mcp-oauth2-demo/README.md) | Bản minh họa OAuth2 | Ủy quyền cục bộ gắn với tài nguyên và các công cụ MCP thực; triển khai trên Azure cần cấu hình và xác thực riêng. |
| [5.4 Ngữ cảnh tường minh](./mcp-root-contexts/README.md) | Ngữ cảnh tường minh | Truyền ngữ cảnh qua các đối số, URI tài nguyên và các handle được máy chủ cấp có ủy quyền |
| [5.5 Định tuyến](./mcp-routing/README.md) | Định tuyến | Tìm hiểu các kiểu định tuyến khác nhau |
| [5.6 Gọi trực tiếp một mô hình](./mcp-sampling/README.md) | Gọi trực tiếp một mô hình | Thay thế Sampling đã lỗi thời bằng các lệnh gọi nhà cung cấp có giới hạn và được cấu hình tường minh |
| [5.7 Mở rộng quy mô](./mcp-scaling/README.md) | Mở rộng quy mô | Tìm hiểu về mở rộng quy mô |
| [5.8 Bảo mật](./mcp-security/README.md) | Bảo mật | Bảo mật MCP Server của bạn |
| [5.9 Mẫu Tìm kiếm trên web](./web-search-mcp/README.md) | MCP Tìm kiếm trên web | Máy chủ và máy khách MCP bằng Python tích hợp với SerpAPI để tìm kiếm web, tin tức, sản phẩm và hỏi đáp theo thời gian thực. Minh họa khả năng điều phối nhiều công cụ, tích hợp API bên ngoài và xử lý lỗi mạnh mẽ. |
| [5.10 Truyền phát theo thời gian thực](./mcp-realtimestreaming/README.md) | Truyền phát | Truyền phát dữ liệu theo thời gian thực đã trở nên thiết yếu trong thế giới ngày nay dựa trên dữ liệu, nơi doanh nghiệp và ứng dụng cần truy cập thông tin tức thì để đưa ra quyết định kịp thời. |
| [5.11 Tìm kiếm web theo thời gian thực](./mcp-realtimesearch/README.md) | Tìm kiếm web | Tìm kiếm web theo thời gian thực: MCP chuyển đổi cách tìm kiếm web theo thời gian thực bằng cách cung cấp phương thức chuẩn hóa để quản lý ngữ cảnh giữa các mô hình AI, công cụ tìm kiếm và ứng dụng. |
| [5.12 Xác thực Entra ID cho các máy chủ Model Context Protocol](./mcp-security-entra/README.md) | Xác thực Entra ID | Microsoft Entra ID cung cấp giải pháp quản lý danh tính và quyền truy cập trên đám mây mạnh mẽ, giúp đảm bảo chỉ người dùng và ứng dụng được ủy quyền mới có thể tương tác với máy chủ MCP của bạn. |
| [5.13 Tích hợp Microsoft Foundry Agent](./mcp-foundry-agent-integration/README.md) | Tích hợp Microsoft Foundry | Tìm hiểu cách tích hợp máy chủ Model Context Protocol với các agent Microsoft Foundry, cho phép điều phối công cụ mạnh mẽ và các chức năng AI dành cho doanh nghiệp thông qua kết nối chuẩn hóa với nguồn dữ liệu bên ngoài. |
| [5.14 Kỹ thuật ngữ cảnh](./mcp-contextengineering/README.md) | Kỹ thuật ngữ cảnh | Cơ hội tương lai của các kỹ thuật kỹ thuật ngữ cảnh dành cho máy chủ MCP, bao gồm tối ưu hóa ngữ cảnh, quản lý ngữ cảnh động và các chiến lược thiết kế prompt hiệu quả trong các khung MCP. |
| [5.15 Giao vận tùy chỉnh MCP](./mcp-transport/README.md) | Giao vận tùy chỉnh | Tìm hiểu cách triển khai các cơ chế giao vận tùy chỉnh cho những tình huống giao tiếp MCP chuyên biệt. |
| [5.16 Tìm hiểu sâu các tính năng giao thức](./mcp-protocol-features/README.md) | Tính năng giao thức | Nắm vững các tính năng giao thức nâng cao, bao gồm thông báo tiến độ, hủy yêu cầu, mẫu tài nguyên và các mẫu xử lý lỗi. |
| [5.17 Lập luận đối kháng đa tác tử](./mcp-adversarial-agents/README.md) | Các tác tử đối kháng | Dùng hai tác tử có lập trường đối lập, cùng chia sẻ một bộ công cụ MCP, để phát hiện ảo giác, làm rõ các trường hợp đặc biệt và tạo ra kết quả được hiệu chỉnh tốt hơn thông qua tranh luận có cấu trúc. |
| [5.18 Agent được lưu trữ với Foundry Toolbox](./mcp-foundry-toolbox/README.md) | Foundry Toolbox | **Tùy chọn – cần có đám mây.** Tạo agent được lưu trữ bằng Python hoặc .NET lấy công cụ từ Microsoft Foundry toolbox, hỏi người dùng trước khi dùng các công cụ cần phê duyệt, ghim phiên bản toolbox và sử dụng tính năng tìm kiếm công cụ. Cần có Azure (tài nguyên trả phí). |
| [5.19 Các phần mở rộng Beta](./mcp-beta-extensions/README.md) | Phần mở rộng | **Tùy chọn.** So sánh Skills, Server Cards và Events theo giai đoạn vòng đời và ngày tháng, sau đó chạy một fixture Events ở chế độ thăm dò cục bộ. Không mục nào trong số này là thành phần cốt lõi bắt buộc. |
| [5.20 Phần mở rộng Tasks: trả về một tác vụ, không phải lời hứa](./mcp-tasks/README.md) | Phần mở rộng | Thương lượng phần mở rộng Beta Tasks, trả về một handle tác vụ bền vững cho lệnh gọi công cụ kéo dài, sau đó thăm dò, cung cấp đầu vào bằng `tasks/update`, hủy và tiếp tục sau khi khởi động lại. Tasks vẫn không được dùng nếu chưa chọn tham gia. |
| [5.21 Chính sách gateway: ủy quyền cho yêu cầu mà gateway thực sự chuyển tiếp](./mcp-gateway-policy/README.md) | Gateway | Kiểm tra định tuyến và `Mcp-Param-*` các header so với nội dung yêu cầu, ủy quyền dựa trên token, yêu cầu phạm vi quyền cao hơn khi cần, truyền tiếp ngữ cảnh truy vết W3C và thử lại an toàn các thao tác ghi bị mất. Hỗ trợ Python và TypeScript, kèm chính sách APIM tùy chọn. |
| [5.22 Xác thực doanh nghiệp: ai đã cấp token này và token dành cho ai?](./mcp-enterprise-auth/README.md) | Ủy quyền doanh nghiệp (tùy chọn) | So sánh ủy quyền người dùng, thông tin xác thực ứng dụng khách và quy trình trao đổi ID-JAG do Enterprise-Managed Authorization quản lý theo bên cấp và đối tượng nhận, chỉ sử dụng các bên cấp cục bộ. Python, TypeScript. |
## Chạy và xác thực

Đối với các ví dụ Python chạy cục bộ, hãy mở PowerShell tại `05-AdvancedTopics` và
tạo rồi kích hoạt môi trường ảo:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
$env:PYTHONUNBUFFERED = "1"
python -m pip install -r requirements-test.txt
python -m pytest tests -q
python samples\advanced_client.py
python samples\queue_transport.py
```

Ứng dụng khách in giao thức đã chọn, các công cụ, một tài nguyên và một giới hạn đối với
kết quả quan sát. Lệnh kiểm thử báo cáo bản tóm tắt đạt/không đạt. Nếu một
Nếu chính sách PowerShell ngăn kích hoạt, hãy dùng `.\.venv\Scripts\python.exe`
thay cho `python` trong mỗi lệnh. Nếu không thể cài đặt một phần phụ thuộc,
hãy kiểm tra phiên bản Python và lỗi gói trước khi chạy lại.

Trên Windows với Python 3.13.14, client stdio và sổ tay ngoại tuyến đã hết thời gian chờ
trong quá trình khám phá mà không `PYTHONUNBUFFERED=1`; việc đặt nó như minh họa đã cho phép
cả hai cùng chạy. Nguyên nhân gốc chưa được biết rõ, và cách khắc phục này có thể hoạt động
khác với Python 3.13.17. Nếu quá trình khám phá vẫn hết thời gian chờ, hãy dùng
bài thực hành hàng đợi trong tiến trình và báo cáo lỗi thay vì coi đó là một
lần chạy thành công.

Mục [chỉ mục mẫu](./samples/README.md) ánh xạ từng bài học tới mã nguồn có thể thực thi.
Các bài kiểm thử sử dụng các ứng dụng khách MCP chính thức thực tế với ranh giới nhà cung cấp đám mây/được mô phỏng.
Mục [sổ tay ngoại tuyến](./mcp-foundry-agent-integration/mcp_support_local.ipynb)
không cần thông tin xác thực đám mây. Để tích hợp tác nhân, hãy dùng cầu nối Python
và bài thực hành giao thức ngoại tuyến.

**CHƯA XÁC MINH:** Azure trực tiếp/Foundry, nhà cung cấp danh tính bên ngoài, SerpAPI,
và việc triển khai broker chưa được kiểm thử ở đây vì các tài nguyên cần thiết
cùng thông tin xác thực không có sẵn. Đặc tính tải chưa được đo lường;
hãy đo chúng trên môi trường triển khai của bạn.
Dữ liệu cục bộ tổng hợp được gắn nhãn rõ ràng và
không bao giờ được dùng làm phương án dự phòng cho môi trường sản xuất. Các ví dụ HTTP số học cục bộ không phải là các triển khai được bảo mật;
hãy dùng ví dụ OAuth cho phương thức truyền tải được bảo vệ và xem lại các yêu cầu hiện hành về
[ủy quyền](./mcp-security/README.md) .

## Tài liệu tham khảo bổ sung

Để có thông tin cập nhật nhất về các chủ đề MCP nâng cao, tham khảo:

- [Tài liệu MCP](https://modelcontextprotocol.io/)
- [Đặc tả MCP (2026-07-28)](https://modelcontextprotocol.io/specification/2026-07-28/)
- [Kho lưu trữ GitHub](https://github.com/modelcontextprotocol)
- [Dự án Bảo mật Ứng dụng Toàn cầu Mở (OWASP) rủi ro][owasp] -
  Rủi ro bảo mật và biện pháp giảm thiểu
- [Hội thảo bảo mật Sherpa](https://azure-samples.github.io/sherpa/) -
  Đào tạo thực hành về bảo mật

[owasp]: https://microsoft.github.io/mcp-azure-security-guide/mcp/

## Những điểm chính

- Các triển khai MCP đa phương thức mở rộng khả năng của AI vượt ra ngoài xử lý văn bản
- Mở rộng các triển khai doanh nghiệp bằng cách mở rộng theo chiều ngang và chiều dọc có kiểm soát
- Các biện pháp bảo mật toàn diện bảo vệ dữ liệu và đảm bảo kiểm soát quyền truy cập phù hợp
- Tích hợp Azure OpenAI và Microsoft Foundry thông qua các ranh giới rõ ràng
- Tối ưu hóa kiến trúc và quản lý tài nguyên một cách có chủ đích

## Bài tập

Thiết kế một triển khai MCP cấp doanh nghiệp cho một trường hợp sử dụng cụ thể:

1. Xác định các yêu cầu đa phương thức cho trường hợp sử dụng của bạn
2. Phác thảo các kiểm soát bảo mật cần thiết để bảo vệ dữ liệu nhạy cảm
3. Thiết kế kiến trúc có khả năng mở rộng có thể xử lý tải biến đổi
4. Lập kế hoạch các điểm tích hợp với hệ thống AI doanh nghiệp
5. Ghi chép các nút thắt hiệu suất tiềm năng và các chiến lược giảm thiểu

## Tài nguyên bổ sung

- [Tài liệu Azure OpenAI](https://learn.microsoft.com/en-us/azure/ai-services/openai/)
- [Tài liệu Microsoft Foundry](https://learn.microsoft.com/azure/foundry/)

---

## Tiếp theo là gì

Ở Giai đoạn 3, hãy bắt đầu với [OAuth](./mcp-oauth2-demo/README.md). Ở Giai đoạn 5,
hãy bắt đầu với [tích hợp](./mcp-integration/README.md) hoặc dùng bảng bài học để chọn một chủ đề nâng cao
Sau khi hoàn thành các chủ đề đã chọn, hãy tiếp tục đến
[đóng góp cho cộng đồng](../06-CommunityContributions/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Tuyên bố miễn trừ trách nhiệm**:
Tài liệu này đã được dịch bằng dịch vụ dịch thuật AI [Co-op Translator](https://github.com/Azure/co-op-translator). Mặc dù chúng tôi cố gắng đảm bảo độ chính xác, xin lưu ý rằng bản dịch tự động có thể chứa lỗi hoặc sai sót. Tài liệu gốc bằng ngôn ngữ gốc nên được coi là nguồn tin chính thức. Đối với thông tin quan trọng, nên sử dụng dịch vụ dịch thuật chuyên nghiệp bởi con người. Chúng tôi không chịu trách nhiệm về bất kỳ hiểu lầm hoặc giải thích sai nào phát sinh từ việc sử dụng bản dịch này.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->