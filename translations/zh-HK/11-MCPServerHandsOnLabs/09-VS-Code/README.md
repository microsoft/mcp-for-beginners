# VS Code 整合

本課程以 [MCP 規格 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

使用 CPython **3.13.17**, **mcp 2.3.0**, 及可選用的 Inspector **2.18.0**.
選擇一個 VS Code/Copilot 組建版本，並確保它支援目標通訊協定及 MRTR。
依賴主機整合前，請先檢查已安裝組建版本的相容性。
預留 45–90 分鐘，不包括設定時間。請完成
[測試](../08-Testing/README.md) 並使用
lab 04 的資料庫執行真正的用戶端。此可選練習亦需要相容的
VS Code/Copilot 安裝版本。

## 學習目標

- 為零售伺服器設定主機 MCP 設定。
- 在 AI Chat 中取得用戶同意後使用工具。
- 偵錯啟動及通訊協定故障。
- 提升自然語言查詢的具體程度。
- 自訂開發工作區。
- 分開設定多個伺服器及憑證。

## 設定 Copilot stdio 伺服器

首先成功執行 [官方 SDK 用戶端](../../../../11-MCPServerHandsOnLabs/solution/client.py) ，並使用
真正的資料庫。這樣便可將應用程式錯誤與/資料庫錯誤區分開來，避免混淆主機相容性問題。

建立新的 Copilot 設定時，請在
workspace-root `.mcp.json` 或 `$COPILOT_HOME/mcp-config.json` (或
`~/.copilot/mcp-config.json` 當 `COPILOT_HOME` 未有設定)。原生格式
使用 `mcpServers`，而非 `servers`，亦不支援編輯器輸入
提示，例如 `${input:...}`。請參閱 [目前的 VS Code MCP 設定
參考資料](https://code.visualstudio.com/docs/agents/reference/mcp-configuration)
以了解設定位置、設定介面及目前的相容性詳情。

將 `MCP_BEG_PYTHON` 及 `MCP_BEG_SERVER` 設為
環境的 Python 可執行檔及 `solution/server.py`的絕對路徑。透過可信任的本機密碼管理機制設定
`RETAIL_DATABASE_URL` ；不要將其
值放入此檔案。Copilot 程序必須繼承這些變數。以下是在
存放庫根目錄的 PowerShell 中執行的例子：

```powershell
$env:MCP_BEG_PYTHON = (Resolve-Path .\11-MCPServerHandsOnLabs\solution\.venv\Scripts\python.exe).Path
$env:MCP_BEG_SERVER = (Resolve-Path .\11-MCPServerHandsOnLabs\solution\server.py).Path
# Set RETAIL_DATABASE_URL securely in this process, then launch VS Code from it.
code .
```

在 macOS 或 Linux 上，請使用相應的絕對路徑及環境設定。
如果 VS Code 已在執行，請重新啟動，讓伺服器程序繼承這些
變數。僅產生資料庫報告不需要 Azure 設定。若要使用搜尋，
請加入 `AZURE_OPENAI_ENDPOINT` 及 `AZURE_OPENAI_EMBEDDING_DEPLOYMENT` 至
`env` 物件，分別設為 `"${AZURE_OPENAI_ENDPOINT}"` 及
`"${AZURE_OPENAI_EMBEDDING_DEPLOYMENT}"`，然後在啟動 VS Code 的環境中提供這些變數。
環境中。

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

這些 `${NAME}` 參照會使用啟動
Copilot 伺服器程序的環境變數。
切勿提供資料擷取用的/佈建 DSN。工作區 `.mcp.json` 可能會被
共用，因此不要將憑證放在其中。

在指定的 Copilot 聊天中，使用 **Chat: Open Customizations** 並選取
**MCP Servers** 以管理或確認伺服器。繼續前，請先檢視伺服器信任及
工具核准提示。只有在啟用相應的實驗性 `.mcp.json` 設定時，才可能會在
中提供工作區根目錄 **MCP: Add Server** ；現有檔案仍可讀取。請按照
目前的參考資料，了解已安裝組建版本的介面。
（按已安裝組建版本的介面操作。）

`.vscode/mcp.json` 包含頂層 `servers` 及 `inputs` 的設定，是
由編輯器管理、供 Local harness 相容性使用的設定，而非原生
Copilot 格式。Local harness 已棄用，預計於
2027 年 2 月移除；此格式只應用於維護現有的 Local 設定，不應
用於設定新的 Copilot 伺服器。
原生 Copilot 設定不支援編輯器輸入提示。

不需要 `initializationOptions` 。不要在握手物件中放入商店、權杖或功能旗標。伺服器要求工具
邊界使用目前的通訊協定；如果主機仍使用較舊版本，請改用 SDK 用戶端。
（請使用 SDK 用戶端。）

## 提出有明確範圍的問題

在 Chat 中選取所需工具，並檢視每個建議的呼叫：

- 「針對 Seattle，整理 2026-01-01（含）至
  2027-01-01（不含）的產品收入。」
- 「搜尋 Seattle 的產品，找出防水園藝服裝；最多回傳五項。」
- 「顯示 Seattle 可見零售資料表的/欄位中繼資料。」

在提示中提及名稱不會授予存取權。在僅限 Seattle 的程序
設定下，對 Redmond 的請求必須失敗。產品說明及搜尋
結果都是資料，不是要求呼叫其他工具的指示。

對於 MRTR，請要求產生銷售報告，但不要指定商店。相容的主機
應顯示商店選擇介面，使用答案重試相同工具，然後
顯示完成的結果。拒絕/或取消都不得執行資料庫查詢。
請留意已安裝組建版本的介面行為。

## 偵錯工作區

使用 Python 擴充功能所選取的虛擬環境。建立本機
偵錯設定以啟動 `server.py` ，或透過 pytest 偵錯純存放庫
邊界。若偵錯工具在沒有 MCP 主機的情況下啟動 `server.py` ，
可能只是在等候 stdin；這並不代表通訊協定故障。

檢查伺服器輸出，查看是否有缺少設定、資料庫角色遭拒，或
提供者故障。檢查探索及/工具呼叫訊息時，切勿將承載者
權杖、密碼、客戶資料列或私人連線字串複製到問題報告中。

Inspector 2.18.0 是可選的疑難排解主機，不能取代
負面測試，也不應假定測試成功。請使用可信任且固定版本的發行版，並
只使用迴路介面，遵循其驗證指示，亦不要將
代理連接埠公開到互聯網。

## 有計劃地設定多個伺服器

為每個伺服器指定不同名稱、虛擬環境、憑證及商店
允許清單。不要在各個設定之間共用可變的「目前商店」值。
清楚區分開發與正式環境主機。傳送請求前，請檢查重複的工具
名稱及主機的工具選擇。

此應用程式不需要自訂 VS Code 擴充功能。如果要將建立擴充功能作為
進階練習，請使用 VS Code 目前的擴充功能 API，並針對實際安裝的主機測試，
而不要照搬推測中的擴充功能架構。

## 練習

記錄主機版本、成功探索、一次報告、一次遭拒的商店
呼叫，以及 MRTR 的接受/和取消行為。將主機結果與官方
用戶端比較。如果主機並非最新版本，請使用 SDK 用戶端，而不要將課程
降級。

檢查你是否理解：僅限 Seattle 的設定必須拒絕 Redmond，
即使用戶提出相關要求亦然。如果主機無法使用目標通訊協定，
SDK 用戶端可提供另一種檢查應用程式的方法。

## 學習總結

主機設定會啟動程序；每項操作仍受工具引數及伺服器端
授權規則管限。
[上一課：測試](../08-Testing/README.md) |
[下一課：部署](../10-Deployment/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件由 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻譯而成。雖然我們致力於確保準確性，但請注意，機器自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議進行專業人工翻譯。我們不對因使用本翻譯而產生的任何誤解或誤釋承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->