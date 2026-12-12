# सरल प्रमाणीकरण

यह पाठ लक्षित करता है [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**स्तर:** मध्यम। **अनुमानित समय:** सेटअप को छोड़कर, 60–120 मिनट।
**पूर्वापेक्षा:** [MCP security](../../02-Security/README.md) और एक कार्यशील
स्थानीय MCP सर्वर।

**क्रम:** [पिछला: MCP security](../../02-Security/README.md) |
[अगला: OAuth for MCP](../../05-AdvancedTopics/mcp-oauth2-demo/README.md).

यह पाठ OAuth पाठ से पहले क्रेडेंशियल और टोकन सत्यापन का परिचय देता है।
एक प्राधिकरण सर्वर एक्सेस टोकन जारी करता है; MCP सर्वर एक
रिसोर्स सर्वर है, जो एक्सेस देने से पहले उनका सत्यापन करता है। Python उदाहरण
के लिए बाहरी इश्यूअर आवश्यक है। TypeScript उदाहरण स्थानीय शिक्षण
क्रेडेंशियल का उपयोग करते हैं और पूर्ण OAuth कार्यान्वयन नहीं हैं।

## प्रमाणीकरण से हमारा क्या मतलब है?

Auth, authentication और authorization का संक्षिप्त रूप है। विचार यह है कि हमें दो काम करने हैं:

- **प्रमाणीकरण** कॉल करने वाले की पहचान स्थापित करता है।
- **प्राधिकरण**, यह पता लगाने की प्रक्रिया है कि उपयोगकर्ता के पास उन विशिष्ट संसाधनों तक पहुँच होनी चाहिए या नहीं, जिनकी वह माँग कर रहा है—उदाहरण के लिए, ये ऑर्डर या उत्पाद; या, एक अन्य उदाहरण के तौर पर, क्या उसे सामग्री पढ़ने की अनुमति है, लेकिन उसे हटाने की नहीं।

## क्रेडेंशियल: हम सिस्टम को कैसे बताते हैं कि हम कौन हैं

क्लाइंट सर्वर को एक क्रेडेंशियल देता है। उदाहरणों में पासवर्ड, API
key या access token शामिल हैं। API key या bearer token से ज़रूरी नहीं कि
किसी खास व्यक्ति की पहचान हो।

इसे इस तरह "Authorization" नाम के हेडर के ज़रिए भेजा जाता है:

```http
Authorization: Bearer secret123
```

यह एक खिलौना उदाहरण में bearer क्रेडेंशियल दिखाता है, HTTP Basic authentication नहीं। Basic में हेडर का रूप अलग होता है, `Authorization: Basic <base64(username:password)>`। वास्तविक एप्लिकेशन में किसी भी प्रकार के सीक्रेट को कभी हार्डकोड न करें। समग्र प्रवाह इस तरह काम करता है:

उपयोगकर्ता क्लाइंट से डेटा माँगता है। क्लाइंट अपना अनुरोध और
क्रेडेंशियल सर्वर को भेजता है। सर्वर या तो डेटा लौटाता है या
क्रेडेंशियल अमान्य होने पर 401 के साथ जवाब देता है।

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

MCP हैंडलर चलने से पहले एक प्रमाणीकरण लेयर क्रेडेंशियल की जाँच करती है।
यह [Python अभ्यास](#-2--implement-a-middleware-for-the-server) SDK को इस तरह कॉन्फ़िगर करता है कि वह इश्यूअर द्वारा दिए गए टोकन का सत्यापन करे और
scope की आवश्यकता रखे। `Admin.Write` स्कोप।
यह यह भी जाँचता है कि बिना क्रेडेंशियल वाले अनुरोध को 401 चैलेंज मिले।
यह [TypeScript क्लाइंट अभ्यास](#-3--send-web-request-with-credential-via-header)
स्थानीय शिक्षण सर्वर को bearer टोकन भेजता है।

Python का basic नमूना इसके बजाय `mcp:read` की माँग करता है; जिस सर्वर को आप चला रहे हैं, उसके लिए आवश्यक
scope वाला टोकन माँगें।

सर्वर अनुपस्थित या अमान्य क्रेडेंशियल को 401 के साथ अस्वीकार करता है। वैध क्रेडेंशियल
के पास अनुमति न हो, तो उसे 403 मिल सकता है।

## अभ्यास: प्रमाणीकरण लागू करें

आइए, अपने ज्ञान का उपयोग करके इसे लागू करने की कोशिश करें। योजना यह है:

सर्वर

- एक वेब सर्वर और MCP इंस्टेंस बनाएँ।
- सर्वर के लिए एक मिडलवेयर लागू करें।

क्लाइंट 

- हेडर के ज़रिए क्रेडेंशियल सहित वेब अनुरोध भेजें।

### -1- एक वेब सर्वर और MCP इंस्टेंस बनाएँ

> [!NOTE]
> TypeScript उदाहरण authenticated, स्व-निहित अनुरोधों के साथ
> modular SDK 2.4.0 का उपयोग करते हैं। `2026-07-28` इसमें initialization handshake
> या protocol session ID नहीं है। देखें
> [MCP में क्या बदला: 2026-07-28 विनिर्देश](../../01-CoreConcepts/mcp-2026-07-28.md).

पहले चरण में, हमें वेब सर्वर इंस्टेंस और MCP सर्वर बनाना है।

**Python**

Python SDK 2.3.0 के authentication interfaces का उपयोग करके MCP सर्वर बनाएँ
और उसका stateless HTTP app चलाएँ। अलग वातावरण में
[basic नमूना सेटअप](./code/basic/python/README.md) या
[समाधान का सेटअप](./solution/python/README.md) देखें।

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

इस कोड में हम:

- verifier, आवश्यक scope और protected resource metadata कॉन्फ़िगर करते हैं।
- एक clock tool पंजीकृत करते हैं और Host तथा Origin जाँच के साथ सर्वर को loopback पर चलाते हैं।

**TypeScript**

यहाँ हम MCP Server इंस्टेंस बनाते हैं।

```typescript
import { createMcpHandler, McpServer } from "@modelcontextprotocol/server";
import { toNodeHandler } from "@modelcontextprotocol/node";
```

प्रत्येक अनुरोध के लिए नया सर्वर बनाने हेतु `createMcpHandler` का उपयोग करें। अनुरोध को आगे भेजने से पहले प्रमाणित करें `toNodeHandler`; session transports संग्रहीत न करें:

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

हैंडलर आधुनिक, प्रति-अनुरोध HTTP सेवा देता है। यह sessions शुरू नहीं करता या अलग GET streams नहीं खोलता।

इसके बाद, MCP अनुरोधों को संभालने से पहले आने वाले क्रेडेंशियल का सत्यापन करें।

### -2- सर्वर के लिए एक मिडलवेयर लागू करें

प्रमाणीकरण लेयर `Authorization` हेडर की जाँच करती है, इससे पहले कि कोई अनुरोध
टूल सूचीबद्ध कर सके, रिसोर्स पढ़ सके या कोई अन्य MCP सुविधा इस्तेमाल कर सके। Python SDK
यह लेयर देता है; TypeScript उदाहरण अपना स्थानीय टोकन-जाँच करता है।

**Python**

SDK प्रमाणीकरण लेयर देता है। सर्वर चलने के बाद, ऐसे
अनुरोध की जाँच करें जिसमें `Authorization` हेडर न हो:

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

यहाँ हम 401 unauthorized संदेश भेजते हैं, क्योंकि क्लाइंट प्रमाणीकरण में विफल हो रहा है।

अमान्य क्रेडेंशियल पर भी 401 Unauthorized मिलना चाहिए। बिना अनुमति वाला वैध क्रेडेंशियल
403 Forbidden पा सकता है। SDK verifier कॉन्फ़िगर करें:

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

समाधान में दिया गया `JWTVerifier` कार्यान्वयन इश्यूअर,
audience, हस्ताक्षर, समय-सीमा और आवश्यक दावों का सत्यापन इश्यूअर की JWKS का उपयोग करके करता है।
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

क्रेडेंशियल को सोर्स कोड से बाहर रखें और विश्वसनीय इश्यूअर तथा उसकी keys को
विश्वसनीय deployment configuration के ज़रिए कॉन्फ़िगर करें।

**TypeScript**

ऊपर दिया Node HTTP सर्वर अनुरोधों को आगे भेजने से पहले क्रेडेंशियल की जाँच करता है।

हमें यह करना है:

- अनुरोध वेरिएबल से संपर्क करके, दिए गए क्रेडेंशियल की जाँच करें `Authorization` प्रॉपर्टी में।
- क्रेडेंशियल का सत्यापन करें और वैध होने पर अनुरोध को आगे बढ़ने दें, ताकि क्लाइंट का MCP अनुरोध अपना काम कर सके (जैसे टूल सूचीबद्ध करना, रिसोर्स पढ़ना या MCP से जुड़ा कोई और काम).

सबसे पहले, स्टार्टअप के समय सर्वर-साइड शिक्षण टोकन आवश्यक करें:

```typescript
const token = process.env.MCP_TOKEN;
if (!token) throw new Error("Set MCP_TOKEN before starting the server");
```

इसके बाद, अनुरोध के क्रेडेंशियल की तुलना करें और अनुपस्थित या अमान्य होने पर उसे अस्वीकार करें:

```typescript
const supplied = Buffer.from(req.headers.authorization ?? "");
if (supplied.length !== expected.length || !timingSafeEqual(supplied, expected)) {
  res.writeHead(401, { "WWW-Authenticate": 'Bearer realm="local-mcp-lesson"' }).end("Unauthorized");
  return;
}
```

अमान्य क्रेडेंशियल पर 401 मिलता है। किसी ऑपरेशन के लिए अपर्याप्त अनुमति वाले वैध क्रेडेंशियल पर 403 मिलता है।

स्वीकृत अनुरोध MCP हैंडलर तक पहुँचता है:

```typescript
// Only authenticated requests reach this adapter.
await handler(req, res);
```

हमने वेब सर्वर को ऐसा सेट किया है कि वह क्लाइंट द्वारा भेजे जाने की उम्मीद वाले क्रेडेंशियल की जाँच के लिए मिडलवेयर स्वीकार करे। क्लाइंट का क्या?

### -3- हेडर के ज़रिए क्रेडेंशियल सहित वेब अनुरोध भेजें

हमें सुनिश्चित करना है कि क्लाइंट हेडर के ज़रिए क्रेडेंशियल भेज रहा है। इसके लिए हम MCP क्लाइंट का उपयोग करेंगे, इसलिए हमें समझना होगा कि यह कैसे किया जाता है।

**Python**

क्लाइंट के लिए, हमें इस तरह अपने क्रेडेंशियल वाला हेडर भेजना होगा:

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

ध्यान दें कि हम HTTP क्लाइंट की `headers` प्रॉपर्टी को इस तरह भरते हैं `headers={"Authorization": f"Bearer {token}"}`। Python SDK 2.x में, headers, timeouts और auth को उस `httpx2.AsyncClient` पर कॉन्फ़िगर किया जाता है जिसे आप `streamable_http_client`.

**TypeScript**

हम इसे दो चरणों में कर सकते हैं:

1. अपने क्रेडेंशियल के साथ एक configuration object भरें।
2. configuration object को transport को दें।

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

यहाँ आप देख सकते हैं कि हमें एक `options` object बनाना था और अपने headers को उसकी `requestInit` प्रॉपर्टी में रखना था।

महत्वपूर्ण: लेकिन हम इसे यहाँ से बेहतर कैसे बना सकते हैं? मौजूदा कार्यान्वयन में कुछ समस्याएँ हैं। सबसे पहले, इस तरह क्रेडेंशियल भेजना काफ़ी जोखिम भरा है, जब तक कि कम-से-कम आपके पास HTTPS न हो। तब भी, क्रेडेंशियल चोरी हो सकता है, इसलिए आपको ऐसी प्रणाली चाहिए जिसमें टोकन को आसानी से रद्द किया जा सके और अतिरिक्त जाँचें जोड़ी जा सकें—जैसे यह पता करना कि अनुरोध दुनिया के किस हिस्से से आ रहा है और क्या अनुरोध बहुत बार तो नहीं हो रहा (बॉट जैसा व्यवहार); संक्षेप में, कई तरह की चिंताएँ हैं। 

यह स्थानीय उदाहरण सीखने का शुरुआती बिंदु है, उत्पादन के लिए
प्रमाणीकरण डिज़ाइन नहीं। आगे, JSON Web Token (JWT) फ़ॉर्मैट और टोकन-आधारित डिज़ाइन के लिए ज़रूरी
अतिरिक्त जाँचों के बारे में जानें।

## JSON Web Tokens, JWT

JWT में claims होते हैं और अक्सर उस पर हस्ताक्षर किए जाते हैं, ताकि प्राप्तकर्ता उसकी
अखंडता जाँच सके। अकेला JWT किसी कॉल करने वाले को प्रमाणित नहीं करता या सुरक्षित
प्राधिकरण की गारंटी नहीं देता:

- **उपयोग से पहले सत्यापन करें.** हस्ताक्षर, अनुमत algorithm, issuer,
  audience, समय-सीमा और अपनी नीति के लिए आवश्यक अन्य claims जाँचें। टोकन को decode करना
  सत्यापन नहीं है।
- **पहुँच सीमित करें.** हर ऑपरेशन के लिए scopes या roles जाँचें। Claims अपने-आप
  अनुमतियाँ लागू नहीं करते, और हस्ताक्षरित payload ज़रूरी नहीं कि
  एन्क्रिप्टेड हो।
- **क्रेडेंशियल सुरक्षित रखें.** स्थानीय loopback से बाहर HTTPS का उपयोग करें,
  टोकन साझा करने से बचें और एप्लिकेशन के अनुरूप कम समय-सीमा रखें।
- **निरस्तीकरण की योजना बनाएँ.** स्व-निहित टोकन अपने-आप
  निरस्तीकरण या introspection नहीं देता। इनके लिए पहचान प्रणाली
  और resource server का समर्थन आवश्यक है।

पहचान प्रदाता OAuth और OpenID Connect
प्रवाहों के हिस्से के रूप में टोकन जारी कर सकते हैं। यह स्थानीय अभ्यास टोकन की कार्यप्रणाली दिखाता है, पूरा OAuth प्रवाह नहीं।

## JWT सत्यापन का अन्वेषण

तो, व्यापक स्तर पर हमें ये बदलाव करने हैं:

- **JWT टोकन बनाना सीखें** और उसे क्लाइंट से सर्वर तक भेजने के लिए तैयार करें।
- **JWT टोकन का सत्यापन करें**, और वैध होने पर क्लाइंट को हमारे संसाधनों तक पहुँच दें।
- **टोकन का सुरक्षित भंडारण**. हम इस टोकन को कैसे संग्रहीत करते हैं।
- **रूट सुरक्षित करें**. हमें रूट सुरक्षित करने हैं; हमारे मामले में, हमें रूट और विशिष्ट MCP सुविधाएँ सुरक्षित करनी हैं।
- **टोकन नवीनीकरण पर विचार करें**. उत्पादन पहचान प्रणाली
  refresh tokens जारी और rotate कर सकती है; यह स्थानीय अभ्यास उस प्रवाह को लागू नहीं करता।

### -1- JWT टोकन बनाएँ

सबसे पहले, JWT टोकन के निम्नलिखित हिस्से होते हैं:

- **header**, इस्तेमाल किया गया algorithm और token का प्रकार।
- **payload**, claims, जैसे sub (वह उपयोगकर्ता या इकाई जिसे टोकन दर्शाता है। प्रमाणीकरण के मामले में, यह आम तौर पर userid होता है), exp (यह कब समाप्त होगा) role (भूमिका)
- **signature**, जिस पर किसी secret या private key से हस्ताक्षर किए गए हों।

इसके लिए हमें header, payload और उनसे encoded token बनाना होगा।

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

ऊपर दिए कोड में हमने:

- बनाई गई RSA private key का उपयोग करके RS256 से टोकन पर हस्ताक्षर किए।
- issuer, audience, subject, client ID, scope, issue time और expiry
  claims जोड़े, फिर संबंधित public key से टोकन का सत्यापन किया।

**TypeScript**

यहाँ हमें JWT टोकन बनाने में मदद करने वाली कुछ dependencies चाहिए।
इसके लिए [TypeScript समाधान मार्गदर्शिका](./solution/typescript/README.md) में
सेटअप देखें। इसका generator टोकन को प्रिंट किए बिना `.env.token` को बदल देता है और
में संशोधन किए बिना `.env`। टोकन साझा न करें और फ़ाइल commit न करें।
POSIX सिस्टम पर, generator लिखने से पहले नई और मौजूदा टोकन फ़ाइलों की पहुँच
केवल मालिक तक सीमित करता है। Windows पर, फ़ाइल की ACL स्वयं सीमित करें;
POSIX mode bits Windows ACL सुरक्षा नहीं देते।

Dependencies

```sh

npm install jsonwebtoken
npm install --save-dev @types/jsonwebtoken
```

अब जबकि यह तैयार है, आइए header और payload बनाएँ और उनसे encoded token तैयार करें।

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

यह टोकन:

HS256 से हस्ताक्षरित है
1 घंटे के लिए वैध है
इसमें sub, name, admin, iat और exp जैसे claims हैं।

### -2- टोकन का सत्यापन करें

हमें टोकन का सत्यापन भी करना होगा। यह काम सर्वर पर करना चाहिए, ताकि सुनिश्चित हो कि क्लाइंट जो भेज रहा है वह वास्तव में वैध है। यहाँ हमें उसकी संरचना से लेकर वैधता तक कई जाँचें करनी चाहिए। आपको यह देखने के लिए दूसरी जाँचें जोड़ने के लिए भी प्रोत्साहित किया जाता है कि उपयोगकर्ता आपके सिस्टम में है या नहीं और भी बहुत कुछ।

टोकन का सत्यापन करने के लिए, हमें उसे decode करना होगा ताकि हम उसे पढ़ सकें और फिर उसकी वैधता की जाँच शुरू कर सकें:

**Python**

```python
# After defining demonstrate() from the JWT lab:
claims = demonstrate()
print(claims)
```

यह `demonstrate` फ़ंक्शन public key से हस्ताक्षर की पुष्टि करता है और
कॉन्फ़िगर किए गए claims की जाँच करता है। सत्यापन विफल होने पर exception आता है।

**TypeScript**

यहाँ हमें `jwt.verify` को कॉल करना होगा, ताकि टोकन का decoded संस्करण मिले जिसका हम आगे विश्लेषण कर सकें। अगर यह कॉल विफल होती है, तो इसका अर्थ है कि टोकन की संरचना गलत है या वह अब वैध नहीं है। 

```typescript
const claims = verifyToken(token);
if (!claims) throw new Error("Invalid or expired token");
```

ध्यान दें: जैसा कि पहले बताया गया है, हमें यह सुनिश्चित करने के लिए अतिरिक्त जाँचें करनी चाहिए कि यह टोकन हमारे सिस्टम के किसी उपयोगकर्ता को दर्शाता है और उपयोगकर्ता के पास वे अधिकार हैं जिनका दावा टोकन करता है।

आगे, role based access control पर नज़र डालें, जिसे RBAC भी कहते हैं।

## role based access control जोड़ना

विचार यह है कि अलग-अलग भूमिकाओं की अलग-अलग अनुमतियाँ हों। उदाहरण के लिए, हम मानते हैं कि admin सब कुछ कर सकता है और सामान्य उपयोगकर्ता पढ़ और/लिख सकता है, जबकि guest केवल पढ़ सकता है। इसलिए, अनुमतियों के कुछ संभावित स्तर ये हैं:

- Admin.Write 
- User.Read
- Guest.Read

Roles और OAuth scopes एक जैसे नहीं हैं: पहचान प्रणाली roles को
scopes से जोड़ सकती है, लेकिन नीचे दिए उदाहरण इस
mapping को लागू करने के बजाय scopes की जाँच करते हैं। पूरे endpoint पर लागू जाँच हर अनुरोध पर लागू होती है; अधिक सूक्ष्म
प्राधिकरण को अलग-अलग ऑपरेशनों के लिए भी लागू करना होगा।

**Python**

पहले दिया गया [verifier configuration](#-2--implement-a-middleware-for-the-server)
पूरे endpoint के लिए `required_scopes=["Admin.Write"]` का उपयोग करता है। इसे बदलकर
अलग scope आवश्यक करें। यह हर tool के लिए अलग अनुमति-जाँच नहीं है।

Host और Origin सत्यापन के साथ सर्वर स्थानीय रूप से चलाएँ:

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

यह Node HTTP handler हर अनुरोध को आगे भेजने से पहले टोकन की जाँच करता है।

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

हैंडलर उपयोग करता है `verifyToken`, फिर शिक्षण के लिए हार्डकोड किए गए कुछ उपयोगकर्ताओं की
सूची और `User.Read` स्कोप की जाँच करता है। एक वास्तविक एप्लिकेशन को भरोसेमंद पहचान
डेटा और प्रत्येक कार्रवाई के लिए उपयुक्त प्राधिकरण नियमों की आवश्यकता होती है।

क्लाइंट अपना जनरेट किया हुआ JWT स्थानीय हैंडलर को भेजता है:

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

इसके बाद, किसी विशिष्ट MCP टूल के लिए प्राधिकरण की जाँच करें।

### -3- MCP में RBAC जोड़ें

प्राधिकरण टूल, संसाधन या प्रॉम्प्ट के अनुसार भी अलग-अलग हो सकता है। यह
उदाहरण सीधे किसी भूमिका की नहीं, बल्कि टोकन स्कोप की जाँच करता है। भूमिका-आधारित सिस्टम में
भूमिकाओं और अनुमतियों के बीच भरोसेमंद मैपिंग की भी आवश्यकता होगी। Python SDK
टूल हैंडलर में सत्यापित एक्सेस टोकन उपलब्ध कराता है:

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

ऊपर दिया गया TypeScript हैंडलर `User.Read` पूरे एंडपॉइंट के लिए जाँच करता है; यह
प्रति-टूल प्राधिकरण लागू नहीं करता। किसी भी विशेषाधिकार-प्राप्त कार्रवाई को
करने से पहले अनुरोध-विशिष्ट जाँच जोड़ें; केवल उस एंडपॉइंट की जाँच पर
निर्भर न रहें।

### निष्कर्ष

नीचे दिए गए अभ्यासों में प्रमाणीकरण और स्कोप की जाँचें लागू करके देखें।

## अभ्यास 1: बेयरर क्रेडेंशियल का उपयोग करके MCP सर्वर और क्लाइंट बनाएँ

यहाँ आप हेडर के ज़रिए क्रेडेंशियल भेजने के बारे में सीखी गई बातों का उपयोग करेंगे।

## समाधान 1

[समाधान 1](./code/README.md)

## अभ्यास 2: अभ्यास 1 के समाधान को JWT का उपयोग करने के लिए अपग्रेड करें

पहला समाधान लें, लेकिन इस बार उसे बेहतर बनाएँ। 

स्थानीय स्थिर बेयरर क्रेडेंशियल को JWT अभ्यास से बदलें।

## समाधान 2

[समाधान 2](./solution/README.md)

## चुनौती

“MCP में RBAC जोड़ें” में दिए गए तरीके जैसे प्रति-टूल स्कोप चेक जोड़ें। भूमिका-आधारित
एक्सेस कंट्रोल के लिए, भूमिकाओं और अनुमतियों के बीच भरोसेमंद मैपिंग भी परिभाषित करें और लागू करें।

## सारांश

इस पाठ में प्रमाणीकरण, प्राधिकरण, JSON Web Tokens (JWT),
और भूमिका-आधारित एक्सेस कंट्रोल (RBAC)का परिचय दिया गया है। स्थानीय उदाहरण शिक्षण के साधन हैं,
वे उत्पादन परिवेश के लिए पहचान और प्राधिकरण नियंत्रणों का विकल्प नहीं हैं।

हमने कस्टम JWT के साथ एक मज़बूत आधार तैयार किया है, लेकिन जैसे-जैसे हम विस्तार कर रहे हैं, हम मानक-आधारित पहचान मॉडल की ओर बढ़ रहे हैं। Entra या Keycloak जैसे IdP को अपनाने से हम टोकन जारी करने, सत्यापन और जीवनचक्र प्रबंधन का काम एक भरोसेमंद प्लेटफ़ॉर्म को सौंप सकते हैं—और इस तरह ऐप लॉजिक तथा उपयोगकर्ता अनुभव पर ध्यान केंद्रित कर सकते हैं।

इसके लिए, हमारे पास एक और [Entra पर उन्नत अध्याय है](../../05-AdvancedTopics/mcp-security-entra/README.md)

## अपनी समझ परखें

1. प्रमाणीकरण और प्राधिकरण में क्या अंतर है?
2. क्या टोकन रखने का मतलब है कि कॉलर हर टूल चला सकता है?

प्रमाणीकरण यह स्थापित करता है कि कॉलर कौन है। प्राधिकरण यह तय करता है कि
वह कॉलर क्या कर सकता है। हर टूल के लिए प्राधिकरण की जाँच करें; केवल टोकन होने से
हर कार्रवाई की अनुमति नहीं मिलती।

## आगे क्या

- अगला: [MCP के लिए OAuth](../../05-AdvancedTopics/mcp-oauth2-demo/README.md),
  इसके बाद [Microsoft Entra सुरक्षा](../../05-AdvancedTopics/mcp-security-entra/README.md).
- वैकल्पिक: [अन्य MCP होस्ट सेट अप करें](../12-mcp-hosts/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
इस दस्तावेज़ का अनुवाद AI अनुवाद सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) का उपयोग करके किया गया है। जबकि हम सटीकता के लिए प्रयास करते हैं, कृपया ध्यान दें कि स्वचालित अनुवादों में त्रुटियाँ या अशुद्धियाँ हो सकती हैं। मूल दस्तावेज़ अपनी मूल भाषा में ही प्रामाणिक स्रोत माना जाना चाहिए। महत्वपूर्ण जानकारी के लिए, पेशेवर मानव अनुवाद की सिफारिश की जाती है। इस अनुवाद के उपयोग से उत्पन्न किसी भी गलतफहमी या गलत व्याख्या के लिए हम उत्तरदायी नहीं हैं।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->