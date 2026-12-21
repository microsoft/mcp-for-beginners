# 使用 Foundry Toolbox 建立託管 agent

**可選 — 需要雲端資源.** 本課不屬於免費初學者路線。

**階段 5 · 進階 · 可選.** **預計時間:** 60–90 分鐘，
不包括雲端資源佈建。 **先備知識:**
[甚麼是 Foundry Toolbox？](../../03-GettingStarted/16-foundry-toolbox/README.md)
(第 3.16 課) 及
[將 MCP 整合至 Foundry agents](../mcp-foundry-agent-integration/README.md)
(第 5.13 課).

> [!WARNING]
> **需要 Azure (付費資源).** 你需要 Azure 訂閱、一個
> [Microsoft Foundry](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/toolbox-overview)
> 專案、一個 toolbox，以及已部署的模型。這些資源在存在期間可能會產生費用
> 如果你正跟隨免費初學者
> 路線，請略過本課；課程後續內容均不依賴這些資源。完成後，請按照
> [完成後清理](#clean-up-when-you-finish).

<!-- Separate callouts. -->

> 本課以 [MCP 規格 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**託管端點注意事項:** 此目標適用於本課的本機程式碼和
工具，而非 Microsoft 的託管服務。本課不會確認託管的 Foundry Toolbox 端點使用哪個 MCP
版本，課程亦未有
測試該端點是否符合 `2026-07-28`。此處的範例透過 Microsoft 的 agent 程式庫呼叫 toolbox
因此不會輸出通訊協定版本。
依賴任何 `2026-07-28` 行為前，請查閱
[Foundry Toolbox 文件](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/toolbox-overview)
並執行
[第 3.16 課的 list script](../../03-GettingStarted/16-foundry-toolbox/README.md#step-3-list-tools-with-python),
以查看 toolbox 協商使用的版本。進度可於
[#1334](https://github.com/microsoft/mcp-for-beginners/issues/1334).

## 你將學到的內容

完成本課後，你將能夠：

- 以 Python 或 .NET 執行託管 agent，並從 Foundry
  toolbox 取得其工具。
- 說明 `require_approval=always` 本身不會阻止工具呼叫，並且
  加入呼叫端一側的核准檢查，先詢問使用者。
- 將 agent 固定至某個 toolbox 版本，並解釋如何推廣版本。
- 解釋何時應為大型 toolbox 啟用工具搜尋。
- 說明 toolbox 如何代表使用者向下游工具登入。

## Toolkit、Toolbox 和 bridge 各有不同

**Foundry Toolkit** 是 VS Code 擴充功能，可為
toolbox 產生入門程式碼。 **Foundry Toolbox** 是本課使用的受管理 MCP 端點。
**MCP bridge** 在 [第 5.13 課](../mcp-foundry-agent-integration/README.md) 中
是一種課程模式，由你自己的程式碼將 MCP 工具傳給 agent。請參閱
[比較表](../../03-GettingStarted/07-aitk/README.md#toolkit-vs-toolbox-vs-bridge)
以及以下詞彙表項目：
[Foundry Toolkit](../../00-Introduction/glossary.md#foundry-toolkit),
[Foundry Toolbox](../../00-Introduction/glossary.md#foundry-toolbox) 及
[MCP bridge](../../00-Introduction/glossary.md#mcp-bridge).

## 範例的組成方式

每個範例都包含兩個程式：

- 一個 **託管 agent** 會在
  `http://localhost:8088`上提供 Responses 通訊協定。它會透過 MCP 連接你的 toolbox，並使用
  Microsoft Entra 權杖，讓模型選擇工具。
- 一個小型 <strong>呼叫端</strong> 會向 agent 傳送問題。當 agent 想要
  執行需要核准的工具時，呼叫端會顯示工具名稱和
  引數，並先詢問你。 `y/N` 然後才會執行任何操作。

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

*文字替代說明:* 你向呼叫端提出問題，呼叫端會將問題傳送給
託管 agent。agent 會列出 toolbox 的工具。模型選擇需要核准的
工具時，agent 會傳回核准要求，而不會
呼叫該工具。呼叫端會顯示工具名稱和引數，並詢問你是否核准。 `y`.
它會在同一段對話中傳回你的答案。只有在你核准後，agent 才會呼叫工具
否則會在不使用該工具的情況下回答。

| 語言 | 託管 agent | 呼叫端 | 核准檢查 |
| --- | --- | --- | --- |
| Python | [`python/main.py`](../../../../05-AdvancedTopics/mcp-foundry-toolbox/python/main.py) | [`python/caller.py`](../../../../05-AdvancedTopics/mcp-foundry-toolbox/python/caller.py) | [`python/approval.py`](../../../../05-AdvancedTopics/mcp-foundry-toolbox/python/approval.py) |
| .NET | [`dotnet/HostedAgent/Program.cs`](../../../../05-AdvancedTopics/mcp-foundry-toolbox/dotnet/HostedAgent/Program.cs) | [`dotnet/Caller/Program.cs`](../../../../05-AdvancedTopics/mcp-foundry-toolbox/dotnet/Caller/Program.cs) | [`dotnet/Caller/ApprovalGate.cs`](../../../../05-AdvancedTopics/mcp-foundry-toolbox/dotnet/Caller/ApprovalGate.cs) |

設定及執行步驟載於 [Python README](python/README.md) 和
[.NET README](dotnet/README.md).

## 核准是你程式碼的責任

在 toolbox 中，你可以將某個工具標記為 `require_approval=always`
([Configure require_approval 在某個工具上](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#configure-require_approval-on-a-tool)).
該設定只是 <strong>中繼資料</strong>. toolbox MCP 端點 <strong>不會封鎖</strong>
`tools/call` 該工具的呼叫，因此 agent 仍可在無人
詢問的情況下呼叫它。系統提示中的「永遠先詢問」等句子亦不會
強制執行任何檢查。執行 agent 的程式碼必須暫停、詢問
使用者，並只在收到肯定答覆後繼續。請參閱
[強制執行工具核准](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/use-toolbox-hosted-agent#enforce-tool-approval).

Agent framework 有幫助，但它們並非檢查機制：

- 在 Python 中， `FoundryToolbox` 會讀取工具的 `require_approval` 中繼資料
  在你未設定 `approval_mode`時，並將對該工具的呼叫轉為一個
  `mcp_approval_request`.
- 在 .NET 中， `AddFoundryToolboxes` 會包裝 `always` 工具，令它們產生
  核准要求，而不是直接執行。

兩者都只會 <strong>建立</strong> 要求。仍需有人向使用者顯示要求
並傳回答案。在這些範例中，這由呼叫端負責，而決定
由一個可測試的小型函式作出：

- 只有當你輸入 `y` 或 `yes`.
- 其他任何內容都會 <strong>拒絕</strong> 包括空白行。
- 若 <strong>拒絕</strong> 沒有人可供詢問 (例如輸入由管道傳入，或
  程式在 CI 中執行).
- 若 <strong>拒絕</strong> 沒有收到的要求，或缺少工具名稱或
  引數並非 JSON 物件的要求。
- 它會以 `mcp_approval_response` 及相應的
  `approval_request_id`在同一段對話中傳送答案 (`previous_response_id`).

Python (`approval.py`，經刪節；完整版本亦會列印拒絕原因):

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

.NET (`ApprovalGate.cs`) 遵循相同規則，見 `ApprovalGate.Decide`.

> [!IMPORTANT]
> **不要關閉回應儲存.** 託管 agent 會保留每個待處理的
> 核准要求，以便將你的答案與該要求配對。如果呼叫端傳送
> `"store": false`，Python 主機便不會儲存該狀態，而你的
> `mcp_approval_response` 答案就無法配對。範例絕不會設定 `store`.

Learn 建議使用 `require_approval: never` 除非你的執行階段能夠暫停、
收集答案並繼續執行。這些範例可以做到，因此會保留
`always`。請將此與課程其他核准相關內容比較：

- 以下核准指引見於 [將 LLM 加入用戶端](../../03-GettingStarted/03-llm-client/README.md).
- 具型別`yes` 核准見於 [第 5.13 課](../mcp-foundry-agent-integration/README.md).
- [核准是 agent 的責任](../../03-GettingStarted/16-foundry-toolbox/README.md#approval-is-your-agents-job)
  第 3.16 課。
- 參閱 [安全性模組](../../02-Security/README.md).

## 固定 toolbox 版本

每次變更 toolbox 都會建立新的不可變 <strong>版本</strong>
([管理 toolbox 版本](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#manage-toolbox-versions)).
第一個版本會成為 toolbox 的 `default_version`。之後的版本不會
傳送至 agents，直至你
[將其中一個推廣為預設版本](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#promote-a-version-to-default).

Toolbox 有兩個端點
([取得 toolbox MCP 端點](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#get-the-toolbox-mcp-endpoint)):

| 角色 | 端點 | 行為 |
| --- | --- | --- |
| 使用者端 | `{project_endpoint}/toolboxes/{name}/mcp?api-version=v1` | 一律提供目前的 `default_version` |
| 開發人員 | `{project_endpoint}/toolboxes/{name}/versions/{version}/mcp?api-version=v1` | 只提供指定版本 |

選擇合適的端點
([選擇 toolbox 端點](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/use-toolbox-hosted-agent#choose-the-toolbox-endpoint)):

- <strong>跟隨預設版本</strong> (使用者端端點)。推廣新版本會變更
  agent 的工具，無需重新部署。兩個範例預設都採用此方式。
- <strong>固定版本</strong> (開發人員端點)。你的 agent 會維持相同工具，
  直到你變更其設定。可用此方式在推廣前測試版本，
  或逐個 agent 推出變更。

在 Python 範例中，設定 `TOOLBOX_ENDPOINT` 為
開發人員端點；其優先級高於 `TOOLBOX_NAME`。.NET 範例
使用 `AddFoundryToolboxes` 配合 toolbox 名稱，連接使用者端
端點並跟隨預設版本。

## 在大型 toolbox 中尋找工具

Toolbox 包含大量工具時，將所有工具說明傳送給模型
會浪費上下文，並增加錯誤選擇的可能性。
[工具搜尋](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/tool-search)
可解決此問題。將 `{"type": "toolbox_search"}` 加入 toolbox，或選取 **工具
搜尋** 在 Foundry Toolkit 中。然後 `tools/list` 會隱藏 toolbox 的工具，並
改為傳回兩個輔助工具
([工具搜尋的運作方式](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/tool-search#how-tool-search-works)):

- `tool_search` 會接收自然語言 `query` 及可選的 `limit`
  (預設為 5 個，最多 10 個) 並傳回最符合的工具定義，
  按 BM25 排序。
- `call_tool` 會按名稱執行已探索的工具。

Learn 建議 toolbox 有超過 10–15 個工具時使用工具搜尋。為確保
重要工具易於搜尋，請在工具上設定 `pin` 或 `additional_search_text` 。
([微調工具探索](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/tool-search#fine-tune-tool-discovery)).

核准仍然適用：呼叫端的檢查會看到 <strong>真正的</strong> 工具名稱和
核准要求中的引數，因此核准前請仔細閱讀。範例無需修改程式碼即可使用工具搜尋。
`call_tool` 要求。

## 代表使用者登入

你的 agent 一律使用自身的 Entra 身分登入 toolbox (你的
本機執行時使用的開發人員憑證)。部分下游工具亦需要
知道 <strong>哪位使用者</strong> 正在提出要求，例如只讀取該使用者的郵件或
檔案。你需要在工具的 <strong>專案連線</strong>, 而非 agent
程式碼中設定 ([設定 Microsoft Entra 使用者委派](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/configure-user-delegation#configure-microsoft-entra-user-delegation)).

為連線選擇驗證類型
([選擇驗證類型](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/configure-user-delegation#choose-an-authentication-type)):

| 驗證類型 | 執行者 | 備註 |
| --- | --- | --- |
| `UserEntraToken` | 由 Foundry 或 agent 身分代表使用者操作 | 使用傳入 agent 要求中的使用者內容 |
| `AgentOnBehalfOfUser` (<strong>預覽版</strong>) | 由 agent 身分代表使用者操作 | 需要 `AgentBlueprint` 端點配置 |
| `OAuth2` | 使用者在對話期間登入工具 | 使用者另行完成 OAuth 同意程序 |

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
要求傳送至託管 agent。agent 使用自己的權杖及要求中的呼叫 ID 呼叫 toolbox。
toolbox 會查找工具的連線，取得該使用者的
委派權杖，然後呼叫下游工具。工具只會傳回
該使用者有權查看的資料。

請謹記以下規則：

- 託管 agent 整合會將要求中的呼叫 ID 傳給 toolbox，讓你
  使用 (該 `x-agent-foundry-call-id` 標頭)。切勿硬編碼此 ID，亦不可重用
  其他要求中的 ID。
- [OpenAPI 工具不支援 OAuth 身分傳遞](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/openapi#understand-limitations),
  即使在 toolbox 中也不支援。請使用匿名、金鑰或受管理身分
  驗證。
- 使用兩位不同使用者進行測試，並確認每人只會看到自己的資料。
  不要記錄權杖或同意連結。

如需了解相關概念，請參閱
[使用者委派選項](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/user-delegation#user-delegation-options)
及
[將 agent 連接至 toolbox](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/tool-authentication#3-connect-the-agent-to-the-toolbox).

## 預覽功能

這些 toolbox 功能目前處於 <strong>預覽版</strong>. 可能會有所變更，而且未必
在所有區域均可用：

- <strong>技能</strong> (<strong>預覽</strong>):
  [技能](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/skills).
- <strong>受管理的連接器</strong> (<strong>預覽</strong>)：由
  [連接器命名空間](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/connectors).
- <strong>長時間執行的工作</strong> (<strong>預覽</strong>):
  [長時間執行作業](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/model-context-protocol#long-running-operations-preview).
  Learn 將此功能連結至 MCP 規格 `2025-11-25`課程
  尚未使用 `2026-07-28`；請參閱
  [#1334](https://github.com/microsoft/mcp-for-beginners/issues/1334).
- **`AgentOnBehalfOfUser`** 驗證 (<strong>預覽</strong>)：請參閱
  [以使用者身分登入](#sign-in-on-the-users-behalf).

範例不依賴任何預覽功能。

## 執行範例

1. 建立或重用至少有一個工具的 toolbox。若要查看核准檢查
   是否正常運作，請將一個工具標記為 `require_approval=always`。請按照
   [取得 toolbox 端點](../../03-GettingStarted/16-foundry-toolbox/README.md#get-the-toolbox-endpoint)
   第 3.16 課。
2. 請按照 [Python README](python/README.md) 或
   [.NET README](dotnet/README.md) 進行設定 `.env`，啟動代理程式並執行
   呼叫端。
3. 詢問需要使用核准工具的問題。先回答 `n` ，並確認
   工具不會執行。然後再次詢問並回答 `y`.
4. 執行離線測試。這些測試會在沒有 Azure 的情況下檢查核准規則。

## 其他語言

Microsoft 只為 **Python 和 .NET** 提供 toolbox 整合，因此本
課程不包含 TypeScript、Java 或 Rust 範例。其他語言
需要一般 MCP Streamable HTTP 用戶端、用於
`https://ai.azure.com/.default`的專屬 Entra 登入，以及自行實作託管代理程式的
執行階段合約
([使用有託管代理程式的 toolbox](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/use-toolbox-hosted-agent)).
其他語言的範例正在規劃中。現正等待使用
MCP 規格 `2026-07-28`進行測試；請在
[#1334](https://github.com/microsoft/mcp-for-beginners/issues/1334).

## 完成後清理

刪除你建立的項目，以免繼續付費。使用
[Azure Developer CLI](https://learn.microsoft.com/en-us/azure/developer/azure-developer-cli/install-azd)
(`azd` 1.25 或更新版本及 `microsoft.foundry` 擴充功能):

1. 停止本機代理程式 (Ctrl+C) 檔案。若你執行了 Python 主機，也可以刪除其本機狀態資料夾 `.env`
   ，或在
   (`~/.agentserver/state_stores`中的資料夾 `AGENTSERVER_STATE_ROOT`).
2. 刪除 toolbox。之後其端點將停止運作：

   ```bash
   azd ai toolbox list
   azd ai toolbox delete <toolbox-name> --force
   ```

   如果 toolbox 在你的 `azure.yaml`, `azd deploy --all`
   中宣告，便會再次建立它；也要從 `azure.yaml` 中移除。
3. 刪除任何只為本課程建立的連線：

   ```bash
   azd ai connection delete <connection-name> --force
   ```

4. 如果 `azd` 為本課程建立了 Foundry 專案，請從 `azd down` 執行
   。這會永久刪除專案的資源群組及
   其中所有項目，因此不要對共用專案執行。如果你選取了
   一個 <strong>現有</strong> 專案， `azd down` 則會保留專案、其資源群組
   以及你部署的任何託管代理程式；請分別刪除不再需要的項目
   ， (例如，在 Foundry 入口網站中).
5. 如果你只為本課程建立了資源群組，可以改為在
   Azure 入口網站中將其刪除。

請參閱 [清理資源](https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/quickstart-toolbox-agent#clean-up-resources).

## 疑難排解

| 症狀 | 檢查事項 |
| --- | --- |
| 代理程式因缺少設定錯誤而結束 | 複製 `.env.example` 至 `.env` 並填寫每個值。 |
| toolbox 傳回 HTTP 401 或 403 | 使用 `az login`再次登入，並檢查你在專案中的角色。請參閱 [向 toolbox 驗證代理程式](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/use-toolbox-hosted-agent#authenticate-the-agent-to-the-toolbox). |
| 代理程式啟動，但沒有工具 | 檢查 `TOOLBOX_NAME` 並確認預設版本有工具。請參閱 [疑難排解連線](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/use-toolbox-hosted-agent#troubleshoot-the-connection). |
| 沒有出現核准提示 | 工具在代理程式使用的版本中未標記為 `require_approval=always` 。檢查版本，或將其固定。 |
| 核准答案遭拒 | 呼叫端在新對話中傳送答案，或停用了儲存功能。請使用 `previous_response_id` 傳送答案，並且不要將 `store` 設定為 `false`. |
| 呼叫端未詢問便拒絕 | 輸入不是互動式 (透過管道傳入或 CI)。請在終端機中執行呼叫端。 |
| 其他問題 | 請參閱 [第 3.16 課的疑難排解](../../03-GettingStarted/16-foundry-toolbox/README.md#troubleshooting) 及 [疑難排解](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#troubleshoot)。切勿在支援要求中包含權杖。 |

## 檢查你是否理解

1. 工具已標記為 `require_approval=always`。甚麼可阻止未經核准的呼叫？
   *你的程式碼：呼叫端會詢問使用者，只有明確表示同意才會核准。
   toolbox 端點不會封鎖呼叫.*
2. 呼叫端在沒有終端機的 CI 中執行。核准檢查應如何處理？
   *拒絕呼叫.*
3. 你建立了 toolbox 的第 3 版，但代理程式仍使用第 2 版。原因是甚麼？
   *第 3 版未升級為預設版本。請將其升級，或將代理程式固定至
   第 3 版開發人員端點.*
4. 何時應啟用工具搜尋？ *當 toolbox 有很多工具時 (Learn
   建議使用超過 10–15 個工具).*

## 摘要及下一步

你執行了一個託管代理程式，從 Foundry toolbox 取得工具，並且
在自己的程式碼中加入核准檢查，因為 toolbox 不會強制執行
`require_approval`核准檢查。你亦了解如何固定版本、搜尋大型 toolbox，
以及代表使用者登入。記得 [清理資源](#clean-up-when-you-finish),
然後返回 [進階主題概覽](../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件由 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻譯而成。雖然我們致力於確保準確性，但請注意，機器自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議進行專業人工翻譯。我們不對因使用本翻譯而產生的任何誤解或誤釋承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->