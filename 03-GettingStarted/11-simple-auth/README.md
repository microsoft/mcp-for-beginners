# Simple auth

This lesson targets [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Level:** Intermediate. **Planning estimate:** 60–120 minutes, excluding setup.
**Prerequisite:** [MCP security](../../02-Security/README.md) and a working
local MCP server.

**Journey:** [Previous: MCP security](../../02-Security/README.md) |
[Next: OAuth for MCP](../../05-AdvancedTopics/mcp-oauth2-demo/README.md).

This lesson introduces credentials and token validation before the OAuth
lesson. An authorization server issues access tokens; the MCP server is a
resource server that validates them before granting access. The Python example
requires an external issuer. The TypeScript examples use local teaching
credentials and aren't a complete OAuth implementation.

## Auth, what do we mean?

Auth is short for authentication and authorization. The idea is that we need to do two things:

- **Authentication** establishes the identity of a caller.
- **Authorization**, is the process of finding out if a user should have access to these specific resources they're asking for, for example these orders or these products or whether they're allowed to read the content but not delete as another example.

## Credentials: how we tell the system who we are

A client presents a credential to a server. Examples include a password, API
key, or access token. An API key or bearer token doesn't necessarily identify
a particular person.

This involves sending it via a header called "Authorization" like so:

```http
Authorization: Bearer secret123
```

This shows a bearer credential in a toy example, not HTTP Basic authentication. Basic uses a different header form, `Authorization: Basic <base64(username:password)>`. Never hardcode either kind of secret in a real application. How the overall flow then works is in the following way:

The user asks the client for data. The client sends the request and its
credential to the server. The server either returns data or responds with
401 when the credential isn't valid.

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

Now that we understand how it works from a flow standpoint, how do we implement it? Well, most web servers have a concept called middleware, a piece of code that runs as part of the request that can verify credentials, and if credentials are valid can let the request pass through. If the request doesn't have valid credentials then you get an auth error. Let's see how this can be implemented:

**Python**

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
        required_scopes=["mcp:read"], validate_token_resource=True,
    ),
)
```

Here the SDK uses `JWTVerifier` to validate issuer-provided tokens and
requires the `mcp:read` scope. Once the server is running, a discovery request
without a credential receives a 401 challenge:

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

The SDK's authentication layer checks the token before the MCP handler runs.

**TypeScript**

This client sends a bearer token to the local teaching server:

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

The server below rejects missing or invalid credentials with 401. A valid
credential that lacks permission may receive 403.

## Exercise: Implement authentication

Lets take our knowledge and try implementing it. Here's the plan:

Server

- Create a web server and MCP instance.
- Implement a middleware for the server.

Client 

- Send web request, with credential, via header.

### -1- Create a web server and MCP instance

> [!NOTE]
> The TypeScript examples use modular SDK 2.4.0 with authenticated,
> self-contained `2026-07-28` requests. There is no initialization handshake
> or protocol session ID. See
> [What's Changed in MCP: The 2026-07-28 Specification](../../01-CoreConcepts/mcp-2026-07-28.md).

In our first step, we need to create the web server instance and the MCP Server.

**Python**

Create an MCP server with the Python SDK 2.3.0 authentication interfaces
and run its stateless HTTP app. Follow the
[basic sample setup](./code/basic/python/README.md) or
[solution setup](./solution/python/README.md) in a separate environment.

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

In this code we:

- Configure the verifier, required scope and protected resource metadata.
- Register a clock tool and run the server on loopback with Host and Origin checks.

**TypeScript**

Here we create an MCP Server instance.

```typescript
import { createMcpHandler, McpServer } from "@modelcontextprotocol/server";
import { toNodeHandler } from "@modelcontextprotocol/node";
```

Use `createMcpHandler` to construct a fresh server for each request. Authenticate before forwarding to `toNodeHandler`; do not store session transports:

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

The handler serves modern per-request HTTP. It does not initialize sessions or open standalone GET streams.

Let's move on to the next step of creating the middleware so we can validate the incoming credential.

### -2- Implement a middleware for the server

Let's get to the middleware portion next. Here we will create a middleware that looks for a credential in the `Authorization` header and validates it. If it's acceptable then the request will move on to do what it needs (e.g list tools, read a resource or whatever MCP functionality the client was asking for).

**Python**

The SDK supplies the authentication layer. With the server running, check a
request that omits the `Authorization` header:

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

Here we send a 401 unauthorized message as the client is failing authentication.

An invalid credential should also return 401 Unauthorized. A valid credential
without permission can receive 403 Forbidden. Configure the SDK verifier:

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
        required_scopes=["mcp:read"], validate_token_resource=True,
    ),
)
```

