# Tasks 擴充功能：返回任務，而非 promise

本課程以 [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

有些工具呼叫所需時間較長，客戶端不應一直等待。透過 Tasks
擴充功能，伺服器可以返回 `tools/call` 以及任務控制代碼，而不是
結果。客戶端儲存該控制代碼、中斷連線，稍後再查詢。
即使重新啟動後，仍可再次查詢。

可以把任務想像成寄存外套的票據。你交出外套，拿到一張
票據，而不是在櫃檯前等候。你可以離開，稍後只帶着
票據回來，查問外套是否準備好。不過，票據不能證明
外套是你的，因此職員仍會核實你的身份。

> [!IMPORTANT]
> Tasks 是官方的 MCP <strong>擴充功能</strong>, 而非核心協定的一部分。
> [擴充功能概覽](https://modelcontextprotocol.io/extensions/overview)
> 將它列為 **Beta**, 正朝着納入核心協定的方向發展 (截至 2026-12-04；該頁面
> 沒有提供進入此階段的日期)。客戶端和伺服器只有在
> 協商後才會使用它。Python SDK 2.3.0 沒有內置的 Tasks 實作。
> 它唯一的任務類型是較舊的 2025-11-25 實驗性類型。本實驗
> 會自行實作擴充功能的線上協定契約，並使用 SDK 的擴充功能
> 掛鈎： `Extension` 和 `MethodBinding` 在伺服器端，以及 `ClientExtension`
> 和 `ResultClaim` 在客戶端。

## 學習目標

- 選擇啟用 `io.modelcontextprotocol/tasks` 每個請求，並證明
  伺服器絕不會對未選擇啟用的客戶端使用 Tasks。
- 處理同一工具的兩種結果形式：即時 `CallToolResult` 結果
  以及 `CreateTaskResult` 任務 `resultType: "task"`.
- 儲存任務控制代碼，重新啟動客戶端和伺服器，並輪詢同一個
  控制代碼，直至完成 `tasks/get`.
- 遵從伺服器建議的 `pollIntervalMs`間隔；如伺服器沒有建議間隔，則使用帶隨機抖動的退避
  策略。
- 回應任務進行中的輸入請求，並使用 `tasks/update`.
- 讀取終端結果和錯誤，並將 `tasks/cancel` 視為請求
  而非保證。
- 拒絕向其他呼叫者提供任務控制代碼。
- 將 SEP-2133 的一般擴充功能協商規則套用至任何
  擴充功能，而不只是 Tasks。

## 先決條件

完成 [無狀態請求](../../03-GettingStarted/17-stateless-core/README.md),
[多次往返請求](../../03-GettingStarted/18-multi-round-trip/README.md),
和 [進階協定功能](../mcp-protocol-features/README.md)。
多次往返課程會解釋 `inputRequests` 和 `inputResponses`，而
Tasks 會重用這兩者。

| 語言 | 執行環境 | 指定版本的 SDK | 指引 |
| --- | --- | --- | --- |
| Python | Python 3.13.17 | `mcp==2.3.0` | [Python 解答](solution/python/README.md) |

不需要雲端資源或模型憑證。示範使用
stdio 傳輸。測試亦會以記憶體方式，透過 Streamable HTTP 執行伺服器，
並使用兩個示範呼叫者。預留約 60 至 75 分鐘。

## 了解何時使用任務

多項 MCP 功能都與「這需要一點時間」有關，但各自回答不同
問題。

| 機制 | 所回答的問題 | 持續時間 |
| --- | --- | --- |
| 進度通知 | 「這個請求進展如何？」 | 只在請求的回應串流仍然開啟時有效。請參閱 [進階協定功能](../mcp-protocol-features/README.md#progress-and-cancellation). |
| 訂閱 | 「目錄有變更時通知我。」 | 只在一個 `subscriptions/listen` 串流仍然開啟時有效。請參閱 [訂閱](../../03-GettingStarted/19-subscriptions/README.md). |
| Tasks | 「我稍後再查詢。」 | 伺服器會保留任務狀態，因此即使中斷連線也會繼續存在，直至 TTL 到期。 |
| 冪等鍵或操作鍵 | 「你之前已經做過這件事嗎？」 | 只要你的應用程式有儲存它便會保留。這是應用程式設計選擇，並非 MCP 功能。 |

冪等鍵可防止重試的呼叫重複執行副作用。工具以文字形式返回的工作
ID 只是一般結果中的內容。在這兩種
情況下，一般 MCP 客戶端都無法輪詢結果，而伺服器也不會
返回 `resultType: "task"`。使用 Tasks 時，協定本身會定義
控制代碼、輪詢方法、輸入交換和終端狀態，因此
任何支援此擴充功能的客戶端都能跟進任務。

## 協商擴充功能

無論使用哪一項擴充功能，都遵從相同規則。
[版本控制頁面](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#extension-negotiation)
指出：

- 擴充功能識別碼 <strong>必須</strong> 遵從 `_meta` 鍵值命名規則，並帶有
  必需的前綴。單獨使用 `tasks` 這類識別碼並不有效。
- 如果一方支援某項擴充功能，而另一方不支援，支援該擴充功能的一方
  必須 <strong>要麼</strong> 退回核心協定行為，要麼以適當錯誤
  拒絕請求。
- 擴充功能 <strong>應該</strong> 說明預期的後備行為。

[SEP-2133](https://modelcontextprotocol.io/seps/2133-extensions) 另有指出，
供應商前綴 <strong>應該</strong> 採用反向網域名稱，例如
`io.modelcontextprotocol` 或 `com.example`。官方擴充功能使用
`io.modelcontextprotocol` 前綴。

在 2026-07-28 版本中沒有握手程序，因此每個請求都會進行協商。
客戶端會在請求的 `_meta`:

```json
"_meta": {
  "io.modelcontextprotocol/protocolVersion": "2026-07-28",
  "io.modelcontextprotocol/clientCapabilities": {
    "extensions": { "io.modelcontextprotocol/tasks": {} }
  }
}
```

中宣告擴充功能。伺服器會在 `capabilities.extensions` 下，以相同識別碼
的 `server/discover` 結果中公布此擴充功能。值 `{}` 代表「支援，沒有設定」。

本實驗這樣說明後備行為：

| 客戶端沒有宣告 Tasks，並呼叫…… | 伺服器…… | 原因 |
| --- | --- | --- |
| `generate_report` | 會同步執行報告，並返回一般的完整結果。 | 退回核心行為可行，因此伺服器能優雅地降級。 |
| `generate_report` 而且 `require_approval: true` | 返回錯誤 `-32021` ，因為 `data.requiredCapabilities.extensions`. | 進行中的核准需要任務，因此伺服器必須拒絕請求。 |
| `tasks/get`, `tasks/update`或 `tasks/cancel` | 返回錯誤 `-32021`. | Tasks 規格要求，對沒有宣告此擴充功能的客戶端必須這樣處理。 |

SDK 亦會強制執行前綴規則。定義一個 `Extension` 子類別，並使用
沒有前綴的識別碼，會在 Python 讀取 `TypeError` 類別時立即引發
例外。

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

任務必定處於以下五種狀態之一。

| 狀態 | 終端狀態 | 內容 `tasks/get` 包括 |
| --- | --- | --- |
| `working` | 否 | `pollIntervalMs` 如果伺服器有建議間隔，便會包含 |
| `input_required` | 否 | `inputRequests`，並保存所有尚未完成的請求 |
| `completed` | 是 | `result`，原始請求的結果，即使它包含 `isError: true` |
| `failed` | 是 | `error`，令任務結束的 JSON-RPC 錯誤 |
| `cancelled` | 是 | 沒有額外內容 |

## 執行實驗

設定 [Python 解答](solution/python/README.md)，然後從以下位置執行：
`solution/python`:

```powershell
python -W error client.py
```

客戶端會透過 stdio 啟動三個獨立的伺服器程序。三者均使用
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

| 輸出 | 所顯示的內容 |
| --- | --- |
| `protocolVersion` | 客戶端和伺服器使用了 2026-07-28。 |
| `withoutExtension` | 未選擇啟用時，同一工具返回一般結果。沒有建立任務。 |
| `approvalWithoutExtension` | 無法在沒有任務的情況下完成的呼叫會以 `-32021`. |
| `handle` | 選擇啟用後，伺服器返回任務控制代碼。客戶端儲存該控制代碼，然後中斷連線。 |
| `input requested` | 新客戶端與新的伺服器程序通訊，輪詢已儲存的控制代碼，並發現任務需要核准。 |
| `resumed` | 核准後，任務以相同的報告文字完成。 |

### 閱讀線上追蹤記錄

透過 Streamable HTTP 執行的記錄儲存在
[`fixtures/wire-trace-2026-07-28.json`](../../../../05-AdvancedTopics/mcp-tasks/solution/python/fixtures/wire-trace-2026-07-28.json).
其中展示了八次交換： `server/discover`、會返回 `tools/call` 的
任務、四次 `tasks/get` 輪詢、一次 `tasks/update`，以及最後的 `tasks/get`.
每個請求都帶有 `io.modelcontextprotocol/protocolVersion: 2026-07-28`
，位於 `_meta`。任務 ID 會替換成 `<taskId>`。以下是查詢到
任務正在等待輸入時的輪詢：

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

此摘錄省略了部分欄位，例如 `createdAt`, `ttlMs`、
elicitation 的 `requestedSchema`，以及伺服器的 `_meta`。請注意，
`tasks/get` 結果使用 `resultType: "complete"`。只有來自 `CreateTaskResult`
的 `tools/call` 使用 `"task"`.

如要檢查已提交的追蹤記錄，請執行 `python -W error wire_trace.py --check`
，位置是 `solution/python`.

## 了解規則

以下規則來自
[Tasks 規格](https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md)
，除非表格另有註明。關鍵字與規格完全一致。

| 規則 | 關鍵字 | 在實驗中的位置 | 來源 |
| --- | --- | --- | --- |
| 伺服器返回 `CreateTaskResult` 給在該請求中沒有包含此擴充功能的客戶端 | <strong>不得</strong> | `intercept_tool_call` 會先檢查請求中宣告的擴充功能。 | [能力協商][spec-negotiation] |
| 伺服器返回 `CreateTaskResult` 由伺服器按每個請求自行決定 | <strong>可以</strong> | `word_count` 會一律即時作答。 `generate_report` 會返回任務。 | [能力協商][spec-negotiation] |
| 宣告擴充功能的客戶端已準備好處理 `CallToolResult` 或 `CreateTaskResult` | <strong>必須</strong> | `TasksClientExtension` 聲明 `resultType: "task"`. | [能力協商][spec-negotiation] |
| 若伺服器無法在不使用任務的情況下服務未宣告擴充功能的客戶端，便會返回 `-32021` 並指出該擴充功能 | <strong>必須</strong> | `require_approval` 在未選擇啟用時 | [能力協商][spec-negotiation] |
| `resultType` 只會出現在 `"task"` 上 `CreateTaskResult` 而不會出現在任何其他結果中 | <strong>必須</strong>, <strong>不得</strong> | 控制代碼使用 `"task"`. `tasks/*` 結果使用 `"complete"`. | [多態結果][spec-polymorphic] |
| 伺服器返回 `CreateTaskResult` 只會在任務已持久建立後 | <strong>不得</strong> | 返回控制代碼前，SQLite 插入操作已提交。 | [建立任務][spec-creation] |
| 客戶端遵從 `pollIntervalMs`，它可以在任務進行期間變更 | <strong>應該</strong>, <strong>可以</strong> | `TaskClient.wait` 會使用最新間隔：處理中為 250 ms，等待輸入時為 1000 ms。 | [輪詢任務][spec-polling] |
| 客戶端會保存任務 ID，讓輪詢可以在重新啟動後繼續 | <strong>應該</strong> | `save_handle` 並且 `load_handle` | [輪詢任務][spec-polling] |
| 對於 `input_required`, `inputRequests` 包含所有尚未完成的請求 | <strong>必須</strong> | `tasks/get` 會返回 `approval-1` 直至獲得回覆。 | [輪詢任務][spec-polling] |
| 客戶端會將每個 `inputRequests` 項目視為等同的獨立請求 | <strong>必須</strong> | 預設的回覆政策 `decline_all`會拒絕任何未經人員審閱的內容。 | [任務更新請求][spec-update] |
| 每個 `inputRequests` 鍵在任務存續期間都必須保持唯一 | <strong>必須</strong> | `approval-1` 只會發出一次。客戶端會對每個鍵回覆一次。 | [任務更新請求][spec-update] |
| 伺服器會確認 `tasks/update` 並傳回空結果，亦會忽略並非待處理的 key | <strong>必須</strong>, <strong>應該</strong> | 未知及重複的 key 會獲確認，但不會產生任何作用。 | [工作更新請求][spec-update] |
| 取消會使用 `tasks/cancel`，絕不使用 `notifications/cancelled` | <strong>絕不可</strong> | `TaskClient.cancel` | [工作取消][spec-cancel] |
| 收到取消確認後，狀態仍可維持 `working` ，亦可結束於 `cancelled` | <strong>可以</strong> | 正在執行的工作會在下一個步驟停止。已完成的工作則維持 `completed`. | [工作取消][spec-cancel] |
| `failed` 絕不會用於工具結果 `isError: true`。失敗的工作包括 `error`，並應包括 `statusMessage` | <strong>絕不可</strong>, <strong>必須</strong>, <strong>應該</strong> | 被拒絕的批准會是 `completed` 並帶有 `isError`。轉譯器故障會是 `failed` 並帶有 `-32603`. | [工作執行錯誤][spec-exec-errors] |
| 在 Streamable HTTP 上，客戶端會將 `Mcp-Name` 設為 `params.taskId` 用於 `tasks/get`, `tasks/update`，而且 `tasks/cancel` | <strong>必須</strong> | 請求模型會設定 `name_param = "taskId"`，因此 SDK 會填入標頭。 | [路由標頭][spec-routing] |
| 無效或未知的 `taskId` 會傳回 `-32602` | <strong>必須</strong> 適用於 `tasks/get`, <strong>應該</strong> 適用於更新及取消 | 三個方法都會傳回 `-32602` 「擷取工作失敗：找不到工作」。 | [通訊協定錯誤][spec-protocol-errors] |
| 未聲明擴充功能的客戶端若傳送 `tasks/get`, `tasks/update`或 `tasks/cancel` 會得到 `-32021` | <strong>必須</strong> | `_load` 會呼叫 SDK 的 `require_client_extension`. | [通訊協定錯誤][spec-protocol-errors] |
| 工作 ID 有足夠的熵，第三方無法猜中 | <strong>必須</strong> | `secrets.token_urlsafe(32)` | [安全性考慮][spec-security] |
| 伺服器會驗證每個工作請求並檢查其授權 | <strong>必須</strong> | 每項工作都會連同其擁有者一併儲存，而且只會為該擁有者載入。 | [安全性考慮][spec-security] |
| TTL 過後，伺服器可以將工作標記為 `failed` 並將其刪除 | <strong>可以</strong> | 實驗室會刪除已過期的工作並傳回 `-32602` 「工作已過期」。 | [工作輪詢][spec-polling] |
| 在 HTTP 上，伺服器會拒絕與本文不相符的 `Mcp-Name` 標頭，並以 HTTP 400 回應，且 `-32020` | <strong>必須</strong> (核心) | `check_routing_header` | [Streamable HTTP 伺服器驗證](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#server-validation) |

### 本實驗室的實作做法

這些選擇並非規格要求，而是工程實踐，旨在
令實驗室更安全或更容易跟從。

- **對另一位呼叫者的工作傳回相同錯誤.** 規格要求每個工作請求都進行
  授權檢查，但沒有為錯誤的呼叫者定義錯誤訊息。實驗室會對
  錯誤的呼叫者傳回與 `-32602` 工作不存在時相同的「找不到工作」錯誤，讓呼叫者無法得知其他人的工作是否
  存在。
  。
- **加入隨機抖動的退避.** 伺服器提供間隔建議時，客戶端會
  等待該時間，再加上最多 10% 的隨機抖動，讓大量客戶端分散
  請求時間。若沒有建議，則會逐步延長等待時間，由 1 秒增至最多 30
  秒。
- **`Mcp-Name` 的驗證 `tasks/*`.** 核心標頭表列出
  `Mcp-Name` 僅適用於 `tools/call`, `resources/read`、以及 `prompts/get`、以及
  SDK 也只會檢查這些方法。由於 Tasks 規格要求客戶端
  傳送 `Mcp-Name` 作路由用途，實驗室會將核心伺服器驗證
  規則套用至 `tasks/*` ，確保路由器與伺服器不會對請求所指的
  工作有不同理解。
- **延遲執行的工作器.** 模擬報告會根據時鐘，在每次
  載入工作時推進一個步驟。這樣可確保測試結果具決定性。
  實際伺服器會在背景或佇列中執行工作。
- **SQLite 儲存.** SQLite 足以證明工作在伺服器
  重新啟動後仍然存在。若部署有多個伺服器執行個體，則需要共用儲存，
  或按 `Mcp-Name` 將請求路由至存有該工作的執行個體。
- **stdio 上的本機主體.** stdio 沒有驗證，因此每項
  stdio 工作都屬於本機使用者。透過 HTTP 時，工作則屬於已
  驗證的呼叫者。
- **固定示範 token.** HTTP 測試接受 `alice-token` 及
  `bob-token`。實際伺服器會驗證授權伺服器
  簽發的 token。

> [!WARNING]
> 工作 ID 並不代表呼叫者有權查看該工作。規格
> 容許伺服器將工作 ID 視為其已儲存狀態的 bearer token，但
> 仍要求對每個工作請求進行驗證及授權
> 檢查。每項工作都應綁定至建立該工作的呼叫者。

## 了解伺服器

[`server.py`](../../../../05-AdvancedTopics/mcp-tasks/solution/python/server.py) 定義一個擴充功能類別。
`intercept_tool_call` 會在 SDK 的一般工具處理之前執行，因此可
選擇結果格式：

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

`methods()` 會註冊 `tasks/get`, `tasks/update`，並 `tasks/cancel` 作為
`MethodBinding` SDK 只會在通訊協定版本
2026-07-28 下提供的物件。每個工作方法都會按以下次序以相同方式載入工作：

1. 檢查 `Mcp-Name` 是否符合 `params.taskId` （適用於 HTTP）。
2. 檢查此請求是否聲明了擴充功能。
3. 只為擁有該工作的呼叫者載入工作。
4. 若工作已超過 TTL，則刪除工作並傳回錯誤。
5. 將模擬工作推進至目前時間。

`tasks/cancel` 只會記錄取消意圖。正在執行的工作會在下一個
步驟邊界停止。等待輸入的工作沒有正在進行的工作，因此會
立即取消。已結束的工作則會保留其終結狀態。

本實驗室不會實作 `tasks/result` 或 `tasks/list`。它們屬於
較舊的實驗性 Tasks API，並不存在於此擴充功能中。

## 了解客戶端

[`client.py`](../../../../05-AdvancedTopics/mcp-tasks/solution/python/client.py) 提供兩種使用工作的方法。

- **透明模式.** `TasksClientExtension` 會聲明擴充功能，並將
  結果交給 `resultType: "task"`. `Client.call_tool` ，之後由它輪詢工作
  並傳回最終的 `CallToolResult`，因此你的程式碼看起來與
  未使用工作時的呼叫相同。
- **明確模式.** `session.call_tool(..., allow_claimed=True)` 會傳回原始的
  控制代碼。將它儲存起來，之後傳入 `TaskClient.wait`，由它輪詢、逐一回應
  每個輸入請求，並傳回終結狀態。

```python
handle = await first.session.call_tool("generate_report", arguments, allow_claimed=True)
save_handle(handle_file, handle)
# ...later, in a new process...
saved = load_handle(handle_file)
state = await TaskClient(second.session, answer=approve_and_show).wait(saved)
```

`final_result` 會將終結的工作轉換成 `tools/call` 原本會
傳回的內容。遇到 `MCPError` 時會引發錯誤 `failed` ，而遇到 `TaskCancelledError` 時亦會引發錯誤
`cancelled`.

> [!NOTE]
> 示範會自動批准輸入請求，讓流程可以在沒有
> 你的情況下執行。在實際的主機中，應像處理直接
> 請求一樣，向使用者顯示引出請求。工作並非更高信任度的通道。 `elicitation/create` 。

## 驗證行為

在 [`solution/python`](solution/python/README.md)執行 21 項測試，位於
`test_tasks.py`:

```powershell
python -W error -m unittest -v test_tasks
```

大部分測試亦會檢查負面案例，因此若行為出現問題，測試會因正確原因而失敗。
。

| 測試 | 驗證內容 |
| --- | --- |
| `test_without_opt_in_same_call_returns_complete_result_and_creates_no_task` | 未選擇加入時，呼叫會傳回完整結果，而工作儲存區保持空白。同一呼叫選擇加入後則會建立一項工作。 |
| `test_tasks_methods_without_negotiation_are_rejected_with_32021` | `tasks/get`, `tasks/update`，而且 `tasks/cancel` 來自未聲明擴充功能的客戶端會傳回 `-32021` 並指出該擴充功能。遭拒的取消請求不會產生作用。 |
| `test_call_that_needs_a_task_is_rejected_with_32021_without_opt_in` | 無法在不使用工作的情況下執行的呼叫會遭拒，而且不會建立工作。 |
| `test_server_advertises_tasks_and_identifiers_need_a_vendor_prefix` | `server/discover` 會在 2026-07-28 宣告擴充功能。未加前綴的識別碼會遭拒。 |
| `test_opted_in_client_gets_immediate_result_for_fast_tool_and_task_for_long_tool` | 已選擇加入的客戶端會從 `word_count` 取得即時結果，並從 `generate_report`取得工作。無效引數會傳回工具錯誤，而不是工作。 |
| `test_call_tool_resolves_a_task_transparently` | `Client.call_tool` 會傳回工作的最終結果。 |
| `test_task_survives_client_and_server_restart` | 使用同一個 SQLite 檔案的新伺服器及新客戶端，可接續已儲存的控制代碼直至完成。已儲存的控制代碼不包含擁有者。空的儲存區會傳回「找不到工作」。 |
| `test_poll_loop_honours_suggested_interval_and_sends_task_id_in_mcp_name` | 關閉抖動並使用虛擬時鐘時，客戶端會精確等待建議的間隔 (250 毫秒，然後在等待輸入時等待 1000 毫秒)。每個 `tasks/*` 請求都會在 `Mcp-Name`. |
| `test_poll_delay_adds_bounded_jitter_and_backs_off_without_a_suggestion` | 中攜帶其工作 ID。實作做法：抖動只會增加等待時間，且不會超過 10%。若沒有建議，延遲時間會倍增至最多 30 秒。 |
| `test_tasks_request_with_wrong_mcp_name_is_rejected_with_32020` | 錯誤或缺少的 `Mcp-Name` 會傳回 HTTP 400，並附帶 `-32020`。正確的標頭則會傳回工作。 |
| `test_tasks_update_supplies_requested_input_and_task_resumes` | `tasks/update` 會回應 `approval-1`，然後工作會恢復並完成。未知及重複的 key 會被忽略。 |
| `test_declined_input_completes_with_tool_error_not_failed` | 遭拒的批准會以 `completed` 結束，並帶有 `isError: true`，而非 `failed`. |
| `test_completed_task_carries_the_tool_result` | 已完成的工作會附帶工具結果。正在執行的工作尚無結果。 |
| `test_failed_task_carries_the_json_rpc_error` | 失敗的工作會附帶 `-32603` 及狀態訊息。 `final_result` 會引發該錯誤。 |
| `test_cancel_is_intent_and_task_stops_at_next_step` | 收到取消確認後，工作仍是 `working`。只有在下一個步驟後才會 `cancelled` 取消。 |
| `test_cancel_after_completion_keeps_completed_and_waiting_task_cancels_at_once` | 取消已完成的工作後，它仍會維持 `completed`。等待輸入的工作會立即取消。 |
| `test_different_principal_is_denied_the_handle` | 另一位呼叫者即使持有正確的工作 ID，使用三個工作方法時仍會收到「找不到工作」。擁有者的工作仍會完成。 |
| `test_unknown_and_expired_task_ids_are_invalid_params` | 未知及已過期的工作 ID 會傳回 `-32602`，而已過期的工作會被刪除。 |
| `test_committed_trace_proves_a_2026_07_28_tasks_run` | 已提交的追蹤記錄在每個請求中都傳送了 2026-07-28。系統會偵測到版本降級或缺少 `Mcp-Name` 的情況。 |
| `test_fresh_capture_matches_the_committed_trace` | 新的擷取記錄與已提交的追蹤記錄一致。 |
| `test_documented_client_resumes_in_new_processes` | `client.py` 會在真正的子程序中執行、印出先前展示的報告，並移除其狀態目錄。 |

## 疑難排解

| 症狀 | 原因及修正方法 |
| --- | --- |
| `-32021` 「客戶端未聲明必要的擴充功能」 | 請求沒有聲明 `io.modelcontextprotocol/tasks`。請將 `extensions=[TasksClientExtension()]` 傳入 `Client`。聲明是按每個請求設定，因此每個工作請求都必須包含它。 |
| `-32602` 「擷取工作失敗：找不到工作」 | ID 錯誤、工作屬於另一位呼叫者，或伺服器是以不同的 `--db` 檔案啟動。 |
| `-32602` 「擷取工作失敗：工作已過期」 | 工作已超過 15 分鐘的 TTL。請開始新工作。 |
| HTTP 400，並附帶 `-32020` | `Mcp-Name` 不相符 `params.taskId`。請從 `client.py`傳送工作請求模型；它會為你設定標頭。 |
| `UnexpectedClaimedResult` | 你在沒有 `session.call_tool` 的工作結果上呼叫了 `allow_claimed=True`。請使用 `Client.call_tool`，或傳入 `allow_claimed=True` 並自行處理控制代碼。 |
| `test_fresh_capture_matches_the_committed_trace` SDK 升級後失敗 | 追蹤記錄會記錄 SDK 的用戶端名稱和版本。使用以下指令重新產生 `python -W error wire_trace.py` 並檢視差異。 |

## 取代了甚麼

2025-11-25 的規格包含一個實驗性
[tasks 工具](https://modelcontextprotocol.io/specification/2025-11-25/basic/utilities/tasks)
，位於核心協定中。它使用 `task` 參數
`tasks/result` 方法，以及 `tasks/list`.
[SEP-2663](https://modelcontextprotocol.io/seps/2663-tasks-extension) 將
tasks 移至此擴充功能，並更改了設計：

- 伺服器會按每個請求決定是否傳回 task。用戶端只需
  聲明自己能夠處理 task。
- `tasks/get` 會直接內嵌傳回最終結果，因此不需要 `tasks/result`.
- 沒有 `tasks/list`，因此一個呼叫者無法查閱另一個呼叫者的
  tasks。
- 進行中的輸入使用 `inputRequests` 和 `tasks/update`相同的資料形狀
  作為多輪往返請求。

此擴充功能與實驗版本不具線路相容性。不要
將較舊的 `tasks/result` 或 `tasks/list` 範例複製到目前的
實作中。此實驗室的伺服器對兩種方法都會回覆 `-32601` Method
not found。

此實驗室是以下內容中 Tasks 段落的實作延伸：
[進階協定功能](../mcp-protocol-features/README.md#logging-and-extensions),
該內容刻意不宣傳 Tasks。其他 Beta 擴充功能請參閱
[Beta 擴充功能](../mcp-beta-extensions/README.md).

## 限制

以下部分未有測試。請視為 <strong>未經驗證</strong>.

- 其他語言。本文件只記錄了 Python 解決方案。
- 真正的 OAuth、TLS 和網絡監聽器。HTTP 測試使用記憶體內的
  ASGI 傳輸和固定的示範 token。
- `notifications/tasks` 透過 `subscriptions/listen`。伺服器 <strong>可以</strong> 以此方式推送
  task 狀態，但此實驗室只會輪詢。
- 伺服器端限制輪詢速度高於
  `pollIntervalMs`.
- 按以下項目路由 `Mcp-Name` 跨多個伺服器執行個體。
- 對於 `-32601` 的回應 `tasks/result` 和 `tasks/list` 已透過手動請求檢查
  ，而非透過測試檢查。

## 來源出處

- [Tasks 擴充功能概覽](https://modelcontextprotocol.io/extensions/tasks/overview)
  以及 [擴充功能概覽](https://modelcontextprotocol.io/extensions/overview),
  ，當中說明了 Beta 階段。各階段由以下文件定義：
  [SEP-3392](https://modelcontextprotocol.io/seps/3392-extension-lifecycle).
- Tasks 規格和結構描述，固定於 `modelcontextprotocol/ext-tasks`
  提交版本 `cc9aaac1047a9440b07486e38f37060bbebeef4c`:
  [`specification/2026-07-28/tasks.md`](https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md)
  以及
  [`schema/2026-07-28/schema.ts`](https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/schema/2026-07-28/schema.ts).
- [SEP-2663：Tasks 擴充功能](https://modelcontextprotocol.io/seps/2663-tasks-extension)
  以及 [SEP-2133：擴充功能](https://modelcontextprotocol.io/seps/2133-extensions).
- Core 2026-07-28 頁面：
  [擴充功能協商](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#extension-negotiation),
  [錯誤代碼](https://modelcontextprotocol.io/specification/2026-07-28/basic/index),
  以及 [Streamable HTTP 伺服器驗證](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#server-validation).
- `mcp==2.3.0` (已安裝的 wheel): `mcp/server/extension.py` (`MethodBinding`,
  `Extension`, `intercept_tool_call`), `mcp/client/extension.py`
  (`ResultClaim`, `ClientExtension`), `mcp/server/mcpserver/server.py`
  (`require_client_extension`), `mcp/shared/inbound.py` (`Mcp-Name` 處理),
  `mcp/server/request_state.py` (`authenticated_principal`)，以及
  `mcp_types/_types.py` (僅限 2025-11-25 的 task 類型).

返回至 [模組學習路徑](../README.md#lessons-and-sample-projects).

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
本文件由 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻譯而成。雖然我們致力於確保準確性，但請注意，機器自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議進行專業人工翻譯。我們不對因使用本翻譯而產生的任何誤解或誤釋承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->