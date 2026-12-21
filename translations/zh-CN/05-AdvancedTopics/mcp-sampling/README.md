# 直接调用模型

本课程面向 [MCP 规范 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
使用 Python **3.13.17**, `mcp` **2.3.0**, `openai` **3.65.0**, 和
`azure-identity` **1.27.1**, 固定在 [requirements.txt](../../../../05-AdvancedTopics/requirements.txt).

**第 5 阶段 · 高级 · 预计用时 60–120 分钟**, 不包括设置、下载、
以及云资源配置。完成 [模块 09](../../09-CaseStudy/README.md)
并准备好 [本地测试环境](../README.md#run-and-validate).
模型提供商提供生成模型响应的服务。
这里使用 Responses API 这一提供商接口来请求生成内容。

## 学习目标

- 为信息提取、解释和头脑风暴选择生成参数。
- 限制输入大小、输出大小、延迟和成本。
- 直接与提供商集成，而不是使用已弃用的 MCP Sampling。
- 区分可复现性目标与模型服务无法提供的保证。
- 将人工审批和提供商凭据置于不可信的模型输入之外。

## 架构

该 [生成服务器](../../../../05-AdvancedTopics/samples/generation_server.py) 提供一个 `generate`
通过官方 MCP SDK 调用已配置的 Microsoft Foundry
模型部署，并使用兼容 OpenAI 的 Responses API。MCP 负责传递
工具请求和结果；它不会选择或运行模型。

| 任务 | 推理力度 | 最大输出令牌数 |
| --- | --- | --- |
| `extract` | `none` | 256 |
| `explain` | `low` | 512 |
| `brainstorm` | `medium` | 768 |

这些是应用程序预设，不是 MCP 字段，也不是普遍受支持的模型
参数。此示例通过 Responses API 使用 GPT-5 推理力度；
请选择同时支持两者的部署。更高的推理力度可能会增加延迟和
推理令牌用量。 `max_output_tokens` 上限包括推理内容和
可见输出，因此预算过小时，响应可能不完整。
不支持的参数必须明确报错；不要悄悄改用其他
模型或移除控制项。

推理力度控制模型进行推理的程度；它不是随机性控制，
也 <strong>不能保证输出具有确定性</strong>. 提供商版本
变化、基础设施和非确定性操作都可能改变响应。
如果支持，请固定部署版本，记录评估输入和提供商
标识符，并比较质量指标，而不是承诺逐字节
复现。

## 使用你的部署运行

调用已配置的模型可能会产生费用；请使用经过授权的部署
并设置预算。

从 `05-AdvancedTopics`开始，安装固定版本的依赖项，使用
`az login`登录，并设置终结点和 <strong>你的实际部署名称</strong>:

```powershell
$env:FOUNDRY_INFERENCE_ENDPOINT = "https://YOUR-RESOURCE.openai.azure.com/openai/v1/"
$env:FOUNDRY_MODEL_DEPLOYMENT = "YOUR-DEPLOYMENT-NAME"
python samples\generation_server.py
```

终结点必须使用 HTTPS，且以 `/openai/v1/`. `DefaultAzureCredential`
获取 Foundry 服务的令牌；工具参数中不会放入 API 密钥或用户访问令牌。
仅授予所需的模型调用角色。
从 MCP 主机运行此 stdio 进程，或将主机配置为启动它。
不要发送包含凭据或个人数据的自由格式提示。

服务器会验证输入长度和任务枚举，转发明确指定的
部署和有界预设，并拒绝不完整或空的提供商
响应。提供商故障会作为 MCP 工具故障返回，而不会被编造为
答案。向付费操作添加自动重试前，请先检查错误和重试策略。
的付费操作。

## 无需云访问即可测试

```powershell
python -m pytest tests\test_providers.py -q
```

测试会注入模拟提供商，并断言实际 SDK 请求参数、
不完整响应处理和错误传播。它们不会测试实时的
Foundry 生成；这需要配置好的部署和凭据。
模拟测试无法证明区域可用性、模型支持情况或实时
授权情况。

## 人工控制

生成设置不等于征得同意，模型调用也不是免费的。请将以下三项
问题分开考虑：

| 关注点 | 讲解位置 |
| --- | --- |
| <strong>成本</strong>: 限制令牌数、延迟、并发量和提供商支出 | [扩展：提供商成本限制](../mcp-scaling/README.md) 以及上面的预设 |
| <strong>同意</strong>: 在工具发送消息、花费资金或修改数据之前进行批准 | [安全实践：评估工具请求](../../02-Security/README.md#practice-assess-a-tool-request) |
| <strong>缺少输入</strong>: 服务器需要用户提供一个非敏感值 | [3.18 多轮往返请求](../../03-GettingStarted/18-multi-round-trip/README.md) |

仅在需要收集缺失输入时使用 3.18。服务器会返回
`resultType: "input_required"` 以及征询请求，客户端
随后会用用户的回答重试原始调用。该回答是输入，并非
花费资金的批准；它也不是 MCP Sampling：本课程直接调用模型
提供商。
使用 stderr 或 OpenTelemetry 记录运行日志；如果要维护协议
日志记录，请遵守调用方为每个请求指定的
`io.modelcontextprotocol/logLevel` 设置，并且未收到该设置时不要发出协议日志。

## 练习

为摘要生成添加一个经过测试的预设，并采用更小的输出预算。在相同输入上对
它进行评估， `explain`测量延迟和回答质量，并
记录部署版本。说明为什么更改推理力度不能保证
正确性或确定性。

## 旧版说明

MCP Sampling 已在 `2026-07-28`中弃用；新实现应直接调用
提供商 API。在维护兼容性期间，采样请求
应使用 MRTR，而不是未经请求的 `sampling/createMessage` 调用。不要在示例中添加
采样功能。

## 检查与回顾

将推理力度设置为 `none` 能保证每次都得到相同的答案吗？
不能。部署和提供商仍可能产生变化。MCP 传递
工具请求；配置的提供商负责生成内容，并必须执行自己的访问和
成本控制。

## 参考资料

- [已弃用的功能](https://modelcontextprotocol.io/specification/2026-07-28/deprecated)
- [Foundry 兼容 OpenAI 的终结点](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/switching-endpoints)

## 接下来

**上一节:** [路由](../mcp-routing/README.md) ·
**下一节:** [扩展](../mcp-scaling/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免责声明**：
本文件由 AI 翻译服务 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻译完成。尽管我们力求准确，但请注意，自动翻译可能包含错误或不准确之处。原始语言版文件应视为权威来源。对于重要信息，建议使用专业人工翻译。我们对因使用本翻译而产生的任何误解或误释不承担责任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->