# 核心架构概念

本课程面向 [MCP 规范 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

使用 CPython **3.13.17**, **mcp 2.3.0**, 以及可选的 Inspector。 **2.18.0**.
这是一节关于 [共享应用](../solution/README.md),
而非另一个独立服务器的架构课程。
预留 45–90 分钟，不包括设置和下载时间。请先阅读
[简介](../00-Introduction/README.md) ；离线练习
还需要 [解决方案设置](../solution/README.md#run-without-external-services).

## 学习目标

- 分析协议、业务、数据和基础设施层。
- 说明每个组件的职责。
- 设计多租户关系型架构。
- 实现连接池和资源生命周期管理。
- 应用错误处理和日志记录模式。
- 评估架构权衡。

## 遵循依赖关系图

| 文件 | 职责 | 阅读重点 |
| --- | --- | --- |
| [server.py](../../../../11-MCPServerHandsOnLabs/solution/server.py) | `MCPServer`、工具、主体检查、MRTR | 请求边界 |
| [retail.py](../../../../11-MCPServerHandsOnLabs/solution/retail.py) | 设置、存储库和嵌入器协议、实际适配器 | 资源生命周期和 SQL |
| [schema.sql](../../../../11-MCPServerHandsOnLabs/solution/schema.sql) | 零售表、键、RLS 和索引 | 数据完整性 |
| [client.py](../../../../11-MCPServerHandsOnLabs/solution/client.py) | 官方客户端、显式发现和调用 | 主机侧协议流程 |
| [ingest.py](../../../../11-MCPServerHandsOnLabs/solution/ingest.py) | 仅供运维人员使用的嵌入向量导入 | 读写权限分离 |

`create_server(repository, embedder, principal)` 将官方 SDK 与
注入的外部依赖组合使用。生产环境会在
`dependencies`中构建实际适配器；测试则会在测试包中构建伪对象。生产环境没有
可用于禁用安全功能或将数据库替换为伪数据的环境变量。

生产环境的生命周期会打开一个连接池和一个 HTTP 客户端，并在
关闭时将其关闭。每次数据库操作都会获取自己的连接和事务。
切勿将已签出的连接、存储选择或持有者令牌保存在
进程全局的“当前用户”对象上。

## 将传输生命周期与权限分离

MCP 2026-07-28 请求是自包含的。复用 HTTP 连接或标准输入输出
管道并不会对新操作进行身份验证。本地进程的主体由
其可信运维人员固定，而每次工具调用都会提供存储及
查询参数。

对于远程多用户操作，应从每个 HTTP 请求中验证过的令牌推导主体，
**并在每个 HTTP 请求中验证**, 然后在同一服务边界中使用该请求范围内的主体。不要让
它受 `ALLOWED_STORES` 客户端控制，也不要在缺少受保护且经过身份验证的网关契约时，
将转发的标头用作身份标识。

对于这些范围明确的查询，无需跨调用的应用句柄。如果你
添加分页或报告作业，应使句柄显式、不可预测、有效期短、
可撤销，并绑定到经过身份验证的调用方、租户、操作和
规范化参数。每次查找都要重新授权。句柄不是持有者
凭据，也不代表可以更改存储的权限。

## 设计数据库层

每个归属于租户的表都包含 `store_id`。复合外键可防止
一个存储中的明细项指向另一个存储的产品或销售记录。
查询中包含显式的存储谓词 <strong>并</strong> 将 RLS 用作纵深防御。

`PostgresRepository.connection` 打开 `transaction(readonly=True)` 并调用
`set_config('app.store_id', $1, true)`。最后的 `true` 会使上下文
仅对事务有效。提交、回滚和取消操作都必须释放
连接，且不能让下一个调用方继承前一个调用方的存储设置。

运行时角色不是表所有者、超级用户或 `BYPASSRLS` 角色。它仅拥有
SELECT 权限。连接池将并发连接数限制为五个，并
将命令/语句超时设为十秒。这些是示例限制，
并非通用的容量规划建议。

## 选择恰当的错误和遥测信息

预期的输入、授权和依赖项故障应转换为工具错误，
而不是空的成功报告。数据库/提供程序的详细信息只能以经过清理的故障类型出现在运维
诊断信息中。工具名称和耗时是安全的运维标签；原始提示词、SQL 值、令牌和客户记录
则不安全。
。

报告工具通过 Python 的
`logging` 模块将经过清理的行数写入 stderr。它不会发送 MCP 日志通知：协议日志记录
(`logging/setLevel`, `notifications/message`) 在 2026-07-28 中已弃用，因此
此示例不依赖 SDK 中已弃用的日志辅助函数。即使请求
提供了 `io.modelcontextprotocol/logLevel` 元数据键，也不会收到任何
协议日志通知。运维日志会写入 stderr，以确保 stdout 保持为 MCP
JSON-RPC。

## 练习

运行 [离线测试套件](../solution/README.md#run-without-external-services).
通过源代码和测试追踪一次成功的报告和一次数据库故障。
然后为远程、通过令牌进行身份验证的主体画出你自己的层边界，
同时不更改存储库接口。

比较共享架构并使用 RLS 的设计与每租户独立数据库的设计。讨论
连接数、迁移、备份恢复、运维人员失误和
影响范围。说明为什么强制索引扫描或在没有测量的情况下扩大连接池
可能会使性能变差。

检查你的答案：事务本地的存储设置会随事务结束，
而连接池可以重复使用该连接。每租户独立数据库提供
不同的隔离边界，但会增加资源配置和迁移工作。

## 你学到了什么

共享基础设施，而非隐式的用户权限。
[上一节：简介](../00-Introduction/README.md) |
[下一节：安全与多租户](../02-Security/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免责声明**：
本文件由 AI 翻译服务 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻译完成。尽管我们力求准确，但请注意，自动翻译可能包含错误或不准确之处。原始语言版文件应视为权威来源。对于重要信息，建议使用专业人工翻译。我们对因使用本翻译而产生的任何误解或误释不承担责任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->