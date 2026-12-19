# Rust 中的旧版对端练习

> 本课针对 [MCP 规范 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

此 Cargo 项目运行本课的旧版对端/与新版对端
官方 Rust SDK， `rmcp` 3.12.1。测试会启动冻结的 Python 对端
[`../python`](../../../../../../03-GettingStarted/20-migrate-legacy-peer/solution/python)，使用每种 rmcp 生命周期模式进行连接，并记录
每条 JSON-RPC 消息。它们会证明运行的是哪个版本、在静默
降级时失败，并将不支持的功能与失败的功能区别报告。
请先阅读 [课程](../../README.md) 以及
[Rust 迁移卡](../../cards/rust.md) 。

## 先决条件

- Rust 1.100.1 (edition 2024， `rust-version = "1.100"`)。此 crate 固定使用
  `rmcp = "=3.12.1"`，并已提交到版本控制，因此务必传入 `Cargo.lock` 。
  `--locked`.
- Python 3.13，位于 `PATH` ，作为 `python`。对端仅使用标准库，
  因此无需安装任何内容。若要使用其他解释器，请将 `PYTHON`
  环境变量设置为其路径。

HTTP 测试使用 rmcp 的 reqwest 传输，不启用 TLS，因此构建
不需要 C 编译器。对于 Windows GNU 工具链，请按照第 17 课的
[Windows GNU 工具链说明](../../../17-stateless-core/solution/rust/README.md#windows-gnu-toolchain-notes)
操作。

## 运行测试

在此文件夹中运行：

```powershell
cargo test --locked
```

预期会看到四行结果，每个测试二进制文件对应一行：

```text
test result: ok. 2 passed; 0 failed; ... (src\lib.rs unit tests)
test result: ok. 2 passed; 0 failed; ... (tests\http.rs)
test result: ok. 4 passed; 0 failed; ... (tests\outcomes.rs)
test result: ok. 5 passed; 0 failed; ... (tests\selection.rs)
```

`tests\selection.rs` 大约需要 13 秒，因为 `Auto` 会等待 10 秒
，等待静默对端后才会回退。每次启动都有时间限制，
因此对端故障会导致测试失败，而不会让测试卡住。

## 项目内容

- [`src/lib.rs`](../../../../../../03-GettingStarted/20-migrate-legacy-peer/solution/rust/src/lib.rs) 包含辅助函数。它们与
  [`probe_client.py`](../../../../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/probe_client.py):
  - `Recording` 会包装任何 rmcp 客户端传输，并将每条消息写入
    `Trace`，格式与 Python 跟踪记录 `{"dir", "message"}` 相同。
  - `connect` 在 `serve_with_lifecycle` 内部调用 `tokio::time::timeout`.
  - `refuse_downgrade` 除非 rmcp 选择了 2026-07-28，否则就会失败。
  - `prove_revision` 和 `require_modern` 仅根据跟踪记录判断运行的是哪个
    版本。
  - `try_tool` 和 `try_resources` 会返回 `ok`, `unsupported`，或 `failed`.
  - `check_output` 会针对工具的 `structuredContent` 进行检查
    `outputSchema`。它涵盖 `type`, `properties`, `required`，以及 `items`,
    ，这足以满足本课中工具的需要。生产环境中应使用完整的 JSON Schema 验证器
    。
- [`tests/selection.rs`](../../../../../../03-GettingStarted/20-migrate-legacy-peer/solution/rust/tests/selection.rs) 介绍了如何 `Discover` 以及 `Auto`
  选择一个版本。
- [`tests/http.rs`](../../../../../../03-GettingStarted/20-migrate-legacy-peer/solution/rust/tests/http.rs) 涵盖 Streamable HTTP 回复。
- [`tests/outcomes.rs`](../../../../../../03-GettingStarted/20-migrate-legacy-peer/solution/rust/tests/outcomes.rs) 涵盖不支持和失败的
  结果以及输出架构。

这些对端包括：

| 对端 | 行为 |
| --- | --- |
| `auth_error_peer.py` 使用 `WEATHER_TOKEN=let-me-in` | 严格的 2026-07-28 服务器。它会拒绝 `initialize` 使用 `-32022`的请求。没有此令牌时， `get_forecast` 会返回 `-32010`. |
| `legacy_peer.py --discover-error <reply>` | 仅具备 `tools` 功能的冻结版 2025-11-25 服务器。 `<reply>` 会设置其答复方式 `server/discover`. |
| `broken_peer.py --mode silent` | 读取请求但从不答复。 |
| `http_peer.py --discover-status <status>` | 会对 `server/discover` 进行答复 `<status>`. |

## 各项测试的验证内容

| 测试 | 验证内容 | 规范规则 |
| --- | --- | --- |
| `discover_runs_2026_07_28_against_a_modern_peer` | `Discover` 会选择 2026-07-28。线路数据为 `server/discover`, `tools/list`, `tools/call`，且没有 `initialize`. `get_forecast` 会返回 `structuredContent` 与其 `outputSchema`相符的内容，并且 `require_modern` 会接受此跟踪记录。 | 支持两个版本时期的客户端 "<strong>应</strong> 先使用 `server/discover` 进行探测，再发送任何其他请求” ([stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)). |
| `auto_falls_back_where_discover_fails_loudly` | 针对 `-32601`, `-32602`，并且 `-32000`, `Discover` 仅发送 `server/discover`. `Auto` 后，会返回对端的错误 `initialize` 会在 2025-11-25 时进行探测并选择 2025-11-25，而且 `refuse_downgrade` 会捕获该错误。一个 `{}` 结果会让两种模式都停止，并返回 `ExpectedInitResult`。针对新版对端时， `Auto` 也会选择 2026-07-28。 | “回退 <strong>不得</strong> 仅由某个特定错误代码触发” ([stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility))。仅支持新版的客户端连接旧版服务器时会失败：“在 stdio 上，客户端 <strong>应</strong> 先发送 `server/discover` ，以确定性地失败；随后客户端会向用户提供可操作的错误信息” ([版本控制](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#backward-compatibility-with-initialization-based-versions)). |
| `unpinned_auto_asks_initialize_for_2026_07_28` | 没有 `legacy_version`时，回退会 `initialize` 请求 2026-07-28，即 `ClientConfig` 版本。旧版对端仍会答复 2025-11-25。 | SDK 行为。请参阅 [迁移卡](../../cards/rust.md#how-discover-and-auto-select-a-revision). |
| `require_modern_rejects_a_legacy_trace` | 跟踪记录保护机制会拒绝 2025-11-25 跟踪记录，即使工具调用成功也是如此。一次失败的 `Discover` 会留下未经验证的跟踪记录，保护机制也会拒绝该记录。 | 相同的版本控制规则：提供可操作的错误信息，不要静默运行。 |
| `silent_peers_are_bounded` | `Auto` 会在静默 10 秒后回退。 `Discover` 自身永远不会返回，因此调用方的 (此处为 3 秒) 限制会将其停止。回退后， `Auto` 会等待 `initialize` ，其自身没有时间限制，因此只有调用方的 (此处为 13 秒). | 限制才能停止无响应的对端。“对端未能在合理的超时时间内响应”即表示它是旧版 ([stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)). |
| `http_401_and_403_stop_both_modes_without_a_fallback` | 上的 401 或 403 `server/discover` 会停止两种模式，并带有来自 `WWW-Authenticate` 的质询 `auth_challenge()`。两种模式都不会发送 `initialize`. | 401 和 403 来自 [授权](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)而非版本控制，因此不能作为判定版本时期的证据 (课程策略). |
| `http_empty_400_fails_discover_and_lets_auto_fall_back` | rmcp 会将空的 400 转换为 `-32600`. `Discover` 会返回该错误； `Auto` 会回退到 2025-11-25。 | 支持两个版本时期的客户端 "<strong>可以</strong> 先尝试发送新版请求，以检测服务器实现的是哪个版本时期。在 `400 Bad Request`上，客户端 <strong>应</strong> 在回退前检查响应正文” ([Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#backward-compatibility)). |
| `missing_features_are_unsupported_and_never_sent` | 旧版对端没有 `resources` 功能，也没有 `get_alerts` 工具。两者均为 `unsupported`，且线路数据中没有 `resources/list` ，只有一个 `tools/call`，用于 `get_forecast`. | 双方 <strong>必须</strong> “仅使用已成功协商的功能” ([2025-11-25 生命周期](https://modelcontextprotocol.io/specification/2025-11-25/basic/lifecycle#operation)). |
| `a_call_error_is_a_failure_not_a_downgrade` | 没有此令牌时， `get_forecast` 会返回 `-32010`。结果为 `failed`，客户端保持在 2026-07-28，并且两种模式都不会发送 `initialize`。 | 只有探测结果才能判定版本时期。调用失败意味着调查未完成 (课程策略). |
| `a_guarded_discover_fails_both_modes` | 当对端拒绝 `server/discover` 并返回 `-32010`, `Discover` 时， `-32010`. `Auto` 会将其视为旧版，发送 `initialize`，并返回 `LegacyFallbackFailed` 以及 `-32010` 严格对端的 `-32022`. | 任何未被识别为新版的错误“都表明服务器是旧版” ([版本控制](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#backward-compatibility-with-initialization-based-versions))。本课策略不会因权限错误而回退；在 Rust 中，使用 `Discover` 处理此情况。 |
| `output_that_breaks_the_schema_is_a_failure` | 使用 `--bad-output`时，rmcp 的 `call_tool` 会将错误的 `structuredContent` 视为成功。 `try_tool` 会报告 `failed`，且两个版本时期均如此。 | “服务器 <strong>必须</strong> 提供符合此架构的结构化结果。客户端 <strong>应</strong> 根据此架构验证结构化结果” ([工具](https://modelcontextprotocol.io/specification/2026-07-28/server/tools)). |

中的两个单元测试 `src/lib.rs` 会检查 `check_output` 以及
`prove_revision` 是否会标记缺少 2026-07-28 `_meta` 版本的请求。

## rmcp 的功能与限制

我们在 rmcp 3.12.1 中观察到了这些行为。源码行号见
[Rust 迁移卡](../../cards/rust.md).

- `Discover` 从不回退。它会返回对端错误，并且自身没有
  超时限制。
- `Auto` 遇到探测请求时，除新版的
  错误 `-32022`, `-32021`和 `-32020`之外，任何 JSON-RPC 错误都会触发回退。测试展示了这一行为适用于 `-32601`,
  `-32602`, `-32000`, `-32600` (HTTP)，以及 `-32010`。它也会在静默 10 秒后回退。
  此超时时间无法配置。
- 在 `Auto` 回退后， `initialize` 请求没有超时限制。请将
  启动过程包装在 `tokio::time::timeout` 中，并应用于两种模式。
- 非 `DiscoverResult`的成功响应，例如 `{}`，会让两种模式都停止
  并返回 `ExpectedInitResult`。本课的 stdio 表将该响应判定为
  旧版，因此 `Auto` 不会在课程说明允许回退的情况下执行回退。
- 通过 HTTP 时，401 或 403 会保留为传输错误，因此 `Auto` 不会
  降级。 `auth_challenge()` 对两种情况都会返回 `WWW-Authenticate` 值，但
  仅 `is_authorization_required()` 适用于 `true` 401。
- rmcp 不会在客户端对 `structuredContent` 依据 `outputSchema` 进行检查。请自行验证，正如
  所做的那样。 `try_tool` 也会进行验证。

## 未验证

- **其他平台.** 我们仅在 Windows 上使用
  `x86_64-pc-windows-gnu` 工具链运行了测试。Linux、macOS 和 MSVC 构建均未
  运行。
- **格式化与 lint 检查.** `rustfmt` 以及 `clippy` 在
  验证工具链中均未安装，因此 `cargo fmt --check` 和 `cargo clippy` 均未
  运行。
- **未涵盖的内容.** 这些测试没有测试 `-32022` 重试、
  `-32020` 或 `-32021` 在探测中使用 MRTR `input_required` 轮次或
  Tasks 扩展。本课中的冻结对端都不会生成这些回复。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免责声明**：
本文件由 AI 翻译服务 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻译完成。尽管我们力求准确，但请注意，自动翻译可能包含错误或不准确之处。原始语言版文件应视为权威来源。对于重要信息，建议使用专业人工翻译。我们对因使用本翻译而产生的任何误解或误释不承担责任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->