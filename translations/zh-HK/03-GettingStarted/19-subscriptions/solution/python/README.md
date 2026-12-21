# Python 中的訂閱

本課程針對 [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

監聽 board 的變更，並在每個事件發生時重新擷取資料，且在伺服器
關閉資料流後恢復。請閱讀 [課程概要](../../README.md) 作為第一步。

## 先決條件與設定

使用 Python 3.13.17。在此目錄中：

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

在 macOS/Linux 上，請使用 `source .venv/bin/activate` 代替。
唯一固定的版本是 MCP SDK 2.3.0。

## 執行

```powershell
python -W error client.py
```

用戶端會透過 stdio 啟動 `server.py` ，逐步示範一個訂閱
生命週期，並輸出 JSON 報告。請將它與
[預期輸出](../../README.md#run-the-lab).

## 驗證

```powershell
python -W error -m unittest -v test_subscriptions
```

預期有 14 項測試通過。大部分測試會直接連線至程序內伺服器。
傳輸中斷測試則會透過記憶體串流執行 SDK 的 JSON-RPC 分派器
，關閉伺服器的輸出而不提供完成結果，然後建立
新連線。測試會檢查 `SubscriptionLost`、重新監聽、在錯過變更後取得最新快照
、不重播事件，以及傳送新事件。
重試測試會讓伺服器經由 `recording_relay` 來自
`wire_recorder.py`，丟棄第一個 `add_task` 回覆，並分別在有和沒有
一個 `operation_key`的情況下重試。文件所述的用戶端測試會將 stdio 用戶端作為
子程序執行，並使用 `--record`，然後檢查記錄的追蹤。

## 記錄線路追蹤

```powershell
python -W error client.py --record trace.jsonl
python -W error wire_recorder.py --check trace.jsonl
```

若要記錄任何語言編寫的任何 stdio 伺服器，請將記錄器放在其
指令前面： `python wire_recorder.py --out trace.jsonl -- <server command>`.
請參閱 [分辨監聽串流與呼叫串流](../../README.md#tell-the-listen-stream-from-the-call-stream).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件由 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻譯而成。雖然我們致力於確保準確性，但請注意，機器自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議進行專業人工翻譯。我們不對因使用本翻譯而產生的任何誤解或誤釋承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->