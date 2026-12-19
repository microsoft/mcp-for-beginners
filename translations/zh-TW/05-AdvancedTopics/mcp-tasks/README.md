# Tasks 擴充功能：傳回任務，而非 promise

本課程以 [MCP 規格 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

有些工具呼叫所需時間太長，不適合讓用戶端等待。透過 Tasks
擴充功能，伺服器可以傳回 `tools/call` 任務控制代碼，而非傳回
結果。用戶端會儲存該控制代碼、中斷連線，稍後再詢問。
即使用戶端重新啟動後，也能再次詢問。

可以把任務想成寄物票。你交出外套，拿到一張
票，而不是在櫃檯前等待。你可以先離開，之後只拿著
票回來，詢問外套是否準備好了。不過，票並不能證明
外套是你的，因此服務人員仍會確認你的身分。

> [!IMPORTANT]
> Tasks 是正式的 MCP <strong>擴充功能</strong>, ，並非核心協定的一部分。
> [擴充功能概覽](https://modelcontextprotocol.io/extensions/overview)
> 將它列為 **Beta 版**, ，正朝核心協定邁進 (（查閱日期：2026-12-04；該頁面
> 未提供此階段的日期)）。用戶端和伺服器必須先協商，才能使用它。
> Python SDK 2.3.0 沒有內建的 Tasks 實作。
> 它唯一支援的任務類型，是較舊的 2025-11-25 實驗性類型。本實驗室
> 會自行實作此擴充功能的線路契約，並使用 SDK 的擴充功能
> 掛鉤： `Extension` 和 `MethodBinding` （伺服器端），以及 `ClientExtension`
> 和 `ResultClaim` （用戶端）。

## 學習目標

- 選擇啟用 `io.modelcontextprotocol/tasks` ，並展示
  伺服器絕不會對未選擇啟用的用戶端使用 Tasks。
- 處理單一工具的兩種結果：立即傳回 `CallToolResult` 結果
  和 `CreateTaskResult` 任務 `resultType: "task"`.
- 儲存任務控制代碼，重新啟動用戶端與伺服器，並輪詢相同的
  控制代碼，直到任務完成；使用 `tasks/get`.
- 遵循伺服器建議的 `pollIntervalMs`間隔；若伺服器未提供建議，則改用附帶抖動的退避
  策略。
- 使用 `tasks/update`.
- 回覆任務執行期間提出的輸入要求。讀取終止結果與錯誤，並將 `tasks/cancel` 視為請求
  而非保證。
- 拒絕將任務控制代碼提供給不同的呼叫者。
- 將 SEP-2133 的一般擴充功能協商規則套用至任何
  擴充功能，而不只限於 Tasks。

## 先備條件

完成 [無狀態請求](../../03-GettingStarted/17-stateless-core/README.md),
[多次往返請求](../../03-GettingStarted/18-multi-round-trip/README.md),
以及 [進階協定功能](../mcp-protocol-features/README.md)。
多次往返課程會說明 `inputRequests` 和 `inputResponses`，而
Tasks 會重複使用這些機制。

| 語言 | 執行階段 | 固定版本的 SDK | 操作說明 |
| --- | --- | --- | --- |
| Python | Python 3.13.17 | `mcp==2.3.0` | [Python 解答](solution/python/README.md) |

不需要雲端資源或模型憑證。示範使用
stdio 傳輸。測試也會在記憶體中透過 Streamable HTTP 執行伺服器，並使用兩個示範呼叫者。
請預留約 60 至 75 分鐘。

## 了解何時該使用任務

有幾種 MCP 功能都與「這需要一段時間」有關，但它們回答的是不同的
問題。

| 機制 | 它回答的問題 | 持續時間 |
| --- | --- | --- |
| 進度通知 | 「這項請求進行得如何？」 | 僅在請求的回應串流仍開啟時有效。請參閱 [進階協定功能](../mcp-protocol-features/README.md#progress-and-cancellation). |
| 訂閱 | 「目錄有變更時通知我。」 | 僅在 `subscriptions/listen` 串流仍開啟時有效。請參閱 [訂閱](../../03-GettingStarted/19-subscriptions/README.md). |
| Tasks | 「我稍後會再詢問。」 | 伺服器會保留任務狀態，因此即使中斷連線也能維持，直到 TTL 到期。 |
| 冪等性金鑰或作業金鑰 | 「你已經執行過這項操作了嗎？」 | 只要應用程式有儲存，就能一直使用。這是應用程式的設計選擇，不是 MCP 功能。 |

冪等性金鑰可避免重試的呼叫重複造成副作用。工具以文字傳回的工作
ID，只是一般結果中的內容。這兩種情況下，通用 MCP 用戶端都無法輪詢結果，且伺服器絕不會
傳回
。使用 Tasks 時，協定本身會定義 `resultType: "task"`控制代碼、輪詢方法、輸入交換和終止狀態，因此
任何支援此擴充功能的用戶端都能追蹤任務。
協商擴充功能

## 無論使用哪一種擴充功能，協商規則都相同。

版本管理頁面
[指出：](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#extension-negotiation)
：

- 擴充功能識別碼 <strong>必須</strong> 遵循 `_meta` 金鑰命名規則，並使用
  必要前綴。像 `tasks` 這樣的識別碼本身並不有效。
- 如果一方支援某項擴充功能，而另一方不支援，支援擴充功能的
  一方 <strong>必須</strong> 退回核心協定行為，或以適當的錯誤拒絕
  請求。
- 擴充功能 <strong>應</strong> 說明預期的回退行為。

[SEP-2133](https://modelcontextprotocol.io/seps/2133-extensions) 進一步指出，
廠商前綴 <strong>應</strong> 採用反向網域名稱，例如
`io.modelcontextprotocol` 或 `com.example`。正式擴充功能使用
`io.modelcontextprotocol` 前綴。

在 2026-07-28 版中沒有交握程序，因此每次請求都會進行協商。
用戶端會在請求的 `_meta`:

```json
"_meta": {
  "io.modelcontextprotocol/protocolVersion": "2026-07-28",
  "io.modelcontextprotocol/clientCapabilities": {
    "extensions": { "io.modelcontextprotocol/tasks": {} }
  }
}
```

中宣告擴充功能。伺服器會在 `capabilities.extensions` 中，於
其 `server/discover` 結果中，公布相同的識別碼。其值 `{}` 表示「支援，但沒有設定」。

本實驗室記錄的回退方式如下：

| 用戶端未宣告 Tasks，並呼叫…… | 伺服器…… | 原因 |
| --- | --- | --- |
| `generate_report` | 同步執行報表，並傳回一般的完成結果。 | 退回核心行為可行，因此伺服器能優雅降級。 |
| `generate_report` 搭配 `require_approval: true` | 傳回錯誤 `-32021` 搭配 `data.requiredCapabilities.extensions`. | 執行期間的核准需要任務，因此伺服器必須拒絕此請求。 |
| `tasks/get`, `tasks/update`或 `tasks/cancel` | 傳回錯誤 `-32021`. | Tasks 規格要求對未宣告此擴充功能的用戶端採取此行為。 |

SDK 也會強制執行前綴規則。定義一個 `Extension` 子類別，並使用
未加前綴的識別碼，會在 Python 讀取 `TypeError` 時立即引發
錯誤。

## 任務的運作方式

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

任務永遠處於五種狀態之一。

| 狀態 | 是否為終止狀態 | 內容 `tasks/get` 包含 |
| --- | --- | --- |
| `working` | 否 | `pollIntervalMs` （伺服器有建議時） |
| `input_required` | 否 | `inputRequests`，並保留所有未完成的請求 |
| `completed` | 是 | `result`，原始請求的結果，即使該結果含有 `isError: true` |
| `failed` | 是 | `error`，使任務結束的 JSON-RPC 錯誤 |
| `cancelled` | 是 | 沒有其他內容 |

## 執行實驗室

設定 [Python 解答](solution/python/README.md)，然後從此處執行：
`solution/python`:

```powershell
python -W error client.py
```

用戶端會透過 stdio 啟動三個獨立的伺服器程序。三者都使用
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
| `protocolVersion` | 用戶端和伺服器使用了 2026-07-28 版。 |
| `withoutExtension` | 未選擇啟用時，同一個工具會傳回一般結果，不會建立任務。 |
| `approvalWithoutExtension` | 無法在沒有任務的情況下完成的呼叫，遭到拒絕並傳回 `-32021`. |
| `handle` | 選擇啟用後，伺服器傳回了任務控制代碼。用戶端儲存該控制代碼後中斷連線。 |
| `input requested` | 新的用戶端與新的伺服器程序通訊，輪詢已儲存的控制代碼，並發現任務需要核准。 |
| `resumed` | 核准後，任務以相同的報表文字完成。 |

### 讀取線路追蹤記錄

Streamable HTTP 執行的記錄儲存在
[`fixtures/wire-trace-2026-07-28.json`](../../../../05-AdvancedTopics/mcp-tasks/solution/python/fixtures/wire-trace-2026-07-28.json).
其中顯示八次交換： `server/discover`、會傳回 `tools/call` 的
任務、四次 `tasks/get` 輪詢、一次 `tasks/update`，以及最後的 `tasks/get`.
每個請求都會帶有 `io.modelcontextprotocol/protocolVersion: 2026-07-28`
，位於 `_meta`中。任務 ID 會替換成 `<taskId>`。以下是找到等待輸入的任務時所發出的輪詢：
：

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
徵詢中的 `requestedSchema`，以及伺服器的 `_meta`。請注意，
`tasks/get` 結果使用 `resultType: "complete"`。只有 `CreateTaskResult`
中的 `tools/call` 會使用 `"task"`.

若要檢查已提交的追蹤記錄，請執行 `python -W error wire_trace.py --check`
（位於 `solution/python`.

## 了解規則

這些規則來自
[Tasks 規格](https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md)
，除非表格另有說明。關鍵字與規格完全一致。

| 規則 | 關鍵字 | 在實驗室中的呈現位置 | 來源 |
| --- | --- | --- | --- |
| 伺服器傳回 `CreateTaskResult` 給未在該請求中包含此擴充功能的用戶端 | <strong>不得</strong> | `intercept_tool_call` 會先檢查請求宣告的擴充功能。 | [能力協商][spec-negotiation] |
| 伺服器傳回 `CreateTaskResult` 由伺服器自行決定，每次請求各自處理 | <strong>可以</strong> | `word_count` 一律立即回覆。 `generate_report` 則傳回任務。 | [能力協商][spec-negotiation] |
| 宣告此擴充功能的用戶端已準備好處理 `CallToolResult` 或 `CreateTaskResult` | <strong>必須</strong> | `TasksClientExtension` 宣告 `resultType: "task"`. | [能力協商][spec-negotiation] |
| 若伺服器無法在不使用任務的情況下服務未宣告擴充功能的用戶端，則會傳回 `-32021` 並指出該擴充功能 | <strong>必須</strong> | `require_approval` 未選擇啟用時 | [能力協商][spec-negotiation] |
| `resultType` 為 `"task"` 於 `CreateTaskResult` 中，其他任何結果都不會包含它 | <strong>必須</strong>, <strong>不得</strong> | 控制代碼使用 `"task"`. `tasks/*` 結果使用 `"complete"`. | [多型結果][spec-polymorphic] |
| 伺服器傳回 `CreateTaskResult` 只能在任務已可靠建立之後 | <strong>不得</strong> | 傳回控制代碼前，SQLite 插入作業就會先完成提交。 | [任務建立][spec-creation] |
| 用戶端遵循 `pollIntervalMs`，它可能在任務進行期間變更 | <strong>應</strong>, <strong>可以</strong> | `TaskClient.wait` 會使用最新的間隔：處理中時為 250 毫秒，等待輸入時為 1000 毫秒。 | [任務輪詢][spec-polling] |
| 用戶端會保存任務 ID，以便在重新啟動後繼續輪詢 | <strong>應</strong> | `save_handle` 並 `load_handle` | [任務輪詢][spec-polling] |
| 對於 `input_required`, `inputRequests` 包含所有未完成的請求 | <strong>必須</strong> | `tasks/get` 會傳回 `approval-1` ，直到它獲得回答。 | [任務輪詢][spec-polling] |
| 用戶端會將每個 `inputRequests` 項目視同等效的獨立請求 | <strong>必須</strong> | 預設回答政策 `decline_all`會拒絕任何未經人員審閱的內容。 | [任務更新請求][spec-update] |
| 每個 `inputRequests` 金鑰在任務存續期間都必須唯一 | <strong>必須</strong> | `approval-1` 只會發出一次。用戶端會對每個金鑰回答一次。 | [任務更新請求][spec-update] |
| 伺服器會確認 `tasks/update` 並以空結果回應，且忽略非待處理的鍵 | <strong>必須</strong>, <strong>應</strong> | 未知及重複的鍵會收到確認，但不會產生任何效果。 | [工作更新請求][spec-update] |
| 取消使用 `tasks/cancel`，絕不使用 `notifications/cancelled` | <strong>絕不可</strong> | `TaskClient.cancel` | [工作取消][spec-cancel] |
| 取消確認後，狀態可以維持在 `working` ，且最後可以進入不同於 `cancelled` | <strong>可以</strong> | 執行中的工作會在下一個步驟停止。已完成的工作會維持在 `completed`. | [工作取消][spec-cancel] |
| `failed` 絕不會用於結果為 `isError: true`的工具結果。失敗的工作包含 `error`，且應包含 `statusMessage` | <strong>絕不可</strong>, <strong>必須</strong>, <strong>應</strong> | 遭拒的核准會是 `completed` ，並帶有 `isError`。呈現器錯誤會是 `failed` ，並帶有 `-32603`. | [工作執行錯誤][spec-exec-errors] |
| 在 Streamable HTTP 上，客戶端會將 `Mcp-Name` 設為 `params.taskId` 用於 `tasks/get`, `tasks/update`，並且 `tasks/cancel` | <strong>必須</strong> | 請求模型會設定 `name_param = "taskId"`，因此 SDK 會填入標頭。 | [路由標頭][spec-routing] |
| 無效或未知的 `taskId` 會回傳 `-32602` | <strong>必須</strong> 用於 `tasks/get`, <strong>應</strong> 用於更新和取消 | 三種方法都會回傳 `-32602` 「Failed to retrieve task: Task not found」。 | [通訊協定錯誤][spec-protocol-errors] |
| 未宣告擴充功能的客戶端若送出 `tasks/get`, `tasks/update`或 `tasks/cancel` 會收到 `-32021` | <strong>必須</strong> | `_load` 呼叫 SDK 的 `require_client_extension`. | [通訊協定錯誤][spec-protocol-errors] |
| 工作 ID 具有足夠的熵，第三方無法猜出 | <strong>必須</strong> | `secrets.token_urlsafe(32)` | [安全性考量][spec-security] |
| 伺服器會驗證每個工作請求的身分並進行授權 | <strong>必須</strong> | 每個工作都會與其擁有者一併儲存，且只會為該擁有者載入。 | [安全性考量][spec-security] |
| TTL 到期後，伺服器可以將工作標記為 `failed` 並予以刪除 | <strong>可以</strong> | 實驗程式會刪除已過期的工作，並回傳 `-32602` 「Task has expired」。 | [工作輪詢][spec-polling] |
| 在 HTTP 上，若伺服器收到的 `Mcp-Name` 標頭與本文不相符，會以 HTTP 400 拒絕請求，並且 `-32020` | <strong>必須</strong> (核心) | `check_routing_header` | [Streamable HTTP 伺服器驗證](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#server-validation) |

### 本實驗的實作方式

這些選擇並非規格要求，而是工程實務做法，能
讓實驗更安全或更容易進行。

- **對其他呼叫者的工作回傳相同錯誤.** 規格要求每個工作請求都進行
  授權檢查，但未定義呼叫者不符時要回傳什麼錯誤。實驗程式對
  錯誤的呼叫者回傳與工作不存在時相同的 `-32602` 「Task not found」錯誤，因此呼叫者無法得知其他人的工作是否
  存在。
  退避並加入抖動
- **退避並加入抖動.** 伺服器提供間隔時間時，客戶端會
  等待該時間，再加上最多 10% 的隨機抖動，以分散大量
  客戶端的請求。若未提供間隔時間，則從 1 秒開始退避，最長至 30
  秒。
- **`Mcp-Name` 的驗證 `tasks/*`.** 核心標頭表列出
  `Mcp-Name` 僅適用於 `tools/call`, `resources/read`和 `prompts/get`，而且
  SDK 只會檢查這些方法。由於 Tasks 規格要求客戶端
  傳送 `Mcp-Name` 以進行路由，因此實驗程式也會將核心伺服器驗證
  規則套用至 `tasks/*` ，確保路由器與伺服器對於請求所指向的
  工作不會有不同認知。
- **延遲執行的工作器.** 模擬報告會根據時鐘，在每次
  載入工作時推進一步。這能讓測試結果維持確定性。
  實際的伺服器會在背景或佇列中執行工作。
- **SQLite 儲存.** SQLite 足以證明工作在伺服器
  重新啟動後仍會保留。若部署包含多個伺服器執行個體，則需要共用儲存空間，
  或透過 `Mcp-Name` 將請求路由至持有該工作的執行個體。
- **stdio 上的本機主體.** stdio 沒有驗證機制，因此每個
  stdio 工作都屬於本機使用者。在 HTTP 上，工作則屬於
  已通過驗證的呼叫者。
- **固定的示範權杖.** HTTP 測試接受 `alice-token` 和
  `bob-token`。實際的伺服器會驗證授權伺服器
  核發的權杖。

> [!WARNING]
> 工作 ID 不代表呼叫者有權查看該工作。規格
> 允許伺服器將工作 ID 視為其所儲存狀態的持有者權杖，但
> 仍要求對每個工作請求進行身分驗證與授權
> 。請將每個工作綁定至建立它的呼叫者。

## 了解伺服器

[`server.py`](../../../../05-AdvancedTopics/mcp-tasks/solution/python/server.py) 定義了一個擴充功能類別。
`intercept_tool_call` 會在 SDK 的一般工具處理程序之前執行，因此可以
選擇結果的形狀：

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

`methods()` 註冊 `tasks/get`, `tasks/update`和 `tasks/cancel` 作為
`MethodBinding` 物件，SDK 僅會在通訊協定版本
2026-07-28 下提供這些物件。每個工作方法都會依照相同順序載入工作：

1. 檢查 `Mcp-Name` 是否符合 `params.taskId` 在 HTTP 上的設定。
2. 檢查此請求是否已宣告該擴充功能。
3. 只為擁有該工作的呼叫者載入工作。
4. 若工作 TTL 已過期，則刪除工作並回傳錯誤。
5. 將模擬工作推進至目前時間。

`tasks/cancel` 只會記錄取消意圖。執行中的工作會在下一個
步驟邊界停止。等待輸入的工作沒有進行中的工作，因此會
立即取消。已結束的工作則會維持其終止狀態。

本實驗未實作 `tasks/result` 或 `tasks/list`。這些屬於
較舊的實驗性 Tasks API，並不存在於此擴充功能中。

## 了解客戶端

[`client.py`](../../../../05-AdvancedTopics/mcp-tasks/solution/python/client.py) 提供兩種使用工作的方法。

- **透明模式.** `TasksClientExtension` 會宣告擴充功能，並將
  結果轉換為 `resultType: "task"`. `Client.call_tool` 然後代你輪詢工作
  並回傳最終的 `CallToolResult`，因此你的程式碼看起來與
  未使用工作時的呼叫相同。
- **明確模式.** `session.call_tool(..., allow_claimed=True)` 會回傳原始的
  控制代碼。將它儲存起來，之後傳入 `TaskClient.wait`，此方法會進行輪詢、逐一回應
  每個輸入請求一次，並回傳終止狀態。

```python
handle = await first.session.call_tool("generate_report", arguments, allow_claimed=True)
save_handle(handle_file, handle)
# ...later, in a new process...
saved = load_handle(handle_file)
state = await TaskClient(second.session, answer=approve_and_show).wait(saved)
```

`final_result` 會將終止狀態的工作轉換為 `tools/call` 原本會
回傳的內容。若遇到 `MCPError` ，會擲出錯誤；若遇到 `failed` ，也會擲出錯誤；若遇到 `TaskCancelledError` ，則會擲出錯誤。
`cancelled`.

> [!NOTE]
> 示範程式會自動核准輸入請求，讓流程不必
> 由你操作即可執行。在實際的主機程式中，應像處理
> 一般直接 `elicitation/create` 請求一樣，將徵詢內容顯示給使用者。工作並不是更高信任等級的通道。

## 驗證行為

在 [`solution/python`](solution/python/README.md)目錄中執行 21 項測試：
`test_tasks.py`:

```powershell
python -W error -m unittest -v test_tasks
```

大多數測試也會檢查負向案例，因此如果行為出錯，測試會因正確的原因而失敗。
行為出錯時，測試會因正確的原因而失敗。

| 測試 | 驗證內容 |
| --- | --- |
| `test_without_opt_in_same_call_returns_complete_result_and_creates_no_task` | 未選擇加入時，呼叫會回傳完整結果，且工作儲存區維持空白。同一呼叫選擇加入後，則會建立一項工作。 |
| `test_tasks_methods_without_negotiation_are_rejected_with_32021` | `tasks/get`, `tasks/update`和 `tasks/cancel` 來自未宣告擴充功能之客戶端的請求會回傳 `-32021` ，並指出該擴充功能。遭拒的取消請求不會產生任何效果。 |
| `test_call_that_needs_a_task_is_rejected_with_32021_without_opt_in` | 若呼叫無法在不使用工作的情況下執行，則會遭到拒絕，且不會建立工作。 |
| `test_server_advertises_tasks_and_identifiers_need_a_vendor_prefix` | `server/discover` 會在 2026-07-28 宣告該擴充功能。未加前綴的識別碼會遭拒。 |
| `test_opted_in_client_gets_immediate_result_for_fast_tool_and_task_for_long_tool` | 已選擇加入的客戶端會從 `word_count` 取得立即結果，並從 `generate_report`取得工作。無效引數會回傳工具錯誤，而不是工作。 |
| `test_call_tool_resolves_a_task_transparently` | `Client.call_tool` 會回傳工作的最終結果。 |
| `test_task_survives_client_and_server_restart` | 新的伺服器與新的客戶端使用相同的 SQLite 檔案，繼續執行已儲存的控制代碼直到完成。已儲存的控制代碼不包含擁有者。空的儲存區會回傳「Task not found」。 |
| `test_poll_loop_honours_suggested_interval_and_sends_task_id_in_mcp_name` | 關閉抖動並使用假時鐘時，客戶端會精確等待建議的間隔 (等待輸入時，先等 250 毫秒，再等 1000 毫秒)。每個 `tasks/*` 請求都會在 `Mcp-Name`. |
| `test_poll_delay_adds_bounded_jitter_and_backs_off_without_a_suggestion` | 中攜帶其工作 ID。實務做法：抖動只會增加等待時間，且不超過 10%。若未提供建議的間隔時間，延遲時間會倍增，最多達 30 秒。 |
| `test_tasks_request_with_wrong_mcp_name_is_rejected_with_32020` | 錯誤或缺少的 `Mcp-Name` 會回傳 HTTP 400，並附上 `-32020`。正確的值則會回傳工作。 |
| `test_tasks_update_supplies_requested_input_and_task_resumes` | `tasks/update` 會回應 `approval-1`，工作隨即恢復並完成。未知及重複的鍵會遭到忽略。 |
| `test_declined_input_completes_with_tool_error_not_failed` | 遭拒的核准會以 `completed` 結束，並附上 `isError: true`，而不是 `failed`. |
| `test_completed_task_carries_the_tool_result` | 已完成的工作會附帶工具結果。執行中的工作尚無結果。 |
| `test_failed_task_carries_the_json_rpc_error` | 失敗的工作會附帶 `-32603` 和狀態訊息。 `final_result` 會將其擲出。 |
| `test_cancel_is_intent_and_task_stops_at_next_step` | 收到取消確認後，工作仍會維持在 `working`。只有在下一個步驟後才會 `cancelled` 取消。 |
| `test_cancel_after_completion_keeps_completed_and_waiting_task_cancels_at_once` | 取消已結束的工作後，工作仍會維持在 `completed`。等待輸入的工作則會立即取消。 |
| `test_different_principal_is_denied_the_handle` | 另一個呼叫者即使持有正確的工作 ID，呼叫這三種工作方法時仍會收到「Task not found」。擁有者的工作仍會完成。 |
| `test_unknown_and_expired_task_ids_are_invalid_params` | 未知及過期的工作 ID 會回傳 `-32602`，且過期的工作會被刪除。 |
| `test_committed_trace_proves_a_2026_07_28_tasks_run` | 已提交的追蹤記錄在每個請求中都傳送了 2026-07-28。若版本降級或缺少 `Mcp-Name` ，就會偵測到。 |
| `test_fresh_capture_matches_the_committed_trace` | 新擷取的追蹤記錄與已提交的追蹤記錄相符。 |
| `test_documented_client_resumes_in_new_processes` | `client.py` 會在實際的子程序中執行、列印前述報告，並移除其狀態目錄。 |

## 疑難排解

| 症狀 | 原因與修正方式 |
| --- | --- |
| `-32021` 「Client did not declare required extension」 | 請求未宣告 `io.modelcontextprotocol/tasks`。請將 `extensions=[TasksClientExtension()]` 傳入 `Client`。宣告是針對個別請求，因此每個工作請求都必須包含它。 |
| `-32602` 「Failed to retrieve task: Task not found」 | ID 不正確、工作屬於其他呼叫者，或伺服器是以不同的 `--db` 檔案啟動。 |
| `-32602` 「Failed to retrieve task: Task has expired」 | 工作已超過 15 分鐘的 TTL。請建立新工作。 |
| HTTP 400，並附上 `-32020` | `Mcp-Name` 與 `params.taskId`不符。請使用 `client.py`中的工作請求模型，它會自動設定標頭。 |
| `UnexpectedClaimedResult` | 你對工作結果呼叫了 `session.call_tool` ，但未提供 `allow_claimed=True`。請改用 `Client.call_tool`，或傳入 `allow_claimed=True` 並自行處理控制代碼。 |
| `test_fresh_capture_matches_the_committed_trace` SDK 升級後失敗 | 此追蹤記錄會記下 SDK 的用戶端名稱與版本。請使用 `python -W error wire_trace.py` 並檢視差異。 |

## 取代的內容

2025-11-25 的規格中有一項實驗性的
[Tasks 工具](https://modelcontextprotocol.io/specification/2025-11-25/basic/utilities/tasks)
位於核心通訊協定中。它在請求中使用 `task` 參數，以及會阻塞的
`tasks/result` 方法，並 `tasks/list`.
[SEP-2663](https://modelcontextprotocol.io/seps/2663-tasks-extension) 將
Tasks 移至此擴充功能，並變更了設計：

- 伺服器會針對每個請求決定是否回傳工作。用戶端只需
  聲明自己能處理工作即可。
- `tasks/get` 會直接回傳最終結果，因此不需要 `tasks/result`.
- 不需要 `tasks/list`，因此一位呼叫者無法探索另一位呼叫者的
  工作。
- 執行期間的輸入會使用 `inputRequests` 和 `tasks/update`，其形式與
  多次往返請求相同。

此擴充功能與實驗版本不具線路相容性。請勿
將較舊的 `tasks/result` 或 `tasks/list` 範例複製到目前的實作中。此實驗室的伺服器對兩種方法都會回覆
找不到方法。 `-32601` 方法
找不到。

此實驗室是以下 Tasks 段落的實作延伸
[進階通訊協定功能](../mcp-protocol-features/README.md#logging-and-extensions),
其中刻意不宣告支援 Tasks。其他 Beta 擴充功能請參閱
[Beta 擴充功能](../mcp-beta-extensions/README.md).

## 限制

以下部分未經測試。請將其視為 <strong>未經驗證</strong>.

- 其他語言。本文件僅記載 Python 解決方案。
- 實際的 OAuth、TLS 和網路接聽程式。HTTP 測試使用記憶體內的
  ASGI 傳輸方式和固定的示範權杖。
- `notifications/tasks` 超過 `subscriptions/listen`伺服器 **MAY** 推送
  工作狀態，但此實驗室只會輪詢。
- 對輪詢速度快於
  `pollIntervalMs`.
- 依據 `Mcp-Name` 在多個伺服器執行個體之間進行路由。
- 針對 `-32601` 的回應 `tasks/result` 和 `tasks/list` 已透過
  手動請求檢查，而非透過測試。

## 來源出處

- [Tasks 擴充功能概覽](https://modelcontextprotocol.io/extensions/tasks/overview)
  以及 [擴充功能概覽](https://modelcontextprotocol.io/extensions/overview),
  其中說明了 Beta 階段。各階段的定義見
  [SEP-3392](https://modelcontextprotocol.io/seps/3392-extension-lifecycle).
- Tasks 規格與結構描述，固定於 `modelcontextprotocol/ext-tasks`
  提交 `cc9aaac1047a9440b07486e38f37060bbebeef4c`:
  [`specification/2026-07-28/tasks.md`](https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md)
  以及
  [`schema/2026-07-28/schema.ts`](https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/schema/2026-07-28/schema.ts).
- [SEP-2663：Tasks 擴充功能](https://modelcontextprotocol.io/seps/2663-tasks-extension)
  以及 [SEP-2133：擴充功能](https://modelcontextprotocol.io/seps/2133-extensions).
- Core 2026-07-28 頁面：
  [擴充功能協商](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#extension-negotiation),
  [錯誤碼](https://modelcontextprotocol.io/specification/2026-07-28/basic/index),
  以及 [Streamable HTTP 伺服器驗證](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#server-validation).
- `mcp==2.3.0` (已安裝的 wheel): `mcp/server/extension.py` (`MethodBinding`,
  `Extension`, `intercept_tool_call`), `mcp/client/extension.py`
  (`ResultClaim`, `ClientExtension`), `mcp/server/mcpserver/server.py`
  (`require_client_extension`), `mcp/shared/inbound.py` (`Mcp-Name` 處理),
  `mcp/server/request_state.py` (`authenticated_principal`)，以及
  `mcp_types/_types.py` (僅適用於 2025-11-25 的工作類型).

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
此文件已使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們努力追求準確性，但請注意自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應視為權威來源。對於關鍵資訊，建議採用專業人工翻譯。我們不對因使用此翻譯所產生的任何誤解或誤譯承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->