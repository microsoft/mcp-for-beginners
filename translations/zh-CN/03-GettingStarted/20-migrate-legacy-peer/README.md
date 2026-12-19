# 迁移 11 月版对等端，并验证实际运行的协议

> 本课程针对 [MCP 规范 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

升级 SDK 并不能告诉你连接使用的是哪种协议。一个
为 2026-07-28 构建的客户端仍可能与旧
服务器通过 2025-11-25 版本通信，而且不会报错。在本实验中，你将探测新旧对等端，并且只有在获准的情况下才回退
到 11 月版修订，同时记录线路跟踪
以证明实际运行的是哪个修订版。

可以把它想象成打电话时，你先问：“你会说新的
方言吗？”如果对方会，你们就继续用它交流。如果对方说：“会，但只会
这些版本”，你就选其中一个，并继续使用新方言。如果对方
听不懂或没有回应，你就切换到旧方言，但前提是你
获准这样做。如果对方说：“你无权拨打这个号码”，你
就不能切换方言，而应该去申请许可。

## 学习目标

- 在线路层面比较 2025-11-25 连接与 2026-07-28 连接。
- 使用 `server/discover` 进行探测，并处理规范定义的所有结果。
- 构建一个要求使用 2026-07-28 的客户端，使其在不降级的情况下明确报错。
- 不要让权限错误进入回退逻辑。
- 将不支持的功能与失败的功能区别报告。
- 查找 Python、TypeScript、C#、Java 和 Rust 的迁移差异，并
  逐一对照同一份线路记录进行检查。

## 先决条件

请先完成 [无状态请求和显式句柄](../17-stateless-core/README.md)
。其中介绍了 `server/discover`、每请求 `_meta`，以及本实验会复用的共享
线路记录。

| 语言 | 运行时 | 固定版本的 SDK | 说明 |
| --- | --- | --- | --- |
| Python | Python 3.13.17 | `mcp==2.3.0` | [Python 解决方案](solution/python/README.md) |
| TypeScript | Node.js 26.14.0 | `@modelcontextprotocol/client` 2.4.0 | [TypeScript 解决方案](solution/typescript/README.md) |
| C# | .NET SDK 10.0.404 | `ModelContextProtocol` 2.4.1 | [C# 解决方案](solution/csharp/README.md) |
| Rust | Rust 1.100.1 | `rmcp` 3.12.1 | [Rust 解决方案](solution/rust/README.md) |
| Java | Temurin JDK 25.0.5.1+2、Maven 3.9.11 | `io.modelcontextprotocol.sdk:mcp` 2.2.0 | [Java 解决方案](solution/java/README.md) |

本实验完全离线。所有对等端都是本地进程，无需云资源或
凭据。主要学习路径使用 Python，冻结版本的 Python 对等端
位于 [`solution/python`](../../../../03-GettingStarted/20-migrate-legacy-peer/solution/python) 中，可供所有语言使用。TypeScript、
C#、Rust 和 Java 解决方案使用各自的 SDK 驱动相同的对等端，并
记录各自的跟踪。Java SDK 2.2.0 不支持自动回退，因此 Java
解决方案会将降级作为显式选择。每种语言也都有一张
[迁移卡片](#language-deltas)。Go 仅作为参考说明。

## 两个修订版之间的变化

这份 [2026-07-28 更新日志](https://modelcontextprotocol.io/specification/2026-07-28/changelog)
移除了 `initialize` 握手和会话 (SEP-2575、SEP-2567)。这些
是你在线路上能看到的变化：

| | 2025-11-25 (之前) | 2026-07-28 (之后) |
| --- | --- | --- |
| 连接建立 | `initialize`，然后 `notifications/initialized` | 可选的 `server/discover` 探测 |
| 版本所在位置 | 握手中，每个连接一次 | 每个请求的 `_meta` 中 |
| 服务器身份 | `serverInfo` 位于 `initialize` 结果中 | `io.modelcontextprotocol/serverInfo` 结果中 `_meta` |
| 状态 | 每个连接一个会话 (`Mcp-Session-Id` 基于 HTTP) | 无；每个请求独立处理 ([生命周期](https://modelcontextprotocol.io/specification/2026-07-28/basic/lifecycle)) |
| 结果 | 普通结果对象 | 包含 `resultType`，例如 `"complete"` (SEP-2322)；列表结果还包含 `ttlMs` 和 `cacheScope` (SEP-2549) |
| 版本不匹配 | 服务器在响应中选择一个版本 | `-32022` `UnsupportedProtocolVersionError` 与 `data.supported` ([版本控制](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning)) |

在 Python 中，服务器端的改动很小。 `MCPServer` 替换 `FastMCP`，同一
进程仍接受旧客户端的握手。这就是为什么同一台服务器
[`modern_peer.py`](../../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/modern_peer.py)会生成下面的前后
跟踪记录：

```python
from mcp.server import MCPServer

server = MCPServer("modern-weather", version="2.0.0")
```

客户端改动才是降级可能藏身之处。手工构建的层仍使用
SDK 2.3.0 时仍会说 2025-11-25。 `Client` 默认会探测：

```python
# Before: always 2025-11-25, even on SDK 2.3.0
async with stdio_client(params) as (read, write):
    async with ClientSession(read, write) as session:
        await session.initialize()

# After: probes server/discover first (mode="auto")
async with Client(params) as client:
    print(client.protocol_version)  # 2026-07-28 against modern_peer.py
```

这份 [Python 卡片](cards/python.md) 包含完整的变更前后内容，以及
模式表和捕获的跟踪记录。

## 阅读线路记录：之前、之后和回退

这是本实验带注释的记录，取自已提交的三份
跟踪记录，位于 [`solution/python/traces`](../../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/traces)。每条 `→` 或 `←`
行都是一条 JSON-RPC 消息，已压缩，并且 `…` 标出了被删减的字段。
`→` 表示客户端到服务器， `←` 表示服务器到客户端。

```text
# BEFORE: 2025-11-25 (before-2025-11-25.jsonl)
# [1] A handshake opens the connection. The version appears once, in params.
→ {"jsonrpc":"2.0","id":1,"method":"initialize","params":{"protocolVersion":"2025-11-25","capabilities":{},"clientInfo":{"name":"migration-lab","version":"1.0.0"}}}
# [2] The server fixes the version for the whole connection.
← {"jsonrpc":"2.0","id":1,"result":{"capabilities":{…},"protocolVersion":"2025-11-25","serverInfo":{"name":"modern-weather","version":"2.0.0"}}}
# [3] The client confirms. The connection is now the session.
→ {"jsonrpc":"2.0","method":"notifications/initialized"}
# [4] Later requests carry no version, so this line alone can't prove the era.
→ {"jsonrpc":"2.0","id":3,"method":"tools/call","params":{"name":"get_forecast","arguments":{"city":"Seattle"}}}
# [5] No resultType.
← {"jsonrpc":"2.0","id":3,"result":{"content":[…],"isError":false,"structuredContent":{"city":"Seattle","temperature_c":21.5,"conditions":"sunny"}}}

# AFTER: 2026-07-28 (after-2026-07-28.jsonl), same server, Client(mode="auto")
# [6] No handshake. The probe carries its own _meta.
→ {"jsonrpc":"2.0","id":1,"method":"server/discover","params":{"_meta":{"io.modelcontextprotocol/protocolVersion":"2026-07-28","io.modelcontextprotocol/clientInfo":{…},"io.modelcontextprotocol/clientCapabilities":{}}}}
# [7] A DiscoverResult: supportedVersions, cache hints, and serverInfo in _meta.
← {"jsonrpc":"2.0","id":1,"result":{"cacheScope":"private","capabilities":{…},"resultType":"complete","supportedVersions":["2026-07-28"],"ttlMs":0,"_meta":{"io.modelcontextprotocol/serverInfo":{…}}}}
# [8] Every request repeats the version, so every line is evidence.
→ {"jsonrpc":"2.0","id":3,"method":"tools/call","params":{"name":"get_forecast","arguments":{"city":"Seattle"},"_meta":{"io.modelcontextprotocol/protocolVersion":"2026-07-28",…}}}
# [9] The same structuredContent, now with resultType.
← {"jsonrpc":"2.0","id":3,"result":{"content":[…],"isError":false,"resultType":"complete","structuredContent":{"city":"Seattle","temperature_c":21.5,"conditions":"sunny"},"_meta":{…}}}

# FALLBACK: a frozen 2025-11-25 peer, legacy allowed (fallback-legacy-peer.jsonl)
# [10] The same probe goes out.
→ {"jsonrpc":"2.0","id":1,"method":"server/discover","params":{"_meta":{"io.modelcontextprotocol/protocolVersion":"2026-07-28",…}}}
# [11] The old server doesn't know the method.
← {"jsonrpc":"2.0","id":1,"error":{"code":-32601,"message":"Method not found"}}
# [12] The recorder writes why it fell back, then the handshake runs.
{"event":"fallback","reason":"server/discover failed with -32601 (Method not found)"}
→ {"jsonrpc":"2.0","id":2,"method":"initialize","params":{"protocolVersion":"2025-11-25",…}}
```

跟踪文件还包含 `event` 之类的记录，例如 `probe` 和 `negotiated`.
这些是客户端的备注，不是线路消息。 `prove_revision()` 会忽略
这些备注，只根据消息本身判断所处的协议时期。

> [!TIP]
> 这份记录供阅读。经过机器验证的版本位于
> [`wire-transcript.json`](../../../../03-GettingStarted/17-stateless-core/wire-transcript.json) 无状态核心课程的
> 中。 [`test_transcript.py`](../../../../03-GettingStarted/17-stateless-core/test_transcript.py)
> 可将其重放到任意语言的服务器上，如
> [在同一份记录上检查每种语言](#check-every-language-against-one-transcript).

## 决定何时回退

这些 [stdio 向后兼容规则](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)
规定，同时支持两个时期的客户端 <strong>应该</strong> 先使用 `server/discover`
进行探测，然后再发送任何其他请求。探测结果决定使用哪个时期：

```mermaid
flowchart TD
    P["Send server/discover with _meta version 2026-07-28"] --> Q{"What came back?"}
    Q -->|DiscoverResult with a mutual version| M["Modern: use 2026-07-28"]
    Q -->|"-32022 with a supported list"| R{"Mutual modern version?"}
    R -->|Yes, first attempt| P
    R -->|No| N["Fail: no mutual version"]
    Q -->|"-32020 or -32021"| E["Fail: the modern peer refused"]
    Q -->|Permission error, HTTP 401 or 403| A["Fail: fix credentials, never downgrade"]
    Q -->|Any other error, a non-discover result, or stdio silence| L{"Legacy allowed?"}
    L -->|Yes| I["initialize at 2025-11-25"]
    L -->|No| D["Fail loudly: DowngradeRefusedError"]
    M --> T["Trace proves the revision"]
    I --> T
```

回退 <strong>绝不能</strong> 根据某个特定错误代码来决定，因为旧版
服务器收到未知的探测`initialize` 请求时，会返回“由实现定义的
错误 (，通常是 `-32601` 或 `-32602`) 也可能完全没有响应”
([stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)).

### stdio 探测结果

| 探测结果 | 规范规定 | 本实验的 `negotiate()` | SDK 2.3.0 `mode="auto"` | 测试 |
| --- | --- | --- | --- | --- |
| (a) `DiscoverResult` | 现代协议。选择 `supportedVersions`. | 中的一个版本 | 现代协议 | `test_discover_success_runs_modern` |
| (b) `-32022` 有共同支持的版本 | 现代协议。使用列出的版本；不要回退。 | 会使用该版本重试一次 | 重试一次 | `test_unsupported_version_error_retries_without_fallback` |
| `-32022`，没有共同支持的版本 | 现代协议。不要回退。 | `NoMutualVersionError` | 如果 `supported` 只列出现代版本则报错；否则回退 | `test_no_mutual_version_never_falls_back` |
| `-32020` 或 `-32021` | 已识别的现代错误表明服务器支持现代协议 | `ModernPeerError` | 回退 | `test_other_modern_errors_never_fall_back` |
| (c) `-32601`, `-32602`、其他错误，或结果不是 `DiscoverResult` | 旧协议。回退。 | 仅在获准时回退 | 回退 | `test_unrecognized_legacy_replies_fall_back_when_allowed` |
| (d) 超时期限内无响应 | 旧协议。回退。 | 仅在获准时回退；超时期限可注入 | 10 秒后回退 | `test_silent_peer_times_out_then_falls_back_when_allowed` |
| 权限错误 (`-32010`，本实验使用的一种由实现定义的代码) | 按字面规定，属于“任何其他错误”，因此会判定为旧协议 | `PermissionDeniedError`；绝不回退 | 回退 | `test_permission_error_on_the_probe_never_falls_back` |

SDK 一列的内容来自 `negotiate_auto` 中的
`mcp/client/_probe.py` (L52-114)。SDK 在遇到共同支持的 `-32022` (L72-77)
时会重试，并针对其他所有 JSON-RPC 错误发送 `initialize` 消息 (L80-81)。其探测
超时设置为 `DISCOVER_TIMEOUT_SECONDS = 10.0` (`mcp/client/session.py` L68).

权限这一行是本实验有意偏离规范字面要求的唯一之处。
规范的
[版本控制页面](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#backward-compatibility-with-initialization-based-versions)
称，除已识别的现代错误以外，任何情况都“表明服务器是旧版
服务器”。本实验将权限错误视为无法判定协议时期的证据，
并停止处理。客户端始终可以这样做：仅支持现代协议的客户端
无论如何都会在此处失败，而且未经授权发送 `initialize` 也无法解决
权限问题。

### Streamable HTTP 探测结果

在 HTTP 上，同时支持两个时期的客户端 <strong>可以</strong> 先尝试现代请求。在
`400 Bad Request`情况下，它 <strong>应该</strong> 检查响应正文：已识别的现代错误
表示应重试或更正请求，而空正文或无法识别的正文则表示应
回退
([Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#backward-compatibility)).

| 响应 | 本实验 | 测试 |
| --- | --- | --- |
| 空正文的 400 响应 | 可能是旧版服务器。仅在获准时回退。 | `test_http_empty_400_falls_back_only_when_allowed` |
| 401 或 403 | `PermissionDeniedError`，即使允许使用旧版协议也一样 | `test_http_401_and_403_never_trigger_downgrade` |
| 5xx、405、3xx 或超时 | `PeerUnavailableError`。服务中断不能作为判断协议时期的证据。 | 由策略代码覆盖；没有冻结版本的对等端 |

HTTP 规则针对的是 `400` 响应正文。 `401` 或 `403` 来自
[授权](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization),
问题，而不是版本控制，因此本实验绝不会将其视为协议时期的证据。TypeScript SDK 的
探测策略也会作出同样判断。SDK 2.3.0 的 `mode="auto"` 则不会：通过 HTTP 时，
裸 401 会变成 JSON-RPC 错误，客户端随后会降级。
`test_sdk_auto_mode_downgrades_on_a_bare_401` 会记录这一行为，让你
看清本实验为何要对其进行封装。

> [!IMPORTANT]
> 缺少令牌导致的降级会掩盖真正的问题。客户端
> 会以 2025-11-25 建立连接，之后才失败，或者在功能不全的情况下正常运行，
> 却没人检查凭据。在考虑协议时期之前，先处理权限错误。
> 问题。

## 让静默降级导致失败

规范的兼容性矩阵指出，仅支持现代协议的客户端连接旧版
服务器时会失败；客户端 <strong>应该</strong> 先进行探测，这样失败才会
具有确定性，并且“向用户提供可采取行动的错误信息”
([版本控制](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#backward-compatibility-with-initialization-based-versions)).
本实验通过两种方式强制执行这一点：

1. **连接时.** `negotiate(allow_legacy=False)` 会在探测结果表明服务器为旧版时抛出
   `DowngradeRefusedError` 异常。
2. **检查跟踪记录.** `require_modern(records)` 会抛出 `SilentDowngradeError`
   异常，除非线路记录显示成功的 `server/discover` ，并且后续每个
   请求都携带了 `2026-07-28` ，存储于 `_meta`。可将其用作 CI 防护。

`test_client_requiring_modern_fails_loudly_on_old_peer` 会覆盖这两种情况。
`test_sdk_pinned_mode_skips_the_probe_so_the_trace_guard_catches_it` 展示
第二道防护为何重要： `Client(mode="2026-07-28")` 不会发送探测，因此
旧版对等端会先执行请求，之后 SDK 才拒绝响应。跟踪记录 `tools/call` 显示该调用已经执行，而
会将其标记出来。 `require_modern` 。

## 不支持不等于失败

当对等端未通告某项功能，或未列出某个工具时，本实验
报告 `unsupported` 并且不发送任何内容。一个 `failed` 结果意味着请求
已发出，但发生了故障：JSON-RPC 错误、 `isError`，或者结果
违反工具的 `outputSchema`约定。两者需要不同的修复方法。不支持
意味着要选择另一条路径。失败意味着要进行调查。

《 [工具规范](https://modelcontextprotocol.io/specification/2026-07-28/server/tools)
》规定，服务器 <strong>必须</strong> 返回符合输出
架构的结构化结果，而客户端 <strong>应当</strong> 对其进行验证。SDK 2.3.0 会在
`call_tool` (`ClientSession.validate_tool_result`, `mcp/client/session.py`
L1118) 处进行验证，并引发“工具返回了无效的结构化内容”错误 (L1154)。《
实验报告将其记录为 `failed`，两个时期都是如此。

| 案例 | 结果 | 测试 |
| --- | --- | --- |
| `structuredContent` 符合 `outputSchema` | `ok` | `test_structured_content_matches_the_output_schema` |
| `structuredContent` 不符合 `outputSchema` | `failed` | `test_structured_content_that_breaks_the_schema_is_rejected` |
| 不具备 resources 功能的旧版对端 | `unsupported` | `test_unsupported_feature_is_reported_not_failed` |

## 语言差异

每个 SDK 都会在某处保留 2025-11-25 作为默认值，因此仅升级可能会
让你继续使用旧修订版。此表说明需要更改哪些内容。每张卡片都包含
详细信息和源代码行。

| 语言 | 之前 (2025-11-25 风格) | 之后 (2026-07-28) | 降级陷阱 | 来源 | 卡片 |
| --- | --- | --- | --- | --- | --- |
| Python | `FastMCP`; `stdio_client` + `ClientSession` + `initialize()` | `MCPServer`; `Client(target)` 与 `mode="auto"` 或 `mode="2026-07-28"` | 通过 HTTP 时， `mode="auto"` 遇到单纯的 401 会降级；固定版本不会发送探测请求 | [迁移到 v2](https://py.sdk.modelcontextprotocol.io/migration/) | [Python](cards/python.md) |
| TypeScript | `@modelcontextprotocol/sdk` 1.x； `server.connect(new StdioServerTransport())`; `client.connect(transport)` | 客户端、服务器和核心版本 2.4.0，加上 `@modelcontextprotocol/node` 2.1.2; `serveStdio()` 或 `createMcpHandler()` 与 `toNodeHandler()`; `versionNegotiation: { mode: 'auto' }` | 默认值 `connect()` 仍是 2025 年的握手 | [支持 2026-07-28](https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/docs/migration/support-2026-07-28.md) | [TypeScript](cards/typescript.md) |
| C# | 有状态 HTTP； `ProtocolVersion` 保持在较早的修订版 | `ProtocolVersion = "2026-07-28"` 用于服务器和客户端选项； `WithHttpTransport(o => o.Stateless = true)` | 未固定版本的客户端会在 5 秒后回退 `DiscoverProbeTimeout`，冷启动时可能错过此期限 | [v2.0.0 发布版](https://github.com/modelcontextprotocol/csharp-sdk/releases/tag/v2.0.0) | [C#](cards/csharp.md) |
| Java | `io.modelcontextprotocol.server` 和 `.client`，包括旧版无状态服务器 | `io.modelcontextprotocol.modern.server.McpServer` 和 `.modern.client.McpClient`；Spring AI `protocol=MODERN` | 旧版无状态模式不是 2026-07-28；不设置选项时 Spring AI 仍使用旧版 | [v2.2.0 发布版](https://github.com/modelcontextprotocol/java-sdk/releases/tag/v2.2.0) | [Java](cards/java.md) |
| Rust | `ServiceExt::serve`; `with_stateful_mode` | `serve_with_lifecycle` 与 `ClientLifecycleMode::Discover` 或 `Auto`; `with_legacy_session_mode(false)` | `serve()` 仍在运行 `initialize` | [rmcp-v3.0.0 发布版](https://github.com/modelcontextprotocol/rust-sdk/releases/tag/rmcp-v3.0.0) | [Rust](cards/rust.md) |

Go 和 Ruby 不属于本课程的学习路线。
[Go 和 Ruby 参考说明](cards/reference-go-ruby.md) 介绍了 Go 1.9.0 的
`StreamableHTTPOptions.Stateless` 以及 Ruby 1.13.0 的订阅总线。

> [!NOTE]
> 差异行取自各 SDK 的标记版本发布说明和源代码。以下
> 共享的交互记录于 2026-12-04 在每种语言中运行。每张卡片
> 都会说明其作者运行了哪些其他代码片段。

### 使用同一份交互记录检查每种语言

每种语言的无状态核心服务器都会重放相同的九步
[`wire-transcript.json`](../../../../03-GettingStarted/17-stateless-core/wire-transcript.json) 并使用
[`test_transcript.py`](../../../../03-GettingStarted/17-stateless-core/test_transcript.py)。从
`03-GettingStarted/17-stateless-core/solution/<language>`:

| 语言 | 文件夹 | 构建 | 交互记录测试 | 在此运行 |
| --- | --- | --- | --- | --- |
| Python | `python` | `python -m pip install -r requirements.txt` | `python -W error ..\..\test_transcript.py -- python -W error server.py` | 是： `Ran 1 test`, `OK` |
| TypeScript | `typescript` | `npm ci` 然后 `npm run build` | `python -W error ..\..\test_transcript.py -- node build\server.js` | 是，使用 stdio 变通方案 (见下文) |
| C# | `dotnet` | `dotnet restore` 然后 `dotnet build --no-restore` | `python -W error ..\..\test_transcript.py -- dotnet bin\Debug\net10.0\Stateless.dll` | 是： `Ran 1 test`, `OK` |
| Java | `java` | `mvn -B -ntp clean verify` | `python -W error ..\..\test_transcript.py -- java -jar target\server.jar` | 是： `Ran 1 test`, `OK` |
| Rust | `rust` | `cargo build --locked` | `python -W error ..\..\test_transcript.py -- target\debug\server` | 是： `Ran 1 test`, `OK` |

命令使用 Windows 路径。在 macOS 或 Linux 上，请使用正斜杠。
示例 CI 会对全部五种语言运行相同的交互记录。

交互记录发现了一处 SDK 差异。TypeScript SDK 2.4.0 的 `serveStdio`
会在第一个现代请求之后停止检查协议版本，因此一个
不受支持的版本会传到服务器，而不是返回 `-32022`。
TypeScript 解决方案添加了按请求执行的标记检查。
[TypeScript 卡片](cards/typescript.md#known-issue-sdk-240-stdio-checks-the-version-only-while-opening)
对此作了解释。

该 [功能矩阵](capability-matrix.md) 按每项功能和
语言列出用于验证的测试、预期会
不受支持的情况，以及单元格被标记为 UNVERIFIED 的原因。

可选的 [带日期的远程观测](remote-observations/README.md) 说明了
这种区别为何重要：12 月 5 日，Microsoft Learn 拒绝了现代
发现流程，而单独选择的旧版连接则协商使用了 2025-06-18。
这些抓取记录不会改变课程设定的 7 月目标。常规实验仍保持离线。

## 层级与工具回答的是不同问题

- **SDK 层级.** 在 [SDK 列表](https://modelcontextprotocol.io/docs/sdk),
  中，Rust 和 Ruby 属于 Tier 1，Java 属于 Tier 2。层级并不保证
  扩展支持： [SDK 层级页面](https://modelcontextprotocol.io/community/sdk-tiers)
  指出，Tasks 等扩展“并非任何层级的必备项”。
- **三项检查，三个问题.** 软件包还原回答的是“固定的
  版本能否解析？” [Inspector 2.18.0](https://github.com/modelcontextprotocol/inspector/releases/tag/2.18.0)
  成功回答的是“此服务器是否响应了这个客户端？”通过的
  [上游一致性](https://github.com/modelcontextprotocol/conformance)
  场景回答的是“服务器的行为是否符合该场景的预期？”
  Conformance v0.1.16 于 2026-03-27 发布，早于 2026-07-28
  修订版，因此要确认场景涵盖了你所针对的修订版。这三项检查都无法
  告诉你某个特定连接实际使用了哪个修订版。追踪记录
  可以。

## 运行实验

在 [`solution/python`](solution/python/README.md)中，安装固定版本的 SDK
并依次尝试现代对端和旧版对端：

```powershell
python -m pip install -r requirements.txt
python -W error probe_client.py --peer modern
python -W error probe_client.py --peer legacy
python -W error probe_client.py --peer legacy --allow-legacy
```

预期输出：

```text
Negotiated: modern 2026-07-28 (server/discover returned a DiscoverResult)
get_forecast: ok - structured content matched the output schema {'city': 'Seattle', 'temperature_c': 21.5, 'conditions': 'sunny'}
resources/list: ok - 0 resources
Trace proves: modern 2026-07-28 (server/discover succeeded and every later request carried 2026-07-28)

DowngradeRefusedError: server/discover failed with -32601 (Method not found). The peer may be a 2025-11-25 server, but this client requires 2026-07-28 and won't fall back to initialize.
Trace proves: unproven (requests were answered, but no handshake or discovery succeeded)

Negotiated: legacy 2025-11-25 (server/discover failed with -32601 (Method not found))
get_forecast: ok - structured content matched the output schema {'city': 'Seattle', 'temperature_c': 21.5, 'conditions': 'sunny'}
resources/list: unsupported - the peer doesn't advertise the resources capability
Trace proves: legacy 2025-11-25 (initialize negotiated 2025-11-25)
```

第二条命令会以代码 1 退出，这是有意为之。
[Python 解决方案](solution/python/README.md) 还列出了其他对端：一个静默对端、一个发送垃圾数据的对端，以及一个因权限错误而拒绝连接的对端。
。

## 验证

在 `solution/python`中运行：

```powershell
python -W error -m unittest -v test_migration
```

预期 `Ran 25 tests` 和 `OK`。该测试套件无需网络；等待静默对端的测试会在 0.5 秒超时后通过，而不会一直等待。它
还会检查以下内容：
以下情况：

- 已提交的 before、after 和 fallback 追踪记录证明了 2025-11-25、
  2026-07-28 和一次有意触发的回退；新的抓取记录也与它们相符
  (`test_committed_traces_prove_old_and_new`,
  `test_fresh_captures_match_the_committed_traces`).
- SDK 2.3.0 会拒绝将 `x-mcp-header` 注解用于 `float` 参数，前提是
  你注册该工具时 (`test_x_mcp_header_is_validated_at_registration`).
  。《 [工具规范](https://modelcontextprotocol.io/specification/2026-07-28/server/tools)
  》只允许将该注解用于整数、字符串和布尔型参数。

《 [Python 解决方案 README](solution/python/README.md#verify) 将全部 25 项
测试与其验证内容对应起来。

## 来源依据

- 规范 2026-07-28：
  [stdio 向后兼容性](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility),
  [Streamable HTTP 向后兼容性](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#backward-compatibility),
  [版本控制](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning),
  [生命周期](https://modelcontextprotocol.io/specification/2026-07-28/basic/lifecycle),
  [`server/discover`](https://modelcontextprotocol.io/specification/2026-07-28/server/discover),
  [工具](https://modelcontextprotocol.io/specification/2026-07-28/server/tools),
  以及 [变更日志](https://modelcontextprotocol.io/specification/2026-07-28/changelog).
- `modelcontextprotocol/python-sdk@v2.3.0`: `src/mcp/client/client.py`,
  `src/mcp/client/_probe.py`, `src/mcp/client/session.py`；还有
  `src/mcp/server/mcpserver/tools/base.py`。《
  [v2.3.0 发布说明](https://github.com/modelcontextprotocol/python-sdk/releases/tag/v2.3.0)
  介绍了注册时的 `x-mcp-header` 验证 (#3620).
- TypeScript、C#、Java、Rust、Go 和 Ruby 的源代码分别列在各自的
  [卡片](#language-deltas).
- 中冻结的对端 `solution/python` 仅使用标准库来生成
  线上字节，因此升级 SDK 不会改变它们发送的内容。

返回到 [模块学习路径](../README.md#your-learning-path).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免责声明**：
本文件由 AI 翻译服务 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻译完成。尽管我们力求准确，但请注意，自动翻译可能包含错误或不准确之处。原始语言版文件应视为权威来源。对于重要信息，建议使用专业人工翻译。我们对因使用本翻译而产生的任何误解或误释不承担责任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->