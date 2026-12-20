# การยืนยันตัวตนแบบง่าย

บทเรียนนี้อ้างอิง [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**ระดับ:** ปานกลาง **เวลาที่คาดว่าจะใช้:** 60–120 นาที ไม่รวมเวลาตั้งค่า
**ข้อกำหนดเบื้องต้น:** [ความปลอดภัยของ MCP](../../02-Security/README.md) และเซิร์ฟเวอร์ MCP ในเครื่องที่ใช้งานได้
บนเครื่องของคุณ

**เส้นทางการเรียนรู้:** [ก่อนหน้า: ความปลอดภัยของ MCP](../../02-Security/README.md) |
[ถัดไป: OAuth สำหรับ MCP](../../05-AdvancedTopics/mcp-oauth2-demo/README.md).

บทเรียนนี้จะแนะนำข้อมูลรับรองและการตรวจสอบโทเค็นก่อนบทเรียน
OAuth โดยเซิร์ฟเวอร์การอนุญาตจะออกโทเค็นการเข้าถึง ส่วนเซิร์ฟเวอร์ MCP เป็น
เซิร์ฟเวอร์ทรัพยากรที่ตรวจสอบโทเค็นก่อนให้สิทธิ์เข้าถึง ตัวอย่าง Python
ต้องใช้ผู้ออกโทเค็นภายนอก ส่วนตัวอย่าง TypeScript ใช้ข้อมูลรับรองสำหรับการสอนในเครื่อง
และไม่ใช่การติดตั้งใช้งาน OAuth ที่สมบูรณ์

## การยืนยันตัวตนหมายถึงอะไร

Auth เป็นคำย่อของ authentication และ authorization แนวคิดคือเราต้องทำสองอย่าง:

- **การพิสูจน์ตัวตน** ใช้ระบุตัวตนของผู้เรียก
- **การอนุญาต**, คือกระบวนการตรวจสอบว่าผู้ใช้ควรเข้าถึงทรัพยากรเฉพาะที่ร้องขอหรือไม่ เช่น คำสั่งซื้อหรือผลิตภัณฑ์เหล่านี้ หรือได้รับอนุญาตให้อ่านเนื้อหาแต่ลบไม่ได้ เป็นต้น

## ข้อมูลรับรอง: วิธีบอกระบบว่าเราเป็นใคร

ไคลเอ็นต์ส่งข้อมูลรับรองให้เซิร์ฟเวอร์ ตัวอย่างเช่น รหัสผ่าน คีย์
API หรือโทเค็นการเข้าถึง คีย์ API หรือโทเค็น bearer ไม่จำเป็นต้องระบุ
ตัวบุคคลใดบุคคลหนึ่งโดยเฉพาะ

โดยส่งผ่านส่วนหัวที่เรียกว่า "Authorization" ดังนี้:

```http
Authorization: Bearer secret123
```

ตัวอย่างนี้แสดงข้อมูลรับรองแบบ bearer ในตัวอย่างจำลอง ไม่ใช่การพิสูจน์ตัวตนแบบ HTTP Basic ซึ่งใช้รูปแบบส่วนหัวที่แตกต่างกัน `Authorization: Basic <base64(username:password)>`อย่าฝังข้อมูลลับทั้งสองชนิดไว้ในโค้ดของแอปพลิเคชันจริง วิธีการทำงานของโฟลว์โดยรวมมีดังนี้:

ผู้ใช้ขอข้อมูลจากไคลเอ็นต์ ไคลเอ็นต์ส่งคำขอพร้อม
ข้อมูลรับรองไปยังเซิร์ฟเวอร์ เซิร์ฟเวอร์จะส่งข้อมูลกลับ หรือส่งการตอบกลับ
401 หากข้อมูลรับรองไม่ถูกต้อง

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

ชั้นการพิสูจน์ตัวตนจะตรวจสอบข้อมูลรับรองก่อนที่ตัวจัดการ MCP จะทำงาน
แบบฝึกหัด [Python](#-2--implement-a-middleware-for-the-server) กำหนดค่า
SDK ให้ตรวจสอบโทเค็นที่ผู้ออกโทเค็นมอบให้ และกำหนดให้ต้องมี `Admin.Write` scope
นอกจากนี้ยังตรวจสอบด้วยว่าคำขอที่ไม่มีข้อมูลรับรองได้รับการท้าทายด้วย 401
แบบฝึกหัดไคลเอ็นต์ [TypeScript](#-3--send-web-request-with-credential-via-header)
ส่งโทเค็น bearer ไปยังเซิร์ฟเวอร์สำหรับการสอนในเครื่อง

ตัวอย่างพื้นฐานของ Python ต้องใช้ `mcp:read` แทน ดังนั้นให้ขอโทเค็นที่มี
scope ตามที่เซิร์ฟเวอร์ที่คุณใช้งานกำหนด

เซิร์ฟเวอร์ปฏิเสธข้อมูลรับรองที่ไม่มีหรือไม่ถูกต้องด้วย 401 ข้อมูลรับรองที่ถูกต้อง
แต่ไม่มีสิทธิ์อาจได้รับ 403

## แบบฝึกหัด: ติดตั้งการพิสูจน์ตัวตน

ลองนำความรู้ที่มีมาใช้ติดตั้งกัน นี่คือแผน:

เซิร์ฟเวอร์

- สร้างเว็บเซิร์ฟเวอร์และอินสแตนซ์ MCP
- ติดตั้ง middleware สำหรับเซิร์ฟเวอร์

ไคลเอ็นต์ 

- ส่งคำขอเว็บพร้อมข้อมูลรับรองผ่านส่วนหัว

### -1- สร้างเว็บเซิร์ฟเวอร์และอินสแตนซ์ MCP

> [!NOTE]
> ตัวอย่าง TypeScript ใช้ SDK แบบโมดูลาร์เวอร์ชัน 2.4.0 พร้อมคำขอที่
> มีข้อมูลในตัว `2026-07-28` และผ่านการยืนยันตัวตน ไม่มีการจับมือเริ่มต้นใช้งาน
> หรือ ID เซสชันโปรโตคอล ดู
> [มีอะไรเปลี่ยนแปลงใน MCP: ข้อมูลจำเพาะ 2026-07-28](../../01-CoreConcepts/mcp-2026-07-28.md).

ในขั้นตอนแรก เราต้องสร้างอินสแตนซ์เว็บเซิร์ฟเวอร์และ MCP Server

**Python**

สร้าง MCP server ด้วยอินเทอร์เฟซการพิสูจน์ตัวตนของ Python SDK 2.3.0
แล้วเรียกใช้แอป HTTP แบบไร้สถานะ ทำตามคำแนะนำ
[การตั้งค่าตัวอย่างพื้นฐาน](./code/basic/python/README.md) หรือ
[การตั้งค่าโซลูชัน](./solution/python/README.md) ในสภาพแวดล้อมแยกต่างหาก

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

โค้ดนี้ทำสิ่งต่อไปนี้:

- กำหนดค่าตัวตรวจสอบ scope ที่จำเป็น และข้อมูลเมตาของทรัพยากรที่ได้รับการป้องกัน
- ลงทะเบียนเครื่องมือ clock และเรียกใช้เซิร์ฟเวอร์บน loopback พร้อมตรวจสอบ Host และ Origin

**TypeScript**

ในส่วนนี้เราจะสร้างอินสแตนซ์ MCP Server

```typescript
import { createMcpHandler, McpServer } from "@modelcontextprotocol/server";
import { toNodeHandler } from "@modelcontextprotocol/node";
```

ใช้ `createMcpHandler` เพื่อสร้างเซิร์ฟเวอร์ใหม่สำหรับแต่ละคำขอ ตรวจสอบสิทธิ์ก่อนส่งต่อไปยัง `toNodeHandler`; อย่าเก็บ transport ของเซสชันไว้:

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

ตัวจัดการนี้ให้บริการ HTTP สมัยใหม่ที่ประมวลผลคำขอแยกกัน โดยไม่เริ่มต้นเซสชันหรือเปิดสตรีม GET แบบเดี่ยว

ขั้นต่อไป ให้ตรวจสอบข้อมูลรับรองขาเข้าก่อนจัดการคำขอ MCP

### -2- ติดตั้ง middleware สำหรับเซิร์ฟเวอร์

ชั้นการพิสูจน์ตัวตนจะตรวจสอบส่วนหัว `Authorization` ก่อนที่คำขอจะ
แสดงรายการเครื่องมือ อ่านทรัพยากร หรือเรียกใช้ฟีเจอร์ MCP อื่นได้ Python SDK
มีชั้นนี้ให้ ส่วนตัวอย่าง TypeScript ตรวจสอบโทเค็นในเครื่องด้วยตนเอง

**Python**

SDK มีชั้นการพิสูจน์ตัวตนให้ ขณะเซิร์ฟเวอร์ทำงาน ให้ตรวจสอบ
คำขอที่ไม่มีส่วนหัว `Authorization` ดังนี้:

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

ในส่วนนี้ เราส่งข้อความ 401 unauthorized เนื่องจากไคลเอ็นต์พิสูจน์ตัวตนไม่ผ่าน

ข้อมูลรับรองที่ไม่ถูกต้องก็ควรส่งกลับ 401 Unauthorized เช่นกัน ส่วนข้อมูลรับรองที่ถูกต้อง
แต่ไม่มีสิทธิ์อาจได้รับ 403 Forbidden ให้กำหนดค่าตัวตรวจสอบของ SDK:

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

การ `JWTVerifier` ติดตั้งใช้งานในโซลูชันจะตรวจสอบผู้ออกโทเค็น
audience, ลายเซ็น, วันหมดอายุ และ claims ที่จำเป็น โดยใช้ JWKS ของผู้ออกโทเค็น
(ชุดคีย์เว็บ JSON):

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

อย่าเก็บข้อมูลรับรองไว้ในซอร์สโค้ด และกำหนดค่าผู้ออกโทเค็นที่เชื่อถือได้กับ
คีย์ของผู้ออกโทเค็นผ่านการกำหนดค่าการติดตั้งใช้งานที่เชื่อถือได้

**TypeScript**

เซิร์ฟเวอร์ HTTP ของ Node ด้านบนตรวจสอบข้อมูลรับรองก่อนส่งต่อคำขอ

เราต้องทำสิ่งต่อไปนี้:

- ตรวจสอบตัวแปรคำขอเพื่อดูข้อมูลรับรองที่ส่งมาใน `Authorization` พร็อพเพอร์ตี
- ตรวจสอบข้อมูลรับรอง หากถูกต้องก็ให้คำขอดำเนินต่อและให้คำขอ MCP ของไคลเอ็นต์ทำงานตามที่ควร (เช่น แสดงรายการเครื่องมือ อ่านทรัพยากร หรือทำอย่างอื่นที่เกี่ยวกับ MCP).

ขั้นแรก ให้กำหนดให้ต้องมีโทเค็นสำหรับการสอนฝั่งเซิร์ฟเวอร์ตั้งแต่เริ่มทำงาน:

```typescript
const token = process.env.MCP_TOKEN;
if (!token) throw new Error("Set MCP_TOKEN before starting the server");
```

จากนั้น เปรียบเทียบข้อมูลรับรองในคำขอและปฏิเสธคำขอที่ไม่มีหรือไม่ถูกต้อง:

```typescript
const supplied = Buffer.from(req.headers.authorization ?? "");
if (supplied.length !== expected.length || !timingSafeEqual(supplied, expected)) {
  res.writeHead(401, { "WWW-Authenticate": 'Bearer realm="local-mcp-lesson"' }).end("Unauthorized");
  return;
}
```

ข้อมูลรับรองที่ไม่ถูกต้องจะส่งกลับ 401 ส่วนข้อมูลรับรองที่ถูกต้องแต่มีสิทธิ์ไม่เพียงพอสำหรับการดำเนินการจะส่งกลับ 403

คำขอที่ยอมรับจะดำเนินต่อไปยังตัวจัดการ MCP:

```typescript
// Only authenticated requests reach this adapter.
await handler(req, res);
```

เราได้ตั้งค่าเว็บเซิร์ฟเวอร์ให้รับ middleware เพื่อตรวจสอบข้อมูลรับรองที่ไคลเอ็นต์หวังว่าจะส่งมา แล้วตัวไคลเอ็นต์เองล่ะ

### -3- ส่งคำขอเว็บพร้อมข้อมูลรับรองผ่านส่วนหัว

เราต้องแน่ใจว่าไคลเอ็นต์ส่งข้อมูลรับรองผ่านส่วนหัว เนื่องจากเราจะใช้ MCP client ทำสิ่งนี้ เราจึงต้องหาวิธีดำเนินการ

**Python**

สำหรับไคลเอ็นต์ เราต้องส่งส่วนหัวที่มีข้อมูลรับรอง ดังนี้:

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

สังเกตว่าเรากำหนดค่า `headers` พร็อพเพอร์ตีของ HTTP client ดังนี้ `headers={"Authorization": f"Bearer {token}"}`ใน Python SDK 2.x ส่วนหัว การหมดเวลา และการพิสูจน์ตัวตนจะกำหนดค่าบน `httpx2.AsyncClient` ที่คุณส่งให้ `streamable_http_client`.

**TypeScript**

เราทำได้โดยแบ่งเป็นสองขั้นตอน:

1. กำหนดข้อมูลรับรองลงในออบเจ็กต์การกำหนดค่า
2. ส่งออบเจ็กต์การกำหนดค่าไปยัง transport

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

ด้านบนนี้คุณจะเห็นว่าเราต้องสร้างออบเจ็กต์ `options` แล้วใส่ส่วนหัวไว้ใต้พร็อพเพอร์ตี `requestInit` ของออบเจ็กต์

สำคัญ: แล้วเราจะปรับปรุงจากจุดนี้ได้อย่างไร การติดตั้งใช้งานปัจจุบันมีปัญหาอยู่ ประการแรก การส่งข้อมูลรับรองแบบนี้ค่อนข้างเสี่ยง เว้นแต่อย่างน้อยคุณจะใช้ HTTPS ถึงอย่างนั้นข้อมูลรับรองก็อาจถูกขโมยได้ ดังนั้นคุณจึงต้องมีระบบที่เพิกถอนโทเค็นได้ง่าย และเพิ่มการตรวจสอบอื่น ๆ เช่น คำขอมาจากส่วนใดของโลก หรือมีการส่งคำขอบ่อยเกินไปหรือไม่ (พฤติกรรมคล้ายบอต)สรุปคือ ยังมีประเด็นที่ต้องคำนึงถึงอีกมาก 

ตัวอย่างในเครื่องนี้เป็นจุดเริ่มต้นสำหรับการเรียนรู้ ไม่ใช่การออกแบบ
ระบบพิสูจน์ตัวตนสำหรับใช้งานจริง ขั้นต่อไป ศึกษารูปแบบ JSON Web Token (JWT) และ
การตรวจสอบเพิ่มเติมที่การออกแบบโดยใช้โทเค็นจำเป็นต้องมี

## JSON Web Tokens (JWT)

JWT ประกอบด้วย claims และมักมีการลงลายเซ็น เพื่อให้ผู้รับตรวจสอบ
ความถูกต้องสมบูรณ์ได้ แต่ JWT เพียงอย่างเดียวไม่ได้พิสูจน์ตัวตนผู้เรียกหรือรับประกัน
การอนุญาตที่ปลอดภัย:

- **ตรวจสอบก่อนใช้งาน.** ตรวจสอบลายเซ็น อัลกอริทึมที่อนุญาต ผู้ออกโทเค็น
  audience วันหมดอายุ และ claims อื่น ๆ ที่นโยบายของคุณกำหนด การถอดรหัสโทเค็น
  ไม่ได้แปลว่าเป็นการตรวจสอบความถูกต้อง
- **จำกัดการเข้าถึง.** ตรวจสอบ scopes หรือ roles สำหรับการดำเนินการแต่ละอย่าง claims ไม่ได้
  บังคับใช้สิทธิ์โดยอัตโนมัติ และข้อมูลที่ลงลายเซ็นก็ไม่ได้หมายความว่าจะ
  ถูกเข้ารหัสเสมอไป
- **ปกป้องข้อมูลรับรอง.** ใช้ HTTPS เมื่อไม่ใช่ loopback ในเครื่อง หลีกเลี่ยงการแบ่งปัน
  โทเค็น และกำหนดอายุใช้งานให้สั้นตามความเหมาะสมของแอปพลิเคชัน
- **วางแผนการเพิกถอน.** โทเค็นแบบมีข้อมูลในตัวไม่ได้รองรับการ
  เพิกถอนหรือการตรวจสอบสถานะโดยอัตโนมัติ ซึ่งต้องอาศัยการรองรับจากระบบระบุตัวตน
  และเซิร์ฟเวอร์ทรัพยากร

ผู้ให้บริการระบุตัวตนสามารถออกโทเค็นผ่านโฟลว์ OAuth และ OpenID Connect
แบบฝึกหัดในเครื่องนี้สาธิตกลไกของโทเค็น ไม่ใช่โฟลว์ OAuth ที่สมบูรณ์

## สำรวจการตรวจสอบ JWT

ดังนั้น การเปลี่ยนแปลงที่เราต้องทำในภาพรวมคือ:

- **เรียนรู้วิธีสร้างโทเค็น JWT** และเตรียมให้พร้อมส่งจากไคลเอ็นต์ไปยังเซิร์ฟเวอร์
- **ตรวจสอบโทเค็น JWT**, และหากถูกต้อง ก็อนุญาตให้ไคลเอ็นต์เข้าถึงทรัพยากรของเรา
- **จัดเก็บโทเค็นอย่างปลอดภัย**. วิธีจัดเก็บโทเค็นนี้
- **ปกป้องเส้นทาง**. เราต้องปกป้องเส้นทาง ในกรณีของเรา เราต้องปกป้องเส้นทางและฟีเจอร์ MCP เฉพาะ
- **พิจารณาการต่ออายุโทเค็น**. ระบบระบุตัวตนสำหรับใช้งานจริงอาจออกและหมุนเวียน
  refresh tokens; แบบฝึกหัดในเครื่องนี้ไม่ได้ติดตั้งโฟลว์ดังกล่าว

### -1- สร้างโทเค็น JWT

เริ่มจากส่วนประกอบของโทเค็น JWT มีดังนี้:

- **ส่วนหัว**, อัลกอริทึมที่ใช้และชนิดโทเค็น
- **เพย์โหลด**, claims เช่น sub (ผู้ใช้หรือเอนทิตีที่โทเค็นใช้แทน ในกรณีการพิสูจน์ตัวตน โดยทั่วไปจะเป็นรหัสผู้ใช้), exp (เวลาที่โทเค็นหมดอายุ) role (บทบาท)
- **ลายเซ็น**, ลงลายเซ็นด้วยความลับหรือคีย์ส่วนตัว

สำหรับเรื่องนี้ เราต้องสร้างส่วนหัว เพย์โหลด และโทเค็นที่เข้ารหัสแล้ว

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

ในโค้ดด้านบน เราได้:

- ลงลายเซ็นโทเค็นด้วย RS256 และคีย์ส่วนตัว RSA ที่สร้างขึ้น
- เพิ่ม claims ได้แก่ issuer, audience, subject, client ID, scope, เวลาที่ออก และวันหมดอายุ
  จากนั้นตรวจสอบโทเค็นด้วยคีย์สาธารณะที่สอดคล้องกัน

**TypeScript**

ในส่วนนี้ เราต้องใช้ dependency บางรายการเพื่อช่วยสร้างโทเค็น JWT
ทำตามคำแนะนำ [โซลูชัน TypeScript](./solution/typescript/README.md) สำหรับ
การตั้งค่า ตัวสร้างจะแทนที่ `.env.token` โดยไม่พิมพ์โทเค็นหรือ
แก้ไข `.env`อย่าแบ่งปันโทเค็นหรือ commit ไฟล์
บนระบบ POSIX ตัวสร้างจะจำกัดสิทธิ์ของไฟล์โทเค็นใหม่และไฟล์ที่มีอยู่ให้
เข้าถึงได้เฉพาะเจ้าของก่อนเขียนไฟล์ บน Windows ให้จำกัด ACL ของไฟล์ด้วยตนเอง
บิตโหมด POSIX ไม่ได้ให้การป้องกัน ACL ของ Windows

Dependencies

```sh

npm install jsonwebtoken
npm install --save-dev @types/jsonwebtoken
```

เมื่อตั้งค่าทุกอย่างพร้อมแล้ว มาสร้างส่วนหัวและเพย์โหลด แล้วใช้สิ่งเหล่านี้สร้างโทเค็นที่เข้ารหัสกัน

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

โทเค็นนี้มีคุณสมบัติดังนี้:

ลงลายเซ็นด้วย HS256
มีอายุใช้งาน 1 ชั่วโมง
มี claims เช่น sub, name, admin, iat และ exp

### -2- ตรวจสอบโทเค็น

เราต้องตรวจสอบโทเค็นด้วย ซึ่งควรทำบนเซิร์ฟเวอร์เพื่อให้แน่ใจว่าสิ่งที่ไคลเอ็นต์ส่งมานั้นถูกต้องจริง เราควรตรวจสอบหลายอย่าง ตั้งแต่โครงสร้างไปจนถึงความถูกต้องของโทเค็น นอกจากนี้ ขอแนะนำให้ตรวจสอบเพิ่มเติมว่าผู้ใช้อยู่ในระบบของคุณหรือไม่ และมีสิทธิ์อื่นใดบ้าง

ในการตรวจสอบโทเค็น เราต้องถอดรหัสเพื่ออ่านข้อมูล แล้วจึงเริ่มตรวจสอบความถูกต้อง:

**Python**

```python
# After defining demonstrate() from the JWT lab:
claims = demonstrate()
print(claims)
```

ฟังก์ชัน `demonstrate` จะตรวจสอบลายเซ็นด้วยคีย์สาธารณะ และ
ตรวจสอบ claims ที่กำหนดค่าไว้ หากการตรวจสอบไม่ผ่าน จะเกิดข้อยกเว้น

**TypeScript**

ในส่วนนี้ เราต้องเรียกใช้ `jwt.verify` เพื่อถอดรหัสโทเค็นและนำไปวิเคราะห์ต่อ หากการเรียกนี้ล้มเหลว แสดงว่าโครงสร้างโทเค็นไม่ถูกต้องหรือโทเค็นหมดอายุแล้ว 

```typescript
const claims = verifyToken(token);
if (!claims) throw new Error("Invalid or expired token");
```

หมายเหตุ: ดังที่กล่าวไว้ก่อนหน้านี้ เราควรตรวจสอบเพิ่มเติมว่าโทเค็นนี้อ้างถึงผู้ใช้ในระบบของเรา และตรวจสอบว่าผู้ใช้มีสิทธิ์ตามที่ระบุไว้จริง

ต่อไป มาดูการควบคุมการเข้าถึงตามบทบาท หรือที่เรียกว่า RBAC

## เพิ่มการควบคุมการเข้าถึงตามบทบาท

แนวคิดคือกำหนดให้บทบาทต่าง ๆ มีสิทธิ์ต่างกัน ตัวอย่างเช่น เราสมมติว่าแอดมินทำได้ทุกอย่าง ผู้ใช้ทั่วไปอ่าน/และเขียนได้ ส่วนผู้ใช้ทั่วไปแบบ guest อ่านได้อย่างเดียว ดังนั้น ระดับสิทธิ์ที่เป็นไปได้มีดังนี้:

- Admin.Write 
- User.Read
- Guest.Read

Roles กับ OAuth scopes ไม่ใช่สิ่งเดียวกัน: ระบบระบุตัวตนอาจแมป roles เข้ากับ
scopes แต่ตัวอย่างต่อไปนี้ตรวจสอบ scopes แทนการติดตั้งการแมปดังกล่าว
การตรวจสอบระดับ endpoint มีผลกับทุกคำขอ ส่วนการอนุญาตที่ละเอียดขึ้น
ต้องบังคับใช้กับการดำเนินการแต่ละรายการด้วย

**Python**

การกำหนดค่าตัวตรวจสอบ [ก่อนหน้านี้](#-2--implement-a-middleware-for-the-server)
ใช้ `required_scopes=["Admin.Write"]` สำหรับ endpoint ทั้งหมด ให้เปลี่ยน
การตั้งค่านี้เพื่อกำหนด scope อื่น ทั้งนี้ไม่ใช่การตรวจสอบสิทธิ์แยกตามเครื่องมือ

เรียกใช้เซิร์ฟเวอร์ในเครื่องพร้อมตรวจสอบ Host และ Origin:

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

ตัวจัดการ HTTP ของ Node นี้ตรวจสอบโทเค็นก่อนส่งต่อคำขอแต่ละรายการ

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

ตัวจัดการใช้ `verifyToken`, จากนั้นตรวจสอบ
รายการและ `User.Read` ขอบเขต สิทธิ์ แอปพลิเคชันจริงจำเป็นต้องมีข้อมูลระบุตัวตนที่เชื่อถือได้
และกฎการอนุญาตที่เหมาะสมกับแต่ละการดำเนินการ

ไคลเอ็นต์ส่ง JWT ที่สร้างขึ้นไปยังตัวจัดการในเครื่อง:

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

จากนั้นตรวจสอบการอนุญาตสำหรับเครื่องมือ MCP ที่เฉพาะเจาะจง

### -3- เพิ่ม RBAC ให้กับ MCP

การอนุญาตอาจต้องแตกต่างกันตามเครื่องมือ ทรัพยากร หรือพรอมป์ต์ด้วย ตัวอย่างนี้
ตรวจสอบขอบเขตของโทเค็น ไม่ได้ตรวจสอบบทบาทโดยตรง ระบบที่ใช้บทบาท
ยังต้องมีการจับคู่บทบาทกับสิทธิ์ที่เชื่อถือได้ด้วย Python SDK จะทำให้
โทเค็นการเข้าถึงที่ผ่านการตรวจสอบแล้วพร้อมใช้งานในตัวจัดการเครื่องมือ:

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

ตัวจัดการ TypeScript ข้างต้นตรวจสอบ `User.Read` สำหรับทั้งเอนด์พอยต์ แต่
ไม่ได้ใช้การอนุญาตแยกตามเครื่องมือ เพิ่มการตรวจสอบเฉพาะคำขอก่อน
ดำเนินการใด ๆ ที่มีสิทธิ์สูง แทนที่จะพึ่งพาการตรวจสอบเอนด์พอยต์นั้น
เพียงอย่างเดียว

### สรุป

ลองใช้การตรวจสอบสิทธิ์และขอบเขตสิทธิ์ในแบบฝึกหัดด้านล่าง

## แบบฝึกหัด 1: สร้างเซิร์ฟเวอร์และไคลเอ็นต์ MCP โดยใช้ข้อมูลรับรองแบบ Bearer

ในส่วนนี้ คุณจะนำสิ่งที่ได้เรียนรู้เกี่ยวกับการส่งข้อมูลรับรองผ่านส่วนหัวมาใช้

## เฉลย 1

[เฉลย 1](./code/README.md)

## แบบฝึกหัด 2: อัปเกรดวิธีแก้ปัญหาจากแบบฝึกหัด 1 ให้ใช้ JWT

ใช้วิธีแก้ปัญหาแรก แต่คราวนี้มาปรับปรุงให้ดียิ่งขึ้น 

แทนที่ข้อมูลรับรองแบบ Bearer ที่กำหนดไว้ตายตัวในเครื่องด้วยแบบฝึกหัด JWT

## เฉลย 2

[เฉลย 2](./solution/README.md)

## โจทย์ท้าทาย

เพิ่มการตรวจสอบขอบเขตสิทธิ์แยกตามเครื่องมือเช่นเดียวกับในหัวข้อ "เพิ่ม RBAC ให้กับ MCP" สำหรับ
การควบคุมการเข้าถึงตามบทบาท ให้กำหนดและบังคับใช้การจับคู่บทบาทกับสิทธิ์ที่เชื่อถือได้ด้วย

## สรุป

บทเรียนนี้แนะนำการตรวจสอบสิทธิ์ การอนุญาต โทเค็นเว็บ JSON (JWT),
และการควบคุมการเข้าถึงตามบทบาท (RBAC)ตัวอย่างในเครื่องเป็นเครื่องมือเพื่อการเรียนรู้
ไม่ใช่สิ่งทดแทนการควบคุมข้อมูลระบุตัวตนและการอนุญาตสำหรับระบบใช้งานจริง

เราได้วางรากฐานที่มั่นคงด้วย JWT แบบกำหนดเองแล้ว แต่เมื่อขยายระบบ เรากำลังเปลี่ยนไปใช้รูปแบบข้อมูลระบุตัวตนที่อิงตามมาตรฐาน การนำ IdP อย่าง Entra หรือ Keycloak มาใช้ช่วยให้เรามอบหมายการออกโทเค็น การตรวจสอบความถูกต้อง และการจัดการวงจรชีวิตให้แพลตฟอร์มที่เชื่อถือได้ดูแล ทำให้เรามุ่งเน้นที่ตรรกะของแอปและประสบการณ์ผู้ใช้ได้

สำหรับเรื่องนี้ เรามีบทที่ [เจาะลึก Entra](../../05-AdvancedTopics/mcp-security-entra/README.md)

## ตรวจสอบความเข้าใจของคุณ

1. การตรวจสอบสิทธิ์แตกต่างจากการอนุญาตอย่างไร
2. การมีโทเค็นหมายความว่าผู้เรียกใช้สามารถเรียกใช้เครื่องมือทุกตัวได้หรือไม่

การตรวจสอบสิทธิ์ระบุว่าผู้เรียกใช้คือใคร ส่วนการอนุญาตกำหนดว่า
ผู้เรียกใช้นั้นทำอะไรได้บ้าง ตรวจสอบการอนุญาตสำหรับแต่ละเครื่องมือ โทเค็นเพียงอย่างเดียวไม่ได้
ให้สิทธิ์เข้าถึงทุกการดำเนินการ

## ต่อไป

- ถัดไป: [OAuth สำหรับ MCP](../../05-AdvancedTopics/mcp-oauth2-demo/README.md),
  ตามด้วย [ความปลอดภัยของ Microsoft Entra](../../05-AdvancedTopics/mcp-security-entra/README.md).
- ไม่บังคับ: [ตั้งค่าโฮสต์ MCP อื่น ๆ](../12-mcp-hosts/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ปฏิเสธความรับผิดชอบ**:
เอกสารนี้ได้รับการแปลโดยใช้บริการแปลภาษา AI [Co-op Translator](https://github.com/Azure/co-op-translator) ขณะที่เราพยายามให้ความถูกต้อง โปรดทราบว่าการแปลโดยอัตโนมัติอาจมีข้อผิดพลาดหรือความไม่ถูกต้อง เอกสารต้นฉบับในภาษาต้นทางควรถูกพิจารณาเป็นแหล่งข้อมูลที่เชื่อถือได้ สำหรับข้อมูลที่สำคัญ แนะนำให้ใช้การแปลโดยมนุษย์มืออาชีพ เราไม่รับผิดชอบต่อความเข้าใจผิดหรือการตีความที่ผิดพลาดที่เกิดขึ้นจากการใช้การแปลนี้
<!-- CO-OP TRANSLATOR DISCLAIMER END -->