The `JWTVerifier` implementation in the solution validates the issuer,
audience, signature, expiry, and required claims using the issuer's JWKS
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

Keep credentials out of source code and configure the trusted issuer and
its keys through a trusted deployment configuration.

**TypeScript**

The Node HTTP server above checks credentials before forwarding requests.

We need to:

- Interact with the request variable to check the passed credential in the `Authorization` property.
- Validate the credential, and if so let the request continue and have the client's MCP request do what it should (e.g list tools, read resource or anything other MCP related).

First, require a server-side teaching token at startup:

```typescript
const token = process.env.MCP_TOKEN;
if (!token) throw new Error("Set MCP_TOKEN before starting the server");
```

Next, compare the request's credential and reject a missing or invalid one:

```typescript
const supplied = Buffer.from(req.headers.authorization ?? "");
if (supplied.length !== expected.length || !timingSafeEqual(supplied, expected)) {
  res.writeHead(401, { "WWW-Authenticate": 'Bearer realm="local-mcp-lesson"' }).end("Unauthorized");
  return;
}
```

An invalid credential returns 401. A valid credential with insufficient permission for an operation returns 403.

An accepted request proceeds to the MCP handler:

```typescript
// Only authenticated requests reach this adapter.
await handler(req, res);
```

We have set up the web server to accept a middleware to check the credential the client is hopefully sending us. What about the client itself?

### -3- Send web request with credential via header

We need to ensure the client is passing the credential through the header. As we're going to use an MCP client to do so, we need to figure out how that's done.

**Python**

For the client, we need to pass a header with our credential like so:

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

Note how we populate the `headers` property of the HTTP client like so `headers={"Authorization": f"Bearer {token}"}`. In the Python SDK 2.x, headers, timeouts and auth are configured on the `httpx2.AsyncClient` that you pass to `streamable_http_client`.

**TypeScript**

We can solve this in two steps:

1. Populate a configuration object with our credential.
2. Pass the configuration object to the transport.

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

Here you see above how we had to create an `options` object and place our headers under the `requestInit` property.

IMPORTANT: How do we improve it from here though? Well, the current implementation has some issues. First off, passing a credential like this is pretty risky unless you at minimum have HTTPS. Even then, the credential can be stolen so you need a system where you can easily revoke the token and add additional checks like where in the world is it coming from, does the request happen way too often (bot-like behavior), in short, there's a whole host of concerns. 

This local example is a starting point for learning, not a production
authentication design. Next, explore the JSON Web Token (JWT) format and the
additional checks a token-based design needs.

## JSON Web Tokens, JWT

A JWT contains claims and is often signed so a recipient can check its
integrity. A JWT alone doesn't authenticate a caller or guarantee secure
authorization:

- **Validate before use.** Check the signature, allowed algorithm, issuer,
  audience, expiry, and any other claims your policy requires. Decoding a token
  isn't validation.
- **Limit access.** Check scopes or roles for each operation. Claims don't
  automatically enforce permissions, and a signed payload isn't necessarily
  encrypted.
- **Protect credentials.** Use HTTPS outside local loopback, avoid sharing
  tokens, and use short lifetimes appropriate to the application.
- **Plan revocation.** A self-contained token doesn't automatically provide
  revocation or introspection. These require support from the identity system
  and resource server.

Identity providers can issue tokens as part of OAuth and OpenID Connect
flows. This local exercise shows token mechanics, not a complete OAuth flow.

## Exploring JWT validation

So, the changes we need to make at mile-high level are to:

- **Learn to construct a JWT token** and make it ready for being sent from client to server.
- **Validate a JWT token**, and if so, let the client have our resources.
- **Secure token storage**. How we store this token.
- **Protect the routes**. We need to protect the routes, in our case, we need to protect routes and specific MCP features.
- **Consider token renewal**. A production identity system may issue and rotate
  refresh tokens; this local exercise doesn't implement that flow.

### -1- Construct a JWT token

First off, a JWT token has the following parts:

- **header**, algorithm used and token type.
- **payload**, claims, like sub (the user or entity the token represents. In an auth scenario this is typically the userid), exp (when it expires) role (the role)
- **signature**, signed with a secret or private key.

For this, we will need to construct the header, payload and the encoded token.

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

In the above code we've:

- Signed a token using RS256 and a generated RSA private key.
- Added issuer, audience, subject, client ID, scope, issue time and expiry
  claims, then verified the token with the corresponding public key.

**TypeScript**

Here we will need some dependencies that will help us construct the JWT token.
Follow the [TypeScript solution guide](./solution/typescript/README.md) for
setup. Its generator prints the token and overwrites `.env`; save any
existing contents first, and don't share the token or commit the file.

Dependencies

