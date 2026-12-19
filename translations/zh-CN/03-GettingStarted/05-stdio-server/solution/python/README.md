# 低级别 Python 标准输入/输出服务器

本课程面向 [MCP 规范 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

了解一个通过标准输入和输出处理 MCP 工具请求的服务器。
宿主会将服务器作为子进程启动，并交换 JSON-RPC 消息
(结构化请求和响应) 通过这些流传输。

## 你将学到

使用低级别处理器列出工具并验证调用。

## 先决条件

使用 CPython **3.13.17** 和 **mcp==2.3.0**.

## 设置并运行

在此目录中：

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python server.py
```

在 macOS 或 Linux 上，使用以下命令激活 `source .venv/bin/activate`.
服务器会等待标准输入。使用此环境中的以下内容连接现代 MCP 宿主：
Python 可执行文件以及 `server.py`.
请将诊断输出保留在标准错误中：标准输出仅承载 JSON-RPC。
服务器会将提供的名称和数字记录到标准错误中。请使用非敏感的
示例值，并在分享日志前检查日志。

## 学习内容

低级别的 `Server` 接收 `on_list_tools` 和 `on_call_tool` 处理器，而非旧式装饰器。它会公开
，而非旧式装饰器。它会公开 `add`, `multiply`, `get_greeting`，以及
`get_server_info`。不同于 `MCPServer`，低级别处理器必须验证
参数；本示例会根据其公布的 JSON Schema 验证每次调用。
该架构描述预期的参数名称和类型。
无效参数和未知工具会产生明确的错误结果。
例如，调用 `add` 并传入 `{"a": 5, "b": 3}` 会返回文本 `8`.

运行 [共享 Python 测试](../../../tests/python/README.md) ，从
仓库根目录运行。测试会发现实际的子进程，调用每个工具，并
检查现代结果元数据和不支持的版本错误。

源码模式： [官方低级别服务器指南](https://py.sdk.modelcontextprotocol.io/advanced/low-level-server/).

## 试用服务器

安装共享测试依赖后，在仓库
根目录的同一 Python 环境中运行以下命令：

```sh
python -m pytest -q 03-GettingStarted/tests/python/test_protocol.py -k 05-stdio-server
```

所选测试应该会通过。测试会启动自己的服务器子进程，因此
完成后，请在第一个终端中停止服务器。

## 故障排除

如果导入失败，请激活包含示例和共享
测试依赖的环境。如果在 Windows 上发现过程超时，请尝试在
`PYTHONUNBUFFERED=1` 测试终端中设置，然后重新运行命令。
在 PowerShell 中，使用以下命令设置 `$env:PYTHONUNBUFFERED = "1"`.

## 检查理解情况

这个低级别处理器必须如何处理工具参数？在运行工具之前，根据
公布的架构验证参数。

## 总结

服务器会验证工具输入，并通过标准输入/输出交换 MCP 消息。

## 接下来

继续学习 [Streamable HTTP](../../../06-http-streaming/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免责声明**：
本文件由 AI 翻译服务 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻译完成。尽管我们力求准确，但请注意，自动翻译可能包含错误或不准确之处。原始语言版文件应视为权威来源。对于重要信息，建议使用专业人工翻译。我们对因使用本翻译而产生的任何误解或误释不承担责任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->