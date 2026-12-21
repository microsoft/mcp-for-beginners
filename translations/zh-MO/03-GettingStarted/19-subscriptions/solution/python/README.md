# Python 中的訂閱

本課程以 [MCP 規格 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

監聽看板變更、每次事件發生時重新擷取資料，並在伺服器
關閉串流後恢復連線。請先閱讀 [課程概要](../../README.md) 。

## 先備條件與設定

使用 Python 3.13.17。在此目錄中：

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

在 macOS/Linux 上，請改用 `source .venv/bin/activate` 啟用。
唯一固定的依賴項是 MCP SDK 2.3.0。

## 執行

```powershell
python -W error client.py
```

用戶端會啟動 `server.py` 並透過 stdio 執行，示範一次訂閱
的生命週期，並輸出 JSON 報告。請將其與
[預期輸出](../../README.md#run-the-lab).

## 驗證

```powershell
python -W error -m unittest -v test_subscriptions
```

預期 14 項測試全部通過。大部分測試會直接連線至程序內伺服器。
傳輸中斷測試則會透過記憶體串流執行 SDK 的 JSON-RPC 分派器，
關閉伺服器的輸出串流，但不傳回完成結果，然後開啟新的
它會檢查 `SubscriptionLost`、重新監聽及全新快照
以應對錯過的變更、不重播事件，並傳送新事件。
重試測試會透過 `recording_relay` （來源為
`wire_recorder.py`，丟棄第一個 `add_task` 回覆，並分別在有及沒有
一個 `operation_key`。文件中的用戶端測試會以
子程序執行 stdio 用戶端，並使用 `--record`，然後檢查記錄的追蹤資料。

## 記錄線路追蹤

```powershell
python -W error client.py --record trace.jsonl
python -W error wire_recorder.py --check trace.jsonl
```

若要記錄任何語言編寫的任何 stdio 伺服器，請將記錄器置於其
指令前： `python wire_recorder.py --out trace.jsonl -- <server command>`.
請參閱 [辨別監聽串流與呼叫串流](../../README.md#tell-the-listen-stream-from-the-call-stream).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們力求準確，但請注意，自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議尋求專業人工翻譯。我們不對因使用本翻譯而引起的任何誤解或曲解承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->