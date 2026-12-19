# VS Code 整合

本課程以 [MCP 規格 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

使用 CPython **3.13.17**, **mcp 2.3.0**, 及可選用的 Inspector **2.18.0**.
選擇支援目標通訊協定及 MRTR 的 VS Code/Copilot 版本。
在依賴主機整合功能前，請先檢查已安裝版本的相容性。
預留 45–90 分鐘，不包括設定時間。請先完成
[測試](../08-Testing/README.md) 並使用真實用戶端連接
實驗 04 的資料庫。此可選練習亦需要相容的
VS Code/Copilot 安裝版本。

## 學習目標

- 為零售伺服器設定主機 MCP 設定。
- 取得使用者同意後，在 AI Chat 中使用工具。
- 為啟動及通訊協定故障進行除錯。
- 提高自然語言查詢的明確程度。
- 自訂開發工作區。
- 分開多個伺服器設定及憑證。

## 設定 Copilot stdio 伺服器

首先使用 [官方 SDK 用戶端](../../../../11-MCPServerHandsOnLabs/solution/client.py) 成功連接
真實資料庫。這樣便可將應用程式錯誤與/資料庫錯誤區分開來，亦可排除主機相容性問題。

建立新的 Copilot 設定時，請在
工作區根目錄 `.mcp.json` 或 `$COPILOT_HOME/mcp-config.json` (或
`~/.copilot/mcp-config.json` （在 `COPILOT_HOME` 未設定時)）使用原生可攜格式。原生格式
使用 `mcpServers`而非 `servers`，且不支援編輯器輸入
提示，例如 `${input:...}`。有關設定位置、設定介面及目前相容性的詳細資料，請參閱 [目前的 VS Code MCP 設定
參考資料](https://code.visualstudio.com/docs/agents/reference/mcp-configuration)
。

將 `MCP_BEG_PYTHON` 及 `MCP_BEG_SERVER` 設為
環境中的 Python 可執行檔及 `solution/server.py`的絕對路徑。透過
`RETAIL_DATABASE_URL` 受信任的本機密碼機制設定；請勿將其
值放入此檔案。Copilot 程序必須繼承這些環境變數。以下以從
存放庫根目錄的 PowerShell 執行為例：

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

此處的 `${NAME}` 參照會使用啟動
Copilot 伺服器程序的環境變數。
切勿提供資料擷取/佈建 DSN。工作區 `.mcp.json` 可能會被
共用，因此請勿將憑證放入其中。

在指定的 Copilot 聊天中，使用 **聊天：開啟自訂項目** 並選擇
**MCP 伺服器** 以管理或檢查伺服器。繼續操作前，請先檢視任何伺服器信任及
工具核准提示。只有在啟用相應的實驗性 `.mcp.json` 工作區設定時，
才可能會在 **MCP：新增伺服器** 中提供 workspace-root；現有檔案仍可讀取。請依照
目前版本的參考資料，操作已安裝版本的介面。
。

`.vscode/mcp.json` 使用頂層 `servers` 及 `inputs` 的設定是
由編輯器管理、供 Local harness 相容性使用的設定，並非原生
Copilot 格式。Local harness 已棄用，並預定於
2027 年 2 月移除；此格式僅供維護現有的 Local 設定使用，請勿
用來設定新的 Copilot 伺服器。
原生 Copilot 設定不支援編輯器輸入提示。

不需要 `initializationOptions` 。請勿在握手物件中放入商店、權杖或功能旗標。
伺服器要求工具邊界使用目前的通訊協定；如果主機仍使用較舊版本，請改用 SDK 用戶端。
。

## 提出範圍明確的問題

在 Chat 中選擇所需工具，並檢視每個擬執行的呼叫：

- 「請彙整西雅圖的產品收入，日期範圍由 2026-01-01（含）至
  2027-01-01（不含）。」
- 「搜尋西雅圖的產品，找出防水園藝服裝；最多回傳五項。」
- 「顯示西雅圖可見零售資料表的/欄位中繼資料。」

在提示中提及名稱並不會授予存取權限。在僅限西雅圖的程序
設定下，對 Redmond 的要求必須失敗。產品說明及搜尋
結果是資料，而非呼叫其他工具的指示。

使用 MRTR 時，請要求銷售報告，但不要指定商店。相容的主機
應顯示商店選擇，收到答案後以相同工具重試，並
顯示已完成的結果。拒絕/或取消都不得執行資料庫查詢。
請觀察已安裝版本的使用者介面行為。

## 為工作區除錯

使用 Python 擴充功能所選取的虛擬環境。建立本機
除錯設定，以啟動 `server.py` 或透過 pytest 對純存放庫
邊界進行除錯。若除錯器在沒有 MCP 主機的情況下啟動 `server.py` ，
可能只是在等待 stdin；這並不能證明通訊協定故障。

檢查伺服器輸出，查看是否有缺少設定、資料庫角色遭拒或
提供者故障。檢查探索及/工具呼叫訊息時，切勿複製持有人
權杖、密碼、客戶資料列或私人連線字串到問題回報中。

Inspector 2.18.0 是可選的疑難排解主機，不能取代
負面測試，也不應假定它必定成功。請使用受信任且固定版本的發佈版本，並採用
僅限 loopback 的使用者介面，檢視其驗證指示，切勿將
其代理連接埠公開至互聯網。

## 有計劃地設定多個伺服器

為每個伺服器指定不同名稱、虛擬環境、憑證及商店
允許清單。請勿在不同設定之間共用可變更的「目前商店」。
讓開發及生產主機明確區分。傳送要求前，請檢查重複的工具
名稱及主機的工具選擇。

此應用程式不需要自訂 VS Code 擴充功能。如果要將建立擴充功能作為
進階練習，請使用 VS Code 目前的擴充功能 API，並以
實際安裝的主機進行測試，而不要照搬推測中的擴充功能架構。

## 練習

記錄主機版本、成功探索、一份報告、一次遭拒的商店
呼叫，以及 MRTR 的接受/或取消行為。將主機結果與官方
用戶端比較。如果主機並非目前版本，請使用 SDK 用戶端，而不要降級
課程版本。

檢查你是否理解：僅限西雅圖的設定必須拒絕 Redmond，
即使使用者提出要求亦然。如果主機無法使用目標通訊協定，
SDK 用戶端可提供另一種檢查應用程式的方法。

## 學習所得

主機設定會啟動程序；每項操作仍受工具引數及伺服器端
授權規則管控。
[上一課：測試](../08-Testing/README.md) |
[下一課：部署](../10-Deployment/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們力求準確，但請注意，自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議尋求專業人工翻譯。我們不對因使用本翻譯而引起的任何誤解或曲解承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->