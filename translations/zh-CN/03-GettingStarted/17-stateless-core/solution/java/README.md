# 使用 Java 的无状态核心

> 本课程面向 [MCP 规范 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

了解发现、每个请求的元数据、显式句柄以及跨副本
授权，并使用官方 MCP Java SDK。请阅读
[课程和仅限本地的身份警告](../../README.md) 再运行 HTTP
模式。

此移植版仅使用 SDK 的现代 API， `io.modelcontextprotocol.modern`。它
不使用旧版 `io.modelcontextprotocol.server` 和
`io.modelcontextprotocol.client` 包，也不使用 Spring。它的行为与 Python、
TypeScript 和 C 语言# 实现相同，并通过相同的语言无关测试。

## 先决条件和设置

使用 Eclipse Temurin JDK 25.0.5.1+2、Apache Maven 3.9.x，以及 Python 3.13.17 来运行
标准库测试运行器。在此目录中：

```powershell
mvn -B -ntp clean verify
```

此命令会编译 `--release 25`，运行三个 JUnit 测试，并构建两个
可运行的 jar： `target\server.jar` 和 `target\client.jar`。编译会将
警告视为错误。

固定版本如下：

- `io.modelcontextprotocol.sdk:mcp` 2.2.0 (`mcp-core` 以及 Jackson 3 JSON
  映射器).
- `tomcat-embed-core` 11.0.29，即运行 SDK 的 servlet 容器
  `HttpServletMcpTransport`.
- `slf4j-simple` 2.0.20，它会将日志写入 stderr，以保持 STDIO 清洁。
- JUnit 6.1.3。

SDK 本身引入 `reactor-core` 3.9.0-RC1，这正是
`mcp-core` 2.2.0 声明的版本。本示例不会覆盖它。

源文件位于 `src\main\java\com\microsoft\mcp\sample\stateless\`:

- `BasketTools.java` 包含两个工具和共享的篮子存储：
  由服务器签发并绑定到调用方的句柄、300 秒过期时间，以及
  100 个篮子的上限。
- `StatelessServer.java` 在 STDIO 上运行一个 SDK `McpServer` ，或者使用 `--http`
  在网关后面运行两个 Tomcat 副本。
- `LocalBoundary.java` 是一个 servlet 过滤器，用于检查 Origin、Host 和
  教学令牌。它通过传输
  上下文将调用方传递给 SDK。
- `Gateway.java` 是一个轮询 HTTP 网关，它会为每个响应添加一个 `X-Replica` 标头
  。
- `StatelessClient.java` 是 SDK 客户端：发现、不支持的版本
  探测、缓存提示，以及可在另一个副本上继续使用的句柄。

## 运行

```powershell
java -jar target\client.jar
```

客户端会启动 `target\server.jar` （通过 STDIO），并打印：

```text
Discovered 2026-07-28: complete
Unsupported version rejected: -32022
Cache hints: ttlMs=0, cacheScope=private
Created on stdio; continued on stdio
Documents: guide
```

客户端固定了修订版本并执行真实的发现，不进行旧版
回退。

对于 HTTP，请保持此服务器运行：

```powershell
java -jar target\server.jar --http
```

它会打印 `{"url":"http://127.0.0.1:8017/mcp"}`。使用 `--port 0` 选择一个
空闲端口。在另一个终端中：

```powershell
java -jar target\client.jar --url http://127.0.0.1:8017/mcp
```

预期输出为 `Created on A; continued on B` (或 `B` 然后 `A`) 和
`Documents: guide`。使用 Ctrl+C 停止服务器。

## 验证

```powershell
mvn -B -ntp clean verify
python -W error ..\..\test_protocol.py -- java -jar target\server.jar
python -W error ..\..\test_transcript.py -- java -jar target\server.jar
$inspector = "@modelcontextprotocol/inspector@2.18.0"
npx --yes $inspector --cli --protocol-era modern --transport stdio `
  --method tools/list java -jar target\server.jar
npx --yes $inspector --cli --protocol-era modern --transport stdio `
  --method tools/call --tool-name create_basket java -jar target\server.jar
```

预期结果：

- **Maven:** `Tests run: 3, Failures: 0, Errors: 0, Skipped: 0`.
- **协议测试:** 五个测试通过。
- **记录回放测试:** 一个测试通过，它会回放
  共享线路记录中的全部九个步骤。
- **检查器:** 按顺序列出两个工具： `create_basket` 然后
  `add_document`.

测试会自行启动和停止服务器。API 来源及证据
限制见 [课程](../../README.md#inspector-and-source-provenance).

## Java SDK 在此处的功能与限制

SDK 负责协议核心。本示例依赖它来完成以下工作：

- `server/discover` 以及每个请求的 `_meta` 封装。没有
  `_meta` 的请求会收到 Invalid Params (`-32602`)。不支持的版本会收到
  `-32022`，其中列出了受支持的版本 `data.supported`.
- 缓存提示。 `ToolsFeature.ofSync` 默认值 `tools/list` 为 `ttlMs=0` 和
  `cacheScope=private`。此仓库按固定顺序返回工具。
- 检查 `Mcp-Method` 和 `Mcp-Name` 标头是否与正文匹配，并在
  `-32020` 不匹配时报告错误。
- 根据每个工具的输入
  和输出架构验证工具参数及结构化结果。
- 通过 `DefaultServerTransportSecurityValidator`.
- 检查 Host 标头。通过 HTTP 时，不使用会话标头。每个请求都会单独处理，因此
  网关可以将其发送到任一副本。

本示例自行实现了一些功能，也有一些部分尚未实现：

- **Origin 验证.** 本课程仅接受 `http` Origin，用于
  `localhost` 或 `127.0.0.1`；空 Origin 和非环回 Origin 会收到 403。
- **调用方身份.** 将 bearer token 映射到调用方的逻辑属于示例代码，且
  只接受文档中说明的两个本地教学令牌。SDK 提供了
  `contextExtractor` 用于将调用方传递给工具的钩子。通过 STDIO 时，
  没有标头，因此调用方为 `local-process`.
- **不支持的版本探测.** SDK 客户端始终发送自身的协议
  版本。客户端手动构建 `1900-01-01` 请求封装，并
  通过 SDK 传输层的 `exchange` 方法发送。
- **副本和网关.** 两个副本在同一个 JVM 中运行，并共享篮子
  存储以及用于密封多轮请求状态的密钥。如果部署为
  独立进程组成的集群，则需要数据库和配置好的共享密钥。此
  网关是示例代码，并非 SDK 的一部分。
- **未涉及.** 多轮请求 (`input_required`),
  `subscriptions/listen`以及资源均受 SDK 支持，但本课程中未使用，
  因此测试不会检查它们。
- **不支持.** Java SDK 2.2.0 不支持 Tasks 扩展
  ([服务器](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/docs/server-modern.md#not-yet-supported),
  [客户端](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/docs/client-modern.md#not-yet-supported)).
  本示例不声称支持该扩展。
- **API 稳定性.** 在 3.0 之前，现代 API 可能会在次要版本中发生变化。
- **临时目录.** Tomcat 会在
  `%TEMP%\mcp-for-beginners-17-java`下创建空的临时目录。运行后可以删除它们。

## 迁移差异

以下是相较于针对 2025-11-25 修订版编写的 Java 服务器所做的更改。
来源：
[Java SDK 2.2.0 发行说明](https://github.com/modelcontextprotocol/java-sdk/releases/tag/v2.2.0),
[变更日志](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/CHANGELOG.md),
[MCP 服务器 (2026-07-28)](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/docs/server-modern.md),
[MCP 客户端 (2026-07-28)](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/docs/client-modern.md),
以及 [规范变更日志](https://modelcontextprotocol.io/specification/2026-07-28/changelog).
有关 2.x 系列内部的 API 更改，请参阅
[MIGRATION-2.0.md](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/MIGRATION-2.0.md).

- **选择 API.** 采用 2025-11-25 时期 API 的服务器会使用旧版
  `io.modelcontextprotocol.server.McpServer`。此服务器使用
  `io.modelcontextprotocol.modern.server.McpServer`。通过
  选择相应的包来选择协议；不会自动切换。
- **握手.** 已 `initialize` 和 `notifications/initialized` 交换会
  取消。现代服务器会拒绝 `initialize` 并返回不支持版本
  错误。客户端可以调用 `server/discover`，也可以直接发送请求。
- **能力和版本.** 这些内容过去是在每个连接上协商一次。现在，
  每个请求都会在 `_meta`
  (`io.modelcontextprotocol/protocolVersion`, `clientCapabilities`中携带它们，以及
  `clientInfo`).
- **会话.** 不再有 `Mcp-Session-Id` 标头，也没有按会话维护的状态。
  服务器不会发送会话标头。状态保存在由服务器签发并
  绑定到调用方的句柄中。
- **HTTP 标头.** 客户端会发送 `Mcp-Method` 和 `Mcp-Name`，而服务器会
  检查它们是否与正文一致。
- **目录.** 在服务器上注册的规范已由
  你实现的存储库取代，例如 `McpSyncToolRepository`，并带有缓存
  提示。
- **服务器向客户端发起的请求.** 采样、引导、根目录和 ping 已
  由 `input_required` 结果取代。根目录、采样和日志记录已
  弃用。

旧版无状态选项 (`McpStatelessSyncServer` 结合
`HttpServletStatelessServerTransport`) 并非 2026-07-28 协议。它仍然
使用 2025-11-25 及更早的修订版。2.2.0 发行说明称，现代
包的存在是“为了将这种‘现代、无状态’协议与
‘旧版、无状态’实现区分开”。如果使用 Spring AI 2.1.0，请明确选择
`MODERN` 模式；旧版默认值并不能让服务器符合 2026-07-28 规范
2026-07-28.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免责声明**：
本文件由 AI 翻译服务 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻译完成。尽管我们力求准确，但请注意，自动翻译可能包含错误或不准确之处。原始语言版文件应视为权威来源。对于重要信息，建议使用专业人工翻译。我们对因使用本翻译而产生的任何误解或误释不承担责任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->