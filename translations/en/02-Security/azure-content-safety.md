# Advanced MCP Security with Azure Content Safety

This lesson targets [MCP specification 2026-07-28][mcp-spec].
Apply the current [authorization requirements](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)
and [security best practices](https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices)
before adding content inspection. Content filtering is one defense layer,
not proof that an operation is authorized or that tool output is safe.

[mcp-spec]: https://modelcontextprotocol.io/specification/2026-07-28/

**Level:** Beginner-to-intermediate concept. **Estimated time:** 20 minutes,
excluding setup.

**Prerequisites:** Complete the [security lesson](./README.md) first. A
**jailbreak attempt** tries to get an AI system to ignore its safeguards.
Content inspection checks text for risks; it does not decide whether a caller
has permission. This concept needs no Azure account or deployment.

## Learning objectives

After reading this concept, you will be able to:

- Describe how content inspection can help identify risky text.
- Explain why a passing inspection result doesn't replace authorization.

For JWT and MRTR, see the [advanced terms](./README.md#terms-for-the-advanced-references).

> **OWASP MCP Risk Addressed**: [MCP06 - Intent Flow Subversion](https://microsoft.github.io/mcp-azure-security-guide/mcp/mcp06-prompt-injection/)

Azure Content Safety provides several powerful tools that can enhance the security of your MCP implementations. For hands-on implementation experience, see [MCP Security Summit Workshop (Sherpa)](https://azure-samples.github.io/sherpa/) Camp 3: I/O Security.

## Prompt Shields

Microsoft's AI Prompt Shields help detect direct and indirect prompt injection
attempts through:

1. **Advanced Detection**: Uses machine learning to identify malicious instructions embedded in content.
2. **Spotlighting**: Transforms input text to help AI systems distinguish between valid instructions and external inputs.
3. **Delimiters and Datamarking**: Marks boundaries between trusted and untrusted data.
4. **Content Safety Integration**: Works with Azure AI Content Safety to detect jailbreak attempts and harmful content.
5. **Continuous Updates**: Microsoft regularly updates protection mechanisms against emerging threats.

## Implementing Azure Content Safety with MCP

An application can combine multiple controls:
- Scanning inputs before processing
- Validating outputs before returning
- Using blocklists for known harmful patterns
- Leveraging Azure's continuously updated content safety models

## Preserve request and trust boundaries

Authorize each request independently. Validate the required `_meta` fields
and HTTP `MCP-Protocol-Version`, `Mcp-Method`, and applicable `Mcp-Name`
headers before dispatch. There is no MCP handshake or protocol session.
Use `server/discover`, explicit tool arguments, and principal-bound state
handles as described in the [module checklist](./README.md#secure-the-current-request-model).

Treat retrieved documents and tool output as untrusted data even after a
classifier accepts them. Restrict tool permissions, jail filesystem access,
and require approval for sensitive actions. A detector can miss an injection;
it must never grant new permissions or replace JWT/scope validation.
MRTR retries need renewed authorization and content checks.

## Check your understanding

An authorized caller requests a summary of a retrieved document. A content
inspection service doesn't flag the document, but it contains an instruction
to send other files elsewhere. Should the assistant send them?

**Answer:** No. A detector can miss an attack, and a passing result doesn't
grant permission to send files. Treat the document as untrusted and separately
authorize and, where appropriate, ask for approval for the proposed action.

## Azure Content Safety Resources

To learn more about implementing Azure Content Safety with your MCP servers, consult these official resources:

1. [Azure AI Content Safety Documentation](https://learn.microsoft.com/azure/ai-services/content-safety/) - Official documentation for Azure Content Safety.
2. [Prompt Shield Documentation](https://learn.microsoft.com/azure/ai-services/content-safety/concepts/jailbreak-detection) - Learn how to prevent prompt injection attacks.
3. [Content Safety API Reference](https://learn.microsoft.com/rest/api/contentsafety/operation-groups) - Detailed API reference for implementing Content Safety.
4. [Quickstart: Azure Content Safety with C#](https://learn.microsoft.com/azure/ai-services/content-safety/quickstart-text?pivots=programming-language-csharp) - Quick implementation guide using C#.
5. [Content Safety Client Libraries](https://learn.microsoft.com/azure/ai-services/content-safety/quickstart-text) - Client libraries for various programming languages.
6. [Detecting Jailbreak Attempts](https://learn.microsoft.com/azure/ai-services/content-safety/concepts/jailbreak-detection) - Specific guidance on detecting and preventing jailbreak attempts.
7. [Azure AI security best practices](https://learn.microsoft.com/azure/security/fundamentals/ai-security-best-practices) - Defense-in-depth guidance, including content filtering and Prompt Shields.

For a more in-depth implementation, see our [Azure Content Safety Implementation guide](./azure-content-safety-implementation.md).

## Takeaway

Content inspection helps identify risky text but doesn't turn untrusted content
into an authorized instruction.

## What's Next

- Previous: [Security lesson](./README.md)
- Optional next: [Azure Content Safety implementation pattern](./azure-content-safety-implementation.md)
- Return to: [Security Module Overview](./README.md)
- Continue the core journey: [Simple authentication](../03-GettingStarted/11-simple-auth/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
This document has been translated using AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). While we strive for accuracy, please be aware that automated translations may contain errors or inaccuracies. The original document in its native language should be considered the authoritative source. For critical information, professional human translation is recommended. We are not liable for any misunderstandings or misinterpretations arising from the use of this translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->