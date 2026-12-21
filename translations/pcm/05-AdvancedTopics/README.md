# Advanced topics for MCP

Dis lesson dey focus on [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Python examples dey use **3.13.17** and di official `mcp` SDK **2.3.0**.
Di OAuth sample dey use Java **25.0.5.1+2**, Spring AI **2.1.0**, and MCP Java
SDK **2.2.0**. See [samples wey fit run](./samples/README.md) for all provider versions
and [OAuth setup](./mcp-oauth2-demo/README.md) for Maven and Spring Boot versions.

[![Advanced MCP: Secure, Scalable, and Multi-modal AI Agents](../../../translated_images/pcm/06.42259eaf91fccfc6.webp)](https://youtu.be/4yjmGvJzYdY)

Select di image to watch di lesson video.

Explore multimodal integration, scalability, security, and enterprise
integration for Model Context Protocol (MCP) applications.

## Where dis module dey fit

Module numbers no show di order wey you suppose read every lesson. Go back to dis
index for two points for di guided journey:

1. **Stage 3: authorization.** Finish [Module 02 security](../02-Security/README.md)
   and [simple authentication](../03-GettingStarted/11-simple-auth/README.md).
   Then go through [OAuth](./mcp-oauth2-demo/README.md) and
   [Microsoft Entra ID](./mcp-security-entra/README.md), for dat order. Go back
   to [testing](../03-GettingStarted/08-testing/README.md) and deployment.
2. **Stage 5: advanced topics.** After [Module 09](../09-CaseStudy/README.md),
   go back here and choose di other lessons wey match wetin you want do. Start with
   [integration](./mcp-integration/README.md), or choose topic from di table.

Di OAuth and Entra lessons dey for intermediate level; di other lessons dey advanced level.
Plan around **60–120 minutes for each lesson**, no include setup, downloads,
and cloud provisioning. Di index na for navigation, e no be lesson wey get fixed time.

## Overview

Use di local examples to learn how di protocol dey work, then check identity,
service availability, and capacity separately before you deploy.

Di lessons wey fit run dey use modern discovery and metadata for each request without
initialization handshake or protocol session. We don replace deprecated Roots and Sampling
examples with clear context and direct provider calls.
Tasks na optional extension, e no be experimental core feature.
A request wey need multiple round trips (MRTR) dey allow server ask for more input and
di client try di operation again with di response.

## Learning objectives

By di end of dis lesson, you go fit:

- Implement multi-modal capabilities inside MCP frameworks
- Design MCP architectures wey fit scale for high-demand situations
- Follow security best practices wey match MCP security principles
- Integrate MCP with enterprise AI systems and frameworks
- Improve performance and reliability for production environments

## Lessons and sample projects

| Link | Title | Description |
| ------ | ------- | ------------- |
| [5.1 Integration with Azure](./mcp-integration/README.md) | Integrate with Azure | Learn how to integrate your MCP Server on Azure |
| [5.2 Multi modal sample](./mcp-multi-modality/README.md) | MCP Multi modal samples | Samples for audio, image and multi modal response |
| [5.3 MCP OAuth2 sample](./mcp-oauth2-demo/README.md) | OAuth2 demo | Local resource-bound authorization and real MCP tools; Azure deployment need separate configuration and validation. |
| [5.4 Explicit context](./mcp-root-contexts/README.md) | Explicit context | Pass context through arguments, resource URIs, and authorized server-minted handles |
| [5.5 Routing](./mcp-routing/README.md) | Routing | Learn different types of routing |
| [5.6 Call a model directly](./mcp-sampling/README.md) | Call a model directly | Replace deprecated Sampling with provider calls wey get clear limits and configuration |
| [5.7 Scaling](./mcp-scaling/README.md) | Scaling | Learn about scaling |
| [5.8 Security](./mcp-security/README.md) | Security | Secure your MCP Server |
| [5.9 Web Search sample](./web-search-mcp/README.md) | Web Search MCP | Python MCP server and client wey dey integrate with SerpAPI for real-time web, news, product search, and Q&A. E show multi-tool orchestration, external API integration, and strong error handling. |
| [5.10 Realtime Streaming](./mcp-realtimestreaming/README.md) | Streaming | Real-time data streaming don become important for today data-driven world, where businesses and applications need immediate access to information to make decisions on time. |
| [5.11 Realtime Web Search](./mcp-realtimesearch/README.md) | Web Search | Real-time web search: how MCP dey change real-time web search by providing one standard way to manage context across AI models, search engines, and applications. |
| [5.12 Entra ID Authentication for Model Context Protocol Servers](./mcp-security-entra/README.md) | Entra ID Authentication | Microsoft Entra ID dey provide strong cloud-based identity and access management solution, wey dey help make sure say only authorized users and applications fit interact with your MCP server. |
| [5.13 Microsoft Foundry Agent Integration](./mcp-foundry-agent-integration/README.md) | Microsoft Foundry Integration | Learn how to integrate Model Context Protocol servers with Microsoft Foundry agents, so dem fit coordinate tools well and provide enterprise AI capabilities through standard connections to external data sources. |
| [5.14 Context Engineering](./mcp-contextengineering/README.md) | Context Engineering | Di future opportunity wey context engineering techniques fit bring for MCP servers, including context optimization, dynamic context management, and strategies for effective prompt engineering inside MCP frameworks. |
| [5.15 MCP Custom Transport](./mcp-transport/README.md) | Custom Transport | Learn how to implement custom transport methods for special MCP communication situations. |
| [5.16 Protocol Features Deep Dive](./mcp-protocol-features/README.md) | Protocol Features | Master advanced protocol features including progress notifications, request cancellation, resource templates, and error handling patterns. |
| [5.17 Adversarial Multi-Agent Reasoning](./mcp-adversarial-agents/README.md) | Adversarial Agents | Use two agents wey get opposite positions and share one MCP tool set, to catch hallucinations, show edge cases, and produce better-calibrated outputs through structured debate. |
| [5.18 Hosted Agent with Foundry Toolbox](./mcp-foundry-toolbox/README.md) | Foundry Toolbox | **Optional – cloud needed.** Build Python or .NET hosted agent wey get e tools from Microsoft Foundry toolbox, ask di user before using tools wey need approval, pin toolbox versions, and use tool search. Azure (paid resources). |
| [5.19 Beta extensions](./mcp-beta-extensions/README.md) | Extensions | **Optional.** Compare Skills, Server Cards and Events by lifecycle stage and date, then run local poll-mode Events fixture. None of dem dey compulsory core. |
| [5.20 Tasks extension: return a task, no be promise](./mcp-tasks/README.md) | Extensions | Negotiate di Beta Tasks extension, return durable task handle for long tool call, then poll, provide input with `tasks/update`, cancel, and continue after restart. Tasks no go dey used unless you opt in. |
| [5.21 Gateway policy: authorize di request wey gateway really forward](./mcp-gateway-policy/README.md) | Gateways | Check routing and `Mcp-Param-*` headers against di body, authorize from di token, increase scopes when needed, pass W3C trace context along, and retry lost writes safely. Python and TypeScript, with optional APIM policy. |
| [5.22 Enterprise auth: who issue dis token, and for who?](./mcp-enterprise-auth/README.md) | Enterprise authorization (optional) | Compare user delegation, client credentials and di Enterprise-Managed Authorization ID-JAG exchange by issuer and audience, using local issuers only. Python, TypeScript. |
## Run and validate

For di local Python examples, open PowerShell inside `05-AdvancedTopics` and
create and activate virtual environment:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
$env:PYTHONUNBUFFERED = "1"
python -m pip install -r requirements-test.txt
python -m pytest tests -q
python samples\advanced_client.py
python samples\queue_transport.py
```

Di client print di selected protocol, tools, one resource and one observation result wey get clear limit. Di test command show summary of pass
fail. If one/fail
PowerShell policy no allow activation, use `.\.venv\Scripts\python.exe`
instead of `python` for each command. If dem no fit install one dependency,
check your Python version and di package error before you run am again.

For Windows with Python 3.13.14, di stdio client and offline notebook time
out during discovery without `PYTHONUNBUFFERED=1`; setting am as e show allow
both to run. Nobody know di cause, and di workaround fit behave
differently with Python 3.13.17. If discovery still time out, use di
in-process queue exercise and report di failure instead of treating am like
successful run.

Di [sample index](./samples/README.md) show which executable source each lesson dey use.
Tests dey use real official MCP clients with mocked cloud/provider boundaries.
Di [offline notebook](./mcp-foundry-agent-integration/mcp_support_local.ipynb)
no need cloud credentials. For agent integration, use di Python bridge
and offline protocol exercise.

**NO VERIFY:** Live Azure/Foundry, external identity providers, SerpAPI,
and broker deployment never get tested here because di resources
and credentials wey dem need no dey available. Dem never measure load;
measure am against your deployment.
Dem label synthetic local data clearly and
dem no ever use am as production fallback. Local arithmetic HTTP examples no be secured deployments;
use di OAuth sample for protected transport and check di current
[authorization](./mcp-security/README.md) requirements.

## Additional references

For di latest information about advanced MCP topics, check:

- [MCP Documentation](https://modelcontextprotocol.io/)
- [MCP Specification (2026-07-28)](https://modelcontextprotocol.io/specification/2026-07-28/)
- [GitHub Repository](https://github.com/modelcontextprotocol)
- [Open Worldwide Application Security Project (OWASP) risks][owasp] -
  Security risks and mitigations
- [Sherpa security workshop](https://azure-samples.github.io/sherpa/) -
  Hands-on security training

[owasp]: https://microsoft.github.io/mcp-azure-security-guide/mcp/

## Key takeaways

- Multi-modal MCP implementations dey extend AI capabilities pass text processing
- Scale enterprise deployments with measured horizontal and vertical scaling
- Complete security measures dey protect data and make sure access control dey correct
- Integrate Azure OpenAI and Microsoft Foundry through clear boundaries
- Improve architecture and manage resources with care

## Exercise

Design enterprise-grade MCP implementation for one specific use case:

1. Identify multi-modal requirements for your use case
2. Outline di security controls wey you need to protect sensitive data
3. Design scalable architecture wey fit handle different levels of load
4. Plan integration points with enterprise AI systems
5. Document possible performance bottlenecks and ways to reduce dem

## Additional resources

- [Azure OpenAI Documentation](https://learn.microsoft.com/en-us/azure/ai-services/openai/)
- [Microsoft Foundry documentation](https://learn.microsoft.com/azure/foundry/)

---

## Wetin next

For Stage 3, start with [OAuth](./mcp-oauth2-demo/README.md). For Stage 5,
start with [integration](./mcp-integration/README.md) or use di lesson table
to select advanced topic. After you finish di topics wey you choose, continue to
[community contributions](../06-CommunityContributions/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dis document don translate wit AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). Even tho we dey try make am correct, abeg make you know say automated translation fit get errors or mistakes. Di original document for dia own language na im be di correct source. For important info, make person wey sabi human translation do am. We no go responsible for any misunderstanding or wrong understanding wey fit happen because of dis translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->