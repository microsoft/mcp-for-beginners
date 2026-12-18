# Klien kalkulator Java MCP

Pelajaran ini menargetkan [spesifikasi MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Pelajaran ini menggunakan MCP Java SDK 2.2.0 resmi, yang dikelola melalui Spring AI 2.1.0,
di Spring Boot 4.1.2.

## Yang akan Anda pelajari

- Temukan server dan tampilkan daftar alatnya.
- Panggil setiap alat kalkulator dengan pembangun permintaan SDK bertipe.
- Kirim permintaan HTTP independen tanpa sesi atau jabat tangan saat startup.

## Prasyarat

- Java 25 LTS, seperti Temurin 25.0.5.1+2.
- Maven 3.9.16, atau Maven wrapper yang disertakan.
- Server kalkulator [bab 1](../../../01-first-server/solution/java/README.md)
  yang berjalan di `http://127.0.0.1:8080/mcp` dengan `spring.ai.mcp.server.protocol=MODERN`.
- Tinjau [pelajaran klien pertama](../../README.md).

## Bangun dan uji

Dari direktori ini:

```powershell
.\mvnw.cmd clean verify
```

Di macOS atau Linux, gunakan `./mvnw clean verify`.

## Jalankan

Biarkan server kalkulator tetap berjalan di terminal lain:

```powershell
java -jar target\calculator-client-0.0.1-SNAPSHOT.jar
```

Klien mencetak penemuan, daftar alat, dan hasil untuk penjumlahan,
pengurangan, perkalian, pembagian, pemangkatan, akar kuadrat, modulus,
nilai absolut, dan bantuan. Sebagai contoh, penjumlahan menghasilkan `5.00 + 3.00 = 8.00`.
Pemisah desimal mengikuti lokal Anda.

## Cara kerja permintaan

`SDKClient.java` menggunakan paket modern SDK resmi:

```java
var transport = HttpClientMcpTransport.builder("http://127.0.0.1:8080/mcp").build();
```

Buat klien sinkron dan temukan server:

```java
var client = McpClient.sync(this.transport).build();
System.out.println("Server = " + client.discover());
```

Panggil sebuah alat:

```java
CallToolResult resultAdd = client.tool("add").arguments(Map.of("a", 5.0, "b", 3.0)).call();
```

SDK menyediakan metadata versi dan kapabilitas per permintaan, serta
`MCP-Protocol-Version`, `Mcp-Method` dan `Mcp-Name` header HTTP.
Server mengembalikan hasil dengan `resultType: "complete"` dan metadata cache
untuk penemuan dan daftar.

## Pemecahan masalah

Jika koneksi ditolak, jalankan server bab 1 terlebih dahulu. Jika penemuan
gagal, pastikan server tersebut menggunakan Spring AI 2.1.0 dan `MODERN`, bukan yang berbasis sesi lama
transportasi.

## Uji pemahaman Anda

Mengapa server kalkulator harus dijalankan secara terpisah? Klien ini terhubung ke
endpoint Streamable HTTP-nya, bukan menjalankan proses server.

## Ringkasan

Klien menemukan server HTTP yang sedang berjalan dan memanggil alat kalkulatornya.

## Selanjutnya

Lanjutkan ke [pelajaran klien LLM](../../../03-llm-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan layanan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Meskipun kami berupaya untuk mencapai akurasi, harap diketahui bahwa terjemahan otomatis mungkin mengandung kesalahan atau ketidakakuratan. Dokumen asli dalam bahasa aslinya harus dianggap sebagai sumber yang sah. Untuk informasi penting, disarankan menggunakan terjemahan profesional oleh manusia. Kami tidak bertanggung jawab atas kesalahpahaman atau penafsiran yang keliru yang timbul dari penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->