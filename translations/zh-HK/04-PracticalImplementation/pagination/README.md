# 分頁與大型結果集

本課程以 [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**程度:** 中級。 **預計時間:** 45–90 分鐘（不包括設定）
及下載。使用 CPython `3.13.17` 及官方 `mcp` SDK `2.3.0`.

開始之前，請完成 [實作](../README.md) 或
熟悉透過標準輸入/輸出
(`stdio`)。游標是伺服器提供的書籤，用來指向下一頁；而
不透明游標是指客戶端將其視為未經解讀的值。

學習如何傳回有限大小的頁面、傳遞不透明游標、維持穩定排序，
並拒絕無效游標。可執行的
[伺服器](../../../../04-PracticalImplementation/pagination/server.py) 和 [客戶端](../../../../04-PracticalImplementation/pagination/client.py) 使用官方 SDK。

## 為甚麼要分頁？

傳回整個資料庫或目錄可能會耗盡記憶體、延遲首個
有用回應的到達時間，並超出客戶端的上下文或請求額度。每次擷取並
處理一個有限大小的頁面。

MCP 支援在 `tools/list`, `resources/list`,
`prompts/list`上使用游標分頁，以及在 `resources/templates/list`上使用游標分頁。每個頁面包含項目，而且
如果還有下一頁，便會包含 `nextCursor`。客戶端會在下一個請求中，將該值原封不動地作為
`cursor` 傳送。沒有提供或值為 null 的 `nextCursor` 會結束遍歷。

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

客戶端會啟動自己的子程序，並以 JSON 格式列印全部十二個項目名稱。
測試套件涵蓋此目錄、空游標測試資料、快取實驗
以及 Python 實作範例。
請留意 `"items": ["Item 001", ... "Item 012"]` 和
`"supported_versions"` 包含 `2026-07-28`。完整 JSON 會在
同一行列印。如要提早停止，請按 Ctrl+C。

如果 PowerShell 阻止啟用，請改為直接使用直譯器：
`.\.venv\Scripts\python.exe -m pip install -r ..\samples\python\requirements-test.txt`,
然後 `.\.venv\Scripts\python.exe client.py` 以及
`.\.venv\Scripts\python.exe -m pytest -q ..\samples\python\tests` 之後
安裝。如果匯入失敗，請檢查安裝指令是否已在目前的環境中成功執行。
在目前啟用的環境中。

**Windows 疑難排解:** 即使使用了
`PYTHONUNBUFFERED=1`，探索程序仍可能逾時。如果客戶端或測試在等待
`server/discover`時逾時，請檢查你的 Python 和 `mcp` 版本，並記錄錯誤，
不要假設目錄已完成遍歷。

此目錄是公開、不可變，而且刻意保持精簡：十二個資源
分成每頁四個項目提供。它不代表資料庫效能或
授權機制。兩個端點都是本機 stdio 程序，並非遠端服務。

## 了解實作方式

### 伺服器回呼

[server.py](../../../../04-PracticalImplementation/pagination/server.py) 使用低階 SDK 的 `on_list_resources` 回呼
，因為它需要明確控制分頁。回呼是 SDK 在收到請求時
呼叫的函式。此回呼會接收分頁
參數並傳回一個 `ListResourcesResult`。SDK 會加入伺服器的
詳細資料和快取提示：private 表示結果不適用於共用快取，
而零有效期表示不應將結果重用為新結果。

伺服器只會識別它能為目錄版本
發出的確切書籤 `v1`。它不會將任意輸入轉換成未經檢查的清單位移值。
空白、格式錯誤、超出範圍或已過期的游標會傳回 `-32602`
(`Invalid Params`)，而不是悄悄重新開始第一頁。此
伺服器不會發出 `""`，所以在此，空游標只代表伺服器沒有
發出該游標。其他伺服器可能會將 `""` 作為有效游標發出；請參閱
[分辨空游標與未提供游標](#tell-an-empty-cursor-from-an-omitted-one).
`resources/read` 只會解析同一目錄中存在的 URI；未知的
項目亦會傳回 `-32602`.

這些書籤的字串表示形式並非客戶端 API。客戶端
不得解析、遞增或自行建立書籤。

### 客戶端遍歷

[client.py](../../../../04-PracticalImplementation/pagination/client.py) 會選取目前的協定，並傳送
`server/discover` 以查詢伺服器支援甚麼。選取版本時，SDK 亦會提供一個
預先填入的探索結果。僅有這個本機結果，
並不能證明伺服器已收到請求，因此客戶端會檢查並
使用實際回應。

接著，遍歷程序會：

1. 不帶游標請求第一頁。
2. 處理傳回的項目並讀取其資源。
3. 將 `next_cursor` 原封不動地傳回。
4. 只有在不存在下一個游標時才停止。檢查方式是 `cursor is None`，因此
   空字串游標會繼續遍歷。
5. 拒絕重複的游標，以免無限循環。

位於 `iter_pages(client)` 中的 [client.py](../../../../04-PracticalImplementation/pagination/client.py) 會實作步驟 1、
3、4 和 5，並逐頁產生結果。

這個小型示範會累積十二個項目名稱，以便清晰輸出。
對於大型資料集，請在迴圈內處理或逐頁產生結果，避免
保留所有項目。另外，請根據應用程式的額度，限制總頁數、經過時間，以及下游
資源讀取的次數。

## 分辨空游標與未提供游標

不帶 `cursor` 的請求會要求第一頁。帶有
`cursor: ""` 的請求則會要求伺服器以空字串指定的頁面。
這是不同的請求，因此應以不同方式處理。

《 [分頁規範](https://modelcontextprotocol.io/specification/2026-07-28/server/utilities/pagination)
》指出：

- 客戶端 <strong>必須</strong> 將游標視為不透明的代碼。
- 空字串是有效游標，因此 <strong>不得</strong> 視為
  結果已結束。
- 客戶端 <strong>應</strong> 將缺少 `nextCursor` 視為結果已結束。
- 無效游標 <strong>應</strong> 以錯誤代碼 `-32602`.
- 客戶端 <strong>不得</strong> 假設頁面大小固定。

《 [快取規範](https://modelcontextprotocol.io/specification/2026-07-28/server/utilities/caching)
》另指出，伺服器 <strong>必須</strong> 對同一清單請求的所有回應頁面套用相同的 `cacheScope` 。
。

練習：在 Python 中，將游標與 `None`. `if not cursor` 比較，並且
`if cursor:` 兩者都會將 `""` 視為「沒有更多頁面」，因此遍歷會提早停止，
並悄悄漏掉清單的其餘部分。在 TypeScript 中，請與
`undefined` 比較，而不要檢查其真值。

《 [分頁測試](../../../../04-PracticalImplementation/samples/python/tests/test_pagination.py) 》使用一個小型
測試伺服器，其第一個 `nextCursor` 為 `""`。測試會
分別檢查每個情況：

| 測試 | 請求 | 驗證內容 |
| --- | --- | --- |
| `test_omitted_cursor_requests_the_first_page` | 沒有游標 | 伺服器傳回第一頁，而其 `nextCursor` 為 `""`，表示後面還有更多結果。 |
| `test_empty_cursor_requests_the_page_it_names` | `cursor: ""` | 伺服器傳回第二頁，而不是第一頁。 |
| `test_traversal_continues_past_an_empty_cursor` | `iter_pages` | 遍歷程序先不帶游標傳送請求，然後傳送 `""`，再傳送 `page-3`，傳回全部五個項目，而且每頁都具有相同的 `ttlMs` 和 `cacheScope`. |
| `test_empty_cursor_is_never_served_the_cached_first_page` | 快取第一頁，然後傳送 `cursor: ""` | SDK 客戶端只快取了不帶游標的頁面。此 `""` 請求仍有送達伺服器。 |

如要自行檢查測試，請將 `if cursor is None` 在 `iter_pages` 中的值改為
`if not cursor` 並執行測試。遍歷測試會失敗，因為只擷取了第一
頁。完成後請還原修改。

## 選擇游標策略

| 資料 | 合適的做法 | 重要限制 |
| --- | --- | --- |
| 不可變目錄 | 精確的版本化書籤 | 拒絕過期版本 |
| 會變動的資料表 | 穩定鍵值加上次要排序鍵 | 定義新增項目/和刪除項目的處理方式 |
| 固定於某一時間點的快照報告 | 快照 ID 和最後一個鍵值 | 讓保留的快照過期 |
| 私人查詢 | 受保護並與呼叫者綁定的狀態 | 每頁重新授權 |

當多列具有相同排序值時，次要排序鍵是另一個唯一值，
例如項目 ID，可為這些項目提供一致的排序。

不透明不代表已加密或無法猜測。游標不是驗證身份的憑證
或讀取項目的權限。Base64 會將資料表示為文字，而且很容易
解碼；它並非加密。單靠 Base64 既不能確保完整性，也不能確保
機密性。處理敏感資料時，請將游標狀態綁定至已驗證的
呼叫者、查詢、排序次序、資料集版本和到期時間。拒絕遭竄改或
已過期的狀態，並避免在游標中放入機密資料。

對於資料庫，請在資料來源套用排序、篩選和頁面上限。
載入所有資料列後再切片，並不能解決記憶體壓力。
不要假設目錄的迭代順序在不同頁面請求之間保持穩定。

## 驗證行為

《 [協定測試](../../../../04-PracticalImplementation/samples/python/tests/test_protocol.py) 》使用實際的 SDK
客戶端和子程序。它們會驗證：

- 全部三頁都有大小限制、排序正確、內容完整且互不重疊。
- 最後一頁沒有延續游標。
- 重複請求第一頁時，結果一致。
- 無效和過期的游標會失敗，而不會傳回看似成功的頁面。
- 可以讀取已列出的資源；讀取未知資源則會失敗。
- 目前的結果類型和快取欄位均存在。

《 [分頁測試](../../../../04-PracticalImplementation/samples/python/tests/test_pagination.py) 》會按
分別檢查未提供游標和空字串游標，詳情見
[分辨空游標與未提供游標](#tell-an-empty-cursor-from-an-omitted-one).
在此目錄中，執行這兩個檔案：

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

Inspector 的清單指令可以自動追蹤游標，並顯示全部
十二個項目。請使用 SDK 測試檢視各個包含四個項目的頁面。

## 繼續學習

**思考:** 為甚麼客戶端必須將 `nextCursor` 原封不動地傳回？書籤的含義由伺服器
決定；自行建立或修改書籤可能會選取錯誤的頁面，或導致無效游標錯誤。
。

你已逐頁瀏覽三個有限大小的頁面，並了解到游標並非授權憑證。
返回 [實作](../README.md)，或
繼續學習 [最佳實務](../../08-BestPractices/README.md) 和
[案例研究](../../09-CaseStudy/README.md)。如要深入了解上下文管理，
請參閱選修的 [上下文工程](../../05-AdvancedTopics/mcp-contextengineering/README.md) 課程。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件由 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻譯而成。雖然我們致力於確保準確性，但請注意，機器自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議進行專業人工翻譯。我們不對因使用本翻譯而產生的任何誤解或誤釋承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->