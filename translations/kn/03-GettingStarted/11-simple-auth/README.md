# ಸರಳ ದೃಢೀಕರಣ

ಈ ಪಾಠವು [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**ಮಟ್ಟ:** ಮಧ್ಯಂತರ. **ಯೋಜಿತ ಸಮಯ:** ಸೆಟಪ್ ಹೊರತುಪಡಿಸಿ 60–120 ನಿಮಿಷಗಳು.
**ಪೂರ್ವಾಪೇಕ್ಷೆ:** [MCP security](../../02-Security/README.md) ಮತ್ತು ಕಾರ್ಯನಿರ್ವಹಿಸುತ್ತಿರುವ
ಸ್ಥಳೀಯ MCP ಸರ್ವರ್.

**ಕಲಿಕೆಯ ಕ್ರಮ:** [ಹಿಂದಿನದು: MCP security](../../02-Security/README.md) |
[ಮುಂದಿನದು: MCP ಗಾಗಿ OAuth](../../05-AdvancedTopics/mcp-oauth2-demo/README.md).

ಈ ಪಾಠವು OAuth ಪಾಠಕ್ಕೂ ಮೊದಲು ರುಜುವಾತುಗಳು ಮತ್ತು ಟೋಕನ್ ಪರಿಶೀಲನೆಯನ್ನು ಪರಿಚಯಿಸುತ್ತದೆ.
ಅಧಿಕಾರೀಕರಣ ಸರ್ವರ್ ಪ್ರವೇಶ ಟೋಕನ್‌ಗಳನ್ನು ನೀಡುತ್ತದೆ; MCP ಸರ್ವರ್ ಒಂದು
ಸಂಪನ್ಮೂಲ ಸರ್ವರ್ ಆಗಿದ್ದು, ಪ್ರವೇಶ ನೀಡುವ ಮೊದಲು ಅವುಗಳನ್ನು ಪರಿಶೀಲಿಸುತ್ತದೆ. Python ಉದಾಹರಣೆಗೆ
ಬಾಹ್ಯ ಇಶ್ಯೂಯರ್ ಅಗತ್ಯ. TypeScript ಉದಾಹರಣೆಗಳು ಸ್ಥಳೀಯ ಬೋಧನಾ
ರುಜುವಾತುಗಳನ್ನು ಬಳಸುತ್ತವೆ; ಅವು ಸಂಪೂರ್ಣ OAuth ಅನುಷ್ಠಾನವಲ್ಲ.

## ದೃಢೀಕರಣ ಎಂದರೆ ಏನು?

Auth ಎಂಬುದು authentication ಮತ್ತು authorization ಗಳ ಸಂಕ್ಷಿಪ್ತ ರೂಪ. ನಾವು ಎರಡು ಕೆಲಸಗಳನ್ನು ಮಾಡಬೇಕು ಎಂಬುದೇ ಇದರ ಉದ್ದೇಶ:

- **ಗುರುತಿನ ದೃಢೀಕರಣ** ಕರೆಮಾಡುವವರ ಗುರುತನ್ನು ಸ್ಥಾಪಿಸುತ್ತದೆ.
- **ಅನುಮತಿ ನಿರ್ಧಾರ**, ಬಳಕೆದಾರರು ಕೇಳುತ್ತಿರುವ ಈ ನಿರ್ದಿಷ್ಟ ಸಂಪನ್ಮೂಲಗಳನ್ನು ಪ್ರವೇಶಿಸಬಹುದೇ ಎಂಬುದನ್ನು ತಿಳಿಯುವ ಪ್ರಕ್ರಿಯೆ. ಉದಾಹರಣೆಗೆ, ಈ ಆರ್ಡರ್‌ಗಳು ಅಥವಾ ಉತ್ಪನ್ನಗಳು; ಅಥವಾ ವಿಷಯವನ್ನು ಓದಲು ಅನುಮತಿ ಇದ್ದರೂ ಅಳಿಸಲು ಇಲ್ಲವೇ ಎಂಬುದು.

## ರುಜುವಾತುಗಳು: ನಾವು ಯಾರೆಂದು ಸಿಸ್ಟಮ್‌ಗೆ ತಿಳಿಸುವ ವಿಧಾನ

ಕ್ಲೈಂಟ್ ಸರ್ವರ್‌ಗೆ ರುಜುವಾತನ್ನು ಒದಗಿಸುತ್ತದೆ. ಉದಾಹರಣೆಗಳಲ್ಲಿ ಪಾಸ್‌ವರ್ಡ್, API
ಕೀ ಅಥವಾ ಪ್ರವೇಶ ಟೋಕನ್ ಸೇರಿವೆ. API ಕೀ ಅಥವಾ ಬೇಯರರ್ ಟೋಕನ್ ಅಗತ್ಯವಾಗಿ
ನಿರ್ದಿಷ್ಟ ವ್ಯಕ್ತಿಯನ್ನು ಗುರುತಿಸುವುದಿಲ್ಲ.

ಇದನ್ನು "Authorization" ಎಂಬ ಹೆಡರ್ ಮೂಲಕ ಹೀಗೆ ಕಳುಹಿಸಲಾಗುತ್ತದೆ:

```http
Authorization: Bearer secret123
```

ಇದು ಮಾದರಿ ಉದಾಹರಣೆಯಲ್ಲಿನ ಬೇಯರರ್ ರುಜುವಾತನ್ನು ತೋರಿಸುತ್ತದೆ; HTTP Basic ದೃಢೀಕರಣವಲ್ಲ. Basic ಬೇರೆ ಹೆಡರ್ ರೂಪವನ್ನು ಬಳಸುತ್ತದೆ, `Authorization: Basic <base64(username:password)>`. ನೈಜ ಅಪ್ಲಿಕೇಶನ್‌ನಲ್ಲಿ ಯಾವುದೇ ರೀತಿಯ ರಹಸ್ಯವನ್ನು ಕೋಡ್‌ನಲ್ಲಿ ಎಂದಿಗೂ ನೇರವಾಗಿ ಬರೆಯಬೇಡಿ. ಒಟ್ಟಾರೆ ಪ್ರಕ್ರಿಯೆ ಹೀಗಿದೆ:

ಬಳಕೆದಾರರು ಕ್ಲೈಂಟ್‌ನಿಂದ ಡೇಟಾವನ್ನು ಕೇಳುತ್ತಾರೆ. ಕ್ಲೈಂಟ್ ವಿನಂತಿ ಮತ್ತು ಅದರ
ರುಜುವಾತನ್ನು ಸರ್ವರ್‌ಗೆ ಕಳುಹಿಸುತ್ತದೆ. ಸರ್ವರ್ ಡೇಟಾವನ್ನು ಹಿಂತಿರುಗಿಸುತ್ತದೆ ಅಥವಾ
ರುಜುವಾತು ಮಾನ್ಯವಾಗಿಲ್ಲದಿದ್ದರೆ 401 ಪ್ರತಿಕ್ರಿಯಿಸುತ್ತದೆ.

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

MCP ಹ್ಯಾಂಡ್ಲರ್ ಕಾರ್ಯನಿರ್ವಹಿಸುವ ಮೊದಲು ದೃಢೀಕರಣ ಪದರವು ರುಜುವಾತುಗಳನ್ನು ಪರಿಶೀಲಿಸುತ್ತದೆ.
ಈ [Python ಅಭ್ಯಾಸವು](#-2--implement-a-middleware-for-the-server) SDK ಅನ್ನು
ಇಶ್ಯೂಯರ್ ಒದಗಿಸಿದ ಟೋಕನ್‌ಗಳನ್ನು ಪರಿಶೀಲಿಸುವಂತೆ ಮತ್ತು `Admin.Write` ಸ್ಕೋಪ್ ಅಗತ್ಯವಿರುವಂತೆ ಕಾನ್ಫಿಗರ್ ಮಾಡುತ್ತದೆ.
ರುಜುವಾತುಗಳಿಲ್ಲದ ವಿನಂತಿಗೆ 401 ಚಾಲೆಂಜ್ ಸಿಗುವುದನ್ನೂ ಇದು ಪರಿಶೀಲಿಸುತ್ತದೆ.
ಈ [TypeScript ಕ್ಲೈಂಟ್ ಅಭ್ಯಾಸವು](#-3--send-web-request-with-credential-via-header)
ಸ್ಥಳೀಯ ಬೋಧನಾ ಸರ್ವರ್‌ಗೆ ಬೇಯರರ್ ಟೋಕನ್ ಕಳುಹಿಸುತ್ತದೆ.

Python ಮೂಲ ಉದಾಹರಣೆಗೆ `mcp:read` ಬದಲಾಗಿ ಇದು ಅಗತ್ಯ; ನೀವು ಚಾಲನೆ ಮಾಡುತ್ತಿರುವ ಸರ್ವರ್‌ಗೆ ಬೇಕಾದ
ಸ್ಕೋಪ್ ಹೊಂದಿರುವ ಟೋಕನ್ ಅನ್ನು ಕೇಳಿ.

ರುಜುವಾತುಗಳು ಇಲ್ಲದಿದ್ದರೆ ಅಥವಾ ಅಮಾನ್ಯವಾಗಿದ್ದರೆ ಸರ್ವರ್ 401 ಮೂಲಕ ತಿರಸ್ಕರಿಸುತ್ತದೆ. ಅನುಮತಿಯಿಲ್ಲದ ಮಾನ್ಯ ರುಜುವಾತಿಗೆ
403 ಸಿಗಬಹುದು.

## ಅಭ್ಯಾಸ: ದೃಢೀಕರಣವನ್ನು ಅಳವಡಿಸಿ

ನಮ್ಮ ತಿಳುವಳಿಕೆಯನ್ನು ಬಳಸಿ ಅದನ್ನು ಅಳವಡಿಸಲು ಪ್ರಯತ್ನಿಸೋಣ. ಯೋಜನೆ ಇಲ್ಲಿದೆ:

ಸರ್ವರ್

- ವೆಬ್ ಸರ್ವರ್ ಮತ್ತು MCP ಇನ್‌ಸ್ಟನ್ಸ್ ರಚಿಸಿ.
- ಸರ್ವರ್‌ಗಾಗಿ ಮಿಡಲ್‌ವೇರ್ ಅಳವಡಿಸಿ.

ಕ್ಲೈಂಟ್ 

- ಹೆಡರ್ ಮೂಲಕ ರುಜುವಾತು ಹೊಂದಿದ ವೆಬ್ ವಿನಂತಿ ಕಳುಹಿಸಿ.

### -1- ವೆಬ್ ಸರ್ವರ್ ಮತ್ತು MCP ಇನ್‌ಸ್ಟನ್ಸ್ ರಚಿಸಿ

> [!NOTE]
> TypeScript ಉದಾಹರಣೆಗಳು ದೃಢೀಕರಣವಿರುವ,
> ಸ್ವಯಂಪೂರ್ಣ `2026-07-28` ವಿನಂತಿಗಳೊಂದಿಗೆ modular SDK 2.4.0 ಬಳಸುತ್ತವೆ. ಪ್ರಾರಂಭಿಕ ಹ್ಯಾಂಡ್‌ಶೇಕ್
> ಅಥವಾ ಪ್ರೋಟೋಕಾಲ್ ಸೆಷನ್ ID ಇಲ್ಲ. ನೋಡಿ
> [MCP ನಲ್ಲಿ ಏನು ಬದಲಾಗಿದೆ: 2026-07-28ರ ಸ್ಪೆಸಿಫಿಕೇಶನ್](../../01-CoreConcepts/mcp-2026-07-28.md).

ಮೊದಲ ಹಂತದಲ್ಲಿ, ವೆಬ್ ಸರ್ವರ್ ಇನ್‌ಸ್ಟನ್ಸ್ ಮತ್ತು MCP ಸರ್ವರ್ ರಚಿಸಬೇಕು.

**Python**

Python SDK 2.3.0 ದೃಢೀಕರಣ ಇಂಟರ್‌ಫೇಸ್‌ಗಳನ್ನು ಬಳಸಿ MCP ಸರ್ವರ್ ರಚಿಸಿ
ಮತ್ತು ಅದರ stateless HTTP ಅಪ್ಲಿಕೇಶನ್ ಚಾಲನೆ ಮಾಡಿ. ಪ್ರತ್ಯೇಕ ಪರಿಸರದಲ್ಲಿ
[ಮೂಲ ಮಾದರಿ ಸೆಟಪ್](./code/basic/python/README.md) ಅಥವಾ
[ಪರಿಹಾರ ಸೆಟಪ್](./solution/python/README.md) ಅನುಸರಿಸಿ.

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

- ವೆರಿಫೈಯರ್, ಅಗತ್ಯ ಸ್ಕೋಪ್ ಮತ್ತು ಸಂರಕ್ಷಿತ ಸಂಪನ್ಮೂಲದ ಮೆಟಾಡೇಟಾವನ್ನು ಕಾನ್ಫಿಗರ್ ಮಾಡುತ್ತೇವೆ.
- ಗಡಿಯಾರ ಟೂಲ್ ನೋಂದಾಯಿಸಿ, Host ಮತ್ತು Origin ಪರಿಶೀಲನೆಗಳೊಂದಿಗೆ loopback ನಲ್ಲಿ ಸರ್ವರ್ ಚಾಲನೆ ಮಾಡುತ್ತೇವೆ.

**TypeScript**

ಇಲ್ಲಿ ನಾವು MCP ಸರ್ವರ್ ಇನ್‌ಸ್ಟನ್ಸ್ ರಚಿಸುತ್ತೇವೆ.

```typescript
import { createMcpHandler, McpServer } from "@modelcontextprotocol/server";
import { toNodeHandler } from "@modelcontextprotocol/node";
```

ಬಳಸಿ `createMcpHandler` ಪ್ರತಿ ವಿನಂತಿಗೂ ಹೊಸ ಸರ್ವರ್ ರಚಿಸಲು. ಫಾರ್ವರ್ಡ್ ಮಾಡುವ ಮೊದಲು ದೃಢೀಕರಿಸಿ `toNodeHandler`ಗೆ; ಸೆಷನ್ ಟ್ರಾನ್ಸ್‌ಪೋರ್ಟ್‌ಗಳನ್ನು ಸಂಗ್ರಹಿಸಬೇಡಿ:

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

ಹ್ಯಾಂಡ್ಲರ್ ಆಧುನಿಕ ಪ್ರತಿ-ವಿನಂತಿ HTTP ಅನ್ನು ಒದಗಿಸುತ್ತದೆ. ಇದು ಸೆಷನ್‌ಗಳನ್ನು ಆರಂಭಿಸುವುದಿಲ್ಲ ಅಥವಾ ಸ್ವತಂತ್ರ GET ಸ್ಟ್ರೀಮ್‌ಗಳನ್ನು ತೆರೆಯುವುದಿಲ್ಲ.

ಮುಂದೆ, MCP ವಿನಂತಿಗಳನ್ನು ನಿರ್ವಹಿಸುವ ಮೊದಲು ಒಳಬರುವ ರುಜುವಾತನ್ನು ಪರಿಶೀಲಿಸಿ.

### -2- ಸರ್ವರ್‌ಗಾಗಿ ಮಿಡಲ್‌ವೇರ್ ಅಳವಡಿಸಿ

ದೃಢೀಕರಣ ಪದರವು ವಿನಂತಿಯ `Authorization` ಹೆಡರ್ ಅನ್ನು ಪರಿಶೀಲಿಸುತ್ತದೆ; ಆಗ ಮಾತ್ರ ವಿನಂತಿಯು
ಟೂಲ್‌ಗಳನ್ನು ಪಟ್ಟಿ ಮಾಡಬಹುದು, ಸಂಪನ್ಮೂಲ ಓದಬಹುದು ಅಥವಾ ಇತರ MCP ವೈಶಿಷ್ಟ್ಯವನ್ನು ಬಳಸಬಹುದು. Python SDK
ಈ ಪದರವನ್ನು ಒದಗಿಸುತ್ತದೆ; TypeScript ಉದಾಹರಣೆಯು ತನ್ನದೇ ಆದ ಸ್ಥಳೀಯ ಟೋಕನ್ ಪರಿಶೀಲನೆ ಮಾಡುತ್ತದೆ.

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

ಕ್ಲೈಂಟ್ ದೃಢೀಕರಣದಲ್ಲಿ ವಿಫಲವಾಗಿರುವುದರಿಂದ ಇಲ್ಲಿ 401 unauthorized ಸಂದೇಶ ಕಳುಹಿಸುತ್ತೇವೆ.

ಅಮಾನ್ಯ ರುಜುವಾತಿಗೂ 401 Unauthorized ಹಿಂತಿರುಗಬೇಕು. ಅನುಮತಿಯಿಲ್ಲದ ಮಾನ್ಯ ರುಜುವಾತಿಗೆ
403 Forbidden ಸಿಗಬಹುದು. SDK ವೆರಿಫೈಯರ್ ಅನ್ನು ಕಾನ್ಫಿಗರ್ ಮಾಡಿ:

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

ಪರಿಹಾರದಲ್ಲಿನ `JWTVerifier` ಅನುಷ್ಠಾನವು ಇಶ್ಯೂಯರ್,
ಆಡಿಯನ್ಸ್, ಸಹಿ, ಅವಧಿ ಮುಗಿಯುವ ಸಮಯ ಮತ್ತು ಅಗತ್ಯ ಕ್ಲೇಮ್‌ಗಳನ್ನು ಇಶ್ಯೂಯರ್‌ನ JWKS ಬಳಸಿ ಪರಿಶೀಲಿಸುತ್ತದೆ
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

ಮೂಲ ಕೋಡ್‌ನಲ್ಲಿ ರುಜುವಾತುಗಳನ್ನು ಇರಿಸಬೇಡಿ; ವಿಶ್ವಾಸಾರ್ಹ ನಿಯೋಜನಾ ಕಾನ್ಫಿಗರೇಶನ್ ಮೂಲಕ ವಿಶ್ವಾಸಾರ್ಹ ಇಶ್ಯೂಯರ್ ಮತ್ತು
ಅದರ ಕೀಗಳನ್ನು ಕಾನ್ಫಿಗರ್ ಮಾಡಿ.

**TypeScript**

ಮೇಲಿನ Node HTTP ಸರ್ವರ್ ವಿನಂತಿಗಳನ್ನು ಫಾರ್ವರ್ಡ್ ಮಾಡುವ ಮೊದಲು ರುಜುವಾತುಗಳನ್ನು ಪರಿಶೀಲಿಸುತ್ತದೆ.

ನಾವು ಮಾಡಬೇಕಾದದ್ದು:

- ಒದಗಿಸಿದ ರುಜುವಾತನ್ನು ಪರಿಶೀಲಿಸಲು request ವೇರಿಯಬಲ್‌ನ `Authorization` ಪ್ರಾಪರ್ಟಿಯೊಂದಿಗೆ ಸಂವಹನ ನಡೆಸಿ.
- ರುಜುವಾತನ್ನು ಪರಿಶೀಲಿಸಿ; ಅದು ಮಾನ್ಯವಾಗಿದ್ದರೆ ವಿನಂತಿ ಮುಂದುವರಿಯಲು ಬಿಡಿ ಮತ್ತು ಕ್ಲೈಂಟ್‌ನ MCP ವಿನಂತಿಯನ್ನು ಅದರ ಕೆಲಸ ಮಾಡಲು ಬಿಡಿ (ಉದಾ. ಟೂಲ್‌ಗಳನ್ನು ಪಟ್ಟಿ ಮಾಡುವುದು, ಸಂಪನ್ಮೂಲ ಓದುವುದು ಅಥವಾ ಇತರ MCP ಸಂಬಂಧಿತ ಕಾರ್ಯಗಳು).

ಮೊದಲು, ಆರಂಭದಲ್ಲಿ ಸರ್ವರ್-ಬದಿಯ ಬೋಧನಾ ಟೋಕನ್ ಅಗತ್ಯವಿರಲಿ:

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

ಅಮಾನ್ಯ ರುಜುವಾತಿಗೆ 401 ಬರುತ್ತದೆ. ಕಾರ್ಯಾಚರಣೆಗೆ ಬೇಕಾದಷ್ಟು ಅನುಮತಿಯಿಲ್ಲದ ಮಾನ್ಯ ರುಜುವಾತಿಗೆ 403 ಬರುತ್ತದೆ.

ಸ್ವೀಕರಿಸಿದ ವಿನಂತಿ MCP ಹ್ಯಾಂಡ್ಲರ್‌ಗೆ ಮುಂದುವರಿಯುತ್ತದೆ:

```typescript
// Only authenticated requests reach this adapter.
await handler(req, res);
```

ಕ್ಲೈಂಟ್ ಕಳುಹಿಸುತ್ತಿದೆ ಎಂದು ನಾವು ಭಾವಿಸುವ ರುಜುವಾತನ್ನು ಪರಿಶೀಲಿಸಲು ಮಿಡಲ್‌ವೇರ್ ಸ್ವೀಕರಿಸುವಂತೆ ವೆಬ್ ಸರ್ವರ್ ಅನ್ನು ಸಿದ್ಧಪಡಿಸಿದ್ದೇವೆ. ಹಾಗಾದರೆ ಕ್ಲೈಂಟ್‌ನ ವಿಷಯವೇನು?

### -3- ಹೆಡರ್ ಮೂಲಕ ರುಜುವಾತು ಹೊಂದಿದ ವೆಬ್ ವಿನಂತಿ ಕಳುಹಿಸಿ

ಕ್ಲೈಂಟ್ ಹೆಡರ್ ಮೂಲಕ ರುಜುವಾತನ್ನು ಕಳುಹಿಸುತ್ತಿದೆಯೆಂದು ಖಚಿತಪಡಿಸಿಕೊಳ್ಳಬೇಕು. ಇದಕ್ಕಾಗಿ MCP ಕ್ಲೈಂಟ್ ಬಳಸುವುದರಿಂದ, ಅದನ್ನು ಹೇಗೆ ಮಾಡಬೇಕೆಂದು ತಿಳಿಯಬೇಕು.

**Python**

ಕ್ಲೈಂಟ್‌ಗಾಗಿ, ನಮ್ಮ ರುಜುವಾತು ಹೊಂದಿರುವ ಹೆಡರ್ ಅನ್ನು ಹೀಗೆ ಒದಗಿಸಬೇಕು:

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

ನಾವು ಹೇಗೆ ತುಂಬುತ್ತೇವೆ ಎಂಬುದನ್ನು ಗಮನಿಸಿ `headers` HTTP ಕ್ಲೈಂಟ್‌ನ ಪ್ರಾಪರ್ಟಿಯನ್ನು ಹೀಗೆ `headers={"Authorization": f"Bearer {token}"}`. Python SDK 2.x ನಲ್ಲಿ, ಹೆಡರ್‌ಗಳು, ಟೈಮ್‌ಔಟ್‌ಗಳು ಮತ್ತು ದೃಢೀಕರಣವನ್ನು ನೀವು ಒದಗಿಸುವ `httpx2.AsyncClient` ನಲ್ಲಿ ಕಾನ್ಫಿಗರ್ ಮಾಡಲಾಗುತ್ತದೆ `streamable_http_client`.

**TypeScript**

ಇದನ್ನು ಎರಡು ಹಂತಗಳಲ್ಲಿ ಪರಿಹರಿಸಬಹುದು:

1. ನಮ್ಮ ರುಜುವಾತಿನೊಂದಿಗೆ ಕಾನ್ಫಿಗರೇಶನ್ ಆಬ್ಜೆಕ್ಟ್ ತುಂಬಿ.
2. ಕಾನ್ಫಿಗರೇಶನ್ ಆಬ್ಜೆಕ್ಟ್ ಅನ್ನು ಟ್ರಾನ್ಸ್‌ಪೋರ್ಟ್‌ಗೆ ಒದಗಿಸಿ.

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

ಮೇಲಿನಂತೆ ನಾವು `options` ಆಬ್ಜೆಕ್ಟ್ ರಚಿಸಿ, ನಮ್ಮ ಹೆಡರ್‌ಗಳನ್ನು ಅದರ `requestInit` ಪ್ರಾಪರ್ಟಿಯ ಅಡಿಯಲ್ಲಿ ಇರಿಸಬೇಕಾಗಿತ್ತು.

ಮುಖ್ಯ: ಇದನ್ನು ಇನ್ನಷ್ಟು ಹೇಗೆ ಸುಧಾರಿಸಬಹುದು? ಈಗಿನ ಅನುಷ್ಠಾನದಲ್ಲಿ ಕೆಲವು ಸಮಸ್ಯೆಗಳಿವೆ. HTTPS ಕನಿಷ್ಠ ಇಲ್ಲದಿದ್ದರೆ, ಈ ರೀತಿಯಾಗಿ ರುಜುವಾತು ಕಳುಹಿಸುವುದು ಅಪಾಯಕಾರಿ. HTTPS ಇದ್ದರೂ ರುಜುವಾತು ಕಳವಾಗಬಹುದು. ಆದ್ದರಿಂದ ಟೋಕನ್ ಅನ್ನು ಸುಲಭವಾಗಿ ಹಿಂಪಡೆಯಲು ಮತ್ತು ಅದು ಜಗತ್ತಿನ ಯಾವ ಸ್ಥಳದಿಂದ ಬರುತ್ತಿದೆ, ವಿನಂತಿಗಳು ಅತಿಯಾಗಿ ಪದೇಪದೇ ಬರುತ್ತಿವೆಯೇ ಎಂಬಂತಹ ಹೆಚ್ಚುವರಿ ಪರಿಶೀಲನೆಗಳನ್ನು ಸೇರಿಸಲು ವ್ಯವಸ್ಥೆ ಬೇಕು (ಬಾಟ್‌ನಂತಹ ವರ್ತನೆ), ಹೀಗೆ ಹಲವು ಕಾಳಜಿಗಳಿವೆ. 

ಈ ಸ್ಥಳೀಯ ಉದಾಹರಣೆ ಕಲಿಕೆಯ ಆರಂಭಿಕ ಹಂತ ಮಾತ್ರ; ಇದು ನೈಜ ಬಳಕೆಯ
ದೃಢೀಕರಣ ವಿನ್ಯಾಸವಲ್ಲ. ಮುಂದಿನದಾಗಿ JSON Web Token (JWT) ಸ್ವರೂಪ ಮತ್ತು ಟೋಕನ್ ಆಧಾರಿತ ವಿನ್ಯಾಸಕ್ಕೆ ಅಗತ್ಯವಿರುವ
ಹೆಚ್ಚುವರಿ ಪರಿಶೀಲನೆಗಳನ್ನು ಅನ್ವೇಷಿಸಿ.

## JSON Web Tokens, JWT

JWT ಕ್ಲೇಮ್‌ಗಳನ್ನು ಒಳಗೊಂಡಿರುತ್ತದೆ ಮತ್ತು ಸ್ವೀಕರಿಸುವವರು ಅದರ ಸಮಗ್ರತೆಯನ್ನು ಪರಿಶೀಲಿಸಲು ಸಾಮಾನ್ಯವಾಗಿ ಸಹಿ ಮಾಡಲಾಗುತ್ತದೆ.
JWT ಮಾತ್ರದಿಂದ ಕರೆಮಾಡುವವರ ದೃಢೀಕರಣವಾಗುವುದಿಲ್ಲ ಅಥವಾ ಸುರಕ್ಷಿತ
ಅನುಮತಿ ಖಚಿತವಾಗುವುದಿಲ್ಲ:

- **ಬಳಕೆಗೆ ಮೊದಲು ಪರಿಶೀಲಿಸಿ.** ಸಹಿ, ಅನುಮತಿಸಲಾದ ಅಲ್ಗಾರಿದಮ್, ಇಶ್ಯೂಯರ್,
  ಆಡಿಯನ್ಸ್, ಅವಧಿ ಮುಗಿಯುವ ಸಮಯ ಮತ್ತು ನಿಮ್ಮ ನೀತಿಗೆ ಅಗತ್ಯವಿರುವ ಇತರ ಕ್ಲೇಮ್‌ಗಳನ್ನು ಪರಿಶೀಲಿಸಿ. ಟೋಕನ್ ಡಿಕೋಡ್ ಮಾಡುವುದೇ
  ಪರಿಶೀಲನೆ ಅಲ್ಲ.
- **ಪ್ರವೇಶವನ್ನು ಮಿತಿಗೊಳಿಸಿ.** ಪ್ರತಿ ಕಾರ್ಯಾಚರಣೆಗೆ ಸ್ಕೋಪ್‌ಗಳು ಅಥವಾ ಪಾತ್ರಗಳನ್ನು ಪರಿಶೀಲಿಸಿ. ಕ್ಲೇಮ್‌ಗಳು
  ಅನುಮತಿಗಳನ್ನು ಸ್ವಯಂಚಾಲಿತವಾಗಿ ಜಾರಿಗೊಳಿಸುವುದಿಲ್ಲ; ಸಹಿ ಮಾಡಿದ ಪೇಲೋಡ್ ಅಗತ್ಯವಾಗಿ
  ಎನ್‌ಕ್ರಿಪ್ಟ್ ಆಗಿರುವುದಿಲ್ಲ.
- **ರುಜುವಾತುಗಳನ್ನು ರಕ್ಷಿಸಿ.** ಸ್ಥಳೀಯ loopback ಹೊರಗೆ HTTPS ಬಳಸಿ, ಟೋಕನ್‌ಗಳನ್ನು ಹಂಚಿಕೊಳ್ಳುವುದನ್ನು ತಪ್ಪಿಸಿ,
  ಮತ್ತು ಅಪ್ಲಿಕೇಶನ್‌ಗೆ ತಕ್ಕಂತೆ ಕಡಿಮೆ ಅವಧಿಯನ್ನು ಬಳಸಿ.
- **ಹಿಂಪಡೆಯುವಿಕೆಗಾಗಿ ಯೋಜಿಸಿ.** ಸ್ವಯಂಪೂರ್ಣ ಟೋಕನ್ ಸ್ವಯಂಚಾಲಿತವಾಗಿ ಹಿಂಪಡೆಯುವಿಕೆ
  ಅಥವಾ ಇಂಟ್ರೋಸ್ಪೆಕ್ಷನ್ ಒದಗಿಸುವುದಿಲ್ಲ. ಇದಕ್ಕೆ ಗುರುತು ವ್ಯವಸ್ಥೆ
  ಮತ್ತು ಸಂಪನ್ಮೂಲ ಸರ್ವರ್‌ನ ಬೆಂಬಲ ಅಗತ್ಯ.

ಗುರುತು ಒದಗಿಸುವವರು OAuth ಮತ್ತು OpenID Connect
ಪ್ರವಾಹಗಳ ಭಾಗವಾಗಿ ಟೋಕನ್‌ಗಳನ್ನು ನೀಡಬಹುದು. ಈ ಸ್ಥಳೀಯ ಅಭ್ಯಾಸ ಟೋಕನ್ ವಿಧಾನವನ್ನು ತೋರಿಸುತ್ತದೆ; ಸಂಪೂರ್ಣ OAuth ಪ್ರವಾಹವಲ್ಲ.

## JWT ಪರಿಶೀಲನೆಯನ್ನು ಅನ್ವೇಷಿಸುವುದು

ಹೀಗಾಗಿ, ಒಟ್ಟಾರೆ ಮಟ್ಟದಲ್ಲಿ ನಾವು ಮಾಡಬೇಕಾದ ಬದಲಾವಣೆಗಳು:

- **JWT ಟೋಕನ್ ರಚಿಸಲು ಕಲಿಯಿರಿ** ಮತ್ತು ಕ್ಲೈಂಟ್‌ನಿಂದ ಸರ್ವರ್‌ಗೆ ಕಳುಹಿಸಲು ಅದನ್ನು ಸಿದ್ಧಗೊಳಿಸಿ.
- **JWT ಟೋಕನ್ ಪರಿಶೀಲಿಸಿ**, ಅದು ಮಾನ್ಯವಾಗಿದ್ದರೆ, ಕ್ಲೈಂಟ್‌ಗೆ ನಮ್ಮ ಸಂಪನ್ಮೂಲಗಳನ್ನು ಬಳಸಲು ಅವಕಾಶ ನೀಡಿ.
- **ಟೋಕನ್ ಸಂಗ್ರಹಣೆಯನ್ನು ಸುರಕ್ಷಿತಗೊಳಿಸಿ**. ಈ ಟೋಕನ್ ಅನ್ನು ಹೇಗೆ ಸಂಗ್ರಹಿಸುತ್ತೇವೆ ಎಂಬುದನ್ನು ನಿರ್ಧರಿಸಿ.
- **ರೂಟ್‌ಗಳನ್ನು ರಕ್ಷಿಸಿ**. ರೂಟ್‌ಗಳನ್ನು ರಕ್ಷಿಸಬೇಕು; ನಮ್ಮ ಸಂದರ್ಭದಲ್ಲಿ, ರೂಟ್‌ಗಳು ಮತ್ತು ನಿರ್ದಿಷ್ಟ MCP ವೈಶಿಷ್ಟ್ಯಗಳನ್ನು ರಕ್ಷಿಸಬೇಕು.
- **ಟೋಕನ್ ನವೀಕರಣವನ್ನು ಪರಿಗಣಿಸಿ**. ನೈಜ ಬಳಕೆಯ ಗುರುತು ವ್ಯವಸ್ಥೆಯು ರಿಫ್ರೆಶ್
  ಟೋಕನ್‌ಗಳನ್ನು ನೀಡಬಹುದು ಮತ್ತು ತಿರುಗಿಸಬಹುದು; ಈ ಸ್ಥಳೀಯ ಅಭ್ಯಾಸ ಆ ಪ್ರವಾಹವನ್ನು ಅಳವಡಿಸುವುದಿಲ್ಲ.

### -1- JWT ಟೋಕನ್ ರಚಿಸಿ

ಮೊದಲಿಗೆ, JWT ಟೋಕನ್‌ನಲ್ಲಿ ಈ ಭಾಗಗಳಿರುತ್ತವೆ:

- **ಹೆಡರ್**, ಬಳಸಿದ ಅಲ್ಗಾರಿದಮ್ ಮತ್ತು ಟೋಕನ್ ಪ್ರಕಾರ.
- **ಪೇಲೋಡ್**, sub ನಂತಹ ಕ್ಲೇಮ್‌ಗಳು (ಟೋಕನ್ ಪ್ರತಿನಿಧಿಸುವ ಬಳಕೆದಾರ ಅಥವಾ ಘಟಕ. ದೃಢೀಕರಣ ಸಂದರ್ಭಗಳಲ್ಲಿ ಇದು ಸಾಮಾನ್ಯವಾಗಿ ಬಳಕೆದಾರ ID ಆಗಿರುತ್ತದೆ), exp (ಅದು ಯಾವಾಗ ಅವಧಿ ಮುಗಿಯುತ್ತದೆ) role (ಪಾತ್ರ)
- **ಸಹಿ**, ರಹಸ್ಯ ಕೀ ಅಥವಾ ಖಾಸಗಿ ಕೀಲಿಯಿಂದ ಸಹಿ ಮಾಡಲಾಗಿದೆ.

ಇದಕ್ಕಾಗಿ, ಹೆಡರ್ ಮತ್ತು ಪೇಲೋಡ್ ರಚಿಸಿ, ಅವುಗಳಿಂದ ಎನ್‌ಕೋಡ್ ಮಾಡಿದ ಟೋಕನ್ ಸಿದ್ಧಪಡಿಸಬೇಕು.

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

- RS256 ಬಳಸಿ ಟೋಕನ್‌ಗೆ ಸಹಿ ಮಾಡಿದ್ದೇವೆ ಮತ್ತು RSA ಖಾಸಗಿ ಕೀ ರಚಿಸಿದ್ದೇವೆ.
- ಇಶ್ಯೂಯರ್, ಆಡಿಯನ್ಸ್, ಸಬ್ಜೆಕ್ಟ್, ಕ್ಲೈಂಟ್ ID, ಸ್ಕೋಪ್, ನೀಡಿದ ಸಮಯ ಮತ್ತು ಅವಧಿ ಮುಗಿಯುವ
  ಕ್ಲೇಮ್‌ಗಳನ್ನು ಸೇರಿಸಿ, ನಂತರ ಹೊಂದುವ ಸಾರ್ವಜನಿಕ ಕೀಲಿಯಿಂದ ಟೋಕನ್ ಪರಿಶೀಲಿಸಿದ್ದೇವೆ.

**TypeScript**

ಇಲ್ಲಿ JWT ಟೋಕನ್ ರಚಿಸಲು ನೆರವಾಗುವ ಕೆಲವು ಅವಲಂಬನೆಗಳು ಬೇಕಾಗುತ್ತವೆ.
ಇದಕ್ಕಾಗಿ [TypeScript ಪರಿಹಾರ ಮಾರ್ಗದರ್ಶಿಯನ್ನು](./solution/typescript/README.md) ಅನುಸರಿಸಿ
ಸೆಟಪ್. ಇದರ ಜನರೇಟರ್ ಟೋಕನ್ ಅನ್ನು ಮುದ್ರಿಸದೆ `.env.token` ಅನ್ನು ಬದಲಿಸುತ್ತದೆ ಅಥವಾ
ಮಾರ್ಪಡಿಸದೆ `.env`. ಟೋಕನ್ ಹಂಚಿಕೊಳ್ಳಬೇಡಿ ಅಥವಾ ಫೈಲ್ ಅನ್ನು ಕಮಿಟ್ ಮಾಡಬೇಡಿ.
POSIX ಸಿಸ್ಟಮ್‌ಗಳಲ್ಲಿ, ಜನರೇಟರ್ ಬರೆಯುವ ಮೊದಲು ಹೊಸ ಮತ್ತು ಈಗಿರುವ ಟೋಕನ್ ಫೈಲ್‌ಗಳ ಪ್ರವೇಶವನ್ನು
ಮಾಲೀಕರಿಗೆ ಮಾತ್ರ ಸೀಮಿತಗೊಳಿಸುತ್ತದೆ. Windows ನಲ್ಲಿ, ಫೈಲ್‌ನ ACL ಅನ್ನು ನೀವೇ ಸೀಮಿತಗೊಳಿಸಿ;
POSIX ಮೋಡ್ ಬಿಟ್‌ಗಳು Windows ACL ರಕ್ಷಣೆಯನ್ನು ಒದಗಿಸುವುದಿಲ್ಲ.

ಅವಲಂಬನೆಗಳು

```sh

npm install jsonwebtoken
npm install --save-dev @types/jsonwebtoken
```

ಈಗ ಅಗತ್ಯ ಸಿದ್ಧತೆ ಆಗಿರುವುದರಿಂದ, ಹೆಡರ್ ಮತ್ತು ಪೇಲೋಡ್ ರಚಿಸಿ ಅವುಗಳಿಂದ ಎನ್‌ಕೋಡ್ ಮಾಡಿದ ಟೋಕನ್ ಸಿದ್ಧಪಡಿಸೋಣ.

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
sub, name, admin, iat ಮತ್ತು exp ಮುಂತಾದ ಕ್ಲೇಮ್‌ಗಳನ್ನು ಒಳಗೊಂಡಿದೆ.

### -2- ಟೋಕನ್ ಪರಿಶೀಲಿಸಿ

ಟೋಕನ್ ಪರಿಶೀಲನೆಯೂ ಅಗತ್ಯ. ಕ್ಲೈಂಟ್ ಕಳುಹಿಸುತ್ತಿರುವುದು ನಿಜವಾಗಿಯೂ ಮಾನ್ಯವೇ ಎಂಬುದನ್ನು ಖಚಿತಪಡಿಸಲು ಸರ್ವರ್‌ನಲ್ಲಿ ಇದನ್ನು ಮಾಡಬೇಕು. ಟೋಕನ್‌ನ ರಚನೆಯಿಂದ ಹಿಡಿದು ಅದರ ಮಾನ್ಯತೆಯವರೆಗೆ ಹಲವು ಪರಿಶೀಲನೆಗಳನ್ನು ಮಾಡಬೇಕು. ಬಳಕೆದಾರರು ನಿಮ್ಮ ಸಿಸ್ಟಮ್‌ನಲ್ಲಿದ್ದಾರೆಯೇ ಎಂಬುದೂ ಸೇರಿದಂತೆ ಇನ್ನಷ್ಟು ಪರಿಶೀಲನೆಗಳನ್ನು ಸೇರಿಸಲು ಪ್ರೋತ್ಸಾಹಿಸಲಾಗುತ್ತದೆ.

ಟೋಕನ್ ಪರಿಶೀಲಿಸಲು, ಅದನ್ನು ಓದಲು ಸಾಧ್ಯವಾಗುವಂತೆ ಡಿಕೋಡ್ ಮಾಡಿ; ನಂತರ ಅದರ ಮಾನ್ಯತೆಯನ್ನು ಪರಿಶೀಲಿಸಲು ಆರಂಭಿಸಿ:

**Python**

```python
# After defining demonstrate() from the JWT lab:
claims = demonstrate()
print(claims)
```

ಈ `demonstrate` ಫಂಕ್ಷನ್ ಸಾರ್ವಜನಿಕ ಕೀಲಿಯಿಂದ ಸಹಿಯನ್ನು ಪರಿಶೀಲಿಸುತ್ತದೆ ಮತ್ತು
ಕಾನ್ಫಿಗರ್ ಮಾಡಿದ ಕ್ಲೇಮ್‌ಗಳನ್ನು ಪರಿಶೀಲಿಸುತ್ತದೆ. ಪರಿಶೀಲನೆ ವಿಫಲವಾದರೆ ಎಕ್ಸೆಪ್ಷನ್ ಉಂಟಾಗುತ್ತದೆ.

**TypeScript**

ಇಲ್ಲಿ ನಾವು `jwt.verify` ಕರೆದು, ಟೋಕನ್‌ನ ಡಿಕೋಡ್ ಮಾಡಿದ ಆವೃತ್ತಿಯನ್ನು ಪಡೆದು ಮತ್ತಷ್ಟು ವಿಶ್ಲೇಷಿಸಬೇಕು. ಈ ಕರೆ ವಿಫಲವಾದರೆ, ಟೋಕನ್‌ನ ರಚನೆ ತಪ್ಪಾಗಿದೆ ಅಥವಾ ಅದು ಇನ್ನು ಮಾನ್ಯವಾಗಿಲ್ಲ ಎಂದರ್ಥ. 

```typescript
const claims = verifyToken(token);
if (!claims) throw new Error("Invalid or expired token");
```

ಗಮನಿಸಿ: ಹಿಂದೆ ಹೇಳಿದಂತೆ, ಈ ಟೋಕನ್ ನಮ್ಮ ಸಿಸ್ಟಮ್‌ನಲ್ಲಿರುವ ಬಳಕೆದಾರರನ್ನು ಸೂಚಿಸುತ್ತಿದೆಯೇ ಮತ್ತು ಬಳಕೆದಾರರಿಗೆ ಅದು ಹೇಳುವ ಹಕ್ಕುಗಳಿವೆಯೇ ಎಂಬುದನ್ನು ಖಚಿತಪಡಿಸಲು ಹೆಚ್ಚುವರಿ ಪರಿಶೀಲನೆಗಳನ್ನು ಮಾಡಬೇಕು.

ಮುಂದೆ, RBAC ಎಂದೂ ಕರೆಯಲ್ಪಡುವ ಪಾತ್ರ-ಆಧಾರಿತ ಪ್ರವೇಶ ನಿಯಂತ್ರಣವನ್ನು ನೋಡೋಣ.

## ಪಾತ್ರ-ಆಧಾರಿತ ಪ್ರವೇಶ ನಿಯಂತ್ರಣ ಸೇರಿಸುವುದು

ವಿಭಿನ್ನ ಪಾತ್ರಗಳಿಗೆ ವಿಭಿನ್ನ ಅನುಮತಿಗಳಿವೆ ಎಂದು ಸೂಚಿಸುವುದೇ ಇದರ ಉದ್ದೇಶ. ಉದಾಹರಣೆಗೆ, ನಿರ್ವಾಹಕರು ಎಲ್ಲವನ್ನೂ ಮಾಡಬಹುದು ಮತ್ತು ಸಾಮಾನ್ಯ ಬಳಕೆದಾರರು ಓದಬಹುದು ಎಂದು ನಾವು ಊಹಿಸುತ್ತೇವೆ/ಮತ್ತು ಬರೆಯಬಹುದು; ಅತಿಥಿ ಓದಲು ಮಾತ್ರ ಸಾಧ್ಯ. ಆದ್ದರಿಂದ, ಕೆಲವು ಸಾಧ್ಯ ಅನುಮತಿ ಮಟ್ಟಗಳು ಇಲ್ಲಿವೆ:

- Admin.Write 
- User.Read
- Guest.Read

ಪಾತ್ರಗಳು ಮತ್ತು OAuth ಸ್ಕೋಪ್‌ಗಳು ಒಂದೇ ಅಲ್ಲ: ಗುರುತು ವ್ಯವಸ್ಥೆಯು ಪಾತ್ರಗಳನ್ನು
ಸ್ಕೋಪ್‌ಗಳಿಗೆ ಮ್ಯಾಪ್ ಮಾಡಬಹುದು; ಆದರೆ ಮುಂದಿನ ಉದಾಹರಣೆಗಳು ಆ
ಮ್ಯಾಪಿಂಗ್ ಅನ್ನು ಅಳವಡಿಸುವ ಬದಲು ಸ್ಕೋಪ್‌ಗಳನ್ನು ಪರಿಶೀಲಿಸುತ್ತವೆ. ಎಂಡ್‌ಪಾಯಿಂಟ್‌ನಾದ್ಯಂತದ ಪರಿಶೀಲನೆಯು ಪ್ರತಿಯೊಂದು ವಿನಂತಿಗೂ ಅನ್ವಯಿಸುತ್ತದೆ; ಹೆಚ್ಚು ಸೂಕ್ಷ್ಮವಾದ
ಅನುಮತಿಯನ್ನು ಪ್ರತ್ಯೇಕ ಕಾರ್ಯಾಚರಣೆಗಳಿಗೂ ಜಾರಿಗೊಳಿಸಬೇಕು.

**Python**

ಈ [ಹಿಂದಿನ ವೆರಿಫೈಯರ್ ಕಾನ್ಫಿಗರೇಶನ್](#-2--implement-a-middleware-for-the-server)
ಬಳಸುತ್ತದೆ `required_scopes=["Admin.Write"]` ಇಡೀ ಎಂಡ್‌ಪಾಯಿಂಟ್‌ಗಾಗಿ. ಇದನ್ನು ಬದಲಿಸಿ
ಬೇರೆ ಸ್ಕೋಪ್ ಅಗತ್ಯವಾಗುವಂತೆ ಸೆಟ್ಟಿಂಗ್ ಬದಲಿಸಿ. ಇದು ಪ್ರತಿ-ಟೂಲ್ ಅನುಮತಿ ಪರಿಶೀಲನೆಯಲ್ಲ.

Host ಮತ್ತು Origin ಪರಿಶೀಲನೆಯೊಂದಿಗೆ ಸರ್ವರ್ ಅನ್ನು ಸ್ಥಳೀಯವಾಗಿ ಚಾಲನೆ ಮಾಡಿ:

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

ಹ್ಯಾಂಡ್ಲರ್ ಬಳಸುವುದು `verifyToken`, ನಂತರ ಹಾರ್ಡ್‌ಕೋಡ್ ಮಾಡಲಾದ ಕೆಲವೇ ಬೋಧನಾ-ಬಳಕೆದಾರರ
ಪಟ್ಟಿ ಮತ್ತು `User.Read` ಸ್ಕೋಪ್ ಅನ್ನು ಪರಿಶೀಲಿಸುತ್ತದೆ. ನೈಜ ಅಪ್ಲಿಕೇಶನ್‌ಗೆ ವಿಶ್ವಾಸಾರ್ಹ ಗುರುತು
ದತ್ತಾಂಶ ಮತ್ತು ಪ್ರತಿ ಕಾರ್ಯಾಚರಣೆಗೆ ಸೂಕ್ತವಾದ ದೃಢೀಕರಣ ನಿಯಮಗಳು ಬೇಕಾಗುತ್ತವೆ.

ಕ್ಲೈಂಟ್ ತನ್ನಿಂದ ರಚಿಸಲಾದ JWT ಅನ್ನು ಸ್ಥಳೀಯ ಹ್ಯಾಂಡ್ಲರ್‌ಗೆ ಕಳುಹಿಸುತ್ತದೆ:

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

ಮುಂದೆ, ನಿರ್ದಿಷ್ಟ MCP ಟೂಲ್‌ಗೆ ಅನುಮತಿಯನ್ನು ಪರಿಶೀಲಿಸಿ.

### -3- MCPಗೆ RBAC ಸೇರಿಸಿ

ಅನುಮತಿಯು ಟೂಲ್, ಸಂಪನ್ಮೂಲ ಅಥವಾ ಪ್ರಾಂಪ್ಟ್‌ಗೆ ಅನುಗುಣವಾಗಿಯೂ ಬದಲಾಗಬೇಕಾಗಬಹುದು. ಈ
ಉದಾಹರಣೆಯು ನೇರವಾಗಿ ಪಾತ್ರವನ್ನು ಪರಿಶೀಲಿಸುವ ಬದಲು ಟೋಕನ್‌ನ ಸ್ಕೋಪ್ ಅನ್ನು ಪರಿಶೀಲಿಸುತ್ತದೆ. ಪಾತ್ರ-ಆಧಾರಿತ ವ್ಯವಸ್ಥೆಗೆ
ಪಾತ್ರಗಳಿಂದ ಅನುಮತಿಗಳಿಗೆ ವಿಶ್ವಾಸಾರ್ಹ ಮ್ಯಾಪಿಂಗ್ ಕೂಡ ಬೇಕಾಗುತ್ತದೆ. Python SDK
ಪರಿಶೀಲಿಸಲಾದ ಪ್ರವೇಶ ಟೋಕನ್ ಅನ್ನು ಟೂಲ್ ಹ್ಯಾಂಡ್ಲರ್‌ನಲ್ಲಿ ಲಭ್ಯವಾಗುವಂತೆ ಮಾಡುತ್ತದೆ:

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

ಮೇಲಿನ TypeScript ಹ್ಯಾಂಡ್ಲರ್ `User.Read` ಇಡೀ ಎಂಡ್‌ಪಾಯಿಂಟ್‌ಗಾಗಿ ಪರಿಶೀಲಿಸುತ್ತದೆ; ಅದು
ಪ್ರತಿ ಟೂಲ್‌ಗೆ ಪ್ರತ್ಯೇಕ ಅನುಮತಿಯನ್ನು ಜಾರಿಗೊಳಿಸುವುದಿಲ್ಲ. ಯಾವುದೇ ವಿಶೇಷ ಹಕ್ಕುಗಳಿರುವ ಕಾರ್ಯಾಚರಣೆಯನ್ನು
ನಿರ್ವಹಿಸುವ ಮೊದಲು, ಆ ಎಂಡ್‌ಪಾಯಿಂಟ್‌ನ
ಪರಿಶೀಲನೆಯನ್ನೇ ಮಾತ್ರ ಅವಲಂಬಿಸದೆ, ವಿನಂತಿಗೆ ನಿರ್ದಿಷ್ಟವಾದ ಪರಿಶೀಲನೆಯನ್ನು ಸೇರಿಸಿ.

### ಸಾರಾಂಶ

ಕೆಳಗಿನ ಅಭ್ಯಾಸಗಳಲ್ಲಿ ದೃಢೀಕರಣ ಮತ್ತು ಸ್ಕೋಪ್ ಪರಿಶೀಲನೆಗಳನ್ನು ಅನ್ವಯಿಸಿ ನೋಡಿ.

## ಅಭ್ಯಾಸ 1: ಬೇರರ್ ಕ್ರೆಡೆನ್ಶಿಯಲ್ ಬಳಸಿ MCP ಸರ್ವರ್ ಮತ್ತು ಕ್ಲೈಂಟ್ ನಿರ್ಮಿಸಿ

ಇಲ್ಲಿ, ಹೆಡರ್‌ಗಳ ಮೂಲಕ ಕ್ರೆಡೆನ್ಶಿಯಲ್‌ಗಳನ್ನು ಕಳುಹಿಸುವುದರ ಕುರಿತು ನೀವು ಕಲಿತದ್ದನ್ನು ಬಳಸುತ್ತೀರಿ.

## ಪರಿಹಾರ 1

[ಪರಿಹಾರ 1](./code/README.md)

## ಅಭ್ಯಾಸ 2: ಅಭ್ಯಾಸ 1ರ ಪರಿಹಾರವನ್ನು JWT ಬಳಸುವಂತೆ ನವೀಕರಿಸಿ

ಮೊದಲ ಪರಿಹಾರವನ್ನೇ ತೆಗೆದುಕೊಂಡು, ಈ ಬಾರಿ ಅದನ್ನು ಇನ್ನಷ್ಟು ಸುಧಾರಿಸೋಣ. 

ಸ್ಥಳೀಯ ಸ್ಥಿರ ಬೇರರ್ ಕ್ರೆಡೆನ್ಶಿಯಲ್ ಅನ್ನು JWT ಅಭ್ಯಾಸದಿಂದ ಬದಲಾಯಿಸಿ.

## ಪರಿಹಾರ 2

[ಪರಿಹಾರ 2](./solution/README.md)

## ಸವಾಲು

“MCPಗೆ RBAC ಸೇರಿಸಿ”ಯಲ್ಲಿರುವಂತೆ ಪ್ರತಿ ಟೂಲ್‌ಗೆ ಸ್ಕೋಪ್ ಪರಿಶೀಲನೆಗಳನ್ನು ಸೇರಿಸಿ. ಪಾತ್ರ-ಆಧಾರಿತ
ಪ್ರವೇಶ ನಿಯಂತ್ರಣಕ್ಕಾಗಿ, ಪಾತ್ರದಿಂದ ಅನುಮತಿಗೆ ವಿಶ್ವಾಸಾರ್ಹ ಮ್ಯಾಪಿಂಗ್ ಅನ್ನು ಸಹ ವ್ಯಾಖ್ಯಾನಿಸಿ ಮತ್ತು ಜಾರಿಗೊಳಿಸಿ.

## ಸಾರಾಂಶ

ಈ ಪಾಠವು ದೃಢೀಕರಣ, ಅನುಮತಿ, JSON ವೆಬ್ ಟೋಕನ್‌ಗಳು ((JWTಗಳು)),
ಮತ್ತು ಪಾತ್ರ-ಆಧಾರಿತ ಪ್ರವೇಶ ನಿಯಂತ್ರಣವನ್ನು ((RBAC))ಪರಿಚಯಿಸುತ್ತದೆ. ಸ್ಥಳೀಯ ಉದಾಹರಣೆಗಳು ಬೋಧನಾ ಸಾಧನಗಳಾಗಿವೆ;
ಉತ್ಪಾದನಾ ಪರಿಸರದ ಗುರುತು ಮತ್ತು ಅನುಮತಿ ನಿಯಂತ್ರಣಗಳಿಗೆ ಅವು ಪರ್ಯಾಯವಲ್ಲ.

ಕಸ್ಟಮ್ JWTಗಳೊಂದಿಗೆ ನಾವು ದೃಢವಾದ ಅಡಿಪಾಯವನ್ನು ನಿರ್ಮಿಸಿದ್ದೇವೆ. ಆದರೆ, ನಾವು ವಿಸ್ತರಿಸುತ್ತಿರುವಂತೆ, ಮಾನದಂಡ-ಆಧಾರಿತ ಗುರುತು ಮಾದರಿಯತ್ತ ಸಾಗುತ್ತಿದ್ದೇವೆ. Entra ಅಥವಾ Keycloakನಂತಹ IdP ಅನ್ನು ಅಳವಡಿಸಿಕೊಳ್ಳುವುದರಿಂದ, ಟೋಕನ್‌ಗಳ ವಿತರಣೆ, ಪರಿಶೀಲನೆ ಮತ್ತು ಜೀವನಚಕ್ರ ನಿರ್ವಹಣೆಯನ್ನು ವಿಶ್ವಾಸಾರ್ಹ ವೇದಿಕೆಗೆ ವಹಿಸಬಹುದು — ಇದರಿಂದ ನಾವು ಆ್ಯಪ್‌ನ ತರ್ಕ ಮತ್ತು ಬಳಕೆದಾರರ ಅನುಭವದ ಮೇಲೆ ಗಮನಹರಿಸಲು ಸಾಧ್ಯವಾಗುತ್ತದೆ.

ಅದಕ್ಕಾಗಿ, ನಮ್ಮಲ್ಲಿ ಇನ್ನಷ್ಟು [ಸುಧಾರಿತ Entra ಅಧ್ಯಾಯವಿದೆ](../../05-AdvancedTopics/mcp-security-entra/README.md)

## ನಿಮ್ಮ ತಿಳುವಳಿಕೆಯನ್ನು ಪರೀಕ್ಷಿಸಿ

1. ದೃಢೀಕರಣ ಮತ್ತು ಅನುಮತಿಯ ನಡುವಿನ ವ್ಯತ್ಯಾಸವೇನು?
2. ಟೋಕನ್ ಹೊಂದಿರುವುದರಿಂದ ಕರೆ ಮಾಡುವವರು ಪ್ರತಿಯೊಂದು ಟೂಲ್‌ನ್ನೂ ಆಹ್ವಾನಿಸಬಹುದೇ?

ದೃಢೀಕರಣವು ಕರೆ ಮಾಡುವವರು ಯಾರು ಎಂಬುದನ್ನು ಸ್ಥಾಪಿಸುತ್ತದೆ. ಅನುಮತಿಯು
ಆ ಕರೆ ಮಾಡುವವರು ಏನು ಮಾಡಬಹುದು ಎಂಬುದನ್ನು ನಿರ್ಧರಿಸುತ್ತದೆ. ಪ್ರತಿ ಟೂಲ್‌ಗೂ ಅನುಮತಿಯನ್ನು ಪರಿಶೀಲಿಸಿ; ಟೋಕನ್ ಮಾತ್ರದಿಂದ
ಪ್ರತಿಯೊಂದು ಕಾರ್ಯಾಚರಣೆಯಿಗೂ ಪ್ರವೇಶ ದೊರೆಯುವುದಿಲ್ಲ.

## ಮುಂದೇನು

- ಮುಂದೆ: [MCPಗಾಗಿ OAuth](../../05-AdvancedTopics/mcp-oauth2-demo/README.md),
  ಇದರ ನಂತರ [Microsoft Entra ಭದ್ರತೆ](../../05-AdvancedTopics/mcp-security-entra/README.md).
- ಐಚ್ಛಿಕ: [ಇತರ MCP ಹೋಸ್ಟ್‌ಗಳನ್ನು ಹೊಂದಿಸಿ](../12-mcp-hosts/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ಅಸ್ವೀಕಾರ**:
ಈ ದಸ್ತಾವೇಜು AI ಅನುವಾದ ಸೇವೆ [Co-op Translator](https://github.com/Azure/co-op-translator) ಬಳಸಿ ಅನುವಾದಿಸಲಾಗಿದೆ. ನಾವು ನಿಖರತೆಯನ್ನು ಸಾಧಿಸಲು ಪ್ರಯತ್ನಿಸುತ್ತಿದ್ದರೂ, ದಯವಿಟ್ಟು ಗಮನಿಸಿ, ಸ್ವಯಂಚಾಲಿತ ಅನುವಾದಗಳಲ್ಲಿ ದೋಷಗಳು ಅಥವಾ ಅಸಡ್ಡೆಗಳು ಇರಬಹುದು. ಮೂಲ ಭಾಷೆಯಲ್ಲಿರುವ ಮೂಲ ದಸ್ತಾವೇಜು ಪ್ರಾಮಾಣಿಕ ಮೂಲವೆಂದು ಪರಿಗಣಿಸಬೇಕು. ಪ್ರಮುಖ ಮಾಹಿತಿಗಾಗಿ, ವೃತ್ತಿಪರ ಮಾನವ ಅನುವಾದವನ್ನು ಶಿಫಾರಸು ಮಾಡಲಾಗುತ್ತದೆ. ಈ ಅನುವಾದವನ್ನು ಬಳಸುವ ಮೂಲಕ ಉಂಟಾಗುವ ಯಾವುದೇ ತಪ್ಪು ಅರ್ಥಗಳ ಅಥವಾ ತಪ್ಪು ವ್ಯಾಖ್ಯಾನಗಳ ಬಗ್ಗೆ ನಾವು ಹೊಣೆಗಾರರಲ್ಲ.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->