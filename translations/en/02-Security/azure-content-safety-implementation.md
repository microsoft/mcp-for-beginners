# Implementing Azure Content Safety with MCP

This lesson targets [MCP specification 2026-07-28][mcp-spec].
Apply the current [authorization requirements](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)
and [official security best practices](https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices).
It describes an integration pattern, not a runnable Azure SDK implementation.
No Azure resources are deployed by the accompanying local authorization sample.

[mcp-spec]: https://modelcontextprotocol.io/specification/2026-07-28/

**Level:** Intermediate design reference. **Estimated time:** 20 minutes,
excluding setup.

**Prerequisites:** Read [Azure Content Safety concepts](./azure-content-safety.md)
and complete the [security lesson](./README.md). **Middleware** is code that
runs as part of request processing; a **classifier** analyzes content for
potential risks. A classifier's result does not grant authorization. See the
[advanced terms](./README.md#terms-for-the-advanced-references) for OAuth
request terms. This page describes where checks belong; it is not a runnable
Azure SDK implementation. Use the linked Azure quickstart for service setup.

## Learning objectives

After reading this design reference, you will be able to:

- Place content inspection and authorization in a request flow.
- Describe what to do when a required inspection check times out.

> **OWASP MCP Risk Addressed**: [MCP06 - Intent Flow Subversion](https://microsoft.github.io/mcp-azure-security-guide/mcp/mcp06-prompt-injection/)

To strengthen MCP security against prompt injection, tool poisoning, and other AI-specific vulnerabilities, integrating Azure Content Safety is highly recommended. This implementation guide aligns with the [MCP Security Summit Workshop (Sherpa)](https://azure-samples.github.io/sherpa/) Camp 3: I/O Security.

## Integration with MCP Server

To integrate Azure Content Safety with your MCP server, add the content safety filter as middleware in your request processing pipeline:

1. Initialize the filter during server startup.
2. Authenticate each request, validate scopes and arguments, and check its
   `Host`, `Origin`, reserved `_meta`, and mirrored HTTP headers.
3. Inspect untrusted content before tool execution. Keep operation permissions
   independent from the content classifier's decision.
4. Inspect outgoing content before returning it, including content obtained
   from downstream tools. Preserve the protocol's `resultType` envelope.
5. Record redacted safety events and alert on policy violations without
   logging tokens, personal data, or raw sensitive content.
6. On inspection failure, stop the protected action and return an explicit
   error. Never continue as if a safety check passed.

MCP `2026-07-28` has no initialization handshake or protocol session. Use
`server/discover` and explicit arguments or principal-bound handles. For
MRTR, reauthorize and inspect content on every retry; verify protected
`requestState` before using it. See the
[request-model checklist](./README.md#secure-the-current-request-model).

Content inspection can help identify unsafe or adversarial text, but it can't
guarantee detection of tool poisoning, data exfiltration, or harmful content.
Use tool integrity checks, access controls, and output handling as separate
defenses.

## Check a failure path

Suppose the inspection service times out before a tool performs an action
that your policy requires it to inspect. Stop that action and return an
explicit error instead of treating the timeout as a passing result. Retry only
after a new request is authorized and inspection succeeds.

## Best Practices for Azure Content Safety Integration

1. **Custom Blocklists**: Create custom blocklists specifically for MCP injection patterns
2. **Severity Tuning**: Adjust severity thresholds based on your specific use case and risk tolerance
3. **Comprehensive Coverage**: Apply content safety checks to all inputs and outputs
4. **Caching**: Key inspection results by content, policy/model version, and
   tenant boundary. Respect `ttlMs`/`cacheScope` for MCP results; don't reuse
   another principal's cached content or authorization decisions.
5. **Failure behavior**: Fail closed for operations that require inspection
   when the service times out or is unavailable; return an explicit error
6. **User Feedback**: Provide clear feedback to users when content is blocked due to safety concerns
7. **Continuous Improvement**: Regularly update blocklists and patterns based on emerging threats

Classifiers don't reliably prevent every prompt injection. Treat accepted
content as untrusted, enforce least privilege, jail filesystem access after
resolving symlinks, and keep human approval for sensitive actions.

## Additional Resources

### OWASP MCP Security Guidance
- [OWASP MCP Azure Security Guide](https://microsoft.github.io/mcp-azure-security-guide/) - Comprehensive OWASP MCP Top 10 with Azure implementation
- [MCP06 - Prompt Injection](https://microsoft.github.io/mcp-azure-security-guide/mcp/mcp06-prompt-injection/) - Detailed prompt injection mitigation patterns
- [MCP Security Summit Workshop](https://azure-samples.github.io/sherpa/) - Hands-on Camp 3: I/O Security covers content safety

### Azure Documentation
- [Azure Content Safety Overview](https://learn.microsoft.com/azure/ai-services/content-safety/)
- [Prompt Shields Documentation](https://learn.microsoft.com/azure/ai-services/content-safety/concepts/jailbreak-detection)
- [Azure AI Content Safety Quickstart](https://learn.microsoft.com/azure/ai-services/content-safety/quickstart-text)

## Takeaway

Inspect content as a separate layer and stop protected actions when a required
inspection fails. Continue to authorize requests and restrict tool access.

## What's Next

- Previous: [Azure Content Safety concepts](./azure-content-safety.md)
- Return to: [Security lesson](./README.md)
- Continue the core journey: [Simple authentication](../03-GettingStarted/11-simple-auth/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
This document has been translated using AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). While we strive for accuracy, please be aware that automated translations may contain errors or inaccuracies. The original document in its native language should be considered the authoritative source. For critical information, professional human translation is recommended. We are not liable for any misunderstandings or misinterpretations arising from the use of this translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->