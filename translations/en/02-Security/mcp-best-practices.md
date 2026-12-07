# MCP security quick reference

This lesson targets [MCP specification 2026-07-28][mcp-spec].

[mcp-spec]: https://modelcontextprotocol.io/specification/2026-07-28/

**Level:** Intermediate reference. **Estimated time:** 30 minutes, excluding
setup.

**Prerequisites:** Complete the [security lesson](./README.md) first. A
token's **audience** identifies the service it is intended for; its **scope**
names an allowed operation. See the [advanced terms](./README.md#terms-for-the-advanced-references)
for OAuth and request terminology.

## Learning objectives

After reading this reference, you will be able to:

- Identify authentication, authorization, and input-handling checks for a tool.
- Explain why a state handle or content filter doesn't grant permission.

## How to use this reference

For a first review, focus on the mandatory controls, input validation,
authentication, and application state. The remaining sections are optional
ideas for more complex deployments, not a list of products you must install.
For example, if a tool reads a file, check that the caller may read that file
and that the resolved path remains inside its allowed directory.

**Check:** Is an unpredictable file handle enough to authorize the read?
No. Verify the caller and their access to that specific file on each request.
Use the [controls reference](./mcp-security-controls.md) for a deeper review.

This comprehensive guide outlines essential security best practices for
implementing Model Context Protocol (MCP) systems based on
**MCP Specification 2026-07-28** and current industry standards. These
practices address both traditional security concerns and AI-specific threats
unique to MCP deployments.

Use the [MCP `2026-07-28` specification](https://modelcontextprotocol.io/specification/2026-07-28/),
[authorization requirements](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization),
and [official security guidance](https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices)
as the source of protocol requirements.

## Current request model

Send the reserved protocol version, client identity, and capabilities in
`_meta` on every request. HTTP also requires `MCP-Protocol-Version`,
`Mcp-Method`, and `Mcp-Name` for named operations. Use `server/discover`;
there is no handshake or protocol session. Validate Host and Origin before
dispatch. Use `resultType` and private cache hints for caller-dependent data.

Use MRTR for additional input, reauthorize each retry, and bind protected
`requestState` to its principal, operation, and expiry. Treat tool output and
resource text as untrusted data. Use explicit arguments and principal-bound
handles, not a connection, for application state. See the
[complete request-model checklist](./README.md#secure-the-current-request-model)
and [authorization sample](./samples/cimd-dcr-auth/README.md).

## Critical Security Requirements

### Mandatory Security Controls (MUST Requirements)

1. **Token Validation**: MCP servers **MUST NOT** accept any tokens that were not explicitly issued for the MCP server itself
2. **Authorization Verification**: MCP servers implementing authorization **MUST** verify ALL inbound requests
3. **User Consent**: MCP proxy servers using static third-party client IDs **MUST** obtain explicit consent for each MCP client before forwarding an authorization flow
4. **State Handle Security**: MCP servers **MUST NOT** treat possession of an
	application state handle as authentication and **MUST** authorize every
	request that uses one

## Core Security Practices

### 1. Input Validation & Sanitization
- **Input Validation**: Validate tool arguments against schemas and business rules. Treat retrieved content as untrusted; validation alone can't prevent every prompt injection.
- **Parameter Schema Enforcement**: Implement strict JSON schema validation for all tool parameters and API inputs
- **Content Filtering**: Use detection tools such as Microsoft Prompt Shields and Azure Content Safety where appropriate; a passing result doesn't guarantee content is safe
- **Output Sanitization**: Validate and sanitize all model outputs before presenting to users or downstream systems

### 2. Authentication & Authorization Excellence  
- **External Identity Providers**: Delegate authentication to established identity providers (Microsoft Entra ID, OAuth 2.1 providers) rather than implementing custom authentication
- **Client Registration**: Prefer Client ID Metadata Documents or pre-registration; use deprecated Dynamic Client Registration only for compatibility
- **OAuth discovery**: Publish RFC 9728 resource metadata and a
  `resource_metadata` challenge. Include RFC 8707 `resource` in both
  authorization and token requests
- **PKCE and response validation**: Use S256. Validate a present RFC 9207 `iss`
  by exact comparison before token exchange even without advertisement;
  reject a missing `iss` when support was advertised
- **Issuer-keyed credentials**: Bind registrations and tokens to the issuer;
  re-register when changing authorization servers
- **Metadata fetching**: Apply CIMD identity/redirect validation and SSRF
  controls for resolved addresses, redirects, DNS changes, sizes, and timeouts
- **Fine-grained Permissions**: Implement granular, tool-specific permissions following the principle of least privilege
- **Token Lifecycle Management**: Use short-lived access tokens with secure rotation and proper audience validation
- **Multi-factor authentication**: Require MFA for human administrative access; use appropriate noninteractive credentials for service workloads

### 3. Secure Communication Protocols
- **Transport Layer Security**: Use HTTPS with proper certificate validation
	for remote HTTP MCP communications; use process isolation and environment
	credentials for local stdio servers
- **End-to-End Encryption**: Implement additional encryption layers for highly sensitive data in transit and at rest
- **Certificate Management**: Maintain proper certificate lifecycle management with automated renewal processes
- **Protocol Version Enforcement**: Use MCP `2026-07-28`, include the required
	version metadata on every request, and reject unsupported versions

### 4. Advanced Rate Limiting & Resource Protection
- **Multi-layer Rate Limiting**: Implement rate limiting by user, credential,
  operation, tool, and resource to prevent abuse
- **Adaptive Rate Limiting**: Use machine learning-based rate limiting that adapts to usage patterns and threat indicators
- **Resource Quota Management**: Set appropriate limits for computational resources, memory usage, and execution time
- **DDoS Protection**: Deploy comprehensive DDoS protection and traffic analysis systems

### 5. Comprehensive Logging & Monitoring
- **Structured Audit Logging**: Implement detailed, searchable logs for all MCP operations, tool executions, and security events
- **Real-time Security Monitoring**: Deploy SIEM systems with AI-powered anomaly detection for MCP workloads
- **Privacy-compliant Logging**: Log security events while respecting data privacy requirements and regulations
- **Incident Response Integration**: Connect logging systems to automated incident response workflows

### 6. Enhanced Secure Storage Practices
- **Hardware Security Modules**: Use HSM-backed key storage (Azure Key Vault, AWS CloudHSM) for critical cryptographic operations
- **Encryption Key Management**: Implement proper key rotation, segregation, and access controls for encryption keys
- **Secrets Management**: Store all API keys, tokens, and credentials in dedicated secret management systems
- **Data Classification**: Classify data based on sensitivity levels and apply appropriate protection measures

### 7. Advanced Token Management
- **Token Passthrough Prevention**: Explicitly prohibit token passthrough patterns that bypass security controls
- **Audience Validation**: Always verify token audience claims match the intended MCP server identity
- **Claims-based Authorization**: Implement fine-grained authorization based on token claims and user attributes
- **Token Binding**: Validate that tokens target the intended MCP resource and
	bind application state handles server-side to the authenticated principal

### 8. Secure Application State

- **Cryptographic State Handles**: Generate opaque, non-deterministic handles
	for state that spans requests
- **User-specific Binding**: Bind each handle server-side to the authenticated
	principal; do not trust a user ID supplied by the client
- **Lifecycle Controls**: Expire and revoke handles, and define how callers
	recover from stale state
- **Per-request Authorization**: Recheck authorization whenever a handle is
	presented; a handle is a name, not a credential

### 9. AI-Specific Security Controls
- **Prompt Injection Defense**: Deploy Microsoft Prompt Shields with spotlighting, delimiters, and datamarking techniques
- **Tool Poisoning Prevention**: Validate tool metadata, monitor for dynamic changes, and verify tool integrity
- **Model Output Validation**: Scan model outputs for potential data leakage, harmful content, or security policy violations
- **Context Window Protection**: Implement controls to prevent context window poisoning and manipulation attacks

### 10. Tool Execution Security
- **Execution Sandboxing**: Run tool executions in containerized, isolated environments with resource limits
- **Filesystem jail**: Canonicalize paths and resolve symlinks before enforcing
  the allowed directory; a path parameter or resource URI isn't authorization
- **Privilege Separation**: Execute tools with minimal required privileges and separate service accounts
- **Network Isolation**: Implement network segmentation for tool execution environments
- **Execution Monitoring**: Monitor tool execution for anomalous behavior, resource usage, and security violations

### 11. Continuous Security Validation
- **Automated Security Testing**: Integrate security testing into CI/CD pipelines with tools like GitHub Advanced Security
- **Vulnerability Management**: Regularly scan all dependencies, including AI models and external services
- **Penetration Testing**: Conduct regular security assessments specifically targeting MCP implementations
- **Security Code Reviews**: Implement mandatory security reviews for all MCP-related code changes

### 12. Supply Chain Security for AI
- **Component Verification**: Verify provenance, integrity, and security of all AI components (models, embeddings, APIs)
- **Dependency Management**: Maintain current inventories of all software and AI dependencies with vulnerability tracking
- **Trusted Repositories**: Use verified, trusted sources for all AI models, libraries, and tools
- **Supply Chain Monitoring**: Continuously monitor for compromises in AI service providers and model repositories

## Advanced Security Patterns

### Legacy notes

[Roots, Sampling, Logging, and DCR are deprecated, not removed](https://modelcontextprotocol.io/specification/2026-07-28/deprecated).
Prefer explicit arguments, direct LLM provider APIs, stderr/OpenTelemetry,
and CIMD or pre-registration. Retained protocol logging uses per-request
`_meta["io.modelcontextprotocol/logLevel"]`, not `logging/setLevel`.

### Zero Trust Architecture for MCP
- **Never Trust, Always Verify**: Implement continuous verification for all MCP participants
- **Micro-segmentation**: Isolate MCP components with granular network and identity controls
- **Conditional Access**: Implement risk-based access controls that adapt to context and behavior
- **Continuous Risk Assessment**: Dynamically evaluate security posture based on current threat indicators

### Privacy-Preserving AI Implementation
- **Data Minimization**: Only expose minimum necessary data for each MCP operation
- **Differential Privacy**: Implement privacy-preserving techniques for sensitive data processing
- **Homomorphic Encryption**: Use advanced encryption techniques for secure computation on encrypted data
- **Federated Learning**: Implement distributed learning approaches that preserve data locality and privacy

### Incident Response for AI Systems
- **AI-Specific Incident Procedures**: Develop incident response procedures tailored to AI and MCP-specific threats
- **Automated Response**: Implement automated containment and remediation for common AI security incidents  
- **Forensic Capabilities**: Maintain forensic readiness for AI system compromises and data breaches
- **Recovery Procedures**: Establish procedures for recovering from AI model poisoning, prompt injection attacks, and service compromises

## Implementation Resources & Standards

### 🏔️ Hands-On Security Training
- **[MCP Security Summit Workshop (Sherpa)](https://azure-samples.github.io/sherpa/)** - Comprehensive hands-on workshop for securing MCP servers in Azure
- **[OWASP MCP Azure Security Guide](https://microsoft.github.io/mcp-azure-security-guide/)** - Reference architecture and OWASP MCP Top 10 implementation guidance

### Official MCP Documentation
- [MCP Specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28/) - Current MCP protocol specification
- [MCP Security Best Practices](https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices) - Official security guidance
- [MCP Authorization Specification](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization) - HTTP authorization patterns
- [MCP Transports](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/) - Transport requirements

### Microsoft Security Solutions
- [Microsoft Prompt Shields](https://learn.microsoft.com/azure/ai-services/content-safety/concepts/jailbreak-detection) - Advanced prompt injection protection
- [Azure Content Safety](https://learn.microsoft.com/azure/ai-services/content-safety/) - Comprehensive AI content filtering
- [Microsoft Entra ID](https://learn.microsoft.com/entra/identity-platform/v2-oauth2-auth-code-flow) - Enterprise identity and access management
- [Azure Key Vault](https://learn.microsoft.com/azure/key-vault/general/basic-concepts) - Secure secrets and credential management
- [GitHub Advanced Security](https://github.com/security/advanced-security) - Supply chain and code security scanning

### Security Standards & Frameworks
- [OAuth 2.1 Security Best Practices](https://datatracker.ietf.org/doc/html/draft-ietf-oauth-security-topics) - Current OAuth security guidance
- [OWASP Top 10](https://owasp.org/www-project-top-ten/) - Web application security risks
- [OWASP Top 10 for LLMs](https://genai.owasp.org/download/43299/?tmstv=1731900559) - AI-specific security risks
- [NIST AI Risk Management Framework](https://www.nist.gov/itl/ai-risk-management-framework) - Comprehensive AI risk management
- [ISO 27001:2022](https://www.iso.org/standard/27001) - Information security management systems

### Implementation Guides & Tutorials
- [Azure API Management as MCP Auth Gateway](https://techcommunity.microsoft.com/blog/integrationsonazureblog/azure-api-management-your-auth-gateway-for-mcp-servers/4402690) - Enterprise authentication patterns
- [Microsoft Entra ID with MCP Servers](https://den.dev/blog/mcp-server-auth-entra-id-session/) - Identity provider integration
- [Secure Token Storage Implementation](https://youtu.be/uRdX37EcCwg?si=6fSChs1G4glwXRy2) - Token management best practices
- [Confidential AI](https://learn.microsoft.com/azure/confidential-computing/confidential-ai) - Protect data and models during use with confidential computing

### Advanced Security Resources
- [Microsoft Security Development Lifecycle](https://www.microsoft.com/sdl) - Secure development practices
- [AI Red Team Guidance](https://learn.microsoft.com/security/ai-red-team/) - AI-specific security testing
- [Threat Modeling for AI Systems](https://learn.microsoft.com/en-us/security/engineering/threat-modeling-aiml) - AI threat modeling methodology
- [Privacy Engineering for AI](https://www.microsoft.com/en-us/research/group/privacy-preserving-machine-learning-innovation/) - Privacy-preserving AI techniques

### Compliance & Governance
- [GDPR Compliance for AI](https://learn.microsoft.com/compliance/regulatory/gdpr-data-protection-impact-assessments) - Privacy compliance in AI systems
- [AI Governance Framework](https://learn.microsoft.com/azure/foundry/responsible-use-of-ai-overview) - Responsible AI implementation
- [SOC 2 for AI Services](https://learn.microsoft.com/compliance/regulatory/offering-soc) - Security controls for AI service providers
- [HIPAA Compliance for AI](https://learn.microsoft.com/compliance/regulatory/offering-hipaa-hitech) - Healthcare AI compliance requirements

### DevSecOps & Automation
- [DevSecOps Pipeline for AI](https://learn.microsoft.com/azure/devops/migrate/security-validation-cicd-pipeline) - Secure AI development pipelines
- [Automated Security Testing](https://learn.microsoft.com/azure/architecture/solution-ideas/articles/devsecops-infrastructure-as-code) - Continuous security validation
- [Infrastructure as Code Security](https://learn.microsoft.com/azure/architecture/solution-ideas/articles/devsecops-infrastructure-as-code) - Secure infrastructure deployment
- [Container Security for AI](https://learn.microsoft.com/azure/container-instances/container-instances-image-security) - AI workload containerization security

### Monitoring & Incident Response  
- [Azure Monitor for AI Workloads](https://learn.microsoft.com/azure/azure-monitor/overview) - Comprehensive monitoring solutions
- [AI Security Incident Response](https://learn.microsoft.com/security/compass/incident-response-playbooks) - AI-specific incident procedures
- [SIEM for AI Systems](https://learn.microsoft.com/azure/sentinel/overview) - Security information and event management
- [Microsoft Sentinel threat intelligence](https://learn.microsoft.com/azure/sentinel/threat-intelligence-integration) - Integrate threat intelligence feeds into security monitoring

## 🔄 Continuous Improvement

### Stay Current with Evolving Standards
- **MCP Specification Updates**: Monitor official MCP specification changes and security advisories
- **Threat Intelligence**: Subscribe to AI security threat feeds and vulnerability databases  
- **Community Engagement**: Participate in MCP security community discussions and working groups
- **Regular Assessment**: Conduct quarterly security posture assessments and update practices accordingly

### Contributing to MCP Security
- **Security Research**: Contribute to MCP security research and vulnerability disclosure programs
- **Best Practice Sharing**: Share security implementations and lessons learned with the community
- **Standard Development**: Participate in MCP specification development and security standard creation
- **Tool Development**: Develop and share security tools and libraries for the MCP ecosystem

---

*This document reflects MCP security best practices as of September 9, 2026,
based on MCP Specification `2026-07-28`. Security practices should be regularly
reviewed as the protocol and threat landscape evolve.*

## Takeaway

Authorize each operation independently, treat external content as untrusted,
and protect state without relying on possession of a handle.

## What's Next

- Previous: [Security lesson](./README.md)
- Optional next: [MCP Security Best Practices](./mcp-security-best-practices.md)
- Return to: [Security Module Overview](./README.md)
- Continue the core journey: [Simple authentication](../03-GettingStarted/11-simple-auth/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
This document has been translated using AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). While we strive for accuracy, please be aware that automated translations may contain errors or inaccuracies. The original document in its native language should be considered the authoritative source. For critical information, professional human translation is recommended. We are not liable for any misunderstandings or misinterpretations arising from the use of this translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->