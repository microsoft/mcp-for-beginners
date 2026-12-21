# Lihtne autentimine

See õppetund käsitleb [MCP spetsifikatsiooni 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Tase:** Kesktase. **Eeldatav kestus:** 60–120 minutit, seadistamisele kuluvat aega arvestamata.
**Eeldus:** [MCP turvalisus](../../02-Security/README.md) ja toimiv
kohalik MCP-server.

**Teekond:** [Eelmine: MCP turvalisus](../../02-Security/README.md) |
[Järgmine: MCP OAuth](../../05-AdvancedTopics/mcp-oauth2-demo/README.md).

See õppetund tutvustab mandaate ja pääsuloa valideerimist enne OAuthi
õppetundi. Autoriseerimisserver väljastab juurdepääsutõendeid; MCP-server on
ressursiserver, mis valideerib need enne juurdepääsu lubamist. Pythoni näide
vajab välist väljastajat. TypeScripti näited kasutavad kohalikke õppe-
mandaate ega ole täielik OAuthi teostus.

## Mida autentimine tähendab?

Auth on lühend sõnadest authentication ehk autentimine ja authorization ehk autoriseerimine. Põhimõtteliselt peame tegema kahte asja:

- **Autentimine** tuvastab päringu esitaja isiku.
- **Autoriseerimine**, selgitab välja, kas kasutajal peaks olema juurdepääs just neile konkreetsetele ressurssidele, mida ta taotleb, näiteks nendele tellimustele või toodetele, või kas tal on lubatud sisu lugeda, kuid mitte kustutada.

## Mandaadid: kuidas süsteemile oma isikut tõendame

Klient esitab serverile mandaadi. Näiteks võib see olla parool, API
võti või juurdepääsutõend. API-võti või kandjatõend ei pruugi tingimata tuvastada
konkreetset inimest.

See saadetakse päisega nimega „Authorization” nii:

```http
Authorization: Bearer secret123
```

See näitab kandjamandaati lihtsustatud näites, mitte HTTP Basicu autentimist. Basic kasutab teistsugust päise vormingut, `Authorization: Basic <base64(username:password)>`. Pärisrakenduses ära kunagi kõvakodeeri kumbagi tüüpi saladust. Üldine voog toimib järgmiselt:

Kasutaja küsib kliendilt andmeid. Klient saadab päringu ja oma
mandaadi serverile. Server tagastab kas andmed või vastab
koodiga 401, kui mandaat ei kehti.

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

Autentimiskiht kontrollib mandaate enne MCP-käsitleja käivitamist.
The [Pythoni harjutus](#-2--implement-a-middleware-for-the-server) seadistab
SDK nii, et see valideeriks väljastaja antud tõendeid ja nõuaks `Admin.Write` ulatust.
Samuti kontrollib see, et mandaatideta päring saaks vastuseks 401 väljakutse.
The [TypeScripti kliendiharjutus](#-3--send-web-request-with-credential-via-header)
saadab kohalikule õppeserverile kandjatõendi.

Pythoni lihtne näide nõuab selle asemel `mcp:read` ; küsi serveri nõutud ulatusega
tõendit.

Server lükkab puuduvad või kehtetud mandaadid tagasi vastusega 401. Kehtiv mandaat,
millega pole kaasas vajalikku õigust, võib saada vastuseks 403.

## Harjutus: autentimise teostamine

Rakendame nüüd õpitut. Siin on plaan:

Server

- Loo veebiserver ja MCP eksemplar.
- Rakenda serverile vahevara.

Klient 

- Saada päise kaudu veebipäring koos mandaadiga.

### -1- Veebiserveri ja MCP eksemplari loomine

> [!NOTE]
> TypeScripti näited kasutavad modulaarset SDK-d versiooniga 2.4.0 ning autentitud,
> iseseisvaid `2026-07-28` päringuid. Initsialiseerimise käepigistust
> ega protokolliseansi ID-d pole. Vaata
> [MCP muudatused: 2026-07-28 spetsifikatsioon](../../01-CoreConcepts/mcp-2026-07-28.md).

Esimese sammuna peame looma veebiserveri eksemplari ja MCP-serveri.

**Python**

Loo Pythoni SDK versiooni 2.3.0 autentimisliideste abil MCP-server
ja käivita selle olekuta HTTP-rakendus. Järgi
[lihtsa näite seadistusjuhendit](./code/basic/python/README.md) või
[lahenduse seadistusjuhendit](./solution/python/README.md) eraldi keskkonnas.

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

Selles koodis me:

- seadistame verifikaatori, nõutava ulatuse ja kaitstud ressursi metaandmed.
- Registreerime kella tööriista ning käivitame serveri loopback-aadressil, kontrollides Host- ja Origin-päiseid.

**TypeScript**

Loome siin MCP-serveri eksemplari.

```typescript
import { createMcpHandler, McpServer } from "@modelcontextprotocol/server";
import { toNodeHandler } from "@modelcontextprotocol/node";
```

Kasuta `createMcpHandler` selleks, et luua iga päringu jaoks uus server. Autendi päring enne selle edastamist `toNodeHandler`-ile; ära salvesta seansi transpordimehhanisme:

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

Käsitleja teenindab tänapäevaseid päringupõhiseid HTTP-päringuid. See ei algata seansse ega ava eraldiseisvaid GET-vooge.

Järgmisena valideeri saabuv mandaat enne MCP-päringute käsitlemist.

### -2- Serveri vahevara rakendamine

Autentimiskiht kontrollib `Authorization` päist enne, kui päring saab
loetleda tööriistu, lugeda ressurssi või kasutada mõnd muud MCP funktsiooni. Pythoni SDK
pakub seda kihti; TypeScripti näide kontrollib kohalikku tõendit ise.

**Python**

SDK pakub autentimiskihti. Kui server töötab, kontrolli
päringut, milles puudub `Authorization` päis:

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

Siin saadame teate 401 Unauthorized, sest kliendi autentimine ebaõnnestus.

Kehtetu mandaat peaks samuti tagastama vastuse 401 Unauthorized. Kehtiv mandaat,
millega pole kaasas vajalikku õigust, võib saada vastuseks 403 Forbidden. Seadista SDK verifikaator:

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

Lahenduses olev `JWTVerifier` teostus valideerib väljastaja,
auditooriumi, allkirja, aegumise ja nõutud väited väljastaja JWKS-i abil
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

Hoia mandaadid lähtekoodist väljas ning seadista usaldatud väljastaja ja
selle võtmed usaldatud juurutuskonfiguratsiooni kaudu.

**TypeScript**

Ülaltoodud Node'i HTTP-server kontrollib mandaate enne päringute edastamist.

Peame:

- kasutama päringumuutujat, et kontrollida edastatud mandaati `Authorization` atribuudis.
- Valideerima mandaadi ning selle kehtivuse korral laskma päringul jätkuda, et kliendi MCP-päring teeks vajaliku (näiteks loetleks tööriistu, loeks ressurssi või teeks midagi muud MCP-ga seotut).

Kõigepealt nõua käivitamisel serveripoolset õppetõendit:

```typescript
const token = process.env.MCP_TOKEN;
if (!token) throw new Error("Set MCP_TOKEN before starting the server");
```

Seejärel võrdle päringu mandaati ning lükka puuduv või kehtetu mandaat tagasi:

```typescript
const supplied = Buffer.from(req.headers.authorization ?? "");
if (supplied.length !== expected.length || !timingSafeEqual(supplied, expected)) {
  res.writeHead(401, { "WWW-Authenticate": 'Bearer realm="local-mcp-lesson"' }).end("Unauthorized");
  return;
}
```

Kehtetu mandaat tagastab vastuse 401. Kehtiv mandaat, millega pole toimingu jaoks piisavalt õigusi, tagastab vastuse 403.

Vastuvõetud päring jätkub MCP-käsitlejasse:

```typescript
// Only authenticated requests reach this adapter.
await handler(req, res);
```

Oleme seadistanud veebiserveri kasutama vahevara, mis kontrollib kliendi loodetavasti saadetud mandaati. Aga klient ise?

### -3- Veebipäringu saatmine päises oleva mandaadiga

Peame tagama, et klient saadab mandaadi päises. Kuna kasutame selleks MCP-klienti, peame välja selgitama, kuidas seda teha.

**Python**

Kliendis tuleb mandaat päises edasi anda nii:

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

Pane tähele, et täidame `headers` atribuudi HTTP-kliendis nii `headers={"Authorization": f"Bearer {token}"}`. Pythoni SDK-s 2.x seadistatakse päised, ajalõpud ja autentimine `httpx2.AsyncClient` objektil, mille edastad funktsioonile `streamable_http_client`.

**TypeScript**

Saame selle lahendada kahe sammuga:

1. Täida konfiguratsiooniobjekt meie mandaadiga.
2. Edasta konfiguratsiooniobjekt transpordile.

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

Ülal näed, kuidas pidime looma `options` objekti ja paigutama päised selle `requestInit` atribuudi alla.

TÄHTIS: Kuidas seda edasi täiustada? Praegusel teostusel on mõned probleemid. Esiteks on mandaadi niimoodi edastamine üsna riskantne, kui sul pole vähemalt HTTPS-i. Ka siis võidakse mandaat varastada, seega vajad süsteemi, kus saad tõendi hõlpsalt tühistada ning lisada kontrolle, näiteks kust maailmas päring tuleb ja kas päringuid tehakse liiga sageli (botilaadne käitumine). Lühidalt öeldes on murekohti väga palju. 

See kohalik näide on õppimise lähtepunkt, mitte valmis
autentimislahendus. Järgmisena uuri JSON Web Tokeni (JWT) vormingut ja
täiendavaid kontrolle, mida tõendipõhine lahendus vajab.

## JSON Web Tokenid (JWT)

JWT sisaldab väiteid ja on sageli allkirjastatud, et vastuvõtja saaks kontrollida selle
terviklust. Üksnes JWT ei autendi päringu esitajat ega taga turvalist
autoriseerimist:

- **Valideeri enne kasutamist.** Kontrolli allkirja, lubatud algoritmi, väljastajat,
  auditooriumi, aegumist ja muid sinu eeskirjades nõutud väiteid. Tõendi dekodeerimine
  ei tähenda selle valideerimist.
- **Piira juurdepääsu.** Kontrolli iga toimingu puhul ulatusi või rolle. Väited ei
  jõusta õigusi automaatselt ning allkirjastatud sisu pole tingimata
  krüpteeritud.
- **Kaitse mandaate.** Kasuta väljaspool kohalikku loopback-aadressi HTTPS-i, väldi tõendite
  jagamist ning kasuta rakendusele sobiva lühikese kehtivusajaga tõendeid.
- **Kavanda tühistamine.** Iseseisev tõend ei paku automaatselt
  tühistamist ega introspektsiooni. Need vajavad identiteedisüsteemi
  ja ressursiserveri tuge.

Identiteedipakkujad saavad tõendeid väljastada OAuthi ja OpenID Connecti
voogude osana. See kohalik harjutus näitab tõendite toimimist, mitte täielikku OAuthi voogu.

## JWT valideerimise uurimine

Kõige üldisemalt öeldes peame tegema järgmised muudatused:

- **Õppima JWT-tõendi koostama** ja panema selle valmis, et saata kliendilt serverile.
- **Valideerima JWT-tõendi**, ning selle kehtivuse korral lubama kliendile juurdepääsu meie ressurssidele.
- **Tõendi turvaline talletamine**. Kuidas me seda tõendit talletame.
- **Marsruutide kaitsmine**. Peame kaitsma marsruute; meie näites tuleb kaitsta nii marsruute kui ka konkreetseid MCP-funktsioone.
- **Kaalu tõendi uuendamist**. Tootmiskeskkonna identiteedisüsteem võib väljastada ja vahetada
  värskendustõendeid; see kohalik harjutus seda voogu ei rakenda.

### -1- JWT-tõendi koostamine

Kõigepealt koosneb JWT-tõend järgmistest osadest:

- **päis**, kasutatav algoritm ja tõendi tüüp.
- **sisu**, väited, näiteks sub (kasutaja või olem, keda tõend esindab. Autentimise puhul on see tavaliselt kasutaja ID), exp (aegumisaeg) role (roll)
- **allkiri**, mis on antud saladuse või privaatvõtmega.

Selleks peame koostama päise ja sisu ning nende abil kodeeritud tõendi.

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

Ülaltoodud koodis me:

- allkirjastasime tõendi algoritmiga RS256 ja genereeritud RSA privaatvõtmega.
- lisasime väljastaja, auditooriumi, subjekti, kliendi ID, ulatuse, väljastamisaja ja aegumise
  väited ning kontrollisime tõendit vastava avaliku võtmega.

**TypeScript**

JWT-tõendi koostamiseks vajame siin mõningaid sõltuvusi.
Järgi [TypeScripti lahenduse juhendit](./solution/typescript/README.md) seadistamiseks. Selle generaator asendab
ega väljasta tõendit `.env.token` ega muuda
-i. `.env`Ära jaga tõendit ega lisa faili versioonihaldusse.
POSIX-süsteemides piirab generaator uute ja olemasolevate tõendifailide õigused enne kirjutamist ainult omanikule.
Windowsis piira faili ACL-i ise;
POSIX-i režiimibitid ei kaitse Windowsi ACL-ide kaudu.

Sõltuvused

```sh

npm install jsonwebtoken
npm install --save-dev @types/jsonwebtoken
```

Nüüd, kui see on paigas, loome päise ja sisu ning nende põhjal kodeeritud tõendi.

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

See tõend on:

allkirjastatud HS256 abil
kehtib 1 tunni
sisaldab väiteid nagu sub, name, admin, iat ja exp.

### -2- Tõendi valideerimine

Peame tõendit ka valideerima. Seda tuleks teha serveris, et veenduda, kas kliendi saadetud tõend on tõepoolest kehtiv. Kontrollida tuleb paljusid asju, alates struktuuri valideerimisest kuni kehtivuse kontrollimiseni. Soovitatav on lisada ka kontrolle, mis kontrollivad, kas kasutaja on sinu süsteemis olemas ja muud sellist.

Tõendi valideerimiseks peame selle dekodeerima, et saaksime seda lugeda ja seejärel hakata kontrollima selle kehtivust:

**Python**

```python
# After defining demonstrate() from the JWT lab:
claims = demonstrate()
print(claims)
```

Funktsioon `demonstrate` kontrollib allkirja avaliku võtmega ja
kontrollib seadistatud väiteid. Valideerimise ebaõnnestumisel visatakse erind.

**TypeScript**

Siin tuleb kutsuda funktsiooni `jwt.verify` et saada tõendi dekodeeritud versioon, mida saame edasi analüüsida. Kui see kutse ebaõnnestub, tähendab see, et tõendi struktuur on vale või see ei kehti enam. 

```typescript
const claims = verifyToken(token);
if (!claims) throw new Error("Invalid or expired token");
```

MÄRKUS: nagu varem mainitud, peaksime tegema lisakontrolle, et veenduda, kas tõend viitab meie süsteemis olevale kasutajale ja kas kasutajal on õigused, mida tõend väidab tal olevat.

Järgmisena vaatame rollipõhist juurdepääsukontrolli ehk RBAC-i.

## Rollipõhise juurdepääsukontrolli lisamine

Mõte on selles, et eri rollidel on erinevad õigused. Näiteks eeldame, et administraator saab teha kõike, tavakasutaja saab lugeda ja/kirjutada ning külaline saab ainult lugeda. Seega on mõned võimalikud õigustasemed järgmised:

- Admin.Write 
- User.Read
- Guest.Read

Rollid ja OAuthi ulatused pole samad: identiteedisüsteem võib rollid ulatustega siduda,
kuid järgmised näited kontrollivad ulatusi ega rakenda sellist
seostamist. Kogu lõpp-punkti hõlmav kontroll kehtib kõigile päringutele; täpsem
autoriseerimine tuleb jõustada ka üksikute toimingute puhul.

**Python**

Varasem [verifikaatori seadistus](#-2--implement-a-middleware-for-the-server)
kasutab `required_scopes=["Admin.Write"]` kogu lõpp-punkti jaoks. Muuda seda
seadistust, et nõuda teistsugust ulatust. See ei kontrolli õigusi tööriistapõhiselt.

Käivita server kohalikult, kontrollides Host- ja Origin-päiseid:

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

See Node'i HTTP-käsitleja kontrollib tõendit enne iga päringu edastamist.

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

Käitleja kasutab `verifyToken`, seejärel kontrollib väikest kõvakodeeritud õppekasutajate
loendit ja `User.Read` ulatust. Pärisrakendus vajab usaldusväärseid identiteediandmeid
ning iga toimingu jaoks sobivaid autoriseerimisreegleid.

Klient saadab oma genereeritud JWT kohaliku käitleja juurde:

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

Järgmisena kontrolli konkreetse MCP-tööriista autoriseerimist.

### -3- Lisa MCP-le RBAC

Autoriseerimine võib tööriista, ressursi või viiba järgi samuti erineda. See
näide kontrollib loa ulatust, mitte otseselt rolli. Rollipõhine süsteem vajaks
ka usaldusväärset rollide ja õiguste vastendust. Pythoni SDK teeb
kontrollitud pääsutõendi tööriistakäitlejas kättesaadavaks:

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

Ülaltoodud TypeScripti käitleja kontrollib `User.Read` kogu lõpp-punkti jaoks; see
ei rakenda tööriistapõhist autoriseerimist. Enne mis tahes privilegeeritud toimingu
tegemist lisa päringupõhine kontroll, selle asemel et loota ainult
sellele lõpp-punkti kontrollile.

### Kokkuvõte

Proovi allolevates ülesannetes autentimise ja ulatuse kontrolle rakendada.

## Ülesanne 1: loo MCP-server ja klient, mis kasutavad bearer-tõendit

Siin rakendad õpitut päistes mandaatide saatmise kohta.

## Lahendus 1

[Lahendus 1](./code/README.md)

## Ülesanne 2: täienda 1. ülesande lahendust nii, et see kasutaks JWT-d

Võta esimene lahendus, kuid täiustame seda seekord. 

Asenda kohalik fikseeritud bearer-tõend JWT-harjutusega.

## Lahendus 2

[Lahendus 2](./solution/README.md)

## Väljakutse

Lisa tööriistapõhised ulatuse kontrollid, nagu jaotises „Lisa MCP-le RBAC“. Rollipõhise
juurdepääsukontrolli jaoks defineeri ja jõusta ka usaldusväärne rollide ja õiguste vastendus.

## Kokkuvõte

Selles õppetunnis tutvustatakse autentimist, autoriseerimist, JSON Web Tokeneid ((JWT-sid)),
ja rollipõhist juurdepääsukontrolli ((RBAC)). Kohalikud näited on õppematerjalid,
mitte tootmiskeskkonna identiteedi- ja autoriseerimiskontrollide asendajad.

Oleme loonud tugeva aluse kohandatud JWT-dega, kuid süsteemi skaleerides liigume standardipõhise identiteedimudeli poole. IdP, näiteks Entra või Keycloaki kasutuselevõtt võimaldab usaldusväärsel platvormil hallata meie eest tõendite väljastamist, valideerimist ja elutsüklit — nii saame keskenduda rakenduse loogikale ja kasutajakogemusele.

Selle kohta leiad [täpsema Entra peatüki](../../05-AdvancedTopics/mcp-security-entra/README.md)

## Kontrolli oma teadmisi

1. Mis vahe on autentimisel ja autoriseerimisel?
2. Kas tõendi omamine tähendab, et helistaja võib käivitada kõiki tööriistu?

Autentimine tuvastab, kes helistaja on. Autoriseerimine määrab, mida
see helistaja võib teha. Kontrolli autoriseerimist iga tööriista puhul; tõend üksi ei
anna juurdepääsu kõigile toimingutele.

## Mis järgmiseks

- Järgmisena: [OAuth MCP jaoks](../../05-AdvancedTopics/mcp-oauth2-demo/README.md),
  seejärel [Microsoft Entra turvalisus](../../05-AdvancedTopics/mcp-security-entra/README.md).
- Valikuline: [Muude MCP hostide seadistamine](../12-mcp-hosts/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Lahtiütlus**:
See dokument on tõlgitud kasutades AI tõlketeenust [Co-op Translator](https://github.com/Azure/co-op-translator). Kuigi me püüdleme täpsuse poole, palun pange tähele, et automatiseeritud tõlgetes võib esineda vigu või ebatäpsusi. Originaaldokument selle emakeeles tuleks pidada autoriteetseks allikaks. Olulise teabe puhul soovitatakse kasutada professionaalset inimtõlget. Me ei vastuta selle tõlkega seotud eksimustest või valesti mõistmistest.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->