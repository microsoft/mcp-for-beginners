# साधे प्रमाणीकरण

हा धडा यासाठी आहे [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**स्तर:** मध्यम. **अंदाजे वेळ:** सेटअपचा वेळ वगळून ६०–१२० मिनिटे.
**पूर्वतयारी:** [MCP सुरक्षा](../../02-Security/README.md) आणि कार्यरत
स्थानिक MCP सर्व्हर.

**प्रवास:** [मागील: MCP सुरक्षा](../../02-Security/README.md) |
[पुढील: MCP साठी OAuth](../../05-AdvancedTopics/mcp-oauth2-demo/README.md).

हा धडा OAuth
धड्यापूर्वी credentials आणि token validation ची ओळख करून देतो. Authorization server access tokens जारी करतो; MCP server हा
resource server असतो, जो प्रवेश देण्यापूर्वी त्यांची पडताळणी करतो. Python उदाहरणासाठी बाह्य issuer आवश्यक आहे. TypeScript उदाहरणांमध्ये स्थानिक प्रशिक्षणासाठीची
credentials वापरली आहेत; ती पूर्ण OAuth अंमलबजावणी नाहीत.
ते पूर्ण OAuth अंमलबजावणी नाहीत.

## प्रमाणीकरण म्हणजे काय?

Auth हे authentication आणि authorization यांचे संक्षिप्त रूप आहे. आपल्याला दोन गोष्टी करायच्या आहेत:

- **Authentication** कॉलरची ओळख निश्चित करते.
- **Authorization**, वापरकर्त्याला त्याने मागितलेल्या विशिष्ट संसाधनांमध्ये प्रवेश द्यायचा का हे ठरवण्याची प्रक्रिया आहे; उदाहरणार्थ, हे ऑर्डर्स किंवा उत्पादने, किंवा दुसऱ्या उदाहरणात, त्याला आशय वाचण्याची परवानगी आहे पण तो हटवण्याची नाही.

## Credentials: आपण कोण आहोत हे प्रणालीला कसे सांगतो

क्लायंट सर्व्हरला credential देतो. उदाहरणांमध्ये पासवर्ड, API
key किंवा access token यांचा समावेश होतो. API key किंवा bearer token वरून एखादी विशिष्ट
व्यक्ती ओळखली जाईलच असे नाही.

यात ते "Authorization" नावाच्या header द्वारे पाठवले जाते, उदाहरणार्थ:

```http
Authorization: Bearer secret123
```

हे केवळ उदाहरणासाठीचे bearer credential दाखवते, HTTP Basic authentication नाही. Basic मध्ये header चा वेगळा प्रकार असतो, `Authorization: Basic <base64(username:password)>`. प्रत्यक्ष अनुप्रयोगात यापैकी कोणतेही secret कोडमध्ये कायमस्वरूपी लिहू नका. एकूण प्रक्रिया पुढीलप्रमाणे चालते:

वापरकर्ता क्लायंटकडे डेटा मागतो. क्लायंट विनंती आणि त्याचे
credential सर्व्हरकडे पाठवतो. सर्व्हर डेटा परत करतो किंवा credential
वैध नसल्यास 401 प्रतिसाद देतो.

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

MCP handler चालण्यापूर्वी authentication layer credentials तपासते.
या [Python सरावात](#-2--implement-a-middleware-for-the-server) SDK ला
issuer कडून मिळालेल्या tokens ची पडताळणी करण्यासाठी आणि `Admin.Write` scope आवश्यक ठेवण्यासाठी कॉन्फिगर केले आहे.
तसेच, credentials नसलेल्या विनंतीला 401 challenge मिळतो का हेही तपासते.
या [TypeScript क्लायंट सरावात](#-3--send-web-request-with-credential-via-header)
स्थानिक प्रशिक्षण सर्व्हरकडे bearer token पाठवला जातो.

Python मधील basic नमुन्यासाठी `mcp:read` आवश्यक आहे; तुम्ही चालवत असलेल्या सर्व्हरला आवश्यक असलेल्या
scope सह token मागवा.

गहाळ किंवा अवैध credentials असलेल्या विनंत्या सर्व्हर 401 ने नाकारतो. वैध credential
पण पुरेशी परवानगी नसल्यास 403 मिळू शकतो.

## सराव: Authentication अंमलात आणा

आपले ज्ञान वापरून ते अंमलात आणून पाहूया. योजना अशी आहे:

सर्व्हर

- वेब सर्व्हर आणि MCP instance तयार करा.
- सर्व्हरसाठी middleware अंमलात आणा.

क्लायंट 

- header द्वारे credential सह वेब विनंती पाठवा.

### -१- वेब सर्व्हर आणि MCP instance तयार करा

> [!NOTE]
> TypeScript उदाहरणांमध्ये authenticated,
> स्वयंपूर्ण `2026-07-28` विनंत्यांसह modular SDK 2.4.0 वापरले आहे. initialization handshake
> किंवा protocol session ID नाही. पाहा
> [MCP मध्ये काय बदलले: 2026-07-28 चे Specification](../../01-CoreConcepts/mcp-2026-07-28.md).

पहिल्या टप्प्यात, आपल्याला वेब सर्व्हर instance आणि MCP Server तयार करायचा आहे.

**Python**

Python SDK 2.3.0 च्या authentication interfaces सह MCP server तयार करा
आणि त्याचे stateless HTTP app चालवा. स्वतंत्र environment मध्ये
[basic नमुना सेटअप](./code/basic/python/README.md) किंवा
[solution सेटअप](./solution/python/README.md) अनुसरा.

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

या कोडमध्ये आपण:

- verifier, आवश्यक scope आणि protected resource metadata कॉन्फिगर करतो.
- clock tool नोंदवतो आणि Host व Origin तपासण्यांसह loopback वर सर्व्हर चालवतो.

**TypeScript**

येथे आपण MCP Server instance तयार करतो.

```typescript
import { createMcpHandler, McpServer } from "@modelcontextprotocol/server";
import { toNodeHandler } from "@modelcontextprotocol/node";
```

प्रत्येक विनंतीसाठी नवीन server तयार करण्यासाठी `createMcpHandler` वापरा. विनंती पुढे पाठवण्यापूर्वी authentication करा `toNodeHandler`; session transports साठवू नका:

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

हा handler आधुनिक, प्रति-विनंती HTTP सेवा देतो. तो sessions सुरू करत नाही किंवा स्वतंत्र GET streams उघडत नाही.

पुढे, MCP विनंत्या हाताळण्यापूर्वी येणाऱ्या credential ची पडताळणी करा.

### -२- सर्व्हरसाठी middleware अंमलात आणा

authentication layer `Authorization` header तपासते; त्यामुळे विनंती
tools यादीबद्ध करू शकते, resource वाचू शकते किंवा इतर MCP वैशिष्ट्य वापरू शकते. Python SDK
ही layer पुरवतो; TypeScript उदाहरण स्वतः स्थानिक token तपासते.

**Python**

SDK authentication layer पुरवतो. सर्व्हर चालू असताना,
वगळणारी विनंती तपासा `Authorization` header:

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

क्लायंट authentication मध्ये अयशस्वी झाल्यामुळे येथे आपण 401 unauthorized संदेश पाठवतो.

अवैध credential साठीही 401 Unauthorized परत आले पाहिजे. वैध credential
पण परवानगी नसल्यास 403 Forbidden मिळू शकतो. SDK verifier कॉन्फिगर करा:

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

solution मधील `JWTVerifier` अंमलबजावणी issuer,
audience, signature, expiry आणि आवश्यक claims यांची issuer च्या JWKS वापरून पडताळणी करते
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

credentials source code मध्ये ठेवू नका; trusted issuer आणि त्याच्या keys साठी
विश्वसनीय deployment configuration वापरा.

**TypeScript**

वरील Node HTTP server विनंत्या पुढे पाठवण्यापूर्वी credentials तपासतो.

आपल्याला हे करायचे आहे:

- पाठवलेले credential तपासण्यासाठी request variable मधील `Authorization` property वापरा.
- credential ची पडताळणी करा; ती यशस्वी झाल्यास विनंती पुढे जाऊ द्या आणि क्लायंटची MCP विनंती योग्य प्रकारे पूर्ण होऊ द्या (उदा. tools यादीबद्ध करणे, resource वाचणे किंवा MCP शी संबंधित इतर काही).

सुरुवातीला, सर्व्हर सुरू होताना server-side प्रशिक्षण token आवश्यक ठेवा:

```typescript
const token = process.env.MCP_TOKEN;
if (!token) throw new Error("Set MCP_TOKEN before starting the server");
```

पुढे, विनंतीतील credential ची तुलना करा आणि ते गहाळ किंवा अवैध असल्यास नकार द्या:

```typescript
const supplied = Buffer.from(req.headers.authorization ?? "");
if (supplied.length !== expected.length || !timingSafeEqual(supplied, expected)) {
  res.writeHead(401, { "WWW-Authenticate": 'Bearer realm="local-mcp-lesson"' }).end("Unauthorized");
  return;
}
```

अवैध credential साठी 401 परत येतो. वैध credential असूनही एखाद्या कृतीसाठी पुरेशी परवानगी नसल्यास 403 परत येतो.

स्वीकारलेली विनंती MCP handler कडे पुढे जाते:

```typescript
// Only authenticated requests reach this adapter.
await handler(req, res);
```

क्लायंट पाठवत असेल अशी अपेक्षा असलेले credential तपासण्यासाठी middleware स्वीकारेल असा वेब सर्व्हर आपण तयार केला आहे. मग क्लायंटचे काय?

### -३- header द्वारे credential सह वेब विनंती पाठवा

क्लायंट header द्वारे credential पाठवत आहे याची खात्री करावी लागेल. यासाठी MCP client वापरणार असल्यामुळे ते कसे करायचे हे समजून घ्यावे लागेल.

**Python**

क्लायंटसाठी, आपल्याला credential असलेला header पुढीलप्रमाणे पाठवावा लागेल:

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

HTTP client ची `headers` property आपण कशी भरतो ते लक्षात घ्या `headers={"Authorization": f"Bearer {token}"}`. Python SDK 2.x मध्ये headers, timeouts आणि auth हे `httpx2.AsyncClient` तुम्ही `streamable_http_client`.

**ला देता त्या**

हे दोन टप्प्यांत करता येईल:

1. आपले credential असलेला configuration object भरा.
2. configuration object transport ला द्या.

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

वर तुम्ही पाहिले की आपल्याला `options` object तयार करून त्याचे headers `requestInit` property मध्ये ठेवावे लागले.

महत्त्वाचे: पण इथून पुढे हे अधिक सुरक्षित कसे करायचे? सध्याच्या अंमलबजावणीत काही समस्या आहेत. HTTPS नसताना अशा प्रकारे credential पाठवणे अत्यंत धोकादायक आहे. HTTPS असले तरी credential चोरीला जाऊ शकते; त्यामुळे token सहज रद्द करता येईल आणि तो जगातील कुठून येत आहे, विनंत्या अतिशय वारंवार होत आहेत का (म्हणजे bot-सदृश वर्तन)यांसारख्या अतिरिक्त तपासण्या करता येतील अशी प्रणाली आवश्यक आहे; थोडक्यात, अनेक बाबींचा विचार करावा लागतो. 

हे स्थानिक उदाहरण शिकण्यासाठीची सुरुवात आहे; उत्पादनासाठीची
authentication रचना नाही. पुढे, JSON Web Token (JWT) स्वरूप आणि token-आधारित रचनेला आवश्यक असलेल्या
अतिरिक्त तपासण्या पाहा.

## JSON Web Tokens, JWT

JWT मध्ये claims असतात आणि बहुतेकदा त्यावर स्वाक्षरी केलेली असते, ज्यामुळे प्राप्तकर्ता त्याची
अखंडता तपासू शकतो. केवळ JWT मुळे कॉलरचे authentication होत नाही किंवा सुरक्षित
authorization ची हमी मिळत नाही:

- **वापरण्यापूर्वी पडताळणी करा.** signature, अनुमत algorithm, issuer,
  audience, expiry आणि तुमच्या धोरणानुसार आवश्यक असलेले इतर claims तपासा. Token decode
  करणे म्हणजे पडताळणी करणे नव्हे.
- **प्रवेश मर्यादित करा.** प्रत्येक कृतीसाठी scopes किंवा roles तपासा. Claims आपोआप
  परवानग्या लागू करत नाहीत आणि स्वाक्षरी केलेला payload आवश्यकच
  encrypted असेल असे नाही.
- **credentials सुरक्षित ठेवा.** स्थानिक loopback च्या बाहेर HTTPS वापरा,
  tokens शेअर करू नका आणि अनुप्रयोगाला योग्य असा कमी कालावधी ठेवा.
- **रद्द करण्याची योजना करा.** स्वयंपूर्ण token मुळे आपोआप
  रद्दीकरण किंवा introspection उपलब्ध होत नाही. त्यासाठी identity system
  आणि resource server कडून समर्थन आवश्यक असते.

Identity providers OAuth आणि OpenID Connect
प्रवाहांचा भाग म्हणून tokens जारी करू शकतात. हा स्थानिक सराव token ची कार्यपद्धती दाखवतो, पूर्ण OAuth प्रवाह नाही.

## JWT validation चा अभ्यास

मोठ्या चित्राच्या दृष्टीने आपल्याला हे बदल करावे लागतील:

- **JWT token तयार करायला शिका** आणि तो क्लायंटकडून सर्व्हरकडे पाठवण्यासाठी तयार करा.
- **JWT token ची पडताळणी करा**, आणि ती यशस्वी झाल्यास क्लायंटला आपल्या संसाधनांचा प्रवेश द्या.
- **Token सुरक्षित साठवण**. हा token कसा साठवायचा.
- **routes सुरक्षित करा**. आपल्याला routes सुरक्षित करावे लागतील; आपल्या बाबतीत, routes आणि विशिष्ट MCP वैशिष्ट्यांचे संरक्षण करावे लागेल.
- **token नूतनीकरणाचा विचार करा**. उत्पादनातील identity system
  refresh tokens जारी करून फिरवू शकते; हा स्थानिक सराव तो प्रवाह अंमलात आणत नाही.

### -१- JWT token तयार करा

सर्वप्रथम, JWT token चे पुढील भाग असतात:

- **header**, वापरलेला algorithm आणि token प्रकार.
- **payload**, claims, जसे की sub (token ज्या वापरकर्त्याचे किंवा घटकाचे प्रतिनिधित्व करतो. प्रमाणीकरणाच्या परिस्थितीत हे सहसा userid असते), exp (तो कधी कालबाह्य होतो) role (भूमिका)
- **signature**, secret किंवा private key वापरून स्वाक्षरी केलेली.

यासाठी header, payload आणि त्यांपासून encoded token तयार करावा लागेल.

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

वरील कोडमध्ये आपण:

- तयार केलेल्या RSA private key वापरून RS256 सह token वर स्वाक्षरी केली.
- issuer, audience, subject, client ID, scope, issue time आणि expiry
  claims जोडले; त्यानंतर संबंधित public key वापरून token पडताळला.

**TypeScript**

येथे JWT token तयार करण्यात मदत करणाऱ्या काही dependencies आवश्यक आहेत.
यासाठी [TypeScript solution guide](./solution/typescript/README.md) मधील
setup अनुसरा. त्याचा generator token न छापता `.env.token` च्या जागी नवीन token ठेवतो आणि
मध्ये बदल न करता `.env`. token शेअर करू नका किंवा ही file commit करू नका.
POSIX प्रणालींवर generator लिहिण्यापूर्वी नवीन आणि अस्तित्वातील token files चा प्रवेश
फक्त मालकापुरता मर्यादित करतो. Windows वर file ची ACL स्वतः मर्यादित करा;
POSIX mode bits Windows ACL संरक्षण देत नाहीत.

Dependencies

```sh

npm install jsonwebtoken
npm install --save-dev @types/jsonwebtoken
```

आता हे तयार असल्याने, header आणि payload बनवून त्यातून encoded token तयार करूया.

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

हा token:

HS256 वापरून स्वाक्षरी केलेला आहे
१ तासासाठी वैध आहे
यात sub, name, admin, iat आणि exp यांसारखे claims समाविष्ट आहेत.

### -२- token ची पडताळणी करा

आपल्याला token ची पडताळणीही करावी लागेल. क्लायंटकडून आलेला token खरोखर वैध आहे याची खात्री करण्यासाठी हे सर्व्हरवर करायला हवे. येथे त्याची रचना आणि वैधता तपासण्यापासून अनेक गोष्टी तपासाव्या लागतात. वापरकर्ता तुमच्या प्रणालीत आहे का हे पाहण्यासाठी आणखी तपासण्या जोडण्याचीही शिफारस आहे.

token ची पडताळणी करण्यासाठी, तो वाचता यावा म्हणून decode करा आणि मग त्याची वैधता तपासा:

**Python**

```python
# After defining demonstrate() from the JWT lab:
claims = demonstrate()
print(claims)
```

हे `demonstrate` function public key वापरून signature ची पडताळणी करते आणि
कॉन्फिगर केलेले claims तपासते. पडताळणी अयशस्वी झाल्यास exception येतो.

**TypeScript**

येथे token ची decode केलेली आवृत्ती मिळवण्यासाठी `jwt.verify` वापरावे लागेल; मग तिचे पुढील विश्लेषण करता येईल. ही call अयशस्वी झाल्यास token ची रचना चुकीची आहे किंवा तो आता वैध नाही. 

```typescript
const claims = verifyToken(token);
if (!claims) throw new Error("Invalid or expired token");
```

टीप: आधी सांगितल्याप्रमाणे, हा token आपल्या प्रणालीतील वापरकर्त्याशी संबंधित आहे आणि वापरकर्त्याकडे त्यात नमूद केलेले अधिकार आहेत याची खात्री करण्यासाठी अतिरिक्त तपासण्या करायला हव्यात.

पुढे, role based access control पाहूया; यालाच RBAC असेही म्हणतात.

## भूमिका-आधारित प्रवेश नियंत्रण जोडणे

वेगवेगळ्या भूमिकांना वेगवेगळ्या परवानग्या असतात हे दाखवणे हा यामागचा विचार आहे. उदाहरणार्थ, admin सर्व काही करू शकतो आणि सामान्य वापरकर्ता वाचू/आणि लिहू शकतो, तर guest फक्त वाचू शकतो असे आपण गृहीत धरतो. त्यामुळे परवानगीचे काही संभाव्य स्तर पुढीलप्रमाणे:

- Admin.Write 
- User.Read
- Guest.Read

Roles आणि OAuth scopes एकसारखे नाहीत: identity system roles चे
scopes मध्ये रूपांतर करू शकते, पण पुढील उदाहरणे ते रूपांतर न करता scopes तपासतात.
endpoint-व्यापी तपासणी प्रत्येक विनंतीला लागू होते; अधिक सूक्ष्म
authorization प्रत्येक कृतीसाठीही लागू करणे आवश्यक आहे.

**Python**

यातील [आधीचे verifier configuration](#-2--implement-a-middleware-for-the-server)
संपूर्ण endpoint साठी `required_scopes=["Admin.Write"]` वापरते. हे
setting वेगळा scope आवश्यक ठेवण्यासाठी बदला. ही प्रत्येक tool साठीची परवानगी तपासणी नाही.

Host आणि Origin validation सह सर्व्हर स्थानिकपणे चालवा:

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

हा Node HTTP handler प्रत्येक विनंती पुढे पाठवण्यापूर्वी token तपासतो.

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

हँडलर वापरतो `verifyToken`, आणि नंतर हार्डकोड केलेल्या काही शिकवणी-वापरकर्त्यांची
यादी आणि `User.Read` स्कोप तपासतो. प्रत्यक्ष अनुप्रयोगासाठी विश्वासार्ह ओळख
माहिती आणि प्रत्येक ऑपरेशनला अनुरूप अधिकृतता नियम आवश्यक असतात.

क्लायंट त्याचा तयार केलेला JWT स्थानिक हँडलरकडे पाठवतो:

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

यानंतर, विशिष्ट MCP टूलसाठी अधिकृतता तपासा.

### -3- MCP मध्ये RBAC जोडा

टूल, संसाधन किंवा प्रॉम्प्टनुसार अधिकृतता वेगळी असण्याचीही गरज असू शकते. हे
उदाहरण थेट भूमिका तपासण्याऐवजी टोकनचा स्कोप तपासते. भूमिका-आधारित प्रणालीला
भूमिकांपासून परवानग्यांपर्यंतचा विश्वासार्ह नकाशाही आवश्यक असेल. Python SDK
टूल हँडलरमध्ये सत्यापित प्रवेश टोकन उपलब्ध करून देते:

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

वरील TypeScript हँडलर तपासतो `User.Read` संपूर्ण एंडपॉइंटसाठी; तो
प्रति-टूल अधिकृतता लागू करत नाही. कोणतेही विशेषाधिकार असलेले ऑपरेशन
करण्यापूर्वी विनंतीनुसार तपासणी जोडा; केवळ त्या एंडपॉइंट
तपासणीवर अवलंबून राहू नका.

### सारांश

खालील असाइनमेंटमध्ये प्रमाणीकरण आणि स्कोप तपासण्या वापरून पाहा.

## असाइनमेंट 1: बेअरर क्रेडेन्शियल वापरून MCP सर्व्हर आणि क्लायंट तयार करा

येथे तुम्ही हेडरद्वारे क्रेडेन्शियल पाठवण्याबाबत जे शिकलात ते वापराल.

## उपाय 1

[उपाय 1](./code/README.md)

## असाइनमेंट 2: असाइनमेंट 1 मधील उपाय JWT वापरण्यासाठी अद्ययावत करा

पहिला उपाय घ्या, पण यावेळी त्यात सुधारणा करूया. 

स्थानिक स्थिर बेअरर क्रेडेन्शियलच्या जागी JWT सरावातील क्रेडेन्शियल वापरा.

## उपाय 2

[उपाय 2](./solution/README.md)

## आव्हान

“MCP मध्ये RBAC जोडा” यातील तपासण्यांप्रमाणे प्रति-टूल स्कोप तपासण्या जोडा. भूमिका-आधारित
प्रवेश नियंत्रणासाठी, भूमिकांपासून परवानग्यांपर्यंतचा विश्वासार्ह नकाशाही परिभाषित करा आणि त्याची अंमलबजावणी करा.

## सारांश

या धड्यात प्रमाणीकरण, अधिकृतता, JSON Web Tokens ((JWTs)),
आणि भूमिका-आधारित प्रवेश नियंत्रण ((RBAC))यांची ओळख करून दिली आहे. स्थानिक उदाहरणे शिकण्यासाठीची साधने आहेत;
ती उत्पादन प्रणालींमधील ओळख आणि अधिकृतता नियंत्रणांची जागा घेऊ शकत नाहीत.

आम्ही सानुकूल JWT सह भक्कम पाया तयार केला आहे; पण जसजसा विस्तार होईल, तसतसे आम्ही मानकांवर आधारित ओळख मॉडेलकडे वळत आहोत. Entra किंवा Keycloak सारखा IdP स्वीकारल्यास, टोकन जारी करणे, त्यांची पडताळणी आणि जीवनचक्र व्यवस्थापन हे विश्वासार्ह प्लॅटफॉर्मकडे सोपवता येते — त्यामुळे आम्हाला ॲपच्या लॉजिकवर आणि वापरकर्ता अनुभवावर लक्ष केंद्रित करता येते.

त्यासाठी, आमच्याकडे एक अधिक [प्रगत Entra प्रकरण आहे](../../05-AdvancedTopics/mcp-security-entra/README.md)

## तुमची समज तपासा

1. प्रमाणीकरण आणि अधिकृतता यांत काय फरक आहे?
2. टोकन असण्याचा अर्थ कॉलर प्रत्येक टूल वापरू शकतो असा होतो का?

प्रमाणीकरणामुळे कॉलर कोण आहे हे निश्चित होते. अधिकृतता ठरवते की
तो कॉलर काय करू शकतो. प्रत्येक टूलसाठी अधिकृतता तपासा; केवळ टोकनमुळे
प्रत्येक ऑपरेशनला प्रवेश मिळत नाही.

## पुढे काय

- पुढे: [MCP साठी OAuth](../../05-AdvancedTopics/mcp-oauth2-demo/README.md),
  त्यानंतर [Microsoft Entra सुरक्षा](../../05-AdvancedTopics/mcp-security-entra/README.md).
- पर्यायी: [इतर MCP होस्ट सेट करा](../12-mcp-hosts/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
हा दस्तऐवज AI भाषांतर सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) चा वापर करून अनुवादित केला आहे. जरी आम्ही अचूकतेसाठी प्रयत्न करतो, तरी कृपया लक्षात घ्या की स्वयंचलित भाषांतरांमध्ये त्रुटी किंवा अचूकतेची कमतरता असू शकते. मूळ दस्तऐवज त्याच्या मूळ भाषेत अधिकृत स्रोत मानला पाहिजे. महत्त्वाची माहिती असल्यास, व्यावसायिक मानवी भाषांतराची शिफारस केली जाते. या भाषांतराच्या वापरामुळे उद्भवणाऱ्या कोणत्याही गैरसमज किंवा चुकीच्या अर्थलावणीसाठी आम्ही जबाबदार नाही.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->