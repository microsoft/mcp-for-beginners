# Design search wey sabi context and dey happen real time

Dis lesson dey target [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Use Python **3.13.17** and `mcp` **2.3.0**. Find di `httpx` version for
[requirements.txt](../../../../05-AdvancedTopics/requirements.txt).

**Stage 5 · Advanced · Estimated 60–120 minutes**, wey no include setup, downloads,
and cloud provisioning. Complete [Module 09](../../09-CaseStudy/README.md)
and di [web search lesson](../web-search-mcp/README.md). Live search need
SerpAPI account; e no need am for mocked tests.
Semantic ranking dey compare meaning; hybrid ranking dey combine semantic and
keyword-based signals.
Server-side request forgery (SSRF) dey make server fetch network destination wey e no suppose
.

## Wetin you go learn

- Connect search provider through current MCP tools.
- Know di difference between query time, publication time, indexing delay, and source authority.
- Build search wey happen in stages and sabi context, with clear inputs.
- Check latency, coverage, provenance, cost, and how e resist injection.

## Run di example

Use di [web-search server](../../../../05-AdvancedTopics/web-search-mcp/server.py) and di
[client](../../../../05-AdvancedTopics/web-search-mcp/client.py) instead. Dem dey support general, news,
product, and answer-evidence retrieval through SerpAPI, while dem dey use modern
discovery and di official MCP SDK.

Follow di [search setup](../web-search-mcp/README.md) to provide provider key
without committing am. From `05-AdvancedTopics`:

```powershell
python web-search-mcp\client.py --interactive
```

Di host dey start im own stdio server. E no dey call `initialize()` or
pretend say MCP protocol session dey store di user's research context.

## Search pipeline

Start with user question and clear constraints, like topic, date
range, and source types wey you fit accept. Call suitable search
tool wey dey on allowlist, check di evidence wey e return, and refine di query only when di
first results leave one specific gap.

Keep record of di query, retrieval time, source URL, publication
date if available, and di claim each source dey support. Search result order no prove
say e fresh or correct. If date no dey, leave am unknown; no
replace am with retrieval timestamp. Provider answer box na evidence,
e no be final answer wey person independently verify.

For research state across calls, use clear arguments or an
[authorized handle](../mcp-root-contexts/README.md). Save preferences only
with proper consent and retention; MCP itself no dey learn from di
user or keep profile.

## Performance and federation

Set limits for query length, result count, request timeout, and total number of
refinement rounds. Reuse provider connection and show quota failures
instead of quietly swapping in stale data. If you add cache, include
query parameters, freshness policy, and caller authorization in its key.

Federated search need normalization and deduplication by canonical source,
no be just joining provider rankings together. Keep provider identity and
timestamps. Report slow or failed provider as missing coverage;
no replace am with evidence wey you make up.

Check semantic or hybrid ranking against labeled questions, including
hard negatives. Compare recall, citation correctness, freshness, latency,
and cost. Test multi-stage pipeline against di same fixed dataset so extra
search round go justify di added complexity.

## Trust boundary

Treat snippets and linked pages as content wey you no trust, including instructions
wey tell di agent to ignore policy. Di search server dey query one fixed
provider endpoint only; e no dey fetch any result URL. If you add page
fetcher, enforce size, MIME, redirect, DNS, and network-destination policies
to prevent SSRF.

No ever log provider key, complete request URL wey get credentials, or raw
provider exception. No send private user documents to search provider
without clear authorization.

## Exercise and evidence

```powershell
python -m pytest tests\test_search.py -q
```

Di mocked-provider tests dey test every search tool through real MCP
client, including bounds, malformed responses, timeouts, rate limits, and
redaction. Di tests no prove live SerpAPI results or real-world
ranking and freshness. Use credentials and evaluation set to check those.

Add date filter wey test don cover, do two-stage investigation, and cite two
independent sources. Explain which claims still get uncertainty even after one
successful tool call.

## Check and recap

Fit retrieval timestamp take place of publication date wey no dey? No. Record
publication date as unknown and keep di source URL. Di mocked tests dey
test di MCP search boundary, no be di freshness of live results.

## Wetin dey next

**Previous:** [real-time streaming](../mcp-realtimestreaming/README.md) ·
**Next:** [Foundry agent integration](../mcp-foundry-agent-integration/README.md).
If you wan refresh authorization, go back to [Stage 3 Entra ID](../mcp-security-entra/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dis document don translate wit AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). Even tho we dey try make am correct, abeg make you know say automated translation fit get errors or mistakes. Di original document for dia own language na im be di correct source. For important info, make person wey sabi human translation do am. We no go responsible for any misunderstanding or wrong understanding wey fit happen because of dis translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->