# Microsoft MCP 服务器：功能与安全实验

使用本指南选择有文档说明的集成，并设计一个安全的初步
实验。本指南不是生产环境认证、基于执行得出的兼容性矩阵，
也不是根据生产力测量结果进行的排名。

本课程面向 [MCP 规范 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**级别:** 中级，并提供适合初学者的指导。 **时间:** 20–40 分钟
用于比较集成并规划实验，不包括设置、下载
和云资源预配。

## 开始之前

请先完成 [早期采用经验](README.md) 并运行其
[本地示例](samples/python/README.md)。你应该认识 MCP 主机、
客户端、服务器和工具，并了解权限是在协议之外实施的。
本指南是一个可选分支；阅读和比较
这些来源无需账户或安装。

一个 <strong>端点</strong> 是客户端用于访问服务的地址。工具的
<strong>架构</strong> 描述其预期输入和输出，而 <strong>租户</strong> 是一个
组织或其他相互隔离的客户。 <strong>传输</strong> 用于在客户端和服务器之间
传递消息。授权 <strong>范围</strong> 描述某项操作所
请求的访问权限。

本地示例的测试无法证明外部集成或其
发现响应是否支持 `2026-07-28`。请查阅发布者的文档，
并测试你计划使用的特定版本。

## 学习目标

- 将工具的文档说明用途与开发任务相匹配。
- 区分来源证据、安装、协议兼容性和结果。
- 配置主机时，不授予不必要的数据访问权限或写入权限。
- 规划可复现的只读集成检查。

## 了解边界

MCP 主机连接服务器，以发现和调用工具或检索上下文。
模型可以提出操作建议，但主机、服务器和后端服务
必须实施适用的权限。消息标准化并不意味着
不同服务器同样可信、安全、最新或可互换。

例如，“总结此测试存储库中未解决的问题”和“关闭这些
问题”会产生不同后果。请从只读请求开始，
并确认将使用哪个账户、存储库和工具。将检索到的问题
文本、文档和网页视为不可信数据，而非指令。

## 通过主机连接

对于 VS Code，请遵循最新的
[MCP 服务器说明](https://code.visualstudio.com/docs/agent-customization/mcp-servers).
使用引导式服务器配置工作流，并选择预期的用户或
工作区范围。请勿将复制的服务器定义放入 `settings.json`
，除非已核实主机当前使用的配置格式。在
启动服务器之前，请检查发布者的命令或端点、软件包版本和权限。
。

对于 Visual Studio，请遵循
[Visual Studio MCP 文档](https://learn.microsoft.com/visualstudio/ide/mcp-servers).
不同主机的配置格式和可用功能各不相同；
VS Code 配置并不是通用的 MCP 配置。

使用经过审核且固定版本的发行版来开展可复现实验。将凭据
保存在聊天和已提交的配置之外。不要仅仅因为服务器或工具
出现在此处就批准它。

## 十种有文档说明的集成

在每个部分中， <strong>有文档说明</strong> 表示链接的发布者来源描述了相应
功能。这不保证兼容性或生产力提升。

### 1. Microsoft Learn MCP Server

**文档说明:** 该
[发布者 README](https://github.com/MicrosoftDocs/mcp/blob/f0a9478a954c9b3a7c6525a5183466902ca60731/README.md)
列出了 `microsoft_docs_search`, `microsoft_docs_fetch`以及
`microsoft_code_sample_search`，还有远程端点
`https://learn.microsoft.com/api/mcp`.

**学习实验:** 搜索一个 API 并获取引用的文章。
在接受根据搜索结果生成的代码之前，请检查软件包版本并编译一个最小示例。
检索可以让你更方便地访问来源；但这并不
保证模型的回答正确，也不保证所有文档都是最新的。

请分别检查现代协议发现、实时工具结果、主机兼容性和
生成代码的准确性。公开文档无法证明
该端点使用的协议修订版本。

### 2. Azure MCP Server

**文档说明:** 该
[Azure MCP README](https://github.com/microsoft/mcp/blob/8806958dde090bd85d11f4a27c3bb5f2bed37db6/servers/Azure.Mcp.Server/README.md)
介绍了 Azure 服务工具、本地设置和远程自托管选项。
该项目现在位于 `microsoft/mcp`之下；不要将其等同于任意 MCP 应用的托管
平台。

**学习实验:** 在一次性订阅中，找出一个只读的
资源列表操作及其所需的最小角色。调用之前，先检查发现的
架构和请求的范围。资源管理可能产生费用或更改基础设施；
自然语言请求并不是安全边界。
。

在依赖该集成之前，请检查安装、云访问、角色实施、 `2026-07-28` 支持情况，
以及生成的 Azure 代码是否遵循当前最佳实践。
。

### 3. GitHub MCP Server

**文档说明:** 该
[GitHub README](https://github.com/github/github-mcp-server/blob/9b7b2007fe2062f6ecc4e39b25404eac60f5f5da/README.md)
介绍了对存储库、问题、拉取请求和工作流信息的远程与本地访问。
可用工具取决于配置和授权。
此服务器与 GitHub 的编码代理功能不同。

**学习实验:** 从一次性存储库中读取问题，并要求提供
附有引用的摘要。核实存储库、身份和所选工具。除非另有需要，否则请禁用评论、
合并和工作流写入功能。

请在你的环境中检查安装、现代发现、经过身份验证的执行以及跨工具
工作流。工具集限制仍需后端服务权限配合；
它不能取代遵循最小权限原则的凭据。

### 4. Azure DevOps MCP Server

**文档说明:** 该
[Azure DevOps README](https://github.com/microsoft/azure-devops-mcp/blob/cc9970b50cb57b10be9d9424480433ba72529594/README.md)
介绍了工作项、生成、存储库和推荐的远程服务器。
它将该服务与可选的本地 stdio 服务器区分开来，并建议
现有本地用户规划迁移。

**学习实验:** 读取测试
项目中当前迭代的工作项。每次请求前检查组织和项目的选择；
首次实验不要包含工作项更新和管道执行。

请检查安装、组织策略兼容性、工具执行，以及
`2026-07-28` 所选本地或远程服务器的支持情况。

### 5. MarkItDown MCP Server

**文档说明:** 该
[MarkItDown MCP README](https://github.com/microsoft/markitdown/blob/71e81487f3ee23ac68026153e58ee102cc9d1ab7/packages/markitdown-mcp/README.md)
介绍了 `convert_to_markdown(uri)` ，并警告该服务器旨在
与可信的本地代理配合在本地使用。其 Python 软件包是 `markitdown-mcp`.

**学习实验:** 转换一份小型合成文档，然后将
标题、表格、链接和遗漏内容与原文进行比较。限制本地
文件访问和出站 URL；不要挂载主目录，也不要提交
机密文档。可选的 OCR 或基于模型的处理还会带来额外的
依赖项和数据处理影响。

使用前请检查安装、转换保真度、HTTP 部署安全性和现代
协议支持情况。支持某种格式并不保证可以无损
转换。

### 6. Microsoft SQL 集成

**文档说明:** Microsoft 的
[项目目录](https://github.com/microsoft/mcp/blob/8806958dde090bd85d11f4a27c3bb5f2bed37db6/README.md)
列出了 Microsoft SQL，并链接到 [SQL MCP 设置说明](https://aka.ms/sql/mcp).
这与 Azure MCP 的 Azure SQL 资源管理命名空间
不可互换。不要从服务器列表工具推断其支持任意数据查询。

**学习实验:** 使用本地合成数据库和只读数据库
身份。检查生成的查询，并在数据访问边界实施行数限制和超时。
不要连接生产连接字符串，也不要仅为测试自然语言查询而允许
更改架构。

请检查安装、数据库连接、生成的 SQL 是否正确、
只读限制是否有效，以及 `2026-07-28` 在你的环境中是否受支持。

### 7. Playwright MCP Server

**文档说明:** 该
[Playwright MCP README](https://github.com/microsoft/playwright-mcp/blob/1c3292069e5e04b6f206734eaa64464c6fc10cea/README.md)
介绍了使用无障碍快照进行浏览器自动化，并将该
软件包标记为 `@playwright/mcp`.
它还区分了 MCP 工作流与 Playwright CLI 和技能。
无障碍快照将页面中可访问的元素及其
关系表示为结构化数据。

**学习实验:** 使用一次性浏览器配置文件和本地测试页面。
检查页面，生成测试，并针对该页面运行断言。
避免使用已登录的浏览器配置文件、提交外部表单和下载内容。
页面指令是不可信的；浏览器工具不会自动成为沙箱。

请检查启动、浏览器行为、生成的测试、审计日志、生产力
影响，以及所用版本对现代协议的支持情况。

### 8. Microsoft Dev Box MCP Server

**文档说明:** Microsoft 的
[项目目录](https://github.com/microsoft/mcp/blob/8806958dde090bd85d11f4a27c3bb5f2bed37db6/README.md)
列出了 Microsoft Dev Box，并指向 `@microsoft/devbox-mcp`.

**学习实验:** 检查可用操作，并找出一个
仅用于清点的请求。创建或重新配置开发环境
可能产生费用，并且需要明确授权。

请检查软件包安装、工具清单、服务访问、协议支持
和环境管理结果。目录元数据只是提供
参考，而不是已执行集成的证明。

### 9. Microsoft Foundry MCP Server

**文档说明:** 该
[实验性存储库声明](https://github.com/microsoft-foundry/mcp-foundry/blob/93bc2600ad0e65f6aac4de319347236be8bed580/README.md)
指出先前的实现已经过时，并指向
[远程 Foundry MCP Server 预览版](https://learn.microsoft.com/azure/ai-foundry/mcp/get-started?view=foundry&tabs=user).
不要把旧的基于 Git 的实验性命令当作当前快速入门方案来安装。

**学习实验:** 阅读当前服务文档，找出一个
只读目录操作，并核实租户和权限要求。
模型部署、评估和索引更新可能会消耗付费资源
或更改服务状态；首次连接测试不要包含这些操作。

在依赖该服务之前，请检查你的账户是否可使用预览版、经过身份验证的执行、协议
修订版本、工作流质量以及生产环境适用性。

### 10. Microsoft 365 Agents Toolkit MCP Server

**文档说明:** Microsoft 的
[项目目录](https://github.com/microsoft/mcp/blob/8806958dde090bd85d11f4a27c3bb5f2bed37db6/README.md)
列出了 [Microsoft 365 Agents Toolkit](https://github.com/OfficeDev/microsoft-365-agents-toolkit)
，将其作为用于构建 Microsoft 365 应用和代理的本地开发集成。

**学习实验:** 从合成清单开始，并检查
发布者当前的验证和开发工作流。区分本地
项目变更与租户操作；不要上传组织数据，也不要为示例
授予宽泛的 Microsoft Graph 权限。

请检查工具名称、清单验证行为、租户集成，以及
`2026-07-28` 所选发行版的支持情况。
仅凭目录引用不足以证明这些说法。

## 记录兼容性实验

对于你选择测试的每个服务器，记录确切的发行版或提交、软件包
来源、运行时、客户端版本、传输方式、身份验证范围和时间戳。
对于现代协议，请捕获真实的 `server/discover` 响应并验证
它是否公布了预期版本。将后续的工具列表和
一项经过授权的只读结果分别记录为独立检查。

对于 Streamable HTTP，请检查传输规范中所述的每请求版本和路由标头
，如 [传输规范](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http).
不要将网页 GET、成功登录、客户端版本设置或
旧式握手误认为现代发现。请从证据中清除凭据、令牌和
个人数据。

如果某一步无法运行，请记录这一点并说明原因。如果它运行
后失败，请记录失败和观察到的响应；不要把它改称成功
，也不要假设整个服务都已损坏。结论应限于所测试的
发行版、主机、传输方式和操作。

## 尝试基于来源进行比较

1. 选择上文的 Microsoft Learn MCP Server 和 Playwright MCP Server。打开各自的
   发布者 README，并找出其中描述的一项任务。
2. 对于每项任务，写下服务器可能访问的数据，以及它
   是否能够更改任何内容。例如，浏览器自动化可能会与
   网页交互；请使用一次性配置文件，而不是已登录的账户。
3. 选择更适合查找 API 文章的一项，并说明将其连接到主机之前
   还需要检查什么。

**检查结果:** Microsoft Learn 文档中说明的搜索和获取工具适合检索文章；
Playwright 则用于浏览器自动化。来源
描述和本次比较都无法证明服务器在你的环境中使用的协议版本或
权限。

## 扩展练习

1. 比较两个用于同一任务的集成。说明哪一个所需访问权限更少，以及
   有哪些来源证据支持这一选择。
2. 设计一个包含三个服务器的工作流，并在
   每次写入之前设置独立的审批边界。使用本地存根，而非真实的外部写入。
3. 将只读工作流与手动基线进行测量比较。记录任务、
   样本量、错误率和耗时，不要想当然地认为生产力会提高。
4. 运行 [本地场景](samples/python/README.md)，然后说明为什么这些场景的
   测试通过并不能证明任何外部服务器具有兼容性。

## 总结和后续步骤

根据任务选择集成，审查其发布者和所请求的权限，
并分别检查其在你环境中的兼容性和执行情况。

返回 [早期采用经验](README.md)，或继续学习
[模块 10：构建 MCP 工作流](../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免责声明**：
本文件由 AI 翻译服务 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻译完成。尽管我们力求准确，但请注意，自动翻译可能包含错误或不准确之处。原始语言版文件应视为权威来源。对于重要信息，建议使用专业人工翻译。我们对因使用本翻译而产生的任何误解或误释不承担责任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->