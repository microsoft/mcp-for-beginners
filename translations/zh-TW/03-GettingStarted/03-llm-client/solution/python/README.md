# 將模型連接至 MCP 工具

本課程適用於 [MCP 規範 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

透過 Python 用戶端，將模型連接至本機 MCP 計算機。

## 你將學到

讓模型選擇工具並傳回結果，以產生最終答案。

## 先決條件

使用 CPython **3.13.17**, **mcp==2.3.0**, 與 **openai==3.44.0**.
你需要相容於 OpenAI 的服務供應商和已設定的模型。
請參閱 [Python 用戶端範例](../../../02-client/solution/python/README.md)
以瞭解探索和 stdio (標準輸入與輸出).

## 設定並執行

在此目錄中：

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
if (-not (Test-Path .env)) { Copy-Item .env.example .env }
```

在 macOS 或 Linux 上，使用 `source .venv/bin/activate` 和
`[ -e .env ] || cp .env.example .env`。複製步驟會保留現有的
`.env` 檔案。
填入 `OPENAI_BASE_URL`, `OPENAI_API_KEY`以及 `OPENAI_MODEL` 至 `.env`.
使用相容於 OpenAI 的端點，例如 Azure OpenAI 資源的
`https://<resource>.openai.azure.com/openai/v1/`以及你部署的模型名稱。
絕對不要提交 `.env` 或將服務供應商憑證傳送給 MCP 伺服器。
請妥善保管此檔案；向服務供應商發出的請求可能會產生費用。
服務供應商會收到提示、工具說明和工具結果。請使用
非敏感範例，並檢視服務供應商的資料處理政策。

```powershell
python client.py
```

檢視提議的工具名稱和引數，然後輸入 `y` 以核准
呼叫。拒絕呼叫或在非互動式輸入情況下，會安全地停止且不呼叫
工具。用戶端會將模型的最終答案輸出至 `Add 2 to 20`。正確的
算術結果是 `22`，但模型的措辭和行為可能有所不同。

用戶端會透過 `server.py` 使用 stdio 啟動，明確探索新版
伺服器，向模型提供工具結構描述，並在執行所選的 MCP 工具前先詢問，
再將工具結果傳回服務供應商，以產生最終答案。
未知的工具名稱和格式錯誤的 JSON 引數都會明確地觸發錯誤。

## 疑難排解

如果缺少必要的 `OPENAI_` 變數，請確認 `.env` 位於此
目錄中，且包含端點、API 金鑰和已部署的模型名稱。如果
服務供應商拒絕請求，請確認這些值和部署項目的
可用性，但不要分享你的金鑰。

## 你學到並驗證的內容

模型會選擇工具；MCP 用戶端會執行工具。工具結構描述會描述
其輸入參數。保留原始的 assistant 工具呼叫及其
`tool_call_id` (用來將結果連結至呼叫的識別碼) 於服務供應商的
對話中，模型就能使用結果，而非自行猜測。

從 [共用的 Python 測試](../../../tests/python/README.md) 執行，位置在
儲存庫根目錄。離線服務供應商模擬程式會透過 `add(2, 20)` 使用
真實的 SDK 用戶端提出請求，並驗證 `22` 結果會傳回服務供應商。
即時雲端執行需要服務供應商憑證和已部署的模型。

來源模式： [官方 SDK 用戶端](https://py.sdk.modelcontextprotocol.io/client/).

## 測驗理解程度

誰會執行模型選擇的工具？MCP 用戶端會呼叫 MCP 伺服器，
然後將結果傳回模型。

## 摘要

用戶端會執行模型選擇的工具，並將結果傳回模型。

## 接下來

繼續學習 [在 VS Code 中使用伺服器」}](../../../04-vscode/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
此文件已使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們努力追求準確性，但請注意自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應視為權威來源。對於關鍵資訊，建議採用專業人工翻譯。我們不對因使用此翻譯所產生的任何誤解或誤譯承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->