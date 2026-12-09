# Lab 2: Connect a browser agent to modern MCP tools

Build a browser automation agent that discovers tools, navigates a page with
Playwright, and optionally sends tool results to a Microsoft Foundry model.
This lesson targets [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
**Level:** Intermediate. **Time:** 45–90 minutes, excluding setup, downloads,
and cloud provisioning.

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

## How the browser tool works

The [browser server](../../../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab2/code/browser_server.py) uses the Python SDK and wraps
Playwright's Chromium API. Playwright controls a browser from Python. The
server's only tool, `inspect_lesson_page`, loads a bundled page
through Playwright request interception; all other browser requests are
aborted. No account, website scraping, file upload, or real-site mutation is
needed. This is a deliberately bounded browser adapter, not a replacement
for every tool in the external Playwright MCP project.

## Run and inspect the agent

1. Follow [sample setup](code/README.md#install-and-run) and run `agent.py`
   without `--model`.
2. Find `MCP 2026-07-28` and `"resultType": "complete"` in the output.
   The structured result has the title `MCP browser lesson` and three
   headings: `Browser automation with MCP`, `Discover`, and `Inspect`.
3. Compare the returned text with [lesson.html](../../../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab2/code/lesson.html). Change the
   text in your local copy, rerun the agent, and observe the changed output.
   Restore the original text afterward.

Open [agent.py](../../../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab2/code/agent.py). The connection pins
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

**Check:** The model receives page text as untrusted tool data, while the
server limits navigation to its bundled page. The MCP result describes the
tool call; the provider messages carry the conversation and tool response.
Model instructions alone aren't an enforcement boundary.

If Chromium is missing, rerun the browser install command in the sample
environment. For connection or provider errors, see the
[sample troubleshooting](code/README.md#troubleshooting).

You discovered a server and inspected a bounded page. Return to
the [previous lesson: Lab 1](../lab1/README.md), or continue to
[Lab 3: Build and debug a weather server](../lab3/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
This document has been translated using AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). While we strive for accuracy, please be aware that automated translations may contain errors or inaccuracies. The original document in its native language should be considered the authoritative source. For critical information, professional human translation is recommended. We are not liable for any misunderstandings or misinterpretations arising from the use of this translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->