# C 中的 Tasks# (.NET)

本課程以 [MCP 規格 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

此版本使用官方的
[`ModelContextProtocol.Extensions.Tasks`](https://www.nuget.org/packages/ModelContextProtocol.Extensions.Tasks/2.4.1)
套件，而非手動撰寫擴充功能。請先閱讀
[課程概覽](../../README.md) 。 [Python 解決方案](../python/README.md)
是完整的實作練習。這裡的範例較精簡，展示如何選擇啟用、處理工作
控制代碼、輪詢、取消，以及如何將每項工作繫結至建立它的呼叫端。
建立它。

## 先決條件

| 工具或套件 | 版本 |
| --- | --- |
| .NET SDK | 10.0.404 (目標 `net10.0`) |
| `ModelContextProtocol` | 2.4.1 |
| `ModelContextProtocol.Extensions.Tasks` | 2.4.1 |
| `Microsoft.Extensions.Hosting` | 10.0.15 |

Tasks 是一項擴充功能，因此以獨立套件發行。核心
`ModelContextProtocol` 套件不包含此功能。

## 檔案

| 檔案 | 用途 |
| --- | --- |
| `TasksReport.csproj` | 專案及其套件版本固定設定。 |
| `ReportTools.cs` | 執行緩慢的 `generate_report` 工具。它不了解 Tasks。 |
| `OwnedTaskStore.cs` | 一個 `IMcpTaskStore` 包裝函式，會將每項工作繫結至建立它的呼叫端。 |
| `Program.cs` | stdio 伺服器。 `AddReportServer` 註冊工具並呼叫 `WithTasks(store)`. |
| `SelfTest.cs` | 使用真實 SDK 執行的五項驗收檢查，透過 `--self-test`. |

## 執行自我測試

在此目錄中：

```powershell
dotnet run -- --self-test
```

只有在 `0` 每項檢查都通過時才會是此退出碼。預期輸出如下。工作 ID
每次執行都會不同。

```text
PASS opt-in required: server advertises the extension, but a request without it gets resultType 'complete' inline and no task
PASS task handle and polling: resultType 'task' handle 122b7836…; tasks/get saw Working -> Completed; result matches the inline report
PASS cancel intent: tasks/cancel acknowledged, status reached cancelled, the tool saw its token fire; a completed task stays completed
PASS different caller denied: Bob's tasks/get and tasks/cancel got -32602 'Request failed (remote): Unknown task: '9760939e3786400d922175c6712c0bce'', same as a missing ID; Alice's task still completed
PASS stdio server: a separate server process created, polled and completed a task; an unknown ID gave -32602
PASS Tasks self-test: 5 checks, protocol 2026-07-28, ModelContextProtocol.Extensions.Tasks 2.4.1.
```

前四項檢查會透過記憶體內串流連接兩個呼叫端 Alice 和 Bob。
每個呼叫端都有自己的伺服器執行個體，但兩者共用同一個工作
存放區，就像同一部署中的兩位已登入使用者。最後一項檢查會以子程序
將此程式啟動為 stdio 伺服器。

每個用戶端都會將版本 `McpClientOptions.ProtocolVersion` 固定為 `2026-07-28`，因此只支援較舊版本的
伺服器會導致執行失敗。它不會退回
使用較舊版本。

## 執行伺服器

若沒有 `--self-test`，此程式就是 stdio MCP 伺服器。將 MCP 主機指向它：
即可：

```powershell
dotnet run --project 05-AdvancedTopics/mcp-tasks/solution/csharp
```

記錄會寫入 stderr，因為 stdout 用來傳送 JSON-RPC 訊息。

## 運作方式

伺服器只需啟用一次：

```csharp
services.AddMcpServer()
    .WithTools<ReportTools>()
    .WithTasks(store);
```

`WithTasks` 宣告 `io.modelcontextprotocol/tasks` 擴充功能，並
提供 `tasks/get`, `tasks/update`，以及 `tasks/cancel`。預設情況下，每個工具
都可以作為工作執行。只有在要求中選擇啟用時，呼叫才會變成工作：

- `CallToolAsync` 未選擇啟用，因此結果會直接隨
  `resultType: "complete"`.
- `CallToolAsTaskAsync` 在要求中加入擴充功能。伺服器會傳回
  一個 `CreateTaskResult` ，其中包含 `resultType: "task"`、工作 ID 和輪詢
  間隔，接著在背景中執行工具。
- `GetTaskAsync(taskId)` 會傳回 `working` 直到工作進入
  `completed`, `failed`，或 `cancelled`為止。請在呼叫之間 `PollIntervalMs` 稍候。
- `CancelTaskAsync(taskId)` 只表示你希望停止此工作。請持續
  輪詢以查看最終狀態。已完成的工作會保留其
  狀態。

## 將工作繫結至呼叫端

`InMemoryMcpTaskStore` 不會追蹤工作是由誰建立的。若單獨使用，任何
取得工作 ID 的用戶端都能讀取或取消該工作。 `OwnedTaskStore`
會為每個呼叫端包裝一次共用存放區：

- `CreateTaskAsync` 將呼叫端記錄為擁有者。
- `GetTaskAsync` 會對其他呼叫端的工作傳回 `null` 。接著 SDK 會
  以 `-32602 Unknown task`回應；這與 ID 不存在時的錯誤相同，因此
  無人能探查其他呼叫端的工作 ID。
- `SetCancelledAsync` 和 `ResolveInputRequestsAsync` 會對其他呼叫端的工作擲回相同的錯誤
  。

取消拒絕時必須 <strong>擲回錯誤</strong>. 在 SDK 2.4.1 中， `tasks/cancel` 處理常式
會忽略 `bool` 所 `SetCancelledAsync` 傳回的結果。接著，如果工作是在同一個伺服器執行個體上執行，就會取消該工作，並且一律
確認取消要求。若存放區忽略呼叫端，
檢查就會失敗；若它傳回 `different caller denied` 而非擲回錯誤，檢查也會失敗。
而不是擲回錯誤。 `false` 而非擲回錯誤。

## 限制

- **記憶體內存放區.** Tasks 不會在重新啟動後保留。
  [Python 解決方案](../python/README.md) 展示一個持久化的 SQLite 存放區，可
  從新程序繼續執行工作。
- **呼叫端身分是固定字串.** stdio 只有一位本機使用者，因此
  伺服器使用 `local:stdio`。透過 HTTP 時，請從
  已驗證的主體推導呼叫端。此 HTTP 繫結 **UNVERIFIED**: 此範例
  既未實作，也未測試此功能。
- **請一併升級兩個套件.** `ModelContextProtocol.Extensions.Tasks`
  2.4.1 恰好相依於 `ModelContextProtocol` 2.4.1 (`[2.4.1]`)，因此請將
  兩者固定為相同版本。升級前請閱讀
  [版本資訊](https://github.com/modelcontextprotocol/csharp-sdk/releases/tag/v2.4.1)
  。
- **先升級用戶端.** 從 2.4.1 開始，Tasks 結果一律會包含
  `ttlMs`，而無限期的有效期限會以 `"ttlMs": null`傳送。Tasks 用戶端
  在 2.4.0 中無法讀取此內容 `null`
  ([#2067](https://github.com/modelcontextprotocol/csharp-sdk/pull/2067)).
  此伺服器將 `DefaultTimeToLive` 設為 15 分鐘，因此會傳送數值。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
此文件已使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們努力追求準確性，但請注意自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應視為權威來源。對於關鍵資訊，建議採用專業人工翻譯。我們不對因使用此翻譯所產生的任何誤解或誤譯承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->