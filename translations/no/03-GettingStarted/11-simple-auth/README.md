# Enkel autentisering

Denne leksjonen tar for seg [MCP-spesifikasjonen 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Nivå:** Middels. **Anslått tidsbruk:** 60–120 minutter, oppsett ikke medregnet.
**Forutsetning:** [MCP-sikkerhet](../../02-Security/README.md) og en fungerende
lokal MCP-server.

**Læringsløp:** [Forrige: MCP-sikkerhet](../../02-Security/README.md) |
[Neste: OAuth for MCP](../../05-AdvancedTopics/mcp-oauth2-demo/README.md).

Denne leksjonen introduserer legitimasjon og validering av tokener før OAuth-
leksjonen. En autorisasjonsserver utsteder tilgangstokener; MCP-serveren er en
ressursserver som validerer dem før den gir tilgang. Python-eksemplet
krever en ekstern utsteder. TypeScript-eksemplene bruker lokale undervisnings-
legitimasjonsopplysninger og er ikke en fullstendig OAuth-implementering.

## Hva mener vi med autentisering?

Auth er en forkortelse for autentisering og autorisasjon. Tanken er at vi må gjøre to ting:

- **Autentisering** fastslår identiteten til den som gjør forespørselen.
- **Autorisasjon**, er prosessen med å finne ut om en bruker skal ha tilgang til de bestemte ressursene vedkommende ber om, for eksempel disse ordrene eller produktene, eller om brukeren kan lese innholdet, men ikke slette det.

## Legitimasjon: hvordan vi forteller systemet hvem vi er

En klient presenterer legitimasjon for en server. Eksempler er et passord, en API-
nøkkel eller et tilgangstoken. En API-nøkkel eller et bearer-token identifiserer ikke nødvendigvis
en bestemt person.

Dette innebærer å sende den via en header med navnet «Authorization», slik:

```http
Authorization: Bearer secret123
```

Dette viser en bearer-legitimasjon i et enkelt eksempel, ikke HTTP Basic-autentisering. Basic bruker en annen header-form, `Authorization: Basic <base64(username:password)>`. Hardkod aldri noen av typene hemmeligheter i en faktisk applikasjon. Den overordnede flyten fungerer slik:

Brukeren ber klienten om data. Klienten sender forespørselen og
legitimasjonen sin til serveren. Serveren returnerer enten data eller svarer med
401 når legitimasjonen ikke er gyldig.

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

Et autentiseringslag kontrollerer legitimasjonen før MCP-behandleren kjøres.
Den [Python-øvelsen](#-2--implement-a-middleware-for-the-server) konfigurerer
SDK-en til å validere tokener fra utstederen og kreve omfanget `Admin.Write` .
Den kontrollerer også at en forespørsel uten legitimasjon får en 401-utfordring.
TypeScript [klientøvelsen](#-3--send-web-request-with-credential-via-header)
sender et bearer-token til den lokale undervisningsserveren.

Det grunnleggende Python-eksemplet krever `mcp:read` i stedet; be om et token med omfanget
som serveren du kjører, krever.

Serveren avviser manglende eller ugyldig legitimasjon med 401. En gyldig legitimasjon
uten tilstrekkelige tillatelser kan få svaret 403.

## Øvelse: Implementer autentisering

La oss bruke kunnskapen vår og prøve å implementere dette. Her er planen:

Server

- Opprett en webserver og en MCP-instans.
- Implementer mellomvare for serveren.

Klient 

- Send en webforespørsel med legitimasjon via en header.

### -1- Opprett en webserver og en MCP-instans

> [!NOTE]
> TypeScript-eksemplene bruker modulær SDK 2.4.0 med autentiserte,
> selvstendige `2026-07-28` forespørsler. Det finnes ingen initialiseringshåndtrykk
> eller protokolløkt-ID. Se
> [Hva er nytt i MCP: Spesifikasjonen fra 2026-07-28](../../01-CoreConcepts/mcp-2026-07-28.md).

I det første trinnet må vi opprette webserverinstansen og MCP-serveren.

**Python**

Opprett en MCP-server med autentiseringsgrensesnittene i Python SDK 2.3.0
og kjør den tilstandsløse HTTP-appen. Følg
[oppsettet for det grunnleggende eksemplet](./code/basic/python/README.md) eller
[oppsettet for løsningen](./solution/python/README.md) i et eget miljø.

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

I denne koden gjør vi følgende:

- Konfigurerer verifikatoren, obligatorisk omfang og metadata for beskyttede ressurser.
- Registrerer et klokkeverktøy og kjører serveren på loopback med Host- og Origin-kontroller.

**TypeScript**

Her oppretter vi en MCP Server-instans.

```typescript
import { createMcpHandler, McpServer } from "@modelcontextprotocol/server";
import { toNodeHandler } from "@modelcontextprotocol/node";
```

Bruk `createMcpHandler` til å opprette en ny server for hver forespørsel. Autentiser før videresending til `toNodeHandler`; ikke lagre transportobjekter for økter:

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

Behandleren håndterer moderne HTTP per forespørsel. Den initialiserer ikke økter eller åpner frittstående GET-strømmer.

Deretter validerer du den innkommende legitimasjonen før MCP-forespørsler behandles.

### -2- Implementer mellomvare for serveren

Autentiseringslaget kontrollerer headeren `Authorization` før en forespørsel
kan liste opp verktøy, lese en ressurs eller kalle en annen MCP-funksjon. Python SDK
tilbyr dette laget; TypeScript-eksemplet utfører sin egen lokale tokenkontroll.

**Python**

SDK-en leverer autentiseringslaget. Kontroller en
forespørsel som utelater `Authorization` headeren, mens serveren kjører:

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

Her sender vi en 401-melding om uautorisert tilgang fordi klienten ikke består autentiseringen.

Ugyldig legitimasjon skal også gi 401 Unauthorized. Gyldig legitimasjon
uten tilstrekkelige tillatelser kan få 403 Forbidden. Konfigurer SDK-verifikatoren:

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

Implementeringen `JWTVerifier` i løsningen validerer utstederen,
målgruppen, signaturen, utløpstiden og obligatoriske krav ved hjelp av utstederens JWKS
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

Ikke legg legitimasjon i kildekoden. Konfigurer den betrodde utstederen og
nøklene via en betrodd distribusjonskonfigurasjon.

**TypeScript**

Node HTTP-serveren ovenfor kontrollerer legitimasjonen før forespørsler videresendes.

Vi må gjøre følgende:

- Bruke request-variabelen til å kontrollere den angitte legitimasjonen i `Authorization` egenskapen.
- Validere legitimasjonen, og hvis den er gyldig, la forespørselen fortsette slik at MCP-forespørselen fra klienten utfører det den skal (for eksempel liste opp verktøy, lese en ressurs eller utføre noe annet MCP-relatert).

Krev først et undervisningstoken på serversiden ved oppstart:

```typescript
const token = process.env.MCP_TOKEN;
if (!token) throw new Error("Set MCP_TOKEN before starting the server");
```

Sammenlign deretter forespørselens legitimasjon, og avvis manglende eller ugyldig legitimasjon:

```typescript
const supplied = Buffer.from(req.headers.authorization ?? "");
if (supplied.length !== expected.length || !timingSafeEqual(supplied, expected)) {
  res.writeHead(401, { "WWW-Authenticate": 'Bearer realm="local-mcp-lesson"' }).end("Unauthorized");
  return;
}
```

Ugyldig legitimasjon gir 401. Gyldig legitimasjon som ikke gir tilstrekkelige tillatelser for en operasjon, gir 403.

En godkjent forespørsel sendes videre til MCP-behandleren:

```typescript
// Only authenticated requests reach this adapter.
await handler(req, res);
```

Vi har satt opp webserveren til å godta mellomvare som kontrollerer legitimasjonen klienten forhåpentligvis sender oss. Men hva med selve klienten?

### -3- Send en webforespørsel med legitimasjon via en header

Vi må sørge for at klienten sender legitimasjonen i headeren. Siden vi skal bruke en MCP-klient til dette, må vi finne ut hvordan det gjøres.

**Python**

For klienten må vi sende en header med legitimasjonen vår, slik:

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

Legg merke til hvordan vi fyller ut `headers` egenskapen til HTTP-klienten, slik `headers={"Authorization": f"Bearer {token}"}`. I Python SDK 2.x konfigureres headere, tidsavbrudd og autentisering på `httpx2.AsyncClient` som du sender til `streamable_http_client`.

**TypeScript**

Vi kan løse dette i to trinn:

1. Fyll ut et konfigurasjonsobjekt med legitimasjonen vår.
2. Send konfigurasjonsobjektet til transporten.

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

Her ser du hvordan vi ovenfor måtte opprette et `options` objekt og plassere headerne under `requestInit` egenskapen.

VIKTIG: Hvordan kan vi forbedre dette videre? Den nåværende implementeringen har noen problemer. For det første er det ganske risikabelt å sende legitimasjon på denne måten hvis du ikke som et minimum bruker HTTPS. Selv da kan legitimasjonen bli stjålet, så du trenger et system der du enkelt kan tilbakekalle tokenet og legge til flere kontroller, for eksempel hvor i verden forespørselen kommer fra, og om den skjer altfor ofte (botlignende atferd), kort sagt finnes det en hel rekke ting å ta hensyn til. 

Dette lokale eksemplet er et utgangspunkt for læring, ikke et produksjonsklart
autentiseringsdesign. Utforsk deretter JSON Web Token- (JWT-) formatet og de
ekstra kontrollene som en tokenbasert løsning trenger.

## JSON Web Tokens (JWT)

En JWT inneholder krav og er ofte signert, slik at mottakeren kan kontrollere integriteten
. En JWT alene autentiserer ikke den som gjør forespørselen eller garanterer sikker
autorisasjon:

- **Valider før bruk.** Kontroller signaturen, tillatte algoritmer, utstederen,
  målgruppen, utløpstiden og eventuelle andre krav som policyen din krever. Å dekode et token
  er ikke det samme som å validere det.
- **Begrens tilgang.** Kontroller omfang eller roller for hver operasjon. Krav
  håndhever ikke automatisk tillatelser, og en signert nyttelast er ikke nødvendigvis
  kryptert.
- **Beskytt legitimasjonen.** Bruk HTTPS utenfor lokal loopback, unngå å dele
  tokener, og bruk korte gyldighetsperioder som passer til applikasjonen.
- **Planlegg tilbakekalling.** Et selvstendig token gir ikke automatisk støtte for
  tilbakekalling eller introspeksjon. Dette krever støtte fra identitetssystemet
  og ressursserveren.

Identitetstilbydere kan utstede tokener som del av OAuth- og OpenID Connect-
flyter. Denne lokale øvelsen viser hvordan tokener fungerer, ikke en fullstendig OAuth-flyt.

## Utforsk validering av JWT

På et overordnet nivå må vi gjøre følgende endringer:

- **Lære å konstruere et JWT-token** og klargjøre det for sending fra klienten til serveren.
- **Validere et JWT-token**, og, hvis det er gyldig, gi klienten tilgang til ressursene våre.
- **Sikker lagring av tokener**. Hvordan vi lagrer dette tokenet.
- **Beskytt rutene**. Vi må beskytte rutene; i vårt tilfelle må vi beskytte rutene og bestemte MCP-funksjoner.
- **Vurder fornyelse av tokener**. Et produksjonsklart identitetssystem kan utstede og rotere
  oppfriskningstokener; denne lokale øvelsen implementerer ikke denne flyten.

### -1- Konstruer et JWT-token

Først består et JWT-token av følgende deler:

- **header**, algoritmen som brukes, og tokentypen.
- **payload**, krav, for eksempel sub (brukeren eller enheten tokenet representerer. I et autentiseringsscenario er dette vanligvis bruker-ID-en), exp (når det utløper) role (rollen)
- **signature**, signert med en hemmelighet eller privat nøkkel.

For å gjøre dette må vi konstruere headeren og nyttelasten, og deretter det kodede tokenet.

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

- Signert et token med RS256 og en generert privat RSA-nøkkel.
- Lagt til utsteder, målgruppe, subjekt, klient-ID, omfang, utstedelsestidspunkt og utløps-
  krav, og deretter verifisert tokenet med den tilhørende offentlige nøkkelen.

**TypeScript**

Her trenger vi noen avhengigheter som hjelper oss med å konstruere JWT-tokenet.
Følg [veiledningen for TypeScript-løsningen](./solution/typescript/README.md) for
oppsett. Generatoren erstatter `.env.token` uten å skrive ut tokenet eller
endre `.env`. Ikke del tokenet eller sjekk inn filen.
På POSIX-systemer begrenser generatoren tilgang til nye og eksisterende tokenfiler til
bare eieren før skriving. På Windows må du selv begrense filens ACL;
POSIX-modusbitene beskytter ikke Windows-ACL-er.

Avhengigheter

```sh

npm install jsonwebtoken
npm install --save-dev @types/jsonwebtoken
```

Nå som dette er på plass, kan vi opprette headeren og nyttelasten og bruke dem til å lage det kodede tokenet.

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

Dette tokenet er:

Signert med HS256
Gyldig i 1 time
Inneholder krav som sub, name, admin, iat og exp.

### -2- Valider et token

Vi må også validere et token. Dette bør gjøres på serveren for å sikre at det klienten sender oss, faktisk er gyldig. Vi bør utføre mange kontroller, fra validering av strukturen til kontroll av gyldigheten. Du oppfordres også til å legge til andre kontroller, for eksempel for å se om brukeren finnes i systemet ditt.

For å validere et token må vi dekode det slik at vi kan lese det og deretter begynne å kontrollere om det er gyldig:

**Python**

```python
# After defining demonstrate() from the JWT lab:
claims = demonstrate()
print(claims)
```

Funksjonen `demonstrate` verifiserer signaturen med den offentlige nøkkelen og
kontrollerer de konfigurerte kravene. Valideringsfeil utløser et unntak.

**TypeScript**

Her må vi kalle `jwt.verify` for å få en dekodet versjon av tokenet som vi kan analysere videre. Hvis dette kallet mislykkes, betyr det at tokenstrukturen er feil eller at tokenet ikke lenger er gyldig. 

```typescript
const claims = verifyToken(token);
if (!claims) throw new Error("Invalid or expired token");
```

MERK: Som nevnt tidligere bør vi utføre ytterligere kontroller for å sikre at tokenet viser til en bruker i systemet vårt, og at brukeren har rettighetene tokenet hevder at vedkommende har.

Deretter ser vi på rollebasert tilgangskontroll, også kjent som RBAC.

## Legg til rollebasert tilgangskontroll

Tanken er å uttrykke at ulike roller har ulike tillatelser. Vi antar for eksempel at en administrator kan gjøre alt, at en vanlig bruker kan lese/og skrive, og at en gjest bare kan lese. Her er derfor noen mulige tillatelsesnivåer:

- Admin.Write 
- User.Read
- Guest.Read

Roller og OAuth-omfang er ikke det samme: Et identitetssystem kan koble roller til
omfang, men eksemplene nedenfor kontrollerer omfang i stedet for å implementere denne
koblingen. En kontroll på endepunktsnivå gjelder alle forespørsler; mer detaljert
autorisasjon må også håndheves for individuelle operasjoner.

**Python**

Den [tidligere verifikatorkonfigurasjonen](#-2--implement-a-middleware-for-the-server)
bruker `required_scopes=["Admin.Write"]` for hele endepunktet. Endre denne
innstillingen for å kreve et annet omfang. Dette er ikke en tillatelseskontroll per verktøy.

Kjør serveren lokalt med validering av Host og Origin:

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

Denne Node HTTP-behandleren kontrollerer tokenet før hver forespørsel videresendes.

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

Behandleren bruker `verifyToken`, og sjekker deretter en liten hardkodet liste over undervisningsbrukere
og `User.Read` -omfanget. En reell applikasjon trenger pålitelige identitetsdata og autorisasjonsregler som passer til hver operasjon.
data og autorisasjonsregler som passer til hver operasjon.

Klienten sender sin genererte JWT til den lokale behandleren:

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

Kontroller deretter autorisasjonen for et bestemt MCP-verktøy.

### -3- Legg til RBAC i MCP

Autorisasjonen må kanskje også variere etter verktøy, ressurs eller ledetekst. Dette
eksemplet kontrollerer et token-omfang, ikke en rolle direkte. Et rollebasert system ville
også trenge en pålitelig tilordning fra roller til tillatelser. Python-SDK-en gjør
det verifiserte tilgangstokenet tilgjengelig i en verktøybehandler:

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

TypeScript-behandleren ovenfor kontrollerer `User.Read` for hele endepunktet; den
implementerer ikke autorisasjon per verktøy. Legg til en forespørselsspesifikk kontroll før
du utfører privilegerte operasjoner, i stedet for å stole på den kontrollen av
endepunktet alene.

### Oppsummering

Prøv å bruke autentiserings- og omfangskontrollene i oppgavene nedenfor.

## Oppgave 1: Bygg en MCP-server og -klient med en bearer-legitimasjon

Her skal du bruke det du har lært om å sende legitimasjon i headere.

## Løsning 1

[Løsning 1](./code/README.md)

## Oppgave 2: Oppgrader løsningen fra oppgave 1 til å bruke JWT

Ta utgangspunkt i den første løsningen, men la oss forbedre den denne gangen. 

Bytt ut den lokale, faste bearer-legitimasjonen med JWT-øvelsen.

## Løsning 2

[Løsning 2](./solution/README.md)

## Utfordring

Legg til kontroller av omfang per verktøy, slik som i «Legg til RBAC i MCP». For rollebasert
tilgangskontroll må du også definere og håndheve en pålitelig tilordning fra roller til tillatelser.

## Sammendrag

Denne leksjonen introduserer autentisering, autorisasjon, JSON Web Tokens (JWT-er),
og rollebasert tilgangskontroll (RBAC). De lokale eksemplene er læringsverktøy,
ikke en erstatning for produksjonskontroller for identitet og autorisasjon.

Vi har lagt et solid grunnlag med egendefinerte JWT-er, men etter hvert som vi skalerer, går vi over til en standardbasert identitetsmodell. Ved å ta i bruk en IdP som Entra eller Keycloak kan vi overlate utstedelse og validering av tokener samt livssyklusadministrasjon til en pålitelig plattform – slik at vi kan fokusere på applogikk og brukeropplevelse.

Til dette har vi et mer [avansert kapittel om Entra](../../05-AdvancedTopics/mcp-security-entra/README.md)

## Test forståelsen din

1. Hva er forskjellen mellom autentisering og autorisasjon?
2. Betyr det at en innringer kan bruke alle verktøy bare fordi vedkommende har et token?

Autentisering fastslår hvem innringeren er. Autorisasjon avgjør hva
innringeren kan gjøre. Kontroller autorisasjonen for hvert verktøy; et token alene
gir ikke tilgang til alle operasjoner.

## Hva skjer nå?

- Neste: [OAuth for MCP](../../05-AdvancedTopics/mcp-oauth2-demo/README.md),
  etterfulgt av [Microsoft Entra-sikkerhet](../../05-AdvancedTopics/mcp-security-entra/README.md).
- Valgfritt: [Sett opp andre MCP-verter](../12-mcp-hosts/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokumentet er oversatt ved hjelp av AI-oversettelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selv om vi streber etter nøyaktighet, vær oppmerksom på at automatiske oversettelser kan inneholde feil eller unøyaktigheter. Det opprinnelige dokumentet på originalspråket skal betraktes som den autoritative kilden. For kritisk informasjon anbefales profesjonell menneskelig oversettelse. Vi er ikke ansvarlige for eventuelle misforståelser eller feiltolkninger som oppstår ved bruk av denne oversettelsen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->