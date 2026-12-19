# 在不假設其版本的情況下觀察託管端點

本課程以 [MCP 規格 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

本機遷移實驗室證明課程的 7 月行為。託管服務則是
一項獨立觀察，並非保證。這些有日期的擷取記錄顯示，公開的
[Microsoft Learn MCP 端點](https://github.com/MicrosoftDocs/mcp) 正在回應
SDK 用戶端。沒有呼叫任何工具、沒有提供任何認證資料，也沒有使用任何付費
資源。

## 於 2026 年 12 月 5 日觀察

用戶端：Python 3.13.14， `mcp==2.3.0`，Windows。端點：
`https://learn.microsoft.com/api/mcp`.

| UTC 開始時間 | 模式與證據 | 結果 | 可證明的事項 |
| --- | --- | --- | --- |
| 01:47:55.487194 | [現代版（必需）](../../../../../03-GettingStarted/20-migrate-legacy-peer/remote-observations/2026-12-05-learn-modern-required.json)，一次 `server/discover` 使用 7 月版的請求 `_meta` | HTTP 200，並帶有 JSON-RPC `-32601`: `Method 'server/discover' is not available.` 用戶端以 1 結束，且沒有傳送任何 `initialize`. | 此探測未能證明支援 7 月版。HTTP 成功本身並不代表 RPC 成功。單憑該錯誤，無法判定使用的是較舊版本。 |
| 01:47:56.823829 | [明確指定舊版](../../../../../03-GettingStarted/20-migrate-legacy-peer/remote-observations/2026-12-05-learn-explicit-legacy.json)，使用另一條連線，並採用 `initialize`, `notifications/initialized`，以及 `tools/list` | 握手請求使用 2025-11-25，伺服器則選用了 **2025-06-18**. 目錄頁面列出了 `microsoft_docs_search`, `microsoft_code_sample_search`，以及 `microsoft_docs_fetch`，且沒有下一個游標。 | 此連線記錄使用了 2025-06-18。列出工具並不能證明工具已執行、支援 7 月版行為、會傳送訂閱通知，或支援擴充功能。 |

在這次有日期的觀察中，現代版失敗是預期中的不支援情況，
而非可以靜默降級的許可。下方第二個命令是明確選擇相容模式。
HTTP 401 或 403 表示授權失敗，
並非使用較舊協定的證據；觀察程式會拋出錯誤，而不會記錄為
成功的舊版觀察。

這些是已解碼的 JSON-RPC 訊框和 HTTP 狀態觀察結果，並非封包
擷取。 `event` 記錄是觀察程式的註記。舊版 SDK 亦嘗試了其
傳輸層維護操作；兩筆 HTTP 405 狀態記錄沒有 RPC 方法，也
無法指出協定版本。兩份追蹤記錄均未記錄 HTTP 認證資料、
Cookie 或工作階段控制代碼。
擷取記錄中的伺服器指示和工具說明均屬不可信資料，
並非給讀者的指示，也不代表獲准呼叫工具。

## 刻意重現

一般實驗室和 CI 均保持離線。完成
[Python 設定](../solution/python/README.md#prerequisites-and-setup)後，請在
`03-GettingStarted/20-migrate-legacy-peer/solution/python`:

```powershell
python observe_learn.py --live --output learn-modern-required.json
```

如要重現上述觀察，預期結束代碼為 **1**, `Wire evidence: unproven`,
，並出現探索錯誤。不要自動以舊版模式重試。如要刻意進行一次獨立的舊版觀察：
請刻意進行一次獨立的舊版觀察：

```powershell
python observe_learn.py --live --legacy-server --output learn-explicit-legacy.json
```

預期結束代碼為 **0** ，並且
`Wire evidence: legacy (initialize negotiated 2025-06-18)` 對於所擷取的
服務版本，結果可能與此不同。兩個命令均設有 45 秒的整體時限，並會儲存 UTC 時間戳記、用戶端版本及訊框。觀察程式
採用固定的公開端點，不提供認證資料選項，也不會使用
路徑。 `tools/call` 路徑。
若沒有 `--live`，程式會在連線或寫入觀察記錄前失敗。

重新檢查時，請另存一個新的有日期檔案；不要覆寫歷史擷取記錄來令測試通過。應根據線路證據判斷結果變化。
應根據線路證據判斷結果變化。

## 離線驗證

```powershell
python -W error -m unittest -v test_migration
```

`RemoteObservationTests` 會使用迴送對等端檢查連線遭拒、明確的舊版列出、授權失敗，以及即時選擇加入。它亦會讀取已提交的擷取記錄，並證明
已提交的擷取記錄，並證明
兩者都 <strong>均不</strong> 符合 `require_modern`。這些檢查會在範例 CI 中執行，不會向 Microsoft Learn 發出請求。它們保障的是對有日期證據的正確解讀，
而非即時服務能否持續提供。
而非即時服務能否持續提供。

## 限制

- Foundry Toolbox 的兩個託管範例仍屬 <strong>未經驗證</strong>: 沒有使用專案
  端點或真實認證資料。請參閱 [第 3.16 課](../../16-foundry-toolbox/README.md)
  以及 [進階 Foundry 課程](../../../05-AdvancedTopics/mcp-foundry-toolbox/README.md).
- 這是使用 Python 用戶端連接一部公開遠端伺服器的觀察，並非 Inspector、
  VS Code、瀏覽器、已驗證租戶或跨主機認證。
- 宣告支援 `listChanged` 並不能證明通知已送達。
  未有透過遠端方式測試 Tasks、Apps、授權或工具執行。
- 這份 [12 月 3 日的觀察](../../../09-CaseStudy/docs-mcp/solution/python/README.md#microsoft-learn-explicit-legacy-interoperability)
  會保留作為歷史記錄；這些擷取記錄則補充了可重現的證據，而不會
  改變課程以 7 月版為目標的設定。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們力求準確，但請注意，自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議尋求專業人工翻譯。我們不對因使用本翻譯而引起的任何誤解或曲解承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->