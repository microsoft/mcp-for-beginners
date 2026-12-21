# 基础计算器 MCP 服务

> [!NOTE]
> 本课程面向 [MCP 规范 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
> 使用 Java 25 LTS (Temurin 25.0.5.1+2)、Maven 3.9.16、Spring Boot 4.1.2、
> Spring AI 2.1.0、MCP Java SDK 2.2.0 和 LangChain4j 1.24.1。
> 该 `MODERN` 传输通过以下地址处理独立的 POST 请求： `/mcp`.

此服务使用模型上下文协议提供基本计算器操作 (MCP) 并通过 Spring Boot 使用 WebFlux Streamable HTTP 传输。它是一个简单示例，适合初学者了解 MCP 实现。

如需了解更多信息，请参阅 [MCP Server Boot Starter](https://docs.spring.io/spring-ai/reference/api/mcp/mcp-server-boot-starter-docs.html) 参考文档。

## 你将学到什么

构建本地计算器服务器、发现其工具，并区分
离线协议测试与由模型驱动的客户端。

## 先决条件

请先阅读 [第一个服务器课程](../../../01-first-server/README.md) 并
安装 Java 25。需要时，随附的 Maven 包装器会下载 Maven。
Inspector 需要 Node.js 26.14.0；可选的模型客户端还需要一个
Microsoft Foundry 部署和凭据。

## 概述

此服务展示了：
- 支持 Streamable HTTP 传输 (`/mcp` 端点)
- 使用 Spring AI 的 `@Tool` 注解自动注册工具
- 基本计算器功能：
  - 加法、减法、乘法、除法
  - 幂运算和平方根
  - 取模 (余数) 和绝对值
  - 用于说明操作的帮助函数

## 使用此服务

此服务通过 MCP 协议公开以下 API 端点：

- `add(a, b)`：将两个数相加
- `subtract(a, b)`：用第一个数减去第二个数
- `multiply(a, b)`：将两个数相乘
- `divide(a, b)`：用第一个数除以第二个数 (，并检查除数是否为零)
- `power(base, exponent)`：计算一个数的幂
- `squareRoot(number)`：计算平方根 (，并检查是否为负数)
- `modulus(a, b)`：计算除法的余数
- `absolute(number)`：计算绝对值
- `help()`：获取可用操作的信息

## 测试客户端

项目中包含一个简单的测试客户端，位于 `com.microsoft.mcp.sample.client` 包中。 `SDKClient` 类展示了计算器服务提供的操作。

## 使用 LangChain4j 客户端

项目在
`com.microsoft.mcp.sample.client.LangChain4jClient` 中包含一个 LangChain4j 示例客户端，演示如何
将计算器服务与 Microsoft Foundry 模型集成。

### 先决条件

1. 创建 Microsoft Foundry 资源，并部署一个处于活动状态的模型，例如
   `gpt-5.1`.
2. 设置模型端点、API 密钥和部署名称：

   ```bash
   export AZURE_OPENAI_ENDPOINT="https://<resource-name>.openai.azure.com"
   export AZURE_OPENAI_API_KEY="<api-key>"
   export AZURE_OPENAI_DEPLOYMENT="gpt-5.1"
   ```

   在 PowerShell 中使用：

   ```powershell
   $env:AZURE_OPENAI_ENDPOINT = "https://<resource-name>.openai.azure.com"
   $env:AZURE_OPENAI_API_KEY = "<api-key>"
   $env:AZURE_OPENAI_DEPLOYMENT = "gpt-5.1"
   ```

3. 选择部署之前，请查看
   [Microsoft Foundry 模型退役计划](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule)
   。
4. 确保计算器服务器正在以下地址运行： `localhost:8080`.

### 运行 LangChain4j 客户端

此示例演示：
- 通过 Streamable HTTP 传输连接到计算器 MCP 服务器 (`http://localhost:8080/mcp`)
- 使用 LangChain4j 创建可调用计算器操作的聊天机器人
- 与已部署的 Microsoft Foundry 模型集成

客户端会发送以下示例查询来演示功能：
1. 计算两个数的和
2. 计算一个数的平方根
3. 获取有关可用计算器操作的帮助信息

服务器运行后，在此项目目录中打开第二个终端，然后
运行客户端。客户端位于测试源代码中，因此需要测试
类路径：

```bash
./mvnw test-compile org.codehaus.mojo:exec-maven-plugin:3.6.2:java \
  -Dexec.classpathScope=test \
  -Dexec.mainClass=com.microsoft.mcp.sample.client.LangChain4jClient
```

在 PowerShell 中使用：

```powershell
.\mvnw.cmd test-compile org.codehaus.mojo:exec-maven-plugin:3.6.2:java `
  '-Dexec.classpathScope=test' `
  '-Dexec.mainClass=com.microsoft.mcp.sample.client.LangChain4jClient'
```

查看控制台输出，了解模型如何使用计算器工具。
响应取决于已部署的模型。客户端会记录请求和
响应，因此请勿分享包含敏感信息的日志。

### Microsoft Foundry 模型配置

LangChain4j 客户端使用 Microsoft Foundry 提供的
兼容 Azure OpenAI v1 的端点：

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

`AZURE_OPENAI_DEPLOYMENT` 必须与分配给模型的名称一致；该名称可能与基础模型名称
不同。

## 依赖项

项目需要以下关键依赖项：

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

服务器在 `src/main/resources/application.properties`:

```properties
spring.ai.mcp.server.protocol=MODERN
```

## 构建项目

使用 Maven 构建项目：
```bash
./mvnw clean verify
```

在 Windows 上运行 `.\mvnw.cmd clean verify`。测试会启动一个随机的环回
端口，并使用 MCP Java SDK 2.2.0 和 LangChain4j 1.24.1 来发现并调用
每个计算器工具。
无需云凭据。实时 Microsoft Foundry 调用是独立的、需要凭据的
步骤。

服务器绑定到 `127.0.0.1` ，并根据环回允许列表验证 Host 和 Origin 标头。每个请求都携带各自的版本和功能。
。

## 运行服务器

### 使用 Java

```bash
java -jar target/calculator-server-0.0.1-SNAPSHOT.jar
```

### 使用 MCP Inspector

MCP Inspector 是一个便于与 MCP 服务交互的工具。要将其用于此计算器服务：

1. **安装并运行 MCP Inspector** ：在新的终端窗口中执行
   ```bash
   npx @modelcontextprotocol/inspector@2.18.0
   ```

2. **打开 Web UI** ：点击应用显示的 URL (通常为 http://localhost:6274)

3. <strong>配置连接</strong>:
   - 将传输类型设为“Streamable HTTP”
   - 将 URL 设为正在运行的服务器的 MCP 端点： `http://127.0.0.1:8080/mcp`
   - 点击“Connect”

4. <strong>使用工具</strong>:
   - 点击“List Tools”查看可用的计算器操作
   - 选择一个工具，然后点击“Run Tool”执行操作

以下历史版本 Inspector v0.10.2 的截图仅展示了 `divide`
结果。其 SSE 传输和 `/sse` URL 并非上述当前配置。

![旧版 Inspector 显示将 1 除以 2，结果成功返回 0.50。](../../../../../../translated_images/zh-CN/tool.c75a0b2380efcf1a.webp)

若要通过 CLI 确定性地检查当前协议，请明确指定协议时代：

```powershell
npx @modelcontextprotocol/inspector@2.18.0 --cli http://127.0.0.1:8080/mcp --transport http --protocol-era modern --connect-timeout 15000 --method tools/call --tool-name add --tool-arg a=5 b=3
```

该工具会返回 `5.00 + 3.00 = 8.00`。否则，临时指定的 Inspector 目标会
默认使用较旧的协议时代。

### 使用 Docker

项目包含用于容器化部署的 Dockerfile：

1. **构建 Docker 镜像**:
   ```bash
   docker build -t calculator-mcp-service .
   ```

2. **运行 Docker 容器**:
   ```bash
   docker run --rm -p 127.0.0.1:8080:8080 -e SERVER_ADDRESS=0.0.0.0 calculator-mcp-service
   ```

这将会：
- 使用 Maven 3.9.16 和 Eclipse Temurin 25 构建多阶段 Docker 镜像
- 创建经过优化的容器镜像
- 在端口 8080 上公开此服务
- 在容器内启动 MCP 计算器服务

容器运行后，你可以通过以下地址访问此服务： `http://localhost:8080` 。
`SERVER_ADDRESS` 允许容器端口转发；已发布的主机端口
仍仅限环回访问。任何非本地部署前，都应检查允许列表和授权设置。
容器执行与 Maven 测试相互独立。

## 故障排除

### 常见模型连接问题

1. <strong>身份验证错误</strong>: 确认 `AZURE_OPENAI_API_KEY` 属于由
   标识的资源 `AZURE_OPENAI_ENDPOINT`.
2. <strong>未找到部署</strong>: 确认 `AZURE_OPENAI_DEPLOYMENT` 与
   Microsoft Foundry 中的部署名称完全一致。
3. <strong>速率限制</strong>: 检查部署配额，并在服务返回的间隔
   之后重试。
4. <strong>计算器连接被拒绝</strong>: 确认服务器正在端口
   8080. LangChain4j 客户端使用 `localhost`，而服务器侦听
   IPv4 环回地址 (`127.0.0.1`)。如果 `localhost` 在你的计算机上解析为 IPv6，
   请在启动 Maven 客户端之前将 Java 配置为优先使用 IPv4：

   ```powershell
   $env:MAVEN_OPTS = "$env:MAVEN_OPTS -Djava.net.preferIPv4Stack=true"
   ```

   在 POSIX shell 中使用
   `export MAVEN_OPTS="${MAVEN_OPTS} -Djava.net.preferIPv4Stack=true"` 代替。

如需更多帮助，请参阅
[LangChain4j 文档](https://github.com/langchain4j/langchain4j) 和
[Microsoft Foundry 文档](https://learn.microsoft.com/azure/ai-foundry/).

## 检查你是否理解

本地测试通过是否需要实时模型部署？不需要。Maven 测试
使用本地测试固件；实时模型调用需要单独的凭据和部署。

## 总结

计算器通过本地 Streamable HTTP 公开算术工具。离线测试会将 MCP 服务
与可选的模型客户端分开测试。

## 后续内容

继续学习 [你的第一个客户端](../../../02-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免责声明**：
本文件由 AI 翻译服务 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻译完成。尽管我们力求准确，但请注意，自动翻译可能包含错误或不准确之处。原始语言版文件应视为权威来源。对于重要信息，建议使用专业人工翻译。我们对因使用本翻译而产生的任何误解或误释不承担责任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->