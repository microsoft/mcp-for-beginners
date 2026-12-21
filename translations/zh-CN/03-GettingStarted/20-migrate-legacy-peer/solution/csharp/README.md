# 使用 C# SDK

> 本课程面向 [MCP 规范 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

使用
[Python 解决方案](../python/README.md) 和官方 C# SDK，
`ModelContextProtocol` 2.4.1，通过线路证明运行的是哪个版本。请先阅读
课程 [概览](../../README.md) 和 [C# 卡片](../../cards/csharp.md)
。

自测会针对 C 回答与# Python 测试针对
Python 的相同问题：

- 客户端能否在没有 `initialize` 握手的情况下连接到 2026-07-28？
- 是否只有在允许的情况下才会回退到 2025-11-25？
- 静默降级是否会明确报错？
- 是否区分了“不支持”和“失败”？

## 先决条件

- **..NET SDK 10.0.404.** 项目目标为 `net10.0`.
- **Python 3.10 或更高版本** ，位于你的 `PATH` 中 `python`。CI 使用 3.13.17。对等端仅使用 Python 标准库，因此无需通过 pip 安装任何内容。若要使用其他解释器，请设置
  对等端仅使用 Python 标准库，因此无需通过 pip 安装任何内容
  环境变量 `PYTHON` ，
  例如 `$env:PYTHON = "py"`.

唯一的 NuGet 包是 `ModelContextProtocol` 2.4.1。完成后 `dotnet restore`,
自测无需联网：每个对等端都在你的机器上运行，HTTP
对等端监听 `127.0.0.1`.

## 此文件夹包含什么

| 文件 | 用途 |
| --- | --- |
| `MigrationLab.csproj` | 控制台应用。将警告视为错误。 |
| `Program.cs` | 入口点。运行自测。 `--trace-dir <folder>` 还会为每个场景写入一个 JSON Lines 跟踪记录。 |
| `SelfTest.cs` | 七项检查。每项会打印 `PASS` 或 `FAIL` ，任何检查失败时退出代码为 1。 |
| `LabPolicy.cs` | 实验的规则，基于 SDK 制定： `ProveRevision`、 `RequireModern` 跟踪记录防护 `RefusePermissionDowngrade`, `ConnectAsync`, `TryToolAsync`, `TryResourcesAsync`，以及一个小型 `outputSchema` 检查器。 |
| `Wire.cs` | 记录器和对等端启动器。 |

这些对等端不会被复制。自测会从
[`../python`](../python/README.md) 启动冻结的对等端，使用 `python`，因此所有语言都与
相同的字节进行交互：

| 对等端 | 用途 |
| --- | --- |
| `auth_error_peer.py` | 现代对等端：严格遵循 2026-07-28 的服务器。使用 `WEATHER_TOKEN=let-me-in`, `get_forecast` 时可以正常工作。不使用时，调用会失败，并返回 `-32010`. `--guard-discover` 也会拒绝探测。 |
| `legacy_peer.py` | 冻结的 2025-11-25 服务器。 `--discover-error` 会决定它如何响应 `server/discover`. |
| `broken_peer.py` | 永不响应的死对等端 (`--mode silent`) 或写入非 JSON 内容 (`--mode garbage`). |
| `http_peer.py` | 冻结的 2025-11-25 Streamable HTTP 服务器，响应 `server/discover` 状态码为 400、401 或 403。 |

## 运行

在仓库根目录中执行：

```powershell
cd 03-GettingStarted\20-migrate-legacy-peer\solution\csharp
dotnet restore
dotnet build --no-restore
dotnet run --no-build
```

预期输出。第一行显示你机器上的完整路径，
时间会有所不同：

```text
Peers: ...\03-GettingStarted\20-migrate-legacy-peer\solution\python (Python: python)
PASS 1 modern peer, no initialize: modern 2026-07-28; sent server/discover, tools/list, tools/call; structuredContent matches outputSchema
PASS 2 old peer falls back: method-not-found (-32601), invalid-params (-32602), implementation-defined (-32000) -> 2025-11-25, call works, trace guard flags it; empty-result fails loudly (JsonException, no initialize)
PASS 3 pinned client refuses downgrade: McpException before initialize; sent server/discover; proof unproven
PASS 4 silent and dead peers are bounded: silent discover -> cancelled, 2025-11-25 in 0.5s; pinned refuses in 0.5s (McpException); dead silent fails in 1.5s (TimeoutException, unproven); dead garbage fails in 1.5s (TimeoutException, unproven)
PASS 5 auth never selects an era: HTTP 401 -> HttpRequestException, no initialize; HTTP 403 -> HttpRequestException, no initialize; HTTP 400 -> 2025-11-25 (pinned refuses); stdio -32010 -> SDK sends initialize, peer answers -32022 (UnsupportedProtocolVersionException); lab wrapper stops it before initialize (PermissionDeniedException) but lets -32601 fall back; pinned SDK sends no initialize but reports a version mismatch, so the trace classifies -32010
PASS 6 unsupported is not failed: resources unsupported, get_alerts unsupported (no request sent); get_forecast without token failed (-32010), still 2026-07-28
PASS 7 output schema negative case: legacy_peer.py (2025-11-25): SDK accepted it, helper failed it; auth_error_peer.py (2026-07-28): SDK accepted it, helper failed it -> $.temperature_c: expected number; 'conditions' is missing
PASS Migration lab self-test: 7 checks in 9.6s, protocol 2026-07-28, ModelContextProtocol 2.4.1.
```

运行大约需要 10 秒，主要用于启动 Python 进程。每次等待都有上限：静默对等端的探测超时为 0.5 秒，死对等端会在 6 秒内失败，每个场景的截止时间为 30 秒。
运行大约需要 10 秒，主要用于启动 Python 进程。每次等待都有上限：静默对等端的探测超时为 0.5 秒，死对等端会在 6 秒内失败，每个场景的截止时间为 30 秒。
运行大约需要 10 秒，主要用于启动 Python 进程。每次等待都有上限：静默对等端的探测超时为 0.5 秒，死对等端会在 6 秒内失败，每个场景的截止时间为 30 秒。

若要保留线路跟踪记录，请传入一个文件夹：

```powershell
dotnet run --no-build -- --trace-dir traces
```

每个文件都包含一个 JSON 对象，每条消息对应一个对象，其中有 `seq`, `dir`
(`client->server` 或 `server->client`)，HTTP 场景中的 HTTP 状态码，
以及 JSON-RPC `message`。C# 跟踪记录不会提交到仓库，因为每次运行都会
检查相同的事实。完成后删除该文件夹。

## 如何记录线路

SDK 不会为你记录线路，因此实验会在客户端下方记录：

- **stdio.** `RecordingClientTransport` 会包装 `StdioClientTransport`。它
  会记录客户端发送的每个 `JsonRpcMessage` 以及 SDK 读回的每条消息。
  会记录客户端发送的每个请求以及 SDK 读回的每条消息。
- **HTTP.** `RecordingHandler`则会 `DelegatingHandler` 对 `HttpClient` 所使用的
  `HttpClientTransport` 记录每个请求正文以及响应
  状态和正文。

`ProveRevision` 然后仅根据这些消息判断时代。成功的
`initialize` 可以证明使用了旧版。成功的 `server/discover`后面仅跟着
携带 `io.modelcontextprotocol/protocolVersion` 的请求 `_meta`,
可以证明使用了新版。其他情况均无法证明。

现代跟踪记录的简略内容。不会发出 `initialize` ，且每个请求
都携带版本：

```text
client->server {"method":"server/discover","params":{"_meta":{"io.modelcontextprotocol/protocolVersion":"2026-07-28",...}},"id":1}
server->client {"result":{"resultType":"complete","supportedVersions":["2026-07-28"],"capabilities":{"tools":{}},...},"id":1}
client->server {"method":"tools/list","params":{"_meta":{"io.modelcontextprotocol/protocolVersion":"2026-07-28",...}},"id":2}
client->server {"method":"tools/call","params":{"name":"get_forecast",...,"_meta":{"io.modelcontextprotocol/protocolVersion":"2026-07-28",...}},"id":3}
server->client {"result":{"resultType":"complete",...,"structuredContent":{"city":"Seattle","temperature_c":21.5,"conditions":"sunny"},"isError":false},"id":3}
```

针对 `legacy_peer.py --discover-error method-not-found`:

```text
client->server {"method":"server/discover","params":{"_meta":{"io.modelcontextprotocol/protocolVersion":"2026-07-28",...}},"id":1}
server->client {"error":{"code":-32601,"message":"Method not found"},"id":1}
client->server {"method":"initialize","params":{"protocolVersion":"2025-11-25","capabilities":{},"clientInfo":{...}},"id":2}
server->client {"result":{"protocolVersion":"2025-11-25","capabilities":{"tools":{}},"serverInfo":{"name":"legacy-weather","version":"1.4.0"}},"id":2}
```

## 的回退跟踪记录

每项检查证明的内容 <strong>粗体</strong> 引用规范。标记为 <em>实践</em> 的行属于本
实验的工程选择，而非规范要求。

| 检查项 | 证明内容 | 规则 |
| --- | --- | --- |
| 1. 现代对等端，无 `initialize` | 在 `ProtocolVersion` 保留的情况下，客户端会使用 `null`与 `auth_error_peer.py`协商 2026-07-28。线路内容恰好为 `server/discover`, `tools/list`, `tools/call`。每个请求都会在 `_meta`. `structuredContent` 中携带版本，并且 `outputSchema`符合 `RequireModern` ，且通过检查。 | 支持两个时代的客户端 <strong>应当</strong> 使用 `server/discover` 进行探测，然后再发送其他请求 ([stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)). |
| 2. 旧版对等端回退 | `-32601`, `-32602`，对探测的 `-32000` 响应都会导致 `initialize`. `NegotiatedProtocolVersion` 仍可正常工作， `2025-11-25`, `get_forecast` 表明使用旧版，并且 `ProveRevision` 会抛出 `RequireModern` 。空的 `SilentDowngradeException`发现结果会抛出异常 `{}` ，且不会发送任何 `JsonException` 。回退 `initialize`. | 不得 <strong>依据某个特定错误代码</strong> 来决定 ([stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)). |
| 3. 固定版本的客户端拒绝降级 | 使用 `ProtocolVersion = "2026-07-28"`时，客户端会抛出异常 `McpException` (“不支持所请求的协议版本 '2026-07-28'”) ，此时已完成探测，但尚未执行 `initialize`。线路中仅包含 `server/discover`，因此无法证明。 | 仅支持现代版本的客户端 <strong>应当</strong> 先进行探测，以便确定性地失败，并“向用户显示可操作的错误” ([版本控制](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#backward-compatibility-with-initialization-based-versions)). |
| 4. 静默和死对等端都有时间限制 | 忽略探测的对等端会在 0.5 秒的 `notifications/cancelled` 之后收到 `DiscoverProbeTimeout`，然后 `initialize`回退到 2025-11-25。固定版本时，同一对等端会因 `McpException`而失败。静默或写入垃圾内容的死对等端会在 6 秒内失败，其跟踪记录仍无法证明版本。 `TimeoutException` 在 6 秒内失败，其跟踪记录仍无法证明版本。 | 旧版服务器会返回“由实现定义的错误， (通常是 `-32601` 或 `-32602`) ，也可能完全没有响应” ([stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility))。6 秒的时限属于 <em>实践</em>. |
| 5. 身份验证不会决定使用哪个时代 | 通过 HTTP 时，探测收到 401 和 403 会抛出异常 `HttpRequestException`，且只会发出 `server/discover` 。空的 400 响应会回退到 2025-11-25，固定版本的客户端则会拒绝回退。通过 stdio 时，SDK 会通过发送 `-32010` 来响应探测 `initialize`. `LabPolicy.ConnectAsync` ，在请求 `initialize` 到达线路之前将其拦截，并仍允许 `-32601` 对等端回退。 | 支持两个时代的客户端 <strong>可以</strong> 先尝试现代请求；若 `400 Bad Request` ，则 <strong>应当</strong> 检查正文 ([Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#backward-compatibility))。401 和 403 来自 [授权](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)，而非版本控制。收到 `-32010` 后拒绝回退属于 <em>实践</em>: ，这是本实验有意采取的做法，与规范字面要求有所不同。 |
| 6. 不支持不等于失败 | 针对旧版对等端， `resources` 属于不支持，因为 `ServerCapabilities.Resources` 为 `null`，且不会发出 `resources/list` 。 `get_alerts` 属于不支持，因为 `tools/list` 不包含它，且不会发出 `tools/call` 。不带令牌的 `get_forecast` 调用会因 `-32010`而失败，且客户端仍使用 2026-07-28，不会 `initialize`. | *实践.* 不支持意味着选择其他路径。失败意味着需要调查。 |
| 7. 输出架构负面案例 | 使用 `--bad-output`时，两个对等端都会返回 `"temperature_c": "warm"` ，且没有 `conditions`. `CallToolAsync` 在两个时代中都会无错误地返回该结果。 `TryToolAsync` 会根据 `outputSchema` 检查该结果，并报告 `failed`. | 服务器 <strong>必须</strong> 返回符合输出架构的结构化结果，客户端 <strong>应当</strong> 对其进行验证 ([工具](https://modelcontextprotocol.io/specification/2026-07-28/server/tools)). |

每项检查都会因正确的原因失败。当禁用了
`RefusePermissionDowngrade` 中的权限检查和架构检查后，第 5 项和第 7 项
失败，运行以退出代码 1 结束：

```text
FAIL 5 auth never selects an era: InvalidOperationException: 401: not classified as permission
FAIL 7 output schema negative case: InvalidOperationException: legacy_peer.py: Outcome { Status = ok, ... }
FAIL Migration lab self-test: 5 auth never selects an era, 7 output schema negative case
```

## SDK 2.4.1 的行为

这些行为来自上面的运行结果以及
[`McpClientImpl.cs` v2.4.1 中的内容](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/src/ModelContextProtocol.Core/Client/McpClientImpl.cs).
自测会断言每项行为，因此 SDK 的更改若改变了这些行为，就会导致本次
运行失败。

- **探测期间遇到任何 JSON-RPC 错误都会触发回退,** 除了 `-32020`, `-32021`,
  和 `-32022`
  ([L380-L392](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/src/ModelContextProtocol.Core/Client/McpClientImpl.cs#L380-L392)).
  其中包括 `-32010`。SDK 不会将权限错误视为特殊情况，
  这就是为什么实验会包装 `ConnectAsync`.
- **HTTP 400 和 404 会触发回退。其他状态码不会**
  ([L393-L408](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/src/ModelContextProtocol.Core/Client/McpClientImpl.cs#L393-L408)).
  401 或 403 会显示为 `HttpRequestException`，因此在 HTTP 场景中，SDK
  已经会拒绝将权限错误视为时代判断依据。
- <strong>探测超时会触发回退</strong>
  ([L409-L414](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/src/ModelContextProtocol.Core/Client/McpClientImpl.cs#L409-L414)).
  客户端在探测时还会发送 `notifications/cancelled` 。
- **固定版本的客户端仍会进行探测,** 然后抛出异常 `McpException` ，早于
  `initialize`
  ([L437-L449](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/src/ModelContextProtocol.Core/Client/McpClientImpl.cs#L437-L449)).
  消息称服务器“似乎要求执行 initialize 握手”，
  即使探测因 `-32010`而遭到拒绝。请查看跟踪记录以找出
  真正原因。
- **空的发现结果不是回退信号.** `{}` 会抛出异常
  `JsonException` ，因为缺少必需的 `DiscoverResult` 成员。本
  课程的 stdio 表格将“不是 `DiscoverResult`的结果”视为
  旧版，而 Python 实验会回退。C# 客户端则会明确报错。
- **客户端不会验证 `structuredContent`.** `CallToolAsync`
  返回的内容会破坏 `outputSchema` 而不会报错。请验证它
  自行验证，正如 `TryToolAsync` 所做的那样。
- **stdio 读取器会丢弃非 JSON 行**
  ([`StreamClientSessionTransport.cs` L166](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/src/ModelContextProtocol.Core/Client/StreamClientSessionTransport.cs#L166)).
  发送无效内容的对等方看起来与保持静默的对等方无异，而记录器
  无法看到这些行，因为它位于解析器之上。

`SchemaCheck` 中 `LabPolicy.cs` 仅涵盖实验室架构所用的关键字：
`type`, `enum`, `required`, `properties`, `items`，以及 `false` 架构。在
生产环境中，请使用完整的 JSON Schema 2020-12 验证器。

## 未经验证

这些情况未经过测试，因此本 README 除了以下内容外，不对它们作任何声明：
SDK 源代码所述：

- **`-32022` 存在双方共同版本的情况下，或不存在双方共同版本的情况下.** 冻结的
  对等方仅支持一个现代版本，因此无法触发 SDK 的
  重试路径
  ([L335-L365](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/src/ModelContextProtocol.Core/Client/McpClientImpl.cs#L335-L365)).
- **`-32020` 以及 `-32021` 在探测中.** 没有冻结的对等方会发送这些内容。
  源代码会在没有回退处理的情况下重新抛出这两种异常
  ([L366-L379](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/src/ModelContextProtocol.Core/Client/McpClientImpl.cs#L366-L379)).
- **HTTP 404、405、5xx、重定向和 HTTP 超时.** `http_peer.py` 仅
  会对 400、401 和 403 作出响应。
- **Linux 和 macOS.** 自检仅在 Windows 上通过。CI 会在
  `ubuntu-24.04`上运行，而该情况尚未在此项目中观察到。
- **冷启动.** 响应的对等方会获得 10 秒的
  `DiscoverProbeTimeout`，正如 [C# 卡片](../../cards/csharp.md) 所建议的。
  自检尚未在负载较高的构建代理上进行过测量。
- **OAuth 和 `subscriptions/listen`.** 实验室未涵盖这两者。

返回至 [课程概览](../../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免责声明**：
本文件由 AI 翻译服务 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻译完成。尽管我们力求准确，但请注意，自动翻译可能包含错误或不准确之处。原始语言版文件应视为权威来源。对于重要信息，建议使用专业人工翻译。我们对因使用本翻译而产生的任何误解或误释不承担责任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->