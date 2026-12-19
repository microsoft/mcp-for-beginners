# 使用 Azure 规划受 OAuth 保护的 MCP 部署

本课程基于 [MCP 规范 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Azure Container Apps 托管容器；Azure API Management (APIM) 是位于其
MCP 端点前的网关。

**阶段 5 · 高级 · 预计需要 60–120 分钟**, 不包括设置、下载，
和云资源预配。请先完成 [模块 02 安全](../../02-Security/README.md),
、 [本地 OAuth 课程](README.md)，以及 [模块 09](../../09-CaseStudy/README.md).
APIM 是一个网关，可在请求到达
后端之前对其进行身份验证和路由；它不能取代后端的授权检查。
跨源资源共享 (CORS) 控制哪些浏览器源可以读取
响应；它不能替代授权。
OpenID Connect (OIDC) 是构建于 OAuth 之上的身份层。

> [!IMPORTANT]
> 本附录是部署设计检查清单，而不是经过测试的 Azure
> 部署指南。未经更改的本地演示尚未
> 准备好接受公共入口流量。本地测试未涉及任何 Container App、APIM 策略、外部身份
> 提供方或云凭据。

## 你将学到

- 识别公共 MCP 资源和授权服务器颁发者。
- 说明网关和后端所需的检查。
- 在将部署称为可用于生产环境之前，规划验收测试。

## 目标版本和已测试的源代码

| 组件 | 目标版本 |
|---|---|
| MCP 规范 | 2026-07-28 |
| Java 长期支持版 | Temurin 25.0.5.1+2 |
| Maven | 3.9.16 |
| Spring Boot | 请参阅 [pom.xml](../../../../05-AdvancedTopics/mcp-oauth2-demo/pom.xml) |
| Spring AI | 2.1.0 |
| MCP Java SDK | 2.2.0 |
| MCP Inspector | 2.18.0 |
| Inspector 使用的 Node.js | 26.14.0 |

从 [本地设置和 Inspector 说明](README.md)开始。实际
实现，而不是另一个配置示例，才是参考依据：

- [Application.java](../../../../05-AdvancedTopics/mcp-oauth2-demo/src/main/java/com/example/mcp/Application.java) 注册了
  问候工具和环回 Host/Origin 允许列表。
- [SecurityConfiguration.java](../../../../05-AdvancedTopics/mcp-oauth2-demo/src/main/java/com/example/mcp/SecurityConfiguration.java)
  将授权服务器和资源服务器筛选器分开，发布
  受保护资源元数据，并验证颁发者、资源受众和作用域。
- [application.properties](../../../../05-AdvancedTopics/mcp-oauth2-demo/src/main/resources/application.properties) 定义
  本地颁发者、资源和端口。
- [OAuthMcpProtocolTest.java](../../../../05-AdvancedTopics/mcp-oauth2-demo/src/test/java/com/example/mcp/OAuthMcpProtocolTest.java)
  测试本地令牌签发、元数据、经过身份验证的 MCP 调用以及
  传输拒绝场景。
- [SecurityConfigurationTest.java](../../../../05-AdvancedTopics/mcp-oauth2-demo/src/test/java/com/example/mcp/SecurityConfigurationTest.java)
  检查客户端配置，并拒绝颁发者或受众不正确的 JWT。

这些测试无法证明网关会保留相同行为。
本练习不提供可部署的 APIM 策略。

## 选择公共资源和颁发者

“ <strong>颁发者</strong> ”标识签署令牌的授权服务器。
“ <strong>资源受众</strong> ”标识令牌可访问的 API。客户端 ID
标识发起调用的应用程序；它不是 MCP 资源受众。

例如，以下内容是设计占位符，并非已部署的端点：

| 设置项 | 示例 | 必须达成一致的配置 |
|---|---|---|
| 公共 MCP 资源 | `https://mcp.example.com/mcp` | 客户端的 `resource` 参数、JWT 受众、APIM 受众检查和后端受众检查 |
| 授权服务器颁发者 | `https://login.example.com/tenant` | 提供方元数据、JWT 颁发者、APIM 信任配置和后端信任配置 |
| 所需权限 | `mcp.access` | 令牌权限以及网关和/后端授权规则 |
| 受保护资源元数据 | MCP 挑战中公布的公共 HTTPS URL | 元数据中的 `resource` 是公共 MCP 资源； `authorization_servers` 用于指定受信任的颁发者 |

即使 APIM 连接到不同的私有后端主机名，也要将公共 MCP 资源 URI 用作受众。
保持这些值一致，不要
放宽验证以接受客户端 ID 或其他 API 的令牌。

示例使用本地客户端凭据授权、内存中的客户端注册表，以及
在启动时生成的签名密钥。更改 `DEMO_OAUTH_ISSUER` 或
`DEMO_OAUTH_RESOURCE` 会更改演示地址；但不会集成外部
身份提供方、持久化密钥或配置生产环境信任。

在部署之前，先实现并验证专用的授权服务器
集成，包括持久化密钥轮换和凭据管理。交互式客户端需要使用带有
PKCE 的 OAuth 2.1 授权码流程、授权响应颁发者验证，以及当前的客户端注册
要求，并优先使用 CIMD，而非已弃用的 DCR。本地机器到机器
演示未实现这些交互流程。请遵循
最新的 MCP 授权要求
[。](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization).

## 准备 Container App 边界

对于此自定义 Java 服务器，请使用独立容器应用。托管容器
并不会自动添加或升级 MCP 授权。

1. 使用 [README](README.md)在本地构建并验证项目，然后
   在安装了 Docker 的环境中构建 [Dockerfile](../../../../05-AdvancedTopics/mcp-oauth2-demo/Dockerfile) 。本地 Maven 测试不涵盖
   容器执行。
2. 规划将入口目标端口设为 **8081**, 与此示例匹配。其默认
   `SERVER_ADDRESS=127.0.0.1` 无法通过容器端口转发访问。
   在容器内绑定到 `SERVER_ADDRESS=0.0.0.0` 是入口流量所必需的，
   但这并不意味着应用已准备好供公众使用。
3. 保留 SDK 标头验证器。将仅适用于本地环境的允许列表替换为
   经过审核的、明确列出的后端/网关 Host 值和经批准的浏览器 Origin
   ，以适配所选拓扑。不要移除验证，也不要使用不受限制的
   通配符来让路由正常工作。只信任来自你控制的
   网关的转发标头。
4. 优先使用 APIM 可访问的私有后端，或者将后端入口限制在
   指定的网关网络内。不要仅仅为了简化网关配置，就让 Container App
   可从公网访问。
5. 在公共边界要求使用 HTTPS，并验证后端 TLS 证书。
   将凭据存储在托管机密或 Key Vault 中，而不要放在映像层、
   命令或源文件中。
6. 在增加副本之前，解决密钥持久化和提供方集成问题。
   未经更改的演示使用每个进程各自的签名密钥，并非共享的身份
   服务，且密钥会在重启时改变。

有关受支持的托管和入口选项，请参阅
[Container Apps 上的 MCP](https://learn.microsoft.com/azure/container-apps/mcp-overview)
和 [Container Apps 入口](https://learn.microsoft.com/azure/container-apps/ingress-overview).

## 配置 APIM 边界

使用 APIM 保护并路由现有的 MCP HTTP 端点。不要假设
启用托管 MCP 功能就会升级后端协议。

**在两个边界都进行验证.** 配置适当的令牌验证
策略，在路由工具请求之前检查受信任的签名、颁发者、过期时间、公共 MCP 受众
和所需权限。匹配提供方实际使用的作用域或应用程序权限声明格式。即使 APIM 已验证同一请求，也要
继续启用后端 JWT 和
权限验证。

APIM 的 `validate-jwt` 策略可以使用提供方的 OpenID Connect 发现
文档来查找签名密钥。使用实际提供方所支持的元数据
和密钥轮换配置。此演示未启用 OIDC 发现：
不要假设 `/.well-known/openid-configuration` 存在，也不要将
授权服务器发现与 MCP 受保护资源元数据混淆。

**确保发现端点可访问.** 路由受保护资源元数据时，不要
要求提供客户端正在尝试获取的访问令牌。保留 401
`WWW-Authenticate` 挑战及其 `resource_metadata` URL。挑战
和元数据必须包含可访问的公共 HTTPS URL，而不是环回地址或
私有容器地址。如果 APIM 在请求到达
后端之前就拒绝请求，APIM 自己返回的 401 必须提供相应的元数据挑战。
将授权服务器发现和令牌端点排除在 MCP 工具
路由的访问令牌要求之外；令牌端点仍需要进行
提供方要求的客户端身份验证。

组合式本地演示根据本地颁发者生成元数据挑战，
因为两个角色共用一个源。若要将授权服务器
与 MCP 资源分离，就需要调整该逻辑并通过
网关进行测试；仅更改地址属性并不足够。

**保留协议.** 转发 POST `/mcp`，以及包含
每个请求对应的 `_meta`, `MCP-Protocol-Version`, `Mcp-Method`, `Mcp-Name`的 JSON 正文，和
必需的内容协商标头。保留 JSON-RPC 错误和流式
POST 响应，不要将其替换为登录 HTML，不要在完成之前缓冲进度，也不要
强加不合适的超时。不要添加启动握手、
会话标头或可恢复的 GET 传输。不要在调用方之间共享缓存经过身份验证的
MCP 结果。

**不要传递无关令牌.** 同一个绑定到 MCP 资源的 Bearer
令牌可以经由 APIM 转发到其自身的 MCP 后端，并在那里再次验证。
这是针对同一逻辑资源的网关转发，并不意味着可以接受
为其他 API 签发的令牌，或将其中继到下游服务。获取
经过单独授权且目标正确的凭据，用于下游调用。
切勿禁用后端验证，也不要替换受众检查，只为让令牌
通过验证。

请参阅 [在 APIM 中保护 MCP 访问](https://learn.microsoft.com/azure/api-management/secure-mcp-servers)
以及 [validate-jwt 策略参考](https://learn.microsoft.com/azure/api-management/validate-jwt-policy).

## 部署验收检查清单

针对公共网关运行以下检查，并在将部署描述为正常工作之前，记录实际命令
和输出：

- 缺少令牌时返回 401，并附带可访问的受保护资源元数据
  挑战；元数据应标识公共资源和受信任的颁发者。
- 错误的颁发者、受众、权限、过期令牌和无效签名
  均会被 APIM 和后端拒绝。不存在可绕过检查的其他路由。
- 使用当前协议且经过授权的客户端能够发现服务器、列出并调用
  `hello`，并通过 APIM 收到预期的问候语。
- 原始响应保留 `resultType`；不支持的版本会被拒绝；
  Origin/Host 防护和仅允许 POST 的行为仍然有效。
- 如使用流式传输，应保留进度和完成状态。网关缓存、
  CORS、错误策略和超时不会改变 MCP 契约。
- 重启、签名密钥轮换和副本测试均能保留预期的
  授权行为，且不会在日志中暴露令牌。

本地 Java 和 Inspector 的结果仅适用于本地示例；它们不能
证明 Azure 部署的行为。请根据你自己的配置部署，验证 Azure 资源、路由、策略、
提供方信任配置和部署成本。

## 检查与下一步

如果网关验证了令牌，后端是否可以跳过自身的受众和
权限检查？不可以。请在两个边界都实施并验证授权。
本附录是设计练习，而不是部署指南。返回
[高级主题索引](../README.md) 以选择另一个阶段 5 主题。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免责声明**：
本文件由 AI 翻译服务 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻译完成。尽管我们力求准确，但请注意，自动翻译可能包含错误或不准确之处。原始语言版文件应视为权威来源。对于重要信息，建议使用专业人工翻译。我们对因使用本翻译而产生的任何误解或误释不承担责任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->