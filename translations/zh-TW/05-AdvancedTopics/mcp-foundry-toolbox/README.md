# 使用 Foundry Toolbox 建置代管代理程式

**選用－需要雲端.** 本課程不包含在免費初學者課程路徑中。

**第 5 階段 · 進階 · 選用.** **預估時間:** 60–90 分鐘，
不含雲端資源佈建時間。 **先修課程:**
[什麼是 Foundry Toolbox？](../../03-GettingStarted/16-foundry-toolbox/README.md)
(第 3.16 課) 以及
[將 MCP 整合至 Foundry 代理程式](../mcp-foundry-agent-integration/README.md)
(第 5.13 課).

> [!WARNING]
> **需要 Azure (付費資源).** 您需要 Azure 訂用帳戶、
> [Microsoft Foundry](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/toolbox-overview)
> 專案（含 toolbox）以及已部署的模型。這些資源在存在期間可能會產生費用
> 。如果您正在修讀免費初學者課程路徑，請略過本課；課程後續內容並不依賴本課
> 。完成後，請依照
> [完成後清除資源](#clean-up-when-you-finish).

<!-- Separate callouts. -->

> 本課程採用 [MCP 規格 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**代管端點注意事項:** 此目標適用於本課程的本機程式碼與
工具，而非 Microsoft 的代管服務。本課程無法確認代管的 Foundry Toolbox 端點使用哪個 MCP
版本，且本課程尚未
使用該端點進行測試 `2026-07-28`。此處的範例會透過 Microsoft 的代理程式程式庫呼叫 toolbox
，因此不會顯示通訊協定版本。
在依賴任何 `2026-07-28` 行為之前，請查看
[Foundry Toolbox 說明文件](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/toolbox-overview)
並執行
[第 3.16 課的清單指令碼](../../03-GettingStarted/16-foundry-toolbox/README.md#step-3-list-tools-with-python),
，該指令碼會顯示 toolbox 協商使用的版本。請在
[#1334](https://github.com/microsoft/mcp-for-beginners/issues/1334).

## 您將學到什麼

完成本課後，您將能夠：

- 在 Python 或 .NET 中執行代管代理程式，並從 Foundry
  toolbox 取得工具。
- 說明 `require_approval=always` 本身不會阻止工具呼叫，並
  新增呼叫端核准檢查，先詢問使用者。
- 將代理程式固定至某個 toolbox 版本，並說明如何升級版本。
- 說明何時應為大型 toolbox 啟用工具搜尋。
- 說明 toolbox 如何代表使用者向下游工具進行驗證。

## Toolkit、Toolbox 和 bridge 是不同的項目

**Foundry Toolkit** 是 VS Code 擴充功能，可產生下列項目的起始程式碼：
toolbox。 **Foundry Toolbox** 是本課使用的受管理 MCP 端點。
**MCP bridge** （見 [第 5.13 課](../mcp-foundry-agent-integration/README.md) ）
是一種課程中的模式，由您自己的程式碼將 MCP 工具傳遞給代理程式。請參閱
[比較表](../../03-GettingStarted/07-aitk/README.md#toolkit-vs-toolbox-vs-bridge)
以及下列詞彙表項目：
[Foundry Toolkit](../../00-Introduction/glossary.md#foundry-toolkit),
[Foundry Toolbox](../../00-Introduction/glossary.md#foundry-toolbox) 和
[MCP bridge](../../00-Introduction/glossary.md#mcp-bridge).

## 範例的組成方式

每個範例都包含兩個程式：

- 一個 <strong>代管代理程式</strong> ，在
  `http://localhost:8088`上提供 Responses 通訊協定服務。它會透過 MCP 連線至您的 toolbox，使用
  Microsoft Entra 權杖，並讓模型選擇工具。
- 一個小型 <strong>呼叫端</strong> ，會將問題傳送給代理程式。當代理程式想要
  執行需要核准的工具時，呼叫端會顯示工具名稱和
  引數並詢問您 `y/N` ，然後才會執行任何操作。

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

*文字替代說明:* 您向呼叫端提出問題，呼叫端再將問題傳送給
代管代理程式。代理程式會列出 toolbox 的工具。當模型選取需要核准的
工具時，代理程式會傳回核准要求，而不會
呼叫該工具。呼叫端會顯示工具名稱和引數，並詢問您是否 `y`.
核准。呼叫端會在相同的對話中傳回您的回答。只有在您核准時，代理程式才會呼叫工具；
否則，它會不使用工具直接回答。

| 語言 | 代管代理程式 | 呼叫端 | 核准檢查 |
| --- | --- | --- | --- |
| Python | [`python/main.py`](../../../../05-AdvancedTopics/mcp-foundry-toolbox/python/main.py) | [`python/caller.py`](../../../../05-AdvancedTopics/mcp-foundry-toolbox/python/caller.py) | [`python/approval.py`](../../../../05-AdvancedTopics/mcp-foundry-toolbox/python/approval.py) |
| .NET | [`dotnet/HostedAgent/Program.cs`](../../../../05-AdvancedTopics/mcp-foundry-toolbox/dotnet/HostedAgent/Program.cs) | [`dotnet/Caller/Program.cs`](../../../../05-AdvancedTopics/mcp-foundry-toolbox/dotnet/Caller/Program.cs) | [`dotnet/Caller/ApprovalGate.cs`](../../../../05-AdvancedTopics/mcp-foundry-toolbox/dotnet/Caller/ApprovalGate.cs) |

設定和執行步驟請參閱 [Python README](python/README.md) 和
[.NET README](dotnet/README.md).

## 核准是您程式碼的責任

在 toolbox 中，您可以將工具標記為 `require_approval=always`
([設定 require_approval 於工具上](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#configure-require_approval-on-a-tool)).
該設定屬於 <strong>中繼資料</strong>. toolbox MCP 端點 <strong>不會封鎖</strong>
`tools/call` 該工具的呼叫，因此代理程式仍可在無人
詢問的情況下呼叫它。系統提示中的「一律先詢問」之類句子也不會
強制執行任何檢查。執行代理程式的程式碼必須暫停、詢問
使用者，並且只在收到肯定答覆後才繼續。請參閱
[強制執行工具核准](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/use-toolbox-hosted-agent#enforce-tool-approval).

代理程式架構雖然有幫助，但它們本身並不是檢查機制：

- 在 Python 中， `FoundryToolbox` 會讀取工具的 `require_approval` 中繼資料
  （如果您未設定 `approval_mode`），並將該工具的呼叫轉為
  `mcp_approval_request`.
- 在 .NET 中， `AddFoundryToolboxes` 會包裝 `always` 工具，讓它們產生
  核准要求，而不是直接執行。

兩者都只會 <strong>建立</strong> 要求。仍然需要有人將它顯示給使用者
並傳回答覆。在這些範例中，這個角色由呼叫端負責，而決策
則由一個您可以測試的小型函式做出：

- 只有在您輸入 `y` 或 `yes`.
- 時才會核准。 <strong>拒絕</strong> 其他所有情況，包括輸入空白行。
- 它會 <strong>拒絕</strong> 無人可詢問時的要求 (例如，輸入透過管道傳入，或
  程式在 CI 中執行).
- 它會 <strong>拒絕</strong> 未收到的要求，或缺少工具名稱，或
  引數不是 JSON 物件的要求。
- 它會在相同的對話中，以符合要求的 `mcp_approval_response` 傳送答覆
  `approval_request_id`。 (`previous_response_id`).

Python (`approval.py`，精簡版；完整版本也會顯示拒絕原因):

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
> **請勿關閉回應儲存.** 代管代理程式會保留每個待處理的
> 核准要求，以便將您的答覆與其配對。如果呼叫端傳送
> `"store": false`，Python 主機就不會儲存該狀態，而您的
> `mcp_approval_response` 答覆便無法配對。範例不會設定 `store`.

Learn 建議使用 `require_approval: never` 除非您的執行階段可以暫停、
收集答覆並繼續執行。這些範例具備此能力，因此會保留
`always`。請將此作法與課程中其他核准相關內容比較：

- 核准指引位於 [在用戶端加入 LLM](../../03-GettingStarted/03-llm-client/README.md).
- 具型別的`yes` 核准位於 [第 5.13 課](../mcp-foundry-agent-integration/README.md).
- [核准是代理程式的責任](../../03-GettingStarted/16-foundry-toolbox/README.md#approval-is-your-agents-job)
  位於第 3.16 課。
- 請參閱 [安全性模組](../../02-Security/README.md).

## 固定 toolbox 版本

每次變更 toolbox 都會建立新的不可變 <strong>版本</strong>
([管理 toolbox 版本](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#manage-toolbox-versions)).
第一個版本會成為 toolbox 的 `default_version`。後續版本不會
套用至代理程式，直到您
[將其中一個升級為預設版本](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#promote-a-version-to-default).

toolbox 有兩個端點
([取得 toolbox MCP 端點](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#get-the-toolbox-mcp-endpoint)):

| 角色 | 端點 | 行為 |
| --- | --- | --- |
| 取用端 | `{project_endpoint}/toolboxes/{name}/mcp?api-version=v1` | 一律提供目前的 `default_version` |
| 開發者 | `{project_endpoint}/toolboxes/{name}/versions/{version}/mcp?api-version=v1` | 提供指定的確切版本 |

選擇適合的端點
([選擇 toolbox 端點](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/use-toolbox-hosted-agent#choose-the-toolbox-endpoint)):

- <strong>使用預設版本</strong> (取用端點)。升級新版本會變更
  代理程式的工具，無須重新部署。兩個範例預設都採用此方式。
- <strong>固定某個版本</strong> (開發者端點)。代理程式會維持相同的工具
  ，直到您變更其設定為止。您可以用此方式測試版本，再將
  其升級，或逐一將變更推出至各個代理程式。

在 Python 範例中，設定 `TOOLBOX_ENDPOINT` 為
開發者端點即可固定版本；此設定的優先順序高於 `TOOLBOX_NAME`。.NET 範例
使用 `AddFoundryToolboxes` 搭配 toolbox 名稱，連線至取用端
點並使用預設版本。

## 在大型 toolbox 中尋找工具

toolbox 包含許多工具時，將所有工具說明傳送給模型
會浪費上下文，也更容易導致錯誤選擇。
[工具搜尋](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/tool-search)
可解決這個問題。將 `{"type": "toolbox_search"}` 加入 toolbox，或在 Foundry Toolkit 中選取 **工具
搜尋** 。接著， `tools/list` 會隱藏 toolbox 的工具，並
改為傳回兩個輔助工具
([工具搜尋的運作方式](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/tool-search#how-tool-search-works)):

- `tool_search` 會接收自然語言 `query` 以及選用的 `limit`
  (預設為 5，最多 10 個) ，並傳回最符合條件的工具定義，
  依 BM25 排序。
- `call_tool` 會依名稱執行已探索到的工具。

Learn 建議在 toolbox 超過 10–15 個工具時使用工具搜尋。若要讓
重要工具更容易被找到，請設定 `pin` 或 `additional_search_text` 工具上的設定
([微調工具探索](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/tool-search#fine-tune-tool-discovery)).

核准檢查仍然適用：呼叫端的檢查會看到 <strong>實際的</strong> 工具名稱和
核准要求中的引數，因此核准前請仔細閱讀。
`call_tool` 這些範例無須變更程式碼即可使用工具搜尋。

## 代表使用者登入

您的代理程式一律使用自己的 Entra 身分向 toolbox 登入 (您的
本機執行時所用的開發者認證)。有些下游工具也需要
知道 <strong>提出要求的使用者</strong> 是誰，例如只讀取該使用者的郵件或
檔案。您要在工具的 <strong>專案連線</strong>, 中設定此項目，而非在代理程式
程式碼中 ([設定 Microsoft Entra 使用者委派](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/configure-user-delegation#configure-microsoft-entra-user-delegation)).

為連線選擇驗證類型
([選擇驗證類型](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/configure-user-delegation#choose-an-authentication-type)):

| 驗證類型 | 執行動作的身分 | 注意事項 |
| --- | --- | --- |
| `UserEntraToken` | Foundry 或代理程式身分，代表使用者執行 | 使用傳入代理程式要求中的使用者內容 |
| `AgentOnBehalfOfUser` (<strong>預覽</strong>) | 代理程式身分，代表使用者執行 | 需要 `AgentBlueprint` 端點配置 |
| `OAuth2` | 使用者在對話期間登入工具 | 使用者需另外完成 OAuth 同意程序 |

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

*文字替代說明:* 使用者登入用戶端應用程式，該應用程式會將
要求傳送給代管代理程式。代理程式使用自己的權杖呼叫 toolbox，並傳入
要求的呼叫 ID。toolbox 會查詢工具的連線、取得該使用者的
委派權杖，並呼叫下游工具。工具只會傳回
該使用者有權檢視的資料。

請記住以下規則：

- 代管代理程式整合會將要求的呼叫 ID 傳給 toolbox，供
  您使用 (標頭中的 `x-agent-foundry-call-id` 值)。切勿將其寫死或重複使用
  其他要求中的值。
- [OpenAPI 工具不支援 OAuth 身分傳遞](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/openapi#understand-limitations),
  即使在 toolbox 中也是如此。請使用匿名、以金鑰為基礎或受控識別
  驗證方式。
- 請使用兩位不同的使用者進行測試，並確認每位使用者只能看到自己的資料。
  請勿記錄權杖或同意連結。

概念說明請參閱
[使用者委派選項](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/user-delegation#user-delegation-options)
以及
[將代理程式連線至 toolbox](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/tool-authentication#3-connect-the-agent-to-the-toolbox).

## 預覽功能

這些 toolbox 功能目前處於 <strong>預覽</strong>. 它們可能會變更，而且不一定
適用於所有區域：

- <strong>技能</strong> (<strong>預覽</strong>):
  [技能](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/skills).
- <strong>受管理的連接器</strong> (<strong>預覽</strong>)：由
  [連接器命名空間](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/connectors).
- <strong>長時間執行的工作</strong> (<strong>預覽</strong>):
  [長時間執行的作業](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/model-context-protocol#long-running-operations-preview).
  Learn 將此功能連結至 MCP 規格 `2025-11-25`。本課程
  尚未針對 `2026-07-28`進行測試；請參閱
  [#1334](https://github.com/microsoft/mcp-for-beginners/issues/1334).
- **`AgentOnBehalfOfUser`** 驗證 (<strong>預覽</strong>)：請參閱
  [代表使用者登入](#sign-in-on-the-users-behalf).

這些範例不依賴任何預覽功能。

## 執行範例

1. 建立或重複使用至少有一項工具的工具箱。若要查看核准檢查是否
   正常運作，請將一項工具標記為 `require_approval=always`。請依照
   [取得工具箱端點](../../03-GettingStarted/16-foundry-toolbox/README.md#get-the-toolbox-endpoint)
   第 3.16 課中的說明操作。
2. 請依照 [Python README](python/README.md) 或
   [.NET README](dotnet/README.md) 中的說明設定 `.env`，啟動代理程式並執行
   呼叫端。
3. 提出需要使用核准工具的問題。回答 `n` ，並確認
   工具不會執行。接著再次提問並回答 `y`.
4. 執行離線測試。這些測試會在不使用 Azure 的情況下檢查核准規則。

## 其他語言

Microsoft 僅維護適用於 **Python 和 .NET** 的工具箱整合，因此本
課程不包含 TypeScript、Java 或 Rust 範例。若要使用其他語言，
需要使用純 MCP Streamable HTTP 用戶端，並自行透過 Entra 登入以
`https://ai.azure.com/.default`及自行實作託管代理程式的
執行階段合約
([使用具有託管代理程式的工具箱](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/use-toolbox-hosted-agent)).
其他語言的範例已列入計畫。目前正等待依據
MCP 規格 `2026-07-28`進行測試；請在
[#1334](https://github.com/microsoft/mcp-for-beginners/issues/1334).

## 完成後清除資源

刪除您建立的資源，以免繼續產生費用。請使用
[Azure Developer CLI](https://learn.microsoft.com/en-us/azure/developer/azure-developer-cli/install-azd)
(`azd` 1.25 或更新版本，以及 `microsoft.foundry` 擴充功能):

1. 停止本機代理程式 (Ctrl+C) 並刪除您的 `.env`
   檔案。如果您執行的是 Python 主機，也可以刪除其本機狀態資料夾
   (`~/.agentserver/state_stores`，或刪除位於 `AGENTSERVER_STATE_ROOT`).
2. 刪除工具箱。之後其端點將停止運作：

   ```bash
   azd ai toolbox list
   azd ai toolbox delete <toolbox-name> --force
   ```

   如果工具箱是在您的 `azure.yaml`, `azd deploy --all`
   中宣告，該項操作會再次建立它；也請將它從 `azure.yaml` 中移除。
3. 刪除僅為本課程建立的任何連線：

   ```bash
   azd ai connection delete <connection-name> --force
   ```

4. 如果 `azd` 是為本課程建立 Foundry 專案，請從 `azd down` 執行
   該資料夾中的指令。這會永久刪除專案的資源群組及其中
   的所有內容，因此請勿對共用專案執行此操作。如果您選取的是
   現有 <strong>專案</strong> ， `azd down` 則會保留專案、其資源群組
   以及您部署的任何託管代理程式；請另外刪除不再需要的資源
   ； (例如，在 Foundry 入口網站中).
5. 如果您建立的資源群組僅供本課程使用，也可以改在
   Azure 入口網站中將其刪除。

請參閱 [清除資源](https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/quickstart-toolbox-agent#clean-up-resources).

## 疑難排解

| 症狀 | 檢查項目 |
| --- | --- |
| 代理程式因缺少設定而結束 | 複製 `.env.example` 到 `.env` 並填入每個值。 |
| 工具箱傳回 HTTP 401 或 403 | 使用 `az login`重新登入，並檢查您在專案中的角色。請參閱 [將代理程式驗證至工具箱](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/use-toolbox-hosted-agent#authenticate-the-agent-to-the-toolbox). |
| 代理程式已啟動，但沒有任何工具 | 檢查 `TOOLBOX_NAME` 以及預設版本是否包含工具。請參閱 [疑難排解連線](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/use-toolbox-hosted-agent#troubleshoot-the-connection). |
| 未出現核准提示 | 該工具在代理程式使用的版本中並未標記為 `require_approval=always` 。請檢查版本，或將版本固定。 |
| 核准答覆遭拒 | 呼叫端在新的對話中傳送答覆，或未啟用儲存功能。請使用 `previous_response_id` 傳送答覆，且不要將 `store` 設為 `false`. |
| 呼叫端未詢問便直接拒絕 | 輸入不是互動式的 (（透過管線傳入或在 CI 中執行）)。請在終端機中執行呼叫端。 |
| 其他問題 | 請參閱 [第 3.16 課的疑難排解](../../03-GettingStarted/16-foundry-toolbox/README.md#troubleshooting) 以及 [疑難排解](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#troubleshoot)。請勿在支援請求中包含權杖。 |

## 確認您是否理解

1. 某項工具已標記為 `require_approval=always`。什麼機制會阻止未經核准的呼叫？
   *您的程式碼：呼叫端會詢問使用者，只有明確回答是才會核准。
   工具箱端點不會封鎖呼叫.*
2. 您的呼叫端在沒有終端機的 CI 環境中執行。核准檢查應該怎麼做？
   *拒絕呼叫.*
3. 您建立了工具箱的第 3 版，但代理程式仍使用第 2 版。原因是什麼？
   *第 3 版尚未升級為預設版本。請將其升級，或將代理程式固定至
   第 3 版開發人員端點.*
4. 何時應該開啟工具搜尋？ *工具箱中有許多工具時 (Learn
   建議工具數量超過 10–15 個時).*

## 摘要與下一步

您執行了從 Foundry 工具箱取得工具的託管代理程式，並且
在自己的程式碼中加入核准檢查，因為工具箱不會強制執行
`require_approval`。您也了解如何固定版本、搜尋大型工具箱，
以及代表使用者登入。記得 [清除資源](#clean-up-when-you-finish),
，然後返回 [進階主題總覽](../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
此文件已使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們努力追求準確性，但請注意自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應視為權威來源。對於關鍵資訊，建議採用專業人工翻譯。我們不對因使用此翻譯所產生的任何誤解或誤譯承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->