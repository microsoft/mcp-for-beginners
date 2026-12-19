# 使用 Azure 内容安全实现高级 MCP 安全

本课程面向 [MCP 规范 2026-07-28][mcp-spec].
在添加内容检查之前，请先应用当前的 [授权要求](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)
以及 [安全最佳实践](https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices)
内容过滤是一层防御措施，
并不能证明某项操作已获授权，也不能证明工具输出是安全的。

[mcp-spec]: https://modelcontextprotocol.io/specification/2026-07-28/

**级别:** 初级到中级概念。 **预计耗时:** 20 分钟，
不包括设置时间。

**先决条件:** 请先完成 [安全课程](./README.md) 。一次
<strong>越狱尝试</strong> 试图诱使 AI 系统忽略其安全防护措施。
内容检查会检查文本中的风险；它不会决定调用方
是否拥有权限。理解这一概念无需 Azure 帐户或部署。

## 学习目标

阅读本概念后，你将能够：

- 描述内容检查如何帮助识别有风险的文本。
- 解释为什么检查通过并不能取代授权。

关于 JWT 和 MRTR，请参阅 [高级术语](./README.md#terms-for-the-advanced-references).

> **涉及的 OWASP MCP 风险**: [MCP06 - 意图流劫持](https://microsoft.github.io/mcp-azure-security-guide/mcp/mcp06-prompt-injection/)

Azure 内容安全提供了多种强大的工具，可增强 MCP 实现的安全性。如需亲自实践实现，请参阅 [MCP 安全峰会研讨会 (Sherpa)](https://azure-samples.github.io/sherpa/) 营地 3：I/O 安全。

## Prompt Shields

Microsoft 的 AI Prompt Shields 有助于检测直接和间接的提示注入
尝试，方式包括：

1. <strong>高级检测</strong>: 使用机器学习识别内容中嵌入的恶意指令。
2. <strong>聚焦标记</strong>: 转换输入文本，帮助 AI 系统区分有效指令和外部输入。
3. <strong>分隔符和数据标记</strong>: 标记可信数据和不可信数据之间的边界。
4. <strong>内容安全集成</strong>: 与 Azure AI 内容安全协同工作，以检测越狱尝试和有害内容。
5. <strong>持续更新</strong>: Microsoft 会定期更新防护机制，以应对新出现的威胁。

## 在 MCP 中实现 Azure 内容安全

应用程序可以结合多种控制措施：
- 处理前扫描输入
- 返回前验证输出
- 使用阻止列表拦截已知的有害模式
- 利用 Azure 持续更新的内容安全模型

## 维护请求边界和信任边界

分别授权每个请求。验证所需的 `_meta` 字段
以及 HTTP `MCP-Protocol-Version`, `Mcp-Method`，并在分派前验证适用的 `Mcp-Name`
标头。MCP 不存在握手或协议会话。
使用 `server/discover`、显式工具参数以及与主体绑定的状态
句柄，具体如 [模块检查清单](./README.md#secure-the-current-request-model).

所述。即使分类器判定检索到的文档和工具输出
可以接受，仍应将其视为不可信数据。限制工具权限，严格限制文件系统访问，
并要求敏感操作获得批准。检测器可能会漏掉注入；
它绝不能授予新的权限，也不能取代 JWT/范围验证。
MRTR 重试需要重新进行授权和内容检查。

## 检查你的理解

已获授权的调用方请求对检索到的文档进行摘要。内容检查服务
没有标记该文档，但文档中包含一条指令，要求将其他文件
发送到别处。助手应该发送这些文件吗？

**答案:** 不应该。检测器可能会漏掉攻击，检查通过也不会
授予发送文件的权限。应将该文档视为不可信内容，并单独
授权拟议的操作；在适当情况下，还应请求批准。

## Azure 内容安全资源

若要详细了解如何在 MCP 服务器中实现 Azure 内容安全，请参阅以下官方资源：

1. [Azure AI 内容安全文档](https://learn.microsoft.com/azure/ai-services/content-safety/) - Azure 内容安全的官方文档。
2. [Prompt Shield 文档](https://learn.microsoft.com/azure/ai-services/content-safety/concepts/jailbreak-detection) - 了解如何防范提示注入攻击。
3. [内容安全 API 参考](https://learn.microsoft.com/rest/api/contentsafety/operation-groups) - 内容安全实现的详细 API 参考。
4. [快速入门：使用 C 实现 Azure 内容安全#](https://learn.microsoft.com/azure/ai-services/content-safety/quickstart-text?pivots=programming-language-csharp) - 使用 C 的快速实现指南#.
5. [内容安全客户端库](https://learn.microsoft.com/azure/ai-services/content-safety/quickstart-text) - 适用于各种编程语言的客户端库。
6. [检测越狱尝试](https://learn.microsoft.com/azure/ai-services/content-safety/concepts/jailbreak-detection) - 有关检测和防止越狱尝试的具体指南。
7. [Azure AI 安全最佳实践](https://learn.microsoft.com/azure/security/fundamentals/ai-security-best-practices) - 深度防御指南，包括内容过滤和 Prompt Shields。

如需更深入的实现说明，请参阅我们的 [Azure 内容安全实现指南](./azure-content-safety-implementation.md).

## 要点

内容检查有助于识别有风险的文本，但不会将不可信内容
转变为已获授权的指令。

## 下一步

- 上一项： [安全课程](./README.md)
- 可选的下一步： [Azure 内容安全实现模式](./azure-content-safety-implementation.md)
- 返回： [安全模块概览](./README.md)
- 继续核心学习路径： [简单身份验证](../03-GettingStarted/11-simple-auth/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免责声明**：
本文件由 AI 翻译服务 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻译完成。尽管我们力求准确，但请注意，自动翻译可能包含错误或不准确之处。原始语言版文件应视为权威来源。对于重要信息，建议使用专业人工翻译。我们对因使用本翻译而产生的任何误解或误释不承担责任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->