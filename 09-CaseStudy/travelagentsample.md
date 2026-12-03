# Case study: Azure AI Travel Agents

## Overview

[Azure AI Travel Agents](https://github.com/Azure-Samples/azure-ai-travel-agents)
is a multi-agent reference application. Its orchestrator interprets a travel
request and calls specialized tools through MCP clients. MCP standardizes those
tool interactions; it does not itself orchestrate agents or store conversations.

This description follows the upstream
[README at revision c80ca461](https://github.com/Azure-Samples/azure-ai-travel-agents/blob/c80ca461ca69b5a074e6ff754d52ebcd89c05de2/README.md),
reviewed on December 3, 2026. **UNVERIFIED:** The external application's builds,
model execution, Azure deployment, authorization, and MCP 2026-07-28 support
were not executed in this module's validation. An architecture description is
not production-readiness or protocol-conformance evidence.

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

1. Select an orchestrator and identify the MCP client creation point.
2. Trace the itinerary tool from its schema to its implementation. Record its
   inputs, outputs, data sources, and failure behavior.
3. If running it in your own environment, inspect the actual protocol revision.
   For MCP 2026-07-28, transmit `server/discover`, verify `supportedVersions`,
   then list and call a read-only tool. A working `initialize` handshake proves
   only legacy interoperability, not current-protocol support.
4. Compare the same tool boundary in another orchestration variant. Separate
   framework-specific state from protocol messages and business logic.
5. Record reproducible commands, revisions, and results; label anything you
   did not execute **UNVERIFIED**.

The upstream local preview uses Docker Model Runner and a large model; it is
not part of this module's offline Python test suite. Azure deployment can create
billable resources. Review prerequisites, cost estimates, identity settings,
and cleanup instructions before running it.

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

- Back to: [Case studies overview](./README.md)
- Next: [Updating ADO items from YouTube](./UpdateADOItemsFromYT.md)
