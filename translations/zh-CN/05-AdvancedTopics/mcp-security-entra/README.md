# Microsoft Entra ID 与 MCP 授权

本课程针对 [MCP 规范 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
本地 Python 练习使用 Python **3.13.17**, `mcp` **2.3.0**, 和
`azure-identity` **1.27.0**. 受保护的
[Java 示例](../mcp-oauth2-demo/README.md) 使用 Java **25.0.5.1+2**,
Spring AI **2.1.0**, 和 MCP Java SDK **2.2.0**.

**阶段 3 · 中级 · 预计用时 60–120 分钟**, 不包括环境设置、
下载和云资源配置。请先完成 [模块 02 安全](../../02-Security/README.md),
[简单身份验证](../../03-GettingStarted/11-simple-auth/README.md),
以及 [本地 OAuth 课程](../mcp-oauth2-demo/README.md).

Microsoft Entra ID 是一个身份提供者。它会颁发令牌，供单独
配置的 MCP 服务器验证；仅注册应用程序并不能
保护端点。

以下流程使用这些术语：

| 术语 | 含义 |
| --- | --- |
| 签发方 | 颁发令牌的授权服务器 |
| 受众 | 令牌预期用于的资源 |
| 范围或角色 | 针对某项操作请求或授予的权限 |
| JWT | 包含签发方和受众等已签名声明的 JSON Web Token |
| OIDC | OpenID Connect，一种构建于 OAuth 之上的身份层 |
| SSRF | 服务器端请求伪造，即诱使服务器获取非预期目标 |
| PKCE | Proof Key for Code Exchange，用于将授权码绑定到请求该码的客户端 |
| CIMD | 客户端 ID 元数据文档，一种发布客户端注册信息的方式 |
| DCR | 动态客户端注册，是当前 MCP 规范中已弃用的注册机制 |

## 学习目标

- 区分公共和机密 OAuth 客户端与 MCP 服务器。
- 规划远程 MCP 资源的 Entra 注册。
- 在每项操作中验证受众、签发方、范围和应用程序角色。
- 将 MCP 授权与下游 Foundry 凭据分开。
- 在依赖凭据的部署之前，测试本地授权边界。

## 角色与流程

MCP 服务器是受保护资源。MCP 客户端会获取该资源的
访问令牌。Entra ID 是外部身份与授权
提供者；模型不属于以上任何一种组件。

桌面或浏览器应用程序通常是 <strong>公共客户端</strong>, 无论其
MCP 服务器是本地还是远程，都无法安全地存储客户端密钥。
使用受保护凭据的守护进程是 <strong>机密客户端</strong>. 服务器
位置本身并不能决定客户端的类型。

对于交互式 HTTP 客户端：

1. 读取服务器的 401 挑战和 RFC 9728 受保护资源元数据。
2. 通过经过验证的 OAuth 发现所选授权服务器的/OIDC 元数据。
3. 在提供方支持的情况下，使用预注册客户端或 CIMD。
4. 请求使用 PKCE S256 的授权码，并启用 state 保护以及适用于此 MCP 资源的
   RFC 8707 `resource` 指示符。
5. 在兑换授权码之前，将任何存在的授权响应
   `iss` 与记录的签发方进行精确比较。如果元数据声明支持签发方，
   也拒绝缺失的 `iss` 签发方。
6. 在令牌请求中包含相同的资源指示符。
7. 在每个 MCP HTTP 请求中发送受众绑定的访问令牌。

比较之前，不要规范化授权响应中的签发方。
将凭据按颁发它们的授权服务器保存，而不只是按
服务器的显示名称。DCR 已弃用；如果为了兼容性而继续维护，
请使用正确的 `application_type` 且与签发方绑定的注册方式。

Entra 应用注册和受支持的令牌参数取决于你的
租户和所选流程。请依据当前的
Entra 和 MCP 指南验证集成；不要仅仅因为通用 OAuth 持有者令牌有效，
就声称符合协议。

## 有意识地配置远程资源

注册资源应用程序，并公开范围明确、有限的委派
权限和/或应用程序角色。使用适当的
公共或/机密客户端类型，并设置准确的重定向 URI。除非你已明确实现并
测试多租户信任策略，否则应使用特定租户的可信签发方。
。

资源服务器必须根据签发方的可信密钥验证 JWT 签名，并验证签发方、
预期受众、时间声明，以及每个工具所需的范围或角色。
仅接受来自熟悉租户的任意令牌并不足够。
安全地缓存密钥并支持轮换；不要在元数据检索失败时禁用签名
或有效期验证。

通过 MCP 应用程序或网关发布正确的受保护资源元数据和有用的挑战。
仅注册 Entra 应用程序并不会为你的 MCP 端点发布
RFC 9728 元数据。

## 传输与应用程序控制

通过 HTTPS 提供远程端点。本地 HTTP 应绑定到 `127.0.0.1` 环回地址，
并根据明确的允许列表验证 Host 和 Origin，以缓解 DNS
重绑定。将 OAuth/CIMD 元数据获取视为 SSRF 边界，包括
重定向和 DNS 重新解析检查。

不要将传入的 Foundry 或 Graph 令牌转发给 MCP，也不要将 MCP 令牌
原样转发给下游资源。应获取单独授权的下游
凭据。如果充当 OAuth 代理，应在上游流程之前强制要求每个客户端取得用户同意；
已有的上游同意 Cookie 并不足够。

MCP 是无状态的：客户端元数据不等于身份。当应用程序在请求之间存储
状态时，应将访问权限绑定到经过验证的调用方，并在每次使用时重新检查
授权。阶段 5 的 [安全检查清单](../mcp-security/README.md)
会更详细地探讨句柄和多轮往返请求。

## 练习授权边界

使用 [受 OAuth 保护的 MCP 问候示例](../mcp-oauth2-demo/README.md) 了解元数据、
资源绑定令牌、签发方/受众强制验证以及现代工具调用。
其中的进程内授权服务器是本地的机器到机器测试装置，
**并非 Entra ID**, 也未实现浏览器 PKCE 或 CIMD。

此 [Foundry 桥接程序](../../../../05-AdvancedTopics/mcp-foundry-agent-integration/foundry_bridge.py)
使用 `DefaultAzureCredential` 来建立单独的云连接，并使用官方的现代 MCP 客户端启动本地子进程。其测试会模拟 Foundry，
并在无需凭据的情况下测试审批和清理边界。
。

本地练习不涵盖实时 Entra 登录、租户同意、外部
授权服务器发现或 Azure 部署。这些都需要
已配置的租户和资源。请在描述部署受 Entra ID
保护之前完成这些测试。

## 练习

记录预期的签发方、MCP 资源 URI/受众、委派范围或
应用程序角色、重定向 URI 和客户端类型。测试错误的签发方、错误的
受众、过期令牌、缺少范围、元数据变更和被拒绝的同意。
绝不要将真实令牌粘贴到源代码、笔记本、测试夹具或问题文本中。

如需进行本地检查，请重新查看 OAuth 示例的 `mvn clean verify` 命令。
其测试应以 `BUILD SUCCESS` 结束，并演示资源绑定的
授权，且无需 Entra 租户。如果本地检查失败，请先根据 Maven
错误和 OAuth 课程的故障排除步骤解决问题，再继续操作。

## 检查理解情况

来自你所在租户的有效令牌是否会自动授权所有 MCP 工具？
不会。服务器还必须验证预期受众，并检查每项操作所需的范围
或角色。本地练习不会验证实时 Entra 部署。
。

## 参考资料

- [MCP 授权](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)
- [MCP 安全最佳实践](https://modelcontextprotocol.io/docs/2026-07-28/tutorials/security/security_best_practices)
- [Microsoft 身份平台](https://learn.microsoft.com/entra/identity-platform/)
- [Foundry Entra 身份验证](https://learn.microsoft.com/azure/foundry/foundry-models/how-to/configure-entra-id)

## 接下来

**上一节:** [OAuth](../mcp-oauth2-demo/README.md) ·
**下一节:** [测试 MCP 实现](../../03-GettingStarted/08-testing/README.md),
然后进行部署。
重新查看 [Foundry 代理集成](../mcp-foundry-agent-integration/README.md)
（阶段 5）。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免责声明**：
本文件由 AI 翻译服务 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻译完成。尽管我们力求准确，但请注意，自动翻译可能包含错误或不准确之处。原始语言版文件应视为权威来源。对于重要信息，建议使用专业人工翻译。我们对因使用本翻译而产生的任何误解或误释不承担责任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->