# Yksinkertainen todennus

Tämä oppitunti perustuu määritykseen [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Taso:** Keskitaso. **Arvioitu kesto:** 60–120 minuuttia, käyttöönottoa lukuun ottamatta.
**Edellytys:** [MCP:n tietoturva](../../02-Security/README.md) ja toimiva
paikallinen MCP-palvelin.

**Oppimispolku:** [Edellinen: MCP:n tietoturva](../../02-Security/README.md) |
[Seuraava: MCP:n OAuth](../../05-AdvancedTopics/mcp-oauth2-demo/README.md).

Tässä oppitunnissa esitellään tunnistetiedot ja tunnisteiden validointi ennen OAuth-oppituntia. Valtuutuspalvelin myöntää käyttöoikeustunnisteita; MCP-palvelin on resurssipalvelin, joka validoi ne ennen käyttöoikeuden myöntämistä. Python-esimerkki
edellyttää ulkoista myöntäjää. TypeScript-esimerkeissä käytetään paikallisia opetuskäyttöön tarkoitettuja
tunnistetietoja, eivätkä ne ole täydellinen OAuth-toteutus.
Paikalliset tunnistetiedot eivät ole täydellinen OAuth-toteutus.
Tämä oppitunti esittelee tunnistetiedot ja tunnisteiden validoinnin ennen OAuth-oppituntia.

## Mitä todennuksella tarkoitetaan?

Auth on lyhenne sanoista authentication (todennus) ja authorization (valtuutus). Ajatuksena on, että meidän täytyy tehdä kaksi asiaa:

- **Todennus** varmistaa kutsujan henkilöllisyys.
- **Valtuutus**, on prosessi, jossa selvitetään, pitäisikö käyttäjällä olla pääsy juuri niihin resursseihin, joita hän pyytää, esimerkiksi näihin tilauksiin tai tuotteisiin, tai saako hän vaikkapa lukea sisältöä mutta ei poistaa sitä.

## Tunnistetiedot: miten kerromme järjestelmälle, keitä olemme

Asiakas esittää palvelimelle tunnistetiedon. Esimerkkejä ovat salasana, API-
avain tai käyttöoikeustunniste. API-avain tai haltijatunniste ei välttämättä yksilöi
tiettyä henkilöä.

Tämä tarkoittaa tunnistetiedon lähettämistä esimerkiksi otsakkeessa nimeltä "Authorization":

```http
Authorization: Bearer secret123
```

Tässä näytetään haltijatunniste yksinkertaistetussa esimerkissä, ei HTTP Basic -todennusta. Basic käyttää erilaista otsakemuotoa, `Authorization: Basic <base64(username:password)>`. Älä koskaan kovakoodaa kumpaakaan salaista arvoa oikeaan sovellukseen. Kokonaiskulku toimii seuraavasti:

Käyttäjä pyytää asiakkaalta tietoja. Asiakas lähettää pyynnön ja
tunnistetietonsa palvelimelle. Palvelin joko palauttaa tiedot tai vastaa
401-virheellä, jos tunnistetieto ei kelpaa.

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

Todennuskerros tarkistaa tunnistetiedot ennen MCP-käsittelijän suorittamista.
Python- [harjoituksessa](#-2--implement-a-middleware-for-the-server) määritetään
SDK validoimaan myöntäjän toimittamat tunnisteet ja edellyttämään `Admin.Write` scope-laajuutta.
Siinä tarkistetaan myös, että pyyntö ilman tunnistetietoja saa vastaukseksi 401-haasteen.
TypeScript- [asiakasharjoitus](#-3--send-web-request-with-credential-via-header)
lähettää haltijatunnisteen paikalliselle opetuskäyttöön tarkoitetulle palvelimelle.

Pythonin Basic-esimerkki edellyttää sen sijaan laajuutta `mcp:read` ; pyydä tunniste, jossa on käytössäsi olevan palvelimen edellyttämä
scope-laajuus.

Palvelin hylkää puuttuvat tai virheelliset tunnistetiedot vastauksella 401. Kelvollisesta tunnistetiedosta
jolta puuttuu käyttöoikeus, voidaan palauttaa vastaus 403.

## Harjoitus: toteuta todennus

Sovelletaan nyt oppimaamme ja kokeillaan sen toteuttamista. Suunnitelma on seuraava:

Palvelin

- Luo verkkopalvelin ja MCP-instanssi.
- Toteuta palvelimelle väliohjelmisto.

Asiakas 

- Lähetä verkkopyyntö, jossa tunnistetieto kulkee otsakkeessa.

### -1- Luo verkkopalvelin ja MCP-instanssi

> [!NOTE]
> TypeScript-esimerkeissä käytetään modulaarista SDK-versiota 2.4.0 sekä todennettuja,
> itsenäisiä `2026-07-28` pyyntöjä. Alustusvaihetta tai protokollan istuntotunnusta ei ole.
> Katso
> [MCP:ssä tapahtuneet muutokset: vuoden 2026-07-28 määritys](../../01-CoreConcepts/mcp-2026-07-28.md).

Ensimmäiseksi meidän on luotava verkkopalvelininstanssi ja MCP-palvelin.

**Python**

Luo MCP-palvelin Python SDK 2.3.0:n todennusrajapinnoilla
ja käynnistä sen tilaton HTTP-sovellus. Noudata
[Basic-esimerkin määritysohjeita](./code/basic/python/README.md) tai
[ratkaisun määritysohjeita](./solution/python/README.md) erillisessä ympäristössä.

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

Tässä koodissa me:

- Määritämme varmentajan, vaaditun laajuuden ja suojatun resurssin metatiedot.
- Rekisteröimme kello-työkalun ja käynnistämme palvelimen loopback-osoitteessa Host- ja Origin-tarkistuksin.

**TypeScript**

Tässä luomme MCP-palvelininstanssin.

```typescript
import { createMcpHandler, McpServer } from "@modelcontextprotocol/server";
import { toNodeHandler } from "@modelcontextprotocol/node";
```

Luo `createMcpHandler` avulla uusi palvelin jokaista pyyntöä varten. Todenna pyyntö ennen sen välittämistä eteenpäin `toNodeHandler`; älä tallenna istuntokuljetuksia:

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

Käsittelijä palvelee nykyaikaisia pyyntökohtaisia HTTP-pyyntöjä. Se ei alusta istuntoja eikä avaa erillisiä GET-virtoja.

Seuraavaksi validoi saapuva tunnistetieto ennen MCP-pyyntöjen käsittelyä.

### -2- Toteuta palvelimelle väliohjelmisto

Todennuskerros tarkistaa `Authorization` -otsakkeen ennen kuin pyyntö
voi luetella työkaluja, lukea resurssin tai käyttää muuta MCP-ominaisuutta. Python SDK
tarjoaa tämän kerroksen; TypeScript-esimerkki suorittaa oman paikallisen tunnistetietotarkistuksensa.

**Python**

SDK tarjoaa todennuskerroksen. Kun palvelin on käynnissä, tarkista
pyyntö, josta puuttuu `Authorization` -otsake:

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

Lähetämme tässä 401 Unauthorized -viestin, koska asiakkaan todennus epäonnistuu.

Virheellisen tunnistetiedon pitäisi myös palauttaa 401 Unauthorized. Kelvollinen tunnistetieto
ilman tarvittavaa käyttöoikeutta voi saada vastauksen 403 Forbidden. Määritä SDK:n varmentaja:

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

Ratkaisun `JWTVerifier` toteutus validoi myöntäjän,
kohdeyleisön, allekirjoituksen, vanhenemisajan ja vaaditut väitteet myöntäjän JWKS-avainten avulla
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

Älä sisällytä tunnistetietoja lähdekoodiin. Määritä luotettu myöntäjä ja
sen avaimet luotetussa käyttöönottokokoonpanossa.

**TypeScript**

Edellä oleva Node HTTP -palvelin tarkistaa tunnistetiedot ennen pyyntöjen välittämistä eteenpäin.

Meidän täytyy:

- Käsitellä pyyntömuuttujaa ja tarkistaa välitetty tunnistetieto sen `Authorization` ominaisuudesta.
- Validoida tunnistetieto ja, jos se kelpaa, sallia pyynnön jatkuminen, jotta asiakkaan MCP-pyyntö voi tehdä sen, mitä sen kuuluukin (tehdä, esimerkiksi luetella työkaluja, lukea resurssi tai suorittaa muuta MCP-toimintoa).

Aseta ensin palvelimen puolella vaadittavaksi opetuskäyttöön tarkoitettu tunniste käynnistyksen yhteydessä:

```typescript
const token = process.env.MCP_TOKEN;
if (!token) throw new Error("Set MCP_TOKEN before starting the server");
```

Vertaa seuraavaksi pyynnön tunnistetietoa ja hylkää puuttuva tai virheellinen tunnistetieto:

```typescript
const supplied = Buffer.from(req.headers.authorization ?? "");
if (supplied.length !== expected.length || !timingSafeEqual(supplied, expected)) {
  res.writeHead(401, { "WWW-Authenticate": 'Bearer realm="local-mcp-lesson"' }).end("Unauthorized");
  return;
}
```

Virheellinen tunnistetieto palauttaa vastauksen 401. Kelvollinen tunnistetieto, jonka käyttöoikeus ei riitä toimintoon, palauttaa vastauksen 403.

Hyväksytty pyyntö siirtyy MCP-käsittelijälle:

```typescript
// Only authenticated requests reach this adapter.
await handler(req, res);
```

Olemme määrittäneet verkkopalvelimen käyttämään väliohjelmistoa, joka tarkistaa asiakkaan toivottavasti lähettämän tunnistetiedon. Entä itse asiakas?

### -3- Lähetä verkkopyyntö tunnistetiedolla otsakkeen kautta

Meidän on varmistettava, että asiakas välittää tunnistetiedon otsakkeessa. Koska käytämme tähän MCP-asiakasta, meidän täytyy selvittää, miten se tehdään.

**Python**

Asiakkaan on välitettävä tunnistetiedon sisältävä otsake esimerkiksi näin:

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

Huomaa, miten asetamme HTTP-asiakkaan `headers` ominaisuuden näin `headers={"Authorization": f"Bearer {token}"}`. Python SDK 2.x:ssä otsakkeet, aikakatkaisut ja todennus määritetään `httpx2.AsyncClient` oliossa, jonka välität kohteelle `streamable_http_client`.

**TypeScript**

Tämän voi ratkaista kahdessa vaiheessa:

1. Täytä asetusolio tunnistetiedollamme.
2. Välitä asetusolio kuljetukselle.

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

Yllä näet, miten meidän täytyi luoda `options` olio ja sijoittaa otsakkeet sen `requestInit` ominaisuuteen.

TÄRKEÄÄ: Miten voimme tästä vielä parantaa toteutusta? Nykyisessä toteutuksessa on ongelmia. Ensinnäkin tunnistetiedon välittäminen näin on melko riskialtista, ellei käytössä ole vähintään HTTPS. Silloinkin tunnistetieto voidaan varastaa, joten tarvitset järjestelmän, jossa voit helposti mitätöidä tunnisteen ja tehdä lisätarkistuksia, kuten selvittää, mistä päin maailmaa pyyntö tulee ja tuleeko niitä liian usein (bottimaisen toiminnan tapaan), lyhyesti sanottuna huomioon otettavia asioita on paljon. 

Tämä paikallinen esimerkki on oppimisen lähtökohta, ei tuotantokäyttöön soveltuva
todennussuunnitelma. Seuraavaksi tutustu JSON Web Token -tunnisteen (JWT) muotoon ja
tunnistepohjaisen suunnitelman edellyttämiin lisätarkistuksiin.

## JSON Web Token -tunnisteet (JWT)

JWT sisältää väitteitä, ja se allekirjoitetaan usein, jotta vastaanottaja voi tarkistaa sen
eheyden. Pelkkä JWT ei todenna kutsujaa eikä takaa turvallista
valtuutusta:

- **Validoi ennen käyttöä.** Tarkista allekirjoitus, sallittu algoritmi, myöntäjä,
  kohdeyleisö, vanhenemisaika ja muut käytäntösi edellyttämät väitteet. Tunnisteen purkaminen
  ei ole validointia.
- **Rajoita käyttöoikeuksia.** Tarkista laajuudet tai roolit jokaisen toiminnon yhteydessä. Väitteet eivät
  automaattisesti valvo käyttöoikeuksia, eikä allekirjoitettua sisältöä välttämättä
  ole salattu.
- **Suojaa tunnistetiedot.** Käytä HTTPS-yhteyttä loopback-osoitteen ulkopuolella, vältä tunnisteiden
  jakamista ja käytä sovellukseen sopivia lyhyitä voimassaoloaikoja.
- **Suunnittele mitätöinti.** Itsenäinen tunniste ei automaattisesti mahdollista
  mitätöintiä tai introspektiota. Ne edellyttävät identiteettijärjestelmän
  ja resurssipalvelimen tukea.

Identiteetintarjoajat voivat myöntää tunnisteita OAuth- ja OpenID Connect
-kulkujen osana. Tämä paikallinen harjoitus havainnollistaa tunnisteiden toimintaa, ei täydellistä OAuth-kulkua.

## JWT-validoinnin tarkastelu

Korkealla tasolla meidän on siis tehtävä seuraavat muutokset:

- **Opittava muodostamaan JWT-tunniste** ja valmistelemaan se lähetettäväksi asiakkaalta palvelimelle.
- **Validoitava JWT-tunniste**, ja jos se kelpaa, annettava asiakkaalle pääsy resursseihimme.
- **Tunnisteen turvallinen tallennus**. Miten tallennamme tunnisteen.
- **Suojaa reitit**. Meidän on suojattava reitit; tässä tapauksessa meidän täytyy suojata reitit ja tietyt MCP-ominaisuudet.
- **Huomioi tunnisteen uusiminen**. Tuotantokäytössä oleva identiteettijärjestelmä voi myöntää ja kierrättää
  päivitystunnisteita; tämä paikallinen harjoitus ei toteuta kyseistä kulkua.

### -1- Muodosta JWT-tunniste

Ensinnäkin JWT-tunnisteessa on seuraavat osat:

- **otsake**, käytetty algoritmi ja tunnisteen tyyppi.
- **hyötykuorma**, väitteet, kuten sub (käyttäjä tai entiteetti, jota tunniste edustaa. Todennuksessa tämä on yleensä käyttäjätunnus), exp (tunnisteen vanhenemisaika) role (rooli)
- **allekirjoitus**, allekirjoitettu salaisella arvolla tai yksityisellä avaimella.

Tätä varten meidän on muodostettava otsake ja hyötykuorma sekä luotava niiden pohjalta koodattu tunniste.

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

Yllä olevassa koodissa me:

- Allekirjoitimme tunnisteen RS256:lla ja luodulla RSA-yksityisellä avaimella.
- Lisäsimme myöntäjän, kohdeyleisön, aiheen, asiakastunnuksen, laajuuden, myöntämisajan ja vanhenemisajan
  väitteet, minkä jälkeen validoimme tunnisteen vastaavalla julkisella avaimella.

**TypeScript**

Tässä tarvitsemme joitakin riippuvuuksia, joiden avulla voimme muodostaa JWT-tunnisteen.
Noudata [TypeScript-ratkaisun opasta](./solution/typescript/README.md) määrityksessä. Sen generaattori korvaa
tulostamatta tunnistetta tai `.env.token` muuttamatta
-tiedostoa. Älä jaa tunnistetta tai lisää tiedostoa versionhallintaan. `.env`Älä jaa tunnistetta tai lisää tiedostoa versionhallintaan.
POSIX-järjestelmissä generaattori rajoittaa uudet ja olemassa olevat tunnistetiedostot
vain omistajan käytettäviksi ennen kirjoittamista. Windowsissa rajoita tiedoston ACL-käyttöoikeudet itse;
POSIX-tilabitit eivät suojaa Windowsin ACL-käyttöoikeuksia.

Riippuvuudet

```sh

npm install jsonwebtoken
npm install --save-dev @types/jsonwebtoken
```

Nyt kun olemme saaneet tämän valmiiksi, luodaan otsake ja hyötykuorma ja muodostetaan niiden avulla koodattu tunniste.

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

Tämä tunniste on:

Allekirjoitettu HS256:lla
Voimassa tunnin
Sisältää muun muassa väitteet sub, name, admin, iat ja exp.

### -2- Validoi tunniste

Meidän täytyy myös validoida tunniste. Tämä on tehtävä palvelimella, jotta voimme varmistaa, että asiakkaan lähettämä tunniste on todella kelvollinen. Meidän pitäisi tarkistaa monia asioita tunnisteen rakenteen ja kelvollisuuden tarkistamisesta lähtien. Kannattaa myös lisätä muita tarkistuksia, joilla varmistetaan esimerkiksi, että käyttäjä kuuluu järjestelmään.

Tunnisteen validoimiseksi meidän täytyy purkaa se, jotta voimme lukea sen ja aloittaa kelvollisuuden tarkistamisen:

**Python**

```python
# After defining demonstrate() from the JWT lab:
claims = demonstrate()
print(claims)
```

Funktio `demonstrate` varmistaa allekirjoituksen julkisella avaimella ja
tarkistaa määritetyt väitteet. Validointivirheet aiheuttavat poikkeuksen.

**TypeScript**

Tässä meidän täytyy kutsua `jwt.verify` saadaksemme tunnisteesta puretun version, jota voimme tutkia tarkemmin. Jos kutsu epäonnistuu, tunnisteen rakenne on virheellinen tai se ei ole enää kelvollinen. 

```typescript
const claims = verifyToken(token);
if (!claims) throw new Error("Invalid or expired token");
```

HUOMAUTUS: Kuten aiemmin mainittiin, meidän pitäisi tehdä lisätarkistuksia varmistaaksemme, että tämä tunniste viittaa järjestelmämme käyttäjään ja että käyttäjällä on väittämänsä oikeudet.

Seuraavaksi tarkastelemme roolipohjaista käyttöoikeuksien hallintaa, joka tunnetaan myös nimellä RBAC.

## Roolipohjaisen käyttöoikeuksien hallinnan lisääminen

Tarkoituksena on ilmaista, että eri rooleilla on eri käyttöoikeudet. Oletetaan esimerkiksi, että järjestelmänvalvoja voi tehdä mitä tahansa, tavallinen käyttäjä voi lukea ja/kirjoittaa ja vieras voi vain lukea. Mahdollisia käyttöoikeustasoja ovat siis esimerkiksi:

- Admin.Write 
- User.Read
- Guest.Read

Roolit ja OAuth-laajuudet eivät ole sama asia: identiteettijärjestelmä voi yhdistää roolit
laajuuksiin, mutta seuraavissa esimerkeissä tarkistetaan laajuuksia eikä toteuteta tällaista
yhdistämistä. Koko päätepisteeseen kohdistuva tarkistus koskee jokaista pyyntöä; yksityiskohtaisempi
valtuutus on toteutettava myös yksittäisille toiminnoille.

**Python**

Edellä kuvattu [varmentajan määritys](#-2--implement-a-middleware-for-the-server)
käyttää `required_scopes=["Admin.Write"]` koko päätepisteen kattavaa laajuutta. Muuta tätä
asetusta, jos haluat vaatia toisen laajuuden. Tämä ei ole työkalukohtainen käyttöoikeustarkistus.

Käynnistä palvelin paikallisesti Host- ja Origin-tarkistusten kanssa:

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

Tämä Node HTTP -käsittelijä tarkistaa tunnisteen ennen jokaisen pyynnön välittämistä eteenpäin.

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

Käsittelijä käyttää `verifyToken`, minkä jälkeen se tarkistaa pienen kovakoodatun opetus-
käyttäjäluettelon sekä `User.Read` käyttöoikeusalueen. Todellinen sovellus tarvitsee luotettavia identiteettitietoja
ja kullekin toiminnolle sopivia valtuutussääntöjä.

Asiakas lähettää luomansa JWT:n paikalliselle käsittelijälle:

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

Tarkista seuraavaksi tietyn MCP-työkalun käyttöoikeus.

### -3- Lisää RBAC MCP:hen

Valtuutuksen voi olla tarpeen vaihdella myös työkalun, resurssin tai kehotteen mukaan. Tämä
esimerkki tarkistaa tunnisteen käyttöoikeusalueen, ei suoraan roolia. Roolipohjainen järjestelmä
tarvitsee lisäksi luotettavan roolien ja käyttöoikeuksien välisen määrityksen. Python SDK tarjoaa
vahvistetun käyttöoikeustunnuksen työkalun käsittelijän käyttöön:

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

Yllä oleva TypeScript-käsittelijä tarkistaa `User.Read` koko päätepisteen käyttöoikeuden; se
ei toteuta työkalukohtaista valtuutusta. Lisää pyyntökohtainen tarkistus ennen
etuoikeuksia vaativien toimintojen suorittamista sen sijaan, että luottaisit yksin
kyseiseen päätepistetarkistukseen.

### Yhteenveto

Kokeile alla olevissa tehtävissä todennuksen ja käyttöoikeusalueiden tarkistuksia.

## Tehtävä 1: Rakenna MCP-palvelin ja -asiakasohjelma haltijatunnistetta käyttäen

Tässä hyödynnät oppimaasi tunnistetietojen lähettämisestä otsakkeissa.

## Ratkaisu 1

[Ratkaisu 1](./code/README.md)

## Tehtävä 2: Päivitä tehtävän 1 ratkaisu käyttämään JWT:tä

Käytä ensimmäisen tehtävän ratkaisua, mutta parannetaan sitä tällä kertaa. 

Korvaa paikallinen kiinteä haltijatunniste JWT-harjoituksella.

## Ratkaisu 2

[Ratkaisu 2](./solution/README.md)

## Haaste

Lisää työkalukohtaiset käyttöoikeusaluetarkistukset, kuten kohdassa ”Lisää RBAC MCP:hen”. Roolipohjaista
käyttöoikeuksien hallintaa varten määritä ja ota käyttöön myös luotettava roolien ja käyttöoikeuksien välinen määritys.

## Yhteenveto

Tässä oppitunnissa esitellään todennus, valtuutus, JSON Web Tokenit ((JWT:t)),
ja roolipohjainen käyttöoikeuksien hallinta ((RBAC)). Paikalliset esimerkit ovat opetusvälineitä,
eivätkä ne korvaa tuotantoympäristön identiteetin- ja valtuutuksenhallintaa.

Olemme luoneet vankan perustan mukautetuilla JWT-tunnuksilla, mutta skaalautuessamme siirrymme kohti standardeihin perustuvaa identiteettimallia. Entran tai Keycloakin kaltaisen IdP:n käyttöönotto antaa meille mahdollisuuden siirtää tunnisteiden myöntäminen, validointi ja elinkaaren hallinta luotetulle alustalle — näin voimme keskittyä sovelluslogiikkaan ja käyttökokemukseen.

Tätä varten meillä on tarjolla edistyneempi luku aiheesta [Entra](../../05-AdvancedTopics/mcp-security-entra/README.md)

## Testaa ymmärryksesi

1. Mitä eroa on todennuksella ja valtuutuksella?
2. Tarkoittaako tunnisteen hallussapito, että kutsuja saa käyttää kaikkia työkaluja?

Todennus selvittää kutsujan henkilöllisyyden. Valtuutus määrittää, mitä
kutsuja saa tehdä. Tarkista kunkin työkalun käyttöoikeudet; tunniste ei yksinään
anna pääsyä kaikkiin toimintoihin.

## Mitä seuraavaksi

- Seuraavaksi: [OAuth MCP:lle](../../05-AdvancedTopics/mcp-oauth2-demo/README.md),
  ja sen jälkeen [Microsoft Entran tietoturva](../../05-AdvancedTopics/mcp-security-entra/README.md).
- Valinnainen: [Määritä muita MCP-isäntiä](../12-mcp-hosts/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vastuuvapauslauseke**:
Tämä asiakirja on käännetty käyttämällä tekoälypohjaista käännöspalvelua [Co-op Translator](https://github.com/Azure/co-op-translator). Vaikka pyrimme tarkkuuteen, otathan huomioon, että automaattiset käännökset saattavat sisältää virheitä tai epätarkkuuksia. Alkuperäinen asiakirja sen alkuperäiskielellä on virallinen lähde. Tärkeissä asioissa suositellaan ammattimaista ihmiskäännöstä. Emme ole vastuussa tämän käännöksen käytöstä aiheutuvista väärinymmärryksistä tai tulkinnoista.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->