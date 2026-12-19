# 📘 作业解答：为你的计算器 MCP 服务器添加平方根工具

本课面向 [MCP 规范 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

请先完成 [Foundry Toolkit 练习](../README.md) 。Python
代码片段扩展了一个计算器服务器；添加启动代码块之前，它还不是一个完整的应用程序
。

## 学习目标

注册一个平方根工具并处理负数输入。

## 先决条件

使用 Python 3.13.17 和以下环境说明中的环境：
[Python 计算器设置](../../samples/python/README.md).

## 概述
在本次作业中，你通过添加一个用于计算数字平方根的新工具，增强了计算器 MCP 服务器。这样一来，你的 AI 代理就可以使用自然语言提示处理更高级的数学查询，例如“16 的平方根是多少？”或“计算 √49”。

## 🛠️ 实现平方根工具
要添加此功能，你需要在 server.py 文件中定义一个新的工具函数。实现如下：

```python
"""
Sample MCP Calculator Server implementation in Python.

This module demonstrates how to create a simple MCP server with calculator tools
that can perform basic arithmetic operations (add, subtract, multiply, divide).
"""

from mcp.server import MCPServer
from mcp.server.mcpserver.exceptions import ToolError
import math

server = MCPServer("calculator")

@server.tool()
def add(a: float, b: float) -> float:
    """Add two numbers together and return the result."""
    return a + b

@server.tool()
def subtract(a: float, b: float) -> float:
    """Subtract b from a and return the result."""
    return a - b

@server.tool()
def multiply(a: float, b: float) -> float:
    """Multiply two numbers together and return the result."""
    return a * b

@server.tool()
def divide(a: float, b: float) -> float:
    """
    Divide a by b and return the result.

    Raises:
        ToolError: If b is zero
    """
    if b == 0:
        raise ToolError("Cannot divide by zero")
    return a / b

@server.tool()
def sqrt(a: float) -> float:
    """
    Return the square root of a.

    Raises:
        ToolError: If a is negative.
    """
    if a < 0:
        raise ToolError("Cannot compute the square root of a negative number.")
    return math.sqrt(a)
```

要将此示例作为 stdio 服务器运行，请将代码保存为 `server.py` 并添加：

```python
if __name__ == "__main__":
    server.run()
```

使用 [Python 计算器设置](../../samples/python/README.md) 来创建
虚拟环境并安装固定版本的 SDK。启动 `python server.py` ，从
包含该文件的目录中启动。它会等待 MCP 客户端通过标准
输入；它不会打开网页。

## 🔍 工作原理

- **导入 `math` 模块**: 要执行基本算术之外的数学运算，Python 提供了内置的 `math` 模块。该模块包含各种数学函数和常量。通过导入 `import math`，你可以使用诸如 `math.sqrt()`这样的函数，它可以计算一个数的平方根。
- <strong>函数定义</strong>: 这个 `@server.tool()` 装饰器会将 `sqrt` 函数注册为 AI 代理可以使用的工具。
- <strong>输入参数</strong>: 该函数接受一个参数 `a` ，其类型为 `float`.
- <strong>错误处理</strong>: 如果 `a` 为负数，函数会引发 `ToolError`
  ，而不是使用不受支持的值调用 `math.sqrt()` 。检查客户端中的
  工具结果，查看它如何呈现该错误。
- <strong>返回值</strong>: 对于非负输入，函数会返回 `a` 的平方根，使用的是 Python 内置的 `math.sqrt()` 方法。

## 🔄 重启服务器
添加新的 `sqrt` 工具后，务必重启 MCP 服务器，以确保代理能够识别并使用新添加的功能。

## 💬 用于测试新工具的示例提示
你可以使用以下自然语言提示测试平方根功能：

- “25 的平方根是多少？”
- “计算 81 的平方根。”
- “求 0 的平方根。”
- “2.25 的平方根是多少？”

代理可能会选择调用 `sqrt`；检查工具调用详情进行确认。
例如， `sqrt(25)` 会返回 `5.0`；输入负数则会引发 `ToolError`.

## 故障排除

如果客户端看不到 `sqrt`，请在保存更改后重启服务器
并检查客户端是否启动了更新后的 `server.py`.

## 检查你的理解

如果 `sqrt` 接收到负数，会发生什么？它会引发 `ToolError`
，而不是返回数值结果。

## ✅ 总结
完成本次作业后，你已经：

- 为计算器 MCP 服务器添加了新的 `sqrt` 工具。
- 让 AI 代理能够通过自然语言提示处理平方根计算。
- 练习了添加新工具并重启服务器，以集成其他功能。

你可以继续尝试添加更多数学工具，例如乘方或对数函数，进一步增强代理的能力!

## 接下来

返回 [Foundry Toolkit 课程](../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免责声明**：
本文件由 AI 翻译服务 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻译完成。尽管我们力求准确，但请注意，自动翻译可能包含错误或不准确之处。原始语言版文件应视为权威来源。对于重要信息，建议使用专业人工翻译。我们对因使用本翻译而产生的任何误解或误释不承担责任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->