# 📘 作業解答：為你的計算機 MCP 伺服器新增平方根工具

本課程針對 [MCP 規格 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

請先完成 [Foundry Toolkit 練習](../README.md) 以下的 Python
片段可擴充計算機伺服器；但在加入啟動區塊之前，
它並不是完整的應用程式。

## 你將學到的內容

註冊平方根工具，並處理負數輸入。

## 先決條件

使用 Python 3.13.17 及
[Python 計算機設定](../../samples/python/README.md).

## 概覽
在本作業中，你透過新增一個用來計算數字平方根的工具，擴充了計算機 MCP 伺服器。新增此工具後，你的 AI 代理便能透過自然語言提示，處理更進階的數學查詢，例如「16 的平方根是多少？」或「計算 √49」。

## 🛠️ 實作平方根工具
要新增此功能，你在 server.py 檔案中定義了一個新的工具函數。實作如下：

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

若要以 stdio 伺服器執行此範例，請將程式碼儲存為 `server.py` 並加入：

```python
if __name__ == "__main__":
    server.run()
```

使用 [Python 計算機設定](../../samples/python/README.md) 來建立
虛擬環境並安裝指定版本的 SDK。啟動 `python server.py` 時，請從
包含該檔案的目錄執行。它會等待 MCP 客戶端透過標準
輸入接收資料；它不會開啟網頁。

## 🔍 運作方式

- **匯入 `math` 模組**: 若要執行基本算術以外的數學運算，Python 提供內建的 `math` 模組。此模組包含各種數學函數和常數。透過匯入 `import math`，你便可使用例如 `math.sqrt()`等函數來計算數字的平方根。
- <strong>函數定義</strong>: 這個 `@server.tool()` 裝飾器會將 `sqrt` 函數註冊為可供 AI 代理使用的工具。
- <strong>輸入參數</strong>: 此函數接受一個引數 `a` ，類型為 `float`.
- <strong>錯誤處理</strong>: 如果 `a` 為負數，函數會引發 `ToolError`
  ，而不會將不受支援的值傳給 `math.sqrt()` 。請檢查客戶端中的
  工具結果，查看它如何呈現錯誤。
- <strong>傳回值</strong>: 對於非負輸入，函數會傳回 `a` 的平方根，並使用 Python 內建的 `math.sqrt()` 方法。

## 🔄 重新啟動伺服器
新增 `sqrt` 工具後，必須重新啟動 MCP 伺服器，確保代理能識別並使用新加入的功能。

## 💬 測試新工具的範例提示
你可以使用以下自然語言提示來測試平方根功能：

- 「25 的平方根是多少？」
- 「計算 81 的平方根。」
- 「找出 0 的平方根。」
- 「2.25 的平方根是多少？」

代理可能會選擇呼叫 `sqrt`；請檢查工具呼叫的詳細資料以確認。
例如， `sqrt(25)` 會傳回 `5.0`；輸入負數則會引發 `ToolError`.

## 疑難排解

如果客戶端未顯示 `sqrt`，請在儲存變更後重新啟動伺服器
並確認客戶端啟動的是已更新的 `server.py`.

## 測試你是否理解

如果 `sqrt` 收到負數，會引發 `ToolError`
，而不是傳回數值結果。

## ✅ 摘要
完成此作業後，你已：

- 為計算機 MCP 伺服器新增了一個 `sqrt` 工具。
- 讓 AI 代理能透過自然語言提示處理平方根計算。
- 練習新增工具並重新啟動伺服器，以整合其他功能。

你可以繼續嘗試新增其他數學工具，例如乘方或對數函數，進一步提升代理的能力!

## 接下來

返回 [Foundry Toolkit 課程](../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們力求準確，但請注意，自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議尋求專業人工翻譯。我們不對因使用本翻譯而引起的任何誤解或曲解承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->