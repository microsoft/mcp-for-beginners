# VS Code 整合

本課程以 [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

使用 CPython **3.13.17**, **mcp 2.3.0**, 及可選用的 Inspector **2.18.0**.
選擇一個 VS Code/支援目標協定及 MRTR 的 Copilot 版本。
在依賴主機整合功能前，請先確認已安裝版本的相容性。
預留 45–90 分鐘，不包括設定時間。完成
[測試](../08-Testing/README.md) 並使用真實用戶端連接
實驗 04 的資料庫。這項可選練習亦需要相容的
VS Code/Copilot 安裝版本。

## 學習目標

- 為零售伺服器設定主機 MCP 設定。
- 在 AI Chat 中使用工具，並取得使用者同意。
- 偵錯啟動及協定故障。
- 提升自然語言查詢的明確程度。
- 自訂開發工作區。
- 分開多個伺服器設定及認證資料。

## 設定 Copilot stdio 伺服器

首先使用 [官方 SDK 用戶端](../../../../11-MCPServerHandsOnLabs/solution/client.py) 成功連接
真實資料庫。這樣可區分應用程式和/資料庫錯誤與主機相容性問題。

建立新的 Copilot 設定時，請在工作區根目錄使用原生可攜格式，並放入
工作區根目錄 `.mcp.json` 或 `$COPILOT_HOME/mcp-config.json` (或
`~/.copilot/mcp-config.json` 當 `COPILOT_HOME` 未設定時)。原生格式
使用 `mcpServers`，而非 `servers`，亦不支援編輯器輸入
提示，例如 `${input:...}`。設定位置、設定介面及最新相容性詳情，請參閱 [目前的 VS Code MCP 設定
參考資料](https://code.visualstudio.com/docs/agents/reference/mcp-configuration)
。

將 `MCP_BEG_PYTHON` 及 `MCP_BEG_SERVER` 設為
環境中的 Python 可執行檔及 `solution/server.py`的絕對路徑。透過可信任的本機密碼管理方式設定
`RETAIL_DATABASE_URL` ；請勿將其
值放入此檔案。Copilot 程序必須繼承這些環境變數。以下以在儲存庫根目錄的
PowerShell 中操作為例：

```powershell
$env:MCP_BEG_PYTHON = (Resolve-Path .\11-MCPServerHandsOnLabs\solution\.venv\Scripts\python.exe).Path
$env:MCP_BEG_SERVER = (Resolve-Path .\11-MCPServerHandsOnLabs\solution\server.py).Path
# Set RETAIL_DATABASE_URL securely in this process, then launch VS Code from it.
code .
```

在 macOS 或 Linux 上，請使用相應的絕對路徑及環境設定。
如果 VS Code 已在執行，請重新啟動，讓伺服器程序繼承這些
環境變數。僅使用資料庫的報告無需 Azure 設定。如要使用搜尋，請
加入 `AZURE_OPENAI_ENDPOINT` 及 `AZURE_OPENAI_EMBEDDING_DEPLOYMENT` 至
`env` 物件，分別設為 `"${AZURE_OPENAI_ENDPOINT}"` 及
`"${AZURE_OPENAI_EMBEDDING_DEPLOYMENT}"`，然後在啟動 VS Code 的環境中提供這些變數。
環境。

```json
{
  "mcpServers": {
    "zavaRetail": {
      "type": "stdio",
      "command": "${MCP_BEG_PYTHON}",
      "args": ["${MCP_BEG_SERVER}"],
      "env": {
        "DATABASE_URL": "${RETAIL_DATABASE_URL}",
        "ALLOWED_STORES": "seattle"
      }
    }
  }
}
```

其中的 `${NAME}` 參照會使用啟動 Copilot 伺服器程序之環境中的變數。
Copilot 伺服器程序。
切勿提供資料匯入/佈建 DSN。工作區 `.mcp.json` 可能會被
共用，因此請勿將認證資料放入其中。

在預定使用的 Copilot 聊天中，使用 **Chat: Open Customizations** 並選擇
**MCP Servers** 以管理或確認伺服器設定。繼續前，請先查看任何伺服器信任及
工具核准提示。工作區根目錄中的 `.mcp.json` 可能會在
中提供 **MCP: Add Server** 但前提是已啟用相應的實驗性工作區設定；現有檔案仍可讀取。請按照
目前參考資料所述，使用已安裝版本的介面。
介面。

`.vscode/mcp.json` 包含頂層 `servers` 及 `inputs` 屬於
由編輯器管理、與 Local harness 相容的設定，而非原生 Copilot 格式。
Local harness 已棄用，並預定於 2027 年 2 月移除；只有在維護現有的 Local 設定時才使用該格式，
不要用它來設定新的 Copilot 伺服器。
伺服器。
原生 Copilot 設定不支援編輯器輸入提示。

不需要 `initializationOptions` 。請勿在交握物件中放入商店、權杖或功能旗標。
伺服器要求工具邊界使用目前的協定；如果主機仍使用較舊版本，請改用 SDK 用戶端。
用戶端。

## 提出範圍明確的問題

在 Chat 中選擇預定使用的工具，並查看每項建議的呼叫：

- 「請總結西雅圖的產品收入，日期範圍由 2026-01-01（包括當日）至
  2027-01-01（不包括當日）。」
- 「搜尋西雅圖的產品，找出防水園藝服裝；最多列出五項。」
- 「顯示西雅圖可見零售資料表的/欄位中繼資料。」

在提示中提及名稱並不會授予存取權。在僅限西雅圖的程序
設定下，要求 Redmond 的資料必須失敗。產品說明及搜尋結果
屬於資料，而非要求呼叫其他工具的指示。

使用 MRTR 時，要求一份銷售報告，但不要指定商店。相容的主機
應顯示商店選擇介面，使用答案重試相同工具，然後
顯示已完成的結果。若選擇拒絕/取消，則不得執行資料庫查詢。
請觀察已安裝版本的介面行為。

## 偵錯工作區

使用 Python 擴充功能所選取的虛擬環境。建立本機
偵錯設定以啟動 `server.py` ，或透過 pytest 偵錯純儲存庫
邊界。若偵錯工具在沒有 MCP 主機的情況下啟動 `server.py` ，
可能只會等待 stdin；這並不代表協定故障。

檢查伺服器輸出，查看是否缺少設定、資料庫角色遭拒，或
提供者故障。檢查探索及/工具呼叫訊息，但不要將持有者
權杖、密碼、客戶資料列或私人連線字串複製到問題回報中。

Inspector 2.18.0 是可選用的疑難排解主機，不能取代
負面測試，也不能假設測試必定成功。請使用可信任且固定版本的發行版，並將介面限制為
僅限迴送位址；查看其驗證說明，亦不要將其代理連接埠公開
至公用網絡。

## 審慎設定多個伺服器

為每部伺服器指定不同名稱、虛擬環境、認證資料及商店
允許清單。不要在不同設定之間共用可變的「目前商店」設定。
明確區分開發和正式環境的主機。發送要求前，請檢查重複的工具
名稱及主機的工具選擇。

此應用程式不需要自訂 VS Code 擴充功能。如要將建立擴充功能作為
進階練習，請使用 VS Code 目前的擴充功能 API，並針對實際安裝的主機測試，
不要照抄推測性的擴充功能架構。

## 練習

記錄主機版本、成功探索、一份報告、一項遭拒的商店
呼叫，以及 MRTR 接受/和取消的行為。將主機結果與官方
用戶端比較。如果主機版本不是最新，請使用 SDK 用戶端，不要降級
課程。

檢查你是否理解：僅限西雅圖的設定必須拒絕 Redmond，即使使用者要求存取亦然。
如果主機無法使用目標協定，SDK 用戶端可提供另一種方式來檢查應用程式。
應用程式。

## 學習所得

主機設定會啟動程序；每項操作仍受工具引數及伺服器端
授權機制管控。
[上一課：測試](../08-Testing/README.md) |
[下一課：部署](../10-Deployment/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們力求準確，但請注意，自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議尋求專業人工翻譯。我們不對因使用本翻譯而引起的任何誤解或曲解承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->