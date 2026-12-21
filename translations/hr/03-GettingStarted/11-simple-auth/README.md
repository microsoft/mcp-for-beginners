# Jednostavna autentikacija

Ova je lekcija namijenjena [Specifikaciji MCP-a 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Razina:** Srednja. **Procijenjeno vrijeme:** 60–120 minuta, ne uključujući postavljanje.
**Preduvjet:** [Sigurnost MCP-a](../../02-Security/README.md) i funkcionalan
lokalni MCP poslužitelj.

**Redoslijed lekcija:** [Prethodno: Sigurnost MCP-a](../../02-Security/README.md) |
[Sljedeće: OAuth za MCP](../../05-AdvancedTopics/mcp-oauth2-demo/README.md).

Ova lekcija uvodi vjerodajnice i provjeru tokena prije lekcije o OAuthu.
Autorizacijski poslužitelj izdaje pristupne tokene; MCP poslužitelj je
poslužitelj resursa koji ih provjerava prije odobravanja pristupa. Primjer za Python
zahtijeva vanjskog izdavatelja. Primjeri za TypeScript koriste lokalne ogledne
vjerodajnice i nisu potpuna implementacija OAutha.

## Što podrazumijevamo pod autentikacijom?

Auth je skraćenica za autentikaciju i autorizaciju. Trebamo učiniti dvije stvari:

- **Autentikacija** utvrđuje identitet pozivatelja.
- **Autorizacija**, postupak je utvrđivanja treba li korisnik imati pristup tim određenim resursima koje traži, primjerice ovim narudžbama ili ovim proizvodima, ili smije li čitati sadržaj, ali ne i brisati ga.

## Vjerodajnice: kako sustavu kažemo tko smo

Klijent poslužitelju predočuje vjerodajnicu. Primjeri uključuju lozinku, API
ključ ili pristupni token. API ključ ili token nositelja ne mora nužno identificirati
određenu osobu.

To podrazumijeva slanje putem zaglavlja naziva "Authorization", ovako:

```http
Authorization: Bearer secret123
```

Ovo prikazuje vjerodajnicu nositelja u oglednom primjeru, a ne HTTP Basic autentikaciju. Basic upotrebljava drukčiji oblik zaglavlja, `Authorization: Basic <base64(username:password)>`. Nikad nemojte izravno upisivati nijednu vrstu tajne u stvarnu aplikaciju. Cjelokupni tijek funkcionira ovako:

Korisnik od klijenta zatraži podatke. Klijent poslužitelju šalje zahtjev i svoju
vjerodajnicu. Poslužitelj vraća podatke ili odgovara statusom
401 ako vjerodajnica nije valjana.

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

Sloj za autentikaciju provjerava vjerodajnice prije pokretanja MCP rukovatelja.
Vježba za [Python](#-2--implement-a-middleware-for-the-server) konfigurira
SDK za provjeru tokena koje je izdao izdavatelj i zahtijevanje opsega `Admin.Write` .
Provjerava i to da zahtjev bez vjerodajnica dobiva izazov 401.
Vježba za [klijenta TypeScript](#-3--send-web-request-with-credential-via-header)
šalje token nositelja lokalnom oglednom poslužitelju.

Osnovni primjer za Python umjesto toga zahtijeva `mcp:read` ; zatražite token s opsegom
koji zahtijeva poslužitelj koji pokrećete.

Poslužitelj odbacuje zahtjeve bez vjerodajnica ili s nevaljanim vjerodajnicama i vraća 401. Valjana vjerodajnica
bez potrebnih ovlasti može dobiti odgovor 403.

## Vježba: implementacija autentikacije

Primijenimo ono što smo naučili i pokušajmo to implementirati. Evo plana:

Poslužitelj

- Izradite web-poslužitelj i instancu MCP-a.
- Implementirajte međuprogramsku podršku za poslužitelj.

Klijent 

- Pošaljite web-zahtjev s vjerodajnicom u zaglavlju.

### -1- Izradite web-poslužitelj i instancu MCP-a

> [!NOTE]
> Primjeri za TypeScript koriste modularni SDK 2.4.0 s autentificiranim,
> samostalnim `2026-07-28` zahtjevima. Nema rukovanja inicijalizacijom
> ni ID-a protokolarne sesije. Pogledajte
> [Što se promijenilo u MCP-u: specifikacija iz 2026-07-28](../../01-CoreConcepts/mcp-2026-07-28.md).

U prvom koraku trebamo izraditi instancu web-poslužitelja i MCP poslužitelj.

**Python**

Izradite MCP poslužitelj pomoću sučelja za autentikaciju Python SDK-a 2.3.0
i pokrenite njegov HTTP program bez stanja. Slijedite upute za
[postavljanje osnovnog primjera](./code/basic/python/README.md) ili
[postavljanje rješenja](./solution/python/README.md) u zasebnom okruženju.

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

U ovom kodu:

- Konfiguriramo provjeravatelja, obvezni opseg i metapodatke zaštićenog resursa.
- Registriramo alat za sat i pokrećemo poslužitelj na povratnoj adresi uz provjere Host i Origin.

**TypeScript**

Ovdje stvaramo instancu MCP poslužitelja.

```typescript
import { createMcpHandler, McpServer } from "@modelcontextprotocol/server";
import { toNodeHandler } from "@modelcontextprotocol/node";
```

Upotrijebite `createMcpHandler` za izradu novog poslužitelja za svaki zahtjev. Autentificirajte prije prosljeđivanja na `toNodeHandler`; nemojte pohranjivati prijenosne sesije:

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

Rukovatelj poslužuje moderan HTTP po zahtjevu. Ne inicijalizira sesije niti otvara samostalne GET tokove.

Zatim provjerite dolaznu vjerodajnicu prije obrade MCP zahtjeva.

### -2- Implementirajte međuprogramsku podršku za poslužitelj

Sloj za autentikaciju provjerava zaglavlje `Authorization` prije nego što zahtjev
može izlistati alate, pročitati resurs ili pozvati neku drugu značajku MCP-a. Python SDK
pruža taj sloj; primjer za TypeScript samostalno provjerava lokalni token.

**Python**

SDK pruža sloj za autentikaciju. Dok je poslužitelj pokrenut, provjerite
zahtjev u kojem nedostaje zaglavlje `Authorization` :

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

Ovdje šaljemo poruku 401 Unauthorized jer klijent nije prošao autentikaciju.

Nevaljana vjerodajnica također bi trebala vratiti 401 Unauthorized. Valjana vjerodajnica
bez potrebnih ovlasti može dobiti 403 Forbidden. Konfigurirajte provjeravatelja SDK-a:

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

Implementacija `JWTVerifier` u rješenju provjerava izdavatelja,
publiku, potpis, istek valjanosti i obvezne zahtjeve pomoću JWKS-a izdavatelja
((skupa JSON Web ključeva)):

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

Nemojte pohranjivati vjerodajnice u izvornom kodu; konfigurirajte pouzdanog izdavatelja i
njegove ključeve putem pouzdane konfiguracije implementacije.

**TypeScript**

Gornji Node HTTP poslužitelj provjerava vjerodajnice prije prosljeđivanja zahtjeva.

Trebamo:

- Upotrijebiti varijablu zahtjeva za provjeru proslijeđene vjerodajnice u `Authorization` svojstvu.
- Provjeriti vjerodajnicu i, ako je valjana, nastaviti sa zahtjevom kako bi MCP klijenta izvršio očekivanu radnju (npr. izlistao alate, pročitao resurs ili obavio nešto drugo povezano s MCP-om).

Najprije pri pokretanju zahtijevajte ogledni token na strani poslužitelja:

```typescript
const token = process.env.MCP_TOKEN;
if (!token) throw new Error("Set MCP_TOKEN before starting the server");
```

Zatim usporedite vjerodajnicu zahtjeva i odbijte je ako nedostaje ili nije valjana:

```typescript
const supplied = Buffer.from(req.headers.authorization ?? "");
if (supplied.length !== expected.length || !timingSafeEqual(supplied, expected)) {
  res.writeHead(401, { "WWW-Authenticate": 'Bearer realm="local-mcp-lesson"' }).end("Unauthorized");
  return;
}
```

Nevaljana vjerodajnica vraća 401. Valjana vjerodajnica bez dovoljnih ovlasti za neku radnju vraća 403.

Prihvaćeni zahtjev prosljeđuje se MCP rukovatelju:

```typescript
// Only authenticated requests reach this adapter.
await handler(req, res);
```

Postavili smo web-poslužitelj tako da prihvaća međuprogramsku podršku za provjeru vjerodajnice koju nam, nadamo se, šalje klijent. A što je sa samim klijentom?

### -3- Slanje web-zahtjeva s vjerodajnicom u zaglavlju

Moramo osigurati da klijent prosljeđuje vjerodajnicu u zaglavlju. Budući da ćemo za to upotrijebiti MCP klijenta, trebamo utvrditi kako se to radi.

**Python**

Za klijenta trebamo proslijediti zaglavlje s vjerodajnicom, ovako:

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

Primijetite kako popunjavamo `headers` svojstvo HTTP klijenta, ovako `headers={"Authorization": f"Bearer {token}"}`. U Python SDK-u 2.x zaglavlja, vremenska ograničenja i autentikacija konfiguriraju se na `httpx2.AsyncClient` koji prosljeđujete funkciji `streamable_http_client`.

**TypeScript**

To možemo riješiti u dva koraka:

1. Popunite konfiguracijski objekt našom vjerodajnicom.
2. Proslijedite konfiguracijski objekt prijenosu.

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

Iznad vidite kako smo morali izraditi objekt `options` i smjestiti zaglavlja u njegovo svojstvo `requestInit` .

VAŽNO: Kako to možemo poboljšati? Trenutačna implementacija ima nekoliko problema. Prije svega, ovakvo prosljeđivanje vjerodajnice prilično je rizično ako nemate barem HTTPS. Čak i tada vjerodajnica može biti ukradena, pa vam treba sustav koji omogućuje jednostavno opozivanje tokena i dodatne provjere, primjerice odakle u svijetu zahtjev dolazi i šalje li se prečesto (ponašanje nalik botu), ukratko, postoji čitav niz mogućih problema. 

Ovaj je lokalni primjer početna točka za učenje, a ne produkcijski dizajn
autentikacije. Zatim istražite format JSON Web Token ((JWT)) i
dodatne provjere potrebne za dizajn koji se temelji na tokenima.

## JSON Web Tokeni (JWT)

JWT sadrži zahtjeve i često je potpisan kako bi primatelj mogao provjeriti njegov
integritet. Sam JWT ne autentificira pozivatelja niti jamči sigurnu
autorizaciju:

- **Provjerite prije uporabe.** Provjerite potpis, dopušteni algoritam, izdavatelja,
  publiku, istek valjanosti i sve druge zahtjeve koje nalaže vaša pravila. Dekodiranje tokena
  nije isto što i provjera valjanosti.
- **Ograničite pristup.** Provjerite opsege ili uloge za svaku radnju. Zahtjevi ne
  provode automatski dozvole, a potpisani sadržaj nije nužno
  šifriran.
- **Zaštitite vjerodajnice.** Upotrebljavajte HTTPS izvan lokalne povratne adrese, nemojte dijeliti
  tokene i upotrebljavajte kratko trajanje primjereno aplikaciji.
- **Planirajte opoziv.** Samostalni token ne omogućuje automatski
  opoziv ni introspekciju. Za to je potrebna podrška sustava identiteta
  i poslužitelja resursa.

Pružatelji identiteta mogu izdavati tokene u sklopu tijekova OAuth i OpenID Connect.
Ova lokalna vježba prikazuje rad tokena, a ne cjelovit tijek OAutha.

## Istraživanje provjere JWT-a

Dakle, na visokoj razini trebamo učiniti sljedeće:

- **Naučiti sastaviti JWT token** i pripremiti ga za slanje s klijenta na poslužitelj.
- **Provjeriti valjanost JWT tokena**, i, ako je valjan, omogućiti klijentu pristup našim resursima.
- **Sigurna pohrana tokena**. Kako pohranjujemo taj token.
- **Zaštita ruta**. Moramo zaštititi rute; u našem slučaju trebamo zaštititi rute i određene značajke MCP-a.
- **Razmotriti obnovu tokena**. Produkcijski sustav identiteta može izdavati i rotirati
  tokene za osvježavanje; ova lokalna vježba ne implementira taj tijek.

### -1- Sastavljanje JWT tokena

Prije svega, JWT token sastoji se od sljedećih dijelova:

- **zaglavlje**, algoritam koji se upotrebljava i vrsta tokena.
- **korisni teret**, zahtjevi, kao što je sub (korisnik ili entitet koji token predstavlja. U scenariju autentikacije to je obično ID korisnika), exp (vrijeme isteka) role (uloga)
- **potpis**, potpisan tajnom ili privatnim ključem.

Za to ćemo morati sastaviti zaglavlje i korisni teret te tako izraditi kodirani token.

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

U gornjem kodu:

- Potpisali smo token pomoću RS256 i generiranog privatnog ključa RSA.
- Dodali smo zahtjeve za izdavatelja, publiku, predmet, ID klijenta, opseg, vrijeme izdavanja i istek valjanosti
  te zatim token provjerili odgovarajućim javnim ključem.

**TypeScript**

Ovdje će nam trebati neke ovisnosti koje će nam pomoći sastaviti JWT token.
Slijedite [vodič za rješenje u TypeScriptu](./solution/typescript/README.md) za
postavljanje. Njegov generator zamjenjuje `.env.token` bez ispisivanja tokena ili
izmjene datoteke `.env`. Nemojte dijeliti token niti predavati datoteku u repozitorij.
Na sustavima POSIX generator ograničava pristup novim i postojećim datotekama tokena samo na vlasnika
prije zapisivanja. U sustavu Windows sami ograničite ACL datoteke;
bitovi načina rada POSIX-a ne pružaju zaštitu ACL-om sustava Windows.

Ovisnosti

```sh

npm install jsonwebtoken
npm install --save-dev @types/jsonwebtoken
```

Sad kad smo to postavili, izradimo zaglavlje i korisni teret te pomoću njih kodirani token.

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

Ovaj token:

potpisan je pomoću HS256
vrijedi 1 sat
sadrži zahtjeve kao što su sub, name, admin, iat i exp.

### -2- Provjera valjanosti tokena

Morat ćemo i provjeravati valjanost tokena na poslužitelju kako bismo bili sigurni da je ono što nam klijent šalje doista valjano. Trebamo obaviti niz provjera, od provjere strukture do valjanosti. Preporučuje se dodati i druge provjere, primjerice postoji li korisnik u vašem sustavu i još mnogo toga.

Da bismo provjerili valjanost tokena, moramo ga dekodirati kako bismo ga mogli pročitati, a zatim početi provjeravati njegovu valjanost:

**Python**

```python
# After defining demonstrate() from the JWT lab:
claims = demonstrate()
print(claims)
```

Funkcija `demonstrate` provjerava potpis pomoću javnog ključa i
provjerava konfigurirane zahtjeve. Neuspješna provjera valjanosti izaziva iznimku.

**TypeScript**

Ovdje moramo pozvati `jwt.verify` kako bismo dobili dekodiranu verziju tokena koju možemo dodatno analizirati. Ako taj poziv ne uspije, struktura tokena nije ispravna ili token više nije valjan. 

```typescript
const claims = verifyToken(token);
if (!claims) throw new Error("Invalid or expired token");
```

NAPOMENA: kao što je ranije spomenuto, trebali bismo obaviti dodatne provjere kako bismo potvrdili da se token odnosi na korisnika u našem sustavu i da korisnik ima prava koja token navodi.

Zatim ćemo pogledati kontrolu pristupa na temelju uloga, poznatu i kao RBAC.

## Dodavanje kontrole pristupa na temelju uloga

Ideja je izraziti da različite uloge imaju različite dozvole. Primjerice, pretpostavimo da administrator može sve, običan korisnik može čitati/i pisati, a gost može samo čitati. Evo nekoliko mogućih razina dozvola:

- Admin.Write 
- User.Read
- Guest.Read

Uloge i opsezi OAutha nisu isto: sustav identiteta može mapirati uloge na
opsege, no sljedeći primjeri provjeravaju opsege, a ne implementiraju to
mapiranje. Provjera na razini krajnje točke primjenjuje se na svaki zahtjev; za detaljniju
autorizaciju potrebno je provoditi provjere i za pojedinačne radnje.

**Python**

Konfiguracija [ranijeg provjeravatelja](#-2--implement-a-middleware-for-the-server)
upotrebljava `required_scopes=["Admin.Write"]` za cijelu krajnju točku. Promijenite ovu
postavku da biste zahtijevali drukčiji opseg. Ovo nije provjera dozvola po alatu.

Pokrenite poslužitelj lokalno uz provjeru Host i Origin:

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

Ovaj Node HTTP rukovatelj provjerava token prije prosljeđivanja svakog zahtjeva.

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

Obrađivač upotrebljava `verifyToken`, a zatim provjerava mali unaprijed definirani popis korisnika za potrebe podučavanja
i `User.Read` opseg. Pravoj su aplikaciji potrebni pouzdani podaci o identitetu
i pravila autorizacije primjerena svakoj operaciji.

Klijent šalje svoj generirani JWT lokalnom obrađivaču:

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

Zatim provjerite autorizaciju za određeni MCP alat.

### -3- Dodavanje RBAC-a u MCP

Autorizacija se možda mora razlikovati i ovisno o alatu, resursu ili promptu. Ovaj
primjer provjerava opseg tokena, a ne izravno ulogu. Sustav temeljen na ulogama također bi
morao imati pouzdano mapiranje uloga na dozvole. Python SDK čini
provjereni pristupni token dostupnim u obrađivaču alata:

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

Gornji obrađivač u TypeScriptu provjerava `User.Read` za cijelu krajnju točku; ne
provodi autorizaciju za pojedinačne alate. Dodajte provjeru specifičnu za zahtjev prije
izvođenja bilo koje privilegirane operacije, umjesto da se oslanjate samo na tu
provjeru.

### Ukratko

Pokušajte primijeniti provjere autentifikacije i opsega u zadacima u nastavku.

## Zadatak 1: Izradite MCP poslužitelj i klijent koji upotrebljavaju vjerodajnicu nositelja

Ovdje ćete primijeniti ono što ste naučili o slanju vjerodajnica putem zaglavlja.

## Rješenje 1

[Rješenje 1](./code/README.md)

## Zadatak 2: Nadogradite rješenje iz 1. zadatka tako da upotrebljava JWT

Uzmite prvo rješenje, ali ga ovaj put poboljšajmo. 

Zamijenite lokalnu fiksnu vjerodajnicu nositelja vježbom s JWT-om.

## Rješenje 2

[Rješenje 2](./solution/README.md)

## Izazov

Dodajte provjere opsega za pojedine alate poput onih u odjeljku „Dodavanje RBAC-a u MCP”. Za kontrolu
pristupa temeljenu na ulogama definirajte i provedite pouzdano mapiranje uloga na dozvole.

## Sažetak

Ova lekcija uvodi autentifikaciju, autorizaciju, JSON Web tokene ((JWT-ove)),
i kontrolu pristupa temeljenu na ulogama ((RBAC)). Lokalni primjeri služe za podučavanje,
a ne kao zamjena za produkcijske kontrole identiteta i autorizacije.

Izgradili smo čvrste temelje s prilagođenim JWT-ovima, no kako budemo povećavali opseg, prelazimo na model identiteta utemeljen na standardima. Uvođenjem davatelja identiteta kao što su Entra ili Keycloak možemo prepustiti pouzdanoj platformi izdavanje i provjeru tokena te upravljanje njihovim životnim ciklusom — pa se možemo usredotočiti na logiku aplikacije i korisničko iskustvo.

Za to imamo naprednije [poglavlje o Entri](../../05-AdvancedTopics/mcp-security-entra/README.md)

## Provjerite svoje razumijevanje

1. Koja je razlika između autentifikacije i autorizacije?
2. Znači li posjedovanje tokena da pozivatelj smije pozvati svaki alat?

Autentifikacija utvrđuje tko je pozivatelj. Autorizacija određuje što
taj pozivatelj smije učiniti. Provjerite autorizaciju za svaki alat; sam token ne
daje pristup svakoj operaciji.

## Što slijedi

- Sljedeće: [OAuth za MCP](../../05-AdvancedTopics/mcp-oauth2-demo/README.md),
  zatim [sigurnost Microsoft Entra](../../05-AdvancedTopics/mcp-security-entra/README.md).
- Neobavezno: [Postavljanje drugih MCP hostova](../12-mcp-hosts/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Napomena**:
Ovaj dokument je preveden korištenjem AI prevoditeljskog servisa [Co-op Translator](https://github.com/Azure/co-op-translator). Iako težimo točnosti, imajte na umu da automatski prijevodi mogu sadržavati greške ili netočnosti. Izvorni dokument na izvornom jeziku treba smatrati autoritativnim izvorom. Za važne informacije preporuča se profesionalni ljudski prijevod. Nismo odgovorni za bilo kakva nesporazumevanja ili pogrešne interpretacije koje proizlaze iz korištenja ovog prijevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->