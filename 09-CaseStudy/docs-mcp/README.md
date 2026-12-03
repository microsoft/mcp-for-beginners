# Case study: Documentation retrieval and study plans with MCP

Bring documentation into your terminal or editor through an MCP tool. This
lesson uses the official Python SDK for documentation search, then reuses that
search capability to build a week-by-week study plan.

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
They start a real local SDK server with a clearly labelled, curated offline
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

Install the requirements using the
[Python setup instructions](./solution/python/README.md), then run from the
`solution/python` directory:

```shell
python scenario1.py --query "Azure Functions"
```

The client transmits `server/discover`, checks `supportedVersions`, lists tools,
and invokes `microsoft_docs_search`. It prints the returned documentation rather
than assuming all text blocks have one vendor-specific JSON structure.

For interactive use, run `python scenario1.py` and enter several queries.
Inspect [`scenario1.py`](./solution/python/scenario1.py) and the shared
[`docs_client.py`](./solution/python/docs_client.py) to follow the request path.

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
python scenario2.py --topic "Azure Functions" --weeks 4
```

The CLI accepts the same topic and duration inputs as the former web-chat
exercise. It retrieves source material for each week and produces Markdown
sections for fundamentals, tutorials, and a final project/review. Omit the
arguments to enter values interactively.

This replaces the Chainlit/Semantic Kernel adapters that held the SDK below
version 2. The lesson retains input handling, reusable MCP integration, weekly
content retrieval, and source-backed output, without adding an LLM deployment
requirement. It does not claim to generate a complete certification syllabus.
Read the implementation in [`scenario2.py`](./solution/python/scenario2.py).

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

Add this configuration to `.vscode/mcp.json`:

```json
{
  "servers": {
    "LearnDocsMCP": {
      "type": "http",
      "url": "https://learn.microsoft.com/api/mcp"
    }
  }
}
```

Follow the [editor walkthrough](./solution/scenario3/README.md) to enable the
tool in Copilot chat and request documentation links. VS Code manages its own
protocol compatibility; do not infer MCP 2026-07-28 support from this JSON.
The editor screenshots illustrate the workflow, not a verified current UI.

## Validation and limitations

The [offline suite](./solution/python/test_scenarios.py) runs actual SDK clients
and servers over loopback HTTP and stdio, without replacing the protocol with
hand-authored responses. Only the documentation provider is injected. It checks
real request metadata/routing headers, CLI output, input bounds, weekly
retrieval, and error propagation.

**UNVERIFIED:** VS Code interactions and authenticated or cloud deployments
were not executed in this module's validation. Live Learn search was checked
separately in explicit legacy mode; it is not modern conformance evidence.

## Additional resources

- [Official Python SDK, v2.3.0](https://github.com/modelcontextprotocol/python-sdk/tree/v2.3.0)
- [Microsoft Learn MCP server](https://github.com/MicrosoftDocs/mcp)
- [MCP 2026-07-28 Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http)
- [Use MCP servers in VS Code](https://code.visualstudio.com/docs/copilot/customization/mcp-servers)

## What's next

- Back to: [Case studies overview](../README.md)
- Continue to: [Module 10: Streamlining AI workflows with Microsoft Foundry Toolkit](../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/README.md)
