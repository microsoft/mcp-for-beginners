# Klien kalkulator Java MCP

Pelajaran ini menyasarkan [spesifikasi MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Ia menggunakan SDK Java rasmi MCP 2.2.0, yang diurus melalui Spring AI 2.1.0,
pada Spring Boot 4.1.2.

## Perkara yang akan dipelajari

- Temui pelayan dan senaraikan alatnya.
- Panggil setiap alat kalkulator menggunakan pembina permintaan SDK bertip.
- Hantar permintaan HTTP bebas tanpa sesi atau jabat tangan permulaan.

## Prasyarat

- Java 25 LTS, seperti Temurin 25.0.5.1+2.
- Maven 3.9.16, atau pembalut Maven yang disertakan.
- Pelayan [kalkulator bab 1](../../../01-first-server/solution/java/README.md)
  yang berjalan di `http://127.0.0.1:8080/mcp` dengan `spring.ai.mcp.server.protocol=MODERN`.
- Semak [pelajaran klien pertama](../../README.md).

## Bina dan uji

Dari direktori ini:

```powershell
.\mvnw.cmd clean verify
```

Pada macOS atau Linux, gunakan `./mvnw clean verify`.

## Jalankan

Pastikan pelayan kalkulator terus berjalan di terminal lain:

```powershell
java -jar target\calculator-client-0.0.1-SNAPSHOT.jar
```

Klien memaparkan penemuan, senarai alat dan hasil untuk penambahan,
penolakan, pendaraban, pembahagian, kuasa, punca kuasa dua, modulo,
nilai mutlak dan bantuan. Contohnya, penambahan menghasilkan `5.00 + 3.00 = 8.00`.
Pemisah perpuluhan mengikut tetapan setempat anda.

## Cara permintaan berfungsi

`SDKClient.java` menggunakan pakej moden SDK rasmi:

```java
var transport = HttpClientMcpTransport.builder("http://127.0.0.1:8080/mcp").build();
```

Cipta klien segerak dan temui pelayan:

```java
var client = McpClient.sync(this.transport).build();
System.out.println("Server = " + client.discover());
```

Panggil alat:

```java
CallToolResult resultAdd = client.tool("add").arguments(Map.of("a", 5.0, "b", 3.0)).call();
```

SDK menyediakan metadata versi dan keupayaan bagi setiap permintaan, serta pengepala HTTP
`MCP-Protocol-Version`, `Mcp-Method` dan `Mcp-Name` HTTP.
Pelayan memulangkan hasil bersama `resultType: "complete"` dan metadata cache
untuk penemuan dan senarai.

## Penyelesaian masalah

Jika sambungan ditolak, mulakan pelayan bab 1 terlebih dahulu. Jika penemuan
gagal, pastikan ia menggunakan Spring AI 2.1.0 dan `MODERN`, bukannya pengangkutan berasaskan sesi lama
Pengangkutan ini. Klien ini tidak memulakan pelayan terbenam.

## Uji pemahaman anda

Mengapakah pelayan kalkulator perlu dimulakan secara berasingan? Klien ini bersambung ke
titik akhir Streamable HTTP dan bukannya melancarkan proses pelayan.

## Ringkasan

Klien menemui pelayan HTTP yang sedang berjalan dan memanggil alat kalkulatornya.

## Seterusnya

Teruskan dengan [pelajaran klien LLM](../../../03-llm-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan perkhidmatan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Walaupun kami berusaha untuk ketepatan, sila ambil maklum bahawa terjemahan automatik mungkin mengandungi kesilapan atau ketidaktepatan. Dokumen asal dalam bahasa asalnya harus dianggap sebagai sumber yang sahih. Untuk maklumat penting, terjemahan oleh manusia profesional adalah disyorkan. Kami tidak bertanggungjawab terhadap sebarang salah faham atau salah tafsir yang timbul daripada penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->