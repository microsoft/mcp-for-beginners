# 使用 Foundry Toolbox 建立託管代理

**選修－需要雲端服務.** 本課不屬於免費初學者課程。

**階段 5 · 進階 · 選修.** **預計時間:** 60–90 分鐘，
不包括佈建雲端資源的時間。 **先修課程:**
[甚麼是 Foundry Toolbox？](../../03-GettingStarted/16-foundry-toolbox/README.md)
(課程 3.16) 及
[將 MCP 整合至 Foundry 代理](../mcp-foundry-agent-integration/README.md)
(課程 5.13).

> [!WARNING]
> **需要 Azure (付費資源).** 你需要 Azure 訂閱、
> [Microsoft Foundry](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/toolbox-overview)
> 專案及已部署的模型。這些資源在存在期間可能會產生費用
> 如果你正在修讀免費初學者課程，請略過本課；課程其餘部分不會用到這些內容。完成後，請按照
> 完成後清理
> [的指示操作。](#clean-up-when-you-finish).

<!-- Separate callouts. -->

> 本課使用 [MCP 規格 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**託管端點注意事項:** 此目標適用於本課程的本機程式碼及
工具，而非 Microsoft 的託管服務。本課不會確認託管 Foundry Toolbox 端點使用哪個 MCP
修訂版本，課程亦未有使用
測試該端點。此處的範例會透過 Microsoft 的代理程式庫呼叫 toolbox `2026-07-28`。因此，範例不會列印協定版本。
在依賴任何
行為之前，請查看 `2026-07-28` Foundry Toolbox 文件
[並執行](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/toolbox-overview)
課程 3.16 的清單指令碼
[，該指令碼會列印 toolbox 協商使用的版本。請在](../../03-GettingStarted/16-foundry-toolbox/README.md#step-3-list-tools-with-python),
記錄進度。
[#1334](https://github.com/microsoft/mcp-for-beginners/issues/1334).

## 你將學到甚麼

完成本課後，你將能夠：

- 使用 Python 或 .NET 執行託管代理，並從 Foundry
  toolbox 取得工具。
- 展示 `require_approval=always` 本身不會阻止工具呼叫，並
  加入呼叫端核准檢查，先詢問使用者。
- 將代理固定至某個 toolbox 版本，並解釋升級方式。
- 解釋何時應為大型 toolbox 啟用工具搜尋。
- 說明 toolbox 如何代表使用者向下游工具登入。

## Toolkit、Toolbox 和 bridge 是不同的東西

**Foundry Toolkit** 是 VS Code 擴充功能，可為
toolbox 產生入門程式碼。 **Foundry Toolbox** 是本課使用的受管理 MCP 端點。
**MCP bridge** 在 [課程 5.13](../mcp-foundry-agent-integration/README.md) 中
是一種課程模式，由你自己的程式碼將 MCP 工具傳遞給代理。請參閱
[比較表](../../03-GettingStarted/07-aitk/README.md#toolkit-vs-toolbox-vs-bridge)
及以下詞彙表項目：
[Foundry Toolkit](../../00-Introduction/glossary.md#foundry-toolkit),
[Foundry Toolbox](../../00-Introduction/glossary.md#foundry-toolbox) 及
[MCP bridge](../../00-Introduction/glossary.md#mcp-bridge).

## 範例如何配合運作

每個範例都有兩個程式：

- 一個 <strong>託管代理</strong> ，在
  `http://localhost:8088`上提供 Responses 協定服務。它會透過 MCP 連線至你的 toolbox，使用
  Microsoft Entra 權杖，並讓模型選擇工具。
- 一個小型 <strong>呼叫端</strong> ，會向代理傳送問題。當代理想要執行需要核准的工具時，呼叫端會顯示工具名稱及
  引數，並在執行任何操作前
  徵求你的同意。 `y/N` 文字替代內容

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

*你向呼叫端提出問題，呼叫端會將問題傳送至:* 託管代理。代理會列出 toolbox 的工具。當模型選擇需要核准的
工具時，代理會傳回核准要求，而不是
呼叫該工具。呼叫端會顯示工具名稱及引數，並徵求你的
同意。它會在同一個對話中傳回你的答覆。只有在你核准後，代理才會呼叫工具；否則代理會在不使用工具的情況下回答。 `y`.
語言
託管代理

| 呼叫端 | 核准檢查 | Python | .NET |
| --- | --- | --- | --- |
| 設定和執行步驟載於 | [`python/main.py`](../../../../05-AdvancedTopics/mcp-foundry-toolbox/python/main.py) | [`python/caller.py`](../../../../05-AdvancedTopics/mcp-foundry-toolbox/python/caller.py) | [`python/approval.py`](../../../../05-AdvancedTopics/mcp-foundry-toolbox/python/approval.py) |
| Python README | [`dotnet/HostedAgent/Program.cs`](../../../../05-AdvancedTopics/mcp-foundry-toolbox/dotnet/HostedAgent/Program.cs) | [`dotnet/Caller/Program.cs`](../../../../05-AdvancedTopics/mcp-foundry-toolbox/dotnet/Caller/Program.cs) | [`dotnet/Caller/ApprovalGate.cs`](../../../../05-AdvancedTopics/mcp-foundry-toolbox/dotnet/Caller/ApprovalGate.cs) |

及 [.NET README](python/README.md) 核准是你程式碼的責任
[在 toolbox 中，你可以將工具標記為](dotnet/README.md).

## 設定

在某個工具上 `require_approval=always`
([該設定是 require_approval 中繼資料](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#configure-require_approval-on-a-tool)).
toolbox MCP 端點 <strong>不會封鎖</strong>. 對該工具的呼叫，因此代理仍可在無人 **徵求同意的情況下呼叫該工具。系統提示中的「永遠先徵求同意」之類句子**
`tools/call` 同樣不會強制執行任何事。執行代理的程式碼必須暫停、詢問
使用者，並只在得到肯定答覆後繼續。請參閱
強制執行工具核准
代理框架有幫助，但它們並不是檢查機制：
[在 Python 中，](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/use-toolbox-hosted-agent#enforce-tool-approval).

會在你沒有設定

- 時讀取工具的 `FoundryToolbox` 中繼資料 `require_approval` ，並將對該工具的呼叫轉為
  在 .NET 中， `approval_mode`會包裝
  `mcp_approval_request`.
- 工具，令其產生 `AddFoundryToolboxes` 核准要求，而不是執行工具。 `always` 兩者都只會
  建立

要求。仍然需要有人向使用者顯示要求 **並傳回答覆。在這些範例中，這由呼叫端負責，而決定** 則由一個可供測試的小型函式作出：
只有當你輸入
或

- 時才會核准。 `y` 其他任何內容都會 `yes`.
- 拒絕 **，包括空白行。** 如果沒有可供詢問的人，它會
- 拒絕 **，例如輸入已被重新導向，或** 程式正在 CI 中執行 (。
  如果要求並未收到，或缺少工具名稱，或).
- 引數不是 JSON 物件，它會 <strong>拒絕</strong> 該要求。
  它會在同一個對話中，以相符的
- 傳回答覆 `mcp_approval_response` 。
  `approval_request_id`Python (`previous_response_id`).

，精簡版；完整版本亦會列印拒絕原因 (`approval.py`.NET):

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

遵循相同規則，使用 (`ApprovalGate.cs`) 不要關閉回應儲存 `ApprovalGate.Decide`.

> [!IMPORTANT]
> **託管代理會保留每個待處理的.** 核准要求，以便將你的答覆與該要求配對。如果呼叫端傳送
> ，Python 主機就不會儲存該狀態，因此你的
> `"store": false`答覆無法配對。範例絕不會設定
> `mcp_approval_response` Learn 建議使用 `store`.

除非你的執行階段可以暫停、 `require_approval: never` 收集答覆並繼續執行。這些範例可以做到，因此會保留
。請將此做法與課程中其他核准相關內容比較：
`always`核准指引載於

- 在用戶端加入 LLM [具型別的](../../03-GettingStarted/03-llm-client/README.md).
- 核准載於`yes` 課程 5.13 [核准是你的代理的責任](../mcp-foundry-agent-integration/README.md).
- [載於課程 3.16。](../../03-GettingStarted/16-foundry-toolbox/README.md#approval-is-your-agents-job)
  此
- 安全性模組 [固定 toolbox 版本](../../02-Security/README.md).

## 每次變更 toolbox 都會建立一個新的不可變

版本 **管理 toolbox 版本**
([第一個版本會成為 toolbox 的](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#manage-toolbox-versions)).
。較新版本不會 `default_version`自動套用至代理，除非你
將其中一個版本升級為預設版本
[toolbox 有兩個端點](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#promote-a-version-to-default).

取得 toolbox MCP 端點
([角色](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#get-the-toolbox-mcp-endpoint)):

| 端點 | 行為 | 消費者 |
| --- | --- | --- |
| 一律提供目前的 | `{project_endpoint}/toolboxes/{name}/mcp?api-version=v1` | 開發人員 `default_version` |
| 只提供指定版本 | `{project_endpoint}/toolboxes/{name}/versions/{version}/mcp?api-version=v1` | 選擇合適的端點 |

選擇 toolbox 端點
([使用預設版本](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/use-toolbox-hosted-agent#choose-the-toolbox-endpoint)):

- <strong>消費者端點</strong> (。升級至新版本會變更)代理的工具，而無需重新部署。兩個範例預設都採用此方式。
  固定使用某個版本
- <strong>開發人員端點</strong> (。代理會繼續使用相同工具，)直至你變更其設定為止。你可以用這種方式測試某個版本，再將其
  升級，或逐一代理推出變更。
  在 Python 範例中，設定

為 `TOOLBOX_ENDPOINT` 開發人員端點即可固定版本；此設定的優先次序高於
。 .NET 範例 `TOOLBOX_NAME`使用
及 toolbox 名稱連線至消費者 `AddFoundryToolboxes` 端點，並使用預設版本。
在大型 toolbox 中尋找工具

## 當 toolbox 包含大量工具時，將所有工具說明傳送給模型

會浪費上下文，亦會增加選錯工具的可能性。
工具搜尋
[可解決這個問題。將](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/tool-search)
加入 toolbox，或在 Foundry Toolkit 中選取 `{"type": "toolbox_search"}` 工具 **搜尋
。然後** 會隱藏 toolbox 的工具，並 `tools/list` 改為傳回兩個輔助工具
工具搜尋的運作方式
([會接收自然語言](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/tool-search#how-tool-search-works)):

- `tool_search` 查詢及可選的 `query` 預設值為 5，最多 10 `limit`
  (，並傳回最符合的工具定義，) 按 BM25 排序。
  會按名稱執行已找到的工具。
- `call_tool` Learn 建議在 toolbox 有超過 10 至 15 個工具時使用工具搜尋。若要讓

重要工具更容易找到，請在工具上設定
或 `pin` 微調工具探索 `additional_search_text` 核准仍然適用：呼叫端的檢查會顯示
([實際](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/tool-search#fine-tune-tool-discovery)).

工具名稱及 **核准要求中的引數，因此核准前請仔細閱讀。範例無需修改程式碼即可使用工具搜尋。** 代表使用者登入
你的代理一律使用本身的 Entra 身分登入 toolbox
`call_tool` 你在本機執行時使用的開發人員憑證

## 。部分下游工具亦需要

知道 (是哪位使用者
提出要求，例如只讀取該使用者的電郵或)檔案。你可以在工具的
專案連線 **中設定，而非在代理** 程式碼中設定
設定 Microsoft Entra 使用者委派 <strong>為連線選擇驗證類型</strong>, 選擇驗證類型
驗證類型 ([代表誰執行](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/configure-user-delegation#configure-microsoft-entra-user-delegation)).

備註
([Foundry 或代理身分代表使用者執行](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/configure-user-delegation#choose-an-authentication-type)):

| 使用代理傳入要求中的使用者內容 | 預覽 | 代理身分代表使用者執行 |
| --- | --- | --- |
| `UserEntraToken` | 需要 | 端點配置 |
| `AgentOnBehalfOfUser` (<strong>使用者會在對話期間登入工具</strong>) | 使用者會完成個別的 OAuth 同意程序 | 文字替代內容 `AgentBlueprint` 使用者登入用戶端應用程式，該應用程式會將 |
| `OAuth2` | 要求傳送至託管代理。代理會使用自己的權杖及要求的呼叫 ID 呼叫 toolbox。 | toolbox 會查找工具的連線，取得該使用者的 |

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

*委派權杖，然後呼叫下游工具。工具只會傳回該使用者:* 可查看的資料。
請記住以下規則：
託管代理整合會將要求的呼叫 ID 傳遞至 toolbox，供
你
在

標頭

- 中使用。切勿將其寫死或重用其他要求的呼叫 ID。
  即使在 toolbox 中，OpenAPI 工具亦不支援 OAuth 身分傳遞 (。請使用匿名、金鑰式或受管理身分驗證。 `x-agent-foundry-call-id` 使用兩個不同的使用者進行測試，並確認每人只會看到自己的資料。)切勿記錄權杖或同意連結。
  如要了解相關概念，請參閱
- [使用者委派選項](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/openapi#understand-limitations),
  及
  將代理連線至 toolbox
- 預覽功能
  以下 toolbox 功能仍屬

預覽
[功能可能會有所變更，而且可能不會](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/user-delegation#user-delegation-options)
在所有區域提供：
[本課程使用 Azure 付費資源](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/tool-authentication#3-connect-the-agent-to-the-toolbox).

## 需要 Azure 訂閱

託管代理會使用 **Foundry Toolbox**. 提供工具
建立託管代理

- <strong>技能</strong> (<strong>預覽</strong>):
  [技能](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/skills).
- <strong>受管理的連接器</strong> (<strong>預覽</strong>)：由
  [連接器命名空間](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/connectors).
- <strong>長時間執行的工作</strong> (<strong>預覽</strong>):
  [長時間執行的作業](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/model-context-protocol#long-running-operations-preview).
  Learn 將此功能連結至 MCP 規格 `2025-11-25`本課程
  尚未針對 `2026-07-28`；請參閱
  [#1334](https://github.com/microsoft/mcp-for-beginners/issues/1334).
- **`AgentOnBehalfOfUser`** 驗證 (<strong>預覽</strong>)：請參閱
  [以使用者身份登入](#sign-in-on-the-users-behalf).

範例不依賴任何預覽功能。

## 執行範例

1. 建立或重用至少包含一項工具的工具箱。若要查看核准檢查
   是否正常運作，請將一項工具標記為 `require_approval=always`。請按照
   [取得工具箱端點](../../03-GettingStarted/16-foundry-toolbox/README.md#get-the-toolbox-endpoint)
   ，詳情請參閱第 3.16 課。
2. 按照 [Python README](python/README.md) 或
   [.NET README](dotnet/README.md) 進行設定 `.env`，啟動代理程式並執行
   呼叫端。
3. 提出一個需要使用核准工具的問題。先回答 `n` ，並確認
   工具不會執行。然後再提出問題並回答 `y`.
4. 執行離線測試。這些測試會在不使用 Azure 的情況下檢查核准規則。

## 其他語言

Microsoft 維護的工具箱整合僅適用於 **Python 和 .NET** ，因此本
課程不包含 TypeScript、Java 或 Rust 範例。其他語言
需要一般的 MCP Streamable HTTP 用戶端，以及專屬的 Entra 登入方式，以便
`https://ai.azure.com/.default`，並自行實作託管代理程式
執行階段合約
([使用包含託管代理程式的工具箱](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/use-toolbox-hosted-agent)).
其他語言的範例已列入計劃，現正等待針對
MCP 規格進行測試 `2026-07-28`；請在
[#1334](https://github.com/microsoft/mcp-for-beginners/issues/1334).

## 完成後清理

刪除你建立的資源，以免繼續付費。使用
[Azure Developer CLI](https://learn.microsoft.com/en-us/azure/developer/azure-developer-cli/install-azd)
(`azd` 1.25 或更新版本，並搭配 `microsoft.foundry` 擴充功能):

1. 停止本機代理程式 (Ctrl+C) 檔案。如果你執行的是 Python 主機，也可以刪除其本機狀態資料夾 `.env`
   ，或位於
   (`~/.agentserver/state_stores`的資料夾 `AGENTSERVER_STATE_ROOT`).
2. 刪除工具箱。之後其端點將停止運作：

   ```bash
   azd ai toolbox list
   azd ai toolbox delete <toolbox-name> --force
   ```

   如果工具箱是在你的 `azure.yaml`, `azd deploy --all`
   中宣告，系統會再次建立；也請從 `azure.yaml` 中移除。
3. 刪除只為本課程建立的任何連線：

   ```bash
   azd ai connection delete <connection-name> --force
   ```

4. 如果 `azd` 為本課程建立了 Foundry 專案，請從 `azd down` 執行
   所在的資料夾。這會永久刪除專案的資源群組及
   其中所有內容，因此不要對共用專案執行。如果你選擇了
   一個 <strong>現有</strong> 專案， `azd down` 則會保留該專案及其資源群組
   ，以及你部署的任何託管代理程式；請另行刪除不再需要的項目
   個別 (，例如在 Foundry 入口網站中).
5. 如果你是專為本課程建立資源群組，也可以在
   Azure 入口網站中刪除。

請參閱 [清除資源](https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/quickstart-toolbox-agent#clean-up-resources).

## 疑難排解

| 症狀 | 檢查事項 |
| --- | --- |
| 代理程式因缺少設定而結束 | 複製 `.env.example` 至 `.env` 並填妥每個值。 |
| 工具箱傳回 HTTP 401 或 403 | 使用 `az login`重新登入，並檢查你在專案中的角色。請參閱 [向工具箱驗證代理程式](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/use-toolbox-hosted-agent#authenticate-the-agent-to-the-toolbox). |
| 代理程式已啟動，但沒有工具 | 檢查 `TOOLBOX_NAME` 並確認預設版本包含工具。請參閱 [疑難排解連線](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/use-toolbox-hosted-agent#troubleshoot-the-connection). |
| 沒有出現核准提示 | 代理程式所用的版本中，該工具未標記為 `require_approval=always` 。請檢查版本，或將其固定。 |
| 核准答覆遭拒 | 呼叫端在新對話中傳送答案，或儲存功能已關閉。請使用 `previous_response_id` 傳送答案，並且不要將 `store` 設定為 `false`. |
| 呼叫端未經詢問便拒絕 | 輸入內容並非互動式 (管道輸入或 CI)。請在終端機中執行呼叫端。 |
| 其他問題 | 請參閱 [第 3.16 課的疑難排解](../../03-GettingStarted/16-foundry-toolbox/README.md#troubleshooting) 及 [疑難排解](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#troubleshoot)。切勿在支援要求中包含權杖。 |

## 檢查你是否理解

1. 工具已標記為 `require_approval=always`。甚麼可阻止未經核准的呼叫？
   *你的程式碼：呼叫端會詢問使用者，只有明確回答「是」才會核准。
   工具箱端點不會封鎖呼叫.*
2. 你的呼叫端在沒有終端機的 CI 環境中執行。核准檢查應該怎樣做？
   *拒絕呼叫.*
3. 你建立了工具箱的第 3 版，但代理程式仍使用第 2 版。原因是甚麼？
   *第 3 版尚未升級為預設版本。請將其升級，或將代理程式固定至
   第 3 版開發人員端點.*
4. 何時應啟用工具搜尋？ *當工具箱包含許多工具時 (Learn
   建議超過 10–15 個).*

## 摘要和下一步

你執行了一個託管代理程式，其工具來自 Foundry 工具箱，並且
在自己的程式碼中加入了核准檢查，因為工具箱不會強制執行
`require_approval`。你亦了解如何固定版本、搜尋大型工具箱，
以及以使用者身份登入。請記得 [清理](#clean-up-when-you-finish),
然後返回 [進階主題總覽](../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件由 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻譯而成。雖然我們致力於確保準確性，但請注意，機器自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議進行專業人工翻譯。我們不對因使用本翻譯而產生的任何誤解或誤釋承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->