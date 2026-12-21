# MCP 安全速查

本课程面向 [MCP 规范 2026-07-28][mcp-spec].

[mcp-spec]: https://modelcontextprotocol.io/specification/2026-07-28/

**级别:** 中级参考资料。 **预计用时:** 30 分钟，不包括
设置时间。

**先决条件:** 请先完成 [安全课程](./README.md) 。
令牌的 <strong>受众</strong> 标识其预期服务；其 <strong>范围</strong>
指定允许的操作。请参阅 [高级术语](./README.md#terms-for-the-advanced-references)
了解 OAuth 和请求术语。

## 学习目标

阅读本参考资料后，你将能够：

- 识别工具的身份验证、授权和输入处理检查项。
- 说明为何状态句柄或内容筛选器不能授予权限。

## 如何使用本参考资料

首次审查时，请重点关注强制控制措施、输入验证、
身份验证和应用程序状态。其余部分是可选的
复杂部署思路，并非必须安装的产品清单。
例如，如果工具读取文件，请检查调用方是否有权读取该文件，
并确认解析后的路径仍位于其允许的目录中。

**检查:** 不可预测的文件句柄足以授权读取操作吗？
不够。每次请求都要验证调用方及其对该特定文件的访问权限。
深入审查请参阅 [控制措施参考](./mcp-security-controls.md) 。

本综合指南概述了以下方面的基本安全最佳实践：
实现模型上下文协议 (MCP) 系统，依据
**MCP 规范 2026-07-28** 及当前行业标准。这些
实践既应对传统安全问题，也应应对
MCP 部署特有的 AI 威胁。

请将 [MCP `2026-07-28` 规范](https://modelcontextprotocol.io/specification/2026-07-28/),
[授权要求](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization),
以及 [官方安全指南](https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices)
作为协议要求的来源。

## 当前请求模型

在每个请求中发送保留的协议版本、客户端身份和功能。
`_meta` HTTP 还要求 `MCP-Protocol-Version`,
`Mcp-Method`，并且 `Mcp-Name` 用于命名操作。使用 `server/discover`;
不存在握手或协议会话。在分派前验证 Host 和 Origin。使用
以及 `resultType` 针对调用方相关数据的私有缓存提示。

对其他输入使用 MRTR，每次重试都重新授权，并将受保护的
`requestState` 绑定到其主体、操作和到期时间。将工具输出和
资源文本视为不可信数据。使用显式参数和绑定到主体的
句柄，而不是连接，来保存应用程序状态。请参阅
[完整请求模型检查清单](./README.md#secure-the-current-request-model)
以及 [授权示例](./samples/cimd-dcr-auth/README.md).

## 关键安全要求

### 强制安全控制措施 (MUST 要求)

1. <strong>令牌验证</strong>: MCP 服务器 **MUST NOT** 接受并非明确为 MCP 服务器本身签发的任何令牌
2. <strong>授权验证</strong>: 实现授权的 MCP 服务器 **MUST** 验证所有传入请求
3. <strong>用户同意</strong>: 使用静态第三方客户端 ID 的 MCP 代理服务器 **MUST** 在转发授权流程前，获得每个 MCP 客户端的明确同意
4. <strong>状态句柄安全</strong>: MCP 服务器 **MUST NOT** 将持有
	应用程序状态句柄视为身份验证，并且 **MUST** 授权每个
	使用该句柄的请求

## 核心安全实践

### 1. 输入验证与清理
- <strong>输入验证</strong>: 根据架构和业务规则验证工具参数。将检索到的内容视为不可信；仅靠验证无法防止所有提示注入。
- <strong>参数架构强制执行</strong>: 对所有工具参数和 API 输入实施严格的 JSON 架构验证
- <strong>内容筛选</strong>: 在适当情况下使用 Microsoft Prompt Shields 和 Azure Content Safety 等检测工具；检测通过并不保证内容安全
- <strong>输出清理</strong>: 在向用户或下游系统呈现所有模型输出之前，先进行验证和清理

### 2. 卓越的身份验证与授权  
- <strong>外部身份提供商</strong>: 将身份验证委托给成熟的身份提供商 (Microsoft Entra ID、OAuth 2.1 提供商) 而不是自行实现身份验证
- <strong>客户端注册</strong>: 优先使用客户端 ID 元数据文档或预注册；仅为兼容性使用已弃用的动态客户端注册
- **OAuth 发现**: 发布 RFC 9728 资源元数据以及
  `resource_metadata` 质询。将 RFC 8707 纳入 `resource` 授权请求和
  令牌请求
- **PKCE 和响应验证**: 使用 S256。验证存在的 RFC 9207 `iss`
  在令牌交换前进行精确匹配，即使未公布支持也要如此；
  如果缺少 `iss` 且已公布支持，则拒绝请求
- <strong>按颁发者区分的凭据</strong>: 将注册和令牌绑定到颁发者；
  更改授权服务器时重新注册
- <strong>元数据获取</strong>: 应用 CIMD 身份/重定向验证和 SSRF
  控制措施，涵盖已解析地址、重定向、DNS 变更、大小和超时
- <strong>细粒度权限</strong>: 遵循最小权限原则，实施细粒度、针对特定工具的权限
- <strong>令牌生命周期管理</strong>: 使用短时访问令牌，并进行安全轮换和正确的受众验证
- <strong>多重身份验证</strong>: 对人工管理访问要求 MFA；对服务工作负载使用适当的非交互式凭据

### 3. 安全通信协议
- <strong>传输层安全</strong>: 使用 HTTPS 并正确验证证书
	用于远程 HTTP MCP 通信；本地 stdio 服务器则使用进程隔离和环境
	凭据
- <strong>端到端加密</strong>: 对传输中和静态的高度敏感数据实施额外的加密层
- <strong>证书管理</strong>: 通过自动续订流程妥善管理证书生命周期
- <strong>协议版本强制执行</strong>: 使用 MCP `2026-07-28`，在每个请求中包含必需的
	版本元数据，并拒绝不受支持的版本

### 4. 高级速率限制与资源保护
- <strong>多层速率限制</strong>: 按用户、凭据、
  操作、工具和资源实施速率限制，以防止滥用
- <strong>自适应速率限制</strong>: 使用基于机器学习的速率限制，根据使用模式和威胁指标进行调整
- <strong>资源配额管理</strong>: 为计算资源、内存用量和执行时间设置适当的限制
- **DDoS 防护**: 部署全面的 DDoS 防护和流量分析系统

### 5. 全面的日志记录与监控
- <strong>结构化审计日志</strong>: 为所有 MCP 操作、工具执行和安全事件实施详细且可搜索的日志记录
- <strong>实时安全监控</strong>: 为 MCP 工作负载部署具备 AI 驱动异常检测功能的 SIEM 系统
- <strong>符合隐私要求的日志记录</strong>: 在记录安全事件的同时，遵守数据隐私要求和法规
- <strong>事件响应集成</strong>: 将日志系统连接到自动化事件响应工作流

### 6. 强化安全存储实践
- <strong>硬件安全模块</strong>: 使用由 HSM 支持的密钥存储 (Azure Key Vault、AWS CloudHSM) 用于关键加密操作
- <strong>加密密钥管理</strong>: 妥善实施加密密钥的轮换、隔离和访问控制
- <strong>机密管理</strong>: 将所有 API 密钥、令牌和凭据存储在专用的机密管理系统中
- <strong>数据分类</strong>: 根据敏感级别对数据分类，并采取适当的保护措施

### 7. 高级令牌管理
- <strong>防止令牌直通</strong>: 明确禁止绕过安全控制措施的令牌直通模式
- <strong>受众验证</strong>: 始终验证令牌受众声明是否与预期的 MCP 服务器身份相符
- <strong>基于声明的授权</strong>: 根据令牌声明和用户属性实施细粒度授权
- <strong>令牌绑定</strong>: 验证令牌是否指向预期的 MCP 资源，并在服务器端将
	应用程序状态句柄绑定到经过身份验证的主体

### 8. 安全应用程序状态

- <strong>加密状态句柄</strong>: 生成不透明、非确定性的句柄
	用于跨请求维持的状态
- <strong>绑定到特定用户</strong>: 在服务器端将每个句柄绑定到经过身份验证的
	主体；不要信任客户端提供的用户 ID
- <strong>生命周期控制</strong>: 使句柄过期并撤销句柄，同时定义调用方如何
	从过期状态中恢复
- <strong>逐请求授权</strong>: 每当句柄被
	提交时重新检查授权；句柄是名称，不是凭据

### 9. AI 特定安全控制措施
- <strong>提示注入防御</strong>: 部署 Microsoft Prompt Shields，并采用聚焦、分隔符和数据标记技术
- <strong>防止工具投毒</strong>: 验证工具元数据、监控动态变更并验证工具完整性
- <strong>模型输出验证</strong>: 扫描模型输出，检查潜在的数据泄露、有害内容或违反安全策略的情况
- <strong>上下文窗口保护</strong>: 实施控制措施，防止上下文窗口投毒和操纵攻击

### 10. 工具执行安全
- <strong>执行沙箱</strong>: 在容器化、隔离的环境中运行工具，并限制资源用量
- <strong>文件系统监狱</strong>: 在实施
  允许目录限制之前，规范化路径并解析符号链接；路径参数或资源 URI 并不等同于授权
- <strong>权限分离</strong>: 以所需的最低权限执行工具，并使用独立的服务账户
- <strong>网络隔离</strong>: 为工具执行环境实施网络分段
- <strong>执行监控</strong>: 监控工具执行中的异常行为、资源用量和安全违规

### 11. 持续安全验证
- <strong>自动化安全测试</strong>: 将安全测试集成到 CI/和 CD 流水线中，例如使用 GitHub Advanced Security 等工具
- <strong>漏洞管理</strong>: 定期扫描所有依赖项，包括 AI 模型和外部服务
- <strong>渗透测试</strong>: 定期开展专门针对 MCP 实现的安全评估
- <strong>安全代码审查</strong>: 对所有与 MCP 相关的代码变更实施强制安全审查

### 12. AI 供应链安全
- <strong>组件验证</strong>: 验证所有 AI 组件的来源、完整性和安全性 (模型、嵌入、API)
- <strong>依赖项管理</strong>: 维护所有软件和 AI 依赖项的最新清单，并跟踪漏洞
- <strong>可信存储库</strong>: 对所有 AI 模型、库和工具使用经过验证的可信来源
- <strong>供应链监控</strong>: 持续监控 AI 服务提供商和模型存储库是否遭到入侵

## 高级安全模式

### 旧版说明

[Roots、Sampling、Logging 和 DCR 已弃用，但并未移除](https://modelcontextprotocol.io/specification/2026-07-28/deprecated).
优先使用显式参数、直接调用 LLM 提供商 API、stderr/OpenTelemetry，
以及 CIMD 或预注册。保留的协议日志记录按请求使用
`_meta["io.modelcontextprotocol/logLevel"]`，而非 `logging/setLevel`.

### 面向 MCP 的零信任架构
- **永不信任，始终验证**: 对所有 MCP 参与方实施持续验证
- <strong>微分段</strong>: 通过细粒度的网络和身份控制隔离 MCP 组件
- <strong>条件访问</strong>: 实施基于风险的访问控制，根据上下文和行为进行调整
- <strong>持续风险评估</strong>: 根据当前威胁指标动态评估安全状况

### 保护隐私的 AI 实施
- <strong>数据最小化</strong>: 每项 MCP 操作仅公开所必需的最少数据
- <strong>差分隐私</strong>: 对敏感数据处理实施保护隐私的技术
- <strong>同态加密</strong>: 使用高级加密技术，对加密数据进行安全计算
- <strong>联邦学习</strong>: 实施可维护数据本地性和隐私的分布式学习方法

### AI 系统事件响应
- **AI 特定事件处理流程**: 制定针对 AI 和 MCP 特定威胁的事件响应流程
- <strong>自动化响应</strong>: 针对常见 AI 安全事件实施自动化遏制和修复  
- <strong>取证能力</strong>: 为 AI 系统遭入侵和数据泄露做好取证准备
- <strong>恢复流程</strong>: 建立从 AI 模型投毒、提示注入攻击和服务遭入侵中恢复的流程

## 实施资源与标准

### 🏔️ 实践安全培训
- **[MCP 安全峰会研讨会 (Sherpa)](https://azure-samples.github.io/sherpa/)** - 面向 Azure 上 MCP 服务器安全防护的综合实践研讨会
- **[OWASP MCP Azure 安全指南](https://microsoft.github.io/mcp-azure-security-guide/)** - 参考架构和 OWASP MCP Top 10 实施指南

### MCP 官方文档
- [MCP 规范 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28/) - 当前 MCP 协议规范
- [MCP 安全最佳实践](https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices) - 官方安全指南
- [MCP 授权规范](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization) - HTTP 授权模式
- [MCP 传输](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/) - 传输要求

### Microsoft 安全解决方案
- [Microsoft Prompt Shields](https://learn.microsoft.com/azure/ai-services/content-safety/concepts/jailbreak-detection) - 高级提示注入防护
- [Azure Content Safety](https://learn.microsoft.com/azure/ai-services/content-safety/) - 全面的 AI 内容筛选
- [Microsoft Entra ID](https://learn.microsoft.com/entra/identity-platform/v2-oauth2-auth-code-flow) - 企业身份和访问管理
- [Azure Key Vault](https://learn.microsoft.com/azure/key-vault/general/basic-concepts) - 安全的机密和凭据管理
- [GitHub Advanced Security](https://github.com/security/advanced-security) - 供应链和代码安全扫描

### 安全标准与框架
- [OAuth 2.1 安全最佳实践](https://datatracker.ietf.org/doc/html/draft-ietf-oauth-security-topics) - 当前 OAuth 安全指南
- [OWASP Top 10](https://owasp.org/www-project-top-ten/) - Web 应用程序安全风险
- [OWASP Top 10 for LLMs](https://genai.owasp.org/download/43299/?tmstv=1731900559) - AI 特定安全风险
- [NIST AI 风险管理框架](https://www.nist.gov/itl/ai-risk-management-framework) - 全面的 AI 风险管理
- [ISO 27001:2022](https://www.iso.org/standard/27001) - 信息安全管理体系

### 实施指南与教程
- [将 Azure API Management 用作 MCP 身份验证网关](https://techcommunity.microsoft.com/blog/integrationsonazureblog/azure-api-management-your-auth-gateway-for-mcp-servers/4402690) - 企业身份验证模式
- [在 MCP 服务器中使用 Microsoft Entra ID](https://den.dev/blog/mcp-server-auth-entra-id-session/) - 身份提供商集成
- [安全令牌存储实施](https://youtu.be/uRdX37EcCwg?si=6fSChs1G4glwXRy2) - 令牌管理最佳实践
- [机密 AI](https://learn.microsoft.com/azure/confidential-computing/confidential-ai) - 使用机密计算，在使用期间保护数据和模型

### 高级安全资源
- [Microsoft 安全开发生命周期](https://www.microsoft.com/sdl) - 安全开发实践
- [AI 红队指南](https://learn.microsoft.com/security/ai-red-team/) - AI 专项安全测试
- [AI 系统威胁建模](https://learn.microsoft.com/en-us/security/engineering/threat-modeling-aiml) - AI 威胁建模方法
- [AI 隐私工程](https://www.microsoft.com/en-us/research/group/privacy-preserving-machine-learning-innovation/) - 保护隐私的 AI 技术

### 合规与治理
- [AI 的 GDPR 合规](https://learn.microsoft.com/compliance/regulatory/gdpr-data-protection-impact-assessments) - AI 系统的隐私合规
- [AI 治理框架](https://learn.microsoft.com/azure/foundry/responsible-use-of-ai-overview) - 负责任的 AI 实施
- [AI 服务的 SOC 2](https://learn.microsoft.com/compliance/regulatory/offering-soc) - AI 服务提供商的安全控制
- [AI 的 HIPAA 合规](https://learn.microsoft.com/compliance/regulatory/offering-hipaa-hitech) - 医疗保健 AI 的合规要求

### DevSecOps 与自动化
- [AI 的 DevSecOps 流水线](https://learn.microsoft.com/azure/devops/migrate/security-validation-cicd-pipeline) - 安全的 AI 开发流水线
- [自动化安全测试](https://learn.microsoft.com/azure/architecture/solution-ideas/articles/devsecops-infrastructure-as-code) - 持续安全验证
- [基础设施即代码安全](https://learn.microsoft.com/azure/architecture/solution-ideas/articles/devsecops-infrastructure-as-code) - 安全部署基础设施
- [AI 容器安全](https://learn.microsoft.com/azure/container-instances/container-instances-image-security) - AI 工作负载容器化安全

### 监控与事件响应  
- [Azure Monitor for AI 工作负载](https://learn.microsoft.com/azure/azure-monitor/overview) - 全面的监控解决方案
- [AI 安全事件响应](https://learn.microsoft.com/security/compass/incident-response-playbooks) - AI 专项事件处理流程
- [AI 系统的 SIEM](https://learn.microsoft.com/azure/sentinel/overview) - 安全信息与事件管理
- [Microsoft Sentinel 威胁情报](https://learn.microsoft.com/azure/sentinel/threat-intelligence-integration) - 将威胁情报源集成到安全监控中

## 🔄 持续改进

### 跟进不断演进的标准
- **MCP 规范更新**: 关注 MCP 官方规范变更和安全公告
- <strong>威胁情报</strong>: 订阅 AI 安全威胁信息源和漏洞数据库  
- <strong>社区参与</strong>: 参与 MCP 安全社区讨论和工作组
- <strong>定期评估</strong>: 每季度开展安全态势评估，并相应更新实践

### 为 MCP 安全作出贡献
- <strong>安全研究</strong>: 参与 MCP 安全研究和漏洞披露计划
- <strong>最佳实践分享</strong>: 与社区分享安全实施方案和经验教训
- <strong>标准制定</strong>: 参与 MCP 规范制定和安全标准创建
- <strong>工具开发</strong>: 为 MCP 生态系统开发并分享安全工具和库

---

*本文反映截至 2026 年 9 月 9 日的 MCP 安全最佳实践，
依据 MCP 规范 `2026-07-28`。安全实践应定期
随着协议和威胁形势的演变进行审查.*

## 要点

分别授权每项操作，将外部内容视为不可信，
并在不依赖持有句柄的情况下保护状态。

## 接下来

- 上一项： [安全课程](./README.md)
- 可选的下一项： [MCP 安全最佳实践](./mcp-security-best-practices.md)
- 返回： [安全模块概览](./README.md)
- 继续核心学习路径： [简单身份验证](../03-GettingStarted/11-simple-auth/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免责声明**：
本文件由 AI 翻译服务 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻译完成。尽管我们力求准确，但请注意，自动翻译可能包含错误或不准确之处。原始语言版文件应视为权威来源。对于重要信息，建议使用专业人工翻译。我们对因使用本翻译而产生的任何误解或误释不承担责任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->