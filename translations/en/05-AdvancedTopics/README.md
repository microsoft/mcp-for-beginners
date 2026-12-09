# Advanced topics in MCP

This lesson targets [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Python examples use **3.13.17** and the official `mcp` SDK **2.3.0**.
The OAuth sample uses Java **25.0.5.1+2**, Spring AI **2.1.0**, and MCP Java
SDK **2.2.0**. See [runnable samples](./samples/README.md) for all provider pins
and [OAuth setup](./mcp-oauth2-demo/README.md) for Maven and Spring Boot versions.

[![Advanced MCP: Secure, Scalable, and Multi-modal AI Agents](../../../translated_images/en/06.42259eaf91fccfc6.webp)](https://youtu.be/4yjmGvJzYdY)

Select the image to watch the lesson video.

Explore multimodal integration, scalability, security, and enterprise
integration in Model Context Protocol (MCP) applications.

## Where this module fits

Module numbers don't indicate the order to read every lesson. Return to this
index at two points in the guided journey:

1. **Stage 3: authorization.** Complete [Module 02 security](../02-Security/README.md)
   and [simple authentication](../03-GettingStarted/11-simple-auth/README.md).
   Then work through [OAuth](./mcp-oauth2-demo/README.md) and
   [Microsoft Entra ID](./mcp-security-entra/README.md), in that order. Return
   to [testing](../03-GettingStarted/08-testing/README.md) and deployment.
2. **Stage 5: advanced topics.** After [Module 09](../09-CaseStudy/README.md),
   return here and choose the other lessons for your goals. Start with
   [integration](./mcp-integration/README.md), or choose a topic from the table.

The OAuth and Entra lessons are intermediate; the other lessons are advanced.
Plan an estimated **60–120 minutes per lesson**, excluding setup, downloads,
and cloud provisioning. The index is for navigation, not a timed lesson.

## Overview

Use the local examples to learn protocol behavior, then evaluate identity,
service availability, and capacity separately before deploying.

The runnable lessons use modern discovery and per-request metadata without an
initialization handshake or protocol session. Deprecated Roots and Sampling
examples have been replaced with explicit context and direct provider calls.
Tasks are an optional extension, not an experimental core feature.
A multi-round-trip request (MRTR) lets a server ask for additional input and
the client retry the operation with the response.

## Learning objectives

By the end of this lesson, you will be able to:

- Implement multi-modal capabilities within MCP frameworks
- Design scalable MCP architectures for high-demand scenarios
- Apply security best practices aligned with MCP's security principles
- Integrate MCP with enterprise AI systems and frameworks
- Optimize performance and reliability in production environments

## Lessons and sample projects

| Link | Title | Description |
| ------ | ------- | ------------- |
| [5.1 Integration with Azure](./mcp-integration/README.md) | Integrate with Azure | Learn how to integrate your MCP Server on Azure |
| [5.2 Multi modal sample](./mcp-multi-modality/README.md) | MCP Multi modal samples | Samples for audio, image and multi modal response |
| [5.3 MCP OAuth2 sample](./mcp-oauth2-demo/README.md) | OAuth2 demo | Local resource-bound authorization and real MCP tools; Azure deployment requires separate configuration and validation. |
| [5.4 Explicit context](./mcp-root-contexts/README.md) | Explicit context | Pass context through arguments, resource URIs, and authorized server-minted handles |
| [5.5 Routing](./mcp-routing/README.md) | Routing | Learn different types of routing |
| [5.6 Call a model directly](./mcp-sampling/README.md) | Call a model directly | Replace deprecated Sampling with bounded, explicitly configured provider calls |
| [5.7 Scaling](./mcp-scaling/README.md) | Scaling | Learn about scaling |
| [5.8 Security](./mcp-security/README.md) | Security | Secure your MCP Server |
| [5.9 Web Search sample](./web-search-mcp/README.md) | Web Search MCP | Python MCP server and client integrating with SerpAPI for real-time web, news, product search, and Q&A. Demonstrates multi-tool orchestration, external API integration, and robust error handling. |
| [5.10 Realtime Streaming](./mcp-realtimestreaming/README.md) | Streaming | Real-time data streaming has become essential in today's data-driven world, where businesses and applications require immediate access to information to make timely decisions. |
| [5.11 Realtime Web Search](./mcp-realtimesearch/README.md) | Web Search | Real-time web search how MCP transforms real-time web search by providing a standardized approach to context management across AI models, search engines, and applications. |
| [5.12  Entra ID Authentication for Model Context Protocol Servers](./mcp-security-entra/README.md) | Entra ID Authentication | Microsoft Entra ID provides a robust cloud-based identity and access management solution, helping ensure that only authorized users and applications can interact with your MCP server. |
| [5.13 Microsoft Foundry Agent Integration](./mcp-foundry-agent-integration/README.md) | Microsoft Foundry Integration | Learn how to integrate Model Context Protocol servers with Microsoft Foundry agents, enabling powerful tool orchestration and enterprise AI capabilities with standardized external data source connections. |
| [5.14 Context Engineering](./mcp-contextengineering/README.md) | Context Engineering | The future opportunity of context engineering techniques for MCP servers, including context optimization, dynamic context management, and strategies for effective prompt engineering within MCP frameworks. |
| [5.15 MCP Custom Transport](./mcp-transport/README.md) | Custom Transport | Learn how to implement custom transport mechanisms for specialized MCP communication scenarios. |
| [5.16 Protocol Features Deep Dive](./mcp-protocol-features/README.md) | Protocol Features | Master advanced protocol features including progress notifications, request cancellation, resource templates, and error handling patterns. |
| [5.17 Adversarial Multi-Agent Reasoning](./mcp-adversarial-agents/README.md) | Adversarial Agents | Use two agents with opposing positions, sharing a single MCP tool set, to catch hallucinations, surface edge cases, and produce better-calibrated outputs through structured debate. |
| [5.18 Hosted Agent with Foundry Toolbox](./mcp-foundry-toolbox/README.md) | Foundry Toolbox | **Optional – cloud required.** Build a Python or .NET hosted agent that gets its tools from a Microsoft Foundry toolbox, ask the user before tools that need approval, pin toolbox versions, and use tool search. Needs Azure (paid resources). |
| [5.19 Beta extensions](./mcp-beta-extensions/README.md) | Extensions | **Elective.** Compare Skills, Server Cards and Events by lifecycle stage and date, then run a local poll-mode Events fixture. None of these is mandatory core. |
| [5.20 Tasks extension: return a task, not a promise](./mcp-tasks/README.md) | Extensions | Negotiate the Beta Tasks extension, return a durable task handle for a long tool call, then poll, supply input with `tasks/update`, cancel, and resume after a restart. Tasks stay unused without opt-in. |
| [5.21 Gateway policy: authorize the request a gateway actually forwards](./mcp-gateway-policy/README.md) | Gateways | Check routing and `Mcp-Param-*` headers against the body, authorize from the token, step up scopes, propagate W3C trace context, and retry lost writes safely. Python and TypeScript, with an optional APIM policy. |
| [5.22 Enterprise auth: who issued this token, and for whom?](./mcp-enterprise-auth/README.md) | Enterprise authorization (elective) | Compare user delegation, client credentials and the Enterprise-Managed Authorization ID-JAG exchange by issuer and audience, using local issuers only. Python, TypeScript. |
## Run and validate

For the local Python examples, open PowerShell in `05-AdvancedTopics` and
create and activate a virtual environment:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
$env:PYTHONUNBUFFERED = "1"
python -m pip install -r requirements-test.txt
python -m pytest tests -q
python samples\advanced_client.py
python samples\queue_transport.py
```

The client prints the selected protocol, tools, a resource and a bounded
observation result. The test command reports a pass/fail summary. If a
PowerShell policy prevents activation, use `.\.venv\Scripts\python.exe`
in place of `python` in each command. If a dependency can't be installed,
check your Python version and the package error before rerunning.

On Windows with Python 3.13.14, the stdio client and offline notebook timed
out during discovery without `PYTHONUNBUFFERED=1`; setting it as shown allowed
both to run. The underlying cause is unknown, and the workaround may behave
differently with Python 3.13.17. If discovery still times out, use the
in-process queue exercise and report the failure rather than treating it as a
successful run.

The [sample index](./samples/README.md) maps each lesson to executable source.
Tests use actual official MCP clients with mocked cloud/provider boundaries.
The [offline notebook](./mcp-foundry-agent-integration/mcp_support_local.ipynb)
requires no cloud credentials. For agent integration, use the Python bridge
and offline protocol exercise.

**UNVERIFIED:** Live Azure/Foundry, external identity providers, SerpAPI,
and broker deployment haven't been tested here because the required resources
and credentials weren't available. Load characteristics haven't been measured;
measure them against your deployment.
Synthetic local data is labeled explicitly and is
never a production fallback. Local arithmetic HTTP examples aren't secured deployments;
use the OAuth sample for a protected transport and review the current
[authorization](./mcp-security/README.md) requirements.

## Additional references

For the most up-to-date information on advanced MCP topics, refer to:

- [MCP Documentation](https://modelcontextprotocol.io/)
- [MCP Specification (2026-07-28)](https://modelcontextprotocol.io/specification/2026-07-28/)
- [GitHub Repository](https://github.com/modelcontextprotocol)
- [Open Worldwide Application Security Project (OWASP) risks][owasp] -
  Security risks and mitigations
- [Sherpa security workshop](https://azure-samples.github.io/sherpa/) -
  Hands-on security training

[owasp]: https://microsoft.github.io/mcp-azure-security-guide/mcp/

## Key takeaways

- Multi-modal MCP implementations extend AI capabilities beyond text processing
- Scale enterprise deployments with measured horizontal and vertical scaling
- Comprehensive security measures protect data and ensure proper access control
- Integrate Azure OpenAI and Microsoft Foundry through explicit boundaries
- Optimize architecture and manage resources deliberately

## Exercise

Design an enterprise-grade MCP implementation for a specific use case:

1. Identify multi-modal requirements for your use case
2. Outline the security controls needed to protect sensitive data
3. Design a scalable architecture that can handle varying load
4. Plan integration points with enterprise AI systems
5. Document potential performance bottlenecks and mitigation strategies

## Additional resources

- [Azure OpenAI Documentation](https://learn.microsoft.com/en-us/azure/ai-services/openai/)
- [Microsoft Foundry documentation](https://learn.microsoft.com/azure/foundry/)

---

## What's next

In Stage 3, start with [OAuth](./mcp-oauth2-demo/README.md). In Stage 5,
start with [integration](./mcp-integration/README.md) or use the lesson table
to select an advanced topic. After finishing your chosen topics, continue to
[community contributions](../06-CommunityContributions/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
This document has been translated using AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). While we strive for accuracy, please be aware that automated translations may contain errors or inaccuracies. The original document in its native language should be considered the authoritative source. For critical information, professional human translation is recommended. We are not liable for any misunderstandings or misinterpretations arising from the use of this translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->