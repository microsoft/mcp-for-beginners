# Xác thực đơn giản

Bài học này hướng đến [đặc tả MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Cấp độ:** Trung cấp. **Thời lượng dự kiến:** 60–120 phút, chưa tính thời gian thiết lập.
**Điều kiện tiên quyết:** [Bảo mật MCP](../../02-Security/README.md) và một
máy chủ MCP cục bộ đang hoạt động.

**Lộ trình:** [Trước: Bảo mật MCP](../../02-Security/README.md) |
[Tiếp theo: OAuth cho MCP](../../05-AdvancedTopics/mcp-oauth2-demo/README.md).

Bài học này giới thiệu thông tin xác thực và việc xác thực mã thông báo trước bài học
OAuth. Máy chủ ủy quyền cấp mã thông báo truy cập; máy chủ MCP là một
máy chủ tài nguyên xác thực chúng trước khi cấp quyền truy cập. Ví dụ Python
yêu cầu một bên cấp mã thông báo bên ngoài. Các ví dụ TypeScript sử dụng thông tin xác thực
phục vụ mục đích học tập cục bộ và không phải là một triển khai OAuth hoàn chỉnh.

## Xác thực là gì?

Auth là viết tắt của authentication (xác thực danh tính) và authorization (ủy quyền). Ý tưởng là chúng ta cần làm hai việc:

- **Xác thực danh tính** xác định danh tính của bên gọi.
- **Ủy quyền**, là quá trình xác định liệu người dùng có nên được truy cập vào những tài nguyên cụ thể mà họ yêu cầu hay không, chẳng hạn như các đơn hàng hoặc sản phẩm này, hoặc liệu họ được phép đọc nội dung nhưng không được xóa nội dung đó.

## Thông tin xác thực: cách cho hệ thống biết chúng ta là ai

Máy khách cung cấp thông tin xác thực cho máy chủ. Ví dụ gồm mật khẩu, khóa
API hoặc mã thông báo truy cập. Khóa API hoặc mã thông báo bearer không nhất thiết xác định
một người cụ thể.

Việc này bao gồm gửi thông tin đó trong một tiêu đề có tên là "Authorization", như sau:

```http
Authorization: Bearer secret123
```

Điều này minh họa thông tin xác thực bearer trong ví dụ đơn giản, không phải xác thực HTTP Basic. Basic sử dụng một dạng tiêu đề khác, `Authorization: Basic <base64(username:password)>`. Đừng bao giờ hardcode bất kỳ loại bí mật nào trong ứng dụng thực tế. Luồng tổng thể hoạt động như sau:

Người dùng yêu cầu dữ liệu từ máy khách. Máy khách gửi yêu cầu cùng
thông tin xác thực đến máy chủ. Máy chủ trả về dữ liệu hoặc phản hồi bằng mã
401 khi thông tin xác thực không hợp lệ.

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

Lớp xác thực kiểm tra thông tin xác thực trước khi trình xử lý MCP chạy.
Bài thực hành [Python](#-2--implement-a-middleware-for-the-server) cấu hình
SDK để xác thực mã thông báo do bên cấp phát hành và yêu cầu `Admin.Write` scope.
Bài thực hành cũng kiểm tra rằng yêu cầu không có thông tin xác thực sẽ nhận được thử thách 401.
Bài thực hành [ứng dụng khách TypeScript](#-3--send-web-request-with-credential-via-header)
gửi mã thông báo bearer đến máy chủ học tập cục bộ.

Ví dụ cơ bản Python yêu cầu `mcp:read` thay vào đó; hãy yêu cầu mã thông báo có
scope mà máy chủ bạn đang chạy yêu cầu.

Máy chủ từ chối thông tin xác thực bị thiếu hoặc không hợp lệ bằng mã 401. Thông tin xác thực hợp lệ
nhưng không có quyền có thể nhận mã 403.

## Bài thực hành: Triển khai xác thực

Hãy vận dụng kiến thức và thử triển khai. Kế hoạch như sau:

Máy chủ

- Tạo một máy chủ web và một phiên bản MCP.
- Triển khai middleware cho máy chủ.

Máy khách 

- Gửi yêu cầu web kèm thông tin xác thực qua tiêu đề.

### -1- Tạo một máy chủ web và một phiên bản MCP

> [!NOTE]
> Các ví dụ TypeScript sử dụng SDK mô-đun phiên bản 2.4.0 với các yêu cầu
> độc lập, có xác thực `2026-07-28` . Không có bước bắt tay khởi tạo
> hoặc ID phiên giao thức. Xem
> [Những thay đổi trong MCP: Đặc tả 2026-07-28](../../01-CoreConcepts/mcp-2026-07-28.md).

Ở bước đầu tiên, chúng ta cần tạo phiên bản máy chủ web và MCP Server.

**Python**

Tạo một máy chủ MCP bằng các giao diện xác thực của Python SDK 2.3.0
và chạy ứng dụng HTTP phi trạng thái. Làm theo hướng dẫn
[thiết lập ví dụ cơ bản](./code/basic/python/README.md) hoặc
[thiết lập lời giải](./solution/python/README.md) trong một môi trường riêng.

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

Trong đoạn mã này, chúng ta:

- Cấu hình bộ xác minh, scope bắt buộc và siêu dữ liệu tài nguyên được bảo vệ.
- Đăng ký một công cụ đồng hồ và chạy máy chủ trên loopback với các bước kiểm tra Host và Origin.

**TypeScript**

Ở đây chúng ta tạo một phiên bản MCP Server.

```typescript
import { createMcpHandler, McpServer } from "@modelcontextprotocol/server";
import { toNodeHandler } from "@modelcontextprotocol/node";
```

Dùng `createMcpHandler` để tạo một máy chủ mới cho mỗi yêu cầu. Xác thực trước khi chuyển tiếp đến `toNodeHandler`; không lưu trữ các kết nối truyền tải phiên:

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

Trình xử lý phục vụ HTTP hiện đại theo từng yêu cầu. Nó không khởi tạo phiên hoặc mở luồng GET độc lập.

Tiếp theo, xác thực thông tin xác thực đến trước khi xử lý các yêu cầu MCP.

### -2- Triển khai middleware cho máy chủ

Lớp xác thực kiểm tra tiêu đề `Authorization` trước khi một yêu cầu
có thể liệt kê công cụ, đọc tài nguyên hoặc gọi một tính năng MCP khác. Python SDK
cung cấp lớp này; ví dụ TypeScript tự kiểm tra mã thông báo cục bộ.

**Python**

SDK cung cấp lớp xác thực. Khi máy chủ đang chạy, hãy kiểm tra một
yêu cầu không có tiêu đề `Authorization` :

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

Ở đây, chúng ta gửi thông báo 401 Unauthorized vì máy khách không vượt qua bước xác thực.

Thông tin xác thực không hợp lệ cũng phải trả về 401 Unauthorized. Thông tin xác thực hợp lệ
nhưng không có quyền có thể nhận 403 Forbidden. Cấu hình bộ xác minh của SDK:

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

Phần `JWTVerifier` triển khai trong lời giải xác thực nhà phát hành,
đối tượng nhận, chữ ký, thời hạn và các claim bắt buộc bằng JWKS của nhà phát hành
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

Không đưa thông tin xác thực vào mã nguồn; hãy cấu hình nhà phát hành đáng tin cậy và
các khóa của họ thông qua cấu hình triển khai đáng tin cậy.

**TypeScript**

Máy chủ HTTP Node ở trên kiểm tra thông tin xác thực trước khi chuyển tiếp các yêu cầu.

Chúng ta cần:

- Tương tác với biến yêu cầu để kiểm tra thông tin xác thực được truyền trong `Authorization` thuộc tính.
- Xác thực thông tin xác thực; nếu hợp lệ, cho phép yêu cầu tiếp tục để yêu cầu MCP của máy khách thực hiện tác vụ cần thiết (ví dụ liệt kê công cụ, đọc tài nguyên hoặc thực hiện bất kỳ việc gì khác liên quan đến MCP).

Trước tiên, yêu cầu mã thông báo học tập phía máy chủ khi khởi động:

```typescript
const token = process.env.MCP_TOKEN;
if (!token) throw new Error("Set MCP_TOKEN before starting the server");
```

Tiếp theo, so sánh thông tin xác thực trong yêu cầu và từ chối nếu bị thiếu hoặc không hợp lệ:

```typescript
const supplied = Buffer.from(req.headers.authorization ?? "");
if (supplied.length !== expected.length || !timingSafeEqual(supplied, expected)) {
  res.writeHead(401, { "WWW-Authenticate": 'Bearer realm="local-mcp-lesson"' }).end("Unauthorized");
  return;
}
```

Thông tin xác thực không hợp lệ trả về 401. Thông tin xác thực hợp lệ nhưng không đủ quyền cho một thao tác sẽ trả về 403.

Yêu cầu được chấp nhận sẽ được chuyển đến trình xử lý MCP:

```typescript
// Only authenticated requests reach this adapter.
await handler(req, res);
```

Chúng ta đã thiết lập máy chủ web để chấp nhận middleware kiểm tra thông tin xác thực mà hy vọng máy khách gửi đến. Còn chính máy khách thì sao?

### -3- Gửi yêu cầu web kèm thông tin xác thực qua tiêu đề

Chúng ta cần đảm bảo máy khách gửi thông tin xác thực qua tiêu đề. Vì sẽ dùng một ứng dụng khách MCP để làm việc này, chúng ta cần tìm hiểu cách thực hiện.

**Python**

Với máy khách, chúng ta cần truyền một tiêu đề chứa thông tin xác thực như sau:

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

Lưu ý cách chúng ta điền `headers` thuộc tính của ứng dụng khách HTTP như sau `headers={"Authorization": f"Bearer {token}"}`. Trong Python SDK 2.x, tiêu đề, thời gian chờ và xác thực được cấu hình trên `httpx2.AsyncClient` đối tượng mà bạn truyền cho `streamable_http_client`.

**TypeScript**

Chúng ta có thể giải quyết việc này qua hai bước:

1. Điền thông tin xác thực vào một đối tượng cấu hình.
2. Truyền đối tượng cấu hình cho phương thức truyền tải.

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

Ở trên, bạn có thể thấy chúng ta phải tạo một đối tượng `options` và đặt các tiêu đề bên dưới thuộc tính `requestInit` .

QUAN TRỌNG: Nhưng làm sao cải thiện cách này? Cách triển khai hiện tại có một số vấn đề. Trước hết, việc truyền thông tin xác thực như thế này khá rủi ro nếu ít nhất bạn không dùng HTTPS. Ngay cả khi đó, thông tin xác thực vẫn có thể bị đánh cắp, nên bạn cần một hệ thống cho phép dễ dàng thu hồi mã thông báo và bổ sung các bước kiểm tra như yêu cầu đến từ đâu trên thế giới, có được gửi quá thường xuyên (như hành vi của bot)hay không; nói ngắn gọn, có rất nhiều điều cần lưu ý. 

Ví dụ cục bộ này là điểm khởi đầu để học tập, không phải một thiết kế xác thực
dùng trong môi trường thực tế. Tiếp theo, hãy tìm hiểu định dạng Mã thông báo Web JSON (JWT) và
các bước kiểm tra bổ sung cần có trong thiết kế dựa trên mã thông báo.

## Mã thông báo Web JSON, JWT

JWT chứa các claim và thường được ký để bên nhận có thể kiểm tra tính
toàn vẹn. Chỉ riêng JWT không xác thực danh tính bên gọi hoặc đảm bảo việc
ủy quyền an toàn:

- **Xác thực trước khi sử dụng.** Kiểm tra chữ ký, thuật toán được phép, nhà phát hành,
  đối tượng nhận, thời hạn và mọi claim khác mà chính sách của bạn yêu cầu. Giải mã mã thông báo
  không đồng nghĩa với xác thực.
- **Giới hạn quyền truy cập.** Kiểm tra scope hoặc vai trò cho từng thao tác. Các claim không
  tự động thực thi quyền; nội dung được ký không nhất thiết
  được mã hóa.
- **Bảo vệ thông tin xác thực.** Sử dụng HTTPS bên ngoài loopback cục bộ, tránh chia sẻ
  mã thông báo và dùng thời hạn ngắn phù hợp với ứng dụng.
- **Lên kế hoạch thu hồi.** Mã thông báo tự chứa không tự động hỗ trợ
  thu hồi hoặc kiểm tra trạng thái. Việc này cần hệ thống danh tính
  và máy chủ tài nguyên hỗ trợ.

Nhà cung cấp danh tính có thể cấp mã thông báo trong các luồng OAuth và OpenID Connect.
Bài thực hành cục bộ này minh họa cơ chế mã thông báo, không phải luồng OAuth hoàn chỉnh.

## Tìm hiểu cách xác thực JWT

Ở cấp độ tổng quan, những thay đổi chúng ta cần thực hiện là:

- **Học cách tạo mã thông báo JWT** và chuẩn bị để gửi từ máy khách đến máy chủ.
- **Xác thực mã thông báo JWT**, và nếu hợp lệ, cho phép máy khách truy cập tài nguyên của chúng ta.
- **Lưu trữ mã thông báo an toàn**. Cách chúng ta lưu trữ mã thông báo này.
- **Bảo vệ các tuyến**. Chúng ta cần bảo vệ các tuyến; trong trường hợp này, cần bảo vệ các tuyến và những tính năng MCP cụ thể.
- **Xem xét việc làm mới mã thông báo**. Một hệ thống danh tính dùng trong môi trường thực tế có thể cấp và luân chuyển
  mã thông báo làm mới; bài thực hành cục bộ này không triển khai luồng đó.

### -1- Tạo mã thông báo JWT

Trước hết, mã thông báo JWT có các phần sau:

- **tiêu đề**, thuật toán được sử dụng và loại mã thông báo.
- **payload**, các claim, chẳng hạn như sub (người dùng hoặc thực thể mà mã thông báo đại diện. Trong tình huống xác thực, đây thường là ID người dùng), exp (thời điểm mã thông báo hết hạn) role (vai trò)
- **chữ ký**, được ký bằng khóa bí mật hoặc khóa riêng tư.

Để làm việc này, chúng ta cần tạo tiêu đề, payload rồi mã hóa mã thông báo.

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

Trong đoạn mã trên, chúng ta đã:

- Ký mã thông báo bằng RS256 và khóa riêng RSA được tạo.
- Thêm nhà phát hành, đối tượng nhận, chủ thể, ID máy khách, scope, thời điểm phát hành và các claim
  hết hạn, sau đó xác minh mã thông báo bằng khóa công khai tương ứng.

**TypeScript**

Ở đây, chúng ta cần một số gói phụ thuộc hỗ trợ tạo mã thông báo JWT.
Làm theo [hướng dẫn lời giải TypeScript](./solution/typescript/README.md) để
thiết lập. Trình tạo thay thế `.env.token` mà không in mã thông báo hoặc
chỉnh sửa `.env`. Đừng chia sẻ mã thông báo hoặc commit tệp này.
Trên các hệ thống POSIX, trình tạo giới hạn quyền truy cập của các tệp mã thông báo mới và hiện có
chỉ dành cho chủ sở hữu trước khi ghi. Trên Windows, hãy tự giới hạn ACL của tệp;
các bit chế độ POSIX không bảo vệ ACL của Windows.

Các gói phụ thuộc

```sh

npm install jsonwebtoken
npm install --save-dev @types/jsonwebtoken
```

Giờ đã có các phần cần thiết, hãy tạo tiêu đề, payload và từ đó tạo mã thông báo đã mã hóa.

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

Mã thông báo này:

Được ký bằng HS256
Có hiệu lực trong 1 giờ
Bao gồm các claim như sub, name, admin, iat và exp.

### -2- Xác thực mã thông báo

Chúng ta cũng cần xác thực mã thông báo. Việc này nên được thực hiện trên máy chủ để đảm bảo nội dung máy khách gửi đến thực sự hợp lệ. Có nhiều bước kiểm tra cần thực hiện, từ xác thực cấu trúc đến xác thực tính hợp lệ. Bạn cũng nên bổ sung các bước kiểm tra khác để xác nhận người dùng thuộc hệ thống của bạn, cùng nhiều điều khác.

Để xác thực mã thông báo, chúng ta cần giải mã nó để đọc nội dung, sau đó bắt đầu kiểm tra tính hợp lệ:

**Python**

```python
# After defining demonstrate() from the JWT lab:
claims = demonstrate()
print(claims)
```

Hàm `demonstrate` xác minh chữ ký bằng khóa công khai và
kiểm tra các claim đã cấu hình. Lỗi xác thực sẽ phát sinh ngoại lệ.

**TypeScript**

Ở đây chúng ta cần gọi `jwt.verify` để lấy phiên bản đã giải mã của mã thông báo, từ đó có thể phân tích thêm. Nếu lệnh gọi này thất bại, cấu trúc mã thông báo không đúng hoặc mã thông báo không còn hợp lệ. 

```typescript
const claims = verifyToken(token);
if (!claims) throw new Error("Invalid or expired token");
```

LƯU Ý: như đã đề cập trước đó, chúng ta nên thực hiện các bước kiểm tra bổ sung để đảm bảo mã thông báo này chỉ đến một người dùng trong hệ thống và người dùng đó có các quyền như mã thông báo nêu ra.

Tiếp theo, hãy tìm hiểu về kiểm soát truy cập dựa trên vai trò, còn gọi là RBAC.

## Thêm kiểm soát truy cập dựa trên vai trò

Ý tưởng là thể hiện rằng các vai trò khác nhau có quyền khác nhau. Ví dụ, chúng ta giả định quản trị viên có thể làm mọi việc, người dùng thông thường có thể đọc/và ghi, còn khách chỉ có thể đọc. Vì vậy, đây là một số cấp quyền có thể có:

- Admin.Write 
- User.Read
- Guest.Read

Vai trò và scope OAuth không giống nhau: hệ thống danh tính có thể ánh xạ vai trò sang
scope, nhưng các ví dụ sau kiểm tra scope thay vì triển khai việc ánh xạ đó.
Kiểm tra áp dụng trên toàn bộ endpoint sẽ áp dụng cho mọi yêu cầu; việc
ủy quyền chi tiết hơn cũng phải được thực thi cho từng thao tác.

**Python**

Cấu hình bộ xác minh [trước đó](#-2--implement-a-middleware-for-the-server)
sử dụng `required_scopes=["Admin.Write"]` cho toàn bộ endpoint. Hãy thay đổi
thiết lập này để yêu cầu một scope khác. Đây không phải là bước kiểm tra quyền theo từng công cụ.

Chạy máy chủ cục bộ với bước xác thực Host và Origin:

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

Trình xử lý HTTP Node này kiểm tra mã thông báo trước khi chuyển tiếp từng yêu cầu.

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

Trình xử lý sử dụng `verifyToken`, sau đó kiểm tra một
danh sách `User.Read` và phạm vi. Một ứng dụng thực tế cần dữ liệu định danh đáng tin cậy
cùng các quy tắc phân quyền phù hợp với từng thao tác.

Máy khách gửi JWT đã tạo của nó đến trình xử lý cục bộ:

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

Tiếp theo, hãy kiểm tra quyền truy cập vào một công cụ MCP cụ thể.

### -3- Thêm RBAC vào MCP

Quyền truy cập cũng có thể cần khác nhau tùy theo công cụ, tài nguyên hoặc lời nhắc. Ví dụ
này kiểm tra phạm vi của token, chứ không kiểm tra trực tiếp vai trò. Một hệ thống dựa trên vai trò cũng
cần ánh xạ đáng tin cậy từ vai trò sang quyền. SDK Python cung cấp
token truy cập đã xác minh cho trình xử lý công cụ:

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

Trình xử lý TypeScript ở trên kiểm tra `User.Read` cho toàn bộ điểm cuối; nó
không triển khai phân quyền theo từng công cụ. Hãy thêm bước kiểm tra dành riêng cho yêu cầu trước khi
thực hiện bất kỳ thao tác đặc quyền nào, thay vì chỉ dựa vào bước kiểm tra
điểm cuối đó.

### Tổng kết

Hãy thử áp dụng các bước kiểm tra xác thực và phạm vi trong những bài tập bên dưới.

## Bài tập 1: Tạo máy chủ và máy khách MCP sử dụng thông tin xác thực bearer

Ở đây, bạn sẽ vận dụng những gì đã học về cách gửi thông tin xác thực qua tiêu đề.

## Lời giải 1

[Lời giải 1](./code/README.md)

## Bài tập 2: Nâng cấp lời giải của Bài tập 1 để sử dụng JWT

Hãy lấy lời giải đầu tiên, nhưng lần này, cùng cải thiện nó. 

Thay thông tin xác thực bearer cố định cục bộ bằng bài tập JWT.

## Lời giải 2

[Lời giải 2](./solution/README.md)

## Thử thách

Thêm bước kiểm tra phạm vi theo từng công cụ như trong mục “Thêm RBAC vào MCP”. Đối với
kiểm soát truy cập dựa trên vai trò, hãy định nghĩa và thực thi một ánh xạ đáng tin cậy từ vai trò sang quyền.

## Tóm tắt

Bài học này giới thiệu về xác thực, phân quyền, JSON Web Token (JWT),
và kiểm soát truy cập dựa trên vai trò (RBAC). Các ví dụ cục bộ là công cụ phục vụ giảng dạy,
không thể thay thế các biện pháp kiểm soát danh tính và phân quyền trong môi trường thực tế.

Chúng ta đã xây dựng nền tảng vững chắc với JWT tùy chỉnh, nhưng khi mở rộng quy mô, chúng ta đang chuyển sang mô hình danh tính dựa trên tiêu chuẩn. Việc áp dụng một IdP như Entra hoặc Keycloak cho phép chúng ta giao việc cấp, xác thực và quản lý vòng đời token cho một nền tảng đáng tin cậy — nhờ đó có thể tập trung vào logic ứng dụng và trải nghiệm người dùng.

Để tìm hiểu nội dung đó, chúng tôi có một chương [nâng cao hơn về Entra](../../05-AdvancedTopics/mcp-security-entra/README.md)

## Kiểm tra mức độ hiểu bài

1. Xác thực và phân quyền khác nhau như thế nào?
2. Có token có đồng nghĩa với việc người gọi được phép gọi mọi công cụ không?

Xác thực xác định người gọi là ai. Phân quyền quyết định người gọi
đó được phép làm gì. Hãy kiểm tra quyền cho từng công cụ; chỉ có token thì không
cấp quyền truy cập vào mọi thao tác.

## Tiếp theo là gì

- Tiếp theo: [OAuth cho MCP](../../05-AdvancedTopics/mcp-oauth2-demo/README.md),
  sau đó là [bảo mật Microsoft Entra](../../05-AdvancedTopics/mcp-security-entra/README.md).
- Tùy chọn: [Thiết lập các máy chủ MCP khác](../12-mcp-hosts/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Tuyên bố miễn trừ trách nhiệm**:
Tài liệu này đã được dịch bằng dịch vụ dịch thuật AI [Co-op Translator](https://github.com/Azure/co-op-translator). Mặc dù chúng tôi cố gắng đảm bảo độ chính xác, xin lưu ý rằng bản dịch tự động có thể chứa lỗi hoặc sai sót. Tài liệu gốc bằng ngôn ngữ gốc nên được coi là nguồn tin chính thức. Đối với thông tin quan trọng, nên sử dụng dịch vụ dịch thuật chuyên nghiệp bởi con người. Chúng tôi không chịu trách nhiệm về bất kỳ hiểu lầm hoặc giải thích sai nào phát sinh từ việc sử dụng bản dịch này.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->