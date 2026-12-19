# Eenvoudige authenticatie

Deze les is gericht op [MCP-specificatie 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Niveau:** Gemiddeld. **Geschatte tijd:** 60–120 minuten, exclusief installatie.
**Vereiste voorkennis:** [MCP-beveiliging](../../02-Security/README.md) en een werkende
lokale MCP-server.

**Leertraject:** [Vorige: MCP-beveiliging](../../02-Security/README.md) |
[Volgende: OAuth voor MCP](../../05-AdvancedTopics/mcp-oauth2-demo/README.md).

In deze les maak je kennis met referenties en tokenvalidatie, voorafgaand aan de OAuth-
les. Een autorisatieserver geeft toegangstokens uit; de MCP-server is een
resourceserver die deze valideert voordat toegang wordt verleend. Voor het Python-voorbeeld
is een externe uitgever vereist. De TypeScript-voorbeelden gebruiken lokale leer-
referenties en vormen geen volledige OAuth-implementatie.

## Wat bedoelen we met authenticatie?

Auth is een afkorting van authenticatie en autorisatie. Het idee is dat we twee dingen moeten doen:

- **Authenticatie** stelt de identiteit van een aanroeper vast.
- **Autorisatie**, is het proces waarbij wordt bepaald of een gebruiker toegang moet hebben tot de specifieke bronnen waar die om vraagt, bijvoorbeeld deze bestellingen of producten, of dat die de inhoud wel mag lezen maar niet verwijderen.

## Referenties: hoe we het systeem vertellen wie we zijn

Een client geeft een referentie aan een server. Voorbeelden zijn een wachtwoord, API-
sleutel of toegangstoken. Een API-sleutel of bearer-token identificeert niet noodzakelijkerwijs
een bepaalde persoon.

Dit houdt in dat je deze meestuurt via een header met de naam "Authorization", bijvoorbeeld als volgt:

```http
Authorization: Bearer secret123
```

Dit toont een bearer-referentie in een eenvoudig voorbeeld, geen HTTP Basic-authenticatie. Basic gebruikt een andere headerindeling, `Authorization: Basic <base64(username:password)>`. Hardcode geen van beide soorten geheimen in een echte toepassing. De algemene werking van de flow is als volgt:

De gebruiker vraagt de client om gegevens. De client stuurt het verzoek en zijn
referentie naar de server. De server retourneert gegevens of reageert met
401 als de referentie ongeldig is.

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

Een authenticatielaag controleert referenties voordat de MCP-handler wordt uitgevoerd.
De [Python-oefening](#-2--implement-a-middleware-for-the-server) configureert
de SDK om door de uitgever verstrekte tokens te valideren en de `Admin.Write` scope te vereisen.
Ook wordt gecontroleerd of een verzoek zonder referenties een 401-uitdaging ontvangt.
De [TypeScript-clientoefening](#-3--send-web-request-with-credential-via-header)
stuurt een bearer-token naar de lokale leerserver.

Het eenvoudige Python-voorbeeld vereist `mcp:read` in plaats daarvan; vraag een token aan met de
scope die vereist is door de server die je uitvoert.

De server wijst ontbrekende of ongeldige referenties af met 401. Een geldige referentie
zonder de vereiste machtiging kan een 403 opleveren.

## Oefening: authenticatie implementeren

Laten we onze kennis toepassen en proberen dit te implementeren. Dit is het plan:

Server

- Maak een webserver en een MCP-instantie.
- Implementeer middleware voor de server.

Client 

- Stuur een webverzoek met een referentie via een header.

### -1- Een webserver en MCP-instantie maken

> [!NOTE]
> De TypeScript-voorbeelden gebruiken SDK 2.4.0 met geauthenticeerde,
> zelfstandige `2026-07-28` verzoeken. Er is geen initialisatiehandshake
> of protocolsessie-ID. Zie
> [Wat is er veranderd in MCP: de specificatie van 2026-07-28](../../01-CoreConcepts/mcp-2026-07-28.md).

In de eerste stap moeten we de webserverinstantie en de MCP-server maken.

**Python**

Maak een MCP-server met de authenticatie-interfaces van Python SDK 2.3.0
en voer de stateless HTTP-app uit. Volg de instructies voor de
[configuratie van het eenvoudige voorbeeld](./code/basic/python/README.md) of de
[configuratie van de oplossing](./solution/python/README.md) in een afzonderlijke omgeving.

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

In deze code doen we het volgende:

- Configureer de verifier, de vereiste scope en de metagegevens van de beveiligde resource.
- Registreer een kloktool en voer de server uit op loopback met controles voor Host en Origin.

**TypeScript**

Hier maken we een MCP-serverinstantie.

```typescript
import { createMcpHandler, McpServer } from "@modelcontextprotocol/server";
import { toNodeHandler } from "@modelcontextprotocol/node";
```

Gebruik `createMcpHandler` om voor elk verzoek een nieuwe server te maken. Authenticeer voordat je doorstuurt naar `toNodeHandler`; sla geen sessietransporten op:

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

De handler verwerkt moderne HTTP-verzoeken per verzoek. Er worden geen sessies geïnitialiseerd of afzonderlijke GET-streams geopend.

Valideer vervolgens de binnenkomende referentie voordat je MCP-verzoeken afhandelt.

### -2- Middleware voor de server implementeren

De authenticatielaag controleert de `Authorization` header voordat een verzoek
tools kan weergeven, een resource kan lezen of een andere MCP-functie kan aanroepen. De Python-SDK
biedt deze laag; het TypeScript-voorbeeld voert zelf een lokale tokencontrole uit.

**Python**

De SDK levert de authenticatielaag. Controleer, terwijl de server actief is, een
verzoek zonder de `Authorization` header:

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

Hier sturen we een bericht met de status 401 Unauthorized, omdat de client de authenticatie niet doorstaat.

Een ongeldige referentie moet ook 401 Unauthorized opleveren. Een geldige referentie
zonder de vereiste machtiging kan 403 Forbidden opleveren. Configureer de SDK-verifier:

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

De `JWTVerifier` implementatie in de oplossing valideert de uitgever,
de doelgroep, de handtekening, de vervaldatum en de vereiste claims met behulp van de JWKS van de uitgever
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

Houd referenties uit de broncode en configureer de vertrouwde uitgever en
bijbehorende sleutels via een vertrouwde implementatieconfiguratie.

**TypeScript**

De bovenstaande Node HTTP-server controleert referenties voordat verzoeken worden doorgestuurd.

We moeten het volgende doen:

- De request-variabele gebruiken om de doorgegeven referentie in de `Authorization` eigenschap te controleren.
- De referentie valideren en, als deze geldig is, het verzoek door laten gaan zodat het MCP-verzoek van de client wordt uitgevoerd (bijvoorbeeld tools weergeven, een resource lezen of iets anders met MCP doen).

Vereis eerst bij het opstarten een leertoken aan de serverzijde:

```typescript
const token = process.env.MCP_TOKEN;
if (!token) throw new Error("Set MCP_TOKEN before starting the server");
```

Vergelijk vervolgens de referentie van het verzoek en wijs deze af als deze ontbreekt of ongeldig is:

```typescript
const supplied = Buffer.from(req.headers.authorization ?? "");
if (supplied.length !== expected.length || !timingSafeEqual(supplied, expected)) {
  res.writeHead(401, { "WWW-Authenticate": 'Bearer realm="local-mcp-lesson"' }).end("Unauthorized");
  return;
}
```

Een ongeldige referentie levert 401 op. Een geldige referentie met onvoldoende machtigingen voor een bewerking levert 403 op.

Een geaccepteerd verzoek wordt doorgestuurd naar de MCP-handler:

```typescript
// Only authenticated requests reach this adapter.
await handler(req, res);
```

We hebben de webserver ingesteld om middleware te accepteren die de referentie controleert die de client hopelijk meestuurt. En hoe zit het met de client zelf?

### -3- Een webverzoek met een referentie via een header versturen

We moeten ervoor zorgen dat de client de referentie meestuurt via de header. Omdat we daarvoor een MCP-client gaan gebruiken, moeten we uitzoeken hoe dat werkt.

**Python**

Voor de client moeten we een header met onze referentie meesturen, bijvoorbeeld als volgt:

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

Let op hoe we de `headers` eigenschap van de HTTP-client als volgt invullen `headers={"Authorization": f"Bearer {token}"}`. In Python SDK 2.x configureer je headers, time-outs en auth op de `httpx2.AsyncClient` die je doorgeeft aan `streamable_http_client`.

**TypeScript**

We kunnen dit in twee stappen oplossen:

1. Vul een configuratieobject met onze referentie.
2. Geef het configuratieobject door aan het transport.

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

Hierboven zie je hoe we een `options` object moesten maken en onze headers onder de `requestInit` eigenschap moesten plaatsen.

BELANGRIJK: Maar hoe kunnen we dit vanaf hier verbeteren? De huidige implementatie heeft namelijk een aantal problemen. Om te beginnen is het doorgeven van een referentie op deze manier behoorlijk riskant, tenzij je op zijn minst HTTPS gebruikt. Zelfs dan kan de referentie worden gestolen, dus heb je een systeem nodig waarmee je het token eenvoudig kunt intrekken en extra controles kunt uitvoeren, zoals waar ter wereld het verzoek vandaan komt en of verzoeken niet veel te vaak plaatsvinden (botachtig gedrag), kortom, er zijn allerlei aandachtspunten. 

Dit lokale voorbeeld is een uitgangspunt om te leren, geen ontwerp voor productie-
authenticatie. Verken hierna de JSON Web Token- (JWT-) indeling en de
aanvullende controles die een tokengebaseerd ontwerp vereist.

## JSON Web Tokens, JWT

Een JWT bevat claims en is vaak ondertekend, zodat een ontvanger de
integriteit kan controleren. Een JWT alleen authenticeert geen aanroeper en garandeert geen veilige
autorisatie:

- **Valideer vóór gebruik.** Controleer de handtekening, het toegestane algoritme, de uitgever,
  de doelgroep, de vervaldatum en alle andere claims die je beleid vereist. Een token decoderen
  is geen validatie.
- **Beperk de toegang.** Controleer scopes of rollen voor elke bewerking. Claims
  handhaven machtigingen niet automatisch, en een ondertekende payload is niet noodzakelijkerwijs
  versleuteld.
- **Bescherm referenties.** Gebruik buiten lokale loopback HTTPS, deel geen
  tokens en gebruik een levensduur die kort genoeg is voor de toepassing.
- **Plan voor intrekking.** Een zelfstandig token biedt niet automatisch ondersteuning voor
  intrekking of introspectie. Hiervoor is ondersteuning nodig van het identiteits-
  systeem en de resourceserver.

Identiteitsproviders kunnen tokens uitgeven als onderdeel van OAuth- en OpenID Connect-
flows. Deze lokale oefening laat de werking van tokens zien, geen volledige OAuth-flow.

## JWT-validatie verkennen

Op hoofdlijnen moeten we de volgende wijzigingen aanbrengen:

- **Leren hoe je een JWT-token maakt** en ervoor zorgt dat het van de client naar de server kan worden verzonden.
- **Een JWT-token valideren**, en, als het geldig is, de client toegang geven tot onze resources.
- **Veilige tokenopslag**. Hoe we dit token opslaan.
- **De routes beveiligen**. We moeten de routes beveiligen; in ons geval moeten we routes en specifieke MCP-functies beveiligen.
- **Tokenvernieuwing overwegen**. Een productie-identiteitssysteem kan
  vernieuwingstokens uitgeven en rouleren; deze lokale oefening implementeert die flow niet.

### -1- Een JWT-token maken

Om te beginnen bestaat een JWT-token uit de volgende onderdelen:

- **header**, het gebruikte algoritme en het tokentype.
- **payload**, claims, zoals sub (de gebruiker of entiteit die het token vertegenwoordigt. In een authenticatiescenario is dit meestal de gebruikers-ID), exp (wanneer het verloopt) role (de rol)
- **signature**, ondertekend met een geheim of een persoonlijke sleutel.

Hiervoor moeten we de header en payload maken en daarmee het gecodeerde token samenstellen.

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

In de bovenstaande code hebben we het volgende gedaan:

- Een token ondertekend met RS256 en een gegenereerde persoonlijke RSA-sleutel.
- Claims toegevoegd voor de uitgever, doelgroep, subject, client-ID, scope, uitgiftetijd en vervaldatum
  en het token vervolgens geverifieerd met de bijbehorende openbare sleutel.

**TypeScript**

We hebben enkele afhankelijkheden nodig om het JWT-token te kunnen maken.
Volg de [TypeScript-handleiding voor de oplossing](./solution/typescript/README.md) voor de
installatie. De generator vervangt `.env.token` zonder het token af te drukken of
te wijzigen `.env`. Deel het token niet en commit het bestand niet.
Op POSIX-systemen beperkt de generator de toegang tot nieuwe en bestaande tokenbestanden tot
alleen de eigenaar voordat ernaar wordt geschreven. Beperk op Windows zelf de ACL van het bestand;
POSIX-modusbits bieden geen bescherming via Windows-ACL's.

Afhankelijkheden

```sh

npm install jsonwebtoken
npm install --save-dev @types/jsonwebtoken
```

Nu we dat hebben ingesteld, maken we de header en de payload en stellen we daarmee het gecodeerde token samen.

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

Dit token is:

Ondertekend met HS256
Een uur geldig
Bevat claims zoals sub, name, admin, iat en exp.

### -2- Een token valideren

We moeten ook een token valideren. Dat moeten we op de server doen om zeker te weten dat wat de client ons stuurt inderdaad geldig is. We moeten hier veel controles uitvoeren, van het valideren van de structuur tot het controleren van de geldigheid. We raden je ook aan extra controles toe te voegen, bijvoorbeeld om na te gaan of de gebruiker in je systeem voorkomt en meer.

Om een token te valideren, moeten we het decoderen zodat we het kunnen lezen en vervolgens de geldigheid ervan kunnen controleren:

**Python**

```python
# After defining demonstrate() from the JWT lab:
claims = demonstrate()
print(claims)
```

De functie `demonstrate` controleert de handtekening met de openbare sleutel en
controleert de geconfigureerde claims. Validatiefouten leiden tot een uitzondering.

**TypeScript**

Hier moeten we `jwt.verify` aanroepen om een gedecodeerde versie van het token te krijgen die we verder kunnen analyseren. Als deze aanroep mislukt, betekent dat dat de structuur van het token onjuist is of dat het niet meer geldig is. 

```typescript
const claims = verifyToken(token);
if (!claims) throw new Error("Invalid or expired token");
```

OPMERKING: zoals eerder vermeld, moeten we aanvullende controles uitvoeren om te bevestigen dat dit token verwijst naar een gebruiker in ons systeem en dat die gebruiker de rechten heeft die het token aangeeft.

Laten we vervolgens kijken naar rolgebaseerde toegangscontrole, ook bekend als RBAC.

## Rolgebaseerde toegangscontrole toevoegen

Het idee is dat we willen aangeven dat verschillende rollen verschillende machtigingen hebben. We nemen bijvoorbeeld aan dat een beheerder alles kan doen, een gewone gebruiker kan lezen/en schrijven, en een gast alleen kan lezen. Dit zijn dus enkele mogelijke machtigingsniveaus:

- Admin.Write 
- User.Read
- Guest.Read

Rollen en OAuth-scopes zijn niet hetzelfde: een identiteitssysteem kan rollen aan
scopes koppelen, maar in de volgende voorbeelden worden scopes gecontroleerd en wordt die
koppeling niet geïmplementeerd. Een controle op endpointniveau geldt voor elk verzoek; fijnmaziger
autorisatie moet ook voor afzonderlijke bewerkingen worden afgedwongen.

**Python**

De [eerder beschreven verifierconfiguratie](#-2--implement-a-middleware-for-the-server)
gebruikt `required_scopes=["Admin.Write"]` voor het hele endpoint. Wijzig deze
instelling om een andere scope te vereisen. Dit is geen machtigingscontrole per tool.

Voer de server lokaal uit met validatie van Host en Origin:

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

Deze Node HTTP-handler controleert het token voordat elk verzoek wordt doorgestuurd.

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

De handler gebruikt `verifyToken`, en controleert vervolgens een kleine, hardgecodeerde onderwijsgebruikers-
lijst en de `User.Read` scope. Een echte applicatie heeft vertrouwde identiteits
gegevens en autorisatieregels nodig die passen bij elke bewerking.

De client stuurt zijn gegenereerde JWT naar de lokale handler:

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

Controleer vervolgens de autorisatie voor een specifieke MCP-tool.

### -3- RBAC toevoegen aan MCP

Autorisatie moet mogelijk ook verschillen per tool, resource of prompt. Dit
voorbeeld controleert een tokenschrijfbereik, niet rechtstreeks een rol. Een op rollen gebaseerd systeem zou
ook een vertrouwde koppeling van rollen aan machtigingen nodig hebben. De Python SDK maakt
het geverifieerde toegangstoken beschikbaar in een tool-handler:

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

De TypeScript-handler hierboven controleert `User.Read` voor het hele endpoint; deze
implementeert geen autorisatie per tool. Voeg een verzoekspecifieke controle toe voordat
je bevoorrechte bewerkingen uitvoert, in plaats van alleen op die endpoint-
controle te vertrouwen.

### Samenvatting

Probeer de authenticatie- en scopecontroles toe te passen in de onderstaande opdrachten.

## Opdracht 1: Bouw een MCP-server en -client met een bearer-credential

Hier pas je toe wat je hebt geleerd over het versturen van credentials via headers.

## Oplossing 1

[Oplossing 1](./code/README.md)

## Opdracht 2: Werk de oplossing uit Opdracht 1 bij zodat deze JWT gebruikt

Neem de eerste oplossing, maar laten we deze keer die verbeteren. 

Vervang de lokale vaste bearer-credential door de JWT-oefening.

## Oplossing 2

[Oplossing 2](./solution/README.md)

## Uitdaging

Voeg scopecontroles per tool toe, zoals in 'RBAC toevoegen aan MCP'. Voor op rollen gebaseerde
toegangscontrole moet je ook een vertrouwde koppeling van rollen aan machtigingen definiëren en afdwingen.

## Samenvatting

Deze les introduceert authenticatie, autorisatie, JSON Web Tokens (JWT's),
en op rollen gebaseerde toegangscontrole (RBAC). De lokale voorbeelden zijn leermiddelen,
geen vervanging voor identiteits- en autorisatiecontroles voor productie.

We hebben een solide basis gelegd met aangepaste JWT's, maar naarmate we opschalen, bewegen we ons richting een op standaarden gebaseerd identiteitsmodel. Door een IdP zoals Entra of Keycloak te gebruiken, kunnen we de uitgifte, validatie en het levenscyclusbeheer van tokens uitbesteden aan een vertrouwd platform — zodat we ons kunnen richten op app-logica en de gebruikerservaring.

Daarvoor hebben we een meer [geavanceerd hoofdstuk over Entra](../../05-AdvancedTopics/mcp-security-entra/README.md)

## Controleer je begrip

1. Wat is het verschil tussen authenticatie en autorisatie?
2. Betekent het bezit van een token dat een aanroeper elke tool mag aanroepen?

Authenticatie stelt vast wie de aanroeper is. Autorisatie bepaalt wat
die aanroeper mag doen. Controleer de autorisatie voor elke tool; een token alleen
geeft geen toegang tot elke bewerking.

## Wat nu?

- Volgende: [OAuth voor MCP](../../05-AdvancedTopics/mcp-oauth2-demo/README.md),
  gevolgd door [Microsoft Entra-beveiliging](../../05-AdvancedTopics/mcp-security-entra/README.md).
- Optioneel: [Andere MCP-hosts instellen](../12-mcp-hosts/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dit document is vertaald met behulp van de AI vertaaldienst [Co-op Translator](https://github.com/Azure/co-op-translator). Hoewel we streven naar nauwkeurigheid, dient u er rekening mee te houden dat geautomatiseerde vertalingen fouten of onnauwkeurigheden kunnen bevatten. Het originele document in de oorspronkelijke taal moet worden beschouwd als de gezaghebbende bron. Voor kritieke informatie wordt professionele menselijke vertaling aanbevolen. Wij zijn niet aansprakelijk voor eventuele misverstanden of verkeerde interpretaties die voortvloeien uit het gebruik van deze vertaling.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->