# TypeScript 中的旧版对等端测试

> 本课程面向 [MCP 规范 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

这是本课程旧版对等端练习的 TypeScript 版本，/以及现代版对等端练习。
你将官方 TypeScript 客户端连接到相同的固定对等端，这些对等端也是
[Python 解决方案](../../../../../../03-GettingStarted/20-migrate-legacy-peer/solution/python) 所使用的，然后通过线上交互证明运行的是哪个协议
修订版。测试展示了 SDK 2.4.0 在何处回退到 2025-11-25、何处拒绝连接，以及如何让静默降级导致失败。
并说明如何让静默降级导致失败。

先阅读 [课程](../../README.md) 和
[TypeScript 迁移卡片](../../cards/typescript.md) 。它们会解释
本测试套件检查的规则。

## 准备事项

- Node.js 26.14.0。
- Python 3.10 或更高版本，安装在你的 `PATH` 环境中 `python`中。对等端只使用
  Python 标准库，因此无需为它们安装任何东西。如果你的
  解释器名为 `python3`，请设置 `PYTHON=python3` ，然后再运行
  测试。

客户端 `@modelcontextprotocol/client` 固定为 2.4.0。TypeScript
固定为 6.0.3， `@types/node` 固定为 26.0.0。该 `cross-spawn` 覆盖项固定了
上游 7.1.1 版本的提交 `f408280b07671b1c24d22c7282259016da80403a`,
，遵循与 [无状态核心解决方案](../../../17-stateless-core/solution/typescript/README.md)
相同的仓库约定。npm 会检查锁文件中的归档完整性。

## 运行测试

在此文件夹中运行：

```powershell
npm ci
npm run build
npm test
```

预期 `tests 30`, `pass 30` 和 `fail 0` 会在 15 秒内完成。每项测试
都会启动自己的对等端进程，并在测试结束时将其停止。

## 测试套件的工作方式

测试不包含 MCP 服务器。它们会启动来自
`../python` 的 Python 对等端，并使用 `python <peer>.py`:

| 对等端 | 用途 |
| --- | --- |
| `auth_error_peer.py` | 严格的 2026-07-28 stdio 服务器。 `get_forecast` 需要 `WEATHER_TOKEN=let-me-in`，否则会返回 `-32010`。它会以 `initialize` 响应 `-32022`. |
| `legacy_peer.py` | 固定的 2025-11-25 stdio 服务器。 `--discover-error` 会根据所选方式决定如何响应 `server/discover`. |
| `broken_peer.py` | 一个无响应或发送垃圾数据的失效对等端。 |
| `http_peer.py` | 固定的 2025-11-25 Streamable HTTP 服务器，响应状态为 `server/discover` 400、401 或 403。 |

中的辅助函数 `src` 负责完成实验中的工作：

- `trace.ts` 记录每条 JSON-RPC 消息（stdio） (`recordTransport`) 或
  HTTP (`recordingFetch`). `proveRevision()` 仅根据跟踪记录判断
  运行的是哪个修订版。 `requireModern()` 抛出异常 `SilentDowngradeError` 除非
  跟踪记录显示一次成功的 `server/discover` ，并且此后的每个请求
  都携带 `2026-07-28` 在 `_meta`中。可将其用作 CI 防护。
- `peers.ts` 负责启动对等端。 `InPlaceStdioClientTransport` 是一个空的
  子类 `StdioClientTransport`。SDK 2.4.0 仅对基类在
  短暂存在的同级进程上运行 stdio 探测，因此该子类会让
  探测在会话进程上运行，以便跟踪记录能够观察到它。
- `outcomes.ts` 当 `unsupported` 对等端未声明某项
  能力或未列出某个工具时，会在不发送请求的情况下报告此情况。它会在
  `failed` 请求已发出并失败时报告。
- `policy.ts` 包含实验中的权限规则，详见
  [观测到的 SDK 行为](#observed-sdk-behavior).

## 每项测试的证明内容

测试名称显示为 `suite > test`.

| 测试 | 证明内容 | 规则 |
| --- | --- | --- |
| 处于自动模式的 2026-07-28 对等端 > 发现 2026-07-28，从不发送 initialize，并获得符合架构的结构化内容 | `mode: 'auto'` 会提供 `getProtocolEra() === 'modern'` 和 `2026-07-28`。跟踪记录为 `server/discover`, `tools/list`, `tools/call`，每个请求都携带 `2026-07-28` 在 `_meta`中，并且 `requireModern()` 成功。 | stdio：跨两个协议时代的客户端 "<strong>应当</strong> 先使用 `server/discover` 进行探测，再发送任何其他请求" ([stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)) |
| 处于自动模式的 2026-07-28 对等端 > 使用基类 StdioClientTransport 在同级进程上进行探测，因此会话跟踪记录无法证明协议时代 | 使用基类 `StdioClientTransport`时，会话跟踪记录从 `tools/list`开始，因此 `proveRevision()` 会显示 `unproven` 并 `requireModern()` 抛出异常，尽管 `getProtocolEra()` 显示 `modern`. | 实践：从记录的线上交互证明协议时代 |
| 处于自动模式的 2025-11-25 对等端 > 当服务器/发现方法返回 method-not-found、invalid-params、实现定义的错误或空结果时，会回退到 initialize (4 项测试) | `-32601`, `-32602`, `-32000` 以及空结果都会回退到 `initialize` ，在 `2025-11-25`处调用。调用仍然有效，而 `requireModern()` 会抛出异常。 | stdio：“回退 <strong>不得</strong> 取决于某个特定错误代码” |
| 处于自动模式的 2025-11-25 对等端 > 当基类 StdioClientTransport 在同级进程上进行探测时，会话跟踪记录会显示 initialize，但不会显示探测 | 使用同级进程探测时，会话跟踪记录会显示 `initialize` 和 `notifications/initialized` ，且没有 `server/discover`. | 同上，实践 |
| 静默降级会导致失败 > 固定模式会在 initialize 之前拒绝 2025-11-25 对等端 | `{ pin: '2026-07-28' }` 会以 `SdkError` 代码拒绝连接 `EraNegotiationFailed`。只有 `server/discover` 已发出。 | [版本控制](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#compatibility-matrix)：现代客户端连接旧版服务器：“在 stdio 上，客户端 <strong>应当</strong> 先发送 `server/discover` ，以确定性地失败” |
| 静默降级会导致失败 > 使用同级进程探测时，固定模式不会启动会话自己的进程 | 使用同级进程探测时，固定模式会在会话进程发送任何内容之前失败。 | 同上，版本控制 |
| 静默降级会导致失败 > 默认模式不进行探测，直接使用 2025-11-25，而跟踪防护会捕获这一情况 | 默认模式 (`'legacy'`) 会先发送 `initialize` ，并以 `2025-11-25`连接，调用可以正常工作。只有 `requireModern()` 会注意到。 | 实践：实验中的跟踪防护 |
| 静默降级会导致失败 > 默认模式连接仅支持 2026-07-28 的对等端时会明确失败 | 严格的对等端会拒绝 `initialize` ，并返回 `UnsupportedProtocolVersionError` (`-32022`) 和 `supported: ['2026-07-28']`，因此 `connect()` 会拒绝连接。 | [版本控制](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#compatibility-matrix)：旧版客户端连接现代服务器时会失败，错误代码由实现定义。仅支持现代版的服务器 "<strong>应当</strong> 在返回给 `initialize` 请求的任何错误中，列出其支持的协议版本” |
| 从不响应探测的对等端 > 在自动模式下，stdio 探测超时 500 毫秒后会将其视为旧版 | 在 `probe.timeoutMs` 内没有回复时，会回退到 `initialize`. | stdio：“在合理的超时时间内没有响应：服务器是旧版” |
| 从不响应探测的对等端 > 在固定模式下会失败，而不是回退 | 同样的无响应会在固定模式下以 `EraNegotiationFailed` 拒绝连接。 | 同上，版本控制：确定性地失败 |
| 从不响应探测的对等端 > 对等端失效时会在限定时间内失败 (无响应、垃圾数据) | 失效的对等端会以 `SdkError` 代码拒绝连接 `RequestTimeout` ，且探测和请求均受超时限制。跟踪记录仍为 `unproven`. | 实践：为每次等待设置时限 |
| 在 Streamable HTTP 上，身份验证永远不会选择协议时代 > 探测时收到 401 会导致连接被拒绝() ，并且绝不发送 initialize | 401 会以 `SdkHttpError` 代码拒绝连接 `ClientHttpAuthentication`，状态为 401。唯一的 HTTP 交互是探测。 | 实践：401 和 403 来自 [授权](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)，而非版本控制 |
| 在 Streamable HTTP 上，身份验证永远不会选择协议时代 > 探测时收到带有 insufficient_scope 的 403 会作为 InsufficientScopeError 传出，且绝不发送 initialize | 带有 `WWW-Authenticate: Bearer error="insufficient_scope"` 的 403 会以 `InsufficientScopeError`拒绝连接，这不是一个 `SdkError`。没有 `initialize`. | 同上 |
| 在 Streamable HTTP 上，身份验证永远不会选择协议时代 > 探测时收到不带附加信息的 403 会以 ClientHttpForbidden 拒绝连接 | 不带该标头的 403 会以 `SdkHttpError` 代码拒绝连接 `ClientHttpForbidden`。测试会使用本地 `fetch` 桩程序响应探测。 | 同上 |
| 在 Streamable HTTP 上，服务中断不能作为协议时代的证据 > 探测时收到 500 会以 EraNegotiationFailed 拒绝连接 | 500 会以 `SdkHttpError` 代码拒绝连接 `EraNegotiationFailed`，状态为 500。使用桩程序。 | 实践：服务中断不能作为协议时代的证据 |
| 在 Streamable HTTP 上，服务中断不能作为协议时代的证据 > 探测超时内没有响应会以 RequestTimeout 拒绝连接 | 探测挂起会以 `SdkError` 代码拒绝连接 `RequestTimeout` （HTTP）。不会回退。使用桩程序。 | 同上 |
| 探测时返回空的 400 > 在自动模式下会回退到 2025-11-25 | 空的 400 会回退到 `initialize`，然后 `tools/list` 和 `tools/call` 都能正常工作。 | Streamable HTTP：对于 400，客户端 "<strong>应当</strong> 检查响应正文”；正文为空表示“回退到 `initialize`" ([Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#backward-compatibility)) |
| 探测时返回空的 400 > 在固定模式下会失败，而不是回退 | 同一个 400 会在固定模式下以 `EraNegotiationFailed` 拒绝连接。 | 同上 |
| 不支持不等于失败 > 会将缺失的能力和工具报告为不支持，而不会发送相应请求 | `resources` 和 `get_alerts` 均为 `unsupported`。既不会发出 `resources/list` ，也不会发出 `tools/call` 。 | 实践：不支持和失败需要不同的修复方法 |
| 权限错误意味着失败，绝不应降级 > 被拒绝的 tools/调用属于失败，会话仍保持在 2026-07-28 | `-32010` 对 `tools/call` 的调用 `failed`失败，协议时代仍为 `modern`，且不会发出 `initialize` 。使用令牌时，调用会 `ok`. | 实践：修复凭据，绝不降级 |
| 权限错误意味着失败，绝不应降级 > SDK 2.4.0 自动模式会将被拒绝的 stdio 探测视为旧版，并发送 initialize | 使用 `--guard-discover`时，探测会收到 `-32010`，而 `'auto'` 仍会发送 `initialize` 。记录 SDK 的行为。 | 依照 stdio 规范原文：“任何其他错误……服务器都是旧版” |
| 权限错误意味着失败，绝不应降级 > 实验防护会在被拒绝的 stdio 探测后、initialize 发送前停止流程 | `refusePermissionFallback()` 以 `connect()` 拒绝连接 `PermissionDeniedError` ，早于 `initialize` 发送。 | 实践：实验有意偏离规范原文之处 |
| 权限错误意味着失败，绝不应降级 > 固定模式也会在被拒绝的 stdio 探测后、initialize 发送前停止流程 | 固定模式会以 `EraNegotiationFailed`拒绝连接，且只有 `server/discover` 已发出。 | 同上，版本控制：确定性地失败 |
| 会破坏输出架构的结构化内容 > 会被客户端拒绝并报告为失败 (现代版、旧版) | 使用 `--bad-output`, `callTool()` 抛出 `ProtocolError` `-32602` "Structured content does not match the tool's output schema"，在两个时代中都是如此。错误内容已在线路上传输，因此工具确实运行了。 | [工具](https://modelcontextprotocol.io/specification/2026-07-28/server/tools#output-schema)： “服务器 **MUST** 提供符合此架构的结构化结果”和“客户端 **SHOULD** 根据此架构验证结构化结果” |
| 会破坏输出架构的结构化内容 > 在 callTool() 于 listTools 之前运行时，SDK 2.4.0 不会检查() | 如果没有更早的 `listTools()`, `callTool()` 调用，它会无错误地返回错误内容。记录的是 SDK 行为。 | 与上文相同 |

## 观察到的 SDK 行为

这些结果来自 2026-12-05 使用 SDK 2.4.0、Node.js 26.14.0
和 Python 3.13.14 在 Windows 上进行的测试。

- **stdio 探测在一个同级进程中运行.** 基础
  `StdioClientTransport` 探测会在一个短暂运行的第二个进程中执行，因此你的
  会话跟踪中不会显示 `server/discover`。如果需要在同一跟踪中进行探测，请使用子类，例如
  `InPlaceStdioClientTransport`，
- **HTTP 身份验证永远不会选择协议代际.** 401 会给出
  `SdkHttpError(ClientHttpAuthentication)` 而不带其他信息的 403 会给出
  `SdkHttpError(ClientHttpForbidden)`。带有
  `error="insufficient_scope"` 的 403 会给出 `InsufficientScopeError` ：当你未配置
  OAuth 提供程序时，传输层的作用域升级路径会抛出该错误，而错误会原样传递到
  。如果 `connect()` 需要处理 403，请同时捕获这两种情况。Python SDK 2.3.0 在遇到不带其他信息的 401 时会回退；TypeScript SDK
  则
  不会。
- **stdio 探测上的权限错误确实会选择协议代际.** `'auto'`
  会将 `-32010` 视为其他任何无法识别的错误，并发送 `initialize`.
  这符合 stdio 规则的字面要求，但会掩盖真正的问题。
  请使用固定模式，或使用类似 `refusePermissionFallback()`.
- **输出验证需要预热缓存.** `callTool()` 会检查
  `structuredContent` 与 `outputSchema` 之前调用所缓存的内容是否匹配
  `listTools()`，在两个时代中都是如此。没有这次调用，它就不会进行验证。这就是
  为什么 `tryTool()` 会先列出工具。
- **已失效的 stdio 对端会导致 `initialize`.** stdio 探测没有响应
  意味着旧版，因此 `'auto'` 会发送 `initialize` 然后超时，并出现
  `RequestTimeout`。传入 `{ timeout }` 给 `connect()` 即可限制等待时间。

## 未涵盖的内容

**未验证:**

- **Linux 和 macOS.** 测试套件仅在 Windows 上运行。示例 CI 会在
  Linux 上运行该套件，但目前还没有任何 CI 运行实际执行过它。
- **关于 `-32022` 纠正性重试.** Python 测试套件会检查客户端是否
  在收到 `-32022`后，会以双方都支持的版本重试一次。这个移植版本不会这样做，因为
  这需要一个首先提供未知版本的客户端。SDK 的
  `supportedProtocolVersions` 选项或许可以实现，但尚未进行测试。
- **`-32020` 和 `-32021` 在探测中发送它们.** 没有冻结的对端会发送它们，因此
  SDK 对它们的处理方式尚未经过测试。
- **公共注册表 `npm ci`.** 锁文件记录了内部 npm 代理，而
  其他已提交的锁文件也使用该代理。 `npm ci` 来自公共注册表的内容尚未
  运行。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免责声明**：
本文件由 AI 翻译服务 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻译完成。尽管我们力求准确，但请注意，自动翻译可能包含错误或不准确之处。原始语言版文件应视为权威来源。对于重要信息，建议使用专业人工翻译。我们对因使用本翻译而产生的任何误解或误释不承担责任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->