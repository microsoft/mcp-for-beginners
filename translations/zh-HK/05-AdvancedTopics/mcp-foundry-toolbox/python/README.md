# Python 範例：使用 Foundry Toolbox 的託管代理程式

**可選 — 需要雲端.** 此範例屬於
[第 5.18 課](../README.md)，該課不在免費初學者課程範圍內。

> [!WARNING]
> **需要 Azure (付費資源).** 你需要 Azure 訂用帳戶、一個
> 配備 toolbox 的 Microsoft Foundry 專案，以及已部署的模型。這些
> 資源在存在期間可能會產生費用。完成後請按照
> [清理](#clean-up) 操作。

<!-- Separate callouts. -->

> 本課程以 [MCP 規格 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**託管端點注意事項:** 此目標適用於本課程的本機程式碼
和工具，而非託管的 Foundry Toolbox 端點。此範例不會
證明該端點使用哪個 MCP 修訂版本。在依賴任何內容前，請閱讀
[第 5.18 課](../README.md) 之前，請勿依賴任何 `2026-07-28` 行為，並在
追蹤進度。 [#1334](https://github.com/microsoft/mcp-for-beginners/issues/1334).

## 內容概覽

| 檔案 | 用途 |
| --- | --- |
| [`main.py`](../../../../../05-AdvancedTopics/mcp-foundry-toolbox/python/main.py) | 使用 `http://localhost:8088`的託管代理程式。從具有工具的 toolbox 取得工具 `FoundryToolbox`. |
| [`caller.py`](../../../../../05-AdvancedTopics/mcp-foundry-toolbox/python/caller.py) | 向代理程式發送問題，並在執行任何需要核准的工具前先詢問你。 |
| [`approval.py`](../../../../../05-AdvancedTopics/mcp-foundry-toolbox/python/approval.py) | 核准檢查：只使用標準程式庫，因此容易測試。 |
| [`tests/test_approval.py`](../../../../../05-AdvancedTopics/mcp-foundry-toolbox/python/tests/test_approval.py) | 核准檢查的離線測試。不需要 Azure。 |
| [`.env.example`](../../../../../05-AdvancedTopics/mcp-foundry-toolbox/python/.env.example) | 設定範本。複製到 `.env`；切勿提交 `.env`. |

## 先決條件

- Python 3.13 或更新版本。
- Azure 訂用帳戶、Foundry 專案、已部署的聊天模型，以及一個
  toolbox。若要示範核准，請將一個 toolbox 工具標記為
  `require_approval=always`。請參閱
  [取得 toolbox 端點](../../../03-GettingStarted/16-foundry-toolbox/README.md#get-the-toolbox-endpoint).
- 使用 [Azure CLI](https://learn.microsoft.com/en-us/cli/azure/install-azure-cli)
  登入 `az login`，並可存取該專案。

## 設定

請在此 `python` 資料夾中執行以下命令：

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
- `TOOLBOX_NAME`：你的 toolbox 名稱。代理程式會沿用 toolbox 的預設
  版本。
- 可選 `TOOLBOX_ENDPOINT`：將其設定為有版本的端點
  (`.../toolboxes/<name>/versions/<version>/mcp?api-version=v1`) 以固定一個
  版本。其優先次序高於 `TOOLBOX_NAME`.

## 執行離線測試

這些測試會在不使用 Azure 的情況下檢查核准規則：

```bash
python -m pytest -q
```

## 執行代理程式和呼叫端

1. 在一個終端機中啟動託管代理程式：

   ```bash
   python main.py
   ```

2. 在第二個終端機中 (並啟用相同的虛擬環境)，提出一個
   需要使用你的核准工具的問題：

   ```bash
   python caller.py "Use the toolbox to answer: what's on my calendar today?"
   ```

3. 當代理程式想要使用需要核准的工具時，呼叫端會顯示工具
   名稱和引數，並詢問你 `Approve this MCP tool call? (y/N):`。輸入 `n`
   (或按 Enter) 並確認該工具不會執行。再次執行呼叫端
   ，然後輸入 `y` 以允許它執行。

如果你將輸入資料傳送至呼叫端，或在沒有終端機的情況下執行它，它會拒絕所有
核准要求而不作詢問。呼叫端不會傳送 `"store": false`,
，因為主機需要已儲存的狀態，才能將你的回答與其要求配對。請參閱
[核准由你的程式碼負責](../README.md#approval-is-your-codes-job).

## 清理

1. 使用 Ctrl+C 停止代理程式、刪除 `.env`，以及
   停用並刪除 `.venv` （如不再需要）。
2. 刪除 toolbox 及你建立的任何其他資源。完成後請按照
   [完成後清理](../README.md#clean-up-when-you-finish).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件由 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻譯而成。雖然我們致力於確保準確性，但請注意，機器自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議進行專業人工翻譯。我們不對因使用本翻譯而產生的任何誤解或誤釋承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->