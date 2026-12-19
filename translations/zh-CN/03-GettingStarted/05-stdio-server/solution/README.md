# MCP stdio 服务器解决方案

本课面向 [MCP 规范 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

完成 [stdio 入门课程](../README.md)后，请选择一种解决方案。每份指南都会说明
其运行时前提条件以及如何运行。Stdio (标准输入和输出)
将客户端连接到本地进程。对于单独
托管的服务器，请使用 Streamable HTTP；旧版 HTTP+SSE 已弃用。

选择一种运行时：

- [TypeScript](./typescript/README.md)
- [Python](./python/README.md)
- [.NET](./dotnet/README.md)

这些解决方案演示了通过 stdio 使用工具。Stdio 无需本地 HTTP 侦听器，
但不能取代安全的工具实现或授权。请遵循各
指南中针对支持目标协议的客户端所提供的说明。

## 接下来

继续学习 [Streamable HTTP](../../06-http-streaming/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免责声明**：
本文件由 AI 翻译服务 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻译完成。尽管我们力求准确，但请注意，自动翻译可能包含错误或不准确之处。原始语言版文件应视为权威来源。对于重要信息，建议使用专业人工翻译。我们对因使用本翻译而产生的任何误解或误释不承担责任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->