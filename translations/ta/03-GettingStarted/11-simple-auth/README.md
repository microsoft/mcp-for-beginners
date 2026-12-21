# எளிய அங்கீகாரம்

இந்தப் பாடம் கவனம் செலுத்துவது [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**நிலை:** இடைநிலை. **திட்டமிடப்பட்ட நேரம்:** அமைப்பைத் தவிர்த்து 60–120 நிமிடங்கள்.
**முன்தேவை:** [MCP பாதுகாப்பு](../../02-Security/README.md) மற்றும் செயல்படும்
உள்ளக MCP சேவையகம்.

**பயணப் பாதை:** [முந்தையது: MCP பாதுகாப்பு](../../02-Security/README.md) |
[அடுத்தது: MCP-க்கான OAuth](../../05-AdvancedTopics/mcp-oauth2-demo/README.md).

OAuth பாடத்திற்கு முன்பாக, இந்தப் பாடம் சான்றுகளையும் டோக்கன் சரிபார்ப்பையும் அறிமுகப்படுத்துகிறது.
அங்கீகாரச் சேவையகம் அணுகல் டோக்கன்களை வழங்குகிறது; MCP சேவையகம்
வளச் சேவையகமாகச் செயல்பட்டு, அணுகலை வழங்குவதற்கு முன் அவற்றைச் சரிபார்க்கிறது. Python எடுத்துக்காட்டுக்கு
வெளிப்புற வழங்குநர் தேவை. TypeScript எடுத்துக்காட்டுகள் உள்ளகப் பயிற்சிச்
சான்றுகளைப் பயன்படுத்துகின்றன; அவை முழுமையான OAuth செயலாக்கம் அல்ல.

## அங்கீகாரம் என்றால் என்ன?

Auth என்பது authentication மற்றும் authorization என்பதன் சுருக்கம். நாம் இரண்டு விஷயங்களைச் செய்ய வேண்டும் என்பதே இதன் கருத்து:

- **அடையாளச் சரிபார்ப்பு** அழைப்பவரின் அடையாளத்தை நிறுவுகிறது.
- **அணுகல் அங்கீகாரம்**, ஒரு பயனர், அவர் கோரும் குறிப்பிட்ட வளங்களை—எடுத்துக்காட்டாக இந்த ஆர்டர்கள் அல்லது தயாரிப்புகள்—அணுக வேண்டுமா, அல்லது உள்ளடக்கத்தைப் படிக்க மட்டுமே அனுமதிக்கப்பட்டுள்ளாரா, நீக்கவும் அனுமதிக்கப்பட்டுள்ளாரா என்பதைத் தீர்மானிக்கும் செயல்முறையாகும்.

## சான்றுகள்: நாம் யார் என்பதை அமைப்புக்குத் தெரிவிப்பது

ஒரு கிளையன்ட் சேவையகத்திடம் சான்றை அளிக்கிறது. எடுத்துக்காட்டுகளில் கடவுச்சொல், API
விசை அல்லது அணுகல் டோக்கன் ஆகியவை அடங்கும். API விசை அல்லது bearer டோக்கன் அவசியம்
ஒரு குறிப்பிட்ட நபரை அடையாளம் காண வேண்டியதில்லை.

இதை இவ்வாறு "Authorization" எனப்படும் தலைப்பின் வழியாக அனுப்ப வேண்டும்:

```http
Authorization: Bearer secret123
```

இது ஒரு எளிய எடுத்துக்காட்டில் bearer சான்றைக் காட்டுகிறது; HTTP Basic authentication-ஐ அல்ல. Basic-க்கு வேறுபட்ட தலைப்பு வடிவம் உண்டு, `Authorization: Basic <base64(username:password)>`உண்மையான பயன்பாட்டில் இவ்விரு வகையான ரகசியங்களையும் நேரடியாகக் குறியிட வேண்டாம். ஒட்டுமொத்தச் செயல்முறை இவ்வாறு நடைபெறும்:

பயனர் தரவைக் கோருமாறு கிளையன்ட்டிடம் கேட்கிறார். கிளையன்ட் கோரிக்கையையும் அதன்
சான்றையும் சேவையகத்துக்கு அனுப்புகிறது. சேவையகம் தரவைத் திருப்பி அனுப்புகிறது அல்லது சான்று செல்லுபடியாகாவிட்டால்
401 எனப் பதிலளிக்கிறது.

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

MCP கையாளி இயங்குவதற்கு முன், ஒரு அங்கீகார அடுக்கு சான்றுகளைச் சரிபார்க்கிறது.
இந்த [Python பயிற்சி](#-2--implement-a-middleware-for-the-server) இதனை உள்ளமைக்கிறது
வழங்குநர் வழங்கிய டோக்கன்களைச் சரிபார்க்கவும், பின்வரும் `Admin.Write` scope-ஐக் கட்டாயமாக்கவும் SDK-ஐ.
சான்றுகள் இல்லாத கோரிக்கைக்கு 401 சவால் கிடைப்பதையும் இது சரிபார்க்கிறது.
இந்த [TypeScript கிளையன்ட் பயிற்சி](#-3--send-web-request-with-credential-via-header)
உள்ளகப் பயிற்சிச் சேவையகத்துக்கு bearer டோக்கனை அனுப்புகிறது.

Python அடிப்படை எடுத்துக்காட்டுக்கு `mcp:read` தேவை; இதைப் பயன்படுத்தி டோக்கனைக் கோருங்கள்
நீங்கள் இயக்கும் சேவையகத்துக்குத் தேவையான scope.

சான்றுகள் இல்லாவிட்டாலோ செல்லாததாக இருந்தாலோ சேவையகம் 401 என மறுக்கிறது. செல்லுபடியாகும் சான்றுக்கு
அனுமதி இல்லாவிட்டால் 403 கிடைக்கலாம்.

## பயிற்சி: அங்கீகாரத்தைச் செயல்படுத்துதல்

நாம் கற்றவற்றைப் பயன்படுத்திப் பார்ப்போம். இதோ திட்டம்:

சேவையகம்

- ஒரு வலைச் சேவையகத்தையும் MCP நிகழ்வையும் உருவாக்கவும்.
- சேவையகத்திற்கான middleware-ஐச் செயல்படுத்தவும்.

கிளையன்ட் 

- தலைப்பின் வழியாகச் சான்றுடன் வலைக் கோரிக்கையை அனுப்பவும்.

### -1- வலைச் சேவையகத்தையும் MCP நிகழ்வையும் உருவாக்குதல்

> [!NOTE]
> TypeScript எடுத்துக்காட்டுகள் authenticated, சுயமாக நிறைவுபெறும் கோரிக்கைகளுடன்
> modular SDK 2.4.0-ஐப் பயன்படுத்துகின்றன. `2026-07-28` தொடக்க handshake அல்லது protocol session ID எதுவும் இல்லை.
> பார்க்கவும்:
> [MCP-இல் என்ன மாறியுள்ளது: 2026-07-28 விவரக்குறிப்பு](../../01-CoreConcepts/mcp-2026-07-28.md).

முதல் படியாக, வலைச் சேவையக நிகழ்வையும் MCP சேவையகத்தையும் உருவாக்க வேண்டும்.

**Python**

Python SDK 2.3.0 அங்கீகார இடைமுகங்களைப் பயன்படுத்தி MCP சேவையகத்தை உருவாக்கி,
அதன் stateless HTTP செயலியை இயக்கவும். தனித்த சூழலில் உள்ள
[அடிப்படை எடுத்துக்காட்டு அமைப்பையோ](./code/basic/python/README.md) அல்லது
[தீர்வு அமைப்பையோ](./solution/python/README.md) பின்பற்றவும்.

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

இந்தக் குறியீட்டில் நாம்:

- சரிபார்ப்பி, தேவையான scope மற்றும் பாதுகாக்கப்பட்ட வளத்தின் metadata-ஐ உள்ளமைக்கிறோம்.
- clock கருவியைப் பதிவுசெய்து, Host மற்றும் Origin சரிபார்ப்புகளுடன் loopback-இல் சேவையகத்தை இயக்குகிறோம்.

**TypeScript**

இங்கே நாம் ஒரு MCP சேவையக நிகழ்வை உருவாக்குகிறோம்.

```typescript
import { createMcpHandler, McpServer } from "@modelcontextprotocol/server";
import { toNodeHandler } from "@modelcontextprotocol/node";
```

ஒவ்வொரு கோரிக்கைக்கும் புதிய சேவையகத்தை உருவாக்க `createMcpHandler` பயன்படுத்தவும். கோரிக்கையை இதற்கு அனுப்புவதற்கு முன் அங்கீகரிக்கவும் `toNodeHandler`; session transport-களைச் சேமிக்க வேண்டாம்:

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

இந்தக் கையாளி நவீன, ஒவ்வொரு கோரிக்கைக்குமான HTTP-ஐ வழங்குகிறது. இது session-களைத் தொடங்கவோ தனித்த GET stream-களைத் திறக்கவோ இல்லை.

அடுத்து, MCP கோரிக்கைகளைக் கையாள்வதற்கு முன் உள்வரும் சான்றைச் சரிபார்க்கவும்.

### -2- சேவையகத்திற்கான middleware-ஐச் செயல்படுத்துதல்

அங்கீகார அடுக்கு, கோரிக்கையிலுள்ள `Authorization` தலைப்பைச் சரிபார்க்கிறது; அதன் பிறகே கோரிக்கை
கருவிகளைப் பட்டியலிடவோ, வளத்தைப் படிக்கவோ அல்லது வேறொரு MCP அம்சத்தை அழைக்கவோ முடியும். Python SDK
இந்த அடுக்கை வழங்குகிறது; TypeScript எடுத்துக்காட்டு தனது உள்ளக டோக்கன் சரிபார்ப்பைச் செய்கிறது.

**Python**

SDK அங்கீகார அடுக்கை வழங்குகிறது. சேவையகம் இயங்கும்போது,
கோரிக்கையில் `Authorization` தலைப்பு இல்லாததைச் சரிபார்க்கவும்:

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

கிளையன்ட் அங்கீகாரத்தில் தோல்வியடைந்ததால், இங்கே 401 unauthorized செய்தியை அனுப்புகிறோம்.

செல்லாத சான்றும் 401 Unauthorized எனத் திருப்ப வேண்டும். அனுமதி இல்லாத செல்லுபடியாகும் சான்றுக்கு
403 Forbidden கிடைக்கலாம். SDK சரிபார்ப்பியை உள்ளமைக்கவும்:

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

தீர்விலுள்ள `JWTVerifier` செயலாக்கம், வழங்குநரின் JWKS-ஐப் பயன்படுத்தி வழங்குநர்,
audience, கையொப்பம், காலாவதி மற்றும் தேவையான claims ஆகியவற்றைச் சரிபார்க்கிறது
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

சான்றுகளை மூலக் குறியீட்டில் வைக்காமல், நம்பகமான வழங்குநரையும் அதன்
விசைகளையும் நம்பகமான deployment உள்ளமைவின் மூலம் அமைக்கவும்.

**TypeScript**

மேலுள்ள Node HTTP சேவையகம், கோரிக்கைகளை அனுப்புவதற்கு முன் சான்றுகளைச் சரிபார்க்கிறது.

நாம் செய்ய வேண்டியது:

- அனுப்பப்பட்ட சான்றைச் சரிபார்க்க request மாறியுடன் செயல்பட்டு, அதை `Authorization` property-இல் பார்க்கவும்.
- சான்றைச் சரிபார்த்து, அது சரியானதெனில் கோரிக்கையைத் தொடர அனுமதிக்கவும்; கிளையன்ட்டின் MCP கோரிக்கை செய்ய வேண்டியதைச் செய்யட்டும் (எ.கா. கருவிகளைப் பட்டியலிடுதல், வளத்தைப் படித்தல் அல்லது வேறு MCP தொடர்பான எதையும் செய்தல்).

முதலில், தொடக்கத்தில் சேவையகப் பக்கப் பயிற்சி டோக்கனைக் கட்டாயமாக்கவும்:

```typescript
const token = process.env.MCP_TOKEN;
if (!token) throw new Error("Set MCP_TOKEN before starting the server");
```

அடுத்து, கோரிக்கையின் சான்றை ஒப்பிட்டு, அது இல்லாவிட்டாலோ செல்லாததாக இருந்தாலோ மறுக்கவும்:

```typescript
const supplied = Buffer.from(req.headers.authorization ?? "");
if (supplied.length !== expected.length || !timingSafeEqual(supplied, expected)) {
  res.writeHead(401, { "WWW-Authenticate": 'Bearer realm="local-mcp-lesson"' }).end("Unauthorized");
  return;
}
```

செல்லாத சான்று 401-ஐத் திருப்பும். செயல்பாட்டுக்குத் தேவையான அனுமதி போதாத செல்லுபடியாகும் சான்று 403-ஐத் திருப்பும்.

ஏற்கப்பட்ட கோரிக்கை MCP கையாளிக்குத் தொடரும்:

```typescript
// Only authenticated requests reach this adapter.
await handler(req, res);
```

கிளையன்ட் அனுப்பியிருக்கும் என நம்பப்படும் சான்றைச் சரிபார்க்கும் middleware-ஐ ஏற்கும் வகையில் வலைச் சேவையகத்தை அமைத்துள்ளோம். கிளையன்ட்டைப் பற்றி என்ன?

### -3- தலைப்பின் வழியாகச் சான்றுடன் வலைக் கோரிக்கையை அனுப்புதல்

கிளையன்ட் தலைப்பின் வழியாகச் சான்றை அனுப்புகிறதா என்பதை உறுதிப்படுத்த வேண்டும். இதற்காக MCP கிளையன்ட்டைப் பயன்படுத்தப் போவதால், அதை எப்படிச் செய்வது என்று கண்டறிய வேண்டும்.

**Python**

கிளையன்ட்டில், நமது சான்றைக் கொண்ட தலைப்பை இவ்வாறு அனுப்ப வேண்டும்:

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

HTTP கிளையன்ட்டின் `headers` property-ஐ இவ்வாறு நிரப்புவதை கவனியுங்கள் `headers={"Authorization": f"Bearer {token}"}`. Python SDK 2.x-இல், தலைப்புகள், timeout-கள் மற்றும் auth ஆகியவை நீங்கள் `httpx2.AsyncClient` இதற்கு வழங்கும் `streamable_http_client`.

**TypeScript**

இதை இரண்டு படிகளில் தீர்க்கலாம்:

1. நமது சான்றைக் கொண்ட உள்ளமைவுப் பொருளை நிரப்பவும்.
2. உள்ளமைவுப் பொருளை transport-க்கு வழங்கவும்.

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

மேலே நாம் ஒரு `options` பொருளை உருவாக்கி, நமது தலைப்புகளை `requestInit` property-இன் கீழ் வைக்க வேண்டியதை இங்கே காணலாம்.

முக்கியம்: இதை மேலும் எப்படிச் சிறப்பாக்கலாம்? தற்போதைய செயலாக்கத்தில் சில சிக்கல்கள் உள்ளன. முதலில், குறைந்தபட்சம் HTTPS இல்லாவிட்டால் இவ்வாறு சான்றை அனுப்புவது மிகவும் ஆபத்தானது. HTTPS இருந்தாலும் சான்று திருடப்படலாம்; எனவே டோக்கனை எளிதாகத் திரும்பப் பெறவும், அது உலகின் எந்தப் பகுதியிலிருந்து வருகிறது, கோரிக்கைகள் மிக அடிக்கடி நிகழ்கின்றனவா போன்ற கூடுதல் சரிபார்ப்புகளைச் சேர்க்கவும் உதவும் அமைப்பு தேவை (போட் போன்ற செயல்பாடு)—சுருக்கமாகச் சொன்னால், கவனிக்க வேண்டிய பல விஷயங்கள் உள்ளன. 

இந்த உள்ளக எடுத்துக்காட்டு கற்றலுக்கான தொடக்கமே; தயாரிப்பு நிலைக்கான
அங்கீகார வடிவமைப்பு அல்ல. அடுத்து, JSON Web Token (JWT) வடிவத்தையும் டோக்கன் அடிப்படையிலான வடிவமைப்புக்குத் தேவையான
கூடுதல் சரிபார்ப்புகளையும் ஆராயுங்கள்.

## JSON Web Tokens, JWT

JWT-யில் claims உள்ளன; பெறுநர் அதன்
முழுமைத்தன்மையைச் சரிபார்க்கும் வகையில் இது பெரும்பாலும் கையொப்பமிடப்படுகிறது. JWT மட்டும் அழைப்பவரை அங்கீகரிக்கவோ பாதுகாப்பான
அணுகல் அங்கீகாரத்தை உறுதிசெய்யவோ முடியாது:

- **பயன்படுத்தும் முன் சரிபார்க்கவும்.** கையொப்பம், அனுமதிக்கப்பட்ட algorithm, issuer,
  audience, காலாவதி மற்றும் உங்கள் கொள்கைக்குத் தேவையான மற்ற claims ஆகியவற்றைச் சரிபார்க்கவும். டோக்கனை decode செய்வது
  சரிபார்ப்பதற்குச் சமமல்ல.
- **அணுகலை வரம்பிடவும்.** ஒவ்வொரு செயல்பாட்டுக்கும் scopes அல்லது roles-ஐச் சரிபார்க்கவும். Claims தானாகவே
  அனுமதிகளைச் செயல்படுத்துவதில்லை; கையொப்பமிடப்பட்ட payload குறியாக்கம் செய்யப்பட்டிருக்க வேண்டியதில்லை.
  அது குறியாக்கம் செய்யப்பட்டிருக்க வேண்டிய அவசியமும் இல்லை.
- **சான்றுகளைப் பாதுகாக்கவும்.** உள்ளக loopback-க்கு வெளியே HTTPS பயன்படுத்தவும்; டோக்கன்களைப் பகிர்வதைத் தவிர்த்து,
  பயன்பாட்டுக்குப் பொருத்தமான குறுகிய காலாவதியைப் பயன்படுத்தவும்.
- **திரும்பப் பெறும் வசதியைத் திட்டமிடவும்.** தனித்து நிற்கும் டோக்கன் தானாகவே
  திரும்பப் பெறுதலையோ introspection-ஐயோ வழங்காது. இவற்றுக்கு அடையாள அமைப்பு
  மற்றும் வளச் சேவையகத்தின் ஆதரவு தேவை.

அடையாள வழங்குநர்கள் OAuth மற்றும் OpenID Connect
செயல்முறைகளின் ஒரு பகுதியாக டோக்கன்களை வழங்கலாம். இந்த உள்ளகப் பயிற்சி டோக்கன் செயல்முறைகளைக் காட்டுகிறது; முழுமையான OAuth செயல்முறையைக் காட்டாது.

## JWT சரிபார்ப்பை ஆராய்தல்

எனவே, மேலோட்டமாக நாம் செய்ய வேண்டிய மாற்றங்கள்:

- **JWT டோக்கனை உருவாக்கக் கற்றுக்கொள்வது** அதை கிளையன்ட்டிலிருந்து சேவையகத்துக்கு அனுப்பத் தயாராக்குவது.
- **JWT டோக்கனைச் சரிபார்ப்பது**, சரியாக இருந்தால், கிளையன்ட்டை நமது வளங்களைப் பயன்படுத்த அனுமதிப்பது.
- **டோக்கனைப் பாதுகாப்பாகச் சேமித்தல்**. இந்த டோக்கனை எவ்வாறு சேமிப்பது.
- **வழித்தடங்களைப் பாதுகாத்தல்**. வழித்தடங்களைப் பாதுகாக்க வேண்டும்; நமது நிலையில் வழித்தடங்களையும் குறிப்பிட்ட MCP அம்சங்களையும் பாதுகாக்க வேண்டும்.
- **டோக்கன் புதுப்பிப்பைக் கருத்தில் கொள்ளுதல்**. தயாரிப்பு நிலை அடையாள அமைப்பு,
  புதுப்பிப்பு டோக்கன்களை வழங்கி சுழற்சி செய்யலாம்; இந்த உள்ளகப் பயிற்சி அந்தச் செயல்முறையைச் செயல்படுத்தவில்லை.

### -1- JWT டோக்கனை உருவாக்குதல்

முதலில், JWT டோக்கனில் பின்வரும் பகுதிகள் உள்ளன:

- **தலைப்பு**, பயன்படுத்திய algorithm மற்றும் டோக்கன் வகை.
- **payload**, sub போன்ற claims (டோக்கன் குறிக்கும் பயனர் அல்லது பொருள். auth சூழலில் இது பொதுவாக userid ஆகும்), exp (அது காலாவதியாகும் நேரம்) role (பாத்திரம்)
- **கையொப்பம்**, ரகசிய அல்லது தனிப்பட்ட விசையால் கையொப்பமிடப்பட்டது.

இதற்காக, தலைப்பையும் payload-ஐயும் உருவாக்கி, அவற்றிலிருந்து குறியாக்கப்பட்ட டோக்கனை உருவாக்க வேண்டும்.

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

மேலுள்ள குறியீட்டில் நாம்:

- உருவாக்கப்பட்ட RSA தனிப்பட்ட விசையைப் பயன்படுத்தி RS256 மூலம் டோக்கனில் கையொப்பமிட்டோம்.
- issuer, audience, subject, client ID, scope, issue time மற்றும் expiry
  claims-ஐச் சேர்த்து, தொடர்புடைய பொது விசையைக் கொண்டு டோக்கனைச் சரிபார்த்தோம்.

**TypeScript**

JWT டோக்கனை உருவாக்க உதவும் சில dependencies இங்கே தேவைப்படும்.
பின்பற்றவும்: [TypeScript தீர்வு வழிகாட்டி](./solution/typescript/README.md) அமைப்புக்கு.
இதன் உருவாக்கி, டோக்கனை அச்சிடாமல் `.env.token` என்பதை மாற்றுகிறது; அல்லது டோக்கனை
மாற்றாமல் `.env`வைத்திருக்கும். டோக்கனைப் பகிரவோ கோப்பை commit செய்யவோ வேண்டாம்.
POSIX அமைப்புகளில், எழுதுவதற்கு முன் உருவாக்கப்படும் புதிய மற்றும் ஏற்கெனவே உள்ள டோக்கன் கோப்புகளுக்கான அணுகலை உருவாக்கி உரிமையாளருக்கு மட்டும் எனக் கட்டுப்படுத்துகிறது.
Windows-இல், கோப்பின் ACL-ஐ நீங்களே கட்டுப்படுத்தவும்;
POSIX mode bits, Windows ACL பாதுகாப்பை வழங்காது.

Dependencies

```sh

npm install jsonwebtoken
npm install --save-dev @types/jsonwebtoken
```

இப்போது இவை தயாராகிவிட்டதால், தலைப்பையும் payload-ஐயும் உருவாக்கி, அவற்றின் மூலம் குறியாக்கப்பட்ட டோக்கனை உருவாக்குவோம்.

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

இந்த டோக்கன்:

HS256 மூலம் கையொப்பமிடப்பட்டது
1 மணிநேரம் செல்லுபடியாகும்
sub, name, admin, iat மற்றும் exp போன்ற claims-ஐக் கொண்டுள்ளது.

### -2- டோக்கனைச் சரிபார்த்தல்

டோக்கனையும் சரிபார்க்க வேண்டும். கிளையன்ட் அனுப்புவது உண்மையில் செல்லுபடியாகிறதா என்பதை உறுதிப்படுத்த, இதைச் சேவையகத்தில் செய்ய வேண்டும். அதன் கட்டமைப்பைச் சரிபார்ப்பதிலிருந்து அதன் செல்லுபடியாகும் தன்மையைச் சரிபார்ப்பது வரை பல சோதனைகள் செய்ய வேண்டும். பயனர் உங்கள் அமைப்பில் உள்ளாரா என்பதையும் மேலும் பலவற்றையும் சரிபார்க்கக் கூடுதல் சோதனைகளைச் சேர்க்குமாறு ஊக்குவிக்கப்படுகிறீர்கள்.

டோக்கனைச் சரிபார்க்க, அதைப் படிக்கக்கூடிய வகையில் decode செய்து, அதன் செல்லுபடியாகும் தன்மையைச் சரிபார்க்கத் தொடங்க வேண்டும்:

**Python**

```python
# After defining demonstrate() from the JWT lab:
claims = demonstrate()
print(claims)
```

இந்த `demonstrate` செயல்பாடு பொது விசையைக் கொண்டு கையொப்பத்தைச் சரிபார்த்து,
உள்ளமைக்கப்பட்ட claims-ஐச் சரிபார்க்கிறது. சரிபார்ப்பில் தோல்வி ஏற்பட்டால் விதிவிலக்கு எழுப்பப்படும்.

**TypeScript**

இங்கே நாம் அழைக்க வேண்டியது `jwt.verify` டோக்கனின் decode செய்யப்பட்ட வடிவத்தைப் பெற்று, அதை மேலும் பகுப்பாய்வு செய்ய. இந்த அழைப்பு தோல்வியடைந்தால், டோக்கனின் கட்டமைப்பு தவறாக உள்ளது அல்லது அது இனி செல்லுபடியாகாது என்று பொருள். 

```typescript
const claims = verifyToken(token);
if (!claims) throw new Error("Invalid or expired token");
```

குறிப்பு: முன்பு கூறியபடி, இந்த டோக்கன் நமது அமைப்பில் உள்ள ஒரு பயனரைக் குறிக்கிறதா என்பதையும், அந்தப் பயனருக்கு அது கோரும் உரிமைகள் உள்ளனவா என்பதையும் உறுதிப்படுத்த கூடுதல் சோதனைகளைச் செய்ய வேண்டும்.

அடுத்து, RBAC என்றும் அழைக்கப்படும் பாத்திர அடிப்படையிலான அணுகல் கட்டுப்பாட்டைப் பார்ப்போம்.

## பாத்திர அடிப்படையிலான அணுகல் கட்டுப்பாட்டைச் சேர்த்தல்

வெவ்வேறு பாத்திரங்களுக்கு வெவ்வேறு அனுமதிகள் இருப்பதை வெளிப்படுத்துவதே இதன் நோக்கம். எடுத்துக்காட்டாக, நிர்வாகியால் எல்லாவற்றையும் செய்ய முடியும் என்றும், சாதாரணப் பயனரால் படிக்கவும் எழுதவும் முடியும் என்றும், விருந்தினரால் படிக்க மட்டுமே முடியும் என்றும் கருதுகிறோம். எனவே, சாத்தியமான அனுமதி நிலைகள்:/எழுதவும், விருந்தினரால் படிக்க மட்டுமே முடியும். எனவே, சாத்தியமான அனுமதி நிலைகள்:

- Admin.Write 
- User.Read
- Guest.Read

Roles மற்றும் OAuth scopes ஒன்றல்ல: அடையாள அமைப்பு roles-ஐ
scopes-க்கு வரைபடமாக்கலாம்; ஆனால் பின்வரும் எடுத்துக்காட்டுகள் அந்த
வரைபடத்தைச் செயல்படுத்தாமல் scopes-ஐச் சரிபார்க்கின்றன. ஒரு endpoint முழுவதற்குமான சரிபார்ப்பு ஒவ்வொரு கோரிக்கைக்கும் பொருந்தும்; நுணுக்கமான
அணுகல் அங்கீகாரம் தனிப்பட்ட செயல்பாடுகளுக்கும் செயல்படுத்தப்பட வேண்டும்.

**Python**

இந்த [முந்தைய சரிபார்ப்பி உள்ளமைவு](#-2--implement-a-middleware-for-the-server)
பயன்படுத்துகிறது `required_scopes=["Admin.Write"]` முழு endpoint-க்குமான scope-ஐ. இதை மாற்றி
வேறு scope-ஐக் கட்டாயமாக்கவும். இது ஒவ்வொரு கருவிக்குமான அனுமதி சரிபார்ப்பு அல்ல.

Host மற்றும் Origin சரிபார்ப்புடன் சேவையகத்தை உள்ளகமாக இயக்கவும்:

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

இந்த Node HTTP கையாளி, ஒவ்வொரு கோரிக்கையையும் அனுப்புவதற்கு முன் டோக்கனைச் சரிபார்க்கிறது.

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

கையாளி பயன்படுத்துவது `verifyToken`என்பதைத் தொடர்ந்து, முன்கூட்டியே வரையறுக்கப்பட்ட சில கற்பித்தல் பயனர்களின்
பட்டியலையும் `User.Read` வரம்பையும் சரிபார்க்கிறது. உண்மையான பயன்பாட்டுக்கு, ஒவ்வொரு செயல்பாட்டுக்கும் பொருத்தமான நம்பகமான அடையாளத் தரவும் அங்கீகார விதிகளும் தேவை.
கிளையன்ட் உருவாக்கிய JWT-ஐ உள்ளூர் கையாளிக்கு அனுப்புகிறது:

அடுத்து, குறிப்பிட்ட MCP கருவிக்கான அங்கீகாரத்தைச் சரிபார்க்கவும்.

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

-3- MCP-இல் RBAC-ஐச் சேர்த்தல்

### அங்கீகாரம் கருவி, வளம் அல்லது தூண்டுதலுக்கு ஏற்பவும் மாற வேண்டியிருக்கலாம். இந்த

எடுத்துக்காட்டு, ஒரு பங்கினை நேரடியாக அல்லாமல் டோக்கனின் வரம்பைச் சரிபார்க்கிறது. பங்கு அடிப்படையிலான அமைப்புக்கு, பங்குகளுக்கும் அனுமதிகளுக்கும் இடையிலான நம்பகமான தொடர்பையும்
வரையறுக்க வேண்டும். Python SDK, சரிபார்க்கப்பட்ட அணுகல் டோக்கனை கருவிக் கையாளியில் கிடைக்கச் செய்கிறது:
மேலே உள்ள TypeScript கையாளி,
முழு முனைப்புள்ளிக்காகச் சரிபார்க்கிறது; ஒவ்வொரு கருவிக்கும் தனித்தனியான அங்கீகாரத்தைச் செயல்படுத்தவில்லை. அந்த முனைப்புள்ளிச் சரிபார்ப்பை மட்டும் நம்பாமல், சிறப்புரிமை தேவைப்படும் எந்தச் செயலையும் செய்வதற்கு முன், கோரிக்கைக்கேற்ற சரிபார்ப்பைச் சேர்க்கவும்.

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

சுருக்கமாக `User.Read` கீழே உள்ள பயிற்சிகளில் அங்கீகாரம் மற்றும் வரம்பு சரிபார்ப்புகளைச் செயல்படுத்திப் பாருங்கள்.
பயிற்சி 1: தாங்கி நற்சான்றைப் பயன்படுத்தி MCP சேவையகத்தையும் கிளையன்ட்டையும் உருவாக்குதல்
தலைப்புகள் வழியாக நற்சான்றுகளை அனுப்புவது குறித்து நீங்கள் கற்றுக்கொண்டவற்றை இங்கே பயன்படுத்துவீர்கள்.
தீர்வு 1

### தீர்வு 1

பயிற்சி 2: பயிற்சி 1-இல் உள்ள தீர்வை JWT பயன்படுத்தும் வகையில் மேம்படுத்துதல்

## முதல் தீர்வை எடுத்துக்கொண்டு, இந்த முறை அதை மேம்படுத்துவோம்.

உள்ளூரில் நிலையாக அமைக்கப்பட்ட தாங்கி நற்சான்றை JWT பயிற்சியால் மாற்றவும்.

## தீர்வு 2

[தீர்வு 2](./code/README.md)

## சவால்

“MCP-இல் RBAC-ஐச் சேர்த்தல்” பகுதியில் உள்ளதைப் போல ஒவ்வொரு கருவிக்கும் வரம்புச் சரிபார்ப்புகளைச் சேர்க்கவும். பங்கு அடிப்படையிலான அணுகல் கட்டுப்பாட்டுக்கு, பங்குகளுக்கும் அனுமதிகளுக்கும் இடையிலான நம்பகமான தொடர்பையும் வரையறுத்து அமல்படுத்தவும். 

சுருக்கம்

## இந்தப் பாடம் அங்கீகாரம், அனுமதியளித்தல், JSON Web Tokens

[மற்றும் பங்கு அடிப்படையிலான அணுகல் கட்டுப்பாடு](./solution/README.md)

## ஆகியவற்றை அறிமுகப்படுத்துகிறது. உள்ளூர் எடுத்துக்காட்டுகள் கற்பித்தலுக்கான கருவிகள்;

உற்பத்திச் சூழலுக்கான அடையாளம் மற்றும் அங்கீகாரக் கட்டுப்பாடுகளுக்கு மாற்றாக அவற்றைப் பயன்படுத்த முடியாது.
தனிப்பயன் JWT-கள் மூலம் வலுவான அடித்தளத்தை உருவாக்கியுள்ளோம். ஆனால், விரிவடையும்போது, தரநிலைகளை அடிப்படையாகக் கொண்ட அடையாள மாதிரியை நோக்கி நகர்கிறோம். Entra அல்லது Keycloak போன்ற IdP-ஐ ஏற்றுக்கொள்வதன் மூலம், டோக்கன் வழங்குதல், சரிபார்த்தல், வாழ்க்கைச் சுழற்சி மேலாண்மை ஆகியவற்றை நம்பகமான தளத்திடம் ஒப்படைக்கலாம் — இதனால் பயன்பாட்டுத் தர்க்கம் மற்றும் பயனர் அனுபவத்தில் கவனம் செலுத்தலாம்.

## அதற்காக, எங்களிடம் மேலும் ஒரு

மேம்பட்ட Entra அத்தியாயம் உள்ளது (உங்கள் புரிதலைச் சரிபார்க்கவும்),
அங்கீகாரத்துக்கும் அனுமதியளித்தலுக்கும் என்ன வேறுபாடு? (ஒரு டோக்கரை வைத்திருப்பதால், அழைப்பாளர் எல்லாக் கருவிகளையும் பயன்படுத்தலாம் என்று அர்த்தமா?)அங்கீகாரம் அழைப்பாளர் யார் என்பதை உறுதிப்படுத்துகிறது. அனுமதியளித்தல், அந்த அழைப்பாளர் என்ன செய்யலாம் என்பதைத் தீர்மானிக்கிறது. ஒவ்வொரு கருவிக்கும் அனுமதியைச் சரிபார்க்கவும்; டோக்கர் மட்டும் எல்லாச் செயல்பாடுகளுக்குமான அணுகலை வழங்காது.
அடுத்து என்ன

அடுத்து:

MCP-க்கான OAuth [அதைத் தொடர்ந்து](../../05-AdvancedTopics/mcp-security-entra/README.md)

## Microsoft Entra பாதுகாப்பு

1. விருப்பத்தேர்வு:
2. பிற MCP ஹோஸ்ட்களை அமைத்தல்

MCP ஹோஸ்ட் அல்ல
பிற MCP ஹோஸ்ட்களை அமைத்தல்
விருப்பத்தேர்வு:

## அடுத்து:

- MCP-க்கான OAuth [அதைத் தொடர்ந்து](../../05-AdvancedTopics/mcp-oauth2-demo/README.md),
  Microsoft Entra பாதுகாப்பு [பிற MCP ஹோஸ்ட்களை அமைத்தல்](../../05-AdvancedTopics/mcp-security-entra/README.md).
- அடுத்து: [MCP-க்கான OAuth](../12-mcp-hosts/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**மறுப்பு**:
இந்த ஆவணம் AI மொழிபெயர்ப்பு சேவை [Co-op Translator](https://github.com/Azure/co-op-translator) பயன்படுத்தி மொழிபெயர்க்கப்பட்டுள்ளது. நாங்கள் துல்லியத்திற்காக முயற்சி செய்துள்ளோம், ஆனால் தானாக செய்யப்படும் மொழிபெயர்ப்புகளில் பிழைகள் அல்லது தவறுகள் இருக்கலாம் என்பதை கவனத்தில் கொள்ளவும். அசல் ஆவணம் அதன் தாய்மொழியில் அதிகாரப்பூர்வ ஆதாரமாக கருதப்பட வேண்டும். முக்கியமான தகவல்களுக்கு, தொழில்நுட்பமான மனித மொழிபெயர்ப்பு பரிந்துரைக்கப்படுகிறது. இந்த மொழிபெயர்ப்பைப் பயன்படுத்துவதால் ஏற்படும் எந்த தவறான புரிதல்கள் அல்லது தவறான விளக்கத்திற்கும் நாங்கள் பொறுப்பில்வில்லை.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->