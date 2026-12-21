# 📘 作業解答：為你的 Calculator MCP 伺服器新增平方根工具

本課程以 [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

請先完成 [Foundry Toolkit 練習](../README.md) 。以下 Python
程式碼片段會擴充計算機伺服器；加入啟動區塊後，才會成為完整的應用程式
。

## 你將學到甚麼

註冊平方根工具，並處理負數輸入。

## 先決條件

使用 Python 3.13.17，以及
[Python 計算機設定](../../samples/python/README.md).

## 概覽
在這份作業中，你會透過新增一個計算數字平方根的工具，擴充你的計算機 MCP 伺服器。新增此工具後，你的 AI 代理程式便能使用自然語言提示，處理更進階的數學查詢，例如「16 的平方根是多少？」或「計算 √49」。

## 🛠️ 實作平方根工具
若要加入這項功能，你需要在 server.py 檔案中定義一個新的工具函式。實作方式如下：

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

若要將此範例作為 stdio 伺服器執行，請將程式碼儲存為 `server.py` ，然後加入：

```python
if __name__ == "__main__":
    server.run()
```

使用 [Python 計算機設定](../../samples/python/README.md) 建立
虛擬環境並安裝指定版本的 SDK。從 `python server.py` 執行
包含該檔案的目錄。它會等待 MCP 用戶端透過標準
輸入連線；不會開啟網頁。

## 🔍 運作原理

- **匯入 `math` 模組**: 若要進行基本算術以外的數學運算，Python 提供了內置的 `math` 模組。此模組包含各種數學函式和常數。透過匯入 `import math`，你便可使用例如 `math.sqrt()`等函式來計算數字的平方根。
- <strong>函式定義</strong>: 此 `@server.tool()` 裝飾器會將 `sqrt` 函式註冊為 AI 代理程式可使用的工具。
- <strong>輸入參數</strong>: 函式接受一個參數 `a` ，其類型為 `float`.
- <strong>錯誤處理</strong>: 若 `a` 為負數，函式會引發 `ToolError`
  ，而不會以不受支援的值呼叫 `math.sqrt()` 。請檢視用戶端中的
  工具結果，了解它如何顯示錯誤。
- <strong>傳回值</strong>: 若輸入值為非負數，函式會傳回 `a` 的平方根，並使用 Python 內置的 `math.sqrt()` 方法。

## 🔄 重新啟動伺服器
新增 `sqrt` 工具後，務必重新啟動 MCP 伺服器，確保代理程式能識別並使用新增的功能。

## 💬 測試新工具的範例提示
以下是一些可用來測試平方根功能的自然語言提示：

- 「25 的平方根是多少？」
- 「計算 81 的平方根。」
- 「找出 0 的平方根。」
- 「2.25 的平方根是多少？」

代理程式可能會選擇呼叫 `sqrt`；請檢查工具呼叫詳細資料以確認。
例如， `sqrt(25)` 會傳回 `5.0`；負數輸入則會引發 `ToolError`.

## 疑難排解

如果用戶端看不到 `sqrt`，請在儲存變更後重新啟動伺服器
，並確認用戶端啟動的是已更新的 `server.py`.

## 檢查你的理解

如果 `sqrt` 收到負數會怎樣？它會引發 `ToolError`
，而不會傳回數值結果。

## ✅ 摘要
完成這份作業後，你已：

- 為計算機 MCP 伺服器新增 `sqrt` 工具。
- 讓 AI 代理程式能透過自然語言提示處理平方根計算。
- 練習新增工具並重新啟動伺服器，以整合更多功能。

你可以繼續嘗試加入其他數學工具，例如乘冪或對數函式，進一步提升代理程式的能力!

## 下一步

返回 [Foundry Toolkit 課程](../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件由 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻譯而成。雖然我們致力於確保準確性，但請注意，機器自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議進行專業人工翻譯。我們不對因使用本翻譯而產生的任何誤解或誤釋承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->