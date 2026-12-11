# 分頁與大型結果集

本課程以 [MCP 規範 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**程度:** 中級。 **預估時間:** 45–90 分鐘，不含設定
和下載。使用 CPython `3.13.17` 以及官方 `mcp` SDK `2.3.0`.

開始之前，請先完成 [實作入門](../README.md) 或已
熟悉透過標準輸入/輸出執行 Python 用戶端和伺服器
(`stdio`)。游標是伺服器提供的書籤，指向下一頁；不透明游標是指用戶端將其視為未解讀的值。
學會傳回有界限的頁面、傳遞不透明游標、維持穩定排序，並拒絕無效游標。可執行的

伺服器
和
[用戶端](../../../../04-PracticalImplementation/pagination/server.py) 使用官方 SDK。 [為什麼要分頁？](../../../../04-PracticalImplementation/pagination/client.py) 傳回整個資料庫或目錄可能會耗盡記憶體、延遲第一個有用的回應，並超出用戶端的內容或請求預算。每次擷取並處理一個有界限的頁面。

## MCP 支援以下項目的游標分頁：

以及
。頁面包含項目，並且在還有下一頁時，會附上
。用戶端會在下一個請求中將該值原樣傳送為

。缺少或為 null 的 `tools/list`, `resources/list`,
`prompts/list`會結束遍歷。 `resources/templates/list`執行完整範例
在此目錄中，使用 Python `nextCursor`用戶端會啟動自己的子程序，並以 JSON 列印全部十二個項目名稱。
`cursor` 測試套件涵蓋此目錄、空字串游標測試資料、快取實驗，以及 Python 實作範例。 `nextCursor` 請找出

```mermaid
sequenceDiagram
    participant Client
    participant Server
    Client->>Server: resources/list, no cursor
    Server-->>Client: Items 001-004, nextCursor
    Client->>Server: resources/list, cursor from previous page
    Server-->>Client: Items 005-008, nextCursor
    Client->>Server: resources/list, cursor from previous page
    Server-->>Client: Items 009-012, no nextCursor
```

## 和

其中包含 `3.13.17`:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r ..\samples\python\requirements-test.txt
python client.py
python -m pytest -q ..\samples\python\tests
```

。完整 JSON 會列印在同一行。若要提早停止，請按 Ctrl+C。
如果 PowerShell 封鎖了環境啟用，請改用直譯器直接執行：
接著
並在安裝完成後 `"items": ["Item 001", ... "Item 012"]` 。如果匯入失敗，請確認安裝指令已在作用中的環境中成功執行。
`"supported_versions"` Windows 疑難排解 `2026-07-28`即使有
，探索仍可能逾時。如果用戶端或測試在等待

時逾時，請檢查 Python 和
`.\.venv\Scripts\python.exe -m pip install -r ..\samples\python\requirements-test.txt`,
的版本，記錄錯誤，且不要假設已遍歷整個目錄。 `.\.venv\Scripts\python.exe client.py` 此目錄公開、不可變，而且刻意保持精簡：共有十二個資源，以每頁四個的方式提供。這不代表資料庫效能或授權機制。兩個端點都是本機 stdio 程序，而非遠端服務。
`.\.venv\Scripts\python.exe -m pytest -q ..\samples\python\tests` 了解實作方式
伺服器回呼
server.py

**使用低階 SDK 的:** 回呼
`PYTHONUNBUFFERED=1`，因為它需要明確控制分頁。回呼是 SDK 在收到請求時呼叫的函式。此回呼會收到分頁參數並傳回
`server/discover`。SDK 會加入伺服器的 `mcp` 詳細資訊和快取提示：private 表示結果不供共用快取使用，而零存留時間表示不應將其重新用作新結果。
伺服器只辨識它能為目錄版本發出的完全相同書籤

。它絕不會將任意輸入轉換成未經檢查的清單位移值。
空白、格式錯誤、超出範圍或過期的游標會傳回
，而不會悄悄重新從第一頁開始。此

## 伺服器不會發出

### ，因此在此，空游標只是指伺服器未曾發出的游標。其他伺服器可能會發出

[作為有效游標；請參閱](../../../../04-PracticalImplementation/pagination/server.py) 區分空游標與未提供游標 `on_list_resources` 只會解析同一目錄中存在的 URI；未知的
項目也會傳回
。
這些書籤的字串表示形式並非用戶端 API。用戶端不得剖析、遞增或自行產生書籤。 `ListResourcesResult`用戶端遍歷
client.py
會選取目前的通訊協定，並傳送

以詢問伺服器支援哪些功能。選定版本時，SDK 也會提供預先填入的探索結果。僅有該本機結果並不能證明伺服器收到請求，因此用戶端會檢查並使用實際回應。
接著，遍歷流程會： `v1`不帶游標要求第一頁。
處理傳回的項目並讀取其資源。 `-32602`
(`Invalid Params`)將
原樣傳回。 `""`只有在不存在下一個游標時才停止。檢查方式是
，因此空字串游標會繼續遍歷。 `""` 拒絕重複的游標，以免無限迴圈。
[位於](#tell-an-empty-cursor-from-an-omitted-one).
`resources/read` 中的
輔助函式會實作步驟 1、3、4 和 5，並一次產生一個頁面。 `-32602`.

為了讓輸出易於閱讀，這個小型示範會累積十二個項目名稱。對於大型資料集，請在迴圈中處理或產生每個頁面，而不要保留所有項目。此外，請依照應用程式的預算限制總頁數、經過時間和下游資源讀取量。
區分空游標與未提供游標

### 不帶

[的請求會要求第一頁。帶有](../../../../04-PracticalImplementation/pagination/client.py) 的請求則會要求伺服器指定為空字串的頁面。這是不同的請求，應以不同方式處理。
`server/discover` 分頁規範
指出：
用戶端
必須

將游標視為不透明權杖。

1. 空字串是有效游標，因此
2. 不得
3. 將它視為結果結尾。 `next_cursor` 用戶端
4. 應 `cursor is None`將缺少的
   視為結果結尾。
5. 無效游標

應 `iter_pages(client)` 以代碼 [回報錯誤。](../../../../04-PracticalImplementation/pagination/client.py) 用戶端
不得

假設頁面大小固定。
快取規範
另規定，伺服器
必須

## 對同一清單請求的所有回應頁面，套用相同的

。 `cursor` 練習：在 Python 中，將游標與
`cursor: ""` 比較；
和

都會將 [視為「沒有更多頁面」，因此遍歷會提早停止，並悄悄遺漏清單其餘內容。在 TypeScript 中，請使用](https://modelcontextprotocol.io/specification/2026-07-28/server/utilities/pagination)
而非檢查真值。

- 分頁測試 <strong>會使用小型</strong> 測試伺服器，其第一個
- 為 **。這些測試會分別檢查每種情況：** 測試
  請求
- 驗證內容 <strong>未提供游標</strong> 伺服器會傳回第一頁，而其 `nextCursor` 為
- ，表示後面還有更多結果。 <strong>空字串游標</strong> 伺服器會傳回第二頁，而非第一頁。 `-32602`.
- 重複的游標 **遍歷會先不帶游標傳送請求，接著傳送** ，然後傳送

，傳回全部五個項目，而且每一頁都有相同的 [和](https://modelcontextprotocol.io/specification/2026-07-28/server/utilities/caching)
快取的第一頁，接著傳送 **SDK 用戶端只快取了不帶游標的頁面。** 請求仍會送達伺服器。 `cacheScope` 若要自行檢查測試，請將
在

中的值改為 `None`. `if not cursor` 並執行測試。遍歷測試會失敗，因為只擷取了第一頁。之後請還原變更。
`if cursor:` 選擇游標策略 `""` 資料
適用做法
`undefined` 重要限制

不可變目錄 [精確且有版本的書籤](../../../../04-PracticalImplementation/samples/python/tests/test_pagination.py) 拒絕過期版本
會變動的資料表 `nextCursor` 穩定鍵加上決勝欄位 `""`定義新增
與刪除行為

| 固定於特定時間點的快照報表 | 快照 ID 與最後一個鍵 | 讓保留的快照過期 |
| --- | --- | --- |
| `test_omitted_cursor_requests_the_first_page` | 私人查詢 | 受保護並與呼叫者綁定的狀態 `nextCursor` 每一頁都重新授權 `""`如果多筆資料列有相同的排序值，決勝欄位就是額外的唯一值， |
| `test_empty_cursor_requests_the_page_it_names` | `cursor: ""` | 例如項目 ID，可確保它們的順序一致。 |
| `test_traversal_continues_past_an_empty_cursor` | `iter_pages` | 不透明不代表已加密或難以猜測。游標不是驗證身分的憑證，也不代表有權讀取項目。Base64 會將資料表示為文字，而且很容易解碼；它不是加密。單靠 Base64 無法提供完整性或機密性。若資料敏感，請將任何游標狀態綁定至已驗證的呼叫者、查詢、排序順序、資料集版本和到期時間。拒絕遭竄改或過期的狀態，並避免將機密放入游標。 `""`對於資料庫，請在資料來源套用排序、篩選和頁面限制。 `page-3`載入所有資料列後再切片，無法解決記憶體壓力。 `ttlMs` 不要假設目錄的迭代順序在不同頁面請求之間保持穩定。 `cacheScope`. |
| `test_empty_cursor_is_never_served_the_cached_first_page` | 驗證行為 `cursor: ""` | 通訊協定測試 `""` 會使用實際的 SDK 用戶端和子程序。它們會驗證： |

三個頁面都有界限、排序正確、內容完整且彼此不重疊。 `if cursor is None` 最後一頁沒有後續游標。 `iter_pages` 重複要求第一頁時，結果一致。
`if not cursor` 無效和過期的游標會失敗，而非傳回看似成功的頁面。
可以讀取已列出的資源；未知資源會失敗。

## 目前的結果類型和快取欄位皆存在。

| 分頁測試 | 會分別檢查未提供游標與空字串游標，如 | 區分空游標與未提供游標 |
| --- | --- | --- |
| 所述。 | 在此目錄中，執行這兩個檔案： | 設定好 |
| Inspector CLI | 之後，執行： | Inspector 的 list 指令可以自動使用游標繼續擷取，並顯示全部十二個項目。請使用 SDK 測試檢視各個包含四個項目的頁面。/繼續學習 |
| 思考 | 為什麼用戶端必須將 | 原樣傳回？伺服器 |
| 決定書籤代表的意義；自行建立或變更書籤可能會選到錯誤的頁面，或產生無效游標錯誤。 | 你已逐頁走訪三個有界限的頁面，也了解游標不是授權憑證。請返回 | 實作入門 |

，或
繼續閱讀

最佳實務
和
案例研究
。若要深入了解內容管理，
請參閱選修的
內容工程

課程。
附註
分頁與大型結果集

## MCP 規範 2026-07-28

中級。 [45–90 分鐘，不含設定](../../../../04-PracticalImplementation/samples/python/tests/test_protocol.py) 和下載。使用 CPython
以及官方

- SDK
- 開始之前，請先完成
- 實作入門
- 或已
- 熟悉透過標準輸入
- 輸出執行 Python 用戶端和伺服器

。游標是伺服器提供的書籤，指向下一頁；不透明游標是指用戶端將其視為未解讀的值。 [學會傳回有界限的頁面、傳遞不透明游標、維持穩定排序，並拒絕無效游標。可執行的](../../../../04-PracticalImplementation/samples/python/tests/test_pagination.py) 伺服器
和
[用戶端](#tell-an-empty-cursor-from-an-omitted-one).
使用官方 SDK。

```powershell
python -m pytest -q -p no:cacheprovider `
  ..\samples\python\tests\test_protocol.py ..\samples\python\tests\test_pagination.py
```

為什麼要分頁？ [傳回整個資料庫或目錄可能會耗盡記憶體、延遲第一個有用的回應，並超出用戶端的內容或請求預算。每次擷取並處理一個有界限的頁面。](../README.md#inspector-cli-setup)MCP 支援以下項目的游標分頁：

```powershell
node $env:INSPECTOR_CLI python server.py `
  --method resources/list --protocol-era modern --connect-timeout 15000
node $env:INSPECTOR_CLI python server.py `
  --method resources/read --uri catalog://items/012 --protocol-era modern
```

以及
。頁面包含項目，並且在還有下一頁時，會附上

## 。用戶端會在下一個請求中將該值原樣傳送為

**。缺少或為 null 的:** 會結束遍歷。 `nextCursor` 執行完整範例
在此目錄中，使用 Python
用戶端會啟動自己的子程序，並以 JSON 列印全部十二個項目名稱。

測試套件涵蓋此目錄、空字串游標測試資料、快取實驗，以及 Python 實作範例。
請找出 [和](../README.md)其中包含
。完整 JSON 會列印在同一行。若要提早停止，請按 Ctrl+C。 [如果 PowerShell 封鎖了環境啟用，請改用直譯器直接執行：](../../08-BestPractices/README.md) 接著
[並在安裝完成後](../../09-CaseStudy/README.md)。如果匯入失敗，請確認安裝指令已在作用中的環境中成功執行。
Windows 疑難排解 [即使有](../../05-AdvancedTopics/mcp-contextengineering/README.md) ，探索仍可能逾時。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
此文件已使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們努力追求準確性，但請注意自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應視為權威來源。對於關鍵資訊，建議採用專業人工翻譯。我們不對因使用此翻譯所產生的任何誤解或誤譯承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->