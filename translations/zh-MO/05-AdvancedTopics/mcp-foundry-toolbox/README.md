# 使用 Foundry Toolbox 建立託管代理程式

**可選－需要雲端.** 本課程不屬於免費初學者學習路徑。

**階段 5 · 進階 · 可選.** **預計時間:** 60–90 分鐘，
不包括佈建雲端資源的時間。 **先備知識:**
[甚麼是 Foundry Toolbox？](../../03-GettingStarted/16-foundry-toolbox/README.md)
(第 3.16 課) 以及
[將 MCP 整合至 Foundry 代理程式](../mcp-foundry-agent-integration/README.md)
(第 5.13 課).

> [!WARNING]
> **需要 Azure (付費資源).** 你需要 Azure 訂閱、一個
> [Microsoft Foundry](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/toolbox-overview)
> 專案（內含 toolbox）及已部署的模型。這些資源在存續期間可能會產生費用
> 。如果你正在修讀免費初學者學習路徑，請跳過本課程；課程後續內容不會依賴本課程。完成後，請按照
> 指示
> [完成後清理](#clean-up-when-you-finish).

<!-- Separate callouts. -->

> 本課程以 [MCP 規格 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**託管端點注意事項:** 此目標適用於本課程的本機程式碼及
工具，而非 Microsoft 的託管服務。本課程不會確認託管 Foundry Toolbox 端點使用哪個 MCP
修訂版本，亦未有
針對 `2026-07-28`進行測試。此處的範例會透過 Microsoft 的代理程式程式庫呼叫 toolbox
，因此不會列印通訊協定版本。
在依賴任何 `2026-07-28` 行為之前，請查閱
[Foundry Toolbox 文件](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/toolbox-overview)
，並執行
[第 3.16 課的清單指令碼](../../03-GettingStarted/16-foundry-toolbox/README.md#step-3-list-tools-with-python),
，該指令碼會列印你的 toolbox 協商使用的版本。請在
[#1334](https://github.com/microsoft/mcp-for-beginners/issues/1334).

## 你將學到的內容

完成本課程後，你將能夠：

- 在 Python 或 .NET 中執行託管代理程式，並從 Foundry toolbox
  取得其工具。
- 展示 `require_approval=always` 本身不會阻止工具呼叫，並
  加入呼叫端一側的核准檢查，先詢問使用者。
- 將代理程式固定至某個 toolbox 版本，並解釋版本升級的運作方式。
- 說明何時應為大型 toolbox 啟用工具搜尋。
- 說明 toolbox 如何代表使用者登入下游工具。

## Toolkit、Toolbox 和 bridge 是不同的東西

**Foundry Toolkit** 是一個 VS Code 擴充功能，可產生入門程式碼以建立
toolbox。 **Foundry Toolbox** 是本課程使用的受管理 MCP 端點。
**MCP bridge** 在 [第 5.13 課](../mcp-foundry-agent-integration/README.md) 中
是一種課程模式，由你自己的程式碼將 MCP 工具傳遞給代理程式。請參閱
[比較表](../../03-GettingStarted/07-aitk/README.md#toolkit-vs-toolbox-vs-bridge)
及詞彙表中有關
[Foundry Toolkit](../../00-Introduction/glossary.md#foundry-toolkit),
[Foundry Toolbox](../../00-Introduction/glossary.md#foundry-toolbox) 和
[MCP bridge](../../00-Introduction/glossary.md#mcp-bridge).

## 範例的組成方式

每個範例都包含兩個程式：

- 一個 <strong>託管代理程式</strong> ，透過
  `http://localhost:8088`提供 Responses 通訊協定服務。它會透過 MCP 連線至你的 toolbox，並使用
  Microsoft Entra 權杖，讓模型選擇工具。
- 一個小型 <strong>呼叫端</strong> ，會向代理程式傳送問題。當代理程式想要執行需要核准的工具時，呼叫端會顯示工具名稱及
  引數，並詢問你是否
  要在執行前核准。 `y/N` 文字描述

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

*：:* 你向呼叫端提出問題，而呼叫端會將問題傳送至
託管代理程式。代理程式會列出 toolbox 的工具。當模型選取需要核准的
工具時，代理程式會傳回核准要求，而不會
呼叫該工具。呼叫端會向你顯示工具名稱和引數，並詢問你是否 `y`.
核准。它會在同一段對話中傳回你的回答。只有在你核准後，代理程式才會呼叫工具；否則會在不使用工具的情況下回答。
。

| 語言 | 託管代理程式 | 呼叫端 | 核准檢查 |
| --- | --- | --- | --- |
| Python | [`python/main.py`](../../../../05-AdvancedTopics/mcp-foundry-toolbox/python/main.py) | [`python/caller.py`](../../../../05-AdvancedTopics/mcp-foundry-toolbox/python/caller.py) | [`python/approval.py`](../../../../05-AdvancedTopics/mcp-foundry-toolbox/python/approval.py) |
| .NET | [`dotnet/HostedAgent/Program.cs`](../../../../05-AdvancedTopics/mcp-foundry-toolbox/dotnet/HostedAgent/Program.cs) | [`dotnet/Caller/Program.cs`](../../../../05-AdvancedTopics/mcp-foundry-toolbox/dotnet/Caller/Program.cs) | [`dotnet/Caller/ApprovalGate.cs`](../../../../05-AdvancedTopics/mcp-foundry-toolbox/dotnet/Caller/ApprovalGate.cs) |

設定及執行步驟載於 [Python README](python/README.md) 及
[.NET README](dotnet/README.md).

## 核准是你程式碼的責任

在 toolbox 中，你可以將工具標記為 `require_approval=always`
([設定 require_approval 某項工具時](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#configure-require_approval-on-a-tool)).
該設定只是 <strong>中繼資料</strong>. toolbox MCP 端點 <strong>不會封鎖該工具的</strong>
`tools/call` 呼叫，因此代理程式仍可在無人
詢問的情況下呼叫該工具。系統提示中的「一律先詢問」之類句子也不會
強制執行任何事情。執行代理程式的程式碼必須暫停、詢問
使用者，並只在收到肯定答覆後繼續。請參閱
[強制執行工具核准](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/use-toolbox-hosted-agent#enforce-tool-approval).

代理程式架構雖有幫助，但它們並不是檢查機制：

- 在 Python 中， `FoundryToolbox` 會讀取工具的 `require_approval` 中繼資料
  （前提是你沒有設定 `approval_mode`），並將對該工具的呼叫轉換為
  `mcp_approval_request`.
- 在 .NET 中， `AddFoundryToolboxes` 會包裝 `always` 工具，令其產生
  核准要求，而不是直接執行。

兩者都只會 <strong>建立</strong> 要求。仍須有人向使用者顯示要求
並傳回答覆。在這些範例中，這項工作由呼叫端負責，而決定
則由一個小型、可供測試的函式作出：

- 只有在你輸入 `y` 或 `yes`.
- 時，才會核准。 <strong>拒絕</strong> 其他任何輸入，包括空白行。
- 遇到以下情況時，會 <strong>拒絕</strong> 要求：無人可供詢問 (，例如輸入透過管道傳入，或
  程式在 CI 中執行).
- 遇到以下情況時，會 <strong>拒絕</strong> 未收到的要求，或缺少工具名稱或
  引數不是 JSON 物件的要求。
- 它會在同一段對話中，以相符的 `mcp_approval_response` 傳送答覆
  `approval_request_id`。 (`previous_response_id`).

Python (`approval.py`（精簡版；完整版本亦會列印拒絕原因）):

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
> **不要關閉回應儲存.** 託管代理程式會保留每個待處理的核准
> 要求，以便將你的答覆與該要求配對。如果呼叫端傳送
> `"store": false`，Python 主機就不會儲存該狀態，而你的
> `mcp_approval_response` 就無法配對。範例絕不會設定 `store`.

Learn 建議使用 `require_approval: never` ，除非你的執行環境可以暫停、
收集答覆並繼續執行。這些範例可以做到，因此會保留
`always`。請將此做法與課程中其他核准相關內容比較：

- 中的核准指引 [將 LLM 加入用戶端](../../03-GettingStarted/03-llm-client/README.md).
- 具型別的`yes` 核准功能，見 [第 5.13 課](../mcp-foundry-agent-integration/README.md).
- [核准是代理程式的責任](../../03-GettingStarted/16-foundry-toolbox/README.md#approval-is-your-agents-job)
  見第 3.16 課。
- 請參閱 [安全性模組](../../02-Security/README.md).

## 固定 toolbox 版本

每次變更 toolbox 都會建立一個新的、不可變的 <strong>版本</strong>
([管理 toolbox 版本](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#manage-toolbox-versions)).
第一個版本會成為 toolbox 的 `default_version`。之後的版本不會
傳送至代理程式，直至你將其中一個
[升級為預設版本](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#promote-a-version-to-default).

toolbox 有兩個端點
([取得 toolbox MCP 端點](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#get-the-toolbox-mcp-endpoint)):

| 角色 | 端點 | 行為 |
| --- | --- | --- |
| 消費者 | `{project_endpoint}/toolboxes/{name}/mcp?api-version=v1` | 一律提供目前的 `default_version` |
| 開發人員 | `{project_endpoint}/toolboxes/{name}/versions/{version}/mcp?api-version=v1` | 只提供指定的版本 |

選擇合適的端點
([選擇 toolbox 端點](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/use-toolbox-hosted-agent#choose-the-toolbox-endpoint)):

- <strong>使用預設版本</strong> (消費者端點)。升級至新版本會變更
  代理程式的工具，而無須重新部署。兩個範例預設都會採用這種做法。
- <strong>固定某個版本</strong> (開發人員端點)。代理程式會維持使用相同的工具，
  直至你變更其設定。你可以用此方式測試某個版本，然後再將其
  升級，或逐一推出至不同代理程式。

在 Python 範例中，設定 `TOOLBOX_ENDPOINT` 為
開發人員端點，即可固定版本；它的優先級高於 `TOOLBOX_NAME`。 .NET 範例
使用 `AddFoundryToolboxes` 搭配 toolbox 名稱，連線至消費者
端點並使用預設版本。

## 在大型 toolbox 中尋找工具

當 toolbox 包含許多工具時，將所有工具的描述傳送給模型
會浪費內容空間，亦會增加選錯工具的可能性。
[工具搜尋](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/tool-search)
可解決此問題。在 toolbox 中加入 `{"type": "toolbox_search"}` ，或在 Foundry Toolkit 中選取 **工具
搜尋** 。然後 `tools/list` 會隱藏 toolbox 的工具，並
改為傳回兩個輔助工具
([工具搜尋的運作方式](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/tool-search#how-tool-search-works)):

- `tool_search` 會接收自然語言 `query` 及可選的 `limit`
  (（預設為 5，最多 10 個）) ，並傳回最符合的工具定義，
  按 BM25 排序。
- `call_tool` 會按名稱執行已探索的工具。

Learn 建議在 toolbox 包含超過 10–15 個工具時使用工具搜尋。若要讓重要工具更容易被找到，請設定
或 `pin` 至 `additional_search_text` 某項工具
([微調工具探索](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/tool-search#fine-tune-tool-discovery)).

核准檢查仍然適用：呼叫端檢查會顯示 <strong>實際的</strong> 工具名稱及
核准要求中的引數，因此核准前請仔細閱讀。這些範例無須修改程式碼即可使用工具搜尋。
`call_tool` 。

## 代表使用者登入

你的代理程式一律使用自己的 Entra 身份登入 toolbox (（本機執行時使用你的
開發人員認證)）。某些下游工具亦需要
知道 <strong>是哪位使用者</strong> 提出要求，例如只讀取該使用者的郵件或
檔案。你可以在工具的 <strong>專案連線</strong>, 中設定此功能，而不是在代理程式
程式碼中 ([設定 Microsoft Entra 使用者委派](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/configure-user-delegation#configure-microsoft-entra-user-delegation)).

為連線選擇驗證類型
([選擇驗證類型](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/configure-user-delegation#choose-an-authentication-type)):

| 驗證類型 | 執行者 | 備註 |
| --- | --- | --- |
| `UserEntraToken` | Foundry 或代理程式身份代表使用者執行 | 使用傳入代理程式要求中的使用者內容 |
| `AgentOnBehalfOfUser` (<strong>預覽</strong>) | 代理程式身份代表使用者執行 | 需要 `AgentBlueprint` 端點配置 |
| `OAuth2` | 使用者在對話期間登入工具 | 使用者會完成另一個 OAuth 同意程序 |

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
要求傳送至託管代理程式。代理程式使用自己的權杖及該要求的呼叫 ID
呼叫 toolbox。toolbox 會查找工具的連線，取得該使用者的
委派權杖，然後呼叫下游工具。工具只會傳回
該使用者有權查看的資料。

請記住以下規則：

- 託管代理程式整合會將要求的呼叫 ID 傳遞至 toolbox，這項工作由
  你 (代為處理 `x-agent-foundry-call-id` 標頭)。切勿將其硬編碼或重用
  其他要求中的呼叫 ID。
- [OpenAPI 工具不支援 OAuth 身份傳遞](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/openapi#understand-limitations),
  即使在 toolbox 中亦然。請使用匿名、以金鑰為基礎或受管理身份驗證
  方式。
- 使用兩位不同的使用者進行測試，並確認每人只能看到自己的資料。
  切勿記錄權杖或同意連結。

如需了解相關概念，請參閱
[使用者委派選項](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/user-delegation#user-delegation-options)
及
[將代理程式連線至 toolbox](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/tool-authentication#3-connect-the-agent-to-the-toolbox).

## 預覽功能

這些 toolbox 功能目前處於 <strong>預覽</strong>. 狀態。它們可能會變更，而且未必
適用於所有區域：

- <strong>技能</strong> (<strong>預覽</strong>):
  [技能](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/skills).
- <strong>受管理的連接器</strong> (<strong>預覽</strong>)：由以下項目提供支援的受管理 MCP 伺服器
  [連接器命名空間](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/connectors).
- <strong>長時間執行的工作</strong> (<strong>預覽</strong>):
  [長時間執行的操作](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/model-context-protocol#long-running-operations-preview).
  Learn 將此功能連結至 MCP 規格 `2025-11-25`。本課程
  尚未根據 `2026-07-28`；請參閱
  [#1334](https://github.com/microsoft/mcp-for-beginners/issues/1334).
- **`AgentOnBehalfOfUser`** 驗證 (<strong>預覽</strong>)：請參閱
  [代表使用者登入](#sign-in-on-the-users-behalf).

範例不依賴任何預覽功能。

## 執行範例

1. 建立或重複使用一個至少包含一項工具的 toolbox。若要查看核准檢查是否生效，請將一項工具標記為
   若要查看核准檢查是否生效，請將一項工具標記為 `require_approval=always`。請按照
   [取得 toolbox 端點](../../03-GettingStarted/16-foundry-toolbox/README.md#get-the-toolbox-endpoint)
   第 3.16 課中的指示操作。
2. 按照 [Python README](python/README.md) 或
   [.NET README](dotnet/README.md) 進行設定 `.env`，啟動代理程式並執行
   呼叫端。
3. 提出一個需要使用核准工具的問題。先回答 `n` ，並確認
   工具沒有執行。然後再次提問並回答 `y`.
4. 執行離線測試。這些測試會在沒有 Azure 的情況下檢查核准規則。

## 其他語言

Microsoft 只為 **Python 和 .NET** 維護 toolbox 整合，因此本
課程不包含 TypeScript、Java 或 Rust 範例。其他語言
需要使用純 MCP Streamable HTTP 用戶端，並自行透過 Entra 登入以使用
`https://ai.azure.com/.default`，以及自行實作託管代理程式的
執行階段合約
([使用具備託管代理程式的 toolbox](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/use-toolbox-hosted-agent)).
其他語言的範例已列入計劃，目前正等待根據
MCP 規格 `2026-07-28`進行測試；請在
[#1334](https://github.com/microsoft/mcp-for-beginners/issues/1334).

## 完成後清理

刪除您建立的資源，以免繼續付費。請使用
[Azure Developer CLI](https://learn.microsoft.com/en-us/azure/developer/azure-developer-cli/install-azd)
(`azd` 1.25 或更新版本以及 `microsoft.foundry` 擴充功能):

1. 停止本機代理程式 (Ctrl+C) 檔案。如果您執行了 Python 主機，也可以刪除其本機狀態資料夾 `.env`
   。如果您在
   (`~/.agentserver/state_stores`中的資料夾 `AGENTSERVER_STATE_ROOT`).
2. 刪除 toolbox。其端點之後將無法運作：

   ```bash
   azd ai toolbox list
   azd ai toolbox delete <toolbox-name> --force
   ```

   如果 toolbox 在您的 `azure.yaml`, `azd deploy --all`
   中宣告，該命令會再次建立它；請同時從 `azure.yaml` 中移除。
3. 刪除您只為本課程建立的任何連線：

   ```bash
   azd ai connection delete <connection-name> --force
   ```

4. 如果 `azd` 為本課程建立了 Foundry 專案，請在 `azd down` 中執行
   該資料夾中的命令會永久刪除專案的資源群組及其中的所有內容，因此請勿對共用專案執行。如果您選取了
   ，
   現有 **專案，** 會保留該專案、其資源群組 `azd down` 以及您部署的任何託管代理程式；請另外刪除不再需要的項目
   ，
   例如在 Foundry 入口網站中 (。).
5. 如果您只為本課程建立了資源群組，也可以改在
   Azure 入口網站中將其刪除。

請參閱 [清理資源](https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/quickstart-toolbox-agent#clean-up-resources).

## 疑難排解

| 症狀 | 檢查項目 |
| --- | --- |
| 代理程式因缺少設定而結束 | 複製 `.env.example` 至 `.env` 並填妥所有值。 |
| 來自 toolbox 的 HTTP 401 或 403 | 使用 `az login`重新登入，並檢查您在專案中的角色。請參閱 [驗證代理程式以連接 toolbox](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/use-toolbox-hosted-agent#authenticate-the-agent-to-the-toolbox). |
| 代理程式已啟動，但沒有任何工具 | 檢查 `TOOLBOX_NAME` 以及預設版本是否包含工具。請參閱 [疑難排解連線](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/use-toolbox-hosted-agent#troubleshoot-the-connection). |
| 沒有出現核准提示 | 代理程式所用的版本中，該工具未標記為 `require_approval=always` 。請檢查版本，或將其固定。 |
| 核准回答遭拒 | 呼叫端在新的對話中傳送回答，或儲存功能已關閉。請使用 `previous_response_id` 傳送回答，並且不要將 `store` 設為 `false`. |
| 呼叫端在未詢問的情況下拒絕 | 輸入並非互動式 (透過管道傳送或在 CI 中執行)。請在終端機中執行呼叫端。 |
| 其他問題 | 請參閱 [第 3.16 課的疑難排解](../../03-GettingStarted/16-foundry-toolbox/README.md#troubleshooting) 以及 [疑難排解](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#troubleshoot)。請勿在支援請求中包含權杖。 |

## 檢查您是否理解

1. 工具已標記為 `require_approval=always`。甚麼會阻止未經核准的呼叫？
   *您的程式碼：呼叫端會詢問使用者，只有明確回答「是」才會獲得核准。
   toolbox 端點不會阻止該呼叫.*
2. 您的呼叫端在沒有終端機的 CI 環境中執行。核准檢查應怎樣處理？
   *拒絕該呼叫.*
3. 您建立了 toolbox 的第 3 版，但代理程式仍使用第 2 版。為甚麼？
   *第 3 版尚未設為預設版本。請將其升級為預設版本，或將代理程式固定至
   第 3 版開發人員端點.*
4. 何時應啟用工具搜尋？ *當 toolbox 有許多工具時 (Learn
   建議工具數量超過 10–15 個時).*

## 摘要及下一步

您執行了一個從 Foundry toolbox 取得工具的託管代理程式，並且
在自己的程式碼中加入核准檢查，因為 toolbox 不會強制執行
`require_approval`。您亦了解了如何固定版本、搜尋大型 toolbox，
以及代表使用者登入。請記得 [清理](#clean-up-when-you-finish),
然後返回 [進階主題總覽](../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們力求準確，但請注意，自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議尋求專業人工翻譯。我們不對因使用本翻譯而引起的任何誤解或曲解承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->