# .NET 範例：使用 Foundry Toolbox 的代管代理程式

**選用 — 需要雲端.** 此範例屬於
[第 5.18 課](../README.md)，此課不屬於免費初學者課程。

> [!WARNING]
> **需要 Azure (付費資源).** 你需要 Azure 訂閱、
> 配備 toolbox 的 Microsoft Foundry 專案，以及已部署的模型。這些
> 資源在存在期間可能會產生費用。完成後請按照
> [清理](#clean-up) 操作。

<!-- Separate callouts. -->

> 本課程以 [MCP 規格 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**代管端點注意事項:** 此目標適用於本課程的本機程式碼
和工具，而非代管的 Foundry Toolbox 端點。此範例不會
證明該端點使用哪個 MCP 版本。請先閱讀
[第 5.18 課](../README.md) 中的注意事項，再依賴任何 `2026-07-28` 行為，並在
中追蹤進度 [#1334](https://github.com/microsoft/mcp-for-beginners/issues/1334).

## 內容

| 專案 | 用途 |
| --- | --- |
| [`HostedAgent`](../../../../../05-AdvancedTopics/mcp-foundry-toolbox/dotnet/HostedAgent/Program.cs) | 在 `http://localhost:8088`上執行的代管代理程式。它會從具備 `AddFoundryToolboxes`. |
| [`Caller`](../../../../../05-AdvancedTopics/mcp-foundry-toolbox/dotnet/Caller/Program.cs) | 向代理程式提出問題，並在執行任何需要核准的工具前先詢問你。 |
| [`Caller/ApprovalGate.cs`](../../../../../05-AdvancedTopics/mcp-foundry-toolbox/dotnet/Caller/ApprovalGate.cs) | 核准檢查。不需套件相依性，因此容易測試。 |
| [`tests`](../../../../../05-AdvancedTopics/mcp-foundry-toolbox/dotnet/tests/Program.cs) | 核准檢查的離線冒煙測試。不需要 Azure。 |
| [`.env.example`](../../../../../05-AdvancedTopics/mcp-foundry-toolbox/dotnet/.env.example) | 設定範本。請將它複製到 `.env`；切勿提交 `.env`. |

`HostedAgent` 使用 `Microsoft.Agents.AI.Foundry` 及
`Microsoft.Agents.AI.Foundry.Hosting` `1.28.0-preview.261106.1`，它們是
預覽版套件。

## 先決條件

- [.NET 10 SDK](https://dotnet.microsoft.com/download/dotnet/10.0).
- Azure 訂閱、Foundry 專案、已部署的聊天模型，以及一個
  toolbox。若要進行核准示範，請將其中一個 toolbox 工具標記為
  `require_approval=always`。請參閱
  [取得 toolbox 端點](../../../03-GettingStarted/16-foundry-toolbox/README.md#get-the-toolbox-endpoint).
- 該 [Azure CLI](https://learn.microsoft.com/en-us/cli/azure/install-azure-cli)
  已透過 `az login`登入，並可存取該專案。

## 設定

請在此 `dotnet` 資料夾中執行以下命令：

```bash
cp .env.example .env   # Windows PowerShell: Copy-Item .env.example .env
```

編輯 `.env` 並設定：

- `FOUNDRY_PROJECT_ENDPOINT`：你的專案端點、
  `https://<resource>.services.ai.azure.com/api/projects/<project>`.
- `FOUNDRY_MODEL`：你的模型部署名稱。
- `TOOLBOX_NAME`：你的 toolbox 名稱。

若缺少任何一項，代理程式便會停止並顯示錯誤。 `AddFoundryToolboxes`
會連線至 toolbox 的使用者端點，因此此範例一律使用
toolbox 的預設版本。若要使用新版本，請將它升級；請參閱
[固定 toolbox 版本](../README.md#pin-a-toolbox-version).

## 執行離線測試

```bash
dotnet run --project tests
```

每項檢查都會輸出 `PASS` ，若任何
檢查失敗，便會以非零代碼結束。

## 執行代理程式和呼叫端

1. 在一個終端機中啟動代管代理程式：

   ```bash
   dotnet run --project HostedAgent
   ```

2. 在第二個終端機中，提出需要使用核准工具的問題：

   ```bash
   dotnet run --project Caller -- "Use the toolbox to answer: what's on my calendar today?"
   ```

3. 當代理程式要使用需要核准的工具時，呼叫端會顯示該工具的
   名稱和引數，並詢問 `Approve this MCP tool call? (y/N):`。輸入 `n`
   (或按 Enter) ，並確認工具不會執行。再次執行呼叫端
   並輸入 `y` 以允許它執行。

如果你將輸入重新導向至呼叫端，它會拒絕所有核准要求
而不會詢問。呼叫端絕不會傳送 `"store": false`，因為主機需要
儲存的狀態，才能將你的回答與其要求配對。請參閱
[核准由你的程式負責](../README.md#approval-is-your-codes-job).

## 清理

1. 按 Ctrl+C 停止代理程式，並刪除 `.env`.
2. 刪除 toolbox 及你建立的其他資源。完成後請按照
   [完成後請清理](../README.md#clean-up-when-you-finish).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件由 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻譯而成。雖然我們致力於確保準確性，但請注意，機器自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議進行專業人工翻譯。我們不對因使用本翻譯而產生的任何誤解或誤釋承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->