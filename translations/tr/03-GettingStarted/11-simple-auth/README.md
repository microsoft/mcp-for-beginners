# Basit kimlik doğrulama

Bu dersin hedefi [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Seviye:** Orta. **Tahmini süre:** Kurulum hariç 60–120 dakika.
**Ön koşul:** [MCP güvenliği](../../02-Security/README.md) ve çalışan bir
yerel MCP sunucusu.

**İzlenecek yol:** [Önceki: MCP güvenliği](../../02-Security/README.md) |
[Sonraki: MCP için OAuth](../../05-AdvancedTopics/mcp-oauth2-demo/README.md).

Bu ders, OAuth
dersinden önce kimlik bilgilerini ve belirteç doğrulamasını tanıtır. Yetkilendirme sunucusu erişim belirteçleri verir; MCP sunucusu, erişim izni vermeden önce bunları doğrulayan bir
kaynak sunucusudur. Python örneği harici bir belirteç sağlayıcı gerektirir. TypeScript örneklerinde yerel eğitim amaçlı
kimlik bilgileri kullanılır; bunlar eksiksiz bir OAuth uygulaması değildir.
Kimlik doğrulama ve yetkilendirme nedir?

## Kimlik doğrulama ve yetkilendirme derken neyi kastediyoruz?

Kimlik doğrulama ve yetkilendirme, authentication ve authorization terimlerinin kısaltmalarıdır. İki şey yapmamız gerekir:

- **Kimlik doğrulama** istekte bulunanın kimliğini belirler.
- **Yetkilendirme**, bir kullanıcının istediği belirli kaynaklara, örneğin bu siparişlere veya ürünlere erişmesi gerekip gerekmediğini ya da başka bir örnek olarak içeriği silmeden okuyup okuyamayacağını belirleme sürecidir.

## Kim olduğumuzu sisteme nasıl bildiririz: kimlik bilgileri

İstemci, sunucuya bir kimlik bilgisi sunar. Örnek olarak parola, API
anahtarı veya erişim belirteci verilebilir. API anahtarı ya da bearer belirteci, belirli bir kişiyi tanımlamayabilir.
Bunu, aşağıdaki gibi "Authorization" adlı bir başlık üzerinden göndeririz:

Bu, basit bir örnekte bearer kimlik bilgisini gösterir; HTTP Basic kimlik doğrulamasını değil. Basic farklı bir başlık biçimi kullanır,

```http
Authorization: Bearer secret123
```

. Gerçek bir uygulamada bu tür sırları asla koda sabitlemeyin. Genel akış şu şekilde işler: `Authorization: Basic <base64(username:password)>`Kullanıcı istemciden veri ister. İstemci, isteği ve kimlik bilgisini sunucuya gönderir. Kimlik bilgisi geçerli değilse sunucu ya verileri döndürür ya da

401
yanıtını verir.
MCP işleyicisi çalışmadan önce bir kimlik doğrulama katmanı kimlik bilgilerini denetler.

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

Python
alıştırması, [SDK'yi veren tarafından sağlanan belirteçleri doğrulayacak ve](#-2--implement-a-middleware-for-the-server) kapsamı zorunlu kılacak şekilde yapılandırır.
Ayrıca, kimlik bilgisi olmadan yapılan bir isteğin 401 yanıtı aldığını denetler. `Admin.Write` TypeScript istemci
alıştırması, yerel eğitim sunucusuna bir bearer belirteci gönderir.
Python temel örneği bunun yerine [gerektirir; çalıştırdığınız sunucunun istediği](#-3--send-web-request-with-credential-via-header)
kapsam için bir belirteç isteyin.

Sunucu, eksik veya geçersiz kimlik bilgilerini 401 ile reddeder. İzni olmayan geçerli bir kimlik bilgisi 403 yanıtı alabilir. `mcp:read` Alıştırma: Kimlik doğrulamayı uygulama
Bildiklerimizi alıp uygulamaya çalışalım. Plan şöyle:

Sunucu
Bir web sunucusu ve MCP örneği oluşturun.

## Sunucu için bir ara katman yazın.

İstemci

Kimlik bilgisi içeren bir web isteğini başlık üzerinden gönderin.

- -1- Bir web sunucusu ve MCP örneği oluşturun
- TypeScript örneklerinde kimlik doğrulamalı,

kendi kendine yeterli 

- istekler kullanan modüler SDK 2.4.0 kullanılır. Başlatma el sıkışması

### ve protokol oturum kimliği yoktur. Şuraya bakın:

> [!NOTE]
> MCP'de Neler Değişti: 2026-07-28 Spesifikasyonu
> İlk adımda web sunucusu örneğini ve MCP sunucusunu oluşturmamız gerekiyor. `2026-07-28` Python
> Python SDK 2.3.0 kimlik doğrulama arayüzlerini kullanan bir MCP sunucusu oluşturun
> [ve durum bilgisi tutmayan HTTP uygulamasını çalıştırın. Ayrı bir ortamda](../../01-CoreConcepts/mcp-2026-07-28.md).

temel örnek kurulumunu

**veya**

çözüm kurulumunu
izleyin.
[Bu kodda şunları yapıyoruz:](./code/basic/python/README.md) Doğrulayıcıyı, gerekli kapsamı ve korunan kaynak meta verilerini yapılandırın.
[Bir clock aracı kaydedin ve sunucuyu Host ve Origin denetimleriyle loopback üzerinde çalıştırın.](./solution/python/README.md) TypeScript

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

Burada bir MCP sunucusu örneği oluşturuyoruz.

- Her istek için yeni bir sunucu oluşturmak üzere
- kullanın. Kimlik doğrulamasını, isteği

**hedefine iletmeden önce yapın; oturum aktarımlarını saklamayın:**

İşleyici, istek başına modern HTTP hizmeti sunar. Oturumları başlatmaz veya bağımsız GET akışları açmaz.

```typescript
import { createMcpHandler, McpServer } from "@modelcontextprotocol/server";
import { toNodeHandler } from "@modelcontextprotocol/node";
```

Ardından, MCP isteklerini işlemeden önce gelen kimlik bilgisini doğrulayın. `createMcpHandler` -2- Sunucu için ara katman yazın `toNodeHandler`Kimlik doğrulama katmanı, isteğin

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

başlığını denetler; böylece istek araçları listeleyemez, bir kaynağı okuyamaz veya başka bir MCP özelliğini çağıramaz.

Python SDK bu katmanı sağlar; TypeScript örneği kendi yerel belirteç denetimini yapar.

### Python

SDK kimlik doğrulama katmanını sağlar. Sunucu çalışırken, `Authorization` başlığı olmayan bir isteği denetleyin:
İstemci kimlik doğrulamasını geçemediği için burada 401 yetkisiz mesajı gönderiyoruz.
Geçersiz kimlik bilgisi de 401 Unauthorized döndürmelidir. İzni olmayan geçerli bir kimlik bilgisi 403 Forbidden yanıtı alabilir. SDK doğrulayıcısını yapılandırın:

**Çözümdeki**

uygulama; verenin JWKS anahtarlarını kullanarak veren,
audience, imza, sona erme zamanı ve gerekli talepleri doğrular `Authorization` JSON Web Key Set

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

Kimlik bilgilerini kaynak kodda tutmayın; güvenilen vereni ve anahtarlarını güvenilir bir dağıtım yapılandırması üzerinden ayarlayın.

TypeScript
Yukarıdaki Node HTTP sunucusu, istekleri iletmeden önce kimlik bilgilerini denetler.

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

Şunları yapmamız gerekiyor: `JWTVerifier` İstek değişkeniyle etkileşime geçip iletilen kimlik bilgisini
özelliğinde denetleyin.
(Kimlik bilgisini doğrulayın; geçerliyse isteğin devam etmesine izin verin ve istemcinin MCP isteğinin gerekeni yapmasını sağlayın):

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

ör. araçları listelemek, kaynağı okumak veya MCP ile ilgili başka bir işlem yapmak
Öncelikle, başlangıçta sunucu tarafındaki eğitim belirtecini zorunlu kılın:

**Ardından, isteğin kimlik bilgisini karşılaştırın ve eksik ya da geçersizse reddedin:**

Geçersiz kimlik bilgisi 401 döndürür. Bir işlem için yeterli izni olmayan geçerli kimlik bilgisi 403 döndürür.

Kabul edilen istek MCP işleyicisine iletilir:

- Web sunucusunu, istemcinin bize göndermesini umduğumuz kimlik bilgisini denetleyecek bir ara katman kabul edecek şekilde ayarladık. Peki ya istemcinin kendisi? `Authorization` -3- Kimlik bilgisi içeren web isteğini başlık üzerinden gönderme
- İstemcinin kimlik bilgisini başlık üzerinden gönderdiğinden emin olmalıyız. Bunu yapmak için bir MCP istemcisi kullanacağımızdan, bunun nasıl yapıldığını bulmamız gerekiyor. (Python).

İstemci için, kimlik bilgimizi içeren bir başlığı aşağıdaki gibi göndermemiz gerekir:

```typescript
const token = process.env.MCP_TOKEN;
if (!token) throw new Error("Set MCP_TOKEN before starting the server");
```

HTTP istemcisinin

```typescript
const supplied = Buffer.from(req.headers.authorization ?? "");
if (supplied.length !== expected.length || !timingSafeEqual(supplied, expected)) {
  res.writeHead(401, { "WWW-Authenticate": 'Bearer realm="local-mcp-lesson"' }).end("Unauthorized");
  return;
}
```

özelliğini aşağıdaki gibi doldurduğumuza dikkat edin. Python SDK 2.x'te başlıklar, zaman aşımı değerleri ve kimlik doğrulama, ilettiğiniz

üzerinde yapılandırılır

```typescript
// Only authenticated requests reach this adapter.
await handler(req, res);
```

TypeScript

### Bunu iki adımda çözebiliriz:

Kimlik bilgimizi içeren bir yapılandırma nesnesi doldurun.

**Yapılandırma nesnesini aktarıma iletin.**

Yukarıda bir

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

nesnesi oluşturmamız ve başlıklarımızı `headers` özelliğinin altına yerleştirmemiz gerektiğini görüyorsunuz. `headers={"Authorization": f"Bearer {token}"}`ÖNEMLİ: Peki buradan sonra bunu nasıl iyileştirebiliriz? Mevcut uygulamanın bazı sorunları var. Öncelikle, en azından HTTPS kullanmıyorsanız kimlik bilgisini bu şekilde iletmek oldukça risklidir. HTTPS kullansanız bile kimlik bilgisi çalınabilir; bu nedenle belirteci kolayca iptal edebileceğiniz ve nereden geldiği, isteğin çok sık yapılıp yapılmadığı `httpx2.AsyncClient` bot benzeri davranış `streamable_http_client`.

**gibi ek denetimler ekleyebileceğiniz bir sisteme ihtiyacınız var. Kısacası, dikkate alınması gereken pek çok konu var.**

Bu yerel örnek öğrenmeye başlamak içindir; üretim ortamına uygun bir kimlik doğrulama tasarımı değildir. Sonraki adımda JSON Web Token

1. JWT
2. biçimini ve belirteç tabanlı bir tasarımın gerektirdiği ek denetimleri inceleyin.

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

JSON Web Token'lar, JWT `options` Bir JWT talepler içerir ve alıcının bütünlüğünü denetleyebilmesi için genellikle imzalanır. Tek başına JWT, istekte bulunanın kimliğini doğrulamaz veya güvenli yetkilendirmeyi garanti etmez: `requestInit` Kullanmadan önce doğrulayın

İmzayı, izin verilen algoritmayı, vereni, audience değerini, sona erme zamanını ve politikanızın gerektirdiği diğer talepleri denetleyin. Bir belirteci çözümlemek, onu doğrulamak değildir. (Erişimi sınırlayın)Her işlem için kapsamları veya rolleri denetleyin. Talepler izinleri otomatik olarak uygulamaz ve imzalı bir yükün şifrelenmiş olması gerekmez. 

Kimlik bilgilerini koruyun
Yerel loopback dışında HTTPS kullanın, belirteçleri paylaşmaktan kaçının ve uygulamaya uygun kısa süreli geçerlilik belirleyin. (İptal planı yapın) Kendi içinde yeterli bir belirteç, iptal veya iç gözlem olanağını otomatik olarak sağlamaz. Bunlar, kimlik sistemi ve kaynak sunucusu tarafından desteklenmelidir.
Kimlik sağlayıcıları, OAuth ve OpenID Connect akışlarının parçası olarak belirteç verebilir. Bu yerel alıştırma, belirteçlerin işleyişini gösterir; eksiksiz bir OAuth akışını değil.

## JWT doğrulamayı inceleme

Genel hatlarıyla yapmamız gereken değişiklikler şunlardır:
Bir JWT belirteci oluşturmayı öğrenmek
ve istemciden sunucuya gönderilmeye hazır hâle getirmek.

- **Bir JWT belirtecini doğrulamak.** ve geçerliyse istemcinin kaynaklarımıza erişmesine izin vermek.
  Güvenli belirteç depolama
  Bu belirteci nasıl depolayacağımız.
- **Rotaları koruma.** Rotaları korumamız gerekiyor; bizim durumumuzda rotaları ve belirli MCP özelliklerini korumalıyız.
  Belirteç yenilemeyi değerlendirin
  Üretim ortamındaki bir kimlik sistemi yenileme belirteçleri verebilir ve bunları döndürebilir; bu yerel alıştırma bu akışı uygulamaz.
- **-1- JWT belirteci oluşturma.** Öncelikle, JWT belirteci şu bölümlerden oluşur:
  başlık
- **kullanılan algoritma ve belirteç türü..** yük
  sub gibi talepler
  belirtecin temsil ettiği kullanıcı veya varlık. Kimlik doğrulama senaryosunda bu genellikle kullanıcı kimliğidir

, exp
sona erme zamanı

## role

rol

- **imza** gizli anahtarla veya özel anahtarla imzalanır.
- **Bunun için başlığı ve yükü oluşturup bunlardan kodlanmış belirteci üretmemiz gerekiyor.**, Python
- **Yukarıdaki kodda şunları yaptık:**. Oluşturulan bir RSA özel anahtarıyla RS256 kullanarak belirteç imzaladık.
- **Veren, audience, subject, istemci kimliği, kapsam, oluşturulma zamanı ve sona erme zamanı taleplerini ekledik**. ve ardından belirteci ilgili açık anahtarla doğruladık.
- **TypeScript**. Burada JWT belirtecini oluşturmamıza yardımcı olacak bazı bağımlılıklara ihtiyacımız var.
  Kurulum için

### TypeScript çözüm kılavuzunu

izleyin. Oluşturucu, belirteci yazdırmadan

- **veya**, değiştirmeden
- **dosyasını değiştirir. Belirteci paylaşmayın veya dosyayı depoya kaydetmeyin.**, POSIX sistemlerinde oluşturucu, yazmadan önce yeni ve mevcut belirteç dosyalarına erişimi yalnızca dosya sahibine kısıtlar. Windows'ta dosyanın ACL'sini kendiniz kısıtlayın; (POSIX izin bitleri Windows ACL koruması sağlamaz.)Bağımlılıklar (Artık gerekli hazırlığı yaptığımıza göre başlığı ve yükü oluşturalım ve bunlarla kodlanmış belirteci üretelim.) Bu belirteç: (HS256 ile imzalanmıştır)
- **1 saat geçerlidir**, sub, name, admin, iat ve exp gibi talepler içerir.

-2- Bir belirteci doğrulama

**İstemcinin gönderdiğinin gerçekten geçerli olduğundan emin olmak için sunucuda belirteci doğrulamamız da gerekir. Burada yapmamız gereken pek çok denetim vardır; yapısının doğrulanmasından geçerliliğinin denetlenmesine kadar. Ayrıca kullanıcının sisteminizde bulunup bulunmadığını ve daha fazlasını denetlemeniz önerilir.**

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

Bir belirteci doğrulamak için önce onu okuyabilmek üzere çözümlemeli, ardından geçerliliğini denetlemeye başlamalıyız:

- Python
- Bu
  işlevi, açık anahtarla imzayı doğrular ve yapılandırılan talepleri denetler. Doğrulama başarısız olursa bir istisna oluşturulur.

**TypeScript**

Burada belirtecin daha ayrıntılı inceleyebileceğimiz çözülmüş bir sürümünü elde etmek için
çağırmamız gerekiyor. Bu çağrı başarısız olursa belirtecin yapısı hatalıdır veya belirteç artık geçerli değildir. [NOT: Daha önce belirtildiği gibi, bu belirtecin sistemimizdeki bir kullanıcıyı gösterdiğinden ve kullanıcının iddia ettiği haklara sahip olduğundan emin olmak için ek denetimler yapmalıyız.](./solution/typescript/README.md) Şimdi, RBAC olarak da bilinen role dayalı erişim denetimini inceleyelim.
Role dayalı erişim denetimi ekleme `.env.token` Amaç, farklı rollerin farklı izinlere sahip olduğunu ifade etmektir. Örneğin, yöneticinin her şeyi yapabildiğini, normal kullanıcının okuma ve
yazma yapabildiğini, misafirin ise yalnızca okuyabildiğini varsayalım. Buna göre olası izin düzeyleri şunlardır: `.env`Admin.Write
User.Read
Guest.Read
Roller ve OAuth kapsamları aynı şey değildir: Bir kimlik sistemi rolleri kapsamlara eşleyebilir; ancak aşağıdaki örnekler bu eşlemeyi uygulamak yerine kapsamları denetler. Uç noktanın tamamına uygulanan bir denetim her istek için geçerlidir; daha ayrıntılı yetkilendirme, tek tek işlemler için de uygulanmalıdır.

Python

```sh

npm install jsonwebtoken
npm install --save-dev @types/jsonwebtoken
```

Daha önceki doğrulayıcı yapılandırması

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

uç noktanın tamamı için

kullanır. Farklı bir kapsam gerektirmek için bu ayarı değiştirin. Bu, araç başına bir izin denetimi değildir.
Sunucuyu Host ve Origin doğrulamasıyla yerel olarak çalıştırın:
TypeScript

### Bu Node HTTP işleyicisi, her isteği iletmeden önce belirteci denetler.

Bu Node HTTP işleyicisi, her isteği iletmeden önce belirteci denetler.

Kimlik doğrulamayı ekleme

**Örnek başlık**

```python
# After defining demonstrate() from the JWT lab:
claims = demonstrate()
print(claims)
```

Açıklama `demonstrate` Örnek ayrıntıları
Burada örnek ayrıntıları bulunur.

**Daha fazla bilgi**

İlgili kaynaklar `jwt.verify` Bu bölüm, ilgili kaynakları listeler. 

```typescript
const claims = verifyToken(token);
if (!claims) throw new Error("Invalid or expired token");
```

Sonuç

Bu ders, basit kimlik doğrulamayı ve belirteç doğrulamayı tanıttı.

## Sonraki adımlar

Daha fazlasını öğrenmek için/şuraya bakın:

- Kimlik doğrulama temelleri 
- Belirteç doğrulama
- Rol tabanlı erişim denetimi

Özet
İstemciler kimlik bilgilerini istek başlıklarında gönderir.
Sunucular, MCP isteklerini işlemeden önce kimlik bilgilerini doğrulamalıdır.
Üretim sistemleri ek güvenlik denetimleri gerektirir.

**Sonraki ders**

MCP için OAuth'u öğrenmek üzere [OAuth for MCP](#-2--implement-a-middleware-for-the-server)
sayfasına geçin. `required_scopes=["Admin.Write"]` Daha fazla bilgi
Daha fazla bilgi için belgelere bakın.

Teşekkürler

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

**Tamamlandı**

Dersin sonu.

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

İşleyici `verifyToken`, ardından sabit kodlanmış küçük bir öğretim kullanıcısı
listesini ve `User.Read` kapsamını denetler. Gerçek bir uygulama, güvenilir kimlik
verileri ve her işleme uygun yetkilendirme kuralları gerektirir.

İstemci, oluşturduğu JWT'yi yerel işleyiciye gönderir:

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

Ardından belirli bir MCP aracı için yetkilendirmeyi denetleyin.

### MCP'ye RBAC ekleyin

Yetkilendirmenin araca, kaynağa veya isteme göre de farklılık göstermesi gerekebilir. Bu
örnek, doğrudan rolü değil bir token kapsamını denetler. Rol tabanlı bir sistemde
rollerden izinlere güvenilir bir eşleme de gerekir. Python SDK'sı, doğrulanmış erişim token'ını
bir araç işleyicisinde kullanılabilir hâle getirir:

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

Yukarıdaki TypeScript işleyicisi `User.Read` tüm uç nokta için denetim yapar;
araç başına yetkilendirme uygulamaz. Yalnızca bu uç nokta denetimine güvenmek yerine,
yetki gerektiren herhangi bir işlemi gerçekleştirmeden önce
isteğe özgü bir denetim ekleyin.

### Özetle

Aşağıdaki ödevlerde kimlik doğrulama ve kapsam denetimlerini uygulamayı deneyin.

## Ödev 1: Taşıyıcı kimlik bilgisi kullanan bir MCP sunucusu ve istemcisi oluşturun

Burada, kimlik bilgilerini üstbilgiler aracılığıyla göndermeyle ilgili öğrendiklerinizi uygulayacaksınız.

## Çözüm 1

[Çözüm 1](./code/README.md)

## Ödev 2: Ödev 1'deki çözümü JWT kullanacak şekilde yükseltin

İlk çözümü alın; bu kez onu geliştirelim. 

Yerel ve sabit taşıyıcı kimlik bilgisini JWT alıştırmasındakiyle değiştirin.

## Çözüm 2

[Çözüm 2](./solution/README.md)

## Meydan okuma

"MCP'ye RBAC ekleyin" bölümündekilere benzer araç başına kapsam denetimleri ekleyin. Rol tabanlı
erişim denetimi için güvenilir bir rol-izin eşlemesi de tanımlayıp uygulayın.

## Özet

Bu derste kimlik doğrulama, yetkilendirme, JSON Web Token'ları (JWT'ler),
ve rol tabanlı erişim denetimi (RBAC)tanıtılmaktadır. Yerel örnekler birer öğretim aracıdır;
üretim ortamına yönelik kimlik ve yetkilendirme denetimlerinin yerini tutmaz.

Özel JWT'lerle sağlam bir temel oluşturduk; ancak ölçek büyüdükçe standartlara dayalı bir kimlik modeline geçiyoruz. Entra veya Keycloak gibi bir IdP benimsemek, token'ların oluşturulması, doğrulanması ve yaşam döngüsünün yönetilmesi işlerini güvenilir bir platforma devretmemizi sağlar; böylece uygulama mantığına ve kullanıcı deneyimine odaklanabiliriz.

Bunun için, Entra konusunda [ileri düzey bir bölümümüz var](../../05-AdvancedTopics/mcp-security-entra/README.md)

## Anladığınızı kontrol edin

1. Kimlik doğrulama ile yetkilendirme arasındaki fark nedir?
2. Bir token'a sahip olmak, çağıranın tüm araçları çağırabileceği anlamına gelir mi?

Kimlik doğrulama, çağıranın kim olduğunu belirler. Yetkilendirme ise
bu çağıranın neler yapabileceğine karar verir. Her araç için yetkilendirmeyi denetleyin; tek başına bir token
her işleme erişim izni vermez.

## Sırada Ne Var?

- Sıradaki: [MCP için OAuth](../../05-AdvancedTopics/mcp-oauth2-demo/README.md),
  ardından [Microsoft Entra güvenliği](../../05-AdvancedTopics/mcp-security-entra/README.md).
- İsteğe bağlı: [Diğer MCP ana makinelerini ayarlama](../12-mcp-hosts/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Feragatname**:
Bu belge, AI çeviri hizmeti [Co-op Translator](https://github.com/Azure/co-op-translator) kullanılarak çevrilmiştir. Doğruluk için çaba sarf etsek de, otomatik çevirilerin hata veya yanlışlık içerebileceğini lütfen unutmayınız. Orijinal belge, kendi dilinde yetkili kaynak olarak kabul edilmelidir. Kritik bilgiler için profesyonel insan çevirisi önerilir. Bu çevirinin kullanımı sonucu ortaya çıkabilecek yanlış anlamalardan veya yanlış yorumlamalardan sorumlu değiliz.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->