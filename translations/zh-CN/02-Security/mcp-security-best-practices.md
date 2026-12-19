# MCP 安全最佳实践

本课程面向 [MCP 规范 2026-07-28][mcp-spec].

[mcp-spec]: https://modelcontextprotocol.io/specification/2026-07-28/

**级别:** 中高级参考资料。 **预计用时:** 30 分钟，
不包括环境设置。

**先决条件:** 请先完成 [安全课程](./README.md) 。
**JWT** 是一种承载声明的令牌格式；其受众标识预期的
服务，其作用域则标识允许执行的操作。
[高级术语](./README.md#terms-for-the-advanced-references) 说明 MRTR、
PKCE 和客户端注册。

## 学习目标

阅读本参考资料后，你将能够：

- 区分令牌验证、状态所有权和工具内容检查。
- 选择适用于服务器审查的安全检查清单章节。

## 选择审查路径

从令牌安全、状态句柄、AI 特有威胁和权限
(章节 1–4)开始。章节 5–12 涵盖可选的运维和企业级
实践。对于每项控制，确定负责执行该控制的组件，以及你会检查的
证据；仅有检查清单并不能保障服务器安全。

**检查:** 如果调用方提供了对另一台服务器有效的令牌，这台服务器应当
接受它吗？不应接受。令牌必须是为这台服务器签发的，并满足其
授权要求，包括任何必需的作用域。

> **重要:** 本文档依据
> [MCP 规范 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28/)
> 以及官方
> [MCP 安全最佳实践](https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices).

请遵循 [授权规范](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)
和 [当前请求模型检查清单](./README.md#secure-the-current-request-model).
使用 [可运行的授权示例](./samples/cimd-dcr-auth/README.md) 来
练习逐请求 JWT 验证和特定操作的作用域。

## 当前协议边界

MCP `2026-07-28` 是无状态的：没有 `initialize`、协议会话标头或
独立的 GET 流。使用 `server/discover` 发现功能，并在每个请求中发送
保留的 `_meta` 字段。对于 HTTP，在
中镜像版本、 `MCP-Protocol-Version`, `Mcp-Method`方法和命名操作，并且
`Mcp-Name`。验证 `Host` 以及存在的 `Origin`.

结果包含 `resultType`；将依赖调用方的缓存提示保密，并
对缓存读取重新授权。附加输入使用 MRTR，而不是独立的
服务器发起请求。将受完整性保护的 `requestState` 绑定到
调用方、原始操作和过期时间；重试时重新授权，并在需要时强制
单次使用。

## 🏔️ 实战安全培训

若要获得实践实施经验，我们建议参加 **[MCP 安全峰会研讨会 (Sherpa)](https://azure-samples.github.io/sherpa/)** ——一场全面的引导式实践，带你探索如何保护 Azure 上的 MCP 服务器。研讨会采用“易受攻击 → 利用 → 修复 → 验证”的方法，涵盖 OWASP MCP Top 10 的所有风险。

本文档中的所有实践均符合 **[OWASP MCP Azure 安全指南](https://microsoft.github.io/mcp-azure-security-guide/)** 为 Azure 特定的实施提供指导。

## MCP 实现的基本安全实践

模型上下文协议带来了独特的安全挑战，其范围
超出了传统软件安全的范畴。这些实践针对基础
要求和 MCP 特有威胁，包括提示注入、工具
投毒、状态句柄劫持、困惑代理问题以及令牌
透传漏洞。

### <strong>强制性安全要求</strong> 

**MCP 规范中的关键要求:**

> <strong>不得</strong>: MCP 服务器 <strong>不得</strong> 接受任何并非明确为该 MCP 服务器签发的令牌
> 
> <strong>必须</strong>: 实施授权的 MCP 服务器 <strong>必须</strong> 验证所有入站请求
>  
> <strong>不得</strong>: MCP 服务器 <strong>不得</strong> 将持有状态句柄视为身份验证
>
> <strong>必须</strong>: 使用静态第三方客户端 ID 的 MCP 代理服务器 <strong>必须</strong>
> 在转发授权之前征得每个 MCP 客户端的同意

---

## 1. <strong>令牌安全与身份验证</strong>

**身份验证与授权控制:**
   - <strong>严格审查授权</strong>: 全面审计 MCP 服务器授权逻辑，确保只有预期的用户和客户端能够访问资源
   - <strong>集成外部身份提供方</strong>: 使用 Microsoft Entra ID 等成熟的身份提供方，而不是自行实现身份验证
   - <strong>令牌受众验证</strong>: 始终验证令牌是否明确为你的 MCP 服务器签发——绝不接受上游令牌
   - <strong>妥善管理令牌生命周期</strong>: 实施安全的令牌轮换和过期策略，并防止令牌重放攻击
   - <strong>资源发现</strong>: 发布 RFC 9728 元数据和 `resource_metadata`
     质询；在授权和令牌请求中包含 RFC 8707 `resource` 信息
   - <strong>签发方绑定</strong>: 按签发方存储注册信息和令牌，并
     针对新选定的授权服务器重新注册

**受保护的令牌存储:**
   - 对所有机密信息使用 Azure Key Vault 或类似的安全凭据存储
   - 对静态和传输中的令牌进行加密
   - 定期轮换凭据并监控未经授权的访问

## 2. <strong>状态句柄与传输安全</strong>

**安全的应用程序状态实践:**

- <strong>不透明状态句柄</strong>: 为跨请求的应用程序状态使用安全、
   非确定性的句柄
- <strong>绑定到特定用户</strong>: 在服务器端将句柄绑定到已验证的
   主体，并拒绝跨用户重用
- <strong>生命周期管理</strong>: 使句柄过期并予以撤销，以缩短漏洞利用
   窗口
- <strong>逐请求授权</strong>: 绝不将状态句柄视为身份验证；
   对每个提供状态句柄的请求进行授权

**传输层安全:**

- 在生产环境中，远程 HTTP 传输必须使用 HTTPS
- 本地 stdio 服务器应使用进程隔离和环境凭据
- 配置现代 TLS，并妥善轮换和验证证书

## 3. **AI 特有威胁防护** 🤖

**提示注入防御:**
   - **Microsoft Prompt Shields**: 部署 AI Prompt Shields，以高级检测和过滤恶意指令
   - <strong>输入验证</strong>: 验证参数并强制执行授权；仅靠输入验证无法防止所有提示注入或困惑代理攻击
   - <strong>内容边界</strong>: 将工具输出、资源文本和元数据视为
     不可信数据。分隔符和分类器不是授权控制

**防止工具投毒:**
   - <strong>工具元数据验证</strong>: 对工具定义实施完整性检查，并监控意外变更
   - <strong>动态工具监控</strong>: 监控运行时行为，并针对意外的执行模式设置警报
   - <strong>审批工作流</strong>: 工具修改和功能变更必须获得用户明确批准

## 4. <strong>访问控制与权限</strong>

**最小权限原则:**
   - 仅向 MCP 服务器授予实现预期功能所需的最低权限
   - 实施基于角色的访问控制 (RBAC) 并配置精细化权限
   - 定期审查权限并持续监控权限提升情况

**运行时权限控制:**
   - 应用资源限制，防止资源耗尽攻击
   - 对工具执行环境使用容器隔离  
   - 在规范化路径并解析符号链接后，限制文件系统访问；
     显式路径参数和资源 URI 不会授予权限
   - 对管理功能实施即时访问

## 5. <strong>内容安全与监控</strong>

**内容安全实施:**
   - **集成 Azure Content Safety**: 使用 Azure Content Safety 检测有害内容、越狱尝试和策略违规
   - <strong>行为分析</strong>: 实施运行时行为监控，以检测 MCP 服务器和工具执行中的异常
   - <strong>全面日志记录</strong>: 记录所有身份验证尝试、工具调用和安全事件，并安全、防篡改地存储

**持续监控:**
   - 对可疑模式和未经授权的访问尝试进行实时告警  
   - 与 SIEM 系统集成，集中管理安全事件
   - 定期对 MCP 实现进行安全审计和渗透测试

## 6. <strong>供应链安全</strong>

**组件验证:**
   - <strong>依赖项扫描</strong>: 使用自动化漏洞扫描来检查所有软件依赖项和 AI 组件
   - <strong>来源验证</strong>: 验证模型、数据源和外部服务的来源、许可和完整性
   - <strong>签名包</strong>: 使用经过加密签名的软件包，并在部署前验证签名

**安全开发流水线:**
   - **GitHub Advanced Security**: 实施机密扫描、依赖项分析和 CodeQL 静态分析
   - **CI/CD 安全**: 在自动化部署流水线中集成安全验证
   - <strong>制品完整性</strong>: 对已部署的制品和配置实施加密验证

## 7. **OAuth 安全与困惑代理防范**

**OAuth 2.1 实施:**

- **PKCE**: 使用授权码流程，并采用 **S256**
- <strong>客户端注册</strong>: 优先使用客户端 ID 元数据文档或
  预注册；仅在兼容性后备方案中使用已弃用的动态客户端注册
  机制
- <strong>明确同意</strong>: 使用静态第三方客户端 ID 的 MCP 代理必须
  在转发授权之前征得每个 MCP 客户端的同意
- **重定向 URI 验证**: 要求对重定向 URI 和客户端 ID 进行精确匹配检查
- <strong>响应签发方</strong>: 将存在的 RFC 9207 `iss` 与
  重定向前记录的已验证签发方进行精确比对，即使未公布该信息也应如此。
  如果曾声明支持，则在交换授权码之前 `iss` 拒绝缺失的值
- **CIMD 与发现 SSRF**: 验证元数据身份和重定向 URI。
  限制出站访问、解析后的 IP、重定向、DNS 变更、响应大小和
  超时时间；不要假设 HTTPS URL 一定可以安全获取

### 旧版说明

[Roots、Sampling、Logging 和 DCR 已弃用](https://modelcontextprotocol.io/specification/2026-07-28/deprecated),
但在此版本中尚未移除。优先使用带沙箱限制的显式路径参数、
直接提供方 API、stderr/OpenTelemetry，以及 CIMD 或预注册。
如果保留协议日志记录，请在 `io.modelcontextprotocol/logLevel` 每个请求的
中设置 `_meta`；不要使用持久性的日志级别设置。

**代理安全:**

- 防止通过利用静态客户端 ID 绕过授权
- 为第三方 API 访问实施适当的同意工作流
- 监控授权码被盗和未经授权的 API 访问

## 8. <strong>事件响应与恢复</strong>

**快速响应能力:**
   - <strong>自动化响应</strong>: 实施凭据轮换和威胁遏制自动化系统
   - <strong>回滚流程</strong>: 能够快速恢复到已知良好的配置和组件
   - <strong>取证能力</strong>: 为事件调查提供详细的审计跟踪和日志

**沟通与协调:**
   - 制定明确的安全事件升级流程
   - 与组织的事件响应团队集成
   - 定期开展安全事件模拟和桌面演练

## 9. <strong>合规与治理</strong>

**法规合规:**
   - 确保 MCP 实现满足行业特定要求 (GDPR、HIPAA、SOC 2)
   - 为 AI 数据处理实施数据分类和隐私控制
   - 维护全面的文档，以供合规审计

**变更管理:**
   - 对所有 MCP 系统变更实施正式的安全审查流程
   - 对配置变更实施版本控制和审批工作流
   - 定期进行合规评估和差距分析

## 10. <strong>高级安全控制</strong>

**零信任架构:**
   - **永不信任，始终验证**: 持续验证用户、设备和连接
   - <strong>微分段</strong>: 实施精细化网络控制，隔离各个 MCP 组件
   - <strong>条件访问</strong>: 根据当前上下文和行为动态调整的风险型访问控制

**运行时应用程序防护:**
   - **运行时应用程序自我保护 (RASP)**: 部署 RASP 技术以实时检测威胁
   - <strong>应用程序性能监控</strong>: 监控可能表明遭受攻击的性能异常
   - <strong>动态安全策略</strong>: 实施可根据当前威胁态势调整的安全策略

## 11. **集成 Microsoft 安全生态系统**

**全面的 Microsoft 安全:**
   - **Microsoft Defender for Cloud**: 针对 MCP 工作负载的云安全态势管理
   - **Azure Sentinel**: 用于高级威胁检测的云原生 SIEM 和 SOAR 功能
   - **Microsoft Purview**: 为 AI 工作流和数据源提供数据治理与合规能力

**身份与访问管理:**
   - **Microsoft Entra ID**: 采用条件访问策略的企业身份管理
   - **特权身份管理 (PIM)**: 为管理功能提供即时访问和审批工作流
   - <strong>身份保护</strong>: 基于风险的条件访问和自动化威胁响应

## 12. <strong>持续演进安全</strong>

**保持最新:**
   - <strong>规范监测</strong>: 定期审查 MCP 规范更新和安全指南变更
   - <strong>威胁情报</strong>: 集成 AI 特定威胁源和入侵指标
   - <strong>参与安全社区</strong>: 积极参与 MCP 安全社区和漏洞披露计划

**自适应安全:**
   - <strong>机器学习安全</strong>: 使用基于机器学习的异常检测识别新型攻击模式
   - <strong>预测性安全分析</strong>: 实施预测模型，主动识别威胁
   - <strong>安全自动化</strong>: 根据威胁情报和规范变更自动更新安全策略

---

## <strong>关键安全资源</strong>

### **MCP 官方文档**
- [MCP 规范 (2026-07-28)](https://modelcontextprotocol.io/specification/2026-07-28/)
- [MCP 安全最佳实践](https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices)
- [MCP 授权规范](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)

### **OWASP MCP 安全资源**
- [OWASP MCP Azure 安全指南](https://microsoft.github.io/mcp-azure-security-guide/) - 涵盖全面的 OWASP MCP 十大风险及其 Azure 实施方案
- [OWASP MCP 十大风险](https://owasp.org/www-project-mcp-top-10/) - OWASP 官方 MCP 安全风险
- [MCP 安全峰会研讨会 (Sherpa)](https://azure-samples.github.io/sherpa/) - 面向 Azure 上 MCP 的实践安全培训

### **Microsoft 安全解决方案**
- [Microsoft Prompt Shields](https://learn.microsoft.com/azure/ai-services/content-safety/concepts/jailbreak-detection)
- [Azure 内容安全](https://learn.microsoft.com/azure/ai-services/content-safety/)
- [Microsoft Entra ID 安全](https://learn.microsoft.com/entra/identity-platform/secure-least-privileged-access)
- [GitHub Advanced Security](https://github.com/security/advanced-security)

### <strong>安全标准</strong>
- [OAuth 2.0 安全最佳实践 (RFC 9700)](https://datatracker.ietf.org/doc/html/rfc9700)
- [OWASP 大型语言模型十大风险](https://genai.owasp.org/)
- [NIST AI 风险管理框架](https://www.nist.gov/itl/ai-risk-management-framework)

### <strong>实施指南</strong>
- [Azure API Management MCP 身份验证网关](https://techcommunity.microsoft.com/blog/integrationsonazureblog/azure-api-management-your-auth-gateway-for-mcp-servers/4402690)
- [Microsoft Entra ID 与 MCP 服务器](https://den.dev/blog/mcp-server-auth-entra-id-session/)

---

> **安全提示:** MCP 安全实践发展迅速。请务必根据最新的
> 当前 [MCP 规范](https://modelcontextprotocol.io/specification/2026-07-28/)
> 以及 [官方安全文档](https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices)
> 进行核实后再实施。

## 要点

令牌验证、访问决策、状态所有权检查和内容
检查分别保护不同的边界。它们彼此不可替代。

## 接下来

- 上一节： [安全快速参考](./mcp-best-practices.md)
- 可选的下一节： [MCP 安全控制](./mcp-security-controls.md)
- 返回： [安全模块概览](./README.md)
- 继续核心学习路径： [简单身份验证](../03-GettingStarted/11-simple-auth/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免责声明**：
本文件由 AI 翻译服务 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻译完成。尽管我们力求准确，但请注意，自动翻译可能包含错误或不准确之处。原始语言版文件应视为权威来源。对于重要信息，建议使用专业人工翻译。我们对因使用本翻译而产生的任何误解或误释不承担责任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->