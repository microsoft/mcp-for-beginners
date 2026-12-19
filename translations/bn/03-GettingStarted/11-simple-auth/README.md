# সাধারণ প্রমাণীকরণ

এই পাঠটি লক্ষ্য করে [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**স্তর:** মধ্যবর্তী। **পরিকল্পিত সময়:** সেটআপ বাদে ৬০–১২০ মিনিট।
**পূর্বশর্ত:** [MCP security](../../02-Security/README.md) এবং একটি সচল
স্থানীয় MCP সার্ভার।

**পাঠক্রম:** [আগেরটি: MCP security](../../02-Security/README.md) |
[পরেরটি: OAuth for MCP](../../05-AdvancedTopics/mcp-oauth2-demo/README.md).

এই পাঠে OAuth
পাঠের আগে পরিচয়পত্র এবং টোকেন যাচাইয়ের পরিচয় করিয়ে দেওয়া হয়েছে। একটি অনুমোদন সার্ভার অ্যাক্সেস টোকেন ইস্যু করে; MCP সার্ভারটি একটি
রিসোর্স সার্ভার, যা অ্যাক্সেস দেওয়ার আগে টোকেন যাচাই করে। Python উদাহরণটির জন্য একটি বাহ্যিক ইস্যুকারী প্রয়োজন।
TypeScript উদাহরণগুলোতে স্থানীয় শিক্ষামূলক
পরিচয়পত্র ব্যবহার করা হয়েছে, যা সম্পূর্ণ OAuth বাস্তবায়ন নয়।

## Auth বলতে কী বোঝায়?

Auth হলো authentication এবং authorization-এর সংক্ষিপ্ত রূপ। এর মানে, আমাদের দুটি কাজ করতে হবে:

- **প্রমাণীকরণ** অনুরোধকারীর পরিচয় প্রতিষ্ঠা করে।
- **অনুমোদন**, কোনো ব্যবহারকারীর অনুরোধ করা নির্দিষ্ট রিসোর্সগুলো—যেমন এই অর্ডার বা পণ্যগুলো—অ্যাক্সেস করার অধিকার আছে কি না, অথবা উদাহরণস্বরূপ, কনটেন্ট পড়তে পারলেও মুছে ফেলার অনুমতি আছে কি না, তা নির্ধারণের প্রক্রিয়া।

## পরিচয়পত্র: আমরা কারা, তা সিস্টেমকে জানানোর উপায়

একটি ক্লায়েন্ট সার্ভারের কাছে পরিচয়পত্র উপস্থাপন করে। এর উদাহরণ হলো পাসওয়ার্ড, API
কী বা অ্যাক্সেস টোকেন। API কী বা bearer token কোনো নির্দিষ্ট ব্যক্তিকে
অবশ্যই শনাক্ত করে না।

এতে এভাবে "Authorization" নামের একটি হেডারের মাধ্যমে এটি পাঠানো হয়:

```http
Authorization: Bearer secret123
```

এটি একটি নমুনা উদাহরণে bearer পরিচয়পত্র দেখায়, HTTP Basic authentication নয়। Basic-এ ভিন্ন হেডার ফরম্যাট ব্যবহৃত হয়, `Authorization: Basic <base64(username:password)>`। বাস্তব অ্যাপ্লিকেশনে কোনো ধরনের গোপন তথ্যই কখনো হার্ডকোড করবেন না। সামগ্রিক প্রক্রিয়াটি এভাবে কাজ করে:

ব্যবহারকারী ক্লায়েন্টের কাছে ডেটা চায়। ক্লায়েন্ট তার অনুরোধ এবং
পরিচয়পত্র সার্ভারে পাঠায়। পরিচয়পত্র বৈধ হলে সার্ভার ডেটা ফেরত দেয়, নতুবা
401 উত্তর দেয়।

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

MCP হ্যান্ডলার চালানোর আগে একটি প্রমাণীকরণ স্তর পরিচয়পত্র যাচাই করে।
দেখুন [Python অনুশীলনটি](#-2--implement-a-middleware-for-the-server) কনফিগার করে
SDK-কে ইস্যুকারীর দেওয়া টোকেন যাচাই করতে এবং `Admin.Write` স্কোপটি আবশ্যক করতে।
এটিও যাচাই করে যে পরিচয়পত্রবিহীন অনুরোধ 401 চ্যালেঞ্জ পায়।
দেখুন [TypeScript ক্লায়েন্ট অনুশীলনটি](#-3--send-web-request-with-credential-via-header)
স্থানীয় শিক্ষামূলক সার্ভারে একটি bearer token পাঠায়।

Python-এর basic নমুনাটির পরিবর্তে `mcp:read` প্রয়োজন; সার্ভারের প্রয়োজনীয়
স্কোপসহ একটি টোকেনের অনুরোধ করুন।

পরিচয়পত্র অনুপস্থিত বা অবৈধ হলে সার্ভার 401 দিয়ে প্রত্যাখ্যান করে। বৈধ পরিচয়পত্রের
পর্যাপ্ত অনুমতি না থাকলে 403 পাওয়া যেতে পারে।

## অনুশীলন: প্রমাণীকরণ বাস্তবায়ন

চলুন, আমাদের জানা বিষয় কাজে লাগিয়ে এটি বাস্তবায়নের চেষ্টা করি। পরিকল্পনাটি হলো:

সার্ভার

- একটি ওয়েব সার্ভার এবং MCP instance তৈরি করুন।
- সার্ভারের জন্য একটি middleware বাস্তবায়ন করুন।

ক্লায়েন্ট 

- হেডারের মাধ্যমে পরিচয়পত্রসহ ওয়েব অনুরোধ পাঠান।

### -১- একটি ওয়েব সার্ভার এবং MCP instance তৈরি করুন

> [!NOTE]
> TypeScript উদাহরণগুলোতে modular SDK 2.4.0 ব্যবহার করা হয়েছে, যাতে authenticated,
> স্বয়ংসম্পূর্ণ `2026-07-28` অনুরোধ রয়েছে। কোনো initialization handshake
> বা protocol session ID নেই। দেখুন
> [MCP-তে কী পরিবর্তন হয়েছে: 2026-07-28 Specification](../../01-CoreConcepts/mcp-2026-07-28.md).

প্রথম ধাপে, আমাদের ওয়েব সার্ভার instance এবং MCP Server তৈরি করতে হবে।

**Python**

Python SDK 2.3.0 authentication interface ব্যবহার করে একটি MCP server তৈরি করুন
এবং এর stateless HTTP app চালান। অনুসরণ করুন
[basic নমুনার সেটআপ](./code/basic/python/README.md) অথবা
[সমাধানের সেটআপ](./solution/python/README.md) একটি পৃথক পরিবেশে।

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

এই কোডে আমরা:

- verifier, প্রয়োজনীয় scope এবং সুরক্ষিত resource metadata কনফিগার করি।
- একটি clock tool নিবন্ধন করি এবং Host ও Origin যাচাইসহ loopback-এ সার্ভার চালাই।

**TypeScript**

এখানে আমরা একটি MCP Server instance তৈরি করি।

```typescript
import { createMcpHandler, McpServer } from "@modelcontextprotocol/server";
import { toNodeHandler } from "@modelcontextprotocol/node";
```

ব্যবহার করুন `createMcpHandler` প্রতিটি অনুরোধের জন্য নতুন সার্ভার তৈরি করতে। অনুরোধটি `toNodeHandler`-এ পাঠানোর আগে authenticate করুন; session transport সংরক্ষণ করবেন না:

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

হ্যান্ডলারটি আধুনিক, প্রতি-অনুরোধের HTTP পরিবেশন করে। এটি session initialize করে না বা স্বতন্ত্র GET stream খোলে না।

এরপর, MCP অনুরোধ সামলানোর আগে আগত পরিচয়পত্র যাচাই করুন।

### -২- সার্ভারের জন্য একটি middleware বাস্তবায়ন করুন

প্রমাণীকরণ স্তরটি `Authorization` হেডার যাচাই করে, যাতে কোনো অনুরোধ
tool তালিকাভুক্ত করতে, resource পড়তে বা অন্য MCP বৈশিষ্ট্য ব্যবহার করতে পারে। Python SDK
এই স্তর সরবরাহ করে; TypeScript উদাহরণটি নিজস্ব স্থানীয় token যাচাই করে।

**Python**

SDK প্রমাণীকরণ স্তর সরবরাহ করে। সার্ভার চালু থাকলে, এমন একটি
অনুরোধ যাচাই করুন যাতে `Authorization` হেডারটি নেই:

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

ক্লায়েন্টের প্রমাণীকরণ ব্যর্থ হওয়ায় এখানে আমরা 401 unauthorized বার্তা পাঠাই।

অবৈধ পরিচয়পত্রের ক্ষেত্রেও 401 Unauthorized ফেরত আসা উচিত। অনুমতি নেই এমন বৈধ পরিচয়পত্রে
403 Forbidden পাওয়া যেতে পারে। SDK verifier কনফিগার করুন:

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

সমাধানের `JWTVerifier` বাস্তবায়নটি ইস্যুকারী,
audience, signature, মেয়াদ শেষ হওয়া এবং প্রয়োজনীয় claim ইস্যুকারীর JWKS ব্যবহার করে যাচাই করে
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

সোর্স কোডে পরিচয়পত্র রাখবেন না; বিশ্বস্ত deployment configuration-এর মাধ্যমে
বিশ্বস্ত ইস্যুকারী এবং তার key কনফিগার করুন।

**TypeScript**

উপরের Node HTTP server অনুরোধ পাঠানোর আগে পরিচয়পত্র যাচাই করে।

আমাদের করতে হবে:

- অনুরোধ ভেরিয়েবলের সঙ্গে কাজ করে পাঠানো পরিচয়পত্রটি `Authorization` property-তে পরীক্ষা করা।
- পরিচয়পত্র যাচাই করা, এবং বৈধ হলে অনুরোধ চালিয়ে যেতে দেওয়া, যাতে ক্লায়েন্টের MCP অনুরোধটি যথাযথ কাজ করে (যেমন tool তালিকাভুক্ত করা, resource পড়া বা অন্য যেকোনো MCP-সম্পর্কিত কাজ).

প্রথমে, সার্ভার চালুর সময় একটি সার্ভার-সাইড শিক্ষামূলক token আবশ্যক করুন:

```typescript
const token = process.env.MCP_TOKEN;
if (!token) throw new Error("Set MCP_TOKEN before starting the server");
```

এরপর, অনুরোধের পরিচয়পত্রের সঙ্গে তুলনা করে অনুপস্থিত বা অবৈধ হলে প্রত্যাখ্যান করুন:

```typescript
const supplied = Buffer.from(req.headers.authorization ?? "");
if (supplied.length !== expected.length || !timingSafeEqual(supplied, expected)) {
  res.writeHead(401, { "WWW-Authenticate": 'Bearer realm="local-mcp-lesson"' }).end("Unauthorized");
  return;
}
```

অবৈধ পরিচয়পত্রে 401 ফেরত আসে। কোনো কাজের জন্য পর্যাপ্ত অনুমতি নেই এমন বৈধ পরিচয়পত্রে 403 ফেরত আসে।

গৃহীত অনুরোধটি MCP handler-এ এগিয়ে যায়:

```typescript
// Only authenticated requests reach this adapter.
await handler(req, res);
```

ক্লায়েন্ট যে পরিচয়পত্র পাঠাবে বলে আমরা আশা করছি, তা যাচাই করার middleware গ্রহণ করতে ওয়েব সার্ভারটি সেট আপ করেছি। ক্লায়েন্টটির কী হবে?

### -৩- হেডারের মাধ্যমে পরিচয়পত্রসহ ওয়েব অনুরোধ পাঠান

ক্লায়েন্ট হেডারের মাধ্যমে পরিচয়পত্র পাঠাচ্ছে কি না, তা নিশ্চিত করতে হবে। এ কাজের জন্য MCP client ব্যবহার করব, তাই কীভাবে করতে হয় তা বুঝতে হবে।

**Python**

ক্লায়েন্টের জন্য, এভাবে পরিচয়পত্রসহ একটি হেডার পাঠাতে হবে:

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

লক্ষ করুন, কীভাবে আমরা HTTP client-এর `headers` property এভাবে পূরণ করি `headers={"Authorization": f"Bearer {token}"}`। Python SDK 2.x-এ, header, timeout এবং auth কনফিগার করা হয় `httpx2.AsyncClient` -এ, যা আপনি `streamable_http_client`.

**-এ পাঠান**

আমরা দুটি ধাপে এটি করতে পারি:

1. আমাদের পরিচয়পত্রসহ একটি configuration object পূরণ করুন।
2. configuration object-টি transport-এ পাঠান।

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

উপরে দেখতে পাচ্ছেন, আমাদের একটি `options` object তৈরি করে এর header-গুলো `requestInit` property-র অধীনে রাখতে হয়েছে।

গুরুত্বপূর্ণ: তবে এখান থেকে কীভাবে উন্নতি করা যায়? বর্তমান বাস্তবায়নে কিছু সমস্যা আছে। প্রথমত, অন্তত HTTPS না থাকলে এভাবে পরিচয়পত্র পাঠানো বেশ ঝুঁকিপূর্ণ। তবুও পরিচয়পত্র চুরি হতে পারে, তাই এমন একটি ব্যবস্থা দরকার যেখানে সহজে token বাতিল করা যায় এবং অতিরিক্ত যাচাই করা যায়—যেমন এটি পৃথিবীর কোথা থেকে আসছে, অনুরোধ খুব ঘন ঘন হচ্ছে কি না (bot-এর মতো আচরণ)—সংক্ষেপে, বিবেচনার বিষয় অনেক। 

এই স্থানীয় উদাহরণটি শেখার প্রাথমিক ধাপ, production-উপযোগী
প্রমাণীকরণ নকশা নয়। এরপর JSON Web Token (JWT) ফরম্যাট এবং token-ভিত্তিক নকশায় প্রয়োজনীয়
অতিরিক্ত যাচাইগুলো দেখুন।

## JSON Web Token, JWT

একটি JWT-তে claim থাকে এবং প্রায়ই এতে signature দেওয়া হয়, যাতে গ্রাহক এর
অখণ্ডতা যাচাই করতে পারে। শুধু JWT থাকলেই অনুরোধকারী প্রমাণীকৃত হয় না বা নিরাপদ
অনুমোদন নিশ্চিত হয় না:

- **ব্যবহারের আগে যাচাই করুন.** signature, অনুমোদিত algorithm, issuer,
  audience, মেয়াদ শেষ হওয়া এবং নীতিতে প্রয়োজনীয় অন্য claim যাচাই করুন। token decode করা
  যাচাই করার সমতুল্য নয়।
- **অ্যাক্সেস সীমিত করুন.** প্রতিটি কাজের জন্য scope বা role যাচাই করুন। Claim স্বয়ংক্রিয়ভাবে
  অনুমতি কার্যকর করে না, এবং signed payload সব সময়
  encrypted হয় না।
- **পরিচয়পত্র সুরক্ষিত রাখুন.** স্থানীয় loopback-এর বাইরে HTTPS ব্যবহার করুন, token ভাগাভাগি এড়িয়ে চলুন,
  এবং অ্যাপ্লিকেশনের উপযোগী স্বল্প মেয়াদ নির্ধারণ করুন।
- **বাতিলের পরিকল্পনা করুন.** স্বয়ংসম্পূর্ণ token স্বয়ংক্রিয়ভাবে
  বাতিল বা introspection-এর সুবিধা দেয় না। এর জন্য identity system
  এবং resource server-এর সহায়তা দরকার।

Identity provider-গুলো OAuth এবং OpenID Connect
প্রবাহের অংশ হিসেবে token ইস্যু করতে পারে। এই স্থানীয় অনুশীলনে token-এর কার্যপ্রণালি দেখানো হয়েছে, সম্পূর্ণ OAuth প্রবাহ নয়।

## JWT যাচাই অন্বেষণ

মোটামুটি পর্যায়ে আমাদের যে পরিবর্তনগুলো করতে হবে, সেগুলো হলো:

- **JWT token তৈরি করা শিখুন** এবং ক্লায়েন্ট থেকে সার্ভারে পাঠানোর উপযোগী করুন।
- **JWT token যাচাই করুন**, এবং বৈধ হলে ক্লায়েন্টকে আমাদের resource ব্যবহার করতে দিন।
- **নিরাপদ token সংরক্ষণ**. এই token কীভাবে সংরক্ষণ করব।
- **route সুরক্ষিত করুন**. route-গুলো সুরক্ষিত করতে হবে; আমাদের ক্ষেত্রে, route এবং নির্দিষ্ট MCP বৈশিষ্ট্যগুলো সুরক্ষিত করতে হবে।
- **token নবায়নের কথা বিবেচনা করুন**. একটি production identity system
  refresh token ইস্যু ও পরিবর্তন করতে পারে; এই স্থানীয় অনুশীলনে সেই প্রবাহ বাস্তবায়ন করা হয়নি।

### -১- একটি JWT token তৈরি করুন

প্রথমেই, JWT token-এর অংশগুলো হলো:

- **header**, ব্যবহৃত algorithm এবং token-এর ধরন।
- **payload**, claim, যেমন sub (token-টি যে ব্যবহারকারী বা সত্তার প্রতিনিধিত্ব করে। authentication পরিস্থিতিতে এটি সাধারণত userid), exp (কখন এর মেয়াদ শেষ হবে) role (ভূমিকা)
- **signature**, যা secret বা private key দিয়ে স্বাক্ষরিত।

এ জন্য header, payload এবং সেগুলো থেকে encoded token তৈরি করতে হবে।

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

উপরের কোডে আমরা:

- একটি তৈরি করা RSA private key ব্যবহার করে RS256 দিয়ে token-এ signature দিয়েছি।
- issuer, audience, subject, client ID, scope, issue time এবং মেয়াদ শেষ হওয়ার
  claim যোগ করেছি, তারপর সংশ্লিষ্ট public key দিয়ে token যাচাই করেছি।

**TypeScript**

এখানে JWT token তৈরিতে সহায়ক কিছু dependency লাগবে।
অনুসরণ করুন [TypeScript সমাধান নির্দেশিকা](./solution/typescript/README.md) -এর
সেটআপের জন্য। এর generator token ছাপানো ছাড়াই `.env.token` -কে প্রতিস্থাপন করে বা
পরিবর্তন করে `.env`। token ভাগ করবেন না বা ফাইলটি commit করবেন না।
POSIX সিস্টেমে generator লেখার আগে নতুন এবং আগে থেকে থাকা token ফাইলের অনুমতি শুধু
মালিকের জন্য সীমিত করে। Windows-এ ফাইলটির ACL নিজে সীমিত করুন;
POSIX mode bit Windows ACL সুরক্ষা দেয় না।

নির্ভরতা

```sh

npm install jsonwebtoken
npm install --save-dev @types/jsonwebtoken
```

এখন সব প্রস্তুত, চলুন header ও payload তৈরি করে সেগুলোর মাধ্যমে encoded token বানাই।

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

এই token-টি:

HS256 ব্যবহার করে স্বাক্ষরিত
১ ঘণ্টার জন্য বৈধ
sub, name, admin, iat এবং exp-এর মতো claim অন্তর্ভুক্ত করে।

### -২- একটি token যাচাই করুন

আমাদের token যাচাইও করতে হবে। ক্লায়েন্ট যা পাঠাচ্ছে তা সত্যিই বৈধ কি না নিশ্চিত করতে সার্ভারে এটি করা উচিত। গঠন থেকে বৈধতা পর্যন্ত অনেক কিছু যাচাই করা দরকার। ব্যবহারকারী আপনার সিস্টেমে আছে কি না এবং আরও অনেক কিছু যাচাই করতে অতিরিক্ত পরীক্ষা যোগ করার জন্যও উৎসাহিত করা হচ্ছে।

token যাচাই করতে, এটি decode করতে হবে, যাতে পড়ে এর বৈধতা যাচাই শুরু করা যায়:

**Python**

```python
# After defining demonstrate() from the JWT lab:
claims = demonstrate()
print(claims)
```

এই `demonstrate` function-টি public key দিয়ে signature যাচাই করে এবং
কনফিগার করা claim-গুলো পরীক্ষা করে। যাচাই ব্যর্থ হলে exception উত্থাপিত হয়।

**TypeScript**

এখানে আমাদের `jwt.verify` কল করতে হবে, যাতে token-এর decoded সংস্করণ পাওয়া যায় এবং আরও বিশ্লেষণ করা যায়। এই কল ব্যর্থ হলে বুঝতে হবে token-এর গঠন ভুল অথবা এটি আর বৈধ নেই। 

```typescript
const claims = verifyToken(token);
if (!claims) throw new Error("Invalid or expired token");
```

দ্রষ্টব্য: আগেই বলা হয়েছে, এই token আমাদের সিস্টেমের কোনো ব্যবহারকারীকে নির্দেশ করছে কি না এবং ব্যবহারকারীর দাবি করা অধিকার আছে কি না, তা নিশ্চিত করতে অতিরিক্ত যাচাই করা উচিত।

এরপর, role ভিত্তিক access control, যা RBAC নামেও পরিচিত, তা দেখা যাক।

## role ভিত্তিক access control যোগ করা

ধারণাটি হলো, ভিন্ন ভিন্ন role-এর ভিন্ন অনুমতি থাকবে। উদাহরণস্বরূপ, আমরা ধরে নিই admin সবকিছু করতে পারে এবং সাধারণ ব্যবহারকারী পড়তে/ও লিখতে পারে, আর guest শুধু পড়তে পারে। তাই সম্ভাব্য কয়েকটি অনুমতির স্তর হলো:

- Admin.Write 
- User.Read
- Guest.Read

Role এবং OAuth scope এক নয়: একটি identity system role-কে
scope-এ রূপান্তর করতে পারে, তবে নিচের উদাহরণগুলো সেই
রূপান্তর বাস্তবায়ন না করে scope যাচাই করে। একটি endpoint-জুড়ে প্রয়োগ করা যাচাই প্রতিটি অনুরোধে প্রযোজ্য; আরও সূক্ষ্ম পর্যায়ের
অনুমোদন প্রতিটি কাজের ক্ষেত্রেও কার্যকর করতে হবে।

**Python**

এখানে [আগের verifier configuration](#-2--implement-a-middleware-for-the-server)
ব্যবহার করে `required_scopes=["Admin.Write"]` সম্পূর্ণ endpoint-এর জন্য। এটি
অন্য scope আবশ্যক করতে পরিবর্তন করুন। এটি প্রতি-tool অনুমতি যাচাই নয়।

Host ও Origin যাচাই করে সার্ভারটি স্থানীয়ভাবে চালান:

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

এই Node HTTP handler প্রতিটি অনুরোধ পাঠানোর আগে token যাচাই করে।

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

হ্যান্ডলারটি ব্যবহার করে `verifyToken`, এরপর একটি ছোট, হার্ডকোড করা শিক্ষণ-উদ্দেশ্যে নির্ধারিত ব্যবহারকারীর
তালিকা এবং `User.Read` স্কোপ। একটি বাস্তব অ্যাপ্লিকেশনের জন্য বিশ্বস্ত পরিচয়
তথ্য এবং প্রতিটি অপারেশনের উপযোগী অনুমোদন-নিয়ম প্রয়োজন।

ক্লায়েন্টটি তার তৈরি করা JWT স্থানীয় হ্যান্ডলারে পাঠায়:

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

এরপর একটি নির্দিষ্ট MCP টুলের জন্য অনুমোদন যাচাই করুন।

### -3- MCP-তে RBAC যোগ করুন

টুল, রিসোর্স বা প্রম্পট অনুযায়ীও অনুমোদন ভিন্ন হতে পারে। এই
উদাহরণে সরাসরি ভূমিকা নয়, একটি টোকেন স্কোপ যাচাই করা হয়েছে। ভূমিকা-ভিত্তিক
সিস্টেমে ভূমিকা থেকে অনুমতিতে একটি বিশ্বস্ত ম্যাপিংও প্রয়োজন হবে। Python SDK
একটি টুল হ্যান্ডলারে যাচাইকৃত অ্যাক্সেস টোকেনটি উপলভ্য করে:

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

উপরের TypeScript হ্যান্ডলারটি যাচাই করে `User.Read` পুরো এন্ডপয়েন্টের জন্য; এটি
প্রতি-টুল অনুমোদন বাস্তবায়ন করে না। কোনো বিশেষাধিকারপ্রাপ্ত অপারেশন
সম্পাদনের আগে অনুরোধ-নির্দিষ্ট যাচাই যোগ করুন; শুধু এন্ডপয়েন্টের
যাচাইয়ের ওপর নির্ভর করবেন না।

### সারসংক্ষেপ

নিচের অনুশীলনগুলোতে প্রমাণীকরণ ও স্কোপ যাচাই প্রয়োগ করে দেখুন।

## অ্যাসাইনমেন্ট ১: বেয়ারার ক্রেডেনশিয়াল ব্যবহার করে একটি MCP সার্ভার ও ক্লায়েন্ট তৈরি করুন

এখানে হেডারের মাধ্যমে ক্রেডেনশিয়াল পাঠানোর বিষয়ে আপনার শেখা বিষয়গুলো কাজে লাগাবেন।

## সমাধান ১

[সমাধান ১](./code/README.md)

## অ্যাসাইনমেন্ট ২: অ্যাসাইনমেন্ট ১-এর সমাধানটি JWT ব্যবহারের জন্য উন্নত করুন

প্রথম সমাধানটি নিন, তবে এবার সেটিকে আরও উন্নত করি। 

স্থানীয় স্থির বেয়ারার ক্রেডেনশিয়ালটির বদলে JWT অনুশীলনটি ব্যবহার করুন।

## সমাধান ২

[সমাধান ২](./solution/README.md)

## চ্যালেঞ্জ

"MCP-তে RBAC যোগ করুন" অংশের মতো প্রতি-টুল স্কোপ যাচাই যোগ করুন। ভূমিকা-ভিত্তিক
অ্যাক্সেস নিয়ন্ত্রণের জন্য, ভূমিকা থেকে অনুমতিতে একটি বিশ্বস্ত ম্যাপিংও নির্ধারণ ও প্রয়োগ করুন।

## সারসংক্ষেপ

এই পাঠে প্রমাণীকরণ, অনুমোদন, JSON Web Token (JWT),
এবং ভূমিকা-ভিত্তিক অ্যাক্সেস নিয়ন্ত্রণ (RBAC)পরিচয় করানো হয়েছে। স্থানীয় উদাহরণগুলো শেখার উপকরণ,
প্রোডাকশন পরিবেশের পরিচয় ও অনুমোদন নিয়ন্ত্রণের বিকল্প নয়।

আমরা নিজস্ব JWT দিয়ে একটি দৃঢ় ভিত্তি গড়ে তুলেছি, তবে আমাদের পরিসর বাড়ার সঙ্গে সঙ্গে আমরা মানভিত্তিক পরিচয় মডেলের দিকে এগোচ্ছি। Entra বা Keycloak-এর মতো কোনো IdP গ্রহণ করলে টোকেন ইস্যু, যাচাই এবং জীবনচক্র ব্যবস্থাপনার দায়িত্ব একটি বিশ্বস্ত প্ল্যাটফর্মের কাছে অর্পণ করা যায়—ফলে আমরা অ্যাপের লজিক ও ব্যবহারকারীর অভিজ্ঞতার ওপর মনোযোগ দিতে পারি।

এ জন্য, আমাদের একটি আরও [Entra-সংক্রান্ত উন্নত অধ্যায় আছে](../../05-AdvancedTopics/mcp-security-entra/README.md)

## আপনার বোধ যাচাই করুন

1. প্রমাণীকরণ ও অনুমোদনের মধ্যে পার্থক্য কী?
2. কোনো টোকেন থাকলেই কি একজন কলকারী প্রতিটি টুল ব্যবহার করতে পারবেন?

প্রমাণীকরণ নির্ধারণ করে কলকারী কে। অনুমোদন নির্ধারণ করে
সেই কলকারী কী করতে পারবেন। প্রতিটি টুলের জন্য অনুমোদন যাচাই করুন; শুধু টোকেন থাকলেই
প্রতিটি অপারেশনে প্রবেশাধিকার পাওয়া যায় না।

## এরপর কী

- এরপর: [MCP-এর জন্য OAuth](../../05-AdvancedTopics/mcp-oauth2-demo/README.md),
  এরপর [Microsoft Entra নিরাপত্তা](../../05-AdvancedTopics/mcp-security-entra/README.md).
- ঐচ্ছিক: [অন্যান্য MCP হোস্ট সেট আপ করুন](../12-mcp-hosts/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**অস্বীকৃতি**:
এই নথিটি AI অনুবাদ পরিষেবা [Co-op Translator](https://github.com/Azure/co-op-translator) ব্যবহার করে অনূদিত হয়েছে। যদিও আমরা শুদ্ধতার জন্য চেষ্টা করি, অনুগ্রহ করে মনে রাখবেন যে স্বয়ংক্রিয় অনুবাদে ত্রুটি বা অসঙ্গতি থাকতে পারে। মূল নথিটি তার স্বভাষায় কর্তৃত্বপূর্ণ উৎস হিসেবে বিবেচিত হওয়া উচিত। গুরুত্বপূর্ণ তথ্যের জন্য পেশাদার মানব অনুবাদ সুপারিশ করা হয়। এই অনুবাদের ব্যবহারে প্রয়োজনীয় ভুল বোঝাবুঝি বা ভুল ব্যাখ্যার জন্য আমরা দায়বদ্ধ নই।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->