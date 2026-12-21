# Kartu migrasi Python

> Pelajaran ini menargetkan [spesifikasi MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Gunakan kartu ini untuk memindahkan server dan klien MCP Python dari SDK 1.x
(2025-11-25 dan sebelumnya) ke MCP Python SDK 2.3.0 (2026-07-28). Python adalah
jalur lab yang dapat dijalankan. Setiap cuplikan dan jejak di sini dijalankan dengan `mcp==2.3.0`
pada Python 3.13. Panduan resminya adalah
[Migrasi ke v2](https://py.sdk.modelcontextprotocol.io/migration/).

## Server: `FastMCP` menjadi `MCPServer`

Bagian panduan
[FastMCP berganti nama menjadi MCPServer](https://py.sdk.modelcontextprotocol.io/migration/#fastmcp-renamed-to-mcpserver)
menjelaskan penggantian nama. Paket `mcp.server.fastmcp` tidak lagi tersedia di
2.3.0.

```python
# Before: SDK 1.x
from mcp.server.fastmcp import FastMCP

server = FastMCP("modern-weather")
```

```python
# After: SDK 2.3.0 (solution/python/modern_peer.py)
from mcp.server import MCPServer

server = MCPServer("modern-weather", version="2.0.0")
```

Di dalam sebuah alat, `ctx.fastmcp` sekarang menjadi `ctx.mcp_server`. Fungsi Anda `@server.tool()`
tidak berubah selain itu. Pada stdio, `server.run()` menjawab
`server/discover` dan untuk setiap permintaan `_meta` untuk 2026-07-28, dan tetap menerima
sebuah `initialize` jabat tangan dari klien lama. Itulah sebabnya satu proses dapat
menghasilkan kedua jejak sebelum dan sesudah di bawah.

## Klien: pelapisan eksplisit menjadi `Client(target)`

Di 1.x, Anda membangun sendiri tiga lapisan: transport, sesi, dan sebuah
`initialize` jabat tangan. Pelapisan itu tetap berjalan di 2.3.0, dan tetap menggunakan protokol
2025-11-25. Begitulah cara lab menangkap jejak sebelum perubahan (`capture_before` di
`probe_client.py`).

```python
# Before: explicit transport, session, and handshake
from mcp import ClientSession, StdioServerParameters, stdio_client

params = StdioServerParameters(command="python", args=["modern_peer.py"])
async with stdio_client(params) as (read, write):
    async with ClientSession(read, write) as session:
        init = await session.initialize()  # always 2025-11-25 here
        result = await session.call_tool("get_forecast", {"city": "Seattle"})
```

Di 2.3.0, `Client` menangani ketiga lapisan dan memilih protokol dengan `mode`
([Klien secara default menggunakan mode='auto'](https://py.sdk.modelcontextprotocol.io/migration/#client-defaults-to-modeauto)):

```python
# After: one object, and you choose how it negotiates
from mcp import Client, StdioServerParameters

params = StdioServerParameters(command="python", args=["modern_peer.py"])
async with Client(params) as client:  # mode="auto"
    result = await client.call_tool("get_forecast", {"city": "Seattle"})
    print(client.protocol_version, result.structured_content)
```

| `mode` | Yang pertama kali dikirim melalui jaringan | Dengan `modern_peer.py` |
| --- | --- | --- |
| `"auto"` (bawaan) | `server/discover`. Untuk jawaban lama, beralih kembali ke `initialize`. | `2026-07-28` |
| `"2026-07-28"` | Tidak ada. Klien menggunakan versi tersebut tanpa melakukan probe. | `2026-07-28` |
| `"legacy"` | `initialize`, byte demi byte seperti 1.x. | `2025-11-25` |

Kolom ketiga adalah hasil cetak `client.protocol_version` dari menjalankan
cuplikan dengan setiap mode. Bidang `mode` dan docstring-nya ada di
`mcp/client/client.py` L335-342, dan `Client.__aenter__` (L452-475) bercabang
berdasarkan itu: `"legacy"` memanggil `initialize`, `"auto"` memanggil `negotiate_auto`, dan
pin memanggil `adopt` tanpa probe (L467).

### Dua nilai bawaan yang perlu diketahui sebelum Anda mengandalkannya

- **`mode="auto"` melakukan fallback pada hampir semua kesalahan.** `negotiate_auto`
  (`mcp/client/_probe.py` L52-114) memanggil `initialize()` untuk setiap kesalahan JSON-RPC
  kecuali -32022 tanpa versi yang cocok (L71-81). Melalui HTTP,
  transport mengubah 401 biasa menjadi kesalahan JSON-RPC, jadi token yang hilang
  menurunkan versi koneksi. Tes
  `test_sdk_auto_mode_downgrades_on_a_bare_401` mencatatnya. Nilai lab
  `negotiate()` lebih ketat: kesalahan izin atau HTTP 401/403 tidak pernah memilih
  era.
- **Versi yang dipatok `mode` tidak mengirim probe.** Dengan server lama yang tidak memeriksa
  untuk `initialize`, permintaan pertama adalah permintaan `tools/call`Anda yang sebenarnya, dan server lama
  menjalankannya. SDK menolak balasannya setelah itu, karena hasilnya tidak memiliki
  versi `resultType`. Tes
  `test_sdk_pinned_mode_skips_the_probe_so_the_trace_guard_catches_it` menunjukkan bahwa
  pemanggilan sudah berjalan sebelum klien menyadarinya. Jika efek samping penting, lakukan probe terlebih dahulu
  dengan `negotiate()` di lab ini, atau gunakan `mode="auto"` dengan penanganan autentikasi Anda sendiri
  .

Batas waktu probe di `mode="auto"` adalah `DISCOVER_TIMEOUT_SECONDS = 10.0`
(`mcp/client/session.py` L68). Batas waktu ini bukan `Client` argumen, jadi lab
`negotiate()` menggunakan `probe_timeout` sebagai gantinya, dan tes menggunakan 0,5 detik.

## Jejak yang direkam

Berikut `get_forecast` pemanggilan yang sama dengan `modern_peer.py`yang sama, dari
jejak yang di-commit. Baris dipangkas dengan `…`.

**Sebelum** (`traces/before-2025-11-25.jsonl`): jabat tangan, lalu permintaan biasa.

```json
{"seq": 1, "dir": "client->server", "message": {"jsonrpc": "2.0", "id": 1, "method": "initialize", "params": {"protocolVersion": "2025-11-25", "capabilities": {}, "clientInfo": {"name": "migration-lab", "version": "1.0.0"}}}}
{"seq": 2, "dir": "server->client", "message": {"jsonrpc": "2.0", "id": 1, "result": {"capabilities": {…}, "protocolVersion": "2025-11-25", "serverInfo": {"name": "modern-weather", "version": "2.0.0"}}}}
{"seq": 3, "dir": "client->server", "message": {"jsonrpc": "2.0", "method": "notifications/initialized"}}
{"seq": 7, "dir": "client->server", "message": {"jsonrpc": "2.0", "id": 3, "method": "tools/call", "params": {"name": "get_forecast", "arguments": {"city": "Seattle"}}}}
{"seq": 8, "dir": "server->client", "message": {"jsonrpc": "2.0", "id": 3, "result": {"content": […], "isError": false, "structuredContent": {"city": "Seattle", "temperature_c": 21.5, "conditions": "sunny"}}}}
```

**Sesudah** (`traces/after-2026-07-28.jsonl`): satu probe, lalu setiap permintaan
membawa versinya sendiri `_meta`, dan setiap hasil memiliki `resultType`.

```json
{"seq": 2, "dir": "client->server", "message": {"jsonrpc": "2.0", "id": 1, "method": "server/discover", "params": {"_meta": {"io.modelcontextprotocol/protocolVersion": "2026-07-28", "io.modelcontextprotocol/clientInfo": {"name": "migration-lab", "version": "1.0.0"}, "io.modelcontextprotocol/clientCapabilities": {}}}}}
{"seq": 3, "dir": "server->client", "message": {"jsonrpc": "2.0", "id": 1, "result": {"cacheScope": "private", "capabilities": {…}, "resultType": "complete", "supportedVersions": ["2026-07-28"], "ttlMs": 0, "_meta": {"io.modelcontextprotocol/serverInfo": {"name": "modern-weather", "version": "2.0.0"}}}}}
{"seq": 7, "dir": "client->server", "message": {"jsonrpc": "2.0", "id": 3, "method": "tools/call", "params": {"name": "get_forecast", "arguments": {"city": "Seattle"}, "_meta": {"io.modelcontextprotocol/protocolVersion": "2026-07-28", …}}}}
{"seq": 8, "dir": "server->client", "message": {"jsonrpc": "2.0", "id": 3, "result": {"content": […], "isError": false, "resultType": "complete", "structuredContent": {"city": "Seattle", "temperature_c": 21.5, "conditions": "sunny"}, "_meta": {…}}}}
```

Impor yang berganti nama tidak menunjukkan semua ini. Jejaknya menunjukkan: tidak ada `initialize`, tidak ada
`notifications/initialized`, dan ada versi pada setiap permintaan. `prove_revision()`
di `probe_client.py` membaca jejak dan mengembalikan `legacy 2025-11-25` untuk
berkas pertama dan `modern 2026-07-28` untuk berkas kedua.
`test_committed_traces_prove_old_and_new` memeriksa hal itu, dan
`test_fresh_captures_match_the_committed_traces` gagal jika rekaman baru
berbeda dari berkas yang di-commit.

## Pemeriksaan SDK 2.3 `x-mcp-header` saat Anda mendaftarkan alat

Halaman tools 2026-07-28 menyatakan `x-mcp-header` "HANYA BOLEH diterapkan pada
parameter dengan tipe primitif (integer, string, boolean). Parameter dengan
tipe number tidak diizinkan"
([Definisi alat](https://modelcontextprotocol.io/specification/2026-07-28/server/tools)).
Mulai 2.3.0, SDK memberlakukan hal itu saat Anda mendaftarkan alat, bukan saat klien
memanggilnya. Catatan rilis
[catatan rilis 2.3.0](https://github.com/modelcontextprotocol/python-sdk/releases/tag/v2.3.0)
menyebutkan `@mcp.tool()`, `add_tool`, dan `Tool.from_function` menaikkan
`InvalidSignature` (PR #3620). Dalam SDK yang terpasang, pemanggilan raise ada di
`mcp/server/mcpserver/tools/base.py` L109, dan aturannya ada di
`mcp/shared/inbound.py` L191-232.

```python
from typing import Annotated

from pydantic import Field

@server.tool()  # raises InvalidSignature: ... invalid x-mcp-header annotation ...
def by_number(region: Annotated[float, Field(json_schema_extra={"x-mcp-header": "Region"})]) -> str:
    return str(region)
```

`test_x_mcp_header_is_validated_at_registration` membuktikannya: parameter `float`
memunculkan kesalahan di dekorator, sedangkan anotasi yang sama pada parameter `str`
berhasil didaftarkan. Jika server 1.x memiliki anotasi header pada parameter `float`,
`str | None`, list, atau enum, sekarang akan gagal saat impor. Untuk header opsional, catatan rilis memberikan
contoh
`Annotated[str | None, WithJsonSchema({"type": "string", "x-mcp-header": "Region"})] = None`.

## Penggantian nama lain yang akan Anda temui

Dalam [panduan migrasi](https://py.sdk.modelcontextprotocol.io/migration/):

- `McpError` sekarang menjadi `MCPError`
  ([McpError berganti nama](https://py.sdk.modelcontextprotocol.io/migration/#mcperror-renamed-to-mcperror)).
- `streamablehttp_client` telah dihapus. Gunakan `streamable_http_client`, atau berikan string URL ke
  sebagai gantinya `Client`
  ([streamablehttp_client telah dihapus](https://py.sdk.modelcontextprotocol.io/migration/#streamablehttp_client-removed)).
- `httpx` dan `httpx-sse` diganti dengan `httpx2`
  ([pertukaran httpx2](https://py.sdk.modelcontextprotocol.io/migration/#httpx-and-httpx-sse-replaced-by-httpx2)).
- Jika alur kerja stdio Anda mengandalkan sampling, elicitation, atau roots yang dimulai oleh server,
  panduan menyatakan untuk meneruskan `mode="legacy"`. Koneksi 2026-07-28
  menolaknya dengan `NoBackChannelError`.

## Jalankan transkrip bersama

Pelajaran inti stateless [pelajaran inti stateless](../../17-stateless-core/README.md) memiliki satu
[transkrip di jaringan](../../../../../03-GettingStarted/17-stateless-core/wire-transcript.json) yang harus diputar ulang oleh server setiap
bahasa. Dari
`03-GettingStarted\17-stateless-core\solution\python`:

```powershell
python -m pip install -r requirements.txt
python -W error ..\..\test_transcript.py -- python -W error server.py
```

Harapkan `Ran 1 test` dan `OK`. Hasil tersebut diamati untuk kartu ini.

Lalu jalankan rangkaian tes lab ini dari
`03-GettingStarted\20-migrate-legacy-peer\solution\python` (lihat
[README](../solution/python/README.md)):

```powershell
python -W error -m unittest -v test_migration
```

Harapkan `Ran 20 tests` dan `OK`.

Kembali ke [ikhtisar pelajaran](../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan layanan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Meskipun kami berupaya untuk mencapai akurasi, harap diketahui bahwa terjemahan otomatis mungkin mengandung kesalahan atau ketidakakuratan. Dokumen asli dalam bahasa aslinya harus dianggap sebagai sumber yang sah. Untuk informasi penting, disarankan menggunakan terjemahan profesional oleh manusia. Kami tidak bertanggung jawab atas kesalahpahaman atau penafsiran yang keliru yang timbul dari penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->