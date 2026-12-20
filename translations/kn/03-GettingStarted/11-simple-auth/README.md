# ಸರಳ ದೃಢೀಕರಣ

ಈ ಪಾಠವು [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**ಮಟ್ಟ:** ಮಧ್ಯಂತರ. **ಯೋಜಿತ ಸಮಯ:** ಸೆಟಪ್ ಹೊರತುಪಡಿಸಿ 60–120 ನಿಮಿಷಗಳು.
**ಪೂರ್ವಾಪೇಕ್ಷೆ:** [MCP ಭದ್ರತೆ](../../02-Security/README.md) ಮತ್ತು ಕಾರ್ಯನಿರ್ವಹಿಸುವ
ಸ್ಥಳೀಯ MCP ಸರ್ವರ್.

**ಕಲಿಕೆಯ ಹಾದಿ:** [ಹಿಂದಿನದು: MCP ಭದ್ರತೆ](../../02-Security/README.md) |
[ಮುಂದಿನದು: MCP ಗಾಗಿ OAuth](../../05-AdvancedTopics/mcp-oauth2-demo/README.md).

ಈ ಪಾಠವು OAuth
ಪಾಠಕ್ಕೂ ಮೊದಲು ರುಜುವಾತುಗಳು ಮತ್ತು ಟೋಕನ್ ಪರಿಶೀಲನೆಯನ್ನು ಪರಿಚಯಿಸುತ್ತದೆ. ಅನುಮತಿ ಸರ್ವರ್ ಪ್ರವೇಶ ಟೋಕನ್‌ಗಳನ್ನು ನೀಡುತ್ತದೆ; MCP ಸರ್ವರ್ ಒಂದು
ಸಂಪನ್ಮೂಲ ಸರ್ವರ್ ಆಗಿದ್ದು, ಪ್ರವೇಶ ನೀಡುವ ಮೊದಲು ಅವುಗಳನ್ನು ಪರಿಶೀಲಿಸುತ್ತದೆ. Python ಉದಾಹರಣೆಗೆ ಬಾಹ್ಯ ಇಶ್ಯೂರ್ ಅಗತ್ಯವಿದೆ.
TypeScript ಉದಾಹರಣೆಗಳು ಸ್ಥಳೀಯ ಬೋಧನಾ
ರುಜುವಾತುಗಳನ್ನು ಬಳಸುತ್ತವೆ ಮತ್ತು ಸಂಪೂರ್ಣ OAuth ಅಳವಡಿಕೆಯಲ್ಲ.

## ದೃಢೀಕರಣ ಎಂದರೆ ಏನು?

Auth ಎಂಬುದು authentication ಮತ್ತು authorization ಎಂಬುದರ ಸಂಕ್ಷಿಪ್ತ ರೂಪ. ನಾವು ಎರಡು ಕೆಲಸಗಳನ್ನು ಮಾಡಬೇಕು ಎಂಬುದೇ ಇದರ ಮೂಲ ವಿಚಾರ:

- **ಗುರುತಿನ ದೃಢೀಕರಣ** ಕರೆ ಮಾಡುವವರ ಗುರುತನ್ನು ಸ್ಥಾಪಿಸುತ್ತದೆ.
- **ಅನುಮತಿ ನೀಡುವಿಕೆ**, ಬಳಕೆದಾರರು ಕೇಳುತ್ತಿರುವ ಈ ನಿರ್ದಿಷ್ಟ ಸಂಪನ್ಮೂಲಗಳಿಗೆ ಪ್ರವೇಶ ಹೊಂದಿರಬೇಕೇ ಎಂಬುದನ್ನು ನಿರ್ಧರಿಸುವ ಪ್ರಕ್ರಿಯೆ. ಉದಾಹರಣೆಗೆ, ಈ ಆರ್ಡರ್‌ಗಳು ಅಥವಾ ಉತ್ಪನ್ನಗಳು; ಅಥವಾ ಇನ್ನೊಂದು ಉದಾಹರಣೆಯಾಗಿ, ವಿಷಯವನ್ನು ಓದಲು ಅನುಮತಿ ಇದ್ದು ಅಳಿಸಲು ಇಲ್ಲವೇ ಎಂಬುದು.

## ರುಜುವಾತುಗಳು: ನಾವು ಯಾರೆಂದು ಸಿಸ್ಟಮ್‌ಗೆ ತಿಳಿಸುವ ವಿಧಾನ

ಕ್ಲೈಂಟ್ ಸರ್ವರ್‌ಗೆ ರುಜುವಾತನ್ನು ಒದಗಿಸುತ್ತದೆ. ಉದಾಹರಣೆಗಳಲ್ಲಿ ಪಾಸ್‌ವರ್ಡ್, API
ಕೀ ಅಥವಾ ಪ್ರವೇಶ ಟೋಕನ್ ಸೇರಿವೆ. API ಕೀ ಅಥವಾ bearer token ನಿರ್ದಿಷ್ಟ
ವ್ಯಕ್ತಿಯನ್ನು ಗುರುತಿಸಬೇಕೆಂದಿಲ್ಲ.

ಇದರಲ್ಲಿ "Authorization" ಎಂಬ ಹೆಡರ್ ಮೂಲಕ ಹೀಗೆ ಕಳುಹಿಸುವುದು ಸೇರಿದೆ:

```http
Authorization: Bearer secret123
```

ಇದು ಮಾದರಿ ಉದಾಹರಣೆಯಲ್ಲಿನ bearer ರುಜುವಾತನ್ನು ತೋರಿಸುತ್ತದೆ; HTTP Basic authentication ಅಲ್ಲ. Basic ಬೇರೆ ಹೆಡರ್ ರೂಪವನ್ನು ಬಳಸುತ್ತದೆ, `Authorization: Basic <base64(username:password)>`. ನೈಜ ಅಪ್ಲಿಕೇಶನ್‌ನಲ್ಲಿ ಈ ಎರಡೂ ರೀತಿಯ ರಹಸ್ಯಗಳನ್ನು ಕೋಡ್‌ನಲ್ಲಿ ಎಂದಿಗೂ ಹಾರ್ಡ್‌ಕೋಡ್ ಮಾಡಬೇಡಿ. ಒಟ್ಟಾರೆ ಹರಿವು ಹೀಗಿರುತ್ತದೆ:

ಬಳಕೆದಾರರು ಕ್ಲೈಂಟ್‌ನಿಂದ ಡೇಟಾ ಕೇಳುತ್ತಾರೆ. ಕ್ಲೈಂಟ್ ವಿನಂತಿ ಮತ್ತು ಅದರ
ರುಜುವಾತನ್ನು ಸರ್ವರ್‌ಗೆ ಕಳುಹಿಸುತ್ತದೆ. ಸರ್ವರ್ ಡೇಟಾವನ್ನು ಹಿಂತಿರುಗಿಸುತ್ತದೆ ಅಥವಾ
ರುಜುವಾತು ಮಾನ್ಯವಾಗಿಲ್ಲದಿದ್ದರೆ 401 ಪ್ರತಿಕ್ರಿಯೆ ನೀಡುತ್ತದೆ.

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

MCP ಹ್ಯಾಂಡ್ಲರ್ ಚಾಲನೆಯಾಗುವ ಮೊದಲು ದೃಢೀಕರಣ ಪದರವು ರುಜುವಾತುಗಳನ್ನು ಪರಿಶೀಲಿಸುತ್ತದೆ.
ಈ [Python ಅಭ್ಯಾಸವು](#-2--implement-a-middleware-for-the-server) SDK ಅನ್ನು
ಇಶ್ಯೂರ್ ನೀಡಿದ ಟೋಕನ್‌ಗಳನ್ನು ಪರಿಶೀಲಿಸುವಂತೆ ಮತ್ತು ಅಗತ್ಯವಿರುವ `Admin.Write` scope ಅನ್ನು ಕೇಳುವಂತೆ ಕಾನ್ಫಿಗರ್ ಮಾಡುತ್ತದೆ.
ರುಜುವಾತುಗಳಿಲ್ಲದ ವಿನಂತಿಗೆ 401 challenge ಬರುತ್ತದೆ ಎಂಬುದನ್ನೂ ಇದು ಪರಿಶೀಲಿಸುತ್ತದೆ.
ಈ [TypeScript ಕ್ಲೈಂಟ್ ಅಭ್ಯಾಸವು](#-3--send-web-request-with-credential-via-header)
ಸ್ಥಳೀಯ ಬೋಧನಾ ಸರ್ವರ್‌ಗೆ bearer token ಕಳುಹಿಸುತ್ತದೆ.

Python ಮೂಲ ಮಾದರಿಗೆ ಇದರ ಬದಲು `mcp:read` ಅಗತ್ಯವಿದೆ; ನೀವು ಚಾಲನೆ ಮಾಡುತ್ತಿರುವ ಸರ್ವರ್‌ಗೆ ಅಗತ್ಯವಿರುವ
scope ಹೊಂದಿರುವ ಟೋಕನ್ ಅನ್ನು ವಿನಂತಿಸಿ.

ಸರ್ವರ್ ಕಾಣೆಯಾದ ಅಥವಾ ಅಮಾನ್ಯ ರುಜುವಾತುಗಳಿಗೆ 401 ನೀಡುತ್ತದೆ. ಮಾನ್ಯ ರುಜುವಾತಿಗೆ
ಅನುಮತಿ ಇಲ್ಲದಿದ್ದರೆ 403 ಬರಬಹುದು.

## ಅಭ್ಯಾಸ: ದೃಢೀಕರಣವನ್ನು ಅಳವಡಿಸಿ

ನಮ್ಮ ಜ್ಞಾನವನ್ನು ಬಳಸಿಕೊಂಡು ಅದನ್ನು ಅಳವಡಿಸಲು ಪ್ರಯತ್ನಿಸೋಣ. ಯೋಜನೆ ಇಲ್ಲಿದೆ:

ಸರ್ವರ್

- ವೆಬ್ ಸರ್ವರ್ ಮತ್ತು MCP ಇನ್‌ಸ್ಟನ್ಸ್ ರಚಿಸಿ.
- ಸರ್ವರ್‌ಗಾಗಿ ಮಿಡಲ್‌ವೇರ್ ಅಳವಡಿಸಿ.

ಕ್ಲೈಂಟ್ 

- ಹೆಡರ್ ಮೂಲಕ ರುಜುವಾತಿನೊಂದಿಗೆ ವೆಬ್ ವಿನಂತಿ ಕಳುಹಿಸಿ.

### -1- ವೆಬ್ ಸರ್ವರ್ ಮತ್ತು MCP ಇನ್‌ಸ್ಟನ್ಸ್ ರಚಿಸಿ

> [!NOTE]
> TypeScript ಉದಾಹರಣೆಗಳು ದೃಢೀಕರಿಸಲಾದ,
> ಸ್ವಯಂ-ಸಂಪೂರ್ಣ `2026-07-28` ವಿನಂತಿಗಳೊಂದಿಗೆ modular SDK 2.4.0 ಅನ್ನು ಬಳಸುತ್ತವೆ. ಇಲ್ಲಿ initialization handshake
> ಅಥವಾ protocol session ID ಇಲ್ಲ. ನೋಡಿ:
> [MCP ನಲ್ಲಿ ಏನು ಬದಲಾಗಿದೆ: 2026-07-28ರ Specification](../../01-CoreConcepts/mcp-2026-07-28.md).

ಮೊದಲ ಹಂತದಲ್ಲಿ, ನಾವು ವೆಬ್ ಸರ್ವರ್ ಇನ್‌ಸ್ಟನ್ಸ್ ಮತ್ತು MCP ಸರ್ವರ್ ಅನ್ನು ರಚಿಸಬೇಕು.

**Python**

Python SDK 2.3.0 authentication ಇಂಟರ್‌ಫೇಸ್‌ಗಳೊಂದಿಗೆ MCP ಸರ್ವರ್ ರಚಿಸಿ
ಮತ್ತು ಅದರ stateless HTTP ಅಪ್ಲಿಕೇಶನ್ ಅನ್ನು ಚಲಾಯಿಸಿ. ಪ್ರತ್ಯೇಕ ಪರಿಸರದಲ್ಲಿ
[ಮೂಲ ಮಾದರಿಯ ಸೆಟಪ್](./code/basic/python/README.md) ಅಥವಾ
[ಪರಿಹಾರದ ಸೆಟಪ್](./solution/python/README.md) ಅನುಸರಿಸಿ.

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

ಈ ಕೋಡ್‌ನಲ್ಲಿ ನಾವು:

- ವೆರಿಫೈಯರ್, ಅಗತ್ಯವಿರುವ scope ಮತ್ತು ಸಂರಕ್ಷಿತ ಸಂಪನ್ಮೂಲದ ಮೆಟಾಡೇಟಾವನ್ನು ಕಾನ್ಫಿಗರ್ ಮಾಡುತ್ತೇವೆ.
- clock tool ಅನ್ನು ನೋಂದಾಯಿಸಿ, Host ಮತ್ತು Origin ಪರಿಶೀಲನೆಗಳೊಂದಿಗೆ loopback ನಲ್ಲಿ ಸರ್ವರ್ ಚಲಾಯಿಸುತ್ತೇವೆ.

**TypeScript**

ಇಲ್ಲಿ ನಾವು MCP Server ಇನ್‌ಸ್ಟನ್ಸ್ ರಚಿಸುತ್ತೇವೆ.

```typescript
import { createMcpHandler, McpServer } from "@modelcontextprotocol/server";
import { toNodeHandler } from "@modelcontextprotocol/node";
```

ಪ್ರತಿ ವಿನಂತಿಗೂ ಹೊಸ ಸರ್ವರ್ ರಚಿಸಲು `createMcpHandler` ಬಳಸಿ. ವಿನಂತಿಯನ್ನು `toNodeHandler`ಗೆ ಫಾರ್ವರ್ಡ್ ಮಾಡುವ ಮೊದಲು ದೃಢೀಕರಿಸಿ; session transports ಸಂಗ್ರಹಿಸಬೇಡಿ:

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

ಈ ಹ್ಯಾಂಡ್ಲರ್ ಆಧುನಿಕ, ಪ್ರತಿ-ವಿನಂತಿಯ HTTP ಅನ್ನು ಒದಗಿಸುತ್ತದೆ. ಇದು session‌ಗಳನ್ನು ಆರಂಭಿಸುವುದಿಲ್ಲ ಅಥವಾ ಸ್ವತಂತ್ರ GET streams ತೆರೆಯುವುದಿಲ್ಲ.

ಮುಂದೆ, MCP ವಿನಂತಿಗಳನ್ನು ನಿರ್ವಹಿಸುವ ಮೊದಲು ಒಳಬರುವ ರುಜುವಾತನ್ನು ಪರಿಶೀಲಿಸಿ.

### -2- ಸರ್ವರ್‌ಗಾಗಿ ಮಿಡಲ್‌ವೇರ್ ಅಳವಡಿಸಿ

ದೃಢೀಕರಣ ಪದರವು `Authorization` ಹೆಡರ್ ಅನ್ನು ಪರಿಶೀಲಿಸುತ್ತದೆ; ಇದರಿಂದ ವಿನಂತಿಯು
tools ಪಟ್ಟಿಮಾಡುವ, resource ಓದುವ ಅಥವಾ ಇನ್ನೊಂದು MCP ವೈಶಿಷ್ಟ್ಯವನ್ನು ಕರೆಯುವ ಮೊದಲು ಪರಿಶೀಲನೆ ನಡೆಯುತ್ತದೆ. Python SDK
ಈ ಪದರವನ್ನು ಒದಗಿಸುತ್ತದೆ; TypeScript ಉದಾಹರಣೆಯು ತನ್ನದೇ ಸ್ಥಳೀಯ ಟೋಕನ್ ಪರಿಶೀಲನೆ ನಡೆಸುತ್ತದೆ.

**Python**

SDK ದೃಢೀಕರಣ ಪದರವನ್ನು ಒದಗಿಸುತ್ತದೆ. ಸರ್ವರ್ ಚಾಲನೆಯಲ್ಲಿರುವಾಗ,
ಇಲ್ಲದ ವಿನಂತಿಯನ್ನು ಪರಿಶೀಲಿಸಿ `Authorization` ಹೆಡರ್:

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

ಕ್ಲೈಂಟ್ ದೃಢೀಕರಣದಲ್ಲಿ ವಿಫಲವಾಗಿರುವುದರಿಂದ ಇಲ್ಲಿ ನಾವು 401 unauthorized ಸಂದೇಶ ಕಳುಹಿಸುತ್ತೇವೆ.

ಅಮಾನ್ಯ ರುಜುವಾತಿಗೂ 401 Unauthorized ಬರಬೇಕು. ಅನುಮತಿಯಿಲ್ಲದ ಮಾನ್ಯ ರುಜುವಾತಿಗೆ
403 Forbidden ಬರಬಹುದು. SDK ವೆರಿಫೈಯರ್ ಅನ್ನು ಕಾನ್ಫಿಗರ್ ಮಾಡಿ:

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

ಪರಿಹಾರದಲ್ಲಿನ `JWTVerifier` ಅಳವಡಿಕೆಯು ಇಶ್ಯೂರ್,
audience, ಸಹಿ, ಅವಧಿ ಮುಕ್ತಾಯ ಮತ್ತು ಅಗತ್ಯ claims ಅನ್ನು ಇಶ್ಯೂರ್‌ನ JWKS ಬಳಸಿ ಪರಿಶೀಲಿಸುತ್ತದೆ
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

ರುಜುವಾತುಗಳನ್ನು ಮೂಲ ಕೋಡ್‌ನಿಂದ ಹೊರಗಿಡಿ ಮತ್ತು ವಿಶ್ವಾಸಾರ್ಹ ಇಶ್ಯೂರ್ ಹಾಗೂ
ಅದರ ಕೀಗಳನ್ನು ವಿಶ್ವಾಸಾರ್ಹ ಡಿಪ್ಲಾಯ್‌ಮೆಂಟ್ ಕಾನ್ಫಿಗರೇಶನ್ ಮೂಲಕ ಹೊಂದಿಸಿ.

**TypeScript**

ಮೇಲಿನ Node HTTP ಸರ್ವರ್ ವಿನಂತಿಗಳನ್ನು ಫಾರ್ವರ್ಡ್ ಮಾಡುವ ಮೊದಲು ರುಜುವಾತುಗಳನ್ನು ಪರಿಶೀಲಿಸುತ್ತದೆ.

ನಾವು ಮಾಡಬೇಕಾದದ್ದು:

- ಒದಗಿಸಿದ ರುಜುವಾತನ್ನು ಪರಿಶೀಲಿಸಲು request ವೇರಿಯಬಲ್‌ನೊಂದಿಗೆ ಸಂವಹನ ನಡೆಸಿ, ಅದನ್ನು `Authorization` ಪ್ರಾಪರ್ಟಿಯಲ್ಲಿ ಹುಡುಕಿ.
- ರುಜುವಾತನ್ನು ಪರಿಶೀಲಿಸಿ; ಅದು ಮಾನ್ಯವಾಗಿದ್ದರೆ ವಿನಂತಿಯನ್ನು ಮುಂದುವರಿಯಲು ಬಿಡಿ ಮತ್ತು ಕ್ಲೈಂಟ್‌ನ MCP ವಿನಂತಿ ಸೂಕ್ತ ಕೆಲಸ ಮಾಡುವಂತೆ ಮಾಡಿ (ಉದಾ., tools ಪಟ್ಟಿಮಾಡುವುದು, resource ಓದುವುದು ಅಥವಾ MCP ಗೆ ಸಂಬಂಧಿಸಿದ ಇತರ ಕೆಲಸ).

ಮೊದಲಿಗೆ, ಆರಂಭದಲ್ಲೇ ಸರ್ವರ್-ಸೈಡ್ ಬೋಧನಾ ಟೋಕನ್ ಅನ್ನು ಕಡ್ಡಾಯಗೊಳಿಸಿ:

```typescript
const token = process.env.MCP_TOKEN;
if (!token) throw new Error("Set MCP_TOKEN before starting the server");
```

ಮುಂದೆ, ವಿನಂತಿಯ ರುಜುವಾತನ್ನು ಹೋಲಿಸಿ; ಅದು ಇಲ್ಲದಿದ್ದರೆ ಅಥವಾ ಅಮಾನ್ಯವಾಗಿದ್ದರೆ ತಿರಸ್ಕರಿಸಿ:

```typescript
const supplied = Buffer.from(req.headers.authorization ?? "");
if (supplied.length !== expected.length || !timingSafeEqual(supplied, expected)) {
  res.writeHead(401, { "WWW-Authenticate": 'Bearer realm="local-mcp-lesson"' }).end("Unauthorized");
  return;
}
```

ಅಮಾನ್ಯ ರುಜುವಾತಿಗೆ 401 ಬರುತ್ತದೆ. ಕಾರ್ಯಾಚರಣೆಗೆ ಸಾಕಷ್ಟು ಅನುಮತಿಯಿಲ್ಲದ ಮಾನ್ಯ ರುಜುವಾತಿಗೆ 403 ಬರುತ್ತದೆ.

ಸ್ವೀಕರಿಸಿದ ವಿನಂತಿಯು MCP ಹ್ಯಾಂಡ್ಲರ್‌ಗೆ ಮುಂದುವರಿಯುತ್ತದೆ:

```typescript
// Only authenticated requests reach this adapter.
await handler(req, res);
```

ಕ್ಲೈಂಟ್ ಕಳುಹಿಸುತ್ತಿದೆ ಎಂದು ನಾವು ನಿರೀಕ್ಷಿಸುವ ರುಜುವಾತನ್ನು ಪರಿಶೀಲಿಸುವ ಮಿಡಲ್‌ವೇರ್ ಸ್ವೀಕರಿಸುವಂತೆ ವೆಬ್ ಸರ್ವರ್ ಅನ್ನು ಸಿದ್ಧಪಡಿಸಿದ್ದೇವೆ. ಹಾಗಾದರೆ ಕ್ಲೈಂಟ್ ಬಗ್ಗೆ ಏನು?

### -3- ಹೆಡರ್ ಮೂಲಕ ರುಜುವಾತಿನೊಂದಿಗೆ ವೆಬ್ ವಿನಂತಿ ಕಳುಹಿಸಿ

ಕ್ಲೈಂಟ್ ಹೆಡರ್ ಮೂಲಕ ರುಜುವಾತನ್ನು ಕಳುಹಿಸುತ್ತಿದೆಯೆಂದು ಖಚಿತಪಡಿಸಿಕೊಳ್ಳಬೇಕು. ಇದಕ್ಕಾಗಿ MCP ಕ್ಲೈಂಟ್ ಬಳಸುವುದರಿಂದ, ಅದನ್ನು ಹೇಗೆ ಮಾಡಬೇಕೆಂದು ತಿಳಿದುಕೊಳ್ಳಬೇಕು.

**Python**

ಕ್ಲೈಂಟ್‌ಗಾಗಿ, ನಮ್ಮ ರುಜುವಾತಿನೊಂದಿಗೆ ಹೆಡರ್ ಅನ್ನು ಹೀಗೆ ಕಳುಹಿಸಬೇಕು:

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

ನಾವು HTTP ಕ್ಲೈಂಟ್‌ನ `headers` ಪ್ರಾಪರ್ಟಿಯನ್ನು ಹೀಗೆ ಭರ್ತಿ ಮಾಡಿರುವುದನ್ನು ಗಮನಿಸಿ `headers={"Authorization": f"Bearer {token}"}`. Python SDK 2.x ನಲ್ಲಿ, headers, timeouts ಮತ್ತು auth ಅನ್ನು ನೀವು ಒದಗಿಸುವ `httpx2.AsyncClient` ನಲ್ಲಿ ಕಾನ್ಫಿಗರ್ ಮಾಡಲಾಗುತ್ತದೆ `streamable_http_client`.

**TypeScript**

ಇದನ್ನು ನಾವು ಎರಡು ಹಂತಗಳಲ್ಲಿ ಮಾಡಬಹುದು:

1. ನಮ್ಮ ರುಜುವಾತಿನೊಂದಿಗೆ ಕಾನ್ಫಿಗರೇಶನ್ ಆಬ್ಜೆಕ್ಟ್ ಭರ್ತಿ ಮಾಡಿ.
2. ಕಾನ್ಫಿಗರೇಶನ್ ಆಬ್ಜೆಕ್ಟ್ ಅನ್ನು transport ಗೆ ಒದಗಿಸಿ.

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

ಮೇಲೆ ನಾವು `options` ಆಬ್ಜೆಕ್ಟ್ ರಚಿಸಿ ಅದರ headers ಅನ್ನು `requestInit` ಪ್ರಾಪರ್ಟಿಯ ಅಡಿಯಲ್ಲಿ ಇರಿಸಬೇಕಾದುದನ್ನು ಇಲ್ಲಿ ಕಾಣಬಹುದು.

ಮುಖ್ಯ: ಆದರೆ ಇಲ್ಲಿಂದ ಇದನ್ನು ಹೇಗೆ ಸುಧಾರಿಸಬಹುದು? ಪ್ರಸ್ತುತ ಅಳವಡಿಕೆಯಲ್ಲಿ ಕೆಲವು ಸಮಸ್ಯೆಗಳಿವೆ. HTTPS ಕನಿಷ್ಠಪಕ್ಷ ಇಲ್ಲದಿದ್ದರೆ, ಹೀಗೆ ರುಜುವಾತು ಕಳುಹಿಸುವುದು ಅಪಾಯಕಾರಿಯೇ ಸರಿ. ಅದಿದ್ದರೂ, ರುಜುವಾತು ಕಳವಾಗಬಹುದು; ಆದ್ದರಿಂದ ಟೋಕನ್ ಅನ್ನು ಸುಲಭವಾಗಿ ಹಿಂಪಡೆಯಲು ಮತ್ತು ಅದು ಜಗತ್ತಿನ ಯಾವ ಭಾಗದಿಂದ ಬರುತ್ತಿದೆ, ವಿನಂತಿಗಳು ಅತಿಯಾಗಿ ಪದೇಪದೇ ನಡೆಯುತ್ತಿವೆಯೇ (ಬಾಟ್‌ನಂತಹ ವರ್ತನೆ ಇದೆಯೇ)ಎಂಬಂತಹ ಹೆಚ್ಚುವರಿ ಪರಿಶೀಲನೆಗಳನ್ನು ಸೇರಿಸಲು ಸಾಧ್ಯವಾಗುವ ವ್ಯವಸ್ಥೆ ಬೇಕು. ಸಂಕ್ಷಿಪ್ತವಾಗಿ ಹೇಳುವುದಾದರೆ, ಹಲವು ಕಾಳಜಿಗಳಿವೆ. 

ಈ ಸ್ಥಳೀಯ ಉದಾಹರಣೆ ಕಲಿಕೆಯ ಆರಂಭಿಕ ಹಂತ ಮಾತ್ರ; ಇದು ಉತ್ಪಾದನಾ ಪರಿಸರಕ್ಕೆ ಸೂಕ್ತವಾದ
ದೃಢೀಕರಣ ವಿನ್ಯಾಸವಲ್ಲ. ಮುಂದೆ, JSON Web Token (JWT) ಸ್ವರೂಪವನ್ನೂ ಟೋಕನ್ ಆಧಾರಿತ ವಿನ್ಯಾಸಕ್ಕೆ ಅಗತ್ಯವಿರುವ
ಹೆಚ್ಚುವರಿ ಪರಿಶೀಲನೆಗಳನ್ನೂ ಅನ್ವೇಷಿಸಿ.

## JSON Web Tokens, JWT

JWT ಯಲ್ಲಿ claims ಇರುತ್ತವೆ ಮತ್ತು ಸ್ವೀಕರಿಸುವವರು ಅದರ ಸಮಗ್ರತೆಯನ್ನು ಪರಿಶೀಲಿಸಲು ಸಾಧ್ಯವಾಗುವಂತೆ ಸಾಮಾನ್ಯವಾಗಿ ಅದಕ್ಕೆ ಸಹಿ ಹಾಕಲಾಗುತ್ತದೆ.
JWT ಒಂದರಿಂದಲೇ ಕರೆ ಮಾಡುವವರ ದೃಢೀಕರಣವಾಗುವುದಿಲ್ಲ ಅಥವಾ ಸುರಕ್ಷಿತ
ಅನುಮತಿ ಖಚಿತವಾಗುವುದಿಲ್ಲ:

- **ಬಳಸುವ ಮೊದಲು ಪರಿಶೀಲಿಸಿ.** ಸಹಿ, ಅನುಮತಿಸಲಾದ algorithm, issuer,
  audience, ಅವಧಿ ಮುಕ್ತಾಯ ಮತ್ತು ನಿಮ್ಮ ನೀತಿಗೆ ಅಗತ್ಯವಿರುವ ಇತರ claims ಪರಿಶೀಲಿಸಿ. ಟೋಕನ್ ಅನ್ನು decode ಮಾಡುವುದೇ
  ಪರಿಶೀಲನೆ ಅಲ್ಲ.
- **ಪ್ರವೇಶವನ್ನು ಮಿತಿಗೊಳಿಸಿ.** ಪ್ರತಿ ಕಾರ್ಯಾಚರಣೆಗೂ scopes ಅಥವಾ roles ಪರಿಶೀಲಿಸಿ. Claims ಸ್ವಯಂಚಾಲಿತವಾಗಿ
  ಅನುಮತಿಗಳನ್ನು ಜಾರಿಗೆ ತರುವುದಿಲ್ಲ; ಸಹಿ ಮಾಡಲಾದ payload ಅಗತ್ಯವಾಗಿ
  ಎನ್‌ಕ್ರಿಪ್ಟ್ ಆಗಿರಬೇಕೆಂದಿಲ್ಲ.
- **ರುಜುವಾತುಗಳನ್ನು ರಕ್ಷಿಸಿ.** ಸ್ಥಳೀಯ loopback ಹೊರಗೆ HTTPS ಬಳಸಿ, ಟೋಕನ್‌ಗಳನ್ನು ಹಂಚುವುದನ್ನು ತಪ್ಪಿಸಿ
  ಮತ್ತು ಅಪ್ಲಿಕೇಶನ್‌ಗೆ ಸೂಕ್ತವಾದ ಕಡಿಮೆ ಅವಧಿಯನ್ನು ಬಳಸಿ.
- **ಹಿಂಪಡೆಯುವಿಕೆಗೆ ಯೋಜಿಸಿ.** ಸ್ವಯಂ-ಸಂಪೂರ್ಣ ಟೋಕನ್ ಸ್ವಯಂಚಾಲಿತವಾಗಿ
  ಹಿಂಪಡೆಯುವಿಕೆ ಅಥವಾ introspection ಒದಗಿಸುವುದಿಲ್ಲ. ಇವುಗಳಿಗೆ ಗುರುತು ವ್ಯವಸ್ಥೆ
  ಮತ್ತು ಸಂಪನ್ಮೂಲ ಸರ್ವರ್‌ನ ಬೆಂಬಲ ಅಗತ್ಯವಿದೆ.

ಗುರುತು ಒದಗಿಸುವವರು OAuth ಮತ್ತು OpenID Connect
ಹರಿವುಗಳ ಭಾಗವಾಗಿ ಟೋಕನ್‌ಗಳನ್ನು ನೀಡಬಹುದು. ಈ ಸ್ಥಳೀಯ ಅಭ್ಯಾಸವು ಟೋಕನ್‌ನ ಕಾರ್ಯವಿಧಾನವನ್ನು ತೋರಿಸುತ್ತದೆ; ಸಂಪೂರ್ಣ OAuth ಹರಿವನ್ನಲ್ಲ.

## JWT ಪರಿಶೀಲನೆಯನ್ನು ಅನ್ವೇಷಿಸಿ

ಒಟ್ಟಾರೆ ಮಟ್ಟದಲ್ಲಿ ನಾವು ಮಾಡಬೇಕಾದ ಬದಲಾವಣೆಗಳು:

- **JWT ಟೋಕನ್ ರಚಿಸಲು ಕಲಿಯುವುದು** ಮತ್ತು ಅದನ್ನು ಕ್ಲೈಂಟ್‌ನಿಂದ ಸರ್ವರ್‌ಗೆ ಕಳುಹಿಸಲು ಸಿದ್ಧಗೊಳಿಸುವುದು.
- **JWT ಟೋಕನ್ ಪರಿಶೀಲಿಸುವುದು**, ಮತ್ತು ಅದು ಮಾನ್ಯವಾಗಿದ್ದರೆ ಕ್ಲೈಂಟ್‌ಗೆ ನಮ್ಮ ಸಂಪನ್ಮೂಲಗಳನ್ನು ಬಳಸಲು ಅವಕಾಶ ನೀಡುವುದು.
- **ಟೋಕನ್ ಸಂಗ್ರಹಣೆಯನ್ನು ಸುರಕ್ಷಿತಗೊಳಿಸಿ**. ಈ ಟೋಕನ್ ಅನ್ನು ಹೇಗೆ ಸಂಗ್ರಹಿಸುತ್ತೇವೆ ಎಂಬುದನ್ನು ನಿರ್ಧರಿಸಿ.
- **ರೂಟ್‌ಗಳನ್ನು ರಕ್ಷಿಸಿ**. ರೂಟ್‌ಗಳನ್ನು ರಕ್ಷಿಸಬೇಕು; ನಮ್ಮ ಸಂದರ್ಭದಲ್ಲಿ, ರೂಟ್‌ಗಳು ಮತ್ತು ನಿರ್ದಿಷ್ಟ MCP ವೈಶಿಷ್ಟ್ಯಗಳನ್ನು ರಕ್ಷಿಸಬೇಕು.
- **ಟೋಕನ್ ನವೀಕರಣವನ್ನು ಪರಿಗಣಿಸಿ**. ಉತ್ಪಾದನಾ ಗುರುತು ವ್ಯವಸ್ಥೆಯು
  refresh tokens ನೀಡಬಹುದು ಮತ್ತು ಅವನ್ನು ಪರ್ಯಾಯವಾಗಿ ನವೀಕರಿಸಬಹುದು; ಈ ಸ್ಥಳೀಯ ಅಭ್ಯಾಸವು ಆ ಹರಿವನ್ನು ಅಳವಡಿಸುವುದಿಲ್ಲ.

### -1- JWT ಟೋಕನ್ ರಚಿಸಿ

ಮೊದಲಿಗೆ, JWT ಟೋಕನ್‌ನಲ್ಲಿ ಈ ಭಾಗಗಳಿರುತ್ತವೆ:

- **header**, ಬಳಸಿದ algorithm ಮತ್ತು ಟೋಕನ್ ಪ್ರಕಾರ.
- **payload**, sub ನಂತಹ claims (ಟೋಕನ್ ಪ್ರತಿನಿಧಿಸುವ ಬಳಕೆದಾರ ಅಥವಾ ಘಟಕ. ದೃಢೀಕರಣ ಸನ್ನಿವೇಶದಲ್ಲಿ ಇದು ಸಾಮಾನ್ಯವಾಗಿ ಬಳಕೆದಾರರ ID ಆಗಿರುತ್ತದೆ), exp (ಅದು ಯಾವಾಗ ಅವಧಿ ಮುಗಿಯುತ್ತದೆ) role (ಪಾತ್ರ)
- **signature**, ರಹಸ್ಯ ಅಥವಾ ಖಾಸಗಿ ಕೀಲಿಯಿಂದ ಸಹಿ ಮಾಡಿರುವುದು.

ಇದಕ್ಕಾಗಿ, header ಮತ್ತು payload ರಚಿಸಿ, ಅವುಗಳ ಮೂಲಕ encoded token ನಿರ್ಮಿಸಬೇಕು.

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

ಮೇಲಿನ ಕೋಡ್‌ನಲ್ಲಿ ನಾವು:

- ರಚಿಸಿದ RSA ಖಾಸಗಿ ಕೀಲಿಯನ್ನು ಬಳಸಿ RS256 ಮೂಲಕ ಟೋಕನ್‌ಗೆ ಸಹಿ ಹಾಕಿದ್ದೇವೆ.
- issuer, audience, subject, client ID, scope, ನೀಡಿದ ಸಮಯ ಮತ್ತು ಅವಧಿ ಮುಕ್ತಾಯದ
  claims ಸೇರಿಸಿ, ನಂತರ ಅನುಗುಣವಾದ ಸಾರ್ವಜನಿಕ ಕೀಲಿಯಿಂದ ಟೋಕನ್ ಪರಿಶೀಲಿಸಿದ್ದೇವೆ.

**TypeScript**

ಇಲ್ಲಿ JWT ಟೋಕನ್ ರಚಿಸಲು ಸಹಾಯ ಮಾಡುವ ಕೆಲವು dependencies ಅಗತ್ಯವಿವೆ.
ಸೆಟಪ್‌ಗಾಗಿ [TypeScript ಪರಿಹಾರ ಮಾರ್ಗದರ್ಶಿಯನ್ನು](./solution/typescript/README.md) ಅನುಸರಿಸಿ. ಇದರ
generator ಟೋಕನ್ ಅನ್ನು ಮುದ್ರಿಸದೆ `.env.token` ಅನ್ನು ಬದಲಿಸುತ್ತದೆ ಅಥವಾ ಟೋಕನ್ ಅನ್ನು
ಮಾರ್ಪಡಿಸುವುದಿಲ್ಲ `.env`. ಟೋಕನ್ ಹಂಚಿಕೊಳ್ಳಬೇಡಿ ಅಥವಾ ಫೈಲ್ ಅನ್ನು commit ಮಾಡಬೇಡಿ.
POSIX ಸಿಸ್ಟಮ್‌ಗಳಲ್ಲಿ, generator ಬರೆಯುವ ಮೊದಲು ಹೊಸ ಮತ್ತು ಈಗಿರುವ ಟೋಕನ್ ಫೈಲ್‌ಗಳ ಪ್ರವೇಶವನ್ನು
ಮಾಲೀಕರಿಗೆ ಮಾತ್ರ ಸೀಮಿತಗೊಳಿಸುತ್ತದೆ. Windows ನಲ್ಲಿ, ಫೈಲ್‌ನ ACL ಅನ್ನು ನೀವೇ ನಿರ್ಬಂಧಿಸಿ;
POSIX mode bits Windows ACL ರಕ್ಷಣೆಯನ್ನು ಒದಗಿಸುವುದಿಲ್ಲ.

Dependencies

```sh

npm install jsonwebtoken
npm install --save-dev @types/jsonwebtoken
```

ಈಗ ಅದು ಸಿದ್ಧವಾಗಿರುವುದರಿಂದ, header ಮತ್ತು payload ರಚಿಸಿ, ಅವುಗಳ ಮೂಲಕ encoded token ನಿರ್ಮಿಸೋಣ.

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

ಈ ಟೋಕನ್:

HS256 ಬಳಸಿ ಸಹಿ ಮಾಡಲಾಗಿದೆ
1 ಗಂಟೆಯವರೆಗೆ ಮಾನ್ಯವಾಗಿರುತ್ತದೆ
sub, name, admin, iat ಮತ್ತು exp ನಂತಹ claims ಒಳಗೊಂಡಿದೆ.

### -2- ಟೋಕನ್ ಪರಿಶೀಲಿಸಿ

ಟೋಕನ್ ಅನ್ನು ಪರಿಶೀಲಿಸುವುದೂ ಅಗತ್ಯ. ಕ್ಲೈಂಟ್ ಕಳುಹಿಸುತ್ತಿರುವುದು ನಿಜವಾಗಿಯೂ ಮಾನ್ಯವೇ ಎಂದು ಖಚಿತಪಡಿಸಿಕೊಳ್ಳಲು ಸರ್ವರ್‌ನಲ್ಲಿ ಇದನ್ನು ಮಾಡಬೇಕು. ಇಲ್ಲಿ ಅದರ ರಚನೆಯಿಂದ ಹಿಡಿದು ಮಾನ್ಯತೆಯವರೆಗೆ ಹಲವು ಪರಿಶೀಲನೆಗಳನ್ನು ಮಾಡಬೇಕು. ಬಳಕೆದಾರರು ನಿಮ್ಮ ಸಿಸ್ಟಮ್‌ನಲ್ಲಿದ್ದಾರೆಯೇ ಮತ್ತು ಇನ್ನಷ್ಟು ಸಂಗತಿಗಳನ್ನು ತಿಳಿಯಲು ಇತರ ಪರಿಶೀಲನೆಗಳನ್ನೂ ಸೇರಿಸಲು ಪ್ರೋತ್ಸಾಹಿಸಲಾಗುತ್ತದೆ.

ಟೋಕನ್ ಪರಿಶೀಲಿಸಲು, ಅದನ್ನು ಓದಬಹುದಾಗುವಂತೆ decode ಮಾಡಿ, ನಂತರ ಅದರ ಮಾನ್ಯತೆಯನ್ನು ಪರಿಶೀಲಿಸಲು ಪ್ರಾರಂಭಿಸಬೇಕು:

**Python**

```python
# After defining demonstrate() from the JWT lab:
claims = demonstrate()
print(claims)
```

ಈ `demonstrate` ಫಂಕ್ಷನ್ ಸಾರ್ವಜನಿಕ ಕೀಲಿಯಿಂದ ಸಹಿಯನ್ನು ಪರಿಶೀಲಿಸುತ್ತದೆ ಮತ್ತು
ಕಾನ್ಫಿಗರ್ ಮಾಡಿದ claims ಪರಿಶೀಲಿಸುತ್ತದೆ. ಪರಿಶೀಲನೆ ವಿಫಲವಾದರೆ exception ಉಂಟಾಗುತ್ತದೆ.

**TypeScript**

ಇಲ್ಲಿ ನಾವು `jwt.verify` ಅನ್ನು ಕರೆದು, ಟೋಕನ್‌ನ decode ಮಾಡಿದ ಆವೃತ್ತಿಯನ್ನು ಪಡೆದು ಮತ್ತಷ್ಟು ವಿಶ್ಲೇಷಿಸಬೇಕು. ಈ ಕರೆ ವಿಫಲವಾದರೆ, ಟೋಕನ್‌ನ ರಚನೆ ತಪ್ಪಾಗಿದೆ ಅಥವಾ ಅದು ಇನ್ನು ಮಾನ್ಯವಾಗಿಲ್ಲ ಎಂದರ್ಥ. 

```typescript
const claims = verifyToken(token);
if (!claims) throw new Error("Invalid or expired token");
```

ಗಮನಿಸಿ: ಹಿಂದೆ ಹೇಳಿದಂತೆ, ಈ ಟೋಕನ್ ನಮ್ಮ ಸಿಸ್ಟಮ್‌ನಲ್ಲಿನ ಬಳಕೆದಾರರನ್ನು ಸೂಚಿಸುತ್ತಿದೆಯೇ ಮತ್ತು ಬಳಕೆದಾರರಿಗೆ ತಾವು ಹೊಂದಿರುವುದಾಗಿ ಹೇಳುವ ಹಕ್ಕುಗಳಿವೆಯೇ ಎಂಬುದನ್ನು ಖಚಿತಪಡಿಸಲು ಹೆಚ್ಚುವರಿ ಪರಿಶೀಲನೆಗಳನ್ನು ಮಾಡಬೇಕು.

ಮುಂದೆ, RBAC ಎಂದೂ ಕರೆಯಲಾಗುವ ಪಾತ್ರ ಆಧಾರಿತ ಪ್ರವೇಶ ನಿಯಂತ್ರಣವನ್ನು ನೋಡೋಣ.

## ಪಾತ್ರ ಆಧಾರಿತ ಪ್ರವೇಶ ನಿಯಂತ್ರಣ ಸೇರಿಸುವುದು

ವಿಭಿನ್ನ ಪಾತ್ರಗಳಿಗೆ ವಿಭಿನ್ನ ಅನುಮತಿಗಳಿವೆ ಎಂಬುದನ್ನು ಸೂಚಿಸುವುದೇ ಇದರ ಉದ್ದೇಶ. ಉದಾಹರಣೆಗೆ, ನಿರ್ವಾಹಕರು ಎಲ್ಲವನ್ನೂ ಮಾಡಬಹುದು ಮತ್ತು ಸಾಮಾನ್ಯ ಬಳಕೆದಾರರು ಓದಬಹುದು/ಮತ್ತು ಬರೆಯಬಹುದು, ಅತಿಥಿಗಳು ಓದಲು ಮಾತ್ರ ಸಾಧ್ಯ ಎಂದು ಊಹಿಸೋಣ. ಆದ್ದರಿಂದ, ಕೆಲವು ಸಂಭವನೀಯ ಅನುಮತಿ ಹಂತಗಳು ಇಲ್ಲಿವೆ:

- Admin.Write 
- User.Read
- Guest.Read

Roles ಮತ್ತು OAuth scopes ಒಂದೇ ಅಲ್ಲ: ಗುರುತು ವ್ಯವಸ್ಥೆಯು roles ಅನ್ನು
scopes ಗೆ ಹೊಂದಿಸಬಹುದು; ಆದರೆ ಮುಂದಿನ ಉದಾಹರಣೆಗಳು ಆ ಹೊಂದಾಣಿಕೆಯನ್ನು ಅಳವಡಿಸುವ ಬದಲು scopes ಅನ್ನು ಪರಿಶೀಲಿಸುತ್ತವೆ.
ಒಂದು endpoint ನ ಎಲ್ಲ ವಿನಂತಿಗಳಿಗೆ endpoint-ಮಟ್ಟದ ಪರಿಶೀಲನೆ ಅನ್ವಯಿಸುತ್ತದೆ; ಹೆಚ್ಚು ಸೂಕ್ಷ್ಮವಾದ
ಅನುಮತಿಯನ್ನು ಪ್ರತ್ಯೇಕ ಕಾರ್ಯಾಚರಣೆಗಳಿಗೂ ಜಾರಿಗೆ ತರಬೇಕು.

**Python**

ಈ [ಹಿಂದಿನ ವೆರಿಫೈಯರ್ ಕಾನ್ಫಿಗರೇಶನ್](#-2--implement-a-middleware-for-the-server)
ಇಡೀ endpoint ಗಾಗಿ `required_scopes=["Admin.Write"]` ಅನ್ನು ಬಳಸುತ್ತದೆ. ಇದನ್ನು ಬದಲಿಸಿ
ಬೇರೆ scope ಅಗತ್ಯವಾಗುವಂತೆ ಹೊಂದಿಸಿ. ಇದು ಪ್ರತಿ-tool ಅನುಮತಿ ಪರಿಶೀಲನೆಯಲ್ಲ.

Host ಮತ್ತು Origin ಪರಿಶೀಲನೆಯೊಂದಿಗೆ ಸರ್ವರ್ ಅನ್ನು ಸ್ಥಳೀಯವಾಗಿ ಚಲಾಯಿಸಿ:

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

ಈ Node HTTP ಹ್ಯಾಂಡ್ಲರ್ ಪ್ರತಿ ವಿನಂತಿಯನ್ನು ಫಾರ್ವರ್ಡ್ ಮಾಡುವ ಮೊದಲು ಟೋಕನ್ ಪರಿಶೀಲಿಸುತ್ತದೆ.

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

ಹ್ಯಾಂಡ್ಲರ್ `verifyToken`ಅನ್ನು ಬಳಸುತ್ತದೆ, ನಂತರ ಹಾರ್ಡ್‌ಕೋಡ್ ಮಾಡಿದ ಕಲಿಕಾ-ಬಳಕೆದಾರರ ಚಿಕ್ಕ ಪಟ್ಟಿಯನ್ನು ಪರಿಶೀಲಿಸುತ್ತದೆ ಮತ್ತು
ಪಟ್ಟಿ ಹಾಗೂ `User.Read` ವ್ಯಾಪ್ತಿಯನ್ನು. ನೈಜ ಅಪ್ಲಿಕೇಶನ್‌ಗೆ ಪ್ರತಿ ಕಾರ್ಯಾಚರಣೆಗೆ ಸೂಕ್ತವಾದ ವಿಶ್ವಾಸಾರ್ಹ ಗುರುತು ಡೇಟಾ ಮತ್ತು ಅಧಿಕಾರ ನಿಯಮಗಳು ಅಗತ್ಯವಿವೆ.
ಡೇಟಾ ಮತ್ತು ಪ್ರತಿ ಕಾರ್ಯಾಚರಣೆಗೆ ಸೂಕ್ತವಾದ ಅಧಿಕಾರ ನಿಯಮಗಳು ಅಗತ್ಯವಿವೆ.

ಕ್ಲೈಂಟ್ ತನ್ನ ರಚಿಸಿದ JWT ಅನ್ನು ಸ್ಥಳೀಯ ಹ್ಯಾಂಡ್ಲರ್‌ಗೆ ಕಳುಹಿಸುತ್ತದೆ:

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

ಮುಂದೆ, ನಿರ್ದಿಷ್ಟ MCP ಟೂಲ್‌ಗೆ ಅಧಿಕಾರವನ್ನು ಪರಿಶೀಲಿಸಿ.

### -3- MCPಗೆ RBAC ಸೇರಿಸಿ

ಅಧಿಕಾರವು ಟೂಲ್, ಸಂಪನ್ಮೂಲ ಅಥವಾ ಪ್ರಾಂಪ್ಟ್‌ಗನುಗುಣವಾಗಿಯೂ ಬದಲಾಗಬೇಕಾಗಬಹುದು. ಈ
ಉದಾಹರಣೆಯು ನೇರವಾಗಿ ಪಾತ್ರವನ್ನು ಪರಿಶೀಲಿಸುವುದಿಲ್ಲ; ಬದಲಿಗೆ ಟೋಕನ್ ವ್ಯಾಪ್ತಿಯನ್ನು ಪರಿಶೀಲಿಸುತ್ತದೆ. ಪಾತ್ರ-ಆಧಾರಿತ ವ್ಯವಸ್ಥೆಗೆ
ಪಾತ್ರಗಳಿಂದ ಅನುಮತಿಗಳಿಗೆ ವಿಶ್ವಾಸಾರ್ಹ ಮ್ಯಾಪಿಂಗ್ ಕೂಡ ಅಗತ್ಯ. Python SDK ಪರಿಶೀಲಿಸಿದ ಪ್ರವೇಶ ಟೋಕನ್ ಅನ್ನು
ಟೂಲ್ ಹ್ಯಾಂಡ್ಲರ್‌ನಲ್ಲಿ ಲಭ್ಯವಾಗುವಂತೆ ಮಾಡುತ್ತದೆ:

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

ಮೇಲಿನ TypeScript ಹ್ಯಾಂಡ್ಲರ್ `User.Read` ಸಂಪೂರ್ಣ ಎಂಡ್‌ಪಾಯಿಂಟ್‌ಗಾಗಿ ಪರಿಶೀಲಿಸುತ್ತದೆ; ಅದು
ಪ್ರತಿ ಟೂಲ್‌ಗೆ ಪ್ರತ್ಯೇಕ ಅಧಿಕಾರ ಪರಿಶೀಲನೆಯನ್ನು ಜಾರಿಗೆ ತರುವುದಿಲ್ಲ. ಯಾವುದೇ ವಿಶೇಷಾಧಿಕಾರ ಹೊಂದಿರುವ ಕಾರ್ಯಾಚರಣೆಯನ್ನು ಮಾಡುವ ಮೊದಲು, ಆ ಎಂಡ್‌ಪಾಯಿಂಟ್
ಪರಿಶೀಲನೆಯನ್ನೇ ಅವಲಂಬಿಸುವ ಬದಲು, ವಿನಂತಿಗೆ ನಿರ್ದಿಷ್ಟವಾದ ಪರಿಶೀಲನೆಯನ್ನು ಸೇರಿಸಿ
ಒಂದೇ ಪರಿಶೀಲನೆಯ ಮೇಲೆ ಅವಲಂಬಿಸಬೇಡಿ.

### ಸಾರಾಂಶ

ಕೆಳಗಿನ ಅಭ್ಯಾಸಗಳಲ್ಲಿ ದೃಢೀಕರಣ ಮತ್ತು ವ್ಯಾಪ್ತಿ ಪರಿಶೀಲನೆಗಳನ್ನು ಪ್ರಯತ್ನಿಸಿ.

## ಅಭ್ಯಾಸ 1: ಬೇಯರ್ ರುಜುವಾತು ಬಳಸಿ MCP ಸರ್ವರ್ ಮತ್ತು ಕ್ಲೈಂಟ್ ನಿರ್ಮಿಸಿ

ಹೆಡರ್‌ಗಳ ಮೂಲಕ ರುಜುವಾತುಗಳನ್ನು ಕಳುಹಿಸುವುದರ ಬಗ್ಗೆ ನೀವು ಕಲಿತದ್ದನ್ನು ಇಲ್ಲಿ ಅನ್ವಯಿಸುತ್ತೀರಿ.

## ಪರಿಹಾರ 1

[ಪರಿಹಾರ 1](./code/README.md)

## ಅಭ್ಯಾಸ 2: JWT ಬಳಸುವಂತೆ ಅಭ್ಯಾಸ 1ರ ಪರಿಹಾರವನ್ನು ನವೀಕರಿಸಿ

ಮೊದಲ ಪರಿಹಾರವನ್ನು ತೆಗೆದುಕೊಳ್ಳಿ; ಆದರೆ ಈ ಬಾರಿ ಅದನ್ನು ಸುಧಾರಿಸೋಣ. 

ಸ್ಥಳೀಯ ಸ್ಥಿರ ಬೇಯರ್ ರುಜುವಾತಿನ ಬದಲಿಗೆ JWT ಅಭ್ಯಾಸವನ್ನು ಬಳಸಿ.

## ಪರಿಹಾರ 2

[ಪರಿಹಾರ 2](./solution/README.md)

## ಸವಾಲು

“MCPಗೆ RBAC ಸೇರಿಸಿ” ವಿಭಾಗದಲ್ಲಿರುವಂತೆ ಪ್ರತಿ ಟೂಲ್‌ಗೆ ವ್ಯಾಪ್ತಿ ಪರಿಶೀಲನೆಗಳನ್ನು ಸೇರಿಸಿ. ಪಾತ್ರ-ಆಧಾರಿತ
ಪ್ರವೇಶ ನಿಯಂತ್ರಣಕ್ಕಾಗಿ, ಪಾತ್ರದಿಂದ ಅನುಮತಿಗೆ ವಿಶ್ವಾಸಾರ್ಹ ಮ್ಯಾಪಿಂಗ್ ಅನ್ನು ಸಹ ವ್ಯಾಖ್ಯಾನಿಸಿ ಮತ್ತು ಜಾರಿಗೊಳಿಸಿ.

## ಸಾರಾಂಶ

ಈ ಪಾಠವು ದೃಢೀಕರಣ, ಅಧಿಕಾರ ನಿರ್ಧಾರ, JSON Web Token‌ಗಳು (JWTಗಳು),
ಮತ್ತು ಪಾತ್ರ-ಆಧಾರಿತ ಪ್ರವೇಶ ನಿಯಂತ್ರಣ (RBAC)ವನ್ನು ಪರಿಚಯಿಸುತ್ತದೆ. ಸ್ಥಳೀಯ ಉದಾಹರಣೆಗಳು ಕಲಿಕೆಯ ಸಾಧನಗಳಾಗಿವೆ,
ಉತ್ಪಾದನಾ ಪರಿಸರದ ಗುರುತು ಮತ್ತು ಅಧಿಕಾರ ನಿಯಂತ್ರಣಗಳಿಗೆ ಪರ್ಯಾಯವಲ್ಲ.

ನಾವು ಕಸ್ಟಮ್ JWTಗಳೊಂದಿಗೆ ದೃಢವಾದ ಅಡಿಪಾಯವನ್ನು ನಿರ್ಮಿಸಿದ್ದೇವೆ; ಆದರೆ ಪ್ರಮಾಣವನ್ನು ಹೆಚ್ಚಿಸಿದಂತೆ, ಮಾನದಂಡ-ಆಧಾರಿತ ಗುರುತು ಮಾದರಿಯತ್ತ ಸಾಗುತ್ತಿದ್ದೇವೆ. Entra ಅಥವಾ Keycloakನಂತಹ IdP ಅಳವಡಿಸಿಕೊಳ್ಳುವುದರಿಂದ, ಟೋಕನ್ ವಿತರಣೆ, ಪರಿಶೀಲನೆ ಮತ್ತು ಜೀವನಚಕ್ರ ನಿರ್ವಹಣೆಯನ್ನು ವಿಶ್ವಾಸಾರ್ಹ ವೇದಿಕೆಗೆ ವಹಿಸಬಹುದು — ಇದರಿಂದ ಅಪ್ಲಿಕೇಶನ್ ತರ್ಕ ಮತ್ತು ಬಳಕೆದಾರ ಅನುಭವದ ಮೇಲೆ ಗಮನ ಹರಿಸಲು ನಮಗೆ ಅವಕಾಶ ಸಿಗುತ್ತದೆ.

ಅದಕ್ಕಾಗಿ, ನಮ್ಮಲ್ಲಿ ಇನ್ನಷ್ಟು [Entra ಕುರಿತ ಮುಂದುವರಿದ ಅಧ್ಯಾಯವಿದೆ](../../05-AdvancedTopics/mcp-security-entra/README.md)

## ನಿಮ್ಮ ತಿಳುವಳಿಕೆಯನ್ನು ಪರೀಕ್ಷಿಸಿ

1. ದೃಢೀಕರಣ ಮತ್ತು ಅಧಿಕಾರ ನಿರ್ಧಾರದ ನಡುವಿನ ವ್ಯತ್ಯಾಸವೇನು?
2. ಟೋಕನ್ ಹೊಂದಿರುವುದರಿಂದ ಕರೆ ಮಾಡುವವರು ಪ್ರತಿಯೊಂದು ಟೂಲ್‌ನ್ನೂ ಬಳಸಬಹುದು ಎಂದರ್ಥವೇ?

ದೃಢೀಕರಣವು ಕರೆ ಮಾಡುವವರು ಯಾರು ಎಂಬುದನ್ನು ಸ್ಥಾಪಿಸುತ್ತದೆ. ಅಧಿಕಾರ ನಿರ್ಧಾರವು
ಆ ಕರೆ ಮಾಡುವವರು ಏನು ಮಾಡಬಹುದು ಎಂಬುದನ್ನು ನಿರ್ಧರಿಸುತ್ತದೆ. ಪ್ರತಿ ಟೂಲ್‌ಗೆ ಅಧಿಕಾರವನ್ನು ಪರಿಶೀಲಿಸಿ; ಟೋಕನ್ ಮಾತ್ರದಿಂದ
ಪ್ರತಿಯೊಂದು ಕಾರ್ಯಾಚರಣೆಯಿಗೂ ಪ್ರವೇಶ ಸಿಗುವುದಿಲ್ಲ.

## ಮುಂದೇನು

- ಮುಂದೆ: [MCPಗಾಗಿ OAuth](../../05-AdvancedTopics/mcp-oauth2-demo/README.md),
  ಇದರ ನಂತರ [Microsoft Entra ಭದ್ರತೆ](../../05-AdvancedTopics/mcp-security-entra/README.md).
- ಐಚ್ಛಿಕ: [ಇತರ MCP ಹೋಸ್ಟ್‌ಗಳನ್ನು ಹೊಂದಿಸಿ](../12-mcp-hosts/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ಅಸ್ವೀಕಾರ**:
ಈ ದಸ್ತಾವೇಜು AI ಅನುವಾದ ಸೇವೆ [Co-op Translator](https://github.com/Azure/co-op-translator) ಬಳಸಿ ಅನುವಾದಿಸಲಾಗಿದೆ. ನಾವು ನಿಖರತೆಯನ್ನು ಸಾಧಿಸಲು ಪ್ರಯತ್ನಿಸುತ್ತಿದ್ದರೂ, ದಯವಿಟ್ಟು ಗಮನಿಸಿ, ಸ್ವಯಂಚಾಲಿತ ಅನುವಾದಗಳಲ್ಲಿ ದೋಷಗಳು ಅಥವಾ ಅಸಡ್ಡೆಗಳು ಇರಬಹುದು. ಮೂಲ ಭಾಷೆಯಲ್ಲಿರುವ ಮೂಲ ದಸ್ತಾವೇಜು ಪ್ರಾಮಾಣಿಕ ಮೂಲವೆಂದು ಪರಿಗಣಿಸಬೇಕು. ಪ್ರಮುಖ ಮಾಹಿತಿಗಾಗಿ, ವೃತ್ತಿಪರ ಮಾನವ ಅನುವಾದವನ್ನು ಶಿಫಾರಸು ಮಾಡಲಾಗುತ್ತದೆ. ಈ ಅನುವಾದವನ್ನು ಬಳಸುವ ಮೂಲಕ ಉಂಟಾಗುವ ಯಾವುದೇ ತಪ್ಪು ಅರ್ಥಗಳ ಅಥವಾ ತಪ್ಪು ವ್ಯಾಖ್ಯಾನಗಳ ಬಗ್ಗೆ ನಾವು ಹೊಣೆಗಾರರಲ್ಲ.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->