# Perkhidmatan MCP kalkulator asas

> [!NOTE]
> Pelajaran ini menyasarkan [spesifikasi MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
> Gunakan Java 25 LTS (Temurin 25.0.5.1+2), Maven 3.9.16, Spring Boot 4.1.2,
> Spring AI 2.1.0, MCP Java SDK 2.2.0 dan LangChain4j 1.24.1.
> Pengangkutan `MODERN` menyediakan permintaan POST bebas di `/mcp`.

Perkhidmatan ini menyediakan operasi kalkulator asas melalui Model Context Protocol (MCP) menggunakan Spring Boot dengan pengangkutan HTTP Boleh Strim WebFlux. Perkhidmatan ini direka sebagai contoh ringkas untuk pemula yang mempelajari pelaksanaan MCP.

Untuk mendapatkan maklumat lanjut, lihat dokumentasi rujukan [Pemula MCP Server Boot](https://docs.spring.io/spring-ai/reference/api/mcp/mcp-server-boot-starter-docs.html) .

## Perkara yang akan anda pelajari

Membina pelayan kalkulator setempat, menemui alatnya dan membezakan antara
ujian protokol luar talian dengan klien yang menggunakan model.

## Prasyarat

Semak [pelajaran pelayan pertama](../../../01-first-server/README.md) dan
pasang Java 25. Maven wrapper yang disertakan akan memuat turun Maven apabila diperlukan.
Inspector memerlukan Node.js 26.14.0; klien model pilihan juga memerlukan
deployment dan bukti kelayakan Microsoft Foundry.

## Gambaran keseluruhan

Perkhidmatan ini menunjukkan:
- Sokongan untuk pengangkutan HTTP Boleh Strim (`/mcp` titik akhir)
- Pendaftaran alat automatik menggunakan `@Tool` anotasi Spring AI
- Fungsi kalkulator asas:
  - Penambahan, penolakan, pendaraban, pembahagian
  - Pengiraan kuasa dan punca kuasa dua
  - Modulus (baki) dan nilai mutlak
  - Fungsi bantuan untuk penerangan operasi

## Gunakan perkhidmatan

Perkhidmatan ini mendedahkan titik akhir API berikut melalui protokol MCP:

- `add(a, b)`: Tambahkan dua nombor
- `subtract(a, b)`: Tolak nombor kedua daripada nombor pertama
- `multiply(a, b)`: Darabkan dua nombor
- `divide(a, b)`: Bahagikan nombor pertama dengan nombor kedua (dengan semakan sifar)
- `power(base, exponent)`: Kira kuasa sesuatu nombor
- `squareRoot(number)`: Kira punca kuasa dua (dengan semakan nombor negatif)
- `modulus(a, b)`: Kira baki hasil pembahagian
- `absolute(number)`: Kira nilai mutlak
- `help()`: Dapatkan maklumat tentang operasi yang tersedia

## Klien ujian

Klien ujian ringkas disertakan dalam `com.microsoft.mcp.sample.client` pakej. Kelas `SDKClient` menunjukkan operasi yang tersedia bagi perkhidmatan kalkulator.

## Gunakan klien LangChain4j

Projek ini menyertakan contoh klien LangChain4j dalam
`com.microsoft.mcp.sample.client.LangChain4jClient` yang menunjukkan cara
mengintegrasikan perkhidmatan kalkulator dengan model Microsoft Foundry.

### Prasyarat

1. Cipta sumber Microsoft Foundry dan gunakan model aktif seperti
   `gpt-5.1`.
2. Tetapkan titik akhir model, kunci API dan nama deployment:

   ```bash
   export AZURE_OPENAI_ENDPOINT="https://<resource-name>.openai.azure.com"
   export AZURE_OPENAI_API_KEY="<api-key>"
   export AZURE_OPENAI_DEPLOYMENT="gpt-5.1"
   ```

   Dalam PowerShell, gunakan:

   ```powershell
   $env:AZURE_OPENAI_ENDPOINT = "https://<resource-name>.openai.azure.com"
   $env:AZURE_OPENAI_API_KEY = "<api-key>"
   $env:AZURE_OPENAI_DEPLOYMENT = "gpt-5.1"
   ```

3. Semak
   [jadual persaraan model Microsoft Foundry](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule)
   sebelum memilih deployment.
4. Pastikan pelayan kalkulator sedang berjalan pada `localhost:8080`.

### Jalankan klien LangChain4j

Contoh ini menunjukkan:
- Menyambung ke pelayan MCP kalkulator melalui pengangkutan HTTP Boleh Strim (`http://localhost:8080/mcp`)
- Menggunakan LangChain4j untuk mencipta bot sembang yang memanfaatkan operasi kalkulator
- Mengintegrasikan dengan model Microsoft Foundry yang telah digunakan

Klien menghantar pertanyaan contoh berikut untuk menunjukkan fungsinya:
1. Mengira jumlah dua nombor
2. Mencari punca kuasa dua sesuatu nombor
3. Mendapatkan maklumat bantuan tentang operasi kalkulator yang tersedia

Dengan pelayan berjalan, buka terminal kedua dalam direktori projek ini dan
jalankan klien. Klien berada dalam sumber ujian, jadi ia memerlukan laluan
kelas ujian:

```bash
./mvnw test-compile org.codehaus.mojo:exec-maven-plugin:3.6.2:java \
  -Dexec.classpathScope=test \
  -Dexec.mainClass=com.microsoft.mcp.sample.client.LangChain4jClient
```

Dalam PowerShell, gunakan:

```powershell
.\mvnw.cmd test-compile org.codehaus.mojo:exec-maven-plugin:3.6.2:java `
  '-Dexec.classpathScope=test' `
  '-Dexec.mainClass=com.microsoft.mcp.sample.client.LangChain4jClient'
```

Semak output konsol untuk melihat cara model menggunakan alat kalkulator.
Respons bergantung pada model yang digunakan. Klien merekodkan permintaan dan
respons, jadi jangan kongsikan log yang mengandungi maklumat sensitif.

### Konfigurasi model Microsoft Foundry

Klien LangChain4j menggunakan titik akhir yang serasi dengan Azure OpenAI v1 dan didedahkan oleh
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

`AZURE_OPENAI_DEPLOYMENT` mesti sepadan dengan nama yang diberikan semasa model
digunakan, yang mungkin berbeza daripada nama model asas.

## Kebergantungan

Projek ini memerlukan kebergantungan utama berikut:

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

Pelayan beralih kepada pengangkutan HTTP Boleh Strim dalam `src/main/resources/application.properties`:

```properties
spring.ai.mcp.server.protocol=MODERN
```

## Bina projek

Bina projek menggunakan Maven:
```bash
./mvnw clean verify
```

Pada Windows, jalankan `.\mvnw.cmd clean verify`. Ujian memulakan port gelung balik rawak
dan menggunakan MCP Java SDK 2.2.0 serta LangChain4j 1.24.1 untuk menemui dan memanggil
setiap alat kalkulator.
Bukti kelayakan awan tidak diperlukan. Panggilan Microsoft Foundry secara langsung kekal sebagai
langkah berasingan yang memerlukan bukti kelayakan.

Pelayan mengikat pada `127.0.0.1` dan mengesahkan pengepala Host dan Origin berdasarkan senarai dibenarkan
gelung balik. Setiap permintaan membawa versi dan keupayaannya sendiri.

## Jalankan pelayan

### Gunakan Java

```bash
java -jar target/calculator-server-0.0.1-SNAPSHOT.jar
```

### Gunakan MCP Inspector

MCP Inspector ialah alat yang berguna untuk berinteraksi dengan perkhidmatan MCP. Untuk menggunakannya dengan perkhidmatan kalkulator ini:

1. **Pasang dan jalankan MCP Inspector** dalam tetingkap terminal baharu:
   ```bash
   npx @modelcontextprotocol/inspector@2.18.0
   ```

2. **Akses UI web** dengan mengklik URL yang dipaparkan oleh aplikasi (biasanya http://localhost:6274)

3. **Konfigurasikan sambungan**:
   - Tetapkan jenis pengangkutan kepada "HTTP Boleh Strim"
   - Tetapkan URL kepada titik akhir MCP pelayan anda yang sedang berjalan: `http://127.0.0.1:8080/mcp`
   - Klik "Sambung"

4. **Gunakan alat**:
   - Klik "Senaraikan Alat" untuk melihat operasi kalkulator yang tersedia
   - Pilih alat dan klik "Jalankan Alat" untuk melaksanakan operasi

Petikan skrin Inspector v0.10.2 yang lama berikut menunjukkan `divide`
hasil sahaja. Pengangkutan SSE dan `/sse` URLnya bukan persediaan semasa di atas.

![Inspector lama yang menunjukkan operasi bahagi 1 dengan 2 berjaya menghasilkan 0.50.](../../../../../../translated_images/ms/tool.c75a0b2380efcf1a.webp)

Untuk pemeriksaan CLI protokol semasa yang boleh diulang, nyatakan era protokol secara jelas:

```powershell
npx @modelcontextprotocol/inspector@2.18.0 --cli http://127.0.0.1:8080/mcp --transport http --protocol-era modern --connect-timeout 15000 --method tools/call --tool-name add --tool-arg a=5 b=3
```

Alat ini mengembalikan `5.00 + 3.00 = 8.00`. Sasaran Inspector ad hoc selain itu
secara lalai menggunakan era protokol yang lebih lama.

### Gunakan Docker

Projek ini menyertakan Dockerfile untuk deployment dalam kontena:

1. **Bina imej Docker**:
   ```bash
   docker build -t calculator-mcp-service .
   ```

2. **Jalankan kontena Docker**:
   ```bash
   docker run --rm -p 127.0.0.1:8080:8080 -e SERVER_ADDRESS=0.0.0.0 calculator-mcp-service
   ```

Tindakan ini akan:
- Membina imej Docker berbilang peringkat dengan Maven 3.9.16 dan Eclipse Temurin 25
- Mencipta imej kontena yang dioptimumkan
- Mendedahkan perkhidmatan pada port 8080
- Memulakan perkhidmatan MCP kalkulator di dalam kontena

Anda boleh mengakses perkhidmatan di `http://localhost:8080` setelah kontena berjalan.
`SERVER_ADDRESS` membenarkan pemajuan port kontena; port hos yang diterbitkan
kekal terhad kepada gelung balik. Semak senarai dibenarkan dan kebenaran sebelum sebarang
deployment bukan setempat. Pelaksanaan kontena berasingan daripada ujian Maven.

## Penyelesaian masalah

### Masalah biasa sambungan model

1. **Ralat pengesahan**: Sahkan bahawa `AZURE_OPENAI_API_KEY` tergolong dalam
   sumber yang dikenal pasti oleh `AZURE_OPENAI_ENDPOINT`.
2. **Deployment tidak ditemui**: Sahkan bahawa `AZURE_OPENAI_DEPLOYMENT` sepadan tepat dengan
   nama deployment dalam Microsoft Foundry.
3. **Had kadar**: Semak kuota deployment dan cuba semula selepas selang masa
   yang dikembalikan oleh perkhidmatan.
4. **Sambungan kalkulator ditolak**: Pastikan pelayan sedang berjalan pada port
   8080. Klien LangChain4j menggunakan `localhost`, manakala pelayan mendengar pada
   gelung balik IPv4 (`127.0.0.1`). Jika `localhost` diselesaikan kepada IPv6 pada
   mesin anda, konfigurasikan Java supaya mengutamakan IPv4 sebelum memulakan klien Maven:

   ```powershell
   $env:MAVEN_OPTS = "$env:MAVEN_OPTS -Djava.net.preferIPv4Stack=true"
   ```

   Dalam shell POSIX, gunakan
   `export MAVEN_OPTS="${MAVEN_OPTS} -Djava.net.preferIPv4Stack=true"` sebaliknya.

Untuk mendapatkan bantuan lanjut, lihat
[dokumentasi LangChain4j](https://github.com/langchain4j/langchain4j) dan
[dokumentasi Microsoft Foundry](https://learn.microsoft.com/azure/ai-foundry/).

## Semak pemahaman anda

Adakah ujian setempat yang berjaya memerlukan deployment model langsung? Tidak. Ujian Maven
menggunakan lekapan setempat; panggilan model langsung memerlukan bukti kelayakan dan deployment yang berasingan.

## Ringkasan

Kalkulator mendedahkan alat aritmetik melalui HTTP Boleh Strim setempat. Ujian luar talian
menguji perkhidmatan MCP secara berasingan daripada klien model pilihan.

## Langkah seterusnya

Teruskan dengan [klien pertama anda](../../../02-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan perkhidmatan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Walaupun kami berusaha untuk ketepatan, sila ambil maklum bahawa terjemahan automatik mungkin mengandungi kesilapan atau ketidaktepatan. Dokumen asal dalam bahasa asalnya harus dianggap sebagai sumber yang sahih. Untuk maklumat penting, terjemahan oleh manusia profesional adalah disyorkan. Kami tidak bertanggungjawab terhadap sebarang salah faham atau salah tafsir yang timbul daripada penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->