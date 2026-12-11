# Python 中的訂閱

本課程以 [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

監聽棋盤變更、每次事件都重新擷取資料，並在伺服器
關閉串流後復原。請先閱讀 [課程概覽](../../README.md) 。

## 先決條件和設定

請使用 Python 3.13.17。在此目錄中：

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

客戶端會啟動 `server.py` 並透過 stdio 執行，逐步示範一次訂閱
生命週期，並輸出 JSON 報告。請與
[預期輸出](../../README.md#run-the-lab).

## 驗證

```powershell
python -W error -m unittest -v test_subscriptions
```

預期有 14 個測試通過。大部分測試會直接連線至程序內伺服器。
傳輸中斷測試則會透過記憶體串流執行 SDK 的 JSON-RPC 分派器，
關閉伺服器的輸出串流而不傳回完成結果，然後開啟一條
新連線。它會檢查 `SubscriptionLost`，重新監聽，以及在錯過變更後取得新的快照
，不重播事件，並傳送新事件。
重試測試會讓伺服器經由 `recording_relay` （取自
`wire_recorder.py`），丟棄第一個 `add_task` 回覆，並在重試時分別使用和不使用
一個 `operation_key`。文件所示客戶端測試會以
子程序執行 stdio 客戶端，並透過 `--record`，然後檢查記錄的追蹤資料。

## 記錄通訊追蹤

```powershell
python -W error client.py --record trace.jsonl
python -W error wire_recorder.py --check trace.jsonl
```

如要記錄任何語言編寫的 stdio 伺服器，請將記錄器放在其
命令前面： `python wire_recorder.py --out trace.jsonl -- <server command>`.
請參閱 [分辨監聽串流與呼叫串流](../../README.md#tell-the-listen-stream-from-the-call-stream).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件由 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻譯而成。雖然我們致力於確保準確性，但請注意，機器自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議進行專業人工翻譯。我們不對因使用本翻譯而產生的任何誤解或誤釋承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->