# Python 中的无状态核心

本课程面向 [MCP 规范 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

学习发现、每次调用的元数据、显式句柄和跨副本
授权。运行 HTTP 模式前，请阅读 [课程和仅限本地的身份警告](../../README.md)
。

## 先决条件和设置

使用 Python 3.13.17。在此目录中创建并激活虚拟环境，
然后安装指定版本：

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

在 macOS/Linux 上，使用 `source .venv/bin/activate` 激活。
指定版本为 MCP SDK 2.3.0、Uvicorn 0.54.0 和 httpx2 2.17.0。
SDK 支持的最低版本为 2.0.0；本仓库的目标版本是 2.3.0。

## 运行

```powershell
python -W error client.py
```

预期能发现 `2026-07-28`，拒绝故意设置的不受支持的
版本 (`-32022`), `Cache hints: ttlMs=0, cacheScope=private`，以及
`Documents: guide`。两次 STDIO 调用都会报告副本 `stdio`.

对于 HTTP，请保持此服务器运行：

```powershell
python -W error server.py --http
```

在另一个使用相同环境的终端中：

```powershell
python -W error client.py --url http://127.0.0.1:8017/mcp
```

预期创建和续接操作使用不同的副本，此外还会 `Documents: guide`.
使用 Ctrl+C 停止服务器。

网关会立即转发响应块，包括订阅
确认。只有 `subscriptions/listen` 没有读取超时；普通
调用仍保留五秒的上游超时。下游流结束时，它会关闭上游响应
。请参阅 [课程 3.19](../../../19-subscriptions/README.md)
，了解变更事件和重新监听；本示例集的目录不会变化。
显式服务器版本提供了推荐的响应身份
元数据。该身份绝不会取代教学凭据。

## 验证

```powershell
python -W error ..\..\test_protocol.py -- python -W error server.py
npx --yes @modelcontextprotocol/inspector@2.18.0 --cli --protocol-era modern --transport stdio --method tools/list python server.py
npx --yes @modelcontextprotocol/inspector@2.18.0 --cli --protocol-era modern --transport stdio --method tools/call --tool-name create_basket python server.py
```

预期五项测试全部通过，并列出两个工具。测试会启动并停止各自的
服务器。API 来源信息和证据局限见 [课程](../../README.md#inspector-and-source-provenance).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免责声明**：
本文件由 AI 翻译服务 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻译完成。尽管我们力求准确，但请注意，自动翻译可能包含错误或不准确之处。原始语言版文件应视为权威来源。对于重要信息，建议使用专业人工翻译。我们对因使用本翻译而产生的任何误解或误释不承担责任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->