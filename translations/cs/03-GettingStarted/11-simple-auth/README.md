# Jednoduché ověřování

Tato lekce se zaměřuje na [specifikaci MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Úroveň:** Středně pokročilá. **Odhadovaná doba:** 60–120 minut bez času na přípravu.
**Předpoklad:** [Zabezpečení MCP](../../02-Security/README.md) a funkční
lokální server MCP.

**Postup:** [Předchozí: Zabezpečení MCP](../../02-Security/README.md) |
[Další: OAuth pro MCP](../../05-AdvancedTopics/mcp-oauth2-demo/README.md).

Tato lekce představuje přihlašovací údaje a ověřování tokenů před lekcí
OAuth. Autorizační server vydává přístupové tokeny; server MCP je
server prostředků, který je před udělením přístupu ověřuje. Příklad v Pythonu
vyžaduje externího vydavatele. Příklady v TypeScriptu používají místní výukové
přihlašovací údaje a nepředstavují úplnou implementaci OAuth.

## Co rozumíme ověřováním?

Auth je zkratka pro autentizaci a autorizaci. Jde o to, že musíme udělat dvě věci:

- **Autentizace** určuje identitu volajícího.
- **Autorizace**, je proces zjišťování, zda má uživatel mít přístup ke konkrétním prostředkům, které požaduje, například k těmto objednávkám nebo produktům, případně zda smí obsah číst, ale ne mazat.

## Přihlašovací údaje: jak systému sdělíme, kdo jsme

Klient předloží serveru přihlašovací údaj. Příkladem je heslo, klíč API
nebo přístupový token. Klíč API ani bearer token nemusí nutně určovat
konkrétní osobu.

Odesílá se v hlavičce nazvané „Authorization“, například takto:

```http
Authorization: Bearer secret123
```

Toto ukazuje bearer přihlašovací údaj v jednoduchém příkladu, nikoli ověřování HTTP Basic. Basic používá jiný formát hlavičky, `Authorization: Basic <base64(username:password)>`. V reálné aplikaci nikdy natvrdo nezapisujte žádný z těchto tajných údajů. Celkový postup pak funguje takto:

Uživatel požádá klienta o data. Klient odešle požadavek a své
přihlašovací údaje serveru. Server buď vrátí data, nebo odpoví chybou
401, pokud přihlašovací údaj není platný.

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

Vrstva autentizace ověří přihlašovací údaje před spuštěním obslužné rutiny MCP.
Cvičení v [Pythonu](#-2--implement-a-middleware-for-the-server) konfiguruje
SDK tak, aby ověřovalo tokeny od vydavatele a vyžadovalo oprávnění `Admin.Write` scope.
Ověřuje také, že požadavek bez přihlašovacích údajů obdrží výzvu 401.
Cvičení v [klientovi TypeScript](#-3--send-web-request-with-credential-via-header)
odesílá bearer token místnímu výukovému serveru.

Základní ukázka v Pythonu vyžaduje `mcp:read` ; požádejte o token s oprávněním
scope, které vyžaduje spuštěný server.

Server odmítá chybějící nebo neplatné přihlašovací údaje kódem 401. Platný údaj
bez potřebných oprávnění může obdržet kód 403.

## Cvičení: Implementace autentizace

Využijme své znalosti a zkusme ji implementovat. Tady je plán:

Server

- Vytvořte webový server a instanci MCP.
- Implementujte middleware serveru.

Klient 

- Odešlete webový požadavek s přihlašovacím údajem v hlavičce.

### -1- Vytvoření webového serveru a instance MCP

> [!NOTE]
> Příklady v TypeScriptu používají modulární SDK 2.4.0 s autentizovanými,
> samostatnými `2026-07-28` požadavky. Neprobíhá žádná inicializační výměna ani
> ID protokolové relace. Viz
> [Co se změnilo v MCP: specifikace 2026-07-28](../../01-CoreConcepts/mcp-2026-07-28.md).

V prvním kroku musíme vytvořit instanci webového serveru a server MCP.

**Python**

Vytvořte server MCP pomocí autentizačních rozhraní Python SDK 2.3.0
a spusťte jeho bezstavovou HTTP aplikaci. Postupujte podle
[nastavení základní ukázky](./code/basic/python/README.md) nebo
[nastavení řešení](./solution/python/README.md) v samostatném prostředí.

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

V tomto kódu:

- Nakonfigurujeme ověřovatel, požadované oprávnění a metadata chráněného prostředku.
- Zaregistrujeme nástroj pro práci s hodinami a spustíme server na loopbacku s kontrolami Host a Origin.

**TypeScript**

Zde vytvoříme instanci serveru MCP.

```typescript
import { createMcpHandler, McpServer } from "@modelcontextprotocol/server";
import { toNodeHandler } from "@modelcontextprotocol/node";
```

Použijte `createMcpHandler` k vytvoření nového serveru pro každý požadavek. Před předáním požadavku `toNodeHandler`proveďte autentizaci; neukládejte přenosy relací:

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

Obslužná rutina zpracovává moderní HTTP požadavky po jednom. Neinicializuje relace ani neotevírá samostatné streamy GET.

Dále ověřte příchozí přihlašovací údaj před zpracováním požadavků MCP.

### -2- Implementace middleware serveru

Vrstva autentizace kontroluje hlavičku `Authorization` předtím, než požadavek
může vypsat nástroje, přečíst prostředek nebo zavolat jinou funkci MCP. Python SDK
tuto vrstvu poskytuje; příklad v TypeScriptu provádí vlastní místní kontrolu tokenu.

**Python**

SDK zajišťuje vrstvu autentizace. Po spuštění serveru zkontrolujte
požadavek, ve kterém chybí hlavička `Authorization` :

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

Zde odešleme zprávu 401 Unauthorized, protože klient neprošel autentizací.

Neplatný přihlašovací údaj by měl také vrátit 401 Unauthorized. Platný údaj
bez potřebných oprávnění může obdržet 403 Forbidden. Nakonfigurujte ověřovatel SDK:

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

Implementace `JWTVerifier` v řešení ověřuje vydavatele,
publikum, podpis, dobu platnosti a požadovaná tvrzení pomocí JWKS vydavatele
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

Neukládejte přihlašovací údaje do zdrojového kódu a důvěryhodného vydavatele i
jeho klíče konfigurujte pomocí důvěryhodné konfigurace nasazení.

**TypeScript**

Výše uvedený HTTP server Node kontroluje přihlašovací údaje před předáním požadavků.

Musíme:

- Použít proměnnou request ke kontrole předaného přihlašovacího údaje ve vlastnosti `Authorization` .
- Ověřit přihlašovací údaj, a pokud je platný, nechat požadavek pokračovat, aby klientský požadavek MCP provedl, co má (například vypsal nástroje, přečetl prostředek nebo provedl jinou operaci MCP).

Nejprve při spuštění vyžadujte výukový token na straně serveru:

```typescript
const token = process.env.MCP_TOKEN;
if (!token) throw new Error("Set MCP_TOKEN before starting the server");
```

Dále porovnejte přihlašovací údaj v požadavku a odmítněte chybějící nebo neplatný:

```typescript
const supplied = Buffer.from(req.headers.authorization ?? "");
if (supplied.length !== expected.length || !timingSafeEqual(supplied, expected)) {
  res.writeHead(401, { "WWW-Authenticate": 'Bearer realm="local-mcp-lesson"' }).end("Unauthorized");
  return;
}
```

Neplatný přihlašovací údaj vrací 401. Platný údaj s nedostatečnými oprávněními pro danou operaci vrací 403.

Přijatý požadavek pokračuje do obslužné rutiny MCP:

```typescript
// Only authenticated requests reach this adapter.
await handler(req, res);
```

Nastavili jsme webový server tak, aby přijímal middleware kontrolující přihlašovací údaj, který nám klient snad posílá. A co samotný klient?

### -3- Odeslání webového požadavku s přihlašovacím údajem v hlavičce

Musíme zajistit, aby klient předával přihlašovací údaj v hlavičce. Protože k tomu použijeme klienta MCP, musíme zjistit, jak se to dělá.

**Python**

V případě klienta musíme předat hlavičku s naším přihlašovacím údajem, například takto:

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

Všimněte si, jak naplníme vlastnost `headers` klienta HTTP, například takto `headers={"Authorization": f"Bearer {token}"}`. V Python SDK 2.x se hlavičky, časové limity a autentizace konfigurují na objektu `httpx2.AsyncClient` , který předáte do `streamable_http_client`.

**TypeScript**

Můžeme to vyřešit ve dvou krocích:

1. Naplňte konfigurační objekt naším přihlašovacím údajem.
2. Předejte konfigurační objekt přenosu.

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

Výše vidíte, že jsme museli vytvořit objekt `options` a umístit naše hlavičky pod vlastnost `requestInit` .

DŮLEŽITÉ: Jak to můžeme vylepšit? Současná implementace má několik problémů. Především je předávání přihlašovacího údaje tímto způsobem značně riskantní, pokud nepoužíváte alespoň HTTPS. I tak může být údaj odcizen, proto potřebujete systém, který umožňuje token snadno zneplatnit a přidat další kontroly, například odkud na světě požadavek přichází nebo zda se neopakuje příliš často (chování podobné robotům), zkrátka je třeba řešit celou řadu věcí. 

Tento místní příklad je výchozím bodem pro výuku, nikoli návrhem
produkční autentizace. Dále prozkoumejte formát JSON Web Token (JWT) a
další kontroly, které návrh založený na tokenech vyžaduje.

## JSON Web Tokeny (JWT)

JWT obsahuje tvrzení a často je podepsán, aby příjemce mohl ověřit jeho
integritu. Samotný JWT neautentizuje volajícího ani nezaručuje bezpečnou
autorizaci:

- **Před použitím ověřte.** podpis, povolený algoritmus, vydavatele,
  publikum, dobu platnosti a všechna další tvrzení vyžadovaná vaší zásadou. Dekódování tokenu
  není ověřením jeho platnosti.
- **Omezte přístup.** Kontrolujte oprávnění nebo role pro každou operaci. Tvrzení
  oprávnění nevynucují automaticky a podepsaná datová část nemusí být nutně
  zašifrována.
- **Chraňte přihlašovací údaje.** Mimo místní loopback používejte HTTPS, nesdílejte
  tokeny a nastavte dobu platnosti odpovídající aplikaci.
- **Naplánujte zneplatnění.** Samostatný token automaticky neposkytuje
  možnost zneplatnění ani introspekce. K tomu je zapotřebí podpora systému identity
  a serveru prostředků.

Poskytovatelé identity mohou vydávat tokeny v rámci toků OAuth a OpenID Connect.
Toto místní cvičení ukazuje práci s tokeny, nikoli úplný tok OAuth.

## Zkoumání ověřování JWT

Z nadhledu musíme provést tyto změny:

- **Naučit se vytvořit token JWT** a připravit ho k odeslání z klienta na server.
- **Ověřit token JWT**, a pokud je platný, umožnit klientovi přístup k našim prostředkům.
- **Bezpečné ukládání tokenů**. Jak tento token ukládat.
- **Ochrana cest**. Musíme chránit cesty; v našem případě konkrétní cesty a funkce MCP.
- **Zvažte obnovování tokenu**. Produkční systém identity může vydávat a obměňovat
  obnovovací tokeny; toto místní cvičení tento tok neimplementuje.

### -1- Vytvoření tokenu JWT

Nejprve se podívejme na části tokenu JWT:

- **hlavička**, použitý algoritmus a typ tokenu.
- **datová část**, tvrzení, například sub (uživatel nebo entita, kterou token zastupuje. V případě autentizace jde obvykle o ID uživatele), exp (kdy vyprší jeho platnost) role (daná role)
- **podpis**, podepsaný tajným nebo soukromým klíčem.

Budeme tedy muset sestavit hlavičku a datovou část a vytvořit z nich zakódovaný token.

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

Ve výše uvedeném kódu jsme:

- Podepsali token pomocí RS256 a vygenerovaného soukromého klíče RSA.
- Přidali tvrzení issuer, audience, subject, client ID, scope, issue time a expiry
  a poté token ověřili pomocí odpovídajícího veřejného klíče.

**TypeScript**

Zde budeme potřebovat několik závislostí, které nám pomohou vytvořit token JWT.
Postupujte podle [průvodce řešením v TypeScriptu](./solution/typescript/README.md) a proveďte
nastavení. Generátor nahrazuje `.env.token` aniž by token vypisoval nebo
upravoval `.env`. Token nesdílejte ani soubor nezařazujte do systému správy verzí.
V systémech POSIX generátor před zápisem nastaví u nových i existujících souborů tokenů přístup pouze pro
vlastníka. V systému Windows sami omezte seznam řízení přístupu souboru;
bity režimu POSIX neposkytují ochranu prostřednictvím ACL systému Windows.

Závislosti

```sh

npm install jsonwebtoken
npm install --save-dev @types/jsonwebtoken
```

Teď, když to máme připravené, vytvořme hlavičku a datovou část a z nich zakódovaný token.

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

Tento token je:

Podepsaný pomocí HS256
Platný po dobu 1 hodiny
Obsahuje tvrzení jako sub, name, admin, iat a exp.

### -2- Ověření tokenu

Budeme také muset token ověřit. To bychom měli dělat na serveru, abychom se ujistili, že údaje, které nám klient posílá, jsou skutečně platné. Je třeba provést řadu kontrol, od ověření struktury až po ověření platnosti. Doporučujeme také přidat další kontroly, například ověřit, zda je uživatel ve vašem systému.

Abychom token ověřili, musíme ho dekódovat, přečíst a poté začít kontrolovat jeho platnost:

**Python**

```python
# After defining demonstrate() from the JWT lab:
claims = demonstrate()
print(claims)
```

Funkce `demonstrate` ověřuje podpis pomocí veřejného klíče a
kontroluje nakonfigurovaná tvrzení. Při neúspěšném ověření vyvolá výjimku.

**TypeScript**

Zde musíme zavolat `jwt.verify` a získat dekódovanou verzi tokenu, kterou můžeme dále analyzovat. Pokud volání selže, znamená to, že struktura tokenu není správná nebo že už není platný. 

```typescript
const claims = verifyToken(token);
if (!claims) throw new Error("Invalid or expired token");
```

POZNÁMKA: Jak už bylo uvedeno, měli bychom provést další kontroly a ověřit, zda token odkazuje na uživatele v našem systému a zda má uživatel oprávnění, která token uvádí.

Dále se podíváme na řízení přístupu na základě rolí, známé také jako RBAC.

## Přidání řízení přístupu na základě rolí

Jde o to, že chceme vyjádřit, že různé role mají různá oprávnění. Předpokládejme například, že správce může dělat cokoli, běžný uživatel může číst/i zapisovat a host může pouze číst. Zde jsou tedy některé možné úrovně oprávnění:

- Admin.Write 
- User.Read
- Guest.Read

Role a rozsahy OAuth nejsou totéž: systém identity může role namapovat na
rozsahy, ale následující příklady kontrolují rozsahy, místo aby toto mapování
implementovaly. Kontrola na úrovni koncového bodu se vztahuje na každý požadavek; jemnější
autorizaci je třeba vynucovat také pro jednotlivé operace.

**Python**

Konfigurace [ověřovatele z předchozí části](#-2--implement-a-middleware-for-the-server)
používá `required_scopes=["Admin.Write"]` pro celý koncový bod. Změňte toto
nastavení a vyžadujte jiný rozsah. Nejde o kontrolu oprávnění pro jednotlivé nástroje.

Spusťte server místně s ověřováním Host a Origin:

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

Tato obslužná rutina HTTP v Node kontroluje token před předáním každého požadavku.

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

Obslužná rutina používá `verifyToken`, a poté kontroluje malý natvrdo zadaný
seznam a `User.Read` rozsah. Skutečná aplikace potřebuje důvěryhodná data o identitě
a autorizační pravidla odpovídající každé operaci.

Klient odesílá svůj vygenerovaný JWT místní obslužné rutině:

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

Dále zkontrolujte autorizaci pro konkrétní nástroj MCP.

### -3- Přidání RBAC do MCP

Autorizaci může být také nutné nastavit odlišně pro jednotlivé nástroje, zdroje nebo výzvy. Tento
příklad kontroluje rozsah tokenu, nikoli přímo roli. Systém založený na rolích by
potřeboval také důvěryhodné mapování rolí na oprávnění. Python SDK zpřístupňuje
ověřený přístupový token v obslužné rutině nástroje:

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

Výše uvedená obslužná rutina TypeScriptu kontroluje `User.Read` pro celý koncový bod;
neimplementuje autorizaci pro jednotlivé nástroje. Před provedením jakékoli operace
vyžadující oprávnění přidejte kontrolu specifickou pro daný požadavek a nespoléhejte
se pouze na kontrolu koncového bodu.

### Shrnutí

Vyzkoušejte si v níže uvedených úlohách použití kontrol autentizace a rozsahu.

## Úloha 1: Vytvořte server a klienta MCP s použitím přihlašovacího údaje typu bearer

Zde využijete své dosavadní znalosti o předávání přihlašovacích údajů v hlavičkách.

## Řešení 1

[Řešení 1](./code/README.md)

## Úloha 2: Upgradujte řešení z úlohy 1 tak, aby používalo JWT

Vezměte první řešení a tentokrát ho vylepšete. 

Nahraďte místní pevně daný přihlašovací údaj typu bearer cvičením s JWT.

## Řešení 2

[Řešení 2](./solution/README.md)

## Výzva

Přidejte kontroly rozsahu pro jednotlivé nástroje, jako jsou ty v části „Přidání RBAC do MCP“. V případě řízení přístupu na základě
rolí také definujte a vynucujte důvěryhodné mapování rolí na oprávnění.

## Shrnutí

Tato lekce představuje autentizaci, autorizaci, webové tokeny JSON (JWT),
a řízení přístupu na základě rolí (RBAC). Místní příklady slouží k výuce,
nenahrazují řízení identity a autorizace pro produkční prostředí.

Vytvořili jsme pevný základ pomocí vlastních JWT, ale s dalším rozšiřováním přecházíme k modelu identity založenému na standardech. Přijetí poskytovatele identity, jako je Entra nebo Keycloak, nám umožní přenechat vydávání, ověřování a správu životního cyklu tokenů důvěryhodné platformě — a soustředit se tak na logiku aplikace a uživatelský zážitek.

K tomu máme [pokročilejší kapitolu o Entra](../../05-AdvancedTopics/mcp-security-entra/README.md)

## Ověřte si, co jste se naučili

1. Jaký je rozdíl mezi autentizací a autorizací?
2. Znamená vlastnictví tokenu, že volající může vyvolat každý nástroj?

Autentizace určuje, kdo je volající. Autorizace rozhoduje o tom, co
tento volající smí dělat. Ověřujte autorizaci pro každý nástroj; samotný token
neposkytuje přístup ke každé operaci.

## Co dál

- Dále: [OAuth pro MCP](../../05-AdvancedTopics/mcp-oauth2-demo/README.md),
  a poté [Zabezpečení Microsoft Entra](../../05-AdvancedTopics/mcp-security-entra/README.md).
- Volitelné: [Nastavení dalších hostitelů MCP](../12-mcp-hosts/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Prohlášení o omezení odpovědnosti**:
Tento dokument byl přeložen pomocí AI překladatelské služby [Co-op Translator](https://github.com/Azure/co-op-translator). Přestože usilujeme o co největší přesnost, mějte prosím na paměti, že automatizované překlady mohou obsahovat chyby nebo nepřesnosti. Originální dokument v jeho mateřském jazyce by měl být považován za autoritativní zdroj. Pro kritické informace se doporučuje profesionální lidský překlad. Nejsme odpovědní za jakékoli nedorozumění nebo nesprávné interpretace vzniklé použitím tohoto překladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->