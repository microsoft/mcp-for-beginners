# MCP 入门

本课程面向 [MCP 规范 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**级别:** 初级。 **预计时长:** 45–90 分钟，不包括环境设置。
**先修要求:** [核心概念](../../01-CoreConcepts/README.md) 以及基本的
所选语言编程知识。

**学习路径:** [上一步：核心概念](../../01-CoreConcepts/README.md) |
[下一步：创建客户端](../02-client/README.md).

欢迎开始学习模型上下文协议 (MCP)! 无论你是刚接触 MCP，还是希望深入了解，本指南都会带你了解必要的环境设置和开发流程。你将了解 MCP 如何让 AI 模型与应用程序无缝集成，并学习如何快速准备环境，以构建和测试由 MCP 驱动的解决方案。

> 简而言之：如果你在构建 AI 应用，就会知道可以为 LLM 添加工具和其他资源 (大型语言模型)，让 LLM 拥有更多知识。不过，如果把这些工具和资源放在服务器上，任何客户端都可以使用应用和服务器的功能，/无需 LLM。

## 概述

本课程将指导你构建并测试一个基本的 MCP 服务器。
下一课将介绍如何连接到它的客户端。

模型上下文协议 (MCP) 是一种开放协议，用于规范应用程序向 LLM 提供上下文的方式。可以把 MCP 看作 AI 应用程序的 USB-C 接口——它提供了一种标准化方式，将 AI 模型连接到不同的数据源和工具。

## 学习目标

完成本课程后，你将能够：

- 为 MCP 设置以下语言的开发环境：C#、Java、Python、TypeScript 和 Rust
- 使用特定语言的工具和资源构建本地 MCP 服务器
- 测试服务器并排查常见的环境设置问题

## 设置 MCP 环境

开始使用 MCP 之前，准备好开发环境并了解基本工作流程十分重要。本节将指导你完成初始设置步骤，确保顺利开始使用 MCP。

### 先决条件

开始 MCP 开发之前，请确保你具备：

- <strong>开发环境</strong>: 适用于你所选语言的 (C#、Java、Python、TypeScript 或 Rust)
- **IDE/编辑器**: Visual Studio、Visual Studio Code、IntelliJ、Eclipse、PyCharm 或任何现代代码编辑器
- <strong>包管理器</strong>: NuGet、Maven/Gradle、pip、npm/yarn 或 Cargo
- **API 密钥**: 本地服务器不需要。调用 AI
  服务的示例可能需要密钥；切勿将其提交到源代码管理中。

## 基本 MCP 服务器结构

MCP 服务器通常包括：

- <strong>服务器配置</strong>: 设置端口、身份验证和其他选项
- <strong>资源</strong>: 提供给 LLM 的数据和上下文
- <strong>工具</strong>: 模型可以调用的功能
- <strong>提示</strong>: 用于生成或组织文本的模板

在练习中，你将创建一个服务器，注册一个工具并启动服务器，以
处理请求。TypeScript 示例还会注册一个问候资源
和一个代码审查提示。

### 一个请求和响应示例

SDK 会为你构建 JSON-RPC 信封，但在阅读日志或 Inspector 跟踪记录时，
了解其结构会很有帮助。下面是一个 `tools/call` 你将构建的工具的请求，
`add` 以及它的结果。其结构与
课程的 [共享线级传输记录](../../../../03-GettingStarted/17-stateless-core/wire-transcript.json).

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

| 字段 | 含义 |
| --- | --- |
| `jsonrpc`, `id` | JSON-RPC 2.0 封装。响应会重复请求的 `id` ，以便客户端将两者对应起来。重试时会使用新的 `id`. |
| `method`, `params.name`, `params.arguments` | 操作：调用 `add` 工具并传入这些参数。 |
| `_meta` › `protocolVersion` | 每个请求都必需。如果服务器不支持该版本，服务器会 `-32022` 。 |
| `_meta` › `clientCapabilities` | 每个请求都必需，即使内容为空也不例外。服务器不得根据先前请求推断功能。 |
| `_meta` › `clientInfo` | 可选。客户端应发送此字段。此信息由客户端自行报告，未经验证，因此服务器不应将其用于安全决策。凭据应通过传输方式（例如 HTTP `Authorization` 标头）传递，绝不能放在这里。 |
| `result.resultType` | 2026-07-28 结果中必需。 `complete` 表示这是最终答案。 |
| `result.content` | 工具输出。即使工具调用失败，也仍然会返回结果，其中包含 `isError: true`. |
| `result._meta` › `serverInfo` | 可选。服务器应发送此字段；它与 `clientInfo`. |

之前没有 `initialize` 握手，也没有会话 ID：每个
请求都携带自己的版本和功能。在 HTTP 上，相同的值
也会镜像到 `Mcp-Method`, `Mcp-Name`和 `MCP-Protocol-Version`
标头中，你将在 [HTTP 流式传输](../06-http-streaming/README.md).
中了解这些内容。有关每个请求字段的完整列表，请参阅
[通用字段： `_meta`](https://modelcontextprotocol.io/specification/2026-07-28/basic#_meta).

## 测试与调试

开始测试 MCP 服务器之前，了解可用工具和调试最佳实践十分重要。有效的测试可确保服务器按预期运行，并帮助你快速发现和解决问题。以下部分介绍了验证 MCP 实现的推荐方法。

MCP 提供了用于测试和调试服务器的工具：

- **Inspector 工具**, 此图形界面可让你连接到服务器并测试工具、提示和资源。
- **curl**, 你也可以使用 curl 这类命令行工具，或其他能够创建并执行 HTTP 命令的客户端连接到服务器。

### 使用 MCP Inspector

这款 [MCP Inspector](https://github.com/modelcontextprotocol/inspector) 是一个可视化测试工具，可帮助你：

1. <strong>发现服务器功能</strong>: 自动检测可用资源、工具和提示
2. <strong>测试工具执行</strong>: 尝试不同的参数并实时查看响应
3. <strong>查看服务器元数据</strong>: 检查服务器信息、架构和配置

```bash
# ex TypeScript, installing and running MCP Inspector
npx @modelcontextprotocol/inspector@2.18.0 node build/index.js
```

从已构建的 [TypeScript 解决方案](./solution/typescript/README.md).
启动 Inspector 的现代协议模式，然后连接到服务器并
列出其工具。如果 npm 注册表中没有 2.18.0 版本，请参阅
关于 [Inspector 的课程](../13-mcp-inspector/README.md#installation) 中的
官方发布版本替代方案。

这张较旧的 Inspector 0.8.0 截图展示了一个已连接的 stdio 服务器：
绿色的 <strong>已连接</strong> 指示标记清晰可见。其布局和选项卡并非
Inspector 2.18.0 的参考。

![Inspector 0.8.0 显示已连接的 stdio 服务器和绿色的“已连接”指示标记。](../../../../translated_images/zh-CN/connected.73d1e042c24075d3.webp)

## 常见环境设置问题及解决方案

| 问题 | 可能的解决方案 |
|-------|-------------------|
| 连接被拒绝 | 检查服务器是否正在运行以及端口是否正确 |
| 工具执行错误 | 检查参数验证和错误处理 |
| 身份验证失败 | 验证 API 密钥和权限 |
| 架构验证错误 | 确保参数符合定义的架构 |
| 服务器无法启动 | 检查端口冲突或缺少依赖项 |
| CORS 错误 | 为跨域请求配置正确的 CORS 标头 |
| 身份验证问题 | 验证令牌有效性和权限 |

## 本地开发

在本地开发中，客户端可以将服务器作为子进程启动，并通过
标准输入和输出 (stdio)交换消息。
[TypeScript 解决方案](./solution/typescript/README.md) 介绍了如何构建
和运行它。它会在 stdin 上等待 MCP 消息，不会打开 HTTP 端口；
不要尝试通过浏览器 URL 连接它。

## 构建你的第一个 MCP 服务器

我们已经学习了 [核心概念](../../01-CoreConcepts/README.md) ，现在该将这些知识付诸实践了。

### 服务器可以做什么

开始编写代码之前，先回顾一下服务器可以做什么：

例如，MCP 服务器可以：

- 访问本地文件和数据库
- 连接到远程 API
- 执行计算
- 与其他工具和服务集成
- 提供交互式用户界面

好了，现在我们知道可以让它做什么了，开始编写代码吧。

## 练习：创建服务器

选择一种语言，并按照每个步骤中的相应部分操作。创建服务器的步骤如下：

- 安装 MCP SDK。
- 创建项目并设置项目结构。
- 编写服务器代码。
- 测试服务器。

### -1- 创建项目

#### TypeScript

使用仓库中已包含的 [TypeScript 解决方案](solution/typescript/README.md)，或创建一个新的 ES 模块项目：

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

对于 Java，请创建一个 Spring Boot 项目：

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

解压 zip 文件：

```bash
unzip calculator-server.zip -d calculator-server
cd calculator-server
```

将以下完整配置添加到你的 *pom.xml* 文件中：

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

仓库中包含的示例使用 Spring Boot 4.1.2、Spring AI 2.1.0、MCP Java SDK
2.2.0 和 Java 25。不需要快照版或里程碑版仓库。

选择自包含的现代协议，服务地址为 `/mcp`，位于
*src/main/resources/application.properties*. 不要依赖传输
默认值，也不要替换为基于旧式会话的 Streamable HTTP 模式：

```properties
spring.application.name=calculator-server
server.address=127.0.0.1

# Serve MCP over the Streamable HTTP transport at http://localhost:8080/mcp
spring.ai.mcp.server.name=calculator-server
spring.ai.mcp.server.version=1.0.0
spring.ai.mcp.server.protocol=MODERN
```

对于本地 HTTP 服务器，请将仓库中包含的
[`TransportSecurityConfig.java`](../../../../03-GettingStarted/01-first-server/solution/java/src/main/java/com/microsoft/mcp/sample/server/config/TransportSecurityConfig.java)
复制到项目中的同一包路径。它会针对环回访问验证 Host 和 Origin 标头。
该服务器是本地示例，不适用于安全的远程
部署。

#### Rust

```sh
mkdir calculator-server
cd calculator-server
cargo init
```

### -2- 添加依赖项

现在项目已经创建好了，接下来添加依赖项：

#### TypeScript

使用 Node.js 26.14.0 LTS。安装拆分后的 SDK，而非旧版单体包：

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

在 macOS 或 Linux 上，使用以下命令激活环境： `source venv/bin/activate`
而不是使用该命令。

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

### -3- 创建项目文件

#### TypeScript

该 [解决方案包](../../../../03-GettingStarted/01-first-server/solution/typescript/package.json) 包含可复现的锁定文件和构建脚本。使用其 `tsconfig.json`，创建 `src/index.ts`，并使用以下命令构建： `npm run build`.

#### Python

在编辑器中创建一个名为 *server.py* 的文件。

#### .NET

安装所需的 NuGet 包 (本课程使用 .NET 10 SDK):

```sh
dotnet add package ModelContextProtocol --version 2.4.1
dotnet add package Microsoft.Extensions.Hosting --version 10.0.15
```

#### Java

对于 Java Spring Boot 项目，项目结构会自动创建。

#### Rust

对于 Rust，运行 *src/main.rs* 时默认会创建文件 `cargo init`。打开该文件并删除默认代码。

### -4- 编写服务器代码

#### TypeScript

导入现代服务器和服务入口。将注册逻辑放入工厂中；服务入口会添加发现功能、每请求元数据和线级结果字段。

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

对于 Java，请创建核心服务器组件。首先，修改主应用程序类：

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

创建计算器服务 *src/main/java/com/microsoft/mcp/sample/server/service/CalculatorService.java*:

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
<summary>可选的 Java 诊断组件</summary>

这些添加项并不能确保服务器
在生产环境中的安全；远程部署需要额外的控制措施。

创建启动配置 *src/main/java/com/microsoft/mcp/sample/server/config/StartupConfig.java*:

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

创建健康检查控制器 *src/main/java/com/microsoft/mcp/sample/server/controller/HealthController.java*:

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

创建异常处理程序 *src/main/java/com/microsoft/mcp/sample/server/exception/GlobalExceptionHandler.java*:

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

创建自定义横幅 *src/main/resources/banner.txt*:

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

将以下代码添加到 *src/main.rs* 文件顶部。这会导入 MCP 服务器所需的库和模块。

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

计算器服务器将实现一个简单的功能：将两个数字相加。我们先创建一个结构体来表示计算器请求。

```rust
#[derive(Debug, serde::Deserialize, schemars::JsonSchema)]
pub struct CalculatorRequest {
    pub a: f64,
    pub b: f64,
}
```

接下来，创建一个结构体来表示计算器服务器。此结构体将保存工具路由器，用于注册工具。

```rust
#[derive(Debug, Clone)]
pub struct Calculator {
    tool_router: ToolRouter<Self>,
}
```

现在，我们可以实现 `Calculator` 结构体来创建服务器的新实例，并实现服务器处理程序以提供服务器信息。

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

最后，我们需要实现 main 函数来启动服务器。此函数将创建一个 `Calculator` 结构体实例，并通过标准输入/输出为其提供服务。

```rust
#[tokio::main]
async fn main() -> Result<(), Box<dyn Error>> {
    let service = Calculator::new().serve(stdio()).await?;
    service.waiting().await?;
    Ok(())
}
```

服务器现在已设置好，可以提供基本信息。接下来，我们将添加一个用于执行加法的工具。

### -5- 添加工具和资源

添加以下代码即可添加工具和资源：

#### TypeScript

在工厂函数中，注册一个包含完整架构的工具和一个资源模板：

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

工具结果包含 `content`；资源结果包含 `contents`。SDK 会在 `resultType: "complete"` 线协议边界处添加这些内容。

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

在前面的代码中，我们已经：

- 定义了一个工具 `add` ，它接受参数 `a` 和 `b`，且两者都是整数。
- 创建了一个名为 `greeting` 的资源，它接受参数 `name`.

#### .NET

将以下内容添加到你的 Program.cs 文件中：

```csharp
[McpServerToolType]
public static class CalculatorTool
{
    [McpServerTool, Description("Adds two numbers")]
    public static string Add(int a, int b) => $"Sum {a + b}";
}
```

#### Java

工具已在上一步中创建。

#### Rust

在 `impl Calculator` 代码块中添加一个新工具：

```rust
#[tool(description = "Adds a and b")]
async fn add(
    &self,
    Parameters(CalculatorRequest { a, b }): Parameters<CalculatorRequest>,
) -> String {
    (a + b).to_string()
}
```

### -6- 最终代码

接下来添加启动服务器所需的最后一段代码：

#### TypeScript

提供工厂函数，而不是手动连接旧版连接方式。完成 `src/index.ts`:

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

创建一个 Program.cs 文件，内容如下：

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

完整的主应用程序类应如下所示：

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

Rust 服务器的最终代码应如下所示：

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

### -7- 测试服务器

使用以下命令启动服务器：

#### TypeScript

连接客户端前先进行构建：

```sh
npm run build
```

`npm start` 会在 stdin 上等待 JSON-RPC 请求。通常由客户端或 Inspector 自行启动此进程。

#### Python

```sh
mcp run server.py
```

服务器会通过 stdio 等待客户端连接。启动
Inspector 前，请按 Ctrl+C 停止服务器；Inspector 会启动自己的服务器进程。

#### .NET

在项目目录中运行：

```sh
dotnet run
```

#### Java

```bash
./mvnw clean install -DskipTests
java -jar target/calculator-server-0.0.1-SNAPSHOT.jar
```

#### Rust

运行以下命令以格式化并运行服务器：

```sh
cargo fmt
cargo run
```

### -8- 使用 Inspector 运行

Inspector 是一个很棒的工具，可以启动服务器并让你与之交互，从而测试服务器是否正常工作。我们来启动它：

> [!NOTE]
> “command”字段中的内容可能会有所不同，因为其中包含了使用特定运行时启动服务器的命令/

#### TypeScript

启用现代发现功能后，运行 Inspector 2.18.0：

```sh
npx @modelcontextprotocol/inspector@2.18.0 --cli node build/index.js --protocol-era modern --method tools/list
```

也请在 Inspector UI 中 <strong>现代</strong> 协议时代。客户端必须固定使用 `2026-07-28`；SDK 客户端默认使用旧版。

#### Python

在包含 `server.py`的目录中，启动固定版本的 Inspector：

```sh
npx @modelcontextprotocol/inspector@2.18.0 mcp run server.py
```

如果你使用的工具或 IDE 允许配置运行脚本时使用的命令和参数， 
请确保将 `python` 设置在 `Command` 字段中，并将 `server.py` 设置为 `Arguments`。这样可以确保脚本正确运行。

#### .NET

在项目目录中运行：

```sh
npx @modelcontextprotocol/inspector@2.18.0 dotnet run
```

#### Java

确保计算器服务器正在运行，然后启动 Inspector：

```cmd
npx @modelcontextprotocol/inspector@2.18.0
```

在 Inspector 网页界面中：

1. 将传输类型选择为“Streamable HTTP”
2. 将 URL 设置为： `http://127.0.0.1:8080/mcp`
3. 单击“Connect”

下面较旧的 Inspector 0.10.2 截图展示了一个工具结果。它
展示的是已弃用的 HTTP+SSE 传输方式，并非上文当前的 Java 配置。

![Inspector 0.10.2 展示了通过旧版 HTTP+SSE 得到的除法结果。](../../../../translated_images/zh-CN/tool.163d33e3ee307e20.webp)

接下来，与服务器进行交互。

接下来的两张截图展示的是 Inspector 0.8.0 和另一个 stdio 服务器。
它们仅展示连接状态，并非 Java 配置或
当前的 Inspector 布局。

![Inspector 0.8.0 展示了已断开连接的 stdio 服务器和 Connect 按钮。](../../../../translated_images/zh-CN/connect.141db0b2bd05f096.webp)

1. 连接到服务器。下面的旧截图展示了绿色的
   <strong>已连接</strong> 指示标记。

   ![Inspector 0.8.0 展示了已连接的 stdio 服务器和绿色的“已连接”指示标记。](../../../../translated_images/zh-CN/connected.73d1e042c24075d3.webp)

1. 选择 <strong>工具</strong>, 列表中的工具，选择 `add`，然后填写参数值。

   下面较旧的 stdio 截图展示了一个 `add` 结果：

   ![Inspector 0.8.0 展示了输入 7 和 9 进行加法运算，结果为 16。](../../../../translated_images/zh-CN/ran-tool.a5a6ee878c1369ec.webp)

恭喜你，已经成功创建并运行了第一个服务器！!

#### Rust

要通过 MCP Inspector CLI 运行 Rust 服务器，请使用以下命令：

```sh
npx @modelcontextprotocol/inspector@2.18.0 --cli cargo run --protocol-era modern --method tools/call --tool-name add --tool-arg a=1 b=2
```

### 官方 SDK

MCP 为多种语言提供官方 SDK：

- [C# SDK](https://github.com/modelcontextprotocol/csharp-sdk) - 与 Microsoft 合作维护
- [Java SDK](https://github.com/modelcontextprotocol/java-sdk) - 与 Spring AI 合作维护
- [TypeScript SDK](https://github.com/modelcontextprotocol/typescript-sdk) - 官方 TypeScript 实现
- [Python SDK](https://github.com/modelcontextprotocol/python-sdk) - 官方 Python 实现
- [Kotlin SDK](https://github.com/modelcontextprotocol/kotlin-sdk) - 官方 Kotlin 实现
- [Swift SDK](https://github.com/modelcontextprotocol/swift-sdk) - 与 Loopwork AI 合作维护
- [Rust SDK](https://github.com/modelcontextprotocol/rust-sdk) - 官方 Rust 实现

## 要点总结

- 借助特定语言的 SDK，设置 MCP 开发环境十分简单
- 构建 MCP 服务器需要创建工具，并使用清晰的架构注册工具
- 测试和调试对于构建可靠的 MCP 实现至关重要

## 检查你是否理解

客户端调用服务器工具时会发生什么？服务器会运行工具
处理程序，并将结果返回给客户端。安全的处理程序必须验证
输入。

## 示例

- [Java 计算器](../samples/java/calculator/README.md)
- [.NET 计算器](../../../../03-GettingStarted/samples/csharp)
- [JavaScript 计算器](../samples/javascript/README.md)
- [TypeScript 计算器](../samples/typescript/README.md)
- [Python 计算器](../../../../03-GettingStarted/samples/python)
- [Rust 计算器](../../../../03-GettingStarted/samples/rust)

## 作业

创建一个简单的 MCP 服务器，并添加一个你选择的工具：

1. 使用你首选的语言实现该工具 (.NET、Java、Python、TypeScript 或 Rust).
2. 定义输入参数和返回值。
3. 运行 Inspector 工具，确保服务器按预期工作。
4. 使用不同的输入测试实现。

## 解决方案

[解决方案](./solution/README.md)

## 其他资源

- [在 Azure 上使用 Model Context Protocol 构建智能体](https://learn.microsoft.com/azure/developer/ai/intro-agents-mcp)

## 接下来

下一步： [开始使用 MCP 客户端](../02-client/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免责声明**：
本文件由 AI 翻译服务 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻译完成。尽管我们力求准确，但请注意，自动翻译可能包含错误或不准确之处。原始语言版文件应视为权威来源。对于重要信息，建议使用专业人工翻译。我们对因使用本翻译而产生的任何误解或误释不承担责任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->