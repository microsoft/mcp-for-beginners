# .NET 範例：使用 Foundry Toolbox 的代管代理程式

**可選 — 需要雲端.** 此範例屬於
[第 5.18 課](../README.md)，不在免費初學者學習路徑內。

> [!WARNING]
> **需要 Azure (付費資源).** 您需要 Azure 訂閱、一個
> Microsoft Foundry 專案（含工具箱），以及已部署的模型。這些
> 資源在存在期間可能會產生費用。完成後請按照
> [清理](#clean-up) 操作。

<!-- Separate callouts. -->

> 本課程以 [MCP 規格 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**代管端點注意事項:** 此目標適用於本課程的本機程式碼
和工具，而非代管的 Foundry Toolbox 端點。此範例不會
認證該端點使用的 MCP 修訂版本。依賴任何
[第 5.18 課](../README.md) 的行為之前，請先閱讀其中的注意事項，並在 `2026-07-28` 行為，並
於 [#1334](https://github.com/microsoft/mcp-for-beginners/issues/1334).

## 內容

| 專案 | 用途 |
| --- | --- |
| [`HostedAgent`](../../../../../05-AdvancedTopics/mcp-foundry-toolbox/dotnet/HostedAgent/Program.cs) | 使用 `http://localhost:8088`的代管代理程式。其工具來自包含 `AddFoundryToolboxes`. |
| [`Caller`](../../../../../05-AdvancedTopics/mcp-foundry-toolbox/dotnet/Caller/Program.cs) | 向代理程式發送問題，並在執行任何需要核准的工具前詢問您。 |
| [`Caller/ApprovalGate.cs`](../../../../../05-AdvancedTopics/mcp-foundry-toolbox/dotnet/Caller/ApprovalGate.cs) | 核准檢查。不需要套件相依項目，因此容易測試。 |
| [`tests`](../../../../../05-AdvancedTopics/mcp-foundry-toolbox/dotnet/tests/Program.cs) | 核准檢查的離線冒煙測試。不需要 Azure。 |
| [`.env.example`](../../../../../05-AdvancedTopics/mcp-foundry-toolbox/dotnet/.env.example) | 設定範本。將它複製到 `.env`；切勿提交 `.env`. |

`HostedAgent` 使用 `Microsoft.Agents.AI.Foundry` 和
`Microsoft.Agents.AI.Foundry.Hosting` `1.28.0-preview.261106.1`，這些是
預覽版套件。

## 先決條件

- [.NET 10 SDK](https://dotnet.microsoft.com/download/dotnet/10.0).
- Azure 訂閱、Foundry 專案、已部署的聊天模型，以及一個
  工具箱。若要進行核准示範，請將一個工具箱工具標記為
  `require_approval=always`。請參閱
  [取得工具箱端點](../../../03-GettingStarted/16-foundry-toolbox/README.md#get-the-toolbox-endpoint).
- 已登入的 [Azure CLI](https://learn.microsoft.com/en-us/cli/azure/install-azure-cli)
  ，使用 `az login`，並具備專案的存取權。

## 設定

從此 `dotnet` 資料夾執行這些命令：

```bash
cp .env.example .env   # Windows PowerShell: Copy-Item .env.example .env
```

編輯 `.env` 並設定：

- `FOUNDRY_PROJECT_ENDPOINT`：您的專案端點，
  `https://<resource>.services.ai.azure.com/api/projects/<project>`.
- `FOUNDRY_MODEL`：您的模型部署名稱。
- `TOOLBOX_NAME`：您的工具箱名稱。

如果缺少其中任何一項，代理程式就會以錯誤停止。 `AddFoundryToolboxes`
會連線至工具箱的使用者端端點，因此此範例一律使用
工具箱的預設版本。若要使用新版本，請將其升級；請參閱
[固定工具箱版本](../README.md#pin-a-toolbox-version).

## 執行離線測試

```bash
dotnet run --project tests
```

每項檢查都會輸出 `PASS` ，如果任何
檢查失敗，則會以非零代碼結束。

## 執行代理程式及呼叫端

1. 在一個終端機中啟動代管代理程式：

   ```bash
   dotnet run --project HostedAgent
   ```

2. 在第二個終端機中，提出需要使用您核准工具的問題：

   ```bash
   dotnet run --project Caller -- "Use the toolbox to answer: what's on my calendar today?"
   ```

3. 當代理程式想要使用需要核准的工具時，呼叫端會顯示工具
   名稱和引數，並詢問 `Approve this MCP tool call? (y/N):`。輸入 `n`
   (或按 Enter) 並確認工具不會執行。再次執行呼叫端
   並輸入 `y` 以讓它執行。

如果您將輸入重新導向至呼叫端，它會拒絕每項核准要求
而不會詢問。呼叫端絕不會傳送 `"store": false`，因為主機需要
儲存的狀態，才能將您的回答與其要求相配對。請參閱
[核准由您的程式碼負責](../README.md#approval-is-your-codes-job).

## 清理

1. 使用 Ctrl+C 停止代理程式，並刪除 `.env`.
2. 刪除工具箱及您建立的任何其他資源。完成後請按照
   [完成後清理](../README.md#clean-up-when-you-finish).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們力求準確，但請注意，自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議尋求專業人工翻譯。我們不對因使用本翻譯而引起的任何誤解或曲解承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->