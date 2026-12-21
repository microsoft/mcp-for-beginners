# Kalkulator keamanan konten

Pelajaran ini menargetkan [spesifikasi MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Gunakan Java 25 LTS (Temurin 25.0.5.1+2), Maven 3.9.16, Spring Boot 4.1.2, dan
LangChain4j 1.24.1. Klien MCP secara eksplisit memilih `2026-07-28`, tanpa
fallback lama.

Ini adalah cabang lanjutan opsional dari
[pelajaran implementasi praktis](../../../README.md), dengan perkiraan durasi 60–120
menit, tidak termasuk penyiapan, pengunduhan, dan penyediaan cloud. Anda sebaiknya
terbiasa dengan Java, menjalankan server MCP HTTP, dan menggunakan variabel lingkungan.
Pengujian offline tidak memerlukan sumber daya Azure; latihan web memerlukan deployment model Microsoft
Foundry, sumber daya Azure Content Safety, dan server kalkulator yang berjalan.
Layanan cloud dapat dikenakan biaya.

Anda akan menelusuri prompt melalui pemeriksaan, model, dan alat kalkulator, serta
mengidentifikasi pemeriksaan mana yang tidak menggantikan autentikasi atau otorisasi.
LangChain4j adalah pustaka Java yang menghubungkan model ke klien MCP. Titik
akhir adalah alamat yang digunakan aplikasi untuk menjangkau layanan. Deployment model
adalah model yang disediakan di titik akhir layanan.

## Arsitektur sistem

Proyek ini mendemonstrasikan aplikasi web yang menggunakan pemeriksaan keamanan konten sebelum meneruskan prompt pengguna ke layanan kalkulator melalui Model Context Protocol (MCP).

![Diagram urutan yang menunjukkan pemeriksaan prompt, pemanggilan kalkulator, dan pemeriksaan respons.](../../../../../../translated_images/id/plant.b079fed84e945b7c.webp)

Langkah "Tampilkan peringatan" pada diagram tidak lengkap untuk respons yang tidak aman:
analisis keamanan yang ditampilkan juga menyertakan teks respons yang ditandai.

### Cara kerjanya

1. **Input Pengguna**: Pengguna memasukkan prompt perhitungan di antarmuka web
2. **Pemeriksaan Keamanan Konten (Input)**: Prompt dianalisis oleh Azure Content Safety API
3. **Keputusan Keamanan (Input)**:
   - Jika konten aman (tingkat keparahan < 2 pada semua kategori), konten diteruskan ke kalkulator
   - Jika konten ditandai berpotensi berbahaya, proses dihentikan dan peringatan ditampilkan
4. **Integrasi Kalkulator**: Konten yang aman diproses oleh LangChain4j, yang berkomunikasi dengan server kalkulator MCP
5. **Pemeriksaan Keamanan Konten (Output)**: Respons bot dianalisis oleh Azure Content Safety API
6. **Keputusan Keamanan (Output)**:
   - Jika respons bot aman, respons tersebut ditampilkan kepada pengguna
   - Jika respons bot ditandai berpotensi berbahaya, kolom respons
     menampilkan peringatan, tetapi analisis keamanan yang ditampilkan tetap menyertakan
     teks respons yang ditandai
7. **Respons**: Hasil (jika aman) ditampilkan kepada pengguna bersama kedua analisis keamanan

## Menggunakan Model Context Protocol dengan layanan kalkulator

Proyek ini mendemonstrasikan cara menggunakan Model Context Protocol (MCP) untuk memanggil layanan kalkulator MCP dari LangChain4j. Implementasi ini menggunakan server MCP lokal yang berjalan di port 8080 untuk menyediakan operasi kalkulator.

### Menyiapkan Azure Content Safety

Sebelum menggunakan fitur keamanan konten, Anda perlu membuat sumber daya layanan Azure Content Safety:

1. Masuk ke [Azure Portal](https://portal.azure.com)
2. Klik "Create a resource" dan cari "Content Safety"
3. Pilih "Content Safety" lalu klik "Create"
4. Masukkan nama unik untuk sumber daya Anda
5. Pilih langganan dan grup sumber daya Anda (atau buat yang baru)
6. Pilih wilayah yang didukung (lihat [Ketersediaan wilayah](https://azure.microsoft.com/en-us/global-infrastructure/services/?products=cognitive-services) untuk detailnya)
7. Pilih tingkat harga yang sesuai
8. Klik "Create" untuk menyebarkan sumber daya
9. Setelah penyebaran selesai, klik "Go to resource"
10. Di panel kiri, di bawah "Resource Management", pilih "Keys and Endpoint"
11. Salin salah satu kunci dan URL titik akhir untuk digunakan pada langkah berikutnya

### Mengonfigurasi variabel lingkungan

Atur titik akhir model Microsoft Foundry, kunci API, dan nama deployment
yang sudah ada di terminal tempat aplikasi akan dijalankan. Contoh berikut
untuk PowerShell; ganti placeholder secara lokal dan jangan pernah mengirimkan kunci:

```powershell
$env:AZURE_OPENAI_ENDPOINT = "https://<resource-name>.openai.azure.com"
$env:AZURE_OPENAI_API_KEY = "<api-key>"
$env:AZURE_OPENAI_DEPLOYMENT = "<deployment-name>"
$env:CONTENT_SAFETY_ENDPOINT = "<content-safety-endpoint>"
$env:CONTENT_SAFETY_KEY = "<content-safety-key>"
```

Di shell POSIX, gunakan `export` sebagai gantinya:

```sh
export AZURE_OPENAI_ENDPOINT="https://<resource-name>.openai.azure.com"
export AZURE_OPENAI_API_KEY="<api-key>"
export AZURE_OPENAI_DEPLOYMENT="<deployment-name>"
```

Untuk fitur keamanan konten, atur:
```sh
export CONTENT_SAFETY_ENDPOINT="<your_content_safety_endpoint>"
export CONTENT_SAFETY_KEY="<your_content_safety_key>"
```

Aplikasi memerlukan kredensial yang valid. Pengaturan Content Safety yang tidak ada
akan menyebabkan nilai placeholder digunakan, yang tidak dapat mengautentikasi; titik akhir
model yang tidak ada juga mencegah aplikasi berjalan. Jangan tempelkan rahasia ke prompt atau
bagikan output terminal yang memuatnya.

### Menjalankan server MCP kalkulator

Di terminal terpisah, ikuti
[petunjuk server kalkulator Java](../../../../03-GettingStarted/01-first-server/solution/java/README.md)
untuk membangun dan menjalankan server di localhost:8080. Biarkan tetap berjalan saat menggunakan
aplikasi. Klien terhubung ke `http://127.0.0.1:8080/mcp` melalui Streamable
HTTP.

## Deskripsi proyek

Proyek ini mendemonstrasikan integrasi Model Context Protocol (MCP) dengan LangChain4j untuk memanggil layanan kalkulator. Fitur utama meliputi:

- Menggunakan MCP untuk terhubung ke layanan kalkulator bagi operasi matematika dasar
- Pemeriksaan keamanan konten dua lapis pada prompt pengguna dan respons bot
- Integrasi dengan model Microsoft Foundry yang telah di-deploy melalui LangChain4j
- Menggunakan transport Streamable HTTP untuk MCP (LangChain4j `StreamableHttpMcpTransport`)
- Dibangun dengan Java 25 LTS, Spring Boot 4.1.2, dan LangChain4j 1.24.1

## Membangun dan menguji

```powershell
mvn clean verify
```

Jalankan ini dari `04-PracticalImplementation/samples/java/containerapp` dan
perkirakan keluaran Maven berupa `BUILD SUCCESS`. Jika Maven atau Java tidak ditemukan, periksa
versi yang terpasang dan terminal `PATH`; jika pengunduhan dependensi gagal, periksa
koneksi registri dan coba lagi setelah mendiagnosis kesalahan.

Pengujian offline menjalankan server pengujian lokal dan memeriksa apakah klien MCP dapat
menemukan, mencantumkan, dan memanggil alat menggunakan versi serta header HTTP yang diwajibkan.
Pengujian lainnya mengganti layanan model dan Content Safety dengan pengganti pengujian,
sehingga pengujian dapat memeriksa pemeriksaan input dan output tanpa Azure. Daftar alat
kalkulator bersifat tetap; klien tidak berlangganan perubahan daftar alat.

Microsoft Entra ID adalah layanan manajemen identitas dan akses milik Microsoft.
Pemanggilan langsung Content Safety, model Microsoft Foundry, Entra ID, dan deployment Azure
memerlukan kredensial terpisah dan harus diperiksa secara terpisah.
Aplikasi web mengikat ke `127.0.0.1` secara default; tinjau autentikasi dan perlindungan
HTTP sebelum mengeksposnya di luar mesin Anda.

## Integrasi Content Safety

Proyek ini memeriksa input pengguna dan respons sistem:

1. **Pemeriksaan Input**: Semua prompt pengguna dianalisis untuk kategori konten berbahaya seperti ujaran kebencian, kekerasan, tindakan menyakiti diri sendiri, dan konten seksual sebelum diproses.

2. **Pemeriksaan Output**: Sistem memeriksa respons yang dihasilkan melalui
   filter keamanan konten yang sama. Analisis menampilkan teks yang diperiksa,
   termasuk respons yang ditandai.

Pemeriksaan mengurangi risiko, tetapi tidak menjamin bahwa semua konten berbahaya
terdeteksi. Tinjau kategori dan ambang layanan sesuai kebutuhan Anda.

## Klien web

Aplikasi ini menyertakan antarmuka web yang mudah digunakan, yang memungkinkan pengguna berinteraksi dengan sistem Kalkulator Keamanan Konten:

### Fitur antarmuka web

- Formulir sederhana dan intuitif untuk memasukkan prompt perhitungan
- Validasi keamanan konten dua lapis (input dan output)
- Umpan balik real-time mengenai keamanan prompt dan respons
- Indikator keamanan berkode warna agar mudah dipahami
- Desain rapi dan responsif yang berfungsi di berbagai perangkat
- Contoh prompt aman untuk memandu pengguna

### Menggunakan klien web

1. Jalankan aplikasi:
   ```sh
   mvn spring-boot:run
   ```

2. Buka browser Anda dan kunjungi `http://localhost:8087`

3. Masukkan prompt perhitungan di area teks yang disediakan (misalnya, "Hitung jumlah 24.5 dan 17.3")

4. Klik "Submit" untuk memproses permintaan Anda

5. Lihat hasilnya, yang akan mencakup:
   - Analisis keamanan konten dari prompt Anda
   - Hasil perhitungan (jika prompt aman)
   - Analisis keamanan konten dari respons bot
   - Peringatan keamanan apa pun jika input atau output ditandai

Untuk contoh di atas, respons yang berhasil seharusnya menampilkan hasil sebesar `41.8`
serta kedua analisis keamanan. Susunan kata model dapat bervariasi. Jika aplikasi gagal berjalan,
periksa variabel lingkungan dan pastikan kalkulator mendengarkan di
port 8080. Jika pemeriksaan atau pemanggilan model gagal, periksa titik akhir terkait,
deployment, kredensial, dan akses layanan; jangan publikasikan kredensial saat
membagikan kesalahan. Tekan Ctrl+C di setiap terminal untuk menghentikan kedua proses lokal.
Hapus sumber daya cloud yang dibuat hanya untuk latihan ini setelah selesai.

## Periksa dan lanjutkan

**Periksa:** Apakah lolos pemeriksaan input berarti respons yang dihasilkan aman
atau pengguna berwenang memanggil alat? Tidak. Aplikasi memeriksa respons
secara terpisah, dan pemeriksaan tidak memberikan izin atau menjamin
keamanan.

Aplikasi memeriksa prompt, memanggil model dan kalkulator untuk input yang diterima,
lalu memeriksa respons. Contoh ini adalah demonstrasi lokal, bukan
batas keamanan produksi.
Kembali ke [latihan pelajaran](../../../README.md#exercise) atau lanjutkan ke
[praktik terbaik](../../../../08-BestPractices/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan layanan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Meskipun kami berupaya untuk mencapai akurasi, harap diketahui bahwa terjemahan otomatis mungkin mengandung kesalahan atau ketidakakuratan. Dokumen asli dalam bahasa aslinya harus dianggap sebagai sumber yang sah. Untuk informasi penting, disarankan menggunakan terjemahan profesional oleh manusia. Kami tidak bertanggung jawab atas kesalahpahaman atau penafsiran yang keliru yang timbul dari penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->