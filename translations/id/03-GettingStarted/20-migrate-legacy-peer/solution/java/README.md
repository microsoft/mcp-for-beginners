# Latihan old-peer di Java

> Pelajaran ini menargetkan [spesifikasi MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Ini adalah versi Java dari latihan old-peer/modern-peer. Anda
menghubungkan
[MCP Java SDK 2.2.0](https://github.com/modelcontextprotocol/java-sdk/releases/tag/v2.2.0)
ke peer beku yang sama seperti yang [solusi Python](../python/README.md) gunakan,
lalu membuktikan dari wire revisi protokol mana yang berjalan. Cakupannya hanya fitur inti
saja. Tidak ada latihan ekstensi untuk Java.

Java SDK 2.2.0 tidak memiliki fallback otomatis. Klien modernnya
(`io.modelcontextprotocol.modern.client`) hanya berbicara 2026-07-28 dan tidak pernah
mengirim `initialize`. Klien lamanya (`io.modelcontextprotocol.client`)
berbicara dengan revisi 2025 dan selalu memulai dengan `initialize`. Keduanya tidak
beralih ke yang lain. Jadi, solusi ini menjadikan downgrade pilihan yang eksplisit dan
opsional, dan pengujian menunjukkan bahwa klien yang mewajibkan 2026-07-28
gagal dengan jelas pada peer lama alih-alih diam-diam menjalankan 2025-11-25.

Baca [pelajaran](../../README.md) dan
[kartu migrasi Java](../../cards/java.md) terlebih dahulu. Keduanya menjelaskan aturan yang diperiksa oleh
rangkaian pengujian ini.

## Prasyarat

- Temurin JDK 25 (diuji dengan 25.0.5.1+2) dan Maven 3.9.x (diuji dengan
  3.9.11).
- Python 3.10 atau yang lebih baru di `PATH` sebagai `python`. Peer hanya menggunakan
  pustaka standar Python, jadi Anda tidak perlu memasang apa pun untuk menjalankannya. Jika
  interpreter Anda memiliki nama lain, atur variabel `PYTHON` lingkungan, misalnya
  contoh `$env:PYTHON = "python3"`.

Proyek ini menetapkan versi `io.modelcontextprotocol.sdk:mcp` 2.2.0, `slf4j-simple`
2.0.20 untuk log, dan JUnit 6.1.3.

## Jalankan pengujian

Dari folder ini:

```powershell
mvn -B -ntp verify
```

Perkirakan `Tests run: 19, Failures: 0, Errors: 0, Skipped: 0` dan
`BUILD SUCCESS` dalam sekitar 20 detik. Setiap pengujian memulai proses peer-nya sendiri
dan menghentikannya saat pengujian berakhir. Untuk menjalankan satu kelas, tambahkan
`-Dtest=SilentDowngradeTest`.

Proses ini juga sengaja mencetak beberapa baris log SDK. Ini memang diharapkan:

- `DiscoverResult: missing required fields during deserialization;
  substituting defaults`: peer lama menjawab probe dengan `{}`.
- `Ignoring a malformed message from the server` dan
  `Error processing inbound message for line: <html>502 Bad Gateway</html>`:
  peer sampah, seperti yang terlihat oleh transport modern lalu transport lama.
- `Tool call result validation failed`: klien lama menolak
  `--bad-output`.
- `MCP server process failed with code 1`: Windows melaporkan kode keluar ini
  saat klien lama menghentikan peer.

## Cara kerja rangkaian pengujian

Rangkaian pengujian ini tidak menyertakan server MCP. Pengujian memulai peer Python
dari `../python` dengan `python -u <peer>.py`:

<!-- markdownlint-disable MD013 -->
| Peer | Fungsinya |
| --- | --- |
| `auth_error_peer.py` | Server stdio 2026-07-28 yang ketat. `get_forecast` memerlukan `WEATHER_TOKEN=let-me-in`, atau server mengembalikan `-32010`. Server menjawab `initialize` dengan `-32022`. Dengan token tersebut, peer ini adalah peer modern. |
| `legacy_peer.py` | Server stdio 2025-11-25 yang dibekukan. `--discover-error` memilih cara menjawabnya `server/discover`: `-32601`, `-32602`, `-32000`, `{}`, atau tidak menjawab. |
| `broken_peer.py` | Peer mati yang tidak menjawab atau menulis data sampah. |
| `http_peer.py` | Server Streamable HTTP 2025-11-25 yang dibekukan dan menjawab `server/discover` dengan 400, 401, atau 403. |
<!-- markdownlint-enable MD013 -->

Kelas-kelas di `src/main/java/com/microsoft/mcp/sample/migration` menjalankan pekerjaan
lab:

- `Negotiator` adalah kebijakan koneksi. Kelas ini melakukan probe dengan `server/discover`
  melalui klien modern dan menentukan eranya dari balasan. Kelas ini melakukan fallback
  ke klien lama hanya jika `Options.allowLegacy()` bernilai true.
  `Options.strict()` tidak pernah melakukan fallback.
- `RecordingTransport` dan `RecordingLegacyTransport` membungkus transport milik SDK sendiri
  serta mencatat setiap pesan JSON-RPC dalam satu `WireTrace`.
- `RevisionProof.prove()` menentukan dari trace saja revisi mana yang berjalan.
  `requireModern()` melempar pengecualian `SilentDowngrade` kecuali jika trace menunjukkan
  keberhasilan `server/discover` dan setiap permintaan berikutnya membawa `2026-07-28`
  di dalam `_meta`. Gunakan ini sebagai pengaman CI.
- `Exercise.tryTool()` dan `tryResources()` mengembalikan `Outcome`:
  `unsupported` jika peer tidak mengiklankan kapabilitas atau mencantumkan alat
  (tidak ada yang dikirim), `failed` jika permintaan dikirim dan gagal, atau `ok`.
- `NegotiationException` memiliki satu subclass untuk setiap hasil kebijakan:
  `DowngradeRefused`, `NoMutualVersion`, `ModernPeer`, `PermissionDenied`,
  `PeerUnavailable`, dan `SilentDowngrade`. Pengujian memeriksa jenisnya, bukan sekadar
  bahwa sesuatu gagal.

### Cara wire dicatat

Kedua klien SDK menerima transport yang Anda buat dan teruskan. Klien modern
`McpClientTransport` memiliki satu metode, `exchange()`, sehingga `RecordingTransport`
mencatat setiap permintaan sebelum meneruskannya ke transport sebenarnya, dan
mencatat setiap pesan yang diterima. `RecordingLegacyTransport` melakukan hal
yang sama untuk klien lama `sendMessage()` dan `connect()` metodenya.

Setiap pesan yang dikirim klien melewati wrapper, jadi daftar metode yang dikirim
lengkap. Saat pengujian memastikan bahwa klien hanya mengirim tepat
`server/discover`, `tools/list`, dan `tools/call`, ini membuktikan bahwa tidak ada
`initialize` yang dikirim. Peer tidak perlu bekerja sama.

## Hal yang dibuktikan setiap pengujian

Nama pengujian ditampilkan sebagai `Class.method`. Setiap kelas mencerminkan kelas Python
di [`test_migration.py`](../../../../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/test_migration.py) yang namanya diakhiri dengan
`Tests` alih-alih `Test`. Sebagai contoh, `StdioCompatibilityTest` mencerminkan
`StdioCompatibilityTests`.

<!-- markdownlint-disable MD013 -->
| Pengujian | Hal yang dibuktikan | Aturan |
| --- | --- | --- |
| `StdioCompatibilityTest.discoverSuccessRunsModern` | Terhadap peer modern, klien ketat menegosiasikan `2026-07-28`. Klien hanya mengirim tepat `server/discover`, `tools/list`, `tools/call`, jadi tidak ada `initialize`. `structuredContent` sesuai dengan `outputSchema`, dan `requireModern()` lulus. | Klien yang mendukung dua era "**SEBAIKNYA** melakukan probe dengan `server/discover` sebelum mengirim permintaan lain apa pun” ([stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)) |
| `StdioCompatibilityTest.unsupportedVersionErrorRetriesWithoutFallback` | Sebuah `-32022` yang mencantumkan `2026-07-28` membuat SDK mencoba kembali `server/discover` sekali. Hasilnya adalah modern, tanpa fallback, bahkan saat mode lama diizinkan. Menggunakan transport stub. | Klien **SEBAIKNYA** memilih versi yang didukung bersama dari `supported` daftar dan mencoba kembali permintaan” ([pembuatan versi](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#protocol-version-negotiation)) |
| `StdioCompatibilityTest.noMutualVersionNeverFallsBack` | Sebuah `-32022` yang hanya mencantumkan `2099-01-01` melempar pengecualian `NoMutualVersion`, bahkan saat mode lama diizinkan. Menggunakan stub. | Pembuatan versi: “atau tampilkan kesalahan kepada pengguna jika tidak ada versi yang kompatibel”; stdio: “Jangan **lakukan** fallback ke `initialize`" |
| `StdioCompatibilityTest.otherModernErrorsNeverFallBack` | `-32020` dan `-32021` lempar pengecualian `ModernPeer`. Menggunakan stub. | “kesalahan JSON-RPC modern yang dikenali ... mengidentifikasi server modern” ([pembuatan versi](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#backward-compatibility-with-initialization-based-versions)) |
| `StdioCompatibilityTest.unrecognizedLegacyRepliesFallBackWhenAllowed` | `-32601`, `-32602`, `-32000`, dan `{}` semuanya melakukan fallback ke `initialize` pada `2025-11-25` saat mode lama diizinkan. Trace tersebut `server/discover`, `initialize`, `notifications/initialized`, `tools/list`, dan `requireModern()` menolaknya sebagai `legacy`. | “Fallback **TIDAK BOLEH** bergantung pada satu kode kesalahan tertentu” (stdio) |
| `StdioCompatibilityTest.silentPeerTimesOutThenFallsBackWhenAllowed` | Tidak ada balasan dalam batas waktu probe 1 detik, sehingga terjadi fallback jika diizinkan. Klien ketat melempar pengecualian `DowngradeRefused` (“tidak ada balasan untuk penemuan server dalam 1 dtk”/”) sebagai gantinya. | “tidak merespons dalam batas waktu yang wajar: server ini adalah server lama” (stdio) |
| `StdioCompatibilityTest.deadPeerFailsWithinTheBound` | Peer yang tidak menjawab atau mengirim data sampah melempar pengecualian `PeerUnavailable` dalam 7 detik, bahkan setelah fallback. Trace tetap `unproven`. | Praktik: batasi setiap waktu tunggu |
| `SilentDowngradeTest.clientRequiringModernFailsLoudlyOnOldPeer` | Klien ketat terhadap `legacy_peer` (`-32601` dan `-32000`) melempar pengecualian `DowngradeRefused` dengan pesan “server/gagal ditemukan dengan -32601 (Metode tidak ditemukan)”. Peer mungkin merupakan server 2025-11-25, tetapi klien ini mewajibkan 2026-07-28 dan tidak akan melakukan fallback ke initialize.” Hanya `server/discover` yang dikirim. | Klien modern terhadap server lama: “Pada stdio, klien **SEBAIKNYA** mengirim `server/discover` terlebih dahulu agar gagal secara deterministik; klien kemudian menampilkan kesalahan yang dapat ditindaklanjuti kepada pengguna” ([pembuatan versi](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#compatibility-matrix)) |
| `SilentDowngradeTest.sdkPinnedModeSkipsTheProbeSoTheTraceGuardCatchesIt` | Klien modern tanpa probe mengirim `tools/call` ke `legacy_peer`. Peer menjalankannya berdasarkan aturan 2025, dan SDK mengembalikan prakiraan tanpa kesalahan. Hanya `requireModern()` yang menyadari: “trace menunjukkan status belum terbukti: permintaan dijawab, tetapi handshake atau penemuan tidak berhasil.” | “probe tetap **DIREKOMENDASIKAN**: beberapa server lama ... akan memproses metode yang ambiguitas eranya (seperti `tools/call`) menurut semantik lama” (stdio) |
| `SilentDowngradeTest.legacyClientIsADeliberateChoice` | Klien lama SDK mengirim `initialize` dan `notifications/initialized` serta menerima `2025-11-25`. Anda hanya mendapatkan 2025 dengan memilih paket tersebut. `requireModern()` tetap menolak trace sebagai `legacy`. | Praktik: jadikan downgrade pilihan yang terlihat |
| `SilentDowngradeTest.traceGuardRejectsMixedEras` | Trace yang menunjukkan bahwa `server/discover` dan `initialize` berhasil membuktikan `conflict`, dan `requireModern()` menolaknya. | Praktik: pengawal trace lab |
| `PermissionTest.permissionErrorOnTheProbeNeverFallsBack` | `-32010` pada probe (`--guard-discover`) melempar pengecualian `PermissionDenied`, bahkan saat mode lama diizinkan. | Penyimpangan yang disengaja oleh lab dari bunyi spesifikasi; lihat [Tentukan kapan harus melakukan fallback](../../README.md#decide-when-to-fall-back) |
| `PermissionTest.permissionErrorOnACallFailsWithoutDowngrading` | Tanpa token, era tetap modern dan `get_forecast` berstatus `failed` dengan “Kesalahan JSON-RPC -32010: Izin ditolak: atur WEATHER_TOKEN". `requireModern()` tetap lulus. | Praktik: perbaiki kredensial, jangan pernah melakukan downgrade |
| `PermissionTest.http401And403NeverTriggerDowngrade` | Probe HTTP 401 dan 403 melempar pengecualian `PermissionDenied`, dan hanya `server/discover` yang dikirim. SDK `McpHttpStatusException` mempertahankan `WWW-Authenticate` tantangan (`resource_metadata=` atau `insufficient_scope`). | Praktik: 401 dan 403 berasal dari [otorisasi](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization), bukan pembuatan versi |
| `PermissionTest.httpEmpty400FallsBackOnlyWhenAllowed` | Respons 400 kosong membuat klien strict melempar pengecualian `DowngradeRefused`. Jika legacy diizinkan, klien HTTP legacy beralih pada URL yang sama, dan `get_forecast` berfungsi tanpa kredensial sama sekali. Karena itulah fallback bersifat opt-in. | "Pada `400 Bad Request`, klien **SEBAIKNYA** memeriksa isi respons sebelum melakukan fallback"; "Jika isinya kosong atau bukan kesalahan JSON-RPC modern yang dikenali, lakukan fallback ke `initialize`" ([Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#backward-compatibility)) |
| `OutputSchemaTest.structuredContentMatchesTheOutputSchema` | Valid `structuredContent` adalah `ok` di kedua era. | "Server **HARUS** memberikan hasil terstruktur yang sesuai dengan skema ini" ([alat](https://modelcontextprotocol.io/specification/2026-07-28/server/tools#output-schema)) |
| `OutputSchemaTest.structuredContentThatBreaksTheSchemaIsRejected` | Dengan `--bad-output`, klien modern mengembalikan konten yang buruk tanpa memeriksanya, sehingga `Exercise` memvalidasinya dan melaporkan `failed` ("Konten terstruktur tidak valid: ..."). Klien legacy menolaknya sendiri ("Validasi hasil pemanggilan alat gagal"). Konten yang buruk itu ada di wire, jadi alatnya memang dijalankan. | "Klien **SEBAIKNYA** memvalidasi hasil terstruktur terhadap skema ini" (alat) |
| `UnsupportedFeatureTest.unsupportedFeatureIsReportedNotFailed` | Di kedua era, `resources` dan `get_alerts` alat `unsupported`. Setelah tersambung, satu-satunya permintaan yang dikirim adalah `tools/list`; baik `resources/list` maupun `tools/call` tidak dikirim. | Praktik: unsupported dan failed memerlukan perbaikan berbeda; lihat [Unsupported bukan failed](../../README.md#unsupported-isnt-failed) |
| `TraceTest.committedTracesProveOldAndNew` | Penjaga trace Java sesuai dengan Python pada transkrip di `../python/traces`: `before` adalah `legacy` pada `2025-11-25`, `after` lulus `requireModern()` tanpa `initialize`, dan `fallback` adalah `legacy` setelah sebuah `-32601` balasan probe. | Praktik: periksa setiap bahasa terhadap satu transkrip |
<!-- markdownlint-enable MD013 -->

## Perilaku SDK yang diamati

Ini berasal dari pengujian pada 2026-12-05 dengan Java SDK 2.2.0, JDK
25.0.5.1+2, Maven 3.9.11, dan Python 3.13.14 di Windows.

- **Tidak ada fallback otomatis.** Klien modern tidak pernah mengirim `initialize`, dan
  Anda tidak dapat mengubah daftar versinya: metode `protocolVersions()` builder
  bersifat package-private (`McpClient.java` L165), dan daftar tersebut secara default adalah
  `[2026-07-28]` (L91). Klien legacy selalu mengirim `initialize`. Untuk
  mendukung kedua era, kode Anda memilih klien, seperti yang `Negotiator` juga lakukan.
- **Tidak ada probe otomatis.** Klien modern hanya memanggil `server/discover` ketika
  Anda memanggil `discover()`. Tanpa itu, pemanggilan ke peer lama dapat berhasil
  secara diam-diam, seperti yang `sdkPinnedModeSkipsTheProbeSoTheTraceGuardCatchesIt` ditunjukkan.
- **Ketiadaan `resultType` dihitung sebagai `complete`.** Respons 2025 tidak memiliki
  `resultType`, dan klien modern menerimanya.
  [README Java pelajaran 18](../../../18-multi-round-trip/solution/java/README.md#what-the-java-sdk-does-and-doesnt-do-here)
  menjelaskan kesenjangan yang sama.
- **Respons `{}` didekodekan sebagai `DiscoverResult`.** SDK mengisi nilai default
  dan mencatat peringatan. `Negotiator` memeriksa respons mentah untuk
  `supportedVersions`, jadi `{}` dihitung sebagai legacy.
- **Klien modern tidak memeriksa `outputSchema`.** `Exercise` memvalidasi
  `structuredContent` menggunakan `JsonSchemaValidator`
  (`McpJsonDefaults.getSchemaValidator()`).
- **Klien legacy memeriksa `outputSchema`** saat Anda mengaktifkan
  `enableCallToolSchemaCaching(true)`. Lalu klien melempar
  `IllegalArgumentException` ("Validasi hasil pemanggilan alat gagal"). Dengan
  caching aktif, klien juga mengirim `tools/list` di dalam `initialize()`, itulah sebabnya
  trace fallback berakhir dengan `tools/list`.
- **`-32022` dicoba ulang sekali** dengan versi pertama dari daftar versi klien yang
  daftar `supported` kesalahan memuat. Jika tidak, klien melempar
  `McpException`. `-32021` tiba sebagai `McpMissingClientCapabilityException`,
  subkelas dari `McpException`.
- **Kesalahan HTTP mempertahankan detailnya.** `McpHttpStatusException` memiliki
  `statusCode()`, `headers()`, dan `body()`, sehingga Anda dapat membaca
  `WWW-Authenticate` tantangan dan memulai alur autentikasi.
- **Transport stdio modern membuang baris yang bukan JSON-RPC**, sehingga peer yang
  sampah tampak seperti peer yang diam: probe berakhir dengan
  `McpTimeoutException`.
- **Fallback stdio memulai ulang peer.** Kedua klien tidak berbagi
  transport, sehingga klien legacy memulai proses baru. Melalui HTTP, klien
  menggunakan kembali URL.

## Unsupported yang diharapkan

Ini adalah hal-hal yang tidak ditawarkan Java SDK 2.2.0. Pengujian memperlakukannya sebagai
sesuatu yang diharapkan, bukan sebagai kegagalan:

- **Mode otomatis untuk kedua era.** Milik Python `mode="auto"` dan milik TypeScript
  `versionNegotiation: { mode: 'auto' }` tidak memiliki padanan di Java;
  buktinya ada di [Perilaku SDK yang diamati](#observed-sdk-behavior). Jadi
  milik Python `test_sdk_auto_mode_downgrades_on_a_bare_401` tidak memiliki padanan
  di Java: tidak ada mode otomatis untuk menurunkan versi.
- **Memilih versi protokol pada klien modern.**
- **Validasi skema output pada klien modern.** `Exercise` melakukannya.
- **Menolak `resultType`.** Hasil yang telah didekodekan tidak menyatakan
  apakah field tersebut tidak ada, sehingga penjaga trace adalah satu-satunya pemeriksaan.
- **Ekstensi, termasuk Tasks.** Lihat
  [kartu](../../cards/java.md#tier-and-extensions).

## SDK resmi, bukan LangChain4j

Suite ini menggunakan `io.modelcontextprotocol.sdk:mcp`, SDK Java resmi di
halaman [daftar SDK](https://modelcontextprotocol.io/docs/sdk). LangChain4j bukan
SDK MCP resmi, dan contoh LangChain4j tidak menunjukkan kesesuaian pada 2026-07-28
Spring AI 2.1.0 dibangun di atas SDK resmi, tetapi tetap menggunakan protokol
legacy kecuali Anda menetapkan `protocol: MODERN`; lihat
[kartu](../../cards/java.md#choose-the-library).

## BELUM DIVERIFIKASI

- **CI contoh.** Folder ini terdaftar di `.github/samples.json`, dan
  `python .github/scripts/samples_ci.py --run` lulus secara lokal (19 pengujian).
  Belum dijalankan di GitHub Actions. Job Maven memerlukan Python di
  runner untuk memulai peer.
- **macOS dan Linux.** Hanya Windows yang diuji. Peer dan batas waktu tidak
  bergantung pada OS, tetapi baris log dapat berbeda.
- **Spring AI `protocol: MODERN`.** Suite ini menggunakan SDK secara langsung.
- **`-32022`, `-32020`, dan `-32021` dari peer nyata.** Tidak ada peer beku yang mengirim
  pesan-pesan tersebut, jadi pengujian ini menggunakan transport stub.
- **HTTP 5xx, 405, 3xx, dan timeout HTTP.** `Negotiator` memperlakukan hal-hal tersebut sebagai
  gangguan (`PeerUnavailable`), tetapi tidak ada peer beku yang mengirimkannya, jadi tidak ada pengujian yang
  mencakupnya.
- **Baris sampah dalam trace.** Transport stdio modern membuangnya
  sebelum `RecordingTransport` menerimanya, sehingga trace tidak dapat menunjukkannya.
- **`modern_peer.py`.** Ini memerlukan Python SDK. Suite ini menggunakan
  pustaka standar `auth_error_peer.py` dengan token sebagai peer modern, jadi
  Anda tidak perlu memasang apa pun untuk Python.
- **Pemeriksaan Python lainnya.** `RegistrationTests` memeriksa registrasi
  `x-mcp-header` server Python, dan
  `test_fresh_captures_match_the_committed_traces` merekam ulang transkrip
  dengan Python SDK. Suite ini hanya untuk klien dan tidak memiliki keduanya.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan layanan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Meskipun kami berupaya untuk mencapai akurasi, harap diketahui bahwa terjemahan otomatis mungkin mengandung kesalahan atau ketidakakuratan. Dokumen asli dalam bahasa aslinya harus dianggap sebagai sumber yang sah. Untuk informasi penting, disarankan menggunakan terjemahan profesional oleh manusia. Kami tidak bertanggung jawab atas kesalahpahaman atau penafsiran yang keliru yang timbul dari penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->