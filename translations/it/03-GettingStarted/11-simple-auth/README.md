# Autenticazione semplice

Questa lezione è pensata per [specifica MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Livello:** Intermedio. **Stima della durata:** 60–120 minuti, esclusa la configurazione.
**Prerequisito:** [Sicurezza MCP](../../02-Security/README.md) e un
server MCP locale funzionante.

**Percorso:** [Precedente: sicurezza MCP](../../02-Security/README.md) |
[Successivo: OAuth per MCP](../../05-AdvancedTopics/mcp-oauth2-demo/README.md).

Questa lezione introduce le credenziali e la convalida dei token prima della lezione su
OAuth. Un server di autorizzazione emette token di accesso; il server MCP è un
server delle risorse che li convalida prima di concedere l'accesso. L'esempio Python
richiede un emittente esterno. Gli esempi TypeScript usano credenziali didattiche
locali e non costituiscono un'implementazione OAuth completa.

## Autenticazione: cosa intendiamo?

Auth è l'abbreviazione di autenticazione e autorizzazione. L'idea è che dobbiamo fare due cose:

- **Autenticazione** stabilisce l'identità di chi effettua la chiamata.
- **Autorizzazione**, è il processo che determina se un utente deve avere accesso alle specifiche risorse che richiede, ad esempio questi ordini o questi prodotti, oppure se può leggere i contenuti ma non eliminarli.

## Credenziali: come comunichiamo al sistema chi siamo

Un client presenta una credenziale a un server. Tra gli esempi ci sono una password, una chiave
API o un token di accesso. Una chiave API o un token bearer non identificano necessariamente
una persona specifica.

Questo comporta l'invio tramite un'intestazione chiamata "Authorization", come segue:

```http
Authorization: Bearer secret123
```

Questo mostra una credenziale bearer in un esempio didattico, non l'autenticazione HTTP Basic. Basic usa una forma diversa dell'intestazione `Authorization: Basic <base64(username:password)>`. Non inserire mai credenziali di alcun tipo direttamente nel codice di un'applicazione reale. Il flusso complessivo funziona nel modo seguente:

L'utente chiede dati al client. Il client invia la richiesta e la propria
credenziale al server. Il server restituisce i dati oppure risponde con
401 se la credenziale non è valida.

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

Un livello di autenticazione controlla le credenziali prima dell'esecuzione del gestore MCP.
L'esercizio [Python](#-2--implement-a-middleware-for-the-server) configura
l'SDK per convalidare i token forniti dall'emittente e richiedere l'ambito `Admin.Write` .
Verifica inoltre che una richiesta senza credenziali riceva una sfida 401.
L'esercizio [del client TypeScript](#-3--send-web-request-with-credential-via-header)
invia un token bearer al server didattico locale.

L'esempio Python per l'autenticazione di base richiede `mcp:read` ; richiedi un token con l'ambito
richiesto dal server in esecuzione.

Il server rifiuta le credenziali mancanti o non valide con 401. Una credenziale valida
ma priva delle autorizzazioni necessarie può ricevere 403.

## Esercizio: implementare l'autenticazione

Mettiamo alla prova quanto appreso e proviamo a implementarlo. Ecco il piano:

Server

- Crea un server Web e un'istanza MCP.
- Implementa un middleware per il server.

Client 

- Invia una richiesta Web con la credenziale nell'intestazione.

### -1- Creare un server Web e un'istanza MCP

> [!NOTE]
> Gli esempi TypeScript usano l'SDK modulare 2.4.0 con richieste autenticate e
> autocontenute `2026-07-28` . Non è previsto alcun handshake di inizializzazione
> né ID di sessione del protocollo. Vedi
> [Novità di MCP: la specifica 2026-07-28](../../01-CoreConcepts/mcp-2026-07-28.md).

Per prima cosa, dobbiamo creare l'istanza del server Web e il server MCP.

**Python**

Crea un server MCP con le interfacce di autenticazione dell'SDK Python 2.3.0
ed esegui la sua app HTTP senza stato. Segui la configurazione dell'esempio
[di base](./code/basic/python/README.md) oppure quella della
[soluzione](./solution/python/README.md) in un ambiente separato.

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

In questo codice:

- Configuriamo il verificatore, l'ambito richiesto e i metadati della risorsa protetta.
- Registriamo uno strumento orologio ed eseguiamo il server su loopback con controlli Host e Origin.

**TypeScript**

Qui creiamo un'istanza del server MCP.

```typescript
import { createMcpHandler, McpServer } from "@modelcontextprotocol/server";
import { toNodeHandler } from "@modelcontextprotocol/node";
```

Usa `createMcpHandler` per creare un nuovo server a ogni richiesta. Autentica prima di inoltrare la richiesta a `toNodeHandler`; non archiviare i trasporti di sessione:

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

Il gestore serve HTTP moderno per richiesta. Non inizializza sessioni né apre flussi GET autonomi.

Ora convalida la credenziale in ingresso prima di gestire le richieste MCP.

### -2- Implementare un middleware per il server

Il livello di autenticazione controlla l'intestazione `Authorization` prima che una richiesta
possa elencare strumenti, leggere una risorsa o richiamare un'altra funzionalità MCP. L'SDK Python
fornisce questo livello; l'esempio TypeScript esegue un controllo locale del token.

**Python**

L'SDK fornisce il livello di autenticazione. Con il server in esecuzione, controlla una
richiesta priva dell'intestazione `Authorization` :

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

Qui inviamo un messaggio 401 non autorizzato perché il client non supera l'autenticazione.

Anche una credenziale non valida dovrebbe restituire 401 Unauthorized. Una credenziale valida
ma priva delle autorizzazioni necessarie può ricevere 403 Forbidden. Configura il verificatore dell'SDK:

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

L' `JWTVerifier` implementazione nella soluzione convalida l'emittente,
il pubblico, la firma, la scadenza e le attestazioni richieste usando le JWKS dell'emittente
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

Non inserire le credenziali nel codice sorgente e configura l'emittente attendibile e
le relative chiavi tramite una configurazione di distribuzione attendibile.

**TypeScript**

Il server HTTP Node precedente controlla le credenziali prima di inoltrare le richieste.

Dobbiamo:

- Interagire con la variabile della richiesta per controllare la credenziale passata nella `Authorization` proprietà.
- Convalidare la credenziale e, se è valida, lasciare proseguire la richiesta affinché il client esegua l'operazione MCP prevista (ad esempio elencare gli strumenti, leggere una risorsa o qualsiasi altra operazione MCP).

Per prima cosa, richiedi all'avvio un token didattico lato server:

```typescript
const token = process.env.MCP_TOKEN;
if (!token) throw new Error("Set MCP_TOKEN before starting the server");
```

Poi confronta la credenziale della richiesta e rifiuta quelle mancanti o non valide:

```typescript
const supplied = Buffer.from(req.headers.authorization ?? "");
if (supplied.length !== expected.length || !timingSafeEqual(supplied, expected)) {
  res.writeHead(401, { "WWW-Authenticate": 'Bearer realm="local-mcp-lesson"' }).end("Unauthorized");
  return;
}
```

Una credenziale non valida restituisce 401. Una credenziale valida ma con autorizzazioni insufficienti per un'operazione restituisce 403.

Una richiesta accettata prosegue verso il gestore MCP:

```typescript
// Only authenticated requests reach this adapter.
await handler(req, res);
```

Abbiamo configurato il server Web per accettare un middleware che controlla la credenziale che, si spera, il client ci invia. E il client?

### -3- Inviare una richiesta Web con la credenziale nell'intestazione

Dobbiamo assicurarci che il client passi la credenziale nell'intestazione. Poiché useremo un client MCP per farlo, dobbiamo capire come procedere.

**Python**

Per il client, dobbiamo passare un'intestazione con la nostra credenziale, come segue:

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

Nota come valorizziamo la `headers` proprietà del client HTTP, come segue `headers={"Authorization": f"Bearer {token}"}`. Nell'SDK Python 2.x, le intestazioni, i timeout e l'autenticazione si configurano sull' `httpx2.AsyncClient` che passi a `streamable_http_client`.

**TypeScript**

Possiamo procedere in due passaggi:

1. Valorizzare un oggetto di configurazione con la nostra credenziale.
2. Passare l'oggetto di configurazione al trasporto.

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

Qui sopra puoi vedere che abbiamo dovuto creare un oggetto `options` e inserire le nostre intestazioni nella proprietà `requestInit` .

IMPORTANTE: come possiamo migliorare questa soluzione? L'implementazione attuale presenta alcuni problemi. Innanzitutto, passare una credenziale in questo modo è piuttosto rischioso se non si usa almeno HTTPS. Anche in quel caso la credenziale può essere sottratta, quindi serve un sistema che permetta di revocare facilmente il token e aggiungere ulteriori controlli, ad esempio da quale parte del mondo proviene la richiesta e se viene effettuata con una frequenza eccessiva (comportamento simile a quello di un bot). In breve, ci sono moltissimi aspetti da considerare. 

Questo esempio locale è un punto di partenza per imparare, non un progetto di
autenticazione per la produzione. Ora approfondisci il formato JSON Web Token ((JWT)) e i
controlli aggiuntivi necessari per un sistema basato su token.

## JSON Web Token (JWT)

Un JWT contiene attestazioni e spesso è firmato, così che il destinatario possa verificarne
l'integrità. Un JWT, da solo, non autentica chi effettua la chiamata né garantisce un'autorizzazione
sicura:

- **Convalida prima dell'uso.** Controlla la firma, l'algoritmo consentito, l'emittente,
  il pubblico, la scadenza e tutte le altre attestazioni richieste dai criteri. Decodificare un token
  non equivale a convalidarlo.
- **Limita l'accesso.** Controlla gli ambiti o i ruoli per ogni operazione. Le attestazioni non
  applicano automaticamente le autorizzazioni e un payload firmato non è necessariamente
  cifrato.
- **Proteggi le credenziali.** Usa HTTPS al di fuori del loopback locale, evita di condividere
  i token e imposta durate brevi adeguate all'applicazione.
- **Pianifica la revoca.** Un token autonomo non offre automaticamente
  funzionalità di revoca o introspezione. Queste richiedono il supporto del sistema di identità
  e del server delle risorse.

I provider di identità possono emettere token nell'ambito dei flussi OAuth e OpenID Connect.
Questo esercizio locale mostra il funzionamento dei token, non un flusso OAuth completo.

## Esplorare la convalida dei JWT

In sintesi, le modifiche da apportare sono:

- **Imparare a creare un token JWT** e prepararlo per l'invio dal client al server.
- **Convalidare un token JWT**, e, se è valido, consentire al client di accedere alle nostre risorse.
- **Archiviazione sicura dei token**. Come archiviare questo token.
- **Proteggere le route**. Dobbiamo proteggere le route e, nel nostro caso, anche specifiche funzionalità MCP.
- **Considerare il rinnovo dei token**. Un sistema di identità per la produzione può emettere e ruotare
  token di aggiornamento; questo esercizio locale non implementa tale flusso.

### -1- Creare un token JWT

Per prima cosa, un token JWT è composto dalle seguenti parti:

- **intestazione**, algoritmo utilizzato e tipo di token.
- **payload**, attestazioni, come sub (l'utente o l'entità rappresentata dal token. In un contesto di autenticazione, di solito è l'ID utente), exp (quando scade) role (il ruolo)
- **firma**, firmata con un segreto o una chiave privata.

A questo scopo, dovremo creare l'intestazione e il payload, quindi generare il token codificato.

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

Nel codice qui sopra abbiamo:

- Firmato un token con RS256 e una chiave privata RSA generata.
- Aggiunto le attestazioni issuer, audience, subject, client ID, scope, orario di emissione e scadenza
  , quindi verificato il token con la chiave pubblica corrispondente.

**TypeScript**

Qui ci serviranno alcune dipendenze che ci aiuteranno a creare il token JWT.
Segui la [guida della soluzione TypeScript](./solution/typescript/README.md) per la
configurazione. Il generatore sostituisce `.env.token` senza stampare il token né
modificare `.env`. Non condividere il token né eseguire il commit del file.
Nei sistemi POSIX, il generatore limita l'accesso ai file dei token, nuovi ed esistenti,
al solo proprietario prima della scrittura. Su Windows, limita autonomamente l'ACL del file;
i bit di modalità POSIX non proteggono le ACL di Windows.

Dipendenze

```sh

npm install jsonwebtoken
npm install --save-dev @types/jsonwebtoken
```

Ora che abbiamo predisposto tutto, creiamo l'intestazione e il payload per generare il token codificato.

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

Questo token è:

Firmato con HS256
Valido per 1 ora
Include attestazioni come sub, name, admin, iat ed exp.

### -2- Convalidare un token

Dovremo anche convalidare un token. È un controllo da eseguire sul server per assicurarci che ciò che ci invia il client sia effettivamente valido. Dovremmo effettuare diversi controlli, dalla verifica della struttura a quella della validità. Ti invitiamo inoltre ad aggiungere altri controlli, ad esempio per verificare che l'utente esista nel tuo sistema e altro ancora.

Per convalidare un token, dobbiamo decodificarlo per poterlo leggere e iniziare a verificarne la validità:

**Python**

```python
# After defining demonstrate() from the JWT lab:
claims = demonstrate()
print(claims)
```

La funzione `demonstrate` verifica la firma con la chiave pubblica e
controlla le attestazioni configurate. Gli errori di convalida generano un'eccezione.

**TypeScript**

Qui dobbiamo chiamare `jwt.verify` per ottenere una versione decodificata del token da analizzare ulteriormente. Se la chiamata non riesce, significa che la struttura del token non è corretta o che il token non è più valido. 

```typescript
const claims = verifyToken(token);
if (!claims) throw new Error("Invalid or expired token");
```

NOTA: come già detto, dovremmo effettuare controlli aggiuntivi per assicurarci che questo token faccia riferimento a un utente del nostro sistema e che l'utente disponga dei diritti dichiarati.

Ora esaminiamo il controllo degli accessi basato sui ruoli, noto anche come RBAC.

## Aggiungere il controllo degli accessi basato sui ruoli

L'idea è esprimere che ruoli diversi hanno autorizzazioni diverse. Ad esempio, ipotizziamo che un amministratore possa fare tutto, un utente normale possa leggere/e scrivere e un ospite possa solo leggere. Ecco quindi alcuni possibili livelli di autorizzazione:

- Admin.Write 
- User.Read
- Guest.Read

I ruoli e gli ambiti OAuth non sono la stessa cosa: un sistema di identità può associare i ruoli agli
ambiti, ma gli esempi seguenti controllano gli ambiti anziché implementare tale
associazione. Un controllo applicato all'intero endpoint vale per ogni richiesta; l'autorizzazione più granulare
deve essere applicata anche alle singole operazioni.

**Python**

La [configurazione precedente del verificatore](#-2--implement-a-middleware-for-the-server)
usa `required_scopes=["Admin.Write"]` per l'intero endpoint. Modifica questa
impostazione per richiedere un ambito diverso. Non si tratta di un controllo delle autorizzazioni per singolo strumento.

Esegui il server in locale con la convalida di Host e Origin:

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

Questo gestore HTTP Node controlla il token prima di inoltrare ogni richiesta.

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

Il gestore usa `verifyToken`, quindi controlla un piccolo elenco codificato staticamente di utenti a scopo didattico
e l' `User.Read` ambito. Una vera applicazione necessita di dati di identità attendibili e di regole di autorizzazione appropriate per ogni operazione.
dati e regole di autorizzazione appropriate per ogni operazione.

Il client invia il JWT generato al gestore locale:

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

Poi, verifica l'autorizzazione per uno specifico strumento MCP.

### -3- Aggiungere RBAC a MCP

L'autorizzazione potrebbe dover variare anche in base allo strumento, alla risorsa o al prompt. Questo
esempio verifica l'ambito di un token, non direttamente un ruolo. Un sistema basato sui ruoli
avrebbe bisogno anche di una mappatura attendibile dai ruoli alle autorizzazioni. L'SDK Python rende
disponibile il token di accesso verificato in un gestore di strumenti:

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

Il gestore TypeScript qui sopra verifica `User.Read` per l'intero endpoint; non
implementa l'autorizzazione per singolo strumento. Aggiungi un controllo specifico per la richiesta prima
di eseguire qualsiasi operazione con privilegi, anziché affidarti solo a quel
controllo dell'endpoint.

### In sintesi

Prova ad applicare i controlli di autenticazione e di ambito negli esercizi qui sotto.

## Esercizio 1: crea un server e un client MCP usando una credenziale bearer

Qui metterai in pratica ciò che hai imparato sull'invio delle credenziali tramite gli header.

## Soluzione 1

[Soluzione 1](./code/README.md)

## Esercizio 2: aggiorna la soluzione dell'Esercizio 1 per usare JWT

Riprendi la prima soluzione, ma questa volta miglioriamola. 

Sostituisci la credenziale bearer fissa locale con l'esercizio sui JWT.

## Soluzione 2

[Soluzione 2](./solution/README.md)

## Sfida

Aggiungi controlli dell'ambito per singolo strumento, come quelli descritti in "Aggiungere RBAC a MCP". Per il controllo degli
accessi basato sui ruoli, definisci e applica anche una mappatura attendibile dai ruoli alle autorizzazioni.

## Riepilogo

Questa lezione introduce l'autenticazione, l'autorizzazione, i JSON Web Token (JWT),
e il controllo degli accessi basato sui ruoli (RBAC). Gli esempi locali sono strumenti didattici,
non sostituiscono i controlli di identità e autorizzazione necessari in produzione.

Abbiamo gettato solide basi con i JWT personalizzati, ma, con la crescita del sistema, ci stiamo orientando verso un modello di identità basato su standard. Adottare un IdP come Entra o Keycloak ci permette di delegare a una piattaforma attendibile l'emissione, la convalida e la gestione del ciclo di vita dei token, lasciandoci liberi di concentrarci sulla logica dell'app e sull'esperienza utente.

A questo scopo, abbiamo un capitolo più [avanzato su Entra](../../05-AdvancedTopics/mcp-security-entra/README.md)

## Verifica la tua comprensione

1. Qual è la differenza tra autenticazione e autorizzazione?
2. Avere un token significa poter invocare qualsiasi strumento?

L'autenticazione stabilisce chi è il chiamante. L'autorizzazione determina cosa
può fare quel chiamante. Verifica l'autorizzazione per ogni strumento: un token, da solo, non
concede l'accesso a tutte le operazioni.

## E adesso?

- Prossimo: [OAuth per MCP](../../05-AdvancedTopics/mcp-oauth2-demo/README.md),
  seguito da [Sicurezza di Microsoft Entra](../../05-AdvancedTopics/mcp-security-entra/README.md).
- Facoltativo: [Configurare altri host MCP](../12-mcp-hosts/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Questo documento è stato tradotto utilizzando il servizio di traduzione AI [Co-op Translator](https://github.com/Azure/co-op-translator). Sebbene ci impegniamo per garantire la precisione, si prega di notare che le traduzioni automatizzate possono contenere errori o imprecisioni. Il documento originale nella sua lingua nativa deve essere considerato la fonte autorevole. Per informazioni critiche, si raccomanda una traduzione professionale effettuata da un essere umano. Non siamo responsabili per eventuali malintesi o interpretazioni errate derivanti dall’uso di questa traduzione.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->