# 分頁及大型結果集

本課程以 [MCP 規範 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**程度:** 中級。 **預計時間:** 45–90 分鐘，不包括設定
及下載。使用 CPython `3.13.17` 及官方 `mcp` SDK `2.3.0`.

開始前，請先完成 [實作入門](../README.md) 或已
熟悉透過標準輸入/輸出
(`stdio`)。游標是伺服器提供、用來標記下一頁的書籤；而
不透明游標是指用戶端只將其視為不可解讀的值。

學習如何傳回有上限的頁面、傳遞不透明游標、維持排序穩定，
並拒絕無效游標。可執行的
[伺服器](../../../../04-PracticalImplementation/pagination/server.py) 及 [用戶端](../../../../04-PracticalImplementation/pagination/client.py) 均使用官方 SDK。

## 為甚麼要分頁？

一次傳回整個資料庫或目錄可能耗盡記憶體、延遲首個
有用回應的到達時間，並超出用戶端的上下文或請求限額。每次擷取並
處理一個有上限的頁面。

MCP 支援在 `tools/list`, `resources/list`,
`prompts/list`及 `resources/templates/list`上使用游標分頁。頁面包含項目，而
如有下一頁，則會包含 `nextCursor`。用戶端會在下一個請求中將該值原樣傳回
`cursor` 。若沒有此值或其值為 null， `nextCursor` 則會結束遍歷。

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

用戶端會啟動自己的子程序，並以 JSON 列印全部十二個項目的名稱。
測試套件涵蓋此目錄、空游標測試資料、快取實驗
及 Python 實作範例。
請找出 `"items": ["Item 001", ... "Item 012"]` 及
`"supported_versions"` 內含 `2026-07-28`的內容。完整 JSON 會列印在
同一行。若要提早停止，請按 Ctrl+C。

如果 PowerShell 阻止啟用，請改為直接使用直譯器：
`.\.venv\Scripts\python.exe -m pip install -r ..\samples\python\requirements-test.txt`,
然後 `.\.venv\Scripts\python.exe client.py` 再
`.\.venv\Scripts\python.exe -m pytest -q ..\samples\python\tests` 之後
安裝。如果匯入失敗，請確認安裝指令已在目前啟用的環境中
成功執行。

**Windows 疑難排解:** 即使有
`PYTHONUNBUFFERED=1`，探索程序仍可能逾時。如果用戶端或測試在等待
`server/discover`時逾時，請檢查 Python 和 `mcp` 的版本，記錄錯誤，
不要假設已完成目錄遍歷。

此目錄公開、不可變，而且刻意保持精簡：共十二個資源，
分四頁提供。這並不能展示資料庫效能或
授權機制。兩個端點都是本機 stdio 程序，並非遠端服務。

## 了解實作方式

### 伺服器回呼

[server.py](../../../../04-PracticalImplementation/pagination/server.py) 使用低階 SDK 的 `on_list_resources` 回呼
，因為它需要明確控制分頁。回呼是 SDK 在收到請求時
呼叫的函式。此回呼會接收分頁
參數並傳回一個 `ListResourcesResult`。SDK 會加入伺服器的
詳細資料及快取提示：private 表示結果不供共用快取使用，
而零存留時間則表示不應將其當作新結果重用。

伺服器只識別它能為目錄
版本 `v1`發出的完全相符書籤。它不會將任意輸入轉換成未經檢查的清單偏移量。
空白、格式錯誤、超出範圍或已過期的游標會傳回 `-32602`
(`Invalid Params`)，而不會悄悄重新開始第一頁。此
伺服器不會發出 `""`，所以在此，空游標只表示它沒有
發出。另一個伺服器可能會將 `""` 作為實際游標發出；請參閱
[辨別空游標與未提供游標](#tell-an-empty-cursor-from-an-omitted-one).
`resources/read` 只會解析同一目錄中存在的 URI；未知的
項目也會傳回 `-32602`.

這些書籤的字串表示形式並非用戶端 API。用戶端不得解析、
遞增或自行建立書籤。

### 用戶端遍歷

[client.py](../../../../04-PracticalImplementation/pagination/client.py) 會選取目前的協定，並傳送
`server/discover` 以查詢伺服器支援的功能。選定版本後，SDK 亦會提供一份預先填妥的
探索結果。單靠此本機結果無法證明伺服器已收到請求，因此用戶端會檢查並
使用實際回應。
接着，遍歷程序會：

遍歷步驟如下：

1. 不帶游標要求第一頁。
2. 處理傳回的項目並讀取其資源。
3. 將 `next_cursor` 原樣傳回。
4. 只有在不存在下一個游標時才停止。檢查條件是 `cursor is None`，因此
   空字串游標會繼續遍歷。
5. 若游標重複，便拒絕處理，而不會無限循環。

此 `iter_pages(client)` 輔助函式位於 [client.py](../../../../04-PracticalImplementation/pagination/client.py) ，負責實作步驟 1、
3、4 及 5，並一次產生一個頁面。

為方便閱讀輸出，這個小型示範會累積十二個項目名稱。
處理大型資料集時，請在迴圈內處理或逐頁產生結果，而不要
保留所有項目。亦應按應用程式的限額，限制總頁數、經過時間及下游
資源讀取量。

## 辨別空游標與未提供游標

不帶 `cursor` 的請求會要求第一頁。帶有
`cursor: ""` 的請求則會要求伺服器以空字串指定的頁面。
這是兩種不同的請求，應分別處理。

《 [分頁規範](https://modelcontextprotocol.io/specification/2026-07-28/server/utilities/pagination)
》指出：

- 用戶端 <strong>必須</strong> 將游標視為不透明的代碼。
- 空字串是有效游標，因此 <strong>不得</strong> 將其視為結果
  已結束。
- 用戶端 <strong>應</strong> 將缺少的 `nextCursor` 視為結果已結束。
- 無效游標 <strong>應</strong> 以錯誤代碼 `-32602`.
- 用戶端 <strong>不得</strong> 假設頁面大小固定。

《 [快取規範](https://modelcontextprotocol.io/specification/2026-07-28/server/utilities/caching)
》亦指出，伺服器 <strong>必須</strong> 對同一個清單請求的所有回應頁面 `cacheScope` 套用相同的
。

練習：在 Python 中，將游標與 `None`. `if not cursor` 比較，並
`if cursor:` 都會將 `""` 視為「沒有更多頁面」，因此遍歷會提早停止，
並悄悄遺漏清單其餘部分。在 TypeScript 中，請與
`undefined` 比較，而不要測試其真值。

《 [分頁測試](../../../../04-PracticalImplementation/samples/python/tests/test_pagination.py) 》使用一個小型
測試伺服器，其第一個 `nextCursor` 為 `""`。測試會
分別檢查各種情況：

| 測試 | 請求 | 驗證內容 |
| --- | --- | --- |
| `test_omitted_cursor_requests_the_first_page` | 沒有游標 | 伺服器會傳回第一頁，其 `nextCursor` 為 `""`，表示後面還有更多結果。 |
| `test_empty_cursor_requests_the_page_it_names` | `cursor: ""` | 伺服器會傳回第二頁，而不是第一頁。 |
| `test_traversal_continues_past_an_empty_cursor` | `iter_pages` | 遍歷程序先不傳游標，然後傳送 `""`，再傳送 `page-3`，傳回全部五個項目，而且每頁的 `ttlMs` 及 `cacheScope`. |
| `test_empty_cursor_is_never_served_the_cached_first_page` | 都相同。 `cursor: ""` | SDK 用戶端只快取了不帶游標的頁面。該 `""` 請求仍會送達伺服器。 |

若要自行檢查測試，請將 `if cursor is None` 中的 `iter_pages` 改為
`if not cursor` 並執行測試。遍歷測試會失敗，因為只擷取了第一
頁。之後請還原此項修改。

## 選擇游標策略

| 資料 | 合適做法 | 重要限制 |
| --- | --- | --- |
| 不可變目錄 | 精確的版本化書籤 | 拒絕過期版本 |
| 會變動的資料表 | 穩定鍵加上次排序鍵 | 定義新增及/刪除行為 |
| 固定於某個時間點的快照報告 | 快照 ID 及最後一個鍵 | 讓保留的快照過期 |
| 私人查詢 | 受保護並與呼叫者綁定的狀態 | 每頁重新授權 |

若多列具有相同排序值，次排序鍵便是額外的唯一值，
例如項目 ID，可為它們提供一致的排序次序。

不透明不代表已加密或難以猜測。游標並非驗證方式，
也不代表有權讀取某個項目。Base64 只是將資料表示為文字，且很容易
解碼；它並非加密。單靠 Base64 既不能確保完整性，也不能保護
機密性。若資料敏感，請將任何游標狀態與已驗證的呼叫者、查詢、
排序次序、資料集版本及到期時間綁定。拒絕遭竄改或已過期的狀態，並避免
在游標中放入機密資料。

對於資料庫，應在資料來源套用排序、篩選及頁面限制。
載入所有資料列後再切片，並不能解決記憶體壓力。
不要假設目錄的迭代次序在不同分頁請求中保持穩定。

## 驗證行為

《 [協定測試](../../../../04-PracticalImplementation/samples/python/tests/test_protocol.py) 》使用實際的 SDK
用戶端及子程序，並會驗證：

- 全部三頁均有數量上限、排序正確、內容完整且互不重疊。
- 最後一頁沒有延續游標。
- 重複要求第一頁時，結果一致。
- 無效及過期游標會報錯，而不會傳回看似成功的頁面。
- 可讀取已列出的資源；讀取未知資源則會失敗。
- 目前的結果類型及快取欄位均存在。

《 [分頁測試](../../../../04-PracticalImplementation/samples/python/tests/test_pagination.py) 》會
分別檢查未提供游標及空字串游標，詳見
[辨別空游標與未提供游標](#tell-an-empty-cursor-from-an-omitted-one).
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

Inspector 的 list 指令可自動跟進游標，並顯示全部
十二個項目。請使用 SDK 測試檢視每頁四個項目的個別頁面。

## 繼續學習

**想一想:** 為甚麼用戶端必須將 `nextCursor` 原樣傳回？書籤的含義由伺服器
決定；自行建立或修改書籤可能會選取
錯誤頁面，或導致無效游標錯誤。

你已遍歷三個有上限的頁面，並了解游標並非
授權憑證。返回 [實作入門](../README.md)，或
繼續學習 [最佳實務](../../08-BestPractices/README.md) 及
[案例研究](../../09-CaseStudy/README.md)。如需深入了解上下文管理，
請參閱選修的 [上下文工程](../../05-AdvancedTopics/mcp-contextengineering/README.md) 課程。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們力求準確，但請注意，自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議尋求專業人工翻譯。我們不對因使用本翻譯而引起的任何誤解或曲解承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->