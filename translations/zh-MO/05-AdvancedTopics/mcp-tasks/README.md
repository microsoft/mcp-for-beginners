# Tasks 延伸功能：返回任務，而非 promise

本課程以 [MCP 規格 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

有些工具呼叫所需時間較長，客戶端不應一直等待。使用 Tasks
延伸功能時，伺服器可以返回一個 `tools/call` 任務控制代碼，而非
結果。客戶端儲存該控制代碼、中斷連線，並在稍後再次查詢。
即使重新啟動後，仍可再次查詢。

可以把任務想像成寄存衣物的取物票。你交出外套，拿到一張
票，而不用在櫃檯前等待。你可以先離開，稍後只帶着
票回來，查詢外套是否準備好。不過，取物票不能證明
外套屬於你，因此服務員仍會核實你的身分。

> [!IMPORTANT]
> Tasks 是正式的 MCP <strong>延伸功能</strong>, 並非核心協定的一部分。
> [延伸功能概覽](https://modelcontextprotocol.io/extensions/overview)
> 將其列為 **Beta**, ，正邁向 Core (（於 2026-12-04 查閱；該頁
> 沒有提供進入下一階段的日期)）。客戶端和伺服器只有在
> 協商啟用後才會使用它。Python SDK 2.3.0 沒有內置 Tasks 實作。
> 它只有較舊的 2025-11-25 實驗性任務類型。本實驗
> 會使用 SDK 的延伸功能
> 掛接自行實作該延伸功能的線上協定： `Extension` 以及 `MethodBinding` （伺服器端），還有 `ClientExtension`
> 和 `ResultClaim` （客戶端）。

## 學習目標

- 選擇啟用 `io.modelcontextprotocol/tasks` （每個請求均可選擇），並展示
  伺服器絕不會對未選擇啟用的客戶端使用 Tasks。
- 處理同一工具的兩種結果形式：即時 `CallToolResult` 結果
  和 `CreateTaskResult` 包含控制代碼的任務結果 `resultType: "task"`.
- 儲存任務控制代碼，重新啟動客戶端和伺服器，並輪詢同一
  控制代碼，直至任務完成，使用 `tasks/get`.
- 遵循伺服器建議的 `pollIntervalMs`輪詢間隔；如伺服器沒有提供建議，則採用帶抖動的退避
  策略。
- 使用 `tasks/update`.
- 回覆任務進行期間的輸入請求 `tasks/cancel` 讀取終止狀態的結果和錯誤，並將
  視為請求，而非保證。
- 拒絕向不同呼叫者提供任務控制代碼。
- 將 SEP-2133 的一般延伸功能協商規則套用於任何
  延伸功能，而不僅限於 Tasks。

## 先決條件

完成 [無狀態請求](../../03-GettingStarted/17-stateless-core/README.md),
[多次往返請求](../../03-GettingStarted/18-multi-round-trip/README.md),
以及 [進階協定功能](../mcp-protocol-features/README.md)。
多次往返課程會說明 `inputRequests` 和 `inputResponses`，而
Tasks 會重用這些功能。

| 語言 | 執行環境 | 指定版本的 SDK | 操作指引 |
| --- | --- | --- | --- |
| Python | Python 3.13.17 | `mcp==2.3.0` | [Python 解決方案](solution/python/README.md) |

無需雲端資源或模型憑證。示範使用
stdio 傳輸。測試亦會在記憶體中，使用兩個示範呼叫者，透過 Streamable HTTP 執行伺服器。
預留約 60 至 75 分鐘。

## 了解何時使用任務

有幾項 MCP 功能都用於處理「這需要一段時間」的情況。它們回答的是不同
問題。

| 機制 | 回答的問題 | 持續時間 |
| --- | --- | --- |
| 進度通知 | 「這項請求進行得如何？」 | 僅在請求的回應串流保持開啟期間。請參閱 [進階協定功能](../mcp-protocol-features/README.md#progress-and-cancellation). |
| 訂閱 | 「目錄有變動時通知我。」 | 僅在 `subscriptions/listen` 串流保持開啟期間。請參閱 [訂閱](../../03-GettingStarted/19-subscriptions/README.md). |
| Tasks | 「我稍後會再查詢。」 | 伺服器會保留任務狀態，因此即使連線中斷也會保留，直至 TTL 到期。 |
| 冪等鍵或操作鍵 | 「你之前已經執行過這項操作嗎？」 | 只要應用程式有儲存它，就會一直保留。這是應用程式的設計選擇，並非 MCP 功能。 |

冪等鍵可防止重試的呼叫重複產生副作用。工具以文字形式返回的工作
ID 只是在一般結果中的內容。在這兩種情況下，通用 MCP 客戶端都不能輪詢結果，伺服器也不會
返回
。使用 Tasks 時，協定本身會定義 `resultType: "task"`控制代碼、輪詢方法、輸入交換和終止狀態，因此
任何支援該延伸功能的客戶端都能跟進任務。
協商延伸功能

## 無論使用哪一項延伸功能，協商規則都相同。

版本控制頁面
[指出：](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#extension-negotiation)
延伸功能識別碼

- 必須 <strong>遵循</strong> 鍵值命名規則，並使用 `_meta` 必要的前綴。單獨使用
  這類識別碼並不有效。 `tasks` 如果一方支援某項延伸功能，而另一方不支援，支援該功能的一方
- 必須
  恢復核心協定的行為，或以適當錯誤拒絕 **該請求。** 延伸功能
  應
- 說明其預期的後備行為。 **SEP-2133** 補充指出，

[廠商前綴](https://modelcontextprotocol.io/seps/2133-extensions) 應
採用反向網域名稱，例如 <strong>或</strong> 。官方延伸功能使用
`io.modelcontextprotocol` 前綴。 `com.example`在 2026-07-28 版本中沒有握手程序，因此每個請求都會進行協商。
`io.modelcontextprotocol` 客戶端會在請求的

中宣告延伸功能。伺服器會在
中以相同識別碼作出宣告，該欄位位於 `_meta`:

```json
"_meta": {
  "io.modelcontextprotocol/protocolVersion": "2026-07-28",
  "io.modelcontextprotocol/clientCapabilities": {
    "extensions": { "io.modelcontextprotocol/tasks": {} }
  }
}
```

其 `capabilities.extensions` 結果中。該值
表示「支援，不含設定」。 `server/discover` 本實驗的後備行為說明如下： `{}` 客戶端沒有宣告 Tasks，並呼叫……

伺服器……

| 原因 | 同步執行報告，並返回一般的完整結果。 | 恢復核心行為可行，因此伺服器能平穩降級。 |
| --- | --- | --- |
| `generate_report` | 並附上 | 返回錯誤 |
| `generate_report` ，並附上 `require_approval: true` | 需要任務才能處理進行期間的核准，因此伺服器必須拒絕請求。 `-32021` 或 `data.requiredCapabilities.extensions`. | 返回錯誤 |
| `tasks/get`, `tasks/update`Tasks 規格要求對未宣告該延伸功能的客戶端這樣處理。 `tasks/cancel` | SDK 亦會執行前綴規則。定義一個 `-32021`. | 子類別，並使用 |

未加前綴的識別碼，會在 Python 讀取 `Extension` 類別時立即引發
錯誤。 `TypeError` 任務的運作方式
任務只會處於五種狀態之一。

## 狀態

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

終止狀態

| 內容 | 包括 | 否 `tasks/get` 伺服器有提供建議時 |
| --- | --- | --- |
| `working` | 否 | `pollIntervalMs` ，並保留所有尚未完成的請求 |
| `input_required` | 是 | `inputRequests`，即使原始請求的結果包含 |
| `completed` | 是 | `result`，即結束任務的 JSON-RPC 錯誤 `isError: true` |
| `failed` | 是 | `error`沒有其他內容 |
| `cancelled` | 執行實驗 | 設定好 |

## Python 解決方案

後，從 [執行以下指令](solution/python/README.md)客戶端會透過 stdio 啟動三個獨立的伺服器程序。三者都使用
`solution/python`:

```powershell
python -W error client.py
```

同一個 SQLite 檔案。你會看到類似以下的輸出：
輸出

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

| 顯示內容 | 客戶端和伺服器使用了 2026-07-28。 |
| --- | --- |
| `protocolVersion` | 未選擇啟用時，同一工具會返回一般結果，並沒有建立任務。 |
| `withoutExtension` | 若呼叫未能在沒有任務的情況下完成，便會以 |
| `approvalWithoutExtension` | 拒絕。 `-32021`. |
| `handle` | 選擇啟用後，伺服器返回任務控制代碼。客戶端儲存該代碼後中斷連線。 |
| `input requested` | 新客戶端與新的伺服器程序通訊，輪詢已儲存的控制代碼，並發現任務需要核准。 |
| `resumed` | 核准後，任務以相同的報告文字完成。 |

### 閱讀線上追蹤記錄

Streamable HTTP 執行記錄儲存在
[`fixtures/wire-trace-2026-07-28.json`](../../../../05-AdvancedTopics/mcp-tasks/solution/python/fixtures/wire-trace-2026-07-28.json).
其中顯示八次交換： `server/discover`一個 `tools/call` 返回
任務的請求、四次 `tasks/get` 輪詢、一次 `tasks/update`，以及最後的 `tasks/get`.
每個請求都會包含 `io.modelcontextprotocol/protocolVersion: 2026-07-28`
在 `_meta`中。任務 ID 會替換為 `<taskId>`。以下是找到
等待輸入中的任務時所發出的輪詢：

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

這段摘錄省略了幾個欄位，例如 `createdAt`, `ttlMs`、elicitation 的
，以及伺服器的 `requestedSchema`。請注意， `_meta`結果使用
`tasks/get` 。只有 `resultType: "complete"`來自 `CreateTaskResult`
的內容會使用 `tools/call` 。 `"task"`.

若要檢查已提交的追蹤記錄，請執行 `python -W error wire_trace.py --check`
（位於 `solution/python`.

## 了解規則

除非表格另有說明，否則以下規則均來自
[Tasks 規格](https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md)
。關鍵字與規格完全相同。

| 規則 | 關鍵字 | 在本實驗中的對應位置 | 來源 |
| --- | --- | --- | --- |
| 伺服器向未在該請求中包含延伸功能的客戶端返回 `CreateTaskResult` 必須不得 | **會先檢查請求所宣告的延伸功能。** | `intercept_tool_call` 能力協商 | [伺服器可按每個請求自行決定是否返回][spec-negotiation] |
| 可以 `CreateTaskResult` 一律即時回覆。 | **返回任務。** | `word_count` 能力協商 `generate_report` 宣告使用該延伸功能的客戶端須準備處理 | [或][spec-negotiation] |
| 必須 `CallToolResult` 宣告 `CreateTaskResult` | <strong>能力協商</strong> | `TasksClientExtension` 若伺服器無法在不使用任務的情況下服務未宣告使用該延伸功能的客戶端，便會返回 `resultType: "task"`. | [並指出該延伸功能][spec-negotiation] |
| 必須 `-32021` 未選擇啟用時 | <strong>能力協商</strong> | `require_approval` 只會出現在 | [中，絕不會出現在其他結果中][spec-negotiation] |
| `resultType` 必須 `"task"` 必須不得 `CreateTaskResult` 控制代碼使用 | <strong>結果使用</strong>, <strong>多型結果</strong> | 伺服器只會在任務已持久建立後才返回 `"task"`. `tasks/*` 必須不得 `"complete"`. | [SQLite 插入作業會在返回控制代碼前提交。][spec-polymorphic] |
| 建立任務 `CreateTaskResult` 客戶端應遵循 | **，其值可能在任務期間改變** | 應 | [可以][spec-creation] |
| 使用最新的間隔：工作期間為 250 毫秒，等待輸入期間為 1000 毫秒。 `pollIntervalMs`任務輪詢 | **客戶端應儲存任務 ID，以便在重新啟動後繼續輪詢**, <strong>應</strong> | `TaskClient.wait` 及 | [任務輪詢][spec-polling] |
| 若 | <strong>包含所有尚未完成的請求</strong> | `save_handle` 必須 `load_handle` | [會返回][spec-polling] |
| ，直至獲得回覆。 `input_required`, `inputRequests` 任務輪詢 | <strong>客戶端必須將每個</strong> | `tasks/get` 項目視同對應的獨立請求處理 `approval-1` 必須 | [預設回覆政策][spec-polling] |
| 會拒絕任何未經人手審閱的內容。 `inputRequests` 任務更新請求 | <strong>每個</strong> | 鍵在任務的整個生命週期內都必須唯一 `decline_all`必須 | [只會發出一次。客戶端對每個鍵只會回覆一次。][spec-update] |
| 任務更新請求 `inputRequests` 必須 | <strong>必須</strong> | `approval-1` 必須 | [任務更新請求][spec-update] |
| 伺服器確認 `tasks/update` 並傳回空結果，忽略並非待處理的鍵 | <strong>必須</strong>, <strong>應</strong> | 未知及重複的鍵會獲確認，但不會產生任何作用。 | [任務更新請求][spec-update] |
| 取消操作使用 `tasks/cancel`，絕不使用 `notifications/cancelled` | <strong>不得</strong> | `TaskClient.cancel` | [任務取消][spec-cancel] |
| 取消確認後，狀態可以維持 `working` ，亦可以結束於其他狀態 `cancelled` | <strong>可以</strong> | 執行中的任務會在下一個步驟停止。已完成的任務則維持 `completed`. | [任務取消][spec-cancel] |
| `failed` 絕不會用於工具結果的 `isError: true`。失敗的任務包含 `error`，並應包含 `statusMessage` | <strong>不得</strong>, <strong>必須</strong>, <strong>應</strong> | 遭拒的核准會是 `completed` ，並附有 `isError`。轉譯器故障會是 `failed` ，並附有 `-32603`. | [任務執行錯誤][spec-exec-errors] |
| 使用 Streamable HTTP 時，客戶端會將 `Mcp-Name` 設為 `params.taskId` 用於 `tasks/get`, `tasks/update`，並且 `tasks/cancel` | <strong>必須</strong> | 請求模型會設定 `name_param = "taskId"`，因此 SDK 會填入標頭。 | [路由標頭][spec-routing] |
| 無效或未知的 `taskId` 會傳回 `-32602` | <strong>必須</strong> 用於 `tasks/get`, <strong>應</strong> 用於更新及取消 | 三種方法都會傳回 `-32602` 「Failed to retrieve task: Task not found」。 | [協定錯誤][spec-protocol-errors] |
| 未宣告擴充功能的客戶端若傳送 `tasks/get`, `tasks/update`或 `tasks/cancel` 會收到 `-32021` | <strong>必須</strong> | `_load` 呼叫 SDK 的 `require_client_extension`. | [協定錯誤][spec-protocol-errors] |
| 任務 ID 的熵足夠高，第三方無法猜中 | <strong>必須</strong> | `secrets.token_urlsafe(32)` | [安全性考量][spec-security] |
| 伺服器會驗證每個任務請求的身份並授權 | <strong>必須</strong> | 每項任務都會連同其擁有者一併儲存，且只會為該擁有者載入。 | [安全性考量][spec-security] |
| TTL 過期後，伺服器可以將任務標記為 `failed` 並將其刪除 | <strong>可以</strong> | 此實驗會刪除過期任務，並傳回 `-32602` 「Task has expired」。 | [任務輪詢][spec-polling] |
| 使用 HTTP 時，伺服器會拒絕與本文不符的 `Mcp-Name` 標頭，並傳回 HTTP 400，且 `-32020` | <strong>必須</strong> (核心) | `check_routing_header` | [Streamable HTTP 伺服器驗證](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#server-validation) |

### 在此實驗中實踐

這些選擇並非規格要求，而是工程實踐，
令實驗更安全或更易於跟從。

- **對其他呼叫者的任務傳回相同錯誤.** 規格要求每個任務請求都進行
  授權檢查，但沒有為錯誤的呼叫者定義錯誤訊息。此實驗會對
  錯誤的呼叫者傳回與 `-32602` 任務不存在時相同的「Task not found」錯誤，
  因此呼叫者無法得知其他人的任務是否
  存在。
- **加入隨機抖動的退避.** 當伺服器建議等待間隔時，客戶端會
  等待該時間，再額外隨機等待最多 10% 的時間，藉此分散大量
  客戶端的請求。若沒有建議，則從 1 秒開始退避，最多增至 30
  秒。
- **`Mcp-Name` 對 `tasks/*`.** 核心標頭表只列出
  `Mcp-Name` 適用於 `tools/call`, `resources/read`及 `prompts/get`，而且
  SDK 只會檢查這些方法。由於 Tasks 規格要求客戶端使用
  傳送 `Mcp-Name` 進行路由，此實驗也會將核心伺服器驗證
  規則套用於 `tasks/*` ，確保路由器與伺服器對請求所指的
  任務不會有不同理解。
- **延遲執行的工作程式.** 模擬報告會根據時鐘，在每次
  載入任務時推進一個步驟，讓測試結果保持確定。
  實際伺服器會在背景或佇列中執行工作。
- **SQLite 儲存.** SQLite 足以證明任務在
  重新啟動後仍然存在。若部署包含多個伺服器執行個體，則需要共用儲存，
  或透過 `Mcp-Name` 將請求路由至持有該任務的執行個體。
- **stdio 上的本機主體.** stdio 沒有身份驗證，因此每項
  stdio 任務都屬於本機使用者。使用 HTTP 時，任務則屬於
  經身份驗證的呼叫者。
- **固定示範權杖.** HTTP 測試接受 `alice-token` 及
  `bob-token`。實際伺服器會驗證由授權伺服器
  發出的權杖。

> [!WARNING]
> 任務 ID 並不能證明呼叫者有權查看該任務。規格
> 容許伺服器將任務 ID 視為其所儲存狀態的持有者權杖，但
> 仍要求對每個任務請求進行身份驗證及授權檢查。每項任務都要綁定至
> 建立該任務的呼叫者。

## 了解伺服器

[`server.py`](../../../../05-AdvancedTopics/mcp-tasks/solution/python/server.py) 定義一個擴充功能類別。
`intercept_tool_call` 會在 SDK 正常處理工具之前執行，因此可以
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

`methods()` 註冊 `tasks/get`, `tasks/update`，並將 `tasks/cancel` 作為
`MethodBinding` 物件提供，SDK 只會在協定版本
2026-07-28 下提供這些物件。每種任務方法都會依照相同次序載入任務：

1. 檢查 `Mcp-Name` 是否符合 `params.taskId` 在 HTTP 上的設定。
2. 檢查此請求是否已宣告該擴充功能。
3. 只為任務擁有者載入任務。
4. 若任務 TTL 已過期，便刪除任務並傳回錯誤。
5. 將模擬工作推進至目前時間。

`tasks/cancel` 只會記錄取消意圖。執行中的任務會在下一個
步驟邊界停止。等待輸入的任務沒有正在執行的工作，因此會
立即取消。已結束的任務則維持其終止狀態。

此實驗沒有實作 `tasks/result` 或 `tasks/list`。這些屬於
較舊的實驗性任務 API，並不存在於此擴充功能中。

## 了解客戶端

[`client.py`](../../../../05-AdvancedTopics/mcp-tasks/solution/python/client.py) 提供兩種使用任務的方式。

- **透明模式.** `TasksClientExtension` 會宣告擴充功能，並將
  結果視為 `resultType: "task"`. `Client.call_tool` ，然後代你輪詢任務
  並傳回最終的 `CallToolResult`，因此你的程式碼看起來與從未使用任務的呼叫
  一樣。
- **明確模式.** `session.call_tool(..., allow_claimed=True)` 會傳回原始的
  控制代碼。將它儲存起來，之後再傳入 `TaskClient.wait`，此方法會輪詢、回答
  每個輸入請求一次，並傳回終止狀態。

```python
handle = await first.session.call_tool("generate_report", arguments, allow_claimed=True)
save_handle(handle_file, handle)
# ...later, in a new process...
saved = load_handle(handle_file)
state = await TaskClient(second.session, answer=approve_and_show).wait(saved)
```

`final_result` 會將終止狀態的任務轉換成 `tools/call` 原本會
傳回的內容。若遇到 `MCPError` ，會針對 `failed` 及 `TaskCancelledError` 引發例外。
`cancelled`.

> [!NOTE]
> 示範會自動核准輸入請求，讓流程不需要
> 你在場也能執行。在實際主機中，應像處理直接
> 請求一樣，將引出請求展示給使用者。任務並不是更高信任等級的通道。 `elicitation/create` 請求。任務並不是更高信任等級的通道。

## 驗證行為

在 [`solution/python`](solution/python/README.md)中執行 21 項測試：
`test_tasks.py`:

```powershell
python -W error -m unittest -v test_tasks
```

大部分測試亦會檢查負面情況，因此行為出錯時，測試會因正確的原因失敗。
行為出錯時，測試會因正確的原因失敗。

| 測試 | 驗證內容 |
| --- | --- |
| `test_without_opt_in_same_call_returns_complete_result_and_creates_no_task` | 未選擇加入時，呼叫會傳回完整結果，任務儲存庫會保持空白。同一呼叫選擇加入後則會建立一項任務。 |
| `test_tasks_methods_without_negotiation_are_rejected_with_32021` | `tasks/get`, `tasks/update`及 `tasks/cancel` 來自未宣告擴充功能的客戶端時會遭拒，並指出該擴充功能。遭拒的取消操作不會產生作用。 `-32021` 來自未宣告擴充功能的客戶端時會遭拒，並指出該擴充功能。遭拒的取消操作不會產生作用。 |
| `test_call_that_needs_a_task_is_rejected_with_32021_without_opt_in` | 若呼叫無法在沒有任務的情況下執行，便會遭拒，且不會建立任務。 |
| `test_server_advertises_tasks_and_identifiers_need_a_vendor_prefix` | `server/discover` 會在 2026-07-28 宣告擴充功能。未加前綴的識別碼會遭拒。 |
| `test_opted_in_client_gets_immediate_result_for_fast_tool_and_task_for_long_tool` | 選擇加入的客戶端會立即從 `word_count` 取得結果，並從 `generate_report`取得任務。無效引數會傳回工具錯誤，而非建立任務。 |
| `test_call_tool_resolves_a_task_transparently` | `Client.call_tool` 會傳回任務的最終結果。 |
| `test_task_survives_client_and_server_restart` | 使用同一 SQLite 檔案的新伺服器及新客戶端，可以繼續執行已儲存的控制代碼直至完成。已儲存的控制代碼不包含擁有者資訊。空的儲存庫會傳回「Task not found」。 |
| `test_poll_loop_honours_suggested_interval_and_sends_task_id_in_mcp_name` | 關閉隨機抖動並使用虛擬時鐘時，客戶端會完全按照建議的間隔等待 (先等待 250 毫秒，再於等待輸入時等待 1000 毫秒)。每個 `tasks/*` 請求都會在 `Mcp-Name`. |
| `test_poll_delay_adds_bounded_jitter_and_backs_off_without_a_suggestion` | 中攜帶任務 ID。 |
| `test_tasks_request_with_wrong_mcp_name_is_rejected_with_32020` | 實踐：隨機抖動只會增加等待時間，且不會超過 10%。若沒有建議，等待時間會倍增，最多至 30 秒。 `Mcp-Name` 錯誤或缺少 `-32020`會傳回 HTTP 400 及 |
| `test_tasks_update_supplies_requested_input_and_task_resumes` | `tasks/update` 。正確的值則會傳回任務。 `approval-1`會回答 |
| `test_declined_input_completes_with_tool_error_not_failed` | ，任務便會恢復並完成。未知及重複的鍵會被忽略。 `completed` 遭拒的核准會以 `isError: true`結束，並附有 `failed`. |
| `test_completed_task_carries_the_tool_result` | ，而非 |
| `test_failed_task_carries_the_json_rpc_error` | 。已完成的任務會包含工具結果；執行中的任務則尚未有結果。 `-32603` 會包含 `final_result` 及狀態訊息。 |
| `test_cancel_is_intent_and_task_stops_at_next_step` | 會引發該錯誤。 `working`取消確認後，任務仍然是 `cancelled` 。只有到下一個步驟時才會 |
| `test_cancel_after_completion_keeps_completed_and_waiting_task_cancels_at_once` | 取消已完成的任務不會改變其 `completed`狀態。等待輸入的任務會立即取消。 |
| `test_different_principal_is_denied_the_handle` | 其他呼叫者即使持有正確的任務 ID，使用三種任務方法都會收到「Task not found」。擁有者的任務仍會完成。 |
| `test_unknown_and_expired_task_ids_are_invalid_params` | 未知及過期的任務 ID 會傳回 `-32602`，而過期任務會被刪除。 |
| `test_committed_trace_proves_a_2026_07_28_tasks_run` | 已提交的追蹤記錄在每個請求中都傳送了 2026-07-28。降級的版本或缺少的 `Mcp-Name` 都會被偵測到。 |
| `test_fresh_capture_matches_the_committed_trace` | 新的擷取內容與已提交的追蹤記錄相符。 |
| `test_documented_client_resumes_in_new_processes` | `client.py` 會在真正的子程序中執行，輸出先前顯示的報告，並移除其狀態目錄。 |

## 疑難排解

| 症狀 | 原因及修正方法 |
| --- | --- |
| `-32021` 「Client did not declare required extension」 | 該請求沒有宣告 `io.modelcontextprotocol/tasks`。請將 `extensions=[TasksClientExtension()]` 傳入 `Client`。宣告以每個請求為單位，因此每個任務請求都必須包含它。 |
| `-32602` 「Failed to retrieve task: Task not found」 | ID 有誤、任務屬於其他呼叫者，或伺服器使用了不同的 `--db` 檔案啟動。 |
| `-32602` 「Failed to retrieve task: Task has expired」 | 任務的 15 分鐘 TTL 已過期。請開始新任務。 |
| HTTP 400，並附有 `-32020` | `Mcp-Name` 與 `params.taskId`不符。請傳送來自 `client.py`的任務請求模型，這些模型會自動設定標頭。 |
| `UnexpectedClaimedResult` | 你對任務結果呼叫了 `session.call_tool` ，但沒有使用 `allow_claimed=True`。請使用 `Client.call_tool`，或傳入 `allow_claimed=True` 並自行處理控制代碼。 |
| `test_fresh_capture_matches_the_committed_trace` 升級 SDK 後失效 | 追蹤記錄會記錄 SDK 的用戶端名稱和版本。請使用 `python -W error wire_trace.py` 重新產生，並檢視差異。 |

## 取代的內容

2025-11-25 規格中有一項實驗性
[任務工具](https://modelcontextprotocol.io/specification/2025-11-25/basic/utilities/tasks)
位於核心協定中。它使用 `task` 請求參數、一個阻塞式
`tasks/result` 方法，以及 `tasks/list`.
[SEP-2663](https://modelcontextprotocol.io/seps/2663-tasks-extension) 將
任務移至此擴充功能，並更改了設計：

- 伺服器會按每個請求決定是否傳回任務。用戶端只需
  聲明自己能處理任務。
- `tasks/get` 會直接內嵌傳回最終結果，因此不會有 `tasks/result`.
- 不會有 `tasks/list`，因此一位呼叫者無法發現另一位呼叫者的
  任務。
- 執行期間的輸入會使用 `inputRequests` 及 `tasks/update`，其結構與多次往返請求
  相同。

此擴充功能與實驗版本的線上協定不相容。請勿將較舊的
複製到 `tasks/result` 或 `tasks/list` 範例帶到目前的
實作中。此實驗室的伺服器對這兩種方法都會回覆 `-32601` 方法
找不到。

此實驗室是對
[進階協定功能](../mcp-protocol-features/README.md#logging-and-extensions),
中「任務」段落的實作延伸；該內容刻意沒有宣傳任務功能。其他 Beta 擴充功能請參閱
[Beta 擴充功能](../mcp-beta-extensions/README.md).

## 限制

以下部分未經測試。請將它們視為 <strong>未經驗證</strong>.

- 其他語言。此處僅記錄 Python 解決方案。
- 真實的 OAuth、TLS 和網絡監聽器。HTTP 測試使用記憶體內的
  ASGI 傳輸和固定的示範權杖。
- `notifications/tasks` 透過 `subscriptions/listen`。伺服器 <strong>可以</strong> 推送
  任務狀態，但此實驗室只會輪詢。
- 對輪詢速度快於
  `pollIntervalMs`.
- 的用戶端進行伺服器端速率限制。 `Mcp-Name` 在多個伺服器執行個體之間進行路由。
- 對 `-32601` 的回應 `tasks/result` 和 `tasks/list` 已
  以手動請求檢查，而非透過測試檢查。

## 來源出處

- [任務擴充功能概覽](https://modelcontextprotocol.io/extensions/tasks/overview)
  及 [擴充功能概覽](https://modelcontextprotocol.io/extensions/overview),
  其中說明了 Beta 階段。各階段定義於
  [SEP-3392](https://modelcontextprotocol.io/seps/3392-extension-lifecycle).
- 任務規格和結構描述，固定於 `modelcontextprotocol/ext-tasks`
  提交 `cc9aaac1047a9440b07486e38f37060bbebeef4c`:
  [`specification/2026-07-28/tasks.md`](https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md)
  及
  [`schema/2026-07-28/schema.ts`](https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/schema/2026-07-28/schema.ts).
- [SEP-2663：任務擴充功能](https://modelcontextprotocol.io/seps/2663-tasks-extension)
  及 [SEP-2133：擴充功能](https://modelcontextprotocol.io/seps/2133-extensions).
- 核心 2026-07-28 頁面：
  [擴充功能協商](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#extension-negotiation),
  [錯誤代碼](https://modelcontextprotocol.io/specification/2026-07-28/basic/index),
  和 [Streamable HTTP 伺服器驗證](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#server-validation).
- `mcp==2.3.0` (已安裝的 wheel): `mcp/server/extension.py` (`MethodBinding`,
  `Extension`, `intercept_tool_call`), `mcp/client/extension.py`
  (`ResultClaim`, `ClientExtension`), `mcp/server/mcpserver/server.py`
  (`require_client_extension`), `mcp/shared/inbound.py` (`Mcp-Name` 處理),
  `mcp/server/request_state.py` (`authenticated_principal`)，以及
  `mcp_types/_types.py` (僅限 2025-11-25 版本的任務類型).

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