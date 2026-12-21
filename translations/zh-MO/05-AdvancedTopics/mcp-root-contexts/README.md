# 明確傳遞上下文與伺服器產生的控制代碼

本課程以 [MCP 規格 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
範例使用 Python **3.13.17** 及官方 `mcp` SDK **2.3.0**.

**階段 5 · 進階 · 預計需時 60–120 分鐘**, 不包括設定、下載及
雲端資源配置。請先完成 [模組 09](../../09-CaseStudy/README.md)
並準備好 [本機測試環境](../README.md#run-and-validate).
控制代碼是不透明的識別碼，用來指稱伺服器所持有的狀態。OS 是指
作業系統。

## 學習目標

- 透過工具引數及資源 URI 明確傳遞上下文。
- 區分上下文選取與存取資料的權限。
- 建立、使用、過期及撤銷不透明的上下文控制代碼。
- 設計不使用協定工作階段的跨呼叫狀態。

## 為何這取代了 Roots

應用程式通常需要多次呼叫都指向同一份文件。這
不代表用戶端必須公告檔案系統根目錄，或伺服器必須記住
已初始化的連線。請從以下三種現行模式中選擇一種：

| 要求 | 模式 |
| --- | --- |
| 少量上下文 | 以引數傳遞允許清單中的文件名稱 |
| 可定址的內容 | 讀取 `lesson://documents/weather` |
| 跨呼叫狀態 | 以引數傳遞伺服器產生的不透明控制代碼 |

URI 和控制代碼都不是授權決定。提供檔案系統
路徑並不代表獲准讀取該路徑。

## 執行範例

在 `05-AdvancedTopics`中，安裝 [已鎖定版本的依賴項](../../../../05-AdvancedTopics/requirements.txt)
至虛擬環境，然後執行：

```powershell
python samples\advanced_client.py
```

此 [伺服器](../../../../05-AdvancedTopics/samples/advanced_server.py) 使用小型的公開文件
允許清單，而非接受任意檔案系統路徑。
[用戶端](../../../../05-AdvancedTopics/samples/advanced_client.py) 開啟 `weather`，將傳回的
控制代碼傳給 `read_context`，並在 `finally` 區塊中關閉。它使用
`Client(..., mode="2026-07-28")`；沒有初始化交握。

此 `ContextStore` 會將每個控制代碼綁定至本機 OS 主體，使其在 60 秒後過期，
並在每次讀取時重新檢查文件允許清單。撤銷操作會
移除控制代碼。未知、已過期、所有者不符及已撤銷的控制代碼都會產生
相同錯誤，避免呼叫者辨識出其他用戶的控制代碼。

這是一個 **僅限 stdio 的上下文範例**. 其 OS 用戶綁定方式適用於
在本機啟動的子程序，不適用於共用的遠端 HTTP 伺服器。已部署的
版本必須從經驗證的驗證中介軟件取得主體，
而非從工具引數、用戶端中繼資料或任意要求標頭取得。
如果多個複本需要共用控制代碼，請將控制代碼存放在經授權的共用後端。
即使控制代碼在密碼學上難以預測，仍須保留過期時間及
每項操作的授權檢查。

## 證明呼叫者 A 的控制代碼會被拒絕予呼叫者 B

`test_caller_a_handle_is_denied_to_caller_b_over_mcp` 在
[`tests/test_advanced.py`](../../../../05-AdvancedTopics/tests/test_advanced.py) 中會讓兩個同一程序內的
用戶端連接至同一個共用的 `ContextStore`，並使用主體 `alice` 及 `bob`,
，並協商 `2026-07-28`。Alice 開啟上下文並取得控制代碼。Bob
重播該控制代碼，收到的錯誤與 `Context unavailable` 偽造的控制代碼
相同，因此錯誤不會洩露該控制代碼是否存在。Bob 的
`close_context` 也會失敗，而 Alice 之後仍可讀取。移除
`entry.principal != principal` 中的 `ContextStore.read` 檢查，這項測試就會
失敗。控制代碼用來指稱狀態；它永遠不會授權呼叫者。

## MRTR 並非工作階段

當工具需要更多非敏感輸入時，傳回一個 `InputRequiredResult`
並讓用戶端使用 `inputResponses`.
。這個 [協定課程](../mcp-protocol-features/README.md) 會練習這個流程。
如果使用 `requestState`，請將受完整性保護的狀態綁定至主體、
操作、參數及較短的過期時間；若操作要求單次使用，請在伺服器端強制執行。
這個範例不需要 `requestState` ，因為它的
對象選擇只會影響唯讀簡報。

## 練習

執行上下文測試，然後在伺服器的允許清單中加入第三份文件。
確認未知名稱、路徑遍歷字串、所有者不符、已過期的控制代碼
及已關閉的控制代碼都會失敗。說明遠端部署中由何處提供驗證身分。
遠端部署。

```powershell
python -m pytest tests\test_advanced.py -q
```

## 歷史：Roots 過去的運作方式

> [!NOTE]
> 在 `2026-07-28`之前，伺服器可以主動傳送一個未經請求的 `roots/list` 要求
> 以了解用戶端公開了哪些目錄。Roots 已在
> `2026-07-28` 中標示為已棄用，並可能於 2027-07-28 或之後移除；該
> 日期並不代表承諾會移除。仍需 Roots 的伺服器為了
> 相容性，會在 MRTR `input_required` 結果中要求 Roots，而非透過
> 伺服器發起的要求。Roots 從來不是存取控制邊界：
> 用戶端不會強制執行 Roots，因此伺服器仍須為每條路徑授權。
> 本課程改為教授明確傳遞引數、資源 URI 及伺服器產生的控制代碼，
> 正如本課程所示。

## 檢查與回顧

持有控制代碼就能證明呼叫者可以讀取文件嗎？不能。
伺服器必須在每次讀取時檢查呼叫者及過期時間。本機範例會將
控制代碼綁定至作業系統用戶；共用服務則需要經驗證的主體及合適的共用儲存空間。
。

## 參考資料

- [已棄用功能及替代方案](https://modelcontextprotocol.io/specification/2026-07-28/deprecated)
- [無狀態生命週期](https://modelcontextprotocol.io/specification/2026-07-28/basic/lifecycle)
- [多輪往返要求](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/mrtr)

## 接下來

**上一頁:** [多模態內容](../mcp-multi-modality/README.md) ·
**下一頁:** [路由](../mcp-routing/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們力求準確，但請注意，自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議尋求專業人工翻譯。我們不對因使用本翻譯而引起的任何誤解或曲解承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->