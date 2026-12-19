# 什麼是 Foundry Toolbox？

**選修—需要雲端.** 本課程不屬於免費初學者學習路徑。

**程度:** 中級；選修。 **預估時間:** 15 分鐘完成
實作步驟（如果你已經有 toolbox）；若包含
閱讀內容則需 30–45 分鐘。 **先備條件:** [建立用戶端](../02-client/README.md),
[檢查及偵錯伺服器](../13-mcp-inspector/README.md)以及
[Toolkit、Toolbox 與 bridge 的差異](../07-aitk/README.md#toolkit-vs-toolbox-vs-bridge).

**選修路徑:** 完成 [檢查及偵錯伺服器](../13-mcp-inspector/README.md);
後，請返回 [學習路徑](../README.md#your-learning-path).

> [!WARNING]
> **需要 Azure (付費資源).** 你需要 Azure 訂用帳戶、
> [Microsoft Foundry](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/toolbox-overview)
> 專案（內含 toolbox），以及已部署的模型。這些資源在存在期間可能會產生費用。
> 如果你正在學習免費的初學者
> 課程，請略過本課；後續課程都不會依賴這堂課的內容。

<!-- Separate callouts. -->

> 本課程以 [MCP 規格 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**託管端點注意事項:** 此目標適用於本課程的本機程式碼和
工具，而非 Microsoft 的託管服務。本課程不會確認託管的 Foundry Toolbox 端點使用哪個 MCP
修訂版本，且本課程尚未
使用 `2026-07-28`測試該端點。依賴任何 `2026-07-28`
行為之前，請先確認
[Foundry Toolbox 文件](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/toolbox-overview)
以及用戶端實際交涉的通訊協定版本；
[步驟 3 指令碼](#step-3-list-tools-with-python) 會顯示該版本。請在
[#1334](https://github.com/microsoft/mcp-for-beginners/issues/1334).

## 完成後清理資源

本課程只會從 toolbox 讀取資料，因此不會建立資源。如果你
為了本課程建立了 toolbox 或專案，請在課後刪除，以免
繼續付費：

1. 清除 shell 中的存取權杖 (請參閱 [步驟 1](#step-1-sign-in-and-get-a-token)):
   `Remove-Item Env:TOKEN` （PowerShell），或 `unset TOKEN` （bash）。
2. 使用以下工具刪除 toolbox：
   [Azure Developer CLI](https://learn.microsoft.com/en-us/azure/developer/azure-developer-cli/install-azd)
   (`azd` 1.25 或更新版本，並搭配 `microsoft.foundry` 擴充功能)；或者從 Foundry Toolkit 的 Toolboxes 索引標籤
   刪除：

   ```bash
   azd ai toolbox list
   azd ai toolbox delete <toolbox-name> --force
   ```

   刪除 toolbox 後，其端點就會停止運作。
3. 如果你只為了本課程建立了資源群組，請在 Azure 入口網站中刪除該
   資源群組，或在專案資料夾中執行 `azd down` （該資料夾就是
   建立資源群組的地方）。 `azd down` 這會永久刪除該資源群組中的所有項目，
   因此請勿對共用或現有的專案執行此命令。請參閱
   [清理資源](https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/quickstart-toolbox-agent#clean-up-resources).

## 你將學會什麼

完成本課程後，你將能夠：

- 說明 Foundry toolbox 是什麼，以及它能將哪些工具類型分組。
- 描述代理程式如何連線至 toolbox。
- 使用 Microsoft Entra ID 登入，並透過 MCP Inspector
  及 Python MCP 用戶端列出 toolbox 的工具。
- 說明為什麼 `require_approval=always` 本身無法阻止工具呼叫。

## Toolkit、Toolbox 和 bridge 是不同的事物

**Foundry Toolkit** 是 VS Code 擴充功能。 **Foundry Toolbox** 是 Foundry 專案中的受控
MCP 端點；本課程介紹的就是這項功能。
**MCP bridge** 在 [第 5.13 課](../../05-AdvancedTopics/mcp-foundry-agent-integration/README.md)
中，是一種課程中的模式，由你自己的程式碼將 MCP 工具傳遞給代理程式。請參閱
比較 [表](../07-aitk/README.md#toolkit-vs-toolbox-vs-bridge) 以及
詞彙 [表](../../00-Introduction/glossary.md#foundry-toolbox).

## 什麼是 toolbox？

「 [toolbox](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/toolbox-overview)
」是 Foundry 公開的一組精選工具，透過 **單一相容於 MCP 的
端點**. 你只需在 Foundry 專案中建立一次，任何具有存取權的代理程式或 MCP 用戶端
都能探索並使用其中的工具。各工具的認證資料存放於
專案連線中，而非代理程式的程式碼裡。

每次變更 toolbox 都會建立一個不可變的 **版本。**. 第一個版本
會成為 `default_version`；後續版本必須先升級，代理程式才能
看到它們。

### Toolbox 可分組的工具類型

根據 [支援的工具清單](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/toolbox-overview#supported-tools),
單一 toolbox 可組合以下工具：

- [MCP 伺服器](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/model-context-protocol),
  包括 [由連接器命名空間提供支援的受控 MCP 伺服器](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/connectors)
  (<strong>預覽</strong>)
- [OpenAPI 工具](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/openapi)
- [代理程式對代理程式 (A2A) 工具](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/agent-to-agent)
- [網頁搜尋](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/web-search)
- Foundry IQ (Azure AI Search)、程式碼解譯器、檔案搜尋、瀏覽器
  自動化、Fabric IQ、Work IQ 和提醒工具
- [工具搜尋](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/tool-search),
  可加入 `tool_search` 和 `call_tool` 大型 toolbox 的輔助工具
- [技能](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/skills)
  (<strong>預覽</strong>)

某些代理程式工具無法加入 toolbox，包括
[函式呼叫](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/function-calling).
並非所有工具類型都適用於每個區域或每個模型。

## Toolbox 如何連線至代理程式

Toolbox 是透過 Streamable HTTP 連線的 MCP 伺服器。呼叫端會傳送
適用於該範圍的 Microsoft Entra 持有人權杖 `https://ai.azure.com/.default`.

```mermaid
flowchart LR
    A[Hosted agent, LangChain agent, or MCP client] -- "MCP over HTTPS + Entra token" --> T[Foundry toolbox endpoint]
    T --> M[MCP servers]
    T --> O[OpenAPI tools]
    T --> X[A2A agents]
    T --> W[Web search and other built-in tools]
```

*文字替代說明:* 代理程式或 MCP 用戶端會使用 Entra
權杖向單一 toolbox 端點傳送 MCP 要求。Toolbox 會使用
儲存在專案連線中的認證資料，將每次呼叫轉送至相符的 MCP 伺服器、OpenAPI 工具、A2A 代理程式或內建工具。
」

常見的連線方式：

- <strong>託管代理程式</strong> 搭配 Microsoft 維護的
  [Python 和 .NET 整合](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/use-toolbox-hosted-agent)
  (請參閱 [託管代理程式](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/hosted-agents)).
- **LangChain** 搭配 [使用 Foundry Toolbox 搭配 LangChain](https://learn.microsoft.com/en-us/azure/foundry/how-to/develop/langchain-toolbox).
- **任何 MCP 用戶端**, 例如 MCP Inspector 或本
  課程中的 Python 用戶端，可用來檢查 toolbox 公開了哪些工具。

Toolbox 有兩種 [端點模式](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#get-the-toolbox-mcp-endpoint):

| 角色 | 端點 | 用途 |
| --- | --- | --- |
| 使用者端 | `{project_endpoint}/toolboxes/{toolbox_name}/mcp?api-version=v1` | 連線代理程式；一律提供 `default_version` |
| 開發人員 | `{project_endpoint}/toolboxes/{toolbox_name}/versions/{version}/mcp?api-version=v1` | 在升級前測試特定版本 |

`{project_endpoint}` 的形式如下：
`https://<account>.services.ai.azure.com/api/projects/<project>`.

### 核准是代理程式的工作

Toolbox 可將工具標記為 `require_approval=always`。端點 **不會
封鎖** `tools/call` 該工具的呼叫：代理程式仍可在無人詢問的情況下呼叫它。代理程式本身的程式碼必須向使用者顯示工具名稱和
引數，等待使用者同意後，才可進行呼叫。單靠系統提示
無法強制執行這項規則。請參閱
「
[強制執行工具核准](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/use-toolbox-hosted-agent#enforce-tool-approval),
」、 [「在用戶端新增 LLM」](../03-llm-client/README.md),
以及第 5.13 課中的型別化`yes` 核准：
[第 5.13 課](../../05-AdvancedTopics/mcp-foundry-agent-integration/README.md).

列出工具並不會執行工具。本課程中的範例只會列出工具。

## 開始之前

你需要：

- 一個已經包含 toolbox 的現有 Foundry 專案。若要建立 toolbox，請依照
  [建立和管理 toolbox](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox)
  或 [toolbox 快速入門](https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/quickstart-toolbox-agent).
- 專案中的 **Foundry 使用者** 角色
  ([先備條件](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#prerequisites)).
- 已登入的 [Azure CLI](https://learn.microsoft.com/en-us/cli/azure/install-azure-cli),
  帳戶，且登入的 `az login` 租用戶必須是擁有該專案的租用戶。
- 用於 MCP Inspector 的 Node.js 26.14.0 LTS，以及用於 Python 用戶端的 Python 3.13。

### 取得 toolbox 端點

使用 <strong>使用者端</strong> 端點。請擇一操作：

- 在 VS Code 中，選取活動列中的 **Foundry Toolkit** 。在
  **My Resources**, 底下展開你的專案，然後展開 **Tools**. 。在 **Toolboxes**
  索引標籤中，複製 **Endpoint URL** 欄位中的值。
- 或者執行 `azd ai toolbox show <toolbox-name>` ，並依據上述
  使用者端模式建構 URL。

將它儲存在環境變數中。PowerShell：

```powershell
$env:TOOLBOX_ENDPOINT = "https://<account>.services.ai.azure.com/api/projects/<project>/toolboxes/<toolbox-name>/mcp?api-version=v1"
```

bash：

```bash
export TOOLBOX_ENDPOINT="https://<account>.services.ai.azure.com/api/projects/<project>/toolboxes/<toolbox-name>/mcp?api-version=v1"
```

## 步驟 1：登入並取得權杖

Inspector 需要持有人權杖。取得適用於 Foundry 的短效 Entra 權杖，並
將它存放在環境變數中。切勿將權杖放入 URL。

PowerShell：

```powershell
$env:TOKEN = az account get-access-token --scope https://ai.azure.com/.default --query accessToken -o tsv
```

bash：

```bash
export TOKEN="$(az account get-access-token --scope https://ai.azure.com/.default --query accessToken -o tsv)"
```

> [!CAUTION]
> 請像保護密碼一樣保護權杖。不要列印、分享或提交權杖。
> 在命令列輸入的權杖可能會出現在 shell 歷程記錄或處理程序
> 清單中，因此完成後請清除變數 (（請參閱
> [清理資源](#clean-up-when-you-finish)).

## 步驟 2：使用 MCP Inspector 列出工具

使用固定版本的 Inspector CLI 對 toolbox 執行命令。它會傳送 `tools/list` 並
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

結果中的每個工具都包含 `name`、 `description`、 `inputSchema`，以及
（若為 toolbox 工具）的 `_meta.tool_configuration.require_approval` 值。
Inspector 列印時會遮蔽敏感標頭。如需 Inspector 的其他
選項，請參閱 [檢查及偵錯伺服器](../13-mcp-inspector/README.md).

## 步驟 3：使用 Python 列出工具

此 [`python/list_tools.py`](../../../../03-GettingStarted/16-foundry-toolbox/python/list_tools.py) 指令碼使用
[`DefaultAzureCredential`](https://learn.microsoft.com/en-us/python/api/overview/azure/identity-readme),
登入，並重用你的 `az login` 工作階段。它會連線至 toolbox、列出所有
工具，並列印每個工具的名稱、核准設定和描述。它不會
呼叫任何工具，也不會列印權杖。

在 `16-foundry-toolbox/python` 資料夾中：

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1   # bash: source .venv/bin/activate
python -m pip install -r requirements.txt
python list_tools.py
```

此指令碼會讀取環境變數中的 `TOOLBOX_ENDPOINT` 。你也可以改為將
`.env.example` 複製到 `.env` 並在那裡貼上端點； `.env` 會被
Git 忽略。如果缺少此變數，指令碼會在登入前停止。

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

`mode="auto"` 可讓用戶端在伺服器需要時，改用較舊的連線交握方式。
指令碼會列印用戶端實際交涉的通訊協定版本，
讓你查看 toolbox 使用的版本。

輸出範例 (僅供示意；你的工具名稱、版本和描述
會有所不同):

```text
Negotiated protocol version: <version reported by your toolbox>
Found 2 tool(s):
- docs_search [require_approval: never]: Search the product documentation.
- send_email [require_approval: always]: Send an email on the user's behalf.
```

如果代理程式使用 `send_email` ，代理程式的程式碼必須在呼叫前詢問
使用者。

## 其他語言

Microsoft 僅維護 **Python 和 .NET** 的 toolbox 整合，因此本
課程不包含 TypeScript、Java 或 Rust 範例。若要從其他語言呼叫 toolbox，
你需要使用一般的 MCP Streamable HTTP 用戶端，取得自己的
Entra 權杖（適用於 `https://ai.azure.com/.default`），並自行實作託管代理程式
執行階段合約。
([搭配託管代理程式使用 toolbox](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/use-toolbox-hosted-agent)).
待能在不使用自訂登入程式碼的情況下展示這項功能後，
我們就會規劃其他語言的範例。

## 疑難排解

| 症狀 | 檢查項目 |
| --- | --- |
| HTTP 401 | 權杖已過期或使用錯誤的範圍。請取得適用於 `https://ai.azure.com/.default`. |
| 的新權杖。HTTP 403 | 有兩項存取檢查：你的身分呼叫 toolbox，以及 toolbox 呼叫各個下游工具。請先檢查專案、版本和你的角色；請參閱 [Toolbox 驗證](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/tool-authentication#3-connect-the-agent-to-the-toolbox). |
| 沒有工具，或工具數量少於預期 | 請檢查 toolbox 名稱，以及預設版本是否包含所需工具。對於 MCP、A2A 或 OpenAPI 工具，請檢查其連線和權限。內建工具可能仍在佈建中；請稍候幾秒再試。 |
| 新版本的工具沒有出現 | 消費者端點只提供預設版本。 [升級該版本](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#promote-a-version-to-default)，或使用開發者端點進行測試。 |
| 其他問題 | 請參閱 [疑難排解](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#troubleshoot) 和 [診斷探索失敗](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#diagnose-discovery-failures)。請勿在支援請求中包含權杖。 |

## 確認你是否理解

1. 哪一個是受管理的 MCP 端點：Foundry Toolkit 還是 Foundry Toolbox？
   *Foundry Toolbox。Foundry Toolkit 是 VS Code 擴充功能.*
2. 工具已標記為 `require_approval=always`。工具箱會拒絕一個
   `tools/call` 未經任何人核准的項目嗎？ *不會。代理程式的程式碼必須先詢問使用者
   才行.*
3. 為什麼要在代理程式中使用消費者端點？ *它一律提供預設
   版本，因此你可以升級至新版本，而不必變更代理程式程式碼.*

## 摘要與下一步

Foundry toolbox 會將多種工具整合在一個 MCP 端點後方，並使用 Microsoft Entra ID
登入。你使用 Inspector 和 Python 列出了其中的工具，
但沒有執行任何工具。請記得 [清理](#clean-up-when-you-finish),
然後返回 [學習路徑](../README.md#your-learning-path).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
此文件已使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們努力追求準確性，但請注意自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應視為權威來源。對於關鍵資訊，建議採用專業人工翻譯。我們不對因使用此翻譯所產生的任何誤解或誤譯承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->