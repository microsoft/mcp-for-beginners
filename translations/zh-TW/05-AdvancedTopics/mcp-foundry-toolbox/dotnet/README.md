# .NET 範例：使用 Foundry Toolbox 的代管代理程式

**選用－需要雲端資源.** 此範例屬於
[第 5.18 課](../README.md)，不在免費的初學者學習路徑中。

> [!WARNING]
> **需要 Azure (付費資源).** 您需要 Azure 訂用帳戶、一個
> 含有 Toolbox 的 Microsoft Foundry 專案，以及已部署的模型。這些
> 資源在存在期間可能會產生費用。完成後請依照
> [清除資源](#clean-up) 中的指示操作。

<!-- Separate callouts. -->

> 本課程以 [MCP 規範 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**代管端點注意事項:** 此目標適用於本課程的本機程式碼
和工具，不適用於代管的 Foundry Toolbox 端點。此範例不會
確認該端點使用哪個 MCP 修訂版本。請先閱讀
[第 5.18 課](../README.md) 中的注意事項，再依賴任何 `2026-07-28` 行為，並在
追蹤進度。 [#1334](https://github.com/microsoft/mcp-for-beginners/issues/1334).

## 內容一覽

| 專案 | 用途 |
| --- | --- |
| [`HostedAgent`](../../../../../05-AdvancedTopics/mcp-foundry-toolbox/dotnet/HostedAgent/Program.cs) | 上的代管代理程式 `http://localhost:8088`。它從含有工具的 Toolbox 取得工具 `AddFoundryToolboxes`. |
| [`Caller`](../../../../../05-AdvancedTopics/mcp-foundry-toolbox/dotnet/Caller/Program.cs) | 向代理程式提出問題，並在執行任何需要核准的工具之前詢問您。 |
| [`Caller/ApprovalGate.cs`](../../../../../05-AdvancedTopics/mcp-foundry-toolbox/dotnet/Caller/ApprovalGate.cs) | 核准檢查。沒有套件相依性，因此容易測試。 |
| [`tests`](../../../../../05-AdvancedTopics/mcp-foundry-toolbox/dotnet/tests/Program.cs) | 核准檢查的離線基本測試。不需要 Azure。 |
| [`.env.example`](../../../../../05-AdvancedTopics/mcp-foundry-toolbox/dotnet/.env.example) | 您的設定範本。請複製到 `.env`；切勿提交 `.env`. |

`HostedAgent` 使用 `Microsoft.Agents.AI.Foundry` 和
`Microsoft.Agents.AI.Foundry.Hosting` `1.28.0-preview.261106.1`，這些都是
預覽版套件。

## 必要條件

- [.NET 10 SDK](https://dotnet.microsoft.com/download/dotnet/10.0).
- Azure 訂用帳戶、Foundry 專案、已部署的聊天模型，以及一個
  Toolbox。若要示範核准流程，請將 Toolbox 中的一個工具標記為
  `require_approval=always`。請參閱
  [取得 Toolbox 端點](../../../03-GettingStarted/16-foundry-toolbox/README.md#get-the-toolbox-endpoint).
- 已 [Azure CLI](https://learn.microsoft.com/en-us/cli/azure/install-azure-cli)
  登入，且 `az login`具有專案的存取權。

## 設定

請在此 `dotnet` 資料夾中執行以下命令：

```bash
cp .env.example .env   # Windows PowerShell: Copy-Item .env.example .env
```

編輯 `.env` 並設定：

- `FOUNDRY_PROJECT_ENDPOINT`：您的專案端點，
  `https://<resource>.services.ai.azure.com/api/projects/<project>`.
- `FOUNDRY_MODEL`：您的模型部署名稱。
- `TOOLBOX_NAME`：您的 Toolbox 名稱。

如果缺少其中任何一項，代理程式就會停止並顯示錯誤。 `AddFoundryToolboxes`
會連線到 Toolbox 的消費者端點，因此此範例一律使用
Toolbox 的預設版本。若要使用新版本，請將其升級；請參閱
[固定 Toolbox 版本](../README.md#pin-a-toolbox-version).

## 執行離線測試

```bash
dotnet run --project tests
```

執行結果會為每項檢查印出 `PASS` ，若有任何
檢查失敗，就會以非零代碼結束。

## 執行代理程式和呼叫端

1. 在一個終端機中啟動代管代理程式：

   ```bash
   dotnet run --project HostedAgent
   ```

2. 在第二個終端機中，提出需要使用您核准之工具的問題：

   ```bash
   dotnet run --project Caller -- "Use the toolbox to answer: what's on my calendar today?"
   ```

3. 當代理程式想要使用需要核准的工具時，呼叫端會顯示工具
   名稱和引數，並詢問 `Approve this MCP tool call? (y/N):`。請輸入 `n`
   (或按 Enter) ，並確認工具不會執行。再次執行呼叫端
   ，然後輸入 `y` 以允許工具執行。

如果您將輸入重新導向至呼叫端，它會在不詢問的情況下拒絕每個核准要求
。呼叫端絕不會傳送 `"store": false`，因為主機需要
儲存的狀態，才能將您的回答與它的要求相符。請參閱
[核准是您程式碼的工作](../README.md#approval-is-your-codes-job).

## 清除資源

1. 按 Ctrl+C 停止代理程式，並刪除 `.env`.
2. 刪除 Toolbox 和您建立的其他資源。完成後請依照
   [清除資源](../README.md#clean-up-when-you-finish).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
此文件已使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們努力追求準確性，但請注意自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應視為權威來源。對於關鍵資訊，建議採用專業人工翻譯。我們不對因使用此翻譯所產生的任何誤解或誤譯承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->