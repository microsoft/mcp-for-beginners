# 明確傳遞上下文與伺服器簽發的控制代碼

本課程以 [MCP 規格 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
範例使用 Python **3.13.17** 及官方 `mcp` SDK **2.3.0**.

**第 5 階段 · 進階 · 預計需時 60–120 分鐘**, 不包括設定、下載及
雲端資源佈建。請完成 [模組 09](../../09-CaseStudy/README.md)
並準備好 [本機測試環境](../README.md#run-and-validate).
控制代碼是用來指向伺服器端狀態的不透明識別碼。OS 指
作業系統。

## 學習目標

- 透過工具引數和資源 URI 明確傳遞上下文。
- 區分上下文選擇與存取資料的權限。
- 建立、使用、到期及撤銷不透明的上下文控制代碼。
- 在不使用協定工作階段的情況下設計跨呼叫狀態。

## 為何以此取代 Roots

應用程式通常需要多次呼叫都參照同一份文件。這
並不表示用戶端必須宣告檔案系統根目錄，或伺服器必須記住
已初始化的連線。請從以下三種現行模式中選擇一種：

| 需求 | 模式 |
| --- | --- |
| 少量上下文 | 將允許清單中的文件名稱作為引數傳遞 |
| 可定址內容 | 讀取 `lesson://documents/weather` |
| 跨呼叫狀態 | 將伺服器簽發的不透明控制代碼作為引數傳遞 |

URI 和控制代碼都不是授權決定。提供檔案系統
路徑並不代表獲准讀取該路徑。

## 執行範例

在 `05-AdvancedTopics`中安裝 [已鎖定版本的依賴項](../../../../05-AdvancedTopics/requirements.txt)
在虛擬環境中，然後執行：

```powershell
python samples\advanced_client.py
```

該 [伺服器](../../../../05-AdvancedTopics/samples/advanced_server.py) 使用小型公開文件
允許清單，而不接受任意檔案系統路徑。
[用戶端](../../../../05-AdvancedTopics/samples/advanced_client.py) 開啟 `weather`，將傳回的
控制代碼傳遞至 `read_context`，並在一個 `finally` 區塊中將其關閉。它使用
`Client(..., mode="2026-07-28")`；無須進行初始化交握。

該 `ContextStore` 會將每個控制代碼綁定至本機 OS 主體，並在 60 秒後使其到期
，且每次讀取時都會重新檢查文件允許清單。撤銷時會移除控制代碼。未知、已到期、擁有者不符及已撤銷的控制代碼會產生
相同的錯誤，令呼叫端無法分辨其他用戶的控制代碼。
這是一個

僅限 stdio 的上下文範例 **其 OS 用戶綁定方式適用於**. 在本機啟動的子程序，而不適用於共用的遠端 HTTP 伺服器。已部署的
版本必須從經驗證的身份驗證中介軟體取得主體，
而不是從工具引數、用戶端中繼資料或任意請求標頭取得。
如果多個副本需要使用控制代碼，請將控制代碼儲存在已授權的共用後端。
即使控制代碼在密碼學上難以預測，仍須保留到期機制和逐項操作的授權檢查。
證明呼叫者 A 的控制代碼會被拒絕於呼叫者 B
在

## 會以同一個共用

`test_caller_a_handle_is_denied_to_caller_b_over_mcp` 中的兩個進程內用戶端執行測試，主體分別為
[`tests/test_advanced.py`](../../../../05-AdvancedTopics/tests/test_advanced.py) 和
，並協商 `ContextStore`。Alice 開啟上下文並取得控制代碼。Bob `alice` 重播該控制代碼時，會收到與 `bob`,
偽造的控制代碼相同的錯誤，因此錯誤不會洩露該控制代碼是否存在。Bob 的 `2026-07-28`也會失敗，而 Alice 之後仍可讀取。移除
中的檢查， `Context unavailable` 這項測試便會
失敗。控制代碼用來指向狀態；它絕不會授權呼叫者。
`close_context` MRTR 並非工作階段
`entry.principal != principal` 當工具需要更多非敏感輸入時，請傳回一個 `ContextStore.read` ，並讓用戶端以
重試原本的操作。

## 這項

協定課程 `InputRequiredResult`
會練習這個流程。 `inputResponses`.
如果使用 [，請將受完整性保護的狀態綁定至主體、](../mcp-protocol-features/README.md) 操作、參數及較短的到期時間；如操作有此要求，請在伺服器端強制單次使用。本範例不需要
，因為其 `requestState`受眾選擇只會影響唯讀簡報。
練習
執行上下文測試，然後在伺服器的允許清單中新增第三份文件。 `requestState` 確認未知名稱、路徑遍歷字串、擁有者不符、已到期的控制代碼
及已關閉的控制代碼都會失敗。說明在遠端部署中，身份驗證會在哪個位置提供身份識別。

## Roots 的運作歷史

在
之前，伺服器可傳送未經請求的
要求
以了解用戶端公開了哪些目錄。Roots 已被棄用，並可於 2027-07-28 或之後移除；該

```powershell
python -m pytest tests\test_advanced.py -q
```

## 日期並不代表承諾會移除。仍因

> [!NOTE]
> 相容性而需要 roots 的伺服器，會在 MRTR `2026-07-28`結果中要求提供，而不是透過伺服器主動發出的 `roots/list` 要求。Roots 從來不是存取控制邊界：用戶端不會強制執行這些限制，因此伺服器仍須授權每個路徑。
> 請改為教授明確引數、資源 URI 和伺服器簽發的控制代碼，
> `2026-07-28` 正如本課程所示。
> 檢查與回顧
> 持有控制代碼是否能證明呼叫者可讀取文件？不能。 `input_required` 伺服器必須在每次讀取時檢查呼叫者和到期時間。此本機範例會將控制代碼綁定至作業系統用戶；共用服務則需要經身份驗證的
> 主體及適當的共用儲存空間。
> 參考資料
> 已棄用功能及其替代方案
> 無狀態生命週期

## 多輪往返請求

接下來
上一課
多模態內容
下一課

## 路由

- [前一課：](https://modelcontextprotocol.io/specification/2026-07-28/deprecated)
- [多模態內容](https://modelcontextprotocol.io/specification/2026-07-28/basic/lifecycle)
- [下一課：](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/mrtr)

## 路由

**上一課:** [多模態內容](../mcp-multi-modality/README.md) ·
**下一課:** [路由](../mcp-routing/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們力求準確，但請注意，自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議尋求專業人工翻譯。我們不對因使用本翻譯而引起的任何誤解或曲解承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->