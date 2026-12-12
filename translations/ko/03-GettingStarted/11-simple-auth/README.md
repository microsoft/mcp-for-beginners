# 간단한 인증

이 강의는 [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**수준:** 중급. **예상 소요 시간:** 설정 시간 제외 60~120분.
**선수 학습:** [MCP 보안](../../02-Security/README.md) 및 실행 중인
로컬 MCP 서버.

**학습 경로:** [이전: MCP 보안](../../02-Security/README.md) |
[다음: MCP용 OAuth](../../05-AdvancedTopics/mcp-oauth2-demo/README.md).

이 강의에서는 OAuth
강의에 앞서 자격 증명과 토큰 유효성 검사를 소개합니다. 권한 부여 서버는 액세스 토큰을 발급하며, MCP 서버는 리소스 서버로서 액세스를 허용하기 전에 토큰을 검증합니다. Python 예제에는 외부 발급자가 필요합니다. TypeScript 예제는 교육용 로컬 자격 증명을 사용하며
완전한 OAuth 구현은 아닙니다.
TypeScript 예제는 교육용 로컬
자격 증명이며 완전한 OAuth 구현은 아닙니다.

## 인증이란 무엇을 의미할까요?

Auth는 authentication(인증)과 authorization(권한 부여)의 줄임말입니다. 여기에는 두 가지 작업이 필요합니다.

- <strong>인증</strong> 호출자의 신원을 확인합니다.
- **권한 부여**, 사용자가 요청한 특정 리소스(예: 특정 주문이나 제품)에 액세스할 수 있는지, 예를 들어 콘텐츠를 읽을 수는 있지만 삭제할 수는 없는지 확인하는 과정입니다.

## 자격 증명: 시스템에 자신이 누구인지 알리는 방법

클라이언트는 서버에 자격 증명을 제시합니다. 예를 들어 비밀번호, API
키 또는 액세스 토큰이 있습니다. API 키나 bearer 토큰이 반드시
특정 개인의 신원을 식별하는 것은 아닙니다.

다음과 같이 "Authorization"이라는 헤더를 통해 전송합니다.

```http
Authorization: Bearer secret123
```

이 예제는 단순화된 예시에서 bearer 자격 증명을 보여 줍니다. HTTP Basic 인증이 아닙니다. Basic 인증은 다른 형식의 헤더를 사용합니다 `Authorization: Basic <base64(username:password)>`. 실제 애플리케이션에서는 어떤 유형의 비밀 값도 코드에 직접 입력하지 마세요. 전체 흐름은 다음과 같습니다.

사용자가 클라이언트에 데이터를 요청합니다. 클라이언트는 요청과
자격 증명을 서버에 전송합니다. 서버는 데이터를 반환하거나 자격 증명이 유효하지 않을 경우
401 응답을 보냅니다.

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

인증 계층은 MCP 핸들러가 실행되기 전에 자격 증명을 확인합니다.
이 [Python 실습](#-2--implement-a-middleware-for-the-server) 에서는
SDK가 발급자가 제공한 토큰을 검증하고 다음 `Admin.Write` 범위
를 요구하도록 설정합니다.
또한 자격 증명이 없는 요청에 401 challenge가 반환되는지도 확인합니다. [TypeScript 클라이언트 실습](#-3--send-web-request-with-credential-via-header)
에서는 교육용 로컬 서버로 bearer 토큰을 전송합니다.

Python 기본 예제에는 대신 `mcp:read` 이 필요합니다. 실행 중인 서버가 요구하는
범위의 토큰을 요청하세요.

서버는 자격 증명이 없거나 유효하지 않으면 401을 반환합니다. 유효한 자격 증명이더라도
권한이 부족하면 403을 반환할 수 있습니다.

## 실습: 인증 구현하기

배운 내용을 바탕으로 직접 구현해 보겠습니다. 계획은 다음과 같습니다.

서버

- 웹 서버와 MCP 인스턴스를 만듭니다.
- 서버용 미들웨어를 구현합니다.

클라이언트 

- 헤더에 자격 증명을 넣어 웹 요청을 전송합니다.

### -1- 웹 서버와 MCP 인스턴스 만들기

> [!NOTE]
> TypeScript 예제는 인증 기능이 있는 모듈형 SDK 2.4.0을 사용하며,
> 독립적인 `2026-07-28` 요청을 사용합니다. 초기화 핸드셰이크나 프로토콜 세션 ID는 없습니다.
> 자세한 내용은 다음을 참조하세요.
> [MCP의 변경 사항: 2026-07-28 사양](../../01-CoreConcepts/mcp-2026-07-28.md).

첫 단계에서는 웹 서버 인스턴스와 MCP Server를 만들어야 합니다.

**Python**

Python SDK 2.3.0의 인증 인터페이스를 사용해 MCP 서버를 만들고
상태 비저장 HTTP 앱을 실행합니다. 별도의 환경에서
[기본 샘플 설정](./code/basic/python/README.md) 또는
[솔루션 설정](./solution/python/README.md) 을 따르세요.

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

이 코드에서는 다음을 수행합니다.

- 검증기, 필수 범위, 보호된 리소스 메타데이터를 설정합니다.
- clock 도구를 등록하고 Host 및 Origin 검사를 적용해 루프백에서 서버를 실행합니다.

**TypeScript**

여기서는 MCP Server 인스턴스를 만듭니다.

```typescript
import { createMcpHandler, McpServer } from "@modelcontextprotocol/server";
import { toNodeHandler } from "@modelcontextprotocol/node";
```

를 사용해 `createMcpHandler` 각 요청마다 새로운 서버를 구성합니다. 인증한 뒤 요청을 `toNodeHandler`에 전달하세요. 세션 전송 객체를 저장하지 마세요.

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

핸들러는 최신 방식의 요청별 HTTP를 제공합니다. 세션을 초기화하거나 독립적인 GET 스트림을 열지 않습니다.

이제 MCP 요청을 처리하기 전에 들어오는 자격 증명을 검증합니다.

### -2- 서버용 미들웨어 구현하기

인증 계층은 요청이 도구를 나열하거나 `Authorization` 리소스를 읽거나 다른 MCP 기능을 호출하기 전에
헤더를 확인합니다. Python SDK는 이 계층을 제공합니다. TypeScript 예제는 자체적으로 로컬 토큰을 확인합니다.
TypeScript 예제는 자체 로컬 토큰 검사를 수행합니다.

**Python**

SDK가 인증 계층을 제공합니다. 서버가 실행 중일 때
헤더를 생략한 `Authorization` 요청을 확인합니다.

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

클라이언트가 인증에 실패하므로 401 Unauthorized 메시지를 보냅니다.

자격 증명이 유효하지 않아도 401 Unauthorized를 반환해야 합니다. 자격 증명이 유효하지만
권한이 부족하면 403 Forbidden을 반환할 수 있습니다. SDK 검증기를 설정하세요.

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

솔루션의 `JWTVerifier` 구현은 발급자의 JWKS를 사용해 발급자,
대상, 서명, 만료 시각 및 필수 클레임을 검증합니다.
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

자격 증명을 소스 코드에 넣지 마세요. 신뢰할 수 있는 배포 설정을 통해 신뢰하는 발급자와
키를 구성하세요.

**TypeScript**

위의 Node HTTP 서버는 요청을 전달하기 전에 자격 증명을 확인합니다.

다음을 수행해야 합니다.

- 요청 변수에서 전달된 자격 증명을 확인하려면 `Authorization` 속성을 사용합니다.
- 자격 증명을 검증하고, 유효하면 요청을 계속 진행시켜 클라이언트의 MCP 요청이 의도한 작업(예: 도구 나열, 리소스 읽기 또는 기타 MCP 작업)을 수행하도록 합니다. (예를 들어 도구 나열, 리소스 읽기 또는 다른 MCP 관련 작업을 수행합니다.).

먼저 서버를 시작할 때 서버 측 교육용 토큰을 요구합니다.

```typescript
const token = process.env.MCP_TOKEN;
if (!token) throw new Error("Set MCP_TOKEN before starting the server");
```

그다음 요청의 자격 증명을 비교하고, 없거나 유효하지 않으면 거부합니다.

```typescript
const supplied = Buffer.from(req.headers.authorization ?? "");
if (supplied.length !== expected.length || !timingSafeEqual(supplied, expected)) {
  res.writeHead(401, { "WWW-Authenticate": 'Bearer realm="local-mcp-lesson"' }).end("Unauthorized");
  return;
}
```

유효하지 않은 자격 증명에는 401을 반환합니다. 유효한 자격 증명이어도 작업을 수행할 권한이 부족하면 403을 반환합니다.

요청이 승인되면 MCP 핸들러로 전달됩니다.

```typescript
// Only authenticated requests reach this adapter.
await handler(req, res);
```

클라이언트가 보내는 자격 증명을 확인하는 미들웨어를 웹 서버에 설정했습니다. 그렇다면 클라이언트 자체는 어떨까요?

### -3- 헤더를 통해 자격 증명을 넣어 웹 요청 보내기

클라이언트가 헤더에 자격 증명을 전달하는지 확인해야 합니다. 이를 위해 MCP 클라이언트를 사용할 예정이므로, 방법을 알아보겠습니다.

**Python**

클라이언트에서 자격 증명이 포함된 헤더를 다음과 같이 전달해야 합니다.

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

다음과 같이 HTTP 클라이언트의 `headers` 속성을 채우는 것을 확인하세요 `headers={"Authorization": f"Bearer {token}"}`. Python SDK 2.x에서는 헤더, 시간 제한 및 인증을 `httpx2.AsyncClient` 에 설정한 뒤 `streamable_http_client`.

**에 전달합니다.**

TypeScript

1. 두 단계로 해결할 수 있습니다.
2. 자격 증명을 포함하는 구성 객체를 채웁니다.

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

위에서 `options` 객체를 만들고 헤더를 `requestInit` 속성 아래에 넣은 것을 볼 수 있습니다.

중요: 여기서 어떻게 개선할 수 있을까요? 현재 구현에는 몇 가지 문제가 있습니다. 우선 최소한 HTTPS를 사용하지 않는 한 자격 증명을 이렇게 전달하는 것은 상당히 위험합니다. HTTPS를 사용하더라도 자격 증명이 도난당할 수 있으므로 토큰을 쉽게 폐기하고, 요청이 어디에서 오는지, 지나치게 자주 발생하는지와 같은 추가 검사를 할 수 있는 시스템이 필요합니다 (봇과 유사한 동작)등 고려해야 할 사항이 매우 많습니다. 

이 로컬 예제는 학습을 위한 출발점이지, 실제 환경에 적용할 수 있는
인증 설계가 아닙니다. 다음으로 JSON Web Token (JWT) 형식과 토큰 기반 설계에 필요한
추가 검사 방법을 살펴보세요.

## JSON Web Token(JWT)

JWT에는 클레임이 들어 있으며, 수신자가 무결성을 확인할 수 있도록
서명되는 경우가 많습니다. JWT만으로는 호출자를 인증하거나 안전한
권한 부여를 보장할 수 없습니다.

- **사용 전 검증.** 서명, 허용된 알고리즘, 발급자,
  대상, 만료 시각 및 정책에서 요구하는 기타 클레임을 확인합니다. 토큰을 디코딩하는 것
  은 검증이 아닙니다.
- **액세스 제한.** 각 작업의 범위나 역할을 확인합니다. 클레임이
  자동으로 권한을 적용하지는 않으며, 서명된 페이로드가 반드시
  암호화되어 있는 것도 아닙니다.
- **자격 증명 보호.** 로컬 루프백 이외의 환경에서는 HTTPS를 사용하고, 토큰을 공유하지 말며,
  애플리케이션에 적절한 짧은 만료 시간을 설정합니다.
- **폐기 계획.** 자체 포함 토큰은 자동으로
  폐기나 인트로스펙션을 제공하지 않습니다. 이를 위해서는 ID 시스템과
  리소스 서버의 지원이 필요합니다.

ID 공급자는 OAuth 및 OpenID Connect 흐름의 일부로 토큰을 발급할 수 있습니다.
이 로컬 실습은 토큰 작동 방식을 보여 줄 뿐, 완전한 OAuth 흐름은 아닙니다.

## JWT 검증 살펴보기

따라서 전체적인 관점에서 필요한 변경 사항은 다음과 같습니다.

- **JWT 토큰 구성 방법을 익히고** 클라이언트에서 서버로 전송할 수 있도록 준비합니다.
- **JWT 토큰을 검증하고**, 유효한 경우 클라이언트가 리소스에 액세스할 수 있도록 합니다.
- **토큰 저장소 보호**. 토큰을 저장하는 방법을 정합니다.
- **경로 보호**. 경로를 보호해야 합니다. 여기서는 경로와 특정 MCP 기능을 보호해야 합니다.
- **토큰 갱신 고려**. 실제 환경의 ID 시스템은
  갱신 토큰을 발급하고 교체할 수 있습니다. 이 로컬 실습에서는 해당 흐름을 구현하지 않습니다.

### -1- JWT 토큰 구성하기

먼저 JWT 토큰은 다음 부분으로 구성됩니다.

- <strong>헤더</strong>, 사용된 알고리즘과 토큰 유형입니다.
- <strong>페이로드</strong>, 클레임입니다. 예를 들어 sub는 (토큰이 나타내는 사용자 또는 엔터티입니다. 인증 시나리오에서는 일반적으로 사용자 ID입니다), exp는 (토큰의 만료 시각입니다) role은 (역할입니다)
- <strong>서명</strong>, 비밀 키나 개인 키로 서명합니다.

이를 위해 헤더와 페이로드를 구성한 다음 인코딩된 토큰을 만들어야 합니다.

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

위 코드에서는 다음을 수행했습니다.

- 생성한 RSA 개인 키를 사용해 RS256으로 토큰에 서명했습니다.
- 발급자, 대상, 주체, 클라이언트 ID, 범위, 발급 시각 및 만료
  클레임을 추가한 다음 해당 공개 키로 토큰을 검증했습니다.

**TypeScript**

여기서는 JWT 토큰을 구성하는 데 도움이 될 몇 가지 종속성이 필요합니다.
TypeScript 솔루션 [가이드를 따라](./solution/typescript/README.md) 설정하세요. 토큰 생성기는 토큰을 출력하거나
없이 파일을 교체합니다 `.env.token` 토큰을 출력하지 않고
을 수정하지 않습니다 `.env`. 토큰을 공유하거나 파일을 커밋하지 마세요.
POSIX 시스템에서는 생성기가 쓰기 전에 새 토큰 파일과 기존 토큰 파일을
소유자만 액세스할 수 있도록 제한합니다. Windows에서는 파일 ACL을 직접 제한하세요.
POSIX 모드 비트는 Windows ACL을 보호하지 않습니다.

종속성

```sh

npm install jsonwebtoken
npm install --save-dev @types/jsonwebtoken
```

이제 준비가 되었으니 헤더와 페이로드를 만든 다음 이를 통해 인코딩된 토큰을 생성해 보겠습니다.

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

이 토큰은 다음과 같습니다.

HS256을 사용해 서명됨
유효 기간은 1시간
sub, name, admin, iat, exp와 같은 클레임을 포함

### -2- 토큰 검증하기

토큰도 검증해야 합니다. 클라이언트가 보내는 정보가 실제로 유효한지 확인하기 위해 서버에서 수행해야 합니다. 구조부터 유효성까지 여러 항목을 검사해야 합니다. 사용자가 시스템에 등록되어 있는지 확인하는 등의 검사도 추가해 보세요.

토큰을 검증하려면 먼저 디코딩해 내용을 읽은 다음 유효성을 확인해야 합니다.

**Python**

```python
# After defining demonstrate() from the JWT lab:
claims = demonstrate()
print(claims)
```

의 `demonstrate` 함수는 공개 키로 서명을 검증하고
설정된 클레임을 확인합니다. 검증에 실패하면 예외가 발생합니다.

**TypeScript**

여기서는 `jwt.verify` 를 호출해 토큰을 디코딩해야 추가로 분석할 수 있습니다. 이 호출이 실패하면 토큰의 구조가 잘못되었거나 더 이상 유효하지 않다는 뜻입니다. 

```typescript
const claims = verifyToken(token);
if (!claims) throw new Error("Invalid or expired token");
```

참고: 앞서 언급했듯이 이 토큰이 시스템에 등록된 사용자를 가리키는지 확인하고, 사용자가 토큰에 명시된 권한을 실제로 보유하는지 확인하는 추가 검사를 수행해야 합니다.

다음으로 RBAC라고도 하는 역할 기반 액세스 제어를 살펴보겠습니다.

## 역할 기반 액세스 제어 추가하기

핵심은 서로 다른 역할에 서로 다른 권한을 부여하는 것입니다. 예를 들어 관리자는 모든 작업을 할 수 있고 일반 사용자는 읽기와/쓰기를 할 수 있으며 게스트는 읽기만 할 수 있다고 가정합니다. 따라서 다음과 같은 권한 수준을 생각해 볼 수 있습니다.

- 관리자.쓰기 
- 사용자.읽기
- 게스트.읽기

역할과 OAuth 범위는 같지 않습니다. ID 시스템은 역할을 범위에 매핑할 수 있지만,
다음 예제에서는 해당 매핑을 구현하지 않고 범위를 검사합니다.
엔드포인트 전체에 적용되는 검사는 모든 요청에 적용되며, 더 세분화된
권한 부여는 개별 작업에도 적용해야 합니다.

**Python**

앞서 설정한 [검증기 설정](#-2--implement-a-middleware-for-the-server)
은 전체 엔드포인트에 `required_scopes=["Admin.Write"]` 를 사용합니다. 이
설정을 다른 범위를 요구하도록 변경하세요. 이는 도구별 권한 검사가 아닙니다.

Host 및 Origin 검증을 적용해 서버를 로컬에서 실행합니다.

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

이 Node HTTP 핸들러는 각 요청을 전달하기 전에 토큰을 확인합니다.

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

핸들러는 `verifyToken`, 그런 다음 하드코딩된 소규모 교육용 사용자
목록과 `User.Read` 범위를 확인합니다. 실제 애플리케이션에는 신뢰할 수 있는 신원
정보와 각 작업에 적합한 권한 부여 규칙이 필요합니다.

클라이언트는 생성한 JWT를 로컬 핸들러에 전송합니다:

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

다음으로 특정 MCP 도구에 대한 권한을 확인합니다.

### -3- MCP에 RBAC 추가

권한 부여는 도구, 리소스 또는 프롬프트에 따라 달라져야 할 수도 있습니다. 이
예제에서는 역할 자체가 아니라 토큰 범위를 확인합니다. 역할 기반 시스템에는
역할과 권한 간의 신뢰할 수 있는 매핑도 필요합니다. Python SDK는
검증된 액세스 토큰을 도구 핸들러에서 사용할 수 있게 합니다:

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

위의 TypeScript 핸들러는 `User.Read` 전체 엔드포인트에 대해
확인하지만 도구별 권한 부여는 구현하지 않습니다. 권한이 필요한 작업을
수행하기 전에 요청별 확인을 추가하고, 엔드포인트
확인에만 의존하지 마세요.

### 마무리

아래 과제에서 인증 및 범위 확인을 적용해 보세요.

## 과제 1: Bearer 자격 증명을 사용하는 MCP 서버와 클라이언트 만들기

여기서는 헤더를 통해 자격 증명을 전송하는 방법을 배운 내용을 활용합니다.

## 해답 1

[해답 1](./code/README.md)

## 과제 2: 과제 1의 해답을 JWT를 사용하도록 업그레이드하기

첫 번째 해답을 바탕으로 이번에는 개선해 보겠습니다. 

로컬의 고정된 Bearer 자격 증명을 JWT 연습으로 대체하세요.

## 해답 2

[해답 2](./solution/README.md)

## 도전 과제

"MCP에 RBAC 추가"에서처럼 도구별 범위 확인을 추가하세요. 역할 기반
액세스 제어를 구현하려면 역할과 권한 간의 신뢰할 수 있는 매핑도 정의하고 적용하세요.

## 요약

이 강의에서는 인증, JSON Web Token (JWT),
및 역할 기반 액세스 제어 (RBAC)를 소개합니다. 로컬 예제는 학습용 도구일 뿐이며,
프로덕션 환경의 신원 확인 및 권한 제어를 대체하지 않습니다.

자체 JWT를 사용해 탄탄한 기반을 마련했지만, 규모를 확장함에 따라 표준 기반 신원 모델로 전환하고 있습니다. Entra나 Keycloak 같은 IdP를 도입하면 토큰 발급, 검증, 수명 주기 관리를 신뢰할 수 있는 플랫폼에 맡길 수 있어 앱 로직과 사용자 경험에 집중할 수 있습니다.

이를 위해 더 [심화된 Entra 챕터가 있습니다](../../05-AdvancedTopics/mcp-security-entra/README.md)

## 이해도 확인

1. 인증과 권한 부여의 차이는 무엇인가요?
2. 토큰을 가지고 있으면 호출자가 모든 도구를 호출할 수 있나요?

인증은 호출자가 누구인지 확인합니다. 권한 부여는 호출자가 무엇을
할 수 있는지 결정합니다. 각 도구에 대한 권한을 확인하세요. 토큰만으로는
모든 작업에 대한 액세스 권한이 부여되지 않습니다.

## 다음 단계

- 다음: [MCP용 OAuth](../../05-AdvancedTopics/mcp-oauth2-demo/README.md),
  그다음에는 [Microsoft Entra 보안](../../05-AdvancedTopics/mcp-security-entra/README.md).
- 선택 사항: [다른 MCP 호스트 설정](../12-mcp-hosts/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**면책 조항**:
이 문서는 AI 번역 서비스 [Co-op Translator](https://github.com/Azure/co-op-translator)를 사용하여 번역되었습니다. 정확성을 기하기 위해 노력하고 있으나, 자동 번역은 오류나 부정확한 부분이 있을 수 있음을 유의하시기 바랍니다. 원본 문서의 원어본이 권위 있는 자료로 간주되어야 합니다. 중요한 정보의 경우, 전문가의 인간 번역을 권장합니다. 이 번역 사용으로 인해 발생하는 오해나 잘못된 해석에 대해 당사는 책임을 지지 않습니다.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->