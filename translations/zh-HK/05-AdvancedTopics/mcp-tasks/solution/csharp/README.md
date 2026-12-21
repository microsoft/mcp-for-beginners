# C# 中的 Tasks# (.NET)

本課程以 [MCP 規格 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

此變體使用官方
[`ModelContextProtocol.Extensions.Tasks`](https://www.nuget.org/packages/ModelContextProtocol.Extensions.Tasks/2.4.1)
套件，而非手動編寫擴充功能。請先閱讀
[課程概覽](../../README.md) 。 [Python 解決方案](../python/README.md)
是完整的實作練習。這個範例較小，展示如何選擇啟用、任務
控制代碼、輪詢、取消，以及如何將每項任務繫結至建立它的呼叫者
建立該任務。

## 必要條件

| 工具或套件 | 版本 |
| --- | --- |
| .NET SDK | 10.0.404 (目標版本 `net10.0`) |
| `ModelContextProtocol` | 2.4.1 |
| `ModelContextProtocol.Extensions.Tasks` | 2.4.1 |
| `Microsoft.Extensions.Hosting` | 10.0.15 |

Tasks 是一項擴充功能，因此會以獨立套件發佈。核心
`ModelContextProtocol` 套件不包含它。

## 檔案

| 檔案 | 用途 |
| --- | --- |
| `TasksReport.csproj` | 專案及其套件版本固定設定。 |
| `ReportTools.cs` | 緩慢的 `generate_report` 工具。它不知道 Tasks。 |
| `OwnedTaskStore.cs` | 一個 `IMcpTaskStore` 將每項任務繫結至建立它的呼叫者的包裝器。 |
| `Program.cs` | stdio 伺服器。 `AddReportServer` 會註冊工具並呼叫 `WithTasks(store)`. |
| `SelfTest.cs` | 使用真實 SDK 執行的五項驗收檢查，透過 `--self-test`. |

## 執行自我測試

在此目錄中：

```powershell
dotnet run -- --self-test
```

只有所有檢查都通過時，退出代碼才會是 `0` 預期會看到以下輸出。任務 ID
每次執行都不同。

```text
PASS opt-in required: server advertises the extension, but a request without it gets resultType 'complete' inline and no task
PASS task handle and polling: resultType 'task' handle 122b7836…; tasks/get saw Working -> Completed; result matches the inline report
PASS cancel intent: tasks/cancel acknowledged, status reached cancelled, the tool saw its token fire; a completed task stays completed
PASS different caller denied: Bob's tasks/get and tasks/cancel got -32602 'Request failed (remote): Unknown task: '9760939e3786400d922175c6712c0bce'', same as a missing ID; Alice's task still completed
PASS stdio server: a separate server process created, polled and completed a task; an unknown ID gave -32602
PASS Tasks self-test: 5 checks, protocol 2026-07-28, ModelContextProtocol.Extensions.Tasks 2.4.1.
```

前四項檢查會透過記憶體內串流連接兩個呼叫者 Alice 和 Bob。
每個呼叫者都有自己的伺服器執行個體，但兩者共用同一個任務
儲存區，就像同一部署中的兩個已登入使用者。最後一項檢查會以子程序
將此程式啟動為 stdio 伺服器。

每個用戶端都會固定使用 `McpClientOptions.ProtocolVersion` 至 `2026-07-28`，因此
只支援較舊修訂版本的伺服器會令測試執行失敗。它不會退回
使用較舊版本。

## 執行伺服器

如果沒有 `--self-test`，此程式就是一個 stdio MCP 伺服器。將 MCP 主機指向
它：

```powershell
dotnet run --project 05-AdvancedTopics/mcp-tasks/solution/csharp
```

日誌會寫入 stderr，因為 stdout 會承載 JSON-RPC 訊息。

## 運作方式

伺服器只需選擇啟用一次：

```csharp
services.AddMcpServer()
    .WithTools<ReportTools>()
    .WithTasks(store);
```

`WithTasks` 宣告 `io.modelcontextprotocol/tasks` 擴充功能並
提供 `tasks/get`, `tasks/update`及 `tasks/cancel`。預設情況下，每項工具
都可以作為任務執行。只有在要求中選擇啟用時，呼叫才會成為任務：

- `CallToolAsync` 沒有選擇啟用，因此結果會直接內嵌傳回，並包含
  `resultType: "complete"`.
- `CallToolAsTaskAsync` 會在要求中加入擴充功能。伺服器會傳回
  一個 `CreateTaskResult` 包含 `resultType: "task"`、任務 ID 及輪詢
  間隔，然後在背景執行工具。
- `GetTaskAsync(taskId)` 會傳回 `working` 直到任務進入
  `completed`, `failed`，或 `cancelled`。請在每次呼叫之間 `PollIntervalMs` 等候。
- `CancelTaskAsync(taskId)` 只表示你想停止該任務。請繼續
  輪詢以查看最終狀態。已完成的任務會保留其
  狀態。

## 將任務繫結至呼叫者

`InMemoryMcpTaskStore` 不會追蹤由誰建立任務。單獨使用時，任何
取得任務 ID 的用戶端都可以讀取或取消該任務。 `OwnedTaskStore`
會為每位呼叫者包裝共用儲存區一次：

- `CreateTaskAsync` 會將呼叫者記錄為擁有者。
- `GetTaskAsync` 會為另一位呼叫者的任務傳回 `null` 。SDK 隨後會
  以 `-32602 Unknown task`作回應；這與 ID 不存在時的錯誤相同，因此
  沒有人能探查其他呼叫者的任務 ID。
- `SetCancelledAsync` 及 `ResolveInputRequestsAsync` 會為另一位呼叫者的任務擲出相同錯誤
  。

拒絕取消時必須 <strong>擲出錯誤</strong>. 在 SDK 2.4.1 中， `tasks/cancel` 處理常式
會忽略 `bool` 傳回的 `SetCancelledAsync` 。然後，如果該工作在同一個伺服器執行個體上執行，它便會取消該工作，並一律
確認取消要求。若儲存區忽略
呼叫者，或傳回 `different caller denied` 而非擲出錯誤，
檢查便會失敗。 `false` 。

## 限制

- **記憶體內儲存區.** 重新啟動後，Tasks 不會保留。
  [Python 解決方案](../python/README.md) 展示一個持久性 SQLite 儲存區，可
  在新程序中繼續執行任務。
- **呼叫者身分是固定字串.** stdio 只有一位本機使用者，因此
  伺服器會使用 `local:stdio`。使用 HTTP 時，則從已驗證的主體推導呼叫者。此 HTTP 繫結
  尚未經 <strong>驗證</strong>: ，此範例
  既沒有實作，也沒有測試它。
- **一併升級兩個套件.** `ModelContextProtocol.Extensions.Tasks`
  2.4.1 完全依賴 `ModelContextProtocol` 2.4.1 (`[2.4.1]`)，因此請將
  兩者固定至相同版本。升級前請閱讀
  [版本資訊](https://github.com/modelcontextprotocol/csharp-sdk/releases/tag/v2.4.1)
  。
- **先升級用戶端.** 從 2.4.1 開始，Tasks 結果一律會包含
  `ttlMs`，而無限期的有效期限會以 `"ttlMs": null`傳送。Tasks 用戶端
  在 2.4.0 中無法讀取該值 `null`
  ([#2067](https://github.com/modelcontextprotocol/csharp-sdk/pull/2067)).
  此伺服器會將 `DefaultTimeToLive` 設為 15 分鐘，因此會傳送數值。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件由 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻譯而成。雖然我們致力於確保準確性，但請注意，機器自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議進行專業人工翻譯。我們不對因使用本翻譯而產生的任何誤解或誤釋承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->