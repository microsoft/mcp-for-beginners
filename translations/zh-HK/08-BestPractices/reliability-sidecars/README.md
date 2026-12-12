# MCP 工具的安全重試：可靠性旁路模式

沒有收到回覆，並不代表操作沒有發生。支援服務單的工具
可能會建立服務單 `T-0001` 然後在用戶端收到結果之前失去連線
結果。如果用戶端盲目重試，可能會建立 `T-0002`.

本課會說明如何識別這種結果未明的情況、為預定操作保留一個穩定的
識別碼，並在再次嘗試之前檢查服務單系統。配套的 Python 練習可在本機執行，只需使用標準程式庫
和 SQLite。
。

> 本課以 [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**程度:** 中級。 **時間:** 60–120 分鐘，不包括設定和下載。
這個可選分支會按 [MCP 開發最佳做法](../README.md);
先完成文件查找。你應該熟悉閱讀 Python、
執行命令，以及識別 MCP 工具和 JSON 物件。無需雲端帳戶
或模型 API 金鑰。

## 學習目標

完成本課後，你將能夠：

- 解釋為何回覆遺失並不能證明寫入失敗。
- 分辨操作金鑰與請求、任務或服務單 ID。
- 使用提供的測試，比較盲目重試與受控重試。
- 判斷何時應核對結果，以及何時應停止而非重試。
- 區分 Tasks、訂閱和進度的協定恢復機制，與
  你自己的旁路恢復機制。

## 為何逾時代表「結果未明」

假設用戶端呼叫 `create_support_ticket` 並使用操作金鑰
`op-login-ticket-0001`。操作金鑰是某個
預定操作的穩定識別碼；若該操作需要重試，便會重用這個識別碼：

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

服務單提交成功後、結果送達之前，連線中斷。
用戶端只知道回覆遺失了，並不知道
服務單是否不存在。重用操作金鑰可讓工具找到並傳回
`T-0001` 而不是建立新的服務單 `T-0002`.

## 可靠性旁路層的作用

可靠性旁路層是圍繞工具保存恢復狀態的應用程式碼。它可以是
程式庫、中介軟件、由資料庫支援的服務，或單純是
工具實作的一部分。它不一定要是獨立程序，
也不是 MCP 協定功能。

旁路層有四項工作：

1. 在呼叫外部系統之前，保存預定操作；
2. 只讓一個工作者認領該操作；
3. 記錄足夠的狀態，以便在當機後恢復；以及
4. 在結果未明時檢查外部系統。

在 MCP `2026-07-28`中，MCP 沒有
協定層級的工作階段，因此操作金鑰是一般工具引數，
並由持久化的應用程式狀態支援。同一模式亦適用於較早期的
MCP 版本。

## 用途各異的四種 ID

這些識別碼彼此相關，但不能互換：

| 識別碼 | 識別對象 | 重試後仍有效？ |
| --- | --- | --- |
| JSON-RPC ID | 一個請求及其回覆 | 否；使用新的請求 ID |
| MCP Task ID | 一項長時間執行的任務 | 是；輪詢時沿用 |
| 操作金鑰 | 一項預定操作 | 是；該操作重用同一金鑰 |
| 服務單 ID | 已儲存的結果 | 是；核實後傳回 |

進度通知和追蹤脈絡有助你觀察請求。
取消會要求工作停止。這些機制都不能防止建立重複服務單。

## 建立防護機制

在首次呼叫工具之前建立操作金鑰，並連同
工作流程一併保存。每次嘗試建立同一張預定服務單時，都使用同一金鑰：

```json
{
  "operation_key": "op-login-ticket-0001",
  "title": "Cannot sign in"
}
```

其他預定服務單則使用新金鑰。在正式環境中，請產生不透明且
難以猜測的值，而不要把客戶資料放進金鑰。

以下是為輔助工具設計的 MCP 工具定義提案。
以下練習會呼叫一般 Python 方法：它不會註冊此
定義、驗證這些結構描述，或公開 MCP 線路端點。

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

已驗證的呼叫者身分來自伺服器脈絡，而不是
模型提供的工具輸入。每項已儲存的操作都應限定於：

- 該呼叫者、租戶或服務帳戶；
- 工具名稱及版本；以及
- 用來界定外部操作的正規化輸入雜湊值。

輸入雜湊值可回答一個簡單問題：「這次重試要求建立的是同一張
服務單嗎？」如果該金鑰已對應不同標題，就拒絕呼叫。
若輸入已變更卻傳回舊結果，便會掩蓋合約錯誤。

使用一個原子資料庫操作保存認領狀態。「原子」代表兩個工作者
不能同時看到空白記錄，並且都成為擁有者。如果另一個伺服器執行個體可能收到重試，
只使用程序內鎖並不足夠。

工作流程會在操作 `planned`期間建立金鑰。範例接着
會保存以下狀態：

- `claimed`：一個工作者已預留該操作；
- `completed`：服務單系統已傳回結果；以及
- `verified`：讀取服務單系統後，結果已獲確認。

當機可能令已儲存狀態停留在 `claimed` 即使服務單已
建立。每項未達終結狀態的認領，都應視為結果未明，直至有外部證據
確認為止。不要假設 `claimed` 就代表「甚麼都沒有發生」。

## 重試前先恢復

工具呼叫失敗時，先判斷已知情況，再發出另一個外部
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

若在呼叫服務單 API 之前驗證失敗，便屬於已知失敗。
不要用相同的無效輸入重試：先修正輸入。如果修正內容改變了
預定服務單，就為這項新操作建立新的金鑰。

如果請求可能已送達服務單系統，先核對結果。
核對是指將已儲存的認領與權威服務單
記錄作比較。若找到且只找到一筆符合的記錄，就傳回現有服務單。
只有在確定服務單不存在，而且下游合約
確認再次嘗試安全時，才重試。

「找不到」未必代表結果已確定。若供應商的
搜尋採用最終一致性，可能需要在有限時間內等待並再次檢查。如果系統無法
搜尋、搜尋結果互相矛盾，或無法安全地去重另一次
嘗試，就停止並回報 `outcome unknown`。在此停止有時稱為
「安全失效」：工作流程拒絕猜測。

## 證據、Tasks 和取消

工具回覆說明工具回報了甚麼。已儲存的檢查點說明
工作流程記錄了甚麼。最有力的證據來自負責管理
結果的系統：在本例中，即從服務單系統讀取並找到且只找到一張符合條件的
服務單。

證據應與風險相稱。低風險通知可能只需供應商的
訊息 ID。付款、部署和破壞性操作可能
需要供應商狀態、分類帳或人工覆核的證據。

MCP Tasks 擴充功能可配合這種模式，用於長時間執行的工作。Task
ID 讓用戶端在斷線後恢復輪詢，但它並不能識別
或去重服務單本身。使用 Tasks 時，各種識別碼的關係
如下：

```text
operation key -> Task ID -> ticket ID -> verification evidence
```

取消屬於協作式操作，並非回滾。即使已確認取消，服務單仍可能
建立，因此結果未明時仍需
核對。

## 按不同等待方式恢復

旁路層只回答一個問題：我的寫入有沒有發生？MCP 2026-07-28 為用戶端提供了另外三種
等待工作的方式，而且每種方式都可能以不同方式失敗。它們都不會
替你回答這個問題：

| 模式 | MCP 機制 | 所用串流 | 由誰發起 | 失敗時會怎樣 | 用戶端接下來要做甚麼 | 實驗 |
| --- | --- | --- | --- | --- | --- | --- |
| <strong>稍後再問</strong> | Tasks 擴充功能， `io.modelcontextprotocol/tasks`：可選擇採用的 Beta 擴充功能，並非核心協定。呼叫會傳回一個 Task ID，供輪詢使用 `tasks/get`. | 沒有串流會一直保持開啟。每次輪詢都是獨立請求。 | 用戶端宣告採用該擴充功能。伺服器會按每個請求決定是否傳回 Task。 | 一個 `tasks/cancel` 會在 Task 仍然處於 `working`. | 狀態時獲確認。保留 Task ID，並與操作金鑰一併記錄。取消後，先核對再寫入。 | [Tasks 實驗](../../05-AdvancedTopics/mcp-tasks/README.md#run-the-lab) |
| <strong>目錄有變動時通知我</strong> | 核心 `subscriptions/listen`. | 監聽請求的長時間回應串流。 | 由用戶端指定想接收的通知類型。 | 串流結束時沒有結果。串流中斷期間發生的變更不會重播。 | 使用新的請求 ID 重新監聽，然後重新讀取你所依賴的記錄。 | [訂閱實驗](../../03-GettingStarted/19-subscriptions/README.md#handle-every-way-a-stream-ends) |
| <strong>告訴我這個請求的進度</strong> | 核心 `notifications/progress` 用於該請求 `progressToken`. | 該請求的回應串流。 | 由用戶端傳送 `progressToken`。伺服器自行決定是否回報。 | 寫入執行後，回覆遺失。 | 使用新的請求 ID 傳送新請求，並沿用 <strong>相同的</strong> 操作金鑰。 | [訂閱實驗](../../03-GettingStarted/19-subscriptions/README.md#retry-a-lost-write-without-duplicating-it) |

將兩個層次分開看：

- <strong>協定機制</strong> 決定接下來使用哪個請求、串流或控制代碼。
  遺失的回覆無法恢復：「回應串流中斷會令傳輸中的
  請求遺失；用戶端 <strong>必須</strong> 以新的請求重新發出，並使用新的請求
  ID」 ([變更記錄](https://modelcontextprotocol.io/specification/2026-07-28/changelog#major-changes)).
  若要在監聽串流中斷後繼續接收變更，你需要開啟新的串流，
  而 Task ID 則讓你可以再次輪詢。
- <strong>本機旁路層恢復</strong> 屬於工程實務：操作金鑰、
  原子認領、與記錄系統核對，以及在
  結果未明時停止。只有這一層能防止重試建立
  `T-0002`重複項目。無論協定如何運作，它都在你的程式碼中執行。

以下追蹤記錄來自透過記憶體內傳輸執行實驗的真實結果，
因此並沒有展示真正的網絡中斷。
[即時串流課程](../../05-AdvancedTopics/mcp-realtimestreaming/README.md#ask-again-later-tell-me-when-it-changes-or-tell-me-how-its-going)
會展示完整的每個例子，以及用來擷取和檢查記錄的命令。
每段摘錄每則訊息佔一行，並以 `->` 表示用戶端至伺服器的訊息， `<-`
表示伺服器至用戶端的訊息， `XX` 表示測試中繼器丟棄的回覆，並以 `#` 表示
用戶端應用程式所見的內容。摘錄省略了 `jsonrpc`、請求中繼資料，以及
部分結果欄位；該課程會列出所有省略項目。

### 取消確認並不代表回滾

摘錄自 [tasks-ask-again-later.json](../../../../05-AdvancedTopics/mcp-realtimestreaming/traces/tasks-ask-again-later.json),
其中 `<taskId>` 會隱去隨機 ID：

```text
alice -> {"id":3,"method":"tasks/cancel","params":{"taskId":"<taskId>"}}
alice <- {"id":3,"result":{"resultType":"complete"}}
alice -> {"id":4,"method":"tasks/get","params":{"taskId":"<taskId>"}}
alice <- {"id":4,"result":{"resultType":"complete","taskId":"<taskId>","status":"working","statusMessage":"Gathering sources.","pollIntervalMs":250}}
```

**內容說明:** 伺服器確認了取消，而下一次輪詢仍然
顯示 `working`。
[Tasks 規格](https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#task-cancellation)
指出狀態 "**MAY** 仍然是 `working` (，或其他非終結狀態)
在確認取消後；而且 **MAY** 最終轉為另一個終結狀態，而非
`cancelled` ，如果工作在取消生效前已完成。」如果
該工作是寫入服務單，你仍須核對結果。

### 錯過的變更不會重播

摘錄自 [subscriptions-catalog-changes.json](../../../../05-AdvancedTopics/mcp-realtimestreaming/traces/subscriptions-catalog-changes.json),
在連線 `A`的監聽串流 `listen-1` 中斷後：

```text
writer -> {"id":1,"method":"tools/call","params":{"name":"add_task","arguments":{"title":"Missed during disconnect"}}}
B      -> {"id":"listen-2","method":"subscriptions/listen","params":{"notifications":{"resourceSubscriptions":["board://tasks"]}}}
B      <- {"method":"notifications/subscriptions/acknowledged","params":{"_meta":{"io.modelcontextprotocol/subscriptionId":"listen-2"},"notifications":{"resourceSubscriptions":["board://tasks"]}}}
B      -> {"id":1,"method":"resources/read","params":{"uri":"board://tasks"}}
B      <- {"id":1,"result":{"contents":[{"text":"{\"revision\": 1, \"tasks\": [\"Missed during disconnect\"]}"}],"resultType":"complete"}}
B      #  app sees no events before the graceful close
```

**內容說明:** 新串流有新的 ID，也收到新的確認，但
串流未開啟期間完成的寫入，只會透過讀取取得。
應把通知視為讀取記錄系統的提示，而非變更
記錄。

### 回覆遺失時須使用相同操作金鑰

摘錄自 [progress-request-status.json](../../../../05-AdvancedTopics/mcp-realtimestreaming/traces/progress-request-status.json),
其中測試中繼器丟棄了帶有金鑰的 `add_task`:

```text
C -> {"id":3,"method":"tools/call","params":{"name":"add_task","arguments":{"title":"Ship","operation_key":"op-ship-0001"}}}
C <- {"method":"notifications/resources/updated","params":{"_meta":{"io.modelcontextprotocol/subscriptionId":"listen-1"},"uri":"board://tasks"}}
C XX {"id":3,"result":{"content":[{"text":"Added task 3: Ship"}],"resultType":"complete"}}
C #  app sees MCPError -32001: Request 'tools/call' timed out
C -> {"method":"notifications/cancelled","params":{"requestId":3,"reason":"timed out after 1s"}}
C -> {"id":4,"method":"tools/call","params":{"name":"add_task","arguments":{"title":"Ship","operation_key":"op-ship-0001"}}}
C <- {"id":4,"result":{"content":[{"text":"Already applied: Added task 3: Ship"}],"resultType":"complete"}}
```

**呼叫回覆:** 內容說明 `T-0001` 這是以真實 MCP 訊息呈現的
情況。寫入 (之前已執行，回覆才遺失。重試時會使用新的請求 ID) 4
並沿用相同的
操作金鑰，因此伺服器會傳回原有結果，而不會新增 `-32001` 第二個 Task。

## 是 Python SDK 自己的逾時代碼，並非規格錯誤。

執行故障注入練習
範例使用兩個 SQLite 檔案：一個代表操作儲存庫，另一個
代表外部服務單系統。兩個檔案之間沒有跨檔案交易。故障會在服務單提交後、
但旁路層記錄完成之前注入。

直接呼叫 Python 方法時，可接受 `caller_id` 作為已驗證
伺服器脈絡的替代值。不要把 `caller_id` 加入由模型控制的 MCP 輸入
結構描述。

執行測試前，先預測結果：

| 路徑 | 重試後的結果 | 服務單數量 |
| --- | --- | --- |
| 盲目重試 | 建立 `T-0002` 張服務單，回覆遺失後 `T-0001` | 2 |
| 受保障的重試 | 尋找並傳回 `T-0001` | 1 |

安裝 Python 3.13 及其標準 `sqlite3` 模組。從儲存庫
根目錄執行：

```bash
cd 08-BestPractices/reliability-sidecars/python
python -m unittest discover -p "test_*.py" -v
```

在 Windows 上，同一組指令亦可在 PowerShell 中執行；如有需要，請將
`python` 改為 `py -3.13`。指令會以 `Ran 6 tests` 及 `OK`.
作結。它會建立暫存 SQLite 檔案，並在測試後移除這些檔案。

如果找不到 Python，請安裝 Python 3.13 並重新開啟終端機。如果
指令顯示 `No module named 'sqlite3'`，請使用包含 SQLite 的 Python 安裝版本。如果找不到測試，請確認目前目錄是
，然後重新執行指令。
`08-BestPractices/reliability-sidecars/python` 六項測試顯示：

盲目重試會建立重複項目；

1. 回應遺失後重新啟動，可從持久化聲明中復原一張票券；
2. 經驗證的重試會重用已儲存的結果；
3. 輸入已變更或外部證據有衝突時，會拒絕操作；
4. 如有現存聲明但沒有外部證據，系統會安全地停止；以及
5. 並行聲明只會接納一位擁有者，而且不會使已驗證的結果倒退。
6. 開啟範例：

Python 實作

- [確定性測試](../../../../08-BestPractices/reliability-sidecars/python/reliability_sidecar.py)
- [查看測試檔案中的](../../../../08-BestPractices/reliability-sidecars/python/test_reliability_sidecar.py)

： `test_guarded_retry_reconciles_after_response_loss` 找出首次呼叫在哪裏遺失回應、重新啟動的 sidecar 在哪裏
重用該金鑰，以及票券數量和最終狀態的斷言。將它與
比較。然後解釋，為何為同一項操作使用新的
金鑰會令防護失效。 `test_naive_retry_repeats_a_committed_effect`檢查你的解釋：首次呼叫在建立票券後會留下持久化的
記錄。重新啟動的 sidecar 會使用相同金鑰找到票券，傳回

，並記錄 `claimed` ；票券數量維持在
一。新金鑰代表另一項操作，因此無法復原該聲明。
現在查看 `T-0001`和 `verified`。對每種情況，記下
已儲存的狀態或已變更的輸入、引發的例外，以及會否建立第二張票券。將你的筆記與斷言比較：不確定的聲明會引發

，輸入已變更則會引發 `test_existing_claim_without_evidence_does_not_repeat_effect` ，兩種情況都不足以構成再次建立票券的理由。衝突測試亦會檢查，當外部證據不符時會否引發
`test_same_key_with_different_input_is_rejected`。
最後，構思你自己的寫入操作可如何按操作金鑰查找目的地的
記錄。如果目的地無法確定操作是否已提交，請說明你會如何向操作人員呈報不確定的結果，而不是自行猜測。
此範例刻意省略過期聲明租約。正式環境的接管 `OperationInProgress`政策需要有時限的租約、原子式擁有權轉移，以及在執行前再次進行外部 `OperationKeyConflict`,
檢查。
可選的社群實作 `ReconciliationConflict`.

Agent Enhancer Utilities 是這種應用程式層模式的一種社群實作。它的規劃器會選擇復原方式，而其檢查點會記錄聲明和不確定結果的狀態。領域工具或 MCP 伺服器仍會執行並驗證實際操作。此服務並非 MCP 規格的一部分，亦非本課程所需。
課程概念
Agent Enhancer 元件
重要限制

復原計劃
不會呼叫領域工具
聲明與復原

## 維持

Sidecar 精確重播
使用獨立的冪等性金鑰
驗證實際操作
在目的地搜尋
讀回

| 由領域 MCP 負責 | 如要精確重試同一個 sidecar 呼叫， | 會接受一個外層 |
| --- | --- | --- |
| 。該金鑰識別 sidecar 呼叫；它並非用於票券的 | `workflow-guard-planner` | 業務 |
| 金鑰。 | `workflow-checkpoint` | `external_proof` 標記版公開合約及可選的網絡範例可在此處取得： `false` |
| Reliability Sidecar Contract v1 | `lab.invoke_tool` | 規劃器及模擬領域範例 |
| 這些連結展示的是應用程式模式，並不表示託管服務符合 MCP | 規格/，而且檢查點狀態絕不能視為票券的外部證明。 | 正式環境檢查清單 |

在首次嘗試外部操作之前，先建立並儲存操作金鑰。 `lab.invoke_tool` 將金鑰綁定至呼叫者、工具版本及正規化輸入雜湊值。
`idempotency_key`若現有金鑰所對應的輸入已變更，便拒絕操作。
透過共享儲存區中的原子操作，只接納一位擁有者。 `operation_key` 如果下游供應商支援冪等性，便將金鑰轉交給它。

再次寫入之前，先調和不確定的結果。
在整個重試時限內，保留已驗證的結果及證據。

- [如無法安全地確定外部操作結果，便停止並交由人手審查。](https://github.com/artiehinz/Agent-Enhancer-Utilities/blob/v1.6.0/docs/RELIABILITY_SIDECAR_CONTRACT_V1.md)
- [摘要及後續步驟](https://github.com/artiehinz/Agent-Enhancer-Utilities/tree/v1.6.0/examples/reliability-sidecar)

逾時會令寫入操作的結果變得未知。請保持操作金鑰不變，
驗證目的地的記錄；若證據缺失或有衝突，便停止。此處的本機範例示範的是應用程式層的復原，而非 MCP `2026-07-28`端點或完整的正式環境實作。
上一頁：

## MCP 開發最佳實務

- [ ] 下一頁：
- [ ] 案例研究
- [ ] 參考資料
- [ ] MCP 規格
- [ ] MCP
- [ ] 工具指引
- [ ] MCP Tasks 擴充功能
- [ ] MCP

## 訂閱

MCP
取消
MCP
變更記錄

JSON-RPC 2.0 規格 [JSON-RPC 2.0 規格](../README.md).
MCP Tasks 擴充功能 [MCP 工具指引](../../09-CaseStudy/README.md).

## MCP 取消

- [MCP 變更記錄 `2026-07-28`](https://modelcontextprotocol.io/specification/2026-07-28)
- [JSON-RPC 2.0 規格 `2026-07-28` JSON-RPC 2.0 規格](https://modelcontextprotocol.io/specification/2026-07-28/server/tools)
- [MCP 規格](https://modelcontextprotocol.io/extensions/tasks/overview)
- [MCP Tasks 擴充功能 `2026-07-28` MCP 工具指引](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/subscriptions)
- [MCP 取消 `2026-07-28` MCP 變更記錄](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/cancellation)
- [JSON-RPC 2.0 規格 `2026-07-28` MCP 規格](https://modelcontextprotocol.io/specification/2026-07-28/changelog)
- [JSON-RPC 2.0 規格](https://www.jsonrpc.org/specification)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件由 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻譯而成。雖然我們致力於確保準確性，但請注意，機器自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議進行專業人工翻譯。我們不對因使用本翻譯而產生的任何誤解或誤釋承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->