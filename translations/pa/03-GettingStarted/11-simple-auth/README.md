# ਸਧਾਰਣ ਪ੍ਰਮਾਣੀਕਰਨ

ਇਹ ਪਾਠ ਨਿਸ਼ਾਨਾ ਬਣਾਉਂਦਾ ਹੈ [MCP ਨਿਰਧਾਰਨ 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**ਪੱਧਰ:** ਦਰਮਿਆਨਾ। **ਯੋਜਨਾਬੱਧ ਸਮਾਂ:** 60–120 ਮਿੰਟ, ਸੈੱਟਅੱਪ ਤੋਂ ਬਿਨਾਂ।
**ਪੂਰਵ-ਸ਼ਰਤ:** [MCP ਸੁਰੱਖਿਆ](../../02-Security/README.md) ਅਤੇ ਚੱਲਦਾ ਹੋਇਆ
ਸਥਾਨਕ MCP ਸਰਵਰ।

**ਸਿੱਖਣ ਦਾ ਸਫ਼ਰ:** [ਪਿਛਲਾ: MCP ਸੁਰੱਖਿਆ](../../02-Security/README.md) |
[ਅਗਲਾ: MCP ਲਈ OAuth](../../05-AdvancedTopics/mcp-oauth2-demo/README.md).

ਇਹ ਪਾਠ OAuth ਪਾਠ ਤੋਂ ਪਹਿਲਾਂ ਪ੍ਰਮਾਣ-ਪੱਤਰਾਂ ਅਤੇ ਟੋਕਨ ਦੀ ਜਾਂਚ ਦੀ ਜਾਣ-ਪਛਾਣ ਕਰਵਾਉਂਦਾ ਹੈ।
ਇੱਕ ਅਧਿਕਾਰ ਸਰਵਰ ਐਕਸੈੱਸ ਟੋਕਨ ਜਾਰੀ ਕਰਦਾ ਹੈ; MCP ਸਰਵਰ ਇੱਕ
ਸਰੋਤ ਸਰਵਰ ਹੈ ਜੋ ਐਕਸੈੱਸ ਦੇਣ ਤੋਂ ਪਹਿਲਾਂ ਉਹਨਾਂ ਦੀ ਜਾਂਚ ਕਰਦਾ ਹੈ। Python ਉਦਾਹਰਨ
ਲਈ ਬਾਹਰੀ ਜਾਰੀਕਰਤਾ ਦੀ ਲੋੜ ਹੈ। TypeScript ਉਦਾਹਰਨਾਂ ਸਥਾਨਕ ਸਿੱਖਿਆਤਮਕ
ਪ੍ਰਮਾਣ-ਪੱਤਰ ਵਰਤਦੀਆਂ ਹਨ ਅਤੇ ਪੂਰਾ OAuth ਲਾਗੂਕਰਨ ਨਹੀਂ ਹਨ।

## ਪ੍ਰਮਾਣੀਕਰਨ ਤੋਂ ਸਾਡਾ ਕੀ ਮਤਲਬ ਹੈ?

Auth, authentication ਅਤੇ authorization ਦਾ ਸੰਖੇਪ ਹੈ। ਵਿਚਾਰ ਇਹ ਹੈ ਕਿ ਸਾਨੂੰ ਦੋ ਕੰਮ ਕਰਨੇ ਹਨ:

- **ਪਛਾਣ ਦੀ ਪੁਸ਼ਟੀ** ਕਾਲ ਕਰਨ ਵਾਲੇ ਦੀ ਪਛਾਣ ਸਥਾਪਤ ਕਰਦੀ ਹੈ।
- **ਅਧਿਕਾਰ ਨਿਰਧਾਰਨ**, ਇਹ ਪਤਾ ਲਗਾਉਣ ਦੀ ਪ੍ਰਕਿਰਿਆ ਹੈ ਕਿ ਕਿਸੇ ਵਰਤੋਂਕਾਰ ਨੂੰ ਉਹਨਾਂ ਖ਼ਾਸ ਸਰੋਤਾਂ ਤੱਕ ਪਹੁੰਚ ਮਿਲਣੀ ਚਾਹੀਦੀ ਹੈ ਜਾਂ ਨਹੀਂ ਜਿਨ੍ਹਾਂ ਦੀ ਉਹ ਮੰਗ ਕਰ ਰਿਹਾ ਹੈ—ਮਿਸਾਲ ਵਜੋਂ ਇਹਨਾਂ ਆਰਡਰਾਂ ਜਾਂ ਉਤਪਾਦਾਂ ਤੱਕ, ਜਾਂ ਕੀ ਉਸਨੂੰ ਸਮੱਗਰੀ ਪੜ੍ਹਨ ਦੀ ਇਜਾਜ਼ਤ ਹੈ ਪਰ ਮਿਟਾਉਣ ਦੀ ਨਹੀਂ।

## ਪ੍ਰਮਾਣ-ਪੱਤਰ: ਅਸੀਂ ਸਿਸਟਮ ਨੂੰ ਕਿਵੇਂ ਦੱਸਦੇ ਹਾਂ ਕਿ ਅਸੀਂ ਕੌਣ ਹਾਂ

ਇੱਕ ਕਲਾਇੰਟ ਸਰਵਰ ਨੂੰ ਪ੍ਰਮਾਣ-ਪੱਤਰ ਦਿੰਦਾ ਹੈ। ਉਦਾਹਰਨਾਂ ਵਿੱਚ ਪਾਸਵਰਡ, API
ਕੁੰਜੀ ਜਾਂ ਐਕਸੈੱਸ ਟੋਕਨ ਸ਼ਾਮਲ ਹਨ। API ਕੁੰਜੀ ਜਾਂ ਬੇਅਰਰ ਟੋਕਨ ਲਾਜ਼ਮੀ ਤੌਰ 'ਤੇ
ਕਿਸੇ ਖ਼ਾਸ ਵਿਅਕਤੀ ਦੀ ਪਛਾਣ ਨਹੀਂ ਦੱਸਦਾ।

ਇਸ ਵਿੱਚ ਇਸਨੂੰ "Authorization" ਨਾਮਕ ਹੈਡਰ ਰਾਹੀਂ ਇਸ ਤਰ੍ਹਾਂ ਭੇਜਣਾ ਸ਼ਾਮਲ ਹੈ:

```http
Authorization: Bearer secret123
```

ਇਹ ਇੱਕ ਸਧਾਰਣ ਉਦਾਹਰਨ ਵਿੱਚ ਬੇਅਰਰ ਪ੍ਰਮਾਣ-ਪੱਤਰ ਦਿਖਾਉਂਦਾ ਹੈ, HTTP Basic ਪ੍ਰਮਾਣੀਕਰਨ ਨਹੀਂ। Basic ਵਿੱਚ ਹੈਡਰ ਦਾ ਰੂਪ ਵੱਖਰਾ ਹੁੰਦਾ ਹੈ, `Authorization: Basic <base64(username:password)>`। ਅਸਲ ਐਪਲੀਕੇਸ਼ਨ ਵਿੱਚ ਕਿਸੇ ਵੀ ਕਿਸਮ ਦੇ ਗੁਪਤ ਮੁੱਲ ਨੂੰ ਕੋਡ ਵਿੱਚ ਕਦੇ ਵੀ ਸਿੱਧਾ ਨਾ ਲਿਖੋ। ਫਿਰ ਸਮੁੱਚਾ ਪ੍ਰਵਾਹ ਇਸ ਤਰ੍ਹਾਂ ਕੰਮ ਕਰਦਾ ਹੈ:

ਵਰਤੋਂਕਾਰ ਕਲਾਇੰਟ ਤੋਂ ਡਾਟਾ ਮੰਗਦਾ ਹੈ। ਕਲਾਇੰਟ ਆਪਣੀ ਬੇਨਤੀ ਅਤੇ
ਪ੍ਰਮਾਣ-ਪੱਤਰ ਸਰਵਰ ਨੂੰ ਭੇਜਦਾ ਹੈ। ਸਰਵਰ ਜਾਂ ਤਾਂ ਡਾਟਾ ਵਾਪਸ ਕਰਦਾ ਹੈ ਜਾਂ
ਜਦੋਂ ਪ੍ਰਮਾਣ-ਪੱਤਰ ਵੈਧ ਨਹੀਂ ਹੁੰਦਾ ਤਾਂ 401 ਨਾਲ ਜਵਾਬ ਦਿੰਦਾ ਹੈ।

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

MCP ਹੈਂਡਲਰ ਚੱਲਣ ਤੋਂ ਪਹਿਲਾਂ ਪ੍ਰਮਾਣੀਕਰਨ ਪਰਤ ਪ੍ਰਮਾਣ-ਪੱਤਰਾਂ ਦੀ ਜਾਂਚ ਕਰਦੀ ਹੈ।
ਇਹ [Python ਅਭਿਆਸ](#-2--implement-a-middleware-for-the-server) ਸੈੱਟ ਕਰਦਾ ਹੈ
SDK ਨੂੰ ਜਾਰੀਕਰਤਾ ਵੱਲੋਂ ਦਿੱਤੇ ਟੋਕਨਾਂ ਦੀ ਜਾਂਚ ਕਰਨ ਅਤੇ ਲਾਜ਼ਮੀ `Admin.Write` ਸਕੋਪ ਦੀ ਮੰਗ ਕਰਨ ਲਈ।
ਇਹ ਵੀ ਜਾਂਚਦਾ ਹੈ ਕਿ ਬਿਨਾਂ ਪ੍ਰਮਾਣ-ਪੱਤਰ ਵਾਲੀ ਬੇਨਤੀ ਨੂੰ 401 ਚੈਲੈਂਜ ਮਿਲਦਾ ਹੈ।
ਇਹ [TypeScript ਕਲਾਇੰਟ ਅਭਿਆਸ](#-3--send-web-request-with-credential-via-header)
ਸਥਾਨਕ ਸਿੱਖਿਆਤਮਕ ਸਰਵਰ ਨੂੰ ਬੇਅਰਰ ਟੋਕਨ ਭੇਜਦਾ ਹੈ।

Python ਦਾ Basic ਨਮੂਨਾ ਇਸ ਦੀ ਬਜਾਏ `mcp:read` ਦੀ ਮੰਗ ਕਰਦਾ ਹੈ; ਚੱਲ ਰਹੇ ਸਰਵਰ ਲਈ ਲੋੜੀਂਦੇ
ਸਕੋਪ ਵਾਲਾ ਟੋਕਨ ਮੰਗੋ।

ਸਰਵਰ ਗੁੰਮ ਜਾਂ ਅਵੈਧ ਪ੍ਰਮਾਣ-ਪੱਤਰਾਂ ਨੂੰ 401 ਨਾਲ ਰੱਦ ਕਰਦਾ ਹੈ। ਵੈਧ ਪ੍ਰਮਾਣ-ਪੱਤਰ
ਜਿਸ ਕੋਲ ਇਜਾਜ਼ਤ ਨਹੀਂ, ਉਸਨੂੰ 403 ਮਿਲ ਸਕਦਾ ਹੈ।

## ਅਭਿਆਸ: ਪ੍ਰਮਾਣੀਕਰਨ ਲਾਗੂ ਕਰੋ

ਆਓ ਆਪਣੇ ਗਿਆਨ ਨੂੰ ਅਮਲ ਵਿੱਚ ਲਿਆਉਣ ਦੀ ਕੋਸ਼ਿਸ਼ ਕਰੀਏ। ਇਹ ਯੋਜਨਾ ਹੈ:

ਸਰਵਰ

- ਇੱਕ ਵੈੱਬ ਸਰਵਰ ਅਤੇ MCP ਇੰਸਟੈਂਸ ਬਣਾਓ।
- ਸਰਵਰ ਲਈ ਮਿਡਲਵੇਅਰ ਲਾਗੂ ਕਰੋ।

ਕਲਾਇੰਟ 

- ਹੈਡਰ ਰਾਹੀਂ ਪ੍ਰਮਾਣ-ਪੱਤਰ ਸਮੇਤ ਵੈੱਬ ਬੇਨਤੀ ਭੇਜੋ।

### -1- ਵੈੱਬ ਸਰਵਰ ਅਤੇ MCP ਇੰਸਟੈਂਸ ਬਣਾਓ

> [!NOTE]
> TypeScript ਉਦਾਹਰਨਾਂ authenticated,
> ਸਵੈ-ਨਿਰਭਰ `2026-07-28` ਬੇਨਤੀਆਂ ਵਾਲਾ modular SDK 2.4.0 ਵਰਤਦੀਆਂ ਹਨ। ਇੱਥੇ ਕੋਈ initialization handshake
> ਜਾਂ protocol session ID ਨਹੀਂ ਹੈ। ਵੇਖੋ
> [MCP ਵਿੱਚ ਕੀ ਬਦਲਿਆ: 2026-07-28 ਨਿਰਧਾਰਨ](../../01-CoreConcepts/mcp-2026-07-28.md).

ਪਹਿਲੇ ਕਦਮ ਵਿੱਚ ਸਾਨੂੰ ਵੈੱਬ ਸਰਵਰ ਇੰਸਟੈਂਸ ਅਤੇ MCP ਸਰਵਰ ਬਣਾਉਣੇ ਹਨ।

**Python**

Python SDK 2.3.0 ਦੇ authentication interfaces ਨਾਲ MCP ਸਰਵਰ ਬਣਾਓ
ਅਤੇ ਇਸਦੀ stateless HTTP ਐਪ ਚਲਾਓ।
[ਮੁੱਢਲੇ ਨਮੂਨੇ ਵਾਲਾ ਸੈੱਟਅੱਪ](./code/basic/python/README.md) ਜਾਂ
[ਹੱਲ ਵਾਲਾ ਸੈੱਟਅੱਪ](./solution/python/README.md) ਇੱਕ ਵੱਖਰੇ ਵਾਤਾਵਰਣ ਵਿੱਚ ਅਪਣਾਓ।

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

ਇਸ ਕੋਡ ਵਿੱਚ ਅਸੀਂ:

- verifier, ਲੋੜੀਂਦਾ scope ਅਤੇ protected resource metadata ਸੈੱਟ ਕਰਦੇ ਹਾਂ।
- ਇੱਕ clock tool ਰਜਿਸਟਰ ਕਰਦੇ ਹਾਂ ਅਤੇ Host ਤੇ Origin ਦੀ ਜਾਂਚ ਨਾਲ ਸਰਵਰ ਨੂੰ loopback 'ਤੇ ਚਲਾਉਂਦੇ ਹਾਂ।

**TypeScript**

ਇੱਥੇ ਅਸੀਂ ਇੱਕ MCP Server ਇੰਸਟੈਂਸ ਬਣਾਉਂਦੇ ਹਾਂ।

```typescript
import { createMcpHandler, McpServer } from "@modelcontextprotocol/server";
import { toNodeHandler } from "@modelcontextprotocol/node";
```

ਵਰਤੋ `createMcpHandler` ਹਰ ਬੇਨਤੀ ਲਈ ਨਵਾਂ ਸਰਵਰ ਬਣਾਉਣ ਵਾਸਤੇ। ਅੱਗੇ ਭੇਜਣ ਤੋਂ ਪਹਿਲਾਂ ਪ੍ਰਮਾਣਿਤ ਕਰੋ `toNodeHandler`ਨੂੰ; session transports ਸੰਭਾਲ ਕੇ ਨਾ ਰੱਖੋ:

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

ਹੈਂਡਲਰ ਆਧੁਨਿਕ, ਹਰ-ਬੇਨਤੀ HTTP ਸੇਵਾ ਦਿੰਦਾ ਹੈ। ਇਹ sessions ਸ਼ੁਰੂ ਨਹੀਂ ਕਰਦਾ ਅਤੇ ਵੱਖਰੀਆਂ GET streams ਨਹੀਂ ਖੋਲ੍ਹਦਾ।

ਅੱਗੇ, MCP ਬੇਨਤੀਆਂ ਸੰਭਾਲਣ ਤੋਂ ਪਹਿਲਾਂ ਆਉਣ ਵਾਲੇ ਪ੍ਰਮਾਣ-ਪੱਤਰ ਦੀ ਜਾਂਚ ਕਰੋ।

### -2- ਸਰਵਰ ਲਈ ਮਿਡਲਵੇਅਰ ਲਾਗੂ ਕਰੋ

ਪ੍ਰਮਾਣੀਕਰਨ ਪਰਤ `Authorization` ਹੈਡਰ ਦੀ ਜਾਂਚ ਕਰਦੀ ਹੈ, ਇਸ ਤੋਂ ਪਹਿਲਾਂ ਕਿ ਕੋਈ ਬੇਨਤੀ
tools ਦੀ ਸੂਚੀ ਬਣਾ ਸਕੇ, ਸਰੋਤ ਪੜ੍ਹ ਸਕੇ ਜਾਂ MCP ਦੀ ਕੋਈ ਹੋਰ ਵਿਸ਼ੇਸ਼ਤਾ ਵਰਤ ਸਕੇ। Python SDK
ਇਹ ਪਰਤ ਦਿੰਦਾ ਹੈ; TypeScript ਉਦਾਹਰਨ ਆਪਣੀ ਸਥਾਨਕ ਟੋਕਨ ਜਾਂਚ ਕਰਦੀ ਹੈ।

**Python**

SDK ਪ੍ਰਮਾਣੀਕਰਨ ਪਰਤ ਦਿੰਦਾ ਹੈ। ਸਰਵਰ ਚੱਲਣ 'ਤੇ, ਅਜਿਹੀ
ਬੇਨਤੀ ਜਾਂਚੋ ਜਿਸ ਵਿੱਚ `Authorization` ਹੈਡਰ ਨਾ ਹੋਵੇ:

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

ਇੱਥੇ ਅਸੀਂ 401 unauthorized ਸੁਨੇਹਾ ਭੇਜਦੇ ਹਾਂ ਕਿਉਂਕਿ ਕਲਾਇੰਟ ਪ੍ਰਮਾਣੀਕਰਨ ਵਿੱਚ ਅਸਫਲ ਹੋ ਰਿਹਾ ਹੈ।

ਅਵੈਧ ਪ੍ਰਮਾਣ-ਪੱਤਰ ਲਈ ਵੀ 401 Unauthorized ਵਾਪਸ ਆਉਣਾ ਚਾਹੀਦਾ ਹੈ। ਵੈਧ ਪ੍ਰਮਾਣ-ਪੱਤਰ
ਜਿਸ ਕੋਲ ਇਜਾਜ਼ਤ ਨਾ ਹੋਵੇ, ਉਸਨੂੰ 403 Forbidden ਮਿਲ ਸਕਦਾ ਹੈ। SDK verifier ਸੈੱਟ ਕਰੋ:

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

ਹੱਲ ਵਿੱਚ ਦਿੱਤਾ `JWTVerifier` implementation ਜਾਰੀਕਰਤਾ,
audience, signature, ਮਿਆਦ ਅਤੇ ਲੋੜੀਂਦੇ ਦਾਅਵਿਆਂ ਦੀ ਜਾਂਚ ਜਾਰੀਕਰਤਾ ਦੇ JWKS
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

ਪ੍ਰਮਾਣ-ਪੱਤਰਾਂ ਨੂੰ ਸਰੋਤ ਕੋਡ ਤੋਂ ਬਾਹਰ ਰੱਖੋ ਅਤੇ ਭਰੋਸੇਯੋਗ ਜਾਰੀਕਰਤਾ ਤੇ
ਇਸ ਦੀਆਂ ਕੁੰਜੀਆਂ ਭਰੋਸੇਯੋਗ deployment configuration ਰਾਹੀਂ ਸੈੱਟ ਕਰੋ।

**TypeScript**

ਉੱਪਰ ਦਿੱਤਾ Node HTTP ਸਰਵਰ ਬੇਨਤੀਆਂ ਅੱਗੇ ਭੇਜਣ ਤੋਂ ਪਹਿਲਾਂ ਪ੍ਰਮਾਣ-ਪੱਤਰਾਂ ਦੀ ਜਾਂਚ ਕਰਦਾ ਹੈ।

ਸਾਨੂੰ ਇਹ ਕਰਨਾ ਹੈ:

- ਬੇਨਤੀ ਵਾਲੇ variable ਨਾਲ ਦਿੱਤੇ ਪ੍ਰਮਾਣ-ਪੱਤਰ ਦੀ ਜਾਂਚ ਕਰੋ, ਜੋ `Authorization` property ਵਿੱਚ ਹੈ।
- ਪ੍ਰਮਾਣ-ਪੱਤਰ ਦੀ ਜਾਂਚ ਕਰੋ; ਜੇ ਵੈਧ ਹੋਵੇ, ਤਾਂ ਬੇਨਤੀ ਨੂੰ ਅੱਗੇ ਜਾਣ ਦਿਓ ਅਤੇ ਕਲਾਇੰਟ ਦੀ MCP ਬੇਨਤੀ ਨੂੰ ਆਪਣਾ ਕੰਮ ਕਰਨ ਦਿਓ (ਜਿਵੇਂ tools ਦੀ ਸੂਚੀ ਬਣਾਉਣਾ, ਸਰੋਤ ਪੜ੍ਹਨਾ ਜਾਂ MCP ਨਾਲ ਸਬੰਧਤ ਕੋਈ ਹੋਰ ਕੰਮ).

ਪਹਿਲਾਂ, ਸ਼ੁਰੂਆਤ ਵੇਲੇ ਸਰਵਰ-ਪਾਸੇ ਵਾਲਾ ਸਿੱਖਿਆਤਮਕ ਟੋਕਨ ਲਾਜ਼ਮੀ ਕਰੋ:

```typescript
const token = process.env.MCP_TOKEN;
if (!token) throw new Error("Set MCP_TOKEN before starting the server");
```

ਅੱਗੇ, ਬੇਨਤੀ ਦੇ ਪ੍ਰਮਾਣ-ਪੱਤਰ ਦੀ ਤੁਲਨਾ ਕਰੋ ਅਤੇ ਗੁੰਮ ਜਾਂ ਅਵੈਧ ਹੋਣ 'ਤੇ ਰੱਦ ਕਰੋ:

```typescript
const supplied = Buffer.from(req.headers.authorization ?? "");
if (supplied.length !== expected.length || !timingSafeEqual(supplied, expected)) {
  res.writeHead(401, { "WWW-Authenticate": 'Bearer realm="local-mcp-lesson"' }).end("Unauthorized");
  return;
}
```

ਅਵੈਧ ਪ੍ਰਮਾਣ-ਪੱਤਰ 401 ਦਿੰਦਾ ਹੈ। ਕਿਸੇ ਕਾਰਵਾਈ ਲਈ ਨਾਕਾਫ਼ੀ ਇਜਾਜ਼ਤ ਵਾਲਾ ਵੈਧ ਪ੍ਰਮਾਣ-ਪੱਤਰ 403 ਦਿੰਦਾ ਹੈ।

ਮਨਜ਼ੂਰ ਕੀਤੀ ਬੇਨਤੀ MCP ਹੈਂਡਲਰ ਤੱਕ ਪਹੁੰਚਦੀ ਹੈ:

```typescript
// Only authenticated requests reach this adapter.
await handler(req, res);
```

ਅਸੀਂ ਵੈੱਬ ਸਰਵਰ ਨੂੰ ਇਸ ਤਰ੍ਹਾਂ ਸੈੱਟ ਕੀਤਾ ਹੈ ਕਿ ਉਹ ਮਿਡਲਵੇਅਰ ਰਾਹੀਂ ਜਾਂਚ ਸਕੇ ਕਿ ਕਲਾਇੰਟ ਸਾਨੂੰ ਪ੍ਰਮਾਣ-ਪੱਤਰ ਭੇਜ ਰਿਹਾ ਹੈ ਜਾਂ ਨਹੀਂ। ਕਲਾਇੰਟ ਦਾ ਕੀ?

### -3- ਹੈਡਰ ਰਾਹੀਂ ਪ੍ਰਮਾਣ-ਪੱਤਰ ਸਮੇਤ ਵੈੱਬ ਬੇਨਤੀ ਭੇਜੋ

ਸਾਨੂੰ ਯਕੀਨੀ ਬਣਾਉਣਾ ਹੈ ਕਿ ਕਲਾਇੰਟ ਹੈਡਰ ਰਾਹੀਂ ਪ੍ਰਮਾਣ-ਪੱਤਰ ਭੇਜਦਾ ਹੈ। ਇਹ ਕੰਮ ਕਰਨ ਲਈ ਅਸੀਂ MCP ਕਲਾਇੰਟ ਵਰਤਾਂਗੇ, ਇਸ ਲਈ ਸਾਨੂੰ ਪਤਾ ਕਰਨਾ ਪਵੇਗਾ ਕਿ ਇਹ ਕਿਵੇਂ ਕੀਤਾ ਜਾਂਦਾ ਹੈ।

**Python**

ਕਲਾਇੰਟ ਲਈ, ਸਾਨੂੰ ਆਪਣੇ ਪ੍ਰਮਾਣ-ਪੱਤਰ ਵਾਲਾ ਹੈਡਰ ਇਸ ਤਰ੍ਹਾਂ ਭੇਜਣਾ ਪਵੇਗਾ:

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

ਧਿਆਨ ਦਿਓ ਕਿ ਅਸੀਂ ਕਿਵੇਂ ਭਰਦੇ ਹਾਂ `headers` HTTP ਕਲਾਇੰਟ ਦੀ property ਨੂੰ ਇਸ ਤਰ੍ਹਾਂ `headers={"Authorization": f"Bearer {token}"}`। Python SDK 2.x ਵਿੱਚ headers, timeouts ਅਤੇ auth ਉਸ `httpx2.AsyncClient` 'ਤੇ ਸੈੱਟ ਕੀਤੇ ਜਾਂਦੇ ਹਨ ਜਿਸਨੂੰ ਤੁਸੀਂ `streamable_http_client`.

**TypeScript**

ਅਸੀਂ ਇਸਨੂੰ ਦੋ ਕਦਮਾਂ ਵਿੱਚ ਹੱਲ ਕਰ ਸਕਦੇ ਹਾਂ:

1. ਆਪਣੇ ਪ੍ਰਮਾਣ-ਪੱਤਰ ਨਾਲ configuration object ਭਰੋ।
2. configuration object ਨੂੰ transport ਨੂੰ ਦਿਓ।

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

ਉੱਪਰ ਤੁਸੀਂ ਵੇਖਿਆ ਕਿ ਸਾਨੂੰ ਇੱਕ `options` object ਬਣਾਉਣਾ ਅਤੇ ਆਪਣੇ headers ਨੂੰ ਇਸਦੀ `requestInit` property ਹੇਠ ਰੱਖਣਾ ਪਿਆ।

ਮਹੱਤਵਪੂਰਨ: ਪਰ ਅਸੀਂ ਇਸ ਤੋਂ ਅੱਗੇ ਇਸਨੂੰ ਕਿਵੇਂ ਸੁਧਾਰੀਏ? ਮੌਜੂਦਾ implementation ਵਿੱਚ ਕੁਝ ਸਮੱਸਿਆਵਾਂ ਹਨ। ਸਭ ਤੋਂ ਪਹਿਲਾਂ, ਇਸ ਤਰ੍ਹਾਂ ਪ੍ਰਮਾਣ-ਪੱਤਰ ਭੇਜਣਾ ਕਾਫ਼ੀ ਖ਼ਤਰਨਾਕ ਹੈ, ਜਦ ਤੱਕ ਘੱਟੋ-ਘੱਟ ਤੁਹਾਡੇ ਕੋਲ HTTPS ਨਾ ਹੋਵੇ। ਫਿਰ ਵੀ, ਪ੍ਰਮਾਣ-ਪੱਤਰ ਚੋਰੀ ਹੋ ਸਕਦਾ ਹੈ, ਇਸ ਲਈ ਤੁਹਾਨੂੰ ਅਜਿਹਾ ਸਿਸਟਮ ਚਾਹੀਦਾ ਹੈ ਜਿਸ ਵਿੱਚ ਤੁਸੀਂ ਟੋਕਨ ਆਸਾਨੀ ਨਾਲ ਰੱਦ ਕਰ ਸਕੋ ਅਤੇ ਹੋਰ ਜਾਂਚਾਂ ਜੋੜ ਸਕੋ—ਜਿਵੇਂ ਕਿ ਇਹ ਦੁਨੀਆ ਦੇ ਕਿਹੜੇ ਹਿੱਸੇ ਤੋਂ ਆ ਰਿਹਾ ਹੈ, ਕੀ ਬੇਨਤੀ ਬਹੁਤ ਵਾਰ ਤਾਂ ਨਹੀਂ ਹੋ ਰਹੀ (ਬੋਟ ਵਰਗਾ ਵਿਹਾਰ)—ਸੰਖੇਪ ਵਿੱਚ, ਇਸ ਨਾਲ ਜੁੜੀਆਂ ਚਿੰਤਾਵਾਂ ਦੀ ਪੂਰੀ ਲੜੀ ਹੈ। 

ਇਹ ਸਥਾਨਕ ਉਦਾਹਰਨ ਸਿੱਖਣ ਲਈ ਸ਼ੁਰੂਆਤੀ ਬਿੰਦੂ ਹੈ, ਉਤਪਾਦਨ-ਪੱਧਰੀ
ਪ੍ਰਮਾਣੀਕਰਨ ਡਿਜ਼ਾਈਨ ਨਹੀਂ। ਅੱਗੇ JSON Web Token (JWT) ਫਾਰਮੈਟ ਅਤੇ
ਟੋਕਨ-ਆਧਾਰਿਤ ਡਿਜ਼ਾਈਨ ਲਈ ਲੋੜੀਂਦੀਆਂ ਵਾਧੂ ਜਾਂਚਾਂ ਦੀ ਪੜਚੋਲ ਕਰੋ।

## JSON Web Tokens, JWT

JWT ਵਿੱਚ ਦਾਅਵੇ ਹੁੰਦੇ ਹਨ ਅਤੇ ਅਕਸਰ ਇਸ 'ਤੇ ਦਸਤਖ਼ਤ ਕੀਤੇ ਜਾਂਦੇ ਹਨ ਤਾਂ ਜੋ ਪ੍ਰਾਪਤਕਰਤਾ ਇਸਦੀ
ਅਖੰਡਤਾ ਜਾਂਚ ਸਕੇ। ਸਿਰਫ਼ JWT ਕਿਸੇ ਕਾਲ ਕਰਨ ਵਾਲੇ ਦੀ ਪ੍ਰਮਾਣਿਤ ਪਛਾਣ ਨਹੀਂ ਕਰਦਾ ਅਤੇ ਨਾ ਹੀ ਸੁਰੱਖਿਅਤ
ਅਧਿਕਾਰ ਦੀ ਗਾਰੰਟੀ ਦਿੰਦਾ ਹੈ:

- **ਵਰਤੋਂ ਤੋਂ ਪਹਿਲਾਂ ਜਾਂਚੋ.** ਦਸਤਖ਼ਤ, ਮਨਜ਼ੂਰਸ਼ੁਦਾ algorithm, ਜਾਰੀਕਰਤਾ,
  audience, ਮਿਆਦ ਅਤੇ ਆਪਣੀ ਨੀਤੀ ਵੱਲੋਂ ਲੋੜੀਂਦੇ ਹੋਰ ਦਾਅਵਿਆਂ ਦੀ ਜਾਂਚ ਕਰੋ। ਟੋਕਨ ਨੂੰ ਡੀਕੋਡ ਕਰਨਾ
  ਜਾਂਚ ਕਰਨ ਦੇ ਬਰਾਬਰ ਨਹੀਂ ਹੈ।
- **ਪਹੁੰਚ ਸੀਮਿਤ ਕਰੋ.** ਹਰ ਕਾਰਵਾਈ ਲਈ scopes ਜਾਂ roles ਦੀ ਜਾਂਚ ਕਰੋ। ਦਾਅਵੇ
  ਆਪਣੇ ਆਪ ਇਜਾਜ਼ਤਾਂ ਲਾਗੂ ਨਹੀਂ ਕਰਦੇ ਅਤੇ ਦਸਤਖ਼ਤ ਕੀਤਾ payload ਲਾਜ਼ਮੀ ਤੌਰ 'ਤੇ
  ਇਨਕ੍ਰਿਪਟ ਕੀਤਾ ਹੋਇਆ ਨਹੀਂ ਹੁੰਦਾ।
- **ਪ੍ਰਮਾਣ-ਪੱਤਰਾਂ ਦੀ ਰੱਖਿਆ ਕਰੋ.** ਸਥਾਨਕ loopback ਤੋਂ ਬਾਹਰ HTTPS ਵਰਤੋ, ਟੋਕਨ ਸਾਂਝੇ ਕਰਨ ਤੋਂ ਬਚੋ,
  ਅਤੇ ਐਪਲੀਕੇਸ਼ਨ ਮੁਤਾਬਕ ਢੁਕਵੀਂ ਛੋਟੀ ਮਿਆਦ ਰੱਖੋ।
- **ਰੱਦ ਕਰਨ ਦੀ ਯੋਜਨਾ ਬਣਾਓ.** ਸਵੈ-ਨਿਰਭਰ ਟੋਕਨ ਆਪਣੇ ਆਪ
  ਰੱਦ ਕਰਨ ਜਾਂ introspection ਦੀ ਸਹੂਲਤ ਨਹੀਂ ਦਿੰਦਾ। ਇਸ ਲਈ ਪਛਾਣ ਸਿਸਟਮ
  ਅਤੇ ਸਰੋਤ ਸਰਵਰ ਵੱਲੋਂ ਸਹਿਯੋਗ ਲੋੜੀਂਦਾ ਹੈ।

ਪਛਾਣ ਪ੍ਰਦਾਤਾ OAuth ਅਤੇ OpenID Connect
ਪ੍ਰਵਾਹਾਂ ਦੇ ਹਿੱਸੇ ਵਜੋਂ ਟੋਕਨ ਜਾਰੀ ਕਰ ਸਕਦੇ ਹਨ। ਇਹ ਸਥਾਨਕ ਅਭਿਆਸ ਟੋਕਨ ਦੀ ਕਾਰਗੁਜ਼ਾਰੀ ਦਿਖਾਉਂਦਾ ਹੈ, ਪੂਰਾ OAuth ਪ੍ਰਵਾਹ ਨਹੀਂ।

## JWT ਦੀ ਜਾਂਚ ਦੀ ਪੜਚੋਲ

ਇਸ ਲਈ, ਉੱਚ ਪੱਧਰ 'ਤੇ ਸਾਨੂੰ ਇਹ ਬਦਲਾਅ ਕਰਨੇ ਹਨ:

- **JWT ਟੋਕਨ ਬਣਾਉਣਾ ਸਿੱਖੋ** ਅਤੇ ਇਸਨੂੰ ਕਲਾਇੰਟ ਤੋਂ ਸਰਵਰ ਤੱਕ ਭੇਜਣ ਲਈ ਤਿਆਰ ਕਰੋ।
- **JWT ਟੋਕਨ ਦੀ ਜਾਂਚ ਕਰੋ**, ਅਤੇ ਵੈਧ ਹੋਣ 'ਤੇ ਕਲਾਇੰਟ ਨੂੰ ਸਾਡੇ ਸਰੋਤਾਂ ਤੱਕ ਪਹੁੰਚ ਦਿਓ।
- **ਟੋਕਨ ਦੀ ਸੁਰੱਖਿਅਤ ਸੰਭਾਲ**. ਇਹ ਟੋਕਨ ਅਸੀਂ ਕਿਵੇਂ ਸੰਭਾਲਦੇ ਹਾਂ।
- **ਰੂਟਾਂ ਦੀ ਰੱਖਿਆ ਕਰੋ**. ਸਾਨੂੰ ਰੂਟਾਂ ਦੀ ਰੱਖਿਆ ਕਰਨੀ ਹੈ; ਸਾਡੇ ਮਾਮਲੇ ਵਿੱਚ ਖ਼ਾਸ MCP ਵਿਸ਼ੇਸ਼ਤਾਵਾਂ ਦੀ ਵੀ ਰੱਖਿਆ ਕਰਨੀ ਹੈ।
- **ਟੋਕਨ ਨਵੀਨੀਕਰਨ ਬਾਰੇ ਸੋਚੋ**. ਉਤਪਾਦਨ ਪਛਾਣ ਸਿਸਟਮ refresh
  ਟੋਕਨ ਜਾਰੀ ਅਤੇ ਬਦਲ ਸਕਦਾ ਹੈ; ਇਹ ਸਥਾਨਕ ਅਭਿਆਸ ਉਸ ਪ੍ਰਵਾਹ ਨੂੰ ਲਾਗੂ ਨਹੀਂ ਕਰਦਾ।

### -1- JWT ਟੋਕਨ ਬਣਾਓ

ਸਭ ਤੋਂ ਪਹਿਲਾਂ, JWT ਟੋਕਨ ਦੇ ਹੇਠ ਲਿਖੇ ਹਿੱਸੇ ਹੁੰਦੇ ਹਨ:

- **ਹੈਡਰ**, ਵਰਤਿਆ ਗਿਆ algorithm ਅਤੇ ਟੋਕਨ ਦੀ ਕਿਸਮ।
- **payload**, ਦਾਅਵੇ, ਜਿਵੇਂ sub (ਉਹ ਵਰਤੋਂਕਾਰ ਜਾਂ ਇਕਾਈ ਜਿਸਨੂੰ ਟੋਕਨ ਦਰਸਾਉਂਦਾ ਹੈ। ਪ੍ਰਮਾਣੀਕਰਨ ਦੇ ਸੰਦਰਭ ਵਿੱਚ ਇਹ ਆਮ ਤੌਰ 'ਤੇ ਵਰਤੋਂਕਾਰ ਦੀ ID ਹੁੰਦੀ ਹੈ), exp (ਇਸਦੀ ਮਿਆਦ ਕਦੋਂ ਮੁੱਕਦੀ ਹੈ) role (ਭੂਮਿਕਾ)
- **ਦਸਤਖ਼ਤ**, ਕਿਸੇ ਗੁਪਤ ਜਾਂ ਨਿੱਜੀ ਕੁੰਜੀ ਨਾਲ ਦਸਤਖ਼ਤ ਕੀਤਾ ਹੋਇਆ।

ਇਸ ਲਈ ਸਾਨੂੰ ਹੈਡਰ ਅਤੇ payload ਬਣਾਉਣੇ ਹੋਣਗੇ ਅਤੇ ਉਹਨਾਂ ਰਾਹੀਂ ਇਨਕੋਡ ਕੀਤਾ ਟੋਕਨ ਤਿਆਰ ਕਰਨਾ ਹੋਵੇਗਾ।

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

ਉੱਪਰਲੇ ਕੋਡ ਵਿੱਚ ਅਸੀਂ:

- ਤਿਆਰ ਕੀਤੀ RSA ਨਿੱਜੀ ਕੁੰਜੀ ਨਾਲ RS256 ਵਰਤ ਕੇ ਟੋਕਨ 'ਤੇ ਦਸਤਖ਼ਤ ਕੀਤੇ।
- ਜਾਰੀਕਰਤਾ, audience, subject, client ID, scope, ਜਾਰੀ ਕਰਨ ਦਾ ਸਮਾਂ ਅਤੇ ਮਿਆਦ ਮੁੱਕਣ ਦੇ
  ਦਾਅਵੇ ਜੋੜੇ, ਫਿਰ ਸੰਬੰਧਿਤ ਜਨਤਕ ਕੁੰਜੀ ਨਾਲ ਟੋਕਨ ਦੀ ਜਾਂਚ ਕੀਤੀ।

**TypeScript**

ਇੱਥੇ ਸਾਨੂੰ ਕੁਝ dependencies ਚਾਹੀਦੀਆਂ ਹਨ ਜੋ JWT ਟੋਕਨ ਬਣਾਉਣ ਵਿੱਚ ਮਦਦ ਕਰਨਗੀਆਂ।
ਇਹਨਾਂ ਦੀ ਪਾਲਣਾ ਕਰੋ: [TypeScript ਹੱਲ ਗਾਈਡ](./solution/typescript/README.md) ਸੈੱਟਅੱਪ ਲਈ। ਇਸਦਾ generator
ਨੂੰ ਟੋਕਨ ਛਾਪੇ ਬਿਨਾਂ ਬਦਲਦਾ ਹੈ ਜਾਂ `.env.token` ਨੂੰ ਬਦਲਦਾ ਹੈ
। ਟੋਕਨ ਸਾਂਝਾ ਨਾ ਕਰੋ ਅਤੇ ਫ਼ਾਈਲ commit ਨਾ ਕਰੋ। `.env`। ਟੋਕਨ ਸਾਂਝਾ ਨਾ ਕਰੋ ਅਤੇ ਫ਼ਾਈਲ commit ਨਾ ਕਰੋ।
POSIX ਸਿਸਟਮਾਂ 'ਤੇ generator ਲਿਖਣ ਤੋਂ ਪਹਿਲਾਂ ਨਵੀਆਂ ਅਤੇ ਮੌਜੂਦਾ ਟੋਕਨ ਫ਼ਾਈਲਾਂ ਦੀ ਪਹੁੰਚ
ਸਿਰਫ਼ ਮਾਲਕ ਤੱਕ ਸੀਮਿਤ ਕਰਦਾ ਹੈ। Windows 'ਤੇ, ਫ਼ਾਈਲ ਦੀ ACL ਖ਼ੁਦ ਸੀਮਿਤ ਕਰੋ;
POSIX mode bits Windows ACL ਸੁਰੱਖਿਆ ਨਹੀਂ ਦਿੰਦੇ।

Dependencies

```sh

npm install jsonwebtoken
npm install --save-dev @types/jsonwebtoken
```

ਹੁਣ ਜਦੋਂ ਇਹ ਸਭ ਤਿਆਰ ਹੈ, ਆਓ ਹੈਡਰ ਅਤੇ payload ਬਣਾਈਏ ਅਤੇ ਉਹਨਾਂ ਰਾਹੀਂ ਇਨਕੋਡ ਕੀਤਾ ਟੋਕਨ ਤਿਆਰ ਕਰੀਏ।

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

ਇਹ ਟੋਕਨ:

HS256 ਨਾਲ ਦਸਤਖ਼ਤ ਕੀਤਾ ਹੋਇਆ ਹੈ
1 ਘੰਟੇ ਲਈ ਵੈਧ ਹੈ
ਇਸ ਵਿੱਚ sub, name, admin, iat ਅਤੇ exp ਵਰਗੇ ਦਾਅਵੇ ਹਨ।

### -2- ਟੋਕਨ ਦੀ ਜਾਂਚ ਕਰੋ

ਸਾਨੂੰ ਟੋਕਨ ਦੀ ਜਾਂਚ ਵੀ ਕਰਨੀ ਪਵੇਗੀ। ਇਹ ਕੰਮ ਸਰਵਰ 'ਤੇ ਕਰਨਾ ਚਾਹੀਦਾ ਹੈ ਤਾਂ ਜੋ ਯਕੀਨੀ ਹੋਵੇ ਕਿ ਕਲਾਇੰਟ ਵੱਲੋਂ ਭੇਜਿਆ ਟੋਕਨ ਅਸਲ ਵਿੱਚ ਵੈਧ ਹੈ। ਇੱਥੇ ਸਾਨੂੰ ਇਸਦੀ ਬਣਤਰ ਤੋਂ ਲੈ ਕੇ ਵੈਧਤਾ ਤੱਕ ਕਈ ਜਾਂਚਾਂ ਕਰਨੀਆਂ ਚਾਹੀਦੀਆਂ ਹਨ। ਤੁਹਾਨੂੰ ਹੋਰ ਜਾਂਚਾਂ ਵੀ ਜੋੜਨ ਲਈ ਉਤਸ਼ਾਹਿਤ ਕੀਤਾ ਜਾਂਦਾ ਹੈ, ਜਿਵੇਂ ਇਹ ਦੇਖਣਾ ਕਿ ਵਰਤੋਂਕਾਰ ਤੁਹਾਡੇ ਸਿਸਟਮ ਵਿੱਚ ਮੌਜੂਦ ਹੈ ਜਾਂ ਨਹੀਂ।

ਟੋਕਨ ਦੀ ਜਾਂਚ ਕਰਨ ਲਈ, ਸਾਨੂੰ ਇਸਨੂੰ ਡੀਕੋਡ ਕਰਨਾ ਪਵੇਗਾ ਤਾਂ ਜੋ ਇਸਨੂੰ ਪੜ੍ਹ ਸਕੀਏ ਅਤੇ ਫਿਰ ਇਸਦੀ ਵੈਧਤਾ ਦੀ ਜਾਂਚ ਸ਼ੁਰੂ ਕਰੀਏ:

**Python**

```python
# After defining demonstrate() from the JWT lab:
claims = demonstrate()
print(claims)
```

ਇਹ `demonstrate` ਫੰਕਸ਼ਨ ਜਨਤਕ ਕੁੰਜੀ ਨਾਲ ਦਸਤਖ਼ਤ ਦੀ ਪੁਸ਼ਟੀ ਕਰਦਾ ਹੈ ਅਤੇ
ਸੈੱਟ ਕੀਤੇ ਦਾਅਵਿਆਂ ਦੀ ਜਾਂਚ ਕਰਦਾ ਹੈ। ਜਾਂਚ ਅਸਫਲ ਹੋਣ 'ਤੇ exception ਆਉਂਦੀ ਹੈ।

**TypeScript**

ਇੱਥੇ ਸਾਨੂੰ `jwt.verify` ਨੂੰ ਕਾਲ ਕਰਨਾ ਹੈ ਤਾਂ ਜੋ ਟੋਕਨ ਦਾ ਡੀਕੋਡ ਕੀਤਾ ਰੂਪ ਮਿਲੇ, ਜਿਸਦਾ ਅਸੀਂ ਅੱਗੇ ਵਿਸ਼ਲੇਸ਼ਣ ਕਰ ਸਕੀਏ। ਜੇ ਇਹ ਕਾਲ ਅਸਫਲ ਹੋਵੇ, ਤਾਂ ਇਸਦਾ ਮਤਲਬ ਹੈ ਕਿ ਟੋਕਨ ਦੀ ਬਣਤਰ ਗ਼ਲਤ ਹੈ ਜਾਂ ਇਹ ਹੁਣ ਵੈਧ ਨਹੀਂ ਰਿਹਾ। 

```typescript
const claims = verifyToken(token);
if (!claims) throw new Error("Invalid or expired token");
```

ਨੋਟ: ਜਿਵੇਂ ਪਹਿਲਾਂ ਦੱਸਿਆ ਗਿਆ ਹੈ, ਸਾਨੂੰ ਇਹ ਯਕੀਨੀ ਬਣਾਉਣ ਲਈ ਵਾਧੂ ਜਾਂਚਾਂ ਕਰਨੀਆਂ ਚਾਹੀਦੀਆਂ ਹਨ ਕਿ ਇਹ ਟੋਕਨ ਸਾਡੇ ਸਿਸਟਮ ਦੇ ਕਿਸੇ ਵਰਤੋਂਕਾਰ ਨੂੰ ਦਰਸਾਉਂਦਾ ਹੈ ਅਤੇ ਉਸ ਵਰਤੋਂਕਾਰ ਕੋਲ ਦਾਅਵੇ ਅਨੁਸਾਰ ਅਧਿਕਾਰ ਹਨ।

ਅੱਗੇ, ਆਓ role-based access control, ਜਿਸਨੂੰ RBAC ਵੀ ਕਿਹਾ ਜਾਂਦਾ ਹੈ, ਬਾਰੇ ਜਾਣੀਏ।

## role-based access control ਜੋੜਨਾ

ਵਿਚਾਰ ਇਹ ਹੈ ਕਿ ਵੱਖ-ਵੱਖ ਭੂਮਿਕਾਵਾਂ ਲਈ ਵੱਖ-ਵੱਖ ਇਜਾਜ਼ਤਾਂ ਨਿਰਧਾਰਤ ਕੀਤੀਆਂ ਜਾਣ। ਮਿਸਾਲ ਵਜੋਂ, ਅਸੀਂ ਮੰਨਦੇ ਹਾਂ ਕਿ admin ਸਭ ਕੁਝ ਕਰ ਸਕਦਾ ਹੈ ਅਤੇ ਆਮ ਵਰਤੋਂਕਾਰ ਪੜ੍ਹ ਤੇ/ਲਿਖ ਸਕਦਾ ਹੈ, ਜਦਕਿ ਮਹਿਮਾਨ ਸਿਰਫ਼ ਪੜ੍ਹ ਸਕਦਾ ਹੈ। ਇਸ ਲਈ, ਇਜਾਜ਼ਤ ਦੇ ਕੁਝ ਸੰਭਾਵੀ ਪੱਧਰ ਇਹ ਹਨ:

- Admin.Write 
- User.Read
- Guest.Read

Roles ਅਤੇ OAuth scopes ਇੱਕੋ ਜਿਹੇ ਨਹੀਂ ਹਨ: ਪਛਾਣ ਸਿਸਟਮ roles ਨੂੰ
scopes ਨਾਲ ਜੋੜ ਸਕਦਾ ਹੈ, ਪਰ ਹੇਠਾਂ ਦਿੱਤੀਆਂ ਉਦਾਹਰਨਾਂ ਉਸ ਜੋੜ ਨੂੰ ਲਾਗੂ ਕਰਨ ਦੀ ਬਜਾਏ
scopes ਦੀ ਜਾਂਚ ਕਰਦੀਆਂ ਹਨ। ਹਰ endpoint 'ਤੇ ਲਾਗੂ ਜਾਂਚ ਸਾਰੀਆਂ ਬੇਨਤੀਆਂ 'ਤੇ ਅਸਰ ਕਰਦੀ ਹੈ; ਹੋਰ ਬਾਰੀਕ
ਅਧਿਕਾਰ ਜਾਂਚ ਹਰ ਵਿਅਕਤੀਗਤ ਕਾਰਵਾਈ ਲਈ ਵੀ ਲਾਗੂ ਹੋਣੀ ਚਾਹੀਦੀ ਹੈ।

**Python**

ਇਹ [ਪਹਿਲਾਂ ਵਾਲੀ verifier configuration](#-2--implement-a-middleware-for-the-server)
ਵਰਤਦੀ ਹੈ `required_scopes=["Admin.Write"]` ਪੂਰੇ endpoint ਲਈ। ਇਸ
setting ਨੂੰ ਵੱਖਰਾ scope ਲਾਜ਼ਮੀ ਕਰਨ ਲਈ ਬਦਲੋ। ਇਹ ਹਰ tool ਲਈ ਵੱਖਰੀ ਇਜਾਜ਼ਤ ਦੀ ਜਾਂਚ ਨਹੀਂ ਹੈ।

Host ਅਤੇ Origin ਦੀ ਜਾਂਚ ਨਾਲ ਸਰਵਰ ਨੂੰ ਸਥਾਨਕ ਤੌਰ 'ਤੇ ਚਲਾਓ:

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

ਇਹ Node HTTP handler ਹਰ ਬੇਨਤੀ ਅੱਗੇ ਭੇਜਣ ਤੋਂ ਪਹਿਲਾਂ ਟੋਕਨ ਦੀ ਜਾਂਚ ਕਰਦਾ ਹੈ।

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

ਹੈਂਡਲਰ ਵਰਤਦਾ ਹੈ `verifyToken`, ਫਿਰ ਇੱਕ ਛੋਟੀ ਹਾਰਡਕੋਡ ਕੀਤੀ ਸਿਖਲਾਈ-ਵਰਤੋਂਕਾਰ
ਸੂਚੀ ਅਤੇ `User.Read` ਸਕੋਪ ਦੀ ਜਾਂਚ ਕਰਦਾ ਹੈ। ਇੱਕ ਅਸਲ ਐਪਲੀਕੇਸ਼ਨ ਨੂੰ ਭਰੋਸੇਯੋਗ ਪਛਾਣ
ਡਾਟਾ ਅਤੇ ਹਰ ਕਾਰਵਾਈ ਲਈ ਢੁਕਵੇਂ ਅਧਿਕਾਰ-ਨਿਰਧਾਰਣ ਨਿਯਮਾਂ ਦੀ ਲੋੜ ਹੁੰਦੀ ਹੈ।

ਕਲਾਇੰਟ ਆਪਣਾ ਬਣਾਇਆ ਹੋਇਆ JWT ਸਥਾਨਕ ਹੈਂਡਲਰ ਨੂੰ ਭੇਜਦਾ ਹੈ:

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

ਅੱਗੇ, ਕਿਸੇ ਖ਼ਾਸ MCP ਟੂਲ ਲਈ ਅਧਿਕਾਰ ਦੀ ਜਾਂਚ ਕਰੋ।

### -3- MCP ਵਿੱਚ RBAC ਜੋੜੋ

ਅਧਿਕਾਰ-ਨਿਰਧਾਰਣ ਟੂਲ, ਸਰੋਤ ਜਾਂ ਪ੍ਰੌਂਪਟ ਮੁਤਾਬਕ ਵੀ ਵੱਖਰਾ ਹੋ ਸਕਦਾ ਹੈ। ਇਹ
ਉਦਾਹਰਨ ਸਿੱਧੇ ਭੂਮਿਕਾ ਦੀ ਜਾਂਚ ਕਰਨ ਦੀ ਬਜਾਏ ਟੋਕਨ ਦੇ ਸਕੋਪ ਦੀ ਜਾਂਚ ਕਰਦੀ ਹੈ। ਭੂਮਿਕਾ-ਅਧਾਰਿਤ
ਸਿਸਟਮ ਲਈ ਭੂਮਿਕਾਵਾਂ ਤੋਂ ਅਨੁਮਤੀਆਂ ਤੱਕ ਭਰੋਸੇਯੋਗ ਮੈਪਿੰਗ ਦੀ ਵੀ ਲੋੜ ਹੋਵੇਗੀ। Python SDK
ਇੱਕ ਟੂਲ ਹੈਂਡਲਰ ਵਿੱਚ ਪ੍ਰਮਾਣਿਤ ਐਕਸੈਸ ਟੋਕਨ ਉਪਲਬਧ ਕਰਵਾਉਂਦਾ ਹੈ:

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

ਉੱਪਰ ਦਿੱਤਾ TypeScript ਹੈਂਡਲਰ ਜਾਂਚਦਾ ਹੈ `User.Read` ਪੂਰੇ ਐਂਡਪੌਇੰਟ ਲਈ; ਇਹ
ਹਰ ਟੂਲ ਲਈ ਵੱਖਰਾ ਅਧਿਕਾਰ-ਨਿਰਧਾਰਣ ਲਾਗੂ ਨਹੀਂ ਕਰਦਾ। ਕੋਈ ਵੀ ਵਿਸ਼ੇਸ਼ ਅਧਿਕਾਰ ਵਾਲੀ ਕਾਰਵਾਈ
ਕਰਨ ਤੋਂ ਪਹਿਲਾਂ, ਸਿਰਫ਼ ਉਸ ਐਂਡਪੌਇੰਟ ਦੀ
ਜਾਂਚ 'ਤੇ ਨਿਰਭਰ ਕਰਨ ਦੀ ਬਜਾਏ, ਬੇਨਤੀ-ਵਿਸ਼ੇਸ਼ ਜਾਂਚ ਸ਼ਾਮਲ ਕਰੋ।

### ਸੰਖੇਪ ਵਿੱਚ

ਹੇਠਾਂ ਦਿੱਤੇ ਅਭਿਆਸਾਂ ਵਿੱਚ ਪ੍ਰਮਾਣੀਕਰਨ ਅਤੇ ਸਕੋਪ ਜਾਂਚਾਂ ਲਾਗੂ ਕਰਕੇ ਦੇਖੋ।

## ਅਭਿਆਸ 1: ਬੇਅਰਰ ਪ੍ਰਮਾਣ-ਪੱਤਰ ਦੀ ਵਰਤੋਂ ਕਰਕੇ MCP ਸਰਵਰ ਅਤੇ ਕਲਾਇੰਟ ਬਣਾਓ

ਇੱਥੇ ਤੁਸੀਂ ਹੈਡਰਾਂ ਰਾਹੀਂ ਪ੍ਰਮਾਣ-ਪੱਤਰ ਭੇਜਣ ਬਾਰੇ ਸਿੱਖੀ ਗੱਲ ਨੂੰ ਅਮਲ ਵਿੱਚ ਲਿਆਓਗੇ।

## ਹੱਲ 1

[ਹੱਲ 1](./code/README.md)

## ਅਭਿਆਸ 2: JWT ਦੀ ਵਰਤੋਂ ਕਰਨ ਲਈ ਅਭਿਆਸ 1 ਦੇ ਹੱਲ ਨੂੰ ਅੱਪਗ੍ਰੇਡ ਕਰੋ

ਪਹਿਲਾ ਹੱਲ ਲਓ, ਪਰ ਇਸ ਵਾਰ ਆਓ ਇਸਨੂੰ ਹੋਰ ਬਿਹਤਰ ਬਣਾਈਏ। 

ਸਥਾਨਕ, ਨਿਸ਼ਚਿਤ ਬੇਅਰਰ ਪ੍ਰਮਾਣ-ਪੱਤਰ ਦੀ ਥਾਂ JWT ਅਭਿਆਸ ਵਰਤੋ।

## ਹੱਲ 2

[ਹੱਲ 2](./solution/README.md)

## ਚੁਣੌਤੀ

“MCP ਵਿੱਚ RBAC ਜੋੜੋ” ਵਿੱਚ ਦਿੱਤੀਆਂ ਜਾਂਚਾਂ ਵਾਂਗ ਹਰ ਟੂਲ ਲਈ ਸਕੋਪ ਜਾਂਚਾਂ ਸ਼ਾਮਲ ਕਰੋ। ਭੂਮਿਕਾ-ਅਧਾਰਿਤ
ਪਹੁੰਚ ਨਿਯੰਤਰਣ ਲਈ, ਭੂਮਿਕਾ ਤੋਂ ਅਨੁਮਤੀ ਤੱਕ ਭਰੋਸੇਯੋਗ ਮੈਪਿੰਗ ਵੀ ਪਰਿਭਾਸ਼ਿਤ ਕਰੋ ਅਤੇ ਲਾਗੂ ਕਰੋ।

## ਸਾਰ

ਇਹ ਪਾਠ ਪ੍ਰਮਾਣੀਕਰਨ, ਅਧਿਕਾਰ-ਨਿਰਧਾਰਣ, JSON Web Tokens (JWTs),
ਅਤੇ ਭੂਮਿਕਾ-ਅਧਾਰਿਤ ਪਹੁੰਚ ਨਿਯੰਤਰਣ (RBAC)ਦੀ ਜਾਣ-ਪਛਾਣ ਕਰਵਾਉਂਦਾ ਹੈ। ਸਥਾਨਕ ਉਦਾਹਰਨਾਂ ਸਿਖਲਾਈ ਦੇ ਸਾਧਨ ਹਨ,
ਉਤਪਾਦਨ-ਪੱਧਰ ਦੇ ਪਛਾਣ ਅਤੇ ਅਧਿਕਾਰ-ਨਿਯੰਤਰਣਾਂ ਦਾ ਬਦਲ ਨਹੀਂ।

ਅਸੀਂ ਕਸਟਮ JWTs ਨਾਲ ਇੱਕ ਮਜ਼ਬੂਤ ਬੁਨਿਆਦ ਬਣਾਈ ਹੈ, ਪਰ ਜਿਵੇਂ-ਜਿਵੇਂ ਸਾਡਾ ਪੈਮਾਨਾ ਵਧਦਾ ਹੈ, ਅਸੀਂ ਮਿਆਰ-ਅਧਾਰਿਤ ਪਛਾਣ ਮਾਡਲ ਵੱਲ ਵਧ ਰਹੇ ਹਾਂ। Entra ਜਾਂ Keycloak ਵਰਗਾ IdP ਅਪਣਾਉਣ ਨਾਲ ਅਸੀਂ ਟੋਕਨ ਜਾਰੀ ਕਰਨ, ਪ੍ਰਮਾਣਿਤ ਕਰਨ ਅਤੇ ਜੀਵਨ-ਚੱਕਰ ਦੇ ਪ੍ਰਬੰਧਨ ਦੀ ਜ਼ਿੰਮੇਵਾਰੀ ਇੱਕ ਭਰੋਸੇਯੋਗ ਪਲੇਟਫਾਰਮ ਨੂੰ ਸੌਂਪ ਸਕਦੇ ਹਾਂ—ਜਿਸ ਨਾਲ ਅਸੀਂ ਐਪ ਦੇ ਤਰਕ ਅਤੇ ਵਰਤੋਂਕਾਰ ਅਨੁਭਵ 'ਤੇ ਧਿਆਨ ਦੇ ਸਕਦੇ ਹਾਂ।

ਇਸ ਲਈ, ਸਾਡੇ ਕੋਲ ਇੱਕ ਹੋਰ [Entra ਬਾਰੇ ਉੱਨਤ ਅਧਿਆਇ ਹੈ](../../05-AdvancedTopics/mcp-security-entra/README.md)

## ਆਪਣੀ ਸਮਝ ਦੀ ਜਾਂਚ ਕਰੋ

1. ਪ੍ਰਮਾਣੀਕਰਨ ਅਤੇ ਅਧਿਕਾਰ-ਨਿਰਧਾਰਣ ਵਿੱਚ ਕੀ ਫ਼ਰਕ ਹੈ?
2. ਕੀ ਟੋਕਨ ਹੋਣ ਦਾ ਮਤਲਬ ਹੈ ਕਿ ਕਾਲਰ ਹਰ ਟੂਲ ਵਰਤ ਸਕਦਾ ਹੈ?

ਪ੍ਰਮਾਣੀਕਰਨ ਇਹ ਸਥਾਪਿਤ ਕਰਦਾ ਹੈ ਕਿ ਕਾਲਰ ਕੌਣ ਹੈ। ਅਧਿਕਾਰ-ਨਿਰਧਾਰਣ ਫ਼ੈਸਲਾ ਕਰਦਾ ਹੈ ਕਿ
ਉਹ ਕਾਲਰ ਕੀ ਕਰ ਸਕਦਾ ਹੈ। ਹਰ ਟੂਲ ਲਈ ਅਧਿਕਾਰ ਦੀ ਜਾਂਚ ਕਰੋ; ਸਿਰਫ਼ ਟੋਕਨ ਹੋਣ ਨਾਲ
ਹਰ ਕਾਰਵਾਈ ਤੱਕ ਪਹੁੰਚ ਨਹੀਂ ਮਿਲਦੀ।

## ਅੱਗੇ ਕੀ ਹੈ

- ਅਗਲਾ: [MCP ਲਈ OAuth](../../05-AdvancedTopics/mcp-oauth2-demo/README.md),
  ਇਸ ਤੋਂ ਬਾਅਦ [Microsoft Entra ਸੁਰੱਖਿਆ](../../05-AdvancedTopics/mcp-security-entra/README.md).
- ਵਿਕਲਪਿਕ: [ਹੋਰ MCP ਹੋਸਟ ਸੈਟ ਅੱਪ ਕਰੋ](../12-mcp-hosts/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ਅਸਵੀਕਾਰੋਪਣ**:
ਇਸ ਦਸਤਾਵੇਜ਼ ਦਾ ਅਨੁਵਾਦ ਏਆਈ ਅਨੁਵਾਦ ਸੇਵਾ [Co-op Translator](https://github.com/Azure/co-op-translator) ਦੀ ਵਰਤੋਂ ਕਰਕੇ ਕੀਤਾ ਗਿਆ ਹੈ। ਜਦੋਂ ਕਿ ਅਸੀਂ ਸਹੀਤਾਵਾਂ ਲਈ ਯਤਨਸ਼ੀਲ ਹਾਂ, ਕਿਰਪਾ ਕਰਕੇ ਧਿਆਨ ਰੱਖੋ ਕਿ ਸਵੈਚਾਲਿਤ ਅਨੁਵਾਦਾਂ ਵਿੱਚ ਗਲਤੀਆਂ ਜਾਂ ਅਸਮੱਤਿਆਵਾਂ ਹੋ ਸਕਦੀਆਂ ਹਨ। ਮੂਲ ਦਸਤਾਵੇਜ਼ ਆਪਣੀ ਮੂਲ ਭਾਸ਼ਾ ਵਿੱਚ ਅਧਿਕਾਰਕ ਸਰੋਤ ਮੰਨਿਆ ਜਾਣਾ ਚਾਹੀਦਾ ਹੈ। ਜਰੂਰੀ ਜਾਣਕਾਰੀ ਲਈ, ਪੇਸ਼ੇਵਰ ਮਨੁੱਖੀ ਅਨੁਵਾਦ ਦੀ ਸਿਫ਼ਾਰਸ਼ ਕੀਤੀ ਜਾਂਦੀ ਹੈ। ਅਸੀਂ ਇਸ ਅਨੁਵਾਦ ਦੇ ਉਪਯੋਗ ਤੋਂ ਪੈਦਾ ਹੋਣ ਵਾਲੀਆਂ ਕਿਸੇ ਵੀ ਗਲਤਫਹਿਮੀਆਂ ਜਾਂ ਗਲਤ ਵਿਆਖਿਆਵਾਂ ਲਈ ਜਵਾਬਦੇਹ ਨਹੀਂ ਹਾਂ।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->