# 在不假設其版本修訂的情況下觀察託管端點

本課程以 [MCP 規範 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

本機遷移實驗室證明課程中七月的行為。託管服務則是
一項獨立觀察，並非保證。這些附有日期的擷取資料顯示公開的
[Microsoft Learn MCP 端點](https://github.com/MicrosoftDocs/mcp) 正在回應
SDK 用戶端。沒有呼叫任何工具、沒有提供任何認證資料，也沒有使用任何付費
資源。

## 2026 年 12 月 5 日的觀察結果

用戶端：Python 3.13.14， `mcp==2.3.0`，Windows。端點：
`https://learn.microsoft.com/api/mcp`.

| UTC 開始時間 | 模式及證據 | 結果 | 可證明的事項 |
| --- | --- | --- | --- |
| 01:47:55.487194 | [現代版必需](../../../../../03-GettingStarted/20-migrate-legacy-peer/remote-observations/2026-12-05-learn-modern-required.json)，一次 `server/discover` 請求使用七月 `_meta` | HTTP 200，承載 JSON-RPC `-32601`: `Method 'server/discover' is not available.` 用戶端以 1 結束，且沒有傳送 `initialize`. | 此探測未能證明支援七月版本。HTTP 請求成功本身不代表 RPC 成功。單憑錯誤無法判定版本較舊。 |
| 01:47:56.823829 | [明確使用舊版](../../../../../03-GettingStarted/20-migrate-legacy-peer/remote-observations/2026-12-05-learn-explicit-legacy.json)，另一次連線使用 `initialize`, `notifications/initialized`，以及 `tools/list` | 握手請求使用 2025-11-25，伺服器則選用了 **2025-06-18**. 其中一個目錄頁面列出了 `microsoft_docs_search`, `microsoft_code_sample_search`，以及 `microsoft_docs_fetch`，沒有下一個游標。 | 擷取的連線使用了 2025-06-18 版本。列出工具並不能證明工具已執行、支援七月版本行為、傳送訂閱通知或支援擴充功能。 |

對於這次附有日期的觀察，現代版失敗是預期中的不支援情況，
並不代表可以在不作說明的情況下降級。下方第二個指令是另一個
明確選擇的相容性方案。HTTP 401 或 403 代表授權失敗，
並非協定較舊的證據；觀察器會引發錯誤，而不會記錄為
成功的舊版觀察結果。

這些是解碼後的 JSON-RPC 訊框和 HTTP 狀態觀察結果，並非封包
擷取資料。 `event` 記錄是記錄器的註記。舊版 SDK 亦曾嘗試進行其
傳輸層維護工作；兩筆 HTTP 405 狀態記錄沒有 RPC 方法，
亦無法指出協定版本。兩份追蹤記錄均未記錄 HTTP 認證資料、
Cookie 或工作階段代碼。
擷取資料中的伺服器指示和工具說明均屬不可信資料，
並非給讀者的指示，也不代表獲准呼叫工具。

## 刻意重現

一般實驗室和 CI 均保持離線。完成
[Python 設定](../solution/python/README.md#prerequisites-and-setup)後，請從
`03-GettingStarted/20-migrate-legacy-peer/solution/python`:

```powershell
python observe_learn.py --live --output learn-modern-required.json
```

上述觀察預期的結束代碼為 **1**, `Wire evidence: unproven`,
，並會出現探索錯誤。請勿自動以舊版模式重試。如要刻意進行
獨立的舊版觀察：

```powershell
python observe_learn.py --live --legacy-server --output learn-explicit-legacy.json
```

預期的結束代碼為 **0** ，而
`Wire evidence: legacy (initialize negotiated 2025-06-18)` 則是所擷取的
服務版本。未來的回應可能不同。兩個指令均設有 45 秒的
整體時限，並會儲存 UTC 時間戳記、用戶端版本及訊框。觀察器
使用固定的公開端點，沒有認證資料選項，也沒有 `tools/call` 路徑。
若沒有 `--live`，則會在連線或寫入觀察結果前失敗。

重新檢查時，請保留新的附日期檔案；不要覆寫歷史擷取資料來讓測試通過。請根據線上證據分類變更後的結果。
請根據線上證據分類變更後的結果。

## 離線驗證

```powershell
python -W error -m unittest -v test_migration
```

`RemoteObservationTests` 會使用迴環對等端點檢查拒絕情況、明確的舊版
清單、授權失敗及即時選擇加入功能。它亦會讀取已提交的
擷取資料，並證明 <strong>兩者都</strong> 不符合 `require_modern`。這些檢查會在範例 CI 中執行，不會向 Microsoft Learn 發出請求。它們保障的是
對附日期證據的解讀，而非即時服務能否持續提供。
對附日期證據的解讀，而非即時服務能否持續提供。

## 限制

- Foundry Toolbox 的兩個託管範例仍屬 <strong>未經驗證</strong>: 未使用任何專案
  端點或真實認證資料。請參閱 [第 3.16 課](../../16-foundry-toolbox/README.md)
  及 [Foundry 進階課程](../../../05-AdvancedTopics/mcp-foundry-toolbox/README.md).
- 這是 Python 用戶端連線至一個公開遠端伺服器的測試，並非 Inspector、
  VS Code、瀏覽器、已驗證的租戶或跨主機認證測試。
- 公告 `listChanged` 並不能證明通知已送達。
  沒有在遠端測試 Tasks、Apps、授權或工具執行。
- 這份 [12 月 3 日的觀察結果](../../../09-CaseStudy/docs-mcp/solution/python/README.md#microsoft-learn-explicit-legacy-interoperability)
  會保留作為歷史記錄；這些擷取資料增加了可重現的證據，並且不會
  改變課程以七月版本為目標的設定。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們力求準確，但請注意，自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議尋求專業人工翻譯。我們不對因使用本翻譯而引起的任何誤解或曲解承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->