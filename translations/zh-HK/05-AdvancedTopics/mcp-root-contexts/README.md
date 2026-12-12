# 明確傳遞的上下文與伺服器簽發的控制代碼

本課程以 [MCP 規格 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
範例使用 Python **3.13.17** 及官方 `mcp` SDK **2.3.0**.

**第 5 階段 · 進階 · 預計需時 60–120 分鐘**, 不包括設定、下載、
及雲端佈建。請完成 [模組 09](../../09-CaseStudy/README.md)
並準備好 [本機測試環境](../README.md#run-and-validate).
控制代碼是不透明識別碼，用於參照伺服器端保存的狀態。OS 指
作業系統。

## 學習目標

- 透過工具引數及資源 URI 明確傳遞上下文。
- 區分上下文選擇與存取資料的權限。
- 建立、使用、到期及撤銷不透明的上下文控制代碼。
- 設計不依賴協定工作階段的跨呼叫狀態。

## 點解這可取代 Roots

應用程式通常需要多個呼叫參照同一份文件。這
並不代表客戶端需要公布檔案系統根目錄，亦不代表伺服器需要記住
已初始化的連線。可選用以下三種現行模式之一：

| 要求 | 模式 |
| --- | --- |
| 少量上下文 | 將允許清單中的文件名稱作為引數傳遞 |
| 可定址內容 | 讀取 `lesson://documents/weather` |
| 跨呼叫狀態 | 將伺服器簽發的不透明控制代碼作為引數傳遞 |

URI 和控制代碼都不是授權決定。提供檔案系統
路徑並不代表獲准讀取該路徑。

## 執行範例

從 `05-AdvancedTopics`安裝 [已固定版本的依賴項](../../../../05-AdvancedTopics/requirements.txt)
至虛擬環境中，然後執行：

```powershell
python samples\advanced_client.py
```

此 [伺服器](../../../../05-AdvancedTopics/samples/advanced_server.py) 使用小型的公開文件
允許清單，而非接受任意檔案系統路徑。
[客戶端](../../../../05-AdvancedTopics/samples/advanced_client.py) 開啟 `weather`，將傳回的
控制代碼傳給 `read_context`，並在一個 `finally` 區塊中關閉它。它使用
`Client(..., mode="2026-07-28")`；沒有初始化交握。

此 `ContextStore` 會將每個控制代碼綁定至本機 OS 主體，並在 60 秒後到期
，且每次讀取時都會重新檢查文件允許清單。撤銷操作會移除控制代碼。未知、已到期、擁有者不符及已撤銷的控制代碼都會產生
相同錯誤，因此呼叫端無法分辨其他使用者的控制代碼。
這是

僅限 stdio 的上下文範例 **它將控制代碼綁定至 OS 使用者，適用於**. 本機啟動的子程序，而非共用的遠端 HTTP 伺服器。已部署的
版本必須從經驗證的身份驗證中介軟件取得主體，
而非來自工具引數、客戶端中繼資料或任意請求標頭。
如果多個複本需要共用控制代碼，請將它們儲存在已授權的共用後端。
即使控制代碼在密碼學上難以預測，仍須保留到期機制及每次操作的授權檢查。
證明呼叫者 A 的控制代碼不會獲准供呼叫者 B 使用
在

## 會以兩個同一程序內的

`test_caller_a_handle_is_denied_to_caller_b_over_mcp` 客戶端，針對一個共用的
[`tests/test_advanced.py`](../../../../05-AdvancedTopics/tests/test_advanced.py) 執行，並使用主體
及 `ContextStore`進行協商 `alice` 。Alice 開啟上下文並取得控制代碼。Bob `bob`,
重新提交完全相同的控制代碼，並收到與 `2026-07-28`偽造的控制代碼相同的
錯誤，因此錯誤不會透露該控制代碼是否存在。Bob 的 `Context unavailable` 也會失敗，而 Alice 之後仍可讀取。移除
中的檢查，
`close_context` 這項測試便會
`entry.principal != principal` 失敗。控制代碼用來指稱狀態；它永遠不會授權呼叫者。 `ContextStore.read` MRTR 並非工作階段
如果工具需要更多非敏感輸入，請傳回一個

## ，讓客戶端以

重試原本的操作。 `InputRequiredResult`
此 `inputResponses`.
協定課程 [會練習這個流程。](../mcp-protocol-features/README.md) 如果使用
，請將受完整性保護的狀態綁定至主體、 `requestState`操作、參數及較短的到期時間；若操作要求，請在伺服器端強制單次使用。
此範例不需要
，因為它的 `requestState` 受眾選擇只會影響唯讀簡報。
練習

## 執行上下文測試，然後在伺服器的允許清單中加入第三份文件。

確認未知名稱、路徑遍歷字串、擁有者不符、已到期的控制代碼
及已關閉的控制代碼都會失敗。說明在
遠端部署中，身份驗證會在哪裏提供身分。
歷史回顧：Roots 以往的運作方式

```powershell
python -m pytest tests\test_advanced.py -q
```

## 在

> [!NOTE]
> 之前，伺服器可以發送未經請求的 `2026-07-28`請求 `roots/list` 以了解客戶端公開了哪些目錄。Roots 已在
> 中棄用，並可於 2027-07-28 或之後移除；該
> `2026-07-28` 日期並不代表承諾移除。仍需要 Roots 的伺服器若要維持
> 相容性，應在 MRTR
> 結果中要求 Roots，而非以伺服器主動發起的 `input_required` 請求提出。Roots 從來都不是存取控制邊界：
> 客戶端不會強制執行它，因此伺服器仍須為每條路徑進行授權。
> 請改為教授明確的引數、資源 URI 及伺服器簽發的控制代碼，
> 本課程正是如此。
> 檢查與回顧

## 持有控制代碼是否能證明呼叫者有權讀取文件？不能。

伺服器必須在每次讀取時檢查呼叫者及到期時間。此本機範例會將控制代碼
綁定至作業系統使用者；共用服務則需要經身份驗證的
主體及適當的共用儲存空間。
參考資料

## 已棄用功能及替代方案

- [無狀態生命週期](https://modelcontextprotocol.io/specification/2026-07-28/deprecated)
- [多輪往返請求](https://modelcontextprotocol.io/specification/2026-07-28/basic/lifecycle)
- [下一步](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/mrtr)

## 上一課

**多模態內容:** [下一課](../mcp-multi-modality/README.md) ·
**路由:** [路由](../mcp-routing/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件由 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻譯而成。雖然我們致力於確保準確性，但請注意，機器自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議進行專業人工翻譯。我們不對因使用本翻譯而產生的任何誤解或誤釋承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->