# 使用 Microsoft Foundry Toolkit for Visual Studio Code 使用伺服器

本課程以 [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**程度:** 初級；可選。 **預計時間:** 45–90 分鐘，不包括
設定時間。 **先決條件:** [你的第一個伺服器](../01-first-server/README.md).

**可選路徑:** 請由 [你的第一個伺服器](../01-first-server/README.md);
開始，然後返回 [學習路徑](../README.md#your-learning-path).

建立 AI 代理程式時，不只是產生聰明的回應，還要讓代理程式能夠採取行動。這就是 Model Context Protocol (MCP) 的用途。MCP 讓代理程式可以一致地存取外部工具和服務。你可以把它想像成將代理程式接駁到一個工具箱，讓它 <em>真正</em> 使用。
這只是比喻，並非 Microsoft Foundry Toolbox 產品；請參閱
[Toolkit、Toolbox 與 bridge 的分別](#toolkit-vs-toolbox-vs-bridge).

假設你將代理程式連接到計算機 MCP 伺服器。這樣一來，只要輸入「47 乘 89 是多少？」之類的提示，代理程式便可以執行數學運算，無需將邏輯寫死或建立自訂 API。

## 概覽

本課程會講解如何使用
[Microsoft Foundry Toolkit for Visual Studio Code](https://aka.ms/AIToolkit),
將計算機 MCP 伺服器連接到代理程式，讓代理程式透過自然語言執行數學運算。

Microsoft Foundry Toolkit 簡化了生成式
AI 應用程式的開發和測試，支援本機及雲端託管模型。

<em>注意</em>: Toolkit 目前支援 Python 和 TypeScript MCP 範本。

## Toolkit、Toolbox 與 bridge 的分別

三個相似的名稱，代表不同的事物
([詞彙表](../../00-Introduction/glossary.md#foundry-toolkit)).

| 名稱 | 內容 | 適用情況 | 了解更多 |
| --- | --- | --- | --- |
| **Foundry Toolkit** | 本課程使用的 VS Code 擴充功能 | 你在編輯器中開發代理程式和 MCP 伺服器 | [Toolkit 概覽](https://learn.microsoft.com/en-us/azure/foundry/how-to/develop/get-started-projects-visual-studio-code) |
| **Foundry Toolbox** | Foundry 專案中受管理的 MCP 端點，可供多種工具使用：MCP 伺服器、OpenAPI、A2A、網頁搜尋等 | 多個代理程式需要共用一個受管控的端點；需要 Azure (付費資源) | [Toolbox 概覽](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/toolbox-overview) |
| **MCP bridge** | 課程中的一種模式：主機程式碼會向 Foundry 代理程式提供 MCP 工具作為函式工具 | 你希望由自己的程式碼核准並執行每個呼叫 | [課程 5.13](../../05-AdvancedTopics/mcp-foundry-agent-integration/README.md) 和 [函式呼叫](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/function-calling) |

Toolkit 可以為 Toolbox 建立入門程式碼。標記為
`require_approval=always` 不會封鎖 `tools/call`的 Toolbox 工具，因此代理程式的程式碼必須
[先詢問使用者](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/use-toolbox-hosted-agent#enforce-tool-approval).

> **協定注意事項:** 尚未
> 測試 Toolbox 是否與 MCP 2026-07-28 相容；本課程不會聲稱兩者相容。請在
> [#1334](https://github.com/microsoft/mcp-for-beginners/issues/1334).

## 學習目標

完成本課程後，你將能夠：

- 使用 Microsoft Foundry Toolkit 使用 MCP 伺服器。
- 設定代理程式組態，讓它能夠探索及使用 MCP 伺服器提供的工具。
- 透過自然語言使用 MCP 工具。

## 方法

以下是我們需要採取的整體步驟：

- 建立代理程式並定義其系統提示。
- 建立一個提供計算機工具的 MCP 伺服器。
- 將 Agent Builder 連接到 MCP 伺服器。
- 透過自然語言測試代理程式呼叫工具。

很好，現在我們了解整個流程，接下來設定 AI 代理程式，透過 MCP 使用外部工具來提升其功能!

## 先決條件

- [Visual Studio Code](https://code.visualstudio.com/)
- [Microsoft Foundry Toolkit for Visual Studio Code](https://aka.ms/AIToolkit)
- Python 3.13.17 和一個已部署模型的 Microsoft Foundry 專案。
  模型請求可能會產生費用。

## 練習：使用伺服器

在本練習中，你會使用
Visual Studio Code 中的 MCP 伺服器及 Microsoft Foundry Toolkit，建置、執行並增強具備工具的 AI 代理程式。

### -0- 前置步驟：新增 Microsoft Foundry GPT-5.1 部署

建立 Microsoft Foundry 資源、部署 **GPT-5.1**, 並將該部署新增
至 **My Models**. 選擇部署時，請查看
[模型退役時間表](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule)
。

1. 開啟 **Microsoft Foundry Toolkit** （位於 **Activity Bar**.
1. 在 **Catalog** 部分，選取 **Models** 以開啟 **Model Catalog**. 選取 **Models** 會在新的編輯器索引標籤中開啟 **Model Catalog** 。
1. 連接你的 Microsoft Foundry 專案，並選取你的 **GPT-5.1** 部署。
1. 按一下 **+ Add** ，將部署新增至你的 **My Models** 清單。
1. 在 **Activity Bar**, 中確認部署已出現在清單中。

### -1- 建立代理程式

此 **Agent (Prompt) Builder** 可讓你建立及自訂自己的 AI 代理程式。在本節中，你會建立新的代理程式，並指派模型以支援對話。

1. 開啟 **Microsoft Foundry Toolkit** （位於 **Activity Bar**.
1. 在 **Tools** 部分，選取 **Agent (Prompt) Builder**. 選取 **Agent (Prompt) Builder** 會在新的編輯器索引標籤中開啟 **Agent (Prompt) Builder** 。
1. 按一下 **+ New Agent** 按鈕。擴充功能會透過 **Command Palette**.
1. 輸入名稱 **Calculator Agent** 並按 **Enter**.
1. 在 **Agent (Prompt) Builder**, 中選取你的 **GPT-5.1** Foundry 部署。

### -2- 為代理程式建立系統提示

代理程式架構已建立，現在是時候定義它的個性和用途。本節中，你會使用 **Generate system prompt** 功能，描述代理程式的預期行為——在此例中是計算機代理程式——並讓模型為你撰寫系統提示。

1. 在 **Prompts** 部分，按一下 **Generate system prompt** 按鈕。此按鈕會在提示建置工具中開啟，並運用 AI 為代理程式產生系統提示。
1. 在 **Generate a prompt** 視窗中，輸入以下內容： `You are a helpful and efficient math assistant. When given a problem involving basic arithmetic, you respond with the correct result.`
1. 按一下 **Generate** 按鈕。右下角會出現通知，確認系統提示正在產生。提示產生完成後，便會顯示在 **System prompt** 欄位中，位於 **Agent (Prompt) Builder**.
1. 檢閱 **System prompt** 並在需要時作出修改。

### -3- 建立 MCP 伺服器

現在你已定義代理程式的系統提示，以引導其行為和回應，接下來便要為代理程式配備實用功能。本節中，你會建立一個計算機 MCP 伺服器，並加入執行加、減、乘、除運算的工具。此伺服器可讓代理程式回應自然語言提示，執行即時數學運算。

![Microsoft Foundry Toolkit for Visual Studio Code 中 Calculator Agent 介面下半部的螢幕截圖。](../../../../translated_images/zh-HK/aitk-add-mcp-server.9742cfddfe808353.webp)

Microsoft Foundry Toolkit 包含用於建立 MCP 伺服器的範本。我們會
使用 Python 範本建立計算機 MCP 伺服器。

在本機練習中，請將伺服器限制為 loopback。請勿在提示中傳送敏感
資料或分享憑證；模型供應商會接收這些提示。

<em>注意</em>: Toolkit 目前支援 Python 和 TypeScript MCP 範本。

1. 在 **Tools** 部分（位於 **Agent (Prompt) Builder**, ），按一下 **+ MCP Server** 按鈕。擴充功能會透過 **Command Palette**.
1. 選取 **+ Add Server**.
1. 選取 **Create a New MCP Server**.
1. 選取 **python-weather** 作為範本。
1. 選取 **Default folder** 以儲存 MCP 伺服器範本。
1. 輸入以下伺服器名稱： **Calculator**
1. 新的 Visual Studio Code 視窗會開啟。選取 **Yes, I trust the authors**.
1. 使用終端機 (**Terminal** > **New Terminal**)，建立虛擬環境： `python -m venv .venv`
1. 使用終端機啟用虛擬環境：
    1. Windows PowerShell - `.\.venv\Scripts\Activate.ps1`
    1. macOS/Linux - `source .venv/bin/activate`
1. 開啟 **pyproject.toml** 並確認 `mcp` 相依套件已固定為本課程使用的 2.x Python SDK 版本： `"mcp[cli]>=2.3.0,<3"`.
1. 使用終端機安裝相依套件： `pip install -e .[dev]`
1. 在 **Explorer** 檢視（位於 **Activity Bar**, ）中展開 **src** 目錄，並選取 **server.py** 以在編輯器中開啟檔案。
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

1. 開啟 **.aitk/mcp.json**. 如果伺服器項目使用 `"type": "sse"` 且 URL 以 `/sse`結尾，請作出修改，讓 Agent Builder 連接到 Streamable HTTP 端點 (保留範本產生的伺服器名稱和連接埠):

    ```json
    {
      "type": "http",
      "url": "http://127.0.0.1:3001/mcp"
    }
    ```

### -4- 使用計算機 MCP 伺服器執行代理程式

現在代理程式已具備工具，是時候使用它們了! 本節中，你會向代理程式提交提示，以測試及驗證代理程式是否使用計算機 MCP 伺服器中的適當工具。

![Microsoft Foundry Toolkit 中 Calculator Agent 呼叫 MCP 計算機工具的螢幕截圖。](../../../../translated_images/zh-HK/aitk-agent-response-with-tools.e7c781869dc8041a.webp)

你會在本機電腦上執行計算機 MCP 伺服器。 **Agent
Builder** 會託管一個連接至伺服器的 MCP 用戶端。

1. 按下 `F5` 以開始偵錯 MCP 伺服器。 **Agent (Prompt) Builder** 會在新的編輯器索引標籤中開啟。伺服器狀態會顯示在終端機中。
1. 在 **User prompt** 欄位（位於 **Agent (Prompt) Builder**, ）中輸入以下提示： `I bought 3 items priced at $25 each, and then used a $20 discount. How much did I pay?`
1. 按一下 **Run** 按鈕以產生代理程式的回應。
1. 檢閱代理程式的輸出。正確的算術結果是 **$55**.
1. 查看工具呼叫的詳細資料。模型可能會選擇不同工具或直接回答，
   而不使用工具。使用工具的執行過程可能如下：
    - 代理程式選取 **multiply** 和 **subtract** 工具。
    - 相應的 `a` 和 `b` 數值會指派給 **multiply** 工具。
    - 相應的 `a` 和 `b` 數值會指派給 **subtract** 工具。
    - 每個工具的回應會顯示在相應的 **Tool Response**.
    - 模型的最終輸出會顯示在最後的 **Model Response**.
1. 提交其他提示以進一步測試代理程式。你可以按一下 **User prompt** 欄位，並以新提示取代現有提示，藉此修改提示。
1. 完成代理程式測試後，你可以透過 <strong>終端機</strong> 輸入 **CTRL/CMD+C** 來停止伺服器。

## 疑難排解

如果安裝相依套件失敗，請檢查 Python 版本和終端機
輸出，然後啟用虛擬環境再重試。如果代理程式
無法連線，請檢查產生的連接埠和伺服器的終端機輸出。

## 作業

嘗試在你的 **server.py** 檔案中新增一項工具，例如 (傳回一個數字的平方根)。提交其他需要代理程式使用新工具 (或現有工具)的提示。請務必重新啟動伺服器，讓新增的工具載入。

## 解決方案

[解決方案](./solution/README.md)

## 重點摘要

本章重點如下：

- Microsoft Foundry Toolkit 可以使用 MCP 伺服器及其工具。
- 你可以在 MCP 伺服器中新增工具，擴展代理程式的功能，以符合不斷變化的需求。
- Microsoft Foundry Toolkit 提供 MCP 伺服器範本，可用來建立自訂工具。

## 測試你的理解

在執行中的伺服器新增工具後，應該怎樣做？重新啟動
伺服器，然後確認主機能夠探索並呼叫新工具。

## 其他資源

- [Microsoft Foundry Toolkit 文件](https://aka.ms/AIToolkit/doc)

## 下一步

返回 [學習路徑](../README.md#your-learning-path) 以繼續
核心課程及安全階段。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件由 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻譯而成。雖然我們致力於確保準確性，但請注意，機器自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議進行專業人工翻譯。我們不對因使用本翻譯而產生的任何誤解或誤釋承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->