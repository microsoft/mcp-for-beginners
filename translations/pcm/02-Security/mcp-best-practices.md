# MCP security quick reference

Dis lesson dey target [MCP specification 2026-07-28][mcp-spec].

[mcp-spec]: https://modelcontextprotocol.io/specification/2026-07-28/

**Level:** Intermediate reference. **Estimated time:** 30 minutes, no include
setup.

**Prerequisites:** Complete di [security lesson](./README.md) first. A
token im **audience** de show di service wey dem intend am for; im **scope**
de name operation wey dem allow. See di [advanced terms](./README.md#terms-for-the-advanced-references)
for OAuth and request terminology.

## Wetin you go learn

After you read dis reference, you go fit:

- Identify authentication, authorization, and input-handling checks for one tool.
- Explain why state handle or content filter no dey give permission.

## How to use dis reference

For first review, focus on di controls wey dem must use, input validation,
authentication, and application state. Di remaining sections na optional
ideas for more complex deployments, no be list of products wey you must install.
For example, if one tool dey read file, check say di caller fit read dat file
and say di path wey dem resolve still dey inside di directory wey dem allow.

**Check:** File handle wey person no fit guess, e don already authorize di read?
No. Check di caller and wetin dem fit access for dat particular file for every request.
Use di [controls reference](./mcp-security-controls.md) for deeper review.

Dis complete guide dey outline important security best practices for
to implement Model Context Protocol (MCP) systems wey dey based on
**MCP Specification 2026-07-28** and current industry standards. Dis
practices dey handle both normal security concerns and threats wey concern AI
wey dey special to MCP deployments.

Use di [MCP `2026-07-28` specification](https://modelcontextprotocol.io/specification/2026-07-28/),
[authorization requirements](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization),
and [official security guidance](https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices)
as di source of protocol requirements.

## Current request model

Send di reserved protocol version, client identity, and capabilities for
`_meta` for every request. HTTP still require `MCP-Protocol-Version`,
`Mcp-Method`, and `Mcp-Name` for operations wey get name. Use `server/discover`;
no handshake or protocol session dey. Check Host and Origin before
you dispatch. Use `resultType` and private cache hints for data wey depend on caller.

Use MRTR for extra input, authorize again for every retry, and bind protected
`requestState` to di principal, operation, and expiry. Treat tool output and
resource text as data wey you no trust. Use explicit arguments and handles wey dey bound to principal,
no be connection, for application state. See di
[complete request-model checklist](./README.md#secure-the-current-request-model)
and [authorization sample](./samples/cimd-dcr-auth/README.md).

## Critical Security Requirements

### Controls Wey Dem Must Use (Requirements Wey Dem MUST Follow)

1. **Token Validation**: MCP servers **MUST NOT** accept any tokens wey dem no issue specifically for di MCP server itself
2. **Authorization Verification**: MCP servers wey dey implement authorization **MUST** verify ALL inbound requests
3. **User Consent**: MCP proxy servers wey dey use static third-party client IDs **MUST** get clear consent for every MCP client before dem forward authorization flow
4. **State Handle Security**: MCP servers **MUST NOT** treat say person get one
	application state handle as authentication and **MUST** authorize every
	request wey dey use am

## Main Security Practices

### 1. Input Validation & Sanitization
- **Input Validation**: Check tool arguments against schemas and business rules. Treat content wey you retrieve as untrusted; validation by itself no fit stop every prompt injection.
- **Parameter Schema Enforcement**: Use strict JSON schema validation for all tool parameters and API inputs
- **Content Filtering**: Use detection tools like Microsoft Prompt Shields and Azure Content Safety when e make sense; passing check no guarantee say content safe
- **Output Sanitization**: Check and sanitize all model outputs before you show dem to users or downstream systems

### 2. Authentication & Authorization Excellence  
- **External Identity Providers**: Make established identity providers handle authentication (Microsoft Entra ID, OAuth 2.1 providers) instead make your own authentication
- **Client Registration**: Prefer Client ID Metadata Documents or pre-registration; use deprecated Dynamic Client Registration only for compatibility
- **OAuth discovery**: Publish RFC 9728 resource metadata and one
  `resource_metadata` challenge. Put RFC 8707 `resource` inside both
  authorization and token requests
- **PKCE and response validation**: Use S256. Check any RFC 9207 wey dey present `iss`
  by exact comparison before token exchange even if dem no advertise am;
  reject any `iss` wey dey miss if dem advertise support
- **Issuer-keyed credentials**: Bind registrations and tokens to di issuer;
  register again if you change authorization servers
- **Metadata fetching**: Use CIMD identity/redirect validation and SSRF
  controls for resolved addresses, redirects, DNS changes, sizes, and timeouts
- **Fine-grained Permissions**: Use detailed permissions for each tool, following di principle of least privilege
- **Token Lifecycle Management**: Use access tokens wey no last long, rotate dem securely, and check audience properly
- **Multi-factor authentication**: Require MFA for human admin access; use credentials wey fit service workloads wey no need interaction

### 3. Secure Communication Protocols
- **Transport Layer Security**: Use HTTPS and validate certificates properly
	for remote HTTP MCP communication; use process isolation and environment
	credentials for local stdio servers
- **End-to-End Encryption**: Add extra encryption layers for highly sensitive data wey dey move or dey stored
- **Certificate Management**: Manage certificate lifecycle properly and automate renewal
- **Protocol Version Enforcement**: Use MCP `2026-07-28`, include di required
	version metadata for every request, and reject versions wey no dey supported

### 4. Advanced Rate Limiting & Resource Protection
- **Multi-layer Rate Limiting**: Set rate limits by user, credential,
  operation, tool, and resource to stop abuse
- **Adaptive Rate Limiting**: Use rate limiting wey machine learning dey power and wey dey adapt to usage patterns and threat indicators
- **Resource Quota Management**: Set proper limits for computing resources, memory use, and execution time
- **DDoS Protection**: Deploy complete DDoS protection and traffic analysis systems

### 5. Comprehensive Logging & Monitoring
- **Structured Audit Logging**: Keep detailed, searchable logs for all MCP operations, tool executions, and security events
- **Real-time Security Monitoring**: Deploy SIEM systems wey get AI-powered anomaly detection for MCP workloads
- **Privacy-compliant Logging**: Log security events while you dey respect data privacy requirements and regulations
- **Incident Response Integration**: Connect logging systems to automated incident response workflows

### 6. Enhanced Secure Storage Practices
- **Hardware Security Modules**: Use key storage wey HSM dey back (Azure Key Vault, AWS CloudHSM) for important cryptographic operations
- **Encryption Key Management**: Manage encryption keys properly with key rotation, separation, and access controls
- **Secrets Management**: Store all API keys, tokens, and credentials inside special secret management systems
- **Data Classification**: Classify data according to how sensitive e be, then apply protection measures wey fit am

### 7. Advanced Token Management
- **Token Passthrough Prevention**: Clearly prohibit token passthrough patterns wey dey bypass security controls
- **Audience Validation**: Always check say token audience claims match di identity of di MCP server wey dem intend am for
- **Claims-based Authorization**: Use fine-grained authorization based on token claims and user attributes
- **Token Binding**: Check say tokens target di MCP resource wey dem intend am for and
	bind application state handles server-side to di authenticated principal

### 8. Secure Application State

- **Cryptographic State Handles**: Generate opaque handles wey no fit dey predicted
	for state wey dey continue across requests
- **User-specific Binding**: Bind every handle server-side to di authenticated
	principal; no trust user ID wey client provide
- **Lifecycle Controls**: Make handles expire and revoke dem, and define how callers
	go recover from state wey don stale
- **Per-request Authorization**: Check authorization again whenever dem
	present one handle; handle na name, no be credential

### 9. AI-Specific Security Controls
- **Prompt Injection Defense**: Use Microsoft Prompt Shields with spotlighting, delimiters, and datamarking techniques
- **Tool Poisoning Prevention**: Validate tool metadata, watch for dynamic changes, and verify tool integrity
- **Model Output Validation**: Scan model outputs for possible data leakage, harmful content, or security policy violations
- **Context Window Protection**: Use controls to stop context window poisoning and manipulation attacks

### 10. Tool Execution Security
- **Execution Sandboxing**: Run tool executions inside containerized, isolated environments with resource limits
- **Filesystem jail**: Make paths canonical and resolve symlinks before you enforce
  di allowed directory; path parameter or resource URI no be authorization
- **Privilege Separation**: Run tools with only di privileges wey dem need and separate service accounts
- **Network Isolation**: Use network segmentation for tool execution environments
- **Execution Monitoring**: Monitor tool execution for strange behavior, resource use, and security violations

### 11. Continuous Security Validation
- **Automated Security Testing**: Put security testing inside CI/CD pipelines with tools like GitHub Advanced Security
- **Vulnerability Management**: Regularly scan all dependencies, including AI models and external services
- **Penetration Testing**: Do regular security assessments wey dey target MCP implementations specifically
- **Security Code Reviews**: Make security reviews compulsory for all code changes wey concern MCP

### 12. Supply Chain Security for AI
- **Component Verification**: Verify where all AI components come from, their integrity, and their security (models, embeddings, APIs)
- **Dependency Management**: Keep current inventories of all software and AI dependencies, and track vulnerabilities
- **Trusted Repositories**: Use verified, trusted sources for all AI models, libraries, and tools
- **Supply Chain Monitoring**: Continuously monitor AI service providers and model repositories for compromise

## Advanced Security Patterns

### Notes for older systems

[Roots, Sampling, Logging, and DCR don expire, dem no remove dem](https://modelcontextprotocol.io/specification/2026-07-28/deprecated).
Prefer explicit arguments, direct LLM provider APIs, stderr/OpenTelemetry,
and CIMD or pre-registration. Protocol logging wey remain dey use per-request
`_meta["io.modelcontextprotocol/logLevel"]`, no be `logging/setLevel`.

### Zero Trust Architecture for MCP
- **No Trust Anybody, Always Verify**: Continuously verify all MCP participants
- **Micro-segmentation**: Isolate MCP components with detailed network and identity controls
- **Conditional Access**: Use risk-based access controls wey dey adapt to context and behavior
- **Continuous Risk Assessment**: Dynamically assess security posture based on current threat indicators

### Privacy-Preserving AI Implementation
- **Data Minimization**: Expose only di minimum data wey each MCP operation need
- **Differential Privacy**: Use techniques wey protect privacy when you dey process sensitive data
- **Homomorphic Encryption**: Use advanced encryption techniques to do secure computation on encrypted data
- **Federated Learning**: Use distributed learning methods wey dey protect data location and privacy

### Incident Response for AI Systems
- **AI-Specific Incident Procedures**: Develop incident response procedures wey fit AI and MCP-specific threats
- **Automated Response**: Automate containment and remediation for common AI security incidents  
- **Forensic Capabilities**: Maintain forensic readiness for AI system compromises and data breaches
- **Recovery Procedures**: Set procedures to recover from AI model poisoning, prompt injection attacks, and service compromises

## Implementation Resources & Standards

### 🏔️ Practical Security Training
- **[MCP Security Summit Workshop (Sherpa)](https://azure-samples.github.io/sherpa/)** - Complete practical workshop for securing MCP servers in Azure
- **[OWASP MCP Azure Security Guide](https://microsoft.github.io/mcp-azure-security-guide/)** - Reference architecture and OWASP MCP Top 10 implementation guidance

### Official MCP Documentation
- [MCP Specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28/) - Current MCP protocol specification
- [MCP Security Best Practices](https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices) - Official security guidance
- [MCP Authorization Specification](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization) - HTTP authorization patterns
- [MCP Transports](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/) - Transport requirements

### Microsoft Security Solutions
- [Microsoft Prompt Shields](https://learn.microsoft.com/azure/ai-services/content-safety/concepts/jailbreak-detection) - Advanced prompt injection protection
- [Azure Content Safety](https://learn.microsoft.com/azure/ai-services/content-safety/) - Complete AI content filtering
- [Microsoft Entra ID](https://learn.microsoft.com/entra/identity-platform/v2-oauth2-auth-code-flow) - Enterprise identity and access management
- [Azure Key Vault](https://learn.microsoft.com/azure/key-vault/general/basic-concepts) - Secure secrets and credential management
- [GitHub Advanced Security](https://github.com/security/advanced-security) - Supply chain and code security scanning

### Security Standards & Frameworks
- [OAuth 2.1 Security Best Practices](https://datatracker.ietf.org/doc/html/draft-ietf-oauth-security-topics) - Current OAuth security guidance
- [OWASP Top 10](https://owasp.org/www-project-top-ten/) - Web application security risks
- [OWASP Top 10 for LLMs](https://genai.owasp.org/download/43299/?tmstv=1731900559) - Security risks wey concern AI
- [NIST Framework fọr AI Risk Management](https://www.nist.gov/itl/ai-risk-management-framework) - Comprehensive management of AI risks
- [ISO 27001:2022](https://www.iso.org/standard/27001) - Systems fọr managing information security

### Implementation Guides and Tutorials
- [Azure API Management as MCP authentication gateway](https://techcommunity.microsoft.com/blog/integrationsonazureblog/azure-api-management-your-auth-gateway-for-mcp-servers/4402690) - Authentication patterns fọr enterprise
- [Microsoft Entra ID wit MCP Servers](https://den.dev/blog/mcp-server-auth-entra-id-session/) - Connection wit identity providers
- [How to set up secure token storage](https://youtu.be/uRdX37EcCwg?si=6fSChs1G4glwXRy2) - Best practices fọr managing tokens
- [Confidential AI](https://learn.microsoft.com/azure/confidential-computing/confidential-ai) - Protect data and models as dem dey used, wit confidential computing

### Advanced Security Resources
- [Microsoft Security Development Lifecycle](https://www.microsoft.com/sdl) - Secure ways to develop software
- [AI Red Team Guidance](https://learn.microsoft.com/security/ai-red-team/) - Security testing wey focus on AI
- [Threat Modeling fọr AI Systems](https://learn.microsoft.com/en-us/security/engineering/threat-modeling-aiml) - Method wey dem dey use to model AI threats
- [Privacy Engineering fọr AI](https://www.microsoft.com/en-us/research/group/privacy-preserving-machine-learning-innovation/) - AI techniques wey protect privacy

### Compliance and Governance
- [GDPR Compliance fọr AI](https://learn.microsoft.com/compliance/regulatory/gdpr-data-protection-impact-assessments) - Privacy compliance inside AI systems
- [AI Governance Framework](https://learn.microsoft.com/azure/foundry/responsible-use-of-ai-overview) - How to implement responsible AI
- [SOC 2 fọr AI Services](https://learn.microsoft.com/compliance/regulatory/offering-soc) - Security controls fọr AI service providers
- [HIPAA Compliance fọr AI](https://learn.microsoft.com/compliance/regulatory/offering-hipaa-hitech) - Wetin healthcare AI need to do to comply

### DevSecOps and Automation
- [DevSecOps Pipeline fọr AI](https://learn.microsoft.com/azure/devops/migrate/security-validation-cicd-pipeline) - Secure pipelines fọr AI development
- [Automated Security Testing](https://learn.microsoft.com/azure/architecture/solution-ideas/articles/devsecops-infrastructure-as-code) - Continuous security checks
- [Infrastructure as Code Security](https://learn.microsoft.com/azure/architecture/solution-ideas/articles/devsecops-infrastructure-as-code) - Secure infrastructure deployment
- [Container Security fọr AI](https://learn.microsoft.com/azure/container-instances/container-instances-image-security) - Security of containers wey run AI workloads

### Monitoring and Incident Response  
- [Azure Monitor fọr AI Workloads](https://learn.microsoft.com/azure/azure-monitor/overview) - Complete monitoring solutions
- [AI Security Incident Response](https://learn.microsoft.com/security/compass/incident-response-playbooks) - Procedures fọr AI-specific incidents
- [SIEM fọr AI Systems](https://learn.microsoft.com/azure/sentinel/overview) - Security information and event management
- [Microsoft Sentinel threat intelligence](https://learn.microsoft.com/azure/sentinel/threat-intelligence-integration) - Add threat intelligence feeds to security monitoring

## 🔄 Continuous Improvement

### Keep up wit standards as dem dey change
- **MCP Specification Updates**: Watch official changes to MCP specification and security advisories
- **Threat Intelligence**: Subscribe to AI security threat feeds and vulnerability databases  
- **Community Engagement**: Join MCP security community discussions and working groups
- **Regular Assessment**: Check security posture every quarter and update your practices as needed

### Contribute to MCP Security
- **Security Research**: Contribute to MCP security research and vulnerability disclosure programs
- **Sharing Best Practices**: Share security implementations and wetin you learn wit the community
- **Standard Development**: Join MCP specification development and security standard creation
- **Tool Development**: Develop and share security tools and libraries fọr the MCP ecosystem

---

*Dis document show MCP security best practices as of September 9, 2026,
wey dey based on MCP Specification `2026-07-28`. Make dem review security practices regularly
as the protocol and threat landscape dey change.*

## Main Point

Authorize each operation on its own, treat external content as something wey no safe to trust,
and protect state without depending on who get a handle.

## Wetin Come Next

- Previous: [Security lesson](./README.md)
- Optional next: [MCP Security Best Practices](./mcp-security-best-practices.md)
- Go back to: [Security Module Overview](./README.md)
- Continue the main journey: [Simple authentication](../03-GettingStarted/11-simple-auth/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dis document don translate wit AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). Even tho we dey try make am correct, abeg make you know say automated translation fit get errors or mistakes. Di original document for dia own language na im be di correct source. For important info, make person wey sabi human translation do am. We no go responsible for any misunderstanding or wrong understanding wey fit happen because of dis translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->