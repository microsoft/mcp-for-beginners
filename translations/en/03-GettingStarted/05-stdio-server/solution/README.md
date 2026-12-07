# MCP stdio server solutions

This lesson targets [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

After the [stdio lesson](../README.md), choose a solution. Each guide explains
its runtime prerequisites and how to run it. Stdio (standard input and output)
connects a client to a local process. Use Streamable HTTP for a separately
hosted server; legacy HTTP+SSE is deprecated.

Choose a runtime:

- [TypeScript](./typescript/README.md)
- [Python](./python/README.md)
- [.NET](./dotnet/README.md)

The solutions demonstrate tools over stdio. Stdio avoids a local HTTP listener
but doesn't replace safe tool implementation or authorization. Follow each
guide's instructions for a client that supports the target protocol.

## What's next

Continue with [Streamable HTTP](../../06-http-streaming/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
This document has been translated using AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). While we strive for accuracy, please be aware that automated translations may contain errors or inaccuracies. The original document in its native language should be considered the authoritative source. For critical information, professional human translation is recommended. We are not liable for any misunderstandings or misinterpretations arising from the use of this translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->