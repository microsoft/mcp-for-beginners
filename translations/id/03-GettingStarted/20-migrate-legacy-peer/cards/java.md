# Kartu migrasi Java

> Pelajaran ini menargetkan [spesifikasi MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Gunakan kartu ini untuk memindahkan peer MCP Java dari revisi 2025-11-25 ke
2026-07-28. Kartu ini hanya mencakup kesetaraan fitur inti dan tidak memiliki latihan ekstensi.

## Pilih pustaka

- **SDK resmi.** Gunakan MCP Java SDK 2.2.0 (`io.modelcontextprotocol.sdk:mcp`).
  API 2026-07-28 tersedia di `io.modelcontextprotocol.modern.server` (titik
  masuk `McpServer`) dan `io.modelcontextprotocol.modern.client` (titik masuk
  `McpClient`). Yang lama `io.modelcontextprotocol.server` dan
  `io.modelcontextprotocol.client` paket tidak berubah dan tetap menggunakan
  revisi yang lebih lama. Anda memilih protokol dengan memilih paket. Lihat
  [catatan rilis 2.2.0](https://github.com/modelcontextprotocol/java-sdk/releases/tag/v2.2.0)
  dan
  [panduan server modern](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/docs/server-modern.md).
- **Spring AI 2.1.0.** Pilih protokol modern secara eksplisit. Tanpa pengaturan
  , server atau koneksi tetap menggunakan protokol lama:
  - Server: `spring.ai.mcp.server.protocol=MODERN`. Lihat
    [MCP 2026-07-28 ("Modern") Servers](https://github.com/spring-projects/spring-ai/blob/v2.1.0/spring-ai-docs/src/main/antora/modules/ROOT/pages/api/mcp/mcp-modern-server-boot-starter-docs.adoc).
  - Klien: tetapkan `protocol: MODERN` pada setiap
    `spring.ai.mcp.client.streamable-http.connections.<name>` titik masuk. Lihat
    [MCP 2026-07-28 ("Modern") Connections](https://github.com/spring-projects/spring-ai/blob/v2.1.0/spring-ai-docs/src/main/antora/modules/ROOT/pages/api/mcp/mcp-client-boot-starter-docs.adoc).
- **LangChain4j** bukan SDK MCP resmi. Daftar
  [SDK](https://modelcontextprotocol.io/docs/sdk) mencantumkan
  `modelcontextprotocol/java-sdk` untuk Java. Contoh LangChain4j tidak menunjukkan kesesuaian dengan
  2026-07-28.

## Stateless lama bukan stateless Juli

Server stateless lama milik SDK (`McpStatelessSyncServer` dengan
`HttpServletStatelessServerTransport`) menggunakan 2025-11-25 dan revisi sebelumnya
. Menjalankannya tanpa sesi tidak menjadikannya server 2026-07-28.
Catatan rilis 2.2.0 menempatkan protokol baru dalam paketnya sendiri "untuk
membedakan protokol 'modern, stateless' ini dari
implementasi 'lama, stateless'".

## Perubahan yang terjadi

- Tidak ada `initialize` jabat tangan. Server modern menolak `initialize`
  dengan kesalahan versi yang tidak didukung. Klien memanggil `server/discover`, atau langsung mengirim
  permintaan.
- Setiap permintaan membawa versi protokol, kapabilitas klien, dan info klien
  di dalam `_meta`. Amplop yang tidak ada menghasilkan Invalid Params (`-32602`), sedangkan
  versi yang tidak didukung menghasilkan `-32022`.
- Tidak ada `Mcp-Session-Id` header. Status berada dalam handle yang diterbitkan server
  dan terikat pada pemanggil.
- Klien HTTP mengirim `Mcp-Method` dan `Mcp-Name`, lalu server memeriksanya
  terhadap isi permintaan (`-32020` jika tidak cocok).
- Permintaan yang dimulai server digantikan oleh permintaan multi-putaran:
  server mengembalikan hasil dengan `resultType: "input_required"`. Roots,
  sampling, dan logging telah
  [dihentikan](https://modelcontextprotocol.io/specification/2026-07-28/deprecated).
  Lihat
  [catatan perubahan](https://modelcontextprotocol.io/specification/2026-07-28/changelog).

## Tingkat dan ekstensi

Java berada di Tingkat 2 pada [daftar SDK](https://modelcontextprotocol.io/docs/sdk).
Halaman [tingkat SDK](https://modelcontextprotocol.io/community/sdk-tiers) menyatakan
SDK Tingkat 2 "dipelihara secara aktif dan sedang berupaya mencapai dukungan spesifikasi penuh". Tingkat tidak pernah menjamin dukungan ekstensi: halaman yang sama menyatakan
bahwa ekstensi protokol seperti Tasks "tidak diwajibkan untuk tingkat mana pun". Java SDK
2.2.0 mencantumkan Tasks sebagai "Belum Didukung" untuk
server
[dan mencantumkan "Ekstensi, termasuk Tasks" untuk](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/docs/server-modern.md#not-yet-supported)
klien
[.](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/docs/client-modern.md#not-yet-supported).
Jangan menyatakan dukungan ekstensi Java berdasarkan kartu ini.

## Jalankan pemeriksaan kesetaraan

Port Java dari
[pelajaran inti stateless](../../17-stateless-core/solution/java/README.md) menjalankan
pengujian netral bahasa yang sama dengan solusi Python, TypeScript, dan C# .
Gunakan Temurin JDK 25.0.5.1+2, Maven 3.9.x, dan Python 3.13.17. Dari
`03-GettingStarted\17-stateless-core\solution\java`:

```powershell
mvn -B -ntp clean verify
python -W error ..\..\test_protocol.py -- java -jar target\server.jar
python -W error ..\..\test_transcript.py -- java -jar target\server.jar
```

Hasil yang diharapkan:

- **Maven:** `Tests run: 3, Failures: 0, Errors: 0, Skipped: 0`.
- **Pengujian protokol:** `Ran 5 tests` dan `OK`.
- **Pengujian transkrip:** `Ran 1 test` dan `OK`. Pengujian memutar ulang kesembilan langkah
  dalam transkrip wire bersama.

Pemeriksaan ini mencakup discovery, amplop per permintaan dan kesalahan versi,
petunjuk cache dengan urutan alat tetap, serta handle yang terikat pada pemanggil di antara
dua replika. Pemeriksaan ini tidak mencakup permintaan multi-putaran,
`subscriptions/listen`, resource, atau ekstensi apa pun.

## Jalankan latihan peer lama

Latihan [peer lama Java](../solution/java/README.md) menghubungkan klien modern dan lama SDK 2.2.0 ke peer Python beku yang sama seperti pada solusi Python
dan memeriksa wire. Gunakan JDK dan Maven yang sama, serta Python 3.10 atau
yang lebih baru sebagai
berikut `python`. Dari
`03-GettingStarted\20-migrate-legacy-peer\solution\java`:

```powershell
mvn -B -ntp verify
```

Hasil yang diharapkan `Tests run: 19, Failures: 0, Errors: 0, Skipped: 0`. Pengujian
mengamati hal berikut pada SDK 2.2.0:

- **Tidak ada fallback otomatis.** Klien modern tidak pernah mengirim
  `initialize`, sedangkan klien lama selalu mengirimnya. Memilih paket berarti
  memilih era, jadi solusi hanya melakukan fallback jika Anda memilihnya.
- **Klien modern tidak melakukan pemeriksaan sendiri.** Panggil `discover()` terlebih dahulu.
  Tanpanya, sebuah `tools/call` ke peer 2025-11-25 berhasil tanpa kesalahan,
  karena klien menganggap ketiadaan `resultType` sebagai kondisi lengkap. Hanya trace
  yang dapat mendeteksinya.
- **Klien modern tidak memvalidasi `structuredContent`** terhadap
  `outputSchema`. Solusi memvalidasi dengan
  `JsonSchemaValidator`SDK. Klien lama hanya memvalidasi jika Anda memanggil
  `enableCallToolSchemaCaching(true)`.
- **HTTP 401 dan 403 diterima sebagai `McpHttpStatusException`** dengan status,
  header, dan isi, sehingga `WWW-Authenticate` challenge tetap utuh. Solusi
  tidak pernah mengirim `initialize` setelahnya.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan layanan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Meskipun kami berupaya untuk mencapai akurasi, harap diketahui bahwa terjemahan otomatis mungkin mengandung kesalahan atau ketidakakuratan. Dokumen asli dalam bahasa aslinya harus dianggap sebagai sumber yang sah. Untuk informasi penting, disarankan menggunakan terjemahan profesional oleh manusia. Kami tidak bertanggung jawab atas kesalahpahaman atau penafsiran yang keliru yang timbul dari penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->