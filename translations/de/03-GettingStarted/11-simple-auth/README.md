# Einfache Authentifizierung

Diese Lektion bezieht sich auf [MCP-Spezifikation 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Niveau:** Mittelstufe. **Geschätzter Zeitaufwand:** 60–120 Minuten, ohne Einrichtungszeit.
**Voraussetzung:** [MCP-Sicherheit](../../02-Security/README.md) und einen funktionierenden
lokalen MCP-Server.

**Lernpfad:** [Zurück: MCP-Sicherheit](../../02-Security/README.md) |
[Weiter: OAuth für MCP](../../05-AdvancedTopics/mcp-oauth2-demo/README.md).

Diese Lektion stellt Anmeldedaten und die Tokenvalidierung vor der OAuth-
Lektion vor. Ein Autorisierungsserver stellt Zugriffstoken aus; der MCP-Server ist ein
Ressourcenserver, der sie vor der Zugriffsgewährung validiert. Das Python-Beispiel
erfordert einen externen Aussteller. Die TypeScript-Beispiele verwenden lokale Lern-
Anmeldedaten und sind keine vollständige OAuth-Implementierung.

## Was bedeutet Authentifizierung?

Auth ist die Kurzform für Authentifizierung und Autorisierung. Es geht darum, zwei Dinge zu tun:

- **Authentifizierung** stellt die Identität eines Aufrufers fest.
- **Autorisierung**, ist der Prozess, mit dem festgestellt wird, ob ein Benutzer Zugriff auf genau die angeforderten Ressourcen haben sollte, zum Beispiel diese Bestellungen oder Produkte oder – als weiteres Beispiel –, ob er Inhalte lesen, aber nicht löschen darf.

## Anmeldedaten: So teilen wir dem System mit, wer wir sind

Ein Client legt einem Server Anmeldedaten vor. Beispiele sind ein Passwort, ein API-
Schlüssel oder ein Zugriffstoken. Ein API-Schlüssel oder Bearer-Token identifiziert nicht unbedingt
eine bestimmte Person.

Dazu wird es über einen Header namens "Authorization" gesendet, etwa so:

```http
Authorization: Bearer secret123
```

Dies zeigt eine Bearer-Anmeldeinformation in einem vereinfachten Beispiel, nicht HTTP Basic Authentication. Basic verwendet eine andere Header-Form, `Authorization: Basic <base64(username:password)>`. Hartcodieren Sie in einer echten Anwendung niemals Geheimnisse beider Arten. Der gesamte Ablauf funktioniert dann folgendermaßen:

Der Benutzer fordert den Client auf, Daten abzurufen. Der Client sendet die Anfrage und seine
Anmeldeinformationen an den Server. Der Server gibt entweder Daten zurück oder antwortet mit
401, wenn die Anmeldeinformationen ungültig sind.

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

Eine Authentifizierungsschicht prüft die Anmeldedaten, bevor der MCP-Handler ausgeführt wird.
Die [Python-Übung](#-2--implement-a-middleware-for-the-server) konfiguriert
das SDK so, dass es vom Aussteller bereitgestellte Token validiert und den `Admin.Write` Gültigkeitsbereich
verlangt.
Außerdem wird geprüft, ob eine Anfrage ohne Anmeldedaten eine 401-Challenge erhält. [Die](#-3--send-web-request-with-credential-via-header)
TypeScript-Client-Übung

sendet ein Bearer-Token an den lokalen Lernserver. `mcp:read` Das grundlegende Python-Beispiel erfordert stattdessen
; fordern Sie ein Token mit dem

vom laufenden Server benötigten Gültigkeitsbereich an.
Der Server weist fehlende oder ungültige Anmeldedaten mit 401 zurück. Bei gültigen Anmeldedaten

## ohne ausreichende Berechtigung kann 403 zurückgegeben werden.

Übung: Authentifizierung implementieren

Wenden wir unser Wissen an und versuchen, die Authentifizierung zu implementieren. Hier ist der Plan:

- Server
- Erstellen Sie einen Webserver und eine MCP-Instanz.

Implementieren Sie eine Middleware für den Server. 

- Client

### Senden Sie eine Webanfrage mit Anmeldedaten im Header.

> [!NOTE]
> -1- Webserver und MCP-Instanz erstellen
> Die TypeScript-Beispiele verwenden das modulare SDK 2.4.0 mit authentifizierten, `2026-07-28` in sich geschlossenen
> Anfragen. Es gibt keinen Initialisierungs-Handshake
> [und keine Protokollsitzungs-ID. Siehe](../../01-CoreConcepts/mcp-2026-07-28.md).

Was sich in MCP geändert hat: die Spezifikation vom 2026-07-28

**Als ersten Schritt müssen wir die Webserver-Instanz und den MCP-Server erstellen.**

Python
Erstellen Sie mit den Authentifizierungsschnittstellen des Python SDK 2.3.0 einen MCP-Server
[und starten Sie dessen zustandslose HTTP-App. Folgen Sie der Anleitung für die](./code/basic/python/README.md) Einrichtung des Basisbeispiels
[oder der](./solution/python/README.md) Einrichtung der Lösung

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

in einer separaten Umgebung.

- In diesem Code:
- Konfigurieren Sie den Verifizierer, den erforderlichen Gültigkeitsbereich und die Metadaten der geschützten Ressource.

**Registrieren Sie ein Uhrzeit-Tool und führen Sie den Server mit Host- und Origin-Prüfungen auf Loopback aus.**

TypeScript

```typescript
import { createMcpHandler, McpServer } from "@modelcontextprotocol/server";
import { toNodeHandler } from "@modelcontextprotocol/node";
```

Hier erstellen wir eine MCP-Server-Instanz. `createMcpHandler` Verwenden Sie `toNodeHandler`zum Erstellen eines neuen Servers für jede Anfrage. Authentifizieren Sie vor der Weiterleitung an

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

; speichern Sie keine Sitzungstransporte:

Der Handler stellt modernes HTTP pro Anfrage bereit. Er initialisiert keine Sitzungen und öffnet keine eigenständigen GET-Streams.

### Als Nächstes validieren Sie die eingehenden Anmeldedaten, bevor Sie MCP-Anfragen verarbeiten.

-2- Middleware für den Server implementieren `Authorization` Die Authentifizierungsschicht prüft den
Header, bevor eine Anfrage Tools auflisten, eine Ressource lesen oder eine andere MCP-Funktion aufrufen kann. Das Python-SDK
stellt diese Schicht bereit; das TypeScript-Beispiel führt seine eigene lokale Tokenprüfung durch.

**Python**

Das SDK stellt die Authentifizierungsschicht bereit. Prüfen Sie bei laufendem Server eine
Anfrage, bei der der `Authorization` Header fehlt:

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

Hier senden wir die Meldung 401 Unauthorized, da die Authentifizierung des Clients fehlschlägt.

Auch bei ungültigen Anmeldedaten sollte 401 Unauthorized zurückgegeben werden. Bei gültigen Anmeldedaten
ohne ausreichende Berechtigung kann 403 Forbidden zurückgegeben werden. Konfigurieren Sie den SDK-Verifizierer:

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

Die `JWTVerifier` Implementierung in der Lösung validiert den Aussteller,
die Zielgruppe, die Signatur, den Ablaufzeitpunkt und die erforderlichen Claims mithilfe der JWKS des Ausstellers
((JSON Web Key Set).):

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

Halten Sie Anmeldedaten aus dem Quellcode heraus und konfigurieren Sie den vertrauenswürdigen Aussteller und
seine Schlüssel über eine vertrauenswürdige Bereitstellungskonfiguration.

**TypeScript**

Der obige Node-HTTP-Server prüft Anmeldedaten, bevor er Anfragen weiterleitet.

Wir müssen:

- mit der Anfragevariablen interagieren, um die übergebenen Anmeldedaten in der `Authorization` Eigenschaft zu prüfen.
- Die Anmeldedaten validieren und, falls sie gültig sind, die Anfrage fortsetzen lassen, damit die MCP-Anfrage des Clients wie vorgesehen ausgeführt wird (z. B. Tools auflisten, eine Ressource lesen oder etwas anderes im Zusammenhang mit MCP tun).

Fordern Sie zunächst beim Start ein serverseitiges Lern-Token an:

```typescript
const token = process.env.MCP_TOKEN;
if (!token) throw new Error("Set MCP_TOKEN before starting the server");
```

Vergleichen Sie als Nächstes die Anmeldedaten der Anfrage und weisen Sie fehlende oder ungültige zurück:

```typescript
const supplied = Buffer.from(req.headers.authorization ?? "");
if (supplied.length !== expected.length || !timingSafeEqual(supplied, expected)) {
  res.writeHead(401, { "WWW-Authenticate": 'Bearer realm="local-mcp-lesson"' }).end("Unauthorized");
  return;
}
```

Ungültige Anmeldedaten führen zu 401. Bei gültigen Anmeldedaten, aber unzureichender Berechtigung für einen Vorgang, wird 403 zurückgegeben.

Eine akzeptierte Anfrage wird an den MCP-Handler weitergeleitet:

```typescript
// Only authenticated requests reach this adapter.
await handler(req, res);
```

Wir haben den Webserver so eingerichtet, dass er eine Middleware zur Prüfung der Anmeldedaten akzeptiert, die der Client hoffentlich mitsendet. Was ist mit dem Client selbst?

### -3- Webanfrage mit Anmeldedaten im Header senden

Wir müssen sicherstellen, dass der Client die Anmeldedaten im Header übermittelt. Da wir dazu einen MCP-Client verwenden, müssen wir herausfinden, wie das funktioniert.

**Python**

Für den Client müssen wir einen Header mit unseren Anmeldedaten übergeben, etwa so:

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

Beachten Sie, wie wir die `headers` Eigenschaft des HTTP-Clients wie folgt belegen `headers={"Authorization": f"Bearer {token}"}`. Im Python SDK 2.x werden Header, Timeouts und Authentifizierung für den `httpx2.AsyncClient` konfiguriert, den Sie an `streamable_http_client`.

**übergeben.**

TypeScript

1. Das lässt sich in zwei Schritten umsetzen:
2. Füllen Sie ein Konfigurationsobjekt mit unseren Anmeldedaten.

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

Übergeben Sie das Konfigurationsobjekt an den Transport. `options` Oben sehen Sie, dass wir ein `requestInit` Objekt erstellen und unsere Header unter der

Eigenschaft ablegen mussten. (WICHTIG: Wie können wir das nun verbessern? Die aktuelle Implementierung hat einige Probleme. Zunächst ist die Übergabe von Anmeldedaten auf diese Weise ziemlich riskant, sofern Sie nicht mindestens HTTPS verwenden. Selbst dann können die Anmeldedaten gestohlen werden. Sie benötigen daher ein System, mit dem Sie das Token einfach widerrufen und zusätzliche Prüfungen hinzufügen können, etwa woher auf der Welt es kommt und ob die Anfrage ungewöhnlich häufig gestellt wird)(botähnliches Verhalten) 

– kurz gesagt gibt es zahlreiche Aspekte zu berücksichtigen.
Dieses lokale Beispiel ist ein Einstieg zum Lernen, kein produktionsreifes (Authentifizierungsdesign. Beschäftigen Sie sich als Nächstes mit dem JSON Web Token) (JWT-
) Format und den

## zusätzlichen Prüfungen, die ein tokenbasiertes Design benötigt.

JSON Web Tokens (JWT)
Ein JWT enthält Claims und ist oft signiert, damit ein Empfänger seine
Integrität prüfen kann. Ein JWT allein authentifiziert keinen Aufrufer und gewährleistet keine sichere

- **Autorisierung:.** Vor der Verwendung validieren
  Prüfen Sie Signatur, zulässigen Algorithmus, Aussteller,
  Zielgruppe, Ablaufzeitpunkt und alle weiteren von Ihrer Richtlinie geforderten Claims. Ein Token zu dekodieren
- **ist keine Validierung..** Zugriff beschränken
  Prüfen Sie für jeden Vorgang die Gültigkeitsbereiche oder Rollen. Claims
  setzen Berechtigungen nicht automatisch durch, und eine signierte Nutzlast ist nicht zwangsläufig
- **verschlüsselt..** Anmeldedaten schützen
  Verwenden Sie außerhalb des lokalen Loopback HTTPS, geben Sie
- **Token nicht weiter und wählen Sie für die Anwendung geeignete kurze Laufzeiten..** Widerruf einplanen
  Ein eigenständiges Token bietet nicht automatisch
  Widerruf oder Introspektion. Dafür sind Unterstützung durch das Identitätssystem

und den Ressourcenserver erforderlich.
Identitätsanbieter können Token im Rahmen von OAuth- und OpenID-Connect-Abläufen ausstellen. Diese lokale Übung zeigt die Funktionsweise von Token, aber keinen vollständigen OAuth-Ablauf.

## JWT-Validierung erkunden

Zusammengefasst müssen wir auf hoher Ebene Folgendes ändern:

- **Lernen, ein JWT-Token zu erstellen** und es für die Übermittlung vom Client an den Server vorzubereiten.
- **Ein JWT-Token validieren**, und dem Client bei erfolgreicher Validierung Zugriff auf unsere Ressourcen gewähren.
- **Token sicher speichern**. Festlegen, wie wir dieses Token speichern.
- **Routen schützen**. Wir müssen die Routen schützen; in unserem Fall müssen wir Routen und bestimmte MCP-Funktionen absichern.
- **Token-Erneuerung berücksichtigen**. Ein produktives Identitätssystem kann
  Aktualisierungstoken ausstellen und rotieren; diese lokale Übung implementiert diesen Ablauf nicht.

### -1- JWT-Token erstellen

Zunächst besteht ein JWT-Token aus folgenden Teilen:

- **Header**, verwendeter Algorithmus und Token-Typ.
- **Nutzlast**, Claims, etwa sub ((der Benutzer oder die Entität, für den bzw. die das Token steht; in einem Authentifizierungsszenario ist dies üblicherweise die Benutzer-ID)), exp ((Zeitpunkt des Ablaufs)) role ((die Rolle))
- **Signatur**, (mit einem geheimen oder privaten Schlüssel signiert).

Dazu müssen wir den Header und die Nutzlast erstellen und daraus das kodierte Token erzeugen.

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

Im obigen Code haben wir:

- Ein Token mit RS256 und einem generierten privaten RSA-Schlüssel signiert.
- Claims für Aussteller, Zielgruppe, Betreff, Client-ID, Gültigkeitsbereich, Ausstellungszeitpunkt und Ablaufzeitpunkt
  hinzugefügt und das Token anschließend mit dem zugehörigen öffentlichen Schlüssel verifiziert.

**TypeScript**

Hier benötigen wir einige Abhängigkeiten, die uns beim Erstellen des JWT-Tokens helfen.
Folgen Sie der Anleitung für die [TypeScript-Lösung](./solution/typescript/README.md) zur
Einrichtung. Der Generator ersetzt `.env.token` ohne das Token auszugeben oder
zu verändern `.env`. Geben Sie das Token nicht weiter und committen Sie die Datei nicht.
Auf POSIX-Systemen beschränkt der Generator vor dem Schreiben den Zugriff auf neue und vorhandene Token-Dateien
auf den Eigentümer. Unter Windows müssen Sie die ACL der Datei selbst beschränken;
POSIX-Modusbits bieten keinen Schutz durch Windows-ACLs.

Abhängigkeiten

```sh

npm install jsonwebtoken
npm install --save-dev @types/jsonwebtoken
```

Nachdem wir das eingerichtet haben, erstellen wir den Header und die Nutzlast und erzeugen damit das kodierte Token.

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

Dieses Token ist:

Mit HS256 signiert
Eine Stunde gültig
Enthält Claims wie sub, name, admin, iat und exp.

### -2- Token validieren

Wir müssen außerdem ein Token validieren. Das sollte auf dem Server geschehen, um sicherzustellen, dass das vom Client gesendete Token tatsächlich gültig ist. Dabei sind zahlreiche Prüfungen erforderlich – von der Validierung seiner Struktur bis hin zur Prüfung seiner Gültigkeit. Wir empfehlen außerdem, weitere Prüfungen hinzuzufügen, etwa ob der Benutzer in Ihrem System vorhanden ist und mehr.

Um ein Token zu validieren, müssen wir es dekodieren, damit wir es lesen und anschließend seine Gültigkeit prüfen können:

**Python**

```python
# After defining demonstrate() from the JWT lab:
claims = demonstrate()
print(claims)
```

Die `demonstrate` Funktion verifiziert die Signatur mit dem öffentlichen Schlüssel und
prüft die konfigurierten Claims. Bei fehlgeschlagener Validierung wird eine Ausnahme ausgelöst.

**TypeScript**

Hier müssen wir `jwt.verify` aufrufen, um eine dekodierte Version des Tokens zu erhalten, die wir weiter analysieren können. Schlägt dieser Aufruf fehl, ist die Struktur des Tokens falsch oder es ist nicht mehr gültig. 

```typescript
const claims = verifyToken(token);
if (!claims) throw new Error("Invalid or expired token");
```

HINWEIS: Wie bereits erwähnt, sollten wir zusätzliche Prüfungen durchführen, um sicherzustellen, dass dieses Token auf einen Benutzer in unserem System verweist und der Benutzer über die behaupteten Berechtigungen verfügt.

Als Nächstes sehen wir uns die rollenbasierte Zugriffskontrolle an, auch RBAC genannt.

## Rollenbasierte Zugriffskontrolle hinzufügen

Die Idee ist, auszudrücken, dass verschiedene Rollen unterschiedliche Berechtigungen haben. Beispielsweise nehmen wir an, dass ein Administrator alles tun kann und ein normaler Benutzer Lese- und/Schreibzugriff hat, während ein Gast nur lesen kann. Hier sind daher einige mögliche Berechtigungsstufen:

- Admin.Write 
- User.Read
- Guest.Read

Rollen und OAuth-Gültigkeitsbereiche sind nicht dasselbe: Ein Identitätssystem kann Rollen auf
Gültigkeitsbereiche abbilden, aber die folgenden Beispiele prüfen Gültigkeitsbereiche, statt diese
Zuordnung zu implementieren. Eine Prüfung auf Endpunktebene gilt für jede Anfrage; eine detailliertere
Autorisierung muss außerdem für einzelne Vorgänge durchgesetzt werden.

**Python**

Die [zuvor gezeigte Verifiziererkonfiguration](#-2--implement-a-middleware-for-the-server)
verwendet `required_scopes=["Admin.Write"]` für den gesamten Endpunkt. Ändern Sie diese
Einstellung, um einen anderen Gültigkeitsbereich zu verlangen. Dies ist keine Berechtigungsprüfung pro Tool.

Führen Sie den Server lokal mit Host- und Origin-Validierung aus:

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

Dieser Node-HTTP-Handler prüft das Token, bevor er jede Anfrage weiterleitet.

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

Der Handler verwendet `verifyToken`, prüft dann eine kleine fest codierte Liste von Lehrbenutzern
Liste und den `User.Read` Scope. Eine echte Anwendung benötigt vertrauenswürdige Identitätsdaten
und für jeden Vorgang geeignete Autorisierungsregeln.

Der Client sendet sein generiertes JWT an den lokalen Handler:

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

Überprüfen Sie als Nächstes die Autorisierung für ein bestimmtes MCP-Tool.

### -3- RBAC zu MCP hinzufügen

Die Autorisierung muss möglicherweise auch je nach Tool, Ressource oder Prompt unterschiedlich sein. Dieses
Beispiel überprüft einen Token-Scope, nicht direkt eine Rolle. Ein rollenbasiertes System müsste
außerdem eine vertrauenswürdige Zuordnung von Rollen zu Berechtigungen definieren. Das Python-SDK stellt
das verifizierte Zugriffstoken in einem Tool-Handler bereit:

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

Der TypeScript-Handler oben überprüft `User.Read` für den gesamten Endpunkt; er
implementiert keine Autorisierung pro Tool. Führen Sie vor
jeder privilegierten Operation eine anforderungsspezifische Prüfung durch, statt sich allein auf diese Endpunktprüfung
zu verlassen.

### Zusammenfassung

Versuchen Sie, die Authentifizierungs- und Scope-Prüfungen in den folgenden Aufgaben anzuwenden.

## Aufgabe 1: Erstellen Sie einen MCP-Server und -Client mit einem Bearer-Credential

Hier wenden Sie das Gelernte zum Übermitteln von Zugangsdaten in Headern an.

## Lösung 1

[Lösung 1](./code/README.md)

## Aufgabe 2: Aktualisieren Sie die Lösung aus Aufgabe 1, sodass sie JWT verwendet

Nehmen Sie die erste Lösung, verbessern Sie sie diesmal jedoch. 

Ersetzen Sie das lokal festgelegte Bearer-Credential durch die JWT-Übung.

## Lösung 2

[Lösung 2](./solution/README.md)

## Herausforderung

Fügen Sie Scope-Prüfungen pro Tool wie unter „RBAC zu MCP hinzufügen“ hinzu. Für rollenbasierte
Zugriffskontrolle definieren und erzwingen Sie außerdem eine vertrauenswürdige Zuordnung von Rollen zu Berechtigungen.

## Zusammenfassung

Diese Lektion behandelt Authentifizierung, JSON Web Tokens (JWTs),
und rollenbasierte Zugriffskontrolle (RBAC). Die lokalen Beispiele sind Lehrmittel,
kein Ersatz für Identitäts- und Autorisierungskontrollen in der Produktion.

Wir haben mit benutzerdefinierten JWTs eine solide Grundlage geschaffen, doch mit zunehmender Skalierung bewegen wir uns hin zu einem identitätsmodell auf Basis von Standards. Durch die Einführung eines IdP wie Entra oder Keycloak können wir die Ausstellung, Validierung und Lebenszyklusverwaltung von Token an eine vertrauenswürdige Plattform auslagern – so können wir uns auf die Anwendungslogik und die Benutzererfahrung konzentrieren.

Dafür gibt es ein [weiterführendes Kapitel zu Entra](../../05-AdvancedTopics/mcp-security-entra/README.md)

## Überprüfen Sie Ihr Verständnis

1. Was ist der Unterschied zwischen Authentifizierung und Autorisierung?
2. Bedeutet der Besitz eines Tokens, dass ein Aufrufer jedes Tool aufrufen darf?

Authentifizierung stellt fest, wer der Aufrufer ist. Autorisierung entscheidet darüber, was
dieser Aufrufer tun darf. Überprüfen Sie die Berechtigung für jedes Tool; ein Token allein
gewährt keinen Zugriff auf alle Vorgänge.

## Was kommt als Nächstes

- Als Nächstes: [OAuth für MCP](../../05-AdvancedTopics/mcp-oauth2-demo/README.md),
  gefolgt von [Microsoft Entra-Sicherheit](../../05-AdvancedTopics/mcp-security-entra/README.md).
- Optional: [Andere MCP-Hosts einrichten](../12-mcp-hosts/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Haftungsausschluss**:
Dieses Dokument wurde mit dem KI-Übersetzungsdienst [Co-op Translator](https://github.com/Azure/co-op-translator) übersetzt. Obwohl wir uns um Genauigkeit bemühen, beachten Sie bitte, dass automatisierte Übersetzungen Fehler oder Ungenauigkeiten enthalten können. Das Originaldokument in seiner Ursprungssprache gilt als maßgebliche Quelle. Bei kritischen Informationen wird eine professionelle menschliche Übersetzung empfohlen. Wir übernehmen keine Haftung für Missverständnisse oder Fehlinterpretationen, die aus der Verwendung dieser Übersetzung entstehen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->