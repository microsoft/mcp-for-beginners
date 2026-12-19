# CIMD 授权示例

本课程针对 [MCP 规范 2026-07-28][mcp-spec].

[mcp-spec]: https://modelcontextprotocol.io/specification/2026-07-28/

**可选进阶实验。预计耗时:** 60–120 分钟，不包括环境设置、
下载、提供方配置和云资源配置。请先完成
[安全课程](../../README.md), [简单身份验证](../../../03-GettingStarted/11-simple-auth/README.md),
和 [OAuth 课程](../../../05-AdvancedTopics/mcp-oauth2-demo/README.md) 。
本实验需要兼容的外部授权提供方和公共
HTTPS 端点；本地测试则不需要。
这些 [进阶术语](../../README.md#terms-for-the-advanced-references)
介绍 JWT、PKCE 及相关授权概念。

此 TypeScript 示例比较 OAuth 客户端在访问受保护的 MCP 服务器之前获取身份
的两种方式：

- **客户端 ID 元数据文档 (CIMD)** 使用稳定的 HTTPS URL 作为
  `client_id`。这是客户端和授权
  服务器之间不存在既有关系时的首选机制。
- **动态客户端注册 (DCR)** 请求授权服务器生成
  一个不透明的客户端 ID。MCP `2026-07-28` 仅为向后兼容而保留
  DCR。

该示例使用稳定版 MCP TypeScript SDK v2 和无状态
MCP `2026-07-28` 请求模型。它面向外部 OAuth 2.1/OpenID
Connect 授权服务器，例如 Auth0。MCP 服务器是资源
服务器：它会验证访问令牌，但不会对用户进行身份验证，也不会签发
令牌。

**目标:** [MCP `2026-07-28`](https://modelcontextprotocol.io/specification/2026-07-28/),
TypeScript 服务器/客户端/核心 **2.4.0**, Node 适配器 **2.1.2**, 和 Express
适配器 **2.0.2**. 服务器会拒绝旧版流量；测试客户端会固定使用
版本，而不是启用自动旧版回退。请遵循
[授权要求](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)
和 [安全最佳实践](https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices).

## 学习目标

完成此示例后，你将能够：

- 说明为什么新 MCP 客户端优先采用 CIMD，而不是 DCR。
- 为公共原生客户端发布有效的 CIMD 文档。
- 配置 MCP 资源服务器以进行 OAuth 发现和 JWT 验证。
- 使用同一个 MCP 服务器和授权服务器测试 CIMD 与 DCR。
- 在 MCP 工具中强制执行 OAuth 范围。
- 识别客户端、资源服务器和授权服务器各自承担的职责。
  服务器。

## 架构

```mermaid
flowchart LR
    Client[MCP Inspector or client]
    CIMD[HTTPS client metadata document]
    AS[OAuth authorization server]
    MCP[MCP resource server]

    Client -->|CIMD: URL client_id| AS
    AS -->|fetch and validate| CIMD
    Client -->|DCR fallback: POST registration_endpoint| AS
    AS -->|access token| Client
    Client -->|Bearer token and MCP request| MCP
    MCP -->|discover keys and validate token| AS
```

授权服务器会选择并验证注册机制。
MCP 服务器只会看到最终经过验证的 `client_id` 声明。带路径的 HTTPS URL
具有 CIMD 标识符的形式；但这并不能证明提供方
验证过元数据文档。不透明 ID 并不足以证明使用了 DCR，因为
预注册客户端也可以使用不透明 ID；可选的
`DCR_CLIENT_ID_PREFIX` 设置用于提供特定于提供方的演示提示。

## 注册优先级

支持所有机制的 MCP 客户端应按以下顺序使用：

1. 如果已有预注册的客户端信息，则使用该信息。
2. 当授权服务器公布
   `client_id_metadata_document_supported: true`.
3. 时使用 CIMD。
   `registration_endpoint`.
4. 仅当服务器公布
   时才将 DCR 用作回退选项。

## 如果上述方式都不可用，请向用户索取预注册的客户端信息。

```text
src/
  config.ts          Environment validation
  app.ts             Protected HTTP application and modern-only handler
  dcr.ts             DCR compatibility request
  mcp.ts             MCP tools and scope checks
  oauth.ts           Authorization metadata and JWT verification
  register-dcr.ts    DCR command-line helper
  registration.ts    CIMD document and mechanism classification
  server.ts          Express, OAuth discovery, and MCP endpoint
test/
  dcr.test.ts
  oauth.test.ts
  registration.test.ts
  server.test.ts
  flow.test.ts       Local authorization-code/PKCE exchange through the SDK
  fixture.ts         Isolated test issuer, keys, and resource server
  inspector.test.ts  Optional real Inspector CLI integration
```

## 项目布局

- Node.js **26.14.0 LTS** 或更高版本。脚本使用 `--env-file` 和 `--import`.
- OAuth 2.1/OpenID Connect 授权服务器，并且该服务器支持：
  - 使用 S256 PKCE 的授权码流程。
  - OAuth 受保护资源元数据和资源指示符。
  - JWT 访问令牌和 JWKS 端点。
  - CIMD，以及用于比较旧版回退方式的 DCR（可选）。
- MCP Inspector **2.18.0** 或其他明确支持现代 MCP 的 `2026-07-28` 客户端。
- 用于 CIMD 文档的公共 HTTPS URL。开发隧道适用于
  本实验；生产环境请使用稳定的域名。

## 安装和测试

在仓库根目录中，进入示例目录：

```bash
cd 02-Security/samples/cimd-dcr-auth
```

在 PowerShell 中，请改用 `cd 02-Security\samples\cimd-dcr-auth` 。然后运行：

```bash
npm ci
npm run build
npm test
```

测试使用临时本地签名密钥、环回测试颁发者，以及与
相同的 HTTP 应用和 JWT 验证器 `npm start`。它们不需要
授权服务器帐户。成功运行后，不会有测试失败。
测试涵盖：

- CIMD 文档格式和 URL 限制。
- 对 URL 和不透明客户端 ID 进行准确分类。
- DCR 请求和响应处理。
- 拒绝不安全的非环回 DCR 端点。
- JWT 签名、颁发者、受众、过期时间、客户端 ID 和范围验证。
- 通过真实 HTTP 进行发现和调用这两个工具，不使用握手或会话标头。
- `resultType`、私有缓存提示、必需的 HTTP 标头，以及 `-32022` 错误。
- 主机/来源检查、Bearer 解析、令牌拒绝，以及 HTTP `403` 范围升级。
- 使用 RFC 8707 `resource` 以及按颁发者索引的
  凭据，通过官方 SDK 客户端进行 S256 授权码交换。测试夹具模拟用户授权；
  这不是交互式浏览器或真实提供方登录测试。
- 代码交换前进行 RFC 9207 检查，包括检查是否存在 `iss` 但未
  公布，以及在已公布支持时是否缺少 `iss` 。
- 选择其他授权服务器后进行新注册。

测试夹具不会获取公共 CIMD URL，也不会实现生产级
授权服务器。公共 HTTPS 文档托管以及提供方的授权同意、
CIMD 验证、刷新令牌策略和控制面板配置仍需
手动验证。

### Inspector 集成

将 `INSPECTOR_CLI` 设置为已安装或从源码构建的 Inspector
2.18.0 CLI 入口点的绝对路径，然后运行：

```powershell
$env:INSPECTOR_CLI = "C:\path\to\inspector\clients\cli\build\index.js"
npm run test:inspector
```

此操作会启动隔离的环回服务，运行实际的 Inspector，并使用
`--transport http --protocol-era modern --connect-timeout 15000`列出
工具，使用经过验证的测试 JWT 调用两个工具，然后关闭所有服务。
它不会使用已保存的 OAuth 状态。

## 配置授权服务器

各提供方的具体控件名称可能不同。请配置以下功能：

1. 创建一个 API 或资源服务器，其标识符必须与 MCP
   URL 完全一致，包括 `/mcp`，例如 `http://127.0.0.1:3001/mcp`.
2. 使用 RS256 访问令牌，并包含 `client_id` 或 `azp` 声明。
3. 添加 `tool:greet` 权限或范围。
4. 为公共原生客户端启用使用 S256 PKCE 的授权码流程。
5. 启用客户端 ID 元数据文档。
6. 仅用于比较时，启用动态客户端注册。
7. 确保授权服务器元数据公布：
   - `issuer`
   - `authorization_endpoint`
   - `token_endpoint`
   - `jwks_uri`
   - `client_id_metadata_document_supported: true`
   - `registration_endpoint` 启用 DCR 时
   - `code_challenge_methods_supported: ["S256"]`
   - `authorization_response_iss_parameter_supported: true` 响应包含 RFC 9207
     时 `iss`

### Auth0 示例

对于 Auth0，请启用客户端 ID 元数据文档注册、OIDC 动态
应用程序注册和资源参数兼容性。创建一个 API，
其标识符必须是准确的 MCP URL，并添加 `tool:greet` 权限。
允许测试用户和第三方客户端请求该权限。

提供方控制面板和功能可用性会随时间变化。请在实验之外使用这些设置之前，查阅
提供方文档。

## 配置示例

从示例创建 `.env` ：

```powershell
Copy-Item .env.example .env
```

在兼容 bash 的 shell 中：

```bash
cp .env.example .env
```

设置以下值：

```dotenv
MCP_SERVER_URL=http://127.0.0.1:3001/mcp
AUTHORIZATION_SERVER_ISSUER=https://your-tenant.example.com/
AUTHORIZATION_SERVER_METADATA_URL=https://your-tenant.example.com/.well-known/openid-configuration
CLIENT_METADATA_URL=https://your-public-host.example.com/client-metadata.json
OAUTH_REDIRECT_URIS=http://127.0.0.1:6274/oauth/callback
DCR_CLIENT_ID_PREFIX=tpc_
```

重要细节：

- `AUTHORIZATION_SERVER_ISSUER` 必须与 `issuer` 已发现的
  授权服务器元数据完全一致，包括任何末尾斜杠。
- `MCP_SERVER_URL` 必须与访问令牌受众匹配。
- `CLIENT_METADATA_URL` 必须使用 HTTPS、包含非根路径，并且必须是
  用于提供元数据路由的公共 URL。不接受查询字符串和片段，
  因此路由和 `client_id` 会保持一致。
- `OAUTH_REDIRECT_URIS` 是以逗号分隔的允许列表。默认值是 MCP
  Inspector 环回回调地址。
- `DCR_CLIENT_ID_PREFIX` 是可选项，且特定于提供方。如果
  你的提供方没有可靠的 DCR 前缀，请留空。

## 发布 CIMD 文档

启动隧道，将其公共 HTTPS 来源转发到 `127.0.0.1:3001`.
将 `CLIENT_METADATA_URL` 设置为该来源加上 `/client-metadata.json`，然后运行：

```bash
npm run build
npm start
```

验证这两个发现文档：

```bash
curl http://127.0.0.1:3001/health
curl http://127.0.0.1:3001/client-metadata.json
curl http://127.0.0.1:3001/.well-known/oauth-protected-resource/mcp
```

健康检查端点会返回 `{"status":"ok"}`；元数据端点会返回
JSON。检查客户端元数据中的 `client_id` 以及受保护资源元数据中的资源标识符
是否与配置的 URL 一致。

公共 HTTPS 元数据 URL 返回的 `client_id` 必须与该 URL 逐字节完全一致。授权服务器必须先验证文档和
其中的重定向 URI，然后才能签发令牌。
。

> [!NOTE]
> 为简化实验，本示例在一个进程中托管客户端文档和 MCP 资源服务器。
> 在生产环境中，MCP 客户端会独立于资源服务器拥有并托管自己的 CIMD
> 文档。

## 比较 CIMD 与 DCR

启动 MCP Inspector：

```bash
npx @modelcontextprotocol/inspector@2.18.0
```

使用 Streamable HTTP 并连接到 `http://127.0.0.1:3001/mcp`.
使用 Inspector 2.18.0 的 <strong>现代</strong> 协议模式；不要选择自动
旧版回退。如果注册表尚未发布 2.18.0，请使用
[官方发布源](https://github.com/modelcontextprotocol/inspector/releases/tag/2.18.0)
，而不要换用较旧的 Inspector。

### CIMD (首选)

1. 输入公共 `CLIENT_METADATA_URL` 作为 OAuth 客户端 ID。
2. 请求 `tool:greet` 以及提供方要求的任何身份范围。
3. 完成登录和授权同意。
4. 调用 `registration-info`。它会报告 `mechanism: "cimd"`.
5. 调用 `greet` 并传入 `{"name":"Ada"}`。使用 `tool:greet`时，其文本结果为
   `Hello, Ada.` 。如果没有此范围，服务器会对请求发出质询。

### DCR (兼容性回退)

1. 清除 Inspector 已保存的 OAuth 状态。
2. 将 OAuth 客户端 ID 留空，以便 Inspector 使用已公布的
   `registration_endpoint`.
3. 完成登录和授权同意。
4. 调用 `registration-info`.
5. 如果 `DCR_CLIENT_ID_PREFIX` 与提供方生成的 ID
   匹配，该工具会报告 `mechanism: "dcr"`；否则会正确报告
   `opaque-client-id`.

。

```bash
npm run build
npm run register:dcr
```

你也可以直接演示注册请求：
此辅助程序会打印返回的客户端 ID，但绝不会打印客户端密钥。

## 请将返回的任何密钥视为敏感信息，并将其存储在适当的密钥存储中。

- **故障排除:** 缺少环境变量 `.env` 检查 `.env.example` 是否与
  一致，然后重启服务器。请求帮助时，请勿分享令牌或密钥。
- **颁发者或受众不匹配:** 将配置的颁发者与提供方元数据进行精确比对，
  包括末尾斜杠。令牌受众
  必须与 `MCP_SERVER_URL`完全一致，包括 `/mcp`.
- **范围不足:** 向提供方请求 `tool:greet` ，并获取
  新令牌，然后再调用 `greet`.
- **。:** 未获取 CIMD
  请确认公共 HTTPS 元数据 URL 可供提供方访问，且与其返回的 `client_id`.
  完全一致。提供方支持情况和授权同意设置各不相同。
- **Inspector 软件包不可用:** 请使用上文链接的官方源码发布版本
  ；本地测试套件不需要 Inspector。

完成后，按 Ctrl+C 停止服务器，并关闭开发隧道。

## 工具

| 工具 | 所需范围 | 用途 |
| --- | --- | --- |
| `registration-info` | 已验证的客户端 | 报告客户端 ID 类型 |
| `greet` | `tool:greet` | 演示按工具进行授权 |

## 安全说明

- 通过授权服务器的 JWKS 端点验证 JWT 签名。
- 要求颁发者和受众完全匹配。
- 要求包含过期时间和客户端 ID 声明。
- 绝不接受为其他资源签发的令牌。
- 绝不将 MCP 令牌传递给下游 API。
- 将 DCR 凭据绑定到创建它们的颁发者。
- 按颁发者对令牌和注册信息进行索引；更改
  授权服务器时重新注册。交换代码之前，请将任何已提供的
  `iss` 与重定向之前记录的颁发者进行精确比对，即使该信息未
  公布也一样。如果缺少 `iss` 且元数据已公布支持，则予以拒绝。
- 使用精确匹配验证 CIMD 重定向 URI。
- 授权服务器获取 CIMD URL 时应用 SSRF 控制措施。
- 对 OAuth 的已解析地址和重定向策略/CIMD 获取进行限制
  响应大小/超时，并限制网络出口。本地实验会检查
  已配置的端点方案和颁发者身份，而不是通用的 SSRF
  任意公共元数据策略。
- 对于环回地址以外的授权和元数据端点，请使用 HTTPS
  进行开发。
- 除非提供商说明了可靠的标识符约定，否则不要根据不透明的客户端 ID 推断 DCR
  。

## 当前线路行为

每个请求都会携带保留的协议版本、客户端信息和能力
在 `_meta`中。HTTP 还要求 `MCP-Protocol-Version`, `Mcp-Method`,
以及 `Mcp-Name` 用于 `tools/call`。SDK 会提供并验证这些字段。
使用 `server/discover`而不是 `initialize`；GET 和 DELETE 返回 `405`.
服务器会验证 `Host` 以及任何已提供的 `Origin`，验证每个 JWT，并在需要时
使用 `greet` 发起质询 `403 insufficient_scope` ，然后再调用。
`registration-info` 即使已验证的令牌缺少 `tool:greet`.

SDK 会发送 `resultType: "complete"` ，并将可缓存的发现/列表
结果默认设为 `ttlMs: 0`, `cacheScope: "private"`。此示例仅公布工具
：未实现资源、提示、订阅或 MRTR 交互。
有关 MRTR 的显式状态句柄、文件系统隔离和逐请求日志记录
指南，请参阅 [模块检查清单](../../README.md#secure-the-current-request-model).

### 旧版说明

[Roots、Sampling、Logging 和 DCR 已弃用，但尚未移除](https://modelcontextprotocol.io/specification/2026-07-28/deprecated).
可选的 DCR 辅助程序会比较注册机制；它不会启用
旧版 MCP 协议服务。新客户端应优先使用 CIMD 或预注册。

## 参考资料

- [MCP 授权规范](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)
- [MCP 客户端注册](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization/client-registration)
- [MCP 安全最佳实践](https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices)
- [MCP TypeScript SDK v2 授权指南](https://ts.sdk.modelcontextprotocol.io/v2/serving/authorization)
- [OAuth 动态客户端注册 (RFC 7591)](https://datatracker.ietf.org/doc/html/rfc7591)
- [OAuth 客户端 ID 元数据文档草案](https://datatracker.ietf.org/doc/html/draft-ietf-oauth-client-id-metadata-document-00)

## 致谢

这种并排讲解的教学方式受到了
[Sambego/auth0-xmcp-cimd](https://github.com/Sambego/auth0-xmcp-cimd)的启发。本
示例是为本课程编写的原创实现，不依赖特定提供商，并使用官方
MCP TypeScript SDK v2 构建。

## 你学到了什么

本地服务器会在每个请求上验证令牌，并要求 `tool:greet`
用于 `greet`。CIMD 和 DCR 是识别或注册客户端的方式；它们都不能
取代资源服务器对令牌的验证或授权。

## 继续探索

**上一节:** [安全课程](../../README.md) 和
[OAuth 课程](../../../05-AdvancedTopics/mcp-oauth2-demo/README.md).
**下一节:** [Microsoft Entra 安全](../../../05-AdvancedTopics/mcp-security-entra/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免责声明**：
本文件由 AI 翻译服务 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻译完成。尽管我们力求准确，但请注意，自动翻译可能包含错误或不准确之处。原始语言版文件应视为权威来源。对于重要信息，建议使用专业人工翻译。我们对因使用本翻译而产生的任何误解或误释不承担责任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->