# ការផ្ទៀងផ្ទាត់អត្តសញ្ញាណសាមញ្ញ

មេរៀននេះផ្អែកលើ [លក្ខណៈបច្ចេកទេស MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**កម្រិត:** មធ្យម។ **ការប៉ាន់ស្មានរយៈពេល:** ៦០–១២០ នាទី ដោយមិនរាប់បញ្ចូលការរៀបចំបរិស្ថាន។
**តម្រូវការជាមុន:** [សុវត្ថិភាព MCP](../../02-Security/README.md) និង
ម៉ាស៊ីនមេ MCP មូលដ្ឋានដែលដំណើរការបាន។

**លំដាប់មេរៀន:** [មុន៖ សុវត្ថិភាព MCP](../../02-Security/README.md) |
[បន្ទាប់៖ OAuth សម្រាប់ MCP](../../05-AdvancedTopics/mcp-oauth2-demo/README.md).

មេរៀននេះណែនាំអំពីព័ត៌មានសម្ងាត់ និងការផ្ទៀងផ្ទាត់សុពលភាពថូខឹន មុនមេរៀន
អំពី OAuth។ ម៉ាស៊ីនមេផ្តល់សិទ្ធិចេញថូខឹនចូលប្រើ; ម៉ាស៊ីនមេ MCP ជា
ម៉ាស៊ីនមេធនធាន ដែលផ្ទៀងផ្ទាត់សុពលភាពថូខឹនទាំងនោះ មុនពេលផ្តល់សិទ្ធិចូលប្រើ។ ឧទាហរណ៍ Python
ត្រូវការអ្នកផ្តល់ថូខឹនខាងក្រៅ។ ឧទាហរណ៍ TypeScript ប្រើព័ត៌មានសម្ងាត់សម្រាប់ការបង្រៀនក្នុងស្រុក
ហើយមិនមែនជាការអនុវត្ត OAuth ពេញលេញទេ។

## តើការផ្ទៀងផ្ទាត់មានន័យដូចម្តេច?

Auth ជាពាក្យកាត់ពី authentication និង authorization។ គំនិតគឺថា យើងត្រូវធ្វើកិច្ចការពីរ៖

- **ការផ្ទៀងផ្ទាត់អត្តសញ្ញាណ** កំណត់អត្តសញ្ញាណអ្នកហៅ។
- **ការផ្តល់សិទ្ធិ**, គឺជាដំណើរការស្វែងរកថា តើអ្នកប្រើគួរមានសិទ្ធិចូលប្រើធនធានជាក់លាក់ដែលពួកគេស្នើសុំឬអត់ ឧទាហរណ៍ ការបញ្ជាទិញ ឬផលិតផលទាំងនេះ ឬថាតើពួកគេអាចអានខ្លឹមសារ ប៉ុន្តែមិនអាចលុបវាបានឬអត់។

## ព័ត៌មានសម្ងាត់៖ របៀបប្រាប់ប្រព័ន្ធថាយើងជានរណា

ម៉ាស៊ីនភ្ញៀវផ្តល់ព័ត៌មានសម្ងាត់ទៅម៉ាស៊ីនមេ។ ឧទាហរណ៍រួមមាន ពាក្យសម្ងាត់ សោ
API ឬថូខឹនចូលប្រើ។ សោ API ឬថូខឹន bearer មិនចាំបាច់កំណត់អត្តសញ្ញាណ
មនុស្សជាក់លាក់ម្នាក់ទេ។

នេះរួមបញ្ចូលការផ្ញើវាតាមរយៈបឋមកថាដែលមានឈ្មោះ "Authorization" ដូចនេះ៖

```http
Authorization: Bearer secret123
```

នេះបង្ហាញព័ត៌មានសម្ងាត់ bearer ក្នុងឧទាហរណ៍សាកល្បង មិនមែនការផ្ទៀងផ្ទាត់ HTTP Basic ទេ។ Basic ប្រើទម្រង់បឋមកថាផ្សេង `Authorization: Basic <base64(username:password)>`. កុំដាក់សម្ងាត់ប្រភេទណាមួយក្នុងកូដដោយផ្ទាល់ ក្នុងកម្មវិធីពិត។ ដំណើរការទាំងមូលដំណើរការដូចតទៅ៖

អ្នកប្រើស្នើសុំទិន្នន័យពីម៉ាស៊ីនភ្ញៀវ។ ម៉ាស៊ីនភ្ញៀវផ្ញើសំណើ និង
ព័ត៌មានសម្ងាត់របស់វាទៅម៉ាស៊ីនមេ។ ម៉ាស៊ីនមេបញ្ជូនទិន្នន័យត្រឡប់មកវិញ ឬឆ្លើយតបដោយ
401 នៅពេលព័ត៌មានសម្ងាត់មិនត្រឹមត្រូវ។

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

ស្រទាប់ផ្ទៀងផ្ទាត់អត្តសញ្ញាណពិនិត្យព័ត៌មានសម្ងាត់ មុនពេលកម្មវិធីគ្រប់គ្រង MCP ដំណើរការ។
លំហាត់ [Python](#-2--implement-a-middleware-for-the-server) កំណត់រចនាសម្ព័ន្ធ
SDK ដើម្បីផ្ទៀងផ្ទាត់សុពលភាពថូខឹនដែលចេញដោយអ្នកផ្តល់ថូខឹន ហើយទាមទារ `Admin.Write` scope។
វាក៏ពិនិត្យផងដែរថា សំណើដែលគ្មានព័ត៌មានសម្ងាត់ ទទួលបានការឆ្លើយតបប្រកួតប្រជែង 401។
លំហាត់ [ម៉ាស៊ីនភ្ញៀវ TypeScript](#-3--send-web-request-with-credential-via-header)
ផ្ញើថូខឹន bearer ទៅម៉ាស៊ីនមេសម្រាប់ការបង្រៀនក្នុងស្រុក។

ឧទាហរណ៍ Python basic ត្រូវការ `mcp:read` ជំនួសវិញ; ស្នើសុំថូខឹនដែលមាន
scope ដែលម៉ាស៊ីនមេដែលអ្នកកំពុងដំណើរការទាមទារ។

ម៉ាស៊ីនមេបដិសេធព័ត៌មានសម្ងាត់ដែលបាត់ ឬមិនត្រឹមត្រូវ ដោយប្រើ 401។ ព័ត៌មានសម្ងាត់ដែលត្រឹមត្រូវ
ប៉ុន្តែគ្មានសិទ្ធិ អាចទទួលបាន 403។

## លំហាត់៖ អនុវត្តការផ្ទៀងផ្ទាត់អត្តសញ្ញាណ

តោះយកចំណេះដឹងរបស់យើងមកសាកល្បងអនុវត្ត។ នេះជាផែនការ៖

ម៉ាស៊ីនមេ

- បង្កើតម៉ាស៊ីនមេវ៉ិប និង instance MCP។
- អនុវត្ត middleware សម្រាប់ម៉ាស៊ីនមេ។

ម៉ាស៊ីនភ្ញៀវ 

- ផ្ញើសំណើវ៉ិបដែលមានព័ត៌មានសម្ងាត់ តាមរយៈបឋមកថា។

### -1- បង្កើតម៉ាស៊ីនមេវ៉ិប និង instance MCP

> [!NOTE]
> ឧទាហរណ៍ TypeScript ប្រើ modular SDK 2.4.0 ជាមួយសំណើដែលមានការផ្ទៀងផ្ទាត់
> និងមាន `2026-07-28` លក្ខណៈគ្រប់គ្រាន់ដោយខ្លួនឯង។ គ្មានការចាប់ដៃដំបូងសម្រាប់ initialization
> ឬ session ID របស់ពិធីការទេ។ សូមមើល
> [អ្វីដែលបានផ្លាស់ប្តូរក្នុង MCP៖ លក្ខណៈបច្ចេកទេស 2026-07-28](../../01-CoreConcepts/mcp-2026-07-28.md).

ក្នុងជំហានដំបូង យើងត្រូវបង្កើត instance ម៉ាស៊ីនមេវ៉ិប និង MCP Server។

**Python**

បង្កើតម៉ាស៊ីនមេ MCP ដោយប្រើចំណុចប្រទាក់ផ្ទៀងផ្ទាត់អត្តសញ្ញាណរបស់ Python SDK 2.3.0
ហើយដំណើរការកម្មវិធី HTTP គ្មានស្ថានភាពរបស់វា។ អនុវត្តតាមការរៀបចំ
[ឧទាហរណ៍ basic](./code/basic/python/README.md) ឬ
[ការរៀបចំ solution](./solution/python/README.md) ក្នុងបរិស្ថានដាច់ដោយឡែក។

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

ក្នុងកូដនេះ យើង៖

- កំណត់រចនាសម្ព័ន្ធ verifier, scope ដែលត្រូវការ និងទិន្នន័យមេតារបស់ protected resource។
- ចុះបញ្ជី clock tool ហើយដំណើរការម៉ាស៊ីនមេលើ loopback ដោយពិនិត្យ Host និង Origin។

**TypeScript**

នៅទីនេះ យើងបង្កើត instance MCP Server។

```typescript
import { createMcpHandler, McpServer } from "@modelcontextprotocol/server";
import { toNodeHandler } from "@modelcontextprotocol/node";
```

ប្រើ `createMcpHandler` ដើម្បីបង្កើតម៉ាស៊ីនមេថ្មីសម្រាប់សំណើនីមួយៗ។ ផ្ទៀងផ្ទាត់អត្តសញ្ញាណមុនបញ្ជូនបន្តទៅ `toNodeHandler`; កុំរក្សាទុក session transports៖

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

កម្មវិធីគ្រប់គ្រងផ្តល់សេវា HTTP ទំនើបតាមសំណើនីមួយៗ។ វាមិនចាប់ផ្ដើម sessions ឬបើកស្ទ្រីម GET ដាច់ដោយឡែកទេ។

បន្ទាប់មក ផ្ទៀងផ្ទាត់សុពលភាពព័ត៌មានសម្ងាត់ចូល មុនដោះស្រាយសំណើ MCP។

### -2- អនុវត្ត middleware សម្រាប់ម៉ាស៊ីនមេ

ស្រទាប់ផ្ទៀងផ្ទាត់អត្តសញ្ញាណពិនិត្យបឋមកថា `Authorization` មុនពេលសំណើ
អាចរាយបញ្ជី tools អាន resource ឬហៅមុខងារ MCP ផ្សេងទៀត។ Python SDK
ផ្តល់ស្រទាប់នេះ; ឧទាហរណ៍ TypeScript ពិនិត្យថូខឹនក្នុងស្រុកដោយខ្លួនឯង។

**Python**

SDK ផ្តល់ស្រទាប់ផ្ទៀងផ្ទាត់អត្តសញ្ញាណ។ នៅពេលម៉ាស៊ីនមេកំពុងដំណើរការ សូមពិនិត្យ
សំណើដែលមិនមានបឋមកថា `Authorization` ៖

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

នៅទីនេះ យើងផ្ញើសារថា 401 មិនបានអនុញ្ញាត ព្រោះម៉ាស៊ីនភ្ញៀវបរាជ័យក្នុងការផ្ទៀងផ្ទាត់អត្តសញ្ញាណ។

ព័ត៌មានសម្ងាត់មិនត្រឹមត្រូវក៏គួរតែត្រឡប់ 401 Unauthorized ដែរ។ ព័ត៌មានសម្ងាត់ត្រឹមត្រូវ
ដែលគ្មានសិទ្ធិ អាចទទួលបាន 403 Forbidden។ កំណត់រចនាសម្ព័ន្ធ SDK verifier៖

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

ការអនុវត្ត `JWTVerifier` នៅក្នុង solution ផ្ទៀងផ្ទាត់ issuer,
audience, signature, expiry និង claims ដែលត្រូវការ ដោយប្រើ JWKS របស់ issuer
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

កុំដាក់ព័ត៌មានសម្ងាត់ក្នុងកូដប្រភព ហើយកំណត់រចនាសម្ព័ន្ធ issuer ដែលទុកចិត្ត និង
សោរបស់វា តាមរយៈការកំណត់រចនាសម្ព័ន្ធ deployment ដែលទុកចិត្ត។

**TypeScript**

ម៉ាស៊ីនមេ Node HTTP ខាងលើពិនិត្យព័ត៌មានសម្ងាត់ មុនបញ្ជូនសំណើបន្ត។

យើងត្រូវ៖

- ប្រើអថេរសំណើ ដើម្បីពិនិត្យព័ត៌មានសម្ងាត់ដែលបានបញ្ជូនក្នុង `Authorization` property។
- ផ្ទៀងផ្ទាត់ព័ត៌មានសម្ងាត់ ហើយបើត្រឹមត្រូវ អនុញ្ញាតឱ្យសំណើបន្ត ដើម្បីឱ្យសំណើ MCP របស់ម៉ាស៊ីនភ្ញៀវអនុវត្តតាមតម្រូវការ (ឧ. រាយបញ្ជី tools អាន resource ឬអ្វីផ្សេងៗទាក់ទងនឹង MCP).

ដំបូង តម្រូវឱ្យមាន teaching token នៅផ្នែកម៉ាស៊ីនមេ ពេលចាប់ផ្ដើម៖

```typescript
const token = process.env.MCP_TOKEN;
if (!token) throw new Error("Set MCP_TOKEN before starting the server");
```

បន្ទាប់មក ប្រៀបធៀបព័ត៌មានសម្ងាត់ក្នុងសំណើ ហើយបដិសេធប្រសិនបើបាត់ ឬមិនត្រឹមត្រូវ៖

```typescript
const supplied = Buffer.from(req.headers.authorization ?? "");
if (supplied.length !== expected.length || !timingSafeEqual(supplied, expected)) {
  res.writeHead(401, { "WWW-Authenticate": 'Bearer realm="local-mcp-lesson"' }).end("Unauthorized");
  return;
}
```

ព័ត៌មានសម្ងាត់មិនត្រឹមត្រូវត្រឡប់ 401។ ព័ត៌មានសម្ងាត់ត្រឹមត្រូវ ប៉ុន្តែមានសិទ្ធិមិនគ្រប់គ្រាន់សម្រាប់ប្រតិបត្តិការ ត្រឡប់ 403។

សំណើដែលបានទទួលយក បន្តទៅកាន់កម្មវិធីគ្រប់គ្រង MCP៖

```typescript
// Only authenticated requests reach this adapter.
await handler(req, res);
```

យើងបានរៀបចំម៉ាស៊ីនមេវ៉ិបឱ្យទទួល middleware ដើម្បីពិនិត្យព័ត៌មានសម្ងាត់ដែលសង្ឃឹមថាម៉ាស៊ីនភ្ញៀវនឹងផ្ញើមក។ ចុះម៉ាស៊ីនភ្ញៀវវិញ?

### -3- ផ្ញើសំណើវ៉ិបជាមួយព័ត៌មានសម្ងាត់តាមបឋមកថា

យើងត្រូវធានាថាម៉ាស៊ីនភ្ញៀវបញ្ជូនព័ត៌មានសម្ងាត់តាមបឋមកថា។ ដោយសារយើងនឹងប្រើម៉ាស៊ីនភ្ញៀវ MCP ដើម្បីធ្វើដូច្នេះ យើងត្រូវស្វែងយល់ថាតើធ្វើវាយ៉ាងដូចម្តេច។

**Python**

សម្រាប់ម៉ាស៊ីនភ្ញៀវ យើងត្រូវផ្ញើបឋមកថាដែលមានព័ត៌មានសម្ងាត់របស់យើង ដូចនេះ៖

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

សូមកត់សម្គាល់ពីរបៀបដែលយើងកំណត់ `headers` property របស់ HTTP client ដូចនេះ `headers={"Authorization": f"Bearer {token}"}`. ក្នុង Python SDK 2.x បឋមកថា timeouts និង auth ត្រូវបានកំណត់នៅលើ `httpx2.AsyncClient` ដែលអ្នកផ្ញើទៅ `streamable_http_client`.

**TypeScript**

យើងអាចដោះស្រាយវាជាពីរជំហាន៖

1. បំពេញ credential ក្នុង configuration object។
2. ផ្ញើ configuration object ទៅ transport។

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

នៅទីនេះ អ្នកឃើញពីខាងលើថា យើងត្រូវបង្កើត object ប្រភេទ `options` ហើយដាក់បឋមកថារបស់យើងនៅក្រោម `requestInit` property។

សំខាន់៖ តើយើងអាចកែលម្អវាបន្តពីនេះយ៉ាងដូចម្តេច? ការអនុវត្តបច្ចុប្បន្នមានបញ្ហាខ្លះ។ ជាដំបូង ការផ្ញើព័ត៌មានសម្ងាត់តាមរបៀបនេះមានហានិភ័យខ្លាំង លុះត្រាតែអ្នកមាន HTTPS យ៉ាងហោចណាស់។ ទោះបីជាយ៉ាងនោះក៏ដោយ ព័ត៌មានសម្ងាត់អាចត្រូវបានលួច ដូច្នេះអ្នកត្រូវការប្រព័ន្ធដែលអាចដកហូតថូខឹនបានយ៉ាងងាយ និងបន្ថែមការត្រួតពិនិត្យផ្សេងៗ ដូចជាតើវាមកពីតំបន់ណានៃពិភពលោក ហើយតើសំណើកើតឡើងញឹកញាប់ហួសហេតុឬអត់ (អាកប្បកិរិយាដូច bot)សរុបមក មានចំណុចជាច្រើនដែលត្រូវពិចារណា។ 

ឧទាហរណ៍ក្នុងស្រុកនេះជាចំណុចចាប់ផ្ដើមសម្រាប់ការរៀន មិនមែនជាការរចនាការផ្ទៀងផ្ទាត់អត្តសញ្ញាណសម្រាប់ប្រើក្នុងផលិតកម្មទេ។
បន្ទាប់ ស្វែងយល់អំពី JSON Web Token (JWT) និង
ការត្រួតពិនិត្យបន្ថែមដែលការរចនាផ្អែកលើថូខឹនត្រូវការ។

## JSON Web Tokens, JWT

JWT មាន claims ហើយជាញឹកញាប់ត្រូវបានចុះហត្ថលេខា ដើម្បីឱ្យអ្នកទទួលអាចពិនិត្យ
ភាពសុចរិតរបស់វា។ JWT តែមួយមុខមិនផ្ទៀងផ្ទាត់អត្តសញ្ញាណអ្នកហៅ ឬធានាការផ្តល់សិទ្ធិដោយសុវត្ថិភាពទេ៖
៖

- **ផ្ទៀងផ្ទាត់មុនប្រើ.** ពិនិត្យ signature, algorithm ដែលអនុញ្ញាត, issuer,
  audience, expiry និង claims ផ្សេងទៀតដែលគោលការណ៍របស់អ្នកតម្រូវ។ ការឌិកូដថូខឹន
  មិនមែនជាការផ្ទៀងផ្ទាត់សុពលភាពទេ។
- **កំណត់ការចូលប្រើ.** ពិនិត្យ scopes ឬ roles សម្រាប់ប្រតិបត្តិការនីមួយៗ។ Claims មិន
  អនុវត្តសិទ្ធិដោយស្វ័យប្រវត្តិទេ ហើយ payload ដែលបានចុះហត្ថលេខា មិនប្រាកដថា
  ត្រូវបានអ៊ិនគ្រីបទេ។
- **ការពារព័ត៌មានសម្ងាត់.** ប្រើ HTTPS ក្រៅពី loopback ក្នុងស្រុក ជៀសវាងការចែករំលែក
  ថូខឹន ហើយប្រើអាយុកាលខ្លីដែលសមស្របនឹងកម្មវិធី។
- **រៀបចំផែនការដកហូត.** ថូខឹនដែលផ្ទុកទិន្នន័យដោយខ្លួនឯង មិនផ្តល់មុខងារ
  ដកហូត ឬ introspection ដោយស្វ័យប្រវត្តិទេ។ មុខងារទាំងនេះត្រូវការការគាំទ្រពីប្រព័ន្ធអត្តសញ្ញាណ
  និងម៉ាស៊ីនមេធនធាន។

អ្នកផ្តល់សេវាអត្តសញ្ញាណអាចចេញថូខឹនជាផ្នែកមួយនៃ
លំហូរ OAuth និង OpenID Connect។ លំហាត់ក្នុងស្រុកនេះបង្ហាញពីរបៀបដំណើរការថូខឹន មិនមែនលំហូរ OAuth ពេញលេញទេ។

## ស្វែងយល់ពីការផ្ទៀងផ្ទាត់សុពលភាព JWT

ដូច្នេះ ការផ្លាស់ប្តូរដែលយើងត្រូវធ្វើក្នុងកម្រិតទិដ្ឋភាពទូទៅគឺ៖

- **រៀនបង្កើតថូខឹន JWT** និងរៀបចំវាឱ្យរួចរាល់សម្រាប់ផ្ញើពីម៉ាស៊ីនភ្ញៀវទៅម៉ាស៊ីនមេ។
- **ផ្ទៀងផ្ទាត់សុពលភាពថូខឹន JWT**, ហើយបើត្រឹមត្រូវ អនុញ្ញាតឱ្យម៉ាស៊ីនភ្ញៀវចូលប្រើធនធានរបស់យើង។
- **ការរក្សាទុកថូខឹនដោយសុវត្ថិភាព**. របៀបដែលយើងរក្សាទុកថូខឹននេះ។
- **ការពារផ្លូវចូល**. យើងត្រូវការពារផ្លូវចូល ក្នុងករណីរបស់យើង យើងត្រូវការពារផ្លូវចូល និងមុខងារ MCP ជាក់លាក់។
- **ពិចារណាការបន្តថូខឹន**. ប្រព័ន្ធអត្តសញ្ញាណសម្រាប់ប្រើក្នុងផលិតកម្មអាចចេញ និងបង្វិល
  refresh tokens; លំហាត់ក្នុងស្រុកនេះមិនអនុវត្តលំហូរនោះទេ។

### -1- បង្កើតថូខឹន JWT

ជាដំបូង ថូខឹន JWT មានផ្នែកដូចខាងក្រោម៖

- **header**, algorithm ដែលបានប្រើ និងប្រភេទថូខឹន។
- **payload**, claims ដូចជា sub (អ្នកប្រើ ឬអង្គភាពដែលថូខឹនតំណាងឱ្យ។ ក្នុងសេណារីយ៉ូផ្ទៀងផ្ទាត់អត្តសញ្ញាណ ជាទូទៅនេះគឺជា userid), exp (ពេលវាផុតកំណត់) role (តួនាទី)
- **signature**, ចុះហត្ថលេខាដោយប្រើ secret ឬ private key។

សម្រាប់កិច្ចការនេះ យើងត្រូវបង្កើត header និង payload រួចបង្កើតថូខឹនដែលបានអ៊ិនកូដ។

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

ក្នុងកូដខាងលើ យើងបាន៖

- ចុះហត្ថលេខាលើថូខឹនដោយប្រើ RS256 និង RSA private key ដែលបានបង្កើត។
- បន្ថែម issuer, audience, subject, client ID, scope, ពេលចេញ និងពេលផុតកំណត់
  claims បន្ទាប់មកផ្ទៀងផ្ទាត់ថូខឹនដោយប្រើ public key ដែលត្រូវគ្នា។

**TypeScript**

នៅទីនេះ យើងត្រូវការកញ្ចប់ dependency មួយចំនួន ដើម្បីជួយបង្កើតថូខឹន JWT។
អនុវត្តតាម [មគ្គុទ្ទេសក៍ TypeScript solution](./solution/typescript/README.md) សម្រាប់
ការរៀបចំ។ កម្មវិធីបង្កើតរបស់វាជំនួស `.env.token` ដោយមិនបង្ហាញថូខឹន ឬ
កែប្រែ `.env`។ កុំចែករំលែកថូខឹន ឬ commit ឯកសារនេះ។
នៅលើប្រព័ន្ធ POSIX កម្មវិធីបង្កើតកំណត់សិទ្ធិឯកសារថូខឹនថ្មី និងមានស្រាប់ឱ្យចូលប្រើបានតែដោយម្ចាស់
មុនពេលសរសេរ។ នៅលើ Windows សូមកំណត់ ACL របស់ឯកសារដោយខ្លួនឯង;
POSIX mode bits មិនផ្តល់ការការពារ Windows ACL ទេ។

Dependencies

```sh

npm install jsonwebtoken
npm install --save-dev @types/jsonwebtoken
```

ឥឡូវនេះយើងបានរៀបចំរួចហើយ តោះបង្កើត header និង payload ហើយប្រើវាបង្កើតថូខឹនដែលបានអ៊ិនកូដ។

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

ថូខឹននេះ៖

បានចុះហត្ថលេខាដោយប្រើ HS256
មានសុពលភាពរយៈពេល ១ ម៉ោង
រួមបញ្ចូល claims ដូចជា sub, name, admin, iat និង exp។

### -2- ផ្ទៀងផ្ទាត់សុពលភាពថូខឹន

យើងក៏ត្រូវផ្ទៀងផ្ទាត់សុពលភាពថូខឹនផងដែរ ដែលគួរធ្វើនៅម៉ាស៊ីនមេ ដើម្បីធានាថាអ្វីដែលម៉ាស៊ីនភ្ញៀវផ្ញើមកពិតជាត្រឹមត្រូវ។ មានការត្រួតពិនិត្យជាច្រើនដែលយើងគួរធ្វើ ចាប់ពីពិនិត្យរចនាសម្ព័ន្ធ រហូតដល់សុពលភាពរបស់វា។ អ្នកក៏គួរបន្ថែមការត្រួតពិនិត្យផ្សេងទៀត ដើម្បីមើលថាអ្នកប្រើមាននៅក្នុងប្រព័ន្ធរបស់អ្នកឬអត់ និងចំណុចផ្សេងៗទៀត។

ដើម្បីផ្ទៀងផ្ទាត់សុពលភាពថូខឹន យើងត្រូវឌិកូដវា ដើម្បីអានវា រួចចាប់ផ្ដើមពិនិត្យសុពលភាពរបស់វា៖

**Python**

```python
# After defining demonstrate() from the JWT lab:
claims = demonstrate()
print(claims)
```

មុខងារ `demonstrate` ផ្ទៀងផ្ទាត់ signature ដោយប្រើ public key ហើយ
ពិនិត្យ claims ដែលបានកំណត់រចនាសម្ព័ន្ធ។ ការផ្ទៀងផ្ទាត់សុពលភាពដែលបរាជ័យ នឹងបង្កើត exception។

**TypeScript**

នៅទីនេះ យើងត្រូវហៅ `jwt.verify` ដើម្បីទទួលបានថូខឹនដែលបានឌិកូដ សម្រាប់វិភាគបន្ថែម។ ប្រសិនបើការហៅនេះបរាជ័យ នោះមានន័យថារចនាសម្ព័ន្ធថូខឹនមិនត្រឹមត្រូវ ឬវាលែងមានសុពលភាពហើយ។ 

```typescript
const claims = verifyToken(token);
if (!claims) throw new Error("Invalid or expired token");
```

ចំណាំ៖ ដូចដែលបានរៀបរាប់ពីមុន យើងគួរធ្វើការត្រួតពិនិត្យបន្ថែម ដើម្បីធានាថាថូខឹននេះចង្អុលទៅអ្នកប្រើក្នុងប្រព័ន្ធរបស់យើង ហើយធានាថាអ្នកប្រើមានសិទ្ធិដែលវាអះអាងថាមាន។

បន្ទាប់មក តោះពិនិត្យមើលការគ្រប់គ្រងការចូលប្រើផ្អែកលើតួនាទី ដែលគេហៅកាត់ថា RBAC។

## ការបន្ថែមការគ្រប់គ្រងការចូលប្រើផ្អែកលើតួនាទី

គំនិតគឺចង់បង្ហាញថា តួនាទីផ្សេងៗមានសិទ្ធិផ្សេងៗគ្នា។ ឧទាហរណ៍ យើងសន្មតថា admin អាចធ្វើអ្វីៗបានទាំងអស់ ហើយអ្នកប្រើធម្មតាអាចអាន/និងសរសេរ ចំណែកភ្ញៀវអាចអានបានតែប៉ុណ្ណោះ។ ដូច្នេះ នេះជាកម្រិតសិទ្ធិដែលអាចមាន៖

- Admin.Write 
- User.Read
- Guest.Read

Roles និង OAuth scopes មិនដូចគ្នាទេ៖ ប្រព័ន្ធអត្តសញ្ញាណអាចផ្គូផ្គង roles ទៅជា
scopes ប៉ុន្តែឧទាហរណ៍ខាងក្រោមពិនិត្យ scopes ជំនួសឱ្យការអនុវត្តការផ្គូផ្គងនោះ។ ការពិនិត្យដែលគ្របដណ្ដប់លើ endpoint ទាំងមូល អនុវត្តចំពោះសំណើទាំងអស់; ការផ្តល់សិទ្ធិដែលលម្អិតជាងនេះ
ក៏ត្រូវអនុវត្តសម្រាប់ប្រតិបត្តិការនីមួយៗផងដែរ។
។

**Python**

ការកំណត់រចនាសម្ព័ន្ធ verifier [ពីមុន](#-2--implement-a-middleware-for-the-server)
ប្រើ `required_scopes=["Admin.Write"]` សម្រាប់ endpoint ទាំងមូល។ ប្ដូរ
ការកំណត់នេះ ដើម្បីទាមទារ scope ផ្សេង។ នេះមិនមែនជាការពិនិត្យសិទ្ធិតាម tool នីមួយៗទេ។

ដំណើរការម៉ាស៊ីនមេក្នុងស្រុក ដោយមានការផ្ទៀងផ្ទាត់ Host និង Origin៖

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

កម្មវិធីគ្រប់គ្រង Node HTTP នេះពិនិត្យថូខឹន មុនបញ្ជូនសំណើនីមួយៗបន្ត។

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

កម្មវិធី handler ប្រើ `verifyToken`, បន្ទាប់មកពិនិត្យមើលបញ្ជីអ្នកប្រើសម្រាប់ការបង្រៀនដែលបានកំណត់ជាប់ក្នុងកូដតូចមួយ
និង `User.Read` ស្កុប។ កម្មវិធីពិតប្រាកដត្រូវការទិន្នន័យអត្តសញ្ញាណដែលគួរឱ្យទុកចិត្ត
និងច្បាប់ផ្តល់សិទ្ធិដែលសមស្របនឹងប្រតិបត្តិការនីមួយៗ។

ម៉ាស៊ីនភ្ញៀវផ្ញើ JWT ដែលបានបង្កើតរបស់វាទៅកាន់ handler មូលដ្ឋាន៖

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

បន្ទាប់មក ពិនិត្យការផ្តល់សិទ្ធិសម្រាប់ឧបករណ៍ MCP ជាក់លាក់មួយ។

### -3- បន្ថែម RBAC ទៅ MCP

ការផ្តល់សិទ្ធិក៏ប្រហែលជាត្រូវខុសគ្នាតាមឧបករណ៍ ធនធាន ឬប្រអប់បញ្ចូលផងដែរ។
ឧទាហរណ៍នេះពិនិត្យស្កុបរបស់ថូខិន មិនមែនតួនាទីដោយផ្ទាល់ទេ។ ប្រព័ន្ធផ្អែកលើតួនាទី
ក៏ត្រូវការការផ្គូផ្គងពីតួនាទីទៅសិទ្ធិដែលគួរឱ្យទុកចិត្តផងដែរ។ Python SDK ធ្វើឱ្យ
ថូខិនចូលប្រើដែលបានផ្ទៀងផ្ទាត់អាចប្រើបាននៅក្នុង handler របស់ឧបករណ៍៖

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

handler TypeScript ខាងលើពិនិត្យ `User.Read` សម្រាប់ endpoint ទាំងមូល; វា
មិនអនុវត្តការផ្តល់សិទ្ធិតាមឧបករណ៍នីមួយៗទេ។ បន្ថែមការពិនិត្យជាក់លាក់តាមសំណើ មុនពេល
អនុវត្តប្រតិបត្តិការណាមួយដែលមានសិទ្ធិពិសេស ជាជាងពឹងផ្អែកតែលើការពិនិត្យ
endpoint នោះតែឯង។

### សរុបមក

សាកល្បងអនុវត្តការពិនិត្យផ្ទៀងផ្ទាត់អត្តសញ្ញាណ និងស្កុបក្នុងលំហាត់ខាងក្រោម។

## លំហាត់ទី 1៖ បង្កើតម៉ាស៊ីនមេ និងម៉ាស៊ីនភ្ញៀវ MCP ដោយប្រើព័ត៌មានសម្ងាត់ bearer

នៅទីនេះ អ្នកនឹងយកអ្វីដែលអ្នកបានរៀនអំពីការផ្ញើព័ត៌មានសម្ងាត់តាមរយៈ headers។

## ដំណោះស្រាយទី 1

[ដំណោះស្រាយទី 1](./code/README.md)

## លំហាត់ទី 2៖ ដំឡើងកំណែដំណោះស្រាយពីលំហាត់ទី 1 ដើម្បីប្រើ JWT

យកដំណោះស្រាយទីមួយ ប៉ុន្តែលើកនេះ ចូរកែលម្អវា។ 

ជំនួសព័ត៌មានសម្ងាត់ bearer មូលដ្ឋានដែលថេរ ដោយលំហាត់ JWT។

## ដំណោះស្រាយទី 2

[ដំណោះស្រាយទី 2](./solution/README.md)

## ការប្រកួតប្រជែង

បន្ថែមការពិនិត្យស្កុបតាមឧបករណ៍នីមួយៗ ដូចក្នុង «បន្ថែម RBAC ទៅ MCP»។ សម្រាប់ការគ្រប់គ្រង
ការចូលប្រើផ្អែកលើតួនាទី ក៏ត្រូវកំណត់ និងអនុវត្តការផ្គូផ្គងពីតួនាទីទៅសិទ្ធិដែលគួរឱ្យទុកចិត្តផងដែរ។

## សេចក្តីសង្ខេប

មេរៀននេះណែនាំអំពីការផ្ទៀងផ្ទាត់អត្តសញ្ញាណ ការផ្តល់សិទ្ធិ និង JSON Web Tokens (JWT),
និងការគ្រប់គ្រងការចូលប្រើផ្អែកលើតួនាទី (RBAC)។ ឧទាហរណ៍ក្នុងមូលដ្ឋានគឺជាឧបករណ៍សម្រាប់ការបង្រៀន
មិនមែនជាជំនួសឱ្យការគ្រប់គ្រងអត្តសញ្ញាណ និងការផ្តល់សិទ្ធិសម្រាប់ប្រព័ន្ធផលិតកម្មទេ។

យើងបានកសាងមូលដ្ឋានគ្រឹះដ៏រឹងមាំជាមួយ JWT ផ្ទាល់ខ្លួន ប៉ុន្តែពេលយើងពង្រីកទំហំ យើងកំពុងផ្លាស់ទៅរកគំរូអត្តសញ្ញាណដែលផ្អែកលើស្តង់ដារ។ ការប្រើ IdP ដូចជា Entra ឬ Keycloak អនុញ្ញាតឱ្យយើងផ្ទេរការចេញថូខិន ការផ្ទៀងផ្ទាត់ និងការគ្រប់គ្រងវដ្តជីវិតទៅឱ្យវេទិកាដែលគួរឱ្យទុកចិត្ត ដោយទុកពេលឱ្យយើងផ្តោតលើតក្កវិជ្ជាកម្មវិធី និងបទពិសោធន៍អ្នកប្រើ។

សម្រាប់រឿងនេះ យើងមានជំពូក [កម្រិតខ្ពស់ជាងនេះអំពី Entra](../../05-AdvancedTopics/mcp-security-entra/README.md)

## ពិនិត្យមើលការយល់ដឹងរបស់អ្នក

1. តើការផ្ទៀងផ្ទាត់អត្តសញ្ញាណខុសពីការផ្តល់សិទ្ធិយ៉ាងដូចម្តេច?
2. តើការមានថូខិនមានន័យថាអ្នកហៅអាចហៅប្រើគ្រប់ឧបករណ៍បានឬទេ?

ការផ្ទៀងផ្ទាត់អត្តសញ្ញាណកំណត់ថាអ្នកហៅជានរណា។ ការផ្តល់សិទ្ធិកំណត់ថា
អ្នកហៅនោះអាចធ្វើអ្វីបាន។ ពិនិត្យការផ្តល់សិទ្ធិសម្រាប់ឧបករណ៍នីមួយៗ ព្រោះថូខិនតែមួយមិន
ផ្តល់សិទ្ធិចូលប្រើប្រតិបត្តិការទាំងអស់ទេ។

## តទៅទៀត

- បន្ទាប់៖ [OAuth សម្រាប់ MCP](../../05-AdvancedTopics/mcp-oauth2-demo/README.md),
  បន្ទាប់មក [សុវត្ថិភាព Microsoft Entra](../../05-AdvancedTopics/mcp-security-entra/README.md).
- ជាជម្រើស៖ [រៀបចំ MCP hosts ផ្សេងទៀត](../12-mcp-hosts/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ការបដិសេធ**:
ឯកសារនេះត្រូវបានបម្លែងភាសា ដោយប្រើសេវាបម្លែងភាសា AI [Co-op Translator](https://github.com/Azure/co-op-translator)។ ទោះយើងខ្ញុំមានក្តីប្រាថ្នាឱ្យបានច្បាស់លាស់ តែសូមយល់ដឹងថាការបម្លែងដោយស្វ័យប្រវត្តិក៏អាចមានកំហុសឬភាពមិនត្រឹមត្រូវ។ ឯកសារដើមជាភាសាទីតាំងគួរត្រូវបានគេប្រើជាប្រភពច្បាស់លាស់។ សម្រាប់ព័ត៌មានសំខាន់ៗ សូមណែនាំឱ្យប្រើប្រាស់ការប្រែដោយមនុស្សជំនាញ។ យើងខ្ញុំមិនទទួលខុសត្រូវចំពោះការយល់ច្រឡំ ឬការបកស្រាយខុសបន្ទាប់ពីការប្រើប្រាស់ការបម្លែងនេះនោះទេ។
<!-- CO-OP TRANSLATOR DISCLAIMER END -->