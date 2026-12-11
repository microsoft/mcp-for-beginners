# 執行示範情境

這個本機應用程式透過官方 MCP Python SDK，
示範客戶支援參考資料檢索、醫療培訓案例檢索，以及
財務運算。所有測試資料均為虛構內容。程式不會呼叫模型、
提交支援個案、存取電子健康紀錄 (EHR)、作出財務
決策，或使用外部服務。

本課程以 [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

為目標 [早期採用的經驗教訓](../../README.md).
預留 10–15 分鐘執行及檢視範例，不包括安裝 Python 和
下載相依套件的時間。

上級課程會講解 stdio、JSON-RPC、結構描述及其他 MCP 術語。
在 Python 中，裝飾器會將函式註冊至伺服器，而 Pydantic
模型則用於描述及驗證結構化資料。

## 學習目標

- 執行用戶端，並辨識其三個合成工具所產生的結果。
- 解釋為何檢索到的提示本身並不能強制進行人工審核。

## 系統要求

- Python 3.10 或更新版本；範例基準環境為 CPython `3.13.17`.
- `mcp==2.3.0`，並固定在 `requirements.txt`.
- `pytest==9.2.0` 以進行測試，並固定在 `requirements-test.txt`.

SDK 與協定版本各自獨立。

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
無須提供憑證。用戶端會啟動並關閉 stdio
子程序；程式不會留下正在監聽的網絡服務。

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

測試指令應以非零數量的測試通過作結，且沒有
失敗項目。用戶端會在一次執行中呼叫三個工具、讀取資源，並檢索
審核提示；它不會呼叫模型。

只有在連接 stdio MCP 用戶端時，才直接執行 `server.py` 。程式會等待 stdin 上的
JSON-RPC 訊息；它並非互動式終端機應用程式。切勿將診斷訊息
輸出至 stdout，因為該串流承載協定訊息。

## 疑難排解

- **找不到 Python:** 安裝 Python，然後重新開啟終端機；使用
  `python --version` (或 `python3 --version` （macOS）/（Linux）) 以確認版本。
- **無法安裝相依套件:** 檢查網絡連線及套件
  是否可用，然後在範例目錄中重新執行安裝指令。requirements 檔案會固定直接相依套件的版本，
  但不會固定所有傳遞相依套件的版本。
- **找不到模組:** 安裝及用戶端指令都要使用
  虛擬環境中的 Python，而非系統直譯器。
- **伺服器似乎一直在等待:** 停止直接啟動的 `server.py` ，按
  Ctrl+C，然後改為執行 `client.py` 。伺服器預期會在
  stdin 上接收協定訊息，而非手動輸入指令。
- **`server/discover` 逾時:** 確認終端機中已設定 `PYTHONUNBUFFERED=1` ，然後重試用戶端。
  這是否有幫助尚未確定：SDK 不會將該環境變數傳遞至伺服器子程序，
  而且即使已設定該變數，仍曾發生逾時。
  如果問題持續，請記錄完整錯誤訊息、Python 版本，
  以及已安裝的套件版本。未固定版本的傳遞相依套件可能會因
  安裝而有所不同。
- **測試失敗或輸出有異:** 檢查 Python 及已安裝的 SDK
  版本，並查看錯誤訊息。

## 閱讀實作內容

[server.py](../../../../../07-LessonsfromEarlyAdoption/samples/python/server.py) 會透過裝飾器註冊工具、資源及提示。
`MCPServer` Pydantic 模型會產生結構化工具輸出結構描述。
Python `Literal` 型別會將支援服務及醫療輸入限制為特定
值；財務輸入則受十進位字串結構描述限制。伺服器會針對無效輸入傳回
明確的工具錯誤。工具註釋會描述行為，
但不會授予或強制執行權限。

[client.py](../../../../../07-LessonsfromEarlyAdoption/samples/python/client.py) 會使用環境本身的 `sys.executable` 來啟動
子程序。此 SDK 只有在固定的用戶端模式下才會提供合成探索，
因此程式會明確傳送 `server/discover`，驗證傳回的版本，
並採用實際結果。不會接受快取的探索結果作為證據。

[tests/test_scenarios.py](../../../../../07-LessonsfromEarlyAdoption/samples/python/tests/test_scenarios.py) 涵蓋兩個支援服務主題、
醫療案例、所有已公布的基本功能、精確的損失及四捨五入
邊界、無效引數、資源不存在時的情況 `-32602`，以及文件所述的
用戶端、原始的現代結果中繼資料和不支援的版本 `-32022`.

## 來源及限制

註冊方式依據以下官方原始碼：
`modelcontextprotocol/python-sdk@2118f14f8a19bc158d8a1cf90af58d85d187f849`:

- [工具及資源範例](https://github.com/modelcontextprotocol/python-sdk/blob/2118f14f8a19bc158d8a1cf90af58d85d187f849/docs_src/index/tutorial001.py).
- [提示範例](https://github.com/modelcontextprotocol/python-sdk/blob/2118f14f8a19bc158d8a1cf90af58d85d187f849/docs_src/prompts/tutorial001.py).
- [用戶端實作](https://github.com/modelcontextprotocol/python-sdk/blob/2118f14f8a19bc158d8a1cf90af58d85d187f849/src/mcp/client/client.py).
- [探索及採用實作](https://github.com/modelcontextprotocol/python-sdk/blob/2118f14f8a19bc158d8a1cf90af58d85d187f849/src/mcp/client/session.py).

領域測試資料及運算內容均為原創教學範例，並非抄錄自
客戶實作或臨床、/財務模型。測試範圍僅限本機 stdio。未測試 HTTP、身份驗證、部署、模型路由、合規、外部
伺服器及非 Windows 環境。這些測試沒有停用或涵蓋 SDK 的舊版
相容性。
。

## 總結及後續步驟

返回 [三個情境](../../README.md#three-illustrative-scenarios)
，並將其說明與輸出作比較。範例會檢索合成
資料及審核提示；它不會強制核准，也不會呼叫模型。接着
嘗試完成上級課程中的知識測驗。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們力求準確，但請注意，自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議尋求專業人工翻譯。我們不對因使用本翻譯而引起的任何誤解或曲解承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->