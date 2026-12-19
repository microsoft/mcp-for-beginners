# 使用 MCP 实现 Azure 内容安全

本课程面向 [MCP 规范 2026-07-28][mcp-spec].
应用当前的 [授权要求](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)
以及 [官方安全最佳实践](https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices).
本文介绍一种集成模式，而不是可运行的 Azure SDK 实现。
随附的本地授权示例不会部署任何 Azure 资源。

[mcp-spec]: https://modelcontextprotocol.io/specification/2026-07-28/

**级别:** 中级设计参考。 **预计用时:** 20 分钟，
不包括设置时间。

**先决条件:** 阅读 [Azure 内容安全概念](./azure-content-safety.md)
并完成 [安全课程](./README.md). <strong>中间件</strong> 是指
作为请求处理一部分运行的代码；而 <strong>分类器</strong> 会分析内容是否存在
潜在风险。分类器的结果不会授予授权。有关 OAuth
[高级术语](./README.md#terms-for-the-advanced-references) 请求术语，
本页介绍检查应放置的位置；它不是可运行的
Azure SDK 实现。请使用链接中的 Azure 快速入门来设置服务。

## 学习目标

阅读此设计参考后，你将能够：

- 在请求流中安排内容检查和授权。
- 说明必需的检查超时时应采取的措施。

> **应对的 OWASP MCP 风险**: [MCP06 - 意图流劫持](https://microsoft.github.io/mcp-azure-security-guide/mcp/mcp06-prompt-injection/)

为了增强 MCP 对提示注入、工具投毒以及其他 AI 特定漏洞的防护，强烈建议集成 Azure 内容安全。此实现指南与以下内容保持一致： [MCP 安全峰会研讨会 (Sherpa)](https://azure-samples.github.io/sherpa/) 训练营 3：I/O 安全。

## 与 MCP 服务器集成

要将 Azure 内容安全集成到 MCP 服务器中，请在请求处理管道中将内容安全筛选器添加为中间件：

1. 在服务器启动期间初始化筛选器。
2. 对每个请求进行身份验证，验证范围和参数，并检查其
   `Host`, `Origin`、保留 `_meta`以及镜像的 HTTP 标头。
3. 在执行工具之前检查不可信内容。确保操作权限
   独立于内容分类器的判断。
4. 在返回外发内容之前进行检查，包括从下游工具
   获取的内容。保留协议的 `resultType` 封装。
5. 记录经过脱敏的安全事件，并针对策略违规发出警报，但不要
   记录令牌、个人数据或敏感内容原文。
6. 检查失败时，停止受保护的操作并返回明确的
   错误。绝不要假定安全检查已通过而继续执行。

MCP `2026-07-28` 没有初始化握手或协议会话。请使用
`server/discover` 以及显式参数或与主体绑定的句柄。对于
MRTR，在每次重试时重新授权并检查内容；在使用受保护的
`requestState` 之前先验证它。请参阅
[请求模型检查清单](./README.md#secure-the-current-request-model).

内容检查有助于识别不安全或具有对抗性的文本，但无法
保证能够检测出工具投毒、数据泄露或有害内容。
应将工具完整性检查、访问控制和输出处理作为单独的
防御措施。

## 检查故障路径

假设检查服务在工具执行某项策略要求必须检查的操作之前超时
。此时应停止该操作并返回明确的错误，
而不是将超时视为检查通过。只有在新请求获得授权且检查成功后，
才重试。

## Azure 内容安全集成最佳实践

1. <strong>自定义阻止列表</strong>: 专门针对 MCP 注入模式创建自定义阻止列表
2. <strong>严重性调优</strong>: 根据具体用例和风险承受能力调整严重性阈值
3. <strong>全面覆盖</strong>: 对所有输入和输出应用内容安全检查
4. <strong>缓存</strong>: 根据内容、策略/模型版本和
   租户边界对检查结果进行键控。遵循 `ttlMs`/`cacheScope` MCP 结果的相关要求；不要重复使用
   其他主体缓存的内容或授权决策。
5. <strong>失败行为</strong>: 对于要求检查的操作，应采用故障关闭策略，
   在服务超时或不可用时返回明确的错误
6. <strong>用户反馈</strong>: 因安全问题阻止内容时，向用户提供清晰的反馈
7. <strong>持续改进</strong>: 根据新出现的威胁定期更新阻止列表和模式

分类器无法可靠地防止所有提示注入。应将已接受的
内容视为不可信内容，实施最小权限原则，在解析符号链接后
限制文件系统访问，并对敏感操作保留人工审批。

## 其他资源

### OWASP MCP 安全指南
- [OWASP MCP Azure 安全指南](https://microsoft.github.io/mcp-azure-security-guide/) - 包含全面的 OWASP MCP 十大风险及 Azure 实现方案
- [MCP06 - 提示注入](https://microsoft.github.io/mcp-azure-security-guide/mcp/mcp06-prompt-injection/) - 详细的提示注入缓解模式
- [MCP 安全峰会研讨会](https://azure-samples.github.io/sherpa/) - 动手实践营 3：I/O 安全涵盖内容安全

### Azure 文档
- [Azure 内容安全概述](https://learn.microsoft.com/azure/ai-services/content-safety/)
- [Prompt Shields 文档](https://learn.microsoft.com/azure/ai-services/content-safety/concepts/jailbreak-detection)
- [Azure AI 内容安全快速入门](https://learn.microsoft.com/azure/ai-services/content-safety/quickstart-text)

## 要点

将内容检查作为单独的层，并在必需的检查失败时停止
受保护的操作。继续对请求进行授权并限制工具访问。

## 接下来

- 上一页： [Azure 内容安全概念](./azure-content-safety.md)
- 返回： [安全课程](./README.md)
- 继续核心学习路径： [简单身份验证](../03-GettingStarted/11-simple-auth/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免责声明**：
本文件由 AI 翻译服务 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻译完成。尽管我们力求准确，但请注意，自动翻译可能包含错误或不准确之处。原始语言版文件应视为权威来源。对于重要信息，建议使用专业人工翻译。我们对因使用本翻译而产生的任何误解或误释不承担责任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->