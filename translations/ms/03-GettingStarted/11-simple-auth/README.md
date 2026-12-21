# Pengesahan ringkas

Pelajaran ini menyasarkan [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Tahap:** Pertengahan. **Anggaran masa:** 60–120 minit, tidak termasuk persediaan.
**Prasyarat:** [Keselamatan MCP](../../02-Security/README.md) dan pelayan MCP tempatan yang berfungsi.
tempatan.

**Laluan:** [Sebelumnya: Keselamatan MCP](../../02-Security/README.md) |
[Seterusnya: OAuth untuk MCP](../../05-AdvancedTopics/mcp-oauth2-demo/README.md).

Pelajaran ini memperkenalkan kelayakan dan pengesahan token sebelum pelajaran
OAuth. Pelayan kebenaran mengeluarkan token akses; pelayan MCP ialah
pelayan sumber yang mengesahkannya sebelum memberikan akses. Contoh Python
memerlukan penerbit luaran. Contoh TypeScript menggunakan kelayakan pengajaran
tempatan dan bukan pelaksanaan OAuth yang lengkap.

## Apakah yang dimaksudkan dengan pengesahan?

Auth ialah singkatan bagi pengesahan identiti dan kebenaran. Kita perlu melakukan dua perkara:

- **Pengesahan identiti** menentukan identiti pemanggil.
- **Kebenaran**, ialah proses menentukan sama ada pengguna patut mempunyai akses kepada sumber khusus yang dimintanya, contohnya pesanan atau produk tertentu, atau sama ada mereka dibenarkan membaca kandungan tetapi tidak memadamkannya.

## Kelayakan: cara kita memberitahu sistem siapa diri kita

Klien mengemukakan kelayakan kepada pelayan. Contohnya termasuk kata laluan, kunci
API atau token akses. Kunci API atau token pembawa tidak semestinya mengenal pasti
orang tertentu.

Ini melibatkan penghantaran melalui pengepala yang dipanggil "Authorization" seperti berikut:

```http
Authorization: Bearer secret123
```

Ini menunjukkan kelayakan pembawa dalam contoh ringkas, bukan pengesahan HTTP Basic. Basic menggunakan bentuk pengepala yang berbeza, `Authorization: Basic <base64(username:password)>`. Jangan sekali-kali mengekod keras mana-mana jenis rahsia dalam aplikasi sebenar. Aliran keseluruhannya berfungsi seperti berikut:

Pengguna meminta data daripada klien. Klien menghantar permintaan bersama
kelayakannya kepada pelayan. Pelayan sama ada memulangkan data atau membalas dengan
401 apabila kelayakan tidak sah.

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

Lapisan pengesahan memeriksa kelayakan sebelum pengendali MCP dijalankan.
Latihan [Python](#-2--implement-a-middleware-for-the-server) mengkonfigurasi
SDK untuk mengesahkan token yang diberikan oleh penerbit dan mewajibkan skop `Admin.Write` .
Ia juga menyemak bahawa permintaan tanpa kelayakan menerima cabaran 401.
Latihan [klien TypeScript](#-3--send-web-request-with-credential-via-header)
menghantar token pembawa kepada pelayan pengajaran tempatan.

Contoh asas Python memerlukan `mcp:read` sebaliknya; minta token dengan skop
yang diwajibkan oleh pelayan yang anda jalankan.

Pelayan menolak kelayakan yang tiada atau tidak sah dengan 401. Kelayakan yang sah
tetapi tidak mempunyai kebenaran mungkin menerima 403.

## Latihan: Laksanakan pengesahan

Mari gunakan pengetahuan kita dan cuba melaksanakannya. Berikut ialah rancangannya:

Pelayan

- Cipta pelayan web dan tika MCP.
- Laksanakan perisian perantara untuk pelayan.

Klien 

- Hantar permintaan web dengan kelayakan melalui pengepala.

### -1- Cipta pelayan web dan tika MCP

> [!NOTE]
> Contoh TypeScript menggunakan SDK modular 2.4.0 dengan permintaan yang
> diautentikasi dan `2026-07-28` serba lengkap. Tiada jabat tangan pemulaan
> atau ID sesi protokol. Lihat
> [Perkara yang Berubah dalam MCP: Spesifikasi 2026-07-28](../../01-CoreConcepts/mcp-2026-07-28.md).

Dalam langkah pertama, kita perlu mencipta tika pelayan web dan Pelayan MCP.

**Python**

Cipta pelayan MCP dengan antara muka pengesahan SDK Python 2.3.0
dan jalankan aplikasi HTTP tanpa kewargaan. Ikuti
[persediaan contoh asas](./code/basic/python/README.md) atau
[persediaan penyelesaian](./solution/python/README.md) dalam persekitaran yang berasingan.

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

Dalam kod ini kita:

- Mengkonfigurasi pengesah, skop wajib dan metadata sumber terlindung.
- Mendaftarkan alat jam dan menjalankan pelayan pada gelung balik dengan pemeriksaan Host dan Origin.

**TypeScript**

Di sini kita mencipta tika Pelayan MCP.

```typescript
import { createMcpHandler, McpServer } from "@modelcontextprotocol/server";
import { toNodeHandler } from "@modelcontextprotocol/node";
```

Gunakan `createMcpHandler` untuk membina pelayan baharu bagi setiap permintaan. Lakukan pengesahan sebelum memajukan permintaan kepada `toNodeHandler`; jangan simpan pengangkutan sesi:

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

Pengendali ini menyediakan HTTP moden bagi setiap permintaan. Ia tidak memulakan sesi atau membuka strim GET kendiri.

Seterusnya, sahkan kelayakan yang masuk sebelum mengendalikan permintaan MCP.

### -2- Laksanakan perisian perantara untuk pelayan

Lapisan pengesahan memeriksa pengepala `Authorization` sebelum permintaan
boleh menyenaraikan alat, membaca sumber atau memanggil ciri MCP yang lain. SDK Python
menyediakan lapisan ini; contoh TypeScript melakukan pemeriksaan token tempatannya sendiri.

**Python**

SDK menyediakan lapisan pengesahan. Semasa pelayan berjalan, periksa
permintaan yang tidak menyertakan pengepala `Authorization` :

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

Di sini kita menghantar mesej 401 tidak dibenarkan kerana klien gagal dalam pengesahan.

Kelayakan yang tidak sah juga sepatutnya memulangkan 401 Tidak Dibenarkan. Kelayakan yang sah
tanpa kebenaran boleh menerima 403 Dilarang. Konfigurasikan pengesah SDK:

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

Pelaksanaan `JWTVerifier` dalam penyelesaian mengesahkan penerbit,
audiens, tandatangan, tempoh sah dan tuntutan wajib menggunakan JWKS penerbit
(Set Kunci Web JSON):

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

Jauhkan kelayakan daripada kod sumber dan konfigurasikan penerbit yang dipercayai serta
kuncinya melalui konfigurasi penggunaan yang dipercayai.

**TypeScript**

Pelayan HTTP Node di atas memeriksa kelayakan sebelum memajukan permintaan.

Kita perlu:

- Mengakses pemboleh ubah permintaan untuk memeriksa kelayakan yang dihantar dalam `Authorization` sifat.
- Mengesahkan kelayakan, dan jika sah membenarkan permintaan diteruskan supaya permintaan MCP klien menjalankan fungsinya (contohnya menyenaraikan alat, membaca sumber atau perkara berkaitan MCP yang lain).

Mula-mula, wajibkan token pengajaran pada bahagian pelayan semasa permulaan:

```typescript
const token = process.env.MCP_TOKEN;
if (!token) throw new Error("Set MCP_TOKEN before starting the server");
```

Seterusnya, bandingkan kelayakan permintaan dan tolak jika tiada atau tidak sah:

```typescript
const supplied = Buffer.from(req.headers.authorization ?? "");
if (supplied.length !== expected.length || !timingSafeEqual(supplied, expected)) {
  res.writeHead(401, { "WWW-Authenticate": 'Bearer realm="local-mcp-lesson"' }).end("Unauthorized");
  return;
}
```

Kelayakan tidak sah memulangkan 401. Kelayakan sah yang tidak mempunyai kebenaran mencukupi untuk sesuatu operasi memulangkan 403.

Permintaan yang diterima diteruskan kepada pengendali MCP:

```typescript
// Only authenticated requests reach this adapter.
await handler(req, res);
```

Kita telah menyediakan pelayan web untuk menerima perisian perantara yang memeriksa kelayakan yang diharapkan dihantar oleh klien. Bagaimana pula dengan klien itu sendiri?

### -3- Hantar permintaan web dengan kelayakan melalui pengepala

Kita perlu memastikan klien menghantar kelayakan melalui pengepala. Memandangkan kita akan menggunakan klien MCP untuk berbuat demikian, kita perlu mengetahui caranya.

**Python**

Bagi klien, kita perlu menghantar pengepala yang mengandungi kelayakan kita seperti berikut:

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

Perhatikan cara kita mengisi sifat `headers` klien HTTP seperti berikut `headers={"Authorization": f"Bearer {token}"}`. Dalam SDK Python 2.x, pengepala, tamat masa dan pengesahan dikonfigurasikan pada `httpx2.AsyncClient` yang anda berikan kepada `streamable_http_client`.

**TypeScript**

Kita boleh melakukannya dalam dua langkah:

1. Isikan objek konfigurasi dengan kelayakan kita.
2. Berikan objek konfigurasi kepada pengangkutan.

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

Di sini anda dapat melihat bahawa kita perlu mencipta objek `options` dan meletakkan pengepala di bawah sifat `requestInit` .

PENTING: Bagaimanakah kita boleh menambah baiknya? Pelaksanaan semasa mempunyai beberapa isu. Pertama sekali, menghantar kelayakan seperti ini agak berisiko melainkan anda sekurang-kurangnya menggunakan HTTPS. Walaupun begitu, kelayakan itu boleh dicuri, jadi anda memerlukan sistem yang membolehkan anda membatalkan token dengan mudah dan menambah pemeriksaan lain seperti lokasi asal permintaan serta sama ada permintaan berlaku terlalu kerap (tingkah laku seakan bot), ringkasnya, terdapat pelbagai perkara yang perlu dipertimbangkan. 

Contoh tempatan ini ialah titik permulaan untuk pembelajaran, bukannya reka bentuk
pengesahan untuk kegunaan produksi. Seterusnya, terokai format Token Web JSON (JWT) dan
pemeriksaan tambahan yang diperlukan oleh reka bentuk berasaskan token.

## Token Web JSON (JWT)

JWT mengandungi tuntutan dan selalunya ditandatangani supaya penerima boleh menyemak
integritinya. JWT sahaja tidak mengesahkan pemanggil atau menjamin
kebenaran yang selamat:

- **Sahkan sebelum digunakan.** Semak tandatangan, algoritma yang dibenarkan, penerbit,
  audiens, tempoh sah dan sebarang tuntutan lain yang diwajibkan oleh dasar anda. Menyahkod token
  bukanlah pengesahan.
- **Hadkan akses.** Semak skop atau peranan bagi setiap operasi. Tuntutan tidak
  menguatkuasakan kebenaran secara automatik, dan muatan yang ditandatangani tidak semestinya
  disulitkan.
- **Lindungi kelayakan.** Gunakan HTTPS selain pada gelung balik tempatan, elakkan perkongsian
  token dan gunakan tempoh hayat singkat yang sesuai untuk aplikasi.
- **Rancang pembatalan.** Token kendiri tidak menyediakan pembatalan
  atau introspeksi secara automatik. Kedua-duanya memerlukan sokongan daripada sistem identiti
  dan pelayan sumber.

Penyedia identiti boleh mengeluarkan token sebagai sebahagian daripada aliran OAuth dan OpenID Connect.
Latihan tempatan ini menunjukkan mekanik token, bukan aliran OAuth yang lengkap.

## Meneroka pengesahan JWT

Jadi, perubahan yang perlu kita lakukan pada peringkat gambaran besar ialah:

- **Belajar membina token JWT** dan menyediakannya untuk dihantar dari klien ke pelayan.
- **Sahkan token JWT**, dan jika sah, benarkan klien mengakses sumber kita.
- **Penyimpanan token yang selamat**. Cara kita menyimpan token ini.
- **Lindungi laluan**. Kita perlu melindungi laluan; dalam kes kita, kita perlu melindungi laluan dan ciri MCP tertentu.
- **Pertimbangkan pembaharuan token**. Sistem identiti produksi mungkin mengeluarkan dan menggilirkan
  token muat semula; latihan tempatan ini tidak melaksanakan aliran tersebut.

### -1- Bina token JWT

Pertama sekali, token JWT mempunyai bahagian berikut:

- **pengepala**, algoritma yang digunakan dan jenis token.
- **muatan**, tuntutan seperti sub (pengguna atau entiti yang diwakili oleh token. Dalam senario pengesahan, ini biasanya ID pengguna), exp (masa tamat tempohnya) role (peranan)
- **tandatangan**, ditandatangani dengan rahsia atau kunci persendirian.

Untuk ini, kita perlu membina pengepala dan muatan, kemudian menghasilkan token yang dikodkan.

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

Dalam kod di atas, kita telah:

- Menandatangani token menggunakan RS256 dan kunci persendirian RSA yang dijana.
- Menambah tuntutan penerbit, audiens, subjek, ID klien, skop, masa dikeluarkan dan masa tamat
  tempoh, kemudian mengesahkan token dengan kunci awam yang sepadan.

**TypeScript**

Di sini kita memerlukan beberapa kebergantungan untuk membantu membina token JWT.
Ikuti [panduan penyelesaian TypeScript](./solution/typescript/README.md) untuk
persediaan. Penjananya menggantikan `.env.token` tanpa mencetak token atau
mengubah suai `.env`. Jangan kongsi token atau masukkan fail itu ke dalam repositori.
Pada sistem POSIX, penjana mengehadkan kebenaran fail token baharu dan sedia ada kepada
pemilik sahaja sebelum menulis. Pada Windows, hadkan ACL fail itu sendiri;
bit mod POSIX tidak memberikan perlindungan ACL Windows.

Kebergantungan

```sh

npm install jsonwebtoken
npm install --save-dev @types/jsonwebtoken
```

Setelah semuanya tersedia, mari cipta pengepala dan muatan, kemudian hasilkan token yang dikodkan.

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

Token ini:

Ditandatangani menggunakan HS256
Sah selama 1 jam
Mengandungi tuntutan seperti sub, name, admin, iat dan exp.

### -2- Sahkan token

Kita juga perlu mengesahkan token. Ini perlu dilakukan pada pelayan untuk memastikan token yang dihantar oleh klien benar-benar sah. Terdapat banyak pemeriksaan yang perlu dilakukan, daripada mengesahkan strukturnya hingga kesahihannya. Anda juga digalakkan menambah pemeriksaan lain untuk memastikan pengguna berada dalam sistem anda dan sebagainya.

Untuk mengesahkan token, kita perlu menyahkodnya supaya dapat membacanya, kemudian mula memeriksa kesahihannya:

**Python**

```python
# After defining demonstrate() from the JWT lab:
claims = demonstrate()
print(claims)
```

Fungsi `demonstrate` mengesahkan tandatangan dengan kunci awam dan
memeriksa tuntutan yang dikonfigurasikan. Kegagalan pengesahan akan mencetuskan pengecualian.

**TypeScript**

Di sini kita perlu memanggil `jwt.verify` untuk mendapatkan versi token yang telah dinyahkod supaya kita boleh menganalisisnya dengan lebih lanjut. Jika panggilan ini gagal, struktur token itu tidak betul atau token itu tidak lagi sah. 

```typescript
const claims = verifyToken(token);
if (!claims) throw new Error("Invalid or expired token");
```

NOTA: seperti yang dinyatakan sebelum ini, kita patut melakukan pemeriksaan tambahan untuk memastikan token ini merujuk kepada pengguna dalam sistem kita dan memastikan pengguna itu mempunyai hak yang didakwa dimilikinya.

Seterusnya, mari lihat kawalan akses berasaskan peranan, yang juga dikenali sebagai RBAC.

## Menambah kawalan akses berasaskan peranan

Ideanya ialah peranan yang berbeza mempunyai kebenaran yang berbeza. Contohnya, kita andaikan pentadbir boleh melakukan segala-galanya, pengguna biasa boleh membaca/dan menulis, manakala tetamu hanya boleh membaca. Oleh itu, berikut ialah beberapa tahap kebenaran yang mungkin:

- Admin.Write 
- User.Read
- Guest.Read

Peranan dan skop OAuth bukanlah perkara yang sama: sistem identiti mungkin memetakan peranan kepada
skop, tetapi contoh berikut memeriksa skop dan bukannya melaksanakan pemetaan tersebut
. Pemeriksaan pada seluruh titik akhir terpakai kepada setiap permintaan; kebenaran yang lebih terperinci
juga perlu dikuatkuasakan bagi setiap operasi.

**Python**

Konfigurasi pengesah [terdahulu](#-2--implement-a-middleware-for-the-server)
menggunakan `required_scopes=["Admin.Write"]` untuk seluruh titik akhir. Ubah tetapan ini
untuk mewajibkan skop yang berbeza. Ini bukan pemeriksaan kebenaran bagi setiap alat.

Jalankan pelayan secara tempatan dengan pengesahan Host dan Origin:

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

Pengendali HTTP Node ini memeriksa token sebelum memajukan setiap permintaan.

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

Pengendali menggunakan `verifyToken`, kemudian menyemak senarai kecil pengguna pengajaran yang dikodkan secara tetap
senarai dan `User.Read` skop. Aplikasi sebenar memerlukan identiti yang dipercayai
data dan peraturan kebenaran yang sesuai untuk setiap operasi.

Klien menghantar JWT yang dijananya kepada pengendali tempatan:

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

Seterusnya, semak kebenaran untuk alat MCP tertentu.

### -3- Tambahkan RBAC pada MCP

Kebenaran juga mungkin perlu berbeza mengikut alat, sumber atau gesaan. Contoh ini
menyemak skop token, bukan peranan secara langsung. Sistem berasaskan peranan juga
memerlukan pemetaan yang dipercayai daripada peranan kepada kebenaran. SDK Python menjadikan
token akses yang disahkan tersedia dalam pengendali alat:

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

Pengendali TypeScript di atas menyemak `User.Read` untuk keseluruhan titik akhir; ia
tidak melaksanakan kebenaran mengikut alat. Tambahkan semakan khusus permintaan sebelum
melakukan sebarang operasi yang mempunyai keistimewaan, dan jangan bergantung pada semakan titik akhir itu
sahaja.

### Kesimpulan

Cuba gunakan semakan pengesahan dan skop dalam tugasan di bawah.

## Tugasan 1: Bina pelayan dan klien MCP menggunakan kelayakan pembawa

Di sini anda akan menggunakan apa yang telah dipelajari tentang penghantaran kelayakan melalui pengepala.

## Penyelesaian 1

[Penyelesaian 1](./code/README.md)

## Tugasan 2: Tingkatkan penyelesaian daripada Tugasan 1 supaya menggunakan JWT

Gunakan penyelesaian pertama, tetapi kali ini mari kita perbaiknya. 

Gantikan kelayakan pembawa tetap setempat dengan latihan JWT.

## Penyelesaian 2

[Penyelesaian 2](./solution/README.md)

## Cabaran

Tambahkan semakan skop mengikut alat seperti yang terdapat dalam "Tambahkan RBAC pada MCP". Untuk kawalan akses
berasaskan peranan, takrifkan dan kuatkuasakan juga pemetaan peranan kepada kebenaran yang dipercayai.

## Ringkasan

Pelajaran ini memperkenalkan pengesahan, kebenaran, Token Web JSON (JWT),
dan kawalan akses berasaskan peranan (RBAC). Contoh setempat ini ialah alat pembelajaran,
bukannya pengganti kepada kawalan identiti dan kebenaran untuk produksi.

Kita telah membina asas yang kukuh dengan JWT tersuai, tetapi apabila skala kita berkembang, kita beralih kepada model identiti berasaskan piawaian. Penggunaan IdP seperti Entra atau Keycloak membolehkan kita menyerahkan pengeluaran, pengesahan dan pengurusan kitar hayat token kepada platform yang dipercayai — sekali gus membebaskan kita untuk menumpukan perhatian pada logik aplikasi dan pengalaman pengguna.

Untuk itu, kami mempunyai bab yang lebih [lanjut tentang Entra](../../05-AdvancedTopics/mcp-security-entra/README.md)

## Uji pemahaman anda

1. Apakah perbezaan antara pengesahan dengan kebenaran?
2. Adakah pemilikan token bermakna pemanggil boleh menggunakan setiap alat?

Pengesahan menentukan identiti pemanggil. Kebenaran menentukan perkara yang
boleh dilakukan oleh pemanggil itu. Semak kebenaran bagi setiap alat; token sahaja tidak
memberikan akses kepada setiap operasi.

## Apa Seterusnya

- Seterusnya: [OAuth untuk MCP](../../05-AdvancedTopics/mcp-oauth2-demo/README.md),
  diikuti oleh [Keselamatan Microsoft Entra](../../05-AdvancedTopics/mcp-security-entra/README.md).
- Pilihan: [Sediakan hos MCP yang lain](../12-mcp-hosts/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan perkhidmatan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Walaupun kami berusaha untuk ketepatan, sila ambil maklum bahawa terjemahan automatik mungkin mengandungi kesilapan atau ketidaktepatan. Dokumen asal dalam bahasa asalnya harus dianggap sebagai sumber yang sahih. Untuk maklumat penting, terjemahan oleh manusia profesional adalah disyorkan. Kami tidak bertanggungjawab terhadap sebarang salah faham atau salah tafsir yang timbul daripada penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->