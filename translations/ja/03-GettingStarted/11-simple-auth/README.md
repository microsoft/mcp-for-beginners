# シンプルな認証

このレッスンの対象は [MCP仕様 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**レベル:** 中級。 **所要時間の目安:** セットアップを除き60～120分。
**前提条件:** [MCPのセキュリティ](../../02-Security/README.md) と、動作する
ローカルMCPサーバー。

**学習の流れ:** [前へ：MCPのセキュリティ](../../02-Security/README.md) |
[次へ：MCP向けOAuth](../../05-AdvancedTopics/mcp-oauth2-demo/README.md).

このレッスンでは、OAuthのレッスンに先立ち、認証情報とトークン検証について紹介します。
認可サーバーはアクセストークンを発行し、MCPサーバーはリソースサーバーとして、アクセスを許可する前にトークンを検証します。Pythonの例では外部の発行者が必要です。
TypeScriptの例では、学習用のローカル認証情報を使用しており、完全なOAuth実装ではありません。
TypeScriptの例では、学習用のローカル認証情報を使用しており、完全なOAuth実装ではありません。
TypeScriptの例では、学習用のローカル認証情報を使用しており、完全なOAuth実装ではありません。

## 認証とは？

Authはauthentication（認証）とauthorization（認可）の略です。ここでは、次の2つを行う必要があります。

- <strong>認証</strong> 呼び出し元の身元を確認します。
- <strong>認可</strong>, ユーザーが要求している特定のリソース（たとえば、これらの注文や製品）にアクセスできるかどうか、あるいは別の例として、コンテンツの読み取りは許可されていても削除は許可されていないかを確認するプロセスです。

## 認証情報：システムに自分の身元を伝える方法

クライアントは認証情報をサーバーに提示します。例として、パスワード、APIキー、アクセストークンがあります。APIキーやベアラートークンが、必ずしも特定の人物を識別するとは限りません。
クライアントは認証情報をサーバーに提示します。例として、パスワード、APIキー、アクセストークンがあります。APIキーやベアラートークンが、必ずしも特定の人物を識別するとは限りません。
クライアントは認証情報をサーバーに提示します。例として、パスワード、APIキー、アクセストークンがあります。APIキーやベアラートークンが、必ずしも特定の人物を識別するとは限りません。

次のように「Authorization」というヘッダーで送信します。

```http
Authorization: Bearer secret123
```

これはおもちゃの例でベアラー認証情報を示したもので、HTTP Basic認証ではありません。Basic認証では異なるヘッダー形式を使います `Authorization: Basic <base64(username:password)>`。実際のアプリケーションでは、どちらの種類のシークレットもハードコードしないでください。全体の流れは次のとおりです。

ユーザーはクライアントにデータを要求します。クライアントは要求と認証情報をサーバーに送信します。
サーバーはデータを返すか、認証情報が無効な場合は401を返します。
サーバーはデータを返すか、認証情報が無効な場合は401を返します。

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

認証レイヤーは、MCPハンドラーが実行される前に認証情報を確認します。
この [Pythonの演習](#-2--implement-a-middleware-for-the-server) では
SDKを設定して、発行者が提供するトークンを検証し、 `Admin.Write` スコープを必須にします。
また、認証情報のないリクエストに対して401チャレンジが返されることも確認します。
この [TypeScriptクライアントの演習](#-3--send-web-request-with-credential-via-header)
では、学習用のローカルサーバーにベアラートークンを送信します。

Pythonの基本サンプルでは、代わりに `mcp:read` が必要です。実行中のサーバーが要求する
スコープでトークンをリクエストしてください。

サーバーは、認証情報がない場合や無効な場合に401を返します。有効な認証情報でも、権限が不足している場合は403が返されることがあります。
サーバーは、認証情報がない場合や無効な場合に401を返します。有効な認証情報でも、権限が不足している場合は403が返されることがあります。

## 演習：認証を実装する

ここまでの知識を使って、実装に挑戦しましょう。手順は次のとおりです。

サーバー

- WebサーバーとMCPインスタンスを作成する。
- サーバー用のミドルウェアを実装する。

クライアント 

- 認証情報をヘッダーに含めてWebリクエストを送信する。

### -1- WebサーバーとMCPインスタンスを作成する

> [!NOTE]
> TypeScriptの例では、認証済みの
> 自己完結型の `2026-07-28` リクエストに対応する、モジュラーSDK 2.4.0を使用します。初期化ハンドシェイク
> もプロトコルのセッションIDもありません。詳しくは
> [MCPの変更点：2026-07-28仕様](../../01-CoreConcepts/mcp-2026-07-28.md).

最初のステップでは、WebサーバーのインスタンスとMCPサーバーを作成します。

**Python**

Python SDK 2.3.0の認証インターフェースを使ってMCPサーバーを作成し、
ステートレスHTTPアプリを実行します。別の環境で
[基本サンプルのセットアップ](./code/basic/python/README.md) または
[ソリューションのセットアップ](./solution/python/README.md) に従ってください。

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

このコードでは、次のことを行います。

- 検証器、必須スコープ、保護対象リソースのメタデータを設定する。
- クロックツールを登録し、HostとOriginを検証しながらループバックでサーバーを実行する。

**TypeScript**

ここではMCP Serverインスタンスを作成します。

```typescript
import { createMcpHandler, McpServer } from "@modelcontextprotocol/server";
import { toNodeHandler } from "@modelcontextprotocol/node";
```

を使って `createMcpHandler` リクエストごとに新しいサーバーを構築します。認証してからリクエストを `toNodeHandler`に転送してください。セッションのトランスポートは保存しないでください。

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

ハンドラーは、リクエストごとの最新のHTTP方式で処理します。セッションを初期化したり、単独のGETストリームを開いたりはしません。

次に、MCPリクエストを処理する前に、受信した認証情報を検証します。

### -2- サーバー用のミドルウェアを実装する

認証レイヤーは、リクエストが `Authorization` ヘッダーを確認してから、
ツールの一覧表示、リソースの読み取り、その他のMCP機能の呼び出しを許可します。Python SDKにはこのレイヤーが用意されていますが、TypeScriptの例ではローカルでトークンを独自に確認します。
ツールの一覧表示、リソースの読み取り、その他のMCP機能の呼び出しを許可します。Python SDKにはこのレイヤーが用意されていますが、TypeScriptの例ではローカルでトークンを独自に確認します。

**Python**

SDKが認証レイヤーを提供します。サーバーを実行した状態で、
を省略したリクエストを確認してください。 `Authorization` ヘッダー：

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

クライアントの認証に失敗しているため、ここでは401 Unauthorizedメッセージを送信します。

無効な認証情報に対しても401 Unauthorizedを返す必要があります。有効な認証情報でも権限が不足している場合は、403 Forbiddenが返されることがあります。SDKの検証器を設定します。
無効な認証情報に対しても401 Unauthorizedを返す必要があります。有効な認証情報でも権限が不足している場合は、403 Forbiddenが返されることがあります。SDKの検証器を設定します。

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

ソリューションの `JWTVerifier` 実装では、発行者のJWKSを使用して、発行者、
audience、署名、有効期限、必須クレームを検証します。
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

認証情報をソースコードに含めず、信頼できるデプロイ設定を通じて信頼する発行者と
その鍵を設定してください。

**TypeScript**

上記のNode HTTPサーバーは、リクエストを転送する前に認証情報を確認します。

必要な作業は次のとおりです。

- リクエスト変数を使って、渡された認証情報を `Authorization` プロパティで確認する。
- 認証情報を検証し、有効ならリクエストを続行させて、クライアントのMCPリクエストを本来の処理に進める (（ツールの一覧表示、リソースの読み取り、その他のMCP関連処理など）。).

まず、起動時にサーバー側の学習用トークンを必須にします。

```typescript
const token = process.env.MCP_TOKEN;
if (!token) throw new Error("Set MCP_TOKEN before starting the server");
```

次に、リクエストの認証情報と照合し、ない場合や無効な場合は拒否します。

```typescript
const supplied = Buffer.from(req.headers.authorization ?? "");
if (supplied.length !== expected.length || !timingSafeEqual(supplied, expected)) {
  res.writeHead(401, { "WWW-Authenticate": 'Bearer realm="local-mcp-lesson"' }).end("Unauthorized");
  return;
}
```

無効な認証情報には401が返されます。有効な認証情報でも、操作に必要な権限が不足している場合は403が返されます。

受け入れられたリクエストはMCPハンドラーに進みます。

```typescript
// Only authenticated requests reach this adapter.
await handler(req, res);
```

認証情報を確認するミドルウェアを受け入れるようWebサーバーを設定しました。クライアントが認証情報を送信してくれることを期待できます。では、クライアント側はどうでしょうか？

### -3- ヘッダーで認証情報を付けてWebリクエストを送信する

クライアントがヘッダーを通じて認証情報を渡すことを確認する必要があります。そのためにMCPクライアントを使うので、どうすればよいかを確認しましょう。

**Python**

クライアントでは、次のように認証情報を含むヘッダーを渡します。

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

HTTPクライアントの `headers` プロパティに値を設定している点に注目してください。 `headers={"Authorization": f"Bearer {token}"}`。Python SDK 2.xでは、ヘッダー、タイムアウト、認証は、 `httpx2.AsyncClient` に渡す `streamable_http_client`.

**TypeScript**

これは次の2つの手順で実装できます。

1. 認証情報を含む設定オブジェクトを作成する。
2. その設定オブジェクトをトランスポートに渡す。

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

上の例では、 `options` オブジェクトを作成し、ヘッダーを `requestInit` プロパティに設定する必要がありました。

重要：ここからどう改善できるでしょうか？現在の実装には、いくつか問題があります。まず、少なくともHTTPSを使わない限り、このように認証情報を渡すのはかなり危険です。HTTPSを使っていても認証情報が盗まれる可能性があるため、トークンを簡単に失効させられる仕組みや、どこからアクセスしているか、リクエスト頻度が異常に高くないかといった追加チェックが必要です。 (ボットのような挙動)など、考慮すべき点はほかにも数多くあります。 

このローカルの例は学習の出発点であり、本番環境向けの認証設計ではありません。
次に、JSON Web Token (JWT) 形式と、トークンベースの設計で必要となる
追加のチェックについて学びましょう。

## JSON Web Token（JWT）

JWTにはクレームが含まれ、多くの場合、受信側がその完全性を確認できるよう署名されています。
JWTだけでは、呼び出し元を認証したり、安全な認可を保証したりはできません。
JWTだけでは、呼び出し元を認証したり、安全な認可を保証したりはできません。

- **使用前に検証する.** 署名、許可するアルゴリズム、発行者、audience、有効期限、
  その他ポリシーで求めるクレームを確認します。トークンをデコードするだけでは検証になりません。
  その他ポリシーで求めるクレームを確認します。トークンをデコードするだけでは検証になりません。
- **アクセスを制限する.** 各操作でスコープまたはロールを確認します。クレームだけでは権限は
  自動的に適用されず、署名付きペイロードが暗号化されているとは限りません。
  自動的に適用されず、署名付きペイロードが暗号化されているとは限りません。
- **認証情報を保護する.** ローカルループバック以外ではHTTPSを使用し、トークンの共有を避け、
  アプリケーションに適した短い有効期間を設定します。
- **失効に備える.** 自己完結型トークンには、失効やイントロスペクションの機能が
  自動的に備わっているわけではありません。これらにはIDシステムとリソースサーバーの
  サポートが必要です。

IDプロバイダーは、OAuthやOpenID Connectのフローの一部としてトークンを発行できます。
このローカル演習ではトークンの仕組みを示しますが、完全なOAuthフローは扱いません。

## JWT検証について

大まかに言うと、変更が必要なのは次の点です。

- **JWTトークンを構築し、** クライアントからサーバーに送信できる状態にする。
- **JWTトークンを検証し、**, 有効であればクライアントにリソースへのアクセスを許可する。
- <strong>トークンを安全に保管する</strong>. このトークンをどのように保管するか。
- <strong>ルートを保護する</strong>. ルートを保護する必要があります。この場合は、ルートと特定のMCP機能を保護します。
- <strong>トークンの更新を検討する</strong>. 本番環境のIDシステムでは、
  リフレッシュトークンを発行してローテーションすることがあります。このローカル演習では、そのフローは実装しません。

### -1- JWTトークンを構築する

まず、JWTトークンは次の部分から構成されます。

- <strong>ヘッダー</strong>, 使用するアルゴリズムとトークンの種類。
- <strong>ペイロード</strong>, subなどのクレーム。 (subは、トークンが表すユーザーまたはエンティティです。認証では通常、ユーザーIDを指します。)、expは (有効期限、) roleは (ロールを表します。)
- <strong>署名</strong>, シークレットまたは秘密鍵で署名されます。

これらのために、ヘッダーとペイロードを構築し、エンコードされたトークンを作成します。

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

上のコードでは、次のことを行いました。

- 生成したRSA秘密鍵を使ってRS256でトークンに署名しました。
- 発行者、audience、subject、クライアントID、スコープ、発行時刻、有効期限の
  クレームを追加し、対応する公開鍵でトークンを検証しました。

**TypeScript**

ここでは、JWTトークンの構築に役立つ依存関係が必要です。
「 [TypeScriptソリューションガイド](./solution/typescript/README.md) 」の
セットアップに従ってください。トークンを表示せずに、ジェネレーターが `.env.token` を置き換えます。また、トークンを表示せずに
を変更します。 `.env`トークンを共有したり、ファイルをコミットしたりしないでください。
POSIXシステムでは、ジェネレーターは書き込み前に、新規および既存のトークンファイルへのアクセスを
所有者のみに制限します。Windowsでは、ファイルのACLを自分で制限してください。
POSIXのモードビットでは、WindowsのACLは保護されません。

依存関係

```sh

npm install jsonwebtoken
npm install --save-dev @types/jsonwebtoken
```

準備ができたので、ヘッダーとペイロードを作成し、それらを使ってエンコードされたトークンを生成しましょう。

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

このトークンの特徴は次のとおりです。

HS256で署名される
有効期間は1時間
sub、name、admin、iat、expなどのクレームを含む。

### -2- トークンを検証する

トークンの検証も必要です。クライアントから送られてくるものが本当に有効か確認するため、サーバー側で行います。ここでは、構造から有効性までさまざまなチェックを行う必要があります。ユーザーがシステムに登録されているか、さらにほかの点も確認することをお勧めします。

トークンを検証するには、まずデコードして内容を読み取り、次に有効性の確認を始めます。

**Python**

```python
# After defining demonstrate() from the JWT lab:
claims = demonstrate()
print(claims)
```

この `demonstrate` 関数は公開鍵を使って署名を検証し、
設定されたクレームを確認します。検証に失敗すると例外が発生します。

**TypeScript**

ここでは、 `jwt.verify` を呼び出してトークンをデコードし、さらに分析できるようにします。この呼び出しに失敗した場合、トークンの構造が正しくないか、すでに無効になっています。 

```typescript
const claims = verifyToken(token);
if (!claims) throw new Error("Invalid or expired token");
```

注：前述のとおり、このトークンがシステム内のユーザーを指していることを確認し、そのユーザーが主張する権限を持っていることを確かめるため、追加のチェックを行う必要があります。

次に、RBACとも呼ばれるロールベースのアクセス制御を見ていきましょう。

## ロールベースのアクセス制御を追加する

ロールごとに異なる権限を設定するという考え方です。たとえば、管理者はすべての操作ができ、通常のユーザーは読み取りと/書き込みができ、ゲストは読み取りのみ可能だとします。権限レベルの例を次に示します。

- Admin.Write 
- User.Read
- Guest.Read

ロールとOAuthスコープは同じものではありません。IDシステムがロールをスコープに対応付けることはありますが、以下の例ではその
対応付けを実装するのではなく、スコープを確認します。エンドポイント全体に対するチェックはすべてのリクエストに適用されます。より細かな
認可は、個々の操作に対しても適用する必要があります。
認可は、個々の操作に対しても適用する必要があります。

**Python**

先ほどの [検証器の設定](#-2--implement-a-middleware-for-the-server)
では、エンドポイント全体に `required_scopes=["Admin.Write"]` を使用します。この
設定を変更すると、別のスコープを必須にできます。これはツールごとの権限チェックではありません。

HostとOriginを検証しながら、サーバーをローカルで実行します。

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

このNode HTTPハンドラーは、各リクエストを転送する前にトークンを確認します。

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

ハンドラーは `verifyToken`を使用し、次にハードコードされた簡単な学習用ユーザー
リストと `User.Read` スコープを確認します。実際のアプリケーションでは、信頼できるID
データと、各操作に適した認可ルールが必要です。

クライアントは生成したJWTをローカルハンドラーに送信します。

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

次に、特定のMCPツールに対する認可を確認します。

### -3- MCPにRBACを追加する

認可は、ツール、リソース、またはプロンプトごとに異なる必要がある場合もあります。この
例では、ロールを直接ではなくトークンスコープを確認しています。ロールベースのシステムでは、
ロールと権限の信頼できる対応付けも必要になります。Python SDKでは、検証済みのアクセストークンを
ツールハンドラーで利用できます。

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

上記のTypeScriptハンドラーでは `User.Read` エンドポイント全体に対して確認していますが、
ツールごとの認可は実装していません。エンドポイントの確認だけに頼るのではなく、
特権操作を実行する前に、リクエスト固有の確認を追加してください。
だけに頼らないでください。

### まとめ

以下の課題で、認証とスコープの確認を試してみましょう。

## 課題1：ベアラー資格情報を使用してMCPサーバーとクライアントを構築する

ここでは、ヘッダーを通じて資格情報を送信する方法について学んだことを活用します。

## 解答1

[解答1](./code/README.md)

## 課題2：課題1の解決策をアップグレードしてJWTを使用する

最初の解決策を使い、今度は改善してみましょう。 

ローカルの固定ベアラー資格情報をJWTの演習に置き換えます。

## 解答2

[解答2](./solution/README.md)

## チャレンジ

「MCPにRBACを追加する」と同様に、ツールごとのスコープ確認を追加してください。ロールベースの
アクセス制御を行う場合は、信頼できるロールと権限の対応付けも定義して適用してください。

## まとめ

このレッスンでは、認証、認可、JSON Web Token (（JWT）),
およびロールベースアクセス制御 (（RBAC）)を紹介しました。ローカルの例は学習用であり、
本番環境のID管理や認可制御の代わりにはなりません。

独自のJWTを使って確かな基盤を築きましたが、規模を拡大するにつれて、標準ベースのIDモデルへ移行していきます。EntraやKeycloakなどのIdPを導入すれば、トークンの発行、検証、ライフサイクル管理を信頼できるプラットフォームに任せ、アプリのロジックやユーザー体験に集中できます。

そのために、さらに [高度なEntraの章があります](../../05-AdvancedTopics/mcp-security-entra/README.md)

## 理解度を確認する

1. 認証と認可の違いは何ですか？
2. トークンを持っていれば、呼び出し元はすべてのツールを呼び出せますか？

認証によって呼び出し元が誰であるかを確認します。認可によって、
その呼び出し元が何を実行できるかを決定します。各ツールについて認可を確認してください。トークンだけでは、
すべての操作へのアクセスは許可されません。

## 次のステップ

- 次へ： [MCP向けOAuth](../../05-AdvancedTopics/mcp-oauth2-demo/README.md),
  続いて [Microsoft Entraのセキュリティ](../../05-AdvancedTopics/mcp-security-entra/README.md).
- 任意： [その他のMCPホストをセットアップする](../12-mcp-hosts/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責事項**：
本書類は AI 翻訳サービス [Co-op Translator](https://github.com/Azure/co-op-translator) を使用して翻訳されています。正確性を期していますが、自動翻訳には誤りや不正確な部分が含まれる可能性があることをご承知おきください。原文の原語版が正式な情報源とみなされるべきです。重要な情報については、専門の人間による翻訳を推奨します。本翻訳の利用により生じたいかなる誤解や解釈違いについても、当方は責任を負いかねます。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->