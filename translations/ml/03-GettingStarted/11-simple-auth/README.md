# ലളിതമായ പ്രാമാണീകരണം

ഈ പാഠം ലക്ഷ്യമിടുന്നത് [MCP സ്പെസിഫിക്കേഷൻ 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**നില:** ഇടത്തരം. **ഏകദേശ സമയക്രമം:** സജ്ജീകരണം ഒഴികെ 60–120 മിനിറ്റ്.
**മുൻവ്യവസ്ഥ:** [MCP സുരക്ഷ](../../02-Security/README.md) കൂടാതെ പ്രവർത്തനക്ഷമമായ ഒരു
ലോക്കൽ MCP സെർവർ.

**പഠനക്രമം:** [മുമ്പത്തേത്: MCP സുരക്ഷ](../../02-Security/README.md) |
[അടുത്തത്: MCP-യ്‌ക്കുള്ള OAuth](../../05-AdvancedTopics/mcp-oauth2-demo/README.md).

OAuth പാഠത്തിന് മുമ്പായി ഈ പാഠം ക്രെഡൻഷ്യലുകളും ടോക്കൺ സാധൂകരണവും
പരിചയപ്പെടുത്തുന്നു. ഒരു ഓതറൈസേഷൻ സെർവർ ആക്‌സസ് ടോക്കണുകൾ നൽകുന്നു; MCP സെർവർ ഒരു
റിസോഴ്‌സ് സെർവറാണ്, അത് ആക്‌സസ് അനുവദിക്കുന്നതിന് മുമ്പ് അവ സാധൂകരിക്കുന്നു. Python ഉദാഹരണത്തിന്
ഒരു ബാഹ്യ ഇഷ്യൂവർ ആവശ്യമാണ്. TypeScript ഉദാഹരണങ്ങൾ പഠനത്തിനുള്ള ലോക്കൽ
ക്രെഡൻഷ്യലുകളാണ് ഉപയോഗിക്കുന്നത്; അവ സമ്പൂർണ OAuth നടപ്പാക്കലല്ല.

## Auth എന്നാൽ എന്താണ്?

Authentication, authorization എന്നിവയുടെ ചുരുക്കമാണ് Auth. നമുക്ക് രണ്ട് കാര്യങ്ങൾ ചെയ്യേണ്ടതുണ്ട്:

- **Authentication** വിളിക്കുന്നയാളുടെ ഐഡന്റിറ്റി സ്ഥിരീകരിക്കുന്നു.
- **Authorization**, ഒരു ഉപയോക്താവ് ആവശ്യപ്പെടുന്ന നിർദ്ദിഷ്ട റിസോഴ്‌സുകളിലേക്ക്, ഉദാഹരണത്തിന് ഈ ഓർഡറുകളിലേക്കോ ഉൽപ്പന്നങ്ങളിലേക്കോ, ആക്‌സസ് അനുവദിക്കണമോ എന്ന് കണ്ടെത്തുന്ന പ്രക്രിയയാണ്. മറ്റൊരു ഉദാഹരണമായി, ഉള്ളടക്കം വായിക്കാൻ അനുവദിക്കുകയും ഇല്ലാതാക്കാൻ അനുവദിക്കാതിരിക്കുകയും ചെയ്യണമോ എന്നും ഇത് നിർണയിക്കുന്നു.

## ക്രെഡൻഷ്യലുകൾ: നമ്മൾ ആരാണെന്ന് സിസ്റ്റത്തെ എങ്ങനെ അറിയിക്കുന്നു

ഒരു ക്ലയന്റ് സെർവറിന് ഒരു ക്രെഡൻഷ്യൽ സമർപ്പിക്കുന്നു. പാസ്‌വേഡ്, API
കീ, ആക്‌സസ് ടോക്കൺ എന്നിവ ഉദാഹരണങ്ങളാണ്. ഒരു API കീയോ ബെയറർ ടോക്കണോ
ഒരു പ്രത്യേക വ്യക്തിയെ തിരിച്ചറിയണമെന്നില്ല.

ഇതിനായി അത് "Authorization" എന്ന ഹെഡറിലൂടെ ഇങ്ങനെ അയയ്ക്കുന്നു:

```http
Authorization: Bearer secret123
```

ഇത് ലളിതമായ ഒരു ഉദാഹരണത്തിൽ ബെയറർ ക്രെഡൻഷ്യൽ കാണിക്കുന്നു; HTTP Basic authentication അല്ല. Basic മറ്റൊരു ഹെഡർ രൂപമാണ് ഉപയോഗിക്കുന്നത്, `Authorization: Basic <base64(username:password)>`. ഒരു യഥാർത്ഥ ആപ്ലിക്കേഷനിലും ഈ രണ്ട് തരത്തിലുള്ള സീക്രട്ടുകളും ഹാർഡ്‌കോഡ് ചെയ്യരുത്. മൊത്തത്തിലുള്ള പ്രവാഹം ഇങ്ങനെയാണ്:

ഉപയോക്താവ് ക്ലയന്റിനോട് ഡാറ്റ ആവശ്യപ്പെടുന്നു. ക്ലയന്റ് അഭ്യർത്ഥനയും അതിന്റെ
ക്രെഡൻഷ്യലും സെർവറിലേക്ക് അയയ്ക്കുന്നു. സെർവർ ഡാറ്റ നൽകുകയോ ക്രെഡൻഷ്യൽ
സാധുവല്ലെങ്കിൽ 401 പ്രതികരണം നൽകുകയോ ചെയ്യുന്നു.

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

MCP ഹാൻഡ്‌ലർ പ്രവർത്തിക്കുന്നതിന് മുമ്പ് ഒരു authentication ലെയർ ക്രെഡൻഷ്യലുകൾ പരിശോധിക്കുന്നു.
ഈ [Python പരിശീലനം](#-2--implement-a-middleware-for-the-server) SDK കോൺഫിഗർ ചെയ്യുന്നു;
ഇഷ്യൂവർ നൽകിയ ടോക്കണുകൾ സാധൂകരിക്കാനും ഈ `Admin.Write` സ്കോപ്പ് നിർബന്ധമാക്കാനും.
ക്രെഡൻഷ്യലുകളില്ലാത്ത അഭ്യർത്ഥനയ്ക്ക് 401 ചലഞ്ച് ലഭിക്കുന്നുണ്ടോ എന്നും ഇത് പരിശോധിക്കുന്നു.
ഈ [TypeScript ക്ലയന്റ് പരിശീലനം](#-3--send-web-request-with-credential-via-header)
ലോക്കൽ പഠന സെർവറിലേക്ക് ഒരു ബെയറർ ടോക്കൺ അയയ്ക്കുന്നു.

പകരം Python അടിസ്ഥാന സാമ്പിളിന് ഇത് ആവശ്യമാണ്: `mcp:read` ; നിങ്ങൾ പ്രവർത്തിപ്പിക്കുന്ന സെർവറിന് ആവശ്യമായ
സ്കോപ്പുള്ള ടോക്കൺ അഭ്യർത്ഥിക്കുക.

ക്രെഡൻഷ്യൽ ഇല്ലാതിരിക്കുകയോ അസാധുവായിരിക്കുകയോ ചെയ്താൽ സെർവർ 401 നൽകി നിരസിക്കുന്നു. അനുമതിയില്ലാത്ത സാധുവായ ക്രെഡൻഷ്യലിന്
403 ലഭിച്ചേക്കാം.

## പരിശീലനം: authentication നടപ്പാക്കുക

നമ്മുടെ അറിവ് ഉപയോഗിച്ച് ഇത് നടപ്പാക്കാൻ ശ്രമിക്കാം. പദ്ധതിയിതാ:

സെർവർ

- ഒരു വെബ് സെർവറും MCP ഇൻസ്റ്റൻസും സൃഷ്ടിക്കുക.
- സെർവറിനായി ഒരു മിഡിൽവെയർ നടപ്പാക്കുക.

ക്ലയന്റ് 

- ഹെഡറിലൂടെ ക്രെഡൻഷ്യൽ സഹിതം വെബ് അഭ്യർത്ഥന അയയ്ക്കുക.

### -1- ഒരു വെബ് സെർവറും MCP ഇൻസ്റ്റൻസും സൃഷ്ടിക്കുക

> [!NOTE]
> TypeScript ഉദാഹരണങ്ങൾ modular SDK 2.4.0 ഉപയോഗിച്ച് പ്രാമാണീകരിച്ച,
> സ്വയംപര്യാപ്തമായ `2026-07-28` അഭ്യർത്ഥനകൾ നടത്തുന്നു. ഇനിഷ്യലൈസേഷൻ ഹാൻഡ്‌ഷേക്കോ
> പ്രോട്ടോക്കോൾ സെഷൻ ID-യോ ഇല്ല. കാണുക:
> [MCP-യിൽ എന്താണ് മാറിയത്: 2026-07-28 സ്പെസിഫിക്കേഷൻ](../../01-CoreConcepts/mcp-2026-07-28.md).

ആദ്യ ഘട്ടത്തിൽ വെബ് സെർവർ ഇൻസ്റ്റൻസും MCP സെർവറും സൃഷ്ടിക്കണം.

**Python**

Python SDK 2.3.0 authentication ഇന്റർഫേസുകൾ ഉപയോഗിച്ച് ഒരു MCP സെർവർ സൃഷ്ടിച്ച്
അതിന്റെ സ്റ്റേറ്റ്‌ലെസ് HTTP ആപ്പ് പ്രവർത്തിപ്പിക്കുക. ഒരു പ്രത്യേക എൻവയോൺമെന്റിൽ
[അടിസ്ഥാന സാമ്പിൾ സജ്ജീകരണമോ](./code/basic/python/README.md) അല്ലെങ്കിൽ
[പരിഹാര സജ്ജീകരണമോ](./solution/python/README.md) പിന്തുടരുക.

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

ഈ കോഡിൽ നമ്മൾ:

- വെരിഫയർ, ആവശ്യമായ സ്കോപ്പ്, സംരക്ഷിത റിസോഴ്‌സ് മെറ്റാഡാറ്റ എന്നിവ കോൺഫിഗർ ചെയ്യുന്നു.
- ഒരു ക്ലോക്ക് ടൂൾ രജിസ്റ്റർ ചെയ്ത് Host, Origin പരിശോധനകളോടെ ലൂപ്പ്ബാക്കിൽ സെർവർ പ്രവർത്തിപ്പിക്കുന്നു.

**TypeScript**

ഇവിടെ നമ്മൾ ഒരു MCP സെർവർ ഇൻസ്റ്റൻസ് സൃഷ്ടിക്കുന്നു.

```typescript
import { createMcpHandler, McpServer } from "@modelcontextprotocol/server";
import { toNodeHandler } from "@modelcontextprotocol/node";
```

ഓരോ അഭ്യർത്ഥനയ്ക്കും ഒരു പുതിയ സെർവർ സൃഷ്ടിക്കാൻ `createMcpHandler` ഉപയോഗിക്കുക. ഇതിലേക്ക് കൈമാറുന്നതിന് മുമ്പ് authentication നടത്തുക: `toNodeHandler`; സെഷൻ ട്രാൻസ്‌പോർട്ടുകൾ സംഭരിക്കരുത്:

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

ഹാൻഡ്‌ലർ ആധുനികമായ ഓരോ അഭ്യർത്ഥനയ്ക്കുമുള്ള HTTP സേവനം നൽകുന്നു. അത് സെഷനുകൾ ഇനിഷ്യലൈസ് ചെയ്യുകയോ സ്വതന്ത്ര GET സ്ട്രീമുകൾ തുറക്കുകയോ ചെയ്യുന്നില്ല.

അടുത്തതായി, MCP അഭ്യർത്ഥനകൾ കൈകാര്യം ചെയ്യുന്നതിന് മുമ്പ് ലഭിക്കുന്ന ക്രെഡൻഷ്യൽ സാധൂകരിക്കുക.

### -2- സെർവറിനായി ഒരു മിഡിൽവെയർ നടപ്പാക്കുക

ഒരു അഭ്യർത്ഥനയ്ക്ക് ടൂളുകൾ ലിസ്റ്റ് ചെയ്യാനോ റിസോഴ്‌സ് വായിക്കാനോ മറ്റൊരു MCP ഫീച്ചർ `Authorization` വിളിക്കാനോ കഴിയുന്നതിന് മുമ്പ് authentication ലെയർ ഈ ഹെഡർ
പരിശോധിക്കുന്നു. Python SDK
ഈ ലെയർ നൽകുന്നു; TypeScript ഉദാഹരണം സ്വന്തമായി ഒരു ലോക്കൽ ടോക്കൺ പരിശോധന നടത്തുന്നു.

**Python**

SDK authentication ലെയർ നൽകുന്നു. സെർവർ പ്രവർത്തിക്കുമ്പോൾ,
ഈ ഹെഡർ ഒഴിവാക്കിയ ഒരു അഭ്യർത്ഥന `Authorization` പരിശോധിക്കുക:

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

ക്ലയന്റ് authentication പരാജയപ്പെടുന്നതിനാൽ ഇവിടെ 401 unauthorized സന്ദേശം അയയ്ക്കുന്നു.

അസാധുവായ ക്രെഡൻഷ്യലിനും 401 Unauthorized ലഭിക്കണം. അനുമതിയില്ലാത്ത സാധുവായ ക്രെഡൻഷ്യലിന്
403 Forbidden ലഭിച്ചേക്കാം. SDK വെരിഫയർ കോൺഫിഗർ ചെയ്യുക:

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

പരിഹാരത്തിലെ `JWTVerifier` നടപ്പാക്കൽ, ഇഷ്യൂവറുടെ JWKS ഉപയോഗിച്ച് ഇഷ്യൂവർ,
ഓഡിയൻസ്, സിഗ്നേച്ചർ, കാലാവധി, ആവശ്യമായ ക്ലെയിമുകൾ എന്നിവ സാധൂകരിക്കുന്നു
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

ക്രെഡൻഷ്യലുകൾ സോഴ്‌സ് കോഡിൽ ഉൾപ്പെടുത്തരുത്; വിശ്വസനീയമായ ഡിപ്ലോയ്‌മെന്റ് കോൺഫിഗറേഷനിലൂടെ
വിശ്വസനീയ ഇഷ്യൂവറെയും അതിന്റെ കീകളെയും കോൺഫിഗർ ചെയ്യുക.

**TypeScript**

മുകളിലെ Node HTTP സെർവർ അഭ്യർത്ഥനകൾ കൈമാറുന്നതിന് മുമ്പ് ക്രെഡൻഷ്യലുകൾ പരിശോധിക്കുന്നു.

നമ്മൾ ചെയ്യേണ്ടത്:

- കൈമാറിയ ക്രെഡൻഷ്യൽ ഈ പ്രോപ്പർട്ടിയിൽ പരിശോധിക്കാൻ അഭ്യർത്ഥന വേരിയബിളുമായി `Authorization` ഇടപെടുക.
- ക്രെഡൻഷ്യൽ സാധൂകരിക്കുക; സാധുവാണെങ്കിൽ അഭ്യർത്ഥന തുടരാനും ക്ലയന്റിന്റെ MCP അഭ്യർത്ഥന ഉദ്ദേശിച്ച കാര്യം ചെയ്യാനും അനുവദിക്കുക (ഉദാഹരണത്തിന് ടൂളുകൾ ലിസ്റ്റ് ചെയ്യുക, റിസോഴ്‌സ് വായിക്കുക അല്ലെങ്കിൽ MCP-യുമായി ബന്ധപ്പെട്ട മറ്റെന്തെങ്കിലും ചെയ്യുക).

ആദ്യം, സ്റ്റാർട്ടപ്പിൽ സെർവർ വശത്ത് ഒരു പഠന ടോക്കൺ നിർബന്ധമാക്കുക:

```typescript
const token = process.env.MCP_TOKEN;
if (!token) throw new Error("Set MCP_TOKEN before starting the server");
```

അടുത്തതായി, അഭ്യർത്ഥനയുടെ ക്രെഡൻഷ്യൽ താരതമ്യം ചെയ്ത് ഇല്ലാത്തതോ അസാധുവായതോ ആയ ക്രെഡൻഷ്യൽ നിരസിക്കുക:

```typescript
const supplied = Buffer.from(req.headers.authorization ?? "");
if (supplied.length !== expected.length || !timingSafeEqual(supplied, expected)) {
  res.writeHead(401, { "WWW-Authenticate": 'Bearer realm="local-mcp-lesson"' }).end("Unauthorized");
  return;
}
```

അസാധുവായ ക്രെഡൻഷ്യലിന് 401 ലഭിക്കും. ഒരു പ്രവർത്തനത്തിന് മതിയായ അനുമതിയില്ലാത്ത സാധുവായ ക്രെഡൻഷ്യലിന് 403 ലഭിക്കും.

സ്വീകരിച്ച അഭ്യർത്ഥന MCP ഹാൻഡ്‌ലറിലേക്ക് പോകുന്നു:

```typescript
// Only authenticated requests reach this adapter.
await handler(req, res);
```

ക്ലയന്റ് അയയ്ക്കുമെന്ന് പ്രതീക്ഷിക്കുന്ന ക്രെഡൻഷ്യൽ പരിശോധിക്കാൻ ഒരു മിഡിൽവെയർ സ്വീകരിക്കുന്ന വിധത്തിൽ വെബ് സെർവർ സജ്ജീകരിച്ചു. ക്ലയന്റിന്റെ കാര്യത്തിലോ?

### -3- ഹെഡറിലൂടെ ക്രെഡൻഷ്യൽ സഹിതം വെബ് അഭ്യർത്ഥന അയയ്ക്കുക

ക്ലയന്റ് ഹെഡറിലൂടെ ക്രെഡൻഷ്യൽ കൈമാറുന്നുവെന്ന് ഉറപ്പാക്കണം. ഇതിനായി ഒരു MCP ക്ലയന്റ് ഉപയോഗിക്കുന്നതിനാൽ, അത് എങ്ങനെ ചെയ്യാമെന്ന് കണ്ടെത്തണം.

**Python**

ക്ലയന്റിനായി, നമ്മുടെ ക്രെഡൻഷ്യൽ അടങ്ങിയ ഒരു ഹെഡർ ഇങ്ങനെ കൈമാറണം:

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

HTTP ക്ലയന്റിന്റെ `headers` പ്രോപ്പർട്ടി ഇങ്ങനെ പൂരിപ്പിക്കുന്നത് ശ്രദ്ധിക്കുക `headers={"Authorization": f"Bearer {token}"}`. Python SDK 2.x-ൽ, ഹെഡറുകൾ, ടൈംഔട്ടുകൾ, auth എന്നിവ കോൺഫിഗർ ചെയ്യുന്നത് `httpx2.AsyncClient` എന്നതിലേക്ക് നിങ്ങൾ കൈമാറുന്ന ഒബ്ജക്റ്റിലാണ് `streamable_http_client`.

**TypeScript**

രണ്ട് ഘട്ടങ്ങളിലൂടെ ഇത് പരിഹരിക്കാം:

1. നമ്മുടെ ക്രെഡൻഷ്യൽ ഉപയോഗിച്ച് ഒരു കോൺഫിഗറേഷൻ ഒബ്ജക്റ്റ് പൂരിപ്പിക്കുക.
2. കോൺഫിഗറേഷൻ ഒബ്ജക്റ്റ് ട്രാൻസ്‌പോർട്ടിലേക്ക് കൈമാറുക.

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

മുകളിൽ കാണുന്നതുപോലെ, നമ്മൾ ഒരു `options` ഒബ്ജക്റ്റ് സൃഷ്ടിച്ച് ഹെഡറുകൾ അതിന്റെ `requestInit` പ്രോപ്പർട്ടിയിൽ ഉൾപ്പെടുത്തേണ്ടിവന്നു.

പ്രധാനം: ഇവിടെ നിന്ന് ഇത് എങ്ങനെ മെച്ചപ്പെടുത്താം? നിലവിലെ നടപ്പാക്കലിന് ചില പ്രശ്നങ്ങളുണ്ട്. ഒന്നാമതായി, കുറഞ്ഞത് HTTPS എങ്കിലും ഇല്ലാതെ ഇങ്ങനെ ക്രെഡൻഷ്യൽ കൈമാറുന്നത് അപകടകരമാണ്. അങ്ങനെയാണെങ്കിലും ക്രെഡൻഷ്യൽ മോഷ്ടിക്കപ്പെടാം; അതിനാൽ ടോക്കൺ എളുപ്പത്തിൽ അസാധുവാക്കാനും അത് ലോകത്തിന്റെ ഏത് ഭാഗത്തുനിന്നാണ് വരുന്നത്, അഭ്യർത്ഥനകൾ അമിതമായി ആവർത്തിക്കുന്നുണ്ടോ (ബോട്ട് പോലുള്ള പെരുമാറ്റം)തുടങ്ങിയ അധിക പരിശോധനകൾ നടത്താനും കഴിയുന്ന ഒരു സിസ്റ്റം ആവശ്യമാണ്. ചുരുക്കത്തിൽ, പരിഗണിക്കേണ്ട നിരവധി കാര്യങ്ങളുണ്ട്. 

ഈ ലോക്കൽ ഉദാഹരണം പഠനത്തിനുള്ള ഒരു തുടക്കമാണ്; പ്രൊഡക്ഷനുള്ള
authentication രൂപകൽപ്പനയല്ല. അടുത്തതായി, JSON Web Token (JWT) ഫോർമാറ്റും
ടോക്കൺ അധിഷ്ഠിത രൂപകൽപ്പനയ്ക്ക് ആവശ്യമായ അധിക പരിശോധനകളും പരിശോധിക്കാം.

## JSON Web Tokens, JWT

ഒരു JWT-യിൽ ക്ലെയിമുകൾ അടങ്ങിയിരിക്കുന്നു; സ്വീകർത്താവിന് അതിന്റെ സമഗ്രത പരിശോധിക്കാൻ കഴിയുന്നവിധം
അത് പലപ്പോഴും സൈൻ ചെയ്തിരിക്കും. ഒരു JWT മാത്രം വിളിക്കുന്നയാളെ പ്രാമാണീകരിക്കുകയോ സുരക്ഷിതമായ
authorization ഉറപ്പാക്കുകയോ ചെയ്യുന്നില്ല:

- **ഉപയോഗിക്കുന്നതിന് മുമ്പ് സാധൂകരിക്കുക.** സിഗ്നേച്ചർ, അനുവദനീയമായ അൽഗോരിതം, ഇഷ്യൂവർ,
  ഓഡിയൻസ്, കാലാവധി, നിങ്ങളുടെ നയം ആവശ്യപ്പെടുന്ന മറ്റെല്ലാ ക്ലെയിമുകളും പരിശോധിക്കുക. ടോക്കൺ ഡീകോഡ് ചെയ്യുന്നത്
  സാധൂകരണമല്ല.
- **ആക്‌സസ് പരിമിതപ്പെടുത്തുക.** ഓരോ പ്രവർത്തനത്തിനും സ്കോപ്പുകളോ റോളുകളോ പരിശോധിക്കുക. ക്ലെയിമുകൾ
  സ്വയമേവ അനുമതികൾ നടപ്പാക്കുന്നില്ല; സൈൻ ചെയ്ത പേലോഡ്
  എൻക്രിപ്റ്റ് ചെയ്തിരിക്കണമെന്നുമില്ല.
- **ക്രെഡൻഷ്യലുകൾ സംരക്ഷിക്കുക.** ലോക്കൽ ലൂപ്പ്ബാക്കിന് പുറത്ത് HTTPS ഉപയോഗിക്കുക, ടോക്കണുകൾ പങ്കിടുന്നത്
  ഒഴിവാക്കുക, ആപ്ലിക്കേഷന് അനുയോജ്യമായ ഹ്രസ്വ കാലാവധി ഉപയോഗിക്കുക.
- **അസാധുവാക്കൽ ആസൂത്രണം ചെയ്യുക.** സ്വയംപര്യാപ്തമായ ഒരു ടോക്കൺ സ്വയമേവ
  അസാധുവാക്കലോ ഇൻട്രോസ്‌പെക്ഷനോ നൽകുന്നില്ല. ഇവയ്ക്ക് ഐഡന്റിറ്റി സിസ്റ്റത്തിന്റെയും
  റിസോഴ്‌സ് സെർവറിന്റെയും പിന്തുണ ആവശ്യമാണ്.

OAuth, OpenID Connect പ്രവാഹങ്ങളുടെ ഭാഗമായി ഐഡന്റിറ്റി പ്രൊവൈഡർമാർക്ക്
ടോക്കണുകൾ നൽകാനാകും. ഈ ലോക്കൽ പരിശീലനം ടോക്കൺ പ്രവർത്തനരീതിയാണ് കാണിക്കുന്നത്, സമ്പൂർണ OAuth പ്രവാഹമല്ല.

## JWT സാധൂകരണം പരിശോധിക്കാം

മൊത്തത്തിൽ നാം വരുത്തേണ്ട മാറ്റങ്ങൾ ഇവയാണ്:

- **ഒരു JWT ടോക്കൺ സൃഷ്ടിക്കാൻ പഠിക്കുക** കൂടാതെ അത് ക്ലയന്റിൽ നിന്ന് സെർവറിലേക്ക് അയയ്ക്കാൻ തയ്യാറാക്കുക.
- **ഒരു JWT ടോക്കൺ സാധൂകരിക്കുക**, സാധുവാണെങ്കിൽ ക്ലയന്റിന് നമ്മുടെ റിസോഴ്‌സുകൾ നൽകുക.
- **സുരക്ഷിതമായ ടോക്കൺ സംഭരണം**. ഈ ടോക്കൺ എങ്ങനെ സംഭരിക്കാം.
- **റൂട്ടുകൾ സംരക്ഷിക്കുക**. നമ്മൾ റൂട്ടുകൾ സംരക്ഷിക്കണം; ഇവിടെ റൂട്ടുകളും നിർദ്ദിഷ്ട MCP ഫീച്ചറുകളും സംരക്ഷിക്കേണ്ടതുണ്ട്.
- **ടോക്കൺ പുതുക്കൽ പരിഗണിക്കുക**. ഒരു പ്രൊഡക്ഷൻ ഐഡന്റിറ്റി സിസ്റ്റം റിഫ്രഷ് ടോക്കണുകൾ നൽകുകയും
  റൊട്ടേറ്റ് ചെയ്യുകയും ചെയ്തേക്കാം; ഈ ലോക്കൽ പരിശീലനം ആ പ്രവാഹം നടപ്പാക്കുന്നില്ല.

### -1- ഒരു JWT ടോക്കൺ സൃഷ്ടിക്കുക

ആദ്യം, ഒരു JWT ടോക്കണിൽ താഴെപ്പറയുന്ന ഭാഗങ്ങളുണ്ട്:

- **ഹെഡർ**, ഉപയോഗിച്ച അൽഗോരിതവും ടോക്കൺ തരവും.
- **പേലോഡ്**, sub പോലുള്ള ക്ലെയിമുകൾ (ടോക്കൺ പ്രതിനിധീകരിക്കുന്ന ഉപയോക്താവ് അല്ലെങ്കിൽ എന്റിറ്റി. ഒരു auth സാഹചര്യത്തിൽ ഇത് സാധാരണയായി userid ആണ്), exp (അത് കാലഹരണപ്പെടുന്ന സമയം) role (റോൾ)
- **സിഗ്നേച്ചർ**, ഒരു സീക്രട്ട് അല്ലെങ്കിൽ സ്വകാര്യ കീ ഉപയോഗിച്ച് സൈൻ ചെയ്തത്.

ഇതിനായി ഹെഡർ, പേലോഡ്, എൻകോഡ് ചെയ്ത ടോക്കൺ എന്നിവ സൃഷ്ടിക്കണം.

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

മുകളിലെ കോഡിൽ നമ്മൾ:

- RS256-ഉം സൃഷ്ടിച്ച RSA സ്വകാര്യ കീയും ഉപയോഗിച്ച് ഒരു ടോക്കൺ സൈൻ ചെയ്തു.
- ഇഷ്യൂവർ, ഓഡിയൻസ്, സബ്ജക്റ്റ്, ക്ലയന്റ് ID, സ്കോപ്പ്, നൽകിയ സമയം, കാലാവധി
  എന്നീ ക്ലെയിമുകൾ ചേർത്തശേഷം അനുബന്ധ പബ്ലിക് കീ ഉപയോഗിച്ച് ടോക്കൺ പരിശോധിച്ചു.

**TypeScript**

JWT ടോക്കൺ സൃഷ്ടിക്കാൻ സഹായിക്കുന്ന ചില ഡിപെൻഡൻസികൾ ഇവിടെ ആവശ്യമാണ്.
സജ്ജീകരണത്തിനായി [TypeScript പരിഹാര ഗൈഡ്](./solution/typescript/README.md) പിന്തുടരുക.
അതിന്റെ ജനറേറ്റർ ടോക്കൺ പ്രിന്റ് ചെയ്യാതെയും `.env.token` ഈ ഫയൽ പരിഷ്കരിക്കാതെയും
ഇത് മാറ്റിസ്ഥാപിക്കുന്നു: `.env`. ടോക്കൺ പങ്കിടുകയോ ഫയൽ കമ്മിറ്റ് ചെയ്യുകയോ അരുത്.
POSIX സിസ്റ്റങ്ങളിൽ, ജനറേറ്റർ എഴുതുന്നതിന് മുമ്പ് പുതിയതും നിലവിലുള്ളതുമായ ടോക്കൺ ഫയലുകളിലേക്കുള്ള ആക്‌സസ്
ഉടമയ്ക്ക് മാത്രമായി പരിമിതപ്പെടുത്തുന്നു. Windows-ൽ ഫയലിന്റെ ACL സ്വയം പരിമിതപ്പെടുത്തുക;
POSIX മോഡ് ബിറ്റുകൾ Windows ACL പരിരക്ഷ നൽകുന്നില്ല.

ഡിപെൻഡൻസികൾ

```sh

npm install jsonwebtoken
npm install --save-dev @types/jsonwebtoken
```

ഇപ്പോൾ അത് സജ്ജമായതിനാൽ, ഹെഡറും പേലോഡും സൃഷ്ടിച്ച് അവയിലൂടെ എൻകോഡ് ചെയ്ത ടോക്കൺ ഉണ്ടാക്കാം.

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

ഈ ടോക്കൺ:

HS256 ഉപയോഗിച്ച് സൈൻ ചെയ്തിരിക്കുന്നു
1 മണിക്കൂർ സാധുവാണ്
sub, name, admin, iat, exp തുടങ്ങിയ ക്ലെയിമുകൾ ഉൾക്കൊള്ളുന്നു.

### -2- ഒരു ടോക്കൺ സാധൂകരിക്കുക

ടോക്കൺ സാധൂകരിക്കുകയും വേണം. ക്ലയന്റ് അയയ്ക്കുന്നത് യഥാർത്ഥത്തിൽ സാധുവാണെന്ന് ഉറപ്പാക്കാൻ സെർവറിൽ ഇത് ചെയ്യണം. ഘടന മുതൽ സാധുത വരെ നിരവധി പരിശോധനകൾ നടത്തണം. ഉപയോക്താവ് നിങ്ങളുടെ സിസ്റ്റത്തിലുണ്ടോ എന്നതുപോലുള്ള അധിക പരിശോധനകളും ചേർക്കാൻ ശുപാർശ ചെയ്യുന്നു.

ഒരു ടോക്കൺ സാധൂകരിക്കാൻ, അത് വായിക്കാനായി ഡീകോഡ് ചെയ്തശേഷം അതിന്റെ സാധുത പരിശോധിച്ചു തുടങ്ങണം:

**Python**

```python
# After defining demonstrate() from the JWT lab:
claims = demonstrate()
print(claims)
```

ഈ `demonstrate` ഫംഗ്ഷൻ പബ്ലിക് കീ ഉപയോഗിച്ച് സിഗ്നേച്ചർ പരിശോധിക്കുകയും
കോൺഫിഗർ ചെയ്ത ക്ലെയിമുകൾ പരിശോധിക്കുകയും ചെയ്യുന്നു. സാധൂകരണം പരാജയപ്പെട്ടാൽ ഒരു എക്സെപ്ഷൻ ഉണ്ടാകും.

**TypeScript**

ഇവിടെ നമ്മൾ `jwt.verify` വിളിച്ച് ടോക്കണിന്റെ ഡീകോഡ് ചെയ്ത രൂപം നേടണം; അത് കൂടുതൽ വിശകലനം ചെയ്യാം. ഈ കോൾ പരാജയപ്പെട്ടാൽ ടോക്കണിന്റെ ഘടന തെറ്റാണ് അല്ലെങ്കിൽ അത് ഇനി സാധുവല്ല എന്നാണ് അർത്ഥം. 

```typescript
const claims = verifyToken(token);
if (!claims) throw new Error("Invalid or expired token");
```

കുറിപ്പ്: മുമ്പ് സൂചിപ്പിച്ചതുപോലെ, ഈ ടോക്കൺ നമ്മുടെ സിസ്റ്റത്തിലെ ഒരു ഉപയോക്താവിനെ സൂചിപ്പിക്കുന്നുവെന്നും അവകാശപ്പെടുന്ന അവകാശങ്ങൾ ഉപയോക്താവിന് ഉണ്ടെന്നും ഉറപ്പാക്കാൻ അധിക പരിശോധനകൾ നടത്തണം.

അടുത്തതായി, RBAC എന്നും അറിയപ്പെടുന്ന റോൾ അധിഷ്ഠിത ആക്‌സസ് നിയന്ത്രണം പരിശോധിക്കാം.

## റോൾ അധിഷ്ഠിത ആക്‌സസ് നിയന്ത്രണം ചേർക്കുക

വ്യത്യസ്ത റോളുകൾക്ക് വ്യത്യസ്ത അനുമതികളുണ്ടെന്ന് വ്യക്തമാക്കുകയാണ് ലക്ഷ്യം. ഉദാഹരണത്തിന്, ഒരു അഡ്മിന് എല്ലാം ചെയ്യാമെന്നും സാധാരണ ഉപയോക്താവിന് വായന/എഴുത്ത് എന്നിവ ചെയ്യാമെന്നും ഒരു ഗസ്റ്റിന് വായിക്കാൻ മാത്രമേ കഴിയൂ എന്നും കരുതാം. അതിനാൽ, സാധ്യമായ ചില അനുമതി നിലകൾ ഇവയാണ്:

- Admin.Write 
- User.Read
- Guest.Read

റോളുകളും OAuth സ്കോപ്പുകളും ഒന്നല്ല: ഒരു ഐഡന്റിറ്റി സിസ്റ്റം റോളുകളെ
സ്കോപ്പുകളിലേക്ക് മാപ്പ് ചെയ്തേക്കാം, എന്നാൽ താഴെയുള്ള ഉദാഹരണങ്ങൾ ആ മാപ്പിങ് നടപ്പാക്കുന്നതിനു പകരം
സ്കോപ്പുകളാണ് പരിശോധിക്കുന്നത്. മുഴുവൻ എൻഡ്‌പോയിന്റിനുമുള്ള പരിശോധന എല്ലാ അഭ്യർത്ഥനകൾക്കും ബാധകമാണ്; കൂടുതൽ സൂക്ഷ്മമായ
authorization ഓരോ പ്രവർത്തനത്തിനും പ്രത്യേകം നടപ്പാക്കണം.

**Python**

മുമ്പത്തെ [വെരിഫയർ കോൺഫിഗറേഷൻ](#-2--implement-a-middleware-for-the-server)
മുഴുവൻ എൻഡ്‌പോയിന്റിനും ഉപയോഗിക്കുന്നത് `required_scopes=["Admin.Write"]` ആണ്. മറ്റൊരു സ്കോപ്പ് നിർബന്ധമാക്കാൻ ഈ
ക്രമീകരണം മാറ്റുക. ഇത് ഓരോ ടൂളിനുമുള്ള അനുമതി പരിശോധനയല്ല.

Host, Origin സാധൂകരണത്തോടെ സെർവർ ലോക്കലായി പ്രവർത്തിപ്പിക്കുക:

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

ഈ Node HTTP ഹാൻഡ്‌ലർ ഓരോ അഭ്യർത്ഥനയും കൈമാറുന്നതിന് മുമ്പ് ടോക്കൺ പരിശോധിക്കുന്നു.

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

ഹാൻഡ്‌ലർ ഉപയോഗിക്കുന്നത് `verifyToken`, തുടർന്ന് ഹാർഡ്‌കോഡ് ചെയ്ത ചെറിയ teaching-user
പട്ടികയും `User.Read` സ്കോപ്പും പരിശോധിക്കുന്നു. യഥാർത്ഥ ആപ്ലിക്കേഷന് വിശ്വസനീയമായ തിരിച്ചറിയൽ
ഡാറ്റയും ഓരോ പ്രവർത്തനത്തിനും അനുയോജ്യമായ അംഗീകാര നിയമങ്ങളും ആവശ്യമാണ്.

ക്ലയന്റ് ജനറേറ്റ് ചെയ്ത JWT പ്രാദേശിക ഹാൻഡ്‌ലറിലേക്ക് അയയ്ക്കുന്നു:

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

അടുത്തതായി, ഒരു നിർദ്ദിഷ്ട MCP ടൂളിനുള്ള അംഗീകാരം പരിശോധിക്കുക.

### -3- MCP-യിൽ RBAC ചേർക്കുക

ടൂൾ, റിസോഴ്‌സ്, അല്ലെങ്കിൽ പ്രോംപ്റ്റ് അനുസരിച്ച് അംഗീകാരവും വ്യത്യാസപ്പെടേണ്ടിവന്നേക്കാം. ഈ
ഉദാഹരണം ഒരു റോൾ നേരിട്ട് പരിശോധിക്കുന്നതിനുപകരം ടോക്കൺ സ്കോപ്പാണ് പരിശോധിക്കുന്നത്. റോൾ-അടിസ്ഥാനത്തിലുള്ള സിസ്റ്റത്തിന്
റോളുകളിൽ നിന്ന് അനുമതികളിലേക്കുള്ള വിശ്വസനീയമായ മാപ്പിങ്ങും ആവശ്യമാണ്. Python SDK,
പരിശോധിച്ച ആക്സസ് ടോക്കൺ ഒരു ടൂൾ ഹാൻഡ്‌ലറിൽ ലഭ്യമാക്കുന്നു:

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

മുകളിലെ TypeScript ഹാൻഡ്‌ലർ പരിശോധിക്കുന്നത് `User.Read` മുഴുവൻ എൻഡ്‌പോയിന്റിനുള്ള
അംഗീകാരമാണ്; ഓരോ ടൂളിനുമുള്ള അംഗീകാരം ഇത് നടപ്പാക്കുന്നില്ല. ഏതെങ്കിലും പ്രത്യേകാവകാശമുള്ള പ്രവർത്തനം
നടത്തുന്നതിന് മുമ്പ് അഭ്യർത്ഥനയ്ക്കനുസരിച്ചുള്ള പരിശോധന ചേർക്കുക; ആ എൻഡ്‌പോയിന്റ് പരിശോധനയിൽ മാത്രം
ആശ്രയിക്കരുത്.

### സംഗ്രഹം

താഴെയുള്ള അസൈൻമെന്റുകളിൽ ഓതന്റിക്കേഷൻ, സ്കോപ്പ് പരിശോധനകൾ പ്രയോഗിച്ചുനോക്കുക.

## അസൈൻമെന്റ് 1: ഒരു ബെയറർ ക്രെഡൻഷ്യൽ ഉപയോഗിച്ച് MCP സെർവറും ക്ലയന്റും നിർമ്മിക്കുക

ഹെഡറുകളിലൂടെ ക്രെഡൻഷ്യലുകൾ അയയ്ക്കുന്നതിനെക്കുറിച്ച് നിങ്ങൾ പഠിച്ചതാണ് ഇവിടെ പ്രയോഗിക്കുക.

## പരിഹാരം 1

[പരിഹാരം 1](./code/README.md)

## അസൈൻമെന്റ് 2: അസൈൻമെന്റ് 1-ലെ പരിഹാരം JWT ഉപയോഗിക്കുന്നതിന് നവീകരിക്കുക

ആദ്യ പരിഹാരം എടുത്ത് ഇത്തവണ അത് മെച്ചപ്പെടുത്താം. 

പ്രാദേശിക സ്ഥിര ബെയറർ ക്രെഡൻഷ്യലിന് പകരം JWT അഭ്യാസം ഉപയോഗിക്കുക.

## പരിഹാരം 2

[പരിഹാരം 2](./solution/README.md)

## വെല്ലുവിളി

"MCP-യിൽ RBAC ചേർക്കുക" എന്നതിലുള്ളതുപോലെ ഓരോ ടൂളിനുമുള്ള സ്കോപ്പ് പരിശോധനകൾ ചേർക്കുക. റോൾ-അടിസ്ഥാനത്തിലുള്ള
ആക്സസ് നിയന്ത്രണത്തിനായി, റോളുകളിൽ നിന്ന് അനുമതികളിലേക്കുള്ള വിശ്വസനീയമായ മാപ്പിങ്ങും നിർവചിച്ച് നടപ്പാക്കുക.

## സംഗ്രഹം

ഈ പാഠം ഓതന്റിക്കേഷൻ, ഓതറൈസേഷൻ, JSON Web Tokens ((JWTs)),
എന്നിവയും റോൾ-അടിസ്ഥാനത്തിലുള്ള ആക്സസ് നിയന്ത്രണവും ((RBAC))പരിചയപ്പെടുത്തുന്നു. പ്രാദേശിക ഉദാഹരണങ്ങൾ പഠനോപകരണങ്ങളാണ്;
ഉൽപ്പാദന പരിതസ്ഥിതിയിലെ ഐഡന്റിറ്റി, ഓതറൈസേഷൻ നിയന്ത്രണങ്ങൾക്ക് പകരമല്ല.

കസ്റ്റം JWT-കൾ ഉപയോഗിച്ച് നാം ശക്തമായ അടിത്തറ പണിതിട്ടുണ്ട്. എന്നാൽ വികസിപ്പിക്കുമ്പോൾ, നിലവാരങ്ങളെ അടിസ്ഥാനമാക്കിയുള്ള ഐഡന്റിറ്റി മാതൃകയിലേക്ക് നീങ്ങുകയാണ്. Entra അല്ലെങ്കിൽ Keycloak പോലുള്ള ഒരു IdP സ്വീകരിക്കുന്നത് ടോക്കൺ നൽകൽ, സാധൂകരണം, ലൈഫ്‌സൈക്കിൾ മാനേജ്മെന്റ് എന്നിവ വിശ്വസനീയമായ ഒരു പ്ലാറ്റ്‌ഫോമിന് കൈമാറാൻ സഹായിക്കുന്നു — അതുവഴി ആപ്പ് ലോജിക്കിലും ഉപയോക്തൃ അനുഭവത്തിലും ശ്രദ്ധ കേന്ദ്രീകരിക്കാം.

അതിനായി, ഞങ്ങൾക്ക് കൂടുതൽ [വിപുലമായ Entra അധ്യായമുണ്ട്](../../05-AdvancedTopics/mcp-security-entra/README.md)

## നിങ്ങളുടെ അറിവ് പരിശോധിക്കുക

1. ഓതന്റിക്കേഷനും ഓതറൈസേഷനും തമ്മിലുള്ള വ്യത്യാസം എന്താണ്?
2. ഒരു ടോക്കൺ കൈവശമുണ്ടെന്നതുകൊണ്ട് വിളിക്കുന്നയാൾക്ക് എല്ലാ ടൂളുകളും ഉപയോഗിക്കാമെന്നാണോ?

ഓതന്റിക്കേഷൻ വിളിക്കുന്നയാൾ ആരാണെന്ന് സ്ഥാപിക്കുന്നു. ഓതറൈസേഷൻ തീരുമാനിക്കുന്നത്
ആ വിളിക്കുന്നയാൾക്ക് എന്തുചെയ്യാനാകുമെന്നാണ്. ഓരോ ടൂളിനും ഓതറൈസേഷൻ പരിശോധിക്കുക; ടോക്കൺ മാത്രം
എല്ലാ പ്രവർത്തനങ്ങളിലേക്കും പ്രവേശനം നൽകുന്നില്ല.

## അടുത്തത് എന്ത്

- അടുത്തത്: [MCP-യ്ക്കുള്ള OAuth](../../05-AdvancedTopics/mcp-oauth2-demo/README.md),
  തുടർന്ന് [Microsoft Entra സുരക്ഷ](../../05-AdvancedTopics/mcp-security-entra/README.md).
- ഐച്ഛികം: [മറ്റ് MCP ഹോസ്റ്റുകൾ സജ്ജമാക്കുക](../12-mcp-hosts/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**അറിയിപ്പ്**:
ഈ രേഖ AI പരിഭാഷാ സേവനം [Co-op Translator](https://github.com/Azure/co-op-translator) ഉപയോഗിച്ച് പരിഭാഷപ്പെടുത്തിയതാണ്. ഞങ്ങൾ കൃത്യതയ്ക്കായി ശ്രമിക്കുന്നുവെങ്കിലും, ഓട്ടോമേറ്റഡ് പരിഭാഷകളിൽ പിഴവുകൾ അല്ലെങ്കിൽ തെറ്റായ വിവരങ്ങൾ ഉണ്ടാകാൻ സാധ്യതയുണ്ട്. അതിന്റെ സ്വാഭാവിക ഭാഷയിലുള്ള അസൽ രേഖയാണ് പ്രാമാണികമായ ഉറവിടമായി പരിഗണിക്കേണ്ടത്. നിർണായകമായ വിവരങ്ങൾക്ക്, പ്രൊഫഷണൽ മനുഷ്യ പരിഭാഷ ശുപാർശ ചെയ്യുന്നു. ഈ പരിഭാഷ ഉപയോഗിച്ച് ഉണ്ടാകുന്ന തെറ്റിദ്ധാരണകൾ അല്ലെങ്കിൽ തെറ്റായ വ്യാഖ്യാനങ്ങൾക്കായി ഞങ്ങൾ ഉത്തരവാദികളല്ല.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->