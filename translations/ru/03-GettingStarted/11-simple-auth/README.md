# Простая аутентификация

Этот урок посвящён [спецификации MCP от 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Уровень:** средний. **Планируемая продолжительность:** 60–120 минут, без учёта настройки.
**Предварительные требования:** [безопасность MCP](../../02-Security/README.md) и работающий
локальный сервер MCP.

**Путь обучения:** [Предыдущий урок: безопасность MCP](../../02-Security/README.md) |
[Следующий урок: OAuth для MCP](../../05-AdvancedTopics/mcp-oauth2-demo/README.md).

В этом уроке, перед уроком об OAuth, рассматриваются учётные данные и проверка токенов.
Сервер авторизации выдаёт токены доступа; сервер MCP выступает в роли сервера
ресурсов и проверяет их, прежде чем предоставить доступ. Для примера на Python
требуется внешний издатель токенов. В примерах на TypeScript используются локальные
учебные учётные данные, поэтому это не полноценная реализация OAuth.

## Что мы подразумеваем под аутентификацией?

Аутентификация и авторизация — это два разных процесса. Идея в том, что нам нужно сделать две вещи:

- **Аутентификация** устанавливает личность вызывающей стороны.
- **Авторизация** — это процесс определения, должен ли пользователь иметь доступ к запрошенным ресурсам, например к этим заказам или товарам, а также разрешено ли ему, например, читать содержимое, но не удалять его.

## Учётные данные: как сообщить системе, кто мы

Клиент предъявляет серверу учётные данные. Например, это может быть пароль, ключ
API или токен доступа. Ключ API или токен Bearer не обязательно идентифицирует
конкретного человека.

Для этого учётные данные передаются в заголовке с названием «Authorization», например так:

```http
Authorization: Bearer secret123
```

Здесь показаны учётные данные Bearer в упрощённом примере, а не HTTP-аутентификация Basic. В Basic используется другой формат заголовка: `Authorization: Basic <base64(username:password)>`. В реальном приложении никогда не зашивайте в код секреты ни одного из этих типов. Общий процесс работает следующим образом:

Пользователь запрашивает данные у клиента. Клиент отправляет запрос и свои
учётные данные серверу. Сервер либо возвращает данные, либо отвечает кодом
401, если учётные данные недействительны.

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

Слой аутентификации проверяет учётные данные до запуска обработчика MCP.
В [упражнении на Python](#-2--implement-a-middleware-for-the-server) настраивается
SDK для проверки токенов, выданных издателем, и требования области действия `Admin.Write`.
Также проверяется, что запрос без учётных данных получает ответ с кодом 401.
В [упражнении с клиентом на TypeScript](#-3--send-web-request-with-credential-via-header)
на локальный учебный сервер отправляется токен Bearer.

Для базового примера на Python вместо этого требуется `mcp:read`; запросите токен с
областью действия, необходимой для работающего у вас сервера.

Сервер отвечает кодом 401, если учётные данные отсутствуют или недействительны. Если
учётные данные действительны, но у пользователя нет разрешения, сервер может вернуть 403.

## Упражнение: реализуем аутентификацию

Давайте применим наши знания на практике. Вот план:

Сервер

- Создать веб-сервер и экземпляр MCP.
- Реализовать промежуточное ПО для сервера.

Клиент 

- Отправить веб-запрос с учётными данными в заголовке.

### -1- Создаём веб-сервер и экземпляр MCP

> [!NOTE]
> В примерах на TypeScript используется модульный SDK 2.4.0 с аутентифицированными,
> автономными запросами `2026-07-28`. Инициализационное рукопожатие
> и идентификатор сеанса протокола не используются. См.
> [Что изменилось в MCP: спецификация от 2026-07-28](../../01-CoreConcepts/mcp-2026-07-28.md).

Для начала нам нужно создать экземпляр веб-сервера и сервер MCP.

**Python**

Создайте сервер MCP с помощью интерфейсов аутентификации Python SDK 2.3.0
и запустите его приложение HTTP без сохранения состояния. Следуйте инструкциям
по [настройке базового примера](./code/basic/python/README.md) или
[настройке решения](./solution/python/README.md) в отдельном окружении.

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

В этом коде мы:

- Настраиваем проверяющий компонент, обязательную область действия и метаданные защищённого ресурса.
- Регистрируем инструмент для работы с часами и запускаем сервер на loopback с проверкой Host и Origin.

**TypeScript**

Здесь мы создаём экземпляр сервера MCP.

```typescript
import { createMcpHandler, McpServer } from "@modelcontextprotocol/server";
import { toNodeHandler } from "@modelcontextprotocol/node";
```

Используйте `createMcpHandler`, чтобы создавать новый сервер для каждого запроса. Перед передачей запроса в `toNodeHandler` выполните аутентификацию; не сохраняйте транспорты сеансов:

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

Обработчик обслуживает современный HTTP с обработкой каждого запроса отдельно. Он не инициализирует сеансы и не открывает отдельные потоки GET.

Далее проверим входящие учётные данные до обработки запросов MCP.

### -2- Реализуем промежуточное ПО для сервера

Слой аутентификации проверяет заголовок `Authorization` до того, как запрос
сможет перечислить инструменты, прочитать ресурс или обратиться к другой функции MCP. В Python SDK
этот слой встроен; в примере на TypeScript выполняется собственная локальная проверка токена.

**Python**

Слой аутентификации предоставляет SDK. Когда сервер запущен, проверьте
запрос без заголовка `Authorization`:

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

Здесь мы отправляем сообщение 401 Unauthorized, так как клиент не прошёл аутентификацию.

Недействительные учётные данные также должны приводить к ответу 401 Unauthorized. Для действительных
учётных данных без необходимых разрешений возможен ответ 403 Forbidden. Настройте проверяющий компонент SDK:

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

Реализация `JWTVerifier` в решении проверяет издателя,
аудиторию, подпись, срок действия и обязательные утверждения с помощью JWKS издателя
(набора веб-ключей JSON):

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

Не храните учётные данные в исходном коде; задавайте доверенного издателя и
его ключи через доверенную конфигурацию развёртывания.

**TypeScript**

Приведённый выше HTTP-сервер Node проверяет учётные данные до передачи запросов дальше.

Нам нужно:

- Обратиться к переменной запроса и проверить переданные учётные данные в свойстве `Authorization`.
- Проверить учётные данные и, если они действительны, продолжить обработку запроса и позволить запросу MCP от клиента выполнить нужное действие (например, перечислить инструменты, прочитать ресурс или выполнить другую операцию MCP).

Сначала при запуске задайте серверный учебный токен:

```typescript
const token = process.env.MCP_TOKEN;
if (!token) throw new Error("Set MCP_TOKEN before starting the server");
```

Затем сравните учётные данные из запроса и отклоните его, если они отсутствуют или недействительны:

```typescript
const supplied = Buffer.from(req.headers.authorization ?? "");
if (supplied.length !== expected.length || !timingSafeEqual(supplied, expected)) {
  res.writeHead(401, { "WWW-Authenticate": 'Bearer realm="local-mcp-lesson"' }).end("Unauthorized");
  return;
}
```

При недействительных учётных данных возвращается 401. Если учётные данные действительны, но разрешений недостаточно для выполнения операции, возвращается 403.

Принятый запрос передаётся обработчику MCP:

```typescript
// Only authenticated requests reach this adapter.
await handler(req, res);
```

Мы настроили веб-сервер так, чтобы промежуточное ПО проверяло учётные данные, которые, как мы надеемся, отправляет нам клиент. А что насчёт самого клиента?

### -3- Отправляем веб-запрос с учётными данными в заголовке

Нужно убедиться, что клиент передаёт учётные данные в заголовке. Поскольку для этого мы будем использовать клиент MCP, нужно выяснить, как это сделать.

**Python**

Для клиента нужно передать заголовок с нашими учётными данными, например так:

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

Обратите внимание, как мы заполняем свойство `headers` HTTP-клиента: `headers={"Authorization": f"Bearer {token}"}`. В Python SDK 2.x заголовки, тайм-ауты и аутентификацию настраивают у объекта `httpx2.AsyncClient`, который передаётся в `streamable_http_client`.

**TypeScript**

Это можно сделать в два шага:

1. Заполнить объект конфигурации нашими учётными данными.
2. Передать объект конфигурации транспорту.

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

Как видно из примера выше, нам нужно было создать объект `options` и поместить заголовки в свойство `requestInit`.

ВАЖНО: Как же улучшить эту реализацию? У текущего варианта есть несколько проблем. Прежде всего, передавать учётные данные таким образом довольно рискованно, если как минимум не использовать HTTPS. Но даже в этом случае учётные данные могут украсть, поэтому нужна система, в которой можно легко отзывать токены и выполнять дополнительные проверки: например, откуда в мире пришёл запрос и не поступают ли запросы слишком часто (как при поведении бота). Иными словами, нужно учитывать множество факторов.

Этот локальный пример — лишь отправная точка для обучения, а не готовая для производства
схема аутентификации. Далее изучите формат JSON Web Token (JWT) и
дополнительные проверки, необходимые для системы на основе токенов.

## JSON Web Token (JWT)

JWT содержит утверждения и часто подписывается, чтобы получатель мог проверить его
целостность. Сам по себе JWT не аутентифицирует вызывающую сторону и не гарантирует
безопасную авторизацию:

- **Проверяйте перед использованием.** Проверяйте подпись, допустимый алгоритм, издателя,
  аудиторию, срок действия и все другие утверждения, необходимые согласно вашей политике. Декодирование токена
  не является проверкой.
- **Ограничивайте доступ.** Проверяйте области действия или роли для каждой операции. Утверждения
  не обеспечивают автоматическое применение разрешений, а подписанные данные не обязательно
  зашифрованы.
- **Защищайте учётные данные.** За пределами локального loopback используйте HTTPS, не передавайте
  токены другим и выбирайте короткий срок действия, подходящий для приложения.
- **Предусмотрите отзыв.** Автономный токен не обеспечивает автоматический отзыв
  или интроспекцию. Для этого нужна поддержка системы идентификации
  и сервера ресурсов.

Поставщики идентификационных данных могут выдавать токены в рамках потоков OAuth и OpenID Connect.
Это локальное упражнение демонстрирует работу токенов, а не полный поток OAuth.

## Изучаем проверку JWT

Итак, на общем уровне нам нужно:

- **Научиться создавать JWT-токен** и подготавливать его к отправке с клиента на сервер.
- **Проверять JWT-токен** и при успешной проверке предоставлять клиенту доступ к нашим ресурсам.
- **Обеспечивать безопасное хранение токена**. Решить, как мы будем хранить этот токен.
- **Защищать маршруты**. Нам нужно защитить маршруты, а в нашем случае — маршруты и отдельные функции MCP.
- **Учитывать продление токена**. В производственной системе идентификации могут выдаваться и
  обновляться токены обновления; это локальное упражнение не реализует такой поток.

### -1- Создаём JWT-токен

Для начала рассмотрим части JWT-токена:

- **заголовок** — используемый алгоритм и тип токена.
- **полезная нагрузка** — утверждения, такие как sub (пользователь или сущность, представляемые токеном; в сценарии аутентификации это обычно идентификатор пользователя), exp (срок действия) и role (роль).
- **подпись** — создаётся с помощью секретного или закрытого ключа.

Для этого нам нужно сформировать заголовок и полезную нагрузку, а затем закодировать токен.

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

В приведённом выше коде мы:

- Подписали токен с помощью RS256 и созданного закрытого ключа RSA.
- Добавили утверждения об издателе, аудитории, субъекте, идентификаторе клиента, области действия, времени
  выпуска и сроке действия, а затем проверили токен соответствующим открытым ключом.

**TypeScript**

Для создания JWT-токена нам понадобятся некоторые зависимости.
Следуйте [руководству по настройке решения на TypeScript](./solution/typescript/README.md).
Генератор заменяет `.env.token`, не выводя токен и не изменяя
`.env`. Не передавайте токен другим и не коммитьте этот файл.
В POSIX-системах генератор ограничивает доступ к новым и уже существующим файлам токенов
только их владельцем перед записью. В Windows самостоятельно ограничьте ACL файла;
биты режима POSIX не обеспечивают защиту с помощью ACL Windows.

Зависимости

```sh

npm install jsonwebtoken
npm install --save-dev @types/jsonwebtoken
```

Теперь, когда всё готово, давайте создадим заголовок и полезную нагрузку и с их помощью сформируем закодированный токен.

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

Этот токен:

Подписан с использованием HS256
Действителен в течение 1 часа
Содержит такие утверждения, как sub, name, admin, iat и exp.

### -2- Проверяем токен

Нам также нужно проверять токен. Это следует делать на сервере, чтобы убедиться, что отправленный клиентом токен действительно действителен. Нужно выполнить множество проверок: от проверки структуры до проверки срока действия. Также рекомендуется дополнительно проверить, есть ли пользователь в вашей системе, и выполнить другие проверки.

Чтобы проверить токен, нужно декодировать его, чтобы прочитать, а затем приступить к проверке его действительности:

**Python**

```python
# After defining demonstrate() from the JWT lab:
claims = demonstrate()
print(claims)
```

Функция `demonstrate` проверяет подпись с помощью открытого ключа и
заданные утверждения. При ошибках проверки возникает исключение.

**TypeScript**

Здесь нужно вызвать `jwt.verify`, чтобы получить декодированную версию токена для дальнейшего анализа. Если вызов завершается ошибкой, это означает, что структура токена некорректна или срок его действия истёк.

```typescript
const claims = verifyToken(token);
if (!claims) throw new Error("Invalid or expired token");
```

ПРИМЕЧАНИЕ: как упоминалось ранее, нужно выполнить дополнительные проверки, чтобы убедиться, что токен указывает на пользователя в нашей системе и что у пользователя есть заявленные в токене права.

Далее рассмотрим управление доступом на основе ролей, также известное как RBAC.

## Добавляем управление доступом на основе ролей

Идея в том, чтобы определить разные разрешения для разных ролей. Например, мы считаем, что администратор может делать всё, обычный пользователь может читать и записывать, а гость — только читать. Вот несколько возможных уровней разрешений:

- Admin.Write 
- User.Read
- Guest.Read

Роли и области действия OAuth — не одно и то же: система идентификации может сопоставлять роли
областям действия, однако в следующих примерах проверяются области действия, а не реализуется такое
сопоставление. Проверка на уровне конечной точки применяется к каждому запросу; для более точной авторизации
нужно также проверять отдельные операции.

**Python**

В [предыдущей конфигурации проверяющего компонента](#-2--implement-a-middleware-for-the-server)
используется `required_scopes=["Admin.Write"]` для всей конечной точки. Измените эту
настройку, чтобы требовать другую область действия. Это не проверка разрешений для каждого инструмента.

Запустите сервер локально с проверкой Host и Origin:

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

Этот обработчик HTTP в Node проверяет токен перед передачей каждого запроса дальше.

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

Обработчик использует `verifyToken`, затем проверяет небольшой жестко заданный список
пользователей для обучения и область действия `User.Read`. Реальному приложению нужны доверенные данные
о личности и правила авторизации, соответствующие каждой операции.

Клиент отправляет созданный им JWT локальному обработчику:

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

Теперь проверьте авторизацию для конкретного инструмента MCP.

### -3- Добавление RBAC в MCP

Авторизация также может различаться в зависимости от инструмента, ресурса или промпта. В этом
примере проверяется область действия токена, а не непосредственно роль. Система на основе ролей также
потребует доверенного сопоставления ролей и разрешений. Python SDK предоставляет
проверенный токен доступа в обработчике инструмента:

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

Приведенный выше обработчик TypeScript проверяет `User.Read` для всего конечного узла; он
не реализует авторизацию для отдельных инструментов. Добавьте проверку для конкретного запроса перед
выполнением любой привилегированной операции, а не полагайтесь только на проверку
конечного узла.

### Подводя итоги

Попробуйте применить проверки аутентификации и области действия в заданиях ниже.

## Задание 1: Создайте сервер и клиент MCP, используя учетные данные типа bearer

Здесь вы примените изученный материал о передаче учетных данных через заголовки.

## Решение 1

[Решение 1](./code/README.md)

## Задание 2: Обновите решение из задания 1, чтобы использовать JWT

Возьмите первое решение, но на этот раз давайте его улучшим.

Замените локальные фиксированные учетные данные типа bearer на JWT из упражнения.

## Решение 2

[Решение 2](./solution/README.md)

## Задача повышенной сложности

Добавьте проверки области действия для каждого инструмента, как в разделе «Добавление RBAC в MCP». Для управления
доступом на основе ролей также определите и обеспечьте соблюдение доверенного сопоставления ролей и разрешений.

## Итоги

В этом уроке рассматриваются аутентификация, авторизация, JSON Web Tokens (JWT)
и управление доступом на основе ролей (RBAC). Локальные примеры предназначены для обучения
и не заменяют производственные средства управления идентификацией и авторизацией.

Мы заложили надежную основу с помощью пользовательских JWT, но по мере масштабирования переходим к модели идентификации, основанной на стандартах. Использование поставщика удостоверений (IdP), например Entra или Keycloak, позволяет передать выпуск, проверку и управление жизненным циклом токенов доверенной платформе — и сосредоточиться на логике приложения и взаимодействии с пользователями.

Для этого у нас есть более [продвинутая глава об Entra](../../05-AdvancedTopics/mcp-security-entra/README.md)

## Проверьте свои знания

1. В чем разница между аутентификацией и авторизацией?
2. Означает ли наличие токена, что вызывающий субъект может использовать каждый инструмент?

Аутентификация устанавливает личность вызывающего субъекта. Авторизация определяет, что
этот субъект может делать. Проверяйте авторизацию для каждого инструмента: одного токена недостаточно,
чтобы предоставить доступ ко всем операциям.

## Что дальше

- Далее: [OAuth для MCP](../../05-AdvancedTopics/mcp-oauth2-demo/README.md),
  затем [безопасность Microsoft Entra](../../05-AdvancedTopics/mcp-security-entra/README.md).
- Дополнительно: [Настройте другие узлы MCP](../12-mcp-hosts/README.md).


---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Отказ от ответственности**:
Этот документ был переведен с использованием сервиса машинного перевода [Co-op Translator](https://github.com/Azure/co-op-translator). Несмотря на наши усилия по обеспечению точности, имейте в виду, что автоматический перевод может содержать ошибки или неточности. Оригинальный документ на его исходном языке следует считать авторитетным источником. Для получения критически важной информации рекомендуется обратиться к профессиональному человеческому переводу. Мы не несем ответственности за любые недоразумения или неправильные толкования, возникшие в результате использования этого перевода.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->