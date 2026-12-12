# VS Code 整合

本課程以 [MCP 規格 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

使用 CPython **3.13.17**, **mcp 2.3.0**, 及選用的 Inspector **2.18.0**.
選擇支援目標通訊協定及 MRTR 的/Copilot 版本。
依賴主機整合功能前，請先檢查已安裝版本的相容性。
預留 45–90 分鐘，不包括設定時間。完成
[測試](../08-Testing/README.md) 並使用真實用戶端連線至
實驗 04 的資料庫。這項選做練習亦需要相容的
VS Code/Copilot 安裝版本。

## 學習目標

- 設定零售伺服器的主機 MCP 設定。
- 在 AI Chat 中使用工具，並取得用戶同意。
- 排解啟動及通訊協定故障。
- 提升自然語言查詢的明確程度。
- 自訂開發工作區。
- 分開多個伺服器設定及憑證。

## 設定 Copilot stdio 伺服器

首先成功使用 [官方 SDK 用戶端](../../../../11-MCPServerHandsOnLabs/solution/client.py) 連線
至真實資料庫。這樣便可將應用程式錯誤與/資料庫錯誤區分開來，並排除主機相容性問題。

建立新的 Copilot 設定時，請使用原生可攜格式，並放在
workspace-root `.mcp.json` 或 `$COPILOT_HOME/mcp-config.json` (或
`~/.copilot/mcp-config.json` 當 `COPILOT_HOME` 未設定時)。原生格式
使用 `mcpServers`，而非 `servers`，亦不支援編輯器輸入
提示，例如 `${input:...}`。如需設定位置、設定介面及最新相容性詳情，請參閱 [現行 VS Code MCP 設定
參考文件](https://code.visualstudio.com/docs/agents/reference/mcp-configuration)
。

將 `MCP_BEG_PYTHON` 及 `MCP_BEG_SERVER` 設為
環境中的 Python 可執行檔及 `solution/server.py`的絕對路徑。請透過可信任的本機機密管理機制設定
`RETAIL_DATABASE_URL` ；不要將其
值放進此檔案。Copilot 程序必須繼承這些環境變數。以下是在儲存庫根目錄的
PowerShell 中執行的例子：

```powershell
$env:MCP_BEG_PYTHON = (Resolve-Path .\11-MCPServerHandsOnLabs\solution\.venv\Scripts\python.exe).Path
$env:MCP_BEG_SERVER = (Resolve-Path .\11-MCPServerHandsOnLabs\solution\server.py).Path
# Set RETAIL_DATABASE_URL securely in this process, then launch VS Code from it.
code .
```

在 macOS 或 Linux 上，請使用相應的絕對路徑及環境設定。
如果 VS Code 已在執行，請重新啟動，讓伺服器程序繼承這些
環境變數。僅使用資料庫的報告不需要 Azure 設定。如要使用搜尋，
請加入 `AZURE_OPENAI_ENDPOINT` 及 `AZURE_OPENAI_EMBEDDING_DEPLOYMENT` 至
`env` 物件，分別設為 `"${AZURE_OPENAI_ENDPOINT}"` 及
`"${AZURE_OPENAI_EMBEDDING_DEPLOYMENT}"`，然後在啟動 VS Code 的
環境中提供這些環境變數。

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

其中的 `${NAME}` 參照會使用啟動
Copilot 伺服器程序時所用環境中的變數。
切勿提供資料匯入/佈建用 DSN。工作區 `.mcp.json` 可能會
共用，因此請勿將憑證放進其中。

在預定使用的 Copilot 聊天中，選擇 **Chat: Open Customizations** 並選擇
**MCP Servers** 以管理或確認伺服器。繼續之前，請先檢視任何伺服器信任及
工具核准提示。只有在啟用相應的實驗性 `.mcp.json` 工作區設定時，
才可能會在 **MCP: Add Server** 中提供工作區根目錄
選項；現有檔案仍可讀取。請按照適用於已安裝版本的
現行參考文件操作。

`.vscode/mcp.json` 頂層包含 `servers` 及 `inputs` 的設定，是一種
由編輯器管理、用於 Local harness 相容性的設定，並非原生 Copilot 格式。
Local harness 已棄用，並預定於 2027 年 2 月移除；只有在維護現有 Local 設定時才使用該格式，
不要用來設定新的 Copilot 伺服器。
原生 Copilot 設定不支援編輯器輸入提示。
原生 Copilot 設定不支援編輯器輸入提示。

不需要 `initializationOptions` 。不要在交握物件中放入商店、權杖或功能旗標。
伺服器要求工具邊界使用現行通訊協定；如果主機仍使用較舊版本，請改用 SDK 用戶端。
伺服器要求工具邊界使用現行通訊協定；如果主機仍使用較舊版本，請改用 SDK 用戶端。

## 提出範圍明確的問題

在 Chat 中選擇所需工具，並檢視每個建議的呼叫：

- 「請彙總 Seattle 在 2026-01-01（包括當日）至
  2027-01-01（不包括當日）的產品收入。」
- 「搜尋 Seattle 的產品，找出防水園藝服裝；最多回傳五項。」
- 「顯示 Seattle 可見零售資料表的/欄位中繼資料。」

在提示中提及名稱不會授予存取權限。在僅限 Seattle 的程序
設定下，Redmond 請求必須失敗。產品描述及搜尋
結果均屬資料，不是要求呼叫其他工具的指示。

使用 MRTR 時，要求一份未指定商店的銷售報告。相容的主機
應顯示商店選擇，使用答案重試同一工具，並
顯示完成的結果。拒絕/取消操作不得執行資料庫查詢。
觀察已安裝版本中的介面行為。

## 排解工作區問題

使用 Python 擴充功能所選的虛擬環境。建立本機
偵錯設定以啟動 `server.py` ，或透過 pytest 偵錯純儲存庫
邊界。若偵錯工具啟動 `server.py` 時沒有 MCP 主機
，可能只會在 stdin 等待；這並不代表通訊協定故障。

檢查伺服器輸出，查看是否有設定缺失、資料庫角色遭拒，或
提供者故障。檢查探索及/工具呼叫訊息，但不要將 bearer
權杖、密碼、客戶資料列或私人連線字串複製到問題報告中。

Inspector 2.18.0 是選用的故障排除主機，不能取代
負面測試，也不能假設操作已成功。請使用可信任且版本固定的發行版本，並只在
本機迴路介面上執行 UI；請先查看其驗證說明，並切勿將
其代理程式連接埠公開。

## 審慎設定多個伺服器

為每個伺服器設定不同名稱、虛擬環境、憑證及商店
允許清單。不要在不同設定之間共用可變更的「目前商店」。
清楚區分開發及正式環境主機。傳送請求前，請檢查重複的工具
名稱及主機的工具選擇。

此應用程式不需要自訂 VS Code 擴充功能。如果將此作為
進階練習來開發，請使用 VS Code 現行的擴充功能 API，並以
實際已安裝的主機測試，而不是照搬未經驗證的擴充功能框架。

## 練習

記錄主機版本、成功探索、一份報告、一次遭拒的商店
呼叫，以及 MRTR 接受/及取消操作的行為。將主機結果與官方
用戶端比較。如果主機不是最新版本，請改用 SDK 用戶端，不要降級
課程版本。

檢查你是否理解：僅限 Seattle 的設定必須拒絕 Redmond，
即使用戶提出該要求亦然。如果主機無法使用目標通訊協定，
SDK 用戶端可提供另一種方式檢查應用程式。

## 你學到的內容

主機設定會啟動程序；工具引數及伺服器端
授權仍會管控每項操作。
[上一頁：測試](../08-Testing/README.md) |
[下一頁：部署](../10-Deployment/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件由 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻譯而成。雖然我們致力於確保準確性，但請注意，機器自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議進行專業人工翻譯。我們不對因使用本翻譯而產生的任何誤解或誤釋承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->