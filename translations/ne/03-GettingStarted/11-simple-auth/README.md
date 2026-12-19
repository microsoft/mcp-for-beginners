# सरल प्रमाणीकरण

यो पाठको लक्ष्य [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**स्तर:** मध्यम। **योजना गरिएको समय:** सेटअपबाहेक ६०–१२० मिनेट।
**पूर्वापेक्षा:** [MCP सुरक्षा](../../02-Security/README.md) र चलिरहेको
स्थानीय MCP सर्भर।

**यात्रा:** [अघिल्लो: MCP सुरक्षा](../../02-Security/README.md) |
[अर्को: MCP का लागि OAuth](../../05-AdvancedTopics/mcp-oauth2-demo/README.md).

यो पाठले OAuth
पाठभन्दा पहिले क्रेडेन्सियल र टोकन प्रमाणीकरणको परिचय दिन्छ। प्राधिकरण सर्भरले पहुँच टोकन जारी गर्छ; MCP सर्भर भने
ती टोकन प्रमाणीकरण गरेर मात्र पहुँच प्रदान गर्ने स्रोत सर्भर हो। Python उदाहरणका लागि बाह्य जारीकर्ता आवश्यक छ।
TypeScript उदाहरणहरूले स्थानीय शिक्षण
क्रेडेन्सियल प्रयोग गर्छन् र पूर्ण OAuth कार्यान्वयन होइनन्।

## प्रमाणीकरण भन्नाले के बुझिन्छ?

Auth भनेको authentication र authorization को छोटकरी हो। हामीले दुईवटा काम गर्नुपर्छ:

- **प्रमाणीकरण** ले अनुरोधकर्ताको पहिचान स्थापित गर्छ।
- **प्राधिकरण**, भनेको प्रयोगकर्ताले मागेका यी खास स्रोतहरूमा पहुँच पाउनुपर्छ कि पर्दैन भनेर निर्धारण गर्ने प्रक्रिया हो; उदाहरणका लागि, यी अर्डर वा उत्पादनहरूमा पहुँच, वा सामग्री मेटाउन नपाए पनि पढ्न पाउने अनुमति।

## क्रेडेन्सियल: प्रणालीलाई हामी को हौँ भनेर चिनाउने तरिका

क्लाइन्टले सर्भरलाई क्रेडेन्सियल प्रस्तुत गर्छ। उदाहरणमा पासवर्ड, API
कुञ्जी वा पहुँच टोकन पर्छन्। API कुञ्जी वा bearer टोकनले कुनै
विशेष व्यक्तिको पहिचान अनिवार्य रूपमा जनाउँदैन।

यसमा यस्तो गरी "Authorization" नामको हेडरमार्फत पठाइन्छ:

```http
Authorization: Bearer secret123
```

यो साधारण उदाहरणमा bearer क्रेडेन्सियल देखाइएको हो, HTTP Basic प्रमाणीकरण होइन। Basic मा हेडरको रूप फरक हुन्छ, `Authorization: Basic <base64(username:password)>`। वास्तविक अनुप्रयोगमा कुनै पनि प्रकारको गोप्य कुरा कोडमा कहिल्यै स्थायी रूपमा नराख्नुहोस्। समग्र प्रक्रिया यसरी अघि बढ्छ:

प्रयोगकर्ताले क्लाइन्टसँग डेटा माग्छ। क्लाइन्टले आफ्नो अनुरोध र
क्रेडेन्सियल सर्भरमा पठाउँछ। क्रेडेन्सियल अमान्य भएमा सर्भरले डेटा फर्काउँछ वा
401 जवाफ दिन्छ।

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

MCP ह्यान्डलर चल्नुअघि प्रमाणीकरण तहले क्रेडेन्सियल जाँच गर्छ।
यो [Python अभ्यासले](#-2--implement-a-middleware-for-the-server) SDK लाई
जारीकर्ताले दिएका टोकन प्रमाणीकरण गर्न र आवश्यक `Admin.Write` scope
को जाँच गर्न कन्फिगर गर्छ।
यसले [TypeScript क्लाइन्ट अभ्यासले](#-3--send-web-request-with-credential-via-header)
स्थानीय शिक्षण सर्भरमा bearer टोकन पनि पठाउँछ।

Python को आधारभूत नमुनालाई यसको सट्टा `mcp:read` आवश्यक पर्छ; तपाईंले चलाइरहेको सर्भरले मागेको
scope सहितको टोकन अनुरोध गर्नुहोस्।

सर्भरले हराएको वा अमान्य क्रेडेन्सियललाई 401 सहित अस्वीकार गर्छ। अनुमति नभएको वैध क्रेडेन्सियलले
403 पाउन सक्छ।

## अभ्यास: प्रमाणीकरण कार्यान्वयन गर्नुहोस्

आउनुहोस्, हाम्रो ज्ञान प्रयोग गरेर यसलाई कार्यान्वयन गर्ने प्रयास गरौँ। योजना यस्तो छ:

सर्भर

- वेब सर्भर र MCP इन्स्ट्यान्स सिर्जना गर्नुहोस्।
- सर्भरका लागि मिडलवेयर कार्यान्वयन गर्नुहोस्।

क्लाइन्ट 

- हेडरमार्फत क्रेडेन्सियलसहित वेब अनुरोध पठाउनुहोस्।

### -१- वेब सर्भर र MCP इन्स्ट्यान्स सिर्जना गर्नुहोस्

> [!NOTE]
> TypeScript उदाहरणहरूले प्रमाणीकृत,
> स्वतन्त्र `2026-07-28` अनुरोधसहित modular SDK 2.4.0 प्रयोग गर्छन्। यसमा initialization handshake
> वा protocol session ID हुँदैन। हेर्नुहोस्:
> [MCP मा के परिवर्तन भयो: 2026-07-28 को Specification](../../01-CoreConcepts/mcp-2026-07-28.md).

पहिलो चरणमा, हामीले वेब सर्भर इन्स्ट्यान्स र MCP सर्भर सिर्जना गर्नुपर्छ।

**Python**

Python SDK 2.3.0 का प्रमाणीकरण इन्टरफेस प्रयोग गरेर MCP सर्भर सिर्जना गर्नुहोस्
र यसको stateless HTTP एप चलाउनुहोस्। छुट्टै वातावरणमा
[आधारभूत नमुना सेटअप](./code/basic/python/README.md) वा
[समाधानको सेटअप](./solution/python/README.md) अनुसरण गर्नुहोस्।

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

यस कोडमा हामी:

- भेरिफायर, आवश्यक scope र संरक्षित स्रोत मेटाडेटा कन्फिगर गर्छौँ।
- clock tool दर्ता गर्छौँ र Host तथा Origin जाँचसहित loopback मा सर्भर चलाउँछौँ।

**TypeScript**

यहाँ हामी MCP Server इन्स्ट्यान्स सिर्जना गर्छौँ।

```typescript
import { createMcpHandler, McpServer } from "@modelcontextprotocol/server";
import { toNodeHandler } from "@modelcontextprotocol/node";
```

प्रत्येक अनुरोधका लागि नयाँ सर्भर बनाउन `createMcpHandler` प्रयोग गर्नुहोस्। अनुरोध अगाडि पठाउनुअघि प्रमाणीकरण गर्नुहोस् `toNodeHandler`; session transport भण्डारण नगर्नुहोस्:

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

ह्यान्डलरले आधुनिक प्रति-अनुरोध HTTP सेवा दिन्छ। यसले session सुरु गर्दैन वा छुट्टै GET stream खोल्दैन।

अब MCP अनुरोधहरू सम्हाल्नुअघि आएको क्रेडेन्सियल प्रमाणीकरण गर्नुहोस्।

### -२- सर्भरका लागि मिडलवेयर कार्यान्वयन गर्नुहोस्

प्रमाणीकरण तहले `Authorization` हेडर जाँच गर्छ, ताकि अनुरोधले
टुलहरू सूचीबद्ध गर्न, स्रोत पढ्न वा अर्को MCP सुविधा चलाउन सकोस्। Python SDK
ले यो तह उपलब्ध गराउँछ; TypeScript उदाहरणले आफ्नै स्थानीय टोकन जाँच गर्छ।

**Python**

SDK ले प्रमाणीकरण तह उपलब्ध गराउँछ। सर्भर चलिरहेको बेला,
यो नभएको अनुरोध जाँच्नुहोस् `Authorization` हेडर:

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

क्लाइन्टको प्रमाणीकरण असफल भएकाले यहाँ हामी 401 unauthorized सन्देश पठाउँछौँ।

अमान्य क्रेडेन्सियलले पनि 401 Unauthorized फर्काउनुपर्छ। अनुमति नभएको वैध क्रेडेन्सियलले
403 Forbidden पाउन सक्छ। SDK भेरिफायर कन्फिगर गर्नुहोस्:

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

समाधानको `JWTVerifier` कार्यान्वयनले जारीकर्ताको JWKS प्रयोग गरेर जारीकर्ता,
audience, signature, expiry र आवश्यक दाबीहरू प्रमाणीकरण गर्छ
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

क्रेडेन्सियललाई स्रोत कोडबाट बाहिर राख्नुहोस् र विश्वसनीय जारीकर्ता तथा
यसका कुञ्जीहरू विश्वसनीय डिप्लोयमेन्ट कन्फिगरेसनमार्फत सेटअप गर्नुहोस्।

**TypeScript**

माथिको Node HTTP सर्भरले अनुरोधहरू अगाडि पठाउनुअघि क्रेडेन्सियल जाँच गर्छ।

हामीले गर्नुपर्ने काम:

- अनुरोधमा दिइएको क्रेडेन्सियल जाँच्न request variable प्रयोग गर्नुहोस् `Authorization` property।
- क्रेडेन्सियल प्रमाणीकरण गर्नुहोस्; सफल भए अनुरोध जारी रहन दिनुहोस् र क्लाइन्टको MCP अनुरोधलाई अपेक्षित काम गर्न दिनुहोस् (जस्तै, टुलहरू सूचीबद्ध गर्ने, स्रोत पढ्ने वा अन्य MCP सम्बन्धी काम).

पहिले, सर्भर सुरु हुँदा सर्भर-साइड शिक्षण टोकन अनिवार्य गर्नुहोस्:

```typescript
const token = process.env.MCP_TOKEN;
if (!token) throw new Error("Set MCP_TOKEN before starting the server");
```

त्यसपछि अनुरोधको क्रेडेन्सियल तुलना गरी हराएको वा अमान्य भए अस्वीकार गर्नुहोस्:

```typescript
const supplied = Buffer.from(req.headers.authorization ?? "");
if (supplied.length !== expected.length || !timingSafeEqual(supplied, expected)) {
  res.writeHead(401, { "WWW-Authenticate": 'Bearer realm="local-mcp-lesson"' }).end("Unauthorized");
  return;
}
```

अमान्य क्रेडेन्सियलले 401 फर्काउँछ। कुनै सञ्चालनका लागि पर्याप्त अनुमति नभएको वैध क्रेडेन्सियलले 403 फर्काउँछ।

स्वीकृत अनुरोध MCP ह्यान्डलरसम्म पुग्छ:

```typescript
// Only authenticated requests reach this adapter.
await handler(req, res);
```

क्लाइन्टले पठाउने अपेक्षा गरिएको क्रेडेन्सियल जाँच्ने मिडलवेयर स्वीकार गर्न वेब सर्भर सेटअप गरिसक्यौँ। क्लाइन्टको कुरा चाहिँ के गर्ने?

### -३- हेडरमार्फत क्रेडेन्सियलसहित वेब अनुरोध पठाउनुहोस्

क्लाइन्टले हेडरमार्फत क्रेडेन्सियल पठाइरहेको छ भन्ने सुनिश्चित गर्नुपर्छ। त्यसका लागि MCP क्लाइन्ट प्रयोग गर्ने भएकाले यो कसरी गर्ने भनेर बुझ्नुपर्छ।

**Python**

क्लाइन्टका लागि, यस्तो गरी क्रेडेन्सियलसहितको हेडर पठाउनुपर्छ:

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

ध्यान दिनुहोस्, हामीले HTTP क्लाइन्टको `headers` property यसरी भरिरहेका छौँ `headers={"Authorization": f"Bearer {token}"}`। Python SDK 2.x मा, हेडर, timeout र auth तपाईंले `httpx2.AsyncClient` मा पठाउने `streamable_http_client`.

**TypeScript**

हामी यसलाई दुई चरणमा समाधान गर्न सक्छौँ:

1. हाम्रो क्रेडेन्सियलसहितको कन्फिगरेसन वस्तु भर्नुहोस्।
2. कन्फिगरेसन वस्तु transport मा पठाउनुहोस्।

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

माथि हामीले एउटा `options` वस्तु सिर्जना गरी हेडरहरू `requestInit` property अन्तर्गत राखेको देख्नुहुन्छ।

महत्त्वपूर्ण: अब यसलाई अझ सुरक्षित कसरी बनाउने? हालको कार्यान्वयनमा केही समस्या छन्। पहिलो कुरा, कम्तीमा HTTPS नभएसम्म यसरी क्रेडेन्सियल पठाउनु जोखिमपूर्ण हुन्छ। HTTPS भए पनि क्रेडेन्सियल चोरी हुन सक्छ, त्यसैले टोकन सजिलै रद्द गर्न सकिने र अनुरोध संसारको कुन ठाउँबाट आएको हो, अनुरोध असाध्यै धेरै पटक भइरहेको छ कि छैन (—बोटजस्तो व्यवहार—)जस्ता थप जाँच गर्न सकिने प्रणाली चाहिन्छ; छोटकरीमा, विचार गर्नुपर्ने धेरै कुरा छन्। 

यो स्थानीय उदाहरण सिकाइको सुरुवात मात्र हो, उत्पादनमा प्रयोग गर्न मिल्ने
प्रमाणीकरण डिजाइन होइन। त्यसपछि JSON Web Token ((JWT)) ढाँचा र टोकनमा आधारित डिजाइनलाई आवश्यक पर्ने
थप जाँचहरू अन्वेषण गर्नुहोस्।

## JSON Web Tokens, JWT

JWT मा दाबीहरू हुन्छन् र प्रायः यसमा हस्ताक्षर गरिएको हुन्छ, जसले प्राप्तकर्तालाई यसको
अखण्डता जाँच्न मद्दत गर्छ। JWT मात्रैले अनुरोधकर्ताको प्रमाणीकरण गर्दैन वा सुरक्षित
प्राधिकरण सुनिश्चित गर्दैन:

- **प्रयोग गर्नुअघि प्रमाणीकरण गर्नुहोस्.** हस्ताक्षर, अनुमति दिइएको algorithm, जारीकर्ता,
  audience, म्याद समाप्त हुने समय र तपाईंको नीतिले मागेका अन्य दाबी जाँच्नुहोस्। टोकन decode गर्नु
  प्रमाणीकरण गर्नु होइन।
- **पहुँच सीमित गर्नुहोस्.** हरेक सञ्चालनका लागि scope वा role जाँच्नुहोस्। दाबीहरूले
  अनुमати स्वतः लागू गर्दैनन्, र हस्ताक्षर गरिएको payload आवश्यक रूपमा
  इन्क्रिप्ट गरिएको हुँदैन।
- **क्रेडेन्सियल सुरक्षित राख्नुहोस्.** स्थानीय loopback भन्दा बाहिर HTTPS प्रयोग गर्नुहोस्, टोकन
  साझा नगर्नुहोस् र अनुप्रयोगअनुसार छोटो म्याद राख्नुहोस्।
- **रद्द गर्ने योजना बनाउनुहोस्.** स्वतन्त्र टोकनमा रद्द गर्ने
  वा introspection सुविधा स्वतः हुँदैन। यी सुविधाका लागि पहिचान प्रणाली
  र स्रोत सर्भरबाट समर्थन आवश्यक हुन्छ।

पहिचान प्रदायकहरूले OAuth र OpenID Connect
प्रवाहमार्फत टोकन जारी गर्न सक्छन्। यो स्थानीय अभ्यासले टोकन कसरी काम गर्छ देखाउँछ, पूर्ण OAuth प्रवाह होइन।

## JWT प्रमाणीकरण अन्वेषण

त्यसैले, समग्र रूपमा गर्नुपर्ने परिवर्तनहरू यस्ता छन्:

- **JWT टोकन तयार गर्ने तरिका सिक्नुहोस्** र क्लाइन्टबाट सर्भरमा पठाउन तयार पार्नुहोस्।
- **JWT टोकन प्रमाणीकरण गर्नुहोस्**, र सफल भए क्लाइन्टलाई हाम्रा स्रोतहरूमा पहुँच दिनुहोस्।
- **टोकन सुरक्षित भण्डारण**. यो टोकन कसरी भण्डारण गर्ने।
- **रुटहरू सुरक्षित गर्नुहोस्**. हामीले रुटहरू सुरक्षित गर्नुपर्छ; हाम्रो अवस्थामा रुटहरू र खास MCP सुविधाहरू सुरक्षित गर्नुपर्छ।
- **टोकन नवीकरणबारे विचार गर्नुहोस्**. उत्पादनमा प्रयोग हुने पहिचान प्रणालीले
  refresh token जारी र परिवर्तन गर्न सक्छ; यो स्थानीय अभ्यासले त्यो प्रवाह कार्यान्वयन गर्दैन।

### -१- JWT टोकन तयार गर्नुहोस्

सुरुमा, JWT टोकनका यी भागहरू हुन्छन्:

- **हेडर**, प्रयोग गरिएको algorithm र टोकनको प्रकार।
- **payload**, दाबीहरू, जस्तै sub (टोकनले प्रतिनिधित्व गर्ने प्रयोगकर्ता वा एकाइ। प्रमाणीकरणको सन्दर्भमा यो सामान्यतया प्रयोगकर्ता ID हुन्छ), exp (म्याद सकिने समय) role (भूमिका)
- **हस्ताक्षर**, गोप्य वा निजी कुञ्जीले हस्ताक्षर गरिएको।

यसका लागि हामीले हेडर, payload र त्यसबाट encode गरिएको टोकन तयार गर्नुपर्छ।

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

माथिको कोडमा हामीले:

- RS256 प्रयोग गरेर र बनाइएको RSA निजी कुञ्जीले टोकनमा हस्ताक्षर गर्‍यौँ।
- जारीकर्ता, audience, subject, client ID, scope, जारी समय र म्याद समाप्त हुने
  दाबीहरू थप्यौँ, अनि सम्बन्धित सार्वजनिक कुञ्जीले टोकन प्रमाणीकरण गर्‍यौँ।

**TypeScript**

यहाँ JWT टोकन तयार गर्न मद्दत गर्ने केही निर्भरता आवश्यक पर्छ।
अनुसरण गर्नुहोस् [TypeScript समाधान मार्गदर्शिका](./solution/typescript/README.md) सेटअपका लागि
। यसको generator ले टोकन नछापीकन `.env.token` लाई प्रतिस्थापन गर्छ वा
परिवर्तन गर्दैन `.env`। टोकन साझा नगर्नुहोस् वा फाइल commit नगर्नुहोस्।
POSIX प्रणालीमा, लेख्नुअघि generator ले नयाँ र पहिलेका टोकन फाइलहरूमा
मालिकलाई मात्र पहुँच हुने गरी अनुमति सीमित गर्छ। Windows मा, फाइलको ACL आफैँ सीमित गर्नुहोस्;
POSIX mode bits ले Windows ACL सुरक्षा प्रदान गर्दैनन्।

निर्भरता

```sh

npm install jsonwebtoken
npm install --save-dev @types/jsonwebtoken
```

अब आवश्यक कुरा तयार भएपछि, हेडर र payload बनाएर encode गरिएको टोकन सिर्जना गरौँ।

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

यो टोकन:

HS256 प्रयोग गरी हस्ताक्षर गरिएको छ
१ घण्टाका लागि मान्य छ
यसमा sub, name, admin, iat र exp जस्ता दाबी छन्।

### -२- टोकन प्रमाणीकरण गर्नुहोस्

हामीले टोकन प्रमाणीकरण पनि गर्नुपर्छ। क्लाइन्टले पठाएको कुरा साँच्चै वैध हो भन्ने सुनिश्चित गर्न सर्भरमा यो गर्नुपर्छ। यहाँ टोकनको संरचना जाँच्नेदेखि यसको वैधता जाँच्नेसम्म धेरै कुरा जाँच्नुपर्छ। प्रयोगकर्ता तपाईंको प्रणालीमा छ कि छैन र थप कुरा पनि जाँच्न प्रोत्साहित गरिन्छ।

टोकन प्रमाणीकरण गर्न, त्यसलाई पढ्न सकियोस् भनेर decode गरी त्यसको वैधता जाँच्न थाल्नुपर्छ:

**Python**

```python
# After defining demonstrate() from the JWT lab:
claims = demonstrate()
print(claims)
```

यो `demonstrate` function ले सार्वजनिक कुञ्जी प्रयोग गरेर हस्ताक्षर प्रमाणीकरण गर्छ र
कन्फिगर गरिएका दाबीहरू जाँच गर्छ। प्रमाणीकरण असफल भए अपवाद आउँछ।

**TypeScript**

यहाँ हामीले `jwt.verify` लाई call गरेर टोकनको decode गरिएको संस्करण प्राप्त गर्नुपर्छ, जसलाई थप विश्लेषण गर्न सकिन्छ। यो call असफल भए टोकनको संरचना गलत छ वा यसको म्याद सकिइसकेको छ भन्ने बुझिन्छ। 

```typescript
const claims = verifyToken(token);
if (!claims) throw new Error("Invalid or expired token");
```

ध्यान दिनुहोस्: अघि भनिएझैँ, यो टोकनले हाम्रो प्रणालीको प्रयोगकर्तालाई जनाउँछ कि जनाउँदैन र प्रयोगकर्तासँग दाबी गरिएका अधिकार छन् कि छैनन् भन्ने सुनिश्चित गर्न थप जाँच गर्नुपर्छ।

अब role आधारित access control, अर्थात् RBAC, हेरौँ।

## Role आधारित access control нэм्नुहोस्

यसको उद्देश्य फरक भूमिकालाई फरक अनुमति दिनु हो। उदाहरणका लागि, admin ले सबै काम गर्न सक्छ, सामान्य प्रयोगकर्ताले पढ्न र/लेख्न सक्छ, र guest ले पढ्न मात्र सक्छ भन्ने मानौँ। त्यसैले, सम्भावित अनुमति तहहरू यस्ता छन्:

- Admin.Write 
- User.Read
- Guest.Read

Role र OAuth scope एउटै होइनन्: पहिचान प्रणालीले role लाई
scope मा रूपान्तरण गर्न सक्छ, तर तलका उदाहरणहरूले त्यो रूपान्तरण कार्यान्वयन नगरी scope जाँच्छन्। endpoint-भरि लागू हुने जाँच प्रत्येक अनुरोधमा लाग्छ; अझ सूक्ष्म
प्राधिकरण व्यक्तिगत सञ्चालनमा पनि लागू गर्नुपर्छ।
प्राधिकरण व्यक्तिगत सञ्चालनमा पनि लागू गर्नुपर्छ।

**Python**

यो [अघिल्लो verifier कन्फिगरेसन](#-2--implement-a-middleware-for-the-server)
ले `required_scopes=["Admin.Write"]` पूरै endpoint का लागि प्रयोग गर्छ। यो
सेटिङ बदल्दा फरक scope आवश्यक पर्नेछ। यो प्रति-tool अनुमति जाँच होइन।

Host र Origin प्रमाणीकरणसहित सर्भर स्थानीय रूपमा चलाउनुहोस्:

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

यो Node HTTP ह्यान्डलरले प्रत्येक अनुरोध अगाडि पठाउनुअघि टोकन जाँच गर्छ।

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

ह्यान्डलरले प्रयोग गर्छ `verifyToken`, त्यसपछि शिक्षणका लागि हार्डकोड गरिएको सानो प्रयोगकर्ता
सूची र `User.Read` स्कोप। वास्तविक अनुप्रयोगलाई विश्वसनीय पहिचान
सम्बन्धी डेटा र प्रत्येक कार्यअनुसार उपयुक्त प्राधिकरण नियमहरू चाहिन्छ।

क्लाइन्टले आफ्नो सिर्जना गरिएको JWT स्थानीय ह्यान्डलरमा पठाउँछ:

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

अब, कुनै खास MCP उपकरणका लागि प्राधिकरण जाँच्नुहोस्।

### -३- MCP मा RBAC थप्नुहोस्

उपकरण, स्रोत वा प्रम्प्टअनुसार पनि प्राधिकरण फरक हुनुपर्ने हुन सक्छ। यो
उदाहरणले भूमिका प्रत्यक्ष रूपमा होइन, टोकनको स्कोप जाँच गर्छ। भूमिकामा आधारित
प्रणालीमा भूमिकादेखि अनुमतिसम्मको विश्वसनीय नक्साङ्कन पनि चाहिन्छ। Python SDK ले
उपकरण ह्यान्डलरमा प्रमाणित पहुँच टोकन उपलब्ध गराउँछ:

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

माथिको TypeScript ह्यान्डलरले `User.Read` सम्पूर्ण एन्डपोइन्टका लागि जाँच गर्छ; यसले
प्रति-उपकरण प्राधिकरण लागू गर्दैन। कुनै पनि विशेषाधिकारयुक्त कार्य गर्नुअघि, त्यस एन्डपोइन्टको
जाँचमा मात्र भर नपरी अनुरोधअनुसारको जाँच थप्नुहोस्।
एक्लैले पर्याप्त हुँदैन।

### निष्कर्ष

तलका अभ्यासहरूमा प्रमाणीकरण र स्कोप जाँच लागू गरेर हेर्नुहोस्।

## अभ्यास १: बियरर प्रमाणपत्र प्रयोग गरेर MCP सर्भर र क्लाइन्ट बनाउनुहोस्

यहाँ तपाईंले हेडरमार्फत प्रमाणपत्र पठाउनेबारे सिकेका कुराहरू प्रयोग गर्नुहुनेछ।

## समाधान १

[समाधान १](./code/README.md)

## अभ्यास २: अभ्यास १ को समाधानलाई JWT प्रयोग गर्ने गरी स्तरोन्नति गर्नुहोस्

पहिलो समाधान लिनुहोस्, तर यसपटक त्यसलाई अझ राम्रो बनाऔँ। 

स्थानीय स्थिर बियरर प्रमाणपत्रलाई JWT अभ्यासले बदल्नुहोस्।

## समाधान २

[समाधान २](./solution/README.md)

## चुनौती

"MCP मा RBAC थप्नुहोस्" मा भएका जस्तै प्रति-उपकरण स्कोप जाँच थप्नुहोस्। भूमिकामा आधारित
पहुँच नियन्त्रणका लागि, भूमिकादेखि अनुमतिसम्मको विश्वसनीय नक्साङ्कन पनि परिभाषित गरेर लागू गर्नुहोस्।

## सारांश

यस पाठमा प्रमाणीकरण, प्राधिकरण र JSON Web Tokens को परिचय दिइएको छ (JWT हरू),
र भूमिकामा आधारित पहुँच नियन्त्रण (RBAC). स्थानीय उदाहरणहरू सिकाइका लागि हुन्,
उत्पादन-स्तरका पहिचान र प्राधिकरण नियन्त्रणहरूको विकल्प होइनन्।

हामीले आफूले बनाएका JWT हरूबाट बलियो आधार तयार गरेका छौँ, तर विस्तार हुँदै जाँदा हामी मापदण्डमा आधारित पहिचान मोडेलतर्फ अघि बढिरहेका छौँ। Entra वा Keycloak जस्ता IdP अपनाउँदा टोकन जारी गर्ने, प्रमाणीकरण गर्ने र जीवनचक्र व्यवस्थापन गर्ने काम विश्वसनीय प्लेटफर्मलाई सुम्पन सकिन्छ — जसले हामीलाई एपको तर्क र प्रयोगकर्ता अनुभवमा ध्यान केन्द्रित गर्न स्वतन्त्र बनाउँछ।

यसका लागि हामीसँग अझ [Entra सम्बन्धी उन्नत अध्याय छ](../../05-AdvancedTopics/mcp-security-entra/README.md)

## आफ्नो बुझाइ जाँच्नुहोस्

1. प्रमाणीकरण र प्राधिकरणबीच के फरक छ?
2. टोकन हुनुको अर्थ कलकर्ताले सबै उपकरण चलाउन पाउँछ भन्ने हो?

प्रमाणीकरणले कलकर्ता को हो भन्ने स्थापित गर्छ। प्राधिकरणले के
त्यो कलकर्ताले गर्न पाउँछ भन्ने निर्णय गर्छ। प्रत्येक उपकरणका लागि प्राधिकरण जाँच्नुहोस्; टोकनले मात्र
हरेक कार्यमा पहुँच दिँदैन।

## अब के गर्ने

- अर्को: [MCP का लागि OAuth](../../05-AdvancedTopics/mcp-oauth2-demo/README.md),
  त्यसपछि [Microsoft Entra सुरक्षा](../../05-AdvancedTopics/mcp-security-entra/README.md).
- वैकल्पिक: [अन्य MCP होस्टहरू सेटअप गर्नुहोस्](../12-mcp-hosts/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
यो दस्तावेज़ AI अनुवाद सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) प्रयोग गरेर अनुवाद गरिएको हो। हामी सही हुन प्रयास गर्छौं, तर कृपया जानकार हुनुस् कि स्वचालित अनुवादमा त्रुटिहरू वा अशुद्धताहरू हुन सक्छन्। मूल दस्तावेज़ यसको मूल भाषामा आधिकारिक स्रोत मानिनुपर्छ। महत्वपूर्ण जानकारीका लागि व्यावसायिक मानव अनुवाद सिफारिस गरिन्छ। यस अनुवादको प्रयोगबाट उत्पन्न कुनै पनि गलत बुझाइ वा त्रुटिको लागि हामी जिम्मेवार छैनौं।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->