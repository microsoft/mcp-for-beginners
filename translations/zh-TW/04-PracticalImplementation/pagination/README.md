# 分頁與大型結果集

本課程以 [MCP 規格 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**程度:** 中級。 **預估時間:** 45–90 分鐘，不含設定
與下載。請使用 CPython `3.13.17` 以及官方 `mcp` SDK `2.3.0`.

開始之前，請先完成 [實作指南](../README.md) 或
熟悉透過標準輸入/輸出執行 Python 用戶端與伺服器
(`stdio`)。游標是伺服器提供、用來標記下一頁的書籤；而
不透明游標是指用戶端將其視為未解讀值的游標。

學習如何傳回有界頁面、攜帶不透明游標、維持排序穩定，
並拒絕無效游標。可執行的
[伺服器](../../../../04-PracticalImplementation/pagination/server.py) 與 [用戶端](../../../../04-PracticalImplementation/pagination/client.py) 使用官方 SDK。

## 為什麼要分頁？

傳回整個資料庫或目錄可能耗盡記憶體、延遲第一個
有用的回應，並超出用戶端的內容或請求預算。請一次擷取並
處理一個有界頁面。

MCP 支援對 `tools/list`, `resources/list`,
`prompts/list`進行游標分頁，並支援 `resources/templates/list`。每個頁面都包含項目，且
若還有下一頁，則會包含 `nextCursor`。用戶端會在下一個請求中將該值原樣傳送為
`cursor` 。若沒有此值或值為 null，則會 `nextCursor` 結束遍歷。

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

## 執行完整範例

在此目錄中，使用 Python `3.13.17`:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r ..\samples\python\requirements-test.txt
python client.py
python -m pytest -q ..\samples\python\tests
```

用戶端會啟動自己的子程序，並以 JSON 列印全部十二個項目名稱。
測試套件涵蓋此目錄、空游標測試資料、快取實驗
以及 Python 實作範例。
請找出 `"items": ["Item 001", ... "Item 012"]` 與
`"supported_versions"` 包含 `2026-07-28`的內容。完整 JSON 會列印在
同一行。若要提早停止，請按 Ctrl+C。

若 PowerShell 阻止啟用，請改為直接使用直譯器：
`.\.venv\Scripts\python.exe -m pip install -r ..\samples\python\requirements-test.txt`,
接著 `.\.venv\Scripts\python.exe client.py` 然後
`.\.venv\Scripts\python.exe -m pytest -q ..\samples\python\tests` 之後
安裝。如果匯入失敗，請確認安裝命令已在目前的環境中
成功執行。

**Windows 疑難排解:** 即使使用
`PYTHONUNBUFFERED=1`，探索作業仍可能逾時。如果用戶端或測試在等待
`server/discover`時逾時，請檢查 Python 與 `mcp` 的版本，並記錄錯誤，
不要直接假設已遍歷整個目錄。

此目錄公開、不可變且刻意保持精簡：十二個資源
分成每頁四個提供。它並未展示資料庫效能或
授權機制。兩個端點都是本機 stdio 程序，而非遠端服務。

## 了解實作方式

### 伺服器回呼

[server.py](../../../../04-PracticalImplementation/pagination/server.py) 使用低階 SDK 的 `on_list_resources` 回呼
，因為它需要明確控制分頁。回呼是 SDK 在收到請求時
呼叫的函式。此回呼會接收分頁
參數並傳回一個 `ListResourcesResult`。SDK 會加入伺服器的
詳細資訊與快取提示：private 表示此結果不供共用快取使用，
而零存留時間表示不應將其作為新結果重複使用。

伺服器只識別它能針對目錄
版本 `v1`簽發的精確書籤。它絕不會將任意輸入轉換成未經檢查的清單位移量。
空白、格式錯誤、超出範圍或過期的游標會傳回 `-32602`
(`Invalid Params`)，而不會悄悄重新從第一頁開始。此
伺服器不會簽發 `""`，因此在此，空游標只是它未曾
簽發的游標。其他伺服器可能會將 `""` 簽發為有效游標；請參閱
[區分空游標與省略游標](#tell-an-empty-cursor-from-an-omitted-one).
`resources/read` 只會解析同一目錄中存在的 URI；未知的
項目也會傳回 `-32602`.

這些書籤的字串表示形式並非用戶端 API。用戶端
不得剖析、遞增或自行產生書籤。

### 用戶端遍歷

[client.py](../../../../04-PracticalImplementation/pagination/client.py) 會選取目前的通訊協定，並傳送
`server/discover` 以詢問伺服器支援哪些項目。選取版本時，SDK 也會保存一份
預先填入的探索結果。單靠這份本機結果
無法證明伺服器收到請求，因此用戶端會檢查並
使用實際的回應。

接著，遍歷流程會：

1. 不帶游標請求第一頁。
2. 處理傳回的項目並讀取其資源。
3. 將 `next_cursor` 原樣傳回。
4. 只有在沒有下一個游標時才停止。判斷方式是 `cursor is None`，因此
   空字串游標會繼續遍歷。
5. 遇到重複游標時會拒絕繼續，而非無限循環。

位於 `iter_pages(client)` 中的 [client.py](../../../../04-PracticalImplementation/pagination/client.py) 輔助函式實作步驟 1、
3、4 和 5，並一次產生一個頁面。

這個小型示範會累積十二個項目名稱，以便清楚輸出。
對於大型資料集，請在迴圈中處理或產生每個頁面，而不是
保留所有項目。也請依照應用程式的預算，限制總頁數、經過時間，以及下游
資源讀取次數。

## 區分空游標與省略游標

不帶 `cursor` 的請求會要求第一頁。帶有
`cursor: ""` 的請求則會要求伺服器以空字串指定的頁面。
這是不同的請求，應以不同方式處理。

《 [分頁規格](https://modelcontextprotocol.io/specification/2026-07-28/server/utilities/pagination)
》指出：

- 用戶端 <strong>必須</strong> 將游標視為不透明權杖。
- 空字串是有效游標，因此 <strong>不得</strong> 將其視為結果
  已結束。
- 用戶端 <strong>應</strong> 將缺少 `nextCursor` 視為結果已結束。
- 無效游標 <strong>應</strong> 以錯誤碼 `-32602`.
- 做為回應 <strong>用戶端不得</strong> 假設頁面大小固定。

《 [快取規格](https://modelcontextprotocol.io/specification/2026-07-28/server/utilities/caching)
》補充指出，伺服器 <strong>必須</strong> 對同一清單請求的所有回應頁面套用相同的 `cacheScope` 。
值。

練習：在 Python 中，將游標與 `None`. `if not cursor` 及
`if cursor:` 進行比較，兩者都會將 `""` 視為「沒有更多頁面」，因此遍歷會提早停止，
並悄悄漏掉清單其餘部分。在 TypeScript 中，請與
`undefined` 比較，而不要測試其真值。

《 [分頁測試](../../../../04-PracticalImplementation/samples/python/tests/test_pagination.py) 》會使用一個小型
測試伺服器，其第一個 `nextCursor` 值為 `""`。測試會
分別檢查各個案例：

| 測試 | 請求 | 驗證內容 |
| --- | --- | --- |
| `test_omitted_cursor_requests_the_first_page` | 未提供游標 | 伺服器會傳回第一頁，其 `nextCursor` 值為 `""`，表示後面還有更多結果。 |
| `test_empty_cursor_requests_the_page_it_names` | `cursor: ""` | 伺服器會傳回第二頁，而非第一頁。 |
| `test_traversal_continues_past_an_empty_cursor` | `iter_pages` | 遍歷流程先不傳游標，接著傳送 `""`，再傳送 `page-3`，傳回全部五個項目，且每一頁都有相同的 `ttlMs` 以及 `cacheScope`. |
| `test_empty_cursor_is_never_served_the_cached_first_page` | 先快取第一頁，再 `cursor: ""` | SDK 用戶端只快取了不帶游標的頁面。該 `""` 請求仍會送達伺服器。 |

若要自行檢查測試，請將 `if cursor is None` 在 `iter_pages` 中的值改為
`if not cursor` 並執行測試。遍歷測試會失敗，因為只擷取了第一
頁。完成後請還原變更。

## 選擇游標策略

| 資料類型 | 適用方法 | 重要限制 |
| --- | --- | --- |
| 不可變目錄 | 精確的版本化書籤 | 拒絕過期版本 |
| 會變動的資料表 | 穩定鍵加上決勝欄位 | 定義新增與/刪除時的行為 |
| 固定於某一時間點的快照報表 | 快照 ID 與最後一個鍵 | 讓保留的快照過期 |
| 私密查詢 | 受保護且與呼叫者綁定的狀態 | 每一頁都重新授權 |

若多筆資料列的排序值相同，決勝欄位是額外的唯一值，
例如項目 ID，可確保它們的順序一致。

不透明不代表已加密或無法猜出。游標不是驗證資訊，
也不是讀取項目的權限。Base64 會將資料表示成文字，而且很容易
解碼；它並非加密。單靠 Base64 既無法確保完整性，也無法提供
機密性。若資料敏感，請將任何游標狀態綁定至已驗證的呼叫者、
查詢、排序順序、資料集版本與到期時間。拒絕遭竄改或
過期的狀態，並避免在游標中放入機密資訊。

對於資料庫，請在資料來源套用排序、篩選與頁面限制。
先載入所有資料列再切片，無法解決記憶體壓力。
不要假設目錄的迭代順序在不同頁面請求之間保持穩定。

## 驗證行為

《 [通訊協定測試](../../../../04-PracticalImplementation/samples/python/tests/test_protocol.py) 》使用實際的 SDK
用戶端與子程序。它們會驗證：

- 三個頁面都有界、排序正確、內容完整且彼此不重疊。
- 最後一頁沒有後續游標。
- 重複請求第一頁會得到相同結果。
- 無效與過期的游標會失敗，而非傳回看似成功的頁面。
- 列出的資源都可讀取；未知資源則會失敗。
- 目前的結果類型與快取欄位都存在。

《 [分頁測試](../../../../04-PracticalImplementation/samples/python/tests/test_pagination.py) 》會
分別檢查省略游標與空字串游標，如
[區分空游標與省略游標](#tell-an-empty-cursor-from-an-omitted-one).
所述。在此目錄中，請執行這兩個檔案：

```powershell
python -m pytest -q -p no:cacheprovider `
  ..\samples\python\tests\test_protocol.py ..\samples\python\tests\test_pagination.py
```

使用 [Inspector CLI 設定](../README.md#inspector-cli-setup)後，請執行：

```powershell
node $env:INSPECTOR_CLI python server.py `
  --method resources/list --protocol-era modern --connect-timeout 15000
node $env:INSPECTOR_CLI python server.py `
  --method resources/read --uri catalog://items/012 --protocol-era modern
```

Inspector 的 list 命令可自動跟隨游標，並顯示全部
十二個項目。請使用 SDK 測試檢視個別的四項頁面。

## 繼續學習

**思考:** 為什麼用戶端必須將 `nextCursor` 原樣傳回？書籤的含義由伺服器
決定；自行建構或修改書籤可能會選到
錯誤頁面，或導致無效游標錯誤。

你已遍歷三個有界頁面，並了解游標不是
授權憑證。請返回 [實作指南](../README.md)，或
繼續閱讀 [最佳實務](../../08-BestPractices/README.md) 與
[案例研究](../../09-CaseStudy/README.md)。若要深入了解內容管理，
請參閱選修的 [內容工程](../../05-AdvancedTopics/mcp-contextengineering/README.md) 課程。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
此文件已使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們努力追求準確性，但請注意自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應視為權威來源。對於關鍵資訊，建議採用專業人工翻譯。我們不對因使用此翻譯所產生的任何誤解或誤譯承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->