```sh

npm install jsonwebtoken
npm install --save-dev @types/jsonwebtoken
```

Now that we have that in place, let's create the header, payload and through that create the encoded token.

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

    console.log('JWT:', token);
    fs.writeFileSync(path.join(process.cwd(), '.env'), `token=${token}\n`);
    // store to file .env as token=generated token
    console.log('Token stored to .env file');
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

This token is:

Signed using HS256
Valid for 1 hour
Includes claims like sub, name, admin, iat, and exp.

### -2- Validate a token

We will also need to validate a token, this is something we should do on the server to ensure what the client is sending us is in fact valid. There are many checks we should do here from validating its structure to its validity. You're also encouraged to add other checks to see if the user is in your system and more.

To validate a token, we need to decode it so we can read it and then start checking its validity:

**Python**

```python
# After defining demonstrate() from the JWT lab:
claims = demonstrate()
print(claims)
```

The `demonstrate` function verifies the signature with the public key and
checks the configured claims. Validation failures raise an exception.

**TypeScript**

Here we need to call `jwt.verify` to get a decoded version of the token that we can analyze further. If this call fails, that means the structure of the token is incorrect or it's no longer valid. 

```typescript
const claims = verifyToken(token);
if (!claims) throw new Error("Invalid or expired token");
```

NOTE: as mentioned previously, we should perform additional checks to ensure this token points out a user in our system and ensure the user has the rights it claims to have.

Next, let's look into role based access control, also known as RBAC.

## Adding role based access control

The idea is that we want to express that different roles have different permissions. For example, we assume an admin can do everything and that a normal user can do read/write and that a guest can only read. Therefore, here are some possible permission levels:

- Admin.Write 
- User.Read
- Guest.Read

Let's look at how we can implement such a control with middleware. Middlewares can be added per route as well as for all routes.

**Python**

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

There a few different ways to add the middleware like below:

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

This Node HTTP handler checks the token before forwarding each request.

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

The handler uses `verifyToken`, then checks a small hardcoded teaching-user
list and the `User.Read` scope. A real application needs trusted identity
data and authorization rules appropriate to each operation.

The client sends its generated JWT to the local handler:

```typescript
import { Client, StreamableHTTPClientTransport } from "@modelcontextprotocol/client";
import { config } from "dotenv";

config();
const token = process.env.token;
if (!token) throw new Error("Run npm run generate first to create a local JWT");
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

Now you have seen how middleware can be used for both authentication and authorization, what about MCP though, does it change how we do auth? Let's find out in the next section.

### -3- Add RBAC to MCP

Authorization may also need to differ by tool, resource, or prompt. For
example, the Python SDK makes the verified access token available in a tool
handler:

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

The TypeScript handler above checks `User.Read` for the whole endpoint; it
doesn't implement per-tool authorization. Add a request-specific check before
performing any privileged operation rather than relying on that endpoint
check alone.

### Summing up

Now that we discussed how to add support for RBAC in general and for MCP in particular, it's time to try to implement security on your own to ensure you understood the concepts presented to you.

## Assignment 1: Build an MCP server and client using a bearer credential

Here you will take what you've learnt in terms of sending credentials through headers.

## Solution 1

[Solution 1](./code/README.md)

## Assignment 2: Upgrade the solution from Assignment 1 to use JWT

Take the first solution but this time, let's improve upon it. 

Replace the local fixed bearer credential with the JWT exercise.

## Solution 2

[Solution 2](./solution/README.md)

## Challenge

Add the RBAC per tool that we describe in section "Add RBAC to MCP".

## Summary

This lesson introduces authentication, authorization, JSON Web Tokens (JWTs),
and role-based access control (RBAC). The local examples are teaching tools,
not a substitute for production identity and authorization controls.

We’ve built a solid foundation with custom JWTs, but as we scale, we’re moving toward a standards-based identity model. Adopting an IdP like Entra or Keycloak lets us offload token issuance, validation, and lifecycle management to a trusted platform — freeing us to focus on app logic and user experience.

For that, we have a more [advanced chapter on Entra](../../05-AdvancedTopics/mcp-security-entra/README.md)

## Check your understanding

1. What is the difference between authentication and authorization?
2. Does possessing a token mean a caller may invoke every tool?

Authentication establishes who the caller is. Authorization decides what
that caller may do. Check authorization for each tool; a token alone doesn't
grant access to every operation.

## What's Next

- Next: [OAuth for MCP](../../05-AdvancedTopics/mcp-oauth2-demo/README.md),
  followed by [Microsoft Entra security](../../05-AdvancedTopics/mcp-security-entra/README.md).
- Optional: [Set up other MCP hosts](../12-mcp-hosts/README.md).
