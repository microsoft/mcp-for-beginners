# 觀察託管端點，而不假設其修訂版本

本課程以 [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

本地遷移實驗室證明課程的七月行為。託管服務是
一項獨立觀察，並非保證。以下有日期的擷取資料顯示公開的
[Microsoft Learn MCP endpoint](https://github.com/MicrosoftDocs/mcp) 正在回應
一個 SDK 用戶端。沒有呼叫任何工具、沒有提供憑證，也沒有使用付費
資源。

## 於 2026 年 12 月 5 日觀察

用戶端：Python 3.13.14， `mcp==2.3.0`，Windows。端點：
`https://learn.microsoft.com/api/mcp`.

| UTC 開始時間 | 模式及證據 | 結果 | 證明的事項 |
| --- | --- | --- | --- |
| 01:47:55.487194 | [現代必要版本](../../../../../03-GettingStarted/20-migrate-legacy-peer/remote-observations/2026-12-05-learn-modern-required.json)，一個 `server/discover` 個使用七月版本的要求 `_meta` | HTTP 200，內含 JSON-RPC `-32601`: `Method 'server/discover' is not available.` 用戶端以 1 結束，且沒有傳送任何 `initialize`. | 此探測未能證明支援七月版本。HTTP 成功本身並不代表 RPC 成功。單憑錯誤無法判斷使用的是較舊修訂版本。 |
| 01:47:56.823829 | [明確使用舊版](../../../../../03-GettingStarted/20-migrate-legacy-peer/remote-observations/2026-12-05-learn-explicit-legacy.json)，另行建立連線，使用 `initialize`, `notifications/initialized`，以及 `tools/list` | 握手要求使用 2025-11-25，而伺服器選用 **2025-06-18**. 唯一的目錄頁列出 `microsoft_docs_search`, `microsoft_code_sample_search`，以及 `microsoft_docs_fetch`，沒有下一頁游標。 | 擷取的連線使用 2025-06-18。列出工具並不能證明這些工具曾執行、支援七月版本行為、傳送訂閱通知，或支援擴充功能。 |

對於這次有日期的觀察而言，現代版本失敗是預期中的不支援情況，
並不代表可以在未明確告知的情況下降級。以下第二個指令是另一項
明確選擇的相容性方案。HTTP 401 或 403 是授權失敗，
並非使用較舊協定的證據；觀察器會因此引發錯誤，而不會記錄為
成功的舊版觀察。

這些是已解碼的 JSON-RPC 訊框及 HTTP 狀態觀察結果，而不是封包
擷取。 `event` 記錄是記錄器的備註。舊版 SDK 亦曾嘗試進行
傳輸維護；兩筆 HTTP 405 狀態記錄沒有 RPC 方法，也
無法指出協定修訂版本。兩份追蹤記錄均沒有記錄 HTTP 憑證、
Cookie 或工作階段識別碼。
擷取資料中的伺服器指示及工具說明均屬不可信資料，
並非給讀者的指示，也不代表獲准呼叫工具。

## 刻意重現

一般實驗室及 CI 均保持離線。完成
[Python 設定](../solution/python/README.md#prerequisites-and-setup)後，從
`03-GettingStarted/20-migrate-legacy-peer/solution/python`:

```powershell
python observe_learn.py --live --output learn-modern-required.json
```

如要重現上述觀察，預期結束代碼為 **1**, `Wire evidence: unproven`,
，並會出現探索錯誤。請勿自動以舊版模式重試。如要刻意進行
獨立的舊版觀察：

```powershell
python observe_learn.py --live --legacy-server --output learn-explicit-legacy.json
```

預期結束代碼為 **0** ，而
`Wire evidence: legacy (initialize negotiated 2025-06-18)` 則是已擷取的
服務版本。未來的回應可能不同。兩個指令的整體時限均為 45 秒，
並會儲存 UTC 時間戳記、用戶端版本及訊框。觀察器使用
固定的公開端點，沒有憑證選項，也沒有 `tools/call` 路徑。
如果沒有 `--live`，程式會在連線或寫入觀察結果之前失敗。

重新檢查時，請保留新的有日期檔案；不要覆寫歷史擷取資料來令測試通過。
請根據線上證據判定結果有何變化。

## 離線驗證

```powershell
python -W error -m unittest -v test_migration
```

`RemoteObservationTests` 會使用迴環對等端檢查拒絕連線、明確的舊版
列舉、授權失敗及即時啟用選項。它亦會讀取已提交的
擷取資料，並證明 <strong>兩者皆不</strong> 符合 `require_modern`。這些檢查會在範例 CI 中執行，無須向 Microsoft Learn 傳送要求。它們保障的是
對有日期證據的解讀，而非即時服務能否持續使用。
（以上承接前句）

## 限制

- Foundry Toolbox 的兩個託管範例仍然 <strong>未經驗證</strong>: 沒有使用專案
  端點或真實憑證。請參閱 [第 3.16 課](../../16-foundry-toolbox/README.md)
  及 [進階 Foundry 課程](../../../05-AdvancedTopics/mcp-foundry-toolbox/README.md).
- 這是 Python 用戶端連接單一公開遠端伺服器的測試，並非 Inspector、
  VS Code、瀏覽器、已驗證租用戶或跨主機認證。
- 宣稱支援 `listChanged` 並非通知已送達的證據。
  未有在遠端測試 Tasks、Apps、授權及工具執行。
- 這次 [12 月 3 日的觀察](../../../09-CaseStudy/docs-mcp/solution/python/README.md#microsoft-learn-explicit-legacy-interoperability)
  會保留作為歷史記錄；這些擷取資料增添了可重現的證據，且不會
  更改課程的七月目標。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件由 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻譯而成。雖然我們致力於確保準確性，但請注意，機器自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議進行專業人工翻譯。我們不對因使用本翻譯而產生的任何誤解或誤釋承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->