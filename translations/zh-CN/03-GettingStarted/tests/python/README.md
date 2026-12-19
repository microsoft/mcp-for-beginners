# 验证模块 03 Python 示例

本课面向 [MCP 规范 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
使用 CPython **3.13.17** 和 MCP Python SDK **2.3.0**.

## 学习内容

将此可选的中级参考资料与
[测试和调试](../../08-testing/README.md).
它计入该课程 45–90 分钟的预估时长，不包括环境设置。
你将运行 Python 示例检查，并区分真实 MCP 流量与
模拟的提供方响应。

## 先决条件

完成 [Python 第一个服务器](../../01-first-server/solution/python/README.md)
并阅读 [模块 02](../../../02-Security/README.md) ，然后再学习授权
示例。若要复习客户端、工具和传输方式，请参阅
[核心概念](../../../01-CoreConcepts/README.md)。在仓库
根目录中启动，并激活“第一个服务器”课程所用的虚拟环境。运行
`python --version` 以确认解释器。

## 检查的工作方式

一个 <em>测试夹具</em> 会准备测试并在之后清理。这些夹具会启动
本地服务器并生成临时签名密钥。模型
提供方是模拟的；对 MCP 服务器的请求是真实的。你不需要
云帐户或访问令牌。

## 运行测试套件

### 步骤 1：安装测试包

在已激活的环境中运行：

```powershell
python -m pip install -r 03-GettingStarted/tests/python/requirements.txt
```

### 步骤 2：运行两组测试

将两个目录传给 pytest，以便检查示例和计算器：

```powershell
python -m pytest -q `
  -W error::DeprecationWarning -W error::mcp.MCPDeprecationWarning `
  03-GettingStarted/tests/python 03-GettingStarted/samples/python
```

成功运行后会以 pytest 的 `passed` 数量结束，且没有失败项。如果
pytest 无法导入某个包，请使用 `python -m pip --version` 检查
环境，然后重做步骤 1。如果测试失败，请在步骤 2 中使用
`-x` 重新运行，以便在首次失败处停止并查看测试名称。

## 按示例根目录划分的覆盖范围

以下所有路径均相对于 `03-GettingStarted`。有关令牌术语，
(JWT 和用于验证令牌的公钥)，请参阅
[简单身份验证](../../11-simple-auth/README.md).
MRTR 指 [多轮往返请求][mrtr]：
服务器可以向客户端请求更多输入。

[mrtr]: ../../../05-AdvancedTopics/mcp-protocol-features/README.md

| 示例根目录 | 覆盖范围 |
| --- | --- |
| `01-first-server/solution/python` | 发现功能、两个工具和一个模板 |
| `02-client/solution/python` | 从其自身目录之外启动的客户端；通过 stdio 进行的可选代码查找 |
| `03-llm-client/solution/python` | 返回给模拟模型的工具结果 |
| `05-stdio-server/solution/python` | 四个工具和无效参数 |
| `06-http-streaming/solution/python` | 进度、路由和 HTTP 标头 |
| `10-advanced/code/python` | 工具定义、验证和客户端 |
| `11-simple-auth/code/basic/python` | 令牌验证和 `mcp:read` |
| `11-simple-auth/code/jwt-lab/python` | 令牌签名；没有 MCP 服务器 |
| `11-simple-auth/solution/python` | 令牌验证和 `Admin.Write` |
| `16-foundry-toolbox/python` | 针对本地替身的 Bearer 标头、工具列表和审批元数据；不涉及 Azure |
| `samples/python` | 计算器工具、除以零和客户端 |

某些示例会共用辅助程序：两个身份验证示例使用相同的
令牌检查。
在步骤 2 中运行这两个路径，以便既测试共享代码，也测试
计算器。该测试套件还会编译所选课程的 Python 代码片段
并离线运行测试示例和 Toolkit 计算器。

## 协议和安全检查

发现功能会询问服务器支持什么。客户端会固定 `mode="2026-07-28"`,
发送实际的 `server/discover` 并附带
`client.session.send_discover("2026-07-28")`，验证 `DiscoverResult`，然后
采用它。在此 SDK 中， `session.discover()` 缓存结果由固定模式安装
的合成结果。自动回退到旧版机制和
合成结果都不能证明支持现代协议。
其他测试会直接检查消息。它们会检查结果类型、
结果是否可以重复使用、重复获取的工具列表是否保持
相同顺序，以及不受支持的版本是否返回 `-32022`.
这些测试会使用工具、资源和资源模板。这些
服务器不提供提示。

HTTP 检查要求 POST 请求具有匹配的版本/方法/名称元数据，且不包含
旧版初始化、会话标头或独立 GET 流。
授权测试会区分缺失或无效的凭据 (401)
与无权执行该操作的凭据 (403)。它们还会
检查签名、过期时间，以及令牌的签发者和预期接收方。
MRTR 测试使用 [`mrtr_fixture.py`](../../../../../03-GettingStarted/tests/python/mrtr_fixture.py)，这是一个仅用于测试的
elicitation 服务器，取代已移除的 Sampling 示例。测试会执行
真实的 stdio 和 HTTP 调用、审批/拒绝/取消、篡改、过期、
参数变更、拒绝跨工具和跨调用方的延续，以及
相同请求的重放。经过身份验证的主体测试仍使用身份验证解决方案中的真实 JWT
验证器。

## 限制

该测试套件不会检查真实的模型提供方、登录或部署。
测试夹具会将记录保存在内存中；重启后这些数据会丢失。
密封状态无法阻止相同请求的重放创建另一条
记录。生产环境中的变更需要持久化、绑定调用方的幂等性以及
按操作进行授权。此夹具不是部署示例。

延伸阅读： [官方 SDK 测试](https://py.sdk.modelcontextprotocol.io/get-started/testing/),
[MRTR](https://py.sdk.modelcontextprotocol.io/handlers/multi-round-trip/),
和 [授权](https://py.sdk.modelcontextprotocol.io/run/authorization/).

## 检查理解情况

如果模型客户端测试通过，它检查的是哪条路径？模拟模型
可以请求工具，并通过真实的 MCP 客户端和服务器
获得其结果。它没有测试你的实时提供方帐户。

## 总结和下一步

你可以使用本地检查来测试工具、传输方式和授权，
而无需向提供方发送数据。返回到
[测试和调试](../../08-testing/README.md) 以设计你自己的检查。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免责声明**：
本文件由 AI 翻译服务 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻译完成。尽管我们力求准确，但请注意，自动翻译可能包含错误或不准确之处。原始语言版文件应视为权威来源。对于重要信息，建议使用专业人工翻译。我们对因使用本翻译而产生的任何误解或误释不承担责任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->