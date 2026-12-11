# Python 中的 Tasks

本課程以 [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

選擇啟用 `io.modelcontextprotocol/tasks` 擴充功能、儲存工作項目控制代碼，
重新啟動，並輪詢同一個控制代碼以取得結果。請先閱讀
[課程概覽](../../README.md) 。

## 先決條件及設定

使用 Python 3.13.17。在此目錄中：

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

在 macOS 上/在 Linux 上，請使用 `source .venv/bin/activate` 代替。
唯一固定的版本是 MCP SDK 2.3.0。SQLite 隨 Python 一併提供。

## 檔案

| 檔案 | 用途 |
| --- | --- |
| `server.py` | 報告伺服器。 `TasksExtension` 提供 Tasks 線路合約，並將工作項目儲存在 SQLite 中。 |
| `client.py` | Tasks 模型、 `TaskClient`, `TasksClientExtension`，以及一個會在工作進行期間重新啟動的 stdio 示範。 |
| `wire_trace.py` | 透過記憶體內的 Streamable HTTP 執行伺服器，使用兩個示範呼叫端，並記錄線路資料。 |
| `fixtures/wire-trace-2026-07-28.json` | 已提交的線路追蹤記錄。 |
| `test_tasks.py` | 21 項測試，每項對應 [課程](../../README.md#verify-the-behavior). |

## 執行

```powershell
python -W error client.py
```

用戶端會透過 stdio 啟動 `server.py` 三次。每個伺服器程序
共用同一個 SQLite 檔案，因此第三個程序可以繼續執行第二個程序
建立的工作項目。用戶端會輸出 JSON 報告。請將它與
[預期輸出](../../README.md#run-the-lab).

用戶端結束時會刪除其狀態目錄 (`.task-state`) 若要保留
`tasks.db` 和 `handle.json` 以便檢視，請執行
`python -W error client.py --keep-state`.

## 檢查線路追蹤記錄

```powershell
python -W error wire_trace.py --check
```

預期會有一行以 `Checked 8 exchanges` 開頭，並以
`every request sent 2026-07-28.` 此檢查亦會確認每個
`tasks/*` 要求都在 `Mcp-Name` 標頭中帶有其工作項目 ID。

此固定資料記錄了 SDK 自己的用戶端名稱和版本。升級
SDK 後，請使用 `python -W error wire_trace.py` 重新產生，並在提交前檢視
差異。

## 驗證

```powershell
python -W error -m unittest -v test_tasks
```

預期會有 21 項測試通過。大部分測試都會使用假時鐘，針對記憶體內的 Streamable HTTP 伺服器執行，
因此不會有任何等待，也不會在任何連接埠上監聽。
重新啟動測試會關閉一個伺服器和用戶端，然後在同一個 SQLite 檔案上啟動新的伺服器和用戶端。
已記錄的用戶端測試會以 `client.py` 子程序執行。
的方式執行。

你亦可以使用 pytest 執行相同的測試：

```powershell
python -m pytest -q -p no:cacheprovider
```

預期 `21 passed, 6 subtests passed`.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件由 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻譯而成。雖然我們致力於確保準確性，但請注意，機器自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議進行專業人工翻譯。我們不對因使用本翻譯而產生的任何誤解或誤釋承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->