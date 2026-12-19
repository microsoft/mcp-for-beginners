# Klien LLM Kalkulator

> [!NOTE]
> Pelajaran ini menyasarkan [spesifikasi MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
> Ia menggunakan LangChain4j 1.24.1 dan Spring Boot 4.1.2. Klien memilih secara jelas
> `2026-07-28`, jadi ia tidak akan beralih secara senyap kepada jabat tangan protokol legasi.
> Mulakan pelayan bab 1 dengan `MODERN` pengangkutan Spring AI 2.1.0.

Aplikasi Java yang menunjukkan cara menggunakan LangChain4j untuk menyambung kepada MCP (Model Context Protocol) perkhidmatan kalkulator melalui API serasi OpenAI MiniMax.
LLM ialah model bahasa besar. Takrif alat memberitahu model operasi yang
tersedia dan jenis argumen yang diterimanya.

## Perkara yang akan dipelajari

Sambungkan model kepada pelayan kalkulator dan periksa responsnya.

## Prasyarat

- Java 25 LTS (Temurin 25.0.5.1+2)
- Maven 3.9.16 (atau gunakan pembalut Maven yang disertakan)
- Kunci API MiniMax
- Pelayan [kalkulator](../../../01-first-server/solution/java/README.md)
  yang berjalan di `http://127.0.0.1:8080/mcp`

Jalankan arahan dari direktori ini. Permintaan kepada penyedia mungkin dikenakan caj.
Contoh prompt dan takrif alat dihantar kepada MiniMax; gunakan contoh
yang tidak sensitif jika anda mengubahnya.

Bagi setiap panggilan alat yang dicadangkan model, semak nama dan argumen yang dipaparkan.
Tekan Enter `y` untuk meluluskannya; jawapan lain, atau menjalankan aplikasi tanpa konsol
interaktif, akan menolak panggilan tersebut. Kelulusan tidak bermakna alat itu selamat.

## Dapatkan kunci API

Aplikasi ini menggunakan API serasi OpenAI MiniMax. Ikuti langkah berikut untuk mendapatkan kunci dan titik akhir anda:

### 1. Pilih titik akhir
1. Gunakan `https://api.minimax.io/v1` untuk titik akhir global
2. Gunakan `https://api.minimaxi.com/v1` untuk titik akhir China

### 2. Cipta kunci API
1. Cipta kunci API MiniMax daripada akaun MiniMax anda
2. Simpan kunci itu di tempat yang selamat

### 3. Tetapkan pemboleh ubah persekitaran

#### Pada Windows (Command Prompt):
```cmd
set OPENAI_API_KEY=your_minimax_api_key_here
set OPENAI_BASE_URL=https://api.minimax.io/v1
set MINIMAX_MODEL_ID=MiniMax-M3.1-Flash
```

#### Pada Windows (PowerShell):
```powershell
$env:OPENAI_API_KEY="your_minimax_api_key_here"
$env:OPENAI_BASE_URL="https://api.minimax.io/v1"
$env:MINIMAX_MODEL_ID="MiniMax-M3.1-Flash"
```

#### Pada macOS/Linux:
```bash
export OPENAI_API_KEY=your_minimax_api_key_here
export OPENAI_BASE_URL=https://api.minimax.io/v1
export MINIMAX_MODEL_ID=MiniMax-M3.1-Flash
```

## Persediaan dan pemasangan

1. **Klonkan atau pergi ke direktori projek**

2. **Pasang kebergantungan**:
   ```cmd
   mvnw clean install
   ```
   Pada macOS/Linux:
   ```bash
   ./mvnw clean install
   ```
   Atau jika Maven dipasang secara global:
   ```cmd
   mvn clean install
   ```

3. **Sediakan pemboleh ubah persekitaran** (lihat bahagian "Mendapatkan Kunci API" di atas)

4. **Mulakan Perkhidmatan Kalkulator MCP**:
   Mulakan pelayan kalkulator yang dipautkan sebelum klien. Titik akhir HTTP boleh strimnya
   ialah `http://127.0.0.1:8080/mcp`.

## Jalankan aplikasi

Pada Windows:

```cmd
mvnw clean package
java -jar target\calculator-llm-client-0.0.1-SNAPSHOT.jar
```

Pada macOS/Linux:

```bash
./mvnw clean package
java -jar target/calculator-llm-client-0.0.1-SNAPSHOT.jar
```

## Perkara yang dilakukan oleh aplikasi

Aplikasi ini menunjukkan tiga interaksi utama dengan perkhidmatan kalkulator:

1. **Penambahan**: Mengira jumlah 24.5 dan 17.3
2. **Punca Kuasa Dua**: Mengira punca kuasa dua bagi 144
3. **Bantuan**: Menunjukkan fungsi kalkulator yang tersedia

## Output yang dijangkakan

Apabila berjaya dijalankan, anda sepatutnya melihat output yang serupa dengan:
Pilihan kata dan alat yang dipilih model mungkin berbeza.

```text
The sum of 24.5 and 17.3 is 41.8.
The square root of 144 is 12.
The calculator service provides the following functions: add, subtract, multiply, divide, sqrt, power...
```

## Penyelesaian masalah

### Masalah lazim

1. **"OPENAI_API_KEY pemboleh ubah persekitaran tidak ditetapkan"**
   - Tetapkan `OPENAI_API_KEY` dalam terminal yang sama tempat anda menjalankan aplikasi.
   - Jika anda membuka terminal baharu, tetapkannya sekali lagi sebelum menjalankan aplikasi.

2. **Sambungan ditolak ke `127.0.0.1:8080`**
   - Pastikan perkhidmatan kalkulator MCP sedang berjalan pada port 8080
   - Periksa sama ada perkhidmatan lain menggunakan port 8080

3. **"Pengesahan gagal"**
   - Sahkan bahawa kunci API anda sah
   - Periksa bahawa `OPENAI_BASE_URL` sepadan dengan titik akhir yang ingin anda gunakan

4. **Ralat binaan Maven**
   - Pastikan anda menggunakan Java 25 LTS: `java -version`
   - Cuba bersihkan binaan: `mvnw clean`

### Nyahpepijat

Untuk mendayakan pengelogan nyahpepijat, tambahkan argumen JVM berikut semasa menjalankan aplikasi:
```cmd
java -Dlogging.level.dev.langchain4j=DEBUG -jar target\calculator-llm-client-0.0.1-SNAPSHOT.jar
```

Log mungkin mengandungi data permintaan; gunakan contoh yang tidak sensitif dan semaknya
sebelum berkongsi.

## Konfigurasi

Aplikasi ini dikonfigurasikan untuk:

- Gunakan `MiniMax-M3.1-Flash` secara lalai; tetapkan `MINIMAX_MODEL_ID=MiniMax-M3` untuk
  model semasa yang lain
- Kekalkan nilai legasi atau tersuai `MINIMAX_MODEL_ID` yang dikonfigurasikan secara jelas;
  ketersediaannya bergantung pada titik akhir anda
- Sambung kepada `OPENAI_BASE_URL` jika ia ditetapkan; jika tidak, gunakan `https://api.minimaxi.com/v1` apabila `MINIMAX_REGION=cn_zh`, atau `https://api.minimax.io/v1` secara lalai
- Sambung kepada perkhidmatan MCP di `http://127.0.0.1:8080/mcp` (HTTP boleh strim)
- Gunakan tamat masa 60 saat untuk permintaan

## Kebergantungan

Kebergantungan utama yang digunakan dalam projek ini:
- **LangChain4j**: Untuk integrasi AI dan pengurusan alat
- **LangChain4j MCP**: Untuk sokongan Model Context Protocol
- **LangChain4j OpenAI rasmi**: Untuk integrasi API serasi OpenAI MiniMax
- **Spring Boot**: Untuk rangka kerja aplikasi dan suntikan kebergantungan

## Uji tanpa kelayakan awan

Jalankan `mvn clean verify` untuk melaksanakan ujian permintaan model menggunakan mock setempat,
serta ujian lekapan MCP protokol semasa yang menguji kilang klien pengeluaran.
Tiada permintaan MiniMax atau Azure dibuat. Panggilan model langsung memerlukan
kelayakan anda sendiri dan tidak dibuktikan oleh suit luar talian.

## Lesen

Lihat [lesen](../../../../../../LICENSE) repositori untuk mendapatkan butiran.

## Semak pemahaman anda

Adakah ujian luar talian membuktikan bahawa kelayakan penyedia anda berfungsi? Tidak. Panggilan langsung
memerlukan kelayakan anda sendiri dan deployment yang tersedia.

## Ringkasan

Klien menyambungkan model kepada alat kalkulator yang didedahkan oleh pelayan MCP.

## Langkah seterusnya

Teruskan dengan [menggunakan pelayan dalam VS Code](../../../04-vscode/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan perkhidmatan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Walaupun kami berusaha untuk ketepatan, sila ambil maklum bahawa terjemahan automatik mungkin mengandungi kesilapan atau ketidaktepatan. Dokumen asal dalam bahasa asalnya harus dianggap sebagai sumber yang sahih. Untuk maklumat penting, terjemahan oleh manusia profesional adalah disyorkan. Kami tidak bertanggungjawab terhadap sebarang salah faham atau salah tafsir yang timbul daripada penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->