# 工具开发

本课程面向 [MCP 规范 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

使用 CPython **3.13.17**, **mcp 2.3.0**, 以及可选的 Inspector **2.18.0**.
所有工具都位于 [规范服务器](../../../../11-MCPServerHandsOnLabs/solution/server.py)中；不要拼凑
零散代码片段来构建第二个应用程序。
预计需要 45–90 分钟，不包括环境设置。请完成
[服务器实现](../05-MCP-Server/README.md) 并安装
[测试依赖项](../solution/README.md#run-without-external-services).

## 学习目标

- 设计具有经过验证参数的工具。
- 实现能够抵御 SQL 注入的数据库访问。
- 提供实用的架构自省功能。
- 构建自定义销售分析。
- 明确呈现错误，并在无法获取数据时降级处理，而不是编造数据。
- 限制工具的工作量并衡量性能。

## 选择精简的契约

| 工具 | 必需的业务参数 | 结果 |
| --- | --- | --- |
| `health` | `store_id` | 数据库就绪状态 |
| `schema` | `store_id` | 可见零售表/列元数据 |
| `sales_summary` | `start`, `end`; `store_id` 由 MRTR 提供或通过 MRTR 选择 | 销售额最高的 50 种产品汇总 |
| `search_products` | `store_id`, `query`；可选的、有界的 `limit`, `mode` | 语义或混合式产品匹配 |
| `recommend_products` | `store_id`，正数 `product_id`；可选的、有界的 `limit` | 相似且已授权的产品，不包括种子产品 |

日期表示一个左闭右开的区间 `[start, end)` 最多为 366 天。搜索
文本长度为 1–1000 个字符；结果数量限制为 1–50。存储标识符的格式
有界，但 <strong>主体的允许列表</strong>, 而非该格式，才授予访问权限。

只读工具注释有助于宿主做出决策，但不会强制执行
权限。真正起作用的是授权、只读事务、仅限 SELECT 的授权、RLS
和参数化查询。

## 用命名查询取代任意 SQL

应用通过明确的
操作支持架构发现和收入分析。模型不能提交 SQL、选择连接
角色、直接设置 RLS 上下文，也不能提供任意标识符。

请查看 `SALES_SQL` 和 `SEARCH_SQL` 中的 [retail.py](../../../../11-MCPServerHandsOnLabs/solution/retail.py).
存储 ID、日期、向量、文本和数量限制都作为绑定值处理。关键字屏蔽列表
或“仅限 SELECT”的字符串检查都不是 SQL 解析器，也不能构成安全边界。

要添加新报告，请指定其业务参数，编写固定查询，
限定其租户关联，并在注册工具之前测试授权和 SQL 参数绑定。
如果标识符必须变化，请将少量明确的枚举值映射到固定 SQL
片段；占位符绑定的是值，而不是 SQL 语法。

## 遵循 MRTR 流程

调用 `sales_summary` 时提供日期，但不提供存储：

```json
{
  "name": "sales_summary",
  "arguments": {
    "start": "2026-01-01",
    "end": "2027-01-01"
  }
}
```

这是工具调用参数对象，不是完整的原始 JSON-RPC 信封。
SDK 会添加当前请求元数据。

服务器返回 `input_required` 其中包含一个 `inputRequests.store` 条目，其
方法为 `elicitation/create` ，并且其 `params.requestedSchema` 是一个对象
架构。兼容的客户端会收集用户选择，然后使用相同的工具和参数重试
调用，并附上 `inputResponses`。如果 SDK 返回了不透明的 `requestState` 值，请原样回传
。

处理程序在 Python 中使用 `ctx.input_responses` 和 `types.ElicitResult` ，而不是
猜测线上格式的 camelCase 属性。它会检查用户是接受、/拒绝/还是取消，
验证所选值，并在查询前重新授权。在提问轮次或取消操作期间，不会进行任何数据库
操作。

当前流程不需要应用级的后续操作句柄：日期仍然是
明确提供的，而且存储答案并非一种能力。不要将重放或
未经请求的输入响应视为授权。如果后续练习增加了
需要审批的操作，请将审批/状态绑定到经过身份验证的调用者和
确切操作；这个存储选择示例并不代表已批准副作用操作。

## 返回事实和有用的错误信息

该报告使用 `CallToolResult` 来提供人类可读的内容，并提供
`structured_content`。其他工具会返回字典，由 SDK 包装在当前结果中。
存储访问被拒、范围无效、缺少嵌入向量或依赖项故障都属于错误，绝不能
伪装成成功但结果为空的回退。

如果嵌入服务发生故障，搜索不会悄悄改为返回关键词结果。
应明确显示故障，以便宿主说明情况、按照明确的
有界策略重试，或选择其他工具。不要向模型泄露提供商响应或
数据库连接详情。

## 练习

在 `solution`中运行 MRTR 和验证测试：

```powershell
.\.venv\Scripts\python.exe -m pytest -q tests\test_protocol.py
```

比较缺少存储、取消存储选择和未获授权的存储调用。
[查看测试源码](../../../../11-MCPServerHandsOnLabs/solution/tests/test_protocol.py)。确认
对于仅获准访问西雅图的主体，选择雷德蒙德不会触及
存储库或提供商。

利用现有的产品库存列，设计一份有界的库存报告。
添加报告之前，先说明授权和输出契约。请根据
真实数据衡量查询性能，不要把小型离线测试的耗时当作负载
测试结果。

检查你是否理解：通过 MRTR 请求存储只是提供输入，
并不代表获得权限。服务器必须先对所选存储进行授权，才能访问
存储库或提供商。

## 你学到了什么

优秀的工具暴露的是业务操作，而不是原始权限。
[上一节：服务器实现](../05-MCP-Server/README.md) |
[下一节：语义搜索](../07-Semantic-Search/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免责声明**：
本文件由 AI 翻译服务 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻译完成。尽管我们力求准确，但请注意，自动翻译可能包含错误或不准确之处。原始语言版文件应视为权威来源。对于重要信息，建议使用专业人工翻译。我们对因使用本翻译而产生的任何误解或误释不承担责任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->