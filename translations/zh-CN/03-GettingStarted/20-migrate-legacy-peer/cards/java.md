# Java 迁移速查卡

> 本课面向 [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

使用本速查卡，将 Java MCP 对等端从 2025-11-25 修订版迁移到
2026-07-28。本卡仅涵盖核心功能对等性，不包含扩展练习。

## 选择库

- **官方 SDK.** 使用 MCP Java SDK 2.2.0 (`io.modelcontextprotocol.sdk:mcp`).
  2026-07-28 API 位于 `io.modelcontextprotocol.modern.server` (入口
  点 `McpServer`) 和 `io.modelcontextprotocol.modern.client` (入口点
  `McpClient`)。旧版 `io.modelcontextprotocol.server` 和
  `io.modelcontextprotocol.client` 包保持不变，仍使用
  较早的修订版。选择包即选择协议。请参阅
  [2.2.0 发行说明](https://github.com/modelcontextprotocol/java-sdk/releases/tag/v2.2.0)
  和
  [现代服务器指南](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/docs/server-modern.md).
- **Spring AI 2.1.0.** 明确选择现代协议。如果没有该
  设置，服务器或连接将继续使用旧版协议：
  - 服务器： `spring.ai.mcp.server.protocol=MODERN`。请参阅
    [MCP 2026-07-28 (“现代”) 服务器](https://github.com/spring-projects/spring-ai/blob/v2.1.0/spring-ai-docs/src/main/antora/modules/ROOT/pages/api/mcp/mcp-modern-server-boot-starter-docs.adoc).
  - 客户端：在每个 `protocol: MODERN` 上设置
    `spring.ai.mcp.client.streamable-http.connections.<name>` 入口。请参阅
    [MCP 2026-07-28 (“现代”) 连接](https://github.com/spring-projects/spring-ai/blob/v2.1.0/spring-ai-docs/src/main/antora/modules/ROOT/pages/api/mcp/mcp-client-boot-starter-docs.adoc).
- **LangChain4j** 不是官方 MCP SDK。
  [SDK 列表](https://modelcontextprotocol.io/docs/sdk) 列出了
  `modelcontextprotocol/java-sdk` Java 相关 SDK。LangChain4j 示例并不能证明其符合
  2026-07-28 规范。

## 旧版无状态并非 7 月版无状态

SDK 的旧版无状态服务器 (`McpStatelessSyncServer` 与
`HttpServletStatelessServerTransport`) 兼容 2025-11-25 及更早的
修订版。无会话运行并不会使其成为 2026-07-28 服务器。
2.2.0 发行说明将新协议放在独立的包中，“以
区分这种‘现代无状态’协议与‘旧版无状态’
实现”。

## 有哪些变化

- 没有 `initialize` 握手。现代服务器会以不支持的版本错误拒绝请求。客户端调用 `initialize`
  ，或直接发送 `server/discover`请求。
  即可。
- 每个请求都携带协议版本、客户端能力和客户端
  信息，位于 `_meta`中。缺少封装的数据会导致 Invalid Params (`-32602`)错误，而
  不支持的版本会导致 `-32022`.
- 没有 `Mcp-Session-Id` 标头。状态存储在服务器签发的句柄中
  ，且这些句柄与调用方绑定。
- HTTP 客户端会发送 `Mcp-Method` 和 `Mcp-Name`，服务器会将它们
  与请求正文 (`-32020` 进行比对，不匹配时).
- 服务器发起的请求被多轮往返请求取代：
  服务器返回带有 `resultType: "input_required"`的结果。Roots、
  采样和日志记录已
  [弃用](https://modelcontextprotocol.io/specification/2026-07-28/deprecated).
  请参阅
  [更新日志](https://modelcontextprotocol.io/specification/2026-07-28/changelog).

## 级别与扩展

Java 在 [SDK 列表](https://modelcontextprotocol.io/docs/sdk).
中的级别为 Tier 2。 [SDK 级别页面](https://modelcontextprotocol.io/community/sdk-tiers) 指出
Tier 2 SDK“正在积极维护，并致力于实现完整的规范
支持”。任何级别都不保证支持扩展：同一页面指出，
Tasks 等协议扩展“并非任何级别的必备要求”。Java SDK
2.2.0 将 Tasks 列为“尚不支持”，适用于
[服务器](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/docs/server-modern.md#not-yet-supported)
；而在
[客户端](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/docs/client-modern.md#not-yet-supported).
一栏中列出“扩展，包括 Tasks”。不要依据本速查卡声称 Java 支持扩展。

## 运行对等性检查

Java 版
[无状态核心课程](../../17-stateless-core/solution/java/README.md) 运行
与 Python、TypeScript 和 C# 解决方案相同的语言无关测试。
使用 Temurin JDK 25.0.5.1+2、Maven 3.9.x 和 Python 3.13.17。从
`03-GettingStarted\17-stateless-core\solution\java`:

```powershell
mvn -B -ntp clean verify
python -W error ..\..\test_protocol.py -- java -jar target\server.jar
python -W error ..\..\test_transcript.py -- java -jar target\server.jar
```

预期结果：

- **Maven:** `Tests run: 3, Failures: 0, Errors: 0, Skipped: 0`.
- **协议测试:** `Ran 5 tests` 和 `OK`.
- **转录测试:** `Ran 1 test` 以及 `OK`。该测试会重放共享线路转录中的全部九个步骤
  。

这些检查涵盖发现、每个请求的封装与版本错误、固定工具顺序下的
缓存提示，以及跨两个副本与调用方绑定的句柄。它们不涵盖多轮往返请求、
资源或任何扩展。
`subscriptions/listen`运行旧版对等端练习

## 运行

Java 旧版对等端练习 [会将 SDK 2.2.0 的](../solution/java/README.md) 现代和旧版客户端连接到与 Python 解决方案相同的冻结 Python 对等端，并检查线路数据。使用相同的 JDK 和 Maven，以及 Python 3.10 或
更高版本，作为
。从
开始 `python`。
`03-GettingStarted\20-migrate-legacy-peer\solution\java`:

```powershell
mvn -B -ntp verify
```

预期结果 `Tests run: 19, Failures: 0, Errors: 0, Skipped: 0`。这些测试
观察到 SDK 2.2.0 存在以下情况：

- **不会自动回退.** 现代客户端从不发送
  `initialize`，而旧版客户端总是发送。选择包就是
  选择协议时代，因此只有在你选择启用时，解决方案才会回退。
- **现代客户端不会自行探测.** 请先调用 `discover()` 。
  如果不这样做，向 2025-11-25 对等端发送 `tools/call` 请求会成功，且不会报错，
  因为客户端会将缺少的 `resultType` 视为完整状态。只有跟踪
  保护机制才能捕获这一情况。
- **现代客户端不会针对 `structuredContent`** 进行验证。解决方案会使用 SDK 的
  `outputSchema`进行验证。旧版客户端只有在调用
  `JsonSchemaValidator`时才会验证。
  `enableCallToolSchemaCaching(true)`.
- **HTTP 401 和 403 会作为 `McpHttpStatusException`** 响应返回，并包含状态、
  标头和正文，因此质询信息得以保留。 `WWW-Authenticate` 解决方案在收到这些响应后
  绝不会发送 `initialize` 。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免责声明**：
本文件由 AI 翻译服务 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻译完成。尽管我们力求准确，但请注意，自动翻译可能包含错误或不准确之处。原始语言版文件应视为权威来源。对于重要信息，建议使用专业人工翻译。我们对因使用本翻译而产生的任何误解或误释不承担责任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->