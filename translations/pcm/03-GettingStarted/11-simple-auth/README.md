# Simple authentication

Dis lesson dey target [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Level:** Intermediate. **Estimated time:** 60–120 minutes, setup no dey inside.
**Wetin you need sabi before:** [MCP security](../../02-Security/README.md) and make
local MCP server dey work.

**Journey:** [Previous: MCP security](../../02-Security/README.md) |
[Next: OAuth for MCP](../../05-AdvancedTopics/mcp-oauth2-demo/README.md).

Dis lesson introduce credentials and token validation before di OAuth
lesson. Authorization server dey issue access tokens; MCP server na
resource server wey dey validate dem before e allow access. Di Python example
need external issuer. Di TypeScript examples use local teaching
credentials and dem no be complete OAuth implementation.

## Wetin we mean by auth?

Auth na short form for authentication and authorization. Di idea be say we need do two things:

- **Authentication** dey confirm who caller be.
- **Authorization**, na di process of checking whether user suppose get access to di exact resources wey dem dey request, like dese orders or products, or whether dem fit read di content but no fit delete am.

## Credentials: how we tell di system who we be

Client dey show credential give server. Examples na password, API
key, or access token. API key or bearer token no necessarily identify
one particular person.

Dis one involve sending am through header wey dem call "Authorization", like dis:

```http
Authorization: Bearer secret123
```

Dis one show bearer credential for simple example, e no be HTTP Basic authentication. Basic dey use different header format, `Authorization: Basic <base64(username:password)>`. No ever hardcode any kind secret for real application. Di whole flow dey work like dis:

User dey ask client for data. Client dey send request and e
credential go server. Server go either return data or respond with
401 if di credential no valid.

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

Authentication layer dey check credentials before MCP handler run.
Di [Python exercise](#-2--implement-a-middleware-for-the-server) dey configure
di SDK to validate tokens wey issuer provide and require di `Admin.Write` scope.
E still check say request wey no get credentials receive 401 challenge.
Di [TypeScript client exercise](#-3--send-web-request-with-credential-via-header)
dey send bearer token go local teaching server.

Di Python basic sample need `mcp:read` instead; request token wey get di
scope wey di server wey you dey run require.

Server dey reject missing or invalid credentials with 401. Credential wey valid
but no get permission fit receive 403.

## Exercise: Make authentication work

Make we use wetin we don learn try implement am. Na di plan be dis:

Server

- Create web server and MCP instance.
- Implement middleware for di server.

Client 

- Send web request with credential through header.

### -1- Create web server and MCP instance

> [!NOTE]
> Di TypeScript examples dey use modular SDK 2.4.0 with authenticated,
> self-contained `2026-07-28` requests. No initialization handshake
> or protocol session ID dey. See
> [Wetin don change for MCP: Di 2026-07-28 Specification](../../01-CoreConcepts/mcp-2026-07-28.md).

For di first step, we need create web server instance and MCP Server.

**Python**

Create MCP server with Python SDK 2.3.0 authentication interfaces
and run di stateless HTTP app. Follow di
[basic sample setup](./code/basic/python/README.md) or
[solution setup](./solution/python/README.md) for separate environment.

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

For dis code we:

- Configure verifier, required scope and protected resource metadata.
- Register clock tool and run di server on loopback with Host and Origin checks.

**TypeScript**

Na here we dey create MCP Server instance.

```typescript
import { createMcpHandler, McpServer } from "@modelcontextprotocol/server";
import { toNodeHandler } from "@modelcontextprotocol/node";
```

Use `createMcpHandler` to create fresh server for every request. Authenticate before forwarding to `toNodeHandler`; no store session transports:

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

Di handler dey serve modern HTTP per request. E no dey initialize sessions or open standalone GET streams.

Next, validate di credential wey come in before you handle MCP requests.

### -2- Implement middleware for di server

Di authentication layer dey check di `Authorization` header before request
fit list tools, read resource or call another MCP feature. Python SDK
get dis layer; di TypeScript example dey do im own local token check.

**Python**

Di SDK dey provide authentication layer. As di server dey run, check
request wey no include di `Authorization` header:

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

For here, we dey send 401 unauthorized message because client no pass authentication.

Invalid credential suppose still return 401 Unauthorized. Valid credential
wey no get permission fit receive 403 Forbidden. Configure di SDK verifier:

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

Di `JWTVerifier` implementation wey dey inside solution dey validate issuer,
audience, signature, expiry, and required claims with issuer JWKS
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

No put credentials for source code; configure trusted issuer and
im keys through trusted deployment configuration.

**TypeScript**

Di Node HTTP server wey dey above dey check credentials before e forward requests.

We need to:

- Use request variable to check di credential wey dem pass for di `Authorization` property.
- Validate di credential, and if e valid, make request continue so di client's MCP request fit do wetin e suppose do (for example, list tools, read resource or anything wey concern MCP).

First, require teaching token for server side when e start:

```typescript
const token = process.env.MCP_TOKEN;
if (!token) throw new Error("Set MCP_TOKEN before starting the server");
```

Next, compare di request credential and reject am if e dey missing or e no valid:

```typescript
const supplied = Buffer.from(req.headers.authorization ?? "");
if (supplied.length !== expected.length || !timingSafeEqual(supplied, expected)) {
  res.writeHead(401, { "WWW-Authenticate": 'Bearer realm="local-mcp-lesson"' }).end("Unauthorized");
  return;
}
```

Invalid credential dey return 401. Valid credential wey no get enough permission for operation dey return 403.

If dem accept request, e go continue go MCP handler:

```typescript
// Only authenticated requests reach this adapter.
await handler(req, res);
```

We don set up web server to accept middleware wey go check di credential wey we hope say client dey send. Wetin about di client itself?

### -3- Send web request with credential through header

We need make sure say client dey pass credential through header. Since we go use MCP client for am, we need find out how to do am.

**Python**

For di client, we need pass header wey get our credential, like dis:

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

Notice how we dey fill di `headers` property of HTTP client like dis `headers={"Authorization": f"Bearer {token}"}`. For Python SDK 2.x, you dey configure headers, timeouts and auth on di `httpx2.AsyncClient` wey you pass give `streamable_http_client`.

**TypeScript**

We fit solve dis with two steps:

1. Fill configuration object with our credential.
2. Pass configuration object go transport.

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

For here, you fit see above say we need create `options` object and put our headers under di `requestInit` property.

IMPORTANT: But how we fit improve am from here? Well, di current implementation get some wahala. First, e risky well well to pass credential like dis unless you get HTTPS at least. Even then, person fit steal di credential, so you need system wey make am easy to revoke token and add more checks, like where e dey come from for di world and whether request dey happen too often (bot-like behavior), in short, plenty things dey to worry about. 

Dis local example na starting point to learn, no be production
authentication design. Next, explore JSON Web Token (JWT) format and di
extra checks wey token-based design need.

## JSON Web Tokens, JWT

JWT get claims and dem dey often sign am so recipient fit check im
integrity. JWT by itself no authenticate caller or guarantee secure
authorization:

- **Validate before use.** Check signature, allowed algorithm, issuer,
  audience, expiry, and any other claims wey your policy require. To decode token
  no mean say you don validate am.
- **Limit access.** Check scopes or roles for every operation. Claims no
  automatically enforce permissions, and signed payload no necessarily
  mean say dem encrypt am.
- **Protect credentials.** Use HTTPS outside local loopback, no share
  tokens, and use short lifetimes wey fit di application.
- **Plan how to revoke am.** Self-contained token no automatically provide
  revocation or introspection. Di identity system and resource server
  need support am.

Identity providers fit issue tokens as part of OAuth and OpenID Connect
flows. Dis local exercise show how tokens work, e no be complete OAuth flow.

## Explore JWT validation

So, di main changes we need make na to:

- **Learn how to construct JWT token** and prepare am make client fit send am go server.
- **Validate JWT token**, and if e valid, make client get access to our resources.
- **Store token securely**. How we go store dis token.
- **Protect di routes**. We need protect di routes; for our case, we need protect routes and specific MCP features.
- **Think about token renewal**. Production identity system fit issue and rotate
  refresh tokens; dis local exercise no implement dat flow.

### -1- Construct JWT token

First, JWT token get dese parts:

- **header**, algorithm wey dem use and token type.
- **payload**, claims, like sub (di user or entity wey token represent. For auth, dis one na usually userid), exp (when e go expire) role (di role)
- **signature**, wey dem sign with secret or private key.

For dis, we go need construct header, payload and encoded token.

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

For di code wey dey above, we don:

- Sign token with RS256 and RSA private key wey we generate.
- Add issuer, audience, subject, client ID, scope, issue time and expiry
  claims, then verify di token with di public key wey match am.

**TypeScript**

For here, we go need some dependencies wey go help us construct JWT token.
Follow di [TypeScript solution guide](./solution/typescript/README.md) for
setup. Im generator dey replace `.env.token` without printing di token or
changing `.env`. No share di token or commit di file.
For POSIX systems, di generator dey limit access to new and existing token files to
owner only before e write. For Windows, set di file ACL yourself;
POSIX mode bits no provide Windows ACL protection.

Dependencies

```sh

npm install jsonwebtoken
npm install --save-dev @types/jsonwebtoken
```

Now we don set dat up, make we create header and payload, then use dem to create encoded token.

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

Dis token na:

Dem sign am with HS256
E valid for 1 hour
E include claims like sub, name, admin, iat, and exp.

### -2- Validate token

We go still need validate token. We suppose do dis for server to make sure say wetin client dey send us really valid. We fit do plenty checks here, from checking im structure to checking whether e valid. We still encourage you add other checks to confirm say user dey your system and more.

To validate token, we need decode am so we fit read am, then start checking whether e valid:

**Python**

```python
# After defining demonstrate() from the JWT lab:
claims = demonstrate()
print(claims)
```

Di `demonstrate` function dey verify signature with public key and
check di claims wey dem configure. Validation failure dey raise exception.

**TypeScript**

For here, we need call `jwt.verify` to get decoded version of token wey we fit analyze further. If dis call fail, e mean say di token structure no correct or di token don expire. 

```typescript
const claims = verifyToken(token);
if (!claims) throw new Error("Invalid or expired token");
```

NOTE: as we don mention before, we suppose do extra checks to make sure say dis token dey point to user wey dey our system and confirm say user get di rights wey e claim to get.

Next, make we look into role-based access control, wey dem also dey call RBAC.

## Add role-based access control

Di idea na to show say different roles get different permissions. For example, we assume say admin fit do everything, normal user fit read/and write, and guest fit only read. So, na some possible permission levels be dese:

- Admin.Write 
- User.Read
- Guest.Read

Roles and OAuth scopes no be di same thing: identity system fit map roles to
scopes, but di examples wey follow dey check scopes; dem no implement dat
mapping. Check wey cover whole endpoint go apply to every request; more detailed
authorization still need apply to individual operations.

**Python**

Di [verifier configuration wey dey earlier](#-2--implement-a-middleware-for-the-server)
dey use `required_scopes=["Admin.Write"]` for di whole endpoint. Change dis
setting to require different scope. Dis one no be permission check for each tool.

Run di server locally with Host and Origin validation:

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

Dis Node HTTP handler dey check token before e forward every request.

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

Handler dey use `verifyToken`, then e check small hardcoded teaching-user
list and the `User.Read` scope. Real application need trusted identity
data and authorization rules wey fit each operation.

Client dey send im generated JWT to the local handler:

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

Next, check authorization for one particular MCP tool.

### -3- Add RBAC to MCP

Authorization fit still need to differ by tool, resource, or prompt. This
example dey check token scope, e no check role directly. System wey dey use roles go
still need trusted mapping from roles to permissions. Python SDK dey make the
verified access token available inside a tool handler:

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

The TypeScript handler wey dey above dey check `User.Read` for the whole endpoint; e
no dey do authorization per tool. Add check for each request before
you do any privileged operation, instead of relying only on that endpoint
check.

### Make we sum am up

Try apply the authentication and scope checks for the assignments below.

## Assignment 1: Build MCP server and client wey dey use bearer credential

For here, you go use wetin you don learn about sending credentials through headers.

## Solution 1

[Solution 1](./code/README.md)

## Assignment 2: Upgrade the solution from Assignment 1 to use JWT

Use the first solution, but this time, make we improve am. 

Replace the local fixed bearer credential with the JWT exercise.

## Solution 2

[Solution 2](./solution/README.md)

## Challenge

Add per-tool scope checks like the ones for "Add RBAC to MCP". For role-based
access control, also define and enforce trusted mapping from roles to permissions.

## Summary

This lesson introduce authentication, authorization, JSON Web Tokens (JWTs),
and role-based access control (RBAC). The local examples na teaching tools,
dem no replace production identity and authorization controls.

We don build strong foundation with custom JWTs, but as we dey scale, we dey move toward identity model wey follow standards. If we adopt an IdP like Entra or Keycloak, we fit hand over token issuance, validation, and lifecycle management to trusted platform — so we fit focus on app logic and user experience.

For dat, we get one more [advanced chapter about Entra](../../05-AdvancedTopics/mcp-security-entra/README.md)

## Check wetin you understand

1. Wetin be the difference between authentication and authorization?
2. If person get token, e mean say e fit use every tool?

Authentication show who the caller be. Authorization decide wetin
that caller fit do. Check authorization for each tool; token alone no
give access to every operation.

## Wetin Go Follow

- Next: [OAuth for MCP](../../05-AdvancedTopics/mcp-oauth2-demo/README.md),
  wey go follow am [Microsoft Entra security](../../05-AdvancedTopics/mcp-security-entra/README.md).
- Optional: [Set up other MCP hosts](../12-mcp-hosts/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dis document don translate wit AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). Even tho we dey try make am correct, abeg make you know say automated translation fit get errors or mistakes. Di original document for dia own language na im be di correct source. For important info, make person wey sabi human translation do am. We no go responsible for any misunderstanding or wrong understanding wey fit happen because of dis translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->