# سادہ توثیق

یہ سبق اس ورژن کو ہدف بناتا ہے [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**سطح:** درمیانی۔ **تخمینی وقت:** سیٹ اپ کے وقت کے علاوہ 60–120 منٹ۔
**پیشگی شرط:** [MCP سیکیورٹی](../../02-Security/README.md) اور ایک فعال
مقامی MCP سرور۔

**سیکھنے کا سفر:** [پچھلا: MCP سیکیورٹی](../../02-Security/README.md) |
[اگلا: MCP کے لیے OAuth](../../05-AdvancedTopics/mcp-oauth2-demo/README.md).

یہ سبق OAuth کے
سبق سے پہلے اسناد اور ٹوکن کی توثیق متعارف کراتا ہے۔ اجازت دینے والا سرور ایکسیس ٹوکن جاری کرتا ہے؛ MCP سرور ایک
ریسورس سرور ہے جو ایکسیس دینے سے پہلے ان کی توثیق کرتا ہے۔ Python کی مثال
ایک بیرونی جاری کنندہ درکار کرتی ہے۔ TypeScript کی مثالیں مقامی تدریسی
اسناد استعمال کرتی ہیں اور OAuth کا مکمل نفاذ نہیں ہیں۔

## توثیق سے ہماری کیا مراد ہے؟

Auth، authentication اور authorization کا مخفف ہے۔ اس کا مطلب ہے کہ ہمیں دو کام کرنے ہیں:

- **Authentication** درخواست کنندہ کی شناخت قائم کرتی ہے۔
- **Authorization**, یہ معلوم کرنے کا عمل ہے کہ آیا کسی صارف کو ان مخصوص وسائل تک رسائی ملنی چاہیے جن کی وہ درخواست کر رہا ہے، مثلاً ان آرڈرز یا مصنوعات تک، یا آیا اسے مواد پڑھنے کی اجازت ہے لیکن حذف کرنے کی نہیں۔

## اسناد: ہم نظام کو اپنی شناخت کیسے بتاتے ہیں

ایک کلائنٹ سرور کو ایک سند پیش کرتا ہے۔ مثالوں میں پاس ورڈ، API
کی، یا ایکسیس ٹوکن شامل ہیں۔ ضروری نہیں کہ API key یا bearer token کسی
خاص شخص کی شناخت کرے۔

اسے "Authorization" نامی ہیڈر کے ذریعے اس طرح بھیجا جاتا ہے:

```http
Authorization: Bearer secret123
```

یہ ایک فرضی مثال میں bearer سند دکھاتا ہے، HTTP Basic authentication نہیں۔ Basic میں ہیڈر کی شکل مختلف ہوتی ہے، `Authorization: Basic <base64(username:password)>`۔ حقیقی ایپلیکیشن میں ان دونوں طرح کے رازوں کو کبھی hardcode نہ کریں۔ پھر مجموعی عمل یوں کام کرتا ہے:

صارف کلائنٹ سے ڈیٹا مانگتا ہے۔ کلائنٹ درخواست اور اپنی
سند سرور کو بھیجتا ہے۔ سرور یا تو ڈیٹا واپس کرتا ہے یا
جب سند درست نہ ہو تو 401 کے ساتھ جواب دیتا ہے۔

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

MCP ہینڈلر چلنے سے پہلے ایک authentication layer اسناد کی جانچ کرتی ہے۔
یہ [Python کی مشق](#-2--implement-a-middleware-for-the-server) SDK کو ترتیب دیتی ہے
تاکہ جاری کنندہ کے فراہم کردہ ٹوکن کی توثیق ہو اور `Admin.Write` scope لازم ہو۔
یہ بھی جانچتی ہے کہ اسناد کے بغیر درخواست پر 401 چیلنج ملے۔
یہ [TypeScript کلائنٹ کی مشق](#-3--send-web-request-with-credential-via-header)
مقامی تدریسی سرور کو bearer ٹوکن بھیجتی ہے۔

Python کے بنیادی نمونے کے لیے `mcp:read` درکار ہے؛ اس کے ساتھ ٹوکن حاصل کریں
جو آپ کے چلائے ہوئے سرور کو درکار ہو۔

سرور غائب یا غلط اسناد کو 401 کے ساتھ مسترد کرتا ہے۔ ایسی درست سند
جس کے پاس اجازت نہ ہو، اسے 403 مل سکتا ہے۔

## مشق: authentication نافذ کریں

آئیے اپنے علم کو بروئے کار لائیں اور اسے نافذ کرنے کی کوشش کریں۔ منصوبہ یہ ہے:

سرور

- ایک ویب سرور اور MCP instance بنائیں۔
- سرور کے لیے middleware نافذ کریں۔

کلائنٹ 

- ہیڈر کے ذریعے سند کے ساتھ ویب درخواست بھیجیں۔

### -1- ویب سرور اور MCP instance بنائیں

> [!NOTE]
> TypeScript کی مثالیں authenticated،
> خود کفیل `2026-07-28` درخواستوں کے ساتھ modular SDK 2.4.0 استعمال کرتی ہیں۔ کوئی initialization handshake
> یا protocol session ID نہیں ہے۔ ملاحظہ کریں
> [MCP میں کیا بدلا: 2026-07-28 کی Specification](../../01-CoreConcepts/mcp-2026-07-28.md).

پہلے مرحلے میں ہمیں ویب سرور کا instance اور MCP Server بنانا ہے۔

**Python**

Python SDK 2.3.0 کے authentication interfaces کے ساتھ MCP سرور بنائیں
اور اس کی stateless HTTP app چلائیں۔
[بنیادی نمونے کا سیٹ اپ](./code/basic/python/README.md) یا
[حل کا سیٹ اپ](./solution/python/README.md) ایک الگ ماحول میں استعمال کریں۔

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

اس کوڈ میں ہم:

- verifier، مطلوبہ scope اور protected resource metadata ترتیب دیتے ہیں۔
- ایک clock tool رجسٹر کرتے ہیں اور Host اور Origin کی جانچ کے ساتھ سرور کو loopback پر چلاتے ہیں۔

**TypeScript**

یہاں ہم ایک MCP Server instance بناتے ہیں۔

```typescript
import { createMcpHandler, McpServer } from "@modelcontextprotocol/server";
import { toNodeHandler } from "@modelcontextprotocol/node";
```

استعمال کریں `createMcpHandler` تاکہ ہر درخواست کے لیے نیا سرور بنایا جائے۔ توثیق کے بعد درخواست کو آگے بھیجیں `toNodeHandler`؛ session transports محفوظ نہ کریں:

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

ہینڈلر جدید فی درخواست HTTP فراہم کرتا ہے۔ یہ sessions شروع نہیں کرتا اور نہ ہی الگ GET streams کھولتا ہے۔

اگلا، MCP درخواستوں کو سنبھالنے سے پہلے آنے والی سند کی توثیق کریں۔

### -2- سرور کے لیے middleware نافذ کریں

authentication layer `Authorization` ہیڈر کو جانچتی ہے، اس سے پہلے کہ درخواست
tools کی فہرست بنا سکے، کسی resource کو پڑھ سکے یا MCP کی کوئی دوسری سہولت استعمال کر سکے۔ Python SDK
یہ layer فراہم کرتا ہے؛ TypeScript کی مثال اپنی مقامی token check کرتی ہے۔

**Python**

SDK authentication layer فراہم کرتا ہے۔ سرور چلنے کے بعد ایسی
درخواست جانچیں جس میں `Authorization` ہیڈر موجود نہ ہو:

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

یہاں ہم 401 unauthorized پیغام بھیجتے ہیں کیونکہ کلائنٹ authentication میں ناکام ہو رہا ہے۔

غلط سند پر بھی 401 Unauthorized ملنا چاہیے۔ ایسی درست سند
جس کے پاس اجازت نہ ہو، اسے 403 Forbidden مل سکتا ہے۔ SDK verifier ترتیب دیں:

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

حل میں موجود `JWTVerifier` نفاذ، جاری کنندہ،
audience، signature، expiry اور مطلوبہ claims کی توثیق جاری کنندہ کے JWKS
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

اسناد کو source code سے باہر رکھیں اور قابلِ اعتماد جاری کنندہ اور اس کی
keys کو قابلِ اعتماد deployment configuration کے ذریعے ترتیب دیں۔

**TypeScript**

اوپر دیا گیا Node HTTP server درخواستیں آگے بھیجنے سے پہلے اسناد کی جانچ کرتا ہے۔

ہمیں یہ کرنا ہے:

- درخواست کے متغیر سے تعامل کرکے بھیجی گئی سند کو اس `Authorization` property میں جانچیں۔
- سند کی توثیق کریں؛ درست ہونے پر درخواست کو جاری رہنے دیں تاکہ کلائنٹ کی MCP درخواست اپنا کام کرے (مثلاً tools کی فہرست بنائے، resource پڑھے یا MCP سے متعلق کوئی اور کام کرے).

سب سے پہلے، آغاز کے وقت سرور کی جانب سے تدریسی ٹوکن لازم کریں:

```typescript
const token = process.env.MCP_TOKEN;
if (!token) throw new Error("Set MCP_TOKEN before starting the server");
```

اگلا، درخواست کی سند کا موازنہ کریں اور غائب یا غلط سند کو مسترد کریں:

```typescript
const supplied = Buffer.from(req.headers.authorization ?? "");
if (supplied.length !== expected.length || !timingSafeEqual(supplied, expected)) {
  res.writeHead(401, { "WWW-Authenticate": 'Bearer realm="local-mcp-lesson"' }).end("Unauthorized");
  return;
}
```

غلط سند پر 401 ملتا ہے۔ ایسی درست سند جس کے پاس کسی عمل کے لیے کافی اجازت نہ ہو، اسے 403 ملتا ہے۔

قبول شدہ درخواست MCP handler تک پہنچتی ہے:

```typescript
// Only authenticated requests reach this adapter.
await handler(req, res);
```

ہم نے ویب سرور کو middleware قبول کرنے کے لیے ترتیب دیا ہے تاکہ کلائنٹ کی بھیجی ہوئی سند کی جانچ ہو سکے۔ کلائنٹ کا کیا؟

### -3- ہیڈر کے ذریعے سند کے ساتھ ویب درخواست بھیجیں

ہمیں یقینی بنانا ہے کہ کلائنٹ سند کو ہیڈر کے ذریعے بھیج رہا ہے۔ چونکہ اس کام کے لیے ہم MCP client استعمال کریں گے، ہمیں معلوم کرنا ہوگا کہ یہ کیسے کیا جاتا ہے۔

**Python**

کلائنٹ کے لیے ہمیں اپنی سند کے ساتھ اس طرح ایک ہیڈر بھیجنا ہوگا:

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

غور کریں کہ ہم کس طرح `headers` خاصیت کو HTTP client میں شامل کرتے ہیں `headers={"Authorization": f"Bearer {token}"}`۔ Python SDK 2.x میں headers، timeouts اور auth اس `httpx2.AsyncClient` پر ترتیب دیے جاتے ہیں جسے آپ `streamable_http_client`.

**TypeScript**

ہم اسے دو مراحل میں حل کر سکتے ہیں:

1. اپنی سند کے ساتھ ایک configuration object بھریں۔
2. configuration object کو transport کے حوالے کریں۔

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

یہاں آپ نے اوپر دیکھا کہ ہمیں ایک `options` object بنانا تھا اور اپنے headers کو `requestInit` خاصیت کے تحت رکھنا تھا۔

اہم: لیکن ہم اسے مزید بہتر کیسے بنائیں؟ موجودہ نفاذ میں کچھ مسائل ہیں۔ سب سے پہلے، اس طرح سند بھیجنا کافی خطرناک ہے، جب تک کہ کم از کم HTTPS موجود نہ ہو۔ تب بھی سند چوری ہو سکتی ہے، اس لیے ایسا نظام چاہیے جس میں آپ ٹوکن کو آسانی سے منسوخ کر سکیں اور مزید جانچیں شامل کر سکیں، مثلاً یہ کہ درخواست دنیا کے کس مقام سے آ رہی ہے یا بہت زیادہ تواتر سے تو نہیں آ رہی (bot جیسا رویہ)مختصراً، اس سے متعلق بہت سے خدشات ہیں۔ 

یہ مقامی مثال سیکھنے کا نقطۂ آغاز ہے، production
authentication design نہیں۔ اگلا، JSON Web Token (JWT) فارمیٹ اور ٹوکن پر مبنی ڈیزائن کے لیے درکار
اضافی جانچوں کا جائزہ لیں۔

## JSON Web Tokens، JWT

JWT میں claims ہوتے ہیں اور عموماً اس پر دستخط کیے جاتے ہیں تاکہ وصول کنندہ اس کی
سالمیت جانچ سکے۔ صرف JWT سے درخواست کنندہ کی شناخت کی توثیق نہیں ہوتی اور نہ ہی محفوظ
authorization کی ضمانت ملتی ہے:

- **استعمال سے پہلے توثیق کریں.** signature، مجاز algorithm، issuer،
  audience، expiry اور اپنی پالیسی کے تحت درکار دیگر تمام claims کی جانچ کریں۔ ٹوکن کو decode کرنا
  توثیق نہیں ہے۔
- **رسائی محدود کریں.** ہر عمل کے لیے scopes یا roles کی جانچ کریں۔ Claims خود بخود
  اجازتوں کا نفاذ نہیں کرتے، اور دستخط شدہ payload ضروری نہیں کہ
  encrypted ہو۔
- **اسناد کی حفاظت کریں.** مقامی loopback سے باہر HTTPS استعمال کریں، ٹوکن
  بانٹنے سے گریز کریں اور ایپلیکیشن کے مطابق مختصر میعاد رکھیں۔
- **منسوخی کا منصوبہ بنائیں.** خود کفیل ٹوکن خود بخود
  منسوخی یا introspection فراہم نہیں کرتا۔ ان کے لیے شناختی نظام
  اور resource server کی معاونت درکار ہے۔

شناخت فراہم کرنے والے OAuth اور OpenID Connect
کے flows کے حصے کے طور پر ٹوکن جاری کر سکتے ہیں۔ یہ مقامی مشق ٹوکن کے طریقۂ کار دکھاتی ہے، مکمل OAuth flow نہیں۔

## JWT کی توثیق کا جائزہ

اعلیٰ سطح پر ہمیں یہ تبدیلیاں کرنی ہیں:

- **JWT ٹوکن بنانا سیکھیں** اور اسے کلائنٹ سے سرور کو بھیجنے کے لیے تیار کریں۔
- **JWT ٹوکن کی توثیق کریں**, اور درست ہونے پر کلائنٹ کو ہمارے resources تک رسائی دیں۔
- **ٹوکن کو محفوظ رکھیں**. ہم اس ٹوکن کو کیسے محفوظ کرتے ہیں۔
- **routes کی حفاظت کریں**. ہمیں routes کی حفاظت کرنی ہے؛ ہمارے معاملے میں routes اور مخصوص MCP features دونوں محفوظ کرنے ہیں۔
- **ٹوکن کی تجدید پر غور کریں**. ایک production شناختی نظام
  refresh tokens جاری اور تبدیل کر سکتا ہے؛ یہ مقامی مشق اس flow کو نافذ نہیں کرتی۔

### -1- JWT ٹوکن بنائیں

سب سے پہلے، JWT ٹوکن کے درج ذیل حصے ہوتے ہیں:

- **header**, استعمال شدہ algorithm اور ٹوکن کی قسم۔
- **payload**, claims، جیسے sub (یعنی وہ صارف یا entity جس کی نمائندگی ٹوکن کرتا ہے۔ auth کے معاملے میں یہ عموماً userid ہوتا ہے)، exp (یعنی اس کے ختم ہونے کا وقت) role (یعنی کردار)
- **signature**, کسی secret یا private key سے دستخط شدہ۔

اس کے لیے ہمیں header، payload اور ان سے encoded token بنانا ہوگا۔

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

اوپر کے کوڈ میں ہم نے:

- RS256 استعمال کرکے اور بنائی گئی RSA private key سے ٹوکن پر دستخط کیے۔
- issuer، audience، subject، client ID، scope، اجرا کا وقت اور expiry
  claims شامل کیے، پھر متعلقہ public key سے ٹوکن کی توثیق کی۔

**TypeScript**

یہاں ہمیں کچھ dependencies درکار ہوں گی جو JWT ٹوکن بنانے میں مدد کریں گی۔
پیروی کریں [TypeScript کے حل کی رہنمائی](./solution/typescript/README.md) میں
سیٹ اپ کے لیے۔ اس کا generator، ٹوکن کو پرنٹ کیے بغیر، `.env.token` کی جگہ نیا ٹوکن بناتا ہے اور
میں ترمیم کیے بغیر `.env`۔ ٹوکن شیئر نہ کریں اور فائل commit نہ کریں۔
POSIX نظاموں میں generator لکھنے سے پہلے نئی اور پہلے سے موجود ٹوکن فائلوں تک رسائی صرف
مالک تک محدود کرتا ہے۔ Windows پر فائل کی ACL خود محدود کریں؛
POSIX mode bits، Windows ACL کی حفاظت فراہم نہیں کرتے۔

Dependencies

```sh

npm install jsonwebtoken
npm install --save-dev @types/jsonwebtoken
```

اب جبکہ یہ تیار ہے، آئیے header اور payload بنائیں اور ان کے ذریعے encoded token تیار کریں۔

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

یہ ٹوکن:

HS256 سے دستخط شدہ ہے
ایک گھنٹے تک کارآمد ہے
اس میں sub، name، admin، iat اور exp جیسے claims شامل ہیں۔

### -2- ٹوکن کی توثیق کریں

ہمیں ٹوکن کی توثیق بھی کرنی ہوگی۔ یہ کام سرور پر کرنا چاہیے تاکہ یقینی ہو کہ کلائنٹ کی بھیجی ہوئی چیز واقعی درست ہے۔ یہاں ہمیں کئی جانچیں کرنی چاہئیں، مثلاً اس کی ساخت سے لے کر اس کے درست ہونے تک۔ آپ کو مزید جانچیں بھی شامل کرنے کی ترغیب دی جاتی ہے، تاکہ معلوم ہو سکے کہ صارف آپ کے نظام میں موجود ہے یا نہیں اور مزید باتیں۔

ٹوکن کی توثیق کے لیے ہمیں اسے decode کرنا ہوگا تاکہ اسے پڑھ کر اس کی درستی کی جانچ شروع کر سکیں:

**Python**

```python
# After defining demonstrate() from the JWT lab:
claims = demonstrate()
print(claims)
```

یہ `demonstrate` function public key سے signature کی توثیق کرتا ہے اور
ترتیب دیے گئے claims کی جانچ کرتا ہے۔ توثیق ناکام ہونے پر exception پیدا ہوتا ہے۔

**TypeScript**

یہاں ہمیں `jwt.verify` کو کال کرکے ٹوکن کا decoded ورژن حاصل کرنا ہوگا تاکہ اس کا مزید تجزیہ کر سکیں۔ اگر یہ کال ناکام ہو تو اس کا مطلب ہے کہ ٹوکن کی ساخت غلط ہے یا اس کی میعاد ختم ہو چکی ہے۔ 

```typescript
const claims = verifyToken(token);
if (!claims) throw new Error("Invalid or expired token");
```

نوٹ: جیسا کہ پہلے بتایا گیا ہے، ہمیں اضافی جانچیں کرنی چاہئیں تاکہ یقین ہو کہ یہ ٹوکن ہمارے نظام کے کسی صارف کی نشاندہی کرتا ہے اور صارف کو واقعی وہ حقوق حاصل ہیں جن کا یہ دعویٰ کرتا ہے۔

اگلا، آئیے role-based access control، جسے RBAC بھی کہتے ہیں، دیکھتے ہیں۔

## role-based access control شامل کرنا

مقصد یہ ظاہر کرنا ہے کہ مختلف کرداروں کے پاس مختلف اجازتیں ہیں۔ مثال کے طور پر، فرض کریں کہ منتظم سب کچھ کر سکتا ہے، عام صارف پڑھ اور/لکھ سکتا ہے، جبکہ مہمان صرف پڑھ سکتا ہے۔ اس لیے اجازتوں کی چند ممکنہ سطحیں یہ ہیں:

- Admin.Write 
- User.Read
- Guest.Read

Roles اور OAuth scopes ایک جیسے نہیں ہیں: شناختی نظام roles کو
scopes سے منسلک کر سکتا ہے، لیکن ذیل کی مثالیں اس
تعلق کو نافذ کرنے کے بجائے scopes کی جانچ کرتی ہیں۔ endpoint کی سطح پر کی جانے والی جانچ ہر درخواست پر لاگو ہوتی ہے؛ زیادہ باریک سطح کی
authorization ہر انفرادی عمل پر بھی نافذ ہونی چاہیے۔

**Python**

یہ [پہلے والی verifier configuration](#-2--implement-a-middleware-for-the-server)
استعمال کرتی ہے `required_scopes=["Admin.Write"]` جو پورے endpoint کے لیے ہے۔ اس
setting کو بدل کر ایک مختلف scope لازم کریں۔ یہ ہر tool کے لیے الگ اجازت کی جانچ نہیں ہے۔

Host اور Origin کی توثیق کے ساتھ سرور مقامی طور پر چلائیں:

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

یہ Node HTTP handler ہر درخواست کو آگے بھیجنے سے پہلے ٹوکن کی جانچ کرتا ہے۔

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

ہینڈلر استعمال کرتا ہے `verifyToken`، پھر ہارڈ کوڈ کردہ تدریسی صارفین کی ایک چھوٹی سی
فہرست اور `User.Read` اسکوپ کو چیک کرتا ہے۔ ایک حقیقی ایپلیکیشن کو قابلِ اعتماد شناختی
ڈیٹا اور ہر آپریشن کے لیے موزوں اجازت کے قواعد درکار ہوتے ہیں۔

کلائنٹ اپنا تیار کردہ JWT مقامی ہینڈلر کو بھیجتا ہے:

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

اگلا، کسی مخصوص MCP ٹول کے لیے اجازت چیک کریں۔

### -3- MCP میں RBAC شامل کریں

اجازت کا انحصار ٹول، وسائل یا پرامپٹ کے لحاظ سے بھی مختلف ہو سکتا ہے۔ یہ
مثال براہِ راست کردار نہیں بلکہ ٹوکن کے اسکوپ کو چیک کرتی ہے۔ کردار پر مبنی نظام کو
کرداروں اور اجازتوں کے درمیان قابلِ اعتماد نقشہ بھی درکار ہوگا۔ Python SDK
تصدیق شدہ ایکسیس ٹوکن کو ٹول ہینڈلر میں دستیاب کرتا ہے:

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

اوپر دیا گیا TypeScript ہینڈلر `User.Read` پورے اینڈپوائنٹ کے لیے چیک کرتا ہے؛ یہ
فی ٹول اجازت نافذ نہیں کرتا۔ کسی مراعات یافتہ آپریشن کو انجام دینے سے پہلے،
صرف اس اینڈپوائنٹ چیک پر
انحصار کرنے کے بجائے، درخواست کے لیے مخصوص چیک شامل کریں۔

### خلاصہ

ذیل کی مشقوں میں تصدیق اور اسکوپ کے چیکس آزما کر دیکھیں۔

## مشق 1: بیئرر اسناد استعمال کرتے ہوئے MCP سرور اور کلائنٹ بنائیں

یہاں آپ ہیڈرز کے ذریعے اسناد بھیجنے کے بارے میں سیکھی گئی باتوں کو استعمال کریں گے۔

## حل 1

[حل 1](./code/README.md)

## مشق 2: مشق 1 کے حل کو اپ گریڈ کرکے JWT استعمال کریں

پہلا حل لیں، لیکن اس بار اسے بہتر بنائیں۔ 

مقامی مقررہ بیئرر سند کو JWT مشق سے بدل دیں۔

## حل 2

[حل 2](./solution/README.md)

## چیلنج

"MCP میں RBAC شامل کریں" میں دیے گئے طریقے کی طرح فی ٹول اسکوپ چیکس شامل کریں۔ کردار پر مبنی
رسائی کے کنٹرول کے لیے، کردار اور اجازت کے درمیان قابلِ اعتماد نقشہ بھی متعین کریں اور اس کا نفاذ کریں۔

## خلاصہ

یہ سبق تصدیق، اجازت، JSON Web Tokens ((JWTs)),
اور کردار پر مبنی رسائی کے کنٹرول ((RBAC))کا تعارف کراتا ہے۔ مقامی مثالیں تدریسی مقاصد کے لیے ہیں،
اور یہ پروڈکشن میں شناخت اور اجازت کے کنٹرولز کا متبادل نہیں ہیں۔

ہم نے حسبِ ضرورت JWTs کے ساتھ ایک مضبوط بنیاد قائم کی ہے، لیکن جیسے جیسے ہمارا پیمانہ بڑھتا ہے، ہم معیارات پر مبنی شناختی ماڈل کی طرف بڑھ رہے ہیں۔ Entra یا Keycloak جیسے IdP کو اپنانے سے ٹوکن جاری کرنے، ان کی توثیق اور ان کے لائف سائیکل کے انتظام کی ذمہ داری ایک قابلِ اعتماد پلیٹ فارم کو سونپی جا سکتی ہے — جس سے ہم ایپ کی منطق اور صارف کے تجربے پر توجہ دے سکتے ہیں۔

اس کے لیے ہمارے پاس ایک مزید [اعلیٰ درجے کا Entra باب ہے](../../05-AdvancedTopics/mcp-security-entra/README.md)

## اپنی سمجھ جانچیں

1. تصدیق اور اجازت میں کیا فرق ہے؟
2. کیا ٹوکن رکھنے کا مطلب ہے کہ کال کرنے والا ہر ٹول چلا سکتا ہے؟

تصدیق یہ ثابت کرتی ہے کہ کال کرنے والا کون ہے۔ اجازت طے کرتی ہے کہ
وہ کال کرنے والا کیا کر سکتا ہے۔ ہر ٹول کے لیے اجازت چیک کریں؛ صرف ٹوکن
ہونے سے ہر آپریشن تک رسائی نہیں ملتی۔

## اگلا کیا ہے

- اگلا: [MCP کے لیے OAuth](../../05-AdvancedTopics/mcp-oauth2-demo/README.md),
  اس کے بعد [Microsoft Entra سیکیورٹی](../../05-AdvancedTopics/mcp-security-entra/README.md).
- اختیاری: [دیگر MCP ہوسٹس سیٹ اپ کریں](../12-mcp-hosts/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ڈس کلیمر**:
یہ دستاویز AI ترجمہ سروس [Co-op Translator](https://github.com/Azure/co-op-translator) کے ذریعے ترجمہ کی گئی ہے۔ جبکہ ہم درستگی کے لیے کوشاں ہیں، براہ کرم اس بات سے آگاہ رہیں کہ خودکار ترجمے میں غلطیاں یا عدم درستیاں ہو سکتی ہیں۔ اصل دستاویز اپنے مادری زبان میں مستند ماخذ سمجھی جائے گی۔ حساس معلومات کے لیے پیشہ ور انسانی ترجمہ کی سفارش کی جاتی ہے۔ اس ترجمے کے استعمال سے پیدا ہونے والی کسی بھی غلط فہمی یا غلط تشریح کی ذمہ داری ہم قبول نہیں کرتے۔
<!-- CO-OP TRANSLATOR DISCLAIMER END -->