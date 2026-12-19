# Layanan MCP kalkulator dasar

> [!NOTE]
> Pelajaran ini ditujukan untuk [Spesifikasi MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
> Gunakan Java 25 LTS (Temurin 25.0.5.1+2), Maven 3.9.16, Spring Boot 4.1.2,
> Spring AI 2.1.0, MCP Java SDK 2.2.0, dan LangChain4j 1.24.1.
> Transportasi `MODERN` melayani permintaan POST independen di `/mcp`.

Layanan ini menyediakan operasi kalkulator dasar melalui Model Context Protocol (MCP) menggunakan Spring Boot dengan transportasi WebFlux Streamable HTTP. Layanan ini dirancang sebagai contoh sederhana bagi pemula yang mempelajari implementasi MCP.

Untuk informasi selengkapnya, lihat [MCP Server Boot Starter](https://docs.spring.io/spring-ai/reference/api/mcp/mcp-server-boot-starter-docs.html) dokumentasi referensi.

## Yang akan Anda pelajari

Membangun server kalkulator lokal, menemukan alat-alatnya, dan membedakan
pengujian protokol offline dari klien yang menggunakan model.

## Prasyarat

Pelajari [pelajaran server pertama](../../../01-first-server/README.md) dan
instal Java 25. Maven wrapper yang disertakan akan mengunduh Maven jika diperlukan.
Inspector memerlukan Node.js 26.14.0; klien model opsional juga memerlukan
deployment Microsoft Foundry dan kredensial.

## Ikhtisar

Layanan ini menampilkan:
- Dukungan untuk transportasi Streamable HTTP (`/mcp` endpoint)
- Pendaftaran alat secara otomatis menggunakan `@Tool` anotasi Spring AI
- Fungsi kalkulator dasar:
  - Penjumlahan, pengurangan, perkalian, pembagian
  - Perhitungan pangkat dan akar kuadrat
  - Modulus (sisa) dan nilai absolut
  - Fungsi bantuan untuk deskripsi operasi

## Menggunakan layanan

Layanan ini menyediakan endpoint API berikut melalui protokol MCP:

- `add(a, b)`: Menjumlahkan dua angka
- `subtract(a, b)`: Mengurangkan angka kedua dari angka pertama
- `multiply(a, b)`: Mengalikan dua angka
- `divide(a, b)`: Membagi angka pertama dengan angka kedua (dengan pemeriksaan pembagian nol)
- `power(base, exponent)`: Menghitung pangkat suatu angka
- `squareRoot(number)`: Menghitung akar kuadrat (dengan pemeriksaan angka negatif)
- `modulus(a, b)`: Menghitung sisa hasil pembagian
- `absolute(number)`: Menghitung nilai absolut
- `help()`: Mendapatkan informasi tentang operasi yang tersedia

## Klien pengujian

Klien pengujian sederhana disertakan dalam `com.microsoft.mcp.sample.client` paket. Kelas `SDKClient` menunjukkan operasi yang tersedia pada layanan kalkulator.

## Menggunakan klien LangChain4j

Proyek ini menyertakan contoh klien LangChain4j di
`com.microsoft.mcp.sample.client.LangChain4jClient` yang menunjukkan cara
mengintegrasikan layanan kalkulator dengan model Microsoft Foundry.

### Prasyarat

1. Buat sumber daya Microsoft Foundry dan deploy model aktif, seperti
   `gpt-5.1`.
2. Atur endpoint model, kunci API, dan nama deployment:

   ```bash
   export AZURE_OPENAI_ENDPOINT="https://<resource-name>.openai.azure.com"
   export AZURE_OPENAI_API_KEY="<api-key>"
   export AZURE_OPENAI_DEPLOYMENT="gpt-5.1"
   ```

   Di PowerShell, gunakan:

   ```powershell
   $env:AZURE_OPENAI_ENDPOINT = "https://<resource-name>.openai.azure.com"
   $env:AZURE_OPENAI_API_KEY = "<api-key>"
   $env:AZURE_OPENAI_DEPLOYMENT = "gpt-5.1"
   ```

3. Periksa
   [jadwal penghentian model Microsoft Foundry](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule)
   sebelum memilih deployment.
4. Pastikan server kalkulator berjalan di `localhost:8080`.

### Menjalankan klien LangChain4j

Contoh ini menunjukkan:
- Menghubungkan ke server MCP kalkulator melalui transportasi Streamable HTTP (`http://localhost:8080/mcp`)
- Menggunakan LangChain4j untuk membuat chatbot yang memanfaatkan operasi kalkulator
- Mengintegrasikan dengan model Microsoft Foundry yang telah di-deploy

Klien mengirim kueri contoh berikut untuk menunjukkan fungsionalitas:
1. Menghitung jumlah dua angka
2. Mencari akar kuadrat suatu angka
3. Mendapatkan informasi bantuan tentang operasi kalkulator yang tersedia

Saat server berjalan, buka terminal kedua di direktori proyek ini dan
jalankan klien. Klien berada di sumber pengujian, sehingga memerlukan
classpath pengujian:

```bash
./mvnw test-compile org.codehaus.mojo:exec-maven-plugin:3.6.2:java \
  -Dexec.classpathScope=test \
  -Dexec.mainClass=com.microsoft.mcp.sample.client.LangChain4jClient
```

Di PowerShell, gunakan:

```powershell
.\mvnw.cmd test-compile org.codehaus.mojo:exec-maven-plugin:3.6.2:java `
  '-Dexec.classpathScope=test' `
  '-Dexec.mainClass=com.microsoft.mcp.sample.client.LangChain4jClient'
```

Periksa keluaran konsol untuk melihat cara model menggunakan alat kalkulator.
Respons bergantung pada model yang di-deploy. Klien mencatat permintaan dan
respons, jadi jangan bagikan log yang berisi informasi sensitif.

### Konfigurasi model Microsoft Foundry

Klien LangChain4j menggunakan endpoint yang kompatibel dengan Azure OpenAI v1 yang disediakan oleh
Microsoft Foundry:

```java
String endpoint = System.getenv("AZURE_OPENAI_ENDPOINT");
ChatModel model = OpenAiOfficialChatModel.builder()
   .baseUrl(endpoint.replaceAll("/+$", "") + "/openai/v1/")
   .apiKey(System.getenv("AZURE_OPENAI_API_KEY"))
   .isMicrosoftFoundry(true)
   .modelName(System.getenv().getOrDefault("AZURE_OPENAI_DEPLOYMENT", "gpt-5.1"))
    .timeout(Duration.ofSeconds(60))
    .build();
```

`AZURE_OPENAI_DEPLOYMENT` harus sama dengan nama yang ditetapkan saat model
di-deploy, yang mungkin berbeda dari nama model dasarnya.

## Dependensi

Proyek ini memerlukan dependensi utama berikut:

```xml
<!-- Pinned BOMs manage the Spring AI and LangChain4j module versions -->
<dependencyManagement>
    <dependencies>
        <dependency>
            <groupId>org.springframework.ai</groupId>
            <artifactId>spring-ai-bom</artifactId>
            <version>2.1.0</version>
            <type>pom</type>
            <scope>import</scope>
        </dependency>
        <dependency>
            <groupId>dev.langchain4j</groupId>
            <artifactId>langchain4j-bom</artifactId>
            <version>${langchain4j.version}</version>
            <type>pom</type>
            <scope>import</scope>
        </dependency>
    </dependencies>
</dependencyManagement>

<!-- For MCP Server -->
<dependency>
    <groupId>org.springframework.ai</groupId>
    <artifactId>spring-ai-starter-mcp-server-webflux</artifactId>
</dependency>

<!-- For LangChain4j integration (version managed by the BOM) -->
<dependency>
    <groupId>dev.langchain4j</groupId>
    <artifactId>langchain4j-mcp</artifactId>
</dependency>

<!-- For Microsoft Foundry's OpenAI-compatible endpoint -->
<dependency>
    <groupId>dev.langchain4j</groupId>
    <artifactId>langchain4j-open-ai-official</artifactId>
</dependency>
```

Server beralih ke transportasi Streamable HTTP di `src/main/resources/application.properties`:

```properties
spring.ai.mcp.server.protocol=MODERN
```

## Membangun proyek

Bangun proyek menggunakan Maven:
```bash
./mvnw clean verify
```

Di Windows, jalankan `.\mvnw.cmd clean verify`. Pengujian memulai port loopback acak
dan menggunakan MCP Java SDK 2.2.0 serta LangChain4j 1.24.1 untuk menemukan dan memanggil
setiap alat kalkulator.
Kredensial cloud tidak diperlukan. Pemanggilan Microsoft Foundry langsung merupakan
langkah terpisah yang memerlukan kredensial.

Server mengikat diri ke `127.0.0.1` dan memvalidasi header Host dan Origin terhadap daftar izin
loopback. Setiap permintaan membawa versi dan kapabilitasnya sendiri.

## Menjalankan server

### Menggunakan Java

```bash
java -jar target/calculator-server-0.0.1-SNAPSHOT.jar
```

### Menggunakan MCP Inspector

MCP Inspector adalah alat yang berguna untuk berinteraksi dengan layanan MCP. Untuk menggunakannya dengan layanan kalkulator ini:

1. **Instal dan jalankan MCP Inspector** di jendela terminal baru:
   ```bash
   npx @modelcontextprotocol/inspector@2.18.0
   ```

2. **Buka antarmuka web** dengan mengeklik URL yang ditampilkan aplikasi (biasanya http://localhost:6274)

3. **Konfigurasikan koneksi**:
   - Atur jenis transportasi ke "Streamable HTTP"
   - Atur URL ke endpoint MCP server yang sedang berjalan: `http://127.0.0.1:8080/mcp`
   - Klik "Connect"

4. **Gunakan alat**:
   - Klik "List Tools" untuk melihat operasi kalkulator yang tersedia
   - Pilih alat, lalu klik "Run Tool" untuk menjalankan operasi

Tangkapan layar historis Inspector v0.10.2 berikut menunjukkan sebuah `divide`
hasil saja. Transportasi SSE dan `/sse` URL-nya bukan konfigurasi terkini di atas.

![Inspector versi lama yang menampilkan pembagian 1 dengan 2 dan hasil sukses 0,50.](../../../../../../translated_images/id/tool.c75a0b2380efcf1a.webp)

Untuk pemeriksaan CLI protokol terkini yang deterministik, tentukan era protokol secara eksplisit:

```powershell
npx @modelcontextprotocol/inspector@2.18.0 --cli http://127.0.0.1:8080/mcp --transport http --protocol-era modern --connect-timeout 15000 --method tools/call --tool-name add --tool-arg a=5 b=3
```

Alat ini mengembalikan `5.00 + 3.00 = 8.00`. Target Inspector dadakan selain itu
menggunakan era protokol yang lebih lama sebagai nilai default.

### Menggunakan Docker

Proyek ini menyertakan Dockerfile untuk deployment dalam kontainer:

1. **Bangun image Docker**:
   ```bash
   docker build -t calculator-mcp-service .
   ```

2. **Jalankan kontainer Docker**:
   ```bash
   docker run --rm -p 127.0.0.1:8080:8080 -e SERVER_ADDRESS=0.0.0.0 calculator-mcp-service
   ```

Langkah ini akan:
- Membangun image Docker multistage dengan Maven 3.9.16 dan Eclipse Temurin 25
- Membuat image kontainer yang dioptimalkan
- Mengekspos layanan pada port 8080
- Menjalankan layanan MCP kalkulator di dalam kontainer

Anda dapat mengakses layanan di `http://localhost:8080` setelah kontainer berjalan.
`SERVER_ADDRESS` mengizinkan penerusan port kontainer; port host yang dipublikasikan
tetap terbatas pada loopback. Tinjau daftar izin dan otorisasi sebelum deployment
nonlokal apa pun. Eksekusi kontainer terpisah dari pengujian Maven.

## Pemecahan masalah

### Masalah umum koneksi model

1. **Kesalahan autentikasi**: Pastikan `AZURE_OPENAI_API_KEY` terkait dengan
   sumber daya yang diidentifikasi oleh `AZURE_OPENAI_ENDPOINT`.
2. **Deployment tidak ditemukan**: Pastikan `AZURE_OPENAI_DEPLOYMENT` sama persis dengan
   nama deployment di Microsoft Foundry.
3. **Pembatasan laju**: Tinjau kuota deployment dan coba lagi setelah jeda
   yang dikembalikan oleh layanan.
4. **Koneksi ke kalkulator ditolak**: Pastikan server berjalan pada port
   8080. Klien LangChain4j menggunakan `localhost`, sedangkan server mendengarkan di
   loopback IPv4 (`127.0.0.1`). Jika `localhost` mengarah ke IPv6 di
   mesin Anda, atur Java agar mengutamakan IPv4 sebelum memulai klien Maven:

   ```powershell
   $env:MAVEN_OPTS = "$env:MAVEN_OPTS -Djava.net.preferIPv4Stack=true"
   ```

   Di shell POSIX, gunakan
   `export MAVEN_OPTS="${MAVEN_OPTS} -Djava.net.preferIPv4Stack=true"` sebagai gantinya.

Untuk bantuan lebih lanjut, lihat
[dokumentasi LangChain4j](https://github.com/langchain4j/langchain4j) dan
[dokumentasi Microsoft Foundry](https://learn.microsoft.com/azure/ai-foundry/).

## Uji pemahaman Anda

Apakah pengujian lokal yang berhasil memerlukan deployment model aktif? Tidak. Pengujian Maven
menggunakan fixture lokal; pemanggilan model langsung memerlukan kredensial dan deployment tersendiri.

## Ringkasan

Kalkulator menyediakan alat aritmetika melalui Streamable HTTP lokal. Pengujian
offline menguji layanan MCP secara terpisah dari klien model opsional.

## Langkah berikutnya

Lanjutkan dengan [klien pertama Anda](../../../02-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan layanan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Meskipun kami berupaya untuk mencapai akurasi, harap diketahui bahwa terjemahan otomatis mungkin mengandung kesalahan atau ketidakakuratan. Dokumen asli dalam bahasa aslinya harus dianggap sebagai sumber yang sah. Untuk informasi penting, disarankan menggunakan terjemahan profesional oleh manusia. Kami tidak bertanggung jawab atas kesalahpahaman atau penafsiran yang keliru yang timbul dari penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->