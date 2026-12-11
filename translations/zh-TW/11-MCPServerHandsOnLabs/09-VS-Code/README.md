# VS Code 整合

本課程以 [MCP 規格 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

使用 CPython **3.13.17**, **mcp 2.3.0**, 以及選用的 Inspector **2.18.0**.
選擇一個/支援目標通訊協定與 MRTR 的 VS Code Copilot 版本。
在依賴主機整合功能之前，請先確認已安裝版本的相容性。
不含設定時間，需 45–90 分鐘。請完成
[測試](../08-Testing/README.md) 並使用真實用戶端連線至
實驗 04 的資料庫。這項選做練習也需要相容的
VS Code/Copilot 安裝版本。

## 學習目標

- 為零售伺服器設定主機 MCP 設定。
- 在取得使用者同意後，從 AI Chat 使用工具。
- 偵錯啟動與通訊協定錯誤。
- 提升自然語言查詢的明確程度。
- 自訂開發工作區。
- 分開設定多個伺服器組態與認證資料。

## 設定 Copilot stdio 伺服器

首先，使用 [官方 SDK 用戶端](../../../../11-MCPServerHandsOnLabs/solution/client.py) 成功連線
至真實資料庫。如此可將應用程式錯誤與/資料庫錯誤區分開來，也能排除主機相容性問題。

建立新的 Copilot 組態時，請在
工作區根目錄 `.mcp.json` 中使用原生可攜格式， `$COPILOT_HOME/mcp-config.json` (或
`~/.copilot/mcp-config.json` 若 `COPILOT_HOME` 未設定)。原生格式
使用 `mcpServers`而非 `servers`，且不支援編輯器輸入
提示，例如 `${input:...}`。如需組態位置、設定 UI 與目前的相容性詳細資訊，請參閱 [目前的 VS Code MCP 組態
參考資料](https://code.visualstudio.com/docs/agents/reference/mcp-configuration)
。

將 `MCP_BEG_PYTHON` 與 `MCP_BEG_SERVER` 設為
環境中 Python 可執行檔及 `solution/server.py`的絕對路徑。請透過可信任的本機祕密管理機制設定
`RETAIL_DATABASE_URL` ；不要將其
值寫入此檔案。Copilot 程序必須繼承這些環境變數。以下是在
存放庫根目錄的 PowerShell 中執行的範例：

```powershell
$env:MCP_BEG_PYTHON = (Resolve-Path .\11-MCPServerHandsOnLabs\solution\.venv\Scripts\python.exe).Path
$env:MCP_BEG_SERVER = (Resolve-Path .\11-MCPServerHandsOnLabs\solution\server.py).Path
# Set RETAIL_DATABASE_URL securely in this process, then launch VS Code from it.
code .
```

在 macOS 或 Linux 上，請使用相應的絕對路徑與環境設定。
如果 VS Code 已在執行，請重新啟動，讓伺服器程序能繼承這些
環境變數。僅使用資料庫的報表不需要 Azure 設定。若要使用搜尋，
請新增 `AZURE_OPENAI_ENDPOINT` 與 `AZURE_OPENAI_EMBEDDING_DEPLOYMENT` 至
`env` 物件，分別設為 `"${AZURE_OPENAI_ENDPOINT}"` 與
`"${AZURE_OPENAI_EMBEDDING_DEPLOYMENT}"`，然後在啟動 VS Code 的環境中提供這些環境變數。
中。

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
絕不可提供資料匯入用的/佈建 DSN。工作區 `.mcp.json` 可能會被
共用，因此請勿將認證資料放在其中。

在預期使用的 Copilot 聊天中，選擇 **Chat: Open Customizations** 並選取
**MCP Servers** 以管理或確認伺服器。繼續操作前，請檢視伺服器信任與
工具核准提示。工作區根目錄中的 `.mcp.json` 可能只會在
MCP: Add Server <strong>中提供</strong> ；前提是已啟用相應的實驗性
工作區設定。即使如此，仍可讀取現有檔案。請依照目前參考資料，確認已安裝版本的 UI。
。

`.vscode/mcp.json` 搭配頂層 `servers` 與 `inputs` 的是
由編輯器管理、供 Local harness 相容性使用的組態，而非原生
Copilot 格式。Local harness 已棄用，預定於
2027 年 2 月移除；僅在維護現有 Local 設定時使用該格式，
不要用它來設定新的 Copilot 伺服器。
原生 Copilot 組態不支援編輯器輸入提示。

不需要 `initializationOptions` 。請勿在交握物件中放入商店、權杖或功能旗標
。伺服器要求工具邊界使用目前的通訊協定；若主機仍使用較舊版本，請改用 SDK 用戶端。
。

## 提出範圍明確的問題

在 Chat 中選取預期使用的工具，並檢視每個提議的呼叫：

- 「針對 Seattle，彙整 2026-01-01（含）至
  2027-01-01（不含）的產品營收。」
- 「搜尋 Seattle 的產品，找出防水園藝服飾；最多回傳五項。」
- 「顯示 Seattle 的可見零售資料表/欄位中繼資料。」

在提示中提及名稱不會授予存取權。在僅允許 Seattle 的程序
組態下，對 Redmond 的請求必須失敗。產品描述與搜尋
結果都是資料，不是要求呼叫其他工具的指示。

使用 MRTR 時，請在不指定商店的情況下要求銷售報表。相容的主機
應顯示商店選擇項目，收到回答後以相同工具重試，並
顯示完成的結果。拒絕/或取消時，不得執行資料庫查詢。
請觀察已安裝版本中的 UI 行為。

## 偵錯工作區

使用 Python 擴充功能所選取的虛擬環境。建立本機偵錯
組態以啟動 `server.py` ，或透過 pytest 偵錯純粹的存放庫
邊界。若偵錯工具啟動 `server.py` 時沒有 MCP 主機，
可能只會等待 stdin；這並不代表通訊協定發生錯誤。

檢查伺服器輸出，確認是否缺少設定、資料庫角色遭拒或
提供者失敗。檢查探索與/工具呼叫訊息，但不要將持有人
權杖、密碼、客戶資料列或私有連線字串複製到問題回報中。

Inspector 2.18.0 是選用的疑難排解主機，不能取代
負向測試，也不能假定一定成功。請使用可信任且固定版本的發行版，並
僅使用迴路介面的 UI、檢視其驗證說明，且不要將
其 Proxy 連接埠公開至網際網路。

## 謹慎設定多個伺服器

為每個伺服器指定不同的名稱、虛擬環境、認證資料與商店
允許清單。不要讓多個組態共用可變動的「目前商店」設定。
讓開發與正式環境主機清楚區分。傳送請求前，請檢查重複的工具
名稱，以及主機的工具選取狀態。

此應用程式不需要自訂 VS Code 擴充功能。若要將建立擴充功能作為
進階練習，請使用 VS Code 目前的擴充功能 API，並以
實際安裝的主機進行測試，而不是照搬臆測的擴充功能架構。

## 練習

記錄主機版本、成功探索的結果、一份報表、一次遭拒的商店
呼叫，以及 MRTR 接受/或取消的行為。將主機結果與官方
用戶端比較。如果主機版本不是目前版本，請使用 SDK 用戶端，而非將
課程降版。

確認你是否理解：僅允許 Seattle 的組態必須拒絕 Redmond，
即使使用者提出該要求也一樣。若主機無法使用目標通訊協定，
SDK 用戶端可提供另一種方式來檢查應用程式。

## 學習重點

主機組態會啟動程序；每項操作仍由工具引數與伺服器端
授權機制控管。
[上一課：測試](../08-Testing/README.md) |
[下一課：部署](../10-Deployment/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
此文件已使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們努力追求準確性，但請注意自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應視為權威來源。對於關鍵資訊，建議採用專業人工翻譯。我們不對因使用此翻譯所產生的任何誤解或誤譯承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->