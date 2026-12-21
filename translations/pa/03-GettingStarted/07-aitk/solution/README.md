# 📘 ਅਸਾਈਨਮੈਂਟ ਹੱਲ: ਵਰਗਮੂਲ ਟੂਲ ਨਾਲ ਆਪਣਾ ਕੈਲਕੁਲੇਟਰ MCP ਸਰਵਰ ਵਿਸਤਾਰੋ

ਇਹ ਪਾਠ ਇਸ ਨੂੰ ਨਿਸ਼ਾਨਾ ਬਣਾਉਂਦਾ ਹੈ [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

ਪਹਿਲਾਂ ਪੂਰਾ ਕਰੋ [Foundry Toolkit ਅਭਿਆਸ](../README.md) ਪਹਿਲਾਂ। Python
ਹੇਠਾਂ ਦਿੱਤਾ ਫ੍ਰੈਗਮੈਂਟ ਇੱਕ ਕੈਲਕੁਲੇਟਰ ਸਰਵਰ ਦਾ ਵਿਸਤਾਰ ਕਰਦਾ ਹੈ; startup block ਜੋੜਨ ਤੱਕ ਇਹ ਪੂਰੀ ਐਪਲੀਕੇਸ਼ਨ ਨਹੀਂ ਹੈ
ਜਦੋਂ ਤੱਕ ਤੁਸੀਂ startup block ਨਹੀਂ ਜੋੜਦੇ।

## ਤੁਸੀਂ ਕੀ ਸਿੱਖੋਗੇ

ਵਰਗਮੂਲ ਟੂਲ ਰਜਿਸਟਰ ਕਰੋ ਅਤੇ ਨਕਾਰਾਤਮਕ ਇਨਪੁੱਟਾਂ ਨੂੰ ਸੰਭਾਲੋ।

## ਪੂਰਵ-ਲੋੜਾਂ

Python 3.13.17 ਅਤੇ ਵਿੱਚ ਦੱਸਿਆ ਵਾਤਾਵਰਣ ਵਰਤੋ
[Python ਕੈਲਕੁਲੇਟਰ ਸੈੱਟਅੱਪ](../../samples/python/README.md).

## ਸੰਖੇਪ ਜਾਣਕਾਰੀ
ਇਸ ਅਸਾਈਨਮੈਂਟ ਵਿੱਚ, ਤੁਸੀਂ ਇੱਕ ਨਵਾਂ ਟੂਲ ਜੋੜ ਕੇ ਆਪਣੇ ਕੈਲਕੁਲੇਟਰ MCP ਸਰਵਰ ਨੂੰ ਬਿਹਤਰ ਬਣਾਇਆ, ਜੋ ਕਿਸੇ ਸੰਖਿਆ ਦਾ ਵਰਗਮੂਲ ਕੱਢਦਾ ਹੈ। ਇਸ ਜੋੜ ਨਾਲ ਤੁਹਾਡਾ AI ਏਜੰਟ ਕੁਦਰਤੀ ਭਾਸ਼ਾ ਦੇ ਪ੍ਰੌਮਪਟਾਂ ਦੀ ਵਰਤੋਂ ਕਰਕੇ ਹੋਰ ਉੱਨਤ ਗਣਿਤਕ ਸਵਾਲਾਂ, ਜਿਵੇਂ ਕਿ "16 ਦਾ ਵਰਗਮੂਲ ਕੀ ਹੈ?" ਜਾਂ "√49 ਦੀ ਗਣਨਾ ਕਰੋ," ਨੂੰ ਸੰਭਾਲ ਸਕਦਾ ਹੈ।

## 🛠️ ਵਰਗਮੂਲ ਟੂਲ ਲਾਗੂ ਕਰਨਾ
ਇਹ ਕਾਰਜਸ਼ੀਲਤਾ ਜੋੜਨ ਲਈ, ਤੁਸੀਂ ਆਪਣੀ server.py ਫਾਈਲ ਵਿੱਚ ਇੱਕ ਨਵਾਂ ਟੂਲ ਫੰਕਸ਼ਨ ਪਰਿਭਾਸ਼ਿਤ ਕੀਤਾ। ਇਸ ਦੀ ਲਾਗੂਕਰਨ ਇਹ ਹੈ:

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

ਇਸ ਉਦਾਹਰਨ ਨੂੰ stdio ਸਰਵਰ ਵਜੋਂ ਚਲਾਉਣ ਲਈ, ਕੋਡ ਨੂੰ ਇਸ ਨਾਮ ਨਾਲ ਸੰਭਾਲੋ `server.py` ਅਤੇ ਇਹ ਜੋੜੋ:

```python
if __name__ == "__main__":
    server.run()
```

ਵਰਤੋ [Python ਕੈਲਕੁਲੇਟਰ ਸੈੱਟਅੱਪ](../../samples/python/README.md) ਬਣਾਉਣ ਲਈ
ਵਰਚੁਅਲ ਵਾਤਾਵਰਣ ਅਤੇ ਪਿੰਨ ਕੀਤਾ SDK ਇੰਸਟਾਲ ਕਰੋ। ਸ਼ੁਰੂ ਕਰੋ `python server.py` ਤੋਂ
ਉਹ ਡਾਇਰੈਕਟਰੀ ਜਿਸ ਵਿੱਚ ਤੁਹਾਡੀ ਫਾਈਲ ਹੈ। ਇਹ ਸਟੈਂਡਰਡ ਉੱਤੇ MCP ਕਲਾਇੰਟ ਦੀ ਉਡੀਕ ਕਰਦਾ ਹੈ
ਇਨਪੁੱਟ; ਇਹ ਵੈੱਬ ਪੇਜ ਨਹੀਂ ਖੋਲ੍ਹਦਾ।

## 🔍 ਇਹ ਕਿਵੇਂ ਕੰਮ ਕਰਦਾ ਹੈ

- **ਇੰਪੋਰਟ ਕਰੋ `math` ਮੋਡੀਊਲ**: ਬੁਨਿਆਦੀ ਅੰਕਗਣਿਤ ਤੋਂ ਅੱਗੇ ਦੀਆਂ ਗਣਿਤਕ ਕਾਰਵਾਈਆਂ ਕਰਨ ਲਈ, Python ਵਿੱਚ ਬਿਲਟ-ਇਨ `math` ਮੋਡੀਊਲ ਉਪਲਬਧ ਹੈ। ਇਸ ਮੋਡੀਊਲ ਵਿੱਚ ਕਈ ਗਣਿਤਕ ਫੰਕਸ਼ਨ ਅਤੇ ਸਥਿਰਾਂਕ ਸ਼ਾਮਲ ਹਨ। ਇਸਨੂੰ ਇੰਪੋਰਟ ਕਰਕੇ `import math`ਤੁਸੀਂ ਇਹੋ ਜਿਹੇ ਫੰਕਸ਼ਨਾਂ ਤੱਕ ਪਹੁੰਚ ਪ੍ਰਾਪਤ ਕਰਦੇ ਹੋ, ਜਿਵੇਂ `math.sqrt()`ਜੋ ਕਿਸੇ ਸੰਖਿਆ ਦਾ ਵਰਗਮੂਲ ਕੱਢਦਾ ਹੈ।
- **ਫੰਕਸ਼ਨ ਦੀ ਪਰਿਭਾਸ਼ਾ**: ਇਹ `@server.tool()` ਡੈਕੋਰੇਟਰ `sqrt` ਫੰਕਸ਼ਨ ਨੂੰ ਤੁਹਾਡੇ AI ਏਜੰਟ ਲਈ ਉਪਲਬਧ ਟੂਲ ਵਜੋਂ ਰਜਿਸਟਰ ਕਰਦਾ ਹੈ।
- **ਇਨਪੁੱਟ ਪੈਰਾਮੀਟਰ**: ਫੰਕਸ਼ਨ ਇੱਕ ਇਕੱਲੀ ਆਰਗੂਮੈਂਟ ਸਵੀਕਾਰ ਕਰਦਾ ਹੈ `a` ਕਿਸਮ ਦਾ `float`.
- **ਗਲਤੀ ਸੰਭਾਲਣਾ**: ਜੇਕਰ `a` ਨਕਾਰਾਤਮਕ ਹੈ, ਤਾਂ ਫੰਕਸ਼ਨ ਇੱਕ `ToolError`
  ਨਿਰਧਾਰਤ ਮੁੱਲ ਨਾਲ `math.sqrt()` ਨੂੰ ਕਾਲ ਕਰਨ ਦੀ ਬਜਾਏ ਉਠਾਉਂਦਾ ਹੈ। ਇਹ ਦੇਖਣ ਲਈ ਆਪਣੇ ਕਲਾਇੰਟ ਵਿੱਚ
  ਟੂਲ ਦਾ ਨਤੀਜਾ ਵੇਖੋ ਕਿ ਇਹ ਗਲਤੀ ਨੂੰ ਕਿਵੇਂ ਦਰਸਾਉਂਦਾ ਹੈ।
- **ਵਾਪਸੀ ਮੁੱਲ**: ਗੈਰ-ਨਕਾਰਾਤਮਕ ਇਨਪੁੱਟਾਂ ਲਈ, ਫੰਕਸ਼ਨ ਇਸ ਦਾ ਵਰਗਮੂਲ ਵਾਪਸ ਕਰਦਾ ਹੈ `a` Python ਦੇ ਬਿਲਟ-ਇਨ `math.sqrt()` ਵਿਧੀ ਦੀ ਵਰਤੋਂ ਕਰਕੇ।

## 🔄 ਸਰਵਰ ਮੁੜ ਚਾਲੂ ਕਰਨਾ
ਨਵਾਂ ਜੋੜਨ ਤੋਂ ਬਾਅਦ `sqrt` ਟੂਲ, ਆਪਣੇ MCP ਸਰਵਰ ਨੂੰ ਮੁੜ ਚਾਲੂ ਕਰਨਾ ਜ਼ਰੂਰੀ ਹੈ ਤਾਂ ਜੋ ਇਹ ਯਕੀਨੀ ਬਣੇ ਕਿ ਏਜੰਟ ਨਵੀਂ ਜੋੜੀ ਗਈ ਕਾਰਜਸ਼ੀਲਤਾ ਨੂੰ ਪਛਾਣੇ ਅਤੇ ਵਰਤ ਸਕੇ।

## 💬 ਨਵੇਂ ਟੂਲ ਦੀ ਜਾਂਚ ਲਈ ਉਦਾਹਰਨ ਪ੍ਰੌਮਪਟ
ਇੱਥੇ ਕੁਝ ਕੁਦਰਤੀ ਭਾਸ਼ਾ ਵਾਲੇ ਪ੍ਰੌਮਪਟ ਹਨ, ਜਿਨ੍ਹਾਂ ਦੀ ਵਰਤੋਂ ਤੁਸੀਂ ਵਰਗਮੂਲ ਦੀ ਕਾਰਜਸ਼ੀਲਤਾ ਜਾਂਚਣ ਲਈ ਕਰ ਸਕਦੇ ਹੋ:

- "25 ਦਾ ਵਰਗਮੂਲ ਕੀ ਹੈ?"
- "81 ਦਾ ਵਰਗਮੂਲ ਕੱਢੋ।"
- "0 ਦਾ ਵਰਗਮੂਲ ਲੱਭੋ।"
- "2.25 ਦਾ ਵਰਗਮੂਲ ਕੀ ਹੈ?"

ਏਜੰਟ ਸ਼ਾਇਦ ਇਹ ਕਾਲ ਕਰੇ `sqrt`; ਜਾਂਚ ਕਰਨ ਲਈ ਟੂਲ-ਕਾਲ ਦੇ ਵੇਰਵੇ ਵੇਖੋ।
ਉਦਾਹਰਨ ਲਈ, `sqrt(25)` ਵਾਪਸ ਕਰਦਾ ਹੈ `5.0`; ਨਕਾਰਾਤਮਕ ਇਨਪੁੱਟ ਨਾਲ `ToolError`.

## ਸਮੱਸਿਆ-ਨਿਵਾਰਣ

ਜੇ ਕਲਾਇੰਟ ਨੂੰ ਨਜ਼ਰ ਨਾ ਆਵੇ `sqrt`, ਤਾਂ ਆਪਣੇ ਬਦਲਾਅ ਸੰਭਾਲਣ ਤੋਂ ਬਾਅਦ ਸਰਵਰ ਮੁੜ ਚਾਲੂ ਕਰੋ
ਅਤੇ ਜਾਂਚੋ ਕਿ ਕਲਾਇੰਟ ਅੱਪਡੇਟ ਕੀਤਾ ਹੋਇਆ `server.py`.

## ਆਪਣੀ ਸਮਝ ਜਾਂਚੋ

ਕੀ ਹੁੰਦਾ ਹੈ ਜੇ `sqrt` ਨੂੰ ਨਕਾਰਾਤਮਕ ਸੰਖਿਆ ਮਿਲਦੀ ਹੈ? ਇਹ `ToolError`
ਵਾਪਸ ਕਰਨ ਦੀ ਬਜਾਏ ਉਠਾਉਂਦਾ ਹੈ।

## ✅ ਸਾਰ
ਇਹ ਅਸਾਈਨਮੈਂਟ ਪੂਰੀ ਕਰਕੇ, ਤੁਸੀਂ:

- ਆਪਣੇ ਕੈਲਕੁਲੇਟਰ MCP ਸਰਵਰ ਨੂੰ ਇੱਕ ਨਵੇਂ `sqrt` ਟੂਲ ਨਾਲ ਵਿਸਤਾਰਿਆ।
- ਆਪਣੇ AI ਏਜੰਟ ਨੂੰ ਕੁਦਰਤੀ ਭਾਸ਼ਾ ਦੇ ਪ੍ਰੌਮਪਟਾਂ ਰਾਹੀਂ ਵਰਗਮੂਲ ਦੀ ਗਣਨਾ ਕਰਨ ਦੇ ਯੋਗ ਬਣਾਇਆ।
- ਨਵੀਂ ਕਾਰਜਸ਼ੀਲਤਾ ਜੋੜਨ ਲਈ ਨਵੇਂ ਟੂਲ ਸ਼ਾਮਲ ਕਰਨ ਅਤੇ ਸਰਵਰ ਮੁੜ ਚਾਲੂ ਕਰਨ ਦਾ ਅਭਿਆਸ ਕੀਤਾ।

ਹੋਰ ਗਣਿਤਕ ਟੂਲ, ਜਿਵੇਂ ਕਿ ਘਾਤ ਜਾਂ ਲਘੂਗਣਕੀ ਫੰਕਸ਼ਨ, ਜੋੜ ਕੇ ਹੋਰ ਪ੍ਰਯੋਗ ਕਰੋ ਅਤੇ ਆਪਣੇ ਏਜੰਟ ਦੀਆਂ ਸਮਰੱਥਾਵਾਂ ਨੂੰ ਵਧਾਉਂਦੇ ਰਹੋ!

## ਅੱਗੇ ਕੀ ਹੈ

ਵਾਪਸ ਜਾਓ [Foundry Toolkit ਪਾਠ](../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ਅਸਵੀਕਾਰੋਪਣ**:
ਇਸ ਦਸਤਾਵੇਜ਼ ਦਾ ਅਨੁਵਾਦ ਏਆਈ ਅਨੁਵਾਦ ਸੇਵਾ [Co-op Translator](https://github.com/Azure/co-op-translator) ਦੀ ਵਰਤੋਂ ਕਰਕੇ ਕੀਤਾ ਗਿਆ ਹੈ। ਜਦੋਂ ਕਿ ਅਸੀਂ ਸਹੀਤਾਵਾਂ ਲਈ ਯਤਨਸ਼ੀਲ ਹਾਂ, ਕਿਰਪਾ ਕਰਕੇ ਧਿਆਨ ਰੱਖੋ ਕਿ ਸਵੈਚਾਲਿਤ ਅਨੁਵਾਦਾਂ ਵਿੱਚ ਗਲਤੀਆਂ ਜਾਂ ਅਸਮੱਤਿਆਵਾਂ ਹੋ ਸਕਦੀਆਂ ਹਨ। ਮੂਲ ਦਸਤਾਵੇਜ਼ ਆਪਣੀ ਮੂਲ ਭਾਸ਼ਾ ਵਿੱਚ ਅਧਿਕਾਰਕ ਸਰੋਤ ਮੰਨਿਆ ਜਾਣਾ ਚਾਹੀਦਾ ਹੈ। ਜਰੂਰੀ ਜਾਣਕਾਰੀ ਲਈ, ਪੇਸ਼ੇਵਰ ਮਨੁੱਖੀ ਅਨੁਵਾਦ ਦੀ ਸਿਫ਼ਾਰਸ਼ ਕੀਤੀ ਜਾਂਦੀ ਹੈ। ਅਸੀਂ ਇਸ ਅਨੁਵਾਦ ਦੇ ਉਪਯੋਗ ਤੋਂ ਪੈਦਾ ਹੋਣ ਵਾਲੀਆਂ ਕਿਸੇ ਵੀ ਗਲਤਫਹਿਮੀਆਂ ਜਾਂ ਗਲਤ ਵਿਆਖਿਆਵਾਂ ਲਈ ਜਵਾਬਦੇਹ ਨਹੀਂ ਹਾਂ।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->