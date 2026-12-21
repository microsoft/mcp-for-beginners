# 生产差距简报：实施报告

本课程针对 [MCP 规范 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**报告日期:** 2026-12-05.
**简报:** 《MCP 入门：当前课程在生产实践方面的不足》，
已根据 `063e064` 稳定修订版 2026-07-28 进行了审查。
**分支基准:** `063e06425d9eebc2074ab2c85810ecd13ea32140`.
**范围:** 模块 00–12 中的英文源文件、根目录文档和 CI。未编辑
`translations/` 或 `translated_images/` 下的任何文件。

> [!NOTE]
> 本报告取代了
> [2026-07-28 迁移清单](mcp-2026-07-28-migration.md) 中两者
> 不一致之处的未解决差距陈述。该清单保持原样，作为带日期的审计历史记录。

## 如何阅读结果

**缺失的客户端/服务器门槛现已实现.** 计划核对
于 12 月 5 日发现，原门槛只测试了服务器。后续工作
补充了所有 32 个必需的上游客户端场景，以及一个负向客户端，并保留了
相应证据。根据以下教学/夹具
标准，矩阵中的 36 行均为 OK；这并不代表已获生产就绪认证。五个规范
服务器故障已修复； **其余 29 项仍明确列为
课程范围内未实现**.

- <strong>已测试</strong> 表示有已检入的测试覆盖该行为，并且该测试在以下
  环境中通过。
- <strong>已讲授</strong> 表示课程讲解了相关规则，但课程示例没有可
  执行的实现接口。文中说明了原因。
- <strong>未验证</strong> 表示未运行该检查，并说明了原因。
- 差距矩阵中的 OK 状态表示已执行简报建议的操作，且相应夹具或测试
  已通过。这并不能证明课程中的每个
  实现都符合要求。

## 环境

| 工具 | 使用的版本 | 仓库目标版本 |
| --- | --- | --- |
| Python | 3.13.14 | 3.13.17 (构建机器上不可用；未验证确切补丁版本) |
| `mcp` (Python SDK) | 2.3.0 | 2.3.0 |
| pytest | 9.2.0 | 9.2.0 |
| Node.js | 26.14.0 | 26.14.0 |
| .NET SDK | 10.0.404 | 10.0.404 |
| `ModelContextProtocol` (C#) | 2.4.1 | 2.4.1 |
| Java (Temurin) / Maven | 25.0.5.1 / 3.9.11 | 25.0.5.1+2 |
| Rust (`rustc`, `cargo`) / `rmcp` | 1.100.1 / 3.12.1 | 1.100.1 / 3.12.1 |
| 上游一致性 | `@modelcontextprotocol/conformance@0.2.0-alpha.12` 位于 `c37eec8` | 请参阅 [一致性固定版本](#open-decisions-and-defaults) |

所有本地运行均在 Windows 11 上完成。软件包还原使用了内部镜像，因此
公共 npm 或 PyPI 还原未验证。

上述本地环境不同于
[观察到的 GitHub Actions 运行](#observed-github-actions)。这些
[带日期的远程观察](../03-GettingStarted/20-migrate-legacy-peer/remote-observations/README.md)
使用了同一个 Python 客户端，未提供凭据，也未调用工具。

## 第 10 节复现

| 命令 | 结果 |
| --- | --- |
| `python ./03-GettingStarted/17-stateless-core/test_protocol.py -- python ./03-GettingStarted/17-stateless-core/solution/python/server.py` | 5 项测试通过，包括 localhost/127.0.0.1 Origin 接受测试和外部 Origin 拒绝测试 |
| `python ./03-GettingStarted/18-multi-round-trip/test_protocol.py -- python ./03-GettingStarted/18-multi-round-trip/solution/python/server.py` | 5 项测试通过 |
| `python -m pytest -q -p no:cacheprovider ./03-GettingStarted/samples/python/test_calculator.py ./03-GettingStarted/tests/python/test_mrtr.py` | 8 项通过 |
| `python -m pytest -q -p no:cacheprovider ./03-GettingStarted/tests/python/test_protocol.py` | 18 项通过 |
| `python -m pytest -q -p no:cacheprovider ./06-CommunityContributions/samples/python/test_csv_server.py` | 6 项通过 |

五条命令均于 12 月 5 日在远程观察变更后重新运行。
回环 Origin 变更后，重新运行了 3.17 协议测试和两次上游
服务器运行：课程服务器有 29 项已知、0 项意外和 0 项过时的
基线检查；参考夹具在没有基线的情况下通过全部 37 个必需场景
。扩展迁移套件另行通过了 **25 项测试，
21 个子测试**; ；其五项观察测试仅使用回环连接或冻结帧。

3.18 HTTP 就绪探测在首次冷启动时不再超时。修复
已包含在 [`readiness.py`](../../../03-GettingStarted/18-multi-round-trip/readiness.py);
且未弱化任何断言。

### 示例 CI 和语言套件

示例运行器为 [`samples_ci.py`](../../../.github/scripts/samples_ci.py)，由
驱动 [`samples.json`](../../../.github/samples.json)。其自身单元测试通过 (55 项通过，
包括远程捕获发生变化时选择离线迁移套件).
这些是各套件的结果，不代表整个课程的通过率。

| 生态系统 | 结果 | 未运行及原因 |
| --- | --- | --- |
| npm (TypeScript) | 通过 | 无 |
| pip (Python) | 通过 | `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit` 未验证 (需要 AI Toolkit 主机)。模块 05 的套件命令通过 (33 项通过)，但由于镜像滞后，CI 安装未验证 `openai==3.61.0`，原因是上游 Dependabot 固定版本 |
| NuGet (.NET) | 通过 | 无 |
| Maven (Java) | 通过 | 无 |
| Cargo (Rust) | 通过 | `03-llm-client` 且 `06-http-streaming` HTTP 服务器需要 C 编译器来 `ring`/`aws-lc-sys`；本机未验证 |
| 上游一致性 | 后续本地运行：32 个必需客户端场景通过 (402 项检查)；37 个必需的夹具服务器场景通过；两个负向控制均按预期失败；规范服务器有 29 项已知、0 项意外、0 项过时故障 | 更早的 GitHub Actions 运行于 `def2bac38` 仅覆盖服务器和 34 项规范故障；不能证明后续工作的情况 |

直接运行 `pytest` 时 `05-AdvancedTopics` 过去会递归收集实验文件夹
，导致 `client.py` 和 `server.py` 名称冲突。
[`05-AdvancedTopics/pytest.ini`](../../../05-AdvancedTopics/pytest.ini) 现已将其限制
为模块套件，与 CI 命令一致。实验目录仍保留各自的
`unittest` 命令。

### 观察到的 GitHub Actions

该 [一致性运行](https://github.com/microsoft/mcp-for-beginners/actions/runs/47464520711)
已于 **2026-12-05 01:58:02 UTC** 针对
`def2bac38bfe60a1c4e59e6d28f708eaef134846`成功完成。其日志显示：

- 规范服务器：34 项列入基线的已知故障，0 项意外故障，0 项过时故障。
- 夹具服务器：必需检查均未失败。
- 负向夹具：恰好在三个预期版本检查处以退出码 1 结束。

该 [示例 CI 运行](https://github.com/microsoft/mcp-for-beginners/actions/runs/47464520813)
针对同一修订版已于 **2026-12-05 02:08:12 UTC**:
全部 **58 个作业** 均已成功 (包括选择结果和 57 个示例作业)。其中包括
TypeScript 身份验证测试、线缆驱动程序、Python/.NET 合约和 Java/Rust 套件。
工作流运行于 `ubuntu-24.04`；五个课程 3.20 语言作业（包括
新增的离线远程观察测试）均已通过。这些是工作流作业
结果，不代表整个课程的测试用例通过率。

这些运行取代了 `da9ffd081`处更早的证据，包括报告中
原先关于待完成 Linux 验证的说明。它们仅证明所述修订版的情况；
排队中的作业或更早修订版的通过，都不能证明更新的提交也通过。

### 一致性后续工作，12 月 5 日

新增的 [客户端门槛](../.github/conformance/README.md#sdk-client-and-negative-client)
没有故障基线。所有 32 个必需场景均已通过，包括
颁发方负向案例、范围升级、元数据、标头镜像和 MRTR。
另有七个信息性场景明确标为此
驱动程序不支持，并分别保留其上游失败记录。

缺少元数据的客户端仅在
`request-metadata:sep-2575-client-populates-meta`时失败。七项运行器测试覆盖了
结果缺失、意外通过和错误失败。两项真实网关测试
覆盖已修复的订阅流和身份元数据。所有五条 §10
命令在变更后仍保留其记录的通过数量。

规范基线从 34 项缩减到 29 项，原因是修复了缓冲的侦听
响应、添加了副本版本元数据，并允许 3.17 HTTP 语言端口使用
仅限回环的 Origin。
每个剩余项均标记为 `not implemented in lesson scope`；
双工具篮子示例未暴露这些上游夹具功能。
另外，完整参考夹具在没有基线的情况下通过了全部 37 个必需服务器场景
。该夹具结果并不能证明课程示例合格。

固定版本的 `json-schema-ref-no-deref` 客户端模拟程序要求明确
选择较旧的生命周期。其通过证明的是安全 `$ref` 处理能力，而非对 7 月线缆
协议的支持。驱动程序会将此例外与其他线缆协议证据一并记录。

## 已更新的差距矩阵

每行保留简报中对相应领域的表述。简报中的行号对应
已审计的提交。

| 规范领域 | 之前 | 现在 | 证据 | 剩余问题或阻碍 |
| --- | --- | --- | --- | --- |
| 现代请求封装与版本错误 | OK | OK | 已注释的封装见于 [首个服务器](../03-GettingStarted/01-first-server/README.md); [`test_protocol.py`](../../../03-GettingStarted/17-stateless-core/test_protocol.py) 检查 `-32022` 使用 `supported`/`requested` | 无 |
| 客户端是否必须先发现？ | 不正确 | OK | [检查器](../03-GettingStarted/13-mcp-inspector/README.md) 现已说明“此客户端会先发现”，并展示两个有效的首个请求； [`test_transcript.py`](../../../03-GettingStarted/17-stateless-core/test_transcript.py) 发送 `tools/list` 作为五种语言中的首个现代请求 | 无 |
| 身份字段与身份验证 | 不一致 | OK | [安全](../02-Security/README.md) 和 [核心概念](../01-CoreConcepts/README.md) 意见一致：身份是 SHOULD，也是示例中的惯例。 [`test_gateway.py`](../../../05-AdvancedTopics/mcp-gateway-policy/solution/python/test_gateway.py) `test_identity_comes_from_token_not_client_info_or_headers` | 无 |
| Stdio 兼容性与回退 | 浅显 | OK | 冻结的对等端位于 [课程 3.20](../03-GettingStarted/20-migrate-legacy-peer/README.md); [`test_migration.py`](../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/test_migration.py) (25 项测试，包括远程观察防护措施) 以及 TypeScript、C#、Rust 和 Java 端口。权限错误与回退分别处理 | 远程观察不能证明托管环境支持 7 月版本 |
| 未采用会话；由服务器签发的句柄 | OK | OK | “申领票据”措辞见于 [3.17](../03-GettingStarted/17-stateless-core/README.md)；调用方 A 的句柄被拒绝用于调用方 B，见于 [`test_advanced.py`](../../../05-AdvancedTopics/tests/test_advanced.py) | 无 |
| 必需的 HTTP 标头与过时的 GET | OK | OK | 复用的负向标头案例见于 [`test_gateway.py`](../../../05-AdvancedTopics/mcp-gateway-policy/solution/python/test_gateway.py)，包括 `test_tools_list_without_mcp_name_passes` | 无 |
| 自定义参数镜像与网关策略 | 浅显 | OK | [网关实验](../05-AdvancedTopics/mcp-gateway-policy/README.md)：带注释的非机密 `region`、有效的/无效注释、正文不匹配；Python (44 项测试) 和 [TypeScript](../../../05-AdvancedTopics/mcp-gateway-policy/solution/typescript/test/gateway.test.ts) (27) | 可选 APIM 策略未应用于实时网关 (未验证；无付费资源) |
| SSE 响应丢失、重试 | 浅显 | OK | 网关丢弃响应测试 (新的请求 ID 不会重复写入); [`test_subscriptions.py`](../../../03-GettingStarted/19-subscriptions/solution/python/test_subscriptions.py); [实时跟踪记录](../../../05-AdvancedTopics/mcp-realtimestreaming/traces/test_traces.py) | 实时跟踪记录使用内存传输 |
| 订阅与请求通知 | 浅显 | OK | [课程 3.19](../03-GettingStarted/19-subscriptions/README.md)：确认、筛选、订阅 ID、断开并重新侦听， `test_graceful_close_then_relisten_and_refetch`; [线缆记录器](../../../03-GettingStarted/19-subscriptions/solution/python/wire_recorder.py) | 仅限 Python |
| 缓存字段与稳定的工具顺序 | OK | OK | 3.17 检查； [`test_tool_design.py`](../../../08-BestPractices/tool-design/solution/python/test_tool_design.py) | 无 |
| 私有缓存、分页、提示缓存经济效益 | 浅显 | OK | [缓存实验](../04-PracticalImplementation/caching/README.md); [`test_caching.py`](../../../04-PracticalImplementation/samples/python/tests/test_caching.py) (13：冷/热/过期计数、不同游标、调用方切换、一次 `listChanged` 失效；MRTR 从不缓存；单独测量提示前缀稳定性); [TypeScript 端口](../../../04-PracticalImplementation/caching/typescript/test/cache.test.ts) (8) | 提示前缀稳定性按字节测量，而非按提供商缓存命中次数测量 |
| 资源和保留错误 | 正常 | 正常 | 错误速查表见 [2026-07-28 指南](../01-CoreConcepts/mcp-2026-07-28.md) 涵盖 `-32021`，旧服务器 `-32002` 和保留范围 | 无 |
| 已移除的方法和已弃用的 Logging | 正常 | 正常 | 参考卡片上的日志级别说明； `ping` 和 `logging/setLevel` 返回 `404` 带有 `-32601` 在 [`test_advanced.py`](../../../05-AdvancedTopics/tests/test_advanced.py) | 无 |
| MCP 跳转上的跟踪传播 | 浅层 | 正常 | W3C `traceparent`/`tracestate`/`baggage` 网关测试中的断言；两个进程间的关联跟踪位于 [`test_two_replicas.py`](../../../11-MCPServerHandsOnLabs/10-Deployment/two-replicas/solution/python/test_two_replicas.py) | 未运行导出器后端 |
| MRTR 和 `resultType` | 正常 | 正常 | [`test_result_type.py`](../../../03-GettingStarted/18-multi-round-trip/solution/python/test_result_type.py) 拒绝未知值，并将“缺省表示完整”限定于较早的对等端 | 无 |
| URL 模式引导 | 浅层 | 正常 | [`test_url_mode.py`](../../../03-GettingStarted/18-multi-round-trip/solution/python/test_url_mode.py) (22)：精确目标、同意、不预取、帧中不包含机密信息、针对结果重试、不 `elicitation/complete`；Java 一致性 [`UrlClientTest`](../../../03-GettingStarted/18-multi-round-trip/solution/java/src/test/java/com/microsoft/mcp/sample/mrtr/UrlClientTest.java) | 不会启动浏览器；目标是一个环回测试夹具 |
| Roots/Sampling 作为兼容性概念 | 正常 | 正常 | [3.14](../03-GettingStarted/14-sampling/README.md) 保留其 URL 和重定向； [5.4](../05-AdvancedTopics/mcp-root-contexts/README.md) 优先使用显式参数； [5.6](../05-AdvancedTopics/mcp-sampling/README.md) 是“直接调用模型” | 无 |
| 通用扩展协商 | 浅层 | 正常 | 在 [`test_tasks.py`](../../../05-AdvancedTopics/mcp-tasks/solution/python/test_tasks.py) 中对有无扩展使用相同请求 [`test_events.py`](../../../05-AdvancedTopics/mcp-beta-extensions/solution/python/test_events.py)；EMA 不支持时的回退方案 | 无 |
| 扩展发布策略 | 已过时 | 正常 | Experimental、Beta 和 Stable，以及软件包、线协议和主机支持，见 [2026-07-28 指南](../01-CoreConcepts/mcp-2026-07-28.md) | 无 |
| 异步任务 | 浅层 | 正常 | [Tasks 实验](../05-AdvancedTopics/mcp-tasks/README.md)：选择加入、立即执行与任务、重启、带抖动的轮询、 `tasks/update`、终态结果、取消意图、错误调用方；Python (21 项测试) 和 C# [`SelfTest.cs`](../../../05-AdvancedTopics/mcp-tasks/solution/csharp/SelfTest.cs) | Tasks 规范固定于 `ext-tasks@cc9aaac`；没有 TypeScript 或 Rust Tasks 实验 |
| MCP Apps | 正常 | 正常 | 不带 UI 的主机对比见 [3.15](../03-GettingStarted/15-mcp-apps/README.md) | 无 |
| 企业托管身份验证和 M2M 扩展 | 缺失 | 正常 | [企业选修内容](../05-AdvancedTopics/mcp-enterprise-auth/README.md)：七个 HTTP 记录，Python (33 项测试) 和 TypeScript (13)；三种不同的受众、拒绝错误受众以及不支持时的回退方案 | 仅本地颁发者：真实的 Entra 和 Okta、SAML 断言以及测试夹具的 `server/discover` 均未验证 |
| Skills、Server Cards、Events | 缺失 | 正常 | [对比页面](../06-CommunityContributions/discover-vs-trust/extensions-comparison.md) 包含阶段和日期；一个范围受限的选修内容位于 [`mcp-beta-extensions`](../05-AdvancedTopics/mcp-beta-extensions/README.md) (17 项测试)；卡片和技能检查位于 [`test_discover_vs_trust.py`](../../../06-CommunityContributions/discover-vs-trust/solution/python/test_discover_vs_trust.py) | 仅在主机端测试 Skills |
| OAuth、资源元数据、CIMD/DCR | 正常 | 正常 | 注册顺序在 [安全](../02-Security/README.md)中说明；保留 DCR 回退测试 | 无 |
| RFC 9207 混淆检查 | 正常 | 正常 | 课程链接到 `flow.test.ts` 案例并列出三个颁发者 | 无 |
| 范围和逐步认证 | 浅层 | 正常 | 范围并集、有界重试、拒绝时保留现有访问权限：网关逐步认证测试 | 无 PKCE 浏览器流程 (未验证) |
| 刷新令牌和基于路径的颁发者发现 | 浅层 | 正常 | 企业测试中的带路径颁发者发现顺序和被拒绝的刷新令牌；两者都不会扩大访问权限 | 无 |
| 令牌透传、代理人、SSRF、句柄窃取 | 正常 | 正常 | 现代端点中的“状态句柄劫持”见 [安全](../02-Security/README.md) | 无 |
| 工具投毒、注入的工具输出、供应链 | 浅层 | 正常 | 离线门禁见 [发现与信任](../06-CommunityContributions/discover-vs-trust/README.md)：描述变更需要重新批准，输出仍作为数据；工具设计检查 | 无 |
| 注册表/发现/发布 | 浅层 | 正常 | 本地 `server.json` 根据固定版本的架构进行验证；软件包身份与命名空间已核对；未进行公开提交 | 无 |
| Inspector、契约和回归 | 浅层 | 正常 | [`conformance.yml`](../../../.github/workflows/conformance.yml) 现已包含 32 个必需的 SDK 客户端场景和 37 个必需的测试夹具服务器场景、保留的线协议记录，以及针对两种角色的精确失败负向控制； [后续结果](#conformance-follow-up-december-5) | 规范服务器保留了 29 项标记为 `not implemented in lesson scope`的检查；测试夹具的无错误结果并不能为其提供认证。一个上游客户端模拟项明确属于旧版；此驱动程序不支持七个信息性场景。Inspector 2.17.0 仍未验证 |
| 扩展规模、无服务器和成本/延迟 | 浅层 | 正常 | [双副本实验](../11-MCPServerHandsOnLabs/10-Deployment/two-replicas/README.md)：独立进程、共享存储、回收的副本、延迟和关联跟踪 (7 项测试) | ACA 部署是可选的选修内容，未运行 (未验证；付费) |
| 工具设计和结构化结果 | 浅层 | 正常 | [工具设计](../08-BestPractices/tool-design/README.md) (37 项测试)：数组和标量输出、架构失败、有界组合、仅限本地 `$ref` | 模型工具选择使用确定性桩，而非实时模型 |
| 空分页游标 | 正常 | 正常 | 空游标和省略的游标分别在 [`test_pagination.py`](../../../04-PracticalImplementation/samples/python/tests/test_pagination.py) | 无 |
| 跨语言迁移 | 不一致 | 正常 | 一份 [共享线协议记录](../../../03-GettingStarted/17-stateless-core/wire-transcript.json); [卡片](../../../03-GettingStarted/20-migrate-legacy-peer/cards) 每种语言一份； [能力矩阵](../03-GettingStarted/20-migrate-legacy-peer/capability-matrix.md) 附有 [带日期的 Learn 记录](../03-GettingStarted/20-migrate-legacy-peer/remote-observations/README.md) 以及预期不支持的现代探测 | Go 和 Ruby 仅提供参考说明；Foundry 托管修订仍未验证 |
| 贡献者指南和证据时效性 | 已过时 | 正常 | [AGENTS.md](../AGENTS.md) 使用 00–12、C# 2.4.1 行以及明确的取代规则 | 无 |

## 规范性检查清单的覆盖情况

| 检查清单项目 | 课程 | 测试 | 结果 |
| --- | --- | --- | --- |
| M1 无会话；句柄不是授权凭证 | [3.17](../03-GettingStarted/17-stateless-core/README.md), [安全](../02-Security/README.md) | [`test_advanced.py`](../../../05-AdvancedTopics/tests/test_advanced.py) (调用方 B 被拒绝访问调用方 A 的句柄); [`test_protocol.py`](../../../03-GettingStarted/17-stateless-core/test_protocol.py) | 已测试 |
| M2 不初始化；每个请求 `_meta`; `-32022` | [3.17](../03-GettingStarted/17-stateless-core/README.md), [第一个服务器](../03-GettingStarted/01-first-server/README.md) | [`test_protocol.py`](../../../03-GettingStarted/17-stateless-core/test_protocol.py); [`test_transcript.py`](../../../03-GettingStarted/17-stateless-core/test_transcript.py) | 已测试 |
| M3 `server/discover`；stdio 探测规则 | [3.20](../03-GettingStarted/20-migrate-legacy-peer/README.md), [3.13](../03-GettingStarted/13-mcp-inspector/README.md) | [`test_migration.py`](../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/test_migration.py) 和端口 | 已测试 |
| M4 `subscriptions/listen` | [3.19](../03-GettingStarted/19-subscriptions/README.md) | [`test_subscriptions.py`](../../../03-GettingStarted/19-subscriptions/solution/python/test_subscriptions.py) | 已测试 (Python) |
| M5 无 `ping`/`logging/setLevel`；每个请求 `logLevel` | [2026-07-28 指南](../01-CoreConcepts/mcp-2026-07-28.md) | [`test_advanced.py`](../../../05-AdvancedTopics/tests/test_advanced.py); [`test_protocol.py`](../../../03-GettingStarted/tests/python/test_protocol.py) | 已测试 |
| M6 选择加入 Tasks；获取/更新/取消 | [Tasks 实验](../05-AdvancedTopics/mcp-tasks/README.md) | [`test_tasks.py`](../../../05-AdvancedTopics/mcp-tasks/solution/python/test_tasks.py); [`SelfTest.cs`](../../../05-AdvancedTopics/mcp-tasks/solution/csharp/SelfTest.cs) | 已测试 |
| M7 MRTR `input_required`、新 ID、不透明的有界状态 | [3.18](../03-GettingStarted/18-multi-round-trip/README.md) | [`test_protocol.py`](../../../03-GettingStarted/18-multi-round-trip/test_protocol.py); [`test_mrtr.py`](../../../03-GettingStarted/tests/python/test_mrtr.py) | 已测试 |
| M8 `resultType`；拒绝未知值；仅对较早的对等端允许缺省 | [3.18](../03-GettingStarted/18-multi-round-trip/README.md) | [`test_result_type.py`](../../../03-GettingStarted/18-multi-round-trip/solution/python/test_result_type.py) | 已测试 |
| M9 不恢复 SSE；新 ID；应用层重放安全 | [网关实验](../05-AdvancedTopics/mcp-gateway-policy/README.md), [边车](../08-BestPractices/reliability-sidecars/README.md) | [`test_gateway.py`](../../../05-AdvancedTopics/mcp-gateway-policy/solution/python/test_gateway.py); [`test_subscriptions.py`](../../../03-GettingStarted/19-subscriptions/solution/python/test_subscriptions.py) | 已测试 |
| m1 扩展协商 | [Tasks 实验](../05-AdvancedTopics/mcp-tasks/README.md), [Beta 选修内容](../05-AdvancedTopics/mcp-beta-extensions/README.md) | [`test_tasks.py`](../../../05-AdvancedTopics/mcp-tasks/solution/python/test_tasks.py); [`test_events.py`](../../../05-AdvancedTopics/mcp-beta-extensions/solution/python/test_events.py) | 已测试 |
| m2 W3C 跟踪键位于 `_meta` | [网关实验](../05-AdvancedTopics/mcp-gateway-policy/README.md), [两个副本](../11-MCPServerHandsOnLabs/10-Deployment/two-replicas/README.md) | [`test_gateway.py`](../../../05-AdvancedTopics/mcp-gateway-policy/solution/python/test_gateway.py); [`test_two_replicas.py`](../../../11-MCPServerHandsOnLabs/10-Deployment/two-replicas/solution/python/test_two_replicas.py) | 已测试 |
| m3 确定性 `tools/list` 顺序 | [3.17](../03-GettingStarted/17-stateless-core/README.md) | [`test_protocol.py`](../../../03-GettingStarted/17-stateless-core/test_protocol.py) | 已测试 |
| m4 `Mcp-Method`, `Mcp-Name`, `Mcp-Param-*`; `400`/`-32020`；不是凭据 | [网关实验](../05-AdvancedTopics/mcp-gateway-policy/README.md) | [`test_gateway.py`](../../../05-AdvancedTopics/mcp-gateway-policy/solution/python/test_gateway.py); [`gateway.test.ts`](../../../05-AdvancedTopics/mcp-gateway-policy/solution/typescript/test/gateway.test.ts) | 已测试 |
| m5 `ttlMs`/`cacheScope`；私有缓存；TTL 不是轮询 | [缓存实验](../04-PracticalImplementation/caching/README.md) | [`test_caching.py`](../../../04-PracticalImplementation/samples/python/tests/test_caching.py); [`cache.test.ts`](../../../04-PracticalImplementation/caching/typescript/test/cache.test.ts) | 已测试 |
| m6 缺少资源 `-32602`；接受旧版 `-32002` | [2026-07-28 指南](../01-CoreConcepts/mcp-2026-07-28.md) | [`test_protocol.py`](../../../03-GettingStarted/tests/python/test_protocol.py); [`test_migration.py`](../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/test_migration.py) | `-32602` 已测试；接受 `-32002` 有讲解 (没有旧版资源服务器测试夹具) |
| m7 RFC 9207 `iss` | [安全](../02-Security/README.md) | `02-Security/samples/cimd-dcr-auth/test/flow.test.ts`；企业测试 | 已测试 |
| m8 DCR `application_type` | [安全](../02-Security/README.md), [企业记录 07](../05-AdvancedTopics/mcp-enterprise-auth/transcripts/07-client-registration.md) | `cimd-dcr-auth` DCR 测试； [`test_enterprise_auth.py`](../../../05-AdvancedTopics/mcp-enterprise-auth/solution/python/test_enterprise_auth.py) | 已测试 |
| m9 按颁发者键控的凭据 | [安全](../02-Security/README.md) | `flow.test.ts`；企业版 Python 和 TypeScript 测试 | 已测试 |
| m10 JSON Schema 2020-12；任何 JSON 值；不访问网络 `$ref`；有界组合 | [工具设计](../08-BestPractices/tool-design/README.md) | [`test_tool_design.py`](../../../08-BestPractices/tool-design/solution/python/test_tool_design.py)；3.20 输出架构测试 | 已测试 |
| m11 否 `elicitation/complete`；敏感输入使用 URL 模式 | [3.18](../03-GettingStarted/18-multi-round-trip/README.md) | [`test_url_mode.py`](../../../03-GettingStarted/18-multi-round-trip/solution/python/test_url_mode.py) | 已测试 |
| m12 错误分配 | [2026-07-28 指南](../01-CoreConcepts/mcp-2026-07-28.md) | `-32020` 网关， `-32021` 任务， `-32022` 3.17 | 已测试；教学内容包括“永不发出 `-32002` 或 `-32042`” |
| D1 根、采样、协议日志记录 | [3.14](../03-GettingStarted/14-sampling/README.md), [5.4](../05-AdvancedTopics/mcp-root-contexts/README.md), [5.6](../05-AdvancedTopics/mcp-sampling/README.md) | 已测试替换项：在 `test_advanced.py`中显式拒绝句柄；每个请求 `logLevel` 中 [`test_protocol.py`](../../../03-GettingStarted/tests/python/test_protocol.py) | 替换项已测试；教学内容说明 2027-07-28 的资格日期，但不承诺届时移除 |
| D2 旧版 HTTP+SSE | [2026-07-28 指南](../01-CoreConcepts/mcp-2026-07-28.md) | 旧式裸 `404` 中 `05-AdvancedTopics/tests/conftest.py` | 已测试 |
| D3 采样 `includeContext` | [5.6](../05-AdvancedTopics/mcp-sampling/README.md) | 无 | 教学内容：当前没有样例发送 Sampling |
| D4 仅用于兼容的 DCR | [安全](../02-Security/README.md) | 保留了 DCR 回退测试 | 已测试 |
| PR 2710 数值边界 | [2026-07-28 指南](../01-CoreConcepts/mcp-2026-07-28.md) | 无 | 教学内容：架构生成器修复，不涉及运行时界面 |
| SEP-2596 生命周期、SEP-1850 流程 | [2026-07-28 指南](../01-CoreConcepts/mcp-2026-07-28.md) | 无 | 作为流程讲解，而非 RPC |
| SEP-2207 刷新令牌 | [企业选修内容](../05-AdvancedTopics/mcp-enterprise-auth/README.md) | 拒绝刷新令牌测试 | 已测试 |
| SEP-2350 范围累积 | [网关实验](../05-AdvancedTopics/mcp-gateway-policy/README.md) | 升级验证测试 | 已测试 |
| SEP-2351 AS 元数据顺序 | [企业选修内容](../05-AdvancedTopics/mcp-enterprise-auth/README.md) | 包含路径的颁发者测试 | 已测试 |
| PR 2463 列表 = 已授权集合，可以为空 | [2026-07-28 指南](../01-CoreConcepts/mcp-2026-07-28.md), [缓存实验](../04-PracticalImplementation/caching/README.md) | 调用方切换见 `test_caching.py` | 已讲解；测试了每个调用方的列表，但未测试空的已授权列表 |
| 分页：空游标、单一范围、抖动/退避 | [分页](../04-PracticalImplementation/pagination/README.md) | [`test_pagination.py`](../../../04-PracticalImplementation/samples/python/tests/test_pagination.py); `test_poll_delay_adds_bounded_jitter_and_backs_off_without_a_suggestion` | 已测试 |
| 取消与 HTTP 分帧 | [协议功能](../05-AdvancedTopics/mcp-protocol-features/README.md) | `test_http_request_contract_and_boundary` (`404` + `-32601`, `202` 空) | 已测试 |
| SSE 保活， `X-Accel-Buffering: no` | [协议功能](../05-AdvancedTopics/mcp-protocol-features/README.md) | `test_progress_commits_an_unbuffered_sse_response_and_plain_results_stay_json` | 已测试 |
| stdio 生命周期、关闭、请求 ID 唯一性 | [3.18](../03-GettingStarted/18-multi-round-trip/README.md), [实时](../05-AdvancedTopics/mcp-realtimestreaming/README.md) | stdin 关闭测试；请求 ID 测试见 [`test_traces.py`](../../../05-AdvancedTopics/mcp-realtimestreaming/traces/test_traces.py) | 已测试 |
| 表单中不含密钥；Roots 不执行强制限制；补全最多 100 项 | [3.18](../03-GettingStarted/18-multi-round-trip/README.md), [5.4](../05-AdvancedTopics/mcp-root-contexts/README.md) | 帧中密钥测试见 `test_url_mode.py` | 已测试表单；教学内容说明上限为 100 (没有课程样例实现补全) |
| SEP-2484 是 SEP 门槛 | [一致性 README](../.github/conformance/README.md) | 无 | 已讲解 |
| 扩展：Apps (稳定) | [3.15](../03-GettingStarted/15-mcp-apps/README.md) | 现有 Apps 主机项目 | 通过与无 UI 主机的对比进行讲解 |
| 扩展：EMA、客户端凭据 (稳定) | [企业选修内容](../05-AdvancedTopics/mcp-enterprise-auth/README.md) | [`test_enterprise_auth.py`](../../../05-AdvancedTopics/mcp-enterprise-auth/solution/python/test_enterprise_auth.py) | 已测试 (本地颁发者) |
| 扩展：Tasks (Beta) | [Tasks 实验](../05-AdvancedTopics/mcp-tasks/README.md) | `Mcp-Name` 是任务 ID；取消不代表完成 | 已测试 |
| 扩展：Skills、Server Cards、Events (Beta) | [对比页面](../06-CommunityContributions/discover-vs-trust/extensions-comparison.md) | `test_discover_vs_trust.py`; `test_events.py` | 已测试 (选修内容) |
| 扩展：实验性 | [对比页面](../06-CommunityContributions/discover-vs-trust/extensions-comparison.md) | 无 | 教学内容：固定修订版本，仅限选修内容 |

## 变更摘要

| 简要章节 | 项目 | 变更内容 | 文件 | 测试 | 结果 |
| --- | --- | --- | --- | --- | --- |
| §1, §6.1 | 差距 1：私有缓存 | 双主体缓存客户端；一次 `listChanged` 失效；MRTR 从不缓存 | [`caching/`](../04-PracticalImplementation/caching/README.md) | `test_caching.py` (13), `cache.test.ts` (8) | 通过 |
| §1, §6.2 | 差距 2：监听与恢复 | 第 3.19 课，包含两个捕获的流、重新监听和操作键 | [`19-subscriptions/`](../03-GettingStarted/19-subscriptions/README.md) | `test_subscriptions.py` (14) | 通过 |
| §1, §6.3 | 差距 3：持久化 Tasks | Python 和 C 中的 Tasks 实验# (2.4.1 Tasks 包) | [`mcp-tasks/`](../05-AdvancedTopics/mcp-tasks/README.md) | `test_tasks.py` (21), `SelfTest.cs` | 通过 |
| §1, §6.5 | 差距 4：网关 | `x-mcp-header` 镜像、经过身份验证的策略、升级验证和 W3C 跟踪 | [`mcp-gateway-policy/`](../05-AdvancedTopics/mcp-gateway-policy/README.md) | Python 44，TypeScript 27 | 通过 |
| §1, §6.7 | 差距 5：迁移门槛 | 第 3.20 课，包含五种语言中的固定对等端 | [`20-migrate-legacy-peer/`](../03-GettingStarted/20-migrate-legacy-peer/README.md) | Python 25；TypeScript 30；C# 7；Rust 13；Java 19 | 通过 |
| §2 | SDK 迁移卡片 | TypeScript、Python、C#、Rust 和 Java 卡片；Go/Ruby 参考说明；层级和工具说明 | [`cards/`](../../../03-GettingStarted/20-migrate-legacy-peer/cards) | 第 3.20 课测试套件 | 通过 |
| §2, §4 | C# 2.4.1 | 回归测试后将固定版本从 2.4.0 调整；添加 Tasks 包 | `.csproj` 模块 03–05 中的文件 | NuGet 测试套件 | 通过 |
| §3 | 差距矩阵行 | 现在全部 36 行均为 OK，附有剩余事项说明 | 参见 [差距矩阵](#updated-gap-matrix) | 如列表所示 | 通过 |
| §4 | 3.18 就绪探测 | 探测会等待真实响应；未放宽任何断言 | [`readiness.py`](../../../03-GettingStarted/18-multi-round-trip/readiness.py) | §10 运行 | 通过 |
| §4 | Java 和 Rust 对等性 | 仅包含核心功能的 Java 3.17/3.18 测试夹具和 Java 3.20 旧对等端移植；Rust 3.17 使用 Discover 选择 | `17-stateless-core/solution/{java,rust}`, `18-multi-round-trip/solution/java`, `20-migrate-legacy-peer/solution/java` | Maven 和 Cargo 测试套件 | 通过 |
| §4 | 托管环境注意事项 | Foundry 页面说明，托管端点的修订版本未经证明 | [`16-foundry-toolbox`](../03-GettingStarted/16-foundry-toolbox/README.md), [`mcp-foundry-toolbox`](../05-AdvancedTopics/mcp-foundry-toolbox/README.md) | 无 (正文) | 完成 |
| §5 | 3.14, 5.4, 5.6, 3.2, 3.13 | 废弃旧导航标签，保留 URL；重写生命周期相关句子 | 课程 README | 无 (正文) | 完成 |
| §5 | 实时功能和边车 | “稍后再问”“有变化时告诉我”“告诉我进展如何”并列展示，各有一条失败跟踪 | [`traces/`](../../../05-AdvancedTopics/mcp-realtimestreaming/traces/test_traces.py) | `test_traces.py` (20) | 通过 |
| §6.4 | URL 模式同意 | 表单与 URL 模式、确切目标、同意、不预取、针对结果的重试 | `18-multi-round-trip/solution/{python,java}` | `test_url_mode.py` (22), `UrlClientTest` | 通过 |
| §6.6 | 发现不等于信任 | 注册表、Server Cards、 `server/discover` 和 `tools/list` 进行比较；本地 `server.json` | [`discover-vs-trust/`](../06-CommunityContributions/discover-vs-trust/README.md) | `test_discover_vs_trust.py` (37) | 通过 |
| §6.8 | 企业选修内容 | 用户委派、M2M、EMA ID-JAG、三个受众、回退 | [`mcp-enterprise-auth/`](../05-AdvancedTopics/mcp-enterprise-auth/README.md) | Python 33，TypeScript 13 | 通过 |
| §6.9 | 两个副本 | 独立进程、共享存储、循环复用的副本、延迟和跟踪 | [`two-replicas/`](../11-MCPServerHandsOnLabs/10-Deployment/two-replicas/README.md) | `test_two_replicas.py` (7) | 通过；ACA 未验证 |
| §3 | 工具设计 | 结构化结果与架构安全 | [`tool-design/`](../08-BestPractices/tool-design/README.md) | `test_tool_design.py` (37) | 通过 |
| §3 | Beta 扩展 | 按阶段标注的对比，以及一项 Events 选修内容 | [`mcp-beta-extensions/`](../05-AdvancedTopics/mcp-beta-extensions/README.md) | `test_events.py` (17) | 通过 |
| §3, §7 | 一致性门槛 | 固定版本的客户端和服务器测试套件；负向控制；流式传输/身份/在规范服务器中修复来源 | [`conformance.yml`](../../../.github/workflows/conformance.yml), [`client.py`](../../../.github/conformance/client.py), [网关](../../../03-GettingStarted/17-stateless-core/solution/python/server.py) | 32 个客户端场景、37 个测试夹具服务器场景、两个负向控制和网关回归测试 | 测试夹具通过无误；课程样例保留 29 项明确限定范围的基线检查 |
| §7 后续 | 带日期的远程观察 | 记录了一次在 7 月被拒绝的发现探测，以及一次独立选择的旧版连接协商出 2025-06-18；未使用凭据或调用工具 | [`remote-observations/`](../03-GettingStarted/20-migrate-legacy-peer/remote-observations/README.md), [`observe_learn.py`](../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/observe_learn.py) | 五项 `RemoteObservationTests` 迁移测试套件中的 25 项；仅使用本地对等端和保留的帧 | 通过；未断言远程端支持 7 月版本 |
| §8 | 覆盖范围 | 已映射每个检查清单项目 | 参见 [覆盖范围](#coverage-of-the-normative-checklist) | 如列表所示 | 完成 |
| §0.7 | 贡献者指南 | 00–12 范围、带日期的 SDK 表、取代规则 | [AGENTS.md](../AGENTS.md), [变更日志](../changelog.md) | 无 (正文) | 完成 |
| §10 | 集合修复 | 裸 `pytest` 在模块 05 中仅运行模块测试套件 | [`pytest.ini`](../../../05-AdvancedTopics/pytest.ini) | 33 项通过 | 通过 |

## 路线图完成定义

| 阶段 | 完成定义 | 状态 |
| --- | --- | --- |
| 当前 | 学习者路径不包含通用握手或首次调用声明 | 已满足：重写了 Inspector 和客户端课程；共享转录会发送 `tools/list` 首次 |
| 当前 | 如果缓存键跨主体，缓存测试就会失败 | 已满足： `test_caching.py` 分区和调用方切换测试 |
| 当前 | CI 会明确指定上游版本、修订版本和场景；负向测试夹具会使任务失败 | 已满足： `conformance.yml` 固定版本、修订版本和需求集； `broken_server.py` 失败 `sep-2575`. [GitHub Actions 证据](#observed-github-actions) 位于所述修订版本 |
| 当前 | .NET 补丁已评估 | 已满足：已审查 2.4.1 并更新固定版本 |
| 下一步 | 已捕获两个独立流 | 已满足：3.19 线缆记录器 |
| 下一步 | 任务可在客户端重启后继续存在；未选择启用时不会使用 Tasks | 已满足： `test_tasks.py` |
| 下一步 | 标头/主体一致性与身份已验证 | 已满足：网关测试 |
| 下一步 | 没有测试需要生产凭据 | 仅使用本地签发方、环回对等端和冻结数据 |
| 稍后 | 提供能力矩阵，并为每个单元格附上证据或 UNVERIFIED 原因 | 已满足： [能力矩阵](../03-GettingStarted/20-migrate-legacy-peer/capability-matrix.md) |
| 稍后 | 注明日期的远程观察 | 对于公共 Learn 端点已满足： [带 UTC 日期的帧和复现步骤](../03-GettingStarted/20-migrate-legacy-peer/remote-observations/README.md) 将预期中的不支持的 7 月探测与 2025-06-18 目录区分开。Foundry 和交互式主机仍为 UNVERIFIED |
| 稍后 | 发布后重新检查 Beta 扩展和 2027 年 3 月目标 | 按简报要求，推迟到带标签的稳定修订版发布后 |

### 实现验收情况核对

当前阶段的服务器冒烟测试门槛并非 §3 建议的全部内容。后续工作
补充了能够识别场景的 SDK 客户端、全部 32 个必需客户端
场景、独立的客户端 CI 作业以及保留的结果。
[一致性限制](../.github/conformance/README.md#read-the-results-with-care)
仍需区分完整夹具覆盖与规范篮子服务器，并区分
不支持的信息性场景与必需失败场景。

此前未解决的实现条目已根据其提交记录
和执行证据完成核对。按用户要求，不纳入翻译跟踪，
因为翻译是自动生成的。

## 待定决策和默认值

维护者应确认这些默认值。

1. **必需的互操作性门槛:** Python 和 TypeScript。规范的
   一致性目标是第 3.17 课的 Python 服务器。
2. **保证支持的扩展:** Apps (Stable) 和 Tasks (Beta)。其他所有功能均为
   选修项。
3. **付费云部署:** 是可选的选修项，不属于评估结果。
4. **不承诺支持每个单元格:** Java 的扩展限制、两个托管环境的
   注意事项以及缺失的 Go 模块，均已在能力矩阵中说明。
5. **一致性固定版本:** 简报指定了 v0.1.16，但它早于 7 月的
   要求集。门槛固定使用 `0.2.0-alpha.12` 版本 `c37eec8` ，并且
   `--requirements 2026-07-28`。请将其替换为首个包含 7 月要求集的稳定版本。
   。

### 维护者备注

- TypeScript、C# 和 Rust `Auto` 会回退到 `initialize` stdio
  `-32010`后。实验会防止这种降级；此防护是实践要求，并非
  规范规则。目前尚未向上游提交问题。
- 一些锁文件的 URL 中会出现内部 npm 代理。 `resolved` URL 中。
- Aspire 和 Foundry 示例仍会传递依赖较旧的 MCP 包。
- `openai==3.61.0` (上游 Dependabot 固定版本) 不在构建机器的
  镜像中；无法在本地复现模块 05 的 CI 安装。
- markdownlint (默认规则) 与基准
  提交相比，没有新增规则命中，行长度 (MD013 除外，它是现有基线) ，以及
  `08-BestPractices/tool-design/README.md`中的一个 MD034。特意保留了这个裸露的电子邮件地址：
  `test_lesson_readme_lists_every_fixture_request` 用于检查 README
  是否逐字包含每个夹具请求。

## 未验证项

| 项目 | 原因 |
| --- | --- |
| 在本地使用 Python 3.13.17 运行 Windows | 本地仅有 3.13.14；已观察到的 Linux 工作流配置为 3.13.17 |
| 从公共 npm 和 PyPI 恢复依赖 | 依赖恢复使用了内部镜像 |
| 客户端门槛中的信息性场景 | 七个尚未实现的扩展/发布后案例保留为不支持，不纳入 7 月评分。必需场景均已测试 |
| Inspector 2.17.0 | 需要交互式浏览器会话 |
| APIM 策略 | 未应用；需要付费网关 |
| ACA 双副本部署 | 可选的付费选修项 |
| 真实 Entra 或 Okta、SAML、PKCE 浏览器流程 | 按设计仅使用本地签发方 |
| 需要 C 编译器的本地 Windows Rust 示例 | 本地机器上没有编译器；这些示例的 CI 作业已在指定修订版的 Linux 上通过 |
| 模块 10 的 AI Toolkit 主机集成 | 其离线示例 CI 作业已通过；但这并未测试真实的 AI Toolkit 主机 |
| Foundry 托管修订版和交互式主机互操作性 | 注明日期的远程观察仅覆盖公共 Learn 端点和 Python SDK 客户端；未使用租户端点、真实凭据、Inspector 或 VS Code |
| Java 3.20：Spring AI `protocol: MODERN`; `-32022`, `-32020`, `-32021` 来自真实对等端 | 套件直接使用 SDK；没有冻结的对等端发送这些错误，因此由桩传输覆盖这些情况 |
| Tasks 规范超出 `ext-tasks@cc9aaac` | Beta 扩展可能会变化 |
| TypeScript 或 Rust Tasks；Rust 3.18；非 Python 订阅 | 超出简报要求的语言范围 |

## 翻译后续工作

按用户要求排除：翻译是自动生成的。
未更改任何已翻译文件或翻译配置。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免责声明**：
本文件由 AI 翻译服务 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻译完成。尽管我们力求准确，但请注意，自动翻译可能包含错误或不准确之处。原始语言版文件应视为权威来源。对于重要信息，建议使用专业人工翻译。我们对因使用本翻译而产生的任何误解或误释不承担责任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->