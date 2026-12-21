# 安全重試 MCP 工具：可靠性 sidecar 模式

缺少回應並不代表操作沒有發生。支援工單工具
可能建立工單 `T-0001` 然後在用戶端收到
結果之前失去連線。如果用戶端盲目重試，可能會建立 `T-0002`.

本課會示範如何識別這種不確定結果、為預定操作保留一個穩定的
識別碼，並在再次嘗試之前查閱工單系統。
隨附的 Python 練習可在本機使用標準程式庫
和 SQLite 執行。

> 本課以 [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**程度:** 中級。 **時間:** 60–120 分鐘，不包括設定及下載。
這個選修部分會跟隨 [MCP development best practices](../README.md);
先完成文件查閱。你應熟悉閱讀 Python、
執行指令，以及識別 MCP 工具和 JSON 物件。無需雲端帳戶
或模型 API 金鑰。

## 學習目標

完成本課後，你將能夠：

- 解釋為何回應遺失並不能證明寫入失敗。
- 分辨操作鍵與請求、工作或工單 ID。
- 使用提供的測試比較盲目重試與有防護的重試。
- 判斷何時應核對結果，以及何時應停止而非重試。
- 分辨工作、訂閱和進度的協定復原與
  自己的 sidecar 復原。

## 為何逾時代表「結果未知」

假設用戶端呼叫 `create_support_ticket` 操作鍵
`op-login-ticket-0001`。操作鍵是代表某一個
預定操作的穩定識別碼，若必須重試該操作便會重用：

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

工單提交後、結果送達之前，連線失敗。
用戶端只知道回覆遺失，並不知道
工單是否不存在。重用操作鍵可讓工具找到並傳回
`T-0001` 而非建立 `T-0002`.

## 可靠性 sidecar 的作用

可靠性 sidecar 是在工具周邊保留復原狀態的應用程式碼。
它可以是程式庫、中介軟件、由資料庫支援的服務，或者只是
工具實作的一部分。它不一定要是獨立程序，
亦不是 MCP 協定功能。

sidecar 有四項工作：

1. 在呼叫外部系統前儲存預定操作；
2. 只讓一個工作者認領該操作；
3. 記錄足夠狀態以便在當機後復原；以及
4. 在結果不確定時查核外部系統。

在 MCP `2026-07-28`中，MCP 沒有
協定層級的工作階段，因此操作鍵是由持久應用程式狀態支援的一般工具引數
。同一模式亦適用於較早期的
MCP 版本。

## 四種用途各異的 ID

這些識別碼彼此相關，但不可互換：

| 識別碼 | 識別對象 | 重試後仍然有效？ |
| --- | --- | --- |
| JSON-RPC ID | 一個請求和回應 | 否；使用新的請求 ID |
| MCP Task ID | 一個長時間執行的工作 | 是；輪詢時保留它 |
| 操作鍵 | 一個預定操作 | 是；該操作重用它 |
| 工單 ID | 已儲存的結果 | 是；驗證後傳回它 |

進度通知和追蹤內容有助你觀察請求。
取消要求工作停止。以上都不能防止重複工單。

## 建立防護機制

在首次呼叫工具前建立操作鍵，並連同
工作流程一併儲存。每次嘗試建立同一張預定工單時，都使用同一個鍵：

```json
{
  "operation_key": "op-login-ticket-0001",
  "title": "Cannot sign in"
}
```

不同的預定工單要使用新鍵。在正式環境中，請產生不透明且
難以猜測的值，不要把客戶資料放進鍵內。

以下是為封裝 helper 的 adapter 建議的 MCP 工具定義。
下方練習會呼叫一般 Python 方法：它不會註冊此
定義、驗證這些結構描述，或提供 MCP wire 端點。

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

已驗證的呼叫者身分來自伺服器情境，而非
模型提供的工具輸入。每項已儲存操作的範圍限定於：

- 該呼叫者、租戶或服務帳戶；
- 工具名稱和版本；以及
- 定義外部操作的正規化輸入雜湊值。

輸入雜湊值回答一個簡單問題：「這次重試要求的是同一張
工單嗎？」如果該鍵已屬於不同標題，便拒絕呼叫。
對已變更的輸入傳回舊結果，會掩蓋合約錯誤。

以一項原子資料庫操作儲存認領。「原子」是指兩個工作者
不可能同時看到空記錄並同時成為擁有者。若另一個伺服器執行個體可能收到重試，僅靠程序本機
鎖並不足夠。

工作流程會在操作仍處於 `planned`時建立鍵。範例接着
會持久儲存以下狀態：

- `claimed`：一個工作者已保留該操作；
- `completed`：工單系統已傳回結果；以及
- `verified`：從工單系統讀取資料已確認該結果。

當機可能令已儲存狀態停留在 `claimed` 即使工單已
建立。在外部證據確定結果前，應把所有非終止認領視為不確定。不要假設
代表 `claimed` 「甚麼也沒有發生」。

## 重試前先復原

工具呼叫失敗時，在再次送出外部
寫入前，先判斷已知情況：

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

在呼叫工單 API 前驗證失敗，屬於已知失敗。
不要以同一個無效輸入重試：先修正它。如果修正令
預定工單有所改變，便為該新操作建立新鍵。

如果請求可能已送達工單系統，先核對。
核對是指比較已儲存的認領與具權威性的工單
記錄。若找到恰好一筆相符記錄，便傳回現有工單。
只有在可確定工單不存在，而且下游合約
容許安全地再次嘗試時，才重試。

「找不到」不一定能作準。採用最終一致
搜尋的供應商可能需要有限度地等候，然後再次查核。如果系統無法
搜尋、結果互相矛盾，或無法安全地為另一次
嘗試去重，就停止並回報 `outcome unknown`。停止在此處有時稱為
「封閉失效」：工作流程拒絕猜測。

## 證據、Tasks 和取消

工具回應說明工具回報了甚麼。已儲存的檢查點說明
工作流程記錄了甚麼。最有力的證據來自擁有
結果的系統：在此例中，是從工單系統讀取並找到恰好一張
相符工單。

證據應與風險相稱。低風險通知可能只需供應商訊息 ID。
付款、部署和破壞性操作則可能
需要供應商狀態、分類帳或人工審核證據。

MCP Tasks 擴充功能可配合此模式處理長時間執行的工作。Task
ID 讓用戶端在斷線後繼續輪詢，但它不會識別
或為工單本身去重。使用 Tasks 時，各種識別方式如下
連繫：

```text
operation key -> Task ID -> ticket ID -> verification evidence
```

即使已確認取消，工單仍可能建立，
因此不確定的結果仍須核對。
」

## 從各種等待方式中復原

sidecar 回答一個問題：我的寫入有沒有發生？MCP 2026-07-28 為
用戶端提供另外三種等待工作的方式，而每種方式的失敗情況都不同。它們都不會
替你回答這個問題：

| 模式 | MCP 機制 | 使用的串流 | 由誰啟動 | 失敗時會怎樣 | 用戶端接着做甚麼 | 實驗 |
| --- | --- | --- | --- | --- | --- | --- |
| <strong>稍後再問</strong> | Tasks 擴充功能， `io.modelcontextprotocol/tasks`：Beta 擴充功能，須自行選擇啟用，並非核心協定。呼叫會傳回 task ID，供輪詢使用 `tasks/get`. | 不會保持任何串流開啟。每次輪詢都是獨立請求。 | 用戶端宣告擴充功能。伺服器會按每個請求決定是否傳回 task。 | 一個 `tasks/cancel` 仍在進行時獲確認 `working`. | 將 task ID 與操作鍵一併保存。取消後，重新寫入前先核對。 | [Tasks 實驗](../../05-AdvancedTopics/mcp-tasks/README.md#run-the-lab) |
| <strong>有目錄變更時通知我</strong> | 核心 `subscriptions/listen`. | listen 請求的長時間回應串流。 | 用戶端透過指定所需通知類型來啟動。 | 串流結束時沒有結果。串流中斷期間發生的變更不會重播。 | 使用新的請求 ID 再次監聽，然後重新讀取所依賴的記錄。 | [Subscriptions 實驗](../../03-GettingStarted/19-subscriptions/README.md#handle-every-way-a-stream-ends) |
| <strong>告訴我這個請求的進度</strong> | 核心 `notifications/progress` 該請求的 `progressToken`. | 回應串流。 | 用戶端透過傳送 `progressToken`。伺服器選擇是否回報。 | 寫入執行後，回覆遺失。 | 使用新的請求 ID 傳送新請求，並使用 <strong>相同的</strong> 操作鍵。 | [Subscriptions 實驗](../../03-GettingStarted/19-subscriptions/README.md#retry-a-lost-write-without-duplicating-it) |

將兩個層面分開：

- <strong>協定機制</strong> 決定你接着使用哪個請求、串流或控制代碼。
  遺失的回覆無法恢復：「回應串流中斷會遺失進行中的
  請求；用戶端 **MUST** 以新的請求重新
  發出」 ([變更記錄](https://modelcontextprotocol.io/specification/2026-07-28/changelog#major-changes)).
  若要在監聽串流中斷後繼續接收變更，便要開啟新的串流，
  而 task ID 讓你可以再次輪詢。
- **本機 sidecar 復原** 是工程實務：操作鍵、
  原子認領、與系統記錄核對，以及在
  結果未知時停止。只有這一層能防止重試建立
  `T-0002`重複工單。無論協定如何運作，它都在你的程式碼中執行。

以下追蹤記錄來自實驗在記憶體內傳輸方式下的實際執行結果，因此
並未呈現真實的網絡斷線。
[即時串流課程](../../05-AdvancedTopics/mcp-realtimestreaming/README.md#ask-again-later-tell-me-when-it-changes-or-tell-me-how-its-going)
會完整展示每個例子，以及擷取和檢查它們的指令。
代表用戶端至伺服器， `->` 代表伺服器至用戶端， `<-`
代表 `XX` 測試轉送器丟棄的回覆，以及 `#` 代表
用戶端應用程式所見內容。摘錄省略了 `jsonrpc`、請求中繼資料，以及
一些結果欄位；該課程會列出所有省略項目。

### 取消確認並非回滾

取自 [tasks-ask-again-later.json](../../../../05-AdvancedTopics/mcp-realtimestreaming/traces/tasks-ask-again-later.json),
，其中 `<taskId>` 會遮蔽隨機 ID：

```text
alice -> {"id":3,"method":"tasks/cancel","params":{"taskId":"<taskId>"}}
alice <- {"id":3,"result":{"resultType":"complete"}}
alice -> {"id":4,"method":"tasks/get","params":{"taskId":"<taskId>"}}
alice <- {"id":4,"result":{"resultType":"complete","taskId":"<taskId>","status":"working","statusMessage":"Gathering sources.","pollIntervalMs":250}}
```

**顯示內容:** 伺服器確認取消，而下一次輪詢仍然
顯示 `working`。《
[Tasks 規格](https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#task-cancellation)
》指出，狀態 "**MAY** 保持 `working` (或其他非終止狀態)
，而且 **MAY** 最終到達除
`cancelled` 以外的終止狀態，前提是工作在取消生效前已完成。」如果
該工作是工單寫入，仍然要核對。

### 遺漏的變更不會重播

取自 [subscriptions-catalog-changes.json](../../../../05-AdvancedTopics/mcp-realtimestreaming/traces/subscriptions-catalog-changes.json),
，在連線 `A`的 listen 串流 `listen-1` 中斷後：

```text
writer -> {"id":1,"method":"tools/call","params":{"name":"add_task","arguments":{"title":"Missed during disconnect"}}}
B      -> {"id":"listen-2","method":"subscriptions/listen","params":{"notifications":{"resourceSubscriptions":["board://tasks"]}}}
B      <- {"method":"notifications/subscriptions/acknowledged","params":{"_meta":{"io.modelcontextprotocol/subscriptionId":"listen-2"},"notifications":{"resourceSubscriptions":["board://tasks"]}}}
B      -> {"id":1,"method":"resources/read","params":{"uri":"board://tasks"}}
B      <- {"id":1,"result":{"contents":[{"text":"{\"revision\": 1, \"tasks\": [\"Missed during disconnect\"]}"}],"resultType":"complete"}}
B      #  app sees no events before the graceful close
```

**顯示內容:** 新串流有新的 ID 和新的確認，但
在沒有串流開啟期間完成的寫入，只會透過讀取取得。
應把通知視為讀取系統記錄的提示，而不是變更
記錄。

### 遺失回覆時須使用相同操作鍵

取自 [progress-request-status.json](../../../../05-AdvancedTopics/mcp-realtimestreaming/traces/progress-request-status.json),
，測試轉送器會丟棄對帶鍵的 `add_task`:

```text
C -> {"id":3,"method":"tools/call","params":{"name":"add_task","arguments":{"title":"Ship","operation_key":"op-ship-0001"}}}
C <- {"method":"notifications/resources/updated","params":{"_meta":{"io.modelcontextprotocol/subscriptionId":"listen-1"},"uri":"board://tasks"}}
C XX {"id":3,"result":{"content":[{"text":"Added task 3: Ship"}],"resultType":"complete"}}
C #  app sees MCPError -32001: Request 'tools/call' timed out
C -> {"method":"notifications/cancelled","params":{"requestId":3,"reason":"timed out after 1s"}}
C -> {"id":4,"method":"tools/call","params":{"name":"add_task","arguments":{"title":"Ship","operation_key":"op-ship-0001"}}}
C <- {"id":4,"result":{"content":[{"text":"Already applied: Added task 3: Ship"}],"resultType":"complete"}}
```

**顯示內容:** 這就是 `T-0001` 真正 MCP 訊息中的情況。寫入
在回覆遺失前已執行。重試是新的請求 (ID 4) ，並使用相同的
操作鍵，因此伺服器會傳回原有結果，而非新增
第二個工作。 `-32001` 是 Python SDK 自己的逾時代碼，並非規格錯誤。

## 執行故障注入練習

範例使用兩個 SQLite 檔案：一個代表操作儲存區，另一個
代表外部工單系統。兩個檔案之間沒有交易。
故障會在工單提交後、sidecar 記錄完成之前注入。
先於 sidecar 記錄完成。

直接 Python 方法接受 `caller_id` 作為已驗證
伺服器情境的替代表示。不要把 `caller_id` 加入由模型控制的 MCP 輸入
結構描述。

執行測試前先預測結果：

| 路徑 | 重試後結果 | 工單數量 |
| --- | --- | --- |
| 盲目重試 | 在失去回應後建立 `T-0002` 工單 `T-0001` | 2 |
| 受保護的重試 | 查找並傳回 `T-0001` | 1 |

安裝 Python 3.13 及其標準 `sqlite3` 模組。從儲存庫
根目錄執行：

```bash
cd 08-BestPractices/reliability-sidecars/python
python -m unittest discover -p "test_*.py" -v
```

在 Windows 上，亦可在 PowerShell 中執行相同指令；如有需要，請將
`python` 替換為 `py -3.13`。指令會以 `Ran 6 tests` 結束，並 `OK`.
建立暫存 SQLite 檔案，並在測試後將其刪除。

如果找不到 Python，請安裝 Python 3.13，然後重新開啟終端機。如果
指令顯示 `No module named 'sqlite3'`，請使用一個
包含 SQLite 的 Python 安裝版本。如果找不到任何測試，請檢查目前目錄是否為
`08-BestPractices/reliability-sidecars/python` ，然後重新執行指令。

六項測試顯示：

1. 盲目重試會建立重複項目；
2. 回應遺失後重新啟動，可從持久化的申領記錄中找回一張工單；
3. 經驗證的重試會重用已儲存的結果；
4. 輸入內容變更或外部證據互相衝突時，會遭到拒絕；
5. 現有申領記錄若沒有外部證據，便會安全地停止；以及
6. 並行申領只會接納一個擁有者，而且不會令已驗證的結果倒退。

開啟範例：

- [Python 實作](../../../../08-BestPractices/reliability-sidecars/python/reliability_sidecar.py)
- [確定性測試](../../../../08-BestPractices/reliability-sidecars/python/test_reliability_sidecar.py)

在測試檔案中追蹤 `test_guarded_retry_reconciles_after_response_loss` ：
找出首次呼叫在哪裏遺失回應、重新啟動的 sidecar 在哪裏
重用該鍵，以及檢查工單數量和最終狀態的斷言。將它與
比較 `test_naive_retry_repeats_a_committed_effect`。然後解釋，為何對同一項操作使用新的
鍵會令防護失效。

檢查你的解釋：建立工單後，首次呼叫會留下持久化的 `claimed` 記錄
。重新啟動的 sidecar 會使用相同的鍵找到工單，傳回
，並記錄 `T-0001`；工單數量維持在 `verified`；即
一張。新的鍵代表不同操作，因此無法找回該申領記錄。

現在追蹤 `test_existing_claim_without_evidence_does_not_repeat_effect` 和
`test_same_key_with_different_input_is_rejected`。對每種情況，記下
已儲存的狀態或已變更的輸入、引發的例外，以及是否會建立第二張
工單。將你的筆記與斷言比較：不確定的申領記錄會引發
， `OperationInProgress`輸入變更則會引發 `OperationKeyConflict`,
，而這兩種情況都不足以構成再次建立工單的理由。衝突測試亦會
檢查不相符的外部證據是否會引發 `ReconciliationConflict`.

最後，構思一下你自己的寫入操作可如何透過操作鍵查找目的地的
記錄。如果目的地無法確定是否已提交操作，請描述你會如何向
操作人員呈報結果未明的狀況，而不是自行猜測。
。

此範例刻意省略了過期申領記錄的租約。正式環境的接管
政策需要有時限的租約、原子化的擁有權轉移，以及在執行前再進行一次外部
檢查。

## 可選的社群實作

Agent Enhancer Utilities 是此
應用程式層級模式的一種社群實作。其規劃器會選擇復原方法，而其
檢查點會記錄申領和結果未明的狀態。網域工具或 MCP
伺服器仍會執行並驗證實際操作。此服務並非
MCP 規格的一部分，亦非本課程所需。

| 課程概念 | Agent Enhancer 組件 | 重要限制 |
| --- | --- | --- |
| 復原計劃 | `workflow-guard-planner` | 不會呼叫網域工具 |
| 申領與復原 | `workflow-checkpoint` | `external_proof` 會維持不變 `false` |
| sidecar 精確重播 | `lab.invoke_tool` | 使用獨立的冪等鍵 |
| 驗證實際操作 | 目的地搜尋/讀回 | 由網域 MCP 負責 |

若要精確重試同一次 sidecar 呼叫， `lab.invoke_tool` 會接受一個外層
`idempotency_key`。該鍵識別 sidecar 呼叫；它並非
業務 `operation_key` 用於工單的。

標記版本的公開合約，以及一個可選的網絡範例，可在
此處找到：

- [Reliability Sidecar Contract v1](https://github.com/artiehinz/Agent-Enhancer-Utilities/blob/v1.6.0/docs/RELIABILITY_SIDECAR_CONTRACT_V1.md)
- [Planner and mock-domain example](https://github.com/artiehinz/Agent-Enhancer-Utilities/tree/v1.6.0/examples/reliability-sidecar)

這些連結展示的是應用程式模式，並不代表該
託管服務符合 MCP `2026-07-28`，而且檢查點狀態絕不算作
工單的外部證據。

## 正式環境檢查清單

- [ ] 在首次嘗試外部操作前建立並儲存操作鍵。
- [ ] 將該鍵綁定至呼叫方、工具版本及正規化輸入雜湊值。
- [ ] 拒絕使用現有鍵提交已變更的輸入。
- [ ] 透過共用儲存區的原子化操作，只接納一個擁有者。
- [ ] 下游供應商支援冪等性時，將該鍵傳給供應商。
- [ ] 再次寫入前，先核對結果未明的操作。
- [ ] 在整個重試時限內保留已驗證的結果和證據。
- [ ] 若無法安全地確定外部操作結果，便停止並交由人工審查。

## 摘要及後續步驟

逾時會令寫入操作的結果變得未知。保持操作鍵不變，
驗證目的地的記錄；若缺少證據或
證據互相衝突，便停止。本機範例示範的是應用程式復原，而非 MCP
端點或完整的正式環境實作。

上一頁： [MCP 開發最佳做法](../README.md).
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
本文件由 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻譯而成。雖然我們致力於確保準確性，但請注意，機器自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議進行專業人工翻譯。我們不對因使用本翻譯而產生的任何誤解或誤釋承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->