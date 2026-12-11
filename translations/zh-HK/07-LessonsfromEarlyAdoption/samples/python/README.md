# 執行示範情境

這個本機應用程式會透過
官方 MCP Python SDK，測試客戶支援參考資料檢索、醫療培訓個案檢索，以及財務運算。
所有測試資料均為虛構。應用程式不會呼叫模型、
提交支援單、存取電子健康紀錄 (EHR)、作出財務
決定，亦不會使用外部服務。

本課程以 [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

為目標。 [早期採用的經驗教訓](../../README.md).
執行及檢視需時約 10–15 分鐘，不包括安裝 Python 及
下載相依項目所需時間。

上級課程會解釋 stdio、JSON-RPC、結構描述及其他 MCP 詞彙。
在 Python 中，裝飾器會將函式註冊至伺服器，而 Pydantic
模型則用來描述及驗證結構化資料。

## 學習目標

- 執行用戶端，並辨認三個合成工具的結果。
- 解釋為何檢索到的提示本身不會強制要求人工審核。

## 要求

- Python 3.10 或更新版本；範例基準版本為 CPython `3.13.17`.
- `mcp==2.3.0`，並在 `requirements.txt`.
- `pytest==9.2.0` 供測試使用，並在 `requirements-test.txt`.

SDK 與通訊協定版本是分開的。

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
使用 `python3` 建立環境，執行 `export PYTHONUNBUFFERED=1`，然後
將 `.\.venv\Scripts\python.exe` 替換為 `./.venv/bin/python`.
無需任何憑證。用戶端會啟動並關閉 stdio 子程序；
不會留下正在監聽的網絡服務。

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

測試命令應以非零數量的測試通過結束，且沒有
失敗項目。用戶端會在一次執行中呼叫三個工具、讀取資源，並檢索
審核提示；它不會呼叫模型。

只有在連接 stdio MCP 用戶端時，才直接執行 `server.py` 。它會等待從 stdin 接收
JSON-RPC；它並非互動式終端機應用程式。切勿將診斷資訊輸出至 stdout，
因為該串流承載通訊協定訊息。

## 疑難排解

- **找不到 Python:** 安裝 Python 並重新開啟終端機；使用
  `python --version` (或 `python3 --version` （macOS）/（Linux）) 檢查是否可用。
- **無法安裝相依項目:** 檢查網絡連線及套件
  是否可用，然後在範例目錄重新執行安裝命令。requirements 檔案會鎖定直接相依項目，
  但不會鎖定所有傳遞相依套件。
- **找不到模組:** 使用
  虛擬環境中的 Python 執行安裝及用戶端命令，而非系統直譯器。
- **伺服器似乎一直在等候:** 停止直接啟動的 `server.py` ，按下
  Ctrl+C，然後改為執行 `client.py` 。伺服器預期會從 stdin 接收通訊協定訊息，
  而非手動輸入的命令。
- **`server/discover` 逾時:** 確認 `PYTHONUNBUFFERED=1` 已在終端機中設定，然後重試用戶端。
  這樣做是否有幫助尚未可知：SDK 不會將該變數傳遞至伺服器子程序，
  即使已設定該變數，仍曾發生逾時。
  如果問題持續，請記錄完整錯誤訊息、Python 版本，
  以及已安裝的套件版本。未鎖定版本的傳遞相依套件，可能會因安裝方式不同而
  有所差異。
- **測試失敗或輸出不同:** 檢查 Python 及已安裝的 SDK
  版本，並查看報告的錯誤。

## 檢視實作

[server.py](../../../../../07-LessonsfromEarlyAdoption/samples/python/server.py) 使用裝飾器註冊工具、資源及提示。
`MCPServer` Pydantic 模型會產生結構化工具輸出結構描述。
Python `Literal` 型別會將支援及醫療輸入限制為特定
值；財務輸入則使用十進制字串結構描述加以限制。伺服器會為無效輸入傳回
明確的工具錯誤。工具註解會描述行為，
但不會授予或強制執行權限。

[client.py](../../../../../07-LessonsfromEarlyAdoption/samples/python/client.py) 會使用環境本身的 `sys.executable` 執行子程序。此 SDK 只有在用戶端鎖定模式下才會提供合成探索功能，
因此會明確傳送
，驗證傳回的版本， `server/discover`並採用實際結果。不會將任何快取的探索資料視為證據。
不會接受任何快取的探索資料作為證據。

[tests/test_scenarios.py](../../../../../07-LessonsfromEarlyAdoption/samples/python/tests/test_scenarios.py) 涵蓋兩個支援主題、
醫療個案、所有已宣告的基本功能、精確的損失及捨入
邊界、無效引數、缺少資源的 `-32602`情況、已記錄的
用戶端、原始現代結果中繼資料，以及不支援版本的 `-32022`.

## 來源及限制

註冊方式依照以下官方原始碼：
`modelcontextprotocol/python-sdk@2118f14f8a19bc158d8a1cf90af58d85d187f849`:

- [工具及資源範例](https://github.com/modelcontextprotocol/python-sdk/blob/2118f14f8a19bc158d8a1cf90af58d85d187f849/docs_src/index/tutorial001.py).
- [提示範例](https://github.com/modelcontextprotocol/python-sdk/blob/2118f14f8a19bc158d8a1cf90af58d85d187f849/docs_src/prompts/tutorial001.py).
- [用戶端實作](https://github.com/modelcontextprotocol/python-sdk/blob/2118f14f8a19bc158d8a1cf90af58d85d187f849/src/mcp/client/client.py).
- [探索及採用實作](https://github.com/modelcontextprotocol/python-sdk/blob/2118f14f8a19bc158d8a1cf90af58d85d187f849/src/mcp/client/session.py).

領域測試資料及運算均為原創教學範例，並非抄襲自
客戶端實作或臨床及/財務模型。只測試了本機 stdio。
未測試 HTTP、驗證、部署、模型路由、合規、外部
伺服器及非 Windows 執行方式。這些測試並未停用或涵蓋 SDK 的舊版
相容性。

## 總結及下一步

返回 [三個情境](../../README.md#three-illustrative-scenarios)
並將它們的描述與輸出作比較。範例會檢索合成資料及審核提示；它不會強制執行核准程序，亦不會呼叫模型。然後
嘗試上級課程中的知識測驗。
返回上級課程中的知識測驗。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件由 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻譯而成。雖然我們致力於確保準確性，但請注意，機器自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議進行專業人工翻譯。我們不對因使用本翻譯而產生的任何誤解或誤釋承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->