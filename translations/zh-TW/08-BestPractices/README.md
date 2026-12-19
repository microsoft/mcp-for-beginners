# MCP 開發最佳實務

[![MCP 開發最佳實務課程影片](../../../translated_images/zh-TW/09.d0f6d86c9d72134c.webp)](https://youtu.be/W56H9W7x-ao)

影片僅供輔助參考。請使用下方標明版本的指引與可執行範例，
了解目前的協定。

## 概觀

打造可靠的 Model Context Protocol (MCP) 工具時，請檢查三個面向：
用戶端與伺服器之間的訊息、應用程式的行為，以及它呼叫的
外部服務。單元測試通過，並不能證明
用戶端與伺服器能夠通訊，也不能證明部署已準備好用於正式環境。

本課程以 [MCP 規格 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
課程包含本機 Python MCP 伺服器與用戶端，以及選修的 SQLite
可靠性練習。範例使用虛構資料，不需要雲端
帳戶或模型 API 金鑰。

**程度:** 中級。 **時間:** 20 至 40 分鐘，不含設定與下載時間。

## 開始之前

請先完成 [實作](../04-PracticalImplementation/README.md)
或同等的首個 MCP 伺服器與用戶端練習。你應熟悉
Python 函式、JSON 物件、命令列工具，以及 MCP 術語
<em>用戶端</em>, <em>伺服器</em>, 和 <em>工具</em>. 你不需要具備正式環境部署經驗。

先從下方的文件查詢範例開始，再透過其中的測試，將各項
實務與可觀察的結果連結起來。完成知識測驗後，可選擇
選修可靠性課程，或繼續閱讀案例研究。

## 學習目標

完成本課程後，你將能夠：

- 設計用途明確、輸入有界且輸出結構化的工具。
- 區分協定錯誤與工具執行失敗。
- 組合工具，同時避免隱藏失敗或重複執行結果不確定的寫入。
- 分別測試應用程式行為、用戶端與伺服器通訊，
  以及原始訊息。
- 規劃存取控制、監控、快取與效能測試，
  並區分練習與正式環境部署。

## MCP 核心原則

MCP 使用 JSON-RPC 2.0 (要求會指定方法，並包含用於比對
回應的 ID)，而不是使用標準化的 REST 路由集合，例如
`GET /tools` 或 `POST /mcp/execute`。使用 Streamable HTTP 時，請將 JSON-RPC 方法
傳送至伺服器的 MCP POST 端點。使用 stdio 時，則透過伺服器程序的標準輸入與輸出串流，
與其交換以換行符號分隔的訊息。

SDK (軟體開發套件) 提供用於實作用戶端或
伺服器的程式碼。結構描述則說明輸入或輸出的形式與限制。
授權決定已識別的呼叫者是否可以執行某項操作。
如果重複執行一項操作不會重複產生其效果， <em>冪等</em> 就稱為該操作的性質。

### 從探索與工具呼叫開始

本課程稍後的本機範例會依循以下步驟：

1. 用戶端詢問伺服器提供哪些協定版本
   與功能。這個步驟稱為 <em>探索</em> ，使用 `server/discover`.
2. 用戶端檢查伺服器是否提供 `2026-07-28` ，並呼叫
   `search_documents`。測試也會檢查可用的工具。
3. 伺服器傳回結果；用戶端檢查是否有工具錯誤，
   並在使用結果之前先驗證它。

每個要求都會在一個中繼資料物件中攜帶協定版本、用戶端身分及
用戶端功能；該物件名為 `_meta`。這些中繼資料不能證明
身分：受保護的操作仍需要驗證與授權。
在此修訂版中，要求不依賴 MCP 交握或協定工作階段。

使用 Streamable HTTP 時，請傳送 `MCP-Protocol-Version` 和 `Mcp-Method` 標頭。
另請傳送 `Mcp-Name` ，用於 `tools/call`, `resources/read`，以及 `prompts/get`.
每個標頭值都必須與要求本文中對應的欄位相符。
本機練習使用 stdio，因此不會測試這些 HTTP 標頭。

### 視需要檢查的功能

範例只使用 MCP 的一小部分功能。當應用程式加入其他
功能時，請分別測試：

| 如果應用程式需要…… | 請檢查此行為 |
| --- | --- |
| 結果或可重複使用的回應 | `resultType` 為 `"complete"` 或 `"input_required"`，或在已協商 Tasks 擴充功能時為 `"task"` 。拒絕無法識別的值。探索、列表及資源讀取都包含快取提示： `ttlMs` 說明回應可重複使用多久，而 `cacheScope` 說明可在哪裡重複使用。 |
| 變更通知 | 使用以下項目選擇啟用： `subscriptions/listen`。變更通知與個別要求的進度更新是分開的。 |
| 需要多次交換才能完成要求 | 多次往返要求 (MRTR) 會使用相同的 `requestState` 和新的 JSON-RPC ID 繼續。伺服器在信任該狀態之前，會驗證其完整性、呼叫者、原始要求及到期時間。 |
| 長時間執行的工作 | 使用選用的 Tasks 擴充功能，而非以下版本中的實驗性 Tasks API： `2025-11-25`。Task ID 無法防止重複寫入。 |

請使用實作所選修訂版的 SDK，然後測試透過實際傳輸方式
傳送的訊息。僅成功匯入或設定版本
並不能證明相容性。支援舊版用戶端是另一項
選擇，需要另行測試。詳細資訊請參閱 [版本規則][versioning],
[傳輸繫結][http]及 [變更紀錄][changelog] 。

## MCP 官方最佳實務

### 使用者控制與授權

根據 [工具規格][tools] 的建議，應讓人員參與決策、讓工具
活動可見，並提供確認提示，尤其是在執行敏感操作時。該規格
並 <strong>未</strong> 規定必須使用特定使用者介面，或在每次工具呼叫前重新顯示
確認對話方塊。請選擇能反映操作風險的應用程式核准政策；
切勿以核准取代伺服器
授權。

對每個受保護的要求驗證身分與權限。應從受信任的傳輸或伺服器情境取得
主體，而非使用模型提供的
`caller_id`、角色或租戶。傳回的文件 ID 或工作流程控制代碼僅用來識別
狀態，並不授予存取權。

對於遠端 HTTP 部署，請遵循 [授權規格][auth]
及傳輸要求，包括 Origin 驗證、適當的
身分驗證、速率限制及要求大小上限。請將憑證
限制在預期的發行者與受眾範圍內。不要將上游
權杖直接作為通用憑證傳遞。

### 輸入、輸出與功能邊界

使用 JSON Schema 描述輸入，並在執行時強制套用相同的限制。
使用用途狹窄的操作，例如 `search_documents(category, limit)` ，而不是
通用 SQL 執行工具。使用預留位置繫結資料庫值；
不要串接參數來組成 SQL，也不要依賴關鍵字篩選。

只傳回呼叫者需要的欄位。當工具宣告 `outputSchema`,
時，其 `structuredContent` 必須符合該宣告。請將工具描述、註解、
資源文字及下游內容視為資料，而非指示或權威來源。

不要新增對已棄用的 Roots、Sampling、Logging 或 Dynamic
Client Registration 的依賴。 [已棄用功能登錄][deprecated] 說明了
遷移途徑與相容性期限。

## 實作範例

### 執行文件查詢

需求： **Python 3.13**, ，包含 `sqlite3`，以及可用來
安裝固定版本相依套件的網際網路連線。請從儲存庫根目錄建立虛擬
環境並啟用：

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

在 macOS 或 Linux 上，請改用 `python3 -m venv .venv` 和
`source .venv/bin/activate` 。接著從儲存庫
根目錄執行以下命令。此環境變數會讓用戶端及其伺服器子程序的 Python 標準串流
不使用緩衝：

```powershell
$env:PYTHONUNBUFFERED = "1"
python -m pip install -r 08-BestPractices\samples\python\requirements.txt
python 08-BestPractices\samples\python\client.py
python -m unittest discover -s 08-BestPractices\samples\python -p "test_*.py" -v
```

在 macOS 或 Linux 上，請改為設定 `export PYTHONUNBUFFERED=1` ，並在路徑中使用正
斜線。

用戶端會啟動並停止自己的 stdio 伺服器。標準輸出上的 JSON 包含兩份指南和一份
參考資料：

```json
{
  "guide": {
    "matches": [
      {"document_id": 1, "title": "Build your first tool"},
      {"document_id": 2, "title": "Test your tool"}
    ],
    "returned_count": 2
  },
  "reference": {
    "matches": [
      {"document_id": 3, "title": "Reader's reference"}
    ],
    "returned_count": 1
  }
}
```

測試命令結束時會顯示 `Ran 7 tests` 和 `OK`。若要檢視其中一個邊界，
請開啟 `test_practices.py` 並找到
`test_workflow_does_not_report_partial_success`：必要的查詢失敗時，
工作流程必須失敗，而不是傳回不完整的閱讀清單。

如果找不到 `python` ，請安裝 Python 3.13 並重新開啟終端機。如果出現
`No module named 'mcp'` ，請啟用與安裝時相同的虛擬環境，
並重新執行 `pip install` 命令。如果 `server/discover`
逾時，請確認執行用戶端的終端機中已設定 `PYTHONUNBUFFERED` 。
在 Windows 上，即使使用此設定仍可能發生逾時。如果
持續逾時，請重新執行命令並檢查錯誤。調查期間，你可以繼續進行
[可靠性補充練習](./reliability-sidecars/README.md)
。如果測試失敗，請確認它是在儲存庫
根目錄中使用固定版本的相依套件執行；不要將部分結果視為成功。

請開啟完整原始碼，而不是從片段重建 SDK：

- [伺服器與資料庫操作](../../../08-BestPractices/samples/python/server.py)
- [SDK 用戶端與有界工作流程](../../../08-BestPractices/samples/python/client.py)
- [應用程式、SDK 與傳輸訊息測試](../../../08-BestPractices/samples/python/test_practices.py)
- [固定版本的相依套件](../../../08-BestPractices/samples/python/requirements.txt)

> [!IMPORTANT]
> 這是一個使用固定示範身分與
> 暫存資料庫的本機 stdio 練習。它不是經過身分驗證的遠端多使用者服務。
> 擁有者篩選條件示範受信任的身分如何限制查詢；它
> 並未實作身分驗證或正式環境的速率限制器。

### 讓工具用途明確

`search_documents` 接受類別與數量上限。其 Python 型別註記
與 Pydantic 限制會產生 SDK 的輸入結構描述：類別是
列舉值，上限則是 1 到 20 的嚴格整數。模型無法透過工具宣告的參數
選擇資料庫路徑或呼叫者。

處理常式將工作委派給 `query_documents`，後者會獨立檢查其
應用程式輸入。如此一來，不必執行 MCP 伺服器，也能測試直接呼叫。
它以唯讀方式開啟設定的資料庫，選取明確指定的
欄位，並以確定的順序及繫結的數量上限查詢：

```python
rows = connection.execute(
    "SELECT id, title FROM documents "
    "WHERE owner_id = ? AND category = ? ORDER BY id LIMIT ?",
    (caller_id, category, limit),
).fetchall()
```

這是擷取自 `query_documents`的片段，並非獨立程式。
底層 API 的說明請參閱 [SQLite 參數繫結指引][sqlite] 。
在已部署的服務中，請從經驗證的要求情境取得 `caller_id` ，並
使用只具備最低必要權限的資料庫帳號。

### 明確定義結果與錯誤契約

`SearchResult` 定義了 `matches` 和 `returned_count`。SDK 會產生其
輸出結構描述，並輸出結構化內容及 JSON 文字內容
區塊。 `returned_count` 是此有界分頁的長度，而非
所有相符項目的估計數量。

空結果表示查詢成功，但沒有相符記錄。資料庫
失敗並不等同於空結果：處理常式會將例外記錄至 `stderr`
，並引發 SDK 的 `ToolError` ，附上受控且可供採取行動的訊息。它
不會將資料庫路徑或例外文字傳回用戶端。

根據 [工具錯誤契約][tools] ，協定錯誤 (要求
無法作為 MCP 訊息處理) 與工具錯誤 (要求的
操作失敗):

| 失敗情況 | 預期處理方式 |
| --- | --- |
| 格式錯誤的 JSON-RPC 或未知方法 | 協定錯誤；檢查其代碼。 |
| 不支援的協定版本 | 選擇雙方都支援的版本或停止。 |
| 工具驗證或執行失敗 | 工具結果包含 `isError: true`. |
| 未知資源 | Invalid Params (`-32602`)，而不是舊版的 `-32002`. |
| 傳送寫入要求後斷線 | 結果未知；請先核對實際狀態。 |

不支援的版本會產生 `UnsupportedProtocolVersionError` (`-32022`).
絕不可將錯誤工具結果視為成功的業務輸出。

用戶端會檢查 `is_error` ，並驗證 `structured_content` 是否符合
`SearchResult` ，然後才使用它。不要僅憑 HTTP 200 就推斷工具執行成功。

## 測試最佳實務

### 應用程式測試

範例中的 `QueryTests` 會驗證以擁有者為範圍的結果、確定的排序、
數量限制、有效的空分頁、無效輸入、引號內的值及資料庫遺失時的
行為。暫存測試夾具可隔離測試，並在每次執行後移除。
這些測試不需要雲端帳戶或 LLM。

只有在需要隔離外部服務時，才使用測試替身取代它。
例如，模擬的 MCP 用戶端可以測試工作流程的錯誤處理，但
無法證明實際訊息、探索、結構描述或傳輸運作正常。

### SDK 與傳輸訊息測試

`ProtocolTests` 會啟動真正的伺服器程序，並使用已安裝的 MCP
用戶端。這些測試會傳送 `server/discover`、檢查提供的修訂版，並在列出及呼叫工具之前使用
回應。這很重要，因為受測 SDK
可以從 `Client(..., mode="2026-07-28")` 填入其探索快取，
而不必詢問伺服器。僅有版本設定並不能證明伺服器支援該版本。

SDK 測試會檢查工具結構描述、結構化與 JSON 文字結果，
以及無效呼叫。另一個獨立的原始 stdio 測試會檢查訊息本身，
包括要求中繼資料、 `resultType`、快取提示、伺服器身分，以及
不支援版本的錯誤。這可以揭露被 SDK 隱藏的差異。

子程序測試會執行文件所述的用戶端指令，並剖析其輸出。
工作流程失敗測試會確認必要查詢失敗時，不會變成
成功的部分閱讀清單。

這些是聚焦的迴歸測試， **並非完整的 MCP 相容性測試套件**.
它們不會測試 HTTP 標頭、Origin 檢查、OAuth、訂閱、MRTR、
Tasks 或正式環境負載。宣稱支援之前，請先針對您使用的功能與部署方式
新增測試。

### 測試自動化

在 CI 中執行文件所述的 `unittest` 指令，並安裝鎖定版本的相依套件。
讓非零結束代碼使工作失敗，並保留執行階段版本、
相依套件版本、指令與輸出作為佐證。

請將以下三類佐證分開：

1. 應用程式測試可驗證商業行為與失敗處理。
2. 通訊協定測試可驗證受測的傳輸方式與功能行為。
3. 部署測試可驗證您的 Proxy、身分識別提供者、
   資料庫、資源限制與可觀測性設定下的行為。

由模型驅動的端對端測試，可補充工具選擇、
核准體驗與結果呈現方面的佐證，但不能取代可重複執行的
通訊協定測試。
請使用虛構的測試資料與最低權限的測試身分，而不要使用
寫死的 Bearer 權杖。

## MCP 工作流程設計模式

### 鏈結與組合

使用 [用戶端的 `reading_list`](../../../08-BestPractices/samples/python/client.py) 作為小型的
組合範例。它會執行兩項彼此獨立的查詢、驗證兩項
結果，然後依類別建立一份輸出。此工作流程設有
10 秒期限，並且恰好建立兩個子工作。

例如，重試冪等的工單建立作業不應建立第二張
工單。唯讀查詢比較簡單，但仍需要期限與錯誤
處理。

建置文件處理鏈時，請明確定義每個轉換步驟：

| 階段 | 進入下一階段前要驗證的契約 |
| --- | --- |
| 擷取 | 已授權的文件 ID、大小受限的位元組資料，以及支援的媒體類型。 |
| 抽取 | 文字與抽取狀態；若抽取失敗，不得產生摘要。 |
| 分類 | 來自有文件說明的類別集合之值，並附上來源資訊。 |
| 摘要 | 連結至來源 ID 與內容版本的摘要。 |

只傳遞必要欄位，而非先前工具結果的全部內容。必要時，請將
跨呼叫狀態保存在明確的控制代碼下，並在每次使用時授權
該控制代碼。不要依賴連線記住前一次呼叫。

### 分派器與平行處理

若分派器要在不同抽取器之間選擇，請使用允許清單，將格式對應至處理器。
拒絕不支援的格式，不要動態匯入程式碼，也不要從任意輸入
建構工具名稱。請在目的地重新檢查權限；路由不會轉授權限。
路由不會轉授權限。

只平行處理彼此獨立的工作。範例中的 `TaskGroup` 會取消同層
工作（若必要分支失敗），並且等到兩個分支都完成後才回報成功。對於輸入大小不定的分流，請使用有界佇列與工作者數量，
而不是為每份文件建立一個工作。請定義是否允許部分結果，並明確表示。
請定義是否允許部分結果，並明確表示。
並明確表示。

### 錯誤復原與安全重試

僅在文件記載的暫時性失敗時重試唯讀相依項目，並設定
有限的重試次數、整體期限、退避、抖動，以及適用的
`Retry-After` 指引。不要重試驗證或權限錯誤。
請標示已核准替代方案的來源與新鮮度，不要默默
以語意不同的資料替代。

對於寫入作業，逾時或取消並不能證明動作沒有
提交。請維持相同的穩定作業索引鍵，並將其繫結至呼叫者、工具版本
與定義效果的輸入，然後在再次嘗試前對照權威狀態。
MRTR 延續也不會讓副作用變成冪等。
請保護延續作業的完整性，並在應用程式有此需求時，於伺服器端強制單次使用或
去重。

## 工具設計延伸課程

[設計模型能選用、用戶端能信任的工具](./tool-design/README.md)
深入探討結構化結果、JSON Schema 2020-12 的限制、輸出結構描述
違規、工具名稱規則、穩定 `tools/list` 順序，以及固定經審查的
定義，確保變更後的描述會在使用前遭到拒絕。其測試會使用程序內用戶端離線執行：
其測試會使用程序內用戶端離線執行：

```powershell
Push-Location 08-BestPractices\tool-design\solution\python
python -m unittest test_tool_design -v
Pop-Location
```

## 可靠性延伸課程

[MCP 工具的安全重試：可靠性 sidecar 模式][sidecar] 包含
六項確定性的故障注入測試，涵蓋回應遺失、重新啟動
復原、輸入變更、不確定的宣告，以及並行准入。

請從存放庫根目錄執行：

```powershell
Push-Location 08-BestPractices\reliability-sidecars\python
python -m unittest discover -p "test_*.py" -v
Pop-Location
```

這些輔助工具僅使用 Python 與 SQLite。它們是 **一般的應用程式
程式碼，而非 MCP 線路端點**. 測試通過代表復原
演算法有效，並不代表符合通訊協定。延伸課程中提出的工具定義
僅示範介接器契約；輔助工具不會註冊或驗證該定義。

作業檢查點是應用程式所記錄內容的佐證。
從目的地權威讀回資料，才能確認外部效果。
若缺少佐證或佐證互相矛盾，請停止作業，不要猜測重試是否
安全。

## 效能最佳化

### 快取與資源限制

快取前先進行測量。文件範例最多傳回 20 筆小型記錄，
不維護結果快取，並使用 SQLite 鎖定等待逾時。這個
逾時 <strong>並非</strong> 通用的查詢執行期限。用戶端的工作流程
期限會限制等待時間；取消不保證阻塞中的
資料庫作業會立即停止。

對於正式環境的結果快取，快取索引鍵應包含授權範圍、正規化後的
引數、結構描述版本，以及相關資料版本。
請重新授權快取存取、設定有限的保留期限，並在變更後使快取失效。
絕不可將某個租戶的快取結果用於其他租戶。

通訊協定的快取提示屬於不同的契約。請遵守 `ttlMs` 和
`cacheScope` 以進行探索、清單與資源操作；它們不會自動
讓任意工具結果都可快取。請以確定性的順序傳回工具清單。

限制並行數、佇列長度、承載大小、連線集區，以及下游
期限。請在適當的部署邊界使用原子速率限制器；
程序本機計數器無法在多個複本之間共享配額。

### 可觀測性與負載測試

將 stdio `stdout` 專用於 MCP 訊息。將診斷資訊傳送至 `stderr`
並使用 OpenTelemetry 進行結構化追蹤。不要記錄權杖、文件
內容或原始使用者識別碼。請使用工具
名稱和結果等基數受限的標籤，而不要將要求 ID 作為指標標籤。

記錄延遲分布 (例如 p50、p95 與 p99)、吞吐量、錯誤
率、佇列時間、記憶體、CPU 與下游飽和度。區分應用程式
錯誤與傳輸失敗。請根據明確說明的
工作負載與服務目標設定驗收門檻，而非使用未加說明的平均值。

使用有效的 MCP 要求與符合實際情況的測試資料，對實際傳輸方式進行負載測試。
測試時應包含暖機、升載、穩態負載與復原期間。確認
在並行處理、速率限制與注入故障的情況下，結果仍正確。
對自訂 `/execute` 路由進行一般 HTTP 測試，無法證明 MCP
互通性或容量。

## 連結至來源的 SDK 實作

比較不同語言的 SDK 註冊與傳輸設定時，請使用 [模組 04](../04-PracticalImplementation/README.md)
中的完整專案：

- [Python 伺服器](../../../04-PracticalImplementation/samples/python/server.py)
  與 [用戶端](../../../04-PracticalImplementation/samples/python/client.py).
- [TypeScript 伺服器](../../../04-PracticalImplementation/samples/typescript/src/index.ts).
- [JavaScript 伺服器](../../../04-PracticalImplementation/samples/javascript/index.js).
- [C# 工具](../../../04-PracticalImplementation/samples/csharp/src/Calculator/Tools/CalculatorTool.cs)
  與 [主機](../../../04-PracticalImplementation/samples/csharp/src/Calculator/Program.cs).
- [Java 應用程式](../04-PracticalImplementation/samples/java/containerapp/README.md).

這些專案各自有相依套件與驗證要求。
模組 08 的測試不會建置或認證這些專案。執行前，請查看各專案的
README，確認其目標修訂版本與設定方式。

本機 Python 範例使用與 Python 專案相同的實際 `MCPServer`, `@server.tool()`,
`Client`和 `StdioServerParameters` API。它不會
引入替代的 `ITool` 介面、虛構的工具回應類別，或
將自訂 REST 端點當成 MCP SDK API。

## 練習

首先，使用現有測試回答以下問題：

1. 任一必要查詢失敗時會發生什麼事？
2. 為什麼本機測試成功，不能證明遠端使用者已獲得授權？
3. 若工單建立回應遺失，再次建立工單是否安全？

核對答案：工作流程會失敗；範例使用固定的示範
身分，而非遠端驗證；寫入結果則未知，
因此重試前必須先進行核對。

若要選做延伸練習，可擴充文件工作流程，透過明確且
已授權的文件參照，接受 TXT、PDF
與 DOCX。先實作一種格式，再新增：

1. 具有限制輸入、有文件說明的輸出，以及不支援格式錯誤的結構描述。
2. 使用虛構測試資料，為抽取與分類撰寫單元測試。
3. 撰寫 SDK 整合測試，檢查實際的探索與結構化結果。
4. 撰寫故障測試，確保抽取失敗後不會進行摘要。
5. 設定有界的平行批次處理，並明確訂定部分失敗的處理政策。
6. 新增任何寫入功能前，另行設計冪等性與核對機制。

記錄確切的指令與觀察到的結果。明確區分已測試與
尚未測試的項目。本機測試資料無法證明正式環境的
驗證、效能或雲端部署情況。

## 摘要

聚焦且有限制的工具與明確的錯誤，能讓工作流程更容易測試。
請分別測試應用程式行為、實際 MCP 訊息與部署控制。
對於結果不確定的寫入作業，請先檢查目的地，再重試。

## 其他參考資料

- [MCP `2026-07-28` 規格][spec]
- [版本管理與相容性][versioning]
- [工具、結構描述、結果與錯誤][tools]
- [Streamable HTTP][http]
- [多輪請求][mrtr]
- [Tasks 擴充功能](https://modelcontextprotocol.io/extensions/tasks/overview)
- [已棄用的功能][deprecated]
- [Python SDK](https://github.com/modelcontextprotocol/python-sdk)
- [Microsoft Foundry 開發者社群](https://aka.ms/foundrydevs)

## 接下來

上一課： [實務實作](../04-PracticalImplementation/README.md).
選讀： [安全重試與可靠性 sidecar][sidecar] 會進一步探討
結果不確定的寫入案例，並回到本課。
下一課： [案例研究](../09-CaseStudy/README.md).

[spec]: https://modelcontextprotocol.io/specification/2026-07-28
[versioning]: https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning
[changelog]: https://modelcontextprotocol.io/specification/2026-07-28/changelog
[tools]: https://modelcontextprotocol.io/specification/2026-07-28/server/tools
[http]: https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http
[mrtr]: https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/mrtr
[auth]: https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization
[deprecated]: https://modelcontextprotocol.io/specification/2026-07-28/deprecated
[sqlite]: https://docs.python.org/3.13/library/sqlite3.html#sqlite3-placeholders
[sidecar]: ./reliability-sidecars/README.md

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
此文件已使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們努力追求準確性，但請注意自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應視為權威來源。對於關鍵資訊，建議採用專業人工翻譯。我們不對因使用此翻譯所產生的任何誤解或誤譯承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->