# Bắt đầu

Bài học này hướng đến [đặc tả MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

[![Xây dựng máy chủ MCP đầu tiên của bạn](../../../translated_images/vi/04.0ea920069efd979a.webp)](https://youtu.be/sNDZO9N4m9Y)

_(Nhấp vào hình ảnh phía trên để xem video của bài học này)_

## Lộ trình học tập của bạn

Trước tiên, hãy hoàn thành [các khái niệm cốt lõi](../01-CoreConcepts/README.md). Sau đó học theo thứ tự các
bài học sau. Một **máy chủ** cung cấp công cụ hoặc dữ liệu; một **ứng dụng khách** kết nối
với máy chủ đó. Mô hình ngôn ngữ lớn (LLM) là tùy chọn trong hai bài học đầu tiên.
Stdio là đầu vào và đầu ra tiêu chuẩn: các luồng mà một máy chủ lưu trữ dùng để trao đổi
thông điệp với một tiến trình máy chủ cục bộ.

1. [Xây dựng máy chủ đầu tiên của bạn](01-first-server/README.md).
2. [Tạo ứng dụng khách](02-client/README.md).
3. [Thêm LLM vào ứng dụng khách của bạn](03-llm-client/README.md).
4. [Sử dụng máy chủ trong Visual Studio Code](04-vscode/README.md).
5. [Sử dụng phương thức truyền tải stdio cục bộ](05-stdio-server/README.md).
6. [Sử dụng HTTP có thể truyền luồng](06-http-streaming/README.md).
7. [Kiểm tra và gỡ lỗi máy chủ](13-mcp-inspector/README.md).

Tiếp theo, hãy tìm hiểu [bảo mật MCP](../02-Security/README.md), sau đó đến
[xác thực đơn giản](11-simple-auth/README.md),
[OAuth](../05-AdvancedTopics/mcp-oauth2-demo/README.md)và
[bảo mật Microsoft Entra](../05-AdvancedTopics/mcp-security-entra/README.md).
Quay lại đây để tìm hiểu về [kiểm thử](08-testing/README.md) và
[triển khai](09-deployment/README.md), rồi tiếp tục với
[triển khai thực tế](../04-PracticalImplementation/README.md).

### Các lộ trình tùy chọn

Khám phá [Microsoft Foundry Toolkit](07-aitk/README.md) hoặc
[các máy chủ MCP khác](12-mcp-hosts/README.md) sau khi bạn có thể chạy máy chủ cục bộ.
Sau khi hoàn thành lộ trình cốt lõi, hãy thử [cách sử dụng máy chủ nâng cao](10-advanced/README.md),
[yêu cầu không trạng thái và các handle tường minh](17-stateless-core/README.md),
[đầu vào của người dùng qua nhiều lượt](18-multi-round-trip/README.md) (bao gồm
chế độ URL: đặt câu hỏi trong trình duyệt mà không để lộ thông tin xác thực),
[đăng ký và sự kiện thay đổi](19-subscriptions/README.md),
[di chuyển một peer tháng 11 và chứng minh giao thức nào đã chạy](20-migrate-legacy-peer/README.md)hoặc
[MCP Apps](15-mcp-apps/README.md). Những nội dung này vượt ra ngoài lộ trình dành cho người mới bắt đầu.

Các bản demo Sampling độc lập đã bị gỡ bỏ. Xem
[bài học 3.14 đã được chuyển đến đâu](14-sampling/README.md): yêu cầu người dùng nhập thông tin ở bài 3.18 hoặc gọi
một mô hình trực tiếp ở bài 5.6.

**Tùy chọn – cần có đám mây:** [Foundry Toolbox là gì?](16-foundry-toolbox/README.md)
liệt kê các công cụ trong một hộp công cụ Microsoft Foundry. Hộp công cụ này cần có Azure (và tài nguyên trả phí)
nên nằm ngoài lộ trình miễn phí dành cho người mới bắt đầu.

Model Context Protocol (MCP) là một giao thức mở giúp chuẩn hóa cách các ứng dụng cung cấp ngữ cảnh cho LLM. Hãy hình dung MCP như cổng USB-C dành cho các ứng dụng AI - giao thức này cung cấp một cách chuẩn hóa để kết nối mô hình AI với nhiều nguồn dữ liệu và công cụ khác nhau.

## Mục tiêu học tập

Kết thúc bài học này, bạn sẽ có thể:

- Thiết lập môi trường phát triển MCP bằng C#, Java, Python, TypeScript và JavaScript
- Xây dựng và triển khai máy chủ MCP cơ bản với các tính năng tùy chỉnh (tài nguyên, lời nhắc và công cụ)
- Tạo ứng dụng máy chủ lưu trữ kết nối với máy chủ MCP
- Kiểm thử và gỡ lỗi các phần triển khai MCP
- Hiểu các vấn đề thường gặp khi thiết lập và cách giải quyết
- Kết nối các phần triển khai MCP của bạn với những dịch vụ LLM phổ biến

## Thiết lập môi trường MCP

Trước khi bắt đầu làm việc với MCP, điều quan trọng là bạn cần chuẩn bị môi trường phát triển và hiểu quy trình làm việc cơ bản. Phần này sẽ hướng dẫn bạn qua các bước thiết lập ban đầu để đảm bảo bắt đầu với MCP suôn sẻ.

### Điều kiện tiên quyết

Trước khi bắt đầu phát triển MCP, hãy đảm bảo bạn có:

- **Môi trường phát triển**: Cho ngôn ngữ bạn chọn (C#, Java, Python, TypeScript hoặc JavaScript)
- **IDE/Trình soạn thảo**: Visual Studio, Visual Studio Code, IntelliJ, Eclipse, PyCharm hoặc bất kỳ trình soạn thảo mã hiện đại nào
- **Trình quản lý gói**: NuGet, Maven/Gradle, pip hoặc npm/yarn
- **Khóa API**: Chỉ cần thiết cho các ví dụ gọi dịch vụ AI bên ngoài; máy chủ và ứng dụng khách
  cục bộ đầu tiên không cần khóa. Không đưa khóa vào hệ thống quản lý mã nguồn.


### SDK chính thức

Trong các chương sắp tới, bạn sẽ thấy các giải pháp được xây dựng bằng Python, TypeScript,
Java và .NET. Dưới đây là các SDK chính thức.

Hỗ trợ SDK cho MCP `2026-07-28` đang được triển khai riêng theo từng ngôn ngữ.
Trước khi chạy một ví dụ, hãy kiểm tra phiên bản gói và ghi chú phát hành của SDK
để biết các phiên bản giao thức được hỗ trợ. Xem
[danh sách SDK chính thức](https://modelcontextprotocol.io/docs/sdk):
- [C# SDK](https://github.com/modelcontextprotocol/csharp-sdk) - Được duy trì với sự hợp tác của Microsoft
- [Java SDK](https://github.com/modelcontextprotocol/java-sdk) - Được duy trì với sự hợp tác của Spring AI
- [TypeScript SDK](https://github.com/modelcontextprotocol/typescript-sdk) - Bản triển khai TypeScript chính thức
- [Python SDK](https://github.com/modelcontextprotocol/python-sdk) - Bản triển khai Python chính thức (`MCPServer`, được gọi là `FastMCP` trước SDK 2.x)
- [Kotlin SDK](https://github.com/modelcontextprotocol/kotlin-sdk) - Bản triển khai Kotlin chính thức
- [Swift SDK](https://github.com/modelcontextprotocol/swift-sdk) - Được duy trì với sự hợp tác của Loopwork AI
- [Rust SDK](https://github.com/modelcontextprotocol/rust-sdk) - Bản triển khai Rust chính thức
- [Go SDK](https://github.com/modelcontextprotocol/go-sdk) - Bản triển khai Go chính thức

## Kiểm tra mức độ hiểu bài

1. Sự khác biệt giữa ứng dụng khách MCP và máy chủ MCP là gì?
2. Phương thức truyền tải nào khởi chạy máy chủ cục bộ dưới dạng tiến trình con?
3. Bạn nên tìm hiểu điều gì trước khi cung cấp máy chủ cho người dùng khác?

Ứng dụng khách MCP kết nối với máy chủ, nơi cung cấp các khả năng như công cụ.
Phương thức truyền tải stdio sử dụng một tiến trình con cục bộ. Hãy tìm hiểu giai đoạn bảo mật trước khi
cung cấp máy chủ cho người khác.

## Điểm chính cần ghi nhớ

- Việc thiết lập môi trường phát triển MCP rất đơn giản với các SDK dành riêng cho từng ngôn ngữ
- Xây dựng máy chủ MCP bao gồm việc tạo và đăng ký các công cụ với lược đồ rõ ràng
- Ứng dụng khách MCP kết nối với máy chủ và mô hình để tận dụng các khả năng mở rộng
- Kiểm thử và gỡ lỗi là những bước thiết yếu để đảm bảo các phần triển khai MCP đáng tin cậy
- Các tùy chọn triển khai trải dài từ phát triển cục bộ đến giải pháp dựa trên đám mây

## Thực hành

Chúng tôi có một bộ ví dụ bổ trợ cho các bài tập trong tất cả các chương thuộc phần này. Ngoài ra, mỗi chương cũng có bài tập và nhiệm vụ riêng

- [Máy tính Java](./samples/java/calculator/README.md)
- [Máy tính .NET](./samples/csharp/README.md)
- [Máy tính JavaScript](./samples/javascript/README.md)
- [Máy tính TypeScript](./samples/typescript/README.md)
- [Máy tính Python](./samples/python/README.md)

## Tài nguyên bổ sung

- [Xây dựng tác tử bằng Model Context Protocol trên Azure](https://learn.microsoft.com/azure/developer/ai/intro-agents-mcp)

## Tiếp theo là gì

Bắt đầu với bài học đầu tiên: [Tạo máy chủ MCP đầu tiên của bạn](01-first-server/README.md)

Sau Inspector, hãy tiếp tục với các giai đoạn bảo mật và kiểm thử trong
[lộ trình học tập của bạn](#your-learning-path) trước khi tiếp tục đến Mô-đun 4.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Tuyên bố miễn trừ trách nhiệm**:
Tài liệu này đã được dịch bằng dịch vụ dịch thuật AI [Co-op Translator](https://github.com/Azure/co-op-translator). Mặc dù chúng tôi cố gắng đảm bảo độ chính xác, xin lưu ý rằng bản dịch tự động có thể chứa lỗi hoặc sai sót. Tài liệu gốc bằng ngôn ngữ gốc nên được coi là nguồn tin chính thức. Đối với thông tin quan trọng, nên sử dụng dịch vụ dịch thuật chuyên nghiệp bởi con người. Chúng tôi không chịu trách nhiệm về bất kỳ hiểu lầm hoặc giải thích sai nào phát sinh từ việc sử dụng bản dịch này.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->