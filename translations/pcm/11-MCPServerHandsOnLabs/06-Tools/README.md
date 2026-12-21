# Development of tools

Dis lesson target [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Use CPython **3.13.17**, **mcp 2.3.0**, and Inspector wey optional **2.18.0**.
All tools dey inside [the canonical server](../../../../11-MCPServerHandsOnLabs/solution/server.py); no build
another application from small pieces of code.
Give am 45–90 minutes, no count setup. Finish
[server implementation](../05-MCP-Server/README.md) and install the
[test requirements](../solution/README.md#run-without-external-services).

## Wetin you go learn

- Design tools wey get validated parameters.
- Build database access wey dey resist SQL injection.
- Make useful schema introspection available.
- Build custom sales analytics.
- Show errors clearly, and no make up data when something fail.
- Put limit on tool work and measure performance.

## Choose small, clear contract

| Tool | Business arguments wey dem must provide | Result |
| --- | --- | --- |
| `health` | `store_id` | Database readiness |
| `schema` | `store_id` | Visible retail table/column metadata |
| `sales_summary` | `start`, `end`; `store_id` dem provide am or select am through MRTR | Top 50 product revenue aggregates |
| `search_products` | `store_id`, `query`; optional, bounded `limit`, `mode` | Semantic or hybrid product matches |
| `recommend_products` | `store_id`, positive `product_id`; optional, bounded `limit` | Similar products wey user get permission to see, no include the seed |

Dates show half-open interval `[start, end)` wey no pass 366 days. Search
text get 1–1000 characters; result limits get 1–50. Store identifiers get
bounded shape, but **the principal allowlist**, no be that shape wey dey give access.

Read-only tool annotations fit help hosts make decisions. Dem no enforce
permissions. Authorization, read-only transactions, SELECT-only grants, RLS,
and parameterization na wetin dey enforce am.

## Replace any SQL with named queries

The app support schema discovery and revenue analysis through clear
operations. The model no fit submit SQL, choose connection
role, set RLS context direct, or provide any kind identifier.

Check `SALES_SQL` and `SEARCH_SQL` inside [retail.py](../../../../11-MCPServerHandsOnLabs/solution/retail.py).
Store IDs, dates, vectors, text, and limits na bound values. Keyword blocklist
or string check for "SELECT-only" no be SQL parser or security boundary.

To add new report, specify the business parameters, write fixed query,
set scope for tenant joins, and test authorization and SQL binding before you register
the tool. If identifiers need to change, map small explicit enum to fixed SQL
fragments; placeholders bind values, no be SQL syntax.

## Follow the MRTR flow

Call `sales_summary` with dates but no store:

```json
{
  "name": "sales_summary",
  "arguments": {
    "start": "2026-01-01",
    "end": "2027-01-01"
  }
}
```

Na tool-call parameter object, no be complete raw JSON-RPC envelope.
The SDK add current request metadata.

The server return `input_required` with one `inputRequests.store` entry wey get
method `elicitation/create` and get `params.requestedSchema` as object
schema. Compatible client collect the choice, then try the same tool again
and arguments with `inputResponses`. Echo opaque `requestState` as e be, if
the SDK return one.

The handler use `ctx.input_responses` and `types.ElicitResult` for Python,
no be wire-style camelCase attribute guesses. E check accept/decline/cancel,
validate the value wey dem select, and authorize again before query. No database
work happen during the question round or cancellation.

The current flow no need application continuation handle: dates stay
clear, and the store answer no be capability. No trust replayed or
unsolicited input responses as authorization. If another exercise later add
approval-sensitive work, tie approval/state to the authenticated caller and
the exact action; this store-selection example no be approval for side effects.

## Return facts and useful errors

The report use one `CallToolResult` with content wey people fit understand and
`structured_content`. Other tools return dictionaries wey the SDK wrap inside
current results. Store wey dem deny, invalid range, missing embedding, or dependency
failure na error, e no be successful empty fallback.

Search no dey quietly return keyword results if embedding service fail.
Make the failure clear so the host fit explain am, try again under clear
limited policy, or choose another tool. No expose provider responses or
database connection details to the model.

## Practice

From `solution`, run the MRTR and validation tests:

```powershell
.\.venv\Scripts\python.exe -m pytest -q tests\test_protocol.py
```

Compare calls for missing store, cancelled store, and unauthorized store inside
[the test source](../../../../11-MCPServerHandsOnLabs/solution/tests/test_protocol.py). Make sure
say Redmond selection under Seattle-only principal no touch
repository or provider.

Design bounded inventory report wey use the existing product stock column.
State the authorization and output contract before you add am. Measure the
query with real data instead of treating small offline-test timings like load
test results.

Check wetin you understand: requesting store through MRTR provide input,
no be permission. The server must authorize the store wey dem select before e access
the repository or provider.

## Wetin you don learn

Good tools provide business operations, no be raw authority.
[Previous: server implementation](../05-MCP-Server/README.md) |
[Next: semantic search](../07-Semantic-Search/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dis document don translate wit AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). Even tho we dey try make am correct, abeg make you know say automated translation fit get errors or mistakes. Di original document for dia own language na im be di correct source. For important info, make person wey sabi human translation do am. We no go responsible for any misunderstanding or wrong understanding wey fit happen because of dis translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->