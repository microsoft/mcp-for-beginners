# Tool development

This lesson targets [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Use CPython **3.13.17**, **mcp 2.3.0**, and optional Inspector **2.17.0**.
All tools live in [the canonical server](../../../../11-MCPServerHandsOnLabs/solution/server.py); don't assemble
a second application from partial snippets.
Allow 45–90 minutes, excluding setup. Complete
[server implementation](../05-MCP-Server/README.md) and install the
[test requirements](../solution/README.md#run-without-external-services).

## Learning objectives

- Design tools with validated parameters.
- Implement SQL-injection-resistant database access.
- Expose useful schema introspection.
- Build custom sales analytics.
- Surface errors explicitly and degrade without fabricated data.
- Bound tool work and measure performance.

## Choose a narrow contract

| Tool | Required business arguments | Result |
| --- | --- | --- |
| `health` | `store_id` | Database readiness |
| `schema` | `store_id` | Visible retail table/column metadata |
| `sales_summary` | `start`, `end`; `store_id` supplied or selected through MRTR | Top 50 product revenue aggregates |
| `search_products` | `store_id`, `query`; optional bounded `limit`, `mode` | Semantic or hybrid product matches |
| `recommend_products` | `store_id`, positive `product_id`; optional bounded `limit` | Similar authorized products, excluding the seed |

Dates describe a half-open interval `[start, end)` of at most 366 days. Search
text is 1-1000 characters; result limits are 1-50. Store identifiers have a
bounded shape, but **the principal's allowlist**, not that shape, grants access.

Read-only tool annotations help hosts make decisions. They don't enforce
permissions. Authorization, read-only transactions, SELECT-only grants, RLS,
and parameterization do.

## Replace arbitrary SQL with named queries

The app supports schema discovery and revenue analysis through explicit
operations. The model can't submit SQL, choose a connection
role, set RLS context directly, or provide arbitrary identifiers.

Review `SALES_SQL` and `SEARCH_SQL` in [retail.py](../../../../11-MCPServerHandsOnLabs/solution/retail.py).
Store IDs, dates, vectors, text, and limits are bound values. A keyword blocklist
or "SELECT-only" string check isn't a SQL parser or a security boundary.

To add a new report, specify its business parameters, write a fixed query,
scope its tenant joins, and test authorization and SQL binding before registering
the tool. If identifiers must vary, map a small explicit enum to fixed SQL
fragments; placeholders bind values, not SQL syntax.

## Follow the MRTR flow

Call `sales_summary` with dates but without a store:

```json
{
  "name": "sales_summary",
  "arguments": {
    "start": "2026-01-01",
    "end": "2027-01-01"
  }
}
```

This is a tool-call parameter object, not a complete raw JSON-RPC envelope.
The SDK adds current request metadata.

The server returns `input_required` with an `inputRequests.store` entry whose
method is `elicitation/create` and whose `params.requestedSchema` is an object
schema. A compatible client collects the choice, then retries the same tool
and arguments with `inputResponses`. Echo opaque `requestState` unchanged if
the SDK returned one.

The handler uses `ctx.input_responses` and `types.ElicitResult` in Python,
not wire-style camelCase attribute guesses. It checks accept/decline/cancel,
validates the selected value, and reauthorizes before querying. No database
work occurs on the question round or cancellation.

The current flow needs no application continuation handle: dates remain
explicit, and the store answer isn't a capability. Don't trust replayed or
unsolicited input responses as authorization. If a later exercise adds
approval-sensitive work, bind approval/state to the authenticated caller and
exact action; this store-selection example isn't approval for side effects.

## Return facts and useful failures

The report uses a `CallToolResult` with human-readable content and
`structured_content`. Other tools return dictionaries that the SDK wraps in
current results. A denied store, invalid range, missing embedding, or dependency
failure is an error, never a successful empty fallback.

Search doesn't silently return keyword results if the embedding service fails.
Make the failure visible so the host can explain it, retry under an explicit
bounded policy, or choose another tool. Don't leak provider responses or
database connection details to the model.

## Exercise

From `solution`, run the MRTR and validation tests:

```powershell
.\.venv\Scripts\python.exe -m pytest -q tests\test_protocol.py
```

Compare missing-store, cancelled-store, and unauthorized-store calls in
[the test source](../../../../11-MCPServerHandsOnLabs/solution/tests/test_protocol.py). Confirm
that a Redmond selection under a Seattle-only principal touches neither the
repository nor the provider.

Design a bounded inventory report using the existing product stock column.
State the authorization and output contract before adding it. Measure the
query on real data rather than treating small offline-test timings as load
test results.

Check your understanding: requesting a store through MRTR supplies input,
not permission. The server must authorize the selected store before accessing
the repository or provider.

## What you learned

Good tools expose business operations, not raw authority.
[Previous: server implementation](../05-MCP-Server/README.md) |
[Next: semantic search](../07-Semantic-Search/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
This document has been translated using AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). While we strive for accuracy, please be aware that automated translations may contain errors or inaccuracies. The original document in its native language should be considered the authoritative source. For critical information, professional human translation is recommended. We are not liable for any misunderstandings or misinterpretations arising from the use of this translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->