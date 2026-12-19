# MCP 2026-07-28 迁移清单

本课程以 [MCP 规范 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**清单日期:** 2026-12-04.
**基线:** `752147d06c4577ba597d187625e29159ffa7b783`.
**状态:** 清单，涵盖第 1 层迁移、第 2 层移除和第 3 层示例结果；
并非整个代码库已完成的证明。
第 1 层 (迁移) 结果记录在
[第 1 层结果](#layer-1-outcomes-migration-pr)。实际删除记录在
中 [移除台账](#removal-ledger) 以及
[第 2 层结果](#layer-2-outcomes-removal-pr)。新的可运行示例和
剩余差距记录在 [第 3 层结果](#layer-3-outcomes-feature-pr).

## 范围与方法

在编辑任何代码库文件之前，已枚举全部 13,887 个受跟踪路径。
已搜索文本文件（包括所有受跟踪的翻译），查找所要求的
版本、生命周期、Roots、Sampling、Logging、传输、Tasks 和进度
模式。依赖清单独立于关键词命中情况进行了盘点。
清单中发现 77 个清单文件、160 个英文课程/示例 README 或模块
Markdown 条目、156 个包含新旧协议术语的英文文件，以及
55 个语言目录中的 2,896 个匹配翻译文件。
这些是文件数量，而非有问题的示例数量。

搜索涵盖了 `2025-11-25`, `protocolVersion`, `MCP-Protocol-Version`,
`initialize`, `notifications/initialized`, `Mcp-Session-Id`、会话存储、
粘性路由、 `roots/list`, `list_roots`, `listRoots`、Roots 回调/变更
通知、 `sampling/createMessage`, `create_message`, `createMessage`,
`sampling_callback`, `logging/setLevel`, `set_logging_level`,
`ctx.log/debug/info/warning/error`, `send_log_message`, `notifications/message`,
`ping`, `send_ping`、资源订阅、 `Last-Event-ID`, `tasks/result`,
`tasks/list`, `-32002`和客户端到服务器的进度。
扩展集合还包括笔记本、脚本、清单和锁定文件。

大多数示例已在先前的更改中移植。匹配到某个词并不能
证明存在旧式线协议行为。例如，负向测试会断言某个已移除的
标头不存在；Apps 课程中有一个普通工具名为 `ping`；而 Java
使用 `initialize` 作为密钥生成器。它们都不是协议保活机制。

## 权威来源及其与请求的差异

对示例进行分类前请先阅读：

- [最终变更日志](https://modelcontextprotocol.io/specification/2026-07-28/changelog)
- [已弃用功能注册表](https://modelcontextprotocol.io/specification/2026-07-28/deprecated)
- [候选版本博客](https://blog.modelcontextprotocol.io/posts/2026-07-28-release-candidate/)
- [Python SDK 弃用说明](https://py.sdk.modelcontextprotocol.io/deprecated/)
- [现有迁移课程](../01-CoreConcepts/mcp-2026-07-28.md)
- [最终版本规则](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning)
- [最终 MRTR 规则](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/mrtr)
- [Tasks 扩展](https://modelcontextprotocol.io/extensions/tasks)

| 请求的功能组 | 已核实的状态及实现影响 |
| --- | --- |
| 握手、协议会话标头、协议保活 | 已从现代核心中移除；保留负向测试和有意保留的兼容性文档，不要在活动示例中推荐使用。 |
| Roots、Sampling、Logging 功能 | 已弃用，尚未移除；最早可移除时间为 2027-07-28 当日或之后的某个修订版。不要在新示例中引入它们。 |
| Sampling 替代方案 | 规范注册表建议使用直接提供方 API。MRTR 更改的是仍已弃用的 Sampling 负载的传递方式；它并未使 Sampling 成为活跃且未弃用的功能。优先采用现有的直接提供方示例。 |
| Elicitation | 使用 MRTR。最终 `inputRequests` 值包含 `method` 和 `params`；不要复制 RC 博客中已过时的 `type`/`schema` 结构。 |
| Roots 替代方案 | 使用显式工具参数、资源 URI 或服务器配置。嵌入式 Roots 请求属于兼容性支持，不是首选的新设计。 |
| 请求元数据 | 协议版本和客户端功能为必需项；客户端身份为 SHOULD，而非 MUST。在这些示例中发送身份信息。它不用于身份验证。 |
| 发现和 HTTP 路由 | 实现发现；在 HTTP 标头中镜像方法和协议版本。 `Mcp-Name` 适用于指定操作，不应不加区分地应用于每个 RPC。 |
| 结果和缓存提示 | 普通核心结果使用 `complete`；MRTR 使用 `input_required`。可缓存的已完成发现/list/读取结果需要 `ttlMs` 和 `cacheScope`；并非所有结果都可缓存。 |
| Tasks | 该扩展引入 `resultType: "task"`。保留它，而不是强制要求每个响应都 `complete`。使用 get/update/cancel；已移除的 list/结果操作并非替代方案。 |
| 通知和流式传输 | 使用经选择启用的 POST 响应订阅来接收变更。进度是服务器到客户端且限定于请求范围的。没有独立 GET 或事件重放/恢复。 |
| 日志 | 优先使用语言日志记录到 stderr 和 OpenTelemetry。每请求协议日志仍属于已弃用的兼容性行为，不是新的可观测性示例。 |
| 授权和架构 | 在兑换代码前验证已提供的颁发者；将凭据绑定到颁发者；优先采用 CIMD/预注册而非 DCR。使用实际的 JSON Schema 2020-12 支持，包括本地引用和有界验证。 |
| 字面意义上的零匹配审计 | 这与保留翻译、必需的历史迁移报告/提示、负向测试以及有效的嵌入式兼容性负载相冲突。报告原始匹配结果并对每个例外进行分类；不要删除有用的测试，也不要改写历史来人为制造零匹配。 |

已弃用注册表中“没有功能被移除”的说法 *在
生命周期政策* 之下，并不否定变更日志中记载的破坏性移除。
应以最终规范为准，而不是历史上的候选版本博客。

## SDK 支持

核查了发行说明，而不是根据主要
版本推断协议支持。支持下限与代码库测试所用的/固定目标版本是两回事。
保留 [AGENTS.md](../AGENTS.md)要求的当前目标版本，而不是
将已迁移的示例降级到最早提供支持的版本。
本地编译器或软件包镜像缺失，并不意味着任何示例属于 LEGACY。

| SDK | 根据发行证据确认的首个稳定支持版本 | 现有代码库目标版本 | 注意事项 |
| --- | --- | --- | --- |
| Python | [2.0.0](https://github.com/modelcontextprotocol/python-sdk/releases/tag/v2.0.0) | 2.3.0 | 使用 `MCPServer` 和现代 `Client`；检查实际的发现流量。 |
| TypeScript/JavaScript 模块化 SDK | [核心版 2.0.0](https://github.com/modelcontextprotocol/typescript-sdk/releases/tag/%40modelcontextprotocol%2Fcore%402.0.0) 及匹配的模块化软件包 | 2.4.0；Node 适配器 2.1.2 | 旧版单体/旧版适配器不是目标。各软件包的适配器版本彼此独立。 |
| C# | [2.0.0](https://github.com/modelcontextprotocol/csharp-sdk/releases/tag/v2.0.0) | 2.4.0，net10.0 | 核实发现/是否逐请求协商，而不只是检查软件包引用。 |
| Java | [2.2.0](https://github.com/modelcontextprotocol/java-sdk/releases/tag/v2.2.0) | 2.2.0 | 使用 `io.modelcontextprotocol.modern`。发行说明明确指出，目前尚不支持现代客户端扩展。 |
| Spring AI | [经核实支持该功能的版本 2.1.0](https://github.com/spring-projects/spring-ai/releases/tag/v2.1.0) | 2.1.0 | 显式 `MODERN` 已出现在服务器配置中。尚未独立确认最早支持的版本。 |
| Rust | [rmcp 3.0.0](https://github.com/modelcontextprotocol/rust-sdk/releases/tag/rmcp-v3.0.0) | 3.12.1 | `serve()` 本身仍会选择旧版生命周期；请使用显式发现生命周期。 |
| Inspector | [2.17.0 当前稳定版](https://github.com/modelcontextprotocol/inspector/releases/tag/2.17.0) | 2.17.0 | 此版本包含安全修复。不要使用较旧的镜像默认版本替代。 |

## 示例清单与决策

带大括号的路径表示同级文件夹，不代表还有其他未检查的项目。
`ok` 表示静态清单中未发现仍在使用的禁用功能；执行
仍 <strong>未验证</strong> ，直至在下文记录。SDK 版本提供支持，并不
意味着已实现每个可选扩展。共享测试清单继承所属示例的 SDK；仅使用云 SDK 的示例并非 MCP 服务器 SDK。
且仅使用云 SDK 的示例并非 MCP 服务器 SDK。

| 文件/文件夹 | 课程 | 语言/SDK | 所用功能 | 状态 (已移除/已弃用/正常) | SDK 是否支持 2026-07-28？ (是/否 + 版本) | 决策 (迁移 / 移除 / 旧版 / 保留) |
| --- | --- | --- | --- | --- | --- | --- |
| `02-Security/samples/cimd-dcr-auth` | 安全 | TypeScript 模块化 SDK | 现代 HTTP、CIMD、颁发者检查、显式 DCR 兼容性 | 正常 | 是，2.4.0 | 保留 |
| `03-GettingStarted/01-first-server/solution/{dotnet,java,python,rust,typescript}` | 首个服务器 | C#、Spring AI、Python、Rust、TypeScript | 发现、工具、stdio/HTTP、元数据 | 正常 | 是，2.4.0 / Java 2.2.0 对应 2.1.0 / 2.3.0 / 3.12.1 / 2.4.0 | 保留 |
| `03-GettingStarted/02-client/solution/{dotnet,java,python,rust,server,typescript}` | 客户端 | C#、Java、Python、Rust、TypeScript | 现代发现和计算器调用 | 正常 | 是，2.4.0 / 2.2.0 / 2.3.0 / 3.12.1 / 2.4.0 | 保留 |
| `03-GettingStarted/02-client/client_example_{csharp.cs,java.java,python.py,typescript.ts}` | 客户端列表 | C#、Java、Python、TypeScript | 测试套件涵盖的现代客户端示例 | 正常 | 是，由所属测试套件固定版本 | 保留 |
| `03-GettingStarted/02-client/client_example_rust.rs` | 孤立的客户端列表 | Rust | 旧版 `serve()` 以及不存在的同级计算器路径 | 已移除 | 是，rmcp 3.12.1 支持替代方案 | 移除：已在第 2 层完成；与可运行的 Rust 解决方案重复 |
| `03-GettingStarted/03-llm-client/solution/{dotnet,java,python,rust,typescript}` | 模型客户端 | C#、Java、Python、Rust、TypeScript | 直接提供方集成和工具分发 | 正常 | 是，所属清单使用当前目标版本 | 保留 |
| `03-GettingStarted/04-vscode/solution` | VS Code | 宿主配置 | 启动本地计算器 | 正常 | 是，引用现代服务器；宿主支持情况另行处理 | 保留 |
| `03-GettingStarted/05-stdio-server/solution/{dotnet,python}` | Stdio | C#、Python | 现代本地传输 | 正常 | 是，2.4.0 / 2.3.0 | 保留 |
| `03-GettingStarted/05-stdio-server/solution/typescript` | Stdio | TypeScript | 当前模块化服务器，但软件包描述已过时 | 正常 | 是，2.4.0 | 迁移：更正规范标签并验证可执行文件。 **已在第 1 层完成:** `package.json` 描述现已注明 2026-07-28；已验证构建、原始 stdio 线协议和 Inspector 2.17.0 (见结果) |
| `03-GettingStarted/06-http-streaming/solution/{dotnet,python}` | Streamable HTTP | C#、Python | 请求范围内的进度和无状态调用 | 正常 | 是，2.4.0 / 2.3.0 | 保留 |
| `03-GettingStarted/06-http-streaming/solution/java/{calculator-client,calculator-server}` | Streamable HTTP | Java/Spring AI | 现代客户端、MODERN 服务器、进度 | 正常 | 是，2.2.0 / Spring AI 2.1.0 | 保留 |
| `03-GettingStarted/06-http-streaming/solution/rust/{calculator-httpclient,calculator-httpserver}` | Streamable HTTP | Rust | 显式发现、无状态 HTTP | 正常 | 是，3.12.1 | 保留 |
| `03-GettingStarted/07-aitk/solution` | 工具包作业 | Python 列表 | 计算器平方根工具 | 正常 | 是，引用 Python 2.3.0 解决方案 | 保留 |
| `03-GettingStarted/10-advanced/code/{python,typescript}` | 高级服务器 | Python/TypeScript | 架构和低级工具处理程序 | 正常 | 是，2.3.0 / 2.4.0 | 保留 |
| `03-GettingStarted/11-simple-auth/code/basic/{python,typescript}` | 本地 Bearer 身份验证 | Python/TypeScript | 受保护的现代端点 | 正常 | 是，2.3.0 / 2.4.0 | 保留 |
| `03-GettingStarted/11-simple-auth/code/jwt-lab/{python,typescript}` | JWT 实验 | JWT 库，不含 MCP SDK | 令牌验证练习 | 正常 | 是，通过配套的现代身份验证示例支持；无独立 MCP 依赖 | 保留 |
| `03-GettingStarted/11-simple-auth/solution/{python,typescript}` | 范围限定身份验证 | Python/TypeScript | JWT 访问令牌和现代工具 | 正常 | 是，2.3.0 / 2.4.0 | 保留 |
| `03-GettingStarted/14-sampling/code/python` | 客户端拥有的模型请求 | Python | 将已弃用的 Sampling 嵌入 MRTR、提供方回调、直接 LLM 对比 | 已弃用 | 是，2.3.0；不属于 SDK 不受支持的例外 | 移除：已在第 2 层完成；已链接直接提供方和 Elicitation 替代方案 |
| `03-GettingStarted/14-sampling/solution/python` | 产品描述赋值 | Python | 通过 MRTR 传递相同的已弃用 Sampling payload | 已弃用 | Y，2.3.0 | 删除：第 2 层已完成；有用的学习要点已保留在替代说明中 |
| `03-GettingStarted/15-mcp-apps/{assignment/typescript/my-app,code/typescript/my-app,ext-apps/examples/basic-host}` | MCP Apps | TypeScript；ext-apps | UI 资源、沙盒化宿主、应用工具调用 | 正常 | Y，core 2.4.0；ext-apps 2.0.4 | 保留；区分应用工具名称与已移除的 core RPC |
| `03-GettingStarted/15-mcp-apps/code/typescript` | Apps 启动器 | npm 封装 | 启动子项目 | 正常 | Y，通过子项目清单 | 保留 |
| `03-GettingStarted/16-foundry-toolbox/python` | Foundry Toolbox | Python/provider SDK | 针对外部服务的 Toolbox 发现 | 正常 | Y，MCP 2.3.0；未验证在线服务 | 保留 |
| `03-GettingStarted/samples/{csharp,java/calculator,javascript,python,rust,typescript}` | 计算器 | 六种主要语言 | 工具、发现、现代传输 | 正常 | Y，当前目标版本固定值 | 保留 |
| `03-GettingStarted/tests/{dotnet,javascript,python}` | 共享检查 | C#, Node、Python | 正向现代行为和针对已移除方法的负向断言 | 正常 | Y，所属示例固定的版本 | 仅迁移与变更耦合的测试/已移除示例；保留负向断言 |
| `04-PracticalImplementation/samples/csharp/{src/AppHost,src/Calculator,src/ServiceDefaults,tests}` | 实际部署 | C#/Aspire | 现代 HTTP 和服务默认值 | 正常 | Y，MCP 2.4.0；基础设施项目没有 MCP 依赖 | 保留 |
| `04-PracticalImplementation/samples/java/containerapp` | 内容安全 | Java/LangChain4j | 现代工具调用和外部安全提供方 | 正常 | Y，已配置现代客户端；提供方需要凭据 | 保留 |
| `04-PracticalImplementation/samples/{javascript,typescript,python}` | 实用服务器 | JavaScript、TypeScript、Python | 现代工具/资源/提示 | 正常 | Y，2.4.0 / 2.3.0 | 保留 |
| `04-PracticalImplementation/pagination` | 分页 | Python | 有界列表和游标 | 正常 | Y，共享 Python 2.3.0 套件 | 保留 |
| `05-AdvancedTopics/samples` 和根目录 requirements | 共享高级套件 | Python | 显式句柄、MRTR elicitation、进度、直接 provider、队列传输 | 正常 | Y，2.3.0 | 保留；另行扩展语言覆盖范围 |
| `05-AdvancedTopics/mcp-root-contexts` | 显式上下文 | Python 共享套件 | 显式参数/资源和授权句柄，而非 Roots 能力 | 正常 | Y，2.3.0 | 保留：已是有用的替代方案 |
| `05-AdvancedTopics/mcp-sampling` | 直接 provider 生成 | Python 共享套件 | Provider Responses API，而非协议 Sampling | 正常 | Y，2.3.0 | 保留：注册表推荐的替代方案 |
| `05-AdvancedTopics/mcp-oauth2-demo` | OAuth | Java/Spring AI | 现代受保护服务器 | 正常 | Y，2.2.0 / 2.1.0 | 保留 |
| `05-AdvancedTopics/web-search-mcp` | 网页搜索 | Python 共享套件 | 搜索工具和直接 provider 调用 | 正常 | Y，2.3.0 | 保留 |
| `05-AdvancedTopics/mcp-foundry-agent-integration` | Agent 集成 | Python/notebook | 本地 MCP 桥接和云边界 | 正常 | Y，共享版本固定为 2.3.0；未验证在线服务 | 保留 |
| `05-AdvancedTopics/mcp-foundry-toolbox/{python,dotnet/Caller,dotnet/HostedAgent,dotnet/tests}` | 托管 Agent | Provider/agent SDK | 外部 toolbox 审批和工具搜索 | 正常 | 没有直接 MCP server SDK；外部协议未经验证 | 保留，并明确保留服务版本方面的注意事项 |
| `06-CommunityContributions/samples/python` | CSV 贡献 | Python | 现代工具和有界 CSV 输入 | 正常 | Y，2.3.0 | 保留 |
| `07-LessonsfromEarlyAdoption/samples/python` | 早期采用场景 | Python | 现代工具和隔离 provider 的测试 | 正常 | Y，2.3.0 | 保留 |
| `08-BestPractices/samples/python` | 最佳实践 | Python | 工具验证、有界行为、现代元数据 | 正常 | Y，2.3.0 | 保留 |
| `08-BestPractices/reliability-sidecars/python` | 可靠性 sidecar | Python，无 MCP 依赖 | 应用级重试和幂等性 | 正常 | 无 wire SDK；可与现代服务器搭配使用 | 保留 |
| `09-CaseStudy/docs-mcp/solution/python` | 文档检索 | Python | 现代文档工具和学习计划 | 正常 | Y，2.3.0 | 保留 |
| `09-CaseStudy/docs-mcp/solution/scenario3` | 编辑器文档 | 宿主配置 | VS Code 中的外部服务器 | 正常 | 外部宿主/服务器行为未经验证 | 保留 |
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/{lab2/code,lab3/code/weather_mcp,lab4/code/github_mcp_server}` 和根目录 pyproject | 工作流实验 | Python | 浏览器/天气/GitHub 工具、发现、显式审批 | 正常 | Y，2.3.0 | 保留 |
| `11-MCPServerHandsOnLabs/solution` 和 requirements-test | 数据库/RAG 实验 | Python | 现代工具、MRTR、已弃用的协议日志调用 | 已弃用 | Y，2.3.0 | 将日志输出迁移到 stderr，并更新相关检查/文档。 **已在第 1 层完成:** `sales_summary` 通过以下方式将日志写入 stderr： `logging`；wire 测试、五个实验 README 和 `VALIDATION.md` 已更新 (参见结果) |
| `00-Introduction`, `01-CoreConcepts`, `02-Security`, `03-GettingStarted`, `04-PracticalImplementation`, `05-AdvancedTopics`, `06-CommunityContributions`, `07-LessonsfromEarlyAdoption`, `08-BestPractices`, `09-CaseStudy`, `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit`, `11-MCPServerHandsOnLabs`, `12-tooling` 英文课程文案 | 课程 | 文档和内嵌代码片段 | 当前说明和历史/弃用引用 | 正常 | 对代码片段应用所属 SDK 表 | 迁移剩余建议/仅导航；保留准确警告 |
| `01-CoreConcepts/mcp-2026-07-28.md` | 变更内容 | 历史比较 | 有意保留的变更前/和变更后 wire 示例 | 正常 | 不是可执行的旧版示例 | 保留；绝不删除 |
| `AUDIT_REPORT.md`, `REMEDIATION_REPORT.md`, `changelog.md` | 历史证据 | 文档 | 早期修订和记录的限制 | 正常 | 不可运行的示例 | 保留历史；补充当前结果 |
| `translations/**`, `translated_images/**` | 生成的课程内容 | 生成的副本 | 较早的协议引用，包括已从英文课程中移除的内容 | 已弃用/已移除的引用 | 不要根据翻译后的文案推断 SDK 支持情况 | 保持原样；从受影响的英文源文件重新生成 |

此初始清单中没有已确认的不受支持 SDK 的 LEGACY 示例。
不要因为现代功能兼容的 SDK 在这台机器上执行失败
就错误地添加旧版横幅。功能支持缺失应列入差距表。

## 移除记录

第 2 层从第 1 层基线中删除以下文件。以下路径是
历史记录，并非指向已不存在文件的链接。受保护的
变更说明课程和生成的译文均保持不变。

| 实际移除或保留的区域 | 原因 | 替代内容 |
| --- | --- | --- |
| 删除 `03-GettingStarted/02-client/client_example_rust.rs` | 旧版生命周期；与可运行的现代 Rust 客户端重复，且没有独立清单/测试入口；引用了不存在的同级服务器 | [现代 Rust 解决方案](../03-GettingStarted/02-client/solution/rust/README.md)；客户端课程保留该链接并添加替代说明 |
| 删除 `03-GettingStarted/14-sampling/code/python/{.env.example,README.md,client.py,provider.py,requirements.txt,server.py,server_direct_llm.py}` | MRTR 传输是现代的，但 Sampling 仍已弃用；直接 provider 对比与现有生成教学重复 | [直接 provider 模型客户端](../03-GettingStarted/03-llm-client/README.md), [直接生成](../05-AdvancedTopics/mcp-sampling/README.md)，以及 [MRTR elicitation](../05-AdvancedTopics/mcp-protocol-features/README.md) |
| 删除 `03-GettingStarted/14-sampling/solution/README.md` 和 `solution/python/{.env.example,README.md,client.py,requirements.txt,server.py}` | 产品赋值重复使用相同的已弃用功能，并依赖已删除的 provider 辅助程序 | [课程替代说明](../03-GettingStarted/14-sampling/README.md)；不保留重复的赋值内容或失效的未来示例链接 |
| 从中移除教程章节和代码片段 `03-GettingStarted/14-sampling/README.md` | 旧文本错误地将 MRTR 描述为使 Sampling 成为当前功能 | 在现有路径保留简短替代说明，包含直接 provider、/当前 elicitation 和规范性弃用/变更日志链接 |
| 删除 `03-GettingStarted/tests/python/test_sampling.py`；仅替换与功能无关的保护检查 | 示例专用目录/provider 检查已不再归属任何示例；删除无关的续接保护会导致覆盖回退 | [仅用于测试的 elicitation 夹具](../../../03-GettingStarted/tests/python/mrtr_fixture.py), [MRTR 回归测试](../../../03-GettingStarted/tests/python/test_mrtr.py)，以及现有的 [直接 provider 测试](../../../03-GettingStarted/tests/python/test_llm.py); `test_auth.py` 保留经过身份验证的主体绑定 |
| 独立 Roots/Module 05 中 Sampling 课程的文件夹名称 | 非删除候选项：内容已经教授显式上下文/直接 API | 保留当前替代内容并澄清弃用说明 |
| 名为 `ping` | 的 Apps 应用工具 `tools/call` 不是已移除的 core RPC；普通名称由应用自行定义 | 保留 Apps 功能；仅在需要避免混淆时澄清或重命名 |

总共移除了 15 个文件：Rust 列表文件、13 个第 14 课代码/文档文件
以及 Sampling 测试文件。课程路径保留为简短说明。
SDK 版本未变；移除两个过时清单不算版本升级。

入站导航修复涵盖根目录 `README.md`, `study_guide.md`,
`03-GettingStarted/README.md`、客户端和高级服务器课程、Apps
导航、共享 Python 测试文档，以及当前的 `changelog.md`
入口。历史变更日志/审计路径提及保留为历史记录，而非活动的
链接或说明。 `.github/samples.json` 不再注册这两个已删除示例
，文档代码片段检查不再要求替代说明中包含 Python 围栏
，CI 选择回归检查会拒绝已退役的根路径。

续接完整性、过期处理、请求/调用方绑定和相同内容重放
仍通过真实 SDK elicitation 进行覆盖。仅用于测试的夹具并非新的
差距示例、生产审批系统，也不是第 3 层的替代品。

## 课程地图

语言指可运行的源代码或演示的代码片段，而非译文。
Module 03 通常支持 Python、TypeScript、C#、Java 和 Rust；其 JavaScript
计算器也是一等示例。Module 05 主要使用 Python，另有 Java
OAuth 和 Python/C# 托管 Agent。以下语言缺失并不代表 SDK 故障。

| 模块/课程 | 概念 | 语言或形式 |
| --- | --- | --- |
| 00 简介；术语表 | 宿主、客户端、服务器、术语 | 概念性 |
| 01 核心概念；变更内容 | 工具/资源/提示、元数据、发现、历史差异 | Python、JavaScript、C#、Java 代码片段；迁移示意图 |
| 02 安全；安全控制；最佳实践和快速参考页面 | 授权边界、提示注入、信任、作用域 | 概念、TypeScript CIMD 示例 |
| 02 Azure Content Safety 和实现指南 | Provider 安全边界 | 与实用示例关联的概念 |
| 03.01 第一个服务器 | 工具和传输 | Python、TypeScript、C#、Java、Rust |
| 03.02 客户端 | 发现、工具列表/调用 | Python、TypeScript、C#、Java、Rust |
| 03.03 LLM 客户端 | 由客户端负责的直接 provider 集成 | Python、TypeScript、C#、Java、Rust |
| 03.04 VS Code | 宿主配置 | JSON 和可运行服务器链接 |
| 03.05 Stdio | 本地进程传输、stderr 规范 | Python、TypeScript、C# |
| 03.06 HTTP 流式传输 | 无状态 HTTP、请求范围内的进度 | Python、C#、Java、Rust |
| 03.07 工具包 | 宿主/模型实验 | Python 赋值和宿主指南 |
| 03.08 测试 | Wire 断言和 provider 模拟 | 共享 Python、Node、C#、Java、Rust 套件 |
| 03.09 部署 | 无状态部署和授权 | 概念性 |
| 03.10 高级 | 底层工具和验证 | Python、TypeScript |
| 03.11 简单身份验证 | Bearer/JWT 访问令牌、作用域 | Python、TypeScript |
| 03.12 宿主 | 特定宿主的配置 | JSON 和指南 |
| 03.13 Inspector | 工具发现、执行、调试 | Inspector 命令 |
| 03.14 Sampling 替代说明 | 直接 provider 和 elicitation 指引；已弃用的教程已在第 2 层移除 | 仅供参考；没有可运行的 Sampling 演示 |
| 03.15 Apps | UI 资源、工具、沙盒化宿主 | 仅 TypeScript |
| 03.16 Foundry Toolbox | 外部 toolbox 工具 | Python；需要云服务 |
| 03.17 无状态核心 | 发现、元数据、显式句柄、轮询监听器、私有缓存提示 | Python、TypeScript、C# |
| 03.18 多轮往返输入 | Elicitation、用户决策、受保护状态、重试 ID、重放限制 | Python、TypeScript、C# |
| 03 计算器 | 工具实现、错误、现代 wire 检查 | Python、TypeScript、JavaScript、C#、Java、Rust |
| 04 实际实现；分页 | 工具/资源/提示、内容安全、部署、分页 | Python、TypeScript、JavaScript、C#、Java；Python 中的分页 |
| 05.01 集成 | Provider 边界 | 共享 Python |
| 05.02 多模态 | 类型化图像/音频/文本内容 | 共享 Python |
| 05.03 OAuth | 受 OAuth 保护的现代 MCP | Java/Spring AI |
| 05.04 显式上下文 | 允许列表参数、资源 URI、过期句柄 | 共享 Python |
| 05.05 路由 | 应用路由；标头指南 | 共享 Python；没有可运行的标头网关 |
| 05.06 直接生成 | 直接 provider API、预算、故障处理 | 共享 Python |
| 05.07 扩缩容 | 副本与应用程序状态 | 概念性内容；没有可运行的轮询示例 |
| 05.08 安全 | 逐操作授权 | Python 链接和指南 |
| 05.09 网络搜索 | 基于提供商的工具 | Python |
| 05.10 实时流式传输 | 有界进度/取消 | 共享 Python；没有可运行的订阅示例 |
| 05.11 实时搜索 | 上下文感知查询 | 共享 Python |
| 05.12 Entra | 身份与授权 | 指南；云边界 |
| 05.13 Foundry 代理集成 | MCP 桥接和提供商隔离 | Python/笔记本 |
| 05.14 上下文工程 | 上下文预算和检索 | 共享 Python |
| 05.15 自定义传输 | 承载实际 MCP 消息的进程内队列 | Python |
| 05.16 协议功能 | 发现、MRTR 引导、进度、缓存提示 | 共享 Python |
| 05.17 对抗性代理 | 共享工具、相互对立的推理角色 | 共享 Python |
| 05.18 托管代理 | 工具箱发现、审批、工具搜索 | Python、C#；需要云环境 |
| 06 社区 | 贡献设计和有界 CSV 工具 | Python |
| 07 早期采用；Microsoft 服务器 | 场景权衡和主机/服务边界 | Python 场景和概念性指南 |
| 08 最佳实践；可靠性辅助组件 | 验证、重试、幂等性、取消 | Python |
| 09 案例研究索引 | 生产模式和注意事项 | 概念性内容 |
| 09 Azure DevOps/YouTube | 外部自动化和写入审批 | 概念性内容/外部 |
| 09 API Management | API 到工具的网关 | 外部/云指南 |
| 09 Docs MCP，场景 1–3 | 检索、学习计划、编辑器集成 | Python 和主机配置 |
| 09 Publora | 远程发布和授权 | 外部服务指南 |
| 09 旅行代理 | 代理编排 | 外部示例指南 |
| 10 实验 1 | 模型和主机 | 工具包配置 |
| 10 实验 2 | 浏览器工具和模型客户端 | Python |
| 10 实验 3 | 天气服务器和 Inspector | Python |
| 10 实验 4 | 已授权的 GitHub/VS Code 自动化 | Python |
| 11.00 简介 | 数据库集成 | Python 共享零售解决方案 |
| 11.01 架构 | 仓库/提供商边界 | Python 共享零售解决方案 |
| 11.02 安全 | 门店授权和多租户 | Python 共享零售解决方案 |
| 11.03 设置 | 依赖项和本地服务 | Python、SQL、容器 |
| 11.04 数据库 | 架构、行级安全、向量 | SQL |
| 11.05 MCP 服务器 | 现代生命周期和 MRTR | Python |
| 11.06 工具 | 有界零售查询 | Python |
| 11.07 语义搜索 | 嵌入边界和检索 | Python、PostgreSQL/pgvector |
| 11.08 测试 | 协议和数据库集成 | Python |
| 11.09 VS Code | 本地主机配置 | JSON |
| 11.10 部署 | 受保护的远程边界 | 指南；本地示例使用 stdio |
| 11.11 监控 | 应用程序日志和指标 | Python；协议日志记录需要迁移 |
| 11.12 最佳实践 | 授权、故障处理、运维 | Python 共享解决方案 |
| 12 工具；12.01 Copilot 应用 | 主机设置和工具审批 | 配置和指南 |

## 差距分析

P1 是核心服务器/客户端正确性以及替换已移除的教学内容。
P2 是可选扩展、运维深度和更多语言的功能对等。
P3 是补充性教学内容。拟议路径在实际创建之前不是链接。
对整个仓库进行源代码搜索，没有找到明确的可运行 `subscriptions/listen`,
`tasks/get`, `tasks/update`, `traceparent`，或 JSON Schema `2020-12` 练习。
SDK 隐式支持并不等同于课程实际演示该功能。

| 概念 | 目前是否已涵盖？ (位置) | 差距 | 拟议示例 | 目标模块 | 语言 | 优先级 (P1/P2/P3) |
| --- | --- | --- | --- | --- | --- | --- |
| 无状态请求和显式句柄 | [03.17](../03-GettingStarted/17-stateless-core/README.md)，在第 3 层添加 | 三种语言均已补齐；分布式持久化不在范围内 | 共享应用程序存储、显式购物篮句柄、两个监听器，无亲和性 | 03 | Python、TypeScript、C# | P1 |
| 发现和版本选择 | [03.17](../03-GettingStarted/17-stateless-core/README.md)，在第 3 层添加 | 三种语言均已补齐；已在 CI 中验证精确的 Python 固定版本 | 实际 STDIO 发现、不支持的打开版本错误、HTTP 恢复、仅限现代 SDK 的客户端 | 03 | Python、TypeScript、C# | P1 |
| MRTR 引导 | [03.18](../03-GettingStarted/18-multi-round-trip/README.md)，在第 3 层添加 | 三种语言均已补齐；已在 CI 中验证精确的 Python 固定版本 | 非敏感用户输入、接受/拒绝/取消、受保护的状态、精确回显和新 ID | 03 | Python、TypeScript、C# | P1 |
| Roots 替代方案 | [03.17](../03-GettingStarted/17-stateless-core/README.md)，在第 3 层添加 | 三种语言均已补齐 | 将允许列表中的文档键作为普通参数；不使用任意路径或 Roots 能力 | 03 | Python、TypeScript、C# | P1 |
| Sampling 替代方案 | 03.03 中的直接提供商客户端；05.06 中的生成； [替代说明](../03-GettingStarted/14-sampling/README.md) | 通过复用和新增跨语言用户输入/上下文链接 | 没有重复的 Sampling 负载示例；MRTR 不会使 Sampling 取消弃用 | 03 和 05 | 现有的 Python、TypeScript、C#、Java、Rust 客户端 | P1 |
| 更改订阅 | 协议中的说明文字/流式传输课程 | 没有可运行的选择性启用流、确认、通知标记、断开连接清理 | `mcp-subscriptions` | 05 | Python、TypeScript、C# 源代码验证后 | P2 |
| Tasks 扩展 | 核心概念和迁移课程说明文字 | 没有可运行的持久任务/获取/更新/取消生命周期 | `mcp-tasks` 并显式协商扩展及处理终止错误 | 05 | Python、TypeScript、C# 源代码验证后；已确认 Java 2.2 现代客户端存在扩展缺口 | P2 |
| MCP Apps | 可运行的 TypeScript 服务器/03.15 中的主机 | Python/C# 功能对等和主机矩阵 | 扩展现有课程，而不是再复制一份 TypeScript | 03.15 | Python、C# 仅在验证扩展 SDK API 后 | P2 |
| 缓存范围和路由标头 | [03.17](../03-GettingStarted/17-stateless-core/README.md) 网关和线路检查 | 标头一致性/已涵盖私有零 TTL 提示；缓存命中隔离仍推迟处理 | 没有缓存实现，也不声称已测试缓存复用 | 03/05 | Python、TypeScript、C# | P2 |
| OpenTelemetry 和 stderr | stderr 记录器和监控说明文字 | 没有追踪上下文传播练习；零售示例仍会发出已弃用的协议日志 | `mcp-observability`，明确的 `_meta` 上下文和 stderr 捕获 | 05 | Python、TypeScript、C# 源代码验证后 | P2 |
| 授权加固 | TypeScript CIMD 示例和颁发者测试 | 其他语言的功能对等；不能假定已测试外部身份验证服务 | 扩展现有授权课程，而不是重复创建 | 02 | Python、C# 验证身份验证 SDK 支持后 | P2 |
| 完整的 JSON Schema 2020-12 | 常规生成的架构 | 没有针对 `$defs`/`$ref`/组合和非对象输出的重点演示 | `mcp-json-schema` 使用仅限本地的引用解析和验证边界 | 05 | Python、TypeScript、C# 源代码验证后 | P2 |
| 迁移前/迁移后 | 受保护的 01 变更说明课程 | 没有可运行的并排迁移差异 | 在替代示例得到验证后，向现有课程添加带注释的差异 | 01 | 先使用 Python；不要恢复旧版建议 | P3 |

## 验证计划和证据

**清查已完成:** 已扫描所有受版本控制的文件、SDK 清单、英文主题图谱，
并对照官方规范和发行说明检查支持情况。
**第 1 层执行证据:** 记录于
[第 1 层结果](#layer-1-outcomes-migration-pr)。第 1 层未更改的示例
未重新执行，先前的仓库测试声明也不是新近取得的
证据。

初始环境检查仅发现 Windows Store Python 启动器；PATH 中没有
Node/npm/Java/Maven/或 Rust 命令；此外还有一个未报告任何已安装
SDK 的 .NET 启动器。Python 清查尝试未能启动 Python 进程，
随后中止；已完成的清查改用 PowerShell/中的 .NET。
仅在遇到具体缺少工具的错误后，尝试隔离式工具配置，不要
更改共享计算机设置。不要将运行时不可用归咎于
沙盒，也不要错误地将示例标记为 LEGACY。

对每个变更/或新增示例记录：确切的 SDK/运行时、构建/测试命令、
退出代码、协议/版本错误、请求元数据、 `resultType`、缓存提示、
暴露的功能，以及 Inspector 2.17.0 的结果。出现弃用警告时测试失败。
对于原始 HTTP，验证必需的标头以及协议会话状态不存在。
仅在测试中模拟提供商边界；单独报告实时提供商检查。
清理验证过程中启动的所有进程。

对英文版本和译文运行本地链接目标及片段验证，
并将既有的译文故障与回归问题区分开来。不能手动修复
翻译文件。外部链接可用性需要单独进行网络
检查；仅检查语法的 Markdown grep 不是链接检查器。
如果任何类别仍未检查或检查失败，就不要声称不存在失效链接。

## 第 1 层结果 (迁移 PR)

日期：2026-12-04。分支 `leestott-migrate-samples-mcp-2026-07-28`.

### 所做更改

| 路径 | 更改 | 原因 |
| --- | --- | --- |
| `11-MCPServerHandsOnLabs/solution/server.py` | `sales_summary` 日志 `sales_summary row_count=<n>` 通过 Python `logging` (stderr) 而非 `ctx.session.send_log_message` | 协议 Logging 能力于 2026-07-28 弃用；SDK 辅助工具在基线运行中产生了 `MCPDeprecationWarning` (4 条警告) |
| `11-MCPServerHandsOnLabs/solution/tests/stdio_server.py` | 调用 `logging.basicConfig(level=logging.INFO)` 位于测试服务器入口点 | 使 stderr 行在线路测试中可观察 |
| `11-MCPServerHandsOnLabs/solution/tests/test_stdio.py` | `wire` 测试夹具捕获 stderr； `test_wire_mrtr_and_stderr_logging` 断言没有 `notifications/message` 即使存在 `io.modelcontextprotocol/logLevel: info`，也会断言 stderr 行，并断言重试不会发送日志通知 | 取代了断言协议日志通知会到达的做法 |
| `11-MCPServerHandsOnLabs/{README.md,01-Architecture,05-MCP-Server,08-Testing,11-Monitoring}/README.md` | 课程文本现在说明，操作员日志写入 stderr，且不会发出协议日志通知； `08-Testing` 并展示 `-W error` pytest 命令 | 保持英文课程与代码一致 |
| `11-MCPServerHandsOnLabs/solution/VALIDATION.md` | 已更新的条目以及“2026-12-04 重新验证”小节 | 记录偏差和证据 |
| `03-GettingStarted/05-stdio-server/solution/typescript/package.json` | `description` 写的是 2026-07-28 (原为 2025-11-25) | 过时的标签；代码已经使用 `serveStdio` 搭配 `legacy: "reject"` |
| `changelog.md` | 新增“2026 年 12 月 4 日”条目 | 仓库对重大更改的惯例 |

### SDK 版本升级

无。所有清单均已符合 AGENTS.md 中的目标固定版本 (Python `mcp`
2.3.0，TypeScript 2.4.0（Node 适配器 2.1.2），C# net10.0 上的 2.4.0，Java SDK
2.2.0，搭配 Spring AI 2.1.0， `rmcp` 3.12.1，Inspector 2.17.0)。SDK 表中的支持下限另行报告，且没有降级任何版本。
上面的 SDK 表中会单独报告支持下限，而且没有降级任何版本。

### 已验证的入口点 (静态审查，无需更改)

| 领域 | 证据 | 结果 |
| --- | --- | --- |
| TypeScript/JavaScript 客户端 | `versionNegotiation` 固定到 2026-07-28 | 现代；无需更改 |
| TypeScript/JavaScript stdio 服务器 | `serveStdio(..., { legacy: "reject" })` | 现代；无需更改 |
| TypeScript/JavaScript HTTP 服务器 | `createMcpHandler` 按请求传输 | 现代；无需更改 |
| C# | 每个客户端都设置 `McpClientOptions { ProtocolVersion = "2026-07-28" }`；HTTP 服务器使用 `WithHttpTransport(o => o.Stateless = true)` | 现代；无需更改 |
| Java | 每个导入都为 `io.modelcontextprotocol.modern.*`；Spring AI 服务器选择 `MODERN` | 现代；无需更改 |
| Rust stdio 服务器 (`01-first-server/solution/rust`, `samples/rust`) | 它们调用 `.serve(stdio())` 但将 `supported_protocol_versions()` 覆盖为 `[V_2026_07_28]` 仅限于。在 rmcp 3.12.1 中 `serve_server_with_ct_inner` 响应 `server/discover`，接受第一个包含完整内联 `_meta`的请求，并拒绝 `initialize` 因为 `negotiate_protocol_version` 找不到通过握手完成的版本。清查中关于 `serve()` 的注意事项适用于客户端一侧。 | 根据源代码阅读判断为现代； <strong>未经执行验证</strong> (未配置 Rust 工具链；未更改 Rust 文件) |
| Python `docs_client.py` | 默认值为 `PROTOCOL_VERSION` 真实的 `send_discover`; `--legacy-server` 仅在显式指定外部端点时选择启用，会输出 stderr 通知，并且在捆绑演示中会被拒绝 | 有意保留的兼容性选项；无变化 |
| Python `ClientSession(*streams)` 在 `05-AdvancedTopics/samples/queue_transport.py` | 使用 `python -W error`：发现列表显示 2026-07-28， `tools/list` 和 `tools/call` 成功，退出代码为 0 | 现代；无变化 |
| 孤立的 `client_example_rust.rs`，lesson-14 Sampling 文件夹 | 未触及 | 属于移除层 |

### 验证证据

主机运行时已配置在隔离的会话文件夹中；未更改任何共享
环境。Python 3.13.17 (官方 NuGet 包)，Node 26.14.0
(已根据官方 `SHASUMS256.txt`) 进行 SHA-256 验证，npm 版本为 11.21.3。

| 检查项 | 命令 (在所述目录中) | 结果 |
| --- | --- | --- |
| 修复前的 Labs 基线 | `pytest -q -W error::DeprecationWarning -W error::mcp.MCPDeprecationWarning` 在 `11-MCPServerHandsOnLabs/solution` | 39 项通过，1 项跳过，4 项 `MCPDeprecationWarning` 来自 `server.py:99` |
| 筛选器能捕获旧代码 | 使用旧代码运行相同 `server.py` 恢复 | 4 项失败 |
| 修复后的 Labs | 相同命令 | 39 项通过，1 项跳过，无警告 (最终运行时间：2026-12-04 16:42 UTC) |
| Labs 安装和编译 (`.github/samples.json`) | `pip check`; `python -m compileall -q .` | 没有损坏的依赖项；退出代码为 0 |
| TypeScript stdio 构建 | `npm ci` 然后 `npm run build` 在 `03-GettingStarted/05-stdio-server/solution/typescript` | 退出代码为 0 |
| TypeScript stdio 线路 | 通过 stdio 传输原始 JSON-RPC | `server/discover` 返回 `resultType: "complete"` 并 `supportedVersions: ["2026-07-28"]`; `tools/list` 以及 `tools/call` 成功； `ping` 以及 `initialize` 返回 -32601；stdout 仅包含 JSON-RPC |
| TypeScript stdio Inspector | Inspector 2.17.0 CLI， `--protocol-era modern`, `tools/list` 以及 `tools/call` | 成功 |
| 队列传输示例 | `python -W error queue_transport.py` 在 `05-AdvancedTopics/samples` | 退出代码为 0 |
| Markdown lint | `markdownlint-cli2` 对 7 个已更改的 Markdown 文件运行，与基线比较 | 前后均有 351 条发现；没有新增发现 (均为既有问题，主要是 MD013/MD022/旧版 `changelog.md` 条目中的 MD032) |
| 本地链接和片段 | 针对 7 个已更改 Markdown 文件的脚本 | 已检查 80 个本地链接，0 个缺失，0 个错误片段 |

### 未验证项目和阻碍因素

- **Labs 数据库测试.** 有一项测试被跳过，因为 `TEST_DATABASE_URL` 未设置。没有可用的实时 PostgreSQL/和 pgvector。
- **本地 `httpx2` 固定版本.** `requirements-test.txt` 固定为 2.17.0；唯一可访问的索引是 (过时的 Microsoft 软件包代理) 其最高版本为 2.16.2，且 `files.pythonhosted.org` 此主机上的 TLS 握手失败。本地 Labs 套件使用 2.16.2 运行。未使用 TLS 绕过标志，也未进行全局安装。 **协调员报告的上游 CI 更新:** [第 1 层 Linux Labs 作业](https://github.com/microsoft/mcp-for-beginners/actions/runs/47380283122/job/145206990877) 已安装精确版本 `mcp==2.3.0` 以及 `httpx2==2.17.0`; `python -m pytest -q` 结果为 `39 passed, 1 skipped in 3.00s` 在 `2026-12-04T16:51:34.6614726Z`。这解决了 CI 中离线运行精确固定版本 Labs 的问题，但本地镜像限制仍然存在。
- **Labs 服务器的 Inspector.** 本次更改未重新运行；此前记录的运行结果见 `VALIDATION.md`。stdio 线路测试覆盖相同的行为。
- **Inspector Web 模式.** Inspector 2.17.0 默认使用旧协议时期，因此除非传入 `--protocol-era modern` ，否则针对仅支持现代协议的服务器进行临时 CLI 调用会被拒绝。现有的 `npm run inspector` 脚本和 README 均未更改；用户可在 UI 中选择现代时期。此处仅记录为观察结果。
- **TypeScript stdio 版本固定.** `serveStdio` 会将连接固定为首个请求的版本。如果第一个请求中的 `protocolVersion` 无效，则返回 -32022；但首个请求有效后，后续不同的版本不会被拒绝。这与 TypeScript SDK 2.4.0 迁移说明一致，并非示例中的缺陷。
- **未在第 1 层执行:** Java、C# 和 Rust 示例 (未配置 JDK/Maven、.NET SDK 或 Rust 工具链，且这些代码均未更改)，以及第 1 层未触及的示例套件。不要将这些解读为支持缺失或 LEGACY 状态。
- **仓库链接基线 (由协调员报告).** 已检查 8,375 个受跟踪的 Markdown 文件和 36,470 个本地目标候选项，并过滤了 56 个行内代码误报。缺失的本地目标：英文 0 个，生成的翻译 2,413 个 (例如 `translations/ar/01-CoreConcepts/README.md:71` 到 `./mcp-2026-07-28-release-candidate.md`，以及 `translations/ar/02-Security/README.md:492` 到 `./mcp-security-best-practices-2025.md`)。这些问题早于本次工作，不能手动编辑。外部 HTTP 链接 (共 54,630 处) 以及带片段的 973 个链接均未检查，因此不声称整个仓库“没有损坏的链接”。

### 分类后的 grep 例外

有意不执行字面意义上的零匹配 grep。受保护的迁移课程之外仍有以下命中：
：

- 断言不存在 `Mcp-Session-Id` ： `03-GettingStarted/tests/*`, `02-Security/samples/cimd-dcr-auth/test/server.test.ts`, `05-AdvancedTopics/tests/test_advanced.py`, `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/.../test_protocol.py`, `09-CaseStudy/docs-mcp/.../test_scenarios.py`，以及 Java 和 Rust 测试。
- `05-AdvancedTopics/tests/test_advanced.py:195`，其断言 `ping` 和 `logging/setLevel` 会被拒绝。
- 历史或说明性 `2025-11-25` 文本，位于 `01-CoreConcepts/mcp-2026-07-28.md`, `01-CoreConcepts/README.md`, `08-BestPractices/README.md`, `changelog.md`, `AUDIT_REPORT.md` 和 `05-AdvancedTopics/mcp-foundry-toolbox/README.md`.
- Lesson-14 `sampling_callback` 以及 `03-GettingStarted/tests/python/test_sampling.py` 在第 1 层中存在；两者都将在第 2 层移除。
- 所有 `translations/` 内容均会重新生成，而非手动编辑。

### 需要重新生成翻译的英文文件

仅翻译 Markdown。 `translations/` 未修改。

- `11-MCPServerHandsOnLabs/README.md`
- `11-MCPServerHandsOnLabs/01-Architecture/README.md`
- `11-MCPServerHandsOnLabs/05-MCP-Server/README.md`
- `11-MCPServerHandsOnLabs/08-Testing/README.md`
- `11-MCPServerHandsOnLabs/11-Monitoring/README.md`
- `11-MCPServerHandsOnLabs/solution/VALIDATION.md`
- `changelog.md`

非 Markdown 更改 (`server.py`, `tests/stdio_server.py`, `tests/test_stdio.py`,
`package.json`) 以及本工作报告无需重新生成。

## 第 2 层结果 (移除 PR)

日期：2026-12-04。分支 `leestott-mcp-invalid-sample-removals`.
基线： `leestott-migrate-samples-mcp-2026-07-28` 位于
`1b97fd49ed6dfffbc6413ac81d1bd95d509f9261`.

该 [移除记录](#removal-ledger) 记录每项实际删除及其
替换内容。没有升级 SDK、添加新的课程示例或手动编辑翻译。

### 移除项的验证证据

本地运行时：隔离的 CPython 3.13.17；MCP 2.3.0、pytest 9.2.0、
PyJWT 2.15.1、python-dotenv 1.2.2、OpenAI **3.60.0**, 和 httpx2 **2.16.2**.
该提供程序版本是诊断用替代版本，并非仓库中的
OpenAI 3.61.0 固定版本；请参见下文的限制。未降低任何清单中的版本。
Node 26.14.0 直接运行缓存的 Inspector 2.17.0 启动器，
`MCP_CATALOG_PATH` 仅使用会话产物目录，而不使用用户主目录。
除非另有说明，以下所有命令均从仓库根目录运行。

| 检查项 | 命令或证据 | 结果 |
| --- | --- | --- |
| 针对性后续测试/auth 回归测试 | `python -m pytest -q -W error::DeprecationWarning -W error::mcp.MCPDeprecationWarning 03-GettingStarted/tests/python/test_mrtr.py 03-GettingStarted/tests/python/test_auth.py --tb=short` | 11 项通过，用时 4.20 秒；无警告 |
| 保留的 Module 03 Python 套件 | 使用相同的警告标志，并带有 `03-GettingStarted/tests/python 03-GettingStarted/samples/python --tb=short` | 47 项通过，用时 39.72 秒；真实 SDK stdio/HTTP，直接提供程序边界已模拟，无警告 |
| 收集、依赖项、语法 | `python -m pytest -q --collect-only 03-GettingStarted/tests/python 03-GettingStarted/samples/python`; `python -m pip check`; `python -m compileall -q 03-GettingStarted` | 收集了 47 项；没有损坏的依赖项；退出代码为 0 |
| 套件选择和注册表 | `python -m unittest discover -s .github/scripts -p "test_*.py" -v`; `python .github/scripts/samples_ci.py --full --report <session-artifact>` | 51 项通过；选中 30 个可执行套件根目录；没有已退役的示例根目录 |
| 现有的当前 MRTR 替代实现 | `python -W error 05-AdvancedTopics/samples/advanced_client.py` | 退出代码为 0； `Protocol: 2026-07-28 complete`，七个工具、资源/提示结果， `beginner brief about weather`，三个观察结果 |
| Inspector，仅用于测试的 fixture | `node $Inspector --cli --protocol-era modern --transport stdio --method tools/list $Python 03-GettingStarted/tests/python/mrtr_fixture.py`；使用以下内容重复运行： `--method tools/call --tool-name list_records` | 列出 `record` 和 `list_records`；返回空列表， `isError: false`；退出代码为 0 |
| Inspector，保留的 MRTR 服务器 | 相同的 `tools/list` 命令，使用 `05-AdvancedTopics/samples/advanced_server.py` | 七个当前工具；退出代码为 0。交互式 elicitation 由 SDK 客户端/测试执行，而非通过此 CLI 调用 |
| 所有英文本地链接和锚点 | 只读 `md_link_audit.py --english` 来自第 1 层会话，并在此会话中生成 JSON 报告 | 177 个英文 Markdown 文件，1,696 个本地链接，0 个缺失目标，0 个错误片段；未抓取 1,061 个外部链接 |
| 整个仓库的本地目标 | 协调员的行内/PowerShell 参考审计，在暂存删除内容后运行 | 8,372 个 Markdown 文件，36,370 个本地目标候选项，英文缺失 0 个；生成的翻译缺失 2,468 个 |
| 受保护文件和删除项 | `git diff --cached --exit-code` 涉及翻译、已翻译图像、“更改内容”课程以及两个 Module 05 替代课程；对所有已删除路径执行文件系统存在性检查 | 受保护内容未更改；已删除目标均不存在 |

保留的覆盖范围：中期 `input_required` 和已完成的结果、发现、
缓存提示、不支持的版本错误、缺少 elicitation 能力、
被篡改的/过期状态、已更改参数、错误工具复用、经过身份验证的
主体绑定、已接受的/已拒绝的/已取消的输入以及完全相同的重放。
原始授权重试现在使用全新的 JSON-RPC ID。现有的负向
线路断言仍覆盖已移除的标头/方法。

### 移除项的剩余限制

- **Markdown lint 未通过.** 默认 `markdownlint-cli2` 针对这 10 个已
  更改的 Markdown 文件运行，发现 757 项；第 1 层基线为 747 项。只有 MD013
  80 列行长度规则 (出现在新增行中，主要涉及) 必需的清单
  证据表格；没有新增非长度规则错误。/仓库要求行长合理，但没有硬性限制。
  未在此移除层中重写现有格式。
  精确的本地依赖项集合：未验证
- **已配置的软件包代理.** 提供的 OpenAI 版本最高只有 3.60.0，因此安装未更改的
  依赖项会失败。直接访问 PyPI 时与
  `openai==3.61.0` 的 TLS 握手失败。47 项测试运行使用诊断版本 OpenAI 3.60.0；
  `files.pythonhosted.org`这并不能证明提供程序的固定版本准确无误。未使用不安全的 TLS 覆盖，
  也未更改共享计算机设置或仓库中的版本固定。
  生成的翻译需要重新生成
- **2,468 个缺失的本地.** 目标包括基线中的 2,413 个，以及
  55 个新增的过时链接 <strong>仍然链接到</strong>:
  `translations/<language>/03-GettingStarted/02-client/README.md` 。英文客户端源现在指向可运行的解决方案。请重新生成
  所有 55 个对应版本，而不是手动编辑或保留无效的代码垫片。 `../../../../03-GettingStarted/02-client/client_example_rust.rs`.
  链接范围
  整个仓库的正则表达式审计不会抓取 54,491 个
- **外部链接候选项，也不会验证 981 个带片段的候选项。.** 单独的英文审计会验证本地 Markdown 片段，但不会验证所有
  翻译锚点或完整的渲染站点。由于较早的审计会提前过滤行内代码误报，
  候选项数量有所不同。
  这表示英文本地引用中没有损坏项，并不表示整个仓库均不存在损坏项。
  未更改示例的运行时
  Rust、Java 和 C
- **未在本地执行；.** 未安装相应的 SDK，且其源代码未更改。# 实时提供程序调用和云授权仍然
  未验证
  （缺少凭据）。新 fixture 仅供测试，并非可部署的新课程。 <strong>未验证</strong> 在没有
  凭据的情况下。新 fixture 仅供测试，并非可部署的新课程。
- **并未刻意声称 grep 结果为零.** 已移除功能相关词语
  仍出现在负面测试、历史记录、弃用说明中，
  受保护的 What's Changed 课程、不可变翻译和 Apps
  工具名称中。课程 14 中仍在使用的 Sampling 实现已删除；没有
  通过隐去名称来人为制造零计数。

### 用于第 2 层重新生成的英文源文件

请为下方列出的生成语言重新生成这些已更改的英文源文件；不要
手动编辑翻译文件：

- `README.md`
- `study_guide.md`
- `changelog.md`
- `03-GettingStarted/README.md`
- `03-GettingStarted/02-client/README.md`
- `03-GettingStarted/10-advanced/README.md`
- `03-GettingStarted/14-sampling/README.md`
- `03-GettingStarted/15-mcp-apps/README.md`
- `03-GettingStarted/tests/python/README.md`

通过翻译工作流协调或移除这些已删除源文件对应的过期生成文件：
请通过翻译工作流处理：

- `03-GettingStarted/14-sampling/code/python/README.md`
- `03-GettingStarted/14-sampling/solution/README.md`
- `03-GettingStarted/14-sampling/solution/python/README.md`

这份工作报告以及非 Markdown 夹具/配置/测试文件不
需要重新生成翻译。现有生成链接可以继续保持过期状态，
直到该工作流运行；本 PR 不会将它们伪装成已修复。

### 翻译清理请求：受阻

后续请求删除过期翻译。对受跟踪路径的检查
发现 **165 个确实已无对应源文件的翻译文件**: 上方已删除的三个英文
README 路径在全部 55 种生成语言中都有对应文件。
55 个已翻译的课程 14 根目录 README 现在都有英文源文件， (即
替代说明)；此外，55 个包含过期 Rust 链接的客户端课程也一样。这 110 个文件需要重新生成，而不是整文件删除。
这些文件需要重新生成，而不是整文件删除。

此分支中没有文档所述的 Co-op Translator 工作流：
`.github/workflows/` 其中仅包含 `samples-ci.yml`。仓库当前的
工作流列表中也没有翻译/清理工作流。因此，
无法运行自动清理。没有手动编辑生成文件，也没有
采用删除脚本作为变通方法。仓库维护者需要恢复
获批的翻译流程，以协调这 165 个无对应源文件的文件并
重新生成受影响的源文件；本 PR 不声称这些工作已经完成。

## 第 3 层结果 (功能 PR)

日期：2026-12-04。新示例使用仓库现有的目标版本固定值，
而不是降级到首次支持版本下限。未编辑任何生成的翻译。

### 无状态核心示例

新增 [03.17](../03-GettingStarted/17-stateless-core/README.md) Python、
TypeScript 和 C# 服务器及 SDK 客户端。两个独立的 HTTP 监听器
共用有界的进程内存储；第三个监听器按轮询方式转发请求。
这证明了跨监听器句柄，而非独立进程间的持久化存储。
所有监听器都仅绑定到 loopback。公开的教学凭据并非真实
身份验证，并且 `clientInfo` 绝不提供所有者。

| 实现 | 新增固定版本 | 构建/运行证据 | Inspector 2.17.0，现代 STDIO |
| --- | --- | --- | --- |
| Python | mcp 2.3.0；uvicorn 0.54.0；httpx2 2.17.0 | 在 Python 3.13.17 上通过了五项测试，使用 `-W error`；本地 httpx2 为 2.16.2，因此精确固定版本的 HTTP 验证为 <strong>未验证</strong> | `tools/list` 并且 `tools/call create_basket` 在同一诊断环境中通过 |
| TypeScript | 模块化客户端/服务器/core 2.4.0；node adapter 2.1.2；zod 4.6.7；TypeScript 6.0.3 | `npm run build`；在 Node 26.14.0 上通过了五项测试 | `tools/list` 并且 `tools/call create_basket` 通过 |
| C# | ModelContextProtocol / AspNetCore 2.4.0；net10.0 | SDK 10.0.404 构建：零警告/错误；通过五项测试 | `tools/list` 并且 `tools/call create_basket` 通过 |

各语言 README 中列出了命令。通用标准库测试驱动程序
会执行实际的 SDK 实现，并记录实际 SDK 客户端 HTTP
流量。它会验证发现、每个请求中的元数据、匹配的路由
标头、 `complete`、私有/零 TTL 工具列表提示、稳定的工具排序、
不支持的版本 (`-32022`)、缺失的元数据 (`-32602`)、命名标头
不匹配 (`-32020`)、跨副本续传、拒绝所有者不匹配的请求、拒绝不允许的
文档键、幂等添加，以及本地 HTTP 边界拒绝。
全新 STDIO 进程会独立测试打开版本拒绝。

审查发现 TypeScript 网关存在一个被测试记录器的
标头规范化所掩盖的错误。直接发送分块请求复现了修复前的 HTTP 500。
网关现在会移除传入的 `Transfer-Encoding` 标头
以及 `Content-Length` ，然后转发缓冲后的请求体。 `fetch`.
共享的跨副本测试会直接通过全部三个网关发送真实的分块创建和续传
请求，不经过记录器。

针对已配置代理的 Python 精确固定版本依赖恢复失败，因为代理最高只提供
httpx2 2.16.2。通过 PyPI 安全重试找到了 2.17.0，但与 files.pythonhosted.org 的 TLS
握手失败。没有降低固定版本，也没有禁用 TLS 验证。之后精确固定版本的 CI
已通过，如下所述。Inspector 的 C# 关闭日志
包含取消其自动订阅的记录；命令以零状态码退出。
这不是弃用警告，也不是经过测试的订阅课程。

### 多轮往返示例

新增 [03.18](../03-GettingStarted/18-multi-round-trip/README.md) 使用同样的三个
语言，并采用相同的 SDK/运行时固定版本。只读 `preview_note` 工具
会请求一个非敏感的样式选择。Python/和 TypeScript 会明确进行重试；
C# 使用 SDK 的输入处理程序。所有客户端都会等待用户决定。

| 实现 | 状态保护与能力处理 | 构建/运行证据 | Inspector 2.17.0 |
| --- | --- | --- | --- |
| Python | SDK `RequestStateSecurity`、随机密钥、调用方/请求绑定、十分钟 TTL；明确的表单能力门控 | 通过了五项测试，使用 `-W error`；本地 httpx2 2.16.2 表示精确的 2.17.0 验证为 <strong>未验证</strong> | 现代 STDIO 发现和 `tools/list` 通过 |
| TypeScript | SDK 签名编解码器、随机密钥、调用方/方法绑定、经过检查的工具/主题、TTL；SDK 会对每个新的输入请求进行门控 | 构建通过；通过五项测试 | 现代 STDIO 发现和 `tools/list` 通过 |
| C# | 临时的限时数据保护、调用方/方法/工具/主题绑定；明确的能力例外 | 构建：零警告/错误；通过五项测试 | 现代 STDIO 发现和 `tools/list` 通过 |

覆盖范围包括原始 `input_required` 和 `complete` 结果、缺失的/仅 URL
表单能力、重新提示时的能力检查、接受/拒绝/取消、无效的
样式、缺少答案、已修改状态、过期、不同调用方/主题，以及
对只读预览进行安全重放。实际 SDK 客户端通过
STDIO 和 HTTP 进行测试，包括拒绝/取消/无法识别的输入。记录的 HTTP
流量证明了重试 ID 是全新的、状态回显准确、参数保持不变，
`inputResponses`、表单能力、元数据和路由标头。
Inspector 运行仅证明发现功能， <strong>并不证明</strong> 交互流程能够完成。

Python 和 C# 会在每次工具调用时拒绝缺失表单能力的情况。TypeScript
会对新的输入请求进行门控；已有答案后返回的完整结果不
需要再次检查输入能力。没有任何语言将状态完整性视为
单次使用限制。TypeScript 令牌经过签名，但未加密。所有密钥
都仅在进程内；没有声称测试过生产身份、持久化 nonce 存储、分布式
密钥服务或外部提供方。

### 剩余差距和验证边界

- 已实现 P1 和主要语言间的一致性。Python 精确
  依赖项执行仍受本地环境阻碍，而非 SDK 缺陷；
  之后，两个新增 Python 示例的精确固定版本 Linux CI 均已通过。
  第 2 层的 Linux CI 另行安装了 mcp 2.3.0，并通过了 47 项共享测试，
  ([运行编号 47383895934](https://github.com/microsoft/mcp-for-beginners/actions/runs/47383895934));
  但这并不能证明这些新示例或 httpx2 2.17.0 的情况。
- P2 订阅、Tasks、OpenTelemetry 传播、高级 JSON Schema
  练习、缓存命中隔离，以及额外的 Apps/认证语言一致性
  暂缓处理。现有 TypeScript Apps/CIMD 示例不会重复实现。
  Java 2.2 的现代客户端扩展限制仍是单独
  确认过的发行说明差距；没有推断出新的 SDK 不支持情况。
- 这两个系列都已注册到现有示例 CI 机制中。共享
  驱动程序的更改会选择全部六个示例；课程专属测试会选择
  对应的三个语言变体。选择器测试套件通过了 53 项测试。
- 所有八份新增 README 均通过 markdownlint-cli2 0.24.2 检查，MD013 已禁用，
  因为此仓库没有强制行宽限制。依赖项的
  `node_modules` 文档不在检查范围内。
- 英文本地目标和标题片段的检查与外部 URL 及生成翻译分开进行。
  暂存源文件审计检查了
  185 个英文文件和 1,748 个本地链接：没有缺失目标，也没有无效
  片段；未抓取 1,087 个外部链接。外部 HTTP 可用性和
  生成翻译修复状态均为 <strong>未验证</strong> 此处；第 2 层的清理
  阻碍仍然存在。没有声称全仓库的损坏链接已全部清零。
- 对受跟踪文件的重复模式审计仍能找到历史说明、
  负面测试、现有兼容性内容和生成翻译。
  新服务器不会实现已移除的操作；共享驱动程序中的
  缺失断言是有意设置的。没有抹去历史清单来
  人为制造字面上的零匹配结果。

### 安全后续处理

未结问题分类审查没有发现报告安全缺陷的普通未结问题。
Dependabot 警报 1599/和 1601 指出了 `python-dotenv==1.2.1` Python
model-client 和 scoped-auth 解决方案中的问题。另一个独立提交将两者固定到 1.2.2，
这是针对以下问题的首个已修复版本：
[GHSA-mf9w-mj56-hr94 / CVE-2026-28684](https://github.com/advisories/GHSA-mf9w-mj56-hr94).
六项针对 model-client 和/auth 的专项测试均通过，且警告视为错误。
这些示例会加载 dotenv 文件；未发现使用公告中受影响的重写 API，
因此未声称示例可被利用。

GitHub 实时检查显示 1599/和 1601 仍处于未解决状态，直到此修复进入默认
分支并重新扫描。警报 1602/和 1603 在课程 14 的
移除合并到 main 后现已修复；1310 也已修复。没有手动关闭任何警报。

最终 npm restore 还发现了两个传递依赖项 `cross-spawn` 安全公告，涉及
两个新的 TypeScript 锁定文件：严重级别
[GHSA-ghv9-86vm-4v8m](https://github.com/advisories/GHSA-ghv9-86vm-4v8m)
以及高危级别 [GHSA-m6qr-m48x-3xhh](https://github.com/advisories/GHSA-m6qr-m48x-3xhh).
两者均影响解析出的 7.0.6，并已在 7.1.0 中修复。示例客户端
启动的是固定的可执行文件，而非接受任意命令；此依赖项问题
并不意味着已证明示例可被利用。

已配置的 npm 镜像没有 7.1.0，直接连接 npm registry 的 TLS 也失败。
按照现有 lesson-3.05 约定，两个新增清单现在都通过 override 指向
`cross-spawn` 不可变提交中的上游 7.1.0 发行存档
`515dc55a97592a3d96745b8ed47d084baff00f1f`。已通过 GitHub 检查带注释的发行标签，
但该标签未通过 GPG 验证。npm 生成了锁定条目和
SHA-512 完整性值，且 `npm ci` 验证了该存档。 `npm ls cross-spawn`
每个示例中的 reports 都只显示 7.1.0。两个构建和全部十项 TypeScript 测试
均再次通过。MCP SDK 固定版本未更改。

随后一次 `npm audit --json` 请求在已配置的审计
代理处收到 HTTP 429 失败。达到速率限制后，没有尝试第二个示例的重复审计。
因此，新执行的完整 npm audit 状态为 <strong>未验证</strong>, 这并不构成零漏洞
声明；已通过 GitHub 独立验证了这两项具体公告涉及的版本范围和上游修复版本。
已独立验证。

### 功能 PR 创建后的 CI 证据

[运行编号 47389520063](https://github.com/microsoft/mcp-for-beginners/actions/runs/47389520063)
在单独的 cross-spawn 后续更改之前，已在修订版本 `271314b463f09e460101b68ab10130c1373491f5`,
上成功完成。六个新增示例作业均已通过。
Python 无状态作业 `145239511138` 安装了依赖， `httpx2==2.17.0` 并通过了
五项测试，用时 5.978 秒；MRTR 作业 `145239511018` 安装了相同的精确固定版本，并
在 9.536 秒内通过了五项测试。这解决了这些
未更改 Python 源文件的精确固定版本执行问题，同时没有掩盖本地镜像的限制。
共享 Python 作业 `145239515462` 安装了 dotenv 1.2.2，并通过了 47 项测试。
之后仅涉及依赖项的 TypeScript 更改已在本地重新构建并测试；
这次较早的 CI 运行并不能作为最终锁定文件的证据。

### 用于第 3 层重新生成的英文源文件

- `README.md`
- `03-GettingStarted/README.md`
- `03-GettingStarted/14-sampling/README.md`
- `03-GettingStarted/17-stateless-core/README.md`
- `03-GettingStarted/17-stateless-core/solution/python/README.md`
- `03-GettingStarted/17-stateless-core/solution/typescript/README.md`
- `03-GettingStarted/17-stateless-core/solution/dotnet/README.md`
- `03-GettingStarted/18-multi-round-trip/README.md`
- `03-GettingStarted/18-multi-round-trip/solution/python/README.md`
- `03-GettingStarted/18-multi-round-trip/solution/typescript/README.md`
- `03-GettingStarted/18-multi-round-trip/solution/dotnet/README.md`
- `study_guide.md`
- `changelog.md`

工作报告和代码/配置/测试文件无需翻译。
移除层已通过 PR 1353 合并；功能 PR 以 main 为目标
无需变基，也不要再次包含那些删除内容。

## PR 拆分与翻译重新生成

1. `chore(samples): migrate to MCP spec 2026-07-28`：此清单、剩余
   迁移、依赖测试/文档和实际验证证据。
2. `chore(content): remove samples invalid under MCP 2026-07-28`：已批准范围内的
   删除项、替换说明、链接和套件注册；列出原因。
3. `feat(samples): add MCP 2026-07-28 samples`：先处理 P1 示例，每个
   新示例单独一个提交，确保各语言可运行且一致，然后仅在有支持并经过验证时处理 P2。

每个 PR 必须包含相关表格、实际版本变更 (包括
如果固定版本已匹配，则写明“无”)、执行证据、未解决的问题，以及
确切需要重新生成翻译的英文文件。
后续 PR 依赖前一层；在
移除层经过审查前，不要合入新内容。不要自动合并任何 PR。

第 1 层实际英文源文件列表位于
[第 1 层成果](#english-files-needing-translation-regeneration)；第 2 层的
列表位于 [第 2 层成果](#english-sources-for-layer-2-regeneration).
第 3 层必须添加自己的 `git diff --name-only` 列表。对应生成的
语言有：ar、bg、bn、cs、da、de、el、en、es、et、fa、fi、fr、he、hi、hr、
hu、id、it、ja、km、kn、ko、lt、ml、mr、ms、my、ne、nl、no、pa、pcm、pl、pt-BR、
pt-PT、ro、ru、sk、sl、sr、sv、sw、ta、te、th、tl、tr、uk、ur、vi、zh-CN、
zh-HK、zh-MO、zh-TW。

也可能需要重新生成早于此快照的英文迁移文件所对应的翻译：
仍有 2,896 条匹配的翻译包含协议术语。这个数字是
清单标记，并不能证明所有这些翻译都不正确。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免责声明**：
本文件由 AI 翻译服务 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻译完成。尽管我们力求准确，但请注意，自动翻译可能包含错误或不准确之处。原始语言版文件应视为权威来源。对于重要信息，建议使用专业人工翻译。我们对因使用本翻译而产生的任何误解或误释不承担责任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->