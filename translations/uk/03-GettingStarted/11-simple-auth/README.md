# Проста автентифікація

Цей урок присвячений [специфікації MCP від 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Рівень:** Середній. **Орієнтовний час:** 60–120 хвилин, без урахування налаштування.
**Попередня вимога:** [Безпека MCP](../../02-Security/README.md) і робочий
локальний сервер MCP.

**Послідовність:** [Попередній: Безпека MCP](../../02-Security/README.md) |
[Далі: OAuth для MCP](../../05-AdvancedTopics/mcp-oauth2-demo/README.md).

У цьому уроці розглядаються облікові дані та перевірка токенів перед уроком про OAuth. Сервер авторизації видає токени доступу; сервер MCP є
сервером ресурсів, який перевіряє їх перед наданням доступу. Для прикладу на Python потрібен зовнішній видавець. У прикладах TypeScript використовуються локальні навчальні
облікові дані, і це не повноцінна реалізація OAuth.
Облікові дані: як повідомити системі, хто ми
Клієнт надсилає серверу облікові дані. Прикладами є пароль, ключ API або токен доступу. Ключ API чи токен пред'явника не обов'язково ідентифікує конкретну особу.

## Що маємо на увазі під автентифікацією й авторизацією?

«Auth» — це скорочення від «authentication» (автентифікація) та «authorization» (авторизація). Потрібно зробити дві речі:

- **Автентифікація** встановлює особу того, хто виконує виклик.
- **Авторизація**, визначає, чи має користувач доступ до конкретних ресурсів, які він запитує, наприклад до цих замовлень або товарів, а також чи дозволено йому читати вміст, але не видаляти його.

## Облікові дані: як повідомляємо системі, хто ми

Клієнт надає серверу облікові дані. Приклади: пароль, ключ
API або токен доступу. Ключ API чи токен пред'явника не обов'язково ідентифікує
конкретну особу.

Для цього його надсилають у заголовку «Authorization», ось так:

```http
Authorization: Bearer secret123
```

Це приклад облікових даних пред'явника в навчальному прикладі, а не HTTP Basic-аутентифікації. Для Basic використовується інший формат заголовка, `Authorization: Basic <base64(username:password)>`. У реальному застосунку ніколи не вбудовуйте жоден із цих секретів у код. Загальний процес працює так:

Користувач запитує дані в клієнта. Клієнт надсилає запит і свої
облікові дані серверу. Сервер або повертає дані, або відповідає
кодом 401, якщо облікові дані недійсні.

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

Рівень автентифікації перевіряє облікові дані до запуску обробника MCP.
Вправа на [Python](#-2--implement-a-middleware-for-the-server) налаштовує
SDK для перевірки токенів від видавця та вимагає `Admin.Write` область дії.
Також перевіряється, що запит без облікових даних отримує виклик автентифікації 401.
Вправа для клієнта [TypeScript](#-3--send-web-request-with-credential-via-header)
надсилає токен пред'явника локальному навчальному серверу.

Для базового прикладу Python потрібен `mcp:read` натомість; запитайте токен з
областю дії, яку вимагає запущений вами сервер.

Сервер відхиляє відсутні або недійсні облікові дані з кодом 401. Дійсні облікові дані
без потрібних дозволів можуть отримати відповідь 403.

## Вправа: реалізація автентифікації

Застосуймо отримані знання й спробуймо реалізувати це. Ось план:

Сервер

- Створіть вебсервер і екземпляр MCP.
- Реалізуйте проміжне ПЗ для сервера.

Клієнт 

- Надішліть вебзапит з обліковими даними в заголовку.

### -1- Створення вебсервера й екземпляра MCP

> [!NOTE]
> У прикладах TypeScript використовується модульний SDK 2.4.0 з автентифікованими,
> самодостатніми `2026-07-28` запитами. Тут немає рукостискання ініціалізації
> чи ідентифікатора сеансу протоколу. Див. розділ
> [Що змінилося в MCP: специфікація від 2026-07-28](../../01-CoreConcepts/mcp-2026-07-28.md).

На першому кроці потрібно створити екземпляр вебсервера та сервер MCP.

**Python**

Створіть сервер MCP за допомогою інтерфейсів автентифікації Python SDK 2.3.0
і запустіть його HTTP-застосунок без збереження стану. Скористайтеся
[налаштуванням базового прикладу](./code/basic/python/README.md) або
[налаштуванням рішення](./solution/python/README.md) в окремому середовищі.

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

У цьому коді ми:

- Налаштовуємо засіб перевірки, обов'язкову область дії та метадані захищеного ресурсу.
- Реєструємо інструмент годинника й запускаємо сервер на loopback з перевірками Host і Origin.

**TypeScript**

Тут ми створюємо екземпляр сервера MCP.

```typescript
import { createMcpHandler, McpServer } from "@modelcontextprotocol/server";
import { toNodeHandler } from "@modelcontextprotocol/node";
```

Використовуйте `createMcpHandler` для створення нового сервера для кожного запиту. Виконуйте автентифікацію перед переспрямуванням до `toNodeHandler`; не зберігайте транспортні засоби сеансу:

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

Обробник обслуговує сучасні HTTP-запити, кожен окремо. Він не ініціалізує сеанси й не відкриває окремі потоки GET.

Далі перевірте облікові дані запиту, перш ніж обробляти запити MCP.

### -2- Реалізація проміжного ПЗ для сервера

Рівень автентифікації перевіряє заголовок `Authorization` перед тим, як запит
зможе отримати список інструментів, прочитати ресурс або викликати іншу функцію MCP. Python SDK
надає цей рівень; у прикладі TypeScript виконується власна локальна перевірка токена.

**Python**

SDK надає рівень автентифікації. Коли сервер запущено, перевірте
запит, у якому немає заголовка `Authorization` :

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

Тут ми надсилаємо повідомлення 401 Unauthorized, оскільки клієнт не пройшов автентифікацію.

Недійсні облікові дані також мають повертати 401 Unauthorized. Дійсні облікові дані
без дозволу можуть отримати 403 Forbidden. Налаштуйте засіб перевірки SDK:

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

Реалізація `JWTVerifier` в рішенні перевіряє видавця,
аудиторію, підпис, строк дії та обов'язкові твердження за допомогою JWKS видавця —
(набору вебключів JSON):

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

Не зберігайте облікові дані у вихідному коді; налаштуйте довіреного видавця та
його ключі через довірену конфігурацію розгортання.

**TypeScript**

Наведений вище HTTP-сервер Node перевіряє облікові дані перед переспрямуванням запитів.

Потрібно:

- Звернутися до змінної запиту, щоб перевірити передані облікові дані у `Authorization` властивості.
- Перевірити облікові дані й, якщо вони дійсні, продовжити обробку запиту, щоб клієнтський запит MCP виконав потрібну дію (наприклад, перелічив інструменти, прочитав ресурс або виконав іншу операцію MCP).

Спочатку вимагайте навчальний токен на стороні сервера під час запуску:

```typescript
const token = process.env.MCP_TOKEN;
if (!token) throw new Error("Set MCP_TOKEN before starting the server");
```

Далі порівняйте облікові дані запиту й відхиліть запит, якщо їх немає або вони недійсні:

```typescript
const supplied = Buffer.from(req.headers.authorization ?? "");
if (supplied.length !== expected.length || !timingSafeEqual(supplied, expected)) {
  res.writeHead(401, { "WWW-Authenticate": 'Bearer realm="local-mcp-lesson"' }).end("Unauthorized");
  return;
}
```

Недійсні облікові дані повертають 401. Дійсні облікові дані, яким бракує дозволів на операцію, повертають 403.

Прийнятий запит передається обробнику MCP:

```typescript
// Only authenticated requests reach this adapter.
await handler(req, res);
```

Ми налаштували вебсервер так, щоб він приймав проміжне ПЗ для перевірки облікових даних, які, сподіваємося, надсилає клієнт. А що щодо самого клієнта?

### -3- Надсилання вебзапиту з обліковими даними в заголовку

Потрібно переконатися, що клієнт передає облікові дані в заголовку. Оскільки для цього ми використовуватимемо клієнт MCP, треба з'ясувати, як це зробити.

**Python**

У клієнті потрібно передати заголовок з обліковими даними, ось так:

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

Зверніть увагу, як ми заповнюємо `headers` властивість HTTP-клієнта, ось так `headers={"Authorization": f"Bearer {token}"}`. У Python SDK 2.x заголовки, час очікування та автентифікація налаштовуються в об'єкті `httpx2.AsyncClient` який ви передаєте до `streamable_http_client`.

**TypeScript**

Це можна зробити у два кроки:

1. Заповнити об'єкт конфігурації нашими обліковими даними.
2. Передати об'єкт конфігурації транспорту.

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

Вище видно, що потрібно створити об'єкт `options` і помістити заголовки у властивість `requestInit` .

ВАЖЛИВО: Як удосконалити це рішення? Поточна реалізація має проблеми. По-перше, передавати облікові дані таким чином досить ризиковано, якщо принаймні не використовується HTTPS. Та навіть тоді облікові дані можуть викрасти, тому потрібна система, яка дає змогу легко відкликати токен і виконувати додаткові перевірки: звідки саме надходить запит, чи не надходять запити надто часто (поведінка, схожа на бот). Коротко кажучи, є чимало нюансів, які потрібно враховувати. 

Цей локальний приклад — відправна точка для навчання, а не готовий для виробництва
підхід до автентифікації. Далі розгляньте формат JSON Web Token ((JWT)) і
додаткові перевірки, потрібні для системи на основі токенів.

## JSON Web Token (JWT)

JWT містить твердження й часто має підпис, за яким отримувач може перевірити його
цілісність. Сам по собі JWT не автентифікує викликача й не гарантує безпечної
авторизації:

- **Перевіряйте перед використанням.** Перевіряйте підпис, дозволений алгоритм, видавця,
  аудиторію, строк дії та будь-які інші твердження, передбачені вашою політикою. Декодування токена
  не є його перевіркою.
- **Обмежуйте доступ.** Перевіряйте області дії або ролі для кожної операції. Твердження не
  забезпечують дозволи автоматично, а підписане корисне навантаження не обов'язково
  зашифроване.
- **Захищайте облікові дані.** Використовуйте HTTPS поза локальним loopback, не поширюйте
  токени й установлюйте короткий строк дії відповідно до застосунку.
- **Передбачте відкликання.** Самодостатній токен не забезпечує автоматичного
  відкликання чи інтроспекції. Для цього потрібна підтримка системи ідентифікації
  та сервера ресурсів.

Постачальники ідентифікаційних даних можуть видавати токени в межах процесів OAuth і OpenID Connect.
У цій локальній вправі показано роботу токенів, а не повний процес OAuth.

## Дослідження перевірки JWT

Отже, на загальному рівні потрібно:

- **Навчитися створювати токен JWT** і готувати його до передавання від клієнта серверу.
- **Перевіряти токен JWT**, і, якщо він дійсний, надавати клієнту доступ до наших ресурсів.
- **Безпечне зберігання токена**. Спосіб зберігання цього токена.
- **Захист маршрутів**. Потрібно захистити маршрути, а в нашому випадку — маршрути та окремі функції MCP.
- **Передбачити поновлення токена**. У виробничій системі ідентифікації можуть видаватися й оновлюватися
  токени оновлення; ця локальна вправа не реалізує такий процес.

### -1- Створення токена JWT

Спершу розгляньмо складові токена JWT:

- **заголовок**, алгоритм і тип токена.
- **корисне навантаження**, твердження, як-от sub (користувач або сутність, яку представляє токен. У сценарії автентифікації це зазвичай ідентифікатор користувача), exp (час завершення строку дії) role (роль)
- **підпис**, підписаний секретним або приватним ключем.

Для цього потрібно створити заголовок і корисне навантаження, а потім закодований токен.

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

У наведеному вище коді ми:

- Підписали токен за допомогою RS256 і згенерованого приватного ключа RSA.
- Додали твердження видавця, аудиторії, суб'єкта, ідентифікатора клієнта, області дії, часу випуску та строку дії
  й перевірили токен за допомогою відповідного відкритого ключа.

**TypeScript**

Тут нам знадобляться залежності, які допоможуть створити токен JWT.
Скористайтеся [посібником з рішення TypeScript](./solution/typescript/README.md) для
налаштування. Генератор замінює `.env.token` без виведення токена та
редагування `.env`. Не поширюйте токен і не додавайте файл до системи керування версіями.
У системах POSIX генератор перед записом обмежує доступ до нових і наявних файлів токенів лише власником. У Windows самостійно обмежте ACL файлу;
біти режиму POSIX не забезпечують захисту ACL у Windows.
Залежності

Тепер, коли все готово, створімо заголовок і корисне навантаження, а на їх основі — закодований токен.

```sh

npm install jsonwebtoken
npm install --save-dev @types/jsonwebtoken
```

Цей токен:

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

Підписаний за допомогою HS256

Дійсний протягом 1 години
Містить такі твердження, як sub, name, admin, iat і exp.
-2- Перевірка токена

### Також потрібно перевірити токен на сервері, щоб переконатися, що надіслане клієнтом справді дійсне. Потрібно виконати низку перевірок — від перевірки структури до перевірки дійсності. Радимо також додати перевірки на наявність користувача у вашій системі та інші.

Щоб перевірити токен, потрібно декодувати його, прочитати й почати перевірку його дійсності:

Python

**Функція**

```python
# After defining demonstrate() from the JWT lab:
claims = demonstrate()
print(claims)
```

перевіряє підпис за допомогою відкритого ключа й `demonstrate` перевіряє налаштовані твердження. Помилки перевірки спричиняють виняток.
TypeScript

**Тут потрібно викликати**

щоб отримати декодовану версію токена для подальшого аналізу. Якщо цей виклик завершується помилкою, це означає, що структура токена неправильна або він уже недійсний. `jwt.verify` ПРИМІТКА: як згадувалося раніше, потрібно виконати додаткові перевірки, щоб переконатися, що цей токен указує на користувача в нашій системі, а також що користувач має заявлені дозволи. 

```typescript
const claims = verifyToken(token);
if (!claims) throw new Error("Invalid or expired token");
```

Далі розгляньмо керування доступом на основі ролей, також відоме як RBAC.

Додавання керування доступом на основі ролей

## Ідея полягає в тому, щоб визначити різні дозволи для різних ролей. Наприклад, вважатимемо, що адміністратор може робити все, звичайний користувач може читати

й записувати, а гість може лише читати. Отже, можливі такі рівні дозволів:/Admin.Write

- User.Read 
- Guest.Read
- Ролі й області дії OAuth — не одне й те саме: система ідентифікації може зіставляти ролі з

областями дії, але в наведених прикладах перевіряються області дії, а не реалізується таке
зіставлення. Перевірка на рівні кінцевої точки застосовується до кожного запиту; для детальнішої
авторизації потрібно також перевіряти окремі операції.
Python

**Конфігурація засобу перевірки, наведена**

раніше [використовує](#-2--implement-a-middleware-for-the-server)
для всієї кінцевої точки. Змініть це `required_scopes=["Admin.Write"]` налаштування, щоб вимагати іншу область дії. Це не перевірка дозволів для окремих інструментів.
Запустіть сервер локально з перевіркою Host і Origin:

TypeScript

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

**Цей обробник HTTP у Node перевіряє токен перед переспрямуванням кожного запиту.**

Додавання керування доступом на основі ролей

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

Обробник використовує `verifyToken`, а потім перевіряє невеликий жорстко заданий список навчальних користувачів
і `User.Read` область дії. Реальному застосунку потрібні довірені дані про ідентичність
і правила авторизації, що відповідають кожній операції.

Клієнт надсилає згенерований JWT локальному обробнику:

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

Далі перевірте авторизацію для конкретного інструмента MCP.

### -3- Додайте RBAC до MCP

Авторизація також може відрізнятися залежно від інструмента, ресурсу чи промпту. У цьому
прикладі перевіряється область дії токена, а не роль безпосередньо. Система на основі ролей
також потребувала б надійного зіставлення ролей із дозволами. Python SDK надає
перевірений токен доступу в обробнику інструмента:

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

Наведений вище обробник TypeScript перевіряє `User.Read` для всієї кінцевої точки; він
не реалізує авторизацію для окремих інструментів. Додайте перевірку для конкретного запиту, перш ніж
виконувати будь-яку привілейовану операцію, замість того щоб покладатися лише на
цю перевірку кінцевої точки.

### Підсумок

Спробуйте застосувати перевірки автентифікації та області дії у наведених нижче завданнях.

## Завдання 1: створіть сервер і клієнт MCP, використовуючи облікові дані типу bearer

Тут ви застосуєте набуті знання про передавання облікових даних у заголовках.

## Розв’язання 1

[Розв’язання 1](./code/README.md)

## Завдання 2: оновіть розв’язання завдання 1, щоб використовувати JWT

Візьміть перше розв’язання, але цього разу вдоскональмо його. 

Замініть локальні фіксовані облікові дані типу bearer на JWT із вправи.

## Розв’язання 2

[Розв’язання 2](./solution/README.md)

## Виклик

Додайте перевірки області дії для кожного інструмента, як у розділі «Додайте RBAC до MCP». Для
керування доступом на основі ролей також визначте й забезпечте надійне зіставлення ролей із дозволами.

## Підсумок

У цьому уроці розглядаються автентифікація, авторизація, JSON Web Tokens (JWT),
і керування доступом на основі ролей (RBAC). Локальні приклади — це навчальні інструменти,
а не заміна засобів керування ідентичністю й авторизацією для робочих систем.

Ми створили міцну основу за допомогою власних JWT, але в міру масштабування переходимо до моделі ідентифікації, що ґрунтується на стандартах. Використання постачальника ідентифікації (IdP), як-от Entra або Keycloak, дає змогу передати довіреній платформі випуск токенів, їх перевірку та керування їхнім життєвим циклом — і зосередитися на логіці застосунку та взаємодії з користувачами.

Для цього ми підготували більш [просунутий розділ про Entra](../../05-AdvancedTopics/mcp-security-entra/README.md)

## Перевірте, що ви засвоїли

1. Чим відрізняються автентифікація й авторизація?
2. Чи означає наявність токена, що викликач може використовувати будь-який інструмент?

Автентифікація встановлює, хто є викликачем. Авторизація визначає, що
йому дозволено робити. Перевіряйте авторизацію для кожного інструмента: сам токен не
надає доступу до всіх операцій.

## Що далі

- Далі: [OAuth для MCP](../../05-AdvancedTopics/mcp-oauth2-demo/README.md),
  потім [безпека Microsoft Entra](../../05-AdvancedTopics/mcp-security-entra/README.md).
- Необов’язково: [Налаштуйте інші хости MCP](../12-mcp-hosts/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Відмова від відповідальності**:
Цей документ було перекладено за допомогою сервісу штучного інтелекту для перекладу [Co-op Translator](https://github.com/Azure/co-op-translator). Хоча ми прагнемо до точності, будь ласка, майте на увазі, що автоматичні переклади можуть містити помилки або неточності. Оригінальний документ рідною мовою слід вважати авторитетним джерелом. Для критично важливої інформації рекомендується професійний людський переклад. Ми не несемо відповідальності за будь-які непорозуміння або неправильні тлумачення, що виникли внаслідок використання цього перекладу.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->