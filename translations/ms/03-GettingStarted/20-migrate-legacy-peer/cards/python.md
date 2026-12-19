# Kad migrasi Python

> Pelajaran ini menyasarkan [spesifikasi MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Gunakan kad ini untuk memindahkan pelayan dan klien MCP Python daripada SDK 1.x
(dan sebelumnya) kepada MCP Python SDK 2.3.0 (2026-07-28). Python ialah
aliran yang boleh dijalankan dalam makmal. Setiap coretan dan jejak di sini dijalankan dengan `mcp==2.3.0`
pada Python 3.13. Panduan rasmi ialah
[Berhijrah ke v2](https://py.sdk.modelcontextprotocol.io/migration/).

## Pelayan: `FastMCP` menjadi `MCPServer`

Bahagian
[FastMCP dinamakan semula kepada MCPServer](https://py.sdk.modelcontextprotocol.io/migration/#fastmcp-renamed-to-mcpserver)
dalam panduan tersebut menerangkan penamaan semula itu. Pakej `mcp.server.fastmcp` tidak lagi wujud dalam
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

Di dalam alat, `ctx.fastmcp` kini ialah `ctx.mcp_server`. Fungsi anda selain itu tidak berubah. Pada stdio, `@server.tool()`
menjawab `server.run()` dan setiap permintaan
`server/discover` bagi 2026-07-28, dan ia masih menerima `_meta` sebuah
jabat tangan daripada klien lama. Sebab itulah satu proses boleh `initialize` menghasilkan kedua-dua jejak sebelum dan selepas di bawah.
Klien: pelapisan eksplisit menjadi

## Dalam 1.x, anda membina sendiri tiga lapisan: pengangkutan, sesi dan `Client(target)`

jabat tangan. Pelapisan itu masih berfungsi pada 2.3.0, dan masih menggunakan protokol
`initialize` 2025-11-25. Begitulah cara makmal merakam jejak sebelum
dalam (`capture_before` Dalam 2.3.0,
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

mengurus ketiga-tiga lapisan dan memilih protokol menggunakan `Client` Klien lalai kepada mod='auto' `mode`
([Klien lalai kepada mod='auto'](https://py.sdk.modelcontextprotocol.io/migration/#client-defaults-to-modeauto)):

```python
# After: one object, and you choose how it negotiates
from mcp import Client, StdioServerParameters

params = StdioServerParameters(command="python", args=["modern_peer.py"])
async with Client(params) as client:  # mode="auto"
    result = await client.call_tool("get_forecast", {"city": "Seattle"})
    print(client.protocol_version, result.structured_content)
```

| `mode` | Perkara pertama yang dihantar melalui rangkaian | Berbanding `modern_peer.py` |
| --- | --- | --- |
| `"auto"` (lalai) | `server/discover`. Jika menerima jawapan legasi, ia kembali kepada `initialize`. | `2026-07-28` |
| `"2026-07-28"` | Tiada apa-apa. Klien menerima pakai versi itu tanpa pemeriksaan. | `2026-07-28` |
| `"legacy"` | `initialize`, tepat bait demi bait seperti 1.x. | `2025-11-25` |

Lajur ketiga ialah `client.protocol_version` yang dicetak daripada menjalankan
coretan dengan setiap mod. Medan `mode` dan rentetan dokumentasinya terdapat pada
`mcp/client/client.py` L335-342, dan `Client.__aenter__` (L452-475) menggunakan cabang tersebut:
memanggil `"legacy"` memanggil `initialize`, `"auto"` , dan `negotiate_auto`panggilan pin
panggilan pin `adopt` tanpa pemeriksaan (L467).

### Dua nilai lalai yang perlu diketahui sebelum anda bergantung padanya

- **`mode="auto"` kembali kepada nilai asal untuk hampir sebarang ralat.** `negotiate_auto`
  (`mcp/client/_probe.py` L52-114) memanggil `initialize()` untuk setiap ralat JSON-RPC
  kecuali -32022 tanpa versi yang saling disokong (L71-81). Melalui HTTP,
  pengangkutan menukar 401 biasa menjadi ralat JSON-RPC, jadi token yang tiada
  menurunkan taraf sambungan. Ujian
  `test_sdk_auto_mode_downgrades_on_a_bare_401` merekodkannya. Makmal ini
  `negotiate()` lebih ketat: ralat kebenaran atau HTTP 401/403 tidak pernah memilih
  era.
- **Yang dipinkan `mode` tidak menghantar pemeriksaan.** Berhadapan pelayan lama yang tidak menyemak
  untuk `initialize`, permintaan pertama ialah permintaan sebenar anda `tools/call`, dan pelayan lama
  melaksanakannya. SDK menolak balasan itu selepas itu kerana hasilnya tiada
  yang `resultType`. Ujian
  `test_sdk_pinned_mode_skips_the_probe_so_the_trace_guard_catches_it` menunjukkan
  panggilan itu telah dijalankan sebelum klien menyedarinya. Jika kesan sampingan penting, lakukan pemeriksaan dahulu
  dengan `negotiate()` dalam makmal ini, atau gunakan `mode="auto"` bersama pengendalian pengesahan anda sendiri
  .

Tamat masa pemeriksaan dalam `mode="auto"` ialah `DISCOVER_TIMEOUT_SECONDS = 10.0`
(`mcp/client/session.py` L68). Ia bukan `Client` argumen, jadi makmal ini
`negotiate()` sebaliknya mengambil `probe_timeout` dan ujian menetapkan 0.5 saat.

## Jejak yang dirakam

Berikut ialah panggilan `get_forecast` yang sama terhadap `modern_peer.py`, daripada
jejak yang dikomitkan. Baris dipendekkan dengan `…`.

**Sebelum** (`traces/before-2025-11-25.jsonl`): jabat tangan, kemudian permintaan biasa.

```json
{"seq": 1, "dir": "client->server", "message": {"jsonrpc": "2.0", "id": 1, "method": "initialize", "params": {"protocolVersion": "2025-11-25", "capabilities": {}, "clientInfo": {"name": "migration-lab", "version": "1.0.0"}}}}
{"seq": 2, "dir": "server->client", "message": {"jsonrpc": "2.0", "id": 1, "result": {"capabilities": {…}, "protocolVersion": "2025-11-25", "serverInfo": {"name": "modern-weather", "version": "2.0.0"}}}}
{"seq": 3, "dir": "client->server", "message": {"jsonrpc": "2.0", "method": "notifications/initialized"}}
{"seq": 7, "dir": "client->server", "message": {"jsonrpc": "2.0", "id": 3, "method": "tools/call", "params": {"name": "get_forecast", "arguments": {"city": "Seattle"}}}}
{"seq": 8, "dir": "server->client", "message": {"jsonrpc": "2.0", "id": 3, "result": {"content": […], "isError": false, "structuredContent": {"city": "Seattle", "temperature_c": 21.5, "conditions": "sunny"}}}}
```

**Selepas** (`traces/after-2026-07-28.jsonl`): satu pemeriksaan, kemudian setiap permintaan
membawa `_meta`sendiri, dan setiap hasil mempunyai `resultType`.

```json
{"seq": 2, "dir": "client->server", "message": {"jsonrpc": "2.0", "id": 1, "method": "server/discover", "params": {"_meta": {"io.modelcontextprotocol/protocolVersion": "2026-07-28", "io.modelcontextprotocol/clientInfo": {"name": "migration-lab", "version": "1.0.0"}, "io.modelcontextprotocol/clientCapabilities": {}}}}}
{"seq": 3, "dir": "server->client", "message": {"jsonrpc": "2.0", "id": 1, "result": {"cacheScope": "private", "capabilities": {…}, "resultType": "complete", "supportedVersions": ["2026-07-28"], "ttlMs": 0, "_meta": {"io.modelcontextprotocol/serverInfo": {"name": "modern-weather", "version": "2.0.0"}}}}}
{"seq": 7, "dir": "client->server", "message": {"jsonrpc": "2.0", "id": 3, "method": "tools/call", "params": {"name": "get_forecast", "arguments": {"city": "Seattle"}, "_meta": {"io.modelcontextprotocol/protocolVersion": "2026-07-28", …}}}}
{"seq": 8, "dir": "server->client", "message": {"jsonrpc": "2.0", "id": 3, "result": {"content": […], "isError": false, "resultType": "complete", "structuredContent": {"city": "Seattle", "temperature_c": 21.5, "conditions": "sunny"}, "_meta": {…}}}}
```

Import yang dinamakan semula tidak menunjukkan semua ini. Jejak ini menunjukkan: tiada `initialize`, tiada
`notifications/initialized`, dan versi pada setiap permintaan. `prove_revision()`
dalam `probe_client.py` membaca jejak dan mengembalikan `legacy 2025-11-25` untuk
fail pertama dan `modern 2026-07-28` untuk fail kedua.
`test_committed_traces_prove_old_and_new` menyemak perkara itu, dan
`test_fresh_captures_match_the_committed_traces` gagal jika rakaman baharu
berbeza daripada fail yang dikomitkan.

## Semakan SDK 2.3 `x-mcp-header` apabila anda mendaftarkan alat

Halaman alat 2026-07-28 menyatakan `x-mcp-header` "MESTI hanya digunakan pada
parameter yang mempunyai jenis primitif (integer, string, boolean). Parameter dengan
jenis number tidak dibenarkan"
([Takrifan alat](https://modelcontextprotocol.io/specification/2026-07-28/server/tools)).
Mulai 2.3.0, SDK menguatkuasakan perkara itu apabila anda mendaftarkan alat, bukan apabila klien
memanggilnya. Nota keluaran
[2.3.0](https://github.com/modelcontextprotocol/python-sdk/releases/tag/v2.3.0)
menyatakan `@mcp.tool()`, `add_tool`, dan `Tool.from_function` menimbulkan
`InvalidSignature` (PR #3620). Dalam SDK yang dipasang, ralat itu timbul pada
`mcp/server/mcpserver/tools/base.py` L109, dan peraturannya terdapat dalam
`mcp/shared/inbound.py` L191-232.

```python
from typing import Annotated

from pydantic import Field

@server.tool()  # raises InvalidSignature: ... invalid x-mcp-header annotation ...
def by_number(region: Annotated[float, Field(json_schema_extra={"x-mcp-header": "Region"})]) -> str:
    return str(region)
```

`test_x_mcp_header_is_validated_at_registration` membuktikannya: parameter `float`
menimbulkan ralat pada penghias, manakala anotasi yang sama pada parameter `str`
didaftarkan. Jika pelayan 1.x mempunyai anotasi pengepala pada parameter `float`,
`str | None`, senarai atau enum, ia kini gagal pada masa import. Untuk pengepala pilihan, nota keluaran memberikan
Untuk pengepala pilihan, nota keluaran memberikan
`Annotated[str | None, WithJsonSchema({"type": "string", "x-mcp-header": "Region"})] = None`.

## Penamaan semula lain yang akan anda temui

Daripada [panduan migrasi](https://py.sdk.modelcontextprotocol.io/migration/):

- `McpError` kini ialah `MCPError`
  ([McpError dinamakan semula](https://py.sdk.modelcontextprotocol.io/migration/#mcperror-renamed-to-mcperror)).
- `streamablehttp_client` telah dibuang. Gunakan `streamable_http_client`, atau hantarkan rentetan URL kepada
  rentetan URL kepada `Client`
  ([streamablehttp_client telah dibuang](https://py.sdk.modelcontextprotocol.io/migration/#streamablehttp_client-removed)).
- `httpx` dan `httpx-sse` digantikan dengan `httpx2`
  ([pertukaran httpx2](https://py.sdk.modelcontextprotocol.io/migration/#httpx-and-httpx-sse-replaced-by-httpx2)).
- Jika aliran kerja stdio anda bergantung pada pensampelan, elisitasi atau
  akar yang dimulakan pelayan, panduan menyatakan supaya menghantar `mode="legacy"`. Sambungan 2026-07-28
  menolaknya dengan `NoBackChannelError`.

## Jalankan transkrip yang dikongsi

Pelajaran teras tanpa keadaan [pelajaran teras tanpa keadaan](../../17-stateless-core/README.md) mempunyai satu
[transkrip wayar](../../../../../03-GettingStarted/17-stateless-core/wire-transcript.json) yang mesti dimainkan semula oleh pelayan setiap
bahasa. Daripada
`03-GettingStarted\17-stateless-core\solution\python`:

```powershell
python -m pip install -r requirements.txt
python -W error ..\..\test_transcript.py -- python -W error server.py
```

Jangkakan `Ran 1 test` dan `OK`. Hasil itu diperhatikan untuk kad ini.

Kemudian jalankan suite makmal ini dari
`03-GettingStarted\20-migrate-legacy-peer\solution\python` (untuk melihat
[README](../solution/python/README.md)):

```powershell
python -W error -m unittest -v test_migration
```

Jangkakan `Ran 20 tests` dan `OK`.

Kembali ke [gambaran keseluruhan pelajaran](../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan perkhidmatan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Walaupun kami berusaha untuk ketepatan, sila ambil maklum bahawa terjemahan automatik mungkin mengandungi kesilapan atau ketidaktepatan. Dokumen asal dalam bahasa asalnya harus dianggap sebagai sumber yang sahih. Untuk maklumat penting, terjemahan oleh manusia profesional adalah disyorkan. Kami tidak bertanggungjawab terhadap sebarang salah faham atau salah tafsir yang timbul daripada penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->