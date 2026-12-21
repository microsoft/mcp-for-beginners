# MCP 工具的安全重試：可靠性 sidecar 模式

沒有收到回應，不代表操作沒有發生。支援工單工具
可能已建立工單 `T-0001` 但在用戶端收到
結果之前失去連線。如果用戶端盲目重試，可能會建立 `T-0002`.

本課程會說明如何識別這種結果未明的情況、為預定操作保留一個穩定的
識別碼，並在再次嘗試前查核工單系統。隨附的 Python 練習可在本機使用標準程式庫
及 SQLite 執行。
。

> 本課程以 [MCP 規格 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**程度:** 中級。 **時間:** 60–120 分鐘，不包括設定及下載所需時間。
這個選修分支會跟隨 [MCP 開發最佳實踐](../README.md);
先完成文件查閱。你應熟悉閱讀 Python、
執行指令，以及辨識 MCP 工具和 JSON 物件。無需雲端帳戶
或模型 API 金鑰。

## 學習目標

完成本課程後，你將能夠：

- 解釋為何回應遺失不能證明寫入失敗。
- 區分操作鍵與請求、任務或工單 ID。
- 使用提供的測試比較盲目重試和有防護的重試。
- 判斷何時應核對結果，以及何時應停止而不重試。
- 區分任務、訂閱及進度的協定復原，與
  你自己的 sidecar 復原。

## 為何逾時代表「結果未明」

假設用戶端呼叫 `create_support_ticket` 並附上操作鍵
`op-login-ticket-0001`。操作鍵是某一項
預定操作的穩定識別碼；如需重試該操作，便會重用：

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

工單提交後、結果送達前，連線失敗。
用戶端只知道回覆遺失了，並不知道
工單是否遺失。重用操作鍵可讓工具找出並傳回
`T-0001` 原有結果，而非建立 `T-0002`.

## 可靠性 sidecar 的作用

可靠性 sidecar 是在工具周邊保留復原狀態的應用程式碼。它可以是
程式庫、中介軟件、以資料庫為後端的服務，或只是
工具實作的一部分。它不一定是獨立程序，
也不是 MCP 協定功能。

sidecar 有四項工作：

1. 在呼叫外部系統前儲存預定操作；
2. 只讓一個工作者認領該操作；
3. 記錄足夠狀態，以便在當機後復原；以及
4. 在結果未明時查核外部系統。

在 MCP `2026-07-28`中，MCP 沒有
協定層級的工作階段，因此操作鍵是一般工具引數，
並由持久化的應用程式狀態支援。同一模式亦適用於較早版本的
MCP。

## 解決不同問題的四種 ID

這些識別碼彼此相關，但不能互相替代：

| 識別碼 | 識別對象 | 重試後仍有效？ |
| --- | --- | --- |
| JSON-RPC ID | 一個請求及回覆 | 否；使用新的請求 ID |
| MCP Task ID | 一個長時間執行的任務 | 是；輪詢時保留該 ID |
| 操作鍵 | 一項預定操作 | 是；該操作重用同一鍵 |
| 工單 ID | 已儲存的結果 | 是；核實後傳回該結果 |

進度通知和追蹤內容有助於觀察請求。
取消會要求工作停止。以上都不能防止重複建立工單。

## 建立防護機制

在首次呼叫工具前建立操作鍵，並連同
工作流程一併儲存。每次嘗試建立同一預定工單時，都使用同一個鍵：

```json
{
  "operation_key": "op-login-ticket-0001",
  "title": "Cannot sign in"
}
```

不同的預定工單則使用新鍵。在正式環境中，請產生不透明且
難以猜測的值，不要把客戶資料放進鍵中。

以下是建議用於包裝輔助程式的 MCP 工具定義。
以下練習會呼叫一般 Python 方法：它不會註冊此
定義、驗證這些結構描述，或提供 MCP 線路端點。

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

已驗證的呼叫者身分來自伺服器上下文，而非
模型提供的工具輸入。每項已儲存操作都應限定於：

- 該呼叫者、租戶或服務帳戶；
- 工具名稱及版本；以及
- 定義外部操作之正規化輸入的雜湊值。

輸入雜湊值可回答一個簡單問題：「這次重試要求的是同一張
工單嗎？」如果該鍵已屬於另一個標題，就拒絕呼叫。
對已更改的輸入傳回先前結果，會掩蓋契約錯誤。

使用一次原子資料庫操作儲存認領記錄。「原子」表示兩個工作者
不可能同時看到空記錄，並都成為擁有者。如果另一個伺服器執行個體也可能收到重試，
只使用程序內鎖並不足夠。

工作流程會在操作仍處於 `planned`狀態時建立操作鍵。範例接着
會保存以下狀態：

- `claimed`：一名工作者已預留該操作；
- `completed`：工單系統已傳回結果；以及
- `verified`：從工單系統讀取資料後，確認了該結果。

即使工單已 `claimed` 建立，當機仍可能令已儲存的狀態停留在
。在外部證據確認結果前，應將所有非終止認領視為結果未明。
不要假設 `claimed` 代表「甚麼都沒有發生」。

## 重試前先復原

工具呼叫失敗時，先判斷已知情況，再向外部系統送出另一項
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

如果在呼叫工單 API 前驗證失敗，這就是已知的失敗。
不要以相同的無效輸入重試：先修正輸入。如果修正後
預定工單有所不同，便為該新操作建立新鍵。

如果請求可能已送達工單系統，先核對再處理。
核對是指將已儲存的認領記錄與權威工單
記錄比較。若找到且只找到一筆相符記錄，便傳回現有工單。
只有在確定工單不存在，而且下游契約
保證再次嘗試安全時，才重試。

「找不到」不一定代表已確定不存在。若供應商的
搜尋採用最終一致性，可能需要在有限時間內等待並再次查核。如果系統無法
搜尋、搜尋結果互相矛盾，或無法安全地去重另一次
嘗試，就停止並回報 `outcome unknown`。這種停止方式有時稱為
「失效關閉」：工作流程拒絕猜測。

## 證據、Tasks 與取消

工具回應會說明工具回報了甚麼。已儲存的檢查點會說明
工作流程記錄了甚麼。最有力的證據來自擁有該
結果的系統：在此例中，就是從工單系統讀取並找到且只找到一張
相符工單。

根據風險選擇相應證據。低風險通知可能只需供應商訊息 ID。
付款、部署及破壞性操作可能
需要供應商狀態、帳目記錄或人工審查證據。

MCP Tasks 擴充功能可配合此模式處理長時間執行的工作。Task
ID 讓用戶端在斷線後繼續輪詢，但它不會識別
或為工單本身去重。使用 Tasks 時，各識別碼的關係如下：
：

```text
operation key -> Task ID -> ticket ID -> verification evidence
```

取消是協作式要求，不是回復操作。即使已確認取消，仍可能
建立工單，因此結果未明時仍須
進行核對。

## 從不同等待方式中復原

sidecar 回答一個問題：我的寫入操作有沒有發生？MCP 2026-07-28 為
用戶端提供另外三種等待工作的方式，而每種方式失敗的情況都不同。它們都
無法替你回答這個問題：

| 模式 | MCP 機制 | 使用的串流 | 由誰啟動 | 失敗時會怎樣 | 用戶端接下來怎樣做 | 練習 |
| --- | --- | --- | --- | --- | --- | --- |
| <strong>稍後再詢問</strong> | Tasks 擴充功能， `io.modelcontextprotocol/tasks`：這是須自行選用的 Beta 擴充功能，並非核心協定。呼叫會傳回一個 task ID，供輪詢時使用 `tasks/get`. | 沒有串流保持開啟。每次輪詢都是獨立請求。 | 用戶端宣告使用該擴充功能。伺服器會按個別請求決定是否傳回 task。 | 取消 `tasks/cancel` 會在任務仍處於 `working`. | 狀態時獲確認。保留 task ID，並與操作鍵一同記錄。取消後，先核對再再次寫入。 | [Tasks 練習](../../05-AdvancedTopics/mcp-tasks/README.md#run-the-lab) |
| <strong>在目錄變更時通知我</strong> | 核心 `subscriptions/listen`. | listen 請求的長時間回應串流。 | 用戶端透過列出所需通知類型來啟動。 | 串流會在沒有結果的情況下結束。串流中斷期間發生的變更不會重播。 | 使用新的請求 ID 再次監聽，然後重新讀取你所依賴的記錄。 | [Subscriptions 練習](../../03-GettingStarted/19-subscriptions/README.md#handle-every-way-a-stream-ends) |
| <strong>告訴我這項請求的進度</strong> | 核心 `notifications/progress` 該請求的 `progressToken`. | 回應串流。 | 用戶端透過送出 `progressToken`來啟動。伺服器決定是否回報。 | 寫入已執行後，回覆遺失。 | 使用新的請求 ID 送出新請求，並使用 <strong>同一個</strong> 操作鍵。 | [Subscriptions 練習](../../03-GettingStarted/19-subscriptions/README.md#retry-a-lost-write-without-duplicating-it) |

請將兩個層次分開：

- <strong>協定機制</strong> 決定你接下來使用哪個請求、串流或控制代碼。
  回覆遺失後無法繼續接收：「回應串流中斷會令傳輸中的
  請求遺失；用戶端 <strong>必須</strong> 以新的請求 ID
  重新送出。」 ([變更記錄](https://modelcontextprotocol.io/specification/2026-07-28/changelog#major-changes)).
  若要在監聽串流中斷後繼續接收變更，須開啟新的串流；
  而 task ID 則讓你再次輪詢。
- **本機 sidecar 復原** 屬於工程實踐：操作鍵、
  原子認領、與記錄系統核對，以及在結果未明時停止。只有這一層能防止
  重試再次建立
  `T-0002`工單。無論協定如何運作，這都會在你的程式碼中執行。

以下追蹤記錄來自在記憶體傳輸環境中實際執行各項練習，
因此並未呈現真實網絡中斷。
[即時串流課程](../../05-AdvancedTopics/mcp-realtimestreaming/README.md#ask-again-later-tell-me-when-it-changes-or-tell-me-how-its-going)
會完整展示每個範例，以及用來擷取和檢查它們的指令。
每個摘錄每行顯示一則訊息，其中 `->` 表示由用戶端傳送至伺服器， `<-`
表示由伺服器傳送至用戶端， `XX` 表示測試中繼站丟棄的回覆，而 `#` 表示
用戶端應用程式所看到的內容。摘錄省略了 `jsonrpc`、請求中繼資料，以及
部分結果欄位；該課程會列出所有省略項目。

### 取消確認並不代表回復操作

摘錄自 [tasks-ask-again-later.json](../../../../05-AdvancedTopics/mcp-realtimestreaming/traces/tasks-ask-again-later.json),
，其中 `<taskId>` 會遮蔽隨機 ID：

```text
alice -> {"id":3,"method":"tasks/cancel","params":{"taskId":"<taskId>"}}
alice <- {"id":3,"result":{"resultType":"complete"}}
alice -> {"id":4,"method":"tasks/get","params":{"taskId":"<taskId>"}}
alice <- {"id":4,"result":{"resultType":"complete","taskId":"<taskId>","status":"working","statusMessage":"Gathering sources.","pollIntervalMs":250}}
```

**所示內容:** 伺服器確認了取消，而下一次輪詢仍然
顯示 `working`。
[Tasks 規格](https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#task-cancellation)
指出，確認後，狀態 "<strong>可以</strong> 仍然維持 `working` (或其他非終止狀態)
，而且 <strong>可以</strong> 最終進入除
`cancelled` 以外的終止狀態，前提是工作在取消生效前已完成。」如果
該工作是建立工單的寫入操作，你仍須進行核對。

### 錯過的變更不會重播

摘錄自 [subscriptions-catalog-changes.json](../../../../05-AdvancedTopics/mcp-realtimestreaming/traces/subscriptions-catalog-changes.json),
，在連線 `A`的 listen 串流 `listen-1` 中斷後：

```text
writer -> {"id":1,"method":"tools/call","params":{"name":"add_task","arguments":{"title":"Missed during disconnect"}}}
B      -> {"id":"listen-2","method":"subscriptions/listen","params":{"notifications":{"resourceSubscriptions":["board://tasks"]}}}
B      <- {"method":"notifications/subscriptions/acknowledged","params":{"_meta":{"io.modelcontextprotocol/subscriptionId":"listen-2"},"notifications":{"resourceSubscriptions":["board://tasks"]}}}
B      -> {"id":1,"method":"resources/read","params":{"uri":"board://tasks"}}
B      <- {"id":1,"result":{"contents":[{"text":"{\"revision\": 1, \"tasks\": [\"Missed during disconnect\"]}"}],"resultType":"complete"}}
B      #  app sees no events before the graceful close
```

**所示內容:** 新的串流有新的 ID 和新的確認，但
串流關閉期間完成的寫入操作，只會透過讀取取得。
將通知視為讀取記錄系統的提示，而非變更
記錄。

### 回覆遺失時，必須使用同一操作鍵

摘錄自 [progress-request-status.json](../../../../05-AdvancedTopics/mcp-realtimestreaming/traces/progress-request-status.json),
，測試中繼站會丟棄帶有操作鍵的 `add_task`:

```text
C -> {"id":3,"method":"tools/call","params":{"name":"add_task","arguments":{"title":"Ship","operation_key":"op-ship-0001"}}}
C <- {"method":"notifications/resources/updated","params":{"_meta":{"io.modelcontextprotocol/subscriptionId":"listen-1"},"uri":"board://tasks"}}
C XX {"id":3,"result":{"content":[{"text":"Added task 3: Ship"}],"resultType":"complete"}}
C #  app sees MCPError -32001: Request 'tools/call' timed out
C -> {"method":"notifications/cancelled","params":{"requestId":3,"reason":"timed out after 1s"}}
C -> {"id":4,"method":"tools/call","params":{"name":"add_task","arguments":{"title":"Ship","operation_key":"op-ship-0001"}}}
C <- {"id":4,"result":{"content":[{"text":"Already applied: Added task 3: Ship"}],"resultType":"complete"}}
```

**所示內容:** 這是以真實 MCP 訊息呈現的 `T-0001` 情況。寫入操作
在回覆遺失前已執行。重試會是新請求， (ID 為 4) ，但會使用相同的
操作鍵，因此伺服器會傳回原本的結果，而不會新增
第二個 task。 `-32001` 是 Python SDK 自身的逾時代碼，並非規格錯誤。

## 執行故障注入練習

範例使用兩個 SQLite 檔案：一個代表操作儲存區，另一個
代表外部工單系統。兩個檔案之間沒有跨檔案交易。故障會在工單提交後、
但 sidecar 記錄完成之前注入。
。

直接呼叫 Python 方法時，可傳入 `caller_id` 作為已驗證
伺服器上下文的替代值。不要將 `caller_id` 加入由模型控制的 MCP 輸入
結構描述。

執行測試前，先預測結果：

| 路徑 | 重試後的結果 | 工單數量 |
| --- | --- | --- |
| 盲目重試 | 失去回應後建立 `T-0002` 工單 `T-0001` | 2 |
| 具防護功能的重試 | 尋找並傳回 `T-0001` | 1 |

安裝 Python 3.13 及其標準 `sqlite3` 模組。從存放庫
根目錄執行：

```bash
cd 08-BestPractices/reliability-sidecars/python
python -m unittest discover -p "test_*.py" -v
```

在 Windows 上，同一組指令也可在 PowerShell 中執行；如有需要，請將
`python` 替換為 `py -3.13`。指令會以 `Ran 6 tests` 及 `OK`.
它會建立暫存 SQLite 檔案，並在測試後將其移除。

如果找不到 Python，請安裝 Python 3.13 並重新開啟終端機。如果
指令顯示 `No module named 'sqlite3'`，請使用
包含 SQLite 的 Python 安裝版本。如果找不到測試，請確認目前目錄是
`08-BestPractices/reliability-sidecars/python` ，然後重新執行指令。

六項測試顯示：

1. 盲目重試會建立重複項目；
2. 回應遺失並重新啟動後，可從持久化認領中復原一張票券；
3. 已驗證的重試會重用已儲存的結果；
4. 已變更的輸入或互相矛盾的外部證據會被拒絕；
5. 沒有外部證據的現有認領會安全地停止；以及
6. 並行認領只會容許一位擁有者，且不會令已驗證的結果倒退。

開啟範例：

- [Python 實作](../../../../08-BestPractices/reliability-sidecars/python/reliability_sidecar.py)
- [確定性測試](../../../../08-BestPractices/reliability-sidecars/python/test_reliability_sidecar.py)

追蹤 `test_guarded_retry_reconciles_after_response_loss` 在測試檔案中：
找出首次呼叫在哪裏遺失回應、重新啟動的 sidecar 在哪裏重用該金鑰，以及
票券數量和最終狀態的斷言。將其與
比較。然後說明為何為同一項操作使用新的 `test_naive_retry_repeats_a_committed_effect`會破壞防護機制。
金鑰

檢查你的說明：建立票券後，首次呼叫會留下持久化的 `claimed` 記錄
。重新啟動的 sidecar 會使用相同金鑰找到票券、傳回
結果 `T-0001`，並記錄 `verified`；票券數量維持在
一張。新金鑰代表不同的操作，無法復原該認領。

現在追蹤 `test_existing_claim_without_evidence_does_not_repeat_effect` 和
`test_same_key_with_different_input_is_rejected`。針對每種情況，記下
已儲存的狀態或已變更的輸入、引發的例外，以及是否會建立第二張
票券。將你的記錄與斷言比較：不確定的認領會引發
例外 `OperationInProgress`；已變更的輸入會引發 `OperationKeyConflict`,
例外，而兩種情況都不能成為再次建立票券的理由。衝突測試亦會
確認互不相符的外部證據會引發 `ReconciliationConflict`.

最後，構思你自己的寫入操作如何按操作金鑰查找目的地的
記錄。如果目的地無法確定是否已提交該操作，請說明你會如何向
操作人員呈現不確定的結果，而不是自行猜測。
結果

此範例刻意省略了過期認領租約。正式環境的接管
政策需要設定有時限的租約、以原子方式轉移擁有權，並在執行前再作一次
外部檢查。

## 可選的社群實作

Agent Enhancer Utilities 是這種應用程式層級模式的一種
社群實作。其規劃器會選擇復原方法，而其
檢查點會記錄認領和不確定結果狀態。領域工具或 MCP
伺服器仍會執行並驗證實際操作。此服務並非
MCP 規範的一部分，本課亦不要求使用此服務。

| 課堂概念 | Agent Enhancer 的部分 | 重要限制 |
| --- | --- | --- |
| 復原計劃 | `workflow-guard-planner` | 不會呼叫領域工具 |
| 認領及復原 | `workflow-checkpoint` | `external_proof` 保持 `false` |
| sidecar 的精確重播 | `lab.invoke_tool` | 使用獨立的冪等性金鑰 |
| 驗證實際操作 | 目的地搜尋/讀取核對 | 由領域 MCP 負責 |

若要精確重試同一個 sidecar 呼叫， `lab.invoke_tool` 會接受一個外層
`idempotency_key`。該金鑰識別的是 sidecar 呼叫，而不是用於票券的
業務 `operation_key` 金鑰。

已標記的公開合約及可選的網絡範例可於
此處查看：

- [Reliability Sidecar Contract v1](https://github.com/artiehinz/Agent-Enhancer-Utilities/blob/v1.6.0/docs/RELIABILITY_SIDECAR_CONTRACT_V1.md)
- [規劃器及模擬領域範例](https://github.com/artiehinz/Agent-Enhancer-Utilities/tree/v1.6.0/examples/reliability-sidecar)

這些連結展示的是應用程式模式，並不表示所
託管的服務符合 MCP `2026-07-28`，而檢查點狀態絕不能視為
票券的外部證明。

## 正式環境檢查清單

- [ ] 在首次嘗試外部操作前建立並儲存操作金鑰。
- [ ] 將金鑰綁定至呼叫者、工具版本及正規化輸入雜湊值。
- [ ] 拒絕使用現有金鑰但輸入已變更的請求。
- [ ] 透過共享儲存區的原子操作，只允許一位擁有者。
- [ ] 若下游供應商支援冪等性，請將金鑰轉交給它。
- [ ] 再次寫入前，先核對不確定的結果。
- [ ] 在整個重試期間保留已驗證的結果及證據。
- [ ] 若無法安全地確定外部操作結果，請停止並交由人員檢查。

## 摘要及後續步驟

逾時會令寫入操作的結果變得未知。請保持操作金鑰不變，
核實目的地的記錄；若缺少證據或證據互相矛盾，便停止。
本地範例展示的是應用程式復原，並非 MCP
端點或完整的正式環境實作。

上一頁： [MCP 開發最佳實踐](../README.md).
下一頁： [案例研究](../../09-CaseStudy/README.md).

## 參考資料

- [MCP 規範 `2026-07-28`](https://modelcontextprotocol.io/specification/2026-07-28)
- [MCP `2026-07-28` 工具指引](https://modelcontextprotocol.io/specification/2026-07-28/server/tools)
- [MCP Tasks 擴充功能](https://modelcontextprotocol.io/extensions/tasks/overview)
- [MCP `2026-07-28` 訂閱](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/subscriptions)
- [MCP `2026-07-28` 取消](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/cancellation)
- [MCP `2026-07-28` 變更記錄](https://modelcontextprotocol.io/specification/2026-07-28/changelog)
- [JSON-RPC 2.0 規範](https://www.jsonrpc.org/specification)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們力求準確，但請注意，自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議尋求專業人工翻譯。我們不對因使用本翻譯而引起的任何誤解或曲解承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->