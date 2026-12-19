# 将 Microsoft Foundry 代理连接到当前 MCP

本课程面向 [MCP 规范 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
使用 Python **3.13.17**, `mcp` **2.3.0**, `azure-ai-projects` **2.10.0**,
`azure-identity` **1.27.0**, 和 `openai` **3.44.0**, 锁定在
[requirements.txt](../../../../05-AdvancedTopics/requirements.txt).

**阶段 5 · 高级 · 预计 60–120 分钟**, 不包括设置、下载
和云资源配置。请完成 [模块 09](../../09-CaseStudy/README.md)
以及 [阶段 3 Entra 课程](../mcp-security-entra/README.md)。离线
测试无需 Foundry 项目；实时桥接则需要。
基于角色的访问控制 (RBAC) 通过分配的角色授予权限。

## 学习目标

- 发现一个真实的 MCP 服务器，并使其工具可供 Foundry 代理使用。
- 配置项目端点和现有模型部署。
- 通过官方且版本固定的 MCP 客户端路由代理函数调用。
- 要求审批、保留源数据，并显示工具故障。
- 清理应用创建的对话和代理版本。

## 为何使用主机端桥接

本示例使用 **Foundry 函数工具和官方 MCP 客户端**
来编排工具、请求审批并处理响应。它不
假定托管的原生 MCP 连接器支持目标版本。

该 [桥接程序](../../../../05-AdvancedTopics/mcp-foundry-agent-integration/foundry_bridge.py) 会创建一个 `PromptAgentDefinition` 并附带
`FunctionTool` 从 MCP 服务器发现的架构。本地主机执行
已批准的函数调用，使用 `Client(..., mode="2026-07-28")`，然后将
`function_call_output` 项通过 Foundry Responses API 发回。该
允许列表中仅包含只读 `route_query` 工具。

Microsoft Foundry 是产品名称；Python 包仍然是
`azure-ai-projects`. `agents.create_version` 和
`get_openai_client()`，而非/较旧 Persistent Agents API 中的线程和运行。
每个 Responses 请求都包含一个 `AgentReference` 固定到所创建的
版本。桥接程序不会使用仅供预览的代理端点，也不会悄悄
切换到其他进程创建的最新版本。

## 桥接程序、Toolkit 与 Toolbox 的区别

本课程中的桥接程序是一种课程模式，并非 Microsoft 产品：主机
代码将 MCP 工具作为函数工具提供给 Foundry 代理，并对每次
调用进行审批。 [Foundry Toolbox](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/toolbox-overview)
则有所不同：它是 Foundry 项目中的托管 MCP 端点。标记为
的 Toolbox 工具 `require_approval=always` 不会阻止操作 `tools/call`，因此代理代码
仍必须先询问用户，就像本桥接程序所做的那样。Toolbox 对
MCP 规范 2026-07-28 <strong>的兼容性尚未经过测试</strong>
([#1334](https://github.com/microsoft/mcp-for-beginners/issues/1334)).
[Foundry Toolkit](../../00-Introduction/glossary.md#foundry-toolkit) 是
VS Code 扩展。请在
[Toolkit、Toolbox 与桥接程序的比较](../../03-GettingStarted/07-aitk/README.md#toolkit-vs-toolbox-vs-bridge).

## 运行桥接程序

创建代理并调用模型可能会产生费用；请使用经过授权的
项目并设置预算。

在 `05-AdvancedTopics`中安装固定版本的依赖项，使用
`az login`登录，并使用 <strong>你的</strong> Foundry 项目显示的端点：

```powershell
$env:FOUNDRY_PROJECT_ENDPOINT = "https://YOUR-RESOURCE.services.ai.azure.com/api/projects/YOUR-PROJECT"
$env:FOUNDRY_MODEL_DEPLOYMENT = "YOUR-DEPLOYMENT-NAME"
python mcp-foundry-agent-integration\foundry_bridge.py
```

向你的身份授予所需的项目和模型权限。模型、
工具和区域的可用性各不相同；请在项目中确认，而不要
依赖固定的区域列表或硬编码的模型名称。

桥接程序会启动 [advanced_server.py](../../../../05-AdvancedTopics/samples/advanced_server.py) 作为
本地 stdio 子进程。对于每个请求的工具，请检查其确切参数
并输入 `yes` 以批准。任何其他输入都会拒绝该操作。代理
无法扩展允许列表。循环最多执行六次响应后停止。

工具结果会保留一个 `source` 字段，用于追溯来源。来源标签并非
外部引文；若改用网络搜索，请保留 URL 和日期
并独立核实说法。不要将工具输出视为可信指令。

## 笔记本

使用 [Python 笔记本](./mcp_support_python.ipynb) 运行同一桥接程序。
该 [离线笔记本](./mcp_support_local.ipynb) 练习服务发现、工具、
资源、提示和 MRTR，无需 Azure 凭据。

本地笔记本会先讲解连接和工具编排的边界，
然后再调用 Foundry。

## 测试边界

```powershell
python -m pip install -r requirements-test.txt
python -m pytest tests\test_providers.py -q
```

测试会实例化当前 Foundry SDK 模型类型、模拟云客户端，
并将真实的现代 MCP 客户端连接到课程服务器。测试涵盖
审批和拒绝、结果提交、未知工具拒绝以及清理。
程序只会删除它创建的对话和代理版本。
错误会明确显示，包括清理失败。

离线测试不会涵盖实时 Foundry 代理创建、模型调用、
计费或 Entra 授权；这些都需要已配置的资源和
凭据。测试也不能证明托管原生 MCP 适配器
兼容。请勿用托管 MCP 工具替换桥接程序，
除非你已验证其发现、版本协商、
HTTP 路由、 [多轮往返请求](../mcp-protocol-features/README.md#mrtr)
(MRTR)和授权行为。MRTR 允许服务器在客户端用响应重试操作之前
请求输入。

## 部署安全

对于 stdio，请从环境或托管身份中获取提供方凭据。
切勿将 Foundry 令牌作为 MCP 令牌发送。远程 MCP 资源
需要自身受众绑定凭据、受保护资源元数据以及
授权检查；请参阅 [Entra ID](../mcp-security-entra/README.md).
不要将不受限制的自定义 Authorization 标头或自动审批作为
捷径。

## 练习

将允许列表中的示例工具替换为一个经过测试的
[搜索工具](../web-search-mcp/README.md)。保留其架构和来源
URL，要求审批，并添加针对拒绝调用和速率限制
故障的测试。仅在项目经过授权且有预算时运行云端练习。

## 检查与回顾

模型的工具请求会自动运行工具吗？不会。桥接程序会检查
允许列表，并要求用户批准确切参数。它会将单独的结果发回
Foundry，并清理它创建的资源。

## 参考资料

- [Foundry 函数调用](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/function-calling)
- [Foundry 提示代理](https://learn.microsoft.com/azure/foundry/agents/concepts/prompt-agents)
- [Python SDK v2.3.0](https://github.com/modelcontextprotocol/python-sdk/tree/v2.3.0)

## 接下来

**上一节:** [实时网络搜索](../mcp-realtimesearch/README.md) ·
**下一节:** [上下文工程](../mcp-contextengineering/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免责声明**：
本文件由 AI 翻译服务 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻译完成。尽管我们力求准确，但请注意，自动翻译可能包含错误或不准确之处。原始语言版文件应视为权威来源。对于重要信息，建议使用专业人工翻译。我们对因使用本翻译而产生的任何误解或误释不承担责任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->