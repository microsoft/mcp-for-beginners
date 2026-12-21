# MCP 開發最佳實務

[![MCP 開發最佳實務課程影片](../../../translated_images/zh-HK/09.d0f6d86c9d72134c.webp)](https://youtu.be/W56H9W7x-ao)

影片是補充教材。有關目前的協定，請參考下方
針對特定版本的指引和可執行範例。

## 概覽

建立可靠的 Model Context Protocol (MCP) 工具時，請檢查三方面：
用戶端與伺服器之間的訊息、應用程式的行為，以及
它呼叫的外部服務。單元測試通過本身不足以證明
用戶端和伺服器能夠通訊，或部署已可用於正式環境。

本課程針對 [MCP 規格 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
內容包括本機 Python MCP 伺服器和用戶端，以及選做的 SQLite
可靠性練習。範例使用虛構資料，毋須雲端
帳戶或模型 API 金鑰。

**程度:** 中級。 **時間:** 20–40 分鐘，不包括設定和下載時間。

## 開始之前

請先完成 [實際實作](../04-PracticalImplementation/README.md)
或同等的首個 MCP 伺服器和用戶端練習。你應熟悉
Python 函式、JSON 物件、命令列工具，以及 MCP 術語
<em>用戶端</em>, <em>伺服器</em>, 和 <em>工具</em>. 你毋須具備正式環境部署經驗。

先從下方的文件查找範例開始，然後利用其測試將每項
實務與可觀察的結果連繫起來。完成知識測驗後，選擇
選修的可靠性課程，或繼續閱讀個案研究。

## 學習目標

完成本課程後，你將能夠：

- 設計用途明確、輸入有界限且輸出結構化的工具。
- 區分協定錯誤和工具執行失敗。
- 組合工具時不隱藏失敗，也不重複結果未明的寫入操作。
- 分別測試應用程式行為、用戶端與伺服器通訊，
  以及原始訊息。
- 規劃存取控制、監察、快取和效能測試，同時
  不會將練習與正式環境部署混為一談。

## MCP 核心原則

MCP 使用 JSON-RPC 2.0 (請求會指定方法，並帶有 ID 以配對
回應)，而非使用標準化的 REST 路由集合，例如
`GET /tools` 或 `POST /mcp/execute`。使用 Streamable HTTP 時，請將 JSON-RPC 方法
傳送至伺服器的 MCP POST 端點。使用 stdio 時，則透過伺服器程序的標準輸入及輸出串流
交換以換行符分隔的訊息。

SDK (軟件開發工具包) 提供用於實作用戶端或
伺服器的程式碼。Schema 描述輸入或輸出的結構和限制。
授權決定已識別的呼叫者是否可以執行某項操作。
如果重複執行一項操作不會重複產生其效果，該操作就是 <em>冪等的</em> 。

### 從探索及工具呼叫開始

本課程後面的本機範例會遵循以下步驟：

1. 用戶端向伺服器查詢其提供的協定版本
   和功能。這個步驟稱為 <em>探索</em> ，並使用 `server/discover`.
2. 用戶端檢查伺服器是否提供 `2026-07-28` ，並呼叫
   `search_documents`。測試亦會檢查可用的工具。
3. 伺服器傳回結果；用戶端會檢查是否有工具錯誤，
   並在使用結果前驗證結果。

每個請求都會在一個名為
的中繼資料物件中攜帶協定版本、用戶端身分和用戶端 `_meta`功能。這些中繼資料並非
身分證明：受保護的操作仍然需要驗證及授權。
在此版本中，請求不依賴 MCP 握手或協定工作階段。

使用 Streamable HTTP 時，請傳送 `MCP-Protocol-Version` 和 `Mcp-Method` 標頭。
亦請傳送 `Mcp-Name` ，其值為 `tools/call`, `resources/read`，以及 `prompts/get`.
每個標頭值都必須與請求內文中的對應欄位一致。
本機練習使用 stdio，因此不會測試這些 HTTP 標頭。

### 有需要時須檢查的功能

範例只使用 MCP 的一小部分功能。當你的應用程式加入其他
功能時，請分別測試：

| 如果你的應用程式需要…… | 請檢查以下行為 |
| --- | --- |
| 結果或可重用的回應 | `resultType` 為 `"complete"` 或 `"input_required"`；若已協商使用 Tasks 擴充功能，則可為 `"task"` 。拒絕不認得的值。探索、清單和資源讀取均包含快取提示： `ttlMs` 描述回應可以重用多久，而 `cacheScope` 描述回應可以在何處重用。 |
| 變更通知 | 使用以下項目選擇啟用： `subscriptions/listen`。變更通知與個別請求的進度更新是分開的。 |
| 需要多次交換才能完成請求 | 多次往返請求 (MRTR) 會以相同的 `requestState` 和新的 JSON-RPC ID 繼續。在信任該狀態之前，伺服器會驗證其完整性、呼叫者、原始請求及有效期限。 |
| 長時間執行的工作 | 請使用選用的 Tasks 擴充功能，而非以下版本的實驗性 Tasks API： `2025-11-25`。Task ID 無法防止重複寫入。 |

請使用實作所選版本的 SDK，然後測試透過實際傳輸方式
傳送的訊息。成功匯入或設定版本本身
並不能確立相容性。支援較舊的用戶端是另一項
需要獨立測試的選擇。詳情請參閱 [版本規則][versioning],
[傳輸綁定][http]及 [變更記錄][changelog] 。

## 官方 MCP 最佳實務

### 使用者控制與授權

根據 [工具規格][tools] 的建議，應讓人員參與決策、讓工具
活動可見，並提供確認提示，尤其是涉及敏感操作時。規格
並 <strong>沒有</strong> 強制規定使用某種特定介面，也沒有要求每次呼叫工具前
都顯示新的確認對話方塊。選擇應用程式的核准政策時，應
考慮操作風險；切勿以核准取代伺服器
授權。

對每個受保護的請求驗證身分和權限。主體身分應來自
可信的傳輸或伺服器情境，而非模型提供的
`caller_id`、角色或租戶。傳回的文件 ID 或工作流程控制代碼只用於識別
狀態，並不授予存取權。

對於遠端 HTTP 部署，請遵循 [授權規格][auth]
及傳輸要求，包括 Origin 驗證、適當的
身分驗證、速率限制和請求大小限制。憑證的範圍應
限定於預期的發行者和對象。不要將上游
權杖透傳為通用憑證。

### 輸入、輸出和功能界限

使用 JSON Schema 描述輸入，並在執行時強制套用相同限制。
使用用途狹窄的操作，例如 `search_documents(category, limit)` ，而非
通用 SQL 執行工具。使用預留位置綁定資料庫值；
不要透過串接參數建立 SQL，也不要依賴關鍵字過濾。

只傳回呼叫者需要的欄位。當工具宣告了 `outputSchema`,
時，其 `structuredContent` 必須符合該規格。應將工具描述、註解、
資源文字及下游內容視為資料，而非指令或權威依據。

不要新增對已棄用的 Roots、Sampling、Logging 或 Dynamic
Client Registration 的依賴。 [已棄用功能登記冊][deprecated] 說明了
遷移途徑和相容期。

## 實際實作範例

### 執行文件查找

要求： **Python 3.13**, 包括 `sqlite3`，以及用於
安裝固定版本依賴套件的互聯網連線。在儲存庫根目錄中建立虛擬
環境並啟用：

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

在 macOS 或 Linux 上，請改用 `python3 -m venv .venv` 及
`source .venv/bin/activate` 。然後在儲存庫根目錄執行以下指令。
該環境變數會令用戶端及其伺服器子程序的 Python 標準串流
不使用緩衝：

```powershell
$env:PYTHONUNBUFFERED = "1"
python -m pip install -r 08-BestPractices\samples\python\requirements.txt
python 08-BestPractices\samples\python\client.py
python -m unittest discover -s 08-BestPractices\samples\python -p "test_*.py" -v
```

在 macOS 或 Linux 上，請改為設定 `export PYTHONUNBUFFERED=1` ，並在路徑中使用
正斜線。

用戶端會自行啟動和停止其 stdio 伺服器。標準輸出上的 JSON 包含兩份指南和一份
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

測試指令的輸出以 `Ran 7 tests` 及 `OK`結尾。要檢視其中一個邊界，
請開啟 `test_practices.py` 並尋找
`test_workflow_does_not_report_partial_success`：必要的查找若失敗，必須
令工作流程失敗，而非傳回不完整的閱讀清單。

如果找不到 `python` ，請安裝 Python 3.13 並重新開啟終端機。如果出現
`No module named 'mcp'` ，請啟用安裝時使用的同一個虛擬環境，
然後重新執行 `pip install` 指令。如果 `server/discover`
逾時，請確認執行 `PYTHONUNBUFFERED` 用戶端的終端機已設定
。在 Windows 上，即使有此設定仍可能逾時。如果
持續逾時，請重新執行指令並檢查錯誤。你可以在調查期間繼續學習
[可靠性補充課程](./reliability-sidecars/README.md)
。如果測試失敗，請確認它是在儲存庫
根目錄中使用固定版本的依賴套件執行；不要將部分結果視為成功。

請開啟完整原始碼，而非根據片段重建 SDK：

- [伺服器與資料庫操作](../../../08-BestPractices/samples/python/server.py)
- [SDK 用戶端與有界限的工作流程](../../../08-BestPractices/samples/python/client.py)
- [應用程式、SDK 和傳輸訊息測試](../../../08-BestPractices/samples/python/test_practices.py)
- [固定版本的依賴套件](../../../08-BestPractices/samples/python/requirements.txt)

> [!IMPORTANT]
> 這是使用固定示範身分及
> 臨時資料庫的本機 stdio 練習，並非遠端、經身分驗證的多使用者服務。
> 擁有者篩選條件示範可信身分如何限制查詢；
> 它並未實作身分驗證或正式環境的速率限制器。

### 保持工具用途明確

`search_documents` 接受類別和數量上限。其 Python 類型註解
及 Pydantic 限制條件會產生 SDK 的輸入 schema：類別是
列舉值，而數量上限是 1 至 20 的嚴格整數。模型不能透過
工具宣告的參數選擇資料庫路徑或呼叫者。

處理函式將工作交給 `query_documents`，後者會獨立檢查其
應用程式輸入，令直接呼叫毋須執行 MCP
伺服器亦可測試。它以唯讀方式開啟已設定的資料庫，並以確定的順序選取明確指定的
欄位，同時使用綁定的數量上限：

```python
rows = connection.execute(
    "SELECT id, title FROM documents "
    "WHERE owner_id = ? AND category = ? ORDER BY id LIMIT ?",
    (caller_id, category, limit),
).fetchall()
```

這是摘錄自 `query_documents`的片段，並非獨立程式。
有關底層 API，請參閱 [SQLite 參數綁定指引][sqlite] 。
在已部署的服務中，應從經驗證的請求情境取得 `caller_id` ，並
使用只具備所需最低權限的資料庫帳戶。

### 明確定義結果和錯誤契約

`SearchResult` 定義了 `matches` 和 `returned_count`。SDK 會產生其
輸出 schema，並同時輸出結構化內容和 JSON 文字內容
區塊。 `returned_count` 是此有界限頁面的長度，而非
所有符合項目的估計數量。

空結果代表查詢成功，但沒有符合的記錄。資料庫
故障並非空結果：處理函式會在 `stderr`
記錄例外，並引發 SDK 的 `ToolError` ，附上受控且可供採取行動的訊息。它
不會向用戶端傳回資料庫路徑或例外文字。

根據 [工具錯誤契約][tools] ，協定錯誤 (請求
無法作為 MCP 訊息處理) 有別於工具錯誤 (所請求的
操作失敗):

| 失敗情況 | 預期處理方式 |
| --- | --- |
| 格式錯誤的 JSON-RPC 或未知方法 | 協定錯誤；檢查其錯誤碼。 |
| 不支援的協定版本 | 選擇雙方均支援的版本，或停止操作。 |
| 工具驗證或執行失敗 | 包含以下內容的工具結果： `isError: true`. |
| 未知資源 | Invalid Params (`-32602`)，而非較舊的 `-32002`. |
| 傳送寫入請求後連線中斷 | 結果未知；先核對實際狀態。 |

不支援的版本會產生 `UnsupportedProtocolVersionError` (`-32022`).
切勿將包含錯誤的工具結果視為成功的業務輸出。

用戶端會檢查 `is_error` ，並根據 `structured_content` 驗證
`SearchResult` ，然後才使用。不要僅憑 HTTP 200 推斷工具已成功執行。

## 測試最佳實務

### 應用程式測試

範例的 `QueryTests` 會驗證以擁有者為範圍的結果、確定的順序、
數量上限、有效的空白頁面、無效輸入、帶引號的值，以及資料庫缺失時
的行為。臨時測試資料會隔離測試，並在每次執行後移除。
這些測試毋須雲端帳戶或 LLM。

只在需要隔離外部服務時，才以測試替身取代
該服務。例如，模擬 MCP 用戶端可以測試工作流程的錯誤處理，
但無法證明實際訊息、探索、schema 或傳輸方式運作正常。

### SDK 和傳輸訊息測試

`ProtocolTests` 會啟動真正的伺服器程序，並使用已安裝的 MCP
用戶端。測試會傳送 `server/discover`、檢查提供的版本，並在列出和呼叫工具之前使用
回應。這一點很重要，因為受測 SDK
可以從 `Client(..., mode="2026-07-28")` 填充其探索快取，而毋須
查詢伺服器。單靠版本設定不足以證明伺服器支援該版本。

SDK 測試會檢查工具 schema、結構化和 JSON 文字結果，以及
無效呼叫。另一項獨立的原始 stdio 測試會檢視訊息本身，
包括請求中繼資料、 `resultType`、快取提示、伺服器身分，以及
不支援版本的錯誤。這可揭示被 SDK 隱藏的差異。

子程序測試會執行文件所述的用戶端指令，並解析其輸出。
工作流程失敗測試會檢查必要查詢失敗時，不會變成
成功但不完整的閱讀清單。

這些是針對特定問題的回歸測試， **並非完整的 MCP 相容性測試套件**.
它們不會測試 HTTP 標頭、Origin 檢查、OAuth、訂閱、MRTR、
Tasks 或正式環境負載。請先為你使用的功能和部署方式加入測試，
再聲稱支援相關功能。

### 測試自動化

在 CI 中執行文件所述的 `unittest` 指令，並安裝已鎖定版本的相依項目
。讓非零結束代碼令工作失敗，並保留執行階段版本、
相依項目版本、指令及輸出作為證據。

請將以下三類證據分開：

1. 應用程式測試用以確立業務行為及失敗處理方式。
2. 協定測試用以確立已測試的傳輸方式及功能行為。
3. 部署測試用以確立系統在你的 Proxy、身分識別提供者、
   資料庫、資源限制及可觀測性設定下的行為。

由模型驅動的端對端測試，可增加有關工具選擇、
核准體驗及結果呈現的證據，但不能取代可重複執行的
協定測試。
請使用虛構測試資料及最低權限的測試身分，而非
硬編碼的 bearer token。

## MCP 工作流程設計模式

### 鏈式處理及組合

使用 [用戶端的 `reading_list`](../../../08-BestPractices/samples/python/client.py) 作為簡單的
組合範例。它會執行兩項互不相關的查詢、驗證兩項
結果，然後建立一個以類別為鍵的輸出。工作流程設有
10 秒期限，並恰好建立兩項子任務。

例如，重試具冪等性的建立票證操作時，不應建立第二張
票證。唯讀查詢較簡單，但仍需要期限及錯誤處理。
處理方式。

如要建立文件處理鏈，請明確設定每個轉換步驟：

| 階段 | 進入下一階段前須驗證的合約 |
| --- | --- |
| 擷取 | 已授權的文件 ID、大小受限的位元組，以及支援的媒體類型。 |
| 抽取 | 文字及抽取狀態；若抽取失敗，則不產生摘要。 |
| 分類 | 來自已記錄類別集合的值，並附有來源資訊。 |
| 摘要 | 連結至來源 ID 及內容版本的摘要。 |

只傳遞所需欄位，而非整個先前的工具結果。如有需要，請將
跨呼叫狀態保存在明確的控制代碼下，並為該控制代碼的每次使用
授權。不要依賴連線記住先前的呼叫。

### 分派器及平行處理

如果分派器要選擇抽取器，請使用允許清單中的格式至處理程序
對應。拒絕不支援的格式，不要動態匯入程式碼，或根據任意輸入
建構工具名稱。請在目的地重新檢查權限；路由不會轉授權限。
限。

只將互不相關的工作平行處理。範例中的 `TaskGroup` 會取消同級
分支的工作（當必要分支失敗時），並會等到兩個分支都完成後
才回報成功。對於按輸入規模展開的工作，請使用有上限的佇列及工作程序數量，
而不是每份文件建立一項任務。請定義是否允許部分結果，並明確表示。
表示方式。

### 錯誤復原及安全重試

只在記錄所述的暫時性故障時，重試唯讀相依項目，並設定
嘗試次數上限、整體期限、退避、隨機抖動，以及任何適用的
`Retry-After` 指引。不要重試驗證或權限錯誤。
請標示已核准後備方案的來源及資料新鮮度，不要默默
改用語義不同的資料。

對於寫入操作，逾時或取消並不能證明操作沒有
提交。請維持相同的穩定操作鍵，並將其繫結至呼叫者、工具版本
及決定效果的輸入，然後在再次嘗試前對照權威狀態。MRTR 延續操作
同樣不會令副作用具冪等性。
保護延續操作的完整性，並在應用程式有需要時，於伺服器端強制單次使用或
去重。

## 工具設計配套課程

[設計模型能夠選擇、用戶端可以信賴的工具](./tool-design/README.md)
會深入探討結構化結果、JSON Schema 2020-12 限制、輸出結構描述
違規、工具名稱規則、穩定 `tools/list` 排序，以及固定經審核的
定義，確保描述有所更改時會在使用前拒絕。其測試會在離線環境中，透過進程內用戶端執行：
執行：

```powershell
Push-Location 08-BestPractices\tool-design\solution\python
python -m unittest test_tool_design -v
Pop-Location
```

## 可靠性配套課程

[MCP 工具的安全重試：可靠性 sidecar 模式][sidecar] 包含
六項確定性的故障注入測試，涵蓋回應遺失、重新啟動
復原、輸入變更、不確定的聲明及並行准入。

請在儲存庫根目錄執行：

```powershell
Push-Location 08-BestPractices\reliability-sidecars\python
python -m unittest discover -p "test_*.py" -v
Pop-Location
```

這些輔助程式只使用 Python 和 SQLite。它們是 **一般的應用程式
程式碼，並非 MCP 線路端點**. 測試通過只能證明復原
演算法有效，不能證明符合協定。配套課程提出的工具定義
示範了介面卡合約；輔助程式不會註冊或驗證該定義。

操作檢查點是你的應用程式所記錄內容的證據。
從目的地讀回權威資料，才能確立外部效果。
如果沒有相關證據，或證據互相矛盾，請停止，不要猜測
重試是否安全。

## 效能最佳化

### 快取及資源限制

先量度，再考慮快取。文件範例最多回傳 20 筆小型記錄，
不會維護結果快取，並會使用 SQLite 鎖定等待逾時。該
逾時並 <strong>非</strong> 一般的查詢執行期限。用戶端的工作流程
期限會限制等待時間；取消並不保證阻塞中的
資料庫工作會即時停止。

對於正式環境的結果快取，請將授權範圍、正規化後的
引數、結構描述版本及相關資料版本納入快取鍵。
重新授權快取存取、設定有上限的保留時間，並在資料變更後作失效處理。
絕不要將一個租戶的快取結果重用於另一個租戶。

協定快取提示屬於另一種合約。請遵循 `ttlMs` 及
`cacheScope` 用於探索、清單及資源；它們不會自動
令任意工具結果可供快取。請以確定性的順序回傳工具清單。

限制並行數、佇列長度、承載資料大小、連線集區及下游
期限。在適當的部署邊界使用原子速率限制器；
進程本機計數器無法在多個複本之間共用配額。

### 可觀測性及負載測試

請將 stdio `stdout` 專用於 MCP 訊息。將診斷資訊傳送至 `stderr`
，並使用 OpenTelemetry 進行結構化追蹤。不要記錄 token、文件
內容或原始用戶識別碼。請使用工具名稱及結果等基數有上限的標籤，
而非將請求 ID 用作指標標籤。

記錄延遲分佈 (例如 p50、p95 及 p99)、吞吐量、錯誤
率、佇列時間、記憶體、CPU 及下游飽和度。區分應用程式
錯誤與傳輸失敗。根據明確說明的
工作負載及服務目標設定驗收門檻，不要使用未有解釋的平均值。

使用有效的 MCP 請求及真實的測試資料，對實際傳輸方式進行負載測試。
測試應包括預熱、逐步增加負載、穩定狀態負載及復原時段。驗證
在並行處理、速率限制及注入故障的情況下，結果仍然正確。
針對自訂 `/execute` 路由的一般 HTTP 測試，不能證明 MCP
互通性或承載能力。

## 附有來源連結的 SDK 實作

比較不同語言的 SDK 註冊及傳輸設定時，請使用 [Module 04](../04-PracticalImplementation/README.md)
中的完整專案：

- [Python 伺服器](../../../04-PracticalImplementation/samples/python/server.py)
  及 [用戶端](../../../04-PracticalImplementation/samples/python/client.py).
- [TypeScript 伺服器](../../../04-PracticalImplementation/samples/typescript/src/index.ts).
- [JavaScript 伺服器](../../../04-PracticalImplementation/samples/javascript/index.js).
- [C# 工具](../../../04-PracticalImplementation/samples/csharp/src/Calculator/Tools/CalculatorTool.cs)
  及 [主機](../../../04-PracticalImplementation/samples/csharp/src/Calculator/Program.cs).
- [Java 應用程式](../04-PracticalImplementation/samples/java/containerapp/README.md).

這些專案各有其相依項目及驗證要求。
Module 08 的測試不會建置或認證這些專案。執行前，請查閱各專案
的 README，確認目標修訂版本及設定步驟。

本機 Python 範例使用與 Python 專案相同的實際 `MCPServer`, `@server.tool()`,
`Client`，以及 `StdioServerParameters` API。它不會
引入替代的 `ITool` 介面、虛構的工具回應類別，或
假裝是 MCP SDK API 的自訂 REST 端點。

## 練習

首先，使用現有測試回答以下問題：

1. 任何一項必要查詢失敗時會怎樣？
2. 為何本機測試成功，不能證明遠端用戶已獲授權？
3. 如果建立票證的回應遺失，再次建立票證是否安全？

核對答案：工作流程會失敗；範例使用固定的示範
身分，而非遠端驗證；而且寫入操作的結果未知，
因此應先對照核實，再重試。

如要進行可選延伸練習，請擴展文件工作流程，讓它接受 TXT、PDF、
及 DOCX，並使用明確且
已授權的文件參照。先實作一種格式，再加入：

1. 具有限制輸入、已記錄輸出及不支援格式錯誤的結構描述。
2. 使用虛構測試資料測試抽取及分類的單元測試。
3. 檢查實際探索結果及結構化結果的 SDK 整合測試。
4. 抽取失敗後會阻止產生摘要的失敗測試。
5. 具有限制的平行批次處理，並明確訂定部分失敗的政策。
6. 加入任何寫入操作前，另行設計冪等性及核對機制。

記錄確切指令及觀察到的結果。清楚區分已測試與
尚未測試的內容。本機測試資料不能證明正式環境的
驗證、效能或雲端部署。

## 摘要

專注且有明確限制的工具，以及清晰的錯誤資訊，能令工作流程更容易測試。
請分別測試應用程式行為、實際 MCP 訊息及部署控制。
寫入結果未能確定時，請先檢查目的地，再重試。

## 其他參考資料

- [MCP `2026-07-28` 規格][spec]
- [版本管理及相容性][versioning]
- [工具、結構描述、結果及錯誤][tools]
- [Streamable HTTP][http]
- [多輪請求][mrtr]
- [Tasks 擴充功能](https://modelcontextprotocol.io/extensions/tasks/overview)
- [已棄用功能][deprecated]
- [Python SDK](https://github.com/modelcontextprotocol/python-sdk)
- [Microsoft Foundry 開發者社群](https://aka.ms/foundrydevs)

## 下一步

上一課： [實務實作](../04-PracticalImplementation/README.md).
可選： [安全重試及可靠性 sidecar][sidecar] 會深入探討
寫入結果未能確定的情況，並回到本課。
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
本文件由 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻譯而成。雖然我們致力於確保準確性，但請注意，機器自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議進行專業人工翻譯。我們不對因使用本翻譯而產生的任何誤解或誤釋承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->