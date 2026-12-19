# MCP 開發最佳實踐

[![MCP 開發最佳實踐課程影片](../../../translated_images/zh-MO/09.d0f6d86c9d72134c.webp)](https://youtu.be/W56H9W7x-ao)

影片僅供補充。請參閱以下針對特定版本的指引及可執行範例，
了解目前的協定。

## 概覽

透過檢查三個方面，建立可靠的 Model Context Protocol (MCP) 工具：
用戶端與伺服器之間的訊息、應用程式的行為，以及
它呼叫的外部服務。單元測試通過本身並不能證明
用戶端與伺服器能夠通訊，也不能證明部署已準備好投入生產環境。

本課程以 [MCP 規範 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
當中包括本機 Python MCP 伺服器和用戶端，以及一項可選的 SQLite
可靠性練習。範例使用虛構資料，不需要雲端
帳戶或模型 API 金鑰。

**程度:** 中級。 **時間:** 20–40 分鐘，不包括設定及下載時間。

## 開始之前

請先完成 [實際實作](../04-PracticalImplementation/README.md)
或同等的首個 MCP 伺服器及用戶端練習。你應熟悉
Python 函式、JSON 物件、命令列工具，以及 MCP 術語
<em>用戶端</em>, <em>伺服器</em>, 和 <em>工具</em>. 你不需要具備生產環境部署經驗。

先從下方的文件查詢開始，再使用其測試將每項
實踐與可觀察的結果聯繫起來。完成知識檢測後，可選擇
選修的可靠性課程，或繼續閱讀案例研究。

## 學習目標

完成本課程後，你將能夠：

- 設計職責明確、輸入受限且輸出結構化的工具。
- 區分協定錯誤與工具執行失敗。
- 組合工具時避免隱藏失敗或重複執行結果不確定的寫入操作。
- 分別測試應用程式行為、用戶端與伺服器通訊，以及原始訊息
  。
- 規劃存取控制、監控、快取及效能測試，
  並區分練習與生產環境部署。

## MCP 核心原則

MCP 使用 JSON-RPC 2.0 (請求會指定方法，並帶有用來配對
回應的 ID)，而不是使用一組標準化的 REST 路由，例如
`GET /tools` 或 `POST /mcp/execute`。使用 Streamable HTTP 時，將 JSON-RPC 方法
傳送至伺服器的 MCP POST 端點。使用 stdio 時，透過伺服器程序的標準輸入及輸出串流
交換以換行符分隔的訊息。

SDK (軟件開發工具包) 提供用於實作用戶端或
伺服器的程式碼。Schema 描述輸入或輸出的結構及限制。
授權決定已識別的呼叫者是否可以執行某項操作。
如果重複執行某項操作不會重複產生其效果，該操作便是 <em>冪等</em> 的。

### 從探索及工具呼叫開始

本課程稍後的本機範例遵循以下步驟：

1. 用戶端詢問伺服器提供哪些協定版本及
   功能。此步驟稱為 <em>探索</em> ，並使用 `server/discover`.
2. 用戶端檢查伺服器是否提供 `2026-07-28` ，然後呼叫
   `search_documents`。測試亦會檢查可用的工具。
3. 伺服器傳回結果；用戶端檢查是否有工具錯誤，
   並在使用結果前進行驗證。

每個請求都在一個名為
的中繼資料物件中帶有協定版本、用戶端身分及用戶端 `_meta`功能。這些中繼資料不能證明
身分：受保護的操作仍然需要認證及授權。
在此修訂版本中，請求不依賴 MCP 握手或協定工作階段。

使用 Streamable HTTP 時，傳送 `MCP-Protocol-Version` 及 `Mcp-Method` 標頭。
亦須傳送 `Mcp-Name` ，用於 `tools/call`, `resources/read`，以及 `prompts/get`.
每個標頭值都必須與請求主體中的對應欄位相符。
本機練習使用 stdio，因此不會測試這些 HTTP 標頭。

### 需要時應檢查的功能

範例只使用 MCP 的一小部分功能。當應用程式加入其他
功能時，應分別測試：

| 如果應用程式需要…… | 請檢查以下行為 |
| --- | --- |
| 結果或可重用的回應 | `resultType` 是 `"complete"` 或 `"input_required"`；若已協商使用 Tasks 擴充功能，亦可為 `"task"` 。拒絕無法識別的值。探索、清單及資源讀取均包含快取提示： `ttlMs` 描述回應可重用多久，而 `cacheScope` 描述回應可在哪些地方重用。 |
| 變更通知 | 使用以下項目啟用： `subscriptions/listen`。變更通知與個別請求的進度更新是分開的。 |
| 需要多次往返才能完成請求 | 多次往返請求 (MRTR) 會以相同的 `requestState` 及新的 JSON-RPC ID 繼續。在信任該狀態之前，伺服器會驗證其完整性、呼叫者、原始請求及到期時間。 |
| 長時間執行的工作 | 使用可選的 Tasks 擴充功能，而不是以下版本中的實驗性 Tasks API： `2025-11-25`。Task ID 無法防止重複寫入。 |

使用實作所選修訂版本的 SDK，然後測試透過
實際傳輸方式傳送的訊息。成功匯入或僅設定版本
並不能證明相容。支援舊版用戶端是另一項
需要獨立測試的選擇。詳情請參閱 [版本控制規則][versioning],
[傳輸綁定][http]及 [變更日誌][changelog] 。

## MCP 官方最佳實踐

### 使用者控制及授權

根據 [工具規範][tools] 的建議，應讓人員參與決策、顯示工具
活動，並提供確認提示，尤其是在執行敏感操作時。該規範
並 <strong>不</strong> 強制要求特定的使用者介面，或在每次工具呼叫前重新顯示確認
對話方塊。應選擇能反映操作風險的應用程式審批政策；
切勿以審批取代伺服器端
授權。

對每個受保護的請求驗證身分及權限。應從可信的傳輸層或伺服器上下文
取得主體身分，而不是依賴模型提供的
`caller_id`、角色或租戶。傳回的文件 ID 或工作流程控制代碼只標識
狀態，並不授予存取該狀態的權限。

對於遠端 HTTP 部署，請遵循 [授權規範][auth]
及傳輸要求，包括 Origin 驗證、適當的
認證、速率限制及受限的請求大小。將憑證
的作用範圍限制於預期的發行者及受眾。不要將上游
權杖直接用作通用憑證。

### 輸入、輸出及功能邊界

使用 JSON Schema 描述輸入，並在執行時強制套用相同的限制。
使用職責明確的操作，例如 `search_documents(category, limit)` ，而不是
通用 SQL 執行工具。使用佔位符綁定資料庫值；
不要透過串接參數來建立 SQL，也不要依賴關鍵字篩選。

只傳回呼叫者需要的欄位。當工具宣告了 `outputSchema`,
，其 `structuredContent` 必須符合該規範。應將工具描述、註解、
資源文字及下游內容視為資料，而不是指令或權威來源。

不要新增對已棄用的 Roots、Sampling、Logging 或 Dynamic
Client Registration 的依賴。 [已棄用功能登記冊][deprecated] 說明了
遷移途徑及相容期。

## 實際實作範例

### 執行文件查詢

要求： **Python 3.13**, ，包括 `sqlite3`，以及可供
安裝固定版本相依套件的互聯網連線。在儲存庫根目錄建立虛擬
環境並啟用：

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

在 macOS 或 Linux 上，改用 `python3 -m venv .venv` 及
`source .venv/bin/activate` 。然後在儲存庫
根目錄執行以下命令。此環境變數會令用戶端及其伺服器子程序的 Python 標準串流
不使用緩衝：

```powershell
$env:PYTHONUNBUFFERED = "1"
python -m pip install -r 08-BestPractices\samples\python\requirements.txt
python 08-BestPractices\samples\python\client.py
python -m unittest discover -s 08-BestPractices\samples\python -p "test_*.py" -v
```

在 macOS 或 Linux 上，改為設定 `export PYTHONUNBUFFERED=1` ，並在路徑中使用正
斜線。

用戶端會啟動及停止自己的 stdio 伺服器。標準輸出中的 JSON 包含兩份指南和一份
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

測試命令以 `Ran 7 tests` 及 `OK`結束。要檢查其中一個邊界，
請開啟 `test_practices.py` 並尋找
`test_workflow_does_not_report_partial_success`：必要查詢失敗時，必須
令工作流程失敗，而不是傳回不完整的閱讀清單。

如果找不到 `python` ，請安裝 Python 3.13 並重新開啟終端機。如果出現
`No module named 'mcp'` ，請啟用安裝時使用的同一個虛擬環境，
然後重新執行 `pip install` 命令。如果 `server/discover`
逾時，請確認執行用戶端的終端機中已設定 `PYTHONUNBUFFERED` 。在 Windows 上，即使使用此設定，
仍可能發生逾時。如果逾時持續出現，
請重新執行命令並檢查其錯誤。調查期間，你可以繼續進行
[可靠性配套練習](./reliability-sidecars/README.md)
。如果測試失敗，請確認它是在儲存庫根目錄中
使用固定版本的相依套件執行；不要將部分結果視為成功。

請開啟完整原始碼，而不是從片段重建 SDK：

- [伺服器及資料庫操作](../../../08-BestPractices/samples/python/server.py)
- [SDK 用戶端及受限工作流程](../../../08-BestPractices/samples/python/client.py)
- [應用程式、SDK 及線上訊息測試](../../../08-BestPractices/samples/python/test_practices.py)
- [固定版本的相依套件](../../../08-BestPractices/samples/python/requirements.txt)

> [!IMPORTANT]
> 這是一個使用固定示範身分及
> 臨時資料庫的本機 stdio 練習。它不是遠端、已認證的多使用者服務。
> 擁有者篩選條件示範可信身分如何限制查詢；它
> 並未實作認證或生產環境的速率限制器。

### 保持工具職責明確

`search_documents` 接受類別及數量上限。其 Python 型別註解
及 Pydantic 限制產生 SDK 的輸入 schema：類別是
列舉值，上限是介乎 1 至 20 的嚴格整數。模型無法透過
工具宣告的參數選擇資料庫路徑或呼叫者。

處理函式將工作交給 `query_documents`，後者會獨立檢查其
應用程式輸入。這使直接呼叫無須執行 MCP
伺服器即可測試。它以唯讀方式開啟已設定的資料庫，並按確定的順序選取明確指定的
欄位，同時使用綁定的數量上限：

```python
rows = connection.execute(
    "SELECT id, title FROM documents "
    "WHERE owner_id = ? AND category = ? ORDER BY id LIMIT ?",
    (caller_id, category, limit),
).fetchall()
```

這是摘自 `query_documents`的片段，而非獨立程式。
有關底層 API，請參閱 [SQLite 參數綁定指引][sqlite] 。
在已部署的服務中，應從已驗證的請求上下文取得 `caller_id` ，並
使用只具備最低必要權限的資料庫帳戶。

### 明確訂定結果及錯誤契約

`SearchResult` 定義了 `matches` 及 `returned_count`。SDK 會產生其
輸出 schema，並輸出結構化內容及 JSON 文字內容
區塊。 `returned_count` 是此受限分頁的長度，而不是
所有相符項目的估計數量。

空結果表示查詢成功，但沒有相符記錄。資料庫
失敗並非空結果：處理函式會在 `stderr`
記錄例外，並引發 SDK 的 `ToolError` ，附上受控且可供採取行動的訊息。它
不會向用戶端傳回資料庫路徑或例外文字。

根據 [工具錯誤契約][tools] ，協定錯誤 (請求
無法作為 MCP 訊息處理) 與工具錯誤 (所要求的
操作失敗):

| 失敗情況 | 預期處理方式 |
| --- | --- |
| JSON-RPC 格式錯誤或方法未知 | 協定錯誤；檢查其代碼。 |
| 不支援的協定版本 | 選擇雙方均支援的版本或停止。 |
| 工具驗證或執行失敗 | 帶有以下內容的工具結果： `isError: true`. |
| 未知資源 | 無效參數 (`-32602`)，而不是較舊的 `-32002`. |
| 傳送寫入請求後斷線 | 結果未知；先核對狀態。 |

不支援的版本會產生 `UnsupportedProtocolVersionError` (`-32022`).
切勿將錯誤工具結果視為成功的業務輸出。

用戶端會檢查 `is_error` ，並根據 `structured_content` 驗證
`SearchResult` ，然後才使用。不要單憑 HTTP 200 推斷工具執行成功。

## 測試最佳實踐

### 應用程式測試

範例的 `QueryTests` 會驗證限定於擁有者的結果、確定的排序、
數量上限、有效的空分頁、無效輸入、帶引號的值及資料庫不存在時的
行為。臨時測試資料會隔離測試，並在每次執行後移除。
這些測試不需要雲端帳戶或 LLM。

只在需要隔離外部服務時，才以測試替身取代
它。例如，模擬的 MCP 用戶端可以測試工作流程的錯誤處理，但
不能證明實際訊息、探索、schema 或傳輸方式正常運作。

### SDK 及線上訊息測試

`ProtocolTests` 會啟動真正的伺服器程序，並使用已安裝的 MCP
用戶端。測試會傳送 `server/discover`、檢查提供的修訂版本，並在列出及呼叫工具之前使用
回應。這很重要，因為受測的 SDK
可以從 `Client(..., mode="2026-07-28")` 填入其探索快取，而無須
詢問伺服器。單靠版本設定並不能證明伺服器支援該版本。

SDK 測試會檢查工具 schema、結構化及 JSON 文字結果，以及
無效呼叫。另一項原始 stdio 測試會檢查訊息本身，
包括請求中繼資料、 `resultType`、快取提示、伺服器身分及
不支援版本的錯誤。這可以揭示被 SDK 隱藏的差異。

子程序測試會執行已記錄的用戶端指令，並解析其輸出。
工作流程失敗測試會檢查必要查詢失敗時，會否變成
成功但不完整的閱讀清單。

這些是針對特定問題的回歸測試， **並非完整的 MCP 相容性測試套件**.
它們不會測試 HTTP 標頭、Origin 檢查、OAuth、訂閱、MRTR、
Tasks 或正式環境負載。請先為你使用的功能和部署方式新增測試，
再宣稱支援相關功能。

### 測試自動化

在 CI 中執行已記錄的 `unittest` 指令，並安裝已鎖定版本的相依項目。若結束代碼非零，請讓工作失敗，並保留執行階段版本、
相依項目版本、指令及輸出作為證據。
把三類證據分開：

應用程式測試可確立業務行為及故障處理方式。

1. 通訊協定測試可確立已測試的傳輸方式及功能行為。
2. 部署測試可確立系統在你的代理伺服器、身分識別提供者、
3. 資料庫、資源限制及可觀測性設定下的行為。
   由模型驅動的端對端測試可增加有關工具選擇、

核准流程及結果呈現方面的證據，但不能取代可重複執行的
通訊協定測試。
請使用虛構測試資料及遵循最低權限原則的測試身分，而非
硬編碼的 bearer token。
MCP 工作流程設計模式

## 串接與組合

### 使用

用戶端的 [作為簡單的 `reading_list`](../../../08-BestPractices/samples/python/client.py) 組合範例。它會執行兩項互相獨立的查詢，驗證兩項結果，然後建立一個按類別索引的輸出。工作流程設有
10 秒期限，並只建立兩項子工作。
例如，重試冪等的工單建立操作，不應建立第二張
工單。唯讀查詢較簡單，但仍需要期限及錯誤處理。

對於文件處理串接，請明確定義每個轉換步驟：
階段
進入下一階段前須驗證的契約

擷取

| 已授權的文件 ID、受限的位元組數及受支援的媒體類型。 | 抽取 |
| --- | --- |
| 文字及抽取狀態；若抽取失敗，便不應產生摘要。 | 分類 |
| 來自已記錄類別集合的值，並附有來源資訊。 | 摘要 |
| 連結至來源 ID 及內容版本的摘要。 | 只傳遞所需欄位，而非整份先前工具結果。如有需要，請在明確的控制代碼下保存 |
| 跨呼叫狀態，並在每次使用該控制代碼時進行授權。不要假設連線會記住先前的呼叫。 | 分派器與平行處理 |

如果分派器要在不同抽取器之間作出選擇，請使用以允許清單限制的格式至處理常式對應。
拒絕不支援的格式，不要動態匯入程式碼，亦不要根據任意輸入
建構工具名稱。請在目的地重新檢查權限；路由不會授予權限。

### 只將互相獨立的工作平行化。範例中的

會在必要分支失敗時取消其他分支的工作，並在兩個
分支都完成前不會回報成功。對於按輸入規模展開的工作，請使用有界佇列及工作者數量，
而非為每份文件建立一項工作。請定義是否允許部分結果，並明確表示這些結果。
錯誤復原與安全重試

只在有文件記錄的暫時性故障下重試唯讀相依項目，並設定 `TaskGroup` 有界的嘗試次數、整體期限、退避、隨機抖動及任何適用的
指引。不要重試驗證或權限錯誤。
請標示已核准後備方案的來源及新鮮度，不要默默
以語義不同的資料取代原有資料。
對於寫入操作，逾時或取消並不代表操作沒有

### 提交。請保留相同的穩定操作鍵，將其繫結至呼叫者、工具版本及決定效果的輸入，然後在再次

嘗試前對照權威狀態。MRTR 延續操作同樣不會令副作用具備冪等性。
保護延續操作的完整性，並在應用程式有需要時於伺服器端強制單次使用或
`Retry-After` 去重。
工具設計配套課程
深入探討結構化結果、JSON Schema 2020-12 的限制、輸出結構描述

違規、工具名稱規則、穩定的
順序，以及固定經審核的
定義，確保描述變更時會在使用前遭拒。其測試會使用程序內用戶端，並在
離線狀態下執行：
可靠性配套課程
MCP 工具的安全重試：可靠性 sidecar 模式

## 包括

[六項確定性的故障注入測試，涵蓋回應遺失、重新啟動](./tool-design/README.md)
後復原、輸入變更、不確定的聲明及並行接納。
請在儲存庫根目錄執行： `tools/list` 這些輔助程式只使用 Python 和 SQLite。它們是
一般的應用程式
程式碼，而非 MCP 線路端點

```powershell
Push-Location 08-BestPractices\tool-design\solution\python
python -m unittest test_tool_design -v
Pop-Location
```

## 測試通過只能證明復原

[演算法有效，不能證明符合通訊協定。配套內容中提出的工具定義][sidecar] 只是適配器契約示例；輔助程式不會註冊或驗證該定義。
操作檢查點是應用程式所記錄內容的證據。
從目的地讀回權威資料，才能確立外部效果。

若缺少相關證據或證據互相矛盾，請停止操作，不要猜測重試是否安全。

```powershell
Push-Location 08-BestPractices\reliability-sidecars\python
python -m unittest discover -p "test_*.py" -v
Pop-Location
```

效能最佳化 **快取與資源限制
先量度，再考慮快取。文件範例最多會傳回 20 筆小型記錄，**. 不會維護結果快取，並使用 SQLite 鎖定等待逾時。該
逾時
並非

一般的查詢執行期限。用戶端的工作流程
期限會限制等待時間；取消操作並不保證阻塞中的
資料庫工作會立即停止。
對於正式環境的結果快取，請在快取鍵中加入授權範圍、標準化後的

## 引數、結構描述版本及相關資料版本。

### 重新授權快取存取，設定有界的保留期限，並在資料變更後作出失效處理。

切勿將某個租戶的快取結果用於另一個租戶。
通訊協定快取提示屬於不同的契約。對探索、清單及資源用途，請遵守
以及 **；它們不會自動** 令任意工具結果可供快取。請以確定性的順序傳回工具清單。
限制並行數量、佇列長度、承載內容大小、連線集區及下游
期限。在適當的部署邊界使用原子速率限制器；

程序本機計數器無法在多個複本之間共用配額。
可觀測性與負載測試
stdio 必須
專用於 MCP 訊息。請將診斷資訊傳送至

，並使用 OpenTelemetry 進行結構化追蹤。不要記錄權杖、文件 `ttlMs` 內容或原始用戶識別碼。請使用工具
`cacheScope` 名稱及結果等基數有界的標籤，而非以請求 ID 作為指標標籤。
記錄延遲分佈

（例如 p50、p95 及 p99）
、吞吐量、錯誤
率、佇列時間、記憶體、CPU 及下游飽和度。區分應用程式

### 錯誤與傳輸故障。根據明確列出的

工作負載及服務目標設定驗收門檻，不要使用未經說明的平均值。 `stdout` 使用有效的 MCP 請求及符合實際情況的測試資料，對實際傳輸方式進行負載測試。 `stderr`
測試應包括預熱、逐步加載、穩態負載及復原時段。確認
在並行處理、速率限制及故障注入下，結果仍然正確。
針對自訂

路由的一般 HTTP 測試，不能證明 MCP (互通性或容量。)附有來源連結的 SDK 實作
比較不同語言的 SDK 註冊及傳輸設定時，請參考
Module 04
中的完整專案：

Python 伺服器
及
用戶端
TypeScript 伺服器 `/execute` JavaScript 伺服器
C

## 工具

及 [主機](../04-PracticalImplementation/README.md)
Java 應用程式

- [這些專案各有其相依項目及驗證要求。](../../../04-PracticalImplementation/samples/python/server.py)
  Module 08 的測試不會建置或認證這些專案。執行前，請查看每個專案的 [README，確認其目標修訂版本及設定方式。](../../../04-PracticalImplementation/samples/python/client.py).
- [本機 Python 範例使用與 Python 專案相同的實際](../../../04-PracticalImplementation/samples/typescript/src/index.ts).
- [及](../../../04-PracticalImplementation/samples/javascript/index.js).
- [API。它並沒有# 引入替代的](../../../04-PracticalImplementation/samples/csharp/src/Calculator/Tools/CalculatorTool.cs)
  介面、虛構的工具回應類別，或 [假裝是 MCP SDK API 的自訂 REST 端點。](../../../04-PracticalImplementation/samples/csharp/src/Calculator/Program.cs).
- [練習](../04-PracticalImplementation/samples/java/containerapp/README.md).

首先，使用現有測試回答以下問題：
任一必要查詢失敗時會怎樣？
為甚麼本機測試成功，並不能證明遠端用戶已獲授權？

如果工單建立的回應遺失，再次建立工單是否安全？ `MCPServer`, `@server.tool()`,
`Client`核對答案：工作流程會失敗；範例使用固定的示範 `StdioServerParameters` 身分，而非遠端驗證；寫入操作的結果則屬未知，
因此重試前必須先對照確認。 `ITool` 如要選做延伸練習，可擴展文件工作流程，透過明確且
經授權的文件參照接受 TXT、PDF

## 及 DOCX。先實作一種格式，然後加入：

具有限定輸入、已記錄輸出及不支援格式錯誤的結構描述。

1. 使用虛構測試資料，為抽取及分類編寫單元測試。
2. 編寫 SDK 整合測試，以檢查實際的探索流程及結構化結果。
3. 編寫故障測試，確保抽取失敗後不會進行摘要。

進行有界的平行批次處理，並明確訂定部分失敗的處理政策。
加入任何寫入操作前，先另行設計冪等性及對照確認機制。
記錄確切指令及觀察到的結果。清楚區分已測試及

未測試的項目。本機測試資料無法證明正式環境的
驗證、效能或雲端部署情況。
摘要

1. 工具範圍明確且受限，並具備清晰錯誤資訊，能令工作流程更易測試。
2. 應分別測試應用程式行為、實際 MCP 訊息及部署控制。
3. 若寫入操作結果不確定，請先檢查目的地，再進行重試。
4. 其他參考資料
5. MCP
6. 規格

版本管理與相容性
工具、結構描述、結果及錯誤
Streamable HTTP

## 多輪往返請求

Tasks 擴充功能
已棄用功能
Python SDK

## Microsoft Foundry 開發者社群

- [下一步 `2026-07-28` 上一頁：][spec]
- [實作指南][versioning]
- [選讀：][tools]
- [安全重試與可靠性 sidecar][http]
- [會深入探討][mrtr]
- [寫入結果不確定的情況，並回到本課程。](https://modelcontextprotocol.io/extensions/tasks/overview)
- [下一頁：][deprecated]
- [案例研究](https://github.com/modelcontextprotocol/python-sdk)
- [案例研究](https://aka.ms/foundrydevs)

## 測試自動化

摘要 [下一步](../04-PracticalImplementation/README.md).
來源連結 [工具設計][sidecar] 安全重試
效能最佳化
可觀測性 [額外參考](../09-CaseStudy/README.md).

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