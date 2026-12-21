# 明確的 context 與伺服器簽發的 handle

本課程以 [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
範例使用 Python **3.13.17** 和官方 `mcp` SDK **2.3.0**.

**階段 5 · 進階 · 預估 60–120 分鐘**, 不含環境設定、下載，
以及雲端資源佈建。請完成 [模組 09](../../09-CaseStudy/README.md)
並準備好 [本機測試環境](../README.md#run-and-validate).
handle 是用來參照伺服器端狀態的不透明識別碼。OS 代表
作業系統。

## 學習目標

- 透過工具引數和資源 URI 明確傳遞 context。
- 區分 context 選擇與存取資料的權限。
- 建立、使用、讓不透明 context handle 失效，並撤銷它。
- 設計不使用通訊協定工作階段的跨呼叫狀態。

## 為何以此取代 Roots

應用程式通常需要多次呼叫參照同一份文件。這
不需要用戶端公布檔案系統根目錄，也不需要伺服器記住
已初始化的連線。請從以下三種目前常用模式中選擇一種：

| 需求 | 模式 |
| --- | --- |
| 少量 context | 將允許清單中的文件名稱作為引數傳入 |
| 可定址的內容 | 讀取 `lesson://documents/weather` |
| 跨呼叫狀態 | 將伺服器簽發的不透明 handle 作為引數傳入 |

URI 和 handle 都不是授權決策。提供檔案系統
路徑並不代表獲准讀取該路徑。

## 執行範例

從 `05-AdvancedTopics`，安裝 [固定版本的需求套件](../../../../05-AdvancedTopics/requirements.txt)
至虛擬環境中，接著執行：

```powershell
python samples\advanced_client.py
```

此 [伺服器](../../../../05-AdvancedTopics/samples/advanced_server.py) 使用小型公開文件
允許清單，而非接受任意檔案系統路徑。
[用戶端](../../../../05-AdvancedTopics/samples/advanced_client.py) 開啟 `weather`，將傳回的
handle 傳給 `read_context`，並在 `finally` 區塊中關閉它。它使用
`Client(..., mode="2026-07-28")`；沒有初始化交握。

此 `ContextStore` 會將每個 handle 綁定至本機 OS 主體，讓它在 60 秒後失效
，並在每次讀取時重新檢查文件允許清單。撤銷操作會
移除 handle。未知、已失效、擁有者不符和已撤銷的 handle 都會傳回
相同錯誤，因此呼叫端無法分辨其他使用者的 handle。

這是一個 **僅限 stdio 的 context 範例**. 它與 OS 使用者的綁定適用於
在本機啟動的子程序，不適用於共用的遠端 HTTP 伺服器。部署版本
必須從經驗證的驗證中介軟體取得主體，
而非從工具引數、用戶端中繼資料或任意請求標頭取得。
如果多個複本需要共用 handle，請將 handle 存放在經授權的共用後端。
即使 handle 在密碼學上難以預測，仍要保留失效時間和每次操作的
授權檢查。

## 證明呼叫者 A 的 handle 對呼叫者 B 遭到拒絕

`test_caller_a_handle_is_denied_to_caller_b_over_mcp` 在
[`tests/test_advanced.py`](../../../../05-AdvancedTopics/tests/test_advanced.py) 中執行兩個同處理程序的
用戶端，對同一個共用的 `ContextStore`進行操作，主體分別為 `alice` 和 `bob`,
並協商 `2026-07-28`。Alice 開啟 context 並取得 handle。Bob
重放完全相同的 handle，並收到與 `Context unavailable` 相同的
錯誤，因此錯誤不會洩漏 handle 是否存在。Bob 的
`close_context` 也會失敗，而 Alice 之後仍可讀取。移除
`entry.principal != principal` 在 `ContextStore.read` 中的檢查，這項測試就會
失敗。handle 代表狀態；它絕不會授予呼叫者權限。

## MRTR 不是工作階段

當工具需要更多非敏感輸入時，請回傳一個 `InputRequiredResult`
，並讓用戶端帶著它重試原始操作。 `inputResponses`.
這項 [通訊協定課程](../mcp-protocol-features/README.md) 會練習這個流程。
如果使用 `requestState`，請將受完整性保護的狀態綁定至主體、
操作、參數和較短的失效時間；若操作需要，請在伺服器端強制單次使用。
此範例不需要 `requestState` ，因為它的
對象選擇只會影響唯讀簡報。

## 練習

執行 context 測試，接著在伺服器的允許清單中加入第三份文件。
確認未知名稱、路徑遍歷字串、擁有者不符、已失效的 handle，
以及已關閉的 handle 都會失敗。說明在遠端部署中，驗證會在哪裡提供身分。
。

```powershell
python -m pytest tests\test_advanced.py -q
```

## 歷史：Roots 過去的運作方式

> [!NOTE]
> 在 `2026-07-28`之前，伺服器可以傳送非請求的 `roots/list` 請求
> 來了解用戶端公開了哪些目錄。Roots 已被棄用，從
> `2026-07-28` 起，最早可能於 2027-07-28 移除；這個
> 日期並不保證會移除。仍需要 roots 的伺服器若要維持
> 相容性，會在 MRTR `input_required` 結果中詢問，而不是傳送
> 由伺服器發起的請求。Roots 從來不是存取控制邊界：
> 用戶端不會強制執行，因此伺服器仍須授權每個路徑。
> 請改為教導明確的引數、資源 URI 和伺服器簽發的 handle，
> 如同本課程所示。

## 檢查與回顧

持有 handle 是否能證明呼叫者有權讀取文件？不能。
伺服器必須在每次讀取時檢查呼叫者和失效時間。此本機範例會將
handle 綁定至作業系統使用者；共用服務則需要經驗證的
主體和適當的共用儲存空間。

## 參考資料

- [已棄用功能及其替代方案](https://modelcontextprotocol.io/specification/2026-07-28/deprecated)
- [無狀態生命週期](https://modelcontextprotocol.io/specification/2026-07-28/basic/lifecycle)
- [多輪往返請求](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/mrtr)

## 接下來

**上一課:** [多模態內容](../mcp-multi-modality/README.md) ·
**下一課:** [路由](../mcp-routing/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
此文件已使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們努力追求準確性，但請注意自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應視為權威來源。對於關鍵資訊，建議採用專業人工翻譯。我們不對因使用此翻譯所產生的任何誤解或誤譯承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->