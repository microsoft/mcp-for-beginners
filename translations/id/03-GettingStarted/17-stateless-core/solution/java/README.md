# Inti stateless dengan Java

> Pelajaran ini menargetkan [spesifikasi MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Pelajari penemuan, metadata per permintaan, handle eksplisit, dan
otorisasi dengan SDK Java MCP resmi. Baca
[pelajaran dan peringatan identitas khusus lokal](../../README.md) sebelum menjalankan mode HTTP
saja.

Port ini hanya menggunakan API modern SDK, `io.modelcontextprotocol.modern`. Port ini
tidak menggunakan `io.modelcontextprotocol.server` lama dan
`io.modelcontextprotocol.client` paket atau Spring. Perilakunya seperti solusi Python,
TypeScript, dan C# serta lulus tes netral bahasa yang sama.

## Prasyarat dan penyiapan

Gunakan Eclipse Temurin JDK 25.0.5.1+2, Apache Maven 3.9.x, dan Python 3.13.17 untuk
runner pengujian pustaka standar. Di direktori ini:

```powershell
mvn -B -ntp clean verify
```

Ini dikompilasi dengan `--release 25`, menjalankan tiga tes JUnit, dan membangun dua
JAR yang dapat dijalankan: `target\server.jar` dan `target\client.jar`. Kompilasi memperlakukan
peringatan sebagai kesalahan.

Versi yang dipatok adalah:

- `io.modelcontextprotocol.sdk:mcp` 2.2.0 (`mcp-core` plus mapper JSON Jackson 3
  mapper).
- `tomcat-embed-core` 11.0.29, kontainer servlet yang menjalankan SDK
  `HttpServletMcpTransport`.
- `slf4j-simple` 2.0.20, yang mencatat ke stderr agar STDIO tetap bersih.
- JUnit 6.1.3.

SDK itu sendiri menyertakan `reactor-core` 3.9.0-RC1, yang merupakan versi
`mcp-core` yang dideklarasikan 2.2.0. Contoh ini tidak menggantinya.

File sumber berada di `src\main\java\com\microsoft\mcp\sample\stateless\`:

- `BasketTools.java` memiliki dua tool dan penyimpanan keranjang bersama:
  handle yang diterbitkan server dan terikat ke pemanggil, kedaluwarsa 300 detik, dan batas
  100 keranjang.
- `StatelessServer.java` menjalankan satu SDK `McpServer` pada STDIO, atau dengan `--http`
  menjalankan dua replika Tomcat di belakang gateway.
- `LocalBoundary.java` adalah filter servlet dengan pemeriksaan Origin, Host, dan
  token pengajaran. Filter ini meneruskan pemanggil ke SDK melalui konteks
  transport.
- `Gateway.java` adalah gateway HTTP round-robin yang menambahkan header `X-Replica` header
  ke setiap respons.
- `StatelessClient.java` adalah klien SDK: penemuan, probe versi yang tidak didukung, petunjuk cache, dan handle yang berlanjut di replika lain.
  adalah klien SDK: penemuan, probe versi yang tidak didukung, petunjuk cache, dan handle yang berlanjut di replika lain.

## Jalankan

```powershell
java -jar target\client.jar
```

Klien meluncurkan `target\server.jar` melalui STDIO dan mencetak:

```text
Discovered 2026-07-28: complete
Unsupported version rejected: -32022
Cache hints: ttlMs=0, cacheScope=private
Created on stdio; continued on stdio
Documents: guide
```

Klien menetapkan revisi dan melakukan penemuan sungguhan, tanpa fallback lama.
fallback.

Untuk HTTP, biarkan server ini tetap berjalan:

```powershell
java -jar target\server.jar --http
```

Server ini mencetak `{"url":"http://127.0.0.1:8017/mcp"}`. Gunakan `--port 0` untuk memilih
port yang bebas. Di terminal lain:

```powershell
java -jar target\client.jar --url http://127.0.0.1:8017/mcp
```

Harapkan `Created on A; continued on B` (atau `B` lalu `A`) dan
`Documents: guide`. Hentikan server dengan Ctrl+C.

## Verifikasi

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

Harapkan:

- **Maven:** `Tests run: 3, Failures: 0, Errors: 0, Skipped: 0`.
- **Tes protokol:** lima tes lulus.
- **Tes transkrip:** satu tes lulus yang memutar ulang kesembilan langkah
  transkrip wire bersama.
- **Inspektor:** dua tool yang tercantum, berurutan: `create_basket` lalu
  `add_document`.

Tes menjalankan dan menghentikan servernya sendiri. Asal-usul API dan batasan
bukti ada di [pelajaran](../../README.md#inspector-and-source-provenance).

## Hal yang dilakukan dan tidak dilakukan SDK Java di sini

SDK menangani inti protokol. Contoh ini mengandalkannya untuk:

- `server/discover` dan envelope per permintaan `_meta` . Permintaan tanpa
  `_meta` menghasilkan Invalid Params (`-32602`). Versi yang tidak didukung menghasilkan
  `-32022`, dengan versi yang didukung tercantum di `data.supported`.
- Petunjuk cache. `ToolsFeature.ofSync` nilai bawaan `tools/list` menjadi `ttlMs=0` dan
  `cacheScope=private`. Repositori mengembalikan tool dalam urutan tetap.
- Memeriksa apakah header `Mcp-Method` dan `Mcp-Name` cocok dengan body, dengan
  `-32020` jika tidak cocok.
- Memvalidasi argumen tool dan hasil terstruktur terhadap skema input
  dan output masing-masing tool.
- Pemeriksaan header Host melalui `DefaultServerTransportSecurityValidator`.
- Melalui HTTP, tanpa header sesi. Setiap permintaan ditangani sendiri, sehingga
  gateway dapat mengirimkannya ke replika mana pun.

Contoh ini menambahkan beberapa hal sendiri, dan beberapa bagian belum diimplementasikan:

- **Validasi Origin.** Pelajaran ini hanya menerima `http` Origin untuk
  `localhost` atau `127.0.0.1`; Origin kosong dan non-loopback menerima 403.
- **Identitas pemanggil.** Pemetaan token bearer ke pemanggil adalah kode contoh dan
  hanya menerima dua token pengajaran lokal yang didokumentasikan. SDK menyediakan
  `contextExtractor` hook yang meneruskan pemanggil ke tool. Melalui STDIO tidak ada
  header, jadi pemanggil adalah `local-process`.
- **Probe versi yang tidak didukung.** Klien SDK selalu mengirim versi protokolnya sendiri.
  Klien menyusun envelope permintaan `1900-01-01` dengan tangan dan
  mengirimkannya melalui metode `exchange` transport SDK.
- **Replika dan gateway.** Kedua replika berjalan dalam satu JVM dan berbagi penyimpanan keranjang
  serta kunci yang menyegel status permintaan multi-perjalanan bolak-balik. Sekumpulan
  proses terpisah memerlukan basis data dan kunci bersama yang dikonfigurasi. Gateway
  adalah kode contoh, bukan bagian dari SDK.
- **Tidak diuji.** Permintaan multi-perjalanan bolak-balik (`input_required`),
  `subscriptions/listen`, dan resource didukung SDK tetapi tidak digunakan
  dalam pelajaran ini, sehingga tes tidak memeriksanya.
- **Tidak didukung.** Ekstensi Tasks tidak didukung oleh SDK Java 2.2.0
  ([server](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/docs/server-modern.md#not-yet-supported),
  [klien](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/docs/client-modern.md#not-yet-supported)).
  Contoh ini tidak mengklaim dukungan ekstensi.
- **Stabilitas API.** API modern dapat berubah dalam rilis minor hingga 3.0.
- **Direktori sementara.** Tomcat membuat direktori sementara kosong di bawah
  `%TEMP%\mcp-for-beginners-17-java`. Anda dapat menghapusnya setelah menjalankan.

## Perbedaan migrasi

Berikut perubahan dari server Java yang ditulis untuk revisi 2025-11-25.
Sumber: catatan rilis
[catatan rilis Java SDK 2.2.0](https://github.com/modelcontextprotocol/java-sdk/releases/tag/v2.2.0),
[CHANGELOG](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/CHANGELOG.md),
[MCP Server (2026-07-28)](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/docs/server-modern.md),
[MCP Client (2026-07-28)](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/docs/client-modern.md),
dan [changelog spesifikasi](https://modelcontextprotocol.io/specification/2026-07-28/changelog).
Untuk perubahan API dalam lini 2.x, lihat
[MIGRATION-2.0.md](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/MIGRATION-2.0.md).

- **Memilih API.** Server dari era 2025-11-25 menggunakan
  `io.modelcontextprotocol.server.McpServer`. Server ini menggunakan
  `io.modelcontextprotocol.modern.server.McpServer`. Anda memilih protokol dengan
  memilih paket; tidak ada yang beralih secara otomatis.
- **Jabat tangan.** Pertukaran `initialize` dan `notifications/initialized` telah dihapus. Server modern menolak
  dengan kesalahan versi yang tidak didukung `initialize` kesalahan. Klien memanggil
  , atau langsung mengirim permintaan. `server/discover`, atau langsung mengirim permintaan.
- **Kapabilitas dan versi.** Ini dinegosiasikan sekali per koneksi. Sekarang
  setiap permintaan membawanya di `_meta`
  (`io.modelcontextprotocol/protocolVersion`, `clientCapabilities`, dan
  `clientInfo`).
- **Sesi.** Tidak ada `Mcp-Session-Id` header dan tidak ada status per sesi.
  Server tidak mengirim header sesi. Status disimpan dalam handle yang diterbitkan server
  dan terikat ke pemanggil.
- **Header HTTP.** Klien mengirim `Mcp-Method` dan `Mcp-Name`, dan server
  memeriksanya terhadap body.
- **Katalog.** Spesifikasi yang didaftarkan di server digantikan oleh
  repositori yang Anda implementasikan, seperti `McpSyncToolRepository`, dengan petunjuk cache
  petunjuk.
- **Permintaan server-ke-klien.** Sampling, elicitation, roots, dan ping
  digantikan oleh `input_required` hasil. Roots, sampling, dan logging
  sudah ditandai usang.

Opsi stateless lama (`McpStatelessSyncServer` dengan
`HttpServletStatelessServerTransport`) bukan protokol 2026-07-28. Opsi ini masih
menggunakan revisi 2025-11-25 dan sebelumnya. Catatan rilis 2.2.0 menyebutkan bahwa paket modern
ada "untuk membedakan protokol 'modern, stateless' ini dari implementasi
'legacy, stateless'". Jika Anda menggunakan Spring AI 2.1.0, pilih mode
`MODERN` secara eksplisit; nilai default legacy tidak membuat server menjadi sesuai dengan
2026-07-28.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan layanan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Meskipun kami berupaya untuk mencapai akurasi, harap diketahui bahwa terjemahan otomatis mungkin mengandung kesalahan atau ketidakakuratan. Dokumen asli dalam bahasa aslinya harus dianggap sebagai sumber yang sah. Untuk informasi penting, disarankan menggunakan terjemahan profesional oleh manusia. Kami tidak bertanggung jawab atas kesalahpahaman atau penafsiran yang keliru yang timbul dari penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->