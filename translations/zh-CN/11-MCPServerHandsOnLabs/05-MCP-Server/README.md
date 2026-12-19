# MCP 服务器实现

本课面向 [MCP 规范 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

使用 CPython **3.13.17**, **mcp 2.3.0**, 以及可选的 Inspector **2.18.0**.
该 [共享源代码](../../../../11-MCPServerHandsOnLabs/solution/server.py) 使用官方 SDK 的
高级 `MCPServer` 类。
预留 45–90 分钟，不包括环境设置。完成 [实验 04](../04-Database/README.md)
并配置受限的数据库登录，以运行真实客户端。
离线协议测试只需要 [本地设置](../solution/README.md#run-without-external-services).

## 学习目标

- 使用当前官方 SDK 构建结构清晰的 MCP 服务器。
- 集成连接池并进行明确的错误处理。
- 创建架构内省和查询执行工具。
- 将 RLS 上下文限定在单次操作范围内。
- 添加运行状况检查和可观测性。
- 在本地测试，并连接兼容的 VS Code 主机。

## 了解组合根

该 [服务器工厂](../../../../11-MCPServerHandsOnLabs/solution/server.py) 接受一个 `Repository`、一个
`Embedder`以及一个受信任的 `Principal`。它按固定顺序注册五个工具。
生产环境中的 `main` 会在 SDK 生命周期内构建这些依赖项；
测试会注入外部边界，但仍使用真实的 SDK 路由器。

从经过测试的源代码中复制的两个关键导入如下：

```python
from mcp import types
from mcp.server.mcpserver import Context, MCPServer
```

`Context` 是请求范围内的。它提供当前协议元数据和 MRTR
输入响应。它不是用于保留用户/存储选择以供后续
调用的地方；此外，其协议日志通知辅助函数已弃用，弃用日期为
2026-07-28；请改用 Python 的 `logging` 模块将日志写入 stderr。

`dependencies` 在 [retail.py](../../../../11-MCPServerHandsOnLabs/solution/retail.py) 中打开并关闭 asyncpg
连接池、Entra 凭据和 HTTP 客户端。启动时会拒绝超级用户和
`BYPASSRLS` 运行时角色。按照 [实验 04](../04-Database/README.md) 中的说明，确保
该角色也不是所有者，并且仅具有预期的授权。

## 调用工具前先进行发现

运行 [client.py](../../../../11-MCPServerHandsOnLabs/solution/client.py)，而不是使用旧版初始化流程。
它使用 `Client(..., mode="2026-07-28")` 并明确发送
`client.session.send_discover("2026-07-28")` ，然后 `client.call_tool`.
它使用 `types.DiscoverResult.model_validate`验证响应，采用
该结果，并检查 `client.session.protocol_version` 是否为 `2026-07-28`.
在 SDK 2.3.0 中，固定模式会预加载合成的发现结果：单独调用
`client.session.discover()` 可能会返回该缓存，而不会联系
服务器。显式发送请求才能确认服务器确实支持该功能。

SDK 会构建每个请求专属的保留元数据，并将 Python
snake_case 字段序列化为协议名称。成功的线路响应包含
`resultType: "complete"`；MRTR 响应包含 `resultType: "input_required"`.
不支持的版本会导致 `-32022`，线路测试也观察到了这一点。

不要添加连接/会话初始化选项。存储和日期参数
属于各个请求。本应用特意在本地练习中使用 stdio；
远程 Streamable HTTP 则需要单独的
[授权边界](../02-Security/README.md#design-a-remote-http-authorization-boundary).

## 运行应用

先完成 [设置](../solution/README.md) 并预先配置数据库。
从 `solution`启动，并提供可信的环境变量：

```powershell
.\.venv\Scripts\python.exe client.py
```

这会将服务器作为子进程启动，发现它，并请求
的西雅图报告。 `[2026-01-01, 2027-01-01)`使用合成种子数据时，
报告包含雨衣、两件商品以及收入 `"160.00"`。发生错误时，
客户端会失败，而不是输出空的“成功”结果。

若要让其他主机启动此进程，请将其配置为使用 `server.py`
相同的虚拟环境运行。不要手动向 stdout 输出横幅或诊断
数据；stdio 传输占用 stdout。日志会写入 stderr。

## 检查运行状况和故障

`health(store_id)` 会授权该商店，并通过与数据工具相同的
事务范围路径检查数据库。它不是公开的、未经身份验证的
管理端点。 `schema(store_id)` 会返回/表的列元数据
这些元数据对受限角色可见，但不会返回客户记录内容。

在连接外部服务之前，先运行离线协议测试：

```powershell
.\.venv\Scripts\python.exe -m pytest -q tests\test_protocol.py tests\test_stdio.py
```

测试会通过官方 SDK 路由执行每个工具，并独立检查原始
stdio 协议。它们无法证明实时数据库已准备就绪。

## 动手练习

跟踪 `sales_summary` 装饰器、架构、参数验证、主体
检查、存储库调用和序列化结果。从 `solution`运行
现有的无效请求测试：

```powershell
.\.venv\Scripts\python.exe -m pytest -q tests\test_protocol.py -k invalid_or_unauthorized
```

检查其中的日期范围用例，并确认测试断言没有调用任何依赖项。
比较工具错误与不支持修订版的协议错误。

检查你是否理解：无效日期范围属于工具错误；不支持的
协议版本会在协议边界处被拒绝，并返回 `-32022`.

## 所学内容

SDK 提供协议机制；应用代码则提供边界明确的
操作和授权。 [上一课：数据库设计](../04-Database/README.md) |
[下一课：工具开发](../06-Tools/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免责声明**：
本文件由 AI 翻译服务 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻译完成。尽管我们力求准确，但请注意，自动翻译可能包含错误或不准确之处。原始语言版文件应视为权威来源。对于重要信息，建议使用专业人工翻译。我们对因使用本翻译而产生的任何误解或误释不承担责任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->