# 使用模式注册 Python 工具

本课程针对 [MCP 规范 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

运行一个低级别 Python 服务器，用于描述和验证工具参数。
模式描述预期的参数名称和类型。

## 学习内容

注册一个带模式的工具，并从 MCP 客户端调用它。

## 先决条件

使用 CPython **3.13.17** 和 **mcp==2.3.0**.

## 设置和运行

在此目录中运行：

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python client.py
```

在 macOS 或 Linux 上，使用 `source .venv/bin/activate`.
客户端会启动低级别 stdio 服务器并调用 `add(5, 3)`.
输出会列出 `add` 工具，结果内容包含 `8.0`.

## 学习内容

`tools/schema.py` 定义输入模型时使用 Pydantic（一种 Python 数据
验证库）；
`tools/add.py` 将模式与其处理程序配对。服务器会公布
完整的 `model_json_schema()` ，而不是手动重建一个有损的模式。
它会注册 SDK `on_*` 处理程序，并针对无效输入返回工具错误。

运行 [共享的 Python 测试](../../../tests/python/README.md) 在
仓库根目录中。它们会验证发现、有效和无效调用、列表
稳定性，以及客户端在此目录之外的执行情况。

源码模式： [官方低级别服务器指南](https://py.sdk.modelcontextprotocol.io/advanced/low-level-server/).

## 故障排除

如果 Python 无法导入 `mcp` 或 `pydantic`，请激活虚拟环境并
从此目录重新运行 `python -m pip install -r requirements.txt` 。

## 检查你是否理解

为什么要提供完整的输入模式？它会告知客户端工具
接受哪些参数，并支持验证。

## 总结

服务器会根据模式验证工具参数，并处理每次调用。

## 下一步

返回 [高级服务器课程](../../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免责声明**：
本文件由 AI 翻译服务 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻译完成。尽管我们力求准确，但请注意，自动翻译可能包含错误或不准确之处。原始语言版文件应视为权威来源。对于重要信息，建议使用专业人工翻译。我们对因使用本翻译而产生的任何误解或误释不承担责任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->