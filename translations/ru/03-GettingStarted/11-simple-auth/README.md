# Простая аутентификация

Этот урок рассчитан на [спецификацию MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Уровень:** Средний. **Планируемое время:** 60–120 минут, без учёта настройки.
**Предварительное условие:** [Безопасность MCP](../../02-Security/README.md) и работающий
локальный сервер MCP.

**Последовательность:** [Предыдущий: Безопасность MCP](../../02-Security/README.md) |
[Далее: OAuth для MCP](../../05-AdvancedTopics/mcp-oauth2-demo/README.md).

В этом уроке рассматриваются учётные данные и проверка токенов перед уроком
по OAuth. Сервер авторизации выдаёт токены доступа; сервер MCP — это
сервер ресурсов, который проверяет их перед предоставлением доступа. Для примера на Python
требуется внешний издатель токенов. В примерах TypeScript используются локальные учебные
учётные данные; это не полноценная реализация OAuth.

## Что подразумевается под аутентификацией?

Auth — сокращение от authentication и authorization (аутентификация и авторизация). Идея в том, что нужно выполнить две задачи:

- **Аутентификация** устанавливает личность вызывающей стороны.
- **Авторизация**, определяет, должен ли пользователь иметь доступ к запрошенным ресурсам, например к этим заказам или товарам, а также разрешено ли ему читать содержимое, но не удалять его.

## Учётные данные: как система узнаёт, кто мы

Клиент предъявляет серверу учётные данные. Например, это может быть пароль,
ключ API или токен доступа. Ключ API или токен носителя не обязательно идентифицирует
конкретного человека.

Для этого данные передаются в заголовке с названием «Authorization», например так:

```http
Authorization: Bearer secret123
```

Здесь показаны учётные данные носителя в учебном примере, а не HTTP-аутентификация Basic. Для Basic используется другой формат заголовка, `Authorization: Basic <base64(username:password)>`. Никогда не вставляйте секреты ни одного из этих типов напрямую в код реального приложения. Общий порядок работы выглядит так:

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
SDK для проверки токенов, выданных издателем, и требования к `Admin.Write` области действия.
Также проверяется, что запрос без учётных данных получает ответ 401 с запросом аутентификации.
В [упражнении с клиентом TypeScript](#-3--send-web-request-with-credential-via-header)
на учебный локальный сервер отправляется токен носителя.

Для базового примера на Python требуется `mcp:read` ; запросите токен с
областью действия, требуемой запущенным сервером.

Сервер отклоняет отсутствующие или недействительные учётные данные с кодом 401. Если действительные учётные данные
не дают нужных разрешений, сервер может вернуть 403.

## Упражнение: реализуем аутентификацию

Давайте применим наши знания на практике. Вот план:

Сервер

- Создайте веб-сервер и экземпляр MCP.
- Реализуйте промежуточное ПО для сервера.

Клиент 

- Отправьте веб-запрос, передав учётные данные в заголовке.

### -1- Создайте веб-сервер и экземпляр MCP

> [!NOTE]
> В примерах TypeScript используется модульный SDK 2.4.0 с аутентифицированными,
> самодостаточными `2026-07-28` запросами. Рукопожатия инициализации
> и идентификатора сеанса протокола нет. См.
> [Что изменилось в MCP: спецификация 2026-07-28](../../01-CoreConcepts/mcp-2026-07-28.md).

На первом шаге нужно создать экземпляр веб-сервера и сервер MCP.

**Python**

Создайте сервер MCP с интерфейсами аутентификации SDK Python 2.3.0
и запустите его HTTP-приложение без состояния. Следуйте инструкциям по
[настройке базового примера](./code/basic/python/README.md) или
[настройке решения](./solution/python/README.md) в отдельной среде.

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
- Регистрируем инструмент часов и запускаем сервер на loopback-интерфейсе с проверками Host и Origin.

**TypeScript**

Здесь мы создаём экземпляр сервера MCP.

```typescript
import { createMcpHandler, McpServer } from "@modelcontextprotocol/server";
import { toNodeHandler } from "@modelcontextprotocol/node";
```

Используйте `createMcpHandler` для создания нового сервера для каждого запроса. Выполняйте аутентификацию до передачи запроса в `toNodeHandler`; не храните транспортные объекты сеансов:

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

### -2- Реализуйте промежуточное ПО для сервера

Слой аутентификации проверяет заголовок `Authorization` перед тем, как запрос
сможет получить список инструментов, прочитать ресурс или вызвать другую функцию MCP. SDK Python
предоставляет этот слой; в примере TypeScript выполняется собственная локальная проверка токена.

**Python**

SDK предоставляет слой аутентификации. Пока сервер работает, проверьте
запрос без заголовка `Authorization` :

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

Здесь мы отправляем сообщение 401 Unauthorized, поскольку клиент не прошёл аутентификацию.

Недействительные учётные данные также должны приводить к ответу 401 Unauthorized. Действительные учётные данные
без нужных разрешений могут привести к ответу 403 Forbidden. Настройте проверяющий компонент SDK:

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
((набора веб-ключей JSON)):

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

Описанный выше HTTP-сервер Node проверяет учётные данные перед передачей запросов дальше.

Нам нужно:

- Обратиться к переменной запроса, чтобы проверить переданные учётные данные в `Authorization` свойстве.
- Проверить учётные данные и, если они действительны, продолжить обработку запроса клиента MCP (например, получить список инструментов, прочитать ресурс или выполнить другую операцию MCP).

Для начала потребуем учебный токен на стороне сервера при запуске:

```typescript
const token = process.env.MCP_TOKEN;
if (!token) throw new Error("Set MCP_TOKEN before starting the server");
```

Затем сравним учётные данные запроса и отклоним отсутствующие или недействительные:

```typescript
const supplied = Buffer.from(req.headers.authorization ?? "");
if (supplied.length !== expected.length || !timingSafeEqual(supplied, expected)) {
  res.writeHead(401, { "WWW-Authenticate": 'Bearer realm="local-mcp-lesson"' }).end("Unauthorized");
  return;
}
```

Недействительные учётные данные приводят к ответу 401. Если действительные учётные данные не дают достаточных разрешений для операции, возвращается 403.

Принятый запрос передаётся обработчику MCP:

```typescript
// Only authenticated requests reach this adapter.
await handler(req, res);
```

Мы настроили веб-сервер так, чтобы он принимал промежуточное ПО для проверки учётных данных, которые, надеемся, отправляет клиент. А как насчёт самого клиента?

### -3- Отправьте веб-запрос с учётными данными в заголовке

Нужно убедиться, что клиент передаёт учётные данные в заголовке. Поскольку для этого мы собираемся использовать клиент MCP, нужно разобраться, как это сделать.

**Python**

Клиенту нужно передать заголовок с учётными данными, например так:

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

Обратите внимание, как мы заполняем `headers` свойство HTTP-клиента, например так `headers={"Authorization": f"Bearer {token}"}`. В Python SDK 2.x заголовки, тайм-ауты и аутентификация настраиваются в объекте `httpx2.AsyncClient` который передаётся в `streamable_http_client`.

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

Выше видно, что нам нужно было создать объект `options` и поместить заголовки в свойство `requestInit` .

ВАЖНО: как улучшить эту реализацию? Во-первых, передавать учётные данные таким образом довольно рискованно, если у вас как минимум нет HTTPS. Даже в этом случае учётные данные могут украсть, поэтому нужна система, позволяющая легко отзывать токены и выполнять дополнительные проверки: например, откуда в мире поступает запрос и не происходит ли он слишком часто ((поведение, похожее на поведение бота)). Кратко говоря, здесь нужно учитывать множество факторов. 

Этот локальный пример — отправная точка для обучения, а не проектирование
производственной аутентификации. Далее рассмотрим формат JSON Web Token ((JWT)) и
дополнительные проверки, необходимые при работе с токенами.

## JSON Web Token (JWT)

JWT содержит утверждения и часто подписывается, чтобы получатель мог проверить его
целостность. Сам по себе JWT не аутентифицирует вызывающую сторону и не гарантирует безопасную
авторизацию:

- **Проверяйте перед использованием.** Проверяйте подпись, разрешённый алгоритм, издателя,
  аудиторию, срок действия и любые другие утверждения, предусмотренные вашей политикой. Декодирование токена
  не является проверкой.
- **Ограничивайте доступ.** Проверяйте области действия или роли для каждой операции. Утверждения не
  обеспечивают автоматическое применение разрешений, а подписанные данные не обязательно
  зашифрованы.
- **Защищайте учётные данные.** Используйте HTTPS вне локального loopback-интерфейса, не передавайте
  токены другим и выбирайте срок действия, подходящий для приложения.
- **Предусмотрите отзыв.** Самостоятельно содержащий данные токен не обеспечивает автоматически
  отзыв или интроспекцию. Для этого нужна поддержка со стороны системы идентификации
  и сервера ресурсов.

Поставщики удостоверений могут выдавать токены в рамках потоков OAuth и OpenID Connect.
В этом локальном упражнении показан механизм работы токенов, а не полный поток OAuth.

## Изучение проверки JWT

Итак, если посмотреть на необходимые изменения в общих чертах, нужно:

- **Научиться создавать JWT** и подготавливать его к передаче от клиента серверу.
- **Проверять JWT**, и в случае успеха предоставлять клиенту доступ к нашим ресурсам.
- **Безопасное хранение токенов**. Как хранить этот токен.
- **Защита маршрутов**. Нужно защитить маршруты и, в нашем случае, определённые функции MCP.
- **Рассмотреть обновление токенов**. В производственной системе идентификации могут выдаваться и обновляться
  токены обновления; в этом локальном упражнении такой поток не реализован.

### -1- Создание JWT

Для начала рассмотрим части, из которых состоит JWT:

- **заголовок**, используемый алгоритм и тип токена.
- **полезная нагрузка**, утверждения, например sub (— пользователь или сущность, представляемая токеном. В сценарии аутентификации это обычно идентификатор пользователя), exp (— срок действия токена) role (— роль)
- **подпись**, — подписанная секретным или закрытым ключом.

Для этого нужно сформировать заголовок и полезную нагрузку, а затем создать закодированный токен.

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

- Подписали токен с помощью RS256 и сгенерированного закрытого ключа RSA.
- Добавили утверждения issuer, audience, subject, client ID, scope, времени выпуска и срока действия,
  а затем проверили токен соответствующим открытым ключом.

**TypeScript**

Здесь нам понадобятся зависимости, которые помогут создать JWT.
Следуйте [руководству по настройке решения TypeScript](./solution/typescript/README.md) для выполнения
настройки. Генератор заменяет `.env.token` и не выводит токен, не изменяя
файл `.env`. Не передавайте токен другим и не добавляйте файл в систему контроля версий.
В системах POSIX генератор перед записью ограничивает доступ к новым и существующим файлам токенов только владельцем.
В Windows самостоятельно настройте ACL файла;
биты режима POSIX не обеспечивают защиту ACL в Windows.

Зависимости

```sh

npm install jsonwebtoken
npm install --save-dev @types/jsonwebtoken
```

Теперь, когда всё готово, давайте создадим заголовок и полезную нагрузку, а затем на их основе — закодированный токен.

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

Подписан с помощью HS256
Действителен в течение 1 часа
Содержит такие утверждения, как sub, name, admin, iat и exp.

### -2- Проверка токена

Нужно также проверять токен на сервере, чтобы убедиться, что полученные от клиента данные действительно действительны. Здесь следует выполнить множество проверок — от проверки структуры до проверки срока действия. Рекомендуем также добавить другие проверки: например, убедиться, что пользователь есть в вашей системе.

Чтобы проверить токен, нужно декодировать его, прочитать содержимое и затем проверить его действительность:

**Python**

```python
# After defining demonstrate() from the JWT lab:
claims = demonstrate()
print(claims)
```

Функция `demonstrate` проверяет подпись с помощью открытого ключа и
проверяет настроенные утверждения. При неудачной проверке возникает исключение.

**TypeScript**

Здесь нужно вызвать `jwt.verify` чтобы получить декодированную версию токена для дальнейшего анализа. Если вызов завершается ошибкой, значит, структура токена неверна или срок его действия истёк. 

```typescript
const claims = verifyToken(token);
if (!claims) throw new Error("Invalid or expired token");
```

ПРИМЕЧАНИЕ: как уже говорилось, следует выполнить дополнительные проверки, чтобы убедиться, что токен соответствует пользователю в нашей системе и у этого пользователя есть заявленные разрешения.

Далее рассмотрим управление доступом на основе ролей, или RBAC.

## Добавление управления доступом на основе ролей

Идея в том, что разные роли должны иметь разные разрешения. Например, администратор может выполнять любые действия, обычный пользователь — читать и/писать, а гость — только читать. Таким образом, возможны следующие уровни разрешений:

- Admin.Write 
- User.Read
- Guest.Read

Роли и области действия OAuth — не одно и то же: система идентификации может сопоставлять роли
с областями действия, но в следующих примерах проверяются области действия, а не реализуется такое
сопоставление. Проверка на уровне конечной точки применяется к каждому запросу; для более точной
авторизации также нужно проверять отдельные операции.

**Python**

В [описанной ранее конфигурации проверяющего компонента](#-2--implement-a-middleware-for-the-server)
используется `required_scopes=["Admin.Write"]` для всей конечной точки. Измените этот параметр
так, чтобы требовалась другая область действия. Это не проверка разрешений для каждого инструмента.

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

Этот обработчик HTTP в Node проверяет токен перед передачей каждого запроса.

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

Обработчик использует `verifyToken`, а затем проверяет небольшой жестко заданный список учебных пользователей
и `User.Read` область действия. Для реального приложения нужны достоверные данные об идентичности
и правила авторизации, соответствующие каждой операции.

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

Авторизация также может различаться в зависимости от инструмента, ресурса или запроса. В этом
примере проверяется область действия токена, а не непосредственно роль. Система на основе ролей
также потребует надежного сопоставления ролей с разрешениями. Python SDK предоставляет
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

Обработчик на TypeScript выше проверяет `User.Read` для всей конечной точки; он
не реализует авторизацию для отдельных инструментов. Перед выполнением
любой операции с привилегиями добавьте проверку для конкретного запроса, а не полагайтесь
только на эту проверку конечной точки.

### Итоги

Попробуйте применить проверки аутентификации и области действия в заданиях ниже.

## Задание 1. Создайте сервер и клиент MCP с использованием учетных данных типа Bearer

Здесь вы примените полученные знания о передаче учетных данных в заголовках.

## Решение 1

[Решение 1](./code/README.md)

## Задание 2. Обновите решение из задания 1, добавив JWT

Возьмите первое решение, но на этот раз улучшите его. 

Замените локальные фиксированные учетные данные типа Bearer упражнением с JWT.

## Решение 2

[Решение 2](./solution/README.md)

## Задание со звездочкой

Добавьте проверки области действия для отдельных инструментов, как в разделе «Добавление RBAC в MCP». Для
управления доступом на основе ролей также определите и применяйте надежное сопоставление ролей с разрешениями.

## Краткое содержание

В этом уроке рассматриваются аутентификация, авторизация, JSON Web Tokens (JWT),
и управление доступом на основе ролей (RBAC). Локальные примеры — это учебные инструменты,
а не замена производственным средствам управления идентификацией и авторизацией.

Мы заложили прочную основу с помощью собственных JWT, но по мере масштабирования переходим к модели идентификации на основе стандартов. Использование поставщика удостоверений, например Entra или Keycloak, позволяет передать выпуск и проверку токенов, а также управление их жизненным циклом надежной платформе — и сосредоточиться на логике приложения и удобстве пользователей.

Для этого у нас есть более [продвинутая глава по Entra](../../05-AdvancedTopics/mcp-security-entra/README.md)

## Проверьте свои знания

1. В чем разница между аутентификацией и авторизацией?
2. Означает ли наличие токена, что вызывающая сторона может вызывать любой инструмент?

Аутентификация устанавливает, кто является вызывающей стороной. Авторизация определяет, что
может делать эта сторона. Проверяйте авторизацию для каждого инструмента: один лишь токен не
предоставляет доступ ко всем операциям.

## Что дальше

- Далее: [OAuth для MCP](../../05-AdvancedTopics/mcp-oauth2-demo/README.md),
  затем [безопасность Microsoft Entra](../../05-AdvancedTopics/mcp-security-entra/README.md).
- Дополнительно: [Настройка других хостов MCP](../12-mcp-hosts/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Отказ от ответственности**:
Этот документ был переведен с использованием сервиса машинного перевода [Co-op Translator](https://github.com/Azure/co-op-translator). Несмотря на наши усилия по обеспечению точности, имейте в виду, что автоматический перевод может содержать ошибки или неточности. Оригинальный документ на его исходном языке следует считать авторитетным источником. Для получения критически важной информации рекомендуется обратиться к профессиональному человеческому переводу. Мы не несем ответственности за любые недоразумения или неправильные толкования, возникшие в результате использования этого перевода.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->