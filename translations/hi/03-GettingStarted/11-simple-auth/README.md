# सरल प्रमाणीकरण

यह पाठ लक्षित है [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**स्तर:** मध्यम। **अनुमानित समय:** सेटअप को छोड़कर 60–120 मिनट।
**पूर्वापेक्षा:** [MCP सुरक्षा](../../02-Security/README.md) और एक चालू
स्थानीय MCP सर्वर।

**क्रम:** [पिछला: MCP सुरक्षा](../../02-Security/README.md) |
[अगला: MCP के लिए OAuth](../../05-AdvancedTopics/mcp-oauth2-demo/README.md).

यह पाठ OAuth पाठ से पहले क्रेडेंशियल और टोकन सत्यापन का परिचय देता है।
एक प्राधिकरण सर्वर एक्सेस टोकन जारी करता है; MCP सर्वर एक
संसाधन सर्वर है, जो एक्सेस देने से पहले उन्हें सत्यापित करता है। Python उदाहरण के
लिए बाहरी जारीकर्ता आवश्यक है। TypeScript उदाहरणों में स्थानीय शिक्षण
क्रेडेंशियल उपयोग किए गए हैं और ये पूर्ण OAuth कार्यान्वयन नहीं हैं।

## प्रमाणीकरण से हमारा क्या मतलब है?

Auth, authentication और authorization का संक्षिप्त रूप है। इसका मतलब है कि हमें दो काम करने होते हैं:

- **प्रमाणीकरण** कॉलर की पहचान स्थापित करता है।
- **प्राधिकरण**, यह पता लगाने की प्रक्रिया है कि किसी उपयोगकर्ता को उन विशिष्ट संसाधनों तक पहुँच मिलनी चाहिए या नहीं, जिनका वह अनुरोध कर रहा है; उदाहरण के लिए, ये ऑर्डर या उत्पाद। एक और उदाहरण यह है कि क्या उसे सामग्री पढ़ने की अनुमति है, लेकिन उसे हटाने की नहीं।

## क्रेडेंशियल: हम सिस्टम को कैसे बताते हैं कि हम कौन हैं

क्लाइंट सर्वर को एक क्रेडेंशियल देता है। इसके उदाहरणों में पासवर्ड, API
की या एक्सेस टोकन शामिल हैं। API की या बेयरर टोकन से ज़रूरी नहीं कि
किसी खास व्यक्ति की पहचान हो।

इसे "Authorization" नाम के हेडर के ज़रिए इस तरह भेजा जाता है:

```http
Authorization: Bearer secret123
```

यह एक खिलौना उदाहरण में बेयरर क्रेडेंशियल दिखाता है, HTTP Basic प्रमाणीकरण नहीं। Basic में हेडर का प्रारूप अलग होता है, `Authorization: Basic <base64(username:password)>`. किसी वास्तविक एप्लिकेशन में इनमें से किसी भी प्रकार के सीक्रेट को कभी हार्डकोड न करें। फिर समग्र प्रवाह इस तरह काम करता है:

उपयोगकर्ता क्लाइंट से डेटा माँगता है। क्लाइंट अनुरोध और अपना
क्रेडेंशियल सर्वर को भेजता है। सर्वर या तो डेटा लौटाता है या
क्रेडेंशियल अमान्य होने पर 401 का जवाब देता है।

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

MCP हैंडलर चलने से पहले प्रमाणीकरण परत क्रेडेंशियल की जाँच करती है।
यह [Python अभ्यास](#-2--implement-a-middleware-for-the-server) कॉन्फ़िगर करता है
SDK को, ताकि वह जारीकर्ता द्वारा दिए गए टोकन सत्यापित करे और `Admin.Write` स्कोप
की आवश्यकता रखे।
यह यह भी जाँचता है कि बिना क्रेडेंशियल वाले अनुरोध को 401 चुनौती मिले। [TypeScript क्लाइंट अभ्यास](#-3--send-web-request-with-credential-via-header)
स्थानीय शिक्षण सर्वर को बेयरर टोकन भेजता है।

Python का बुनियादी नमूना इसके बजाय `mcp:read` की आवश्यकता रखता है; सर्वर द्वारा आवश्यक
स्कोप वाला टोकन माँगें।

सर्वर अनुपस्थित या अमान्य क्रेडेंशियल को 401 के साथ अस्वीकार करता है। ऐसा वैध क्रेडेंशियल
जिसके पास अनुमति नहीं है, उसे 403 मिल सकता है।

## अभ्यास: प्रमाणीकरण लागू करें

आइए, अपने ज्ञान का उपयोग करके इसे लागू करने का प्रयास करें। योजना यह है:

सर्वर

- एक वेब सर्वर और MCP इंस्टेंस बनाएँ।
- सर्वर के लिए मिडलवेयर लागू करें।

क्लाइंट 

- हेडर के ज़रिए क्रेडेंशियल सहित वेब अनुरोध भेजें।

### -1- वेब सर्वर और MCP इंस्टेंस बनाएँ

> [!NOTE]
> TypeScript उदाहरणों में प्रमाणीकृत,
> स्वयं-सम्पूर्ण `2026-07-28` अनुरोधों के साथ modular SDK 2.4.0 का उपयोग होता है। कोई initialization handshake
> या protocol session ID नहीं है। देखें
> [MCP में क्या बदला: 2026-07-28 का विनिर्देश](../../01-CoreConcepts/mcp-2026-07-28.md).

पहले चरण में हमें वेब सर्वर इंस्टेंस और MCP सर्वर बनाना है।

**Python**

Python SDK 2.3.0 के प्रमाणीकरण इंटरफ़ेस से MCP सर्वर बनाएँ
और उसका stateless HTTP ऐप चलाएँ।
[बुनियादी नमूने का सेटअप](./code/basic/python/README.md) या
[समाधान का सेटअप](./solution/python/README.md) अलग परिवेश में अपनाएँ।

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

- सत्यापक, आवश्यक स्कोप और संरक्षित संसाधन मेटाडेटा कॉन्फ़िगर करते हैं।
- एक clock टूल पंजीकृत करते हैं और Host तथा Origin जाँच के साथ सर्वर को loopback पर चलाते हैं।

**TypeScript**

यहाँ हम MCP Server इंस्टेंस बनाते हैं।

```typescript
import { createMcpHandler, McpServer } from "@modelcontextprotocol/server";
import { toNodeHandler } from "@modelcontextprotocol/node";
```

उपयोग करें `createMcpHandler` ताकि हर अनुरोध के लिए नया सर्वर बनाया जा सके। अनुरोध आगे भेजने से पहले प्रमाणीकरण करें `toNodeHandler`; session transports संग्रहीत न करें:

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

हैंडलर आधुनिक प्रति-अनुरोध HTTP सेवा देता है। यह सेशन शुरू नहीं करता या अलग GET स्ट्रीम नहीं खोलता।

इसके बाद, MCP अनुरोधों को संभालने से पहले आने वाले क्रेडेंशियल को सत्यापित करें।

### -2- सर्वर के लिए मिडलवेयर लागू करें

प्रमाणीकरण परत `Authorization` हेडर की जाँच करती है, इससे पहले कि कोई अनुरोध
टूल सूचीबद्ध कर सके, संसाधन पढ़ सके या MCP की कोई अन्य सुविधा इस्तेमाल कर सके। Python SDK
यह परत उपलब्ध कराता है; TypeScript उदाहरण अपनी ओर से स्थानीय टोकन जाँच करता है।

**Python**

SDK प्रमाणीकरण परत देता है। सर्वर चालू होने पर, ऐसे
अनुरोध की जाँच करें जिसमें `Authorization` हेडर मौजूद न हो:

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

अमान्य क्रेडेंशियल पर भी 401 Unauthorized लौटना चाहिए। वैध क्रेडेंशियल
जिसके पास अनुमति नहीं है, उसे 403 Forbidden मिल सकता है। SDK सत्यापक कॉन्फ़िगर करें:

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

समाधान में `JWTVerifier` कार्यान्वयन जारीकर्ता,
ऑडियंस, हस्ताक्षर, समाप्ति और आवश्यक दावों को जारीकर्ता के JWKS का उपयोग करके सत्यापित करता है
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

क्रेडेंशियल को सोर्स कोड से बाहर रखें और विश्वसनीय जारीकर्ता तथा उसकी
कीज़ को विश्वसनीय परिनियोजन कॉन्फ़िगरेशन के माध्यम से सेट करें।

**TypeScript**

ऊपर दिया गया Node HTTP सर्वर अनुरोधों को आगे भेजने से पहले क्रेडेंशियल जाँचता है।

हमें यह करना है:

- अनुरोध चर के साथ काम करके, पास किए गए क्रेडेंशियल को उसकी `Authorization` प्रॉपर्टी में जाँचें।
- क्रेडेंशियल सत्यापित करें; सही होने पर अनुरोध को आगे बढ़ने दें, ताकि क्लाइंट का MCP अनुरोध अपेक्षित काम करे (जैसे टूल सूचीबद्ध करना, संसाधन पढ़ना या MCP से जुड़ा कोई अन्य काम).

पहले, स्टार्टअप के समय सर्वर-साइड शिक्षण टोकन आवश्यक करें:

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

अमान्य क्रेडेंशियल पर 401 लौटता है। किसी कार्रवाई के लिए अपर्याप्त अनुमति वाले वैध क्रेडेंशियल पर 403 लौटता है।

स्वीकृत अनुरोध MCP हैंडलर तक पहुँचता है:

```typescript
// Only authenticated requests reach this adapter.
await handler(req, res);
```

हमने वेब सर्वर को इस तरह सेट किया है कि वह क्लाइंट द्वारा भेजे जाने वाले क्रेडेंशियल की जाँच के लिए मिडलवेयर स्वीकार करे। क्लाइंट का क्या?

### -3- हेडर के ज़रिए क्रेडेंशियल सहित वेब अनुरोध भेजें

हमें यह सुनिश्चित करना है कि क्लाइंट क्रेडेंशियल को हेडर के ज़रिए भेजे। ऐसा करने के लिए हम MCP क्लाइंट का उपयोग करेंगे, इसलिए हमें पता लगाना होगा कि यह कैसे किया जाता है।

**Python**

क्लाइंट के लिए, हमें अपने क्रेडेंशियल वाला हेडर इस तरह देना होगा:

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

ध्यान दें कि हम HTTP क्लाइंट की `headers` प्रॉपर्टी को इस तरह भरते हैं `headers={"Authorization": f"Bearer {token}"}`. Python SDK 2.x में हेडर, टाइमआउट और auth को उस `httpx2.AsyncClient` में कॉन्फ़िगर किया जाता है जिसे आप `streamable_http_client`.

**TypeScript**

हम इसे दो चरणों में कर सकते हैं:

1. अपने क्रेडेंशियल वाला कॉन्फ़िगरेशन ऑब्जेक्ट भरें।
2. कॉन्फ़िगरेशन ऑब्जेक्ट को ट्रांसपोर्ट में पास करें।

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

ऊपर आप देख सकते हैं कि हमें एक `options` ऑब्जेक्ट बनाना था और अपने हेडर को उसकी `requestInit` प्रॉपर्टी के अंतर्गत रखना था।

महत्वपूर्ण: लेकिन यहाँ से इसे बेहतर कैसे बनाएँ? मौजूदा कार्यान्वयन में कुछ समस्याएँ हैं। सबसे पहले, इस तरह क्रेडेंशियल पास करना काफी जोखिम भरा है, जब तक कि कम-से-कम आपके पास HTTPS न हो। तब भी, क्रेडेंशियल चोरी हो सकता है, इसलिए आपको ऐसी प्रणाली चाहिए जिसमें टोकन को आसानी से रद्द किया जा सके और अतिरिक्त जाँचें की जा सकें, जैसे कि अनुरोध दुनिया के किस हिस्से से आ रहा है और क्या अनुरोध बहुत बार तो नहीं हो रहा (बॉट-जैसा व्यवहार)—संक्षेप में, चिंताओं की एक पूरी शृंखला है। 

यह स्थानीय उदाहरण सीखने की शुरुआत है, उत्पादन-स्तर का
प्रमाणीकरण डिज़ाइन नहीं। आगे, JSON Web Token (JWT) प्रारूप और टोकन-आधारित डिज़ाइन के लिए आवश्यक
अतिरिक्त जाँचों को जानें।

## JSON Web Tokens, JWT

JWT में दावे होते हैं और अक्सर उस पर हस्ताक्षर किए जाते हैं, ताकि प्राप्तकर्ता उसकी
अखंडता जाँच सके। अकेला JWT कॉलर को प्रमाणित नहीं करता और न ही सुरक्षित
प्राधिकरण की गारंटी देता है:

- **उपयोग से पहले सत्यापित करें.** हस्ताक्षर, अनुमत एल्गोरिदम, जारीकर्ता,
  ऑडियंस, समाप्ति और आपकी नीति के अनुसार अन्य आवश्यक दावों की जाँच करें। टोकन को डिकोड करना
  सत्यापन नहीं है।
- **पहुँच सीमित करें.** हर कार्रवाई के लिए स्कोप या भूमिकाएँ जाँचें। दावे अपने-आप
  अनुमतियाँ लागू नहीं करते, और हस्ताक्षरित पेलोड का एन्क्रिप्टेड होना ज़रूरी नहीं है।
  है।
- **क्रेडेंशियल सुरक्षित रखें.** स्थानीय loopback के बाहर HTTPS का उपयोग करें, टोकन साझा न करें,
  और एप्लिकेशन के अनुकूल कम अवधि वाले टोकन इस्तेमाल करें।
- **रद्द करने की योजना बनाएँ.** स्वयं-सम्पूर्ण टोकन में अपने-आप
  रद्द करने या आत्मनिरीक्षण की सुविधा नहीं होती। इसके लिए पहचान प्रणाली
  और संसाधन सर्वर का समर्थन आवश्यक है।

पहचान प्रदाता OAuth और OpenID Connect
प्रवाहों के हिस्से के रूप में टोकन जारी कर सकते हैं। यह स्थानीय अभ्यास टोकन की कार्यप्रणाली दिखाता है, पूर्ण OAuth प्रवाह नहीं।

## JWT सत्यापन की पड़ताल

तो, मोटे तौर पर हमें ये बदलाव करने होंगे:

- **JWT टोकन बनाना सीखें** और उसे क्लाइंट से सर्वर तक भेजने के लिए तैयार करें।
- **JWT टोकन सत्यापित करें**, और सही होने पर क्लाइंट को हमारे संसाधनों तक पहुँच दें।
- **टोकन का सुरक्षित भंडारण**. हम इस टोकन को कैसे संग्रहीत करते हैं।
- **रूट सुरक्षित करें**. हमें रूट सुरक्षित करने होंगे; हमारे मामले में, रूट और MCP की विशिष्ट सुविधाओं को सुरक्षित रखना होगा।
- **टोकन नवीनीकरण पर विचार करें**. उत्पादन पहचान प्रणाली रिफ़्रेश टोकन जारी और रोटेट
  कर सकती है; यह स्थानीय अभ्यास उस प्रवाह को लागू नहीं करता।

### -1- JWT टोकन बनाएँ

सबसे पहले, JWT टोकन के निम्नलिखित भाग होते हैं:

- **हेडर**, उपयोग किया गया एल्गोरिदम और टोकन प्रकार।
- **पेलोड**, दावे, जैसे sub (वह उपयोगकर्ता या इकाई जिसका प्रतिनिधित्व टोकन करता है। प्रमाणीकरण के संदर्भ में यह आम तौर पर userid होता है), exp (टोकन कब समाप्त होगा) role (भूमिका)
- **हस्ताक्षर**, किसी सीक्रेट या निजी कुंजी से हस्ताक्षरित।

इसके लिए हमें हेडर, पेलोड और उनसे एन्कोड किया गया टोकन बनाना होगा।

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

ऊपर दिए गए कोड में हमने:

- तैयार की गई RSA निजी कुंजी से RS256 का उपयोग करके टोकन पर हस्ताक्षर किए।
- जारीकर्ता, ऑडियंस, विषय, क्लाइंट ID, स्कोप, जारी करने का समय और समाप्ति
  के दावे जोड़े, फिर संबंधित सार्वजनिक कुंजी से टोकन सत्यापित किया।

**TypeScript**

यहाँ हमें कुछ निर्भरताओं की ज़रूरत होगी, जो JWT टोकन बनाने में मदद करेंगी।
अनुसरण करें [TypeScript समाधान मार्गदर्शिका](./solution/typescript/README.md) में दिए गए
सेटअप के निर्देशों का। इसका जनरेटर टोकन को प्रिंट किए बिना `.env.token` को बदलता है या
में बदलाव किए बिना `.env`है। टोकन साझा न करें और फ़ाइल कमिट न करें।
POSIX सिस्टम पर, जनरेटर लिखने से पहले नई और मौजूदा टोकन फ़ाइलों की पहुँच केवल
मालिक तक सीमित करता है। Windows पर फ़ाइल की ACL खुद सीमित करें;
POSIX मोड बिट्स Windows ACL सुरक्षा प्रदान नहीं करते।

निर्भरताएँ

```sh

npm install jsonwebtoken
npm install --save-dev @types/jsonwebtoken
```

अब जबकि यह तैयार है, आइए हेडर और पेलोड बनाएँ और उनसे एन्कोड किया गया टोकन तैयार करें।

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
1 घंटे तक वैध है
इसमें sub, name, admin, iat और exp जैसे दावे शामिल हैं।

### -2- टोकन सत्यापित करें

हमें टोकन सत्यापित भी करना होगा। यह काम सर्वर पर करना चाहिए, ताकि सुनिश्चित हो कि क्लाइंट जो भेज रहा है वह वास्तव में वैध है। यहाँ हमें उसकी संरचना से लेकर वैधता तक कई जाँचें करनी चाहिए। आपको यह देखने के लिए अतिरिक्त जाँचें जोड़ने के लिए भी प्रोत्साहित किया जाता है कि उपयोगकर्ता आपके सिस्टम में है या नहीं और इससे आगे की जाँचें भी करें।

टोकन सत्यापित करने के लिए हमें उसे डिकोड करना होगा, ताकि उसे पढ़ सकें और फिर उसकी वैधता जाँचना शुरू कर सकें:

**Python**

```python
# After defining demonstrate() from the JWT lab:
claims = demonstrate()
print(claims)
```

यह `demonstrate` फ़ंक्शन सार्वजनिक कुंजी से हस्ताक्षर सत्यापित करता है और
कॉन्फ़िगर किए गए दावों की जाँच करता है। सत्यापन विफल होने पर अपवाद उठता है।

**TypeScript**

यहाँ हमें `jwt.verify` को कॉल करना होगा, ताकि टोकन का डिकोड किया हुआ संस्करण मिले जिसकी हम आगे जाँच कर सकें। यह कॉल विफल होने का मतलब है कि टोकन की संरचना गलत है या वह अब वैध नहीं है। 

```typescript
const claims = verifyToken(token);
if (!claims) throw new Error("Invalid or expired token");
```

ध्यान दें: जैसा पहले बताया गया है, हमें यह सुनिश्चित करने के लिए अतिरिक्त जाँचें करनी चाहिए कि यह टोकन हमारे सिस्टम के किसी उपयोगकर्ता से जुड़ा है और उपयोगकर्ता के पास वे अधिकार हैं जिनका यह दावा करता है।

अब भूमिका-आधारित पहुँच नियंत्रण पर नज़र डालते हैं, जिसे RBAC भी कहा जाता है।

## भूमिका-आधारित पहुँच नियंत्रण जोड़ना

विचार यह है कि अलग-अलग भूमिकाओं के लिए अलग-अलग अनुमतियाँ तय की जाएँ। उदाहरण के लिए, हम मानते हैं कि व्यवस्थापक सब कुछ कर सकता है और सामान्य उपयोगकर्ता पढ़ने/और लिखने का काम कर सकता है, जबकि अतिथि केवल पढ़ सकता है। इसलिए, अनुमति के कुछ संभावित स्तर ये हैं:

- Admin.Write 
- User.Read
- Guest.Read

भूमिकाएँ और OAuth स्कोप एक जैसी चीज़ें नहीं हैं: पहचान प्रणाली भूमिकाओं को
स्कोप से जोड़ सकती है, लेकिन नीचे दिए गए उदाहरण उस मैपिंग को लागू करने के बजाय
स्कोप की जाँच करते हैं। पूरे एंडपॉइंट पर लागू जाँच हर अनुरोध पर असर डालती है; अधिक बारीक
प्राधिकरण को अलग-अलग कार्रवाइयों के लिए भी लागू करना होगा।

**Python**

यह [पहले का सत्यापक कॉन्फ़िगरेशन](#-2--implement-a-middleware-for-the-server)
उपयोग करता है `required_scopes=["Admin.Write"]` पूरे एंडपॉइंट के लिए। इसे बदलें
ताकि कोई दूसरा स्कोप आवश्यक हो। यह प्रति-टूल अनुमति जाँच नहीं है।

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

यह Node HTTP हैंडलर हर अनुरोध को आगे भेजने से पहले टोकन जाँचता है।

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

हैंडलर उपयोग करता है `verifyToken`, फिर शिक्षण के लिए बनाए गए उपयोगकर्ताओं की एक छोटी, हार्डकोड की गई
सूची और `User.Read` स्कोप की जाँच करता है। वास्तविक एप्लिकेशन को विश्वसनीय पहचान
डेटा और प्रत्येक ऑपरेशन के लिए उपयुक्त प्राधिकरण नियमों की आवश्यकता होती है।

क्लाइंट अपना जनरेट किया गया JWT स्थानीय हैंडलर को भेजता है:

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

इसके बाद, किसी खास MCP टूल के लिए प्राधिकरण की जाँच करें।

### -3- MCP में RBAC जोड़ें

टूल, संसाधन या प्रॉम्प्ट के अनुसार भी प्राधिकरण अलग-अलग होना पड़ सकता है। यह
उदाहरण सीधे किसी भूमिका की नहीं, बल्कि टोकन स्कोप की जाँच करता है। भूमिका-आधारित
सिस्टम में भूमिकाओं और अनुमतियों के बीच विश्वसनीय मैपिंग भी आवश्यक होगी। Python SDK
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
प्रति-टूल प्राधिकरण लागू नहीं करता। किसी विशेषाधिकार-प्राप्त ऑपरेशन को
करने से पहले अनुरोध-विशिष्ट जाँच जोड़ें, न कि केवल उस एंडपॉइंट की
जाँच पर निर्भर रहें।

### सारांश

नीचे दिए गए असाइनमेंट में प्रमाणीकरण और स्कोप की जाँचें लागू करके देखें।

## असाइनमेंट 1: बेयरर क्रेडेंशियल का उपयोग करके MCP सर्वर और क्लाइंट बनाएँ

यहाँ आप हेडर के ज़रिए क्रेडेंशियल भेजने के बारे में सीखी गई बातों का उपयोग करेंगे।

## समाधान 1

[समाधान 1](./code/README.md)

## असाइनमेंट 2: JWT का उपयोग करने के लिए असाइनमेंट 1 के समाधान को अपग्रेड करें

पहला समाधान लें, लेकिन इस बार उसे बेहतर बनाएँ। 

स्थानीय स्थिर बेयरर क्रेडेंशियल को JWT अभ्यास से बदलें।

## समाधान 2

[समाधान 2](./solution/README.md)

## चुनौती

“MCP में RBAC जोड़ें” में दिए गए तरीकों की तरह प्रति-टूल स्कोप जाँचें जोड़ें। भूमिका-आधारित
एक्सेस कंट्रोल के लिए, भूमिकाओं और अनुमतियों के बीच विश्वसनीय मैपिंग भी परिभाषित करें और लागू करें।

## सारांश

इस पाठ में प्रमाणीकरण, प्राधिकरण, JSON Web Tokens ((JWTs)),
और भूमिका-आधारित एक्सेस कंट्रोल ((RBAC))का परिचय दिया गया है। स्थानीय उदाहरण शिक्षण के लिए हैं,
न कि उत्पादन परिवेश के पहचान और प्राधिकरण नियंत्रणों के विकल्प के रूप में।

हमने कस्टम JWT के साथ एक मज़बूत आधार तैयार किया है, लेकिन जैसे-जैसे हम विस्तार कर रहे हैं, हम मानक-आधारित पहचान मॉडल की ओर बढ़ रहे हैं। Entra या Keycloak जैसे IdP को अपनाने से हम टोकन जारी करने, सत्यापन और जीवनचक्र प्रबंधन का काम एक विश्वसनीय प्लेटफ़ॉर्म को सौंप सकते हैं—जिससे हम ऐप के लॉजिक और उपयोगकर्ता अनुभव पर ध्यान केंद्रित कर सकें।

इसके लिए, हमारे पास एक और [Entra पर उन्नत अध्याय है](../../05-AdvancedTopics/mcp-security-entra/README.md)

## अपनी समझ जाँचें

1. प्रमाणीकरण और प्राधिकरण में क्या अंतर है?
2. क्या टोकन रखने का मतलब है कि कॉल करने वाला हर टूल इस्तेमाल कर सकता है?

प्रमाणीकरण यह स्थापित करता है कि कॉल करने वाला कौन है। प्राधिकरण तय करता है कि
वह कॉलर क्या कर सकता है। हर टूल के लिए प्राधिकरण की जाँच करें; केवल टोकन
होने से हर ऑपरेशन तक पहुँच नहीं मिल जाती।

## आगे क्या है

- अगला: [MCP के लिए OAuth](../../05-AdvancedTopics/mcp-oauth2-demo/README.md),
  इसके बाद [Microsoft Entra सुरक्षा](../../05-AdvancedTopics/mcp-security-entra/README.md).
- वैकल्पिक: [अन्य MCP होस्ट सेट अप करें](../12-mcp-hosts/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
इस दस्तावेज़ का अनुवाद AI अनुवाद सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) का उपयोग करके किया गया है। जबकि हम सटीकता के लिए प्रयास करते हैं, कृपया ध्यान दें कि स्वचालित अनुवादों में त्रुटियाँ या अशुद्धियाँ हो सकती हैं। मूल दस्तावेज़ अपनी मूल भाषा में ही प्रामाणिक स्रोत माना जाना चाहिए। महत्वपूर्ण जानकारी के लिए, पेशेवर मानव अनुवाद की सिफारिश की जाती है। इस अनुवाद के उपयोग से उत्पन्न किसी भी गलतफहमी या गलत व्याख्या के लिए हम उत्तरदायी नहीं हैं।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->