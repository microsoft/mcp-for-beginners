# MCP 開發最佳實務

[![MCP 開發最佳實務課程影片](../../../translated_images/zh-HK/09.d0f6d86c9d72134c.webp)](https://youtu.be/W56H9W7x-ao)

影片僅作補充。請參考以下具版本標記的指引和可執行範例
以了解目前的協定。

## 概覽

建置可靠的 Model Context Protocol (MCP) 工具時，請檢查三方面：
用戶端與伺服器之間的訊息、應用程式的行為，以及它呼叫的
外部服務。單靠單元測試通過，並不能證明
用戶端和伺服器可以通訊，亦不能證明部署已準備好投入生產環境。

本課程以 [MCP 規格 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
為目標。課程包括本機 Python MCP 伺服器和用戶端，以及可選的 SQLite
可靠性練習。範例使用虛構資料，不需要雲端
帳戶或模型 API 金鑰。

**程度:** 中級。 **所需時間:** 20–40 分鐘，不包括設定和下載時間。

## 開始之前

請先完成 [實作練習](../04-PracticalImplementation/README.md)
或同等程度的首個 MCP 伺服器和用戶端練習。你應熟悉
Python 函式、JSON 物件、命令列工具，以及 MCP 的術語
<em>用戶端</em>, <em>伺服器</em>, 和 <em>工具</em>. 你不需要具備生產環境部署經驗。

先完成以下文件查詢，再利用其測試，將每項
實務與可觀察的結果連結起來。完成知識測驗後，選擇
可選的可靠性課程，或繼續閱讀個案研究。

## 學習目標

完成本課程後，你將能夠：

- 設計輸入範圍有限、輸出結構化的專注型工具。
- 區分協定錯誤和工具執行失敗。
- 組合工具時不隱藏失敗，也不重複執行結果未明的寫入操作。
- 分別測試應用程式行為、用戶端與伺服器通訊，以及原始訊息
  內容。
- 規劃存取控制、監察、快取和效能測試，避免
  將練習誤當成生產環境部署。

## MCP 核心原則

MCP 使用 JSON-RPC 2.0 (要求會識別方法，並附有用來配對
回應的 ID)，而非像 REST 路由那樣的標準化路由集合，例如
`GET /tools` 或 `POST /mcp/execute`。對於 Streamable HTTP，請將 JSON-RPC 方法傳送至伺服器的 MCP POST 端點。對於 stdio，請透過伺服器程序的標準輸入和輸出串流，交換以換行符分隔的
訊息。
「軟件開發套件」

SDK (（software development kit）) 提供用來實作用戶端或
伺服器的程式碼。結構描述會說明輸入或輸出的形狀和限制。
授權會決定已識別的呼叫者是否可以執行某項操作。
當重複執行某項操作不會 <em>再次</em> 產生其效果時，該操作便是冪等的。

### 從探索和工具呼叫開始

本課程稍後的本機範例會依照以下步驟進行：

1. 用戶端會詢問伺服器支援哪些協定版本和功能。這個步驟稱為
   「探索」 *，並使用* 。 `server/discover`.
2. 用戶端會確認伺服器支援 `2026-07-28` ，然後呼叫
   `search_documents`。測試亦會檢查可用工具。
3. 伺服器會傳回結果；用戶端會檢查工具是否有錯誤，並在使用結果前
   驗證結果。

每個請求都會在名為
的中繼資料物件中，帶上協定版本、用戶端身分和用戶端 `_meta`功能。這些中繼資料並不能證明身分：受保護的操作仍須進行驗證和授權。
在此修訂版本中，請求不依賴 MCP 握手或協定工作階段。
對於 Streamable HTTP，請傳送

和 `MCP-Protocol-Version` 標頭。 `Mcp-Method` 另外亦請傳送
，以供 `Mcp-Name` 使用，並傳送 `tools/call`, `resources/read`。 `prompts/get`.
每個標頭值都必須與請求本文中的相應欄位相符。
本機練習使用 stdio，因此不會測試這些 HTTP 標頭。

### 按需要檢查的功能

範例只使用一小部分 MCP 功能。若應用程式加入其他
功能，請分別測試：

| 如果應用程式需要…… | 請檢查此行為 |
| --- | --- |
| 結果或可重用的回應 | `resultType` 是否為 `"complete"` 或 `"input_required"`，或 `"task"` （在已協商 Tasks 擴充功能時）。遇到不認識的值時，請拒絕該值。探索、清單和資源讀取都會附有快取提示： `ttlMs` 說明回應可重用多久，而 `cacheScope` 則說明回應可在哪些地方重用。 |
| 變更通知 | 使用 `subscriptions/listen`選擇啟用。變更通知與個別請求的進度更新互相獨立。 |
| 需要多次往返才能完成的請求 | 多次往返請求 (（MRTR）) 會以相同的 `requestState` 和新的 JSON-RPC ID 繼續進行。在信任該狀態之前，伺服器會驗證其完整性、呼叫者、來源請求及到期時間。 |
| 長時間執行的工作 | 請使用可選的 Tasks 擴充功能，而非來自 `2025-11-25`的實驗性 Tasks API。Task ID 並不能防止重複寫入。 |

請使用實作所選修訂版本的 SDK，然後測試實際傳輸方式所傳送的
訊息。單是成功匯入套件或設定版本，
並不能證明相容性。是否支援舊版用戶端是另一項
選擇，需另行測試。 [版本規則][versioning],
[傳輸繫結][http]和 [變更記錄][changelog] 提供詳細資料。

## MCP 官方最佳實務

### 用戶控制和授權

「 [tools 規格][tools] 」建議讓人在迴圈中參與、顯示工具
活動，並提供確認提示，尤其是執行敏感操作時。它
並 <strong>不</strong> 規定必須使用特定用戶介面，亦不規定每次呼叫工具前都要顯示新的確認
對話框。請根據操作風險選擇應用程式的核准政策；切勿以核准
取代伺服器
授權。

每次受保護請求都要驗證身分和權限。請從可信的傳輸或伺服器內容中取得主體，而非採用模型提供的
、角色或租戶。傳回的文件 ID 或工作流程控制代碼只用來識別
`caller_id`狀態，並不會授予存取權。
對於遠端 HTTP 部署，請遵循

授權規格 [和傳輸要求，包括 Origin 驗證、適當的][auth]
驗證、速率限制，以及限制請求大小。請將憑證的範圍
限制在預期的簽發者和對象。不要將上游
權杖當作通用憑證傳遞。
。

### 輸入、輸出和功能界限

使用 JSON Schema 說明輸入，並在執行時套用相同限制。
使用範圍狹窄的操作，例如 `search_documents(category, limit)` ，而非
通用 SQL 執行工具。請使用佔位符綁定資料庫值；
不要串接參數來組建 SQL，亦不要依賴關鍵字過濾。

只傳回呼叫者需要的欄位。當工具宣告了 `outputSchema`,
時， `structuredContent` 必須符合該宣告。請將工具描述、註釋、
資源文字和下游內容視為資料，而非指令或權限依據。

不要加入對已棄用 Roots、Sampling、Logging 或 Dynamic
Client Registration 的新依賴。 [已棄用功能登記冊][deprecated] 會說明
遷移途徑和相容時限。

## 實作範例

### 執行文件查詢

要求： **Python 3.13**, （包括 `sqlite3`），以及可連接互聯網以
安裝已固定版本的依賴項。請在儲存庫根目錄建立並啟用虛擬
環境：

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

在 macOS 或 Linux 上，請使用 `python3 -m venv .venv` ，並
`source .venv/bin/activate` 改為使用。然後在儲存庫根目錄執行以下命令。環境變數會令 Python 標準串流不設緩衝，以供
用戶端及其伺服器子程序使用：
在 macOS 或 Linux 上，請設定

```powershell
$env:PYTHONUNBUFFERED = "1"
python -m pip install -r 08-BestPractices\samples\python\requirements.txt
python 08-BestPractices\samples\python\client.py
python -m unittest discover -s 08-BestPractices\samples\python -p "test_*.py" -v
```

，並改用正斜線 `export PYTHONUNBUFFERED=1` 表示路徑。
。

用戶端會啟動及停止自己的 stdio 伺服器。標準輸出上的 JSON 包含兩份指南和一個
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

測試命令最後會顯示 `Ran 7 tests` 和 `OK`。若要檢查其中一個界限，
請開啟 `test_practices.py` 並尋找
`test_workflow_does_not_report_partial_success`：必要查詢失敗時，工作流程必須
失敗，而不是傳回不完整的閱讀清單。

如果找不到 `python` ，請安裝 Python 3.13 並重新開啟終端機。如果出現
`No module named 'mcp'` ，請啟用安裝時使用的同一個虛擬環境，然後重新執行
命令。如果 `pip install` 逾時，請確認執行 `server/discover`
用戶端的終端機已設定 `PYTHONUNBUFFERED` 。在 Windows 上，即使設定此項仍可能逾時。如果逾時
持續發生，請重新執行命令並檢查錯誤。調查期間，你可以先使用
。如果測試失敗，請確認是在儲存庫根目錄使用已固定版本的依賴項執行；不要將部分結果當作成功。
[可靠性配套教材](./reliability-sidecars/README.md)
。請開啟完整原始碼，而不要嘗試用片段重建 SDK：
。

。

- [伺服器和資料庫操作](../../../08-BestPractices/samples/python/server.py)
- [SDK 用戶端和有界工作流程](../../../08-BestPractices/samples/python/client.py)
- [應用程式、SDK 和線路測試](../../../08-BestPractices/samples/python/test_practices.py)
- [已固定版本的依賴項](../../../08-BestPractices/samples/python/requirements.txt)

> [!IMPORTANT]
> 這是使用固定示範身分和暫存資料庫的本機 stdio 練習。
> 它不是遠端、經驗證的多用戶服務。
> 擁有者篩選示範可信身分如何限制查詢範圍；
> 它並未實作驗證或生產環境速率限制器。

### 保持工具專注

`search_documents` 接受類別和限制數目。其 Python 型別註釋
及 Pydantic 限制會產生 SDK 的輸入結構描述：類別是列舉，限制數目是
介乎 1 至 20 的嚴格整數。模型無法透過工具宣告的參數選取
資料庫路徑或呼叫者。

處理常式會委派給 `query_documents`，由它獨立檢查
應用程式輸入。這樣便可在不執行 MCP 伺服器的情況下測試直接呼叫。它會以唯讀方式開啟已設定的資料庫，並以確定的順序和綁定的限制數目選取明確
指定的欄位：
。

```python
rows = connection.execute(
    "SELECT id, title FROM documents "
    "WHERE owner_id = ? AND category = ? ORDER BY id LIMIT ?",
    (caller_id, category, limit),
).fetchall()
```

這是 `query_documents`的摘錄，並非獨立程式。
請參閱 [SQLite 參數綁定指引][sqlite] ，了解底層 API。
在已部署的服務中，請從已驗證的請求內容中取得 `caller_id` ，並
使用權限符合最低所需要求的資料庫帳戶。

### 明確訂定結果和錯誤合約

`SearchResult` 定義 `matches` 和 `returned_count`。SDK 會生成其輸出結構描述，並同時輸出結構化內容和 JSON 文字內容
區塊。
。 `returned_count` 是這個有界頁面的項目數，而不是對
所有匹配項目的估算。

空結果代表查詢成功，但沒有匹配的記錄。資料庫
失敗不等於空結果：處理常式會在 `stderr`
上記錄例外，並拋出 SDK 的 `ToolError` ，附上受控且可採取行動的訊息。它
不會向用戶端傳回資料庫路徑或例外文字。

「 [工具錯誤合約][tools] 」區分協定錯誤 (（請求
無法作為 MCP 訊息處理）) 和工具錯誤 (（要求的
操作失敗）):

| 失敗情況 | 預期處理方式 |
| --- | --- |
| JSON-RPC 格式錯誤或方法不明 | 協定錯誤；檢查錯誤代碼。 |
| 不支援的協定版本 | 選擇雙方都支援的版本，否則停止。 |
| 工具驗證或執行失敗 | 工具結果包含 `isError: true`. |
| 資源不明 | 參數無效 (`-32602`)，而非較舊的 `-32002`. |
| 傳送寫入操作後中斷連線 | 結果不明；先進行核對。 |

不支援的版本會產生 `UnsupportedProtocolVersionError` (`-32022`).
切勿將錯誤工具結果當作成功的業務輸出。

用戶端會檢查 `is_error` 並依據 `structured_content` 驗證結果，然後才使用。
`SearchResult` 不要只憑 HTTP 200 推斷工具呼叫成功。

## 測試最佳實務

### 應用程式測試

範例中的 `QueryTests` 會驗證按擁有者範圍篩選的結果、確定的排序、
限制、有效的空頁、無效輸入、引號值，以及缺少資料庫時的
行為。暫存測試資源會隔離測試，並在每次執行後移除。
測試不需要雲端帳戶或 LLM。

只在需要隔離外部服務時，才以測試替身取代
該服務。例如，模擬的 MCP 用戶端可測試工作流程錯誤處理，但
無法證明實際訊息、探索、結構描述或傳輸方式正常運作。

### SDK 和線路測試

`ProtocolTests` 會啟動真正的伺服器程序，並使用已安裝的 MCP
用戶端。測試會傳送 `server/discover`、檢查伺服器提供的修訂版本，並使用
回應，然後列出和呼叫工具。這一點很重要，因為受測 SDK
可以從 `Client(..., mode="2026-07-28")` 填入探索快取，而無須
向伺服器查詢。單靠版本設定並不能證明伺服器支援該版本。

SDK 測試會檢查工具結構描述、結構化結果和 JSON 文字結果，以及
無效呼叫。另一項原始 stdio 測試會直接檢查訊息，
包括請求中繼資料、 `resultType`、快取提示、伺服器身分，以及
不支援版本時的錯誤。這樣可以揭示 SDK 所隱藏的差異。

子程序測試會執行文件所述的用戶端指令並解析其輸出。
工作流程失敗測試會檢查失敗的必要查詢會否變成
成功但不完整的閱讀清單。

這些是針對性的迴歸測試， **並非完整的 MCP 相容性測試套件**.
它們不會測試 HTTP 標頭、Origin 檢查、OAuth、訂閱、MRTR、
Tasks 或正式環境負載。請先為你使用的功能和部署方式加入測試，
才宣稱支援。

### 測試自動化

在 CI 中執行文件所述的 `unittest` 指令，並安裝指定版本的相依項目
。讓非零結束代碼令工作失敗，並保留執行階段版本、
相依項目版本、指令和輸出作為證據。

請將三類證據分開處理：

1. 應用程式測試用以確認業務行為和錯誤處理。
2. 協定測試用以確認已測試的傳輸方式和功能行為。
3. 部署測試用以確認在你的代理伺服器、身分識別提供者、
   資料庫、資源限制和可觀測性設定下的行為。

由模型驅動的端對端測試，可進一步提供有關工具選擇、
核准體驗和結果呈現的證據，但不能取代可重複執行的
協定測試。
請使用虛構測試資料和遵循最低權限原則的測試身分，而非
硬編碼的 bearer token。

## MCP 工作流程設計模式

### 鏈式處理與組合

使用 [用戶端的 `reading_list`](../../../08-BestPractices/samples/python/client.py) 作為簡單的
組合範例。它會執行兩次互相獨立的查詢，驗證兩個結果，
然後建立一個以類別為鍵的輸出。此工作流程設有
10 秒期限，並會建立剛好兩個子工作。

例如，重試具冪等性的票務建立操作時，不應建立第二張
票。唯讀查詢較簡單，但仍需要期限和錯誤
處理。

對於文件處理鏈，請明確定義每個轉換步驟：

| 階段 | 進入下一階段前要驗證的合約 |
| --- | --- |
| 擷取 | 已獲授權的文件 ID、大小受限的位元組資料，以及支援的媒體類型。 |
| 抽取 | 文字及抽取狀態；抽取失敗時不得產生摘要。 |
| 分類 | 來自已記錄類別集合的值，並附有來源資訊。 |
| 摘要 | 連結至來源 ID 和內容版本的摘要。 |

只傳遞所需欄位，而非整個先前的工具結果。如有需要，請將
跨呼叫狀態存放在明確的控制代碼下，並在每次使用時進行授權。
不要假設連線會記住先前的呼叫。

### 分派器與平行處理

如果分派器要在不同抽取器之間作出選擇，請使用允許清單限制格式至處理常式的
對應。拒絕不支援的格式，不要動態匯入程式碼，也不要根據任意輸入
構造工具名稱。請在目的地重新檢查權限；路由不會轉授權限。
路由不會轉授權限。

只將互相獨立的工作平行處理。範例會在必要分支失敗時 `TaskGroup` 取消同級
工作，並在兩個分支都完成前不會回報成功。對於按輸入大小展開的工作，請使用有界佇列和工作者數量，
而非為每份文件建立一個工作。請定義是否允許部分結果，並明確表示
部分結果。
並明確表示部分結果。

### 錯誤復原與安全重試

只有在記錄所述的暫時性失敗時，才重試唯讀相依項目，並設定
有限的嘗試次數、整體期限、退避、隨機抖動，以及任何適用的
`Retry-After` 指引。不要重試驗證或權限錯誤。
請標示已核准後備資料的來源和新鮮度，不要默默
以語義不同的資料取代。

對於寫入操作，逾時或取消並不能證明操作沒有
提交。沿用相同的穩定操作鍵，並將其繫結至呼叫者、工具版本
及決定效果的輸入，然後在再次嘗試前核對權威狀態。MRTR 延續操作同樣
不會令副作用具冪等性。
確保延續操作的完整性，並在應用程式有此要求時，於伺服器端強制單次使用或
重複資料刪除。

## 工具設計配套課程

[設計模型能選擇、用戶端可以信任的工具](./tool-design/README.md)
會深入探討結構化結果、JSON Schema 2020-12 的限制、輸出結構描述
違規、工具名稱規則、穩定 `tools/list` 排序，以及固定經審核的
定義，確保描述有變更時會在使用前拒絕。其測試會使用程序內用戶端離線執行：
其測試會使用程序內用戶端離線執行：

```powershell
Push-Location 08-BestPractices\tool-design\solution\python
python -m unittest test_tool_design -v
Pop-Location
```

## 可靠性配套課程

[MCP 工具的安全重試：可靠性 sidecar 模式][sidecar] 包括
六項確定性的故障注入測試，涵蓋回應遺失、重新啟動
復原、輸入變更、不確定的聲明，以及並行准入。

在儲存庫根目錄執行：

```powershell
Push-Location 08-BestPractices\reliability-sidecars\python
python -m unittest discover -p "test_*.py" -v
Pop-Location
```

這些輔助程式只使用 Python 和 SQLite。它們是 **一般的應用程式
程式碼，而非 MCP 線路端點**. 測試通過只證明復原
演算法有效，並不代表符合協定。配套課程提出的工具定義
展示了一份介面合約；輔助程式不會註冊或驗證該定義。

操作檢查點是應用程式記錄內容的證據。
從目的地讀回權威資料，才能確認外部效果。
若缺少該證據或證據互相矛盾，請停止操作，不要猜測
重試是否安全。

## 效能最佳化

### 快取與資源限制

先測量，再決定是否快取。文件範例最多回傳 20 筆小型記錄，
不會維護結果快取，並會使用 SQLite 鎖定等待逾時。該
逾時 <strong>並非</strong> 通用的查詢執行期限。用戶端的工作流程
期限會限制其等待時間；取消操作並不保證阻塞中的
資料庫工作會立即停止。

對於正式環境的結果快取，請將授權範圍、標準化
參數、結構描述版本，以及相關資料版本納入快取鍵。
存取快取時重新授權、設定有界保留期限，並在資料變更後使快取失效。
絕不可將一個租戶的快取結果用於另一個租戶。

協定快取提示屬於不同的合約。請遵從 `ttlMs` 和
`cacheScope` 用於探索、清單和資源；它們不會自動令
任意工具結果可以快取。請以確定性的順序回傳工具清單。

限制並行數、佇列長度、酬載大小、連線集區，以及下游
期限。在適當的部署邊界使用原子速率限制器；
程序本機計數器無法在多個副本之間共用配額。

### 可觀測性與負載測試

請確保 stdio `stdout` 專門用於 MCP 訊息。診斷資訊請傳送至 `stderr`
並使用 OpenTelemetry 進行結構化追蹤。不要記錄 token、文件
內容或原始使用者識別碼。請使用工具
名稱和結果等基數受限的標籤，而非將請求 ID 用作指標標籤。

記錄延遲分佈 (例如 p50、p95 和 p99)、輸送量、錯誤
率、佇列時間、記憶體、CPU 和下游飽和度。區分應用程式
錯誤和傳輸失敗。根據明確列出的
工作負載和服務目標設定驗收門檻，不要使用沒有解釋的平均值。

使用有效的 MCP 請求和符合實際情況的測試資料，對實際傳輸方式進行負載測試。
包括暖機、逐步加載、穩定負載和復原階段。確認
在並行處理、速率限制和注入故障時，結果仍然正確。
針對自訂 `/execute` 路由的一般 HTTP 測試，不能證明 MCP
互通性或容量。

## 附有來源連結的 SDK 實作

比較不同語言的 SDK 註冊和傳輸設定時，請使用 [Module 04](../04-PracticalImplementation/README.md)
中的完整專案：

- [Python 伺服器](../../../04-PracticalImplementation/samples/python/server.py)
  和 [用戶端](../../../04-PracticalImplementation/samples/python/client.py).
- [TypeScript 伺服器](../../../04-PracticalImplementation/samples/typescript/src/index.ts).
- [JavaScript 伺服器](../../../04-PracticalImplementation/samples/javascript/index.js).
- [C# 工具](../../../04-PracticalImplementation/samples/csharp/src/Calculator/Tools/CalculatorTool.cs)
  和 [主機](../../../04-PracticalImplementation/samples/csharp/src/Calculator/Program.cs).
- [Java 應用程式](../04-PracticalImplementation/samples/java/containerapp/README.md).

這些專案各自有相依項目和驗證要求。
Module 08 的測試不會建置或認證這些專案。執行前，請查看每個專案的
README，確認其目標修訂版本和設定方式。

本機 Python 範例使用與 Python 專案相同的實際 `MCPServer`, `@server.tool()`,
`Client`，以及 `StdioServerParameters` API。它不會
引入替代的 `ITool` 介面、虛構的工具回應類別，或
假扮成 MCP SDK API 的自訂 REST 端點。

## 練習

首先，使用現有測試回答以下問題：

1. 任何一項必要查詢失敗時會怎樣？
2. 為甚麼本機測試成功，不能證明遠端使用者已獲授權？
3. 如果票務建立回應遺失，再次建立票務是否安全？

答案是：工作流程會失敗；範例使用固定的示範
身分，而非遠端驗證；寫入操作的結果則未明，
因此重試前必須先核對。

如要選做延伸練習，可擴充文件工作流程，透過明確且
已獲授權的文件參照來接受 TXT、PDF
和 DOCX。先實作一種格式，然後加入：

1. 限制輸入範圍、記錄輸出內容並回報不支援格式的結構描述。
2. 使用虛構測試資料測試抽取和分類的單元測試。
3. 檢查實際探索和結構化結果的 SDK 整合測試。
4. 抽取失敗時會阻止摘要工作的故障測試。
5. 有明確部分失敗政策的有界平行批次處理。
6. 加入任何寫入操作前，另行設計冪等性和核對機制。

記錄精確指令和觀察到的結果。清楚區分已測試和
尚未測試的項目。本機測試資料不能證明正式環境的
驗證、效能或雲端部署情況。

## 摘要

具針對性且有限制的工具，以及明確的錯誤資訊，能令工作流程更易測試。
分別測試應用程式行為、實際 MCP 訊息和部署控制措施。
對於結果未明的寫入操作，請先檢查目的地，再重試。

## 其他參考資料

- [MCP `2026-07-28` 規格][spec]
- [版本管理與相容性][versioning]
- [工具、結構描述、結果和錯誤][tools]
- [Streamable HTTP][http]
- [多輪請求][mrtr]
- [Tasks 擴充功能](https://modelcontextprotocol.io/extensions/tasks/overview)
- [已棄用功能][deprecated]
- [Python SDK](https://github.com/modelcontextprotocol/python-sdk)
- [Microsoft Foundry 開發者社群](https://aka.ms/foundrydevs)

## 下一步

上一課： [實作指南](../04-PracticalImplementation/README.md).
選讀： [安全重試與可靠性 sidecar][sidecar] 會深入探討
結果未明的寫入操作，並回到本課。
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