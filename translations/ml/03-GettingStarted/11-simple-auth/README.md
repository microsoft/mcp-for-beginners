# ലളിതമായ ഓതന്റിക്കേഷൻ

ഈ പാഠം ലക്ഷ്യമിടുന്നത് [MCP സ്പെസിഫിക്കേഷൻ 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**നില:** ഇന്റർമീഡിയറ്റ്. **ആസൂത്രണത്തിനുള്ള സമയക്കണക്ക്:** സജ്ജീകരണം ഒഴികെ 60–120 മിനിറ്റ്.
**മുൻവ്യവസ്ഥ:** [MCP സുരക്ഷ](../../02-Security/README.md) കൂടാതെ പ്രവർത്തിക്കുന്ന ഒരു
ലോക്കൽ MCP സെർവർ.

**പഠനപാത:** [മുമ്പത്തേത്: MCP സുരക്ഷ](../../02-Security/README.md) |
[അടുത്തത്: MCP-ക്കുള്ള OAuth](../../05-AdvancedTopics/mcp-oauth2-demo/README.md).

OAuth പാഠത്തിന് മുമ്പായി ഈ പാഠം ക്രെഡൻഷ്യലുകളും ടോക്കൺ പരിശോധനയും
പരിചയപ്പെടുത്തുന്നു. ഒരു ഓതറൈസേഷൻ സെർവർ ആക്സസ് ടോക്കണുകൾ നൽകുന്നു; MCP സെർവർ ഒരു
റിസോഴ്സ് സെർവറാണ്; അത് ആക്സസ് അനുവദിക്കുന്നതിന് മുമ്പ് ടോക്കണുകൾ പരിശോധിക്കുന്നു. Python ഉദാഹരണത്തിന്
ഒരു ബാഹ്യ ഇഷ്യൂവർ ആവശ്യമാണ്. TypeScript ഉദാഹരണങ്ങൾ പഠനത്തിനുള്ള ലോക്കൽ
ക്രെഡൻഷ്യലുകളാണ് ഉപയോഗിക്കുന്നത്; അവ സമ്പൂർണ OAuth ഇംപ്ലിമെന്റേഷനല്ല.

## Auth എന്നതുകൊണ്ട് എന്താണ് അർത്ഥമാക്കുന്നത്?

ഓതന്റിക്കേഷൻ, ഓതറൈസേഷൻ എന്നിവയുടെ ചുരുക്കപ്പേരാണ് Auth. നമുക്ക് രണ്ട് കാര്യങ്ങൾ ചെയ്യേണ്ടതുണ്ട്:

- **ഓതന്റിക്കേഷൻ** വിളിക്കുന്നയാളുടെ ഐഡന്റിറ്റി സ്ഥാപിക്കുന്നു.
- **ഓതറൈസേഷൻ**, ഒരു ഉപയോക്താവിന് ആവശ്യപ്പെടുന്ന നിർദ്ദിഷ്ട റിസോഴ്സുകൾ, ഉദാഹരണത്തിന് ഓർഡറുകളോ ഉൽപ്പന്നങ്ങളോ, ആക്സസ് ചെയ്യാൻ അനുമതിയുണ്ടോ എന്ന് കണ്ടെത്തുന്ന പ്രക്രിയയാണ്. ഉള്ളടക്കം വായിക്കാമെങ്കിലും ഇല്ലാതാക്കാൻ പാടില്ലേ എന്ന് കണ്ടെത്തുന്നതും മറ്റൊരു ഉദാഹരണമാണ്.

## ക്രെഡൻഷ്യലുകൾ: സിസ്റ്റത്തോട് നമ്മൾ ആരാണെന്ന് എങ്ങനെ അറിയിക്കുന്നു

ഒരു ക്ലയന്റ് സെർവറിന് ഒരു ക്രെഡൻഷ്യൽ നൽകുന്നു. പാസ്‌വേഡ്, API
കീ, ആക്സസ് ടോക്കൺ എന്നിവ ഉദാഹരണങ്ങളാണ്. ഒരു API കീ അല്ലെങ്കിൽ ബെയറർ ടോക്കൺ നിർബന്ധമായും
ഒരു പ്രത്യേക വ്യക്തിയെ തിരിച്ചറിയണമെന്നില്ല.

ഇത് ഇനിപ്പറയുന്ന രീതിയിൽ "Authorization" എന്ന ഹെഡർ വഴി അയയ്ക്കുന്നു:

```http
Authorization: Bearer secret123
```

ഇത് ഒരു ലളിതമായ ഉദാഹരണത്തിലെ ബെയറർ ക്രെഡൻഷ്യലാണ്, HTTP Basic ഓതന്റിക്കേഷനല്ല. Basic മറ്റൊരു ഹെഡർ രൂപമാണ് ഉപയോഗിക്കുന്നത്, `Authorization: Basic <base64(username:password)>`. ഒരു യഥാർത്ഥ ആപ്ലിക്കേഷനിലും ഈ രണ്ട് തരത്തിലുള്ള രഹസ്യങ്ങളും ഹാർഡ്‌കോഡ് ചെയ്യരുത്. മൊത്തത്തിലുള്ള പ്രവർത്തനക്രമം ഇങ്ങനെയാണ്:

ഉപയോക്താവ് ക്ലയന്റിനോട് ഡാറ്റ ആവശ്യപ്പെടുന്നു. ക്ലയന്റ് റിക്വസ്റ്റും അതിന്റെ
ക്രെഡൻഷ്യലും സെർവറിലേക്ക് അയയ്ക്കുന്നു. സെർവർ ഡാറ്റ തിരികെ നൽകുകയോ ക്രെഡൻഷ്യൽ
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

MCP ഹാൻഡ്‌ലർ പ്രവർത്തിക്കുന്നതിന് മുമ്പ് ഒരു ഓതന്റിക്കേഷൻ ലെയർ ക്രെഡൻഷ്യലുകൾ പരിശോധിക്കുന്നു.
ഈ [Python പരിശീലനത്തിൽ](#-2--implement-a-middleware-for-the-server) ഇഷ്യൂവർ നൽകിയ ടോക്കണുകൾ പരിശോധിക്കാനും
ആവശ്യമായ സ്കോപ്പായി `Admin.Write` നിർബന്ധമാക്കാനും SDK കോൺഫിഗർ ചെയ്യുന്നു.
ക്രെഡൻഷ്യലുകളില്ലാത്ത റിക്വസ്റ്റിന് 401 ചലഞ്ച് ലഭിക്കുന്നുണ്ടെന്നും ഇത് പരിശോധിക്കുന്നു.
ഈ [TypeScript ക്ലയന്റ് പരിശീലനം](#-3--send-web-request-with-credential-via-header)
പഠനത്തിനുള്ള ലോക്കൽ സെർവറിലേക്ക് ഒരു ബെയറർ ടോക്കൺ അയയ്ക്കുന്നു.

Python അടിസ്ഥാന സാമ്പിളിന് പകരം `mcp:read` ആവശ്യമാണ്; നിങ്ങൾ പ്രവർത്തിപ്പിക്കുന്ന സെർവറിന് ആവശ്യമായ
സ്കോപ്പുള്ള ഒരു ടോക്കൺ അഭ്യർത്ഥിക്കുക.

ക്രെഡൻഷ്യലുകൾ ഇല്ലാതിരിക്കുകയോ അസാധുവായിരിക്കുകയോ ചെയ്താൽ സെർവർ 401 നൽകി നിരസിക്കുന്നു. സാധുവായ
ക്രെഡൻഷ്യലിന് അനുമതിയില്ലെങ്കിൽ 403 ലഭിച്ചേക്കാം.

## പരിശീലനം: ഓതന്റിക്കേഷൻ നടപ്പിലാക്കുക

നമ്മുടെ അറിവ് ഉപയോഗിച്ച് ഇത് നടപ്പിലാക്കാൻ ശ്രമിക്കാം. ഇതാണ് പദ്ധതി:

സെർവർ

- ഒരു വെബ് സെർവറും MCP ഇൻസ്റ്റൻസും സൃഷ്ടിക്കുക.
- സെർവറിനായി ഒരു മിഡിൽവെയർ നടപ്പിലാക്കുക.

ക്ലയന്റ് 

- ഹെഡർ വഴി ക്രെഡൻഷ്യലോടുകൂടിയ വെബ് റിക്വസ്റ്റ് അയയ്ക്കുക.

### -1- ഒരു വെബ് സെർവറും MCP ഇൻസ്റ്റൻസും സൃഷ്ടിക്കുക

> [!NOTE]
> TypeScript ഉദാഹരണങ്ങൾ മോഡുലാർ SDK 2.4.0 ഉപയോഗിച്ച് ഓതന്റിക്കേറ്റ് ചെയ്ത,
> സ്വയംപര്യാപ്തമായ `2026-07-28` റിക്വസ്റ്റുകൾ നടത്തുന്നു. ഇനിഷ്യലൈസേഷൻ ഹാൻഡ്‌ഷേക്കോ
> പ്രോട്ടോക്കോൾ സെഷൻ ID-യോ ഇല്ല. കാണുക:
> [MCP-യിൽ എന്താണ് മാറിയത്: 2026-07-28 സ്പെസിഫിക്കേഷൻ](../../01-CoreConcepts/mcp-2026-07-28.md).

ആദ്യ ഘട്ടത്തിൽ വെബ് സെർവർ ഇൻസ്റ്റൻസും MCP സെർവറും സൃഷ്ടിക്കേണ്ടതുണ്ട്.

**Python**

Python SDK 2.3.0 ഓതന്റിക്കേഷൻ ഇന്റർഫേസുകൾ ഉപയോഗിച്ച് ഒരു MCP സെർവർ സൃഷ്ടിച്ച്
അതിന്റെ സ്റ്റേറ്റ്‌ലെസ് HTTP ആപ്പ് പ്രവർത്തിപ്പിക്കുക. ഒരു പ്രത്യേക എൻവയോൺമെന്റിൽ
[അടിസ്ഥാന സാമ്പിൾ സജ്ജീകരണമോ](./code/basic/python/README.md) അല്ലെങ്കിൽ
[സൊല്യൂഷൻ സജ്ജീകരണമോ](./solution/python/README.md) പിന്തുടരുക.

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

- വെരിഫയർ, ആവശ്യമായ സ്കോപ്പ്, സംരക്ഷിത റിസോഴ്സ് മെറ്റാഡാറ്റ എന്നിവ കോൺഫിഗർ ചെയ്യുന്നു.
- ഒരു clock ടൂൾ രജിസ്റ്റർ ചെയ്ത് Host, Origin പരിശോധനകളോടെ സെർവർ ലൂപ്പ്ബാക്കിൽ പ്രവർത്തിപ്പിക്കുന്നു.

**TypeScript**

ഇവിടെ നമ്മൾ ഒരു MCP സെർവർ ഇൻസ്റ്റൻസ് സൃഷ്ടിക്കുന്നു.

```typescript
import { createMcpHandler, McpServer } from "@modelcontextprotocol/server";
import { toNodeHandler } from "@modelcontextprotocol/node";
```

ഓരോ റിക്വസ്റ്റിനും പുതിയ സെർവർ നിർമ്മിക്കാൻ `createMcpHandler` ഉപയോഗിക്കുക. ഇതിലേക്ക് കൈമാറുന്നതിന് മുമ്പ് ഓതന്റിക്കേറ്റ് ചെയ്യുക: `toNodeHandler`; സെഷൻ ട്രാൻസ്പോർട്ടുകൾ സൂക്ഷിക്കരുത്:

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

ഹാൻഡ്‌ലർ ആധുനിക ഓരോ റിക്വസ്റ്റിനുമുള്ള HTTP സേവനം നൽകുന്നു. അത് സെഷനുകൾ ഇനിഷ്യലൈസ് ചെയ്യുകയോ സ്വതന്ത്ര GET സ്ട്രീമുകൾ തുറക്കുകയോ ചെയ്യുന്നില്ല.

അടുത്തതായി, MCP റിക്വസ്റ്റുകൾ കൈകാര്യം ചെയ്യുന്നതിന് മുമ്പ് ലഭിക്കുന്ന ക്രെഡൻഷ്യൽ പരിശോധിക്കുക.

### -2- സെർവറിനായി ഒരു മിഡിൽവെയർ നടപ്പിലാക്കുക

ഒരു റിക്വസ്റ്റിന് ടൂളുകൾ ലിസ്റ്റ് ചെയ്യാനോ റിസോഴ്സ് വായിക്കാനോ `Authorization` മറ്റൊരു MCP ഫീച്ചർ വിളിക്കാനോ കഴിയുന്നതിന് മുമ്പ് ഓതന്റിക്കേഷൻ ലെയർ
ഹെഡർ പരിശോധിക്കുന്നു. Python SDK
ഈ ലെയർ നൽകുന്നു; TypeScript ഉദാഹരണം സ്വന്തം ലോക്കൽ ടോക്കൺ പരിശോധന നടത്തുന്നു.

**Python**

SDK ഓതന്റിക്കേഷൻ ലെയർ നൽകുന്നു. സെർവർ പ്രവർത്തിക്കുമ്പോൾ,
ഹെഡർ ഒഴിവാക്കിയ ഒരു `Authorization` റിക്വസ്റ്റ് പരിശോധിക്കുക:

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

ക്ലയന്റ് ഓതന്റിക്കേഷനിൽ പരാജയപ്പെടുന്നതിനാൽ ഇവിടെ നമ്മൾ 401 unauthorized സന്ദേശം അയയ്ക്കുന്നു.

അസാധുവായ ക്രെഡൻഷ്യലിനും 401 Unauthorized തിരികെ ലഭിക്കണം. അനുമതിയില്ലാത്ത സാധുവായ ക്രെഡൻഷ്യലിന്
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

സൊല്യൂഷനിലെ `JWTVerifier` ഇംപ്ലിമെന്റേഷൻ ഇഷ്യൂവറിന്റെ JWKS ഉപയോഗിച്ച് ഇഷ്യൂവർ,
ഓഡിയൻസ്, സിഗ്നേച്ചർ, കാലാവധി, ആവശ്യമായ ക്ലെയിമുകൾ എന്നിവ പരിശോധിക്കുന്നു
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

ക്രെഡൻഷ്യലുകൾ സോഴ്സ് കോഡിൽ ഉൾപ്പെടുത്തരുത്; വിശ്വസനീയമായ ഡിപ്ലോയ്‌മെന്റ് കോൺഫിഗറേഷൻ വഴി
വിശ്വസനീയ ഇഷ്യൂവറിനെയും അതിന്റെ കീകളെയും കോൺഫിഗർ ചെയ്യുക.

**TypeScript**

മുകളിലെ Node HTTP സെർവർ റിക്വസ്റ്റുകൾ കൈമാറുന്നതിന് മുമ്പ് ക്രെഡൻഷ്യലുകൾ പരിശോധിക്കുന്നു.

നമ്മൾ ചെയ്യേണ്ടത്:

- നൽകിയ ക്രെഡൻഷ്യൽ പരിശോധിക്കാൻ റിക്വസ്റ്റ് വേരിയബിളിന്റെ `Authorization` പ്രോപ്പർട്ടിയുമായി ഇടപെടുക.
- ക്രെഡൻഷ്യൽ സാധുവാണോയെന്ന് പരിശോധിക്കുക; സാധുവാണെങ്കിൽ റിക്വസ്റ്റ് തുടരാനും ക്ലയന്റിന്റെ MCP റിക്വസ്റ്റ് ആവശ്യമായ പ്രവർത്തനം ചെയ്യാനും അനുവദിക്കുക (ഉദാഹരണത്തിന് ടൂളുകൾ ലിസ്റ്റ് ചെയ്യുക, റിസോഴ്സ് വായിക്കുക അല്ലെങ്കിൽ മറ്റേതെങ്കിലും MCP അനുബന്ധ പ്രവർത്തനം).

ആദ്യം, സ്റ്റാർട്ടപ്പിൽ സെർവർ വശത്തെ ഒരു പഠന ടോക്കൺ നിർബന്ധമാക്കുക:

```typescript
const token = process.env.MCP_TOKEN;
if (!token) throw new Error("Set MCP_TOKEN before starting the server");
```

അടുത്തതായി, റിക്വസ്റ്റിന്റെ ക്രെഡൻഷ്യൽ താരതമ്യം ചെയ്ത് കാണാതായതോ അസാധുവായതോ ആയ ക്രെഡൻഷ്യൽ നിരസിക്കുക:

```typescript
const supplied = Buffer.from(req.headers.authorization ?? "");
if (supplied.length !== expected.length || !timingSafeEqual(supplied, expected)) {
  res.writeHead(401, { "WWW-Authenticate": 'Bearer realm="local-mcp-lesson"' }).end("Unauthorized");
  return;
}
```

അസാധുവായ ക്രെഡൻഷ്യൽ 401 നൽകുന്നു. ഒരു പ്രവർത്തനത്തിന് മതിയായ അനുമതിയില്ലാത്ത സാധുവായ ക്രെഡൻഷ്യൽ 403 നൽകുന്നു.

സ്വീകരിച്ച റിക്വസ്റ്റ് MCP ഹാൻഡ്‌ലറിലേക്ക് കടക്കുന്നു:

```typescript
// Only authenticated requests reach this adapter.
await handler(req, res);
```

ക്ലയന്റ് അയയ്ക്കുമെന്ന് പ്രതീക്ഷിക്കുന്ന ക്രെഡൻഷ്യൽ പരിശോധിക്കാൻ ഒരു മിഡിൽവെയർ സ്വീകരിക്കുന്ന തരത്തിൽ നമ്മൾ വെബ് സെർവർ സജ്ജീകരിച്ചു. ക്ലയന്റിന്റെ കാര്യമോ?

### -3- ഹെഡർ വഴി ക്രെഡൻഷ്യലോടുകൂടിയ വെബ് റിക്വസ്റ്റ് അയയ്ക്കുക

ക്ലയന്റ് ഹെഡറിലൂടെ ക്രെഡൻഷ്യൽ കൈമാറുന്നുണ്ടെന്ന് ഉറപ്പാക്കണം. ഇതിനായി ഒരു MCP ക്ലയന്റ് ഉപയോഗിക്കുമെന്നതിനാൽ, അത് എങ്ങനെയാണെന്ന് കണ്ടെത്തേണ്ടതുണ്ട്.

**Python**

ക്ലയന്റിനായി, നമ്മുടെ ക്രെഡൻഷ്യൽ ഉൾപ്പെട്ട ഒരു ഹെഡർ ഇങ്ങനെ കൈമാറണം:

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

HTTP ക്ലയന്റിന്റെ `headers` പ്രോപ്പർട്ടിയിൽ നമ്മൾ ഇങ്ങനെ മൂല്യം ചേർക്കുന്നത് ശ്രദ്ധിക്കുക `headers={"Authorization": f"Bearer {token}"}`. Python SDK 2.x-ൽ, ഹെഡറുകൾ, ടൈംഔട്ടുകൾ, ഓതന്റിക്കേഷൻ എന്നിവ കോൺഫിഗർ ചെയ്യുന്നത് `httpx2.AsyncClient` ഇതിലേക്ക് കൈമാറുന്ന `streamable_http_client`.

**TypeScript**

ഇത് രണ്ട് ഘട്ടങ്ങളിലായി പരിഹരിക്കാം:

1. ഒരു കോൺഫിഗറേഷൻ ഒബ്ജക്റ്റിൽ നമ്മുടെ ക്രെഡൻഷ്യൽ ചേർക്കുക.
2. കോൺഫിഗറേഷൻ ഒബ്ജക്റ്റ് ട്രാൻസ്പോർട്ടിലേക്ക് കൈമാറുക.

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

മുകളിൽ നമ്മൾ ഒരു `options` ഒബ്ജക്റ്റ് സൃഷ്ടിച്ച് ഹെഡറുകൾ `requestInit` പ്രോപ്പർട്ടിക്ക് കീഴിൽ ചേർത്തത് കാണാം.

പ്രധാനം: ഇവിടെ നിന്ന് ഇത് എങ്ങനെ മെച്ചപ്പെടുത്താം? നിലവിലെ ഇംപ്ലിമെന്റേഷന് ചില പ്രശ്നങ്ങളുണ്ട്. കുറഞ്ഞത് HTTPS എങ്കിലും ഇല്ലാതെ ഇങ്ങനെ ക്രെഡൻഷ്യൽ കൈമാറുന്നത് വളരെ അപകടകരമാണ്. അപ്പോഴും ക്രെഡൻഷ്യൽ മോഷ്ടിക്കപ്പെടാം. അതിനാൽ ടോക്കൺ എളുപ്പത്തിൽ പിൻവലിക്കാനും ലോകത്ത് എവിടെ നിന്നാണ് റിക്വസ്റ്റ് വരുന്നത്, അത് അമിതമായി ആവർത്തിക്കുന്നുണ്ടോ (ബോട്ട് പോലുള്ള പെരുമാറ്റം)തുടങ്ങിയ അധിക പരിശോധനകൾ നടത്താനുമുള്ള ഒരു സിസ്റ്റം വേണം. ചുരുക്കത്തിൽ, പരിഗണിക്കേണ്ട നിരവധി കാര്യങ്ങളുണ്ട്. 

ഈ ലോക്കൽ ഉദാഹരണം പഠനത്തിനുള്ള ഒരു തുടക്കമാണ്, പ്രൊഡക്ഷനുള്ള
ഓതന്റിക്കേഷൻ രൂപകൽപ്പനയല്ല. അടുത്തതായി, JSON Web Token (JWT) ഫോർമാറ്റും
ടോക്കൺ അധിഷ്ഠിത രൂപകൽപ്പനയ്ക്ക് ആവശ്യമായ അധിക പരിശോധനകളും പഠിക്കുക.

## JSON Web Tokens, JWT

ഒരു JWT-യിൽ ക്ലെയിമുകൾ അടങ്ങിയിരിക്കുന്നു; സ്വീകർത്താവിന് അതിന്റെ സമഗ്രത പരിശോധിക്കാൻ കഴിയുന്ന തരത്തിൽ
അത് പലപ്പോഴും സൈൻ ചെയ്തിരിക്കും. ഒരു JWT മാത്രം വിളിക്കുന്നയാളെ ഓതന്റിക്കേറ്റ് ചെയ്യുകയോ സുരക്ഷിതമായ
ഓതറൈസേഷൻ ഉറപ്പാക്കുകയോ ചെയ്യുന്നില്ല:

- **ഉപയോഗിക്കുന്നതിന് മുമ്പ് പരിശോധിക്കുക.** സിഗ്നേച്ചർ, അനുവദനീയമായ അൽഗോരിതം, ഇഷ്യൂവർ,
  ഓഡിയൻസ്, കാലാവധി, നിങ്ങളുടെ നയത്തിന് ആവശ്യമായ മറ്റെല്ലാ ക്ലെയിമുകളും പരിശോധിക്കുക. ടോക്കൺ ഡീകോഡ് ചെയ്യുന്നത്
  വാലിഡേഷൻ അല്ല.
- **ആക്സസ് പരിമിതപ്പെടുത്തുക.** ഓരോ പ്രവർത്തനത്തിനും സ്കോപ്പുകളോ റോളുകളോ പരിശോധിക്കുക. ക്ലെയിമുകൾ
  സ്വയമേവ അനുമതികൾ നടപ്പാക്കുന്നില്ല; സൈൻ ചെയ്ത പേലോഡ് നിർബന്ധമായും
  എൻക്രിപ്റ്റ് ചെയ്തതുമല്ല.
- **ക്രെഡൻഷ്യലുകൾ സംരക്ഷിക്കുക.** ലോക്കൽ ലൂപ്പ്ബാക്കിന് പുറത്ത് HTTPS ഉപയോഗിക്കുക,
  ടോക്കണുകൾ പങ്കിടാതിരിക്കുക, ആപ്ലിക്കേഷന് അനുയോജ്യമായ ചെറിയ കാലാവധി ഉപയോഗിക്കുക.
- **പിൻവലിക്കലിന് പദ്ധതിയിടുക.** ഒരു സ്വയംപര്യാപ്ത ടോക്കൺ സ്വയമേവ
  പിൻവലിക്കലോ ഇൻട്രോസ്പെക്ഷനോ നൽകുന്നില്ല. ഇവയ്ക്ക് ഐഡന്റിറ്റി സിസ്റ്റത്തിന്റെയും
  റിസോഴ്സ് സെർവറിന്റെയും പിന്തുണ ആവശ്യമാണ്.

OAuth, OpenID Connect പ്രവർത്തനക്രമങ്ങളുടെ ഭാഗമായി ഐഡന്റിറ്റി പ്രൊവൈഡർമാർക്ക് ടോക്കണുകൾ
നൽകാം. ഈ ലോക്കൽ പരിശീലനം ടോക്കണുകളുടെ പ്രവർത്തനരീതിയാണ് കാണിക്കുന്നത്, സമ്പൂർണ OAuth പ്രവർത്തനക്രമമല്ല.

## JWT വാലിഡേഷൻ പരിശോധിക്കാം

ഉയർന്ന തലത്തിൽ നോക്കുമ്പോൾ, നമ്മൾ വരുത്തേണ്ട മാറ്റങ്ങൾ ഇവയാണ്:

- **ഒരു JWT ടോക്കൺ നിർമ്മിക്കാൻ പഠിക്കുക** അത് ക്ലയന്റിൽ നിന്ന് സെർവറിലേക്ക് അയയ്ക്കാൻ തയ്യാറാക്കുക.
- **ഒരു JWT ടോക്കൺ പരിശോധിക്കുക**, സാധുവാണെങ്കിൽ ക്ലയന്റിന് നമ്മുടെ റിസോഴ്സുകൾ അനുവദിക്കുക.
- **സുരക്ഷിത ടോക്കൺ സംഭരണം**. ഈ ടോക്കൺ എങ്ങനെ സംഭരിക്കുന്നു എന്ന് പരിഗണിക്കുക.
- **റൂട്ടുകൾ സംരക്ഷിക്കുക**. നമ്മൾ റൂട്ടുകൾ സംരക്ഷിക്കേണ്ടതുണ്ട്; ഇവിടെ റൂട്ടുകളും നിർദ്ദിഷ്ട MCP ഫീച്ചറുകളും സംരക്ഷിക്കണം.
- **ടോക്കൺ പുതുക്കൽ പരിഗണിക്കുക**. ഒരു പ്രൊഡക്ഷൻ ഐഡന്റിറ്റി സിസ്റ്റം റിഫ്രഷ് ടോക്കണുകൾ നൽകുകയും
  റൊട്ടേറ്റ് ചെയ്യുകയും ചെയ്തേക്കാം; ഈ ലോക്കൽ പരിശീലനം ആ പ്രവർത്തനക്രമം നടപ്പിലാക്കുന്നില്ല.

### -1- ഒരു JWT ടോക്കൺ നിർമ്മിക്കുക

ആദ്യം, ഒരു JWT ടോക്കണിന് ഇനിപ്പറയുന്ന ഭാഗങ്ങളുണ്ട്:

- **ഹെഡർ**, ഉപയോഗിച്ച അൽഗോരിതവും ടോക്കൺ തരവും.
- **പേലോഡ്**, sub പോലുള്ള ക്ലെയിമുകൾ (ടോക്കൺ പ്രതിനിധീകരിക്കുന്ന ഉപയോക്താവ് അല്ലെങ്കിൽ എന്റിറ്റി. ഒരു auth സാഹചര്യത്തിൽ ഇത് സാധാരണയായി userid ആണ്), exp (കാലാവധി അവസാനിക്കുന്ന സമയം) role (റോൾ)
- **സിഗ്നേച്ചർ**, ഒരു രഹസ്യമോ സ്വകാര്യ കീയോ ഉപയോഗിച്ച് സൈൻ ചെയ്തത്.

ഇതിനായി ഹെഡറും പേലോഡും എൻകോഡ് ചെയ്ത ടോക്കണും നിർമ്മിക്കേണ്ടതുണ്ട്.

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

- RS256-ഉം ജനറേറ്റ് ചെയ്ത RSA സ്വകാര്യ കീയും ഉപയോഗിച്ച് ഒരു ടോക്കൺ സൈൻ ചെയ്തു.
- ഇഷ്യൂവർ, ഓഡിയൻസ്, സബ്ജക്റ്റ്, ക്ലയന്റ് ID, സ്കോപ്പ്, നൽകിയ സമയം, കാലാവധി
  എന്നിവയ്ക്കുള്ള ക്ലെയിമുകൾ ചേർത്തു; തുടർന്ന് അനുബന്ധ പബ്ലിക് കീ ഉപയോഗിച്ച് ടോക്കൺ പരിശോധിച്ചു.

**TypeScript**

ഇവിടെ JWT ടോക്കൺ നിർമ്മിക്കാൻ സഹായിക്കുന്ന ചില ഡിപൻഡൻസികൾ ആവശ്യമാണ്.
സജ്ജീകരണത്തിനായി [TypeScript സൊല്യൂഷൻ ഗൈഡ്](./solution/typescript/README.md) പിന്തുടരുക.
അതിലെ ജനറേറ്റർ ടോക്കൺ പ്രിന്റ് ചെയ്യാതെയും `.env.token` ഇതിൽ മാറ്റം വരുത്താതെയും
ഇത് മാറ്റിസ്ഥാപിക്കുന്നു: `.env`. ടോക്കൺ പങ്കിടുകയോ ഫയൽ കമ്മിറ്റ് ചെയ്യുകയോ ചെയ്യരുത്.
POSIX സിസ്റ്റങ്ങളിൽ, എഴുതുന്നതിന് മുമ്പ് ജനറേറ്റർ പുതിയതും നിലവിലുള്ളതുമായ ടോക്കൺ ഫയലുകളിലേക്കുള്ള
ആക്സസ് ഉടമയ്ക്ക് മാത്രമായി പരിമിതപ്പെടുത്തുന്നു. Windows-ൽ ഫയലിന്റെ ACL സ്വയം നിയന്ത്രിക്കുക;
POSIX മോഡ് ബിറ്റുകൾ Windows ACL സംരക്ഷണം നൽകുന്നില്ല.

ഡിപൻഡൻസികൾ

```sh

npm install jsonwebtoken
npm install --save-dev @types/jsonwebtoken
```

ഇപ്പോൾ ഇവ സജ്ജമായതിനാൽ, ഹെഡറും പേലോഡും സൃഷ്ടിച്ച് അവയിലൂടെ എൻകോഡ് ചെയ്ത ടോക്കൺ നിർമ്മിക്കാം.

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

### -2- ഒരു ടോക്കൺ പരിശോധിക്കുക

ടോക്കണും പരിശോധിക്കേണ്ടതുണ്ട്; ക്ലയന്റ് അയയ്ക്കുന്നത് യഥാർത്ഥത്തിൽ സാധുവാണെന്ന് ഉറപ്പാക്കാൻ സെർവറിൽ ചെയ്യേണ്ട കാര്യമാണിത്. ഘടന മുതൽ സാധുത വരെ നിരവധി പരിശോധനകൾ ഇവിടെ നടത്തണം. ഉപയോക്താവ് നിങ്ങളുടെ സിസ്റ്റത്തിൽ ഉണ്ടോ എന്നതടക്കമുള്ള മറ്റ് പരിശോധനകളും ചേർക്കാൻ ശുപാർശ ചെയ്യുന്നു.

ഒരു ടോക്കൺ പരിശോധിക്കാൻ, ആദ്യം അത് വായിക്കാനായി ഡീകോഡ് ചെയ്യുകയും തുടർന്ന് സാധുത പരിശോധിക്കുകയും വേണം:

**Python**

```python
# After defining demonstrate() from the JWT lab:
claims = demonstrate()
print(claims)
```

ഈ `demonstrate` ഫംഗ്ഷൻ പബ്ലിക് കീ ഉപയോഗിച്ച് സിഗ്നേച്ചർ പരിശോധിക്കുകയും
കോൺഫിഗർ ചെയ്ത ക്ലെയിമുകൾ പരിശോധിക്കുകയും ചെയ്യുന്നു. വാലിഡേഷൻ പരാജയങ്ങൾ ഒരു എക്സെപ്ഷൻ ഉയർത്തുന്നു.

**TypeScript**

കൂടുതൽ വിശകലനം ചെയ്യാവുന്ന ടോക്കണിന്റെ ഡീകോഡ് ചെയ്ത പതിപ്പ് ലഭിക്കാൻ ഇവിടെ `jwt.verify` വിളിക്കേണ്ടതുണ്ട്. ഈ കോൾ പരാജയപ്പെട്ടാൽ ടോക്കണിന്റെ ഘടന തെറ്റാണെന്നോ അതിന്റെ സാധുത അവസാനിച്ചെന്നോ അർത്ഥം. 

```typescript
const claims = verifyToken(token);
if (!claims) throw new Error("Invalid or expired token");
```

കുറിപ്പ്: മുമ്പ് സൂചിപ്പിച്ചതുപോലെ, ഈ ടോക്കൺ നമ്മുടെ സിസ്റ്റത്തിലെ ഒരു ഉപയോക്താവിനെയാണ് സൂചിപ്പിക്കുന്നതെന്നും അവകാശപ്പെടുന്ന അവകാശങ്ങൾ ആ ഉപയോക്താവിനുണ്ടെന്നും ഉറപ്പാക്കാൻ അധിക പരിശോധനകൾ നടത്തണം.

അടുത്തതായി, RBAC എന്നറിയപ്പെടുന്ന റോൾ അധിഷ്ഠിത ആക്സസ് നിയന്ത്രണം പരിശോധിക്കാം.

## റോൾ അധിഷ്ഠിത ആക്സസ് നിയന്ത്രണം ചേർക്കുന്നു

വ്യത്യസ്ത റോളുകൾക്ക് വ്യത്യസ്ത അനുമതികളുണ്ടെന്ന് വ്യക്തമാക്കുകയാണ് ലക്ഷ്യം. ഉദാഹരണത്തിന്, ഒരു അഡ്മിന് എല്ലാം ചെയ്യാമെന്നും ഒരു സാധാരണ ഉപയോക്താവിന് വായിക്കാനും/എഴുതാനും ഒരു അതിഥിക്ക് വായിക്കാൻ മാത്രമേ കഴിയൂ എന്നും കരുതാം. അതിനാൽ, സാധ്യമായ ചില അനുമതി നിലകൾ ഇവയാണ്:

- Admin.Write 
- User.Read
- Guest.Read

റോളുകളും OAuth സ്കോപ്പുകളും ഒന്നല്ല: ഒരു ഐഡന്റിറ്റി സിസ്റ്റം റോളുകളെ
സ്കോപ്പുകളിലേക്ക് മാപ്പ് ചെയ്തേക്കാം, എന്നാൽ താഴെയുള്ള ഉദാഹരണങ്ങൾ ആ മാപ്പിങ് നടപ്പിലാക്കുന്നതിന് പകരം
സ്കോപ്പുകൾ പരിശോധിക്കുന്നു. എൻഡ്‌പോയിന്റ് തലത്തിലുള്ള പരിശോധന എല്ലാ റിക്വസ്റ്റിനും ബാധകമാണ്; കൂടുതൽ സൂക്ഷ്മമായ
ഓതറൈസേഷൻ ഓരോ പ്രവർത്തനത്തിനും നടപ്പാക്കേണ്ടതുണ്ട്.

**Python**

നേരത്തെയുള്ള [വെരിഫയർ കോൺഫിഗറേഷൻ](#-2--implement-a-middleware-for-the-server)
മുഴുവൻ എൻഡ്‌പോയിന്റിനും ഉപയോഗിക്കുന്നത് `required_scopes=["Admin.Write"]` ആണ്. മറ്റൊരു സ്കോപ്പ് നിർബന്ധമാക്കാൻ ഈ
സെറ്റിങ് മാറ്റുക. ഇത് ഓരോ ടൂളിനുമുള്ള അനുമതി പരിശോധനയല്ല.

Host, Origin വാലിഡേഷനോടെ സെർവർ ലോക്കലായി പ്രവർത്തിപ്പിക്കുക:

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

ഈ Node HTTP ഹാൻഡ്‌ലർ ഓരോ റിക്വസ്റ്റും കൈമാറുന്നതിന് മുമ്പ് ടോക്കൺ പരിശോധിക്കുന്നു.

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

ഹാൻഡ്ലർ ഉപയോഗിക്കുന്നത് `verifyToken`, തുടർന്ന് ഹാർഡ്കോഡ് ചെയ്ത ചെറിയ ഒരു പഠന-ഉപയോക്തൃ
പട്ടികയും `User.Read` സ്കോപ്പും പരിശോധിക്കുന്നു. യഥാർത്ഥ ആപ്ലിക്കേഷന് വിശ്വസനീയമായ ഐഡന്റിറ്റി
ഡാറ്റയും ഓരോ പ്രവർത്തനത്തിനും അനുയോജ്യമായ അംഗീകാര നിയമങ്ങളും ആവശ്യമാണ്.

ക്ലയന്റ് സൃഷ്ടിച്ച JWT പ്രാദേശിക ഹാൻഡ്ലറിലേക്ക് അയയ്ക്കുന്നു:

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

### -3- MCP-യിലേക്ക് RBAC ചേർക്കുക

ടൂളുകൾ, റിസോഴ്സുകൾ, അല്ലെങ്കിൽ പ്രോംപ്റ്റുകൾ എന്നിവ അനുസരിച്ച് അംഗീകാരവും വ്യത്യാസപ്പെടേണ്ടിവരാം. ഈ
ഉദാഹരണം ഒരു റോൾ നേരിട്ട് പരിശോധിക്കുന്നതിനുപകരം ടോക്കൺ സ്കോപ്പ് പരിശോധിക്കുന്നു. റോൾ-അധിഷ്ഠിത
സംവിധാനത്തിന് റോളുകളിൽ നിന്ന് അനുമതികളിലേക്കുള്ള വിശ്വസനീയമായ മാപ്പിംഗും ആവശ്യമാണ്. Python SDK
പരിശോധിച്ച ആക്സസ് ടോക്കൺ ഒരു ടൂൾ ഹാൻഡ്ലറിൽ ലഭ്യമാക്കുന്നു:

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

മുകളിലെ TypeScript ഹാൻഡ്ലർ പരിശോധിക്കുന്നത് `User.Read` മുഴുവൻ എൻഡ്‌പോയിന്റിനുമുള്ള
ആണ്; ഓരോ ടൂളിനുമുള്ള അംഗീകാരം ഇത് നടപ്പിലാക്കുന്നില്ല. പ്രത്യേകാവകാശമുള്ള പ്രവർത്തനം നടത്തുന്നതിന് മുമ്പ്
അഭ്യർത്ഥനയ്ക്ക് അനുയോജ്യമായ ഒരു പരിശോധന ചേർക്കുക; ആ എൻഡ്‌പോയിന്റ് പരിശോധനയെ മാത്രം
ആശ്രയിക്കരുത്.

### ചുരുക്കത്തിൽ

താഴെയുള്ള അസൈൻമെന്റുകളിൽ പ്രാമാണീകരണവും സ്കോപ്പ് പരിശോധനകളും പ്രയോഗിച്ചുനോക്കൂ.

## അസൈൻമെന്റ് 1: ബെയറർ ക്രെഡൻഷ്യൽ ഉപയോഗിച്ച് ഒരു MCP സെർവറും ക്ലയന്റും നിർമ്മിക്കുക

ഹെഡറുകൾ വഴി ക്രെഡൻഷ്യലുകൾ അയയ്ക്കുന്നതിനെക്കുറിച്ച് നിങ്ങൾ പഠിച്ച കാര്യങ്ങൾ ഇവിടെ പ്രയോഗിക്കാം.

## പരിഹാരം 1

[പരിഹാരം 1](./code/README.md)

## അസൈൻമെന്റ് 2: അസൈൻമെന്റ് 1-ലെ പരിഹാരം JWT ഉപയോഗിക്കുന്നവിധം അപ്ഗ്രേഡ് ചെയ്യുക

ആദ്യത്തെ പരിഹാരം എടുക്കാം; ഇത്തവണ അതിനെ മെച്ചപ്പെടുത്താം. 

പ്രാദേശികമായ സ്ഥിര ബെയറർ ക്രെഡൻഷ്യലിന് പകരം JWT അഭ്യാസം ഉപയോഗിക്കുക.

## പരിഹാരം 2

[പരിഹാരം 2](./solution/README.md)

## വെല്ലുവിളി

"MCP-യിലേക്ക് RBAC ചേർക്കുക" എന്നതിലുള്ളതുപോലെ ഓരോ ടൂളിനും സ്കോപ്പ് പരിശോധനകൾ ചേർക്കുക. റോൾ-അധിഷ്ഠിത
ആക്സസ് നിയന്ത്രണത്തിനായി, റോളുകളിൽ നിന്ന് അനുമതികളിലേക്കുള്ള വിശ്വസനീയമായ മാപ്പിംഗും നിർവചിച്ച് നടപ്പിലാക്കുക.

## സംഗ്രഹം

ഈ പാഠം പ്രാമാണീകരണം, അംഗീകാരം, JSON Web Tokens (JWT-കൾ),
എന്നിവയും റോൾ-അധിഷ്ഠിത ആക്സസ് നിയന്ത്രണവും (RBAC)എന്നിവ പരിചയപ്പെടുത്തുന്നു. പ്രാദേശിക ഉദാഹരണങ്ങൾ പഠനത്തിനുള്ള ഉപകരണങ്ങളാണ്;
ഉൽപ്പാദന പരിതസ്ഥിതിയിലെ ഐഡന്റിറ്റി, അംഗീകാര നിയന്ത്രണങ്ങൾക്ക് പകരമല്ല.

കസ്റ്റം JWT-കൾ ഉപയോഗിച്ച് നാം ശക്തമായ അടിത്തറ പടുത്തുയർത്തി. എന്നാൽ വ്യാപിപ്പിക്കുമ്പോൾ, മാനദണ്ഡങ്ങളെ അടിസ്ഥാനമാക്കിയുള്ള ഐഡന്റിറ്റി മാതൃകയിലേക്ക് നീങ്ങുകയാണ്. Entra അല്ലെങ്കിൽ Keycloak പോലുള്ള IdP സ്വീകരിക്കുന്നത് ടോക്കൺ നൽകൽ, പരിശോധന, ലൈഫ്‌സൈക്കിൾ മാനേജ്മെന്റ് എന്നിവ വിശ്വസനീയമായ ഒരു പ്ലാറ്റ്‌ഫോമിനെ ഏൽപ്പിക്കാൻ സഹായിക്കുന്നു — അങ്ങനെ ആപ്പ് ലോജിക്കിലും ഉപയോക്തൃ അനുഭവത്തിലും ശ്രദ്ധ കേന്ദ്രീകരിക്കാം.

അതിന്, ഇതിനെക്കുറിച്ച് കൂടുതൽ വിപുലമായ ഒരു [Entra അധ്യായം ഞങ്ങൾക്കുണ്ട്](../../05-AdvancedTopics/mcp-security-entra/README.md)

## നിങ്ങളുടെ അറിവ് പരിശോധിക്കുക

1. പ്രാമാണീകരണവും അംഗീകാരവും തമ്മിലുള്ള വ്യത്യാസം എന്താണ്?
2. ഒരു ടോക്കൺ കൈവശമുണ്ടെന്നതുകൊണ്ട് വിളിക്കുന്നയാൾക്ക് എല്ലാ ടൂളുകളും ഉപയോഗിക്കാമെന്നാണോ അർത്ഥം?

പ്രാമാണീകരണം വിളിക്കുന്നയാൾ ആരാണെന്ന് സ്ഥാപിക്കുന്നു. അംഗീകാരം തീരുമാനിക്കുന്നത്
ആ വിളിക്കുന്നയാൾക്ക് എന്തുചെയ്യാനാകുമെന്നാണ്. ഓരോ ടൂളിനും അംഗീകാരം പരിശോധിക്കുക; ടോക്കൺ മാത്രം
എല്ലാ പ്രവർത്തനങ്ങളിലേക്കും പ്രവേശനം നൽകുന്നില്ല.

## അടുത്തത്

- അടുത്തത്: [MCP-ക്കായുള്ള OAuth](../../05-AdvancedTopics/mcp-oauth2-demo/README.md),
  തുടർന്ന് [Microsoft Entra സുരക്ഷ](../../05-AdvancedTopics/mcp-security-entra/README.md).
- ഐച്ഛികം: [മറ്റ് MCP ഹോസ്റ്റുകൾ സജ്ജമാക്കുക](../12-mcp-hosts/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**അറിയിപ്പ്**:
ഈ രേഖ AI പരിഭാഷാ സേവനം [Co-op Translator](https://github.com/Azure/co-op-translator) ഉപയോഗിച്ച് പരിഭാഷപ്പെടുത്തിയതാണ്. ഞങ്ങൾ കൃത്യതയ്ക്കായി ശ്രമിക്കുന്നുവെങ്കിലും, ഓട്ടോമേറ്റഡ് പരിഭാഷകളിൽ പിഴവുകൾ അല്ലെങ്കിൽ തെറ്റായ വിവരങ്ങൾ ഉണ്ടാകാൻ സാധ്യതയുണ്ട്. അതിന്റെ സ്വാഭാവിക ഭാഷയിലുള്ള അസൽ രേഖയാണ് പ്രാമാണികമായ ഉറവിടമായി പരിഗണിക്കേണ്ടത്. നിർണായകമായ വിവരങ്ങൾക്ക്, പ്രൊഫഷണൽ മനുഷ്യ പരിഭാഷ ശുപാർശ ചെയ്യുന്നു. ഈ പരിഭാഷ ഉപയോഗിച്ച് ഉണ്ടാകുന്ന തെറ്റിദ്ധാരണകൾ അല്ലെങ്കിൽ തെറ്റായ വ്യാഖ്യാനങ്ങൾക്കായി ഞങ്ങൾ ഉത്തരവാദികളല്ല.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->