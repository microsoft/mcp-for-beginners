# C 中的 Tasks# (.NET)

本課程以 [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

此變體使用官方的
[`ModelContextProtocol.Extensions.Tasks`](https://www.nuget.org/packages/ModelContextProtocol.Extensions.Tasks/2.4.1)
套件，而非手動編寫擴充功能。請先閱讀
[課程概覽](../../README.md) 。 [Python 解決方案](../python/README.md)
是完整的實驗。本例規模較小，展示如何選擇啟用、任務
控制代碼、輪詢、取消，以及如何將每項任務繫結至建立它的呼叫者。
建立它的呼叫者。

## 先決條件

| 工具或套件 | 版本 |
| --- | --- |
| .NET SDK | 10.0.404 (目標 `net10.0`) |
| `ModelContextProtocol` | 2.4.1 |
| `ModelContextProtocol.Extensions.Tasks` | 2.4.1 |
| `Microsoft.Extensions.Hosting` | 10.0.15 |

Tasks 是一項擴充功能，因此會以獨立套件發佈。核心
`ModelContextProtocol` 套件不包含它。

## 檔案

| 檔案 | 用途 |
| --- | --- |
| `TasksReport.csproj` | 專案及其套件版本固定設定。 |
| `ReportTools.cs` | 執行緩慢的 `generate_report` 工具。它不知道 Tasks 的存在。 |
| `OwnedTaskStore.cs` | 一個 `IMcpTaskStore` 包裝程式，會將每項任務繫結至建立它的呼叫者。 |
| `Program.cs` | stdio 伺服器。 `AddReportServer` 會註冊工具並呼叫 `WithTasks(store)`. |
| `SelfTest.cs` | 使用真實 SDK 執行的五項驗收檢查，透過 `--self-test`. |

## 執行自我測試

在此目錄中：

```powershell
dotnet run -- --self-test
```

只有在 `0` 所有檢查都通過時，才會傳回退出碼。預期輸出如下。任務 ID
每次執行都會不同。

```text
PASS opt-in required: server advertises the extension, but a request without it gets resultType 'complete' inline and no task
PASS task handle and polling: resultType 'task' handle 122b7836…; tasks/get saw Working -> Completed; result matches the inline report
PASS cancel intent: tasks/cancel acknowledged, status reached cancelled, the tool saw its token fire; a completed task stays completed
PASS different caller denied: Bob's tasks/get and tasks/cancel got -32602 'Request failed (remote): Unknown task: '9760939e3786400d922175c6712c0bce'', same as a missing ID; Alice's task still completed
PASS stdio server: a separate server process created, polled and completed a task; an unknown ID gave -32602
PASS Tasks self-test: 5 checks, protocol 2026-07-28, ModelContextProtocol.Extensions.Tasks 2.4.1.
```

首四項檢查會透過記憶體內串流連接兩位呼叫者 Alice 和 Bob。
每位呼叫者都會取得自己的伺服器執行個體，但兩者共用一個任務
存放區，就像同一部署中的兩位已登入使用者。最後一項檢查會以子程序啟動此
程式作為 stdio 伺服器。

每個用戶端都會固定使用 `McpClientOptions.ProtocolVersion` 至 `2026-07-28`，因此，只支援較舊版本的
伺服器會令執行失敗。程式不會退回
較舊版本。

## 執行伺服器

若不使用 `--self-test`，此程式就是一個 stdio MCP 伺服器。將 MCP 主機指向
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

`WithTasks` 宣告 `io.modelcontextprotocol/tasks` 擴充功能並
提供 `tasks/get`, `tasks/update`，以及 `tasks/cancel`。預設情況下，每項工具
都可以作為任務執行。只有在請求中選擇啟用時，呼叫才會成為任務：

- `CallToolAsync` 不會選擇啟用，因此結果會連同
  `resultType: "complete"`.
- `CallToolAsTaskAsync` 會將擴充功能加入請求。伺服器會傳回
  一個 `CreateTaskResult` 連同 `resultType: "task"`、任務 ID 和輪詢間隔，然後在背景執行工具。
  間隔，然後在背景執行工具。
- `GetTaskAsync(taskId)` 會傳回 `working` 直到任務達到
  `completed`, `failed`，或 `cancelled`。請在 `PollIntervalMs` 各次呼叫之間等待。
- `CancelTaskAsync(taskId)` 只表示你希望停止該任務。請繼續
  輪詢以查看最終狀態。已完成的任務會保留其
  狀態。

## 將任務繫結至呼叫者

`InMemoryMcpTaskStore` 不會追蹤任務由誰建立。單靠它本身，任何
取得任務 ID 的用戶端都可以讀取或取消該任務。 `OwnedTaskStore`
會為每位呼叫者包裝共用存放區一次：

- `CreateTaskAsync` 會將呼叫者記錄為擁有者。
- `GetTaskAsync` 會為 `null` 其他呼叫者的任務傳回。SDK 隨後會
  傳回 `-32602 Unknown task`，與 ID 不存在時相同的錯誤，因此
  沒有人能探查其他呼叫者的任務 ID。
- `SetCancelledAsync` 以及 `ResolveInputRequestsAsync` 會擲出相同的錯誤
  處理其他呼叫者的任務。

拒絕取消的操作必須 <strong>擲出</strong>. 在 SDK 2.4.1 中， `tasks/cancel` 處理常式
會忽略 `bool` 所傳回的 `SetCancelledAsync` 。接着，它會取消
在同一伺服器執行個體上執行的工作，並且一律
確認收到。若存放區忽略 `different caller denied` 呼叫者或傳回
而非擲出錯誤，檢查便會失敗。 `false` 而非擲出錯誤。

## 限制

- **記憶體內存放區.** 重新啟動後，Tasks 不會保留。
  [Python 解決方案](../python/README.md) 展示一個持久化的 SQLite 存放區，可
  從新程序繼續執行任務。
- **呼叫者身分是固定字串.** stdio 只有一位本機使用者，因此
  伺服器會使用 `local:stdio`。透過 HTTP 時，應從
  已驗證的主體推導呼叫者。此 HTTP 繫結屬於 <strong>未經驗證</strong>: 此範例
  既沒有實作，也沒有測試它。
- **一併升級兩個套件.** `ModelContextProtocol.Extensions.Tasks`
  2.4.1 完全相依於 `ModelContextProtocol` 2.4.1 (`[2.4.1]`)，因此請固定
  兩者使用相同版本。升級前請閱讀
  [發行說明](https://github.com/modelcontextprotocol/csharp-sdk/releases/tag/v2.4.1)
  。
- **先升級用戶端.** 從 2.4.1 開始，Tasks 結果一律會包含
  `ttlMs`，而無限有效期會以 `"ttlMs": null`傳送。Tasks 用戶端
  在 2.4.0 中無法讀取這項內容。 `null`
  ([#2067](https://github.com/modelcontextprotocol/csharp-sdk/pull/2067)).
  此伺服器將 `DefaultTimeToLive` 設為 15 分鐘，因此會傳送數值。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們力求準確，但請注意，自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議尋求專業人工翻譯。我們不對因使用本翻譯而引起的任何誤解或曲解承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->