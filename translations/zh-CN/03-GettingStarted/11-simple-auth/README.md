# 简单身份验证

本课程面向 [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**级别:** 中级。 **预计时长:** 60–120 分钟，不包括环境设置。
**先修内容:** [MCP 安全](../../02-Security/README.md) 以及一个可运行的
本地 MCP 服务器。

**学习路径:** [上一步：MCP 安全](../../02-Security/README.md) |
[下一步：MCP 的 OAuth](../../05-AdvancedTopics/mcp-oauth2-demo/README.md).

本课程介绍凭据和令牌验证，为后续的 OAuth
课程做准备。授权服务器会签发访问令牌；MCP 服务器是一个
资源服务器，会在授予访问权限之前验证令牌。Python 示例
需要外部签发方。TypeScript 示例使用本地教学用
凭据，并非完整的 OAuth 实现。

## 身份验证和授权指什么？

Auth 是 authentication（身份验证）和 authorization（授权）的简称。我们需要做两件事：

- <strong>身份验证</strong> 用于确认调用方的身份。
- <strong>授权</strong>, 用于判断用户是否应该访问其请求的特定资源，例如这些订单或这些产品；又或者判断用户是否可以读取内容但不能删除内容。

## 凭据：我们如何向系统表明身份

客户端向服务器提供凭据。示例包括密码、API
密钥或访问令牌。API 密钥或持有者令牌不一定能识别
某个特定的人。

这需要通过名为“Authorization”的标头发送，例如：

```http
Authorization: Bearer secret123
```

这里用一个简单示例展示持有者凭据，而非 HTTP Basic 身份验证。Basic 使用不同的标头格式， `Authorization: Basic <base64(username:password)>`。在真实应用中，绝不要将任何一种机密信息硬编码。整体流程如下：

用户向客户端请求数据。客户端将请求及其
凭据发送到服务器。服务器要么返回数据，要么在凭据无效时
返回 401。

```mermaid
sequenceDiagram
   participant User
   participant Client
   participant Server

   User->>Client: show me data
   Client->>Server: show me data, here's my credential
   Server-->>Client: 1a, I know you, here's your data
   Server-->>Client: 1b, I don't know you, 401 
```

在 MCP 处理程序运行前，身份验证层会检查凭据。
这个 [Python 练习](#-2--implement-a-middleware-for-the-server) 会配置
SDK，以验证签发方提供的令牌并要求具备 `Admin.Write` 范围。
它还会检查不带凭据的请求是否收到 401 质询。
这个 [TypeScript 客户端练习](#-3--send-web-request-with-credential-via-header)
会向本地教学服务器发送持有者令牌。

Python 基本示例需要 `mcp:read` ；请使用
正在运行的服务器所要求的范围来请求令牌。

服务器会对缺少凭据或凭据无效的请求返回 401。凭据有效但
权限不足时，可能会收到 403。

## 练习：实现身份验证

让我们运用所学知识，尝试实现身份验证。计划如下：

服务器

- 创建 Web 服务器和 MCP 实例。
- 为服务器实现中间件。

客户端 

- 通过标头发送带凭据的 Web 请求。

### -1- 创建 Web 服务器和 MCP 实例

> [!NOTE]
> TypeScript 示例使用模块化 SDK 2.4.0，并采用经过身份验证的、
> 自包含的 `2026-07-28` 请求。这里没有初始化握手
> 或协议会话 ID。请参阅
> [MCP 中的变化：2026-07-28 规范](../../01-CoreConcepts/mcp-2026-07-28.md).

第一步，我们需要创建 Web 服务器实例和 MCP 服务器。

**Python**

使用 Python SDK 2.3.0 的身份验证接口创建 MCP 服务器，
并运行其无状态 HTTP 应用。请按照
[基本示例设置](./code/basic/python/README.md) 或
[解决方案设置](./solution/python/README.md) 在单独的环境中进行。

```python
"""An OAuth protected MCP resource server; tokens come from an external issuer."""

from datetime import datetime, timezone
import os
from pathlib import Path

from dotenv import load_dotenv
from pydantic import AnyHttpUrl
from mcp.server import MCPServer
from mcp.server.auth.settings import AuthSettings
from mcp.server.transport_security import TransportSecuritySettings

from util import JWTVerifier


def create_server(issuer: str, resource: str, jwks_url: str) -> MCPServer:
    """Configure the verifier and RFC 9728 metadata together."""
    server = MCPServer(
        "Protected clock",
        token_verifier=JWTVerifier(issuer, resource, jwks_url),
        auth=AuthSettings(
            issuer_url=AnyHttpUrl(issuer),
            resource_server_url=AnyHttpUrl(resource),
            required_scopes=["Admin.Write"],
            validate_token_resource=True,
        ),
    )

    @server.tool()
    def get_time() -> dict[str, str | float]:
        """Return the current UTC time to authorized callers."""
        now = datetime.now(timezone.utc)
        return {"current_time": now.isoformat(), "timezone": "UTC", "timestamp": now.timestamp()}

    return server


security = TransportSecuritySettings(
    enable_dns_rebinding_protection=True,
    allowed_hosts=["127.0.0.1:*", "localhost:*"],
    allowed_origins=["http://127.0.0.1:*", "http://localhost:*"],
)


if __name__ == "__main__":
    load_dotenv(Path(__file__).with_name(".env"))
    mcp = create_server(os.environ["OAUTH_ISSUER"], os.environ["MCP_RESOURCE"], os.environ["OAUTH_JWKS_URL"])
    mcp.run(
        transport="streamable-http", host="127.0.0.1", port=8000,
        stateless_http=True, transport_security=security,
    )
```

在这段代码中，我们将：

- 配置验证器、所需范围和受保护资源元数据。
- 注册一个时钟工具，并在回环地址上运行服务器，同时检查 Host 和 Origin。

**TypeScript**

这里我们创建一个 MCP Server 实例。

```typescript
import { createMcpHandler, McpServer } from "@modelcontextprotocol/server";
import { toNodeHandler } from "@modelcontextprotocol/node";
```

使用 `createMcpHandler` 为每个请求构造一个全新的服务器。在转发请求之前先进行身份验证， `toNodeHandler`；不要存储会话传输对象：

```typescript
import { createServer } from "node:http";
import { timingSafeEqual } from "node:crypto";
import { createMcpHandler, McpServer } from "@modelcontextprotocol/server";
import { localhostHostValidation, toNodeHandler } from "@modelcontextprotocol/node";

const token = process.env.MCP_TOKEN;
if (!token) throw new Error("Set MCP_TOKEN to a random local teaching token");
const expected = Buffer.from(`Bearer ${token}`);
const port = Number(process.env.PORT ?? 8000);
const allowedOrigins = new Set([`http://127.0.0.1:${port}`, `http://localhost:${port}`]);
const validHost = localhostHostValidation();
const handler = toNodeHandler(createMcpHandler(() => {
  const server = new McpServer({ name: "example-server", version: "1.0.0" });
  server.registerTool("get-current-time", { description: "Get the current UTC time" }, async () => ({
    content: [{ type: "text", text: new Date().toISOString() }],
  }));
  return server;
}, { legacy: "reject" }), { onerror: console.error });

createServer(async (req, res) => {
  if (!validHost(req, res)) return;
  if (req.headers.origin && !allowedOrigins.has(req.headers.origin)) {
    res.writeHead(403).end("Forbidden origin");
    return;
  }
  const supplied = Buffer.from(req.headers.authorization ?? "");
  if (supplied.length !== expected.length || !timingSafeEqual(supplied, expected)) {
    res.writeHead(401, { "WWW-Authenticate": 'Bearer realm="local-mcp-lesson"' }).end("Unauthorized");
    return;
  }
  if (req.url !== "/mcp") { res.writeHead(404).end("Not found"); return; }
  await handler(req, res);
}).listen(port, "127.0.0.1", () => console.error(`MCP listening on http://127.0.0.1:${port}/mcp`));
```

此处理程序提供现代的按请求处理 HTTP。它不会初始化会话，也不会打开独立的 GET 流。

接下来，在处理 MCP 请求之前验证传入的凭据。

### -2- 为服务器实现中间件

身份验证层会在请求 `Authorization` 标头中检查凭据，确保请求
才能列出工具、读取资源或调用其他 MCP 功能。Python SDK
提供此身份验证层；TypeScript 示例则自行执行本地令牌检查。

**Python**

SDK 提供身份验证层。服务器运行后，检查一个缺少
标头的 `Authorization` 请求：

```python
import httpx2

response = httpx2.post(
    "http://127.0.0.1:8000/mcp",
    headers={
        "Accept": "application/json, text/event-stream",
        "MCP-Protocol-Version": "2026-07-28",
        "Mcp-Method": "server/discover",
    },
    json={
        "jsonrpc": "2.0", "id": 1, "method": "server/discover",
        "params": {"_meta": {
            "io.modelcontextprotocol/protocolVersion": "2026-07-28",
            "io.modelcontextprotocol/clientCapabilities": {},
        }},
    },
)
assert response.status_code == 401
assert "resource_metadata=" in response.headers["WWW-Authenticate"]
```

由于客户端身份验证失败，我们在这里发送一条 401 未授权消息。

凭据无效时也应返回 401 Unauthorized。凭据有效但权限不足时，
可以返回 403 Forbidden。配置 SDK 验证器：

```python
import os
from pydantic import AnyHttpUrl
from mcp.server import MCPServer
from mcp.server.auth.settings import AuthSettings
# Use the verifier in solution/python/util.py, not a fixed-token lookup.
from util import JWTVerifier

issuer = os.environ["OAUTH_ISSUER"]
resource = os.environ["MCP_RESOURCE"]
server = MCPServer(
    "Protected clock",
    token_verifier=JWTVerifier(issuer, resource, os.environ["OAUTH_JWKS_URL"]),
    auth=AuthSettings(
        issuer_url=AnyHttpUrl(issuer), resource_server_url=AnyHttpUrl(resource),
        required_scopes=["Admin.Write"], validate_token_resource=True,
    ),
)
```

解决方案中的 `JWTVerifier` 实现使用签发方的 JWKS 验证签发方、
受众、签名、有效期和所需声明，JWKS 即
(JSON Web Key Set):

```python
"""Verify access tokens with the configured authorization server's JWKS."""

import asyncio
import logging
from urllib.parse import urlparse

import jwt
from jwt import PyJWKClient
from jwt.exceptions import InvalidTokenError, PyJWKClientError
from mcp.server.auth.provider import AccessToken, TokenVerifier

logger = logging.getLogger(__name__)


class JWTVerifier(TokenVerifier):
    """An SDK TokenVerifier using RS256, issuer, audience, expiry and scopes."""

    def __init__(self, issuer: str, resource: str, jwks_url: str) -> None:
        parsed = urlparse(jwks_url)
        if parsed.scheme != "https" and not (
            parsed.scheme == "http" and parsed.hostname in {"127.0.0.1", "localhost"}
        ):
            raise ValueError("JWKS requires HTTPS (HTTP is allowed only on loopback)")
        self.issuer = issuer
        self.resource = resource
        self.keys = PyJWKClient(jwks_url, timeout=10)

    async def verify_token(self, token: str) -> AccessToken | None:
        try:
            key = await asyncio.to_thread(self.keys.get_signing_key_from_jwt, token)
            claims = jwt.decode(
                token, key.key, algorithms=["RS256"],
                issuer=self.issuer, audience=self.resource,
                options={"require": ["iss", "aud", "exp", "iat", "sub", "client_id", "scope"]},
            )
            if not all(isinstance(claims[name], str) and claims[name] for name in (
                "iss", "sub", "client_id",
            )) or not isinstance(claims["scope"], str):
                raise jwt.InvalidTokenError("Invalid identity or scope claims")
            return AccessToken(
                token=token, client_id=claims["client_id"], subject=claims["sub"],
                scopes=claims["scope"].split(), expires_at=int(claims["exp"]),
                resource=self.resource, claims=claims,
            )
        except (InvalidTokenError, PyJWKClientError, ValueError, TypeError):
            logger.warning("Access token verification failed")
            return None
```

不要将凭据放入源代码；请通过可信的部署配置来设置可信的签发方
及其密钥。

**TypeScript**

上面的 Node HTTP 服务器会在转发请求之前检查凭据。

我们需要：

- 与 request 变量交互，以检查其 `Authorization` 属性中传入的凭据。
- 验证凭据；如果有效，就让请求继续，并让客户端的 MCP 请求执行相应操作， (例如列出工具、读取资源或执行其他 MCP 相关操作).

首先，在启动时要求提供服务器端的教学用令牌：

```typescript
const token = process.env.MCP_TOKEN;
if (!token) throw new Error("Set MCP_TOKEN before starting the server");
```

接下来，比较请求中的凭据，并拒绝缺失或无效的凭据：

```typescript
const supplied = Buffer.from(req.headers.authorization ?? "");
if (supplied.length !== expected.length || !timingSafeEqual(supplied, expected)) {
  res.writeHead(401, { "WWW-Authenticate": 'Bearer realm="local-mcp-lesson"' }).end("Unauthorized");
  return;
}
```

凭据无效时返回 401。凭据有效但权限不足以执行某项操作时，返回 403。

通过检查的请求会继续进入 MCP 处理程序：

```typescript
// Only authenticated requests reach this adapter.
await handler(req, res);
```

我们已经设置好 Web 服务器，使其能够接受一个中间件来检查客户端可能发送给我们的凭据。那么客户端本身又该如何处理呢？

### -3- 通过标头发送带凭据的 Web 请求

我们需要确保客户端通过标头传递凭据。由于我们将使用 MCP 客户端来完成此操作，因此需要弄清楚该怎么做。

**Python**

对于客户端，我们需要像这样传递一个带有凭据的标头：

```python
"""Use an issuer-provided token bound to this MCP resource (RFC 8707)."""

import asyncio
import os
from pathlib import Path

from dotenv import load_dotenv
import httpx2
from mcp import Client
from mcp.client.streamable_http import streamable_http_client
from mcp.types import DiscoverResult


async def main(env_file: Path | None = None) -> None:
    load_dotenv(env_file or Path(__file__).with_name(".env"))
    async with httpx2.AsyncClient(
        headers={"Authorization": f"Bearer {os.environ['MCP_ACCESS_TOKEN']}"},
        timeout=httpx2.Timeout(30, read=300),
    ) as http:
        transport = streamable_http_client(os.environ["MCP_RESOURCE"], http_client=http)
        async with Client(transport, mode="2026-07-28") as client:
            discovery = DiscoverResult.model_validate(await client.session.send_discover("2026-07-28"))
            client.session.adopt(discovery)
            result = await client.call_tool("get_time", {})
            if result.is_error:
                raise RuntimeError(str(result.content))
            print(result.structured_content)


if __name__ == "__main__":
    asyncio.run(main())
```

请注意，我们会像这样填充 HTTP 客户端的 `headers` 属性 `headers={"Authorization": f"Bearer {token}"}`。在 Python SDK 2.x 中，标头、超时和身份验证都配置在传递给 `httpx2.AsyncClient` 的对象上 `streamable_http_client`.

**TypeScript**

我们可以分两步完成：

1. 使用凭据填充配置对象。
2. 将配置对象传递给传输层。

```typescript
import { Client, StreamableHTTPClientTransport } from "@modelcontextprotocol/client";

const token = process.env.MCP_TOKEN;
if (!token) throw new Error("Set MCP_TOKEN to the same local teaching token as the server");
const client = new Client({ name: "example-client", version: "1.0.0" }, {
  versionNegotiation: { mode: { pin: "2026-07-28" } },
});
try {
  await client.connect(new StreamableHTTPClientTransport(new URL("http://127.0.0.1:8000/mcp"), {
    requestInit: { headers: { Authorization: `Bearer ${token}` } },
  }));
  console.log("Available tools:", (await client.listTools()).tools.map(tool => tool.name));
  console.log("Tool result:", await client.callTool({ name: "get-current-time", arguments: {} }));
} finally {
  await client.close();
}
```

如上所示，我们必须创建一个 `options` 对象，并将标头放在其 `requestInit` 属性下。

重要：不过，我们如何在此基础上改进呢？当前实现存在一些问题。首先，除非至少使用 HTTPS，否则像这样传递凭据相当危险。即使使用 HTTPS，凭据仍可能被窃取，因此你需要一个能够轻松撤销令牌并添加额外检查的系统，例如检查请求来自世界上的哪个位置、请求频率是否过高 (（类似机器人行为）)；简而言之，需要考虑的问题很多。 

这个本地示例是用于学习的起点，并非生产环境中的
身份验证设计。接下来，了解 JSON Web Token (（JWT）) 格式以及基于令牌的设计所需的
其他检查。

## JSON Web Token（JWT）

JWT 包含声明，通常经过签名，以便接收方检查其
完整性。仅有 JWT 并不能验证调用方的身份，也不能保证
授权安全：

- **使用前进行验证.** 检查签名、允许的算法、签发方、
  受众、有效期以及策略要求的其他声明。解码令牌
  并不等于验证令牌。
- **限制访问.** 针对每项操作检查范围或角色。声明不会
  自动强制实施权限，已签名的负载也不一定
  经过加密。
- **保护凭据.** 除本地回环地址外，请使用 HTTPS；避免共享
  令牌，并根据应用设置适当的短有效期。
- **规划撤销机制.** 自包含令牌不会自动提供
  撤销或内省功能。这些功能需要身份系统
  和资源服务器提供支持。

身份提供方可以通过 OAuth 和 OpenID Connect
流程签发令牌。这个本地练习演示的是令牌机制，而非完整的 OAuth 流程。

## 探索 JWT 验证

那么，从宏观层面看，我们需要做出的更改包括：

- **学习构造 JWT 令牌，** 并使其能够从客户端发送到服务器。
- **验证 JWT 令牌，**, 如果验证通过，就让客户端访问我们的资源。
- <strong>安全存储令牌</strong>. 了解如何存储此令牌。
- <strong>保护路由</strong>. 我们需要保护路由；在此例中，我们需要保护路由和特定的 MCP 功能。
- <strong>考虑令牌续期</strong>. 生产环境中的身份系统可能会签发并轮换
  刷新令牌；这个本地练习并未实现该流程。

### -1- 构造 JWT 令牌

首先，JWT 令牌由以下部分组成：

- <strong>标头</strong>, 所用算法和令牌类型。
- <strong>负载</strong>, 声明，例如 sub (表示令牌所代表的用户或实体。在身份验证场景中，这通常是用户 ID)、exp (表示令牌何时过期) role (表示角色)
- <strong>签名</strong>, 使用密钥或私钥签名。

为此，我们需要构造标头、负载以及编码后的令牌。

**Python**

```python
"""JWT mechanics only: a generated RSA key is not an OAuth authorization server."""

from datetime import datetime, timedelta, timezone

from cryptography.hazmat.primitives.asymmetric import rsa
import jwt

ISSUER = "https://issuer.example/"
RESOURCE = "http://127.0.0.1:8000/mcp"


def demonstrate() -> dict[str, object]:
    """Sign and verify a short-lived, resource-bound RS256 token locally."""
    private_key = rsa.generate_private_key(public_exponent=65537, key_size=2048)
    now = datetime.now(timezone.utc)
    token = jwt.encode(
        {
            "iss": ISSUER, "aud": RESOURCE, "sub": "learner", "client_id": "jwt-lab",
            "scope": "mcp:read", "iat": now, "exp": now + timedelta(minutes=5),
        },
        private_key, algorithm="RS256", headers={"kid": "ephemeral-lab-key"},
    )
    return jwt.decode(
        token, private_key.public_key(), algorithms=["RS256"],
        issuer=ISSUER, audience=RESOURCE,
        options={"require": ["iss", "aud", "sub", "iat", "exp", "client_id", "scope"]},
    )


if __name__ == "__main__":
    print(demonstrate())
```

在上面的代码中，我们：

- 使用 RS256 和生成的 RSA 私钥对令牌签名。
- 添加了签发方、受众、主题、客户端 ID、范围、签发时间和过期时间
  等声明，然后使用对应的公钥验证令牌。

**TypeScript**

这里需要一些依赖项来帮助我们构造 JWT 令牌。
请按照 [TypeScript 解决方案指南](./solution/typescript/README.md) 中的
设置说明操作。其生成器会替换 `.env.token` ，且不会打印令牌或
修改 `.env`。请勿分享令牌或提交该文件。
在 POSIX 系统上，生成器会在写入前将新建和现有令牌文件的访问权限限制为
仅所有者可访问。在 Windows 上，请自行限制该文件的 ACL；
POSIX 权限位无法提供 Windows ACL 保护。

依赖项

```sh

npm install jsonwebtoken
npm install --save-dev @types/jsonwebtoken
```

现在已做好准备，让我们创建标头和负载，并据此生成编码后的令牌。

```typescript
import jwt from 'jsonwebtoken';
import fs from 'fs';
import path from 'path';
import { pathToFileURL } from "node:url";
import { config } from "dotenv";

config();
const secretKey = process.env.JWT_SECRET;
if (!secretKey || Buffer.byteLength(secretKey) < 32) {
    throw new Error("Set JWT_SECRET to at least 32 random bytes for this local lesson");
}

export function createToken() {
    // Define the payload
    const payload = {
        sub: '1234567890',
        name: 'User usersson',
        admin: true,
        iat: Math.floor(Date.now() / 1000), // Issued at
        exp: Math.floor(Date.now() / 1000) + 60 * 60, // Expires in 1 hour
        scopes: ["Admin.Write", "User.Read"]
    };

    // Define the header (optional, jsonwebtoken sets defaults)
    const header = {
        alg: 'HS256',
        typ: 'JWT'
    };

    // Create the token
    const token = jwt.sign(payload, secretKey, {
        algorithm: 'HS256',
        header: header,
        issuer: "local-mcp-lesson",
        audience: "http://127.0.0.1:8000/mcp"
    });

    const fd = fs.openSync(path.join(process.cwd(), '.env.token'), 'w', 0o600);
    try {
        if (process.platform !== "win32") fs.fchmodSync(fd, 0o600);
        fs.writeFileSync(fd, `token=${token}\n`);
    } finally {
        fs.closeSync(fd);
    }
    console.log('Token stored in .env.token; keep this file private.');
}

export function verifyToken(token: string): { name: string; scopes: string[] } | null {
    try {
        const decoded = jwt.verify(token, secretKey, {
            algorithms: ["HS256"],
            issuer: "local-mcp-lesson",
            audience: "http://127.0.0.1:8000/mcp",
        });
        if (typeof decoded === "string" || typeof decoded.name !== "string"
            || !Array.isArray(decoded.scopes) || !decoded.scopes.every(scope => typeof scope === "string")) {
            console.error("Token has invalid name or scopes");
            return null;
        }
        return { name: decoded.name, scopes: decoded.scopes };
    } catch (err) {
        console.error('Token verification failed:', err);
        return null;
    }
}

// if run as script, create a token
if (process.argv[1] && import.meta.url === pathToFileURL(path.resolve(process.argv[1])).href) {
    createToken();
}
```

此令牌：

使用 HS256 签名
有效期为 1 小时
包含 sub、name、admin、iat 和 exp 等声明。

### -2- 验证令牌

我们还需要验证令牌。这应当在服务器上进行，以确保客户端发送给我们的令牌确实有效。我们需要进行许多检查，从验证其结构到检查其有效性。也建议你添加其他检查，例如确认用户是否存在于系统中等。

要验证令牌，我们需要先对其解码以便读取，然后开始检查其有效性：

**Python**

```python
# After defining demonstrate() from the JWT lab:
claims = demonstrate()
print(claims)
```

该 `demonstrate` 函数会使用公钥验证签名，并
检查已配置的声明。验证失败时会引发异常。

**TypeScript**

这里需要调用 `jwt.verify` 来获取解码后的令牌，以便进一步分析。如果此调用失败，则说明令牌结构不正确或已失效。 

```typescript
const claims = verifyToken(token);
if (!claims) throw new Error("Invalid or expired token");
```

注意：如前所述，我们还应进行额外检查，以确保此令牌对应于系统中的某位用户，并确认该用户确实拥有其声明的权限。

接下来，我们来看看基于角色的访问控制，也称为 RBAC。

## 添加基于角色的访问控制

我们的目标是表达不同角色拥有不同权限。例如，我们假设管理员可以执行所有操作，普通用户可以读取和/写入，而访客只能读取。因此，以下是一些可能的权限级别：

- 管理员.写入 
- 用户.读取
- 访客.读取

角色和 OAuth 范围并不相同：身份系统可以将角色映射到
范围，但以下示例检查的是范围，并未实现这种
映射。针对整个端点的检查适用于每个请求；还必须对各项操作
实施更细粒度的授权。

**Python**

该 [先前的验证器配置](#-2--implement-a-middleware-for-the-server)
使用 `required_scopes=["Admin.Write"]` 来检查整个端点。更改此
设置即可要求不同的范围。这不是针对单个工具的权限检查。

使用 Host 和 Origin 验证在本地运行服务器：

```python
from mcp.server.transport_security import TransportSecuritySettings

security = TransportSecuritySettings(
    enable_dns_rebinding_protection=True,
    allowed_hosts=["127.0.0.1:*", "localhost:*"],
    allowed_origins=["http://127.0.0.1:*", "http://localhost:*"],
)
server.run(
    transport="streamable-http", host="127.0.0.1", port=8000,
    stateless_http=True, transport_security=security,
)
```

**TypeScript**

此 Node HTTP 处理程序会在转发每个请求之前检查令牌。

```typescript
import { createServer } from "node:http";
import { createMcpHandler, McpServer } from "@modelcontextprotocol/server";
import { localhostHostValidation, toNodeHandler } from "@modelcontextprotocol/node";
import { config } from "dotenv";
import { z } from "zod";
import { verifyToken } from "./util.js";

config();
const port = Number(process.env.PORT ?? 8000);
const allowedOrigins = new Set([`http://127.0.0.1:${port}`, `http://localhost:${port}`]);
const validHost = localhostHostValidation();
const handler = toNodeHandler(createMcpHandler(() => {
  const server = new McpServer({ name: "authorized-files", version: "1.0.0" });
  server.registerTool("process-files", {
    description: "Process the explicitly supplied filenames for this request",
    inputSchema: z.object({ files: z.array(z.enum(["sales1.csv", "sales2.csv", "sales3.csv"])) }),
  }, async ({ files }) => ({
    content: [{ type: "text", text: `Files processed: ${new Set(files).size}` }],
  }));
  return server;
}, { legacy: "reject" }), { onerror: console.error });

createServer(async (req, res) => {
  if (!validHost(req, res)) return;
  if (req.headers.origin && !allowedOrigins.has(req.headers.origin)) {
    res.writeHead(403).end("Forbidden origin"); return;
  }
  const authorization = req.headers.authorization;
  const claims = authorization?.startsWith("Bearer ") ? verifyToken(authorization.slice(7)) : null;
  if (!claims) {
    res.writeHead(401, { "WWW-Authenticate": 'Bearer realm="local-jwt-lesson"' }).end("Unauthorized"); return;
  }
  if (!["user1", "User usersson"].includes(claims.name) || !claims.scopes.includes("User.Read")) {
    res.writeHead(403).end("Forbidden: unknown user or insufficient scopes"); return;
  }
  if (req.url !== "/mcp") { res.writeHead(404).end("Not found"); return; }
  await handler(req, res);
}).listen(port, "127.0.0.1", () => console.error(`MCP listening on http://127.0.0.1:${port}/mcp`));
```

处理程序使用 `verifyToken`，然后检查一个小型硬编码的教学用户
列表和 `User.Read` 作用域。真实应用需要可信的身份
数据，以及适用于每项操作的授权规则。

客户端将生成的 JWT 发送到本地处理程序：

```typescript
import { Client, StreamableHTTPClientTransport } from "@modelcontextprotocol/client";
import { readGeneratedToken } from "./token-file.js";

const token = readGeneratedToken();
const client = new Client({ name: "example-client", version: "1.0.0" }, {
  versionNegotiation: { mode: { pin: "2026-07-28" } },
});
try {
  await client.connect(new StreamableHTTPClientTransport(new URL("http://127.0.0.1:8000/mcp"), {
    requestInit: { headers: { Authorization: `Bearer ${token}` } },
  }));
  console.log("Available tools:", await client.listTools());
  console.log("Result:", await client.callTool({
    name: "process-files", arguments: { files: ["sales1.csv", "sales2.csv", "sales3.csv"] },
  }));
} finally {
  await client.close();
}
```

接下来，检查对特定 MCP 工具的授权。

### 为 MCP 添加 RBAC

授权也可能需要根据工具、资源或提示而有所不同。此
示例检查的是令牌作用域，而不是直接检查角色。基于角色的系统还
需要可信的角色到权限映射。Python SDK 会在工具处理程序中提供
经过验证的访问令牌：

```python
from mcp.server.auth.middleware.auth_context import get_access_token
from mcp.server.mcpserver.exceptions import ToolError

def require_scope(required: str) -> None:
    token = get_access_token()
    if token is None or required not in token.scopes:
        raise ToolError("Insufficient permission")

@server.tool()
def admin_status() -> str:
    require_scope("Admin.Write")
    return "The authenticated caller has Admin.Write."
```

上面的 TypeScript 处理程序会检查 `User.Read` 整个端点；它
没有实现针对每个工具的授权。在执行任何特权操作之前，添加
针对特定请求的检查，而不要只依赖该端点的
检查。

### 总结

尝试在下面的练习中应用身份验证和作用域检查。

## 练习 1：使用承载凭据构建 MCP 服务器和客户端

在这里，你将运用所学知识，通过标头发送凭据。

## 解答 1

[解答 1](./code/README.md)

## 练习 2：将练习 1 中的解决方案升级为使用 JWT

采用第一个解决方案，不过这次我们来改进一下。 

用 JWT 练习替换本地固定的承载凭据。

## 解答 2

[解答 2](./solution/README.md)

## 挑战

添加类似“为 MCP 添加 RBAC”中所示的逐工具作用域检查。对于基于角色的
访问控制，还要定义并强制执行可信的角色到权限映射。

## 总结

本课介绍身份验证、授权、JSON Web Token (JWT),
以及基于角色的访问控制 (RBAC)。本地示例是教学工具，
不能替代生产环境中的身份和授权控制。

我们已经通过自定义 JWT 打下了坚实的基础，但随着规模扩大，我们正转向基于标准的身份模型。采用 Entra 或 Keycloak 这样的 IdP，可以将令牌的签发、验证和生命周期管理交给可信平台处理，让我们能够专注于应用逻辑和用户体验。

为此，我们还有一个更 [深入介绍 Entra 的进阶章节](../../05-AdvancedTopics/mcp-security-entra/README.md)

## 检查理解情况

1. 身份验证和授权有什么区别？
2. 持有令牌是否意味着调用方可以调用所有工具？

身份验证用于确认调用方是谁。授权则决定
该调用方可以执行哪些操作。应针对每个工具检查授权；仅持有令牌并不
意味着可以访问所有操作。

## 接下来

- 接下来： [适用于 MCP 的 OAuth](../../05-AdvancedTopics/mcp-oauth2-demo/README.md),
  随后是 [Microsoft Entra 安全性](../../05-AdvancedTopics/mcp-security-entra/README.md).
- 可选： [设置其他 MCP 主机](../12-mcp-hosts/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免责声明**：
本文件由 AI 翻译服务 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻译完成。尽管我们力求准确，但请注意，自动翻译可能包含错误或不准确之处。原始语言版文件应视为权威来源。对于重要信息，建议使用专业人工翻译。我们对因使用本翻译而产生的任何误解或误释不承担责任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->