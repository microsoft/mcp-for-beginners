
# 📘 Assignment Solution: Extending Your Calculator MCP Server with a Square Root Tool

This lesson targets [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Complete the [Foundry Toolkit exercise](../README.md) first. The Python
fragment below extends a calculator server; it isn't a complete application
until you add a startup block.

## What you'll learn

Register a square-root tool and handle negative inputs.

## Prerequisites

Use Python 3.13.17 and the environment described in the
[Python calculator setup](../../samples/python/README.md).

## Overview
In this assignment, you enhanced your calculator MCP server by adding a new tool that calculates the square root of a number. This addition allows your AI agent to handle more advanced mathematical queries, such as "What is the square root of 16?" or "Calculate √49," using natural language prompts.

## 🛠️ Implementing the Square Root Tool
To add this functionality, you defined a new tool function in your server.py file. Here's the implementation:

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

To run this example as a stdio server, save the code as `server.py` and add:

```python
if __name__ == "__main__":
    server.run()
```

Use the [Python calculator setup](../../samples/python/README.md) to create a
virtual environment and install the pinned SDK. Start `python server.py` from
the directory containing your file. It waits for an MCP client on standard
input; it doesn't open a web page.

## 🔍 How It Works

- **Import the `math` module**: To perform mathematical operations beyond basic arithmetic, Python provides the built-in `math` module. This module includes a variety of mathematical functions and constants. By importing it using `import math`, you gain access to functions like `math.sqrt()`, which computes the square root of a number.
- **Function Definition**: The `@server.tool()` decorator registers the `sqrt` function as a tool accessible by your AI agent.
- **Input Parameter**: The function accepts a single argument `a` of type `float`.
- **Error Handling**: If `a` is negative, the function raises a `ToolError`
  rather than calling `math.sqrt()` with an unsupported value. Inspect the
  tool result in your client to see how it presents the error.
- **Return Value**: For non-negative inputs, the function returns the square root of `a` using Python's built-in `math.sqrt()` method.

## 🔄 Restarting the Server
After adding the new `sqrt` tool, it's essential to restart your MCP server to ensure the agent recognizes and can utilize the newly added functionality.

## 💬 Example Prompts to Test the New Tool
Here are some natural language prompts you can use to test the square root functionality:

- "What is the square root of 25?"
- "Calculate the square root of 81."
- "Find the square root of 0."
- "What is the square root of 2.25?"

The agent may choose to invoke `sqrt`; inspect the tool-call details to check.
For example, `sqrt(25)` returns `5.0`; a negative input raises `ToolError`.

## Troubleshooting

If the client doesn't see `sqrt`, restart the server after saving your changes
and check that the client launches the updated `server.py`.

## Check your understanding

What happens if `sqrt` receives a negative number? It raises `ToolError`
instead of returning a numeric result.

## ✅ Summary
By completing this assignment, you've:

- Extended your calculator MCP server with a new `sqrt` tool.
- Enabled your AI agent to handle square root calculations through natural language prompts.
- Practiced adding new tools and restarting the server to integrate additional functionalities.

Feel free to experiment further by adding more mathematical tools, such as exponentiation or logarithmic functions, to continue enhancing your agent's capabilities!

## What's next

Return to the [Foundry Toolkit lesson](../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
This document has been translated using AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). While we strive for accuracy, please be aware that automated translations may contain errors or inaccuracies. The original document in its native language should be considered the authoritative source. For critical information, professional human translation is recommended. We are not liable for any misunderstandings or misinterpretations arising from the use of this translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->