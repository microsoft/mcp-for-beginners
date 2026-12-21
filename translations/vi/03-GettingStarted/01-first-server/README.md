# Bắt đầu với MCP

Bài học này sử dụng [đặc tả MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Cấp độ:** Sơ cấp. **Thời lượng dự kiến:** 45–90 phút, không tính thời gian thiết lập.
**Điều kiện tiên quyết:** [Các khái niệm cốt lõi](../../01-CoreConcepts/README.md) và kiến thức lập trình cơ bản
bằng ngôn ngữ bạn chọn.

**Lộ trình:** [Trước: Các khái niệm cốt lõi](../../01-CoreConcepts/README.md) |
[Tiếp theo: Tạo ứng dụng khách](../02-client/README.md).

Chào mừng bạn đến với những bước đầu tiên trong Model Context Protocol (MCP)! Dù bạn mới làm quen với MCP hay muốn tìm hiểu sâu hơn, hướng dẫn này sẽ đưa bạn qua các bước thiết lập và phát triển thiết yếu. Bạn sẽ khám phá cách MCP hỗ trợ tích hợp liền mạch giữa các mô hình AI và ứng dụng, đồng thời học cách nhanh chóng chuẩn bị môi trường để xây dựng và kiểm thử các giải pháp sử dụng MCP.

> Tóm tắt; nếu xây dựng ứng dụng AI, bạn hẳn biết có thể thêm công cụ và các tài nguyên khác vào LLM của mình (mô hình ngôn ngữ lớn)để LLM hiểu biết nhiều hơn. Tuy nhiên, nếu đặt các công cụ và tài nguyên đó trên máy chủ, ứng dụng và các chức năng của máy chủ có thể được mọi ứng dụng khách sử dụng/mà không cần LLM.

## Tổng quan

Bài học này hướng dẫn bạn xây dựng và kiểm thử một máy chủ MCP cơ bản. Bài học
tiếp theo giới thiệu một ứng dụng khách kết nối với máy chủ đó.

Model Context Protocol (MCP) là một giao thức mở tiêu chuẩn hóa cách ứng dụng cung cấp ngữ cảnh cho LLM. Hãy hình dung MCP như cổng USB-C dành cho ứng dụng AI — giao thức này cung cấp cách thức tiêu chuẩn để kết nối mô hình AI với các nguồn dữ liệu và công cụ khác nhau.

## Mục tiêu học tập

Sau khi hoàn thành bài học này, bạn sẽ có thể:

- Thiết lập môi trường phát triển MCP bằng C#, Java, Python, TypeScript và Rust
- Xây dựng máy chủ MCP cục bộ với các công cụ và tài nguyên dành riêng cho từng ngôn ngữ
- Kiểm thử máy chủ và khắc phục các sự cố thiết lập thường gặp

## Thiết lập môi trường MCP

Trước khi bắt đầu làm việc với MCP, điều quan trọng là chuẩn bị môi trường phát triển và hiểu quy trình làm việc cơ bản. Phần này sẽ hướng dẫn bạn các bước thiết lập ban đầu để đảm bảo quá trình bắt đầu với MCP diễn ra suôn sẻ.

### Điều kiện tiên quyết

Trước khi bắt đầu phát triển MCP, hãy đảm bảo bạn có:

- **Môi trường phát triển**: cho ngôn ngữ bạn chọn (C#, Java, Python, TypeScript hoặc Rust)
- **IDE/Trình soạn thảo**: Visual Studio, Visual Studio Code, IntelliJ, Eclipse, PyCharm hoặc bất kỳ trình soạn thảo mã hiện đại nào
- **Trình quản lý gói**: NuGet, Maven/Gradle, pip, npm/yarn hoặc Cargo
- **Khóa API**: Không cần thiết cho máy chủ cục bộ. Các ví dụ gọi một
  dịch vụ AI có thể yêu cầu khóa; tuyệt đối không đưa khóa vào hệ thống quản lý mã nguồn.

## Cấu trúc cơ bản của máy chủ MCP

Một máy chủ MCP thường bao gồm:

- **Cấu hình máy chủ**: Thiết lập cổng, xác thực và các cài đặt khác
- **Tài nguyên**: Dữ liệu và ngữ cảnh được cung cấp cho LLM
- **Công cụ**: Chức năng mà các mô hình có thể gọi
- **Lời nhắc**: Mẫu dùng để tạo hoặc cấu trúc văn bản

Trong bài thực hành, bạn sẽ tạo máy chủ, đăng ký một công cụ và khởi chạy máy chủ để
xử lý yêu cầu. Ví dụ TypeScript cũng đăng ký một tài nguyên lời chào
và một lời nhắc đánh giá mã.

### Hình dạng của một yêu cầu và phản hồi

SDK tạo phần bao JSON-RPC giúp bạn, nhưng bạn nên nhận biết được cấu trúc này
khi đọc nhật ký hoặc dấu vết của Inspector. Đây là một `tools/call` yêu cầu gọi
`add` công cụ bạn sẽ xây dựng, tiếp theo là kết quả của công cụ. Cấu trúc này khớp với
bản ghi truyền tải dùng chung của [khóa học](../../../../03-GettingStarted/17-stateless-core/wire-transcript.json).

```json
{
  "jsonrpc": "2.0",
  "id": 4,
  "method": "tools/call",
  "params": {
    "name": "add",
    "arguments": { "a": 5, "b": 3 },
    "_meta": {
      "io.modelcontextprotocol/protocolVersion": "2026-07-28",
      "io.modelcontextprotocol/clientCapabilities": {},
      "io.modelcontextprotocol/clientInfo": { "name": "my-client", "version": "1.0.0" }
    }
  }
}
```

```json
{
  "jsonrpc": "2.0",
  "id": 4,
  "result": {
    "resultType": "complete",
    "content": [{ "type": "text", "text": "8" }],
    "_meta": {
      "io.modelcontextprotocol/serverInfo": { "name": "Demo", "version": "1.0.0" }
    }
  }
}
```

| Trường | Ý nghĩa |
| --- | --- |
| `jsonrpc`, `id` | Đóng khung theo JSON-RPC 2.0. Phản hồi lặp lại giá trị `id` của yêu cầu để ứng dụng khách có thể đối chiếu chúng. Lần thử lại sẽ dùng một giá trị `id`. |
| `method`, `params.name`, `params.arguments` | Cần làm gì: gọi `add` công cụ với các đối số này. |
| `_meta` › `protocolVersion` | Bắt buộc trong mọi yêu cầu. Máy chủ trả lời `-32022` nếu không hỗ trợ phiên bản này. |
| `_meta` › `clientCapabilities` | Bắt buộc trong mọi yêu cầu, kể cả khi để trống. Máy chủ KHÔNG ĐƯỢC suy luận khả năng từ các yêu cầu trước đó. |
| `_meta` › `clientInfo` | Không bắt buộc. Ứng dụng khách NÊN gửi trường này. Giá trị do bên gửi tự khai báo và chưa được xác minh, vì vậy máy chủ KHÔNG NÊN dùng trường này để đưa ra quyết định bảo mật. Thông tin xác thực được gửi trong phương thức truyền tải, chẳng hạn như `Authorization` tiêu đề, tuyệt đối không đặt ở đây. |
| `result.resultType` | Bắt buộc trong kết quả theo phiên bản 2026-07-28. `complete` có nghĩa đây là câu trả lời cuối cùng. |
| `result.content` | Đầu ra của công cụ. Một lần gọi công cụ thất bại vẫn là kết quả, với `isError: true`. |
| `result._meta` › `serverInfo` | Không bắt buộc. Máy chủ NÊN gửi trường này; giá trị do bên gửi tự khai báo, tương tự như `clientInfo`. |

Không có `initialize` bắt tay trước yêu cầu này và cũng không có ID phiên: mỗi
yêu cầu mang theo phiên bản và khả năng riêng. Qua HTTP, các giá trị tương tự
cũng được phản ánh trong các tiêu đề `Mcp-Method`, `Mcp-Name`và `MCP-Protocol-Version`
mà bạn sẽ tìm hiểu trong bài [truyền phát HTTP](../06-http-streaming/README.md).
Để xem danh sách đầy đủ các trường của từng yêu cầu, hãy tham khảo
[Các trường chung: `_meta`](https://modelcontextprotocol.io/specification/2026-07-28/basic#_meta).

## Kiểm thử và gỡ lỗi

Trước khi bắt đầu kiểm thử máy chủ MCP, điều quan trọng là hiểu các công cụ hiện có và các phương pháp tốt nhất để gỡ lỗi. Kiểm thử hiệu quả giúp đảm bảo máy chủ hoạt động như mong đợi, đồng thời giúp bạn nhanh chóng xác định và giải quyết vấn đề. Phần sau trình bày các cách được khuyến nghị để xác thực phần triển khai MCP của bạn.

MCP cung cấp các công cụ giúp bạn kiểm thử và gỡ lỗi máy chủ:

- **Công cụ Inspector**, giao diện đồ họa này cho phép bạn kết nối với máy chủ và kiểm thử công cụ, lời nhắc cùng tài nguyên.
- **curl**, bạn cũng có thể kết nối với máy chủ bằng công cụ dòng lệnh như curl hoặc các ứng dụng khách khác có thể tạo và chạy lệnh HTTP.

### Sử dụng MCP Inspector

MCP Inspector [MCP Inspector](https://github.com/modelcontextprotocol/inspector) là công cụ kiểm thử trực quan giúp bạn:

1. **Khám phá khả năng của máy chủ**: Tự động phát hiện các tài nguyên, công cụ và lời nhắc hiện có
2. **Kiểm thử việc thực thi công cụ**: Thử các tham số khác nhau và xem phản hồi theo thời gian thực
3. **Xem siêu dữ liệu máy chủ**: Kiểm tra thông tin máy chủ, lược đồ và cấu hình

```bash
# ex TypeScript, installing and running MCP Inspector
npx @modelcontextprotocol/inspector@2.18.0 node build/index.js
```

Chạy lệnh này từ giải pháp [TypeScript đã được xây dựng](./solution/typescript/README.md).
Chọn thời kỳ giao thức hiện đại trong Inspector, sau đó kết nối với máy chủ và
liệt kê các công cụ của máy chủ. Nếu phiên bản 2.18.0 không có trong kho npm của bạn, hãy xem
bài học về [Inspector](../13-mcp-inspector/README.md#installation) để biết
phương án dùng bản phát hành chính thức.

Ảnh chụp màn hình Inspector 0.8.0 cũ này minh họa một máy chủ stdio đã kết nối:
chỉ báo **Đã kết nối** màu xanh lá hiển thị. Bố cục và các thẻ của phiên bản này không phải là
tài liệu tham khảo cho Inspector 2.18.0.

![Inspector 0.8.0 hiển thị máy chủ stdio đã kết nối và chỉ báo Đã kết nối màu xanh lá.](../../../../translated_images/vi/connected.73d1e042c24075d3.webp)

## Các sự cố thiết lập thường gặp và cách giải quyết

| Sự cố | Giải pháp khả thi |
|-------|-------------------|
| Kết nối bị từ chối | Kiểm tra xem máy chủ có đang chạy và cổng có chính xác không |
| Lỗi thực thi công cụ | Xem lại việc xác thực tham số và xử lý lỗi |
| Lỗi xác thực | Xác minh khóa API và quyền |
| Lỗi xác thực lược đồ | Đảm bảo các tham số khớp với lược đồ đã định nghĩa |
| Máy chủ không khởi động | Kiểm tra xung đột cổng hoặc phần phụ thuộc còn thiếu |
| Lỗi CORS | Cấu hình tiêu đề CORS phù hợp cho các yêu cầu khác nguồn |
| Sự cố xác thực | Xác minh tính hợp lệ của mã thông báo và quyền |

## Phát triển cục bộ

Trong quá trình phát triển cục bộ, ứng dụng khách có thể khởi chạy máy chủ dưới dạng tiến trình con và
trao đổi thông điệp qua đầu vào và đầu ra tiêu chuẩn (stdio). Giải pháp
[TypeScript](./solution/typescript/README.md) giải thích cách xây dựng
và chạy máy chủ. Máy chủ chờ thông điệp MCP trên stdin và không mở cổng HTTP;
đừng thử kết nối với máy chủ bằng URL trình duyệt.

## Xây dựng máy chủ MCP đầu tiên

Chúng ta đã tìm hiểu [các khái niệm cốt lõi](../../01-CoreConcepts/README.md) trong bài học trước; giờ là lúc vận dụng kiến thức đó.

### Máy chủ có thể làm gì

Trước khi bắt đầu viết mã, hãy cùng nhắc lại những việc máy chủ có thể làm:

Ví dụ, máy chủ MCP có thể:

- Truy cập tệp và cơ sở dữ liệu cục bộ
- Kết nối với API từ xa
- Thực hiện tính toán
- Tích hợp với các công cụ và dịch vụ khác
- Cung cấp giao diện người dùng để tương tác

Tuyệt, giờ ta đã biết máy chủ có thể làm gì, hãy bắt đầu viết mã.

## Bài thực hành: Tạo máy chủ

Chọn một ngôn ngữ và làm theo phần tương ứng trong từng bước. Để tạo máy chủ:

- Cài đặt MCP SDK.
- Tạo dự án và thiết lập cấu trúc dự án.
- Viết mã máy chủ.
- Kiểm thử máy chủ.

### -1- Tạo dự án

#### TypeScript

Sử dụng giải pháp [TypeScript đã được đưa vào kho mã](solution/typescript/README.md), hoặc tạo một dự án ES module mới:

```sh
mkdir mcp-server
cd mcp-server
npm init -y
npm pkg set type=module
npm pkg set "scripts.build=tsc" "scripts.start=node build/index.js"
```

#### Python

```sh
# Create project dir
mkdir calculator-server
cd calculator-server
# Open the folder in Visual Studio Code - Skip this if you are using a different IDE
code .
```

#### .NET

```sh
dotnet new console -n McpCalculatorServer --framework net10.0
cd McpCalculatorServer
```

#### Java

Đối với Java, hãy tạo dự án Spring Boot:

```bash
curl https://start.spring.io/starter.zip \
  -d dependencies=web \
  -d javaVersion=25 \
  -d type=maven-project \
  -d groupId=com.example \
  -d artifactId=calculator-server \
  -d name=McpServer \
  -d packageName=com.microsoft.mcp.sample.server \
  -o calculator-server.zip
```

Giải nén tệp zip:

```bash
unzip calculator-server.zip -d calculator-server
cd calculator-server
```

Thêm cấu hình đầy đủ sau vào tệp *pom.xml* :

```xml
<?xml version="1.0" encoding="UTF-8"?>
<project xmlns="http://maven.apache.org/POM/4.0.0"
    xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance"
    xsi:schemaLocation="http://maven.apache.org/POM/4.0.0 http://maven.apache.org/xsd/maven-4.0.0.xsd">
    <modelVersion>4.0.0</modelVersion>
    
    <!-- Spring Boot parent for dependency management -->
    <parent>
        <groupId>org.springframework.boot</groupId>
        <artifactId>spring-boot-starter-parent</artifactId>
        <version>4.1.2</version>
        <relativePath />
    </parent>

    <!-- Project coordinates -->
    <groupId>com.example</groupId>
    <artifactId>calculator-server</artifactId>
    <version>0.0.1-SNAPSHOT</version>
    <name>Calculator Server</name>
    <description>Basic calculator MCP service for beginners</description>

    <!-- Properties -->
    <properties>
        <java.version>25</java.version>
        <maven.compiler.source>25</maven.compiler.source>
        <maven.compiler.target>25</maven.compiler.target>
    </properties>

    <!-- Spring AI BOM for version management -->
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

    <!-- Dependencies -->
    <dependencies>
        <dependency>
            <groupId>org.springframework.ai</groupId>
            <artifactId>spring-ai-starter-mcp-server-webflux</artifactId>
        </dependency>
        <dependency>
            <groupId>org.springframework.boot</groupId>
            <artifactId>spring-boot-starter-actuator</artifactId>
        </dependency>
        <dependency>
         <groupId>org.springframework.boot</groupId>
         <artifactId>spring-boot-starter-test</artifactId>
         <scope>test</scope>
      </dependency>
    </dependencies>

    <!-- Build configuration -->
    <build>
        <plugins>
            <plugin>
                <groupId>org.springframework.boot</groupId>
                <artifactId>spring-boot-maven-plugin</artifactId>
            </plugin>
            <plugin>
                <groupId>org.apache.maven.plugins</groupId>
                <artifactId>maven-compiler-plugin</artifactId>
                <configuration>
                    <release>25</release>
                </configuration>
            </plugin>
        </plugins>
    </build>
</project>
```

Mẫu được đưa vào kho mã sử dụng Spring Boot 4.1.2, Spring AI 2.1.0, MCP Java SDK
2.2.0 và Java 25. Không cần dùng kho snapshot hoặc milestone.

Chọn giao thức hiện đại độc lập, được phục vụ tại `/mcp`, trong
*src/main/resources/application.properties*. Đừng phụ thuộc vào phương thức truyền tải
mặc định hoặc thay thế bằng chế độ Streamable HTTP cũ dựa trên phiên:

```properties
spring.application.name=calculator-server
server.address=127.0.0.1

# Serve MCP over the Streamable HTTP transport at http://localhost:8080/mcp
spring.ai.mcp.server.name=calculator-server
spring.ai.mcp.server.version=1.0.0
spring.ai.mcp.server.protocol=MODERN
```

Đối với máy chủ HTTP cục bộ, sao chép tệp đã có trong kho mã
[`TransportSecurityConfig.java`](../../../../03-GettingStarted/01-first-server/solution/java/src/main/java/com/microsoft/mcp/sample/server/config/TransportSecurityConfig.java)
vào cùng đường dẫn gói trong dự án của bạn. Tệp này xác thực các tiêu đề Host và Origin
để cho phép truy cập loopback. Máy chủ chỉ là ví dụ cục bộ, không phải bản
triển khai từ xa được bảo mật.

#### Rust

```sh
mkdir calculator-server
cd calculator-server
cargo init
```

### -2- Thêm phần phụ thuộc

Giờ bạn đã tạo dự án, tiếp theo hãy thêm các phần phụ thuộc:

#### TypeScript

Sử dụng Node.js 26.14.0 LTS. Cài đặt SDK dạng mô-đun, không dùng gói nguyên khối cũ:

```sh
npm install @modelcontextprotocol/server@2.4.0 zod@^4.6.7
npm install --save-dev typescript @types/node
```

#### Python

```sh
# Create a virtual env and install dependencies
python -m venv venv
venv\Scripts\activate
pip install "mcp[cli]>=2.3.0,<3"
```

Trên macOS hoặc Linux, hãy kích hoạt môi trường bằng `source venv/bin/activate`
thay vào đó.

#### Java

```bash
./mvnw clean install -DskipTests
```

#### Rust

```sh
cargo add rmcp@3.12.1 --features server,transport-io
cargo add serde
cargo add tokio --features rt-multi-thread
```

### -3- Tạo tệp dự án

#### TypeScript

Gói giải pháp [này](../../../../03-GettingStarted/01-first-server/solution/typescript/package.json) bao gồm tệp khóa có thể tái tạo và các tập lệnh dựng. Hãy dùng các lệnh `tsconfig.json`, tạo `src/index.ts`và dựng bằng `npm run build`.

#### Python

Tạo một tệp có tên *server.py* trong trình soạn thảo của bạn.

#### .NET

Cài đặt các gói NuGet cần thiết (bài học này sử dụng .NET 10 SDK):

```sh
dotnet add package ModelContextProtocol --version 2.4.1
dotnet add package Microsoft.Extensions.Hosting --version 10.0.15
```

#### Java

Đối với dự án Java Spring Boot, cấu trúc dự án được tạo tự động.

#### Rust

Đối với Rust, tệp *src/main.rs* được tạo theo mặc định khi bạn chạy `cargo init`. Mở tệp và xóa mã mặc định.

### -4- Tạo mã máy chủ

#### TypeScript

Nhập máy chủ hiện đại và điểm vào phục vụ. Đặt các đăng ký trong một hàm factory; điểm vào phục vụ bổ sung chức năng khám phá, siêu dữ liệu theo từng yêu cầu và các trường kết quả trên giao thức truyền tải.

```typescript
import { McpServer, ResourceTemplate } from "@modelcontextprotocol/server";
import { serveStdio } from "@modelcontextprotocol/server/stdio";
import { z } from "zod";

function createServer(): McpServer {
  const server = new McpServer({ name: "Demo", version: "1.0.0" });
  // Add the registrations from the next step here.
  return server;
}
```

#### Python

```python
# server.py

from mcp.server import MCPServer

# Create an MCP server
mcp = MCPServer("Demo")
```

#### .NET

```csharp
using Microsoft.Extensions.DependencyInjection;
using Microsoft.Extensions.Hosting;
using Microsoft.Extensions.Logging;
using ModelContextProtocol.Server;
using System.ComponentModel;

var builder = Host.CreateApplicationBuilder(args);
builder.Logging.AddConsole(consoleLogOptions =>
{
    // Configure all logs to go to stderr
    consoleLogOptions.LogToStandardErrorThreshold = LogLevel.Trace;
});

builder.Services
    .AddMcpServer()
    .WithStdioServerTransport()
    .WithToolsFromAssembly();
await builder.Build().RunAsync();

// add features
```

#### Java

Đối với Java, hãy tạo các thành phần cốt lõi của máy chủ. Trước tiên, sửa đổi lớp ứng dụng chính:

*src/main/java/com/microsoft/mcp/sample/server/McpServerApplication.java*:

```java
package com.microsoft.mcp.sample.server;

import org.springframework.ai.tool.ToolCallbackProvider;
import org.springframework.ai.tool.method.MethodToolCallbackProvider;
import org.springframework.boot.SpringApplication;
import org.springframework.boot.autoconfigure.SpringBootApplication;
import org.springframework.context.annotation.Bean;
import com.microsoft.mcp.sample.server.service.CalculatorService;

@SpringBootApplication
public class McpServerApplication {

    public static void main(String[] args) {
        SpringApplication.run(McpServerApplication.class, args);
    }
    
    @Bean
    public ToolCallbackProvider calculatorTools(CalculatorService calculator) {
        return MethodToolCallbackProvider.builder().toolObjects(calculator).build();
    }
}
```

Tạo dịch vụ máy tính *src/main/java/com/microsoft/mcp/sample/server/service/CalculatorService.java*:

```java
package com.microsoft.mcp.sample.server.service;

import org.springframework.ai.tool.annotation.Tool;
import org.springframework.stereotype.Service;

/**
 * Service for basic calculator operations.
 * This service provides simple calculator functionality through MCP.
 */
@Service
public class CalculatorService {

    /**
     * Add two numbers
     * @param a The first number
     * @param b The second number
     * @return The sum of the two numbers
     */
    @Tool(description = "Add two numbers together")
    public String add(double a, double b) {
        double result = a + b;
        return formatResult(a, "+", b, result);
    }

    /**
     * Subtract one number from another
     * @param a The number to subtract from
     * @param b The number to subtract
     * @return The result of the subtraction
     */
    @Tool(description = "Subtract the second number from the first number")
    public String subtract(double a, double b) {
        double result = a - b;
        return formatResult(a, "-", b, result);
    }

    /**
     * Multiply two numbers
     * @param a The first number
     * @param b The second number
     * @return The product of the two numbers
     */
    @Tool(description = "Multiply two numbers together")
    public String multiply(double a, double b) {
        double result = a * b;
        return formatResult(a, "*", b, result);
    }

    /**
     * Divide one number by another
     * @param a The numerator
     * @param b The denominator
     * @return The result of the division
     */
    @Tool(description = "Divide the first number by the second number")
    public String divide(double a, double b) {
        if (b == 0) {
            return "Error: Cannot divide by zero";
        }
        double result = a / b;
        return formatResult(a, "/", b, result);
    }

    /**
     * Calculate the power of a number
     * @param base The base number
     * @param exponent The exponent
     * @return The result of raising the base to the exponent
     */
    @Tool(description = "Calculate the power of a number (base raised to an exponent)")
    public String power(double base, double exponent) {
        double result = Math.pow(base, exponent);
        return formatResult(base, "^", exponent, result);
    }

    /**
     * Calculate the square root of a number
     * @param number The number to find the square root of
     * @return The square root of the number
     */
    @Tool(description = "Calculate the square root of a number")
    public String squareRoot(double number) {
        if (number < 0) {
            return "Error: Cannot calculate square root of a negative number";
        }
        double result = Math.sqrt(number);
        return String.format("√%.2f = %.2f", number, result);
    }

    /**
     * Calculate the modulus (remainder) of division
     * @param a The dividend
     * @param b The divisor
     * @return The remainder of the division
     */
    @Tool(description = "Calculate the remainder when one number is divided by another")
    public String modulus(double a, double b) {
        if (b == 0) {
            return "Error: Cannot divide by zero";
        }
        double result = a % b;
        return formatResult(a, "%", b, result);
    }

    /**
     * Calculate the absolute value of a number
     * @param number The number to find the absolute value of
     * @return The absolute value of the number
     */
    @Tool(description = "Calculate the absolute value of a number")
    public String absolute(double number) {
        double result = Math.abs(number);
        return String.format("|%.2f| = %.2f", number, result);
    }

    /**
     * Get help about available calculator operations
     * @return Information about available operations
     */
    @Tool(description = "Get help about available calculator operations")
    public String help() {
        return "Basic Calculator MCP Service\n\n" +
               "Available operations:\n" +
               "1. add(a, b) - Adds two numbers\n" +
               "2. subtract(a, b) - Subtracts the second number from the first\n" +
               "3. multiply(a, b) - Multiplies two numbers\n" +
               "4. divide(a, b) - Divides the first number by the second\n" +
               "5. power(base, exponent) - Raises a number to a power\n" +
               "6. squareRoot(number) - Calculates the square root\n" + 
               "7. modulus(a, b) - Calculates the remainder of division\n" +
               "8. absolute(number) - Calculates the absolute value\n\n" +
               "Example usage: add(5, 3) will return 5 + 3 = 8";
    }

    /**
     * Format the result of a calculation
     */
    private String formatResult(double a, String operator, double b, double result) {
        return String.format("%.2f %s %.2f = %.2f", a, operator, b, result);
    }
}
```

<details>
<summary>Các thành phần chẩn đoán Java tùy chọn</summary>

Những phần bổ sung này không bảo mật máy chủ
cho môi trường production; triển khai từ xa cần thêm các biện pháp kiểm soát.

Tạo cấu hình khởi động *src/main/java/com/microsoft/mcp/sample/server/config/StartupConfig.java*:

```java
package com.microsoft.mcp.sample.server.config;

import org.springframework.boot.CommandLineRunner;
import org.springframework.context.annotation.Bean;
import org.springframework.context.annotation.Configuration;

@Configuration
public class StartupConfig {
    
    @Bean
    public CommandLineRunner startupInfo() {
        return args -> {
            System.out.println("\n" + "=".repeat(60));
            System.out.println("Calculator MCP Server is starting...");
            System.out.println("MCP endpoint (Streamable HTTP): http://localhost:8080/mcp");
            System.out.println("Health check: http://localhost:8080/actuator/health");
            System.out.println("=".repeat(60) + "\n");
        };
    }
}
```

Tạo bộ điều khiển tình trạng *src/main/java/com/microsoft/mcp/sample/server/controller/HealthController.java*:

```java
package com.microsoft.mcp.sample.server.controller;

import org.springframework.http.ResponseEntity;
import org.springframework.web.bind.annotation.GetMapping;
import org.springframework.web.bind.annotation.RestController;
import java.time.LocalDateTime;
import java.util.HashMap;
import java.util.Map;

@RestController
public class HealthController {
    
    @GetMapping("/health")
    public ResponseEntity<Map<String, Object>> healthCheck() {
        Map<String, Object> response = new HashMap<>();
        response.put("status", "UP");
        response.put("timestamp", LocalDateTime.now().toString());
        response.put("service", "Calculator MCP Server");
        return ResponseEntity.ok(response);
    }
}
```

Tạo trình xử lý ngoại lệ *src/main/java/com/microsoft/mcp/sample/server/exception/GlobalExceptionHandler.java*:

```java
package com.microsoft.mcp.sample.server.exception;

import org.springframework.http.HttpStatus;
import org.springframework.http.ResponseEntity;
import org.springframework.web.bind.annotation.ExceptionHandler;
import org.springframework.web.bind.annotation.RestControllerAdvice;

@RestControllerAdvice
public class GlobalExceptionHandler {

    @ExceptionHandler(IllegalArgumentException.class)
    public ResponseEntity<ErrorResponse> handleIllegalArgumentException(IllegalArgumentException ex) {
        ErrorResponse error = new ErrorResponse(
            "Invalid_Input", 
            "Invalid input parameter: " + ex.getMessage());
        return new ResponseEntity<>(error, HttpStatus.BAD_REQUEST);
    }

    public static class ErrorResponse {
        private String code;
        private String message;

        public ErrorResponse(String code, String message) {
            this.code = code;
            this.message = message;
        }

        // Getters
        public String getCode() { return code; }
        public String getMessage() { return message; }
    }
}
```

Tạo biểu ngữ tùy chỉnh *src/main/resources/banner.txt*:

```text
_____      _            _       _             
 / ____|    | |          | |     | |            
| |     __ _| | ___ _   _| | __ _| |_ ___  _ __ 
| |    / _` | |/ __| | | | |/ _` | __/ _ \| '__|
| |___| (_| | | (__| |_| | | (_| | || (_) | |   
 \_____\__,_|_|\___|\__,_|_|\__,_|\__\___/|_|   
                                                
Calculator MCP Server v1.0
Spring Boot MCP Application
```

</details>

#### Rust

Thêm đoạn mã sau vào đầu tệp *src/main.rs* này. Đoạn mã nhập các thư viện và mô-đun cần thiết cho máy chủ MCP của bạn.

```rust
use rmcp::{
    handler::server::{router::tool::ToolRouter, wrapper::Parameters},
    model::{ProtocolVersion, ServerCapabilities, ServerConfig},
    schemars, tool, tool_handler, tool_router,
    transport::stdio,
    ServerHandler, ServiceExt,
};
use std::error::Error;
```

Máy chủ máy tính sẽ rất đơn giản, chỉ có thể cộng hai số với nhau. Hãy tạo một struct để biểu diễn yêu cầu tính toán.

```rust
#[derive(Debug, serde::Deserialize, schemars::JsonSchema)]
pub struct CalculatorRequest {
    pub a: f64,
    pub b: f64,
}
```

Tiếp theo, tạo một struct để biểu diễn máy chủ máy tính. Struct này sẽ chứa bộ định tuyến công cụ, được dùng để đăng ký các công cụ.

```rust
#[derive(Debug, Clone)]
pub struct Calculator {
    tool_router: ToolRouter<Self>,
}
```

Bây giờ, chúng ta có thể triển khai `Calculator` struct để tạo một phiên bản máy chủ mới và triển khai bộ xử lý máy chủ để cung cấp thông tin về máy chủ.

```rust
#[tool_router]
impl Calculator {
    pub fn new() -> Self {
        Self {
            tool_router: Self::tool_router(),
        }
    }
}

#[tool_handler(router = self.tool_router)]
impl ServerHandler for Calculator {
    fn get_info(&self) -> ServerConfig {
        ServerConfig::new(ServerCapabilities::builder().enable_tools().build())
            .with_protocol_version(ProtocolVersion::V_2026_07_28)
            .with_instructions("A simple calculator tool")
    }

    fn supported_protocol_versions(&self) -> std::borrow::Cow<'static, [ProtocolVersion]> {
        std::borrow::Cow::Borrowed(&[ProtocolVersion::V_2026_07_28])
    }
}
```

Cuối cùng, chúng ta cần triển khai hàm chính để khởi động máy chủ. Hàm này sẽ tạo một phiên bản của `Calculator` struct và phục vụ nó qua đầu vào tiêu chuẩn/đầu ra.

```rust
#[tokio::main]
async fn main() -> Result<(), Box<dyn Error>> {
    let service = Calculator::new().serve(stdio()).await?;
    service.waiting().await?;
    Ok(())
}
```

Máy chủ hiện đã được thiết lập để cung cấp thông tin cơ bản về chính nó. Tiếp theo, chúng ta sẽ thêm một công cụ để thực hiện phép cộng.

### -5- Thêm công cụ và tài nguyên

Thêm một công cụ và một tài nguyên bằng cách thêm đoạn mã sau:

#### TypeScript

Bên trong factory, đăng ký một công cụ với lược đồ đầy đủ và một mẫu tài nguyên:

```typescript
server.registerTool("add",
  { inputSchema: z.object({ a: z.number(), b: z.number() }) },
  async ({ a, b }) => ({
    content: [{ type: "text", text: String(a + b) }]
  })
);

// Add a dynamic greeting resource
server.registerResource(
  "greeting",
  new ResourceTemplate("greeting://{name}", { list: undefined }),
  { mimeType: "text/plain" },
  async (uri, { name }) => ({
    contents: [{
      uri: uri.href,
      text: `Hello, ${name}!`
    }]
  })
);
```

Kết quả của công cụ chứa `content`; kết quả của tài nguyên chứa `contents`. SDK thêm `resultType: "complete"` tại ranh giới giao thức.

#### Python

```python
# Add an addition tool
@mcp.tool()
def add(a: int, b: int) -> int:
    """Add two numbers"""
    return a + b

# Add a dynamic greeting resource
@mcp.resource("greeting://{name}")
def get_greeting(name: str) -> str:
    """Get a personalized greeting"""
    return f"Hello, {name}!"
```

Trong đoạn mã trước, chúng ta đã:

- Định nghĩa một công cụ `add` nhận các tham số `a` và `b`là các số nguyên.
- Tạo một tài nguyên có tên `greeting` nhận tham số `name`.

#### .

Thêm đoạn mã này vào tệp Program.cs:

```csharp
[McpServerToolType]
public static class CalculatorTool
{
    [McpServerTool, Description("Adds two numbers")]
    public static string Add(int a, int b) => $"Sum {a + b}";
}
```

#### Java

Các công cụ đã được tạo ở bước trước.

#### Rust

Thêm một công cụ mới bên trong khối `impl Calculator` :

```rust
#[tool(description = "Adds a and b")]
async fn add(
    &self,
    Parameters(CalculatorRequest { a, b }): Parameters<CalculatorRequest>,
) -> String {
    (a + b).to_string()
}
```

### -6- Mã hoàn chỉnh

Hãy thêm đoạn mã cuối cùng cần thiết để khởi động máy chủ:

#### TypeScript

Phục vụ factory thay vì tự kết nối theo cách cũ. Hoàn thiện `src/index.ts`:

```typescript
import { McpServer, ResourceTemplate } from "@modelcontextprotocol/server";
import { serveStdio } from "@modelcontextprotocol/server/stdio";
import { z } from "zod";

function createServer(): McpServer {
const server = new McpServer({
  name: "Demo",
  version: "1.0.0"
});

// Add an addition tool
server.registerTool("add",
  { inputSchema: z.object({ a: z.number(), b: z.number() }) },
  async ({ a, b }) => ({
    content: [{ type: "text", text: String(a + b) }]
  })
);

// Add a dynamic greeting resource
server.registerResource(
  "greeting",
  new ResourceTemplate("greeting://{name}", { list: undefined }),
  { mimeType: "text/plain" },
  async (uri, { name }) => ({
    contents: [{
      uri: uri.href,
      text: `Hello, ${name}!`
    }]
  })
);

server.registerPrompt(
  "review-code",
  { argsSchema: z.object({ code: z.string() }) },
  ({ code }) => ({
    messages: [{
      role: "user",
      content: {
        type: "text",
        text: `Please review this code:\n\n${code}`
      }
    }]
  })
);

return server;
}

serveStdio(createServer, { legacy: "reject", onerror: console.error });
```

#### Python

```python
# server.py
from mcp.server import MCPServer

# Create an MCP server
mcp = MCPServer("Demo")


# Add an addition tool
@mcp.tool()
def add(a: int, b: int) -> int:
    """Add two numbers"""
    return a + b

@mcp.tool()
def subtract(a: int, b: int) -> int:
    """Subtract two numbers"""
    return a - b

# Add a dynamic greeting resource
@mcp.resource("greeting://{name}")
def get_greeting(name: str) -> str:
    """Get a personalized greeting"""
    return f"Hello, {name}!"


# Main execution block - this is required to run the server
if __name__ == "__main__":
    mcp.run()
```

#### .NET

Tạo tệp Program.cs với nội dung sau:

```csharp
using Microsoft.Extensions.DependencyInjection;
using Microsoft.Extensions.Hosting;
using Microsoft.Extensions.Logging;
using ModelContextProtocol.Server;
using System.ComponentModel;

var builder = Host.CreateApplicationBuilder(args);
builder.Logging.AddConsole(consoleLogOptions =>
{
    // Configure all logs to go to stderr
    consoleLogOptions.LogToStandardErrorThreshold = LogLevel.Trace;
});

builder.Services
    .AddMcpServer()
    .WithStdioServerTransport()
    .WithToolsFromAssembly();
await builder.Build().RunAsync();

[McpServerToolType]
public static class CalculatorTool
{
    [McpServerTool, Description("Adds two numbers")]
    public static string Add(int a, int b) => $"Sum {a + b}";
}
```

#### Java

Lớp ứng dụng hoàn chỉnh của bạn sẽ có dạng như sau:

```java
// McpServerApplication.java
package com.microsoft.mcp.sample.server;

import org.springframework.ai.tool.ToolCallbackProvider;
import org.springframework.ai.tool.method.MethodToolCallbackProvider;
import org.springframework.boot.SpringApplication;
import org.springframework.boot.autoconfigure.SpringBootApplication;
import org.springframework.context.annotation.Bean;
import com.microsoft.mcp.sample.server.service.CalculatorService;

@SpringBootApplication
public class McpServerApplication {

    public static void main(String[] args) {
        SpringApplication.run(McpServerApplication.class, args);
    }
    
    @Bean
    public ToolCallbackProvider calculatorTools(CalculatorService calculator) {
        return MethodToolCallbackProvider.builder().toolObjects(calculator).build();
    }
}
```

#### Rust

Mã cuối cùng cho máy chủ Rust sẽ có dạng như sau:

```rust
use rmcp::{
    ServerHandler, ServiceExt,
    handler::server::{router::tool::ToolRouter, wrapper::Parameters},
    model::{ProtocolVersion, ServerCapabilities, ServerConfig},
    schemars, tool, tool_handler, tool_router,
    transport::stdio,
};
use std::error::Error;

#[derive(Debug, Clone)]
pub struct Calculator {
    tool_router: ToolRouter<Self>,
}

#[derive(Debug, serde::Deserialize, schemars::JsonSchema)]
pub struct CalculatorRequest {
    pub a: f64,
    pub b: f64,
}

impl Default for Calculator {
    fn default() -> Self {
        Self::new()
    }
}

#[tool_router]
impl Calculator {
    pub fn new() -> Self {
        Self {
            tool_router: Self::tool_router(),
        }
    }

    #[tool(description = "Adds a and b")]
    async fn add(
        &self,
        Parameters(CalculatorRequest { a, b }): Parameters<CalculatorRequest>,
    ) -> String {
        (a + b).to_string()
    }
}

#[tool_handler(router = self.tool_router)]
impl ServerHandler for Calculator {
    fn get_info(&self) -> ServerConfig {
        ServerConfig::new(ServerCapabilities::builder().enable_tools().build())
            .with_protocol_version(ProtocolVersion::V_2026_07_28)
            .with_instructions("A simple calculator tool")
    }

    fn supported_protocol_versions(&self) -> std::borrow::Cow<'static, [ProtocolVersion]> {
        std::borrow::Cow::Borrowed(&[ProtocolVersion::V_2026_07_28])
    }
}

#[tokio::main]
async fn main() -> Result<(), Box<dyn Error>> {
    let service = Calculator::new().serve(stdio()).await?;
    service.waiting().await?;
    Ok(())
}
```

### -7- Kiểm tra máy chủ

Khởi động máy chủ bằng lệnh sau:

#### TypeScript

Hãy biên dịch trước khi kết nối máy khách:

```sh
npm run build
```

`npm start` chờ JSON-RPC trên stdin. Máy khách hoặc Inspector thường tự khởi chạy tiến trình này.

#### Python

```sh
mcp run server.py
```

Máy chủ chờ máy khách kết nối qua stdio. Dừng máy chủ bằng Ctrl+C trước khi khởi chạy
Inspector, chương trình sẽ khởi chạy tiến trình máy chủ riêng.

#### .NET

Từ thư mục dự án:

```sh
dotnet run
```

#### Java

```bash
./mvnw clean install -DskipTests
java -jar target/calculator-server-0.0.1-SNAPSHOT.jar
```

#### Rust

Chạy các lệnh sau để định dạng và chạy máy chủ:

```sh
cargo fmt
cargo run
```

### -8- Chạy bằng Inspector

Inspector là một công cụ tuyệt vời có thể khởi động máy chủ và cho phép bạn tương tác với máy chủ để kiểm tra xem máy chủ có hoạt động hay không. Hãy khởi động công cụ:

> [!NOTE]
> trường "command" có thể hiển thị khác đi vì trường này chứa lệnh chạy máy chủ bằng môi trường chạy cụ thể của bạn/

#### TypeScript

Chạy Inspector 2.18.0 với tính năng tự động phát hiện hiện đại được bật:

```sh
npx @modelcontextprotocol/inspector@2.18.0 --cli node build/index.js --protocol-era modern --method tools/list
```

Chọn thời kỳ giao thức **modern** cũng trong giao diện Inspector. Máy khách phải ghim phiên bản `2026-07-28`; phiên bản mặc định của máy khách SDK là legacy.

#### Python

Từ thư mục chứa `server.py`, hãy khởi chạy Inspector đã ghim phiên bản:

```sh
npx @modelcontextprotocol/inspector@2.18.0 mcp run server.py
```

Nếu bạn đang dùng một công cụ hoặc IDE cho phép cấu hình lệnh và đối số để chạy tập lệnh, 
hãy nhớ đặt `python` trong trường `Command` và `server.py` thành `Arguments`. Điều này đảm bảo tập lệnh chạy chính xác.

#### .NET

Từ thư mục dự án:

```sh
npx @modelcontextprotocol/inspector@2.18.0 dotnet run
```

#### Java

Đảm bảo máy chủ máy tính đang chạy, sau đó khởi chạy Inspector:

```cmd
npx @modelcontextprotocol/inspector@2.18.0
```

Trong giao diện web của Inspector:

1. Chọn "Streamable HTTP" làm loại giao vận
2. Đặt URL thành: `http://127.0.0.1:8080/mcp`
3. Nhấp vào "Connect"

Ảnh chụp màn hình Inspector 0.10.2 cũ sau đây minh họa kết quả của một công cụ. Ảnh này
cho thấy phương thức giao vận HTTP+SSE đã lỗi thời, không phải cấu hình Java hiện tại ở trên.

![Inspector 0.10.2 hiển thị kết quả phép chia qua HTTP+SSE cũ.](../../../../translated_images/vi/tool.163d33e3ee307e20.webp)

Tiếp theo, hãy tương tác với máy chủ.

Hai ảnh chụp màn hình tiếp theo cho thấy Inspector 0.8.0 với một máy chủ stdio khác.
Chúng chỉ minh họa trạng thái kết nối, không phải cấu hình Java hay
bố cục Inspector hiện tại.

![Inspector 0.8.0 hiển thị máy chủ stdio đã ngắt kết nối và nút Connect.](../../../../translated_images/vi/connect.141db0b2bd05f096.webp)

1. Kết nối với máy chủ. Ảnh chụp màn hình cũ bên dưới hiển thị chỉ báo
   **Đã kết nối** .

   ![Inspector 0.8.0 hiển thị máy chủ stdio đã kết nối và chỉ báo Đã kết nối màu xanh lá.](../../../../translated_images/vi/connected.73d1e042c24075d3.webp)

1. Chọn **Công cụ**, để liệt kê các công cụ, chọn `add`, rồi điền các giá trị tham số.

   Ảnh chụp màn hình stdio cũ bên dưới minh họa một kết quả `add` :

   ![Inspector 0.8.0 hiển thị các đầu vào phép cộng 7 và 9 cùng kết quả 16.](../../../../translated_images/vi/ran-tool.a5a6ee878c1369ec.webp)

Chúc mừng, bạn đã tạo và chạy thành công máy chủ đầu tiên của mình!

#### Rust

Để chạy máy chủ Rust bằng CLI MCP Inspector, hãy dùng lệnh sau:

```sh
npx @modelcontextprotocol/inspector@2.18.0 --cli cargo run --protocol-era modern --method tools/call --tool-name add --tool-arg a=1 b=2
```

### SDK chính thức

MCP cung cấp SDK chính thức cho nhiều ngôn ngữ:

- [C# SDK](https://github.com/modelcontextprotocol/csharp-sdk) - Được duy trì với sự hợp tác của Microsoft
- [SDK Java](https://github.com/modelcontextprotocol/java-sdk) - Được duy trì với sự hợp tác của Spring AI
- [SDK TypeScript](https://github.com/modelcontextprotocol/typescript-sdk) - Bản triển khai TypeScript chính thức
- [SDK Python](https://github.com/modelcontextprotocol/python-sdk) - Bản triển khai Python chính thức
- [SDK Kotlin](https://github.com/modelcontextprotocol/kotlin-sdk) - Bản triển khai Kotlin chính thức
- [SDK Swift](https://github.com/modelcontextprotocol/swift-sdk) - Được duy trì với sự hợp tác của Loopwork AI
- [SDK Rust](https://github.com/modelcontextprotocol/rust-sdk) - Bản triển khai Rust chính thức

## Điểm chính

- Việc thiết lập môi trường phát triển MCP khá đơn giản nhờ các SDK dành riêng cho từng ngôn ngữ
- Xây dựng máy chủ MCP bao gồm việc tạo và đăng ký các công cụ với lược đồ rõ ràng
- Kiểm thử và gỡ lỗi là những bước thiết yếu để triển khai MCP đáng tin cậy

## Kiểm tra mức độ hiểu bài

Điều gì xảy ra khi máy khách gọi một công cụ của máy chủ? Máy chủ chạy bộ
xử lý công cụ và trả kết quả về cho máy khách. Bộ xử lý an toàn phải xác thực
các đầu vào của nó.

## Mẫu

- [Máy tính Java](../samples/java/calculator/README.md)
- [Máy tính .NET](../../../../03-GettingStarted/samples/csharp)
- [Máy tính JavaScript](../samples/javascript/README.md)
- [Máy tính TypeScript](../samples/typescript/README.md)
- [Máy tính Python](../../../../03-GettingStarted/samples/python)
- [Máy tính Rust](../../../../03-GettingStarted/samples/rust)

## Bài tập

Tạo một máy chủ MCP đơn giản với công cụ tùy chọn của bạn:

1. Triển khai công cụ bằng ngôn ngữ bạn ưu tiên (.NET, Java, Python, TypeScript hoặc Rust).
2. Xác định các tham số đầu vào và giá trị trả về.
3. Chạy công cụ Inspector để đảm bảo máy chủ hoạt động như mong muốn.
4. Kiểm thử phần triển khai với nhiều đầu vào khác nhau.

## Lời giải

[Lời giải](./solution/README.md)

## Tài nguyên bổ sung

- [Xây dựng tác tử bằng Model Context Protocol trên Azure](https://learn.microsoft.com/azure/developer/ai/intro-agents-mcp)

## Tiếp theo là gì

Tiếp theo: [Bắt đầu với máy khách MCP](../02-client/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Tuyên bố miễn trừ trách nhiệm**:
Tài liệu này đã được dịch bằng dịch vụ dịch thuật AI [Co-op Translator](https://github.com/Azure/co-op-translator). Mặc dù chúng tôi cố gắng đảm bảo độ chính xác, xin lưu ý rằng bản dịch tự động có thể chứa lỗi hoặc sai sót. Tài liệu gốc bằng ngôn ngữ gốc nên được coi là nguồn tin chính thức. Đối với thông tin quan trọng, nên sử dụng dịch vụ dịch thuật chuyên nghiệp bởi con người. Chúng tôi không chịu trách nhiệm về bất kỳ hiểu lầm hoặc giải thích sai nào phát sinh từ việc sử dụng bản dịch này.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->