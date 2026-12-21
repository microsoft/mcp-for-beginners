# 明確的上下文與伺服器簽發的代碼

本課程以 [MCP 規格 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
範例使用 Python **3.13.17** 以及官方 `mcp` SDK **2.3.0**.

**階段 5 · 進階 · 預計需時 60–120 分鐘**, 不包括設定、下載，
及雲端配置。請先完成 [模組 09](../../09-CaseStudy/README.md)
並準備好 [本機測試環境](../README.md#run-and-validate).
代碼是不透明的識別碼，用來指向伺服器持有的狀態。OS 指
作業系統。

## 學習目標

- 透過工具參數及資源 URI 明確傳遞上下文。
- 區分上下文選擇與存取資料的權限。
- 建立、使用、到期及撤銷不透明的上下文代碼。
- 設計不使用協定工作階段的跨呼叫狀態。

## 為何這取代 Roots

應用程式通常需要多個呼叫參照同一份文件。這
不代表用戶端必須宣告檔案系統根目錄，也不代表伺服器要記住
已初始化的連線。請從以下三種現行模式中選擇：

| 需求 | 模式 |
| --- | --- |
| 簡單上下文 | 以參數傳遞允許清單內的文件名稱 |
| 可定址內容 | 讀取 `lesson://documents/weather` |
| 跨呼叫狀態 | 以參數傳遞伺服器簽發的不透明代碼 |

URI 和代碼都不是授權決定。提供檔案系統
路徑並不會授予讀取該路徑的權限。

## 執行範例

在 `05-AdvancedTopics`中，安裝 [已固定版本的需求套件](../../../../05-AdvancedTopics/requirements.txt)
至虛擬環境，然後執行：

```powershell
python samples\advanced_client.py
```

此 [伺服器](../../../../05-AdvancedTopics/samples/advanced_server.py) 使用小型公開文件
允許清單，而非接受任意檔案系統路徑。
[用戶端](../../../../05-AdvancedTopics/samples/advanced_client.py) 開啟 `weather`，傳遞傳回的
代碼至 `read_context`，並在 `finally` 區塊中關閉。它使用
`Client(..., mode="2026-07-28")`；沒有初始化交握。

此 `ContextStore` 會將每個代碼綁定至本機 OS 主體，並在 60 秒後
使其到期，而且每次讀取時都會重新檢查文件允許清單。撤銷操作會
移除代碼。未知、已到期、擁有者不符及已撤銷的代碼會產生
相同錯誤，讓呼叫者無法分辨其他使用者的代碼。

這是個 **僅限 stdio 的上下文範例**. 其 OS 使用者綁定適用於
本機啟動的子程序，不適用於共用的遠端 HTTP 伺服器。部署版本
必須從經驗證的驗證中介軟件取得主體，
而非從工具參數、用戶端中繼資料或任意請求標頭取得。
如果多個副本需要使用代碼，請將代碼儲存在經授權的共用後端。
即使代碼在密碼學上難以預測，仍要保留到期機制及
每項操作的授權檢查。

## 證明呼叫者 A 的代碼會被拒絕於呼叫者 B

`test_caller_a_handle_is_denied_to_caller_b_over_mcp` 在
[`tests/test_advanced.py`](../../../../05-AdvancedTopics/tests/test_advanced.py) 中，會執行兩個程序內
用戶端，並共用一個 `ContextStore`，主體分別為 `alice` 和 `bob`,
，並協商 `2026-07-28`。Alice 開啟上下文並取得代碼。Bob
重放該確切代碼，並收到與 `Context unavailable` 相同的
錯誤，因此錯誤不會透露代碼是否存在。Bob 的
`close_context` 亦會失敗，而 Alice 之後仍可讀取。移除
`entry.principal != principal` 中的 `ContextStore.read` 檢查，此測試
就會失敗。代碼用來指向狀態，絕不會授權呼叫者。

## MRTR 並非工作階段

當工具需要更多非敏感輸入時，請傳回 `InputRequiredResult`
，讓用戶端以 `inputResponses`.
重試原本的操作。 [協定課程](../mcp-protocol-features/README.md) 會示範此流程。
如果使用 `requestState`，請將受完整性保護的狀態綁定至主體、
操作、參數及較短的到期時間；如果操作要求單次使用，則須在伺服器端強制執行。
此範例不需要 `requestState` ，因為它的
對象選擇只會影響唯讀摘要。

## 練習

執行上下文測試，然後在伺服器的允許清單中加入第三份文件。
確認未知名稱、路徑遍歷字串、擁有者不符、已到期的代碼，
及已關閉的代碼都會失敗。說明在遠端部署中，驗證會在哪裏提供身分。
。

```powershell
python -m pytest tests\test_advanced.py -q
```

## 歷史：Roots 過去的運作方式

> [!NOTE]
> 在 `2026-07-28`之前，伺服器可以傳送非請求的 `roots/list` 請求
> 以了解用戶端公開了哪些目錄。Roots 已被棄用，並可於 2027-07-28 或之後移除；該
> `2026-07-28` 日期並非承諾會移除。仍因
> 相容性而需要 roots 的伺服器，會在 MRTR
> 結果中要求提供，而非使用 `input_required` 由伺服器發起的請求。Roots 從來都不是存取控制邊界：
> 用戶端不會強制執行，因此伺服器仍須為每條路徑授權。
> 因此，應教導使用明確參數、資源 URI 及伺服器簽發的代碼，
> 就像本課程所示。
> 。

## 檢查與回顧

持有代碼是否能證明呼叫者有權讀取文件？不能。
伺服器必須在每次讀取時檢查呼叫者及到期時間。此本機範例會將
代碼綁定至作業系統使用者；共用服務則需要經驗證的
主體及合適的共用儲存空間。

## 參考資料

- [已棄用的功能及替代方案](https://modelcontextprotocol.io/specification/2026-07-28/deprecated)
- [無狀態生命週期](https://modelcontextprotocol.io/specification/2026-07-28/basic/lifecycle)
- [多次往返請求](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/mrtr)

## 下一步

**上一頁:** [多模態內容](../mcp-multi-modality/README.md) ·
**下一頁:** [路由](../mcp-routing/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件由 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻譯而成。雖然我們致力於確保準確性，但請注意，機器自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議進行專業人工翻譯。我們不對因使用本翻譯而產生的任何誤解或誤釋承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->