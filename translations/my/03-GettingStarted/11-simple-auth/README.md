# ရိုးရှင်းသော အထောက်အထားစစ်ဆေးခြင်း

ဤသင်ခန်းစာသည် [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**အဆင့်:** အလယ်အလတ်။ **ခန့်မှန်းကြာချိန်:** ပြင်ဆင်ချိန်မပါဘဲ ၆၀–၁၂၀ မိနစ်။
**ကြိုတင်လိုအပ်ချက်:** [MCP security](../../02-Security/README.md) နှင့် အလုပ်လုပ်နေသော
ပြည်တွင်း MCP ဆာဗာတစ်ခု။

**သင်ခန်းစာလမ်းကြောင်း:** [ယခင်သင်ခန်းစာ- MCP security](../../02-Security/README.md) |
[နောက်သင်ခန်းစာ- OAuth for MCP](../../05-AdvancedTopics/mcp-oauth2-demo/README.md).

ဤသင်ခန်းစာတွင် OAuth
သင်ခန်းစာမတိုင်မီ အထောက်အထားများနှင့် တိုကင်စစ်ဆေးအတည်ပြုခြင်းကို မိတ်ဆက်ပေးသည်။ ခွင့်ပြုချက်ဆာဗာတစ်ခုက ဝင်ရောက်ခွင့်တိုကင်များကို ထုတ်ပေးပြီး MCP ဆာဗာသည်
၎င်းတို့ကို စစ်ဆေးအတည်ပြုပြီးမှ ဝင်ရောက်ခွင့်ပေးသည့် ရင်းမြစ်ဆာဗာဖြစ်သည်။ Python ဥပမာတွင် ပြင်ပထုတ်ပေးသူတစ်ခု လိုအပ်သည်။ TypeScript ဥပမာများတွင် ဒေသတွင်းသင်ကြားရေး
အထောက်အထားများကို အသုံးပြုထားပြီး
OAuth ကို အပြည့်အဝ အကောင်အထည်ဖော်ထားခြင်း မဟုတ်ပါ။

## Auth ဆိုတာ ဘာကိုဆိုလိုသလဲ။

Auth သည် authentication နှင့် authorization တို့၏ အတိုကောက်ဖြစ်သည်။ ကျွန်ုပ်တို့ လုပ်ဆောင်ရန် လိုအပ်သည့်အရာ နှစ်ခုရှိသည်-

- **Authentication** ခေါ်ဆိုသူ၏ အထောက်အထားကို သတ်မှတ်ပေးသည်။
- **Authorization**, အသုံးပြုသူတစ်ဦးသည် တောင်းဆိုထားသော ဤသီးခြားရင်းမြစ်များ၊ ဥပမာ ဤအော်ဒါများ သို့မဟုတ် ထုတ်ကုန်များကို ဝင်ရောက်ခွင့်ရှိမရှိ၊ သို့မဟုတ် အကြောင်းအရာကို ဖတ်ခွင့်ရှိသော်လည်း ဖျက်ခွင့်မရှိခြင်းကဲ့သို့ ခွင့်ပြုချက်ရှိမရှိကို ဆုံးဖြတ်သည့် လုပ်ငန်းစဉ်ဖြစ်သည်။

## အထောက်အထားများ- ကျွန်ုပ်တို့ ဘယ်သူဖြစ်ကြောင်း စနစ်ကို ပြောပြခြင်း

ကလိုင်းယင့်တစ်ခုက ဆာဗာထံ အထောက်အထားတစ်ခု ပေးပို့သည်။ ဥပမာများတွင် စကားဝှက်၊ API
ကီး သို့မဟုတ် ဝင်ရောက်ခွင့်တိုကင်တို့ ပါဝင်သည်။ API ကီး သို့မဟုတ် bearer တိုကင်သည်
သီးခြားလူတစ်ဦးကို ဖော်ထုတ်ပေးမည်ဟု မဆိုလိုပါ။

ဤသို့ "Authorization" ဟုခေါ်သော ခေါင်းစီးတစ်ခုမှတစ်ဆင့် ပေးပို့ရသည်-

```http
Authorization: Bearer secret123
```

ဤသည်မှာ နမူနာအသေးစားတွင် bearer အထောက်အထားကို ပြထားခြင်းဖြစ်ပြီး HTTP Basic authentication မဟုတ်ပါ။ Basic တွင် မတူညီသော ခေါင်းစီးပုံစံကို သုံးသည်၊ `Authorization: Basic <base64(username:password)>`။ အမှန်တကယ် အက်ပ်တစ်ခုတွင် မည်သည့်လျှို့ဝှက်အချက်အလက်အမျိုးအစားကိုမျှ ကုဒ်ထဲတွင် တိုက်ရိုက်မထည့်ပါနှင့်။ ထို့နောက် အလုံးစုံလုပ်ဆောင်ပုံမှာ အောက်ပါအတိုင်းဖြစ်သည်-

အသုံးပြုသူက ကလိုင်းယင့်ထံမှ ဒေတာတောင်းသည်။ ကလိုင်းယင့်က တောင်းဆိုချက်နှင့် ၎င်း၏
အထောက်အထားကို ဆာဗာထံ ပေးပို့သည်။ အထောက်အထား မှန်ကန်ပါက ဆာဗာသည် ဒေတာကို ပြန်ပေးသည်၊ မမှန်ကန်ပါက
401 ဖြင့် တုံ့ပြန်သည်။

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

MCP handler မလုပ်ဆောင်မီ authentication အလွှာက အထောက်အထားများကို စစ်ဆေးသည်။
အဆိုပါ [Python လေ့ကျင့်ခန်း](#-2--implement-a-middleware-for-the-server) တွင်
SDK ကို ထုတ်ပေးသူထံမှရရှိသော တိုကင်များကို စစ်ဆေးအတည်ပြုရန်နှင့် `Admin.Write` scope
လိုအပ်ကြောင်း သတ်မှတ်ရန် ပြင်ဆင်ထားသည်။
ထို့အပြင် အထောက်အထားမပါသော တောင်းဆိုချက်တစ်ခုသည် 401 challenge ရရှိကြောင်းလည်း စစ်ဆေးသည်။ [TypeScript ကလိုင်းယင့်လေ့ကျင့်ခန်း](#-3--send-web-request-with-credential-via-header)
သည် ဒေသတွင်းသင်ကြားရေးဆာဗာထံ bearer တိုကင်တစ်ခု ပေးပို့သည်။

Python အခြေခံနမူနာတွင် ၎င်းအစား `mcp:read` လိုအပ်သည်။ သင်အသုံးပြုနေသော ဆာဗာက တောင်းဆိုသည့်
scope ဖြင့် တိုကင်တစ်ခုကို တောင်းခံပါ။

အထောက်အထားမရှိခြင်း သို့မဟုတ် မမှန်ကန်ခြင်းရှိပါက ဆာဗာက 401 ဖြင့် ပယ်ချသည်။ မှန်ကန်သော အထောက်အထားတစ်ခုတွင်
ခွင့်ပြုချက်မရှိပါက 403 ရရှိနိုင်သည်။

## လေ့ကျင့်ခန်း- Authentication ကို အကောင်အထည်ဖော်ခြင်း

ကျွန်ုပ်တို့ သိထားသည့်အရာများကို လက်တွေ့အသုံးချကြည့်ကြစို့။ အစီအစဉ်မှာ-

ဆာဗာ

- ဝဘ်ဆာဗာနှင့် MCP instance တစ်ခု ဖန်တီးပါ။
- ဆာဗာအတွက် middleware တစ်ခု အကောင်အထည်ဖော်ပါ။

ကလိုင်းယင့် 

- အထောက်အထားပါသော ဝဘ်တောင်းဆိုချက်ကို ခေါင်းစီးမှတစ်ဆင့် ပေးပို့ပါ။

### -၁- ဝဘ်ဆာဗာနှင့် MCP instance တစ်ခု ဖန်တီးခြင်း

> [!NOTE]
> TypeScript ဥပမာများတွင် modular SDK 2.4.0 ကို အသုံးပြုပြီး authentication ပါဝင်သော၊
> သီးသန့်ရပ်တည်နိုင်သည့် `2026-07-28` တောင်းဆိုချက်များကို အသုံးပြုသည်။ initialization handshake
> သို့မဟုတ် protocol session ID မရှိပါ။ ကြည့်ရန်
> [MCP တွင် ပြောင်းလဲသွားသည့်အရာများ- 2026-07-28 Specification](../../01-CoreConcepts/mcp-2026-07-28.md).

ပထမအဆင့်တွင် ဝဘ်ဆာဗာ instance နှင့် MCP Server ကို ဖန်တီးရမည်။

**Python**

Python SDK 2.3.0 authentication interface များဖြင့် MCP ဆာဗာတစ်ခု ဖန်တီးပါ
ပြီးနောက် ၎င်း၏ stateless HTTP app ကို လုပ်ဆောင်ပါ။ သီးခြားပတ်ဝန်းကျင်တစ်ခုတွင်
[အခြေခံနမူနာ ပြင်ဆင်သတ်မှတ်မှု](./code/basic/python/README.md) သို့မဟုတ်
[ဖြေရှင်းချက် ပြင်ဆင်သတ်မှတ်မှု](./solution/python/README.md) ကို လိုက်နာပါ။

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

ဤကုဒ်တွင် ကျွန်ုပ်တို့သည်-

- verifier၊ လိုအပ်သော scope နှင့် protected resource metadata တို့ကို ပြင်ဆင်သတ်မှတ်သည်။
- clock tool တစ်ခုကို မှတ်ပုံတင်ပြီး Host နှင့် Origin စစ်ဆေးမှုများပါဝင်သည့် loopback ပေါ်တွင် ဆာဗာကို လုပ်ဆောင်သည်။

**TypeScript**

ဤနေရာတွင် MCP Server instance တစ်ခု ဖန်တီးသည်။

```typescript
import { createMcpHandler, McpServer } from "@modelcontextprotocol/server";
import { toNodeHandler } from "@modelcontextprotocol/node";
```

အသုံးပြု၍ `createMcpHandler` တောင်းဆိုချက်တစ်ခုစီအတွက် server အသစ်တစ်ခု တည်ဆောက်ပါ။ အထောက်အထားစစ်ဆေးပြီးမှ `toNodeHandler`ထံသို့ ဆက်လက်ပို့ပါ။ session transport များကို မသိမ်းဆည်းပါနှင့်-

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

handler သည် ခေတ်မီသော request တစ်ခုစီအတွက် HTTP ကို ဆောင်ရွက်ပေးသည်။ ၎င်းသည် session များကို စတင်မလုပ်ဆောင်သလို သီးခြား GET stream များကိုလည်း ဖွင့်မပေးပါ။

ထို့နောက် MCP တောင်းဆိုချက်များကို ကိုင်တွယ်မီ ဝင်လာသော အထောက်အထားကို စစ်ဆေးအတည်ပြုပါ။

### -၂- ဆာဗာအတွက် middleware တစ်ခု အကောင်အထည်ဖော်ခြင်း

authentication အလွှာသည် `Authorization` ခေါင်းစီးကို စစ်ဆေးပြီးမှ တောင်းဆိုချက်တစ်ခု
သည် tools များကို စာရင်းပြုစုခြင်း၊ resource တစ်ခုကို ဖတ်ခြင်း သို့မဟုတ် အခြား MCP လုပ်ဆောင်ချက်တစ်ခုကို ခေါ်ခြင်းတို့ ပြုလုပ်နိုင်သည်။ Python SDK
တွင် ဤအလွှာပါဝင်ပြီး TypeScript ဥပမာက ၎င်း၏ ဒေသတွင်းတိုကင်စစ်ဆေးမှုကို ကိုယ်တိုင်လုပ်ဆောင်သည်။

**Python**

SDK တွင် authentication အလွှာပါဝင်သည်။ ဆာဗာကို လုပ်ဆောင်ထားပြီးနောက်
မပါဝင်သော `Authorization` ခေါင်းစီးပါ တောင်းဆိုချက်ကို စစ်ဆေးပါ-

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

ကလိုင်းယင့်သည် authentication မအောင်မြင်သဖြင့် 401 unauthorized မက်ဆေ့ချ်ကို ပြန်ပေးသည်။

မမှန်ကန်သော အထောက်အထားတစ်ခုသည်လည်း 401 Unauthorized ပြန်ပေးသင့်သည်။ ခွင့်ပြုချက်မရှိသော မှန်ကန်သည့် အထောက်အထားတစ်ခုသည်
403 Forbidden ရရှိနိုင်သည်။ SDK verifier ကို ပြင်ဆင်သတ်မှတ်ပါ-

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

ဖြေရှင်းချက်ရှိ `JWTVerifier` အကောင်အထည်ဖော်မှုသည် ထုတ်ပေးသူ၏ JWKS ကို အသုံးပြု၍ ထုတ်ပေးသူ၊
audience၊ လက်မှတ်၊ သက်တမ်းကုန်ဆုံးချိန်နှင့် လိုအပ်သော claims များကို စစ်ဆေးအတည်ပြုသည်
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

အထောက်အထားများကို source code ထဲတွင် မထားပါနှင့်။ ယုံကြည်စိတ်ချရသော ထုတ်ပေးသူနှင့်
၎င်း၏ သော့များကို ယုံကြည်စိတ်ချရသည့် deployment configuration မှတစ်ဆင့် ပြင်ဆင်သတ်မှတ်ပါ။

**TypeScript**

အထက်ပါ Node HTTP ဆာဗာသည် တောင်းဆိုချက်များကို ဆက်လက်မပို့မီ အထောက်အထားများကို စစ်ဆေးသည်။

လုပ်ဆောင်ရန် လိုအပ်သည်များ-

- ပေးပို့ထားသော အထောက်အထားကို စစ်ဆေးရန် request variable ကို အသုံးပြုပြီး `Authorization` property ထဲတွင် စစ်ဆေးပါ။
- အထောက်အထားကို စစ်ဆေးအတည်ပြုပါ။ မှန်ကန်ပါက တောင်းဆိုချက်ကို ဆက်လက်လုပ်ဆောင်ခွင့်ပေးပြီး ကလိုင်းယင့်၏ MCP တောင်းဆိုချက်ကို သင့်လျော်သည့်အတိုင်း လုပ်ဆောင်စေပါ။ (ဥပမာ tools များစာရင်းပြုစုခြင်း၊ resource ဖတ်ခြင်း သို့မဟုတ် အခြား MCP ဆိုင်ရာ လုပ်ဆောင်ချက်များ).

ပထမဦးစွာ စတင်ချိန်တွင် ဆာဗာဘက်သုံး သင်ကြားရေးတိုကင်တစ်ခု လိုအပ်ကြောင်း သတ်မှတ်ပါ-

```typescript
const token = process.env.MCP_TOKEN;
if (!token) throw new Error("Set MCP_TOKEN before starting the server");
```

ထို့နောက် တောင်းဆိုချက်၏ အထောက်အထားကို နှိုင်းယှဉ်စစ်ဆေးပြီး မရှိပါက သို့မဟုတ် မမှန်ကန်ပါက ပယ်ချပါ-

```typescript
const supplied = Buffer.from(req.headers.authorization ?? "");
if (supplied.length !== expected.length || !timingSafeEqual(supplied, expected)) {
  res.writeHead(401, { "WWW-Authenticate": 'Bearer realm="local-mcp-lesson"' }).end("Unauthorized");
  return;
}
```

မမှန်ကန်သော အထောက်အထားသည် 401 ပြန်ပေးသည်။ လုပ်ဆောင်ချက်တစ်ခုအတွက် ခွင့်ပြုချက်မလုံလောက်သော မှန်ကန်သည့် အထောက်အထားသည် 403 ပြန်ပေးသည်။

လက်ခံထားသော တောင်းဆိုချက်ကို MCP handler ထံ ဆက်လက်ပို့သည်-

```typescript
// Only authenticated requests reach this adapter.
await handler(req, res);
```

ကလိုင်းယင့်က ပေးပို့လာမည်ဟု မျှော်လင့်ထားသော အထောက်အထားကို စစ်ဆေးရန် middleware ပါဝင်သည့် ဝဘ်ဆာဗာကို ပြင်ဆင်ပြီးဖြစ်သည်။ ကလိုင်းယင့်ကိုယ်တိုင်ကရော ဘယ်လိုလုပ်ဆောင်မလဲ။

### -၃- ခေါင်းစီးမှတစ်ဆင့် အထောက်အထားပါဝင်သော ဝဘ်တောင်းဆိုချက် ပေးပို့ခြင်း

ကလိုင်းယင့်က ခေါင်းစီးမှတစ်ဆင့် အထောက်အထားကို ပေးပို့ကြောင်း သေချာစေရမည်။ ထိုသို့လုပ်ဆောင်ရန် MCP client ကို အသုံးပြုမည်ဖြစ်သောကြောင့် မည်သို့လုပ်ရမည်ကို ရှာဖွေရမည်။

**Python**

ကလိုင်းယင့်အနေဖြင့် အောက်ပါအတိုင်း အထောက်အထားပါဝင်သော ခေါင်းစီးတစ်ခု ပေးပို့ရမည်-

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

HTTP client ၏ `headers` property ကို အောက်ပါအတိုင်း ဖြည့်သွင်းထားသည်ကို သတိပြုပါ `headers={"Authorization": f"Bearer {token}"}`။ Python SDK 2.x တွင် headers၊ timeouts နှင့် auth တို့ကို `httpx2.AsyncClient` ထံသို့ ပေးပို့သည့်အရာပေါ်တွင် ပြင်ဆင်သတ်မှတ်သည် `streamable_http_client`.

**TypeScript**

ဤပြဿနာကို အဆင့်နှစ်ဆင့်ဖြင့် ဖြေရှင်းနိုင်သည်-

1. အထောက်အထားပါဝင်သော configuration object တစ်ခု ဖြည့်သွင်းပါ။
2. configuration object ကို transport ထံ ပေးပို့ပါ။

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

အထက်တွင် `options` object တစ်ခု ဖန်တီးပြီး ၎င်း၏ headers များကို `requestInit` property အောက်တွင် ထည့်ရပုံကို တွေ့ရသည်။

အရေးကြီးသည်- ဤနေရာမှ မည်သို့ ပိုမိုကောင်းမွန်အောင် လုပ်နိုင်သနည်း။ လက်ရှိအကောင်အထည်ဖော်မှုတွင် ပြဿနာအချို့ရှိသည်။ အနည်းဆုံး HTTPS မရှိလျှင် ဤကဲ့သို့ အထောက်အထားပေးပို့ခြင်းသည် အန္တရာယ်များသည်။ HTTPS ရှိသော်လည်း အထောက်အထား ခိုးယူခံရနိုင်သဖြင့် တိုကင်ကို အလွယ်တကူ ရုပ်သိမ်းနိုင်သည့်စနစ် လိုအပ်သည်။ ထို့အပြင် တောင်းဆိုချက်သည် ကမ္ဘာ့ဘယ်နေရာမှ လာသနည်း၊ မကြာခဏလွန်းစွာ ဖြစ်ပွားနေသလားကဲ့သို့ အပိုစစ်ဆေးမှုများလည်း လိုအပ်သည် (ဘော့တ်ကဲ့သို့ အပြုအမူ)စသည်တို့ အပါအဝင် စိုးရိမ်စရာများစွာ ရှိသည်။ 

ဤဒေသတွင်းဥပမာသည် သင်ယူရန် အစပြုရာသာဖြစ်ပြီး ထုတ်လုပ်ရေးသုံး
authentication ဒီဇိုင်း မဟုတ်ပါ။ နောက်တစ်ဆင့်တွင် JSON Web Token (JWT) ဖော်မတ်နှင့် တိုကင်အခြေပြု ဒီဇိုင်းတစ်ခုတွင် လိုအပ်သော
အပိုစစ်ဆေးမှုများကို လေ့လာပါ။

## JSON Web Tokens၊ JWT

JWT တွင် claims များပါဝင်ပြီး လက်ခံသူက ၎င်း၏
မပြောင်းလဲမှုကို စစ်ဆေးနိုင်ရန် မကြာခဏ လက်မှတ်ထိုးထားသည်။ JWT တစ်ခုတည်းဖြင့် ခေါ်ဆိုသူကို authentication လုပ်ပေးနိုင်ခြင်း သို့မဟုတ် လုံခြုံသော
authorization ကို အာမခံနိုင်ခြင်း မရှိပါ-

- **အသုံးမပြုမီ စစ်ဆေးအတည်ပြုပါ.** လက်မှတ်၊ ခွင့်ပြုထားသော algorithm၊ ထုတ်ပေးသူ၊
  audience၊ သက်တမ်းကုန်ဆုံးချိန်နှင့် မူဝါဒက လိုအပ်သော အခြား claims များကို စစ်ဆေးပါ။ တိုကင်ကို decode လုပ်ရုံဖြင့်
  စစ်ဆေးအတည်ပြုပြီးသည် မဟုတ်ပါ။
- **ဝင်ရောက်ခွင့်ကို ကန့်သတ်ပါ.** လုပ်ဆောင်ချက်တစ်ခုစီအတွက် scopes သို့မဟုတ် roles များကို စစ်ဆေးပါ။ Claims များက
  ခွင့်ပြုချက်များကို အလိုအလျောက် အသက်ဝင်စေခြင်း မရှိသလို လက်မှတ်ထိုးထားသော payload သည်လည်း
  အမြဲတမ်း စာဝှက်ထားခြင်း မဟုတ်ပါ။
- **အထောက်အထားများကို ကာကွယ်ပါ.** ဒေသတွင်း loopback ပြင်ပတွင် HTTPS ကို အသုံးပြုပါ၊
  တိုကင်များကို မမျှဝေပါနှင့်၊ အက်ပ်နှင့် သင့်လျော်သော သက်တမ်းတိုများကို အသုံးပြုပါ။
- **ပြန်လည်ရုပ်သိမ်းမှုကို ကြိုတင်စီစဉ်ပါ.** ကိုယ်တိုင်ပါဝင်သော တိုကင်တစ်ခုသည်
  ပြန်လည်ရုပ်သိမ်းခြင်း သို့မဟုတ် introspection ကို အလိုအလျောက် မပံ့ပိုးပါ။ ၎င်းတို့အတွက် identity system
  နှင့် resource server တို့၏ ပံ့ပိုးမှု လိုအပ်သည်။

Identity provider များသည် OAuth နှင့် OpenID Connect
လုပ်ဆောင်စီးဆင်းမှုများ၏ အစိတ်အပိုင်းအဖြစ် တိုကင်များ ထုတ်ပေးနိုင်သည်။ ဤဒေသတွင်းလေ့ကျင့်ခန်းတွင် တိုကင်၏ လုပ်ဆောင်ပုံကို ပြသထားပြီး OAuth လုပ်ဆောင်စီးဆင်းမှု အပြည့်အစုံ မဟုတ်ပါ။

## JWT စစ်ဆေးအတည်ပြုမှုကို လေ့လာခြင်း

အဆင့်မြင့်အမြင်ဖြင့် ပြုလုပ်ရန်လိုအပ်သော ပြောင်းလဲမှုများမှာ-

- **JWT တိုကင်တစ်ခု တည်ဆောက်နည်းကို လေ့လာပါ** ကလိုင်းယင့်မှ ဆာဗာသို့ ပေးပို့ရန် အသင့်ဖြစ်အောင် ပြုလုပ်ပါ။
- **JWT တိုကင်တစ်ခုကို စစ်ဆေးအတည်ပြုပါ**, ပြီးလျှင် ကလိုင်းယင့်အား ကျွန်ုပ်တို့၏ ရင်းမြစ်များကို အသုံးပြုခွင့်ပေးပါ။
- **တိုကင်သိုလှောင်မှုကို လုံခြုံအောင်ပြုလုပ်ပါ**. ဤတိုကင်ကို မည်သို့သိမ်းဆည်းမည်နည်း။
- **လမ်းကြောင်းများကို ကာကွယ်ပါ**. လမ်းကြောင်းများကို ကာကွယ်ရန် လိုအပ်သည်။ ဤကိစ္စတွင် လမ်းကြောင်းများနှင့် သီးခြား MCP လုပ်ဆောင်ချက်များကို ကာကွယ်ရန် လိုအပ်သည်။
- **တိုကင်သက်တမ်းတိုးခြင်းကို ထည့်သွင်းစဉ်းစားပါ**. ထုတ်လုပ်ရေးသုံး identity system တစ်ခုသည်
  refresh token များကို ထုတ်ပေးပြီး အလှည့်ကျပြောင်းလဲနိုင်သည်။ ဤဒေသတွင်းလေ့ကျင့်ခန်းတွင် ထိုလုပ်ဆောင်စီးဆင်းမှုကို အကောင်အထည်မဖော်ထားပါ။

### -၁- JWT တိုကင်တစ်ခု တည်ဆောက်ခြင်း

ပထမဦးစွာ JWT တိုကင်တစ်ခုတွင် အောက်ပါအပိုင်းများ ပါဝင်သည်-

- **header**, အသုံးပြုသော algorithm နှင့် တိုကင်အမျိုးအစား။
- **payload**, sub ကဲ့သို့သော claims များ (တိုကင်က ကိုယ်စားပြုသော အသုံးပြုသူ သို့မဟုတ် entity ဖြစ်သည်။ auth အခြေအနေတွင် ပုံမှန်အားဖြင့် userid ဖြစ်သည်), exp (သက်တမ်းကုန်ဆုံးမည့်အချိန်) role (အခန်းကဏ္ဍ)
- **signature**, လျှို့ဝှက်သော့ သို့မဟုတ် private key ဖြင့် လက်မှတ်ထိုးထားသည်။

ဤအတွက် header၊ payload နှင့် encoded token ကို တည်ဆောက်ရန် လိုအပ်သည်။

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

အထက်ပါကုဒ်တွင် ကျွန်ုပ်တို့သည်-

- ထုတ်လုပ်ထားသော RSA private key ကို အသုံးပြု၍ RS256 ဖြင့် တိုကင်တစ်ခုကို လက်မှတ်ထိုးခဲ့သည်။
- issuer၊ audience၊ subject၊ client ID၊ scope၊ ထုတ်ပေးချိန်နှင့် သက်တမ်းကုန်ဆုံးချိန်
  claims များကို ထည့်သွင်းပြီး သက်ဆိုင်ရာ public key ဖြင့် တိုကင်ကို စစ်ဆေးအတည်ပြုခဲ့သည်။

**TypeScript**

ဤနေရာတွင် JWT တိုကင်တစ်ခု တည်ဆောက်ရာ၌ အထောက်အကူပြုမည့် dependency အချို့ လိုအပ်မည်။
လိုက်နာရန် [TypeScript ဖြေရှင်းချက်လမ်းညွှန်](./solution/typescript/README.md) ကို ကြည့်၍
ပြင်ဆင်ပါ။ ၎င်း၏ generator သည် တိုကင်ကို ပုံနှိပ်မထုတ်ဘဲ `.env.token` ကို အစားထိုးပေးသည်၊ သို့မဟုတ်
ကို ပြင်ဆင်ခြင်းမပြုဘဲ `.env`။ တိုကင်ကို မမျှဝေပါနှင့်၊ ဖိုင်ကို commit မလုပ်ပါနှင့်။
POSIX စနစ်များတွင် generator သည် မရေးသားမီ တိုကင်ဖိုင်အသစ်နှင့် ရှိပြီးသားဖိုင်များကို
ပိုင်ရှင်တစ်ဦးတည်းသာ ဝင်ရောက်နိုင်အောင် ကန့်သတ်သည်။ Windows တွင် ဖိုင်၏ ACL ကို ကိုယ်တိုင်ကန့်သတ်ပါ။
POSIX mode bits များသည် Windows ACL ကာကွယ်မှုကို မပေးနိုင်ပါ။

Dependencies

```sh

npm install jsonwebtoken
npm install --save-dev @types/jsonwebtoken
```

ယခု ပြင်ဆင်ထားပြီးဖြစ်သောကြောင့် header နှင့် payload ကို ဖန်တီးကာ ၎င်းတို့မှတစ်ဆင့် encoded token ကို တည်ဆောက်ကြပါစို့။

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

ဤတိုကင်သည်-

HS256 ဖြင့် လက်မှတ်ထိုးထားသည်
၁ နာရီ သက်တမ်းရှိသည်
sub၊ name၊ admin၊ iat နှင့် exp ကဲ့သို့သော claims များ ပါဝင်သည်။

### -၂- တိုကင်တစ်ခုကို စစ်ဆေးအတည်ပြုခြင်း

တိုကင်တစ်ခုကိုလည်း စစ်ဆေးအတည်ပြုရန် လိုအပ်သည်။ ကလိုင်းယင့်ပေးပို့လာသည့်အရာသည် တကယ်မှန်ကန်ကြောင်း သေချာစေရန် ဆာဗာပေါ်တွင် လုပ်ဆောင်သင့်သည်။ ဤနေရာတွင် တိုကင်၏ ဖွဲ့စည်းပုံမှန်ကန်မှုမှ စ၍ ၎င်း၏ သက်တမ်းမှန်ကန်မှုအထိ စစ်ဆေးမှုများစွာ လုပ်ဆောင်ရန် လိုအပ်သည်။ အသုံးပြုသူသည် သင့်စနစ်တွင် ရှိမရှိနှင့် အခြားအရာများကို စစ်ဆေးရန်လည်း ထပ်မံစစ်ဆေးမှုများ ထည့်သွင်းရန် တိုက်တွန်းပါသည်။

တိုကင်တစ်ခုကို စစ်ဆေးအတည်ပြုရန် ၎င်းကို ဖတ်နိုင်ရန် decode လုပ်ပြီးနောက် မှန်ကန်မှုကို စတင်စစ်ဆေးရမည်-

**Python**

```python
# After defining demonstrate() from the JWT lab:
claims = demonstrate()
print(claims)
```

အဆိုပါ `demonstrate` function သည် public key ဖြင့် လက်မှတ်ကို စစ်ဆေးအတည်ပြုပြီး
ပြင်ဆင်သတ်မှတ်ထားသော claims များကို စစ်ဆေးသည်။ စစ်ဆေးအတည်ပြုမှု မအောင်မြင်ပါက exception တစ်ခု ပေါ်ပေါက်သည်။

**TypeScript**

ဤနေရာတွင် ခေါ်ဆိုရန် လိုအပ်သည် `jwt.verify` တိုကင်၏ decode လုပ်ထားသော ဗားရှင်းကို ရယူပြီး ဆက်လက်ဆန်းစစ်နိုင်ရန် ဖြစ်သည်။ ဤခေါ်ဆိုမှု မအောင်မြင်ပါက တိုကင်၏ ဖွဲ့စည်းပုံ မမှန်ကန်ခြင်း သို့မဟုတ် သက်တမ်းကုန်ဆုံးနေခြင်းကို ဆိုလိုသည်။ 

```typescript
const claims = verifyToken(token);
if (!claims) throw new Error("Invalid or expired token");
```

မှတ်ချက်- ယခင်က ဖော်ပြခဲ့သည့်အတိုင်း ဤတိုကင်က ကျွန်ုပ်တို့၏စနစ်ရှိ အသုံးပြုသူတစ်ဦးကို ညွှန်းဆိုကြောင်းနှင့် အသုံးပြုသူတွင် တောင်းဆိုထားသည့် အခွင့်အရေးများ ရှိကြောင်း သေချာစေရန် အပိုစစ်ဆေးမှုများ ပြုလုပ်သင့်သည်။

ထို့နောက် RBAC ဟုလည်းခေါ်သော role-based access control ကို လေ့လာကြပါစို့။

## Role-based access control ထည့်သွင်းခြင်း

အခန်းကဏ္ဍ မတူညီပါက ခွင့်ပြုချက်များလည်း မတူညီကြောင်း ဖော်ပြရန် ရည်ရွယ်သည်။ ဥပမာ admin တစ်ဦးသည် အရာအားလုံး လုပ်ဆောင်နိုင်ပြီး ပုံမှန်အသုံးပြုသူတစ်ဦးသည် ဖတ်ရှု/ရေးသားနိုင်ကာ guest တစ်ဦးသည် ဖတ်ရှုခြင်းသာ လုပ်နိုင်သည်ဟု ယူဆကြစို့။ ထို့ကြောင့် ဖြစ်နိုင်သော ခွင့်ပြုချက်အဆင့်အချို့မှာ-

- Admin.Write 
- User.Read
- Guest.Read

Roles နှင့် OAuth scopes များသည် အတူတူမဟုတ်ပါ။ identity system တစ်ခုသည် roles များကို
scopes များနှင့် ချိတ်ဆက်ပေးနိုင်သော်လည်း အောက်ပါဥပမာများတွင် ထိုချိတ်ဆက်မှုကို အကောင်အထည်မဖော်ဘဲ scopes များကိုသာ စစ်ဆေးထားသည်။ endpoint တစ်ခုလုံးအတွက် စစ်ဆေးမှုသည်
တောင်းဆိုချက်တိုင်းနှင့် သက်ဆိုင်သည်။ ပိုမိုအသေးစိတ်ကျသော
authorization ကို လုပ်ဆောင်ချက်တစ်ခုစီအတွက်လည်း ပြဋ္ဌာန်းရမည်။

**Python**

အဆိုပါ [ယခင် verifier ပြင်ဆင်သတ်မှတ်မှု](#-2--implement-a-middleware-for-the-server)
သည် `required_scopes=["Admin.Write"]` endpoint တစ်ခုလုံးအတွက် အသုံးပြုသည်။ ဤ
setting ကို အခြား scope တစ်ခု လိုအပ်စေရန် ပြောင်းလဲပါ။ ဤသည်မှာ tool တစ်ခုချင်းစီအတွက် ခွင့်ပြုချက်စစ်ဆေးခြင်း မဟုတ်ပါ။

Host နှင့် Origin စစ်ဆေးမှုများဖြင့် ဆာဗာကို ဒေသတွင်းတွင် လုပ်ဆောင်ပါ-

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

ဤ Node HTTP handler သည် တောင်းဆိုချက်တစ်ခုစီကို ဆက်လက်မပို့မီ တိုကင်ကို စစ်ဆေးသည်။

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

Handler သည် `verifyToken`ကို အသုံးပြုပြီး၊ ထို့နောက် သင်ကြားရေးအတွက် hardcode လုပ်ထားသော အသုံးပြုသူ
စာရင်းနှင့် `User.Read` scope ကို စစ်ဆေးသည်။ တကယ့် application တစ်ခုတွင် ယုံကြည်စိတ်ချရသော identity
ဒေတာနှင့် လုပ်ဆောင်ချက်တစ်ခုချင်းစီအတွက် သင့်လျော်သော ခွင့်ပြုချက်စည်းမျဉ်းများ လိုအပ်သည်။

Client သည် ၎င်းဖန်တီးထားသော JWT ကို local handler ထံ ပေးပို့သည်။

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

ထို့နောက် သတ်မှတ်ထားသော MCP tool တစ်ခုအတွက် ခွင့်ပြုချက်ကို စစ်ဆေးပါ။

### -၃- MCP တွင် RBAC ထည့်သွင်းခြင်း

ခွင့်ပြုချက်သည် tool၊ resource သို့မဟုတ် prompt အလိုက်လည်း ကွဲပြားရန် လိုအပ်နိုင်သည်။ ဤ
ဥပမာသည် role ကို တိုက်ရိုက်စစ်ဆေးခြင်းမဟုတ်ဘဲ token scope ကို စစ်ဆေးသည်။ role-based စနစ်တစ်ခုတွင်
role များမှ permission များသို့ ယုံကြည်စိတ်ချရသော ချိတ်ဆက်သတ်မှတ်ချက်တစ်ခုလည်း လိုအပ်မည်။ Python SDK သည်
အတည်ပြုပြီးသော access token ကို tool handler တွင် အသုံးပြုနိုင်စေသည်။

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

အထက်ပါ TypeScript handler သည် `User.Read` endpoint တစ်ခုလုံးအတွက် ကို စစ်ဆေးသည်။ ၎င်း
သည် tool တစ်ခုချင်းစီအလိုက် ခွင့်ပြုချက်စစ်ဆေးခြင်းကို မလုပ်ဆောင်ပါ။ အထူးအခွင့်အရေးလိုအပ်သော လုပ်ဆောင်ချက်တစ်ခုခုကို မလုပ်ဆောင်မီ
request အလိုက် သီးခြားစစ်ဆေးချက်ကို ထည့်သွင်းပါ။ ထို endpoint
စစ်ဆေးချက်တစ်ခုတည်းကိုသာ အားမကိုးပါနှင့်။

### အနှစ်ချုပ်

အောက်ပါလေ့ကျင့်ခန်းများတွင် authentication နှင့် scope စစ်ဆေးချက်များကို လက်တွေ့အသုံးချကြည့်ပါ။

## လေ့ကျင့်ခန်း ၁- bearer credential ကို အသုံးပြု၍ MCP server နှင့် client တည်ဆောက်ခြင်း

ဤနေရာတွင် header များမှတစ်ဆင့် credential များပေးပို့ခြင်းနှင့် ပတ်သက်၍ သင်လေ့လာခဲ့သည်များကို လက်တွေ့အသုံးချရမည်။

## ဖြေရှင်းချက် ၁

[ဖြေရှင်းချက် ၁](./code/README.md)

## လေ့ကျင့်ခန်း ၂- လေ့ကျင့်ခန်း ၁ မှ ဖြေရှင်းချက်ကို JWT အသုံးပြုရန် အဆင့်မြှင့်တင်ခြင်း

ပထမဖြေရှင်းချက်ကို ယူပြီး ယခုတစ်ကြိမ်တွင် ပိုမိုကောင်းမွန်အောင် လုပ်ကြည့်ကြစို့။ 

local တွင် သတ်မှတ်ထားသော bearer credential ကို JWT လေ့ကျင့်ခန်းမှ credential ဖြင့် အစားထိုးပါ။

## ဖြေရှင်းချက် ၂

[ဖြေရှင်းချက် ၂](./solution/README.md)

## စိန်ခေါ်မှု

“MCP တွင် RBAC ထည့်သွင်းခြင်း” တွင် ဖော်ပြထားသည့်အတိုင်း tool တစ်ခုချင်းစီအလိုက် scope စစ်ဆေးချက်များ ထည့်ပါ။ role-based
access control အတွက် ယုံကြည်စိတ်ချရသော role မှ permission သို့ ချိတ်ဆက်သတ်မှတ်ချက်ကိုလည်း သတ်မှတ်ပြီး အကျုံးဝင်အောင် ဆောင်ရွက်ပါ။

## အနှစ်ချုပ်

ဤသင်ခန်းစာတွင် authentication၊ authorization၊ JSON Web Tokens (JWTs),
နှင့် role-based access control (RBAC)တို့ကို မိတ်ဆက်ပေးထားသည်။ local ဥပမာများသည် သင်ကြားရေးအတွက်သာဖြစ်ပြီး၊
ထုတ်လုပ်မှုပတ်ဝန်းကျင်တွင် လိုအပ်သော identity နှင့် authorization ထိန်းချုပ်မှုများကို အစားမထိုးနိုင်ပါ။

ကျွန်ုပ်တို့သည် စိတ်ကြိုက် JWT များဖြင့် ခိုင်မာသော အခြေခံအုတ်မြစ်တစ်ခု တည်ဆောက်ခဲ့သော်လည်း၊ အရွယ်အစားကြီးထွားလာသည်နှင့်အမျှ စံနှုန်းအခြေပြု identity မော်ဒယ်တစ်ခုဆီသို့ ပြောင်းလဲနေပါသည်။ Entra သို့မဟုတ် Keycloak ကဲ့သို့ IdP တစ်ခုကို အသုံးပြုခြင်းဖြင့် token ထုတ်ပေးခြင်း၊ အတည်ပြုခြင်းနှင့် သက်တမ်းစီမံခန့်ခွဲခြင်းတို့ကို ယုံကြည်စိတ်ချရသော platform ထံ လွှဲအပ်နိုင်ပြီး၊ app logic နှင့် အသုံးပြုသူအတွေ့အကြုံကို အာရုံစိုက်နိုင်စေပါသည်။

ထိုအတွက်၊ ကျွန်ုပ်တို့တွင် ပိုမို [အဆင့်မြင့် Entra အခန်းတစ်ခန်း ရှိသည်](../../05-AdvancedTopics/mcp-security-entra/README.md)

## သင်နားလည်မှုကို စစ်ဆေးပါ

1. authentication နှင့် authorization တို့၏ ကွာခြားချက်မှာ အဘယ်နည်း။
2. token တစ်ခု ပိုင်ဆိုင်ထားခြင်းဖြင့် ခေါ်ဆိုသူသည် tool အားလုံးကို အသုံးပြုနိုင်သည်ဟု ဆိုလိုပါသလား။

Authentication သည် ခေါ်ဆိုသူ မည်သူဖြစ်သည်ကို သတ်မှတ်ပေးသည်။ Authorization သည်
ထိုခေါ်ဆိုသူက မည်သည့်အရာများကို လုပ်ဆောင်ခွင့်ရှိသည်ကို ဆုံးဖြတ်သည်။ tool တစ်ခုချင်းစီအတွက် ခွင့်ပြုချက်ကို စစ်ဆေးပါ။ token တစ်ခုတည်းရှိခြင်းသည်
လုပ်ဆောင်ချက်အားလုံးကို အသုံးပြုခွင့် မပေးပါ။

## နောက်တစ်ဆင့်

- နောက်တစ်ခု- [MCP အတွက် OAuth](../../05-AdvancedTopics/mcp-oauth2-demo/README.md),
  ထို့နောက် [Microsoft Entra လုံခြုံရေး](../../05-AdvancedTopics/mcp-security-entra/README.md).
- ရွေးချယ်နိုင်သည်- [အခြား MCP host များကို စနစ်ထည့်သွင်းပါ](../12-mcp-hosts/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ပြောကြားချက်**
ဤစာတမ်းကို AI ဘာသာပြန်ဝန်ဆောင်မှု [Co-op Translator](https://github.com/Azure/co-op-translator) အသုံးပြု၍ ဘာသာပြန်ထားပါသည်။ ကျွန်ုပ်တို့သည် တိကျမှန်ကန်မှုအတွက် ကြိုးပမ်းနေသော်လည်း၊ စက်ကိရိယာဘာသာပြန်ခြင်းများတွင် အမှားများ သို့မဟုတ် မှားယွင်းချက်များ ပါဝင်နိုင်ကြောင်း သတိပြုပါရန် လိုအပ်ပါသည်။ မူလစာတမ်းကို မူရင်းဘာသာဖြင့်သာ ယုံကြည်စိတ်ချရသော အချက်အလက်အဖြစ် သတ်မှတ်သင့်သည်။ အရေးကြီးသည့် သတင်းအချက်အလက်များအတွက် ပရော်ဖက်ရှင်နယ် လူသားဘာသာပြန်သူဝန်ဆောင်မှုကို အကြံပြုပါသည်။ ဤဘာသာပြန်ချက်ကို အသုံးပြုခြင်းမှ ဖြစ်ပေါ်လာသော နားလည်မှုကွာခြားမှုများ သို့မဟုတ် မမှန်ကန်သော အသုံးပြုမှုများအတွက် ကျွန်ုပ်တို့ တာဝန်မခံပါ။
<!-- CO-OP TRANSLATOR DISCLAIMER END -->