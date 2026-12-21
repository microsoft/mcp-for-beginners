# Enkel autentisering

Den här lektionen utgår från [MCP-specifikationen 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Nivå:** Medel. **Beräknad tidsåtgång:** 60–120 minuter, exklusive förberedelser.
**Förkunskaper:** [MCP-säkerhet](../../02-Security/README.md) och en fungerande
lokal MCP-server.

**Lärstig:** [Föregående: MCP-säkerhet](../../02-Security/README.md) |
[Nästa: OAuth för MCP](../../05-AdvancedTopics/mcp-oauth2-demo/README.md).

Den här lektionen introducerar autentiseringsuppgifter och validering av token före OAuth-
lektionen. En auktoriseringsserver utfärdar åtkomsttoken; MCP-servern är en
resursserver som validerar dem innan den beviljar åtkomst. Python-exemplet
kräver en extern utfärdare. TypeScript-exemplen använder lokala övnings-
autentiseringsuppgifter och är inte en fullständig OAuth-implementering.

## Vad menar vi med autentisering?

Auth är en förkortning av authentication och authorization, alltså autentisering och auktorisering. Tanken är att vi behöver göra två saker:

- **Autentisering** fastställer anroparens identitet.
- **Auktorisering**, är processen där man tar reda på om en användare ska ha åtkomst till de specifika resurser som hen efterfrågar, till exempel vissa beställningar eller produkter, eller om hen får läsa innehåll men inte ta bort det.

## Autentiseringsuppgifter: hur vi talar om för systemet vilka vi är

En klient skickar en autentiseringsuppgift till en server. Exempel är ett lösenord, en API-
nyckel eller åtkomsttoken. En API-nyckel eller bearer-token identifierar inte nödvändigtvis
en viss person.

Det innebär att den skickas via en header med namnet "Authorization", så här:

```http
Authorization: Bearer secret123
```

Det här visar en bearer-autentiseringsuppgift i ett förenklat exempel, inte HTTP Basic-autentisering. Basic använder en annan headerform, `Authorization: Basic <base64(username:password)>`. Hårdkoda aldrig någon av dessa hemligheter i en riktig applikation. Det övergripande flödet fungerar sedan så här:

Användaren ber klienten om data. Klienten skickar begäran och sina
autentiseringsuppgifter till servern. Servern returnerar antingen data eller svarar med
401 om autentiseringsuppgiften inte är giltig.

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

Ett autentiseringslager kontrollerar autentiseringsuppgifter innan MCP-hanteraren körs.
Det [Python-exemplet](#-2--implement-a-middleware-for-the-server) konfigurerar
SDK:t för att validera token från utfärdaren och kräva omfattningen `Admin.Write` .
Det kontrollerar också att en begäran utan autentiseringsuppgifter får en 401-utmaning.
TypeScript- [klientövningen](#-3--send-web-request-with-credential-via-header)
skickar en bearer-token till den lokala övningsservern.

Det grundläggande Python-exemplet kräver `mcp:read` i stället; begär en token med den
omfattning som servern du kör kräver.

Servern avvisar saknade eller ogiltiga autentiseringsuppgifter med 401. En giltig autentiseringsuppgift
som saknar behörighet kan få svaret 403.

## Övning: Implementera autentisering

Låt oss använda våra kunskaper och försöka implementera detta. Här är planen:

Server

- Skapa en webbserver och en MCP-instans.
- Implementera middleware för servern.

Klient 

- Skicka en webbförfrågan med autentiseringsuppgift i en header.

### -1- Skapa en webbserver och en MCP-instans

> [!NOTE]
> TypeScript-exemplen använder den modulära SDK-versionen 2.4.0 med autentiserade,
> fristående `2026-07-28` begäranden. Det finns ingen initieringshandshake
> eller protokollsessions-ID. Se
> [Vad har ändrats i MCP: Specifikationen 2026-07-28](../../01-CoreConcepts/mcp-2026-07-28.md).

I det första steget behöver vi skapa webbserverinstansen och MCP-servern.

**Python**

Skapa en MCP-server med autentiseringsgränssnitten i Python SDK 2.3.0
och kör dess tillståndslösa HTTP-app. Följ
[konfigurationen för grundexemplet](./code/basic/python/README.md) eller
[konfigurationen för lösningen](./solution/python/README.md) i en separat miljö.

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

I den här koden:

- Konfigurera verifieraren, den obligatoriska omfattningen och metadata för skyddade resurser.
- Registrera ett klockverktyg och kör servern på loopback med kontroller av Host och Origin.

**TypeScript**

Här skapar vi en MCP Server-instans.

```typescript
import { createMcpHandler, McpServer } from "@modelcontextprotocol/server";
import { toNodeHandler } from "@modelcontextprotocol/node";
```

Använd `createMcpHandler` för att skapa en ny server för varje begäran. Autentisera innan begäran vidarebefordras till `toNodeHandler`; lagra inte sessionstransporter:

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

Hanteraren hanterar modern HTTP per begäran. Den initierar inte sessioner och öppnar inte fristående GET-strömmar.

Validera sedan den inkommande autentiseringsuppgiften innan MCP-begäranden hanteras.

### -2- Implementera middleware för servern

Autentiseringslagret kontrollerar headern `Authorization` innan en begäran
kan lista verktyg, läsa en resurs eller anropa någon annan MCP-funktion. Python SDK:t
tillhandahåller det här lagret; TypeScript-exemplet gör en egen lokal tokenkontroll.

**Python**

SDK:t tillhandahåller autentiseringslagret. När servern körs kontrollerar du en
begäran som saknar `Authorization` headern:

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

Här skickar vi ett 401 Unauthorized-meddelande eftersom klienten misslyckas med autentiseringen.

En ogiltig autentiseringsuppgift ska också ge 401 Unauthorized. En giltig autentiseringsuppgift
utan behörighet kan få 403 Forbidden. Konfigurera SDK-verifieraren:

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

Implementeringen `JWTVerifier` i lösningen validerar utfärdaren,
målgruppen, signaturen, utgångstiden och obligatoriska anspråk med hjälp av utfärdarens JWKS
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

Lagra inte autentiseringsuppgifter i källkoden. Konfigurera den betrodda utfärdaren och
dess nycklar via en betrodd distributionskonfiguration.

**TypeScript**

Node HTTP-servern ovan kontrollerar autentiseringsuppgifter innan begäranden vidarebefordras.

Vi behöver:

- Använda request-variabeln för att kontrollera den autentiseringsuppgift som skickats i `Authorization` egenskapen.
- Validera autentiseringsuppgiften och, om den är giltig, låta begäran fortsätta så att klientens MCP-begäran utför det den ska (till exempel lista verktyg, läsa en resurs eller något annat MCP-relaterat).

Börja med att kräva en övningstoken på serversidan vid start:

```typescript
const token = process.env.MCP_TOKEN;
if (!token) throw new Error("Set MCP_TOKEN before starting the server");
```

Jämför sedan begärans autentiseringsuppgift och avvisa den om den saknas eller är ogiltig:

```typescript
const supplied = Buffer.from(req.headers.authorization ?? "");
if (supplied.length !== expected.length || !timingSafeEqual(supplied, expected)) {
  res.writeHead(401, { "WWW-Authenticate": 'Bearer realm="local-mcp-lesson"' }).end("Unauthorized");
  return;
}
```

En ogiltig autentiseringsuppgift ger 401. En giltig autentiseringsuppgift med otillräcklig behörighet för en åtgärd ger 403.

En godkänd begäran går vidare till MCP-hanteraren:

```typescript
// Only authenticated requests reach this adapter.
await handler(req, res);
```

Vi har konfigurerat webbservern att använda middleware som kontrollerar autentiseringsuppgiften som klienten förhoppningsvis skickar. Men hur är det med själva klienten?

### -3- Skicka en webbförfrågan med autentiseringsuppgift i en header

Vi måste se till att klienten skickar autentiseringsuppgiften i headern. Eftersom vi ska använda en MCP-klient för detta behöver vi ta reda på hur det görs.

**Python**

För klienten behöver vi skicka en header med vår autentiseringsuppgift, så här:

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

Lägg märke till hur vi fyller i `headers` egenskapen för HTTP-klienten, så här `headers={"Authorization": f"Bearer {token}"}`. I Python SDK 2.x konfigureras headers, tidsgränser och autentisering på `httpx2.AsyncClient` som du skickar till `streamable_http_client`.

**TypeScript**

Vi kan lösa detta i två steg:

1. Fyll i ett konfigurationsobjekt med vår autentiseringsuppgift.
2. Skicka konfigurationsobjektet till transporten.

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

Här ser du hur vi ovan behövde skapa ett `options` objekt och lägga våra headers under `requestInit` egenskapen.

VIKTIGT: Men hur kan vi förbättra detta? Den nuvarande implementeringen har några problem. För det första är det ganska riskabelt att skicka en autentiseringsuppgift på det här sättet om du inte åtminstone använder HTTPS. Även då kan autentiseringsuppgiften stjälas, så du behöver ett system där du enkelt kan återkalla token och lägga till ytterligare kontroller, till exempel var i världen begäran kommer ifrån och om den sker alldeles för ofta (botliknande beteende), kort sagt finns det en mängd saker att ta hänsyn till. 

Det här lokala exemplet är en utgångspunkt för inlärning, inte en autentiseringsdesign för produktion. Nästa steg är att utforska formatet JSON Web Token
(JWT) (JWT) och de
ytterligare kontroller som en tokenbaserad design behöver.

## JSON Web Tokens (JWT)

En JWT innehåller anspråk och signeras ofta så att mottagaren kan kontrollera dess
integritet. En JWT autentiserar inte i sig en anropare och garanterar inte säker
auktorisering:

- **Validera före användning.** Kontrollera signaturen, tillåtna algoritmer, utfärdaren,
  målgruppen, utgångstiden och alla andra anspråk som din policy kräver. Att avkoda en token
  är inte validering.
- **Begränsa åtkomst.** Kontrollera omfattningar eller roller för varje åtgärd. Anspråk
  tillämpar inte automatiskt behörigheter, och en signerad nyttolast är inte nödvändigtvis
  krypterad.
- **Skydda autentiseringsuppgifter.** Använd HTTPS utanför lokal loopback, undvik att dela
  token och använd korta giltighetstider som passar applikationen.
- **Planera för återkallelse.** En fristående token tillhandahåller inte automatiskt
  återkallelse eller introspektion. Detta kräver stöd från identitetssystemet
  och resursservern.

Identitetsleverantörer kan utfärda token som en del av OAuth- och OpenID Connect-flöden.
Den här lokala övningen visar hur token fungerar, inte ett fullständigt OAuth-flöde.

## Utforska JWT-validering

På en övergripande nivå behöver vi alltså:

- **Lära oss att skapa en JWT-token** och förbereda den för att skickas från klient till server.
- **Validera en JWT-token**, och, om den är giltig, låta klienten få åtkomst till våra resurser.
- **Säker lagring av token**. Hur vi lagrar den här token.
- **Skydda routar**. Vi behöver skydda routarna, i vårt fall behöver vi skydda routar och specifika MCP-funktioner.
- **Överväg tokenförnyelse**. Ett identitetssystem för produktion kan utfärda och rotera
  uppdateringstoken; den här lokala övningen implementerar inte det flödet.

### -1- Skapa en JWT-token

Först och främst består en JWT-token av följande delar:

- **header**, använd algoritm och tokenstyp.
- **nyttolast**, anspråk, till exempel sub (användaren eller entiteten som token representerar. I ett autentiseringsscenario är detta vanligtvis användar-ID:t), exp (när den upphör att gälla) role (rollen)
- **signatur**, signerad med en hemlighet eller privat nyckel.

För detta behöver vi skapa headern och nyttolasten och sedan den kodade token.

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

I koden ovan har vi:

- Signerat en token med RS256 och en genererad privat RSA-nyckel.
- Lagt till anspråken för utfärdare, målgrupp, subjekt, klient-ID, omfattning, utfärdandetid och utgångstid
  och sedan verifierat token med motsvarande publika nyckel.

**TypeScript**

Här behöver vi några beroenden som hjälper oss att skapa JWT-tokenen.
Följ [TypeScript-guiden för lösningen](./solution/typescript/README.md) för
konfiguration. Generatorn ersätter `.env.token` utan att skriva ut tokenen eller
ändra `.env`. Dela inte tokenen och checka inte in filen.
På POSIX-system begränsar generatorn behörigheterna för nya och befintliga tokenfiler till
enbart ägaren innan skrivning. På Windows måste du själv begränsa filens ACL;
POSIX-behörighetsbitar ger inte skydd med Windows ACL.

Beroenden

```sh

npm install jsonwebtoken
npm install --save-dev @types/jsonwebtoken
```

Nu när vi har detta på plats kan vi skapa headern och nyttolasten och därigenom skapa den kodade tokenen.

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

Den här tokenen är:

Signerad med HS256
Giltig i 1 timme
Innehåller anspråk som sub, name, admin, iat och exp.

### -2- Validera en token

Vi behöver också validera en token. Detta bör göras på servern för att säkerställa att det klienten skickar faktiskt är giltigt. Här bör vi utföra många kontroller, från att validera strukturen till att kontrollera giltigheten. Du uppmuntras också att lägga till andra kontroller för att se om användaren finns i ditt system och mer därtill.

För att validera en token måste vi avkoda den så att vi kan läsa den och sedan börja kontrollera om den är giltig:

**Python**

```python
# After defining demonstrate() from the JWT lab:
claims = demonstrate()
print(claims)
```

Funktionen `demonstrate` verifierar signaturen med den publika nyckeln och
kontrollerar de konfigurerade anspråken. Valideringsfel utlöser ett undantag.

**TypeScript**

Här behöver vi anropa `jwt.verify` för att få en avkodad version av tokenen som vi kan analysera vidare. Om anropet misslyckas betyder det att tokenens struktur är felaktig eller att den inte längre är giltig. 

```typescript
const claims = verifyToken(token);
if (!claims) throw new Error("Invalid or expired token");
```

OBS: Som nämnts tidigare bör vi utföra ytterligare kontroller för att säkerställa att tokenen motsvarar en användare i vårt system och att användaren har de behörigheter som den påstår sig ha.

Nästa steg är att titta på rollbaserad åtkomstkontroll, även kallat RBAC.

## Lägga till rollbaserad åtkomstkontroll

Tanken är att olika roller ska ha olika behörigheter. Vi kan till exempel anta att en administratör får göra allt, att en vanlig användare får läsa och/skriva och att en gäst bara får läsa. Här är därför några möjliga behörighetsnivåer:

- Admin.Write 
- User.Read
- Guest.Read

Roller och OAuth-omfattningar är inte samma sak: ett identitetssystem kan mappa roller till
omfattningar, men exemplen nedan kontrollerar omfattningar i stället för att implementera den
mappningen. En kontroll som gäller hela slutpunkten tillämpas på varje begäran; mer detaljerad
auktorisering måste också tillämpas för enskilda åtgärder.

**Python**

Verifierarkonfigurationen [från tidigare](#-2--implement-a-middleware-for-the-server)
använder `required_scopes=["Admin.Write"]` för hela slutpunkten. Ändra den här
inställningen om du vill kräva en annan omfattning. Detta är inte en behörighetskontroll per verktyg.

Kör servern lokalt med validering av Host och Origin:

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

Den här Node HTTP-hanteraren kontrollerar tokenen innan varje begäran vidarebefordras.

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

Hanteraren använder `verifyToken`, och kontrollerar sedan en liten hårdkodad lista över testanvändare
och `User.Read` omfånget. En riktig applikation behöver betrodd identitetsinformation
och behörighetsregler som är lämpliga för varje åtgärd.

Klienten skickar sin genererade JWT till den lokala hanteraren:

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

Kontrollera därefter behörigheten för ett specifikt MCP-verktyg.

### -3- Lägg till RBAC i MCP

Behörigheten kan också behöva skilja sig åt mellan verktyg, resurser eller promptar. Det här
exemplet kontrollerar ett tokenomfång, inte en roll direkt. Ett rollbaserat system skulle
också behöva en betrodd mappning från roller till behörigheter. Python SDK gör
den verifierade åtkomsttokenen tillgänglig i en verktygshanterare:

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

TypeScript-hanteraren ovan kontrollerar `User.Read` för hela slutpunkten; den
implementerar inte behörighetskontroll per verktyg. Lägg till en begärandespecifik kontroll innan
du utför någon privilegierad åtgärd, i stället för att enbart förlita dig på
kontrollen av slutpunkten.

### Sammanfattning

Prova att tillämpa autentiserings- och omfångskontrollerna i uppgifterna nedan.

## Uppgift 1: Skapa en MCP-server och klient med en bearer-uppgift

Här får du använda det du har lärt dig om att skicka uppgifter via headers.

## Lösning 1

[Lösning 1](./code/README.md)

## Uppgift 2: Uppgradera lösningen från uppgift 1 så att den använder JWT

Utgå från den första lösningen, men förbättra den den här gången. 

Ersätt den lokala, fasta bearer-uppgiften med JWT-övningen.

## Lösning 2

[Lösning 2](./solution/README.md)

## Utmaning

Lägg till omfångskontroller per verktyg, som i ”Lägg till RBAC i MCP”. För rollbaserad
åtkomstkontroll ska du också definiera och upprätthålla en betrodd mappning från roller till behörigheter.

## Sammanfattning

Den här lektionen introducerar autentisering, auktorisering, JSON Web Tokens (JWT:er),
och rollbaserad åtkomstkontroll (RBAC). De lokala exemplen är pedagogiska verktyg,
inte någon ersättning för identitets- och behörighetskontroller för produktionsmiljöer.

Vi har byggt en stabil grund med anpassade JWT:er, men när vi skalar upp går vi över till en standardbaserad identitetsmodell. Genom att använda en IdP som Entra eller Keycloak kan vi överlåta utfärdande och validering av token samt livscykelhantering till en betrodd plattform – så att vi kan fokusera på applikationslogik och användarupplevelse.

Därför har vi ett mer [avancerat kapitel om Entra](../../05-AdvancedTopics/mcp-security-entra/README.md)

## Kontrollera dina kunskaper

1. Vad är skillnaden mellan autentisering och auktorisering?
2. Innebär det att en anropare får anropa alla verktyg bara för att hen har en token?

Autentisering fastställer vem anroparen är. Auktorisering avgör vad
anroparen får göra. Kontrollera behörigheten för varje verktyg; en token i sig
ger inte åtkomst till alla åtgärder.

## Nästa steg

- Nästa: [OAuth för MCP](../../05-AdvancedTopics/mcp-oauth2-demo/README.md),
  följt av [Microsoft Entra-säkerhet](../../05-AdvancedTopics/mcp-security-entra/README.md).
- Valfritt: [Konfigurera andra MCP-värdar](../12-mcp-hosts/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfriskrivning**:
Detta dokument har översatts med hjälp av AI-översättningstjänsten [Co-op Translator](https://github.com/Azure/co-op-translator). Även om vi strävar efter noggrannhet, var vänlig notera att automatiska översättningar kan innehålla fel eller brister. Det ursprungliga dokumentet på dess modersmål bör betraktas som den auktoritativa källan. För kritisk information rekommenderas professionell mänsklig översättning. Vi ansvarar inte för några missförstånd eller feltolkningar som uppstår till följd av användningen av denna översättning.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->