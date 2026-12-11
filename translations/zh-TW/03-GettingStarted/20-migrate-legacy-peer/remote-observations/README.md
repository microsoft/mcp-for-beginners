# 觀察託管端點，但不要預設其版本

本課程以 [MCP 規格 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

本機遷移實驗室證明了課程中 7 月的行為。託管服務是
另一項觀察結果，而非保證。這些具日期的擷取資料顯示公開的
[Microsoft Learn MCP 端點](https://github.com/MicrosoftDocs/mcp) 透過
SDK 用戶端回應。未呼叫任何工具、未提供任何憑證，也未使用任何付費
資源。

## 2026 年 12 月 5 日的觀察結果

用戶端：Python 3.13.14、 `mcp==2.3.0`、Windows。端點：
`https://learn.microsoft.com/api/mcp`.

| UTC 開始時間 | 模式與證據 | 結果 | 可證明的內容 |
| --- | --- | --- | --- |
| 01:47:55.487194 | [現代版必要](../../../../../03-GettingStarted/20-migrate-legacy-peer/remote-observations/2026-12-05-learn-modern-required.json)，一個 `server/discover` 使用 7 月版的請求 `_meta` | HTTP 200，內含 JSON-RPC `-32601`: `Method 'server/discover' is not available.` 用戶端以 1 結束，且未傳送任何 `initialize`. | 此探測並未證實支援 7 月版。HTTP 成功本身不代表 RPC 成功。單憑錯誤無法判定是否使用較舊版本。 |
| 01:47:56.823829 | [明確使用舊版](../../../../../03-GettingStarted/20-migrate-legacy-peer/remote-observations/2026-12-05-learn-explicit-legacy.json)，以另一個連線搭配 `initialize`, `notifications/initialized`，以及 `tools/list` | 交握要求使用 2025-11-25，伺服器則選用了 **2025-06-18**. 唯一一頁目錄列出了 `microsoft_docs_search`, `microsoft_code_sample_search`，以及 `microsoft_docs_fetch`，且沒有下一個游標。 | 擷取的連線使用 2025-06-18。列出工具並不能證明這些工具曾執行、支援 7 月版行為、傳送訂閱通知或支援擴充功能。 |

對於這次具日期的觀察結果，現代版失敗是預期中的不支援情況，
並不表示可以在未明說的情況下改用舊版。下方第二個命令是另一項
明確選擇的相容性設定。HTTP 401 或 403 代表授權失敗，
而非較舊協定的證據；觀察程式會直接引發錯誤，而不會記錄為
成功的舊版觀察結果。

這些是解碼後的 JSON-RPC 訊框與 HTTP 狀態觀察結果，不是封包
擷取資料。 `event` 記錄是觀察程式的附註。舊版 SDK 也嘗試執行其
傳輸維護作業；兩筆 HTTP 405 狀態記錄沒有 RPC 方法資訊，
也無法指出協定版本。兩份追蹤記錄都未記錄 HTTP 憑證、
Cookie 或工作階段控制代碼。
擷取資料中的伺服器指示與工具描述都是不可信資料，
不是給讀者的指示，也不代表有權呼叫工具。

## 刻意重現

一般實驗室與 CI 維持離線。完成
[Python 設定](../solution/python/README.md#prerequisites-and-setup)後，從
`03-GettingStarted/20-migrate-legacy-peer/solution/python`:

```powershell
python observe_learn.py --live --output learn-modern-required.json
```

如要重現上述觀察結果，預期結束代碼為 **1**, `Wire evidence: unproven`,
，並會出現探索錯誤。請勿自動重試並改用舊版模式。若要刻意進行
獨立的舊版觀察：

```powershell
python observe_learn.py --live --legacy-server --output learn-explicit-legacy.json
```

預期結束代碼為 **0** ，以及
`Wire evidence: legacy (initialize negotiated 2025-06-18)` 擷取到的
服務版本。未來的回應可能有所不同。兩個命令的總執行時間上限皆為 45 秒，
並會儲存 UTC 時間戳記、用戶端版本與訊框。觀察程式
使用固定的公開端點，沒有憑證選項，也沒有 `tools/call` 路徑。
若沒有 `--live`，程式會在連線或寫入觀察結果之前失敗。

重新檢查時，請保留新的具日期檔案；不要覆寫歷史擷取資料來讓測試通過。
請根據線上證據判定結果變化。

## 離線驗證

```powershell
python -W error -m unittest -v test_migration
```

`RemoteObservationTests` 會使用迴路端對等端點，檢查拒絕連線、明確使用舊版的
列舉、授權失敗及即時選擇加入。它也會讀取已提交的
擷取資料，並證明 <strong>兩者都不</strong> 符合 `require_modern`。這些檢查會
在範例 CI 中執行，不會向 Microsoft Learn 發出請求。它們保護的是
對具日期證據的詮釋，而非確保即時服務持續可用。

## 限制

- Foundry Toolbox 的兩個託管範例仍屬於 <strong>未經驗證</strong>: 未使用任何專案
  端點或實際憑證。請參閱 [第 3.16 課](../../16-foundry-toolbox/README.md)
  以及 [Foundry 進階課程](../../../05-AdvancedTopics/mcp-foundry-toolbox/README.md).
- 這是 Python 用戶端連線至一部公開遠端伺服器的結果，不代表 Inspector、
  VS Code、瀏覽器、已驗證租用戶或跨主機認證的結果。
- 宣告支援 `listChanged` 並不能證明通知已送達。
  未在遠端測試工作、Apps、授權或工具執行。
- 這份 [12 月 3 日的觀察結果](../../../09-CaseStudy/docs-mcp/solution/python/README.md#microsoft-learn-explicit-legacy-interoperability)
  會保留作為歷史紀錄；這些擷取資料增加了可重現的證據，且不會
  變更課程設定的 7 月目標。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
此文件已使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們努力追求準確性，但請注意自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應視為權威來源。對於關鍵資訊，建議採用專業人工翻譯。我們不對因使用此翻譯所產生的任何誤解或誤譯承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->