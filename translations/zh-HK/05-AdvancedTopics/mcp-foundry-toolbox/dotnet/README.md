# .NET 範例：使用 Foundry Toolbox 的託管代理程式

**選修 — 需要雲端.** 此範例屬於
[第 5.18 課](../README.md)，而該課程不屬於免費初學者學習路線。

> [!WARNING]
> **需要 Azure (付費資源).** 你需要 Azure 訂用帳戶、一個
> Microsoft Foundry 專案（內含 toolbox），以及一個已部署的模型。這些
> 資源在存在期間可能會產生費用。完成後請按照
> [清理資源](#clean-up) 的指示操作。

<!-- Separate callouts. -->

> 本課程以 [MCP 規格 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**託管端點注意事項:** 此目標適用於本課程的本機程式碼
及工具，而非託管的 Foundry Toolbox 端點。此範例不會
確認該端點使用哪個 MCP 修訂版本。依賴任何
[第 5.18 課](../README.md) 中的注意事項，再依賴任何 `2026-07-28` 行為之前，並在
追蹤進度 [#1334](https://github.com/microsoft/mcp-for-beginners/issues/1334).

## 內容一覽

| 專案 | 用途 |
| --- | --- |
| [`HostedAgent`](../../../../../05-AdvancedTopics/mcp-foundry-toolbox/dotnet/HostedAgent/Program.cs) | 於託管代理程式上執行 `http://localhost:8088`。其工具來自一個配備 `AddFoundryToolboxes`. |
| [`Caller`](../../../../../05-AdvancedTopics/mcp-foundry-toolbox/dotnet/Caller/Program.cs) | 向代理程式傳送問題，並在執行任何需要核准的工具前先徵求你的同意。 |
| [`Caller/ApprovalGate.cs`](../../../../../05-AdvancedTopics/mcp-foundry-toolbox/dotnet/Caller/ApprovalGate.cs) | 核准檢查。不依賴任何套件，因此容易測試。 |
| [`tests`](../../../../../05-AdvancedTopics/mcp-foundry-toolbox/dotnet/tests/Program.cs) | 核准檢查的離線煙霧測試。不需要 Azure。 |
| [`.env.example`](../../../../../05-AdvancedTopics/mcp-foundry-toolbox/dotnet/.env.example) | 設定範本。將它複製到 `.env`；切勿提交 `.env`. |

`HostedAgent` 使用 `Microsoft.Agents.AI.Foundry` 及
`Microsoft.Agents.AI.Foundry.Hosting` `1.28.0-preview.261106.1`，而這些都是
預發行套件。

## 先決條件

- [.NET 10 SDK](https://dotnet.microsoft.com/download/dotnet/10.0).
- Azure 訂用帳戶、Foundry 專案、已部署的聊天模型，以及一個
  toolbox。若要示範核准功能，請將其中一個 toolbox 工具標記為
  `require_approval=always`。請參閱
  [取得 toolbox 端點](../../../03-GettingStarted/16-foundry-toolbox/README.md#get-the-toolbox-endpoint).
- 已登入的 [Azure CLI](https://learn.microsoft.com/en-us/cli/azure/install-azure-cli)
  使用 `az login`登入，並有權存取該專案。

## 設定

請在這個 `dotnet` 資料夾中執行以下命令：

```bash
cp .env.example .env   # Windows PowerShell: Copy-Item .env.example .env
```

編輯 `.env` 並設定：

- `FOUNDRY_PROJECT_ENDPOINT`：你的專案端點，
  `https://<resource>.services.ai.azure.com/api/projects/<project>`.
- `FOUNDRY_MODEL`：你的模型部署名稱。
- `TOOLBOX_NAME`：你的 toolbox 名稱。

如果缺少其中任何一項，代理程式便會停止並顯示錯誤。 `AddFoundryToolboxes`
會連接到 toolbox 的使用者端點，因此此範例一律使用
toolbox 的預設版本。若要使用新版本，請將其升級；請參閱
[固定 toolbox 版本](../README.md#pin-a-toolbox-version).

## 執行離線測試

```bash
dotnet run --project tests
```

執行時會為每項檢查輸出 `PASS` ，如果任何
檢查失敗，便會以非零代碼結束。

## 執行代理程式和呼叫端

1. 在一個終端機中啟動託管代理程式：

   ```bash
   dotnet run --project HostedAgent
   ```

2. 在第二個終端機中，提出一個需要使用你所核准工具的問題：

   ```bash
   dotnet run --project Caller -- "Use the toolbox to answer: what's on my calendar today?"
   ```

3. 當代理程式想要使用需要核准的工具時，呼叫端會顯示該工具
   的名稱和引數，並詢問你 `Approve this MCP tool call? (y/N):`。輸入 `n`
   (或按 Enter) ，並確認工具不會執行。再次執行呼叫端
   並輸入 `y` 以允許工具執行。

如果你將輸入重新導向至呼叫端，它會在不詢問的情況下拒絕每項核准要求
。呼叫端不會傳送 `"store": false`，因為主機需要
儲存的狀態，才能將你的答案與它的要求相符。請參閱
[核准由你的程式碼負責](../README.md#approval-is-your-codes-job).

## 清理資源

1. 按 Ctrl+C 停止代理程式，然後刪除 `.env`.
2. 刪除 toolbox 和你建立的其他資源。完成後請按照
   [清理資源的指示操作](../README.md#clean-up-when-you-finish).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件由 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻譯而成。雖然我們致力於確保準確性，但請注意，機器自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議進行專業人工翻譯。我們不對因使用本翻譯而產生的任何誤解或誤釋承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->