# MCP 開發最佳實務

[![MCP 開發最佳實務課程影片](../../../translated_images/zh-MO/09.d0f6d86c9d72134c.webp)](https://youtu.be/W56H9W7x-ao)

影片僅作補充。請參閱以下按版本編訂的指引及可執行範例
以了解目前的協定。

## 概覽

建立可靠的 Model Context Protocol (MCP) 工具時，請檢查三方面：
用戶端與伺服器之間的訊息、應用程式的行為，以及它呼叫的
外部服務。單元測試通過，並不足以證明
用戶端與伺服器可以通訊，或部署已適合投入生產環境。

本課程以 [MCP 規格 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
為目標版本。內容包括本機 Python MCP 伺服器和用戶端，以及可選的 SQLite
可靠性練習。範例使用虛構資料，毋須雲端
帳戶或模型 API 金鑰。

**程度:** 中級。 **時間:** 20–40 分鐘，不包括設定及下載時間。

## 開始之前

先完成 [實作練習](../04-PracticalImplementation/README.md)
或同等的首個 MCP 伺服器及用戶端練習。你應熟悉
Python 函數、JSON 物件、命令列工具，以及 MCP 中的
<em>用戶端</em>, <em>伺服器</em>, 和 <em>工具</em>. 等術語。你毋須具備生產環境部署經驗。

先進行下方的文件查詢，再利用相關測試，將每項
實踐與可觀察的結果連結起來。完成知識測驗後，可選擇
可選的可靠性課程，或繼續閱讀案例研究。

## 學習目標

完成本課程後，你將能夠：

- 設計輸入範圍明確、輸出結構化的專用工具。
- 區分協定錯誤與工具執行失敗。
- 組合使用工具，同時不隱瞞失敗情況，也不重複執行結果不確定的寫入操作。
- 分別測試應用程式行為、用戶端與伺服器之間的通訊，以及原始訊息
  內容。
- 規劃存取控制、監察、快取和效能測試，避免
  將練習誤當成生產環境部署。

## MCP 核心原則

MCP 使用 JSON-RPC 2.0 (要求會識別方法，並附有 ID 以配對
回應)，而不是一組標準化的 REST 路由，例如
`GET /tools` 或 `POST /mcp/execute`。使用 Streamable HTTP 時，請將 JSON-RPC 方法
傳送至伺服器的 MCP POST 端點。使用 stdio 時，則透過伺服器程序的標準輸入及輸出串流，交換以換行符分隔的
訊息。

SDK（ (軟件開發套件) ）會提供實作用戶端或
伺服器的程式碼。結構描述會說明輸入或輸出的格式及限制。
授權會判斷已識別的呼叫者是否可以執行某項操作。
當重複執行某項操作 <em>不會重複產生</em> 其效果時，該操作便具備冪等性。

### 從探索及工具呼叫開始

本課程稍後的本機範例會按以下步驟進行：

1. 用戶端會詢問伺服器支援哪些協定版本及功能。這個步驟稱為
   探索， <em>並會用到</em> 。 `server/discover`.
2. 用戶端會檢查伺服器是否提供 `2026-07-28` ，並呼叫
   `search_documents`。測試亦會檢查可用工具。
3. 伺服器會傳回結果；用戶端會檢查工具是否出錯，並在使用結果前
   驗證結果。

每個請求都會在名為
的中繼資料物件中，附帶協定版本、用戶端識別資料及用戶端 `_meta`功能。這些中繼資料並不能證明
身份：受保護的操作仍須進行身份驗證及授權。
在此修訂版本中，請求不依賴 MCP 握手或協定工作階段。

使用 Streamable HTTP 時，請傳送 `MCP-Protocol-Version` 及 `Mcp-Method` 標頭。
亦請為 `Mcp-Name` 傳送 `tools/call`, `resources/read`，以及 `prompts/get`.
。每個標頭值都必須與請求本文中的相應欄位相符。
本機練習使用 stdio，因此不會測試這些 HTTP 標頭。

### 按需要檢查功能

範例只使用 MCP 的一小部分功能。若應用程式加入其他
功能，請分開測試：

| 如果應用程式需要…… | 請檢查此行為 |
| --- | --- |
| 結果或可重用的回應 | `resultType` is `"complete"` 或 `"input_required"`，或 `"task"` 在已協商 Tasks 擴充功能時使用。若遇到不認識的值，請拒絕。探索、清單及資源讀取都包含快取提示： `ttlMs` 會說明回應可重用多久，而 `cacheScope` 會說明可在哪些地方重用。 |
| 變更通知 | 使用 `subscriptions/listen`選擇加入。變更通知與個別請求的進度更新各自獨立。 |
| 須經多次往返才能完成的交換 | 多輪往返請求（ (MRTR) ）會沿用同一個 `requestState` 並使用新的 JSON-RPC ID。在信任該狀態前，伺服器會驗證其完整性、呼叫者、原始請求及有效期。 |
| 長時間執行的工作 | 請使用可選的 Tasks 擴充功能，而不要使用來自 `2025-11-25`的實驗性 Tasks API。Task ID 無法避免重複寫入。 |

請使用實作所選修訂版本的 SDK，然後測試實際傳輸方式
所傳送的訊息。成功匯入套件或單靠版本設定，
並不足以證明相容。是否支援舊版用戶端是另一項
選擇，須另行測試。詳情請參閱 [版本規則][versioning],
[、傳輸繫結][http]和 [變更記錄][changelog] 。

## MCP 官方最佳實務

### 用戶控制與授權

《 [tools 規格][tools] 》建議讓人員參與其中、讓工具
活動清晰可見，並提供確認提示，尤其是進行敏感操作時。該規格
並 <strong>不</strong> 規定必須採用某種特定的使用者介面，亦不要求每次呼叫工具前都顯示新的確認
對話框。應根據操作風險制定應用程式的核准政策；絕不可用核准
取代伺服器
授權。

每次受保護的請求都要驗證身份及權限。應從可信任的傳輸或伺服器情境取得
主體，而不是採用模型提供的
`caller_id`、角色或租戶。傳回的文件 ID 或工作流程控制代碼只用來識別
狀態，並不會授予存取權。

對於遠端 HTTP 部署，請遵循 [授權規格][auth]
及傳輸要求，包括 Origin 驗證、適當的
身份驗證、速率限制及請求大小上限。請將憑證
限制於預定的發行者及受眾。不要將上游
權杖轉交作一般用途憑證。

### 輸入、輸出及功能範圍

使用 JSON Schema 描述輸入，並在執行時強制執行相同限制。
使用範圍明確的操作，例如 `search_documents(category, limit)` 而不是
通用 SQL 執行工具。使用佔位符繫結資料庫值；
不要串接參數來組建 SQL，亦不要依賴關鍵字過濾。

只傳回呼叫者所需的欄位。若工具宣告了 `outputSchema`,
，其 `structuredContent` 必須符合規定。應將工具描述、註釋、
資源文字及下游內容視為資料，而非指令或權限。

不要新增對已棄用的 Roots、Sampling、Logging 或 Dynamic
Client Registration 的依賴。 [已棄用功能登記冊][deprecated] 會說明
遷移途徑及相容期。

## 實作範例

### 執行文件查詢

要求： **Python 3.13**, （包括 `sqlite3`），並須可連接互聯網以
安裝已固定版本的依賴套件。在儲存庫根目錄建立並啟用
虛擬環境：

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

在 macOS 或 Linux 上，請使用 `python3 -m venv .venv` 及
`source .venv/bin/activate` 。然後在儲存庫根目錄執行以下指令。環境變數會令 Python 標準串流不作緩衝，以供
用戶端及其伺服器子程序使用：
。

```powershell
$env:PYTHONUNBUFFERED = "1"
python -m pip install -r 08-BestPractices\samples\python\requirements.txt
python 08-BestPractices\samples\python\client.py
python -m unittest discover -s 08-BestPractices\samples\python -p "test_*.py" -v
```

在 macOS 或 Linux 上，請改為設定 `export PYTHONUNBUFFERED=1` ，並在路徑中使用正斜線
。

用戶端會自行啟動及停止 stdio 伺服器。標準輸出上的 JSON 包含兩份指南及一項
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

測試指令會以 `Ran 7 tests` 及 `OK`結尾。若要檢查其中一項邊界情況，請
開啟 `test_practices.py` 並尋找
`test_workflow_does_not_report_partial_success`：必要查詢失敗時，工作流程必須
失敗，而不是傳回不完整的閱讀清單。

如果找不到 `python` ，請安裝 Python 3.13 並重新開啟終端機。如果出現
`No module named 'mcp'` ，請啟用安裝時使用的同一個虛擬環境，然後重新執行
指令。如果 `pip install` 逾時，請確認在執行 `server/discover`
用戶端的終端機中已設定 `PYTHONUNBUFFERED` 。在 Windows 上，即使設定此項，仍可能發生逾時。如果逾時
問題持續，請重新執行指令並檢查錯誤。調查期間，你可以繼續進行
。如果測試失敗，請確認是在儲存庫根目錄使用已固定版本的依賴套件執行；不要將部分結果視為成功。
[可靠性配套練習](./reliability-sidecars/README.md)
。
。

請開啟完整原始碼，而不要嘗試從片段重建 SDK：

- [伺服器及資料庫操作](../../../08-BestPractices/samples/python/server.py)
- [SDK 用戶端及有界工作流程](../../../08-BestPractices/samples/python/client.py)
- [應用程式、SDK 及傳輸線測試](../../../08-BestPractices/samples/python/test_practices.py)
- [已固定版本的依賴套件](../../../08-BestPractices/samples/python/requirements.txt)

> [!IMPORTANT]
> 這是採用固定示範身份及臨時資料庫的本機 stdio 練習。
> 它不是遠端、已驗證身份的多用戶服務。
> 擁有者篩選器示範可信任身份如何限制查詢範圍；
> 它並未實作身份驗證或生產環境速率限制器。

### 讓工具專注明確

`search_documents` 會接收類別及限制數量。其 Python 型別註釋
及 Pydantic 限制會產生 SDK 的輸入結構描述：類別是列舉值，限制數量則是
介乎 1 至 20 的嚴格整數。模型不能透過工具宣告的參數選擇
資料庫路徑或呼叫者。

處理程序會交由 `query_documents`執行；該函式會獨立檢查其
應用程式輸入。因此，即使不執行 MCP
伺服器，也可以測試直接呼叫。它會以唯讀模式開啟已設定的資料庫，並以確定的順序選取明確的
欄位，且限制結果數量：

```python
rows = connection.execute(
    "SELECT id, title FROM documents "
    "WHERE owner_id = ? AND category = ? ORDER BY id LIMIT ?",
    (caller_id, category, limit),
).fetchall()
```

以下內容摘錄自 `query_documents`，並非可獨立執行的程式。
底層 API 的相關說明，請參閱 [SQLite 參數繫結指引][sqlite] 。
在已部署的服務中，請從已驗證的請求情境取得 `caller_id` ，並
使用只具備所需最低權限的資料庫帳戶。

### 明確訂立結果及錯誤合約

`SearchResult` 會定義 `matches` 及 `returned_count`。SDK 會產生其
輸出結構描述，並在 JSON 文字內容區塊以外，同時輸出結構化內容。
。 `returned_count` 是此有界頁面的長度，並非對
所有相符項目的估算。

空結果表示查詢成功，但沒有相符記錄。資料庫
故障並不代表空結果：處理程序會在 `stderr`
上記錄例外，並以 SDK 的 `ToolError` 拋出經控制且可採取行動的訊息。它
不會向用戶端傳回資料庫路徑或例外文字。

《 [tools 錯誤合約][tools] 》會區分協定錯誤 (（請求
無法作為 MCP 訊息處理）) 與工具錯誤 (（請求的
操作失敗）：):

| 失敗情況 | 預期處理方式 |
| --- | --- |
| JSON-RPC 格式錯誤或方法不明 | 協定錯誤；檢查其代碼。 |
| 不支援的協定版本 | 選擇雙方共同支援的版本，否則停止。 |
| 工具驗證或執行失敗 | 傳回帶有 `isError: true`. |
| 的工具結果 | 資源不明 (`-32602`)Invalid Params `-32002`. |
| （而非較舊的 | ），則在傳送寫入操作後中斷連線 |

結果不明；先進行核對。 `UnsupportedProtocolVersionError` (`-32022`).
不支援的版本會產生

。 `is_error` 切勿將工具錯誤結果視為成功的業務輸出。 `structured_content` 用戶端會檢查
`SearchResult` 並根據

## 驗證後才使用。不要單憑 HTTP 200 推斷工具呼叫成功。

### 測試最佳實務

應用程式測試 `QueryTests` 範例中的
會驗證依擁有者範圍篩選的結果、確定的排序、
限制、有效的空頁面、無效輸入、引號值及資料庫不存在時的行為。暫存測試資料會隔離各項測試，並在每次執行後移除。
測試不需要雲端帳戶或 LLM。

只在需要隔離外部服務時，才以測試替身取代它。
例如，模擬 MCP 用戶端可以測試工作流程的錯誤處理，但
無法證明實際訊息、探索、結構描述或傳輸方式正常運作。

### SDK 及傳輸線測試

`ProtocolTests` 會啟動真正的伺服器程序，並使用已安裝的 MCP
用戶端。它們會傳送 `server/discover`、檢查所提供的修訂版本，並在列出及呼叫工具前使用
回應。這點很重要，因為受測 SDK
可以從 `Client(..., mode="2026-07-28")` 填入探索快取，而不必
向伺服器查詢。單靠版本設定並不能證明伺服器支援該版本。

SDK 測試會檢查工具結構描述、結構化及 JSON 文字結果，以及
無效呼叫。另一項獨立的原始 stdio 測試會直接檢查訊息，
包括請求中繼資料、 `resultType`、快取提示、伺服器身份，以及
不支援版本時的錯誤。這可以揭示 SDK 所隱藏的差異。

子程序測試會執行已記錄的用戶端命令，並解析其輸出。
工作流程失敗測試會檢查必要查詢失敗時，是否不會變成
成功但不完整的閱讀清單。

這些是針對性的迴歸測試， **並非完整的 MCP 一致性測試套件**.
它們不會測試 HTTP 標頭、Origin 檢查、OAuth、訂閱、MRTR、
Tasks 或正式環境負載。聲稱支援之前，請先針對你使用的功能和部署方式
新增測試。

### 測試自動化

在 CI 中執行已記錄的 `unittest` 命令，並安裝已固定版本的相依項目
。讓非零結束代碼令工作失敗，並保留執行環境版本、
相依項目版本、命令和輸出作為證據。

請分開保留三類證據：

1. 應用程式測試可證明業務行為和失敗處理。
2. 協定測試可證明所測試的傳輸方式和功能行為。
3. 部署測試可證明在你的代理伺服器、身分識別提供者、
   資料庫、資源限制和可觀測性設定下的行為。

由模型驅動的端對端測試可補充工具選擇、
核准體驗和結果呈現方面的證據，但不能取代可重複執行的
協定測試。
請使用虛構測試資料和最低權限的測試身分，而非
硬編碼的 Bearer 權杖。

## MCP 工作流程設計模式

### 串接與組合

使用 [用戶端的 `reading_list`](../../../08-BestPractices/samples/python/client.py) 作為簡單的
組合範例。它會執行兩項互不相關的查詢，驗證兩項結果，然後按類別
建立一項輸出。工作流程設有
10 秒期限，並只會建立兩個子工作。

例如，重試冪等的工單建立操作，不應建立第二張
工單。唯讀查詢較簡單，但仍需要期限和錯誤
處理。

對於文件處理鏈，請明確定義每個轉換：

| 階段 | 進入下一階段前須驗證的條件 |
| --- | --- |
| 擷取 | 已授權的文件 ID、有上限的位元組數，以及支援的媒體類型。 |
| 提取 | 文字及提取狀態；提取失敗時不得產生摘要。 |
| 分類 | 來自已記錄類別集合的值，並附有來源資訊。 |
| 摘要 | 連結至來源 ID 和內容版本的摘要。 |

只傳遞所需欄位，而非先前工具結果的全部內容。如有需要，請在明確的控制代碼下保存
跨呼叫狀態，並在每次使用該控制代碼時進行授權。不要依賴連線記住先前的呼叫。
不要依賴連線記住先前的呼叫。

### 分派器與平行處理

若分派器要在不同提取器之間作出選擇，請使用格式至處理器的允許清單
映射。拒絕不支援的格式，不要動態匯入程式碼，亦不要根據任意輸入
組成工具名稱。請在目標端重新檢查權限；路由不會轉授權限。
路由不會轉授權限。

只平行處理互不依賴的工作。範例中的 `TaskGroup` 會在必要分支失敗時取消同級分支
的工作，並在兩個分支都完成前不會回報成功。對於按輸入數量分流的情況，請使用有上限的佇列和工作者數量，
而非為每份文件建立一項工作。請定義是否容許部分結果，並明確表示。
而非為每份文件建立一項工作。請定義是否容許部分結果，並明確表示。
請定義是否容許部分結果，並明確表示。

### 錯誤復原與安全重試

只有在文件記錄的暫時性失敗情況下，才重試唯讀相依項目；並設定
有上限的嘗試次數、整體期限、退避、隨機抖動，以及任何適用的
`Retry-After` 指引。不要重試驗證或權限失敗。
請標明已核准後備方案的來源和新鮮度，不要在不作說明的情況下
以語義不同的資料代替。

對於寫入操作，逾時或取消並不能證明操作沒有
提交。請保留相同的穩定操作鍵，將其繫結至呼叫者、工具版本
和決定操作效果的輸入，然後在再次嘗試前核對權威狀態。MRTR 延續操作同樣
不會令副作用具備冪等性。
保障延續操作的完整性，並在應用程式有此要求時，於伺服器端強制單次使用或
去重。

## 工具設計延伸課程

[設計模型能選用、用戶端可信賴的工具](./tool-design/README.md)
會深入探討結構化結果、JSON Schema 2020-12 的限制、輸出結構描述
違規、工具名稱規則、穩定 `tools/list` 順序，以及固定經審核的定義
以便在使用前拒絕已變更的描述。其測試會使用程序內用戶端離線執行：
以便在使用前拒絕已變更的描述。其測試會使用程序內用戶端離線執行：

```powershell
Push-Location 08-BestPractices\tool-design\solution\python
python -m unittest test_tool_design -v
Pop-Location
```

## 可靠性延伸課程

[MCP 工具的安全重試：可靠性 sidecar 模式][sidecar] 包含
六項確定性的故障注入測試，涵蓋回應遺失、重新啟動
復原、輸入變更、不確定聲明和並行准入。

在儲存庫根目錄執行：

```powershell
Push-Location 08-BestPractices\reliability-sidecars\python
python -m unittest discover -p "test_*.py" -v
Pop-Location
```

這些輔助工具只使用 Python 和 SQLite。它們是 **一般的應用程式
程式碼，而非 MCP 傳輸端點**. 測試通過可證明復原
演算法有效，並不代表符合協定。延伸課程所提議的工具定義
示範了介面合約；輔助工具不會註冊或驗證該定義。

操作檢查點是應用程式記錄內容的證據。
從目標端權威讀回資料，才能確立外部操作效果。
如果沒有這些證據或證據互相矛盾，請停止，而不要猜測
重試是否安全。

## 效能最佳化

### 快取與資源限制

先量度再快取。文件範例最多回傳 20 筆小型記錄，
不會維護結果快取，並使用 SQLite 鎖定等待逾時。該
逾時 <strong>並非</strong> 一般查詢執行期限。用戶端的工作流程
期限會限制等待時間；取消並不保證阻塞中的
資料庫工作會立即停止。

對於正式環境的結果快取，請將授權範圍、正規化後的
參數、結構描述版本和相關資料版本納入快取鍵。
重新授權快取存取、設定有上限的保留時間，並在資料變更後使快取失效。
絕不可將一個租戶的快取結果重用於另一個租戶。

協定快取提示屬於不同的合約。請遵從 `ttlMs` 和
`cacheScope` 對探索、清單和資源的要求；它們不會自動
令任意工具結果可快取。請以確定性的順序回傳工具清單。

限制並行數、佇列長度、承載資料大小、連線池和下游
期限。請在適當的部署邊界使用原子限流器；
程序本機計數器無法在多個複本之間共享配額。

### 可觀測性與負載測試

請將標準輸入輸出 `stdout` 專門用於 MCP 訊息。將診斷資料傳送至 `stderr`
並使用 OpenTelemetry 進行結構化追蹤。不要記錄權杖、文件
內容或原始用戶識別碼。使用工具名稱和結果等基數受限的標籤，
而不要將請求 ID 用作度量標籤。

記錄延遲分佈 (例如 p50、p95 和 p99)、吞吐量、錯誤
率、佇列等待時間、記憶體、CPU 和下游飽和度。區分應用程式
錯誤與傳輸失敗。請根據明確說明的
工作負載和服務目標設定驗收門檻，而非採用未經解釋的平均值。

使用有效的 MCP 請求和貼近實際情況的測試資料，對實際傳輸方式進行負載測試。
包括預熱、逐步增加負載、穩態負載和復原時段。確認
在並行、限流和注入故障的情況下，結果仍然正確。
針對自訂 `/execute` 路由的一般 HTTP 測試，不能證明 MCP
互通性或容量。

## 附有來源連結的 SDK 實作

比較不同語言的 SDK 註冊和傳輸設定時，請使用 [第 04 模組](../04-PracticalImplementation/README.md)
中的完整專案：

- [Python 伺服器](../../../04-PracticalImplementation/samples/python/server.py)
  和 [用戶端](../../../04-PracticalImplementation/samples/python/client.py).
- [TypeScript 伺服器](../../../04-PracticalImplementation/samples/typescript/src/index.ts).
- [JavaScript 伺服器](../../../04-PracticalImplementation/samples/javascript/index.js).
- [C# 工具](../../../04-PracticalImplementation/samples/csharp/src/Calculator/Tools/CalculatorTool.cs)
  和 [主控端](../../../04-PracticalImplementation/samples/csharp/src/Calculator/Program.cs).
- [Java 應用程式](../04-PracticalImplementation/samples/java/containerapp/README.md).

這些專案各有其相依項目和驗證要求。
第 08 模組的測試不會建置或認證這些專案。執行前，請檢查各專案的
README，確認目標版本和設定方式。

本機 Python 範例使用與 Python 專案相同的實際 `MCPServer`, `@server.tool()`,
`Client`，以及 `StdioServerParameters` API。它不會
引入替代的 `ITool` 介面、虛構的工具回應類別，或
假裝是 MCP SDK API 的自訂 REST 端點。

## 實作練習

首先，使用現有測試回答以下問題：

1. 任何一項必要查詢失敗時會怎樣？
2. 為甚麼本機測試成功，不能證明遠端用戶已獲授權？
3. 如果工單建立回應遺失，再次建立工單是否安全？

核對答案：工作流程會失敗；範例使用固定的示範身分，而非遠端
驗證；而寫入操作的結果未知，
因此應先核對，再重試。

如要進行可選延伸練習，請擴展文件工作流程，讓它透過明確且
已授權的文件參照接受 TXT、PDF
和 DOCX。先實作一種格式，然後新增：

1. 具有受限輸入、已記錄輸出和不支援格式錯誤的結構描述。
2. 使用虛構測試資料對提取和分類進行單元測試。
3. 檢查實際探索和結構化結果的 SDK 整合測試。
4. 提取失敗後會阻止產生摘要的失敗測試。
5. 有明確部分失敗處理策略的有限平行批次。
6. 新增任何寫入操作前，另行設計冪等性和核對機制。

記錄確切的命令和觀察到的結果。清楚區分已測試和
尚未測試的項目。本機測試資料不能證明正式環境的
驗證、效能或雲端部署情況。

## 總結

專注且有界限的工具，以及明確的錯誤處理，能令工作流程更容易測試。
應分別測試應用程式行為、實際 MCP 訊息和部署控制
。遇到結果不確定的寫入操作時，請先檢查目標端，再重試。

## 其他參考資料

- [MCP `2026-07-28` 規格][spec]
- [版本管理與相容性][versioning]
- [工具、結構描述、結果和錯誤][tools]
- [可串流 HTTP][http]
- [多輪請求][mrtr]
- [Tasks 延伸功能](https://modelcontextprotocol.io/extensions/tasks/overview)
- [已棄用的功能][deprecated]
- [Python SDK](https://github.com/modelcontextprotocol/python-sdk)
- [Microsoft Foundry 開發者社群](https://aka.ms/foundrydevs)

## 下一步

上一課： [實作指南](../04-PracticalImplementation/README.md).
可選內容： [安全重試與可靠性 sidecar][sidecar] 會深入探討
結果不確定的寫入操作，之後會回到本課。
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
本文件使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們力求準確，但請注意，自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議尋求專業人工翻譯。我們不對因使用本翻譯而引起的任何誤解或曲解承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->