# MCP 工具的安全重試：可靠性側車模式

沒有收到回應，不代表動作沒有發生。支援工單工具
可能會建立工單 `T-0001` 接著在用戶端收到
結果前失去連線。如果用戶端盲目重試，可能會建立 `T-0002`.

本課程將說明如何辨識這種結果不確定的情況、為預期動作維持一個穩定的
識別碼，並在再次嘗試前檢查工單系統。隨附的 Python 練習會使用標準函式庫
和 SQLite 在本機執行。
和 SQLite。

> 本課程以 [MCP 規格 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**程度:** 中級。 **時間:** 60–120 分鐘，不含設定與下載時間。
這個選修分支遵循 [MCP 開發最佳實務](../README.md);
並先完成文件查閱。您應熟悉閱讀 Python、執行命令，以及辨識 MCP 工具和 JSON 物件。不需要雲端帳戶
或模型 API 金鑰。
或模型 API 金鑰。

## 學習目標

完成本課程後，您將能夠：

- 說明為什麼回應遺失不能證明寫入失敗。
- 區分操作金鑰與請求、工作或工單 ID。
- 使用提供的測試比較盲目重試與設有防護的重試。
- 判斷何時應核對結果，以及何時應停止而非重試。
- 區分工作、訂閱和進度的協定復原機制，與
  您自己的側車復原機制。

## 為什麼逾時代表「結果未知」

假設用戶端呼叫 `create_support_ticket` 並使用操作金鑰
`op-login-ticket-0001`。操作金鑰是單一
預期動作的穩定識別碼，若該動作必須重試，便重複使用此識別碼：

```mermaid
sequenceDiagram
    participant Client
    participant Tool as MCP tool
    participant Store as Operation store
    participant Tickets as Ticket system

    Client->>Tool: Create (op-login-ticket-0001)
    Tool->>Store: Claim key
    Store-->>Tool: Claimed
    Tool->>Tickets: Create ticket
    Tickets-->>Tool: Committed T-0001
    Tool--xClient: Reply lost
    Client->>Tool: Retry same key
    Tool->>Store: Read claim
    Tool->>Tickets: Find by key
    Tickets-->>Tool: Found T-0001
    Tool->>Store: Save verified result
    Tool-->>Client: Return T-0001
```

工單提交後、結果送達前，連線中斷。
用戶端只知道回覆遺失了，不知道工單
是否不存在。重複使用操作金鑰可讓工具找到並回傳
`T-0001` 而不是建立 `T-0002`.

## 可靠性側車的作用

可靠性側車是圍繞工具保存復原狀態的應用程式碼。它可能是
程式庫、中介軟體、以資料庫為基礎的服務，或只是
工具實作的一部分。它不一定要是獨立程序，
也不是 MCP 協定功能。

側車有四項工作：

1. 在呼叫外部系統之前，先儲存預期動作；
2. 只允許一個工作者認領該動作；
3. 記住足夠的狀態，以便在當機後復原；以及
4. 結果不確定時，檢查外部系統。

在 MCP `2026-07-28`中，MCP 沒有
協定層級的工作階段，因此操作金鑰是一般工具引數，
並由持久化的應用程式狀態支援。同樣的模式也適用於較早期的
MCP 版本。

## 用途各異的四種 ID

這些識別碼彼此相關，但不能互換：

| 識別碼 | 識別對象 | 重試後仍有效？ |
| --- | --- | --- |
| JSON-RPC ID | 單一請求與回應 | 否；使用新的請求 ID |
| MCP 工作 ID | 單一長時間執行的工作 | 是；輪詢時沿用 |
| 操作金鑰 | 單一預期動作 | 是；該動作重試時沿用 |
| 工單 ID | 已儲存的結果 | 是；驗證後回傳 |

進度通知和追蹤脈絡可協助您觀察請求。
取消會要求工作停止。這些機制都無法防止重複建立工單。

## 建立防護機制

在第一次呼叫工具前建立操作金鑰，並將它與
工作流程一併儲存。每次嘗試建立同一張預期工單時，都使用相同的金鑰：

```json
{
  "operation_key": "op-login-ticket-0001",
  "title": "Cannot sign in"
}
```

不同的預期工單應使用新的金鑰。在正式環境中，請產生不透明且
難以猜測的值，不要將客戶資料放入金鑰。

以下是為輔助工具設計的一份 MCP 工具定義提案。
下方的練習會呼叫一般 Python 方法：它不會註冊此
定義、驗證這些結構描述，也不會公開 MCP 線路端點。

```json
{
  "name": "create_support_ticket",
  "title": "Create support ticket",
  "description": "Creates or recovers one support ticket for an operation key.",
  "inputSchema": {
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "type": "object",
    "properties": {
      "operation_key": {
        "type": "string",
        "minLength": 16,
        "maxLength": 128,
        "description": "Stable key reused for the same intended action."
      },
      "title": {
        "type": "string",
        "minLength": 1,
        "maxLength": 200
      }
    },
    "required": ["operation_key", "title"],
    "additionalProperties": false
  },
  "outputSchema": {
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "type": "object",
    "properties": {
      "ticket_id": {
        "type": "string"
      },
      "operation_key": {
        "type": "string"
      },
      "status": {
        "type": "string",
        "const": "verified"
      }
    },
    "required": ["ticket_id", "operation_key", "status"],
    "additionalProperties": false
  }
}
```

已驗證的呼叫者身分來自伺服器脈絡，而非
模型提供的工具輸入。請將每筆儲存的操作限定於：

- 該呼叫者、租用戶或服務帳戶；
- 工具名稱與版本；以及
- 用來定義外部動作的正規化輸入雜湊值。

輸入雜湊值回答一個簡單問題：「這次重試要求的是同一張
工單嗎？」如果該金鑰已屬於不同的標題，就拒絕呼叫。
針對變更後的輸入回傳先前結果，會掩蓋契約錯誤。

使用單一原子資料庫操作儲存認領資訊。「原子」代表兩個工作者
不可能同時看到空白記錄，並同時成為擁有者。如果另一個伺服器執行個體也可能收到重試，
只使用程序內鎖並不足夠。

工作流程會在動作處於 `planned`時建立金鑰。範例接著
會保存以下狀態：

- `claimed`: 一個工作者已保留此操作；
- `completed`: 工單系統已回傳結果；以及
- `verified`: 從工單系統讀取資料後，確認了該結果。

當機可能會讓已儲存的狀態停留在 `claimed` ，即使工單已
建立。所有非終止狀態的認領，都應視為結果不確定，直到外部證據
確認結果為止。不要假設 `claimed` 代表「什麼事都沒發生」。

## 重試前先復原

工具呼叫失敗時，先判斷已知資訊，再傳送另一個外部
寫入：

```mermaid
flowchart TD
    A[Tool call failed] --> B{Before the external call?}
    B -- Yes --> C[Fix the cause; retry only when appropriate]
    B -- No or unsure --> D[Check the ticket system]
    D --> E{What was found?}
    E -- One match --> F[Verify and return it]
    E -- Proven absent --> G{Is another attempt safe?}
    G -- Yes --> H[Retry with the same key]
    G -- No --> I[Stop for review]
    E -- Unknown/conflict --> I
```

在呼叫工單 API 前發生的驗證失敗，是已知的失敗。
不要用相同的無效輸入重試：先修正輸入。如果修正改變了
預期工單，就為這個新動作建立新的金鑰。

如果請求可能已送達工單系統，請先核對。
核對是指將已儲存的認領資訊與權威工單
記錄進行比對。若恰好找到一筆相符記錄，就回傳既有工單。
只有在能確定工單不存在，且下游契約
保證再次嘗試安全時，才重試。

「查無資料」不一定代表已確認。若服務供應商的搜尋
具有最終一致性，可能需要有限等待後再次檢查。如果系統無法
搜尋、結果互相矛盾，或無法安全地去重後續
嘗試，就停止並回報 `outcome unknown`。有時會將此處的停止稱為
「故障時採取封閉策略」：工作流程拒絕猜測。

## 證據、工作與取消

工具回應說明工具回報了什麼。已儲存的檢查點說明
工作流程記錄了什麼。最有力的證據來自掌握
結果的系統：在此範例中，是從工單系統讀取資料，並找到恰好一筆
相符工單。

讓證據強度符合風險。對低風險通知而言，服務供應商的訊息 ID
可能就足夠了。付款、部署和破壞性操作可能
需要服務供應商狀態、帳本或人工審查等證據。

MCP Tasks 擴充功能可補足長時間執行工作的這種模式。工作
ID 可讓用戶端在中斷連線後繼續輪詢，但它不會識別
或去重工單本身。使用 Tasks 時，識別碼的關係
如下：

```text
operation key -> Task ID -> ticket ID -> verification evidence
```

取消是協作式的，不是回復操作。即使已確認取消，工單仍可能
建立，因此結果不確定時仍需進行
核對。

## 針對不同等待方式進行復原

側車回答一個問題：我的寫入是否已發生？MCP 2026-07-28 為
用戶端提供另外三種等待工作的方式，而且每種方式的失敗情況都不同。它們都不會
替您回答這個問題：

| 模式 | MCP 機制 | 使用的串流 | 由誰啟動 | 失敗時會發生什麼事 | 用戶端接下來要做什麼 | 實驗室 |
| --- | --- | --- | --- | --- | --- | --- |
| <strong>稍後再詢問</strong> | Tasks 擴充功能， `io.modelcontextprotocol/tasks`：需選擇加入的 Beta 擴充功能，並非核心協定。呼叫會回傳一個工作 ID，以供輪詢 `tasks/get`. | 不會維持任何開啟中的串流。每次輪詢都是獨立請求。 | 用戶端宣告使用此擴充功能。伺服器會針對每個請求決定是否回傳工作。 | 取消 `tasks/cancel` 是在工作仍處於 `working`. | 狀態時確認的。請將工作 ID 與操作金鑰一併保存。取消後，請先核對，再次寫入前不要直接重試。 | [Tasks 實驗室](../../05-AdvancedTopics/mcp-tasks/README.md#run-the-lab) |
| <strong>告訴我目錄何時變更</strong> | 核心 `subscriptions/listen`. | listen 請求的長時間回應串流。 | 由用戶端指定想接收的通知類型。 | 串流結束時不會有結果。串流中斷期間發生的變更不會重播。 | 使用新的請求 ID 再次監聽，然後重新讀取您所依賴的記錄。 | [訂閱實驗室](../../03-GettingStarted/19-subscriptions/README.md#handle-every-way-a-stream-ends) |
| <strong>告訴我這個請求的進度</strong> | 核心 `notifications/progress` 針對該請求的 `progressToken`. | 該請求的回應串流。 | 由用戶端傳送 `progressToken`。伺服器自行決定是否回報。 | 寫入執行後，回覆遺失了。 | 使用新的請求 ID 傳送新請求，並沿用 <strong>相同的</strong> 操作金鑰。 | [訂閱實驗室](../../03-GettingStarted/19-subscriptions/README.md#retry-a-lost-write-without-duplicating-it) |

將這兩個層次區分開來：

- <strong>協定機制</strong> 決定接下來要使用哪個請求、串流或控制代碼。
  遺失的回覆無法續接：「回應串流中斷會遺失進行中的
  請求；用戶端 **MUST** 以新的請求重新送出，並使用新的請求
  ID」 ([變更記錄](https://modelcontextprotocol.io/specification/2026-07-28/changelog#major-changes)).
  若要在監聽串流中斷後繼續接收變更，您必須開啟新的串流，
  而工作 ID 可讓您再次輪詢。
- <strong>本機側車復原</strong> 則是工程實務：操作金鑰、
  原子認領、與系統記錄核對，以及在結果未知時停止。只有這一層能防止重試建立
  重複工單
  `T-0002`。無論協定如何運作，這都會在您的程式碼中執行。

以下追蹤紀錄來自實驗室在記憶體內傳輸上的實際執行，因此
不會呈現真實的網路中斷。
[即時串流課程](../../05-AdvancedTopics/mcp-realtimestreaming/README.md#ask-again-later-tell-me-when-it-changes-or-tell-me-how-its-going)
會完整展示每個案例，以及擷取和檢查它們的命令。
每段摘錄每則訊息各占一行，其中 `->` 表示用戶端傳送至伺服器， `<-`
表示伺服器傳送至用戶端， `XX` 表示測試中繼站丟棄的回覆，而 `#` 表示
用戶端應用程式收到的內容。摘錄省略了 `jsonrpc`、請求中繼資料和
部分結果欄位；該課程列出了所有省略項目。

### 取消確認不代表回復操作

摘錄自 [tasks-ask-again-later.json](../../../../05-AdvancedTopics/mcp-realtimestreaming/traces/tasks-ask-again-later.json),
其中 `<taskId>` 會遮蔽隨機 ID：

```text
alice -> {"id":3,"method":"tasks/cancel","params":{"taskId":"<taskId>"}}
alice <- {"id":3,"result":{"resultType":"complete"}}
alice -> {"id":4,"method":"tasks/get","params":{"taskId":"<taskId>"}}
alice <- {"id":4,"result":{"resultType":"complete","taskId":"<taskId>","status":"working","statusMessage":"Gathering sources.","pollIntervalMs":250}}
```

**這段內容顯示:** 伺服器確認了取消，而下一次輪詢仍
顯示 `working`。
[Tasks 規格](https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#task-cancellation)
指出狀態 "**MAY** 仍維持 `working` (或其他非終止狀態)
；而且 **MAY** 最終進入其他終止狀態，而不一定是
`cancelled` ，前提是工作在取消生效前已完成。」如果
該工作是工單寫入，您仍然必須核對。

### 錯過的變更不會重播

摘錄自 [subscriptions-catalog-changes.json](../../../../05-AdvancedTopics/mcp-realtimestreaming/traces/subscriptions-catalog-changes.json),
在連線 `A`的監聽串流 `listen-1` 中斷之後：

```text
writer -> {"id":1,"method":"tools/call","params":{"name":"add_task","arguments":{"title":"Missed during disconnect"}}}
B      -> {"id":"listen-2","method":"subscriptions/listen","params":{"notifications":{"resourceSubscriptions":["board://tasks"]}}}
B      <- {"method":"notifications/subscriptions/acknowledged","params":{"_meta":{"io.modelcontextprotocol/subscriptionId":"listen-2"},"notifications":{"resourceSubscriptions":["board://tasks"]}}}
B      -> {"id":1,"method":"resources/read","params":{"uri":"board://tasks"}}
B      <- {"id":1,"result":{"contents":[{"text":"{\"revision\": 1, \"tasks\": [\"Missed during disconnect\"]}"}],"resultType":"complete"}}
B      #  app sees no events before the graceful close
```

**這段內容顯示:** 新串流使用新的 ID，並有新的確認回應，但
在串流未開啟期間完成的寫入，只能透過讀取取得。
應將通知視為讀取系統記錄的提示，而非變更
記錄。

### 回覆遺失時必須沿用相同的操作金鑰

摘錄自 [progress-request-status.json](../../../../05-AdvancedTopics/mcp-realtimestreaming/traces/progress-request-status.json),
其中測試中繼站丟棄了對具金鑰的 `add_task`:

```text
C -> {"id":3,"method":"tools/call","params":{"name":"add_task","arguments":{"title":"Ship","operation_key":"op-ship-0001"}}}
C <- {"method":"notifications/resources/updated","params":{"_meta":{"io.modelcontextprotocol/subscriptionId":"listen-1"},"uri":"board://tasks"}}
C XX {"id":3,"result":{"content":[{"text":"Added task 3: Ship"}],"resultType":"complete"}}
C #  app sees MCPError -32001: Request 'tools/call' timed out
C -> {"method":"notifications/cancelled","params":{"requestId":3,"reason":"timed out after 1s"}}
C -> {"id":4,"method":"tools/call","params":{"name":"add_task","arguments":{"title":"Ship","operation_key":"op-ship-0001"}}}
C <- {"id":4,"result":{"content":[{"text":"Already applied: Added task 3: Ship"}],"resultType":"complete"}}
```

**呼叫所回傳的回覆。這段內容顯示:** 這是以實際 MCP 訊息呈現的 `T-0001` 情境。寫入已在
回覆遺失前執行。重試會使用新的請求 (ID 4) ，但沿用相同的
操作金鑰，因此伺服器會回傳原始結果，而不會新增
第二個工作。 `-32001` 這是 Python SDK 自己的逾時代碼，不是規格錯誤。

## 執行故障注入練習

範例使用兩個 SQLite 檔案：一個代表操作儲存區，
另一個代表外部工單系統。兩個檔案之間沒有跨檔案交易。
故障會在工單提交後、
側車記錄完成前注入。

直接呼叫 Python 方法時，可接受 `caller_id` 作為已驗證伺服器脈絡的替代值。請勿將
加入由模型控制的 MCP 輸入 `caller_id` 結構描述。
結構描述。

執行測試前先預測結果：

| 路徑 | 重試後的結果 | 工單數量 |
| --- | --- | --- |
| 盲目重試 | 在回應遺失後建立 `T-0002` 工單 `T-0001` | 2 |
| 具防護機制的重試 | 找出並傳回 `T-0001` | 1 |

安裝 Python 3.13 及其標準 `sqlite3` 模組。請從儲存庫
根目錄執行：

```bash
cd 08-BestPractices/reliability-sidecars/python
python -m unittest discover -p "test_*.py" -v
```

在 Windows 上，相同的命令也能在 PowerShell 中執行；如有需要，請將
`python` 替換為 `py -3.13`。該命令會以 `Ran 6 tests` 結尾，並且 `OK`.
它會建立暫存的 SQLite 檔案，並在測試後將其移除。

如果找不到 Python，請安裝 Python 3.13 並重新開啟終端機。如果
命令回報 `No module named 'sqlite3'`，請使用
包含 SQLite 的 Python 安裝。如果找不到任何測試，請確認目前目錄是
`08-BestPractices/reliability-sidecars/python` ，然後重新執行命令。

這六項測試顯示：

1. 盲目重試會建立重複項目；
2. 回應遺失後重新啟動，會從持久化的認領中復原一張票券；
3. 經驗證的重試會重用已儲存的結果；
4. 輸入變更或外部證據衝突會遭到拒絕；
5. 沒有外部證據的現有認領會安全地停止；以及
6. 並行認領只會允許一位擁有者，且不會使已驗證的結果倒退。

開啟範例：

- [Python 實作](../../../../08-BestPractices/reliability-sidecars/python/reliability_sidecar.py)
- [確定性測試](../../../../08-BestPractices/reliability-sidecars/python/test_reliability_sidecar.py)

追蹤 `test_guarded_retry_reconciles_after_response_loss` 測試檔中的
找出第一次呼叫在哪裡遺失回應、重新啟動的 sidecar 在哪裡
重用金鑰，以及票券數量和最終狀態的斷言。將其與
進行比較 `test_naive_retry_repeats_a_committed_effect`。接著說明為什麼為相同
動作使用新金鑰會使防護機制失效。

檢查你的說明：建立票券後，第一次呼叫會留下持久化的 `claimed` 記錄
。重新啟動的 sidecar 會使用相同金鑰找到票券、傳回
，並記錄 `T-0001`；票券數量維持 `verified`一張
。新金鑰代表不同的操作，無法復原該認領。

現在追蹤 `test_existing_claim_without_evidence_does_not_repeat_effect` 和
`test_same_key_with_different_input_is_rejected`。針對每種情況，記下
已儲存的狀態或變更後的輸入、引發的例外，以及是否建立了第二張
票券。將你的筆記與斷言進行比較：狀態不確定的認領會引發
，輸入變更會引發 `OperationInProgress`，且這兩種情況都不能作為再次建立票券的理由。衝突測試也會 `OperationKeyConflict`,
確認不相符的外部證據會引發
。 `ReconciliationConflict`.

最後，構思你自己的寫入操作如何依操作金鑰查詢目的地的
記錄。如果目的地無法確認是否已提交該動作，請說明你會如何向
操作人員呈現不確定的結果，而不是自行猜測。
範例刻意省略過期認領租約。正式環境的接管

政策需要有期限的租約、原子化的所有權轉移，以及執行前的
另一項外部檢查。
選用的社群實作

## Agent Enhancer Utilities 是此

應用程式層級模式的一種社群實作。其規劃器會選擇復原方法，而
檢查點則會記錄認領和結果不確定的狀態。領域工具或 MCP
伺服器仍會執行並驗證實際動作。此服務並非
MCP 規範的一部分，也不是本課程的必要項目。
課程概念

| Agent Enhancer 元件 | 重要限制 | 復原計畫 |
| --- | --- | --- |
| 不會呼叫領域工具 | `workflow-guard-planner` | 認領與復原 |
| 會保留 | `workflow-checkpoint` | `external_proof` 精確的 sidecar 重播 `false` |
| 使用獨立的冪等性金鑰 | `lab.invoke_tool` | 驗證實際動作 |
| 目的地搜尋 | ／/讀取回傳值 | 由領域 MCP 負責 |

若要精確重試同一個 sidecar 呼叫， `lab.invoke_tool` 會接受一個外層
`idempotency_key`。該金鑰會識別 sidecar 呼叫；它不是
業務 `operation_key` 用於票券的

此處提供標記版的公開合約和選用的網路範例：
請參閱：

- [Reliability Sidecar Contract v1](https://github.com/artiehinz/Agent-Enhancer-Utilities/blob/v1.6.0/docs/RELIABILITY_SIDECAR_CONTRACT_V1.md)
- [規劃器與模擬領域範例](https://github.com/artiehinz/Agent-Enhancer-Utilities/tree/v1.6.0/examples/reliability-sidecar)

這些連結說明了此應用程式模式，並未聲稱
代管服務符合 MCP `2026-07-28`，而且檢查點狀態絕不算是
票券的外部證據。

## 正式環境檢查清單

- [ ] 在首次嘗試外部操作前建立並儲存操作金鑰。
- [ ] 將金鑰綁定至呼叫端、工具版本和正規化輸入雜湊值。
- [ ] 拒絕使用現有金鑰提交已變更的輸入。
- [ ] 透過共享儲存區的原子化操作，只允許一位擁有者。
- [ ] 下游供應商支援冪等性時，將金鑰轉送給它。
- [ ] 再次寫入前，先調和不確定的結果。
- [ ] 在整個重試期間保留已驗證的結果和證據。
- [ ] 若無法安全確認外部操作結果，請停止並交由人工審查。

## 摘要與後續步驟

逾時會使寫入結果變得未知。請維持操作金鑰不變，
驗證目的地的記錄；若缺少證據或有衝突，
請停止。本機範例展示的是應用程式復原，而非 MCP
端點或完整的正式環境實作。

上一頁： [MCP 開發最佳實務](../README.md).
下一頁： [案例研究](../../09-CaseStudy/README.md).

## 參考資料

- [MCP 規範 `2026-07-28`](https://modelcontextprotocol.io/specification/2026-07-28)
- [MCP `2026-07-28` 工具指南](https://modelcontextprotocol.io/specification/2026-07-28/server/tools)
- [MCP Tasks 擴充功能](https://modelcontextprotocol.io/extensions/tasks/overview)
- [MCP `2026-07-28` 訂閱](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/subscriptions)
- [MCP `2026-07-28` 取消](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/cancellation)
- [MCP `2026-07-28` 變更記錄](https://modelcontextprotocol.io/specification/2026-07-28/changelog)
- [JSON-RPC 2.0 規範](https://www.jsonrpc.org/specification)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
此文件已使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們努力追求準確性，但請注意自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應視為權威來源。對於關鍵資訊，建議採用專業人工翻譯。我們不對因使用此翻譯所產生的任何誤解或誤譯承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->