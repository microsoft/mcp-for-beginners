# Migrasikan rekan November dan buktikan protokol yang dijalankan

> Pelajaran ini menargetkan [spesifikasi MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Memutakhirkan SDK tidak memberi tahu protokol yang digunakan koneksi Anda. Sebuah
klien yang dibuat untuk 2026-07-28 masih bisa berkomunikasi dengan
server lama menggunakan 2025-11-25, dan tidak terjadi kegagalan. Di lab ini, Anda menyelidiki rekan lama dan baru, beralih kembali
ke revisi November hanya jika Anda mengizinkannya, dan merekam jejak wire
yang membuktikan revisi yang dijalankan.

Bayangkan ini seperti panggilan telepon yang Anda awali dengan bertanya, "Apakah Anda berbicara
dialek baru?" Jika mereka menjawab dengan dialek itu, Anda lanjutkan. Jika mereka berkata, "Ya, tetapi hanya
versi-versi ini," Anda memilih salah satunya dan tetap menggunakan dialek baru. Jika mereka
bingung atau tidak menjawab, Anda beralih ke dialek lama, tetapi hanya jika Anda
diizinkan. Dan jika mereka berkata, "Anda tidak diizinkan menelepon nomor ini," Anda
tidak beralih dialek. Anda meminta izin terlebih dahulu.

## Tujuan pembelajaran

- Bandingkan koneksi 2025-11-25 dengan koneksi 2026-07-28 pada wire.
- Selidiki dengan `server/discover` dan tangani setiap hasil yang ditetapkan spesifikasi.
- Buat klien yang mensyaratkan 2026-07-28 gagal dengan jelas, alih-alih menurunkan versi.
- Jangan masukkan kesalahan izin ke dalam logika fallback Anda.
- Laporkan fitur yang tidak didukung secara berbeda dari fitur yang gagal.
- Temukan perbedaan migrasi untuk Python, TypeScript, C#, Java, dan Rust, lalu
  periksa masing-masing terhadap satu transkrip wire bersama.

## Prasyarat

Selesaikan [permintaan stateless dan handle eksplisit](../17-stateless-core/README.md)
terlebih dahulu. Materi itu memperkenalkan `server/discover`, per permintaan `_meta`, serta transkrip wire bersama
yang digunakan kembali oleh lab ini.

| Bahasa | Runtime | SDK yang dipatok versinya | Petunjuk |
| --- | --- | --- | --- |
| Python | Python 3.13.17 | `mcp==2.3.0` | [solusi Python](solution/python/README.md) |
| TypeScript | Node.js 26.14.0 | `@modelcontextprotocol/client` 2.4.0 | [solusi TypeScript](solution/typescript/README.md) |
| C# | .NET SDK 10.0.404 | `ModelContextProtocol` 2.4.1 | [C# solusi](solution/csharp/README.md) |
| Rust | Rust 1.100.1 | `rmcp` 3.12.1 | [solusi Rust](solution/rust/README.md) |
| Java | Temurin JDK 25.0.5.1+2, Maven 3.9.11 | `io.modelcontextprotocol.sdk:mcp` 2.2.0 | [solusi Java](solution/java/README.md) |

Lab ini berjalan offline. Setiap rekan adalah proses lokal, dan tidak diperlukan sumber daya cloud atau
kredensial. Jalur utama menggunakan Python, dan rekan Python yang dibekukan
di [`solution/python`](../../../../03-GettingStarted/20-migrate-legacy-peer/solution/python) melayani semua bahasa. Solusi TypeScript,
C#, Rust, dan Java mengendalikan rekan yang sama dengan SDK masing-masing dan
merekam jejaknya sendiri. Java SDK 2.2.0 tidak memiliki fallback otomatis, jadi solusi Java
menjadikan penurunan versi sebagai pilihan eksplisit. Setiap bahasa juga dilengkapi
[kartu migrasi](#language-deltas). Go hanya berupa catatan referensi.

## Perubahan antara kedua revisi

Catatan perubahan [2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28/changelog)
menghapus `initialize` handshake dan sesi (SEP-2575, SEP-2567). Baris-baris ini menunjukkan perubahan yang terlihat pada wire:
baris-baris ini menunjukkan perubahan yang terlihat pada wire:

| | 2025-11-25 (sebelum) | 2026-07-28 (sesudah) |
| --- | --- | --- |
| Pembukaan | `initialize`, lalu `notifications/initialized` | Opsional `server/discover` penyelidikan |
| Lokasi versi | Dalam handshake, sekali per koneksi | Dalam `_meta` pada setiap permintaan |
| Identitas server | `serverInfo` di dalam `initialize` hasil | `io.modelcontextprotocol/serverInfo` di dalam hasil `_meta` |
| Status | Satu sesi per koneksi (`Mcp-Session-Id` pada HTTP) | Tidak ada; setiap permintaan berdiri sendiri ([siklus hidup](https://modelcontextprotocol.io/specification/2026-07-28/basic/lifecycle)) |
| Hasil | Objek hasil biasa | Menyertakan `resultType`, seperti `"complete"` (SEP-2322); hasil daftar juga menyertakan `ttlMs` dan `cacheScope` (SEP-2549) |
| Ketidakcocokan versi | Server memilih versi dalam balasannya | `-32022` `UnsupportedProtocolVersionError` dengan `data.supported` ([pembuatan versi](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning)) |

Di Python, perubahan server berukuran kecil. `MCPServer` menggantikan `FastMCP`, dan
proses yang sama tetap menerima handshake dari klien lama. Karena itu, satu server yang sama
[`modern_peer.py`](../../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/modern_peer.py), menghasilkan jejak sebelum
dan sesudah di bawah ini:

```python
from mcp.server import MCPServer

server = MCPServer("modern-weather", version="2.0.0")
```

Perubahan pada klien adalah tempat penurunan versi tersembunyi. Lapisan yang dibuat manual tetap menggunakan
2025-11-25 pada SDK 2.3.0. `Client` secara default melakukan penyelidikan:

```python
# Before: always 2025-11-25, even on SDK 2.3.0
async with stdio_client(params) as (read, write):
    async with ClientSession(read, write) as session:
        await session.initialize()

# After: probes server/discover first (mode="auto")
async with Client(params) as client:
    print(client.protocol_version)  # 2026-07-28 against modern_peer.py
```

Kartu [Python](cards/python.md) memuat versi sebelum dan sesudah secara lengkap, beserta tabel
mode dan jejak yang direkam.

## Baca wire: sebelum, sesudah, dan fallback

Inilah transkrip beranotasi lab. Transkrip ini dibuat dari tiga jejak yang di-commit
di [`solution/python/traces`](../../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/traces). Setiap `→` atau `←`
baris adalah satu pesan JSON-RPC yang dipadatkan, dengan `…` untuk bidang yang dipangkas.
`→` adalah dari klien ke server dan `←` adalah dari server ke klien.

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

Berkas jejak juga memuat `event` catatan seperti `probe` dan `negotiated`.
Itu adalah catatan klien, bukan pesan wire. `prove_revision()` mengabaikan
catatan tersebut dan menentukan eranya hanya dari pesan-pesan.

> [!TIP]
> Transkrip ini untuk dibaca. Transkrip yang diperiksa mesin ada
> [`wire-transcript.json`](../../../../03-GettingStarted/17-stateless-core/wire-transcript.json) di dalam
> pelajaran inti stateless. [`test_transcript.py`](../../../../03-GettingStarted/17-stateless-core/test_transcript.py)
> memutarnya terhadap server bahasa apa pun, seperti yang ditunjukkan dalam
> [Periksa setiap bahasa terhadap satu transkrip](#check-every-language-against-one-transcript).

## Tentukan kapan harus melakukan fallback

Aturan [kompatibilitas mundur stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)
menyatakan klien yang mendukung kedua era **SEBAIKNYA** melakukan penyelidikan dengan `server/discover`
sebelum permintaan lainnya. Hasilnya menentukan era:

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

Fallback **TIDAK BOLEH** didasarkan pada satu kode kesalahan tertentu, karena server lama menjawab permintaan pra-
yang tidak dikenal dengan kesalahan "ditentukan oleh implementasi`initialize` yang umumnya berupa
kesalahan (atau `-32601` atau tidak sama sekali" `-32602`) stdio
([stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)).

### hasil

| Hasil penyelidikan | Ketetapan spesifikasi | SDK `negotiate()` | 2.3.0 di lab ini `mode="auto"` | Pengujian |
| --- | --- | --- | --- | --- |
| (a) `DiscoverResult` | Modern. Pilih versi dari `supportedVersions`. | Modern | Modern | `test_discover_success_runs_modern` |
| (b) `-32022` dengan versi yang sama-sama didukung | Modern. Gunakan versi yang tercantum; jangan lakukan fallback. | Mencoba ulang sekali pada versi tersebut | Mencoba ulang sekali | `test_unsupported_version_error_retries_without_fallback` |
| `-32022`, tanpa versi yang sama-sama didukung | Modern. Jangan lakukan fallback. | `NoMutualVersionError` | Menimbulkan kesalahan jika `supported` hanya mencantumkan versi modern; jika tidak, lakukan fallback | `test_no_mutual_version_never_falls_back` |
| `-32020` atau `-32021` | Kesalahan modern yang dikenali menunjukkan server modern | `ModernPeerError` | Melakukan fallback | `test_other_modern_errors_never_fall_back` |
| (c) `-32601`, `-32602`, kesalahan lain, atau hasil yang bukan `DiscoverResult` | Lama. Lakukan fallback. | Hanya melakukan fallback jika diizinkan | Melakukan fallback | `test_unrecognized_legacy_replies_fall_back_when_allowed` |
| (d) Tidak ada balasan dalam batas waktu | Lama. Lakukan fallback. | Hanya melakukan fallback jika diizinkan; batas waktunya dapat ditentukan | Melakukan fallback setelah 10 detik | `test_silent_peer_times_out_then_falls_back_when_allowed` |
| Kesalahan izin (`-32010`, kode yang ditentukan implementasi dan digunakan lab ini) | Secara harfiah, "kesalahan lainnya", jadi dianggap lama | `PermissionDeniedError`; tidak pernah melakukan fallback | Melakukan fallback | `test_permission_error_on_the_probe_never_falls_back` |

Kolom SDK bersumber dari `negotiate_auto` di
`mcp/client/_probe.py` (L52-114). SDK mencoba ulang saat versi yang sama-sama didukung `-32022` (L72-77)
dan mengirim `initialize` untuk setiap kesalahan JSON-RPC lainnya (L80-81). Batas waktu penyelidikannya
adalah `DISCOVER_TIMEOUT_SECONDS = 10.0` (`mcp/client/session.py` L68).

Baris izin adalah satu penyimpangan yang disengaja oleh lab dari bunyi harfiah
spesifikasi. Halaman
[pembuatan versi](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#backward-compatibility-with-initialization-based-versions)
menyatakan bahwa apa pun selain kesalahan modern yang dikenali "menunjukkan server
lama." Lab ini memperlakukan kesalahan izin sebagai bukan bukti untuk kedua kemungkinan dan
menghentikan proses. Klien selalu boleh melakukan hal itu: klien yang hanya mendukung versi modern tetap gagal di sini
dan sebuah `initialize` yang dikirim tanpa izin tidak menyelesaikan masalah
izin.

### Hasil Streamable HTTP

Pada HTTP, klien yang mendukung kedua era **BOLEH** mencoba permintaan modern terlebih dahulu. Pada
`400 Bad Request`, klien **SEBAIKNYA** memeriksa isi respons: kesalahan modern yang dikenali
berarti permintaan harus dicoba ulang atau diperbaiki, sedangkan isi respons yang kosong atau tidak dikenali berarti
lakukan fallback
([Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#backward-compatibility)).

| Respons | Lab ini | Pengujian |
| --- | --- | --- |
| 400 dengan isi respons kosong | Kandidat lama. Hanya melakukan fallback jika diizinkan. | `test_http_empty_400_falls_back_only_when_allowed` |
| 401 atau 403 | `PermissionDeniedError`, termasuk ketika versi lama diizinkan | `test_http_401_and_403_never_trigger_downgrade` |
| 5xx, 405, 3xx, atau batas waktu | `PeerUnavailableError`. Gangguan layanan bukan bukti era. | Dicakup oleh kode kebijakan; tidak ada rekan yang dibekukan |

Aturan HTTP membahas isi respons. Sebuah `400` atau `401` berasal dari `403` otorisasi
[bukan pembuatan versi, jadi lab tidak pernah menganggapnya sebagai petunjuk era. Kebijakan penyelidikan SDK TypeScript](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization),
mengambil keputusan yang sama. SDK 2.3.0
tidak demikian: melalui HTTP, `mode="auto"` 401 tanpa isi menjadi kesalahan JSON-RPC dan klien menurunkan versi.
mencatat perilaku tersebut agar Anda
`test_sdk_auto_mode_downgrades_on_a_bare_401` dapat melihat alasan lab membungkusnya.
Penurunan versi yang disebabkan token yang hilang menyembunyikan masalah sebenarnya. Klien

> [!IMPORTANT]
> terhubung menggunakan 2025-11-25, lalu gagal belakangan, atau tetap berfungsi dengan fitur yang lebih sedikit, dan
> tidak ada yang memeriksa kredensial. Tampilkan kesalahan izin sebelum mempertimbangkan
> era.
> Gagalkan penurunan versi diam-diam

## Matriks kompatibilitas dalam spesifikasi menyatakan bahwa klien modern saja yang terhubung ke server lama

akan gagal, dan klien
SEBAIKNYA **melakukan penyelidikan terlebih dahulu agar kegagalannya** deterministik dan "menampilkan kesalahan yang dapat ditindaklanjuti kepada pengguna"
pembuatan versi
([Lab ini menerapkannya dengan dua cara:](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#backward-compatibility-with-initialization-based-versions)).
Saat koneksi dibuat

1. **menimbulkan kesalahan.** `negotiate(allow_legacy=False)` ketika penyelidikan menunjukkan versi lama.
   `DowngradeRefusedError` Dari jejak
2. **menimbulkan kesalahan.** `require_modern(records)` kecuali wire menunjukkan `SilentDowngradeError`
   yang berhasil dan setiap permintaan berikutnya `server/discover` membawa
   di dalam `2026-07-28` . Gunakan ini sebagai pemeriksaan CI. `_meta`mencakup keduanya.

`test_client_requiring_modern_fails_loudly_on_old_peer` menunjukkan
`test_sdk_pinned_mode_skips_the_probe_so_the_trace_guard_catches_it` alasan pemeriksaan kedua ini penting:
tidak mengirim penyelidikan, sehingga `Client(mode="2026-07-28")` rekan lama menjalankan
sebelum SDK menolak balasannya. Jejak `tools/call` menunjukkan bahwa pemanggilan dijalankan, dan
menandainya. `require_modern` Fitur yang tidak didukung bukan berarti gagal

## Ketika rekan tidak mengiklankan suatu kemampuan, atau tidak mencantumkan alat, lab ini

Ketika rekan tidak mengiklankan suatu kemampuan, atau tidak mencantumkan alat, lab ini
melaporkan `unsupported` dan tidak mengirim apa pun. Hasil `failed` berarti permintaan
telah dikirim dan terjadi kesalahan: kesalahan JSON-RPC, `isError`, atau hasil yang
melanggar `outputSchema`. Keduanya memerlukan perbaikan yang berbeda. Tidak didukung
berarti Anda memilih jalur lain. Gagal berarti Anda menyelidikinya.

Spesifikasi [tools](https://modelcontextprotocol.io/specification/2026-07-28/server/tools)
menyatakan server **MUST** mengembalikan hasil terstruktur yang sesuai dengan
dan klien **SHOULD** memvalidasinya. SDK 2.3.0 melakukan validasi pada
`call_tool` (`ClientSession.validate_tool_result`, `mcp/client/session.py`
L1118) dan memunculkan "Invalid structured content returned by tool" (L1154). Lab
melaporkannya sebagai `failed`, pada kedua era.

| Kasus | Hasil | Pengujian |
| --- | --- | --- |
| `structuredContent` sesuai `outputSchema` | `ok` | `test_structured_content_matches_the_output_schema` |
| `structuredContent` melanggar `outputSchema` | `failed` | `test_structured_content_that_breaks_the_schema_is_rejected` |
| Peer lama tanpa kapabilitas resources | `unsupported` | `test_unsupported_feature_is_reported_not_failed` |

## Perbedaan bahasa

Setiap SDK masih menggunakan 2025-11-25 sebagai default di suatu tempat, sehingga peningkatan versi saja dapat
membuat Anda tetap menggunakan revisi lama. Tabel ini menunjukkan hal yang perlu diubah. Setiap kartu berisi
detail dan baris sumbernya.

| Bahasa | Sebelum (gaya 2025-11-25) | Sesudah (2026-07-28) | Jebakan saat downgrade | Sumber | Kartu |
| --- | --- | --- | --- | --- | --- |
| Python | `FastMCP`; `stdio_client` + `ClientSession` + `initialize()` | `MCPServer`; `Client(target)` dengan `mode="auto"` atau `mode="2026-07-28"` | Melalui HTTP, `mode="auto"` melakukan downgrade jika menerima 401 tanpa isi; pin tidak mengirim probe | [Migrasi ke v2](https://py.sdk.modelcontextprotocol.io/migration/) | [Python](cards/python.md) |
| TypeScript | `@modelcontextprotocol/sdk` 1.x; `server.connect(new StdioServerTransport())`; `client.connect(transport)` | Client, server, dan core 2.4.0 ditambah `@modelcontextprotocol/node` 2.1.2; `serveStdio()` atau `createMcpHandler()` dengan `toNodeHandler()`; `versionNegotiation: { mode: 'auto' }` | Default `connect()` masih menggunakan handshake 2025 | [Dukungan 2026-07-28](https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/docs/migration/support-2026-07-28.md) | [TypeScript](cards/typescript.md) |
| C# | HTTP stateful; `ProtocolVersion` tetap pada revisi yang lebih lama | `ProtocolVersion = "2026-07-28"` pada opsi server dan klien; `WithHttpTransport(o => o.Stateless = true)` | Klien tanpa pin melakukan fallback setelah `DiscoverProbeTimeout`5 detik, yang bisa terlewat saat cold start | [rilis v2.0.0](https://github.com/modelcontextprotocol/csharp-sdk/releases/tag/v2.0.0) | [C#](cards/csharp.md) |
| Java | `io.modelcontextprotocol.server` dan `.client`, termasuk server stateless lama | `io.modelcontextprotocol.modern.server.McpServer` dan `.modern.client.McpClient`; Spring AI `protocol=MODERN` | Stateless lama bukan 2026-07-28; Spring AI tetap menggunakan versi lama tanpa pengaturan tersebut | [rilis v2.2.0](https://github.com/modelcontextprotocol/java-sdk/releases/tag/v2.2.0) | [Java](cards/java.md) |
| Rust | `ServiceExt::serve`; `with_stateful_mode` | `serve_with_lifecycle` dengan `ClientLifecycleMode::Discover` atau `Auto`; `with_legacy_session_mode(false)` | `serve()` masih berjalan `initialize` | [rilis rmcp-v3.0.0](https://github.com/modelcontextprotocol/rust-sdk/releases/tag/rmcp-v3.0.0) | [Rust](cards/rust.md) |

Go dan Ruby bukan jalur dalam kursus ini. Catatan referensi
[Go dan Ruby](cards/reference-go-ruby.md) mencakup
`StreamableHTTPOptions.Stateless` subscription bus Go 1.9.0 dan Ruby 1.13.0.

> [!NOTE]
> Baris perbedaan berasal dari catatan rilis bertag dan kode sumber setiap SDK.
> Transkrip bersama di bawah ini dijalankan dalam setiap bahasa pada 2026-12-04. Setiap kartu
> menyebutkan cuplikan lain yang dijalankan oleh penulisnya.

### Uji setiap bahasa dengan satu transkrip

Server inti stateless setiap bahasa memutar ulang transkrip sembilan langkah yang sama
[`wire-transcript.json`](../../../../03-GettingStarted/17-stateless-core/wire-transcript.json) dengan
[`test_transcript.py`](../../../../03-GettingStarted/17-stateless-core/test_transcript.py). Jalankan masing-masing dari
`03-GettingStarted/17-stateless-core/solution/<language>`:

| Bahasa | Folder | Build | Pengujian transkrip | Jalankan di sini |
| --- | --- | --- | --- | --- |
| Python | `python` | `python -m pip install -r requirements.txt` | `python -W error ..\..\test_transcript.py -- python -W error server.py` | Ya: `Ran 1 test`, `OK` |
| TypeScript | `typescript` | `npm ci` lalu `npm run build` | `python -W error ..\..\test_transcript.py -- node build\server.js` | Ya, dengan solusi sementara stdio (lihat di bawah) |
| C# | `dotnet` | `dotnet restore` lalu `dotnet build --no-restore` | `python -W error ..\..\test_transcript.py -- dotnet bin\Debug\net10.0\Stateless.dll` | Ya: `Ran 1 test`, `OK` |
| Java | `java` | `mvn -B -ntp clean verify` | `python -W error ..\..\test_transcript.py -- java -jar target\server.jar` | Ya: `Ran 1 test`, `OK` |
| Rust | `rust` | `cargo build --locked` | `python -W error ..\..\test_transcript.py -- target\debug\server` | Ya: `Ran 1 test`, `OK` |

Perintah menggunakan jalur Windows. Di macOS atau Linux, gunakan garis miring ke depan.
Contoh CI menjalankan transkrip yang sama untuk kelima bahasa.

Transkrip menemukan satu penyimpangan SDK. SDK TypeScript 2.4.0 `serveStdio`
berhenti memeriksa versi protokol setelah permintaan modern pertama, sehingga
versi yang tidak didukung sampai ke server alih-alih mengembalikan `-32022`. Solusi TypeScript menambahkan pemeriksaan per permintaan berlabel. Kartu
TypeScript
[menjelaskannya.](cards/typescript.md#known-issue-sdk-240-stdio-checks-the-version-only-while-opening)
The

Matriks kapabilitas [mencantumkan, untuk setiap fitur dan](capability-matrix.md) bahasa, pengujian yang membuktikannya, kasus-kasus yang diperkirakan
tidak didukung, dan alasan suatu sel berstatus UNVERIFIED.
Pengamatan jarak jauh bertanggal yang bersifat opsional

menunjukkan [mengapa perbedaan ini penting: pada 5 Desember, Microsoft Learn menolak](remote-observations/README.md) discovery modern, sementara koneksi lama yang dipilih secara terpisah berhasil menegosiasikan 2025-06-18.
Hasil tangkapan tidak mengubah target Juli kursus ini. Lab normal tetap luring.
Tingkatan dan alat menjawab pertanyaan yang berbeda
Tingkatan SDK

## Pada

- **daftar SDK.** Rust dan Ruby berada di Tier 1 dan Java di Tier 2. Tingkatan tidak menjamin [dukungan ekstensi: halaman](https://modelcontextprotocol.io/docs/sdk),
  tingkatan SDK
  menyatakan bahwa ekstensi seperti Tasks "tidak diwajibkan untuk tingkatan apa pun." [Tiga pemeriksaan, tiga pertanyaan](https://modelcontextprotocol.io/community/sdk-tiers)
  Pemulihan paket menjawab "Apakah versi yang dipatok
- **dapat diselesaikan?" Keberhasilan.** Inspector 2.18.0
  menjawab "Apakah server ini merespons satu klien ini?" Skenario [kesesuaian hulu](https://github.com/modelcontextprotocol/inspector/releases/tag/2.18.0)
  yang lulus menjawab "Apakah server berperilaku sesuai harapan skenario tersebut?"
  [Conformance v0.1.16 diterbitkan pada 2026-03-27, sebelum revisi 2026-07-28,](https://github.com/modelcontextprotocol/conformance)
  jadi pastikan skenario mencakup revisi yang Anda targetkan. Tak satu pun dari
  ketiga hal itu memberi tahu revisi yang digunakan oleh koneksi tertentu. Jejak
  yang memberitahukannya.
  Jalankan lab
  Dari

## , instal SDK yang dipatok

dan coba peer modern, lalu peer lama: [`solution/python`](solution/python/README.md)Keluaran yang diharapkan:
Perintah kedua sengaja keluar dengan kode 1. Solusi

```powershell
python -m pip install -r requirements.txt
python -W error probe_client.py --peer modern
python -W error probe_client.py --peer legacy
python -W error probe_client.py --peer legacy --allow-legacy
```

Python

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

mencantumkan peer lainnya: peer yang tidak merespons, peer yang mengirim data sampah, dan peer yang menolak dengan kesalahan izin.
[Verifikasi](solution/python/README.md) Dari
, jalankan:

## Harapkan

dan `solution/python`. Suite ini tidak memerlukan jaringan, dan pengujian

```powershell
python -W error -m unittest -v test_migration
```

yang menunggu peer yang tidak merespons akan lulus setelah batas waktu 0,5 detik, alih-alih tidur. Suite ini `Ran 25 tests` juga memeriksa bahwa: `OK`Jejak before, after, dan fallback yang dikomit membuktikan 2025-11-25,
2026-07-28, dan fallback yang disengaja, serta hasil tangkapan baru cocok dengannya
SDK 2.3.0 menolak sebuah

- anotasi pada
  parameter ketika
  (`test_committed_traces_prove_old_and_new`,
  `test_fresh_captures_match_the_committed_traces`).
- Anda mendaftarkan tool `x-mcp-header` Spesifikasi `float` tools
  hanya mengizinkan anotasi pada parameter bilangan bulat, string, dan boolean. (`test_x_mcp_header_is_validated_at_registration`).
  README solusi [Python](https://modelcontextprotocol.io/specification/2026-07-28/server/tools)
  memetakan seluruh 25

pengujian ke hal yang dibuktikannya. [Asal-usul sumber](solution/python/README.md#verify) Spesifikasi 2026-07-28:
kompatibilitas mundur stdio

## kompatibilitas mundur Streamable HTTP

- versioning
  [siklus hidup](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility),
  [tools](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#backward-compatibility),
  [dan](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning),
  [changelog](https://modelcontextprotocol.io/specification/2026-07-28/basic/lifecycle),
  [`server/discover`](https://modelcontextprotocol.io/specification/2026-07-28/server/discover),
  [, serta](https://modelcontextprotocol.io/specification/2026-07-28/server/tools),
  . Catatan rilis [v2.3.0](https://modelcontextprotocol.io/specification/2026-07-28/changelog).
- `modelcontextprotocol/python-sdk@v2.3.0`: `src/mcp/client/client.py`,
  `src/mcp/client/_probe.py`, `src/mcp/client/session.py`menjelaskan validasi saat pendaftaran
  `src/mcp/server/mcpserver/tools/base.py`Sumber TypeScript, C
  [, Java, Rust, Go, dan Ruby tercantum di setiap](https://github.com/modelcontextprotocol/python-sdk/releases/tag/v2.3.0)
  kartu `x-mcp-header` Peer beku di (#3620).
- hanya menggunakan pustaka standar untuk byte wire#masing-masing, sehingga peningkatan SDK tidak dapat mengubah apa yang dikirimkannya.
  [Kembali ke](#language-deltas).
- jalur belajar modul `solution/python` Spesifikasi tools
  klien

server [rute belajar modul](../README.md#your-learning-path).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan layanan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Meskipun kami berupaya untuk mencapai akurasi, harap diketahui bahwa terjemahan otomatis mungkin mengandung kesalahan atau ketidakakuratan. Dokumen asli dalam bahasa aslinya harus dianggap sebagai sumber yang sah. Untuk informasi penting, disarankan menggunakan terjemahan profesional oleh manusia. Kami tidak bertanggung jawab atas kesalahpahaman atau penafsiran yang keliru yang timbul dari penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->