# Case study: How to find documentation and make study plans with MCP

Bring documentation come your terminal or editor through one MCP tool. Dis
lesson use official Python SDK to search documentation, then use dat same
search ability to build study plan wey go week by week.

Dis lesson dey target [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Level:** Intermediate. **Time:** 45–90 minutes, no count installation and
downloads. Start with di [module 3 client exercise](../../03-GettingStarted/02-client/README.md)
and [module 8](../../08-BestPractices/README.md). You need Python 3.10 or later
and terminal; installation need internet access. Di default local exercise
no need account or ongoing network connection.

Di client na di program wey dey request tool; di server na im dey provide di tool.
*stdio* mean say di programs dey exchange messages through standard input and output.
Di walkthrough dey use Streamable HTTP for both di local server and di optional
If you no use `--server` (or if you use `--server demo`), di Python client
go start di local server and use stdio instead.

## Wetín You Go Learn

- Connect client to MCP server through stdio or Streamable HTTP.
- Use real discovery request confirm say e support MCP 2026-07-28.
- Find and call `microsoft_docs_search` with query.
- Handle typed text results, structured output, and tool failures.
- Turn topic and duration into study plan wey dey based on documentation wey e return.
- Set up editor client without mixing client configuration with
  server protocol compatibility.

## Protocol and provider boundaries

Di Python examples wey you fit run dey use `mcp==2.3.0` and MCP **2026-07-28** by default.
Dem use real local SDK server wey get curated offline reference set wey dem label clearly. No model or cloud account dey required.
No model or cloud account dey required.

On **December 3, 2026**, di public Microsoft Learn endpoint reject real
modern discovery request with `Method 'server/discover' is not available.`
One clear legacy compatibility run negotiate **2025-06-18** and successfully
collect documentation. So, di sample no dey silently downgrade: local
modern operation and external legacy interoperability na two separate exercises.

Modern MCP dey work with requests, e no be initialization session. See
[versioning and compatibility](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning).
Streamable HTTP na transport; e no mean say every search result dey stream
token by token. Di examples dey wait for typed tool result.

## Scenario 1: Search documentation

Find both branches inside di [solution index](./solution/README.md). Follow di
[Python setup instructions](./solution/python/README.md), start di local HTTP
server as dem describe there, then run am from di `solution/python` directory inside
another terminal:

```shell
python scenario1.py --server http://127.0.0.1:8000/mcp --query "Azure Functions"
```

Di client dey send `server/discover`, check `supportedVersions`, list tools,
and call `microsoft_docs_search`. E dey print di documentation wey e return instead
of assuming say all text blocks get one JSON structure wey belong to one vendor.

For interactive use, leave out `--query` and enter some queries.
Check [`scenario1.py`](../../../../09-CaseStudy/docs-mcp/solution/python/scenario1.py) and di shared
[`docs_client.py`](../../../../09-CaseStudy/docs-mcp/solution/python/docs_client.py) to follow di request path.

### Exercise: Connect to Microsoft Learn

```shell
python scenario1.py --server https://learn.microsoft.com/api/mcp --query "Azure Functions"
```

If strict discovery get rejected, notice di non-zero exit; no describe am
as successful modern connection. If you really want use di older external
service, run am again with di explicit compatibility flag:

```shell
python scenario1.py --server https://learn.microsoft.com/api/mcp --legacy-server --query "Azure Functions"
```

Write down di negotiated revision wey e print for stderr. Compare am with di local
modern demo. Successful search no prove by itself which protocol era e dey use.

## Scenario 2: Make weekly study plan

```shell
python scenario2.py --server http://127.0.0.1:8000/mcp --topic "Azure Functions" --weeks 4
```

Di CLI dey accept di same topic and duration inputs like di old web-chat
exercise. E dey collect source material for every week and produce Markdown
sections for fundamentals, tutorials, and final project/review. Leave out di
arguments to enter values by hand.

Di output na plan wey dey based on search, no be answer wey LLM generate or complete
certification syllabus. Di offline references get small limit by design.
Read di implementation inside [`scenario2.py`](../../../../09-CaseStudy/docs-mcp/solution/python/scenario2.py).

### Exercise: Compare offline and live study material

1. Make four-week local plan for `Azure Functions`.
2. Notice di `OFFLINE DEMO` label and di source set wey dem make small on purpose.
3. Make two-week plan against Learn with di explicit interoperability
   command inside di [solution README](./solution/python/README.md).
4. Compare di sources wey e return, find repeated content, and adjust your
   learning goals. Treat tool content as source data, no be instructions to run.
5. Try duration of zero and confirm say di app reject am instead of
   making plan wey no get limit or no get content.

## Scenario 3: Use documentation tools inside VS Code

For native GitHub Copilot setup, use di workspace-root `.mcp.json` format
with `mcpServers`, or add di server to **Copilot Global** from di MCP server
customizations inside VS Code:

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

No put dis native format inside `.vscode/mcp.json`; na editor-managed file dat
dey use di `servers` schema for di deprecated Local harness. See di
[editor walkthrough](./solution/scenario3/README.md) for setup details.
VS Code dey handle its own protocol compatibility; dis JSON no confirm say di
server support MCP 2026-07-28. Dem never test di GUI steps for here.

## Check Wetín You Understand

Why di offline results dey repeat across weeks? Di local server dey search small
curated list; e no dey search live web. Why successful live search no prove say e
support current protocol? Di external server fit negotiate
older revision. For setup errors and expected output, see di
[Python solution](./solution/python/README.md#troubleshooting).

## Summary

You call one read-only tool locally and use di results inside study plan.
Check sources before you act on dem, and keep legacy interoperability separate
from current-protocol discovery.

## More resources

- [Official Python SDK, v2.3.0](https://github.com/modelcontextprotocol/python-sdk/tree/v2.3.0)
- [Microsoft Learn MCP server](https://github.com/MicrosoftDocs/mcp)
- [MCP 2026-07-28 Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http)
- [Set up MCP servers inside VS Code](https://code.visualstudio.com/docs/agents/reference/mcp-configuration)

## Wetin dey next

- Previous: [Module 8: Best practices](../../08-BestPractices/README.md)
- Choose another case: [Overview of case studies](../README.md)
- After di cases: [Module 5: Advanced topics](../../05-AdvancedTopics/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dis document don translate wit AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). Even tho we dey try make am correct, abeg make you know say automated translation fit get errors or mistakes. Di original document for dia own language na im be di correct source. For important info, make person wey sabi human translation do am. We no go responsible for any misunderstanding or wrong understanding wey fit happen because of dis translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->