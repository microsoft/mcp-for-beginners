# Lab 2: Connect browser agent to modern MCP tools

Build browser automation agent wey dey find tools, waka through page using
Playwright, and fit send tool results to Microsoft Foundry model if you want.
Dis lesson dey target [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
**Level:** Intermediate. **Time:** 45–90 minutes, no include setup, downloads,
and cloud provisioning.

## Learning objectives

- Know di difference between agent host, MCP client, server, and model-provider API.
- Find server capabilities without di old initialization handshake.
- Use real headless browser to waka through page and extract wetin dey visible.
- Change typed MCP tool schemas and results into model-provider messages.
- Limit permissions, costs, and tool-call loops.

## Prerequisites

Complete [Lab 1](../lab1/README.md), den install CPython **3.13.17**.
Di sample pin MCP SDK **2.3.0**, Playwright **1.65.2**, OpenAI SDK **3.59.0**,
and optional debugpy **1.8.22**. Installation commands, both transports, and tests
dey inside di [runnable sample](code/README.md).

## How di browser tool dey work

Di [browser server](../../../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab2/code/browser_server.py) dey use Python SDK and wrap
Playwright Chromium API. Playwright dey control browser from Python. Di
only tool wey di server get, `inspect_lesson_page`, dey load one bundled page
through Playwright request interception; e dey abort all other browser requests. No
account, website scraping, file upload, or change to real website
no need. Na browser adapter wey get clear limits, e no replace
every tool wey dey inside external Playwright MCP project.

## Run and check di agent

1. Follow [sample setup](code/README.md#install-and-run) and run `agent.py`
   without `--model`.
2. Find `MCP 2026-07-28` and `"resultType": "complete"` for di output.
   Di structured result get di title `MCP browser lesson` and three
   headings: `Browser automation with MCP`, `Discover`, and `Inspect`.
3. Compare di text wey come back with [lesson.html](../../../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab2/code/lesson.html). Change di
   text for your local copy, run di agent again, and check di changed output.
   Put di original text back afterward.

Open [agent.py](../../../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab2/code/agent.py). Di connection pin
`mode="2026-07-28"` and send `client.session.send_discover("2026-07-28")`
am directly, then e check and accept di response. Discovery result wey dem cache or create by hand
no be enough proof say server respond.
Di SDK dey add protocol version and client capabilities to every request;
no initialization handshake or protocol session wey dey happen by itself.

Di model integration dey list tools, send each `input_schema` go give di provider,
keep assistant tool-call IDs, call di tool wey e choose, then send back di
complete structured result inside matching tool message. Unknown tools and
arguments wey no correct go fail clearly. Eight model rounds dey limit di loop.

## Connect model or visual host

Di [optional model path](code/README.md#optional-microsoft-foundry-inference)
dey use Azure OpenAI for Microsoft Foundry Models' `/openai/v1/` API. Provide your
own deployment name through `AZURE_OPENAI_DEPLOYMENT`. To run am with `--model`
you go agree to pay inference costs; default run no get am.

For desktop visual host, start `browser_server.py http` and add custom
Streamable HTTP server for `http://127.0.0.1:3001/mcp`. Use
[Inspector 2.18.0](../inspector/README.md) or Toolkit version wey support
di current protocol. No select every tool from external catalog just
to make connection work. Check say discovery work and enable only di tool wey
you need for dis exercise.

If di host still dey send `initialize`, e no dey prove say e dey use di current
protocol path for dis lab. Use di pinned Python client instead of downgrade am without telling you.
Remote agents wey Foundry host no fit access dis loopback endpoint.

## Test and think am through

From di module directory, use di [complete test command](../README.md#install-and-test-the-complete-module).
Di browser test dey run real Chromium on bundled fixture; provider tests
dey use di real OpenAI SDK with typed HTTP responses and real MCP tool routing.
E no use any cloud credentials.

Explain wetin dey stop page content from turning into instructions,
why dis tool no get arbitrary URL parameter, and how di
`resultType`/`structuredContent` fields different from provider chat messages.

**Check:** Di model dey receive page text as untrusted tool data, while di
server dey limit navigation to its bundled page. MCP result dey describe di
tool call; provider messages carry di conversation and tool response.
Model instructions by themselves no be enforcement boundary.

If Chromium no dey, run di browser installation command again for sample
environment. For connection or provider errors, check di
[sample troubleshooting](code/README.md#troubleshooting).

You don find server and check one page wey get limits. Go back to
di [previous lesson: Lab 1](../lab1/README.md), or continue go
[Lab 3: Build and debug weather server](../lab3/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dis document don translate wit AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). Even tho we dey try make am correct, abeg make you know say automated translation fit get errors or mistakes. Di original document for dia own language na im be di correct source. For important info, make person wey sabi human translation do am. We no go responsible for any misunderstanding or wrong understanding wey fit happen because of dis translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->