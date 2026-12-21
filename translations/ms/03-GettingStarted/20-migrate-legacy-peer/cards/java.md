# Kad migrasi Java

> Pelajaran ini menyasarkan [spesifikasi MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Gunakan kad ini untuk memindahkan rakan MCP Java daripada semakan 2025-11-25 kepada
2026-07-28. Kad ini hanya merangkumi kesetaraan ciri teras dan tiada latihan sambungan.

## Pilih pustaka

- **SDK Rasmi.** Gunakan MCP Java SDK 2.2.0 (`io.modelcontextprotocol.sdk:mcp`).
  API 2026-07-28 terdapat dalam `io.modelcontextprotocol.modern.server` (titik
  kemasukan `McpServer`) dan `io.modelcontextprotocol.modern.client` (titik kemasukan
  `McpClient`). Legasi `io.modelcontextprotocol.server` dan
  `io.modelcontextprotocol.client` pakej tidak berubah dan masih menggunakan
  semakan yang lebih lama. Anda memilih protokol dengan memilih pakej. Lihat
  [nota keluaran 2.2.0](https://github.com/modelcontextprotocol/java-sdk/releases/tag/v2.2.0)
  dan
  [panduan pelayan moden](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/docs/server-modern.md).
- **Spring AI 2.1.0.** Pilih protokol moden secara eksplisit. Tanpa tetapan
  , pelayan atau sambungan kekal menggunakan protokol legasi:
  - Pelayan: `spring.ai.mcp.server.protocol=MODERN`. Lihat
    [MCP 2026-07-28 ("Moden") Pelayan](https://github.com/spring-projects/spring-ai/blob/v2.1.0/spring-ai-docs/src/main/antora/modules/ROOT/pages/api/mcp/mcp-modern-server-boot-starter-docs.adoc).
  - Klien: tetapkan `protocol: MODERN` pada setiap
    `spring.ai.mcp.client.streamable-http.connections.<name>` titik kemasukan. Lihat
    [MCP 2026-07-28 ("Moden") Sambungan](https://github.com/spring-projects/spring-ai/blob/v2.1.0/spring-ai-docs/src/main/antora/modules/ROOT/pages/api/mcp/mcp-client-boot-starter-docs.adoc).
- **LangChain4j** bukan SDK MCP rasmi. Senarai
  [SDK](https://modelcontextprotocol.io/docs/sdk) menamakan
  `modelcontextprotocol/java-sdk` untuk Java. Contoh LangChain4j tidak menunjukkan pematuhan kepada
  2026-07-28.

## Stateless legasi bukan stateless Julai

Pelayan stateless legasi SDK (`McpStatelessSyncServer` dengan
`HttpServletStatelessServerTransport`) menggunakan 2025-11-25 dan semakan terdahulu
. Menjalankannya tanpa sesi tidak menjadikannya pelayan 2026-07-28.
Nota keluaran 2.2.0 meletakkan protokol baharu dalam pakej tersendiri "untuk
membezakan protokol 'moden, stateless' ini daripada
pelaksanaan 'legasi, stateless'".

## Perubahan yang berlaku

- Tiada `initialize` jabat tangan. Pelayan moden menolak `initialize`
  dengan ralat versi tidak disokong. Klien memanggil `server/discover`, atau menghantar
  permintaan secara terus.
- Setiap permintaan membawa versi protokol, keupayaan klien dan maklumat klien
  dalam `_meta`. Sampul yang tiada menyebabkan ralat Invalid Params (`-32602`), manakala
  versi yang tidak disokong menyebabkan `-32022`.
- Tiada pengepala `Mcp-Session-Id` . Keadaan berada dalam pemegang yang dikeluarkan pelayan
  yang terikat pada pemanggil.
- Klien HTTP menghantar `Mcp-Method` dan `Mcp-Name`, dan pelayan menyemaknya
  dengan isi permintaan (`-32020` jika tidak sepadan).
- Permintaan yang dimulakan oleh pelayan digantikan dengan permintaan berbilang
  pusingan: pelayan memulangkan hasil dengan `resultType: "input_required"`. Roots,
  pensampelan dan pengelogan sudah
  [ditamatkan](https://modelcontextprotocol.io/specification/2026-07-28/deprecated).
  Lihat
  [log perubahan](https://modelcontextprotocol.io/specification/2026-07-28/changelog).

## Tahap dan sambungan

Java berada pada Tahap 2 dalam [senarai SDK](https://modelcontextprotocol.io/docs/sdk).
Halaman [tahap SDK](https://modelcontextprotocol.io/community/sdk-tiers) menyatakan
SDK Tahap 2 "diselenggara secara aktif dan sedang berusaha mencapai sokongan
spesifikasi penuh". Sesuatu tahap tidak pernah menjamin sokongan sambungan: halaman yang sama menyatakan bahawa
sambungan protokol seperti Tasks "tidak diwajibkan untuk mana-mana tahap". Java SDK
2.2.0 menyenaraikan Tasks di bawah "Belum Disokong" untuk
[pelayan](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/docs/server-modern.md#not-yet-supported)
dan menyenaraikan "Sambungan, termasuk Tasks" untuk
[klien](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/docs/client-modern.md#not-yet-supported).
Jangan dakwa sokongan sambungan Java berdasarkan kad ini.

## Jalankan pemeriksaan kesetaraan

Port Java bagi
[pelajaran teras stateless](../../17-stateless-core/solution/java/README.md) menjalankan
ujian bebas bahasa yang sama seperti penyelesaian Python, TypeScript dan C# .
Gunakan Temurin JDK 25.0.5.1+2, Maven 3.9.x dan Python 3.13.17. Dari
`03-GettingStarted\17-stateless-core\solution\java`:

```powershell
mvn -B -ntp clean verify
python -W error ..\..\test_protocol.py -- java -jar target\server.jar
python -W error ..\..\test_transcript.py -- java -jar target\server.jar
```

Jangkakan:

- **Maven:** `Tests run: 3, Failures: 0, Errors: 0, Skipped: 0`.
- **Ujian protokol:** `Ran 5 tests` dan `OK`.
- **Ujian transkrip:** `Ran 1 test` dan `OK`. Ujian ini memainkan semula kesemua sembilan langkah
  transkrip wayar bersama.

Pemeriksaan ini meliputi penemuan, sampul setiap permintaan dan ralat versi,
petunjuk cache dengan susunan alat yang tetap, serta pemegang yang terikat pada pemanggil merentasi
dua replika. Pemeriksaan ini tidak meliputi permintaan berbilang pusingan,
`subscriptions/listen`, sumber atau sebarang sambungan.

## Jalankan latihan rakan lama

Latihan rakan lama [Java](../solution/java/README.md) menyambungkan klien moden dan legasi SDK 2.2.0 kepada rakan Python beku yang sama seperti penyelesaian Python dan memeriksa wayar. Gunakan JDK dan Maven yang sama, serta Python 3.10 atau
lebih baharu sebagai
.
Dari `python`.
`03-GettingStarted\20-migrate-legacy-peer\solution\java`:

```powershell
mvn -B -ntp verify
```

Jangkakan `Tests run: 19, Failures: 0, Errors: 0, Skipped: 0`. Ujian
memerhatikan perkara berikut tentang SDK 2.2.0:

- **Tiada sandaran automatik.** Klien moden tidak pernah menghantar
  `initialize`, manakala klien legasi sentiasa menghantarnya. Memilih pakej bermaksud
  memilih era, jadi penyelesaian ini hanya beralih kepada sandaran apabila anda memilihnya.
- **Klien moden tidak mengesan sendiri.** Panggil `discover()` dahulu.
  Tanpanya, `tools/call` kepada rakan 2025-11-25 berjaya tanpa ralat,
  kerana klien menganggap `resultType` yang tiada sebagai lengkap. Hanya jejak
  dapat mengesan hal itu.
- **Klien moden tidak mengesahkan `structuredContent`** berdasarkan
  `outputSchema`. Penyelesaian ini mengesahkannya dengan
  `JsonSchemaValidator`SDK. Klien legasi hanya mengesahkan apabila anda memanggil
  `enableCallToolSchemaCaching(true)`.
- **HTTP 401 dan 403 diterima sebagai `McpHttpStatusException`** dengan status,
  pengepala dan isi, jadi `WWW-Authenticate` cabaran itu kekal. Penyelesaian ini
  tidak pernah menghantar `initialize` selepasnya.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan perkhidmatan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Walaupun kami berusaha untuk ketepatan, sila ambil maklum bahawa terjemahan automatik mungkin mengandungi kesilapan atau ketidaktepatan. Dokumen asal dalam bahasa asalnya harus dianggap sebagai sumber yang sahih. Untuk maklumat penting, terjemahan oleh manusia profesional adalah disyorkan. Kami tidak bertanggungjawab terhadap sebarang salah faham atau salah tafsir yang timbul daripada penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->