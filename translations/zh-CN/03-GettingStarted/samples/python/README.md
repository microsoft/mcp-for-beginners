# Python 计算器 MCP 示例

本课程面向 [MCP 规范 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
使用 CPython **3.13.17** 和 **mcp==2.3.0**.

此可选示例配合 [你的第一个服务器](../../01-first-server/README.md).
它通过本地 stdio 连接提供四种算术工具；它不
需要 AI 服务或 API 密钥。

## 你将学到什么

运行本地计算器，并了解它如何报告无效除法。

## 前提条件

阅读上面关于第一个服务器的课程，并使用 CPython 3.13.17 和 MCP
Python SDK。

## 设置并运行

在此目录中运行：

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python mcp_calculator_server.py
```

在 macOS 或 Linux 上，使用以下命令激活 `source .venv/bin/activate`.
服务器会等待从 stdin 接收 JSON-RPC。使用此环境中的 Python 可执行文件和
脚本的绝对路径来配置现代 MCP 主机。
进程等待客户端连接而不是显示网页是正常的。
按 Ctrl+C 停止它。

## 你将学到并验证的内容

SDK 会为以下工具生成架构： `add`, `subtract`, `multiply`，以及 `divide`.
每个架构都描述了工具所需的输入。stdio 表示客户端和
服务器通过标准输入和标准输出进行通信。
除数为零时会产生 `isError: true`；它不是一个看起来像成功结果的字符串。
此示例使用 SDK 原生的发现和元数据功能，而不是自定义流
封装器来注入版本信息或改写错误响应。

在仓库根目录中运行：

```powershell
python -m pip install -r 03-GettingStarted/tests/python/requirements.txt
python -m pytest -q 03-GettingStarted/tests/python 03-GettingStarted/samples/python
```

请参阅 [共享测试矩阵](../../tests/python/README.md) 了解线路覆盖情况
和限制。 `test_calculator.py` 也可以独立使用 pytest 运行。

## 故障排除

如果 Python 无法导入 `mcp`，请激活虚拟环境并在此示例目录中安装
`requirements.txt` 。如果缺少 `pytest` ，请安装
上面列出的测试依赖项。主机应将服务器作为 stdio
子进程启动，而不是连接到 HTTP 端口。

源码示例： [官方 SDK 工具](https://py.sdk.modelcontextprotocol.io/servers/tools/).

## 检查你是否理解

除数为零时会发生什么？该工具会返回错误结果。

## 总结

本地服务器提供四种算术工具，并拒绝除数为零的运算。

## 接下来

继续学习 [你的第一个客户端](../../02-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免责声明**：
本文件由 AI 翻译服务 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻译完成。尽管我们力求准确，但请注意，自动翻译可能包含错误或不准确之处。原始语言版文件应视为权威来源。对于重要信息，建议使用专业人工翻译。我们对因使用本翻译而产生的任何误解或误释不承担责任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->