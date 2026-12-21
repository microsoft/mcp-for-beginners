# 📘 Assignment Solution: How to Add Square Root Tool to Your Calculator MCP Server

Dis lesson na for [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

First complete di [Foundry Toolkit exercise](../README.md) . Di Python
fragment wey dey below go add more things to calculator server; e no be complete application
until you add startup block.

## Wetin you go learn

Register square-root tool and handle negative inputs.

## Wetin you need first

Use Python 3.13.17 and di environment wey dem describe for di
[Python calculator setup](../../samples/python/README.md).

## Overview
For dis assignment, you don improve your calculator MCP server by adding new tool wey dey calculate square root of number. Dis addition go allow your AI agent handle more advanced maths questions, like "Wetin be square root of 16?" or "Calculate √49," with natural language prompts.

## 🛠️ How to Add Square Root Tool
To add dis functionality, you define new tool function inside your server.py file. Na so e be:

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

To run dis example as stdio server, save di code as `server.py` and add:

```python
if __name__ == "__main__":
    server.run()
```

Use di [Python calculator setup](../../samples/python/README.md) to create
virtual environment and install di pinned SDK. Start `python server.py` from
di directory wey contain your file. E dey wait for MCP client for standard
input; e no dey open web page.

## 🔍 How E Dey Work

- **Import di `math` module**: To do maths operations wey pass basic arithmetic, Python get built-in `math` module. Dis module get different maths functions and constants. When you import am with `import math`, you go fit use functions like `math.sqrt()`, wey dey calculate square root of number.
- **How to Define Function**: Di `@server.tool()` decorator dey register di `sqrt` function as tool wey your AI agent fit use.
- **Input Parameter**: Di function dey accept one argument `a` wey get type `float`.
- **Error Handling**: If `a` negative, di function dey raise `ToolError`
  instead of calling `math.sqrt()` with value wey e no support. Check di
  tool result for your client to see how e show di error.
- **Wetin E Return**: For inputs wey no be negative, di function dey return square root of `a` using Python built-in `math.sqrt()` method.

## 🔄 Restart di Server
After you add di new `sqrt` tool, you need restart your MCP server so di agent go recognize and fit use di new functionality.

## 💬 Example Prompts to Test di New Tool
You fit use these natural language prompts to test di square root functionality:

- "Wetin be square root of 25?"
- "Calculate square root of 81."
- "Find square root of 0."
- "Wetin be square root of 2.25?"

Di agent fit choose to call `sqrt`; check di details of di tool call to confirm.
For example, `sqrt(25)` dey return `5.0`; negative input dey raise `ToolError`.

## How to Solve Problems

If di client no dey see `sqrt`, restart di server after you save your changes
and check say di client dey start di updated `server.py`.

## Check wetin you don understand

Wetin go happen if `sqrt` receive negative number? E go raise `ToolError`
instead of returning number result.

## ✅ Summary
When you finish dis assignment, you don:

- Add new `sqrt` tool to your calculator MCP server.
- Make your AI agent fit handle square root calculations with natural language prompts.
- Practice how to add new tools and restart di server to add more functionality.

Feel free to try adding more maths tools, like exponentiation or logarithmic functions, to keep improving wetin your agent fit do!

## Wetin come next

Go back to di [Foundry Toolkit lesson](../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dis document don translate wit AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). Even tho we dey try make am correct, abeg make you know say automated translation fit get errors or mistakes. Di original document for dia own language na im be di correct source. For important info, make person wey sabi human translation do am. We no go responsible for any misunderstanding or wrong understanding wey fit happen because of dis translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->