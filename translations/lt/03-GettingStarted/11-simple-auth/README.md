# Paprastas autentifikavimas

Ši pamoka skirta [MCP specifikacijai 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Lygis:** Vidutinis. **Numatoma trukmė:** 60–120 minučių, neįskaitant paruošimo.
**Būtinos išankstinės žinios:** [MCP sauga](../../02-Security/README.md) ir veikiantis
vietinis MCP serveris.

**Mokymosi seka:** [Ankstesnė pamoka: MCP sauga](../../02-Security/README.md) |
[Kita pamoka: OAuth protokolas MCP](../../05-AdvancedTopics/mcp-oauth2-demo/README.md).

Šioje pamokoje prieš OAuth pamoką pristatomi prisijungimo duomenys ir prieigos raktų
tikrinimas. Prieigos raktus išduoda autorizavimo serveris, o MCP serveris yra
išteklių serveris, kuris prieš suteikdamas prieigą juos patikrina. Python pavyzdžiui
reikia išorinio išdavėjo. TypeScript pavyzdžiuose naudojami vietiniai mokomieji
prisijungimo duomenys ir tai nėra visavertis OAuth įgyvendinimas.

## Ką reiškia autentifikavimas ir autorizavimas?

Autentifikavimas ir autorizavimas – du susiję, bet skirtingi veiksmai:

- **Autentifikavimas** nustato besikreipiančio subjekto tapatybę.
- **Autorizavimas**, yra procesas, kuriuo nustatoma, ar naudotojui turėtų būti suteikta prieiga prie konkrečių prašomų išteklių, pavyzdžiui, tam tikrų užsakymų ar produktų, arba ar jam leidžiama skaityti turinį, bet ne jį ištrinti.

## Prisijungimo duomenys: kaip prisistatome sistemai

Klientas pateikia serveriui prisijungimo duomenis. Tai gali būti slaptažodis, API
raktas arba prieigos raktas. API raktas ar pateikėjo prieigos raktas nebūtinai identifikuoja
konkretų asmenį.

Duomenys siunčiami antraštėje „Authorization“, pavyzdžiui:

```http
Authorization: Bearer secret123
```

Šiame supaprastintame pavyzdyje rodomas pateikėjo prieigos raktas, o ne HTTP Basic autentifikavimas. Basic naudojama kitokia antraštės forma – `Authorization: Basic <base64(username:password)>`. Tikroje programoje niekada neįrašykite nė vienos rūšies slaptųjų duomenų tiesiai į kodą. Visas procesas veikia taip:

Naudotojas paprašo kliento duomenų. Klientas išsiunčia užklausą ir savo
prisijungimo duomenis serveriui. Serveris grąžina duomenis arba atsako kodu
401, jei prisijungimo duomenys negalioja.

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

Autentifikavimo sluoksnis patikrina prisijungimo duomenis prieš paleidžiant MCP apdorojimo programą.
Atliekant [Python užduotį](#-2--implement-a-middleware-for-the-server) sukonfigūruojamas
SDK, kad tikrintų išdavėjo pateiktus prieigos raktus ir reikalautų `Admin.Write` aprėpties.
Taip pat patikrinama, ar į užklausą be prisijungimo duomenų atsakoma 401 autentifikavimo reikalavimu.
Atliekant [TypeScript kliento užduotį](#-3--send-web-request-with-credential-via-header)
vietiniam mokomajam serveriui siunčiamas pateikėjo prieigos raktas.

Pagrindiniam Python pavyzdžiui vietoj to reikia `mcp:read` ; prašykite prieigos rakto su
aprėptimi, kurios reikalauja jūsų paleistas serveris.

Serveris atmeta trūkstamus arba negaliojančius prisijungimo duomenis, grąžindamas 401. Galiojantys prisijungimo duomenys,
kuriems trūksta leidimų, gali sulaukti atsakymo 403.

## Užduotis: įgyvendinkite autentifikavimą

Pritaikykime savo žinias ir pabandykime tai įgyvendinti. Štai planas:

Serveris

- Sukurkite žiniatinklio serverį ir MCP egzempliorių.
- Įgyvendinkite serverio tarpinę programinę įrangą.

Klientas 

- Išsiųskite žiniatinklio užklausą su prisijungimo duomenimis antraštėje.

### -1- Sukurkite žiniatinklio serverį ir MCP egzempliorių

> [!NOTE]
> TypeScript pavyzdžiuose naudojamas modulinis SDK 2.4.0 su autentifikuotomis,
> savarankiškomis `2026-07-28` užklausomis. Nėra nei pradinio ryšio užmezgimo,
> nei protokolo seanso ID. Žr.
> [Kas pasikeitė MCP: 2026-07-28 specifikacija](../../01-CoreConcepts/mcp-2026-07-28.md).

Pirmiausia turime sukurti žiniatinklio serverio egzempliorių ir MCP serverį.

**Python**

Sukurkite MCP serverį naudodami Python SDK 2.3.0 autentifikavimo sąsajas
ir paleiskite jo būsenos neišsaugančią HTTP programą. Atskiroje aplinkoje vadovaukitės
[pagrindinio pavyzdžio paruošimo instrukcijomis](./code/basic/python/README.md) arba
[sprendimo paruošimo instrukcijomis](./solution/python/README.md) .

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

Šiame kode:

- Sukonfigūruojame tikrintuvą, reikiamą aprėptį ir apsaugoto ištekliaus metaduomenis.
- Užregistruojame laikrodžio įrankį ir paleidžiame serverį vietinėje loopback sąsajoje, tikrindami Host ir Origin.

**TypeScript**

Čia sukuriame MCP serverio egzempliorių.

```typescript
import { createMcpHandler, McpServer } from "@modelcontextprotocol/server";
import { toNodeHandler } from "@modelcontextprotocol/node";
```

Naudokite `createMcpHandler` naujam serveriui kiekvienai užklausai sukurti. Prieš persiųsdami užklausą į `toNodeHandler`, autentifikuokite ją; neišsaugokite seansų transporto objektų:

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

Apdorojimo programa aptarnauja šiuolaikines atskiras HTTP užklausas. Ji neinicializuoja seansų ir neatidaro atskirų GET srautų.

Tada prieš apdorodami MCP užklausas patikrinkite gautus prisijungimo duomenis.

### -2- Įgyvendinkite serverio tarpinę programinę įrangą

Autentifikavimo sluoksnis patikrina `Authorization` antraštę prieš leisdamas užklausai
išvardyti įrankius, skaityti išteklių ar iškviesti kitą MCP funkciją. Python SDK
pateikia šį sluoksnį, o TypeScript pavyzdyje prieigos raktas tikrinamas vietiniu būdu.

**Python**

SDK pateikia autentifikavimo sluoksnį. Paleidę serverį, patikrinkite
užklausą be `Authorization` antraštės:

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

Čia siunčiame pranešimą 401 Unauthorized, nes kliento autentifikavimas nepavyksta.

Pateikus negaliojančius prisijungimo duomenis taip pat turėtų būti grąžinamas atsakymas 401 Unauthorized. Pateikus galiojančius duomenis
be reikiamo leidimo gali būti grąžinamas atsakymas 403 Forbidden. Sukonfigūruokite SDK tikrintuvą:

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

Sprendime esantis `JWTVerifier` įgyvendinimas patikrina išdavėją,
auditoriją, parašą, galiojimo pabaigą ir reikiamus teiginius naudodamas išdavėjo JWKS
(JSON žiniatinklio raktų rinkinį):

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

Nelaikykite prisijungimo duomenų pirminiame kode, o patikimą išdavėją ir
jo raktus nurodykite patikimoje diegimo konfigūracijoje.

**TypeScript**

Pirmiau pateiktas Node HTTP serveris patikrina prisijungimo duomenis prieš persiųsdamas užklausas.

Turime:

- Patikrinti užklausos kintamojo `Authorization` savybėje perduotus prisijungimo duomenis.
- Patikrinti prisijungimo duomenis ir, jei jie galioja, leisti tęsti užklausą ir atlikti kliento MCP prašomą veiksmą (pvz., išvardyti įrankius, perskaityti išteklių ar atlikti kitą su MCP susijusį veiksmą).

Pirmiausia paleidimo metu pareikalaukite serverio mokomojo prieigos rakto:

```typescript
const token = process.env.MCP_TOKEN;
if (!token) throw new Error("Set MCP_TOKEN before starting the server");
```

Tada palyginkite užklausos prisijungimo duomenis ir atmeskite juos, jei jų nėra arba jie negalioja:

```typescript
const supplied = Buffer.from(req.headers.authorization ?? "");
if (supplied.length !== expected.length || !timingSafeEqual(supplied, expected)) {
  res.writeHead(401, { "WWW-Authenticate": 'Bearer realm="local-mcp-lesson"' }).end("Unauthorized");
  return;
}
```

Dėl negaliojančių prisijungimo duomenų grąžinamas 401. Dėl galiojančių duomenų, kuriems nepakanka leidimų operacijai, grąžinamas 403.

Priimta užklausa perduodama MCP apdorojimo programai:

```typescript
// Only authenticated requests reach this adapter.
await handler(req, res);
```

Sukonfigūravome žiniatinklio serverį naudoti tarpinę programinę įrangą, kuri tikrina, ar klientas atsiuntė prisijungimo duomenis. O kaip pats klientas?

### -3- Išsiųskite žiniatinklio užklausą su prisijungimo duomenimis antraštėje

Turime užtikrinti, kad klientas perduotų prisijungimo duomenis antraštėje. Kadangi tam naudosime MCP klientą, turime išsiaiškinti, kaip tai padaryti.

**Python**

Klientui turime perduoti antraštę su prisijungimo duomenimis, pavyzdžiui:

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

Atkreipkite dėmesį, kaip užpildome HTTP kliento savybę `headers` – `headers={"Authorization": f"Bearer {token}"}`. Python SDK 2.x versijoje antraštės, skirtojo laiko ir autentifikavimo nuostatos konfigūruojamos objekte `httpx2.AsyncClient` , kurį perduodate į `streamable_http_client`.

**TypeScript**

Tai galime padaryti dviem žingsniais:

1. Užpildykite konfigūracijos objektą prisijungimo duomenimis.
2. Perduokite konfigūracijos objektą transporto sluoksniui.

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

Pirmiau matote, kaip turėjome sukurti objektą `options` ir įrašyti antraštes į savybę `requestInit` .

SVARBU: kaip galime tai patobulinti? Dabartinis įgyvendinimas turi trūkumų. Pirmiausia taip perduoti prisijungimo duomenis gana rizikinga, jei nenaudojate bent jau HTTPS. Net ir tada duomenys gali būti pavogti, todėl reikia sistemos, kurioje būtų galima lengvai atšaukti prieigos raktą ir atlikti papildomas patikras, pavyzdžiui, nustatyti, iš kurios pasaulio vietos atkeliauja užklausa ir ar ji nesiunčiama pernelyg dažnai (robotams būdingas elgesys). Trumpai tariant, reikia atsižvelgti į daugybę aspektų. 

Šis vietinis pavyzdys yra mokymosi pradžios taškas, o ne produkcinės aplinkos
autentifikavimo projektas. Toliau susipažinkite su JSON žiniatinklio rakto (JWT) formatu ir
papildomomis patikromis, kurių reikia prieigos raktais pagrįstam sprendimui.

## JSON žiniatinklio raktai, JWT

JWT yra teiginių ir jis dažnai pasirašomas, kad gavėjas galėtų patikrinti jo
vientisumą. Vien JWT neautentifikuoja besikreipiančio subjekto ir negarantuoja saugaus
autorizavimo:

- **Patikrinkite prieš naudodami.** Patikrinkite parašą, leidžiamą algoritmą, išdavėją,
  auditoriją, galiojimo pabaigą ir visus kitus pagal jūsų politiką reikiamus teiginius. Prieigos rakto dekodavimas
  nėra jo tikrinimas.
- **Ribokite prieigą.** Patikrinkite kiekvienos operacijos aprėptis arba vaidmenis. Teiginiai
  automatiškai neužtikrina leidimų, o pasirašyti duomenys nebūtinai yra
  užšifruoti.
- **Apsaugokite prisijungimo duomenis.** Už vietinės loopback sąsajos ribų naudokite HTTPS, nesidalykite
  prieigos raktais ir nustatykite programai tinkamą trumpą jų galiojimo laiką.
- **Numatykite atšaukimą.** Savarankiškas prieigos raktas automatiškai nesuteikia
  atšaukimo ar būsenos tikrinimo galimybės. Tam reikia tapatybės sistemos
  ir išteklių serverio palaikymo.

Tapatybės teikėjai gali išduoti prieigos raktus vykdant OAuth ir OpenID Connect
procesus. Ši vietinė užduotis parodo prieigos raktų veikimą, o ne visą OAuth procesą.

## JWT tikrinimo nagrinėjimas

Bendrais bruožais turime atlikti šiuos pakeitimus:

- **Išmokti sukurti JWT** ir paruošti jį siųsti iš kliento serveriui.
- **Patikrinti JWT**, ir, jei jis galioja, suteikti klientui prieigą prie mūsų išteklių.
- **Saugiai laikyti prieigos raktą**. Nuspręsti, kaip laikysime šį prieigos raktą.
- **Apsaugoti maršrutus**. Turime apsaugoti maršrutus, o mūsų atveju – ir konkrečias MCP funkcijas.
- **Apsvarstyti prieigos raktų atnaujinimą**. Produkcinėje aplinkoje veikianti tapatybės sistema gali išduoti ir keisti
  atnaujinimo raktus; šioje vietinėje užduotyje toks procesas neįgyvendinamas.

### -1- Sukurkite JWT

Pirmiausia JWT sudaro šios dalys:

- **antraštė**, naudojamas algoritmas ir prieigos rakto tipas.
- **duomenų dalis**, teiginiai, tokie kaip sub (naudotojas arba subjektas, kuriam atstovauja prieigos raktas; autentifikavimo atveju tai paprastai yra naudotojo ID), exp (kada baigiasi galiojimas) role (vaidmuo)
- **parašas**, pasirašomas slaptuoju arba privačiuoju raktu.

Tam reikės sukurti antraštę, duomenų dalį ir užkoduotą prieigos raktą.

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

Pirmiau pateiktame kode:

- Pasirašėme prieigos raktą naudodami RS256 ir sugeneruotą privatųjį RSA raktą.
- Pridėjome išdavėjo, auditorijos, subjekto, kliento ID, aprėpties, išdavimo laiko ir galiojimo pabaigos
  teiginius, tada patikrinome prieigos raktą atitinkamu viešuoju raktu.

**TypeScript**

Čia mums reikės kelių priklausomybių, kurios padės sukurti JWT.
Norėdami paruošti aplinką, vadovaukitės [TypeScript sprendimo vadovu](./solution/typescript/README.md) .
Jo generatorius pakeičia `.env.token` neišspausdindamas prieigos rakto ir
nekeisdamas `.env`. Nesidalykite prieigos raktu ir neįtraukite failo į repozitoriją.
POSIX sistemose generatorius prieš įrašydamas duomenis apriboja naujų ir esamų prieigos rakto failų
prieigą taip, kad juos pasiektų tik savininkas. Windows sistemoje failo ACL apribokite patys;
POSIX režimo bitai neužtikrina Windows ACL apsaugos.

Priklausomybės

```sh

npm install jsonwebtoken
npm install --save-dev @types/jsonwebtoken
```

Dabar, kai viską paruošėme, sukurkime antraštę ir duomenų dalį, o iš jų – užkoduotą prieigos raktą.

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

Šis prieigos raktas:

Pasirašytas naudojant HS256
Galioja 1 valandą
Turi tokius teiginius kaip sub, name, admin, iat ir exp.

### -2- Patikrinkite prieigos raktą

Taip pat turėsime patikrinti prieigos raktą. Tai turėtume padaryti serveryje, kad įsitikintume, jog kliento siunčiami duomenys iš tiesų galioja. Reikėtų atlikti daug patikrų – nuo struktūros iki galiojimo. Taip pat rekomenduojama papildomai patikrinti, ar naudotojas yra jūsų sistemoje, ir kitus dalykus.

Norėdami patikrinti prieigos raktą, turime jį dekoduoti, kad galėtume perskaityti ir pradėti tikrinti jo galiojimą:

**Python**

```python
# After defining demonstrate() from the JWT lab:
claims = demonstrate()
print(claims)
```

Funkcija `demonstrate` patikrina parašą naudodama viešąjį raktą ir
patikrina sukonfigūruotus teiginius. Nepavykus patikrai, iškeliama išimtis.

**TypeScript**

Čia turime iškviesti `jwt.verify` , kad gautume dekoduotą prieigos rakto versiją, kurią galėtume toliau analizuoti. Jei šis iškvietimas nepavyksta, prieigos rakto struktūra netinkama arba jis nebegalioja. 

```typescript
const claims = verifyToken(token);
if (!claims) throw new Error("Invalid or expired token");
```

PASTABA: kaip minėta anksčiau, turėtume atlikti papildomas patikras, kad įsitikintume, jog šis prieigos raktas nurodo mūsų sistemos naudotoją ir kad naudotojas turi teises, kurias teigia turintis.

Toliau panagrinėkime vaidmenimis pagrįstą prieigos kontrolę, dar vadinamą RBAC.

## Vaidmenimis pagrįstos prieigos kontrolės pridėjimas

Esmė ta, kad skirtingi vaidmenys turi skirtingus leidimus. Pavyzdžiui, darome prielaidą, kad administratorius gali viską, įprastas naudotojas gali skaityti/rašyti, o svečias gali tik skaityti. Taigi galimi tokie leidimų lygiai:

- Admin.Write 
- User.Read
- Guest.Read

Vaidmenys ir OAuth aprėptys nėra tas pats: tapatybės sistema gali susieti vaidmenis su
aprėptimis, tačiau toliau pateikti pavyzdžiai tikrina aprėptis, o ne įgyvendina tokį
susiejimą. Visam galiniam taškui taikoma patikra galioja kiekvienai užklausai; detalesnis
autorizavimas taip pat turi būti užtikrinamas atskiroms operacijoms.

**Python**

Anksčiau pateiktoje [tikrintuvo konfigūracijoje](#-2--implement-a-middleware-for-the-server)
naudojama `required_scopes=["Admin.Write"]` visam galiniam taškui. Pakeiskite šią
nuostatą, kad būtų reikalaujama kitos aprėpties. Tai nėra atskirų įrankių leidimų patikra.

Paleiskite serverį vietinėje aplinkoje su Host ir Origin tikrinimu:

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

Ši Node HTTP apdorojimo programa patikrina prieigos raktą prieš persiųsdama kiekvieną užklausą.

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

Apdorojimo funkcija naudoja `verifyToken`, tada tikrina nedidelį programiniame kode aprašytą mokomųjų naudotojų
sąrašą ir `User.Read` apimtį. Tikrai programai reikia patikimų tapatybės
duomenų ir kiekvienai operacijai tinkamų autorizavimo taisyklių.

Klientas siunčia sugeneruotą JWT vietinei apdorojimo funkcijai:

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

Toliau patikrinkite konkretaus MCP įrankio autorizavimą.

### -3- Pridėkite RBAC prie MCP

Autorizavimas taip pat gali skirtis priklausomai nuo įrankio, ištekliaus ar raginimo. Šiame
pavyzdyje tikrinama žetono apimtis, o ne tiesiogiai vaidmuo. Vaidmenimis pagrįstai sistemai
taip pat reikėtų patikimo vaidmenų susiejimo su leidimais. „Python“ SDK leidžia
pasiekti patvirtintą prieigos žetoną įrankio apdorojimo funkcijoje:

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

Aukščiau pateikta „TypeScript“ apdorojimo funkcija tikrina `User.Read` visam galiniam taškui; ji
neįgyvendina kiekvieno įrankio autorizavimo. Prieš atlikdami
bet kurią privilegijuotą operaciją, pridėkite konkrečiai užklausai skirtą patikrą, o ne pasikliaukite vien
šio galinio taško patikra.

### Apibendrinimas

Pabandykite pritaikyti autentifikavimo ir apimties patikras toliau pateiktose užduotyse.

## 1 užduotis: sukurkite MCP serverį ir klientą, naudodami „Bearer“ kredencialą

Čia pritaikysite tai, ką išmokote apie kredencialų siuntimą antraštėse.

## 1 sprendimas

[1 sprendimas](./code/README.md)

## 2 užduotis: atnaujinkite 1 užduoties sprendimą, kad jis naudotų JWT

Paimkime pirmąjį sprendimą, bet šįkart jį patobulinkime. 

Vietoj fiksuoto vietinio „Bearer“ kredencialo naudokite JWT užduotį.

## 2 sprendimas

[2 sprendimas](./solution/README.md)

## Iššūkis

Pridėkite kiekvienam įrankiui skirtas apimties patikras, kaip aprašyta skyriuje „RBAC pridėjimas prie MCP“. Vaidmenimis pagrįstai
prieigos kontrolei taip pat apibrėžkite ir užtikrinkite patikimą vaidmenų susiejimą su leidimais.

## Santrauka

Šioje pamokoje pristatomi autentifikavimas, autorizavimas, JSON žiniatinklio žetonai (JWT),
ir vaidmenimis pagrįsta prieigos kontrolė (RBAC). Vietiniai pavyzdžiai yra mokomoji priemonė,
o ne gamybinės aplinkos tapatybės ir autorizavimo kontrolės priemonių pakaitalas.

Sukūrėme tvirtą pagrindą naudodami pasirinktinius JWT, tačiau didėjant mastui pereiname prie standartais pagrįsto tapatybės modelio. Pasirinkę tapatybės teikėją (IdP), pvz., „Entra“ ar „Keycloak“, galime patikimai platformai patikėti žetonų išdavimą, tikrinimą ir gyvavimo ciklo valdymą, o patys sutelkti dėmesį į programos logiką ir naudotojų patirtį.

Tam turime dar [pažangesnį skyrių apie „Entra“](../../05-AdvancedTopics/mcp-security-entra/README.md)

## Pasitikrinkite, ką išmokote

1. Kuo skiriasi autentifikavimas ir autorizavimas?
2. Ar turėdamas žetoną skambinantysis gali iškviesti bet kurį įrankį?

Autentifikavimas nustato, kas yra skambinantysis. Autorizavimas nustato, ką
tas skambinantysis gali daryti. Tikrinkite kiekvieno įrankio autorizavimą; vien žetonas
nesuteikia prieigos prie visų operacijų.

## Kas toliau

- Toliau: [OAuth, skirtas MCP](../../05-AdvancedTopics/mcp-oauth2-demo/README.md),
  po to – [„Microsoft Entra“ sauga](../../05-AdvancedTopics/mcp-security-entra/README.md).
- Pasirinktinai: [Nustatykite kitus MCP pagrindinius kompiuterius](../12-mcp-hosts/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Atsakomybės apribojimas**:
Šis dokumentas buvo išverstas naudojant dirbtinio intelekto vertimo paslaugą [Co-op Translator](https://github.com/Azure/co-op-translator). Nors siekiame tikslumo, prašome atkreipti dėmesį, kad automatiniai vertimai gali turėti klaidų ar netikslumų. Originalus dokumentas jo gimtąja kalba laikomas autoritetingu šaltiniu. Svarbiai informacijai rekomenduojama naudoti profesionalų žmogiškąjį vertimą. Mes neatsakome už jokius nesusipratimus ar neteisingą interpretaciją, kilusią naudojantis šiuo vertimu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->