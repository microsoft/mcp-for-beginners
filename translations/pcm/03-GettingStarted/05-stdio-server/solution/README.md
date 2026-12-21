# MCP stdio server solution dem

Dis lesson dey target [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

After di [stdio lesson](../README.md), choose one solution. Each guide dey explain
im runtime requirements and how to run am. Stdio (standard input and output)
dey connect client to local process. Use Streamable HTTP for server wey dem
host separately; dem don deprecate legacy HTTP+SSE.

Choose runtime:

- [TypeScript](./typescript/README.md)
- [Python](./python/README.md)
- [.NET](./dotnet/README.md)

Di solutions show tools wey dey work through stdio. Stdio no need local HTTP listener
but e no replace safe tool implementation or authorization. Follow each
guide instruction for client wey dey support di protocol wey dem target.

## Wetin dey next

Continue with [Streamable HTTP](../../06-http-streaming/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dis document don translate wit AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). Even tho we dey try make am correct, abeg make you know say automated translation fit get errors or mistakes. Di original document for dia own language na im be di correct source. For important info, make person wey sabi human translation do am. We no go responsible for any misunderstanding or wrong understanding wey fit happen because of dis translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->