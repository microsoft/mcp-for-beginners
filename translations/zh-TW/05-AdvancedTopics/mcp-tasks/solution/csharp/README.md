# C# 中的 Tasks# (.NET)

本課程以 [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

這個變體使用官方的
[`ModelContextProtocol.Extensions.Tasks`](https://www.nuget.org/packages/ModelContextProtocol.Extensions.Tasks/2.4.1)
套件，而不是手動撰寫擴充功能。請先閱讀
[課程概覽](../../README.md) 。 [Python 解決方案](../python/README.md)
是完整實作。本例較精簡，展示如何選擇啟用、工作
控制代碼、輪詢、取消，以及如何將每項工作繫結至建立它的呼叫端
建立了它。

## 必要條件

| 工具或套件 | 版本 |
| --- | --- |
| .NET SDK | 10.0.404 (目標 `net10.0`) |
| `ModelContextProtocol` | 2.4.1 |
| `ModelContextProtocol.Extensions.Tasks` | 2.4.1 |
| `Microsoft.Extensions.Hosting` | 10.0.15 |

Tasks 是擴充功能，因此會以獨立套件提供。核心
`ModelContextProtocol` 套件不包含它。

## 檔案

| 檔案 | 用途 |
| --- | --- |
| `TasksReport.csproj` | 專案及其套件版本固定設定。 |
| `ReportTools.cs` | 執行緩慢的 `generate_report` 工具。它不知道 Tasks 的存在。 |
| `OwnedTaskStore.cs` | 一個 `IMcpTaskStore` 包裝函式，可將每項工作繫結至建立它的呼叫端。 |
| `Program.cs` | stdio 伺服器。 `AddReportServer` 會註冊工具並呼叫 `WithTasks(store)`. |
| `SelfTest.cs` | 使用實際 SDK 執行的五項驗收檢查，透過 `--self-test`. |

## 執行自我測試

在此目錄中：

```powershell
dotnet run -- --self-test
```

只有在 `0` 所有檢查都通過時，才會傳回該結束代碼。預期輸出如下。工作 ID
每次執行都不同。

```text
PASS opt-in required: server advertises the extension, but a request without it gets resultType 'complete' inline and no task
PASS task handle and polling: resultType 'task' handle 122b7836…; tasks/get saw Working -> Completed; result matches the inline report
PASS cancel intent: tasks/cancel acknowledged, status reached cancelled, the tool saw its token fire; a completed task stays completed
PASS different caller denied: Bob's tasks/get and tasks/cancel got -32602 'Request failed (remote): Unknown task: '9760939e3786400d922175c6712c0bce'', same as a missing ID; Alice's task still completed
PASS stdio server: a separate server process created, polled and completed a task; an unknown ID gave -32602
PASS Tasks self-test: 5 checks, protocol 2026-07-28, ModelContextProtocol.Extensions.Tasks 2.4.1.
```

前四項檢查會透過記憶體內串流連接兩個呼叫端 Alice 和 Bob。
每個呼叫端都有自己的伺服器執行個體，但兩者共用一個工作
儲存區，就像同一部署中的兩位已登入使用者。最後一項檢查會以子處理序
啟動此程式作為 stdio 伺服器。

每個用戶端都會將 `McpClientOptions.ProtocolVersion` 固定為 `2026-07-28`，因此只支援較舊修訂版本的
伺服器會導致執行失敗。它不會退回使用較舊的版本。
它不會退回使用較舊的版本。

## 執行伺服器

如果沒有 `--self-test`，這個程式就是 stdio MCP 伺服器。將 MCP 主機指向
它：

```powershell
dotnet run --project 05-AdvancedTopics/mcp-tasks/solution/csharp
```

記錄會寫入 stderr，因為 stdout 承載 JSON-RPC 訊息。

## 運作方式

伺服器只需選擇啟用一次：

```csharp
services.AddMcpServer()
    .WithTools<ReportTools>()
    .WithTasks(store);
```

`WithTasks` 宣告 `io.modelcontextprotocol/tasks` 擴充功能，並
提供 `tasks/get`, `tasks/update`，以及 `tasks/cancel`。根據預設，每個工具
都能以工作方式執行。只有在要求中選擇啟用時，呼叫才會成為工作：

- `CallToolAsync` 未選擇啟用，因此結果會內嵌於
  `resultType: "complete"`.
- `CallToolAsTaskAsync` 將擴充功能加入要求。伺服器會傳回
  一個 `CreateTaskResult` 以及 `resultType: "task"`、工作 ID 和輪詢
  間隔，接著在背景執行工具。
- `GetTaskAsync(taskId)` 會傳回 `working` 直到工作進入
  `completed`, `failed`，或 `cancelled`。請在每次呼叫之間 `PollIntervalMs` 等待。
- `CancelTaskAsync(taskId)` 只會表明你想要停止該工作。請繼續
  輪詢以查看最終狀態。已完成的工作會保留其
  狀態。

## 將工作繫結至呼叫端

`InMemoryMcpTaskStore` 不會追蹤是誰建立了工作。若單獨使用，任何
得知工作 ID 的用戶端都能讀取或取消該工作。 `OwnedTaskStore`
會針對每個呼叫端包裝共用儲存區一次：

- `CreateTaskAsync` 將呼叫端記錄為擁有者。
- `GetTaskAsync` 會為其他呼叫端的工作傳回 `null` 。接著 SDK 會
  回覆 `-32602 Unknown task`，這與 ID 不存在時的錯誤相同，因此
  沒有人能探測其他呼叫端的工作 ID。
- `SetCancelledAsync` 和 `ResolveInputRequestsAsync` 會針對其他呼叫端的工作擲回相同錯誤
  。

拒絕取消時必須 <strong>擲回</strong>. 在 SDK 2.4.1 中， `tasks/cancel` 處理常式
會忽略 `bool` 所傳回的 `SetCancelledAsync` 。接著，如果執行中的工作位於同一個伺服器執行個體上，就會取消該工作，並且一律
確認收到。若儲存區忽略
呼叫端或傳回 `different caller denied` 而不是擲回錯誤，
檢查就會失敗。 `false` 檢查就會失敗。

## 限制

- **記憶體內儲存區.** 工作在重新啟動後不會保留。
  [Python 解決方案](../python/README.md) 展示了持久性 SQLite 儲存區，可從新的處理序
  繼續執行工作。
- **呼叫端身分是固定字串.** stdio 只有一位本機使用者，因此
  伺服器會使用 `local:stdio`。透過 HTTP 時，請從
  已驗證的主體推導呼叫端。此 HTTP 繫結 <strong>尚未驗證</strong>: 此範例
  既未實作也未測試。
- **請一併升級這兩個套件.** `ModelContextProtocol.Extensions.Tasks`
  2.4.1 完全相依於 `ModelContextProtocol` 2.4.1 (`[2.4.1]`)，因此請將
  兩者固定為相同版本。升級前請閱讀
  [版本資訊](https://github.com/modelcontextprotocol/csharp-sdk/releases/tag/v2.4.1)
  。
- **先升級用戶端.** 從 2.4.1 開始，Tasks 結果一律會包含
  `ttlMs`，而且無限期存留會以 `"ttlMs": null`傳送。Tasks 用戶端
  在 2.4.0 中無法讀取該值 `null`
  ([#2067](https://github.com/modelcontextprotocol/csharp-sdk/pull/2067)).
  。此伺服器將 `DefaultTimeToLive` 設為 15 分鐘，因此會傳送數字。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
此文件已使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們努力追求準確性，但請注意自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應視為權威來源。對於關鍵資訊，建議採用專業人工翻譯。我們不對因使用此翻譯所產生的任何誤解或誤譯承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->