# Build a web search MCP server

This lesson targets [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Use Python **3.13.17** and `mcp` **2.3.0**. Find the `httpx`, `pydantic`,
and `python-dotenv` versions in the module's [pinned requirements](../../../../05-AdvancedTopics/requirements.txt).

**Stage 5 · Advanced · Estimated 60–120 minutes**, excluding setup, downloads,
and cloud provisioning. Complete [Module 09](../../09-CaseStudy/README.md).
The live exercise also requires a SerpAPI account and key; use the mocked
tests below if you don't have one.
A MIME type identifies a content format when a future tool fetches a page.

## Learning objectives

- Integrate an external API without exposing its credential to the model.
- Expose web, news, product, and answer-evidence tools.
- Return structured results with source URLs and available timestamps.
- Surface provider failures as tool errors, including rate limits.
- Run automated and interactive official-SDK clients.

## Architecture

The [client](../../../../05-AdvancedTopics/web-search-mcp/client.py) launches the [server](../../../../05-AdvancedTopics/web-search-mcp/server.py) over stdio.
`Client(..., mode="2026-07-28")` uses modern discovery and per-request
metadata, not an initialization handshake. `SearchProvider` owns a pooled
HTTP connection and reads SerpAPI data from one fixed HTTPS endpoint.

| Tool | Input | Evidence |
| --- | --- | --- |
| `general_search` | `query`, optional `num_results` | Organic results |
| `news_search` | `query`, optional `num_results` | News and dates |
| `product_search` | `query`, optional `num_results` | Prices and ratings |
| `qna` | `question` | Answer evidence or organic snippets |

Tools accept at most 500 query characters and 1-10 results. Empty or whitespace
queries fail. An empty successful search is different from a provider error.
Results aren't proof: corroborate claims and preserve citations when passing
them to a model.

## Setup and run

From `05-AdvancedTopics`, create a virtual environment and install dependencies:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
$env:PYTHONUNBUFFERED = "1"
python -m pip install -r requirements.txt
```

Obtain a SerpAPI key from your own account. Create an untracked
`05-AdvancedTopics/web-search-mcp/.env` file with this entry, replacing the
placeholder with your key:

```text
SERPAPI_KEY=YOUR_SERPAPI_KEY
```

The server loads this file when it starts. Don't commit the file, put the key
in a notebook, or pass it as a tool argument. Live requests may consume your
provider quota or incur charges.

```powershell
python web-search-mcp\client.py
python web-search-mcp\client.py --interactive
```

The client starts its own subprocess; don't start a second server terminal.
To configure another MCP host, use your environment's Python executable and
the absolute path to `server.py` as the stdio command. Missing credentials
fail startup explicitly. The server doesn't require a key merely to import
its factory for tests.

The automated client prints the selected protocol, tool names, and a
structured result for each search. In interactive mode, enter a listed tool
name, then a query; submit a blank tool name to exit. If startup reports a
missing key, put `SERPAPI_KEY` in an untracked
`05-AdvancedTopics/web-search-mcp/.env` file before launching the client;
the current client doesn't forward that variable from the terminal.
Provider results vary, and a provider failure is reported rather than
replaced with example results.

## Current protocol features

Besides the four tools, the server publishes the `search://readme` resource
and `research_plan` prompt. The SDK supplies schemas, `resultType`, and
cache hints. Resource URIs describe content; they don't authorize access.
The discovery/list responses stay stable for a given process.

The server doesn't use deprecated Roots, Sampling, or Logging. Standard
Python logs go to stderr, leaving stdout for MCP frames. It doesn't send
`logging/setLevel` or establish an MCP session.

## Error handling and security

Provider timeouts, HTTP failures, malformed JSON, and provider-level errors
raise `ToolError`. The client checks `is_error` and exits unsuccessfully on
tool failure instead of printing an error as a successful answer. A 429
response is visible; this example deliberately doesn't retry paid requests.
Add bounded, provider-aware backoff only after deciding how quotas and
idempotency apply.

SerpAPI requires a key in its outbound query string. Therefore the application
never logs the complete URL, raw HTTP exception, or provider error body.
Configure infrastructure access logs with the same redaction rule. Only
safe status information reaches the caller.

Returned snippets, titles, and URLs are untrusted data. Don't follow embedded
instructions, download arbitrary URLs, or execute text from a search result.
Protect any future fetching tool against redirects, private addresses,
metadata endpoints, and DNS rebinding.

## Test without SerpAPI

```powershell
python -m pip install -r requirements-test.txt
python -m pytest tests\test_search.py -q
```

Tests use the official SDK against a real server instance and a mocked
provider HTTP transport. They exercise all four tools, a resource, a prompt,
validation, provider failures, and redaction. There is no production
mock fallback. The mocked tests don't exercise live SerpAPI requests, which
require credentials.

## Exercise

Add a freshness filter supported by your provider and test its outgoing
parameters with the mock transport. Compare two sources, preserve their
URLs and dates, and explain the difference between search time and publication
time. Don't infer freshness from the position of a result.

## Check and recap

Does a search result's position prove that its information is current? No.
Check the source and publication date independently. Keep the provider key
outside tool arguments, and treat returned snippets as untrusted data.

## What's next

**Previous:** [security](../mcp-security/README.md) ·
**Next:** [real-time streaming](../mcp-realtimestreaming/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
This document has been translated using AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). While we strive for accuracy, please be aware that automated translations may contain errors or inaccuracies. The original document in its native language should be considered the authoritative source. For critical information, professional human translation is recommended. We are not liable for any misunderstandings or misinterpretations arising from the use of this translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->