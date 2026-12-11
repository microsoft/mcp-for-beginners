# 簡易驗證

本課程以 [MCP 規格 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**程度:** 中級。 **預估時間:** 60–120 分鐘，不含設定時間。
**先備知識:** [MCP 安全性](../../02-Security/README.md) 以及可正常運作的
本機 MCP 伺服器。

**學習路徑:** [上一課：MCP 安全性](../../02-Security/README.md) |
[下一課：MCP 的 OAuth](../../05-AdvancedTopics/mcp-oauth2-demo/README.md).

本課程會在 OAuth
課程之前介紹憑證與權杖驗證。授權伺服器會核發存取權杖；MCP 伺服器是
資源伺服器，會在授予存取權之前驗證權杖。Python 範例
需要外部簽發者。TypeScript 範例使用本機教學用
憑證，並非完整的 OAuth 實作。

## 這裡所說的 Auth 是什麼？

Auth 是 authentication（驗證）和 authorization（授權）的簡稱。概念上，我們需要做兩件事：

- <strong>驗證</strong> 確認呼叫者的身分。
- <strong>授權</strong>, 判斷使用者是否應該存取他們要求的特定資源，例如這些訂單或產品；另一個例子是判斷他們是否只能讀取內容，而不能刪除。

## 憑證：我們如何告訴系統自己是誰

用戶端會向伺服器提供憑證。範例包括密碼、API
金鑰或存取權杖。API 金鑰或 Bearer 權杖不一定會識別
特定個人。

這會透過名為「Authorization」的標頭傳送，例如：

```http
Authorization: Bearer secret123
```

這是在簡單範例中展示 Bearer 憑證，並非 HTTP Basic 驗證。Basic 使用不同的標頭格式， `Authorization: Basic <base64(username:password)>`。在實際應用程式中，絕不可將任何一種密鑰硬編碼。整體流程如下：

使用者向用戶端要求資料。用戶端會將要求及其
憑證傳送至伺服器。伺服器會傳回資料，或在
憑證無效時回應 401。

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

MCP 處理常式執行前，驗證層會先檢查憑證。
這項 [Python 練習](#-2--implement-a-middleware-for-the-server) 會設定
SDK，以驗證由簽發者提供的權杖，並要求具備 `Admin.Write` 範圍。
它也會確認未提供憑證的要求會收到 401 挑戰。
這項 [TypeScript 用戶端練習](#-3--send-web-request-with-credential-via-header)
會將 Bearer 權杖傳送至本機教學伺服器。

Python 基本範例需要 `mcp:read` ；請使用伺服器要求的
範圍來要求權杖。

伺服器會以 401 拒絕缺少憑證或憑證無效的要求。有效憑證
若不具備權限，則可能會收到 403。

## 練習：實作驗證

讓我們運用所學，試著實作看看。以下是計畫：

伺服器

- 建立 Web 伺服器和 MCP 執行個體。
- 為伺服器實作中介軟體。

用戶端 

- 透過標頭傳送帶有憑證的 Web 要求。

### -1- 建立 Web 伺服器和 MCP 執行個體

> [!NOTE]
> TypeScript 範例使用模組化 SDK 2.4.0，並搭配已驗證的、
> 獨立 `2026-07-28` 要求。此處沒有初始化交握
> 或通訊協定工作階段 ID。請參閱
> [MCP 有哪些變更：2026-07-28 規格](../../01-CoreConcepts/mcp-2026-07-28.md).

第一個步驟是建立 Web 伺服器執行個體和 MCP Server。

**Python**

使用 Python SDK 2.3.0 的驗證介面建立 MCP 伺服器，
並執行其無狀態 HTTP 應用程式。請依照
[基本範例設定](./code/basic/python/README.md) 或
[解決方案設定](./solution/python/README.md) 在獨立環境中操作。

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

- 設定驗證器、必要範圍和受保護資源中繼資料。
- 註冊 clock 工具，並在迴送介面上執行伺服器，同時檢查 Host 和 Origin。

**TypeScript**

我們在這裡建立 MCP Server 執行個體。

```typescript
import { createMcpHandler, McpServer } from "@modelcontextprotocol/server";
import { toNodeHandler } from "@modelcontextprotocol/node";
```

使用 `createMcpHandler` 為每個要求建立新的伺服器。驗證後再轉送至 `toNodeHandler`；不要儲存工作階段傳輸：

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

此處理常式會提供新式的逐要求 HTTP。它不會初始化工作階段，也不會開啟獨立的 GET 串流。

接著，在處理 MCP 要求之前，先驗證傳入的憑證。

### -2- 為伺服器實作中介軟體

驗證層會檢查 `Authorization` 標頭，再讓要求
列出工具、讀取資源或呼叫其他 MCP 功能。Python SDK
提供此驗證層；TypeScript 範例則自行執行本機權杖檢查。

**Python**

SDK 會提供驗證層。伺服器執行時，請檢查未附帶
標頭的 `Authorization` 要求：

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

由於用戶端驗證失敗，這裡會傳送 401 未授權訊息。

憑證無效時也應回傳 401 Unauthorized。有效憑證
若沒有權限，則可收到 403 Forbidden。請設定 SDK 驗證器：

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
對象、簽章、到期時間和必要宣告，
(JSON Web 金鑰集):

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

請勿將憑證放入原始碼，並透過可信任的部署設定來設定可信任的簽發者及
其金鑰。

**TypeScript**

上方的 Node HTTP 伺服器會在轉送要求前檢查憑證。

我們需要：

- 與 request 變數互動，以檢查傳入的憑證位於 `Authorization` 屬性。
- 驗證憑證；若有效，就讓要求繼續，並讓用戶端的 MCP 要求執行應有的動作， (例如列出工具、讀取資源或執行其他 MCP 相關操作).

首先，在伺服器啟動時要求提供伺服器端的教學用權杖：

```typescript
const token = process.env.MCP_TOKEN;
if (!token) throw new Error("Set MCP_TOKEN before starting the server");
```

接著，比對要求中的憑證，並拒絕缺少憑證或憑證無效的要求：

```typescript
const supplied = Buffer.from(req.headers.authorization ?? "");
if (supplied.length !== expected.length || !timingSafeEqual(supplied, expected)) {
  res.writeHead(401, { "WWW-Authenticate": 'Bearer realm="local-mcp-lesson"' }).end("Unauthorized");
  return;
}
```

憑證無效時會回傳 401。憑證有效但權限不足，無法執行某項操作時，則會回傳 403。

接受要求後，就會繼續交由 MCP 處理常式處理：

```typescript
// Only authenticated requests reach this adapter.
await handler(req, res);
```

我們已設定好 Web 伺服器，讓它能接受中介軟體來檢查用戶端可能傳來的憑證。那麼用戶端本身呢？

### -3- 透過標頭傳送附有憑證的 Web 要求

我們需要確保用戶端透過標頭傳送憑證。由於我們要使用 MCP 用戶端來完成這件事，因此需要了解該如何操作。

**Python**

用戶端需要像這樣傳送含有憑證的標頭：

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

請注意，我們會像這樣填入 HTTP 用戶端的 `headers` 屬性 `headers={"Authorization": f"Bearer {token}"}`。在 Python SDK 2.x 中，標頭、逾時和驗證都是在你傳入 `httpx2.AsyncClient` 的項目上設定 `streamable_http_client`.

**TypeScript**

我們可以分兩個步驟來完成：

1. 建立一個包含憑證的設定物件。
2. 將設定物件傳給傳輸層。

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

如上所示，我們必須建立 `options` 物件，並將標頭放在 `requestInit` 屬性之下。

重要：不過，我們該如何進一步改善呢？目前的實作有一些問題。首先，除非至少使用 HTTPS，否則以這種方式傳遞憑證相當危險。即使使用 HTTPS，憑證仍可能遭竊，因此你需要一套能輕易撤銷權杖並加入額外檢查的系統，例如判斷要求來自世界上的哪個位置，以及要求是否過於頻繁， (是否像機器人行為)；簡而言之，還有許多需要考量的問題。 

這個本機範例是學習的起點，並非正式環境的
驗證設計。接下來，請探索 JSON Web Token (（JWT）) 格式，以及權杖式設計所需的
其他檢查。

## JSON Web Token（JWT）

JWT 含有宣告，且通常會經過簽署，讓接收者能檢查其
完整性。JWT 本身並不能驗證呼叫者身分，也不能保證
授權安全：

- **使用前先驗證.** 檢查簽章、允許的演算法、簽發者、
  對象、到期時間，以及政策要求的其他宣告。解碼權杖
  不等於驗證權杖。
- **限制存取.** 針對每項操作檢查範圍或角色。宣告不會
  自動強制執行權限，而且已簽署的內容不一定
  經過加密。
- **保護憑證.** 在本機迴送介面以外使用 HTTPS，避免共用
  權杖，並根據應用程式設定適當的短效期限。
- **規劃撤銷機制.** 自包含權杖不會自動提供
  撤銷或內省功能。這些功能需要身分系統
  和資源伺服器的支援。

身分提供者可以透過 OAuth 和 OpenID Connect
流程核發權杖。這項本機練習展示的是權杖運作方式，並非完整的 OAuth 流程。

## 探索 JWT 驗證

簡單來說，我們需要進行以下變更：

- **學習如何建構 JWT 權杖，** 並讓它準備好從用戶端傳送至伺服器。
- **驗證 JWT 權杖，**, 若驗證成功，就讓用戶端存取我們的資源。
- <strong>安全儲存權杖</strong>. 了解如何儲存此權杖。
- <strong>保護路由</strong>. 我們需要保護路由；在這個案例中，我們需要保護路由和特定的 MCP 功能。
- <strong>考慮權杖更新</strong>. 正式環境的身分系統可能會核發並輪替
  重新整理權杖；這項本機練習不會實作該流程。

### -1- 建構 JWT 權杖

首先，JWT 權杖包含以下部分：

- <strong>標頭</strong>, 使用的演算法和權杖類型。
- <strong>承載內容</strong>, 宣告，例如 sub (代表權杖所屬使用者或實體。驗證情境中，這通常是使用者 ID)、exp (權杖到期時間) role (角色)
- <strong>簽章</strong>, 使用密鑰或私密金鑰簽署。

為此，我們需要建構標頭、承載內容和編碼後的權杖。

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

在上方的程式碼中，我們已：

- 使用 RS256 和產生的 RSA 私密金鑰簽署權杖。
- 加入簽發者、對象、主體、用戶端 ID、範圍、核發時間和到期時間
  等宣告，接著使用對應的公開金鑰驗證權杖。

**TypeScript**

在這裡，我們需要一些能協助建構 JWT 權杖的相依套件。
請參閱 [TypeScript 解決方案指南](./solution/typescript/README.md) 進行
設定。其產生器會取代 `.env.token` 而不會輸出權杖，也不會
修改 `.env`。請勿分享權杖或提交該檔案。
在 POSIX 系統上，產生器會在寫入前，將新建和現有的權杖檔案權限限制為
僅限擁有者存取。在 Windows 上，請自行限制檔案的 ACL；
POSIX 權限位元無法提供 Windows ACL 保護。

相依套件

```sh

npm install jsonwebtoken
npm install --save-dev @types/jsonwebtoken
```

現在已準備就緒，讓我們建立標頭和承載內容，並藉此建立編碼後的權杖。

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

這個權杖：

使用 HS256 簽署
有效期限為 1 小時
包含 sub、name、admin、iat 和 exp 等宣告。

### -2- 驗證權杖

我們也需要驗證權杖；伺服器應該執行這項檢查，以確保用戶端傳來的內容確實有效。這裡有許多需要執行的檢查，從驗證權杖結構到確認權杖是否有效皆包括在內。也建議你加入其他檢查，例如確認使用者是否存在於系統中等等。

若要驗證權杖，我們需要先解碼，才能讀取內容並開始檢查其有效性：

**Python**

```python
# After defining demonstrate() from the JWT lab:
claims = demonstrate()
print(claims)
```

這個 `demonstrate` 函式會使用公開金鑰驗證簽章，並
檢查已設定的宣告。驗證失敗時會引發例外。

**TypeScript**

在這裡，我們需要呼叫 `jwt.verify` 取得解碼後的權杖，以便進一步分析。若此呼叫失敗，表示權杖結構不正確，或權杖已失效。 

```typescript
const claims = verifyToken(token);
if (!claims) throw new Error("Invalid or expired token");
```

注意：如前所述，我們應該執行額外檢查，確保此權杖指向系統中的某位使用者，並確認該使用者確實具備權杖所宣稱的權限。

接下來，讓我們看看以角色為基礎的存取控制，也稱為 RBAC。

## 新增以角色為基礎的存取控制

概念是讓不同角色擁有不同權限。例如，我們假設管理員可以執行所有操作，一般使用者可以讀取/和寫入，而訪客只能讀取。因此，以下是一些可能的權限層級：

- Admin.Write 
- User.Read
- Guest.Read

角色和 OAuth 範圍並不相同：身分系統可以將角色對應至
範圍，但以下範例檢查的是範圍，而非實作這種
對應。套用於整個端點的檢查會影響每個要求；更細緻的
授權也必須針對個別操作執行。

**Python**

前述的 [驗證器設定](#-2--implement-a-middleware-for-the-server)
使用 `required_scopes=["Admin.Write"]` 來檢查整個端點。請變更此
設定以要求不同的範圍。這不是逐工具的權限檢查。

在本機執行伺服器，並驗證 Host 和 Origin：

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

這個 Node HTTP 處理常式會在轉送每個要求前檢查權杖。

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

處理常式會使用 `verifyToken`，接著檢查一小份硬編碼的教學用使用者
清單和 `User.Read` 範圍。實際應用程式需要可信的身分識別
資料，以及適用於各項操作的授權規則。

用戶端會將產生的 JWT 傳送至本機處理常式：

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

接著，檢查特定 MCP 工具的授權。

### -3- 在 MCP 中加入 RBAC

授權也可能需要依工具、資源或提示而有所不同。這個
範例會檢查權杖範圍，而非直接檢查角色。以角色為基礎的系統還
需要可信的角色與權限對應。Python SDK 會在工具處理常式中提供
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

上方的 TypeScript 處理常式會檢查 `User.Read` 整個端點的
授權，但未實作各工具的授權。請在執行任何具特權的操作前加入
針對個別要求的檢查，而不要只依賴端點的
檢查。

### 總結

試著在下方的作業中套用身分驗證與範圍檢查。

## 作業 1：使用持有人憑證建立 MCP 伺服器和用戶端

在這裡，你將運用所學，透過標頭傳送憑證。

## 解答 1

[解答 1](./code/README.md)

## 作業 2：將作業 1 的解答升級為使用 JWT

沿用第一個解答，不過這次我們來改進它。 

將本機固定的持有人憑證替換為 JWT 練習。

## 解答 2

[解答 2](./solution/README.md)

## 挑戰

加入如「在 MCP 中加入 RBAC」所示的各工具範圍檢查。若要實作以角色為基礎的
存取控制，也請定義並強制執行可信的角色與權限對應。

## 摘要

本課介紹身分驗證、授權、JSON Web Token (JWT),
以及以角色為基礎的存取控制 (RBAC)。本機範例僅供教學使用，
不能取代正式環境中的身分識別與授權控管。

我們已透過自訂 JWT 奠定了穩固的基礎，但隨著規模擴大，我們正轉向以標準為基礎的身分識別模型。採用 Entra 或 Keycloak 等 IdP，可讓我們將權杖的簽發、驗證和生命週期管理交由可信的平台處理，讓我們能專注於應用程式邏輯和使用者體驗。

為此，我們準備了更 [進階的 Entra 章節](../../05-AdvancedTopics/mcp-security-entra/README.md)

## 檢查你是否理解

1. 身分驗證和授權有什麼差別？
2. 持有權杖是否代表呼叫者可以呼叫所有工具？

身分驗證確認呼叫者是誰。授權則決定
該呼叫者可以執行哪些操作。請針對每項工具檢查授權；權杖本身並不
代表可以存取所有操作。

## 接下來

- 下一步： [MCP 的 OAuth](../../05-AdvancedTopics/mcp-oauth2-demo/README.md),
  接著是 [Microsoft Entra 安全性](../../05-AdvancedTopics/mcp-security-entra/README.md).
- 選擇性內容： [設定其他 MCP 主機](../12-mcp-hosts/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
此文件已使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們努力追求準確性，但請注意自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應視為權威來源。對於關鍵資訊，建議採用專業人工翻譯。我們不對因使用此翻譯所產生的任何誤解或誤譯承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->