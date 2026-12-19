# MCP Java 计算器客户端

本课程面向 [MCP 规范 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
使用官方 MCP Java SDK 2.2.0，并通过 Spring AI 2.1.0 进行管理，
运行于 Spring Boot 4.1.2。

## 你将学到

- 发现服务器并列出其工具。
- 使用类型化的 SDK 请求构造器调用每个计算器工具。
- 发送独立的 HTTP 请求，无需会话或启动握手。

## 先决条件

- Java 25 LTS，例如 Temurin 25.0.5.1+2。
- Maven 3.9.16，或随附的 Maven Wrapper。
- 运行中的 [第 1 章计算器服务器](../../../01-first-server/solution/java/README.md)
  运行于 `http://127.0.0.1:8080/mcp` 使用 `spring.ai.mcp.server.protocol=MODERN`.
- 查看 [第一个客户端课程](../../README.md).

## 构建和测试

在此目录中运行：

```powershell
.\mvnw.cmd clean verify
```

在 macOS 或 Linux 上，使用 `./mvnw clean verify`.

## 运行

在另一个终端中保持计算器服务器运行：

```powershell
java -jar target\calculator-client-0.0.1-SNAPSHOT.jar
```

客户端会输出服务发现结果、工具列表，以及加法、
减法、乘法、除法、幂、平方根、取模、
绝对值和帮助信息。例如，加法返回 `5.00 + 3.00 = 8.00`.
小数分隔符取决于你的区域设置。

## 请求的工作方式

`SDKClient.java` 使用官方 SDK 的现代软件包：

```java
var transport = HttpClientMcpTransport.builder("http://127.0.0.1:8080/mcp").build();
```

创建一个同步客户端并发现服务器：

```java
var client = McpClient.sync(this.transport).build();
System.out.println("Server = " + client.discover());
```

调用工具：

```java
CallToolResult resultAdd = client.tool("add").arguments(Map.of("a", 5.0, "b", 3.0)).call();
```

SDK 会提供每个请求的版本和功能元数据，以及
`MCP-Protocol-Version`, `Mcp-Method` 和 `Mcp-Name` HTTP 标头。
服务器返回结果，其中包含 `resultType: "complete"` 以及缓存元数据
用于服务发现和列表查询。

## 故障排除

如果连接被拒绝，请先启动第 1 章中的服务器。如果服务发现
失败，请确保它使用 Spring AI 2.1.0 和 `MODERN`，而不是旧版基于会话的
传输方式。此客户端不会启动嵌入式服务器。

## 检查你是否理解

为什么要单独启动计算器服务器？此客户端连接到它的
Streamable HTTP 端点，而不是启动服务器进程。

## 总结

客户端会发现正在运行的 HTTP 服务器，并调用其计算器工具。

## 下一步

继续学习 [LLM 客户端课程](../../../03-llm-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免责声明**：
本文件由 AI 翻译服务 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻译完成。尽管我们力求准确，但请注意，自动翻译可能包含错误或不准确之处。原始语言版文件应视为权威来源。对于重要信息，建议使用专业人工翻译。我们对因使用本翻译而产生的任何误解或误释不承担责任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->