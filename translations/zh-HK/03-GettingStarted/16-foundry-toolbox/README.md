# 甚麼是 Foundry Toolbox？

**選修 – 需要雲端.** 本課不屬於免費初學者學習路徑。

**程度:** 中級；選修。 **預計時間:** 如果你已有工具箱，實作步驟需時 15 分鐘
；連同
閱讀需時 30–45 分鐘。 **先決條件:** [建立用戶端](../02-client/README.md),
[檢查及偵錯伺服器](../13-mcp-inspector/README.md)，以及
[Toolkit、Toolbox 與 bridge 的分別](../07-aitk/README.md#toolkit-vs-toolbox-vs-bridge).

**選修路徑:** 完成 [檢查及偵錯伺服器](../13-mcp-inspector/README.md);
之後，返回 [學習路徑](../README.md#your-learning-path).

> [!WARNING]
> **需要 Azure (付費資源).** 你需要 Azure 訂閱、
> [Microsoft Foundry](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/toolbox-overview)
> 專案和已部署的模型。這些資源在存在期間可能會產生費用
> 。如果你正按照免費初學者學習路徑進行，請略過本課；課程之後的內容
> 都不會依賴本課。

<!-- Separate callouts. -->

> 本課以 [MCP 規格 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**託管端點注意事項:** 此目標適用於本課的本機程式碼和
工具，而非 Microsoft 的託管服務。本課不會確認託管的 Foundry Toolbox 端點使用哪個 MCP
修訂版本，而課程亦未有
使用 `2026-07-28`測試該端點。在依賴任何 `2026-07-28`
行為之前，請查看
[Foundry Toolbox 文件](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/toolbox-overview)
，以及你的用戶端實際協商使用的通訊協定版本；
[第 3 步的指令碼](#step-3-list-tools-with-python) 會列印該版本。請在
[#1334](https://github.com/microsoft/mcp-for-beginners/issues/1334).

## 完成後清理

本課只會讀取工具箱的資料，因此不會建立資源。如果你專為本課建立了工具箱或
專案，請在完成後將其刪除，以免
繼續付費：

1. 從 Shell 清除存取權杖 (請參閱 [第 1 步](#step-1-sign-in-and-get-a-token)):
   `Remove-Item Env:TOKEN` （PowerShell），或 `unset TOKEN` （bash）。
2. 使用
   [Azure Developer CLI](https://learn.microsoft.com/en-us/azure/developer/azure-developer-cli/install-azd)
   (`azd` 1.25 或更新版本，以及 `microsoft.foundry` 擴充功能)刪除工具箱；你也可以
   在 Foundry Toolkit 的 Toolboxes 索引標籤中將其刪除：

   ```bash
   azd ai toolbox list
   azd ai toolbox delete <toolbox-name> --force
   ```

   刪除工具箱後，其端點便會停止運作。
3. 如果你只為本課建立了資源群組，請在 Azure 入口網站刪除該
   資源群組，或在專案資料夾中執行 `azd down` （即建立該資源群組的專案資料夾）。
   此指令 `azd down` 會永久刪除該資源群組中的所有內容，因此請勿對共用或現有專案執行。請參閱
   清理資源
   [清理資源](https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/quickstart-toolbox-agent#clean-up-resources).

## 你將學到甚麼

完成本課後，你將能夠：

- 說明 Foundry 工具箱是甚麼，以及它可以分組哪些工具類型。
- 描述代理程式如何連線至工具箱。
- 使用 Microsoft Entra ID 登入，並透過 MCP Inspector 和
  Python MCP 用戶端列出工具箱中的工具。
- 說明為何 `require_approval=always` 本身無法停止工具呼叫。

## Toolkit、Toolbox 和 bridge 是不同的東西

**Foundry Toolkit** 是 VS Code 擴充功能。 **Foundry Toolbox** 是 Foundry 專案中的受管理
MCP 端點；本課會介紹這個端點。
**MCP bridge** （見） [第 5.13 課](../../05-AdvancedTopics/mcp-foundry-agent-integration/README.md)
是一種課程模式，由你自己的程式碼將 MCP 工具傳遞給代理程式。請參閱
比較表 [比較表](../07-aitk/README.md#toolkit-vs-toolbox-vs-bridge) 和
詞彙表 [詞彙表](../../00-Introduction/glossary.md#foundry-toolbox).

## 甚麼是工具箱？

一個 [工具箱](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/toolbox-overview)
是 Foundry 透過 **單一相容 MCP 的
端點**. 公開的一組精選工具。你只需在 Foundry 專案中建立一次，任何有權存取的代理程式或 MCP 用戶端
都可以探索並使用其中的工具。每個工具的認證資料都存放在
專案連線中，而非代理程式的程式碼內。

每次變更工具箱都會建立不可變更的 <strong>版本</strong>. 第一個版本
會成為 `default_version`預設版本
；之後的版本必須先升級，代理程式才能看到。

### 工具箱可分組的工具類型

根據 [支援的工具清單](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/toolbox-overview#supported-tools),
，單一工具箱可以組合：

- [MCP 伺服器](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/model-context-protocol),
  包括 [由連接器命名空間提供支援的受管理 MCP 伺服器](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/connectors)
  (<strong>預覽</strong>)
- [OpenAPI 工具](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/openapi)
- [代理程式對代理程式 (A2A) 工具](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/agent-to-agent)
- [網頁搜尋](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/web-search)
- Foundry IQ (Azure AI Search)、程式碼解譯器、檔案搜尋、瀏覽器
  自動化、Fabric IQ、Work IQ 和提醒工具
- [工具搜尋](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/tool-search),
  它會加入 `tool_search` 和 `call_tool` 大型工具箱的輔助工具
- [技能](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/skills)
  (<strong>預覽</strong>)

部分代理程式工具不能加入工具箱，包括
[函式呼叫](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/function-calling).
並非所有工具類型都適用於每個區域或每個模型。

## 工具箱如何連線至代理程式

工具箱是透過 Streamable HTTP 存取的 MCP 伺服器。呼叫端會傳送
指定 scope 的 Microsoft Entra bearer token `https://ai.azure.com/.default`.

```mermaid
flowchart LR
    A[Hosted agent, LangChain agent, or MCP client] -- "MCP over HTTPS + Entra token" --> T[Foundry toolbox endpoint]
    T --> M[MCP servers]
    T --> O[OpenAPI tools]
    T --> X[A2A agents]
    T --> W[Web search and other built-in tools]
```

*文字說明:* 代理程式或 MCP 用戶端會使用 Entra
權杖，向單一工具箱端點傳送 MCP 要求。工具箱會使用
專案連線中儲存的認證資料，將每個呼叫轉送至相應的
MCP 伺服器、OpenAPI 工具、A2A 代理程式或內建工具。

常見的連線方式：

- <strong>託管代理程式</strong> 使用 Microsoft 維護的
  [Python 和 .NET 整合](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/use-toolbox-hosted-agent)
  (（請參閱） [託管代理程式](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/hosted-agents)).
- **LangChain** 搭配 [使用 Foundry Toolbox 與 LangChain](https://learn.microsoft.com/en-us/azure/foundry/how-to/develop/langchain-toolbox).
- **任何 MCP 用戶端**, 例如 MCP Inspector 或本
  課的 Python 用戶端，用來檢查工具箱公開了哪些工具。

工具箱有兩種 [端點模式](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#get-the-toolbox-mcp-endpoint):

| 角色 | 端點 | 用途 |
| --- | --- | --- |
| 使用者端 | `{project_endpoint}/toolboxes/{toolbox_name}/mcp?api-version=v1` | 連線至代理程式；一律提供 `default_version` |
| 開發人員 | `{project_endpoint}/toolboxes/{toolbox_name}/versions/{version}/mcp?api-version=v1` | 在升級前測試特定版本 |

`{project_endpoint}` 的格式如下
`https://<account>.services.ai.azure.com/api/projects/<project>`.

### 由你的代理程式負責核准

工具箱可以將工具標記為 `require_approval=always`。端點 **不會
阻止** `tools/call` 呼叫該工具：代理程式仍可在沒有人
確認的情況下呼叫工具。代理程式自己的程式碼必須向使用者顯示工具名稱和
引數，等待使用者確認，然後才呼叫工具。單靠系統提示
無法強制執行此要求。請參閱
[強制執行工具核准](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/use-toolbox-hosted-agent#enforce-tool-approval),
中的核准指引 [將 LLM 加入用戶端](../03-llm-client/README.md),
，以及`yes` 第 5.13 課
[中的型別化核准](../../05-AdvancedTopics/mcp-foundry-agent-integration/README.md).

列出工具並不會執行工具。本課的範例只會列出工具。

## 開始之前

你需要：

- 一個已有工具箱的現有 Foundry 專案。若要建立工具箱，請按照
  [建立及管理工具箱](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox)
  或 [工具箱快速入門](https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/quickstart-toolbox-agent).
- 專案上的 **Foundry User** 角色
  ([先決條件](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#prerequisites)).
- 已登入的 [Azure CLI](https://learn.microsoft.com/en-us/cli/azure/install-azure-cli),
  請使用 `az login` 擁有該專案的租用戶。
- 用於 MCP Inspector 的 Node.js 26.14.0 LTS，以及用於 Python 用戶端的 Python 3.13。

### 取得工具箱端點

使用 <strong>使用者端</strong> 端點。方法如下：

- 在 VS Code 中，於活動列選取 **Foundry Toolkit** 。在
  **My Resources**, 下方展開你的專案，然後展開 **Tools**. 在 **Toolboxes**
  索引標籤中，複製 **Endpoint URL** 欄中的值。
- 或者執行 `azd ai toolbox show <toolbox-name>` ，並按照上方的
  使用者端模式

建立網址。將網址存入環境變數。PowerShell：

```powershell
$env:TOOLBOX_ENDPOINT = "https://<account>.services.ai.azure.com/api/projects/<project>/toolboxes/<toolbox-name>/mcp?api-version=v1"
```

bash：

```bash
export TOOLBOX_ENDPOINT="https://<account>.services.ai.azure.com/api/projects/<project>/toolboxes/<toolbox-name>/mcp?api-version=v1"
```

## 第 1 步：登入並取得權杖

Inspector 需要 bearer token。取得一個用於 Foundry 的短期 Entra 權杖，並
將其存放在環境變數中。切勿將權杖放入網址。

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
> 在命令列輸入的權杖可能會存入 Shell 歷程記錄或程序清單，
> 因此完成後請清除該變數 (（請參閱）
> [清理](#clean-up-when-you-finish)).

## 第 2 步：使用 MCP Inspector 列出工具

使用已固定版本的 Inspector CLI 連線工具箱。它會傳送 `tools/list` ，並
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
工具箱工具的 `_meta.tool_configuration.require_approval` 值。
Inspector 列印敏感標頭時會將其遮蔽。如需 Inspector 的其他
選項，請參閱 [檢查及偵錯伺服器](../13-mcp-inspector/README.md).

## 第 3 步：使用 Python 列出工具

此 [`python/list_tools.py`](../../../../03-GettingStarted/16-foundry-toolbox/python/list_tools.py) 指令碼會使用
[`DefaultAzureCredential`](https://learn.microsoft.com/en-us/python/api/overview/azure/identity-readme),
登入，並沿用你的 `az login` 工作階段。它會連線至工具箱、列出所有
工具，並列印每個工具的名稱、核准設定和描述。它絕不會
呼叫工具，也不會列印權杖。

在 `16-foundry-toolbox/python` 資料夾中：

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1   # bash: source .venv/bin/activate
python -m pip install -r requirements.txt
python list_tools.py
```

指令碼會讀取環境變數 `TOOLBOX_ENDPOINT` 。你亦可以將
`.env.example` 複製到 `.env` ，然後在該處貼上端點； `.env` 不會被 Git
追蹤。如果缺少此變數，指令碼會在登入前停止。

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

`mode="auto"` 會在伺服器需要時，讓用戶端改用較舊的連線交握方式。
指令碼會列印用戶端實際協商使用的通訊協定版本，
讓你知道工具箱使用了哪個版本。

輸出範例 (僅供示意；你的工具名稱、版本和描述
會有所不同):

```text
Negotiated protocol version: <version reported by your toolbox>
Found 2 tool(s):
- docs_search [require_approval: never]: Search the product documentation.
- send_email [require_approval: always]: Send an email on the user's behalf.
```

如果代理程式使用了 `send_email` ，代理程式的程式碼就必須在呼叫前向
使用者徵求同意。

## 其他語言

Microsoft 只為 **Python 和 .NET** 維護工具箱整合，因此本
課不會提供 TypeScript、Java 或 Rust 範例。若要從
其他語言呼叫工具箱，你需要使用一般的 MCP Streamable HTTP 用戶端，自行取得
用於 `https://ai.azure.com/.default`的 Entra 權杖，並自行
實作託管代理程式執行階段合約
([使用工具箱搭配託管代理程式](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/use-toolbox-hosted-agent)).
待日後能在不使用自訂登入程式碼的情況下示範後，
才會規劃提供其他語言的範例。

## 疑難排解

| 症狀 | 檢查項目 |
| --- | --- |
| HTTP 401 | 權杖已過期或使用了錯誤的 scope。請取得新的權杖，並用於 `https://ai.azure.com/.default`. |
| HTTP 403 | 這裏有兩項存取檢查：你的身分呼叫工具箱，以及工具箱呼叫各個下游工具。請先檢查專案、版本和你的角色；請參閱 [工具箱驗證](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/tool-authentication#3-connect-the-agent-to-the-toolbox). |
| 沒有工具，或工具數量少於預期 | 請檢查工具箱名稱，以及預設版本是否包含所需工具。對於 MCP、A2A 或 OpenAPI 工具，請檢查其連線和權限。內建工具可能仍在佈建中；請稍候幾秒再試。 |
| 新版本的工具未有顯示 | 消費者端點只提供預設版本。 [提升此版本](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#promote-a-version-to-default)，或使用開發者端點進行測試。 |
| 其他事項 | 請參閱 [疑難排解](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#troubleshoot) 及 [診斷探索失敗](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#diagnose-discovery-failures)。切勿在支援要求中包含權杖。 |

## 檢查你是否理解

1. 哪個是受管理的 MCP 端點：Foundry Toolkit 還是 Foundry Toolbox？
   *Foundry Toolbox。Foundry Toolkit 是 VS Code 擴充功能.*
2. 某個工具被標記為 `require_approval=always`。工具箱會否拒絕一項
   `tools/call` ，而該呼叫未經任何人批准？ *不會。你的代理程式碼必須詢問使用者
   先.*
3. 為甚麼要在代理程式中使用消費者端點？ *預設
   版本，因此你可以提升新版本，而無須修改代理程式碼.*

## 摘要和下一步

Foundry 工具箱將多種類型的工具整合至同一個 MCP 端點，並以
Microsoft Entra ID 登入。你使用 Inspector 和 Python 列出其工具，
但沒有執行任何工具。記得 [清理](#clean-up-when-you-finish),
然後返回 [學習路徑](../README.md#your-learning-path).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件由 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻譯而成。雖然我們致力於確保準確性，但請注意，機器自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議進行專業人工翻譯。我們不對因使用本翻譯而產生的任何誤解或誤釋承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->