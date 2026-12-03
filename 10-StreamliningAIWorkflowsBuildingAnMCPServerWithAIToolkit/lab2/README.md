# Lab 2: Connect a browser agent to modern MCP tools

Build a browser automation agent that discovers tools, navigates a page with
Playwright, and optionally sends tool results to a Microsoft Foundry model.
Allow about 20 minutes.
This lesson targets [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

## Learning objectives

- Distinguish the agent host, MCP client, server, and model-provider API.
- Discover server capabilities without the legacy initialization handshake.
- Navigate a page and extract visible content with a real headless browser.
- Convert typed MCP tool schemas and results into model-provider messages.
- Limit permissions, costs, and tool-call loops.

## Prerequisites

Complete [Lab 1](../lab1/README.md), then install CPython **3.13.17**.
The sample pins MCP SDK **2.3.0**, Playwright **1.65.2**, OpenAI SDK **3.59.0**,
and optional debugpy **1.8.22**. Install commands, both transports, and tests
are in the [runnable sample](code/README.md).

## Why replace the old adapter

The old example invoked `@playwright/mcp@latest` and used `ClientSession.initialize()`.
An unpinned external process plus automatic protocol negotiation couldn't
establish that the lesson actually used the current specification.

The replacement [browser server](code/browser_server.py) uses the official
Python SDK directly and wraps Playwright's Chromium API. It preserves the
navigation and extraction lesson without depending on an unverified external
server revision. Its only tool, `inspect_lesson_page`, loads a bundled page
through Playwright request interception; all other browser requests are
aborted. No account, website scraping, file upload, or real-site mutation is
needed. This is a deliberately bounded browser adapter, not a replacement
for every tool in the external Playwright MCP project.

## Run and inspect the agent

Follow [sample setup](code/README.md#install-and-run), then run `agent.py`
without `--model`. Read the discovered version and structured page summary.
Compare its title, headings, and text with [lesson.html](code/lesson.html).

Open [agent.py](code/agent.py). The connection pins
`mode="2026-07-28"` and sends `client.session.send_discover("2026-07-28")`
explicitly, then validates and adopts the response. A cached or synthetic
discovery result isn't sufficient evidence of a server response.
The SDK stamps each request with the protocol version and client capabilities;
there is no initialization handshake or implicit protocol session.

The model integration lists tools, passes each `input_schema` to the provider,
records assistant tool-call IDs, calls the chosen tool, then returns the
complete structured result in a matching tool message. Unknown tools and
malformed arguments fail explicitly. Eight model rounds bound the loop.

## Connect a model or visual host

The [optional model path](code/README.md#optional-microsoft-foundry-inference)
uses Azure OpenAI in Microsoft Foundry Models' `/openai/v1/` API. Supply your
own deployment name through `AZURE_OPENAI_DEPLOYMENT`. Running with `--model`
opts in to inference costs; the default run does not.

For a desktop visual host, start `browser_server.py http` and add a custom
Streamable HTTP server at `http://127.0.0.1:3001/mcp`. Use
[Inspector 2.17.0](../inspector/README.md) or a Toolkit version that supports
the current protocol. Don't select every tool from an external catalog just
to make a connection work. Verify discovery and enable only the tool needed
for this exercise.

If the host still sends `initialize`, it isn't proving this lab's current
protocol path. Use the pinned Python client rather than silently downgrading.
Remote Foundry-hosted agents cannot access this loopback endpoint.

## Test and reflect

From the module directory, use the [complete test command](../README.md#install-and-test-the-complete-module).
The browser test runs real Chromium on the bundled fixture; provider tests
use the actual OpenAI SDK with typed HTTP responses and real MCP tool routing.
No cloud credentials are consumed.

Explain which boundary keeps page content from becoming instructions,
why this tool has no arbitrary URL parameter, and how the
`resultType`/`structuredContent` fields differ from provider chat messages.

Continue to [Lab 3: Build and debug a weather server](../lab3/README.md).
