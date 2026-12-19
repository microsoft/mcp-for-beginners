# MCP 数据库与检索实验室

本课程面向 [MCP 规范 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

这条可选的进阶学习路径接续模块 10，并应用此前的 MCP 概念
面向零售场景。使用 PostgreSQL 构建只读零售分析服务器，
行级安全 (RLS)，并使用 Microsoft Foundry 中的 Azure OpenAI 进行产品检索
使用 **CPython 3.13.17**, **mcp 2.3.0**, 以及（可选）
**MCP Inspector 2.18.0**.
本课程的 [固定版本依赖项](../../../11-MCPServerHandsOnLabs/solution/requirements.txt) 和
[可运行的解决方案](./solution/README.md) 均属于本课程。
检索增强生成 (RAG) 利用检索到的数据为模型的
响应提供依据。多轮往返请求 (MRTR) 允许服务器在完成操作前向客户端请求
缺失的输入。

## 选择接下来的实验

这 13 个实验共用一个应用；它们不是独立的服务器。每个实验预计需要
45–90 分钟，不包括环境设置、下载和云资源预配。
前面的实验介绍设计；后续实验将在环境设置和数据库
相关工作基础上继续。云端和主机练习为可选项，需要额外服务。
此教学示例不构成生产环境认证。

| 课程 | 重点 | 源材料或练习 |
| --- | --- | --- |
| [00 简介](./00-Introduction/README.md) | MCP 的优势、零售需求、架构、企业模式、技术 | 业务案例与信任边界 |
| [01 架构](./01-Architecture/README.md) | 分层、多租户、连接池、资源生命周期、错误与权衡 | `server.py`, `retail.py`, `schema.sql` |
| [02 安全](./02-Security/README.md) | RLS、Azure 身份、授权、审计、测试与威胁响应 | 主体检查、事务级本地上下文、当前 HTTP 授权设计 |
| [03 环境设置](./03-Setup/README.md) | 工具、Azure 资源预配、容器、连接、故障排除、工作流 | 先进行离线设置；可选使用由操作员控制的服务 |
| [04 数据库](./04-Database/README.md) | 零售架构、pgvector、RLS、合成数据、性能、备份与恢复 | `schema.sql`, `seed.sql`，实际数据库验证 |
| [05 服务器](./05-MCP-Server/README.md) | SDK 服务器、连接池、内省、查询执行、上下文、运行状况、本地测试 | 官方 `MCPServer`、发现、stdio 组合 |
| [06 工具](./06-Tools/README.md) | 验证、安全查询、内省、分析、错误、优化 | 五个路由工具和 MRTR 门店选择 |
| [07 搜索](./07-Semantic-Search/README.md) | 嵌入、pgvector、语义/混合搜索、优化、推荐 | 提供程序适配器、数据导入、排序和推荐工具 |
| [08 测试](./08-Testing/README.md) | 单元/集成测试、调试、真实负载、监控、CI | 离线 SDK/线级测试，以及选择加入的实时 RLS 测试 |
| [09 VS Code](./09-VS-Code/README.md) | 主机设置、聊天、调试、提示词、工作区和多个服务器 | 当前 stdio 配置和显式请求参数 |
| [10 部署](./10-Deployment/README.md) | 多阶段容器、Container Apps、网络、PostgreSQL HA、CI/CD、扩缩、监控 | stdio 容器和设有准入条件的远程部署练习；选修 [双副本实验](./10-Deployment/two-replicas/README.md) |
| [11 监控](./11-Monitoring/README.md) | Application Insights、日志、指标、警报、仪表板、运行手册 | 本地遥测和可选的云可观测性练习 |
| [12 最佳实践](./12-Best-Practices/README.md) | 性能、加固、扩缩、运维、成本、社区 | 可衡量的综合项目和生产验收门槛 |

## 从这里开始

**上一阶段:** [模块 10](../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/README.md).
如果你已有运行 MCP 服务器和客户端的同等经验，
可以继续学习这个可选阶段。熟悉 Python、终端、基础
SQL 和环境变量会很有帮助。
阅读 [简介](./00-Introduction/README.md)，然后按顺序完成实验
。先从 [离线测试](./solution/README.md#run-without-external-services)
开始，再预配任何资源。需要 Python 和依赖项下载；离线测试不要求
Azure、PostgreSQL、Docker 或 VS Code。

该应用提供命名且带参数的只读操作，而非不受限制的
由模型编写的 SQL。安全查询课程仍会介绍内省和
分析，但不会暗示 SQL 关键字过滤器就是安全边界。
每次调用都显式指定门店；如果缺少选择，则会使用
多轮往返请求 (MRTR)，而非连接状态。

## 选择合适的检查方式

离线测试会覆盖 **实际的官方 SDK**, 发现、JSON-RPC stdio、
必需项 `resultType`、版本拒绝、全部五个工具、MRTR、参数
验证、stderr 操作员日志记录，以及注入的数据库/提供程序边界。
这些测试 <strong>不能</strong> 证明 PostgreSQL RLS、pgvector 排序质量、Azure 身份、
Foundry 部署可用性、VS Code 互操作性、容器构建
或 Azure 基础设施。

只有在 `TEST_DATABASE_URL` 标识了一个已
预配、已填充种子数据且可丢弃的实验数据库时，才会运行实时数据库测试。若未设置该项，pytest
会跳过实时测试；请使用真实数据库检查 RLS。默认测试命令
不会部署云资源、启动 Docker 或产生云费用。

## 官方参考资料

- [修订日志](https://modelcontextprotocol.io/specification/2026-07-28/changelog)
- [Python SDK 2.3.0](https://github.com/modelcontextprotocol/python-sdk/releases/tag/v2.3.0)
- [授权](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)
- [安全最佳实践](https://modelcontextprotocol.io/docs/2026-07-28/tutorials/security/security_best_practices)
- [MCP 社区](https://modelcontextprotocol.io/community/communication)

完成综合项目后，继续学习 [模块 12](../12-tooling/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免责声明**：
本文件由 AI 翻译服务 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻译完成。尽管我们力求准确，但请注意，自动翻译可能包含错误或不准确之处。原始语言版文件应视为权威来源。对于重要信息，建议使用专业人工翻译。我们对因使用本翻译而产生的任何误解或误释不承担责任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->