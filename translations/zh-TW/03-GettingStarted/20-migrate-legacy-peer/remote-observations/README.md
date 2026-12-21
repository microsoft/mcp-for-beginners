# 觀察代管端點，但不要假定其版本

本課程以 [MCP 規格 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

本機遷移實驗室驗證了課程的 7 月行為。代管服務是
另一項獨立觀察，並非保證。以下日期明確的擷取資料顯示，公開的
[Microsoft Learn MCP 端點](https://github.com/MicrosoftDocs/mcp) 透過
SDK 用戶端回應。未呼叫任何工具、未提供任何憑證，也未使用任何付費
資源。

## 2026 年 12 月 5 日的觀察結果

用戶端：Python 3.13.14， `mcp==2.3.0`，Windows。端點：
`https://learn.microsoft.com/api/mcp`.

| UTC 開始時間 | 模式與證據 | 結果 | 可證明的事項 |
| --- | --- | --- | --- |
| 01:47:55.487194 | [現代版必要項目](../../../../../03-GettingStarted/20-migrate-legacy-peer/remote-observations/2026-12-05-learn-modern-required.json)，一個 `server/discover` 使用 7 月版的請求 `_meta` | HTTP 200，內含 JSON-RPC `-32601`: `Method 'server/discover' is not available.` 用戶端以 1 結束，且未傳送任何 `initialize`. | 此探測未能證明支援 7 月版。HTTP 成功不代表 RPC 成功。單憑錯誤本身無法判定版本較舊。 |
| 01:47:56.823829 | [明確使用舊版](../../../../../03-GettingStarted/20-migrate-legacy-peer/remote-observations/2026-12-05-learn-explicit-legacy.json)，另開一個連線，並使用 `initialize`, `notifications/initialized`，以及 `tools/list` | 交握要求使用 2025-11-25，伺服器則選用了 **2025-06-18**. 唯一一個目錄頁面列出了 `microsoft_docs_search`, `microsoft_code_sample_search`，以及 `microsoft_docs_fetch`，且沒有下一個游標。 | 擷取的連線使用了 2025-06-18。列出工具並不能證明工具已執行、支援 7 月版行為、提供訂閱傳遞或支援擴充功能。 |

對於這次有日期的觀察，現代版失敗是預期中的不支援情況，
而不是可默默降級的許可。以下第二個命令是明確選擇的
相容模式。HTTP 401 或 403 代表授權失敗，
並非使用較舊協定的證據；觀察器會直接引發錯誤，而不會記錄為
成功的舊版觀察結果。

這些是解碼後的 JSON-RPC 框架與 HTTP 狀態觀察結果，不是封包
擷取。 `event` 記錄是記錄器的備註。舊版 SDK 也嘗試了其
傳輸層維護作業；兩筆 HTTP 405 狀態記錄沒有 RPC 方法，
也無法指出協定版本。兩份追蹤記錄都沒有記錄 HTTP 憑證、
Cookie 或工作階段代碼。
擷取資料中的伺服器指示與工具描述均為不受信任的資料，
不是給讀者的指示，也不代表允許呼叫工具。

## 刻意重現

一般實驗室與 CI 維持離線。完成
[Python 設定](../solution/python/README.md#prerequisites-and-setup)後，從
`03-GettingStarted/20-migrate-legacy-peer/solution/python`:

```powershell
python observe_learn.py --live --output learn-modern-required.json
```

對於上述觀察結果，預期結束代碼為 **1**, `Wire evidence: unproven`,
，並出現探索錯誤。不要自動以舊版模式重試。若要刻意進行一次獨立的
舊版觀察：

```powershell
python observe_learn.py --live --legacy-server --output learn-explicit-legacy.json
```

預期結束代碼為 **0** ，並且
`Wire evidence: legacy (initialize negotiated 2025-06-18)` 對應所擷取的
服務版本。未來的回應可能不同。兩個命令的整體執行時間上限皆為 45 秒，並會儲存 UTC 時間戳記、用戶端版本與框架。觀察器使用
固定的公開端點，不提供憑證選項，也沒有
路徑。 `tools/call` 如果沒有
， `--live`它會在連線或寫入觀察結果之前失敗。

重新檢查時，請保留新的日期檔案；不要覆寫歷史擷取資料來讓測試通過。請根據線上傳輸證據判定結果是否改變。
離線驗證

## 使用迴路端點對等端檢查拒絕連線、明確使用舊版的

```powershell
python -W error -m unittest -v test_migration
```

`RemoteObservationTests` 清單、授權失敗與即時選擇加入。它也會讀取已提交的
擷取資料，並證明
兩者皆不 <strong>符合</strong> 。這些檢查會在範例 CI 中執行，不會向 Microsoft Learn 發出請求。它們保障的是對有日期證據的詮釋， `require_modern`而非即時服務持續可用。
限制
Foundry Toolbox 的兩個代管範例仍為

## 未驗證

- 未使用任何專案 **端點或實際憑證。請參閱**: 第 3.16 課
  以及 [Foundry 進階課程](../../16-foundry-toolbox/README.md)
  這是 Python 用戶端連線至一台公開遠端伺服器的測試，不是 Inspector、 [VS Code、瀏覽器、已驗證租用戶或跨主機認證測試。](../../../05-AdvancedTopics/mcp-foundry-toolbox/README.md).
- 宣告
  不代表通知已送達的證據。
- 遠端未測試工作、Apps、授權或工具執行。 `listChanged` 此
  12 月 3 日的觀察結果
- 會保留作為歷史資料；這些擷取資料新增了可重現的證據，且不會 [變更課程的 7 月目標。](../../../09-CaseStudy/docs-mcp/solution/python/README.md#microsoft-learn-explicit-legacy-interoperability)
  發出的請求。
  未驗證

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
此文件已使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們努力追求準確性，但請注意自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應視為權威來源。對於關鍵資訊，建議採用專業人工翻譯。我們不對因使用此翻譯所產生的任何誤解或誤譯承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->