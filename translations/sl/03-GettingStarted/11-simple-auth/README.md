# Preprosta avtentikacija

Ta lekcija obravnava [specifikacijo MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Raven:** Srednja. **Predvideni čas:** 60–120 minut, brez časa za nastavitev.
**Predpogoj:** [Varnost MCP](../../02-Security/README.md) in delujoč
lokalni strežnik MCP.

**Potek:** [Prejšnja: Varnost MCP](../../02-Security/README.md) |
[Naslednja: OAuth za MCP](../../05-AdvancedTopics/mcp-oauth2-demo/README.md).

Ta lekcija pred lekcijo o OAuth predstavlja poverilnice in preverjanje žetonov.
Avtorizacijski strežnik izdaja žetone za dostop; strežnik MCP je
strežnik virov, ki jih preveri, preden omogoči dostop. Primer v Pythonu
zahteva zunanjega izdajatelja. Primeri v TypeScriptu uporabljajo lokalne učne
poverilnice in ne predstavljajo popolne implementacije OAuth.

## Kaj mislimo z avtentikacijo in avtorizacijo?

»Auth« je okrajšava za avtentikacijo in avtorizacijo. Gre za to, da moramo narediti dvoje:

- **Avtentikacija** ugotovi identiteto klicatelja.
- **Avtorizacija**, je postopek ugotavljanja, ali mora imeti uporabnik dostop do teh določenih virov, ki jih zahteva, na primer do teh naročil ali izdelkov, oziroma ali sme vsebino samo brati, ne pa tudi brisati.

## Poverilnice: kako sistemu povemo, kdo smo

Odjemalec strežniku predstavi poverilnico. Primeri vključujejo geslo, ključ
API ali žeton za dostop. Ključ API ali žeton nosilca ne določa nujno
določene osebe.

To pomeni, da jo pošljemo v glavi z imenom »Authorization«, takole:

```http
Authorization: Bearer secret123
```

To prikazuje poverilnico nosilca v poenostavljenem primeru, ne pa preverjanja pristnosti HTTP Basic, ki uporablja drugačno obliko glave, `Authorization: Basic <base64(username:password)>`. V resnični aplikaciji nikoli ne zapišite nobene od teh vrst skrivnosti neposredno v kodo. Celoten potek deluje takole:

Uporabnik od odjemalca zahteva podatke. Odjemalec pošlje zahtevo in svojo
poverilnico strežniku. Strežnik vrne podatke ali pa odgovori s kodo
401, če poverilnica ni veljavna.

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

Plast za preverjanje pristnosti preveri poverilnice, preden se zažene upravljalnik MCP.
Vaja za [Python](#-2--implement-a-middleware-for-the-server) nastavi
SDK, da preverja žetone, ki jih zagotovi izdajatelj, in zahteva obseg `Admin.Write` .
Preveri tudi, da zahteva brez poverilnic prejme izziv 401.
Vaja za odjemalca v [TypeScriptu](#-3--send-web-request-with-credential-via-header)
pošlje žeton nosilca lokalnemu učnemu strežniku.

Osnovni primer v Pythonu namesto tega zahteva `mcp:read` ; zahtevajte žeton z obsegom
ki ga zahteva strežnik, ki ga uporabljate.

Strežnik zavrne manjkajoče ali neveljavne poverilnice s kodo 401. Veljavna poverilnica,
ki nima ustreznih dovoljenj, lahko prejme kodo 403.

## Vaja: implementacija avtentikacije

Uporabimo pridobljeno znanje in poskusimo to implementirati. Načrt je takšen:

Strežnik

- Ustvarite spletni strežnik in primerek MCP.
- Implementirajte vmesno programsko opremo za strežnik.

Odjemalec 

- Pošljite spletno zahtevo s poverilnico v glavi.

### -1- Ustvarite spletni strežnik in primerek MCP

> [!NOTE]
> Primeri v TypeScriptu uporabljajo modularni SDK 2.4.0 z avtenticiranimi,
> samostojnimi `2026-07-28` zahtevami. Ni rokovanja za inicializacijo
> ali ID-ja seje protokola. Oglejte si
> [Kaj je novega v MCP: specifikacija 2026-07-28](../../01-CoreConcepts/mcp-2026-07-28.md).

V prvem koraku moramo ustvariti primerek spletnega strežnika in strežnik MCP.

**Python**

Ustvarite strežnik MCP z vmesniki za avtentikacijo SDK-ja Python 2.3.0
in zaženite njegovo brezstično aplikacijo HTTP. Upoštevajte navodila za
[nastavitev osnovnega primera](./code/basic/python/README.md) ali
[nastavitev rešitve](./solution/python/README.md) v ločenem okolju.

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

V tej kodi:

- Nastavimo preverjevalnik, zahtevani obseg in metapodatke zaščitenega vira.
- Registriramo orodje za uro in zaženemo strežnik na povratni zanki s preverjanjem Host in Origin.

**TypeScript**

Tukaj ustvarimo primerek strežnika MCP.

```typescript
import { createMcpHandler, McpServer } from "@modelcontextprotocol/server";
import { toNodeHandler } from "@modelcontextprotocol/node";
```

Uporabite `createMcpHandler` za ustvarjanje svežega strežnika za vsako zahtevo. Pred posredovanjem preverite pristnost, nato zahtevo posredujte `toNodeHandler`; ne shranjujte prenosov sej:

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

Upravljalnik omogoča sodobni HTTP, pri katerem se obdeluje vsaka zahteva posebej. Ne inicializira sej in ne odpira samostojnih tokov GET.

Nato preverimo poverilnico v dohodni zahtevi, preden obravnavamo zahteve MCP.

### -2- Implementirajte vmesno programsko opremo za strežnik

Plast za preverjanje pristnosti preveri glavo `Authorization` preden lahko zahteva
pridobi seznam orodij, prebere vir ali pokliče drugo funkcijo MCP. SDK za Python
zagotavlja to plast; primer v TypeScriptu sam lokalno preveri žeton.

**Python**

SDK zagotavlja plast za preverjanje pristnosti. Med delovanjem strežnika preverite
zahtevo, ki ne vsebuje glave `Authorization` :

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

Tukaj pošljemo sporočilo 401 Unauthorized, ker odjemalec ni prestal preverjanja pristnosti.

Neveljavna poverilnica mora prav tako vrniti 401 Unauthorized. Veljavna poverilnica
brez ustreznih dovoljenj lahko prejme 403 Forbidden. Nastavite preverjevalnik SDK-ja:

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

Implementacija `JWTVerifier` v rešitvi preverja izdajatelja,
ciljno občinstvo, podpis, potek veljavnosti in zahtevane trditve z uporabo JWKS
((JSON Web Key Set)):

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

Poverilnic ne vključujte v izvorno kodo; zaupanja vrednega izdajatelja in
njegove ključe nastavite v zaupanja vredni konfiguraciji za uvajanje.

**TypeScript**

Zgornji strežnik HTTP Node preverja poverilnice, preden posreduje zahteve.

Narediti moramo naslednje:

- Uporabite spremenljivko zahteve za preverjanje posredovane poverilnice v `Authorization` lastnosti.
- Preverite poverilnico; če je veljavna, nadaljujte z zahtevo odjemalca MCP in opravite zahtevano dejanje (npr. pridobite seznam orodij, preberite vir ali izvedite drugo opravilo, povezano z MCP).

Najprej ob zagonu zahtevajte učni žeton na strani strežnika:

```typescript
const token = process.env.MCP_TOKEN;
if (!token) throw new Error("Set MCP_TOKEN before starting the server");
```

Nato primerjajte poverilnico zahteve in zavrnite manjkajočo ali neveljavno:

```typescript
const supplied = Buffer.from(req.headers.authorization ?? "");
if (supplied.length !== expected.length || !timingSafeEqual(supplied, expected)) {
  res.writeHead(401, { "WWW-Authenticate": 'Bearer realm="local-mcp-lesson"' }).end("Unauthorized");
  return;
}
```

Neveljavna poverilnica vrne 401. Veljavna poverilnica z nezadostnimi dovoljenji za dejanje vrne 403.

Sprejeta zahteva se posreduje upravljalniku MCP:

```typescript
// Only authenticated requests reach this adapter.
await handler(req, res);
```

Nastavili smo spletni strežnik, ki sprejme vmesno programsko opremo za preverjanje poverilnice, ki nam jo, upajmo, pošilja odjemalec. Kaj pa sam odjemalec?

### -3- Pošljite spletno zahtevo s poverilnico v glavi

Zagotoviti moramo, da odjemalec posreduje poverilnico v glavi. Ker bomo za to uporabili odjemalca MCP, moramo ugotoviti, kako to naredimo.

**Python**

Odjemalcu moramo posredovati glavo s svojo poverilnico, takole:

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

Opazite, kako nastavimo `headers` lastnost odjemalca HTTP, takole `headers={"Authorization": f"Bearer {token}"}`. V SDK-ju Python 2.x se glave, časovne omejitve in avtentikacija nastavljajo na objektu `httpx2.AsyncClient` ki ga posredujete funkciji `streamable_http_client`.

**TypeScript**

To lahko naredimo v dveh korakih:

1. Ustvarite konfiguracijski objekt s poverilnico.
2. Konfiguracijski objekt posredujte prenosu.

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

Zgoraj vidite, da smo morali ustvariti objekt `options` in glave dodati v njegovo lastnost `requestInit` .

POMEMBNO: Kako lahko to izboljšamo? Trenutna implementacija ima namreč nekaj pomanjkljivosti. Predvsem je tako posredovanje poverilnice precej tvegano, razen če uporabljate vsaj HTTPS. Tudi takrat vam lahko poverilnico ukradejo, zato potrebujete sistem, v katerem lahko žeton preprosto prekličete in dodate dodatna preverjanja, na primer od kod na svetu prihaja zahteva in ali se ne ponavlja prepogosto (vedenje, značilno za bote). Skratka, upoštevati je treba veliko različnih dejavnikov. 

Ta lokalni primer je izhodišče za učenje, ne pa zasnova za avtentikacijo v produkciji.
Nato raziščite obliko spletnega žetona JSON ((JWT)) in
dodatna preverjanja, ki jih zahteva zasnova na podlagi žetonov.

## Spletni žetoni JSON (JWT)

JWT vsebuje trditve in je pogosto podpisan, da lahko prejemnik preveri njegovo
celovitost. Sam JWT ne avtenticira klicatelja in ne zagotavlja varne
avtorizacije:

- **Pred uporabo preverite.** podpis, dovoljeni algoritem, izdajatelja,
  ciljno občinstvo, potek veljavnosti in vse druge trditve, ki jih zahteva vaš pravilnik. Dekodiranje žetona
  ne pomeni njegovega preverjanja.
- **Omejite dostop.** Za vsako operacijo preverite obsege ali vloge. Trditve
  ne uveljavljajo dovoljenj samodejno, podpisana vsebina pa ni nujno
  šifrirana.
- **Zaščitite poverilnice.** Zunaj lokalne povratne zanke uporabljajte HTTPS, ne delite
  žetonov in uporabite življenjsko dobo, primerno za aplikacijo.
- **Načrtujte preklic.** Samostojni žeton sam po sebi ne omogoča
  preklica ali introspekcije. Za to morata poskrbeti sistem za identiteto
  in strežnik virov.

Ponudniki identitete lahko izdajajo žetone v okviru potekov OAuth in OpenID Connect.
Ta lokalna vaja prikazuje delovanje žetonov, ne pa popolnega poteka OAuth.

## Raziskovanje preverjanja JWT

Na splošni ravni moramo torej narediti naslednje:

- **Naučiti se sestaviti žeton JWT** in ga pripraviti za pošiljanje od odjemalca do strežnika.
- **Preveriti žeton JWT**, in, če je veljaven, odjemalcu omogočiti dostop do naših virov.
- **Varno shraniti žeton**. Odločiti se, kako bomo shranili ta žeton.
- **Zaščititi poti**. Zaščititi moramo poti; v našem primeru tudi določene funkcije MCP.
- **Upoštevati obnovitev žetonov**. Sistem identitete za produkcijsko okolje lahko izdaja in menja
  žetone za osvežitev; ta lokalna vaja tega poteka ne implementira.

### -1- Sestavite žeton JWT

Najprej: žeton JWT je sestavljen iz naslednjih delov:

- **glava**, uporabljeni algoritem in vrsta žetona.
- **vsebina**, trditve, kot je sub (uporabnik ali entiteta, ki jo žeton predstavlja. V primeru avtentikacije je to običajno ID uporabnika), exp (čas poteka veljavnosti) role (vloga)
- **podpis**, podpisan s skrivnostjo ali zasebnim ključem.

Za to moramo sestaviti glavo in vsebino ter nato kodirati žeton.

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

V zgornji kodi smo:

- žeton podpisali z RS256 in ustvarjenim zasebnim ključem RSA.
- Dodali smo izdajatelja, ciljno občinstvo, subjekt, ID odjemalca, obseg, čas izdaje in trditve
  o poteku veljavnosti, nato pa žeton preverili z ustreznim javnim ključem.

**TypeScript**

Tukaj potrebujemo nekaj odvisnosti, ki nam bodo pomagale sestaviti žeton JWT.
Upoštevajte [navodila za rešitev v TypeScriptu](./solution/typescript/README.md) za
nastavitev. Njegov generator zamenja `.env.token` ne da bi izpisal žeton ali spremenil
vsebino datoteke `.env`. Žetona ne delite in datoteke ne vključite v objavo sprememb.
V sistemih POSIX generator pred zapisovanjem omeji dostop do novih in obstoječih datotek z žetoni
samo na lastnika. V sistemu Windows sami omejite ACL datoteke;
biti načina POSIX ne zagotavljajo zaščite z ACL v sistemu Windows.

Odvisnosti

```sh

npm install jsonwebtoken
npm install --save-dev @types/jsonwebtoken
```

Zdaj, ko smo to uredili, ustvarimo glavo in vsebino ter iz njiju kodirani žeton.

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

Ta žeton je:

podpisan z algoritmom HS256
veljaven eno uro
vsebuje trditve, kot so sub, name, admin, iat in exp.

### -2- Preverite žeton

Žeton moramo tudi preveriti. To moramo storiti na strežniku, da se prepričamo, da je žeton, ki nam ga pošilja odjemalec, res veljaven. Opraviti moramo veliko preverjanj, od preverjanja njegove strukture do veljavnosti. Priporočamo vam tudi, da dodate druga preverjanja, s katerimi ugotovite, ali je uporabnik v vašem sistemu in podobno.

Žeton preverimo tako, da ga dekodiramo, da ga lahko preberemo, nato pa začnemo preverjati njegovo veljavnost:

**Python**

```python
# After defining demonstrate() from the JWT lab:
claims = demonstrate()
print(claims)
```

Funkcija `demonstrate` preveri podpis z javnim ključem in
preveri nastavljene trditve. Pri napaki preverjanja sproži izjemo.

**TypeScript**

Tukaj moramo poklicati funkcijo `jwt.verify` da dobimo dekodirano različico žetona, ki jo lahko nadalje analiziramo. Če klic ne uspe, pomeni, da je struktura žetona napačna ali da ni več veljaven. 

```typescript
const claims = verifyToken(token);
if (!claims) throw new Error("Invalid or expired token");
```

OPOMBA: Kot smo že omenili, moramo opraviti dodatna preverjanja, da se prepričamo, da žeton kaže na uporabnika v našem sistemu in da ima uporabnik pravice, navedene v žetonu.

Nato si oglejmo nadzor dostopa na podlagi vlog, znan tudi kot RBAC.

## Dodajanje nadzora dostopa na podlagi vlog

Ideja je, da različnim vlogam dodelimo različna dovoljenja. Predpostavimo na primer, da lahko skrbnik naredi vse, običajni uporabnik lahko bere/in piše, gost pa lahko samo bere. Možne ravni dovoljenj so torej:

- Admin.Write 
- User.Read
- Guest.Read

Vloge in obsegi OAuth niso isto: sistem identitete lahko vloge preslika v
obsege, vendar naslednji primeri preverjajo obsege in tega preslikavanja ne
implementirajo. Preverjanje na ravni končne točke velja za vsako zahtevo; podrobnejšo
avtorizacijo je treba uveljaviti tudi za posamezne operacije.

**Python**

Zgornja [konfiguracija preverjevalnika](#-2--implement-a-middleware-for-the-server)
uporablja `required_scopes=["Admin.Write"]` za celotno končno točko. Spremenite to
nastavitev, da bo zahtevan drug obseg. To ne preverja dovoljenj za posamezna orodja.

Zaženite strežnik lokalno s preverjanjem Host in Origin:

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

Ta upravljalnik HTTP v Node preveri žeton, preden posreduje vsako zahtevo.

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

Obravnavalnik uporablja `verifyToken`, nato preveri majhen trdo kodiran seznam uporabnikov za učenje
in `User.Read` obseg. Resnična aplikacija potrebuje zaupanja vredne podatke o identiteti
in pravila avtorizacije, primerna za posamezno operacijo.

Odjemalec pošlje svoj ustvarjeni JWT lokalnemu obravnavalniku:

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

Nato preverite avtorizacijo za določeno orodje MCP.

### -3- Dodajte RBAC v MCP

Avtorizacija se bo morda morala razlikovati tudi glede na orodje, vir ali poziv. Ta
primer preverja obseg žetona, ne pa neposredno vloge. Sistem, ki temelji na vlogah, bi
potreboval tudi zaupanja vredno preslikavo vlog v dovoljenja. Python SDK omogoča dostop do
preverjenega žetona za dostop v obravnavalniku orodja:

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

Zgornji obravnavalnik TypeScript preverja `User.Read` za celotno končno točko; ne
izvaja avtorizacije za posamezna orodja. Pred
izvedbo katere koli operacije z višjimi pravicami dodajte preverjanje, specifično za zahtevo, namesto da se zanašate zgolj na
to preverjanje končne točke.

### Povzetek

V spodnjih nalogah preizkusite uporabo preverjanja pristnosti in obsega.

## Naloga 1: Ustvarite strežnik in odjemalca MCP, ki uporabljata poverilnico Bearer

Tukaj boste uporabili naučeno o pošiljanju poverilnic prek glav.

## Rešitev 1

[Rešitev 1](./code/README.md)

## Naloga 2: Nadgradite rešitev iz naloge 1 tako, da bo uporabljala JWT

Vzemite prvo rešitev, tokrat pa jo izboljšajmo. 

Lokalno fiksno poverilnico Bearer zamenjajte z vajo z JWT.

## Rešitev 2

[Rešitev 2](./solution/README.md)

## Izziv

Dodajte preverjanje obsega za posamezna orodja, kot je opisano v razdelku »Dodajte RBAC v MCP«. Za nadzor dostopa na podlagi
vlog določite in uveljavite tudi zaupanja vredno preslikavo vlog v dovoljenja.

## Povzetek

Ta lekcija predstavlja preverjanje pristnosti, avtorizacijo, žetone JSON Web Tokens (JWTs),
in nadzor dostopa na podlagi vlog (RBAC). Lokalni primeri so učni pripomočki,
ne pa nadomestilo za produkcijske kontrole identitete in avtorizacije.

Z lastnimi JWT-ji smo postavili trdne temelje, vendar se z rastjo usmerjamo k modelu identitete, ki temelji na standardih. Če sprejmemo ponudnika identitete, kot sta Entra ali Keycloak, lahko izdajanje, preverjanje in upravljanje življenjskega cikla žetonov prepustimo zaupanja vredni platformi — tako se lahko osredotočimo na logiko aplikacije in uporabniško izkušnjo.

Za to imamo bolj [napredno poglavje o Entri](../../05-AdvancedTopics/mcp-security-entra/README.md)

## Preverite svoje razumevanje

1. Kakšna je razlika med preverjanjem pristnosti in avtorizacijo?
2. Ali posedovanje žetona pomeni, da lahko klicatelj prikliče katero koli orodje?

Preverjanje pristnosti ugotovi, kdo je klicatelj. Avtorizacija določi, kaj
lahko ta klicatelj počne. Za vsako orodje preverite avtorizacijo; sam žeton ne
omogoča dostopa do vseh operacij.

## Kaj sledi

- Naslednje: [OAuth za MCP](../../05-AdvancedTopics/mcp-oauth2-demo/README.md),
  nato [Varnost Microsoft Entra](../../05-AdvancedTopics/mcp-security-entra/README.md).
- Izbirno: [Nastavite druge gostitelje MCP](../12-mcp-hosts/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Omejitev odgovornosti**:
Ta dokument je bil preveden z uporabo AI prevajalske storitve [Co-op Translator](https://github.com/Azure/co-op-translator). Čeprav si prizadevamo za natančnost, vas prosimo, da upoštevate, da avtomatizirani prevodi lahko vsebujejo napake ali netočnosti. Izvirni dokument v njegovem izvirnem jeziku je treba obravnavati kot avtoritativni vir. Za kritične informacije je priporočljiv strokovni človeški prevod. Ne odgovarjamo za morebitna nesporazume ali napačne interpretacije, ki izhajajo iz uporabe tega prevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->