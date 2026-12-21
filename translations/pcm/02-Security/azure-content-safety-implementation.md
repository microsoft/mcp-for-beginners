# Implement Azure Content Safety with MCP

Dis lesson dey follow [MCP specification 2026-07-28][mcp-spec].
Follow di current [authorization requirements](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)
and [official security best practices](https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices).
E dey describe one integration pattern, no be Azure SDK implementation wey fit run.
Di local authorization sample wey follow am no dey deploy any Azure resources.

[mcp-spec]: https://modelcontextprotocol.io/specification/2026-07-28/

**Level:** Intermediate design reference. **Estimated time:** 20 minutes,
no include setup.

**Prerequisites:** Read [Azure Content Safety concepts](./azure-content-safety.md)
and complete di [security lesson](./README.md). **Middleware** na code wey
dey run as part of request processing; one **classifier** dey analyze content to find
possible risks. Result from classifier no dey give authorization. See di
[advanced terms](./README.md#terms-for-the-advanced-references) for OAuth
request terms. Dis page dey describe where checks suppose dey; e no be Azure SDK implementation wey fit run.
Use di Azure quickstart wey dem link for service setup.

## Learning objectives

After you read dis design reference, you go fit:

- Put content inspection and authorization inside request flow.
- Describe wetin to do if required inspection check time out.

> **OWASP MCP Risk Addressed**: [MCP06 - Intent Flow Subversion](https://microsoft.github.io/mcp-azure-security-guide/mcp/mcp06-prompt-injection/)

To make MCP security stronger against prompt injection, tool poisoning, and other AI-specific vulnerabilities, we highly recommend say make you integrate Azure Content Safety. Dis implementation guide follow di [MCP Security Summit Workshop (Sherpa)](https://azure-samples.github.io/sherpa/) Camp 3: I/O Security.

## Integration with MCP Server

To integrate Azure Content Safety with your MCP server, add di content safety filter as middleware inside your request processing pipeline:

1. Initialize di filter when server dey start.
2. Authenticate every request, validate scopes and arguments, and check im
   `Host`, `Origin`, wey dem reserve `_meta`, and mirrored HTTP headers.
3. Inspect content wey you no trust before tool execution. Make operation permissions
   no depend on wetin di content classifier decide.
4. Inspect content wey dey go out before you return am, including content wey you get
   from downstream tools. Keep di protocol `resultType` envelope.
5. Record safety events wey don redact and alert when policy break, but no
   log tokens, personal data, or raw sensitive content.
6. If inspection fail, stop di protected action and return clear
   error. No ever continue as if safety check don pass.

MCP `2026-07-28` no get initialization handshake or protocol session. Use
`server/discover` and clear arguments or handles wey tie to principal. For
MRTR, authorize again and inspect content for every retry; verify protected
`requestState` before you use am. See di
[request-model checklist](./README.md#secure-the-current-request-model).

Content inspection fit help identify unsafe or adversarial text, but e no fit
guarantee say e go detect tool poisoning, data exfiltration, or harmful content.
Use tool integrity checks, access controls, and output handling as separate
defenses.

## Check one failure path

Suppose di inspection service time out before one tool do action
wey your policy require say make dem inspect. Stop dat action and return
clear error instead of treating di timeout like say check don pass. Retry only
after dem authorize new request and inspection succeed.

## Best Practices for Azure Content Safety Integration

1. **Custom Blocklists**: Create custom blocklists specially for MCP injection patterns
2. **Severity Tuning**: Adjust severity thresholds based on your specific use case and risk tolerance
3. **Comprehensive Coverage**: Apply content safety checks to all inputs and outputs
4. **Caching**: Key inspection results by content, policy/model version, and
   tenant boundary. Follow `ttlMs`/`cacheScope` for MCP results; no reuse
   another principal's cached content or authorization decisions.
5. **Failure behavior**: Fail closed for operations wey require inspection
   when service time out or no dey available; return clear error
6. **User Feedback**: Give users clear feedback when safety concerns block content
7. **Continuous Improvement**: Regularly update blocklists and patterns based on emerging threats

Classifiers no dey reliably stop every prompt injection. Treat content wey dem accept
as untrusted, enforce least privilege, lock down filesystem access after
resolving symlinks, and keep human approval for sensitive actions.

## Additional Resources

### OWASP MCP Security Guidance
- [OWASP MCP Azure Security Guide](https://microsoft.github.io/mcp-azure-security-guide/) - Complete OWASP MCP Top 10 with Azure implementation
- [MCP06 - Prompt Injection](https://microsoft.github.io/mcp-azure-security-guide/mcp/mcp06-prompt-injection/) - Detailed prompt injection mitigation patterns
- [MCP Security Summit Workshop](https://azure-samples.github.io/sherpa/) - Hands-on Camp 3: I/O Security dey cover content safety

### Azure Documentation
- [Azure Content Safety Overview](https://learn.microsoft.com/azure/ai-services/content-safety/)
- [Prompt Shields Documentation](https://learn.microsoft.com/azure/ai-services/content-safety/concepts/jailbreak-detection)
- [Azure AI Content Safety Quickstart](https://learn.microsoft.com/azure/ai-services/content-safety/quickstart-text)

## Takeaway

Inspect content as separate layer and stop protected actions when required
inspection fail. Continue to authorize requests and restrict tool access.

## What's Next

- Previous: [Azure Content Safety concepts](./azure-content-safety.md)
- Go back to: [Security lesson](./README.md)
- Continue di core journey: [Simple authentication](../03-GettingStarted/11-simple-auth/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dis document don translate wit AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). Even tho we dey try make am correct, abeg make you know say automated translation fit get errors or mistakes. Di original document for dia own language na im be di correct source. For important info, make person wey sabi human translation do am. We no go responsible for any misunderstanding or wrong understanding wey fit happen because of dis translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->