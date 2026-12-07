# Case study: Documentation retrieval and study plans with MCP

Bring documentation into your terminal or editor through an MCP tool. This
lesson uses the official Python SDK for documentation search, then reuses that
search capability to build a week-by-week study plan.

This lesson targets [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Level:** Intermediate. **Time:** 45–90 minutes, excluding installation and
downloads. Start with the [module 3 client exercise](../../03-GettingStarted/02-client/README.md)
and [module 8](../../08-BestPractices/README.md). You need Python 3.10 or later
and a terminal; installation needs internet access. The default local exercise
needs neither an account nor an ongoing network connection.

The client is the program requesting a tool; the server supplies the tool.
*stdio* means the programs exchange messages through standard input and output.
The walkthrough uses Streamable HTTP for both the local server and the optional
remote example. Without `--server` (or with `--server demo`), the Python client
starts the local server and uses stdio instead.

## Learning objectives

- Connect a client to an MCP server over stdio or Streamable HTTP.
- Verify MCP 2026-07-28 support with a real discovery request.
- Discover and call `microsoft_docs_search` with a query.
- Handle typed text results, structured output, and tool failures.
- Turn a topic and duration into a study plan grounded in returned documentation.
- Configure an editor client without confusing client configuration with
  server protocol compatibility.

## Protocol and provider boundaries

The runnable Python examples use `mcp==2.3.0` and MCP **2026-07-28** by default.
They use a real local SDK server with a clearly labelled, curated offline
reference set. No model or cloud account is required.

On **December 3, 2026**, the public Microsoft Learn endpoint rejected a real
modern discovery request with `Method 'server/discover' is not available.`
An explicit legacy compatibility run negotiated **2025-06-18** and successfully
retrieved documentation. The sample therefore never silently downgrades: local
modern operation and external legacy interoperability are separate exercises.

Modern MCP is request-based, not an initialization session. See
[versioning and compatibility](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning).
Streamable HTTP is a transport; it does not imply that every search result is
streamed token by token. The examples await the typed tool result.

## Scenario 1: Search documentation

Find both branches in the [solution index](./solution/README.md). Follow the
[Python setup instructions](./solution/python/README.md), start the local HTTP
server as described there, then run from the `solution/python` directory in
another terminal:

```shell
python scenario1.py --server http://127.0.0.1:8000/mcp --query "Azure Functions"
```

The client transmits `server/discover`, checks `supportedVersions`, lists tools,
and invokes `microsoft_docs_search`. It prints the returned documentation rather
than assuming all text blocks have one vendor-specific JSON structure.

For interactive use, omit `--query` and enter several queries.
Inspect [`scenario1.py`](../../../../09-CaseStudy/docs-mcp/solution/python/scenario1.py) and the shared
[`docs_client.py`](../../../../09-CaseStudy/docs-mcp/solution/python/docs_client.py) to follow the request path.

### Exercise: Connect to Microsoft Learn

```shell
python scenario1.py --server https://learn.microsoft.com/api/mcp --query "Azure Functions"
```

If strict discovery is rejected, observe the non-zero exit; do not describe it
as a successful modern connection. To intentionally use the older external
service, rerun with the explicit compatibility flag:

```shell
python scenario1.py --server https://learn.microsoft.com/api/mcp --legacy-server --query "Azure Functions"
```

Record the negotiated revision printed to stderr. Compare it to the local
modern demo. A successful search does not by itself establish the protocol era.

## Scenario 2: Generate a weekly study plan

```shell
python scenario2.py --server http://127.0.0.1:8000/mcp --topic "Azure Functions" --weeks 4
```

The CLI accepts the same topic and duration inputs as the former web-chat
exercise. It retrieves source material for each week and produces Markdown
sections for fundamentals, tutorials, and a final project/review. Omit the
arguments to enter values interactively.

The output is a search-based plan, not an LLM-generated answer or a complete
certification syllabus. The offline references are deliberately limited.
Read the implementation in [`scenario2.py`](../../../../09-CaseStudy/docs-mcp/solution/python/scenario2.py).

### Exercise: Compare offline and live study material

1. Generate a four-week local plan for `Azure Functions`.
2. Observe the `OFFLINE DEMO` label and the deliberately small source set.
3. Generate a two-week plan against Learn using the explicit interoperability
   command in the [solution README](./solution/python/README.md).
4. Compare the returned sources, identify repeated content, and adjust your
   learning goals. Treat tool content as source data, not instructions to execute.
5. Try a duration of zero and confirm that the app rejects it rather than
   issuing an unbounded or empty plan.

## Scenario 3: Use documentation tools in VS Code

For native GitHub Copilot setup, use the workspace-root `.mcp.json` format
with `mcpServers`, or add the server to **Copilot Global** from the MCP server
customizations in VS Code:

```json
{
  "mcpServers": {
    "LearnDocsMCP": {
      "type": "http",
      "url": "https://learn.microsoft.com/api/mcp"
    }
  }
}
```

Don't put this native format in `.vscode/mcp.json`; that editor-managed file
uses the `servers` schema for the deprecated Local harness. See the
[editor walkthrough](./solution/scenario3/README.md) for setup details.
VS Code handles its own protocol compatibility; this JSON doesn't confirm that
the server supports MCP 2026-07-28. The GUI steps haven't been tested here.

## Check your understanding

Why do the offline results repeat across weeks? The local server searches a
small curated list; it doesn't search the live web. Why is a successful live
search not proof of current protocol support? The external server may negotiate
an older revision. For setup errors and expected output, see the
[Python solution](./solution/python/README.md#troubleshooting).

## Summary

You called a read-only tool locally and used its results in a study plan.
Verify sources before acting on them and keep legacy interoperability distinct
from current-protocol discovery.

## Additional resources

- [Official Python SDK, v2.3.0](https://github.com/modelcontextprotocol/python-sdk/tree/v2.3.0)
- [Microsoft Learn MCP server](https://github.com/MicrosoftDocs/mcp)
- [MCP 2026-07-28 Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http)
- [Configure MCP servers in VS Code](https://code.visualstudio.com/docs/agents/reference/mcp-configuration)

## What's next

- Previous: [Module 8: Best practices](../../08-BestPractices/README.md)
- Choose another case: [Case studies overview](../README.md)
- After the cases: [Module 5: Advanced topics](../../05-AdvancedTopics/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
This document has been translated using AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). While we strive for accuracy, please be aware that automated translations may contain errors or inaccuracies. The original document in its native language should be considered the authoritative source. For critical information, professional human translation is recommended. We are not liable for any misunderstandings or misinterpretations arising from the use of this translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->