# 谁签发了此令牌，它是为谁签发的？

> 本课程面向 [MCP 规范 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

每个访问令牌都回答两个问题：谁签发了它，以及它是为谁签发的。在
本实验中，你将并排运行三种为 MCP 服务器获取令牌的方式，
针对本地测试对象。然后读取每个令牌的签发者 (`iss`)、主体
(`sub`)和受众 (`aud`)，并观察服务器拒绝回答其中任一问题错误的令牌。
这两个问题回答错误的令牌。

想象一栋办公楼。 <strong>访客证</strong> 是用户委派：前台在访客登录后，为一位访客、一个楼层
打印一张证件。 **送货
车辆通行证** 是客户端凭据：它允许一辆车进入，但车上没有任何人
，因此无法打开任何人的办公室。 <strong>员工证</strong> 由总部
签发的是企业托管授权 (EMA)：总部为这名
员工背书，本地前台再把这封证明信换成楼层通行证。没人会
直接用总部的证明信开门。

本实验涵盖两个稳定版授权扩展、一项客户端发现元数据的方式变更，
以及防止令牌被滥用的检查：

- [企业托管授权](https://modelcontextprotocol.io/extensions/auth/enterprise-managed-authorization)
  (`io.modelcontextprotocol/enterprise-managed-authorization`，SEP-990，稳定版)
- [OAuth 客户端凭据](https://modelcontextprotocol.io/extensions/auth/oauth-client-credentials)
  (`io.modelcontextprotocol/oauth-client-credentials`，SEP-1046，稳定版)
- [授权服务器发现](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization/authorization-server-discovery)
  适用于带路径的签发者 (SEP-2351)
- [刷新令牌](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#refresh-tokens)
  授权服务器可能拒绝签发 (SEP-2207)
- 授权响应签发者检查
  ([RFC 9207](https://datatracker.ietf.org/doc/html/rfc9207))，以及按签发者保存的客户端
  凭据

> [!IMPORTANT]
> 这里的一切都是教学用测试对象。身份提供方、授权
> 服务器和 MCP 服务器都是 Python 对象，使用一次性
> ES256 密钥和固定时钟签署令牌。请求不会离开进程。不要将这些
> 测试对象复制到生产环境。请改用你的身份提供方和 MCP SDK。

## 学习目标

- 画出三种流程：使用授权码和 PKCE 的用户委派、
  机器到机器 (M2M) （使用客户端凭据扩展），以及 EMA
  将身份断言交换为访问令牌。
- 说出每种流程中每个令牌的签发者、主体和受众，并
  解释为什么 ID 令牌、ID-JAG 和访问令牌分别有三个
  不同的受众。
- 对比服务身份与通过企业
  身份提供方委派的用户 (IdP).
- 识别授权服务器未公布某个扩展的情况，并
  回退到核心流程或干净利落地失败。
- 按 MCP 要求的顺序，为带路径的签发者构建元数据 URL。
- 处理拒绝签发刷新令牌的授权服务器，
  而不请求更多访问权限。
- 区分三种签发者检查：元数据签发者、授权响应
  签发者和访问令牌签发者。
- 按授权服务器签发者保存客户端凭据，并按照
  建议的顺序注册。

## 先决条件

阅读 [MCP 安全](../../02-Security/README.md)中的 OAuth 章节。
[Entra ID 课程](../mcp-security-entra/README.md) 和
[OAuth 2.0 演示](../mcp-oauth2-demo/README.md) 展示了真实租户和 Spring
授权服务器。本实验不需要这两者。

| 语言 | 运行时 | 固定版本的 SDK | 说明 |
| --- | --- | --- | --- |
| Python | Python 3.13.17 | `mcp==2.3.0` | [Python 解决方案](solution/python/README.md) |
| TypeScript | Node.js 26.14.0 | 无；TypeScript `6.0.3` 用于构建 | [TypeScript 解决方案](solution/typescript/README.md) |
| HTTP | 任何 Markdown 查看器 | 无 | [文字记录](#run-the-lab) |

无需云资源、账户或网络访问。TypeScript
移植版使用相同的本地签发者运行核心契约。它不会重复
所有 Python 测试；请参阅其 README。

预计需要 60 至 90 分钟。

## 认识参与方

| 参与方 | 标识符 | 角色 |
| --- | --- | --- |
| 企业 IdP | `https://idp.example.com` | 为用户登录并签发 ID 令牌和 ID-JAG |
| MCP 授权服务器，租户 1 | `https://auth.example.com/tenant1` | 为两个 MCP 服务器签发访问令牌。其签发者带有路径。 |
| MCP 授权服务器，租户 2 | `https://auth.example.com/tenant2` | 仅在笔记服务器迁移时使用 |
| MCP 服务器 A | `https://mcp.example.com/notes` | 笔记工具： `list_my_notes`, `create_note`, `index_stats` |
| MCP 服务器 B | `https://mcp.example.com/reports` | 报告工具： `nightly_summary` |
| 用户 | `00u-alice` (财务), `00u-bob` (销售) | 企业策略允许财务人员读写，销售人员只读 |

客户端包括 `notes-desktop` (用户登录的桌面应用),
`notes-agent` (由企业 IdP 背书的 AI 代理)，以及两个
没有用户的服务： `notes-indexer` 和 `nightly-report-bot`.

## 获取访问令牌的三种方式

### 使用授权码和 PKCE 进行用户委派

这是 MCP 核心流程。Alice 使用桌面应用。应用将她的浏览器
转到 MCP 授权服务器，并附上 PKCE 挑战
([RFC 7636](https://datatracker.ietf.org/doc/html/rfc7636)) 以及一个 `resource`
参数 ([RFC 8707](https://datatracker.ietf.org/doc/html/rfc8707)) ，用于指定
MCP 服务器。返回的访问令牌与 Alice 相关，并且仅适用于该
服务器。

```mermaid
sequenceDiagram
    autonumber
    participant U as Alice in a browser
    participant C as notes-desktop
    participant AS as MCP authorization server<br/>https://auth.example.com/tenant1
    participant RS as MCP server<br/>https://mcp.example.com/notes
    C->>RS: tools/call list_my_notes, no token
    RS-->>C: 401 with resource_metadata URL
    C->>RS: GET protected resource metadata (RFC 9728)
    RS-->>C: authorization_servers, scopes_supported
    C->>AS: GET authorization server metadata (SEP-2351 order)
    C->>U: Open /authorize with code_challenge (S256)<br/>and resource=https://mcp.example.com/notes
    U->>AS: Sign in and consent
    AS-->>C: Redirect with code and iss=https://auth.example.com/tenant1
    Note over C: Check iss (RFC 9207) before<br/>sending the code anywhere
    C->>AS: POST /token with code, code_verifier, resource
    AS-->>C: Access token, sub 00u-alice, aud the notes server
    C->>RS: tools/call list_my_notes with Bearer token
    RS-->>C: 200, acting for 00u-alice via notes-desktop
```

当 `create_note` 返回 `403 insufficient_scope`时，应用会运行
[逐步提升授权流程](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#step-up-authorization-flow)
并请求此前所请求权限与挑战
中所指定权限的并集 (SEP-2350)。参见 [文字记录 01](transcripts/01-user-delegation.md).

### 使用客户端凭据扩展实现机器到机器授权

夜间作业没有用户。它通过签名的客户端
断言 ([RFC 7523](https://datatracker.ietf.org/doc/html/rfc7523)) 证明自身身份，
并使用 `client_credentials` 授权类型。没有浏览器，也没有同意页面。

```mermaid
sequenceDiagram
    autonumber
    participant B as nightly-report-bot
    participant AS as MCP authorization server<br/>https://auth.example.com/tenant1
    participant RS as MCP server<br/>https://mcp.example.com/reports
    B->>RS: tools/call nightly_summary, no token
    RS-->>B: 401 with resource_metadata URL
    B->>RS: GET protected resource metadata (RFC 9728)
    B->>AS: GET authorization server metadata (SEP-2351 order)
    AS-->>B: grant_types_supported includes client_credentials
    Note over B: Sign a client assertion<br/>iss and sub = nightly-report-bot<br/>aud = the authorization server issuer
    B->>AS: POST /token, grant_type=client_credentials<br/>client_assertion, resource, scope=reports:read
    AS-->>B: Access token, sub nightly-report-bot, no refresh token
    B->>RS: tools/call nightly_summary with Bearer token
    RS-->>B: 200, acting for nobody
```

参见 [文字记录 02](transcripts/02-client-credentials.md)。其中还展示了
`notes-indexer`另一个使用客户端密钥进行身份验证的服务。

### 企业托管授权

Alice 已通过公司的 IdP 登录 AI 代理，因此该代理
持有她的 ID 令牌。代理请求 IdP 将该 ID 令牌交换为
身份断言 JWT 授权许可 (ID-JAG) ，使用令牌交换
([RFC 8693](https://datatracker.ietf.org/doc/html/rfc8693))。然后代理将
ID-JAG 与 JWT 承载授权类型一同提交给 MCP 授权服务器。Alice 不会看到
同意页面；IdP 的策略决定代理可以执行哪些操作。

```mermaid
sequenceDiagram
    autonumber
    participant A as notes-agent
    participant IdP as Enterprise IdP<br/>https://idp.example.com
    participant AS as MCP authorization server<br/>https://auth.example.com/tenant1
    participant RS as MCP server<br/>https://mcp.example.com/notes
    Note over A,IdP: Alice signed in to the agent with SSO.<br/>The agent holds her ID token.
    A->>RS: tools/call list_my_notes, no token
    RS-->>A: 401 with resource_metadata URL
    A->>RS: GET protected resource metadata (RFC 9728)
    A->>AS: GET authorization server metadata (SEP-2351 order)
    AS-->>A: authorization_grant_profiles_supported includes id-jag
    A->>IdP: POST /token, token exchange (RFC 8693)<br/>subject_token = ID token<br/>audience = https://auth.example.com/tenant1<br/>resource = https://mcp.example.com/notes
    Note over IdP: Enterprise policy: may Alice use<br/>this agent with this server and scope?
    IdP-->>A: ID-JAG, typ oauth-id-jag+jwt
    A->>AS: POST /token, grant_type=jwt-bearer<br/>assertion = ID-JAG
    Note over AS: Check signature, iss, aud,<br/>client_id, resource, expiry
    AS-->>A: Access token, aud the notes server, no refresh token
    A->>RS: tools/call list_my_notes with Bearer token
    RS-->>A: 200, acting for 00u-alice via notes-agent
```

参见 [文字记录 03](transcripts/03-enterprise-managed-authorization.md)。其中的
最后一个请求将 ID-JAG 直接发送给 MCP 服务器，服务器会拒绝它。

## 读取每个令牌的签发者和受众

### ID-JAG 交换中的签发者和受众

三个令牌、两个签发者、三个受众。每个令牌只对
下一跳有效。标签是测试对象中的实际声明值，测试会
将它们与线上传输的令牌进行比较。

```mermaid
flowchart LR
    idp(["Enterprise IdP<br/>https://idp.example.com"])
    mas(["MCP authorization server<br/>https://auth.example.com/tenant1"])
    rs(["MCP server<br/>https://mcp.example.com/notes"])
    idt["ID token<br/>typ: jwt<br/>iss: https://idp.example.com<br/>sub: 00u-alice<br/>aud: notes-agent-sso"]
    jag["ID-JAG<br/>typ: oauth-id-jag+jwt<br/>iss: https://idp.example.com<br/>sub: 00u-alice<br/>aud: https://auth.example.com/tenant1<br/>resource: https://mcp.example.com/notes"]
    acc["Access token<br/>typ: at+jwt<br/>iss: https://auth.example.com/tenant1<br/>sub: 00u-alice<br/>aud: https://mcp.example.com/notes"]
    idp -->|"issues at SSO"| idt
    idt -->|"subject_token in token exchange at the IdP"| jag
    jag -->|"assertion in the JWT bearer grant"| mas
    mas -->|"issues"| acc
    acc -->|"Authorization: Bearer"| rs
    jag -.->|"sent directly: 401 invalid_token"| rs
```

- 该 **ID 令牌**'的受众是 SSO 客户端 (`notes-agent-sso`)。它证明
  Alice 已登录代理。它在其他任何地方都不能用。
- 该 **ID-JAG**'的受众是 MCP 授权服务器的签发者。EMA
  规范规定，令牌交换中的 `audience` "<strong>必须</strong> 是资源授权服务器的
  标识符，且 `resource`（若已设置）
  "<strong>必须</strong> 是 MCP 服务器的资源标识符”
  ([EMA 第 4 节](https://github.com/modelcontextprotocol/ext-auth/blob/main/specification/stable/enterprise-managed-authorization/2026-07-28/enterprise-managed-authorization.mdx)).
- 该 <strong>访问令牌</strong>'的受众是 MCP 服务器。授权服务器
  "<strong>必须</strong>" 将其限制为“由 ID-JAG 中的 `resource` 声明
  所标识的 MCP 服务器” (EMA 第 5.1 节).

MCP 服务器只接受来自其自身授权服务器的 `at+jwt` 令牌
([RFC 9068](https://datatracker.ietf.org/doc/html/rfc9068)) ，且受众为该服务器自身。这就是它绝不接受
ID-JAG 的原因，即使 Alice 是这两种令牌的主体。
即使 Alice 是两者的主体也是如此。

### 客户端凭据契约中的签发者和受众

在 M2M 中，客户端签发自己的断言，整个流程中没有用户。

```mermaid
flowchart LR
    bot(["Service client<br/>nightly-report-bot"])
    mas(["MCP authorization server<br/>https://auth.example.com/tenant1"])
    rs(["MCP server<br/>https://mcp.example.com/reports"])
    ca["Client assertion<br/>typ: client-authentication+jwt<br/>iss: nightly-report-bot<br/>sub: nightly-report-bot<br/>aud: https://auth.example.com/tenant1"]
    acc["Access token<br/>typ: at+jwt<br/>iss: https://auth.example.com/tenant1<br/>sub: nightly-report-bot<br/>aud: https://mcp.example.com/reports"]
    bot -->|"signs with its own key"| ca
    ca -->|"client_assertion in the client_credentials grant"| mas
    mas -->|"issues"| acc
    acc -->|"Authorization: Bearer"| rs
```

客户端凭据扩展规定，断言的 `iss` 和 `sub` 是
客户端 ID，而其 `aud` 是授权服务器的签发者标识符，“作为
唯一值”，而不是令牌端点 URL
([OAuth 客户端凭据](https://modelcontextprotocol.io/extensions/auth/oauth-client-credentials#jwt-bearer-assertions-recommended)).
测试对象会拒绝发给令牌端点的断言，也会
拒绝重放的断言。

### 本实验中的每个令牌

| 令牌 | 签发者 (`iss`) | 主体 (`sub`) | 受众 (`aud`) | 代表谁行事 | 由谁检查 |
| --- | --- | --- | --- | --- | --- |
| 用户委派访问令牌 | `https://auth.example.com/tenant1` | `00u-alice` | `https://mcp.example.com/notes` | Alice，通过 `notes-desktop` | MCP 服务器 A |
| 客户端断言 | `nightly-report-bot` | `nightly-report-bot` | `https://auth.example.com/tenant1` | 没有人。它证明客户端的身份。 | MCP 授权服务器 |
| 客户端凭据访问令牌 | `https://auth.example.com/tenant1` | `nightly-report-bot` | `https://mcp.example.com/reports` | 服务本身 | MCP 服务器 B |
| ID 令牌 | `https://idp.example.com` | `00u-alice` | `notes-agent-sso` | Alice，正在登录代理 | 代理 |
| ID-JAG | `https://idp.example.com` | `00u-alice` | `https://auth.example.com/tenant1` | Alice，通过 `notes-agent` | MCP 授权服务器 |
| EMA 访问令牌 | `https://auth.example.com/tenant1` | `00u-alice` | `https://mcp.example.com/notes` | Alice，通过 `notes-agent` | MCP 服务器 A |

发给服务器 B 的令牌在服务器 A 上会被拒绝；受众同时包含两个
服务器的令牌、来自租户 2 的令牌、将根签发者列为主体的令牌
`https://auth.example.com`以及过期令牌也一样。每个令牌都会被
`401 invalid_token`.

## 服务身份与用户委派

这两种扩展都跳过了浏览器，因此很容易混淆。区别在于
令牌代表谁。在这里， `notes-indexer` 使用客户端凭据，而
`notes-agent` 使用 EMA 访问同一个笔记服务器。

| 问题 | 客户端凭据 (服务身份) | 企业托管授权 (用户委派) |
| --- | --- | --- |
| 扩展 | `io.modelcontextprotocol/oauth-client-credentials` (稳定版) | `io.modelcontextprotocol/enterprise-managed-authorization` (稳定版) |
| 由谁发起 | 定时作业，没有用户参与 | Alice，通过她已登录的 AI 代理 |
| 由谁为调用方背书 | 客户端自身，使用密钥或签名断言 | 企业 IdP，使用关于 Alice 的 ID-JAG |
| MCP 授权服务器上的授权类型 | `client_credentials` | `urn:ietf:params:oauth:grant-type:jwt-bearer` |
| 浏览器重定向 | 无 | 无。代理不会访问 MCP 授权服务器的授权端点。 |
| 访问令牌 `sub` | `notes-indexer`，客户端 | `00u-alice`，用户 |
| 访问令牌 `client_id` | `notes-indexer` | `notes-agent` |
| 访问令牌 `aud` | `https://mcp.example.com/notes` | `https://mcp.example.com/notes` |
| 由谁限制范围 | 授权服务器对该客户端的许可 (`notes:read`) | IdP 对用户所属群组的策略，然后是授权服务器 |
| `list_my_notes` (代表用户行事) | 403 `user_delegation_required` | 200，代表 `00u-alice` |
| `index_stats` (服务工具) | 200，无用户：服务以自身身份行事 | 200，代表用户行事 `00u-alice` |
| 刷新令牌 | 无。使用相同凭据请求新令牌。 | 无。向 IdP 获取新的 ID-JAG。 |

客户端凭据令牌具有 `sub` 等于 `client_id`。笔记服务器
将其视为“无用户”，并拒绝调用代表用户行事的工具。这是本实验室中的服务器
策略，而不是扩展规定。由你的服务器决定服务可以调用哪些
工具。绝不要让一个碰巧与用户
subject 匹配的客户端 ID 以该用户身份行事；本实验室中的授权服务器会拒绝
注册这样的客户端。

通过 EMA，策略的运作方式相同。Bob 属于销售部门，因此 IdP 只向他提供
`notes:read` 。当 `create_note` 请求 `notes:write`时，代理会尝试提升权限，但 IdP 仍只允许读取，代理于是以
停止
`403 insufficient_scope` 而不是重试。

## 协商扩展；缺少扩展时回退

扩展为选择启用：“扩展为选择启用，默认情况下绝不会激活”
([EMA](https://modelcontextprotocol.io/extensions/auth/enterprise-managed-authorization)).
双方都会声明自己支持哪些内容：

- 客户端会在每个请求的
  `_meta["io.modelcontextprotocol/clientCapabilities"].extensions`中列出该扩展。
  交互记录会在每个 `tools/call`.
- 中都显示这一点。对于 EMA，客户端会检查 MCP 授权服务器的元数据，查找
  `urn:ietf:params:oauth:grant-profile:id-jag` 位于
  `authorization_grant_profiles_supported` (EMA 第 6 节)中的内容，以及 IdP 的
  元数据中的 `urn:ietf:params:oauth:token-type:id-jag` 。
  `identity_chaining_requested_token_types_supported`.
- 对于客户端凭据，授权服务器会在 `client_credentials`
  中列出 `grant_types_supported`。MCP 服务器也可以在
  其 `server/discover` 功能中公布该扩展；扩展规范称这是可选但
  建议的。

当一方不支持某个扩展时，“支持该扩展的一方需要
回退到核心协议行为，或者在该扩展为强制要求时以
适当的错误拒绝请求”
([优雅降级](https://modelcontextprotocol.io/extensions/overview#graceful-degradation)).
本实验室会测试这两种结果：

| 情况 | 客户端行为 | 是否授予访问权限 |
| --- | --- | --- |
| 授权服务器未公布 ID-JAG 配置文件，且代理有回退方案 | 使用核心授权码流程。它不会调用 IdP。 | 相同 `notes:read` 它原本会请求的内容 |
| 情况相同，但代理要求使用 EMA | 引发 `ExtensionUnavailable` ，且在发送任何令牌请求之前 | 无 |
| 授权服务器不支持 `client_credentials` | 引发 `ExtensionUnavailable`。不会发送凭据。 | 无 |
| MCP 服务器未公布客户端凭据扩展 | 仍然可用：由授权服务器元数据决定 | `reports:read` 仅 |

回退绝不意味着请求更多权限。回退客户端请求的是
MCP 服务器指定的范围，而不是扩展可能允许的任何范围。参见
[交互记录 04](transcripts/04-extension-not-advertised.md).

## 查找带路径的颁发者元数据

租户 1 的颁发者包含路径： `https://auth.example.com/tenant1`。有两种
方式可以将 `/.well-known/` 名称放入这样的 URL：

- <strong>路径插入</strong> 会将 well-known 名称放在主机和路径之间。
- <strong>路径追加</strong> 会将 well-known 名称添加到路径之后。

对于包含路径组件的颁发者 URL，“客户端 <strong>必须</strong> 按以下优先顺序
尝试端点”
([授权服务器发现](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization/authorization-server-discovery),
SEP-2351):

1. 使用路径插入的 OAuth 2.0 授权服务器元数据：
   `https://auth.example.com/.well-known/oauth-authorization-server/tenant1`
2. 使用路径插入的 OpenID Connect 发现：
   `https://auth.example.com/.well-known/openid-configuration/tenant1`
3. 使用路径追加的 OpenID Connect 发现：
   `https://auth.example.com/tenant1/.well-known/openid-configuration`

对于不带路径的颁发者（例如 IdP），客户端会先尝试
`/.well-known/oauth-authorization-server` 然后尝试
`/.well-known/openid-configuration` 根路径。

```python
def authorization_server_metadata_urls(issuer: str) -> list[str]:
    origin, path = _split_issuer(issuer)
    if not path:
        return [origin + OAUTH_SUFFIX, origin + OIDC_SUFFIX]
    return [
        origin + OAUTH_SUFFIX + path,
        origin + OIDC_SUFFIX + path,
        origin + path + OIDC_SUFFIX,
    ]
```

测试夹具可以在这三个 URL 中的任意一个提供租户 1 的元数据。它还会
在主机根路径提供一个冒牌元数据，其中颁发者为 `https://auth.example.com`
并提供一个 `notes:admin` 范围。客户端会在找到第一个 `200`后立即停止，绝不会
请求根 URL，并拒绝任何其 `issuer` 与查找的颁发者不完全一致的文档。规范指出，如果颁发者不同，
客户端
“ <strong>不得</strong> 使用该元数据”。MCP Python SDK 会构建相同的
列表，并有测试对两者进行比较。参见
[交互记录 05](transcripts/05-pathful-issuer-discovery.md)，其中前两个
URL 返回 `404`.

## 不要指望一定能获得刷新令牌

《 [刷新令牌规则](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#refresh-tokens)
(SEP-2207) 》赋予客户端的是许可，而非保证。客户端 "<strong>可以</strong> 在授权服务器将
`offline_access` 列入 `scope` 参数时添加该项”，前提是授权服务器在
中列出了它 `scopes_supported`；并且客户端 "<strong>不得</strong> 假定一定会
颁发刷新令牌；AS 保留自行决定的权利”。MCP 服务器 "<strong>不应</strong>" 在受保护资源元数据中列出
`offline_access` 。

租户 1 列出了 `offline_access` 和 `refresh_token` 授权，但在此
情景中，它选择不颁发刷新令牌。它授予 `notes:read` 并丢弃
`offline_access`.

```mermaid
flowchart TD
    ask["Request notes:read offline_access"] --> got{"Refresh token in the response?"}
    got -->|"No: granted notes:read only"| use["Use the access token until it expires"]
    use --> again["Authorize again with the same scopes"]
    got -->|"Yes"| refresh["Refresh with the same or fewer scopes"]
    again --> ok["Same access as before, never more"]
    refresh --> ok
```

客户端不会通过请求额外范围来重试，也不会发送它没有对应令牌的刷新
请求。访问令牌过期后，客户端会重新进行授权，
且请求的范围与首次请求时完全相同。参见
[交互记录 06](transcripts/06-refresh-token-declined.md).

本实验室的所有场景都遵循两条相关规则：

- 刷新绝不会扩大范围。若刷新请求要求的范围超过
  原始授权范围，则会收到 `invalid_scope`
  ([RFC 6749 第 6 节](https://datatracker.ietf.org/doc/html/rfc6749#section-6)),
  刷新令牌不能转用于其他资源，每个轮换后的刷新令牌
  只能使用一次。需要更多范围时，始终要再次请求用户授权。
- EMA 访问令牌不附带刷新令牌。授权服务器
  “不应为 ID-JAG 返回刷新令牌”，访问令牌过期时，客户端会获取新的
  ID-JAG
  ([ID-JAG 第 4.4.3 节](https://www.ietf.org/archive/id/draft-ietf-oauth-identity-assertion-authz-grant-04.html#section-4.4.3)).

## 检查三个不同的颁发者

“颁发者”会出现在三项独立检查中，每项检查都会阻止一种不同的
攻击：

| 检查项 | 比较对象 | 对照对象 | 规则 | 不匹配时的处理 |
| --- | --- | --- | --- | --- |
| 元数据颁发者 | `issuer` 元数据文档中的 | 构造 URL 时使用的颁发者 | [RFC 8414 第 3.3 节](https://datatracker.ietf.org/doc/html/rfc8414#section-3.3) | 不要使用该元数据 |
| 授权响应颁发者 | `iss` 应用重定向返回时响应中的 | 你将用户发送到的颁发者 | [RFC 9207 第 2.4 节](https://datatracker.ietf.org/doc/html/rfc9207#section-2.4) | 不要兑换授权码，也不要显示错误 |
| 访问令牌颁发者 | `iss` 令牌中的声明 | MCP 服务器自己的授权服务器 | [RFC 9068 第 4 节](https://datatracker.ietf.org/doc/html/rfc9068#section-4) | `401 invalid_token` |

第二项检查可以阻止混淆攻击：恶意授权服务器会
诱骗你的应用将另一个服务器的授权码发送给它。MCP 客户端 "<strong>必须</strong>
在向任何令牌端点传输授权码之前，应用 RFC9207 第 2.4 节中的验证”，
并采用简单的字符串比较，不进行大小写折叠或尾部斜杠规范化
。
([授权响应验证](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#authorization-response-validation)).

| `authorization_response_iss_parameter_supported` | `iss` 响应中 | 客户端操作 |
| --- | --- | --- |
| `true` | 存在 | 与记录的颁发者比较 |
| `true` | 缺失 | 拒绝该响应 |
| `false` 或缺失 | 存在 | 与记录的颁发者比较 |
| `false` 或缺失 | 缺失 | 继续 |

本实验室的测试会针对表格中的每一行运行 MCP Python SDK 的
`validate_authorization_response_iss`对应测试，并检查不匹配时客户端是否会停止
，且不会发出任何令牌请求。
[MCP 安全](../../02-Security/samples/cimd-dcr-auth/README.md) 中的 TypeScript 示例也有相同的
检查，位于
[`flow.test.ts`](../../../../02-Security/samples/cimd-dcr-auth/test/flow.test.ts):
“颁发者不匹配时，必须在令牌交换前停止”。

> [!WARNING]
> 令牌的 subject 无法说明是谁签发了它。ID-JAG 和访问令牌都与
> 有关。务必检查 `00u-alice`它们的 `iss`, `aud`，并 `typ`
> 一并检查；只信任你配置的颁发者。

## 每个授权服务器只注册一次

支持所有选项的客户端 "<strong>应</strong>" 按以下顺序注册
([客户端注册](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization/client-registration)):

1. 该授权服务器预注册的客户端信息。
2. 客户端 ID 元数据文档 (CIMD)，前提是授权服务器设置了
   `client_id_metadata_document_supported`.
3. 动态客户端注册 (DCR)；该机制已弃用，但为了
   向后兼容而保留。
4. 询问用户。

凭据属于签发它们的授权服务器。客户端
"<strong>必须</strong> 将这些凭据与签发它们的特定授权服务器关联起来，关联键为该授权服务器的
标识符”，并且 `issuer` 不得
"**重复使用来自其他授权服务器的客户端凭据”** 。
(同一页面，“授权服务器绑定”).

在 [交互记录 07](transcripts/07-client-registration.md)中，笔记服务器
从租户 1 切换到租户 2。三个桌面客户端持有 `notes-desktop`,
由租户 1 签发的凭据，因此没有客户端会将其发送给租户 2：

- CIMD 客户端使用其 HTTPS 客户端 ID；任何支持 CIMD 的授权服务器都可使用该 ID。它不会调用注册端点。
  。
- 省略 `application_type` 的 DCR 客户端会被拒绝，因为 OIDC
  将其视为 `web` ，而 `web` 应用不能使用环回重定向 URI。DCR
  客户端 "<strong>必须</strong> 指定合适的 `application_type`".
- 发送 `application_type: "native"` 的 DCR 客户端注册成功，并将
  新的客户端 ID 存储在租户 2 的颁发者名下。

DCR 也不能创建服务身份。本
实验室中的授权服务器只注册带有 `authorization_code` 和
`refresh_token` 授权的公共客户端，而 CIMD 文档不能自行授予
`client_credentials`.

## 发送服务器可检查的请求元数据

交互记录中的每个 MCP 请求都带有 `Mcp-Method` 和 `Mcp-Name`
标头，以及 JSON-RPC 请求体
([可流式 HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http)).
测试夹具 MCP 服务器会先检查令牌，然后对于标头与请求体
不一致的请求，会在运行任何工具之前返回 HTTP `400` 错误和 JSON-RPC 错误 `-32020`。
客户端也会在每个
请求中发送其协议版本和客户端信息，因为没有会话会记住这些信息。 `_meta` 在每个
请求中。

## 运行实验室

按照 [Python 解决方案](solution/python/README.md) 完成设置，然后运行
演示，使用 `solution/python`:

```powershell
python -W error demo.py
```

演示会运行八种场景并打印一份 JSON 报告。已提交的 HTTP
交互记录展示了线上相同的请求：

| 交互记录 | 关注内容 |
| --- | --- |
| [01 用户委派](transcripts/01-user-delegation.md) | PKCE， `resource`, `iss` 重定向时的参数，以及提升权限到 `notes:read notes:write` |
| [02 客户端凭据](transcripts/02-client-credentials.md) | 客户端断言， `sub` 等于 `client_id`, `403 user_delegation_required` |
| [03 企业托管授权](transcripts/03-enterprise-managed-authorization.md) | 令牌交换 `audience`、JWT bearer 授权类型，以及 MCP 服务器拒绝 ID-JAG |
| [04 未公布扩展](transcripts/04-extension-not-advertised.md) | 不请求 IdP，回退到授权码流程 |
| [05 带路径的颁发者发现](transcripts/05-pathful-issuer-discovery.md) | 两个 `404` 响应，然后在第三个 URL 获取元数据 |
| [06 刷新令牌被拒绝](transcripts/06-refresh-token-declined.md) | `offline_access` 请求的， `notes:read` 已授予的，重新授权 |
| [07 客户端注册](transcripts/07-client-registration.md) | CIMD、被拒绝的 DCR 请求，然后 `application_type` `native` |

### 预期输出

此处省略了部分报告：省略了一些键，并且每个显示的值
都与演示完全一致。测试会将此代码块与 `demo.py`.

```json
{
  "user_delegation": {
    "steps": ["authorize:pre-registered", "step-up", "authorize:pre-registered"],
    "granted_scopes": ["notes:read", "notes:write"],
    "create_note": {"status": 200, "acting_for": "00u-alice", "via_client": "notes-desktop"}
  },
  "client_credentials": {
    "reports_server_extensions": ["io.modelcontextprotocol/oauth-client-credentials"],
    "nightly_summary": {"status": 200, "acting_for": null, "via_client": "nightly-report-bot", "audience": "https://mcp.example.com/reports"},
    "list_my_notes": {"status": 403, "error": "user_delegation_required"},
    "refresh_tokens_issued": 0
  },
  "enterprise_managed": {
    "steps": ["token-exchange", "jwt-bearer"],
    "audiences": {
      "id_token": "notes-agent-sso",
      "id_jag": "https://auth.example.com/tenant1",
      "access_token": "https://mcp.example.com/notes"
    },
    "id_jag_presented_to_mcp_server": {"status": 401, "error": "invalid_token"},
    "refresh_tokens_issued": 0
  },
  "enterprise_policy": {
    "alice_scopes": ["notes:read", "notes:write"],
    "bob_create_note": {"status": 403, "error": "insufficient_scope"},
    "bob_scopes": ["notes:read"]
  },
  "extension_not_advertised": {
    "steps": ["fallback:authorization_code"],
    "fallback_steps": ["authorize:pre-registered"],
    "idp_requests": 0
  },
  "pathful_discovery": {
    "metadata_requests": [
      {"url": "https://auth.example.com/.well-known/oauth-authorization-server/tenant1", "status": 404},
      {"url": "https://auth.example.com/.well-known/openid-configuration/tenant1", "status": 404},
      {"url": "https://auth.example.com/tenant1/.well-known/openid-configuration", "status": 200}
    ],
    "root_decoy_requested": false
  },
  "refresh_declined": {
    "requested_scopes": ["notes:read offline_access", "notes:read offline_access"],
    "granted_scopes": ["notes:read", "notes:read"],
    "refresh_token_issued": false,
    "refresh_requests": 0,
    "steps": ["authorize:pre-registered", "reauthorize", "authorize:pre-registered"]
  },
  "client_registration": {
    "cimd": {"steps": ["authorize:cimd"], "client_id": "https://client.example.com/oauth/client-metadata.json"},
    "dcr_native": {"steps": ["authorize:dcr"]},
    "credentials_by_issuer": {
      "https://auth.example.com/tenant1": "notes-desktop (pre-registered)",
      "https://auth.example.com/tenant2": "tenant2-dcr-1 (dcr)"
    },
    "registration_requests": 2
  }
}
```

## 验证行为

从 `solution/python`运行：

```powershell
python -W error -m pytest -q
```

预期有 33 项测试通过。每项测试都会以一次审计结束，该审计会读取请求
日志，验证每个已签发或已接受的令牌，并将其与以下限制进行核对：
每个 MCP 服务器定义的范围、每项服务的限额，以及每个组的 IdP 策略。刷新也会根据
其所源自的授权进行检查。因此，不会有任何测试在某个流程悄悄
扩大访问权限时仍然通过；元测试还证明审计可以捕获每一种权限扩大情况。
并且元测试证明审计可以捕获每一种权限扩大情况。

| 验证项 | 测试 |
| --- | --- |
| ID-JAG 交换图中的签发者和受众与实际令牌相符 | `test_c1_id_jag_exchange_issuers_and_audiences` |
| 客户端凭据合约图中的签发者和受众与实际令牌相符 | `test_c1_client_credentials_contract_issuers_and_audiences` |
| 服务身份与用户委派对照表与测试夹具相符 | `test_c2_service_identity_versus_user_delegation_table` |
| 仅使用本地元数据，并禁用套接字 | `test_c3_all_metadata_comes_from_local_fixtures` |
| 带路径的签发者：按 SEP-2351 顺序先插入，再追加 | `test_c4_pathful_issuer_insertion_then_appending_order` |
| 授权服务器拒绝刷新令牌，客户端使用相同范围重新授权 | `test_c5_as_declines_refresh_token_client_reauthorizes_same_scope` |
| 使用 PKCE 的用户委派和 `resource` | `test_user_delegation_auth_code_pkce_resource_indicator` |
| 三个不同的受众，且 MCP 服务器绝不接受 ID-JAG | `test_c1_id_jag_exchange_issuers_and_audiences` |
| 拒绝受众错误的令牌 | `test_wrong_audience_token_rejected` |
| 未公布 EMA 时的回退 | `test_ema_not_advertised_falls_back_to_standard_user_delegation`, `test_ema_required_but_not_advertised_fails_cleanly` |
| 不支持客户端凭据 | `test_client_credentials_not_supported_fails_cleanly` |
| RFC 9207 `iss` 在令牌请求之前拒绝不匹配 | `test_rfc9207_iss_mismatch_rejected_before_token_request`, `test_rfc9207_decision_table_matches_sdk` |
| 三个签发者检查彼此独立 | `test_three_issuer_checks_are_distinct` |
| 刷新绝不会扩大范围 | `test_refresh_never_broadens_scope` |
| EMA 使用新的 ID-JAG 续期，而不是刷新令牌 | `test_ema_access_token_has_no_refresh_and_renews_with_new_id_jag` |
| 授权服务器会拒绝无效的 ID-JAG：错误的 `aud`, `resource`, `client_id`, `typ`、签名密钥错误、已过期、没有 subject，或范围超出 ID-JAG | `test_as_rejects_id_jag_claim_violations` |
| IdP 在令牌交换时应用组策略和受众规则 | `test_idp_enforces_policy_on_token_exchange` |
| 客户端凭据始终不超出每项服务的限额 | `test_client_credentials_limits`, `test_client_id_colliding_with_user_subject_is_refused` |
| 两个令牌端点都会以 HTTP 400 拒绝多种客户端身份验证方法 `invalid_request` | `test_token_endpoints_reject_multiple_client_authentication_methods` |
| `Mcp-Method` 和 `Mcp-Name` 必须与请求正文匹配 | `test_mcp_request_headers_must_match_body` |
| 按签发者索引的凭据 | `test_credentials_keyed_by_issuer_after_server_moves` |
| 注册顺序、CIMD 和 DCR `application_type` | `test_registration_priority_pre_registered_then_cimd_then_dcr`, `test_cimd_client_id_is_portable_and_preferred_over_dcr`, `test_dcr_application_type_native_for_loopback_redirect`, `test_dcr_cannot_register_a_service_identity` |
| MCP Python SDK 提供程序可与测试夹具配合使用 | `test_sdk_client_credentials_provider_with_secret`, `test_sdk_private_key_jwt_provider`, `test_sdk_identity_assertion_provider`, `test_fixture_token_verifier_matches_sdk_protocol` |
| 审计可以捕获权限扩大 | `test_audit_detects_each_kind_of_broadening` |
| 对话记录和本 README 与测试夹具相符 | `test_transcripts_match_fixtures`, `test_readme_matches_fixtures` |

此 [TypeScript 移植版](solution/typescript/README.md) 使用
相同的审计运行测试。从 `solution/typescript`运行 `npm ci`, `npm run build`，以及
`npm test`。它们涵盖三个受众、受众错误时的拒绝、
回退及其明确失败、RFC 9207 `iss` 不匹配、被拒绝的
刷新令牌、带路径的发现，以及按签发者索引的凭据。

## 使用真实租户试用

若要在真实身份提供方上重现此实验，请先检查其已发布的
元数据。查找 `authorization_grant_profiles_supported` MCP 上的
授权服务器，以及 IdP 上的 `identity_chaining_requested_token_types_supported`
。如果任一项缺失，则该提供方不支持 EMA，客户端应像对话记录 04 中那样
回退。然后将解码后的令牌与
中的表格进行比较 [实验中的每个令牌](#every-token-in-the-lab).

> [!NOTE]
> 本实验尚未在 Microsoft Entra ID、Okta 或任何其他
> 托管 IdP 上运行。某个提供方是否会签发 ID-JAG，以及其中包含哪些声明，
> <strong>尚未验证</strong> 。 [Entra ID 课程](../mcp-security-entra/README.md)
> 展示了使用真实租户配置用户委派的可行方案。

## 本实验未验证的内容

这些内容不在测试运行范围内，且都标记为 <strong>尚未验证</strong>:

- 真实身份提供方的行为，包括 Microsoft Entra ID 和 Okta。
- 真实网络通信和 TLS。所有请求都是进程内的函数调用。
- Python 实验中 TypeScript 移植版未重复的部分，例如
  SDK 提供程序测试以及 CIMD 和 DCR 注册。README 中列出了这些内容。
- 对此 README 进行 Markdown lint 检查并渲染 Mermaid。
- 完整的 MCP 服务器一致性。测试夹具服务器只响应 `tools/call` 。
  其 capabilities 对象是 `server/discover` 结果可能包含的对象，
  但它不提供 `server/discover` 方法。
- 将 SAML 断言或 IdP 刷新令牌用作令牌交换主体。
- 生产环境密钥管理。测试夹具会在启动时生成一次性密钥。

## 与其他课程的关系

- [MCP 安全](../../02-Security/README.md) 介绍 MCP 的 OAuth，并提供
  TypeScript CIMD 和 DCR 示例。
- [Entra ID](../mcp-security-entra/README.md) 会为用户委派签发通用的 Entra 访问
  令牌，但未展示 ID-JAG 交换。
- [OAuth 2.0 演示](../mcp-oauth2-demo/README.md) 运行一个 Spring 授权
  服务器，其中包含 `client_credentials`。它早于客户端凭据
  扩展的合约，例如客户端断言受众。

## 来源溯源

于 2026-12-03 根据以下已发布页面进行核查。两个授权
扩展均标记为 <strong>稳定</strong> ，见
[扩展概览](https://modelcontextprotocol.io/extensions/overview).

### 规范性来源

| 主题 | 来源 | 状态 |
| --- | --- | --- |
| EMA：令牌交换 `audience` 和 `resource` (必须)，访问令牌受众 (必须)，通过以下内容进行发现： `authorization_grant_profiles_supported` | [EMA 概览](https://modelcontextprotocol.io/extensions/auth/enterprise-managed-authorization), [EMA 规范 2026-07-28](https://github.com/modelcontextprotocol/ext-auth/blob/main/specification/stable/enterprise-managed-authorization/2026-07-28/enterprise-managed-authorization.mdx) 第 4、5.1、6 节 | SEP-990，稳定 |
| ID-JAG 格式， `typ` `oauth-id-jag+jwt`不得使用刷新令牌 (不应)，IdP 元数据 | [draft-ietf-oauth-identity-assertion-authz-grant-04](https://www.ietf.org/archive/id/draft-ietf-oauth-identity-assertion-authz-grant-04.html) 第 4.4.1、4.4.3、7 节 | IETF 互联网草案 |
| 客户端凭据：断言 `iss`, `sub`，以及 `aud` (仅签发者)，客户端能力见 `_meta`，服务器可选择公布 | [OAuth 客户端凭据](https://modelcontextprotocol.io/extensions/auth/oauth-client-credentials), [规范 2026-07-28](https://github.com/modelcontextprotocol/ext-auth/blob/main/specification/stable/oauth-client-credentials/2026-07-28/oauth-client-credentials.mdx) | SEP-1046，稳定 |
| 扩展需选择启用；不支持时应回退或拒绝 | [扩展概览](https://modelcontextprotocol.io/extensions/overview#graceful-degradation) | 当前 |
| 带路径的签发者发现顺序 (必须)，元数据中的签发者必须精确匹配 (必须) | [授权服务器发现](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization/authorization-server-discovery) | SEP-2351，2026-07-28 |
| `offline_access` (可以)，不得假定存在刷新令牌 (不得)，不在资源元数据中 (不应) | [刷新令牌](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#refresh-tokens) | SEP-2207，2026-07-28 |
| 逐步提升权限时请求范围的并集 | [逐步提升权限授权流程](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#step-up-authorization-flow) | SEP-2350，2026-07-28 |
| 授权响应 `iss` 验证 (必须)，不得进行规范化 (不得) | [授权响应验证](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#authorization-response-validation), [RFC 9207](https://datatracker.ietf.org/doc/html/rfc9207#section-2.4) | 2026-07-28 |
| 注册顺序 (应), `application_type` (必须)，凭据按签发者索引 (必须) | [客户端注册](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization/client-registration) | 2026-07-28；DCR 已弃用 |
| 刷新不得扩大范围 | [RFC 6749 第 6 节](https://datatracker.ietf.org/doc/html/rfc6749#section-6) | RFC |
| 元数据 URL 与签发者匹配 | [RFC 8414](https://datatracker.ietf.org/doc/html/rfc8414) 第 3.1 和 3.3 节 | RFC |
| 访问令牌 `typ` `at+jwt` 和 `iss` 和 `aud` 检查 | [RFC 9068](https://datatracker.ietf.org/doc/html/rfc9068) 第 4 节 | RFC |
| 令牌交换、JWT bearer 授权类型和客户端断言、PKCE、资源指示符、受保护资源元数据 | [RFC 8693](https://datatracker.ietf.org/doc/html/rfc8693), [RFC 7523](https://datatracker.ietf.org/doc/html/rfc7523), [RFC 7636](https://datatracker.ietf.org/doc/html/rfc7636), [RFC 8707](https://datatracker.ietf.org/doc/html/rfc8707), [RFC 9728](https://datatracker.ietf.org/doc/html/rfc9728) | RFC |

### 实验实践，而非规范

- 该 `user_delegation_required` 错误，以及服务令牌无法
  调用用户工具的规则，属于本实验的服务器策略。
- IdP 的组策略、每项服务的范围限额，以及
  授权服务器选择丢弃 `offline_access` 都属于测试夹具设置。
- 刷新令牌被拒绝后使用相同范围重新授权，是一种安全
  实践，依据是上述“不得”要求。规范并未
  规定客户端接下来应采取什么措施。
- 拒绝与用户 subject 匹配的客户端 ID、拒绝重放的
  断言，以及将断言有效期限制为 300 秒，都是安全强化
  方面的选择。
- `X-Fixture-User` 用于模拟浏览器会话。真实授权服务器
  会使用 Cookie 和登录页面。

返回 [高级主题](../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免责声明**：
本文件由 AI 翻译服务 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻译完成。尽管我们力求准确，但请注意，自动翻译可能包含错误或不准确之处。原始语言版文件应视为权威来源。对于重要信息，建议使用专业人工翻译。我们对因使用本翻译而产生的任何误解或误释不承担责任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->