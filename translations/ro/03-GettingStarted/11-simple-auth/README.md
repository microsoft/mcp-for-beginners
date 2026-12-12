# Autentificare simplă

Această lecție se bazează pe [specificația MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Nivel:** Intermediar. **Durată estimată:** 60–120 de minute, fără configurare.
**Condiție prealabilă:** [Securitatea MCP](../../02-Security/README.md) și un
server MCP local funcțional.

**Parcurs:** [Anterior: Securitatea MCP](../../02-Security/README.md) |
[Următorul: OAuth pentru MCP](../../05-AdvancedTopics/mcp-oauth2-demo/README.md).

Această lecție prezintă acreditările și validarea tokenurilor înainte de lecția despre
OAuth. Un server de autorizare emite tokenuri de acces; serverul MCP este un
server de resurse care le validează înainte de a acorda accesul. Exemplul Python
necesită un emitent extern. Exemplele TypeScript folosesc acreditări locale de instruire
și nu reprezintă o implementare OAuth completă.

## Ce înseamnă autentificarea?

Auth este prescurtarea de la autentificare și autorizare. Ideea este că trebuie să facem două lucruri:

- **Autentificarea** stabilește identitatea apelantului.
- **Autorizarea**, este procesul prin care se determină dacă un utilizator ar trebui să aibă acces la resursele specifice pe care le solicită, de exemplu la aceste comenzi sau la aceste produse, ori dacă i se permite să citească un conținut, dar nu să îl șteargă.

## Acreditări: cum îi spunem sistemului cine suntem

Un client prezintă o acreditare unui server. Exemplele includ o parolă, o cheie
API sau un token de acces. O cheie API sau un token bearer nu identifică neapărat
o anumită persoană.

Aceasta presupune trimiterea ei printr-un antet numit „Authorization”, astfel:

```http
Authorization: Bearer secret123
```

Acesta ilustrează o acreditare bearer într-un exemplu demonstrativ, nu autentificarea HTTP Basic. Basic folosește un alt format de antet, `Authorization: Basic <base64(username:password)>`. Nu introduceți niciodată hardcodat niciunul dintre aceste tipuri de secrete într-o aplicație reală. Fluxul general funcționează astfel:

Utilizatorul solicită date clientului. Clientul trimite cererea și acreditarea sa
către server. Serverul fie returnează datele, fie răspunde cu
401 dacă acreditarea nu este validă.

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

Un nivel de autentificare verifică acreditările înainte de executarea handlerului MCP.
Exercițiul [Python](#-2--implement-a-middleware-for-the-server) configurează
SDK-ul să valideze tokenurile furnizate de emitent și să solicite domeniul `Admin.Write` .
De asemenea, verifică dacă o cerere fără acreditări primește o provocare 401.
Exercițiul clientului [TypeScript](#-3--send-web-request-with-credential-via-header)
trimite un token bearer către serverul local de instruire.

Exemplul Python basic necesită `mcp:read` în schimb; solicitați un token cu domeniul
solicitat de serverul pe care îl executați.

Serverul respinge acreditările lipsă sau nevalide cu 401. O acreditare validă
fără permisiunile necesare poate primi 403.

## Exercițiu: Implementarea autentificării

Să folosim ceea ce știm și să încercăm să implementăm acest lucru. Iată planul:

Server

- Creați un server web și o instanță MCP.
- Implementați un middleware pentru server.

Client 

- Trimiteți o cerere web cu o acreditare în antet.

### -1- Crearea unui server web și a unei instanțe MCP

> [!NOTE]
> Exemplele TypeScript folosesc SDK-ul modular 2.4.0, cu cereri autentificate și
> autonome `2026-07-28` . Nu există handshake de inițializare
> sau ID de sesiune de protocol. Consultați
> [Ce s-a schimbat în MCP: specificația 2026-07-28](../../01-CoreConcepts/mcp-2026-07-28.md).

În primul pas, trebuie să creăm instanța serverului web și serverul MCP.

**Python**

Creați un server MCP cu interfețele de autentificare din SDK-ul Python 2.3.0
și rulați aplicația sa HTTP fără stare. Urmați
[configurarea exemplului basic](./code/basic/python/README.md) sau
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

- Configurăm verificatorul, domeniul necesar și metadatele resursei protejate.
- Înregistrăm un instrument clock și rulăm serverul pe interfața loopback, cu verificări Host și Origin.

**TypeScript**

Aici creăm o instanță MCP Server.

```typescript
import { createMcpHandler, McpServer } from "@modelcontextprotocol/server";
import { toNodeHandler } from "@modelcontextprotocol/node";
```

Folosiți `createMcpHandler` pentru a crea un server nou pentru fiecare cerere. Autentificați înainte de a redirecționa către `toNodeHandler`; nu stocați transporturi de sesiune:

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

Handlerul deservește HTTP modern, pentru fiecare cerere. Nu inițializează sesiuni și nu deschide fluxuri GET independente.

Apoi, validați acreditarea primită înainte de a gestiona cererile MCP.

### -2- Implementarea unui middleware pentru server

Nivelul de autentificare verifică antetul `Authorization` înainte ca o cerere
să poată lista instrumente, citi o resursă sau apela o altă funcționalitate MCP. SDK-ul Python
furnizează acest nivel; exemplul TypeScript efectuează propria verificare locală a tokenului.

**Python**

SDK-ul furnizează nivelul de autentificare. Cu serverul în funcțiune, verificați o
cerere căreia îi lipsește antetul `Authorization` :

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

Aici trimitem un mesaj 401 Unauthorized, deoarece clientul nu reușește autentificarea.

O acreditare nevalidă ar trebui, de asemenea, să returneze 401 Unauthorized. O acreditare validă
fără permisiune poate primi 403 Forbidden. Configurați verificatorul SDK-ului:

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
audiența, semnătura, expirarea și revendicările necesare, folosind JWKS-ul emitentului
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

Nu includeți acreditările în codul sursă și configurați emitentul de încredere și
cheile acestuia printr-o configurație de implementare de încredere.

**TypeScript**

Serverul HTTP Node de mai sus verifică acreditările înainte de a redirecționa cererile.

Trebuie să:

- Interacționăm cu variabila request pentru a verifica acreditarea transmisă din `Authorization` proprietate.
- Validăm acreditarea și, dacă este validă, permitem continuarea cererii, astfel încât cererea MCP a clientului să facă ceea ce trebuie (de exemplu, să listeze instrumente, să citească o resursă sau orice altceva legat de MCP).

Mai întâi, solicitați la pornire un token de instruire pe partea serverului:

```typescript
const token = process.env.MCP_TOKEN;
if (!token) throw new Error("Set MCP_TOKEN before starting the server");
```

Apoi, comparați acreditarea cererii și respingeți-o dacă lipsește sau nu este validă:

```typescript
const supplied = Buffer.from(req.headers.authorization ?? "");
if (supplied.length !== expected.length || !timingSafeEqual(supplied, expected)) {
  res.writeHead(401, { "WWW-Authenticate": 'Bearer realm="local-mcp-lesson"' }).end("Unauthorized");
  return;
}
```

O acreditare nevalidă returnează 401. O acreditare validă, dar cu permisiuni insuficiente pentru o operațiune, returnează 403.

O cerere acceptată continuă către handlerul MCP:

```typescript
// Only authenticated requests reach this adapter.
await handler(req, res);
```

Am configurat serverul web să accepte un middleware care verifică acreditarea pe care, sperăm, ne-o trimite clientul. Dar clientul în sine?

### -3- Trimiterea unei cereri web cu o acreditare în antet

Trebuie să ne asigurăm că clientul transmite acreditarea prin antet. Deoarece vom folosi un client MCP pentru aceasta, trebuie să aflăm cum se face.

**Python**

Pentru client, trebuie să transmitem un antet cu acreditarea noastră, astfel:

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

Observați cum completăm proprietatea `headers` a clientului HTTP, astfel `headers={"Authorization": f"Bearer {token}"}`. În SDK-ul Python 2.x, antetele, expirarea și autentificarea se configurează pe obiectul `httpx2.AsyncClient` pe care îl transmiteți către `streamable_http_client`.

**TypeScript**

Putem rezolva acest lucru în doi pași:

1. Completăm un obiect de configurare cu acreditarea noastră.
2. Transmitem obiectul de configurare către transport.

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

Aici se vede mai sus cum a trebuit să creăm un obiect `options` și să plasăm antetele sub proprietatea `requestInit` .

IMPORTANT: Cum putem îmbunătăți lucrurile de aici? Ei bine, implementarea actuală are unele probleme. În primul rând, transmiterea unei acreditări în acest fel este destul de riscantă dacă nu aveți cel puțin HTTPS. Chiar și atunci, acreditarea poate fi furată, așa că aveți nevoie de un sistem în care să puteți revoca cu ușurință tokenul și să adăugați verificări suplimentare, cum ar fi de unde din lume provine, dacă cererea este trimisă prea des (comportament asemănător unui bot); pe scurt, există o mulțime de probleme de luat în considerare. 

Acest exemplu local este un punct de plecare pentru învățare, nu un proiect de
autentificare pentru producție. În continuare, explorați formatul JSON Web Token ((JWT)) și
verificările suplimentare necesare într-un sistem bazat pe tokenuri.

## JSON Web Tokenuri (JWT)

Un JWT conține revendicări și este adesea semnat, astfel încât destinatarul să-i poată verifica
integritatea. Un JWT, de unul singur, nu autentifică un apelant și nu garantează o
autorizare sigură:

- **Validați înainte de utilizare.** Verificați semnătura, algoritmul permis, emitentul,
  audiența, expirarea și orice alte revendicări impuse de politica dvs. Decodarea unui token
  nu înseamnă validare.
- **Limitați accesul.** Verificați domeniile sau rolurile pentru fiecare operațiune. Revendicările nu
  impun automat permisiuni, iar o valoare utilă semnată nu este neapărat
  criptată.
- **Protejați acreditările.** Folosiți HTTPS în afara interfeței loopback locale, evitați partajarea
  tokenurilor și folosiți durate de viață scurte, potrivite aplicației.
- **Planificați revocarea.** Un token autonom nu oferă automat
  revocare sau introspecție. Acestea necesită suport din partea sistemului de identitate
  și a serverului de resurse.

Furnizorii de identitate pot emite tokenuri ca parte a fluxurilor OAuth și OpenID Connect.
Acest exercițiu local prezintă mecanismele tokenurilor, nu un flux OAuth complet.

## Explorarea validării JWT

Așadar, la nivel general, trebuie să facem următoarele:

- **Să învățăm să construim un token JWT** și să-l pregătim pentru a fi trimis de la client la server.
- **Să validăm un token JWT**, și, dacă este valid, să permitem clientului să acceseze resursele noastre.
- **Stocarea sigură a tokenurilor**. Cum stocăm acest token.
- **Protejarea rutelor**. Trebuie să protejăm rutele; în cazul nostru, trebuie să protejăm rutele și anumite funcționalități MCP.
- **Luați în considerare reînnoirea tokenurilor**. Un sistem de identitate pentru producție poate emite și roti
  tokenuri de reîmprospătare; acest exercițiu local nu implementează acel flux.

### -1- Construirea unui token JWT

În primul rând, un token JWT are următoarele părți:

- **antet**, algoritmul folosit și tipul tokenului.
- **payload**, revendicări, precum sub (utilizatorul sau entitatea reprezentată de token. Într-un scenariu de autentificare, aceasta este de obicei ID-ul utilizatorului), exp (momentul expirării) role (rolul)
- **semnătură**, semnată cu un secret sau cu o cheie privată.

Pentru aceasta, va trebui să construim antetul și payload-ul, apoi să creăm tokenul codificat.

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
- Adăugat emitentul, audiența, subiectul, ID-ul clientului, domeniul, momentul emiterii și revendicările
  de expirare, apoi am verificat tokenul cu cheia publică corespunzătoare.

**TypeScript**

Aici avem nevoie de câteva dependențe care ne vor ajuta să construim tokenul JWT.
Urmați [ghidul soluției TypeScript](./solution/typescript/README.md) pentru
configurare. Generatorul înlocuiește `.env.token` fără să afișeze tokenul sau să modifice
fișierul `.env`. Nu partajați tokenul și nu trimiteți fișierul în commit.
Pe sistemele POSIX, generatorul restricționează accesul la fișierele noi și existente, astfel încât doar
proprietarul să le poată accesa înainte de scriere. În Windows, restricționați singuri ACL-ul fișierului;
biții de mod POSIX nu asigură protecția ACL din Windows.

Dependențe

```sh

npm install jsonwebtoken
npm install --save-dev @types/jsonwebtoken
```

Acum că avem toate acestea, să creăm antetul și payload-ul, iar apoi tokenul codificat.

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
Valabil timp de 1 oră
Include revendicări precum sub, name, admin, iat și exp.

### -2- Validarea unui token

Va trebui, de asemenea, să validăm tokenul. Ar trebui să facem acest lucru pe server, pentru a ne asigura că tokenul trimis de client este într-adevăr valid. Aici trebuie să efectuăm numeroase verificări, de la validarea structurii până la verificarea valabilității. Vă încurajăm să adăugați și alte verificări, de exemplu pentru a confirma că utilizatorul există în sistemul dvs.

Pentru a valida un token, trebuie să-l decodăm ca să-l putem citi, apoi să începem verificarea valabilității:

**Python**

```python
# After defining demonstrate() from the JWT lab:
claims = demonstrate()
print(claims)
```

Funcția `demonstrate` verifică semnătura folosind cheia publică și
verifică revendicările configurate. Eșecurile de validare generează o excepție.

**TypeScript**

Aici trebuie să apelăm `jwt.verify` pentru a obține o versiune decodificată a tokenului, pe care să o putem analiza în continuare. Dacă acest apel eșuează, înseamnă că structura tokenului este incorectă sau că acesta nu mai este valid. 

```typescript
const claims = verifyToken(token);
if (!claims) throw new Error("Invalid or expired token");
```

NOTĂ: după cum s-a menționat anterior, ar trebui să efectuăm verificări suplimentare pentru a ne asigura că acest token corespunde unui utilizator din sistemul nostru și că utilizatorul are drepturile declarate.

În continuare, să analizăm controlul accesului bazat pe roluri, cunoscut și ca RBAC.

## Adăugarea controlului accesului bazat pe roluri

Ideea este să exprimăm faptul că roluri diferite au permisiuni diferite. De exemplu, presupunem că un administrator poate face orice, un utilizator obișnuit poate citi și/scrie, iar un vizitator poate doar să citească. Prin urmare, iată câteva niveluri posibile de permisiuni:

- Admin.Write 
- User.Read
- Guest.Read

Rolurile și domeniile OAuth nu sunt același lucru: un sistem de identitate poate asocia rolurile cu
domeniile, dar exemplele următoare verifică domenii, fără să implementeze această
asociere. O verificare la nivel de endpoint se aplică fiecărei cereri; autorizarea
mai detaliată trebuie impusă și pentru operațiunile individuale.

**Python**

Configurația anterioară a [verificatorului](#-2--implement-a-middleware-for-the-server)
folosește `required_scopes=["Admin.Write"]` pentru întregul endpoint. Schimbați această
setare pentru a solicita un alt domeniu. Aceasta nu este o verificare a permisiunilor pentru fiecare instrument.

Rulați serverul local cu validarea Host și Origin:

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

Handlerul folosește `verifyToken`, apoi verifică o mică listă hardcodată de utilizatori pentru instruire
și `User.Read` scopul. O aplicație reală are nevoie de date de identitate de încredere
și de reguli de autorizare adecvate fiecărei operațiuni.

Clientul trimite JWT-ul generat către handlerul local:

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

Apoi, verifică autorizarea pentru un anumit instrument MCP.

### -3- Adăugați RBAC la MCP

Autorizarea poate fi, de asemenea, diferită în funcție de instrument, resursă sau prompt. Acest
exemplu verifică scopul unui token, nu direct un rol. Un sistem bazat pe roluri ar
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

Handlerul TypeScript de mai sus verifică `User.Read` pentru întregul endpoint; nu
implementează autorizarea per instrument. Adăugați o verificare specifică solicitării înainte de
a efectua orice operațiune privilegiată, în loc să vă bazați doar pe
verificarea endpointului.

### În concluzie

Încercați să aplicați verificările de autentificare și de scop în exercițiile de mai jos.

## Exercițiul 1: Creați un server și un client MCP folosind un credential de tip bearer

Aici veți pune în practică ceea ce ați învățat despre trimiterea credentialelor prin antete.

## Soluția 1

[Soluția 1](./code/README.md)

## Exercițiul 2: Actualizați soluția din Exercițiul 1 pentru a utiliza JWT

Porniți de la prima soluție, dar de data aceasta să o îmbunătățim. 

Înlocuiți credentialul local fix de tip bearer cu exercițiul despre JWT.

## Soluția 2

[Soluția 2](./solution/README.md)

## Provocare

Adăugați verificări ale scopului per instrument, precum cele din „Adăugați RBAC la MCP”. Pentru controlul
accesului bazat pe roluri, definiți și impuneți și o mapare de încredere între roluri și permisiuni.

## Rezumat

Această lecție prezintă autentificarea, autorizarea, JSON Web Token-urile (JWT-urile),
și controlul accesului bazat pe roluri (RBAC). Exemplele locale sunt instrumente didactice,
nu un substitut pentru mecanismele de control al identității și autorizării folosite în producție.

Am pus bazele solide folosind JWT-uri personalizate, dar, pe măsură ce ne dezvoltăm, ne îndreptăm către un model de identitate bazat pe standarde. Adoptarea unui IdP precum Entra sau Keycloak ne permite să externalizăm emiterea, validarea și gestionarea ciclului de viață al tokenurilor către o platformă de încredere — astfel, ne putem concentra asupra logicii aplicației și a experienței utilizatorilor.

Pentru aceasta, avem un capitol mai [avansat despre Entra](../../05-AdvancedTopics/mcp-security-entra/README.md)

## Verificați-vă cunoștințele

1. Care este diferența dintre autentificare și autorizare?
2. Faptul că deține un token înseamnă că un apelant poate invoca orice instrument?

Autentificarea stabilește cine este apelantul. Autorizarea decide ce
poate face apelantul respectiv. Verificați autorizarea pentru fiecare instrument; un token singur nu
oferă acces la toate operațiunile.

## Ce urmează

- Urmează: [OAuth pentru MCP](../../05-AdvancedTopics/mcp-oauth2-demo/README.md),
  urmat de [securitatea Microsoft Entra](../../05-AdvancedTopics/mcp-security-entra/README.md).
- Opțional: [Configurați alte gazde MCP](../12-mcp-hosts/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->