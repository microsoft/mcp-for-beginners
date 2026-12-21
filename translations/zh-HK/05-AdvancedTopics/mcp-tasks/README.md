# Tasks 擴充功能：回傳工作，而非 Promise

本課程以 [MCP 規格 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

有些工具呼叫所需時間，比客戶端應等待的時間更長。使用 Tasks
擴充功能時，伺服器可以回覆一個 `tools/call` 工作控制代碼，而非
結果。客戶端會儲存該控制代碼、中斷連線，稍後再查詢。
即使客戶端重新啟動後，仍然可以查詢。

可以把工作想像成寄存衣物的票。你交出外套，拿到一張
票，而不用在櫃檯前等候。你可以先離開，之後只帶着
票回來，查詢外套是否準備好。不過，票並不能證明
外套屬於你，因此職員仍會核實你的身份。

> [!IMPORTANT]
> Tasks 是正式的 MCP <strong>擴充功能</strong>, 並非核心協定的一部分。
> [擴充功能概覽](https://modelcontextprotocol.io/extensions/overview)
> 將它列為 **Beta**, ，正邁向核心協定 (於 2026-12-04 查閱；該頁面
> 沒有提供進入該階段的日期)。客戶端和伺服器只有在
> 協商啟用後才會使用。Python SDK 2.3.0 沒有內置的 Tasks 實作。
> 它只有較舊的 2025-11-25 實驗性工作類型。本實驗
> 會使用 SDK 的擴充功能
> 掛鈎 `Extension` 及 `MethodBinding` 在伺服器端的掛鈎，以及 `ClientExtension`
> 及 `ResultClaim` 在客戶端的掛鈎，自行實作擴充功能的線路合約。

## 學習目標

- 按每個請求選擇是否啟用 `io.modelcontextprotocol/tasks` ，並示範
  伺服器絕不會對未選擇啟用的客戶端使用 Tasks。
- 處理同一工具的兩種結果形式：即時 `CallToolResult` 結果
  及 `CreateTaskResult` 工作 `resultType: "task"`.
- 儲存工作控制代碼，重新啟動客戶端和伺服器，並輪詢同一個
  控制代碼，直至工作完成，並使用 `tasks/get`.
- 遵從伺服器建議的 `pollIntervalMs`間隔；如果伺服器沒有建議間隔，則使用帶隨機抖動的退避
  策略。
- 使用 `tasks/update`.
- 回覆工作進行期間提出的輸入請求。讀取終止結果和錯誤，並將 `tasks/cancel` 視為請求
  而非保證。
- 拒絕向其他呼叫者提供工作控制代碼。
- 將 SEP-2133 的一般擴充功能協商規則套用至任何
  擴充功能，而不只是 Tasks。

## 先決條件

請先完成 [無狀態請求](../../03-GettingStarted/17-stateless-core/README.md),
[多次往返請求](../../03-GettingStarted/18-multi-round-trip/README.md),
及 [進階協定功能](../mcp-protocol-features/README.md)。
多次往返課程會解釋 `inputRequests` 及 `inputResponses`，而
Tasks 會重用這些功能。

| 語言 | 執行環境 | 指定版本的 SDK | 指示 |
| --- | --- | --- | --- |
| Python | Python 3.13.17 | `mcp==2.3.0` | [Python 解決方案](solution/python/README.md) |

毋須雲端資源或模型憑證。示範使用
stdio 傳輸。測試亦會在記憶體中透過 Streamable HTTP 執行伺服器，並使用兩個示範呼叫者。預留約 60 至 75 分鐘。
預留約 60 至 75 分鐘。

## 了解何時使用工作

多項 MCP 功能都處理「這需要一段時間」的情況，但它們回答的是不同
問題。

| 機制 | 所回答的問題 | 持續時間 |
| --- | --- | --- |
| 進度通知 | 「這個請求進行得如何？」 | 只會在請求的回應串流保持開啟時生效。請參閱 [進階協定功能](../mcp-protocol-features/README.md#progress-and-cancellation). |
| 訂閱 | 「目錄有變更時通知我。」 | 只會在 `subscriptions/listen` 串流保持開啟時生效。請參閱 [訂閱](../../03-GettingStarted/19-subscriptions/README.md). |
| Tasks | 「我稍後再查詢。」 | 伺服器會保留工作的狀態，因此即使中斷連線仍會保留，直至 TTL 到期。 |
| 冪等性金鑰或操作金鑰 | 「你已經執行過了嗎？」 | 只要應用程式有儲存它，就會一直保留。這是應用程式的設計選擇，不是 MCP 功能。 |

冪等性金鑰可防止重試呼叫重複執行副作用。工具以文字形式回傳的工作
ID，只是一般結果中的內容。無論是哪種情況，通用 MCP 客戶端都不能輪詢結果，伺服器也不會
回傳
。使用 Tasks 時，協定本身會定義 `resultType: "task"`控制代碼、輪詢方法、輸入交換和終止狀態，因此
任何支援此擴充功能的客戶端都可以跟進工作。
任何支援此擴充功能的客戶端都可以跟進工作。

## 協商擴充功能

無論使用哪個擴充功能，都須遵守相同規則。
[版本管理頁面](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#extension-negotiation)
指出：

- 擴充功能識別碼 <strong>必須</strong> 遵循 `_meta` 金鑰命名規則，並使用
  強制前綴。單獨使用的識別碼 `tasks` 並不有效。
- 如果一方支援某擴充功能，而另一方不支援，支援該擴充功能的一方
  必須 <strong>要麼</strong> 回退至核心協定行為，要麼以適當錯誤
  拒絕請求。
- 擴充功能 <strong>應</strong> 記錄預期的回退行為。

[SEP-2133](https://modelcontextprotocol.io/seps/2133-extensions) 補充指出，
廠商前綴 <strong>應</strong> 採用反向網域名稱，例如
`io.modelcontextprotocol` 或 `com.example`。正式擴充功能使用
`io.modelcontextprotocol` 前綴。

在 2026-07-28 中沒有交握程序，因此每個請求都會進行協商。
客戶端會在請求的 `_meta`:

```json
"_meta": {
  "io.modelcontextprotocol/protocolVersion": "2026-07-28",
  "io.modelcontextprotocol/clientCapabilities": {
    "extensions": { "io.modelcontextprotocol/tasks": {} }
  }
}
```

中宣告擴充功能。伺服器則會在 `capabilities.extensions` 的
結果中以相同識別碼作出宣告。其值 `server/discover` 代表「支援，不含設定」。 `{}` 代表「支援，不含設定」。

本實驗的回退行為記錄如下：

| 客戶端沒有宣告 Tasks，並呼叫…… | 伺服器…… | 原因 |
| --- | --- | --- |
| `generate_report` | 同步執行報告，並回傳一般的完整結果。 | 回退至核心行為可行，因此伺服器能平穩降級。 |
| `generate_report` 使用 `require_approval: true` | 回傳錯誤 `-32021` ，並附上 `data.requiredCapabilities.extensions`. | 中途核准需要工作，因此伺服器必須拒絕請求。 |
| `tasks/get`, `tasks/update`，或 `tasks/cancel` | 回傳錯誤 `-32021`. | Tasks 規格要求對未宣告此擴充功能的客戶端這樣處理。 |

SDK 亦會強制執行前綴規則。定義一個 `Extension` 子類別，並使用
沒有前綴的識別碼，會在 Python 讀取 `TypeError` 類別時立即引發
錯誤。

## 工作如何運作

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

工作必定處於五種狀態之一。

| 狀態 | 終止狀態 | 內容 `tasks/get` 包括 |
| --- | --- | --- |
| `working` | 否 | `pollIntervalMs` （如果伺服器有提供建議值） |
| `input_required` | 否 | `inputRequests`，並保存所有未完成的請求 |
| `completed` | 是 | `result`，原始請求的結果，即使結果有 `isError: true` |
| `failed` | 是 | `error`，令工作結束的 JSON-RPC 錯誤 |
| `cancelled` | 是 | 沒有額外內容 |

## 執行實驗

設定好 [Python 解決方案](solution/python/README.md)後，從
`solution/python`:

```powershell
python -W error client.py
```

客戶端會透過 stdio 啟動三個獨立的伺服器程序。三者都會使用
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

| 輸出 | 內容 |
| --- | --- |
| `protocolVersion` | 客戶端和伺服器使用了 2026-07-28。 |
| `withoutExtension` | 未選擇啟用時，同一個工具會回傳一般結果，並未建立工作。 |
| `approvalWithoutExtension` | 未能在沒有工作的情況下完成的呼叫，會以 `-32021`. |
| `handle` | 回應被拒絕。選擇啟用後，伺服器回傳工作控制代碼。客戶端儲存控制代碼並中斷連線。 |
| `input requested` | 新的客戶端與新的伺服器程序通訊，輪詢已儲存的控制代碼，並發現工作需要核准。 |
| `resumed` | 核准後，工作以相同的報告文字完成。 |

### 閱讀線路追蹤

Streamable HTTP 執行記錄儲存於
[`fixtures/wire-trace-2026-07-28.json`](../../../../05-AdvancedTopics/mcp-tasks/solution/python/fixtures/wire-trace-2026-07-28.json).
其中顯示八次交換： `server/discover`、一個 `tools/call` 回傳
工作，四次 `tasks/get` 輪詢、一次 `tasks/update`，以及最後的 `tasks/get`.
每個請求都帶有 `io.modelcontextprotocol/protocolVersion: 2026-07-28`
，位於 `_meta`中。工作 ID 已替換為 `<taskId>`。以下是查到工作正在等待輸入時的輪詢：
工作正在等待輸入：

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

這段摘錄省略了部分欄位，例如 `createdAt`, `ttlMs`、
elicitation 的 `requestedSchema`，以及伺服器的 `_meta`。留意
`tasks/get` 結果使用 `resultType: "complete"`。只有 `CreateTaskResult`
中的 `tools/call` 會使用 `"task"`.

若要檢查已提交的追蹤記錄，請執行 `python -W error wire_trace.py --check`
，位置為 `solution/python`.

## 了解規則

這些規則來自
[Tasks 規格](https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md)
，除非表格另有說明。關鍵詞與規格完全一致。

| 規則 | 關鍵詞 | 在本實驗中的位置 | 來源 |
| --- | --- | --- | --- |
| 伺服器會向 `CreateTaskResult` 在該請求中沒有包含此擴充功能的客戶端回傳 | <strong>絕不能</strong> | `intercept_tool_call` 會先檢查請求中宣告的擴充功能。 | [能力協商][spec-negotiation] |
| 伺服器會按每個請求自行決定是否回傳 `CreateTaskResult` ，由伺服器自行決定 | <strong>可以</strong> | `word_count` 一律即時作出回應。 `generate_report` 會回傳工作。 | [能力協商][spec-negotiation] |
| 宣告了擴充功能的客戶端已準備好處理 `CallToolResult` 或 `CreateTaskResult` | <strong>必須</strong> | `TasksClientExtension` 會宣告 `resultType: "task"`. | [能力協商][spec-negotiation] |
| 若伺服器無法在不使用工作的情況下服務未宣告擴充功能的客戶端，便會回傳 `-32021` 並指出該擴充功能 | <strong>必須</strong> | `require_approval` 未選擇啟用時 | [能力協商][spec-negotiation] |
| `resultType` 會出現在 `"task"` 中 `CreateTaskResult` ，而不會出現在任何其他結果中 | <strong>必須</strong>, <strong>絕不能</strong> | 控制代碼使用 `"task"`. `tasks/*` 結果使用 `"complete"`. | [多態結果][spec-polymorphic] |
| 伺服器只會在工作已可靠建立後才回傳 `CreateTaskResult` 工作 | <strong>絕不能</strong> | 回傳控制代碼前，SQLite 插入操作會先提交。 | [建立工作][spec-creation] |
| 客戶端會遵從 `pollIntervalMs`，它可能會在工作進行期間改變 | <strong>應</strong>, <strong>可以</strong> | `TaskClient.wait` 會使用最新的間隔：工作進行中為 250 ms，等待輸入時為 1000 ms。 | [輪詢工作][spec-polling] |
| 客戶端會保存工作 ID，讓輪詢可在重新啟動後繼續 | <strong>應</strong> | `save_handle` 並 `load_handle` | [輪詢工作][spec-polling] |
| 對於 `input_required`, `inputRequests` 會包含所有未完成的請求 | <strong>必須</strong> | `tasks/get` 會回傳 `approval-1` ，直至得到回覆。 | [輪詢工作][spec-polling] |
| 客戶端會將每個 `inputRequests` 項目視為等同的獨立請求 | <strong>必須</strong> | 預設的回答政策 `decline_all`會拒絕任何未經人員審閱的內容。 | [工作更新請求][spec-update] |
| 每個 `inputRequests` 金鑰在整個工作生命週期內都是唯一的 | <strong>必須</strong> | `approval-1` 只會發出一次。客戶端會對每個金鑰作答一次。 | [工作更新請求][spec-update] |
| 伺服器會確認收到 `tasks/update` 並傳回空結果，亦會忽略並非待處理的鍵 | <strong>必須</strong>, <strong>應該</strong> | 未知及重複的鍵會獲確認，但不會產生任何作用。 | [任務更新要求][spec-update] |
| 取消操作使用 `tasks/cancel`而非 `notifications/cancelled` | <strong>不得</strong> | `TaskClient.cancel` | [任務取消][spec-cancel] |
| 取消獲確認後，狀態可以維持 `working` ，並可以結束於非 `cancelled` | <strong>可以</strong> | 正在執行的任務會在下一個步驟停止。已完成的任務則維持 `completed`. | [任務取消][spec-cancel] |
| `failed` 絕不會用於工具結果的 `isError: true`。失敗的任務包含 `error`，並應包含 `statusMessage` | <strong>不得</strong>, <strong>必須</strong>, <strong>應該</strong> | 遭拒的核准會是 `completed` ，並帶有 `isError`。呈現器故障會是 `failed` ，並帶有 `-32603`. | [任務執行錯誤][spec-exec-errors] |
| 使用 Streamable HTTP 時，用戶端會將 `Mcp-Name` 設為 `params.taskId` 以供 `tasks/get`, `tasks/update`，並且 `tasks/cancel` | <strong>必須</strong> | 要求模型會設定 `name_param = "taskId"`，因此 SDK 會填入標頭。 | [路由標頭][spec-routing] |
| 無效或未知的 `taskId` 會傳回 `-32602` | <strong>必須</strong> 用於 `tasks/get`, <strong>應該</strong> 用於更新及取消 | 三種方法都會傳回 `-32602` 「Failed to retrieve task: Task not found」。 | [通訊協定錯誤][spec-protocol-errors] |
| 未宣告擴充功能的用戶端若傳送 `tasks/get`, `tasks/update`或 `tasks/cancel` 會收到 `-32021` | <strong>必須</strong> | `_load` 呼叫 SDK 的 `require_client_extension`. | [通訊協定錯誤][spec-protocol-errors] |
| 任務 ID 的熵足夠高，第三方無法猜中 | <strong>必須</strong> | `secrets.token_urlsafe(32)` | [安全注意事項][spec-security] |
| 伺服器會驗證每項任務要求並檢查其授權 | <strong>必須</strong> | 每項任務都會連同其擁有者一併儲存，而且只會載入該擁有者的任務。 | [安全注意事項][spec-security] |
| TTL 過後，伺服器可以將任務標記為 `failed` 並將其刪除 | <strong>可以</strong> | 實驗會刪除已過期的任務，並傳回 `-32602` 「Task has expired」。 | [任務輪詢][spec-polling] |
| 使用 HTTP 時，伺服器會拒絕與本文不符的 `Mcp-Name` 標頭，並以 HTTP 400 回應，且 `-32020` | <strong>必須</strong> (核心) | `check_routing_header` | [Streamable HTTP 伺服器驗證](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#server-validation) |

### 本實驗中的實踐

這些選擇並非規格要求，而是一些工程實踐，旨在
令實驗更安全或更易於跟進。

- **對其他呼叫者的任務使用相同錯誤.** 規格要求每項任務要求都要進行
  授權檢查，但沒有指定對錯誤呼叫者應回報甚麼錯誤。實驗對
  錯誤呼叫者傳回與 `-32602` 任務不存在時相同的
  「Task not found」錯誤，讓呼叫者無法得知其他人的任務是否
  存在。
- **加入隨機抖動的退避.** 伺服器建議輪詢間隔時，用戶端會
  等待該段時間，再加上最多 10% 的隨機抖動，藉此分散大量
  用戶端的請求。若沒有建議間隔，則會逐步延長等待時間，由 1 秒增至最多 30
  秒。
- **`Mcp-Name` 的驗證 `tasks/*`.** 核心標頭表只列出
  `Mcp-Name` 只適用於 `tools/call`, `resources/read`及 `prompts/get`，而
  SDK 只會檢查這些方法。由於 Tasks 規格要求用戶端傳送
  以便路由， `Mcp-Name` 實驗也會將核心伺服器驗證
  規則套用至 `tasks/*` ，確保路由器與伺服器對要求所指的
  任務不會有不同理解。
- **延遲執行的工作者.** 模擬報告會根據時鐘，在每次
  載入任務時推進一個步驟。這樣可令測試結果具確定性。
  實際伺服器會在背景或佇列中執行工作。
- **SQLite 儲存.** SQLite 足以證明任務在伺服器
  重新啟動後仍會保留。若部署有多個伺服器執行個體，便需要共用儲存空間，
  或透過 `Mcp-Name` 將要求路由至儲存該任務的執行個體。
- **stdio 上的本機主體.** stdio 沒有驗證，因此每項
  stdio 任務都屬於本機使用者。透過 HTTP 傳送的任務則屬於已驗證的
  呼叫者。
- **固定示範權杖.** HTTP 測試會接受 `alice-token` 及
  `bob-token`。實際伺服器會驗證由授權伺服器
  發出的權杖。

> [!WARNING]
> 任務 ID 並不能證明呼叫者有權查看該任務。規格
> 容許伺服器將任務 ID 視為存取其儲存狀態的持有人權杖，但
> 仍要求每項任務要求都要進行驗證及授權檢查。請將每項任務與建立它的呼叫者綁定。
> 將每項任務與建立它的呼叫者綁定。

## 了解伺服器

[`server.py`](../../../../05-AdvancedTopics/mcp-tasks/solution/python/server.py) 定義一個擴充功能類別。
`intercept_tool_call` 會在 SDK 正常處理工具之前執行，因此可以
選擇結果的形式：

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

`methods()` 會註冊 `tasks/get`, `tasks/update`，並將 `tasks/cancel` 註冊為
`MethodBinding` 物件，而 SDK 只會在通訊協定版本
2026-07-28 下提供這些物件。每個任務方法都會按相同次序載入任務：

1. 檢查 `Mcp-Name` 是否符合 `params.taskId` （HTTP）。
2. 檢查此要求是否已宣告該擴充功能。
3. 只為任務擁有者載入任務。
4. 若任務的 TTL 已過期，便刪除任務並傳回錯誤。
5. 將模擬工作推進至目前時間。

`tasks/cancel` 只會記錄取消意圖。正在執行的任務會在下一個
步驟邊界停止。等待輸入的任務沒有正在進行的工作，因此會
立即取消。已結束的任務則會保留其終止狀態。

本實驗並未實作 `tasks/result` 或 `tasks/list`。這些屬於
較舊的實驗性任務 API，並不存在於此擴充功能中。

## 了解用戶端

[`client.py`](../../../../05-AdvancedTopics/mcp-tasks/solution/python/client.py) 提供兩種使用任務的方法。

- **透明模式.** `TasksClientExtension` 會宣告擴充功能，並將
  結果標記為 `resultType: "task"`. `Client.call_tool` ，然後替你輪詢任務
  並傳回最終的 `CallToolResult`，因此你的程式碼看起來與
  從未使用任務的呼叫相同。
- **明確模式.** `session.call_tool(..., allow_claimed=True)` 會傳回原始的
  控制代碼。將它儲存起來，稍後再傳給 `TaskClient.wait`；該方法會輪詢、逐一回覆
  每個輸入要求，並傳回終止狀態。

```python
handle = await first.session.call_tool("generate_report", arguments, allow_claimed=True)
save_handle(handle_file, handle)
# ...later, in a new process...
saved = load_handle(handle_file)
state = await TaskClient(second.session, answer=approve_and_show).wait(saved)
```

`final_result` 會將終止狀態的任務轉換為 `tools/call` 原本會
傳回的結果。若遇到 `MCPError` ，便會為 `failed` 及 `TaskCancelledError` 擲出錯誤。
`cancelled`.

> [!NOTE]
> 示範會自動核准輸入要求，讓流程可以在無須
> 你介入的情況下執行。實際使用時，應像處理直接的
> 呼叫一樣，向使用者 `elicitation/create` 顯示引導要求。任務並非更高信任級別的通道。

## 驗證行為

在 [`solution/python`](solution/python/README.md)執行 21 項測試，
`test_tasks.py`:

```powershell
python -W error -m unittest -v test_tasks
```

大部分測試也會檢查負面案例；如果行為出錯，測試便會因正確原因而失敗。
。

| 測試 | 驗證內容 |
| --- | --- |
| `test_without_opt_in_same_call_returns_complete_result_and_creates_no_task` | 未選擇加入時，呼叫會傳回完整結果，而任務儲存區會維持空白。同一呼叫選擇加入後，便會建立一項任務。 |
| `test_tasks_methods_without_negotiation_are_rejected_with_32021` | `tasks/get`, `tasks/update`及 `tasks/cancel` 若由未宣告擴充功能的用戶端傳送，會傳回 `-32021` 並指出該擴充功能。被拒絕的取消要求不會產生作用。 |
| `test_call_that_needs_a_task_is_rejected_with_32021_without_opt_in` | 無法在沒有任務的情況下執行的呼叫會遭拒，而且不會建立任務。 |
| `test_server_advertises_tasks_and_identifiers_need_a_vendor_prefix` | `server/discover` 會在 2026-07-28 宣告該擴充功能。未加前綴的識別碼會遭拒。 |
| `test_opted_in_client_gets_immediate_result_for_fast_tool_and_task_for_long_tool` | 已選擇加入的用戶端會從 `word_count` 即時取得結果，並從 `generate_report`取得任務。無效引數會傳回工具錯誤，而非建立任務。 |
| `test_call_tool_resolves_a_task_transparently` | `Client.call_tool` 會傳回任務的最終結果。 |
| `test_task_survives_client_and_server_restart` | 使用同一個 SQLite 檔案的新伺服器及新用戶端，可以繼續執行已儲存的控制代碼，直至完成。已儲存的控制代碼不含擁有者資料。空白的儲存區會傳回「Task not found」。 |
| `test_poll_loop_honours_suggested_interval_and_sends_task_id_in_mcp_name` | 關閉抖動並使用假時鐘時，用戶端會準確等待建議的間隔 (等待輸入期間，先等 250 毫秒，再等 1000 毫秒)。每個 `tasks/*` 要求都會在 `Mcp-Name`. |
| `test_poll_delay_adds_bounded_jitter_and_backs_off_without_a_suggestion` | 中附帶其任務 ID。實踐：抖動只會增加等待時間，而且不會超過 10%。若沒有建議間隔，等待時間會倍增，最多達 30 秒。 |
| `test_tasks_request_with_wrong_mcp_name_is_rejected_with_32020` | 錯誤或缺少的 `Mcp-Name` 會傳回 HTTP 400 及 `-32020`。正確的標頭則會傳回任務。 |
| `test_tasks_update_supplies_requested_input_and_task_resumes` | `tasks/update` 會回覆 `approval-1`，任務便會繼續並完成。未知及重複的鍵會遭忽略。 |
| `test_declined_input_completes_with_tool_error_not_failed` | 遭拒的核准會以 `completed` 結束，並帶有 `isError: true`，而非 `failed`. |
| `test_completed_task_carries_the_tool_result` | 已完成的任務會包含工具結果。正在執行的任務尚未有結果。 |
| `test_failed_task_carries_the_json_rpc_error` | 失敗的任務會包含 `-32603` 及狀態訊息。 `final_result` 會擲出該錯誤。 |
| `test_cancel_is_intent_and_task_stops_at_next_step` | 取消獲確認後，任務仍然是 `working`。只有到 `cancelled` 下一個步驟時才會取消。 |
| `test_cancel_after_completion_keeps_completed_and_waiting_task_cancels_at_once` | 取消已完成的任務後，任務仍會維持 `completed`。等待輸入的任務會立即取消。 |
| `test_different_principal_is_denied_the_handle` | 其他呼叫者即使持有正確的任務 ID，使用三種任務方法都會收到「Task not found」。擁有者的任務仍會完成。 |
| `test_unknown_and_expired_task_ids_are_invalid_params` | 未知或已過期的任務 ID 會傳回 `-32602`，而已過期的任務會被刪除。 |
| `test_committed_trace_proves_a_2026_07_28_tasks_run` | 已提交的追蹤記錄顯示每項要求都傳送了 2026-07-28。系統會偵測版本降級或缺少 `Mcp-Name` 的情況。 |
| `test_fresh_capture_matches_the_committed_trace` | 新擷取的記錄與已提交的追蹤記錄相符。 |
| `test_documented_client_resumes_in_new_processes` | `client.py` 會在實際子程序中執行，列印前文所示的報告，並移除其狀態目錄。 |

## 疑難排解

| 症狀 | 原因及修正方法 |
| --- | --- |
| `-32021` 「Client did not declare required extension」 | 要求沒有宣告 `io.modelcontextprotocol/tasks`。請將 `extensions=[TasksClientExtension()]` 傳給 `Client`。宣告是逐項要求設定的，因此每項任務要求都必須包含它。 |
| `-32602` 「Failed to retrieve task: Task not found」 | ID 有誤、任務屬於其他呼叫者，或伺服器使用了不同的 `--db` 檔案啟動。 |
| `-32602` 「Failed to retrieve task: Task has expired」 | 任務的 15 分鐘 TTL 已過期。請建立新任務。 |
| HTTP 400，並顯示 `-32020` | `Mcp-Name` 與 `params.taskId`不符。請使用來自 `client.py`的任務要求模型，讓它替你設定標頭。 |
| `UnexpectedClaimedResult` | 你在任務結果上呼叫了 `session.call_tool` ，但沒有提供 `allow_claimed=True`。請使用 `Client.call_tool`，或傳入 `allow_claimed=True` 並自行處理控制代碼。 |
| `test_fresh_capture_matches_the_committed_trace` 在 SDK 升級後失敗 | 追蹤記錄會記錄 SDK 的用戶端名稱和版本。使用以下指令重新產生 `python -W error wire_trace.py` 並檢視差異。 |

## 取代了甚麼

2025-11-25 規格曾有一個實驗性的
[任務公用程式](https://modelcontextprotocol.io/specification/2025-11-25/basic/utilities/tasks)
位於核心協定中。它使用 `task` 請求上的參數、一個會阻塞的
`tasks/result` 方法，以及 `tasks/list`.
[SEP-2663](https://modelcontextprotocol.io/seps/2663-tasks-extension) 將
任務移至此擴充功能，並改變了設計：

- 伺服器會按每個請求決定是否傳回任務。用戶端只需
  聲明自己能夠處理任務。
- `tasks/get` 會直接內嵌傳回最終結果，因此不會有 `tasks/result`.
- 不會有 `tasks/list`，因此一個呼叫者無法探索另一個呼叫者的
  任務。
- 進行中的輸入使用 `inputRequests` 和 `tasks/update`，形狀相同
  於多次往返請求。

此擴充功能與實驗版本在通訊協定層面並不相容。不要
複製較舊的 `tasks/result` 或 `tasks/list` 範例到目前的
實作中。此實驗的伺服器會以 `-32601` 方法
找不到。

此實驗是對以下內容中 Tasks 段落的實作延伸：
[進階協定功能](../mcp-protocol-features/README.md#logging-and-extensions),
其中刻意沒有宣傳 Tasks。如需其他 Beta 擴充功能，請參閱
[Beta 擴充功能](../mcp-beta-extensions/README.md).

## 限制

以下部分未有測試。請將其視為 <strong>未經驗證</strong>.

- 其他語言。這裏只記錄了 Python 解決方案。
- 實際的 OAuth、TLS 和網絡接聽程式。HTTP 測試使用記憶體內的
  ASGI 傳輸及固定的示範權杖。
- `notifications/tasks` 透過 `subscriptions/listen`。伺服器 **MAY** 推送
  任務狀態，但此實驗只會輪詢。
- 伺服器端限制輪詢速度快於
  `pollIntervalMs`.
- 按 `Mcp-Name` 在多個伺服器執行個體之間。
- 對 `-32601` 的回應 `tasks/result` 及 `tasks/list` 已經過檢查
  透過手動請求，而非測試。

## 來源出處

- [Tasks 擴充功能概覽](https://modelcontextprotocol.io/extensions/tasks/overview)
  及 [擴充功能概覽](https://modelcontextprotocol.io/extensions/overview),
  當中說明 Beta 階段。各階段由
  [SEP-3392](https://modelcontextprotocol.io/seps/3392-extension-lifecycle).
- Tasks 規格和結構描述，固定至 `modelcontextprotocol/ext-tasks`
  提交 `cc9aaac1047a9440b07486e38f37060bbebeef4c`:
  [`specification/2026-07-28/tasks.md`](https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md)
  及
  [`schema/2026-07-28/schema.ts`](https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/schema/2026-07-28/schema.ts).
- [SEP-2663：Tasks 擴充功能](https://modelcontextprotocol.io/seps/2663-tasks-extension)
  及 [SEP-2133：擴充功能](https://modelcontextprotocol.io/seps/2133-extensions).
- 核心 2026-07-28 頁面：
  [擴充功能協商](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#extension-negotiation),
  [錯誤代碼](https://modelcontextprotocol.io/specification/2026-07-28/basic/index),
  及 [Streamable HTTP 伺服器驗證](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#server-validation).
- `mcp==2.3.0` (已安裝的 wheel): `mcp/server/extension.py` (`MethodBinding`,
  `Extension`, `intercept_tool_call`), `mcp/client/extension.py`
  (`ResultClaim`, `ClientExtension`), `mcp/server/mcpserver/server.py`
  (`require_client_extension`), `mcp/shared/inbound.py` (`Mcp-Name` 處理),
  `mcp/server/request_state.py` (`authenticated_principal`)，以及
  `mcp_types/_types.py` (只適用於 2025-11-25 的任務類型).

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