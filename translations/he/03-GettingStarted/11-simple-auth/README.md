# אימות פשוט

השיעור הזה מיועד ל [מפרט MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**רמה:** בינונית. **הערכת זמן:** 60–120 דקות, לא כולל זמן ההתקנה.
**דרישות קדם:** [אבטחת MCP](../../02-Security/README.md) וכן שרת MCP מקומי
פעיל.

**מסלול הלמידה:** [הקודם: אבטחת MCP](../../02-Security/README.md) |
[הבא: OAuth עבור MCP](../../05-AdvancedTopics/mcp-oauth2-demo/README.md).

השיעור הזה מציג אישורים ואימות אסימונים לפני שיעור ה-OAuth
שרת הרשאות מנפיק אסימוני גישה; שרת MCP הוא שרת משאבים
שמאמת אותם לפני מתן גישה. דוגמת Python
דורשת מנפיק חיצוני. דוגמאות TypeScript משתמשות באישורים מקומיים לצורכי לימוד
ואינן מימוש מלא של OAuth.

## למה מתכוונים כשאומרים Auth?

Auth הוא קיצור של authentication (אימות זהות) ושל authorization (הרשאה). הרעיון הוא שעלינו לבצע שני דברים:

- **אימות זהות** קובע את זהותו של מי ששולח את הבקשה.
- **הרשאה**, היא התהליך שבו מבררים אם למשתמש צריכה להיות גישה למשאבים הספציפיים האלה שהוא מבקש, למשל ההזמנות או המוצרים האלה, או אם מותר לו לקרוא את התוכן אך לא למחוק אותו.

## אישורים: כך אנחנו אומרים למערכת מי אנחנו

לקוח מציג אישור לשרת. דוגמאות כוללות סיסמה, מפתח
API או אסימון גישה. מפתח API או אסימון Bearer לא בהכרח מזהים
אדם מסוים.

שולחים אותו בכותרת בשם "Authorization", כך:

```http
Authorization: Bearer secret123
```

הדוגמה מציגה אישור מסוג Bearer להמחשה, ולא אימות HTTP Basic. ב-Basic משתמשים בצורת כותרת שונה, `Authorization: Basic <base64(username:password)>`. לעולם אל תקודדו אף אחד מסוגי הסודות האלה ישירות באפליקציה אמיתית. התהליך הכולל פועל כך:

המשתמש מבקש נתונים מהלקוח. הלקוח שולח את הבקשה ואת האישור שלו
לשרת. השרת מחזיר נתונים או משיב בקוד
401 כשהאישור אינו תקף.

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

שכבת אימות בודקת את האישורים לפני שה-handler של MCP מופעל.
תרגיל [Python](#-2--implement-a-middleware-for-the-server) מגדיר
את ה-SDK כך שיאמת אסימונים שסופקו על ידי המנפיק וידרוש את ההיקף `Admin.Write` .
הוא גם בודק שבקשה ללא אישורים מקבלת אתגר 401.
תרגיל [לקוח TypeScript](#-3--send-web-request-with-credential-via-header)
שולח אסימון Bearer לשרת המקומי לצורכי לימוד.

הדוגמה הבסיסית ב-Python דורשת במקום זאת `mcp:read` ; יש לבקש אסימון עם ההיקף
הנדרש על ידי השרת שבו אתם משתמשים.

השרת דוחה אישורים חסרים או לא תקפים עם 401. אישור תקף
שאין לו את ההרשאה הנדרשת עשוי לקבל 403.

## תרגיל: מימוש אימות

בואו ניישם את מה שלמדנו. הנה התוכנית:

שרת

- צרו שרת אינטרנט ומופע MCP.
- ממשו middleware עבור השרת.

לקוח 

- שלחו בקשת אינטרנט עם אישור בכותרת.

### -1- יצירת שרת אינטרנט ומופע MCP

> [!NOTE]
> דוגמאות TypeScript משתמשות ב-SDK המודולרי 2.4.0 עם בקשות
> מאומתות ועצמאיות. `2026-07-28` אין לחיצת יד לאתחול
> או מזהה הפעלת פרוטוקול. ראו
> [מה השתנה ב-MCP: מפרט 2026-07-28](../../01-CoreConcepts/mcp-2026-07-28.md).

בשלב הראשון עלינו ליצור מופע של שרת האינטרנט ושל שרת MCP.

**Python**

צרו שרת MCP באמצעות ממשקי האימות של Python SDK 2.3.0
והפעילו את אפליקציית ה-HTTP חסרת-המצב שלו. פעלו לפי הגדרות
[הדוגמה הבסיסית](./code/basic/python/README.md) או
[הפתרון](./solution/python/README.md) בסביבה נפרדת.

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

בקוד הזה אנחנו:

- מגדירים מאמת, היקף נדרש ומטא-נתונים של משאב מוגן.
- רושמים כלי שעון ומפעילים את השרת על loopback עם בדיקות Host ו-Origin.

**TypeScript**

כאן אנחנו יוצרים מופע של שרת MCP.

```typescript
import { createMcpHandler, McpServer } from "@modelcontextprotocol/server";
import { toNodeHandler } from "@modelcontextprotocol/node";
```

השתמשו ב `createMcpHandler` כדי ליצור שרת חדש לכל בקשה. בצעו אימות לפני העברת הבקשה אל `toNodeHandler`; אל תשמרו תעבורות session:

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

ה-handler מטפל ב-HTTP מודרני, בקשה אחר בקשה. הוא אינו מאתחל sessions או פותח זרמי GET עצמאיים.

בשלב הבא, אמתו את האישור הנכנס לפני הטיפול בבקשות MCP.

### -2- מימוש middleware עבור השרת

שכבת האימות בודקת את כותרת `Authorization` לפני שבקשה
יכולה להציג כלים, לקרוא משאב או להפעיל תכונת MCP אחרת. ה-SDK של Python
מספק את השכבה הזו; דוגמת TypeScript מבצעת בדיקת אסימון מקומית משלה.

**Python**

ה-SDK מספק את שכבת האימות. כשהשרת פועל, בדקו
בקשה שמשמיטה את כותרת `Authorization` :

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

כאן אנחנו שולחים הודעת 401 Unauthorized, מכיוון שהלקוח נכשל באימות.

גם אישור לא תקף אמור להחזיר 401 Unauthorized. אישור תקף
ללא הרשאה עשוי לקבל 403 Forbidden. הגדירו את מאמת ה-SDK:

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

המימוש `JWTVerifier` בפתרון מאמת את המנפיק,
הקהל, החתימה, תאריך התפוגה וה-claims הנדרשים באמצעות JWKS של המנפיק
((ערכת מפתחות אינטרנט מסוג JSON)):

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

אל תשמרו אישורים בקוד המקור; הגדירו את המנפיק המהימן ואת
המפתחות שלו באמצעות תצורת פריסה מהימנה.

**TypeScript**

שרת ה-HTTP של Node שלמעלה בודק את האישורים לפני העברת הבקשות הלאה.

עלינו:

- לעבוד עם משתנה הבקשה כדי לבדוק את האישור שהועבר במאפיין `Authorization` .
- לאמת את האישור, ואם הוא תקף, לאפשר לבקשה להמשיך ולתת לבקשת ה-MCP של הלקוח לבצע את הפעולה הנדרשת (למשל, להציג כלים, לקרוא משאב או לבצע פעולה אחרת הקשורה ל-MCP).

ראשית, דרשו אסימון לימודי בצד השרת בעת ההפעלה:

```typescript
const token = process.env.MCP_TOKEN;
if (!token) throw new Error("Set MCP_TOKEN before starting the server");
```

לאחר מכן, השוו את האישור שבבקשה ודחו אישור חסר או לא תקף:

```typescript
const supplied = Buffer.from(req.headers.authorization ?? "");
if (supplied.length !== expected.length || !timingSafeEqual(supplied, expected)) {
  res.writeHead(401, { "WWW-Authenticate": 'Bearer realm="local-mcp-lesson"' }).end("Unauthorized");
  return;
}
```

אישור לא תקף מחזיר 401. אישור תקף שאין בו הרשאה מספקת לפעולה מחזיר 403.

בקשה שאושרה ממשיכה ל-handler של MCP:

```typescript
// Only authenticated requests reach this adapter.
await handler(req, res);
```

הגדרנו את שרת האינטרנט כך שיקבל middleware לבדיקת האישור שהלקוח אמור לשלוח לנו. ומה לגבי הלקוח עצמו?

### -3- שליחת בקשת אינטרנט עם אישור בכותרת

עלינו לוודא שהלקוח מעביר את האישור בכותרת. מכיוון שנשתמש לשם כך בלקוח MCP, עלינו להבין איך עושים זאת.

**Python**

בצד הלקוח, עלינו להעביר כותרת עם האישור שלנו, כך:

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

שימו לב איך אנחנו ממלאים את `headers` המאפיין של לקוח ה-HTTP, כך `headers={"Authorization": f"Bearer {token}"}`. ב-Python SDK 2.x, הכותרות, זמני ההמתנה והאימות מוגדרים באובייקט `httpx2.AsyncClient` שמעבירים אל `streamable_http_client`.

**TypeScript**

אפשר לפתור זאת בשני שלבים:

1. מלאו אובייקט תצורה באישור שלנו.
2. העבירו את אובייקט התצורה לתעבורה.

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

כאן רואים שלמעלה היינו צריכים ליצור אובייקט `options` ולהציב את הכותרות תחת המאפיין `requestInit` .

חשוב: איך אפשר לשפר את המימוש מכאן? ובכן, יש בו כמה בעיות. ראשית, העברת אישור בצורה כזאת מסוכנת למדי אם אין לכם לפחות HTTPS. גם אז אפשר לגנוב את האישור, ולכן צריך מערכת שתאפשר לבטל בקלות את האסימון ולהוסיף בדיקות נוספות, כגון מאיזה מקום בעולם מגיעה הבקשה והאם היא מתרחשת בתדירות גבוהה מדי (התנהגות דמוית-בוט). בקיצור, יש שורה ארוכה של סוגיות שצריך להביא בחשבון. 

הדוגמה המקומית הזאת היא נקודת פתיחה ללמידה, ולא תכנון של
מערכת אימות לייצור. בשלב הבא, למדו על פורמט JSON Web Token ((JWT)) ועל
הבדיקות הנוספות הנדרשות בתכנון מבוסס-אסימונים.

## JSON Web Tokens, JWT

JWT מכיל claims ולעיתים קרובות חתום, כך שהמקבל יכול לבדוק את
שלמותו. JWT לבדו אינו מאמת את זהות הפונה או מבטיח
הרשאה מאובטחת:

- **אמתו לפני השימוש.** בדקו את החתימה, האלגוריתם המותר, המנפיק,
  הקהל, תאריך התפוגה וכל claim אחר שהמדיניות שלכם דורשת. פענוח אסימון
  אינו אימות.
- **הגבילו גישה.** בדקו scopes או תפקידים עבור כל פעולה. Claims אינם
  אוכפים הרשאות באופן אוטומטי, ומטען חתום אינו בהכרח
  מוצפן.
- **הגנו על האישורים.** השתמשו ב-HTTPS מחוץ ל-loopback מקומי, הימנעו משיתוף
  אסימונים והשתמשו במשך חיים קצר שמתאים לאפליקציה.
- **תכננו ביטול.** אסימון עצמאי אינו מספק באופן אוטומטי מנגנון
  לביטול או לבדיקה פנימית. לשם כך נדרשת תמיכה ממערכת הזהויות
  ומשרת המשאבים.

ספקי זהויות יכולים להנפיק אסימונים במסגרת זרימות OAuth ו-OpenID Connect
. התרגיל המקומי הזה מדגים את מנגנון האסימונים, ולא זרימת OAuth מלאה.

## בחינת אימות JWT

אם נסכם את השינויים שעלינו לבצע ברמה הכללית, עלינו:

- **ללמוד ליצור אסימון JWT** ולהכין אותו לשליחה מהלקוח לשרת.
- **לאמת אסימון JWT**, ואם הוא תקף, לאפשר ללקוח גישה למשאבים שלנו.
- **אחסון מאובטח של אסימונים**. כיצד אנחנו מאחסנים את האסימון הזה.
- **הגנה על הנתיבים**. עלינו להגן על הנתיבים; במקרה שלנו, עלינו להגן על נתיבים ועל תכונות MCP ספציפיות.
- **בחינת חידוש אסימונים**. מערכת זהויות לייצור עשויה להנפיק ולסובב
  אסימוני רענון; התרגיל המקומי הזה אינו מממש את התהליך הזה.

### -1- יצירת אסימון JWT

ראשית, לאסימון JWT יש את החלקים הבאים:

- **כותרת**, האלגוריתם שבו נעשה שימוש וסוג האסימון.
- **מטען**, claims, כגון sub (המשתמש או הישות שהאסימון מייצג. בתרחיש אימות, בדרך כלל מדובר במזהה המשתמש), exp (מועד פקיעת התוקף שלו) role (התפקיד)
- **חתימה**, חתימה באמצעות סוד או מפתח פרטי.

לשם כך, נצטרך ליצור את הכותרת ואת המטען, ומתוכם את האסימון המקודד.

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

בקוד שלמעלה:

- חתמנו על אסימון באמצעות RS256 ומפתח פרטי RSA שנוצר.
- הוספנו claims של מנפיק, קהל, נושא, מזהה לקוח, scope, זמן הנפקה ותאריך תפוגה
  , ואז אימתנו את האסימון באמצעות המפתח הציבורי המתאים.

**TypeScript**

כאן נצטרך כמה תלויות שיעזרו לנו ליצור את אסימון ה-JWT.
פעלו לפי [מדריך הפתרון ל-TypeScript](./solution/typescript/README.md) להוראות
ההתקנה. המחולל מחליף את `.env.token` בלי להדפיס את האסימון או
לשנות את `.env`. אל תשתפו את האסימון ואל תכניסו את הקובץ ל-commit.
במערכות POSIX, המחולל מגביל את הרשאות הגישה לקובצי אסימונים חדשים וקיימים
לבעלים בלבד לפני הכתיבה. ב-Windows, הגבילו בעצמכם את ה-ACL של הקובץ;
סיביות הרשאה של POSIX אינן מספקות הגנת ACL של Windows.

תלויות

```sh

npm install jsonwebtoken
npm install --save-dev @types/jsonwebtoken
```

עכשיו, משהגדרנו זאת, בואו ניצור את הכותרת ואת המטען ונפיק מהם את האסימון המקודד.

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

האסימון הזה:

חתום באמצעות HS256
תקף למשך שעה אחת
כולל claims כגון sub, name, admin, iat ו-exp.

### -2- אימות אסימון

נצטרך גם לאמת אסימון. עלינו לעשות זאת בשרת כדי לוודא שמה שהלקוח שולח לנו אכן תקף. יש כאן בדיקות רבות שצריך לבצע, החל מאימות המבנה ועד בדיקת התוקף. מומלץ להוסיף בדיקות נוספות כדי לוודא שהמשתמש נמצא במערכת שלכם ועוד.

כדי לאמת אסימון, עלינו לפענח אותו כדי שנוכל לקרוא אותו ואז להתחיל לבדוק את תוקפו:

**Python**

```python
# After defining demonstrate() from the JWT lab:
claims = demonstrate()
print(claims)
```

הפונקציה `demonstrate` מאמתת את החתימה באמצעות המפתח הציבורי ו
בודקת את ה-claims שהוגדרו. כשלים באימות מעלים חריגה.

**TypeScript**

כאן עלינו לקרוא ל `jwt.verify` כדי לקבל גרסה מפוענחת של האסימון שנוכל לנתח בהמשך. אם הקריאה נכשלת, פירוש הדבר שמבנה האסימון שגוי או שהוא כבר אינו תקף. 

```typescript
const claims = verifyToken(token);
if (!claims) throw new Error("Invalid or expired token");
```

הערה: כפי שצוין קודם, עלינו לבצע בדיקות נוספות כדי לוודא שהאסימון הזה מצביע על משתמש במערכת שלנו ושהמשתמש אכן מחזיק בהרשאות שהוא מתיימר להחזיק בהן.

בשלב הבא, נבחן בקרת גישה מבוססת תפקידים, הידועה גם בשם RBAC.

## הוספת בקרת גישה מבוססת תפקידים

הרעיון הוא לבטא שלתפקידים שונים יש הרשאות שונות. לדוגמה, נניח שמנהל יכול לבצע כל פעולה, משתמש רגיל יכול לקרוא/ולכתוב, ואורח יכול לקרוא בלבד. לכן, הנה כמה רמות הרשאה אפשריות:

- Admin.Write 
- User.Read
- Guest.Read

תפקידים והיקפי OAuth אינם זהים: מערכת זהויות עשויה למפות תפקידים
להיקפים, אך הדוגמאות הבאות בודקות היקפים ולא מממשות את המיפוי
הזה. בדיקה החלה על נקודת קצה חלה על כל בקשה; יש לאכוף הרשאות
מפורטות יותר גם עבור פעולות בודדות.

**Python**

הגדרת המאמת [הקודמת](#-2--implement-a-middleware-for-the-server)
משתמשת ב `required_scopes=["Admin.Write"]` עבור כל נקודת הקצה. שנו את
ההגדרה הזאת כדי לדרוש היקף אחר. אין כאן בדיקת הרשאות לכלי בנפרד.

הפעילו את השרת באופן מקומי עם אימות Host ו-Origin:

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

ה-handler הזה של Node HTTP בודק את האסימון לפני העברת כל בקשה.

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

המטפל משתמש ב `verifyToken`, ואז בודק רשימה קטנה ומקודדת של משתמשי דוגמה
ואת ה `User.Read` היקף. יישום אמיתי זקוק לנתוני זהות מהימנים
ולכללי הרשאה המתאימים לכל פעולה.

הלקוח שולח את ה-JWT שנוצר למטפל המקומי:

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

כעת, בדקו הרשאות לכלי MCP מסוים.

### -3- הוספת RBAC ל-MCP

ייתכן שיהיה צורך שההרשאות יהיו שונות גם לפי כלי, משאב או הנחיה. הדוגמה הזו
בודקת היקף של אסימון, ולא תפקיד ישירות. מערכת מבוססת תפקידים תצטרך
גם מיפוי מהימן בין תפקידים להרשאות. ה-SDK של Python הופך
את אסימון הגישה שעבר אימות לזמין במטפל של כלי:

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

המטפל ב-TypeScript שמופיע למעלה בודק `User.Read` עבור נקודת הקצה כולה; הוא
אינו מממש הרשאות לכל כלי בנפרד. הוסיפו בדיקה ספציפית לבקשה לפני
ביצוע פעולה כלשהי שדורשת הרשאות מיוחדות, במקום להסתמך רק על בדיקת
נקודת הקצה הזו.

### לסיכום

נסו ליישם את בדיקות האימות וההיקף במשימות שלהלן.

## משימה 1: בניית שרת MCP ולקוח באמצעות פרטי אימות מסוג bearer

כאן תיישמו את מה שלמדתם על העברת פרטי אימות בכותרות.

## פתרון 1

[פתרון 1](./code/README.md)

## משימה 2: שדרוג הפתרון ממשימה 1 לשימוש ב-JWT

קחו את הפתרון הראשון, והפעם נשפר אותו. 

החליפו את פרטי האימות המקומיים והקבועים מסוג bearer בתרגיל ה-JWT.

## פתרון 2

[פתרון 2](./solution/README.md)

## אתגר

הוסיפו בדיקות היקף לכל כלי, כמו אלה שבקטע "הוספת RBAC ל-MCP". עבור בקרת גישה
מבוססת תפקידים, הגדירו ואכפו גם מיפוי מהימן בין תפקידים להרשאות.

## סיכום

בשיעור הזה מוצגים אימות, הרשאה ואסימוני אינטרנט מסוג JSON ((JWT),),
וכן בקרת גישה מבוססת תפקידים ((RBAC)). הדוגמאות המקומיות הן כלי לימוד,
ולא תחליף לבקרות זהות והרשאה בסביבת ייצור.

ביססנו תשתית איתנה באמצעות JWT מותאמים אישית, אך ככל שנגדיל את היקף המערכת, נעבור למודל זהות המבוסס על תקנים. אימוץ ספק זהויות (IdP) כמו Entra או Keycloak מאפשר לנו להעביר לפלטפורמה מהימנה את הנפקת האסימונים, אימותם וניהול מחזור החיים שלהם — וכך להתמקד בלוגיקה של האפליקציה ובחוויית המשתמש.

לשם כך, יש לנו פרק מתקדם יותר בנושא [Entra](../../05-AdvancedTopics/mcp-security-entra/README.md)

## בדקו את הבנתכם

1. מה ההבדל בין אימות להרשאה?
2. האם החזקת אסימון פירושה שמותר למתקשר להפעיל כל כלי?

אימות קובע מי המתקשר. הרשאה קובעת מה
מותר למתקשר לעשות. בדקו הרשאות עבור כל כלי; אסימון לבדו אינו
מקנה גישה לכל פעולה.

## מה הלאה

- הבא: [OAuth ל-MCP](../../05-AdvancedTopics/mcp-oauth2-demo/README.md),
  ואחריו [אבטחה ב-Microsoft Entra](../../05-AdvancedTopics/mcp-security-entra/README.md).
- רשות: [הגדרת מארחי MCP אחרים](../12-mcp-hosts/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**כתב ויתור**:
מסמך זה תורגם באמצעות שירות תרגום אוטומטי [Co-op Translator](https://github.com/Azure/co-op-translator). למרות שאנו שואפים לדיוק, יש לקחת בחשבון שתרגומים אוטומטיים עלולים להכיל שגיאות או אי-דיוקים. יש להחשיב את המסמך המקורי בשפתו הטבעית כמקור הסמכות. למידע קריטי מומלץ להשתמש בתרגום מקצועי על ידי מתרגם אדם. אנו לא אחראים לכל אי-הבנה או פירוש שגוי הנובע מהשימוש בתרגום זה.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->