# Dịch vụ MCP máy tính cơ bản

> [!NOTE]
> Bài học này nhắm đến [đặc tả MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
> Sử dụng Java 25 LTS (Temurin 25.0.5.1+2), Maven 3.9.16, Spring Boot 4.1.2,
> Spring AI 2.1.0, MCP Java SDK 2.2.0 và LangChain4j 1.24.1.
> Giao thức truyền tải `MODERN` phục vụ các yêu cầu POST độc lập tại `/mcp`.

Dịch vụ này cung cấp các thao tác máy tính cơ bản thông qua Model Context Protocol (MCP) bằng Spring Boot với giao thức truyền tải WebFlux Streamable HTTP. Đây là một ví dụ đơn giản dành cho người mới tìm hiểu về các triển khai MCP.

Để biết thêm thông tin, hãy xem [MCP Server Boot Starter](https://docs.spring.io/spring-ai/reference/api/mcp/mcp-server-boot-starter-docs.html) trong tài liệu tham khảo.

## Bạn sẽ học được gì

Xây dựng một máy chủ máy tính cục bộ, khám phá các công cụ của máy chủ và phân biệt
bài kiểm tra giao thức ngoại tuyến với ứng dụng khách dựa trên mô hình.

## Điều kiện tiên quyết

Xem lại [bài học về máy chủ đầu tiên](../../../01-first-server/README.md) và
cài đặt Java 25. Maven wrapper đi kèm sẽ tải Maven xuống khi cần.
Inspector yêu cầu Node.js 26.14.0; ứng dụng khách mô hình tùy chọn cũng cần một bản triển khai
Microsoft Foundry và thông tin xác thực.

## Tổng quan

Dịch vụ minh họa các tính năng sau:
- Hỗ trợ giao thức truyền tải Streamable HTTP (`/mcp` điểm cuối)
- Tự động đăng ký công cụ bằng cách sử dụng `@Tool` chú thích của Spring AI
- Các hàm máy tính cơ bản:
  - Cộng, trừ, nhân, chia
  - Tính lũy thừa và căn bậc hai
  - Phép modulo (phần dư) và giá trị tuyệt đối
  - Hàm trợ giúp mô tả các phép toán

## Sử dụng dịch vụ

Dịch vụ cung cấp các điểm cuối API sau thông qua giao thức MCP:

- `add(a, b)`: Cộng hai số
- `subtract(a, b)`: Trừ số thứ hai khỏi số thứ nhất
- `multiply(a, b)`: Nhân hai số
- `divide(a, b)`: Chia số thứ nhất cho số thứ hai (có kiểm tra chia cho không)
- `power(base, exponent)`: Tính lũy thừa của một số
- `squareRoot(number)`: Tính căn bậc hai (có kiểm tra số âm)
- `modulus(a, b)`: Tính phần dư của phép chia
- `absolute(number)`: Tính giá trị tuyệt đối
- `help()`: Lấy thông tin về các phép toán hiện có

## Ứng dụng khách kiểm thử

Một ứng dụng khách kiểm thử đơn giản được bao gồm trong `com.microsoft.mcp.sample.client` gói. Lớp `SDKClient` minh họa các phép toán hiện có của dịch vụ máy tính.

## Sử dụng ứng dụng khách LangChain4j

Dự án có một ứng dụng khách ví dụ LangChain4j trong
`com.microsoft.mcp.sample.client.LangChain4jClient` để minh họa cách
tích hợp dịch vụ máy tính với mô hình Microsoft Foundry.

### Điều kiện tiên quyết

1. Tạo tài nguyên Microsoft Foundry và triển khai một mô hình đang hoạt động, chẳng hạn như
   `gpt-5.1`.
2. Đặt điểm cuối mô hình, khóa API và tên bản triển khai:

   ```bash
   export AZURE_OPENAI_ENDPOINT="https://<resource-name>.openai.azure.com"
   export AZURE_OPENAI_API_KEY="<api-key>"
   export AZURE_OPENAI_DEPLOYMENT="gpt-5.1"
   ```

   Trong PowerShell, dùng:

   ```powershell
   $env:AZURE_OPENAI_ENDPOINT = "https://<resource-name>.openai.azure.com"
   $env:AZURE_OPENAI_API_KEY = "<api-key>"
   $env:AZURE_OPENAI_DEPLOYMENT = "gpt-5.1"
   ```

3. Kiểm tra
   [lịch ngừng hỗ trợ mô hình Microsoft Foundry](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule)
   trước khi chọn bản triển khai.
4. Đảm bảo máy chủ máy tính đang chạy tại `localhost:8080`.

### Chạy ứng dụng khách LangChain4j

Ví dụ này minh họa:
- Kết nối với máy chủ MCP máy tính qua giao thức truyền tải Streamable HTTP (`http://localhost:8080/mcp`)
- Sử dụng LangChain4j để tạo bot trò chuyện tận dụng các phép toán máy tính
- Tích hợp với một mô hình Microsoft Foundry đã triển khai

Ứng dụng khách gửi các truy vấn mẫu sau để minh họa chức năng:
1. Tính tổng hai số
2. Tìm căn bậc hai của một số
3. Lấy thông tin trợ giúp về các phép toán máy tính hiện có

Khi máy chủ đang chạy, hãy mở một cửa sổ dòng lệnh thứ hai trong thư mục dự án này và
chạy ứng dụng khách. Ứng dụng khách nằm trong mã nguồn kiểm thử, vì vậy cần có
classpath kiểm thử:

```bash
./mvnw test-compile org.codehaus.mojo:exec-maven-plugin:3.6.2:java \
  -Dexec.classpathScope=test \
  -Dexec.mainClass=com.microsoft.mcp.sample.client.LangChain4jClient
```

Trong PowerShell, dùng:

```powershell
.\mvnw.cmd test-compile org.codehaus.mojo:exec-maven-plugin:3.6.2:java `
  '-Dexec.classpathScope=test' `
  '-Dexec.mainClass=com.microsoft.mcp.sample.client.LangChain4jClient'
```

Kiểm tra đầu ra trên bảng điều khiển để xem mô hình sử dụng các công cụ máy tính như thế nào.
Phản hồi phụ thuộc vào mô hình đã triển khai. Ứng dụng khách ghi nhật ký các yêu cầu và
phản hồi, vì vậy đừng chia sẻ nhật ký có chứa thông tin nhạy cảm.

### Cấu hình mô hình Microsoft Foundry

Ứng dụng khách LangChain4j sử dụng điểm cuối tương thích Azure OpenAI v1 do
Microsoft Foundry cung cấp:

```java
String endpoint = System.getenv("AZURE_OPENAI_ENDPOINT");
ChatModel model = OpenAiOfficialChatModel.builder()
   .baseUrl(endpoint.replaceAll("/+$", "") + "/openai/v1/")
   .apiKey(System.getenv("AZURE_OPENAI_API_KEY"))
   .isMicrosoftFoundry(true)
   .modelName(System.getenv().getOrDefault("AZURE_OPENAI_DEPLOYMENT", "gpt-5.1"))
    .timeout(Duration.ofSeconds(60))
    .build();
```

`AZURE_OPENAI_DEPLOYMENT` phải khớp với tên được gán khi mô hình được
triển khai; tên này có thể khác với tên mô hình cơ sở.

## Các phần phụ thuộc

Dự án yêu cầu các phần phụ thuộc chính sau:

```xml
<!-- Pinned BOMs manage the Spring AI and LangChain4j module versions -->
<dependencyManagement>
    <dependencies>
        <dependency>
            <groupId>org.springframework.ai</groupId>
            <artifactId>spring-ai-bom</artifactId>
            <version>2.1.0</version>
            <type>pom</type>
            <scope>import</scope>
        </dependency>
        <dependency>
            <groupId>dev.langchain4j</groupId>
            <artifactId>langchain4j-bom</artifactId>
            <version>${langchain4j.version}</version>
            <type>pom</type>
            <scope>import</scope>
        </dependency>
    </dependencies>
</dependencyManagement>

<!-- For MCP Server -->
<dependency>
    <groupId>org.springframework.ai</groupId>
    <artifactId>spring-ai-starter-mcp-server-webflux</artifactId>
</dependency>

<!-- For LangChain4j integration (version managed by the BOM) -->
<dependency>
    <groupId>dev.langchain4j</groupId>
    <artifactId>langchain4j-mcp</artifactId>
</dependency>

<!-- For Microsoft Foundry's OpenAI-compatible endpoint -->
<dependency>
    <groupId>dev.langchain4j</groupId>
    <artifactId>langchain4j-open-ai-official</artifactId>
</dependency>
```

Máy chủ chuyển sang giao thức truyền tải Streamable HTTP trong `src/main/resources/application.properties`:

```properties
spring.ai.mcp.server.protocol=MODERN
```

## Xây dựng dự án

Xây dựng dự án bằng Maven:
```bash
./mvnw clean verify
```

Trên Windows, chạy `.\mvnw.cmd clean verify`. Các bài kiểm thử khởi chạy một cổng loopback ngẫu nhiên
và sử dụng MCP Java SDK 2.2.0 cùng LangChain4j 1.24.1 để khám phá và gọi
mọi công cụ máy tính.
Không cần thông tin xác thực đám mây. Các lệnh gọi Microsoft Foundry trực tiếp vẫn là một
bước riêng biệt cần thông tin xác thực.

Máy chủ liên kết với `127.0.0.1` và xác thực tiêu đề Host và Origin theo các danh sách cho phép loopback. Mỗi yêu cầu mang theo phiên bản và các khả năng riêng.
Các yêu cầu khác nhau có phiên bản và khả năng riêng.

## Chạy máy chủ

### Sử dụng Java

```bash
java -jar target/calculator-server-0.0.1-SNAPSHOT.jar
```

### Sử dụng MCP Inspector

MCP Inspector là công cụ hữu ích để tương tác với các dịch vụ MCP. Để sử dụng công cụ này với dịch vụ máy tính:

1. **Cài đặt và chạy MCP Inspector** trong một cửa sổ dòng lệnh mới:
   ```bash
   npx @modelcontextprotocol/inspector@2.18.0
   ```

2. **Truy cập giao diện web** bằng cách nhấp vào URL mà ứng dụng hiển thị (thường là http://localhost:6274)

3. **Cấu hình kết nối**:
   - Đặt loại giao thức truyền tải thành "Streamable HTTP"
   - Đặt URL thành điểm cuối MCP của máy chủ đang chạy: `http://127.0.0.1:8080/mcp`
   - Nhấp vào "Connect"

4. **Sử dụng các công cụ**:
   - Nhấp vào "List Tools" để xem các phép toán máy tính hiện có
   - Chọn một công cụ rồi nhấp vào "Run Tool" để thực hiện phép toán

Ảnh chụp màn hình Inspector v0.10.2 cũ sau đây chỉ minh họa `divide`
kết quả. Giao thức truyền tải SSE và `/sse` URL trong ảnh không phải cấu hình hiện tại ở trên.

![Inspector phiên bản cũ hiển thị phép chia 1 cho 2 với kết quả thành công là 0.50.](../../../../../../translated_images/vi/tool.c75a0b2380efcf1a.webp)

Để kiểm tra CLI theo giao thức hiện tại một cách xác định, hãy chỉ rõ thời kỳ giao thức:

```powershell
npx @modelcontextprotocol/inspector@2.18.0 --cli http://127.0.0.1:8080/mcp --transport http --protocol-era modern --connect-timeout 15000 --method tools/call --tool-name add --tool-arg a=5 b=3
```

Công cụ trả về `5.00 + 3.00 = 8.00`. Nếu không, các đích Inspector tùy ý sẽ
mặc định dùng thời kỳ giao thức cũ hơn.

### Sử dụng Docker

Dự án có Dockerfile để triển khai trong container:

1. **Xây dựng ảnh Docker**:
   ```bash
   docker build -t calculator-mcp-service .
   ```

2. **Chạy container Docker**:
   ```bash
   docker run --rm -p 127.0.0.1:8080:8080 -e SERVER_ADDRESS=0.0.0.0 calculator-mcp-service
   ```

Thao tác này sẽ:
- Xây dựng ảnh Docker nhiều giai đoạn với Maven 3.9.16 và Eclipse Temurin 25
- Tạo ảnh container được tối ưu hóa
- Cung cấp dịch vụ trên cổng 8080
- Khởi chạy dịch vụ MCP máy tính bên trong container

Bạn có thể truy cập dịch vụ tại `http://localhost:8080` sau khi container khởi chạy.
`SERVER_ADDRESS` cho phép chuyển tiếp cổng của container; cổng được công bố trên máy chủ
vẫn chỉ khả dụng qua loopback. Hãy xem lại danh sách cho phép và cơ chế ủy quyền trước khi
triển khai không cục bộ. Việc chạy trong container tách biệt với các bài kiểm thử Maven.

## Khắc phục sự cố

### Các vấn đề kết nối mô hình thường gặp

1. **Lỗi xác thực**: Xác nhận rằng `AZURE_OPENAI_API_KEY` thuộc về
   tài nguyên được xác định bởi `AZURE_OPENAI_ENDPOINT`.
2. **Không tìm thấy bản triển khai**: Xác nhận rằng `AZURE_OPENAI_DEPLOYMENT` khớp chính xác với
   tên bản triển khai trong Microsoft Foundry.
3. **Giới hạn tốc độ**: Kiểm tra hạn mức của bản triển khai và thử lại sau khoảng thời gian
   mà dịch vụ trả về.
4. **Kết nối đến máy tính bị từ chối**: Xác nhận máy chủ đang chạy trên cổng
   8080. Ứng dụng khách LangChain4j sử dụng `localhost`, trong khi máy chủ lắng nghe trên
   loopback IPv4 (`127.0.0.1`). Nếu `localhost` được phân giải thành IPv6 trên
   máy của bạn, hãy cấu hình Java ưu tiên IPv4 trước khi khởi chạy ứng dụng khách Maven:

   ```powershell
   $env:MAVEN_OPTS = "$env:MAVEN_OPTS -Djava.net.preferIPv4Stack=true"
   ```

   Trong shell POSIX, dùng
   `export MAVEN_OPTS="${MAVEN_OPTS} -Djava.net.preferIPv4Stack=true"` thay vào đó.

Để được trợ giúp thêm, hãy xem
[tài liệu LangChain4j](https://github.com/langchain4j/langchain4j) và
[tài liệu Microsoft Foundry](https://learn.microsoft.com/azure/ai-foundry/).

## Kiểm tra mức độ hiểu bài

Một bài kiểm thử cục bộ thành công có cần bản triển khai mô hình trực tiếp không? Không. Các bài kiểm thử Maven
dùng dữ liệu giả lập cục bộ; các lệnh gọi mô hình trực tiếp cần thông tin xác thực và bản triển khai riêng.

## Tóm tắt

Máy tính cung cấp các công cụ số học qua Streamable HTTP cục bộ. Các bài
kiểm thử ngoại tuyến kiểm tra dịch vụ MCP riêng biệt với ứng dụng khách mô hình tùy chọn.

## Tiếp theo

Tiếp tục với [ứng dụng khách đầu tiên của bạn](../../../02-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Tuyên bố miễn trừ trách nhiệm**:
Tài liệu này đã được dịch bằng dịch vụ dịch thuật AI [Co-op Translator](https://github.com/Azure/co-op-translator). Mặc dù chúng tôi cố gắng đảm bảo độ chính xác, xin lưu ý rằng bản dịch tự động có thể chứa lỗi hoặc sai sót. Tài liệu gốc bằng ngôn ngữ gốc nên được coi là nguồn tin chính thức. Đối với thông tin quan trọng, nên sử dụng dịch vụ dịch thuật chuyên nghiệp bởi con người. Chúng tôi không chịu trách nhiệm về bất kỳ hiểu lầm hoặc giải thích sai nào phát sinh từ việc sử dụng bản dịch này.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->