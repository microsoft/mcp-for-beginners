# Python 中的多轮往返输入

本课程面向 [MCP 规范 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

学习如何返回 `input_required`、保护状态、获取用户决策，并
使用精确的状态回显重试。阅读
[本课程的身份与重放边界](../../README.md#protect-continuation-state).

## 先决条件与设置

使用 Python 3.13.17。在此目录中：

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

在 macOS 上/Linux 上，使用以下命令激活 `source .venv/bin/activate` 代替。
固定版本为 MCP SDK 2.3.0、Uvicorn 0.54.0 和 httpx2 2.17.0。
SDK 支持的最低版本为 2.0.0；此示例使用更新的仓库目标版本。

## 运行

```powershell
python -W error client.py
```

预期 `input_required: original request has ended`。输入 `brief` 时
出现提示后，然后预期 `complete: brief note about MCP`。使用 `decline`
或 `cancel`重复操作；预期不会出现提示。客户端绝不会自动提供许可。

对于 HTTP，请保持此服务器运行：

```powershell
python -W error server.py --http
```

在另一个使用相同环境的终端中：

```powershell
python -W error client.py --url http://127.0.0.1:8018/mcp
```

交互方式相同。使用 Ctrl+C 停止服务器。

## 运行 URL 模式实验

`url_server.py` 会公开 `demo_forecast`，它会在
自己的环回页面上收集一个虚构的 API 密钥。 `url_client.py` 会显示确切的 URL，并在打开前征求同意
打开浏览器，但绝不自行获取该 URL，并重试原始调用
以获取结果。先阅读
[课程讲解](../../README.md#ask-in-the-browser-without-exposing-credentials)
。

```powershell
python -W error url_client.py
```

输入 `open`，以 `local-process`身份登录页面，然后输入一个类似于
`demo-key-12345`的密钥，再在终端中按 Enter。预期
`complete: Demo forecast for Seattle: mild and dry (made-up data). Your key stayed on the server.`
输入 `decline` 代替，以查看
`error: decline: the demo service isn't connected, so no forecast was fetched`.
添加 `--no-browser` ，以打印 URL 而不是打开浏览器。

对于 HTTP，保持 `python -W error url_server.py --http` 运行，然后运行：

```powershell
python -W error url_client.py --url http://127.0.0.1:8118/mcp
```

以 `local-alice`身份登录页面，这是此客户端发送的身份。

两个客户端都会拒绝自己不认识的 `resultType` ，而不会将其视为已完成；请参阅
，而不会将其视为已完成；请参阅
[在执行操作前检查 resultType](../../README.md#check-resulttype-before-you-act).

## 验证

```powershell
python -W error ..\..\test_protocol.py -- python -W error server.py
python -W error -m unittest -v test_url_mode test_result_type
npx --yes @modelcontextprotocol/inspector@2.18.0 --cli --protocol-era modern --transport stdio --method tools/list python server.py
```

预期五项协议测试全部通过， `Ran 27 tests` 其中 `OK` 用于 URL 模式
以及 `resultType` 测试，还有 `preview_note` 工具。
各自的服务器，并在每个 HTTP 服务器开始运行前等待其响应。
Inspector 会检查发现功能；SDK 客户端测试会测试完整的往返过程。
参阅 [API 源码与证据](../../README.md#source-provenance).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免责声明**：
本文件由 AI 翻译服务 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻译完成。尽管我们力求准确，但请注意，自动翻译可能包含错误或不准确之处。原始语言版文件应视为权威来源。对于重要信息，建议使用专业人工翻译。我们对因使用本翻译而产生的任何误解或误释不承担责任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->