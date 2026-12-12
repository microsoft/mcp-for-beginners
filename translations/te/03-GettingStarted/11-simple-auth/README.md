# సరళమైన ప్రామాణీకరణ

ఈ పాఠం లక్ష్యంగా చేసుకున్నది [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**స్థాయి:** మధ్యస్థం. **అంచనా సమయం:** సెటప్ సమయం మినహాయించి 60–120 నిమిషాలు.
**ముందస్తు అవసరం:** [MCP security](../../02-Security/README.md) మరియు పనిచేస్తున్న
స్థానిక MCP సర్వర్.

**పాఠ్య క్రమం:** [మునుపటి: MCP security](../../02-Security/README.md) |
[తర్వాత: MCP కోసం OAuth](../../05-AdvancedTopics/mcp-oauth2-demo/README.md).

ఈ పాఠం OAuth పాఠానికి ముందు క్రెడెన్షియల్స్ మరియు టోకెన్ ధృవీకరణను పరిచయం చేస్తుంది.
ఆథరైజేషన్ సర్వర్ యాక్సెస్ టోకెన్లను జారీ చేస్తుంది; MCP సర్వర్
రిసోర్స్ సర్వర్‌గా ఉండి, యాక్సెస్ మంజూరు చేయడానికి ముందు వాటిని ధృవీకరిస్తుంది. Python ఉదాహరణకు
బాహ్య ఇష్యూర్ అవసరం. TypeScript ఉదాహరణలు స్థానిక బోధనా
క్రెడెన్షియల్స్‌ను ఉపయోగిస్తాయి; అవి పూర్తి OAuth అమలు కావు.

## ప్రామాణీకరణ అంటే ఏమిటి?

Auth అనేది authentication మరియు authorizationలకు సంక్షిప్త రూపం. మనం రెండు పనులు చేయాలి:

- **గుర్తింపును నిర్ధారించడం** అంటే అభ్యర్థన చేస్తున్న వ్యక్తి ఎవరో గుర్తించడం.
- **అనుమతుల నిర్ధారణ**, అంటే వినియోగదారు తాను కోరుతున్న నిర్దిష్ట వనరులను, ఉదాహరణకు ఈ ఆర్డర్లు లేదా ఉత్పత్తులను, పొందవచ్చా అని తెలుసుకోవడం. అలాగే కంటెంట్‌ను చదవడానికి అనుమతి ఉండి, తొలగించడానికి లేకపోవచ్చా అనేది కూడా ఇందులో భాగమే.

## క్రెడెన్షియల్స్: మనం ఎవరమో సిస్టమ్‌కు చెప్పే విధానం

క్లయింట్ సర్వర్‌కు క్రెడెన్షియల్‌ను అందిస్తుంది. ఉదాహరణకు పాస్‌వర్డ్, API
కీ లేదా యాక్సెస్ టోకెన్. API కీ లేదా బేరర్ టోకెన్ తప్పనిసరిగా
నిర్దిష్ట వ్యక్తిని గుర్తించదు.

దీన్ని ఇలా "Authorization" అనే హెడర్ ద్వారా పంపుతారు:

```http
Authorization: Bearer secret123
```

ఇది బొమ్మ కోసం చూపిన బేరర్ క్రెడెన్షియల్; HTTP Basic authentication కాదు. Basic‌లో వేరే హెడర్ రూపం ఉంటుంది, `Authorization: Basic <base64(username:password)>`. నిజమైన అప్లికేషన్‌లో ఈ రెండు రకాల రహస్య విలువలనూ కోడ్‌లో ఎప్పుడూ నేరుగా పొందుపరచవద్దు. మొత్తం ప్రక్రియ ఇలా పనిచేస్తుంది:

వినియోగదారు డేటా కోసం క్లయింట్‌ను అడుగుతారు. క్లయింట్ అభ్యర్థనను, దాని
క్రెడెన్షియల్‌ను సర్వర్‌కు పంపుతుంది. సర్వర్ డేటాను తిరిగి ఇస్తుంది లేదా
క్రెడెన్షియల్ చెల్లనప్పుడు 401తో స్పందిస్తుంది.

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

MCP హ్యాండ్లర్ నడవడానికి ముందు ప్రామాణీకరణ లేయర్ క్రెడెన్షియల్స్‌ను తనిఖీ చేస్తుంది.
ఈ [Python అభ్యాసం](#-2--implement-a-middleware-for-the-server) SDKని ఇలా కాన్ఫిగర్ చేస్తుంది:
ఇష్యూఆర్ అందించిన టోకెన్లను ధృవీకరించి, తప్పనిసరిగా `Admin.Write` scope ఉండేలా.
క్రెడెన్షియల్స్ లేని అభ్యర్థనకు 401 ఛాలెంజ్ వస్తుందో లేదో కూడా ఇది తనిఖీ చేస్తుంది.
ఈ [TypeScript క్లయింట్ అభ్యాసం](#-3--send-web-request-with-credential-via-header)
స్థానిక బోధనా సర్వర్‌కు బేరర్ టోకెన్‌ను పంపుతుంది.

Python ప్రాథమిక నమూనాకు బదులుగా `mcp:read` అవసరం; మీరు నడుపుతున్న సర్వర్ కోరే
scopeతో టోకెన్‌ను అభ్యర్థించండి.

క్రెడెన్షియల్స్ లేకపోయినా లేదా చెల్లకపోయినా సర్వర్ 401తో తిరస్కరిస్తుంది. చెల్లుబాటు అయ్యే క్రెడెన్షియల్‌కు
అవసరమైన అనుమతి లేకపోతే 403 రావచ్చు.

## అభ్యాసం: ప్రామాణీకరణను అమలు చేయండి

మనకు తెలిసినదాన్ని తీసుకుని అమలు చేసి చూద్దాం. ప్రణాళిక ఇలా ఉంది:

సర్వర్

- వెబ్ సర్వర్ మరియు MCP ఇన్‌స్టెన్స్‌ను సృష్టించండి.
- సర్వర్ కోసం మిడిల్‌వేర్‌ను అమలు చేయండి.

క్లయింట్ 

- క్రెడెన్షియల్‌తో వెబ్ అభ్యర్థనను హెడర్ ద్వారా పంపండి.

### -1- వెబ్ సర్వర్ మరియు MCP ఇన్‌స్టెన్స్‌ను సృష్టించండి

> [!NOTE]
> TypeScript ఉదాహరణలు ప్రామాణీకరణతో కూడిన, స్వతంత్ర
> అభ్యర్థనల కోసం modular SDK 2.4.0ను `2026-07-28` ఉపయోగిస్తాయి. ప్రారంభ హ్యాండ్‌షేక్
> లేదా ప్రోటోకాల్ సెషన్ ID ఉండదు. చూడండి:
> [MCPలో ఏమి మారింది: 2026-07-28 స్పెసిఫికేషన్](../../01-CoreConcepts/mcp-2026-07-28.md).

మొదటి దశలో, వెబ్ సర్వర్ ఇన్‌స్టెన్స్‌ను మరియు MCP సర్వర్‌ను సృష్టించాలి.

**Python**

Python SDK 2.3.0 ప్రామాణీకరణ ఇంటర్‌ఫేస్‌లతో MCP సర్వర్‌ను సృష్టించి,
దాని stateless HTTP యాప్‌ను నడపండి. వేరే ఎన్విరాన్‌మెంట్‌లో
[ప్రాథమిక నమూనా సెటప్‌ను](./code/basic/python/README.md) లేదా
[పరిష్కార సెటప్‌ను](./solution/python/README.md) అనుసరించండి.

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

ఈ కోడ్‌లో మనం:

- వెరిఫైయర్, అవసరమైన scope, మరియు రక్షిత రిసోర్స్ మెటాడేటాను కాన్ఫిగర్ చేస్తాం.
- గడియార టూల్‌ను నమోదు చేసి, Host మరియు Origin తనిఖీలతో loopbackలో సర్వర్‌ను నడుపుతాం.

**TypeScript**

ఇక్కడ మనం MCP Server ఇన్‌స్టెన్స్‌ను సృష్టిస్తాం.

```typescript
import { createMcpHandler, McpServer } from "@modelcontextprotocol/server";
import { toNodeHandler } from "@modelcontextprotocol/node";
```

ప్రతి అభ్యర్థనకూ కొత్త సర్వర్‌ను రూపొందించడానికి `createMcpHandler` ఉపయోగించండి. అభ్యర్థనను `toNodeHandler`కు ఫార్వర్డ్ చేయడానికి ముందు ప్రామాణీకరించండి; సెషన్ ట్రాన్స్‌పోర్ట్‌లను నిల్వ చేయవద్దు:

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

ఈ హ్యాండ్లర్ ఆధునిక, ప్రతి అభ్యర్థనకు ఒకసారి పనిచేసే HTTPను అందిస్తుంది. ఇది సెషన్‌లను ప్రారంభించదు లేదా స్వతంత్ర GET స్ట్రీమ్‌లను తెరవదు.

తర్వాత, MCP అభ్యర్థనలను నిర్వహించడానికి ముందు వచ్చే క్రెడెన్షియల్‌ను ధృవీకరించండి.

### -2- సర్వర్ కోసం మిడిల్‌వేర్‌ను అమలు చేయండి

ప్రామాణీకరణ లేయర్ `Authorization` హెడర్‌ను తనిఖీ చేస్తుంది; దాంతో అభ్యర్థన
టూల్స్‌ను జాబితా చేయడానికి, రిసోర్స్‌ను చదవడానికి లేదా మరొక MCP ఫీచర్‌ను ఉపయోగించడానికి ముందే తనిఖీ జరుగుతుంది. Python SDK
ఈ లేయర్‌ను అందిస్తుంది; TypeScript ఉదాహరణ తన స్థానిక టోకెన్ తనిఖీని స్వయంగా చేస్తుంది.

**Python**

SDK ప్రామాణీకరణ లేయర్‌ను అందిస్తుంది. సర్వర్ నడుస్తున్నప్పుడు,
క్రెడెన్షియల్ లేని `Authorization` అభ్యర్థనను తనిఖీ చేయండి:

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

క్లయింట్ ప్రామాణీకరణలో విఫలమైనందున ఇక్కడ 401 unauthorized సందేశాన్ని పంపుతాం.

చెల్లని క్రెడెన్షియల్‌కూ 401 Unauthorized రావాలి. అనుమతి లేని చెల్లుబాటు అయ్యే క్రెడెన్షియల్‌కు
403 Forbidden రావచ్చు. SDK వెరిఫైయర్‌ను కాన్ఫిగర్ చేయండి:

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

పరిష్కారంలోని `JWTVerifier` అమలు, ఇష్యూఆర్ యొక్క JWKSను ఉపయోగించి ఇష్యూఆర్,
ఆడియన్స్, సంతకం, గడువు ముగిసే సమయం, అవసరమైన క్లెయిమ్‌లను ధృవీకరిస్తుంది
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

క్రెడెన్షియల్స్‌ను సోర్స్ కోడ్‌లో పెట్టవద్దు. విశ్వసనీయ ఇష్యూఆర్‌ను, దాని కీలను
విశ్వసనీయ డిప్లాయ్‌మెంట్ కాన్ఫిగరేషన్ ద్వారా అమర్చండి.

**TypeScript**

పైన ఉన్న Node HTTP సర్వర్ అభ్యర్థనలను ఫార్వర్డ్ చేయడానికి ముందు క్రెడెన్షియల్స్‌ను తనిఖీ చేస్తుంది.

మనం చేయాల్సింది:

- అందించిన క్రెడెన్షియల్‌ను తనిఖీ చేయడానికి request వేరియబుల్‌లోని `Authorization` ప్రాపర్టీతో పని చేయండి.
- క్రెడెన్షియల్‌ను ధృవీకరించి, అది చెల్లితే అభ్యర్థన కొనసాగనివ్వండి; క్లయింట్ MCP అభ్యర్థన తన పని చేయనివ్వండి (ఉదా., టూల్స్‌ను జాబితా చేయడం, రిసోర్స్ చదవడం లేదా ఇతర MCP సంబంధిత పని).

మొదట, సర్వర్ ప్రారంభంలో సర్వర్ వైపు బోధనా టోకెన్‌ను తప్పనిసరి చేయండి:

```typescript
const token = process.env.MCP_TOKEN;
if (!token) throw new Error("Set MCP_TOKEN before starting the server");
```

తర్వాత, అభ్యర్థనలోని క్రెడెన్షియల్‌ను పోల్చి, అది లేకపోయినా చెల్లకపోయినా తిరస్కరించండి:

```typescript
const supplied = Buffer.from(req.headers.authorization ?? "");
if (supplied.length !== expected.length || !timingSafeEqual(supplied, expected)) {
  res.writeHead(401, { "WWW-Authenticate": 'Bearer realm="local-mcp-lesson"' }).end("Unauthorized");
  return;
}
```

చెల్లని క్రెడెన్షియల్‌కు 401 వస్తుంది. ఒక ఆపరేషన్‌కు తగినంత అనుమతి లేని చెల్లుబాటు అయ్యే క్రెడెన్షియల్‌కు 403 వస్తుంది.

అంగీకరించిన అభ్యర్థన MCP హ్యాండ్లర్‌కు చేరుతుంది:

```typescript
// Only authenticated requests reach this adapter.
await handler(req, res);
```

క్లయింట్ పంపుతుందని ఆశిస్తున్న క్రెడెన్షియల్‌ను తనిఖీ చేసే మిడిల్‌వేర్‌ను అంగీకరించేలా వెబ్ సర్వర్‌ను సెటప్ చేశాం. మరి క్లయింట్ సంగతేంటి?

### -3- హెడర్ ద్వారా క్రెడెన్షియల్‌తో వెబ్ అభ్యర్థనను పంపండి

క్లయింట్ క్రెడెన్షియల్‌ను హెడర్ ద్వారా పంపుతోందని నిర్ధారించుకోవాలి. ఇందుకోసం MCP క్లయింట్‌ను ఉపయోగించబోతున్నాం కాబట్టి, అది ఎలా చేయాలో తెలుసుకోవాలి.

**Python**

క్లయింట్‌లో, క్రెడెన్షియల్ ఉన్న హెడర్‌ను ఇలా పంపాలి:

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

మనం HTTP క్లయింట్ యొక్క `headers` ప్రాపర్టీని ఇలా నింపుతున్నామని గమనించండి `headers={"Authorization": f"Bearer {token}"}`. Python SDK 2.xలో, హెడర్లు, టైమ్‌అవుట్‌లు, ఆథ్‌లను మీరు `httpx2.AsyncClient` కు అందించే దానిలో కాన్ఫిగర్ చేస్తారు `streamable_http_client`.

**TypeScript**

దీన్ని రెండు దశల్లో చేయవచ్చు:

1. మన క్రెడెన్షియల్‌తో కాన్ఫిగరేషన్ ఆబ్జెక్ట్‌ను నింపండి.
2. కాన్ఫిగరేషన్ ఆబ్జెక్ట్‌ను ట్రాన్స్‌పోర్ట్‌కు పంపండి.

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

పైన మనం ఒక `options` ఆబ్జెక్ట్‌ను సృష్టించి, మన హెడర్లను `requestInit` ప్రాపర్టీ కింద ఉంచాల్సి వచ్చిందని ఇక్కడ చూడవచ్చు.

ముఖ్యమైనది: అయితే, దీన్ని ఇక్కడి నుంచి ఎలా మెరుగుపరచాలి? ప్రస్తుత అమలులో కొన్ని సమస్యలు ఉన్నాయి. కనీసం HTTPS లేకుండా ఇలా క్రెడెన్షియల్‌ను పంపడం చాలా ప్రమాదకరం. HTTPS ఉన్నా క్రెడెన్షియల్ దొంగిలించబడవచ్చు. అందుకే టోకెన్‌ను సులభంగా రద్దు చేయగలిగే వ్యవస్థతో పాటు, అది ప్రపంచంలో ఎక్కడి నుంచి వస్తోంది, అభ్యర్థనలు మరీ తరచుగా వస్తున్నాయా వంటి అదనపు తనిఖీలు అవసరం (బాట్‌లా ప్రవర్తించడం)సంక్షిప్తంగా చెప్పాలంటే, పరిగణించాల్సిన అంశాలు చాలా ఉన్నాయి. 

ఈ స్థానిక ఉదాహరణ నేర్చుకోవడానికి ఒక ప్రారంభ స్థానం మాత్రమే; ఇది ప్రొడక్షన్
ప్రామాణీకరణ రూపకల్పన కాదు. తర్వాత JSON Web Token (JWT) ఫార్మాట్‌ను, టోకెన్ ఆధారిత రూపకల్పనకు అవసరమైన
అదనపు తనిఖీలను పరిశీలించండి.

## JSON Web Tokens, JWT

JWTలో క్లెయిమ్‌లు ఉంటాయి. గ్రహీత దాని సమగ్రతను తనిఖీ చేయగలిగేలా సాధారణంగా
దానిపై సంతకం చేస్తారు. JWT ఒక్కటే అభ్యర్థిస్తున్న వ్యక్తిని ప్రామాణీకరించదు లేదా సురక్షితమైన
అనుమతులను హామీ ఇవ్వదు:

- **ఉపయోగించే ముందు ధృవీకరించండి.** సంతకం, అనుమతించిన అల్గారిథమ్, ఇష్యూఆర్,
  ఆడియన్స్, గడువు ముగిసే సమయం, అలాగే మీ విధానం కోరే ఇతర క్లెయిమ్‌లను తనిఖీ చేయండి. టోకెన్‌ను డీకోడ్ చేయడం
  ధృవీకరణ కాదు.
- **యాక్సెస్‌ను పరిమితం చేయండి.** ప్రతి ఆపరేషన్‌కు scopes లేదా rolesను తనిఖీ చేయండి. క్లెయిమ్‌లు
  అనుమతులను స్వయంచాలకంగా అమలు చేయవు; సంతకం చేసిన పేలోడ్ తప్పనిసరిగా
  ఎన్‌క్రిప్ట్ అయి ఉండాల్సిన అవసరం లేదు.
- **క్రెడెన్షియల్స్‌ను రక్షించండి.** స్థానిక loopback వెలుపల HTTPS ఉపయోగించండి, టోకెన్లను పంచుకోవడం నివారించండి,
  అప్లికేషన్‌కు తగిన తక్కువ గడువు ఉండేలా చూడండి.
- **రద్దు చేసే విధానాన్ని రూపొందించండి.** స్వయం-సంపూర్ణ టోకెన్‌లో రద్దు లేదా
  ఇంట్రోస్పెక్షన్ సౌకర్యం స్వయంచాలకంగా ఉండదు. వీటికి ఐడెంటిటీ సిస్టమ్
  మరియు రిసోర్స్ సర్వర్ మద్దతు అవసరం.

ఐడెంటిటీ ప్రొవైడర్లు OAuth మరియు OpenID Connect
ఫ్లోలలో భాగంగా టోకెన్లను జారీ చేయవచ్చు. ఈ స్థానిక అభ్యాసం టోకెన్ పని విధానాన్ని మాత్రమే చూపిస్తుంది; ఇది పూర్తి OAuth ఫ్లో కాదు.

## JWT ధృవీకరణను పరిశీలించడం

అత్యున్నత స్థాయిలో మనం చేయాల్సిన మార్పులు ఇవి:

- **JWT టోకెన్‌ను రూపొందించడం నేర్చుకోండి** దాన్ని క్లయింట్ నుంచి సర్వర్‌కు పంపడానికి సిద్ధం చేయండి.
- **JWT టోకెన్‌ను ధృవీకరించండి**, అది చెల్లితే, క్లయింట్‌కు మన వనరులను అందించండి.
- **టోకెన్ నిల్వను సురక్షితం చేయండి**. ఈ టోకెన్‌ను ఎలా నిల్వ చేయాలో నిర్ణయించండి.
- **రూట్‌లను రక్షించండి**. రూట్‌లను రక్షించాలి; మన సందర్భంలో రూట్‌లతో పాటు నిర్దిష్ట MCP ఫీచర్‌లనూ రక్షించాలి.
- **టోకెన్ పునరుద్ధరణను పరిగణించండి**. ప్రొడక్షన్ ఐడెంటిటీ సిస్టమ్ రిఫ్రెష్ టోకెన్లను జారీ చేసి వాటిని
  మారుస్తూ ఉండవచ్చు; ఈ స్థానిక అభ్యాసంలో ఆ ఫ్లో అమలు చేయబడదు.

### -1- JWT టోకెన్‌ను రూపొందించండి

ముందుగా, JWT టోకెన్‌లో ఈ భాగాలు ఉంటాయి:

- **హెడర్**, ఉపయోగించిన అల్గారిథమ్ మరియు టోకెన్ రకం.
- **పేలోడ్**, sub వంటి క్లెయిమ్‌లు (టోకెన్ సూచించే వినియోగదారు లేదా ఎంటిటీ. ప్రామాణీకరణ సందర్భంలో ఇది సాధారణంగా వినియోగదారు ID), exp (దాని గడువు ఎప్పుడు ముగుస్తుందో) role (పాత్ర)
- **సంతకం**, రహస్య లేదా ప్రైవేట్ కీతో సంతకం చేయబడుతుంది.

దీనికోసం, హెడర్ మరియు పేలోడ్‌ను రూపొందించి, వాటి నుంచి ఎన్‌కోడ్ చేసిన టోకెన్‌ను తయారు చేయాలి.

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

పైనున్న కోడ్‌లో మనం:

- రూపొందించిన RSA ప్రైవేట్ కీతో RS256 ఉపయోగించి టోకెన్‌పై సంతకం చేశాం.
- ఇష్యూఆర్, ఆడియన్స్, సబ్జెక్ట్, క్లయింట్ ID, scope, జారీ సమయం, గడువు
  క్లెయిమ్‌లను జోడించి, సంబంధిత పబ్లిక్ కీతో టోకెన్‌ను ధృవీకరించాం.

**TypeScript**

ఇక్కడ JWT టోకెన్‌ను రూపొందించడంలో సహాయపడే కొన్ని డిపెండెన్సీలు అవసరం.
సెటప్ కోసం [TypeScript పరిష్కార మార్గదర్శిని](./solution/typescript/README.md) అనుసరించండి.
దాని జనరేటర్ `.env.token` ను భర్తీ చేస్తుంది; టోకెన్‌ను ముద్రించదు లేదా
ను మార్చదు `.env`. టోకెన్‌ను పంచుకోవద్దు లేదా ఫైల్‌ను commit చేయవద్దు.
POSIX సిస్టమ్‌లలో, రాయడానికి ముందు జనరేటర్ కొత్త మరియు ఇప్పటికే ఉన్న టోకెన్ ఫైళ్లకు
యజమానికి మాత్రమే యాక్సెస్ ఉండేలా పరిమితం చేస్తుంది. Windowsలో ఫైల్ ACLను మీరే పరిమితం చేయండి;
POSIX మోడ్ బిట్‌లు Windows ACL రక్షణను అందించవు.

డిపెండెన్సీలు

```sh

npm install jsonwebtoken
npm install --save-dev @types/jsonwebtoken
```

ఇప్పుడు ఇవన్నీ సిద్ధంగా ఉన్నాయి కాబట్టి, హెడర్ మరియు పేలోడ్‌ను సృష్టించి, వాటి ద్వారా ఎన్‌కోడ్ చేసిన టోకెన్‌ను రూపొందిద్దాం.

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

ఈ టోకెన్:

HS256తో సంతకం చేయబడింది
1 గంటపాటు చెల్లుతుంది
sub, name, admin, iat, exp వంటి క్లెయిమ్‌లను కలిగి ఉంటుంది.

### -2- టోకెన్‌ను ధృవీకరించండి

టోకెన్‌ను ధృవీకరించాలి కూడా. క్లయింట్ పంపేది నిజంగా చెల్లుబాటు అయ్యేదేనని నిర్ధారించడానికి సర్వర్‌లో ఇది చేయాలి. టోకెన్ నిర్మాణాన్ని తనిఖీ చేయడం నుంచి దాని చెల్లుబాటును నిర్ధారించడం వరకు అనేక తనిఖీలు చేయాలి. వినియోగదారు మీ సిస్టమ్‌లో ఉన్నారా వంటి అదనపు తనిఖీలను కూడా జోడించమని ప్రోత్సహిస్తున్నాం.

టోకెన్‌ను ధృవీకరించడానికి, దాన్ని చదవగలిగేలా డీకోడ్ చేసి, ఆపై దాని చెల్లుబాటును తనిఖీ చేయాలి:

**Python**

```python
# After defining demonstrate() from the JWT lab:
claims = demonstrate()
print(claims)
```

ఈ `demonstrate` ఫంక్షన్ పబ్లిక్ కీతో సంతకాన్ని ధృవీకరించి,
కాన్ఫిగర్ చేసిన క్లెయిమ్‌లను తనిఖీ చేస్తుంది. ధృవీకరణ విఫలమైతే మినహాయింపు వస్తుంది.

**TypeScript**

ఇక్కడ మనం `jwt.verify` ను పిలిచి టోకెన్ డీకోడ్ చేసిన రూపాన్ని పొందాలి; ఆపై దాన్ని మరింత విశ్లేషించవచ్చు. ఈ కాల్ విఫలమైతే, టోకెన్ నిర్మాణం తప్పుగా ఉందని లేదా అది ఇకపై చెల్లదని అర్థం. 

```typescript
const claims = verifyToken(token);
if (!claims) throw new Error("Invalid or expired token");
```

గమనిక: ముందే చెప్పినట్లు, ఈ టోకెన్ మన సిస్టమ్‌లోని వినియోగదారునే సూచిస్తోందని, ఆ వినియోగదారుకు క్లెయిమ్ చేసిన హక్కులు ఉన్నాయని నిర్ధారించడానికి అదనపు తనిఖీలు చేయాలి.

తర్వాత, RBAC అని కూడా పిలిచే పాత్ర ఆధారిత యాక్సెస్ నియంత్రణను పరిశీలిద్దాం.

## పాత్ర ఆధారిత యాక్సెస్ నియంత్రణను జోడించడం

వేర్వేరు పాత్రలకు వేర్వేరు అనుమతులు ఉండాలని తెలియజేయడం దీని ఉద్దేశం. ఉదాహరణకు, నిర్వాహకుడు అన్నీ చేయగలడని, సాధారణ వినియోగదారు చదవడం/మరియు రాయడం చేయగలడని, అతిథి చదవడం మాత్రమే చేయగలడని అనుకుందాం. అందువల్ల, సాధ్యమైన కొన్ని అనుమతి స్థాయిలు ఇవి:

- Admin.Write 
- User.Read
- Guest.Read

పాత్రలు మరియు OAuth scopes ఒకటే కావు: ఐడెంటిటీ సిస్టమ్ పాత్రలను
scopesకు మ్యాప్ చేయవచ్చు; అయితే కింది ఉదాహరణలు ఆ మ్యాపింగ్‌ను అమలు చేయకుండా
scopesనే తనిఖీ చేస్తాయి. ఎండ్‌పాయింట్ స్థాయి తనిఖీ ప్రతి అభ్యర్థనకూ వర్తిస్తుంది; మరింత సూక్ష్మమైన
అనుమతులను ఒక్కో ఆపరేషన్‌కు కూడా అమలు చేయాలి.

**Python**

ఈ [మునుపటి వెరిఫైయర్ కాన్ఫిగరేషన్](#-2--implement-a-middleware-for-the-server)
ఎండ్‌పాయింట్ మొత్తానికి `required_scopes=["Admin.Write"]` ను ఉపయోగిస్తుంది. వేరే scope అవసరమయ్యేలా ఈ
సెట్టింగ్‌ను మార్చండి. ఇది ఒక్కో టూల్‌కు చేసే అనుమతి తనిఖీ కాదు.

Host మరియు Origin ధృవీకరణతో సర్వర్‌ను స్థానికంగా నడపండి:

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

ఈ Node HTTP హ్యాండ్లర్ ప్రతి అభ్యర్థనను ఫార్వర్డ్ చేయడానికి ముందు టోకెన్‌ను తనిఖీ చేస్తుంది.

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

హ్యాండ్లర్ ఉపయోగించేది `verifyToken`, ఆపై హార్డ్‌కోడ్ చేసిన బోధనా-వినియోగదారుల చిన్న జాబితాను
మరియు `User.Read` స్కోప్‌ను తనిఖీ చేస్తుంది. నిజమైన అప్లికేషన్‌కు విశ్వసనీయ గుర్తింపు
డేటా మరియు ప్రతి ఆపరేషన్‌కు తగిన అధీకరణ నియమాలు అవసరం.

క్లయింట్ రూపొందించిన JWTని స్థానిక హ్యాండ్లర్‌కు పంపుతుంది:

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

తర్వాత, నిర్దిష్ట MCP సాధనం కోసం అధీకరణను తనిఖీ చేయండి.

### -3- MCPకు RBACను జోడించండి

సాధనం, వనరు లేదా ప్రాంప్ట్‌ను బట్టి అధీకరణ కూడా మారాల్సి రావచ్చు. ఈ
ఉదాహరణ నేరుగా పాత్రను కాకుండా టోకెన్ స్కోప్‌ను తనిఖీ చేస్తుంది. పాత్ర-ఆధారిత వ్యవస్థకు
పాత్రల నుంచి అనుమతులకు విశ్వసనీయ మ్యాపింగ్ కూడా అవసరం. Python SDK
సాధన హ్యాండ్లర్‌లో ధృవీకరించిన యాక్సెస్ టోకెన్‌ను అందుబాటులో ఉంచుతుంది:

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

పైన ఉన్న TypeScript హ్యాండ్లర్ `User.Read` మొత్తం ఎండ్‌పాయింట్‌కు
తనిఖీ చేస్తుంది; ఇది ప్రతి సాధనానికి విడివిడిగా అధీకరణను అమలు చేయదు. ఆ ఎండ్‌పాయింట్
తనిఖీ ఒక్కదానిపై ఆధారపడకుండా, ప్రత్యేక హక్కులు అవసరమైన ఏదైనా ఆపరేషన్‌ను
చేపట్టే ముందు అభ్యర్థన-నిర్దిష్ట తనిఖీని జోడించండి.

### సారాంశం

క్రింది అభ్యాసాల్లో ప్రామాణీకరణ మరియు స్కోప్ తనిఖీలను అమలు చేసి చూడండి.

## అభ్యాసం 1: బేరర్ క్రెడెన్షియల్ ఉపయోగించి MCP సర్వర్ మరియు క్లయింట్‌ను రూపొందించండి

హెడర్‌ల ద్వారా క్రెడెన్షియల్‌లను పంపడం గురించి మీరు నేర్చుకున్న విషయాలను ఇక్కడ ఉపయోగిస్తారు.

## పరిష్కారం 1

[పరిష్కారం 1](./code/README.md)

## అభ్యాసం 2: అభ్యాసం 1లోని పరిష్కారాన్ని JWT ఉపయోగించేలా అప్‌గ్రేడ్ చేయండి

మొదటి పరిష్కారాన్ని తీసుకుని, ఈసారి దాన్ని మెరుగుపరుద్దాం. 

స్థానిక స్థిర బేరర్ క్రెడెన్షియల్‌ను JWT అభ్యాసంతో భర్తీ చేయండి.

## పరిష్కారం 2

[పరిష్కారం 2](./solution/README.md)

## సవాలు

"MCPకు RBACను జోడించండి" విభాగంలోని వాటిలా ప్రతి సాధనానికి స్కోప్ తనిఖీలను జోడించండి. పాత్ర-ఆధారిత
యాక్సెస్ నియంత్రణ కోసం, విశ్వసనీయ పాత్ర-అనుమతి మ్యాపింగ్‌ను కూడా నిర్వచించి అమలు చేయండి.

## సారాంశం

ఈ పాఠం ప్రామాణీకరణ, అధీకరణ, JSON Web Tokens ((JWTలు)),
మరియు పాత్ర-ఆధారిత యాక్సెస్ నియంత్రణ ((RBAC))ను పరిచయం చేస్తుంది. స్థానిక ఉదాహరణలు బోధనా సాధనాలు మాత్రమే;
ఉత్పత్తి వాతావరణంలో అవసరమైన గుర్తింపు మరియు అధీకరణ నియంత్రణలకు ఇవి ప్రత్యామ్నాయం కావు.

కస్టమ్ JWTలతో మేము బలమైన పునాదిని నిర్మించాం, కానీ విస్తరిస్తున్న కొద్దీ, ప్రమాణాల-ఆధారిత గుర్తింపు నమూనా వైపు వెళ్తున్నాం. Entra లేదా Keycloak వంటి IdPను స్వీకరించడం ద్వారా టోకెన్ జారీ, ధృవీకరణ, జీవితచక్ర నిర్వహణను విశ్వసనీయ ప్లాట్‌ఫారమ్‌కు అప్పగించవచ్చు — దాంతో యాప్ లాజిక్ మరియు వినియోగదారు అనుభవంపై దృష్టి పెట్టేందుకు వీలవుతుంది.

దాని కోసం, మాకు మరింత [అధునాతన Entra అధ్యాయం ఉంది](../../05-AdvancedTopics/mcp-security-entra/README.md)

## మీ అవగాహనను తనిఖీ చేసుకోండి

1. ప్రామాణీకరణకు, అధీకరణకు మధ్య తేడా ఏమిటి?
2. టోకెన్ కలిగి ఉండటం వల్ల కాలర్ ప్రతి సాధనాన్ని అమలు చేయవచ్చా?

ప్రామాణీకరణ కాలర్ ఎవరో నిర్ధారిస్తుంది. అధీకరణ ఆ
కాలర్ ఏమి చేయవచ్చో నిర్ణయిస్తుంది. ప్రతి సాధనానికి అధీకరణను తనిఖీ చేయండి; టోకెన్ ఒక్కటే
ప్రతి ఆపరేషన్‌కు యాక్సెస్‌ను మంజూరు చేయదు.

## తర్వాత ఏమిటి

- తర్వాత: [MCP కోసం OAuth](../../05-AdvancedTopics/mcp-oauth2-demo/README.md),
  ఆ తర్వాత [Microsoft Entra భద్రత](../../05-AdvancedTopics/mcp-security-entra/README.md).
- ఐచ్ఛికం: [ఇతర MCP హోస్ట్‌లను సెటప్ చేయండి](../12-mcp-hosts/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**అస్వీకరణ**:
ఈ పత్రం AI అనువాద సేవ [Co-op Translator](https://github.com/Azure/co-op-translator) ఉపయోగించి అనువదించబడింది. మేము ఖచ్చితత్వానికి ప్రయత్నిస్తున్నప్పటికీ, ఆటోమేటెడ్ అనువాదాలు తప్పులు లేదా అసమగ్రతలను కలిగి ఉండవచ్చు. దాని స్వదేశ భాషలో ఉన్న అసలు పత్రాన్ని అధికారం కలిగిన మూలంగా పరిగణించాలి. కీలకమైన సమాచారం కోసం, ప్రొఫెషనల్ మానవ అనువాదాన్ని సిఫారసు చేస్తాము. ఈ అనువాదం ఉపయోగం వల్ల కలిగే ఏవైనా అపార్థాలు లేదా తప్పుదారులు కోసం మేము బాధ్యత వహించము.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->