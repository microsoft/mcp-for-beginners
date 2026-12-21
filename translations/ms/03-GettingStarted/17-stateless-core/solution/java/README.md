# Teras tanpa keadaan dengan Java

> Pelajaran ini menyasarkan [spesifikasi MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Pelajari penemuan, metadata bagi setiap permintaan, pemegang eksplisit dan
keizinan merentas replika dengan SDK Java MCP rasmi. Baca
[pelajaran dan amaran identiti setempat sahaja](../../README.md) sebelum menjalankan mod HTTP
.

Port ini hanya menggunakan API moden SDK, `io.modelcontextprotocol.modern`. Ia
tidak menggunakan `io.modelcontextprotocol.server` legasi dan
`io.modelcontextprotocol.client` pakej atau Spring. Tingkah lakunya seperti penyelesaian Python,
TypeScript dan C# , serta lulus ujian neutral bahasa yang sama.

## Prasyarat dan persediaan

Gunakan Eclipse Temurin JDK 25.0.5.1+2, Apache Maven 3.9.x dan Python 3.13.17 untuk
pelaksana ujian pustaka standard. Dalam direktori ini:

```powershell
mvn -B -ntp clean verify
```

Ini dikompil dengan `--release 25`, menjalankan tiga ujian JUnit dan membina dua
fail JAR boleh jalan: `target\server.jar` dan `target\client.jar`. Kompilasi menganggap
amaran sebagai ralat.

Versi yang ditetapkan ialah:

- `io.modelcontextprotocol.sdk:mcp` 2.2.0 (`mcp-core` serta pemeta JSON Jackson 3
  mapper).
- `tomcat-embed-core` 11.0.29, bekas servlet yang menjalankan SDK
  `HttpServletMcpTransport`.
- `slf4j-simple` 2.0.20, yang mencatat log ke stderr supaya STDIO kekal bersih.
- JUnit 6.1.3.

SDK itu sendiri membawa masuk `reactor-core` 3.9.0-RC1, iaitu versi yang
`mcp-core` 2.2.0 isytiharkan. Contoh ini tidak mengatasinya.

Fail sumber berada dalam `src\main\java\com\microsoft\mcp\sample\stateless\`:

- `BasketTools.java` mempunyai dua alat dan stor bakul yang dikongsi:
  pemegang yang dikeluarkan pelayan dan terikat kepada pemanggil, tempoh luput 300 saat dan
  had 100 bakul.
- `StatelessServer.java` menjalankan satu SDK `McpServer` melalui STDIO, atau dengan `--http`
  menjalankan dua replika Tomcat di belakang gerbang.
- `LocalBoundary.java` ialah penapis servlet dengan pemeriksaan Origin, Host dan
  token pengajaran. Ia menyerahkan pemanggil kepada SDK melalui konteks
  pengangkutan.
- `Gateway.java` ialah gerbang HTTP round-robin yang menambah pengepala `X-Replica` kepada
  setiap respons.
- `StatelessClient.java` ialah klien SDK: penemuan,
  ujian versi tidak disokong, petunjuk cache dan pemegang yang meneruskan kerja pada replika lain.

## Jalankan

```powershell
java -jar target\client.jar
```

Klien melancarkan `target\server.jar` melalui STDIO dan mencetak:

```text
Discovered 2026-07-28: complete
Unsupported version rejected: -32022
Cache hints: ttlMs=0, cacheScope=private
Created on stdio; continued on stdio
Documents: guide
```

Klien menetapkan semakan dan melakukan penemuan sebenar, tanpa sandaran legasi.
sandaran.

Untuk HTTP, biarkan pelayan ini terus berjalan:

```powershell
java -jar target\server.jar --http
```

Ia mencetak `{"url":"http://127.0.0.1:8017/mcp"}`. Gunakan `--port 0` untuk memilih port
yang tersedia. Dalam terminal lain:

```powershell
java -jar target\client.jar --url http://127.0.0.1:8017/mcp
```

Jangkakan `Created on A; continued on B` (atau `B` kemudian `A`) dan
`Documents: guide`. Hentikan pelayan dengan Ctrl+C.

## Sahkan

```powershell
mvn -B -ntp clean verify
python -W error ..\..\test_protocol.py -- java -jar target\server.jar
python -W error ..\..\test_transcript.py -- java -jar target\server.jar
$inspector = "@modelcontextprotocol/inspector@2.18.0"
npx --yes $inspector --cli --protocol-era modern --transport stdio `
  --method tools/list java -jar target\server.jar
npx --yes $inspector --cli --protocol-era modern --transport stdio `
  --method tools/call --tool-name create_basket java -jar target\server.jar
```

Jangkakan:

- **Maven:** `Tests run: 3, Failures: 0, Errors: 0, Skipped: 0`.
- **Ujian protokol:** lima ujian lulus.
- **Ujian transkrip:** satu ujian lulus yang memainkan semula kesemua sembilan langkah
  transkrip wayar yang dikongsi.
- **Pemeriksa:** dua alat disenaraikan, mengikut turutan: `create_basket` kemudian
  `add_document`.

Ujian melancarkan dan menghentikan pelayan mereka sendiri. Sumber asal API dan had
bukti terdapat dalam [pelajaran](../../README.md#inspector-and-source-provenance).

## Perkara yang dilakukan dan tidak dilakukan oleh SDK Java di sini

SDK mengendalikan teras protokol. Contoh ini bergantung padanya untuk:

- `server/discover` dan sampul bagi setiap permintaan. Permintaan tanpa `_meta` sampul
  `_meta` mendapat Invalid Params (`-32602`). Versi yang tidak disokong mendapat
  `-32022`, dengan versi yang disokong disenaraikan dalam `data.supported`.
- Petunjuk cache. `ToolsFeature.ofSync` lalai `tools/list` kepada `ttlMs=0` dan
  `cacheScope=private`. Repositori mengembalikan alat dalam turutan tetap.
- Memeriksa bahawa `Mcp-Method` dan pengepala `Mcp-Name` sepadan dengan isi, dengan
  `-32020` jika tidak sepadan.
- Mengesahkan hujah alat dan hasil berstruktur berdasarkan skema input
  dan output setiap alat.
- Pemeriksaan pengepala Host melalui `DefaultServerTransportSecurityValidator`.
- Melalui HTTP, tiada pengepala sesi. Setiap permintaan dikendalikan secara berasingan, jadi
  gerbang boleh menghantarnya kepada mana-mana replika.

Contoh ini melaksanakan sendiri beberapa perkara, dan beberapa bahagian belum dilaksanakan:

- **Pengesahan Origin.** Pelajaran ini hanya menerima `http` Origin untuk
  `localhost` atau `127.0.0.1`; Origin kosong dan bukan gelung balik menerima 403.
- **Identiti pemanggil.** Pemetaan token pembawa kepada pemanggil ialah kod contoh dan
  hanya menerima dua token pengajaran setempat yang didokumenkan. SDK menyediakan
  `contextExtractor` cangkuk yang menyerahkan pemanggil kepada alat. Melalui STDIO, tiada
  pengepala, jadi pemanggil ialah `local-process`.
- **Ujian versi tidak disokong.** Klien SDK sentiasa menghantar versi protokolnya sendiri
  Klien membina sampul `1900-01-01` permintaan secara manual dan
  menghantarnya melalui kaedah `exchange` pengangkutan SDK.
- **Replika dan gerbang.** Kedua-dua replika berjalan dalam satu JVM dan berkongsi stor bakul
  serta kunci yang mengunci keadaan permintaan berbilang perjalanan pergi balik. Kumpulan
  proses berasingan memerlukan pangkalan data dan kunci kongsi yang dikonfigurasikan. Gerbang
  ialah kod contoh, bukan sebahagian daripada SDK.
- **Tidak diuji.** Permintaan berbilang perjalanan pergi balik (`input_required`),
  `subscriptions/listen`, dan sumber disokong oleh SDK tetapi tidak digunakan
  dalam pelajaran ini, jadi ujian tidak memeriksanya.
- **Tidak disokong.** Sambungan Tasks tidak disokong oleh SDK Java 2.2.0
  ([pelayan](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/docs/server-modern.md#not-yet-supported),
  [klien](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/docs/client-modern.md#not-yet-supported)).
  Contoh ini tidak mendakwa menyokong sambungan tersebut.
- **Kestabilan API.** API moden mungkin berubah dalam keluaran kecil sehingga versi 3.0.
- **Direktori sementara.** Tomcat mencipta direktori sementara kosong di bawah
  `%TEMP%\mcp-for-beginners-17-java`. Anda boleh memadamnya selepas dijalankan.

## Perbezaan migrasi

Berikut ialah perubahan daripada pelayan Java yang ditulis untuk semakan 2025-11-25.
Sumber:
[nota keluaran Java SDK 2.2.0](https://github.com/modelcontextprotocol/java-sdk/releases/tag/v2.2.0),
[CHANGELOG](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/CHANGELOG.md),
[MCP Server (2026-07-28)](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/docs/server-modern.md),
[MCP Client (2026-07-28)](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/docs/client-modern.md),
dan [log perubahan spesifikasi](https://modelcontextprotocol.io/specification/2026-07-28/changelog).
Untuk perubahan API dalam barisan 2.x, lihat
[MIGRATION-2.0.md](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/MIGRATION-2.0.md).

- **Memilih API.** Pelayan dari era 2025-11-25 menggunakan
  `io.modelcontextprotocol.server.McpServer`. Pelayan ini menggunakan
  `io.modelcontextprotocol.modern.server.McpServer`. Protokol dipilih dengan
  memilih pakej; tiada apa-apa yang bertukar secara automatik.
- **Jabat tangan.** Pertukaran `initialize` dan `notifications/initialized` telah
  digugurkan. Pelayan moden menolak `initialize` dengan ralat versi tidak disokong. Klien memanggil
  , atau menghantar permintaan secara langsung. `server/discover`Keupayaan dan versi
- **Perkara ini dirundingkan sekali bagi setiap sambungan. Kini.** setiap permintaan membawanya dalam
  , dan `_meta`
  (`io.modelcontextprotocol/protocolVersion`, `clientCapabilities`Sesi
  `clientInfo`).
- **Tiada.** pengepala dan tiada keadaan bagi setiap sesi. `Mcp-Session-Id` Pelayan tidak menghantar pengepala sesi. Keadaan disimpan dalam pemegang yang dikeluarkan pelayan
  dan terikat kepada pemanggil.
  Pengepala HTTP
- **Klien menghantar.** dan `Mcp-Method` , dan pelayan `Mcp-Name`menyemaknya dengan isi.
  Katalog
- **Spesifikasi yang didaftarkan pada pelayan digantikan dengan.** repositori yang anda laksanakan, seperti
  , dengan petunjuk `McpSyncToolRepository`cache.
  Permintaan pelayan kepada klien
- **Pensampelan, pemerolehan maklumat, akar dan ping.** digantikan dengan hasil
  . Akar, pensampelan dan pengelogan telah `input_required` ditamatkan penggunaannya.
  Pilihan tanpa keadaan legasi

yang disertakan dengan (`McpStatelessSyncServer` bukan protokol 2026-07-28. Ia masih
`HttpServletStatelessServerTransport`) menggunakan 2025-11-25 dan semakan yang lebih awal. Nota keluaran 2.2.0 menyatakan bahawa pakej moden
wujud “untuk membezakan protokol ‘moden, tanpa keadaan’ ini daripada pelaksanaan
‘legasi, tanpa keadaan’”. Jika anda menggunakan Spring AI 2.1.0, pilih mod
secara eksplisit; tetapan lalai legasi tidak menjadikan pelayan mematuhi
`MODERN` spesifikasi
2026-07-28.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan perkhidmatan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Walaupun kami berusaha untuk ketepatan, sila ambil maklum bahawa terjemahan automatik mungkin mengandungi kesilapan atau ketidaktepatan. Dokumen asal dalam bahasa asalnya harus dianggap sebagai sumber yang sahih. Untuk maklumat penting, terjemahan oleh manusia profesional adalah disyorkan. Kami tidak bertanggungjawab terhadap sebarang salah faham atau salah tafsir yang timbul daripada penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->