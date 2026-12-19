# Migrasikan rakan setara November dan buktikan protokol yang dijalankan

> Pelajaran ini menyasarkan [spesifikasi MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Menaik taraf SDK tidak memberitahu anda protokol yang digunakan oleh sambungan anda.
Klien yang dibina untuk 2026-07-28 masih boleh berkomunikasi dengan pelayan lama menggunakan 2025-11-25,
dan tiada apa-apa yang gagal. Dalam makmal ini, anda menyiasat rakan setara lama dan baharu, kembali
kepada semakan November hanya apabila anda membenarkannya, dan merekodkan jejak wayar
yang membuktikan semakan yang dijalankan.

Anggap seperti panggilan telefon yang anda mulakan dengan bertanya, “Adakah anda bertutur dalam
dialek baharu?” Jika mereka menjawab ya, teruskan. Jika mereka berkata, “Ya, tetapi hanya
versi ini,” pilih salah satu daripadanya dan kekalkan dialek baharu. Jika mereka
keliru atau tidak menjawab, tukar kepada dialek lama, tetapi hanya jika anda
dibenarkan. Dan jika mereka berkata, “Anda tidak dibenarkan menelefon nombor ini,”
jangan tukar dialek. Dapatkan kebenaran terlebih dahulu.

## Objektif pembelajaran

- Bandingkan sambungan 2025-11-25 dengan sambungan 2026-07-28 pada wayar.
- Siasat menggunakan `server/discover` dan kendalikan setiap hasil yang ditakrifkan oleh spesifikasi.
- Jadikan klien yang memerlukan 2026-07-28 gagal dengan jelas dan bukannya menurunkan versi.
- Jauhkan ralat kebenaran daripada logik sandaran anda.
- Laporkan ciri yang tidak disokong secara berbeza daripada ciri yang gagal.
- Cari perbezaan migrasi untuk Python, TypeScript, C#, Java dan Rust, kemudian
  semak setiap satunya berdasarkan satu transkrip wayar yang dikongsi.

## Prasyarat

Selesaikan [permintaan tanpa keadaan dan pemegang eksplisit](../17-stateless-core/README.md)
dahulu. Ia memperkenalkan `server/discover`, `_meta`, serta
transkrip wayar yang digunakan semula oleh makmal ini.

| Bahasa | Persekitaran masa jalan | SDK yang dipinkan | Arahan |
| --- | --- | --- | --- |
| Python | Python 3.13.17 | `mcp==2.3.0` | [Penyelesaian Python](solution/python/README.md) |
| TypeScript | Node.js 26.14.0 | `@modelcontextprotocol/client` 2.4.0 | [Penyelesaian TypeScript](solution/typescript/README.md) |
| C# | .NET SDK 10.0.404 | `ModelContextProtocol` 2.4.1 | [Penyelesaian# C](solution/csharp/README.md) |
| Rust | Rust 1.100.1 | `rmcp` 3.12.1 | [Penyelesaian Rust](solution/rust/README.md) |
| Java | Temurin JDK 25.0.5.1+2, Maven 3.9.11 | `io.modelcontextprotocol.sdk:mcp` 2.2.0 | [Penyelesaian Java](solution/java/README.md) |

Makmal ini berfungsi di luar talian. Setiap rakan setara ialah proses setempat, dan tiada sumber awan atau
kelayakan diperlukan. Python ialah laluan utama, dan rakan setara Python yang dibekukan
dalam [`solution/python`](../../../../03-GettingStarted/20-migrate-legacy-peer/solution/python) menyediakan perkhidmatan untuk semua bahasa. Penyelesaian TypeScript,
C#, Rust dan Java menggunakan rakan setara yang sama dengan SDK masing-masing dan
merekodkan jejak sendiri. Java SDK 2.2.0 tiada sandaran automatik, jadi penyelesaian Java
menjadikan penurunan versi sebagai pilihan eksplisit. Setiap bahasa juga mempunyai
[kad migrasi](#language-deltas). Go hanyalah nota rujukan.

## Perubahan antara semakan

Log perubahan [2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28/changelog)
menghapuskan `initialize` salaman dan sesi (SEP-2575, SEP-2567). Baris-baris ini menunjukkan perubahan yang dapat dilihat pada wayar:
perubahan yang dapat dilihat pada wayar:

| | 2025-11-25 (sebelum) | 2026-07-28 (selepas) |
| --- | --- | --- |
| Pembukaan | `initialize`, kemudian `notifications/initialized` | Siasatan `server/discover` pilihan |
| Lokasi versi | Dalam salaman, sekali bagi setiap sambungan | Dalam `_meta` pada setiap permintaan |
| Identiti pelayan | `serverInfo` dalam `initialize` hasil | `io.modelcontextprotocol/serverInfo` dalam hasil `_meta` |
| Keadaan | Satu sesi bagi setiap sambungan (`Mcp-Session-Id` pada HTTP) | Tiada; setiap permintaan berdiri sendiri ([kitar hayat](https://modelcontextprotocol.io/specification/2026-07-28/basic/lifecycle)) |
| Hasil | Objek hasil biasa | Mengandungi `resultType`, seperti `"complete"` (SEP-2322); hasil senarai juga mengandungi `ttlMs` dan `cacheScope` (SEP-2549) |
| Ketidakpadanan versi | Pelayan memilih versi dalam balasannya | `-32022` `UnsupportedProtocolVersionError` dengan `data.supported` ([pengversian](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning)) |

Dalam Python, perubahan pada pelayan adalah kecil. `MCPServer` menggantikan `FastMCP`, dan
proses yang sama masih menerima salaman klien lama. Itulah sebabnya satu pelayan yang sama,
[`modern_peer.py`](../../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/modern_peer.py), menghasilkan kedua-dua jejak sebelum
dan selepas di bawah:

```python
from mcp.server import MCPServer

server = MCPServer("modern-weather", version="2.0.0")
```

Perubahan klien ialah tempat penurunan versi tersembunyi. Lapisan yang dibina sendiri masih menggunakan
2025-11-25 pada SDK 2.3.0. `Client` menyiasat secara lalai:

```python
# Before: always 2025-11-25, even on SDK 2.3.0
async with stdio_client(params) as (read, write):
    async with ClientSession(read, write) as session:
        await session.initialize()

# After: probes server/discover first (mode="auto")
async with Client(params) as client:
    print(client.protocol_version)  # 2026-07-28 against modern_peer.py
```

Kad [Python](cards/python.md) mengandungi versi sebelum dan selepas yang lengkap, bersama jadual mod dan jejak yang dirakam.
jadual mod dan jejak yang dirakam.

## Baca wayar: sebelum, selepas dan sandaran

Ini ialah transkrip beranotasi makmal. Ia dibina daripada tiga jejak yang dikomitkan
dalam [`solution/python/traces`](../../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/traces). Setiap `→` atau `←`
baris ialah satu mesej JSON-RPC yang dipadatkan, dengan `…` apabila medan dipangkas.
`→` ialah daripada klien kepada pelayan dan `←` ialah daripada pelayan kepada klien.

```text
# BEFORE: 2025-11-25 (before-2025-11-25.jsonl)
# [1] A handshake opens the connection. The version appears once, in params.
→ {"jsonrpc":"2.0","id":1,"method":"initialize","params":{"protocolVersion":"2025-11-25","capabilities":{},"clientInfo":{"name":"migration-lab","version":"1.0.0"}}}
# [2] The server fixes the version for the whole connection.
← {"jsonrpc":"2.0","id":1,"result":{"capabilities":{…},"protocolVersion":"2025-11-25","serverInfo":{"name":"modern-weather","version":"2.0.0"}}}
# [3] The client confirms. The connection is now the session.
→ {"jsonrpc":"2.0","method":"notifications/initialized"}
# [4] Later requests carry no version, so this line alone can't prove the era.
→ {"jsonrpc":"2.0","id":3,"method":"tools/call","params":{"name":"get_forecast","arguments":{"city":"Seattle"}}}
# [5] No resultType.
← {"jsonrpc":"2.0","id":3,"result":{"content":[…],"isError":false,"structuredContent":{"city":"Seattle","temperature_c":21.5,"conditions":"sunny"}}}

# AFTER: 2026-07-28 (after-2026-07-28.jsonl), same server, Client(mode="auto")
# [6] No handshake. The probe carries its own _meta.
→ {"jsonrpc":"2.0","id":1,"method":"server/discover","params":{"_meta":{"io.modelcontextprotocol/protocolVersion":"2026-07-28","io.modelcontextprotocol/clientInfo":{…},"io.modelcontextprotocol/clientCapabilities":{}}}}
# [7] A DiscoverResult: supportedVersions, cache hints, and serverInfo in _meta.
← {"jsonrpc":"2.0","id":1,"result":{"cacheScope":"private","capabilities":{…},"resultType":"complete","supportedVersions":["2026-07-28"],"ttlMs":0,"_meta":{"io.modelcontextprotocol/serverInfo":{…}}}}
# [8] Every request repeats the version, so every line is evidence.
→ {"jsonrpc":"2.0","id":3,"method":"tools/call","params":{"name":"get_forecast","arguments":{"city":"Seattle"},"_meta":{"io.modelcontextprotocol/protocolVersion":"2026-07-28",…}}}
# [9] The same structuredContent, now with resultType.
← {"jsonrpc":"2.0","id":3,"result":{"content":[…],"isError":false,"resultType":"complete","structuredContent":{"city":"Seattle","temperature_c":21.5,"conditions":"sunny"},"_meta":{…}}}

# FALLBACK: a frozen 2025-11-25 peer, legacy allowed (fallback-legacy-peer.jsonl)
# [10] The same probe goes out.
→ {"jsonrpc":"2.0","id":1,"method":"server/discover","params":{"_meta":{"io.modelcontextprotocol/protocolVersion":"2026-07-28",…}}}
# [11] The old server doesn't know the method.
← {"jsonrpc":"2.0","id":1,"error":{"code":-32601,"message":"Method not found"}}
# [12] The recorder writes why it fell back, then the handshake runs.
{"event":"fallback","reason":"server/discover failed with -32601 (Method not found)"}
→ {"jsonrpc":"2.0","id":2,"method":"initialize","params":{"protocolVersion":"2025-11-25",…}}
```

Fail jejak juga mengandungi `event` rekod seperti `probe` dan `negotiated`.
Itu ialah nota klien, bukannya mesej wayar. `prove_revision()` mengabaikannya
dan menentukan era berdasarkan mesej sahaja.

> [!TIP]
> Transkrip ini untuk dibaca. Transkrip yang disemak mesin ialah
> [`wire-transcript.json`](../../../../03-GettingStarted/17-stateless-core/wire-transcript.json) dalam
> pelajaran teras tanpa keadaan. [`test_transcript.py`](../../../../03-GettingStarted/17-stateless-core/test_transcript.py)
> mengulang mainnya terhadap pelayan mana-mana bahasa, seperti yang ditunjukkan dalam
> [Semak setiap bahasa berdasarkan satu transkrip](#check-every-language-against-one-transcript).

## Tentukan masa untuk kembali kepada versi lama

Peraturan [keserasian ke belakang stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)
menyatakan bahawa klien yang menyokong kedua-dua era **SEPATUTNYA** menyiasat menggunakan `server/discover`
sebelum sebarang permintaan lain. Hasilnya menentukan era:

```mermaid
flowchart TD
    P["Send server/discover with _meta version 2026-07-28"] --> Q{"What came back?"}
    Q -->|DiscoverResult with a mutual version| M["Modern: use 2026-07-28"]
    Q -->|"-32022 with a supported list"| R{"Mutual modern version?"}
    R -->|Yes, first attempt| P
    R -->|No| N["Fail: no mutual version"]
    Q -->|"-32020 or -32021"| E["Fail: the modern peer refused"]
    Q -->|Permission error, HTTP 401 or 403| A["Fail: fix credentials, never downgrade"]
    Q -->|Any other error, a non-discover result, or stdio silence| L{"Legacy allowed?"}
    L -->|Yes| I["initialize at 2025-11-25"]
    L -->|No| D["Fail loudly: DowngradeRefusedError"]
    M --> T["Trace proves the revision"]
    I --> T
```

Sandaran **TIDAK BOLEH** bergantung pada satu kod ralat tertentu, kerana pelayan legasi menjawab permintaan sebelum-
yang tidak diketahui dengan ralat “ditakrifkan oleh pelaksanaan`initialize` lazimnya
ralat (atau `-32601` atau `-32602`) langsung tiada balasan”
([stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)).

### Hasil stdio

| Hasil siasatan | Keputusan spesifikasi | SDK 2.3.0 `negotiate()` | dalam makmal ini `mode="auto"` | Ujian |
| --- | --- | --- | --- | --- |
| (a) `DiscoverResult` | Moden. Pilih versi daripada `supportedVersions`. | Moden | Moden | `test_discover_success_runs_modern` |
| (b) `-32022` dengan versi yang sepadan | Moden. Gunakan versi yang disenaraikan; jangan kembali kepada versi lama. | Cuba semula sekali pada versi itu | Cuba semula sekali | `test_unsupported_version_error_retries_without_fallback` |
| `-32022`, tiada versi sepadan | Moden. Jangan kembali kepada versi lama. | `NoMutualVersionError` | Menimbulkan ralat jika `supported` hanya menyenaraikan versi moden; jika tidak, kembali kepada versi lama | `test_no_mutual_version_never_falls_back` |
| `-32020` atau `-32021` | Ralat moden yang dikenal pasti menandakan pelayan moden | `ModernPeerError` | Kembali kepada versi lama | `test_other_modern_errors_never_fall_back` |
| (c) `-32601`, `-32602`, ralat lain atau hasil yang bukan `DiscoverResult` | Legasi. Kembali kepada versi lama. | Kembali kepada versi lama hanya jika dibenarkan | Kembali kepada versi lama | `test_unrecognized_legacy_replies_fall_back_when_allowed` |
| (d) Tiada balasan dalam tempoh tamat masa | Legasi. Kembali kepada versi lama. | Kembali kepada versi lama hanya jika dibenarkan; tamat masa boleh disuntik | Kembali kepada versi lama selepas 10 saat | `test_silent_peer_times_out_then_falls_back_when_allowed` |
| Ralat kebenaran (`-32010`, kod yang ditakrifkan oleh pelaksanaan dan digunakan oleh makmal ini) | Mengikut teks sebenar, “sebarang ralat lain”, maka dianggap legasi | `PermissionDeniedError`; tidak pernah kembali kepada versi lama | Kembali kepada versi lama | `test_permission_error_on_the_probe_never_falls_back` |

Lajur SDK bersumberkan `negotiate_auto` dalam
`mcp/client/_probe.py` (L52-114). SDK mencuba semula apabila terdapat `-32022` (L72-77)
yang sepadan dan menghantar `initialize` untuk setiap ralat JSON-RPC yang lain (L80-81). Tamat masa siasatannya
ialah `DISCOVER_TIMEOUT_SECONDS = 10.0` (`mcp/client/session.py` L68).

Baris kebenaran ialah satu penyimpangan yang disengajakan oleh makmal ini daripada teks sebenar
spesifikasi. Halaman
[pengversian](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#backward-compatibility-with-initialization-based-versions)
menyatakan bahawa apa-apa selain ralat moden yang dikenal pasti “menandakan pelayan legasi”
. Makmal ini menganggap ralat kebenaran bukan bukti bagi mana-mana era dan
akan berhenti. Klien sentiasa boleh berbuat demikian: klien yang hanya menerima versi moden tetap gagal di sini
dan `initialize` yang dihantar tanpa kebenaran tidak menyelesaikan masalah
kebenaran itu.

### Hasil Streamable HTTP

Pada HTTP, klien yang menyokong kedua-dua era **BOLEH** mencuba permintaan moden dahulu. Pada
`400 Bad Request`, ia **SEPATUTNYA** memeriksa isi kandungan: ralat moden yang dikenal pasti
bermakna permintaan perlu dicuba semula atau dibetulkan, manakala isi kandungan kosong atau tidak dikenal pasti bermakna
kembali kepada versi lama
([Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#backward-compatibility)).

| Respons | Makmal ini | Ujian |
| --- | --- | --- |
| 400 dengan isi kandungan kosong | Calon legasi. Kembali kepada versi lama hanya jika dibenarkan. | `test_http_empty_400_falls_back_only_when_allowed` |
| 401 atau 403 | `PermissionDeniedError`, walaupun versi legasi dibenarkan | `test_http_401_and_403_never_trigger_downgrade` |
| 5xx, 405, 3xx atau tamat masa | `PeerUnavailableError`. Gangguan bukan bukti era. | Diliputi oleh kod dasar; tiada rakan setara beku |

Peraturan HTTP berkaitan dengan `400` isi kandungan. Kod `401` atau `403` berasal daripada
[kebenaran](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization),
, bukannya pengversian, jadi makmal ini tidak pernah menganggapnya sebagai petunjuk era. Dasar siasatan SDK TypeScript
membuat keputusan yang sama. SDK 2.3.0 `mode="auto"` tidak berbuat demikian: melalui HTTP,
401 biasa menjadi ralat JSON-RPC lalu klien menurunkan versi.
`test_sdk_auto_mode_downgrades_on_a_bare_401` merekodkan tingkah laku itu supaya anda
dapat melihat sebab makmal ini membalutnya.

> [!IMPORTANT]
> Penurunan versi akibat token yang tiada menyembunyikan masalah sebenar. Klien
> bersambung pada 2025-11-25, kemudian gagal kemudian, atau berfungsi dengan ciri yang lebih sedikit, dan
> tiada sesiapa menyemak kelayakan. Timbulkan ralat kebenaran sebelum mempertimbangkan
> era.

## Jadikan penurunan versi senyap sebagai kegagalan

Matriks keserasian spesifikasi menyatakan bahawa klien moden sahaja yang berhubung dengan pelayan legasi
akan gagal, dan klien **SEPATUTNYA** menyiasat terlebih dahulu supaya ia gagal
secara deterministik dan “memaparkan ralat yang boleh diambil tindakan kepada pengguna”
([pengversian](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#backward-compatibility-with-initialization-based-versions)).
Makmal ini menguatkuasakannya dalam dua cara:

1. **Semasa sambungan.** `negotiate(allow_legacy=False)` menimbulkan ralat
   `DowngradeRefusedError` apabila siasatan menunjukkan legasi.
2. **Daripada jejak.** `require_modern(records)` menimbulkan ralat `SilentDowngradeError`
   melainkan wayar menunjukkan `server/discover` yang berjaya dan setiap
   permintaan berikutnya membawa `2026-07-28` dalam `_meta`. Gunakannya sebagai pengawal CI.

`test_client_requiring_modern_fails_loudly_on_old_peer` meliputi kedua-duanya.
`test_sdk_pinned_mode_skips_the_probe_so_the_trace_guard_catches_it` menunjukkan
sebab pengawal kedua penting: `Client(mode="2026-07-28")` tidak menghantar siasatan, maka
rakan setara lama menjalankan `tools/call` sebelum SDK menolak balasan itu. Jejak
menunjukkan panggilan itu dijalankan, dan `require_modern` menandakannya.

## Tidak disokong bukan bermaksud gagal

Apabila rakan setara tidak mengiklankan keupayaan, atau tidak menyenaraikan alat,
melaporkan `unsupported` dan tidak menghantar apa-apa. Satu `failed` hasil bermaksud permintaan
telah dihantar dan berlaku masalah: ralat JSON-RPC, `isError`, atau hasil yang
melanggar `outputSchema`alat. Kedua-duanya memerlukan pembaikan yang berbeza. Tidak disokong
bermakna anda memilih laluan lain. Gagal bermakna anda menyiasatnya.

Spesifikasi [tools](https://modelcontextprotocol.io/specification/2026-07-28/server/tools)
menyatakan bahawa pelayan **MESTI** memulangkan hasil berstruktur yang mematuhi skema output
dan klien **SEPATUTNYA** mengesahkannya. SDK 2.3.0 mengesahkannya pada
`call_tool` (`ClientSession.validate_tool_result`, `mcp/client/session.py`
L1118) dan menimbulkan ralat "Invalid structured content returned by tool" (L1154). Makmal
melaporkannya sebagai `failed`, dalam kedua-dua era.

| Kes | Hasil | Ujian |
| --- | --- | --- |
| `structuredContent` sepadan `outputSchema` | `ok` | `test_structured_content_matches_the_output_schema` |
| `structuredContent` melanggar `outputSchema` | `failed` | `test_structured_content_that_breaks_the_schema_is_rejected` |
| Rakan lama tanpa keupayaan resources | `unsupported` | `test_unsupported_feature_is_reported_not_failed` |

## Perbezaan bahasa

Setiap SDK masih menetapkan 2025-11-25 sebagai nilai lalai di suatu tempat, jadi peningkatan sahaja boleh
menyebabkan anda kekal pada revisi lama. Jadual ini menunjukkan perkara yang perlu diubah. Setiap kad mengandungi
butiran dan baris sumber.

| Bahasa | Sebelum (gaya 2025-11-25) | Selepas (2026-07-28) | Perangkap penurunan taraf | Sumber | Kad |
| --- | --- | --- | --- | --- | --- |
| Python | `FastMCP`; `stdio_client` + `ClientSession` + `initialize()` | `MCPServer`; `Client(target)` dengan `mode="auto"` atau `mode="2026-07-28"` | Melalui HTTP, `mode="auto"` kembali kepada versi terdahulu apabila menerima 401 tanpa kandungan; penetapan versi tidak menghantar prob | [Berhijrah ke v2](https://py.sdk.modelcontextprotocol.io/migration/) | [Python](cards/python.md) |
| TypeScript | `@modelcontextprotocol/sdk` 1.x; `server.connect(new StdioServerTransport())`; `client.connect(transport)` | Klien, pelayan dan teras 2.4.0 serta `@modelcontextprotocol/node` 2.1.2; `serveStdio()` atau `createMcpHandler()` dengan `toNodeHandler()`; `versionNegotiation: { mode: 'auto' }` | Nilai lalai `connect()` masih menggunakan jabat tangan 2025 | [Sokongan 2026-07-28](https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/docs/migration/support-2026-07-28.md) | [TypeScript](cards/typescript.md) |
| C# | HTTP berkeadaan; `ProtocolVersion` kekal pada revisi terdahulu | `ProtocolVersion = "2026-07-28"` pada pilihan pelayan dan klien; `WithHttpTransport(o => o.Stateless = true)` | Klien tanpa penetapan versi kembali kepada versi terdahulu selepas 5 saat `DiscoverProbeTimeout`, yang mungkin terlepas ketika permulaan sejuk | [Keluaran v2.0.0](https://github.com/modelcontextprotocol/csharp-sdk/releases/tag/v2.0.0) | [C#](cards/csharp.md) |
| Java | `io.modelcontextprotocol.server` dan `.client`, termasuk pelayan tanpa keadaan legasi | `io.modelcontextprotocol.modern.server.McpServer` dan `.modern.client.McpClient`; Spring AI `protocol=MODERN` | Tanpa keadaan legasi bukan 2026-07-28; Spring AI kekal legasi tanpa tetapan tersebut | [Keluaran v2.2.0](https://github.com/modelcontextprotocol/java-sdk/releases/tag/v2.2.0) | [Java](cards/java.md) |
| Rust | `ServiceExt::serve`; `with_stateful_mode` | `serve_with_lifecycle` dengan `ClientLifecycleMode::Discover` atau `Auto`; `with_legacy_session_mode(false)` | `serve()` masih berjalan `initialize` | [Keluaran rmcp-v3.0.0](https://github.com/modelcontextprotocol/rust-sdk/releases/tag/rmcp-v3.0.0) | [Rust](cards/rust.md) |

Go dan Ruby bukan laluan dalam kursus ini. Nota rujukan
[Go dan Ruby](cards/reference-go-ruby.md) merangkumi
`StreamableHTTPOptions.Stateless` dan bas langganan Ruby 1.13.0.

> [!NOTE]
> Baris perbezaan diambil daripada nota keluaran bertanda dan sumber setiap SDK. Transkrip
> yang dikongsi di bawah dijalankan dalam setiap bahasa pada 2026-12-04. Setiap kad
> menyatakan petikan lain yang dijalankan oleh pengarangnya.

### Semak setiap bahasa menggunakan satu transkrip

Pelayan teras tanpa keadaan bagi setiap bahasa memainkan semula transkrip sembilan langkah yang sama
[`wire-transcript.json`](../../../../03-GettingStarted/17-stateless-core/wire-transcript.json) dengan
[`test_transcript.py`](../../../../03-GettingStarted/17-stateless-core/test_transcript.py). Jalankan setiap satunya dari
`03-GettingStarted/17-stateless-core/solution/<language>`:

| Bahasa | Folder | Bina | Ujian transkrip | Jalankan di sini |
| --- | --- | --- | --- | --- |
| Python | `python` | `python -m pip install -r requirements.txt` | `python -W error ..\..\test_transcript.py -- python -W error server.py` | Ya: `Ran 1 test`, `OK` |
| TypeScript | `typescript` | `npm ci` kemudian `npm run build` | `python -W error ..\..\test_transcript.py -- node build\server.js` | Ya, dengan penyelesaian sementara stdio (lihat di bawah) |
| C# | `dotnet` | `dotnet restore` kemudian `dotnet build --no-restore` | `python -W error ..\..\test_transcript.py -- dotnet bin\Debug\net10.0\Stateless.dll` | Ya: `Ran 1 test`, `OK` |
| Java | `java` | `mvn -B -ntp clean verify` | `python -W error ..\..\test_transcript.py -- java -jar target\server.jar` | Ya: `Ran 1 test`, `OK` |
| Rust | `rust` | `cargo build --locked` | `python -W error ..\..\test_transcript.py -- target\debug\server` | Ya: `Ran 1 test`, `OK` |

Perintah menggunakan laluan Windows. Pada macOS atau Linux, gunakan garis miring ke hadapan.
Larian CI sampel menjalankan transkrip yang sama untuk kelima-lima bahasa.

Transkrip menemui satu perbezaan SDK. SDK TypeScript 2.4.0 `serveStdio`
berhenti menyemak versi protokol selepas permintaan moden pertama, jadi versi yang tidak disokong
sampai ke pelayan dan bukannya memulangkan `-32022`. Penyelesaian
TypeScript menambah semakan berlabel bagi setiap permintaan. Kad
[TypeScript](cards/typescript.md#known-issue-sdk-240-stdio-checks-the-version-only-while-opening)
menerangkannya.

Matriks keupayaan [keupayaan](capability-matrix.md) menyenaraikan bagi setiap ciri dan
bahasa, ujian yang membuktikannya, kes yang dijangka tidak disokong, serta sebab sesuatu sel ditandakan sebagai
TIDAK DISAHKAN.

Pemerhatian jauh [bertarikh](remote-observations/README.md) menunjukkan
sebab perbezaan ini penting: pada 5 Disember, Microsoft Learn menolak penemuan moden, manakala sambungan legasi yang dipilih secara berasingan merundingkan 2025-06-18.
Rakaman itu tidak mengubah sasaran Julai kursus ini. Makmal biasa kekal luar talian.
Perbezaan ini tidak mengubah sasaran Julai kursus ini. Makmal biasa kekal luar talian.

## Peringkat dan tools menjawab soalan yang berbeza

- **Peringkat SDK.** Dalam [senarai SDK](https://modelcontextprotocol.io/docs/sdk),
  Rust dan Ruby ialah Tahap 1 manakala Java ialah Tahap 2. Tahap tidak menjamin sokongan
  sambungan: halaman [peringkat SDK](https://modelcontextprotocol.io/community/sdk-tiers)
  menyatakan bahawa sambungan seperti Tasks "tidak diwajibkan untuk mana-mana peringkat."
- **Tiga semakan, tiga soalan.** Pemulihan pakej menjawab "Adakah versi yang dipinkan
  dapat diselesaikan?" Kejayaan [Inspector 2.18.0](https://github.com/modelcontextprotocol/inspector/releases/tag/2.18.0)
  menjawab "Adakah pelayan ini memberikan respons kepada klien ini?" Senario
  [pematuhan huluan](https://github.com/modelcontextprotocol/conformance)
  yang lulus menjawab "Adakah pelayan berkelakuan seperti yang dijangkakan oleh senario ini?"
  Conformance v0.1.16 diterbitkan pada 2026-03-27, sebelum
  revisi 2026-07-28, jadi pastikan senario merangkumi revisi yang anda sasarkan. Tiada satu pun daripada
  ketiga-tiganya memberitahu anda revisi yang digunakan oleh sambungan tertentu. Jejak
  yang memberitahu.

## Jalankan makmal

Dari [`solution/python`](solution/python/README.md), pasang SDK yang dipinkan
dan cuba rakan moden, kemudian rakan legasi:

```powershell
python -m pip install -r requirements.txt
python -W error probe_client.py --peer modern
python -W error probe_client.py --peer legacy
python -W error probe_client.py --peer legacy --allow-legacy
```

Output yang dijangka:

```text
Negotiated: modern 2026-07-28 (server/discover returned a DiscoverResult)
get_forecast: ok - structured content matched the output schema {'city': 'Seattle', 'temperature_c': 21.5, 'conditions': 'sunny'}
resources/list: ok - 0 resources
Trace proves: modern 2026-07-28 (server/discover succeeded and every later request carried 2026-07-28)

DowngradeRefusedError: server/discover failed with -32601 (Method not found). The peer may be a 2025-11-25 server, but this client requires 2026-07-28 and won't fall back to initialize.
Trace proves: unproven (requests were answered, but no handshake or discovery succeeded)

Negotiated: legacy 2025-11-25 (server/discover failed with -32601 (Method not found))
get_forecast: ok - structured content matched the output schema {'city': 'Seattle', 'temperature_c': 21.5, 'conditions': 'sunny'}
resources/list: unsupported - the peer doesn't advertise the resources capability
Trace proves: legacy 2025-11-25 (initialize negotiated 2025-11-25)
```

Perintah kedua keluar dengan kod 1, seperti yang disengajakan. Penyelesaian
[Python](solution/python/README.md) menyenaraikan rakan lain: satu yang senyap,
satu yang menghasilkan data rosak, dan satu yang menolak dengan ralat kebenaran.

## Sahkan

Dari `solution/python`, jalankan:

```powershell
python -W error -m unittest -v test_migration
```

Jangkakan `Ran 25 tests` dan `OK`. Suite ini tidak memerlukan rangkaian, dan ujian
yang menunggu rakan senyap akan lulus selepas tamat masa 0.5 saat dan bukannya menunggu. Suite ini
juga menyemak bahawa:

- Jejak sebelum, selepas dan kembali kepada versi terdahulu yang dikomit membuktikan 2025-11-25,
  2026-07-28 dan pengembalian yang disengajakan kepada versi terdahulu, serta rakaman baharu sepadan dengannya
  (`test_committed_traces_prove_old_and_new`,
  `test_fresh_captures_match_the_committed_traces`).
- SDK 2.3.0 menolak `x-mcp-header` anotasi pada `float` parameter apabila
  anda mendaftarkan alat (`test_x_mcp_header_is_validated_at_registration`).
  Spesifikasi [tools](https://modelcontextprotocol.io/specification/2026-07-28/server/tools)
  membenarkan anotasi hanya pada parameter integer, rentetan dan boolean.

Fail README penyelesaian [Python](solution/python/README.md#verify) memadankan kesemua 25
ujian dengan perkara yang dibuktikannya.

## Asal usul sumber

- Spesifikasi 2026-07-28:
  [keserasian ke belakang stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility),
  [keserasian ke belakang Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#backward-compatibility),
  [pengversian](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning),
  [kitar hayat](https://modelcontextprotocol.io/specification/2026-07-28/basic/lifecycle),
  [`server/discover`](https://modelcontextprotocol.io/specification/2026-07-28/server/discover),
  [tools](https://modelcontextprotocol.io/specification/2026-07-28/server/tools),
  serta [log perubahan](https://modelcontextprotocol.io/specification/2026-07-28/changelog).
- `modelcontextprotocol/python-sdk@v2.3.0`: `src/mcp/client/client.py`,
  `src/mcp/client/_probe.py`, `src/mcp/client/session.py`, dan
  `src/mcp/server/mcpserver/tools/base.py`. Nota keluaran
  [v2.3.0](https://github.com/modelcontextprotocol/python-sdk/releases/tag/v2.3.0)
  menerangkan pengesahan semasa pendaftaran `x-mcp-header` pengesahan (#3620).
- Sumber TypeScript, C#, Java, Rust, Go dan Ruby disenaraikan dalam setiap
  [kad](#language-deltas).
- Rakan beku dalam `solution/python` hanya menggunakan pustaka standard untuk
  bait wayar mereka, jadi peningkatan SDK tidak dapat mengubah perkara yang dihantarnya.

Kembali ke [laluan pembelajaran modul](../README.md#your-learning-path).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan perkhidmatan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Walaupun kami berusaha untuk ketepatan, sila ambil maklum bahawa terjemahan automatik mungkin mengandungi kesilapan atau ketidaktepatan. Dokumen asal dalam bahasa asalnya harus dianggap sebagai sumber yang sahih. Untuk maklumat penting, terjemahan oleh manusia profesional adalah disyorkan. Kami tidak bertanggungjawab terhadap sebarang salah faham atau salah tafsir yang timbul daripada penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->