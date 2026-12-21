# సరళ ప్రామాణీకరణ

ఈ పాఠం లక్ష్యంగా చేసుకున్నది [MCP స్పెసిఫికేషన్ 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**స్థాయి:** మధ్యస్థం. **అంచనా సమయం:** సెటప్ సమయం మినహాయించి 60–120 నిమిషాలు.
**ముందస్తు అవసరం:** [MCP భద్రత](../../02-Security/README.md) మరియు పనిచేస్తున్న
స్థానిక MCP సర్వర్.

**ప్రయాణ క్రమం:** [మునుపటి: MCP భద్రత](../../02-Security/README.md) |
[తదుపరి: MCP కోసం OAuth](../../05-AdvancedTopics/mcp-oauth2-demo/README.md).

ఈ పాఠం OAuth
పాఠానికి ముందు క్రెడెన్షియల్స్ మరియు టోకెన్ ధృవీకరణను పరిచయం చేస్తుంది. ఆథరైజేషన్ సర్వర్ యాక్సెస్ టోకెన్లను జారీ చేస్తుంది; MCP సర్వర్ ఒక
రిసోర్స్ సర్వర్‌గా వాటిని యాక్సెస్ మంజూరు చేయడానికి ముందు ధృవీకరిస్తుంది. Python ఉదాహరణకు బాహ్య ఇష్యూయర్ అవసరం.
TypeScript ఉదాహరణలు స్థానిక బోధనా
క్రెడెన్షియల్స్‌ను ఉపయోగిస్తాయి; అవి సంపూర్ణ OAuth అమలు కావు.

## ప్రామాణీకరణ అంటే ఏమిటి?

Auth అనేది authentication మరియు authorizationకు సంక్షిప్త రూపం. మనం రెండు పనులు చేయాలనేదే దీని భావన:

- **గుర్తింపును నిర్ధారించడం** అభ్యర్థన పంపినవారి గుర్తింపును స్థాపిస్తుంది.
- **అనుమతుల నిర్ధారణ**, అనేది వినియోగదారు వారు అడుగుతున్న నిర్దిష్ట వనరులను—ఉదాహరణకు ఈ ఆర్డర్లు లేదా ఉత్పత్తులు—యాక్సెస్ చేయాలా, లేదా కంటెంట్‌ను చదవడానికి అనుమతి ఉండి తొలగించడానికి అనుమతి లేదా వంటి విషయాలను తెలుసుకునే ప్రక్రియ.

## క్రెడెన్షియల్స్: మనం ఎవరో సిస్టమ్‌కు ఎలా చెబుతాం

క్లయింట్ సర్వర్‌కు క్రెడెన్షియల్‌ను సమర్పిస్తుంది. ఉదాహరణల్లో పాస్‌వర్డ్, API
కీ లేదా యాక్సెస్ టోకెన్ ఉన్నాయి. API కీ లేదా బేరర్ టోకెన్ తప్పనిసరిగా
ఒక నిర్దిష్ట వ్యక్తిని గుర్తించదు.

ఇది "Authorization" అనే హెడర్ ద్వారా పంపబడుతుంది:

```http
Authorization: Bearer secret123
```

ఇది ఉదాహరణ కోసం రూపొందించిన నమూనాలో బేరర్ క్రెడెన్షియల్‌ను చూపుతుంది; HTTP Basic authenticationను కాదు. Basicలో వేరే హెడర్ రూపం ఉంటుంది, `Authorization: Basic <base64(username:password)>`ఇవేవీ నిజమైన అప్లికేషన్‌లో హార్డ్‌కోడ్ చేయకండి. మొత్తం ప్రక్రియ ఈ విధంగా పనిచేస్తుంది:

వినియోగదారు డేటా కోసం క్లయింట్‌ను అడుగుతారు. క్లయింట్ అభ్యర్థనను, తన
క్రెడెన్షియల్‌తో పాటు, సర్వర్‌కు పంపుతుంది. సర్వర్ డేటాను తిరిగి ఇస్తుంది లేదా
క్రెడెన్షియల్ చెల్లకపోతే 401తో స్పందిస్తుంది.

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

MCP హ్యాండ్లర్ అమలయ్యే ముందు ప్రామాణీకరణ లేయర్ క్రెడెన్షియల్స్‌ను తనిఖీ చేస్తుంది.
ఈ [Python అభ్యాసం](#-2--implement-a-middleware-for-the-server) ఈ విధంగా
ఇష్యూయర్ ఇచ్చిన టోకెన్లను ధృవీకరించి, `Admin.Write` స్కోప్
తప్పనిసరి అయ్యేలా SDKని కాన్ఫిగర్ చేస్తుంది. క్రెడెన్షియల్స్ లేని అభ్యర్థనకు 401 ఛాలెంజ్ వస్తుందో లేదో కూడా ఇది తనిఖీ చేస్తుంది.
ఈ [TypeScript క్లయింట్ అభ్యాసం](#-3--send-web-request-with-credential-via-header)
స్థానిక బోధనా సర్వర్‌కు బేరర్ టోకెన్‌ను పంపుతుంది.

Python ప్రాథమిక నమూనాకు బదులుగా `mcp:read` అవసరం; మీరు నడుపుతున్న సర్వర్‌కు అవసరమైన
స్కోప్‌తో టోకెన్‌ను అభ్యర్థించండి.

లేని లేదా చెల్లని క్రెడెన్షియల్స్‌ను సర్వర్ 401తో తిరస్కరిస్తుంది. అనుమతి లేని చెల్లుబాటు అయ్యే క్రెడెన్షియల్‌కు
403 రావచ్చు.

## అభ్యాసం: ప్రామాణీకరణను అమలు చేయండి

మన జ్ఞానాన్ని ఉపయోగించి దీన్ని అమలు చేసి చూద్దాం. ప్రణాళిక ఇదిగో:

సర్వర్

- వెబ్ సర్వర్ మరియు MCP ఇన్‌స్టెన్స్‌ను సృష్టించండి.
- సర్వర్ కోసం మిడిల్‌వేర్‌ను అమలు చేయండి.

క్లయింట్ 

- హెడర్ ద్వారా క్రెడెన్షియల్‌తో వెబ్ అభ్యర్థనను పంపండి.

### -1- వెబ్ సర్వర్ మరియు MCP ఇన్‌స్టెన్స్‌ను సృష్టించండి

> [!NOTE]
> TypeScript ఉదాహరణలు ప్రామాణీకరణ కలిగిన,
> స్వతంత్ర `2026-07-28` అభ్యర్థనలతో modular SDK 2.4.0ను ఉపయోగిస్తాయి. ప్రారంభ హ్యాండ్‌షేక్
> లేదా ప్రోటోకాల్ సెషన్ ID ఉండదు. చూడండి:
> [MCPలో ఏమి మారింది: 2026-07-28 స్పెసిఫికేషన్](../../01-CoreConcepts/mcp-2026-07-28.md).

మొదటి దశలో, వెబ్ సర్వర్ ఇన్‌స్టెన్స్‌ను మరియు MCP సర్వర్‌ను సృష్టించాలి.

**Python**

Python SDK 2.3.0 ప్రామాణీకరణ ఇంటర్‌ఫేస్‌లతో MCP సర్వర్‌ను సృష్టించండి
మరియు దాని stateless HTTP యాప్‌ను నడపండి. వేరే వాతావరణంలో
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

- వెరిఫైయర్, అవసరమైన స్కోప్, మరియు రక్షిత రిసోర్స్ మెటాడేటాను కాన్ఫిగర్ చేస్తాం.
- క్లాక్ టూల్‌ను నమోదు చేసి, Host మరియు Origin తనిఖీలతో loopbackలో సర్వర్‌ను నడుపుతాం.

**TypeScript**

ఇక్కడ మనం MCP సర్వర్ ఇన్‌స్టెన్స్‌ను సృష్టిస్తాం.

```typescript
import { createMcpHandler, McpServer } from "@modelcontextprotocol/server";
import { toNodeHandler } from "@modelcontextprotocol/node";
```

ప్రతి అభ్యర్థన కోసం కొత్త సర్వర్‌ను నిర్మించడానికి `createMcpHandler` ఉపయోగించండి. అభ్యర్థనను `toNodeHandler`కు ఫార్వర్డ్ చేయడానికి ముందు ప్రామాణీకరించండి; సెషన్ ట్రాన్స్‌పోర్ట్‌లను నిల్వ చేయవద్దు:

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

ఈ హ్యాండ్లర్ ఆధునిక, ప్రతి అభ్యర్థనకు వర్తించే HTTPను అందిస్తుంది. ఇది సెషన్‌లను ప్రారంభించదు లేదా స్వతంత్ర GET స్ట్రీమ్‌లను తెరవదు.

తర్వాత, MCP అభ్యర్థనలను నిర్వహించే ముందు వచ్చే క్రెడెన్షియల్‌ను ధృవీకరించండి.

### -2- సర్వర్ కోసం మిడిల్‌వేర్‌ను అమలు చేయండి

ప్రామాణీకరణ లేయర్ `Authorization` హెడర్‌ను తనిఖీ చేస్తుంది; దాని తర్వాతే అభ్యర్థన
టూల్‌లను జాబితా చేయడం, రిసోర్స్‌ను చదవడం లేదా మరొక MCP ఫీచర్‌ను ఉపయోగించడం చేయగలదు. Python SDK
ఈ లేయర్‌ను అందిస్తుంది; TypeScript ఉదాహరణ తన స్థానిక టోకెన్ తనిఖీని స్వయంగా చేస్తుంది.

**Python**

SDK ప్రామాణీకరణ లేయర్‌ను అందిస్తుంది. సర్వర్ నడుస్తున్నప్పుడు,
లేని అభ్యర్థనను తనిఖీ చేయండి: `Authorization` హెడర్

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

క్లయింట్ ప్రామాణీకరణలో విఫలమైనందున ఇక్కడ 401 unauthorized సందేశాన్ని పంపుతున్నాం.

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

పరిష్కారంలోని `JWTVerifier` అమలు, ఇష్యూయర్ యొక్క JWKS ఉపయోగించి ఇష్యూయర్‌ను,
ఆడియన్స్‌ను, సంతకాన్ని, గడువు సమయాన్ని, అవసరమైన క్లెయిమ్‌లను ధృవీకరిస్తుంది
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

క్రెడెన్షియల్స్‌ను సోర్స్ కోడ్‌లో ఉంచకుండా, నమ్మదగిన ఇష్యూయర్‌ను మరియు
దాని కీలను నమ్మదగిన డిప్లాయ్‌మెంట్ కాన్ఫిగరేషన్ ద్వారా సెటప్ చేయండి.

**TypeScript**

పైన ఉన్న Node HTTP సర్వర్ అభ్యర్థనలను ఫార్వర్డ్ చేయడానికి ముందు క్రెడెన్షియల్స్‌ను తనిఖీ చేస్తుంది.

మనకు అవసరమైనవి:

- పంపిన క్రెడెన్షియల్‌ను తనిఖీ చేయడానికి అభ్యర్థన వేరియబుల్‌తో పని చేయడం, దాన్ని `Authorization` ప్రాపర్టీలో చూడడం.
- క్రెడెన్షియల్‌ను ధృవీకరించి, అది చెల్లితే అభ్యర్థనను కొనసాగనివ్వడం; ఆపై క్లయింట్ MCP అభ్యర్థన తగిన పనిని చేయనివ్వడం (ఉదా. టూల్‌లను జాబితా చేయడం, రిసోర్స్‌ను చదవడం లేదా ఇతర MCP సంబంధిత పని).

మొదట, ప్రారంభ సమయంలో సర్వర్-వైపు బోధనా టోకెన్‌ను తప్పనిసరి చేయండి:

```typescript
const token = process.env.MCP_TOKEN;
if (!token) throw new Error("Set MCP_TOKEN before starting the server");
```

తర్వాత, అభ్యర్థనలోని క్రెడెన్షియల్‌ను పోల్చి, అది లేకపోయినా లేదా చెల్లకపోయినా తిరస్కరించండి:

```typescript
const supplied = Buffer.from(req.headers.authorization ?? "");
if (supplied.length !== expected.length || !timingSafeEqual(supplied, expected)) {
  res.writeHead(401, { "WWW-Authenticate": 'Bearer realm="local-mcp-lesson"' }).end("Unauthorized");
  return;
}
```

చెల్లని క్రెడెన్షియల్‌కు 401 వస్తుంది. ఒక చర్యకు సరిపడ అనుమతి లేని చెల్లుబాటు అయ్యే క్రెడెన్షియల్‌కు 403 వస్తుంది.

అంగీకరించిన అభ్యర్థన MCP హ్యాండ్లర్‌కు వెళ్తుంది:

```typescript
// Only authenticated requests reach this adapter.
await handler(req, res);
```

క్లయింట్ పంపుతుందని ఆశిస్తున్న క్రెడెన్షియల్‌ను తనిఖీ చేసే మిడిల్‌వేర్‌ను స్వీకరించేలా వెబ్ సర్వర్‌ను సెటప్ చేశాం. మరి క్లయింట్ సంగతేంటి?

### -3- హెడర్ ద్వారా క్రెడెన్షియల్‌తో వెబ్ అభ్యర్థనను పంపండి

క్లయింట్ హెడర్ ద్వారా క్రెడెన్షియల్‌ను పంపుతోందని నిర్ధారించాలి. ఇందుకోసం MCP క్లయింట్‌ను ఉపయోగించబోతున్నాం కాబట్టి, అది ఎలా చేయాలో తెలుసుకోవాలి.

**Python**

క్లయింట్ కోసం, మన క్రెడెన్షియల్ ఉన్న హెడర్‌ను ఇలా పంపాలి:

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

మనం `headers` ప్రాపర్టీని HTTP క్లయింట్‌లో ఇలా నింపుతున్నామో గమనించండి `headers={"Authorization": f"Bearer {token}"}`. Python SDK 2.xలో హెడర్లు, టైమ్‌అవుట్‌లు, మరియు ప్రామాణీకరణను మీరు పంపే `httpx2.AsyncClient` లో కాన్ఫిగర్ చేస్తారు `streamable_http_client`.

**TypeScript**

దీన్ని రెండు దశల్లో పరిష్కరించవచ్చు:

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

పైన మీరు చూసినట్లుగా, మనం ఒక `options` ఆబ్జెక్ట్‌ను సృష్టించి, మన హెడర్లను దాని `requestInit` ప్రాపర్టీ కింద ఉంచాలి.

ముఖ్యమైనది: అయితే దీన్ని ఇక్కడి నుంచి ఎలా మెరుగుపరచాలి? ప్రస్తుత అమలులో కొన్ని సమస్యలు ఉన్నాయి. కనీసం HTTPS లేకుండా ఇలా క్రెడెన్షియల్‌ను పంపడం చాలా ప్రమాదకరం. HTTPS ఉన్నా క్రెడెన్షియల్ దొంగిలించబడవచ్చు; కాబట్టి టోకెన్‌ను సులభంగా రద్దు చేయగలిగే వ్యవస్థ అవసరం. అలాగే అది ప్రపంచంలోని ఎక్కడి నుంచి వస్తోంది, అభ్యర్థన మరీ తరచుగా జరుగుతోందా వంటి అదనపు తనిఖీలు కూడా అవసరం (బాట్‌లాంటి ప్రవర్తన)సంక్షిప్తంగా చెప్పాలంటే, పరిగణించాల్సిన అంశాలు చాలా ఉన్నాయి. 

ఈ స్థానిక ఉదాహరణ నేర్చుకోవడానికి ఒక ప్రారంభం మాత్రమే; ఇది ఉత్పత్తి-స్థాయి
ప్రామాణీకరణ రూపకల్పన కాదు. తర్వాత JSON Web Token (JWT) ఫార్మాట్‌ను, అలాగే టోకెన్-ఆధారిత రూపకల్పనకు అవసరమైన
అదనపు తనిఖీలను పరిశీలించండి.

## JSON Web Tokens, JWT

JWTలో క్లెయిమ్‌లు ఉంటాయి; దాని సమగ్రతను స్వీకర్త తనిఖీ చేయగలిగేలా సాధారణంగా
దానికి సంతకం చేస్తారు. JWT ఒక్కటే అభ్యర్థన పంపినవారిని ప్రామాణీకరించదు లేదా సురక్షితమైన
అనుమతుల నిర్ధారణకు హామీ ఇవ్వదు:

- **ఉపయోగించే ముందు ధృవీకరించండి.** సంతకం, అనుమతించిన అల్గారిథమ్, ఇష్యూయర్,
  ఆడియన్స్, గడువు, అలాగే మీ విధానం కోరే ఇతర క్లెయిమ్‌లను తనిఖీ చేయండి. టోకెన్‌ను డీకోడ్ చేయడం
  ధృవీకరణ కాదు.
- **యాక్సెస్‌ను పరిమితం చేయండి.** ప్రతి చర్యకు స్కోప్‌లు లేదా పాత్రలను తనిఖీ చేయండి. క్లెయిమ్‌లు
  అనుమతులను స్వయంచాలకంగా అమలు చేయవు; సంతకం చేసిన పేలోడ్ తప్పనిసరిగా
  ఎన్‌క్రిప్ట్ చేయబడి ఉండాల్సిన అవసరం లేదు.
- **క్రెడెన్షియల్స్‌ను రక్షించండి.** స్థానిక loopback వెలుపల HTTPS ఉపయోగించండి, టోకెన్లను పంచుకోకుండా ఉండండి,
  అప్లికేషన్‌కు తగిన స్వల్ప గడువు ఉండేలా చూడండి.
- **రద్దు చేసే విధానాన్ని రూపొందించండి.** స్వతంత్రంగా ఉండే టోకెన్‌లో స్వయంచాలకంగా
  రద్దు లేదా ఇంట్రోస్పెక్షన్ ఉండదు. వీటికి గుర్తింపు వ్యవస్థ
  మరియు రిసోర్స్ సర్వర్ మద్దతు అవసరం.

గుర్తింపు ప్రదాతలు OAuth మరియు OpenID Connect
ప్రవాహాల్లో భాగంగా టోకెన్లను జారీ చేయగలరు. ఈ స్థానిక అభ్యాసం టోకెన్ విధానాన్ని చూపుతుంది; సంపూర్ణ OAuth ప్రవాహాన్ని కాదు.

## JWT ధృవీకరణను పరిశీలించడం

అత్యంత స్థూలంగా చూస్తే, మనం చేయాల్సిన మార్పులు ఇవి:

- **JWT టోకెన్‌ను రూపొందించడం నేర్చుకోవాలి** దాన్ని క్లయింట్ నుంచి సర్వర్‌కు పంపేందుకు సిద్ధం చేయాలి.
- **JWT టోకెన్‌ను ధృవీకరించాలి**, అది చెల్లితే, క్లయింట్‌కు మన వనరులను అందించాలి.
- **టోకెన్ నిల్వను భద్రపరచండి**. ఈ టోకెన్‌ను ఎలా నిల్వ చేస్తామో నిర్ణయించండి.
- **రూట్‌లను రక్షించండి**. రూట్‌లను రక్షించాలి; మన సందర్భంలో రూట్‌లతో పాటు నిర్దిష్ట MCP ఫీచర్‌లనూ రక్షించాలి.
- **టోకెన్ పునరుద్ధరణను పరిగణించండి**. ఉత్పత్తి స్థాయి గుర్తింపు వ్యవస్థ రొటేట్ అయ్యే
  రిఫ్రెష్ టోకెన్లను జారీ చేయవచ్చు; ఈ స్థానిక అభ్యాసంలో ఆ ప్రవాహం అమలు చేయబడదు.

### -1- JWT టోకెన్‌ను రూపొందించండి

ముందుగా, JWT టోకెన్‌లో ఈ భాగాలు ఉంటాయి:

- **హెడర్**, ఉపయోగించిన అల్గారిథమ్ మరియు టోకెన్ రకం.
- **పేలోడ్**, sub వంటి క్లెయిమ్‌లు (టోకెన్ సూచించే వినియోగదారు లేదా ఎంటిటీ. ప్రామాణీకరణ సందర్భంలో ఇది సాధారణంగా వినియోగదారు ID), exp (దాని గడువు ముగిసే సమయం) role (పాత్ర)
- **సంతకం**, సీక్రెట్ లేదా ప్రైవేట్ కీతో సంతకం చేసినది.

దీని కోసం, హెడర్‌, పేలోడ్‌ను రూపొందించి, వాటి ద్వారా ఎన్‌కోడ్ చేసిన టోకెన్‌ను తయారు చేయాలి.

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

- సృష్టించిన RSA ప్రైవేట్ కీతో RS256 ఉపయోగించి టోకెన్‌పై సంతకం చేశాం.
- ఇష్యూయర్, ఆడియన్స్, సబ్జెక్ట్, క్లయింట్ ID, స్కోప్, జారీ సమయం, గడువు
  క్లెయిమ్‌లను జోడించి, ఆపై సంబంధిత పబ్లిక్ కీతో టోకెన్‌ను ధృవీకరించాం.

**TypeScript**

ఇక్కడ JWT టోకెన్‌ను రూపొందించడంలో సహాయపడే కొన్ని డిపెండెన్సీలు అవసరం.
TypeScript పరిష్కార మార్గదర్శిని [అనుసరించి](./solution/typescript/README.md) సెటప్ చేయండి. దాని జనరేటర్
ను భర్తీ చేస్తుంది; టోకెన్‌ను ముద్రించదు లేదా `.env.token` దాన్ని ముద్రించకుండా
సవరించదు `.env`. టోకెన్‌ను పంచుకోవద్దు లేదా ఫైల్‌ను కమిట్ చేయవద్దు.
POSIX సిస్టమ్‌లలో, రాయడానికి ముందు జనరేటర్ కొత్త మరియు ఇప్పటికే ఉన్న టోకెన్ ఫైల్‌లకు
యజమానికి మాత్రమే యాక్సెస్ ఉండేలా పరిమితం చేస్తుంది. Windowsలో ఫైల్ ACLను మీరే పరిమితం చేయండి;
POSIX మోడ్ బిట్‌లు Windows ACL రక్షణను అందించవు.

డిపెండెన్సీలు

```sh

npm install jsonwebtoken
npm install --save-dev @types/jsonwebtoken
```

ఇప్పుడు అవసరమైనవి సిద్ధం చేసుకున్నాం కాబట్టి, హెడర్ మరియు పేలోడ్‌ను సృష్టించి, వాటి ద్వారా ఎన్‌కోడ్ చేసిన టోకెన్‌ను తయారు చేద్దాం.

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
1 గంట వరకు చెల్లుతుంది
sub, name, admin, iat, exp వంటి క్లెయిమ్‌లను కలిగి ఉంటుంది.

### -2- టోకెన్‌ను ధృవీకరించండి

టోకెన్‌ను కూడా ధృవీకరించాలి. క్లయింట్ పంపుతున్నది నిజంగా చెల్లుబాటు అవుతుందో నిర్ధారించడానికి సర్వర్‌లో ఇది చేయాలి. టోకెన్ నిర్మాణం నుంచి దాని చెల్లుబాటు వరకు అనేక అంశాలను తనిఖీ చేయాలి. వినియోగదారు మీ సిస్టమ్‌లో ఉన్నాడో లేదో, ఇంకా మరిన్ని విషయాలనూ తనిఖీ చేయాలని సూచిస్తున్నాం.

టోకెన్‌ను ధృవీకరించడానికి, ముందుగా దాన్ని చదవగలిగేలా డీకోడ్ చేసి, ఆపై దాని చెల్లుబాటును తనిఖీ చేయాలి:

**Python**

```python
# After defining demonstrate() from the JWT lab:
claims = demonstrate()
print(claims)
```

ఈ `demonstrate` ఫంక్షన్ పబ్లిక్ కీతో సంతకాన్ని ధృవీకరించి,
కాన్ఫిగర్ చేసిన క్లెయిమ్‌లను తనిఖీ చేస్తుంది. ధృవీకరణ విఫలమైతే మినహాయింపు వస్తుంది.

**TypeScript**

ఇక్కడ మనం `jwt.verify` ను పిలిచి, టోకెన్ యొక్క డీకోడ్ చేసిన రూపాన్ని పొందాలి; దాన్ని మరింత విశ్లేషించవచ్చు. ఈ కాల్ విఫలమైతే, టోకెన్ నిర్మాణం తప్పుగా ఉందని లేదా అది ఇక చెల్లుబాటు కావడం లేదని అర్థం. 

```typescript
const claims = verifyToken(token);
if (!claims) throw new Error("Invalid or expired token");
```

గమనిక: ఇంతకుముందు చెప్పినట్లుగా, ఈ టోకెన్ మన సిస్టమ్‌లోని వినియోగదారునే సూచిస్తుందో లేదో, అలాగే ఆ వినియోగదారుకు టోకెన్ పేర్కొన్న హక్కులు ఉన్నాయో లేదో నిర్ధారించడానికి అదనపు తనిఖీలు చేయాలి.

తర్వాత, పాత్ర-ఆధారిత యాక్సెస్ నియంత్రణను పరిశీలిద్దాం; దీన్నే RBAC అని కూడా అంటారు.

## పాత్ర-ఆధారిత యాక్సెస్ నియంత్రణను జోడించడం

వేర్వేరు పాత్రలకు వేర్వేరు అనుమతులు ఉన్నాయని తెలియజేయాలన్నదే భావన. ఉదాహరణకు, అడ్మిన్ అన్నీ చేయగలడని, సాధారణ వినియోగదారు చదవగలడని/మరియు అతిథి చదవడం మాత్రమే చేయగలడని అనుకుందాం. అందువల్ల, సాధ్యమైన కొన్ని అనుమతి స్థాయిలు ఇవి:

- Admin.Write 
- User.Read
- Guest.Read

పాత్రలు మరియు OAuth స్కోప్‌లు ఒకటే కావు: గుర్తింపు వ్యవస్థ పాత్రలను
స్కోప్‌లకు మ్యాప్ చేయవచ్చు; అయితే కింది ఉదాహరణలు ఆ మ్యాపింగ్‌ను అమలు చేయకుండా స్కోప్‌లను తనిఖీ చేస్తాయి.
ఎండ్‌పాయింట్ మొత్తానికి వర్తించే తనిఖీ ప్రతి అభ్యర్థనకూ వర్తిస్తుంది; మరింత సూక్ష్మమైన
అనుమతుల నిర్ధారణను ఒక్కో చర్యకు కూడా అమలు చేయాలి.

**Python**

ఈ [మునుపటి వెరిఫైయర్ కాన్ఫిగరేషన్](#-2--implement-a-middleware-for-the-server)
మొత్తం ఎండ్‌పాయింట్ కోసం `required_scopes=["Admin.Write"]` ను ఉపయోగిస్తుంది. వేరే స్కోప్‌ను తప్పనిసరి చేయడానికి ఈ
సెట్టింగ్‌ను మార్చండి. ఇది ఒక్కో టూల్‌కు వర్తించే అనుమతి తనిఖీ కాదు.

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

హ్యాండ్లర్ ఉపయోగించేది `verifyToken`, ఆపై హార్డ్‌కోడ్ చేసిన చిన్న బోధనా-వినియోగదారుల
జాబితాను మరియు `User.Read` స్కోప్‌ను తనిఖీ చేస్తుంది. నిజమైన అప్లికేషన్‌కు విశ్వసనీయ గుర్తింపు
డేటా మరియు ప్రతి ఆపరేషన్‌కు తగిన అనుమతి నియమాలు అవసరం.

క్లయింట్ తాను రూపొందించిన JWTని స్థానిక హ్యాండ్లర్‌కు పంపుతుంది:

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

తర్వాత, నిర్దిష్ట MCP టూల్‌కు అనుమతిని తనిఖీ చేయండి.

### -3- MCPకి RBAC జోడించండి

ప్రతి టూల్, వనరు లేదా ప్రాంప్ట్‌కు అనుమతి భిన్నంగా ఉండాల్సి రావచ్చు. ఈ
ఉదాహరణ నేరుగా పాత్రను కాకుండా టోకెన్ స్కోప్‌ను తనిఖీ చేస్తుంది. పాత్ర-ఆధారిత
వ్యవస్థకు పాత్రల నుంచి అనుమతులకు విశ్వసనీయ మ్యాపింగ్ కూడా అవసరం. Python SDK
ధృవీకరించిన యాక్సెస్ టోకెన్‌ను టూల్ హ్యాండ్లర్‌లో అందుబాటులో ఉంచుతుంది:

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

పైన ఉన్న TypeScript హ్యాండ్లర్ తనిఖీ చేసేది `User.Read` మొత్తం ఎండ్‌పాయింట్‌కు వర్తించేలా; ఇది
ప్రతి టూల్‌కు ప్రత్యేక అనుమతి తనిఖీని అమలు చేయదు. ఏదైనా విశేషాధికార ఆపరేషన్
చేయడానికి ముందు, ఆ ఎండ్‌పాయింట్
తనిఖీ ఒక్కటిపైనే ఆధారపడకుండా, అభ్యర్థనకు ప్రత్యేకమైన తనిఖీని జోడించండి.

### సారాంశం

దిగువన ఉన్న అభ్యాసాల్లో ప్రామాణీకరణ మరియు స్కోప్ తనిఖీలను వర్తింపజేయండి.

## అసైన్‌మెంట్ 1: బేరర్ క్రెడెన్షియల్‌ను ఉపయోగించి MCP సర్వర్ మరియు క్లయింట్‌ను రూపొందించండి

హెడర్‌ల ద్వారా క్రెడెన్షియల్‌లను పంపడం గురించి మీరు నేర్చుకున్న విషయాలను ఇక్కడ ఉపయోగిస్తారు.

## పరిష్కారం 1

[పరిష్కారం 1](./code/README.md)

## అసైన్‌మెంట్ 2: అసైన్‌మెంట్ 1లోని పరిష్కారాన్ని JWT ఉపయోగించేలా అప్‌గ్రేడ్ చేయండి

మొదటి పరిష్కారాన్ని తీసుకుని, ఈసారి దాన్ని మెరుగుపరుద్దాం. 

స్థానిక స్థిర బేరర్ క్రెడెన్షియల్‌ను JWT అభ్యాసంతో భర్తీ చేయండి.

## పరిష్కారం 2

[పరిష్కారం 2](./solution/README.md)

## సవాలు

“MCPకి RBAC జోడించండి”లో ఉన్నట్లుగా ప్రతి టూల్‌కు స్కోప్ తనిఖీలను జోడించండి. పాత్ర-ఆధారిత
యాక్సెస్ నియంత్రణ కోసం, పాత్రల నుంచి అనుమతులకు విశ్వసనీయ మ్యాపింగ్‌ను కూడా నిర్వచించి అమలు చేయండి.

## సారాంశం

ఈ పాఠం ప్రామాణీకరణ, అనుమతుల నియంత్రణ, JSON Web Tokens ((JWTలు),),
మరియు పాత్ర-ఆధారిత యాక్సెస్ నియంత్రణను ((RBAC))పరిచయం చేస్తుంది. స్థానిక ఉదాహరణలు బోధనా సాధనాలు మాత్రమే,
ఉత్పత్తి పరిసరాల్లోని గుర్తింపు మరియు అనుమతి నియంత్రణలకు ప్రత్యామ్నాయం కావు.

అనుకూల JWTలతో మనం బలమైన పునాది నిర్మించాం, కానీ విస్తరించే కొద్దీ ప్రమాణాలపై ఆధారపడిన గుర్తింపు నమూనా వైపు వెళ్తున్నాం. Entra లేదా Keycloak వంటి IdPను స్వీకరించడం ద్వారా టోకెన్ జారీ, ధృవీకరణ, జీవితచక్ర నిర్వహణలను విశ్వసనీయ వేదికకు అప్పగించవచ్చు — తద్వారా యాప్ లాజిక్, వినియోగదారు అనుభవంపై దృష్టి పెట్టవచ్చు.

దాని కోసం, మనకు మరింత [Entraపై అధునాతన అధ్యాయం ఉంది](../../05-AdvancedTopics/mcp-security-entra/README.md)

## మీ అవగాహనను పరీక్షించుకోండి

1. ప్రామాణీకరణకు, అనుమతుల నియంత్రణకు మధ్య తేడా ఏమిటి?
2. టోకెన్ కలిగి ఉండటం వల్ల కాలర్ ప్రతి టూల్‌ను పిలవవచ్చని అర్థమా?

ప్రామాణీకరణ కాలర్ ఎవరో నిర్ధారిస్తుంది. అనుమతుల నియంత్రణ నిర్ణయించేది
ఆ కాలర్ ఏమి చేయవచ్చో. ప్రతి టూల్‌కు అనుమతిని తనిఖీ చేయండి; టోకెన్ ఒక్కటే
ప్రతి ఆపరేషన్‌కు ప్రాప్యతను మంజూరు చేయదు.

## తదుపరి ఏమిటి

- తదుపరి: [MCP కోసం OAuth](../../05-AdvancedTopics/mcp-oauth2-demo/README.md),
  ఆ తర్వాత [Microsoft Entra భద్రత](../../05-AdvancedTopics/mcp-security-entra/README.md).
- ఐచ్ఛికం: [ఇతర MCP హోస్ట్‌లను సెటప్ చేయండి](../12-mcp-hosts/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**అస్వీకరణ**:
ఈ పత్రం AI అనువాద సేవ [Co-op Translator](https://github.com/Azure/co-op-translator) ఉపయోగించి అనువదించబడింది. మేము ఖచ్చితత్వానికి ప్రయత్నిస్తున్నప్పటికీ, ఆటోమేటెడ్ అనువాదాలు తప్పులు లేదా అసమగ్రతలను కలిగి ఉండవచ్చు. దాని స్వదేశ భాషలో ఉన్న అసలు పత్రాన్ని అధికారం కలిగిన మూలంగా పరిగణించాలి. కీలకమైన సమాచారం కోసం, ప్రొఫెషనల్ మానవ అనువాదాన్ని సిఫారసు చేస్తాము. ఈ అనువాదం ఉపయోగం వల్ల కలిగే ఏవైనా అపార్థాలు లేదా తప్పుదారులు కోసం మేము బాధ్యత వహించము.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->