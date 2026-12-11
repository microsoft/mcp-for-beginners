# Python 中的訂閱

本課程以 [MCP 規格 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

監聽 board 變更、在每個事件發生時重新擷取資料，並在伺服器
關閉串流後復原。請先閱讀 [課程概覽](../../README.md) 作為第一步。

## 先備條件與設定

使用 Python 3.13.17。在此目錄中：

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

在 macOS 上/Linux 上，請啟用 `source .venv/bin/activate` 而非前述方式。
唯一固定版本的是 MCP SDK 2.3.0。

## 執行

```powershell
python -W error client.py
```

用戶端會透過 stdio 啟動 `server.py` ，逐步示範一個訂閱
生命週期，並印出 JSON 報告。請將它與
[預期輸出](../../README.md#run-the-lab).

## 驗證

```powershell
python -W error -m unittest -v test_subscriptions
```

預期有 14 個測試通過。大多數測試會直接連線到程序內伺服器。
傳輸中斷測試則會透過記憶體串流執行 SDK 的 JSON-RPC 分派器
、關閉伺服器的輸出而不傳回完成結果，並開啟
新的連線。它會檢查 `SubscriptionLost`、重新監聽、取得新的快照
以涵蓋錯過的變更、不重播事件，以及傳送新事件。
重試測試會將伺服器的請求導向 `recording_relay` 所提供的
`wire_recorder.py`，捨棄第一個 `add_task` 回覆，並分別在有和沒有
某個 `operation_key`的情況下重試。文件所述用戶端測試會將 stdio 用戶端作為
子程序執行，並搭配 `--record`，然後檢查記錄的追蹤。

## 記錄線路追蹤

```powershell
python -W error client.py --record trace.jsonl
python -W error wire_recorder.py --check trace.jsonl
```

若要記錄任何語言撰寫的 stdio 伺服器，請將記錄器放在其
指令前面： `python wire_recorder.py --out trace.jsonl -- <server command>`.
另請參閱 [辨別監聽串流與呼叫串流](../../README.md#tell-the-listen-stream-from-the-call-stream).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
此文件已使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們努力追求準確性，但請注意自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應視為權威來源。對於關鍵資訊，建議採用專業人工翻譯。我們不對因使用此翻譯所產生的任何誤解或誤譯承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->