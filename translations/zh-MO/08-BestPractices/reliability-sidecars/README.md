# MCP 工具的安全重試：可靠性 sidecar 模式

沒有收到回應，不代表動作沒有執行。支援工單工具
可能已建立工單 `T-0001` 但在用戶端收到結果之前失去連線
結果。如果用戶端盲目重試，可能會建立 `T-0002`.

本課程會示範如何識別這種結果不確定的情況，為預定執行的動作保留一個固定
識別碼，並在再次嘗試前檢查工單系統。隨附的 Python 練習可在本機使用標準程式庫
及 SQLite 執行。
。

> 本課程以 [MCP 規格 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**程度:** 中級。 **時間:** 60–120 分鐘，不包括設定及下載所需時間。
這個可選分支會按照 [MCP 開發最佳實踐](../README.md);
先完成文件查閱。你應能閱讀 Python、
執行命令，並識別 MCP 工具及 JSON 物件。無需雲端帳戶
或模型 API 金鑰。

## 學習目標

完成本課程後，你將能夠：

- 解釋為何回應遺失並不能證明寫入失敗。
- 區分操作鍵與請求、任務或工單 ID。
- 使用提供的測試，比較盲目重試與有防護的重試。
- 判斷何時應核對結果，以及何時應停止而非重試。
- 區分 Tasks、訂閱及進度的協定層復原，與
  你自己的 sidecar 復原。

## 為何逾時代表「結果未知」

假設用戶端呼叫 `create_support_ticket` 並使用操作鍵
`op-login-ticket-0001`。操作鍵是某個預定動作的固定識別碼，若必須重試該動作，便會重複使用：
預定執行的動作，並在必須重試該動作時重複使用：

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

工單已提交後，連線在結果送達之前中斷。
用戶端只知道沒有收到回覆，並不知道工單
是否不存在。重用操作鍵，可讓工具找到並傳回
`T-0001` 而非建立 `T-0002`.

## 可靠性 sidecar 的作用

可靠性 sidecar 是在工具周邊保留復原狀態的應用程式程式碼。它可以是
程式庫、中介軟件、以資料庫為後端的服務，或只是
工具實作的一部分。它不一定要是獨立程序，
也不是 MCP 協定功能。

sidecar 有四項工作：

1. 在呼叫外部系統前儲存預定執行的動作；
2. 只允許一個工作者認領該動作；
3. 記錄足夠狀態，以便在當機後復原；以及
4. 在結果不確定時檢查外部系統。

在 MCP `2026-07-28`中，MCP 沒有
協定層級的工作階段，因此操作鍵是一般工具參數，並由持久應用程式狀態提供支援。
同一模式亦適用於較早版本的
MCP。

## 解決不同問題的四種 ID

這些識別碼彼此相關，但不能互換：

| 識別碼 | 識別對象 | 重試後仍有效？ |
| --- | --- | --- |
| JSON-RPC ID | 一個請求及回應 | 否；使用新的請求 ID |
| MCP Task ID | 一項長時間執行的任務 | 是；輪詢時保留此 ID |
| 操作鍵 | 一項預定執行的動作 | 是；該動作重試時重複使用 |
| 工單 ID | 已儲存的結果 | 是；核實後傳回此 ID |

進度通知及追蹤脈絡有助你觀察請求。
取消會要求工作停止。以上都不能防止重複建立工單。

## 建立防護機制

在首次呼叫工具前建立操作鍵，並將它與工作流程一同儲存。
每次嘗試建立同一張預定工單時，都使用相同的鍵：

```json
{
  "operation_key": "op-login-ticket-0001",
  "title": "Cannot sign in"
}
```

不同的預定工單則使用新的鍵。在正式環境中，請產生不透明且
難以猜測的值，不要把客戶資料放進鍵內。

以下是供 helper 周邊介面使用的建議 MCP 工具定義。
以下練習會呼叫一般 Python 方法：它不會註冊此定義、
驗證這些結構描述，或公開 MCP 線上端點。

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
模型提供的工具輸入。每項已儲存的操作都應限定於：

- 該呼叫者、租戶或服務帳戶；
- 工具名稱及版本；以及
- 用來定義外部動作的標準化輸入雜湊值。

輸入雜湊值可回答一個簡單問題：「這次重試是否要求建立同一張
工單？」如果該鍵已屬於不同標題，便拒絕呼叫。
輸入變更後仍傳回之前的結果，會掩蓋合約錯誤。

以一次原子資料庫操作儲存認領資料。「原子」表示兩個工作者
不可能同時看到空白記錄，並同時成為擁有者。如果另一個伺服器執行個體也可能收到重試，
僅靠程序內鎖並不足夠。

工作流程會在動作處於 `planned`時建立鍵。範例接着
會持久儲存以下狀態：

- `claimed`：一名工作者已保留該操作；
- `completed`：工單系統已傳回結果；以及
- `verified`：從工單系統讀取資料後，確認了該結果。

即使工單已 `claimed` 建立，當機仍可能令已儲存狀態停留在
。在外部證據確認結果前，應將所有非終結認領視為不確定。
不要假設 `claimed` 代表「甚麼都沒有發生」。

## 重試前先復原

工具呼叫失敗時，先判斷已知情況，再向外部系統傳送另一項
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
不要以相同的無效輸入重試：先修正輸入。如果修正後
預定建立的工單有所不同，就為該新動作建立新鍵。

如果請求可能已送達工單系統，先核對結果。
核對是指將已儲存的認領資料與權威工單
記錄進行比較。若找到一筆且只有一筆相符記錄，便傳回現有工單。
只有在確定工單不存在，而且下游合約
容許安全地再次嘗試時，才重試。

「找不到」不一定代表已確定不存在。若服務供應商的搜尋具有最終一致性，
可能需要在有限時間內等待，然後再次檢查。如果無法搜尋系統、
搜尋結果互相矛盾，或無法安全地避免重複執行另一次
嘗試，就應停止並回報 `outcome unknown`。這種停止方式有時稱為
「失敗時採取封閉策略」：工作流程拒絕猜測。

## 證據、Tasks 及取消

工具回應說明工具回報了甚麼。已儲存的檢查點說明工作流程記錄了甚麼。
最有力的證據來自擁有該結果的系統：在本例中，從工單系統讀取資料，並找到一張且只有一張
相符的工單。
。

證據應與風險相符。對於低風險通知，供應商的訊息 ID 可能已足夠。
付款、部署及破壞性動作可能
需要供應商狀態、分類帳或人工審查等證據。

MCP Tasks 擴充功能可與此模式配合，用於長時間執行的工作。Task
ID 讓用戶端在中斷連線後恢復輪詢，但它不能識別
或去重工單本身。使用 Tasks 時，各種識別碼的關係如下：
：

```text
operation key -> Task ID -> ticket ID -> verification evidence
```

取消是協作式操作，而不是回滾。即使已確認取消，工單仍可能
建立，因此結果不確定時仍須
核對。

## 從不同等待方式中復原

sidecar 回答一個問題：我的寫入有沒有執行？MCP 2026-07-28 還提供了另外三種
等待工作的方法，而每種方法的失敗方式各有不同。它們都不會替你回答
這個問題：

| 模式 | MCP 機制 | 使用的串流 | 由誰啟動 | 失敗時會發生甚麼事 | 用戶端接着怎樣做 | 實驗 |
| --- | --- | --- | --- | --- | --- | --- |
| <strong>稍後再查詢</strong> | Tasks 擴充功能， `io.modelcontextprotocol/tasks`：這是你可選擇啟用的 Beta 擴充功能，並非核心協定。呼叫會傳回一個供輪詢使用的 task ID `tasks/get`. | 不會維持任何串流開啟。每次輪詢都是獨立請求。 | 用戶端宣告使用該擴充功能。伺服器會按每個請求決定是否傳回 task。 | 一項 `tasks/cancel` 仍在執行時收到確認 `working`. | 將 task ID 與操作鍵一併保留。取消後，先核對，再次寫入。 | [Tasks 實驗](../../05-AdvancedTopics/mcp-tasks/README.md#run-the-lab) |
| <strong>目錄變更時通知我</strong> | 核心 `subscriptions/listen`. | listen 請求的長時間回應串流。 | 由用戶端透過指定所需的通知類型啟動。 | 串流結束而沒有結果。串流中斷期間發生的變更不會重播。 | 使用新的請求 ID 再次監聽，然後重新讀取你所依賴的記錄。 | [訂閱實驗](../../03-GettingStarted/19-subscriptions/README.md#handle-every-way-a-stream-ends) |
| <strong>告訴我這項請求的進度</strong> | 核心 `notifications/progress` 用於該請求的 `progressToken`. | 該請求的回應串流。 | 由用戶端傳送一個 `progressToken`。伺服器會決定是否回報。 | 寫入執行後，回覆遺失。 | 以新的請求 ID 傳送新請求，並使用 <strong>相同的</strong> 操作鍵。 | [訂閱實驗](../../03-GettingStarted/19-subscriptions/README.md#retry-a-lost-write-without-duplicating-it) |

將兩個層面分開看：

- <strong>協定機制</strong> 決定你下一步使用哪個請求、串流或控制代碼。
  遺失的回覆無法恢復：「回應串流中斷會令正在處理的
  請求遺失；用戶端 **MUST** 以新的請求重新發出，並使用新的請求
  ID」 ([變更記錄](https://modelcontextprotocol.io/specification/2026-07-28/changelog#major-changes)).
  若要在監聽串流中斷後繼續接收變更，你必須開啟新的串流，
  而 task ID 則讓你再次輪詢。
- **本機 sidecar 復原** 屬於工程實踐：操作鍵、
  原子認領、與記錄系統核對，以及在結果未知時停止。只有這一層能避免重試建立
  重複項目
  `T-0002`。無論協定如何運作，這一層都會在你的程式碼中執行。

以下追蹤記錄來自各實驗在記憶體內傳輸上的實際執行結果，因此
並未顯示真正的網絡中斷。
[即時串流課程](../../05-AdvancedTopics/mcp-realtimestreaming/README.md#ask-again-later-tell-me-when-it-changes-or-tell-me-how-its-going)
會完整展示每個追蹤記錄，以及擷取和檢查它們所用的命令。
每段摘錄中，每行代表一則訊息， `->` 表示由用戶端傳送至伺服器， `<-`
表示由伺服器傳送至用戶端， `XX` 表示測試中繼器丟棄的回覆，而 `#` 表示
用戶端應用程式所見的內容。摘錄省略了 `jsonrpc`、請求中繼資料，以及
部分結果欄位；該課程會列出所有省略項目。

### 取消確認不代表回滾

摘錄自 [tasks-ask-again-later.json](../../../../05-AdvancedTopics/mcp-realtimestreaming/traces/tasks-ask-again-later.json),
其中 `<taskId>` 會隱去隨機 ID：

```text
alice -> {"id":3,"method":"tasks/cancel","params":{"taskId":"<taskId>"}}
alice <- {"id":3,"result":{"resultType":"complete"}}
alice -> {"id":4,"method":"tasks/get","params":{"taskId":"<taskId>"}}
alice <- {"id":4,"result":{"resultType":"complete","taskId":"<taskId>","status":"working","statusMessage":"Gathering sources.","pollIntervalMs":250}}
```

**顯示內容:** 伺服器確認了取消，而接下來的輪詢仍
顯示 `working`。
[Tasks 規格](https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#task-cancellation)
指出狀態 "**MAY** 維持 `working` (或其他非終結狀態)
，並且 **MAY** 最終變成除
`cancelled` 以外的終結狀態，前提是工作在取消生效前已完成。」如果
該工作是建立工單的寫入操作，你仍須核對。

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

**顯示內容:** 新的串流有新的 ID 及新的確認，但
在沒有串流開啟期間完成的寫入，只會透過讀取取得。
應把通知視為讀取記錄系統的提示，而非變更
記錄。

### 回覆遺失時須使用相同的操作鍵

摘錄自 [progress-request-status.json](../../../../05-AdvancedTopics/mcp-realtimestreaming/traces/progress-request-status.json),
其中測試中繼器會丟棄對帶鍵的 `add_task`:

```text
C -> {"id":3,"method":"tools/call","params":{"name":"add_task","arguments":{"title":"Ship","operation_key":"op-ship-0001"}}}
C <- {"method":"notifications/resources/updated","params":{"_meta":{"io.modelcontextprotocol/subscriptionId":"listen-1"},"uri":"board://tasks"}}
C XX {"id":3,"result":{"content":[{"text":"Added task 3: Ship"}],"resultType":"complete"}}
C #  app sees MCPError -32001: Request 'tools/call' timed out
C -> {"method":"notifications/cancelled","params":{"requestId":3,"reason":"timed out after 1s"}}
C -> {"id":4,"method":"tools/call","params":{"name":"add_task","arguments":{"title":"Ship","operation_key":"op-ship-0001"}}}
C <- {"id":4,"result":{"content":[{"text":"Already applied: Added task 3: Ship"}],"resultType":"complete"}}
```

**顯示內容:** 這是 `T-0001` 在真實 MCP 訊息中的情況。寫入操作
在回覆遺失前已執行。重試會是一個新的請求， (ID 為 4) 並使用相同的
操作鍵，因此伺服器會傳回原本的結果，而不會新增
第二項任務。 `-32001` 是 Python SDK 自己的逾時代碼，並非規格錯誤。

## 執行故障注入練習

範例使用兩個 SQLite 檔案：一個代表操作資料庫，
另一個代表外部工單系統。兩個檔案之間沒有共用交易。
故障會在工單提交後、但在
sidecar 記錄完成之前注入。

直接呼叫 Python 方法時，可使用 `caller_id` 作為已驗證伺服器
脈絡的代替值。不要將 `caller_id` 加入由模型控制的 MCP 輸入
結構描述。

執行測試前，先預測結果：

| 路徑 | 重試後的結果 | 工單數量 |
| --- | --- | --- |
| 盲目重試 | 在回應遺失後建立 `T-0002` 張工單 `T-0001` | 2 |
| 受保護的重試 | 尋找並傳回 `T-0001` | 1 |

安裝 Python 3.13 及其標準 `sqlite3` 模組。從儲存庫
根目錄執行：

```bash
cd 08-BestPractices/reliability-sidecars/python
python -m unittest discover -p "test_*.py" -v
```

在 Windows 上，相同指令可在 PowerShell 中執行；如有需要，請將
`python` 替換為 `py -3.13`。指令會以 `Ran 6 tests` 結束，並且 `OK`.
會建立暫存 SQLite 檔案，並在測試完成後將其刪除。

如果找不到 Python，請安裝 Python 3.13 並重新開啟終端機。如果
指令回報 `No module named 'sqlite3'`，請使用包含 SQLite 的
Python 安裝版本。如果找不到測試，請確認目前目錄是
`08-BestPractices/reliability-sidecars/python` ，然後重新執行指令。

這六項測試顯示：

1. 盲目重試會建立重複項目；
2. 回應遺失並重新啟動後，可從持久化認領中恢復一張工單；
3. 經驗證的重試會重用已儲存的結果；
4. 輸入變更或外部證據互相矛盾時會遭到拒絕；
5. 沒有外部證據的既有認領會安全地停止；以及
6. 並行認領只會允許一個擁有者，且不會使已驗證的結果倒退。

開啟範例：

- [Python 實作](../../../../08-BestPractices/reliability-sidecars/python/reliability_sidecar.py)
- [確定性測試](../../../../08-BestPractices/reliability-sidecars/python/test_reliability_sidecar.py)

追蹤 `test_guarded_retry_reconciles_after_response_loss` 測試檔案中的
找出首次呼叫在哪裡遺失回應、重新啟動的側車在哪裡
重用該鍵，以及工單數量和最終狀態的斷言。將
它與 `test_naive_retry_repeats_a_committed_effect`比較。然後說明，為什麼對相同動作使用新的
鍵會使防護失效。

檢查你的說明：建立工單後，首次呼叫會留下持久化的 `claimed` 記錄
。重新啟動的側車會使用相同的鍵找到工單，傳回
，並記錄 `T-0001`；工單數量維持 `verified`一張
。新鍵代表不同的操作，因此無法恢復該認領。

現在追蹤 `test_existing_claim_without_evidence_does_not_repeat_effect` 及
`test_same_key_with_different_input_is_rejected`。對每種情況，記下
已儲存的狀態或變更後的輸入、引發的例外，以及是否建立了第二張
工單。將你的筆記與斷言比較：認領狀態不確定時會引發
，輸入變更時會引發 `OperationInProgress`，而這兩種情況都不足以構成再次建立工單的理由。衝突測試亦 `OperationKeyConflict`,
會檢查外部證據不相符時是否引發
。 `ReconciliationConflict`.

最後，構思自己的寫入操作如何根據操作鍵查找目的地的
記錄。如果目的地無法確定動作是否已提交，請說明你會如何向
操作員呈現結果不確定的狀況，而不是自行猜測。
範例刻意省略了過期認領租約。正式環境的接管

政策需要有時限的租約、原子化的擁有權轉移，以及在執行前
再次進行外部檢查。
選用的社群實作

## 選用的社群實作

Agent Enhancer Utilities 是此應用程式層級模式的一種社群實作。其規劃器會選擇
復原方法，而檢查點會記錄認領及結果不確定的狀態。領域工具或 MCP
伺服器仍會執行並驗證實際動作。此服務並非
MCP 規格的一部分，本課程亦不要求使用。
這個服務並非本課程的必要項目。

| 課程概念 | Agent Enhancer 部分 | 重要限制 |
| --- | --- | --- |
| 復原計劃 | `workflow-guard-planner` | 不會呼叫領域工具 |
| 認領與復原 | `workflow-checkpoint` | `external_proof` 會維持 `false` |
| 側車的精確重播 | `lab.invoke_tool` | 使用獨立的冪等鍵 |
| 驗證實際動作 | 目的地搜尋/讀回 | 由領域 MCP 負責 |

若要精確重試同一次側車呼叫， `lab.invoke_tool` 會接受一個外層
`idempotency_key`。該鍵識別側車呼叫；它並非用於工單的
業務 `operation_key` 。

標記版本的公開合約及選用的網絡範例可在
此處取得：

- [可靠性側車合約 v1](https://github.com/artiehinz/Agent-Enhancer-Utilities/blob/v1.6.0/docs/RELIABILITY_SIDECAR_CONTRACT_V1.md)
- [規劃器及模擬領域範例](https://github.com/artiehinz/Agent-Enhancer-Utilities/tree/v1.6.0/examples/reliability-sidecar)

這些連結用作說明應用程式模式，並不表示
託管服務符合 MCP `2026-07-28`，檢查點狀態亦絕不能視為
工單的外部證明。

## 正式環境檢查清單

- [ ] 在首次嘗試外部操作前建立並儲存操作鍵。
- [ ] 將該鍵與呼叫者、工具版本及正規化輸入雜湊值綁定。
- [ ] 若既有鍵對應的輸入已變更，請拒絕該操作。
- [ ] 使用共享儲存區的原子操作，只允許一個擁有者。
- [ ] 若下游供應商支援冪等性，請將該鍵傳送給它。
- [ ] 再次寫入前，先核對結果不確定的操作。
- [ ] 在整個重試時段內保留已驗證的結果及證據。
- [ ] 若無法安全地確定外部操作結果，請停止並交由人工審核。

## 摘要及後續步驟

逾時會令寫入操作的結果變得不確定。請保持操作鍵不變，
驗證目的地的記錄；若缺少證據或證據互相矛盾，
便應停止。本機範例展示的是應用程式層級的復原，而非 MCP
端點或完整的正式環境實作。

上一頁： [MCP 開發最佳實務](../README.md).
下一頁： [案例研究](../../09-CaseStudy/README.md).

## 參考資料

- [MCP 規格 `2026-07-28`](https://modelcontextprotocol.io/specification/2026-07-28)
- [MCP `2026-07-28` 工具指引](https://modelcontextprotocol.io/specification/2026-07-28/server/tools)
- [MCP Tasks 擴充功能](https://modelcontextprotocol.io/extensions/tasks/overview)
- [MCP `2026-07-28` 訂閱](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/subscriptions)
- [MCP `2026-07-28` 取消](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/cancellation)
- [MCP `2026-07-28` 變更記錄](https://modelcontextprotocol.io/specification/2026-07-28/changelog)
- [JSON-RPC 2.0 規格](https://www.jsonrpc.org/specification)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們力求準確，但請注意，自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議尋求專業人工翻譯。我們不對因使用本翻譯而引起的任何誤解或曲解承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->