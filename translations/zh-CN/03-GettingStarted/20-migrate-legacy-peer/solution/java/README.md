# Java 中的旧版对等端练习

> 本课程针对 [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

这是本课程旧版对等端/现代版对等端练习的 Java 版本。你
连接官方的
[MCP Java SDK 2.2.0](https://github.com/modelcontextprotocol/java-sdk/releases/tag/v2.2.0)
到与 [Python 解决方案](../python/README.md) 相同的冻结对等端，
然后通过线路数据证明运行的是哪个协议修订版。仅涵盖核心功能
Java 没有扩展练习。

Java SDK 2.2.0 不会自动回退。它的现代客户端
(`io.modelcontextprotocol.modern.client`) 只使用 2026-07-28，绝不会
发送 `initialize`。它的旧版客户端 (`io.modelcontextprotocol.client`)
使用 2025 修订版，并且始终以 `initialize`开头。两者都不会
切换到另一个版本。因此，此解决方案将降级设为明确的
选择加入选项，测试则表明，要求使用 2026-07-28 的客户端
遇到旧版对等端时会明确报错，而不会悄悄使用 2025-11-25。

请先阅读 [课程](../../README.md) 和
[Java 迁移卡片](../../cards/java.md) 。它们解释了本
测试套件检查的规则。

## 先决条件

- Temurin JDK 25 (已使用 25.0.5.1+2 检查) 以及 Maven 3.9.x (已使用
  3.9.11).
- Python 3.10 或更高版本，安装在你的 `PATH` 上，名为 `python`。对等端只使用
  Python 标准库，所以无需为它们安装任何东西。如果你的
  解释器名称不同，请设置 `PYTHON` 环境变量，例如
  这样 `$env:PYTHON = "python3"`.

项目固定使用 `io.modelcontextprotocol.sdk:mcp` 2.2.0, `slf4j-simple`
2.0.20 记录日志，JUnit 6.1.3。

## 运行测试

在此文件夹中运行：

```powershell
mvn -B -ntp verify
```

预期会看到 `Tests run: 19, Failures: 0, Errors: 0, Skipped: 0` 和
`BUILD SUCCESS` ，整个过程约需 20 秒。每个测试都会启动自己的对等端进程
并在测试结束时将其停止。若要运行单个类，请添加
`-Dtest=SilentDowngradeTest`.

运行过程还会有意打印一些 SDK 日志行。这些都是预期输出：

- `DiscoverResult: missing required fields during deserialization;
  substituting defaults`：旧版对等端通过以下内容响应探测： `{}`.
- `Ignoring a malformed message from the server` 以及
  `Error processing inbound message for line: <html>502 Bad Gateway</html>`:
  垃圾对等端，先后由现代传输和旧版传输检测到。
- `Tool call result validation failed`：旧版客户端拒绝
  `--bad-output`.
- `MCP server process failed with code 1`：Windows 在旧版客户端停止对等端时
  会报告此退出代码

## 测试套件的工作原理

测试套件不包含 MCP 服务器。测试会启动 Python 对等端
，其来源是 `../python` 中的 `python -u <peer>.py`:

<!-- markdownlint-disable MD013 -->
| 对等端 | 说明 |
| --- | --- |
| `auth_error_peer.py` | 严格的 2026-07-28 stdio 服务器。 `get_forecast` 需要 `WEATHER_TOKEN=let-me-in`，否则会返回 `-32010`。它使用 `initialize` 进行响应 `-32022`。提供令牌时，它就是现代对等端。 |
| `legacy_peer.py` | 冻结的 2025-11-25 stdio 服务器。 `--discover-error` 会选择响应方式 `server/discover`: `-32601`, `-32602`, `-32000`, `{}`，或者保持静默。 |
| `broken_peer.py` | 一个已停止运行且保持静默或输出垃圾内容的对等端。 |
| `http_peer.py` | 冻结的 2025-11-25 Streamable HTTP 服务器，响应 `server/discover` 状态码 400、401 或 403。 |
<!-- markdownlint-enable MD013 -->

中的类 `src/main/java/com/microsoft/mcp/sample/migration` 负责完成
实验的工作：

- `Negotiator` 是连接策略。它通过现代客户端进行探测，并根据响应判断协议时代。只有当 `server/discover`
  为 true 时，它才会
  回退到旧版客户端。 `Options.allowLegacy()` 为 true。
  `Options.strict()` 绝不会回退。
- `RecordingTransport` 和 `RecordingLegacyTransport` 包装 SDK 自带的
  传输，并在一个 `WireTrace`.
- `RevisionProof.prove()` 中记录每条 JSON-RPC 消息；它仅根据跟踪记录
  `requireModern()` 会抛出异常 `SilentDowngrade` 除非跟踪记录显示
  成功的 `server/discover` ，且此后每个请求都携带 `2026-07-28`
  。 `_meta`。可将其用作 CI 防护。
- `Exercise.tryTool()` 和 `tryResources()` 在对等端未公布某项功能或未列出某个工具时，会返回 `Outcome`:
  `unsupported` ；
  (不会发送任何内容), `failed` 。当请求已发出但失败时，或者 `ok`.
- `NegotiationException` 则针对策略的每种结果分别提供一个子类：
  `DowngradeRefused`, `NoMutualVersion`, `ModernPeer`, `PermissionDenied`,
  `PeerUnavailable`，以及 `SilentDowngrade`。测试会断言异常类型，而不只是断言
  发生了失败。

### 线路数据的记录方式

两个 SDK 客户端都接受一个由你构建并传入的传输。现代客户端
`McpClientTransport` 只有一个方法， `exchange()`因此 `RecordingTransport`
会在将请求交给实际传输之前记录每个请求，并且
会记录每条返回的消息。 `RecordingLegacyTransport` 对旧版
客户端的 `sendMessage()` 和 `connect()` 方法也采用相同的做法。

客户端发送的每条消息都会经过包装器，因此已发送
方法的列表是完整的。当测试断言客户端恰好发送了
`server/discover`, `tools/list`和 `tools/call`时，就证明没有发出
`initialize` 。对等端无需配合。

## 每项测试的验证内容

测试名称以 `Class.method`的形式显示。每个类都对应于 Python 类
中的 [`test_migration.py`](../../../../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/test_migration.py) ，其名称以
`Tests` 而非 `Test`结尾。例如， `StdioCompatibilityTest` 对应于
`StdioCompatibilityTests`.

<!-- markdownlint-disable MD013 -->
| 测试 | 验证内容 | 规则 |
| --- | --- | --- |
| `StdioCompatibilityTest.discoverSuccessRunsModern` | 面对现代对等端时，严格客户端会协商 `2026-07-28`。客户端恰好发送 `server/discover`, `tools/list`, `tools/call`，因此没有 `initialize`. `structuredContent` 符合 `outputSchema`，并且 `requireModern()` 通过。 | 双时代客户端 "**SHOULD** 在发送任何其他请求之前，先使用 `server/discover` 进行探测" ([stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)) |
| `StdioCompatibilityTest.unsupportedVersionErrorRetriesWithoutFallback` | 一个 `-32022` 列出 `2026-07-28` 的客户端会使 SDK 重试 `server/discover` 一次。结果是现代版本，不会回退，即使允许使用旧版也是如此。使用存根传输。 | "客户端 **SHOULD** 从 `supported` 列表中选择双方支持的版本，并重试该请求" ([版本控制](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#protocol-version-negotiation)) |
| `StdioCompatibilityTest.noMutualVersionNeverFallsBack` | 一个 `-32022` 只列出 `2099-01-01` 的客户端会抛出异常 `NoMutualVersion`，即使允许使用旧版也是如此。使用存根。 | 版本控制："或者，如果不存在兼容版本，就向用户显示错误"；stdio："不得 <strong>回退</strong> 到 `initialize`" |
| `StdioCompatibilityTest.otherModernErrorsNeverFallBack` | `-32020` ，并且 `-32021` 会抛出异常 `ModernPeer`。使用存根。 | "一个可识别的现代 JSON-RPC 错误……可确认这是现代服务器" ([版本控制](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#backward-compatibility-with-initialization-based-versions)) |
| `StdioCompatibilityTest.unrecognizedLegacyRepliesFallBackWhenAllowed` | `-32601`, `-32602`, `-32000`，且 `{}` 都回退到 `initialize` ，前提是允许使用旧版。跟踪记录为 `2025-11-25` 。 `server/discover`, `initialize`, `notifications/initialized`, `tools/list`，而 `requireModern()` 会将其判定为不符合要求 `legacy`. | "回退 **MUST NOT** 依据某个特定错误代码来决定" (stdio) |
| `StdioCompatibilityTest.silentPeerTimesOutThenFallsBackWhenAllowed` | 在 1 秒探测超时时间内未收到响应时，如果允许回退，就会执行回退。严格客户端会抛出异常 `DowngradeRefused` ("服务器发现/在 1 秒内没有响应") 。 | "在合理的超时时间内没有响应：该服务器是旧版服务器" (stdio) |
| `StdioCompatibilityTest.deadPeerFailsWithinTheBound` | 遇到静默或输出垃圾内容的对等端时，会在 7 秒内抛出异常 `PeerUnavailable` ，即使已经回退也一样。跟踪记录仍然是 `unproven`. | 实践建议：为每次等待设置上限 |
| `SilentDowngradeTest.clientRequiringModernFailsLoudlyOnOldPeer` | 严格客户端面对 `legacy_peer` (`-32601` 和 `-32000`) 时会抛出异常 `DowngradeRefused` ，错误消息为"服务器/发现失败，错误码为 -32601 (方法未找到)。对等端可能是 2025-11-25 服务器，但此客户端要求使用 2026-07-28，且不会回退到 initialize。"只有 `server/discover` 发出。 | 现代客户端面对旧版服务器："在 stdio 上，客户端 **SHOULD** 先发送 `server/discover` 以确定性地失败；随后客户端会向用户显示可操作的错误" ([版本控制](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#compatibility-matrix)) |
| `SilentDowngradeTest.sdkPinnedModeSkipsTheProbeSoTheTraceGuardCatchesIt` | 未进行探测的纯现代客户端会发送 `tools/call` 到 `legacy_peer`。对等端按照 2025 规则处理该请求，SDK 则无错误地返回预测结果。只有 `requireModern()` 会指出："跟踪记录显示未获证明：请求已得到响应，但握手或发现均未成功"。 | "进行探测仍然 **RECOMMENDED**: 有些旧版服务器……会按旧版语义处理时代不明确的方法 (例如 `tools/call`) " (stdio) |
| `SilentDowngradeTest.legacyClientIsADeliberateChoice` | SDK 的旧版客户端会发送 `initialize` 和 `notifications/initialized` ，并收到 `2025-11-25`。只有选择该软件包，才会使用 2025 版本。 `requireModern()` 仍会将跟踪记录判定为未获证明 `legacy`. | 实践建议：让降级成为明确的选择 |
| `SilentDowngradeTest.traceGuardRejectsMixedEras` | 同时包含 `server/discover` 和 `initialize` 且两者均成功的跟踪记录证明 `conflict`，并且 `requireModern()` 会拒绝该记录。 | 实践建议：使用实验室的跟踪记录检查器 |
| `PermissionTest.permissionErrorOnTheProbeNeverFallsBack` | `-32010` 在探测过程中 (`--guard-discover`) 会抛出异常 `PermissionDenied`，即使允许使用旧版也是如此。 | 这是实验室对规范字面要求的有意偏离；请参阅 [决定何时回退](../../README.md#decide-when-to-fall-back) |
| `PermissionTest.permissionErrorOnACallFailsWithoutDowngrading` | 未提供令牌时，协议时代仍为现代，且 `get_forecast` 为 `failed` ，错误消息为"JSON-RPC 错误 -32010：权限被拒绝：请设置 WEATHER_TOKEN". `requireModern()` 仍然通过。 | 实践建议：修正凭据，绝不降级 |
| `PermissionTest.http401And403NeverTriggerDowngrade` | 探测时遇到 HTTP 401 和 403 会抛出异常 `PermissionDenied`，且只有 `server/discover` 发出。SDK 的 `McpHttpStatusException` 会保留 `WWW-Authenticate` 质询 (`resource_metadata=` 或 `insufficient_scope`). | 实践建议：401 和 403 来自 [授权](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)，而非版本控制 |
| `PermissionTest.httpEmpty400FallsBackOnlyWhenAllowed` | 空响应正文的 400 会使严格客户端抛出异常 `DowngradeRefused`。允许使用旧版时，旧版 HTTP 客户端会在同一 URL 上回退，并且 `get_forecast` 即使完全没有凭据也能正常工作。这就是回退需要选择启用的原因。 | “在 `400 Bad Request`上，客户端 <strong>应</strong> 先检查响应正文再回退”；“如果正文为空或不是可识别的现代 JSON-RPC 错误，则回退到 `initialize`" ([可流式传输的 HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#backward-compatibility)) |
| `OutputSchemaTest.structuredContentMatchesTheOutputSchema` | 有效 `structuredContent` 在 `ok` 两个时代都有效。 | “服务器 <strong>必须</strong> 提供符合此架构的结构化结果” ([工具](https://modelcontextprotocol.io/specification/2026-07-28/server/tools#output-schema)) |
| `OutputSchemaTest.structuredContentThatBreaksTheSchemaIsRejected` | 使用 `--bad-output`时，现代客户端会不经检查地返回错误内容，因此 `Exercise` 会验证该内容并报告 `failed` (“结构化内容无效：...”)。旧版客户端会自行拒绝该内容 (“工具调用结果验证失败”)。错误内容确实已通过网络传输，因此工具确实运行了。 | “客户端 <strong>应</strong> 根据此架构验证结构化结果” (工具) |
| `UnsupportedFeatureTest.unsupportedFeatureIsReportedNotFailed` | 在两个时代中， `resources` 和 `get_alerts` 工具都 `unsupported`。连接后，发送的唯一请求是 `tools/list`；既不会发送 `resources/list` ，也不会发送 `tools/call` 。 | 实践建议：不支持和失败需要不同的修复方法；请参阅 [不支持不等于失败](../../README.md#unsupported-isnt-failed) |
| `TraceTest.committedTracesProveOldAndNew` | 对于 `../python/traces`: `before` 中的记录，Java 跟踪保护措施与 Python 版本一致 `legacy` 位于 `2025-11-25`, `after` 通过 `requireModern()` ，且没有 `initialize`，而 `fallback` 位于 `legacy` 一个探测回复之后 `-32601` 。 | 实践建议：针对同一份记录检查每种语言 |
<!-- markdownlint-enable MD013 -->

## 观察到的 SDK 行为

这些结果来自 2026-12-05 的测试运行，使用 Java SDK 2.2.0、JDK
25.0.5.1+2、Maven 3.9.11，以及 Windows 上的 Python 3.13.14。

- **不会自动回退.** 现代客户端从不发送 `initialize`，而且
  你无法更改它的版本列表： `protocolVersions()` 构建器方法
  是包私有的 (`McpClient.java` L165)，且列表默认值为
  `[2026-07-28]` (L91)。旧版客户端始终会发送 `initialize`。要
  同时支持两个时代，代码需要选择客户端，正如 `Negotiator` 所做的那样。
- **不会自动探测.** 现代客户端仅在 `server/discover` 时才会调用
  由你调用 `discover()`。如果不调用它，对旧版对等端的调用可能会成功
  而不发出提示，正如 `sdkPinnedModeSkipsTheProbeSoTheTraceGuardCatchesIt` 所示。
- **缺少 `resultType` 会被视为 `complete`.** 2025 年的回复中没有
  `resultType`，而现代客户端会接受它。
  [第 18 课 Java README](../../../18-multi-round-trip/solution/java/README.md#what-the-java-sdk-does-and-doesnt-do-here)
  描述了同样的差异。
- **一个 `{}` 回复会被解码为 `DiscoverResult`.** SDK 会填入默认值
  并记录警告。 `Negotiator` 会检查原始回复中的
  `supportedVersions`，因此 `{}` 会被视为旧版。
- **现代客户端不会检查 `outputSchema`.** `Exercise` 会使用 SDK 自带的
  `structuredContent` 进行验证 `JsonSchemaValidator`
  (`McpJsonDefaults.getSchemaValidator()`).
- **旧版客户端会检查 `outputSchema`** 启用
  `enableCallToolSchemaCaching(true)`后。然后它会抛出
  `IllegalArgumentException` (“工具调用结果验证失败”)。启用
  缓存时，它还会在 `tools/list` 内发送 `initialize()`，这就是为什么
  回退跟踪记录最终会以 `tools/list`.
- **`-32022` 会重试一次** 并使用客户端版本列表中第一个
  包含该错误的 `supported` 版本。否则客户端会抛出异常
  `McpException`. `-32021` 会以 `McpMissingClientCapabilityException`,
  的子类形式到达 `McpException`.
- **HTTP 错误会保留其详细信息.** `McpHttpStatusException` 具有
  `statusCode()`, `headers()`，以及 `body()`，因此你可以读取
  `WWW-Authenticate` 质询并启动身份验证流程。
- **现代 stdio 传输会丢弃非 JSON-RPC 格式的行**, 因此
  看起来像是一个沉默的对等端：探测以
  `McpTimeoutException`.
- **stdio 回退会重新启动对等端.** 两个客户端不共享
  传输，因此旧版客户端会启动一个全新的进程。对于 HTTP，它会
  重用 URL。

## 预期不支持的功能

这些是 Java SDK 2.2.0 不提供的功能。测试将它们视为
预期情况，而不是失败：

- **自动双时代模式.** Python 的 `mode="auto"` 和 TypeScript 的
  `versionNegotiation: { mode: 'auto' }` 在 Java 中没有对应项；
  证据见 [观察到的 SDK 行为](#observed-sdk-behavior)。因此，
  Python 的 `test_sdk_auto_mode_downgrades_on_a_bare_401` 在 Java 中没有
  对应项：没有可自动降级的模式。
- **在现代客户端上选择协议版本.**
- **在现代客户端上验证输出架构.** `Exercise` 会执行此验证。
- **拒绝缺少 `resultType`.** 解码后的结果无法表明
  该字段是否缺失，因此跟踪保护措施是唯一的检查方式。
- **扩展，包括 Tasks.** 请参阅
  [卡片](../../cards/java.md#tier-and-extensions).

## 官方 SDK，而非 LangChain4j

此测试套件使用 `io.modelcontextprotocol.sdk:mcp`，即运行于
的官方 Java SDK [SDK 列表](https://modelcontextprotocol.io/docs/sdk)。LangChain4j 并非
官方 MCP SDK，而且 LangChain4j 示例并不能证明符合 2026-07-28 的规范
。Spring AI 2.1.0 基于官方 SDK 构建，但除非设置
，否则仍使用旧版协议 `protocol: MODERN`；请参阅
[卡片](../../cards/java.md#choose-the-library).

## 未经验证

- **示例 CI.** 此文件夹已登记在 `.github/samples.json`中，并且
  `python .github/scripts/samples_ci.py --run` 已在本地通过 (19 项测试).
  目前尚未在 GitHub Actions 中运行。Maven 作业需要在
  运行器上安装 Python，才能启动对等端。
- **macOS 和 Linux.** 只在 Windows 上运行过。对等端和超时设置
  不依赖操作系统，但日志行可能会有所不同。
- **Spring AI `protocol: MODERN`.** 此测试套件直接使用 SDK。
- **`-32022`, `-32020`以及 `-32021` 来自真实对等端的.** 没有冻结的对等端会发送
  这些内容，因此这些测试使用了存根传输。
- **HTTP 5xx、405、3xx 和 HTTP 超时.** `Negotiator` 会将它们视为一次
  故障 (`PeerUnavailable`)，但没有冻结的对等端会发送这些内容，因此没有测试
  覆盖这些情况。
- **跟踪记录中的垃圾行.** 现代 stdio 传输会将其丢弃
  ，因此 `RecordingTransport` 无法看到它，跟踪记录也就无法显示它。
- **`modern_peer.py`.** 需要 Python SDK。此测试套件使用
  标准库 `auth_error_peer.py` 作为现代对等端，并使用令牌，因此
  无需为 Python 安装任何内容。
- **Python 的其他检查.** `RegistrationTests` 会检查 Python 服务器的
  `x-mcp-header` 注册情况，并且
  `test_fresh_captures_match_the_committed_traces` 会使用 Python SDK 重新录制记录
  。此测试套件仅测试客户端，不包含这两项。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免责声明**：
本文件由 AI 翻译服务 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻译完成。尽管我们力求准确，但请注意，自动翻译可能包含错误或不准确之处。原始语言版文件应视为权威来源。对于重要信息，建议使用专业人工翻译。我们对因使用本翻译而产生的任何误解或误释不承担责任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->