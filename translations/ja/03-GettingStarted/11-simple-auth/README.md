# シンプルな認証

このレッスンの対象は [MCP仕様 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**レベル:** 中級。 **所要時間の目安:** セットアップを除き60～120分。
**前提条件:** [MCPのセキュリティ](../../02-Security/README.md) および、動作する
ローカルMCPサーバー。

**学習の流れ:** [前へ：MCPのセキュリティ](../../02-Security/README.md) |
[次へ：MCPのOAuth](../../05-AdvancedTopics/mcp-oauth2-demo/README.md).

このレッスンでは、OAuthのレッスンに先立ち、認証情報とトークン検証について説明します。
認可サーバーはアクセストークンを発行し、MCPサーバーはリソースサーバーとして、アクセスを許可する前にトークンを検証します。Pythonの例では、外部の発行者が必要です。TypeScriptの例では、ローカルの学習用認証情報を使用しており、完全なOAuth実装ではありません。
Pythonの例では、外部の発行者が必要です。TypeScriptの例では、ローカルの学習用認証情報を使用しており、完全なOAuth実装ではありません。
TypeScriptの例では、ローカルの学習用認証情報を使用しており、完全なOAuth実装ではありません。
TypeScriptの例では、ローカルの学習用認証情報を使用しており、完全なOAuth実装ではありません。

## 認証とは何を指すのか？

Authはauthentication（認証）とauthorization（認可）の略です。ここでは、次の2つを行う必要があります。

- <strong>認証</strong> 呼び出し元の身元を確認します。
- <strong>認可</strong>, ユーザーが要求している特定のリソース（注文や商品など）にアクセスできるか、たとえばコンテンツの閲覧は許可されても削除は許可されないか、といったことを判断するプロセスです。

## 認証情報：システムに自分が誰かを伝える方法

クライアントは認証情報をサーバーに提示します。例として、パスワード、API
キー、アクセストークンなどがあります。APIキーやベアラートークンが、必ずしも特定の人物を識別するとは限りません。
特定の人物を識別するとは限りません。

次のように「Authorization」というヘッダーで送信します。

```http
Authorization: Bearer secret123
```

これは簡単な例でベアラー認証情報を示したもので、HTTP Basic認証ではありません。Basic認証では異なるヘッダー形式を使用します。 `Authorization: Basic <base64(username:password)>`。実際のアプリケーションでは、どちらの種類のシークレットもハードコードしないでください。全体の流れは次のとおりです。

ユーザーがクライアントにデータを要求します。クライアントは要求と認証情報をサーバーに送信します。
サーバーはデータを返すか、認証情報が無効な場合は401を返します。
認証情報が無効な場合は401を返します。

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

認証レイヤーは、MCPハンドラーの実行前に認証情報を確認します。
この [Pythonの演習](#-2--implement-a-middleware-for-the-server) では、SDKを設定して
発行者が提供するトークンを検証し、 `Admin.Write` スコープを必須にします。
また、認証情報なしのリクエストに401チャレンジが返ることも確認します。
この [TypeScriptクライアントの演習](#-3--send-web-request-with-credential-via-header)
では、ローカルの学習用サーバーにベアラートークンを送信します。

Pythonの基本サンプルでは、代わりに `mcp:read` が必要です。実行中のサーバーが要求する
スコープを指定してトークンを取得してください。

サーバーは、認証情報がない場合や無効な場合に401を返します。有効な認証情報でも、権限が不足していれば403が返ることがあります。
権限が不足していれば403が返ることがあります。

## 演習：認証を実装する

ここまでの知識を使って、実装に挑戦しましょう。計画は次のとおりです。

サーバー

- WebサーバーとMCPインスタンスを作成する。
- サーバー用のミドルウェアを実装する。

クライアント 

- 認証情報をヘッダーに含めてWebリクエストを送信する。

### -1- WebサーバーとMCPインスタンスを作成する

> [!NOTE]
> TypeScriptの例では、認証済みのモジュラーSDK 2.4.0を使用し、
> 自己完結型の `2026-07-28` リクエストを使います。初期化ハンドシェイク
> やプロトコルセッションIDはありません。詳しくは
> [「MCPの変更点：2026-07-28仕様」](../../01-CoreConcepts/mcp-2026-07-28.md).

最初のステップでは、WebサーバーのインスタンスとMCPサーバーを作成します。

**Python**

Python SDK 2.3.0の認証インターフェースを使用してMCPサーバーを作成し、
ステートレスなHTTPアプリを実行します。
[基本サンプルのセットアップ](./code/basic/python/README.md) または
[ソリューションのセットアップ](./solution/python/README.md) を別の環境で行ってください。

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

- 検証器、必須スコープ、保護対象リソースのメタデータを設定します。
- clockツールを登録し、HostとOriginのチェックを有効にしてループバックでサーバーを実行します。

**TypeScript**

ここではMCP Serverインスタンスを作成します。

```typescript
import { createMcpHandler, McpServer } from "@modelcontextprotocol/server";
import { toNodeHandler } from "@modelcontextprotocol/node";
```

次を使用して `createMcpHandler` リクエストごとに新しいサーバーを構築します。転送前に認証を行い、 `toNodeHandler`に対してセッショントランスポートを保存しないでください。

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

ハンドラーは最新のリクエストごとのHTTPを処理します。セッションの初期化や、単独のGETストリームの開始は行いません。

次に、MCPリクエストを処理する前に、受信した認証情報を検証します。

### -2- サーバー用のミドルウェアを実装する

認証レイヤーは、リクエストが `Authorization` ヘッダーを確認してからでないと、
ツールの一覧表示、リソースの読み取り、その他のMCP機能の呼び出しができないようにします。Python SDK
にはこのレイヤーが用意されています。TypeScriptの例では、ローカルで独自のトークンチェックを行います。

**Python**

SDKには認証レイヤーが用意されています。サーバーを実行した状態で、
を省略した `Authorization` リクエストを確認します。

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

クライアントが認証に失敗するため、ここでは401 Unauthorizedメッセージを送信します。

無効な認証情報に対しても401 Unauthorizedを返す必要があります。有効な認証情報でも、権限が不足していれば403 Forbiddenが返ることがあります。
SDKの検証器を設定します。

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

ソリューションの `JWTVerifier` 実装では、発行者のJWKSを使って発行者、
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

認証情報をソースコードに含めず、信頼できるデプロイ設定を通じて、信頼する発行者と
その鍵を設定してください。

**TypeScript**

上記のNode HTTPサーバーは、リクエストを転送する前に認証情報を確認します。

必要な作業は次のとおりです。

- リクエスト変数を使って、渡された認証情報が `Authorization` プロパティにあるかを確認します。
- 認証情報を検証し、有効であればリクエストを続行させ、クライアントのMCPリクエストを本来の処理に進めます。 (例：ツールの一覧表示、リソースの読み取り、その他のMCP関連処理).

まず、起動時にサーバー側の学習用トークンを必須にします。

```typescript
const token = process.env.MCP_TOKEN;
if (!token) throw new Error("Set MCP_TOKEN before starting the server");
```

次に、リクエストの認証情報を比較し、ない場合や無効な場合は拒否します。

```typescript
const supplied = Buffer.from(req.headers.authorization ?? "");
if (supplied.length !== expected.length || !timingSafeEqual(supplied, expected)) {
  res.writeHead(401, { "WWW-Authenticate": 'Bearer realm="local-mcp-lesson"' }).end("Unauthorized");
  return;
}
```

無効な認証情報には401を返します。有効な認証情報でも、操作に必要な権限が不足していれば403を返します。

リクエストが受け入れられると、MCPハンドラーに進みます。

```typescript
// Only authenticated requests reach this adapter.
await handler(req, res);
```

クライアントが送信してくるはずの認証情報を確認するミドルウェアを受け付けるよう、Webサーバーを設定しました。では、クライアント側はどうでしょうか？

### -3- ヘッダーを使って認証情報付きのWebリクエストを送信する

クライアントが認証情報をヘッダー経由で渡していることを確認する必要があります。そのためにMCPクライアントを使うので、どのように設定するかを確認しましょう。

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

次のように `headers` プロパティにHTTPクライアントを設定している点に注目してください。 `headers={"Authorization": f"Bearer {token}"}`Python SDK 2.xでは、ヘッダー、タイムアウト、認証は、 `httpx2.AsyncClient` に対して設定します。これを `streamable_http_client`.

**TypeScript**

これは2つの手順で実現できます。

1. 認証情報を含む設定オブジェクトを作成します。
2. 設定オブジェクトをトランスポートに渡します。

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

上の例では、 `options` オブジェクトを作成し、ヘッダーを `requestInit` プロパティに格納する必要があることが分かります。

重要：ここからどのように改善できるでしょうか？現在の実装にはいくつか問題があります。まず、少なくともHTTPSを使わない限り、このように認証情報を渡すのはかなり危険です。HTTPSを使っても認証情報が盗まれる可能性があるため、トークンを簡単に失効できる仕組みや、送信元がどこか、リクエスト頻度が異常に高くないかなど、追加のチェックが必要です (ボットのような動作)など、考慮すべき点は数多くあります。 

このローカルの例は学習の出発点であり、本番環境向けの
認証設計ではありません。次に、JSON Web Token（ (JWT) ）形式と、トークンベースの設計に必要な
追加チェックについて学びましょう。

## JSON Web Token（JWT）

JWTにはクレームが含まれ、多くの場合、受信者が整合性を確認できるよう署名されています。
JWTだけでは呼び出し元を認証できず、安全な認可が保証されるわけでもありません。
次の点に注意してください。

- **使用前に検証する.** 署名、許可するアルゴリズム、発行者、
  audience、有効期限、およびポリシーで必要とされるその他のクレームを確認します。トークンをデコードするだけでは
  検証したことになりません。
- **アクセスを制限する.** 操作ごとにスコープやロールを確認します。クレームによって
  権限が自動的に適用されるわけではなく、署名されたペイロードが
  暗号化されているとは限りません。
- **認証情報を保護する.** ローカルのループバック以外ではHTTPSを使い、トークンの共有を避け、
  アプリケーションに適した短い有効期間を設定します。
- **失効への対応を計画する.** 自己完結型トークンには、失効やイントロスペクションの仕組みが
  自動的に備わるわけではありません。これらには、IDシステムとリソースサーバーの
  両方による対応が必要です。

IDプロバイダーは、OAuthやOpenID Connectのフローの一環としてトークンを発行できます。
このローカル演習で示すのはトークンの仕組みであり、完全なOAuthフローではありません。

## JWT検証を学ぶ

大まかに言えば、必要な変更は次のとおりです。

- **JWTトークンの構築方法を学ぶ** そして、クライアントからサーバーへ送信できるようにします。
- **JWTトークンを検証する**, 有効であれば、クライアントがリソースを利用できるようにします。
- <strong>トークンを安全に保存する</strong>. トークンの保存方法を決めます。
- <strong>ルートを保護する</strong>. ルートを保護する必要があります。この例では、ルートと特定のMCP機能を保護します。
- <strong>トークンの更新を検討する</strong>. 本番環境のIDシステムでは、
  リフレッシュトークンを発行してローテーションする場合があります。このローカル演習では、そのフローを実装しません。

### -1- JWTトークンを構築する

まず、JWTトークンは次の要素で構成されます。

- <strong>ヘッダー</strong>, 使用するアルゴリズムとトークンの種類。
- <strong>ペイロード</strong>, subなどのクレーム（ (トークンが表すユーザーまたはエンティティ。認証では通常、ユーザーIDを指します）)、exp（ (有効期限）) 、role（ (ロール）)
- <strong>署名</strong>, シークレットまたは秘密鍵で署名されます。

これらを用意するには、ヘッダー、ペイロード、そしてエンコードされたトークンを構築する必要があります。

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

上記のコードでは、次のことを行いました。

- 生成したRSA秘密鍵を使ってRS256でトークンに署名しました。
- 発行者、audience、subject、クライアントID、スコープ、発行時刻、有効期限の
  クレームを追加し、対応する公開鍵でトークンを検証しました。

**TypeScript**

ここでは、JWTトークンの構築に役立つ依存関係が必要です。
セットアップについては、 [TypeScriptソリューションガイド](./solution/typescript/README.md) を参照してください。
生成スクリプトは、トークンを表示せずに `.env.token` を置き換えます。また、
を変更します `.env`。トークンを共有したり、ファイルをコミットしたりしないでください。
POSIXシステムでは、生成スクリプトは書き込み前に、新規および既存のトークンファイルへのアクセスを
所有者のみに制限します。Windowsでは、ファイルのACLを自分で制限してください。
POSIXのモードビットでは、WindowsのACLは保護されません。

依存関係

```sh

npm install jsonwebtoken
npm install --save-dev @types/jsonwebtoken
```

準備ができたので、ヘッダーとペイロードを作成し、それらを使ってエンコードされたトークンを作成しましょう。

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

このトークンは次のとおりです。

HS256で署名されています
有効期間は1時間です
sub、name、admin、iat、expなどのクレームが含まれています。

### -2- トークンを検証する

トークンの検証も必要です。クライアントから送信されたものが本当に有効か確認するため、サーバー側で行うべき処理です。ここでは、構造の確認から有効性の確認まで、多くのチェックを行う必要があります。ユーザーがシステムに登録されているかなど、ほかのチェックを追加することも推奨します。

トークンを検証するには、内容を読み取れるようにデコードし、有効性の確認を始めます。

**Python**

```python
# After defining demonstrate() from the JWT lab:
claims = demonstrate()
print(claims)
```

この `demonstrate` 関数は公開鍵で署名を検証し、
設定されたクレームを確認します。検証に失敗すると例外が発生します。

**TypeScript**

ここでは `jwt.verify` を呼び出して、さらに分析できるようトークンをデコードします。この呼び出しが失敗する場合、トークンの構造が正しくないか、有効期限が切れています。 

```typescript
const claims = verifyToken(token);
if (!claims) throw new Error("Invalid or expired token");
```

注：前述のとおり、このトークンがシステム内のユーザーを指していること、また、そのユーザーが主張どおりの権限を持っていることを確認する追加チェックを行う必要があります。

次に、RBACとも呼ばれるロールベースのアクセス制御を見ていきましょう。

## ロールベースのアクセス制御を追加する

ここでは、ロールごとに異なる権限を設定します。たとえば、管理者はすべての操作ができ、一般ユーザーは読み取りと/書き込みができ、ゲストは読み取りのみ可能だとします。したがって、権限レベルの例は次のとおりです。

- Admin.Write 
- User.Read
- Guest.Read

ロールとOAuthスコープは同じものではありません。IDシステムによってロールがスコープに対応付けられることはありますが、以下の例では、
その対応付けを実装するのではなく、スコープをチェックします。エンドポイント全体に対するチェックはすべてのリクエストに適用されます。より細かな
認可は、個々の操作についても適用する必要があります。
認可は、個々の操作についても適用する必要があります。

**Python**

この [先ほどの検証器の設定](#-2--implement-a-middleware-for-the-server)
では、エンドポイント全体に対して `required_scopes=["Admin.Write"]` を使用しています。この
設定を変更すると、別のスコープを必須にできます。これはツールごとの権限チェックではありません。

HostとOriginの検証を有効にして、サーバーをローカルで実行します。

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

ハンドラーは `verifyToken`を使用し、その後、少数のハードコードされた学習用ユーザー
リストと `User.Read` スコープを確認します。実際のアプリケーションでは、信頼できるID
データと各操作に適した認可ルールが必要です。

クライアントは生成したJWTをローカルハンドラーに送信します：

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

ツール、リソース、プロンプトごとに認可を変える必要がある場合もあります。
この例では、ロールを直接ではなくトークンのスコープを確認します。ロールベースのシステムでは、
信頼できるロールと権限の対応付けも必要になります。Python SDKでは、
検証済みアクセストークンをツールハンドラーで利用できます：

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

上記のTypeScriptハンドラーは `User.Read` エンドポイント全体に対して確認しますが、
ツールごとの認可は実装していません。特権操作を実行する前に、
そのエンドポイントのチェックだけに頼るのではなく、
リクエスト固有のチェックを追加してください。

### まとめ

以下の課題で認証とスコープのチェックを適用してみましょう。

## 課題1：ベアラー資格情報を使ってMCPサーバーとクライアントを構築する

ここでは、ヘッダーを通じて資格情報を送信する方法として学んだことを実践します。

## 解答1

[解答1](./code/README.md)

## 課題2：課題1の解決策をJWTを使うようにアップグレードする

最初の解決策を基に、今度は改善してみましょう。 

ローカルの固定ベアラー資格情報をJWTの演習に置き換えます。

## 解答2

[解答2](./solution/README.md)

## チャレンジ

「MCPにRBACを追加する」と同じように、ツールごとのスコープチェックを追加します。ロールベースの
アクセス制御では、信頼できるロールと権限の対応付けも定義し、適用してください。

## まとめ

このレッスンでは、認証、認可、JSON Web Token (JWT),
およびロールベースアクセス制御 (RBAC)を紹介します。ローカルの例は学習用であり、
本番環境で必要なID管理や認可制御の代わりにはなりません。

カスタムJWTを使ってしっかりとした基盤を築きましたが、規模を拡大するにつれて、標準ベースのID管理モデルへ移行しつつあります。EntraやKeycloakのようなIdPを導入すれば、トークンの発行、検証、ライフサイクル管理を信頼できるプラットフォームに任せられます。その分、アプリのロジックやユーザーエクスペリエンスに集中できます。

そのために、さらに [発展的なEntraの章を用意しています](../../05-AdvancedTopics/mcp-security-entra/README.md)

## 理解度を確認する

1. 認証と認可の違いは何ですか？
2. トークンを持っていれば、呼び出し元はすべてのツールを呼び出せますか？

認証は呼び出し元が誰であるかを確認します。認可は、その
呼び出し元に何が許可されているかを決定します。各ツールについて認可を確認してください。トークンだけでは、
すべての操作へのアクセスは許可されません。

## 次のステップ

- 次へ： [MCP向けOAuth](../../05-AdvancedTopics/mcp-oauth2-demo/README.md),
  続いて [Microsoft Entraのセキュリティ](../../05-AdvancedTopics/mcp-security-entra/README.md).
- 任意： [その他のMCPホストを設定する](../12-mcp-hosts/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責事項**：
本書類は AI 翻訳サービス [Co-op Translator](https://github.com/Azure/co-op-translator) を使用して翻訳されています。正確性を期していますが、自動翻訳には誤りや不正確な部分が含まれる可能性があることをご承知おきください。原文の原語版が正式な情報源とみなされるべきです。重要な情報については、専門の人間による翻訳を推奨します。本翻訳の利用により生じたいかなる誤解や解釈違いについても、当方は責任を負いかねます。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->