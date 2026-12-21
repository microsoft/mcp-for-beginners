# 受 OAuth 保护的 MCP 问候示例

本课程面向 [MCP 规范 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
使用 Java 25 LTS (Temurin 25.0.5.1+2)、Maven 3.9.16、Spring AI 2.1.0，
以及 MCP Java SDK 2.2.0。可在 [pom.xml](../../../../05-AdvancedTopics/mcp-oauth2-demo/pom.xml).

**阶段 3 · 中级 · 预计 60–120 分钟**, 不包括环境设置、
下载和云资源配置。请先完成 [模块 02 安全](../../02-Security/README.md)
和 [简单身份验证](../../03-GettingStarted/11-simple-auth/README.md).

OAuth 允许客户端获取访问令牌，以访问受保护的资源。此处的
资源是 MCP 端点，令牌的受众标识该
端点。此示例使用客户端凭据授权，适用于代表自身行事的程序；
它不会演示用户登录。
访问令牌是一个 JSON Web Token (JWT)：一组经过签名的声明，包括
其颁发者、预期受众和权限。作用域用于标明客户端
请求的权限。

令牌 <strong>颁发者</strong> 是颁发令牌的授权服务器。
<strong>持有者令牌</strong> 由客户端出示，用于访问其预期资源，
因此请妥善保密。受保护资源元数据会告知客户端受保护的
资源以及授权服务器的位置。

> [!WARNING]
> 这是用于学习的本地机器对机器示例，并非生产级身份
> 提供程序。客户端和令牌存储在内存中，签名密钥会在
> 启动时更改。切勿部署共享的或纳入源代码管理的客户端密钥。

## 你将学到什么

- 使用 OAuth 客户端凭据授权颁发访问令牌。
- 使用 RFC 9728 发现受保护资源元数据。
- 使用 RFC 8707 的 `resource` 参数，为 MCP 资源请求令牌。
- 验证 MCP 请求中的 JWT 颁发者、受众和 `mcp.access` 作用域。
- 使用官方 SDK 和持有者身份验证调用真实的 MCP 工具。

该 `hello` MCP 工具位于 `/mcp`。这里没有会话或启动
握手。SDK 会为每个请求提供元数据和 HTTP 标头。

## 环境设置

在 `05-AdvancedTopics\mcp-oauth2-demo`中打开 PowerShell。将
`OAUTH_CLIENT_SECRET` 设为唯一的本地值，并避免将其写入源代码
文件或 Shell 历史记录。在提示符处输入该值：

```powershell
$secret = Read-Host "Local client secret" -AsSecureString
$env:OAUTH_CLIENT_SECRET = [System.Net.NetworkCredential]::new("", $secret).Password
```

`.env.example` 会列出设置；
Spring Boot 不会自动加载 `.env` 文件。

```powershell
mvn clean verify
```

测试会提供一个临时的本地密钥、启动一个随机本地端口、获取
令牌，并使用官方 SDK 发现和调用问候工具。
不会使用 Azure 凭据或外部授权提供程序。
构建结束时应显示 `BUILD SUCCESS`。如果找不到 Maven 或 Java，
请安装上述版本并重新打开终端；如果构建失败，
请先查看 Maven 的首条错误，再执行服务器命令。

## 在本地运行

在此目录中，确保已设置 `OAUTH_CLIENT_SECRET` 后执行：

```powershell
mvn spring-boot:run
```

服务绑定到 `127.0.0.1:8081`。MCP 传输仅允许回环
Host 和 Origin 标头。缺少持有者令牌时会返回 401，并附带一个
`WWW-Authenticate` 指向受保护资源元数据的质询：

```powershell
curl.exe -i http://127.0.0.1:8081/mcp
curl.exe http://127.0.0.1:8081/.well-known/oauth-protected-resource
```

在另一个 PowerShell 终端中，设置相同的本地 `OAUTH_CLIENT_SECRET`,
值，然后请求令牌，不将其写入文件：

```powershell
$credentials = [Convert]::ToBase64String([Text.Encoding]::UTF8.GetBytes("mcp-client:$env:OAUTH_CLIENT_SECRET"))
$response = Invoke-RestMethod -Method Post -Uri http://127.0.0.1:8081/oauth2/token `
    -Headers @{ Authorization = "Basic $credentials" } `
    -Body @{ grant_type = "client_credentials"; scope = "mcp.access"; resource = "http://127.0.0.1:8081/mcp" }
$token = $response.access_token
```

授权服务器会拒绝缺少或不同的资源指示符。
资源服务器只接受由此演示密钥签名、具有
配置的颁发者、以 MCP 资源为受众且包含所需作用域的 JWT。

`OAuthMcpProtocolTest.java` 展示如何为每个官方
SDK 请求附加令牌：

```java
var transport = HttpClientMcpTransport.builder(base + "/mcp")
        .requestCustomizer(McpHttpRequestCustomizer.fromSync(
                (request, headers, context) -> headers.set("Authorization", "Bearer " + token)))
        .build();
```

调用 `client.discover()`, `client.tools().list()`，然后调用
`client.tool("hello").arguments(Map.of()).call()`。问候内容为
`Hello from MCP OAuth2 Demo!`；工具结果包含 `resultType: "complete"`.
资源和提示均为空。

使用相同的内存中 `$token`，通过 Inspector 检查问候内容：
此可选步骤需要 Node.js **26.14.0** 以及网络连接，以获取
指定的 Inspector 软件包。

```powershell
npx @modelcontextprotocol/inspector@2.18.0 --cli http://127.0.0.1:8081/mcp --transport http --protocol-era modern --connect-timeout 15000 --stored-auth-only --method tools/call --tool-name hello --header "Authorization: Bearer $token"
```

明确指定协议时代，并避免将令牌写入文件或提交到源代码
管理系统。 `--stored-auth-only` 可防止意外触发交互式登录；此
命令直接提供其持有者令牌，而不使用浏览器 OAuth。
预期会得到 `Hello from MCP OAuth2 Demo!` 作为已完成工具调用的结果。如果收到
401，请检查服务器是否正在运行、两个终端是否使用相同密钥，
以及请求令牌时使用的资源是否为 `http://127.0.0.1:8081/mcp`。完成后使用 Ctrl+C
停止服务器。

## 检查你是否理解

为什么面向其他 API 的访问令牌在这里不够用？服务器
会将令牌受众与其自身的 MCP 资源进行比对。本地示例
会验证这一边界，但不会建立生产级身份服务。

## 容器

```powershell
docker build -t mcp-oauth2-demo .
docker run --rm -p 127.0.0.1:8081:8081 -e SERVER_ADDRESS=0.0.0.0 -e OAUTH_CLIENT_SECRET mcp-oauth2-demo
```

容器使用 Java 25。发布的主机端口仍仅限回环访问。
容器运行与 Maven 测试相互独立。请在仍设置了
的终端中 `OAUTH_CLIENT_SECRET` 运行，并使用 Ctrl+C 停止。

完成本地或可选的容器练习后，请在每个 PowerShell 终端中清除变量和
环境设置：

```powershell
Remove-Variable secret, credentials, response, token -ErrorAction SilentlyContinue
Remove-Item Env:\OAUTH_CLIENT_SECRET -ErrorAction SilentlyContinue
```

## 生产环境与交互式登录

对于交互式客户端，请使用外部 OAuth 2.1 授权服务器，并采用
授权码加 PKCE、颁发者检查、持久化密钥、短期
且绑定资源的令牌，以及托管凭据。此示例中的客户端
凭据授权未实现浏览器登录、PKCE、CIMD 或 DCR。
动态客户端注册 (DCR) 会向授权服务器注册客户端。
此演示不会将模型提供程序令牌转发给 MCP 服务器。
PKCE 将授权码绑定到请求该授权码的客户端；其 S256
方法使用 SHA-256 哈希函数生成质询。CIMD
(客户端 ID 元数据文档) 通过已发布的元数据描述客户端。
关于交互式 [Entra 课程](../mcp-security-entra/README.md) 的流程有更详细的说明。
请参阅以了解更多详情。

如果要更改本地地址，请确保 `DEMO_OAUTH_ISSUER` 和
`DEMO_OAUTH_RESOURCE` 与令牌请求和元数据中的设置保持一致，并
检查 HTTP 允许列表。不要将此进程内授权服务器
作为生产服务对外开放。实时 Entra ID、外部提供程序、Azure 部署
和容器流程仍需单独进行依赖凭据的验证。

请参阅 [当前授权要求](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization).

## 接下来

**上一课:** [简单身份验证](../../03-GettingStarted/11-simple-auth/README.md) ·
**下一课:** [Microsoft Entra ID 和 MCP 授权](../mcp-security-entra/README.md).
此 [Azure 部署设计](./apimoauth.md) 可作为高级内容选学复习。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免责声明**：
本文件由 AI 翻译服务 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻译完成。尽管我们力求准确，但请注意，自动翻译可能包含错误或不准确之处。原始语言版文件应视为权威来源。对于重要信息，建议使用专业人工翻译。我们对因使用本翻译而产生的任何误解或误释不承担责任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->