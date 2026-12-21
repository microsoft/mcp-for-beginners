# Kas study: Azure AI Travel Agents

## Overview

[Azure AI Travel Agents](https://github.com/Azure-Samples/azure-ai-travel-agents)
na reference application wey get plenty agents. E orchestrator dey understand travel
request and dey call special tools through MCP clients. MCP dey standardize dem
tool interactions; e no dey orchestrate agents or store conversations by itself.

Dis lesson na focus on [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Level:** Intermediate. **Time:** 20–40 minutes, no count setup, downloads,
and cloud provisioning. First, complete di [documentation case](./docs-mcp/README.md)
before dis one. Dis investigation need browser and di linked source; to run
di application na optional.

One *orchestrator* na application code wey dey coordinate steps. An MCP client
dey connect dat application to server, wey dey expose operations dem dey call tools.

Dis description follow di upstream
[README at revision c80ca461](https://github.com/Azure-Samples/azure-ai-travel-agents/blob/c80ca461ca69b5a074e6ff754d52ebcd89c05de2/README.md),
wey dem review on December 3, 2026. Dem never verify di external application's compatibility with
MCP 2026-07-28 for here. Architecture description no be proof of
protocol support or say e ready for production.

## Learning objectives

- Know di difference between application orchestration and MCP tool access.
- Follow user request through special services and back to di UI.
- Compare orchestration frameworks, but keep di tool boundary di same.
- Identify where deployment, identity, model inference, and observability belong.

## Architecture

![Travel application UI, orchestrators, and MCP tool servers wey dem host independently](https://raw.githubusercontent.com/Azure-Samples/azure-ai-travel-agents/c80ca461ca69b5a074e6ff754d52ebcd89c05de2/docs/ai-travel-agents-architecture-diagram.png)

Di upstream application document three standalone orchestration options:
**LangChain.js**, **LlamaIndex.TS**, and **Microsoft Agent Framework**. Each
orchestrator dey coordinate agents and MCP clients. Dem implement MCP servers
independently for Python, Node.js, Java, and .NET.

Di agent responsibilities wey dem document na:

| Component | Responsibility |
|---|---|
| Understanding customer query | Comot travel preferences from wetin di user request. |
| Destination recommendation | Suggest destinations based on dem preferences. |
| Itinerary planning | Put itinerary and travel plan together. |
| Echo Ping | Provide small MCP server example for connectivity checks. |

Containers dey support deployment to Azure Container Apps. Di upstream README
also describe OpenTelemetry instrumentation and Aspire Dashboard. Di
orchestrator, model provider, and MCP servers na separate matters: to change
model endpoint no mean say you need change tool input schema.

No assume say every deployment get Azure AI Search, say MCP
server dey manage di conversation, or say identity controls dey enabled just
because di application dey run for Azure. Check di upstream variant wey you choose
and deployment configuration to confirm dose things.

## Follow travel request

Think of dis request: "Plan three days for Paris with museums and public
transport."

1. Di UI dey send di request to di application orchestrator wey dem select.
2. Di query-understanding component dey extract destination, duration, and
   preferences. Di host dey keep any conversation state wey e need.
3. Di orchestrator dey use MCP clients to call di correct destination and
   itinerary tools. Each server dey validate im tool arguments by itself.
4. Di orchestrator dey join tool results with model output and return plan
   to di UI.
5. Observability dey record each call so dem fit
   separate failures from recommendation wey no complete or no get support.

Na conceptual trace of di components wey dem document, e no be recorded
execution. Travel recommendations no mean say dem don confirm booking. Any extension
wey dey book or pay need clear approval and authorization for di server;
tool annotations na hints, dem no enforce permission.

## Hands-on investigation

Use di upstream
[setup and architecture instructions](https://github.com/Azure-Samples/azure-ai-travel-agents/blob/c80ca461ca69b5a074e6ff754d52ebcd89c05de2/README.md)
for di revision wey you choose, instead of copying old deployment script.

1. For di linked README, find di architecture diagram and choose one
   orchestrator. Identify di UI, orchestrator, and tool servers for di diagram.
2. Write down di path wey di Paris request follow from di user go itinerary service
   and come back. Compare am with [di conceptual trace above](#follow-a-travel-request).
3. Optional: check di implementation wey you choose to trace one tool schema and
   implementation. Write down im inputs, outputs, data sources, and failures.
4. If you dey run am for your own environment, check di actual protocol revision.
   For MCP 2026-07-28, send request wey get di `2026-07-28` version inside
   `_meta` (for example `server/discover`, then check `supportedVersions`),
   then list and call read-only tool. If di `initialize` handshake work, e prove
   only legacy interoperability, no be support for current protocol.
5. Compare di same tool boundary for another orchestration variant. Keep
   framework-specific state separate from protocol messages and business logic.

Di upstream local preview dey use Docker Model Runner and big model; e no
dey part of dis module offline Python test suite. Azure deployment fit create
resources wey go cost money. Check prerequisites, cost estimates, identity settings,
and cleanup instructions before you run am.

If source path don change, use di pinned README above instead of assuming
say di latest branch na di same thing. If local model or container no start,
check di upstream prerequisites and logs; di diagram exercise no
need deployment.

## Check wetin you understand

Wich component dey coordinate agents? Na di orchestrator; MCP dey carry
client-server tool requests. Recommendation no be confirmed booking.
For booking tool, require clear approval and enforce authorization for di
server, no be only for di prompt.

## Patterns wey you fit use elsewhere

Keep orchestration inside di application, expose narrow tool interfaces, and
validate data for di server boundary. Use identity and authorization for each request
for protected HTTP tools, no be rely on previous connection or one
session identifier. E better make you use di
[current MCP authorization flow](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)
for protected remote servers; collect stdio credentials from di environment.

Na design recommendations for your implementation; dem no dey claim say
every upstream variant don already implement dem.

## References

- [Azure AI Travel Agents source](https://github.com/Azure-Samples/azure-ai-travel-agents)
- [MCP 2026-07-28 versioning](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning)
- [Azure Container Apps](https://learn.microsoft.com/en-us/azure/container-apps/)
- [Local modern MCP documentation client](./docs-mcp/solution/python/README.md)

## Wetin come next

- Previous: [Documentation retrieval](./docs-mcp/README.md)
- Optional next case: [Updating Azure DevOps items from YouTube](./UpdateADOItemsFromYT.md)
- Go back to: [Case studies overview](./README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dis document don translate wit AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). Even tho we dey try make am correct, abeg make you know say automated translation fit get errors or mistakes. Di original document for dia own language na im be di correct source. For important info, make person wey sabi human translation do am. We no go responsible for any misunderstanding or wrong understanding wey fit happen because of dis translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->