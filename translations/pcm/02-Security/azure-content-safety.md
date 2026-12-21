# Advanced MCP Security with Azure Content Safety

Dis lesson target [MCP specification 2026-07-28][mcp-spec].
Apply di current [authorization requirements](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)
and [security best practices](https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices)
before you add content inspection. Content filtering na one layer of defense,
e no be proof say dem authorize an operation or say tool output safe.

[mcp-spec]: https://modelcontextprotocol.io/specification/2026-07-28/

**Level:** Beginner-to-intermediate concept. **Estimated time:** 20 minutes,
no include setup.

**Prerequisites:** Complete di [security lesson](./README.md) first. A
**jailbreak attempt** na attempt to make an AI system ignore its safeguards.
Content inspection dey check text for risks; e no dey decide whether caller
get permission. You no need Azure account or deployment for dis concept.

## Learning objectives

After you read dis concept, you go fit:

- Describe how content inspection fit help identify risky text.
- Explain why passing inspection result no replace authorization.

For JWT and MRTR, see di [advanced terms](./README.md#terms-for-the-advanced-references).

> **OWASP MCP Risk Addressed**: [MCP06 - Intent Flow Subversion](https://microsoft.github.io/mcp-azure-security-guide/mcp/mcp06-prompt-injection/)

Azure Content Safety get several powerful tools wey fit make your MCP implementations more secure. To get hands-on implementation experience, see [MCP Security Summit Workshop (Sherpa)](https://azure-samples.github.io/sherpa/) Camp 3: I/O Security.

## Prompt Shields

Microsoft AI Prompt Shields dey help detect direct and indirect prompt injection
attempts through:

1. **Advanced Detection**: E dey use machine learning to identify malicious instructions wey dey inside content.
2. **Spotlighting**: E dey transform input text to help AI systems tell valid instructions apart from external inputs.
3. **Delimiters and Datamarking**: E dey mark boundaries between trusted and untrusted data.
4. **Content Safety Integration**: E dey work with Azure AI Content Safety to detect jailbreak attempts and harmful content.
5. **Continuous Updates**: Microsoft dey regularly update protection mechanisms against new threats.

## Implementing Azure Content Safety with MCP

Application fit join different controls together:
- Scan inputs before processing
- Validate outputs before returning them
- Use blocklists for known harmful patterns
- Use Azure content safety models wey dem dey update continuously

## Keep request and trust boundaries

Authorize each request on its own. Validate di required `_meta` fields
and HTTP `MCP-Protocol-Version`, `Mcp-Method`, plus any applicable `Mcp-Name`
headers before dispatch. No MCP handshake or protocol session dey involved.
Use `server/discover`, explicit tool arguments, and state wey dey tied to principal
handles as described for di [module checklist](./README.md#secure-the-current-request-model).

Treat retrieved documents and tool output as untrusted data, even after a
classifier accepts dem. Restrict tool permissions, lock down filesystem access,
and require approval for sensitive actions. Detector fit miss an injection;
it must never give new permissions or replace JWT/scope validation.
MRTR retries need fresh authorization and content checks.

## Check wetin you understand

Caller wey get authorization ask for summary of retrieved document. Content
inspection service no flag di document, but e get instruction
to send other files somewhere else. Assistant suppose send dem?

**Answer:** No. Detector fit miss attack, and passing result no
give permission to send files. Treat di document as untrusted and separately
authorize di proposed action, and ask for approval where e make sense.

## Azure Content Safety Resources

To learn more about how to implement Azure Content Safety with your MCP servers, check these official resources:

1. [Azure AI Content Safety Documentation](https://learn.microsoft.com/azure/ai-services/content-safety/) - Official documentation for Azure Content Safety.
2. [Prompt Shield Documentation](https://learn.microsoft.com/azure/ai-services/content-safety/concepts/jailbreak-detection) - Learn how to prevent prompt injection attacks.
3. [Content Safety API Reference](https://learn.microsoft.com/rest/api/contentsafety/operation-groups) - Detailed API reference for implementing Content Safety.
4. [Quickstart: Azure Content Safety with C#](https://learn.microsoft.com/azure/ai-services/content-safety/quickstart-text?pivots=programming-language-csharp) - Quick implementation guide wey use C#.
5. [Content Safety Client Libraries](https://learn.microsoft.com/azure/ai-services/content-safety/quickstart-text) - Client libraries for different programming languages.
6. [Detecting Jailbreak Attempts](https://learn.microsoft.com/azure/ai-services/content-safety/concepts/jailbreak-detection) - Specific guidance on detecting and preventing jailbreak attempts.
7. [Azure AI security best practices](https://learn.microsoft.com/azure/security/fundamentals/ai-security-best-practices) - Defense-in-depth guidance, including content filtering and Prompt Shields.

For implementation wey go deeper, see our [Azure Content Safety Implementation guide](./azure-content-safety-implementation.md).

## Takeaway

Content inspection dey help identify risky text, but e no turn untrusted content
into instruction wey get authorization.

## Wetin Next

- Previous: [Security lesson](./README.md)
- Optional next: [Azure Content Safety implementation pattern](./azure-content-safety-implementation.md)
- Return to: [Security Module Overview](./README.md)
- Continue di core journey: [Simple authentication](../03-GettingStarted/11-simple-auth/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dis document don translate wit AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). Even tho we dey try make am correct, abeg make you know say automated translation fit get errors or mistakes. Di original document for dia own language na im be di correct source. For important info, make person wey sabi human translation do am. We no go responsible for any misunderstanding or wrong understanding wey fit happen because of dis translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->