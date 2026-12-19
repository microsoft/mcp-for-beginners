# .NET 範例：使用 Foundry Toolbox 的代管代理程式

**選用 — 需要雲端.** 此範例屬於
[第 5.18 課](../README.md)，不在免費的初學者課程範圍內。

> [!WARNING]
> **需要 Azure (付費資源).** 您需要 Azure 訂用帳戶、一個
> 含有工具箱的 Microsoft Foundry 專案，以及一個已部署的模型。這些
> 資源在存在期間可能會產生費用。完成後請依照
> [清理](#clean-up) 中的步驟操作。

<!-- Separate callouts. -->

> 本課程以 [MCP 規格 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**代管端點注意事項:** 此目標適用於本課程的本機程式碼
和工具，不適用於代管的 Foundry Toolbox 端點。本範例不會
驗證該端點使用的是哪個 MCP 修訂版本。請先閱讀
[第 5.18 課](../README.md) 中的注意事項，再依賴任何 `2026-07-28` 行為，並在
追蹤進度 [#1334](https://github.com/microsoft/mcp-for-beginners/issues/1334).

## 內容一覽

| 專案 | 用途 |
| --- | --- |
| [`HostedAgent`](../../../../../05-AdvancedTopics/mcp-foundry-toolbox/dotnet/HostedAgent/Program.cs) | 在 `http://localhost:8088`。其工具來自具備 `AddFoundryToolboxes`. |
| [`Caller`](../../../../../05-AdvancedTopics/mcp-foundry-toolbox/dotnet/Caller/Program.cs) | 傳送問題給代理程式，並在執行任何需要核准的工具前詢問您。 |
| [`Caller/ApprovalGate.cs`](../../../../../05-AdvancedTopics/mcp-foundry-toolbox/dotnet/Caller/ApprovalGate.cs) | 核准檢查。不需套件相依性，因此很容易測試。 |
| [`tests`](../../../../../05-AdvancedTopics/mcp-foundry-toolbox/dotnet/tests/Program.cs) | 核准檢查的離線冒煙測試。不需要 Azure。 |
| [`.env.example`](../../../../../05-AdvancedTopics/mcp-foundry-toolbox/dotnet/.env.example) | 設定範本。請將它複製為 `.env`；絕不提交 `.env`. |

`HostedAgent` 使用 `Microsoft.Agents.AI.Foundry` 和
`Microsoft.Agents.AI.Foundry.Hosting` `1.28.0-preview.261106.1`，這些都是
預先發行套件。

## 必要條件

- [.NET 10 SDK](https://dotnet.microsoft.com/download/dotnet/10.0).
- Azure 訂用帳戶、Foundry 專案、已部署的聊天模型，以及一個
  工具箱。若要示範核准流程，請將工具箱中的一個工具標記為
  `require_approval=always`。請參閱
  [取得工具箱端點](../../../03-GettingStarted/16-foundry-toolbox/README.md#get-the-toolbox-endpoint).
- 請先 [Azure CLI](https://learn.microsoft.com/en-us/cli/azure/install-azure-cli)
  登入，並以 `az login`存取該專案。

## 設定

請從這個 `dotnet` 資料夾執行以下命令：

```bash
cp .env.example .env   # Windows PowerShell: Copy-Item .env.example .env
```

編輯 `.env` 並設定：

- `FOUNDRY_PROJECT_ENDPOINT`：您的專案端點、
  `https://<resource>.services.ai.azure.com/api/projects/<project>`.
- `FOUNDRY_MODEL`：您的模型部署名稱。
- `TOOLBOX_NAME`：您的工具箱名稱。

若缺少其中任何一項，代理程式就會停止並顯示錯誤。 `AddFoundryToolboxes`
會連線至工具箱的使用者端點，因此此範例一律使用
工具箱的預設版本。若要使用新版本，請先將其升級；請參閱
[固定工具箱版本](../README.md#pin-a-toolbox-version).

## 執行離線測試

```bash
dotnet run --project tests
```

執行結果會為每項檢查列印 `PASS` ，若任何
檢查失敗，則會以非零代碼結束。

## 執行代理程式與呼叫端

1. 在一個終端機中啟動代管代理程式：

   ```bash
   dotnet run --project HostedAgent
   ```

2. 在第二個終端機中，提出需要您核准工具的問題：

   ```bash
   dotnet run --project Caller -- "Use the toolbox to answer: what's on my calendar today?"
   ```

3. 當代理程式想要使用需要核准的工具時，呼叫端會顯示工具
   名稱和引數，並詢問您 `Approve this MCP tool call? (y/N):`。請輸入 `n`
   (或按 Enter) 並確認工具不會執行。再次執行呼叫端，
   然後輸入 `y` 讓工具執行。

如果您將輸入重新導向至呼叫端，它會在不詢問的情況下拒絕所有核准要求。
呼叫端絕不會傳送 `"store": false`，因為主機需要
已儲存的狀態，才能將您的回答與其要求相符。請參閱
[核准流程應由您的程式負責](../README.md#approval-is-your-codes-job).

## 清理

1. 按 Ctrl+C 停止代理程式，並刪除 `.env`.
2. 刪除工具箱及您建立的其他任何資源。完成後請依照
   [清理](../README.md#clean-up-when-you-finish).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
此文件已使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們努力追求準確性，但請注意自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應視為權威來源。對於關鍵資訊，建議採用專業人工翻譯。我們不對因使用此翻譯所產生的任何誤解或誤譯承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->