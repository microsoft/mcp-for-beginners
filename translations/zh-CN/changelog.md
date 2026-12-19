# 变更日志：面向初学者的 MCP 课程

本文档记录了模型上下文协议 (MCP) 面向初学者课程的所有重要变更。变更按时间倒序记录 (最新变更在前).

## 2026 年 12 月 10 日

### 更新工具链、模型示例和依赖项

- 新增可选的 [本地代码查找练习](./03-GettingStarted/02-client/solution/python/code-lookup/README.md)
  使用一次性仓库以及 Python stdio 客户端和服务器。它
  说明进程权限、本地缓存和模型数据暴露问题。
- 更新了当前 Inspector 指南，并将可运行命令更新为已修补的
  [Inspector 2.18.0](./03-GettingStarted/13-mcp-inspector/README.md).
  较早的 2.17.0 版本受到以下内容影响：
  [上游安全公告](https://github.com/modelcontextprotocol/inspector/security/advisories/GHSA-2mr9-588x-f57x).
  历史验证记录仍保留其测试过的版本。
- 替换了 Foundry Toolbox 配置中的已弃用模型示例
  以及 [直接生成课程](./05-AdvancedTopics/mcp-sampling/README.md)
  中的示例，改用 `gpt-5.6-sol`。生成示例使用 Responses API 的推理强度
  取代 temperature，并说明输出 token 限制。
- 更新了受影响示例中的 OpenAI、httpx2 和 Azure Identity 依赖项。
  模块 10 现在会检查锁文件一致性，并在 CI 中验证冻结安装 `uv` 和
  经过哈希校验的 `pip` 安装。
- 将模块 11 的 `httpx2` 固定到 `2.17.1`，与文档所述的
  Python 3.13 运行时兼容，并新增 `aiohttp`，这是异步 Azure Identity 所必需的。
- 修复了 [C# 客户端课程中的](./03-GettingStarted/02-client/README.md)
  官方提示和资源示例链接。

## 2026 年 12 月 5 日

### 解决面向公开发布的准备工作中发现的问题

- 将不可变 `cross-spawn` 覆盖项更新为上游 7.1.1 版本
  提交，并为受影响的 npm 锁文件更新了
  [GHSA-w3gc-668g-rf8f](https://github.com/advisories/GHSA-w3gc-668g-rf8f).
  这取代了针对新发布安全公告而采用的早期 7.1.0 缓解措施；
  带日期的迁移记录保持不变。
- 在转发提供方请求前剥除未经批准的 baggage 属性，
  并在本地令牌端点拒绝客户端使用多种身份验证方法。
  Python 和 TypeScript 回归用例涵盖了这些修复。
- 更新了 Microsoft 安全报告模板，并忽略本地
  环境变体、嵌套构建输出和 pytest 缓存，同时保留
  环境模板。
- 从源代码管理中移除了三个生成的 MCP Apps 文件。示例的
  说明现在要求在启动前构建 UI 包；干净构建和
  基于 SDK 的资源测试会重新生成所需输出。
- 更正了当前一致性摘要，将 README 中的示例 CI
  证据更新为最新的 37/37 次主分支运行，并替换了两个失效的 Watch
  和 Star 徽章目标地址。较早的带日期审计结果保持不变。

### 完成客户端/服务器一致性门槛

- 新增了仅限环回地址的 Python SDK 驱动程序，用于运行上游要求的全部 32 个客户端场景，
  不设失败基线，并保留每个场景的线路记录。
- 新增了一个必须因缺少元数据而精确失败的负向客户端。
  运行器测试会拒绝缺失的证据、意外通过以及无关失败。
- 修复了规范 Python 网关缓冲订阅回复的问题，并添加了
  副本身份元数据。现在有四项检查通过，使其基线从
  34 降至 30；剩余差距均已明确说明，并未宣称完全符合要求。
- 随后修复环回 Origin 后，基线降至 29 项检查，
  每项均标记为 `not implemented in lesson scope`。单独的参考
  夹具通过了 37/项要求的服务器场景，且没有基线；其
  结果并不代表篮子课程示例已获认证。
- 更新了 [门槛文档](./.github/conformance/README.md)、测试
  课程、能力矩阵和实现报告。这取代了
  较早仅针对服务器的门槛声明；历史结果仍保留在 Git 历史中。

### 保留带日期的远程互操作性证据

- 新增 [Microsoft Learn 线路观察记录](./03-GettingStarted/20-migrate-legacy-peer/remote-observations/README.md):
  一次遭拒的 7 月发现探测，以及另一次明确的旧版连接，
  该连接协商使用 2025-06-18 并列出了工具。未调用任何工具，也未使用凭据。
- 新增了一个选择启用的观察器和五项离线测试，用于拒绝静默降级、
  区分授权失败，并防止将旧版目录
  描述为 7 月证据。样例 CI 也会在捕获记录发生变化时重新运行这些测试。
- 更新了能力矩阵和实现报告，同时保留
  Foundry 托管终结点的注意事项和 12 月 3 日的观察记录。

## 2026 年 12 月 4 日

### 补齐决策简报中的生产环境缺口

- 新增了动手实验，每个实验都配有本地夹具和负向测试：
  - [持久化任务](./05-AdvancedTopics/mcp-tasks/README.md)：选择启用，
    持久化句柄、 `tasks/update` 输入、取消意图，以及
    被拒绝的其他调用方。
  - [网关策略](./05-AdvancedTopics/mcp-gateway-policy/README.md):
    路由和 `Mcp-Param-*` 根据请求正文检查标头、范围升级，
    以及 W3C 跟踪上下文。
  - [企业身份验证选修课](./05-AdvancedTopics/mcp-enterprise-auth/README.md):
    用户委派、客户端凭据和 EMA ID-JAG 交换，并使用
    三个不同的受众。
  - [发现不等于信任](./06-CommunityContributions/discover-vs-trust/README.md):
    本地 `server.json` 验证；按阶段标记 Beta 扩展，并提供一个
    技能选修课，用于比较受信任的技能与被修改过的技能。
  - [迁移一个 11 月的对等端](./03-GettingStarted/20-migrate-legacy-peer/README.md):
    旧、新跟踪记录、静默降级时的失败，以及按语言编写的
    迁移卡。Python、TypeScript、C#、Rust 和 Java 解决方案使用各自的 SDK 驱动相同的冻结对等端，
    并且每个方案都证明权限错误绝不会选择较旧的修订版。
    。
  - [两个真实副本](./11-MCPServerHandsOnLabs/10-Deployment/two-replicas/README.md)
    和 [工具设计](./08-BestPractices/tool-design/README.md).
- 扩展现有课程：
  - 3.18 新增 URL 模式的同意流程。
  - 3.19 新增应用层去重和线路记录器。
  - 5.4 现在优先讲解显式参数、资源 URI 和授权。
  - 5.6 更名为“直接调用模型”。
  - 3.2 和 3.13 中关于生命周期的句子不再声称首次
    请求具有普遍性。
- 将无状态核心课程移植到 Java 和 Rust，并将多轮往返
  课程移植到 Java。现在，五种语言都会在样例 CI 中重放同一份线路转录。
  。
- 发现 TypeScript SDK 2.4.0 的 `serveStdio` 在首次现代请求后就不再检查协议
  版本。TypeScript 无状态核心示例新增了带标签的逐请求检查，返回
  ，而 `-32022`；
  [TypeScript 迁移卡](./03-GettingStarted/20-migrate-legacy-peer/cards/typescript.md)
  说明了原因。
- 将 C# 示例和测试从 `ModelContextProtocol` 2.4.0 更新至 2.4.1。
- 新增了固定到上游
  `@modelcontextprotocol/conformance@0.2.0-alpha.12`的符合性工作流。它会针对已记录的已知失败基线运行课程 3.17
  服务器，要求夹具服务器通过所有必需场景，并要求故意损坏的
  服务器无法通过版本检查。
  。
- 更新了 `AGENTS.md`：00–12 范围、带日期的 SDK 矩阵，以及
  Inspector、软件包还原和一致性结果之间的区别。
- 新增了以下内容的 TypeScript 移植版本：
  [缓存实验](./04-PracticalImplementation/caching/typescript/README.md),
  、 [网关策略实验](./05-AdvancedTopics/mcp-gateway-policy/README.md),
  以及
  [企业身份验证选修课的核心契约](./05-AdvancedTopics/mcp-enterprise-auth/solution/typescript/README.md).
  。每项都会在样例 CI 中运行。
- 为以下内容新增了捕获的跟踪记录： [实时流](./05-AdvancedTopics/mcp-realtimestreaming/README.md)
  和 [可靠性旁路组件](./08-BestPractices/reliability-sidecars/README.md):
  “稍后再问”“目录更改时通知我”和“告知我此
  请求的进展”，并排展示，且每项各配有一个失败跟踪记录。
- 新增了一个 [能力矩阵](./03-GettingStarted/20-migrate-legacy-peer/capability-matrix.md)
  ，为每个语言单元格列出证据，或说明尚未验证的原因。

### 新增订阅和缓存实验

- 新增了 [课程 3.19](./03-GettingStarted/19-subscriptions/README.md) 中的
  Python 示例： `subscriptions/listen` 带资源筛选条件的流、
  已确认的筛选条件和订阅 ID、 `ResourceUpdated`,
  服务器正常关闭时的缓存逐出，以及重新监听并重新获取数据，因为错过的
  事件不会重放。CI 中运行八项 SDK 测试，包括传输意外 EOF、
  新连接、陈旧缓存协调以及恢复后的更新。
- 新增了 [缓存实验](./04-PracticalImplementation/caching/README.md) 到
  模块 4： `ttlMs` 以及 `cacheScope` 提示、 `use`/`refresh`/`bypass` 缓存
  模式、陈旧游标逐出和分区共享存储。私有缓存
  分区包含经过验证的凭据和有效授权
  上下文，而不仅仅是用户 ID。回归测试涵盖同一主体的范围缩减、令牌轮换、
  策略更改和租户更改。
- 更正了 Inspector 消息日志中的说法 (这是一个先发现的示例，而不是
  强制握手)；还更正了客户端课程的 `ping` 和发现说明、安全
  课程的 `_meta` 要求及 OAuth 加固事项，以及
  2026-07-28 指南中有关订阅恢复的措辞和扩展阶段说明。
  最佳实践现在列出了 Tasks 扩展的 `task` 结果类型。

### 通过新网关转发分块请求

- 修复了课程 3.17 的 TypeScript 网关因有效分块
  请求而返回 HTTP 500 的问题：转发已缓冲的请求正文前，先移除传入的 transfer-encoding 标头。
  跨副本测试现在会将分块请求直接发送
  到每种语言的网关，而不经过测试记录器。

### 修补新示例中用于启动进程的依赖项

- 将两个新 TypeScript 示例的传递性 `cross-spawn` 依赖项固定到
  经过验证的上游 7.1.0 版本提交，与现有示例保持一致。
  这修复了 [Windows 批处理文件命令注入](https://github.com/advisories/GHSA-ghv9-86vm-4v8m)
  和 [Windows 参数注入](https://github.com/advisories/GHSA-m6qr-m48x-3xhh)
  问题，且不更改 MCP SDK 的固定版本。

### 新增多轮往返征询示例

- 新增了 [课程 3.18](./03-GettingStarted/18-multi-round-trip/README.md) 中的
  Python、TypeScript 和 C 示例#：通过明确的用户决策进行非敏感的样式选择，
  并包含受保护状态、新的重试 ID 和精确状态回显。
- 新增了能力、接受/拒绝/取消、格式错误的输入、篡改、过期、
  调用方/参数绑定，以及针对实际 SDK 服务器和客户端的重放检查。
  预览为只读；状态保护并不等同于一次性使用强制机制。
- 从以下课程链接到新的征询和显式上下文课程：
  [Sampling 替代方案说明](./03-GettingStarted/14-sampling/README.md).
  直接提供方示例仍是推荐的生成替代方案。

### 新增现代无状态示例

- 新增了 [课程 3.17](./03-GettingStarted/17-stateless-core/README.md) 中的 Python、
  TypeScript 和 C 示例#：真实发现、独立请求元数据、显式绑定调用方的
  篮子句柄、允许列表中的文档，以及轮询网关后的两个 SDK 监听器
  。
- 新增线路和 SDK 客户端测试，涵盖跨副本续传、所有权、
  标头一致性、版本错误和私有缓存提示。该示例使用
  环回教学身份和进程内共享存储，并非生产环境中的
  身份验证或分布式持久化。

### 修补易受攻击的 dotenv 依赖项

- 将 Python 模型客户端和范围限定身份验证方案从
  `python-dotenv==1.2.1` 更新到 `1.2.2`，这是针对以下问题的首个修补版本：
  [CVE-2026-28684](https://github.com/advisories/GHSA-mf9w-mj56-hr94).
  该安全公告涉及重写期间的符号链接跟随；这些 `.env` 示例会加载环境文件，而不会调用受影响的写入 API。
  。
- 另外两个 dotenv 警报涉及移除层中已删除的课程 3.14 清单。
  GitHub 现在报告警报 1602/和 1603 已在移除内容进入默认分支后修复；它们并非手动忽略。
  。

### 移除无效的独立 MCP 示例

- 移除了孤立的 Rust 客户端条目：其旧版生命周期和不存在的
  同级路径已由可运行的
  [现代 Rust 客户端](./03-GettingStarted/02-client/solution/rust/README.md).
- 取代。
  移除了课程 3.14 中独立的 Sampling 代码、产品作业和
  重复的直接提供方比较。即使在 MRTR 中，Sampling 仍已弃用； [此处的替代方案](./03-GettingStarted/14-sampling/README.md)
  链接到直接提供方客户端、直接生成和当前的征询功能。
- 更新了导航和示例套件成员资格。延续性完整性，
  过期时间、请求/调用方绑定和重放检查仍保留在仅用于 elicitation 的测试夹具中；无需使用已弃用的 Sampling 负载。
  保留了
- 保留了 [变更说明课程](./01-CoreConcepts/mcp-2026-07-28.md),
  Module 05 中关于显式上下文和直接生成的课程，以及以下历史
  条目。SDK 版本未变，也未添加新的课程示例。
- 未编辑翻译文件。具体删除内容、替换链接、
  验证限制和重新生成来源均记录在
  [迁移台账](./working/mcp-2026-07-28-migration.md#removal-ledger).

### MCP 2026-07-28 示例迁移审计

对照 [MCP 规范 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28)
审计了每个示例，发现仓库已经使用目标 SDK，因此迁移工作量很小。
完整清单和结果见
[工作文件/mcp-2026-07-28-migration.md](./working/mcp-2026-07-28-migration.md).

- **数据库实验服务器 (`11-MCPServerHandsOnLabs/solution`)** 不再调用
  SDK 中已弃用的协议日志辅助程序。报告工具通过 Python 的
  模块将经过脱敏的 `logging` 行数记录到 stderr，因为 Logging
  能力在 2026-07-28 中已弃用。线缆测试和英文实验
  文本也已相应更新，现在测试套件在将弃用
  警告视为错误时也能通过。
- **TypeScript stdio 服务器 (`03-GettingStarted/05-stdio-server/solution/typescript`)**
  包描述现在将规范版本从 2025-11-25 改为 2026-07-28。
  代码已经使用了现代 `serveStdio` 入口点。
- SDK 版本未变；现有固定版本已经符合当前目标。

## 2026年12月3日

此日期的条目按时间倒序排列。

### Microsoft Foundry Toolbox 覆盖范围 (阶段 1–3)

于2026年12月3日通过三个叠加的 PR 合并：
[#1335](https://github.com/microsoft/mcp-for-beginners/pull/1335) (阶段 1),
[#1336](https://github.com/microsoft/mcp-for-beginners/pull/1336) (阶段 2) 和
[#1337](https://github.com/microsoft/mcp-for-beginners/pull/1337) (阶段 3),
每个阶段都基于前一个阶段构建。

- **解释了 Foundry Toolkit、Toolbox 和 MCP 桥接器之间的区别** 见课程 3.7 和
  课程 5.13。新增了相互链接的 Foundry Toolkit、Foundry
  Toolbox 和 MCP 桥接器词汇表条目，使
  [词汇表](./00-Introduction/glossary.md) 增至 45 个术语 (#1335).
- **新增可选课程 3.16，
  [什么是 Foundry Toolbox？](./03-GettingStarted/16-foundry-toolbox/README.md)**,
  标记为 *可选——需要云服务*. 课程使用 MCP Inspector 和 Python 客户端列出 toolbox 的工具，
  并说明 `require_approval=always`
  不会在端点阻止调用，还包含清理步骤。离线
  测试位于 `03-GettingStarted/tests/python/test_toolbox.py`中；未进行针对真实 toolbox 的
  在线运行 (#1336).
- **新增可选课程 5.18，
  [使用 Foundry Toolbox 的托管代理](./05-AdvancedTopics/mcp-foundry-toolbox/README.md)**,
  标记为 *可选——需要云服务*, 仅提供 Python 和 .NET 示例。调用
  方在使用任何需要审批的工具前都会先询问用户，如果无人可以答复，
  则拒绝调用。课程还介绍了版本固定、工具搜索和
  代表用户登录，标注了预览功能，并包含
  清理步骤。CI 中运行了离线审批测试 (Python 使用 pytest，
  .NET 使用冒烟测试运行器)；未进行针对真实 toolbox 的在线运行
  (#1337).
- **在两个课程的以下位置都标记为 *可选——需要云服务*** 根目录 README、
  学习指南以及 Module 03 和 Module 05 的课程列表中。每处说明
  该课程需要 Azure (付费资源)。示例验证注册表
  (`.github/samples.json`) 现在包含课程 3.16 的 Python 示例和
  课程 5.18 的 .NET 项目，Dependabot 也会检查
  `05-AdvancedTopics`.
- **主分支验证:** 在 `main` 提交 `8c13e61`中，
  [示例验证运行](https://github.com/microsoft/mcp-for-beginners/actions/runs/47199705659)
  通过了全部 31 个作业 (包括 1 个选择作业和 30 个示例项目作业)。这些
  作业包括 Module 03 Python 测试（涵盖课程 3.16），以及课程 5.18 的
  Python 和 .NET 作业。
  [CodeQL 运行](https://github.com/microsoft/mcp-for-beginners/actions/runs/47199704093)
  通过了全部六种语言分析。较早的两个合并提交对应的示例验证运行
  已取消，因为有新推送时，工作流会取消正在进行的运行。示例测试
  均离线运行；没有使用在线 toolbox、Azure 资源或已部署模型。
  课程尚未测试 Toolbox 与 MCP 的兼容性。
- 课程中尚未测试 Toolbox 与 MCP 的兼容性 `2026-07-28` 。跟踪问题
  ，已
  [#1334](https://github.com/microsoft/mcp-for-beginners/issues/1334)关闭，并注明正与 Toolbox
  团队跟进验证工作。此处未记录兼容性测试结果。
  未记录兼容性测试结果。
- 英文源内容变更需要自动重新翻译，包括新增
  课程和示例 README。未编辑生成的翻译和已翻译图像。
  未编辑。

### 初学者学习路径及当前状态

在 PR 中合并 [#1318](https://github.com/microsoft/mcp-for-beginners/pull/1318)
至 [#1332](https://github.com/microsoft/mcp-for-beginners/pull/1332)，每个区域一个
PR。此次主要是文档变更，但其中四个 PR 也
更改了代码、笔记本或测试 (（如下所列）。).

- **重新聚焦根目录 README** 使其围绕快速入门、学习目标、五阶段
  学习路径、级别和时间估算，以及必要的背景知识展开。
  维护者状态相关内容已从面向学习者的文本中移出，转至本
  变更日志和 [修复报告](./REMEDIATION_REPORT.md).
- <strong>新增词汇表</strong> 收录 42 个核心术语，位于
  [`00-Introduction/glossary.md`](./00-Introduction/glossary.md) 并更新了
  学习指南 [，加入学习路径，包括](./study_guide.md) 快速学习路线
  00、01、03.01、03.02、03.13，然后是 02 (并附带时间估算。) 并附带时间估算。
- **修订了全部 13 个模块 (00-12)** 使其适合初学者，并明确了目标、
  先决条件和后续步骤。每个模块 PR 都列出了已更改的英文
  源文件。
- **与课程同步更改了代码和测试:**
  - 现在，五种语言的 LLM 客户端解决方案中，由模型建议的工具调用都需要审批；MCP Apps 课程也为其控件添加了标签
    现在，五种语言的 LLM 客户端解决方案中，由模型建议的工具调用都需要审批；MCP Apps 课程也为其控件添加了标签
    (#1332).
  - 简单认证 TypeScript 解决方案在专用模块中处理令牌文件，
    并包含令牌测试 (#1332).
  - 新增了 Python 计算器测试
    (`03-GettingStarted/samples/python/test_calculator.py`, #1325) 以及
    数据库实验文档测试
    (`11-MCPServerHandsOnLabs/solution/tests/test_documents.py`, #1329).
  - 修订了两个 Module 05 笔记本 (#1323) 并更新了示例验证
    注册表 (`.github/samples.json`) 及其测试 (#1332).
- **主分支验证:** 在 `main` 提交 `5fea3b7`中，
  [示例验证运行](https://github.com/microsoft/mcp-for-beginners/actions/runs/47148374840)
  通过了全部 29 个作业 (包括 1 个选择作业和 28 个示例项目作业)，并且
  [CodeQL 运行](https://github.com/microsoft/mcp-for-beginners/actions/runs/47148371357)
  通过了全部六种语言分析。这些计数仅涵盖上述工作流。
  这并不能证明每段课程代码片段都能运行，也不涵盖在线
  提供商、图形工具或辅助技术、Windows 令牌文件
  隐私，也不能证明任何安全警报已关闭。
- 英文源内容变更需要自动重新翻译。自12月2日以来尚未合入
  任何翻译变更，因此翻译版本可能落后于这些
  更新。未编辑生成的翻译和已翻译图像。

### MCP 2026-07-28 迁移、CI 覆盖范围和依赖项更新

于2026年12月3日在以下 PR 中合并
[#1277](https://github.com/microsoft/mcp-for-beginners/pull/1277) 至
[#1302](https://github.com/microsoft/mcp-for-beginners/pull/1302).

- **迁移了 modules 00-12 中的第一方课程和示例** 以使用 MCP
  `2026-07-28`：无状态请求、 `server/discover`请求元数据、
  `resultType`以及修订后的授权和安全指南。模块
  PR： [#1293](https://github.com/microsoft/mcp-for-beginners/pull/1293) (00),
  [#1302](https://github.com/microsoft/mcp-for-beginners/pull/1302) (01),
  [#1284](https://github.com/microsoft/mcp-for-beginners/pull/1284) (02),
  [#1289](https://github.com/microsoft/mcp-for-beginners/pull/1289) (03),
  [#1301](https://github.com/microsoft/mcp-for-beginners/pull/1301) (04),
  [#1285](https://github.com/microsoft/mcp-for-beginners/pull/1285) (05),
  [#1296](https://github.com/microsoft/mcp-for-beginners/pull/1296) (06),
  [#1298](https://github.com/microsoft/mcp-for-beginners/pull/1298) (07),
  [#1297](https://github.com/microsoft/mcp-for-beginners/pull/1297) (08),
  [#1286](https://github.com/microsoft/mcp-for-beginners/pull/1286) (09),
  [#1290](https://github.com/microsoft/mcp-for-beginners/pull/1290) (10),
  [#1283](https://github.com/microsoft/mcp-for-beginners/pull/1283) (11)和
  [#1288](https://github.com/microsoft/mcp-for-beginners/pull/1288) (12).
- <strong>替换了过时或不受支持的示例</strong> (虚构 API、旧版
  带外通道，以及不受支持的统计和合规声明) ，改为
  可执行的当前示例。
- <strong>合并了按模块范围更新的依赖项</strong> 涵盖 modules 02、03、04 和
  10 ([#1278](https://github.com/microsoft/mcp-for-beginners/pull/1278),
  [#1279](https://github.com/microsoft/mcp-for-beginners/pull/1279),
  [#1282](https://github.com/microsoft/mcp-for-beginners/pull/1282)，以及
  [#1277](https://github.com/microsoft/mcp-for-beginners/pull/1277))。Module 04 的
  完整迁移见 #1301，取代了最小化的 #1282 更新。
- <strong>新增了示例验证和更新覆盖</strong> 见
  [PR #1281](https://github.com/microsoft/mcp-for-beginners/pull/1281)：包含
  示例注册表、按路径筛选的原生验证、清单发现和
  Dependabot 覆盖范围。还新增了 [修复报告](./REMEDIATION_REPORT.md).
  缺少命令、退出码非零和未发现测试都会导致失败，而不是
  跳过。
- <strong>合并了历史文档更新</strong> 见
  [PR #1280](https://github.com/microsoft/mcp-for-beginners/pull/1280).
- **合并了常规依赖项更新:** `@modelcontextprotocol/node` 2.1.0（位于
  CIMD/DCR 认证示例 (#1304)）、Spring Boot starter parent 4.2.0 (#1313),
  以及 pydantic、httpx 和 python-dotenv (#1314 至 #1317).
- 已合并的补丁并不能证明 GitHub 安全警报已关闭。
  维护者应使用获授权的安全选项卡访问权限确认警报状态、机密扫描和
  有效的 CodeQL 设置。详情不放在此
  公开文件中。

### 历史基线和修复导航

- 将 [审计报告](./AUDIT_REPORT.md) 标记为历史性的12月2日
  基线，未改写原始计数或示例结果。
- 链接到 [修复报告](./REMEDIATION_REPORT.md) ，其中记录后续
  变更、当前验证覆盖范围和剩余阻碍因素。此配套文档已在
  PR 中合并
  [PR #1281](https://github.com/microsoft/mcp-for-beginners/pull/1281).
- 在根目录 README 和学习指南中明确了主机、客户端、服务器和模型各自的职责。仅凭 SDK 版本无法证明符合规范。
  在根目录 README 和学习指南中明确了主机、客户端、服务器和模型各自的职责。仅凭 SDK 版本无法证明符合规范。
- 记录了12月3日早期的分页式 Dependabot 警报快照 (185
  返回的记录中，有一项已修复) 并将其视为历史记录，而非当前
  警报状态。未合并的补丁不代表警报已实际关闭；无法访问的机密扫描
  和安全设置仍未验证。

## 2026年12月2日

### 验证审计和协议澄清

- 新增了带日期的 [审计报告](./AUDIT_REPORT.md) 其中包含基于官方来源的
  基线、示例清单、观察到的命令结果、覆盖缺口和
  优先跟进事项。这是部分审计，并非安全认证
  或所有示例均可正常运行的声明。
- 更正了 `2026-07-28` MRTR 示例、必需的结果和缓存字段、
  传输移除项、发现要求以及授权响应中的颁发者
  检查。澄清了回显状态的完整性保护和调用方绑定。
- 区分了有意保留的旧版 SDK 示例与当前 SDK 的
  可用性，并更正了学习指南中 Tasks 和 SSE 的标签。
- 已准备好单独的、按模块划分的依赖项和计算器修复；其
  验证和合并状态记录在审计报告中，而对于
  后续迁移，则记录在 [整改报告](./REMEDIATION_REPORT.md).
- 此外，12 月 2 日还合并了以下更改：Python 客户端现在会遵循工具目录
  分页机制 ([#1270](https://github.com/microsoft/mcp-for-beginners/pull/1270)),
  修复了高级安全功能中失效的资源链接
  ([#1271](https://github.com/microsoft/mcp-for-beginners/pull/1271))，Python
  示例已调整为使用受支持的 MCP SDK 版本
  ([#1272](https://github.com/microsoft/mcp-for-beginners/pull/1272))，并且
  常规依赖项更新已合并 (#1257 至 #1269，以及 #1273 至
  #1276).
- 英文源文件需要自动重新翻译。未编辑生成的翻译
  和已翻译的图像。

## 2026 年 9 月 9 日

### MCP 2026-07-28 最终规范对齐

将英文课程内容从候选发布版和 `2025-11-25`
基准指南更新为最终版 MCP `2026-07-28` 规范。

- <strong>已更新</strong>: 当前版本引用、规范链接、无状态
  请求指南、 `server/discover`Streamable HTTP 标头以及 Tasks
  扩展的生命周期，涉及 38 个英文文档文件。
- <strong>已更正</strong>: Elicitation 现在使用 `elicitation/create`，Sampling 使用
  `sampling/createMessage`，而 `InputRequiredResult.resultType` 使用
  `"input_required"`.
- <strong>已替换</strong>: 不准确的 Root Context 对话状态课程，改为符合
  协议规范的 Roots 课程，涵盖信息性文件系统提示、
  当前的多轮往返流程、安全边界和迁移选项。
- <strong>已澄清</strong>: Roots、Sampling、Logging 和 Dynamic Client Registration 均已
  弃用，且 `2026-07-28`记录了建议的替代方案和最早
  移除日期。
- <strong>已标注</strong>: 仍依赖 MCP `2025-11-25`、HTTP+SSE、
  初始化握手或协议会话的示例仍作为旧版
  兼容性示例保留，而不再将其描述为当前实现。
- <strong>安全指南</strong>: 已更新独立的安全指南，改为使用
  每个请求的授权机制和显式应用状态句柄，而不是已
  移除的协议会话 ID。现在优先采用 Client ID Metadata Documents
  作为注册途径，并将 DCR 仅作为兼容性方案记录。
- <strong>配套材料</strong>: 已更新学习指南、贡献者检查清单、
  Publora 案例研究和 APIM 案例研究。APIM 演练现在建议使用
  其当前的 Streamable HTTP `/mcp` 端点，而非已弃用的 `/sse`.
- <strong>规范链接</strong>: 已将英文
  源 Markdown 中已停用和草案规范 URL 替换为带版本号的 `2026-07-28` 链接，同时保留了明确指向
  旧版本的链接，以便仍固定使用旧工具的示例继续适用。
- <strong>稳定文件名</strong>: 已重命名最终规范指南和两份安全
  指南，移除了候选发布版和年份后缀，并更新了所有英文
  超链接，使其指向稳定路径。
- <strong>新增授权示例</strong>: 添加了经过测试的
  [TypeScript MCP `2026-07-28` 资源服务器](./02-Security/samples/cimd-dcr-auth/README.md)
  该服务器会比较优先采用的 Client ID Metadata Documents 与已弃用的 Dynamic
  Client Registration 回退方案。示例包括 RFC 9728 发现、JWKS
  验证、按工具划分的作用域、十二项测试以及 Auth0 设置演练。
- <strong>翻译范围</strong>: 仅编辑了英文源文件；生成的
  翻译和已翻译图像保持不变，因为它们会自动翻译。

## 2026 年 7 月 29 日

### 新增模块 08 配套课程：可靠性 Sidecar 与安全重试

新增了一节厂商中立的配套课程，面向会产生现实世界
影响的 MCP 工具，并与最终版 `2026-07-28` 规范保持一致。

- <strong>新增</strong>: 这节 [可靠性 sidecar 配套课程][reliability-sidecar]
  通过一个支持工单故事、两张 Mermaid 图表和一个重试决策
  流程，讲解稳定的操作键、原子化重复请求准入、
  协调、证据以及 Tasks 扩展的边界。
- <strong>新增</strong>: 一项使用 Python 标准库和 SQLite 的故障注入练习
  通过分离的操作存储和工单存储，演示外部效果提交后
  响应丢失的情形。六项确定性测试涵盖朴素
  重复、受保护的重启恢复、负载冲突、缓存结果、
  活动声明以及并发重复请求准入。
- <strong>已更新</strong>: 模块 08 现在链接到配套课程，指出
  最终版 `2026-07-28` 无状态请求模型，区分 OpenTelemetry
  可观测性与已弃用的 MCP logging 功能，并将其
  通用重试示例限制为只读操作。
- <strong>可选</strong>: 该课程将其可移植概念映射到一个带标签的社区
  实现，但不会将托管服务或网络调用作为
  练习的一部分。

[reliability-sidecar]: ./08-BestPractices/reliability-sidecars/README.md

## 2026 年 7 月 2 日

### 新增课程：2026-07-28 MCP 规范候选发布版

新增了关于即将发布的 `2026-07-28` MCP 规范候选发布版 (的内容，该版本于 2026 年 5 月 21 日公布；最终版计划于 2026 年 7 月 28 日发布)，内容概述自 [官方公告博客文章](https://blog.modelcontextprotocol.io/posts/2026-07-28-release-candidate/)。在新版本发布之前，课程的基准仍为 **MCP 规范 2025-11-25** 因此，本内容作为前瞻性指南呈现，而不是对现有课程的改写。

- <strong>新增</strong>: [01-CoreConcepts/mcp-2026-07-28.md](./01-CoreConcepts/mcp-2026-07-28.md) — 一节完整课程，介绍无状态协议核心 (移除 `initialize` 握手以及 `Mcp-Session-Id`)、新的 `Mcp-Method`/`Mcp-Name` 路由标头、 `ttlMs`/`cacheScope` 缓存元数据、中的 W3C Trace Context `_meta`、正式的 Extensions 框架 (MCP Apps 和新的 Tasks 扩展)、六项强化授权的 SEP、Roots 的弃用/Sampling/Logging，以及工具架构全面转向 JSON Schema 2020-12。
- <strong>已更新</strong> 并添加了前瞻性提示，链接到新课程：
  - [01-CoreConcepts/README.md](./01-CoreConcepts/README.md)：协议版本说明，以及 Sampling/Roots/Logging/Tasks 部分和“下一步”
  - [02-Security/README.md](./02-Security/README.md)：授权强化提示
  - [03-GettingStarted/06-http-streaming/README.md](./03-GettingStarted/06-http-streaming/README.md)：无状态传输提示
  - [03-GettingStarted/14-sampling/README.md](./03-GettingStarted/14-sampling/README.md)：Sampling 弃用提示
  - [05-AdvancedTopics/mcp-protocol-features/README.md](./05-AdvancedTopics/mcp-protocol-features/README.md)：Logging 弃用及 Tasks 扩展提示
  - [05-AdvancedTopics/mcp-transport/README.md](./05-AdvancedTopics/mcp-transport/README.md)：无状态/会话路由提示
  - [README.md](./README.md)：规范部分中的“展望未来”说明，以及课程模块表中的新 `1.1` 条目
  - [study_guide.md](./study_guide.md)：Core Concepts 概览下的前瞻性项目符号及带日期的附录说明
  - [03-GettingStarted/11-simple-auth/README.md](./03-GettingStarted/11-simple-auth/README.md)：关于 `mcp-session-id` 无状态请求模型之前传输图的提示
  - [05-AdvancedTopics/README.md](./05-AdvancedTopics/README.md)：关于 Root Contexts 的模块概览提示/Sampling 弃用和 Tasks 扩展
  - [05-AdvancedTopics/mcp-security/README.md](./05-AdvancedTopics/mcp-security/README.md)：授权强化提示

## 2026 年 6 月 24 日

### 新增课程：在 Copilot app 中使用 MCP

- [工具部分](./12-tooling/README.md) 已添加工具部分。
- [在 Copilot app 中使用 MCP](./12-tooling/01-copilot-app/README.md)

## 2026 年 6 月 16 日

### MCP 规范对齐与示例验证

已根据当前 **MCP 规范 2025-11-25** 和最新的官方 SDK 验证课程内容，随后更正了其余过时的规范引用，并确认核心示例仍可构建和运行。

#### 规范版本更正 (2025-06-18 / 2025-03-26 → 2025-11-25)

已更新仍将较早规范修订版称为 *当前/最新版* 标准的英文内容，并将链接重新指向规范的规范性 `modelcontextprotocol.io` 路径：
- **05-AdvancedTopics/mcp-security/README.md**: 已更新“当前标准”横幅、引言、核心安全原则标题、强制要求标题、Microsoft Entra ID 部分、“参考与资源”链接以及结尾的安全提示 (8 处引用) 至 2025-11-25
- **05-AdvancedTopics/mcp-transport/README.md**: 已将“附加资源”规范链接和“当前标准”横幅更新为 2025-11-25
- **05-AdvancedTopics/mcp-realtimesearch/README.md**: 已将过时的 `2025-03-26` security-and-trust 链接替换为当前的 2025-11-25 安全最佳实践页面
- **03-GettingStarted/14-sampling/README.md**: 已将官方 Sampling 文档链接更新为 2025-11-25
- **03-GettingStarted/05-stdio-server/README.md**: 已更新现在时态的“当前 MCP 规范”引用以及“附加资源”规范链接，指向 2025-11-25 (为确保准确性，保留了关于 SSE 弃用的历史说明)

#### 根据当前 SDK 验证示例

- **TypeScript (03-GettingStarted/01-first-server/solution/typescript)**: `npm install` 已解析 `@modelcontextprotocol/sdk@1.29.0`; `tsc --noEmit` 通过，且没有类型错误——现有 `McpServer`/`StdioServerTransport` API 仍然有效
- **Python (03-GettingStarted/01-first-server/solution/python)**: 在隔离环境中验证 `.venv` 使用 `mcp[cli]` (1.27.2); `py_compile` 通过，并且 `FastMCP.list_tools()` 正确返回了 `add` 和 `subtract` 工具
- 已确认所有示例的 `@modelcontextprotocol/sdk` 版本范围 (`>=1.26.0` / `^1.26.0` / `^1.27.0`) 均可顺利解析为当前版本的 `1.29.0` ，且没有破坏性 API 更改

#### 依赖项固定版本对齐 (弥合版本差距)

已升级过时的 SDK 固定版本，使每个示例都跟踪当前 MCP 发布版，并符合整个代码库的惯例：
- **03-GettingStarted/05-stdio-server/solution/typescript/package.json**: 已将 `@modelcontextprotocol/sdk` 从 `^1.8.0` → `>=1.26.0` 升级，并将过时的 `"updated for MCP 2025-06-18"` 软件包说明更新为 `"aligned with MCP Specification 2025-11-25"`
- **10-StreamliningAIWorkflows.../lab3/code/weather_mcp/pyproject.toml** 和 **lab4/code/github_mcp_server/pyproject.toml**: 已升级精确固定版本 `mcp==1.23.0` → `mcp>=1.26.0`；重新生成了两个 `uv.lock` 文件 (`uv lock`) ，使锁定文件解析到当前的 `mcp 1.27.2` 并与清单保持同步

#### 课程差距分析——最新规范特性覆盖情况

已验证课程内容已涵盖 MCP 2025-11-25 中引入或/扩展的所有基本功能，因此没有内容缺口：
- **Sampling**: 课程 03-GettingStarted/14-sampling 以及 05-AdvancedTopics/mcp-sampling
- **Elicitation (包括 URL 模式)**: 已在 01-CoreConcepts 和 05-AdvancedTopics 中记录/mcp-protocol-features
- **Roots**: 已在 00-Introduction、01-CoreConcepts 和 05-AdvancedTopics 中记录/mcp-root-contexts
- **Tasks (实验性长时间运行操作)**: 已在 01-CoreConcepts 和 05-AdvancedTopics 中记录/mcp-protocol-features
- <strong>工具注释</strong> (`readOnlyHint` / `destructiveHint`)：已在 01-CoreConcepts 和 05-AdvancedTopics 中记录/mcp-protocol-features

### 安全强化与依赖项漏洞修复

已对每个依赖项清单和示例源代码进行了全面安全检查，随后修复了所有报告的 npm 安全公告问题和一项代码层面的发现。修复后， `npm audit` 报告显示 **0 个漏洞** ，所有经过审计的目录均如此。

#### npm 依赖项漏洞 (传递性) — 已修复

已审计所有 15 个已提交的 `package-lock.json` 文件。漏洞仅限于 MCP Inspector 开发工具、OpenAI 客户端和 MCP SDK 引入的传递依赖项；现在均已解决，且示例未遭破坏：
- **10-StreamliningAIWorkflows.../lab4/code/github_mcp_server/inspector** 和 **lab3/code/weather_mcp/inspector**: 升级了 `@modelcontextprotocol/inspector` (`0.16.6` / `0.14.1` → `0.22.0`)，从而清除了捆绑的 `ajv`, `brace-expansion`, `diff`, `path-to-regexp` 和 `ws` 安全公告。添加了一个 npm `overrides` 条目，强制使用已修补的 `shell-quote@1.8.4` ，以消除由 `concurrently`带来的剩余严重安全公告；重新生成了两个锁文件 (目前有 0 个漏洞)
- **03-GettingStarted/samples/typescript**: `npm audit fix` 将传递依赖更新至 `qs` (中危) 修补版本
- **03-GettingStarted/samples/javascript**: `npm audit fix` 将传递依赖更新至 `hono` (中危) 修补版本
- **03-GettingStarted/03-llm-client/solution/typescript**: `npm audit fix` 将传递依赖更新至 `form-data` (高危) 修补版本
- **03-GettingStarted/11-simple-auth/solution/typescript**: 生成了缺失的 `package-lock.json` ，使项目可复现且可审计 (0 个漏洞)

#### 代码级安全修复 (OWASP A03：注入)

- **10-StreamliningAIWorkflows.../lab4/code/github_mcp_server/src/server.py**: 已移除 `shell=True` ，不再使用 `open_in_vscode` 工具。此前的 `subprocess.run(["start", "", vscode_path, folder_path], shell=True)` 会导致文件夹路径中的 shell 元字符被 `cmd.exe` (解释，从而产生命令注入漏洞)。现在会直接启动已解析的 `Code.exe` ，并将文件夹作为参数传入——不经过 shell——功能相同且安全

#### Python 依赖项审计

- 已使用 `pip-audit`. `05-AdvancedTopics` 审计所有 Python requirements 集合，并且 `03-GettingStarted/samples/python` 报告 <strong>未发现已知漏洞</strong> (其 `mcp` / `httpx` / `pydantic` / `python-dotenv` 版本范围均解析为当前的修补版本)
- **09-CaseStudy/docs-mcp/solution/python/requirements.txt**: `pip-audit` 标记了传递依赖 **`werkzeug` 3.1.1** 存在三项关于 `safe_join` Windows 设备名称拒绝服务的安全公告—— `CVE-2025-66221`, `CVE-2026-21860`，并且 `CVE-2026-27199` (均已在 3.1.6 中修复)。添加了明确的安全版本固定 `werkzeug>=3.1.6` ，以确保解析到修补版本；已验证该约束可通过 `chainlit` / `mcp` / `semantic-kernel` 依赖栈

### 产品名称重新品牌化

已更新所有课程内容，以反映 Microsoft 的产品品牌更名：

#### Azure AI Foundry → Microsoft Foundry
- **SUPPORT.md**: 已更新 Discord 社区链接
- **AGENTS.md**: 已更新 Discord 服务器引用
- **README.md**: 已更新技术生态系统相关引用
- **study_guide.md**: 已更新案例研究相关引用
- **05-AdvancedTopics/README.md**: 已更新模块 5.13 的标题和说明
- **05-AdvancedTopics/mcp-integration/README.md**: 已更新章节标题和说明
- **05-AdvancedTopics/mcp-foundry-agent-integration/README.md**: 已全面更新模块标题和内容
- **05-AdvancedTopics/mcp-security-entra/README.md**: 已更新交叉引用链接
- **07-LessonsfromEarlyAdoption/README.md**: 已更新案例研究相关引用
- **07-LessonsfromEarlyAdoption/microsoft-mcp-servers.md**: 已更新第 9 节标题、徽章和功能
- **08-BestPractices/README.md**: 已更新 Discord 社区链接
- **09-CaseStudy/docs-mcp/solution/scenario3/README.md**: 已更新 Discord 频道引用
- **09-CaseStudy/docs-mcp/solution/python/README.md**: 已更新模型部署引用
- **11-MCPServerHandsOnLabs/00-Introduction/README.md**: 已更新 AI 服务表
- **11-MCPServerHandsOnLabs/03-Setup/README.md**: 已更新资源引用

#### AI Toolkit / AITK → Microsoft Foundry Toolkit Extension for VS Code
- **README.md**: 已更新主要课程引用
- **10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/README.md**: 已更新模块标题、概述和所有模块章节标题
- **10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab1/README.md**: 已更新标题、学习目标、设置说明和资源
- **10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab2/README.md**: 已更新标题、学习目标、MCP 主机表和交叉引用
- **10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab3/README.md**: 已更新标题、徽章、先决条件和资源
- **10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab3/code/weather_mcp/README.md**: 已更新 Agent Builder 相关引用和反馈链接
- **10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab4/README.md**: 已更新先决条件和扩展相关引用

---

## 2026 年 4 月 11 日

### 新增课程、文档修复和依赖项更新

#### 新增课程内容

**模块 05 - 高级主题**
- **课程 5.17：使用 MCP 进行对抗式多智能体推理** (`05-AdvancedTopics/mcp-adversarial-agents/README.md`)：新增全面指南，介绍多智能体系统的对抗式辩论模式
  - Mermaid 架构图：两个智能体 → 共享 MCP 服务器 → 辩论记录 → 裁判 → 判决
  - 共享 MCP 工具服务器 (`web_search` + `run_python`) 使用 Python 和 TypeScript 实现
  - 立场相反的系统提示 (正方 / 反方 / 裁判) 并明确要求使用工具
  - 使用 Python、TypeScript 和 C 编写的辩论协调器# 用于管理轮次和转发论据
  - MCP `ClientSession` 协调器与实际工具调用的连接
  - 用例表 (幻觉检测、威胁建模、API 设计审查、事实核查、技术选型)
  - 安全注意事项：沙盒执行、工具调用验证、速率限制、审计日志
  - 包含三个实用场景的结构化练习 (代码审查、架构决策、内容审核)

#### 文档修复

**模块 03 - 入门**
- **05-stdio-server/README.md**: 修复不完整的 TypeScript stdio 服务器示例——补上了缺失的传输实例化代码 (`new StdioServerTransport()`) 以及 `server.connect(transport)` 调用，使其与同一章节中的 Python 和 .NET 示例一致
- **14-sampling/README.md**: 修复拼写错误——更正了 `"Sampling is an davanced features"` → `"Sampling is an advanced feature"`

#### 课程更新

**Main README.md**
- 在课程表中添加了条目 5.17 (使用 MCP 进行对抗式多智能体推理) 并附上指向新课程的直接链接

**05-AdvancedTopics/README.md**
- 在课程表中添加了课程 5.17

**study_guide.md**
- 在思维导图和高级主题的文字说明中添加了对抗式多智能体推理主题

#### 代码和安全修复

**模块 05 - 对抗式智能体 (`mcp-adversarial-agents`)**
- **安全修复 — 命令注入**: 将 `execSync` shell 插值替换为 `execFile` + `promisify` （在 TypeScript `run_python` 工具中），消除了命令注入攻击面 (现在，LLM 控制的代码会作为字面量 argv 元素传递，不涉及 shell)
- **MCP 工具循环连接**: 更新了 Python 辩论协调器，改用 `AsyncAnthropic` 客户端 (替代阻塞式同步调用 `Anthropic`)，将实时的 `ClientSession` 直接传递给每轮智能体调用，通过 `session.list_tools()` 获取每轮的工具定义，并通过 `tool_use` 分派 `session.call_tool()` 代码块，循环执行，直到模型生成最终文本响应

#### 依赖项更新

- 已升级 `hono` 多个软件包中的版本至 4.12.12 (03-GettingStarted、04-PracticalImplementation、10-StreamliningAIWorkflows)
- 已升级 `@hono/node-server` TypeScript 软件包中的版本从 1.19.11 升至 1.19.13
- 已升级 `cryptography` Python 软件包中的版本从 46.0.5 升至 46.0.7 (10-StreamliningAIWorkflows 的实验 3 和 4)
- 已升级 `lodash` 10-StreamliningAIWorkflows inspector 中的版本从 4.17.23 升至 4.18.1

#### 翻译

- 已将 48 种以上语言的翻译与最新源内容同步 (i18n 更新)

---

## 2026 年 2 月 5 日

### 全仓库验证和导航改进

#### 新增课程内容

**模块 03 - 入门**
- **12-mcp-hosts/README.md**: 新增 MCP 主机设置综合指南
  - Claude Desktop、VS Code、Cursor、Cline、Windsurf 配置示例
  - 适用于所有主要主机的 JSON 配置模板
  - 传输类型对比表 (stdio、SSE/HTTP、WebSocket)
  - 常见连接问题的故障排除
  - 主机配置安全最佳实践

- **13-mcp-inspector/README.md**: 新增 MCP Inspector 调试指南
  - 安装方式 (npx、npm 全局安装、从源代码安装)
  - 通过 stdio 和 HTTP 连接到服务器/SSE
  - 测试工具、资源和提示的工作流
  - VS Code 与 MCP Inspector 集成
  - 常见调试场景及解决方案

**模块 04 - 实践实现**
- **pagination/README.md**: 新增分页实现指南
  - Python、TypeScript、Java 中基于游标的分页模式
  - 客户端分页处理
  - 游标设计策略 (不透明型与结构化型)
  - 性能优化建议

**模块 05 - 高级主题**
- **mcp-protocol-features/README.md**: 新增协议功能深入指南
  - 进度通知实现
  - 请求取消模式
  - 使用 URI 模式的资源模板
  - 服务器生命周期管理
  - 日志级别控制
  - 使用 JSON-RPC 代码处理错误的模式

#### 导航修复 (已更新 24 个以上文件)

**主要模块 README**
 现在同时链接到第一课和下一个模块

**02-Security 子文件**
- 全部 5 份安全补充文档现在都包含“接下来做什么”导航：

**09-CaseStudy 文件**
- 所有案例研究文件现在都包含顺序导航：

**10-StreamliningAI 实验**
在模块 10 概览和模块 11 中添加了“接下来做什么”部分

#### 代码和内容修复

**SDK 和依赖项更新**
修复了为空的 openai 版本，并将其设为 `^4.95.0`
将 SDK 从 `^1.8.0` 更新至 `>=1.26.0`
将 mcp 版本固定更新为 `>=1.26.0`

<strong>代码修复</strong>
修复了无效的模型 `gpt-4o-mini` 并将其设为 `gpt-4.1-mini`

<strong>内容修复</strong>
修复了失效链接 `READMEmd` → `README.md`，修复了课程标题 `Module 1-3` → `Module 0-3`，修复了区分大小写的路径
删除了损坏的重复案例研究 5 内容

<strong>初学者指南改进</strong>
为初学者添加了适当的介绍、学习目标和先决条件

#### 课程更新

**Main README.md**
- 添加了条目 3.12 (MCP 主机), 3.13 (MCP Inspector), 4.1 (分页), 5.16 (协议功能) 至课程表

**模块 README**
将课程 12 和 13 添加到课程列表
添加了包含分页链接的实践指南部分
添加了课程 5.15 (自定义传输) 和 5.16 (协议功能)

**study_guide.md**
- 使用所有新主题更新了思维导图：MCP 主机设置、MCP Inspector、分页策略、协议功能深入介绍

## 2026 年 1 月 28 日

### MCP 规范 2025-11-25 合规性审查

#### 核心概念增强 (01-CoreConcepts/)
- **新增客户端原语 - Roots**: 新增 Roots 客户端原语的全面文档，使服务器能够理解文件系统边界和访问权限
- <strong>工具注释</strong>: 新增工具行为注释相关文档 (`readOnlyHint`, `destructiveHint`) 以便更好地决定如何执行工具
- **Sampling 中的工具调用**: 更新 Sampling 文档，纳入 `tools` 和 `toolChoice` 参数，以便在 Sampling 请求期间由模型驱动工具调用
- **URL 模式引导**: 新增基于 URL 的引导功能文档，介绍由服务器发起的外部 Web 交互
- **任务 (实验性)**: 新增章节，介绍用于持久执行封装器和延迟结果检索的实验性 Tasks 功能
- <strong>图标支持</strong>: 说明工具、资源、资源模板和提示现在均可将图标作为附加元数据

#### 文档更新
- **README.md**: 添加 MCP 规范 2025-11-25 版本引用和基于日期的版本控制说明
- **study_guide.md**: 更新课程地图，在核心概念部分纳入 Tasks 和工具注释；更新文档时间戳

#### 规范符合性验证
- <strong>协议版本</strong>: 验证所有文档均引用当前 MCP 规范 2025-11-25
- <strong>架构一致性</strong>: 确认两层架构 (数据层 + 传输层) 文档准确性
- <strong>原语文档</strong>: 验证服务器原语 (资源、提示、工具) 以及客户端原语 (采样、征询、日志记录、根目录)
- <strong>传输机制</strong>: 验证 STDIO 和 Streamable HTTP 传输文档的准确性
- <strong>安全指南</strong>: 确认与当前 MCP 安全最佳实践文档保持一致

#### 文档中介绍的 MCP 2025-11-25 关键特性
- **OpenID Connect 发现**: 通过 OIDC 发现授权服务器
- **OAuth 客户端 ID 元数据文档**: 推荐的客户端注册机制
- **JSON Schema 2020-12**: MCP 架构定义的默认方言
- **SDK 分级体系**: 正式明确 SDK 功能支持与维护要求
- <strong>治理结构</strong>: 在 MCP 治理中正式确立工作组和兴趣组

### 安全文档重大更新 (02-Security/)

#### MCP 安全峰会研讨会 (Sherpa) 集成
- <strong>新增实践培训资源</strong>: 新增全面集成内容，涵盖 [MCP 安全峰会研讨会 (Sherpa)](https://azure-samples.github.io/sherpa/) 贯穿所有安全文档
- <strong>探险路线覆盖</strong>: 记录从大本营到顶峰的完整营地间路线
- **OWASP 一致性**: 所有安全指南现均映射到 OWASP MCP Azure 安全指南中的风险

#### 集成 OWASP MCP 十大风险
- <strong>新增章节</strong>: 在主安全 README 中添加包含 Azure 缓解措施的 OWASP MCP 十大安全风险表
- <strong>基于风险的文档</strong>: 更新 mcp-security-controls-2025.md，为每个安全领域添加 OWASP MCP 风险引用
- <strong>参考架构</strong>: 链接到 OWASP MCP Azure 安全指南中的参考架构和实施模式

#### 已更新的安全文件
- **README.md**: 添加 Sherpa 研讨会概述、探险路线表、OWASP MCP 十大风险摘要和实践培训章节
- **mcp-security-controls-2025.md**: 将标题更新为 2026 年 2 月，添加 OWASP 风险引用 (MCP01-MCP08)，修正规范版本不一致问题
- **mcp-security-best-practices-2025.md**: 添加 Sherpa 和 OWASP 资源章节，更新时间戳
- **mcp-best-practices.md**: 添加实践培训章节，包含 Sherpa 和 OWASP 链接
- **azure-content-safety-implementation.md**: 添加 OWASP MCP06 引用、Sherpa 营地 3 对应内容及附加资源章节

#### 新增资源链接
- [MCP 安全峰会研讨会 (Sherpa)](https://azure-samples.github.io/sherpa/)
- [OWASP MCP Azure 安全指南](https://microsoft.github.io/mcp-azure-security-guide/)
- [OWASP MCP 十大风险](https://owasp.org/www-project-mcp-top-10/)
- OWASP MCP 各项风险页面 (MCP01-MCP10)

### 全课程对齐 MCP 规范 2025-11-25

#### 模块 03 - 入门
- **SDK 文档**: 将 Go SDK 添加到官方 SDK 列表；更新所有 SDK 引用，使其符合 MCP 规范 2025-11-25
- <strong>传输说明</strong>: 更新 STDIO 和 HTTP Streaming 传输说明，明确引用规范

#### 模块 04 - 实践实现
- **SDK 更新**: 添加 Go SDK；更新 SDK 列表并注明规范版本
- <strong>授权规范</strong>: 将 MCP 授权规范链接更新为当前 2025-11-25 版本

#### 模块 05 - 高级主题
- <strong>新功能</strong>: 添加有关 MCP 规范 2025-11-25 新功能的说明 (Tasks、工具注释、URL 模式征询、根目录)
- <strong>安全资源</strong>: 在附加参考资料中添加 OWASP MCP 十大风险和 Sherpa 研讨会链接

#### 模块 06 - 社区贡献
- **SDK 列表**: 添加 Swift 和 Rust SDK；将规范链接更新为 2025-11-25 版本
- <strong>规范引用</strong>: 将 MCP 规范链接更新为直接指向规范的 URL

#### 模块 07 - 早期采用经验
- <strong>资源更新</strong>: 在附加资源中添加 MCP 规范 2025-11-25 链接和 OWASP MCP 十大风险

#### 模块 08 - 最佳实践
- <strong>规范版本</strong>: 将 MCP 规范引用更新为 2025-11-25 版本
- <strong>安全资源</strong>: 在附加参考资料中添加 OWASP MCP 十大风险和 Sherpa 研讨会

#### 模块 10 - 简化 AI 工作流
- <strong>徽章更新</strong>: 将 MCP 版本徽章从 SDK 版本 (1.9.3) 更改为规范版本 (2025-11-25)
- <strong>资源链接</strong>: 更新 MCP 规范链接；添加 OWASP MCP 十大风险

#### 模块 11 - MCP 服务器实践实验室
- <strong>规范引用</strong>: 将 MCP 规范链接更新为 2025-11-25 版本
- <strong>安全资源</strong>: 将 OWASP MCP 十大风险添加到官方资源

## 2025 年 12 月 18 日

### 安全文档更新 - MCP 规范 2025-11-25

#### MCP 安全最佳实践 (02-Security/mcp-best-practices.md) - 规范版本更新
- <strong>协议版本更新</strong>: 更新为引用最新的 MCP 规范 2025-11-25 (于 2025 年 11 月 25 日发布)
  - 将所有规范版本引用从 2025-06-18 更新为 2025-11-25
  - 将文档日期引用从 2025 年 8 月 18 日更新为 2025 年 12 月 18 日
  - 验证所有规范 URL 均指向当前文档
- <strong>内容验证</strong>: 根据最新标准全面验证安全最佳实践
  - **Microsoft 安全解决方案**: 验证 Prompt Shields 的当前术语和链接 (此前称为“越狱风险检测”)、Azure 内容安全、Microsoft Entra ID 和 Azure Key Vault
  - **OAuth 2.1 安全**: 确认与最新 OAuth 安全最佳实践保持一致
  - **OWASP 标准**: 验证 OWASP 大语言模型十大风险相关引用仍为最新
  - **Azure 服务**: 验证所有 Microsoft Azure 文档链接和最佳实践
- <strong>标准一致性</strong>: 确认所引用的所有安全标准均为最新版本
  - NIST AI 风险管理框架
  - ISO 27001:2022
  - OAuth 2.1 安全最佳实践
  - Azure 安全与合规框架
- <strong>实施资源</strong>: 验证所有实施指南链接和资源
  - Azure API Management 身份验证模式
  - Microsoft Entra ID 集成指南
  - Azure Key Vault 机密管理
  - DevSecOps 流水线和监控解决方案

### 文档质量保证
- <strong>规范符合性</strong>: 确保所有 MCP 强制性安全要求 (必须/不得) 均符合最新规范
- <strong>资源时效性</strong>: 验证所有指向 Microsoft 文档、安全标准和实施指南的外部链接
- <strong>最佳实践覆盖范围</strong>: 确认全面涵盖身份验证、授权、AI 特有威胁、供应链安全和企业模式

## 2025 年 10 月 6 日

### 扩展入门部分——高级服务器用法与简单身份验证

#### 高级服务器用法 (03-GettingStarted/10-advanced)
- <strong>新增章节</strong>: 介绍高级 MCP 服务器用法的全面指南，涵盖常规和底层服务器架构。
  - <strong>常规服务器与底层服务器</strong>: 针对两种方式提供 Python 和 TypeScript 的详细比较及代码示例。
  - <strong>基于处理程序的设计</strong>: 说明基于处理程序的工具/资源/管理提示，以构建可扩展且灵活的服务器实现。
  - <strong>实用模式</strong>: 介绍底层服务器模式在高级功能和架构方面的优势及实际应用场景。

#### 简单身份验证 (03-GettingStarted/11-simple-auth)
- <strong>新增章节</strong>: 在 MCP 服务器中实现简单身份验证的分步指南。
  - <strong>身份验证概念</strong>: 清晰说明身份验证与授权的区别，以及凭据处理。
  - <strong>基本身份验证实现</strong>: 基于中间件的身份验证模式，适用于 Python (Starlette) 和 TypeScript (Express)，并附有代码示例。
  - <strong>进阶到高级安全</strong>: 指导读者从简单身份验证入手，再进阶到 OAuth 2.1 和 RBAC，并提供高级安全模块参考。

这些新增内容提供实用的动手指导，帮助构建更健壮、安全且灵活的 MCP 服务器实现，并衔接基础概念与高级生产模式。

## 2025 年 9 月 29 日

### MCP 服务器数据库集成实验室 - 综合实践学习路径

#### 11-MCPServerHandsOnLabs - 全新完整数据库集成课程
- **完整的 13 个实验室学习路径**: 新增全面的实践课程，指导构建集成 PostgreSQL 数据库的生产就绪型 MCP 服务器
  - <strong>真实世界实现</strong>: 展示企业级模式的 Zava Retail 分析用例
  - <strong>结构化学习进阶</strong>:
    - **实验室 00-03：基础** - 简介、核心架构、安全与多租户、环境设置
    - **实验室 04-06：构建 MCP 服务器** - 数据库设计与架构、MCP 服务器实现、工具开发  
    - **实验室 07-09：高级功能** - 语义搜索集成、测试与调试、VS Code 集成
    - **实验室 10-12：生产与最佳实践** - 部署策略、监控与可观测性、最佳实践与优化
  - <strong>企业级技术</strong>: FastMCP 框架、带有 pgvector 的 PostgreSQL、Azure OpenAI 嵌入、Azure Container Apps、Application Insights
  - <strong>高级功能</strong>: 行级安全 (RLS)、语义搜索、多租户数据访问、向量嵌入、实时监控

#### 术语标准化 - 将模块改为实验室
- <strong>全面更新文档</strong>: 系统地更新 11-MCPServerHandsOnLabs 中的所有 README 文件，将“Module”术语改为“Lab”
  - <strong>章节标题</strong>: 将全部 13 个实验室中的“What This Module Covers”更新为“What This Lab Covers”
  - <strong>内容描述</strong>: 在整个文档中将“This module provides...”改为“This lab provides...”
  - <strong>学习目标</strong>: 将“By the end of this module...”更新为“By the end of this lab...” 
  - <strong>导航链接</strong>: 在交叉引用和导航中，将所有“Module XX:”改为“Lab XX:”
  - <strong>完成进度跟踪</strong>: 将“After completing this module...”更新为“After completing this lab...”
  - <strong>保留技术引用</strong>: 保留配置文件中的 Python 模块引用 (例如， `"module": "mcp_server.main"`)

#### 增强学习指南 (study_guide.md)
- <strong>可视化课程地图</strong>: 新增“11. Database Integration Labs”章节，以全面的实验室结构图进行展示
- <strong>仓库结构</strong>: 将主要章节从十个增至十一个，并详细介绍 11-MCPServerHandsOnLabs
- <strong>学习路径指南</strong>: 增强导航说明，涵盖第 00-11 节
- <strong>技术覆盖范围</strong>: 添加 FastMCP、PostgreSQL 和 Azure 服务集成详情
- <strong>学习成果</strong>: 强调生产就绪型服务器开发、数据库集成模式和企业安全

#### 主 README 结构增强
- <strong>基于实验室的术语</strong>: 更新 11-MCPServerHandsOnLabs 中的主 README.md，统一采用“Lab”结构
- <strong>学习路径组织</strong>: 从基础概念到高级实现，再到生产部署，提供清晰的进阶路径
- <strong>注重真实应用</strong>: 强调结合企业级模式与技术开展实践学习

### 文档质量与一致性改进
- <strong>强调动手学习</strong>: 在整个文档中进一步强化以实验室为基础的实践方式
- <strong>聚焦企业模式</strong>: 突出生产就绪型实现和企业安全考量
- <strong>技术集成</strong>: 全面涵盖现代 Azure 服务和 AI 集成模式
- <strong>学习进阶</strong>: 从基本概念到生产部署，提供清晰、结构化的路径

## 2025 年 9 月 26 日

### 案例研究增强 - GitHub MCP Registry 集成

#### 案例研究 (09-CaseStudy/) - 聚焦生态系统发展
- **README.md**: 大幅扩展，新增全面的 GitHub MCP Registry 案例研究
  - **GitHub MCP Registry 案例研究**: 新增全面案例研究，分析 GitHub 于 2025 年 9 月推出 MCP Registry
    - <strong>问题分析</strong>: 详细分析 MCP 服务器发现和部署面临的碎片化挑战
    - <strong>解决方案架构</strong>: GitHub 的集中式注册表方案，支持一键安装到 VS Code
    - <strong>业务影响</strong>: 开发者入职效率和生产力的可衡量提升
    - <strong>战略价值</strong>: 聚焦模块化智能体部署和跨工具互操作性
    - <strong>生态系统发展</strong>: 定位为智能体集成的基础平台
  - <strong>增强案例研究结构</strong>: 以一致的格式更新全部七个案例研究，并提供全面描述
    - Azure AI Travel Agents：强调多智能体编排
    - Azure DevOps 集成：聚焦工作流自动化
    - 实时文档检索：Python 控制台客户端实现
    - 交互式学习计划生成器：Chainlit 对话式 Web 应用
    - In-Editor Documentation: VS Code and GitHub Copilot integration
    - Azure API Management: Enterprise API integration patterns
    - GitHub MCP Registry: Ecosystem development and community platform
  - <strong>全面总结</strong>: 重写了总结部分，重点介绍涵盖多个 MCP 实施维度的七个案例研究
    - 企业集成、多智能体编排、开发者效率
    - 生态系统开发、教育应用分类
    - 深入探讨架构模式、实施策略和最佳实践
    - 强调 MCP 是成熟且可用于生产环境的协议

#### 学习指南更新 (study_guide.md)
- <strong>可视化课程地图</strong>: 更新思维导图，在案例研究部分加入 GitHub MCP Registry
- <strong>案例研究说明</strong>: 从通用描述扩展为七个综合案例研究的详细介绍
- <strong>仓库结构</strong>: 更新第 10 节，展示全面的案例研究内容和具体实施细节
- <strong>变更日志集成</strong>: 添加 2025 年 9 月 26 日条目，记录 GitHub MCP Registry 的加入及案例研究的增强
- <strong>日期更新</strong>: 更新页脚时间戳以反映最新修订 (2025 年 9 月 26 日)

### 文档质量改进
- <strong>增强一致性</strong>: 统一全部七个案例的格式和结构
- <strong>全面覆盖</strong>: 案例研究现已涵盖企业、开发者效率和生态系统开发场景
- <strong>战略定位</strong>: 进一步强调 MCP 是部署智能体系统的基础平台
- <strong>资源集成</strong>: 更新其他资源，加入 GitHub MCP Registry 链接

## 2025 年 9 月 15 日

### 扩展高级主题——自定义传输与上下文工程

#### MCP 自定义传输 (05-AdvancedTopics/mcp-transport/) - 全新高级实施指南
- **README.md**: 自定义 MCP 传输机制的完整实施指南
  - **Azure Event Grid 传输**: 全面的无服务器、事件驱动传输实现
    - C#、TypeScript 和 Python 示例，并集成 Azure Functions
    - 适用于可扩展 MCP 解决方案的事件驱动架构模式
    - Webhook 接收器和基于推送的消息处理
  - **Azure Event Hubs 传输**: 高吞吐量流式传输实现
    - 适用于低延迟场景的实时流式处理能力
    - 分区策略和检查点管理
    - 消息批处理和性能优化
  - <strong>企业集成模式</strong>: 可用于生产环境的架构示例
    - 通过多个 Azure Functions 实现分布式 MCP 处理
    - 结合多种传输类型的混合传输架构
    - 消息持久性、可靠性和错误处理策略
  - <strong>安全与监控</strong>: Azure Key Vault 集成和可观测性模式
    - 托管标识身份验证和最小权限访问
    - Application Insights 遥测和性能监控
    - 断路器和容错模式
  - <strong>测试框架</strong>: 自定义传输的全面测试策略
    - 使用测试替身和模拟框架进行单元测试
    - 使用 Azure Test Containers 进行集成测试
    - 性能和负载测试注意事项

#### 上下文工程 (05-AdvancedTopics/mcp-contextengineering/) - 新兴的 AI 学科
- **README.md**: 全面探讨作为新兴领域的上下文工程
  - <strong>核心原则</strong>: 完整的上下文共享、行动决策感知和上下文窗口管理
  - **与 MCP 协议的契合**: MCP 设计如何应对上下文工程挑战
    - 上下文窗口限制和渐进式加载策略
    - 相关性判定和动态上下文检索
    - 多模态上下文处理和安全注意事项
  - <strong>实施方法</strong>: 单线程与多智能体架构
    - 上下文分块和优先级排序技术
    - 渐进式上下文加载和压缩策略
    - 分层上下文方法和检索优化
  - <strong>度量框架</strong>: 用于评估上下文效果的新兴指标
    - 输入效率、性能、质量和用户体验方面的考量
    - 上下文优化的实验方法
    - 故障分析和改进方法

#### 课程导航更新 (README.md)
- <strong>增强模块结构</strong>: 更新课程表，纳入新的高级主题
  - 新增上下文工程 (5.14) 和自定义传输 (5.15) 条目
  - 所有模块均采用一致的格式和导航链接
  - 更新说明以反映当前内容范围

### 目录结构改进
- <strong>命名标准化</strong>: 将“mcp transport”重命名为“mcp-transport”，以与其他高级主题文件夹保持一致
- <strong>内容组织</strong>: 所有 05-AdvancedTopics 文件夹现已遵循统一的命名模式 (mcp-[topic])

### 文档质量提升
- **与 MCP 规范保持一致**: 所有新增内容均引用当前的 MCP Specification 2025-06-18
- <strong>多语言示例</strong>: 全面的代码示例，涵盖 C#、TypeScript 和 Python
- <strong>企业侧重点</strong>: 全程提供可用于生产环境的模式和 Azure 云集成
- <strong>可视化文档</strong>: 使用 Mermaid 图表展示架构和流程

## 2025 年 8 月 18 日

### 文档全面更新——符合 MCP 2025-06-18 标准

#### MCP 安全最佳实践 (02-Security/) - 全面现代化改版
- **MCP-SECURITY-BEST-PRACTICES-2025.md**: 全面重写，使其符合 MCP Specification 2025-06-18
  - <strong>强制性要求</strong>: 新增明确的 MUST/和 MUST NOT 要求，源自官方规范并配有清晰的视觉标识
  - **12 项核心安全实践**: 从 15 项清单重组为全面的安全领域
    - 令牌安全与身份验证，集成外部身份提供商
    - 会话管理与传输安全，包含密码学要求
    - AI 专属威胁防护，集成 Microsoft Prompt Shields
    - 访问控制与权限，遵循最小权限原则
    - 内容安全与监控，集成 Azure Content Safety
    - 供应链安全，全面验证各组件
    - OAuth 安全与混淆代理防护，采用 PKCE 实现
    - 事件响应与恢复，具备自动化能力
    - 合规与治理，与监管要求保持一致
    - 高级安全控制，采用零信任架构
    - Microsoft 安全生态系统集成，提供全面解决方案
    - 持续演进的安全实践，采用适应性措施
  - **Microsoft 安全解决方案**: 增强了 Prompt Shields、Azure Content Safety、Entra ID 和 GitHub Advanced Security 的集成指南
  - <strong>实施资源</strong>: 按官方 MCP 文档、Microsoft 安全解决方案、安全标准和实施指南对综合资源链接进行分类

#### 高级安全控制 (02-Security/) - 企业级实施
- **MCP-SECURITY-CONTROLS-2025.md**: 全面改版，采用企业级安全框架
  - **9 个全面的安全领域**: 从基础控制扩展为详细的企业级框架
    - 高级身份验证与授权，集成 Microsoft Entra ID
    - 令牌安全与防透传控制，包含全面验证
    - 会话安全控制，防止会话劫持
    - AI 专属安全控制，防止提示注入和工具投毒
    - 混淆代理攻击防护，保障 OAuth 代理安全
    - 工具执行安全，采用沙盒和隔离机制
    - 供应链安全控制，验证依赖项
    - 监控与检测控制，集成 SIEM
    - 事件响应与恢复，具备自动化能力
  - <strong>实施示例</strong>: 新增详细的 YAML 配置块和代码示例
  - **Microsoft 解决方案集成**: 全面涵盖 Azure 安全服务、GitHub Advanced Security 和企业身份管理

#### 高级主题安全 (05-AdvancedTopics/mcp-security/) - 可用于生产环境的实施方案
- **README.md**: 全面重写，面向企业安全实施
  - <strong>与当前规范保持一致</strong>: 更新至 MCP Specification 2025-06-18，并纳入强制性安全要求
  - <strong>增强身份验证</strong>: 集成 Microsoft Entra ID，并提供全面的 .NET 和 Java Spring Security 示例
  - **AI 安全集成**: 实施 Microsoft Prompt Shields 和 Azure Content Safety，并提供详细的 Python 示例
  - <strong>高级威胁缓解</strong>: 全面的实施示例涵盖
    - 使用 PKCE 和用户同意验证防止混淆代理攻击
    - 通过受众验证和安全令牌管理防止令牌透传
    - 通过密码学绑定和行为分析防止会话劫持
  - <strong>企业安全集成</strong>: Azure Application Insights 监控、威胁检测管道和供应链安全
  - <strong>实施检查清单</strong>: 明确区分强制性与建议性的安全控制，并说明 Microsoft 安全生态系统的优势

### 文档质量与标准一致性
- <strong>规范引用</strong>: 将所有引用更新为当前的 MCP Specification 2025-06-18
- **Microsoft 安全生态系统**: 增强所有安全文档中的集成指南
- <strong>实用实施</strong>: 新增 .NET、Java 和 Python 的详细代码示例及企业级模式
- <strong>资源组织</strong>: 全面分类整理官方文档、安全标准和实施指南
- <strong>视觉标识</strong>: 清楚标注强制性要求与建议实践


#### 核心概念 (01-CoreConcepts/) - 全面现代化改版
- <strong>协议版本更新</strong>: 更新为引用当前的 MCP Specification 2025-06-18，并采用基于日期的版本号 (YYYY-MM-DD 格式)
- <strong>架构优化</strong>: 增强对 Hosts、Clients 和 Servers 的说明，以反映当前 MCP 架构模式
  - 明确将 Hosts 定义为可协调多个 MCP 客户端连接的 AI 应用
  - 将 Clients 描述为维护一对一服务器关系的协议连接器
  - 补充 Servers 的本地与远程部署场景
- <strong>原语重组</strong>: 全面改版服务器端和客户端原语
  - 服务器端原语：Resources (数据源)、Prompts (模板)、Tools (可执行函数) 并附有详细说明和示例
  - 客户端原语：Sampling (LLM 补全)、Elicitation (用户输入)、Logging (调试/监控)
  - 更新内容，涵盖当前的发现 (`*/list`)、检索 (`*/get`)和执行 (`*/call`) 方法模式
- <strong>协议架构</strong>: 引入双层架构模型
  - 数据层：基于 JSON-RPC 2.0，支持生命周期管理和原语
  - 传输层：STDIO (本地) 和支持 SSE 的 Streamable HTTP (远程) 传输机制
- <strong>安全框架</strong>: 全面的安全原则，包括明确的用户同意、数据隐私保护、工具执行安全和传输层安全
- <strong>通信模式</strong>: 更新协议消息，以展示初始化、发现、执行和通知流程
- <strong>代码示例</strong>: 更新多语言示例 (.NET、Java、Python、JavaScript) 以体现当前 MCP SDK 模式

#### 安全 (02-Security/) - 全面安全改版  
- <strong>标准一致性</strong>: 全面符合 MCP Specification 2025-06-18 的安全要求
- <strong>身份验证演进</strong>: 记录从自定义 OAuth 服务器到委托外部身份提供商的演进 (Microsoft Entra ID)
- **AI 专属威胁分析**: 增强对现代 AI 攻击向量的覆盖
  - 提供详细的提示注入攻击场景和真实案例
  - 工具投毒机制和“rug pull”（诱骗替换）攻击模式
  - 上下文窗口投毒和模型混淆攻击
- **Microsoft AI 安全解决方案**: 全面涵盖 Microsoft 安全生态系统
  - AI Prompt Shields，支持高级检测、重点标示和分隔符技术
  - Azure Content Safety 集成模式
  - 使用 GitHub Advanced Security 保护供应链
- <strong>高级威胁缓解</strong>: 详细的安全控制，涵盖
  - MCP 专属攻击场景下的会话劫持，以及对会话 ID 的密码学要求
  - MCP 代理场景中的混淆代理问题，以及明确的同意要求
  - 令牌透传漏洞及强制验证控制
- <strong>供应链安全</strong>: 扩展 AI 供应链覆盖范围，包括基础模型、嵌入服务、上下文提供程序和第三方 API
- <strong>基础安全</strong>: 增强与企业安全模式的集成，包括零信任架构和 Microsoft 安全生态系统
- <strong>资源组织</strong>: 按类型对全面的资源链接进行分类 (官方文档、标准、研究、Microsoft 解决方案、实施指南)

### 文档质量改进
- <strong>结构化学习目标</strong>: 强化学习目标，明确具体且可执行的成果 
- <strong>交叉引用</strong>: 新增相关安全主题与核心概念主题之间的链接
- <strong>最新信息</strong>: 更新所有日期引用和规范链接，使其符合当前标准
- <strong>实施指南</strong>: 在两个部分中加入具体且可执行的实施指南

## 2025 年 7 月 16 日

### README 和导航改进
- 全面重新设计 README.md 中的课程导航
- 将 `<details>` 标签替换为更易访问的表格格式
- 在新的“alternative_layouts”文件夹中创建替代布局选项
- 新增卡片式、标签页式和手风琴式导航示例
- 更新仓库结构部分，纳入所有最新文件
- 增强“如何使用本课程”部分，提供清晰建议
- 更新 MCP 规范链接，使其指向正确 URL
- 新增上下文工程部分 (5.14) 至课程结构中

### 学习指南更新
- 全面修订学习指南，使其与当前仓库结构保持一致
- 新增 MCP 客户端与工具以及热门 MCP 服务器章节
- 更新可视化课程地图，准确呈现所有主题
- 扩充高级主题说明，涵盖所有专业领域
- 更新案例研究部分，使其与实际示例相符
- 新增本综合变更日志

### 社区贡献 (06-CommunityContributions/)
- 新增有关图像生成 MCP 服务器的详细信息
- 新增使用 VSCode 中的 Claude 的全面章节
- 新增 Cline 终端客户端的设置和使用说明
- 更新 MCP 客户端部分，纳入所有热门客户端选项
- 改进贡献示例，提供更准确的代码示例

### 高级主题 (05-AdvancedTopics/)
- 整理所有专业主题文件夹，统一命名方式
- 新增上下文工程材料和示例
- 新增 Foundry 智能体集成文档
- 增强 Entra ID 安全集成文档

## 2025 年 6 月 11 日

### 初始创建
- 发布了 MCP for Beginners 课程的第一个版本
- 为全部 10 个主要部分创建了基本结构
- 添加了用于导航的可视化课程地图
- 添加了多种编程语言的初始示例项目

### 入门 (03-GettingStarted/)
- 创建了首个服务器实现示例
- 添加了客户端开发指南
- 包含 LLM 客户端集成说明
- 添加了 VS Code 集成文档
- 实现了服务器发送事件 (SSE) 服务器示例

### 核心概念 (01-CoreConcepts/)
- 详细说明了客户端-服务器架构
- 创建了关键协议组件的文档
- 记录了 MCP 中的消息传递模式

## 2025 年 5 月 23 日

### 仓库结构
- 使用基本文件夹结构初始化了仓库
- 为每个主要部分创建了 README 文件
- 搭建了翻译基础设施
- 添加了图像资源和示意图

### 文档
- 创建了介绍课程概况的初始 README.md
- 添加了 CODE_OF_CONDUCT.md 和 SECURITY.md
- 编写了 SUPPORT.md，提供获取帮助的指南
- 创建了初步的学习指南结构

## 2025 年 4 月 15 日

### 规划与框架
- 对 MCP for Beginners 课程进行了初步规划
- 明确了学习目标和目标受众
- 概述了课程的 10 个部分
- 为示例和案例研究制定了概念框架
- 为关键概念创建了初始原型示例

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免责声明**：
本文件由 AI 翻译服务 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻译完成。尽管我们力求准确，但请注意，自动翻译可能包含错误或不准确之处。原始语言版文件应视为权威来源。对于重要信息，建议使用专业人工翻译。我们对因使用本翻译而产生的任何误解或误释不承担责任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->