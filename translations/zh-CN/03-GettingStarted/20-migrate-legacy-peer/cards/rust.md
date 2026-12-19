# Rust 迁移指南

> 本课程面向 [MCP 规范 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

使用本指南，通过官方 SDK 将 Rust MCP 对等端从 2025-11-25 修订版迁移到
2026-07-28， `rmcp` 3.12.1。内容涵盖客户端如何
选择修订版、支持 MRTR 的响应类型，以及服务器状态
的存放位置。本指南不包含扩展练习。

源代码链接指向
[`rmcp-v3.12.1` 标签](https://github.com/modelcontextprotocol/rust-sdk/tree/rmcp-v3.12.1/crates/rmcp/src).
路径相对于 `crates/rmcp/src`.

## 选择入口点

- **客户端.** `ServiceExt::serve` 仍使用旧版 `initialize`
  握手 (`service/client.rs`第 746 行)。要使用 2026-07-28，请调用
  `ClientServiceExt::serve_with_lifecycle` (第 768 行) ，参数为
  `ClientLifecycleMode` (第 749–762 行)。
  [rmcp-v3.0.0 发布说明](https://github.com/modelcontextprotocol/rust-sdk/releases/tag/rmcp-v3.0.0)
  指出，客户端“通过 `serve_with_lifecycle` 和
  `ClientLifecycleMode::Discover` 选择加入此生命周期” `Auto`".
- **服务器.** 从
  `ServerHandler::supported_protocol_versions`返回你支持的版本。如果列表中没有版本
  ，rmcp 会在握手时拒绝 `initialize` ，并返回 `-32022`
  (`service/server.rs`, `negotiate_protocol_version`第 478–505 行)。通过
  HTTP 时，使用 `StreamableHttpServerConfig::with_legacy_session_mode(false)`
  (重命名自 `with_stateful_mode` 于
  [#999](https://github.com/modelcontextprotocol/rust-sdk/pull/999)).

## Discover 和 Auto 如何选择修订版

这两种模式都会先发送 `server/discover` ，通过 `discover_startup`
(`service/client.rs`第 1070–1190 行):

- 请求中的 `_meta` 会依次命名 `preferred_versions` 中的每个条目。
  中的版本 `ClientConfig::with_protocol_version` 在此处不会使用。
- 收到 `DiscoverResult`时，rmcp 会选择服务器列出的首个优先版本
  的版本 (`select_protocol_version`第 326 行)。如果没有匹配项，它会
  返回 `NoCompatibleProtocolVersion` (第 1126 行)。空的
  `preferred_versions` 会返回 `NoPreferredProtocolVersion` (第 1083 行).
- 收到 `-32022`时，rmcp 会使用错误中
  `data.supported` 列出的下一个优先版本重试，否则返回 `NoCompatibleProtocolVersion`
  (第 1169 行).
- 成功响应如果不是 `DiscoverResult`，例如 `{}`，则会返回
  `ExpectedInitResult` (第 1143 行)。这两种模式都不会回退。
- 任何其他关联的 JSON-RPC 错误都会将对端标记为旧版 (第 1187 行),
  除了 `-32021` 和 `-32020`，它们属于新版拒绝响应
  (`is_modern_rejection_code`第 973 行)。传输错误会原样返回，不会被
  视为旧版。
- 通过 Streamable HTTP 时，对 `server/discover` 的 4xx 响应会变成关联的
  JSON-RPC 错误。rmcp 会保留服务器自身的错误；如果响应体为空或为纯文本，则会合成一个错误。401 和 403 仍是传输错误 `-32600`
  。
  (`transport/streamable_http_client.rs`, `legacy_discover_response`,
  第 412–454 行).

两种模式的区别仅在于接下来如何处理 (`service/client.rs`,
第 886–964 行):

- **`Initialize`** 不会发送 `server/discover`。它会使用 `initialize`
  执行握手，并采用 `ClientConfig` 版本。
- **`Discover { preferred_versions }`** 遇到旧版对端时，
  会返回其错误：“Discover 模式不会回退” (第 902 行)。它没有内置超时，
  因此会一直等待无响应的对端。
- **`Auto { preferred_versions, legacy_version }`** 会在收到 `initialize` 旧版响应后运行。如果失败，它会返回
  以及 `LegacyFallbackFailed` 这两种
  错误 (第 924–937 行)。如果对端在
  10 秒 (`DEFAULT_AUTO_DISCOVER_TIMEOUT`内没有响应，它也会回退)第 764 行
  ，随后忽略迟到的 (Discover 响应)第 939–951 行 `initialize` 。回退时
  `legacy_version` 会使用 `Some`；如果其为 `ClientConfig` 版本，则使用该版本
  (第 926–928 行和第 941–943 行).

默认 `ClientConfig` 版本为 `ProtocolVersion::LATEST`，即
2026-07-28 (`model.rs`第 156–159 行和第 176 行)。该修订版没有
握手，因此未固定版本的 `Auto` 回退会发送 `initialize` ，并采用
`"protocolVersion": "2026-07-28"`。通过
`legacy_version: Some(ProtocolVersion::LATEST_WITH_INITIALIZE)` (2025-11-25,
`model.rs`固定版本)第 201 行
`serve_with_lifecycle` (。无法通过).

### 第 862 行

配置 10 秒超时 `lifecycle`
实测选择结果
[我们使用课程中冻结的对端，对每种模式都进行了测试，并采用](../../17-stateless-core/solution/rust/README.md).
示例中的 `legacy_peer.py --discover-error <reply>`Rust 无状态核心解决方案
前五行使用 `http_peer.py --discover-status <status>`。HTTP
行使用 `peer_info().protocol_version` 。日期表示
报告的修订版；其他内容表示启动 `Auto` 错误。
`legacy_version`.

| 无论是否固定版本，结果都相同 | `Initialize` | `Discover` | `Auto` |
| --- | --- | --- | --- |
| `method-not-found` | 2025-11-25 | `-32601` | 2025-11-25 |
| `invalid-params` | 2025-11-25 | `-32602` | 2025-11-25 |
| `implementation-defined` | 2025-11-25 | `-32000` | 2025-11-25 |
| `empty-result` | 2025-11-25 | `ExpectedInitResult` | `ExpectedInitResult` |
| `silent` | 2025-11-25 | 对端响应 | 20 秒后无结果 |
| 10 秒后为 2025-11-25 | 2025-11-25 | `-32600` | 2025-11-25 |
| HTTP 400，空响应体 | 2025-11-25 | `AuthRequired` | `AuthRequired` |
| HTTP 401 | 2025-11-25 | `InsufficientScope` | `InsufficientScope` |
| `modern_peer.py` | 2025-11-25 | 2026-07-28 | 2026-07-28 |
| HTTP 403 | `-32022` | 2026-07-28 | 2026-07-28 |

Rust 17 服务器 `Auto`
固定版本影响线上传输，不影响此表。回退时，未固定版本的 `initialize` 会发送 `"protocolVersion": "2026-07-28"`并采用 `Auto`
，而固定版本的

会发送 2025-11-25。

- `Auto` 这对你的客户端意味着： `-32602` 遇到任何看起来像旧版的错误时都会降级，包括
  `-32000`和
  `peer_info().protocol_version` ，以及对端响应缓慢的情况。启动后，请检查
- `Auto` 并记录或拒绝降级。
  遇到 HTTP 401 或 403 时不会降级，因此身份验证前端无法迫使它
- `Discover` 使用旧版握手。
  永远不会降级，但对无响应的对端也不会超时。 `serve_with_lifecycle` 请将 `tokio::time::timeout`.
- 包装在 `Initialize` 中。

## 客户端无法连接到仅支持 2026-07-28 的服务器。

[`calculator-httpclient`](../../../../../03-GettingStarted/06-http-streaming/solution/rust/calculator-httpclient/src/main.rs)
现有的 Rust HTTP 客户端使用 Discover `serve_with_lifecycle` 课程 06 中调用
`ClientLifecycleMode::Discover { preferred_versions: vec![V_2026_07_28] }`
，通过 `StreamableHttpClientTransport` (第 20–27 行)。它会打印选定的
修订版，来自 `peer_info()` (第 32 和 40 行)。它的
`with_protocol_version(V_2026_07_28)` 调用 (第 14–18 行) 不会影响
Discover 的选择。

由于没有回退，它无法连接任何旧版对端。连接
`http_peer.py`时，遇到空响应体的 400 会以 `-32600` 退出，遇到 `AuthRequired` 401 会以
退出，遇到 403 会以 `InsufficientScope` 退出。它的冒烟测试会检查
请求是否为 `server/discover`, `tools/list`，然后检查 `tools/call`，并验证
`Mcp-Method`, `Mcp-Protocol-Version: 2026-07-28`、每个请求都返回 `_meta`，且没有
`Mcp-Session-Id`.

## 。

- **支持 MRTR 的响应类型.** `ServerHandler::call_tool` 服务器 `CallToolResponse`返回
  `CallToolResult` (`handler/server.rs`，而不是). `get_prompt` 第 639 行
  `read_resource` ，并 `GetPromptResponse` 返回 `ReadResourceResponse`
  (和). `CallToolResponse` 第 511 和 553 行 `Complete`, `InputRequired`是
  `Task` (`model/mrtr.rs`，或者)第 105–113 行 `CallToolResult` ，并使用
  `.into()` (进行转换)。rmcp 只会向 2026-07-28 对端发送 `input_required` 第 115 行
  (`handler/server.rs`。).
- **客户端.** `RunningService::call_tool` 会应答 `input_required` 轮
  ，通过你的 `ClientHandler`，最多 `DEFAULT_MRTR_MAX_ROUNDS` (10)轮，并且
  返回最终的 `CallToolResult` (`service/client.rs`第 2417 行；
  `model/mrtr.rs`第 53 行). `Peer::call_tool` 只发送一轮，并将
  MRTR 或任务响应视为意外响应 (第 1832 行)。若要检查原始响应，请使用
  `call_tool_once` (第 1583 行).

。 `Complete` 课程 17 的服务器只返回结果，不会演练
`InputRequired` 或 `Task`.

## 。

将状态保存在每请求处理程序之外
rmcp-v3.0.0 发布说明指出：“RMCP 会为每个请求创建一个新的处理程序，因此持久状态必须保存在处理程序之外。”
`StreamableHttpServerConfig` 文档还补充说明，2026-07-28 请求“始终以无状态方式
处理”，无论旧版会话设置如何
(`transport/streamable_http_server/tower.rs`第 227–230 行).

课程 17 的服务器将篮子保存在一个 `Store` (中，
`Arc<Mutex<HashMap>>`) 并在服务工厂中将其克隆到每个处理程序
(`replica_app` 里。
[`src/lib.rs`](../../../../../03-GettingStarted/17-stateless-core/solution/rust/src/lib.rs)):

```rust
let service = StreamableHttpService::new(
    move || Ok(BasketServer::new(store.clone(), replica)),
    LocalSessionManager::default().into(),
    config,
);
```

每个句柄都绑定到创建它的调用方，因此客户端在副本之间切换时仍能保留其篮子，其他调用方也无法使用该篮子。
级别和扩展

## Rust 在

SDK 列表 [中属于 Tier 1。](https://modelcontextprotocol.io/docs/sdk).
“ [SDK 级别页面](https://modelcontextprotocol.io/community/sdk-tiers)
”指出，Tier 1 SDK“实现所有非实验性功能”，并且
“协议扩展 (（例如 Tasks 和 MCP Apps）) 并非任何
级别的必备要求”。rmcp 3.12.1 提供了 `io.modelcontextprotocol/tasks`
扩展的类型，但本课程不会测试它们。不要根据本指南声称 Rust 支持扩展功能。
。

## 运行旧版对端练习

“ [Rust 旧版对端练习](../solution/rust/README.md) ”会使用课程中的冻结 Python 对端运行
旧版对端/和新版对端测试。从
`03-GettingStarted\20-migrate-legacy-peer\solution\rust`目录中运行
`cargo test --locked` ，并预期四个二进制文件中共有 13 项测试通过。

这些测试确认了实测选择表中的结果，并补充验证：

- **`Discover`** 在只发送
  `server/discover`后，会返回旧版对端的错误，因此绝不会静默降级。
- **`Auto`** 发送 `initialize` 并为 2025-11-25 选择 `-32601`,
  `-32602`, `-32000`、一个空的 HTTP 400 响应以及 10 秒的静默。它还
  回退到 `-32010` 来自探测的结果。面对严格的现代对端，这
  最终以 `LegacyFallbackFailed` 结束，并伴有这两个错误。
- 在 `Auto` 回退后， `initialize` 没有超时，因此应将启动过程包装在
  `tokio::time::timeout` 中，两种模式下均如此。
- rmcp 不会将 `structuredContent` 与 `outputSchema` 在
  因此，本练习中的 `try_tool` 则会进行验证。

## 运行一致性检查

使用 Rust 1.100.1 和 Python 3.13.17，并配合 `mcp==2.3.0`。从
`03-GettingStarted\17-stateless-core\solution\rust`:

```powershell
cargo build --locked
cargo test --locked
python -W error ..\..\test_protocol.py -- target\debug\server
python -W error ..\..\test_transcript.py -- target\debug\server
```

预期结果：

- **Cargo:** `4 passed` (单元测试) 以及 `2 passed` (`tests/wire.rs`).
- **协议测试:** `Ran 5 tests` 以及 `OK`.
- **转录测试:** `Ran 1 test` 以及 `OK`。测试会重放全部九个步骤
  的共享线路转录。

要复现选择表中的一行，请运行 `lifecycle` 示例，并使用
模式 (`initialize`, `discover`, `auto`，或者 `auto-pinned`) 以及一个对端：

```powershell
cargo run --locked --quiet --example lifecycle -- auto `
  python ..\..\..\20-migrate-legacy-peer\solution\python\legacy_peer.py `
  --discover-error invalid-params
```

预期结果 `CONNECTED after 0.2s: protocol 2025-11-25; tools/list -> Ok(1)`。使用
`discover`时，预期 `ERROR after 0.1s: JSON-RPC error: -32602: Invalid request
parameters` ，退出代码为 1。耗时会有所不同。

对于 HTTP 对端，请在 `http_peer.py` 一个终端中启动。它会输出
`Serving http://127.0.0.1:<port>/mcp`。在第二个终端中，传入该 URL：

```powershell
python ..\..\..\20-migrate-legacy-peer\solution\python\http_peer.py `
  --discover-status 400
```

```powershell
cargo run --locked --quiet --example lifecycle -- auto `
  http http://127.0.0.1:<port>/mcp
```

要运行 lesson 06 客户端的冒烟测试，请从
`03-GettingStarted\06-http-streaming\solution\rust\calculator-httpclient`:

```powershell
cargo test --locked
```

预期结果 `1 passed` 来自 `tests/smoke.rs`.

这些检查涵盖服务发现、每个请求的封装及版本错误、
固定工具顺序下的缓存提示、绑定到调用方并跨两个
副本的句柄，以及针对冻结对端的生命周期选择。它们不涵盖
MRTR `input_required` 轮次， `subscriptions/listen`、资源或任何
扩展。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免责声明**：
本文件由 AI 翻译服务 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻译完成。尽管我们力求准确，但请注意，自动翻译可能包含错误或不准确之处。原始语言版文件应视为权威来源。对于重要信息，建议使用专业人工翻译。我们对因使用本翻译而产生的任何误解或误释不承担责任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->