# 執行示範情境

這個本機應用程式會透過
官方 MCP Python SDK 測試客戶支援參考資料檢索、
醫療培訓個案檢索及財務算術。所有測試資料均為虛構。它不會呼叫模型、
傳送工單、存取電子病歷 (EHR)、作出財務
決策，亦不會使用外部服務。

本課程以 [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

這是以下課程的本機練習： [早期採用的經驗](../../README.md).
預留 10–15 分鐘執行及檢視，Python 安裝和依賴項下載時間除外。
依賴項下載時間除外。

上級課程會解釋 stdio、JSON-RPC、結構描述及其他 MCP 術語。
在 Python 中，裝飾器會向伺服器註冊函式，而 Pydantic
模型則會描述及驗證結構化資料。

## 學習目標

- 執行用戶端，並辨識其三個合成工具的結果。
- 解釋為何檢索到的提示本身不會強制要求人工審查。

## 要求

- Python 3.10 或更新版本；範例基準版本為 CPython `3.13.17`.
- `mcp==2.3.0`，固定於 `requirements.txt`.
- `pytest==9.2.0` 供測試使用，固定於 `requirements-test.txt`.

SDK 與協定版本互相獨立。

## 安裝及執行

在存放庫根目錄開啟終端機，然後切換至範例目錄：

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
不需要憑證。用戶端會啟動並關閉 stdio
子程序；不會留下正在監聽的網絡服務。

成功執行時，用戶端會輸出包含以下值的 JSON，以及
其他欄位：

| 欄位 | 預期值 |
| --- | --- |
| `protocol_version` | `"2026-07-28"` |
| `support.article_id` | `"KB-DEMO-001"` |
| `healthcare.case_id` | `"DEMO-001"` |
| `healthcare.synthetic` | `true` |
| `finance.expected_loss_usd` | `"12.00"` |
| `catalog.external_systems` | `[]` |

測試指令應以非零的通過測試數量完成，而且沒有任何
失敗。用戶端會在一次執行中呼叫三個工具、讀取資源，並檢索
審查提示；它不會呼叫模型。

只有在連接 stdio MCP 用戶端時才直接執行 `server.py` 。它會等待透過 stdin 傳入
JSON-RPC；它並非互動式終端機應用程式。切勿將診斷訊息輸出至 stdout，因為該串流承載協定訊息。
診斷訊息輸出至 stdout，因為該串流承載協定訊息。

## 疑難排解

- **找不到 Python:** 安裝 Python 並重新開啟終端機；使用
  `python --version` (或 `python3 --version` 在 macOS/Linux) 進行檢查。
- **無法安裝依賴項:** 檢查網絡連線及套件
  是否可用，然後在範例目錄中重新執行安裝指令。requirements 檔案會固定直接依賴項的版本，但不會固定所有傳遞依賴項的版本。
  requirements 檔案會固定直接依賴項的版本，但不會固定所有傳遞依賴項的版本。
- **找不到模組:** 使用
  虛擬環境中的 Python，而非系統直譯器，執行安裝及用戶端指令。
- **伺服器似乎一直在等待:** 停止直接啟動的 `server.py` ，使用
  Ctrl+C，然後改為執行 `client.py` 。伺服器預期會在
  標準輸入中收到協定訊息，而非輸入指令。
- **`server/discover` 逾時:** 確認 `PYTHONUNBUFFERED=1` 已在
  終端機中設定，然後重試用戶端。此方法是否有效並不確定：SDK 不會將該變數傳遞至伺服器子程序，而且即使已設定該變數，亦曾發生逾時。
  而且即使已設定該變數，亦曾發生逾時。
  如問題持續，請記錄完整錯誤、Python 版本，
  以及已安裝套件的版本。不同安裝之間的未固定傳遞依賴項可能
  有所不同。
- **測試失敗或輸出不同:** 檢查 Python 及已安裝的 SDK
  版本，並閱讀所顯示的錯誤。

## 閱讀實作

[server.py](../../../../../07-LessonsfromEarlyAdoption/samples/python/server.py) 會透過裝飾器註冊工具、資源及提示
`MCPServer` 。Pydantic 模型會產生結構化工具輸出結構描述。
Python `Literal` 類型會將支援及醫療輸入限制為特定
值；十進位字串結構描述會限制財務輸入的範圍。伺服器會對無效輸入傳回明確的工具錯誤。工具註解會描述行為，
但不會授予或強制執行權限。
但不會授予或強制執行權限。

[client.py](../../../../../07-LessonsfromEarlyAdoption/samples/python/client.py) 會使用該環境本身的 `sys.executable` 來執行
子程序。只有 SDK 的固定用戶端模式會提供合成探索結果，
因此會明確傳送 `server/discover`，驗證傳回的版本，
並採用實際結果。不會將快取的探索結果視為證據。

[tests/test_scenarios.py](../../../../../07-LessonsfromEarlyAdoption/samples/python/tests/test_scenarios.py) 涵蓋兩個支援主題、
醫療個案、所有已公告的原語、精確損失及捨入
邊界、無效引數、缺少資源 `-32602`、已記錄的
用戶端、原始現代結果中繼資料，以及不支援的版本 `-32022`.

## 來源及限制

註冊方式遵循官方來源，詳見
`modelcontextprotocol/python-sdk@2118f14f8a19bc158d8a1cf90af58d85d187f849`:

- [工具及資源範例](https://github.com/modelcontextprotocol/python-sdk/blob/2118f14f8a19bc158d8a1cf90af58d85d187f849/docs_src/index/tutorial001.py).
- [提示範例](https://github.com/modelcontextprotocol/python-sdk/blob/2118f14f8a19bc158d8a1cf90af58d85d187f849/docs_src/prompts/tutorial001.py).
- [用戶端實作](https://github.com/modelcontextprotocol/python-sdk/blob/2118f14f8a19bc158d8a1cf90af58d85d187f849/src/mcp/client/client.py).
- [探索及採用實作](https://github.com/modelcontextprotocol/python-sdk/blob/2118f14f8a19bc158d8a1cf90af58d85d187f849/src/mcp/client/session.py).

領域測試資料及算術均為原創教學範例，並非複製自
客戶實作或臨床/財務模型。只測試了本機 stdio。
HTTP、驗證、部署、模型路由、合規性、外部
伺服器及非 Windows 執行均未經測試。SDK 的舊版
相容性未有停用，亦未涵蓋於這些測試中。

## 摘要及後續步驟

返回 [三個情境](../../README.md#three-illustrative-scenarios)
並將其說明與輸出作比較。範例會檢索合成資料及審查提示；不會強制執行核准程序或呼叫模型。然後
試做上級課程中的知識測驗。
試做上級課程中的知識測驗。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件由 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻譯而成。雖然我們致力於確保準確性，但請注意，機器自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議進行專業人工翻譯。我們不對因使用本翻譯而產生的任何誤解或誤釋承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->