# 基础计算器 MCP 服务

> [!NOTE]
> 本教程面向 [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
> 本教程使用 Spring Boot 4.1.2、Spring AI 2.1.0、MCP Java SDK 2.2.0 和 Java 25 LTS。
> 该 `MODERN` ，可通过 `/mcp`.

此服务通过模型上下文协议提供基本的计算器操作 (MCP) 使用 Spring Boot 和 WebFlux Streamable HTTP 传输。它是一个简单示例，供初学者学习 MCP 实现。

## 你将学到什么

构建本地 HTTP 服务器，并发现或调用其中的计算器工具。

更多信息请参阅 [MCP Server Boot Starter](https://docs.spring.io/spring-ai/reference/api/mcp/mcp-server-boot-starter-docs.html) 参考文档。


## 使用此服务

此服务通过 MCP 协议提供以下工具：

- `add(a, b)`：将两个数字相加
- `subtract(a, b)`：用第一个数字减去第二个数字
- `multiply(a, b)`：将两个数字相乘
- `divide(a, b)`：用第一个数字除以第二个数字 (（检查除数是否为零）)
- `power(base, exponent)`：计算一个数字的幂
- `squareRoot(number)`：计算平方根 (（检查是否为负数）)
- `modulus(a, b)`：计算除法的余数
- `absolute(number)`：计算绝对值
- `help()`：列出可用的计算器操作

## 先决条件

- Java 25 LTS (JDK)，例如 [Eclipse Temurin 25.0.5.1+2](https://github.com/adoptium/temurin25-binaries/releases/tag/jdk-25.0.5.1%2B2)。随附的 Maven 包装器会下载 Maven 3.9.16。
- [Node.js 26.14.0 LTS](https://nodejs.org/) ，用于 `npx`，以测试服务器
  以及 MCP Inspector。

请在此目录中运行以下命令。

## 依赖项

项目需要以下关键依赖项：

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

传输方式在 `src/main/resources/application.properties`:

```properties
spring.ai.mcp.server.protocol=MODERN
```

服务器绑定到 `127.0.0.1`。其 SDK 请求头验证器仅允许回环
Host 和 Origin 值。它不需要会话或初始化
握手：每个请求都携带其版本和功能信息。
此本地示例不会对调用方进行身份验证；请勿将其公开到互联网上。

## 构建项目

使用 Maven 包装器构建项目：

```bash
./mvnw clean verify
```

在 Windows 上使用 `.\mvnw.cmd clean verify`。测试会启动一个随机的本地端口，
使用官方 SDK 客户端发现并调用全部九个工具，并检查
协议层结果类型、缓存策略、版本不匹配和 Origin 拒绝。

## 运行服务器

### 使用 Java

```bash
java -jar target/calculator-server-0.0.1-SNAPSHOT.jar
```

服务器监听 `127.0.0.1:8080`。测试期间请保持服务器运行，
因为 Inspector 会通过 HTTP 连接到它。使用
`curl http://127.0.0.1:8080/health`检查；响应中包含 `"status":"UP"`.

### 使用 MCP Inspector

MCP Inspector 是与 MCP 服务交互的实用工具。要将其用于此计算器服务：

1. **安装并运行 MCP Inspector** 在新的终端窗口中：
   ```bash
   npx @modelcontextprotocol/inspector@2.18.0
   ```

2. **访问 Web 界面** 点击应用显示的 URL (通常 http://localhost:6274)

3. <strong>配置连接</strong>:
   - 将传输类型设为“Streamable HTTP”
   - 将 URL 设为正在运行的服务器的 MCP 端点：
     `http://127.0.0.1:8080/mcp`
   - 点击“Connect”

4. <strong>使用工具</strong>:
   - 点击“List Tools”查看可用的计算器操作
   - 选择一个工具，然后点击“Run Tool”执行操作

这张历史版本的 Inspector 0.10.2 截图展示了一次工具调用。它显示的是
已弃用的 HTTP+SSE 传输方式，而不是上方所述的当前连接设置。

![较早版本的 Inspector 截图，显示除法输入以及成功得到的 0.50 结果。](../../../../../../translated_images/zh-CN/tool.40e180a7b0d0fe20.webp)

### 在 CLI 模式下使用 MCP Inspector

服务器运行后，你也可以从命令行进行测试：

```bash
npx @modelcontextprotocol/inspector@2.18.0 --cli http://127.0.0.1:8080/mcp --transport http --protocol-era modern --connect-timeout 15000 --format json --method tools/call --tool-name add --tool-arg a=5 b=3
```

此 `add` 结果文本为 `5.00 + 3.00 = 8.00`。
Inspector 输出中的其他字段可能会有所不同。

明确传入 `--protocol-era modern` ：否则，Inspector 对临时目标默认使用较旧的协议版本。Inspector 会规范化其 CLI 输出；
原始服务器响应还包含
，此项由 `resultType: "complete"`自动化协议层测试覆盖。
自动化协议层测试。

## 故障排除

如果客户端无法连接，请检查服务器是否正在端口 8080 上运行。
如果你的 npm 注册表中没有固定版本的 Inspector 软件包，请使用
[从源代码构建的说明](../../../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/inspector/README.md#build-the-official-cli)
作为仅使用 CLI 的替代方案。

## 检查你是否理解

使用 Inspector 时，为什么要保持 Java 服务器运行？Inspector 连接到
服务器现有的 HTTP 端点，而不是启动服务器。

## 总结

本地服务器通过 Streamable HTTP 提供计算器工具。

## 接下来

继续阅读 [你的第一个客户端](../../../02-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免责声明**：
本文件由 AI 翻译服务 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻译完成。尽管我们力求准确，但请注意，自动翻译可能包含错误或不准确之处。原始语言版文件应视为权威来源。对于重要信息，建议使用专业人工翻译。我们对因使用本翻译而产生的任何误解或误释不承担责任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->