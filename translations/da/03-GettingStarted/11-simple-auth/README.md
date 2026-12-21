# Enkel autentificering

Denne lektion tager udgangspunkt i [MCP-specifikationen 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Niveau:** Mellemniveau. **Planlagt varighed:** 60–120 minutter, eksklusive opsætning.
**Forudsætning:** [MCP-sikkerhed](../../02-Security/README.md) og en fungerende
lokal MCP-server.

**Forløb:** [Forrige: MCP-sikkerhed](../../02-Security/README.md) |
[Næste: OAuth til MCP](../../05-AdvancedTopics/mcp-oauth2-demo/README.md).

Denne lektion introducerer legitimationsoplysninger og validering af tokens før OAuth-
lektionen. En autorisationsserver udsteder adgangstokens; MCP-serveren er en
ressourceserver, der validerer dem, før den giver adgang. Python-eksemplet
kræver en ekstern udsteder. TypeScript-eksemplerne bruger lokale undervisnings-
legitimationsoplysninger og er ikke en komplet OAuth-implementering.

## Hvad mener vi med autentificering?

Auth er en forkortelse for autentificering og autorisation. Ideen er, at vi skal gøre to ting:

- **Autentificering** fastslår identiteten på den, der foretager et kald.
- **Autorisation**, er processen med at afgøre, om en bruger bør have adgang til de specifikke ressourcer, som vedkommende anmoder om, f.eks. disse ordrer eller produkter, eller om vedkommende må læse indholdet, men ikke slette det.

## Legitimationsoplysninger: sådan fortæller vi systemet, hvem vi er

En klient præsenterer legitimationsoplysninger for en server. Eksempler omfatter en adgangskode, API-
nøgle eller adgangstoken. En API-nøgle eller et bearer-token identificerer ikke nødvendigvis
en bestemt person.

Det indebærer, at oplysningerne sendes via et headerfelt kaldet "Authorization", sådan her:

```http
Authorization: Bearer secret123
```

Dette viser en bearer-legitimationsoplysning i et forenklet eksempel, ikke HTTP Basic-autentificering. Basic bruger en anden form for header, `Authorization: Basic <base64(username:password)>`. Indkod aldrig nogen af disse hemmeligheder direkte i en rigtig applikation. Det overordnede forløb fungerer sådan her:

Brugeren beder klienten om data. Klienten sender anmodningen og sine
legitimationsoplysninger til serveren. Serveren returnerer enten data eller svarer med
401, hvis legitimationsoplysningerne ikke er gyldige.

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

Et autentificeringslag kontrollerer legitimationsoplysningerne, før MCP-handleren køres.
Øvelsen i [Python](#-2--implement-a-middleware-for-the-server) konfigurerer
SDK'et til at validere tokens udstedt af en udsteder og kræve `Admin.Write` scope.
Den kontrollerer også, at en anmodning uden legitimationsoplysninger får en 401-udfordring.
Øvelsen for [TypeScript-klienten](#-3--send-web-request-with-credential-via-header)
sender et bearer-token til den lokale undervisningsserver.

Det grundlæggende Python-eksempel kræver `mcp:read` i stedet; anmod om et token med det
scope, der kræves af den server, du kører.

Serveren afviser manglende eller ugyldige legitimationsoplysninger med 401. Gyldige legitimationsoplysninger
uden de nødvendige tilladelser kan resultere i 403.

## Øvelse: Implementér autentificering

Lad os bruge vores viden og prøve at implementere det. Her er planen:

Server

- Opret en webserver og en MCP-instans.
- Implementér middleware til serveren.

Klient 

- Send en webanmodning med legitimationsoplysninger i en header.

### -1- Opret en webserver og en MCP-instans

> [!NOTE]
> TypeScript-eksemplerne bruger modulopdelt SDK 2.4.0 med autentificerede,
> selvstændige `2026-07-28` anmodninger. Der er intet initialiseringshåndtryk
> eller protokolsessions-id. Se
> [Hvad er ændret i MCP: Specifikationen fra 2026-07-28](../../01-CoreConcepts/mcp-2026-07-28.md).

I første trin skal vi oprette webserverinstansen og MCP-serveren.

**Python**

Opret en MCP-server med Python SDK 2.3.0's autentificeringsgrænseflader
og kør dens tilstandsløse HTTP-app. Følg
[opsætningsvejledningen til det grundlæggende eksempel](./code/basic/python/README.md) eller
[opsætningsvejledningen til løsningen](./solution/python/README.md) i et separat miljø.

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

I denne kode:

- Konfigurer verifikatoren, det påkrævede scope og metadata for beskyttede ressourcer.
- Registrér et ur-værktøj, og kør serveren på loopback med Host- og Origin-kontroller.

**TypeScript**

Her opretter vi en MCP-serverinstans.

```typescript
import { createMcpHandler, McpServer } from "@modelcontextprotocol/server";
import { toNodeHandler } from "@modelcontextprotocol/node";
```

Brug `createMcpHandler` til at oprette en ny server for hver anmodning. Autentificér, før du videresender til `toNodeHandler`; gem ikke sessionstransportene:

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

Handleren betjener moderne HTTP med én anmodning pr. kald. Den initialiserer ikke sessioner eller åbner separate GET-streams.

Validér derefter de indgående legitimationsoplysninger, før MCP-anmodninger håndteres.

### -2- Implementér middleware til serveren

Autentificeringslaget kontrollerer `Authorization` headeren, før en anmodning
kan hente en liste over værktøjer, læse en ressource eller kalde en anden MCP-funktion. Python SDK'et
leverer dette lag; TypeScript-eksemplet udfører selv en lokal kontrol af tokenet.

**Python**

SDK'et leverer autentificeringslaget. Når serveren kører, kan du kontrollere en
anmodning, der udelader `Authorization` headeren:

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

Her sender vi en 401 Unauthorized-meddelelse, fordi klienten ikke består autentificeringen.

Et ugyldigt legitimationsoplysning bør også give 401 Unauthorized. Gyldige legitimationsoplysninger
uden de nødvendige tilladelser kan give 403 Forbidden. Konfigurer SDK-verifikatoren:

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

Implementeringen `JWTVerifier` i løsningen validerer udstederen,
målgruppen, signaturen, udløbstiden og de påkrævede claims ved hjælp af udstederens JWKS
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

Opbevar ikke legitimationsoplysninger i kildekoden, og konfigurer den betroede udsteder og
dens nøgler via en betroet udrulningskonfiguration.

**TypeScript**

Node HTTP-serveren ovenfor kontrollerer legitimationsoplysningerne, før den videresender anmodninger.

Vi skal:

- Bruge request-variablen til at kontrollere de medsendte legitimationsoplysninger i `Authorization` property.
- Validere legitimationsoplysningerne og, hvis de er gyldige, lade anmodningen fortsætte, så klientens MCP-anmodning udfører den tilsigtede handling (f.eks. hente værktøjer, læse en ressource eller udføre noget andet MCP-relateret).

Kræv først et undervisningstoken på serversiden ved opstart:

```typescript
const token = process.env.MCP_TOKEN;
if (!token) throw new Error("Set MCP_TOKEN before starting the server");
```

Sammenlign derefter anmodningens legitimationsoplysninger, og afvis dem, hvis de mangler eller er ugyldige:

```typescript
const supplied = Buffer.from(req.headers.authorization ?? "");
if (supplied.length !== expected.length || !timingSafeEqual(supplied, expected)) {
  res.writeHead(401, { "WWW-Authenticate": 'Bearer realm="local-mcp-lesson"' }).end("Unauthorized");
  return;
}
```

Ugyldige legitimationsoplysninger giver 401. Gyldige legitimationsoplysninger uden tilstrækkelige tilladelser til en handling giver 403.

En godkendt anmodning fortsætter til MCP-handleren:

```typescript
// Only authenticated requests reach this adapter.
await handler(req, res);
```

Vi har konfigureret webserveren til at acceptere middleware, der kontrollerer de legitimationsoplysninger, som klienten forhåbentlig sender. Hvad med selve klienten?

### -3- Send en webanmodning med legitimationsoplysninger i en header

Vi skal sikre os, at klienten sender legitimationsoplysningerne i headeren. Da vi vil bruge en MCP-klient til det, skal vi finde ud af, hvordan det gøres.

**Python**

På klientsiden skal vi sende en header med vores legitimationsoplysninger, sådan her:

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

Bemærk, hvordan vi udfylder `headers` egenskaben for HTTP-klienten, sådan her `headers={"Authorization": f"Bearer {token}"}`. I Python SDK 2.x konfigureres headere, timeouts og autentificering på det `httpx2.AsyncClient` objekt, som du sender til `streamable_http_client`.

**TypeScript**

Vi kan løse dette i to trin:

1. Udfyld et konfigurationsobjekt med vores legitimationsoplysninger.
2. Send konfigurationsobjektet til transporten.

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

Her kan du se, hvordan vi ovenfor skulle oprette et `options` objekt og placere vores headere under `requestInit` egenskaben.

VIGTIGT: Hvordan kan vi forbedre det herfra? Den nuværende implementering har nogle problemer. For det første er det ret risikabelt at sende legitimationsoplysninger på denne måde, medmindre du som minimum bruger HTTPS. Selv da kan legitimationsoplysningerne blive stjålet, så du har brug for et system, hvor du nemt kan tilbagekalde tokenet og tilføje yderligere kontroller, f.eks. hvor i verden anmodningen kommer fra, og om den forekommer alt for ofte (botlignende adfærd), kort sagt er der en lang række forhold at tage højde for. 

Dette lokale eksempel er et udgangspunkt for læring, ikke et produktionsklart
autentificeringsdesign. Undersøg derefter JSON Web Token-formatet (JWT) og de
yderligere kontroller, som et tokenbaseret design kræver.

## JSON Web Tokens (JWT)

En JWT indeholder claims og er ofte signeret, så modtageren kan kontrollere dens
integritet. En JWT autentificerer ikke i sig selv den, der foretager et kald, og garanterer ikke sikker
autorisation:

- **Validér før brug.** Kontrollér signaturen, den tilladte algoritme, udstederen,
  målgruppen, udløbstiden og alle andre claims, som din politik kræver. Afkodning af et token
  er ikke det samme som validering.
- **Begræns adgang.** Kontrollér scopes eller roller for hver handling. Claims
  håndhæver ikke automatisk tilladelser, og en signeret payload er ikke nødvendigvis
  krypteret.
- **Beskyt legitimationsoplysninger.** Brug HTTPS uden for lokal loopback, undgå at dele
  tokens, og brug korte gyldighedsperioder, der passer til applikationen.
- **Planlæg tilbagekaldelse.** Et selvstændigt token giver ikke automatisk mulighed for
  tilbagekaldelse eller introspektion. Det kræver understøttelse fra identitetssystemet
  og ressourceserveren.

Identitetsudbydere kan udstede tokens som en del af OAuth- og OpenID Connect-
forløb. Denne lokale øvelse viser tokenmekanik, ikke et komplet OAuth-forløb.

## Undersøgelse af JWT-validering

På et overordnet niveau skal vi altså:

- **Lære at konstruere et JWT-token** og gøre det klar til at blive sendt fra klient til server.
- **Validere et JWT-token**, og, hvis det er gyldigt, give klienten adgang til vores ressourcer.
- **Sikker opbevaring af tokens**. Hvordan vi opbevarer dette token.
- **Beskytte ruterne**. Vi skal beskytte ruterne; i vores tilfælde skal vi beskytte ruter og specifikke MCP-funktioner.
- **Overveje fornyelse af tokens**. Et produktionsklart identitetssystem kan udstede og rotere
  refresh-tokens; denne lokale øvelse implementerer ikke dette forløb.

### -1- Konstruér et JWT-token

Først og fremmest består et JWT-token af følgende dele:

- **header**, den anvendte algoritme og tokentypen.
- **payload**, claims, f.eks. sub (den bruger eller enhed, som tokenet repræsenterer. I et autentificeringsscenarie er dette typisk bruger-id'et), exp (hvornår det udløber) role (rollen)
- **signature**, signeret med en hemmelig nøgle eller privat nøgle.

Her skal vi konstruere headeren, payloaden og det kodede token.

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

I koden ovenfor har vi:

- Signeret et token med RS256 og en genereret privat RSA-nøgle.
- Tilføjet claims for udsteder, målgruppe, emne, klient-id, scope, udstedelsestidspunkt og udløbstidspunkt
  og derefter verificeret tokenet med den tilsvarende offentlige nøgle.

**TypeScript**

Her skal vi bruge nogle afhængigheder, som hjælper os med at konstruere JWT-tokenet.
Følg [TypeScript-vejledningen til løsningen](./solution/typescript/README.md) for
opsætningen. Dens generator erstatter `.env.token` uden at udskrive tokenet eller
ændre `.env`. Del ikke tokenet, og indsend ikke filen til versionsstyring.
På POSIX-systemer begrænser generatoren nye og eksisterende tokenfiler til
kun at være tilgængelige for ejeren, før den skriver til dem. På Windows skal du selv begrænse filens ACL;
POSIX-tilladelsesbits beskytter ikke Windows-ACL'er.

Afhængigheder

```sh

npm install jsonwebtoken
npm install --save-dev @types/jsonwebtoken
```

Nu hvor det er på plads, lad os oprette headeren og payloaden og dermed skabe det kodede token.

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

Dette token er:

Signeret med HS256
Gyldigt i 1 time
Indeholder claims som sub, name, admin, iat og exp.

### -2- Validér et token

Vi skal også validere et token. Det bør vi gøre på serveren for at sikre, at det, klienten sender, faktisk er gyldigt. Her bør vi foretage mange kontroller, fra at validere tokenets struktur til at kontrollere, om det er gyldigt. Du opfordres også til at tilføje andre kontroller for at se, om brugeren findes i dit system, og mere til.

For at validere et token skal vi afkode det, så vi kan læse det og derefter begynde at kontrollere, om det er gyldigt:

**Python**

```python
# After defining demonstrate() from the JWT lab:
claims = demonstrate()
print(claims)
```

Funktionen `demonstrate` verificerer signaturen med den offentlige nøgle og
kontrollerer de konfigurerede claims. Valideringsfejl udløser en undtagelse.

**TypeScript**

Her skal vi kalde `jwt.verify` for at få en afkodet version af tokenet, som vi kan analysere nærmere. Hvis dette kald fejler, betyder det, at tokenets struktur er forkert, eller at det ikke længere er gyldigt. 

```typescript
const claims = verifyToken(token);
if (!claims) throw new Error("Invalid or expired token");
```

BEMÆRK: Som nævnt tidligere bør vi foretage yderligere kontroller for at sikre, at dette token henviser til en bruger i vores system, og at brugeren har de rettigheder, tokenet angiver.

Lad os nu se nærmere på rollebaseret adgangskontrol, også kaldet RBAC.

## Tilføjelse af rollebaseret adgangskontrol

Ideen er, at forskellige roller skal have forskellige tilladelser. Vi antager f.eks., at en administrator kan gøre alt, at en almindelig bruger kan læse og/skrive, og at en gæst kun kan læse. Her er derfor nogle mulige tilladelsesniveauer:

- Admin.Write 
- User.Read
- Guest.Read

Roller og OAuth-scopes er ikke det samme: Et identitetssystem kan knytte roller til
scopes, men eksemplerne nedenfor kontrollerer scopes i stedet for at implementere denne
tilknytning. En kontrol, der gælder for hele endpointet, gælder for alle anmodninger; mere detaljeret
autorisation skal også håndhæves for individuelle handlinger.

**Python**

Den [tidligere konfiguration af verifikatoren](#-2--implement-a-middleware-for-the-server)
bruger `required_scopes=["Admin.Write"]` til hele endpointet. Ændr denne
indstilling for at kræve et andet scope. Dette er ikke en kontrol af tilladelser pr. værktøj.

Kør serveren lokalt med validering af Host og Origin:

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

Denne Node HTTP-handler kontrollerer tokenet, før hver anmodning videresendes.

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

Handleren bruger `verifyToken`, og kontrollerer derefter en lille hardkodet undervisningsbruger-
liste samt `User.Read` scope. En rigtig applikation har brug for pålidelige identitets
data og autoriseringsregler, der passer til hver enkelt handling.

Klienten sender sin genererede JWT til den lokale handler:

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

Kontrollér derefter autorisationen for et bestemt MCP-værktøj.

### -3- Tilføj RBAC til MCP

Autorisationen skal muligvis også variere efter værktøj, ressource eller prompt. Dette
eksempel kontrollerer et token-scope, ikke en rolle direkte. Et rollebaseret system skal
også have en pålidelig kobling fra roller til tilladelser. Python-SDK'et gør
det verificerede adgangstoken tilgængeligt i en værktøjshandler:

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

TypeScript-handleren ovenfor kontrollerer `User.Read` for hele endpointet; den
implementerer ikke autorisation for hvert enkelt værktøj. Tilføj en anmodningsspecifik kontrol, før du
udfører privilegerede handlinger, i stedet for kun at stole på denne
kontrol af endpointet.

### Opsummering

Prøv at anvende godkendelses- og scopekontrollerne i opgaverne nedenfor.

## Opgave 1: Byg en MCP-server og -klient med en bearer-legitimationsoplysning

Her skal du bruge det, du har lært om at sende legitimationsoplysninger via headere.

## Løsning 1

[Løsning 1](./code/README.md)

## Opgave 2: Opgrader løsningen fra opgave 1 til at bruge JWT

Tag den første løsning, og lad os denne gang forbedre den. 

Erstat den lokale, faste bearer-legitimationsoplysning med JWT-øvelsen.

## Løsning 2

[Løsning 2](./solution/README.md)

## Udfordring

Tilføj scopekontroller for hvert værktøj som dem i "Tilføj RBAC til MCP". For rollebaseret
adgangskontrol skal du også definere og håndhæve en pålidelig kobling mellem roller og tilladelser.

## Opsummering

Denne lektion introducerer godkendelse, autorisation, JSON Web Tokens (JWT'er),
og rollebaseret adgangskontrol (RBAC). De lokale eksempler er undervisningsværktøjer,
ikke en erstatning for produktionsklare identitets- og autorisationskontroller.

Vi har opbygget et solidt fundament med brugerdefinerede JWT'er, men efterhånden som vi skalerer, bevæger vi os mod en standardbaseret identitetsmodel. Ved at tage en IdP som Entra eller Keycloak i brug kan vi overlade udstedelse og validering af tokens samt livscyklusstyring til en betroet platform — så vi kan fokusere på applogik og brugeroplevelse.

Derfor har vi et mere [avanceret kapitel om Entra](../../05-AdvancedTopics/mcp-security-entra/README.md)

## Test din forståelse

1. Hvad er forskellen på godkendelse og autorisation?
2. Betyder det at have et token, at en bruger må kalde alle værktøjer?

Godkendelse fastslår, hvem brugeren er. Autorisation afgør, hvad
brugeren må gøre. Kontrollér autorisationen for hvert værktøj; et token alene
giver ikke adgang til alle handlinger.

## Hvad nu?

- Næste: [OAuth til MCP](../../05-AdvancedTopics/mcp-oauth2-demo/README.md),
  efterfulgt af [Microsoft Entra-sikkerhed](../../05-AdvancedTopics/mcp-security-entra/README.md).
- Valgfrit: [Konfigurer andre MCP-værter](../12-mcp-hosts/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokument er blevet oversat ved hjælp af AI-oversættelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selvom vi bestræber os på nøjagtighed, skal du være opmærksom på, at automatiserede oversættelser kan indeholde fejl eller unøjagtigheder. Det originale dokument på dets oprindelige sprog bør betragtes som den autoritative kilde. For kritisk information anbefales professionel menneskelig oversættelse. Vi påtager os intet ansvar for misforståelser eller fejltolkninger, der opstår som følge af brugen af denne oversættelse.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->