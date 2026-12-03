# MCP tooling

This lesson targets [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

## Your final stage: Go further

**Previous:** [MCP database and RAG labs](../11-MCPServerHandsOnLabs/README.md)

**Level:** Intermediate. **Time:** 20–40 minutes to explore this overview and
its resources, excluding installation, downloads, and cloud provisioning.

Use this optional final stage after the database and RAG labs to connect MCP
servers to a host application: the
program that makes server tools available to an AI agent. You don't need an
Azure deployment or a running database for the exercises here.

You should already understand clients, servers, tools, and safe tool use from
[core concepts](../01-CoreConcepts/README.md) and
[security](../02-Security/README.md). If any of those terms are unfamiliar,
review those modules first.

## Choose your next step

1. Follow [Using MCP servers in the GitHub Copilot app](./01-copilot-app/README.md)
   to connect a public documentation server and a local calculator, then inspect
   an actual tool result. The walkthrough takes 45–90 minutes, excluding setup.
2. Compare the host and server behavior with the current specification. A
   successful tool call alone doesn't prove which protocol revision was used.
3. Use the resources below to explore a server relevant to your work. Review
   its publisher, permissions, and security guidance before connecting it.

## Check your understanding

Before continuing, explain the difference between an AI answer and a tool
result. An answer might be generated without calling a server; a tool result
shows a server invocation and its returned data.

## Official MCP resources

- 📘 [MCP documentation](https://modelcontextprotocol.io/) –
  Detailed tutorials and user guides
- 📜 [MCP specification (2026-07-28)](https://modelcontextprotocol.io/specification/2026-07-28/)
  Protocol architecture and technical references
- 🧑‍💻 [MCP GitHub organization](https://github.com/modelcontextprotocol) –
  Open-source SDKs, tools, and code samples
- 🌐 [MCP community](https://modelcontextprotocol.io/community/communication) –
  Join discussions and contribute to the community
- 🔒 [MCP Azure security guide](https://microsoft.github.io/mcp-azure-security-guide/mcp/)
  Security best practices and risk mitigations

## Community and support

### Get help

- **Azure AI Discord**: [Join for expert support](https://discord.com/invite/ByRwuEEgH4)
- **MCP Community**: [Join broader MCP discussions](https://modelcontextprotocol.io/community/communication)

## Finish the journey

After the walkthrough, choose a task you want to improve with MCP, identify the
minimum tools and data it needs, and review their permissions before connecting
a server. Return to the [curriculum home](../README.md) to revisit a topic or
share what you learned with the community above.
