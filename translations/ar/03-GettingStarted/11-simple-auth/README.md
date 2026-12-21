# مصادقة بسيطة

تستهدف هذه الوحدة [مواصفة MCP ‏2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**المستوى:** متوسط. **الوقت التقديري:** من 60 إلى 120 دقيقة، باستثناء الإعداد.
**المتطلب السابق:** [أمان MCP](../../02-Security/README.md) وخادم MCP
محلي يعمل.

**المسار:** [السابق: أمان MCP](../../02-Security/README.md) |
[التالي: OAuth لـ MCP](../../05-AdvancedTopics/mcp-oauth2-demo/README.md).

تقدّم هذه الوحدة بيانات الاعتماد والتحقق من الرموز قبل درس
OAuth. يصدر خادم التفويض رموز الوصول؛ أما خادم MCP فهو
خادم موارد يتحقق من هذه الرموز قبل منح الوصول. يتطلب مثال Python
جهة إصدار خارجية. تستخدم أمثلة TypeScript بيانات اعتماد تعليمية
محلية، وليست تطبيقًا كاملًا لـ OAuth.

## ما المقصود بالمصادقة؟

Auth اختصار لكلمتي المصادقة والتفويض. والفكرة هي أننا بحاجة إلى القيام بأمرين:

- **المصادقة** تحدد هوية المتصل.
- **التفويض**, هو عملية تحديد ما إذا كان ينبغي للمستخدم الوصول إلى هذه الموارد المحددة التي يطلبها، مثل هذه الطلبات أو المنتجات، أو ما إذا كان مسموحًا له بقراءة المحتوى دون حذفه، على سبيل المثال.

## بيانات الاعتماد: كيف نخبر النظام بهويتنا

يقدّم العميل بيانات اعتماد إلى الخادم. ومن أمثلتها كلمة المرور، أو مفتاح
API، أو رمز وصول. ولا يحدد مفتاح API أو رمز الحامل بالضرورة هوية
شخص بعينه.

يتضمن ذلك إرسالها عبر ترويسة باسم "Authorization" كما يلي:

```http
Authorization: Bearer secret123
```

يوضح هذا بيانات اعتماد من نوع الحامل في مثال توضيحي، وليس مصادقة HTTP Basic. تستخدم Basic صيغة مختلفة للترويسة، `Authorization: Basic <base64(username:password)>`. لا تضع أيًا من نوعي الأسرار في الشيفرة مباشرةً في تطبيق حقيقي. ويعمل التدفق العام على النحو التالي:

يطلب المستخدم بيانات من العميل. ويرسل العميل الطلب وبيانات
اعتماده إلى الخادم. إما أن يعيد الخادم البيانات أو يرد بالرمز
401 عندما تكون بيانات الاعتماد غير صالحة.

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

تتحقق طبقة المصادقة من بيانات الاعتماد قبل تشغيل معالج MCP.
يقوم [تمرين Python](#-2--implement-a-middleware-for-the-server) بتهيئة
SDK للتحقق من الرموز التي توفرها جهة الإصدار واشتراط `Admin.Write` النطاق.
كما يتحقق من أن الطلب الذي لا يتضمن بيانات اعتماد يتلقى تحديًا برمز 401.
أما [تمرين عميل TypeScript](#-3--send-web-request-with-credential-via-header)
فيرسل رمز حامل إلى الخادم التعليمي المحلي.

يتطلب المثال الأساسي لـ Python `mcp:read` بدلًا من ذلك؛ اطلب رمزًا باستخدام
النطاق الذي يتطلبه الخادم الذي تشغّله.

يرفض الخادم بيانات الاعتماد المفقودة أو غير الصالحة برمز 401. وقد تتلقى بيانات اعتماد صالحة
لكنها تفتقر إلى الأذونات المطلوبة ردًا برمز 403.

## تمرين: تنفيذ المصادقة

لنستفد من معرفتنا ونحاول تنفيذها. إليك الخطة:

الخادم

- أنشئ خادم ويب ونسخة من MCP.
- نفّذ برمجية وسيطة للخادم.

العميل 

- أرسل طلب ويب يتضمن بيانات اعتماد عبر الترويسة.

### -1- إنشاء خادم ويب ونسخة من MCP

> [!NOTE]
> تستخدم أمثلة TypeScript الإصدار المعياري 2.4.0 من SDK مع طلبات
> مكتفية ذاتيًا `2026-07-28` ومصادق عليها. لا يوجد تبادل مصافحة للتهيئة
> ولا معرّف جلسة بروتوكول. راجع
> [ما الجديد في MCP: مواصفة 2026-07-28](../../01-CoreConcepts/mcp-2026-07-28.md).

في الخطوة الأولى، نحتاج إلى إنشاء نسخة خادم الويب وخادم MCP.

**Python**

أنشئ خادم MCP باستخدام واجهات المصادقة في Python SDK 2.3.0
وشغّل تطبيق HTTP عديم الحالة. اتبع
[إعداد المثال الأساسي](./code/basic/python/README.md) أو
[إعداد الحل](./solution/python/README.md) في بيئة منفصلة.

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

في هذا الرمز البرمجي، نقوم بما يلي:

- تهيئة أداة التحقق والنطاق المطلوب وبيانات وصفية للموارد المحمية.
- تسجيل أداة ساعة وتشغيل الخادم على عنوان loopback مع التحقق من Host وOrigin.

**TypeScript**

ننشئ هنا نسخة من خادم MCP.

```typescript
import { createMcpHandler, McpServer } from "@modelcontextprotocol/server";
import { toNodeHandler } from "@modelcontextprotocol/node";
```

استخدم `createMcpHandler` لإنشاء خادم جديد لكل طلب. أجرِ المصادقة قبل تمرير الطلب إلى `toNodeHandler`؛ ولا تخزّن وسائل نقل الجلسات:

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

يعالج المعالج HTTP الحديث لكل طلب. ولا يهيئ الجلسات أو يفتح تدفقات GET مستقلة.

بعد ذلك، تحقّق من بيانات الاعتماد الواردة قبل معالجة طلبات MCP.

### -2- تنفيذ برمجية وسيطة للخادم

تتحقق طبقة المصادقة من ترويسة `Authorization` قبل أن يتمكن الطلب من
عرض الأدوات أو قراءة مورد أو استدعاء ميزة أخرى في MCP. توفر Python SDK
هذه الطبقة؛ أما مثال TypeScript فيجري التحقق المحلي من الرمز بنفسه.

**Python**

توفر SDK طبقة المصادقة. بعد تشغيل الخادم، افحص
طلبًا لا يتضمن ترويسة `Authorization` :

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

نرسل هنا رسالة 401 غير مصرّح به لأن العميل أخفق في المصادقة.

ينبغي أن تعيد بيانات الاعتماد غير الصالحة أيضًا 401 Unauthorized. وقد تتلقى بيانات الاعتماد الصالحة
التي لا تملك الأذونات المطلوبة 403 Forbidden. هيّئ أداة التحقق في SDK:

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

يتحقق `JWTVerifier` التطبيق في الحل من جهة الإصدار،
والجمهور والتوقيع وانتهاء الصلاحية والادعاءات المطلوبة باستخدام JWKS الخاصة بجهة الإصدار
(مجموعة مفاتيح الويب JSON):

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

أبقِ بيانات الاعتماد خارج الشيفرة المصدرية وهيّئ جهة الإصدار الموثوقة
ومفاتيحها من خلال إعداد موثوق للنشر.

**TypeScript**

يتحقق خادم Node HTTP المذكور أعلاه من بيانات الاعتماد قبل تمرير الطلبات.

نحتاج إلى ما يلي:

- التفاعل مع متغير الطلب للتحقق من بيانات الاعتماد الممررة في `Authorization` الخاصية.
- التحقق من بيانات الاعتماد، وإذا كانت صالحة، فاسمح للطلب بالمتابعة ودع طلب MCP الخاص بالعميل ينفّذ ما ينبغي (مثل عرض الأدوات أو قراءة مورد أو أي شيء آخر متعلق بـ MCP).

أولًا، اشترط رمزًا تعليميًا من جهة الخادم عند بدء التشغيل:

```typescript
const token = process.env.MCP_TOKEN;
if (!token) throw new Error("Set MCP_TOKEN before starting the server");
```

بعد ذلك، قارن بيانات الاعتماد الواردة في الطلب وارفض المفقودة أو غير الصالحة:

```typescript
const supplied = Buffer.from(req.headers.authorization ?? "");
if (supplied.length !== expected.length || !timingSafeEqual(supplied, expected)) {
  res.writeHead(401, { "WWW-Authenticate": 'Bearer realm="local-mcp-lesson"' }).end("Unauthorized");
  return;
}
```

تعيد بيانات الاعتماد غير الصالحة 401. أما بيانات الاعتماد الصالحة التي لا تملك أذونات كافية لإجراء ما فتعيد 403.

يتابع الطلب المقبول إلى معالج MCP:

```typescript
// Only authenticated requests reach this adapter.
await handler(req, res);
```

أعددنا خادم الويب لقبول برمجية وسيطة تتحقق من بيانات الاعتماد التي يُفترض أن يرسلها العميل. ماذا عن العميل نفسه؟

### -3- إرسال طلب ويب يتضمن بيانات اعتماد عبر الترويسة

علينا التأكد من أن العميل يمرر بيانات الاعتماد عبر الترويسة. وبما أننا سنستخدم عميل MCP للقيام بذلك، فعلينا معرفة كيفية إنجاز ذلك.

**Python**

بالنسبة إلى العميل، علينا تمرير ترويسة تتضمن بيانات اعتمادنا كما يلي:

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

لاحظ كيف نملأ الخاصية `headers` في عميل HTTP كما يلي `headers={"Authorization": f"Bearer {token}"}`. في Python SDK 2.x، تُهيّأ الترويسات والمهل الزمنية والمصادقة على `httpx2.AsyncClient` الذي تمرره إلى `streamable_http_client`.

**TypeScript**

يمكننا حل ذلك على خطوتين:

1. ملء كائن إعدادات ببيانات اعتمادنا.
2. تمرير كائن الإعدادات إلى وسيلة النقل.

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

ترى هنا كيف اضطررنا أعلاه إلى إنشاء كائن `options` ووضع ترويساتنا ضمن الخاصية `requestInit` .

مهم: كيف يمكننا تحسين ذلك من هنا؟ حسنًا، يواجه التطبيق الحالي بعض المشكلات. أولًا، إن تمرير بيانات اعتماد بهذه الطريقة ينطوي على مخاطر كبيرة ما لم تستخدم HTTPS على الأقل. وحتى عندئذ، يمكن سرقة بيانات الاعتماد، لذا تحتاج إلى نظام يتيح لك إبطال الرمز بسهولة وإضافة عمليات تحقق أخرى، مثل معرفة مصدر الطلب حول العالم وما إذا كان يحدث بتكرار مفرط (سلوك شبيه بالروبوت)وباختصار، توجد مجموعة كبيرة من الأمور التي ينبغي مراعاتها. 

هذا المثال المحلي نقطة بداية للتعلم، وليس تصميمًا لمصادقة
جاهز للإنتاج. بعد ذلك، استكشف تنسيق رمز الويب JSON ((JWT)) وما
يلزم تصميمًا قائمًا على الرموز من عمليات تحقق إضافية.

## رموز الويب JSON، JWT

يحتوي JWT على ادعاءات، وغالبًا ما يكون موقّعًا كي يتمكن المستلِم من التحقق من
سلامته. لكن JWT وحده لا يصادق على هوية المتصل ولا يضمن
تفويضًا آمنًا:

- **تحقق قبل الاستخدام.** تحقق من التوقيع والخوارزمية المسموح بها وجهة الإصدار
  والجمهور وانتهاء الصلاحية وأي ادعاءات أخرى تقتضيها سياستك. فك ترميز الرمز
  لا يعني التحقق من صلاحيته.
- **قيّد الوصول.** تحقق من النطاقات أو الأدوار لكل عملية. فالادعاءات لا
  تفرض الأذونات تلقائيًا، كما أن الحمولة الموقّعة ليست بالضرورة
  مشفرة.
- **احمِ بيانات الاعتماد.** استخدم HTTPS خارج عنوان loopback المحلي، وتجنب مشاركة
  الرموز، واستخدم مدد صلاحية قصيرة تناسب التطبيق.
- **خطط للإبطال.** الرمز المستقل لا يوفّر الإبطال أو
  الاستعلام عن الحالة تلقائيًا. يتطلب ذلك دعمًا من نظام الهوية
  وخادم الموارد.

يمكن لموفري الهوية إصدار الرموز كجزء من تدفقات OAuth وOpenID Connect
تدفقات. يوضح هذا التمرين المحلي آلية عمل الرموز، لا تدفق OAuth كاملًا.

## استكشاف التحقق من JWT

إذًا، التغييرات التي نحتاج إلى إجرائها على مستوى عام هي:

- **تعلّم إنشاء رمز JWT** وإعداده للإرسال من العميل إلى الخادم.
- **التحقق من رمز JWT**, وإذا كان صالحًا، السماح للعميل بالوصول إلى مواردنا.
- **التخزين الآمن للرمز**. كيفية تخزين هذا الرمز.
- **حماية المسارات**. علينا حماية المسارات؛ وفي حالتنا، علينا حماية المسارات وميزات MCP المحددة.
- **مراعاة تجديد الرمز**. قد يصدر نظام الهوية في بيئة إنتاج رموز
  تحديث ويدوّرها؛ لكن هذا التمرين المحلي لا ينفذ هذا التدفق.

### -1- إنشاء رمز JWT

أولًا، يتكون رمز JWT من الأجزاء التالية:

- **الترويسة**, الخوارزمية المستخدمة ونوع الرمز.
- **الحمولة**, الادعاءات، مثل sub (المستخدم أو الكيان الذي يمثله الرمز. وفي سياق المصادقة، يكون عادةً معرّف المستخدم)، وexp (وقت انتهاء صلاحيته) الدور (الدور)
- **التوقيع**, موقّعًا باستخدام سر أو مفتاح خاص.

لهذا، سنحتاج إلى إنشاء الترويسة والحمولة والرمز المُرمّز.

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

في الشيفرة أعلاه، قمنا بما يلي:

- وقّعنا رمزًا باستخدام RS256 ومفتاح RSA خاص مولّد.
- أضفنا ادعاءات جهة الإصدار والجمهور والموضوع ومعرّف العميل والنطاق ووقت الإصدار وانتهاء الصلاحية
  ثم تحققنا من الرمز باستخدام المفتاح العام المقابل.

**TypeScript**

سنحتاج هنا إلى بعض التبعيات التي تساعدنا على إنشاء رمز JWT.
اتبع [دليل حل TypeScript](./solution/typescript/README.md) للاطلاع على
الإعداد. يستبدل المُنشئ `.env.token` من دون طباعة الرمز أو
تعديل `.env`. لا تشارك الرمز أو تودع الملف في المستودع.
في أنظمة POSIX، يقيّد المُنشئ صلاحيات ملفات الرموز الجديدة والموجودة لتكون
متاحة للمالك وحده قبل الكتابة إليها. وفي Windows، قيّد ACL للملف بنفسك؛
فبتات وضع POSIX لا توفر حماية ACL في Windows.

التبعيات

```sh

npm install jsonwebtoken
npm install --save-dev @types/jsonwebtoken
```

والآن بعد أن أعددنا ذلك، لننشئ الترويسة والحمولة، ومن ثم الرمز المُرمّز.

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

هذا الرمز:

موقّع باستخدام HS256
صالح لمدة ساعة واحدة
يتضمن ادعاءات مثل sub وname وadmin وiat وexp.

### -2- التحقق من رمز

سنحتاج أيضًا إلى التحقق من الرمز. ينبغي إجراء ذلك على الخادم للتأكد من أن ما يرسله العميل صالح بالفعل. وهناك العديد من عمليات التحقق التي ينبغي إجراؤها، بدءًا من التحقق من بنيته وصولًا إلى صلاحيته. ونشجعك أيضًا على إضافة عمليات تحقق أخرى لمعرفة ما إذا كان المستخدم موجودًا في نظامك وغير ذلك.

للتحقق من رمز، علينا فك ترميزه كي نتمكن من قراءته ثم البدء بفحص صلاحيته:

**Python**

```python
# After defining demonstrate() from the JWT lab:
claims = demonstrate()
print(claims)
```

تتحقق الدالة `demonstrate` من التوقيع باستخدام المفتاح العام، كما
تفحص الادعاءات المُهيّأة. وتؤدي حالات فشل التحقق إلى رفع استثناء.

**TypeScript**

علينا هنا استدعاء `jwt.verify` للحصول على نسخة مفكوكة الترميز من الرمز يمكننا تحليلها لاحقًا. وإذا فشل هذا الاستدعاء، فهذا يعني أن بنية الرمز غير صحيحة أو أنه لم يعد صالحًا. 

```typescript
const claims = verifyToken(token);
if (!claims) throw new Error("Invalid or expired token");
```

ملاحظة: كما ذكرنا سابقًا، ينبغي إجراء عمليات تحقق إضافية للتأكد من أن هذا الرمز يشير إلى مستخدم في نظامنا ومن أن المستخدم يملك الأذونات التي يدّعي امتلاكها.

بعد ذلك، لنلقِ نظرة على التحكم في الوصول المستند إلى الأدوار، المعروف أيضًا باسم RBAC.

## إضافة التحكم في الوصول المستند إلى الأدوار

الفكرة هي التعبير عن امتلاك الأدوار المختلفة أذونات مختلفة. فمثلًا، نفترض أن المسؤول يستطيع فعل كل شيء، وأن المستخدم العادي يستطيع القراءة/والكتابة، بينما لا يستطيع الضيف سوى القراءة. لذلك، إليك بعض مستويات الأذونات الممكنة:

- Admin.Write 
- User.Read
- Guest.Read

الأدوار ونطاقات OAuth ليست الشيء نفسه: فقد يربط نظام الهوية الأدوار
بالنطاقات، لكن الأمثلة التالية تتحقق من النطاقات بدلًا من تنفيذ هذا
الربط. وينطبق التحقق على مستوى نقطة النهاية على كل طلب؛ أما التفويض
الأدق فيجب فرضه أيضًا على العمليات الفردية.

**Python**

يستخدم [إعداد أداة التحقق السابق](#-2--implement-a-middleware-for-the-server)
النطاق `required_scopes=["Admin.Write"]` لكامل نقطة النهاية. غيّر هذا
الإعداد لطلب نطاق مختلف. وهذا ليس تحققًا من الأذونات لكل أداة.

شغّل الخادم محليًا مع التحقق من Host وOrigin:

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

يتحقق معالج Node HTTP هذا من الرمز قبل تمرير كل طلب.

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

يستخدم المعالج `verifyToken`، ثم يتحقق من قائمة صغيرة ثابتة لمستخدمين تعليميين
و `User.Read` النطاق. يحتاج التطبيق الحقيقي إلى بيانات هوية موثوقة
وقواعد تفويض ملائمة لكل عملية.

يرسل العميل JWT الذي أنشأه إلى المعالج المحلي:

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

بعد ذلك، تحقّق من التفويض لأداة MCP محددة.

### -3- إضافة RBAC إلى MCP

قد يختلف التفويض أيضًا حسب الأداة أو المورد أو المطالبة. هذا
المثال يتحقق من نطاق الرمز، وليس من الدور مباشرة. كما أن النظام القائم على الأدوار
سيحتاج أيضًا إلى تعيين موثوق من الأدوار إلى الأذونات. تتيح حزمة SDK لـ Python
رمز الوصول الذي تم التحقق منه في معالج الأداة:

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

يتحقق المعالج المكتوب بـ TypeScript أعلاه من `User.Read` على مستوى نقطة النهاية بالكامل؛ لكنه
لا ينفّذ التفويض لكل أداة. أضف تحققًا خاصًا بالطلب قبل
تنفيذ أي عملية ذات امتيازات بدلًا من الاعتماد على تحقق
نقطة النهاية وحده.

### الخلاصة

جرّب تطبيق عمليات التحقق من المصادقة والنطاق في التمارين أدناه.

## التمرين 1: إنشاء خادم وعميل MCP باستخدام بيانات اعتماد حامل

هنا ستطبّق ما تعلمته بشأن إرسال بيانات الاعتماد عبر الرؤوس.

## الحل 1

[الحل 1](./code/README.md)

## التمرين 2: ترقية حل التمرين 1 لاستخدام JWT

استخدم الحل الأول، ولكن لنحسّنه هذه المرة. 

استبدل بيانات اعتماد الحامل المحلية الثابتة بتمرين JWT.

## الحل 2

[الحل 2](./solution/README.md)

## تحدٍّ

أضف عمليات تحقق من النطاق لكل أداة، مثل تلك الموجودة في «إضافة RBAC إلى MCP». وللتحكم
في الوصول القائم على الأدوار، عرّف أيضًا تعيينًا موثوقًا من الأدوار إلى الأذونات وطبّقه.

## ملخص

يقدّم هذا الدرس المصادقة والتفويض ورموز الويب JSON ((JWT)),
والتحكم في الوصول القائم على الأدوار ((RBAC)). الأمثلة المحلية أدوات تعليمية،
وليست بديلًا عن ضوابط الهوية والتفويض المستخدمة في بيئة الإنتاج.

لقد أرسينا أساسًا متينًا باستخدام JWT مخصّصة، ولكن مع التوسع، نتجه نحو نموذج هوية يستند إلى المعايير. يتيح لنا اعتماد موفّر هوية مثل Entra أو Keycloak إسناد إصدار الرموز والتحقق منها وإدارة دورة حياتها إلى منصة موثوقة، مما يتيح لنا التركيز على منطق التطبيق وتجربة المستخدم.

ولهذا، لدينا فصل أكثر [تقدمًا عن Entra](../../05-AdvancedTopics/mcp-security-entra/README.md)

## تحقق من فهمك

1. ما الفرق بين المصادقة والتفويض؟
2. هل امتلاك رمز يعني أن بإمكان المستدعي استدعاء كل أداة؟

تحدد المصادقة هوية المستدعي. أما التفويض فيحدد ما
يجوز لذلك المستدعي فعله. تحقّق من التفويض لكل أداة؛ فالرمز وحده لا
يمنح حق الوصول إلى كل عملية.

## ما الخطوة التالية؟

- التالي: [OAuth لـ MCP](../../05-AdvancedTopics/mcp-oauth2-demo/README.md),
  يليه [أمان Microsoft Entra](../../05-AdvancedTopics/mcp-security-entra/README.md).
- اختياري: [إعداد مضيفي MCP آخرين](../12-mcp-hosts/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**تنويه**:
تمت ترجمة هذا المستند باستخدام خدمة الترجمة بالذكاء الاصطناعي [Co-op Translator](https://github.com/Azure/co-op-translator). بينما نسعى للدقة، يرجى العلم أن الترجمات الآلية قد تحتوي على أخطاء أو عدم دقة. يجب اعتبار المستند الأصلي بلغته الأصلية المصدر الرسمي والمعتمد. للمعلومات الهامة، يُنصح بالاستعانة بترجمة بشرية محترفة. نحن غير مسؤولين عن أي سوء فهم أو تفسير ناتج عن استخدام هذه الترجمة.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->