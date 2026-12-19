# 執行示範情境

這個本機應用程式透過
官方 MCP Python SDK 測試客戶支援參考資料檢索、
醫療訓練案例檢索及財務算術運算。所有測試資料皆為虛構。它不會呼叫模型、
傳送工單、存取電子健康紀錄 (EHR)、做出財務
決策或使用外部服務。

本課程以此版本為目標： [MCP 規格 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

這是以下課程的本機練習： [早期採用的經驗教訓](../../README.md).
執行並檢視本練習約需 10–15 分鐘，不含 Python 安裝與
相依套件下載時間。

主課程說明了 stdio、JSON-RPC、結構描述及其他 MCP 術語。
在 Python 中，裝飾器會向伺服器註冊函式，而 Pydantic
模型會描述並驗證結構化資料。

## 學習目標

- 執行用戶端並辨識其三個合成工具的結果。
- 說明為何取得的提示本身不會強制要求人工審查。

## 需求

- Python 3.10 或更新版本；範例的基準版本為 CPython `3.13.17`.
- `mcp==2.3.0`，版本固定於 `requirements.txt`.
- `pytest==9.2.0` 用於測試，版本固定於 `requirements-test.txt`.

SDK 版本與通訊協定版本是分開管理的。

## 安裝與執行

在儲存庫根目錄開啟終端機，然後切換至範例目錄：

```powershell
cd 07-LessonsfromEarlyAdoption\samples\python
```

在 Windows 的 PowerShell 中：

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
子程序；不會留下持續監聽的網路服務。

執行成功時，用戶端輸出的 JSON 除了其他欄位外，還包含
以下值：

| 欄位 | 預期值 |
| --- | --- |
| `protocol_version` | `"2026-07-28"` |
| `support.article_id` | `"KB-DEMO-001"` |
| `healthcare.case_id` | `"DEMO-001"` |
| `healthcare.synthetic` | `true` |
| `finance.expected_loss_usd` | `"12.00"` |
| `catalog.external_systems` | `[]` |

測試命令完成時，通過的測試數量應大於零，且
沒有失敗。用戶端在一次執行中會呼叫三個工具、讀取資源並取得
審查提示；它不會呼叫模型。

只有在連接 stdio MCP 用戶端時才直接執行 `server.py` 。它會等待
從 stdin 輸入的 JSON-RPC；它不是互動式終端機應用程式。絕對不要將
診斷資訊輸出至 stdout，因為該串流用來傳送通訊協定訊息。

## 疑難排解

- **找不到 Python:** 安裝 Python 並重新開啟終端機；使用
  `python --version` (或 `python3 --version` （在 macOS/Linux 上）) 進行檢查。
- **無法安裝相依套件:** 檢查網路連線及套件
  是否可用，然後在範例目錄中重新執行安裝命令。
  需求檔案會固定直接相依套件的版本，但不會固定所有間接相依套件的版本。
- **找不到模組:** 執行安裝與用戶端命令時，都要使用
  虛擬環境的 Python，而非系統直譯器。
- **伺服器似乎在等待:** 按下 `server.py` 以停止直接啟動的
  Ctrl+C，改為執行 `client.py` 。伺服器預期從
  stdin 接收通訊協定訊息，而不是鍵入的命令。
- **`server/discover` 逾時:** 確認 `PYTHONUNBUFFERED=1` 已在
  終端機中設定，然後重試用戶端。不確定這是否有幫助：SDK 不會
  將該變數傳給伺服器子程序，而且即使已設定該變數，
  仍曾發生逾時。若問題持續，請記錄完整錯誤、Python 版本
  及已安裝的套件版本。未固定版本的間接相依套件可能因
  安裝而異。
- **測試失敗或輸出不同:** 檢查 Python 及已安裝 SDK 的
  版本，並閱讀回報的錯誤。

## 閱讀實作

[server.py](../../../../../07-LessonsfromEarlyAdoption/samples/python/server.py) 使用
`MCPServer` 裝飾器註冊工具、資源和提示。Pydantic 模型會產生結構化的工具輸出結構描述。
Python 的 `Literal` 型別會將客戶支援和醫療輸入限制為特定
值；十進位字串結構描述則會限制財務輸入的範圍。伺服器對無效輸入會回傳
明確的工具錯誤。工具註記會描述行為，
但不會授予或強制執行權限。

[client.py](../../../../../07-LessonsfromEarlyAdoption/samples/python/client.py) 使用環境自身的 `sys.executable` 來啟動
子程序。在此 SDK 中，僅使用固定版本的用戶端模式會提供合成的探索結果，
因此它會明確傳送 `server/discover`、驗證回傳的版本，
並採用實際結果。快取的探索結果不會被接受為證據。

[tests/test_scenarios.py](../../../../../07-LessonsfromEarlyAdoption/samples/python/tests/test_scenarios.py) 涵蓋兩個客戶支援主題、
醫療案例、所有宣告的基本功能、精確的損失與四捨五入
邊界、無效引數、資源缺失的 `-32602`、文件所述的
用戶端、原始的現代結果中繼資料，以及不支援的版本 `-32022`.

## 來源與限制

註冊方式依循以下官方原始碼：
`modelcontextprotocol/python-sdk@2118f14f8a19bc158d8a1cf90af58d85d187f849`:

- [工具與資源範例](https://github.com/modelcontextprotocol/python-sdk/blob/2118f14f8a19bc158d8a1cf90af58d85d187f849/docs_src/index/tutorial001.py).
- [提示範例](https://github.com/modelcontextprotocol/python-sdk/blob/2118f14f8a19bc158d8a1cf90af58d85d187f849/docs_src/prompts/tutorial001.py).
- [用戶端實作](https://github.com/modelcontextprotocol/python-sdk/blob/2118f14f8a19bc158d8a1cf90af58d85d187f849/src/mcp/client/client.py).
- [探索與採用實作](https://github.com/modelcontextprotocol/python-sdk/blob/2118f14f8a19bc158d8a1cf90af58d85d187f849/src/mcp/client/session.py).

領域測試資料和算術運算均為原創教學範例，並非複製自
客戶實作或臨床/財務模型。僅測試了本機 stdio。
HTTP、驗證、部署、模型路由、合規性、外部
伺服器及非 Windows 環境下的執行均未經測試。SDK 的舊版
相容性未停用，也未納入這些測試。

## 摘要與後續步驟

回到 [三個情境](../../README.md#three-illustrative-scenarios)
，將其說明與輸出結果進行比較。此範例會取得合成
資料和審查提示；它不會強制執行核准程序或呼叫模型。接著
試著完成主課程中的知識檢核。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
此文件已使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們努力追求準確性，但請注意自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應視為權威來源。對於關鍵資訊，建議採用專業人工翻譯。我們不對因使用此翻譯所產生的任何誤解或誤譯承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->