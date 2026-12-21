# Perkhidmatan MCP kalkulator asas

> [!NOTE]
> Pelajaran ini menyasarkan [spesifikasi MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
> Ia menggunakan Spring Boot 4.1.2, Spring AI 2.1.0, MCP Java SDK 2.2.0 dan Java 25 LTS.
> Pengangkutan `MODERN` melayani permintaan POST yang berasingan pada `/mcp`.

Perkhidmatan ini menyediakan operasi kalkulator asas melalui Model Context Protocol (MCP) menggunakan Spring Boot dengan pengangkutan Streamable HTTP WebFlux. Ia direka sebagai contoh mudah untuk pemula yang mempelajari pelaksanaan MCP.

## Apa yang akan anda pelajari

Bina pelayan HTTP setempat dan temui atau panggil alat kalkulatornya.

Untuk maklumat lanjut, lihat dokumentasi rujukan [MCP Server Boot Starter](https://docs.spring.io/spring-ai/reference/api/mcp/mcp-server-boot-starter-docs.html).


## Gunakan perkhidmatan

Perkhidmatan ini menyediakan alat berikut melalui protokol MCP:

- `add(a, b)`: Tambah dua nombor
- `subtract(a, b)`: Tolak nombor kedua daripada nombor pertama
- `multiply(a, b)`: Darabkan dua nombor
- `divide(a, b)`: Bahagikan nombor pertama dengan nombor kedua (dengan semakan sifar)
- `power(base, exponent)`: Kira kuasa sesuatu nombor
- `squareRoot(number)`: Kira punca kuasa dua (dengan semakan nombor negatif)
- `modulus(a, b)`: Kira baki hasil pembahagian
- `absolute(number)`: Kira nilai mutlak
- `help()`: Senaraikan operasi kalkulator yang tersedia

## Prasyarat

- Java 25 LTS (JDK), contohnya [Eclipse Temurin 25.0.5.1+2](https://github.com/adoptium/temurin25-binaries/releases/tag/jdk-25.0.5.1%2B2). Pembungkus Maven yang disertakan memuat turun Maven 3.9.16.
- [Node.js 26.14.0 LTS](https://nodejs.org/) untuk `npx`, untuk menguji pelayan
  dengan MCP Inspector.

Jalankan arahan di bawah dari direktori ini.

## Kebergantungan

Projek ini memerlukan kebergantungan utama berikut:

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

Pengangkutan dipilih dalam `src/main/resources/application.properties`:

```properties
spring.ai.mcp.server.protocol=MODERN
```

Pelayan mengikat pada `127.0.0.1`. Pengesah pengepala SDKnya hanya membenarkan loopback
nilai Host dan Origin. Ia tidak memerlukan sesi atau pemulaan
jabat tangan: setiap permintaan membawa versi dan keupayaannya.
Contoh setempat ini tidak mengesahkan identiti pemanggil; jangan dedahkannya kepada umum.

## Bina projek

Bina projek menggunakan pembalut Maven:

```bash
./mvnw clean verify
```

Pada Windows, gunakan `.\mvnw.cmd clean verify`. Ujian memulakan port tempatan rawak,
gunakan klien SDK rasmi untuk menemui dan memanggil kesemua sembilan alat, serta menyemak
jenis hasil pada peringkat wire, dasar cache, ketidakpadanan versi dan penolakan Origin.

## Jalankan pelayan

### Gunakan Java

```bash
java -jar target/calculator-server-0.0.1-SNAPSHOT.jar
```

Pelayan menerima sambungan pada `127.0.0.1:8080`. Pastikan ia terus berjalan semasa anda mengujinya,
kerana Inspector menyambung kepadanya melalui HTTP. Semak dengan
`curl http://127.0.0.1:8080/health`; responsnya mengandungi `"status":"UP"`.

### Gunakan MCP Inspector

MCP Inspector adalah alat berguna untuk berinteraksi dengan perkhidmatan MCP. Untuk menggunakannya dengan perkhidmatan kalkulator ini:

1. **Pasang dan jalankan MCP Inspector** dalam tetingkap terminal baharu:
   ```bash
   npx @modelcontextprotocol/inspector@2.18.0
   ```

2. **Akses UI web** dengan mengklik URL yang dipaparkan oleh aplikasi (biasanya http://localhost:6274)

3. **Konfigurasikan sambungan**:
   - Tetapkan jenis pengangkutan kepada "Streamable HTTP"
   - Tetapkan URL kepada titik akhir MCP pelayan anda yang sedang berjalan:
     `http://127.0.0.1:8080/mcp`
   - Klik "Connect"

4. **Gunakan alat**:
   - Klik "List Tools" untuk melihat operasi kalkulator yang tersedia
   - Pilih alat dan klik "Run Tool" untuk melaksanakan operasi

Imej Inspector 0.10.2 yang bersejarah ini menggambarkan panggilan alat. Ia menunjukkan
pengangkutan HTTP+SSE yang sudah lapuk, bukan tetapan sambungan semasa di atas.

![Inspector terdahulu yang menunjukkan input pembahagian dan hasil yang berjaya sebanyak 0.50.](../../../../../../translated_images/ms/tool.40e180a7b0d0fe20.webp)

### Gunakan MCP Inspector dalam mod CLI

Dengan pelayan sedang berjalan, anda juga boleh mengujinya daripada baris perintah:

```bash
npx @modelcontextprotocol/inspector@2.18.0 --cli http://127.0.0.1:8080/mcp --transport http --protocol-era modern --connect-timeout 15000 --format json --method tools/call --tool-name add --tool-arg a=5 b=3
```

Bagi `add` teks hasil ialah `5.00 + 3.00 = 8.00`. Medan lain dalam
output Inspector mungkin berbeza.

Berikan `--protocol-era modern` secara eksplisit: sasaran Inspector ad hoc jika tidak
akan menggunakan era protokol yang lebih lama secara lalai. Inspector menormalkan output CLI-nya;
respons mentah pelayan turut mengandungi `resultType: "complete"`yang diliputi oleh
ujian wire automatik.

## Penyelesaian masalah

Jika klien tidak dapat bersambung, pastikan pelayan sedang berjalan pada port 8080.
Jika pakej Inspector yang dikunci versinya tiada dalam registry npm anda, gunakan
[arahan binaan daripada sumber](../../../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/inspector/README.md#build-the-official-cli)
untuk alternatif CLI sahaja.

## Semak pemahaman anda

Mengapa perlu memastikan pelayan Java terus berjalan semasa menggunakan Inspector? Inspector bersambung ke
titik akhir HTTP sedia ada pada pelayan dan bukannya memulakan pelayan.

## Ringkasan

Pelayan tempatan menyediakan alat kalkulator melalui Streamable HTTP.

## Apa yang seterusnya

Teruskan dengan [pelanggan pertama anda](../../../02-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan perkhidmatan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Walaupun kami berusaha untuk ketepatan, sila ambil maklum bahawa terjemahan automatik mungkin mengandungi kesilapan atau ketidaktepatan. Dokumen asal dalam bahasa asalnya harus dianggap sebagai sumber yang sahih. Untuk maklumat penting, terjemahan oleh manusia profesional adalah disyorkan. Kami tidak bertanggungjawab terhadap sebarang salah faham atau salah tafsir yang timbul daripada penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->