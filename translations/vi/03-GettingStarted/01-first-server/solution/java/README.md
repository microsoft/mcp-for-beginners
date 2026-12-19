# Dịch vụ MCP máy tính cơ bản

> [!NOTE]
> Bài học này hướng đến [đặc tả MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
> Bài học sử dụng Spring Boot 4.1.2, Spring AI 2.1.0, MCP Java SDK 2.2.0 và Java 25 LTS.
> Phương thức truyền tải `MODERN` phục vụ các yêu cầu POST độc lập tại `/mcp`.

Dịch vụ này cung cấp các phép tính cơ bản thông qua Model Context Protocol (MCP) bằng Spring Boot với phương thức truyền tải HTTP dạng luồng của WebFlux. Dịch vụ này được thiết kế như một ví dụ đơn giản dành cho người mới bắt đầu tìm hiểu về các triển khai MCP.

## Những gì bạn sẽ học

Xây dựng máy chủ HTTP cục bộ và khám phá hoặc gọi các công cụ máy tính của máy chủ.

Để biết thêm thông tin, xem tài liệu tham khảo [MCP Server Boot Starter](https://docs.spring.io/spring-ai/reference/api/mcp/mcp-server-boot-starter-docs.html).


## Sử dụng dịch vụ

Dịch vụ cung cấp các công cụ sau thông qua giao thức MCP:

- `add(a, b)`：将两个数相加
- `subtract(a, b)`：用第一个数减去第二个数
- `multiply(a, b)`：将两个数相乘
- `divide(a, b)`：将第一个数除以第二个数 (检查是否为零)
- `power(base, exponent)`：计算一个数的幂
- `squareRoot(number)`：计算平方根 (检查是否为负数)
- `modulus(a, b)`：计算除法的余数
- `absolute(number)`：计算绝对值
- `help()`：列出可用的计算器运算

## Điều kiện tiên quyết

- Java 25 LTS (JDK), ví dụ [Eclipse Temurin 25.0.5.1+2](https://github.com/adoptium/temurin25-binaries/releases/tag/jdk-25.0.5.1%2B2). Trình bao Maven đi kèm sẽ tải xuống Maven 3.9.16.
- [Node.js 26.14.0 LTS](https://nodejs.org/) để `npx`, để kiểm thử máy chủ
  bằng MCP Inspector.

Chạy các lệnh dưới đây từ thư mục này.

## Phụ thuộc

Dự án yêu cầu các phụ thuộc chính sau:

```xml
<dependencyManagement>
    <dependencies>
        <dependency>
            <groupId>org.springframework.ai</groupId>
            <artifactId>spring-ai-bom</artifactId>
            <version>2.1.0</version>
            <type>pom</type>
            <scope>import</scope>
        </dependency>
    </dependencies>
</dependencyManagement>

<dependency>
    <groupId>org.springframework.ai</groupId>
    <artifactId>spring-ai-starter-mcp-server-webflux</artifactId>
</dependency>
```

Phương thức truyền tải được chọn trong `src/main/resources/application.properties`:

```properties
spring.ai.mcp.server.protocol=MODERN
```

Máy chủ lắng nghe trên `127.0.0.1`. Bộ xác thực tiêu đề SDK của máy chủ chỉ cho phép các giá trị Host và Origin thuộc loopback
Nó không yêu cầu phiên hoặc quy trình bắt tay khởi tạo
bắt tay: mỗi yêu cầu mang theo phiên bản và các khả năng của nó.
Ví dụ cục bộ này không xác thực người gọi; đừng đưa nó ra công khai.

## Xây dựng dự án

Xây dựng dự án bằng Maven wrapper:

```bash
./mvnw clean verify
```

Trên Windows, hãy dùng `.\mvnw.cmd clean verify`. Các bài kiểm thử khởi chạy một cổng cục bộ ngẫu nhiên,
sử dụng ứng dụng khách SDK chính thức để khám phá và gọi cả chín công cụ, đồng thời kiểm tra
các kiểu kết quả ở cấp giao thức, chính sách bộ nhớ đệm, sự không khớp phiên bản và việc từ chối Origin.

## Chạy máy chủ

### Sử dụng Java

```bash
java -jar target/calculator-server-0.0.1-SNAPSHOT.jar
```

Máy chủ lắng nghe trên `127.0.0.1:8080`. Hãy để máy chủ chạy trong khi kiểm thử,
vì Inspector kết nối với máy chủ qua HTTP. Kiểm tra bằng
`curl http://127.0.0.1:8080/health`; phản hồi bao gồm `"status":"UP"`.

### Sử dụng MCP Inspector

MCP Inspector là công cụ hữu ích để tương tác với các dịch vụ MCP. Để sử dụng nó với dịch vụ máy tính này:

1. **Cài đặt và chạy MCP Inspector** trong một cửa sổ terminal mới:
   ```bash
   npx @modelcontextprotocol/inspector@2.18.0
   ```

2. **Truy cập giao diện web** bằng cách nhấp vào URL hiển thị trong ứng dụng (thường là http://localhost:6274)

3. **Định cấu hình kết nối**:
   - Đặt loại truyền tải thành "Streamable HTTP"
   - Đặt URL thành điểm cuối MCP của máy chủ đang chạy:
     `http://127.0.0.1:8080/mcp`
   - Nhấp vào "Connect"

4. **Sử dụng các công cụ**:
   - Nhấp vào "List Tools" để xem các thao tác máy tính hiện có
   - Chọn một công cụ và nhấp vào "Run Tool" để thực thi thao tác

Hình ảnh lịch sử này của Inspector 0.10.2 minh họa một lệnh gọi công cụ. Hình ảnh cho thấy
giao thức truyền tải HTTP+SSE đã lỗi thời, chứ không phải các cài đặt kết nối hiện tại ở trên.

![Inspector trước đó hiển thị các giá trị đầu vào của phép chia và kết quả thành công là 0.50.](../../../../../../translated_images/vi/tool.40e180a7b0d0fe20.webp)

### Sử dụng MCP Inspector ở chế độ CLI

Khi máy chủ đang chạy, bạn cũng có thể kiểm thử nó từ dòng lệnh:

```bash
npx @modelcontextprotocol/inspector@2.18.0 --cli http://127.0.0.1:8080/mcp --transport http --protocol-era modern --connect-timeout 15000 --format json --method tools/call --tool-name add --tool-arg a=5 b=3
```

Phần `add` có văn bản kết quả là `5.00 + 3.00 = 8.00`. Các trường khác trong
đầu ra của Inspector có thể khác nhau.

Truyền `--protocol-era modern` một cách tường minh: nếu không, các mục tiêu Inspector tùy biến
mặc định sử dụng thế hệ giao thức cũ hơn. Inspector chuẩn hóa đầu ra CLI của nó;
phản hồi thô từ máy chủ cũng chứa `resultType: "complete"`, được bao quát bởi các
bài kiểm thử giao thức wire tự động.

## Khắc phục sự cố

Nếu client không thể kết nối, hãy kiểm tra xem máy chủ có đang chạy trên cổng 8080 không.
Nếu gói Inspector được ghim phiên bản không có trong npm registry của bạn, hãy dùng
[hướng dẫn biên dịch từ mã nguồn](../../../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/inspector/README.md#build-the-official-cli)
để thay thế chỉ dùng CLI.

## Kiểm tra mức độ hiểu của bạn

Tại sao vẫn chạy máy chủ Java khi sử dụng Inspector? Inspector kết nối với
điểm cuối HTTP hiện có của máy chủ thay vì khởi động máy chủ.

## Tóm tắt

Máy chủ cục bộ cung cấp các công cụ máy tính qua Streamable HTTP.

## Tiếp theo là gì

Tiếp tục với [khách hàng đầu tiên của bạn](../../../02-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Tuyên bố miễn trừ trách nhiệm**:
Tài liệu này đã được dịch bằng dịch vụ dịch thuật AI [Co-op Translator](https://github.com/Azure/co-op-translator). Mặc dù chúng tôi cố gắng đảm bảo độ chính xác, xin lưu ý rằng bản dịch tự động có thể chứa lỗi hoặc sai sót. Tài liệu gốc bằng ngôn ngữ gốc nên được coi là nguồn tin chính thức. Đối với thông tin quan trọng, nên sử dụng dịch vụ dịch thuật chuyên nghiệp bởi con người. Chúng tôi không chịu trách nhiệm về bất kỳ hiểu lầm hoặc giải thích sai nào phát sinh từ việc sử dụng bản dịch này.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->