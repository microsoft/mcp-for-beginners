# Jednoduché overovanie

Táto lekcia sa zameriava na [špecifikáciu MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Úroveň:** Stredne pokročilá. **Odhadovaný čas:** 60–120 minút bez započítania nastavenia.
**Predpoklad:** [Zabezpečenie MCP](../../02-Security/README.md) a funkčný
lokálny server MCP.

**Postup lekciami:** [Predchádzajúca: Zabezpečenie MCP](../../02-Security/README.md) |
[Nasledujúca: OAuth pre MCP](../../05-AdvancedTopics/mcp-oauth2-demo/README.md).

Táto lekcia predstavuje prihlasovacie údaje a overovanie tokenov pred lekciou
o OAuth. Autorizačný server vydáva prístupové tokeny; server MCP je
server prostriedkov, ktorý ich overuje pred udelením prístupu. Príklad v Pythone
vyžaduje externého vydavateľa. Príklady v TypeScripte používajú lokálne výukové
prihlasovacie údaje a nepredstavujú úplnú implementáciu OAuth.

## Čo myslíme pod pojmom overovanie?

„Auth“ je skratka pre autentifikáciu a autorizáciu. Ide o to, že musíme urobiť dve veci:

- **Autentifikácia** určuje identitu volajúceho.
- **Autorizácia**, je proces zisťovania, či má mať používateľ prístup ku konkrétnym prostriedkom, o ktoré žiada, napríklad k týmto objednávkam alebo produktom, prípadne či môže obsah čítať, ale nie odstraňovať.

## Prihlasovacie údaje: ako systému oznámime, kto sme

Klient predloží serveru prihlasovací údaj. Môže ísť napríklad o heslo, kľúč
API alebo prístupový token. Kľúč API alebo token typu bearer nemusí nevyhnutne identifikovať
konkrétnu osobu.

Posiela sa to v hlavičke s názvom „Authorization“, napríklad takto:

```http
Authorization: Bearer secret123
```

Toto je ukážka prihlasovacieho údaja typu bearer v zjednodušenom príklade, nie HTTP Basic autentifikácia. Pri Basic sa používa iný tvar hlavičky, `Authorization: Basic <base64(username:password)>`. V skutočnej aplikácii nikdy natvrdo nezapisujte do kódu ani jeden z týchto typov tajných údajov. Celkový postup potom funguje takto:

Používateľ požiada klienta o údaje. Klient odošle požiadavku spolu so svojím
prihlasovacím údajom na server. Server buď vráti údaje, alebo odpovie stavovým kódom
401, ak prihlasovací údaj nie je platný.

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

Vrstva autentifikácie kontroluje prihlasovacie údaje pred spustením obslužnej funkcie MCP.
Cvičenie v jazyku [Python](#-2--implement-a-middleware-for-the-server) nastaví
SDK tak, aby overovalo tokeny vydané vydavateľom a vyžadovalo rozsah `Admin.Write` scope.
Kontroluje tiež, či požiadavka bez prihlasovacích údajov dostane výzvu 401.
Cvičenie s klientom v jazyku [TypeScript](#-3--send-web-request-with-credential-via-header)
odosiela token typu bearer na lokálny výukový server.

Základná ukážka v Pythone vyžaduje `mcp:read` namiesto toho; požiadajte o token s
rozsahom, ktorý vyžaduje spustený server.

Server odmietne chýbajúce alebo neplatné prihlasovacie údaje so stavovým kódom 401. Platný prihlasovací údaj
bez potrebných oprávnení môže dostať odpoveď 403.

## Cvičenie: Implementácia autentifikácie

Využime naše poznatky a skúsme ju implementovať. Tu je plán:

Server

- Vytvorte webový server a inštanciu MCP.
- Implementujte middleware pre server.

Klient 

- Odošlite webovú požiadavku s prihlasovacím údajom v hlavičke.

### -1- Vytvorenie webového servera a inštancie MCP

> [!NOTE]
> Príklady v TypeScripte používajú modulárne SDK 2.4.0 s autentifikovanými,
> samostatnými `2026-07-28` požiadavkami. Nepoužíva sa inicializačné podanie rúk
> ani ID relácie protokolu. Pozrite si
> [Čo sa zmenilo v MCP: špecifikácia z 2026-07-28](../../01-CoreConcepts/mcp-2026-07-28.md).

V prvom kroku musíme vytvoriť inštanciu webového servera a server MCP.

**Python**

Vytvorte server MCP pomocou rozhraní autentifikácie SDK pre Python 2.3.0
a spustite jeho bezstavovú HTTP aplikáciu. Postupujte podľa
[nastavenia základnej ukážky](./code/basic/python/README.md) alebo
[nastavenia riešenia](./solution/python/README.md) v samostatnom prostredí.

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

V tomto kóde:

- Nakonfigurujeme overovač, požadovaný rozsah a metadáta chráneného prostriedku.
- Zaregistrujeme nástroj hodín a spustíme server na slučkovej adrese so kontrolami Host a Origin.

**TypeScript**

Tu vytvoríme inštanciu servera MCP.

```typescript
import { createMcpHandler, McpServer } from "@modelcontextprotocol/server";
import { toNodeHandler } from "@modelcontextprotocol/node";
```

Použite `createMcpHandler` na vytvorenie nového servera pre každú požiadavku. Pred jej odovzdaním overte autentifikáciu `toNodeHandler`; neukladajte prenosy relácií:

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

Obslužná funkcia poskytuje moderné HTTP spracovanie pre každú požiadavku. Neinicializuje relácie ani neotvára samostatné prúdy GET.

Ďalej pred spracovaním požiadaviek MCP overte prichádzajúci prihlasovací údaj.

### -2- Implementácia middleware pre server

Vrstva autentifikácie kontroluje hlavičku `Authorization` predtým, než požiadavka
môže vypísať nástroje, načítať prostriedok alebo zavolať inú funkciu MCP. SDK pre Python
poskytuje túto vrstvu; príklad v TypeScripte vykonáva vlastnú lokálnu kontrolu tokenu.

**Python**

SDK poskytuje vrstvu autentifikácie. Keď je server spustený, skontrolujte
požiadavku, v ktorej chýba `Authorization` hlavička:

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

Tu odošleme správu 401 Unauthorized, pretože klientovi zlyhala autentifikácia.

Neplatný prihlasovací údaj by mal tiež vrátiť 401 Unauthorized. Platný prihlasovací údaj
bez potrebného oprávnenia môže dostať 403 Forbidden. Nakonfigurujte overovač SDK:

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

Implementácia `JWTVerifier` v riešení overuje vydavateľa,
publikum, podpis, platnosť a požadované deklarácie pomocou JWKS vydavateľa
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

Neukladajte prihlasovacie údaje do zdrojového kódu; dôveryhodného vydavateľa a
jeho kľúče nastavte prostredníctvom dôveryhodnej konfigurácie nasadenia.

**TypeScript**

Vyššie uvedený HTTP server pre Node kontroluje prihlasovacie údaje pred odovzdaním požiadaviek ďalej.

Musíme:

- Skontrolovať premennú požiadavky a overiť odovzdaný prihlasovací údaj vo `Authorization` vlastnosti.
- Overiť prihlasovací údaj a v prípade úspechu pokračovať v spracovaní požiadavky klienta MCP podľa očakávania (napríklad vypísať nástroje, načítať prostriedok alebo vykonať inú operáciu MCP).

Najprv pri spustení vyžadujte výukový token na strane servera:

```typescript
const token = process.env.MCP_TOKEN;
if (!token) throw new Error("Set MCP_TOKEN before starting the server");
```

Potom porovnajte prihlasovací údaj v požiadavke a odmietnite chýbajúci alebo neplatný údaj:

```typescript
const supplied = Buffer.from(req.headers.authorization ?? "");
if (supplied.length !== expected.length || !timingSafeEqual(supplied, expected)) {
  res.writeHead(401, { "WWW-Authenticate": 'Bearer realm="local-mcp-lesson"' }).end("Unauthorized");
  return;
}
```

Neplatný prihlasovací údaj vráti 401. Platný prihlasovací údaj s nedostatočným oprávnením na danú operáciu vráti 403.

Prijatá požiadavka pokračuje do obslužnej funkcie MCP:

```typescript
// Only authenticated requests reach this adapter.
await handler(req, res);
```

Nastavili sme webový server tak, aby prijímal middleware kontrolujúci prihlasovací údaj, ktorý nám, dúfajme, posiela klient. A čo samotný klient?

### -3- Odoslanie webovej požiadavky s prihlasovacím údajom v hlavičke

Musíme sa uistiť, že klient odovzdáva prihlasovací údaj v hlavičke. Keďže na to použijeme klienta MCP, musíme zistiť, ako sa to robí.

**Python**

V prípade klienta musíme odovzdať hlavičku s naším prihlasovacím údajom, napríklad takto:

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

Všimnite si, ako nastavujeme `headers` vlastnosť klienta HTTP, napríklad takto `headers={"Authorization": f"Bearer {token}"}`. V SDK pre Python 2.x sa hlavičky, časové limity a autentifikácia nastavujú v objekte `httpx2.AsyncClient` ktorý odovzdáte do `streamable_http_client`.

**TypeScript**

Môžeme to vyriešiť v dvoch krokoch:

1. Vyplňte konfiguračný objekt naším prihlasovacím údajom.
2. Odovzdajte konfiguračný objekt transportu.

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

Vyššie vidíte, ako sme museli vytvoriť objekt `options` a vložiť naše hlavičky pod `requestInit` vlastnosť.

DÔLEŽITÉ: Ako to však môžeme zlepšiť? Súčasná implementácia má niekoľko problémov. Po prvé, odovzdávať prihlasovací údaj takto je dosť riskantné, ak nemáte aspoň HTTPS. Aj vtedy môže byť prihlasovací údaj ukradnutý, preto potrebujete systém, v ktorom môžete token jednoducho zneplatniť a pridať ďalšie kontroly, napríklad odkiaľ na svete požiadavka prichádza a či sa neposiela príliš často (správanie podobné botovi), skrátka je tu celý rad problémov, ktoré treba zvážiť. 

Tento lokálny príklad je východiskovým bodom na učenie, nie návrhom produkčnej
autentifikácie. Ďalej preskúmajte formát JSON Web Token (JWT) a
ďalšie kontroly, ktoré návrh založený na tokenoch vyžaduje.

## JSON Web Tokeny (JWT)

JWT obsahuje deklarácie a často je podpísaný, aby príjemca mohol overiť jeho
integritu. Samotný JWT neautentifikuje volajúceho ani nezaručuje bezpečnú
autorizáciu:

- **Overte pred použitím.** Skontrolujte podpis, povolený algoritmus, vydavateľa,
  publikum, platnosť a všetky ďalšie deklarácie vyžadované vašimi zásadami. Dekódovanie tokenu
  nie je jeho overením.
- **Obmedzte prístup.** Pre každú operáciu kontrolujte rozsahy alebo roly. Deklarácie
  oprávnenia nevynucujú automaticky a podpísaný obsah nemusí byť nevyhnutne
  zašifrovaný.
- **Chráňte prihlasovacie údaje.** Mimo lokálnej slučkovej adresy používajte HTTPS, nezdieľajte
  tokeny a nastavte ich krátku platnosť zodpovedajúcu aplikácii.
- **Naplánujte zneplatňovanie.** Samostatný token automaticky neposkytuje možnosť
  zneplatnenia ani introspekcie. Vyžaduje sa na to podpora systému identít
  a servera prostriedkov.

Poskytovatelia identít môžu vydávať tokeny v rámci postupov OAuth a OpenID Connect.
Toto lokálne cvičenie ukazuje fungovanie tokenov, nie úplný postup OAuth.

## Preskúmanie overovania JWT

Na vysokej úrovni teda musíme vykonať tieto zmeny:

- **Naučiť sa vytvoriť token JWT** a pripraviť ho na odoslanie z klienta na server.
- **Overiť token JWT**, a v prípade úspechu umožniť klientovi prístup k našim prostriedkom.
- **Bezpečné ukladanie tokenov**. Ako tento token ukladáme.
- **Chrániť trasy**. Musíme chrániť trasy; v našom prípade potrebujeme chrániť trasy aj konkrétne funkcie MCP.
- **Zvážiť obnovovanie tokenov**. Produkčný systém identít môže vydávať a obmieňať
  obnovovacie tokeny; toto lokálne cvičenie tento postup neimplementuje.

### -1- Vytvorenie tokenu JWT

Token JWT sa skladá z týchto častí:

- **hlavička**, použitý algoritmus a typ tokenu.
- **údajová časť**, deklarácie, napríklad sub (používateľ alebo entita, ktorú token zastupuje. V scenári autentifikácie ide zvyčajne o ID používateľa), exp (čas, kedy vyprší jeho platnosť) rola (rola)
- **podpis**, podpísaný tajným alebo súkromným kľúčom.

Budeme teda musieť vytvoriť hlavičku, údajovú časť a zakódovaný token.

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

V kóde vyššie sme:

- Podpísali token pomocou RS256 a vygenerovaného súkromného kľúča RSA.
- Pridali deklarácie vydavateľa, publika, predmetu, ID klienta, rozsahu, času vydania a platnosti
  a potom token overili pomocou zodpovedajúceho verejného kľúča.

**TypeScript**

Tu budeme potrebovať niekoľko závislostí, ktoré nám pomôžu vytvoriť token JWT.
Postupujte podľa [návodu k riešeniu v TypeScripte](./solution/typescript/README.md) pre
nastavenie. Jeho generátor nahradí `.env.token` bez vypísania tokenu alebo
úpravy `.env`. Nezdieľajte token ani neukladajte súbor do systému správy verzií.
V systémoch POSIX generátor pred zápisom obmedzí prístup k novým aj existujúcim súborom s tokenmi len na vlastníka. V systéme Windows obmedzte prístupové riadenie súboru sami;
bity režimu POSIX neposkytujú ochranu prostredníctvom ACL systému Windows.
Závislosti

Teraz, keď máme všetko pripravené, vytvorme hlavičku a údajovú časť a z nich zakódovaný token.

```sh

npm install jsonwebtoken
npm install --save-dev @types/jsonwebtoken
```

Tento token je:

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

Podpísaný pomocou HS256

Platný 1 hodinu
Obsahuje deklarácie ako sub, name, admin, iat a exp.
-2- Overenie tokenu

### Budeme musieť token aj overiť. Mali by sme to robiť na serveri, aby sme sa uistili, že to, čo nám klient posiela, je skutočne platné. Mali by sme vykonať množstvo kontrol, od overenia štruktúry až po overenie platnosti. Odporúčame vám pridať aj ďalšie kontroly, napríklad overiť, či je používateľ v systéme a podobne.

Na overenie tokenu ho musíme dekódovať, aby sme si ho mohli prečítať, a potom začať kontrolovať jeho platnosť:

Python

**Funkcia**

```python
# After defining demonstrate() from the JWT lab:
claims = demonstrate()
print(claims)
```

overuje podpis pomocou verejného kľúča a `demonstrate` kontroluje nakonfigurované deklarácie. Pri zlyhaní overenia vyvolá výnimku.
TypeScript

**Tu musíme zavolať**

na získanie dekódovanej verzie tokenu, ktorú môžeme ďalej analyzovať. Ak toto volanie zlyhá, znamená to, že štruktúra tokenu je nesprávna alebo že jeho platnosť už vypršala. `jwt.verify` POZNÁMKA: Ako už bolo spomenuté, mali by sme vykonať ďalšie kontroly, aby sme sa uistili, že token odkazuje na používateľa v našom systéme a že používateľ má oprávnenia, ktoré mu token prisudzuje. 

```typescript
const claims = verifyToken(token);
if (!claims) throw new Error("Invalid or expired token");
```

Ďalej sa pozrime na riadenie prístupu na základe rolí, známe aj ako RBAC.

Pridanie riadenia prístupu na základe rolí

## Ide o to, že chceme vyjadriť, že rôzne roly majú rôzne oprávnenia. Predpokladajme napríklad, že správca môže robiť všetko, bežný používateľ môže čítať

aj zapisovať a hosť môže iba čítať. Tu sú teda niektoré možné úrovne oprávnení:/Admin.Write

- User.Read 
- Guest.Read
- Roly a rozsahy OAuth nie sú to isté: systém identít môže mapovať roly na

rozsahy, ale nasledujúce príklady kontrolujú rozsahy a toto mapovanie neimplementujú.
Kontrola platná pre celý koncový bod sa uplatňuje na každú požiadavku; podrobnejšiu
autorizáciu treba vynucovať aj pre jednotlivé operácie.
Python

**Nastavenie overovača**

z predchádzajúcej časti [používa](#-2--implement-a-middleware-for-the-server)
pre celý koncový bod. Zmeňte toto `required_scopes=["Admin.Write"]` nastavenie, aby vyžadovalo iný rozsah. Nejde o kontrolu oprávnení pre jednotlivé nástroje.
Spustite server lokálne s overovaním Host a Origin:

TypeScript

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

**Tento HTTP obslužný program pre Node kontroluje token pred odovzdaním každej požiadavky ďalej.**

Doplnok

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

Obslužná funkcia používa `verifyToken`, a potom kontroluje malý natvrdo zakódovaný zoznam používateľov na účely výučby
zoznam a `User.Read` rozsah. Skutočná aplikácia potrebuje dôveryhodné údaje o identite
a pravidlá autorizácie vhodné pre každú operáciu.

Klient odošle svoj vygenerovaný JWT lokálnej obslužnej funkcii:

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

Ďalej skontrolujte autorizáciu pre konkrétny nástroj MCP.

### -3- Pridanie RBAC do MCP

Autorizácia sa môže líšiť aj podľa nástroja, zdroja alebo výzvy. Tento
príklad kontroluje rozsah tokenu, nie priamo rolu. Systém založený na rolách by
potreboval aj dôveryhodné mapovanie rolí na oprávnenia. Python SDK sprístupňuje
overený prístupový token v obslužnej funkcii nástroja:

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

Obslužná funkcia v TypeScripte uvedená vyššie kontroluje `User.Read` pre celý koncový bod; neimplementuje
autorizáciu pre jednotlivé nástroje. Pred vykonaním akejkoľvek privilegovanej operácie pridajte kontrolu špecifickú pre požiadavku namiesto toho, aby ste sa spoliehali
iba na túto kontrolu koncového bodu.
samotnú.

### Zhrnutie

Vyskúšajte si uplatniť kontroly autentifikácie a rozsahu v nasledujúcich zadaniach.

## Zadanie 1: Vytvorte server a klienta MCP s poverením typu bearer

Tu využijete to, čo ste sa naučili o odosielaní poverení v hlavičkách.

## Riešenie 1

[Riešenie 1](./code/README.md)

## Zadanie 2: Aktualizujte riešenie zo Zadania 1 tak, aby používalo JWT

Použite prvé riešenie, ale tentoraz ho vylepšime. 

Nahraďte lokálne pevne nastavené poverenie typu bearer cvičením s JWT.

## Riešenie 2

[Riešenie 2](./solution/README.md)

## Výzva

Pridajte kontroly rozsahu pre jednotlivé nástroje, ako je to uvedené v časti „Pridanie RBAC do MCP“. Pri riadení prístupu
založenom na rolách tiež definujte a vynucujte dôveryhodné mapovanie rolí na oprávnenia.

## Zhrnutie

Táto lekcia predstavuje autentifikáciu, autorizáciu, JSON Web Tokeny (JWT),
a riadenie prístupu založené na rolách (RBAC). Miestne príklady sú výukové nástroje,
nie náhradou za produkčné riadenie identity a autorizácie.

Vytvorili sme pevný základ pomocou vlastných JWT, ale s rastúcim rozsahom prechádzame k modelu identity založenému na štandardoch. Použitie poskytovateľa identity, ako sú Entra alebo Keycloak, nám umožňuje preniesť vydávanie, overovanie a správu životného cyklu tokenov na dôveryhodnú platformu — a sústrediť sa tak na logiku aplikácie a používateľskú skúsenosť.

Na tento účel máme [pokročilejšiu kapitolu o Entra](../../05-AdvancedTopics/mcp-security-entra/README.md)

## Overte si, čo ste sa naučili

1. Aký je rozdiel medzi autentifikáciou a autorizáciou?
2. Znamená vlastníctvo tokenu, že volajúci môže vyvolať každý nástroj?

Autentifikácia určuje, kto je volajúci. Autorizácia rozhoduje o tom, čo
môže daný volajúci robiť. Kontrolujte autorizáciu pre každý nástroj; samotný token
neudeľuje prístup ku každej operácii.

## Čo ďalej

- Ďalej: [OAuth pre MCP](../../05-AdvancedTopics/mcp-oauth2-demo/README.md),
  a potom [zabezpečenie Microsoft Entra](../../05-AdvancedTopics/mcp-security-entra/README.md).
- Voliteľné: [Nastavte ďalších hostiteľov MCP](../12-mcp-hosts/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->