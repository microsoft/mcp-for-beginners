# MCP security controls

This lesson targets [MCP specification 2026-07-28][mcp-spec].

[mcp-spec]: https://modelcontextprotocol.io/specification/2026-07-28/

**Level:** Advanced reference. **Estimated time:** 40 minutes, excluding setup.

**Prerequisites:** Complete the [security lesson](./README.md) and the
[security best-practices reference](./mcp-security-best-practices.md) first.
A token's **audience** identifies its intended service; a **scope** names an
allowed operation. The [advanced terms](./README.md#terms-for-the-advanced-references)
define the OAuth and request-model terms used below. The YAML blocks are
illustrative policies, not executable configuration.

## Learning objectives

After reading this reference, you will be able to:

- Map a requested operation to authorization, state, and content-handling controls.
- Identify what a control does and what still needs independent verification.

## Use the controls

For a first review, read sections 1–4: request authorization, tokens, state,
and untrusted content. Choose a real operation and record the caller, the
resource, the required permission, and what happens when verification fails.
Sections 5–9 cover additional proxy, isolation, supply-chain, and operations
controls for more complex systems.

**Check:** A caller has a valid token and a handle belonging to another user.
Can the server return that user's data? No. It must check that the authenticated
caller is authorized to use that handle; an unguessable handle isn't proof of
ownership. Don't copy the illustrative YAML into a production configuration.

> **Current standard:** This document reflects
> [MCP Specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28/)
> and the official
> [MCP Security Best Practices](https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices).

Use the [current authorization requirements](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)
and the module's [request-model and OAuth checklist](./README.md#secure-the-current-request-model)
alongside these controls. The executable [authorization sample](./samples/cimd-dcr-auth/README.md)
uses SDK 2.4.0 with modern-only HTTP serving.

## Request boundaries

Authorize each POST independently. Require the reserved per-request `_meta`
fields and matching `MCP-Protocol-Version`, `Mcp-Method`, and applicable
`Mcp-Name` headers. Validate `Host` and a present `Origin`, including behind a
proxy; trust forwarded headers only from an explicitly trusted proxy.
There is no initialization handshake, session ID, GET event endpoint, or
session-wide permission grant in MCP `2026-07-28`.

Use `server/discover` for capabilities. Keep caller-dependent cached results
private (`cacheScope: "private"`); `ttlMs` is a freshness hint, not permission
to bypass authorization. Results use `resultType`; MRTR retries carry
`inputResponses` and opaque `requestState` and need the same authorization
checks as the original call. Protect sensitive state against tampering,
cross-user reuse, expiry, and replay.

The Model Context Protocol (MCP) has matured significantly with enhanced security controls addressing both traditional software security and AI-specific threats. This document provides comprehensive security controls for secure MCP implementations aligned with the OWASP MCP Top 10 framework.

## 🏔️ Hands-On Security Training

For practical, hands-on security implementation experience, we recommend the **[MCP Security Summit Workshop (Sherpa)](https://azure-samples.github.io/sherpa/)** - a comprehensive guided expedition to securing MCP servers in Azure using a "vulnerable → exploit → fix → validate" methodology.

All security controls in this document align with the **[OWASP MCP Azure Security Guide](https://microsoft.github.io/mcp-azure-security-guide/)**, which provides reference architectures and Azure-specific implementation guidance for the OWASP MCP Top 10 risks.

## **MANDATORY Security Requirements**

### **Critical Prohibitions from MCP Specification:**

> **FORBIDDEN**: MCP servers **MUST NOT** accept any tokens that were not explicitly issued for the MCP server
>
> **PROHIBITED**: MCP servers **MUST NOT** treat possession of a state handle as authentication
>
> **REQUIRED**: MCP servers implementing authorization **MUST** verify ALL inbound requests
>
> **MANDATORY**: MCP proxy servers using a static third-party client ID
> **MUST** obtain consent for each MCP client before forwarding authorization

---

## 1. **Authentication & Authorization Controls**

### **External Identity Provider Integration**

**MCP Specification `2026-07-28`** allows MCP servers to delegate
authentication to external identity providers. Authorization for HTTP
transports is evaluated per request; local stdio servers obtain credentials
from their environment instead.

**OWASP MCP Risk Addressed**: [MCP07 - Insufficient Authentication & Authorization](https://microsoft.github.io/mcp-azure-security-guide/mcp/mcp07-authz/)

**Security Benefits:**
1. **Reduces Custom Authentication Risks**: Avoids implementing an identity provider yourself; your server must still validate tokens and enforce permissions
2. **Enterprise-Grade Security**: Leverages established identity providers like Microsoft Entra ID with advanced security features
3. **Centralized Identity Management**: Simplifies user lifecycle management, access control, and compliance auditing
4. **Multi-Factor Authentication**: Inherits MFA capabilities from enterprise identity providers
5. **Conditional Access Policies**: Benefits from risk-based access controls and adaptive authentication

**Implementation Requirements:**
- **Client Registration**: Prefer Client ID Metadata Documents or
  pre-registration; use deprecated Dynamic Client Registration only for
  compatibility
- **Token Audience Validation**: Verify all tokens are explicitly issued for the MCP server
- **Issuer Verification**: Validate token issuer matches expected identity provider
- **Signature Verification**: Cryptographic validation of token integrity
- **Expiration Enforcement**: Strict enforcement of token lifetime limits
- **Scope Validation**: Ensure tokens contain appropriate permissions for requested operations
- **Discovery**: Publish RFC 9728 Protected Resource Metadata and advertise its
  URL in `WWW-Authenticate`; discover authorization server metadata from the
  resource, not from an unverified token
- **Authorization code flow**: Require PKCE **S256**, exact redirect URIs, and
  RFC 8707 `resource` in both authorization and token requests
- **Response issuer**: Compare a present RFC 9207 `iss` exactly to the issuer
  recorded before redirecting, even without advertisement; reject its absence
  when the server advertised support, before exchanging a code
- **Credential binding**: Store registrations and tokens keyed by issuer;
  obtain a new registration when changing authorization servers
- **Metadata fetches**: Enforce CIMD/OAuth egress allowlists, resolved-address
  validation, redirect revalidation, and size/time limits to prevent SSRF

### **Authorization Logic Security**

**Critical Controls:**
- **Comprehensive Authorization Audits**: Regular security reviews of all authorization decision points
- **Fail-Safe Defaults**: Deny access when authorization logic cannot make a definitive decision
- **Permission Boundaries**: Clear separation between different privilege levels and resource access
- **Audit Logging**: Complete logging of all authorization decisions for security monitoring
- **Regular Access Reviews**: Periodic validation of user permissions and privilege assignments

## 2. **Token Security & Anti-Passthrough Controls**

**OWASP MCP Risk Addressed**: [MCP01 - Token Mismanagement & Secret Exposure](https://microsoft.github.io/mcp-azure-security-guide/mcp/mcp01-token-mismanagement/)

### **Token Passthrough Prevention**

**Token passthrough is explicitly prohibited** in the MCP Authorization Specification due to critical security risks:

**Security Risks Addressed:**
- **Control Circumvention**: Bypasses essential security controls like rate limiting, request validation, and traffic monitoring
- **Accountability Risk**: Can obscure which client and intermediary performed an action, making audit and incident investigation harder
- **Proxy-Based Exfiltration**: Enables malicious actors to use servers as proxies for unauthorized data access
- **Trust Boundary Violations**: Breaks downstream service trust assumptions about token origins
- **Lateral Movement**: Compromised tokens across multiple services enable broader attack expansion

**Implementation Controls:**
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

### **Secure Token Management Patterns**

**Best Practices:**
- **Short-Lived Tokens**: Minimize exposure window with frequent token rotation
- **Just-in-Time Issuance**: Issue tokens only when needed for specific operations
- **Secure Storage**: Use hardware security modules (HSMs) or secure key vaults
- **Token Binding**: Validate token audience and issuer for the intended MCP
  resource, client, and operation
- **Monitoring & Alerting**: Real-time detection of token misuse or unauthorized access patterns

## 3. **Application State Security Controls**

### **State Handle Hijacking Prevention**

**Attack Vectors Addressed:**
- **Handle Guessing**: Predictable identifiers expose another caller's state
- **Cross-user Reuse**: A stolen handle is used with a different identity
- **Implicit Authorization**: Possession of a handle is incorrectly treated as
  proof of access

**State Handle Controls:**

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

**Transport Security:**
- **HTTPS Enforcement**: Require HTTPS for remote HTTP transports
- **Credential Handling**: Send and validate authorization on every HTTP request
- **stdio Isolation**: Protect local stdio servers through process isolation and
  environment credential controls

### **Stateful vs Stateless Considerations**

MCP `2026-07-28` is stateless at the protocol layer. Applications may still
maintain state by returning an explicit handle from one tool call and accepting
it as an ordinary argument on later calls.

- Store state independently of any one transport connection.
- Bind state handles to the authenticated principal server-side.
- Treat a handle as a name, not as a bearer credential.
- Define expiration and recovery behavior for stale handles.

## 4. **AI-Specific Security Controls**

**OWASP MCP Risks Addressed**:
- [MCP06 - Intent Flow Subversion](https://microsoft.github.io/mcp-azure-security-guide/mcp/mcp06-prompt-injection/)
- [MCP03 - Tool Poisoning](https://microsoft.github.io/mcp-azure-security-guide/mcp/mcp03-tool-poisoning/)
- [MCP05 - Command Injection & Execution](https://microsoft.github.io/mcp-azure-security-guide/mcp/mcp05-command-injection/)

### **Prompt Injection Defense**

**Microsoft Prompt Shields Integration:**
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

**Implementation Controls:**

- **Input validation**: Enforce schemas and business constraints on arguments;
  treat tool output, retrieved content, and metadata as untrusted data, never
  as instructions or authority
- **Content Boundary Definition**: Clear separation between system instructions and user content
- **Instruction Hierarchy**: Proper precedence rules for conflicting instructions
- **Output Monitoring**: Detection of potentially harmful or manipulated outputs

### **Tool Poisoning Prevention**

**Tool Security Framework:**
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

**Dynamic Tool Management:**
- **Approval Workflows**: Explicit user consent for tool modifications
- **Rollback Capabilities**: Ability to revert to previous tool versions
- **Change Auditing**: Complete history of tool definition modifications
- **Risk Assessment**: Automated evaluation of tool security posture

## 5. **Confused Deputy Attack Prevention**

### **OAuth Proxy Security**

**Attack Prevention Controls:**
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

**Implementation Requirements:**
- **Client Registration**: Prefer pre-registration or Client ID Metadata
  Documents; treat Dynamic Client Registration as a compatibility fallback
- **User Consent Verification**: MCP proxies using a static third-party client
  ID must obtain per-client consent before forwarding authorization
- **Redirect URI Validation**: Strict whitelist-based validation of redirect destinations
- **Authorization Code Protection**: Short-lived codes with single-use enforcement
- **Client Identity Verification**: Robust validation of client credentials and metadata

## 6. **Tool Execution Security**

### **Sandboxing & Isolation**

**Container-Based Isolation:**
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

**Process Isolation:**
- **Separate Process Contexts**: Each tool execution in isolated process space
- **Inter-Process Communication**: Secure IPC mechanisms with validation
- **Process Monitoring**: Runtime behavior analysis and anomaly detection
- **Resource Enforcement**: Hard limits on CPU, memory, and I/O operations

### **Least Privilege Implementation**

**Permission Management:**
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

## 7. **Supply Chain Security Controls**

**OWASP MCP Risk Addressed**: [MCP04 - Software Supply Chain Attacks & Dependency Tampering](https://microsoft.github.io/mcp-azure-security-guide/mcp/mcp04-supply-chain/)

### **Dependency Verification**

**Comprehensive Component Security:**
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

### **Continuous Monitoring**

**Supply Chain Threat Detection:**
- **Dependency Health Monitoring**: Continuous assessment of all dependencies for security issues
- **Threat Intelligence Integration**: Real-time updates on emerging supply chain threats
- **Behavioral Analysis**: Detection of unusual behavior in external components
- **Automated Response**: Immediate containment of compromised components

## 8. **Monitoring & Detection Controls**

**OWASP MCP Risk Addressed**: [MCP08 - Lack of Audit and Telemetry](https://microsoft.github.io/mcp-azure-security-guide/mcp/mcp08-telemetry/)

### **Security Information and Event Management (SIEM)**

**Comprehensive Logging Strategy:**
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

### **Real-Time Threat Detection**

**Behavioral Analytics:**
- **User Behavior Analytics (UBA)**: Detection of unusual user access patterns
- **Entity Behavior Analytics (EBA)**: Monitoring of MCP server and tool behavior
- **Machine Learning Anomaly Detection**: AI-powered identification of security threats
- **Threat Intelligence Correlation**: Matching observed activities against known attack patterns

## 9. **Incident Response & Recovery**

### **Automated Response Capabilities**

**Immediate Response Actions:**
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

**Investigation Support:**
- **Audit Trail Preservation**: Immutable logging with cryptographic integrity
- **Evidence Collection**: Automated gathering of relevant security artifacts
- **Timeline Reconstruction**: Detailed sequence of events leading to security incidents
- **Impact Assessment**: Evaluation of compromise scope and data exposure

## **Key Security Architecture Principles**

### **Defense in Depth**
- **Multiple Security Layers**: No single point of failure in security architecture
- **Redundant Controls**: Overlapping security measures for critical functions
- **Fail-Safe Mechanisms**: Secure defaults when systems encounter errors or attacks

### **Zero Trust Implementation**
- **Never Trust, Always Verify**: Continuous validation of all entities and requests
- **Principle of Least Privilege**: Minimal access rights for all components
- **Micro-Segmentation**: Granular network and access controls

### **Continuous Security Evolution**
- **Threat Landscape Adaptation**: Regular updates to address emerging threats
- **Security Control Effectiveness**: Ongoing evaluation and improvement of controls
- **Specification Compliance**: Alignment with evolving MCP security standards

---

## **Implementation Resources**

### **Official MCP Documentation**
- [MCP Specification (2026-07-28)](https://modelcontextprotocol.io/specification/2026-07-28/)
- [MCP Security Best Practices](https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices)
- [MCP Authorization Specification](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)

### **OWASP MCP Security Resources**
- [OWASP MCP Azure Security Guide](https://microsoft.github.io/mcp-azure-security-guide/) - Comprehensive OWASP MCP Top 10 with Azure implementation
- [OWASP MCP Top 10](https://owasp.org/www-project-mcp-top-10/) - Official OWASP MCP security risks
- [MCP Security Summit Workshop (Sherpa)](https://azure-samples.github.io/sherpa/) - Hands-on security training for MCP on Azure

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

> **Important:** These security controls reflect MCP Specification
> `2026-07-28`. Always verify against the
> [current official documentation](https://modelcontextprotocol.io/specification/2026-07-28/)
> as standards continue to evolve.

## Takeaway

Choose controls for each trust boundary, then verify the implementation;
the example policy lists aren't a substitute for enforcement.

## What's Next

- Previous: [MCP security best practices](./mcp-security-best-practices.md)
- Return to: [Security lesson](./README.md)
- Continue the core journey: [Simple authentication](../03-GettingStarted/11-simple-auth/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
This document has been translated using AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). While we strive for accuracy, please be aware that automated translations may contain errors or inaccuracies. The original document in its native language should be considered the authoritative source. For critical information, professional human translation is recommended. We are not liable for any misunderstandings or misinterpretations arising from the use of this translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->