# 簡易驗證

本課程適用於 [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**程度:** 中級。 **預計時間:** 60–120 分鐘，不包括設定時間。
**先備知識:** [MCP 安全性](../../02-Security/README.md) 以及可正常運作的
本機 MCP 伺服器。

**學習路徑:** [上一課：MCP 安全性](../../02-Security/README.md) |
[下一課：MCP 的 OAuth](../../05-AdvancedTopics/mcp-oauth2-demo/README.md).

本課程會在 OAuth
課程之前介紹憑證和權杖驗證。授權伺服器會簽發存取權杖；MCP 伺服器則是
資源伺服器，會在授予存取權限前驗證權杖。Python 範例
需要外部簽發者。TypeScript 範例使用本機教學用
憑證，並非完整的 OAuth 實作。

## 驗證是甚麼意思？

Auth 是 authentication（身份驗證）和 authorization（授權）的簡稱。這個概念是我們需要做兩件事：

- <strong>身份驗證</strong> 確認呼叫者的身份。
- <strong>授權</strong>, 是判斷使用者是否應該存取他們要求的特定資源，例如這些訂單或產品；又或者，例如他們是否可以讀取內容，但不能刪除。

## 憑證：我們如何告知系統自己的身份

用戶端會向伺服器提供憑證。例子包括密碼、API
金鑰或存取權杖。API 金鑰或持有人權杖不一定能識別
特定人士。

這涉及透過名為「Authorization」的標頭傳送憑證，如下所示：

```http
Authorization: Bearer secret123
```

這是玩具範例中的持有人憑證，並非 HTTP Basic 身份驗證。Basic 使用不同的標頭格式， `Authorization: Basic <base64(username:password)>`。在實際應用程式中，切勿將任何一種秘密直接寫入程式碼。整體流程如下：

使用者向用戶端索取資料。用戶端會將要求及其
憑證傳送至伺服器。伺服器會傳回資料，或在憑證無效時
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

MCP 處理常式執行前，身份驗證層會先檢查憑證。
此 [Python 練習](#-2--implement-a-middleware-for-the-server) 會設定
SDK，以驗證由簽發者提供的權杖，並要求具備 `Admin.Write` scope。
它亦會檢查沒有憑證的要求是否會收到 401 挑戰。
此 [TypeScript 用戶端練習](#-3--send-web-request-with-credential-via-header)
會向本機教學伺服器傳送持有人權杖。

Python 基本範例需要 `mcp:read` ；請使用伺服器要求的
scope 取得權杖。

伺服器會以 401 拒絕缺少或無效的憑證。有效憑證若
欠缺所需權限，可能會收到 403。

## 練習：實作身份驗證

讓我們運用所學知識，嘗試實作。計劃如下：

伺服器

- 建立網頁伺服器和 MCP 執行個體。
- 為伺服器實作中介軟件。

用戶端 

- 透過標頭傳送附有憑證的網頁要求。

### -1- 建立網頁伺服器和 MCP 執行個體

> [!NOTE]
> TypeScript 範例使用模組化 SDK 2.4.0，並採用經身份驗證的
> 獨立 `2026-07-28` 要求。這裡沒有初始化握手
> 或協定工作階段 ID。請參閱
> [MCP 的變更：2026-07-28 規格](../../01-CoreConcepts/mcp-2026-07-28.md).

第一步，我們需要建立網頁伺服器執行個體和 MCP Server。

**Python**

使用 Python SDK 2.3.0 的身份驗證介面建立 MCP 伺服器，
並執行其無狀態 HTTP 應用程式。請參照
[基本範例設定](./code/basic/python/README.md) 或
[解決方案設定](./solution/python/README.md) ，並在獨立環境中進行。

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

在此程式碼中，我們會：

- 設定驗證器、所需 scope 和受保護資源中繼資料。
- 註冊 clock 工具，並在 loopback 上執行伺服器，同時檢查 Host 和 Origin。

**TypeScript**

在這裡，我們會建立 MCP Server 執行個體。

```typescript
import { createMcpHandler, McpServer } from "@modelcontextprotocol/server";
import { toNodeHandler } from "@modelcontextprotocol/node";
```

使用 `createMcpHandler` 為每個要求建立全新的伺服器。轉送至 `toNodeHandler`之前先進行身份驗證；不要儲存工作階段傳輸：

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

此處理常式提供現代化的逐要求 HTTP。它不會初始化工作階段，也不會開啟獨立的 GET 串流。

接下來，在處理 MCP 要求前，先驗證傳入的憑證。

### -2- 為伺服器實作中介軟件

身份驗證層會檢查 `Authorization` 標頭，確保要求在
列出工具、讀取資源或呼叫其他 MCP 功能之前已通過檢查。Python SDK
提供此層；TypeScript 範例則自行執行本機權杖檢查。

**Python**

SDK 提供身份驗證層。伺服器執行後，請檢查一個
沒有提供 `Authorization` 標頭的要求：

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

由於用戶端身份驗證失敗，我們會在此傳送 401 未經授權訊息。

無效憑證亦應回傳 401 Unauthorized。有效憑證若
沒有相應權限，則可收到 403 Forbidden。設定 SDK 驗證器：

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

此 `JWTVerifier` 解決方案中的實作會使用簽發者的 JWKS，驗證簽發者、
對象、簽章、到期時間和所需聲明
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

請勿將憑證放入原始碼，並透過可信任的部署設定
設定受信任的簽發者及其金鑰。

**TypeScript**

上述 Node HTTP 伺服器會在轉送要求前檢查憑證。

我們需要：

- 使用 request 變數，檢查在 `Authorization` 屬性中傳入的憑證。
- 驗證憑證；若有效，便讓要求繼續，並讓用戶端的 MCP 要求執行相應操作 (例如列出工具、讀取資源或其他 MCP 相關操作).

首先，在啟動時要求伺服器端的教學用權杖：

```typescript
const token = process.env.MCP_TOKEN;
if (!token) throw new Error("Set MCP_TOKEN before starting the server");
```

接著，比對要求中的憑證，並拒絕缺少或無效的憑證：

```typescript
const supplied = Buffer.from(req.headers.authorization ?? "");
if (supplied.length !== expected.length || !timingSafeEqual(supplied, expected)) {
  res.writeHead(401, { "WWW-Authenticate": 'Bearer realm="local-mcp-lesson"' }).end("Unauthorized");
  return;
}
```

無效憑證會回傳 401。有效憑證若權限不足以執行某項操作，則會回傳 403。

已接受的要求會繼續交由 MCP 處理常式處理：

```typescript
// Only authenticated requests reach this adapter.
await handler(req, res);
```

我們已設定網頁伺服器，讓它接受中介軟件，以檢查用戶端預期會傳送的憑證。那用戶端本身又如何？

### -3- 透過標頭傳送附有憑證的網頁要求

我們需要確保用戶端透過標頭傳送憑證。由於我們會使用 MCP 用戶端來完成這件事，因此需要了解如何操作。

**Python**

對於用戶端，我們需要像這樣傳送附有憑證的標頭：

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

請留意我們如何填入 HTTP 用戶端的 `headers` 屬性，例如 `headers={"Authorization": f"Bearer {token}"}`。在 Python SDK 2.x 中，標頭、逾時和身份驗證均設定於你傳入 `httpx2.AsyncClient` 的 `streamable_http_client`.

**TypeScript**

我們可以分兩步完成：

1. 在設定物件中填入憑證。
2. 將設定物件傳入傳輸。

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

上方可見我們必須建立一個 `options` 物件，並將標頭放在其 `requestInit` 屬性之下。

重要：不過，我們要如何進一步改善？目前的實作有一些問題。首先，除非至少使用 HTTPS，否則像這樣傳送憑證相當危險。即使如此，憑證仍可能被盜，因此你需要一個能輕易撤銷權杖並加入額外檢查的系統，例如檢查要求來自哪個地方、要求是否過於頻繁 (機械人式行為)。簡而言之，需要考慮的事項有很多。 

這個本機範例是學習的起點，並非適用於正式環境的
身份驗證設計。接下來，探索 JSON Web Token (JWT) 格式，以及
以權杖為基礎的設計所需的額外檢查。

## JSON Web Token（JWT）

JWT 包含聲明，並通常會經過簽署，讓接收者可以檢查其
完整性。JWT 本身不會驗證呼叫者身份，也不保證授權安全：
：

- **使用前先驗證.** 檢查簽章、允許的演算法、簽發者、
  對象、到期時間，以及政策要求的任何其他聲明。解碼權杖
  並不等於驗證權杖。
- **限制存取權限.** 為每項操作檢查 scope 或角色。聲明不會
  自動強制執行權限，而經簽署的內容亦不一定經過
  加密。
- **保護憑證.** 在本機 loopback 以外的環境使用 HTTPS，避免共用
  權杖，並按應用程式需要設定較短的有效期。
- **規劃撤銷機制.** 自包含權杖不會自動提供
  撤銷或查詢功能。這些功能需要身份系統
  和資源伺服器的支援。

身份識別提供者可透過 OAuth 和 OpenID Connect
流程簽發權杖。這個本機練習展示權杖運作機制，並非完整的 OAuth 流程。

## 探索 JWT 驗證

因此，從整體層面來看，我們需要作出以下改動：

- **學習如何建構 JWT 權杖，** 並準備好讓用戶端傳送至伺服器。
- **驗證 JWT 權杖，**, 若有效，便讓用戶端存取我們的資源。
- <strong>安全儲存權杖</strong>. 了解如何儲存這個權杖。
- <strong>保護路由</strong>. 我們需要保護路由；在本例中，我們需要保護路由和特定的 MCP 功能。
- <strong>考慮權杖更新</strong>. 正式環境中的身份系統可能會簽發並輪替
  更新權杖；這個本機練習不會實作該流程。

### -1- 建構 JWT 權杖

首先，JWT 權杖由以下部分組成：

- <strong>標頭</strong>, 所用的演算法和權杖類型。
- <strong>載荷</strong>, 聲明，例如 sub (（權杖所代表的使用者或實體）。在身份驗證情境中，這通常是使用者 ID)、exp (（到期時間）) 、role (（角色）)
- <strong>簽章</strong>, 使用秘密金鑰或私密金鑰簽署。

為此，我們需要建構標頭和載荷，並藉此建立編碼後的權杖。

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

在上述程式碼中，我們已：

- 使用 RS256 和產生的 RSA 私密金鑰簽署權杖。
- 加入簽發者、對象、主體、用戶端 ID、scope、簽發時間和到期時間
  等聲明，然後使用相應的公開金鑰驗證權杖。

**TypeScript**

在這裡，我們需要一些相依項目來協助建構 JWT 權杖。
請參照 [TypeScript 解決方案指南](./solution/typescript/README.md) 進行
設定。其產生器會取代 `.env.token` ，而不會列印權杖，亦不會
修改 `.env`。不要分享權杖或提交該檔案。
在 POSIX 系統上，產生器會在寫入前，將新檔案和現有權杖檔案的存取權限限制為
只有擁有者可存取。在 Windows 上，請自行限制檔案的 ACL；
POSIX 權限位元無法提供 Windows ACL 保護。

相依項目

```sh

npm install jsonwebtoken
npm install --save-dev @types/jsonwebtoken
```

現在已完成相關準備，讓我們建立標頭和載荷，並以此建立編碼後的權杖。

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

我們亦需要驗證權杖。這應該由伺服器執行，以確保用戶端傳送的內容確實有效。我們需要進行多項檢查，從驗證結構到有效性均須涵蓋。亦建議你加入其他檢查，例如確認使用者是否存在於系統中等等。

要驗證權杖，我們需要先將其解碼以讀取內容，然後開始檢查其有效性：

**Python**

```python
# After defining demonstrate() from the JWT lab:
claims = demonstrate()
print(claims)
```

此 `demonstrate` 函式會使用公開金鑰驗證簽章，並
檢查已設定的聲明。驗證失敗時會引發例外。

**TypeScript**

在這裡，我們需要呼叫 `jwt.verify` 以取得解碼後的權杖，供我們進一步分析。如果呼叫失敗，即表示權杖結構不正確或已失效。 

```typescript
const claims = verifyToken(token);
if (!claims) throw new Error("Invalid or expired token");
```

注意：如前所述，我們應進行額外檢查，確認此權杖指向系統中的使用者，並確保該使用者擁有權杖所聲稱的權限。

接下來，讓我們看看以角色為基礎的存取控制，又稱 RBAC。

## 加入以角色為基礎的存取控制

概念是表達不同角色具有不同權限。例如，我們假設管理員可以執行所有操作，普通使用者可以讀取/和寫入，而訪客只能讀取。因此，以下是一些可能的權限級別：

- Admin.Write 
- User.Read
- Guest.Read

角色和 OAuth scope 並不相同：身份系統可能會將角色對應至
scope，但以下範例檢查的是 scope，而非實作該
對應。整個端點層級的檢查會套用至每個要求；更精細的
授權亦必須針對個別操作執行。

**Python**

此處的 [較早前的驗證器設定](#-2--implement-a-middleware-for-the-server)
會對整個端點使用 `required_scopes=["Admin.Write"]` 。請修改這項
設定，以要求不同的 scope。這不是逐項工具權限檢查。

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

此 Node HTTP 處理常式會在轉送每個要求前檢查權杖。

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

處理常式會使用 `verifyToken`，然後檢查一份小型硬編碼教學用戶
清單及 `User.Read` 範圍。實際應用程式需要可信的身份識別
資料，以及適用於各項操作的授權規則。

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

不同工具、資源或提示詞的授權要求亦可能有所不同。此
範例會檢查令牌範圍，而非直接檢查角色。採用角色型系統時，
亦需要可信的角色至權限對應。Python SDK 會在工具處理常式中提供
已驗證的存取令牌：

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

上述 TypeScript 處理常式會檢查 `User.Read` 整個端點的
，但不會實作逐一工具的授權。在執行任何特權操作前，加入
針對個別請求的檢查，而不要只依賴該端點的
檢查。

### 總結

嘗試在以下練習中套用身份驗證及範圍檢查。

## 練習 1：使用 bearer 憑證建立 MCP 伺服器及用戶端

在此練習中，你會運用所學，透過標頭傳送憑證。

## 解答 1

[解答 1](./code/README.md)

## 練習 2：將練習 1 的解答升級至使用 JWT

沿用第一個解答，但這次讓我們加以改進。 

將本機固定的 bearer 憑證替換為 JWT 練習。

## 解答 2

[解答 2](./solution/README.md)

## 挑戰

加入與「為 MCP 加入 RBAC」中相似的逐一工具範圍檢查。若要實作角色型
存取控制，亦須定義並強制執行可信的角色至權限對應。

## 摘要

本課介紹身份驗證、授權、JSON Web Tokens (（JWT）),
及角色型存取控制 (（RBAC）)。本機範例僅作教學用途，
不能取代正式環境中的身份識別及授權控制。

我們已透過自訂 JWT 打下穩固基礎，但隨着規模擴大，我們正轉向以標準為本的身份識別模型。採用 Entra 或 Keycloak 等 IdP，可讓我們將令牌的簽發、驗證及生命週期管理交由可信平台處理，從而專注於應用程式邏輯及用戶體驗。

為此，我們另有一個更 [進階的 Entra 章節](../../05-AdvancedTopics/mcp-security-entra/README.md)

## 檢查你是否理解

1. 身份驗證與授權有甚麼分別？
2. 持有令牌是否代表呼叫者可以呼叫所有工具？

身份驗證用來確認呼叫者的身份。授權則決定
該呼叫者可以執行甚麼操作。請逐一檢查每項工具的授權；單憑令牌並不
代表可以存取所有操作。

## 接下來

- 下一步： [MCP 的 OAuth](../../05-AdvancedTopics/mcp-oauth2-demo/README.md),
  其後是 [Microsoft Entra 安全性](../../05-AdvancedTopics/mcp-security-entra/README.md).
- 選修： [設定其他 MCP 主機](../12-mcp-hosts/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們力求準確，但請注意，自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議尋求專業人工翻譯。我們不對因使用本翻譯而引起的任何誤解或曲解承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->