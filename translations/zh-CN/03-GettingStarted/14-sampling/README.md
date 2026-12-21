# 第 3.14 课迁移到了哪里：询问用户或模型

本课面向 [MCP 规范 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

独立的博客摘要和产品描述示例已
移除。根据 SEP-2577，Sampling 已弃用，即使其负载通过
多轮往返请求 (MRTR)传递也不例外。新的实现应使用
模型提供商的直接 API。请参阅 [已弃用功能注册表](https://modelcontextprotocol.io/specification/2026-07-28/deprecated)
和 [修订日志](https://modelcontextprotocol.io/specification/2026-07-28/changelog).

## 替代方案

选择符合你目标的行：

| 你的目标是…… | 前往 | 原因 |
| --- | --- | --- |
| <strong>询问用户</strong> 以获取缺失的非敏感值 | [3.18 多轮往返请求](../18-multi-round-trip/README.md) | 服务器会返回一个 `input_required` 结果，并附带一个 elicitation 请求；客户端随后会携带用户的回答重试。Python、TypeScript 和 C# 示例均可运行。 |
| <strong>询问模型</strong> 让模型根据你的服务器生成文本 | [5.6 直接调用模型](../../05-AdvancedTopics/mcp-sampling/README.md) | 服务器负责管理提供商配置、成本限制和凭据。这也替代了已删除的直接 LLM 对比内容。 |
| <strong>询问模型</strong> 从你的客户端或宿主发起 | [3.3 LLM 客户端](../03-llm-client/README.md) | 客户端负责管理提供商凭据、模型选择和工具审批。示例涵盖 Python、TypeScript、C#、Java 和 Rust。 |
| <strong>向服务器提供上下文</strong>, 例如要使用哪份文档 | [3.17 无状态核心](../17-stateless-core/README.md) 和 [5.4 显式上下文](../../05-AdvancedTopics/mcp-root-contexts/README.md) | 使用允许列表中的参数、资源 URI 和绑定到调用方的句柄，而不是 Roots 能力。 |

保持续接状态不透明，并原样回传。状态完整性和
过期机制不能取代调用方授权，也无法防止重复写入：
应对每次重试进行授权，并对变更操作使用持久化、绑定到调用方的幂等机制。
这些 [共享的 Python 检查](../tests/python/README.md#protocol-and-security-checks)
保留篡改、过期、请求/调用方绑定和重放测试覆盖，并使用仅用于 elicitation 的
测试夹具。

此处保留这条路径，作为现有书签的替代说明。此处不再提供 Sampling
任务或可运行的 Sampling 示例。

## 接下来

继续了解 [MCP Apps](../15-mcp-apps/README.md) 或返回
[学习路径](../README.md#your-learning-path).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免责声明**：
本文件由 AI 翻译服务 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻译完成。尽管我们力求准确，但请注意，自动翻译可能包含错误或不准确之处。原始语言版文件应视为权威来源。对于重要信息，建议使用专业人工翻译。我们对因使用本翻译而产生的任何误解或误释不承担责任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->