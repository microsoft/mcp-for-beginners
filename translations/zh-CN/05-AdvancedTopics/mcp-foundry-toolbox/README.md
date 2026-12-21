# 使用 Foundry Toolbox 构建托管代理

**可选 – 需要云服务.** 本课程不属于免费入门学习路径。

**阶段 5 · 高级 · 可选.** **预计时长:** 60–90 分钟，
不包括云资源配置时间。 **先修要求:**
[什么是 Foundry Toolbox？](../../03-GettingStarted/16-foundry-toolbox/README.md)
(课程 3.16) 以及
[将 MCP 集成到 Foundry 代理中](../mcp-foundry-agent-integration/README.md)
(课程 5.13).

> [!WARNING]
> **需要 Azure (付费资源).** 你需要 Azure 订阅、一个
> [Microsoft Foundry](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/toolbox-overview)
> 项目（其中包含一个 toolbox）以及已部署的模型。这些资源在运行期间可能产生费用
> 。如果你正在学习免费入门课程，请跳过本课；课程后续内容不会依赖本课
> 。完成后，请按照
> [完成后清理](#clean-up-when-you-finish).

<!-- Separate callouts. -->

> 本课面向 [MCP 规范 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**关于托管终结点的注意事项:** 此目标适用于本课程的本地代码和
工具，而非 Microsoft 的托管服务。本课不保证托管的 Foundry Toolbox 终结点使用哪个 MCP
修订版本，课程也没有针对该终结点进行测试，以确认其是否符合
。本示例通过 Microsoft 的代理库调用 toolbox `2026-07-28`。
，因此不会输出协议版本。
在依赖任何 `2026-07-28` 行为之前，请查看
[Foundry Toolbox 文档](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/toolbox-overview)
并运行
[课程 3.16 列表脚本](../../03-GettingStarted/16-foundry-toolbox/README.md#step-3-list-tools-with-python),
，该脚本会输出 toolbox 协商使用的版本。在
[#1334](https://github.com/microsoft/mcp-for-beginners/issues/1334).

## 你将学到什么

学完本课后，你将能够：

- 在 Python 或 .NET 中运行托管代理，并从 Foundry
  toolbox 获取工具。
- 展示 `require_approval=always` 本身不会阻止工具调用，并且
  添加调用方审批检查，先征求用户同意。
- 将代理固定到某个 toolbox 版本，并说明版本升级的工作方式。
- 说明何时应为大型 toolbox 启用工具搜索。
- 描述 toolbox 如何代表用户向下游工具进行身份验证。

## Toolkit、Toolbox 和 bridge 是不同的东西

**Foundry Toolkit** 是一个 VS Code 扩展，可以生成入门代码，用于创建
toolbox。 **Foundry Toolbox** 是本课使用的托管 MCP 终结点。
**MCP bridge** 在 [课程 5.13](../mcp-foundry-agent-integration/README.md) 中
是一种课程模式：由你自己的代码将 MCP 工具传递给代理。请参阅
[比较表](../../03-GettingStarted/07-aitk/README.md#toolkit-vs-toolbox-vs-bridge)
以及以下术语表条目：
[Foundry Toolkit](../../00-Introduction/glossary.md#foundry-toolkit),
[Foundry Toolbox](../../00-Introduction/glossary.md#foundry-toolbox) 和
[MCP bridge](../../00-Introduction/glossary.md#mcp-bridge).

## 示例的整体结构

每个示例包含两个程序：

- 一个 <strong>托管代理</strong> ，通过
  `http://localhost:8088`提供 Responses 协议。它通过 MCP 连接到你的 toolbox，使用
  Microsoft Entra 令牌，并让模型选择工具。
- 一个小型 <strong>调用方</strong> ，向代理发送问题。当代理想要
  运行需要审批的工具时，调用方会显示工具名称和
  参数，并征求你的同意 `y/N` 。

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

*文字说明:* 你向调用方提问，调用方再将问题发送给
托管代理。代理会列出 toolbox 的工具。当模型选中一个需要审批的
工具时，代理会返回审批请求，而不是
调用该工具。调用方会显示工具名称和参数，并征求你的同意。 `y`.
它会在同一对话中将你的答复发回。只有在你批准后，代理才会调用工具；
否则，代理会在不使用工具的情况下作答。

| 语言 | 托管代理 | 调用方 | 审批检查 |
| --- | --- | --- | --- |
| Python | [`python/main.py`](../../../../05-AdvancedTopics/mcp-foundry-toolbox/python/main.py) | [`python/caller.py`](../../../../05-AdvancedTopics/mcp-foundry-toolbox/python/caller.py) | [`python/approval.py`](../../../../05-AdvancedTopics/mcp-foundry-toolbox/python/approval.py) |
| .NET | [`dotnet/HostedAgent/Program.cs`](../../../../05-AdvancedTopics/mcp-foundry-toolbox/dotnet/HostedAgent/Program.cs) | [`dotnet/Caller/Program.cs`](../../../../05-AdvancedTopics/mcp-foundry-toolbox/dotnet/Caller/Program.cs) | [`dotnet/Caller/ApprovalGate.cs`](../../../../05-AdvancedTopics/mcp-foundry-toolbox/dotnet/Caller/ApprovalGate.cs) |

设置和运行步骤请参阅 [Python README](python/README.md) 和
[.NET README](dotnet/README.md).

## 审批由你的代码负责

在 toolbox 中，你可以将工具标记为 `require_approval=always`
([配置 require_approval 在工具上](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#configure-require_approval-on-a-tool)).
此设置属于 <strong>元数据</strong>. toolbox MCP 终结点 <strong>不会阻止</strong>
`tools/call` 对此类工具的调用，因此代理仍可在无人
确认的情况下调用它。系统提示中的“始终先征求同意”之类的语句也
无法强制执行这一要求。运行代理的代码必须暂停，征求用户同意，
并且仅在用户确认后继续。请参阅
[强制执行工具审批](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/use-toolbox-hosted-agent#enforce-tool-approval).

代理框架可以提供帮助，但它们本身并不负责检查：

- 在 Python 中， `FoundryToolbox` 会读取工具的 `require_approval` 元数据
  （如果你未设置 `approval_mode`），并将对该工具的调用转换为
  `mcp_approval_request`.
- 在 .NET 中， `AddFoundryToolboxes` 会包装 `always` 工具，使其生成
  审批请求，而不是直接运行。

两者都只会 <strong>创建</strong> 请求。仍然需要有人将请求显示给用户，
并传回答复。在这些示例中，这由调用方负责；审批决定
由一个可以测试的小函数作出：

- 只有当你输入 `y` 或 `yes`.
- 时，它才会批准。 <strong>它会拒绝</strong> 其他任何输入，包括空行。
- 它会 <strong>拒绝</strong> 在没有人可以征求意见时的请求 (例如，输入通过管道传入，或者
  程序在 CI 中运行).
- 它会 <strong>拒绝</strong> 未收到的请求，或缺少工具名称，或
  参数不是 JSON 对象的请求。
- 它会在同一对话中，以匹配的 `mcp_approval_response` 发送答复
  `approval_request_id`。 (`previous_response_id`).

Python (`approval.py`，节选版；完整版本还会输出拒绝请求的原因):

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

.NET (`ApprovalGate.cs`) 遵循相同规则，见 `ApprovalGate.Decide`.

> [!IMPORTANT]
> **不要关闭响应存储.** 托管代理会保留每个待处理的
> 审批请求，以便将你的答复与该请求对应起来。如果调用方发送
> `"store": false`，Python 主机就不会保存该状态，你的
> `mcp_approval_response` 无法与之匹配。示例不会设置 `store`.

Learn 建议使用 `require_approval: never` ，除非你的运行时能够暂停、
收集答复并继续运行。这些示例支持这种方式，因此会保留
`always`。请将其与课程中其他审批相关内容进行比较：

- 中的审批指南 [向客户端添加 LLM](../../03-GettingStarted/03-llm-client/README.md).
- 类型化`yes` 审批见 [课程 5.13](../mcp-foundry-agent-integration/README.md).
- [审批由你的代理负责](../../03-GettingStarted/16-foundry-toolbox/README.md#approval-is-your-agents-job)
  见课程 3.16。
- 参阅 [安全模块](../../02-Security/README.md).

## 固定 toolbox 版本

每次更改 toolbox 都会创建一个新的不可变 <strong>版本</strong>
([管理 toolbox 版本](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#manage-toolbox-versions)).
第一个版本会成为 toolbox 的 `default_version`。后续版本不会自动
应用到代理，除非你
[将某个版本提升为默认版本](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#promote-a-version-to-default).

toolbox 有两个终结点
([获取 toolbox MCP 终结点](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#get-the-toolbox-mcp-endpoint)):

| 角色 | 终结点 | 行为 |
| --- | --- | --- |
| 使用者 | `{project_endpoint}/toolboxes/{name}/mcp?api-version=v1` | 始终提供当前 `default_version` |
| 开发者 | `{project_endpoint}/toolboxes/{name}/versions/{version}/mcp?api-version=v1` | 只提供该版本 |

选择适合你的终结点
([选择 toolbox 终结点](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/use-toolbox-hosted-agent#choose-the-toolbox-endpoint)):

- <strong>跟随默认版本</strong> (使用者终结点)。提升新版本会更改
  代理使用的工具，无需重新部署。默认情况下，两个示例都采用这种方式。
- <strong>固定某个版本</strong> (开发者终结点)。代理会继续使用相同的工具，
  直到你更改其配置。可用此方式在提升版本前进行测试，或者
  逐个代理推出更改。

在 Python 示例中，通过设置 `TOOLBOX_ENDPOINT` 为
开发者终结点来固定版本；它的优先级高于 `TOOLBOX_NAME`。.NET 示例
使用 `AddFoundryToolboxes` 和 toolbox 名称进行连接，从而连接到使用者
终结点并跟随默认版本。

## 在大型 toolbox 中查找工具

当 toolbox 包含许多工具时，将所有工具说明发送给模型
会浪费上下文，并增加选错工具的可能性。
[工具搜索](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/tool-search)
可以解决这个问题。在 toolbox 中添加 `{"type": "toolbox_search"}` ，或选择 **工具
搜索** （位于 Foundry Toolkit 中）。然后 `tools/list` 会隐藏 toolbox 的工具，并
改为返回两个辅助工具
([工具搜索的工作方式](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/tool-search#how-tool-search-works)):

- `tool_search` 接受一段自然语言 `query` 以及可选的 `limit`
  (默认为 5，最多为 10) 并返回匹配度最高的工具定义，
  按 BM25 排序。
- `call_tool` 会按名称运行已发现的工具。

Learn 建议在 toolbox 包含 10–15 个以上工具时使用工具搜索。为了让
重要工具更容易被找到，请为工具设置 `pin` 或 `additional_search_text` 。
([微调工具发现](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/tool-search#fine-tune-tool-discovery)).

审批仍然适用：调用方的检查会看到 <strong>实际</strong> 工具名称和
审批请求中的参数，因此批准前请仔细阅读。
`call_tool` 这些示例无需更改代码即可使用工具搜索。

## 代表用户进行身份验证

你的代理始终使用自己的 Entra 身份登录 toolbox (你的
开发者凭据（在本地运行时）)。有些下游工具还需要
知道 <strong>是哪位用户</strong> 发起请求，例如只读取该用户的邮件或
文件。你需要在工具的 <strong>项目连接</strong>, 中进行设置，而不是在代理
代码中 ([配置 Microsoft Entra 用户委派](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/configure-user-delegation#configure-microsoft-entra-user-delegation)).

为连接选择一种身份验证类型
([选择身份验证类型](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/configure-user-delegation#choose-an-authentication-type)):

| 身份验证类型 | 执行身份的一方 | 备注 |
| --- | --- | --- |
| `UserEntraToken` | Foundry 或代理身份代表用户执行 | 使用来自传入代理请求的用户上下文 |
| `AgentOnBehalfOfUser` (<strong>预览</strong>) | 代理身份代表用户执行 | 需要 `AgentBlueprint` 终结点方案 |
| `OAuth2` | 用户在对话期间登录工具 | 用户完成单独的 OAuth 授权 |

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

*文字说明:* 用户登录客户端应用，该应用会将
请求发送给托管代理。代理使用自己的令牌和请求的调用 ID
调用 toolbox。toolbox 查找工具的连接，获取该用户的
委派令牌，然后调用下游工具。工具只会返回
该用户有权查看的数据。

请牢记以下规则：

- 托管代理集成会将请求的调用 ID 传递给 toolbox，供
  你 (用于 `x-agent-foundry-call-id` 标头)。切勿对其进行硬编码，也不要重复使用来自其他请求的值
  。
- [OpenAPI 工具不支持 OAuth 身份透传](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/openapi#understand-limitations),
  即使在 toolbox 中也是如此。请对这些工具使用匿名、基于密钥或托管身份
  身份验证。
- 使用两个不同的用户进行测试，并确认每个用户只能看到自己的数据。
  不要记录令牌或授权链接。

有关概念说明，请参阅
[用户委派选项](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/user-delegation#user-delegation-options)
以及
[将代理连接到 toolbox](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/tool-authentication#3-connect-the-agent-to-the-toolbox).

## 预览功能

这些 toolbox 功能目前处于 <strong>预览</strong>. 状态，可能会发生变化，而且可能并非
在所有区域均可用。

- <strong>技能</strong> (<strong>预览版</strong>):
  [技能](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/skills).
- <strong>托管连接器</strong> (<strong>预览版</strong>)：由
  [连接器命名空间](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/connectors).
- <strong>长时间运行的任务</strong> (<strong>预览版</strong>):
  [长时间运行的操作](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/model-context-protocol#long-running-operations-preview).
  Learn 将此功能与 MCP 规范关联起来 `2025-11-25`。本课程
  尚未针对 `2026-07-28`进行测试；请参阅
  [#1334](https://github.com/microsoft/mcp-for-beginners/issues/1334).
- **`AgentOnBehalfOfUser`** 身份验证 (<strong>预览版</strong>)：请参阅
  [以用户身份登录](#sign-in-on-the-users-behalf).

这些示例不依赖任何预览版功能。

## 运行示例

1. 创建或重复使用一个至少包含一个工具的工具箱。若要查看审批检查
   是否生效，请将一个工具标记为 `require_approval=always`。按照
   [获取工具箱终结点](../../03-GettingStarted/16-foundry-toolbox/README.md#get-the-toolbox-endpoint)
   第 3.16 课中的说明操作。
2. 按照 [Python README](python/README.md) 或
   [.NET README](dotnet/README.md) 进行设置 `.env`，启动代理并运行
   调用方。
3. 提出一个需要使用审批工具的问题。先回答 `n` ，并确认该
   工具没有运行。然后再次提问并回答 `y`.
4. 运行离线测试。这些测试会在不使用 Azure 的情况下检查审批规则。

## 其他语言

Microsoft 仅维护适用于 **Python 和 .NET** 的工具箱集成，因此本
课程不包含 TypeScript、Java 或 Rust 示例。使用其他语言
需要一个普通的 MCP Streamable HTTP 客户端、该语言自己的 Entra 登录方式
`https://ai.azure.com/.default`，以及自己实现的托管代理
运行时契约
([使用带有托管代理的工具箱](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/use-toolbox-hosted-agent)).
其他语言的示例正在规划中。它们尚待针对
MCP 规范 `2026-07-28`进行测试；请在
[#1334](https://github.com/microsoft/mcp-for-beginners/issues/1334).

## 完成后进行清理

删除你创建的资源，以免继续产生费用。请使用
[Azure Developer CLI](https://learn.microsoft.com/en-us/azure/developer/azure-developer-cli/install-azd)
(`azd` 1.25 或更高版本以及 `microsoft.foundry` 扩展):

1. 停止本地代理 (Ctrl+C) ，然后删除你的 `.env`
   文件。如果运行的是 Python 主机，也可以删除其本地状态文件夹
   (`~/.agentserver/state_stores`，或者删除 `AGENTSERVER_STATE_ROOT`).
2. 删除工具箱。此后，其终结点将停止工作：

   ```bash
   azd ai toolbox list
   azd ai toolbox delete <toolbox-name> --force
   ```

   如果工具箱是在你的 `azure.yaml`, `azd deploy --all`
   中声明的，重新运行会再次创建它；也要将其从 `azure.yaml` 中删除。
3. 删除仅为本课程创建的所有连接：

   ```bash
   azd ai connection delete <connection-name> --force
   ```

4. 如果你 `azd` 为本课程创建了 Foundry 项目，请从 `azd down` 中运行
   。这会永久删除项目的资源组及其中的所有内容，因此不要对共享项目运行此命令。如果你选择的是
   ，
   现有 **项目，** 则 `azd down` 会保留项目及其资源组
   和已部署的任何托管代理；请单独删除不再需要的资源
   。 (例如，在 Foundry 门户中).
5. 如果你专门为本课程创建了资源组，也可以在
   Azure 门户中将其删除。

请参阅 [清理资源](https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/quickstart-toolbox-agent#clean-up-resources).

## 故障排除

| 症状 | 检查内容 |
| --- | --- |
| 代理因缺少设置而退出 | 复制 `.env.example` 到 `.env` 并填写每个值。 |
| 工具箱返回 HTTP 401 或 403 | 使用 `az login`重新登录，并检查你在项目中的角色。请参阅 [对工具箱进行代理身份验证](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/use-toolbox-hosted-agent#authenticate-the-agent-to-the-toolbox). |
| 代理已启动，但没有工具 | 检查 `TOOLBOX_NAME` ，并确认默认版本包含工具。请参阅 [连接故障排除](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/use-toolbox-hosted-agent#troubleshoot-the-connection). |
| 未显示审批提示 | 该工具在代理使用的版本中未标记为 `require_approval=always` 。检查版本，或将其固定。 |
| 审批答复遭到拒绝 | 调用方在新会话中发送了答复，或者存储已关闭。请使用 `previous_response_id` 发送答复，并且不要将 `store` 设置为 `false`. |
| 调用方在未询问的情况下拒绝 | 输入不是交互式的 (通过管道传入或在 CI 中运行)。请在终端中运行调用方。 |
| 其他问题 | 请参阅 [第 3.16 课的故障排除](../../03-GettingStarted/16-foundry-toolbox/README.md#troubleshooting) 以及 [故障排除](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#troubleshoot)。请勿在支持请求中包含令牌。 |

## 检查你的理解情况

1. 某个工具被标记为 `require_approval=always`。是什么阻止了未经批准的调用？
   *你的代码：调用方会询问用户，只有明确答复是才会批准。
   工具箱终结点不会阻止调用.*
2. 你的调用方在没有终端的 CI 环境中运行。审批检查应该怎么做？
   *拒绝调用.*
3. 你创建了工具箱的版本 3，但代理仍在使用版本 2。为什么？
   *版本 3 尚未设为默认版本。请将其设为默认版本，或将代理固定到
   版本 3 的开发人员终结点.*
4. 何时应该启用工具搜索？ *工具箱包含许多工具时 (Learn
   建议工具数量超过 10–15 个).*

## 总结和下一步

你运行了一个托管代理，该代理从 Foundry 工具箱获取工具，并且
在自己的代码中添加了审批检查，因为工具箱不会强制执行审批
`require_approval`。你还了解了如何固定版本、搜索大型工具箱
以及以用户身份登录。请记得 [清理资源](#clean-up-when-you-finish),
然后返回 [高级主题概览](../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免责声明**：
本文件由 AI 翻译服务 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻译完成。尽管我们力求准确，但请注意，自动翻译可能包含错误或不准确之处。原始语言版文件应视为权威来源。对于重要信息，建议使用专业人工翻译。我们对因使用本翻译而产生的任何误解或误释不承担责任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->