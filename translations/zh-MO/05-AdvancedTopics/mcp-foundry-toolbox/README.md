# 使用 Foundry Toolbox 建立託管代理程式

**可選－需要雲端.** 本課程不屬於免費初學者課程系列。

**階段 5 · 進階 · 可選.** **預計所需時間:** 60–90 分鐘，
不包括雲端資源配置時間。 **先備知識:**
[甚麼是 Foundry Toolbox？](../../03-GettingStarted/16-foundry-toolbox/README.md)
(課程 3.16) 及
[將 MCP 整合至 Foundry 代理程式](../mcp-foundry-agent-integration/README.md)
(課程 5.13).

> [!WARNING]
> **需要 Azure (付費資源).** 你需要 Azure 訂閱、
> [Microsoft Foundry](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/toolbox-overview)
> 專案及一個已部署的模型。這些資源在存在期間可能會產生費用
> 。如果你正在修讀免費初學者課程系列，請略過本課程；
> 課程後續內容不會依賴本課程。完成後，請按照
> [完成後清理資源](#clean-up-when-you-finish).

<!-- Separate callouts. -->

> 本課程以 [MCP 規格 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**託管端點注意事項:** 此目標適用於本課程的本機程式碼及
工具，而非 Microsoft 的託管服務。本課程不會確認託管的 Foundry Toolbox 端點使用哪個 MCP
修訂版本，課程亦未有使用該端點測試
其是否符合 `2026-07-28`。此處的範例會透過 Microsoft 的代理程式程式庫呼叫 Toolbox
，因此不會列印通訊協定版本。
在依賴任何 `2026-07-28` 行為之前，請查閱
[Foundry Toolbox 文件](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/toolbox-overview)
並執行
[課程 3.16 的清單指令碼](../../03-GettingStarted/16-foundry-toolbox/README.md#step-3-list-tools-with-python),
，該指令碼會列印 Toolbox 協商使用的版本。請在
[#1334](https://github.com/microsoft/mcp-for-beginners/issues/1334).

## 你將學到甚麼

完成本課程後，你將能夠：

- 在 Python 或 .NET 中執行託管代理程式，並讓它從 Foundry
  Toolbox 取得工具。
- 展示 `require_approval=always` 本身不會阻止工具呼叫，並
  加入呼叫端一側的審批檢查，先詢問使用者。
- 將代理程式固定至某個 Toolbox 版本，並解釋版本推廣的運作方式。
- 解釋何時應為大型 Toolbox 啟用工具搜尋。
- 說明 Toolbox 如何代表使用者向下游工具進行驗證。

## Toolkit、Toolbox 和 bridge 是不同的東西

**Foundry Toolkit** 是 VS Code 擴充功能，可為
Toolbox 產生入門程式碼。 **Foundry Toolbox** 是本課程使用的受管理 MCP 端點。
**MCP bridge** （見 [課程 5.13](../mcp-foundry-agent-integration/README.md) ）
是一種課程模式，由你自己的程式碼將 MCP 工具傳遞給代理程式。請參閱
[比較表](../../03-GettingStarted/07-aitk/README.md#toolkit-vs-toolbox-vs-bridge)
以及以下詞彙表項目：
[Foundry Toolkit](../../00-Introduction/glossary.md#foundry-toolkit),
[Foundry Toolbox](../../00-Introduction/glossary.md#foundry-toolbox) 及
[MCP bridge](../../00-Introduction/glossary.md#mcp-bridge).

## 範例的組成方式

每個範例都包含兩個程式：

- 一個 <strong>託管代理程式</strong> ，在
  `http://localhost:8088`上提供 Responses 通訊協定服務。它會透過 MCP 連接至你的 Toolbox，使用
  Microsoft Entra 權杖，並讓模型選擇工具。
- 一個小型 <strong>呼叫端</strong> ，會向代理程式傳送問題。當代理程式想要
  執行需要審批的工具時，呼叫端會顯示工具名稱及
  參數，並在執行任何操作前詢問你 `y/N` 。

```mermaid
sequenceDiagram
    participant U as You
    participant C as Caller
    participant A as Hosted agent
    participant T as Foundry toolbox
    U->>C: Question
    C->>A: POST /responses
    A->>T: tools/list (Entra token)
    A-->>C: mcp_approval_request (tool name, arguments)
    C->>U: Approve this MCP tool call? (y/N)
    U-->>C: y or anything else
    C->>A: mcp_approval_response (approve true/false)
    A->>T: tools/call (only if approved)
    A-->>C: Final answer
```

*文字描述:* 你向呼叫端提問，而呼叫端會將問題傳送至
託管代理程式。代理程式會列出 Toolbox 的工具。當模型選擇一個
需要審批的工具時，代理程式會傳回審批請求，而不是
呼叫該工具。呼叫端會向你顯示工具名稱及參數，並詢問你是否 `y`.
批准。它會在同一段對話中傳回你的答覆。只有在你批准後，代理程式才會呼叫工具
；否則便會不使用該工具作答。

| 語言 | 託管代理程式 | 呼叫端 | 審批檢查 |
| --- | --- | --- | --- |
| Python | [`python/main.py`](../../../../05-AdvancedTopics/mcp-foundry-toolbox/python/main.py) | [`python/caller.py`](../../../../05-AdvancedTopics/mcp-foundry-toolbox/python/caller.py) | [`python/approval.py`](../../../../05-AdvancedTopics/mcp-foundry-toolbox/python/approval.py) |
| .NET | [`dotnet/HostedAgent/Program.cs`](../../../../05-AdvancedTopics/mcp-foundry-toolbox/dotnet/HostedAgent/Program.cs) | [`dotnet/Caller/Program.cs`](../../../../05-AdvancedTopics/mcp-foundry-toolbox/dotnet/Caller/Program.cs) | [`dotnet/Caller/ApprovalGate.cs`](../../../../05-AdvancedTopics/mcp-foundry-toolbox/dotnet/Caller/ApprovalGate.cs) |

設定及執行步驟載於 [Python README](python/README.md) 及
[.NET README](dotnet/README.md).

## 審批由你的程式碼負責

在 Toolbox 中，你可以將某個工具標記為 `require_approval=always`
([設定 require_approval 於工具上](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#configure-require_approval-on-a-tool)).
該設定只是 <strong>中繼資料</strong>. Toolbox MCP 端點 <strong>不會封鎖</strong>
`tools/call` 該工具的呼叫，因此代理程式仍可在無人
詢問的情況下呼叫它。系統提示中的「務必先詢問」等句子也
無法強制執行任何操作。執行代理程式的程式碼必須暫停、詢問
使用者，並只在獲得肯定答覆後繼續。請參閱
[強制執行工具審批](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/use-toolbox-hosted-agent#enforce-tool-approval).

代理程式架構雖有幫助，但它們並非審批檢查本身：

- 在 Python 中， `FoundryToolbox` 會讀取工具的 `require_approval` 中繼資料
  （若你沒有設定 `approval_mode`），並將對該工具的呼叫轉為
  `mcp_approval_request`.
- 在 .NET 中， `AddFoundryToolboxes` 會包裝 `always` 工具，令其產生
  審批請求，而不是直接執行。

兩者都只會 <strong>建立</strong> 請求。仍須有其他程式將請求顯示給使用者
並傳回答覆。在這些範例中，這個角色由呼叫端擔任，而決定
則由一個可供你測試的小型函式作出：

- 只有在你輸入 `y` 或 `yes`.
- 時，它才會批准。 <strong>拒絕</strong> 其他所有輸入，包括空白行。
- 它會 <strong>拒絕</strong> 在無人可供詢問時的請求 (，例如輸入內容透過管道傳入，或
  程式在 CI 中執行).
- 它會 <strong>拒絕</strong> 未曾收到的請求，或缺少工具名稱，或
  參數不是 JSON 物件的請求。
- 它會在同一段對話中，以相符的 `mcp_approval_response` 傳送答覆作為
  `approval_request_id`。 (`previous_response_id`).

Python (`approval.py`，節錄版；完整版本亦會列印拒絕原因):

```python
def decide(pending, request_id, *, ask, interactive, show=print):
    request = pending.get(request_id)
    if request is None:
        return False  # not a request the agent sent: deny
    if not request.name:
        return False  # no tool name: deny
    if _parse_arguments(request.arguments) is None:
        return False  # arguments aren't a JSON object: deny
    if not interactive:
        return False  # nobody to ask: deny
    show(describe(request))
    try:
        answer = ask(PROMPT)
    except (EOFError, KeyboardInterrupt):
        return False
    return answer.strip().lower() in {"y", "yes"}
```

.NET (`ApprovalGate.cs`) 遵循相同規則，使用 `ApprovalGate.Decide`.

> [!IMPORTANT]
> **不要關閉回應儲存.** 託管代理程式會保留每個待處理的
> 審批請求，以便將你的答覆與其配對。如果呼叫端傳送
> `"store": false`，Python 主機便不會儲存該狀態，而你的
> `mcp_approval_response` 答覆便無法配對。範例不會設定 `store`.

Learn 建議使用 `require_approval: never` 除非你的執行階段能夠暫停、
收集答覆並繼續執行。這些範例可以做到，因此會保留
`always`。請將此做法與課程中其他審批內容比較：

- 以下位置的審批指引： [在用戶端加入 LLM](../../03-GettingStarted/03-llm-client/README.md).
- 具型別的`yes` 審批，見 [課程 5.13](../mcp-foundry-agent-integration/README.md).
- [審批由你的代理程式負責](../../03-GettingStarted/16-foundry-toolbox/README.md#approval-is-your-agents-job)
  ，見課程 3.16。
- 「 [安全性」模組](../../02-Security/README.md).

## 固定 Toolbox 版本

Toolbox 的每次變更都會建立一個新的不可變 <strong>版本</strong>
([管理 Toolbox 版本](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#manage-toolbox-versions)).
第一個版本會成為 Toolbox 的 `default_version`。較新的版本不會
傳遞至代理程式，直至你將其中一個版本
[升級為預設版本](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#promote-a-version-to-default).

Toolbox 有兩個端點
([取得 Toolbox MCP 端點](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#get-the-toolbox-mcp-endpoint)):

| 角色 | 端點 | 行為 |
| --- | --- | --- |
| 使用者 | `{project_endpoint}/toolboxes/{name}/mcp?api-version=v1` | 一律提供目前的 `default_version` |
| 開發者 | `{project_endpoint}/toolboxes/{name}/versions/{version}/mcp?api-version=v1` | 只提供該版本 |

選擇合適的端點
([選擇 Toolbox 端點](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/use-toolbox-hosted-agent#choose-the-toolbox-endpoint)):

- <strong>跟隨預設版本</strong> (使用者端點)。升級至新版本會變更
  代理程式所用的工具，而無須重新部署。兩個範例預設都會採用此方式。
- <strong>固定版本</strong> (開發者端點)。代理程式會繼續使用相同的工具，
  直至你變更其設定。你可以用此方式在升級前測試某個版本，
  或逐一推出變更至各代理程式。

在 Python 範例中，將 `TOOLBOX_ENDPOINT` 設定為
開發者端點，即可固定版本；其優先級高於 `TOOLBOX_NAME`。.NET 範例
會使用 `AddFoundryToolboxes` 並提供 Toolbox 名稱，連接至使用者
端點並跟隨預設版本。

## 在大型 Toolbox 中尋找工具

當 Toolbox 包含大量工具時，將它們的所有說明傳送至模型
會浪費上下文，亦會增加選擇錯誤工具的可能性。
[工具搜尋](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/tool-search)
可解決此問題。將 `{"type": "toolbox_search"}` 加入 Toolbox，或在 Foundry Toolkit 中選取 **工具
搜尋** 。然後 `tools/list` 便會隱藏 Toolbox 的工具，並
改為傳回兩個輔助工具
([工具搜尋的運作方式](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/tool-search#how-tool-search-works)):

- `tool_search` 會接收自然語言 `query` 及可選的 `limit`
  (數量（預設為 5，最多 10 個）) ，並傳回最符合的工具定義，
  按 BM25 排序。
- `call_tool` 會按名稱執行已探索到的工具。

Learn 建議在 Toolbox 有超過 10–15 個工具時使用工具搜尋。為了讓
重要工具更容易被找到，請在工具上設定 `pin` 或 `additional_search_text` 。
([微調工具探索](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/tool-search#fine-tune-tool-discovery)).

審批仍然適用：呼叫端的檢查會顯示 <strong>真正的</strong> 工具名稱及
審批請求中的參數，因此批准前請仔細閱讀。
`call_tool` 使用工具搜尋無須更改範例程式碼。

## 代表使用者登入

你的代理程式一律使用其本身的 Entra 身分登入 Toolbox (（你）
在本機執行時使用開發者認證)。部分下游工具亦需要
知道 <strong>是哪位使用者</strong> 正在提出請求，例如只讀取該使用者的郵件或
檔案。你要在工具的 <strong>專案連線</strong>, 中設定此項目，而非在代理程式
程式碼中 ([設定 Microsoft Entra 使用者委派](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/configure-user-delegation#configure-microsoft-entra-user-delegation)).

為連線選擇驗證類型
([選擇驗證類型](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/configure-user-delegation#choose-an-authentication-type)):

| 驗證類型 | 執行操作的身分 | 備註 |
| --- | --- | --- |
| `UserEntraToken` | Foundry 或代理程式身分，代表使用者執行操作 | 使用代理程式傳入請求中的使用者內容 |
| `AgentOnBehalfOfUser` (<strong>預覽</strong>) | 代理程式身分，代表使用者執行操作 | 需要 `AgentBlueprint` 端點配置 |
| `OAuth2` | 使用者會在對話期間登入工具 | 使用者會完成另一項 OAuth 同意程序 |

```mermaid
sequenceDiagram
    participant U as User
    participant C as Client app
    participant A as Hosted agent
    participant T as Foundry toolbox
    participant D as Downstream tool
    U->>C: Sign in with Microsoft Entra ID
    C->>A: Request with the user's context
    A->>T: tools/call (agent token + call ID)
    T->>T: Look up the connection's authentication type
    T->>D: Call with a delegated token for that user
    D-->>T: Result the user is allowed to see
    T-->>A: Tool result
    A-->>C: Answer
```

*文字描述:* 使用者登入用戶端應用程式，該應用程式會將
請求傳送至託管代理程式。代理程式會使用自己的權杖及
請求的呼叫 ID 呼叫 Toolbox。Toolbox 會查找工具的連線，取得該使用者的
委派權杖，然後呼叫下游工具。工具只會傳回
該使用者有權查看的資料。

請記住以下規則：

- 託管代理程式整合會將請求的呼叫 ID 傳遞至 Toolbox，供
  你 (放入 `x-agent-foundry-call-id` 標頭)。切勿將其寫死，或重用
  其他請求中的呼叫 ID。
- [OpenAPI 工具不支援 OAuth 身分傳遞](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/openapi#understand-limitations),
  即使在 Toolbox 中亦然。請使用匿名、金鑰或受管理身分
  驗證。
- 使用兩位不同的使用者進行測試，並確認每位使用者只能查看自己的資料。
  切勿記錄權杖或同意連結。

如需了解相關概念，請參閱
[使用者委派選項](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/user-delegation#user-delegation-options)
及
[將代理程式連接至 Toolbox](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/tool-authentication#3-connect-the-agent-to-the-toolbox).

## 預覽功能

以下 Toolbox 功能目前處於 <strong>預覽</strong>. 可能會有所變更，而且未必
在所有地區均可使用：

- <strong>技能</strong> (<strong>預覽</strong>):
  [技能](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/skills).
- <strong>受管理的連接器</strong> (<strong>預覽</strong>)：由以下項目提供支援的受管理 MCP 伺服器
  [連接器命名空間](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/connectors).
- <strong>長時間執行的工作</strong> (<strong>預覽</strong>):
  [長時間執行的操作](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/model-context-protocol#long-running-operations-preview).
  Learn 將此功能連結至 MCP 規格 `2025-11-25`本課程
  尚未針對其進行測試 `2026-07-28`；請參閱
  [#1334](https://github.com/microsoft/mcp-for-beginners/issues/1334).
- **`AgentOnBehalfOfUser`** 驗證 (<strong>預覽</strong>)：請參閱
  [代表使用者登入](#sign-in-on-the-users-behalf).

這些範例不依賴任何預覽功能。

## 執行範例

1. 建立或重用至少有一項工具的工具箱。若要查看核准檢查是否
   生效，請為一項工具標記 `require_approval=always`。請按照
   [取得工具箱端點](../../03-GettingStarted/16-foundry-toolbox/README.md#get-the-toolbox-endpoint)
   第 3.16 課中的指示操作。
2. 按照 [Python README](python/README.md) 或
   [.NET README](dotnet/README.md) 來設定 `.env`，啟動代理程式並執行
   呼叫端。
3. 提出一個需要使用核准工具的問題。回答 `n` 作為第一個答案，並確認
   工具不會執行。然後再次提問並回答 `y`.
4. 執行離線測試。這些測試會在不使用 Azure 的情況下檢查核准規則。

## 其他語言

Microsoft 只為 **Python 和 .NET** 維護工具箱整合，因此本
課程不包含 TypeScript、Java 或 Rust 範例。其他語言
需要一個純 MCP Streamable HTTP 用戶端，以及專屬的 Entra 登入以用於
`https://ai.azure.com/.default`，並自行實作託管代理程式的
執行階段合約
([使用含有託管代理程式的工具箱](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/use-toolbox-hosted-agent)).
其他語言的範例正在規劃中，目前正等待針對
MCP 規格 `2026-07-28`進行測試；請在
[#1334](https://github.com/microsoft/mcp-for-beginners/issues/1334).

## 完成後清理

刪除您建立的資源，以免繼續產生費用。請使用
[Azure Developer CLI](https://learn.microsoft.com/en-us/azure/developer/azure-developer-cli/install-azd)
(`azd` 1.25 或更新版本，以及 `microsoft.foundry` 擴充功能):

1. 停止本機代理程式 (Ctrl+C) 並刪除您的 `.env`
   檔案。如果您執行了 Python 主機，也可以刪除其本機狀態資料夾
   (`~/.agentserver/state_stores`，或刪除位於 `AGENTSERVER_STATE_ROOT`).
2. 的資料夾。

   ```bash
   azd ai toolbox list
   azd ai toolbox delete <toolbox-name> --force
   ```

   刪除工具箱。其端點之後將停止運作： `azure.yaml`, `azd deploy --all`
   如果工具箱是在您的 `azure.yaml` 中宣告，則會再次建立；也請從中移除。
3. 刪除您僅為本課程建立的任何連線：

   ```bash
   azd ai connection delete <connection-name> --force
   ```

4. 如果 `azd` 是您為本課程建立 Foundry 專案，請從 `azd down` 執行
   該資料夾中的指令。這會永久刪除專案的資源群組及其中的所有內容，因此請勿對共用專案執行此指令。如果您選取的是
   現有
   專案， <strong>則會保留專案及其資源群組</strong> ， `azd down` 以及您部署的任何託管代理程式；請另外刪除不再需要的項目
   。
   例如，在 Foundry 入口網站中操作 (。).
5. 如果您是專為本課程建立資源群組，可以改為在
   Azure 入口網站中將其刪除。

請參閱 [清理資源](https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/quickstart-toolbox-agent#clean-up-resources).

## 疑難排解

| 症狀 | 檢查項目 |
| --- | --- |
| 代理程式因設定遺漏錯誤而結束 | 複製 `.env.example` 至 `.env` 並填寫每個值。 |
| 來自工具箱的 HTTP 401 或 403 錯誤 | 使用 `az login`重新登入，並檢查您在專案中的角色。請參閱 [驗證代理程式以連接工具箱](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/use-toolbox-hosted-agent#authenticate-the-agent-to-the-toolbox). |
| 代理程式已啟動，但沒有工具 | 檢查 `TOOLBOX_NAME` ，並確認預設版本包含工具。請參閱 [疑難排解連線](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/use-toolbox-hosted-agent#troubleshoot-the-connection). |
| 沒有出現核准提示 | 代理程式使用的版本中，該工具未標記為 `require_approval=always` 。請檢查版本，或將其固定至指定版本。 |
| 核准答案遭拒 | 呼叫端在新對話中傳送答案，或儲存功能已關閉。請使用 `previous_response_id` 傳送答案，並且不要將 `store` 設定為 `false`. |
| 呼叫端未詢問便直接拒絕 | 輸入並非互動式 (管道輸入或 CI)。請在終端機中執行呼叫端。 |
| 其他問題 | 請參閱 [第 3.16 課的疑難排解](../../03-GettingStarted/16-foundry-toolbox/README.md#troubleshooting) 及 [疑難排解](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#troubleshoot)。請勿在支援要求中包含權杖。 |

## 檢查您的理解

1. 某項工具已標記為 `require_approval=always`。甚麼能阻止未經核准的呼叫？
   *您的程式碼：呼叫端會詢問使用者，只有明確答應才會核准。
   工具箱端點不會封鎖呼叫.*
2. 您的呼叫端在沒有終端機的 CI 環境中執行。核准檢查應如何處理？
   *拒絕呼叫.*
3. 您建立了工具箱的第 3 版，但代理程式仍使用第 2 版。原因是甚麼？
   *第 3 版尚未升級為預設版本。請將其升級，或將代理程式固定至
   第 3 版開發人員端點.*
4. 甚麼時候應啟用工具搜尋？ *工具箱包含許多工具時 (Learn
   建議超過 10 至 15 項工具時).*

## 總結及下一步

您執行了一個託管代理程式，該代理程式從 Foundry 工具箱取得工具，並且
在自己的程式碼中新增核准檢查，因為工具箱不會強制執行
`require_approval`。您亦了解如何固定版本、搜尋大型工具箱，
以及代表使用者登入。請記得 [清理](#clean-up-when-you-finish),
，然後返回 [進階主題概覽](../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們力求準確，但請注意，自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議尋求專業人工翻譯。我們不對因使用本翻譯而引起的任何誤解或曲解承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->