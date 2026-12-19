# Autentikasi sederhana

Pelajaran ini ditujukan untuk [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Tingkat:** Menengah. **Perkiraan waktu:** 60–120 menit, tidak termasuk penyiapan.
**Prasyarat:** [Keamanan MCP](../../02-Security/README.md) dan
server MCP lokal yang berfungsi.

**Alur:** [Sebelumnya: Keamanan MCP](../../02-Security/README.md) |
[Berikutnya: OAuth untuk MCP.](../../05-AdvancedTopics/mcp-oauth2-demo/README.md).

Pelajaran ini memperkenalkan kredensial dan validasi token sebelum pelajaran tentang OAuth
Pelajaran ini. Server otorisasi menerbitkan token akses; server MCP adalah
server sumber daya yang memvalidasi token tersebut sebelum memberikan akses. Contoh Python
memerlukan penerbit eksternal. Contoh TypeScript menggunakan kredensial pembelajaran
lokal dan bukan implementasi OAuth yang lengkap.

## Apa yang dimaksud dengan autentikasi?

Auth adalah singkatan dari authentication dan authorization. Gagasan dasarnya adalah kita perlu melakukan dua hal:

- **Autentikasi** menetapkan identitas pemanggil.
- **Otorisasi**, adalah proses menentukan apakah pengguna seharusnya memiliki akses ke sumber daya tertentu yang dimintanya, misalnya pesanan atau produk ini, atau apakah mereka diizinkan membaca konten tetapi tidak menghapusnya.

## Kredensial: cara kita memberi tahu sistem siapa diri kita

Klien memberikan kredensial kepada server. Contohnya mencakup kata sandi,
kunci API, atau token akses. Kunci API atau token bearer belum tentu mengidentifikasi
orang tertentu.

Ini dilakukan dengan mengirimkannya melalui header bernama "Authorization", seperti berikut:

```http
Authorization: Bearer secret123
```

Ini menunjukkan kredensial bearer dalam contoh sederhana, bukan autentikasi HTTP Basic. Basic menggunakan bentuk header yang berbeda, `Authorization: Basic <base64(username:password)>`. Jangan pernah menyematkan rahasia jenis apa pun secara langsung dalam aplikasi sungguhan. Alur keseluruhannya bekerja seperti berikut:

Pengguna meminta data kepada klien. Klien mengirim permintaan beserta
kredensialnya ke server. Server mengembalikan data atau memberikan respons
401 jika kredensial tidak valid.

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

Lapisan autentikasi memeriksa kredensial sebelum penangan MCP dijalankan.
Latihan [Python](#-2--implement-a-middleware-for-the-server) mengonfigurasi
SDK untuk memvalidasi token dari penerbit dan mewajibkan `Admin.Write` cakupan.
Latihan ini juga memeriksa bahwa permintaan tanpa kredensial menerima tantangan 401.
Latihan [klien TypeScript](#-3--send-web-request-with-credential-via-header)
mengirim token bearer ke server pembelajaran lokal.

Contoh dasar Python memerlukan `mcp:read` sebagai gantinya; minta token dengan
cakupan yang diwajibkan oleh server yang Anda jalankan.

Server menolak kredensial yang tidak ada atau tidak valid dengan 401. Kredensial valid
yang tidak memiliki izin dapat menerima 403.

## Latihan: Terapkan autentikasi

Mari gunakan pengetahuan kita dan coba menerapkannya. Berikut rencananya:

Server

- Buat server web dan instans MCP.
- Terapkan middleware untuk server.

Klien 

- Kirim permintaan web dengan kredensial melalui header.

### -1- Buat server web dan instans MCP

> [!NOTE]
> Contoh TypeScript menggunakan SDK modular 2.4.0 dengan permintaan
> mandiri `2026-07-28` yang terautentikasi. Tidak ada handshake inisialisasi
> atau ID sesi protokol. Lihat
> [Yang Berubah di MCP: Spesifikasi 2026-07-28](../../01-CoreConcepts/mcp-2026-07-28.md).

Pada langkah pertama, kita perlu membuat instans server web dan Server MCP.

**Python**

Buat server MCP dengan antarmuka autentikasi Python SDK 2.3.0
dan jalankan aplikasi HTTP stateless-nya. Ikuti
[penyiapan contoh dasar](./code/basic/python/README.md) atau
[penyiapan solusi](./solution/python/README.md) di lingkungan terpisah.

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

Dalam kode ini kita:

- Mengonfigurasi verifier, cakupan yang diwajibkan, dan metadata sumber daya yang dilindungi.
- Mendaftarkan alat jam dan menjalankan server pada loopback dengan pemeriksaan Host dan Origin.

**TypeScript**

Di sini kita membuat instans Server MCP.

```typescript
import { createMcpHandler, McpServer } from "@modelcontextprotocol/server";
import { toNodeHandler } from "@modelcontextprotocol/node";
```

Gunakan `createMcpHandler` untuk membuat server baru untuk setiap permintaan. Lakukan autentikasi sebelum meneruskan ke `toNodeHandler`; jangan menyimpan transport sesi:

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

Handler ini melayani HTTP modern per permintaan. Handler ini tidak menginisialisasi sesi atau membuka aliran GET mandiri.

Selanjutnya, validasi kredensial yang masuk sebelum menangani permintaan MCP.

### -2- Terapkan middleware untuk server

Lapisan autentikasi memeriksa header `Authorization` sebelum permintaan
dapat mencantumkan alat, membaca sumber daya, atau memanggil fitur MCP lainnya. Python SDK
menyediakan lapisan ini; contoh TypeScript melakukan pemeriksaan token lokalnya sendiri.

**Python**

SDK menyediakan lapisan autentikasi. Saat server berjalan, periksa
permintaan yang tidak menyertakan header `Authorization` :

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

Di sini kita mengirim pesan 401 unauthorized karena klien gagal dalam autentikasi.

Kredensial tidak valid juga seharusnya mengembalikan 401 Unauthorized. Kredensial valid
tanpa izin dapat menerima 403 Forbidden. Konfigurasikan verifier SDK:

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

Implementasi `JWTVerifier` dalam solusi memvalidasi penerbit,
audiens, tanda tangan, masa berlaku, dan klaim yang diwajibkan menggunakan JWKS milik penerbit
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

Jangan menyimpan kredensial dalam kode sumber; konfigurasikan penerbit tepercaya dan
kuncinya melalui konfigurasi deployment tepercaya.

**TypeScript**

Server HTTP Node di atas memeriksa kredensial sebelum meneruskan permintaan.

Kita perlu:

- Berinteraksi dengan variabel permintaan untuk memeriksa kredensial yang diberikan di `Authorization` properti.
- Memvalidasi kredensial, lalu jika valid, membiarkan permintaan berlanjut dan membuat permintaan MCP klien melakukan tugasnya (misalnya mencantumkan alat, membaca sumber daya, atau hal lain yang terkait MCP).

Pertama, wajibkan token pembelajaran sisi server saat startup:

```typescript
const token = process.env.MCP_TOKEN;
if (!token) throw new Error("Set MCP_TOKEN before starting the server");
```

Selanjutnya, bandingkan kredensial permintaan dan tolak jika tidak ada atau tidak valid:

```typescript
const supplied = Buffer.from(req.headers.authorization ?? "");
if (supplied.length !== expected.length || !timingSafeEqual(supplied, expected)) {
  res.writeHead(401, { "WWW-Authenticate": 'Bearer realm="local-mcp-lesson"' }).end("Unauthorized");
  return;
}
```

Kredensial tidak valid menghasilkan 401. Kredensial valid dengan izin yang tidak memadai untuk suatu operasi menghasilkan 403.

Permintaan yang diterima diteruskan ke handler MCP:

```typescript
// Only authenticated requests reach this adapter.
await handler(req, res);
```

Kita telah menyiapkan server web agar menerima middleware untuk memeriksa kredensial yang diharapkan dikirimkan klien. Bagaimana dengan klien itu sendiri?

### -3- Kirim permintaan web dengan kredensial melalui header

Kita perlu memastikan klien mengirimkan kredensial melalui header. Karena kita akan menggunakan klien MCP untuk melakukannya, kita perlu mencari tahu cara kerjanya.

**Python**

Untuk klien, kita perlu meneruskan header yang berisi kredensial, seperti berikut:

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

Perhatikan cara kita mengisi `headers` properti klien HTTP seperti berikut `headers={"Authorization": f"Bearer {token}"}`. Di Python SDK 2.x, header, batas waktu, dan autentikasi dikonfigurasikan pada `httpx2.AsyncClient` yang Anda teruskan ke `streamable_http_client`.

**TypeScript**

Kita dapat menyelesaikannya dalam dua langkah:

1. Isi objek konfigurasi dengan kredensial kita.
2. Teruskan objek konfigurasi ke transport.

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

Di sini Anda dapat melihat bahwa kita perlu membuat objek `options` dan menempatkan header di bawah properti `requestInit` .

PENTING: Bagaimana cara menyempurnakannya? Implementasi saat ini memiliki beberapa masalah. Pertama, meneruskan kredensial seperti ini cukup berisiko kecuali Anda setidaknya menggunakan HTTPS. Bahkan demikian, kredensial dapat dicuri, jadi Anda memerlukan sistem yang memudahkan pencabutan token dan penambahan pemeriksaan lain, seperti dari belahan dunia mana permintaan berasal dan apakah permintaan terjadi terlalu sering (perilaku seperti bot), singkatnya, ada banyak hal yang perlu diperhatikan. 

Contoh lokal ini adalah titik awal untuk belajar, bukan rancangan autentikasi
untuk produksi. Selanjutnya, pelajari format JSON Web Token (JWT) dan
pemeriksaan tambahan yang diperlukan oleh rancangan berbasis token.

## JSON Web Token (JWT)

JWT berisi klaim dan sering kali ditandatangani agar penerima dapat memeriksa
integritasnya. JWT saja tidak mengautentikasi pemanggil atau menjamin
otorisasi yang aman:

- **Validasi sebelum digunakan.** Periksa tanda tangan, algoritme yang diizinkan, penerbit,
  audiens, masa berlaku, dan klaim lain yang diwajibkan kebijakan Anda. Mendekode token
  bukanlah validasi.
- **Batasi akses.** Periksa cakupan atau peran untuk setiap operasi. Klaim tidak
  secara otomatis menerapkan izin, dan payload yang ditandatangani belum tentu
  dienkripsi.
- **Lindungi kredensial.** Gunakan HTTPS selain pada loopback lokal, hindari berbagi
  token, dan gunakan masa berlaku singkat yang sesuai untuk aplikasi.
- **Rencanakan pencabutan.** Token mandiri tidak otomatis menyediakan
  pencabutan atau introspeksi. Keduanya memerlukan dukungan dari sistem identitas
  dan server sumber daya.

Penyedia identitas dapat menerbitkan token sebagai bagian dari alur OAuth dan OpenID Connect.
Latihan lokal ini menunjukkan mekanisme token, bukan alur OAuth yang lengkap.

## Mempelajari validasi JWT

Jadi, perubahan yang perlu kita lakukan secara garis besar adalah:

- **Pelajari cara membuat token JWT** dan menyiapkannya agar dapat dikirim dari klien ke server.
- **Validasi token JWT**, dan jika valid, berikan akses ke sumber daya kita kepada klien.
- **Penyimpanan token yang aman**. Cara kita menyimpan token ini.
- **Lindungi rute**. Kita perlu melindungi rute; dalam kasus kita, kita perlu melindungi rute dan fitur MCP tertentu.
- **Pertimbangkan pembaruan token**. Sistem identitas produksi mungkin menerbitkan dan merotasi
  token refresh; latihan lokal ini tidak menerapkan alur tersebut.

### -1- Membuat token JWT

Pertama, token JWT memiliki bagian-bagian berikut:

- **header**, algoritme yang digunakan dan jenis token.
- **payload**, klaim, seperti sub (pengguna atau entitas yang diwakili token. Dalam skenario autentikasi, ini biasanya adalah ID pengguna), exp (waktu kedaluwarsanya) role (perannya)
- **signature**, ditandatangani dengan rahasia atau kunci privat.

Untuk ini, kita perlu menyusun header, payload, lalu token yang dikodekan.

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

Dalam kode di atas, kita telah:

- Menandatangani token menggunakan RS256 dan kunci privat RSA yang dibuat.
- Menambahkan klaim penerbit, audiens, subjek, ID klien, cakupan, waktu penerbitan, dan waktu kedaluwarsa
  , lalu memverifikasi token dengan kunci publik yang sesuai.

**TypeScript**

Di sini kita memerlukan beberapa dependensi yang akan membantu menyusun token JWT.
Ikuti [panduan solusi TypeScript](./solution/typescript/README.md) untuk
penyiapan. Generatornya mengganti `.env.token` tanpa mencetak token atau
mengubah `.env`. Jangan bagikan token atau commit file tersebut.
Pada sistem POSIX, generator membatasi izin file token yang baru maupun yang sudah ada agar hanya dapat diakses pemilik
sebelum menulis. Di Windows, batasi ACL file itu sendiri;
bit mode POSIX tidak memberikan perlindungan ACL Windows.

Dependensi

```sh

npm install jsonwebtoken
npm install --save-dev @types/jsonwebtoken
```

Setelah semua itu siap, mari buat header dan payload, lalu gunakan keduanya untuk membuat token yang dikodekan.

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
Berlaku selama 1 jam
Mencakup klaim seperti sub, name, admin, iat, dan exp.

### -2- Memvalidasi token

Kita juga perlu memvalidasi token. Ini harus dilakukan di server untuk memastikan bahwa token yang dikirim klien benar-benar valid. Ada banyak pemeriksaan yang perlu dilakukan, mulai dari memvalidasi strukturnya hingga masa berlakunya. Anda juga dianjurkan menambahkan pemeriksaan lain, misalnya untuk memastikan pengguna terdaftar di sistem Anda dan hal lainnya.

Untuk memvalidasi token, kita perlu mendekodenya agar dapat membacanya, lalu mulai memeriksa validitasnya:

**Python**

```python
# After defining demonstrate() from the JWT lab:
claims = demonstrate()
print(claims)
```

Fungsi `demonstrate` memverifikasi tanda tangan menggunakan kunci publik dan
memeriksa klaim yang dikonfigurasikan. Kegagalan validasi akan memunculkan pengecualian.

**TypeScript**

Di sini kita perlu memanggil `jwt.verify` untuk mendapatkan versi token yang telah didekode agar dapat dianalisis lebih lanjut. Jika pemanggilan ini gagal, berarti struktur token salah atau token sudah tidak valid. 

```typescript
const claims = verifyToken(token);
if (!claims) throw new Error("Invalid or expired token");
```

CATATAN: seperti yang disebutkan sebelumnya, kita harus melakukan pemeriksaan tambahan untuk memastikan token ini merujuk pada pengguna di sistem kita dan memastikan pengguna memiliki hak yang diklaimnya.

Selanjutnya, mari kita bahas kontrol akses berbasis peran, yang juga dikenal sebagai RBAC.

## Menambahkan kontrol akses berbasis peran

Gagasannya adalah kita ingin menyatakan bahwa peran yang berbeda memiliki izin yang berbeda. Sebagai contoh, kita menganggap admin dapat melakukan apa saja, pengguna biasa dapat membaca/dan menulis, sedangkan tamu hanya dapat membaca. Berikut beberapa tingkat izin yang mungkin:

- Admin.Write 
- User.Read
- Guest.Read

Peran dan cakupan OAuth tidaklah sama: sistem identitas mungkin memetakan peran ke
cakupan, tetapi contoh berikut memeriksa cakupan dan bukan menerapkan pemetaan tersebut.
Pemeriksaan yang berlaku untuk seluruh endpoint diterapkan pada setiap permintaan; otorisasi yang lebih terperinci
juga harus diterapkan untuk setiap operasi.

**Python**

Konfigurasi verifier [sebelumnya](#-2--implement-a-middleware-for-the-server)
menggunakan `required_scopes=["Admin.Write"]` untuk seluruh endpoint. Ubah pengaturan
ini untuk mewajibkan cakupan yang berbeda. Ini bukan pemeriksaan izin per alat.

Jalankan server secara lokal dengan validasi Host dan Origin:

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

Handler HTTP Node ini memeriksa token sebelum meneruskan setiap permintaan.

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

Handler menggunakan `verifyToken`, lalu memeriksa
daftar `User.Read` cakupan. Aplikasi nyata memerlukan identitas tepercaya
serta aturan otorisasi yang sesuai untuk setiap operasi.

Klien mengirim JWT yang dibuatnya ke handler lokal:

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

Selanjutnya, periksa otorisasi untuk alat MCP tertentu.

### -3- Tambahkan RBAC ke MCP

Otorisasi mungkin juga perlu berbeda untuk setiap alat, sumber daya, atau prompt. Contoh ini
memeriksa cakupan token, bukan peran secara langsung. Sistem berbasis peran juga
memerlukan pemetaan tepercaya dari peran ke izin. SDK Python menyediakan
token akses yang telah diverifikasi di handler alat:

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

Handler TypeScript di atas memeriksa `User.Read` untuk seluruh endpoint; handler tersebut
tidak menerapkan otorisasi per alat. Tambahkan pemeriksaan khusus permintaan sebelum
melakukan operasi istimewa apa pun, alih-alih hanya mengandalkan
pemeriksaan endpoint tersebut.

### Kesimpulan

Coba terapkan pemeriksaan autentikasi dan cakupan dalam tugas-tugas berikut.

## Tugas 1: Buat server dan klien MCP menggunakan kredensial bearer

Di sini Anda akan menerapkan hal yang telah dipelajari tentang pengiriman kredensial melalui header.

## Solusi 1

[Solusi 1](./code/README.md)

## Tugas 2: Tingkatkan solusi dari Tugas 1 agar menggunakan JWT

Gunakan solusi pertama, tetapi kali ini mari kita tingkatkan. 

Ganti kredensial bearer lokal tetap dengan latihan JWT.

## Solusi 2

[Solusi 2](./solution/README.md)

## Tantangan

Tambahkan pemeriksaan cakupan per alat seperti yang ada di "Tambahkan RBAC ke MCP". Untuk kontrol akses
berbasis peran, tentukan dan terapkan juga pemetaan tepercaya dari peran ke izin.

## Ringkasan

Pelajaran ini memperkenalkan autentikasi, otorisasi, JSON Web Token ((JWT),),
dan kontrol akses berbasis peran ((RBAC)). Contoh lokal ini adalah alat bantu pembelajaran,
bukan pengganti kontrol identitas dan otorisasi untuk lingkungan produksi.

Kita telah membangun landasan yang kuat dengan JWT kustom, tetapi seiring skala kita bertambah, kita beralih ke model identitas berbasis standar. Mengadopsi IdP seperti Entra atau Keycloak memungkinkan kita menyerahkan penerbitan, validasi, dan pengelolaan siklus hidup token kepada platform tepercaya—sehingga kita dapat berfokus pada logika aplikasi dan pengalaman pengguna.

Untuk itu, tersedia bab yang lebih [lanjut tentang Entra](../../05-AdvancedTopics/mcp-security-entra/README.md)

## Uji pemahaman Anda

1. Apa perbedaan antara autentikasi dan otorisasi?
2. Apakah memiliki token berarti pemanggil boleh menjalankan setiap alat?

Autentikasi menetapkan siapa pemanggilnya. Otorisasi menentukan apa yang
boleh dilakukan pemanggil tersebut. Periksa otorisasi untuk setiap alat; token saja tidak
memberikan akses ke semua operasi.

## Selanjutnya

- Berikutnya: [OAuth untuk MCP](../../05-AdvancedTopics/mcp-oauth2-demo/README.md),
  diikuti oleh [keamanan Microsoft Entra](../../05-AdvancedTopics/mcp-security-entra/README.md).
- Opsional: [Siapkan host MCP lainnya](../12-mcp-hosts/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan layanan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Meskipun kami berupaya untuk mencapai akurasi, harap diketahui bahwa terjemahan otomatis mungkin mengandung kesalahan atau ketidakakuratan. Dokumen asli dalam bahasa aslinya harus dianggap sebagai sumber yang sah. Untuk informasi penting, disarankan menggunakan terjemahan profesional oleh manusia. Kami tidak bertanggung jawab atas kesalahpahaman atau penafsiran yang keliru yang timbul dari penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->