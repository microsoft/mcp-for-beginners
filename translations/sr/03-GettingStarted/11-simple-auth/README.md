# Једноставна аутентификација

Ова лекција је усмерена на [спецификацију MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Ниво:** Средњи. **Процењено време:** 60–120 минута, не рачунајући подешавање.
**Предуслов:** [Безбедност MCP-а](../../02-Security/README.md) и исправан
локални MCP сервер.

**Путања:** [Претходно: Безбедност MCP-а](../../02-Security/README.md) |
[Следеће: OAuth за MCP](../../05-AdvancedTopics/mcp-oauth2-demo/README.md).

Ова лекција представља акредитиве и проверу токена пре лекције о
OAuth-у. Сервер за ауторизацију издаје приступне токене; MCP сервер је
сервер ресурса који их проверава пре него што одобри приступ. Пример у Python-у
захтева спољног издаваоца. Примери у TypeScript-у користе локалне наставне
акредитиве и нису потпуна OAuth имплементација.

## Шта подразумевамо под аутентификацијом?

„Auth“ је скраћеница за аутентификацију и ауторизацију. Идеја је да треба да урадимо две ствари:

- **Аутентификација** утврђује идентитет позиваоца.
- **Ауторизација**, је поступак утврђивања да ли корисник треба да има приступ конкретним ресурсима које тражи, на пример овим поруџбинама или производима, или да ли сме да чита садржај, али не и да га брише.

## Акредитиви: како систему кажемо ко смо

Клијент представља акредитив серверу. Примери су лозинка, API
кључ или приступни токен. API кључ или bearer токен не мора нужно да идентификује
одређену особу.

То подразумева слање путем заглавља под називом „Authorization“, овако:

```http
Authorization: Bearer secret123
```

Ово приказује bearer акредитив у примеру-играчки, а не HTTP Basic аутентификацију. Basic користи другачији облик заглавља, `Authorization: Basic <base64(username:password)>`. Никада немојте уграђивати ниједну врсту тајне у код стварне апликације. Укупан ток затим функционише на следећи начин:

Корисник тражи податке од клијента. Клијент шаље захтев и свој
акредитив серверу. Сервер или враћа податке или одговара кодом
401 ако акредитив није важећи.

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

Слој за аутентификацију проверава акредитиве пре него што се покрене MCP руковалац захтевима.
Вежба за [Python](#-2--implement-a-middleware-for-the-server) конфигурише
SDK тако да проверава токене које обезбеђује издавалац и захтева `Admin.Write` област приступа.
Такође проверава да ли захтев без акредитива добија изазов 401.
Вежба за клијента у [TypeScript-у](#-3--send-web-request-with-credential-via-header)
шаље bearer токен локалном наставном серверу.

Основни Python пример уместо тога захтева `mcp:read` ; затражите токен са
облашћу приступа коју захтева сервер који покрећете.

Сервер одбија недостајуће или неважеће акредитиве кодом 401. Важећи акредитив
без потребне дозволе може добити одговор 403.

## Вежба: Имплементација аутентификације

Хајде да применимо оно што знамо. Ево плана:

Сервер

- Направите веб сервер и MCP инстанцу.
- Имплементирајте посреднички софтвер за сервер.

Клијент 

- Пошаљите веб захтев са акредитивом у заглављу.

### -1- Направите веб сервер и MCP инстанцу

> [!NOTE]
> Примери у TypeScript-у користе модуларни SDK 2.4.0 са аутентификованим,
> самосталним `2026-07-28` захтевима. Нема почетног руковања
> нити ID-ја сесије протокола. Погледајте
> [Шта је промењено у MCP-у: спецификација од 2026-07-28](../../01-CoreConcepts/mcp-2026-07-28.md).

У првом кораку треба да направимо инстанцу веб сервера и MCP сервера.

**Python**

Направите MCP сервер помоћу интерфејса за аутентификацију Python SDK-а 2.3.0
и покрените његову HTTP апликацију без стања. Пратите упутства за
[подешавање основног примера](./code/basic/python/README.md) или
[подешавање решења](./solution/python/README.md) у засебном окружењу.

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

У овом коду:

- Конфигуришемо проверивач, обавезну област приступа и метаподатке заштићеног ресурса.
- Региструјемо алатку за време и покрећемо сервер на loopback адреси, уз проверу Host и Origin заглавља.

**TypeScript**

Овде правимо MCP Server инстанцу.

```typescript
import { createMcpHandler, McpServer } from "@modelcontextprotocol/server";
import { toNodeHandler } from "@modelcontextprotocol/node";
```

Користите `createMcpHandler` да бисте направили нови сервер за сваки захтев. Аутентификујте пре прослеђивања ка `toNodeHandler`; немојте чувати преносе сесије:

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

Руковалац обрађује савремени HTTP по захтеву. Не покреће сесије нити отвара самосталне GET токове.

Затим проверите долазни акредитив пре обраде MCP захтева.

### -2- Имплементирајте посреднички софтвер за сервер

Слој за аутентификацију проверава заглавље `Authorization` пре него што захтев може
да излиста алатке, прочита ресурс или позове неку другу MCP функцију. Python SDK
обезбеђује овај слој; пример у TypeScript-у самостално проверава локални токен.

**Python**

SDK обезбеђује слој за аутентификацију. Док је сервер покренут, проверите
захтев у ком недостаје заглавље `Authorization` :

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

Овде шаљемо поруку 401 Unauthorized јер клијент није успео да се аутентификује.

Неважећи акредитив такође треба да врати 401 Unauthorized. Важећи акредитив
без дозволе може добити 403 Forbidden. Конфигуришите SDK проверивач:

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

Имплементација `JWTVerifier` у решењу проверава издаваоца,
публику, потпис, рок важења и обавезне тврдње помоћу JWKS-а издаваоца
((скуп JSON веб кључева)):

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

Не стављајте акредитиве у изворни код; конфигуришите поузданог издаваоца и
његове кључеве путем поуздане конфигурације за примену.

**TypeScript**

Горњи Node HTTP сервер проверава акредитиве пре прослеђивања захтева.

Треба да:

- Обрадите променљиву захтева да бисте проверили прослеђени акредитив у `Authorization` својству.
- Проверите акредитив и, ако је важећи, наставите обраду и омогућите MCP захтеву клијента да уради оно што треба (нпр. да излиста алатке, прочита ресурс или обави било шта друго у вези са MCP-ом).

Најпре при покретању захтевајте наставни токен на страни сервера:

```typescript
const token = process.env.MCP_TOKEN;
if (!token) throw new Error("Set MCP_TOKEN before starting the server");
```

Затим упоредите акредитив захтева и одбијте захтев ако акредитив недостаје или није важећи:

```typescript
const supplied = Buffer.from(req.headers.authorization ?? "");
if (supplied.length !== expected.length || !timingSafeEqual(supplied, expected)) {
  res.writeHead(401, { "WWW-Authenticate": 'Bearer realm="local-mcp-lesson"' }).end("Unauthorized");
  return;
}
```

Неважећи акредитив враћа 401. Важећи акредитив са недовољним дозволама за операцију враћа 403.

Прихваћени захтев наставља до MCP руковаоца:

```typescript
// Only authenticated requests reach this adapter.
await handler(req, res);
```

Подесили смо веб сервер тако да прихвата посреднички софтвер који проверава акредитив који нам клијент, надамо се, шаље. А шта је са самим клијентом?

### -3- Пошаљите веб захтев са акредитивом у заглављу

Треба да се уверимо да клијент прослеђује акредитив у заглављу. Пошто ћемо за то користити MCP клијента, треба да сазнамо како се то ради.

**Python**

Клијенту треба да проследимо заглавље са акредитивом, овако:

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

Обратите пажњу на то како попуњавамо `headers` својство HTTP клијента, овако `headers={"Authorization": f"Bearer {token}"}`. У Python SDK-у 2.x, заглавља, временска ограничења и аутентификација конфигуришу се на `httpx2.AsyncClient` објекту који прослеђујете функцији `streamable_http_client`.

**TypeScript**

Ово можемо да решимо у два корака:

1. Попуните конфигурациони објекат нашим акредитивом.
2. Проследите конфигурациони објекат преносу.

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

Овде видите како смо претходно морали да направимо објекат `options` и поставимо заглавља у оквиру својства `requestInit` .

ВАЖНО: Како ово даље унапредимо? Тренутна имплементација има неколико проблема. Прво, прослеђивање акредитива на овај начин је прилично ризично ако немате барем HTTPS. Чак и тада, акредитив може бити украден, па вам је потребан систем у ком можете лако да опозовете токен и додате додатне провере, као што су одакле у свету долази захтев и да ли се захтеви шаљу пречесто (понашање налик боту), укратко, треба размотрити читав низ ствари. 

Овај локални пример је почетна тачка за учење, а не производни нацрт
аутентификације. Затим истражите формат JSON веб токена ((JWT)) и
додатне провере које захтева дизајн заснован на токенима.

## JSON веб токени (JWT)

JWT садржи тврдње и често је потписан како би прималац могао да провери његов
интегритет. Сам JWT не аутентификује позиваоца нити гарантује безбедну
ауторизацију:

- **Проверите пре употребе.** Проверите потпис, дозвољени алгоритам, издаваоца,
  публику, рок важења и све друге тврдње које захтева ваша политика. Декодирање токена
  није исто што и провера.
- **Ограничите приступ.** Проверите области приступа или улоге за сваку операцију. Тврдње не
  спроводе дозволе аутоматски, а потписани садржај није нужно
  шифрован.
- **Заштитите акредитиве.** Користите HTTPS ван локалне loopback везе, немојте делити
  токене и користите кратке рокове важења примерене апликацији.
- **Планирајте опозив.** Самостални токен не омогућава аутоматски
  опозив нити интроспекцију. За то је потребна подршка система идентитета
  и сервера ресурса.

Провајдери идентитета могу да издају токене у оквиру OAuth и OpenID Connect
токова. Ова локална вежба приказује механизме токена, а не потпун OAuth ток.

## Истраживање провере JWT-а

Дакле, на најопштијем нивоу треба да:

- **Научимо да направимо JWT токен** и припремимо га за слање од клијента серверу.
- **Проверимо JWT токен**, и, ако је важећи, омогућимо клијенту приступ нашим ресурсима.
- **Безбедно чување токена**. Како чувамо овај токен.
- **Заштита рута**. Треба да заштитимо руте; у нашем случају треба да заштитимо руте и одређене MCP функције.
- **Размотрите обнављање токена**. Производни систем идентитета може да издаје и ротира
  токене за освежавање; ова локална вежба не имплементира тај ток.

### -1- Направите JWT токен

За почетак, JWT токен има следеће делове:

- **заглавље**, коришћени алгоритам и тип токена.
- **садржај**, тврдње, као што је sub (корисник или ентитет који токен представља. У сценарију аутентификације то је обично ID корисника), exp (време истека) role (улога)
- **потпис**, потписан тајним или приватним кључем.

За ово треба да направимо заглавље и садржај, а затим кодирани токен.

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

У горњем коду смо:

- Потписали токен помоћу RS256 и генерисаног приватног RSA кључа.
- Додали тврдње за издаваоца, публику, предмет, ID клијента, област приступа, време издавања и рок важења
  и затим проверили токен одговарајућим јавним кључем.

**TypeScript**

Овде су нам потребне зависности које ће нам помоћи да направимо JWT токен.
Пратите [упутство за решење у TypeScript-у](./solution/typescript/README.md) за
подешавање. Његов генератор замењује `.env.token` без исписивања токена нити
мењања `.env`. Немојте делити токен нити предавати датотеку у систем за контролу верзија.
На POSIX системима, генератор ограничава приступ новим и постојећим датотекама токена само на власника
пре уписивања. На Windows-у сами ограничите ACL датотеке;
POSIX битови режима не обезбеђују заштиту Windows ACL-ом.

Зависности

```sh

npm install jsonwebtoken
npm install --save-dev @types/jsonwebtoken
```

Сада када смо то подесили, направимо заглавље и садржај, па од њих креирајмо кодирани токен.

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

Овај токен је:

Потписан помоћу HS256
Важи 1 сат
Садржи тврдње попут sub, name, admin, iat и exp.

### -2- Проверите токен

Такође треба да проверимо токен на серверу како бисмо утврдили да ли је оно што нам клијент шаље заиста важеће. Овде треба обавити многе провере, од провере структуре до провере важења. Препоручује се да додате и друге провере, како бисте утврдили да ли је корисник у вашем систему и још тога.

Да бисмо проверили токен, треба да га декодирамо како бисмо могли да га прочитамо, а затим почнемо да проверавамо његову важећност:

**Python**

```python
# After defining demonstrate() from the JWT lab:
claims = demonstrate()
print(claims)
```

Функција `demonstrate` проверава потпис јавним кључем и
проверава конфигурисане тврдње. Неуспела провера изазива изузетак.

**TypeScript**

Овде треба да позовемо `jwt.verify` да бисмо добили декодирани токен који можемо даље да анализирамо. Ако овај позив не успе, то значи да је структура токена неисправна или да токен више није важећи. 

```typescript
const claims = verifyToken(token);
if (!claims) throw new Error("Invalid or expired token");
```

НАПОМЕНА: Као што је претходно поменуто, треба да обавимо додатне провере да бисмо утврдили да ли овај токен указује на корисника у нашем систему и да ли корисник има права која му се приписују.

Затим ћемо погледати контролу приступа засновану на улогама, познату и као RBAC.

## Додавање контроле приступа засноване на улогама

Идеја је да различите улоге имају различите дозволе. На пример, претпостављамо да администратор може све, обичан корисник може да чита/и пише, а гост може само да чита. Дакле, ево неких могућих нивоа дозвола:

- Admin.Write 
- User.Read
- Guest.Read

Улоге и OAuth области приступа нису исто: систем идентитета може да преслика улоге у
области приступа, али примери у наставку проверавају области приступа, а не имплементирају то
пресликавање. Провера на нивоу целе крајње тачке важи за сваки захтев; финије подешена
ауторизација мора да се спроводи и за појединачне операције.

**Python**

Ранија конфигурација [проверивача](#-2--implement-a-middleware-for-the-server)
користи `required_scopes=["Admin.Write"]` за целу крајњу тачку. Промените ову
поставку да бисте захтевали другу област приступа. Ово није провера дозвола по алатки.

Покрените сервер локално уз проверу Host и Origin заглавља:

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

Овај Node HTTP руковалац проверава токен пре прослеђивања сваког захтева.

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

Obrađivač koristi `verifyToken`, a zatim proverava malu unapred definisanu listu korisnika za obuku
i `User.Read` opseg. Pravoj aplikaciji su potrebni pouzdani podaci o identitetu
i pravila autorizacije prilagođena svakoj operaciji.

Klijent šalje svoj generisani JWT lokalnom obrađivaču:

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

Zatim proverite autorizaciju za određeni MCP alat.

### -3- Dodajte RBAC u MCP

Autorizacija će možda morati da se razlikuje i u zavisnosti od alata, resursa ili prompta. Ovaj
primer proverava opseg tokena, a ne direktno ulogu. Sistemu zasnovanom na ulogama
bilo bi potrebno i pouzdano mapiranje uloga na dozvole. Python SDK čini
verifikovani pristupni token dostupnim u obrađivaču alata:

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

Gorenavedeni TypeScript obrađivač proverava `User.Read` za celu krajnju tačku; on
ne primenjuje autorizaciju po pojedinačnom alatu. Dodajte proveru specifičnu za zahtev pre
izvršavanja bilo koje privilegovane operacije, umesto da se oslanjate samo na tu
proveru krajnje tačke.

### Zaključak

Pokušajte da primenite provere autentifikacije i opsega u zadacima u nastavku.

## Zadatak 1: Napravite MCP server i klijent koristeći akreditive za autentifikaciju nosioca

Ovde ćete primeniti ono što ste naučili o slanju akreditiva kroz zaglavlja.

## Rešenje 1

[Rešenje 1](./code/README.md)

## Zadatak 2: Nadogradite rešenje iz Zadatka 1 tako da koristi JWT

Uzmite prvo rešenje, ali ga ovog puta unapredimo. 

Zamenite lokalni fiksni akreditiv za autentifikaciju nosioca JWT vežbom.

## Rešenje 2

[Rešenje 2](./solution/README.md)

## Izazov

Dodajte provere opsega za pojedinačne alate, poput onih u odeljku „Dodajte RBAC u MCP“. Za kontrolu
pristupa zasnovanu na ulogama definišite i primenite i pouzdano mapiranje uloga na dozvole.

## Sažetak

Ova lekcija predstavlja autentifikaciju, autorizaciju, JSON veb tokene (JWT-ove),
i kontrolu pristupa zasnovanu na ulogama (RBAC). Lokalni primeri služe za obuku,
a ne predstavljaju zamenu za produkcione kontrole identiteta i autorizacije.

Izgradili smo čvrste temelje pomoću prilagođenih JWT-ova, ali kako budemo rasli, prelazimo na model identiteta zasnovan na standardima. Usvajanjem IdP-a kao što su Entra ili Keycloak možemo pouzdanom platformom prepustiti izdavanje, validaciju i upravljanje životnim ciklusom tokena — što nam omogućava da se usredsredimo na logiku aplikacije i korisničko iskustvo.

Za to imamo naprednije [poglavlje o Entra-i](../../05-AdvancedTopics/mcp-security-entra/README.md)

## Proverite svoje razumevanje

1. Koja je razlika između autentifikacije i autorizacije?
2. Da li posedovanje tokena znači da pozivalac može da pozove svaki alat?

Autentifikacija utvrđuje ko je pozivalac. Autorizacija određuje šta
taj pozivalac sme da radi. Proveravajte autorizaciju za svaki alat; sam token ne
daje pristup svakoj operaciji.

## Šta sledi

- Sledeće: [OAuth za MCP](../../05-AdvancedTopics/mcp-oauth2-demo/README.md),
  a zatim [bezbednost Microsoft Entra](../../05-AdvancedTopics/mcp-security-entra/README.md).
- Opcionalno: [Podesite druge MCP hostove](../12-mcp-hosts/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Изјава о одрицању одговорности**:
Овај документ је преведен коришћењем услуге за аутоматски превод [Co-op Translator](https://github.com/Azure/co-op-translator). Иако тежимо тачности, имајте у виду да аутоматски преводи могу садржати грешке или нетачности. Оригинални документ на његовом изворном језику треба сматрати ауторитативним извором. За критичне информације препоручује се професионални људски превод. Нисмо одговорни за било каква неспоразума или погрешна тумачења која произилазе из коришћења овог превода.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->