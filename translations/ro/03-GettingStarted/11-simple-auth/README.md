# Autentificare și autorizare simple

Această lecție vizează [specificația MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Nivel:** Intermediar. **Durată estimată:** 60–120 de minute, fără configurare.
**Cerință preliminară:** [Securitatea MCP](../../02-Security/README.md) și un server MCP local
funcțional.

**Parcurs:** [Anterior: Securitatea MCP](../../02-Security/README.md) |
[Următorul: OAuth pentru MCP](../../05-AdvancedTopics/mcp-oauth2-demo/README.md).

Această lecție prezintă credențialele și validarea tokenurilor înaintea
lecției despre OAuth. Un server de autorizare emite tokenuri de acces; serverul MCP este un
server de resurse care le validează înainte de a acorda accesul. Exemplul Python
necesită un emitent extern. Exemplele TypeScript folosesc credențiale locale
pentru instruire și nu reprezintă o implementare OAuth completă.

## La ce ne referim prin auth?

Auth este prescurtarea pentru autentificare și autorizare. Ideea este că trebuie să facem două lucruri:

- **Autentificarea** stabilește identitatea apelantului.
- **Autorizarea**, este procesul prin care se stabilește dacă un utilizator ar trebui să aibă acces la resursele specifice solicitate, de exemplu la anumite comenzi sau produse, ori dacă are voie să citească un conținut, dar nu să îl șteargă.

## Credențiale: cum îi spunem sistemului cine suntem

Un client prezintă o credențială unui server. Exemplele includ o parolă, o
cheie API sau un token de acces. O cheie API sau un token bearer nu identifică neapărat
o anumită persoană.

Aceasta este trimisă printr-un antet numit „Authorization”, astfel:

```http
Authorization: Bearer secret123
```

Acesta este un exemplu simplificat de credențială bearer, nu de autentificare HTTP Basic. Basic folosește o altă formă de antet, `Authorization: Basic <base64(username:password)>`. Nu include niciodată direct în cod niciunul dintre aceste tipuri de secrete într-o aplicație reală. Fluxul general funcționează astfel:

Utilizatorul cere date clientului. Clientul trimite cererea și
credențiala sa către server. Serverul fie returnează datele, fie răspunde cu
401 când credențiala nu este validă.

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

Un strat de autentificare verifică credențialele înainte de rularea handlerului MCP.
Exercițiul [Python](#-2--implement-a-middleware-for-the-server) configurează
SDK-ul să valideze tokenurile furnizate de emitent și să solicite scope-ul `Admin.Write` .
De asemenea, verifică dacă o cerere fără credențiale primește un răspuns de autentificare 401.
Exercițiul pentru [clientul TypeScript](#-3--send-web-request-with-credential-via-header)
trimite un token bearer către serverul local de instruire.

Exemplul de bază Python necesită în schimb `mcp:read` ; solicită un token cu
scope-ul cerut de serverul pe care îl rulezi.

Serverul respinge cu 401 credențialele lipsă sau nevalide. O credențială validă
care nu are permisiunea necesară poate primi 403.

## Exercițiu: Implementarea autentificării

Să aplicăm ce am învățat și să încercăm să implementăm autentificarea. Iată planul:

Server

- Creează un server web și o instanță MCP.
- Implementează un middleware pentru server.

Client 

- Trimite o cerere web cu credențiala într-un antet.

### -1- Creează un server web și o instanță MCP

> [!NOTE]
> Exemplele TypeScript folosesc SDK-ul modular 2.4.0 cu cereri
> autentificate și autonome `2026-07-28` . Nu există un handshake de inițializare
> sau un ID de sesiune de protocol. Consultă
> [Ce s-a schimbat în MCP: Specificația 2026-07-28](../../01-CoreConcepts/mcp-2026-07-28.md).

În primul pas, trebuie să creăm instanța serverului web și serverul MCP.

**Python**

Creează un server MCP folosind interfețele de autentificare din Python SDK 2.3.0
și rulează aplicația sa HTTP fără stare. Urmează
[configurarea exemplului de bază](./code/basic/python/README.md) sau
[configurarea soluției](./solution/python/README.md) într-un mediu separat.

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

În acest cod:

- Configurăm verificatorul, scope-ul necesar și metadatele resursei protejate.
- Înregistrăm un instrument de ceas și rulăm serverul pe loopback, cu verificări Host și Origin.

**TypeScript**

Aici creăm o instanță a serverului MCP.

```typescript
import { createMcpHandler, McpServer } from "@modelcontextprotocol/server";
import { toNodeHandler } from "@modelcontextprotocol/node";
```

Folosește `createMcpHandler` pentru a construi un server nou pentru fiecare cerere. Autentifică cererea înainte de a o redirecționa către `toNodeHandler`; nu stoca transporturile de sesiune:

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

Handlerul gestionează cereri HTTP moderne, individuale. Nu inițializează sesiuni și nu deschide fluxuri GET independente.

În continuare, validează credențiala primită înainte de a procesa cererile MCP.

### -2- Implementează un middleware pentru server

Stratul de autentificare verifică antetul `Authorization` înainte ca o cerere
să poată lista instrumente, citi o resursă sau apela o altă funcționalitate MCP. SDK-ul Python
furnizează acest strat; exemplul TypeScript efectuează propria verificare locală a tokenului.

**Python**

SDK-ul furnizează stratul de autentificare. Cu serverul pornit, verifică o
cerere care omite antetul `Authorization` :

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

Aici trimitem un mesaj 401 Unauthorized deoarece clientul nu trece de autentificare.

O credențială nevalidă ar trebui să returneze și ea 401 Unauthorized. O credențială validă
fără permisiunea necesară poate primi 403 Forbidden. Configurează verificatorul SDK-ului:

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

Implementarea `JWTVerifier` din soluție validează emitentul,
audiența, semnătura, expirarea și claim-urile necesare folosind JWKS-ul emitentului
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

Nu include credențialele în codul sursă și configurează emitentul de încredere și
cheile acestuia printr-o configurație de implementare de încredere.

**TypeScript**

Serverul HTTP Node de mai sus verifică credențialele înainte de a redirecționa cererile.

Trebuie să:

- Accesăm variabila cererii pentru a verifica credențiala transmisă în proprietatea `Authorization` .
- Validăm credențiala și, dacă este validă, permitem continuarea cererii MCP a clientului (de exemplu, pentru a lista instrumente, a citi o resursă sau a efectua orice altă operație MCP).

Mai întâi, solicită la pornire un token de instruire pe partea de server:

```typescript
const token = process.env.MCP_TOKEN;
if (!token) throw new Error("Set MCP_TOKEN before starting the server");
```

Apoi, compară credențiala din cerere și respinge-o dacă lipsește sau este nevalidă:

```typescript
const supplied = Buffer.from(req.headers.authorization ?? "");
if (supplied.length !== expected.length || !timingSafeEqual(supplied, expected)) {
  res.writeHead(401, { "WWW-Authenticate": 'Bearer realm="local-mcp-lesson"' }).end("Unauthorized");
  return;
}
```

O credențială nevalidă returnează 401. O credențială validă, dar cu permisiuni insuficiente pentru o operație, returnează 403.

O cerere acceptată este transmisă handlerului MCP:

```typescript
// Only authenticated requests reach this adapter.
await handler(req, res);
```

Am configurat serverul web să accepte un middleware care verifică credențiala pe care clientul ar trebui să ne-o trimită. Dar cum rămâne cu clientul?

### -3- Trimite o cerere web cu credențiala într-un antet

Trebuie să ne asigurăm că clientul transmite credențiala prin antet. Deoarece vom folosi un client MCP, trebuie să aflăm cum se face acest lucru.

**Python**

Pentru client, trebuie să transmitem un antet cu credențiala noastră, astfel:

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

Observă cum completăm proprietatea `headers` a clientului HTTP, astfel `headers={"Authorization": f"Bearer {token}"}`. În Python SDK 2.x, antetele, expirările și autentificarea sunt configurate pe `httpx2.AsyncClient` pe care îl transmiți către `streamable_http_client`.

**TypeScript**

Putem rezolva acest lucru în doi pași:

1. Completează un obiect de configurare cu credențiala noastră.
2. Transmite obiectul de configurare către transport.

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

Mai sus poți vedea cum a trebuit să creăm un obiect `options` și să plasăm antetele în proprietatea `requestInit` .

IMPORTANT: Cum putem îmbunătăți soluția de aici? Implementarea actuală are câteva probleme. În primul rând, transmiterea unei credențiale în acest mod este destul de riscantă dacă nu folosești cel puțin HTTPS. Chiar și așa, credențiala poate fi furată, așa că ai nevoie de un sistem în care poți revoca ușor tokenul și poți adăuga verificări suplimentare, precum locul din lume de unde provine sau dacă cererea este făcută mult prea des (comportament similar unui bot): pe scurt, există o mulțime de aspecte de luat în considerare. 

Acest exemplu local este un punct de plecare pentru învățare, nu un
model de autentificare pentru producție. În continuare, explorează formatul JSON Web Token (JWT) și
verificările suplimentare necesare unui model bazat pe tokenuri.

## JSON Web Tokens, JWT

Un JWT conține claim-uri și este adesea semnat pentru ca destinatarul să îi poată verifica
integritatea. Un JWT singur nu autentifică un apelant și nu garantează o
autorizare sigură:

- **Validează înainte de utilizare.** Verifică semnătura, algoritmul permis, emitentul,
  audiența, expirarea și orice alte claim-uri cerute de politica ta. Decodarea unui token
  nu înseamnă validare.
- **Limitează accesul.** Verifică scope-urile sau rolurile pentru fiecare operație. Claim-urile nu
  impun automat permisiuni, iar un payload semnat nu este neapărat
  criptat.
- **Protejează credențialele.** Folosește HTTPS în afara loopback-ului local, evită partajarea
  tokenurilor și folosește durate de viață scurte, adecvate aplicației.
- **Planifică revocarea.** Un token autonom nu oferă automat
  revocare sau introspecție. Acestea necesită suport din partea sistemului de identitate
  și a serverului de resurse.

Furnizorii de identitate pot emite tokenuri în cadrul fluxurilor OAuth și OpenID Connect
. Acest exercițiu local arată mecanismele tokenurilor, nu un flux OAuth complet.

## Explorarea validării JWT

Așadar, la nivel general, modificările pe care trebuie să le facem sunt:

- **Să învățăm să construim un token JWT** și să îl pregătim pentru a fi trimis de la client la server.
- **Să validăm un token JWT**, și, dacă este valid, să permitem clientului accesul la resursele noastre.
- **Stocarea sigură a tokenului**. Cum stocăm acest token.
- **Protejarea rutelor**. Trebuie să protejăm rutele și, în cazul nostru, funcționalitățile MCP specifice.
- **Luarea în considerare a reînnoirii tokenurilor**. Un sistem de identitate de producție poate emite și roti
  tokenuri de reîmprospătare; acest exercițiu local nu implementează acel flux.

### -1- Construiește un token JWT

Mai întâi, un token JWT are următoarele părți:

- **header**, algoritmul utilizat și tipul tokenului.
- **payload**, claim-uri, precum sub (utilizatorul sau entitatea pe care o reprezintă tokenul. Într-un scenariu de autentificare, acesta este de obicei ID-ul utilizatorului), exp (momentul expirării) role (rolul)
- **signature**, semnată cu un secret sau o cheie privată.

Pentru aceasta, va trebui să construim header-ul, payload-ul și tokenul codificat.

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

În codul de mai sus am:

- Semnat un token folosind RS256 și o cheie privată RSA generată.
- Adăugat claim-uri pentru emitent, audiență, subiect, ID-ul clientului, scope, momentul emiterii și expirare,
  apoi am verificat tokenul cu cheia publică corespunzătoare.

**TypeScript**

Aici vom avea nevoie de câteva dependențe care ne vor ajuta să construim tokenul JWT.
Urmează [ghidul soluției TypeScript](./solution/typescript/README.md) pentru
configurare. Generatorul său înlocuiește `.env.token` fără a afișa tokenul sau
a modifica `.env`. Nu partaja tokenul și nu adăuga fișierul într-un commit.
Pe sistemele POSIX, generatorul restricționează accesul la fișierele de token noi și existente
doar la proprietar înainte de scriere. Pe Windows, restricționează chiar tu ACL-ul fișierului;
biții de mod POSIX nu oferă protecție prin ACL Windows.

Dependențe

```sh

npm install jsonwebtoken
npm install --save-dev @types/jsonwebtoken
```

Acum că avem acestea pregătite, să creăm header-ul și payload-ul, iar cu ajutorul lor să creăm tokenul codificat.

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

Acest token este:

Semnat folosind HS256
Valabil timp de o oră
Include claim-uri precum sub, name, admin, iat și exp.

### -2- Validează un token

Va trebui, de asemenea, să validăm un token pe server, pentru a ne asigura că ceea ce ne trimite clientul este într-adevăr valid. Trebuie să facem multe verificări, de la structura sa până la valabilitate. Ești încurajat să adaugi și alte verificări, de exemplu pentru a vedea dacă utilizatorul se află în sistemul tău.

Pentru a valida un token, trebuie să îl decodificăm astfel încât să îl putem citi, apoi să începem verificarea validității sale:

**Python**

```python
# After defining demonstrate() from the JWT lab:
claims = demonstrate()
print(claims)
```

Funcția `demonstrate` verifică semnătura cu cheia publică și
verifică claim-urile configurate. Eșecurile de validare generează o excepție.

**TypeScript**

Aici trebuie să apelăm `jwt.verify` pentru a obține o versiune decodificată a tokenului, pe care o putem analiza mai departe. Dacă acest apel eșuează, înseamnă că structura tokenului este incorectă sau că acesta nu mai este valid. 

```typescript
const claims = verifyToken(token);
if (!claims) throw new Error("Invalid or expired token");
```

NOTĂ: După cum am menționat anterior, ar trebui să efectuăm verificări suplimentare pentru a ne asigura că acest token identifică un utilizator din sistemul nostru și că utilizatorul are drepturile pe care pretinde că le are.

În continuare, să analizăm controlul accesului bazat pe roluri, cunoscut și ca RBAC.

## Adăugarea controlului accesului bazat pe roluri

Ideea este să exprimăm faptul că roluri diferite au permisiuni diferite. De exemplu, presupunem că un administrator poate face orice, că un utilizator obișnuit poate citi/scrie și că un vizitator poate doar citi. Prin urmare, iată câteva niveluri posibile de permisiune:

- Admin.Write 
- User.Read
- Guest.Read

Rolurile și scope-urile OAuth nu sunt același lucru: un sistem de identitate poate asocia roluri cu
scope-uri, dar exemplele următoare verifică scope-uri în loc să implementeze această
asociere. O verificare la nivelul întregului endpoint se aplică fiecărei cereri;
autorizarea mai granulară trebuie impusă și pentru operațiile individuale.

**Python**

Configurația [anterioară a verificatorului](#-2--implement-a-middleware-for-the-server)
folosește `required_scopes=["Admin.Write"]` pentru întregul endpoint. Modifică această
setare pentru a solicita un alt scope. Aceasta nu este o verificare a permisiunilor pentru fiecare instrument.

Rulează serverul local cu validarea Host și Origin:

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

Acest handler HTTP Node verifică tokenul înainte de a redirecționa fiecare cerere.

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

Handlerul utilizează `verifyToken`, apoi verifică o listă restrânsă, hardcodată, de utilizatori de instruire
și `User.Read` scopul. O aplicație reală are nevoie de date de identitate de încredere
și de reguli de autorizare adecvate fiecărei operațiuni.

Clientul trimite JWT-ul generat de acesta către handlerul local:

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

În continuare, verifică autorizarea pentru un anumit instrument MCP.

### Adăugarea RBAC la MCP

Este posibil ca autorizarea să trebuiască să difere și în funcție de instrument, resursă sau prompt. Acest
exemplu verifică domeniul unui token, nu direct un rol. Un sistem bazat pe roluri ar
avea nevoie și de o mapare de încredere între roluri și permisiuni. SDK-ul Python face
tokenul de acces verificat disponibil într-un handler de instrument:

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

Handlerul TypeScript de mai sus verifică `User.Read` pentru întregul endpoint; acesta
nu implementează autorizarea per instrument. Adaugă o verificare specifică cererii înainte de
a efectua orice operațiune privilegiată, în loc să te bazezi doar pe verificarea de la nivelul endpointului
luată separat.

### În concluzie

Încearcă să aplici verificările de autentificare și de domeniu în exercițiile de mai jos.

## Tema 1: Construiește un server și un client MCP folosind o acreditare de tip bearer

Aici vei folosi ceea ce ai învățat despre trimiterea acreditărilor prin antete.

## Soluția 1

[Soluția 1](./code/README.md)

## Tema 2: Actualizează soluția din Tema 1 pentru a utiliza JWT

Pornește de la prima soluție, dar de data aceasta hai să o îmbunătățim. 

Înlocuiește acreditarea bearer fixă locală cu exercițiul JWT.

## Soluția 2

[Soluția 2](./solution/README.md)

## Provocare

Adaugă verificări de domeniu per instrument, precum cele din „Adăugarea RBAC la MCP”. Pentru controlul
accesului bazat pe roluri, definește și aplică o mapare de încredere între roluri și permisiuni.

## Rezumat

Această lecție prezintă autentificarea, autorizarea, tokenurile web JSON ((JWT)),
și controlul accesului bazat pe roluri ((RBAC)). Exemplele locale sunt instrumente didactice,
nu înlocuiesc controalele de identitate și autorizare necesare în producție.

Am pus o bază solidă cu JWT-uri personalizate, dar, pe măsură ce ne extindem, ne îndreptăm către un model de identitate bazat pe standarde. Adoptarea unui IdP precum Entra sau Keycloak ne permite să externalizăm emiterea, validarea și gestionarea ciclului de viață al tokenurilor către o platformă de încredere, lăsându-ne să ne concentrăm asupra logicii aplicației și a experienței utilizatorului.

Pentru asta, avem un capitol mai [avansat despre Entra](../../05-AdvancedTopics/mcp-security-entra/README.md)

## Verifică-ți cunoștințele

1. Care este diferența dintre autentificare și autorizare?
2. Faptul că un apelant deține un token înseamnă că poate invoca orice instrument?

Autentificarea stabilește cine este apelantul. Autorizarea decide ce
poate face acel apelant. Verifică autorizarea pentru fiecare instrument; un token, de unul singur, nu
acordă acces la fiecare operațiune.

## Ce urmează

- Urmează: [OAuth pentru MCP](../../05-AdvancedTopics/mcp-oauth2-demo/README.md),
  urmat de [securitatea Microsoft Entra](../../05-AdvancedTopics/mcp-security-entra/README.md).
- Opțional: [Configurează alte gazde MCP](../12-mcp-hosts/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->