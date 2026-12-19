# 將模型連接至 MCP 工具

本課程針對 [MCP 規格 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

透過 Python 用戶端，將模型連接至本機 MCP 計算機。

## 你將學到

讓模型選取工具並傳回結果，以生成最終答案。

## 先決條件

使用 CPython **3.13.17**, **mcp==2.3.0**, 及 **openai==3.44.0**.
你需要 OpenAI 相容的供應商及已設定的模型。
請參閱 [Python 用戶端範例](../../../02-client/solution/python/README.md)
以了解探索及 stdio (標準輸入和輸出).

## 設定及執行

在此目錄中：

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
if (-not (Test-Path .env)) { Copy-Item .env.example .env }
```

在 macOS 或 Linux 上，請使用 `source .venv/bin/activate` 及
`[ -e .env ] || cp .env.example .env`。複製步驟會保留現有的
`.env` 檔案。
填寫 `OPENAI_BASE_URL`, `OPENAI_API_KEY`及 `OPENAI_MODEL` 中的 `.env`.
使用 OpenAI 相容的端點，例如 Azure OpenAI 資源的
`https://<resource>.openai.azure.com/openai/v1/`，以及已部署的模型名稱。
切勿提交 `.env` 或將供應商憑證傳送至 MCP 伺服器。
請將檔案保密；供應商請求可能會產生費用。
供應商會收到提示、工具說明及工具結果。請使用
非敏感範例，並查看供應商的資料處理政策。

```powershell
python client.py
```

查看建議的工具名稱和引數，然後輸入 `y` 以批准該
呼叫。拒絕批准或非互動式輸入會安全地停止流程，不會呼叫
工具。用戶端會將模型的最終答案輸出至 `Add 2 to 20`。正確的
算術結果是 `22`，但模型的措辭和行為可能有所不同。

用戶端會啟動 `server.py` 透過 stdio 明確探索現代化的
伺服器，向模型提供工具結構描述，並在執行所選的 MCP
工具前先徵求批准，然後將工具結果傳回供應商以生成最終答案。
未知工具名稱及格式錯誤的 JSON 引數會明確報錯。

## 疑難排解

如果必要的 `OPENAI_` 變數缺失，請檢查 `.env` 是否位於此
目錄中，並包含端點、API 金鑰及已部署的模型名稱。如果
供應商拒絕請求，請檢查這些值及部署是否可用，切勿分享你的金鑰。
供應商會收到提示、工具說明及工具結果。請使用

## 你將學到並驗證的內容

模型會選取工具；MCP 用戶端會執行工具。工具結構描述會描述
其輸入參數。保留原始 assistant 工具呼叫及其
`tool_call_id` (用來將結果連結至呼叫的識別碼) 在供應商的
對話中，模型便可使用結果，而非靠猜測。

執行 [共用 Python 測試](../../../tests/python/README.md) ，從
存放庫根目錄。離線供應商模擬會透過 `add(2, 20)` 一個
真正的 SDK 用戶端提出請求，並驗證 `22` 會將結果傳回供應商。
即時雲端執行需要供應商憑證及已部署的模型。

來源模式： [官方 SDK 用戶端](https://py.sdk.modelcontextprotocol.io/client/).

## 檢查你是否理解

誰會執行模型選取的工具？MCP 用戶端會呼叫 MCP 伺服器，
然後將結果傳回模型。

## 摘要

用戶端會執行模型選取的工具，並將其結果傳回模型。

## 下一步

繼續學習 [在 VS Code 中使用伺服器](../../../04-vscode/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件由 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻譯而成。雖然我們致力於確保準確性，但請注意，機器自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議進行專業人工翻譯。我們不對因使用本翻譯而產生的任何誤解或誤釋承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->