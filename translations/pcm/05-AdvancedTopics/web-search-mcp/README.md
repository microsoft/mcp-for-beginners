# Build web search MCP server

Dis lesson target [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Use Python **3.13.17** and `mcp` **2.3.0**. Find di `httpx`, `pydantic`,
and `python-dotenv` versions wey dey inside di module [pinned requirements](../../../../05-AdvancedTopics/requirements.txt).

**Stage 5 · Advanced · Estimated 60–120 minutes**, no include setup, downloads,
and cloud provisioning. Complete [Module 09](../../09-CaseStudy/README.md).
Di live exercise still need SerpAPI account and key; use di mocked
tests wey dey below if you no get one.
MIME type dey identify content format wey future tool go fetch for page.

## Learning objectives

- Connect external API without showing im credential to di model.
- Make web, news, product, and answer-evidence tools available.
- Return structured results wit source URLs and timestamps wey dey available.
- Show provider failures as tool errors, including rate limits.
- Run automated and interactive official-SDK clients.

## Architecture

Di [client](../../../../05-AdvancedTopics/web-search-mcp/client.py) dey start di [server](../../../../05-AdvancedTopics/web-search-mcp/server.py) through stdio.
`Client(..., mode="2026-07-28")` dey use modern discovery and per-request
metadata, no initialization handshake. `SearchProvider` dey manage pooled
HTTP connection and dey read SerpAPI data from one fixed HTTPS endpoint.

| Tool | Input | Evidence |
| --- | --- | --- |
| `general_search` | `query`, optional `num_results` | Organic results |
| `news_search` | `query`, optional `num_results` | News and dates |
| `product_search` | `query`, optional `num_results` | Prices and ratings |
| `qna` | `question` | Answer evidence or organic snippets |

Tools fit accept up to 500 query characters and 1-10 results. Empty or whitespace
queries go fail. Search wey succeed but return nothing no be di same as provider error.
Results no be proof: confirm claims from another source and keep citations when you dey pass
dem to model.

## Setup and run

From `05-AdvancedTopics`, create virtual environment and install dependencies:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
$env:PYTHONUNBUFFERED = "1"
python -m pip install -r requirements.txt
```

Get SerpAPI key from your own account. Create untracked
`05-AdvancedTopics/web-search-mcp/.env` file wit dis entry, replace di
placeholder wit your key:

```text
SERPAPI_KEY=YOUR_SERPAPI_KEY
```

Di server dey load dis file when e start. No commit di file, put di key
inside notebook, or pass am as tool argument. Live requests fit use your
provider quota or make you pay charges.

```powershell
python web-search-mcp\client.py
python web-search-mcp\client.py --interactive
```

Di client dey start im own subprocess; no start another server terminal.
To configure another MCP host, use your environment Python executable and
di absolute path to `server.py` as di stdio command. If credential no dey,
startup go fail clearly. Di server no need key just to import
im factory for tests.

Di automated client dey print di selected protocol, tool names, and one
structured result for each search. For interactive mode, enter one listed tool
name, then query; submit empty tool name to exit. If startup report say
key no dey, put `SERPAPI_KEY` inside untracked
`05-AdvancedTopics/web-search-mcp/.env` file before you start di client;
di current client no dey forward dat variable from terminal.
Provider results dey change, and provider failure dey show instead of
using example results instead.

## Current protocol features

Apart from di four tools, di server dey publish di `search://readme` resource
and `research_plan` prompt. Di SDK dey provide schemas, `resultType`, and
cache hints. Resource URIs dey describe content; dem no authorize access.
Di discovery/list responses dey stay stable for one process.

Di server no dey use deprecated Roots, Sampling, or Logging. Standard
Python logs dey go to stderr, make stdout free for MCP frames. E no dey send
`logging/setLevel` or set up MCP session.

## Error handling and security

Provider timeouts, HTTP failures, malformed JSON, and provider-level errors
dey raise `ToolError`. Di client dey check `is_error` and dey exit unsuccessfully if
tool fail, instead of printing error like say na correct answer. 429
response go show; dis example no dey retry paid requests on purpose.
Add bounded, provider-aware backoff only after you don decide how quotas and
idempotency apply.

SerpAPI need key inside di outbound query string. So di application
no dey log di complete URL, raw HTTP exception, or provider error body.
Configure infrastructure access logs wit di same redaction rule. Na only
safe status information dey reach di caller.

Returned snippets, titles, and URLs na untrusted data. No follow instructions wey dey inside dem,
download any URL, or run text from search result.
Protect any future fetching tool from redirects, private addresses,
metadata endpoints, and DNS rebinding.

## Test without SerpAPI

```powershell
python -m pip install -r requirements-test.txt
python -m pytest tests\test_search.py -q
```

Tests dey use official SDK against real server instance and mocked
provider HTTP transport. Dem dey test all four tools, one resource, one prompt,
validation, provider failures, and redaction. No production
mock fallback dey. Di mocked tests no dey test live SerpAPI requests, wey
need credentials.

## Try am

Add freshness filter wey your provider support and test di outgoing
parameters wit mock transport. Compare two sources, keep their
URLs and dates, and explain di difference between search time and publication
time. No assume say result dey fresh because of im position.

## Check and recap

E position for search results prove say di information current? No.
Check di source and publication date separately. Keep di provider key
outside tool arguments, and treat returned snippets as untrusted data.

## Wetin dey next

**Previous:** [security](../mcp-security/README.md) ·
**Next:** [real-time streaming](../mcp-realtimestreaming/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dis document don translate wit AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). Even tho we dey try make am correct, abeg make you know say automated translation fit get errors or mistakes. Di original document for dia own language na im be di correct source. For important info, make person wey sabi human translation do am. We no go responsible for any misunderstanding or wrong understanding wey fit happen because of dis translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->