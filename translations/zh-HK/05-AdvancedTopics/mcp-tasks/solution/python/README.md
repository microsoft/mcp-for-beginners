# Python 中的 Tasks

本課程以 [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

啟用 `io.modelcontextprotocol/tasks` 擴充功能，儲存任務控制代碼，
重新啟動，並輪詢同一個控制代碼，直至取得結果。請先閱讀
[課程概覽](../../README.md) 。

## 前置條件及設定

使用 Python 3.13.17。在此目錄中：

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

在 macOS 上/在 Linux 上，請使用 `source .venv/bin/activate` 啟用。
唯一固定版本的是 MCP SDK 2.3.0。SQLite 隨 Python 附帶。

## 檔案

| 檔案 | 用途 |
| --- | --- |
| `server.py` | 報告伺服器。 `TasksExtension` 提供 Tasks wire contract，並將任務儲存在 SQLite 中。 |
| `client.py` | Tasks 模型、 `TaskClient`, `TasksClientExtension`以及一個會在任務進行期間重新啟動的 stdio 示範。 |
| `wire_trace.py` | 透過記憶體內的 Streamable HTTP 執行伺服器，由兩個示範呼叫端操作，並記錄 wire 資料。 |
| `fixtures/wire-trace-2026-07-28.json` | 已提交的 wire trace。 |
| `test_tasks.py` | 21 個測試，每個測試對應 [課程](../../README.md#verify-the-behavior). |

## 執行

```powershell
python -W error client.py
```

用戶端會啟動 `server.py` 三次，透過 stdio。每個伺服器程序
共用同一個 SQLite 檔案，因此第三個程序可以繼續執行第二個程序
建立的任務。用戶端會輸出 JSON 報告。請將它與
[預期輸出](../../README.md#run-the-lab).

用戶端會在結束時刪除其狀態目錄 (`.task-state`) 若要保留
`tasks.db` 及 `handle.json` 以便檢視，請執行
`python -W error client.py --keep-state`.

## 檢查 wire trace

```powershell
python -W error wire_trace.py --check
```

預期會有一行以 `Checked 8 exchanges` 開頭，並以
`every request sent 2026-07-28.` 此檢查亦會確認每個
`tasks/*` 請求都在 `Mcp-Name` 標頭中帶有其 task ID。

fixture 記錄 SDK 自身的用戶端名稱和版本。升級
SDK 後，請使用 `python -W error wire_trace.py` 重新產生，並檢視
差異，然後再提交。

## 驗證

```powershell
python -W error -m unittest -v test_tasks
```

預期 21 個測試全部通過。大部分測試會使用假時鐘，在記憶體內的 Streamable HTTP 伺服器上執行
因此不會有任何休眠，也不會監聽任何連接埠。
重啟測試會關閉一個伺服器和用戶端，然後在同一個 SQLite 檔案上開啟新的伺服器和用戶端。
文件所述的用戶端測試會將 `client.py` 作為
子程序執行。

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