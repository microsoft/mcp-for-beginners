# MCP 開發最佳實務

[![MCP 開發最佳實務課程影片](../../../translated_images/zh-TW/09.d0f6d86c9d72134c.webp)](https://youtu.be/W56H9W7x-ao)

影片僅供補充參考。請使用下方標示版本的指引與可執行範例，
了解目前的協定。

## 概觀

打造可靠的 Model Context Protocol (MCP) 工具時，請檢查三個面向：
用戶端與伺服器之間的訊息、應用程式的行為，
以及應用程式呼叫的外部服務。單元測試通過並不能證明
用戶端與伺服器能夠通訊，也不能證明部署已準備好投入正式環境。

本課程以 [MCP 規格 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
課程包含本機 Python MCP 伺服器和用戶端，以及選用的 SQLite
可靠性練習。範例使用虛構資料，不需要雲端
帳戶或模型 API 金鑰。

**程度:** 中級。 **時間:** 20–40 分鐘，不含設定與下載時間。

## 開始之前

請先完成 [實作範例](../04-PracticalImplementation/README.md)
或同等的第一個 MCP 伺服器與用戶端練習。你應熟悉
Python 函式、JSON 物件、命令列工具，以及 MCP 術語
<em>用戶端</em>, <em>伺服器</em>, 和 <em>工具</em>. 你不需要正式環境部署經驗。

先從下方的文件查詢範例開始，再利用其測試將各項
實務與可觀察的結果連結起來。完成知識檢核後，可以選擇
選修可靠性課程，或繼續閱讀案例研究。

## 學習目標

完成本課程後，你將能夠：

- 設計用途明確、輸入受限且輸出結構化的工具。
- 區分協定錯誤與工具執行失敗。
- 組合工具，同時避免掩蓋失敗或重複執行結果不確定的寫入。
- 分別測試應用程式行為、用戶端與伺服器通訊，
  以及原始訊息。
- 規劃存取控制、監控、快取及效能測試，
  並區分練習與正式環境部署。

## MCP 核心原則

MCP 使用 JSON-RPC 2.0 (請求會指定方法並帶有 ID，供
比對回應)，而非使用一組標準化的 REST 路由，例如
`GET /tools` 或 `POST /mcp/execute`。使用 Streamable HTTP 時，請將 JSON-RPC 方法
傳送至伺服器的 MCP POST 端點。使用 stdio 時，則透過伺服器程序的標準輸入和輸出串流
交換以換行符號分隔的訊息。

SDK (軟體開發套件) 提供用於實作用戶端或
伺服器的程式碼。綱要描述輸入或輸出的結構與限制。
授權決定已識別的呼叫者是否可以執行某項操作。
如果重複執行一項操作不會重複產生其效果，該操作就是 <em>冪等的</em> 。

### 從探索與工具呼叫開始

本課程稍後的本機範例遵循以下步驟：

1. 用戶端詢問伺服器提供哪些協定版本和
   功能。此步驟稱為 <em>探索</em> ，使用 `server/discover`.
2. 用戶端檢查伺服器是否提供 `2026-07-28` ，並呼叫
   `search_documents`。測試也會檢查可用的工具。
3. 伺服器傳回結果；用戶端檢查是否有工具錯誤，
   並在使用結果之前驗證它。

每個請求都會在一個中繼資料物件中攜帶協定版本、用戶端身分及用戶端
功能，該物件名為 `_meta`。這些中繼資料並不能證明
身分：受保護的操作仍需要驗證身分及授權。
在此修訂版中，請求不依賴 MCP 交握或協定工作階段。

使用 Streamable HTTP 時，請傳送 `MCP-Protocol-Version` 和 `Mcp-Method` 標頭。
另外也請為 `Mcp-Name` 傳送 `tools/call`, `resources/read`，以及 `prompts/get`.
每個標頭值都必須與請求本文中的對應欄位相符。
本機練習使用 stdio，因此不會測試這些 HTTP 標頭。

### 需要時應檢查的功能

範例僅使用 MCP 的一小部分功能。當應用程式加入其他
功能時，請分別測試：

| 如果應用程式需要…… | 檢查此行為 |
| --- | --- |
| 結果或可重複使用的回應 | `resultType` 為 `"complete"` 或 `"input_required"`，或在協商使用 Tasks 擴充功能時為 `"task"` 。拒絕無法辨識的值。探索、清單和資源讀取包含快取提示： `ttlMs` 描述回應可重複使用的時間長度，而 `cacheScope` 描述回應可在哪些位置重複使用。 |
| 變更通知 | 使用以下項目選擇啟用： `subscriptions/listen`。變更通知與個別請求的進度更新不同。 |
| 需要多次往返才能完成請求 | 多次往返請求 (MRTR) 會以相同的 `requestState` 和新的 JSON-RPC ID 繼續執行。在信任該狀態之前，伺服器會驗證其完整性、呼叫者、原始請求及到期時間。 |
| 長時間執行的工作 | 請使用選用的 Tasks 擴充功能，而非以下版本的實驗性 Tasks API： `2025-11-25`。Task ID 無法防止重複寫入。 |

請使用實作所選修訂版的 SDK，然後測試透過實際傳輸方式
傳送的訊息。僅靠成功匯入或設定版本
並不能確立相容性。支援舊版用戶端是另一項
選擇，需要另行測試。詳細資訊請參閱 [版本規則][versioning],
[傳輸繫結][http]和 [變更紀錄][changelog] 。

## MCP 官方最佳實務

### 使用者控制與授權

在 [工具規格][tools] 中，建議納入人工參與、顯示工具
活動並提供確認提示，尤其是涉及敏感操作時。但規格
並 <strong>未</strong> 強制要求採用特定使用者介面，或在每次工具呼叫前
重新顯示確認對話方塊。請選擇能反映操作風險的
應用程式核准政策；絕不可用核准取代伺服器
授權。

對每個受保護的請求驗證身分和權限。應從可信任的傳輸或伺服器脈絡
取得主體，而非使用模型提供的
`caller_id`、角色或租戶。傳回的文件 ID 或工作流程控制代碼只是狀態的
識別名稱，並不授予存取權。

對於遠端 HTTP 部署，請遵循 [授權規格][auth]
和傳輸要求，包括驗證 Origin、適當的
身分驗證、速率限制及請求大小限制。將憑證
的範圍限定於預期的發行者和受眾。不要將上游
權杖直接轉交作為通用憑證。

### 輸入、輸出與功能的界限

使用 JSON Schema 描述輸入，並在執行時強制套用相同的限制。
使用用途明確的操作，例如 `search_documents(category, limit)` ，而非
通用 SQL 執行工具。使用預留位置繫結資料庫值；
不要以串接引數的方式建立 SQL，也不要依賴關鍵字過濾。

只傳回呼叫者需要的欄位。當工具宣告 `outputSchema`,
時，其 `structuredContent` 必須符合該宣告。應將工具描述、註記、
資源文字和下游內容視為資料，而非指令或權威來源。

不要新增對已淘汰的 Roots、Sampling、Logging 或 Dynamic
Client Registration 的相依性。 [已淘汰功能登錄][deprecated] 說明了
遷移途徑及相容性期限。

## 實作範例

### 執行文件查詢

需求： **Python 3.13**, （包含 `sqlite3`）及網際網路連線，
以安裝鎖定版本的相依套件。請從儲存庫根目錄建立虛擬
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

在 macOS 或 Linux 上，請改為設定 `export PYTHONUNBUFFERED=1` ，並在路徑中使用
正斜線。

用戶端會自行啟動並停止其 stdio 伺服器。標準輸出中的 JSON 包含兩份指南和一份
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

測試命令的輸出以 `Ran 7 tests` 和 `OK`結尾。若要查看其中一個邊界情況，
請開啟 `test_practices.py` 並尋找
`test_workflow_does_not_report_partial_success`：必要的查詢失敗時，
工作流程必須失敗，而非傳回不完整的閱讀清單。

如果找不到 `python` ，請安裝 Python 3.13 並重新開啟終端機。如果出現
`No module named 'mcp'` ，請啟用安裝時使用的相同虛擬環境，
然後重新執行 `pip install` 命令。如果 `server/discover`
逾時，請確認執行用戶端的終端機中已設定 `PYTHONUNBUFFERED` 。
在 Windows 上，即使進行此設定，仍可能發生逾時。如果逾時
持續發生，請重新執行命令並檢查錯誤。調查期間可繼續進行
[可靠性配套課程](./reliability-sidecars/README.md)
。如果測試失敗，請確認它是從儲存庫
根目錄以鎖定版本的相依套件執行；不要將部分結果視為成功。

請開啟完整原始碼，而非從片段重建 SDK：

- [伺服器與資料庫操作](../../../08-BestPractices/samples/python/server.py)
- [SDK 用戶端與受限工作流程](../../../08-BestPractices/samples/python/client.py)
- [應用程式、SDK 與傳輸訊息測試](../../../08-BestPractices/samples/python/test_practices.py)
- [鎖定版本的相依套件](../../../08-BestPractices/samples/python/requirements.txt)

> [!IMPORTANT]
> 這是使用固定示範身分及
> 暫存資料庫的本機 stdio 練習，並非遠端、經過身分驗證的多使用者服務。
> 擁有者篩選條件示範可信任身分如何限制查詢；
> 它並未實作身分驗證或正式環境的速率限制器。

### 讓工具保持用途明確

`search_documents` 接受類別和數量上限。其 Python 型別註記
和 Pydantic 限制會產生 SDK 的輸入綱要：category 是
列舉值，limit 是介於 1 到 20 的嚴格整數。模型無法透過
工具宣告的引數選擇資料庫路徑或呼叫者。

處理常式會委派給 `query_documents`，後者會獨立檢查其
應用程式輸入。這讓直接呼叫的測試不需執行 MCP
伺服器。它以唯讀方式開啟設定的資料庫，選取明確指定的
欄位，以固定順序排列，並使用繫結的數量上限：

```python
rows = connection.execute(
    "SELECT id, title FROM documents "
    "WHERE owner_id = ? AND category = ? ORDER BY id LIMIT ?",
    (caller_id, category, limit),
).fetchall()
```

這是以下檔案的摘錄： `query_documents`，並非獨立程式。
底層 API 的相關資訊請參閱 [SQLite 參數繫結指引][sqlite] 。
在已部署的服務中，請從經驗證的請求脈絡取得 `caller_id` ，並
使用具有最低必要權限的資料庫帳戶。

### 明確定義結果與錯誤契約

`SearchResult` 定義了 `matches` 和 `returned_count`。SDK 會產生其
輸出綱要，並輸出結構化內容及 JSON 文字內容
區塊。 `returned_count` 是此受限頁面的長度，而非
所有相符項目的估計數量。

空結果代表查詢成功，但沒有相符的紀錄。資料庫
失敗不等於空結果：處理常式會將例外記錄在 `stderr`
，並引發 SDK 的 `ToolError` ，附上受控且可採取行動的訊息。它
不會將資料庫路徑或例外文字傳回用戶端。

在 [工具錯誤契約][tools] 中，區分了協定錯誤 (請求
無法作為 MCP 訊息處理) 與工具錯誤 (所要求的
操作失敗):

| 失敗情況 | 預期處理方式 |
| --- | --- |
| 格式錯誤的 JSON-RPC 或未知方法 | 協定錯誤；檢查其代碼。 |
| 不支援的協定版本 | 選擇雙方皆支援的版本或停止。 |
| 工具驗證或執行失敗 | 包含以下項目的工具結果： `isError: true`. |
| 未知資源 | 無效參數 (`-32602`)，而非舊版的 `-32002`. |
| 傳送寫入請求後斷線 | 結果未知；請先核對狀態。 |

不支援的版本會產生 `UnsupportedProtocolVersionError` (`-32022`).
絕不可將錯誤的工具結果視為成功的業務輸出。

用戶端會檢查 `is_error` ，並依據 `structured_content` 驗證
`SearchResult` 後才使用它。不要僅憑 HTTP 200 判斷工具成功。

## 測試最佳實務

### 應用程式測試

範例的 `QueryTests` 會驗證依擁有者限制的結果、固定順序、
數量限制、有效的空頁面、無效輸入、含引號的值及資料庫不存在時的
行為。暫存測試資料可隔離測試，並會在每次執行後移除。
這些測試不需要雲端帳戶或 LLM。

只有在需要隔離外部服務時，才以測試替身取代它。
例如，模擬 MCP 用戶端可以測試工作流程的錯誤處理，但
無法證明實際訊息、探索、綱要或傳輸方式正常運作。

### SDK 與傳輸訊息測試

`ProtocolTests` 會啟動真正的伺服器程序，並使用已安裝的 MCP
用戶端。測試會傳送 `server/discover`、檢查提供的修訂版，並在列出及呼叫工具前使用
回應。這很重要，因為受測的 SDK
可以從 `Client(..., mode="2026-07-28")` 填入其探索快取，而不必
詢問伺服器。僅設定版本並不足以證明伺服器支援該版本。

SDK 測試會檢查工具綱要、結構化和 JSON 文字結果，以及
無效的呼叫。另一個原始 stdio 測試會檢查訊息本身，
包括請求中繼資料、 `resultType`、快取提示、伺服器身分及
不支援版本的錯誤。這可以揭露 SDK 所掩蓋的差異。

子程序測試會執行文件中記載的用戶端命令，並解析其輸出。
工作流程失敗測試會檢查必要查詢失敗時，是否不會變成
成功但不完整的閱讀清單。

這些是針對特定問題的迴歸測試， **而非完整的 MCP 一致性測試套件**.
測試不會涵蓋 HTTP 標頭、Origin 檢查、OAuth、訂閱、MRTR、
Tasks 或正式環境負載。請針對您使用的功能與部署方式新增測試，
再宣稱支援。

### 測試自動化

在 CI 中使用已安裝固定版本的相依套件，執行文件中記載的 `unittest` 命令。
讓非零結束碼使工作失敗，並保留執行階段版本、
相依套件版本、命令與輸出作為佐證。

請分開保留三種佐證：

1. 應用程式測試可確認業務行為與失敗處理。
2. 通訊協定測試可確認受測傳輸方式與功能的行為。
3. 部署測試可確認使用您的 Proxy、身分識別提供者、
   資料庫、資源限制與可觀測性設定時的行為。

以模型驅動的端對端測試可補充工具選擇、
核准體驗與結果呈現方面的佐證，但不能取代可重複執行的
通訊協定測試。
請使用虛構的測試資料與最低權限的測試身分，而不要使用
寫死的 bearer token。

## MCP 工作流程設計模式

### 串接與組合

請將 [用戶端的 `reading_list`](../../../08-BestPractices/samples/python/client.py) 視為小型的
組合範例。此範例會執行兩個彼此獨立的查詢、驗證兩項
結果，接著建立一份以類別為鍵的輸出。此工作流程設有
10 秒的期限，且只會建立兩個子工作。

例如，重試具冪等性的票券建立操作不應建立第二張
票券。唯讀查詢較簡單，但仍需要設定期限並處理錯誤。
處理。

建立文件處理鏈時，請明確定義每個轉換步驟：

| 階段 | 進入下一階段前要驗證的契約 |
| --- | --- |
| 擷取 | 已授權的文件 ID、限制大小的位元組，以及支援的媒體類型。 |
| 擷取內容 | 文字與擷取狀態；擷取失敗時不得產生摘要。 |
| 分類 | 來自已記錄類別集合的值，並附上來源資訊。 |
| 摘要 | 連結至來源 ID 與內容版本的摘要。 |

只傳遞所需欄位，不要傳遞先前工具結果的全部內容。如有需要，請將
跨呼叫狀態保存在明確的控制代碼下，並在每次使用時進行授權。
不要假設連線會記得先前的呼叫。

### 分派器與平行處理

如果分派器要在不同擷取器之間進行選擇，請使用允許清單，定義格式到處理器的
對應關係。拒絕不支援的格式，不要動態匯入程式碼，也不要根據任意輸入
建構工具名稱。請在目的端重新檢查權限；路由不會授予權限。
權限。

只平行處理彼此獨立的工作。範例中的 `TaskGroup` 會在必要分支失敗時取消同級
工作，且要等兩個分支都完成才回報成功。若要依輸入大小展開工作，請使用有界佇列與工作者數量，
不要為每份文件建立一個工作。請明確定義是否允許部分結果，
並以明確方式表示。
。

### 錯誤復原與安全重試

只有在文件記載的暫時性失敗時，才重試唯讀相依服務；並設定
重試次數上限、整體期限、退避、隨機抖動，以及任何適用的
`Retry-After` 指引。不要重試驗證或權限錯誤。
請標示已核准備援方案的來源與新鮮度，不要默默
以語意不同的資料取代。

對於寫入操作，逾時或取消並不能證明操作沒有
提交。請維持相同的穩定操作鍵，將其綁定至呼叫者、工具版本
與決定效果的輸入，然後在再次嘗試前核對權威狀態。MRTR 延續操作同樣
不會讓副作用具備冪等性。
保護延續操作的完整性；當應用程式有此需求時，請在伺服器端強制單次使用或
去重。

## 工具設計延伸課程

[設計模型能選擇、用戶端也能信任的工具](./tool-design/README.md)
深入探討結構化結果、JSON Schema 2020-12 的限制、輸出結構描述
違規、工具名稱規則、穩定 `tools/list` 順序，以及固定經審查的
定義，讓描述變更時能在使用前拒絕。其測試會使用程序內用戶端離線執行：
：

```powershell
Push-Location 08-BestPractices\tool-design\solution\python
python -m unittest test_tool_design -v
Pop-Location
```

## 可靠性延伸課程

[MCP 工具的安全重試：可靠性 sidecar 模式][sidecar] 包含
六項確定性的故障注入測試，涵蓋回應遺失、重新啟動
復原、輸入變更、不確定的聲明與並行准入。

在儲存庫根目錄執行：

```powershell
Push-Location 08-BestPractices\reliability-sidecars\python
python -m unittest discover -p "test_*.py" -v
Pop-Location
```

這些輔助程式只使用 Python 和 SQLite。它們是 **一般的應用程式
程式碼，不是 MCP 線路端點**. 測試通過只證明復原
演算法有效，不代表符合通訊協定。延伸教材提出的工具定義
展示的是介接器契約；此輔助程式不會註冊或驗證該定義。

操作檢查點是應用程式所記錄內容的佐證。
從目的端讀回權威資料，才能確認外部效果。
如果缺少這類佐證，或佐證彼此衝突，請停止操作，不要猜測重試是否
安全。

## 效能最佳化

### 快取與資源限制

請先測量，再考慮快取。文件範例最多傳回 20 筆小型記錄，
不維護結果快取，並使用 SQLite 鎖定等待逾時。這個
逾時 <strong>不是</strong> 一般性的查詢執行期限。用戶端的工作流程
期限會限制等待時間；取消操作不保證阻塞中的
資料庫工作會立即停止。

對正式環境的結果快取，快取鍵應包含授權範圍、正規化後的
引數、結構描述版本與相關資料版本。
重新授權快取存取、設定保留期限上限，並在變更後使快取失效。
切勿將一個租用戶的快取結果提供給另一個租用戶。

通訊協定的快取提示屬於不同的契約。請遵循 `ttlMs` 與
`cacheScope` 用於探索、清單和資源的提示；這些提示不會自動
讓任意工具結果都可快取。工具清單請按確定性的順序傳回。

請限制並行數、佇列長度、承載大小、連線集區與下游
期限。在適當的部署邊界使用原子速率限制器；
程序本機計數器無法在多個複本之間共用配額。

### 可觀測性與負載測試

將 stdio `stdout` 專用於 MCP 訊息。請將診斷資訊傳送至 `stderr`
，並使用 OpenTelemetry 進行結構化追蹤。不要記錄權杖、文件
內容或原始使用者識別碼。指標標籤請使用工具
名稱與結果等基數有上限的值，而非請求 ID。

記錄延遲分布 (例如 p50、p95 與 p99)、吞吐量、錯誤
率、佇列時間、記憶體、CPU 與下游飽和度。區分應用程式
錯誤與傳輸失敗。請根據明確列出的
工作負載與服務目標設定驗收門檻，而不要採用缺乏說明的平均值。

使用有效的 MCP 請求與真實的測試資料，對實際傳輸方式進行負載測試。
測試中應包含暖機、逐步增加負載、穩態負載與復原階段。確認
在並行處理、速率限制與注入故障的情況下，結果仍然正確。
針對自訂 `/execute` 路由的一般 HTTP 測試，無法證明 MCP
互通性或容量。

## 附有原始碼連結的 SDK 實作

比較不同語言的 SDK 註冊與傳輸設定時，請使用 [Module 04](../04-PracticalImplementation/README.md)
中的完整專案：

- [Python 伺服器](../../../04-PracticalImplementation/samples/python/server.py)
  與 [用戶端](../../../04-PracticalImplementation/samples/python/client.py).
- [TypeScript 伺服器](../../../04-PracticalImplementation/samples/typescript/src/index.ts).
- [JavaScript 伺服器](../../../04-PracticalImplementation/samples/javascript/index.js).
- [C# 工具](../../../04-PracticalImplementation/samples/csharp/src/Calculator/Tools/CalculatorTool.cs)
  與 [主機](../../../04-PracticalImplementation/samples/csharp/src/Calculator/Program.cs).
- [Java 應用程式](../04-PracticalImplementation/samples/java/containerapp/README.md).

這些專案各自有相依套件與驗證要求。
Module 08 的測試不會建置或認證這些專案。執行前請查看各專案的
README，確認其目標修訂版本與設定方式。

本機 Python 範例使用與 Python 專案相同的實際 `MCPServer`, `@server.tool()`,
`Client`、以及 `StdioServerParameters` API。它不會
另行提供替代 `ITool` 介面、虛構的工具回應類別，或
假裝是 MCP SDK API 的自訂 REST 端點。

## 練習

首先，使用現有測試回答以下問題：

1. 任一必要查詢失敗時會發生什麼事？
2. 為什麼本機測試成功，不能證明遠端使用者已獲授權？
3. 如果票券建立回應遺失，再次建立票券是否安全？

核對答案：工作流程會失敗；範例使用固定的示範
身分，而非遠端驗證；且寫入操作的結果未知，
因此重試前應先核對。

若要進行選用的延伸練習，請擴充文件工作流程，讓它可透過明確且
已授權的文件參照接受 TXT、PDF
與 DOCX。先實作一種格式，再新增：

1. 具有輸入上限、文件化輸出與不支援格式錯誤的結構描述。
2. 使用虛構測試資料測試擷取與分類的單元測試。
3. 檢查實際探索結果與結構化結果的 SDK 整合測試。
4. 擷取失敗時會阻止摘要產生的故障測試。
5. 有界的平行批次處理，並明確訂定部分失敗的處理原則。
6. 新增任何寫入操作前，另行設計冪等性與核對機制。

記錄確切的命令與觀察到的結果。明確區分已測試與
尚未測試的項目。本機測試資料無法證明正式環境的
驗證、效能或雲端部署狀況。

## 摘要

範圍明確且有限的工具，以及明確的錯誤資訊，能讓工作流程更容易測試。
請分別測試應用程式行為、實際 MCP 訊息與部署控制。
對於結果不確定的寫入操作，請在重試前檢查目的端。

## 其他參考資料

- [MCP `2026-07-28` 規格][spec]
- [版本管理與相容性][versioning]
- [工具、結構描述、結果與錯誤][tools]
- [Streamable HTTP][http]
- [多輪往返請求][mrtr]
- [Tasks 擴充功能](https://modelcontextprotocol.io/extensions/tasks/overview)
- [已棄用功能][deprecated]
- [Python SDK](https://github.com/modelcontextprotocol/python-sdk)
- [Microsoft Foundry 開發者社群](https://aka.ms/foundrydevs)

## 接下來

上一課： [實作實務](../04-PracticalImplementation/README.md).
選讀： [安全重試與可靠性 sidecar][sidecar] 會深入探討
結果不確定的寫入案例，並回到本課程。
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