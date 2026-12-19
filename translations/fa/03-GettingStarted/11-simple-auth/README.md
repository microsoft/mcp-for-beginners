# احراز هویت ساده

این درس بر اساس [مشخصات MCP نسخه 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**سطح:** متوسط. **زمان تخمینی:** ۶۰ تا ۱۲۰ دقیقه، بدون احتساب راه‌اندازی.
**پیش‌نیاز:** [امنیت MCP](../../02-Security/README.md) و یک
سرور MCP محلیِ فعال.

**مسیر یادگیری:** [قبلی: امنیت MCP](../../02-Security/README.md) |
[بعدی: OAuth برای MCP](../../05-AdvancedTopics/mcp-oauth2-demo/README.md).

این درس پیش از درس OAuth، اعتبارنامه‌ها و اعتبارسنجی توکن را معرفی می‌کند. در
این فرایند، سرور مجوز توکن‌های دسترسی را صادر می‌کند؛ سرور MCP یک
سرور منابع است که پیش از اعطای دسترسی، آن‌ها را اعتبارسنجی می‌کند. مثال Python
به یک صادرکنندهٔ خارجی نیاز دارد. مثال‌های TypeScript از اعتبارنامه‌های آموزشی محلی استفاده می‌کنند
و پیاده‌سازی کامل OAuth نیستند.

## منظور از احراز هویت چیست؟

Auth کوتاه‌شدهٔ authentication و authorization است. یعنی باید دو کار انجام دهیم:

- **احراز هویت** هویتِ درخواست‌کننده را مشخص می‌کند.
- **مجوزدهی**, فرایندی است که مشخص می‌کند آیا کاربر باید به منابع مشخصی که درخواست کرده است دسترسی داشته باشد یا نه؛ برای مثال، این سفارش‌ها یا این محصولات، یا اینکه اجازه دارد محتوا را بخواند اما آن را حذف نکند.

## اعتبارنامه‌ها: چطور به سیستم می‌گوییم چه کسی هستیم

کلاینت یک اعتبارنامه به سرور ارائه می‌کند. نمونه‌هایی از آن عبارت‌اند از گذرواژه، کلید
API یا توکن دسترسی. کلید API یا توکن حامل لزوماً هویت
فرد خاصی را مشخص نمی‌کند.

این کار با فرستادن آن در سربرگی به نام «Authorization» انجام می‌شود، مانند زیر:

```http
Authorization: Bearer secret123
```

این نمونه، یک اعتبارنامهٔ حامل را در مثالی ساده نشان می‌دهد، نه احراز هویت HTTP Basic. روش Basic از قالب سربرگ متفاوتی استفاده می‌کند، `Authorization: Basic <base64(username:password)>`. در یک برنامهٔ واقعی، هیچ‌کدام از این نوع اسرار را هرگز به‌صورت ثابت در کد قرار ندهید. جریان کلی کار به این شکل است:

کاربر از کلاینت داده می‌خواهد. کلاینت درخواست و اعتبارنامهٔ خود را
به سرور می‌فرستد. سرور یا داده را برمی‌گرداند یا در صورت نامعتبر بودن اعتبارنامه،
با 401 پاسخ می‌دهد.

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

یک لایهٔ احراز هویت پیش از اجرای handler مربوط به MCP، اعتبارنامه‌ها را بررسی می‌کند.
تمرین [Python](#-2--implement-a-middleware-for-the-server) پیکربندی می‌کند
تا SDK توکن‌های ارائه‌شده از سوی صادرکننده را اعتبارسنجی کند و به `Admin.Write` scope نیاز داشته باشد.
همچنین بررسی می‌کند که درخواست بدون اعتبارنامه، چالش 401 دریافت کند.
تمرین [کلاینت TypeScript](#-3--send-web-request-with-credential-via-header)
یک توکن حامل به سرور آموزشی محلی می‌فرستد.

نمونهٔ پایهٔ Python به‌جای آن به `mcp:read` نیاز دارد؛ با
scope موردنیاز سروری که اجرا می‌کنید، توکن درخواست کنید.

سرور اعتبارنامه‌های ناموجود یا نامعتبر را با 401 رد می‌کند. اعتبارنامهٔ معتبر
فاقد مجوز ممکن است پاسخ 403 دریافت کند.

## تمرین: پیاده‌سازی احراز هویت

بیایید دانسته‌هایمان را به کار بگیریم و آن را پیاده‌سازی کنیم. برنامه این است:

سرور

- یک وب‌سرور و نمونهٔ MCP ایجاد کنید.
- یک میان‌افزار برای سرور پیاده‌سازی کنید.

کلاینت 

- درخواست وب را همراه اعتبارنامه و از طریق سربرگ بفرستید.

### -۱- ایجاد وب‌سرور و نمونهٔ MCP

> [!NOTE]
> مثال‌های TypeScript از SDK ماژولار نسخهٔ 2.4.0 با درخواست‌های
> مستقل `2026-07-28` احراز هویت‌شده استفاده می‌کنند. هیچ دست‌دهی برای مقداردهی اولیه
> یا شناسهٔ نشست پروتکل وجود ندارد. ببینید:
> [چه چیزهایی در MCP تغییر کرده است: مشخصات نسخهٔ 2026-07-28](../../01-CoreConcepts/mcp-2026-07-28.md).

در گام نخست باید نمونهٔ وب‌سرور و MCP Server را ایجاد کنیم.

**Python**

با رابط‌های احراز هویت SDK نسخهٔ 2.3.0 مربوط به Python یک سرور MCP ایجاد کنید
و برنامهٔ HTTP بدون حالت آن را اجرا کنید. از
[راه‌اندازی نمونهٔ پایه](./code/basic/python/README.md) یا
[راه‌اندازی راهکار](./solution/python/README.md) در محیطی جداگانه پیروی کنید.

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

در این کد:

- تأییدکننده، scope موردنیاز و فرادادهٔ منبع محافظت‌شده را پیکربندی می‌کنیم.
- یک ابزار ساعت ثبت می‌کنیم و سرور را روی loopback، همراه با بررسی‌های Host و Origin اجرا می‌کنیم.

**TypeScript**

در اینجا یک نمونهٔ MCP Server ایجاد می‌کنیم.

```typescript
import { createMcpHandler, McpServer } from "@modelcontextprotocol/server";
import { toNodeHandler } from "@modelcontextprotocol/node";
```

از `createMcpHandler` برای ساخت سروری تازه برای هر درخواست استفاده کنید. پیش از ارسال درخواست به `toNodeHandler`احراز هویت کنید؛ transportهای نشست را ذخیره نکنید:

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

این handler از HTTP مدرنِ درخواست‌به‌درخواست ارائه می‌کند. نشست‌ها را راه‌اندازی نمی‌کند و جریان‌های GET مستقل باز نمی‌کند.

در گام بعد، پیش از رسیدگی به درخواست‌های MCP، اعتبارنامهٔ دریافتی را اعتبارسنجی کنید.

### -۲- پیاده‌سازی میان‌افزار برای سرور

لایهٔ احراز هویت، سربرگ `Authorization` را بررسی می‌کند، پیش از آنکه درخواست
بتواند ابزارها را فهرست کند، منبعی را بخواند یا قابلیت دیگری از MCP را فراخوانی کند. SDK مربوط به Python
این لایه را فراهم می‌کند؛ مثال TypeScript بررسی توکن محلی خود را انجام می‌دهد.

**Python**

SDK لایهٔ احراز هویت را فراهم می‌کند. وقتی سرور فعال است، یک
درخواست فاقد سربرگ `Authorization` را بررسی کنید:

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

در اینجا پیام 401 unauthorized می‌فرستیم، چون کلاینت در احراز هویت ناموفق است.

اعتبارنامهٔ نامعتبر نیز باید پاسخ 401 Unauthorized برگرداند. اعتبارنامهٔ معتبر
فاقد مجوز می‌تواند پاسخ 403 Forbidden دریافت کند. تأییدکنندهٔ SDK را پیکربندی کنید:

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

پیاده‌سازی `JWTVerifier` در راهکار، صادرکننده،
مخاطب، امضا، تاریخ انقضا و ادعاهای لازم را با استفاده از JWKS صادرکننده اعتبارسنجی می‌کند؛
(مجموعهٔ کلیدهای وب JSON):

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

اعتبارنامه‌ها را از کد منبع دور نگه دارید و صادرکنندهٔ مورد اعتماد و
کلیدهای آن را از طریق پیکربندی مورد اعتمادِ محیط استقرار تنظیم کنید.

**TypeScript**

سرور HTTP مربوط به Node که در بالا آمده، پیش از ارسال درخواست‌ها آن‌ها را بررسی می‌کند.

باید:

- با متغیر درخواست تعامل کنیم تا اعتبارنامهٔ فرستاده‌شده را در `Authorization` ویژگی بررسی کنیم.
- اعتبارنامه را اعتبارسنجی کنیم و اگر معتبر بود، اجازه دهیم درخواست ادامه پیدا کند و درخواست MCP کلاینت کار موردنظر را انجام دهد؛ (برای مثال، ابزارها را فهرست کند، منبعی را بخواند یا کار دیگری مربوط به MCP انجام دهد).

ابتدا هنگام راه‌اندازی، یک توکن آموزشیِ سمت سرور الزامی کنید:

```typescript
const token = process.env.MCP_TOKEN;
if (!token) throw new Error("Set MCP_TOKEN before starting the server");
```

سپس اعتبارنامهٔ درخواست را مقایسه کنید و در صورت نبودن یا نامعتبر بودن آن، درخواست را رد کنید:

```typescript
const supplied = Buffer.from(req.headers.authorization ?? "");
if (supplied.length !== expected.length || !timingSafeEqual(supplied, expected)) {
  res.writeHead(401, { "WWW-Authenticate": 'Bearer realm="local-mcp-lesson"' }).end("Unauthorized");
  return;
}
```

اعتبارنامهٔ نامعتبر پاسخ 401 برمی‌گرداند. اعتبارنامهٔ معتبر که مجوز کافی برای یک عملیات ندارد، پاسخ 403 برمی‌گرداند.

درخواست پذیرفته‌شده به handler مربوط به MCP می‌رسد:

```typescript
// Only authenticated requests reach this adapter.
await handler(req, res);
```

وب‌سرور را طوری آماده کرده‌ایم که میان‌افزاری برای بررسی اعتبارنامه‌ای که امیدواریم کلاینت برایمان بفرستد، بپذیرد. خود کلاینت چطور؟

### -۳- فرستادن درخواست وب همراه اعتبارنامه از طریق سربرگ

باید مطمئن شویم کلاینت اعتبارنامه را در سربرگ می‌فرستد. چون برای این کار از کلاینت MCP استفاده می‌کنیم، باید ببینیم این کار چطور انجام می‌شود.

**Python**

برای کلاینت باید سربرگی حاوی اعتبارنامه‌مان بفرستیم، مانند زیر:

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

دقت کنید که چطور `headers` کلاینت HTTP را به این شکل مقداردهی می‌کنیم `headers={"Authorization": f"Bearer {token}"}`. در Python SDK نسخهٔ 2.x، سربرگ‌ها، مهلت‌های زمانی و احراز هویت در `httpx2.AsyncClient` تنظیم می‌شوند؛ همان شیئی که به `streamable_http_client`.

**TypeScript**

می‌توانیم این کار را در دو گام انجام دهیم:

1. یک شیء پیکربندی حاوی اعتبارنامه‌مان ایجاد کنیم.
2. شیء پیکربندی را به transport بدهیم.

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

در بالا می‌بینید که باید یک شیء `options` ایجاد می‌کردیم و سربرگ‌هایمان را زیر ویژگی `requestInit` قرار می‌دادیم.

مهم: اما از اینجا چطور می‌توانیم آن را بهتر کنیم؟ پیاده‌سازی فعلی مشکلاتی دارد. اول اینکه انتقال اعتبارنامه به این شکل، مگر اینکه دست‌کم HTTPS داشته باشید، بسیار پرخطر است. حتی در این صورت هم ممکن است اعتبارنامه به سرقت برود؛ بنابراین به سیستمی نیاز دارید که بتوانید توکن را به‌سادگی باطل کنید و بررسی‌های بیشتری، مانند اینکه درخواست از کجای دنیا می‌آید یا آیا بیش از حد تکرار می‌شود، انجام دهید؛ (رفتار شبیه ربات)؛ خلاصه اینکه باید به مجموعهٔ بزرگی از ملاحظات توجه کرد. 

این مثال محلی نقطهٔ شروعی برای یادگیری است، نه یک طراحی احراز هویت
مناسب محیط عملیاتی. در ادامه، قالب JSON Web Token یا (توکن وب JSON) و
بررسی‌های بیشتری را که یک طراحی مبتنی بر توکن نیاز دارد، بررسی کنید.

## توکن‌های وب JSON، یا JWT

یک JWT شامل ادعاهاست و اغلب امضا می‌شود تا دریافت‌کننده بتواند یکپارچگی آن را بررسی کند.
یک JWT به‌تنهایی درخواست‌کننده را احراز هویت نمی‌کند و مجوزدهی امن را تضمین
نمی‌کند:

- **پیش از استفاده اعتبارسنجی کنید.** امضا، الگوریتم مجاز، صادرکننده،
  مخاطب، تاریخ انقضا و هر ادعای دیگری را که خط‌مشی شما لازم می‌داند بررسی کنید. رمزگشایی توکن
  به‌معنای اعتبارسنجی آن نیست.
- **دسترسی را محدود کنید.** برای هر عملیات، scopeها یا نقش‌ها را بررسی کنید. ادعاها
  به‌طور خودکار مجوزها را اعمال نمی‌کنند و محتوای امضاشده لزوماً
  رمزگذاری نشده است.
- **از اعتبارنامه‌ها محافظت کنید.** خارج از loopback محلی از HTTPS استفاده کنید، از به‌اشتراک‌گذاری
  توکن‌ها بپرهیزید و طول عمر کوتاهی متناسب با برنامه در نظر بگیرید.
- **برای ابطال برنامه‌ریزی کنید.** توکن خودبسنده به‌طور خودکار امکان
  ابطال یا درون‌نگری فراهم نمی‌کند. این قابلیت‌ها به پشتیبانی سامانهٔ هویت
  و سرور منابع نیاز دارند.

ارائه‌دهندگان هویت می‌توانند توکن‌ها را در جریان‌های OAuth و OpenID Connect صادر کنند.
این تمرین محلی سازوکار توکن را نشان می‌دهد، نه یک جریان کامل OAuth را.

## بررسی اعتبارسنجی JWT

پس تغییراتی که در سطح کلی باید انجام دهیم عبارت‌اند از:

- **یادگیری ساخت یک توکن JWT** و آماده‌کردن آن برای ارسال از کلاینت به سرور.
- **اعتبارسنجی توکن JWT**, و در صورت معتبر بودن، اجازه‌دادن به کلاینت برای دسترسی به منابعمان.
- **ذخیره‌سازی امن توکن**. اینکه این توکن را چطور ذخیره می‌کنیم.
- **محافظت از مسیرها**. باید از مسیرها محافظت کنیم؛ در مورد ما، باید مسیرها و قابلیت‌های مشخص MCP را محافظت کنیم.
- **تمدید توکن را در نظر بگیرید**. یک سامانهٔ هویت عملیاتی ممکن است توکن‌های
  نوسازی صادر و چرخش دهد؛ این تمرین محلی آن جریان را پیاده‌سازی نمی‌کند.

### -۱- ساخت یک توکن JWT

ابتدا، یک توکن JWT بخش‌های زیر را دارد:

- **سربرگ**, الگوریتم مورد استفاده و نوع توکن.
- **بار داده**, ادعاهایی مانند sub؛ (کاربر یا موجودیتی که توکن نمایندهٔ آن است. در سناریوی احراز هویت، این معمولاً شناسهٔ کاربر است)، exp؛ (زمان انقضای آن؛) role؛ (نقش؛)
- **امضا**, امضاشده با یک راز یا کلید خصوصی.

برای این کار باید سربرگ و بار داده را بسازیم و از آن‌ها توکن کدگذاری‌شده را تولید کنیم.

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

در کد بالا:

- توکنی را با RS256 و یک کلید خصوصی RSA تولیدشده امضا کردیم.
- ادعاهای صادرکننده، مخاطب، موضوع، شناسهٔ کلاینت، scope، زمان صدور و زمان انقضا را
  افزودیم و سپس توکن را با کلید عمومی متناظر تأیید کردیم.

**TypeScript**

اینجا به چند وابستگی نیاز داریم که در ساخت توکن JWT کمکمان می‌کنند.
از [راهنمای راهکار TypeScript](./solution/typescript/README.md) برای
راه‌اندازی پیروی کنید. مولد آن جایگزین `.env.token` می‌شود، بی‌آنکه توکن را چاپ کند یا
را تغییر دهد `.env`. توکن را به اشتراک نگذارید و فایل را commit نکنید.
در سیستم‌های POSIX، مولد پیش از نوشتن، دسترسی به فایل‌های توکن جدید و موجود را به
مالک فایل محدود می‌کند. در Windows، خودتان ACL فایل را محدود کنید؛
بیت‌های حالت POSIX از ACLهای Windows محافظت نمی‌کنند.

وابستگی‌ها

```sh

npm install jsonwebtoken
npm install --save-dev @types/jsonwebtoken
```

حالا که این موارد را آماده کرده‌ایم، بیایید سربرگ و بار داده را ایجاد کنیم و با آن‌ها توکن کدگذاری‌شده را بسازیم.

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

این توکن:

با HS256 امضا شده است
به‌مدت ۱ ساعت معتبر است
شامل ادعاهایی مانند sub، name، admin، iat و exp است.

### -۲- اعتبارسنجی یک توکن

همچنین باید توکن را اعتبارسنجی کنیم؛ این کار را باید در سرور انجام دهیم تا مطمئن شویم چیزی که کلاینت می‌فرستد واقعاً معتبر است. در اینجا باید بررسی‌های زیادی انجام دهیم؛ از بررسی ساختار تا اعتبار آن. همچنین توصیه می‌شود بررسی‌های دیگری اضافه کنید تا ببینید کاربر در سامانهٔ شما وجود دارد یا نه و موارد دیگر.

برای اعتبارسنجی توکن، باید آن را رمزگشایی کنیم تا بتوانیم بخوانیمش و سپس اعتبار آن را بررسی کنیم:

**Python**

```python
# After defining demonstrate() from the JWT lab:
claims = demonstrate()
print(claims)
```

تابع `demonstrate` امضا را با کلید عمومی تأیید می‌کند و
ادعاهای پیکربندی‌شده را بررسی می‌کند. شکست اعتبارسنجی باعث ایجاد استثنا می‌شود.

**TypeScript**

اینجا باید تابع `jwt.verify` را فراخوانی کنیم تا نسخهٔ رمزگشایی‌شدهٔ توکن را دریافت کنیم و بیشتر بررسی‌اش کنیم. اگر این فراخوانی ناموفق باشد، یعنی ساختار توکن نادرست است یا دیگر معتبر نیست. 

```typescript
const claims = verifyToken(token);
if (!claims) throw new Error("Invalid or expired token");
```

توجه: همان‌طور که پیش‌تر گفته شد، باید بررسی‌های دیگری انجام دهیم تا مطمئن شویم این توکن به کاربری در سامانهٔ ما اشاره می‌کند و کاربر مجوزهایی را که ادعا می‌کند دارد.

در ادامه، کنترل دسترسی مبتنی بر نقش یا RBAC را بررسی می‌کنیم.

## افزودن کنترل دسترسی مبتنی بر نقش

ایده این است که نقش‌های مختلف مجوزهای متفاوتی داشته باشند. برای مثال، فرض می‌کنیم مدیر می‌تواند همه کار انجام دهد، کاربر عادی می‌تواند بخواند و/بنویسد و مهمان فقط می‌تواند بخواند. بنابراین، چند سطح مجوز احتمالی عبارت‌اند از:

- Admin.Write 
- User.Read
- Guest.Read

نقش‌ها و scopeهای OAuth یکسان نیستند: سامانهٔ هویت ممکن است نقش‌ها را به
scopeها نگاشت کند، اما مثال‌های زیر scopeها را بررسی می‌کنند و این
نگاشت را پیاده‌سازی نمی‌کنند. بررسی در سطح کل endpoint برای همهٔ درخواست‌ها اعمال می‌شود؛ مجوزدهی دقیق‌تر
باید برای عملیات منفرد نیز اعمال شود.

**Python**

پیکربندی [تأییدکنندهٔ قبلی](#-2--implement-a-middleware-for-the-server)
از `required_scopes=["Admin.Write"]` برای کل endpoint استفاده می‌کند. این
تنظیم را تغییر دهید تا scope دیگری لازم باشد. این بررسی مجوز در سطح ابزار نیست.

سرور را به‌صورت محلی و همراه با اعتبارسنجی Host و Origin اجرا کنید:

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

این handler مربوط به Node، پیش از ارسال هر درخواست، توکن را بررسی می‌کند.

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

هندلر از `verifyToken`، سپس یک فهرست کوچک و ثابت از کاربران آموزشی
فهرست و `User.Read` محدودهٔ
داده‌های هویتی و قواعد مجوزدهی متناسب با هر عملیات نیاز دارد.

کلاینت JWT تولیدشدهٔ خود را به هندلر محلی می‌فرستد:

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

در مرحلهٔ بعد، مجوزدهی برای یک ابزار MCP مشخص را بررسی کنید.

### -۳- افزودن RBAC به MCP

مجوزدهی ممکن است بسته به ابزار، منبع یا prompt نیز متفاوت باشد. این
مثال محدودهٔ یک توکن را بررسی می‌کند، نه مستقیماً یک نقش را. یک سامانهٔ مبتنی بر نقش
همچنین به نگاشتی مطمئن از نقش‌ها به مجوزها نیاز دارد. SDK پایتون،
توکن دسترسیِ تأییدشده را در اختیار هندلر ابزار قرار می‌دهد:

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

هندلر TypeScript بالا بررسی می‌کند `User.Read` برای کل نقطهٔ پایانی؛ این هندلر
مجوزدهی به‌ازای هر ابزار را پیاده‌سازی نمی‌کند. پیش از انجام هر عملیات دارای امتیاز،
یک بررسی مختص درخواست اضافه کنید و به آن بررسی نقطهٔ پایانی
به‌تنهایی اتکا نکنید.

### جمع‌بندی

در تمرین‌های زیر، بررسی‌های احراز هویت و محدوده را پیاده‌سازی کنید.

## تمرین ۱: ساخت یک سرور و کلاینت MCP با استفاده از اعتبارنامهٔ bearer

در اینجا آنچه را دربارهٔ فرستادن اعتبارنامه‌ها از طریق سرآیندها آموخته‌اید به کار می‌گیرید.

## راه‌حل ۱

[راه‌حل ۱](./code/README.md)

## تمرین ۲: ارتقای راه‌حل تمرین ۱ برای استفاده از JWT

راه‌حل اول را در نظر بگیرید، اما این بار آن را بهبود می‌دهیم. 

اعتبارنامهٔ bearer ثابت و محلی را با تمرین JWT جایگزین کنید.

## راه‌حل ۲

[راه‌حل ۲](./solution/README.md)

## چالش

بررسی‌های محدوده به‌ازای هر ابزار، مانند موارد بخش «افزودن RBAC به MCP» را اضافه کنید. برای کنترل
دسترسی مبتنی بر نقش، نگاشتی مطمئن از نقش‌ها به مجوزها نیز تعریف و اعمال کنید.

## خلاصه

این درس، احراز هویت، مجوزدهی، توکن‌های وب JSON ((JWT)),
و کنترل دسترسی مبتنی بر نقش ((RBAC))را معرفی می‌کند. نمونه‌های محلی ابزارهای آموزشی‌اند،
نه جایگزینی برای کنترل‌های هویت و مجوزدهی در محیط عملیاتی.

با JWTهای سفارشی، پایه‌ای محکم بنا کرده‌ایم؛ اما با گسترش کار، به‌سمت یک الگوی هویتی مبتنی بر استاندارد حرکت می‌کنیم. به‌کارگیری یک IdP مانند Entra یا Keycloak به ما امکان می‌دهد صدور، اعتبارسنجی و مدیریت چرخهٔ عمر توکن‌ها را به یک پلتفرم مورداعتماد واگذار کنیم و در نتیجه بر منطق برنامه و تجربهٔ کاربر تمرکز کنیم.

برای این منظور، فصلی [پیشرفته‌تر دربارهٔ Entra داریم](../../05-AdvancedTopics/mcp-security-entra/README.md)

## درک خود را بسنجید

1. تفاوت احراز هویت و مجوزدهی چیست؟
2. آیا داشتن یک توکن به این معناست که فراخواننده می‌تواند هر ابزاری را اجرا کند؟

احراز هویت مشخص می‌کند فراخواننده کیست. مجوزدهی تعیین می‌کند
آن فراخواننده چه کاری می‌تواند انجام دهد. مجوز هر ابزار را بررسی کنید؛ یک توکن به‌تنهایی
دسترسی به همهٔ عملیات را اعطا نمی‌کند.

## گام بعدی

- بعدی: [OAuth برای MCP](../../05-AdvancedTopics/mcp-oauth2-demo/README.md),
  و پس از آن، [امنیت Microsoft Entra](../../05-AdvancedTopics/mcp-security-entra/README.md).
- اختیاری: [راه‌اندازی میزبان‌های MCP دیگر](../12-mcp-hosts/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**سلب مسئولیت**:
این سند با استفاده از سرویس ترجمه هوش مصنوعی [Co-op Translator](https://github.com/Azure/co-op-translator) ترجمه شده است. در حالی که ما در تلاش برای دقت هستیم، لطفاً توجه داشته باشید که ترجمه‌های خودکار ممکن است شامل خطاها یا نادرستی‌هایی باشند. سند اصلی به زبان مادری خود باید به عنوان منبع معتبر در نظر گرفته شود. برای اطلاعات حیاتی، ترجمه حرفه‌ای انسانی توصیه می‌شود. ما در قبال هرگونه سوء تفاهم یا برداشت نادرست ناشی از استفاده از این ترجمه مسئولیتی نداریم.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->