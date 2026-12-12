# 使用 Visual Studio Code 的 Microsoft Foundry Toolkit 連接 MCP 伺服器

本課程以 [MCP 規格 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**程度:** 初級；可選。 **預計時間:** 45–90 分鐘，不包括
設定時間。 **先決條件:** [你的第一個伺服器](../01-first-server/README.md).

**可選路徑:** 從 [你的第一個伺服器](../01-first-server/README.md);
然後返回 [學習路徑](../README.md#your-learning-path).

建立 AI 代理程式時，不只是產生智能回應，還要讓代理程式能夠採取行動。這正是模型內容協定 (MCP) 發揮作用的地方。MCP 讓代理程式能以一致的方式輕鬆存取外部工具和服務。你可以把它想像成將代理程式接駁到一個工具箱，讓它 <em>真正</em> 可以使用。
這只是一個比喻，並非 Microsoft Foundry Toolbox 產品；請參閱
[Toolkit、Toolbox 與橋接器的分別](#toolkit-vs-toolbox-vs-bridge).

假設你將代理程式連接到計算機 MCP 伺服器。這樣一來，只要收到「47 乘 89 是多少？」之類的提示，代理程式便可以執行數學運算，無需硬編碼邏輯或建立自訂 API。

## 概覽

本課程將介紹如何使用
[Visual Studio Code 的 Microsoft Foundry Toolkit](https://aka.ms/AIToolkit),
將計算機 MCP 伺服器連接至代理程式，讓代理程式透過自然語言執行數學運算。

Microsoft Foundry Toolkit 可簡化使用本機及雲端託管模型開發和測試生成式
AI 應用程式的流程。

<em>注意</em>: Toolkit 目前支援 Python 和 TypeScript MCP 範本。

## Toolkit、Toolbox 與橋接器的分別

三個相似的名稱，代表不同的事物
([詞彙表](../../00-Introduction/glossary.md#foundry-toolkit)).

| 名稱 | 內容 | 適用情況 | 了解更多 |
| --- | --- | --- | --- |
| **Foundry Toolkit** | 本課程使用的 VS Code 擴充功能 | 你在編輯器中開發代理程式和 MCP 伺服器 | [Toolkit 概覽](https://learn.microsoft.com/en-us/azure/foundry/how-to/develop/get-started-projects-visual-studio-code) |
| **Foundry Toolbox** | Foundry 專案中受管理的 MCP 端點，可供多種工具使用：MCP 伺服器、OpenAPI、A2A、網絡搜尋等 | 多個代理程式需要共用一個受管控的端點；需要 Azure (付費資源) | [Toolbox 概覽](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/toolbox-overview) |
| **MCP 橋接器** | 課程中的一種模式：你的主機程式碼會將 MCP 工具作為函式工具提供給 Foundry 代理程式 | 你希望由自己的程式碼核准並執行每次呼叫 | [課程 5.13](../../05-AdvancedTopics/mcp-foundry-agent-integration/README.md) 及 [函式呼叫](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/function-calling) |

Toolkit 可以為 toolbox 建立入門程式碼。標記為
`require_approval=always` 不會封鎖 `tools/call`的 Toolbox 工具，因此代理程式的程式碼必須
[先詢問使用者](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/use-toolbox-hosted-agent#enforce-tool-approval).

> **協定說明:** 尚未測試 Toolbox 與 MCP 2026-07-28 的相容性
> ；本課程不會對相容性作出任何聲明。請在
> [#1334](https://github.com/microsoft/mcp-for-beginners/issues/1334).

## 學習目標

完成本課程後，你將能夠：

- 使用 Microsoft Foundry Toolkit 連接 MCP 伺服器。
- 設定代理程式組態，讓代理程式能夠探索和使用 MCP 伺服器提供的工具。
- 透過自然語言使用 MCP 工具。

## 方法

以下是我們需要採取的整體步驟：

- 建立代理程式並定義其系統提示。
- 建立一個提供計算機工具的 MCP 伺服器。
- 將 Agent Builder 連接至 MCP 伺服器。
- 透過自然語言測試代理程式呼叫工具。

很好，現在我們已了解整個流程，接下來設定 AI 代理程式，讓它透過 MCP 使用外部工具，進一步提升其能力!

## 先決條件

- [Visual Studio Code](https://code.visualstudio.com/)
- [Visual Studio Code 的 Microsoft Foundry Toolkit](https://aka.ms/AIToolkit)
- Python 3.13.17，以及已部署模型的 Microsoft Foundry 專案。
  模型請求可能會產生費用。

## 練習：連接伺服器

在本練習中，你將使用
Visual Studio Code 中的 Microsoft Foundry Toolkit，建置、執行並擴充一個使用 MCP 伺服器工具的 AI 代理程式。

### -0- 前置步驟：新增 Microsoft Foundry GPT-5.1 部署

建立 Microsoft Foundry 資源，部署 **GPT-5.1**, 並將部署新增
至 <strong>我的模型</strong>. 選擇部署時，請參閱
[模型淘汰時間表](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule)
。

1. 開啟 **Microsoft Foundry Toolkit** 在 <strong>活動列</strong>.
1. 的 <strong>目錄</strong> 區段中，選取 <strong>模型</strong> 以開啟 <strong>模型目錄</strong>. 選取 <strong>模型</strong> 會在新的編輯器索引標籤中開啟 <strong>模型目錄</strong> 。
1. 連接你的 Microsoft Foundry 專案，並選取你的 **GPT-5.1** 部署。
1. 按一下 **+ 新增** ，將部署新增至你的 <strong>我的模型</strong> 清單。
1. 在 <strong>活動列</strong>, 中確認部署已出現在清單內。

### -1- 建立代理程式

Agent **Prompt (提示) Builder** 可讓你建立和自訂自己的 AI 代理程式。在本節中，你將建立一個新代理程式，並指定一個模型來支援對話。

1. 開啟 **Microsoft Foundry Toolkit** 在 <strong>活動列</strong>.
1. 的 <strong>工具</strong> 區段中，選取 **Agent (Prompt) Builder**. 選取 **Agent (Prompt) Builder** 會在新的編輯器索引標籤中開啟 **Agent (Prompt) Builder** 。
1. 按一下 **+ 新增代理程式** 按鈕。擴充功能會透過 <strong>命令選擇區</strong>.
1. 輸入名稱 <strong>計算機代理程式</strong> ，然後按 **Enter**.
1. 在 **Agent (Prompt) Builder**, 中選取你的 **GPT-5.1** Foundry 部署。

### -2- 為代理程式建立系統提示

建立代理程式架構後，便要定義其個性和用途。在本節中，你將使用 <strong>產生系統提示</strong> 功能，描述代理程式預期的行為（本例中為計算機代理程式），並讓模型為你撰寫系統提示。

1. 在 <strong>提示</strong> 區段中，按一下 <strong>產生系統提示</strong> 按鈕。此按鈕會在提示建立器中開啟，並運用 AI 為代理程式產生系統提示。
1. 在 <strong>產生提示</strong> 視窗中，輸入以下內容： `You are a helpful and efficient math assistant. When given a problem involving basic arithmetic, you respond with the correct result.`
1. 按一下 <strong>產生</strong> 按鈕。右下角會出現通知，確認正在產生系統提示。提示產生完成後，內容會顯示在 <strong>系統提示</strong> 欄位（位於 **Agent (Prompt) Builder**.
1. 中）。檢視 <strong>系統提示</strong> 並按需要修改。

### -3- 建立 MCP 伺服器

定義好代理程式的系統提示，為其行為和回應提供指引後，便要為代理程式配備實用功能。在本節中，你將建立一個計算機 MCP 伺服器，並加入可執行加法、減法、乘法和除法運算的工具。這個伺服器可讓代理程式根據自然語言提示即時執行數學運算。

![Microsoft Foundry Toolkit for Visual Studio Code 中計算機代理程式介面下方部分的螢幕截圖。](../../../../translated_images/zh-MO/aitk-add-mcp-server.9742cfddfe808353.webp)

Microsoft Foundry Toolkit 包含用於建立 MCP 伺服器的範本。我們會
使用 Python 範本建立計算機 MCP 伺服器。

在這個本機練習中，請將伺服器限定在 loopback。請勿在提示中傳送敏感
資料或分享認證資料；模型供應商會收到這些提示。

<em>注意</em>: Toolkit 目前支援 Python 和 TypeScript MCP 範本。

1. 在 <strong>工具</strong> 區段（位於 **Agent (Prompt) Builder**, 中），按一下 **+ MCP 伺服器** 按鈕。擴充功能會透過 <strong>命令選擇區</strong>.
1. 選取 **+ 新增伺服器**.
1. 選取 **建立新的 MCP 伺服器**.
1. 選取 **python-weather** 作為範本。
1. 選取 <strong>預設資料夾</strong> 以儲存 MCP 伺服器範本。
1. 輸入以下伺服器名稱： <strong>計算機</strong>
1. 新的 Visual Studio Code 視窗會開啟。選取 **是，我信任作者**.
1. 使用終端機 (<strong>終端機</strong> > <strong>新增終端機</strong>)，建立虛擬環境： `python -m venv .venv`
1. 使用終端機啟動虛擬環境：
    1. Windows PowerShell - `.\.venv\Scripts\Activate.ps1`
    1. macOS/Linux - `source .venv/bin/activate`
1. 開啟 **pyproject.toml** 並確保 `mcp` 相依項目已固定為本課程使用的 2.x Python SDK 版本： `"mcp[cli]>=2.3.0,<3"`.
1. 使用終端機安裝相依項目： `pip install -e .[dev]`
1. 在 <strong>檔案總管</strong> 檢視（位於 <strong>活動列</strong>, 中），展開 **src** 目錄並選取 **server.py** 以在編輯器中開啟檔案。
1. 將 **server.py** 檔案中的程式碼替換為以下內容，然後儲存：

    ```python
    """Calculator tools for an MCP server."""

    from mcp.server import MCPServer
    from mcp.server.mcpserver.exceptions import ToolError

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
        """Divide a by b, or raise ToolError if b is zero."""
        if b == 0:
            raise ToolError("Cannot divide by zero")
        return a / b
    ```

1. 開啟 **src/\_\_init\_\_.py**. 在 mcp 2.x 中， `host` 和 `port` 會傳遞至 `server.run()` ，而非設定在 `server.settings`上。如果範本包含 `server.settings.port = port` 和 `server.settings.host = "127.0.0.1"`，請移除這兩行，並修改同一分支中的 `server.run(...)` 呼叫，讓伺服器使用 Streamable HTTP 傳輸 (端點 `/mcp`) ，而非已棄用的 SSE 傳輸：

    ```python
    server.run(transport="streamable-http", host="127.0.0.1", port=port, stateless_http=True)
    ```

1. 開啟 **.aitk/mcp.json**. 如果伺服器項目使用 `"type": "sse"` 且網址以 `/sse`結尾，請修改設定，讓 Agent Builder 連接至 Streamable HTTP 端點 (保留範本產生的伺服器名稱和連接埠):

    ```json
    {
      "type": "http",
      "url": "http://127.0.0.1:3001/mcp"
    }
    ```

### -4- 使用計算機 MCP 伺服器執行代理程式

現在代理程式已具備工具，可以開始使用了! 在本節中，你會向代理程式提交提示，以測試和確認它是否會使用計算機 MCP 伺服器中的適當工具。

![Microsoft Foundry Toolkit 中計算機代理程式呼叫 MCP 計算機工具的螢幕截圖。](../../../../translated_images/zh-MO/aitk-agent-response-with-tools.e7c781869dc8041a.webp)

你將在本機執行計算機 MCP 伺服器。 **Agent
Builder** 會在其中託管一個連接至伺服器的 MCP 用戶端。

1. 按 `F5` 以開始偵錯 MCP 伺服器。 **Agent (Prompt) Builder** 會在新的編輯器索引標籤中開啟。伺服器狀態會顯示在終端機中。
1. 在 <strong>使用者提示</strong> 欄位（位於 **Agent (Prompt) Builder**, 中）輸入以下提示： `I bought 3 items priced at $25 each, and then used a $20 discount. How much did I pay?`
1. 按一下 <strong>執行</strong> 按鈕以產生代理程式的回應。
1. 檢視代理程式輸出。正確的算術結果是 **$55**.
1. 檢查工具呼叫詳細資料。模型可能會選用不同工具，或不使用工具
   直接回答。使用工具的執行流程可能如下：
    - 代理程式選取 <strong>乘法</strong> 和 <strong>減法</strong> 工具。
    - 相應的 `a` 和 `b` 數值會指派給 <strong>乘法</strong> 工具。
    - 相應的 `a` 和 `b` 數值會指派給 <strong>減法</strong> 工具。
    - 各工具的回應會顯示在相應的 <strong>工具回應</strong>.
    - 模型的最終輸出會顯示在最後的 <strong>模型回應</strong>.
1. 提交更多提示以進一步測試代理程式。你可以按一下 <strong>使用者提示</strong> 欄位，並替換現有提示以修改內容。
1. 完成代理程式測試後，你可以在 <strong>終端機</strong> 中輸入 **CTRL/CMD+C** 以停止伺服器。

## 疑難排解

如果安裝相依項目失敗，請檢查 Python 版本和終端機
輸出，然後啟動虛擬環境並重試。如果代理程式
無法連接，請檢查產生的連接埠和伺服器的終端機輸出。

## 作業

嘗試在你的 **server.py** 檔案中加入另一個工具項目 (例如：傳回一個數字的平方根)。提交更多需要代理程式使用新工具 (或現有工具)的提示。請務必重新啟動伺服器，以載入新增的工具。

## 解答

[解答](./solution/README.md)

## 重點摘要

本章的重點如下：

- Microsoft Foundry Toolkit 可以連接 MCP 伺服器及其工具。
- 你可以在 MCP 伺服器中新增工具，以擴充代理程式的能力，滿足不斷變化的需求。
- Microsoft Foundry Toolkit 包含 MCP 伺服器範本，可用來建立自訂工具。

## 檢查理解程度

在執行中的伺服器新增工具後，應該怎樣做？重新啟動
伺服器，然後確認主機能探索並呼叫新工具。

## 其他資源

- [Microsoft Foundry Toolkit 文件](https://aka.ms/AIToolkit/doc)

## 下一步

返回 [學習路徑](../README.md#your-learning-path) 以繼續
核心課程和安全階段。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們力求準確，但請注意，自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議尋求專業人工翻譯。我們不對因使用本翻譯而引起的任何誤解或曲解承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->