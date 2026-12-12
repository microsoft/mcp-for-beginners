# Python 中的訂閱

本課程針對 [MCP 規範 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

監聽看板變更，每次事件發生時重新取得資料，並在伺服器
關閉串流後復原。請先閱讀 [課程概覽](../../README.md) 。

## 前置條件及設定

使用 Python 3.13.17。在此目錄中：

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

在 macOS 上/Linux 上，使用 `source .venv/bin/activate` 啟用。
唯一固定版本的是 MCP SDK 2.3.0。

## 執行

```powershell
python -W error client.py
```

客戶端會以 `server.py` 透過 stdio 啟動，逐步示範一次訂閱生命週期，並列印 JSON 報告。請將其與
比較。
[預期輸出](../../README.md#run-the-lab).

## 驗證

```powershell
python -W error -m unittest -v test_subscriptions
```

預期有 14 項測試通過。大多數測試會直接連線至程序內伺服器。
傳輸中斷測試則會透過記憶體串流執行 SDK 的 JSON-RPC 分派器
，關閉伺服器的輸出而不提供完成結果，然後開啟一條
新連線。它會檢查 `SubscriptionLost`、重新監聽，以及新的快照
是否能在錯過變更後取得，並確認不會重播事件，以及新事件會送達。
重試測試會將伺服器的連線導向 `recording_relay` 來自
`wire_recorder.py`，丟棄第一個 `add_task` 回覆，並分別在有及沒有
一個 `operation_key`的情況下重試。文件所述的客戶端測試會將 stdio 客戶端作為
子程序執行，並使用 `--record`，然後檢查記錄的追蹤內容。

## 記錄線路追蹤

```powershell
python -W error client.py --record trace.jsonl
python -W error wire_recorder.py --check trace.jsonl
```

若要記錄任何語言編寫的 stdio 伺服器，請將記錄器放在其
命令前面： `python wire_recorder.py --out trace.jsonl -- <server command>`.
請參閱 [區分監聽串流與呼叫串流](../../README.md#tell-the-listen-stream-from-the-call-stream).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們力求準確，但請注意，自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議尋求專業人工翻譯。我們不對因使用本翻譯而引起的任何誤解或曲解承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->