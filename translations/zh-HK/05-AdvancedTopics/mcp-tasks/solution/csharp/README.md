# C# 中的 Tasks# (.NET)

本課程以 [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

此版本使用官方的
[`ModelContextProtocol.Extensions.Tasks`](https://www.nuget.org/packages/ModelContextProtocol.Extensions.Tasks/2.4.1)
套件，而非手動編寫擴充功能。請先閱讀
[課程概覽](../../README.md) 。而 [Python 方案](../python/README.md)
是完整的實作練習。這個版本則是較小的範例，示範如何選擇啟用、任務控制代碼、輪詢、取消，以及如何將每項任務綁定至建立它的呼叫者。
前四項檢查會透過記憶體內串流連接兩個呼叫者 Alice 和 Bob。每個呼叫者都有自己的伺服器執行個體，但兩者共用同一個任務存放區，就像同一個部署中的兩位已登入使用者。最後一項檢查會在子程序中以標準輸入輸出伺服器的形式啟動此程式。
它會在該程序中執行。

## 先決條件

| 工具或套件 | 版本 |
| --- | --- |
| .NET SDK | 10.0.404 (目標 `net10.0`) |
| `ModelContextProtocol` | 2.4.1 |
| `ModelContextProtocol.Extensions.Tasks` | 2.4.1 |
| `Microsoft.Extensions.Hosting` | 10.0.15 |

Tasks 是一項擴充功能，因此會以獨立套件發佈。核心
`ModelContextProtocol` 套件不包含 Tasks。

## 檔案

| 檔案 | 用途 |
| --- | --- |
| `TasksReport.csproj` | 專案及其套件版本固定設定。 |
| `ReportTools.cs` | 慢速 `generate_report` 工具。它並不知道 Tasks。 |
| `OwnedTaskStore.cs` | 一個 `IMcpTaskStore` 包裝程式，會將每項任務綁定至建立它的呼叫者。 |
| `Program.cs` | 標準輸入輸出伺服器。 `AddReportServer` 會註冊工具並呼叫 `WithTasks(store)`. |
| `SelfTest.cs` | 使用真實 SDK 執行的五項驗收檢查，透過 `--self-test`. |

## 執行自我測試

在此目錄中執行：

```powershell
dotnet run -- --self-test
```

只有在所有檢查都通過時，結束代碼才會是 `0` 。預期輸出如下。任務 ID
每次執行都不同。

```text
PASS opt-in required: server advertises the extension, but a request without it gets resultType 'complete' inline and no task
PASS task handle and polling: resultType 'task' handle 122b7836…; tasks/get saw Working -> Completed; result matches the inline report
PASS cancel intent: tasks/cancel acknowledged, status reached cancelled, the tool saw its token fire; a completed task stays completed
PASS different caller denied: Bob's tasks/get and tasks/cancel got -32602 'Request failed (remote): Unknown task: '9760939e3786400d922175c6712c0bce'', same as a missing ID; Alice's task still completed
PASS stdio server: a separate server process created, polled and completed a task; an unknown ID gave -32602
PASS Tasks self-test: 5 checks, protocol 2026-07-28, ModelContextProtocol.Extensions.Tasks 2.4.1.
```

前四項檢查會透過記憶體內串流連接兩個呼叫者 Alice 和 Bob。每個呼叫者都有自己的伺服器執行個體，但兩者共用同一個任務
存放區，就像同一個部署中的兩位已登入使用者。最後一項檢查會啟動此
程式，並在子程序中以標準輸入輸出伺服器的形式執行。
。

每個用戶端都會固定使用 `McpClientOptions.ProtocolVersion` 作為 `2026-07-28`，因此若有
只支援較舊修訂版本的伺服器，執行便會失敗。它不會回退
至較舊版本。

## 啟動伺服器

若沒有 `--self-test`，程式便會是一個標準輸入輸出 MCP 伺服器。將 MCP 主機指向它：
：

```powershell
dotnet run --project 05-AdvancedTopics/mcp-tasks/solution/csharp
```

記錄會輸出至 stderr，因為 stdout 用來傳送 JSON-RPC 訊息。

## 運作方式

伺服器只需選擇啟用一次：

```csharp
services.AddMcpServer()
    .WithTools<ReportTools>()
    .WithTasks(store);
```

`WithTasks` 宣告 `io.modelcontextprotocol/tasks` 擴充功能，並
提供 `tasks/get`, `tasks/update`，以及 `tasks/cancel`。預設情況下，每個工具
都可以作為任務執行。只有當請求選擇啟用此功能時，呼叫才會變成任務：

- `CallToolAsync` 沒有選擇啟用，因此結果會連同
  `resultType: "complete"`.
- `CallToolAsTaskAsync` 將擴充功能加入請求。伺服器會傳回
  一個 `CreateTaskResult` 以及 `resultType: "task"`、任務 ID 和輪詢間隔，然後在背景執行該工具。
  。
- `GetTaskAsync(taskId)` 會傳回 `working` 直到任務達到
  `completed`, `failed`，或 `cancelled`。請在呼叫之間 `PollIntervalMs` 等待。
- `CancelTaskAsync(taskId)` 只表示你希望停止該任務。請繼續
  輪詢以查看最終狀態。已完成的任務會保留其
  狀態。

## 將任務綁定至呼叫者

`InMemoryMcpTaskStore` 不會追蹤任務的建立者。單獨使用時，任何
得知任務 ID 的用戶端都可以讀取或取消該任務。 `OwnedTaskStore`
會為每位呼叫者包裝共用存放區一次：

- `CreateTaskAsync` 將呼叫者記錄為擁有者。
- `GetTaskAsync` 會為另一位呼叫者的任務傳回 `null` 。SDK 隨後會
  傳回 `-32602 Unknown task`，這與 ID 不存在時的錯誤相同，因此
  沒有人可以探測其他呼叫者的任務 ID。
- `SetCancelledAsync` 及 `ResolveInputRequestsAsync` 會對另一位呼叫者的任務擲出相同錯誤
  。

拒絕取消必須 <strong>擲出錯誤</strong>. 在 SDK 2.4.1 中， `tasks/cancel` 處理常式
會忽略 `bool` 所 `SetCancelledAsync` 傳回的值。然後，如果工作在同一個伺服器執行個體上執行，它就會取消該工作，並且一律
確認取消。若存放區忽略
呼叫者或傳回 `different caller denied` ，
檢查就會失敗，因為它應該擲出錯誤。 `false` 。

## 限制

- **記憶體內存放區.** 伺服器重新啟動後，Tasks 不會保留。
  [Python 方案](../python/README.md) 示範可持久保存的 SQLite 存放區，
  可在新的程序中繼續執行任務。
- **呼叫者身分是固定字串.** 標準輸入輸出模式只有一位本機使用者，因此
  伺服器會使用 `local:stdio`。透過 HTTP 時，應從已驗證的主體取得呼叫者身分。該 HTTP 綁定
  尚未經驗證 <strong>未驗證</strong>: 此範例
  既沒有實作，也沒有測試該功能。
- **一併升級兩個套件.** `ModelContextProtocol.Extensions.Tasks`
  2.4.1 恰好依賴 `ModelContextProtocol` 2.4.1 (`[2.4.1]`)，因此請固定
  兩者使用相同版本。升級前請閱讀
  [版本資訊](https://github.com/modelcontextprotocol/csharp-sdk/releases/tag/v2.4.1)
  。
- **先升級用戶端.** 從 2.4.1 開始，Tasks 結果一律會包含
  `ttlMs`，而無限期的存留時間會以 `"ttlMs": null`傳送。Tasks 用戶端
  在 2.4.0 中無法讀取該內容 `null`
  ([#2067](https://github.com/modelcontextprotocol/csharp-sdk/pull/2067)).
  此伺服器將 `DefaultTimeToLive` 設為 15 分鐘，因此會傳送數值。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件由 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻譯而成。雖然我們致力於確保準確性，但請注意，機器自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議進行專業人工翻譯。我們不對因使用本翻譯而產生的任何誤解或誤釋承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->