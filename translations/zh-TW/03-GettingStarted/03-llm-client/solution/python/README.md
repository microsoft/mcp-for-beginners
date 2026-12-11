# 將模型連接至 MCP 工具

本課程以 [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

透過 Python 用戶端，將模型連接至本機 MCP 計算機。

## 您將學到

讓模型選擇工具並傳回結果，以產生最終答覆。

## 先決條件

使用 CPython **3.13.17**, **mcp==2.3.0**, 和 **openai==3.44.0**.
您需要 OpenAI 相容的提供者，以及已設定好的模型。
請參閱 [Python 用戶端範例](../../../02-client/solution/python/README.md)
以進行探索和 stdio (標準輸入與輸出).

## 設定並執行

在此目錄中執行：

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
if (-not (Test-Path .env)) { Copy-Item .env.example .env }
```

在 macOS 或 Linux 上，請使用 `source .venv/bin/activate` 和
`[ -e .env ] || cp .env.example .env`。複製步驟會保留現有的
`.env` 檔案。
填入 `OPENAI_BASE_URL`, `OPENAI_API_KEY`和 `OPENAI_MODEL` 中 `.env`.
使用 OpenAI 相容的端點，例如 Azure OpenAI 資源的
`https://<resource>.openai.azure.com/openai/v1/`，以及您部署的模型名稱。
切勿提交 `.env` 或將提供者憑證傳送給 MCP 伺服器。
請妥善保管此檔案；提供者請求可能會產生費用。
提供者會收到提示、工具說明和工具結果。請使用
非敏感範例，並檢閱提供者的資料處理政策。

```powershell
python client.py
```

檢閱建議的工具名稱和引數，然後輸入 `y` 以核准
呼叫。拒絕或非互動式輸入會以安全失敗方式處理，不會呼叫
工具。用戶端會將模型的最終答覆印到 `Add 2 to 20`。正確的
算術結果是 `22`，但模型的措辭和行為可能有所不同。

用戶端會啟動 `server.py` ，透過 stdio 明確探索新版
伺服器，向模型提供其工具結構描述，並在執行所選 MCP
工具前先詢問，然後將工具結果傳回提供者以產生最終答覆。
未知的工具名稱和格式錯誤的 JSON 引數會明確報錯。

## 疑難排解

如果缺少必要的 `OPENAI_` 變數，請確認 `.env` 位於此
目錄中，且包含端點、API 金鑰和已部署的模型名稱。如果
提供者拒絕請求，請確認這些值及部署的
可用性，且不要分享您的金鑰。

## 您學到並驗證的內容

模型會選擇工具；MCP 用戶端會執行該工具。工具結構描述會描述
其輸入參數。請在提供者的
`tool_call_id` (對話中保留原始的 assistant 工具呼叫及其識別碼（將結果連結至呼叫的識別碼）) ，如此一來
模型就能使用結果，而不是自行猜測。

從 [共用的 Python 測試](../../../tests/python/README.md) 執行
儲存庫根目錄。離線提供者模擬會透過 `add(2, 20)` 一個
真正的 SDK 用戶端發出請求，並驗證 `22` 結果會傳回提供者。
即時雲端執行需要提供者憑證和已部署的模型。

程式碼模式： [官方 SDK 用戶端](https://py.sdk.modelcontextprotocol.io/client/).

## 確認您是否理解

誰會執行模型所選的工具？MCP 用戶端會呼叫 MCP 伺服器，
然後將結果傳回模型。

## 摘要

用戶端會執行模型所選的工具，並將結果傳回模型。

## 接下來

繼續學習 [在 VS Code 中使用伺服器](../../../04-vscode/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
此文件已使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們努力追求準確性，但請注意自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應視為權威來源。對於關鍵資訊，建議採用專業人工翻譯。我們不對因使用此翻譯所產生的任何誤解或誤譯承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->