# 在不更改 MCP 的情况下适配传输方式

本课程基于 [MCP 规范 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
使用 Python **3.13.17** 和官方 `mcp` SDK **2.3.0**, 固定在
[requirements.txt](../../../../05-AdvancedTopics/requirements.txt).

**阶段 5 · 高级 · 预计 60–120 分钟**, 不包括环境设置、下载、
和云资源配置。请先完成 [模块 09](../../09-CaseStudy/README.md)
并准备好 [本地测试环境](../README.md#run-and-validate).
传输方式负责在客户端和服务器之间传递 MCP 消息。
毒消息会反复处理失败，因此需要明确的
处理策略，而不是无休止地重试。
幂等操作可以重复执行，而不会产生额外影响。
服务器发送事件 (SSE) 是一种服务器通过 HTTP 发送事件的方式。
JSON-RPC 是请求和响应所使用的消息格式。
多轮往返请求 (MRTR) 允许服务器在客户端
使用响应重试操作之前请求输入。

## 学习目标

- 区分 JSON-RPC/和 MCP 语义与传输方式的消息传递机制。
- 实现有界队列、响应关联和取消清理。
- 保留每个请求的元数据和当前的发现行为。
- 评估 Event Grid/和 Event Hubs 设计，不臆造 SDK 接口。
- 当需要互操作的客户端连接时，优先使用标准传输方式。

## 运行示例

此 [队列传输示例](../../../../05-AdvancedTopics/samples/queue_transport.py) 展示了
适配器边界。它使用公开的底层 `Server` 回调、
官方 SDK 内存流，以及 `ClientSession`.

来自 `05-AdvancedTopics`:

```powershell
python samples\queue_transport.py
python -m pytest tests\test_advanced.py -q
```

队列示例会列出一个 `echo` 工具并打印 `Bounded queue transport`.
测试会报告通过/和失败的摘要。如果 `mcp` 无法导入，请激活
模块设置中指定的 [环境](../README.md#run-and-validate).

两个有界的单消息队列传递 `SessionMessage` 客户端和服务器之间的对象。SDK 负责处理请求 ID、发现、版本元数据、
架构和响应封装。适配器会在任务组中启动服务器，
并在连接关闭时取消并
等待服务器任务结束。负载验证会/将回显输入限制为 1,000 个字符。
这是一种进程内教学用传输方式，

而不是 **代理的线缆格式、**, 持久队列或分布式授权机制。它并未声称支持
Event Grid、Event Hubs、Kafka 或 Pulsar 连接。真正的网络适配器
必须独立序列化和验证帧，并对通信对端进行身份验证。
保留当前契约

## 每个请求都是自包含的；发现操作不会创建会话。

使用
、每个请求的版本和客户端功能，以及 `server/discover`作为结果。稳定列表包含当前缓存提示。保持
`resultType` 传输方式的消息标识与 JSON-RPC 请求 ID 相互独立。
传递与发起操作相关的请求级进度和诊断通知。返回 MRTR

结果，并处理
客户端的重试，而不是主动发起反向 RPC。验证任何 `input_required` 续接状态，不要根据队列分区推断授权。
持久代理的至少一次投递并不意味着具有副作用的工具能实现
恰好一次执行。定义应用程序级幂等性、重复抑制、有界

保留期限、截止时间、取消以及毒消息处理方式。在结果不确定后
重新投递时，不得悄然重复执行付费操作。
标准 HTTP 替代方案
此

## HTTP 示例

使用官方的 Streamable HTTP [传输方式，并检查环回 Host](../../../../05-AdvancedTopics/samples/http_server.py) 和 Origin。请从模块目录运行：
当前 POST 请求会携带/以及在必要时携带

```powershell
python samples\http_server.py
```

。 `Mcp-Method` 和请求体元数据必须一致。GET 流、SSE 事件 `Mcp-Name` ID、
`MCP-Protocol-Version` 重新投递和协议会话标头都不属于
当前传输方式。长期运行的变更通知使用经明确选择启用的 `Last-Event-ID` POST 流。
本地算术服务器刻意不进行身份验证，也不包含受保护的数据。在
`subscriptions/listen` 设计受保护的远程部署之前，请先使用

OAuth 示例。
Event Grid 和 Event Hubs 设计练习 [在边缘保留标准 MCP 端点，并通过工具使用代理，](../mcp-oauth2-demo/README.md) 除非客户端和服务器都刻意实现相同的自定义
传输方式。这样既能保持客户端互操作性，也能将代理

## 的投递语义与协议行为隔离开来。

对于 Event Grid，请确定 Webhook 如何在工具完成前单独确认收到事件，
如何检测重复事件，以及在哪里可以
获取回复。对于 Event Hubs，请定义分区键、使用者检查点、
顺序和保留期限。在这两种设计中，都应使用托管凭据、最小

权限、加密、安全遥测和逐操作授权。
测试乱序投递、重复投递、超大消息、
取消、过期请求和回复丢失。在有界工作负载下测量延迟和队列
深度。队列示例中的测试不能证明实时
Azure 代理投递、部署或性能；这些都需要预配资源

并进行单独测试。
检查与回顾
进程内队列示例能否提供持久投递？不能。它的有界
队列演示了单个进程中的消息交换和清理。分布式
适配器需要独立验证身份验证、投递和重放

## 行为，同时保留 MCP 请求和响应契约。

参考资料
传输要求
Streamable HTTP
Python SDK v2.3.0

## 接下来

- [上一页](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports)
- [上下文工程](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http)
- [下一页](https://github.com/modelcontextprotocol/python-sdk/tree/v2.3.0)

## 协议功能

**上一页:** [上下文工程](../mcp-contextengineering/README.md) ·
**下一页:** [协议功能](../mcp-protocol-features/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免责声明**：
本文件由 AI 翻译服务 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻译完成。尽管我们力求准确，但请注意，自动翻译可能包含错误或不准确之处。原始语言版文件应视为权威来源。对于重要信息，建议使用专业人工翻译。我们对因使用本翻译而产生的任何误解或误释不承担责任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->