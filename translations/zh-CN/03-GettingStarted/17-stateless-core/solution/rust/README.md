# Rust 中的无状态核心

> 本课程面向 [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

了解发现、每次调用元数据、显式句柄以及跨副本
使用官方 Rust SDK 进行授权 (`rmcp`)。请先阅读
[课程和仅限本地身份警告](../../README.md) 再运行 HTTP
模式。本移植版具有与 Python、
TypeScript 和 C# 解决方案相同的工具、线协议行为和测试。

## 前置条件与设置

使用 Rust 1.100.1 (edition 2024， `rust-version = "1.100"`)。crate 固定了
`rmcp = "=3.12.1"`; `Cargo.lock` 已提交，因此请始终传入 `--locked`。在
此目录中：

```powershell
cargo build --locked
```

运行客户端前先构建：它会从同级目录启动 `server` 二进制文件
同一 `target` 文件夹。仅在运行 `mcp==2.3.0` 时需要 Python 3.13.17
中的共享协议测试 [验证](#verify).

## 运行

```powershell
cargo run --locked --quiet --bin client
```

预期输出：

```text
Selected 2026-07-28 with server/discover
Unsupported version rejected: -32022
Discovered 2026-07-28: complete
Cache hints: ttlMs=0, cacheScope=private
Created on stdio; continued on stdio
Documents: guide
```

对于 HTTP，请让此服务器保持运行。它会打印
`{"url":"http://127.0.0.1:8017/mcp"}`；传入 `--port 0` 以使用临时端口。

```powershell
cargo run --locked --quiet --bin server -- --http
```

在另一个终端中：

```powershell
cargo run --locked --quiet --bin client -- --url http://127.0.0.1:8017/mcp
```

预期输出相同，除了 `Created on A; continued on B` (顺序可能
颠倒)。使用 Ctrl+C 停止服务器。

## 验证

在此文件夹中运行以下命令，运行前需先执行 `cargo build --locked`。在 macOS 或 Linux 上，
使用 `target/debug/server`.

```powershell
cargo test --locked
python -W error ..\..\test_protocol.py -- target\debug\server
python -W error ..\..\test_transcript.py -- target\debug\server
npx --yes @modelcontextprotocol/inspector@2.18.0 --cli --protocol-era modern `
  --transport stdio --method tools/list target\debug\server
npx --yes @modelcontextprotocol/inspector@2.18.0 --cli --protocol-era modern `
  --transport stdio --method tools/call --tool-name create_basket `
  target\debug\server
```

预期 `4 passed` (单元测试) 以及 `2 passed` (`tests/wire.rs`) 来自 Cargo 的，五个
通过的协议测试、一个通过的转录测试 (个线协议步骤)，以及两个
个列出的工具。 `tools/call` 结果包含一个 `basket_id` 和
`"replica": "stdio"`.

将 Python 测试脚本指向已构建的二进制文件，而不是 `cargo run`。每个测试脚本
每条回复等待 15 秒，冷启动时的 `cargo run` 编译时间也计入
该等待时间。

## 此处 rmcp 的功能与不做的事情

rmcp 3.12.1 无需在此示例中添加额外代码即可提供：

- `server/discover` 以及每请求的 `_meta` 检查。不支持的版本
  会返回 `-32022`；缺少元数据时返回 `-32602`
  (`crates/rmcp/src/handler/server.rs`, `validate_request_meta`).
- `resultType: "complete"`、缓存提示字段以及 `Mcp-Method`/`Mcp-Name`
  标头验证 (`-32020`).
- 客户端生命周期、每请求元数据、在
  `RunningService::call_tool`中的 MRTR 轮次，以及标准 HTTP 标头。
- 回环 `Host` 和 `Origin` 检查；仅接受 `localhost` 和 `127.0.0.1` 通过 HTTP 使用的来源。
  （无）

此示例实现：

- **工具顺序.** `ToolRouter::list_all()` 按名称对工具排序
  (`handler/server/router/tool.rs`)，因此 `list_tools` 是手动编写的，以确保
  `create_basket` 位于 `add_document`之前。它设置 `ttlMs: 0` 以及
  `cacheScope: "private"`.
- **刻意的 `1900-01-01` 探测.** 通过 STDIO，客户端会对单个请求覆盖
  `_meta` 为 `PeerRequestOptions::with_meta`。通过 HTTP，它
  发送原始 POST：SDK 传输层会添加 `Mcp-Method` 仅适用于
  2026-07-28 或更高版本 (`transport/streamable_http_client.rs`,
  `build_request_headers`).
- **身份、副本和网关.** axum 中间件强制执行
  教学用令牌，并且只接受回环 Origin。rmcp 会将 HTTP 请求复制
  `Parts` 到请求上下文中，处理程序借此读取调用方。
  两个副本和轮询网关使用 axum 实现，而不是 rmcp。
- **句柄.** 存储、24 字节随机句柄、五分钟过期时间以及
  100 个篮子的限制位于 `Store`，并通过一个 `Arc`.

此示例未公开资源，因此不会检查 `resources/read`
缺失资源时会返回 `-32602` 。它也不测试 MRTR
`input_required` 结果、 `subscriptions/listen`或 Tasks 扩展。rmcp
为它们都提供了类型，但本课程不会验证它们。

### Windows GNU 工具链说明

我们使用 `x86_64-pc-windows-gnu`进行了验证，因为 MSVC 工具链需要
Visual Studio Build Tools。使用 GNU 工具链时：

- 该 `windows-link` 依赖项需要 `dlltool`，而它又需要一个汇编器
  (`as.exe`) Rust GNU 工具链未附带。工具链中的
  `dlltool` 会从 `as` 自身所在的文件夹运行，而不是从 `PATH`，因此请将 MinGW-w64
  binutils `as.exe` (及其 DLL 复制到旁边) 中。重新运行
  `<toolchain>\lib\rustlib\x86_64-pc-windows-gnu\bin\self-contained`。
  将 `as.exe` 仅放在 `PATH` 上的操作失败，错误为 `CreateProcess`.
- MinGW `dlltool` 在路径长度超过 260 个字符时会失败。如果构建
  报告 `Can't open def file`，请设置较短的 `CARGO_TARGET_DIR`，例如
  `C:\t`。随后二进制文件会放在那里，而不是 `target\debug`.

这些步骤仅适用于 Windows GNU 工具链。本示例未运行 Linux、macOS 和 MSVC
构建。

## 迁移差异

以下是从 2025-11-25 时代的 rmcp 2.x 服务器和客户端迁移到此
2026-07-28 示例的更改。rmcp 3.0.0 是首个支持 2026-07-28 的版本。

- **客户端启动.** 在 rmcp 2.x 中， `client_config.serve(transport)` 会运行
  `initialize`，然后 `notifications/initialized`。此客户端调用
  `serve_with_lifecycle` 并传入
  `ClientLifecycleMode::Discover { preferred_versions: vec![V_2026_07_28] }`.
  它会发送 `server/discover` ，并选择服务器
  列出的第一个首选版本。
- **握手.** 2025-11-25 会话只协商一次。2026-07-28 没有
  握手。此服务器只列出 2026-07-28，因此 rmcp 会拒绝旧版
  `initialize` ，并返回 `-32022`.
- **请求元数据.** 在 2025-11-25 中，会话会携带版本和
  能力。现在每个请求都携带 `_meta` 以及协议版本、
  客户端信息和客户端能力。服务器会拒绝不支持的
  版本 (`-32022`) 或缺失字段 (`-32602`).
- **HTTP.** 2025-11-25 服务器使用 `Mcp-Session-Id`、GET 流以及
  `with_stateful_mode`。此服务器不发送会话标头。它使用
  `with_legacy_session_mode(false)` (由……重命名 `with_stateful_mode`) 和
  `with_stateless_protocol_metadata_required(true)`.
- **服务器状态.** 处理程序状态过去会持续整个会话。通过 HTTP，rmcp
  现在会为每个请求创建一个全新的处理程序，因此篮子存储位于
  其外部。
- **工具结果.** `call_tool` 过去会返回 `CallToolResult`。现在它
  返回支持 MRTR 的 `CallToolResponse`; `.into()` 将一个
  `CallToolResult`.
- **版本策略.** 版本过去是隐式的。现在
  `supported_protocol_versions()` 和 `get_info().with_protocol_version(...)`
  表示 2026-07-28。客户端使用 `Discover`，而不是 `Auto`，因此旧版对等端
  会被视为错误，而不会静默降级。

关于如何 `Discover` 以及 `Auto` 选择协议，请参阅
[Rust 迁移卡](../../../20-migrate-legacy-peer/cards/rust.md)。若要
自行比较这些模式，请运行 `lifecycle` 示例并连接一个对等端：

```powershell
cargo run --locked --quiet --example lifecycle -- discover target\debug\server
```

预期 `CONNECTED after ...: protocol 2026-07-28; tools/list -> Ok(2)`。该
模式包括 `initialize`, `discover`, `auto`，以及 `auto-pinned`。对于 HTTP
对等端，请传入 `http <url>` 而不是命令。

来源：

- [rmcp-v3.0.0 发布说明](https://github.com/modelcontextprotocol/rust-sdk/releases/tag/rmcp-v3.0.0)
  以及 [RMCP 3.0 迁移指南](https://github.com/modelcontextprotocol/rust-sdk/discussions/969)
- [rmcp-v3.12.1 发布版本](https://github.com/modelcontextprotocol/rust-sdk/releases/tag/rmcp-v3.12.1)
  及其 [更新日志](https://github.com/modelcontextprotocol/rust-sdk/blob/rmcp-v3.12.1/crates/rmcp/CHANGELOG.md)
- 规范 [更新日志](https://modelcontextprotocol.io/specification/2026-07-28/changelog),
  [生命周期](https://modelcontextprotocol.io/specification/2026-07-28/basic/lifecycle),
  以及 [Streamable HTTP 传输](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免责声明**：
本文件由 AI 翻译服务 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻译完成。尽管我们力求准确，但请注意，自动翻译可能包含错误或不准确之处。原始语言版文件应视为权威来源。对于重要信息，建议使用专业人工翻译。我们对因使用本翻译而产生的任何误解或误释不承担责任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->