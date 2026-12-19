# 使用 Python 设计工具

> 本课程面向 [MCP 规范 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

构建一个订单台，其工具可供模型选择，并可由客户端
在信任它们之前进行检查。首先阅读 [课程概览](../../README.md) 。

## 先决条件和设置

使用 Python 3.13.17。在此目录中：

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

在 macOS/Linux 上，使用 `source .venv/bin/activate` 激活，而不是使用。
`requirements.txt` 固定 MCP SDK 2.3.0，以及 Pydantic 和 `jsonschema`
它解析出的版本，从而确保生成的架构以及
`tool_pins.json` 中的哈希值保持稳定。

## 运行

```powershell
python -W error demo.py
python pin_tools.py --check
```

此演示会在进程内连接到 `server.py` 和 `untrusted_server.py` 并打印
一份 JSON 报告。将它与 [预期输出](../../README.md#run-the-lab).
固定版本检查会打印 `All 4 tool definitions match their pins.` 并以
代码 0 退出。如果任何工具定义或工具顺序发生变化，则会以代码 1 退出。

例如，若要通过 MCP Inspector 使用 stdio 运行订单台，请执行：

```powershell
python server.py
```

如果你有意更改工具的名称、标题、描述、架构或注释，
请检查新的定义，然后运行 `python pin_tools.py` 以重写
`tool_pins.json`.

## 验证

```powershell
python -W error -m unittest -v test_tool_design
```

预计 37 项测试全部通过。大多数测试直接连接到进程内服务器。其中一项
会启动 `server.py` 两次，作为 stdio 子进程，以检查工具列表在重启后是否
相同。网络测试会阻止 DNS 查找、非环回
套接字连接和 URL 获取，同时检查远程 `$ref` 值。

如果你已 `pytest` 安装，它会运行相同的测试套件：

```powershell
python -m pytest -q test_tool_design.py
```

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免责声明**：
本文件由 AI 翻译服务 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻译完成。尽管我们力求准确，但请注意，自动翻译可能包含错误或不准确之处。原始语言版文件应视为权威来源。对于重要信息，建议使用专业人工翻译。我们对因使用本翻译而产生的任何误解或误释不承担责任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->