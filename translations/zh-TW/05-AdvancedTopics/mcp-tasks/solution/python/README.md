# Python 中的 Tasks

本課程採用 [MCP 規格 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

啟用 `io.modelcontextprotocol/tasks` 擴充功能，儲存任務控制代碼，
重新啟動，並輪詢相同的控制代碼，直到取得結果。請先閱讀
[課程概覽](../../README.md) 。

## 先決條件與設定

使用 Python 3.13.17。在此目錄中：

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

在 macOS/Linux 上，請改用 `source .venv/bin/activate` 。
唯一鎖定的套件版本是 MCP SDK 2.3.0。SQLite 隨 Python 附帶。

## 檔案

| 檔案 | 用途 |
| --- | --- |
| `server.py` | 報告伺服器。 `TasksExtension` 提供 Tasks 線路協定，並將任務儲存在 SQLite 中。 |
| `client.py` | Tasks 模型、 `TaskClient`, `TasksClientExtension`，以及一個會在任務進行中重新啟動的 stdio 示範。 |
| `wire_trace.py` | 透過記憶體內的 Streamable HTTP 執行伺服器，搭配兩個示範呼叫端，並記錄線路內容。 |
| `fixtures/wire-trace-2026-07-28.json` | 已提交的線路追蹤記錄。 |
| `test_tasks.py` | 21 個測試，每項行為各有一個，詳見 [課程](../../README.md#verify-the-behavior). |

## 執行

```powershell
python -W error client.py
```

用戶端會透過 stdio 啟動 `server.py` 三次。每個伺服器程序
都共用同一個 SQLite 檔案，因此第三個程序可以繼續執行第二個程序
建立的任務。用戶端會輸出 JSON 報告。請與
[預期輸出](../../README.md#run-the-lab).

用戶端會在結束時刪除其狀態目錄 (`.task-state`) 。若要保留
`tasks.db` 和 `handle.json` 以便檢視，請執行
`python -W error client.py --keep-state`.

## 檢查線路追蹤記錄

```powershell
python -W error wire_trace.py --check
```

預期會有一行以 `Checked 8 exchanges` 開頭，並以
`every request sent 2026-07-28.` 此檢查也會確認每個
`tasks/*` 要求都在 `Mcp-Name` 標頭中帶有其任務 ID。

此測試資料會記錄 SDK 自身的用戶端名稱和版本。升級
SDK 後，請使用 `python -W error wire_trace.py` 差異，並在提交前檢視。
後再提交。

## 驗證

```powershell
python -W error -m unittest -v test_tasks
```

預期會有 21 個測試通過。大多數測試會對記憶體內的 Streamable HTTP 伺服器執行
，並使用虛擬時鐘，因此不會等待，也不會監聽任何連接埠。
重新啟動測試會關閉一個伺服器和用戶端，接著在同一個 SQLite 檔案上開啟新的伺服器和用戶端。
文件化用戶端測試會以 `client.py` 作為
子程序執行。

您也可以使用 pytest 執行相同的測試：

```powershell
python -m pytest -q -p no:cacheprovider
```

預期 `21 passed, 6 subtests passed`.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
此文件已使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們努力追求準確性，但請注意自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應視為權威來源。對於關鍵資訊，建議採用專業人工翻譯。我們不對因使用此翻譯所產生的任何誤解或誤譯承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->