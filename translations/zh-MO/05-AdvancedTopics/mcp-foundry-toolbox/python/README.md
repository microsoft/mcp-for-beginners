# Python 範例：使用 Foundry Toolbox 的託管代理程式

**選擇性－需要雲端.** 此範例屬於
[第 5.18 課](../README.md)，不屬於免費初學者課程。

> [!WARNING]
> **需要 Azure (付費資源).** 你需要 Azure 訂閱、一個
> 配備 toolbox 的 Microsoft Foundry 專案，以及已部署的模型。這些
> 資源在存在期間可能會產生費用。完成後請按照
> [清理](#clean-up) 操作。

<!-- Separate callouts. -->

> 本課程以 [MCP 規格 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**託管端點注意事項:** 這個目標適用於本課程的本機程式碼
及工具，而不適用於託管的 Foundry Toolbox 端點。本範例不會
說明該端點使用哪個 MCP 修訂版本。請先閱讀
[第 5.18 課](../README.md) 中的注意事項，再依賴任何 `2026-07-28` 行為，並在
中追蹤進度。 [#1334](https://github.com/microsoft/mcp-for-beginners/issues/1334).

## 本範例內容

| 檔案 | 用途 |
| --- | --- |
| [`main.py`](../../../../../05-AdvancedTopics/mcp-foundry-toolbox/python/main.py) | 託管代理程式的程式碼位於 `http://localhost:8088`。其工具來自包含 `FoundryToolbox`. |
| [`caller.py`](../../../../../05-AdvancedTopics/mcp-foundry-toolbox/python/caller.py) | 向代理程式提出問題，並在執行任何需要核准的工具前詢問你。 |
| [`approval.py`](../../../../../05-AdvancedTopics/mcp-foundry-toolbox/python/approval.py) | 核准檢查：只使用標準程式庫，因此容易測試。 |
| [`tests/test_approval.py`](../../../../../05-AdvancedTopics/mcp-foundry-toolbox/python/tests/test_approval.py) | 離線測試核准檢查。不需要 Azure。 |
| [`.env.example`](../../../../../05-AdvancedTopics/mcp-foundry-toolbox/python/.env.example) | 設定範本。將它複製到 `.env`；切勿提交 `.env`. |

## 前置條件

- Python 3.13 或更新版本。
- Azure 訂閱、Foundry 專案、已部署的聊天模型，以及一個
  toolbox。若要示範核准流程，請將一個 toolbox 工具標記為
  `require_approval=always`。請參閱
  [取得 toolbox 端點](../../../03-GettingStarted/16-foundry-toolbox/README.md#get-the-toolbox-endpoint).
- 已登入的 [Azure CLI](https://learn.microsoft.com/en-us/cli/azure/install-azure-cli)
  ，並已使用 `az login`登入，且可存取該專案。

## 設定

從此 `python` 資料夾執行以下指令：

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
- `TOOLBOX_NAME`：你的 toolbox 名稱。代理程式會遵循 toolbox 的預設
  版本。
- 選擇性 `TOOLBOX_ENDPOINT`：將其設為有版本的端點
  (`.../toolboxes/<name>/versions/<version>/mcp?api-version=v1`) 以固定一個
  版本。它的優先級高於 `TOOLBOX_NAME`.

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
   名稱和引數，並詢問 `Approve this MCP tool call? (y/N):`。輸入 `n`
   (或按 Enter 鍵) 並確認該工具不會執行。再次執行呼叫端
   然後輸入 `y` 以允許其執行。

如果你將輸入透過管道傳送至呼叫端，或在沒有終端機的情況下執行它，呼叫端會拒絕每一項
核准要求而不作詢問。呼叫端絕不會傳送 `"store": false`,
，因為主機需要已儲存的狀態，才能將你的回答配對到其要求。請參閱
[核准由你的程式碼負責](../README.md#approval-is-your-codes-job).

## 清理

1. 按 Ctrl+C 停止代理程式，刪除 `.env`，並
   停用並刪除 `.venv` ，如果你不再需要它。
2. 刪除 toolbox 和你建立的任何其他資源。完成後請按照
   [清理](../README.md#clean-up-when-you-finish).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們力求準確，但請注意，自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議尋求專業人工翻譯。我們不對因使用本翻譯而引起的任何誤解或曲解承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->