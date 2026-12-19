# Uthibitishaji rahisi

Somo hili linalenga [Uainishaji wa MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Kiwango:** Cha kati. **Makadirio ya muda:** Dakika 60–120, bila kujumuisha usanidi.
**Sharti la awali:** [Usalama wa MCP](../../02-Security/README.md) na seva ya MCP ya ndani inayofanya kazi.
hapa.

**Mfululizo wa masomo:** [Iliyotangulia: Usalama wa MCP](../../02-Security/README.md) |
[Linalofuata: OAuth kwa MCP](../../05-AdvancedTopics/mcp-oauth2-demo/README.md).

Somo hili linatanguliza vitambulisho na uthibitishaji wa tokeni kabla ya somo la OAuth
linalofuata. Seva ya uidhinishaji hutoa tokeni za ufikiaji; seva ya MCP ni
seva ya rasilimali inayozithibitisha kabla ya kuruhusu ufikiaji. Mfano wa Python
unahitaji mtoaji wa nje. Mifano ya TypeScript hutumia vitambulisho vya ndani vya kufundishia
na si utekelezaji kamili wa OAuth.

## Tunamaanisha nini tunaposema uthibitishaji na uidhinishaji?

Auth ni ufupisho wa uthibitishaji na uidhinishaji. Wazo ni kwamba tunahitaji kufanya mambo mawili:

- **Uthibitishaji** hubainisha utambulisho wa mpigaji.
- **Uidhinishaji**, ni mchakato wa kubaini kama mtumiaji anapaswa kufikia rasilimali hizi mahususi anazoomba, kwa mfano oda au bidhaa hizi, au kama anaruhusiwa kusoma maudhui lakini si kuyafuta.

## Vitambulisho: jinsi tunavyoiambia mfumo sisi ni nani

Mteja huwasilisha kitambulisho kwa seva. Mifano ni pamoja na nenosiri,
ufunguo wa API au tokeni ya ufikiaji. Ufunguo wa API au tokeni ya bearer si lazima utambulishe
mtu mahususi.

Hii inahusisha kuituma kupitia kichwa kinachoitwa "Authorization", kama ifuatavyo:

```http
Authorization: Bearer secret123
```

Hii inaonyesha kitambulisho cha bearer katika mfano wa kufikirika, si uthibitishaji wa HTTP Basic. Basic hutumia muundo tofauti wa kichwa, `Authorization: Basic <base64(username:password)>`. Usiwahi kuweka aina yoyote ya siri moja kwa moja kwenye msimbo wa programu halisi. Mtiririko mzima hufanya kazi hivi:

Mtumiaji huiomba data mteja. Mteja hutuma ombi na
kitambulisho chake kwa seva. Seva hurudisha data au hujibu kwa
401 ikiwa kitambulisho si halali.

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

Tabaka la uthibitishaji hukagua vitambulisho kabla ya kidhibiti cha MCP kuendeshwa.
Zoezi la [Python](#-2--implement-a-middleware-for-the-server) husanidi
SDK ili kuthibitisha tokeni zinazotolewa na mtoaji na kuhitaji `Admin.Write` wigo huo.
Pia hukagua kwamba ombi lisilo na vitambulisho hupokea changamoto ya 401.
Zoezi la mteja wa [TypeScript](#-3--send-web-request-with-credential-via-header)
hutuma tokeni ya bearer kwa seva ya ndani ya kufundishia.

Mfano wa msingi wa Python unahitaji `mcp:read` badala yake; omba tokeni yenye
wigo unaohitajika na seva unayoendesha.

Seva hukataa vitambulisho visivyopo au visivyo halali kwa 401. Kitambulisho halali
kisicho na ruhusa kinaweza kupokea 403.

## Zoezi: Tekeleza uthibitishaji

Tuchukue maarifa yetu na tujaribu kuyatekeleza. Mpango ni huu:

Seva

- Unda seva ya wavuti na tukio la MCP.
- Tekeleza middleware ya seva.

Mteja 

- Tuma ombi la wavuti lenye kitambulisho kupitia kichwa.

### -1- Unda seva ya wavuti na tukio la MCP

> [!NOTE]
> Mifano ya TypeScript hutumia SDK ya moduli 2.4.0 yenye
> maombi `2026-07-28` yanayojitosheleza na yaliyothibitishwa. Hakuna mabadilishano ya kuanzisha
> wala kitambulisho cha kipindi cha itifaki. Tazama
> [Mabadiliko katika MCP: Uainishaji wa 2026-07-28](../../01-CoreConcepts/mcp-2026-07-28.md).

Katika hatua yetu ya kwanza, tunahitaji kuunda tukio la seva ya wavuti na seva ya MCP.

**Python**

Unda seva ya MCP kwa kutumia violesura vya uthibitishaji vya SDK ya Python 2.3.0
na uendeshe programu yake ya HTTP isiyotumia hali. Fuata
[usanidi wa mfano wa msingi](./code/basic/python/README.md) au
[usanidi wa suluhisho](./solution/python/README.md) katika mazingira tofauti.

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

Katika msimbo huu tunafanya yafuatayo:

- Sanidi kithibitishaji, wigo unaohitajika na metadata ya rasilimali iliyolindwa.
- Sajili zana ya saa na uendeshe seva kwenye loopback huku ukikagua Host na Origin.

**TypeScript**

Hapa tunaunda tukio la seva ya MCP.

```typescript
import { createMcpHandler, McpServer } from "@modelcontextprotocol/server";
import { toNodeHandler } from "@modelcontextprotocol/node";
```

Tumia `createMcpHandler` kuunda seva mpya kwa kila ombi. Thibitisha kabla ya kupeleka ombi kwa `toNodeHandler`; usihifadhi usafirishaji wa vipindi:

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

Kidhibiti huhudumia HTTP ya kisasa ya kila ombi. Hakianzishi vipindi wala kufungua mitiririko ya GET inayojitegemea.

Kisha, thibitisha kitambulisho kinachoingia kabla ya kushughulikia maombi ya MCP.

### -2- Tekeleza middleware ya seva

Tabaka la uthibitishaji hukagua kichwa cha `Authorization` kabla ombi
halijaorodhesha zana, kusoma rasilimali au kuita kipengele kingine cha MCP. SDK ya Python
hutoa tabaka hili; mfano wa TypeScript hukagua tokeni za ndani wenyewe.

**Python**

SDK hutoa tabaka la uthibitishaji. Seva ikiwa inaendeshwa, kagua
ombi lisilo na kichwa cha `Authorization` :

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

Hapa tunatuma ujumbe wa 401 usioidhinishwa kwa sababu mteja ameshindwa kuthibitishwa.

Kitambulisho kisicho halali pia kinapaswa kurudisha 401 Unauthorized. Kitambulisho halali
kisicho na ruhusa kinaweza kupokea 403 Forbidden. Sanidi kithibitishaji cha SDK:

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

Utekelezaji wa `JWTVerifier` suluhisho huthibitisha mtoaji,
hadhira, sahihi, muda wa kuisha na madai yanayohitajika kwa kutumia JWKS ya mtoaji
(Seti ya Funguo za Wavuti za JSON):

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

Usiweke vitambulisho ndani ya msimbo wa chanzo; sanidi mtoaji anayeaminika na
funguo zake kupitia usanidi wa uwekaji unaoaminika.

**TypeScript**

Seva ya HTTP ya Node iliyo hapo juu hukagua vitambulisho kabla ya kupeleka maombi.

Tunahitaji kufanya yafuatayo:

- Kagua kigezo cha ombi ili kuthibitisha kitambulisho kilichotumwa ndani ya `Authorization` sifa hiyo.
- Thibitisha kitambulisho; kikifaulu, ruhusu ombi liendelee na ombi la MCP la mteja litekeleze kazi yake (kwa mfano, kuorodhesha zana, kusoma rasilimali au kufanya jambo lolote jingine la MCP).

Kwanza, hitaji tokeni ya kufundishia ya upande wa seva wakati wa uanzishaji:

```typescript
const token = process.env.MCP_TOKEN;
if (!token) throw new Error("Set MCP_TOKEN before starting the server");
```

Kisha, linganisha kitambulisho cha ombi na ukatae kilichokosekana au kisicho halali:

```typescript
const supplied = Buffer.from(req.headers.authorization ?? "");
if (supplied.length !== expected.length || !timingSafeEqual(supplied, expected)) {
  res.writeHead(401, { "WWW-Authenticate": 'Bearer realm="local-mcp-lesson"' }).end("Unauthorized");
  return;
}
```

Kitambulisho kisicho halali hurudisha 401. Kitambulisho halali kisicho na ruhusa za kutosha kwa operesheni hurudisha 403.

Ombi linalokubaliwa huendelea hadi kwa kidhibiti cha MCP:

```typescript
// Only authenticated requests reach this adapter.
await handler(req, res);
```

Tumeweka seva ya wavuti ili ikubali middleware inayokagua kitambulisho ambacho tunatumaini mteja anatumiwa. Vipi kuhusu mteja mwenyewe?

### -3- Tuma ombi la wavuti lenye kitambulisho kupitia kichwa

Tunahitaji kuhakikisha kwamba mteja anatuma kitambulisho kupitia kichwa. Kwa kuwa tutatumia mteja wa MCP kufanya hivyo, tunahitaji kujua jinsi ya kufanya hivyo.

**Python**

Kwa upande wa mteja, tunahitaji kupitisha kichwa chenye kitambulisho chetu kama ifuatavyo:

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

Angalia jinsi tunavyojaza `headers` sifa ya mteja wa HTTP kama hivi `headers={"Authorization": f"Bearer {token}"}`. Katika SDK ya Python 2.x, vichwa, muda wa kusubiri na uthibitishaji husanidiwa kwenye `httpx2.AsyncClient` unayopitisha kwa `streamable_http_client`.

**TypeScript**

Tunaweza kufanya hili kwa hatua mbili:

1. Jaza kitu cha usanidi kwa kitambulisho chetu.
2. Pitisha kitu cha usanidi kwenye usafirishaji.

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

Hapa unaona jinsi ilivyotubidi kuunda kitu cha `options` na kuweka vichwa vyetu chini ya sifa ya `requestInit` .

MUHIMU: Tunawezaje kuboresha hili? Utekelezaji wa sasa una matatizo kadhaa. Kwanza, kupitisha kitambulisho hivi ni hatari sana isipokuwa uwe na HTTPS angalau. Hata hivyo, kitambulisho kinaweza kuibiwa, kwa hiyo unahitaji mfumo unaokuwezesha kubatilisha tokeni kwa urahisi na kuongeza ukaguzi mwingine, kama vile kinatoka wapi duniani na kama maombi yanatokea mara nyingi kupita kiasi (tabia inayofanana na roboti). Kwa kifupi, kuna mambo mengi ya kuzingatia. 

Mfano huu wa ndani ni mwanzo wa kujifunza, si muundo wa
uthibitishaji wa matumizi halisi. Kisha, chunguza umbizo la Tokeni ya Wavuti ya JSON ((JWT)) na
ukaguzi wa ziada unaohitajika katika muundo unaotumia tokeni.

## Tokeni za Wavuti za JSON (JWT)

JWT huwa na madai na mara nyingi hutiwa sahihi ili mpokeaji aweze kukagua
uadilifu wake. JWT pekee haithibitishi utambulisho wa mpigaji wala haihakikishi
uidhinishaji salama:

- **Thibitisha kabla ya kutumia.** Kagua sahihi, algoriti zinazoruhusiwa, mtoaji,
  hadhira, muda wa kuisha na madai mengine yoyote yanayohitajika na sera yako. Kusimbua tokeni
  si sawa na kuithibitisha.
- **Punguza ufikiaji.** Kagua wigo au majukumu kwa kila operesheni. Madai
  hayatekelezi ruhusa kiotomatiki, na maudhui yaliyotiwa sahihi si lazima
  yawe yamesimbwa kwa njia fiche.
- **Linda vitambulisho.** Tumia HTTPS nje ya loopback ya ndani, epuka kushiriki
  tokeni, na utumie muda mfupi wa uhalali unaofaa kwa programu.
- **Panga jinsi ya kubatilisha.** Tokeni inayojitosheleza haitoi kiotomatiki uwezo wa
  kuibatilisha au kuikagua. Haya yanahitaji usaidizi kutoka kwa mfumo wa utambulisho
  na seva ya rasilimali.

Watoa huduma wa utambulisho wanaweza kutoa tokeni kama sehemu ya
mitiririko ya OAuth na OpenID Connect. Zoezi hili la ndani linaonyesha utendaji wa tokeni, si mtiririko kamili wa OAuth.

## Kuchunguza uthibitishaji wa JWT

Kwa hiyo, mabadiliko tunayohitaji kufanya kwa muhtasari ni:

- **Jifunze kuunda tokeni ya JWT** na kuitayarisha kutumwa kutoka kwa mteja hadi kwa seva.
- **Thibitisha tokeni ya JWT**, na ikiwa ni halali, ruhusu mteja kufikia rasilimali zetu.
- **Hifadhi tokeni kwa usalama**. Jinsi tunavyohifadhi tokeni hii.
- **Linda njia**. Tunahitaji kulinda njia; katika hali yetu, tunahitaji kulinda njia na vipengele mahususi vya MCP.
- **Fikiria kuhusu kufanya upya tokeni**. Mfumo wa utambulisho wa matumizi halisi unaweza kutoa na kubadilisha
  tokeni za kuhuisha; zoezi hili la ndani halitekelezi mtiririko huo.

### -1- Unda tokeni ya JWT

Kwanza, tokeni ya JWT ina sehemu zifuatazo:

- **kichwa**, algoriti iliyotumika na aina ya tokeni.
- **mzigo wa data**, madai, kama vile sub (mtumiaji au huluki inayowakilishwa na tokeni. Katika hali ya uthibitishaji, hii kwa kawaida huwa kitambulisho cha mtumiaji), exp (wakati tokeni inaisha muda wake) role (jukumu)
- **sahihi**, iliyotiwa sahihi kwa siri au ufunguo wa faragha.

Kwa hili, tutahitaji kuunda kichwa na mzigo wa data, kisha tokeni iliyosimbwa.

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

Katika msimbo ulio hapo juu tumefanya yafuatayo:

- Tulitia sahihi tokeni kwa kutumia RS256 na ufunguo wa faragha wa RSA uliotengenezwa.
- Tuliongeza madai ya mtoaji, hadhira, mada, kitambulisho cha mteja, wigo, muda wa kutolewa na muda wa kuisha,
  kisha tukathibitisha tokeni kwa ufunguo wa umma unaolingana.

**TypeScript**

Hapa tutahitaji vitegemezi vitakavyotusaidia kuunda tokeni ya JWT.
Fuata mwongozo wa suluhisho la [TypeScript](./solution/typescript/README.md) kwa
usanidi. Jenereta yake hubadilisha `.env.token` bila kuchapisha tokeni au
kubadilisha `.env`. Usishiriki tokeni wala kuweka faili kwenye hazina ya msimbo.
Kwenye mifumo ya POSIX, jenereta huzuia ufikiaji wa faili mpya na zilizopo za tokeni kwa
mmiliki pekee kabla ya kuandika. Kwenye Windows, weka mwenyewe ACL ya faili iwe na vizuizi;
biti za modi za POSIX hazitoi ulinzi wa ACL wa Windows.

Vitegemezi

```sh

npm install jsonwebtoken
npm install --save-dev @types/jsonwebtoken
```

Kwa kuwa sasa tumeandaa hayo, tuunde kichwa na mzigo wa data, kisha tokeni iliyosimbwa.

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

Tokeni hii:

Imetiwa sahihi kwa kutumia HS256
Ni halali kwa saa 1
Ina madai kama sub, name, admin, iat na exp.

### -2- Thibitisha tokeni

Pia tutahitaji kuthibitisha tokeni. Hili tunapaswa kulifanya kwenye seva ili kuhakikisha kwamba kile anachotutumia mteja ni halali. Kuna ukaguzi mwingi tunaopaswa kufanya hapa, kuanzia kuthibitisha muundo wake hadi uhalali wake. Unahimizwa pia kuongeza ukaguzi mwingine ili kuona kama mtumiaji yupo kwenye mfumo wako na mengineyo.

Ili kuthibitisha tokeni, tunahitaji kuisimbua ili tuweze kuisoma na kisha kuanza kukagua uhalali wake:

**Python**

```python
# After defining demonstrate() from the JWT lab:
claims = demonstrate()
print(claims)
```

Kitendakazi cha `demonstrate` huthibitisha sahihi kwa kutumia ufunguo wa umma na
hukagua madai yaliyosanidiwa. Kushindwa kwa uthibitishaji husababisha hitilafu.

**TypeScript**

Hapa tunahitaji kuita `jwt.verify` ili kupata toleo lililosimbuliwa la tokeni ambalo tunaweza kulichanganua zaidi. Ikiwa mwito huu utashindwa, hiyo inamaanisha muundo wa tokeni si sahihi au tokeni si halali tena. 

```typescript
const claims = verifyToken(token);
if (!claims) throw new Error("Invalid or expired token");
```

KUMBUKA: kama ilivyotajwa awali, tunapaswa kufanya ukaguzi wa ziada ili kuhakikisha tokeni hii inaelekeza kwa mtumiaji aliye kwenye mfumo wetu na kuhakikisha mtumiaji ana haki inazodai kuwa nazo.

Kisha, tuchunguze udhibiti wa ufikiaji unaotegemea jukumu, unaojulikana pia kama RBAC.

## Kuongeza udhibiti wa ufikiaji unaotegemea jukumu

Wazo ni kueleza kwamba majukumu tofauti yana ruhusa tofauti. Kwa mfano, tunadhani msimamizi anaweza kufanya kila kitu na mtumiaji wa kawaida anaweza kusoma/na kuandika, huku mgeni akiweza kusoma tu. Kwa hiyo, hivi ni baadhi ya viwango vinavyowezekana vya ruhusa:

- Admin.Write 
- User.Read
- Guest.Read

Majukumu na wigo wa OAuth si kitu kilekile: mfumo wa utambulisho unaweza kuoanisha majukumu na
wigo, lakini mifano ifuatayo hukagua wigo badala ya kutekeleza uoanishaji huo.
Ukaguzi unaotumika kwa endpoint nzima hutumika kwa kila ombi; uidhinishaji
wa kina zaidi lazima pia utekelezwe kwa kila operesheni mahususi.

**Python**

Usanidi wa [kithibitishaji wa awali](#-2--implement-a-middleware-for-the-server)
hutumia `required_scopes=["Admin.Write"]` kwa endpoint nzima. Badilisha
mpangilio huu ili kuhitaji wigo tofauti. Huu si ukaguzi wa ruhusa kwa kila zana.

Endesha seva ndani huku ukithibitisha Host na Origin:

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

Kidhibiti hiki cha HTTP cha Node hukagua tokeni kabla ya kupeleka kila ombi.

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

Kishughulikiaji hutumia `verifyToken`, kisha hukagua mtumiaji mmoja wa mafunzo aliyebainishwa kwa msimbo
orodha na `User.Read` scope. Programu halisi inahitaji data ya utambulisho inayoaminika
na sheria za uidhinishaji zinazofaa kwa kila operesheni.

Mteja hutuma JWT yake iliyozalishwa kwa kishughulikiaji cha ndani:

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

Kisha, angalia uidhinishaji wa zana mahususi ya MCP.

### -3- Ongeza RBAC kwenye MCP

Uidhinishaji unaweza pia kutofautiana kulingana na zana, rasilimali, au kidokezo. Hili
mfano hukagua scope ya tokeni, si jukumu moja kwa moja. Mfumo unaotegemea majukumu
pia utahitaji ramani inayoaminika kutoka majukumu hadi ruhusa. SDK ya Python huweka
tokeni ya ufikiaji iliyothibitishwa ipatikane ndani ya kishughulikiaji cha zana:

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

Kishughulikiaji cha TypeScript kilicho hapo juu hukagua `User.Read` kwa endpoint nzima;
hakitekelezi uidhinishaji kwa kila zana. Ongeza ukaguzi mahususi kwa ombi kabla ya
kutekeleza operesheni yoyote yenye upendeleo badala ya kutegemea ukaguzi huo wa
endpoint pekee.

### Kwa kumalizia

Jaribu kutumia ukaguzi wa uthibitishaji na scope katika mazoezi yaliyo hapa chini.

## Zoezi la 1: Unda seva na mteja wa MCP kwa kutumia kitambulisho cha Bearer

Hapa utatumia yale uliyojifunza kuhusu kutuma vitambulisho kupitia vichwa.

## Suluhisho la 1

[Suluhisho la 1](./code/README.md)

## Zoezi la 2: Boresha suluhisho la Zoezi la 1 ili litumie JWT

Chukua suluhisho la kwanza, lakini wakati huu tuliboreshe. 

Badilisha kitambulisho cha Bearer cha ndani kisichobadilika kwa zoezi la JWT.

## Suluhisho la 2

[Suluhisho la 2](./solution/README.md)

## Changamoto

Ongeza ukaguzi wa scope kwa kila zana kama ilivyo katika “Ongeza RBAC kwenye MCP”. Kwa udhibiti wa ufikiaji
unaotegemea majukumu, pia fafanua na utekeleze ramani inayoaminika ya majukumu-hadi-ruhusa.

## Muhtasari

Somo hili linatanguliza uthibitishaji, uidhinishaji, JSON Web Tokens (JWT),
na udhibiti wa ufikiaji unaotegemea majukumu (RBAC). Mifano ya ndani ni zana za kufundishia,
si mbadala wa vidhibiti vya utambulisho na uidhinishaji vya uzalishaji.

Tumejenga msingi imara kwa kutumia JWT maalum, lakini tunapopanua mfumo, tunaelekea kwenye modeli ya utambulisho inayotegemea viwango. Kutumia IdP kama Entra au Keycloak hutuwezesha kukabidhi utoaji wa tokeni, uthibitishaji wake na usimamizi wa mzunguko wake wa maisha kwa mfumo unaoaminika — na kutuweka huru kuzingatia mantiki ya programu na matumizi ya mtumiaji.

Kwa hilo, tuna sura ya kina zaidi kuhusu [Entra](../../05-AdvancedTopics/mcp-security-entra/README.md)

## Jipime uelewa wako

1. Kuna tofauti gani kati ya uthibitishaji na uidhinishaji?
2. Je, kuwa na tokeni kunamaanisha kuwa mpigaji anaweza kutumia kila zana?

Uthibitishaji humtambua mpigaji. Uidhinishaji huamua anachoweza kufanya
mpigaji huyo. Kagua uidhinishaji kwa kila zana; tokeni pekee haitoi
ufikiaji wa kila operesheni.

## Nini kinafuata

- Inayofuata: [OAuth ya MCP](../../05-AdvancedTopics/mcp-oauth2-demo/README.md),
  ikifuatiwa na [Usalama wa Microsoft Entra](../../05-AdvancedTopics/mcp-security-entra/README.md).
- Hiari: [Sanidi wapangishi wengine wa MCP](../12-mcp-hosts/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Kionyozo**:
Hati hii imetafsiriwa kwa kutumia huduma ya tafsiri ya AI [Co-op Translator](https://github.com/Azure/co-op-translator). Ingawa tunajitahidi kupata usahihi, tafadhali fahamu kwamba tafsiri za kiotomatiki zinaweza kuwa na makosa au upungufu wa usahihi. Hati ya asili katika lugha yake halisi inapaswa kuchukuliwa kama chanzo cha mamlaka. Kwa taarifa muhimu, tafsiri ya kitaalamu inayofanywa na binadamu inapendekezwa. Hatutojibu kwa kuelewa vibaya au tafsiri potofu zinazotokea kutokana na matumizi ya tafsiri hii.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->