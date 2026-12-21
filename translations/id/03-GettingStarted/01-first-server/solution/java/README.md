# Layanan MCP kalkulator dasar

> [!NOTE]
> Pelajaran ini menargetkan [Spesifikasi MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
> Materi ini menggunakan Spring Boot 4.1.2, Spring AI 2.1.0, MCP Java SDK 2.2.0, dan Java 25 LTS.
> Komponen `MODERN` transport menangani permintaan POST independen di `/mcp`.

Layanan ini menyediakan operasi kalkulator dasar melalui Model Context Protocol (MCP) menggunakan Spring Boot dengan transport HTTP Streamable WebFlux. Layanan ini dirancang sebagai contoh sederhana bagi pemula yang mempelajari implementasi MCP.

## Yang akan Anda pelajari

Bangun server HTTP lokal dan temukan atau panggil alat kalkulatornya.

Untuk informasi lebih lanjut, lihat dokumentasi referensi [MCP Server Boot Starter](https://docs.spring.io/spring-ai/reference/api/mcp/mcp-server-boot-starter-docs.html).


## Gunakan layanan

Layanan ini menyediakan alat-alat berikut melalui protokol MCP:

- `add(a, b)`: Jumlahkan dua angka
- `subtract(a, b)`: Kurangi angka kedua dari angka pertama
- `multiply(a, b)`: Kalikan dua angka
- `divide(a, b)`: Bagi angka pertama dengan angka kedua (dengan pemeriksaan nol)
- `power(base, exponent)`: Hitung pangkat suatu angka
- `squareRoot(number)`: Hitung akar kuadrat (dengan pemeriksaan angka negatif)
- `modulus(a, b)`: Hitung sisa hasil pembagian
- `absolute(number)`: Hitung nilai absolut
- `help()`: Tampilkan operasi kalkulator yang tersedia

## Prasyarat

- Java 25 LTS (JDK), misalnya [Eclipse Temurin 25.0.5.1+2](https://github.com/adoptium/temurin25-binaries/releases/tag/jdk-25.0.5.1%2B2). Wrapper Maven yang disertakan mengunduh Maven 3.9.16.
- [Node.js 26.14.0 LTS](https://nodejs.org/) untuk `npx`, untuk menguji server
  dengan MCP Inspector.

Jalankan perintah-perintah di bawah ini dari direktori ini.

## Ketergantungan

Proyek ini memerlukan ketergantungan utama berikut:

```xml
<dependencyManagement>
    <dependencies>
        <dependency>
            <groupId>org.springframework.ai</groupId>
            <artifactId>spring-ai-bom</artifactId>
            <version>2.1.0</version>
            <type>pom</type>
            <scope>import</scope>
        </dependency>
    </dependencies>
</dependencyManagement>

<dependency>
    <groupId>org.springframework.ai</groupId>
    <artifactId>spring-ai-starter-mcp-server-webflux</artifactId>
</dependency>
```

Transportasi dipilih di `src/main/resources/application.properties`:

```properties
spring.ai.mcp.server.protocol=MODERN
```

Server mengikat ke `127.0.0.1`. Validator header SDK-nya hanya mengizinkan
nilai Host dan Origin dari loopback. Server tidak memerlukan sesi atau inisialisasi
handshake: setiap permintaan membawa versi dan kapabilitasnya.
Contoh lokal ini tidak mengautentikasi pemanggil; jangan mengeksposnya ke publik.

## Bangun proyek

Bangun proyek menggunakan Maven wrapper:

```bash
./mvnw clean verify
```

Di Windows, gunakan `.\mvnw.cmd clean verify`. Tes memulai port lokal acak,
gunakan klien SDK resmi untuk menemukan dan memanggil kesembilan alat, serta memeriksa
jenis hasil pada tingkat wire, kebijakan cache, ketidakcocokan versi, dan penolakan Origin.

## Jalankan server

### Gunakan Java

```bash
java -jar target/calculator-server-0.0.1-SNAPSHOT.jar
```

Server mendengarkan di `127.0.0.1:8080`. Biarkan tetap berjalan saat Anda mengujinya,
karena Inspector terhubung ke sana melalui HTTP. Periksa dengan
`curl http://127.0.0.1:8080/health`; responsnya mencakup `"status":"UP"`.

### Gunakan MCP Inspector

MCP Inspector adalah alat yang berguna untuk berinteraksi dengan layanan MCP. Untuk menggunakannya dengan layanan kalkulator ini:

1. **Instal dan jalankan MCP Inspector** di jendela terminal baru:
   ```bash
   npx @modelcontextprotocol/inspector@2.18.0
   ```

2. **Akses UI web** dengan mengeklik URL yang ditampilkan oleh aplikasi (biasanya http://localhost:6274)

3. **Konfigurasikan koneksi**:
   - Atur jenis transportasi ke "Streamable HTTP"
   - Atur URL ke endpoint MCP server Anda yang sedang berjalan:
     `http://127.0.0.1:8080/mcp`
   - Klik "Hubungkan"

4. **Gunakan alat**:
   - Klik "Daftar Alat" untuk melihat operasi kalkulator yang tersedia
   - Pilih alat, lalu klik "Jalankan Alat" untuk menjalankan operasi

Gambar Inspector 0.10.2 historis ini mengilustrasikan pemanggilan alat. Gambar ini menunjukkan
transport HTTP+SSE yang sudah usang, bukan pengaturan koneksi saat ini di atas.

![Inspector sebelumnya menampilkan masukan pembagian dan hasil yang berhasil sebesar 0,50.](../../../../../../translated_images/id/tool.40e180a7b0d0fe20.webp)

### Gunakan MCP Inspector dalam mode CLI

Saat server berjalan, Anda juga dapat mengujinya dari baris perintah:

```bash
npx @modelcontextprotocol/inspector@2.18.0 --cli http://127.0.0.1:8080/mcp --transport http --protocol-era modern --connect-timeout 15000 --format json --method tools/call --tool-name add --tool-arg a=5 b=3
```

Nilai `add` adalah teks hasil `5.00 + 3.00 = 8.00`. Kolom lain dalam
output Inspector mungkin berbeda.

Teruskan `--protocol-era modern` secara eksplisit: target Inspector ad hoc jika tidak
akan menggunakan era protokol yang lebih lama. Inspector menormalkan keluaran CLI-nya; respons
mentah dari server juga menyertakan `resultType: "complete"`, yang dicakup oleh
pengujian wire otomatis.

## Pemecahan Masalah

Jika klien tidak dapat terhubung, periksa apakah server berjalan pada port 8080.
Jika paket Inspector yang versinya dikunci tidak ada di registri npm Anda, gunakan
[instruksi build dari sumber](../../../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/inspector/README.md#build-the-official-cli)
sebagai alternatif yang hanya menggunakan CLI.

## Periksa pemahaman Anda

Mengapa tetap menjalankan server Java saat menggunakan Inspector? Inspector terhubung ke
endpoint HTTP server yang sudah ada, alih-alih memulai server.

## Ringkasan

Server lokal menyediakan alat kalkulator melalui Streamable HTTP.

## Apa selanjutnya

Lanjutkan dengan [klien pertama Anda](../../../02-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan layanan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Meskipun kami berupaya untuk mencapai akurasi, harap diketahui bahwa terjemahan otomatis mungkin mengandung kesalahan atau ketidakakuratan. Dokumen asli dalam bahasa aslinya harus dianggap sebagai sumber yang sah. Untuk informasi penting, disarankan menggunakan terjemahan profesional oleh manusia. Kami tidak bertanggung jawab atas kesalahpahaman atau penafsiran yang keliru yang timbul dari penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->