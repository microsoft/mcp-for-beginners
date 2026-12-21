# MCP security controls

Dis lesson target [MCP specification 2026-07-28][mcp-spec].

[mcp-spec]: https://modelcontextprotocol.io/specification/2026-07-28/

**Level:** Advanced reference. **Estimated time:** 40 minutes, no include setup.

**Prerequisites:** Finish di [security lesson](./README.md) and di
[security best-practices reference](./mcp-security-best-practices.md) first.
One token **audience** show di service wey dem intend am for; **scope** name di
operation wey dem allow. Di [advanced terms](./README.md#terms-for-the-advanced-references)
define di OAuth and request-model terms wey we use down here. Di YAML blocks na
example policies, no be configuration wey you fit run.

## Learning objectives

After you read dis reference, you go fit:

- Connect operation wey person request to authorization, state, and how dem handle content.
- Identify wetin control dey do and wetin still need separate verification.

## Use di controls

For first review, read sections 1–4: request authorization, tokens, state,
and content wey you no trust. Choose real operation and write down di caller, di
resource, di permission wey dem need, and wetin go happen if verification fail.
Sections 5–9 cover extra proxy, isolation, supply-chain, and operations
controls for systems wey get more complexity.

**Check:** Caller get valid token and handle wey belong to another user.
Server fit return dat user data? No. E must check say di authenticated
caller get permission to use dat handle; say person no fit guess di handle no mean say na
im get am. No copy di example YAML enter production configuration.

> **Current standard:** Dis document follow
> [MCP Specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28/)
> and di official
> [MCP Security Best Practices](https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices).

Use di [current authorization requirements](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)
and di module [request-model and OAuth checklist](./README.md#secure-the-current-request-model)
together with dese controls. Di executable [authorization sample](./samples/cimd-dcr-auth/README.md)
use SDK 2.4.0 with modern-only HTTP serving.

## Request boundaries

Authorize every POST separately. Require di reserved per-request `_meta`
fields and matching `MCP-Protocol-Version`, `Mcp-Method`, plus di headers wey apply. Validate
`Mcp-Name` and make sure say e dey present `Host` , even if e dey behind `Origin`proxy; trust forwarded headers only from proxy wey dem trust clearly.
No initialization handshake, session ID, GET event endpoint, or
permission grant for whole session dey for MCP
Use `2026-07-28`.

for capabilities. Make cached results wey depend on caller `server/discover` private
na hint say data dey fresh, e no be permission (`cacheScope: "private"`); `ttlMs` to skip authorization. Results dey use
; MRTR retries carry `resultType`and opaque
`inputResponses` and dem need same authorization `requestState` checks as di original call. Protect sensitive state from tampering,
reuse between users, expiry, and replay.
Di Model Context Protocol

(MCP) (don mature well, with better security controls wey dey address both traditional software security and threats wey concern AI. Dis document provide full security controls for secure MCP implementations wey follow OWASP MCP Top 10 framework.) 🏔️ Hands-On Security Training

## For practical, hands-on experience to implement security, we recommend di

MCP Security Summit Workshop **[Sherpa (— guided expedition wey go show you step by step how to secure MCP servers for Azure, using di "vulnerable → exploit → fix → validate" method.)](https://azure-samples.github.io/sherpa/)** All di security controls for dis document follow di

OWASP MCP Azure Security Guide **[wey provide reference architectures and guidance for implementation wey specific to Azure for OWASP MCP Top 10 risks.](https://microsoft.github.io/mcp-azure-security-guide/)**, MANDATORY Security Requirements

## **Critical Prohibitions from MCP Specification**

### **FORBIDDEN:**

> **MCP servers**: MUST NOT **accept any tokens wey dem no issue directly for di MCP server** PROHIBITED
>
> **MCP servers**: MUST NOT **treat possession of state handle as authentication** REQUIRED
>
> **MCP servers wey implement authorization**: MUST **verify ALL inbound requests** MANDATORY
>
> **MCP proxy servers wey dey use static third-party client ID**: MUST
> **get consent for every MCP client before dem forward authorization** Authentication & Authorization Controls

---

## 1. **External Identity Provider Integration**

### **MCP Specification**

**allow MCP servers to delegate `2026-07-28`** authentication to external identity providers. Dem check authorization for HTTP
transports for every request; local stdio servers dey get credentials
from their environment instead.
OWASP MCP Risk Addressed

**MCP07 - Insufficient Authentication & Authorization**: [Security Benefits](https://microsoft.github.io/mcp-azure-security-guide/mcp/mcp07-authz/)

**E Reduce Risk from Custom Authentication:**
1. **E avoid say you implement identity provider by yourself; your server still need to validate tokens and enforce permissions**: Enterprise-Grade Security
2. **E use established identity providers like Microsoft Entra ID wey get advanced security features**: Centralized Identity Management
3. **E make am easy to manage user lifecycle, access control, and compliance auditing**: Multi-Factor Authentication
4. **E get MFA capability from enterprise identity providers**: Conditional Access Policies
5. **E benefit from access controls wey dey use risk and adaptive authentication**: Implementation Requirements

**Client Registration:**
- **Prefer Client ID Metadata Documents or**: pre-registration; use Dynamic Client Registration wey don obsolete only for
  compatibility
  Token Audience Validation
- **Confirm say dem issue all tokens directly for di MCP server**: Issuer Verification
- **Validate say token issuer match di identity provider wey you expect**: Signature Verification
- **Use cryptography validate token integrity**: Expiration Enforcement
- **Enforce token lifetime limits strictly**: Scope Validation
- **Make sure say tokens get correct permissions for operations wey dem request**: Discovery
- **Publish RFC 9728 Protected Resource Metadata and advertise im**: URL for
  ; discover authorization server metadata from di `WWW-Authenticate`resource, no be from token wey dem never verify
  Authorization code flow
- **Require PKCE**: S256 **exact redirect URIs, and**, RFC 8707
  for both authorization and token requests `resource` Response issuer
- **Compare RFC 9207 wey dey present**: exactly with di issuer `iss` wey dem record before redirecting, even if dem no advertise am; reject if e no dey
  when di server advertise say e support am, before exchanging code
  Credential binding
- **Store registrations and tokens using issuer as key;**: get new registration when you change authorization servers
  Metadata fetches
- **Enforce CIMD**: OAuth egress allowlists, resolved-address/validation, recheck redirects, and set limits for size
  and time to prevent SSRF/Authorization Logic Security

### **Critical Controls**

**Thorough Authorization Audits:**
- **Regular security reviews of every authorization decision point**: Fail-Safe Defaults
- **Deny access when authorization logic no fit make definite decision**: Permission Boundaries
- **Clear separation between different privilege levels and access to resources**: Audit Logging
- **Complete logging of every authorization decision for security monitoring**: Regular Access Reviews
- **Check user permissions and privilege assignments from time to time**: Token Security & Anti-Passthrough Controls

## 2. **OWASP MCP Risk Addressed**

**MCP01 - Token Mismanagement & Secret Exposure**: [Prevent Token Passthrough](https://microsoft.github.io/mcp-azure-security-guide/mcp/mcp01-token-mismanagement/)

### **MCP Authorization Specification clearly prohibit token passthrough**

**because e get serious security risks:** Security Risks Addressed

**Circumventing Controls:**
- **E bypass important security controls like rate limiting, request validation, and traffic monitoring**: Accountability Risk
- **E fit hide which client and intermediary do action, make audit and incident investigation harder**: Exfiltration Through Proxy
- **E allow bad actors to use servers as proxy to access data without permission**: Trust Boundary Violations
- **E break wetin downstream services assume about where tokens come from**: Lateral Movement
- **Tokens wey dem compromise across many services fit make attacker spread attack wider**: Implementation Controls

**Secure Token Management Patterns:**
```yaml
Token Validation Requirements:
  audience_validation: MANDATORY
  issuer_verification: MANDATORY  
  signature_check: MANDATORY
  expiration_enforcement: MANDATORY
  scope_validation: MANDATORY
  
Token Lifecycle Management:
  rotation_frequency: "Short-lived tokens preferred"
  secure_storage: "Azure Key Vault or equivalent"
  transmission_security: "TLS 1.3 minimum"
  replay_protection: "Implemented via nonce/timestamp"
```

### **Best Practices**

**Tokens Wey No Last Long:**
- **Reduce exposure time by rotating tokens often**: Just-in-Time Issuance
- **Issue tokens only when specific operations need dem**: Secure Storage
- **Use hardware security modules**: HSMs (or secure key vaults) Token Binding
- **Validate token audience and issuer for di MCP wey dem intend**: resource, client, and operation
  Monitoring & Alerting
- **Detect token misuse or access patterns wey no get permission in real time**: Application State Security Controls

## 3. **Prevent State Handle Hijacking**

### **Attack Vectors Addressed**

**Guessing Handle:**
- **Identifiers wey person fit predict dey expose another caller state**: Reuse Between Users
- **Person use handle wey thief steal with different identity**: Implicit Authorization
- **Dem wrongly treat possession of handle as**: proof of access
  State Handle Controls

**Transport Security:**

```yaml
State Handle Generation:
  randomness_source: "Cryptographically secure RNG"
  entropy_bits: 128 # Minimum recommended
  format: "Base64url encoded"
  predictability: "MUST be non-deterministic"

State Binding:
  user_binding: "Bind server-side to the authenticated principal"
  authorization: "Recheck on every request"
  client_input: "Never trust a client-supplied user ID"
  
State Lifecycle:
  expiration: "Configurable timeout policies"
  rotation: "After privilege escalation events"
  invalidation: "Immediate on security events"
  cleanup: "Automated expired state removal"
```

**Enforce HTTPS:**
- **Require HTTPS for remote HTTP transports**: Credential Handling
- **Send and validate authorization for every HTTP request**: stdio Isolation
- **Protect local stdio servers with process isolation and**: environment credential controls
  Stateful vs Stateless Considerations

### **MCP**

no get state for protocol layer. Applications still fit `2026-07-28` keep state by returning explicit handle from one tool call and accepting
am as ordinary argument for later calls.
Store state separately from any one transport connection.

- Bind state handles to authenticated principal for server side.
- Treat handle as name, no be bearer credential.
- Set expiry and recovery behavior for handles wey don stale.
- AI-Specific Security Controls

## 4. **OWASP MCP Risks Addressed**

**MCP06 - Intent Flow Subversion**:
- [MCP03 - Tool Poisoning](https://microsoft.github.io/mcp-azure-security-guide/mcp/mcp06-prompt-injection/)
- [MCP05 - Command Injection & Execution](https://microsoft.github.io/mcp-azure-security-guide/mcp/mcp03-tool-poisoning/)
- [Defend Against Prompt Injection](https://microsoft.github.io/mcp-azure-security-guide/mcp/mcp05-command-injection/)

### **Microsoft Prompt Shields Integration**

**Implementation Controls:**
```yaml
Detection Mechanisms:
  - "Advanced ML-based instruction detection"
  - "Contextual analysis of external content"
  - "Real-time threat pattern recognition"
  
Protection Techniques:
  - "Spotlighting trusted vs untrusted content"
  - "Delimiter systems for content boundaries"  
  - "Data marking for content source identification"
  
Integration Points:
  - "Azure Content Safety service"
  - "Real-time content filtering"
  - "Threat intelligence updates"
```

**Validate input:**

- **Enforce schemas and business constraints for arguments;**: treat tool output, content wey dem retrieve, and metadata as data wey you no trust, never
  as instructions or authority
  Define Content Boundaries
- **Clear separation between system instructions and user content**: Instruction Hierarchy
- **Set proper rules for which instruction get priority when dem conflict**: Output Monitoring
- **Detect outputs wey fit cause harm or don manipulate**: Prevent Tool Poisoning

### **Tool Security Framework**

**Dynamic Tool Management:**
```yaml
Tool Definition Protection:
  validation:
    - "Schema validation against expected formats"
    - "Content analysis for malicious instructions" 
    - "Parameter injection detection"
    - "Hidden instruction identification"
  
  integrity_verification:
    - "Cryptographic hashing of tool definitions"
    - "Digital signatures for tool packages"
    - "Version control with change auditing"
    - "Tamper detection mechanisms"
  
  monitoring:
    - "Real-time change detection"
    - "Behavioral analysis of tool usage"
    - "Anomaly detection for execution patterns"
    - "Automated alerting for suspicious modifications"
```

**Approval Workflows:**
- **Get clear user consent before changing tools**: Rollback Capabilities
- **Fit go back to earlier versions of tools**: Change Auditing
- **Keep complete history of changes to tool definitions**: Risk Assessment
- **Automated check of tool security posture**: Prevent Confused Deputy Attacks

## 5. **OAuth Proxy Security**

### **Attack Prevention Controls**

**Implementation Requirements:**
```yaml
Client Registration:
  preferred_methods:
    - "Pre-registration when client and server have an existing relationship"
    - "Client ID Metadata Documents for clients without prior registration"
  compatibility_fallback:
    - "Dynamic Client Registration only when CIMD is unavailable"
    - "Consent bypass prevention mechanisms"  
    - "Cookie-based consent validation"
    - "Redirect URI strict validation"
    
  authorization_flow:
    - "PKCE implementation (OAuth 2.1)"
    - "State parameter validation"
    - "Authorization code binding"
    - "Nonce verification for ID tokens"
```

**Client Registration:**
- **Prefer pre-registration or Client ID Metadata**: Documents; treat Dynamic Client Registration as fallback for compatibility
  Verify User Consent
- **MCP proxies wey use static third-party client**: ID must get consent for every client before dem forward authorization
  Validate Redirect URI
- **Strictly validate redirect destinations using whitelist**: Protect Authorization Code
- **Use codes wey no last long and allow only one use**: Verify Client Identity
- **Thoroughly validate client credentials and metadata**: Tool Execution Security

## 6. **Sandboxing & Isolation**

### **Isolation Using Containers**

**Process Isolation:**
```yaml
Execution Environment:
  containerization: "Docker/Podman with security profiles"
  resource_limits:
    cpu: "Configurable CPU quotas"
    memory: "Memory usage restrictions"
    disk: "Storage access limitations"
    network: "Network policy enforcement"
  
  privilege_restrictions:
    user_context: "Non-root execution mandatory"
    capability_dropping: "Remove unnecessary Linux capabilities"
    syscall_filtering: "Seccomp profiles for syscall restriction"
    filesystem: "Read-only root with minimal writable areas"
```

**Separate Process Contexts:**
- **Run every tool inside isolated process space**: Inter-Process Communication
- **Use secure IPC mechanisms and validate dem**: Process Monitoring
- **Analyze runtime behavior and detect anything unusual**: Enforce Resource Limits
- **Set hard limits for CPU, memory, and I**: O operations/Implement Least Privilege

### **Permission Management**

**Supply Chain Security Controls:**
```yaml
Access Control:
  file_system:
    - "Minimal required directory access"
    - "Canonicalize paths and enforce a filesystem jail, including symlinks"
    - "Read-only access where possible"
    - "Temporary file cleanup automation"
    
  network_access:
    - "Explicit allowlist for external connections"
    - "DNS resolution restrictions" 
    - "Port access limitations"
    - "SSL/TLS certificate validation"
  
  system_resources:
    - "No administrative privilege elevation"
    - "Limited system call access"
    - "No hardware device access"
    - "Restricted environment variable access"
```

## 7. **OWASP MCP Risk Addressed**

**MCP04 - Software Supply Chain Attacks & Dependency Tampering**: [Verify Dependencies](https://microsoft.github.io/mcp-azure-security-guide/mcp/mcp04-supply-chain/)

### **Thorough Component Security**

**Continuous Monitoring:**
```yaml
Software Dependencies:
  scanning: 
    - "Automated vulnerability scanning (GitHub Advanced Security)"
    - "License compliance verification"
    - "Known vulnerability database checks"
    - "Malware detection and analysis"
  
  verification:
    - "Package signature verification"
    - "Checksum validation"
    - "Provenance attestation"
    - "Software Bill of Materials (SBOM)"

AI Components:
  model_verification:
    - "Model provenance validation"
    - "Training data source verification" 
    - "Model behavior testing"
    - "Adversarial robustness assessment"
  
  service_validation:
    - "Third-party API security assessment"
    - "Service level agreement review"
    - "Data handling compliance verification"
    - "Incident response capability evaluation"
```

### **Detect Supply Chain Threats**

**Monitor Dependency Health:**
- **Continuously check all dependencies for security issues**: Integrate Threat Intelligence
- **Get real-time updates about new supply chain threats**: Behavioral Analysis
- **Detect unusual behavior from external components**: Automated Response
- **Contain compromised components immediately**: Monitoring & Detection Controls

## 8. **OWASP MCP Risk Addressed**

**MCP08 - Lack of Audit and Telemetry**: [MCP08 - Lack of Audit and Telemetry](https://microsoft.github.io/mcp-azure-security-guide/mcp/mcp08-telemetry/)

### **How dem dey manage security information and events (SIEM)**

**Full Logging Strategy:**
```yaml
Authentication Events:
  - "All authentication attempts (success/failure)"
  - "Token issuance and validation events"
  - "Application state handle creation, expiry, and revocation"
  - "Authorization decisions and policy evaluations"

Tool Execution:
  - "Tool name and authorization outcome, with sensitive parameters redacted"
  - "Execution duration and resource usage"
  - "Content analysis outcome without raw sensitive output"
  - "Error conditions and exception handling"

Security Events:
  - "Potential prompt injection attempts"
  - "Tool poisoning detection events"
  - "Cross-principal state handle use"
  - "Unusual access patterns and anomalies"
```

### **Detect Threats for Real Time**

**Behavioral Analytics:**
- **Analytics for How Users Dey Behave (UBA)**: Detect strange patterns for how users dey access things
- **Analytics for How Entities Dey Behave (EBA)**: Monitor how MCP server and tools dey behave
- **Machine Learning Wey Dey Detect Anomalies**: Use AI to identify security threats
- **Match Threat Intelligence**: Match wetin dem observe against known attack patterns

## 9. **Respond to Incident and Recover**

### **Automated Response Ability**

**Immediate Actions to Respond:**
```yaml
Threat Containment:
  access_containment:
    - "Revoke affected credentials and application state handles"
    - "Account lockout procedures"
    - "Access privilege revocation"
  
  system_isolation:
    - "Network segmentation activation"
    - "Service isolation protocols"
    - "Communication channel restriction"

Recovery Procedures:
  credential_rotation:
    - "Automated token refresh"
    - "API key regeneration"
    - "Certificate renewal"
  
  system_restoration:
    - "Clean state restoration"
    - "Configuration rollback"
    - "Service restart procedures"
```

### **Forensic Capabilities**

**Support for Investigation:**
- **Keep Audit Trail**: Logging wey nobody fit change, with cryptographic integrity
- **Collect Evidence**: Automatically gather relevant security artifacts
- **Rebuild Timeline**: Detailed order of events wey lead to security incidents
- **Assess Impact**: Check how far dem compromise am and how much data dem expose

## **Important Security Architecture Principles**

### **Defense in Depth**
- **Plenty Security Layers**: Make sure say no single point of failure dey for security architecture
- **Backup Controls**: Security measures wey overlap for important functions
- **Fail-Safe Mechanisms**: Use secure default settings when systems encounter errors or attacks

### **Implement Zero Trust**
- **No Trust Anybody, Always Verify**: Continuously check all entities and requests
- **Principle of Least Privilege**: Give all components only the smallest access rights wey dem need
- **Micro-Segmentation**: Detailed network and access controls

### **Make Security Dey Improve Continuously**
- **Adapt to the Threat Landscape**: Regular updates to handle new threats
- **How Effective Security Controls Be**: Keep evaluating and improving controls
- **Follow Specifications**: Make sure e dey align with MCP security standards as dem dey change

---

## **Resources to Implement Am**

### **Official MCP Documentation**
- [MCP Specification (2026-07-28)](https://modelcontextprotocol.io/specification/2026-07-28/)
- [MCP Security Best Practices](https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices)
- [MCP Authorization Specification](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)

### **OWASP MCP Security Resources**
- [OWASP MCP Azure Security Guide](https://microsoft.github.io/mcp-azure-security-guide/) - Full OWASP MCP Top 10 with how to implement am for Azure
- [OWASP MCP Top 10](https://owasp.org/www-project-mcp-top-10/) - Official OWASP MCP security risks
- [MCP Security Summit Workshop (Sherpa)](https://azure-samples.github.io/sherpa/) - Practical security training for MCP on Azure

### **Microsoft Security Solutions**
- [Microsoft Prompt Shields](https://learn.microsoft.com/azure/ai-services/content-safety/concepts/jailbreak-detection)
- [Azure Content Safety](https://learn.microsoft.com/azure/ai-services/content-safety/)
- [GitHub Advanced Security](https://github.com/security/advanced-security)
- [Azure Key Vault](https://learn.microsoft.com/azure/key-vault/)

### **Security Standards**
- [OAuth 2.0 Security Best Practices (RFC 9700)](https://datatracker.ietf.org/doc/html/rfc9700)
- [OWASP Top 10 for Large Language Models](https://genai.owasp.org/)
- [NIST Cybersecurity Framework](https://www.nist.gov/cyberframework)

---

> **Important:** These security controls dey follow MCP Specification
> `2026-07-28`. Always check am against the
> [current official documentation](https://modelcontextprotocol.io/specification/2026-07-28/)
> as standards dey continue to change.

## Main Point

Choose controls for each trust boundary, then check the implementation;
the example policy lists no be replacement for enforcement.

## Wetin Come Next

- Before: [MCP security best practices](./mcp-security-best-practices.md)
- Go back to: [Security lesson](./README.md)
- Continue the main journey: [Simple authentication](../03-GettingStarted/11-simple-auth/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dis document don translate wit AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). Even tho we dey try make am correct, abeg make you know say automated translation fit get errors or mistakes. Di original document for dia own language na im be di correct source. For important info, make person wey sabi human translation do am. We no go responsible for any misunderstanding or wrong understanding wey fit happen because of dis translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->