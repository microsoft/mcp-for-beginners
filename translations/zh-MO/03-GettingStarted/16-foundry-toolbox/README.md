# 甚麼是 Foundry Toolbox？

**可選 — 需要雲端.** 本課程不屬於免費初學者學習路徑。

**程度:** 中級；可選。 **預計時間:** 15 分鐘完成
實作步驟（假如你已有 toolbox）；若包括
閱讀，則需 30–45 分鐘。 **先決條件:** [建立用戶端](../02-client/README.md),
[檢查及偵錯伺服器](../13-mcp-inspector/README.md)，以及
[Toolkit、Toolbox 與 bridge 的分別](../07-aitk/README.md#toolkit-vs-toolbox-vs-bridge).

**可選路徑:** 完成 [檢查及偵錯伺服器](../13-mcp-inspector/README.md);
之後返回 [學習路徑](../README.md#your-learning-path).

> [!WARNING]
> **需要 Azure (付費資源).** 你需要 Azure 訂閱、一個
> [Microsoft Foundry](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/toolbox-overview)
> 專案及已部署的模型。這些資源在啟用期間可能會產生費用。
> 如果你正在修讀免費初學者學習路徑，請跳過本課程；之後的課程都
> 不會依賴本課程內容。

<!-- Separate callouts. -->

> 本課程以 [MCP 規格 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**託管端點注意事項:** 此目標適用於本課程的本機程式碼及
工具，而非 Microsoft 的託管服務。本課程並未確認託管的 Foundry Toolbox
端點採用哪個 MCP 修訂版本，也沒有
測試該端點是否符合 `2026-07-28`。在依賴任何 `2026-07-28`
行為之前，請查閱
[Foundry Toolbox 文件](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/toolbox-overview)
，以及用戶端實際協商使用的協定版本；
[步驟 3 指令碼](#step-3-list-tools-with-python) 會將其顯示出來。你可以在
[#1334](https://github.com/microsoft/mcp-for-beginners/issues/1334).

## 完成後清理資源

本課程只會讀取 toolbox，因此不會建立資源。如果你為本課程建立了
toolbox 或專案，請在完成後將其刪除，以免繼續
支付費用：

1. 從 shell 清除存取權杖 (請參閱 [步驟 1](#step-1-sign-in-and-get-a-token)):
   `Remove-Item Env:TOKEN` （PowerShell）或 `unset TOKEN` （bash）。
2. 使用以下方式刪除 toolbox：
   [Azure Developer CLI](https://learn.microsoft.com/en-us/azure/developer/azure-developer-cli/install-azd)
   (`azd` 1.25 或更新版本及 `microsoft.foundry` 擴充功能)；或者在 Foundry Toolkit 的 Toolboxes 索引標籤中
   刪除：

   ```bash
   azd ai toolbox list
   azd ai toolbox delete <toolbox-name> --force
   ```

   刪除 toolbox 後，其端點便會停止運作。
3. 如果你只為本課程建立了資源群組，請在 Azure 入口網站中刪除該
   資源群組，或在專案資料夾中執行 `azd down` （該指令會從此資料夾中
   建立的資源群組刪除資源）。 `azd down` 此操作會永久刪除該資源群組中的所有內容，因此請勿在共用或現有
   專案上執行。請參閱
   [清理資源](https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/quickstart-toolbox-agent#clean-up-resources).

## 你將學到甚麼

完成本課程後，你將能夠：

- 說明 Foundry toolbox 是甚麼，以及它可以將哪些類型的工具組合在一起。
- 描述代理如何連線至 toolbox。
- 使用 Microsoft Entra ID 登入，並透過 MCP Inspector 列出 toolbox 的工具
  ，以及使用 Python MCP 用戶端列出工具。
- 說明為何 `require_approval=always` 本身無法阻止工具呼叫。

## Toolkit、Toolbox 和 bridge 是不同的東西

**Foundry Toolkit** 是一個 VS Code 擴充功能。 **Foundry Toolbox** 是 Foundry 專案中的受管理
MCP 端點；本課程探討的就是它。
**MCP bridge** 在 [第 5.13 課](../../05-AdvancedTopics/mcp-foundry-agent-integration/README.md)
中是一種課程模式，你自己的程式碼會將 MCP 工具傳送給代理。請參閱
「 [比較表](../07-aitk/README.md#toolkit-vs-toolbox-vs-bridge) 」和
「 [詞彙表](../../00-Introduction/glossary.md#foundry-toolbox).

## 甚麼是 toolbox？

「 [toolbox](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/toolbox-overview)
」是一組精選工具，Foundry 會透過 **一個相容 MCP 的
端點**. 公開這些工具。你只需在 Foundry 專案中建立一次，任何有權存取的代理或 MCP 用戶端
都可以探索及使用其中的工具。每個工具的認證資料都儲存在專案連線中，
而不是代理程式碼內。

每次變更 toolbox 都會建立一個不可變的 <strong>版本</strong>. 第一個版本
會成為 `default_version`；代理必須先升級至之後的版本，
才會看到該版本。

### Toolbox 可組合的工具類型

根據 [支援的工具清單](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/toolbox-overview#supported-tools),
，一個 toolbox 可以組合以下工具：

- [MCP 伺服器](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/model-context-protocol),
  包括 [由連接器命名空間提供的受管理 MCP 伺服器](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/connectors)
  (<strong>預覽版</strong>)
- [OpenAPI 工具](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/openapi)
- [代理對代理 (A2A) 工具](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/agent-to-agent)
- [網頁搜尋](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/web-search)
- Foundry IQ (Azure AI Search)、程式碼解譯器、檔案搜尋、瀏覽器
  自動化、Fabric IQ、Work IQ 和提醒工具
- [工具搜尋](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/tool-search),
  當中加入 `tool_search` 及 `call_tool` 大型 toolbox 的輔助工具
- [技能](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/skills)
  (<strong>預覽版</strong>)

部分代理工具不能加入 toolbox，包括
[函式呼叫](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/function-calling).
並非所有工具類型都適用於每個地區或每個模型。

## Toolbox 如何連線至代理

Toolbox 是透過 Streamable HTTP 存取的 MCP 伺服器。呼叫端會傳送
Microsoft Entra 承載者權杖，以符合該範圍 `https://ai.azure.com/.default`.

```mermaid
flowchart LR
    A[Hosted agent, LangChain agent, or MCP client] -- "MCP over HTTPS + Entra token" --> T[Foundry toolbox endpoint]
    T --> M[MCP servers]
    T --> O[OpenAPI tools]
    T --> X[A2A agents]
    T --> W[Web search and other built-in tools]
```

*文字替代說明:* 代理或 MCP 用戶端會使用 Entra 權杖，向一個 toolbox 端點傳送 MCP
要求。Toolbox 會使用儲存在專案連線中的認證資料，將每個呼叫轉送至相應的
MCP 伺服器、OpenAPI 工具、A2A 代理或內置工具。
（圖示）

常見的連線方式：

- <strong>託管代理</strong> 使用 Microsoft 維護的
  [Python 和 .NET 整合](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/use-toolbox-hosted-agent)
  (請參閱 [託管代理](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/hosted-agents)).
- **LangChain** 使用 [Foundry Toolbox 搭配 LangChain](https://learn.microsoft.com/en-us/azure/foundry/how-to/develop/langchain-toolbox).
- **任何 MCP 用戶端**, 例如 MCP Inspector，或本
  課程中用來檢查 toolbox 公開哪些工具的 Python 用戶端。

Toolbox 有兩種 [端點模式](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#get-the-toolbox-mcp-endpoint):

| 角色 | 端點 | 用途 |
| --- | --- | --- |
| 使用者 | `{project_endpoint}/toolboxes/{toolbox_name}/mcp?api-version=v1` | 連線代理；始終提供 `default_version` |
| 開發者 | `{project_endpoint}/toolboxes/{toolbox_name}/versions/{version}/mcp?api-version=v1` | 在升級前測試特定版本 |

`{project_endpoint}` 看起來像
`https://<account>.services.ai.azure.com/api/projects/<project>`.

### 工具核准是代理的責任

Toolbox 可以將工具標記為 `require_approval=always`。該端點 **不會
阻止** `tools/call` 呼叫該工具：代理仍可在未經任何人
確認的情況下呼叫工具。代理本身的程式碼必須向使用者顯示工具名稱及
引數，等待使用者同意，然後才發出呼叫。單靠系統提示
並不能強制執行這項要求。請參閱
[強制執行工具核准](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/use-toolbox-hosted-agent#enforce-tool-approval),
、 [將 LLM 加入用戶端](../03-llm-client/README.md),
中的核准指引，以及`yes` 第
[5.13 課](../../05-AdvancedTopics/mcp-foundry-agent-integration/README.md).

中的型別化核准。列出工具不會執行工具。本課程中的範例只會列出工具。

## 開始之前

你需要：

- 一個已有 toolbox 的現有 Foundry 專案。如要建立 toolbox，請按照
  [建立及管理 toolbox](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox)
  或 [toolbox 快速入門指南](https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/quickstart-toolbox-agent).
- 操作。 **Foundry User** 專案角色
  ([先決條件](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#prerequisites)).
- 已登入的 [Azure CLI](https://learn.microsoft.com/en-us/cli/azure/install-azure-cli),
  ，並已透過 `az login` 登入擁有該專案的租用戶。
- 用於 MCP Inspector 的 Node.js 26.14.0 LTS，以及用於 Python 用戶端的 Python 3.13。

### 取得 toolbox 端點

使用 <strong>使用者</strong> 端點。方法如下：

- 在 VS Code 中，選取 Activity Bar 上的 **Foundry Toolkit** 。在
  **My Resources**, 下展開你的專案，然後選取 **Tools**. 在 **Toolboxes**
  索引標籤中，複製 **Endpoint URL** 欄中的值。
- 或者執行 `azd ai toolbox show <toolbox-name>` ，並根據上述的
  使用者端點模式建構 URL。

將其儲存在環境變數中。PowerShell：

```powershell
$env:TOOLBOX_ENDPOINT = "https://<account>.services.ai.azure.com/api/projects/<project>/toolboxes/<toolbox-name>/mcp?api-version=v1"
```

bash：

```bash
export TOOLBOX_ENDPOINT="https://<account>.services.ai.azure.com/api/projects/<project>/toolboxes/<toolbox-name>/mcp?api-version=v1"
```

## 步驟 1：登入並取得權杖

Inspector 需要承載者權杖。取得用於 Foundry 的短效 Entra 權杖，並
將其儲存在環境變數中。切勿將權杖放入 URL。

PowerShell：

```powershell
$env:TOKEN = az account get-access-token --scope https://ai.azure.com/.default --query accessToken -o tsv
```

bash：

```bash
export TOKEN="$(az account get-access-token --scope https://ai.azure.com/.default --query accessToken -o tsv)"
```

> [!CAUTION]
> 請像保護密碼一樣保護權杖。切勿列印、分享或提交權杖。
> 在命令列輸入的權杖可能會留在 shell 歷史記錄或程序
> 清單中，因此請在完成後清除該變數， (請參閱
> [清理資源](#clean-up-when-you-finish)).

## 步驟 2：使用 MCP Inspector 列出工具

使用固定版本的 Inspector CLI，對 toolbox 執行指令。它會傳送 `tools/list` ，並
列印結果。

PowerShell：

```powershell
npx --yes @modelcontextprotocol/inspector@2.18.0 --cli `
  --transport http --server-url "$env:TOOLBOX_ENDPOINT" `
  --header "Authorization: Bearer $env:TOKEN" `
  --method tools/list --format json
```

bash：

```bash
npx --yes @modelcontextprotocol/inspector@2.18.0 --cli \
  --transport http --server-url "$TOOLBOX_ENDPOINT" \
  --header "Authorization: Bearer $TOKEN" \
  --method tools/list --format json
```

結果中的每個工具都有 `name`、 `description`、 `inputSchema`，以及
（對於 toolbox 工具而言） `_meta.tool_configuration.require_approval` 值。
Inspector 列印敏感標頭時會將其遮蓋。如需 Inspector 的其他
選項，請參閱 [檢查及偵錯伺服器](../13-mcp-inspector/README.md).

## 步驟 3：使用 Python 列出工具

此 [`python/list_tools.py`](../../../../03-GettingStarted/16-foundry-toolbox/python/list_tools.py) 指令碼會使用
[`DefaultAzureCredential`](https://learn.microsoft.com/en-us/python/api/overview/azure/identity-readme),
登入，並沿用你的 `az login` 工作階段。它會連線至 toolbox、列出所有
工具，並列印每個工具的名稱、核准設定及說明。它不會
呼叫任何工具，也不會列印權杖。

在 `16-foundry-toolbox/python` 資料夾中：

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1   # bash: source .venv/bin/activate
python -m pip install -r requirements.txt
python list_tools.py
```

指令碼會讀取環境變數中的 `TOOLBOX_ENDPOINT` 。你也可以將
`.env.example` 複製到 `.env` ，然後在該處貼上端點； `.env` 會由
Git 忽略。如果缺少該變數，指令碼會在登入前停止。

指令碼的核心部分會將權杖作為標頭傳送，並要求取得工具：

```python
from mcp import Client
from mcp.client.streamable_http import create_mcp_http_client, streamable_http_client


async def list_tools(endpoint: str, token: str):
    headers = {"Authorization": f"Bearer {token}"}
    async with create_mcp_http_client(headers=headers) as http:
        transport = streamable_http_client(endpoint, http_client=http)
        async with Client(transport, mode="auto") as client:
            result = await client.list_tools()
            return client.protocol_version, result.tools
```

`mode="auto"` 會在伺服器需要時，讓用戶端退回使用較舊的連線交握方式。
指令碼會列印用戶端實際協商使用的協定版本，
讓你知道 toolbox 使用了哪個版本。

輸出範例 (僅供說明；你的工具名稱、版本及說明
會有所不同):

```text
Negotiated protocol version: <version reported by your toolbox>
Found 2 tool(s):
- docs_search [require_approval: never]: Search the product documentation.
- send_email [require_approval: always]: Send an email on the user's behalf.
```

如果代理使用 `send_email` ，代理程式碼便需要在呼叫前徵求
使用者同意。

## 其他語言

Microsoft 目前只維護 **Python 和 .NET** 整合，因此本
課程不會提供 TypeScript、Java 或 Rust 範例。如要從其他語言呼叫 toolbox，
你可以使用一般的 MCP Streamable HTTP 用戶端，取得自己的
Entra 權杖，以供 `https://ai.azure.com/.default`使用，並自行實作託管代理
執行階段合約
([使用 toolbox 搭配託管代理](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/use-toolbox-hosted-agent)).
待能在不使用自訂登入程式碼的情況下展示相關做法後，便會規劃其他語言的
範例。

## 疑難排解

| 症狀 | 檢查項目 |
| --- | --- |
| HTTP 401 | 權杖已過期或使用了錯誤的範圍。請取得新權杖， `https://ai.azure.com/.default`. |
| HTTP 403 | 共有兩項存取檢查：你的身分對 toolbox 的呼叫，以及 toolbox 對各下游工具的呼叫。請先檢查專案、版本及你的角色；另請參閱 [Toolbox 認證](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/tool-authentication#3-connect-the-agent-to-the-toolbox). |
| 沒有工具，或工具數量少於預期 | 請檢查 toolbox 名稱，以及預設版本是否包含所需工具。對於 MCP、A2A 或 OpenAPI 工具，請檢查其連線及權限。內置工具可能仍在佈建中；請稍候幾秒再試。 |
| 新版本的工具未有顯示 | 消費者端點只提供預設版本。 [升級該版本](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#promote-a-version-to-default)，或使用開發者端點測試該版本。 |
| 其他事項 | 跟進 [疑難排解](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#troubleshoot) 及 [診斷探索失敗問題](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#diagnose-discovery-failures)。請勿在支援請求中包含權杖。 |

## 檢查你是否理解

1. 哪一個是受管理的 MCP 端點：Foundry Toolkit 還是 Foundry Toolbox？
   *Foundry Toolbox。Foundry Toolkit 是 VS Code 擴充功能.*
2. 某項工具被標記為 `require_approval=always`。如果沒有人批准，工具箱會否拒絕
   `tools/call` 該工具？ *不會。你的代理程式程式碼必須先向使用者
   徵求批准.*
3. 為甚麼要在代理程式中使用消費者端點？ *它總是提供預設
   版本，因此你可以升級至新版本，而無須更改代理程式程式碼.*

## 總結及下一步

Foundry 工具箱將各類工具置於同一個 MCP 端點之後，並使用 Microsoft Entra ID 登入。
你使用 Inspector 和 Python 列出了其中的工具
但沒有執行任何工具。記得 [清理](#clean-up-when-you-finish),
然後返回 [學習路徑](../README.md#your-learning-path).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們力求準確，但請注意，自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議尋求專業人工翻譯。我們不對因使用本翻譯而引起的任何誤解或曲解承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->