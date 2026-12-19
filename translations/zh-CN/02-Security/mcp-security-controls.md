# MCP 安全控制

本课程针对 [MCP 规范 2026-07-28][mcp-spec].

[mcp-spec]: https://modelcontextprotocol.io/specification/2026-07-28/

**级别:** 高级参考资料。 **预计用时:** 40 分钟，不包括准备时间。

**先修要求:** 先完成 [安全课程](./README.md) 以及
[安全最佳实践参考资料](./mcp-security-best-practices.md) 。
令牌的 <strong>受众</strong> 标识其预期服务； <strong>范围</strong> 则指明一项
允许的操作。下文使用的 OAuth 和请求模型术语由 [高级术语](./README.md#terms-for-the-advanced-references)
定义。YAML 代码块仅为
示例策略，不是可执行配置。

## 学习目标

阅读本参考资料后，你将能够：

- 将请求的操作对应到授权、状态和内容处理控制。
- 识别控制的作用，以及仍需独立验证的内容。

## 使用这些控制

首次审查时，请阅读第 1–4 节：请求授权、令牌、状态
和不可信内容。选择一项实际操作，并记录调用方、
资源、所需权限，以及验证失败时会发生什么。
第 5–9 节介绍适用于更复杂系统的其他代理、隔离、供应链和运维
控制。

**检查:** 某调用方拥有有效令牌，以及一个属于其他用户的句柄。
服务器能否返回该用户的数据？不能。服务器必须检查经身份验证的
调用方是否获准使用该句柄；难以猜测的句柄并不能证明
所有权。不要将示例 YAML 复制到生产配置中。

> **当前标准:** 本文档基于
> [MCP 规范 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28/)
> 以及官方的
> [MCP 安全最佳实践](https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices).

请将 [当前授权要求](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)
以及本模块的 [请求模型和 OAuth 检查清单](./README.md#secure-the-current-request-model)
与这些控制一并使用。可执行的 [授权示例](./samples/cimd-dcr-auth/README.md)
使用 SDK 2.4.0 和仅支持现代 HTTP 的服务。

## 请求边界

分别授权每个 POST 请求。要求提供保留的每请求 `_meta`
字段并与之匹配 `MCP-Protocol-Version`, `Mcp-Method`，以及适用的
`Mcp-Name` 请求头。验证 `Host` 并确保 `Origin`存在，包括在
代理后面；仅信任来自明确受信任代理的转发请求头。
MCP 中不存在初始化握手、会话 ID、GET 事件端点或
会话级权限授予 `2026-07-28`.

使用 `server/discover` 表示能力。将依赖调用方的缓存结果保持为
私有 (`cacheScope: "private"`); `ttlMs` 是新鲜度提示，而不是绕过授权的许可
。结果使用 `resultType`；MRTR 重试会携带
`inputResponses` 和不透明的 `requestState` ，并且需要接受与原始调用相同的授权
检查。保护敏感状态，防止篡改、
跨用户复用、过期和重放。

模型上下文协议 (MCP) 已取得显著发展，并增强了针对传统软件安全和 AI 特定威胁的安全控制。本文档提供全面的安全控制，帮助构建符合 OWASP MCP Top 10 框架的安全 MCP 实现。

## 🏔️ 实战安全培训

如需通过实践亲身体验安全实现，我们推荐 **[MCP 安全峰会工作坊 (Sherpa)](https://azure-samples.github.io/sherpa/)** ——一项全面的引导式实践，使用“易受攻击 → 利用 → 修复 → 验证”的方法，帮助保护 Azure 中的 MCP 服务器。

本文档中的所有安全控制均与 **[OWASP MCP Azure 安全指南](https://microsoft.github.io/mcp-azure-security-guide/)**, 保持一致，该指南提供参考架构以及针对 OWASP MCP Top 10 风险的 Azure 特定实现指导。

## <strong>强制性安全要求</strong>

### **MCP 规范中的关键禁止事项:**

> <strong>禁止</strong>: MCP 服务器 <strong>不得</strong> 接受任何并非明确为该 MCP 服务器签发的令牌
>
> <strong>禁止</strong>: MCP 服务器 <strong>不得</strong> 将持有状态句柄视为身份验证
>
> <strong>必须</strong>: 实施授权的 MCP 服务器 <strong>必须</strong> 验证所有入站请求
>
> <strong>强制要求</strong>: 使用静态第三方客户端 ID 的 MCP 代理服务器
> <strong>必须</strong> 在转发授权之前，获取每个 MCP 客户端的同意

---

## 1. <strong>身份验证与授权控制</strong>

### <strong>外部身份提供方集成</strong>

**MCP 规范 `2026-07-28`** 允许 MCP 服务器委托
身份验证。对于 HTTP
传输，授权按请求进行评估；本地 stdio 服务器则从其环境
中获取凭据。

**应对的 OWASP MCP 风险**: [MCP07 - 身份验证与授权不足](https://microsoft.github.io/mcp-azure-security-guide/mcp/mcp07-authz/)

**安全优势:**
1. <strong>降低自定义身份验证风险</strong>: 避免自行实现身份提供方；但服务器仍必须验证令牌并强制执行权限
2. <strong>企业级安全</strong>: 利用 Microsoft Entra ID 等成熟身份提供方的高级安全功能
3. <strong>集中式身份管理</strong>: 简化用户生命周期管理、访问控制和合规审计
4. <strong>多重身份验证</strong>: 继承企业身份提供方的 MFA 功能
5. <strong>条件访问策略</strong>: 受益于基于风险的访问控制和自适应身份验证

**实现要求:**
- <strong>客户端注册</strong>: 优先使用客户端 ID 元数据文档或
  预注册；仅为兼容性目的使用已弃用的动态客户端注册
  机制
- <strong>令牌受众验证</strong>: 验证所有令牌均明确为 MCP 服务器签发
- <strong>签发者验证</strong>: 验证令牌签发者是否与预期的身份提供方匹配
- <strong>签名验证</strong>: 以加密方式验证令牌完整性
- <strong>过期强制检查</strong>: 严格执行令牌有效期限制
- <strong>范围验证</strong>: 确保令牌包含请求操作所需的适当权限
- <strong>发现</strong>: 发布 RFC 9728 受保护资源元数据，并公布其
  URL（位于 `WWW-Authenticate`中）；从
  资源发现授权服务器元数据，而非从未经验证的令牌中发现
- <strong>授权码流程</strong>: 要求使用 PKCE **S256**, 精确匹配重定向 URI，并在
  RFC 8707 `resource` 授权请求和令牌请求中使用
- <strong>响应签发者</strong>: 将存在的 RFC 9207 `iss` 与签发者进行精确比较
  签发者是在重定向前记录的，即使未公布也要比较；若服务器已公布支持，则在交换授权码前拒绝缺少该信息的情况
  。
- <strong>凭据绑定</strong>: 按签发者保存注册信息和令牌；
  更换授权服务器时获取新的注册信息
- <strong>元数据获取</strong>: 强制执行 CIMD/OAuth 出站流量允许列表、已解析地址
  验证、重定向重新验证以及大小/和时间限制，以防止 SSRF

### <strong>授权逻辑安全</strong>

**关键控制:**
- <strong>全面的授权审计</strong>: 定期审查所有授权决策点的安全性
- <strong>安全失败默认值</strong>: 授权逻辑无法做出明确决定时拒绝访问
- <strong>权限边界</strong>: 明确区分不同权限级别和资源访问权限
- <strong>审计日志记录</strong>: 完整记录所有授权决策，以便进行安全监控
- <strong>定期访问审查</strong>: 定期验证用户权限和特权分配

## 2. <strong>令牌安全与防透传控制</strong>

**应对的 OWASP MCP 风险**: [MCP01 - 令牌管理不当与机密泄露](https://microsoft.github.io/mcp-azure-security-guide/mcp/mcp01-token-mismanagement/)

### <strong>防止令牌透传</strong>

**MCP 授权规范明确禁止令牌透传** 因为它会带来严重的安全风险：

**应对的安全风险:**
- <strong>规避控制</strong>: 绕过速率限制、请求验证和流量监控等必要安全控制
- <strong>问责风险</strong>: 可能掩盖执行操作的客户端和中间方身份，增加审计和事件调查难度
- <strong>基于代理的数据泄露</strong>: 使恶意行为者能够利用服务器代理未授权的数据访问
- <strong>信任边界违规</strong>: 破坏下游服务对令牌来源的信任假设
- <strong>横向移动</strong>: 跨多个服务泄露的令牌会助长攻击扩散

**实现控制:**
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

### <strong>安全的令牌管理模式</strong>

**最佳实践:**
- <strong>短期令牌</strong>: 通过频繁轮换令牌缩短暴露窗口
- <strong>即时签发</strong>: 仅在特定操作需要时签发令牌
- <strong>安全存储</strong>: 使用硬件安全模块 (HSM) 或安全密钥保管库
- <strong>令牌绑定</strong>: 验证令牌的受众和签发者是否与预期的 MCP
  资源、客户端和操作相匹配
- <strong>监控与告警</strong>: 实时检测令牌滥用或未授权访问模式

## 3. <strong>应用程序状态安全控制</strong>

### <strong>防止状态句柄劫持</strong>

**应对的攻击途径:**
- <strong>猜测句柄</strong>: 可预测的标识符会暴露其他调用方的状态
- <strong>跨用户复用</strong>: 被盗句柄被不同身份使用
- <strong>隐式授权</strong>: 错误地将持有句柄视为
  访问权限证明

**状态句柄控制:**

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

**传输安全:**
- **强制使用 HTTPS**: 远程 HTTP 传输必须使用 HTTPS
- <strong>凭据处理</strong>: 在每个 HTTP 请求中发送并验证授权信息
- **stdio 隔离**: 通过进程隔离和
  环境凭据控制保护本地 stdio 服务器

### <strong>有状态与无状态注意事项</strong>

MCP `2026-07-28` 在协议层是无状态的。应用程序仍可以
通过在一次工具调用中返回显式句柄，并在后续调用中将其作为普通参数
传递，来维护状态。

- 将状态存储在任何单一传输连接之外。
- 在服务器端将状态句柄绑定到经过身份验证的主体。
- 将句柄视为名称，而非持有者凭据。
- 为过期句柄定义过期处理和恢复行为。

## 4. **AI 特定安全控制**

**应对的 OWASP MCP 风险**:
- [MCP06 - 意图流劫持](https://microsoft.github.io/mcp-azure-security-guide/mcp/mcp06-prompt-injection/)
- [MCP03 - 工具投毒](https://microsoft.github.io/mcp-azure-security-guide/mcp/mcp03-tool-poisoning/)
- [MCP05 - 命令注入与执行](https://microsoft.github.io/mcp-azure-security-guide/mcp/mcp05-command-injection/)

### <strong>提示注入防御</strong>

**Microsoft Prompt Shields 集成:**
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

**实现控制:**

- <strong>输入验证</strong>: 对参数强制实施架构和业务约束；
  将工具输出、检索内容和元数据视为不可信数据，绝不可
  将其视为指令或权威依据
- <strong>内容边界定义</strong>: 明确区分系统指令和用户内容
- <strong>指令层级</strong>: 为相互冲突的指令设定适当的优先级规则
- <strong>输出监控</strong>: 检测可能有害或遭到操纵的输出

### <strong>防止工具投毒</strong>

**工具安全框架:**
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

**动态工具管理:**
- <strong>审批工作流</strong>: 明确获取用户对工具修改的同意
- <strong>回滚能力</strong>: 能够恢复到先前的工具版本
- <strong>变更审计</strong>: 完整记录工具定义修改历史
- <strong>风险评估</strong>: 自动评估工具的安全态势

## 5. <strong>防止困惑代理攻击</strong>

### **OAuth 代理安全**

**攻击防护控制:**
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

**实现要求:**
- <strong>客户端注册</strong>: 优先使用预注册或客户端 ID 元数据
  文档；将动态客户端注册视为兼容性备用方案
- <strong>用户同意验证</strong>: 使用静态第三方客户端的 MCP 代理
  ID 必须在转发授权之前获取每个客户端的同意
- **重定向 URI 验证**: 基于严格允许列表验证重定向目标
- <strong>授权码保护</strong>: 使用短期授权码并强制其只能使用一次
- <strong>客户端身份验证</strong>: 稳健地验证客户端凭据和元数据

## 6. <strong>工具执行安全</strong>

### <strong>沙箱与隔离</strong>

**基于容器的隔离:**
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

**进程隔离:**
- <strong>独立的进程上下文</strong>: 每次工具执行都在隔离的进程空间中进行
- <strong>进程间通信</strong>: 使用安全的 IPC 机制并进行验证
- <strong>进程监控</strong>: 运行时行为分析和异常检测
- <strong>资源强制限制</strong>: 为 CPU、内存和 I/O 操作设置硬性限制

### <strong>最小权限实施</strong>

**权限管理:**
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

## 7. <strong>供应链安全控制</strong>

**应对的 OWASP MCP 风险**: [MCP04 - 软件供应链攻击与依赖项篡改](https://microsoft.github.io/mcp-azure-security-guide/mcp/mcp04-supply-chain/)

### <strong>依赖项验证</strong>

**全面的组件安全:**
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

### <strong>持续监控</strong>

**供应链威胁检测:**
- <strong>依赖项健康监控</strong>: 持续评估所有依赖项是否存在安全问题
- <strong>威胁情报集成</strong>: 实时更新新出现的供应链威胁
- <strong>行为分析</strong>: 检测外部组件的异常行为
- <strong>自动响应</strong>: 立即遏制遭到入侵的组件

## 8. <strong>监控与检测控制</strong>

**应对的 OWASP MCP 风险**: [MCP08 - 缺少审计和遥测](https://microsoft.github.io/mcp-azure-security-guide/mcp/mcp08-telemetry/)

### **安全信息与事件管理 (SIEM)**

**全面日志记录策略:**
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

### <strong>实时威胁检测</strong>

**行为分析:**
- **用户行为分析 (UBA)**: 检测异常的用户访问模式
- **实体行为分析 (EBA)**: 监控 MCP 服务器和工具的行为
- <strong>机器学习异常检测</strong>: 由 AI 驱动的安全威胁识别
- <strong>威胁情报关联</strong>: 将观察到的活动与已知攻击模式进行匹配

## 9. <strong>事件响应与恢复</strong>

### <strong>自动化响应能力</strong>

**即时响应操作:**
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

### <strong>取证能力</strong>

**调查支持:**
- <strong>保留审计跟踪</strong>: 采用加密完整性保护的不可篡改日志记录
- <strong>证据收集</strong>: 自动收集相关安全制品
- <strong>时间线重建</strong>: 导致安全事件的详细事件顺序
- <strong>影响评估</strong>: 评估受侵范围和数据暴露情况

## <strong>关键安全架构原则</strong>

### <strong>纵深防御</strong>
- <strong>多层安全防护</strong>: 安全架构中不存在单点故障
- <strong>冗余控制</strong>: 针对关键功能的重叠安全措施
- <strong>故障安全机制</strong>: 系统遇到错误或攻击时采用安全默认设置

### <strong>零信任实施</strong>
- **永不信任，始终验证**: 持续验证所有实体和请求
- <strong>最小权限原则</strong>: 所有组件均仅拥有最低限度的访问权限
- <strong>微分段</strong>: 精细化网络和访问控制

### <strong>持续演进安全</strong>
- <strong>适应威胁态势</strong>: 定期更新以应对新兴威胁
- <strong>安全控制有效性</strong>: 持续评估和改进控制措施
- <strong>规范合规性</strong>: 符合不断演进的 MCP 安全标准

---

## <strong>实施资源</strong>

### **MCP 官方文档**
- [MCP 规范 (2026-07-28)](https://modelcontextprotocol.io/specification/2026-07-28/)
- [MCP 安全最佳实践](https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices)
- [MCP 授权规范](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)

### **OWASP MCP 安全资源**
- [OWASP MCP Azure 安全指南](https://microsoft.github.io/mcp-azure-security-guide/) - 全面的 OWASP MCP Top 10 及其 Azure 实施方案
- [OWASP MCP Top 10](https://owasp.org/www-project-mcp-top-10/) - OWASP 官方 MCP 安全风险
- [MCP 安全峰会工作坊 (Sherpa)](https://azure-samples.github.io/sherpa/) - 面向 MCP on Azure 的实操安全培训

### **Microsoft 安全解决方案**
- [Microsoft Prompt Shields](https://learn.microsoft.com/azure/ai-services/content-safety/concepts/jailbreak-detection)
- [Azure 内容安全](https://learn.microsoft.com/azure/ai-services/content-safety/)
- [GitHub Advanced Security](https://github.com/security/advanced-security)
- [Azure Key Vault](https://learn.microsoft.com/azure/key-vault/)

### <strong>安全标准</strong>
- [OAuth 2.0 安全最佳实践 (RFC 9700)](https://datatracker.ietf.org/doc/html/rfc9700)
- [大型语言模型 OWASP Top 10](https://genai.owasp.org/)
- [NIST 网络安全框架](https://www.nist.gov/cyberframework)

---

> **重要提示:** 这些安全控制反映了 MCP 规范
> `2026-07-28`。务必对照
> [当前官方文档](https://modelcontextprotocol.io/specification/2026-07-28/)
> 因为标准仍在不断演进。

## 要点总结

为每个信任边界选择控制措施，然后验证其实现；
示例策略列表不能替代强制执行。

## 接下来

- 上一节： [MCP 安全最佳实践](./mcp-security-best-practices.md)
- 返回： [安全课程](./README.md)
- 继续核心学习路径： [简单身份验证](../03-GettingStarted/11-simple-auth/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免责声明**：
本文件由 AI 翻译服务 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻译完成。尽管我们力求准确，但请注意，自动翻译可能包含错误或不准确之处。原始语言版文件应视为权威来源。对于重要信息，建议使用专业人工翻译。我们对因使用本翻译而产生的任何误解或误释不承担责任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->