# 簡易身份驗證

本課程以 [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**程度:** 中級。 **預計時間:** 60–120 分鐘，不包括設定時間。
**先修知識:** [MCP security](../../02-Security/README.md) 以及一個可正常運作的
本機 MCP 伺服器。

**學習路線:** [上一課：MCP security](../../02-Security/README.md) |
[下一課：MCP 的 OAuth](../../05-AdvancedTopics/mcp-oauth2-demo/README.md).

本課會在 OAuth
一課之前介紹憑證和權杖驗證。授權伺服器會發出存取權杖；MCP 伺服器則是
資源伺服器，會先驗證權杖，再授予存取權限。Python 範例
需要外部簽發者。TypeScript 範例使用本機教學用
憑證，並非完整的 OAuth 實作。

## 身份驗證與授權是甚麼意思？

Auth 是 authentication（身份驗證）和 authorization（授權）的簡稱。概念上，我們需要做兩件事：

- <strong>身份驗證</strong> 確立呼叫者的身份。
- <strong>授權</strong>, 是判斷使用者是否應該存取他們要求的特定資源，例如這些訂單或產品；又或者判斷他們是否只可以讀取內容，而不能刪除。

## 憑證：我們如何向系統表明身份

用戶端會向伺服器出示憑證。例子包括密碼、API
金鑰或存取權杖。API 金鑰或持有人權杖未必能識別
特定人士。

做法是透過名為「Authorization」的標頭傳送，例子如下：

```http
Authorization: Bearer secret123
```

這是玩具範例中的持有人憑證，並非 HTTP Basic 身份驗證。Basic 使用不同的標頭格式， `Authorization: Basic <base64(username:password)>`。在真實應用程式中，切勿將任何一種密碼資訊寫死。整體流程如下：

使用者向用戶端要求資料。用戶端會連同憑證將請求
傳送至伺服器。伺服器會傳回資料，或者在憑證無效時
回應 401。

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

身份驗證層會在 MCP 處理常式執行前檢查憑證。
此 [Python 練習](#-2--implement-a-middleware-for-the-server) 會設定
SDK，以驗證由簽發者提供的權杖，並要求具備 `Admin.Write` scope。
它亦會檢查不帶憑證的請求是否會收到 401 挑戰。
此 [TypeScript 用戶端練習](#-3--send-web-request-with-credential-via-header)
會向本機教學用伺服器傳送持有人權杖。

Python Basic 範例需要 `mcp:read` ；請使用伺服器要求的
scope 來索取權杖。

伺服器會以 401 拒絕缺少或無效的憑證。有效憑證
若沒有相應權限，則可能會收到 403。

## 練習：實作身份驗證

讓我們運用所學，試試實作。計劃如下：

伺服器

- 建立網絡伺服器和 MCP 實例。
- 為伺服器實作中介軟件。

用戶端 

- 透過標頭傳送帶有憑證的網絡請求。

### -1- 建立網絡伺服器和 MCP 實例

> [!NOTE]
> TypeScript 範例使用 modular SDK 2.4.0，並以經身份驗證、
> 獨立 `2026-07-28` 的請求運作。當中沒有初始化交握
> 或協定工作階段 ID。請參閱
> [MCP 的變更：2026-07-28 規格](../../01-CoreConcepts/mcp-2026-07-28.md).

第一步是建立網絡伺服器實例和 MCP Server。

**Python**

使用 Python SDK 2.3.0 的身份驗證介面建立 MCP 伺服器，
並執行其無狀態 HTTP 應用程式。請在獨立環境中參照
[基本範例設定](./code/basic/python/README.md) 或
[解決方案設定](./solution/python/README.md) 。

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

在這段程式碼中，我們會：

- 設定驗證器、所需的 scope，以及受保護資源中繼資料。
- 註冊 clock 工具，並在 loopback 上執行伺服器，同時檢查 Host 和 Origin。

**TypeScript**

在這裏，我們會建立 MCP Server 實例。

```typescript
import { createMcpHandler, McpServer } from "@modelcontextprotocol/server";
import { toNodeHandler } from "@modelcontextprotocol/node";
```

使用 `createMcpHandler` 來為每個請求建立新的伺服器。先進行身份驗證，再轉交至 `toNodeHandler`；不要儲存工作階段傳輸物件：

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

此處理常式會提供現代化的逐請求 HTTP。它不會初始化工作階段，也不會開啟獨立的 GET 串流。

接下來，在處理 MCP 請求前驗證傳入的憑證。

### -2- 為伺服器實作中介軟件

身份驗證層會在請求的 `Authorization` 標頭中檢查憑證，確保請求
可以列出工具、讀取資源或呼叫其他 MCP 功能。Python SDK
提供此身份驗證層；TypeScript 範例則自行檢查本機權杖。

**Python**

SDK 會提供身份驗證層。伺服器執行後，檢查一個沒有附上
標頭的請求： `Authorization` ：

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

由於用戶端未能通過身份驗證，我們會傳送 401 未經授權訊息。

無效憑證亦應回傳 401 Unauthorized。有效憑證
若沒有相應權限，則可收到 403 Forbidden。請設定 SDK 驗證器：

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

解決方案中的 `JWTVerifier` 實作會使用簽發者的 JWKS 驗證簽發者、
audience、簽章、到期時間和所需的聲明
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

不要將憑證放進原始碼，並透過可信賴的部署設定配置
可信賴的簽發者及其金鑰。

**TypeScript**

上面的 Node HTTP 伺服器會在轉交請求前檢查憑證。

我們需要：

- 操作 request 變數，檢查傳入憑證是否位於 `Authorization` 屬性中。
- 驗證憑證；如果有效，就讓請求繼續，並讓用戶端的 MCP 請求執行應有的操作 (例如列出工具、讀取資源，或進行其他 MCP 相關操作).

首先，在伺服器啟動時要求提供伺服器端的教學用權杖：

```typescript
const token = process.env.MCP_TOKEN;
if (!token) throw new Error("Set MCP_TOKEN before starting the server");
```

接下來，比對請求中的憑證，並拒絕缺少或無效的憑證：

```typescript
const supplied = Buffer.from(req.headers.authorization ?? "");
if (supplied.length !== expected.length || !timingSafeEqual(supplied, expected)) {
  res.writeHead(401, { "WWW-Authenticate": 'Bearer realm="local-mcp-lesson"' }).end("Unauthorized");
  return;
}
```

無效憑證會回傳 401。有效憑證若沒有執行某項操作所需的權限，則會回傳 403。

已接受的請求會繼續交由 MCP 處理常式處理：

```typescript
// Only authenticated requests reach this adapter.
await handler(req, res);
```

我們已設定網絡伺服器接受中介軟件，以檢查用戶端應該會傳來的憑證。那麼用戶端本身又如何處理？

### -3- 透過標頭傳送帶有憑證的網絡請求

我們要確保用戶端會透過標頭傳送憑證。由於我們會使用 MCP 用戶端來操作，因此需要了解如何設定。

**Python**

用戶端需要像以下例子一樣，傳送一個帶有憑證的標頭：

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

留意我們如何填入 HTTP 用戶端的 `headers` 屬性，例子如下 `headers={"Authorization": f"Bearer {token}"}`。在 Python SDK 2.x 中，標頭、逾時和驗證都是在你傳入 `httpx2.AsyncClient` 的物件上設定 `streamable_http_client`.

**TypeScript**

我們可以分兩步完成：

1. 建立一個包含憑證的設定物件。
2. 將設定物件傳給傳輸物件。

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

上面可以看到，我們必須建立一個 `options` 物件，並將標頭放在其 `requestInit` 屬性之下。

重要：不過，我們如何進一步改善呢？目前的實作有一些問題。首先，除非至少使用 HTTPS，否則像這樣傳送憑證風險相當高。即使使用 HTTPS，憑證仍有可能被盜，因此你需要一套系統，讓你可以輕易撤銷權杖並加入額外檢查，例如請求來自世界哪個地方、請求是否過於頻繁 (類似機械人的行為)；簡單來說，還有一大堆需要考慮的事情。 

這個本機範例是學習的起點，並非正式環境的
身份驗證設計。接下來，探索 JSON Web Token (JWT) 格式，以及
以權杖為本的設計所需的額外檢查。

## JSON Web Token（JWT）

JWT 會包含聲明，並通常會經過簽署，讓接收方可以檢查其
完整性。不過，JWT 本身不會驗證呼叫者身份，也不保證授權
安全：

- **使用前先驗證.** 檢查簽章、允許使用的演算法、簽發者、
  audience、到期時間，以及你的政策要求的其他聲明。解碼權杖
  並不等於驗證權杖。
- **限制存取權限.** 檢查每項操作的 scope 或角色。聲明不會
  自動強制執行權限，而已簽署的內容亦未必經過
  加密。
- **保護憑證.** 在本機 loopback 以外使用 HTTPS，避免共用
  權杖，並按應用程式的需要設定較短的有效期限。
- **規劃撤銷機制.** 自包含權杖不會自動提供
  撤銷或內省功能。這些功能需要身份系統
  和資源伺服器支援。

身份提供者可以透過 OAuth 和 OpenID Connect
流程簽發權杖。這個本機練習展示的是權杖運作原理，並非完整的 OAuth 流程。

## 探索 JWT 驗證

簡單來說，我們需要作出以下改動：

- **學習建立 JWT 權杖，** 並準備好由用戶端傳送至伺服器。
- **驗證 JWT 權杖，**, 如果有效，就讓用戶端存取我們的資源。
- <strong>安全儲存權杖</strong>. 了解如何儲存權杖。
- <strong>保護路由</strong>. 我們需要保護路由；在這個例子中，我們需要保護路由和特定的 MCP 功能。
- <strong>考慮更新權杖</strong>. 正式環境中的身份系統可能會簽發及輪替
  更新權杖；這個本機練習不會實作該流程。

### -1- 建立 JWT 權杖

首先，JWT 權杖由以下部分組成：

- <strong>標頭</strong>, 所用的演算法和權杖類型。
- <strong>有效負載</strong>, 聲明，例如 sub (即權杖所代表的使用者或實體。在身份驗證情境中，通常是使用者 ID)、exp (即權杖的到期時間) role (即角色)
- <strong>簽章</strong>, 使用密碼或私密金鑰簽署。

為此，我們需要建立標頭和有效負載，並據此產生編碼後的權杖。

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

在上面的程式碼中，我們已：

- 使用 RS256 和產生的 RSA 私密金鑰簽署權杖。
- 加入簽發者、audience、主體、用戶端 ID、scope、簽發時間和到期時間
  等聲明，然後使用相應的公用金鑰驗證權杖。

**TypeScript**

在這裏，我們需要一些有助建立 JWT 權杖的相依項目。
請參閱 [TypeScript 解決方案指南](./solution/typescript/README.md) 以了解
設定。其產生器會取代 `.env.token` ，而不會列印權杖或
修改 `.env`。請勿分享權杖或提交該檔案。
在 POSIX 系統上，產生器會在寫入前，限制新建和現有權杖檔案只供
擁有者存取。在 Windows 上，請自行限制檔案的 ACL；
POSIX 權限位元不會提供 Windows ACL 保護。

相依項目

```sh

npm install jsonwebtoken
npm install --save-dev @types/jsonwebtoken
```

完成設定後，讓我們建立標頭和有效負載，並據此產生編碼後的權杖。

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

此權杖：

使用 HS256 簽署
有效期為 1 小時
包含 sub、name、admin、iat 和 exp 等聲明。

### -2- 驗證權杖

我們亦需要驗證權杖。這項工作應在伺服器上進行，以確保用戶端傳來的內容確實有效。這裏有很多需要檢查的地方，從權杖結構到有效性都要驗證。我們亦建議你加入其他檢查，例如確認使用者是否存在於你的系統中，以及其他相關檢查。

要驗證權杖，我們需要先解碼以讀取內容，然後開始檢查其有效性：

**Python**

```python
# After defining demonstrate() from the JWT lab:
claims = demonstrate()
print(claims)
```

此 `demonstrate` 函式會使用公用金鑰驗證簽章，並
檢查已設定的聲明。驗證失敗時會引發例外。

**TypeScript**

在這裏，我們需要呼叫 `jwt.verify` 以取得解碼後的權杖，供我們進一步分析。如果呼叫失敗，即表示權杖結構不正確或已失效。 

```typescript
const claims = verifyToken(token);
if (!claims) throw new Error("Invalid or expired token");
```

注意：如前所述，我們應進行額外檢查，確保此權杖指向系統中的某位使用者，並確保該使用者具有權杖所聲稱的權限。

接下來，讓我們看看以角色為本的存取控制，即 RBAC。

## 加入以角色為本的存取控制

概念是讓不同角色擁有不同權限。例如，我們假設管理員可以執行所有操作，普通使用者可以讀取/和寫入，而訪客只可以讀取。因此，以下是一些可能的權限級別：

- Admin.Write 
- User.Read
- Guest.Read

角色和 OAuth scope 並不相同：身份系統可以將角色對應至
scope，但以下範例會檢查 scope，而不是實作這種
對應。整個端點的檢查會套用至每個請求；更細緻的授權
亦必須對個別操作執行。

**Python**

較早前的 [驗證器設定](#-2--implement-a-middleware-for-the-server)
會使用 `required_scopes=["Admin.Write"]` 來保護整個端點。更改此
設定以要求不同的 scope。這並非逐工具的權限檢查。

使用 Host 和 Origin 驗證在本機執行伺服器：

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

此 Node HTTP 處理常式會在轉交每個請求前檢查權杖。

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

處理常式會使用 `verifyToken`，然後檢查一個小型、硬編碼的教學用使用者
清單和 `User.Read` 權限範圍。實際應用程式需要可信的身份
資料，以及適用於每項操作的授權規則。

用戶端會將其產生的 JWT 傳送至本機處理常式：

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

接下來，檢查特定 MCP 工具的授權。

### -3- 為 MCP 加入 RBAC

授權亦可能需要按工具、資源或提示詞而有所不同。這個
範例會檢查權杖的權限範圍，而非直接檢查角色。採用角色型系統時，
亦需要可信的角色至權限對應。Python SDK 會在工具處理常式中提供
已驗證的存取權杖：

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

上面的 TypeScript 處理常式會檢查 `User.Read` 整個端點的
，但不會實作每項工具的授權。執行任何具特權的操作前，請加入
針對個別請求的檢查，而不要只依賴端點
檢查。

### 總結

試試在以下練習中套用身份驗證和權限範圍檢查。

## 練習 1：使用持有者憑證建立 MCP 伺服器和用戶端

在這裏，你會運用所學，透過標頭傳送憑證。

## 解答 1

[解答 1](./code/README.md)

## 練習 2：將練習 1 的解決方案升級至使用 JWT

沿用第一個解決方案，但這次讓我們加以改進。 

將本機固定的持有者憑證換成 JWT 練習。

## 解答 2

[解答 2](./solution/README.md)

## 挑戰

加入類似「為 MCP 加入 RBAC」中的逐項工具權限範圍檢查。對於角色型
存取控制，亦請定義並強制執行可信的角色至權限對應。

## 摘要

本課介紹身份驗證、授權、JSON Web Token (（JWT）),
和角色型存取控制 (（RBAC）)。本機範例是教學工具，
不能取代正式環境中的身份和授權控制。

我們已透過自訂 JWT 打下穩固基礎，但隨着規模擴大，我們正轉向以標準為本的身份模型。採用 Entra 或 Keycloak 等 IdP，可讓我們將權杖簽發、驗證和生命週期管理交由可信平台處理，讓我們能專注於應用程式邏輯和使用者體驗。

為此，我們有一個更 [深入介紹 Entra 的進階章節](../../05-AdvancedTopics/mcp-security-entra/README.md)

## 檢查你是否理解

1. 身份驗證和授權有甚麼分別？
2. 持有權杖是否代表呼叫者可以呼叫所有工具？

身份驗證確認呼叫者的身份。授權則決定
該呼叫者可以執行哪些操作。請逐項工具檢查授權；單憑權杖並不會
授予存取所有操作的權限。

## 下一步

- 下一步： [MCP 的 OAuth](../../05-AdvancedTopics/mcp-oauth2-demo/README.md),
  然後是 [Microsoft Entra 安全性](../../05-AdvancedTopics/mcp-security-entra/README.md).
- 選修： [設定其他 MCP 主機](../12-mcp-hosts/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件由 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻譯而成。雖然我們致力於確保準確性，但請注意，機器自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議進行專業人工翻譯。我們不對因使用本翻譯而產生的任何誤解或誤釋承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->