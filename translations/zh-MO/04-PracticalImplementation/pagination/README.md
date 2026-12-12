# 分頁與大型結果集

本課程針對 [MCP 規格 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**程度:** 中級。 **預計時間:** 45–90 分鐘，不包括設定
及下載所需時間。請使用 CPython `3.13.17` 及官方 `mcp` SDK `2.3.0`.

開始前，請完成 [實作](../README.md) 或熟悉
透過標準輸入/輸出
(`stdio`)。游標是伺服器提供的下一頁書籤；而
不透明游標是指用戶端將其視為不可解讀的值。

學習如何傳回有上限的分頁、傳遞不透明游標、維持穩定排序，
並拒絕無效游標。可執行的
[伺服器](../../../../04-PracticalImplementation/pagination/server.py) 及 [用戶端](../../../../04-PracticalImplementation/pagination/client.py) 均使用官方 SDK。

## 為何要分頁？

傳回整個資料庫或目錄可能耗盡記憶體、延遲首個
有用回應的傳回時間，並超出用戶端的上下文或請求限制。每次擷取並
處理一個有上限的分頁。

MCP 支援在 `tools/list`, `resources/list`,
`prompts/list`上使用游標分頁，以及 `resources/templates/list`。每個分頁包含項目，並且
如有下一頁，會包含 `nextCursor`。用戶端會在
`cursor` 的下一個請求中傳送該原值。若游標不存在或為 null， `nextCursor` 便會結束遍歷。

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
請查看 `"items": ["Item 001", ... "Item 012"]` 及
`"supported_versions"` 包含 `2026-07-28`的項目。完整 JSON 會在
同一行列印。如要提早停止，請按 Ctrl+C。

如果 PowerShell 阻止啟用，請改為直接使用直譯器：
`.\.venv\Scripts\python.exe -m pip install -r ..\samples\python\requirements-test.txt`,
然後 `.\.venv\Scripts\python.exe client.py` 以及
`.\.venv\Scripts\python.exe -m pytest -q ..\samples\python\tests` 之後
安裝。如果匯入失敗，請檢查安裝指令是否已在目前的環境中成功執行。
。

**Windows 疑難排解:** 即使有
`PYTHONUNBUFFERED=1`，探索程序仍可能逾時。如果用戶端或測試在等候
`server/discover`時逾時，請檢查 Python 和 `mcp` 的版本，記錄錯誤，
不要假設已完成目錄遍歷。

此目錄公開、不可變，而且刻意維持小型：十二個資源
以每頁四個的方式提供。它並不展示資料庫效能或
授權。兩個端點都是本機 stdio 程序，並非遠端服務。

## 了解實作方式

### 伺服器回呼

[server.py](../../../../04-PracticalImplementation/pagination/server.py) 使用低階 SDK 的 `on_list_resources` 回呼
，因為它需要明確控制分頁。回呼是 SDK 在收到請求時
呼叫的函式。此回呼會接收分頁
參數並傳回一個 `ListResourcesResult`。SDK 會加入伺服器的
詳細資料和快取提示：private 表示結果不供共用快取使用，
而零有效期表示不應將其作為新鮮結果重用。

伺服器只識別它能為目錄
版本 `v1`發出的完全相符書籤。它絕不會把任意輸入轉換成未經檢查的清單位移量。
空白、格式錯誤、超出範圍或過時的游標會傳回 `-32602`
(`Invalid Params`)，而不是悄悄重新從第一頁開始。此
伺服器不會發出 `""`，所以在此，空游標只是指它沒有
發出的游標。其他伺服器可能會將 `""` 作為真正的游標發出；請參閱
[區分空游標與未提供游標](#tell-an-empty-cursor-from-an-omitted-one).
`resources/read` 只會解析同一目錄中存在的 URI；未知的
項目也會傳回 `-32602`.

這些書籤的字串表示形式並不是用戶端 API。用戶端
不得解析、遞增或自行建立書籤。

### 用戶端遍歷

[client.py](../../../../04-PracticalImplementation/pagination/client.py) 會選取目前的通訊協定，並傳送
`server/discover` 以詢問伺服器支援甚麼。選取版本時，SDK 亦會保存一個
預先填入的探索結果。僅有此本機結果並不能證明伺服器已收到請求，因此用戶端會檢查並
使用實際回應。
然後，遍歷程序會：

首先不帶游標發出請求。

1. 處理傳回的項目並讀取其資源。
2. 原樣傳回
3. 。 `next_cursor` 只有在不存在下一個游標時才停止。此檢查會
4. ，因此 `cursor is None`空字串游標會繼續遍歷。
   拒絕重複的游標，以免無限循環。
5. 位於

中的 `iter_pages(client)` 輔助程式 [client.py](../../../../04-PracticalImplementation/pagination/client.py) 會實作步驟 1、
3、4 及 5，並一次產生一個分頁。

這個小型示範會累積十二個項目名稱，以便清晰顯示輸出。
對於大型資料集，請在迴圈內處理或逐頁產生結果，而不是
保留所有項目。亦應根據應用程式的預算，限制總頁數、經過時間，以及下游
資源讀取。

## 區分空游標與未提供游標

不帶 `cursor` 的請求會要求第一頁。帶有
`cursor: ""` 的請求則會要求伺服器以空字串指定的頁面。
這是不同的請求，因此應以不同方式處理。

此 [分頁規格](https://modelcontextprotocol.io/specification/2026-07-28/server/utilities/pagination)
指出：

- 用戶端 <strong>必須</strong> 將游標視為不透明的權杖。
- 空字串是有效游標，因此 <strong>不得</strong> 被視為結果
  的終點。
- 用戶端 <strong>應</strong> 將缺少 `nextCursor` 視為結果的終點。
- 無效游標 <strong>應</strong> 以代碼 `-32602`.
- 傳回錯誤。用戶端 <strong>不得</strong> 假設頁面大小固定。

此 [快取規格](https://modelcontextprotocol.io/specification/2026-07-28/server/utilities/caching)
亦規定伺服器 <strong>必須</strong> 對同一清單請求的所有回應分頁 `cacheScope` 套用相同的
。

練習：在 Python 中，將游標與 `None`. `if not cursor` 比較，並且
`if cursor:` 兩者都會將 `""` 視為「沒有更多分頁」，因此遍歷會提早停止
並悄悄丟棄清單的其餘部分。在 TypeScript 中，請與
`undefined` 比較，而不要測試其真值。

此 [分頁測試](../../../../04-PracticalImplementation/samples/python/tests/test_pagination.py) 使用一個小型
測試伺服器，其第一個 `nextCursor` 為 `""`。測試會
分別檢查每種情況：

| 測試 | 請求 | 驗證內容 |
| --- | --- | --- |
| `test_omitted_cursor_requests_the_first_page` | 沒有游標 | 伺服器會傳回第一頁，而其 `nextCursor` 為 `""`，表示後面還有更多結果。 |
| `test_empty_cursor_requests_the_page_it_names` | `cursor: ""` | 伺服器會傳回第二頁，而非第一頁。 |
| `test_traversal_continues_past_an_empty_cursor` | `iter_pages` | 遍歷程序先不帶游標發送請求，然後發送 `""`，再發送 `page-3`，傳回全部五個項目，且每個分頁都有相同的 `ttlMs` 及 `cacheScope`. |
| `test_empty_cursor_is_never_served_the_cached_first_page` | 先快取第一頁，然後發送 `cursor: ""` | SDK 用戶端只快取了不帶游標的頁面。此 `""` 請求仍會送達伺服器。 |

如要自行檢查測試，請將 `if cursor is None` 在 `iter_pages` 中的值改為
`if not cursor` 並執行測試。由於只會擷取第一
頁，遍歷測試會失敗。之後請還原變更。

## 選擇游標策略

| 資料 | 合適的做法 | 重要限制 |
| --- | --- | --- |
| 不可變目錄 | 精確且有版本的書籤 | 拒絕過時版本 |
| 會變動的資料表 | 穩定鍵值加上排序判定值 | 訂明新增/及刪除的處理方式 |
| 固定於某一時間點的快照報告 | 快照 ID 及最後一個鍵值 | 讓保留的快照過期 |
| 私人查詢 | 受保護並與呼叫者綁定的狀態 | 每一頁都重新授權 |

當資料列具有相同的排序值時，排序判定值是額外的唯一值，
例如項目 ID，可為它們提供一致的順序。

不透明不代表已加密或難以猜測。游標不是驗證
或讀取項目的權限。Base64 會將資料表示為文字，而且很容易
解碼；它並非加密。單靠 Base64 既不能保障完整性，亦不能保障
機密性。對於敏感資料，請將任何游標狀態與已驗證的呼叫者、查詢、
排序次序、資料集版本及到期時間綁定。拒絕遭竄改或
已過期的狀態，並避免在游標中放入機密資料。

對於資料庫，請在資料來源套用排序、篩選及頁數限制。
載入所有資料列後再切片，並不能解決記憶體壓力。
不要假設目錄的迭代順序在不同分頁請求之間保持穩定。

## 驗證行為

此 [通訊協定測試](../../../../04-PracticalImplementation/samples/python/tests/test_protocol.py) 使用實際的 SDK
用戶端及子程序。測試會驗證：

- 全部三個分頁都有上限、排序正確、內容完整且彼此不重疊。
- 最後一頁沒有後續游標。
- 重複請求第一頁時結果一致。
- 無效及過時的游標會導致失敗，而不會傳回看似成功的頁面。
- 已列出的資源可供讀取；未知資源則會失敗。
- 目前的結果類型及快取欄位均已提供。

此 [分頁測試](../../../../04-PracticalImplementation/samples/python/tests/test_pagination.py) 會
如上文所述，分別檢查未提供游標與空字串游標
[區分空游標與未提供游標](#tell-an-empty-cursor-from-an-omitted-one).
在此目錄中執行這兩個檔案：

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
十二個項目。請使用 SDK 測試檢視各個包含四個項目的分頁。

## 繼續學習

**想一想:** 為何用戶端必須原樣傳回 `nextCursor` ？游標的含義由伺服器
決定；自行建立或修改游標可能會選取錯誤的頁面，或導致無效游標錯誤。
。

你已逐頁遍歷三個有上限的分頁，並了解游標並非
授權許可。返回 [實作](../README.md)，或
繼續學習 [最佳做法](../../08-BestPractices/README.md) 及
[案例研究](../../09-CaseStudy/README.md)。如要深入了解上下文管理，
請參閱選修的 [上下文工程](../../05-AdvancedTopics/mcp-contextengineering/README.md) 課程。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們力求準確，但請注意，自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議尋求專業人工翻譯。我們不對因使用本翻譯而引起的任何誤解或曲解承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->