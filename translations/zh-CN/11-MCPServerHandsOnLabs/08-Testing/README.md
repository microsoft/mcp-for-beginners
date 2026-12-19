# 测试与调试

本课面向 [MCP 规范 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

使用 CPython **3.13.17**, **mcp 2.3.0**, 以及可选的 Inspector **2.18.0**.
该 [测试目录](../../../../11-MCPServerHandsOnLabs/solution/tests) 是可执行的源代码，而非伪代码。
预留 45–90 分钟，不含环境配置时间。请先完成
[工具开发](../06-Tools/README.md) 和
[离线配置](../solution/README.md#run-without-external-services).
实时数据库和提供方检查需要实验 04
和 07 中的可选服务；即使没有这些服务，也可以完成离线路径。

## 学习目标

- 实现单元测试和集成测试套件。
- 选择合适的工具/和数据库测试边界。
- 调试协议、应用程序、数据库和提供方故障。
- 在真实负载下验证性能。
- 通过可操作的遥测数据监控结果。
- 在 CI 中自动执行确定性检查。

## 运行离线测试套件

从 `solution`开始，在安装后 `requirements-test.txt`:

```powershell
.\.venv\Scripts\python.exe -m pytest -q
```

| 测试文件 | 验证内容 | 不能证明的内容 |
| --- | --- | --- |
| `test_protocol.py` | 真实的官方客户端/服务器路由、所有工具、确定性的列表顺序、MRTR、验证、被拒绝的存储库、依赖项错误 | 数据库策略执行 |
| `test_stdio.py` | 真实的 JSON-RPC 子进程传输、发现、 `resultType`、版本错误、缺少资源错误、MRTR，以及不通过协议日志通知记录 stderr 日志 | HTTP 授权或主机互操作性 |
| `test_database.py` | 事务级设置、参数绑定、回滚/发布契约 | PostgreSQL 执行的 RLS |
| `test_embeddings.py` | 使用注入式传输的真实 HTTP 客户端、部署/正文/受众契约、提供方错误 | 实时 Foundry 请求 |
| `test_documents.py` | 当前目标语句、Python/SQL 语法、JSON 结构、源代码摘录、本地链接 | 云/配置的运行时行为 |
| `test_live_database.py` | 配置后真实受限角色的 RLS 和连接池复用 | 云 HA 或生产规模 |

测试替身实现外部仓库/和提供方接口。应用
不包含模拟模式或绕过标志。线协议测试工具运行一个仅用于测试的
组合根，其中包含相同的工具注册和真实 SDK。

## 检查多轮往返行为

手动 MRTR 测试会检查中间结果 `InputRequiredResult`，确认
方法/的架构形状，并使用 `ElicitResult`重试。它还会尝试
未经授权的存储库响应，以及拒绝/和取消结果。JSON-RPC 测试
会在真实的 stdio 管道上观察相同的流程。

测试客户端使用当前模式，并明确发送 `server/discover`,
验证并采用响应，同时检查所选协议版本。
回归测试会通过真实 SDK 路由运行示例客户端的入口点
并要求即使固定模式使用合成的发现缓存，也必须发送发现请求。
它不会初始化旧版会话，也不会仅根据软件包
版本推断协议支持情况。
`input_required` 是中间结果，不是成功完成的报告。

## 单独验证真实 PostgreSQL

按照
[实验 04](../04-Database/README.md)中所述配置并填充专用数据库。将 `TEST_DATABASE_URL` 设置为受限的
运行时登录，然后运行：

```powershell
.\.venv\Scripts\python.exe -m pytest -q tests\test_live_database.py
```

测试绝不会创建或删除数据库。它不会将超级用户或
`BYPASSRLS` 凭据视为有效证据。测试使用单连接池来
验证已知的 Seattle/与 Redmond 总数，检查无上下文时的
拒绝行为、强制回滚，并尝试执行被禁止的写入。

如果没有该 DSN，pytest 会跳过实时检查。套件中的其他测试不能
证明 PostgreSQL 实际执行了 RLS。请使用一次性填充的数据库，不要使用
生产凭据。

## 按边界调试

先使用 `test_protocol.py` 检查业务行为，再使用 `test_stdio.py` 检查
序列化/和封帧。发生实时故障时，启动 MCP 主机之前，请使用
受限登录检查数据库连接。使用获准的工具和经过脱敏的日志，独立验证提供方配置。
。

在 `operation`、仓库事务和提供方
适配器中使用断点。记录工具名称、结果和耗时，不要记录输入值或访问令牌。
让操作人员能够看到 stderr；绝不要添加诊断 `print` 调用到
stdio 服务器的 stdout 中。

服务器通过 Python 的 `logging` 模块将日志写入 stderr。MCP 协议
日志记录已于 2026-07-28 弃用，因此示例不会调用 SDK 的
线协议测试会检查：对于提供
了 `io.modelcontextprotocol/logLevel` 键的请求，仍不会收到
`notifications/message`；操作员日志行会出现在 stderr 上，并且
stdout 始终只包含纯 JSON-RPC。测试不会调用已移除的持久化
日志级别方法。使用将警告视为错误的方式运行测试套件，以证明应用没有使用
任何已弃用的 SDK 辅助函数：

```powershell
.\.venv\Scripts\python.exe -m pytest -q -W error::DeprecationWarning -W error::mcp.MCPDeprecationWarning
```

## 设计有意义的负载测试

延迟是请求所需的时间。p95 延迟是一个值，95% 的观测请求延迟不高于该值。持续集成
任务会自动运行 (CI)
检查变更。

使用合成数据和独立的负载身份。分阶段提高并发量，
同时保持固定的查询/相关性语料库。测量 p50/、p95/、p99 延迟、超时
率、连接池等待时间、数据库 CPU/、I/O、提供方限流以及跨存储库
正确性。纳入取消、提供方 429/和 5xx、冷缓存，以及一个存储库活动时另一个较慢的
查询。

注明数据集大小、连接池范围、索引配置、硬件/服务层级、
请求组合和观测时长。快速的模拟工具循环属于路由
微基准测试，不能代表生产吞吐量或租户隔离结果。

## CI 契约

CI 应使用 CPython 3.13.17，安装 `solution/requirements-test.txt`，并运行
`python -m pytest -q` 来自 `solution`的内容。退出代码非零时，作业应失败。
默认检查不需要实时凭据。将集成凭据
限制在选择加入的受保护作业中；不要将其暴露给不受信任的代码。

容器构建、云部署和 UI 交互属于独立检查，
而不是绿色单元测试所隐含的保证。

## 测试

在仅用于测试的请求中引入错误的存储库，并在模拟传输中引入格式错误的提供方
响应。确认它们分别在预期边界处失败。
然后移除这些变更并重新运行。写下检查每个外部依赖项
在真实环境中的情况需要哪些证据。

检查你是否理解：通过 `test_database.py` 只能证明模拟的
事务契约，不能证明实际执行了 RLS。要检查策略本身，
必须运行配置好的实时数据库测试。

## 所学内容

测试只能证明其实际执行的边界上的属性。
[上一课：语义搜索](../07-Semantic-Search/README.md) |
[下一课：VS Code 集成](../09-VS-Code/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免责声明**：
本文件由 AI 翻译服务 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻译完成。尽管我们力求准确，但请注意，自动翻译可能包含错误或不准确之处。原始语言版文件应视为权威来源。对于重要信息，建议使用专业人工翻译。我们对因使用本翻译而产生的任何误解或误释不承担责任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->