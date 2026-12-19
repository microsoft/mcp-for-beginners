# 什么是 Foundry Toolbox？

**可选——需要云资源.** 本课程不属于免费初学者学习路径。

**级别:** 中级；可选。 **预计时间:** 如果已有 toolbox，实操步骤需 15 分钟，
包括
阅读在内共需 30–45 分钟。 **前置条件:** [创建客户端](../02-client/README.md),
[检查和调试服务器](../13-mcp-inspector/README.md)，以及
[Toolkit、Toolbox 与 bridge 的区别](../07-aitk/README.md#toolkit-vs-toolbox-vs-bridge).

**可选路径:** 完成 [检查和调试服务器](../13-mcp-inspector/README.md);
后返回 [学习路径](../README.md#your-learning-path).

> [!WARNING]
> **需要 Azure (付费资源).** 你需要 Azure 订阅、一个
> [Microsoft Foundry](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/toolbox-overview)
> 项目（其中包含 toolbox）以及一个已部署的模型。这些资源在存在期间可能会产生费用。
> 如果你正在学习免费初学者
> 课程，请跳过本课；后续课程都不依赖本课内容。

<!-- Separate callouts. -->

> 本课针对 [MCP 规范 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**托管端点说明:** 此目标适用于本课程的本地代码和
工具，而非 Microsoft 的托管服务。本课不保证托管的 Foundry Toolbox 端点使用哪个 MCP
修订版，而且课程也没有
针对 `2026-07-28`对此端点进行测试。依赖任何 `2026-07-28`
行为之前，请查看
[Foundry Toolbox 文档](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/toolbox-overview)
以及客户端实际协商的协议版本；
[第 3 步脚本](#step-3-list-tools-with-python) 会打印该版本。请在
[#1334](https://github.com/microsoft/mcp-for-beginners/issues/1334).

## 完成后清理

本课只会读取 toolbox 中的信息，因此不会创建资源。如果你专门为本课创建了
toolbox 或项目，请在之后将其删除，以免
继续产生费用：

1. 从 shell 中清除访问令牌 (请参阅 [第 1 步](#step-1-sign-in-and-get-a-token)):
   `Remove-Item Env:TOKEN` （PowerShell）或 `unset TOKEN` （bash）。
2. 使用以下工具删除 toolbox：
   [Azure Developer CLI](https://learn.microsoft.com/en-us/azure/developer/azure-developer-cli/install-azd)
   (`azd` 1.25 或更高版本，并使用 `microsoft.foundry` 扩展)；也可以
   在 Foundry Toolkit 的 Toolboxes 选项卡中将其删除：

   ```bash
   azd ai toolbox list
   azd ai toolbox delete <toolbox-name> --force
   ```

   删除 toolbox 后，其端点将停止工作。
3. 如果你仅为本课创建了资源组，请在 Azure 门户中删除该资源
   组，或者在项目文件夹中运行 `azd down` 该命令，该文件夹中
   创建了此资源组。 `azd down` 此操作会永久删除资源组中的所有内容，因此不要对共享项目或现有项目运行它。请参阅
   清理资源
   [。](https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/quickstart-toolbox-agent#clean-up-resources).

## 你将学到什么

完成本课后，你将能够：

- 说明 Foundry toolbox 是什么，以及它可以组合哪些类型的工具。
- 描述代理如何连接到 toolbox。
- 使用 MCP Inspector 和 Python MCP 客户端登录 Microsoft Entra ID 并列出 toolbox 的工具。
  以及使用 Python MCP 客户端。
- 说明为什么 `require_approval=always` 本身无法阻止工具调用。

## Toolkit、Toolbox 和 bridge 是不同的东西

**Foundry Toolkit** 是一个 VS Code 扩展。 **Foundry Toolbox** 是一个由 Foundry 项目托管的
MCP 端点；本课介绍的就是它。
**MCP bridge** （见） [第 5.13 课](../../05-AdvancedTopics/mcp-foundry-agent-integration/README.md)
是本课程中的一种模式：由你自己的代码将 MCP 工具传递给代理。请参阅
其中的 [对比表](../07-aitk/README.md#toolkit-vs-toolbox-vs-bridge) 以及
词汇表 [。](../../00-Introduction/glossary.md#foundry-toolbox).

## 什么是 toolbox？

一个 [toolbox](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/toolbox-overview)
是一组经过筛选的工具，Foundry 通过 **一个兼容 MCP 的
端点**. 将其公开。你只需在 Foundry 项目中构建一次，任何有权访问的代理或 MCP 客户端
都能发现并使用其中的工具。每个工具的凭据存储在项目连接中，
而不是代理代码中。

对 toolbox 的每次更改都会创建一个不可变的 **版本。**. 第一个版本
会成为 `default_version`默认版本；后续版本必须先提升为默认版本，代理
才能看到它们。

### toolbox 可以组合的工具类型

根据 [支持的工具列表](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/toolbox-overview#supported-tools),
，一个 toolbox 可以组合以下工具：

- [MCP 服务器](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/model-context-protocol),
  包括 [由连接器命名空间提供支持的托管 MCP 服务器](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/connectors)
  (<strong>预览版</strong>)
- [OpenAPI 工具](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/openapi)
- [代理间 (A2A) 工具](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/agent-to-agent)
- [Web 搜索](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/web-search)
- Foundry IQ (Azure AI Search)、代码解释器、文件搜索、浏览器
  自动化、Fabric IQ、Work IQ 和提醒工具
- [工具搜索](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/tool-search),
  它会添加 `tool_search` 以及 `call_tool` 用于大型 toolbox 的辅助工具
- [技能](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/skills)
  (<strong>预览版</strong>)

有些代理工具不能放入 toolbox，包括
[函数调用](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/function-calling).
并非所有工具类型都适用于每个区域或每种模型。

## toolbox 如何连接到代理

toolbox 是一个通过 Streamable HTTP 访问的 MCP 服务器。调用方会发送
适用于相应范围的 Microsoft Entra bearer token `https://ai.azure.com/.default`.

```mermaid
flowchart LR
    A[Hosted agent, LangChain agent, or MCP client] -- "MCP over HTTPS + Entra token" --> T[Foundry toolbox endpoint]
    T --> M[MCP servers]
    T --> O[OpenAPI tools]
    T --> X[A2A agents]
    T --> W[Web search and other built-in tools]
```

*文本说明:* 代理或 MCP 客户端会将带有 Entra
令牌的 MCP 请求发送到一个 toolbox 端点。toolbox 使用存储在项目连接中的凭据，
将每个调用转发到对应的 MCP 服务器、OpenAPI 工具、A2A 代理或内置工具。
。

常见的连接方式：

- <strong>托管代理</strong> 使用 Microsoft 维护的
  [Python 和 .NET 集成](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/use-toolbox-hosted-agent)
  (请参阅 [托管代理](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/hosted-agents)).
- **LangChain** 请参阅 [将 Foundry Toolbox 与 LangChain 配合使用](https://learn.microsoft.com/en-us/azure/foundry/how-to/develop/langchain-toolbox).
- **任何 MCP 客户端**, 例如 MCP Inspector，或本
  课中用于检查 toolbox 所公开工具的 Python 客户端。

toolbox 有两种 [端点模式](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#get-the-toolbox-mcp-endpoint):

| 角色 | 端点 | 用途 |
| --- | --- | --- |
| 使用者 | `{project_endpoint}/toolboxes/{toolbox_name}/mcp?api-version=v1` | 连接代理；始终提供 `default_version` |
| 开发者 | `{project_endpoint}/toolboxes/{toolbox_name}/versions/{version}/mcp?api-version=v1` | 在提升版本之前测试特定版本 |

`{project_endpoint}` 的格式如下：
`https://<account>.services.ai.azure.com/api/projects/<project>`.

### 是否批准由你的代理负责

toolbox 可以将某个工具标记为 `require_approval=always`。端点 **不会
阻止** `tools/call` 调用该工具：代理仍然可以在无人询问的情况下调用它。代理自身的代码必须向用户显示工具名称和
参数，等待用户确认，然后才能调用。仅靠系统提示
无法强制执行此要求。请参阅
。
[强制执行工具审批](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/use-toolbox-hosted-agent#enforce-tool-approval),
有关审批的指导，请参阅 [向客户端添加 LLM](../03-llm-client/README.md),
以及第 5.13 课中的类型化`yes` 审批：
[第 5.13 课](../../05-AdvancedTopics/mcp-foundry-agent-integration/README.md).

列出工具并不会运行它们。本课中的示例只会列出工具。

## 开始之前

你需要：

- 一个已存在且包含 toolbox 的 Foundry 项目。若要创建 toolbox，请参照
  [创建和管理 toolbox](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox)
  或 [toolbox 快速入门](https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/quickstart-toolbox-agent).
- 项目中的 **Foundry User** 角色
  ([前置条件](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#prerequisites)).
- 已登录的 [Azure CLI](https://learn.microsoft.com/en-us/cli/azure/install-azure-cli),
  ，并且已登录到 `az login` 拥有该项目的租户。
- 用于 MCP Inspector 的 Node.js 26.14.0 LTS，以及用于 Python 客户端的 Python 3.13。

### 获取 toolbox 端点

使用 <strong>使用者</strong> 端点。任选以下方式：

- 在 VS Code 中，选择 **Foundry Toolkit** 活动栏中的。展开
  <strong>我的资源</strong>, ，找到你的项目，然后展开 <strong>工具</strong>. 在 **Toolboxes**
  选项卡中，复制 **Endpoint URL** 列中的值。
- 或者运行 `azd ai toolbox show <toolbox-name>` 并根据上面的使用者模式构造 URL。
  。

将其存储在环境变量中。PowerShell：

```powershell
$env:TOOLBOX_ENDPOINT = "https://<account>.services.ai.azure.com/api/projects/<project>/toolboxes/<toolbox-name>/mcp?api-version=v1"
```

bash：

```bash
export TOOLBOX_ENDPOINT="https://<account>.services.ai.azure.com/api/projects/<project>/toolboxes/<toolbox-name>/mcp?api-version=v1"
```

## 第 1 步：登录并获取令牌

Inspector 需要 bearer token。获取一个适用于 Foundry 的短时 Entra 令牌，并
将其保存在环境变量中。不要将令牌放入 URL。

PowerShell：

```powershell
$env:TOKEN = az account get-access-token --scope https://ai.azure.com/.default --query accessToken -o tsv
```

bash：

```bash
export TOKEN="$(az account get-access-token --scope https://ai.azure.com/.default --query accessToken -o tsv)"
```

> [!CAUTION]
> 请像对待密码一样保护令牌。不要打印、分享或提交它。
> 在命令行中输入的令牌可能会留在 shell 历史记录或进程
> 列表中，因此完成后请清除变量 (请参阅
> [清理](#clean-up-when-you-finish)).

## 第 2 步：使用 MCP Inspector 列出工具

使用固定版本的 Inspector CLI 对 toolbox 运行命令。它会发送 `tools/list` 并
打印结果。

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

结果中的每个工具都包含 `name`、 `description`、 `inputSchema`，以及
（对于 toolbox 工具）一个 `_meta.tool_configuration.require_approval` 值。
Inspector 在打印敏感标头时会将其隐藏。有关 Inspector 的更多
选项，请参阅 [检查和调试服务器](../13-mcp-inspector/README.md).

## 第 3 步：使用 Python 列出工具

这个 [`python/list_tools.py`](../../../../03-GettingStarted/16-foundry-toolbox/python/list_tools.py) 脚本使用
[`DefaultAzureCredential`](https://learn.microsoft.com/en-us/python/api/overview/azure/identity-readme),
登录，并重用你的 `az login` 会话。它会连接到 toolbox，列出每个
工具，并打印其名称、审批设置和说明。它绝不会
调用工具，也不会打印令牌。

在 `16-foundry-toolbox/python` 文件夹中：

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1   # bash: source .venv/bin/activate
python -m pip install -r requirements.txt
python list_tools.py
```

脚本会读取环境变量中的 `TOOLBOX_ENDPOINT` 。你也可以改为将
`.env.example` 复制到 `.env` 并在那里粘贴端点； `.env` 会被
Git 忽略。如果缺少该变量，脚本会在登录前停止。

脚本的核心部分会将令牌作为标头发送，并请求获取工具：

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

`mode="auto"` 如果服务器需要旧版连接握手，客户端会回退到该方式。
。脚本会打印客户端实际协商的协议版本，
让你知道 toolbox 使用了哪个版本。

示例输出 (仅供说明；你的工具名称、版本和说明
会有所不同):

```text
Negotiated protocol version: <version reported by your toolbox>
Found 2 tool(s):
- docs_search [require_approval: never]: Search the product documentation.
- send_email [require_approval: always]: Send an email on the user's behalf.
```

如果使用了 `send_email` ，代理代码就必须在调用它之前征求
用户同意。

## 其他语言

Microsoft 仅维护面向 **Python 和 .NET** 的 toolbox 集成，因此本
课不包含 TypeScript、Java 或 Rust 示例。若要从其他语言调用 toolbox，
你需要使用普通的 MCP Streamable HTTP 客户端，为自己获取一个
适用于 `https://ai.azure.com/.default`的 Entra 令牌，并自行
实现托管代理运行时契约
([将 toolbox 与托管代理配合使用](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/use-toolbox-hosted-agent)).
计划在能够不使用自定义登录代码进行演示后，提供其他语言的示例。
。

## 故障排除

| 症状 | 检查事项 |
| --- | --- |
| HTTP 401 | 令牌已过期或使用了错误的范围。请获取一个新的 `https://ai.azure.com/.default`. |
| HTTP 403 | 这里有两项访问检查：你的身份调用 toolbox，以及 toolbox 调用每个下游工具。先检查项目、版本和你的角色；请参阅 [Toolbox 身份验证](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/tool-authentication#3-connect-the-agent-to-the-toolbox). |
| 没有工具，或工具数量少于预期 | 请检查 toolbox 名称，以及默认版本中是否包含这些工具。对于 MCP、A2A 或 OpenAPI 工具，请检查其连接和权限。内置工具可能仍在配置中；请稍等几秒后重试。 |
| 新版本的工具不会显示 | 消费者端点仅提供默认版本。 [提升该版本](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#promote-a-version-to-default)，或使用开发者端点进行测试。 |
| 其他内容 | 关注 [故障排除](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#troubleshoot) 和 [诊断发现失败](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#diagnose-discovery-failures)。切勿在支持请求中包含令牌。 |

## 检查你的理解

1. 哪个是托管 MCP 端点：Foundry Toolkit 还是 Foundry Toolbox？
   *Foundry Toolbox。Foundry Toolkit 是 VS Code 扩展.*
2. 某个工具被标记为 `require_approval=always`。工具箱会拒绝一个
   `tools/call` 未经任何人批准的吗？ *不会。你的代理代码必须询问用户
   首先.*
3. 为什么在代理中使用消费者端点？ *它始终提供默认
   版本，因此你可以提升新版本，而无需更改代理代码.*

## 总结和下一步

Foundry 工具箱将多种工具整合到一个 MCP 端点后面，并通过
Microsoft Entra ID 登录。你使用 Inspector 和 Python 列出了其中的工具
但没有运行任何工具。记得 [清理](#clean-up-when-you-finish),
然后返回 [学习路径](../README.md#your-learning-path).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免责声明**：
本文件由 AI 翻译服务 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻译完成。尽管我们力求准确，但请注意，自动翻译可能包含错误或不准确之处。原始语言版文件应视为权威来源。对于重要信息，建议使用专业人工翻译。我们对因使用本翻译而产生的任何误解或误释不承担责任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->