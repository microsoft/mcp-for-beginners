# 執行示範情境

這個本機應用程式會透過
官方 MCP Python SDK，測試客戶支援參考資料擷取、醫療訓練案例擷取，以及財務算術。
所有測試資料皆為虛構。它不會呼叫模型、
傳送支援單、存取電子健康紀錄 (EHR)、做出財務
決策，也不會使用外部服務。

本課程以 [MCP 規格 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

為目標。 [早期採用的經驗](../../README.md).
執行和檢視約需 10–15 分鐘，不含安裝 Python 和
下載相依套件的時間。

前置課程會說明 stdio、JSON-RPC、結構描述及其他 MCP 術語。
在 Python 中，裝飾器會向伺服器註冊函式，而 Pydantic
模型則會描述並驗證結構化資料。

## 學習目標

- 執行用戶端，並辨識其三個合成工具的結果。
- 說明為何擷取到的提示本身無法強制要求人工審查。

## 需求

- Python 3.10 或更新版本；範例使用的基準版本為 CPython `3.13.17`.
- `mcp==2.3.0`，版本固定於 `requirements.txt`.
- `pytest==9.2.0` 供測試使用，版本固定於 `requirements-test.txt`.

SDK 與通訊協定版本彼此獨立。

## 安裝並執行

在存放庫根目錄開啟終端機，然後切換到範例目錄：

```powershell
cd 07-LessonsfromEarlyAdoption\samples\python
```

在 Windows PowerShell 中：

```powershell
python -m venv .venv
$env:PYTHONUNBUFFERED = "1"
.\.venv\Scripts\python.exe -m pip install -r requirements-test.txt
.\.venv\Scripts\python.exe client.py
.\.venv\Scripts\python.exe -m pytest tests -q
```

在 macOS 或 Linux 上，切換至 `07-LessonsfromEarlyAdoption/samples/python`,
使用 `python3` 建立環境，執行 `export PYTHONUNBUFFERED=1`，並
將 `.\.venv\Scripts\python.exe` 替換為 `./.venv/bin/python`.
不需要任何憑證。用戶端會啟動並關閉 stdio
子程序；它不會留下正在監聽的網路服務。

執行成功時，用戶端會輸出包含下列值的 JSON，以及
其他欄位：

| 欄位 | 預期值 |
| --- | --- |
| `protocol_version` | `"2026-07-28"` |
| `support.article_id` | `"KB-DEMO-001"` |
| `healthcare.case_id` | `"DEMO-001"` |
| `healthcare.synthetic` | `true` |
| `finance.expected_loss_usd` | `"12.00"` |
| `catalog.external_systems` | `[]` |

測試命令應以非零個通過的測試結束，且沒有
失敗。用戶端會在一次執行中呼叫三個工具、讀取資源並擷取
審查提示；它不會呼叫模型。

只有在連接 stdio MCP 用戶端時，才直接執行 `server.py` 。它會等待 stdin 上的
JSON-RPC 訊息；它不是互動式終端機應用程式。請勿將診斷資訊輸出
至 stdout，因為該串流承載通訊協定訊息。

## 疑難排解

- **找不到 Python:** 安裝 Python 並重新開啟終端機；使用
  `python --version` (或 `python3 --version` （macOS）/和 Linux) 上的命令進行確認。
- **無法安裝相依套件:** 檢查網路連線和套件
  是否可用，然後在範例目錄中重新執行安裝命令。requirements 檔案會固定直接相依套件的版本，
  但不會固定每一個傳遞相依套件的版本。
- **找不到模組:** 安裝和用戶端命令都要使用
  虛擬環境的 Python，而非系統直譯器。
- **伺服器似乎在等待:** 停止直接啟動的 `server.py` 並使用
  而非 Ctrl+C，改為執行 `client.py` 。伺服器預期會在
  stdin 上接收通訊協定訊息，而不是輸入的命令。
- **`server/discover` 逾時:** 確認 `PYTHONUNBUFFERED=1` 已在
  終端機中設定，然後重試用戶端。目前不確定這是否有幫助：SDK 不會
  將該變數傳遞給伺服器子程序，而且即使已設定該變數，仍曾發生逾時。
  若問題持續發生，請記錄完整錯誤訊息、Python 版本，
  以及已安裝的套件版本。未固定版本的傳遞相依套件可能會因安裝方式而
  有所不同。
- **測試失敗或輸出不符:** 檢查 Python 和已安裝的 SDK
  版本，並閱讀回報的錯誤訊息。

## 閱讀實作

[server.py](../../../../../07-LessonsfromEarlyAdoption/samples/python/server.py) 會向伺服器註冊工具、資源和提示，並使用
`MCPServer` 裝飾器。Pydantic 模型會產生結構化工具輸出結構描述。
Python `Literal` 型別會將支援和醫療輸入限制為特定
值；十進位字串結構描述會限制財務輸入。伺服器會針對無效輸入傳回
明確的工具錯誤。工具註解會描述行為，
但不會授予或強制執行權限。

[client.py](../../../../../07-LessonsfromEarlyAdoption/samples/python/client.py) 會使用環境本身的 `sys.executable` 來執行
子程序。此 SDK 只有在固定版本的用戶端模式下才會提供合成探索結果，
因此會明確傳送 `server/discover`，驗證傳回的版本，
並採用實際結果。不會將快取的探索結果視為證據。

[tests/test_scenarios.py](../../../../../07-LessonsfromEarlyAdoption/samples/python/tests/test_scenarios.py) 涵蓋兩個支援主題、
醫療案例、所有宣告的原語、精確的損失與捨入
邊界、無效引數、資源不存在的 `-32602`情況、文件中所述的
用戶端、原始現代結果中繼資料，以及不支援的版本 `-32022`.

## 來源與限制

註冊方式依循下列官方原始碼：
`modelcontextprotocol/python-sdk@2118f14f8a19bc158d8a1cf90af58d85d187f849`:

- [工具與資源範例](https://github.com/modelcontextprotocol/python-sdk/blob/2118f14f8a19bc158d8a1cf90af58d85d187f849/docs_src/index/tutorial001.py).
- [提示範例](https://github.com/modelcontextprotocol/python-sdk/blob/2118f14f8a19bc158d8a1cf90af58d85d187f849/docs_src/prompts/tutorial001.py).
- [用戶端實作](https://github.com/modelcontextprotocol/python-sdk/blob/2118f14f8a19bc158d8a1cf90af58d85d187f849/src/mcp/client/client.py).
- [探索與採用實作](https://github.com/modelcontextprotocol/python-sdk/blob/2118f14f8a19bc158d8a1cf90af58d85d187f849/src/mcp/client/session.py).

領域測試資料和算術範例皆為原創教學範例，並非抄錄自
客戶端實作或臨床/財務模型。僅測試了本機 stdio。
未測試 HTTP、驗證、部署、模型路由、合規性、外部
伺服器，以及非 Windows 環境下的執行。SDK 的舊版
相容性未停用，也未納入這些測試。

## 摘要與後續步驟

返回 [三個情境](../../README.md#three-illustrative-scenarios)
並將其說明與輸出進行比較。此範例會擷取合成資料
和審查提示；它不會強制執行核准，也不會呼叫模型。接著
試試前置課程中的知識檢核。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
此文件已使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們努力追求準確性，但請注意自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應視為權威來源。對於關鍵資訊，建議採用專業人工翻譯。我們不對因使用此翻譯所產生的任何誤解或誤譯承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->