# 甚麼是 Foundry Toolbox？

**選修－需要雲端.** 本課不屬於免費初學者學習路徑。

**程度:** 中級；選修。 **預計時間:** 如果你已有 toolbox，實作步驟需時 15 分鐘；
連同閱讀則需時 30 至 45 分鐘
。 **先修課程:** [建立用戶端](../02-client/README.md),
[檢查及偵錯伺服器](../13-mcp-inspector/README.md)，以及
[Toolkit、Toolbox 與 bridge](../07-aitk/README.md#toolkit-vs-toolbox-vs-bridge).

**選修路徑:** 完成 [檢查及偵錯伺服器](../13-mcp-inspector/README.md);
之後返回 [學習路徑](../README.md#your-learning-path).

> [!WARNING]
> **需要 Azure (付費資源).** 你需要 Azure 訂閱、
> [Microsoft Foundry](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/toolbox-overview)
> 專案、內含 toolbox，以及已部署的模型。這些資源在存在期間可能會產生費用
> 。如果你正在修讀免費初學者學習路徑，請跳過本課；課程後續內容均不依賴本課。
> 課程後續內容均不依賴本課。

<!-- Separate callouts. -->

> 本課以 [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**託管端點注意事項:** 上述目標適用於本課的本機程式碼及
工具，而非 Microsoft 的託管服務。本課不會確認託管 Foundry Toolbox 端點所使用的 MCP
修訂版本，而且課程亦未有
使用 `2026-07-28`測試該端點。依賴任何 `2026-07-28`
行為之前，請先查閱
[Foundry Toolbox 文件](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/toolbox-overview)
，以及用戶端實際協商的通訊協定版本；
[Step 3 指令碼](#step-3-list-tools-with-python) 會列印版本。請在
[#1334](https://github.com/microsoft/mcp-for-beginners/issues/1334).

## 完成後清理

本課只會讀取 toolbox 的內容，因此不會建立資源。如果你專為本課建立了 toolbox 或專案，請在完成後將其刪除，以免
繼續付費：
清除 shell 中的存取權杖

1. 如需指引，請參閱 (「 [Step 1](#step-1-sign-in-and-get-a-token)):
   `Remove-Item Env:TOKEN` 」（PowerShell），或 `unset TOKEN` （bash）。
2. 使用
   [Azure Developer CLI](https://learn.microsoft.com/en-us/azure/developer/azure-developer-cli/install-azd)
   (`azd` 1.25 或更新版本及 `microsoft.foundry` 擴充功能)刪除 toolbox，或
   在 Foundry Toolkit 的 Toolboxes 索引標籤中刪除：

   ```bash
   azd ai toolbox list
   azd ai toolbox delete <toolbox-name> --force
   ```

   刪除 toolbox 後，其端點便會停止運作。
3. 如果你只為本課建立了資源群組，請在 Azure 入口網站中刪除該資源群組，或在建立它的專案資料夾中執行
   。 `azd down` 此命令會永久刪除該資源群組中的所有內容，因此請勿對共用或現有的專案執行。請參閱
   清理資源 `azd down` 你將會學到甚麼
   完成本課後，你將能夠：
   [解釋 Foundry toolbox 是甚麼，以及它可以組合哪些工具類型。](https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/quickstart-toolbox-agent#clean-up-resources).

## 說明代理程式如何連接至 toolbox。

使用 Microsoft Entra ID 登入，並透過 MCP Inspector 和 Python MCP 用戶端列出 toolbox 的工具。

- 解釋為何
- 本身不會停止工具呼叫。
- Toolkit、Toolbox 和 bridge 是不同的東西
  Foundry Toolkit
- 是 VS Code 擴充功能。 `require_approval=always` Foundry Toolbox

## 是 Foundry 專案中的託管

**MCP 端點；本課介紹的就是它。** MCP bridge <strong>則是</strong> 課程 5.13
中的一種課程模式，你自己的程式碼會將 MCP 工具傳遞給代理程式。請參閱
<strong>比較表</strong> 及 [詞彙表](../../05-AdvancedTopics/mcp-foundry-agent-integration/README.md)
甚麼是 toolbox？
「 [toolbox](../07-aitk/README.md#toolkit-vs-toolbox-vs-bridge) 」
是一組精選工具，Foundry 會透過 [一個相容 MCP 的](../../00-Introduction/glossary.md#foundry-toolbox).

## 端點

公開這些工具。你只需在 Foundry 專案中建立一次，任何具有存取權的代理程式或 MCP 用戶端， [都可以探索並使用其中的工具。每項工具的認證資料都儲存在專案連線中，而非代理程式的程式碼內。](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/toolbox-overview)
每次變更 toolbox 都會建立一個不可變的 **版本
。第一個版本**. 會成為
；後續版本必須先升級，代理程式
才會看到。

Toolbox 可組合的工具類型 <strong>根據</strong>. 支援的工具清單
，一個 toolbox 可以組合： `default_version`MCP 伺服器
包括

### 由連接器命名空間提供的託管 MCP 伺服器

預覽 [OpenAPI 工具](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/toolbox-overview#supported-tools),
Agent-to-agent

- [A2A](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/model-context-protocol),
  工具 [網頁搜尋](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/connectors)
  (**Foundry IQ**)
- [Azure AI Search](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/openapi)
- [、程式碼解譯器、檔案搜尋、瀏覽器自動化、Fabric IQ、Work IQ 和提醒工具 (工具搜尋) 可加入](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/agent-to-agent)
- [大型 toolbox 的輔助工具](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/web-search)
- Skills (預覽)部分代理程式工具不能放入 toolbox，包括
  函式呼叫
- [並非每種工具類型都適用於所有區域或所有模型。](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/tool-search),
  Toolbox 如何連接至代理程式 `tool_search` toolbox 是透過 Streamable HTTP 存取的 MCP 伺服器。呼叫端會傳送 `call_tool` Microsoft Entra bearer 權杖作為 scope
- [文字替代說明](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/skills)
  (**代理程式或 MCP 用戶端會使用 Entra 權杖，向一個 toolbox 端點傳送 MCP 要求。toolbox 會使用專案連線中儲存的認證資料，將每個呼叫轉送至相應的 MCP 伺服器、OpenAPI 工具、A2A 代理程式或內置工具。**)

常見的連接方式：
[託管代理程式](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/function-calling).
透過 Microsoft 維護的

## Python 和 .NET 整合

（請參閱
託管代理程式 `https://ai.azure.com/.default`.

```mermaid
flowchart LR
    A[Hosted agent, LangChain agent, or MCP client] -- "MCP over HTTPS + Entra token" --> T[Foundry toolbox endpoint]
    T --> M[MCP servers]
    T --> O[OpenAPI tools]
    T --> X[A2A agents]
    T --> W[Web search and other built-in tools]
```

*）。:* LangChain
配合
使用 Foundry Toolbox 與 LangChain
任何 MCP 用戶端

例如 MCP Inspector，或本課中的 Python 用戶端，可用來檢查 toolbox 公開了哪些工具。

- **toolbox 有兩種** 端點模式
  [用途](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/use-toolbox-hosted-agent)
  (端點 [用來](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/hosted-agents)).
- <strong>消費端</strong> 連接代理程式；一律提供 [開發人員](https://learn.microsoft.com/en-us/azure/foundry/how-to/develop/langchain-toolbox).
- <strong>在升級前測試特定版本</strong>, 格式如下
  代理程式需要負責批准

toolbox 可以將工具標記為 [。端點](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#get-the-toolbox-mcp-endpoint):

| 不會 | 阻止 | 呼叫該工具：代理程式仍可在無人詢問的情況下呼叫它。代理程式本身的程式碼必須向使用者顯示工具名稱和引數，等待使用者同意，然後才進行呼叫。單靠系統提示並不能強制執行此要求。請參閱 |
| --- | --- | --- |
| 強制執行工具批准 | `{project_endpoint}/toolboxes/{toolbox_name}/mcp?api-version=v1` | 、 `default_version` |
| 在用戶端加入 LLM | `{project_endpoint}/toolboxes/{toolbox_name}/versions/{version}/mcp?api-version=v1` | 中的批准指引，以及 |

`{project_endpoint}` 課程 5.13
`https://<account>.services.ai.azure.com/api/projects/<project>`.

### 中的型別化批准。

列出工具並不會執行它們。本課中的範例只會列出工具。 `require_approval=always`開始之前 **你需要：
已有 toolbox 的現有 Foundry 專案。若要建立 toolbox，請按照** `tools/call` 建立及管理 toolbox
或
toolbox 快速入門
的指示。
[專案中的](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/use-toolbox-hosted-agent#enforce-tool-approval),
Foundry User [角色](../03-llm-client/README.md),
先決條件`yes` 已登入的
[Azure CLI](../../05-AdvancedTopics/mcp-foundry-agent-integration/README.md).

，而且已登入擁有該專案的租用戶。

## 供 MCP Inspector 使用的 Node.js 26.14.0 LTS，以及供 Python 用戶端使用的 Python 3.13。

取得 toolbox 端點

- 使用
  [消費端](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox)
  端點。方法如下： [在 VS Code 中，選取 Activity Bar 上的](https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/quickstart-toolbox-agent).
- Foundry Toolkit **。在** My Resources
  ([之下，展開你的專案，然後展開](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#prerequisites)).
- Tools [索引標籤。](https://learn.microsoft.com/en-us/cli/azure/install-azure-cli),
  在 `az login` Toolboxes
- 索引標籤中，複製

### Endpoint URL

欄中的值。 <strong>或者執行</strong> ，再按照上面的消費端模式組成 URL。

- 將它儲存在環境變數中。PowerShell： **bash：** 步驟 1：登入並取得權杖
  **Inspector 需要 bearer 權杖。取得適用於 Foundry 的短效 Entra 權杖，並將它**, 儲存在環境變數中。切勿將權杖放入 URL。 **PowerShell：**. bash： **請像保護密碼一樣保護權杖。不要列印、分享或提交權杖。**
  在命令列輸入的權杖可能會留在 shell 歷程記錄或處理程序清單中，因此完成後請清除變數 **（請參閱** 清理
- ）。 `azd ai toolbox show <toolbox-name>` 步驟 2：使用 MCP Inspector 列出工具
  使用固定版本的 Inspector CLI，對 toolbox 執行命令。它會傳送

，並

```powershell
$env:TOOLBOX_ENDPOINT = "https://<account>.services.ai.azure.com/api/projects/<project>/toolboxes/<toolbox-name>/mcp?api-version=v1"
```

列印結果。

```bash
export TOOLBOX_ENDPOINT="https://<account>.services.ai.azure.com/api/projects/<project>/toolboxes/<toolbox-name>/mcp?api-version=v1"
```

## PowerShell：

bash：
結果中的每項工具都會有

、

```powershell
$env:TOKEN = az account get-access-token --scope https://ai.azure.com/.default --query accessToken -o tsv
```

、

```bash
export TOKEN="$(az account get-access-token --scope https://ai.azure.com/.default --query accessToken -o tsv)"
```

> [!CAUTION]
> ，以及
> ；對於 toolbox 工具，還會有
> 值。 (Inspector 列印敏感標頭時會將其遮蔽。如需更多 Inspector
> [選項，請參閱](#clean-up-when-you-finish)).

## 檢查及偵錯伺服器

。 `tools/list` 步驟 3：使用 Python 列出工具
此

指令碼會使用

```powershell
npx --yes @modelcontextprotocol/inspector@2.18.0 --cli `
  --transport http --server-url "$env:TOOLBOX_ENDPOINT" `
  --header "Authorization: Bearer $env:TOKEN" `
  --method tools/list --format json
```

登入，並重用你的

```bash
npx --yes @modelcontextprotocol/inspector@2.18.0 --cli \
  --transport http --server-url "$TOOLBOX_ENDPOINT" \
  --header "Authorization: Bearer $TOKEN" \
  --method tools/list --format json
```

工作階段。它會連接至 toolbox，列出所有 `name`工具，並列印每項工具的名稱、批准設定和描述。它不會呼叫任何工具，也不會列印權杖。 `description`在 `inputSchema`資料夾中：
指令碼會從環境讀取 `_meta.tool_configuration.require_approval` 。你也可以改為複製
至
，並在該處貼上端點； [會由](../13-mcp-inspector/README.md).

## Git 忽略。如果缺少該變數，指令碼會在登入前停止。

指令碼的核心部分會將權杖作為標頭傳送，並要求取得工具： [`python/list_tools.py`](../../../../03-GettingStarted/16-foundry-toolbox/python/list_tools.py) 讓用戶端在伺服器需要時，改用較舊的連線交握方式。指令碼會列印用戶端實際協商的通訊協定版本，讓你查看 toolbox 使用的版本。
[`DefaultAzureCredential`](https://learn.microsoft.com/en-us/python/api/overview/azure/identity-readme),
輸出範例 `az login` 僅供說明；你的工具名稱、版本和描述
會有所不同
如果代理程式使用

，代理程式的程式碼便需要在呼叫前徵求使用者同意。 `16-foundry-toolbox/python` 其他程式語言

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1   # bash: source .venv/bin/activate
python -m pip install -r requirements.txt
python list_tools.py
```

Microsoft 目前只為 `TOOLBOX_ENDPOINT` Python 和 .NET
`.env.example` 維護 toolbox 整合，因此本 `.env` 課不包含 TypeScript、Java 或 Rust 範例。若要從其他程式語言呼叫 toolbox，你需要使用一般的 MCP Streamable HTTP 用戶端，取得自己的 `.env` Entra 權杖以供
使用，並自行實作託管代理程式

執行階段合約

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

`mode="auto"` 使用 toolbox 搭配託管代理程式
待日後能在毋須自訂登入程式碼的情況下示範，便會規劃提供其他程式語言的範例。
疑難排解

徵狀 (檢查事項
HTTP 401):

```text
Negotiated protocol version: <version reported by your toolbox>
Found 2 tool(s):
- docs_search [require_approval: never]: Search the product documentation.
- send_email [require_approval: always]: Send an email on the user's behalf.
```

權杖已過期或使用了錯誤的 scope。請取得適用於 `send_email` 的新權杖。
HTTP 403

## 有兩項存取檢查：你的身分呼叫 toolbox，以及 toolbox 呼叫每個下游工具。請先檢查專案、版本和你的角色；請參閱

Toolbox 驗證 **沒有工具，或工具數目少於預期** 檢查 toolbox 名稱，以及預設版本是否包含所需工具。對於 MCP、A2A 或 OpenAPI 工具，請檢查其連線和權限。內置工具可能仍在佈建中；請等候幾秒後重試。
需時 15 分鐘
連同閱讀則需時 30 至 45 分鐘
步驟 `https://ai.azure.com/.default`及
」。
([可以組合：](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/use-toolbox-hosted-agent)).
；本課介紹的就是它。
；後續版本必須先升級，代理程式

## 才會看到。

| ，一個 toolbox 可以組合： | A2A |
| --- | --- |
| 「 | 」 `https://ai.azure.com/.default`. |
| 。 | 預覽 [Azure AI Search](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/tool-authentication#3-connect-the-agent-to-the-toolbox). |
| 、程式碼解譯器、檔案搜尋、瀏覽器自動化、Fabric IQ、Work IQ 和提醒工具 | toolbox 使用的版本。 |
| 新版本的工具沒有顯示 | 消費者端點只提供預設版本。 [升級該版本](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#promote-a-version-to-default)，或使用開發者端點測試。 |
| 其他問題 | 請參閱 [疑難排解](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#troubleshoot) 及 [診斷探索失敗](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#diagnose-discovery-failures)。切勿在支援要求中加入權杖。 |

## 檢查你是否理解

1. 哪個是受管理的 MCP 端點：Foundry Toolkit 還是 Foundry Toolbox？
   *Foundry Toolbox。Foundry Toolkit 是 VS Code 擴充功能.*
2. 工具被標記為 `require_approval=always`。工具箱會拒絕一個
   `tools/call` 未經任何人批准的工具嗎？ *不會。你的代理程式程式碼必須先要求使用者
   批准.*
3. 為甚麼要在代理程式中使用消費者端點？ *它一律提供預設
   版本，因此你可以升級至新版本，而無須變更代理程式程式碼.*

## 摘要及下一步

Foundry 工具箱會將多種類型的工具放在同一個 MCP 端點後方，並使用
Microsoft Entra ID 登入。你使用 Inspector 和 Python 列出其中的工具，
但沒有執行任何工具。記得 [清理](#clean-up-when-you-finish),
然後返回 [學習路徑](../README.md#your-learning-path).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件由 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻譯而成。雖然我們致力於確保準確性，但請注意，機器自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議進行專業人工翻譯。我們不對因使用本翻譯而產生的任何誤解或誤釋承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->