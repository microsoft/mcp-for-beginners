# Case study: Azure AI Travel Agents

## Overview

[Azure AI Travel Agents](https://github.com/Azure-Samples/azure-ai-travel-agents)
is a multi-agent reference application. Its orchestrator interprets a travel
request and calls specialized tools through MCP clients. MCP standardizes those
tool interactions; it does not itself orchestrate agents or store conversations.

This lesson targets [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Level:** Intermediate. **Time:** 20–40 minutes, excluding setup, downloads,
and cloud provisioning. Complete the [documentation case](./docs-mcp/README.md)
first. This investigation requires a browser and the linked source; running
the application is optional.

An *orchestrator* is application code that coordinates steps. An MCP client
connects that application to a server, which exposes operations called tools.

This description follows the upstream
[README at revision c80ca461](https://github.com/Azure-Samples/azure-ai-travel-agents/blob/c80ca461ca69b5a074e6ff754d52ebcd89c05de2/README.md),
reviewed on December 3, 2026. The external application's compatibility with
MCP 2026-07-28 has not been verified here. An architecture description isn't proof of
protocol support or production readiness.

## Learning objectives

- Distinguish application orchestration from MCP tool access.
- Follow a user request through specialized services and back to the UI.
- Compare orchestration frameworks while keeping the tool boundary consistent.
- Identify where deployment, identity, model inference, and observability belong.

## Architecture

![Travel application UI, orchestrators, and independently hosted MCP tool servers](https://raw.githubusercontent.com/Azure-Samples/azure-ai-travel-agents/c80ca461ca69b5a074e6ff754d52ebcd89c05de2/docs/ai-travel-agents-architecture-diagram.png)

The upstream application documents three standalone orchestration options:
**LangChain.js**, **LlamaIndex.TS**, and **Microsoft Agent Framework**. Each
orchestrator coordinates agents and MCP clients. MCP servers are implemented
independently in Python, Node.js, Java, and .NET.

The documented agent responsibilities are:

| Component | Responsibility |
|---|---|
| Customer query understanding | Extract travel preferences from the user's request. |
| Destination recommendation | Suggest destinations based on those preferences. |
| Itinerary planning | Assemble an itinerary and travel plan. |
| Echo Ping | Provide a small MCP server example for connectivity checks. |

Containers support deployment to Azure Container Apps. The upstream README
also describes OpenTelemetry instrumentation and the Aspire Dashboard. The
orchestrator, model provider, and MCP servers are separate concerns: changing a
model endpoint need not change a tool's input schema.

Do not assume that every deployment includes Azure AI Search, that an MCP
server manages the conversation, or that identity controls are enabled merely
because the application runs in Azure. Inspect the selected upstream variant
and deployment configuration for those properties.

## Follow a travel request

Consider the request: "Plan a three-day visit to Paris with museums and public
transport."

1. The UI sends the request to the selected application orchestrator.
2. The query-understanding component extracts destination, duration, and
   preferences. The host retains any conversation state it needs.
3. The orchestrator uses MCP clients to invoke the appropriate destination and
   itinerary tools. Each server validates its tool arguments independently.
4. The orchestrator combines tool results with model output and returns a plan
   to the UI.
5. Observability records the individual calls so that failures can be
   distinguished from an incomplete or unsupported recommendation.

This is a conceptual trace of the documented components, not a captured
execution. Travel recommendations are not confirmed bookings. Any extension
that books or pays needs explicit approval and server-side authorization;
tool annotations are hints, not permission enforcement.

## Hands-on investigation

Use the upstream
[setup and architecture instructions](https://github.com/Azure-Samples/azure-ai-travel-agents/blob/c80ca461ca69b5a074e6ff754d52ebcd89c05de2/README.md)
for the chosen revision rather than copying an old deployment script.

1. In the linked README, find the architecture diagram and select one
   orchestrator. Identify the UI, orchestrator, and tool servers on the diagram.
2. Record the path of the Paris request from the user to the itinerary service
   and back. Compare it to [the conceptual trace above](#follow-a-travel-request).
3. Optional: inspect the chosen implementation to trace a tool's schema and
   implementation. Record its inputs, outputs, data sources, and failures.
4. If running it in your own environment, inspect the actual protocol revision.
   For MCP 2026-07-28, send a request with the `2026-07-28` version in
   `_meta` (for example `server/discover`, then check `supportedVersions`),
   then list and call a read-only tool. A working `initialize` handshake proves
   only legacy interoperability, not current-protocol support.
5. Compare the same tool boundary in another orchestration variant. Separate
   framework-specific state from protocol messages and business logic.

The upstream local preview uses Docker Model Runner and a large model; it is
not part of this module's offline Python test suite. Azure deployment can create
billable resources. Review prerequisites, cost estimates, identity settings,
and cleanup instructions before running it.

If a source path has changed, use the pinned README above rather than assuming
the latest branch is identical. If a local model or container fails to start,
check the upstream prerequisites and logs; the diagram exercise doesn't
require a deployment.

## Check your understanding

Which component coordinates agents? The orchestrator does; MCP carries
client-server tool requests. A recommendation isn't a confirmed booking.
For a booking tool, require explicit approval and enforce authorization at the
server, not just in the prompt.

## Transferable patterns

Keep orchestration in the application, expose narrow tool interfaces, and
validate data at the server boundary. Use per-request identity and authorization
for protected HTTP tools rather than relying on a previous connection or a
session identifier. Prefer the
[current MCP authorization flow](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)
for protected remote servers; retrieve stdio credentials from the environment.

These are design recommendations for your implementation, not assertions that
every upstream variant already implements them.

## References

- [Azure AI Travel Agents source](https://github.com/Azure-Samples/azure-ai-travel-agents)
- [MCP 2026-07-28 versioning](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning)
- [Azure Container Apps](https://learn.microsoft.com/en-us/azure/container-apps/)
- [Local modern MCP documentation client](./docs-mcp/solution/python/README.md)

## What's next

- Previous: [Documentation retrieval](./docs-mcp/README.md)
- Optional next case: [Updating Azure DevOps items from YouTube](./UpdateADOItemsFromYT.md)
- Back to: [Case studies overview](./README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
This document has been translated using AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). While we strive for accuracy, please be aware that automated translations may contain errors or inaccuracies. The original document in its native language should be considered the authoritative source. For critical information, professional human translation is recommended. We are not liable for any misunderstandings or misinterpretations arising from the use of this translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->