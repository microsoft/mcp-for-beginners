# Simpleng pagpapatotoo

Para sa araling ito, kailangan ang [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Antas:** Katamtaman. **Tinatayang oras:** 60–120 minuto, hindi kasama ang pag-setup.
**Kinakailangan:** [Seguridad ng MCP](../../02-Security/README.md) at isang gumaganang
lokal na MCP server.

**Pagkakasunod-sunod ng mga aralin:** [Nakaraan: Seguridad ng MCP](../../02-Security/README.md) |
[Susunod: OAuth para sa MCP](../../05-AdvancedTopics/mcp-oauth2-demo/README.md).

Ipinapakilala sa araling ito ang mga kredensyal at pagpapatunay ng token bago ang aralin tungkol sa OAuth. Nagbibigay ang isang authorization server ng mga access token; isang resource server ang MCP server na nagpapatunay sa mga ito bago magbigay ng access. Nangangailangan ang halimbawa sa Python ng panlabas na issuer. Gumagamit ang mga halimbawa sa TypeScript ng mga lokal na kredensyal para sa pagtuturo at hindi kumpletong implementasyon ng OAuth.
Nagbibigay ang isang authorization server ng mga access token; ang MCP server ay isang
resource server na nagpapatunay sa mga ito bago magbigay ng access. Nangangailangan ang halimbawa sa Python
ng panlabas na issuer. Gumagamit ang mga halimbawa sa TypeScript ng mga lokal na kredensyal para sa pagtuturo
at hindi kumpletong implementasyon ng OAuth.

## Ano ang ibig sabihin ng Auth?

Pinaikling tawag ang Auth para sa authentication at authorization. Dalawang bagay ang kailangan nating gawin:

- **Pagpapatunay ng pagkakakilanlan** ang nagtatatag sa pagkakakilanlan ng tumatawag.
- **Awtorisasyon**, ang proseso ng pagtukoy kung dapat magkaroon ng access ang isang user sa mga partikular na resource na hinihingi niya, halimbawa, sa mga order o produkto, o kung maaari niyang basahin ang nilalaman ngunit hindi ito burahin.

## Mga kredensyal: kung paano natin ipinapaalam sa system kung sino tayo

Nagpapakita ang isang client ng kredensyal sa isang server. Kabilang sa mga halimbawa ang password, API
key, o access token. Hindi kinakailangang tumukoy sa isang partikular na tao ang API key o bearer token.
ang isang partikular na tao.

Ipinapadala ito sa pamamagitan ng header na tinatawag na "Authorization", gaya nito:

```http
Authorization: Bearer secret123
```

Ipinapakita nito ang bearer credential sa isang payak na halimbawa, hindi ang HTTP Basic authentication. Iba ang anyo ng header na ginagamit ng Basic `Authorization: Basic <base64(username:password)>`Huwag kailanman mag-hardcode ng alinmang uri ng lihim sa isang totoong application. Ganito ang kabuuang daloy:

Humihingi ang user ng data sa client. Ipinapadala ng client ang kahilingan at ang
kredensyal nito sa server. Nagbabalik ang server ng data o tumutugon ito ng
401 kapag hindi wasto ang kredensyal.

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

Sinusuri ng isang authentication layer ang mga kredensyal bago tumakbo ang MCP handler.
Ang [pagsasanay sa Python](#-2--implement-a-middleware-for-the-server) ay nagko-configure sa
SDK upang patunayan ang mga token na ibinigay ng issuer at mangailangan ng `Admin.Write` scope.
Sinusuri rin nito kung nakatatanggap ng 401 challenge ang kahilingang walang kredensyal.
Ang [pagsasanay sa TypeScript client](#-3--send-web-request-with-credential-via-header)
ay nagpapadala ng bearer token sa lokal na server para sa pagtuturo.

Nangangailangan ang basic sample sa Python ng `mcp:read` sa halip; humiling ng token na may
scope na hinihingi ng server na pinapatakbo mo.

Tinatanggihan ng server ang mga nawawala o di-wastong kredensyal sa pamamagitan ng 401. Maaaring makatanggap ng 403 ang wastong kredensyal
na walang kinakailangang pahintulot.

## Pagsasanay: Magpatupad ng authentication

Gamitin natin ang ating kaalaman at subukan itong ipatupad. Narito ang plano:

Server

- Gumawa ng web server at MCP instance.
- Magpatupad ng middleware para sa server.

Client 

- Magpadala ng web request na may kredensyal sa pamamagitan ng header.

### -1- Gumawa ng web server at MCP instance

> [!NOTE]
> Gumagamit ang mga halimbawa sa TypeScript ng modular SDK 2.4.0 na may mga
> self-contained `2026-07-28` kahilingan. Walang initialization handshake
> o protocol session ID. Tingnan ang
> [Mga Pagbabago sa MCP: Ang Specification ng 2026-07-28](../../01-CoreConcepts/mcp-2026-07-28.md).

Sa unang hakbang, kailangan nating gumawa ng web server instance at MCP Server.

**Python**

Gumawa ng MCP server gamit ang mga authentication interface ng Python SDK 2.3.0
at patakbuhin ang stateless HTTP app nito. Sundin ang
[pag-setup ng basic sample](./code/basic/python/README.md) o ang
[pag-setup ng solusyon](./solution/python/README.md) sa hiwalay na environment.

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

Sa code na ito, ginagawa natin ang sumusunod:

- I-configure ang verifier, kinakailangang scope, at metadata ng protected resource.
- Magrehistro ng clock tool at patakbuhin ang server sa loopback na may mga pagsusuri sa Host at Origin.

**TypeScript**

Dito tayo gagawa ng MCP Server instance.

```typescript
import { createMcpHandler, McpServer } from "@modelcontextprotocol/server";
import { toNodeHandler } from "@modelcontextprotocol/node";
```

Gamitin ang `createMcpHandler` upang gumawa ng bagong server para sa bawat kahilingan. Mag-authenticate bago magpasa sa `toNodeHandler`; huwag mag-imbak ng mga session transport:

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

Naghahatid ang handler ng modernong HTTP para sa bawat kahilingan. Hindi ito nag-i-initialize ng mga session o nagbubukas ng mga standalone na GET stream.

Susunod, patunayan ang papasok na kredensyal bago pangasiwaan ang mga kahilingan sa MCP.

### -2- Magpatupad ng middleware para sa server

Sinusuri ng authentication layer ang `Authorization` header bago makapag
list ng mga tool, makabasa ng resource, o tumawag ng iba pang feature ng MCP. Ibinibigay ng Python SDK
ang layer na ito; nagsasagawa ang halimbawa sa TypeScript ng sarili nitong lokal na pagsusuri ng token.

**Python**

Ibinibigay ng SDK ang authentication layer. Habang tumatakbo ang server, subukan ang isang
kahilingang walang `Authorization` header:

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

Nagpapadala tayo rito ng 401 unauthorized na mensahe dahil hindi pumasa sa authentication ang client.

Dapat ding magbalik ng 401 Unauthorized ang di-wastong kredensyal. Maaaring makatanggap ng 403 Forbidden ang wastong kredensyal
na walang pahintulot. I-configure ang SDK verifier:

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

Ang `JWTVerifier` implementasyon sa solusyon ay nagpapatunay sa issuer,
audience, signature, expiry, at mga kinakailangang claim gamit ang JWKS ng issuer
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

Huwag isama ang mga kredensyal sa source code; i-configure ang pinagkakatiwalaang issuer at
mga key nito sa pamamagitan ng pinagkakatiwalaang configuration ng deployment.

**TypeScript**

Sinusuri ng Node HTTP server sa itaas ang mga kredensyal bago ipasa ang mga kahilingan.

Kailangan nating gawin ang sumusunod:

- Gamitin ang request variable upang suriin ang ipinasa na kredensyal sa `Authorization` property.
- Patunayan ang kredensyal; kung wasto, ipagpatuloy ang kahilingan at hayaang gawin ng MCP request ng client ang dapat nitong gawin (hal., maglista ng mga tool, magbasa ng resource, o gumawa ng iba pang may kaugnayan sa MCP).

Una, mangailangan ng teaching token sa panig ng server sa pagsisimula:

```typescript
const token = process.env.MCP_TOKEN;
if (!token) throw new Error("Set MCP_TOKEN before starting the server");
```

Susunod, ihambing ang kredensyal ng kahilingan at tanggihan ito kung nawawala o di-wasto:

```typescript
const supplied = Buffer.from(req.headers.authorization ?? "");
if (supplied.length !== expected.length || !timingSafeEqual(supplied, expected)) {
  res.writeHead(401, { "WWW-Authenticate": 'Bearer realm="local-mcp-lesson"' }).end("Unauthorized");
  return;
}
```

Nagbabalik ng 401 ang di-wastong kredensyal. Nagbabalik ng 403 ang wastong kredensyal na walang sapat na pahintulot para sa isang operasyon.

Magpapatuloy sa MCP handler ang tinanggap na kahilingan:

```typescript
// Only authenticated requests reach this adapter.
await handler(req, res);
```

Na-set up na natin ang web server upang tumanggap ng middleware na susuri sa kredensyal na inaasahan nating ipinapadala ng client. Kumusta naman ang mismong client?

### -3- Magpadala ng web request na may kredensyal sa pamamagitan ng header

Kailangan nating tiyaking ipinapasa ng client ang kredensyal sa header. Dahil gagamit tayo ng MCP client para rito, kailangan nating alamin kung paano ito ginagawa.

**Python**

Para sa client, kailangan nating magpasa ng header na may kredensyal natin, gaya nito:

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

Pansinin kung paano natin inilalagay ang `headers` property ng HTTP client, gaya nito `headers={"Authorization": f"Bearer {token}"}`Sa Python SDK 2.x, kino-configure ang mga header, timeout, at authentication sa `httpx2.AsyncClient` na ipinapasa mo sa `streamable_http_client`.

**TypeScript**

Malulutas natin ito sa dalawang hakbang:

1. Punan ng kredensyal natin ang isang configuration object.
2. Ipasa ang configuration object sa transport.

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

Dito makikita sa itaas kung paano tayo gumawa ng `options` object at inilagay ang mga header natin sa ilalim ng `requestInit` property.

MAHALAGA: Paano pa natin ito mapapahusay? May ilang problema ang kasalukuyang implementasyon. Una, medyo mapanganib ang ganitong pagpapasa ng kredensyal maliban kung gumagamit ka man lang ng HTTPS. Kahit ganoon, maaari pa ring manakaw ang kredensyal kaya kailangan mo ng sistemang madaling magpawalang-bisa ng token at magdagdag ng mga karagdagang pagsusuri, gaya ng kung saang bahagi ng mundo nanggagaling ang kahilingan at kung napakadalas ba nitong ginagawa (asal na parang bot)sa madaling salita, marami pang dapat isaalang-alang. 

Panimula lamang sa pag-aaral ang lokal na halimbawang ito, hindi isang disenyo ng
authentication na handa para sa produksyon. Susunod, pag-aralan ang format na JSON Web Token (JWT) at ang
mga karagdagang pagsusuring kailangan sa disenyong gumagamit ng token.

## JSON Web Token, JWT

Naglalaman ang JWT ng mga claim at madalas itong nilalagdaan upang masuri ng tumatanggap ang
integridad nito. Hindi sapat ang JWT lamang upang patunayan ang pagkakakilanlan ng tumatawag o maggarantiya ng ligtas na
awtorisasyon:

- **Patunayan bago gamitin.** Suriin ang signature, pinapayagang algorithm, issuer,
  audience, expiry, at iba pang claim na hinihingi ng iyong patakaran. Hindi pagpapatunay ang pag-decode ng token.
  ang pag-decode ng token ay hindi pagpapatunay.
- **Limitahan ang access.** Suriin ang mga scope o role para sa bawat operasyon. Hindi
  awtomatikong ipinapatupad ng mga claim ang mga pahintulot, at hindi nangangahulugang
  naka-encrypt ang nilagdaang payload.
- **Protektahan ang mga kredensyal.** Gumamit ng HTTPS sa labas ng lokal na loopback, iwasang magbahagi ng
  mga token, at gumamit ng maikling tagal na angkop sa application.
- **Magplano para sa pagpapawalang-bisa.** Hindi awtomatikong nagbibigay ng pagpapawalang-bisa o introspection ang
  isang self-contained na token. Kailangan dito ang suporta ng identity system
  at resource server.

Maaaring magbigay ng mga token ang mga identity provider bilang bahagi ng mga daloy ng OAuth at OpenID Connect.
Ipinapakita ng lokal na pagsasanay na ito ang mekanismo ng token, hindi ang kumpletong daloy ng OAuth.

## Pag-aralan ang pagpapatunay ng JWT

Sa mataas na antas, kailangan nating gawin ang mga sumusunod na pagbabago:

- **Matutong bumuo ng JWT token** at ihanda itong ipadala mula sa client papunta sa server.
- **Patunayan ang JWT token**, at kung wasto ito, bigyan ng access ang client sa mga resource natin.
- **Ligtas na pag-iimbak ng token**. Kung paano natin iniimbak ang token na ito.
- **Protektahan ang mga ruta**. Kailangan nating protektahan ang mga ruta; sa kasong ito, kailangan nating protektahan ang mga ruta at partikular na feature ng MCP.
- **Isaalang-alang ang pag-renew ng token**. Maaaring magbigay at magpalit ng mga refresh token ang isang identity system na handa para sa produksyon;
  hindi ipinapatupad ng lokal na pagsasanay na ito ang daloy na iyon.

### -1- Bumuo ng JWT token

Una sa lahat, binubuo ang JWT token ng mga sumusunod na bahagi:

- **header**, ginamit na algorithm at uri ng token.
- **payload**, mga claim, gaya ng sub (ang user o entity na kinakatawan ng token. Sa sitwasyon ng authentication, karaniwan itong userid), exp (kung kailan ito mag-e-expire) role (ang role)
- **signature**, nilagdaan gamit ang isang lihim o pribadong key.

Para rito, kailangan nating buuin ang header, payload, at naka-encode na token.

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

Sa code sa itaas, ginawa natin ang mga sumusunod:

- Nilagdaan ang isang token gamit ang RS256 at nabuong RSA private key.
- Idinagdag ang issuer, audience, subject, client ID, scope, oras ng pag-isyu, at mga claim ng
  expiry, saka pinatunayan ang token gamit ang katumbas na public key.

**TypeScript**

Kailangan natin dito ng ilang dependency na tutulong sa pagbuo ng JWT token.
Sundin ang [gabay sa solusyon para sa TypeScript](./solution/typescript/README.md) para sa
pag-setup. Pinapalitan ng generator nito ang `.env.token` nang hindi inililimbag ang token o
binabago ang `.env`. Huwag ibahagi ang token o i-commit ang file.
Sa mga POSIX system, nililimitahan ng generator ang access sa mga bago at umiiral na token file para sa may-ari lamang
bago ito magsulat. Sa Windows, ikaw mismo ang magtakda ng limitasyon sa ACL ng file;
hindi nagbibigay ng proteksiyon ng Windows ACL ang mga POSIX mode bit.

Mga dependency

```sh

npm install jsonwebtoken
npm install --save-dev @types/jsonwebtoken
```

Ngayong naihanda na natin ito, gawin natin ang header at payload, at buuin mula rito ang naka-encode na token.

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

Ang token na ito ay:

Nilagdaan gamit ang HS256
May bisa nang 1 oras
May mga claim gaya ng sub, name, admin, iat, at exp.

### -2- Patunayan ang token

Kailangan din nating magpatunay ng token. Dapat itong gawin sa server upang matiyak na wasto talaga ang ipinapadala sa atin ng client. Maraming pagsusuring dapat gawin, mula sa pagpapatunay ng estruktura nito hanggang sa pagsusuri ng bisa nito. Hinihikayat ka ring magdagdag ng iba pang pagsusuri upang malaman kung nasa system mo ang user at marami pang iba.

Para mapatunayan ang token, kailangan natin itong i-decode upang mabasa ito at masimulan ang pagsusuri sa bisa nito:

**Python**

```python
# After defining demonstrate() from the JWT lab:
claims = demonstrate()
print(claims)
```

Ang `demonstrate` function ay nagpapatunay sa signature gamit ang public key at
sinusuri ang mga naka-configure na claim. Nagdudulot ng exception ang mga pagkabigo sa pagpapatunay.

**TypeScript**

Dito, kailangan nating tawagin ang `jwt.verify` upang makakuha ng decoded na bersyon ng token na maaari pa nating suriin. Kapag pumalya ang tawag na ito, mali ang estruktura ng token o hindi na ito wasto. 

```typescript
const claims = verifyToken(token);
if (!claims) throw new Error("Invalid or expired token");
```

PAALALA: gaya ng nabanggit kanina, dapat tayong magsagawa ng mga karagdagang pagsusuri upang matiyak na tumutukoy ang token na ito sa isang user sa system natin at tiyaking taglay ng user ang mga karapatang inaangkin nito.

Susunod, talakayin natin ang role-based access control, na kilala rin bilang RBAC.

## Pagdaragdag ng role-based access control

Layunin nating ipahayag na may magkakaibang pahintulot ang magkakaibang role. Halimbawa, ipinapalagay nating magagawa ng admin ang lahat, makakabasa at/makakasulat ang karaniwang user, at makakabasa lamang ang guest. Narito ang ilang posibleng antas ng pahintulot:

- Admin.Write 
- User.Read
- Guest.Read

Magkaiba ang mga role at OAuth scope: maaaring imapa ng isang identity system ang mga role sa
mga scope, ngunit sinusuri ng mga sumusunod na halimbawa ang mga scope sa halip na ipatupad ang pagmamapang iyon. Nalalapat ang pagsusuri sa buong endpoint
sa bawat kahilingan; dapat ding ipatupad ang mas masusing awtorisasyon
para sa bawat indibidwal na operasyon.

**Python**

Ang [naunang configuration ng verifier](#-2--implement-a-middleware-for-the-server)
ay gumagamit ng `required_scopes=["Admin.Write"]` para sa buong endpoint. Baguhin ang setting na ito
upang mangailangan ng ibang scope. Hindi ito pagsusuri ng pahintulot kada tool.

Patakbuhin nang lokal ang server gamit ang pagpapatunay sa Host at Origin:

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

Sinusuri ng Node HTTP handler na ito ang token bago ipasa ang bawat kahilingan.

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

Ginagamit ng handler ang `verifyToken`, saka sinusuri ang isang maliit na naka-hardcode na listahan ng mga pang-user sa pagtuturo
na listahan at ang `User.Read` saklaw. Kailangan ng isang totoong application ng mapagkakatiwalaang datos ng pagkakakilanlan
at mga tuntunin sa awtorisasyong naaangkop sa bawat operasyon.

Ipinapadala ng kliyente ang nabuong JWT nito sa lokal na handler:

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

Susunod, suriin ang awtorisasyon para sa isang partikular na MCP tool.

### -3- Magdagdag ng RBAC sa MCP

Maaaring kailangan ding mag-iba ang awtorisasyon batay sa tool, resource, o prompt. Sinusuri ng
halimbawang ito ang saklaw ng token, hindi ang role mismo. Kakailanganin din ng isang sistemang nakabatay sa role
ng mapagkakatiwalaang pagmamapa mula sa mga role patungo sa mga pahintulot. Ginagawang
available ng Python SDK ang beripikadong access token sa isang tool handler:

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

Sinusuri ng TypeScript handler sa itaas ang `User.Read` para sa buong endpoint; hindi nito
ipinatutupad ang awtorisasyon kada tool. Magdagdag ng pagsusuring partikular sa kahilingan bago
magsagawa ng anumang operasyong nangangailangan ng pribilehiyo, sa halip na umasa lamang sa pagsusuri ng
endpoint na iyon.

### Bilang pagbubuod

Subukang ilapat ang mga pagsusuri sa authentication at saklaw sa mga takdang-aralin sa ibaba.

## Takdang-aralin 1: Bumuo ng MCP server at client gamit ang kredensyal na bearer

Dito mo gagamitin ang natutuhan mo tungkol sa pagpapadala ng mga kredensyal sa pamamagitan ng mga header.

## Solusyon 1

[Solusyon 1](./code/README.md)

## Takdang-aralin 2: I-upgrade ang solusyon mula sa Takdang-aralin 1 para gumamit ng JWT

Gamitin ang unang solusyon, pero sa pagkakataong ito, pagandahin pa natin ito. 

Palitan ang lokal at nakapirming kredensyal na bearer ng pagsasanay tungkol sa JWT.

## Solusyon 2

[Solusyon 2](./solution/README.md)

## Hamon

Magdagdag ng mga pagsusuri sa saklaw kada tool gaya ng mga nasa “Magdagdag ng RBAC sa MCP”. Para sa kontrol sa
pag-access na nakabatay sa role, tukuyin at ipatupad din ang isang mapagkakatiwalaang pagmamapa mula sa mga role patungo sa mga pahintulot.

## Buod

Ipinapakilala ng araling ito ang authentication, authorization, JSON Web Tokens ((JWT)),
at kontrol sa pag-access na nakabatay sa role ((RBAC)). Mga pantulong lamang sa pagtuturo ang mga lokal na halimbawa,
at hindi kapalit ng mga kontrol sa pagkakakilanlan at awtorisasyon para sa produksyon.

Nakabuo na tayo ng matibay na pundasyon gamit ang mga custom na JWT, ngunit habang lumalawak ang saklaw natin, lumilipat tayo sa isang modelo ng pagkakakilanlan na nakabatay sa mga pamantayan. Sa paggamit ng isang IdP gaya ng Entra o Keycloak, maipagkakatiwala natin sa isang pinagkakatiwalaang platform ang pag-isyu, pagpapatunay, at pamamahala sa lifecycle ng mga token — kaya makapagtutuon tayo sa lohika ng app at karanasan ng user.

Para rito, mayroon tayong mas [mas malalim na kabanata tungkol sa Entra](../../05-AdvancedTopics/mcp-security-entra/README.md)

## Suriin ang iyong pagkaunawa

1. Ano ang pagkakaiba ng authentication at authorization?
2. Nangangahulugan ba ang pagkakaroon ng token na maaaring tawagin ng caller ang bawat tool?

Tinutukoy ng authentication kung sino ang caller. Tinutukoy naman ng authorization kung ano ang
maaaring gawin ng caller na iyon. Suriin ang awtorisasyon para sa bawat tool; hindi
nagbibigay ng access sa bawat operasyon ang token lamang.

## Ano ang susunod

- Susunod: [OAuth para sa MCP](../../05-AdvancedTopics/mcp-oauth2-demo/README.md),
  na susundan ng [Seguridad ng Microsoft Entra](../../05-AdvancedTopics/mcp-security-entra/README.md).
- Opsyonal: [Mag-set up ng iba pang MCP host](../12-mcp-hosts/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Pagtatanggi**:
Ang dokumentong ito ay isinalin gamit ang serbisyo ng AI translation na [Co-op Translator](https://github.com/Azure/co-op-translator). Bagama't nagsusumikap kami para sa katumpakan, pakatandaan na ang awtomatikong pagsasalin ay maaaring maglaman ng mga pagkakamali o hindi pagkakatugma. Ang orihinal na dokumento sa orihinal nitong wika ang dapat ituring na pangunahing sanggunian. Para sa mahahalagang impormasyon, inirerekomenda ang propesyonal na pagsasalin ng tao. Hindi kami mananagot sa anumang maling pagkakaintindi o maling interpretasyon na nagmula sa paggamit ng pagsasaling ito.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->