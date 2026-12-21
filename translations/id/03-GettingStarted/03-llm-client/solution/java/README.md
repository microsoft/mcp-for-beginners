# Klien LLM Calculator

> [!NOTE]
> Pelajaran ini menargetkan [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
> Pelajaran ini menggunakan LangChain4j 1.24.1 dan Spring Boot 4.1.2. Klien secara eksplisit memilih
> `2026-07-28`, sehingga tidak pernah diam-diam beralih ke handshake lama.
> Mulai server bab 1 dengan Spring AI 2.1.0 `MODERN` transport.

Aplikasi Java yang menunjukkan cara menggunakan LangChain4j untuk terhubung ke layanan MCP (Model Context Protocol) kalkulator melalui API MiniMax yang kompatibel dengan OpenAI.
LLM adalah model bahasa besar. Definisi alat memberi tahu model operasi
apa saja yang tersedia dan argumen apa yang diterimanya.

## Yang akan Anda pelajari

Hubungkan model ke server kalkulator dan periksa responsnya.

## Prasyarat

- Java 25 LTS (Temurin 25.0.5.1+2)
- Maven 3.9.16 (atau gunakan Maven wrapper yang disertakan)
- Kunci API MiniMax
- Server [kalkulator](../../../01-first-server/solution/java/README.md)
  yang berjalan di `http://127.0.0.1:8080/mcp`

Jalankan perintah dari direktori ini. Permintaan ke penyedia dapat menimbulkan biaya.
Contoh prompt dan definisi alat dikirim ke MiniMax; gunakan
contoh yang tidak sensitif jika Anda mengubahnya.

Untuk setiap pemanggilan alat yang disarankan model, tinjau nama dan argumen yang ditampilkan.
Masukkan `y` untuk menyetujuinya; jawaban lain, atau menjalankannya tanpa konsol interaktif,
akan menolak pemanggilan tersebut. Persetujuan tidak membuktikan bahwa alat aman.

## Dapatkan kunci API

Aplikasi ini menggunakan API MiniMax yang kompatibel dengan OpenAI. Ikuti langkah-langkah berikut untuk mendapatkan kunci dan endpoint Anda:

### 1. Pilih endpoint
1. Gunakan `https://api.minimax.io/v1` untuk endpoint global
2. Gunakan `https://api.minimaxi.com/v1` untuk endpoint Tiongkok

### 2. Buat kunci API
1. Buat kunci API MiniMax dari akun MiniMax Anda
2. Simpan kunci di tempat yang aman

### 3. Atur variabel lingkungan

#### Di Windows (Command Prompt):
```cmd
set OPENAI_API_KEY=your_minimax_api_key_here
set OPENAI_BASE_URL=https://api.minimax.io/v1
set MINIMAX_MODEL_ID=MiniMax-M3.1-Flash
```

#### Di Windows (PowerShell):
```powershell
$env:OPENAI_API_KEY="your_minimax_api_key_here"
$env:OPENAI_BASE_URL="https://api.minimax.io/v1"
$env:MINIMAX_MODEL_ID="MiniMax-M3.1-Flash"
```

#### Di macOS/Linux:
```bash
export OPENAI_API_KEY=your_minimax_api_key_here
export OPENAI_BASE_URL=https://api.minimax.io/v1
export MINIMAX_MODEL_ID=MiniMax-M3.1-Flash
```

## Penyiapan dan instalasi

1. **Klon atau buka direktori proyek**

2. **Instal dependensi**:
   ```cmd
   mvnw clean install
   ```
   Di macOS/Linux:
   ```bash
   ./mvnw clean install
   ```
   Atau jika Maven telah terinstal secara global:
   ```cmd
   mvn clean install
   ```

3. **Atur variabel lingkungan** (lihat bagian "Mendapatkan Kunci API" di atas)

4. **Mulai Layanan MCP Calculator**:
   Mulai server kalkulator yang ditautkan sebelum klien. Endpoint Streamable HTTP-nya
   adalah `http://127.0.0.1:8080/mcp`.

## Jalankan aplikasi

Di Windows:

```cmd
mvnw clean package
java -jar target\calculator-llm-client-0.0.1-SNAPSHOT.jar
```

Di macOS/Linux:

```bash
./mvnw clean package
java -jar target/calculator-llm-client-0.0.1-SNAPSHOT.jar
```

## Cara kerja aplikasi

Aplikasi ini menunjukkan tiga interaksi utama dengan layanan kalkulator:

1. **Penjumlahan**: Menghitung jumlah 24.5 dan 17.3
2. **Akar Kuadrat**: Menghitung akar kuadrat dari 144
3. **Bantuan**: Menampilkan fungsi kalkulator yang tersedia

## Keluaran yang diharapkan

Jika berjalan dengan baik, Anda akan melihat keluaran yang mirip dengan:
Pilihan kata dan alat yang digunakan model dapat bervariasi.

```text
The sum of 24.5 and 17.3 is 41.8.
The square root of 144 is 12.
The calculator service provides the following functions: add, subtract, multiply, divide, sqrt, power...
```

## Pemecahan masalah

### Masalah umum

1. **"OPENAI_API_KEY variabel lingkungan tidak diatur"**
   - Atur `OPENAI_API_KEY` di terminal yang sama tempat Anda menjalankan aplikasi.
   - Jika Anda membuka terminal baru, atur kembali sebelum menjalankan aplikasi.

2. **Koneksi ditolak ke `127.0.0.1:8080`**
   - Pastikan layanan MCP calculator berjalan di port 8080
   - Periksa apakah layanan lain menggunakan port 8080

3. **"Autentikasi gagal"**
   - Pastikan kunci API Anda valid
   - Periksa apakah `OPENAI_BASE_URL` sesuai dengan endpoint yang ingin Anda gunakan

4. **Kesalahan build Maven**
   - Pastikan Anda menggunakan Java 25 LTS: `java -version`
   - Coba bersihkan build: `mvnw clean`

### Debugging

Untuk mengaktifkan pencatatan debug, tambahkan argumen JVM berikut saat menjalankan aplikasi:
```cmd
java -Dlogging.level.dev.langchain4j=DEBUG -jar target\calculator-llm-client-0.0.1-SNAPSHOT.jar
```

Log dapat berisi data permintaan; gunakan contoh yang tidak sensitif dan tinjau log
sebelum membagikannya.

## Konfigurasi

Aplikasi dikonfigurasi untuk:

- Menggunakan `MiniMax-M3.1-Flash` secara default; atur `MINIMAX_MODEL_ID=MiniMax-M3` untuk model lain yang saat ini tersedia
  lainnya yang saat ini tersedia
- Mempertahankan nilai `MINIMAX_MODEL_ID` lama atau khusus yang dikonfigurasi secara eksplisit;
  ketersediaannya bergantung pada endpoint Anda
- Terhubung ke `OPENAI_BASE_URL` jika variabel ini diatur; jika tidak, gunakan `https://api.minimaxi.com/v1` jika `MINIMAX_REGION=cn_zh`tidak, atau `https://api.minimax.io/v1` secara default
- Terhubung ke layanan MCP di `http://127.0.0.1:8080/mcp` (Streamable HTTP)
- Menggunakan batas waktu 60 detik untuk permintaan

## Dependensi

Dependensi utama yang digunakan dalam proyek ini:
- **LangChain4j**: Untuk integrasi AI dan pengelolaan alat
- **LangChain4j MCP**: Untuk dukungan Model Context Protocol
- **LangChain4j OpenAI official**: Untuk integrasi API MiniMax yang kompatibel dengan OpenAI
- **Spring Boot**: Untuk framework aplikasi dan injeksi dependensi

## Uji tanpa kredensial cloud

Jalankan `mvn clean verify` untuk menjalankan pengujian permintaan model dengan mock lokal,
serta pengujian fixture MCP protokol terkini yang menggunakan factory klien produksi.
Tidak ada permintaan ke MiniMax atau Azure. Pemanggilan model langsung memerlukan
kredensial Anda sendiri dan tidak dibuktikan oleh rangkaian pengujian offline.

## Lisensi

Lihat [lisensi](../../../../../../LICENSE) repositori untuk mengetahui detailnya.

## Uji pemahaman Anda

Apakah pengujian offline membuktikan bahwa kredensial penyedia Anda berfungsi? Tidak. Pemanggilan langsung
memerlukan kredensial Anda sendiri dan deployment yang tersedia.

## Ringkasan

Klien menghubungkan model ke alat kalkulator yang disediakan oleh server MCP.

## Berikutnya

Lanjutkan dengan [menggunakan server di VS Code.](../../../04-vscode/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan layanan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Meskipun kami berupaya untuk mencapai akurasi, harap diketahui bahwa terjemahan otomatis mungkin mengandung kesalahan atau ketidakakuratan. Dokumen asli dalam bahasa aslinya harus dianggap sebagai sumber yang sah. Untuk informasi penting, disarankan menggunakan terjemahan profesional oleh manusia. Kami tidak bertanggung jawab atas kesalahpahaman atau penafsiran yang keliru yang timbul dari penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->