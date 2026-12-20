# Proste uwierzytelnianie

Ta lekcja jest przeznaczona dla [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Poziom:** Średniozaawansowany. **Szacowany czas:** 60–120 minut, bez konfiguracji.
**Wymaganie wstępne:** [Bezpieczeństwo MCP](../../02-Security/README.md) oraz działający
lokalny serwer MCP.

**Ścieżka:** [Poprzednia: Bezpieczeństwo MCP](../../02-Security/README.md) |
[Następna: OAuth dla MCP](../../05-AdvancedTopics/mcp-oauth2-demo/README.md).

Ta lekcja wprowadza poświadczenia i weryfikację tokenów przed lekcją
OAuth. Serwer autoryzacji wydaje tokeny dostępu; serwer MCP pełni rolę serwera
zasobów, który weryfikuje je przed udzieleniem dostępu. Przykład w Pythonie
wymaga zewnętrznego wystawcy. Przykłady w TypeScript używają lokalnych poświadczeń
do celów edukacyjnych i nie stanowią kompletnej implementacji OAuth.

## Co rozumiemy przez uwierzytelnianie i autoryzację?

Auth to skrót od uwierzytelniania i autoryzacji. Chodzi o to, że musimy wykonać dwie czynności:

- **Uwierzytelnianie** pozwala ustalić tożsamość wywołującego.
- **Autoryzacja**, to proces ustalania, czy użytkownik powinien mieć dostęp do konkretnych żądanych zasobów, na przykład tych zamówień lub produktów, a także czy może na przykład odczytywać treści, ale nie ich usuwać.

## Poświadczenia: jak informujemy system, kim jesteśmy

Klient przedstawia serwerowi poświadczenie. Przykłady to hasło, klucz
API lub token dostępu. Klucz API ani token typu bearer nie muszą wskazywać
konkretnej osoby.

Wysyła się je w nagłówku o nazwie „Authorization”, na przykład tak:

```http
Authorization: Bearer secret123
```

To pokazuje poświadczenie typu bearer w przykładowym kodzie, a nie uwierzytelnianie HTTP Basic. Basic używa innej postaci nagłówka, `Authorization: Basic <base64(username:password)>`. W prawdziwej aplikacji nigdy nie umieszczaj na stałe w kodzie żadnego z tych sekretów. Cały przepływ wygląda następująco:

Użytkownik prosi klienta o dane. Klient wysyła żądanie wraz ze swoim
poświadczeniem do serwera. Serwer zwraca dane albo odpowiada kodem
401, gdy poświadczenie jest nieprawidłowe.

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

Warstwa uwierzytelniania sprawdza poświadczenia przed uruchomieniem procedury obsługi MCP.
Ćwiczenie w [Pythonie](#-2--implement-a-middleware-for-the-server) konfiguruje
SDK tak, aby weryfikowało tokeny dostarczone przez wystawcę i wymagało `Admin.Write` zakresu.
Sprawdza też, czy żądanie bez poświadczeń otrzymuje odpowiedź 401 z wyzwaniem uwierzytelniania.
Ćwiczenie klienta w [TypeScript](#-3--send-web-request-with-credential-via-header)
wysyła token typu bearer do lokalnego serwera demonstracyjnego.

Podstawowy przykład w Pythonie wymaga `mcp:read` zamiast tego; zażądaj tokenu z
zakresem wymaganym przez uruchomiony serwer.

Serwer odrzuca brakujące lub nieprawidłowe poświadczenia, zwracając 401. Prawidłowe poświadczenie
bez wymaganych uprawnień może skutkować odpowiedzią 403.

## Ćwiczenie: implementacja uwierzytelniania

Wykorzystajmy zdobytą wiedzę i spróbujmy to zaimplementować. Oto plan:

Serwer

- Utwórz serwer WWW i instancję MCP.
- Zaimplementuj oprogramowanie pośredniczące dla serwera.

Klient 

- Wyślij żądanie WWW z poświadczeniem w nagłówku.

### -1- Utwórz serwer WWW i instancję MCP

> [!NOTE]
> Przykłady w TypeScript korzystają z modularnego SDK w wersji 2.4.0 i obsługują uwierzytelnione,
> samodzielne `2026-07-28` żądania. Nie ma tu uzgadniania inicjalizacyjnego
> ani identyfikatora sesji protokołu. Zobacz
> [Co się zmieniło w MCP: specyfikacja z 2026-07-28](../../01-CoreConcepts/mcp-2026-07-28.md).

W pierwszym kroku musimy utworzyć instancję serwera WWW oraz serwer MCP.

**Python**

Utwórz serwer MCP za pomocą interfejsów uwierzytelniania SDK Python w wersji 2.3.0
i uruchom jego bezstanową aplikację HTTP. Skorzystaj z instrukcji konfiguracji
[podstawowego przykładu](./code/basic/python/README.md) lub
[rozwiązania](./solution/python/README.md) w osobnym środowisku.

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

W tym kodzie:

- Konfigurujemy weryfikator, wymagany zakres i metadane chronionego zasobu.
- Rejestrujemy narzędzie zegara i uruchamiamy serwer na interfejsie loopback z kontrolą nagłówków Host i Origin.

**TypeScript**

Tutaj tworzymy instancję serwera MCP.

```typescript
import { createMcpHandler, McpServer } from "@modelcontextprotocol/server";
import { toNodeHandler } from "@modelcontextprotocol/node";
```

Użyj `createMcpHandler` do utworzenia nowego serwera dla każdego żądania. Uwierzytelnij żądanie przed przekazaniem go do `toNodeHandler`; nie przechowuj transportów sesji:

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

Procedura obsługi obsługuje nowoczesne żądania HTTP, każde osobno. Nie inicjuje sesji ani nie otwiera samodzielnych strumieni GET.

Następnie zweryfikuj przychodzące poświadczenie przed obsłużeniem żądań MCP.

### -2- Zaimplementuj oprogramowanie pośredniczące dla serwera

Warstwa uwierzytelniania sprawdza nagłówek `Authorization` przed tym, jak żądanie
może wyświetlić listę narzędzi, odczytać zasób lub wywołać inną funkcję MCP. SDK Pythona
udostępnia tę warstwę; przykład w TypeScript samodzielnie sprawdza lokalny token.

**Python**

SDK zapewnia warstwę uwierzytelniania. Gdy serwer działa, sprawdź
żądanie, w którym pominięto `Authorization` nagłówek:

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

Tutaj wysyłamy komunikat 401 Unauthorized, ponieważ uwierzytelnianie klienta się nie powiodło.

Nieprawidłowe poświadczenie również powinno skutkować odpowiedzią 401 Unauthorized. Prawidłowe poświadczenie
bez wymaganych uprawnień może skutkować odpowiedzią 403 Forbidden. Skonfiguruj weryfikator SDK:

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

Implementacja `JWTVerifier` w rozwiązaniu weryfikuje wystawcę,
odbiorcę, podpis, termin ważności i wymagane deklaracje, korzystając z JWKS wystawcy
((zestawu kluczy internetowych JSON)):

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

Nie umieszczaj poświadczeń w kodzie źródłowym; skonfiguruj zaufanego wystawcę i
jego klucze za pomocą zaufanej konfiguracji wdrożenia.

**TypeScript**

Powyższy serwer HTTP Node sprawdza poświadczenia przed przekazaniem żądań dalej.

Musimy:

- Odwołać się do zmiennej żądania, aby sprawdzić przekazane poświadczenie we `Authorization` właściwości.
- Zweryfikować poświadczenie, a jeśli jest prawidłowe, pozwolić żądaniu kontynuować i umożliwić klientowi wykonanie żądanej operacji MCP (np. wyświetlenie listy narzędzi, odczyt zasobu lub dowolne inne działanie związane z MCP).

Najpierw przy uruchamianiu wymagaj tokenu demonstracyjnego po stronie serwera:

```typescript
const token = process.env.MCP_TOKEN;
if (!token) throw new Error("Set MCP_TOKEN before starting the server");
```

Następnie porównaj poświadczenie z żądania i odrzuć je, jeśli go brakuje lub jest nieprawidłowe:

```typescript
const supplied = Buffer.from(req.headers.authorization ?? "");
if (supplied.length !== expected.length || !timingSafeEqual(supplied, expected)) {
  res.writeHead(401, { "WWW-Authenticate": 'Bearer realm="local-mcp-lesson"' }).end("Unauthorized");
  return;
}
```

Nieprawidłowe poświadczenie skutkuje odpowiedzią 401. Prawidłowe poświadczenie bez wystarczających uprawnień do danej operacji skutkuje odpowiedzią 403.

Zaakceptowane żądanie jest przekazywane do procedury obsługi MCP:

```typescript
// Only authenticated requests reach this adapter.
await handler(req, res);
```

Skonfigurowaliśmy serwer WWW tak, aby akceptował oprogramowanie pośredniczące sprawdzające poświadczenie, które — miejmy nadzieję — przesyła klient. A co z samym klientem?

### -3- Wyślij żądanie WWW z poświadczeniem w nagłówku

Musimy się upewnić, że klient przekazuje poświadczenie w nagłówku. Ponieważ użyjemy do tego klienta MCP, musimy ustalić, jak to zrobić.

**Python**

W przypadku klienta musimy przekazać poświadczenie w nagłówku, na przykład tak:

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

Zwróć uwagę, jak wypełniamy `headers` właściwość klienta HTTP. Wygląda to tak `headers={"Authorization": f"Bearer {token}"}`. W SDK Pythona 2.x nagłówki, limity czasu i uwierzytelnianie konfiguruje się w obiekcie `httpx2.AsyncClient` przekazywanym do `streamable_http_client`.

**TypeScript**

Możemy to zrobić w dwóch krokach:

1. Wypełnij obiekt konfiguracji naszym poświadczeniem.
2. Przekaż obiekt konfiguracji do transportu.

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

Jak widać powyżej, musieliśmy utworzyć obiekt `options` i umieścić nasze nagłówki we właściwości `requestInit` .

WAŻNE: Jak możemy to ulepszyć? Obecna implementacja ma kilka problemów. Przede wszystkim przekazywanie poświadczenia w ten sposób jest dość ryzykowne, chyba że używasz przynajmniej HTTPS. Nawet wtedy poświadczenie może zostać skradzione, więc potrzebujesz systemu, który pozwala łatwo unieważnić token i dodać dodatkowe kontrole, na przykład sprawdzające, skąd na świecie pochodzi żądanie i czy nie jest wysyłane zbyt często (zachowanie przypominające działanie bota). Krótko mówiąc, istnieje cały szereg zagadnień, które należy uwzględnić. 

Ten lokalny przykład to punkt wyjścia do nauki, a nie projekt uwierzytelniania
do zastosowań produkcyjnych. Następnie poznaj format JSON Web Token ((JWT)) oraz
dodatkowe kontrole wymagane w projekcie opartym na tokenach.

## JSON Web Token (JWT)

JWT zawiera deklaracje i często jest podpisany, dzięki czemu odbiorca może sprawdzić jego
integralność. Sam JWT nie uwierzytelnia wywołującego ani nie gwarantuje bezpiecznej
autoryzacji:

- **Weryfikuj przed użyciem.** Sprawdź podpis, dozwolony algorytm, wystawcę,
  odbiorcę, termin ważności i wszystkie inne deklaracje wymagane przez Twoją politykę. Odczytanie tokenu
  nie jest jego weryfikacją.
- **Ogranicz dostęp.** Sprawdzaj zakresy lub role dla każdej operacji. Deklaracje nie
  egzekwują automatycznie uprawnień, a podpisany ładunek nie musi być
  zaszyfrowany.
- **Chroń poświadczenia.** Poza lokalnym interfejsem loopback używaj HTTPS, nie udostępniaj
  tokenów i stosuj okresy ważności odpowiednie dla aplikacji.
- **Zapewnij możliwość unieważniania.** Samowystarczalny token nie zapewnia automatycznie
  unieważniania ani introspekcji. Wymagają one obsługi po stronie systemu tożsamości
  i serwera zasobów.

Dostawcy tożsamości mogą wystawiać tokeny w ramach przepływów OAuth i OpenID Connect.
To lokalne ćwiczenie pokazuje mechanizmy działania tokenów, a nie kompletny przepływ OAuth.

## Poznajemy weryfikację JWT

Ogólnie rzecz biorąc, musimy:

- **Nauczyć się tworzyć token JWT** i przygotować go do przesłania z klienta do serwera.
- **Weryfikować token JWT**, i w razie powodzenia udostępniać klientowi nasze zasoby.
- **Bezpieczne przechowywanie tokenów**. Zastanowić się, jak przechowywać token.
- **Chronić trasy**. Musimy chronić trasy, a w naszym przypadku także konkretne funkcje MCP.
- **Rozważyć odnawianie tokenów**. Produkcyjny system tożsamości może wydawać i rotować
  tokeny odświeżania; to lokalne ćwiczenie nie implementuje tego przepływu.

### -1- Utwórz token JWT

Na początek: token JWT składa się z następujących części:

- **nagłówek**, zawiera używany algorytm i typ tokenu.
- **ładunek**, zawiera deklaracje, takie jak sub ((użytkownik lub podmiot reprezentowany przez token; w scenariuszu uwierzytelniania jest to zazwyczaj identyfikator użytkownika)), exp ((data wygaśnięcia)) role ((rola))
- **podpis**, utworzony przy użyciu klucza tajnego lub prywatnego.

W tym celu musimy utworzyć nagłówek i ładunek, a następnie zakodowany token.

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

W powyższym kodzie:

- Podpisaliśmy token za pomocą RS256 i wygenerowanego klucza prywatnego RSA.
- Dodaliśmy deklaracje wystawcy, odbiorcy, podmiotu, identyfikatora klienta, zakresu, czasu wystawienia i terminu ważności,
  a następnie zweryfikowaliśmy token za pomocą odpowiadającego mu klucza publicznego.

**TypeScript**

Do utworzenia tokenu JWT potrzebujemy kilku zależności.
Skorzystaj z [przewodnika po rozwiązaniu w TypeScript](./solution/typescript/README.md) dotyczącego
konfiguracji. Generator zastępuje `.env.token` bez wyświetlania tokenu ani
modyfikowania `.env`. Nie udostępniaj tokenu ani nie zatwierdzaj tego pliku w repozytorium.
W systemach POSIX generator przed zapisem ogranicza dostęp do nowych i istniejących plików z tokenami
wyłącznie do właściciela. W systemie Windows samodzielnie ogranicz uprawnienia ACL pliku;
bity trybu POSIX nie zapewniają ochrony ACL w systemie Windows.

Zależności

```sh

npm install jsonwebtoken
npm install --save-dev @types/jsonwebtoken
```

Skoro mamy już wszystko przygotowane, utwórzmy nagłówek i ładunek, a następnie na ich podstawie zakodowany token.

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

Ten token jest:

podpisany algorytmem HS256
ważny przez 1 godzinę
zawiera deklaracje takie jak sub, name, admin, iat i exp.

### -2- Zweryfikuj token

Musimy też zweryfikować token po stronie serwera, aby upewnić się, że to, co przesyła klient, jest prawidłowe. Należy przeprowadzić wiele kontroli — od sprawdzenia struktury po potwierdzenie ważności tokenu. Zachęcamy również do dodania kontroli sprawdzających, czy użytkownik istnieje w systemie, i innych.

Aby zweryfikować token, musimy go zdekodować, tak by móc go odczytać, a następnie zacząć sprawdzać jego ważność:

**Python**

```python
# After defining demonstrate() from the JWT lab:
claims = demonstrate()
print(claims)
```

Funkcja `demonstrate` weryfikuje podpis za pomocą klucza publicznego i
sprawdza skonfigurowane deklaracje. Niepowodzenie weryfikacji powoduje zgłoszenie wyjątku.

**TypeScript**

Tutaj musimy wywołać `jwt.verify` aby uzyskać zdekodowaną wersję tokenu, którą będziemy mogli dalej analizować. Jeśli to wywołanie się nie powiedzie, oznacza to, że struktura tokenu jest nieprawidłowa albo token stracił ważność. 

```typescript
const claims = verifyToken(token);
if (!claims) throw new Error("Invalid or expired token");
```

UWAGA: jak wspomniano wcześniej, powinniśmy przeprowadzić dodatkowe kontrole, aby upewnić się, że token wskazuje użytkownika istniejącego w naszym systemie i że użytkownik ma deklarowane uprawnienia.

Następnie przyjrzyjmy się kontroli dostępu opartej na rolach, znanej również jako RBAC.

## Dodawanie kontroli dostępu opartej na rolach

Chodzi o to, aby określić różne uprawnienia dla różnych ról. Na przykład zakładamy, że administrator może robić wszystko, zwykły użytkownik może odczytywać i/zapisywać, a gość może tylko odczytywać. Oto kilka możliwych poziomów uprawnień:

- Admin.Write 
- User.Read
- Guest.Read

Role i zakresy OAuth to nie to samo: system tożsamości może mapować role na
zakresy, ale poniższe przykłady sprawdzają zakresy, a nie implementują takie
mapowanie. Kontrola obejmująca cały punkt końcowy dotyczy każdego żądania; bardziej szczegółowa
autoryzacja musi być również egzekwowana dla poszczególnych operacji.

**Python**

Weryfikator [skonfigurowany wcześniej](#-2--implement-a-middleware-for-the-server)
używa `required_scopes=["Admin.Write"]` dla całego punktu końcowego. Zmień to
ustawienie, aby wymagać innego zakresu. Nie jest to kontrola uprawnień dla poszczególnych narzędzi.

Uruchom serwer lokalnie z walidacją Host i Origin:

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

Ten moduł obsługi HTTP w Node sprawdza token przed przekazaniem każdego żądania дальше.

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

Program obsługi używa `verifyToken`, a następnie sprawdza niewielką, zakodowaną na stałe listę użytkowników demonstracyjnych
oraz `User.Read` zakresu. Rzeczywista aplikacja wymaga zaufanych danych tożsamości
oraz reguł autoryzacji odpowiednich dla każdej operacji.

Klient wysyła wygenerowany token JWT do lokalnego programu obsługi:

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

Następnie sprawdź uprawnienia do użycia konkretnego narzędzia MCP.

### -3- Dodaj RBAC do MCP

Autoryzacja może też zależeć od narzędzia, zasobu lub promptu. Ten
przykład sprawdza zakres tokenu, a nie bezpośrednio rolę. System oparty na rolach
wymagałby również zaufanego mapowania ról na uprawnienia. Pakiet SDK języka Python udostępnia
zweryfikowany token dostępu w programie obsługi narzędzia:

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

Powyższy program obsługi w TypeScript sprawdza `User.Read` dla całego punktu końcowego; nie
implementuje autoryzacji poszczególnych narzędzi. Dodaj kontrolę specyficzną dla żądania przed
wykonaniem jakiejkolwiek uprzywilejowanej operacji, zamiast polegać wyłącznie na
tej kontroli punktu końcowego.

### Podsumowanie

Wypróbuj poniższe zadania, aby zastosować kontrole uwierzytelniania i zakresu.

## Zadanie 1: Zbuduj serwer i klienta MCP używających poświadczeń typu bearer

W tym zadaniu wykorzystasz zdobytą wiedzę o przesyłaniu poświadczeń w nagłówkach.

## Rozwiązanie 1

[Rozwiązanie 1](./code/README.md)

## Zadanie 2: Rozszerz rozwiązanie z zadania 1, aby korzystało z JWT

Wykorzystaj pierwsze rozwiązanie, ale tym razem je ulepszmy. 

Zastąp lokalne, stałe poświadczenie typu bearer ćwiczeniem z JWT.

## Rozwiązanie 2

[Rozwiązanie 2](./solution/README.md)

## Wyzwanie

Dodaj kontrole zakresu dla poszczególnych narzędzi, takie jak te opisane w sekcji „Dodaj RBAC do MCP”. W przypadku kontroli dostępu opartej na rolach
zdefiniuj i egzekwuj również zaufane mapowanie ról na uprawnienia.

## Podsumowanie

Ta lekcja wprowadza uwierzytelnianie, autoryzację, tokeny internetowe JSON (JWTs),
oraz kontrolę dostępu opartą na rolach (RBAC). Przykłady lokalne służą do nauki,
a nie zastępują produkcyjnych mechanizmów kontroli tożsamości i autoryzacji.

Zbudowaliśmy solidne podstawy, korzystając z niestandardowych tokenów JWT, ale wraz ze wzrostem skali przechodzimy na model tożsamości oparty na standardach. Wdrożenie dostawcy tożsamości, takiego jak Entra lub Keycloak, pozwala powierzyć zaufanej platformie wystawianie tokenów, ich weryfikację i zarządzanie ich cyklem życia — dzięki czemu możemy skupić się na logice aplikacji i obsłudze użytkownika.

W tym celu przygotowaliśmy bardziej [zaawansowany rozdział o Entra](../../05-AdvancedTopics/mcp-security-entra/README.md)

## Sprawdź swoją wiedzę

1. Czym różni się uwierzytelnianie od autoryzacji?
2. Czy posiadanie tokenu oznacza, że wywołujący może używać każdego narzędzia?

Uwierzytelnianie ustala, kim jest wywołujący. Autoryzacja określa, co
może on robić. Sprawdzaj uprawnienia do każdego narzędzia; sam token nie
zapewnia dostępu do każdej operacji.

## Co dalej

- Dalej: [OAuth dla MCP](../../05-AdvancedTopics/mcp-oauth2-demo/README.md),
  a następnie [zabezpieczenia Microsoft Entra](../../05-AdvancedTopics/mcp-security-entra/README.md).
- Opcjonalnie: [Skonfiguruj inne hosty MCP](../12-mcp-hosts/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Zastrzeżenie**:
Niniejszy dokument został przetłumaczony za pomocą usługi tłumaczenia AI [Co-op Translator](https://github.com/Azure/co-op-translator). Choć dążymy do dokładności, prosimy pamiętać, że automatyczne tłumaczenia mogą zawierać błędy lub niedokładności. Oryginalny dokument w jego języku źródłowym należy uznawać za autorytatywne źródło. W przypadku informacji krytycznych zalecane jest skorzystanie z profesjonalnego tłumaczenia wykonanego przez człowieka. Nie ponosimy odpowiedzialności za jakiekolwiek nieporozumienia lub błędne interpretacje wynikające z użycia tego tłumaczenia.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->