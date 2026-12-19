# Python 範例：搭配 Foundry Toolbox 的託管代理程式

**選用－需要雲端.** 此範例屬於
[課程 5.18](../README.md)，此課程不屬於免費初學者課程。

> [!WARNING]
> **需要 Azure (付費資源).** 您需要 Azure 訂用帳戶、一個
> 包含工具箱的 Microsoft Foundry 專案，以及已部署的模型。這些
> 資源在存在期間可能會產生費用。完成後請依照
> [清理資源](#clean-up) 操作。

<!-- Separate callouts. -->

> 本課程以 [MCP 規格 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**託管端點注意事項:** 此目標適用於本課程的本機程式碼
和工具，而非託管的 Foundry Toolbox 端點。此範例不會
證明該端點使用哪個 MCP 修訂版本。請先閱讀
[課程 5.18](../README.md) 再依賴任何 `2026-07-28` 行為，並
在 [#1334](https://github.com/microsoft/mcp-for-beginners/issues/1334).

## 內容一覽

| 檔案 | 用途 |
| --- | --- |
| [`main.py`](../../../../../05-AdvancedTopics/mcp-foundry-toolbox/python/main.py) | 使用 Foundry Toolbox 的託管代理程式 `http://localhost:8088`。其工具來自含有 `FoundryToolbox`. |
| [`caller.py`](../../../../../05-AdvancedTopics/mcp-foundry-toolbox/python/caller.py) | 向代理程式提出問題，並在執行任何需要核准的工具之前詢問您。 |
| [`approval.py`](../../../../../05-AdvancedTopics/mcp-foundry-toolbox/python/approval.py) | 核准檢查：僅使用標準函式庫，因此很容易測試。 |
| [`tests/test_approval.py`](../../../../../05-AdvancedTopics/mcp-foundry-toolbox/python/tests/test_approval.py) | 離線測試核准檢查。不需要 Azure。 |
| [`.env.example`](../../../../../05-AdvancedTopics/mcp-foundry-toolbox/python/.env.example) | 設定範本。請將它複製到 `.env`；絕對不要提交 `.env`. |

## 必要條件

- Python 3.13 或更新版本。
- Azure 訂用帳戶、Foundry 專案、已部署的聊天模型，以及一個
  工具箱。若要進行核准示範，請將一個工具箱工具標記為
  `require_approval=always`。請參閱
  [取得工具箱端點](../../../03-GettingStarted/16-foundry-toolbox/README.md#get-the-toolbox-endpoint).
- 已登入的 [Azure CLI](https://learn.microsoft.com/en-us/cli/azure/install-azure-cli)
  ，且已登入 `az login`，並具有專案的存取權。

## 設定

請在此 `python` 資料夾中執行這些命令：

```bash
python -m venv .venv
# Windows: .venv\Scripts\activate
source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env   # Windows PowerShell: Copy-Item .env.example .env
```

編輯 `.env` 並設定：

- `FOUNDRY_PROJECT_ENDPOINT`：你的專案端點，
  `https://<resource>.services.ai.azure.com/api/projects/<project>`.
- `AZURE_AI_MODEL_DEPLOYMENT_NAME`：你的模型部署名稱。
- `TOOLBOX_NAME`：你的工具箱名稱。代理程式會遵循工具箱的預設
  版本。
- 選用 `TOOLBOX_ENDPOINT`：將其設為有版本號的端點
  (`.../toolboxes/<name>/versions/<version>/mcp?api-version=v1`) 以固定一個
  版本。其優先順序高於 `TOOLBOX_NAME`.

## 執行離線測試

這些測試會在不使用 Azure 的情況下檢查核准規則：

```bash
python -m pytest -q
```

## 執行代理程式與呼叫端

1. 在一個終端機中啟動託管代理程式：

   ```bash
   python main.py
   ```

2. 在第二個終端機中 (啟用相同的虛擬環境後)，提出一個
   需要使用核准工具的問題：

   ```bash
   python caller.py "Use the toolbox to answer: what's on my calendar today?"
   ```

3. 當代理程式想要使用需要核准的工具時，呼叫端會顯示該工具的
   名稱與引數，並詢問您是否核准 `Approve this MCP tool call? (y/N):`。請輸入 `n`
   (或按 Enter) ，並確認工具不會執行。再次執行呼叫端
   ，然後輸入 `y` 即可讓工具執行。

如果您將輸入透過管線傳送給呼叫端，或在沒有終端機的情況下執行它，它會拒絕所有
核准要求而不詢問。呼叫端絕不會傳送 `"store": false`,
，因為主機需要儲存的狀態，才能將您的回答與其要求配對。請參閱
[核准是您程式碼的責任](../README.md#approval-is-your-codes-job).

## 清理資源

1. 按 Ctrl+C 停止代理程式，刪除 `.env`，並
   停用並刪除 `.venv` （如果不再需要）。
2. 刪除工具箱及您建立的任何其他資源。完成後請依照
   [清理資源操作](../README.md#clean-up-when-you-finish).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
此文件已使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們努力追求準確性，但請注意自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應視為權威來源。對於關鍵資訊，建議採用專業人工翻譯。我們不對因使用此翻譯所產生的任何誤解或誤譯承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->