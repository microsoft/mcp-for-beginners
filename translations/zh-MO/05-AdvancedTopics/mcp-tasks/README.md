# Tasks 擴充功能：返回 task，而非 promise

本課程以 [MCP 規格 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

有些工具呼叫所需時間較長，不應要求客戶端一直等待。透過 Tasks
擴充功能，伺服器可以返回一個 `tools/call` task handle，而不是
結果。客戶端儲存該 handle、斷線，稍後再查詢。
即使重新啟動後，仍可查詢。

可以把 task 想像成寄存行李的票。你交出行李，拿到一張
票，而不是在櫃檯前等待。你可以離開，之後只帶着
票回來，查詢行李是否已準備好。不過，票並不能證明
行李屬於你，因此職員仍會核實你的身份。

> [!IMPORTANT]
> Tasks 是官方 MCP <strong>擴充功能</strong>, 並非核心協定的一部分。
> [擴充功能概覽](https://modelcontextprotocol.io/extensions/overview)
> 將其列為 **Beta**, 正邁向 Core (於 2026-12-04 查閱；該頁面
> 沒有列出進入該階段的日期)。客戶端和伺服器只有在
> 協商啟用後才會使用。Python SDK 2.3.0 沒有內置 Tasks 實作。
> 其唯一的 task 類型是較舊的 2025-11-25 實驗性類型。本實驗
> 會使用 SDK 的擴充功能
> hooks `Extension` 及 `MethodBinding` 於伺服器端自行實作該擴充功能的 wire contract，並在 `ClientExtension`
> 及 `ResultClaim` 於客戶端使用。

## 學習目標

- 選擇啟用 `io.modelcontextprotocol/tasks` （按每個請求設定），並展示
  伺服器絕不會對未選擇啟用的客戶端使用 Tasks。
- 處理同一工具的兩種結果形式：即時 `CallToolResult` 結果
  以及 `CreateTaskResult` 帶有 `resultType: "task"`.
- 儲存 task handle，重新啟動客戶端和伺服器，並輪詢同一個
  handle，直至完成，並使用 `tasks/get`.
- 遵從伺服器建議的 `pollIntervalMs`間隔；若伺服器沒有提供建議，則以帶抖動的
  退避策略作後備。
- 使用 `tasks/update`.
- 回答 task 執行期間的輸入要求。讀取終結結果和錯誤，並將 `tasks/cancel` 視為請求
  而非保證。
- 拒絕向不同呼叫者提供 task handle。
- 將 SEP-2133 的一般擴充功能協商規則套用至任何
  擴充功能，而不僅限於 Tasks。

## 先決條件

完成 [無狀態請求](../../03-GettingStarted/17-stateless-core/README.md),
[多次往返請求](../../03-GettingStarted/18-multi-round-trip/README.md),
及 [進階協定功能](../mcp-protocol-features/README.md)。
多次往返課程會說明 `inputRequests` 及 `inputResponses`，而
Tasks 會重用這些功能。

| 語言 | 執行環境 | 固定版本的 SDK | 指引 |
| --- | --- | --- | --- |
| Python | Python 3.13.17 | `mcp==2.3.0` | [Python 解決方案](solution/python/README.md) |

無需雲端資源或模型憑證。示範使用
stdio 傳輸。測試亦會在記憶體中透過 Streamable HTTP 執行伺服器，並使用兩個示範呼叫者。
預留約 60 至 75 分鐘。

## 了解何時使用 task

有幾種 MCP 功能都與「這需要一段時間」有關。它們回答的是不同
問題。

| 機制 | 回答的問題 | 持續時間 |
| --- | --- | --- |
| 進度通知 | 「這個請求進行得如何？」 | 只在請求的回應串流仍開啟時有效。請參閱 [進階協定功能](../mcp-protocol-features/README.md#progress-and-cancellation). |
| 訂閱 | 「目錄有變動時通知我。」 | 只在 `subscriptions/listen` 串流仍開啟時有效。請參閱 [訂閱](../../03-GettingStarted/19-subscriptions/README.md). |
| Tasks | 「我稍後再查詢。」 | 伺服器會保留 task 狀態，因此即使斷線也會繼續保存，直至 TTL 到期。 |
| 冪等鍵或操作鍵 | 「你之前已經執行過了嗎？」 | 只要你的應用程式有儲存它，就會一直保留。這是應用程式設計選擇，不是 MCP 功能。 |

冪等鍵可避免重試呼叫時重複執行副作用。工具以文字返回的工作
ID 只是一般結果中的內容。在這兩種
情況下，通用 MCP 客戶端都不能輪詢結果，而伺服器亦不會
返回 `resultType: "task"`。使用 Tasks 時，協定本身會定義
handle、輪詢方法、輸入交換和終結狀態，因此
任何支援該擴充功能的客戶端都能跟進 task。

## 協商擴充功能

無論使用哪種擴充功能，規則都相同。
[版本控制頁面](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#extension-negotiation)
指出：

- 擴充功能識別碼 <strong>必須</strong> 遵從 `_meta` 鍵值命名規則，並帶有
  強制性前綴。單獨使用 `tasks` 這類識別碼並不有效。
- 如果一方支援某擴充功能，而另一方不支援，支援該功能的
  一方 <strong>必須</strong> 回退至核心協定行為，或以適當錯誤
  拒絕該請求。
- 擴充功能 <strong>應</strong> 說明預期的後備行為。

[SEP-2133](https://modelcontextprotocol.io/seps/2133-extensions) 補充指出
廠商前綴 <strong>應</strong> 採用反向網域名稱，例如
`io.modelcontextprotocol` 或 `com.example`。官方擴充功能使用
`io.modelcontextprotocol` 前綴。

在 2026-07-28 版本中，沒有握手程序，因此每個請求都會進行協商。
客戶端會在請求的 `_meta`:

```json
"_meta": {
  "io.modelcontextprotocol/protocolVersion": "2026-07-28",
  "io.modelcontextprotocol/clientCapabilities": {
    "extensions": { "io.modelcontextprotocol/tasks": {} }
  }
}
```

中宣告擴充功能。伺服器會在 `capabilities.extensions` 下以相同的識別碼，透過
其 `server/discover` 結果作出宣告。該值 `{}` 表示「支援，不設任何選項」。

本實驗將後備行為記錄如下：

| 客戶端沒有宣告 Tasks，並呼叫…… | 伺服器…… | 原因 |
| --- | --- | --- |
| `generate_report` | 同步執行報告，並返回一般的完整結果。 | 回退至核心行為可行，因此伺服器能妥善降級。 |
| `generate_report` 並帶有 `require_approval: true` | 返回錯誤 `-32021` 並帶有 `data.requiredCapabilities.extensions`. | 執行期間的核准需要 task，因此伺服器必須拒絕該請求。 |
| `tasks/get`, `tasks/update`或 `tasks/cancel` | 返回錯誤 `-32021`. | Tasks 規格要求對未宣告該擴充功能的客戶端執行此操作。 |

SDK 亦會強制執行前綴規則。定義一個 `Extension` 子類別，並使用
未加前綴的識別碼，會在 `TypeError` Python 讀取
類別時立即引發錯誤。

## task 的運作方式

```mermaid
sequenceDiagram
    autonumber
    participant C1 as Client, first run
    participant S as Server
    participant DB as SQLite task store
    participant C2 as Client, after restart

    C1->>S: tools/call generate_report, _meta declares io.modelcontextprotocol/tasks
    S->>DB: Insert the task and its owner, then commit
    S-->>C1: resultType task, taskId, status working, pollIntervalMs 250
    C1->>C1: Save handle.json and exit
    C2->>S: tasks/get with taskId, Mcp-Name header set to taskId
    S->>DB: Load the task for this caller only
    S-->>C2: status input_required, inputRequests approval-1
    C2->>S: tasks/update with inputResponses approval-1
    S-->>C2: Empty acknowledgment
    C2->>S: tasks/get with taskId
    S-->>C2: status completed, result holds the CallToolResult
```

task 一定處於五種狀態之一。

| 狀態 | 終結狀態 | 內容 `tasks/get` 包括 |
| --- | --- | --- |
| `working` | 否 | `pollIntervalMs` （若伺服器有提供建議） |
| `input_required` | 否 | `inputRequests`，保留所有尚未完成的請求 |
| `completed` | 是 | `result`，原始請求的結果，即使它包含 `isError: true` |
| `failed` | 是 | `error`，令 task 終結的 JSON-RPC 錯誤 |
| `cancelled` | 是 | 沒有額外內容 |

## 執行實驗

設定 [Python 解決方案](solution/python/README.md)，然後從
`solution/python`:

```powershell
python -W error client.py
```

客戶端會透過 stdio 啟動三個獨立的伺服器程序。三者使用
同一個 SQLite 檔案。你會看到類似以下的輸出：

```text
1. Call without opting in to Tasks
2. Call with Tasks, save the handle, and disconnect
3. New client and new server process resume from the saved handle
  input requested (approval-1): Publish the report on 'quarterly incidents'? -> approve
{
  "protocolVersion": "2026-07-28",
  "withoutExtension": {
    "resultType": "complete",
    "text": "Report on quarterly incidents: 3 findings, 0 blockers."
  },
  "approvalWithoutExtension": {
    "code": -32021,
    "message": "Client did not declare required extension 'io.modelcontextprotocol/tasks'"
  },
  "handle": {
    "resultType": "task",
    "status": "working"
  },
  "resumed": {
    "status": "completed",
    "text": "Report on quarterly incidents: 3 findings, 0 blockers."
  }
}
```

| 輸出 | 顯示內容 |
| --- | --- |
| `protocolVersion` | 客戶端和伺服器使用了 2026-07-28。 |
| `withoutExtension` | 未選擇啟用時，同一工具返回了一般結果。沒有建立 task。 |
| `approvalWithoutExtension` | 無法在沒有 task 的情況下完成的呼叫，會以 `-32021`. |
| `handle` | 拒絕。選擇啟用後，伺服器返回 task handle。客戶端儲存該 handle，然後斷線。 |
| `input requested` | 新的客戶端與新的伺服器程序通訊，輪詢已儲存的 handle，並發現該 task 需要核准。 |
| `resumed` | 核准後，task 以相同的報告文字完成。 |

### 閱讀 wire trace

Streamable HTTP 執行記錄儲存在
[`fixtures/wire-trace-2026-07-28.json`](../../../../05-AdvancedTopics/mcp-tasks/solution/python/fixtures/wire-trace-2026-07-28.json).
其中顯示八次交換： `server/discover`、一個 `tools/call` 返回
task 的請求、四次 `tasks/get` 輪詢、一次 `tasks/update`，以及最後的 `tasks/get`.
每個請求都帶有 `io.modelcontextprotocol/protocolVersion: 2026-07-28`
，位於 `_meta`之中。Task ID 會替換為 `<taskId>`。以下是查到
task 正等待輸入的輪詢：

```json
{
  "request": {
    "headers": {
      "mcp-protocol-version": "2026-07-28",
      "mcp-method": "tasks/get",
      "mcp-name": "<taskId>"
    },
    "body": {
      "jsonrpc": "2.0",
      "id": 6,
      "method": "tasks/get",
      "params": {
        "taskId": "<taskId>",
        "_meta": {
          "io.modelcontextprotocol/protocolVersion": "2026-07-28",
          "io.modelcontextprotocol/clientInfo": { "name": "mcp", "version": "0.1.0" },
          "io.modelcontextprotocol/clientCapabilities": {
            "extensions": { "io.modelcontextprotocol/tasks": {} }
          }
        }
      }
    }
  },
  "response": {
    "status": 200,
    "body": {
      "jsonrpc": "2.0",
      "id": 6,
      "result": {
        "resultType": "complete",
        "taskId": "<taskId>",
        "status": "input_required",
        "statusMessage": "Waiting for approval to publish.",
        "pollIntervalMs": 1000,
        "inputRequests": {
          "approval-1": {
            "method": "elicitation/create",
            "params": { "mode": "form", "message": "Publish the report on 'quarterly incidents'?" }
          }
        }
      }
    }
  }
}
```

此摘錄省略了幾個欄位，例如 `createdAt`, `ttlMs`、
elicitation 的 `requestedSchema`，以及伺服器的 `_meta`。請留意，
`tasks/get` 結果使用 `resultType: "complete"`。只有 `CreateTaskResult`
來自 `tools/call` 的請求才會使用 `"task"`.

如要檢查已提交的 trace，請執行 `python -W error wire_trace.py --check`
（路徑位於 `solution/python`.

## 了解規則

除非表格另有說明，這些規則均來自
[Tasks 規格](https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md)
。關鍵字與規格中的用語完全一致。

| 規則 | 關鍵字 | 在實驗中的位置 | 來源 |
| --- | --- | --- | --- |
| 伺服器向 `CreateTaskResult` 在該請求中沒有包含擴充功能的客戶端返回 | <strong>不得</strong> | `intercept_tool_call` 會先檢查請求中宣告的擴充功能。 | [能力協商][spec-negotiation] |
| 伺服器會按每個請求自行決定是否返回 `CreateTaskResult` ，並由伺服器自行決定 | <strong>可以</strong> | `word_count` 一律即時回答。 `generate_report` 返回 task。 | [能力協商][spec-negotiation] |
| 宣告擴充功能的客戶端必須準備好處理 `CallToolResult` 或 `CreateTaskResult` | <strong>必須</strong> | `TasksClientExtension` 的情況 `resultType: "task"`. | [能力協商][spec-negotiation] |
| 若伺服器無法在不使用 task 的情況下服務未宣告擴充功能的客戶端，則會返回 `-32021` 並指明該擴充功能 | <strong>必須</strong> | `require_approval` 未選擇啟用時 | [能力協商][spec-negotiation] |
| `resultType` 僅會出現在 `"task"` 之中 `CreateTaskResult` ，絕不會出現在其他任何結果中 | <strong>必須</strong>, <strong>不得</strong> | Handle 使用 `"task"`. `tasks/*` 結果使用 `"complete"`. | [多型結果][spec-polymorphic] |
| 伺服器返回 `CreateTaskResult` 只會在 task 已可靠建立後 | <strong>不得</strong> | 返回 handle 前，SQLite 插入操作必須先提交。 | [建立 task][spec-creation] |
| 客戶端遵從 `pollIntervalMs`，該值可在 task 執行期間變更 | <strong>應</strong>, <strong>可以</strong> | `TaskClient.wait` 會使用最新的間隔：工作中為 250 毫秒，等待輸入時為 1000 毫秒。 | [Task 輪詢][spec-polling] |
| 客戶端會持久保存 task ID，讓輪詢可在重新啟動後繼續 | <strong>應</strong> | `save_handle` 及 `load_handle` | [Task 輪詢][spec-polling] |
| 對於 `input_required`, `inputRequests` 包含所有尚未完成的請求 | <strong>必須</strong> | `tasks/get` 會返回 `approval-1` ，直至獲得回答。 | [Task 輪詢][spec-polling] |
| 客戶端會將每個 `inputRequests` 項目視為與相應的獨立請求等同 | <strong>必須</strong> | 預設回答政策 `decline_all`會拒絕任何未經人手審核的內容。 | [Task 更新請求][spec-update] |
| 每個 `inputRequests` 鍵在 task 的整個生命週期內都是唯一的 | <strong>必須</strong> | `approval-1` 只會發出一次。客戶端會對每個鍵回答一次。 | [Task 更新請求][spec-update] |
| 伺服器會確認 `tasks/update` 並傳回空結果，且忽略並非待處理的鍵 | <strong>必須</strong>, <strong>應</strong> | 未知及重複的鍵會獲確認，但不會產生任何作用。 | [工作更新請求][spec-update] |
| 取消時使用 `tasks/cancel`，絕不使用 `notifications/cancelled` | <strong>不得</strong> | `TaskClient.cancel` | [工作取消][spec-cancel] |
| 取消獲確認後，狀態可以維持為 `working` 並可以以其他狀態結束 `cancelled` | <strong>可以</strong> | 正在執行的工作會在下一步停止。已完成的工作則維持 `completed`. | [工作取消][spec-cancel] |
| `failed` 絕不會用於具有 `isError: true`的工具結果。失敗的工作會包含 `error`，並應包含 `statusMessage` | <strong>不得</strong>, <strong>必須</strong>, <strong>應</strong> | 被拒絕的核准會以 `completed` 結束，狀態為 `isError`渲染器故障會以 `failed` 結束，狀態為 `-32603`. | [工作執行錯誤][spec-exec-errors] |
| 在 Streamable HTTP 上，客戶端會將 `Mcp-Name` 設為 `params.taskId` ，適用於 `tasks/get`, `tasks/update`，並且 `tasks/cancel` | <strong>必須</strong> | 請求模型會設定 `name_param = "taskId"`，因此 SDK 會填入標頭。 | [路由標頭][spec-routing] |
| 無效或未知的 `taskId` 會傳回 `-32602` | <strong>必須</strong> 適用於 `tasks/get`, <strong>應</strong> 適用於更新及取消 | 三個方法都會傳回 `-32602` 「Failed to retrieve task: Task not found」。 | [協定錯誤][spec-protocol-errors] |
| 未宣告擴充功能的客戶端若傳送 `tasks/get`, `tasks/update`或 `tasks/cancel` 會收到 `-32021` | <strong>必須</strong> | `_load` 呼叫 SDK 的 `require_client_extension`. | [協定錯誤][spec-protocol-errors] |
| 工作 ID 的熵足夠高，第三方無法猜中 | <strong>必須</strong> | `secrets.token_urlsafe(32)` | [安全性注意事項][spec-security] |
| 伺服器會驗證每個工作請求並檢查其授權 | <strong>必須</strong> | 每項工作都會連同擁有者一併儲存，而且只會為該擁有者載入。 | [安全性注意事項][spec-security] |
| TTL 過後，伺服器可以將工作標記為 `failed` 並將其刪除 | <strong>可以</strong> | 實驗會刪除已過期的工作，並傳回 `-32602` 「Task has expired」。 | [工作輪詢][spec-polling] |
| 在 HTTP 上，伺服器會拒絕與本文不符的 `Mcp-Name` 標頭，並以 HTTP 400 回應及 `-32020` | <strong>必須</strong> (核心) | `check_routing_header` | [Streamable HTTP 伺服器驗證](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#server-validation) |

### 本實驗的實務做法

這些選擇並非規格要求，而是工程實務，旨在
令實驗更安全或更易跟進。

- **對其他呼叫者的工作傳回相同錯誤.** 規格要求每個工作請求都進行
  授權檢查，但沒有定義呼叫者不正確時應傳回甚麼錯誤。實驗會對
  錯誤的呼叫者傳回與 `-32602` 工作不存在時相同的「Task not found」錯誤，讓呼叫者無法得知其他人的工作是否
  存在。
  存在。
- **加入隨機抖動的退避.** 伺服器提出間隔時間時，客戶端會
  等待該段時間，再加上最多 10% 的隨機抖動，讓大量
  客戶端錯開請求。若沒有建議間隔，則從 1 秒開始退避，最長至 30
  秒。
- **`Mcp-Name` 的驗證 `tasks/*`.** 核心標頭表列出
  `Mcp-Name` 僅適用於 `tools/call`, `resources/read`和 `prompts/get`，而
  SDK 只會檢查這些方法。由於 Tasks 規格要求客戶端
  傳送 `Mcp-Name` 以供路由，實驗會將核心伺服器驗證
  規則也套用於 `tasks/*` ，確保路由器與伺服器對請求所指的
  工作不會有不同理解。
- **延遲執行的工作器.** 模擬報告會根據時鐘，在每次
  載入工作時前進一步。這樣可令測試結果固定。
  真實伺服器會在背景或佇列中執行工作。
- **SQLite 儲存.** SQLite 足以證明工作在伺服器
  重新啟動後仍然存在。部署多個伺服器執行個體時，需要共用儲存空間，
  或根據 `Mcp-Name` 將請求路由至持有該工作的執行個體。
- **stdio 上的本機主體.** stdio 沒有驗證，因此每項
  stdio 工作都屬於本機使用者。在 HTTP 上，工作則屬於經
  驗證的呼叫者。
- **固定示範權杖.** HTTP 測試會接受 `alice-token` 及
  `bob-token`。真實伺服器會驗證由授權伺服器
  發出的權杖。

> [!WARNING]
> 工作 ID 並不能證明呼叫者有權查看該工作。規格
> 容許伺服器將工作 ID 視為其已儲存狀態的持有者權杖，但
> 仍要求對每個工作請求進行驗證和授權檢查。每項工作都應綁定至建立它的呼叫者。
> 將每項工作綁定至建立它的呼叫者。

## 了解伺服器

[`server.py`](../../../../05-AdvancedTopics/mcp-tasks/solution/python/server.py) 定義一個擴充功能類別。
`intercept_tool_call` 會在 SDK 的一般工具處理前執行，因此可以
選擇結果形式：

```python
if not client_declared_tasks(ctx):
    if arguments.require_approval:
        # Mid-flight approval needs a task, so reject with -32021.
        require_client_extension(ctx, TASKS_EXTENSION)
    # Graceful degradation: run synchronously and return a core result.
    return await call_next(ctx)
record = self._create(principal_of(ctx), arguments)
return {"resultType": "task", **self._task_view(record)}
```

`methods()` 會註冊 `tasks/get`, `tasks/update`，並將 `tasks/cancel` 作為
`MethodBinding` 物件，由 SDK 僅在協定版本
2026-07-28 下提供。每個工作方法都會按以下順序以相同方式載入工作：

1. 檢查 `Mcp-Name` 是否符合 `params.taskId` （適用於 HTTP）。
2. 檢查此請求是否宣告了擴充功能。
3. 只為工作擁有者載入工作。
4. 若工作 TTL 已過期，便刪除工作並傳回錯誤。
5. 將模擬工作推進至目前時間。

`tasks/cancel` 只會記錄取消意圖。正在執行的工作會在下一個
步驟邊界停止。等待輸入的工作沒有進行中的工作，因此會
立即取消。已結束的工作則維持其終止狀態。

實驗並未實作 `tasks/result` 或 `tasks/list`。它們屬於
較舊的實驗性 Tasks API，並不存在於此擴充功能中。

## 了解客戶端

[`client.py`](../../../../05-AdvancedTopics/mcp-tasks/solution/python/client.py) 提供兩種使用工作的方法。

- **透明模式.** `TasksClientExtension` 會宣告擴充功能，並取得
  結果及 `resultType: "task"`. `Client.call_tool` 接着代你輪詢工作
  並傳回最終 `CallToolResult`，因此你的程式碼看起來與從未使用工作時
  相同。
- **明確模式.** `session.call_tool(..., allow_claimed=True)` 會傳回原始
  控制代碼。將它儲存起來，之後傳入 `TaskClient.wait`，由它輪詢、每個輸入請求回覆
  一次，並傳回終止狀態。

```python
handle = await first.session.call_tool("generate_report", arguments, allow_claimed=True)
save_handle(handle_file, handle)
# ...later, in a new process...
saved = load_handle(handle_file)
state = await TaskClient(second.session, answer=approve_and_show).wait(saved)
```

`final_result` 會將終止狀態的工作轉換為 `tools/call` 原本會
傳回的結果。遇到 `MCPError` 時會引發錯誤 `failed` ，而遇到 `TaskCancelledError` 時也會引發錯誤
`cancelled`.

> [!NOTE]
> 示範會自動核准輸入請求，讓流程無須
> 你介入也能執行。在真實主機中，應像處理直接
> 請求一樣，將引出請求顯示給使用者。 `elicitation/create` 工作並非更高信任度的通道。

## 驗證行為

在 [`solution/python`](solution/python/README.md)中執行 21 項測試
`test_tasks.py`:

```powershell
python -W error -m unittest -v test_tasks
```

大部分測試也會檢查負面情況，因此行為出錯時，測試會因正確原因而失敗。
而失敗。

| 測試 | 驗證內容 |
| --- | --- |
| `test_without_opt_in_same_call_returns_complete_result_and_creates_no_task` | 未選擇加入時，呼叫會傳回完整結果，而工作儲存區維持空白。同一呼叫選擇加入後，則會建立一項工作。 |
| `test_tasks_methods_without_negotiation_are_rejected_with_32021` | `tasks/get`, `tasks/update`和 `tasks/cancel` 未宣告擴充功能的客戶端會收到拒絕結果 `-32021` ，並指出該擴充功能。遭拒的取消不會產生作用。 |
| `test_call_that_needs_a_task_is_rejected_with_32021_without_opt_in` | 無法在不使用工作的情況下執行的呼叫會遭拒，且不會建立工作。 |
| `test_server_advertises_tasks_and_identifiers_need_a_vendor_prefix` | `server/discover` 會在 2026-07-28 公告擴充功能。未加前綴的識別碼會遭拒。 |
| `test_opted_in_client_gets_immediate_result_for_fast_tool_and_task_for_long_tool` | 選擇加入的客戶端會從 `word_count` 取得即時結果，並從 `generate_report`取得工作。無效的引數會傳回工具錯誤，而非工作。 |
| `test_call_tool_resolves_a_task_transparently` | `Client.call_tool` 會傳回工作的最終結果。 |
| `test_task_survives_client_and_server_restart` | 使用相同 SQLite 檔案的新伺服器和新客戶端，可透過已儲存的控制代碼恢復工作並完成。已儲存的控制代碼不包含擁有者。空儲存區會傳回「Task not found」。 |
| `test_poll_loop_honours_suggested_interval_and_sends_task_id_in_mcp_name` | 關閉抖動並使用虛擬時鐘時，客戶端會完全按照建議的間隔等待 (先等 250 毫秒，再在等待輸入時等 1000 毫秒)。每個 `tasks/*` 請求都會在 `Mcp-Name`. |
| `test_poll_delay_adds_bounded_jitter_and_backs_off_without_a_suggestion` | 中攜帶其工作 ID。實務測試：抖動只會增加等待時間，且不超過 10%。沒有建議間隔時，延遲時間會倍增，最長至 30 秒。 |
| `test_tasks_request_with_wrong_mcp_name_is_rejected_with_32020` | 錯誤或缺少的 `Mcp-Name` 會傳回 HTTP 400 及 `-32020`。正確的值則會傳回工作。 |
| `test_tasks_update_supplies_requested_input_and_task_resumes` | `tasks/update` 會回覆 `approval-1`，工作會恢復並完成。未知及重複的鍵會被忽略。 |
| `test_declined_input_completes_with_tool_error_not_failed` | 遭拒的核准會以 `completed` 結束，狀態為 `isError: true`，而非 `failed`. |
| `test_completed_task_carries_the_tool_result` | 已完成的工作會帶有工具結果。正在執行的工作尚無結果。 |
| `test_failed_task_carries_the_json_rpc_error` | 失敗的工作會帶有 `-32603` 及狀態訊息。 `final_result` 會引發該錯誤。 |
| `test_cancel_is_intent_and_task_stops_at_next_step` | 取消獲確認後，工作仍然處於 `working`狀態。它會 `cancelled` 在下一步之後才取消。 |
| `test_cancel_after_completion_keeps_completed_and_waiting_task_cancels_at_once` | 取消已完成的工作後，工作仍維持 `completed`。等待輸入的工作會立即取消。 |
| `test_different_principal_is_denied_the_handle` | 其他呼叫者即使持有正確的工作 ID，使用三個工作方法時都會收到「Task not found」。擁有者的工作仍會完成。 |
| `test_unknown_and_expired_task_ids_are_invalid_params` | 未知及已過期的工作 ID 會傳回 `-32602`，而已過期的工作會被刪除。 |
| `test_committed_trace_proves_a_2026_07_28_tasks_run` | 已提交的追蹤記錄顯示，每個請求都傳送了 2026-07-28。系統能偵測版本降級或缺少 `Mcp-Name` 的情況。 |
| `test_fresh_capture_matches_the_committed_trace` | 新擷取的記錄與已提交的追蹤記錄相符。 |
| `test_documented_client_resumes_in_new_processes` | `client.py` 會在真正的子程序中執行、列印前文所示的報告，並移除其狀態目錄。 |

## 疑難排解

| 症狀 | 原因及修正方法 |
| --- | --- |
| `-32021` 「Client did not declare required extension」 | 請求沒有宣告 `io.modelcontextprotocol/tasks`。請傳入 `extensions=[TasksClientExtension()]` 至 `Client`。宣告是逐個請求設定的，因此每個工作請求都必須包含它。 |
| `-32602` 「Failed to retrieve task: Task not found」 | ID 不正確、工作屬於其他呼叫者，或伺服器啟動時使用了不同的 `--db` 檔案。 |
| `-32602` 「Failed to retrieve task: Task has expired」 | 工作已超過 15 分鐘的 TTL。請開始新工作。 |
| HTTP 400，並顯示 `-32020` | `Mcp-Name` 與 `params.taskId`不符。請傳送來自 `client.py`的工作請求模型，它會為你設定標頭。 |
| `UnexpectedClaimedResult` | 你在工作結果上呼叫了 `session.call_tool` ，但沒有使用 `allow_claimed=True`。請使用 `Client.call_tool`，或傳入 `allow_claimed=True` 並自行處理控制代碼。 |
| `test_fresh_capture_matches_the_committed_trace` 在 SDK 升級後失效 | 追蹤記錄會記錄 SDK 的用戶端名稱和版本。使用以下指令重新產生 `python -W error wire_trace.py` 並檢視差異。 |

## 取代了甚麼

2025-11-25 版規格有一個實驗性的
[tasks 公用程式](https://modelcontextprotocol.io/specification/2025-11-25/basic/utilities/tasks)
位於核心協定中。它使用 `task` 請求參數、一個會阻塞的
`tasks/result` 方法，以及 `tasks/list`.
[SEP-2663](https://modelcontextprotocol.io/seps/2663-tasks-extension) 將
tasks 移至此擴充功能，並更改了設計：

- 伺服器會按每個請求決定是否傳回 task。用戶端只需
  聲明自己能夠處理 task。
- `tasks/get` 會直接內嵌傳回最終結果，因此不會有 `tasks/result`.
- 不會有 `tasks/list`，因此一位呼叫者無法探索另一位呼叫者的
  tasks。
- 執行期間的輸入會使用 `inputRequests` 和 `tasks/update`，其結構與多次往返請求
  相同。

此擴充功能與實驗版本不具線上相容性。不要把較舊的
範例 `tasks/result` 或 `tasks/list` 範例複製到目前的
實作中。本實驗室的伺服器對兩種方法都會回覆 `-32601` 方法
找不到。

本實驗室是對
[進階協定功能](../mcp-protocol-features/README.md#logging-and-extensions),
中 Tasks 段落的實作延伸；該段落刻意沒有宣佈支援 Tasks。如需其他 Beta 擴充功能，請參閱
[Beta 擴充功能](../mcp-beta-extensions/README.md).

## 限制

以下部分未經測試，請視為 <strong>未經驗證</strong>.

- 其他語言。此處只記錄了 Python 解決方案。
- 正式的 OAuth、TLS 和網絡監聽器。HTTP 測試使用記憶體內的
  ASGI 傳輸和固定的示範 token。
- `notifications/tasks` 透過 `subscriptions/listen`的方式。伺服器 <strong>可以</strong> 推送
  task 狀態，但本實驗室只會輪詢。
- 對輪詢速度快於
  `pollIntervalMs`.
- 的用戶端進行伺服器端速率限制。 `Mcp-Name` 在多個伺服器執行個體之間進行路由。
- 以下 `-32601` 的回應 `tasks/result` 和 `tasks/list` 均以手動請求檢查，並非透過測試驗證。
  。

## 來源出處

- [Tasks 擴充功能概覽](https://modelcontextprotocol.io/extensions/tasks/overview)
  及 [擴充功能概覽](https://modelcontextprotocol.io/extensions/overview),
  說明了 Beta 階段。各階段由
  [SEP-3392](https://modelcontextprotocol.io/seps/3392-extension-lifecycle).
- Tasks 規格和結構描述，固定於 `modelcontextprotocol/ext-tasks`
  提交 `cc9aaac1047a9440b07486e38f37060bbebeef4c`:
  [`specification/2026-07-28/tasks.md`](https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md)
  及
  [`schema/2026-07-28/schema.ts`](https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/schema/2026-07-28/schema.ts).
- [SEP-2663：Tasks 擴充功能](https://modelcontextprotocol.io/seps/2663-tasks-extension)
  和 [SEP-2133：擴充功能](https://modelcontextprotocol.io/seps/2133-extensions).
- 核心 2026-07-28 頁面：
  [擴充功能協商](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#extension-negotiation),
  [錯誤代碼](https://modelcontextprotocol.io/specification/2026-07-28/basic/index),
  及 [Streamable HTTP 伺服器驗證](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#server-validation).
- `mcp==2.3.0` (已安裝的 wheel): `mcp/server/extension.py` (`MethodBinding`,
  `Extension`, `intercept_tool_call`), `mcp/client/extension.py`
  (`ResultClaim`, `ClientExtension`), `mcp/server/mcpserver/server.py`
  (`require_client_extension`), `mcp/shared/inbound.py` (`Mcp-Name` 處理),
  `mcp/server/request_state.py` (`authenticated_principal`)，以及
  `mcp_types/_types.py` (僅限 2025-11-25 版本的 task 類型).

返回 [模組學習路徑](../README.md#lessons-and-sample-projects).

[spec-negotiation]: https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#capability-negotiation
[spec-polymorphic]: https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#polymorphic-results
[spec-creation]: https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#task-creation
[spec-polling]: https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#task-polling
[spec-update]: https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#task-update-requests
[spec-cancel]: https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#task-cancellation
[spec-exec-errors]: https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#task-execution-errors
[spec-routing]: https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#streamable-http-routing-headers
[spec-protocol-errors]: https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#protocol-errors
[spec-security]: https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#security-considerations

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們力求準確，但請注意，自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議尋求專業人工翻譯。我們不對因使用本翻譯而引起的任何誤解或曲解承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->