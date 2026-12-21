# 甚麼是 Foundry Toolbox？

**選修 – 需要雲端.** 本課不屬於免費初學者學習路徑。

**程度:** 中級；選修。 **預計時間:** 如果你已有工具箱，實作步驟需時 15 分鐘；連同
閱讀內容則需時 30–45 分鐘
。 **先修課程:** [建立用戶端](../02-client/README.md),
[檢查及偵錯伺服器](../13-mcp-inspector/README.md)，以及
[Toolkit、Toolbox 與 bridge 的分別](../07-aitk/README.md#toolkit-vs-toolbox-vs-bridge).

**選修路徑:** 完成 [檢查及偵錯伺服器](../13-mcp-inspector/README.md);
後，返回 [學習路徑](../README.md#your-learning-path).

> [!WARNING]
> **需要 Azure (付費資源).** 你需要 Azure 訂閱、
> [Microsoft Foundry](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/toolbox-overview)
> 專案、已建立工具箱，以及已部署的模型。這些資源在存在期間可能會產生費用。
> 如果你正在修讀免費初學者學習路徑，請略過本課；課程其後的內容都不會依賴
> 本課。

<!-- Separate callouts. -->

> 本課以 [MCP 規格 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**託管端點注意事項:** 上述目標適用於本課的本機程式碼及
工具，而不適用於 Microsoft 的託管服務。本課不會確認託管的 Foundry Toolbox 端點使用哪個 MCP
修訂版本，而且本課並未
使用 `2026-07-28`測試該端點。在依賴任何 `2026-07-28`
行為之前，請查閱
[Foundry Toolbox 文件](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/toolbox-overview)
，以及你的用戶端實際協商使用的通訊協定版本；
[第 3 步指令碼](#step-3-list-tools-with-python) 會列印該版本。在
[#1334](https://github.com/microsoft/mcp-for-beginners/issues/1334).

## 完成後清理資源

本課只會讀取工具箱，因此不會建立資源。如果你為本課建立了工具箱或專案，請在完成後刪除，以便
停止支付相關費用：
清除殼層中的存取權杖

1. 清除殼層中的存取權杖 (請參閱 [第 1 步](#step-1-sign-in-and-get-a-token)):
   `Remove-Item Env:TOKEN` （PowerShell），或 `unset TOKEN` （bash）。
2. 使用以下工具刪除工具箱：
   [Azure Developer CLI](https://learn.microsoft.com/en-us/azure/developer/azure-developer-cli/install-azd)
   (`azd` 1.25 或更新版本，並安裝 `microsoft.foundry` 擴充功能)；你亦可在 Foundry Toolkit 的 Toolboxes 索引標籤中
   刪除：

   ```bash
   azd ai toolbox list
   azd ai toolbox delete <toolbox-name> --force
   ```

   刪除工具箱後，其端點便會停止運作。
3. 如果你只為本課建立了資源群組，請在 Azure 入口網站中刪除該資源
   群組，或在建立它的專案資料夾中執行 `azd down` 。
   此操作 `azd down` 會永久刪除該資源群組中的所有內容，因此切勿對共用或現有專案執行。請參閱
   清理資源
   [清理資源](https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/quickstart-toolbox-agent#clean-up-resources).

## 你將學到的內容

完成本課後，你將能夠：

- 解釋 Foundry 工具箱是甚麼，以及它可以整合哪些工具類型。
- 描述代理如何連線至工具箱。
- 使用 Microsoft Entra ID 登入，並透過 MCP Inspector
  及 Python MCP 用戶端列出工具箱中的工具。
- 解釋為甚麼 `require_approval=always` 本身無法停止工具呼叫。

## Toolkit、Toolbox 與 bridge 是不同的項目

**Foundry Toolkit** 是 VS Code 擴充功能。 **Foundry Toolbox** 是 Foundry 專案中的託管
MCP 端點；本課介紹的就是它。
**MCP bridge** 是 [第 5.13 課](../../05-AdvancedTopics/mcp-foundry-agent-integration/README.md)
中的課程模式，讓你自己的程式碼將 MCP 工具傳遞給代理。請參閱
比較表 [比較表](../07-aitk/README.md#toolkit-vs-toolbox-vs-bridge) 及
詞彙表 [詞彙表](../../00-Introduction/glossary.md#foundry-toolbox).

## 甚麼是工具箱？

工具箱 [工具箱](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/toolbox-overview)
是 Foundry 透過 **一個相容 MCP 的
端點**. 提供的一組精選工具。你只需在 Foundry 專案中建立一次，任何具備存取權的代理或 MCP 用戶端都可以探索及使用其中的工具。每個工具的認證資料都儲存在專案連線中，而非代理程式碼內。
每次變更工具箱都會建立不可變的
版本

第一個版本 <strong>第一個版本</strong>. 會成為
；之後的版本必須先升級，代理才會 `default_version`看到它們。
看到它們。

### 工具箱可整合的工具類型

根據 [支援的工具清單](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/toolbox-overview#supported-tools),
一個工具箱可以整合：

- [MCP 伺服器](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/model-context-protocol),
  包括 [由連接器命名空間提供支援的託管 MCP 伺服器](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/connectors)
  (<strong>預覽</strong>)
- [OpenAPI 工具](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/openapi)
- [代理對代理 (A2A) 工具](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/agent-to-agent)
- [網絡搜尋](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/web-search)
- Foundry IQ (Azure AI Search)、程式碼解譯器、檔案搜尋、瀏覽器
  自動化、Fabric IQ、Work IQ 和提醒工具
- [工具搜尋](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/tool-search),
  其中加入 `tool_search` 及 `call_tool` 適用於大型工具箱的輔助工具
- [技能](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/skills)
  (<strong>預覽</strong>)

部分代理工具無法加入工具箱，包括
[函式呼叫](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/function-calling).
並非所有工具類型都適用於每個地區或每個模型。

## 工具箱如何連線至代理

工具箱是透過 Streamable HTTP 存取的 MCP 伺服器。呼叫端會傳送
Microsoft Entra bearer 權杖，以取得指定範圍 `https://ai.azure.com/.default`.

```mermaid
flowchart LR
    A[Hosted agent, LangChain agent, or MCP client] -- "MCP over HTTPS + Entra token" --> T[Foundry toolbox endpoint]
    T --> M[MCP servers]
    T --> O[OpenAPI tools]
    T --> X[A2A agents]
    T --> W[Web search and other built-in tools]
```

*文字替代說明:* 代理或 MCP 用戶端會使用 Entra
權杖，向單一工具箱端點傳送 MCP 要求。工具箱會使用儲存在專案連線中的認證資料，將每個呼叫轉送至相應的
MCP 伺服器、OpenAPI 工具、A2A 代理或內建工具。
本課中常見的連線方式：

常見的連線方式：

- <strong>託管代理</strong> 搭配 Microsoft 維護的
  [Python 和 .NET 整合](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/use-toolbox-hosted-agent)
  (請參閱 [託管代理](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/hosted-agents)).
- **LangChain** 搭配 [透過 LangChain 使用 Foundry Toolbox](https://learn.microsoft.com/en-us/azure/foundry/how-to/develop/langchain-toolbox).
- **任何 MCP 用戶端**, 例如 MCP Inspector 或本
  課中的 Python 用戶端，用於檢查工具箱提供哪些工具。

工具箱有兩種 [端點模式](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#get-the-toolbox-mcp-endpoint):

| 角色 | 端點 | 用途 |
| --- | --- | --- |
| 使用者 | `{project_endpoint}/toolboxes/{toolbox_name}/mcp?api-version=v1` | 連線代理；一律提供 `default_version` |
| 開發人員 | `{project_endpoint}/toolboxes/{toolbox_name}/versions/{version}/mcp?api-version=v1` | 在升級前測試特定版本 |

`{project_endpoint}` 格式如下
`https://<account>.services.ai.azure.com/api/projects/<project>`.

### 是否批准由你的代理負責

工具箱可以將某個工具標記為 `require_approval=always`。端點 **不會
阻止** `tools/call` 呼叫該工具：代理仍可在無人
確認的情況下呼叫。代理程式碼必須向使用者顯示工具名稱及引數，等候使用者確認後才進行呼叫。單靠系統提示
無法強制執行此要求。請參閱
強制執行工具批准
[強制執行工具批准](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/use-toolbox-hosted-agent#enforce-tool-approval),
《 [在用戶端加入 LLM](../03-llm-client/README.md),
》中的批准指引，以及`yes` 《
[第 5.13 課](../../05-AdvancedTopics/mcp-foundry-agent-integration/README.md).

》中的具型別批准。列出工具不會執行它們。本課的範例只會列出工具。

## 開始之前

你需要：

- 現有且已建立工具箱的 Foundry 專案。如要建立工具箱，請按照
  [建立及管理工具箱](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox)
  或 [工具箱快速入門](https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/quickstart-toolbox-agent).
- 專案中的 **Foundry User** 角色
  ([先決條件](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#prerequisites)).
- 已登入的 [Azure CLI](https://learn.microsoft.com/en-us/cli/azure/install-azure-cli),
  ，並且 `az login` 登入擁有該專案的租用戶。
- 用於 MCP Inspector 的 Node.js 26.14.0 LTS，以及用於 Python 用戶端的 Python 3.13。

### 取得工具箱端點

使用 <strong>使用者</strong> 端點。以下任選其一：

- 在 VS Code 中，選取活動列中的 **Foundry Toolkit** 。在
  <strong>我的資源</strong>, 下展開你的專案，然後選取 <strong>工具</strong>. 在 **Toolboxes**
  索引標籤中，複製 **Endpoint URL** 欄中的值。
- 或者執行 `azd ai toolbox show <toolbox-name>` ，並按照上方的
  使用者模式

建構 URL。將它儲存在環境變數中。PowerShell：

```powershell
$env:TOOLBOX_ENDPOINT = "https://<account>.services.ai.azure.com/api/projects/<project>/toolboxes/<toolbox-name>/mcp?api-version=v1"
```

bash：

```bash
export TOOLBOX_ENDPOINT="https://<account>.services.ai.azure.com/api/projects/<project>/toolboxes/<toolbox-name>/mcp?api-version=v1"
```

## 步驟 1：登入並取得權杖

Inspector 需要 bearer 權杖。取得有效期較短、適用於 Foundry 的 Entra 權杖，並
將它儲存在環境變數中。切勿將權杖放入 URL。

PowerShell：

```powershell
$env:TOKEN = az account get-access-token --scope https://ai.azure.com/.default --query accessToken -o tsv
```

bash：

```bash
export TOKEN="$(az account get-access-token --scope https://ai.azure.com/.default --query accessToken -o tsv)"
```

> [!CAUTION]
> 請將權杖視同密碼。切勿列印、分享或提交權杖。
> 在命令列中輸入的權杖可能會留在殼層歷史記錄或處理程序
> 清單中，因此完成後請清除變數 (（請參閱
> [清理資源](#clean-up-when-you-finish)).

## 步驟 2：使用 MCP Inspector 列出工具

使用釘選版本的 Inspector CLI，對工具箱執行指令。它會傳送 `tools/list` 並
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

結果中的每個工具都有 `name`、 `description`、 `inputSchema`以及
；工具箱工具還有 `_meta.tool_configuration.require_approval` 值。
Inspector 列印標頭時會隱去敏感內容。如需更多 Inspector
選項，請參閱 [檢查及偵錯伺服器](../13-mcp-inspector/README.md).

## 步驟 3：使用 Python 列出工具

此 [`python/list_tools.py`](../../../../03-GettingStarted/16-foundry-toolbox/python/list_tools.py) 指令碼會使用
[`DefaultAzureCredential`](https://learn.microsoft.com/en-us/python/api/overview/azure/identity-readme),
登入，並重用你的 `az login` 工作階段。它會連線至工具箱、列出所有
工具，並列印每個工具的名稱、批准設定及描述。它不會
呼叫任何工具，也不會列印權杖。

在 `16-foundry-toolbox/python` 資料夾中：

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1   # bash: source .venv/bin/activate
python -m pip install -r requirements.txt
python list_tools.py
```

指令碼會讀取環境變數中的 `TOOLBOX_ENDPOINT` 。你也可以改為將
`.env.example` 複製到 `.env` ，並在其中貼上端點； `.env` 會被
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

`mode="auto"` 讓用戶端在伺服器需要時，改用較舊的連線交握方式。指令碼會列印用戶端實際
協商使用的通訊協定版本，讓你查看工具箱使用的版本。
讓你查看工具箱使用的版本。

輸出範例 (僅供示例；你的工具名稱、版本及描述
會有所不同):

```text
Negotiated protocol version: <version reported by your toolbox>
Found 2 tool(s):
- docs_search [require_approval: never]: Search the product documentation.
- send_email [require_approval: always]: Send an email on the user's behalf.
```

如果代理使用了 `send_email` ，代理程式碼就必須在呼叫前徵求
使用者同意。

## 其他程式語言

Microsoft 只維護工具箱的 **Python 和 .NET** 整合，因此本
課不提供 TypeScript、Java 或 Rust 範例。如要從其他語言呼叫工具箱，你需要使用一般的 MCP Streamable HTTP 用戶端，取得自己的
Entra 權杖，以供
使用 `https://ai.azure.com/.default`，並自行實作託管代理
執行階段合約
([使用工具箱搭配託管代理](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/use-toolbox-hosted-agent)).
待我們能在無需自訂登入程式碼的情況下示範後，便會規劃其他語言的範例。
規劃其他語言的範例。

## 疑難排解

| 症狀 | 檢查項目 |
| --- | --- |
| HTTP 401 | 權杖已過期或使用了錯誤的範圍。請取得新的權杖，以供 `https://ai.azure.com/.default`. |
| HTTP 403 | 有兩項存取檢查：你的身分呼叫工具箱，以及工具箱呼叫各個下游工具。請先檢查專案、版本及你的角色；另請參閱 [工具箱驗證](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/tool-authentication#3-connect-the-agent-to-the-toolbox). |
| 沒有工具，或工具數量少於預期 | 請檢查工具箱名稱，以及預設版本是否包含所需工具。對於 MCP、A2A 或 OpenAPI 工具，請檢查其連線及權限。內建工具可能仍在佈建中；請稍等幾秒再重試。 |
| 新版本中的工具沒有顯示 | 消費者端點只會提供預設版本。 [提升此版本](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#promote-a-version-to-default)，或使用開發者端點測試。 |
| 其他事項 | 遵循 [疑難排解](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#troubleshoot) 及 [診斷探索失敗](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#diagnose-discovery-failures)。切勿在支援請求中包含權杖。 |

## 檢查你是否理解

1. 哪個是受管理的 MCP 端點：Foundry Toolkit 還是 Foundry Toolbox？
   *Foundry Toolbox。Foundry Toolkit 是 VS Code 擴充功能.*
2. 某項工具被標記為 `require_approval=always`。工具箱會拒絕
   `tools/call` 未經任何人核准的項目嗎？ *不會。代理程式的程式碼必須先詢問使用者
   才行.*
3. 為甚麼要在代理程式中使用消費者端點？ *它總是提供預設
   版本，因此你可以提升新版本，而無需變更代理程式程式碼.*

## 摘要及下一步

Foundry Toolbox 將多種類型的工具集中在同一個 MCP 端點後方，並使用
Microsoft Entra ID 登入。你使用 Inspector 和 Python 列出其工具
而沒有執行任何工具。記得 [清理](#clean-up-when-you-finish),
然後返回 [學習路徑](../README.md#your-learning-path).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們力求準確，但請注意，自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議尋求專業人工翻譯。我們不對因使用本翻譯而引起的任何誤解或曲解承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->