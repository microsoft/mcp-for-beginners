# Egyszerű hitelesítés

Ez a lecke a következőre épül: [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Szint:** Középhaladó. **Becsült tervezési idő:** 60–120 perc, a beállítás nélkül.
**Előfeltétel:** [MCP-biztonság](../../02-Security/README.md) és egy működő
helyi MCP-kiszolgáló.

**Tanulási útvonal:** [Előző: MCP-biztonság](../../02-Security/README.md) |
[Következő: OAuth az MCP-hez](../../05-AdvancedTopics/mcp-oauth2-demo/README.md).

Ez a lecke a hitelesítő adatokat és a tokenek ellenőrzését mutatja be az OAuth-lecke előtt.
Egy engedélyezési kiszolgáló hozzáférési tokeneket bocsát ki; az MCP-kiszolgáló
erőforrás-kiszolgálóként ellenőrzi ezeket, mielőtt hozzáférést engedélyezne. A Python-példához
külső kibocsátó szükséges. A TypeScript-példák helyi, oktatási célú
hitelesítő adatokat használnak, és nem jelentenek teljes OAuth-megvalósítást.

## Mit értünk hitelesítés alatt?

Az auth a hitelesítés és az engedélyezés rövid neve. Két dolgot kell tennünk:

- **Hitelesítés** a hívó fél személyazonosságának megállapítása.
- **Engedélyezés**, annak megállapítása, hogy a felhasználó hozzáférhet-e a kért konkrét erőforrásokhoz, például ezekhez a rendelésekhez vagy termékekhez; illetve például ahhoz, hogy olvashatja-e, de nem törölheti-e a tartalmat.

## Hitelesítő adatok: így azonosítjuk magunkat a rendszer számára

A kliens hitelesítő adatot küld a kiszolgálónak. Ilyen lehet például egy jelszó, API
kulcs vagy hozzáférési token. Egy API-kulcs vagy bearer token nem feltétlenül azonosít
egy konkrét személyt.

Ehhez az adatot egy Authorization nevű fejlécben kell elküldeni, például így:

```http
Authorization: Bearer secret123
```

Ez egy egyszerűsített példában bearer hitelesítő adatot mutat, nem HTTP Basic-hitelesítést. A Basic más fejlécformát használ, `Authorization: Basic <base64(username:password)>`. Valós alkalmazásban soha ne kódolj be keményen semmilyen titkot. Az általános folyamat a következőképpen működik:

A felhasználó adatot kér a klienstől. A kliens elküldi a kérést és a
hitelesítő adatát a kiszolgálónak. A kiszolgáló vagy visszaadja az adatokat, vagy
401-es választ küld, ha a hitelesítő adat érvénytelen.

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

Egy hitelesítési réteg ellenőrzi a hitelesítő adatokat az MCP-kezelő futtatása előtt.
A [Python-gyakorlat](#-2--implement-a-middleware-for-the-server) úgy állítja be
az SDK-t, hogy ellenőrizze a kibocsátó által kiadott tokeneket, és megkövetelje a `Admin.Write` hatókört.
Azt is ellenőrzi, hogy a hitelesítő adat nélküli kérés 401-es kihívást kap-e.
A [TypeScript-kliensgyakorlat](#-3--send-web-request-with-credential-via-header)
bearer tokent küld a helyi oktatókiszolgálónak.

A Python alapmintájához ehelyett a következő szükséges: `mcp:read` kérj tokent a
futtatott kiszolgáló által megkövetelt hatókörrel.

A kiszolgáló 401-es válasszal utasítja el a hiányzó vagy érvénytelen hitelesítő adatokat. Egy érvényes,
de nem elegendő jogosultságot biztosító hitelesítő adat 403-as választ kaphat.

## Gyakorlat: hitelesítés megvalósítása

Hasznosítsuk az eddig tanultakat, és próbáljuk megvalósítani. A terv a következő:

Kiszolgáló

- Hozz létre egy webkiszolgálót és egy MCP-példányt.
- Valósíts meg egy köztesréteget a kiszolgálóhoz.

Kliens 

- Küldj webes kérést hitelesítő adattal, fejlécen keresztül.

### -1- Webkiszolgáló és MCP-példány létrehozása

> [!NOTE]
> A TypeScript-példák a 2.4.0-s moduláris SDK-t használják hitelesített,
> önálló `2026-07-28` kérésekkel. Nincs inicializálási kézfogás
> vagy protokollmunkamenet-azonosító. Lásd:
> [Mi változott az MCP-ben: a 2026-07-28-as specifikáció](../../01-CoreConcepts/mcp-2026-07-28.md).

Első lépésként létre kell hoznunk a webkiszolgáló-példányt és az MCP-kiszolgálót.

**Python**

Hozz létre egy MCP-kiszolgálót a Python SDK 2.3.0-s hitelesítési felületeivel,
és futtasd az állapot nélküli HTTP-alkalmazását. Kövesd a
[alapminta beállítási útmutatóját](./code/basic/python/README.md) vagy a
[megoldás beállítási útmutatóját](./solution/python/README.md) egy külön környezetben.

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

Ebben a kódban:

- Beállítjuk az ellenőrzőt, a megkövetelt hatókört és a védett erőforrás metaadatait.
- Regisztrálunk egy clock eszközt, és futtatjuk a kiszolgálót loopback címen, Host- és Origin-ellenőrzéssel.

**TypeScript**

Itt létrehozunk egy MCP-kiszolgálópéldányt.

```typescript
import { createMcpHandler, McpServer } from "@modelcontextprotocol/server";
import { toNodeHandler } from "@modelcontextprotocol/node";
```

Használd a következőt: `createMcpHandler` hogy minden kéréshez új kiszolgálót hozzunk létre. Hitelesítsünk, mielőtt továbbítanánk a kérést a `toNodeHandler`részére; ne tároljunk munkamenet-átviteli rétegeket:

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

A kezelő modern, kérésenkénti HTTP-kiszolgálást végez. Nem inicializál munkameneteket, és nem nyit önálló GET-adatfolyamokat.

Ezután ellenőrizzük a beérkező hitelesítő adatot az MCP-kérések kezelése előtt.

### -2- Köztesréteg megvalósítása a kiszolgálóhoz

A hitelesítési réteg ellenőrzi az `Authorization` fejlécet, mielőtt a kérés
eszközöket listázhat, erőforrást olvashat vagy más MCP-funkciót hívhat. A Python SDK
biztosítja ezt a réteget; a TypeScript-példa saját, helyi tokenellenőrzést végez.

**Python**

Az SDK biztosítja a hitelesítési réteget. A kiszolgáló futása közben ellenőrizz egy
olyan kérést, amelyből hiányzik az `Authorization` fejléc:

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

Itt 401 Unauthorized üzenetet küldünk, mert a kliens hitelesítése sikertelen.

Az érvénytelen hitelesítő adatnak szintén 401 Unauthorized választ kell eredményeznie. Az érvényes,
de jogosultságot nem biztosító adat 403 Forbidden választ kaphat. Állítsd be az SDK-ellenőrzőt:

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

A `JWTVerifier` megoldásban található megvalósítás ellenőrzi a kibocsátót,
a célközönséget, az aláírást, a lejáratot és a szükséges állításokat a kibocsátó JWKS-adatai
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

Ne tárolj hitelesítő adatokat a forráskódban; a megbízható kibocsátót és a kulcsait
megbízható telepítési konfiguráción keresztül állítsd be.

**TypeScript**

A fenti Node HTTP-kiszolgáló ellenőrzi a hitelesítő adatokat, mielőtt továbbítaná a kéréseket.

A következőket kell tennünk:

- A request változóval ellenőrizni kell az átadott hitelesítő adatot a `Authorization` tulajdonságban.
- Ellenőrizni kell a hitelesítő adatot, és ha érvényes, továbbengedni a kérést, hogy a kliens MCP-kérése végrehajthassa a feladatát (például eszközöket listázhasson, erőforrást olvashasson vagy más MCP-műveletet végezhessen).

Először indításkor megkövetelünk egy kiszolgálóoldali oktatási tokent:

```typescript
const token = process.env.MCP_TOKEN;
if (!token) throw new Error("Set MCP_TOKEN before starting the server");
```

Ezután összevetjük a kérés hitelesítő adatát, és elutasítjuk, ha hiányzik vagy érvénytelen:

```typescript
const supplied = Buffer.from(req.headers.authorization ?? "");
if (supplied.length !== expected.length || !timingSafeEqual(supplied, expected)) {
  res.writeHead(401, { "WWW-Authenticate": 'Bearer realm="local-mcp-lesson"' }).end("Unauthorized");
  return;
}
```

Az érvénytelen hitelesítő adat 401-es választ eredményez. Egy érvényes, de a művelethez elégtelen jogosultságú hitelesítő adat 403-as választ kap.

Az elfogadott kérés továbbhalad az MCP-kezelőhöz:

```typescript
// Only authenticated requests reach this adapter.
await handler(req, res);
```

Beállítottuk a webkiszolgálót úgy, hogy köztesréteg ellenőrizze a kliens által remélhetőleg elküldött hitelesítő adatot. És mi a helyzet magával a klienssel?

### -3- Webes kérés küldése hitelesítő adattal, fejlécen keresztül

Gondoskodnunk kell arról, hogy a kliens a fejlécben küldje a hitelesítő adatot. Mivel ehhez MCP-klienst fogunk használni, ki kell derítenünk, hogyan működik ez.

**Python**

A kliensnek egy fejlécben kell átadnunk a hitelesítő adatot, például így:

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

Figyeld meg, hogyan töltjük ki a `headers` tulajdonságot a HTTP-kliensen, például így `headers={"Authorization": f"Bearer {token}"}`. A Python SDK 2.x-ben a fejléceket, az időkorlátokat és a hitelesítést azon a `httpx2.AsyncClient` objektumon állítod be, amelyet átadsz a `streamable_http_client`.

**TypeScript**

Ezt két lépésben oldhatjuk meg:

1. Töltsünk fel egy konfigurációs objektumot a hitelesítő adatunkkal.
2. Adjuk át a konfigurációs objektumot az átviteli rétegnek.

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

Fent látható, hogyan kellett létrehoznunk egy `options` objektumot, és a fejléceket a `requestInit` tulajdonság alá helyeznünk.

FONTOS: Hogyan fejleszthetjük tovább ezt? A jelenlegi megvalósításnak vannak problémái. Először is, a hitelesítő adat ilyen átadása meglehetősen kockázatos, hacsak legalább HTTPS-t nem használsz. Még ekkor is ellophatják az adatot, ezért olyan rendszerre van szükséged, amelyben könnyen visszavonhatod a tokent, és további ellenőrzéseket is hozzáadhatsz, például hogy a világ mely részéről érkezik, illetve nem történik-e túl gyakran a kérés (botszerű viselkedés), röviden: számos szempontot kell figyelembe venni. 

Ez a helyi példa tanulási kiindulópont, nem pedig éles használatra szánt
hitelesítési terv. Ezután ismerkedj meg a JSON Web Token ((JWT)) formátummal, valamint a tokenalapú megoldásokhoz szükséges
további ellenőrzésekkel.

## JSON Web Tokenek (JWT)

A JWT állításokat tartalmaz, és gyakran aláírással látják el, hogy a címzett ellenőrizhesse annak
sértetlenségét. A JWT önmagában nem hitelesíti a hívó felet, és nem garantál biztonságos
engedélyezést:

- **Használat előtt ellenőrizd.** az aláírást, az engedélyezett algoritmust, a kibocsátót,
  a célközönséget, a lejáratot és minden egyéb, az irányelv által előírt állítást. A token dekódolása
  nem egyenlő az ellenőrzésével.
- **Korlátozd a hozzáférést.** Minden műveletnél ellenőrizd a hatóköröket vagy szerepköröket. Az állítások
  nem érvényesítik automatikusan a jogosultságokat, és az aláírt tartalom nem feltétlenül
  titkosított.
- **Védd a hitelesítő adatokat.** Helyi loopback környezeten kívül használj HTTPS-t, ne oszd meg
  a tokeneket, és az alkalmazásnak megfelelő, rövid érvényességi időt alkalmazz.
- **Tervezz a visszavonásra.** Az önálló tokenek nem biztosítanak automatikusan
  visszavonást vagy introspekciót. Ehhez a személyazonosság-kezelő rendszernek
  és az erőforrás-kiszolgálónak is támogatnia kell ezeket.

A személyazonosság-szolgáltatók OAuth- és OpenID Connect-folyamatok részeként bocsáthatnak ki tokeneket.
Ez a helyi gyakorlat a tokenek működését mutatja be, nem egy teljes OAuth-folyamatot.

## JWT-ellenőrzés áttekintése

Magas szinten tehát a következőket kell módosítanunk:

- **Meg kell tanulnunk JWT-tokent létrehozni,** és előkészíteni arra, hogy a kliens elküldje a kiszolgálónak.
- **Ellenőriznünk kell a JWT-tokent,**, és ha érvényes, engedélyeznünk kell a kliensnek az erőforrásaink elérését.
- **Biztonságos token-tárolás**. Hogyan tároljuk ezt a tokent.
- **Az útvonalak védelme**. Védenünk kell az útvonalakat; a mi esetünkben az útvonalakat és bizonyos MCP-funkciókat kell megvédenünk.
- **A token megújításának mérlegelése**. Egy éles személyazonosság-kezelő rendszer kiadhat és megújíthat
  frissítő tokeneket; ez a helyi gyakorlat nem valósítja meg ezt a folyamatot.

### -1- JWT-token létrehozása

Először is, egy JWT-token a következő részekből áll:

- **fejléc**, a használt algoritmus és a token típusa.
- **törzs**, állítások, például a sub (az a felhasználó vagy entitás, akit a token képvisel. Hitelesítési helyzetben ez általában a felhasználóazonosító), exp (a lejárat időpontja) role (a szerepkör)
- **aláírás**, titokkal vagy privát kulccsal aláírva.

Ehhez létre kell hoznunk a fejlécet és a törzset, majd ezekből előállítani a kódolt tokent.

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

A fenti kódban:

- RS256-tal és egy generált RSA privát kulccsal írtunk alá egy tokent.
- Hozzáadtuk a kibocsátó, a célközönség, az alany, a kliensazonosító, a hatókör, a kiállítás időpontja és a lejárat
  állításait, majd ellenőriztük a tokent a megfelelő nyilvános kulccsal.

**TypeScript**

Itt szükségünk lesz néhány függőségre, amelyek segítenek létrehozni a JWT-tokent.
Kövesd a [TypeScript-megoldás útmutatóját](./solution/typescript/README.md) a
beállításához. A generátor lecseréli a `.env.token` tokent anélkül, hogy kiírná, vagy
módosítaná a `.env`fájlt. Ne oszd meg a tokent, és ne véglegesítsd a fájlt.
POSIX-rendszereken a generátor írás előtt csak a tulajdonos számára engedélyezi az új és meglévő tokenfájlok elérését. Windows rendszeren korlátozd magad a fájl ACL-jét;
a POSIX hozzáférési mód bitjei nem biztosítanak Windows ACL-védelmet.
A POSIX hozzáférési mód bitjei nem biztosítanak Windows ACL-védelmet.

Függőségek

```sh

npm install jsonwebtoken
npm install --save-dev @types/jsonwebtoken
```

Most, hogy ezzel megvagyunk, hozzuk létre a fejlécet és a törzset, majd ezekből állítsuk elő a kódolt tokent.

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

Ez a token:

HS256-tal van aláírva
1 óráig érvényes
Olyan állításokat tartalmaz, mint a sub, name, admin, iat és exp.

### -2- Token ellenőrzése

A tokent is ellenőriznünk kell; ezt a kiszolgálón kell megtennünk, hogy megbizonyosodjunk arról, valóban érvényes-e, amit a kliens küld. Számos ellenőrzésre van szükség, a szerkezet vizsgálatától az érvényesség megállapításáig. Javasoljuk további ellenőrzések hozzáadását is, például annak megállapítására, hogy a felhasználó szerepel-e a rendszerben.

A token ellenőrzéséhez először dekódolnunk kell, hogy elolvashassuk, majd megvizsgálhassuk az érvényességét:

**Python**

```python
# After defining demonstrate() from the JWT lab:
claims = demonstrate()
print(claims)
```

A `demonstrate` függvény a nyilvános kulccsal ellenőrzi az aláírást, és
ellenőrzi a beállított állításokat. Az ellenőrzés sikertelensége kivételt vált ki.

**TypeScript**

Itt meg kell hívnunk a `jwt.verify` függvényt, hogy megkapjuk a token dekódolt változatát, amelyet tovább elemezhetünk. Ha ez a hívás sikertelen, akkor a token szerkezete hibás, vagy már nem érvényes. 

```typescript
const claims = verifyToken(token);
if (!claims) throw new Error("Invalid or expired token");
```

MEGJEGYZÉS: ahogy korábban említettük, további ellenőrzéseket kell végeznünk annak megállapítására, hogy a token a rendszerünkben lévő felhasználóra mutat-e, és hogy a felhasználó valóban rendelkezik-e az állított jogosultságokkal.

Ezután tekintsük át a szerepköralapú hozzáférés-vezérlést, más néven az RBAC-ot.

## Szerepköralapú hozzáférés-vezérlés hozzáadása

A cél az, hogy kifejezzük: a különböző szerepkörökhöz különböző jogosultságok tartoznak. Például feltételezzük, hogy a rendszergazda mindent megtehet, egy normál felhasználó olvashat és/írhat, egy vendég pedig csak olvashat. Íme néhány lehetséges jogosultsági szint:

- Admin.Write 
- User.Read
- Guest.Read

A szerepkörök és az OAuth-hatókörök nem ugyanazok: a személyazonosság-kezelő rendszer szerepköröket rendelhet
hatókörökhöz, de az alábbi példák hatóköröket ellenőriznek, nem valósítják meg ezt a
hozzárendelést. A teljes végpontra érvényes ellenőrzés minden kérésre vonatkozik; a részletesebb
engedélyezést az egyes műveleteknél is érvényesíteni kell.

**Python**

A [korábbi ellenőrző-konfiguráció](#-2--implement-a-middleware-for-the-server)
a következőt használja `required_scopes=["Admin.Write"]` a teljes végpontra. Módosítsd ezt
a beállítást egy másik hatókör megköveteléséhez. Ez nem eszközönkénti jogosultság-ellenőrzés.

Futtasd helyben a kiszolgálót Host- és Origin-ellenőrzéssel:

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

Ez a Node HTTP-kezelő minden kérés továbbítása előtt ellenőrzi a tokent.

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

A kezelő a következőt használja `verifyToken`, majd ellenőriz egy kis, rögzített oktatási felhasználói
listát és a `User.Read` hatókört. Egy valódi alkalmazásnak megbízható identitás-
adatokra és az egyes műveletekhez megfelelő jogosultsági szabályokra van szüksége.

Az ügyfél elküldi a létrehozott JWT-t a helyi kezelőnek:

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

Ezután ellenőrizd az adott MCP-eszközre vonatkozó jogosultságokat.

### -3- RBAC hozzáadása az MCP-hez

Ez a példa egy token hatókörét ellenőrzi, nem közvetlenül egy szerepkört. Egy
szerepalapú rendszernek
a szerepkörök és jogosultságok közötti megbízható megfeleltetésre is szüksége lenne. A Python SDK elérhetővé teszi az
ellenőrzött hozzáférési tokent az eszközkezelőben:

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

A fenti TypeScript-kezelő ellenőrzi a `User.Read` hatókört a teljes végpontra vonatkozóan;
nem valósít meg eszközönkénti jogosultság-ellenőrzést. Mielőtt bármilyen privilegizált műveletet
végrehajtanál, végezz az adott kérésre vonatkozó ellenőrzést, és ne hagyatkozz kizárólag a végpont
ellenőrzésére.

### Összegzés

Próbáld ki az alábbi feladatokban a hitelesítési és hatókör-ellenőrzéseket.

## 1. feladat: MCP-kiszolgáló és -ügyfél létrehozása bearer hitelesítő adattal

Itt a fejléceken keresztül küldött hitelesítő adatokkal kapcsolatos ismereteidet alkalmazhatod.

## 1. megoldás

[1. megoldás](./code/README.md)

## 2. feladat: Az 1. feladat megoldásának frissítése JWT használatára

Használd az első megoldást, de ezúttal fejlesszünk rajta. 

Cseréld le a helyi, rögzített bearer hitelesítő adatot a JWT-feladatra.

## 2. megoldás

[2. megoldás](./solution/README.md)

## Kihívás

Adj hozzá eszközönkénti hatókör-ellenőrzéseket az „RBAC hozzáadása az MCP-hez” című részben látottakhoz hasonlóan. Szerepalapú
hozzáférés-vezérlés esetén határozz meg és érvényesíts egy megbízható szerepkör–jogosultság megfeleltetést is.

## Összefoglalás

Ez a lecke a hitelesítést, a hozzáférés-vezérlést, a JSON Web Tokeneket (JWT-ket),
és a szerepalapú hozzáférés-vezérlést (RBAC)mutatja be. A helyi példák oktatási célú eszközök,
nem helyettesítik az éles környezetben szükséges identitás- és jogosultságkezelési intézkedéseket.

A saját JWT-kkel szilárd alapokat teremtettünk, de a méretezés során egy szabványokon alapuló identitásmodell felé haladunk. Egy olyan IdP bevezetésével, mint az Entra vagy a Keycloak, a tokenek kibocsátását, ellenőrzését és életciklus-kezelését egy megbízható platformra bízhatjuk — így az alkalmazáslogikára és a felhasználói élményre összpontosíthatunk.

Ehhez van egy [haladó fejezetünk az Entra használatáról](../../05-AdvancedTopics/mcp-security-entra/README.md)

## Ellenőrizd a tudásodat

1. Mi a különbség a hitelesítés és a jogosultság-ellenőrzés között?
2. A token birtoklása azt jelenti, hogy a hívó fél bármelyik eszközt meghívhatja?

A hitelesítés megállapítja, hogy ki a hívó fél. A jogosultság-ellenőrzés dönti el, hogy
mit tehet az adott hívó fél. Minden eszköznél ellenőrizd a jogosultságokat; önmagában a token nem
biztosít hozzáférést minden művelethez.

## Mi következik?

- Következő: [OAuth az MCP-hez](../../05-AdvancedTopics/mcp-oauth2-demo/README.md),
  majd [Microsoft Entra biztonság](../../05-AdvancedTopics/mcp-security-entra/README.md).
- Opcionális: [Más MCP-gazdagépek beállítása](../12-mcp-hosts/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Jogi nyilatkozat**:
Ez a dokumentum az AI fordítási szolgáltatás, a [Co-op Translator](https://github.com/Azure/co-op-translator) segítségével készült. Bár az pontosságra törekszünk, kérjük, vegye figyelembe, hogy az automatikus fordítások hibákat vagy pontatlanságokat tartalmazhatnak. Az eredeti dokumentum az anyanyelvén tekintendő hiteles forrásnak. Fontos információk esetén professzionális emberi fordítást javasolunk. Nem vállalunk felelősséget semmilyen félreértésért vagy téves értelmezésért, amely ebből a fordításból ered.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->