# MCP security best practices

Dis lesson dey focus on [MCP specification 2026-07-28][mcp-spec].

[mcp-spec]: https://modelcontextprotocol.io/specification/2026-07-28/

**Level:** Reference wey suit intermediate to advanced people. **Estimated time:** 30 minutes,
no include setup.

**Prerequisites:** Complete [security lesson](./README.md) first. A
**JWT** na token format wey carry claims; e audience name the
service wey dem intend, and e scope name the operations wey dem allow. The
[advanced terms](./README.md#terms-for-the-advanced-references) explain MRTR,
PKCE, and client registration.

## Learning objectives

After you read dis reference, you go fit:

- Know the difference between token validation, who own state, and tool-content checks.
- Choose which security checklist sections apply to server review.

## Choose review path

Start with token security, state handles, AI-specific threats, and permissions
(sections 1–4). Sections 5–12 cover optional operational and enterprise
practices. For each control, identify the component wey enforce am and the
evidence wey you go inspect; checklist by itself no secure server.

**Check:** If caller show valid token wey dem issue for another server, make
dis server accept am? No. Dem must issue token for dis server, and e must meet e
authorization requirements, including any scope wey dem require.

> **Important:** Dis document follow
> [MCP Specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28/)
> and the official
> [MCP Security Best Practices](https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices).

Follow the [authorization specification](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)
and [current request-model checklist](./README.md#secure-the-current-request-model).
Use the [runnable authorization sample](./samples/cimd-dcr-auth/README.md) to
practice JWT validation for every request and scopes wey match each operation.

## Current protocol boundaries

MCP `2026-07-28` no get state: no `initialize`, protocol session headers, or
standalone GET stream. Discover capabilities with `server/discover` and send
the reserved `_meta` fields with every request. For HTTP, make version,
method, and named operation match in `MCP-Protocol-Version`, `Mcp-Method`, and
`Mcp-Name`. Validate `Host` and any `Origin`.

Results carry `resultType`; keep cache hints wey depend on caller private and
reauthorize cached reads. Additional input use MRTR, no independent
server-initiated requests. Bind integrity-protected `requestState` to the
caller, original operation, and expiry; reauthorize retries and enforce
single-use when na requirement.

## 🏔️ Hands-On Security Training

For practical implementation experience, we recommend the **[MCP Security Summit Workshop (Sherpa)](https://azure-samples.github.io/sherpa/)** - a full guided journey to secure MCP servers in Azure. The workshop cover all OWASP MCP Top 10 risks with "vulnerable → exploit → fix → validate" method.

All the practices for dis document match the **[OWASP MCP Azure Security Guide](https://microsoft.github.io/mcp-azure-security-guide/)** for guidance on how to implement am for Azure.

## Essential Security Practices for MCP Implementations

The Model Context Protocol bring unique security challenges wey pass
traditional software security. Dis practices handle basic
requirements and MCP-specific threats like prompt injection, tool
poisoning, state-handle hijacking, confused deputy problems, and token
passthrough vulnerabilities.

### **MANDATORY Security Requirements** 

**Critical Requirements from MCP Specification:**

> **MUST NOT**: MCP servers **MUST NOT** accept any tokens wey dem no clearly issue for the MCP server
> 
> **MUST**: MCP servers wey dey implement authorization **MUST** verify ALL inbound requests
>  
> **MUST NOT**: MCP servers **MUST NOT** treat person wey get state handle as authenticated
>
> **MUST**: MCP proxy servers wey dey use static third-party client ID **MUST**
> get consent for every MCP client before dem forward authorization

---

## 1. **Token Security & Authentication**

**Authentication & Authorization Controls:**
   - **Strict Authorization Review**: Do full audit of MCP server authorization logic to make sure na only intended users and clients fit access resources
   - **External Identity Provider Integration**: Use established identity providers like Microsoft Entra ID instead of creating custom authentication
   - **Token Audience Validation**: Always check say dem clearly issue tokens for your MCP server - no ever accept upstream tokens
   - **Proper Token Lifecycle**: Set up secure token rotation, expiration policies, and prevent token replay attacks
   - **Resource discovery**: Publish RFC 9728 metadata and a `resource_metadata`
     challenge; include RFC 8707 `resource` for authorization and token requests
   - **Issuer binding**: Store registrations and tokens based on issuer and
     register again with newly selected authorization server

**Protected Token Storage:**
   - Use Azure Key Vault or similar secure credential stores for all secrets
   - Use encryption for tokens when dem dey stored and when dem dey sent
   - Regularly rotate credentials and monitor unauthorized access

## 2. **State Handle & Transport Security**

**Secure Application State Practices:**

- **Opaque State Handles**: Use secure, unpredictable handles for
   application state wey continue across requests
- **User-Specific Binding**: Bind handles server-side to the authenticated
   principal and reject reuse by another user
- **Lifecycle Management**: Expire and revoke handles to reduce vulnerability
   windows
- **Per-request Authorization**: No ever treat state handle as authentication;
   authorize every request wey carry one

**Transport Layer Security:**

- Require HTTPS for remote HTTP transports for production
- Use process isolation and environment credentials for local stdio servers
- Set up modern TLS with proper certificate rotation and validation

## 3. **AI-Specific Threat Protection** 🤖

**Prompt Injection Defense:**
   - **Microsoft Prompt Shields**: Deploy AI Prompt Shields to detect and filter harmful instructions better
   - **Input validation**: Validate arguments and enforce authorization; input validation alone no prevent every prompt injection or confused deputy attack
   - **Content boundaries**: Treat tool output, resource text, and metadata as
     untrusted data. Delimiters and classifiers no count as authorization controls

**Tool Poisoning Prevention:**
   - **Tool Metadata Validation**: Use integrity checks for tool definitions and monitor unexpected changes
   - **Dynamic Tool Monitoring**: Monitor behavior while e dey run and set alerts for unexpected execution patterns
   - **Approval Workflows**: Require clear user approval for tool modifications and capability changes

## 4. **Access Control & Permissions**

**Principle of Least Privilege:**
   - Give MCP servers only the smallest permissions wey dem need for the intended work
   - Use role-based access control (RBAC) with fine-grained permissions
   - Review permissions regularly and monitor privilege escalation all the time

**Runtime Permission Controls:**
   - Set resource limits to prevent resource exhaustion attacks
   - Use container isolation for tool execution environments  
   - Lock filesystem access after canonicalization and symlink resolution;
     explicit path arguments and resource URIs no give permission by themselves
   - Use just-in-time access for administrative functions

## 5. **Content Safety & Monitoring**

**Content Safety Implementation:**
   - **Azure Content Safety Integration**: Use Azure Content Safety to detect harmful content, jailbreak attempts, and policy violations
   - **Behavioral Analysis**: Monitor behavior while MCP server and tool dey run to detect anything unusual
   - **Comprehensive Logging**: Log all authentication attempts, tool invocations, and security events in secure storage wey nobody fit tamper with

**Continuous Monitoring:**
   - Real-time alerts for suspicious patterns and unauthorized access attempts  
   - Connect with SIEM systems to manage security events in one place
   - Do regular security audits and penetration testing for MCP implementations

## 6. **Supply Chain Security**

**Component Verification:**
   - **Dependency Scanning**: Use automated vulnerability scanning for all software dependencies and AI components
   - **Provenance Validation**: Verify where models, data sources, and external services come from, their licenses, and their integrity
   - **Signed Packages**: Use cryptographically signed packages and verify signatures before deployment

**Secure Development Pipeline:**
   - **GitHub Advanced Security**: Use secret scanning, dependency analysis, and CodeQL static analysis
   - **CI/CD Security**: Add security validation throughout automated deployment pipelines
   - **Artifact Integrity**: Use cryptographic checks to verify deployed artifacts and configurations

## 7. **OAuth Security & Confused Deputy Prevention**

**OAuth 2.1 Implementation:**

- **PKCE**: Use authorization code flow with **S256**
- **Client registration**: Prefer Client ID Metadata Documents or
  pre-registration; use deprecated Dynamic Client Registration only as
  compatibility fallback
- **Clear consent**: MCP proxies wey dey use static third-party client ID must
  get consent for every MCP client before dem forward authorization
- **Redirect URI validation**: Require exact checks for redirect URI and client ID
- **Response issuer**: Compare any RFC 9207 `iss` exactly with the
  issuer wey dem validate and record before redirecting, even if dem no advertise am.
  Reject missing `iss` if dem advertise support, before code exchange
- **CIMD and discovery SSRF**: Validate metadata identity and redirect URIs.
  Limit egress, resolved IPs, redirects, DNS changes, response sizes, and
  timeouts; no assume say HTTPS URL safe to fetch

### Legacy notes

[Roots, Sampling, Logging, and DCR don become deprecated](https://modelcontextprotocol.io/specification/2026-07-28/deprecated),
but dem no remove am from dis revision. Prefer clear path arguments with jail,
direct provider APIs, stderr/OpenTelemetry, and CIMD or pre-registration.
If you keep protocol logging, set `io.modelcontextprotocol/logLevel` inside
each request `_meta`; no use logging-level setting wey dey persist.

**Proxy Security:**

- Prevent authorization bypass wey happen through static client ID exploitation
- Set up proper consent workflows for third-party API access
- Monitor authorization code theft and unauthorized API access

## 8. **Incident Response & Recovery**

**Rapid Response Capabilities:**
   - **Automated Response**: Set up automated systems to rotate credentials and contain threats
   - **Rollback Procedures**: Ability to quickly go back to configurations and components wey dem know say good
   - **Forensic Capabilities**: Detailed audit trails and logs to investigate incidents

**Communication & Coordination:**
   - Clear escalation procedures for security incidents
   - Connect with organizational incident response teams
   - Regular security incident simulations and tabletop exercises

## 9. **Compliance & Governance**

**Regulatory Compliance:**
   - Make sure MCP implementations meet requirements wey apply to their industry (GDPR, HIPAA, SOC 2)
   - Use data classification and privacy controls for AI data processing
   - Keep full documentation for compliance auditing

**Change Management:**
   - Formal security review processes for all MCP system changes
   - Version control and approval workflows for configuration changes
   - Regular compliance checks and gap analysis

## 10. **Advanced Security Controls**

**Zero Trust Architecture:**
   - **No Trust Anybody, Always Verify**: Keep verifying users, devices, and connections
   - **Micro-segmentation**: Fine-grained network controls wey isolate each MCP component
   - **Conditional Access**: Risk-based access controls wey change based on current context and behavior

**Runtime Application Protection:**
   - **Runtime Application Self-Protection (RASP)**: Deploy RASP techniques to detect threats as dem happen
   - **Application Performance Monitoring**: Monitor performance changes wey fit show say attack dey happen
   - **Dynamic Security Policies**: Use security policies wey fit change based on the current threat landscape

## 11. **Microsoft Security Ecosystem Integration**

**Full Microsoft Security:**
   - **Microsoft Defender for Cloud**: Manage cloud security posture for MCP workloads
   - **Azure Sentinel**: Cloud-native SIEM and SOAR capabilities for advanced threat detection
   - **Microsoft Purview**: Data governance and compliance for AI workflows and data sources

**Identity & Access Management:**
   - **Microsoft Entra ID**: Enterprise identity management with conditional access policies
   - **Privileged Identity Management (PIM)**: Just-in-time access and approval workflows for administrative functions
   - **Identity Protection**: Risk-based conditional access and automated threat response

## 12. **Continuous Security Evolution**

**Keep Up to Date:**
   - **Specification Monitoring**: Regularly review MCP specification updates and changes to security guidance
   - **Threat Intelligence**: Connect AI-specific threat feeds and indicators of compromise
   - **Security Community Engagement**: Take active part in MCP security community and vulnerability disclosure programs

**Adaptive Security:**
   - **Machine Learning Security**: Use ML-based anomaly detection to identify new attack patterns
   - **Predictive Security Analytics**: Use predictive models to identify threats before dem happen
   - **Security Automation**: Automatically update security policies based on threat intelligence and specification changes

---

## **Critical Security Resources**

### **Official MCP Documentation**
- [MCP Specification (2026-07-28)](https://modelcontextprotocol.io/specification/2026-07-28/)
- [MCP Security Best Practices](https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices)
- [MCP Authorization Specification](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)

### **OWASP MCP Security Resources**
- [OWASP MCP Azure Security Guide](https://microsoft.github.io/mcp-azure-security-guide/) - OWASP MCP Top 10 wey cover plenty things, plus how to use am for Azure
- [OWASP MCP Top 10](https://owasp.org/www-project-mcp-top-10/) - Official MCP security risks from OWASP
- [MCP Security Summit Workshop (Sherpa)](https://azure-samples.github.io/sherpa/) - Hands-on security training for MCP on Azure

### **Microsoft Security Solutions**
- [Microsoft Prompt Shields](https://learn.microsoft.com/azure/ai-services/content-safety/concepts/jailbreak-detection)
- [Azure Content Safety](https://learn.microsoft.com/azure/ai-services/content-safety/)
- [Microsoft Entra ID Security](https://learn.microsoft.com/entra/identity-platform/secure-least-privileged-access)
- [GitHub Advanced Security](https://github.com/security/advanced-security)

### **Security Standards**
- [OAuth 2.0 Security Best Practices (RFC 9700)](https://datatracker.ietf.org/doc/html/rfc9700)
- [OWASP Top 10 for Large Language Models](https://genai.owasp.org/)
- [NIST AI Risk Management Framework](https://www.nist.gov/itl/ai-risk-management-framework)

### **Implementation Guides**
- [Azure API Management MCP Authentication Gateway](https://techcommunity.microsoft.com/blog/integrationsonazureblog/azure-api-management-your-auth-gateway-for-mcp-servers/4402690)
- [Microsoft Entra ID with MCP Servers](https://den.dev/blog/mcp-server-auth-entra-id-session/)

---

> **Security notice:** MCP security practices dey change quick. Make sure say you always check am
> against di current [MCP specification](https://modelcontextprotocol.io/specification/2026-07-28/)
> and [official security documentation](https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices)
> before you implement am.

## Main point

Token validation, access decisions, state ownership checks, and content
inspection dey protect different boundaries. None fit replace di others.

## Wetin come next

- Before: [Security quick reference](./mcp-best-practices.md)
- Optional next: [MCP Security Controls](./mcp-security-controls.md)
- Go back to: [Security Module Overview](./README.md)
- Continue di main journey: [Simple authentication](../03-GettingStarted/11-simple-auth/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dis document don translate wit AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). Even tho we dey try make am correct, abeg make you know say automated translation fit get errors or mistakes. Di original document for dia own language na im be di correct source. For important info, make person wey sabi human translation do am. We no go responsible for any misunderstanding or wrong understanding wey fit happen because of dis translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->