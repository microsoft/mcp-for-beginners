# 分頁及大型結果集

本課程以 [MCP 規格 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**程度:** 中級。 **預計時間:** 45–90 分鐘，不包括設定時間
及下載。使用 CPython `3.13.17` 及官方 `mcp` SDK `2.3.0`.

開始前，請完成 [實作指南](../README.md) 或
熟悉透過標準輸入/輸出
(`stdio`)。游標是伺服器提供的下一頁書籤；
不透明游標是指用戶端只會把它視為不可解讀的值。

學習如何傳回有上限的分頁、傳遞不透明游標、維持穩定排序，
以及拒絕無效游標。可執行的
[伺服器](../../../../04-PracticalImplementation/pagination/server.py) 及 [用戶端](../../../../04-PracticalImplementation/pagination/client.py) 使用官方 SDK。

## 為何要分頁？

傳回整個資料庫或目錄可能會耗盡記憶體、延遲首個
有用回應，並超出用戶端的內容或請求額度。每次擷取並
處理一頁有上限的資料。

MCP 支援對 `tools/list`, `resources/list`,
`prompts/list`進行游標分頁，亦支援 `resources/templates/list`。每頁包含項目，而
如有下一頁，則會包含 `nextCursor`。用戶端會在下一個請求中將該值原封不動地傳送為
`cursor` 。如果沒有該值或值為 null， `nextCursor` 便會結束遍歷。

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
及 Python 實作範例。
請留意 `"items": ["Item 001", ... "Item 012"]` 及
`"supported_versions"` 內含 `2026-07-28`。完整 JSON 會在
同一行列印。如要提早停止，請按 Ctrl+C。

如果 PowerShell 封鎖啟用環境，請改為直接使用直譯器：
`.\.venv\Scripts\python.exe -m pip install -r ..\samples\python\requirements-test.txt`,
然後 `.\.venv\Scripts\python.exe client.py` 及
`.\.venv\Scripts\python.exe -m pytest -q ..\samples\python\tests` 之後
安裝。如果匯入失敗，請檢查安裝指令是否已在
目前的環境中成功執行。

**Windows 疑難排解:** 即使使用
`PYTHONUNBUFFERED=1`，探索仍可能逾時。如果用戶端或測試在等待
`server/discover`時逾時，請檢查你的 Python 及 `mcp` 版本，並記錄錯誤，
不要假設已遍歷整個目錄。

此目錄為公開、不可變，而且刻意保持精簡：十二個資源
分成每頁四個提供。它並非資料庫效能或
授權的示範。兩個端點都是本機 stdio 程序，而非遠端服務。

## 了解實作方式

### 伺服器回呼

[server.py](../../../../04-PracticalImplementation/pagination/server.py) 使用低階 SDK 的 `on_list_resources` 回呼
，因為它需要明確控制分頁。回呼是 SDK 在收到請求時
呼叫的函式。此回呼會接收分頁
參數並傳回一個 `ListResourcesResult`。SDK 會補上伺服器的
詳細資料及快取提示：private 表示結果不供共用快取使用，
而存留時間為零則表示不應將結果重用為新結果。

伺服器只會識別它能為目錄
版本 `v1`發出的確切書籤。它不會把任意輸入轉換成未經檢查的清單位移。
空白、格式錯誤、超出範圍或過期的游標會傳回 `-32602`
(`Invalid Params`)，而不會靜默地重新開始第一頁。此
伺服器不會發出 `""`，因此在此，空游標只代表它沒有
發出。其他伺服器可能會將 `""` 發出為真正的游標；請參閱
[分辨空游標與未提供的游標](#tell-an-empty-cursor-from-an-omitted-one).
`resources/read` 只會解析同一目錄中存在的 URI；未知的
項目亦會傳回 `-32602`.

這些書籤的字串表示方式並非用戶端 API。用戶端不得解析、
遞增或自行建立書籤。

### 用戶端遍歷

[client.py](../../../../04-PracticalImplementation/pagination/client.py) 會選取目前的協定並傳送
`server/discover` 以查詢伺服器支援甚麼。選取版本時，SDK 亦會提供一個
預先填入的探索結果。單靠這個本機結果
並不能證明伺服器收到請求，因此用戶端會檢查並
使用實際回應。

接着會按以下步驟遍歷：

1. 不帶游標請求第一頁。
2. 處理傳回的項目並讀取其資源。
3. 原封不動地傳回 `next_cursor` 。
4. 只有在沒有下一個游標時才停止。檢查方式是 `cursor is None`，所以
   空字串游標會繼續遍歷。
5. 遇到重複游標時拒絕繼續，而不是無限循環。

位於 `iter_pages(client)` 的 [client.py](../../../../04-PracticalImplementation/pagination/client.py) 輔助函式會實作步驟 1、
3、4 及 5，並一次產生一頁。

這個精簡示範會累積十二個項目名稱，以便清楚顯示輸出。
處理大型資料集時，請在迴圈內處理或逐頁產生資料，而非
保留所有項目。亦請根據應用程式的額度，限制總頁數、經過時間及下游
資源讀取量。

## 分辨空游標與未提供的游標

不帶 `cursor` 的請求會要求第一頁。帶有
`cursor: ""` 的請求則會要求伺服器以空字串指定的頁面。
這是兩種不同的請求，應分別處理。

《 [分頁規格](https://modelcontextprotocol.io/specification/2026-07-28/server/utilities/pagination)
》指出：

- 用戶端 <strong>必須</strong> 將游標視為不透明的權杖。
- 空字串是有效游標，因此 <strong>不得</strong> 視為結果
  已結束。
- 用戶端 <strong>應</strong> 將缺少的 `nextCursor` 視為結果已結束。
- 無效游標 <strong>應</strong> 以錯誤碼 `-32602`.
- 傳回錯誤。 <strong>用戶端不得</strong> 假設頁面大小固定。

《 [快取規格](https://modelcontextprotocol.io/specification/2026-07-28/server/utilities/caching)
》另指出，伺服器 <strong>必須</strong> 對同一清單請求的所有回應分頁，套用相同的 `cacheScope` 。
。

練習：在 Python 中，將游標與 `None`. `if not cursor` 比較，並
`if cursor:` 都將 `""` 視為「沒有更多頁面」，因此遍歷會提早停止，
並靜默地漏掉清單其餘部分。在 TypeScript 中，請與
`undefined` 比較，而非檢查其真值。

《 [分頁測試](../../../../04-PracticalImplementation/samples/python/tests/test_pagination.py) 》會使用一個小型
測試伺服器，其第一個 `nextCursor` 為 `""`。測試會分別檢查每種情況
：

| 測試 | 請求 | 驗證內容 |
| --- | --- | --- |
| `test_omitted_cursor_requests_the_first_page` | 沒有游標 | 伺服器傳回第一頁，其 `nextCursor` 為 `""`，表示後面還有更多結果。 |
| `test_empty_cursor_requests_the_page_it_names` | `cursor: ""` | 伺服器傳回第二頁，而非第一頁。 |
| `test_traversal_continues_past_an_empty_cursor` | `iter_pages` | 遍歷會先不傳游標，再傳送 `""`，然後傳送 `page-3`，傳回全部五個項目，且每頁的 `ttlMs` 及 `cacheScope`. |
| `test_empty_cursor_is_never_served_the_cached_first_page` | 快取第一頁，然後 `cursor: ""` | SDK 用戶端只快取了不帶游標的頁面。該 `""` 請求仍有送到伺服器。 |

如要自行檢查測試，請將 `if cursor is None` 在 `iter_pages` 中的值改為
`if not cursor` 並執行測試。遍歷測試會失敗，因為只擷取了第一
頁。完成後請還原變更。

## 選擇游標策略

| 資料 | 合適的方法 | 重要限制 |
| --- | --- | --- |
| 不可變目錄 | 精確的版本化書籤 | 拒絕過期版本 |
| 會變動的資料表 | 穩定鍵值加上排序次鍵 | 定義新增/及刪除的處理方式 |
| 固定時間點的快照報告 | 快照 ID 及最後一個鍵值 | 讓保留的快照到期 |
| 私人查詢 | 受保護並與呼叫者綁定的狀態 | 每頁重新授權 |

當多列有相同排序值時，排序次鍵是另一個唯一值，
例如項目 ID，用來確保排序一致。

不透明不代表已加密或無法猜測。游標並非驗證
或讀取項目的權限。Base64 會將資料表示為文字，而且很容易
解碼；它並非加密。單靠 Base64 既不能確保完整性，亦不能保密。
如資料敏感，請將任何游標狀態與已驗證的呼叫者、查詢、排序方式、資料集版本及到期時間綁定。
拒絕遭竄改或已過期的狀態，並避免將機密資料放入游標。
。

對資料庫而言，請在資料來源套用排序、篩選及分頁上限。
載入所有資料列後再切片，並不能解決記憶體壓力。
不要假設目錄的迭代順序在不同分頁請求之間保持穩定。

## 驗證行為

《 [協定測試](../../../../04-PracticalImplementation/samples/python/tests/test_protocol.py) 》會使用實際的 SDK
用戶端及子程序，並驗證：

- 三頁資料均有上限、排序正確、內容完整，而且彼此不重疊。
- 最後一頁沒有延續游標。
- 重複請求第一頁時結果一致。
- 無效及過期游標會報錯，而非傳回看似成功的頁面。
- 可讀取已列出的資源；未知資源則會失敗。
- 目前的結果類型及快取欄位均存在。

《 [分頁測試](../../../../04-PracticalImplementation/samples/python/tests/test_pagination.py) 》會
按上述說明，分別檢查未提供游標及空字串游標，詳見
[分辨空游標與未提供的游標](#tell-an-empty-cursor-from-an-omitted-one).
在此目錄中，執行以下兩個檔案：

```powershell
python -m pytest -q -p no:cacheprovider `
  ..\samples\python\tests\test_protocol.py ..\samples\python\tests\test_pagination.py
```

使用 [Inspector CLI 設定](../README.md#inspector-cli-setup)後，執行：

```powershell
node $env:INSPECTOR_CLI python server.py `
  --method resources/list --protocol-era modern --connect-timeout 15000
node $env:INSPECTOR_CLI python server.py `
  --method resources/read --uri catalog://items/012 --protocol-era modern
```

Inspector 的 list 指令可自動跟隨游標，並顯示全部
十二個項目。請使用 SDK 測試檢視各個包含四個項目的分頁。

## 繼續學習

**思考:** 為甚麼用戶端必須將 `nextCursor` 原封不動地傳回？書籤的含義由伺服器
決定；自行建立或修改書籤可能會選取錯誤的頁面，
或導致無效游標錯誤。

你已遍歷三個有上限的分頁，並了解游標並非授權憑證。
返回 [實作指南](../README.md)，或
繼續學習 [最佳做法](../../08-BestPractices/README.md) 及
[個案研究](../../09-CaseStudy/README.md)。如要深入了解內容管理，
請參閱選修的 [內容工程](../../05-AdvancedTopics/mcp-contextengineering/README.md) 課程。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件由 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻譯而成。雖然我們致力於確保準確性，但請注意，機器自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議進行專業人工翻譯。我們不對因使用本翻譯而產生的任何誤解或誤釋承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->