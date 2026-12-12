# 將模型連接至 MCP 工具

本課程以 [MCP 規格 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

透過 Python 用戶端將模型連接至本機 MCP 計算器。

## 你將學到

讓模型選擇工具並傳回結果，以便生成最終答案。

## 先決條件

使用 CPython **3.13.17**, **mcp==2.3.0**, 及 **openai==3.44.0**.
你需要使用兼容 OpenAI 的服務供應商，以及已設定好的模型。
請參閱 [Python 用戶端範例](../../../02-client/solution/python/README.md)
，了解探索和標準輸入輸出 (標準輸入和輸出).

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
填寫 `OPENAI_BASE_URL`, `OPENAI_API_KEY`，以及 `OPENAI_MODEL` 於 `.env`.
使用兼容 OpenAI 的端點，例如 Azure OpenAI 資源的
`https://<resource>.openai.azure.com/openai/v1/`，以及你部署的模型名稱。
切勿提交 `.env` ，亦不要將服務供應商憑證傳送至 MCP 伺服器。
請保密此檔案；向服務供應商發出的請求可能會產生費用。
服務供應商會收到提示、工具說明和工具結果。請使用
不含敏感資料的範例，並查看服務供應商的資料處理政策。

```powershell
python client.py
```

查看建議的工具名稱和引數，然後輸入 `y` 以批准
呼叫。拒絕呼叫或使用非互動式輸入時，系統會安全地拒絕執行，不會呼叫
工具。用戶端會將模型的最終答案列印至 `Add 2 to 20`。正確的
算術結果是 `22`，但模型的措辭和行為可能有所不同。

用戶端會透過 `server.py` 以標準輸入輸出啟動，明確探索新版
伺服器，並向模型提供工具結構描述；在執行所選的 MCP
工具前會先徵求確認，然後將工具結果傳回服務供應商，以生成最終答案。
遇到不明工具名稱或格式錯誤的 JSON 引數時，系統會明確報錯。

## 疑難排解

如果缺少必要的 `OPENAI_` 變數，請檢查 `.env` 是否位於此
目錄中，並包含端點、API 金鑰和已部署的模型名稱。如果
服務供應商拒絕請求，請檢查上述值和部署的
可用性，但切勿分享你的金鑰。

## 你學到並驗證的內容

模型會選擇工具；MCP 用戶端會執行工具。工具結構描述會說明
其輸入參數。保留原始的助理工具呼叫及其
`tool_call_id` (用來將結果連結至呼叫的識別碼) 於服務供應商的
對話中，模型便可使用結果，而非靠估算作答。

在 [共用的 Python 測試](../../../tests/python/README.md) 中執行
。離線服務供應商模擬程式會透過 `add(2, 20)` 一個
真正的 SDK 用戶端發出請求，並驗證 `22` 會傳回服務供應商。
即時雲端執行需要服務供應商憑證和已部署的模型。

程式碼模式： [官方 SDK 用戶端](https://py.sdk.modelcontextprotocol.io/client/).

## 檢查你是否理解

由誰執行模型所選的工具？MCP 用戶端會呼叫 MCP 伺服器，
然後將結果傳回模型。

## 摘要

用戶端會執行模型選擇的工具，並將結果傳回模型。

## 下一步

繼續學習 [在 VS Code 中使用伺服器](../../../04-vscode/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件由 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻譯而成。雖然我們致力於確保準確性，但請注意，機器自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議進行專業人工翻譯。我們不對因使用本翻譯而產生的任何誤解或誤釋承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->