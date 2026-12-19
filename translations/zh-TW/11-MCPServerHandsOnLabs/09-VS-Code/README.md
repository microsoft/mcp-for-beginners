# VS Code 整合

本課程以 [MCP 規格 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

使用 CPython **3.13.17**, **mcp 2.3.0**, 以及選用的 Inspector **2.18.0**.
選擇支援目標通訊協定與 MRTR 的 VS Code/Copilot 組建版本。
確認已安裝組建版本的相容性，再依賴主機整合功能。
預留 45–90 分鐘，不含設定時間。完成
[測試](../08-Testing/README.md) 並使用
實際資料庫。此選用練習也需要相容的
VS Code/Copilot 安裝版本。

## 學習目標

- 為零售伺服器設定主機 MCP 設定。
- 在取得使用者同意後，使用工具。
- 除錯啟動與通訊協定失敗問題。
- 提升自然語言查詢的明確程度。
- 自訂開發工作區。
- 區隔多個伺服器設定與憑證。

## 設定 Copilot stdio 伺服器

先使用 [官方 SDK 用戶端](../../../../11-MCPServerHandsOnLabs/solution/client.py) 成功連線至
實際資料庫。這可將應用程式/資料庫錯誤與主機相容性問題區分開來。

若要建立新的 Copilot 設定，請在
workspace-root `.mcp.json` 或 `$COPILOT_HOME/mcp-config.json` (或
`~/.copilot/mcp-config.json` 在 `COPILOT_HOME` 未設定時)。原生格式
使用 `mcpServers`而非 `servers`，且不支援編輯器輸入
提示，例如 `${input:...}`。請參閱 [目前的 VS Code MCP 設定
參考文件](https://code.visualstudio.com/docs/agents/reference/mcp-configuration)
以瞭解設定位置、設定介面與目前的相容性詳細資訊。

將 `MCP_BEG_PYTHON` 和 `MCP_BEG_SERVER` 設為
環境中 Python 可執行檔與 `solution/server.py`。設定
`RETAIL_DATABASE_URL` 透過受信任的本機密碼管理機制；請勿將其
值放入此檔案。Copilot 程序必須繼承這些變數。以下以從
存放庫根目錄的 PowerShell 執行為例：

```powershell
$env:MCP_BEG_PYTHON = (Resolve-Path .\11-MCPServerHandsOnLabs\solution\.venv\Scripts\python.exe).Path
$env:MCP_BEG_SERVER = (Resolve-Path .\11-MCPServerHandsOnLabs\solution\server.py).Path
# Set RETAIL_DATABASE_URL securely in this process, then launch VS Code from it.
code .
```

在 macOS 或 Linux 上，請使用相應的絕對路徑與環境設定。
如果 VS Code 已在執行，請重新啟動，讓伺服器程序繼承這些
變數。僅產生資料庫報告不需要 Azure 設定。若要使用搜尋，
請加入 `AZURE_OPENAI_ENDPOINT` 和 `AZURE_OPENAI_EMBEDDING_DEPLOYMENT` 至
`env` 物件，分別設為 `"${AZURE_OPENAI_ENDPOINT}"` 和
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

這些 `${NAME}` 參照會使用啟動
Copilot 伺服器程序的環境變數。
絕不可提供資料匯入/佈建 DSN。工作區 `.mcp.json` 可能會
共用，因此請勿將憑證放入其中。

在預定使用的 Copilot 聊天中，使用 **聊天：開啟自訂項目** 並選取
**MCP 伺服器** 來管理或確認伺服器。繼續之前，請檢閱任何伺服器信任與
工具核准提示。只有在啟用相應的實驗性 `.mcp.json` workspace-root
時，才可能會在 **MCP：新增伺服器** 中提供；不過仍可讀取現有檔案。請依照
目前參考文件中適用於已安裝組建版本的介面操作。
並遵循目前參考文件中適用於已安裝組建版本的介面說明。

`.vscode/mcp.json` 具有頂層 `servers` 和 `inputs` 的是
由編輯器管理、供 Local harness 相容性使用的設定，不是原生的
Copilot 格式。Local harness 已棄用，預計於
2027 年 2 月移除；僅在維護既有 Local 設定時使用此格式，請勿用它
來設定新的 Copilot 伺服器。
原生 Copilot 設定不支援編輯器輸入提示。

不需要 `initializationOptions` 。請勿將商店、權杖或功能旗標放入交握物件。伺服器要求工具
邊界使用目前的通訊協定；若主機仍使用較舊的修訂版本，請改用 SDK 用戶端。
所需。若主機仍使用較舊的修訂版本，請改用 SDK 用戶端。

## 提出範圍明確的問題

在聊天中，選取預定使用的工具，並檢閱每個提議的呼叫：

- 「請摘要西雅圖的產品營收，期間從 2026-01-01（含）到
  2027-01-01（不含）。」
- 「搜尋西雅圖的商品，找出防水園藝服飾；最多回傳五項。」
- 「顯示西雅圖可見零售資料表的/欄位中繼資料。」

在提示中提及名稱並不會授予存取權。在僅限西雅圖的程序
設定下，對 Redmond 的要求必須失敗。產品說明與搜尋
結果是資料，而非要求呼叫其他工具的指示。

對 MRTR，請求產生銷售報告時不要指定商店。相容的主機
應顯示商店選擇介面，使用答案重試相同工具，並
顯示完成的結果。選擇拒絕/或取消都不得執行資料庫查詢。
觀察已安裝組建版本中的介面行為。

## 除錯工作區

使用 Python 擴充功能選取的虛擬環境。建立本機
偵錯設定，以啟動 `server.py` 或透過 pytest 除錯純存放庫
邊界。若偵錯工具啟動時 `server.py` 沒有 MCP 主機
可能只是在等待 stdin；這不代表通訊協定故障。

檢查伺服器輸出，確認是否有缺少設定、資料庫角色遭拒，或
提供者故障。檢查探索與/工具呼叫訊息，但不要將 bearer
權杖、密碼、客戶資料列或私有連線字串複製到問題回報中。

Inspector 2.18.0 是選用的疑難排解主機，不能取代
負向測試，也不應假設測試必定成功。請使用可信任且固定版本的發行版，並使用
僅限 loopback 的介面、檢閱其驗證說明，且勿將
其 Proxy 連接埠公開至網際網路。

## 審慎設定多個伺服器

為每部伺服器指定不同的名稱、虛擬環境、憑證與商店
允許清單。不同設定之間不要共用可變動的「目前商店」。
讓開發與正式環境的主機明顯區隔。傳送要求前，請檢查重複的工具
名稱及主機的工具選取設定。

此應用程式不需要自訂 VS Code 擴充功能。若要將建立擴充功能作為
進階練習，請使用 VS Code 目前的擴充功能 API，並以
實際安裝的主機進行測試，不要照搬臆測的擴充功能架構。

## 練習

記錄主機版本、成功探索、一份報告、一個遭拒的商店
呼叫，以及 MRTR 的接受/與取消行為。將主機結果與官方
用戶端的結果比較。若主機不是最新版，請改用 SDK 用戶端，而不是降級
課程版本。

檢查你的理解：僅限西雅圖的設定必須拒絕 Redmond，
即使使用者提出此要求也一樣。若主機無法使用目標通訊協定，
SDK 用戶端可提供另一種方式來檢查應用程式。

## 你學到的內容

主機設定會啟動程序；工具引數與伺服器端
授權仍會控管每項操作。
[上一課：測試](../08-Testing/README.md) |
[下一課：部署](../10-Deployment/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
此文件已使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們努力追求準確性，但請注意自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應視為權威來源。對於關鍵資訊，建議採用專業人工翻譯。我們不對因使用此翻譯所產生的任何誤解或誤譯承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->