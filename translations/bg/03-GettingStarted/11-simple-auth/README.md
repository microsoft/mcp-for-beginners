# Проста автентикация

Този урок е предназначен за [спецификацията MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Ниво:** Средно. **Ориентировъчно време:** 60–120 минути, без времето за настройка.
**Предварителни изисквания:** [Сигурност на MCP](../../02-Security/README.md) и работещ
локален MCP сървър.

**Пътеводител:** [Предишен: Сигурност на MCP](../../02-Security/README.md) |
[Следващ: OAuth за MCP](../../05-AdvancedTopics/mcp-oauth2-demo/README.md).

Този урок разглежда идентификационните данни и проверката на токени преди урока
за OAuth. Сървърът за оторизация издава токени за достъп; MCP сървърът е
сървър за ресурси, който ги проверява, преди да предостави достъп. Примерът на Python
изисква външен издател. Примерите на TypeScript използват локални учебни
идентификационни данни и не представляват пълна имплементация на OAuth.

## Какво имаме предвид под auth?

Auth е съкращение от authentication и authorization. Идеята е, че трябва да направим две неща:

- **Автентикацията** установява самоличността на извикващия.
- **Оторизацията**, е процесът, чрез който се установява дали даден потребител трябва да има достъп до конкретните ресурси, които заявява, например тези поръчки или тези продукти, или дали има право да чете съдържанието, но не и да го изтрива.

## Идентификационни данни: как казваме на системата кои сме

Клиентът предоставя на сървъра идентификационни данни. Например парола, API
ключ или токен за достъп. API ключът или bearer токенът не идентифицира непременно
конкретен човек.

Това става, като ги изпратите в заглавка с име „Authorization“, например така:

```http
Authorization: Bearer secret123
```

Това показва bearer идентификационни данни в примерна демонстрация, а не HTTP Basic автентикация. Basic използва различен формат на заглавката, `Authorization: Basic <base64(username:password)>`. Никога не вграждайте тайни от който и да е от двата вида в реално приложение. Общият поток работи по следния начин:

Потребителят иска данни от клиента. Клиентът изпраща заявката и своите
идентификационни данни до сървъра. Сървърът или връща данни, или отговаря с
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

Слой за автентикация проверява идентификационните данни, преди да се изпълни обработчикът на MCP.
Упражнението по [Python](#-2--implement-a-middleware-for-the-server) конфигурира
SDK, така че да проверява токени, предоставени от издателя, и да изисква обхвата `Admin.Write` .
То също така проверява дали заявка без идентификационни данни получава предизвикателство 401.
Упражнението за клиента на [TypeScript](#-3--send-web-request-with-credential-via-header)
изпраща bearer токен до локалния учебен сървър.

Основният пример на Python изисква `mcp:read` вместо това; поискайте токен с обхвата
, който изисква сървърът, който изпълнявате.

Сървърът отхвърля липсващи или невалидни идентификационни данни с отговор 401. Валидни идентификационни данни
без необходимото разрешение може да получат отговор 403.

## Упражнение: Реализирайте автентикация

Да приложим наученото и да опитаме да я реализираме. Ето плана:

Сървър

- Създайте уеб сървър и екземпляр на MCP.
- Реализирайте middleware за сървъра.

Клиент 

- Изпратете уеб заявка с идентификационни данни в заглавка.

### -1- Създайте уеб сървър и екземпляр на MCP

> [!NOTE]
> Примерите на TypeScript използват модулен SDK 2.4.0 с автентикирани,
> самостоятелни `2026-07-28` заявки. Няма инициализационно ръкостискане
> или идентификатор на протоколна сесия. Вижте
> [Какво е променено в MCP: спецификацията от 2026-07-28](../../01-CoreConcepts/mcp-2026-07-28.md).

В първата стъпка трябва да създадем екземпляр на уеб сървъра и MCP сървъра.

**Python**

Създайте MCP сървър с интерфейсите за автентикация на Python SDK 2.3.0
и изпълнете неговото HTTP приложение без състояние. Следвайте
[инструкциите за настройка на основния пример](./code/basic/python/README.md) или
[инструкциите за настройка на решението](./solution/python/README.md) в отделна среда.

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

В този код:

- Конфигурираме проверяващия компонент, задължителния обхват и метаданните на защитения ресурс.
- Регистрираме инструмент за часовник и изпълняваме сървъра на loopback с проверки на Host и Origin.

**TypeScript**

Тук създаваме екземпляр на MCP Server.

```typescript
import { createMcpHandler, McpServer } from "@modelcontextprotocol/server";
import { toNodeHandler } from "@modelcontextprotocol/node";
```

Използвайте `createMcpHandler` за създаване на нов сървър за всяка заявка. Извършвайте автентикация, преди да препратите заявката към `toNodeHandler`; не съхранявайте транспортите на сесиите:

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

Обработчикът обслужва съвременни HTTP заявки поотделно. Той не инициализира сесии и не отваря самостоятелни GET потоци.

След това проверете входящите идентификационни данни, преди да обработвате MCP заявките.

### -2- Реализирайте middleware за сървъра

Слойът за автентикация проверява заглавката `Authorization` преди заявката
да може да изброява инструменти, да чете ресурс или да извиква друга функционалност на MCP. Python SDK
предоставя този слой; примерът на TypeScript извършва собствена локална проверка на токена.

**Python**

SDK предоставя слоя за автентикация. Когато сървърът работи, проверете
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

Тук изпращаме съобщение 401 Unauthorized, защото клиентът не преминава автентикацията.

Невалидните идентификационни данни също трябва да връщат 401 Unauthorized. Валидни идентификационни данни
без необходимото разрешение могат да получат 403 Forbidden. Конфигурирайте проверяващия компонент на SDK:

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

Имплементацията `JWTVerifier` в решението проверява издателя,
аудиторията, подписа, изтичането на валидността и задължителните твърдения чрез JWKS на издателя —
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

Не включвайте идентификационни данни в изходния код; конфигурирайте доверения издател и
неговите ключове чрез доверена конфигурация за внедряване.

**TypeScript**

Горният HTTP сървър на Node проверява идентификационните данни, преди да препрати заявките.

Трябва да:

- Използваме променливата на заявката, за да проверим подадените идентификационни данни в `Authorization` свойството.
- Проверим идентификационните данни и, ако са валидни, продължим обработката на заявката от MCP клиента според очакванията (например да изброим инструменти, да прочетем ресурс или да извършим нещо друго, свързано с MCP).

Първо, изисквайте учебен токен от страна на сървъра при стартиране:

```typescript
const token = process.env.MCP_TOKEN;
if (!token) throw new Error("Set MCP_TOKEN before starting the server");
```

След това сравнете идентификационните данни в заявката и отхвърлете липсващи или невалидни:

```typescript
const supplied = Buffer.from(req.headers.authorization ?? "");
if (supplied.length !== expected.length || !timingSafeEqual(supplied, expected)) {
  res.writeHead(401, { "WWW-Authenticate": 'Bearer realm="local-mcp-lesson"' }).end("Unauthorized");
  return;
}
```

Невалидните идентификационни данни връщат 401. Валидни идентификационни данни с недостатъчни разрешения за дадена операция връщат 403.

Приетата заявка продължава към обработчика на MCP:

```typescript
// Only authenticated requests reach this adapter.
await handler(req, res);
```

Настроихме уеб сървъра да приема middleware, който проверява идентификационните данни, които клиентът се надяваме да ни изпраща. А какво става със самия клиент?

### -3- Изпратете уеб заявка с идентификационни данни в заглавка

Трябва да се уверим, че клиентът предава идентификационните данни в заглавката. Тъй като ще използваме MCP клиент за това, трябва да разберем как става.

**Python**

За клиента трябва да подадем заглавка с нашите идентификационни данни, например така:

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

Обърнете внимание как задаваме `headers` свойството на HTTP клиента. В Python SDK 2.x заглавките, изчакванията и автентикацията се конфигурират в `headers={"Authorization": f"Bearer {token}"}`обекта, който подавате на `httpx2.AsyncClient` . `streamable_http_client`.

**TypeScript**

Можем да решим това в две стъпки:

1. Попълнете обект за конфигурация с нашите идентификационни данни.
2. Подайте обекта за конфигурация на транспорта.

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

Тук виждате по-горе, че трябваше да създадем обект `options` и да поставим заглавките му в свойството `requestInit` .

ВАЖНО: Как обаче можем да подобрим това? Текущата имплементация има някои проблеми. Най-напред, предаването на идентификационни данни по този начин е доста рисковано, освен ако не използвате поне HTTPS. Дори и тогава идентификационните данни могат да бъдат откраднати, затова ви е необходима система, в която можете лесно да отнемете токена и да добавите допълнителни проверки, например откъде по света идва заявката и дали не се изпраща прекалено често (поведение, подобно на бот), накратко, има цял куп неща, за които трябва да се погрижите. 

Този локален пример е отправна точка за обучение, а не готова за продукция
схема за автентикация. След това разгледайте формата JSON Web Token (JWT) и
допълнителните проверки, от които се нуждае схема, базирана на токени.

## JSON Web Tokens (JWT)

JWT съдържа твърдения и често е подписан, така че получателят може да провери
неговата цялостност. Сам по себе си JWT не автентикира извикващия и не гарантира сигурна
оторизация:

- **Проверявайте преди употреба.** Проверявайте подписа, разрешения алгоритъм, издателя,
  аудиторията, изтичането на валидността и всички други твърдения, изисквани от правилата ви. Декодирането на токен
  не е проверка за валидност.
- **Ограничете достъпа.** Проверявайте обхватите или ролите за всяка операция. Твърденията не
  налагат автоматично разрешенията, а подписаните данни не са непременно
  криптирани.
- **Защитете идентификационните данни.** Използвайте HTTPS извън локалния loopback, не споделяйте
  токени и задавайте кратък срок на валидност, подходящ за приложението.
- **Предвидете отмяна.** Самостоятелният токен не осигурява автоматично
  отмяна или интроспекция. За това е необходима поддръжка от системата за идентичност
  и сървъра за ресурси.

Доставчиците на идентичност могат да издават токени като част от потоците на OAuth и OpenID Connect.
Това локално упражнение показва механиката на токените, а не пълен OAuth поток.

## Разглеждане на проверката на JWT

На общо ниво трябва да направим следните промени:

- **Научете се да създавате JWT токен** и да го подготвяте за изпращане от клиент към сървър.
- **Проверявайте JWT токен**, и ако е валиден, предоставяйте на клиента достъп до нашите ресурси.
- **Защитено съхранение на токена**. Как съхраняваме този токен.
- **Защитете маршрутите**. Трябва да защитим маршрутите; в нашия случай трябва да защитим маршрутите и конкретните функции на MCP.
- **Обмислете подновяването на токена**. В продукционна система за идентичност може да се издават и ротираат
  токени за обновяване; това локално упражнение не реализира този поток.

### -1- Създайте JWT токен

Първо, JWT токенът се състои от следните части:

- **заглавка**, използвания алгоритъм и тип токен.
- **полезен товар**, твърдения, като sub (потребителят или обектът, който токенът представлява. В сценарий за автентикация това обикновено е потребителският идентификатор), exp (моментът, в който изтича валидността му) role (ролята)
- **подпис**, подписан със секретен или частен ключ.

За целта трябва да създадем заглавката и полезния товар, а чрез тях — кодиран токен.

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

В горния код сме:

- Подписали токен с RS256 и генериран частен ключ RSA.
- Добавили твърдения за издател, аудитория, субект, ID на клиента, обхват, време на издаване и изтичане на валидността
  и след това проверили токена със съответния публичен ключ.

**TypeScript**

Тук са ни необходими зависимости, които ще ни помогнат да създадем JWT токена.
Следвайте [ръководството за решението на TypeScript](./solution/typescript/README.md) за
настройката. Генераторът му заменя `.env.token` без да извежда токена или да променя
съдържанието на `.env`. Не споделяйте токена и не комитвайте файла.
В системи POSIX генераторът ограничава достъпа до новите и съществуващите файлове с токени
само до собственика, преди запис. В Windows ограничете сами ACL на файла;
битовете за режим POSIX не осигуряват защита чрез ACL в Windows.

Зависимости

```sh

npm install jsonwebtoken
npm install --save-dev @types/jsonwebtoken
```

След като сме подготвили всичко, нека създадем заглавката и полезния товар, а чрез тях — кодиран токен.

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

### -2- Проверете токен

Трябва също да проверим токена от страна на сървъра, за да сме сигурни, че това, което ни изпраща клиентът, действително е валидно. Трябва да извършим множество проверки — от проверка на структурата му до проверка на валидността. Препоръчваме ви също да добавите проверки, за да установите дали потребителят присъства във вашата система и други подобни неща.

За да проверим токен, трябва да го декодираме, за да можем да го прочетем, а след това да започнем да проверяваме валидността му:

**Python**

```python
# After defining demonstrate() from the JWT lab:
claims = demonstrate()
print(claims)
```

Функцията `demonstrate` проверява подписа с публичния ключ и
проверява конфигурираните твърдения. Неуспешните проверки пораждат изключение.

**TypeScript**

Тук трябва да извикаме `jwt.verify` за да получим декодирана версия на токена, която можем да анализираме допълнително. Ако това извикване не успее, значи структурата на токена е неправилна или токенът вече не е валиден. 

```typescript
const claims = verifyToken(token);
if (!claims) throw new Error("Invalid or expired token");
```

ЗАБЕЛЕЖКА: както споменахме по-рано, трябва да извършим допълнителни проверки, за да сме сигурни, че този токен съответства на потребител в нашата система и че потребителят има правата, за които претендира.

След това нека разгледаме контрола на достъпа, базиран на роли, известен още като RBAC.

## Добавяне на контрол на достъпа, базиран на роли

Идеята е да изразим, че различните роли имат различни разрешения. Например приемаме, че администраторът може да прави всичко, обикновеният потребител може да чете/и записва, а гостът може само да чете. Ето някои възможни нива на разрешения:

- Admin.Write 
- User.Read
- Guest.Read

Ролите и обхватите на OAuth не са едно и също: системата за идентичност може да преобразува ролите в
обхвати, но следващите примери проверяват обхвати, а не реализират това
преобразуване. Проверка на ниво крайна точка важи за всяка заявка; по-прецизна
оторизация трябва да се прилага и за отделните операции.

**Python**

Конфигурацията на проверяващия компонент, описана [по-рано](#-2--implement-a-middleware-for-the-server)
използва `required_scopes=["Admin.Write"]` за цялата крайна точка. Променете тази
настройка, за да изисквате друг обхват. Това не е проверка на разрешенията за всеки инструмент.

Изпълнете сървъра локално с проверка на Host и Origin:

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

Обработчикът използва `verifyToken`, след което проверява малък твърдо зададен списък с потребители за обучение
и обхвата `User.Read` . Истинското приложение се нуждае от надеждни данни за самоличността
и правила за оторизация, подходящи за всяка операция.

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

Оторизацията може да се различава и според инструмента, ресурса или подканата. Този
пример проверява обхвата на токена, а не самата роля. Система, базирана на роли, би
се нуждаела и от надеждно съпоставяне на ролите с разрешенията. Python SDK предоставя
проверения токен за достъп в обработчик на инструмент:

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
не прилага оторизация за всеки инструмент поотделно. Добавете проверка, специфична за заявката, преди
да извършвате привилегирована операция, вместо да разчитате само на тази проверка
на крайния пункт.

### Обобщение

Опитайте да приложите проверките за удостоверяване и обхват в задачите по-долу.

## Задача 1: Създайте сървър и клиент на MCP с удостоверение тип bearer

Тук ще приложите наученото за изпращането на удостоверения в заглавките.

## Решение 1

[Решение 1](./code/README.md)

## Задача 2: Надградете решението от задача 1, за да използва JWT

Използвайте първото решение, но този път нека го подобрим. 

Заменете локалното фиксирано удостоверение тип bearer с упражнението с JWT.

## Решение 2

[Решение 2](./solution/README.md)

## Предизвикателство

Добавете проверки на обхвата за всеки инструмент, като тези в „Добавяне на RBAC към MCP“. За контрол на достъпа, базиран на роли,
дефинирайте и приложете надеждно съпоставяне на ролите с разрешенията.

## Обобщение

Този урок представя удостоверяването, оторизацията, JSON Web Token ((JWT)),
и контрола на достъпа, базиран на роли ((RBAC)). Локалните примери са учебни инструменти,
а не заместител на производствените механизми за управление на самоличността и оторизацията.

Създадохме солидна основа с персонализирани JWT, но с разрастването преминаваме към модел за самоличност, базиран на стандарти. Използването на доставчик на самоличност (IdP), като Entra или Keycloak, позволява да прехвърлим издаването, проверката и управлението на жизнения цикъл на токените към надеждна платформа — така можем да се съсредоточим върху логиката на приложението и потребителското изживяване.

За тази цел имаме по- [напреднала глава за Entra](../../05-AdvancedTopics/mcp-security-entra/README.md)

## Проверете знанията си

1. Каква е разликата между удостоверяване и оторизация?
2. Означава ли притежаването на токен, че извикващият може да използва всеки инструмент?

Удостоверяването установява кой е извикващият. Оторизацията определя какво
може да прави той. Проверявайте оторизацията за всеки инструмент; самият токен не
дава достъп до всички операции.

## Какво следва

- Следва: [OAuth за MCP](../../05-AdvancedTopics/mcp-oauth2-demo/README.md),
  след това [Сигурност в Microsoft Entra](../../05-AdvancedTopics/mcp-security-entra/README.md).
- По избор: [Настройте други хостове на MCP](../12-mcp-hosts/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Отказ от отговорност**:
Този документ е преведен с помощта на AI преводачески услуга [Co-op Translator](https://github.com/Azure/co-op-translator). Въпреки че се стремим към точност, моля имайте предвид, че автоматизираните преводи могат да съдържат грешки или неточности. Оригиналният документ на неговия роден език трябва да се счита за авторитетен източник. За критична информация се препоръчва професионален човешки превод. Ние не носим отговорност за каквито и да е недоразумения или неправилни тълкувания, произтичащи от използването на този превод.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->