# Опростено удостоверяване

Този урок е насочен към [спецификацията на MCP от 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Ниво:** Средно. **Ориентировъчно време:** 60–120 минути, без времето за настройка.
**Предварителни изисквания:** [Сигурност на MCP](../../02-Security/README.md) и работещ
локален MCP сървър.

**Последователност:** [Предишен: Сигурност на MCP](../../02-Security/README.md) |
[Следващ: OAuth за MCP](../../05-AdvancedTopics/mcp-oauth2-demo/README.md).

Този урок въвежда идентификационни данни и проверка на токени преди урока за OAuth. Сървърът за упълномощаване издава токени за достъп; MCP сървърът е
сървър за ресурси, който ги проверява, преди да предостави достъп. Примерът с Python
изисква външен издател. Примерите с TypeScript използват локални учебни
идентификационни данни и не представляват цялостна реализация на OAuth.
Този урок не е пълна реализация на OAuth.

## Какво имаме предвид под удостоверяване?

Auth е съкращение от authentication и authorization. Трябва да направим две неща:

- **Удостоверяването** установява самоличността на извикващия.
- **Упълномощаването**, е процесът, чрез който се установява дали даден потребител трябва да има достъп до конкретните ресурси, които иска — например до тези поръчки или продукти, или дали му е разрешено да чете, но не и да изтрива съдържание.

## Идентификационни данни: как казваме на системата кои сме

Клиентът предоставя идентификационни данни на сървъра. Примери са парола, API
ключ или токен за достъп. API ключът или bearer токенът не идентифицира непременно
конкретно лице.

Това включва изпращането им в заглавка, наречена „Authorization“, ето така:

```http
Authorization: Bearer secret123
```

Това показва bearer идентификационни данни в примерна демонстрация, а не HTTP Basic удостоверяване. Basic използва различен формат на заглавката, `Authorization: Basic <base64(username:password)>`. Никога не вграждайте тайни от който и да е вид директно в реално приложение. Общият процес протича по следния начин:

Потребителят иска данни от клиента. Клиентът изпраща заявката и своите
идентификационни данни на сървъра. Сървърът или връща данни, или отговаря с
401, когато идентификационните данни са невалидни.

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

Слой за удостоверяване проверява идентификационните данни, преди да се изпълни обработчикът на MCP.
Упражнението с [Python](#-2--implement-a-middleware-for-the-server) конфигурира
SDK да проверява токени, предоставени от издателя, и да изисква обхвата `Admin.Write` .
То също така проверява дали заявка без идентификационни данни получава предизвикателство 401.
Упражнението с клиента на [TypeScript](#-3--send-web-request-with-credential-via-header)
изпраща bearer токен до локалния учебен сървър.

Основният пример с Python изисква `mcp:read` вместо това; поискайте токен с обхвата
изискван от работещия сървър.

Сървърът отхвърля липсващи или невалидни идентификационни данни с 401. Валидни идентификационни данни
без необходимите права може да доведат до отговор 403.

## Упражнение: Реализиране на удостоверяване

Нека приложим наученото и опитаме да го реализираме. Ето плана:

Сървър

- Създайте уеб сървър и екземпляр на MCP.
- Реализирайте middleware за сървъра.

Клиент 

- Изпратете уеб заявка с идентификационни данни в заглавката.

### -1- Създайте уеб сървър и екземпляр на MCP

> [!NOTE]
> Примерите с TypeScript използват модулния SDK 2.4.0 с удостоверени,
> самостоятелни `2026-07-28` заявки. Няма начално ръкостискане
> или идентификатор на протоколна сесия. Вижте
> [Какво се промени в MCP: спецификацията от 2026-07-28](../../01-CoreConcepts/mcp-2026-07-28.md).

В първата стъпка трябва да създадем екземпляр на уеб сървъра и MCP сървъра.

**Python**

Създайте MCP сървър с интерфейсите за удостоверяване на Python SDK 2.3.0
и стартирайте неговото HTTP приложение без състояние. Следвайте инструкциите за
[настройка на основния пример](./code/basic/python/README.md) или
[настройка на решението](./solution/python/README.md) в отделна среда.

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

В този код ние:

- Конфигурираме проверяващия модул, задължителния обхват и метаданните за защитения ресурс.
- Регистрираме инструмент за часовник и стартираме сървъра на loopback адрес с проверки за Host и Origin.

**TypeScript**

Тук създаваме екземпляр на MCP Server.

```typescript
import { createMcpHandler, McpServer } from "@modelcontextprotocol/server";
import { toNodeHandler } from "@modelcontextprotocol/node";
```

Използваме `createMcpHandler` за създаване на нов сървър за всяка заявка. Извършете удостоверяване, преди да препратите заявката към `toNodeHandler`; не съхранявайте транспорти за сесии:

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

Обработчикът обслужва съвременен HTTP режим за всяка заявка. Той не инициализира сесии и не отваря самостоятелни GET потоци.

След това проверете входящите идентификационни данни, преди да обработвате MCP заявките.

### -2- Реализирайте middleware за сървъра

Слоят за удостоверяване проверява заглавката `Authorization` преди заявката
да може да изброява инструменти, да чете ресурс или да извиква друга функция на MCP. Python SDK
предоставя този слой; примерът с TypeScript извършва собствена локална проверка на токена.

**Python**

SDK предоставя слоя за удостоверяване. Докато сървърът работи, проверете
заявка, в която липсва заглавката `Authorization` :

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

Тук изпращаме съобщение 401 Unauthorized, защото удостоверяването на клиента е неуспешно.

Невалидните идентификационни данни също трябва да върнат 401 Unauthorized. Валидни идентификационни данни
без необходимите права могат да получат 403 Forbidden. Конфигурирайте проверяващия модул на SDK:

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

Реализацията `JWTVerifier` в решението проверява издателя,
аудиторията, подписа, срока на валидност и задължителните твърдения чрез JWKS на издателя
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

Не включвайте идентификационни данни в изходния код и конфигурирайте доверения издател и
ключовете му чрез доверена конфигурация за внедряване.

**TypeScript**

Посоченият по-горе HTTP сървър на Node проверява идентификационните данни, преди да препрати заявките.

Трябва да:

- Използвате променливата на заявката, за да проверите предадените идентификационни данни в `Authorization` свойството.
- Проверите идентификационните данни и, ако са валидни, да продължите обработката на заявката, така че MCP клиентът да изпълни заявеното (например да изброи инструменти, да прочете ресурс или да извърши друга операция, свързана с MCP).

Първо, изисквайте учебен токен от страна на сървъра при стартиране:

```typescript
const token = process.env.MCP_TOKEN;
if (!token) throw new Error("Set MCP_TOKEN before starting the server");
```

След това сравнете идентификационните данни от заявката и отхвърлете липсващи или невалидни:

```typescript
const supplied = Buffer.from(req.headers.authorization ?? "");
if (supplied.length !== expected.length || !timingSafeEqual(supplied, expected)) {
  res.writeHead(401, { "WWW-Authenticate": 'Bearer realm="local-mcp-lesson"' }).end("Unauthorized");
  return;
}
```

Невалидните идентификационни данни връщат 401. Валидни идентификационни данни с недостатъчни права за дадена операция връщат 403.

Приета заявка се препраща към обработчика на MCP:

```typescript
// Only authenticated requests reach this adapter.
await handler(req, res);
```

Настроихме уеб сървъра да приема middleware, което проверява идентификационните данни, които клиентът се надяваме да ни изпраща. А какво става със самия клиент?

### -3- Изпратете уеб заявка с идентификационни данни в заглавката

Трябва да се уверим, че клиентът предава идентификационните данни в заглавката. Ще използваме MCP клиент, така че трябва да разберем как става това.

**Python**

За клиента трябва да предадем заглавка с нашите идентификационни данни, ето така:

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

Обърнете внимание как задаваме `headers` свойството на HTTP клиента. В Python SDK 2.x заглавките, времевите ограничения и удостоверяването се конфигурират в `headers={"Authorization": f"Bearer {token}"}`клиента, който предавате на `httpx2.AsyncClient` . `streamable_http_client`.

**TypeScript**

Можем да го направим в две стъпки:

1. Попълнете конфигурационен обект с нашите идентификационни данни.
2. Предайте конфигурационния обект на транспорта.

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

По-горе виждате как трябваше да създадем обект `options` и да поставим заглавките му в свойството `requestInit` .

ВАЖНО: Как можем да подобрим това? Текущата реализация има някои проблеми. Първо, предаването на идентификационни данни по този начин е доста рисковано, освен ако не използвате поне HTTPS. Дори и тогава идентификационните данни могат да бъдат откраднати, затова ви е необходима система, в която лесно можете да оттеглите токена и да добавите допълнителни проверки — например откъде по света идва заявката и дали не се изпраща твърде често (поведение, наподобяващо бот), накратко, има цял набор от съображения. 

Този локален пример е отправна точка за обучение, а не готов проект за удостоверяване в
производствена среда. След това разгледайте формата JSON Web Token (JWT) и
допълнителните проверки, от които се нуждае система, базирана на токени.

## JSON Web Tokens (JWT)

JWT съдържа твърдения и често е подписан, така че получателят да може да провери неговата
цялост. Сам по себе си JWT не удостоверява извикващия и не гарантира сигурно
упълномощаване:

- **Проверявайте преди употреба.** Проверявайте подписа, разрешения алгоритъм, издателя,
  аудиторията, срока на валидност и всички други твърдения, изисквани от правилата ви. Декодирането на токен
  не е проверка за валидност.
- **Ограничавайте достъпа.** Проверявайте обхватите или ролите за всяка операция. Твърденията не
  прилагат автоматично разрешенията, а подписаното съдържание не е непременно
  криптирано.
- **Защитавайте идентификационните данни.** Използвайте HTTPS извън локалния loopback адрес, не споделяйте
  токени и задавайте кратки срокове на валидност, съобразени с приложението.
- **Планирайте оттеглянето.** Самостоятелният токен не осигурява автоматично
  оттегляне или интроспекция. За тях е необходима поддръжка от системата за идентичност
  и сървъра за ресурси.

Доставчиците на идентичност могат да издават токени като част от потоците на OAuth и OpenID Connect.
Това локално упражнение показва механиката на токените, а не пълен OAuth поток.

## Проучване на проверката на JWT

В обобщение, трябва да:

- **Научим как да създаваме JWT токен** и да го подготвяме за изпращане от клиента към сървъра.
- **Проверяваме JWT токен**, и при валидност да предоставяме на клиента достъп до ресурсите си.
- **Защитено съхранение на токени**. Как съхраняваме този токен.
- **Защита на маршрутите**. Трябва да защитим маршрутите, а в нашия случай — и маршрутите, и конкретните функции на MCP.
- **Обмислете подновяването на токените**. В производствена система за идентичност могат да се издават и завъртат
  токени за обновяване; това локално упражнение не реализира такъв поток.

### -1- Създаване на JWT токен

Първо, JWT токенът се състои от следните части:

- **заглавка**, използвания алгоритъм и типа на токена.
- **полезен товар**, твърдения, като например sub (потребителят или обектът, който токенът представлява. В сценарий за удостоверяване това обикновено е идентификаторът на потребителя), exp (моментът на изтичане на валидността му) role (ролята)
- **подпис**, подписан със секретен или частен ключ.

За тази цел трябва да създадем заглавката и полезния товар, а след това да генерираме кодиран токен.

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

В горния код ние:

- Подписахме токен с RS256 и генериран частен RSA ключ.
- Добавихме твърдения за издател, аудитория, субект, клиентски идентификатор, обхват, време на издаване и изтичане на валидността
  и след това проверихме токена със съответния публичен ключ.

**TypeScript**

Тук са ни необходими някои зависимости, които ще ни помогнат да създадем JWT токена.
Следвайте [ръководството за решението с TypeScript](./solution/typescript/README.md) за
настройката. Генераторът му заменя `.env.token` без да отпечатва токена или
да променя `.env`. Не споделяйте токена и не добавяйте файла към системата за контрол на версиите.
В POSIX системи генераторът ограничава достъпа до нови и съществуващи файлове с токени само до
собственика преди запис. В Windows задайте сами ACL на файла;
битовете за права на POSIX не осигуряват защита чрез ACL на Windows.

Зависимости

```sh

npm install jsonwebtoken
npm install --save-dev @types/jsonwebtoken
```

След като вече сме подготвили всичко, нека създадем заглавката и полезния товар, а чрез тях — кодирания токен.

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

Този токен е:

Подписан с HS256
Валиден за 1 час
Съдържа твърдения като sub, name, admin, iat и exp.

### -2- Проверка на токен

Също така трябва да проверяваме токена от страна на сървъра, за да сме сигурни, че клиентът ни изпраща валиден токен. Тук трябва да извършим много проверки — от проверка на структурата му до потвърждаване на валидността. Насърчаваме ви да добавите и други проверки, например дали потребителят съществува в системата ви и други.

За да проверим токена, трябва да го декодираме, за да можем да го прочетем, и след това да започнем да проверяваме валидността му:

**Python**

```python
# After defining demonstrate() from the JWT lab:
claims = demonstrate()
print(claims)
```

Функцията `demonstrate` проверява подписа с публичния ключ и
проверява конфигурираните твърдения. При неуспешна проверка се генерира изключение.

**TypeScript**

Тук трябва да извикаме `jwt.verify` за да получим декодирана версия на токена, която можем да анализираме допълнително. Ако това извикване се провали, структурата на токена е неправилна или той вече не е валиден. 

```typescript
const claims = verifyToken(token);
if (!claims) throw new Error("Invalid or expired token");
```

ЗАБЕЛЕЖКА: както бе споменато по-рано, трябва да извършим допълнителни проверки, за да се уверим, че този токен сочи към потребител в системата ни и че потребителят има правата, за които претендира.

След това нека разгледаме контрола на достъпа въз основа на роли, известен също като RBAC.

## Добавяне на контрол на достъпа въз основа на роли

Идеята е да покажем, че различните роли имат различни разрешения. Например приемаме, че администраторът може да прави всичко, обикновеният потребител може да чете/и пише, а гостът може само да чете. Ето някои възможни нива на разрешения:

- Admin.Write 
- User.Read
- Guest.Read

Ролите и обхватите на OAuth не са едно и също: системата за идентичност може да съпоставя роли с
обхвати, но следващите примери проверяват обхватите, без да реализират такова
съпоставяне. Проверка на ниво крайна точка важи за всяка заявка; по-прецизно
упълномощаване трябва да се прилага и за отделните операции.

**Python**

Конфигурацията на проверяващия модул, която използвахме [по-рано](#-2--implement-a-middleware-for-the-server)
използва `required_scopes=["Admin.Write"]` за цялата крайна точка. Променете тази
настройка, за да изисквате друг обхват. Това не е проверка на разрешения за всеки инструмент.

Стартирайте сървъра локално с проверки за Host и Origin:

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

Този HTTP обработчик на Node проверява токена, преди да препрати всяка заявка.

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

Обработчикът използва `verifyToken`, след което проверява малък предварително зададен списък с потребители за обучение
и `User.Read` обхвата. За истинско приложение са необходими надеждни данни за самоличността
и правила за оторизация, съобразени с всяка операция.

Клиентът изпраща генерирания си JWT до локалния обработчик:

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

След това проверете оторизацията за конкретен инструмент на MCP.

### -3- Добавяне на RBAC към MCP

Оторизацията може също да се различава според инструмента, ресурса или подканата. Този
пример проверява обхвата на токена, а не ролята директно. Система, базирана на роли,
би се нуждаела и от надеждно съответствие между ролите и разрешенията. Python SDK предоставя
проверения токен за достъп в обработчика на инструмент:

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

Обработчикът на TypeScript по-горе проверява `User.Read` за целия краен пункт; той
не реализира оторизация за всеки отделен инструмент. Добавете проверка, специфична за заявката, преди
да извършите операция с привилегирован достъп, вместо да разчитате само на
проверката на крайния пункт.

### Обобщение

Опитайте да приложите проверките за удостоверяване и обхват в задачите по-долу.

## Задача 1: Създайте MCP сървър и клиент, използващи идентификационни данни тип bearer

Тук ще приложите наученото за изпращането на идентификационни данни в заглавките.

## Решение 1

[Решение 1](./code/README.md)

## Задача 2: Надстройте решението от задача 1, така че да използва JWT

Вземете първото решение, но този път нека го подобрим. 

Заменете локалните фиксирани идентификационни данни тип bearer с упражнението за JWT.

## Решение 2

[Решение 2](./solution/README.md)

## Предизвикателство

Добавете проверки на обхвата за всеки инструмент, подобни на тези в „Добавяне на RBAC към MCP“. За контрол на достъпа, базиран на роли,
дефинирайте и прилагайте и надеждно съответствие между ролите и разрешенията.

## Обобщение

Този урок представя удостоверяването, оторизацията, JSON уеб токените (JWT),
и контрола на достъпа, базиран на роли (RBAC). Локалните примери са учебни инструменти,
а не заместител на механизмите за управление на самоличността и оторизацията в производствена среда.

Изградихме стабилна основа със собствени JWT, но с разрастването преминаваме към модел за идентичност, базиран на стандарти. Използването на IdP като Entra или Keycloak ни позволява да поверим издаването, валидирането и управлението на жизнения цикъл на токените на надеждна платформа — и така да се съсредоточим върху логиката на приложението и потребителското изживяване.

За целта имаме по- [напреднала глава за Entra](../../05-AdvancedTopics/mcp-security-entra/README.md)

## Проверете знанията си

1. Каква е разликата между удостоверяването и оторизацията?
2. Означава ли притежаването на токен, че извикващата страна може да използва всеки инструмент?

Удостоверяването установява самоличността на извикващата страна. Оторизацията определя какво
може да прави тази страна. Проверявайте оторизацията за всеки инструмент; сам по себе си токенът не
дава достъп до всяка операция.

## Какво следва

- Следва: [OAuth за MCP](../../05-AdvancedTopics/mcp-oauth2-demo/README.md),
  последвано от [сигурността на Microsoft Entra](../../05-AdvancedTopics/mcp-security-entra/README.md).
- По избор: [Настройте други MCP хостове](../12-mcp-hosts/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Отказ от отговорност**:
Този документ е преведен с помощта на AI преводачески услуга [Co-op Translator](https://github.com/Azure/co-op-translator). Въпреки че се стремим към точност, моля имайте предвид, че автоматизираните преводи могат да съдържат грешки или неточности. Оригиналният документ на неговия роден език трябва да се счита за авторитетен източник. За критична информация се препоръчва професионален човешки превод. Ние не носим отговорност за каквито и да е недоразумения или неправилни тълкувания, произтичащи от използването на този превод.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->