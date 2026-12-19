# MCP 课程验证审计

> **历史基线，2026 年 12 月 2 日:** 本部分报告保留了
> 原始审计快照和样本结果；它不是当前迁移
> 状态报告，也不是安全审查结论。请参阅
> [修复报告](./REMEDIATION_REPORT.md) 了解后续更改、当前
> 验证覆盖情况和剩余阻碍。该配套报告将
> 另行随 [PR #1281](https://github.com/microsoft/mcp-for-beginners/pull/1281);
> 交付；其相对链接需要先集成该 PR。
>
> **更正，2026 年 12 月 3 日:** 协调审计对
> 每条记录实际状态的检查发现，两份各含 185 条记录的导出结果中
> **有 184 个未解决警报** (其中严重 21 个、高危 45 个、中危 96 个、低危 22 个) 另有一个中危
> 警报已于 10 月 23 日（本次审计之前）修复。独立的
> 分页查询确认了这些状态。显示 184 条的推送横幅是
> 正确的；返回 185 条记录并不意味着有 185 个未解决警报。拟议补丁没有
> 任何被计为已在线关闭的警报。以下保留原始计数，
> 作为历史报告，而非更正后的当前状态总数；请参阅
> [修复报告](./REMEDIATION_REPORT.md) 了解最终核对结果。
> 已忽略的 Dependabot
> 警报、未解决的代码扫描警报和仓库公告均为零；这些计数不能证明扫描器覆盖范围。机密扫描
> 返回 HTTP 404，安全设置返回 HTTP 403
> 和 404，因此这些项目/仍然
> 处于 <strong>未验证</strong>. 未解决 PR 中的补丁并不代表警报已在线关闭。

## 执行摘要

**状态：部分完成；不构成安全审查结论.** 本次审计从
`main` 开始，时间为 `216c2875c2d0a25e51d9d7e7b8b3ad262d34559b` 2026 年 12 月 2 日。
2026. 不包括生成的翻译内容和已翻译图像。
修复说明指的是已准备的拉取请求，而不是已经
合并到 `main`.

当前规范仍为 **2026-07-28**. 若干经过测试的示例
使用该修订版；八个经过测试的 JavaScript/和 TypeScript 服务器仍会协商使用
2025-11-25。这些是旧版兼容性示例，并非当前协议的
实现。

两份分页 GitHub 快照均包含 **185 个未解决的 Dependabot 警报**.
未忽略任何警报，未合并任何拉取请求，也未轮换任何机密。机密扫描无法访问；空的代码扫描警报
响应不能证明 CodeQL 覆盖了该仓库。
（空响应并不能证明 CodeQL 覆盖了该仓库。）

| 严重性 | 在线（审计前） | 在线（审计后） | 本地已移出原始受影响范围 | 审计所用主分支中已不受影响 | 本地仍受影响或尚未升级 |
|---|---:|---:|---:|---:|---:|
| 严重 | 21 | 21 | 4 | 2 | 15 |
| 高危 | 45 | 45 | 36 | 0 | 9 |
| 中危 | 97 | 97 | 89 | 1 | 7 |
| 低危 | 22 | 22 | 20 | 0 | 2 |
| 总计 | 185 | 185 | 149 | 3 | 33 |

这些是 <strong>警报实例数</strong>, 而非唯一漏洞数。本地
范围比较不等同于 GitHub 解决状态、新的全面公告扫描，
也不代表已证明可利用。维护者合并适用更改且 GitHub 重新计算警报之前，
GitHub 计数不会变化。

受限的配套报告包含 185 行警报登记表、原始
和最终版本比较、公告标识符、修复组、各项阻碍以及完整清单。原始的已验证身份警报导出文件和
经删节的机密扫描候选项
特意未提交到 **此
公开仓库**, ，这符合 [SECURITY.md](./SECURITY.md).
配套报告和命令证据均随审计会话留存。

## 基线

已于 **2026-12-02 UTC**. 核查官方来源。软件包版本并非
协议版本，发布公告也不能证明样例可以构建。

| 组件 | 观察到的最新稳定版本 | 来源和说明 |
|---|---|---|
| MCP 规范 | 2026-07-28 | [规范](https://modelcontextprotocol.io/specification), [发布](https://github.com/modelcontextprotocol/modelcontextprotocol/releases/tag/2026-07-28), [变更日志](https://modelcontextprotocol.io/specification/2026-07-28/changelog)。完整的分页发布历史中没有更新的正式版或 RC；2026-07-28-RC 早于最终版。 |
| Python `mcp` | 2.3.0 | [官方发布版本](https://github.com/modelcontextprotocol/python-sdk/releases/tag/v2.3.0)；Python 3.10 或更高版本。 |
| TypeScript 拆分式 SDK | 2.4.0 | [官方发布版本](https://github.com/modelcontextprotocol/typescript-sdk/releases/tag/v2.4.0)；client、server、core 和 server-legacy 是独立软件包。Node 适配器版本为 2.1.2。 |
| TypeScript 单体 SDK `@modelcontextprotocol/sdk` | 1.32.2 | [官方发布版本](https://github.com/modelcontextprotocol/typescript-sdk/releases/tag/1.32.2)。不要安装并不存在的单体 SDK 2.4.0。 |
| C# `ModelContextProtocol` | 2.4.0 | [官方发布版本](https://github.com/modelcontextprotocol/csharp-sdk/releases/tag/v2.4.0)。此处仍未验证运行时执行情况。 |
| Java SDK | 2.2.0 | [官方发布版本](https://github.com/modelcontextprotocol/java-sdk/releases/tag/v2.2.0). |
| Spring AI | 2.1.0 | [官方发布版本](https://github.com/spring-projects/spring-ai/releases/tag/v2.1.0)。Spring AI 和底层 Java SDK 的版本号不同。 |
| Rust `rmcp` | 3.12.1 | [官方发布版本](https://github.com/modelcontextprotocol/rust-sdk/releases/tag/rmcp-v3.12.1). |
| Go | 未发现 | 在审计的英文模块中未找到受跟踪的 Go 依赖清单。 |
| MCP Inspector | 2.17.0 版发布 | [官方发布版本](https://github.com/modelcontextprotocol/inspector/releases/tag/2.17.0)。配置的 npm 镜像报告的版本为 2.16.0；发布同步情况以及 Inspector 2.17.0 的执行情况 <strong>未验证</strong>. |
| 授权 | 2026-07-28 | [官方授权要求](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization). |
| 安全最佳实践 | 2026-07-28 | [官方安全指南](https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices). |

## 警报登记表

受限登记表为每个在线警报各列一行，其中包括来源、
编号、GHSA/CVE、严重性和提供的 CVSS 评分、软件包、生态系统、清单、
模块、受影响范围、修补版本、依赖关系及范围、
Dependabot PR、以 UTC 天数计的存在时长、基线版本、最终版本和处置情况。
缺失字段标记为 <strong>未验证</strong>, 不会进行推断。

导出内容包括所有分页的未解决和已忽略 Dependabot 警报、未解决的
代码扫描警报以及仓库公告。两份快照返回结果如下：

| 来源 | 观察结果 |
|---|---|
| 未解决的 Dependabot 警报 | 185：179 个 npm、2 个 pip、4 个 Rust |
| 已忽略的 Dependabot 警报 | 0 |
| 未解决的代码扫描警报 | 0；扫描器是否启用及语言覆盖范围未验证 |
| 未解决的机密扫描警报 | **未验证：HTTP 404**, 已禁用或无法访问 |
| 仓库安全公告 | 0 |
| 未解决的 Dependabot PR | 0；没有可供审查或合并的 Dependabot PR |

三个在线警报相对于审计所用的 `main` 锁文件已过时。
受限附录记录了确切证据，并建议在考虑
忽略这些警报之前先 `inaccurate` 重新计算。它们不计入这些修复。
其他未解决问题组均指定了责任角色，明确列出阻碍因素，
并提供临时缓解措施；仓库尚未指定任何具体负责人。

### 已准备的拉取请求

| 范围 | 拉取请求 | 新解决的原始警报实例数 | 限制 |
|---|---|---:|---|
| 模块 02 npm | [#1278](https://github.com/microsoft/mcp-for-beginners/pull/1278) | 13 | 全部 12 项身份验证测试均通过；这不代表 npm audit 结果无问题。 |
| 模块 03 npm 和计算器 | [#1279](https://github.com/microsoft/mcp-for-beginners/pull/1279) | 129 | 两个占位测试命令失败；basic-host 无法干净安装；旧版 SDK 迁移尚未完成。 |
| 模块 10 实验锁文件 | [#1277](https://github.com/microsoft/mcp-for-beginners/pull/1277) | 7 | 另外也移除了两个已修补但孤立的锁文件条目；未执行外部 Git/桌面操作。 |

使用原生软件包管理器进行解析。未更改的 npm 工件保留了现有 SHA512 完整性值。
Python 锁文件保留了原始的
公共工件 URL 和哈希；其依赖关系图与原生 `uv`
重新生成的结果一致。未有意引入特定于镜像的注册表 URL。
模块 04 的依赖项没有净变化：尝试更新未能解决
其剩余警报。

## 清单

静态清单中包含 **77 个候选样例/实验根目录** 以及 **46
依赖清单** ，分布于模块 00 至 12。部分根目录是总览
课程或嵌入代码实验；这并不意味着有 77 个可独立运行的
应用程序，也不声称穷尽列出了每个围栏代码片段。

<!-- audit:inventory-summary -->

| 检测到的类型 | 候选根目录 |
|---|---|
| C# | 10 |
| C#、Java、Python、Rust、TypeScript | 1 |
| Java | 8 |
| JavaScript | 2 |
| Markdown/嵌入式片段 | 16 |
| Notebook | 1 |
| Python | 19 |
| Rust | 6 |
| TypeScript | 14 |

<!-- /audit:inventory-summary -->

受限清单提供了所需的逐根目录字段：模块、路径、
语言、声明的运行时、MCP SDK 声明及可用时的解析版本、
提及和观察到的协议版本、传输信号、身份验证
审查状态、测试检测情况、README/运行步骤审查状态，以及按严重性统计的警报数量。
关键词匹配明确不等于正确授权
或传输行为的证明。

### 版本固定和兼容性决策

- 身份验证样例中当前的 TypeScript 模块化软件包解析为 SDK 2.4.0；
  其清单版本范围与该稳定版本系列兼容。
- 经过测试的单体 SDK 1.x 示例仍属旧版。应保留其标签，直到
  导入项、API、清单、客户端和协议检查一并迁移；仅仅
  TypeScript 构建通过并不足够。
- 案例研究中的 Python `<2` 版本上限用于保护 Chainlit/与 Semantic Kernel 的
  兼容性。受约束的全新解析已通过 `pip-audit`。移除
  上限但不测试集成属于 <strong>未验证</strong>.
- Rust `rmcp` 2.1.0 声明落后于稳定版 3.12.1。使用 Spring
  AI 2.0.2 的 Java 示例落后于 2.1.0。在这些约束下验证兼容性并进行修复
  需要目前缺失的工具链；未应用任何未经测试的主版本升级。
- C# 2.4.0 声明与观察到的 SDK 基线一致，但软件包还原、
  构建、测试和协议执行仍 <strong>未验证</strong>.
- Inspector 依赖项包含较旧版本和预发布版的 SDK 组件。
  镜像差异导致无法断言已安装最新的 Inspector。

受限附录包含源码行版本固定索引及相关决策。
正文中的提及不会自动被视为强制执行的依赖上限。

## 规范符合性

以下状态适用于 <strong>所引用的证据</strong>, 而非仓库中的
所有出现位置。文档正确不等同于运行时符合规范。

<!-- audit:conformance -->

| 要求 | 评估 | 文件/行证据 | 说明 |
|---|---|---|---|
| 无状态核心和请求元数据 | 指南正确；旧版代码仍然存在 | `01-CoreConcepts/mcp-2026-07-28.md:73` | 七项现代 Python 发现检查均通过；八个经过测试的 JS/和 TS 目标仍使用旧版握手。 |
| 发现和版本错误 | 指南和经过测试的现代子集均正确 | `01-CoreConcepts/mcp-2026-07-28.md:73` | 七个目标均以 -32022 拒绝了不受支持的版本。 |
| 路由标头和已移除的 GET/可恢复性 | 指南正确；其他 HTTP 样例未验证 | `01-CoreConcepts/mcp-2026-07-28.md:59`; `01-CoreConcepts/mcp-2026-07-28.md:147` | 身份验证 HTTP 测试通过；没有覆盖整个仓库的 HTTP 符合性断言。 |
| MRTR 输入请求和响应 | 已更正错误示例 | `01-CoreConcepts/mcp-2026-07-28.md:106` | 示例现在使用 method/params 和对象架构；已根据 MCP 2.3.0 类型验证 InputRequiredResult。 |
| 必需的 resultType | 已补充缺失说明；经过测试的子集正确 | `01-CoreConcepts/mcp-2026-07-28.md:135` | 观察到的所有现代冒烟测试成功响应均包含完整内容。 |
| 已移除的 ping 和日志记录/setLevel | 已补充缺失说明 | `01-CoreConcepts/mcp-2026-07-28.md:151` | 已记录每个请求的日志级别；未穷尽测试这些方法是否缺失。 |
| 任务和扩展 | 指南正确；已更正学习指南中的标签 | `01-CoreConcepts/mcp-2026-07-28.md:170` | 未完整执行实验性 Tasks 集成。 |
| 缓存字段和确定性列表 | 已更正不完整说明；观察到经过测试的子集符合预期 | `01-CoreConcepts/mcp-2026-07-28.md:144` | 已检查现代可缓存冒烟测试响应；同一进程内重复的工具列表保持顺序不变。 |
| 缺少资源时的错误 -32602 | 指南正确；运行时错误覆盖范围未验证 | `01-CoreConcepts/mcp-2026-07-28.md:225` | 不声称已测试每个服务器的缺少资源分支。 |
| 3.14 采样 | 弃用通知及替代方案正确 | `03-GettingStarted/14-sampling/README.md:4` | 基于 Provider 的替代调用在没有凭据时未经验证。 |
| 5.4 根目录 | 弃用通知及替代方案正确 | `05-AdvancedTopics/mcp-root-contexts/README.md:4` | 明确说明 Roots 不是访问控制机制。 |
| 5.6 采样 | 弃用通知及替代方案正确 | `05-AdvancedTopics/mcp-sampling/README.md:4` | 调优/未对 provider 示例进行穷尽执行。 |
| 显式跨调用句柄 | 指南中正确；已补充授权说明 | `01-CoreConcepts/mcp-2026-07-28.md:93` | 已记录调用方绑定、逐操作授权、过期和撤销。 |
| 主机/客户端/服务器/模型术语 | 抽样核心定义正确；全局审查未经验证 | `01-CoreConcepts/README.md:91`; `01-CoreConcepts/README.md:109` | 主机创建客户端组件；模型意图本身并不构成 MCP 传输实现。 |

<!-- /audit:conformance -->

七个 Python 目标于 2026-07-28 接受了发现请求，并拒绝了不受支持的
版本，并通过 `-32022`；八个 JavaScript/TypeScript 目标协商了旧版
等效方案。重复 `tools/list` 请求在每个已测试进程内的顺序稳定。
这不能证明跨实例排序，也不能证明所有
一致性套件场景均符合要求。

## 抽样结果

**PASS** 下文表示指定检查已通过，并不表示每个请求的
端到端场景都已通过。 **FIXED** 表示已复现并修正
缺陷。 **FAIL** 表示已执行的检查失败。 **BLOCKED** 表示所需
覆盖不完整。以下是完整的逐根目录矩阵。

<!-- audit:sample-results -->

| 根目录 | 已执行的检查 | 状态 | 限定说明 |
|---|---|---|---|
| `02-Security/samples/cimd-dcr-auth` | npm 包 PASS | BLOCKED | 构建/安装检查已通过；完整示例/集成覆盖仍不完整 |
| `03-GettingStarted/01-first-server/solution/dotnet` | 运行时未经验证；仅有静态清单 | BLOCKED | 所需的干净 README-only 设置、运行时/工具调用或集成未得到充分测试 |
| `03-GettingStarted/01-first-server/solution/java` | 运行时未经验证；仅有静态清单 | BLOCKED | 所需的干净 README-only 设置、运行时/工具调用或集成未得到充分测试 |
| `03-GettingStarted/01-first-server/solution/python` | stdio PASS (2026-07-28) | BLOCKED | Stdio 冒烟测试已通过；并非完整 README/云端/HTTP 验证 |
| `03-GettingStarted/01-first-server/solution/rust` | 运行时未经验证；仅有静态清单 | BLOCKED | 所需的干净 README-only 设置、运行时/工具调用或集成未得到充分测试 |
| `03-GettingStarted/01-first-server/solution/typescript` | npm 包 PASS；stdio PASS (2025-11-25) | BLOCKED | Stdio 冒烟测试已通过；并非完整 README/云端/HTTP 验证 |
| `03-GettingStarted/02-client` | 运行时未经验证；仅有静态清单 | BLOCKED | 所需的干净 README-only 设置、运行时/工具调用或集成未得到充分测试 |
| `03-GettingStarted/02-client/solution/dotnet` | 运行时未经验证；仅有静态清单 | BLOCKED | 所需的干净 README-only 设置、运行时/工具调用或集成未得到充分测试 |
| `03-GettingStarted/02-client/solution/java` | 运行时未经验证；仅有静态清单 | BLOCKED | 所需的干净 README-only 设置、运行时/工具调用或集成未得到充分测试 |
| `03-GettingStarted/02-client/solution/python` | 运行时未经验证；仅有静态清单 | BLOCKED | 所需的干净 README-only 设置、运行时/工具调用或集成未得到充分测试 |
| `03-GettingStarted/02-client/solution/rust` | 运行时未经验证；仅有静态清单 | BLOCKED | 所需的干净 README-only 设置、运行时/工具调用或集成未得到充分测试 |
| `03-GettingStarted/02-client/solution/server` | 运行时未经验证；仅有静态清单 | BLOCKED | 所需的干净 README-only 设置、运行时/工具调用或集成未得到充分测试 |
| `03-GettingStarted/02-client/solution/typescript` | npm 包 PASS；stdio PASS (2025-11-25) | BLOCKED | Stdio 冒烟测试已通过；并非完整 README/云端/HTTP 验证 |
| `03-GettingStarted/03-llm-client/solution/dotnet` | 运行时未经验证；仅有静态清单 | BLOCKED | 所需的干净 README-only 设置、运行时/工具调用或集成未得到充分测试 |
| `03-GettingStarted/03-llm-client/solution/java` | 运行时未经验证；仅有静态清单 | BLOCKED | 所需的干净 README-only 设置、运行时/工具调用或集成未得到充分测试 |
| `03-GettingStarted/03-llm-client/solution/python` | 运行时未经验证；仅有静态清单 | BLOCKED | 所需的干净 README-only 设置、运行时/工具调用或集成未得到充分测试 |
| `03-GettingStarted/03-llm-client/solution/rust` | 运行时未经验证；仅有静态清单 | BLOCKED | 所需的干净 README-only 设置、运行时/工具调用或集成未得到充分测试 |
| `03-GettingStarted/03-llm-client/solution/typescript` | npm 包 PASS；stdio PASS (2025-11-25) | BLOCKED | Stdio 冒烟测试已通过；并非完整 README/云端/HTTP 验证 |
| `03-GettingStarted/05-stdio-server/solution/dotnet` | 运行时未经验证；仅有静态清单 | BLOCKED | 所需的干净 README-only 设置、运行时/工具调用或集成未得到充分测试 |
| `03-GettingStarted/05-stdio-server/solution/python` | stdio PASS (2026-07-28) | BLOCKED | Stdio 冒烟测试已通过；并非完整 README/云端/HTTP 验证 |
| `03-GettingStarted/05-stdio-server/solution/typescript` | npm 包 PASS；stdio PASS (2025-11-25) | BLOCKED | Stdio 冒烟测试已通过；并非完整 README/云端/HTTP 验证 |
| `03-GettingStarted/06-http-streaming/solution/dotnet` | 运行时未经验证；仅有静态清单 | BLOCKED | 所需的干净 README-only 设置、运行时/工具调用或集成未得到充分测试 |
| `03-GettingStarted/06-http-streaming/solution/java/calculator-client` | 运行时未经验证；仅有静态清单 | BLOCKED | 所需的干净 README-only 设置、运行时/工具调用或集成未得到充分测试 |
| `03-GettingStarted/06-http-streaming/solution/java/calculator-server` | 运行时未经验证；仅有静态清单 | BLOCKED | 所需的干净 README-only 设置、运行时/工具调用或集成未得到充分测试 |
| `03-GettingStarted/06-http-streaming/solution/python` | 运行时未经验证；仅有静态清单 | BLOCKED | 所需的干净 README-only 设置、运行时/工具调用或集成未得到充分测试 |
| `03-GettingStarted/06-http-streaming/solution/rust/calculator-httpclient` | 运行时未经验证；仅有静态清单 | BLOCKED | 所需的干净 README-only 设置、运行时/工具调用或集成未得到充分测试 |
| `03-GettingStarted/06-http-streaming/solution/rust/calculator-httpserver` | 运行时未经验证；仅有静态清单 | BLOCKED | 所需的干净 README-only 设置、运行时/工具调用或集成未得到充分测试 |
| `03-GettingStarted/10-advanced/code/python` | stdio PASS (2026-07-28) | BLOCKED | Stdio 冒烟测试已通过；并非完整 README/云端/HTTP 验证 |
| `03-GettingStarted/10-advanced/code/typescript` | npm 包 FAIL | FAIL | 构建已通过；声明的测试是一个失败的占位项 |
| `03-GettingStarted/11-simple-auth/code/basic/python` | 运行时未经验证；仅有静态清单 | BLOCKED | 所需的干净 README-only 设置、运行时/工具调用或集成未得到充分测试 |
| `03-GettingStarted/11-simple-auth/code/basic/typescript` | npm 包 PASS | BLOCKED | 构建/安装检查已通过；完整示例/集成覆盖仍不完整 |
| `03-GettingStarted/11-simple-auth/code/jwt-lab/python` | 运行时未经验证；仅有静态清单 | BLOCKED | 所需的干净 README-only 设置、运行时/工具调用或集成未得到充分测试 |
| `03-GettingStarted/11-simple-auth/code/jwt-lab/typescript` | npm 包 PASS | BLOCKED | 构建/安装检查已通过；完整示例/集成覆盖仍不完整 |
| `03-GettingStarted/11-simple-auth/solution/python` | 运行时未经验证；仅有静态清单 | BLOCKED | 所需的干净 README-only 设置、运行时/工具调用或集成未得到充分测试 |
| `03-GettingStarted/11-simple-auth/solution/typescript` | npm 包 PASS | BLOCKED | 构建/安装检查已通过；完整示例/集成覆盖仍不完整 |
| `03-GettingStarted/14-sampling/code/python` | 运行时未经验证；仅有静态清单 | BLOCKED | 所需的干净 README-only 设置、运行时/工具调用或集成未得到充分测试 |
| `03-GettingStarted/14-sampling/solution/python` | 运行时未经验证；仅有静态清单 | BLOCKED | 所需的干净 README-only 设置、运行时/工具调用或集成未得到充分测试 |
| `03-GettingStarted/15-mcp-apps/assignment/typescript` | 运行时未经验证；仅有静态清单 | BLOCKED | 所需的干净 README-only 设置、运行时/工具调用或集成未得到充分测试 |
| `03-GettingStarted/15-mcp-apps/code/typescript/my-app` | npm 包 FAIL | FAIL | 构建已通过；声明的测试是一个失败的占位项 |
| `03-GettingStarted/15-mcp-apps/ext-apps/examples/basic-host` | npm 包 FAIL | BLOCKED | 由于无法获取所需的镜像制品，干净安装受阻 |
| `03-GettingStarted/samples/csharp/src` | 运行时未经验证；仅有静态清单 | BLOCKED | 所需的干净 README-only 设置、运行时/工具调用或集成未得到充分测试 |
| `03-GettingStarted/samples/java/calculator` | 运行时未经验证；仅有静态清单 | BLOCKED | 所需的干净 README-only 设置、运行时/工具调用或集成未得到充分测试 |
| `03-GettingStarted/samples/javascript` | npm 包 PASS；stdio PASS (2025-11-25) | FIXED | 已修正复现的 stdout 协议故障；算术和除零回归测试通过 |
| `03-GettingStarted/samples/python` | stdio PASS (2026-07-28)；2 项 pytest 测试及直接协议/函数检查 PASS | PASS | Calculator stdio 检查已通过；不构成通用一致性认证 |
| `03-GettingStarted/samples/rust` | 运行时未经验证；仅有静态清单 | BLOCKED | 所需的干净 README-only 设置、运行时/工具调用或集成未得到充分测试 |
| `03-GettingStarted/samples/typescript` | npm 包 PASS；stdio PASS (2025-11-25) | FIXED | 已修正复现的 stdout 协议故障；算术和除零回归测试通过 |
| `04-PracticalImplementation/samples/csharp/src/AppHost` | 运行时未经验证；仅有静态清单 | BLOCKED | 所需的干净 README-only 设置、运行时/工具调用或集成未得到充分测试 |
| `04-PracticalImplementation/samples/csharp/src/Calculator` | 运行时未经验证；仅有静态清单 | BLOCKED | 所需的干净 README-only 设置、运行时/工具调用或集成未得到充分测试 |
| `04-PracticalImplementation/samples/csharp/src/ServiceDefaults` | 运行时未经验证；仅有静态清单 | BLOCKED | 所需的干净 README-only 设置、运行时/工具调用或集成未得到充分测试 |
| `04-PracticalImplementation/samples/java/containerapp` | 运行时未经验证；仅有静态清单 | BLOCKED | 所需的干净 README-only 设置、运行时/工具调用或集成未得到充分测试 |
| `04-PracticalImplementation/samples/javascript` | npm 包 PASS；stdio PASS (2025-11-25) | BLOCKED | Stdio 冒烟测试已通过；并非完整 README/云端/HTTP 验证 |
| `04-PracticalImplementation/samples/python` | stdio PASS (2026-07-28) | BLOCKED | Stdio 冒烟测试已通过；并非完整 README/云端/HTTP 验证 |
| `04-PracticalImplementation/samples/typescript` | npm 包 PASS；stdio PASS (2025-11-25) | BLOCKED | Stdio 冒烟测试已通过；并非完整 README/云端/HTTP 验证 |
| `05-AdvancedTopics` | 运行时未经验证；仅有静态清单 | BLOCKED | 所需的干净 README-only 设置、运行时/工具调用或集成未得到充分测试 |
| `05-AdvancedTopics/mcp-foundry-agent-integration` | 运行时未经验证；仅有静态清单 | BLOCKED | 所需的干净 README-only 设置、运行时/工具调用或集成未得到充分测试 |
| `05-AdvancedTopics/mcp-oauth2-demo` | 运行时未经验证；仅有静态清单 | BLOCKED | 所需的干净 README-only 设置、运行时/工具调用或集成未得到充分测试 |
| `05-AdvancedTopics/web-search-mcp` | 运行时未经验证；仅有静态清单 | BLOCKED | 所需的干净 README-only 设置、运行时/工具调用或集成未得到充分测试 |
| `08-BestPractices/reliability-sidecars/python` | 6 项 unittest 用例 PASS | PASS | 已测试文档中描述的本地可靠性练习；未声称集成托管服务 |
| `09-CaseStudy/docs-mcp/solution/python` | 运行时未经验证；仅有静态清单 | BLOCKED | 所需的干净 README-only 设置、运行时/工具调用或集成未得到充分测试 |
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab2/code` | 运行时未经验证；仅有静态清单 | BLOCKED | 所需的干净 README-only 设置、运行时/工具调用或集成未得到充分测试 |
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab3/code/weather_mcp` | stdio PASS (2026-07-28) | BLOCKED | Stdio 冒烟测试已通过；并非完整 README/云端/HTTP 验证 |
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab3/code/weather_mcp/inspector` | npm 包 PASS | BLOCKED | 构建/安装检查已通过；完整示例/集成覆盖仍不完整 |
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab4/code/github_mcp_server` | stdio BLOCKED (2026-07-28) | BLOCKED | 发现/模拟天气测试已通过；有意未调用外部 Git 和 VS Code 工具 |
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab4/code/github_mcp_server/inspector` | npm 包 PASS | BLOCKED | 构建/安装检查已通过；完整示例/集成覆盖仍不完整 |
| `11-MCPServerHandsOnLabs/00-Introduction` | 运行时未经验证；仅有静态清单 | BLOCKED | 所需的干净 README-only 设置、运行时/工具调用或集成未得到充分测试 |
| `11-MCPServerHandsOnLabs/01-Architecture` | 运行时未经验证；仅有静态清单 | BLOCKED | 所需的干净 README-only 设置、运行时/工具调用或集成未得到充分测试 |
| `11-MCPServerHandsOnLabs/02-Security` | 运行时未经验证；仅有静态清单 | BLOCKED | 所需的干净 README-only 设置、运行时/工具调用或集成未得到充分测试 |
| `11-MCPServerHandsOnLabs/03-Setup` | 运行时未经验证；仅有静态清单 | BLOCKED | 所需的干净 README-only 设置、运行时/工具调用或集成未得到充分测试 |
| `11-MCPServerHandsOnLabs/04-Database` | 运行时未经验证；仅有静态清单 | BLOCKED | 所需的干净 README-only 设置、运行时/工具调用或集成未得到充分测试 |
| `11-MCPServerHandsOnLabs/05-MCP-Server` | 运行时未经验证；仅有静态清单 | BLOCKED | 所需的干净 README-only 设置、运行时/工具调用或集成未得到充分测试 |
| `11-MCPServerHandsOnLabs/06-Tools` | 运行时未验证；仅进行静态清点 | 受阻 | 所需的纯 README 全新环境设置、运行时/工具调用或集成未经过完整测试 |
| `11-MCPServerHandsOnLabs/07-Semantic-Search` | 运行时未验证；仅进行静态清点 | 受阻 | 所需的纯 README 全新环境设置、运行时/工具调用或集成未经过完整测试 |
| `11-MCPServerHandsOnLabs/08-Testing` | 运行时未验证；仅进行静态清点 | 受阻 | 所需的纯 README 全新环境设置、运行时/工具调用或集成未经过完整测试 |
| `11-MCPServerHandsOnLabs/09-VS-Code` | 运行时未验证；仅进行静态清点 | 受阻 | 所需的纯 README 全新环境设置、运行时/工具调用或集成未经过完整测试 |
| `11-MCPServerHandsOnLabs/10-Deployment` | 运行时未验证；仅进行静态清点 | 受阻 | 所需的纯 README 全新环境设置、运行时/工具调用或集成未经过完整测试 |
| `11-MCPServerHandsOnLabs/11-Monitoring` | 运行时未验证；仅进行静态清点 | 受阻 | 所需的纯 README 全新环境设置、运行时/工具调用或集成未经过完整测试 |
| `11-MCPServerHandsOnLabs/12-Best-Practices` | 运行时未验证；仅进行静态清点 | 受阻 | 所需的纯 README 全新环境设置、运行时/工具调用或集成未经过完整测试 |

<!-- /audit:sample-results -->

### 命令和观察到的输出

| 检查项 | 命令 | 观察到的证据 |
|---|---|---|
| npm 项目检查 | 在 17 个项目中的每一个项目里： `npm ci --ignore-scripts --no-audit --no-fund`已声明的构建，以及存在时已声明的测试 | 14 组命令通过，3 组失败。大多数项目没有测试。我们特意禁用了生命周期脚本，因此这并非对每个 README 设置步骤的逐字执行。 |
| 计算器回归测试 | JavaScript `npm test`；TypeScript `npm test` 构建后运行共享测试 | 两者均通过。修复前，启动时的 stdout 文本导致 JSON 解析失败。检查了全部四种算术工具以及除以零的情况。 |
| TypeScript 身份验证 | `npm run build` 和 `npm test` | 构建和 12 项测试通过。未测试外部授权提供方的登录。 |
| Python 计算器 | `python -m pytest -q`；现有 `test_calculator.py` | 两个 pytest 测试和直接协议/功能检查均通过。 |
| 可靠性辅助服务 | `python -m unittest discover` 在其示例目录中 | 六项测试通过，包括失败/重启/并发场景。 |
| Stdio 协议冒烟测试 | 会话本地的 `smoke-stdio.py` 启动每个服务器并发送 JSON-RPC | 14 项通过，1 项受阻。测试了发现或旧版初始化、重复的工具列表、经审查的安全工具调用、暴露的资源/模板和提示词。还检查了必需的现代 `resultType` 和缓存字段。 |
| Python 语法 | 使用以下方式解析所有已跟踪的英文 Python 文件： `ast.parse` | 解析了 39 个文件。这不能证明运行时正确性。 |
| 实验室锁文件恢复 | `python -m uv sync --project <lab> --frozen --offline --no-dev --python <audit-python>` | 已恢复两个最终规范锁文件；每个包含 38 个包。冒烟检查使用了这些确切的实验室环境。 |

高级 TypeScript 和 MCP Apps my-app 项目可以构建，但它们声明的
测试脚本只是失败的占位脚本。Basic-host 无法完成全新
安装，因为配置的镜像对一个必需构件返回 404。
不要悄悄删除这些失败项，也不要声称这些示例已通过完整测试。

隔离的审计工具使用了 Node 24.23.0 和 Python 3.13.14。主机
有 .NET 运行时，但没有 .NET SDK，也没有 Java/Maven 或 Rust/Cargo 工具链。
这些构建、测试、本机扫描器和实时协议检查均 <strong>未验证</strong>.
没有对共享计算机进行任何全局运行时更改。

云支持的代码、模型退役/部署可用性、Azure
配置、实时 OAuth 提供方流程、数据库 RLS 隔离、VS Code
交互，以及身份验证测试之外的 HTTP 行为仍 <strong>未验证</strong>.
未提供凭据。不得假设部署别名就是
规范模型 ID。并非每个 README 代码片段都经过编译或与
其实现进行比较，也没有为所有实验室补充缺失的冒烟测试。

## 安全发现

### 内容审查

该 [源代码安全指南](./02-Security/mcp-security-best-practices.md)
已涵盖令牌受众验证、禁止透传、与调用方绑定的句柄、
最小权限、输入边界、工具定义更改以及代理同意。
该 [身份验证示例](./02-Security/samples/cimd-dcr-auth/README.md) 区分了
资源服务器验证与客户端/授权服务器的职责，
优先采用 CIMD，记录了 PKCE 和 SSRF 控制，并已测试 JWT 和
范围测试。这些观察结果并不构成对所有安全代码片段的全面审查。

<!-- audit:security-coverage -->

| 主题 | 评估 | 文件/行证据 |
|---|---|---|
| OAuth 2.1 / PKCE | 已出现在身份验证设置中；实时提供方流程未验证 | `02-Security/samples/cimd-dcr-auth/README.md:88` |
| 受保护资源元数据和资源指示符 | 已出现在身份验证指南中；跨提供方互操作性未验证 | `02-Security/samples/cimd-dcr-auth/README.md:25`; `02-Security/samples/cimd-dcr-auth/README.md:160` |
| 受众验证 / 禁止透传 | 已具备；JWT/范围测试在身份验证示例中通过 | `02-Security/mcp-security-best-practices.md:42` |
| RFC 9207 颁发者验证 | 已更正规则：仅在缺少颁发者时有条件触发；客户端浏览器流程未验证 | `01-CoreConcepts/mcp-2026-07-28.md:184` |
| 优先采用 CIMD / DCR 已弃用 | 已具备；机制分类已测试 | `02-Security/samples/cimd-dcr-auth/README.md:7` |
| 困惑代理 | 已具备；完整代理实现未验证 | `02-Security/mcp-security-best-practices.md:124` |
| SSRF | 文档将其列为授权服务器的职责；实现覆盖范围未验证 | `02-Security/samples/cimd-dcr-auth/README.md:263` |
| 会话和句柄劫持 | 句柄方面已具备；所有保留的旧版会话均未验证 | `02-Security/mcp-security-best-practices.md:56` |
| 提示注入、投毒和 rug pull | 边界/已具备元数据更改控制；有效性未验证 | `02-Security/mcp-security-best-practices.md:76` |
| 最小权限和输入验证 | 已具备；但不能证明每个内嵌示例都实施了这些措施 | `02-Security/mcp-security-best-practices.md:83` |
| 环回 / Origin / DNS 重绑定 | 所有 HTTP 示例均未验证 | `03-GettingStarted/11-simple-auth/README.md:235` |
| 机密处理和令牌/PII 日志记录 | 扫描器覆盖不完整；历史记录和所有日志路径均未验证 | `02-Security/mcp-security-best-practices.md:45` |
| Entra ID 和数据库 RLS | 已检查选定文本；租户隔离和实时身份流未验证 | `05-AdvancedTopics/mcp-security-entra/README.md:85`; `11-MCPServerHandsOnLabs/02-Security/README.md:80` |

<!-- /audit:security-coverage -->

已更正的教学文本说明：仅在缺少`iss` 时拒绝，
采用完整性保护的 MRTR 状态，并在每次句柄操作时进行授权。
数据库、高级 OAuth、Entra ID 和其他大型内嵌示例
仍需进行运行时和逐行语义审查。这里并未声称
所有授权、shell、SQL、文件路径、Origin、令牌日志记录或 PII 处理
都是安全的。

### 代码审查覆盖范围

此环境中可用的安全审查助手只接受已更改的
文件；当初始差异为空时拒绝审查基线。因此
其对空差异的响应 <strong>不是</strong> 基线漏洞评估。
此处未声称已独立确认存在新的基线源代码漏洞。

| # | 严重性 | 文件 | 行 | 漏洞 | 可信度 |
|---|----------|------|-------|---------------|------------|

空表记录的是 **基线审查不完整，**, 而非仓库风险为零。
已知依赖项警报已在受限的警报登记册中完整列出。
潜在敏感的源代码发现必须遵循 MSRC 流程，不得公开提交问题。

### 依赖项和机密扫描器

| 扫描器 | 结果 | 覆盖范围限制 |
|---|---|---|
| `npm audit --package-lock-only --json` | 尝试扫描全部 17 个 npm 清单；配置的审计服务普遍返回 HTTP 429，导致扫描受阻 | 之后成功进行的身份验证项目审计仍报告了一项未解决的已知公告。直接访问注册表时 TLS 失败。失败不代表漏洞数量为零；对新公告的覆盖情况仍未验证。 |
| `pip-audit` | 全部五个 Python 清单解析目标中均未发现已知漏洞/已审查 | 计算器环境、高级 requirements、受约束的案例研究 requirements，以及两个完全冻结的实验室环境。工具最初使用的过期 pip 已在隔离环境中升级并重新审计。这些是新解析的依赖项或对精确环境的检查（按所述情况而定），并非对所有历史锁文件的扫描。 |
| NuGet 本机扫描 | <strong>未验证</strong> | `dotnet list package --vulnerable --include-transitive` 需要当前缺失的 SDK。 |
| OWASP dependency-check | <strong>未验证</strong> | Java/缺少 Maven 工具。 |
| `cargo audit` | <strong>未验证</strong> | Rust/缺少 Cargo 工具。仍有四项 Rust 警报记录在案。 |
| `govulncheck` | 不适用 | 未检测到 Go 清单。 |
| Gitleaks 8.30.1 | 工作树中有三个已脱敏的候选项 | 私下分诊确认其中一项是非机密的 shell 替换，另两项是已过期的文档 JWT。其签名有效性和这些令牌目前是否仍被接受均未验证；没有任何一项被确认为有效凭据。已排除生成的翻译、依赖项和构建产物。未扫描 Git 历史记录。 |

已完成的补充扫描未发现超出实时登记册所列范围的、已确认的新应用公告
本机扫描不完整，因此这并不能
证明 GitHub 已找出所有问题。如果候选项是真实凭据，应视为
已泄露：所有者必须立即轮换凭据，并决定是否重写历史记录。
不要将令牌值复制到问题、PR 或本报告中。

### 仓库安全设置

仅检查了设置；未更改任何设置。

| 设置 | 观察结果 | 建议操作 |
|---|---|---|
| Dependabot 警报 | 可正常读取 185 项实时警报；设置端点返回 HTTP 404 | 管理员应确认设置，并在合并后允许重新计算。 |
| 安全更新 | **未验证：HTTP 404** | 需要管理员验证；没有未处理的 Dependabot PR 并不能证明更新已禁用。 |
| 版本更新 | 未发现已跟踪的 `.github/dependabot.yml` 或 `.yaml` 项目 | 维护人员审查后，为每个清单目录和生态系统添加覆盖。 |
| CodeQL 默认设置/语言 | **未验证：HTTP 403**, 需要管理员授权；未发现已跟踪的 CodeQL 工作流 | 确认实际配置及对现有语言的覆盖情况。 |
| 机密扫描/推送保护 | <strong>未验证</strong>: 警报端点返回 404，响应中没有仓库安全设置 | 管理员必须区分功能已禁用和访问权限不足这两种情况。 |
| 私有漏洞报告 | API 明确返回了 `enabled: false` | 请与维护人员确认策略；文档规定的报告途径是 MSRC。未经批准，不要启用相互竞争的报告渠道。 |

## 文档问题

链接检查器解析了 **158 个英文 Markdown 文件，**, 找到 **599 个本地
链接引用<strong> 和 </strong>601 个唯一外部目标** （不含新报告）。
它发现 583 个现有本地路径和 16 处缺失路径。外部
结果中有 530 个可访问、34 个 HTTP 404/个经 GET 确认的 410 候选项、
27 个未验证的 HTTP 响应、9 个网络故障，以及 1 个跳过的示例/本地 URL。
需要身份验证或依赖上下文的 404 不一定表示资源已退役。

<!-- audit:links -->

| 来源 | 目标 | 发现 |
|---|---|---|
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab3/code/weather_mcp/README.md` | `.vscode/tasks.json` | 路径缺失 (4 处) |
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab3/code/weather_mcp/README.md` | `.vscode/launch.json` | 路径缺失 (2 处) |
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab3/code/weather_mcp/README.md` | `.aitk/mcp.json` | 路径缺失 (2 处) |
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab4/code/github_mcp_server/README.md` | `.vscode/tasks.json` | 路径缺失 (4 处) |
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab4/code/github_mcp_server/README.md` | `.vscode/launch.json` | 路径缺失 (2 处) |
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab4/code/github_mcp_server/README.md` | `.aitk/mcp.json` | 路径缺失 (2 处) |
| `02-Security/azure-content-safety.md` | https://learn.microsoft.com/azure/ai-services/content-safety/concepts/prompt-shield | GET 返回 404；替代项未验证 |
| `02-Security/azure-content-safety.md` | https://learn.microsoft.com/rest/api/contentsafety/ | GET 返回 404；替代项未验证 |
| `02-Security/azure-content-safety.md` | https://learn.microsoft.com/azure/ai-services/content-safety/quickstart-csharp | GET 返回 404；替代项未验证 |
| `02-Security/azure-content-safety.md` | https://learn.microsoft.com/azure/ai-services/content-safety/quickstart-client-libraries-rest-api | GET 返回 404；替代项未验证 |
| `02-Security/azure-content-safety.md` | https://learn.microsoft.com/azure/ai-services/content-safety/concepts/best-practices | GET 返回 404；替代项未验证 |
| `02-Security/mcp-best-practices.md` | https://learn.microsoft.com/azure/architecture/example-scenario/confidential/end-to-end-encryption | GET 返回 404；替代项未验证 |
| `02-Security/mcp-best-practices.md` | https://learn.microsoft.com/azure/architecture/guide/responsible-ai/responsible-ai-overview | GET 返回 404；替代项未验证 |
| `02-Security/mcp-best-practices.md` | https://learn.microsoft.com/security/engineering/devsecops | GET 返回 404；替代项未验证 |
| `02-Security/mcp-best-practices.md` | https://learn.microsoft.com/security/engineering/infrastructure-security | GET 返回 404；替代项未验证 |
| `03-GettingStarted/01-first-server/README.md`; `03-GettingStarted/README.md` | https://learn.microsoft.com/samples/azure-samples/mcp-container-ts/mcp-container-ts/ | GET 返回 404；替代项未验证 |
| `03-GettingStarted/01-first-server/README.md`; `03-GettingStarted/README.md` | https://learn.microsoft.com/samples/azure-samples/openai-mcp-agent-dotnet/openai-mcp-agent-dotnet/ | GET 返回 404；替代项未验证 |
| `03-GettingStarted/02-client/README.md` | https://github.com/modelcontextprotocol/csharp-sdk/blob/main/src/ModelContextProtocol/Client/ | GET 返回 404；替代项未验证 |
| `03-GettingStarted/03-llm-client/README.md` | https://platform.openai.com/docs/libraries/rust#rust | GET 返回 404；替代项未验证 |
| `04-PracticalImplementation/README.md` | https://github.com/orgs/modelcontextprotocol/discussions/246 | GET 返回 404；替代项未验证 |
| `05-AdvancedTopics/README.md` | https://learn.microsoft.com/en-us/ai-services/ | GET 404；替代项未验证 |
| `05-AdvancedTopics/mcp-contextengineering/README.md` | https://learn.microsoft.com/en-us/azure/ai-services/openai/concepts/context-window | GET 404；替代项未验证 |
| `05-AdvancedTopics/mcp-contextengineering/README.md` | https://www.microsoft.com/en-us/research/blog/retrieval-augmented-generation-rag-and-frontier-models/ | GET 404；替代项未验证 |
| `06-CommunityContributions/README.md`; `11-MCPServerHandsOnLabs/README.md`; `11-MCPServerHandsOnLabs/README.md`; `12-tooling/README.md`; `12-tooling/README.md`; `README.md` | https://github.com/orgs/modelcontextprotocol/discussions | GET 404；替代项未验证 |
| `07-LessonsfromEarlyAdoption/README.md`; `07-LessonsfromEarlyAdoption/README.md`; `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab2/README.md` | https://github.com/microsoft/files-mcp-server | GET 404；替代项未验证 |
| `07-LessonsfromEarlyAdoption/microsoft-mcp-servers.md`; `07-LessonsfromEarlyAdoption/microsoft-mcp-servers.md` | https://code.visualstudio.com/docs/copilot/copilot-mcp | GET 404；替代项未验证 |
| `07-LessonsfromEarlyAdoption/microsoft-mcp-servers.md` | https://devblogs.microsoft.com/azure-sql/introducing-mssql-mcp-server/ | GET 404；替代项未验证 |
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/README.md`; `11-MCPServerHandsOnLabs/09-VS-Code/README.md` | https://modelcontextprotocol.io/docs/best-practices | GET 404；替代项未验证 |
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab3/README.md` | https://modelcontextprotocol.io/docs/sdk/python | GET 404；替代项未验证 |
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab3/README.md` | https://code.visualstudio.com/docs/ai/ai-toolkit | GET 404；替代项未验证 |
| `11-MCPServerHandsOnLabs/02-Security/README.md`; `11-MCPServerHandsOnLabs/04-Database/README.md`; `11-MCPServerHandsOnLabs/06-Tools/README.md` | https://www.postgresql.org/docs/current/security.html | GET 404；替代项未验证 |
| `11-MCPServerHandsOnLabs/02-Security/README.md`; `11-MCPServerHandsOnLabs/04-Database/README.md` | https://docs.microsoft.com/azure/architecture/patterns/multitenancy | GET 404；替代项未验证 |
| `11-MCPServerHandsOnLabs/07-Semantic-Search/README.md` | https://platform.openai.com/docs/guides/embeddings/what-are-embeddings | GET 404；替代项未验证 |
| `11-MCPServerHandsOnLabs/07-Semantic-Search/README.md` | https://www.pinecone.io/learn/vector-search-optimization/ | GET 404；替代项未验证 |
| `11-MCPServerHandsOnLabs/07-Semantic-Search/README.md` | https://weaviate.io/blog/vector-search-best-practices | GET 404；替代项未验证 |
| `11-MCPServerHandsOnLabs/07-Semantic-Search/README.md` | https://blog.vespa.ai/hybrid-search/ | GET 404；替代项未验证 |
| `11-MCPServerHandsOnLabs/11-Monitoring/README.md` | https://cloud.google.com/architecture/framework/reliability/monitoring-alerting-logging | GET 404；替代项未验证 |
| `11-MCPServerHandsOnLabs/12-Best-Practices/README.md`; `12-tooling/01-copilot-app/README.md` | https://github.com/microsoft/MCP-Server-and-PostgreSQL-Sample-Retail/discussions | GET 404；替代项未验证 |
| `README.md` | https://GitHub.com/microsoft/mcp-for-beginners/watchers | GET 404；替代项未验证 |
| `README.md` | https://GitHub.com/microsoft/mcp-for-beginners/stargazers | GET 404；替代项未验证 |

<!-- /audit:links -->

未对原始 HTML 链接、标题锚点、动态生成的 URL 以及
围栏代码示例中的 URL 进行穷尽检查。受限证据保留了
所有 URL/源映射。没有仅仅为了消除
检查

根目录 README 和学习指南现在链接到此审计，并区分旧版
示例与当前 SDK 的可用性。变更日志记录了这些修正。
两个计算器 README 记录了它们实际采用的旧版协议、测试和
stderr 要求。其他代码片段和完整课程表尚未
针对每项变更的依赖进行穷尽核对。

PR #1279 将 first-server、client 和 LLM-client 的 TypeScript README
最低要求提高到 Node.js 20，与锁定的 Hono 适配器保持一致，而不是承诺
兼容 Node.js 18。这些项目中所有锁定的 Node 引擎范围
均接受 20.0.0；这是元数据检查，并非在 Node.js 20 上实际运行。

## 优先修复事项

| 优先级 | 行动 | 负责模块/角色 | 工作量 |
|---|---|---|---|
| 严重 | 审查并合并这三个范围明确的 PR，然后再次查询警报；不要假定它们会自动关闭 | 模块 02、03、10 的维护者 | M |
| 严重 | 解决剩余的公告分组并验证每条受影响路径；阻碍项列于受限登记表中 | 模块 03、04、10 和 Rust 示例的维护者 | L |
| 高 | 私下分类审查潜在密钥以及无法访问的密钥扫描警报；只有确认是真实凭据时才轮换 | 仓库安全负责人、凭据负责人 | M |
| 高 | 完成基线源代码安全审查、本地生态系统扫描、HTTP 检查、云/数据库检查，以及仅根据 README 进行的干净安装 | 所有示例负责人 | L |
| 高 | 迁移旧版 SDK 示例，并进行协议级回归测试；在验证完成前保留明确的旧版标签 | 模块 03、04、09、10 | L |
| 中 | 替换失败的占位测试并补充缺失的冒烟测试；完成每个示例的执行证据 | 模块 03 和其余实验 | L |
| 中 | 在有充分理由决定是否忽略之前，根据默认分支依赖关系图核对三个过时警报 | 仓库安全管理员 | S |
| 中 | 确认安全设置，并在维护者审核下补充版本更新覆盖 | 仓库管理员 | M |
| 低 | 修复已确认的本地链接，并验证外部 404 候选链接的替代项 | 模块 02 至 12 及根目录导航 | M |
| 低 | 在获批的英文源文件变更合并后重新生成翻译 | 翻译自动化负责人 | S |

## 需人工决策

- 为未解决的警报分组和未完成的示例指定负责人员
  执行工作；本报告中的负责人角色并非具体人员指派。
- 决定是保留旧版课程，还是投入资源完成经过全面验证的 SDK 迁移。
- 恢复对不可用的已修补制品的访问，或在兼容性审查后选择受支持的
  替代方案。不要绕过证书检查。
- 只有在检查受限的适用性
  证据后，才能决定是否忽略警报；本次未执行任何此类操作。
- 如果任何潜在密钥确实有效，应予以轮换，并决定是否需要
  重写历史记录。本次未尝试轮换凭据或执行破坏性历史操作。
- 请管理员验证无法访问的扫描器设置，并决定
  根据 MSRC 政策，禁用私人报告功能是否为有意设置。
- 通过安全渠道提供获批的云/数据库测试环境和凭据，以便完成剩余的实时验证
  工作。

## 证据与结论

审计会话保留了带时间戳的前后/警报导出、API 错误、
官方发布元数据、清单与固定版本 JSON、npm 命令日志、
`pip-audit` 输出、精确的标准输入/输出请求检查结果、链接结果，以及
经过脱敏的 Gitleaks 报告。受限配套材料引用了这些制品，
且未提交凭据或原始的已认证安全记录。

**是否符合最新 MCP 规范：部分符合。所有示例是否正常运行：
尚未证实。是否安全：尚未证实.** 基线已更新，且
具体的教学和计算器缺陷已得到修正，但观察到的八个
服务器仍使用旧版协议，且大量执行层面的/安全覆盖
尚未验证。最后一次实时查询仍显示有 **185 个未关闭的 Dependabot 警报：
21 个严重、45 个高危、97 个中危和 22 个低危**. 三个 PR 在本地将 149 个原始
警报实例移出其报告的受影响范围；另外三个实时警报
在审计的 main 分支中早已消除，另有 33 个在本地仍受影响或尚未修复
密钥扫描的数量未知，并非零。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免责声明**：
本文件由 AI 翻译服务 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻译完成。尽管我们力求准确，但请注意，自动翻译可能包含错误或不准确之处。原始语言版文件应视为权威来源。对于重要信息，建议使用专业人工翻译。我们对因使用本翻译而产生的任何误解或误释不承担责任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->