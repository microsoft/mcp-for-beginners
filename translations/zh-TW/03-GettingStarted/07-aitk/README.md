# 使用 Visual Studio Code 的 Microsoft Foundry Toolkit 連線至伺服器

本課程以 [MCP 規格 2026&#45;07&#45;28](https://modelcontextprotocol.io/specification/2026-07-28).

**程度:** 初級；選修。 **預估時間:** 45–90 分鐘，不含
設定時間。 **先備條件:** [您的第一個伺服器](../01-first-server/README.md).

**選修路徑:** 從 [您的第一個伺服器](../01-first-server/README.md);
開始，然後返回 [學習路徑](../README.md#your-learning-path).

建置 AI 代理程式時，不只是產生智慧回應，還要讓代理程式具備採取行動的能力。這就是模型內容通訊協定 (MCP) 的用途。MCP 讓代理程式能以一致的方式輕鬆存取外部工具和服務。您可以把它想成將代理程式連接到一個工具箱，讓它可以 <em>實際</em> 使用。
這只是一種類比，並非 Microsoft Foundry Toolbox 產品；請參閱
[Toolkit、Toolbox 與 bridge 的差異](#toolkit-vs-toolbox-vs-bridge).

假設您將代理程式連線至計算機 MCP 伺服器。如此一來，代理程式只要收到「47 乘以 89 是多少？」之類的提示，就能執行數學運算，不必將邏輯寫死或建置自訂 API。

## 概觀

本課程將介紹如何使用
[Visual Studio Code 的 Microsoft Foundry Toolkit](https://aka.ms/AIToolkit),
將計算機 MCP 伺服器連線至代理程式，讓代理程式能透過自然語言執行數學運算。

Microsoft Foundry Toolkit 可簡化生成式
AI 應用程式的開發與測試，並支援本機和雲端代管模型。

<em>注意</em>: Toolkit 目前支援 Python 和 TypeScript MCP 範本。

## Toolkit、Toolbox 與 bridge 的差異

三個名稱相似，代表的意義卻不同
([詞彙表](../../00-Introduction/glossary.md#foundry-toolkit)).

| 名稱 | 說明 | 適用時機 | 深入了解 |
| --- | --- | --- | --- |
| **Foundry Toolkit** | 本課程使用的 VS Code 擴充功能 | 您在編輯器中開發代理程式和 MCP 伺服器 | [Toolkit 概觀](https://learn.microsoft.com/en-us/azure/foundry/how-to/develop/get-started-projects-visual-studio-code) |
| **Foundry Toolbox** | Foundry 專案中的受控 MCP 端點，可供多種工具使用：MCP 伺服器、OpenAPI、A2A、網頁搜尋等 | 多個代理程式需要共用一個受控端點；需要 Azure (付費資源) | [Toolbox 概觀](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/toolbox-overview) |
| **MCP bridge** | 課程中的一種模式：主機程式碼會將 MCP 工具做為函式工具提供給 Foundry 代理程式 | 您希望由自己的程式碼核准並執行每次呼叫 | [課程 5&#46;13](../../05-AdvancedTopics/mcp-foundry-agent-integration/README.md) 和 [函式呼叫](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/function-calling) |

Toolkit 可以為 toolbox 建立起始程式碼。標示為
`require_approval=always` 不會阻擋 `tools/call`的 Toolbox 工具，因此代理程式的程式碼必須
[先詢問使用者](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/use-toolbox-hosted-agent#enforce-tool-approval).

> **通訊協定注意事項:** 尚未測試 Toolbox 與 MCP 2026&#45;07&#45;28 的相容性
> ；本課程不對相容性做出任何聲明。請在
> [#1334](https://github.com/microsoft/mcp-for-beginners/issues/1334).

## 學習目標

完成本課程後，您將能夠：

- 使用 Microsoft Foundry Toolkit 連線至 MCP 伺服器。
- 設定代理程式組態，讓它能探索並使用 MCP 伺服器提供的工具。
- 透過自然語言使用 MCP 工具。

## 方法

以下是我們需要採取的高階步驟：

- 建立代理程式並定義其系統提示。
- 建立包含計算機工具的 MCP 伺服器。
- 將 Agent Builder 連線至 MCP 伺服器。
- 透過自然語言測試代理程式的工具呼叫。

很好，現在我們已了解流程，接著來設定 AI 代理程式，透過 MCP 運用外部工具，提升其能力!

## 先決條件

- [Visual Studio Code](https://code.visualstudio.com/)
- [Visual Studio Code 的 Microsoft Foundry Toolkit](https://aka.ms/AIToolkit)
- Python 3&#46;13&#46;17，以及已部署模型的 Microsoft Foundry 專案。
  模型要求可能會產生費用。

## 練習：連線至伺服器

在本練習中，您將使用
Visual Studio Code 中的 MCP 伺服器，透過 Microsoft Foundry Toolkit 建置、執行並擴充具備工具的 AI 代理程式。

### &#45;0&#45; 前置步驟：新增 Microsoft Foundry GPT&#45;5&#46;1 部署

建立 Microsoft Foundry 資源、部署 **GPT-5.1**, ，並將部署新增至
「 <strong>我的模型</strong>. 選擇部署時，請參閱
[模型淘汰時程](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule)
。

1. 開啟 **Microsoft Foundry Toolkit** 在 <strong>活動列</strong>.
1. 的 <strong>目錄</strong> 區段中，選取 <strong>模型</strong> 以開啟 <strong>模型目錄</strong>. 選取 <strong>模型</strong> 會在新的編輯器索引標籤中開啟 <strong>模型目錄</strong> 。
1. 連線至您的 Microsoft Foundry 專案，並選取 **GPT-5.1** 部署。
1. 按一下 **+ 新增** ，將部署新增至 <strong>我的模型</strong> 清單。
1. 在 <strong>活動列</strong>, 中確認部署已出現在清單中。

### &#45;1&#45; 建立代理程式

「 **代理程式 (提示) 建置器** 可讓您建立並自訂自己的 AI 代理程式。在本節中，您將建立新的代理程式，並指派模型來支援對話。

1. 開啟 **Microsoft Foundry Toolkit** 在 <strong>活動列</strong>.
1. 的 <strong>工具</strong> 區段中，選取 **代理程式 (提示) 建置器**. 選取 **代理程式 (提示) 建置器** 會在新的編輯器索引標籤中開啟 **代理程式 (提示) 建置器** 。
1. 按一下 **+ 新增代理程式** 按鈕。擴充功能會透過 <strong>命令選擇區</strong>.
1. 輸入名稱 **Calculator Agent** ，然後按下 **Enter**.
1. 在 **代理程式 (提示) 建置器**, 中選取您的 **GPT-5.1** Foundry 部署。

### &#45;2&#45; 為代理程式建立系統提示

建立代理程式架構後，接著要定義其個性和目的。在本節中，您將使用 <strong>產生系統提示</strong> 功能來描述代理程式預期的行為（在此例中為計算機代理程式），並讓模型為您撰寫系統提示。

1. 在 <strong>提示</strong> 區段中，按一下 <strong>產生系統提示</strong> 按鈕。此按鈕會在提示建置器中開啟，並運用 AI 為代理程式產生系統提示。
1. 在 <strong>產生提示</strong> 視窗中，輸入以下內容： `You are a helpful and efficient math assistant. When given a problem involving basic arithmetic, you respond with the correct result.`
1. 按一下 <strong>產生</strong> 按鈕。右下角會出現通知，確認系統提示正在產生。提示產生完成後，會顯示在 <strong>系統提示</strong> 欄位中，位於 **代理程式 (提示) 建置器**.
1. 檢閱 <strong>系統提示</strong> 並視需要修改。

### &#45;3&#45; 建立 MCP 伺服器

現在您已定義代理程式的系統提示，為其行為和回應提供指引，接著要為代理程式配備實用功能。在本節中，您將建立計算機 MCP 伺服器，並加入執行加法、減法、乘法和除法運算的工具。此伺服器可讓代理程式根據自然語言提示即時執行數學運算。

![Visual Studio Code 的 Microsoft Foundry Toolkit 中 Calculator Agent 介面下半部的螢幕擷取畫面。](../../../../translated_images/zh-TW/aitk-add-mcp-server.9742cfddfe808353.webp)

Microsoft Foundry Toolkit 包含用於建立 MCP 伺服器的範本。我們將
使用 Python 範本建立計算機 MCP 伺服器。

在這個本機練習中，請將伺服器限制為繫結至迴路位址。請勿在提示中傳送敏感
資料或分享認證；模型提供者會收到這些提示。

<em>注意</em>: Toolkit 目前支援 Python 和 TypeScript MCP 範本。

1. 在 <strong>工具</strong> 區段中，於 **代理程式 (提示) 建置器**, 按一下 **+ MCP 伺服器** 按鈕。擴充功能會透過 <strong>命令選擇區</strong>.
1. 選取 **+ 新增伺服器**.
1. 選取 **建立新的 MCP 伺服器**.
1. 選取 **python-weather** 做為範本。
1. 選取 <strong>預設資料夾</strong> 以儲存 MCP 伺服器範本。
1. 輸入伺服器名稱： **Calculator**
1. 新的 Visual Studio Code 視窗將會開啟。選取 **是，我信任作者**.
1. 使用終端機 (<strong>終端機</strong> > <strong>新增終端機</strong>)，建立虛擬環境： `python -m venv .venv`
1. 使用終端機啟用虛擬環境：
    1. Windows PowerShell - `.\.venv\Scripts\Activate.ps1`
    1. macOS/Linux - `source .venv/bin/activate`
1. 開啟 **pyproject.toml** 並確認 `mcp` 相依性已固定為本課程使用的 2&#46;x Python SDK： `"mcp[cli]>=2.3.0,<3"`.
1. 使用終端機安裝相依性： `pip install -e .[dev]`
1. 在 <strong>檔案總管</strong> 檢視中，於 <strong>活動列</strong>, 展開 **src** 目錄，然後選取 **server.py** 以在編輯器中開啟檔案。
1. 將 **server.py** 檔案中的程式碼替換為以下內容並儲存：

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

1. 開啟 **src/\_\_&#95;&#95;init&#95;&#95;\_\_.py**. 在 mcp 2&#46;x 中， `host` 和 `port` 會傳遞給 `server.run()` ，而不是設定在 `server.settings`上。如果範本包含 `server.settings.port = port` 和 `server.settings.host = "127.0.0.1"`，請移除這兩行，並修改相同分支中的 `server.run(...)` 呼叫，讓伺服器使用 Streamable HTTP 傳輸 (端點 `/mcp`) ，而非已棄用的 SSE 傳輸：

    ```python
    server.run(transport="streamable-http", host="127.0.0.1", port=port, stateless_http=True)
    ```

1. 開啟 **.aitk/mcp.json**. 如果伺服器項目使用 `"type": "sse"` 結尾為 `/sse`的 URL，請修改設定，讓 Agent Builder 連線至 Streamable HTTP 端點 (保留範本產生的伺服器名稱和連接埠):

    ```json
    {
      "type": "http",
      "url": "http://127.0.0.1:3001/mcp"
    }
    ```

### &#45;4&#45; 使用計算機 MCP 伺服器執行代理程式

現在代理程式已具備工具，接著就可以使用這些工具了! 在本節中，您將向代理程式提交提示，以測試並確認代理程式是否運用計算機 MCP 伺服器中的適當工具。

![Microsoft Foundry Toolkit 中 Calculator Agent 呼叫 MCP 計算機工具的螢幕擷取畫面。](../../../../translated_images/zh-TW/aitk-agent-response-with-tools.e7c781869dc8041a.webp)

您將在本機電腦上執行計算機 MCP 伺服器。「 **代理程式
建置器** 會代管連線至該伺服器的 MCP 用戶端。

1. 按下 `F5` 以開始偵錯 MCP 伺服器。「 **代理程式 (提示) 建置器** 會在新的編輯器索引標籤中開啟。伺服器狀態會顯示在終端機中。
1. 在 <strong>使用者提示</strong> 欄位中，於 **代理程式 (提示) 建置器**, 輸入以下提示： `I bought 3 items priced at $25 each, and then used a $20 discount. How much did I pay?`
1. 按一下 <strong>執行</strong> 按鈕以產生代理程式的回應。
1. 檢閱代理程式的輸出。正確的算術結果為 **$55**.
1. 檢查工具呼叫詳細資料。模型可能會選擇不同的工具或直接回答
   而不使用工具。使用工具的執行流程可能如下：
    - 代理程式選取 <strong>乘法</strong> 和 <strong>減法</strong> 工具。
    - 相應的 `a` 和 `b` 值會指定給 <strong>乘法</strong> 工具。
    - 相應的 `a` 和 `b` 值會指定給 <strong>減法</strong> 工具。
    - 各工具的回應會顯示在相應的 <strong>工具回應</strong>.
    - 模型的最終輸出會顯示在最後的 <strong>模型回應</strong>.
1. 提交其他提示以進一步測試代理程式。您可以按一下 <strong>使用者提示</strong> 欄位，並以新提示取代現有提示，藉此修改提示。
1. 測試完代理程式後，您可以在 <strong>終端機</strong> 中輸入 **CTRL/CMD+C** 來停止伺服器。

## 疑難排解

如果安裝相依性失敗，請檢查 Python 版本和終端機
輸出，然後先啟用虛擬環境再重試。如果代理程式
無法連線，請檢查產生的連接埠和伺服器的終端機輸出。

## 作業

嘗試在您的 **server.py** 檔案中 (新增工具項目（例如：傳回數字的平方根）)。提交需要代理程式運用新工具 (或現有工具)的其他提示。請務必重新啟動伺服器，才能載入新加入的工具。

## 解答

[解答](./solution/README.md)

## 重點整理

本章重點如下：

- Microsoft Foundry Toolkit 可連線至 MCP 伺服器及其工具。
- 您可以將新工具新增至 MCP 伺服器，擴充代理程式的能力，以因應不斷變化的需求。
- Microsoft Foundry Toolkit 提供 MCP 伺服器範本，可用來建立自訂工具。

## 檢查您的理解

將工具新增至執行中的伺服器後，您應該怎麼做？重新啟動
伺服器，然後確認主機能探索並呼叫新工具。

## 其他資源

- [Microsoft Foundry Toolkit 文件](https://aka.ms/AIToolkit/doc)

## 下一步

返回 [學習路徑](../README.md#your-learning-path) 以繼續
核心課程與安全階段。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
此文件已使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們努力追求準確性，但請注意自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應視為權威來源。對於關鍵資訊，建議採用專業人工翻譯。我們不對因使用此翻譯所產生的任何誤解或誤譯承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->