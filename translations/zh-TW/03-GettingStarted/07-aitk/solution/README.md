# 📘 作業解答：為計算機 MCP 伺服器擴充平方根工具

本課程適用於 [MCP 規格 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

請先完成 [Foundry Toolkit 練習](../README.md) 。Python
程式碼片段會擴充計算機伺服器；加入啟動區塊前，它並不是完整的應用程式
。

## 你將學到什麼

註冊平方根工具並處理負數輸入。

## 先決條件

請使用 Python 3.13.17，並參閱
[Python 計算機設定](../../samples/python/README.md).

## 概觀
在這項作業中，你透過新增一個計算數字平方根的工具，強化了計算機 MCP 伺服器。新增這項功能後，AI 代理程式便能使用自然語言提示處理更進階的數學問題，例如「16 的平方根是多少？」或「計算 √49」。

## 🛠️ 實作平方根工具
若要新增這項功能，你需要在 server.py 檔案中定義新的工具函式。實作方式如下：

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

若要將此範例作為 stdio 伺服器執行，請將程式碼儲存為 `server.py` ，並加入：

```python
if __name__ == "__main__":
    server.run()
```

請使用 [Python 計算機設定](../../samples/python/README.md) 來建立
虛擬環境並安裝指定版本的 SDK。請從 `python server.py` 開始
所在的目錄執行。它會等待 MCP 用戶端透過標準
輸入傳送資料；它不會開啟網頁。

## 🔍 運作方式

- **匯入 `math` 模組**: 若要執行基本算術以外的數學運算，Python 提供內建的 `math` 模組。此模組包含各種數學函式和常數。透過匯入 `import math`，你就能使用例如 `math.sqrt()`這類可計算數字平方根的函式。
- <strong>函式定義</strong>: 此 `@server.tool()` 裝飾器會將 `sqrt` 函式註冊為 AI 代理程式可使用的工具。
- <strong>輸入參數</strong>: 此函式接受一個引數 `a` ，其型別為 `float`.
- <strong>錯誤處理</strong>: 若 `a` 為負數，函式會引發 `ToolError`
  ，而不會呼叫 `math.sqrt()` 並傳入不支援的值。請檢視
  用戶端中的工具結果，查看錯誤的呈現方式。
- <strong>傳回值</strong>: 輸入值為非負數時，函式會傳回 `a` 的平方根，並使用 Python 內建的 `math.sqrt()` 方法計算。

## 🔄 重新啟動伺服器
新增 `sqrt` 工具後，務必重新啟動 MCP 伺服器，確保代理程式能辨識並使用新加入的功能。

## 💬 測試新工具的範例提示
你可以使用以下自然語言提示來測試平方根功能：

- 「25 的平方根是多少？」
- 「計算 81 的平方根。」
- 「找出 0 的平方根。」
- 「2.25 的平方根是多少？」

代理程式可能會選擇呼叫 `sqrt`；請檢視工具呼叫的詳細資訊進行確認。
例如， `sqrt(25)` 會傳回 `5.0`；輸入負數則會引發 `ToolError`.

## 疑難排解

如果用戶端看不到 `sqrt`，請在儲存變更後重新啟動伺服器
，並確認用戶端啟動的是更新後的 `server.py`.

## 確認你是否理解

如果 `sqrt` 收到負數會怎麼樣？它會引發 `ToolError`
，而不是傳回數值結果。

## ✅ 摘要
完成這項作業後，你已：

- 為計算機 MCP 伺服器新增了 `sqrt` 工具。
- 讓 AI 代理程式能透過自然語言提示處理平方根計算。
- 練習新增工具並重新啟動伺服器，以整合更多功能。

你可以繼續嘗試新增其他數學工具，例如乘冪或對數函式，進一步擴展代理程式的能力!

## 接下來

返回 [Foundry Toolkit 課程](../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
此文件已使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們努力追求準確性，但請注意自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應視為權威來源。對於關鍵資訊，建議採用專業人工翻譯。我們不對因使用此翻譯所產生的任何誤解或誤譯承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->