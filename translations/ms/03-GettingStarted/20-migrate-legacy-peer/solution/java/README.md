# Latihan rakan lama dalam Java

> Pelajaran ini menyasarkan [spesifikasi MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Ini ialah versi Java bagi latihan rakan lama/rakan moden dalam pelajaran ini. Anda
menyambungkan
[MCP Java SDK 2.2.0 rasmi](https://github.com/modelcontextprotocol/java-sdk/releases/tag/v2.2.0)
kepada rakan beku yang sama seperti yang [penyelesaian Python](../python/README.md) gunakan,
kemudian buktikan daripada trafik wayar semakan protokol yang dijalankan. Ia meliputi ciri teras
sahaja. Tiada latihan sambungan untuk Java.

Java SDK 2.2.0 tidak mempunyai sandaran automatik. Klien modennya
(`io.modelcontextprotocol.modern.client`) hanya menggunakan 2026-07-28 dan tidak pernah
menghantar `initialize`. Klien legasinya (`io.modelcontextprotocol.client`)
menggunakan semakan 2025 dan sentiasa bermula dengan `initialize`. Kedua-duanya tidak
bertukar kepada yang satu lagi. Oleh itu, penyelesaian ini menjadikan penurunan taraf pilihan yang jelas,
secara pilihan, dan ujian menunjukkan bahawa klien yang memerlukan 2026-07-28
gagal dengan jelas apabila berdepan rakan lama, bukannya diam-diam menjalankan 2025-11-25.

Baca [pelajaran](../../README.md) dan
[kad migrasi Java](../../cards/java.md) terlebih dahulu. Kedua-duanya menerangkan peraturan yang diperiksa oleh
suit ini.

## Prasyarat

- Temurin JDK 25 (disemak dengan 25.0.5.1+2) dan Maven 3.9.x (disemak dengan
  3.9.11).
- Python 3.10 atau lebih baharu pada `PATH` sebagai `python`. Rakan-rakan ini hanya menggunakan
  pustaka standard Python, jadi anda tidak perlu memasang apa-apa untuknya. Jika
  jurubahasa anda mempunyai nama lain, tetapkan pemboleh ubah `PYTHON` persekitaran, contohnya
  sebagai contoh `$env:PYTHON = "python3"`.

Projek ini menetapkan `io.modelcontextprotocol.sdk:mcp` 2.2.0, `slf4j-simple`
2.0.20 untuk log, dan JUnit 6.1.3.

## Jalankan ujian

Dari folder ini:

```powershell
mvn -B -ntp verify
```

Jangkakan `Tests run: 19, Failures: 0, Errors: 0, Skipped: 0` dan
`BUILD SUCCESS` dalam kira-kira 20 saat. Setiap ujian memulakan proses rakan sendiri
dan menghentikannya apabila ujian tamat. Untuk menjalankan satu kelas, tambah
`-Dtest=SilentDowngradeTest`.

Larian ini turut mencetak beberapa baris log SDK dengan sengaja. Ini memang dijangka:

- `DiscoverResult: missing required fields during deserialization;
  substituting defaults`: rakan legasi menjawab prob dengan `{}`.
- `Ignoring a malformed message from the server` dan
  `Error processing inbound message for line: <html>502 Bad Gateway</html>`:
  rakan rosak, seperti yang dilihat oleh pengangkutan moden, kemudian legasi.
- `Tool call result validation failed`: klien legasi menolak
  `--bad-output`.
- `MCP server process failed with code 1`: Windows melaporkan kod keluar ini
  apabila klien legasi menghentikan rakan.

## Cara suit ini berfungsi

Suit ini tidak menyertakan pelayan MCP. Ujian memulakan rakan Python
daripada `../python` dengan `python -u <peer>.py`:

<!-- markdownlint-disable MD013 -->
| Rakan | Perihal |
| --- | --- |
| `auth_error_peer.py` | Pelayan stdio 2026-07-28 yang ketat. `get_forecast` memerlukan `WEATHER_TOKEN=let-me-in`, atau ia memulangkan `-32010`. Ia menjawab `initialize` dengan `-32022`. Dengan token itu, ia ialah rakan moden. |
| `legacy_peer.py` | Pelayan stdio 2025-11-25 yang dibekukan. `--discover-error` menentukan cara ia menjawab `server/discover`: `-32601`, `-32602`, `-32000`, `{}`, atau berdiam diri. |
| `broken_peer.py` | Rakan yang tidak aktif, sama ada berdiam diri atau menulis data rosak. |
| `http_peer.py` | Pelayan Streamable HTTP 2025-11-25 yang dibekukan, yang menjawab `server/discover` dengan 400, 401 atau 403. |
<!-- markdownlint-enable MD013 -->

Kelas-kelas dalam `src/main/java/com/microsoft/mcp/sample/migration` melaksanakan kerja
makmal:

- `Negotiator` ialah dasar sambungan. Ia membuat prob dengan `server/discover`
  melalui klien moden dan menentukan eranya daripada balasan. Ia beralih
  kepada klien legasi hanya apabila `Options.allowLegacy()` bernilai true.
  `Options.strict()` tidak pernah beralih kepada sandaran.
- `RecordingTransport` dan `RecordingLegacyTransport` membalut
  pengangkutan SDK sendiri dan merekodkan setiap mesej JSON-RPC dalam satu `WireTrace`.
- `RevisionProof.prove()` menentukan semakan yang dijalankan berdasarkan jejak sahaja.
  `requireModern()` melontarkan `SilentDowngrade` melainkan jejak menunjukkan
  yang berjaya `server/discover` dan setiap permintaan seterusnya membawa `2026-07-28`
  dalam `_meta`. Gunakannya sebagai perlindungan CI.
- `Exercise.tryTool()` dan `tryResources()` memulangkan `Outcome`:
  `unsupported` apabila rakan tidak mengiklankan keupayaan atau menyenaraikan alat
  (tiada apa-apa dihantar), `failed` apabila permintaan telah dihantar dan gagal, atau `ok`.
- `NegotiationException` mempunyai satu subkelas bagi setiap hasil dasar:
  `DowngradeRefused`, `NoMutualVersion`, `ModernPeer`, `PermissionDenied`,
  `PeerUnavailable`, dan `SilentDowngrade`. Ujian mengesahkan jenis, bukan sekadar
  bahawa sesuatu telah gagal.

### Cara trafik wayar direkodkan

Kedua-dua klien SDK menerima pengangkutan yang anda bina dan berikan kepadanya. Klien moden
`McpClientTransport` mempunyai satu kaedah, `exchange()`, jadi `RecordingTransport`
merekodkan setiap permintaan sebelum menyerahkannya kepada pengangkutan sebenar, dan
merekodkan setiap mesej yang diterima. `RecordingLegacyTransport` melakukan
perkara yang sama untuk klien legasi `sendMessage()` dan `connect()` kaedah.

Setiap mesej yang dihantar oleh klien melalui pembalut itu, jadi senarai kaedah yang dihantar
adalah lengkap. Apabila ujian mengesahkan bahawa klien menghantar tepat
`server/discover`, `tools/list`, dan `tools/call`, ini membuktikan bahawa tiada
`initialize` yang dihantar. Rakan tidak perlu bekerjasama.

## Perkara yang dibuktikan oleh setiap ujian

Nama ujian dipaparkan sebagai `Class.method`. Setiap kelas mencerminkan kelas Python
dalam [`test_migration.py`](../../../../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/test_migration.py) yang namanya berakhir dengan
`Tests` dan bukannya `Test`. Contohnya, `StdioCompatibilityTest` mencerminkan
`StdioCompatibilityTests`.

<!-- markdownlint-disable MD013 -->
| Ujian | Perkara yang dibuktikan | Peraturan |
| --- | --- | --- |
| `StdioCompatibilityTest.discoverSuccessRunsModern` | Terhadap rakan moden, klien ketat merundingkan `2026-07-28`. Klien menghantar tepat `server/discover`, `tools/list`, `tools/call`, jadi tiada `initialize`. `structuredContent` sepadan dengan `outputSchema`, dan `requireModern()` lulus. | Klien dwiera "**SEPATUTNYA** membuat prob dengan `server/discover` sebelum menghantar sebarang permintaan lain" ([stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)) |
| `StdioCompatibilityTest.unsupportedVersionErrorRetriesWithoutFallback` | A `-32022` yang menyenaraikan `2026-07-28` menyebabkan SDK mencuba semula `server/discover` sekali. Hasilnya ialah moden, tanpa sandaran, walaupun legasi dibenarkan. Menggunakan pengangkutan stub. | "Klien **SEPATUTNYA** memilih versi yang disokong bersama daripada `supported` senarai dan mencuba semula permintaan" ([pensaizan versi](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#protocol-version-negotiation)) |
| `StdioCompatibilityTest.noMutualVersionNeverFallsBack` | A `-32022` yang hanya menyenaraikan `2099-01-01` melontarkan `NoMutualVersion`, walaupun legasi dibenarkan. Menggunakan stub. | Pensaizan versi: "atau memaparkan ralat kepada pengguna jika tiada versi yang serasi"; stdio: "Jangan **beralih** kepada `initialize`" |
| `StdioCompatibilityTest.otherModernErrorsNeverFallBack` | `-32020` dan `-32021` melontarkan `ModernPeer`. Menggunakan stub. | "ralat JSON-RPC moden yang dikenali ... mengenal pasti pelayan moden" ([pensaizan versi](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#backward-compatibility-with-initialization-based-versions)) |
| `StdioCompatibilityTest.unrecognizedLegacyRepliesFallBackWhenAllowed` | `-32601`, `-32602`, `-32000`, dan `{}` semuanya beralih kepada `initialize` pada `2025-11-25` apabila legasi dibenarkan. Jejaknya ialah `server/discover`, `initialize`, `notifications/initialized`, `tools/list`, dan `requireModern()` menolaknya sebagai `legacy`. | "Sandaran **TIDAK BOLEH** bergantung pada satu kod ralat tertentu" (stdio) |
| `StdioCompatibilityTest.silentPeerTimesOutThenFallsBackWhenAllowed` | Tiada balasan dalam tamat masa prob 1 saat menyebabkan sandaran apabila dibenarkan. Klien ketat melontarkan `DowngradeRefused` ("tiada balasan kepada penemuan pelayan/dalam 1s") sebaliknya. | "tidak memberi respons dalam tempoh tamat masa yang munasabah: pelayan itu legasi" (stdio) |
| `StdioCompatibilityTest.deadPeerFailsWithinTheBound` | Rakan yang senyap atau menghantar data rosak melontarkan `PeerUnavailable` dalam masa 7 saat, walaupun selepas sandaran. Jejak kekal `unproven`. | Amalan: hadkan setiap tempoh menunggu |
| `SilentDowngradeTest.clientRequiringModernFailsLoudlyOnOldPeer` | Klien ketat terhadap `legacy_peer` (`-32601` dan `-32000`) melontarkan `DowngradeRefused` dengan mesej "penemuan pelayan/gagal dengan -32601 (Kaedah tidak ditemui). Rakan itu mungkin pelayan 2025-11-25, tetapi klien ini memerlukan 2026-07-28 dan tidak akan beralih kepada initialize." Hanya `server/discover` yang dihantar. | Klien moden terhadap pelayan legasi: "Pada stdio, klien **SEPATUTNYA** menghantar `server/discover` terlebih dahulu untuk gagal secara deterministik; klien kemudian memaparkan ralat yang boleh ditindaklanjuti kepada pengguna" ([pensaizan versi](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#compatibility-matrix)) |
| `SilentDowngradeTest.sdkPinnedModeSkipsTheProbeSoTheTraceGuardCatchesIt` | Klien moden asas, tanpa prob, menghantar `tools/call` kepada `legacy_peer`. Rakan menjalankannya mengikut peraturan 2025, dan SDK memulangkan ramalan tanpa ralat. Hanya `requireModern()` mengesan: "jejak menunjukkan tidak terbukti: permintaan telah dijawab, tetapi jabat tangan atau penemuan tidak berjaya". | "membuat prob masih **DISARANKAN**: sesetengah pelayan legasi ... akan memproses kaedah yang era pelaksanaannya tidak jelas (seperti `tools/call`) mengikut semantik legasi" (stdio) |
| `SilentDowngradeTest.legacyClientIsADeliberateChoice` | Klien legasi SDK menghantar `initialize` dan `notifications/initialized` serta menerima `2025-11-25`. Anda hanya mendapat 2025 dengan memilih pakej itu. `requireModern()` tetap menolak jejak sebagai `legacy`. | Amalan: jadikan penurunan taraf pilihan yang jelas |
| `SilentDowngradeTest.traceGuardRejectsMixedEras` | Jejak yang menunjukkan kedua-dua `server/discover` dan `initialize` berjaya membuktikan `conflict`, dan `requireModern()` menolaknya. | Amalan: pengawal jejak makmal |
| `PermissionTest.permissionErrorOnTheProbeNeverFallsBack` | `-32010` pada prob (`--guard-discover`) melontarkan `PermissionDenied`, walaupun legasi dibenarkan. | Penyimpangan sengaja makmal daripada maksud literal spesifikasi; lihat [Tentukan masa untuk beralih kepada sandaran](../../README.md#decide-when-to-fall-back) |
| `PermissionTest.permissionErrorOnACallFailsWithoutDowngrading` | Tanpa token itu, era kekal moden dan `get_forecast` ialah `failed` dengan "Ralat JSON-RPC -32010: Kebenaran ditolak: tetapkan WEATHER_TOKEN". `requireModern()` tetap lulus. | Amalan: betulkan kelayakan, jangan sesekali menurunkan taraf |
| `PermissionTest.http401And403NeverTriggerDowngrade` | HTTP 401 dan 403 pada prob melontarkan `PermissionDenied`, dan hanya `server/discover` dihantar. SDK `McpHttpStatusException` mengekalkan `WWW-Authenticate` cabaran (`resource_metadata=` atau `insufficient_scope`). | Amalan: 401 dan 403 berpunca daripada [pengesahan](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization), bukan pensainan versi |
| `PermissionTest.httpEmpty400FallsBackOnlyWhenAllowed` | Respons 400 kosong menyebabkan klien ketat melontarkan ralat `DowngradeRefused`. Apabila mod legasi dibenarkan, klien HTTP legasi beralih ke URL yang sama, dan `get_forecast` berfungsi tanpa sebarang bukti kelayakan. Itulah sebabnya pilihan sandaran perlu diaktifkan secara opt-in. | "Pada `400 Bad Request`, klien **SEPATUTNYA** memeriksa isi respons sebelum beralih kepada sandaran"; "Jika isi respons kosong atau bukan ralat JSON-RPC moden yang dikenali, beralih kepada `initialize`" ([HTTP Boleh Alir](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#backward-compatibility)) |
| `OutputSchemaTest.structuredContentMatchesTheOutputSchema` | Sah `structuredContent` adalah `ok` dalam kedua-dua era. | "Pelayan **MESTI** menyediakan hasil berstruktur yang mematuhi skema ini" ([alat](https://modelcontextprotocol.io/specification/2026-07-28/server/tools#output-schema)) |
| `OutputSchemaTest.structuredContentThatBreaksTheSchemaIsRejected` | Dengan `--bad-output`, klien moden memulangkan kandungan yang tidak baik tanpa pemeriksaan, maka `Exercise` mengesahkannya dan melaporkan `failed` ("Invalid structured content: ..."). Klien legasi menolaknya sendiri ("Tool call result validation failed"). Kandungan yang tidak baik itu dihantar melalui rangkaian, jadi alat tersebut memang dijalankan. | "Klien **SEPATUTNYA** mengesahkan hasil berstruktur berdasarkan skema ini" (alat) |
| `UnsupportedFeatureTest.unsupportedFeatureIsReportedNotFailed` | Dalam kedua-dua era, `resources` dan `get_alerts` alat `unsupported`Selepas bersambung, satu-satunya permintaan yang dihantar ialah `tools/list`; kedua-dua `resources/list` mahupun `tools/call` tidak dihantar. | Amalan: sokongan tidak disokong dan kegagalan memerlukan pembetulan berbeza; lihat [Tidak disokong bukan gagal](../../README.md#unsupported-isnt-failed) |
| `TraceTest.committedTracesProveOldAndNew` | Pengawal jejak Java sepadan dengan pengawal Python untuk transkrip dalam `../python/traces`: `before` ialah `legacy` pada `2025-11-25`, `after` lulus `requireModern()` tanpa `initialize`, dan `fallback` ialah `legacy` selepas `-32601` balasan siasatan. | Amalan: semak setiap bahasa menggunakan satu transkrip |
<!-- markdownlint-enable MD013 -->

## Tingkah laku SDK yang diperhatikan

Ini diperoleh daripada larian ujian pada 2026-12-05 dengan Java SDK 2.2.0, JDK
25.0.5.1+2, Maven 3.9.11 dan Python 3.13.14 pada Windows.

- **Tiada sandaran automatik.** Klien moden tidak pernah menghantar `initialize`, dan
  anda tidak boleh mengubah senarai versinya: kaedah `protocolVersions()` pembina
  bersifat peribadi kepada pakej (`McpClient.java` L165), dan senarai itu secara lalai ditetapkan kepada
  `[2026-07-28]` (L91). Klien legasi sentiasa menghantar `initialize`. Untuk
  menyokong kedua-dua era, kod anda memilih klien, seperti yang `Negotiator` dilakukan juga.
- **Tiada siasatan automatik.** Klien moden memanggil `server/discover` hanya apabila
  anda memanggilnya `discover()`. Tanpanya, panggilan kepada rakan lama mungkin berjaya
  secara senyap, seperti yang `sdkPinnedModeSkipsTheProbeSoTheTraceGuardCatchesIt` ditunjukkan.
- **Ketiadaan `resultType` dikira sebagai `complete`.** Balasan 2025 tidak mempunyai
  `resultType`, dan klien moden menerimanya. README Java
  [lesson 18](../../../18-multi-round-trip/solution/java/README.md#what-the-java-sdk-does-and-doesnt-do-here)
  menerangkan jurang yang sama.
- **Balasan `{}` dinyahkod sebagai `DiscoverResult`.** SDK mengisi nilai lalai
  dan mencatat amaran. `Negotiator` memeriksa balasan mentah untuk
  `supportedVersions`, jadi `{}` dikira sebagai legasi.
- **Klien moden tidak memeriksa `outputSchema`.** `Exercise` mengesahkan
  `structuredContent` dengan pengesahnya sendiri dalam SDK `JsonSchemaValidator`
  (`McpJsonDefaults.getSchemaValidator()`).
- **Klien legasi memeriksa `outputSchema`** apabila anda mengaktifkan
  `enableCallToolSchemaCaching(true)`. Kemudian ia melontarkan
  `IllegalArgumentException` ("Tool call result validation failed"). Dengan
  cache diaktifkan, ia turut menghantar `tools/list` di dalam `initialize()`, sebab itulah
  jejak sandaran berakhir dengan `tools/list`.
- **`-32022` dicuba semula sekali** dengan versi pertama daripada versi klien yang
  senarai `supported` ralat itu mengandungi. Jika tidak, klien melontarkan
  `McpException`. `-32021` tiba sebagai `McpMissingClientCapabilityException`,
  subkelas bagi `McpException`.
- **Ralat HTTP mengekalkan butirannya.** `McpHttpStatusException` mempunyai
  `statusCode()`, `headers()`, dan `body()`, jadi anda boleh membaca
  `WWW-Authenticate` cabaran dan memulakan aliran pengesahan.
- **Pengangkutan stdio moden menggugurkan baris yang bukan JSON-RPC**, jadi
  rakan yang mengeluarkan data sampah kelihatan seperti rakan yang senyap: siasatan berakhir dengan
  `McpTimeoutException`.
- **Sandaran stdio memulakan semula rakan.** Kedua-dua klien tidak berkongsi
  pengangkutan, jadi klien legasi memulakan proses baharu. Melalui HTTP, ia
  menggunakan semula URL.

## Perkara yang dijangka tidak disokong

Ini ialah perkara yang tidak ditawarkan oleh Java SDK 2.2.0. Ujian menganggapnya sebagai
perkara yang dijangka, bukan kegagalan:

- **Mod dua era automatik.** Kaedah Python `mode="auto"` dan TypeScript
  `versionNegotiation: { mode: 'auto' }` tidak mempunyai padanan Java;
  buktinya terdapat dalam [Tingkah laku SDK yang diperhatikan](#observed-sdk-behavior). Jadi
  kaedah Python `test_sdk_auto_mode_downgrades_on_a_bare_401` tidak mempunyai padanan Java
  : tiada mod automatik untuk menurunkan taraf.
- **Memilih versi protokol pada klien moden.**
- **Pengesahan skema output pada klien moden.** `Exercise` melakukannya.
- **Menolak `resultType`.** Hasil yang dinyahkod tidak menyatakan
  sama ada medan itu tiada, jadi pengawal jejak ialah satu-satunya pemeriksaan.
- **Sambungan, termasuk Tasks.** Lihat
  [kad](../../cards/java.md#tier-and-extensions).

## SDK rasmi, bukan LangChain4j

Suite ini menggunakan `io.modelcontextprotocol.sdk:mcp`, SDK Java rasmi pada
senarai [SDK](https://modelcontextprotocol.io/docs/sdk). LangChain4j bukan
SDK MCP rasmi, dan sampel LangChain4j tidak menunjukkan pematuhan pada 2026-07-28.
Spring AI 2.1.0 dibina berasaskan SDK rasmi, tetapi kekal menggunakan protokol
legasi melainkan anda menetapkan `protocol: MODERN`; lihat
[kad](../../cards/java.md#choose-the-library).

## BELUM DISAHKAN

- **CI sampel.** Folder ini didaftarkan dalam `.github/samples.json`, dan
  `python .github/scripts/samples_ci.py --run` lulus secara setempat (19 ujian).
  Ia belum dijalankan dalam GitHub Actions. Kerja Maven memerlukan Python pada
  runner untuk memulakan rakan.
- **macOS dan Linux.** Hanya Windows yang telah diuji. Rakan dan tamat masa tidak
  bergantung pada OS, tetapi baris log mungkin berbeza.
- **Spring AI `protocol: MODERN`.** Suite ini menggunakan SDK secara langsung.
- **`-32022`, `-32020`, dan `-32021` daripada rakan sebenar.** Tiada rakan beku menghantar
  mesej tersebut, jadi ujian ini menggunakan pengangkutan stub.
- **Ralat HTTP 5xx, 405, 3xx dan tamat masa HTTP.** `Negotiator` menganggapnya sebagai suatu
  gangguan (`PeerUnavailable`), tetapi tiada rakan beku menghantarnya, jadi tiada ujian
  yang meliputinya.
- **Baris data sampah dalam jejak.** Pengangkutan stdio moden menggugurkannya
  sebelum `RecordingTransport` melihatnya, jadi jejak itu tidak dapat menunjukkannya.
- **`modern_peer.py`.** Ia memerlukan Python SDK. Suite ini menggunakan
  pustaka standard `auth_error_peer.py` dengan token sebagai rakan moden, jadi
  anda tidak perlu memasang apa-apa untuk Python.
- **Pemeriksaan Python yang lain.** `RegistrationTests` memeriksa pendaftaran pelayan Python
  `x-mcp-header` , dan
  `test_fresh_captures_match_the_committed_traces` merakam semula transkrip
  dengan Python SDK. Suite ini hanya untuk klien dan tidak mempunyai kedua-duanya.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan perkhidmatan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Walaupun kami berusaha untuk ketepatan, sila ambil maklum bahawa terjemahan automatik mungkin mengandungi kesilapan atau ketidaktepatan. Dokumen asal dalam bahasa asalnya harus dianggap sebagai sumber yang sahih. Untuk maklumat penting, terjemahan oleh manusia profesional adalah disyorkan. Kami tidak bertanggungjawab terhadap sebarang salah faham atau salah tafsir yang timbul daripada penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->