# MCP 工具的安全重試：可靠性旁路模式

沒有收到回應，不代表動作沒有發生。支援工單工具
可能會建立工單 `T-0001` ，接著在用戶端收到
結果之前失去連線。如果用戶端不加判斷就重試，可能會建立 `T-0002`.

本課程將說明如何辨識這種結果不確定的情況、為預期動作保留一個穩定的
識別碼，並在再次嘗試前檢查工單系統。隨附的 Python 練習可在本機使用標準函式庫
與 SQLite 執行
。

> 本課程以 [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**程度:** 中級。 **時間:** 60–120 分鐘，不含設定與下載時間。
這個選修分支會依照 [MCP development best practices](../README.md);
先完成文件查找。你應熟悉閱讀 Python、
執行命令，以及辨識 MCP 工具和 JSON 物件。不需要雲端帳戶
或模型 API 金鑰。

## 學習目標

完成本課程後，你將能夠：

- 說明為什麼回應遺失不能證明寫入失敗。
- 區分操作金鑰與請求、工作或工單 ID。
- 使用提供的測試比較盲目重試與有防護的重試。
- 判斷何時應核對結果，以及何時應停止而非重試。
- 區分工作、訂閱與進度的通訊協定復原機制，和
  你自己的旁路復原機制。

## 為什麼逾時代表「結果未知」

假設用戶端呼叫 `create_support_ticket` 並帶上操作金鑰
`op-login-ticket-0001`。操作金鑰是某個預期動作的穩定識別碼；若必須重試該動作，就會重複使用此金鑰
：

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

工單已提交，但結果送達前連線中斷。
用戶端只知道回覆遺失，不知道
工單是否不存在。重複使用操作金鑰，工具就能找到並傳回
`T-0001` ，而非再建立 `T-0002`.

## 可靠性旁路的功能

可靠性旁路是用來在工具周圍保留復原狀態的應用程式碼。它可能是
函式庫、中介軟體、以資料庫為後端的服務，或只是
工具實作的一部分。它不一定要是獨立處理程序，
也不是 MCP 通訊協定的功能。

旁路有四項工作：

1. 呼叫外部系統前先儲存預期動作；
2. 只允許一個工作者取得該動作的處理權；
3. 記住足夠的狀態，以便在當機後復原；以及
4. 結果不確定時檢查外部系統。

在 MCP `2026-07-28`中，MCP 沒有
通訊協定層級的工作階段，因此操作金鑰是一般工具引數，
並由持久化的應用程式狀態支援。同樣的模式也適用於較早期的
MCP 版本。

## 解決不同問題的四種 ID

這些識別碼彼此相關，但不能互換：

| 識別碼 | 識別對象 | 重試後仍有效？ |
| --- | --- | --- |
| JSON-RPC ID | 一個請求與回應 | 否；請使用新的請求 ID |
| MCP 工作 ID | 一個長時間執行的工作 | 是；輪詢時沿用 |
| 操作金鑰 | 一個預期動作 | 是；該動作重試時重複使用 |
| 工單 ID | 已儲存的結果 | 是；驗證後傳回 |

進度通知與追蹤情境有助於觀察請求。
取消會要求工作停止。這些機制都無法防止建立重複工單。

## 建立防護機制

在第一次呼叫工具前建立操作金鑰，並與
工作流程一同儲存。每次嘗試建立同一張預期工單時，都使用相同的金鑰：

```json
{
  "operation_key": "op-login-ticket-0001",
  "title": "Cannot sign in"
}
```

不同的預期工單則使用新的金鑰。在正式環境中，請產生不透明、
難以猜測的值，不要把客戶資料放進金鑰。

以下是為輔助程式周邊的介接器提議的 MCP 工具定義。
下方的練習會呼叫一般 Python 方法：它不會註冊此定義、
驗證這些結構描述，也不會提供 MCP 線路端點。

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

經驗證的呼叫者身分來自伺服器情境，而非
模型提供的工具輸入。每項儲存的操作都應限定於：

- 該呼叫者、租戶或服務帳戶；
- 工具名稱與版本；以及
- 用來定義外部動作的正規化輸入雜湊值。

輸入雜湊值可以回答一個簡單問題：「這次重試要求建立的是同一張
工單嗎？」如果此金鑰已屬於不同標題，就拒絕呼叫。
針對已變更的輸入傳回先前結果，會掩蓋契約錯誤。

使用一次原子資料庫操作儲存處理權。「原子」表示兩個工作者
不能同時看到空白記錄，並都成為處理者。若另一個伺服器執行個體也可能收到重試，
只使用處理程序內的鎖並不足夠。

工作流程會在動作處於 `planned`時建立金鑰。範例接著
會保存以下狀態：

- `claimed`：一個工作者已保留此操作；
- `completed`：工單系統已傳回結果；以及
- `verified`：從工單系統讀取資料，確認結果。

即使工單已 `claimed` 建立，當機仍可能讓儲存的狀態停留在
。在外部證據確認結果前，所有尚未結束的處理權狀態都應視為不確定。
不要假設 `claimed` 代表「什麼都沒發生」。

## 重試前先復原

工具呼叫失敗時，在再次對外部系統執行寫入前，先判斷目前已知哪些資訊：
：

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

若在呼叫工單 API 前驗證失敗，這就是已知的失敗。
不要以相同的無效輸入重試：先修正輸入。如果修正後的內容改變了
預期工單，就為該新動作建立新金鑰。

如果請求可能已送達工單系統，先核對結果。
核對是將已儲存的處理權與權威工單
記錄比對。若找到且僅找到一筆相符記錄，就傳回既有工單。
只有在能確定工單不存在，而且下游契約
保證再次嘗試安全時，才重試。

「查無資料」不一定能定論。若供應商的搜尋具有最終一致性，
可能需要在有限時間內等待後再檢查一次。如果無法搜尋系統、
搜尋結果互相矛盾，或無法安全地避免重複，
就停止並回報 `outcome unknown`。這種停止方式有時稱為
「失敗即封閉」：工作流程拒絕猜測。

## 證據、工作與取消

工具回應說明工具回報了什麼。已儲存的檢查點說明
工作流程記錄了什麼。最有力的證據來自掌管
結果的系統：在此範例中，就是從工單系統讀取資料，並找到且僅找到一張
相符的工單。

證據應符合風險程度。低風險通知可能只需供應商訊息 ID。
付款、部署與破壞性動作可能
需要供應商狀態、分類帳或人工審查等證據。

MCP Tasks 擴充功能可搭配此模式，用於長時間執行的工作。工作
ID 讓用戶端在斷線後繼續輪詢，但它不會識別
或去重工單本身。使用 Tasks 時，這些識別碼的關係
如下：

```text
operation key -> Task ID -> ticket ID -> verification evidence
```

取消是協作式的，不會復原操作。即使已確認取消，工單仍可能
建立，因此結果不確定時仍須進行核對。
。

## 從各種等待方式中復原

旁路回答一個問題：我的寫入有發生嗎？MCP 2026-07-28 為
用戶端提供另外三種等待工作的方式，而每種方式的失敗情況都不同。它們都不會
替你回答這個問題：

| 模式 | MCP 機制 | 使用的串流 | 由誰啟動 | 失敗時會發生什麼事 | 用戶端接下來要做什麼 | 實驗室 |
| --- | --- | --- | --- | --- | --- | --- |
| <strong>稍後再問</strong> | Tasks 擴充功能， `io.modelcontextprotocol/tasks`：這是需由你選擇啟用的 Beta 擴充功能，不屬於核心通訊協定。呼叫會傳回工作 ID，供你輪詢 `tasks/get`. | 不會有串流持續開啟。每次輪詢都是獨立請求。 | 用戶端宣告要使用此擴充功能。伺服器會依個別請求決定是否傳回工作。 | 當工作仍在 `tasks/cancel` 時，會確認一個 `working`. | 將工作 ID 與操作金鑰一併保留。取消後，先核對結果，再次寫入。 | [Tasks 實驗室](../../05-AdvancedTopics/mcp-tasks/README.md#run-the-lab) |
| <strong>目錄變更時通知我</strong> | 核心 `subscriptions/listen`. | 監聽請求的長時間回應串流。 | 由用戶端指定想接收的通知類型。 | 串流結束時不會傳回結果。串流中斷期間發生的變更不會重播。 | 使用新的請求 ID 再次監聽，接著重新讀取所依賴的記錄。 | [訂閱實驗室](../../03-GettingStarted/19-subscriptions/README.md#handle-every-way-a-stream-ends) |
| <strong>告訴我這個請求的進度</strong> | 核心 `notifications/progress` 此請求的 `progressToken`. | 該請求的回應串流。 | 用戶端傳送 `progressToken`。伺服器會決定是否回報。 | 寫入已執行，但回覆遺失。 | 使用新的請求 ID 傳送新請求，並沿用 <strong>相同的</strong> 操作金鑰。 | [訂閱實驗室](../../03-GettingStarted/19-subscriptions/README.md#retry-a-lost-write-without-duplicating-it) |

請區分以下兩個層次：

- <strong>通訊協定機制</strong> 決定接下來使用哪個請求、串流或控制代碼。
  回覆遺失後無法接續：「回應串流中斷會遺失正在處理中的
  請求；用戶端 <strong>必須</strong> 以新的請求重新送出，並使用新的請求
  ID」 ([變更記錄](https://modelcontextprotocol.io/specification/2026-07-28/changelog#major-changes)).
  若監聽串流中斷後仍要接收變更，必須重新開啟串流，
  而工作 ID 讓你可以再次輪詢。
- <strong>本機旁路復原</strong> 則是工程實務：操作金鑰、
  原子處理權、與系統記錄核對，以及在
  結果未知時停止。只有這一層能避免重試時建立
  `T-0002`重複工單。無論通訊協定如何運作，這一層都在你的程式碼中執行。

以下追蹤記錄來自實驗室在記憶體內傳輸環境中的實際執行結果，
並非真實網路中斷的情況。
[即時串流課程](../../05-AdvancedTopics/mcp-realtimestreaming/README.md#ask-again-later-tell-me-when-it-changes-or-tell-me-how-its-going)
會完整展示每段追蹤記錄，以及擷取和檢查它們的命令。
每段摘錄都以每則訊息一行呈現， `->` 代表用戶端到伺服器， `<-`
代表伺服器到用戶端， `XX` 代表測試轉送器丟棄的回覆，而 `#` 代表
用戶端應用程式看到的內容。摘錄省略了 `jsonrpc`、請求中繼資料，以及
部分結果欄位；該課程會列出所有省略項目。

### 取消確認不等於復原

摘錄自 [tasks-ask-again-later.json](../../../../05-AdvancedTopics/mcp-realtimestreaming/traces/tasks-ask-again-later.json),
其中 `<taskId>` 會遮蔽隨機 ID：

```text
alice -> {"id":3,"method":"tasks/cancel","params":{"taskId":"<taskId>"}}
alice <- {"id":3,"result":{"resultType":"complete"}}
alice -> {"id":4,"method":"tasks/get","params":{"taskId":"<taskId>"}}
alice <- {"id":4,"result":{"resultType":"complete","taskId":"<taskId>","status":"working","statusMessage":"Gathering sources.","pollIntervalMs":250}}
```

**內容說明:** 伺服器確認了取消，而下一次輪詢仍
顯示 `working`。
[Tasks 規格](https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#task-cancellation)
指出狀態 "<strong>可以</strong> 保持為 `working` (或其他尚未結束的狀態)
。此外，確認取消後，狀態 <strong>也可能</strong> 最終轉為非
`cancelled` 終止狀態，因為工作可能在取消生效前就已完成。」如果
該工作是建立工單的寫入操作，你仍須核對結果。

### 錯過的變更不會重播

摘錄自 [subscriptions-catalog-changes.json](../../../../05-AdvancedTopics/mcp-realtimestreaming/traces/subscriptions-catalog-changes.json),
其中連線中斷後， `A`的監聽串流 `listen-1` 遭到丟棄：

```text
writer -> {"id":1,"method":"tools/call","params":{"name":"add_task","arguments":{"title":"Missed during disconnect"}}}
B      -> {"id":"listen-2","method":"subscriptions/listen","params":{"notifications":{"resourceSubscriptions":["board://tasks"]}}}
B      <- {"method":"notifications/subscriptions/acknowledged","params":{"_meta":{"io.modelcontextprotocol/subscriptionId":"listen-2"},"notifications":{"resourceSubscriptions":["board://tasks"]}}}
B      -> {"id":1,"method":"resources/read","params":{"uri":"board://tasks"}}
B      <- {"id":1,"result":{"contents":[{"text":"{\"revision\": 1, \"tasks\": [\"Missed during disconnect\"]}"}],"resultType":"complete"}}
B      #  app sees no events before the graceful close
```

**內容說明:** 新串流有新的 ID，也收到新的確認，但
串流未開啟期間發生的寫入，只能透過讀取取得。
應將通知視為讀取系統記錄的提示，而非變更
記錄檔。

### 回覆遺失時仍須使用相同的操作金鑰

摘錄自 [progress-request-status.json](../../../../05-AdvancedTopics/mcp-realtimestreaming/traces/progress-request-status.json),
其中測試轉送器丟棄了帶有金鑰的 `add_task`:

```text
C -> {"id":3,"method":"tools/call","params":{"name":"add_task","arguments":{"title":"Ship","operation_key":"op-ship-0001"}}}
C <- {"method":"notifications/resources/updated","params":{"_meta":{"io.modelcontextprotocol/subscriptionId":"listen-1"},"uri":"board://tasks"}}
C XX {"id":3,"result":{"content":[{"text":"Added task 3: Ship"}],"resultType":"complete"}}
C #  app sees MCPError -32001: Request 'tools/call' timed out
C -> {"method":"notifications/cancelled","params":{"requestId":3,"reason":"timed out after 1s"}}
C -> {"id":4,"method":"tools/call","params":{"name":"add_task","arguments":{"title":"Ship","operation_key":"op-ship-0001"}}}
C <- {"id":4,"result":{"content":[{"text":"Already applied: Added task 3: Ship"}],"resultType":"complete"}}
```

**回覆，內容說明:** 這是 `T-0001` 實際 MCP 訊息中的情況。寫入已
執行，之後回覆才遺失。重試會使用新的請求 (ID 4) ，並沿用相同的
操作金鑰，因此伺服器會傳回原始結果，而不會新增
第二個工作。 `-32001` 是 Python SDK 自己的逾時代碼，不是規格錯誤。

## 執行故障注入練習

範例使用兩個 SQLite 檔案：一個代表操作儲存區，另一個
代表外部工單系統。這兩個檔案之間沒有跨檔案交易。故障會在工單提交後、
但旁路記錄完成狀態前注入。
。

直接呼叫 Python 方法時，可傳入 `caller_id` 作為已驗證
伺服器情境的替代值。不要將 `caller_id` 加入由模型控制的 MCP 輸入
結構描述中。

執行測試前，先預測結果：

| 路徑 | 重試後的結果 | 工單數量 |
| --- | --- | --- |
| 盲目重試 | 在回應遺失後建立 `T-0002` 」 `T-0001` | 2 |
| 防護式重試 | 尋找並傳回 `T-0001` | 1 |

安裝 Python 3.13 及其標準 `sqlite3` 模組。從存放庫
根目錄執行：

```bash
cd 08-BestPractices/reliability-sidecars/python
python -m unittest discover -p "test_*.py" -v
```

在 Windows 上，也可以在 PowerShell 中執行相同的命令；如有需要，請將
`python` 替換為 `py -3.13`。命令結尾是 `Ran 6 tests` 和 `OK`.
它會建立暫存 SQLite 檔案，並在測試後將其移除。

如果找不到 Python，請安裝 Python 3.13 並重新開啟終端機。如果
命令回報 `No module named 'sqlite3'`，請使用
包含 SQLite 的 Python 安裝版本。如果找不到測試，請確認目前目錄是
`08-BestPractices/reliability-sidecars/python` ，然後重新執行命令。

這六項測試顯示：

1. 盲目重試會建立重複項目；
2. 回應遺失並重新啟動後，可從持久化認領中復原一張票券；
3. 經驗證的重試會重複使用已儲存的結果；
4. 輸入變更或外部證據衝突會遭到拒絕；
5. 沒有外部證據的既有認領會安全地停止；以及
6. 並行認領只會允許一個擁有者，且不會使已驗證的結果倒退。

開啟範例：

- [Python 實作](../../../../08-BestPractices/reliability-sidecars/python/reliability_sidecar.py)
- [決定性測試](../../../../08-BestPractices/reliability-sidecars/python/test_reliability_sidecar.py)

追蹤 `test_guarded_retry_reconciles_after_response_loss` 測試檔案中的
找出第一次呼叫在哪裡遺失回應、重新啟動的 sidecar 在哪裡
重複使用金鑰，以及票券數量和最終狀態的斷言。將其與
比較。接著說明為什麼使用新的 `test_naive_retry_repeats_a_committed_effect`會破壞防護機制。
金鑰執行相同動作

檢查你的說明：建立票券後，第一次呼叫會留下持久化的 `claimed` 記錄
。重新啟動的 sidecar 會使用相同的金鑰尋找票券，傳回
，並記錄 `T-0001`；票券數量維持在 `verified`。
一個新金鑰代表不同的操作，無法復原該項認領。

現在追蹤 `test_existing_claim_without_evidence_does_not_repeat_effect` 和
`test_same_key_with_different_input_is_rejected`。針對每個案例，記下
儲存的狀態或變更的輸入、引發的例外，以及是否建立了第二張
票券。將你的筆記與斷言比較：不確定的認領會
引發 `OperationInProgress`，輸入變更會引發 `OperationKeyConflict`,
，而這兩種情況都不足以證明應再建立一張票券。衝突測試也會
檢查不相符的外部證據是否會引發 `ReconciliationConflict`.

最後，構想你自己的寫入操作如何根據操作金鑰查詢目的地的
記錄。如果目的地無法確定是否已提交動作，請說明你會如何向
操作人員呈現不確定的結果，而不是自行猜測。
。

此範例刻意省略過期認領租約。正式環境中的接管
政策需要設定有期限的租約、以原子方式移轉擁有權，並在執行前
再次進行外部檢查。

## 選用的社群實作

Agent Enhancer Utilities 是此應用程式層級模式的一種社群實作。其
規劃器會選擇復原方法，而檢查點則會記錄認領和結果不確定的狀態。領域工具或 MCP
伺服器仍會執行並驗證實際動作。此服務並非
MCP 規格的一部分，本課程也不要求使用此服務。
。

| 課程概念 | Agent Enhancer 對應項目 | 重要限制 |
| --- | --- | --- |
| 復原計畫 | `workflow-guard-planner` | 不會呼叫領域工具 |
| 認領與復原 | `workflow-checkpoint` | `external_proof` 會保留 `false` |
| sidecar 精確重播 | `lab.invoke_tool` | 使用獨立的冪等性金鑰 |
| 驗證實際動作 | 目的地搜尋/回讀 | 由領域 MCP 負責 |

若要精確重試同一個 sidecar 呼叫， `lab.invoke_tool` 會接受一個外層
`idempotency_key`。該金鑰用來識別 sidecar 呼叫；它不是
業務 `operation_key` 操作中用於票券的金鑰。

標記版本的公開合約，以及選用的網路範例，可在
此處取得：

- [Reliability Sidecar Contract v1](https://github.com/artiehinz/Agent-Enhancer-Utilities/blob/v1.6.0/docs/RELIABILITY_SIDECAR_CONTRACT_V1.md)
- [Planner and mock-domain example](https://github.com/artiehinz/Agent-Enhancer-Utilities/tree/v1.6.0/examples/reliability-sidecar)

這些連結說明了應用程式模式，並未宣稱該
代管服務符合 MCP `2026-07-28`；檢查點狀態也絕不能視為
票券的外部證據。

## 正式環境檢查清單

- [ ] 在第一次嘗試外部操作之前建立並儲存操作金鑰。
- [ ] 將金鑰綁定至呼叫端、工具版本和正規化輸入雜湊值。
- [ ] 若既有金鑰對應的輸入有所變更，請拒絕該操作。
- [ ] 透過共用儲存區的原子操作，只允許一個擁有者。
- [ ] 下游提供者支援冪等性時，將金鑰傳遞給該提供者。
- [ ] 在再次寫入之前，先調和不確定的結果。
- [ ] 在整個重試期間保留已驗證的結果和證據。
- [ ] 若無法安全確認外部結果，請停止並交由人工審查。

## 摘要與後續步驟

逾時會使寫入結果變得未知。請維持操作金鑰不變，
驗證目的地的記錄；若缺少證據或證據
互相衝突，請停止。本機範例示範的是應用程式復原，而非 MCP
端點或完整的正式環境實作。

上一頁： [MCP 開發最佳實務](../README.md).
下一頁： [案例研究](../../09-CaseStudy/README.md).

## 參考資料

- [MCP 規格 `2026-07-28`](https://modelcontextprotocol.io/specification/2026-07-28)
- [MCP `2026-07-28` 工具指南](https://modelcontextprotocol.io/specification/2026-07-28/server/tools)
- [MCP Tasks 擴充功能](https://modelcontextprotocol.io/extensions/tasks/overview)
- [MCP `2026-07-28` 訂閱](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/subscriptions)
- [MCP `2026-07-28` 取消](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/cancellation)
- [MCP `2026-07-28` 變更記錄](https://modelcontextprotocol.io/specification/2026-07-28/changelog)
- [JSON-RPC 2.0 規格](https://www.jsonrpc.org/specification)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
此文件已使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們努力追求準確性，但請注意自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應視為權威來源。對於關鍵資訊，建議採用專業人工翻譯。我們不對因使用此翻譯所產生的任何誤解或誤譯承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->