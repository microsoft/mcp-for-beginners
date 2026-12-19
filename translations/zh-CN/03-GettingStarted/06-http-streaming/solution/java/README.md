# 通过 HTTP 流式传输 MCP 计算进度

本课程针对 [MCP 规范 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

运行一个通过 HTTP 流式传输计算进度的 Java 服务器和客户端。

## 先决条件

使用 Java 25 LTS (Temurin 25.0.5.1+2)、Maven 3.9.16、Spring Boot 4.1.2，
Spring AI 2.1.0 和 MCP Java SDK 2.2.0。
请先阅读 [Streamable HTTP 课程](../../README.md) 。

## 你将学到

- 通过 Streamable HTTP 将算术运算作为真正的 MCP 工具公开。
- 在计算完成前发送进度通知。
- 使用官方 SDK 接收流式进度和最终结果。
- 对无效操作返回明确的工具错误。

**旧版说明:** 较早的临时 `GET /calculate` SSE 演示已
被替换为 `POST /mcp`。SSE 仍用于对流式 POST 响应进行分帧；它
不是独立的旧版传输方式，也不是可恢复的 GET 连接。

## 设置

在 `calculator-server` 目录中：

```powershell
mvn clean verify
java -jar target\calculator-server-0.0.1-SNAPSHOT.jar
```

服务器绑定到 `127.0.0.1:8080` ，并且仅允许回环 Host 和 Origin
标头。它不需要会话或初始化握手。
此本地示例没有身份验证；请勿将其公开。

在另一个终端中，从 `calculator-client`:

```powershell
mvn clean verify
java -jar target\calculator-client-0.0.1-SNAPSHOT.jar
```

在 macOS 和 Linux 上，在 JAR 路径中使用 `/` 。

## 流式传输的工作原理

`CalculatorController.calculate` 是一个 `@McpTool` 方法。它的
`McpSyncNotifier` 参数会指示 Spring AI 流式传输响应。
`notifier.progress` 会在工具返回
最终 MCP 结果之前发出进度通知。SDK 会处理 HTTP 分帧和请求元数据。

客户端会发现服务器并调用：

```java
static CallToolResult calculate(McpSyncClient client) {
    return client.tool("calculate")
        .arguments(Map.of("a", 7, "b", 5, "op", "mul"))
        .progress(progress -> System.out.println(progress.message()))
        .call();
}
```

你会看到 `Calculating: 7.0 mul 5.0`, `Calculation complete`，以及最终的
工具结果，其中包含 `35.0`。每个结果都带有 `resultType`.

## 操作和错误

该 `calculate` 工具要求提供数值 `a`、数值 `b`以及一个 `op` 字符串：
`add`, `sub`, `mul`，或 `div`。除以零和未知操作会产生
工具错误，而不是成功的 `NaN`.

## 测试

`mvn clean verify` 中的服务器会启动一个随机本地端口，并运行一个
官方 SDK 客户端。它会检查服务发现、工具列表、全部四种操作、
有序的进度事件、错误情况，以及空的资源/和提示列表。
无需凭据或外部服务。

在服务器运行时，从命令行检查工具：

```powershell
npx @modelcontextprotocol/inspector@2.18.0 `
  --cli http://127.0.0.1:8080/mcp --transport http --protocol-era modern `
  --connect-timeout 15000 --method tools/call --tool-name calculate `
  --tool-arg a=7 b=5 op=mul
```

明确指定协议版本可避免 Inspector 对临时
目标使用较旧的默认值。最终工具内容为 `35.0`.

客户端使用 `127.0.0.1:8080` 作为固定端点。如果端口 8080
已被占用，且你有权限管理占用它的服务，请先停止该服务，然后启动服务器。请在各应用所在的终端中按 Ctrl+C 将其停止。
。

## 故障排除

如果客户端无法连接，请确认服务器正在
`127.0.0.1:8080`上运行。如果找不到 Maven 命令，请安装 Maven 3.9.16，并
确认它位于 PATH 中。

## 检查你是否理解

客户端何时会收到进度通知？在请求期间，
且在最终工具结果之前。

## 总结

服务器会在返回工具结果之前流式传输进度通知。

## 接下来

继续学习 [MCP Inspector](../../../13-mcp-inspector/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免责声明**：
本文件由 AI 翻译服务 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻译完成。尽管我们力求准确，但请注意，自动翻译可能包含错误或不准确之处。原始语言版文件应视为权威来源。对于重要信息，建议使用专业人工翻译。我们对因使用本翻译而产生的任何误解或误释不承担责任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->