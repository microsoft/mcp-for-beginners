# 明確的上下文與伺服器簽發的控制代碼

本課程以 [MCP 規格 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
範例使用 Python **3.13.17** 以及官方 `mcp` SDK **2.3.0**.

**階段 5 · 進階 · 預估 60–120 分鐘**, 不含環境設定、下載
與雲端佈建。請先完成 [模組 09](../../09-CaseStudy/README.md)
並準備好 [本機測試環境](../README.md#run-and-validate).
控制代碼是一種不透明識別碼，用來參照伺服器端保留的狀態。OS 指的是
作業系統。

## 學習目標

- 透過工具引數與資源 URI 明確傳遞上下文。
- 區分上下文選擇與存取資料的權限。
- 建立、使用、逾期失效及撤銷不透明的上下文控制代碼。
- 設計不使用協定工作階段的跨呼叫狀態。

## 為什麼要用這些方式取代 Roots

應用程式常需要讓多個呼叫參照同一份文件。這
不代表用戶端必須公布檔案系統根目錄，也不代表伺服器必須記住
已初始化的連線。請從以下三種目前可用的模式中選擇：

| 需求 | 模式 |
| --- | --- |
| 少量上下文 | 將允許清單中的文件名稱作為引數傳入 |
| 可定址的內容 | 讀取 `lesson://documents/weather` |
| 跨呼叫狀態 | 將伺服器簽發的不透明控制代碼作為引數傳入 |

URI 和控制代碼都不是授權判斷。提供檔案系統
路徑並不代表獲准讀取該路徑。

## 執行範例

從 `05-AdvancedTopics`，安裝 [固定版本的需求套件](../../../../05-AdvancedTopics/requirements.txt)
至虛擬環境中，然後執行：

```powershell
python samples\advanced_client.py
```

此 [伺服器](../../../../05-AdvancedTopics/samples/advanced_server.py) 使用小型的公開文件
允許清單，而不接受任意檔案系統路徑。
[用戶端](../../../../05-AdvancedTopics/samples/advanced_client.py) 開啟 `weather`，將傳回的
控制代碼傳給 `read_context`，並在 `finally` 區塊中關閉它。它使用
`Client(..., mode="2026-07-28")`；沒有初始化交握。

此 `ContextStore` 會將每個控制代碼綁定至本機 OS 主體，並在 60 秒後使其逾期失效
，且每次讀取時都會重新檢查文件允許清單。撤銷時會移除控制代碼。未知、逾期、非擁有者持有及已撤銷的控制代碼都會產生
相同的錯誤，因此呼叫端無法辨別其他使用者的控制代碼。
控制代碼。

這是一個 **僅使用 stdio 的上下文範例**. 其 OS 使用者綁定方式適用於
在本機啟動的子程序，不適用於共用的遠端 HTTP 伺服器。部署時的
版本必須從經驗證的驗證中介軟體取得主體，
而不是從工具引數、用戶端中繼資料或任意要求標頭取得。
如果多個副本需要共用控制代碼，請將控制代碼儲存在經授權的共用後端。
即使控制代碼在密碼學上難以預測，仍應保留逾期設定與每次操作的
授權檢查。

## 證明呼叫者 A 的控制代碼會被拒絕給呼叫者 B

`test_caller_a_handle_is_denied_to_caller_b_over_mcp` 在
[`tests/test_advanced.py`](../../../../05-AdvancedTopics/tests/test_advanced.py) 中，會使用
個用戶端在同一個共用 `ContextStore`上執行，主體分別為 `alice` 與 `bob`,
並協商 `2026-07-28`。Alice 開啟上下文並取得控制代碼。Bob
重播完全相同的控制代碼，並收到與 `Context unavailable` 相同的
錯誤，因此錯誤不會洩漏控制代碼是否存在。Bob 的
`close_context` 也會失敗，而 Alice 之後仍可讀取。移除
`entry.principal != principal` 中的檢查 `ContextStore.read` 就會使這項測試失敗。控制代碼代表狀態；它永遠不會授權呼叫端。
控制代碼代表狀態；它永遠不會授權呼叫端。

## MRTR 不是工作階段

當工具需要更多非敏感輸入時，請傳回一個 `InputRequiredResult`
並讓用戶端以 `inputResponses`.
重新嘗試原始操作。 [這堂](../mcp-protocol-features/README.md) 協定課程會練習這個流程。
如果使用 `requestState`，請將具完整性保護的狀態綁定至主體、
操作、參數與短暫的逾期時間；若操作要求單次使用，請在伺服器端強制執行。
此範例不需要 `requestState` ，因為它的
受眾選擇只會影響唯讀簡報。

## 練習

執行上下文測試，然後在伺服器的允許清單中新增第三份文件。
確認未知名稱、路徑遍歷字串、非擁有者持有、逾期控制代碼
及已關閉的控制代碼都會失敗。說明在遠端部署中，驗證會在哪裡提供身分。
遠端部署中，驗證會在哪裡提供身分。

```powershell
python -m pytest tests\test_advanced.py -q
```

## 歷史回顧：Roots 過去的運作方式

> [!NOTE]
> 在 `2026-07-28`之前，伺服器可以傳送未經請求的 `roots/list` 要求
> ，以了解用戶端公開了哪些目錄。Roots 已棄用，並且從 2027-07-28 起具備移除資格；該
> `2026-07-28` 日期並不代表承諾會在當天移除。若伺服器仍因
> 相容性而需要 roots，則會在 MRTR
> 結果中要求，而不是透過 `input_required` 伺服器發起的要求。Roots 從來不是存取控制邊界：
> 用戶端不會強制執行，因此伺服器仍須對每個路徑進行授權。
> 因此，應改為教授明確的引數、資源 URI 與伺服器簽發的控制代碼，
> 就像本課程所示。
> 就像本課程所示。

## 檢查與回顧

持有控制代碼是否就能證明呼叫端可以讀取文件？不行。
伺服器必須在每次讀取時檢查呼叫端與逾期狀態。這個本機範例會將
控制代碼綁定至作業系統使用者；共用服務則需要已驗證的
主體與適當的共用儲存空間。

## 參考資料

- [已棄用的功能與替代方案](https://modelcontextprotocol.io/specification/2026-07-28/deprecated)
- [無狀態生命週期](https://modelcontextprotocol.io/specification/2026-07-28/basic/lifecycle)
- [多輪往返要求](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/mrtr)

## 接下來

**上一課:** [多模態內容](../mcp-multi-modality/README.md) ·
**下一課:** [路由](../mcp-routing/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
此文件已使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們努力追求準確性，但請注意自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應視為權威來源。對於關鍵資訊，建議採用專業人工翻譯。我們不對因使用此翻譯所產生的任何誤解或誤譯承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->