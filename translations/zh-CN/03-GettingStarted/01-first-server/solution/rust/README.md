# Rust 第一个服务器

本课程面向 [MCP 规范 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

此示例使用官方 Rust SDK `rmcp` 3.12.1.

运行一个通过 stdio 暴露加法工具的本地 Rust 服务器。

## 你将学到什么

通过 stdio 启动服务器并查看其工具。

## 前提条件

使用 Rust 1.100.1 (2024 版)；请参阅 [rustup](https://rustup.rs/)。Inspector
命令还需要 [Node.js](https://nodejs.org/).
请在此目录中运行以下命令。
请参阅 [first-server 教程](../../README.md).

## -1- 安装依赖并构建项目

```bash
cargo build --locked
```

## -2- 运行示例

```bash
cargo run --locked
```

服务器使用 stdio 传输，并等待客户端通过 stdin 连接。Cargo 可能会
输出构建信息。按 `Ctrl+C` 停止运行。

## -3- 测试示例

运行算术、官方 SDK 客户端和原始协议测试：

```bash
cargo test --locked
```

客户端使用 `server/discover`，然后在每个
请求的 `_meta`中发送版本和功能信息。不需要初始化握手。这些测试还会检查
`resultType`、列出缓存提示，并拒绝不受支持的协议版本。

### 准备 MCP Inspector 2.18.0

以下命令使用根据
[官方 Inspector 2.18.0 源码](https://github.com/modelcontextprotocol/inspector/tree/2.18.0).
构建的 CLI。如果你的软件包注册表中没有对应的 npm 软件包，请从源代码构建。
在另一个工具目录中运行：

```bash
set -e
git clone --branch 2.18.0 --depth 1 https://github.com/modelcontextprotocol/inspector.git
cd inspector
test "$(git rev-parse HEAD)" = "20660ba5501e9a2637f46301782fdb4c595cad7e"
cross_spawn="https://codeload.github.com/moxystudio/node-cross-spawn/tar.gz/f408280b07671b1c24d22c7282259016da80403a"
npm pkg set "overrides.cross-spawn=$cross_spawn" \
  overrides.shell-quote=1.8.4 overrides.minimatch=11.0.10
npm install --package-lock-only --ignore-scripts
npm ci --ignore-scripts
npm audit --audit-level=low
npm --prefix clients/cli ci --ignore-scripts
npm --prefix clients/cli run build
export INSPECTOR_CLI="$PWD/clients/cli/build/index.js"
```

在 PowerShell 中，请使用 [源码构建指南](../../../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/inspector/README.md#build-the-official-cli),
，然后设置 `$env:INSPECTOR_CLI = $inspector`。使用 `$env:INSPECTOR_CLI` 代替
，并将下面的 `"$INSPECTOR_CLI"` 每个行末的 `\` 替换为反引号。
运行 Inspector 命令前，请返回 Rust 示例目录。
Inspector 会过滤服务器的环境变量。如果要使用会话本地安装的 Rust
，请转发 `RUSTUP_HOME`, `CARGO_HOME`, `RUSTUP_TOOLCHAIN`，并通过重复使用
`CARGO_TARGET_DIR` 选项，在 `-e KEY=VALUE` 之前显式指定。 `--`.

Inspector 会启动它自己的服务器副本，因此无需让第 2 步中启动的服务器
继续运行。

运行以下命令以列出工具：

```bash
node "$INSPECTOR_CLI" --method tools/list --protocol-era modern \
  -- cargo run --quiet --locked
```

你应该会看到 `add` 工具及其 `a` 和 `b` 数值参数。

运行以下命令以调用该工具：

```bash
node "$INSPECTOR_CLI" --method tools/call --tool-name add --tool-arg a=1 b=2 \
  --protocol-era modern -- cargo run --quiet --locked
```

返回的工具内容应包含 `3` ，并表明没有工具错误。

Inspector 显示的是工具内容，而非完整的线路封装。原始
协议测试会单独验证 `resultType: "complete"`。
`--protocol-era modern` 选项用于选择基于发现的协议。

## 你学到了什么

通过 stdio 暴露一个类型化的计算器工具，并使用
自包含的 MCP 请求发现该工具。

## 故障排除

如果 Inspector 无法启动服务器，请检查是否已安装 Rust 和 Cargo，
并确认在此目录中运行 `cargo build --locked` 能够成功。

## 检查理解情况

Inspector 是否需要第 2 步中的服务器持续运行？不需要。所示的
Inspector 命令会启动它们自己的服务器。

## 总结

Inspector 会启动服务器，并通过 stdio 调用其加法工具。

## 下一步

继续学习 [你的第一个客户端](../../../02-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免责声明**：
本文件由 AI 翻译服务 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻译完成。尽管我们力求准确，但请注意，自动翻译可能包含错误或不准确之处。原始语言版文件应视为权威来源。对于重要信息，建议使用专业人工翻译。我们对因使用本翻译而产生的任何误解或误释不承担责任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->