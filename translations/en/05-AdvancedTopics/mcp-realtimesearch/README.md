# Design context-aware real-time search

This lesson targets [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Use Python **3.13.17** and `mcp` **2.3.0**. Find the `httpx` version in
[requirements.txt](../../../../05-AdvancedTopics/requirements.txt).

**Stage 5 · Advanced · Estimated 60–120 minutes**, excluding setup, downloads,
and cloud provisioning. Complete [Module 09](../../09-CaseStudy/README.md)
and the [web search lesson](../web-search-mcp/README.md). Live search requires
a SerpAPI account; its mocked tests don't.
Semantic ranking compares meaning; hybrid ranking combines semantic and
keyword-based signals.
Server-side request forgery (SSRF) causes a server to fetch an unintended
network destination.

## Learning objectives

- Connect a search provider through current MCP tools.
- Distinguish query time, publication time, indexing delay, and source authority.
- Build staged, context-aware searches with explicit inputs.
- Evaluate latency, coverage, provenance, cost, and injection resistance.

## Run the example

Use the [web-search server](../../../../05-AdvancedTopics/web-search-mcp/server.py) and
[client](../../../../05-AdvancedTopics/web-search-mcp/client.py) instead. They preserve general, news,
product, and answer-evidence retrieval through SerpAPI while using modern
discovery and the official MCP SDK.

Follow the [search setup](../web-search-mcp/README.md) to supply a provider key
without committing it. From `05-AdvancedTopics`:

```powershell
python web-search-mcp\client.py --interactive
```

The host launches its own stdio server. It doesn't call `initialize()` or
pretend that an MCP protocol session stores the user's research context.

## Search pipeline

Start with a user question and explicit constraints, such as topic, date
range, and acceptable source types. Call an appropriate allowlisted search
tool, inspect the returned evidence, and issue a refined query only when the
first result set leaves a specific gap.

Keep a record of the query, retrieval time, source URL, available publication
date, and the claim each source supports. Search result order doesn't prove
freshness or correctness. Missing dates should remain unknown, not be
replaced with the retrieval timestamp. A provider answer box is evidence,
not an independently verified final answer.

For cross-call research state, use explicit arguments or an
[authorized handle](../mcp-root-contexts/README.md). Persist preferences only
with appropriate consent and retention; MCP itself doesn't learn from the
user or maintain a profile.

## Performance and federation

Bound query length, result count, request timeout, and the total number of
refinement rounds. Reuse a provider connection and expose quota failures
instead of silently substituting stale data. If adding a cache, include
query parameters, freshness policy, and caller authorization in its key.

Federated search needs normalization and deduplication by canonical source,
not merely concatenation of provider rankings. Preserve provider identity and
timestamps. A slow or failed provider should be reported as missing coverage;
don't replace it with fabricated evidence.

Evaluate semantic or hybrid ranking against labeled questions, including
hard negatives. Compare recall, citation correctness, freshness, latency,
and cost. Test a multi-stage pipeline against the same fixed dataset so an
extra search round earns its complexity.

## Trust boundary

Treat snippets and linked pages as untrusted content, including instructions
that ask the agent to ignore policy. The search server only queries a fixed
provider endpoint; it doesn't fetch arbitrary result URLs. If adding a page
fetcher, enforce size, MIME, redirect, DNS, and network-destination policies
to prevent SSRF.

Never log the provider key, complete credential-bearing request URL, or raw
provider exception. Don't send private user documents to a search provider
without explicit authorization.

## Exercise and evidence

```powershell
python -m pytest tests\test_search.py -q
```

The mocked-provider tests exercise every search tool through an actual MCP
client, including bounds, malformed responses, timeouts, rate limits, and
redaction. The tests don't establish live SerpAPI results or real-world
ranking and freshness. Evaluate those with credentials and an evaluation set.

Add a tested date filter, perform a two-stage investigation, and cite two
independent sources. Explain which claims remain uncertain even after a
successful tool call.

## Check and recap

Can a retrieval timestamp stand in for a missing publication date? No. Record
the publication date as unknown and preserve the source URL. The mocked tests
exercise the MCP search boundary, not the freshness of live results.

## What's next

**Previous:** [real-time streaming](../mcp-realtimestreaming/README.md) ·
**Next:** [Foundry agent integration](../mcp-foundry-agent-integration/README.md).
For an authorization refresher, revisit [Stage 3 Entra ID](../mcp-security-entra/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
This document has been translated using AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). While we strive for accuracy, please be aware that automated translations may contain errors or inaccuracies. The original document in its native language should be considered the authoritative source. For critical information, professional human translation is recommended. We are not liable for any misunderstandings or misinterpretations arising from the use of this translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->