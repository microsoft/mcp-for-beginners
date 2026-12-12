# Tasks 擴充功能：回傳任務，而非 promise

本課程以 [MCP 規範 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

有些工具呼叫耗時較久，不適合讓用戶端等待。透過 Tasks
擴充功能，伺服器可以回覆一個 `tools/call` 任務控制代碼，而不是回傳
結果。用戶端儲存該控制代碼、中斷連線，稍後再詢問。
即使重新啟動後，也仍可再次詢問。

可以把任務想成寄物櫃的取物票。你交出外套，拿到一張
票，而不是在櫃檯前等候。你可以先離開，之後只帶著
票回來，詢問外套是否已備妥。不過，票不能證明
外套是你的，所以服務人員仍會確認你的身分。

> [!IMPORTANT]
> Tasks 是正式的 MCP <strong>擴充功能</strong>, 而非核心協定的一部分。
> [擴充功能總覽](https://modelcontextprotocol.io/extensions/overview)
> 將其列為 **Beta**, 階段，正朝核心功能邁進； (查閱日期為 2026-12-04；該頁面
> 並未提供進入下一階段的日期)。用戶端和伺服器只有在
> 協商啟用後才會使用它。Python SDK 2.3.0 沒有內建的 Tasks 實作。
> 它只有較舊的 2025-11-25 實驗性任務類型。本實驗
> 會使用 SDK 的擴充功能
> 掛鉤： `Extension` 以及 `MethodBinding` （伺服器端），還有 `ClientExtension`
> 和 `ResultClaim` （用戶端），自行實作擴充功能的線路協定。

## 學習目標

- 選擇啟用 `io.modelcontextprotocol/tasks` 每個請求，並展示
  伺服器絕不會對未選擇啟用的用戶端使用 Tasks。
- 處理同一工具的兩種結果形式：立即回傳的 `CallToolResult` 結果，
  以及 `CreateTaskResult` 任務控制代碼 `resultType: "task"`.
- 儲存任務控制代碼，重新啟動用戶端和伺服器，並使用相同的
  控制代碼輪詢，直到任務完成； `tasks/get`.
- 遵循伺服器建議的 `pollIntervalMs`輪詢間隔；若伺服器未提供建議，則採用帶有抖動的退避
  策略。
- 使用 `tasks/update`.
- 回覆任務執行期間提出的輸入請求；讀取終止結果和錯誤，並將 `tasks/cancel` 視為請求
  而非保證。
- 拒絕將任務控制代碼提供給不同的呼叫者。
- 將 SEP-2133 的一般擴充功能協商規則套用到任何
  擴充功能，而不只是 Tasks。

## 先備條件

完成 [無狀態請求](../../03-GettingStarted/17-stateless-core/README.md),
[多輪往返請求](../../03-GettingStarted/18-multi-round-trip/README.md),
以及 [進階協定功能](../mcp-protocol-features/README.md)。
多輪往返課程會說明 `inputRequests` 和 `inputResponses`，而
Tasks 會重複使用這兩者。

| 語言 | 執行環境 | 指定版本的 SDK | 說明 |
| --- | --- | --- | --- |
| Python | Python 3.13.17 | `mcp==2.3.0` | [Python 解決方案](solution/python/README.md) |

不需要雲端資源或模型憑證。此示範使用
stdio 傳輸。測試也會在記憶體中透過 Streamable HTTP 執行伺服器，
並使用兩個示範呼叫者。預留約 60 到 75 分鐘。

## 了解何時使用任務

有幾種 MCP 功能都與「這需要一段時間」有關，但它們回答的是不同的
問題。

| 機制 | 它回答的問題 | 持續時間 |
| --- | --- | --- |
| 進度通知 | 「這項請求進行得如何？」 | 僅在請求的回應串流保持開啟時有效。請參閱 [進階協定功能](../mcp-protocol-features/README.md#progress-and-cancellation). |
| 訂閱 | 「目錄有變動時通知我。」 | 僅在 `subscriptions/listen` 串流保持開啟時有效。請參閱 [訂閱](../../03-GettingStarted/19-subscriptions/README.md). |
| Tasks | 「我稍後會再詢問。」 | 伺服器會保留任務狀態，因此即使中斷連線仍會保留，直到 TTL 到期。 |
| 冪等性金鑰或作業金鑰 | 「你已經做過這件事了嗎？」 | 只要應用程式有儲存它，就會一直保留。這是應用程式設計的選擇，不是 MCP 功能。 |

冪等性金鑰可避免重試呼叫時重複執行副作用。工具回傳的作業
ID 若以文字形式呈現，只是一般結果中的內容。這兩種
情況下，通用 MCP 用戶端都無法輪詢結果，伺服器也不會
回傳 `resultType: "task"`。使用 Tasks 時，協定本身會定義
控制代碼、輪詢方法、輸入交換和終止狀態，因此
任何支援此擴充功能的用戶端都能跟進任務。

## 協商擴充功能

無論使用哪一種擴充功能，都遵循相同規則。
[版本管理頁面](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#extension-negotiation)
指出：

- 擴充功能識別碼 <strong>必須</strong> 遵循 `_meta` 金鑰命名規則，並帶有
  必要的前綴。像 `tasks` 這樣單獨使用的識別碼並不有效。
- 如果一方支援某擴充功能而另一方不支援，支援該擴充功能的一方
  必須 <strong>要麼</strong> 退回核心協定行為，要麼以適當的錯誤
  拒絕請求。
- 擴充功能 <strong>應</strong> 說明預期的回退行為。

[SEP-2133](https://modelcontextprotocol.io/seps/2133-extensions) 另指出，
廠商前綴 <strong>應</strong> 採用反向網域名稱，例如
`io.modelcontextprotocol` 或 `com.example`。官方擴充功能使用
`io.modelcontextprotocol` 前綴。

在 2026-07-28 版本中沒有交握程序，因此每個請求都會進行協商。
用戶端會在請求的 `_meta`:

```json
"_meta": {
  "io.modelcontextprotocol/protocolVersion": "2026-07-28",
  "io.modelcontextprotocol/clientCapabilities": {
    "extensions": { "io.modelcontextprotocol/tasks": {} }
  }
}
```

中宣告擴充功能。伺服器會在 `capabilities.extensions` 的
結果中，使用相同的識別碼進行宣告。其值 `server/discover` 表示「支援，不含設定」。 `{}` 「已支援，沒有設定。」

本實驗的回退行為說明如下：

| 用戶端未宣告 Tasks，並呼叫…… | 伺服器…… | 原因 |
| --- | --- | --- |
| `generate_report` | 同步執行報告，並回傳一般的完整結果。 | 回退至核心行為可行，因此伺服器能妥善降級。 |
| `generate_report` 使用 `require_approval: true` | 回傳錯誤 `-32021` 並附上 `data.requiredCapabilities.extensions`. | 執行期間的核准流程需要任務，因此伺服器必須拒絕該請求。 |
| `tasks/get`, `tasks/update`或 `tasks/cancel` | 回傳錯誤 `-32021`. | Tasks 規範要求對未宣告此擴充功能的用戶端這麼做。 |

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

任務一律處於五種狀態之一。

| 狀態 | 終止狀態 | 包含的 `tasks/get` 內容 |
| --- | --- | --- |
| `working` | 否 | `pollIntervalMs` （伺服器有提供建議時） |
| `input_required` | 否 | `inputRequests`，並保留所有未完成的請求 |
| `completed` | 是 | `result`，原始請求的結果，即使其中含有 `isError: true` |
| `failed` | 是 | `error`，使任務結束的 JSON-RPC 錯誤 |
| `cancelled` | 是 | 沒有其他內容 |

## 執行實驗

設定 [Python 解決方案](solution/python/README.md)，然後在
`solution/python`:

```powershell
python -W error client.py
```

用戶端會透過 stdio 啟動三個獨立的伺服器程序。三者都使用
相同的 SQLite 檔案。你會看到類似以下的輸出：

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
| `protocolVersion` | 用戶端和伺服器使用了 2026-07-28 版本。 |
| `withoutExtension` | 未選擇啟用時，相同的工具會回傳一般結果，不會建立任務。 |
| `approvalWithoutExtension` | 如果沒有任務便無法完成的呼叫，會以 `-32021`. |
| `handle` | 選擇啟用後，伺服器會回傳任務控制代碼。用戶端儲存該代碼後中斷連線。 |
| `input requested` | 新的用戶端連線到新的伺服器程序，輪詢已儲存的控制代碼，發現任務需要核准。 |
| `resumed` | 核准後，任務會以相同的報告文字完成。 |

### 閱讀線路追蹤記錄

透過 Streamable HTTP 執行的記錄儲存在
[`fixtures/wire-trace-2026-07-28.json`](../../../../05-AdvancedTopics/mcp-tasks/solution/python/fixtures/wire-trace-2026-07-28.json).
其中顯示八次交換： `server/discover`、會回傳 `tools/call` 的
任務、四次 `tasks/get` 輪詢、一次 `tasks/update`，以及最後的 `tasks/get`.
每個請求都會在 `io.modelcontextprotocol/protocolVersion: 2026-07-28`
中帶上 `_meta`。任務 ID 會替換為 `<taskId>`。以下是找到
等待輸入的任務時所發出的輪詢：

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

這段摘錄省略了一些欄位，例如 `createdAt`, `ttlMs`、
elicitation 的 `requestedSchema`，以及伺服器的 `_meta`。請注意，
`tasks/get` 結果使用 `resultType: "complete"`。只有 `CreateTaskResult`
中的 `tools/call` 使用 `"task"`.

若要檢查已提交的追蹤記錄，請執行 `python -W error wire_trace.py --check`
（位於 `solution/python`.

## 了解規則

這些規則來自
[Tasks 規範](https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md)
，除非表格另有說明。關鍵字與規範完全一致。

| 規則 | 關鍵字 | 在本實驗中的位置 | 來源 |
| --- | --- | --- | --- |
| 伺服器會向未在該請求中包含擴充功能的用戶端回傳 `CreateTaskResult` ，即使該用戶端未宣告此擴充功能 | <strong>不得</strong> | `intercept_tool_call` 會先檢查請求中宣告的擴充功能。 | [能力協商][spec-negotiation] |
| 伺服器會回傳 `CreateTaskResult` 由伺服器自行決定，且每個請求都可不同 | <strong>可以</strong> | `word_count` 一律立即回覆。 `generate_report` 會回傳任務。 | [能力協商][spec-negotiation] |
| 宣告此擴充功能的用戶端已準備好處理 `CallToolResult` 或 `CreateTaskResult` | <strong>必須</strong> | `TasksClientExtension` 會宣告 `resultType: "task"`. | [能力協商][spec-negotiation] |
| 若伺服器無法在不使用任務的情況下服務未宣告擴充功能的用戶端，就會回傳 `-32021` 並指出該擴充功能 | <strong>必須</strong> | `require_approval` 未選擇啟用時 | [能力協商][spec-negotiation] |
| `resultType` 位於 `"task"` 中 `CreateTaskResult` 且不會出現在其他任何結果中 | <strong>必須</strong>, <strong>不得</strong> | 控制代碼使用 `"task"`. `tasks/*` 結果使用 `"complete"`. | [多型結果][spec-polymorphic] |
| 伺服器只會在任務已持久建立後才回傳 `CreateTaskResult` ； | <strong>不得</strong> | 回傳控制代碼前，SQLite 插入操作就已提交。 | [任務建立][spec-creation] |
| 用戶端會遵循 `pollIntervalMs`；其值可能在任務期間變動 | <strong>應</strong>, <strong>可以</strong> | `TaskClient.wait` 會使用最新的間隔：處理中為 250 毫秒，等待輸入時為 1000 毫秒。 | [任務輪詢][spec-polling] |
| 用戶端會持續儲存任務 ID，以便重新啟動後繼續輪詢 | <strong>應</strong> | `save_handle` 以及 `load_handle` | [任務輪詢][spec-polling] |
| 對於 `input_required`, `inputRequests` 會包含所有未完成的請求 | <strong>必須</strong> | `tasks/get` 會回傳 `approval-1` ，直到收到答覆為止。 | [任務輪詢][spec-polling] |
| 用戶端會將每個 `inputRequests` 項目視同等效的獨立請求 | <strong>必須</strong> | 預設的回答政策 `decline_all`會拒絕任何未經人員審核的內容。 | [任務更新請求][spec-update] |
| 每個 `inputRequests` 金鑰在任務有效期間內都是唯一的 | <strong>必須</strong> | `approval-1` 只會發出一次。用戶端會對每個金鑰回答一次。 | [任務更新請求][spec-update] |
| 伺服器會確認 `tasks/update` 並回傳空結果，且忽略非待處理的索引鍵 | <strong>必須</strong>, <strong>應</strong> | 未知和重複的索引鍵會收到確認，但不會產生任何作用。 | [任務更新請求][spec-update] |
| 取消使用 `tasks/cancel`，絕不使用 `notifications/cancelled` | <strong>絕不可</strong> | `TaskClient.cancel` | [任務取消][spec-cancel] |
| 取消確認後，狀態可以維持為 `working` 並以非 `cancelled` | <strong>可以</strong> | 執行中的任務會在下一個步驟停止。已完成的任務則維持 `completed`. | [任務取消][spec-cancel] |
| `failed` 絕不會用於帶有 `isError: true`的工具結果。失敗的任務會包含 `error`，且應包含 `statusMessage` | <strong>絕不可</strong>, <strong>必須</strong>, <strong>應</strong> | 遭拒的核准會是 `completed` 搭配 `isError`。轉譯器錯誤會是 `failed` 搭配 `-32603`. | [任務執行錯誤][spec-exec-errors] |
| 使用 Streamable HTTP 時，用戶端會將 `Mcp-Name` 設為 `params.taskId` 用於 `tasks/get`, `tasks/update`，並且 `tasks/cancel` | <strong>必須</strong> | 請求模型會設定 `name_param = "taskId"`，因此 SDK 會填入標頭。 | [路由標頭][spec-routing] |
| 無效或未知的 `taskId` 會回傳 `-32602` | <strong>必須</strong> 用於 `tasks/get`, <strong>應</strong> 用於更新和取消 | 三種方法都會回傳 `-32602` 「擷取任務失敗：找不到任務」。 | [通訊協定錯誤][spec-protocol-errors] |
| 未宣告擴充功能的用戶端若送出 `tasks/get`, `tasks/update`或 `tasks/cancel` 會收到 `-32021` | <strong>必須</strong> | `_load` 呼叫 SDK 的 `require_client_extension`. | [通訊協定錯誤][spec-protocol-errors] |
| 任務 ID 具有足夠的熵，第三方無法猜出 | <strong>必須</strong> | `secrets.token_urlsafe(32)` | [安全性考量][spec-security] |
| 伺服器會驗證每個任務請求，並檢查其授權 | <strong>必須</strong> | 每個任務都會連同其擁有者一併儲存，且只會為該擁有者載入。 | [安全性考量][spec-security] |
| TTL 到期後，伺服器可以將任務標記為 `failed` 並將其刪除 | <strong>可以</strong> | 實驗會刪除已過期的任務，並回傳 `-32602` 「任務已過期」。 | [任務輪詢][spec-polling] |
| 使用 HTTP 時，伺服器會拒絕 `Mcp-Name` 標頭與本文不符的請求，並回傳 HTTP 400 和 `-32020` | <strong>必須</strong> (核心) | `check_routing_header` | [Streamable HTTP 伺服器驗證](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#server-validation) |

### 在本實驗中實作

這些選擇不是規格要求，而是工程實務，能
讓本實驗更安全或更容易理解。

- **對其他呼叫端的任務回傳相同錯誤.** 規格要求對每個任務請求進行
  授權檢查，但沒有定義呼叫者錯誤時的錯誤。實驗會對
  錯誤的呼叫者回傳與 `-32602` 找不到任務時相同的「找不到任務」錯誤，讓呼叫者無法得知其他人的任務是否
  存在。
  存在。
- **加入隨機抖動的退避.** 伺服器提供間隔時間時，用戶端會
  等待該時間，再加上最多 10% 的隨機抖動，藉此分散大量
  用戶端的請求。若伺服器未提供間隔時間，則退避時間會從 1 秒逐步增加，最多
  到 30 秒。
- **`Mcp-Name` 的驗證 `tasks/*`.** 核心標頭表只將
  `Mcp-Name` 列於 `tools/call`, `resources/read`、 `prompts/get`和
  之中，而 SDK 也只會檢查這些方法。由於 Tasks 規格要求用戶端
  傳送 `Mcp-Name` 進行路由，因此本實驗也將核心伺服器驗證
  規則套用至 `tasks/*` ，確保路由器和伺服器對於請求所指向的
  任務不會有不同認定。
- **延遲執行的工作器.** 模擬報告會依時鐘時間，在每次
  載入任務時推進一個步驟。這樣能讓測試結果固定。
  實際的伺服器會在背景執行工作，或使用佇列。
- **SQLite 儲存.** SQLite 足以證明任務在伺服器
  重新啟動後仍然存在。若部署中有多個伺服器執行個體，就需要共用儲存空間，
  或依據 `Mcp-Name` 將請求路由至保存該任務的執行個體。
- **stdio 上的本機主體.** stdio 沒有驗證，因此所有
  stdio 任務都屬於本機使用者。透過 HTTP 時，任務則屬於
  經過驗證的呼叫者。
- **固定的示範權杖.** HTTP 測試接受 `alice-token` 和
  `bob-token`。實際的伺服器會驗證授權伺服器
  核發的權杖。

> [!WARNING]
> 任務 ID 並不能證明呼叫者有權查看該任務。規格允許
> 伺服器將任務 ID 視為其所儲存狀態的持有者權杖，但
> 仍要求對每個任務請求進行驗證與授權檢查。請將每個任務繫結至建立它的呼叫者。
> 仍要求對每個任務請求進行驗證與授權檢查。請將每個任務繫結至建立它的呼叫者。

## 了解伺服器

[`server.py`](../../../../05-AdvancedTopics/mcp-tasks/solution/python/server.py) 定義一個擴充功能類別。
`intercept_tool_call` 會在 SDK 執行一般工具處理之前執行，因此可以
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

`methods()` 註冊 `tasks/get`, `tasks/update`，並將 `tasks/cancel` 做為
`MethodBinding` 物件，SDK 只會在通訊協定版本
2026-07-28 提供這些物件。每個任務方法都會依照相同順序載入任務：

1. 檢查 `Mcp-Name` 是否符合 `params.taskId` （HTTP）。
2. 檢查此請求是否已宣告擴充功能。
3. 只為擁有該任務的呼叫者載入任務。
4. 若任務的 TTL 已過期，則刪除任務並回傳錯誤。
5. 將模擬工作推進至目前時間。

`tasks/cancel` 只會記錄意圖。執行中的任務會在下一個
步驟邊界停止。等待輸入的任務沒有正在進行的工作，因此會
立即取消。已結束的任務則會保留其終止狀態。

本實驗不會實作 `tasks/result` 或 `tasks/list`。這些屬於
較舊的實驗性 Tasks API，並不存在於此擴充功能中。

## 了解用戶端

[`client.py`](../../../../05-AdvancedTopics/mcp-tasks/solution/python/client.py) 提供兩種使用任務的方式。

- **透明模式.** `TasksClientExtension` 會宣告擴充功能，並取得
  結果及其 `resultType: "task"`. `Client.call_tool` ，接著為你輪詢任務
  並回傳最終的 `CallToolResult`，因此你的程式碼看起來和未使用任務
  的呼叫相同。
- **明確模式.** `session.call_tool(..., allow_claimed=True)` 會回傳原始的
  控制代碼。將它儲存起來，之後再傳給 `TaskClient.wait`，由它輪詢、逐一回覆
  每個輸入請求，並回傳終止狀態。

```python
handle = await first.session.call_tool("generate_report", arguments, allow_claimed=True)
save_handle(handle_file, handle)
# ...later, in a new process...
saved = load_handle(handle_file)
state = await TaskClient(second.session, answer=approve_and_show).wait(saved)
```

`final_result` 會將終止狀態的任務轉換成 `tools/call` 原本會
回傳的結果。若發生錯誤，則會引發 `MCPError` （適用於） `failed` 和 `TaskCancelledError` （適用於）
`cancelled`.

> [!NOTE]
> 示範會自動核准輸入請求，讓流程可以在沒有
> 你的參與下執行。在實際的主機中，應像處理直接
> 請求一樣，將引出請求呈現給使用者。任務並不是更高信任度的通道。 `elicitation/create` 請求。任務並不是更高信任度的通道。

## 驗證行為

在 [`solution/python`](solution/python/README.md)中執行 21 個測試：
`test_tasks.py`:

```powershell
python -W error -m unittest -v test_tasks
```

大多數測試也會檢查負向案例，因此行為出錯時，測試會因正確的原因失敗。
大多數測試也會檢查負向案例，因此行為出錯時，測試會因正確的原因失敗。

| 測試 | 驗證內容 |
| --- | --- |
| `test_without_opt_in_same_call_returns_complete_result_and_creates_no_task` | 未啟用選擇加入時，呼叫會回傳完整結果，且任務儲存區維持空白。同一呼叫啟用選擇加入後，則會建立一個任務。 |
| `test_tasks_methods_without_negotiation_are_rejected_with_32021` | `tasks/get`, `tasks/update`，而 `tasks/cancel` 未宣告擴充功能的用戶端則會回傳 `-32021` 並指出擴充功能名稱。遭拒的取消請求不會產生任何作用。 |
| `test_call_that_needs_a_task_is_rejected_with_32021_without_opt_in` | 無法在不使用任務的情況下執行的呼叫會遭到拒絕，且不會建立任務。 |
| `test_server_advertises_tasks_and_identifiers_need_a_vendor_prefix` | `server/discover` 會在 2026-07-28 宣告擴充功能。未加上前綴的識別碼會遭拒。 |
| `test_opted_in_client_gets_immediate_result_for_fast_tool_and_task_for_long_tool` | 已選擇加入的用戶端會從 `word_count` 立即取得結果，並從 `generate_report`取得任務。無效引數會回傳工具錯誤，而非任務。 |
| `test_call_tool_resolves_a_task_transparently` | `Client.call_tool` 會回傳任務的最終結果。 |
| `test_task_survives_client_and_server_restart` | 使用相同 SQLite 檔案的新伺服器和新用戶端，可以接續已儲存的控制代碼並完成任務。已儲存的控制代碼不含擁有者資訊。空的儲存區會回傳「找不到任務」。 |
| `test_poll_loop_honours_suggested_interval_and_sends_task_id_in_mcp_name` | 關閉抖動並使用虛擬時鐘時，用戶端會精確等待建議的間隔時間 (250 毫秒，接著在等待輸入時等待 1000 毫秒)。每個 `tasks/*` 請求都會在 `Mcp-Name`. |
| `test_poll_delay_adds_bounded_jitter_and_backs_off_without_a_suggestion` | 中附上其任務 ID。實務上，抖動只會增加等待時間，且不超過 10%。若未提供建議，延遲時間會倍增，最多到 30 秒。 |
| `test_tasks_request_with_wrong_mcp_name_is_rejected_with_32020` | 錯誤或缺少的 `Mcp-Name` 會回傳 HTTP 400 和 `-32020`。正確的標頭則會回傳任務。 |
| `test_tasks_update_supplies_requested_input_and_task_resumes` | `tasks/update` 會回覆 `approval-1`，接著任務會繼續執行並完成。未知和重複的索引鍵會遭忽略。 |
| `test_declined_input_completes_with_tool_error_not_failed` | 遭拒的核准會以 `completed` 結束，並附上 `isError: true`，而不是 `failed`. |
| `test_completed_task_carries_the_tool_result` | 已完成的任務會包含工具結果。執行中的任務尚無結果。 |
| `test_failed_task_carries_the_json_rpc_error` | 失敗的任務會包含 `-32603` 和狀態訊息。 `final_result` 會引發該錯誤。 |
| `test_cancel_is_intent_and_task_stops_at_next_step` | 取消確認後，任務仍是 `working`。只有在下一個步驟之後才會 `cancelled` 取消。 |
| `test_cancel_after_completion_keeps_completed_and_waiting_task_cancels_at_once` | 取消已結束的任務後，任務仍會是 `completed`。等待輸入的任務會立即取消。 |
| `test_different_principal_is_denied_the_handle` | 其他呼叫者即使持有正確的任務 ID，使用三種任務方法都會得到「找不到任務」。擁有者的任務仍會完成。 |
| `test_unknown_and_expired_task_ids_are_invalid_params` | 未知或已過期的任務 ID 會回傳 `-32602`，且已過期的任務會遭刪除。 |
| `test_committed_trace_proves_a_2026_07_28_tasks_run` | 已提交的追蹤記錄顯示每個請求都送出了 2026-07-28。較舊的版本或缺少的 `Mcp-Name` 會被偵測到。 |
| `test_fresh_capture_matches_the_committed_trace` | 新的擷取結果會符合已提交的追蹤記錄。 |
| `test_documented_client_resumes_in_new_processes` | `client.py` 會在實際的子程序中執行、印出前面顯示的報告，並移除其狀態目錄。 |

## 疑難排解

| 症狀 | 原因與修正方式 |
| --- | --- |
| `-32021` 「用戶端未宣告必要的擴充功能」 | 請求未宣告 `io.modelcontextprotocol/tasks`。請將 `extensions=[TasksClientExtension()]` 傳入 `Client`。宣告是以請求為單位，因此每個任務請求都必須包含它。 |
| `-32602` 「擷取任務失敗：找不到任務」 | ID 有誤、任務屬於其他呼叫者，或伺服器是以不同的 `--db` 檔案啟動。 |
| `-32602` 「擷取任務失敗：任務已過期」 | 任務的 15 分鐘 TTL 已過期。請建立新任務。 |
| HTTP 400，且 `-32020` | `Mcp-Name` 不符合 `params.taskId`。請從 `client.py`傳送任務請求模型，它會替你設定標頭。 |
| `UnexpectedClaimedResult` | 你在沒有 `session.call_tool` 的情況下，對任務結果呼叫了 `allow_claimed=True`。請使用 `Client.call_tool`，或傳入 `allow_claimed=True` 並自行處理控制代碼。 |
| `test_fresh_capture_matches_the_committed_trace` 在 SDK 升級後失敗 | 追蹤記錄會記錄 SDK 的用戶端名稱和版本。使用以下指令重新產生 `python -W error wire_trace.py` 並檢視差異。 |

## 取代的內容

2025-11-25 規格有一項實驗性的
[tasks 工具](https://modelcontextprotocol.io/specification/2025-11-25/basic/utilities/tasks)
位於核心通訊協定中。它使用了一個 `task` 要求參數、一個會阻塞的
`tasks/result` 方法，以及 `tasks/list`.
[SEP-2663](https://modelcontextprotocol.io/seps/2663-tasks-extension) 將
tasks 移至此擴充功能，並變更了設計：

- 伺服器會針對每個要求決定是否傳回 task。用戶端只需
  宣告自己能處理 task 即可。
- `tasks/get` 會直接傳回最終結果，因此不需要 `tasks/result`.
- 不會有 `tasks/list`，因此一個呼叫端無法探索另一個呼叫端的
  tasks。
- 執行期間的輸入使用 `inputRequests` 和 `tasks/update`，其形狀與
  多次往返要求相同。

此擴充功能與實驗版本不具線路相容性。請勿
將舊版 `tasks/result` 或 `tasks/list` 範例複製到目前的
實作中。本實驗室的伺服器會以 `-32601` Method
not found 回應這兩種方法。

本實驗室是以下 Tasks 段落的實作延伸內容：
[進階通訊協定功能](../mcp-protocol-features/README.md#logging-and-extensions),
該處刻意未宣傳 Tasks。其他 Beta 擴充功能請參閱
[Beta 擴充功能](../mcp-beta-extensions/README.md).

## 限制

這些部分未經測試。請將其視為 <strong>未經驗證</strong>.

- 其他語言。本文件僅記載 Python 解決方案。
- 真實的 OAuth、TLS 和網路接聽程式。HTTP 測試使用記憶體內的
  ASGI 傳輸機制和固定的示範權杖。
- `notifications/tasks` 透過 `subscriptions/listen`。伺服器 **MAY** 推送
  task 狀態，但本實驗室只會輪詢。
- 對輪詢頻率高於
  `pollIntervalMs`.
- 依據 `Mcp-Name` 在多個伺服器執行個體之間進行路由。
- 對於 `-32601` 的回應 `tasks/result` 和 `tasks/list` 已透過
  手動要求檢查，而非透過測試。

## 來源出處

- [Tasks 擴充功能概覽](https://modelcontextprotocol.io/extensions/tasks/overview)
  和 [擴充功能概覽](https://modelcontextprotocol.io/extensions/overview),
  其中說明了 Beta 階段。各階段的定義見
  [SEP-3392](https://modelcontextprotocol.io/seps/3392-extension-lifecycle).
- Tasks 規格和結構描述，固定在 `modelcontextprotocol/ext-tasks`
  提交 `cc9aaac1047a9440b07486e38f37060bbebeef4c`:
  [`specification/2026-07-28/tasks.md`](https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md)
  以及
  [`schema/2026-07-28/schema.ts`](https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/schema/2026-07-28/schema.ts).
- [SEP-2663：Tasks 擴充功能](https://modelcontextprotocol.io/seps/2663-tasks-extension)
  和 [SEP-2133：擴充功能](https://modelcontextprotocol.io/seps/2133-extensions).
- Core 2026-07-28 頁面：
  [擴充功能協商](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#extension-negotiation),
  [錯誤代碼](https://modelcontextprotocol.io/specification/2026-07-28/basic/index),
  以及 [Streamable HTTP 伺服器驗證](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#server-validation).
- `mcp==2.3.0` (已安裝的 wheel): `mcp/server/extension.py` (`MethodBinding`,
  `Extension`, `intercept_tool_call`), `mcp/client/extension.py`
  (`ResultClaim`, `ClientExtension`), `mcp/server/mcpserver/server.py`
  (`require_client_extension`), `mcp/shared/inbound.py` (`Mcp-Name` 處理),
  `mcp/server/request_state.py` (`authenticated_principal`)，以及
  `mcp_types/_types.py` (僅適用於 2025-11-25 的 task 類型).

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