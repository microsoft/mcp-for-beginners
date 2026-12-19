# Giao thức ngữ cảnh mô hình (MCP) cho người mới bắt đầu

![MCP dành cho người mới bắt đầu](../../translated_images/vi/mcp-beginners.2ce2b317996369ff.webp) 

[![Người đóng góp trên GitHub](https://img.shields.io/github/contributors/microsoft/mcp-for-beginners.svg)](https://GitHub.com/microsoft/mcp-for-beginners/graphs/contributors)
[![Vấn đề trên GitHub](https://img.shields.io/github/issues/microsoft/mcp-for-beginners.svg)](https://GitHub.com/microsoft/mcp-for-beginners/issues)
[![Yêu cầu kéo trên GitHub](https://img.shields.io/github/issues-pr/microsoft/mcp-for-beginners.svg)](https://GitHub.com/microsoft/mcp-for-beginners/pulls)
[![Chào mừng các yêu cầu kéo](https://img.shields.io/badge/PRs-welcome-brightgreen.svg?style=flat-square)](http://makeapullrequest.com)
[![Danh sách hàng đầu MCP](https://mcptoplist.com/badge/mcp.so%2Fmcp-for-beginners%2Fmicrosoft.svg)](https://mcptoplist.com/server/mcp.so%2Fmcp-for-beginners%2Fmicrosoft)

[![Người theo dõi trên GitHub](https://img.shields.io/github/watchers/microsoft/mcp-for-beginners.svg?style=social&label=Watch)](https://github.com/microsoft/mcp-for-beginners)
[![Fork trên GitHub](https://img.shields.io/github/forks/microsoft/mcp-for-beginners.svg?style=social&label=Fork)](https://GitHub.com/microsoft/mcp-for-beginners/fork)
[![Sao trên GitHub](https://img.shields.io/github/stars/microsoft/mcp-for-beginners?style=social&label=Star)](https://github.com/microsoft/mcp-for-beginners)


[![Discord Microsoft Foundry](https://dcbadge.limes.pink/api/server/nTYy5BXMWG)](https://discord.gg/nTYy5BXMWG)

Chương trình giảng dạy mã nguồn mở này giới thiệu những kiến thức cơ bản về Giao thức ngữ cảnh mô hình (MCP) thông qua các ví dụ thực tế, đa ngôn ngữ bằng .NET (C#), Java, TypeScript, JavaScript, Rust và Python. Chương trình được thiết kế cho nhà phát triển, tập trung vào các kỹ thuật thực tiễn để xây dựng quy trình làm việc AI theo mô-đun, có khả năng mở rộng và bảo mật, từ máy chủ dựa trên yêu cầu đầu tiên cho đến khám phá, cấp quyền, kiểm thử, triển khai, định tuyến và mở rộng quy mô.

## Bạn sẽ học được gì

- Giải thích các máy chủ, máy khách và máy chủ MCP cùng khả năng của chúng.
- Giải thích cách hoạt động của mô hình không trạng thái, dựa trên yêu cầu của MCP: không cần thiết lập phiên, các máy chủ tự mô tả bằng `server/discover`, và mỗi yêu cầu mang theo siêu dữ liệu riêng.
- Xây dựng và kiểm thử máy chủ MCP, rồi kết nối máy khách.
- Áp dụng các biện pháp bảo mật cho ứng dụng MCP.
- Sử dụng MCP trong các dự án thực tiễn và khám phá những mô hình nâng cao.

## Bắt đầu nhanh

Bạn cần có kiến thức lập trình cơ bản, [Git](https://git-scm.com/downloads), [Visual Studio Code](https://code.visualstudio.com/), và [Node.js 26.14.0 LTS](https://nodejs.org/dist/v26.14.0/), bao gồm npm.

1. Sao chép kho lưu trữ và mở trong VS Code:

   ```bash
   git clone https://github.com/microsoft/mcp-for-beginners.git
   cd mcp-for-beginners
   code .
   ```

   Để tải xuống mà không có bản dịch, hãy dùng hướng dẫn sparse-checkout trong [Hỗ trợ đa ngôn ngữ](#multi-language-support).
2. Cài đặt và xây dựng mẫu [máy chủ đầu tiên bằng TypeScript](./03-GettingStarted/01-first-server/solution/typescript/README.md):

   ```bash
   cd 03-GettingStarted/01-first-server/solution/typescript
   npm ci
   npm run build
   ```

3. Chạy `npm run inspector` theo hướng dẫn trong mẫu. Dùng bản phát hành Inspector 2.18.0 đã vá, chọn giao thức hiện đại, kết nối và gọi `add` bằng `1` và `2`; kết quả sẽ là `3`. [Hướng dẫn Inspector](./03-GettingStarted/13-mcp-inspector/README.md) giải thích về công cụ và khuyến cáo bảo mật 2.17.0.

   Nếu gói Inspector không có trong kho đăng ký của bạn, hãy làm theo [hướng dẫn xây dựng từ mã nguồn](./10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/inspector/README.md), rồi chạy lệnh này từ thư mục mẫu, thay `<inspector-cli-path>` bằng đường dẫn đến CLI đã xây dựng:

   ```bash
   node "<inspector-cli-path>" node build/index.js stdio --method tools/call --tool-name add --tool-arg a=1 b=2 --protocol-era modern
   ```
4. Tiếp tục với bài học [máy chủ đầu tiên](./03-GettingStarted/01-first-server/README.md) và [lộ trình học tập](#your-learning-journey). Để dùng ngôn ngữ khác, hãy chọn một [mẫu máy tính](#basic-mcp-calculator-samples), chẳng hạn như [máy tính Python](./03-GettingStarted/samples/python/README.md).

## Phiên bản MCP

Chương trình này hướng đến [đặc tả MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28). MCP sử dụng phiên bản giao thức theo ngày; xem [quản lý phiên bản đặc tả](https://modelcontextprotocol.io/specification/versioning) và [Những thay đổi trong MCP](./01-CoreConcepts/mcp-2026-07-28.md) để biết chi tiết.

Phiên bản `2026-07-28` loại bỏ `initialize` bắt tay và `Mcp-Session-Id` phiên giao thức. Bạn không cần mở phiên trước khi gọi công cụ: mỗi yêu cầu bao gồm phiên bản giao thức và các khả năng của máy khách, và máy khách có thể gọi `server/discover` trước để tìm hiểu những gì máy chủ hỗ trợ. Ứng dụng vẫn có thể duy trì trạng thái riêng; MCP chỉ không yêu cầu giao thức mang trạng thái đó. Các bài học cố ý duy trì hành vi cũ sẽ được đánh dấu là cũ.

## Trạng thái hiện tại

Tính đến ngày 4 tháng 12 năm 2026, các bài học và mẫu chính thức trong mô-đun 00-12 hướng đến MCP `2026-07-28`. Máy chủ, máy chủ lưu trữ và nhà cung cấp bên ngoài được đề cập trong các bài học có thể hỗ trợ những phiên bản khác.

- **Kiểm tra tự động:** Quy trình làm việc [xác thực mẫu](https://github.com/microsoft/mcp-for-beginners/actions/runs/48531343374) ([định nghĩa](../../.github/workflows/samples-ci.yml)) đã vượt qua 60 tác vụ trên `main` tại commit `7977ad14`; một tác vụ có điều kiện đã bị bỏ qua. Quy trình này bao gồm Rust, Java, JavaScript và TypeScript, .NET, cùng Python. Một số tác vụ là bộ kiểm thử dùng chung, bao quát nhiều mẫu. Các thay đổi tiếp theo được xác thực trong những yêu cầu kéo riêng.
- **Những điều các bước kiểm tra không chứng minh:** Chúng chạy các bản dựng và kiểm thử ngoại tuyến. Chúng không chạy mọi đoạn mã trong bài học và không thử nghiệm các nhà cung cấp mô hình hoặc đám mây trực tiếp, quy trình đăng nhập hay công cụ đồ họa. Hãy xem điều kiện tiên quyết của từng bài học để biết các bước cần tài khoản hoặc tài nguyên riêng.
- **Chi tiết và lịch sử:** Nhật ký [thay đổi](./changelog.md) liệt kê các thay đổi chương trình học theo ngày. [Báo cáo khắc phục](./REMEDIATION_REPORT.md) ghi lại phạm vi xác minh và những thiếu sót còn lại, còn [báo cáo kiểm tra](./AUDIT_REPORT.md) là mốc cơ sở lịch sử ngày 2 tháng 12.
- **Bản dịch:** Chỉ các tệp tiếng Anh được cập nhật thủ công. Các bản dịch được tạo tự động và có thể chưa theo kịp những thay đổi gần đây trong bản tiếng Anh.

## Lộ trình học tập

Hãy theo các giai đoạn theo thứ tự hoặc dùng bảng chương trình học để chọn chủ đề.

1. **Tìm hiểu:** Bắt đầu với [phần giới thiệu](./00-Introduction/README.md) và [các khái niệm cốt lõi](./01-CoreConcepts/README.md).
2. **Xây dựng:** Tạo [máy chủ đầu tiên](./03-GettingStarted/01-first-server/README.md), [máy khách](./03-GettingStarted/02-client/README.md), và [máy khách LLM](./03-GettingStarted/03-llm-client/README.md). Sau đó khám phá [VS Code](./03-GettingStarted/04-vscode/README.md), [stdio](./03-GettingStarted/05-stdio-server/README.md), [HTTP truyền luồng](./03-GettingStarted/06-http-streaming/README.md), và [Inspector](./03-GettingStarted/13-mcp-inspector/README.md). Tùy chọn, hãy thử [Foundry Toolkit](./03-GettingStarted/07-aitk/README.md) và các [máy chủ MCP](./03-GettingStarted/12-mcp-hosts/README.md).
3. **Bảo mật:** Tìm hiểu [bảo mật](./02-Security/README.md), [xác thực đơn giản](./03-GettingStarted/11-simple-auth/README.md), [OAuth](./05-AdvancedTopics/mcp-oauth2-demo/README.md), và [Microsoft Entra ID](./05-AdvancedTopics/mcp-security-entra/README.md).
4. **Áp dụng:** Khám phá [kiểm thử](./03-GettingStarted/08-testing/README.md), [triển khai](./03-GettingStarted/09-deployment/README.md), [triển khai thực tiễn](./04-PracticalImplementation/README.md), [các phương pháp hay nhất](./08-BestPractices/README.md), và [nghiên cứu tình huống](./09-CaseStudy/README.md).
5. **Tìm hiểu thêm:** Chọn trong số các [chủ đề nâng cao](./05-AdvancedTopics/README.md), [đóng góp từ cộng đồng](./06-CommunityContributions/README.md), [bài học áp dụng sớm](./07-LessonsfromEarlyAdoption/README.md), [hội thảo thực hành](./10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/README.md), [bài thực hành cơ sở dữ liệu](./11-MCPServerHandsOnLabs/README.md), và [công cụ](./12-tooling/README.md). Tùy chọn, hãy khám phá [cách sử dụng máy chủ nâng cao](./03-GettingStarted/10-advanced/README.md), [tính năng gợi ý MRTR](./05-AdvancedTopics/mcp-protocol-features/README.md), và [MCP Apps](./03-GettingStarted/15-mcp-apps/README.md).

## Chương trình học đầy đủ

Thời lượng chỉ là ước tính để lập kế hoạch, không phải thời gian đo được; chưa tính thời gian thiết lập, tải xuống và cấp phát tài nguyên đám mây. Chỉ mục dùng để điều hướng, không phải các bài học có thời lượng bổ sung. **Người mới bắt đầu** không yêu cầu kinh nghiệm về MCP; **trung cấp** giả định bạn có thể xây dựng một công cụ cục bộ; **nâng cao** giả định bạn có thể bảo mật và kiểm thử công cụ đó. Mỗi bài học được liên kết có các điều kiện tiên quyết riêng.

| Mô-đun | Chủ đề | Mô tả | Liên kết | Cấp độ | Thời lượng ước tính |
|--------|-------|-------------|------|-------|----------------|
| 00 | Giới thiệu về MCP | Tổng quan về Giao thức ngữ cảnh mô hình và tầm quan trọng của giao thức này trong quy trình AI | [Đọc thêm](./00-Introduction/README.md) | Người mới bắt đầu | 20–40 phút |
| 0.1 | Bảng thuật ngữ MCP | Định nghĩa dễ hiểu về máy chủ lưu trữ, máy khách, máy chủ, khám phá, cấp quyền và các thuật ngữ cốt lõi khác | [Bảng thuật ngữ](./00-Introduction/glossary.md) | Người mới bắt đầu | Tài liệu tham khảo |
| 01 | Giải thích các khái niệm cốt lõi | Khám phá chuyên sâu các khái niệm cốt lõi của MCP | [Đọc thêm](./01-CoreConcepts/README.md) | Người mới bắt đầu | 20–40 phút |
| 1.1 | Những thay đổi trong MCP (2026-07-28) | Giao thức không trạng thái, khung Extensions và các tính năng bị ngừng hỗ trợ trong đặc tả hiện tại | [Hướng dẫn](./01-CoreConcepts/mcp-2026-07-28.md) | Người mới bắt đầu | 20–40 phút |
| 02 | Bảo mật trong MCP | Các mối đe dọa bảo mật và phương pháp hay nhất; danh sách kiểm tra dành cho doanh nghiệp là tùy chọn | [Đọc thêm](./02-Security/README.md) | Người mới bắt đầu | 20–40 phút |
| 2.1 | Cấp quyền CIMD và DCR | So sánh đăng ký CIMD được ưu tiên với phương án dự phòng DCR đã lỗi thời bằng máy chủ MCP được bảo vệ | [Mẫu](./02-Security/samples/cimd-dcr-auth/README.md) | Nâng cao | 60–120 phút |
| 03 | Bắt đầu với MCP | Thiết lập môi trường, máy chủ cơ bản/máy khách, tích hợp | [Đọc thêm](./03-GettingStarted/README.md) | Người mới bắt đầu | Điều hướng |
| 3.1 | Máy chủ đầu tiên | Tạo máy chủ MCP đầu tiên | [Hướng dẫn](./03-GettingStarted/01-first-server/README.md) | Người mới bắt đầu | 45–90 phút |
| 3.2 | Máy khách đầu tiên | Phát triển máy khách MCP cơ bản | [Hướng dẫn](./03-GettingStarted/02-client/README.md) | Người mới bắt đầu | 45–90 phút |
| 3.3 | Máy khách với LLM | Tích hợp mô hình ngôn ngữ lớn | [Hướng dẫn](./03-GettingStarted/03-llm-client/README.md) | Người mới bắt đầu | 45–90 phút |
| 3.4 | Tích hợp VS Code | Sử dụng máy chủ MCP trong VS Code | [Hướng dẫn](./03-GettingStarted/04-vscode/README.md) | Người mới bắt đầu | 45–90 phút |
| 3.5 | Máy chủ stdio | Tạo máy chủ bằng phương thức truyền tải stdio | [Hướng dẫn](./03-GettingStarted/05-stdio-server/README.md) | Người mới bắt đầu | 45–90 phút |
| 3.6 | Truyền luồng HTTP | Triển khai truyền luồng HTTP trong MCP | [Hướng dẫn](./03-GettingStarted/06-http-streaming/README.md) | Người mới bắt đầu | 45–90 phút |
| 3.7 | Microsoft Foundry Toolkit | Sử dụng Microsoft Foundry Toolkit với MCP | [Hướng dẫn](./03-GettingStarted/07-aitk/README.md) | Người mới bắt đầu | 45–90 phút |
| 3.8 | Kiểm thử | Kiểm thử việc triển khai máy chủ MCP | [Hướng dẫn](./03-GettingStarted/08-testing/README.md) | Trung cấp | 45–90 phút |
| 3.9 | Triển khai | Triển khai máy chủ MCP vào môi trường sản xuất | [Hướng dẫn](./03-GettingStarted/09-deployment/README.md) | Trung cấp | 60–120 phút |
| 3.10 | Cách sử dụng máy chủ nâng cao | Sử dụng máy chủ nâng cao để dùng các tính năng cao cấp và cải thiện kiến trúc | [Hướng dẫn](./03-GettingStarted/10-advanced/README.md) | Nâng cao | 60–120 phút |
| 3.11 | Xác thực đơn giản | Chương trình hướng dẫn xác thực từ đầu và RBAC | [Hướng dẫn](./03-GettingStarted/11-simple-auth/README.md) | Trung cấp | 60–120 phút |
| 3.12 | Máy chủ lưu trữ MCP | Cấu hình Claude Desktop, Cursor, Cline và các máy chủ lưu trữ MCP khác | [Hướng dẫn](./03-GettingStarted/12-mcp-hosts/README.md) | Người mới bắt đầu | 45–90 phút |
| 3.13 | MCP Inspector | Gỡ lỗi và kiểm thử máy chủ MCP bằng công cụ Inspector | [Hướng dẫn](./03-GettingStarted/13-mcp-inspector/README.md) | Người mới bắt đầu | 30–45 phút |
| 3.14 | Hỏi người dùng hoặc mô hình (đã chuyển) | Giữ lại để hỗ trợ dấu trang cũ: hỏi người dùng ở mục 3.18, hỏi mô hình ở mục 5.6 hoặc 3.3 | [Tiếp theo nên xem gì](./03-GettingStarted/14-sampling/README.md) | Tài liệu tham khảo | 5 phút |
| 3.15 | MCP Apps | Xây dựng MCP Apps | [Hướng dẫn](./03-GettingStarted/15-mcp-apps/README.md) | Nâng cao | 60–120 phút |
| 3.16 | Foundry Toolbox là gì? | **Tùy chọn – cần có đám mây.** Liệt kê các công cụ trong hộp công cụ Microsoft Foundry bằng MCP Inspector và Python; cần Azure (tài nguyên trả phí) | [Hướng dẫn](./03-GettingStarted/16-foundry-toolbox/README.md) | Trung cấp | 30–45 phút |
| 3.17 | Yêu cầu không trạng thái và các handle tường minh | Khám phá, siêu dữ liệu, giỏ hàng gắn với bên gọi và hai bản sao phía sau định tuyến luân phiên; Python, TypeScript, C#, cùng các bản chuyển thể cốt lõi bằng Java và Rust | [Hướng dẫn](./03-GettingStarted/17-stateless-core/README.md) | Trung cấp | 45–60 phút |
| 3.18 | Đầu vào của người dùng qua nhiều lượt | Gợi ý yêu cầu, sự đồng ý tường minh, trạng thái tiếp tục được bảo vệ và thử lại an toàn; chế độ URL đặt câu hỏi trong trình duyệt mà không để lộ thông tin xác thực; Python, TypeScript, C#, cùng ứng dụng Java tương thích chế độ URL | [Hướng dẫn](./03-GettingStarted/18-multi-round-trip/README.md) | Trung cấp | 45–60 phút |
| 3.19 | Đăng ký nhận sự kiện thay đổi | Theo dõi thay đổi, xác nhận, lọc, đăng ký lại sau khi luồng bị ngắt và loại trùng các lần thử lại bằng khóa thao tác; Python | [Hướng dẫn](./03-GettingStarted/19-subscriptions/README.md) | Trung cấp | 30–45 phút |
| 3.20 | Di chuyển một đối tác tháng 11 | Thăm dò các đối tác cũ và mới, chỉ dự phòng khi được phép và tuyệt đối không dự phòng khi gặp lỗi xác thực, đồng thời chứng minh phiên bản nào đã chạy bằng dấu vết trên dây; bài thực hành Python với các thẻ di chuyển cho Python, TypeScript, C#, Java và Rust | [Hướng dẫn](./03-GettingStarted/20-migrate-legacy-peer/README.md) | Nâng cao | 60–75 phút |
| 04 | Triển khai thực tế | SDK, gỡ lỗi, kiểm thử, mẫu lời nhắc có thể tái sử dụng | [Tìm hiểu thêm](./04-PracticalImplementation/README.md) | Trung cấp | 60–120 phút |
| 4.1 | Phân trang | Xử lý tập kết quả lớn bằng phân trang dựa trên con trỏ | [Hướng dẫn](./04-PracticalImplementation/pagination/README.md) | Trung cấp | 45–90 phút |
| 4.2 | Bộ nhớ đệm | Lưu danh mục vào bộ nhớ đệm mà không chia sẻ dữ liệu của một bên thuê: `ttlMs`, `cacheScope`, bộ nhớ đệm riêng cho từng ngữ cảnh ủy quyền và vô hiệu hóa khi có thay đổi | [Hướng dẫn](./04-PracticalImplementation/caching/README.md) | Trung cấp | 30–45 phút |
| 05 | Chủ đề nâng cao về MCP | AI đa phương thức, mở rộng quy mô, sử dụng trong doanh nghiệp | [Tìm hiểu thêm](./05-AdvancedTopics/README.md) | Nâng cao | Điều hướng |
| 5.1 | Tích hợp Azure | Tích hợp MCP với Azure | [Hướng dẫn](./05-AdvancedTopics/mcp-integration/README.md) | Nâng cao | 60–120 phút |
| 5.2 | Đa phương thức | Làm việc với nhiều phương thức | [Hướng dẫn](./05-AdvancedTopics/mcp-multi-modality/README.md) | Nâng cao | 60–120 phút |
| 5.3 | Bản minh họa OAuth2 | Triển khai xác thực OAuth2 | [Hướng dẫn](./05-AdvancedTopics/mcp-oauth2-demo/README.md) | Trung cấp | 60–120 phút |
| 5.4 | Ngữ cảnh tường minh | Sử dụng đối số, URI tài nguyên và handle do máy chủ cấp; Roots cũ không còn được khuyến nghị trong MCP `2026-07-28` | [Hướng dẫn](./05-AdvancedTopics/mcp-root-contexts/README.md) | Nâng cao | 60–120 phút |
| 5.5 | Định tuyến | Chiến lược định tuyến MCP | [Hướng dẫn](./05-AdvancedTopics/mcp-routing/README.md) | Nâng cao | 60–120 phút |
| 5.6 | Gọi trực tiếp mô hình | Tạo nội dung trực tiếp bằng nhà cung cấp mô hình, với giới hạn chi phí và sự đồng ý riêng; Sampling cũ không còn được khuyến nghị trong MCP `2026-07-28` | [Hướng dẫn](./05-AdvancedTopics/mcp-sampling/README.md) | Nâng cao | 60–120 phút |
| 5.7 | Mở rộng quy mô | Mở rộng quy mô các triển khai MCP | [Hướng dẫn](./05-AdvancedTopics/mcp-scaling/README.md) | Nâng cao | 60–120 phút |
| 5.8 | Bảo mật | Các cân nhắc bảo mật nâng cao | [Hướng dẫn](./05-AdvancedTopics/mcp-security/README.md) | Nâng cao | 60–120 phút |
| 5.9 | Tìm kiếm trên web | Triển khai khả năng tìm kiếm trên web | [Hướng dẫn](./05-AdvancedTopics/web-search-mcp/README.md) | Nâng cao | 60–120 phút |
| 5.10 | Truyền phát thời gian thực | Xây dựng chức năng truyền phát thời gian thực | [Hướng dẫn](./05-AdvancedTopics/mcp-realtimestreaming/README.md) | Nâng cao | 60–120 phút |
| 5.11 | Tìm kiếm thời gian thực | Triển khai tìm kiếm thời gian thực | [Hướng dẫn](./05-AdvancedTopics/mcp-realtimesearch/README.md) | Nâng cao | 60–120 phút |
| 5.12 | Xác thực Entra ID | Xác thực bằng Microsoft Entra ID | [Hướng dẫn](./05-AdvancedTopics/mcp-security-entra/README.md) | Trung cấp | 60–120 phút |
| 5.13 | Tích hợp Foundry | Tích hợp với Microsoft Foundry | [Hướng dẫn](./05-AdvancedTopics/mcp-foundry-agent-integration/README.md) | Nâng cao | 60–120 phút |
| 5.14 | Thiết kế ngữ cảnh | Các kỹ thuật thiết kế ngữ cảnh hiệu quả | [Hướng dẫn](./05-AdvancedTopics/mcp-contextengineering/README.md) | Nâng cao | 60–120 phút |
| 5.15 | Vận chuyển tùy chỉnh MCP | Triển khai vận chuyển tùy chỉnh | [Hướng dẫn](./05-AdvancedTopics/mcp-transport/README.md) | Nâng cao | 60–120 phút |
| 5.16 | Tính năng giao thức | Thông báo tiến độ, hủy, mẫu tài nguyên | [Hướng dẫn](./05-AdvancedTopics/mcp-protocol-features/README.md) | Nâng cao | 60–120 phút |
| 5.17 | Lập luận đối kháng đa tác tử | Hai tác tử tranh luận hai phía đối lập bằng các công cụ MCP dùng chung, được một tác tử giám khảo đánh giá | [Hướng dẫn](./05-AdvancedTopics/mcp-adversarial-agents/README.md) | Nâng cao | 60–120 phút |
| 5.18 | Tác tử được lưu trữ với Foundry Toolbox | **Tùy chọn – cần có đám mây.** Tác tử được lưu trữ bằng Python hoặc .NET, sử dụng Foundry toolbox, có bước kiểm tra phê duyệt phía bên gọi, ghim phiên bản và tìm kiếm công cụ; cần Azure (tài nguyên trả phí) | [Hướng dẫn](./05-AdvancedTopics/mcp-foundry-toolbox/README.md) | Nâng cao | 60–90 phút |
| 5.19 | Phần mở rộng beta | **Tự chọn.** So sánh Skills, Server Cards và Events theo từng giai đoạn vòng đời; chạy bộ dữ liệu giả lập Events cục bộ ở chế độ thăm dò | [Hướng dẫn](./05-AdvancedTopics/mcp-beta-extensions/README.md) | Nâng cao | 45–60 phút |
| 5.20 | Phần mở rộng Tasks | Trả về một tác vụ, không phải lời hứa: chọn tham gia, thăm dò trạng thái, cung cấp đầu vào, hủy và tiếp tục sau khi khởi động lại (Phần mở rộng beta); Python, C# | [Hướng dẫn](./05-AdvancedTopics/mcp-tasks/README.md) | Nâng cao | 60–75 phút |
| 5.21 | Chính sách cổng kết nối | Ủy quyền cho yêu cầu mà cổng kết nối thực sự chuyển tiếp: kiểm tra định tuyến và `Mcp-Param-*` các tiêu đề so với phần thân, ủy quyền dựa trên token, yêu cầu phạm vi quyền cao hơn khi cần, truyền tiếp ngữ cảnh dấu vết W3C và thử lại an toàn các thao tác ghi bị mất; Python, TypeScript; chính sách APIM tùy chọn | [Hướng dẫn](./05-AdvancedTopics/mcp-gateway-policy/README.md) | Nâng cao | 75–90 phút |
| 5.22 | Xác thực doanh nghiệp (tự chọn) | Ai đã cấp token này và token dành cho ai? So sánh ủy quyền người dùng, thông tin xác thực ứng dụng (M2M) và quy trình trao đổi Enterprise-Managed Authorization ID-JAG theo bên cấp và đối tượng nhận, chỉ dùng bên cấp cục bộ; Python, TypeScript | [Hướng dẫn](./05-AdvancedTopics/mcp-enterprise-auth/README.md) | Nâng cao | 60–90 phút |
| 06 | Đóng góp cho cộng đồng | Cách đóng góp cho hệ sinh thái MCP | [Hướng dẫn](./06-CommunityContributions/README.md) | Trung cấp | 20–40 phút |
| 6.1 | Khám phá không đồng nghĩa với tin cậy | Xác thực mục đăng ký, ghim định nghĩa công cụ và tách biệt việc khám phá khỏi quyền hạn | [Hướng dẫn](./06-CommunityContributions/discover-vs-trust/README.md) | Trung cấp | 45–60 phút |
| 07 | Bài học từ giai đoạn ứng dụng ban đầu | Câu chuyện triển khai thực tế | [Hướng dẫn](./07-LessonsfromEarlyAdoption/README.md) | Trung cấp | 20–40 phút |
| 7.1 | Máy chủ MCP của Microsoft | Khám phá các ví dụ về máy chủ MCP của Microsoft | [Hướng dẫn](./07-LessonsfromEarlyAdoption/microsoft-mcp-servers.md) | Trung cấp | 20–40 phút |
| 08 | Các phương pháp hay nhất cho MCP | Hiệu năng, khả năng chịu lỗi, khả năng phục hồi | [Hướng dẫn](./08-BestPractices/README.md) | Trung cấp | 20–40 phút |
| 8.1 | Sidecar về độ tin cậy | Khám phá các mẫu về độ tin cậy | [Hướng dẫn](./08-BestPractices/reliability-sidecars/README.md) | Trung cấp | 60–120 phút |
| 8.2 | Thiết kế công cụ | Thiết kế công cụ để mô hình có thể lựa chọn và ứng dụng khách có thể tin cậy: kết quả có cấu trúc, giới hạn lược đồ, định nghĩa được ghim | [Hướng dẫn](./08-BestPractices/tool-design/README.md) | Trung cấp | 60–90 phút |
| 09 | Nghiên cứu tình huống MCP | Ví dụ triển khai thực tế | [Hướng dẫn](./09-CaseStudy/README.md) | Trung cấp | 20–40 phút |
| 9.1 | Nghiên cứu tình huống MCP về tài liệu | Khám phá tình huống máy chủ tài liệu | [Hướng dẫn](./09-CaseStudy/docs-mcp/README.md) | Trung cấp | 45–90 phút |
| 10 | Hội thảo thực hành | Xây dựng máy chủ MCP bằng Microsoft Foundry Toolkit | [Hội thảo](./10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/README.md) | Trung cấp | Điều hướng |
| 10.1 | Mô hình và tác tử | Khám phá mô hình và tác tử | [Bài thực hành 1](./10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab1/README.md) | Trung cấp | 45–90 phút |
| 10.2 | Tác tử trình duyệt | Kết nối tác tử trình duyệt | [Bài thực hành 2](./10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab2/README.md) | Trung cấp | 45–90 phút |
| 10.3 | Máy chủ thời tiết | Xây dựng máy chủ thời tiết | [Bài thực hành 3](./10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab3/README.md) | Trung cấp | 45–90 phút |
| 10.4 | Quy trình phát triển | Tự động hóa quy trình làm việc với Git và trình soạn thảo | [Bài thực hành 4](./10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab4/README.md) | Trung cấp | 45–90 phút |
| 11 | Tích hợp cơ sở dữ liệu với máy chủ MCP | Lộ trình học thực hành toàn diện gồm 13 bài thực hành về tích hợp PostgreSQL | [Bài thực hành](./11-MCPServerHandsOnLabs/README.md) | Nâng cao | Điều hướng |
| 11.1 | Giới thiệu | Tổng quan về MCP tích hợp cơ sở dữ liệu và trường hợp sử dụng phân tích bán lẻ | [Bài thực hành 00](./11-MCPServerHandsOnLabs/00-Introduction/README.md) | Nâng cao | 45–90 phút mỗi bài |
| 11.2 | Kiến trúc cốt lõi | Tìm hiểu kiến trúc máy chủ MCP, các lớp cơ sở dữ liệu và mẫu bảo mật | [Bài thực hành 01](./11-MCPServerHandsOnLabs/01-Architecture/README.md) | Nâng cao | 45–90 phút mỗi bài |
| 11.3 | Bảo mật và đa khách thuê | Bảo mật cấp hàng, xác thực và truy cập dữ liệu đa khách thuê | [Bài thực hành 02](./11-MCPServerHandsOnLabs/02-Security/README.md) | Nâng cao | 45–90 phút mỗi bài |
| 11.4 | Thiết lập môi trường | Thiết lập môi trường phát triển, Docker và tài nguyên Azure | [Bài thực hành 03](./11-MCPServerHandsOnLabs/03-Setup/README.md) | Nâng cao | 45–90 phút mỗi bài |
| 11.5 | Thiết kế cơ sở dữ liệu | Thiết lập PostgreSQL, thiết kế lược đồ bán lẻ và dữ liệu mẫu | [Bài thực hành 04](./11-MCPServerHandsOnLabs/04-Database/README.md) | Nâng cao | 45–90 phút mỗi bài |
| 11.6 | Triển khai máy chủ MCP | Xây dựng máy chủ tích hợp cơ sở dữ liệu | [Bài thực hành 05](./11-MCPServerHandsOnLabs/05-MCP-Server/README.md) | Nâng cao | 45–90 phút mỗi bài |
| 11.7 | Phát triển công cụ | Tạo công cụ truy vấn cơ sở dữ liệu và kiểm tra cấu trúc lược đồ | [Bài thực hành 06](./11-MCPServerHandsOnLabs/06-Tools/README.md) | Nâng cao | 45–90 phút mỗi bài |
| 11.8 | Tìm kiếm ngữ nghĩa | Triển khai embedding vector với Azure OpenAI và pgvector | [Bài thực hành 07](./11-MCPServerHandsOnLabs/07-Semantic-Search/README.md) | Nâng cao | 45–90 phút mỗi bài |
| 11.9 | Kiểm thử và gỡ lỗi | Chiến lược kiểm thử, công cụ gỡ lỗi và phương pháp xác thực | [Bài thực hành 08](./11-MCPServerHandsOnLabs/08-Testing/README.md) | Nâng cao | 45–90 phút mỗi bài |
| 11.10 | Tích hợp VS Code | Cấu hình tích hợp MCP trong VS Code và sử dụng AI Chat | [Bài thực hành 09](./11-MCPServerHandsOnLabs/09-VS-Code/README.md) | Nâng cao | 45–90 phút mỗi bài |
| 11.11 | Chiến lược triển khai | Triển khai Docker, Azure Container Apps và các cân nhắc về mở rộng quy mô | [Bài thực hành 10](./11-MCPServerHandsOnLabs/10-Deployment/README.md) | Nâng cao | 45–90 phút mỗi bài |
| 11.11a | Hai bản sao thực | **Tự chọn.** Chạy cùng một lệnh gọi trên hai tiến trình bản sao dùng chung kho lưu trữ, khởi động lại một tiến trình, thử lại an toàn và liên kết các dấu vết; mẫu Azure có giới hạn ngân sách, tùy chọn | [Hướng dẫn](./11-MCPServerHandsOnLabs/10-Deployment/two-replicas/README.md) | Nâng cao | 45–60 phút |
| 11.12 | Giám sát | Application Insights, ghi nhật ký, giám sát hiệu năng | [Bài thực hành 11](./11-MCPServerHandsOnLabs/11-Monitoring/README.md) | Nâng cao | 45–90 phút mỗi bài |
| 11.13 | Các phương pháp hay nhất | Tối ưu hiệu năng, tăng cường bảo mật và mẹo triển khai thực tế | [Bài thực hành 12](./11-MCPServerHandsOnLabs/12-Best-Practices/README.md) | Nâng cao | 45–90 phút mỗi bài |
| 12 | Công cụ | Kết nối máy chủ MCP với ứng dụng máy chủ | [Hướng dẫn](./12-tooling/README.md) | Trung cấp | 20–40 phút |
| 12.1 | Ứng dụng Copilot | Sử dụng máy chủ MCP trong ứng dụng Copilot | [Hướng dẫn](./12-tooling/01-copilot-app/README.md) | Trung cấp | 45–90 phút |

## Dự án mã mẫu

Hãy chọn một mẫu máy tính để bắt đầu, sau đó khám phá các triển khai thực tế.

### Mẫu máy tính MCP cơ bản

| Ngôn ngữ | Mô tả | Liên kết |
|----------|-------------|------|
| C# | Ví dụ về máy chủ MCP | [Xem mã](./03-GettingStarted/samples/csharp/README.md) |
| Java | Máy tính MCP | [Xem mã](./03-GettingStarted/samples/java/calculator/README.md) |
| JavaScript | Bản minh họa MCP | [Xem mã](./03-GettingStarted/samples/javascript/README.md) |
| Python | Máy chủ MCP | [Xem mã](./03-GettingStarted/samples/python/README.md) |
| TypeScript | Ví dụ MCP | [Xem mã](./03-GettingStarted/samples/typescript/README.md) |
| Rust | Ví dụ MCP | [Xem mã](./03-GettingStarted/samples/rust/README.md) |

### Các cách triển khai MCP nâng cao

| Ngôn ngữ | Mô tả | Liên kết |
|----------|-------------|------|
| C# | Mẫu nâng cao | [Xem mã](./04-PracticalImplementation/samples/csharp/README.md) |
| Java với Spring | Ví dụ ứng dụng container | [Xem mã](./04-PracticalImplementation/samples/java/containerapp/README.md) |
| JavaScript | Mẫu nâng cao | [Xem mã](./04-PracticalImplementation/samples/javascript/README.md) |
| Python | Cách triển khai phức tạp | [Xem mã](./04-PracticalImplementation/samples/python/README.md) |
| TypeScript | Mẫu container | [Xem mã](./04-PracticalImplementation/samples/typescript/README.md) |

## Kiến thức nền tảng cần thiết

MCP là một giao thức: một tập hợp quy tắc chung để trao đổi thông tin. Một MCP **host** là một ứng dụng quản lý các tương tác với mô hình và tạo một **máy khách** cho mỗi **máy chủ MCP** mà nó kết nối. Mỗi máy khách chỉ giao tiếp với một máy chủ duy nhất. Máy chủ cung cấp các khả năng như công cụ, tài nguyên và lời nhắc. Bản thân mô hình không phải là máy khách MCP.

## Trợ giúp và tài nguyên

- Hãy dùng [hướng dẫn học tập](./study_guide.md) để xem sơ đồ trực quan và các lộ trình học được đề xuất, [bảng thuật ngữ](./00-Introduction/glossary.md) để tra cứu các thuật ngữ chưa quen thuộc, và [nhật ký thay đổi](./changelog.md) để theo dõi các cập nhật chương trình học.
- Tham gia [Discord của Microsoft Foundry](https://discord.gg/nTYy5BXMWG) để thảo luận về MCP, hoặc truy cập [Diễn đàn dành cho nhà phát triển Microsoft Foundry](https://aka.ms/foundry/forum) để gửi phản hồi về sản phẩm và báo lỗi.
- Khám phá [tài liệu MCP](https://modelcontextprotocol.io/) và [cộng đồng MCP](https://modelcontextprotocol.io/community/communication).

### Hỗ trợ đa ngôn ngữ

#### Bản dịch được duy trì bằng [Co-op Translator](https://github.com/Azure/co-op-translator)

<!-- CO-OP TRANSLATOR LANGUAGES TABLE START -->
[Tiếng Ả Rập](../ar/README.md) | [Tiếng Bengal](../bn/README.md) | [Tiếng Bulgaria](../bg/README.md) | [Tiếng Miến Điện (Myanmar)](../my/README.md) | [Tiếng Trung (Giản thể)](../zh-CN/README.md) | [Tiếng Trung (Phồn thể, Hồng Kông)](../zh-HK/README.md) | [Tiếng Trung (Phồn thể, Ma Cao)](../zh-MO/README.md) | [Tiếng Trung (Phồn thể, Đài Loan)](../zh-TW/README.md) | [Tiếng Croatia](../hr/README.md) | [Tiếng Séc](../cs/README.md) | [Tiếng Đan Mạch](../da/README.md) | [Tiếng Hà Lan](../nl/README.md) | [Tiếng Estonia](../et/README.md) | [Tiếng Phần Lan](../fi/README.md) | [Tiếng Pháp](../fr/README.md) | [Tiếng Đức](../de/README.md) | [Tiếng Hy Lạp](../el/README.md) | [Tiếng Hebrew](../he/README.md) | [Tiếng Hindi](../hi/README.md) | [Tiếng Hungary](../hu/README.md) | [Tiếng Indonesia](../id/README.md) | [Tiếng Ý](../it/README.md) | [Tiếng Nhật](../ja/README.md) | [Tiếng Kannada](../kn/README.md) | [Tiếng Khmer](../km/README.md) | [Tiếng Hàn](../ko/README.md) | [Tiếng Litva](../lt/README.md) | [Tiếng Mã Lai](../ms/README.md) | [Tiếng Malayalam](../ml/README.md) | [Tiếng Marathi](../mr/README.md) | [Tiếng Nepal](../ne/README.md) | [Tiếng Nigeria Pidgin](../pcm/README.md) | [Tiếng Na Uy](../no/README.md) | [Tiếng Ba Tư (Farsi)](../fa/README.md) | [Tiếng Ba Lan](../pl/README.md) | [Tiếng Bồ Đào Nha (Brazil)](../pt-BR/README.md) | [Tiếng Bồ Đào Nha (Bồ Đào Nha)](../pt-PT/README.md) | [Tiếng Punjab (Chữ Gurmukhi)](../pa/README.md) | [Tiếng Romania](../ro/README.md) | [Tiếng Nga](../ru/README.md) | [Tiếng Serbia (Chữ Kirin)](../sr/README.md) | [Tiếng Slovak](../sk/README.md) | [Tiếng Slovenia](../sl/README.md) | [Tiếng Tây Ban Nha](../es/README.md) | [Tiếng Swahili](../sw/README.md) | [Tiếng Thụy Điển](../sv/README.md) | [Tiếng Tagalog (Tiếng Filipino)](../tl/README.md) | [Tiếng Tamil](../ta/README.md) | [Tiếng Telugu](../te/README.md) | [Tiếng Thái](../th/README.md) | [Tiếng Thổ Nhĩ Kỳ](../tr/README.md) | [Tiếng Ukraina](../uk/README.md) | [Tiếng Urdu](../ur/README.md) | [Tiếng Việt](./README.md)

> **Ưu tiên sao chép kho mã về máy?**
>
> Kho lưu trữ này bao gồm bản dịch sang hơn 50 ngôn ngữ, làm tăng đáng kể dung lượng tải xuống. Để sao chép mà không tải các bản dịch, hãy dùng sparse checkout:
>
> **Bash / macOS / Linux:**
> ```bash
> git clone --filter=blob:none --sparse https://github.com/microsoft/mcp-for-beginners.git
> cd mcp-for-beginners
> git sparse-checkout set --no-cone '/*' '!translations' '!translated_images'
> ```
>
> **CMD (Windows):**
> ```cmd
> git clone --filter=blob:none --sparse https://github.com/microsoft/mcp-for-beginners.git
> cd mcp-for-beginners
> git sparse-checkout set --no-cone "/*" "!translations" "!translated_images"
> ```
>
> Cách này cung cấp mọi thứ bạn cần để hoàn thành khóa học với tốc độ tải xuống nhanh hơn nhiều.
<!-- CO-OP TRANSLATOR LANGUAGES TABLE END -->

## 🤝 Đóng góp cho cộng đồng học tập

Chương trình học này ngày càng hoàn thiện hơn nhờ những đóng góp từ những người học như bạn! Dù bạn sửa lỗi đánh máy, đề xuất cách giải thích rõ ràng hơn hay bổ sung ví dụ mới, những đóng góp của bạn đều giúp những người mới học khác thành công.

Xin cảm ơn Microsoft Valued Professional [Shivam Goyal](https://www.linkedin.com/in/shivam2003/) đã đóng góp các mẫu mã.

Quy trình đóng góp được thiết kế để thân thiện và hỗ trợ người tham gia. Hầu hết các đóng góp đều yêu cầu Thỏa thuận cấp phép người đóng góp (CLA), nhưng các công cụ tự động sẽ hướng dẫn bạn thực hiện quy trình một cách thuận lợi.

## 📜 Học tập mã nguồn mở

Toàn bộ chương trình học này được cung cấp theo giấy phép MIT [LICENSE](../../LICENSE), nghĩa là bạn có thể tự do sử dụng, chỉnh sửa và chia sẻ. Điều này hỗ trợ sứ mệnh giúp các nhà phát triển ở khắp mọi nơi tiếp cận kiến thức về MCP.
## 🤝 Hướng dẫn đóng góp

Dự án này hoan nghênh các đóng góp và đề xuất. Hầu hết các đóng góp đều yêu cầu bạn đồng ý với
Thỏa thuận cấp phép người đóng góp (CLA) xác nhận rằng bạn có quyền cấp cho chúng tôi, và thực sự cấp cho chúng tôi,
quyền sử dụng phần đóng góp của bạn. Để biết chi tiết, hãy truy cập <https://cla.opensource.microsoft.com>.

Khi gửi yêu cầu kéo, bot CLA sẽ tự động xác định xem bạn có cần cung cấp
CLA hay không và gắn thông tin phù hợp vào PR (ví dụ: kiểm tra trạng thái, bình luận). Chỉ cần làm theo hướng dẫn
do bot cung cấp. Bạn chỉ cần thực hiện việc này một lần cho tất cả các kho lưu trữ sử dụng CLA của chúng tôi.

Dự án này đã áp dụng [Quy tắc ứng xử mã nguồn mở của Microsoft](https://opensource.microsoft.com/codeofconduct/).
Để biết thêm thông tin, hãy xem [Câu hỏi thường gặp về Quy tắc ứng xử](https://opensource.microsoft.com/codeofconduct/faq/) hoặc
liên hệ [opencode@microsoft.com](mailto:opencode@microsoft.com) nếu bạn có thêm câu hỏi hoặc ý kiến.

---

*Sẵn sàng bắt đầu hành trình MCP của bạn? Hãy bắt đầu với [Mô-đun 00 - Giới thiệu về MCP](./00-Introduction/README.md) và bước những bước đầu tiên vào thế giới phát triển Model Context Protocol!*



## 🎒 Các khóa học khác
Đội ngũ chúng tôi xây dựng các khóa học khác! Hãy xem:

<!-- CO-OP TRANSLATOR OTHER COURSES START -->
### LangChain
[![LangChain4j dành cho người mới bắt đầu](https://img.shields.io/badge/LangChain4j%20for%20Beginners-22C55E?style=for-the-badge&&labelColor=E5E7EB&color=0553D6)](https://aka.ms/langchain4j-for-beginners)
[![LangChain.js dành cho người mới bắt đầu](https://img.shields.io/badge/LangChain.js%20for%20Beginners-22C55E?style=for-the-badge&labelColor=E5E7EB&color=0553D6)](https://aka.ms/langchainjs-for-beginners?WT.mc_id=m365-94501-dwahlin)
[![LangChain dành cho người mới bắt đầu](https://img.shields.io/badge/LangChain%20for%20Beginners-22C55E?style=for-the-badge&labelColor=E5E7EB&color=0553D6)](https://github.com/microsoft/langchain-for-beginners?WT.mc_id=m365-94501-dwahlin)
---

### Azure / Edge / MCP / Tác tử
[![AZD dành cho người mới bắt đầu](https://img.shields.io/badge/AZD%20for%20Beginners-0078D4?style=for-the-badge&labelColor=E5E7EB&color=0078D4)](https://github.com/microsoft/AZD-for-beginners?WT.mc_id=academic-105485-koreyst)
[![Edge AI dành cho người mới bắt đầu](https://img.shields.io/badge/Edge%20AI%20for%20Beginners-00B8E4?style=for-the-badge&labelColor=E5E7EB&color=00B8E4)](https://github.com/microsoft/edgeai-for-beginners?WT.mc_id=academic-105485-koreyst)
[![MCP dành cho người mới bắt đầu](https://img.shields.io/badge/MCP%20for%20Beginners-009688?style=for-the-badge&labelColor=E5E7EB&color=009688)](https://github.com/microsoft/mcp-for-beginners?WT.mc_id=academic-105485-koreyst)
[![Tác tử AI dành cho người mới bắt đầu](https://img.shields.io/badge/AI%20Agents%20for%20Beginners-00C49A?style=for-the-badge&labelColor=E5E7EB&color=00C49A)](https://github.com/microsoft/ai-agents-for-beginners?WT.mc_id=academic-105485-koreyst)

---
 
### Chuỗi bài học về AI tạo sinh
[![AI tạo sinh dành cho người mới bắt đầu](https://img.shields.io/badge/Generative%20AI%20for%20Beginners-8B5CF6?style=for-the-badge&labelColor=E5E7EB&color=8B5CF6)](https://github.com/microsoft/generative-ai-for-beginners?WT.mc_id=academic-105485-koreyst)
[![AI tạo sinh (.NET)](https://img.shields.io/badge/Generative%20AI%20(.NET)-9333EA?style=for-the-badge&labelColor=E5E7EB&color=9333EA)](https://github.com/microsoft/Generative-AI-for-beginners-dotnet?WT.mc_id=academic-105485-koreyst)
[![AI tạo sinh (Java)](https://img.shields.io/badge/Generative%20AI%20(Java)-C084FC?style=for-the-badge&labelColor=E5E7EB&color=C084FC)](https://github.com/microsoft/generative-ai-for-beginners-java?WT.mc_id=academic-105485-koreyst)
[![AI tạo sinh (JavaScript)](https://img.shields.io/badge/Generative%20AI%20(JavaScript)-E879F9?style=for-the-badge&labelColor=E5E7EB&color=E879F9)](https://github.com/microsoft/generative-ai-with-javascript?WT.mc_id=academic-105485-koreyst)

---
 
### Học tập nền tảng
[![Học máy dành cho người mới bắt đầu](https://img.shields.io/badge/ML%20for%20Beginners-22C55E?style=for-the-badge&labelColor=E5E7EB&color=22C55E)](https://aka.ms/ml-beginners?WT.mc_id=academic-105485-koreyst)
[![Khoa học dữ liệu dành cho người mới bắt đầu](https://img.shields.io/badge/Data%20Science%20for%20Beginners-84CC16?style=for-the-badge&labelColor=E5E7EB&color=84CC16)](https://aka.ms/datascience-beginners?WT.mc_id=academic-105485-koreyst)
[![AI dành cho người mới bắt đầu](https://img.shields.io/badge/AI%20for%20Beginners-A3E635?style=for-the-badge&labelColor=E5E7EB&color=A3E635)](https://aka.ms/ai-beginners?WT.mc_id=academic-105485-koreyst)
[![An ninh mạng dành cho người mới bắt đầu](https://img.shields.io/badge/Cybersecurity%20for%20Beginners-F97316?style=for-the-badge&labelColor=E5E7EB&color=F97316)](https://github.com/microsoft/Security-101?WT.mc_id=academic-96948-sayoung)
[![Phát triển web dành cho người mới bắt đầu](https://img.shields.io/badge/Web%20Dev%20for%20Beginners-EC4899?style=for-the-badge&labelColor=E5E7EB&color=EC4899)](https://aka.ms/webdev-beginners?WT.mc_id=academic-105485-koreyst)
[![IoT dành cho người mới bắt đầu](https://img.shields.io/badge/IoT%20for%20Beginners-14B8A6?style=for-the-badge&labelColor=E5E7EB&color=14B8A6)](https://aka.ms/iot-beginners?WT.mc_id=academic-105485-koreyst)
[![Phát triển XR dành cho người mới bắt đầu](https://img.shields.io/badge/XR%20Development%20for%20Beginners-38BDF8?style=for-the-badge&labelColor=E5E7EB&color=38BDF8)](https://github.com/microsoft/xr-development-for-beginners?WT.mc_id=academic-105485-koreyst)

---
 
### Chuỗi bài học về Copilot
[![Copilot cho lập trình kết hợp AI](https://img.shields.io/badge/Copilot%20for%20AI%20Paired%20Programming-FACC15?style=for-the-badge&labelColor=E5E7EB&color=FACC15)](https://aka.ms/GitHubCopilotAI?WT.mc_id=academic-105485-koreyst)
[![Copilot cho C#/.NET](https://img.shields.io/badge/Copilot%20for%20C%23/.NET-FBBF24?style=for-the-badge&labelColor=E5E7EB&color=FBBF24)](https://github.com/microsoft/mastering-github-copilot-for-dotnet-csharp-developers?WT.mc_id=academic-105485-koreyst)
[![Cuộc phiêu lưu cùng Copilot](https://img.shields.io/badge/Copilot%20Adventure-FDE68A?style=for-the-badge&labelColor=E5E7EB&color=FDE68A)](https://github.com/microsoft/CopilotAdventures?WT.mc_id=academic-105485-koreyst)
<!-- CO-OP TRANSLATOR OTHER COURSES END -->

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Tuyên bố miễn trừ trách nhiệm**:
Tài liệu này đã được dịch bằng dịch vụ dịch thuật AI [Co-op Translator](https://github.com/Azure/co-op-translator). Mặc dù chúng tôi cố gắng đảm bảo độ chính xác, xin lưu ý rằng bản dịch tự động có thể chứa lỗi hoặc sai sót. Tài liệu gốc bằng ngôn ngữ gốc nên được coi là nguồn tin chính thức. Đối với thông tin quan trọng, nên sử dụng dịch vụ dịch thuật chuyên nghiệp bởi con người. Chúng tôi không chịu trách nhiệm về bất kỳ hiểu lầm hoặc giải thích sai nào phát sinh từ việc sử dụng bản dịch này.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->