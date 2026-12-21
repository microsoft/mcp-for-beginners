# 在不假設修訂版本的情況下觀察託管端點

本課程以 [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

本地遷移實驗室證明課程中七月的行為。託管服務是
另一項獨立觀察，並非保證。以下有日期的擷取記錄顯示公開的
[Microsoft Learn MCP endpoint](https://github.com/MicrosoftDocs/mcp) 正在回應
SDK 用戶端。沒有呼叫任何工具、沒有提供憑證，也沒有使用付費
資源。

## 於 2026 年 12 月 5 日觀察

用戶端：Python 3.13.14， `mcp==2.3.0`，Windows。端點：
`https://learn.microsoft.com/api/mcp`.

| UTC 開始時間 | 模式及證據 | 結果 | 證明內容 |
| --- | --- | --- | --- |
| 01:47:55.487194 | [現代版必需](../../../../../03-GettingStarted/20-migrate-legacy-peer/remote-observations/2026-12-05-learn-modern-required.json)，一次 `server/discover` 要求採用七月版 `_meta` | HTTP 200，並附有 JSON-RPC `-32601`: `Method 'server/discover' is not available.` 用戶端以 1 結束，且沒有傳送任何 `initialize`. | 此探測未能證明支援七月版。HTTP 成功本身不代表 RPC 成功。單憑錯誤無法判斷修訂版本是否較舊。 |
| 01:47:56.823829 | [明確選用舊版](../../../../../03-GettingStarted/20-migrate-legacy-peer/remote-observations/2026-12-05-learn-explicit-legacy.json)，另一個獨立連線使用 `initialize`, `notifications/initialized`，以及 `tools/list` | 握手要求使用 2025-11-25，而伺服器選用了 **2025-06-18**. 唯一的目錄頁列出 `microsoft_docs_search`, `microsoft_code_sample_search`，以及 `microsoft_docs_fetch`，沒有下一個游標。 | 擷取的連線使用 2025-06-18。列出工具並不能證明工具已執行、七月版行為、訂閱傳送或擴充功能支援。 |

對這次有日期的觀察而言，現代版失敗是預期中的不支援情況，
而不是可以靜默降級的許可。以下第二個指令是獨立的、
明確的相容性選擇。HTTP 401 或 403 代表授權失敗，
並非舊版協定的證據；觀察程式會直接引發錯誤，而不會記錄為
成功的舊版觀察。

這些是已解碼的 JSON-RPC 訊框和 HTTP 狀態觀察結果，並非封包
擷取。 `event` 記錄是記錄器的備註。舊版 SDK 亦嘗試進行其
傳輸例行處理；兩筆 HTTP 405 狀態記錄沒有 RPC 方法，也
無法識別協定修訂版本。兩條追蹤記錄均沒有記錄 HTTP 憑證、
Cookie 或工作階段代碼。
擷取記錄中的伺服器指示和工具描述均為不可信資料，
並非給讀者的指示，也不代表獲准呼叫工具。

## 刻意重現

一般實驗室和 CI 都保持離線。完成
[Python 設定](../solution/python/README.md#prerequisites-and-setup)後，從
`03-GettingStarted/20-migrate-legacy-peer/solution/python`:

```powershell
python observe_learn.py --live --output learn-modern-required.json
```

上述觀察預期結束代碼為 **1**, `Wire evidence: unproven`,
並出現探索錯誤。請勿自動以舊版模式重試。若要刻意進行
獨立的舊版觀察：

```powershell
python observe_learn.py --live --legacy-server --output learn-explicit-legacy.json
```

預期結束代碼為 **0** 以及
`Wire evidence: legacy (initialize negotiated 2025-06-18)` 所擷取的
服務版本。日後的回應可能會有所不同。兩個指令均設有 45 秒
總時限，並會儲存 UTC 時間戳記、用戶端版本和訊框。觀察程式
使用固定的公開端點，沒有憑證選項，也沒有 `tools/call` 路徑。
若沒有 `--live`，程式會在連線或寫入觀察結果前失敗。

重新檢查時請保留新的有日期檔案；不要覆寫歷史擷取記錄來令測試通過。請根據線上證據為結果變化分類。
請根據線上證據為結果變化分類。

## 離線驗證

```powershell
python -W error -m unittest -v test_migration
```

`RemoteObservationTests` 使用迴環對等端點檢查拒絕連線、明確指定舊版
列出項目、授權失敗及即時選擇加入。它亦會讀取已提交的
擷取記錄，並證明 <strong>兩者均不</strong> 符合 `require_modern`。這些檢查會在範例 CI 中執行，不會向 Microsoft Learn 發出要求。它們保障的是
對有日期證據的解讀，而非即時服務持續可用。
對有日期證據的解讀，而非即時服務持續可用。

## 限制

- Foundry Toolbox 的兩個託管範例仍然 <strong>未經驗證</strong>: 沒有使用專案
  端點或真實憑證。請參閱 [第 3.16 課](../../16-foundry-toolbox/README.md)
  及 [Foundry 進階課程](../../../05-AdvancedTopics/mcp-foundry-toolbox/README.md).
- 這是 Python 用戶端連線至一部公開遠端伺服器的測試，並非 Inspector、
  VS Code、瀏覽器、已驗證租用戶或跨主機認證測試。
- 宣告支援 `listChanged` 並不代表通知已送達。
  未有遠端測試 Tasks、Apps、授權及工具執行。
- 這次 [12 月 3 日的觀察](../../../09-CaseStudy/docs-mcp/solution/python/README.md#microsoft-learn-explicit-legacy-interoperability)
  會保留作為歷史記錄；這些擷取記錄增加了可重現的證據，但不會
  更改課程的七月目標。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件由 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻譯而成。雖然我們致力於確保準確性，但請注意，機器自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議進行專業人工翻譯。我們不對因使用本翻譯而產生的任何誤解或誤釋承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->