# Kalkulator keselamatan kandungan

Pelajaran ini menyasarkan [spesifikasi MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Gunakan Java 25 LTS (Temurin 25.0.5.1+2), Maven 3.9.16, Spring Boot 4.1.2 dan
LangChain4j 1.24.1. Klien MCP memilih secara jelas `2026-07-28`, tanpa
sandaran legasi.

Ini ialah cabang pilihan lanjutan bagi
[pelajaran pelaksanaan praktikal](../../../README.md), dianggarkan mengambil masa 60–120
minit, tidak termasuk persediaan, muat turun dan penyediaan awan. Anda sepatutnya
selesa menggunakan Java, menjalankan pelayan MCP HTTP dan menggunakan pemboleh ubah persekitaran.
Ujian luar talian tidak memerlukan sumber Azure; latihan web memerlukan penggunaan model Microsoft
Foundry, sumber Azure Content Safety dan pelayan kalkulator yang sedang
berjalan. Perkhidmatan awan mungkin dikenakan caj.

Anda akan menjejaki gesaan melalui penyaringan, model dan alat kalkulator, serta
mengenal pasti semakan yang tidak menggantikan pengesahan atau kebenaran.
LangChain4j ialah pustaka Java yang menghubungkan model dengan klien MCP. Titik
akhir ialah alamat yang digunakan aplikasi untuk mencapai perkhidmatan. Penggunaan model
ialah model yang disediakan pada titik akhir perkhidmatan.

## Seni bina sistem

Projek ini menunjukkan aplikasi web yang menggunakan semakan keselamatan kandungan sebelum menghantar gesaan pengguna kepada perkhidmatan kalkulator melalui Model Context Protocol (MCP).

![Gambar rajah jujukan yang menunjukkan penyaringan gesaan, panggilan kalkulator dan penyaringan respons.](../../../../../../translated_images/ms/plant.b079fed84e945b7c.webp)

Langkah "Paparkan amaran" dalam gambar rajah tidak lengkap untuk respons yang tidak selamat:
analisis keselamatan yang dipaparkan turut merangkumi teks respons yang ditandai.

### Cara ia berfungsi

1. **Input Pengguna**: Pengguna memasukkan gesaan pengiraan dalam antara muka web
2. **Penyaringan Keselamatan Kandungan (Input)**: Gesaan dianalisis oleh API Azure Content Safety
3. **Keputusan Keselamatan (Input)**:
   - Jika kandungan selamat (tahap keterukan < 2 dalam semua kategori), kandungan diteruskan ke kalkulator
   - Jika kandungan ditandai sebagai berpotensi berbahaya, proses dihentikan dan amaran dipaparkan
4. **Penyepaduan Kalkulator**: Kandungan yang selamat diproses oleh LangChain4j, yang berkomunikasi dengan pelayan kalkulator MCP
5. **Penyaringan Keselamatan Kandungan (Output)**: Respons bot dianalisis oleh API Azure Content Safety
6. **Keputusan Keselamatan (Output)**:
   - Jika respons bot selamat, respons itu dipaparkan kepada pengguna
   - Jika respons bot ditandai sebagai berpotensi berbahaya, medan respons
     memaparkan amaran, tetapi analisis keselamatan yang dipaparkan masih merangkumi
     teks respons yang ditandai
7. **Respons**: Keputusan (jika selamat) dipaparkan kepada pengguna bersama kedua-dua analisis keselamatan

## Gunakan Model Context Protocol dengan perkhidmatan kalkulator

Projek ini menunjukkan cara menggunakan Model Context Protocol (MCP) untuk memanggil perkhidmatan kalkulator MCP daripada LangChain4j. Pelaksanaan ini menggunakan pelayan MCP setempat yang berjalan pada port 8080 untuk menyediakan operasi kalkulator.

### Sediakan Azure Content Safety

Sebelum menggunakan ciri keselamatan kandungan, anda perlu mencipta sumber perkhidmatan Azure Content Safety:

1. Log masuk ke [Portal Azure](https://portal.azure.com)
2. Klik "Create a resource" dan cari "Content Safety"
3. Pilih "Content Safety" dan klik "Create"
4. Masukkan nama unik untuk sumber anda
5. Pilih langganan dan kumpulan sumber anda (atau cipta yang baharu)
6. Pilih rantau yang disokong (semak [Ketersediaan rantau](https://azure.microsoft.com/en-us/global-infrastructure/services/?products=cognitive-services) untuk butiran)
7. Pilih peringkat harga yang sesuai
8. Klik "Create" untuk menggunakan sumber
9. Apabila penggunaan selesai, klik "Go to resource"
10. Dalam anak tetingkap kiri, di bawah "Resource Management", pilih "Keys and Endpoint"
11. Salin salah satu kunci dan URL titik akhir untuk digunakan dalam langkah seterusnya

### Konfigurasikan pemboleh ubah persekitaran

Tetapkan titik akhir model Microsoft Foundry, kunci API dan nama penggunaan sedia ada anda
dalam terminal yang akan memulakan aplikasi. Contoh berikut adalah untuk PowerShell;
gantikan ruang letak secara setempat dan jangan sekali-kali komit kunci:

```powershell
$env:AZURE_OPENAI_ENDPOINT = "https://<resource-name>.openai.azure.com"
$env:AZURE_OPENAI_API_KEY = "<api-key>"
$env:AZURE_OPENAI_DEPLOYMENT = "<deployment-name>"
$env:CONTENT_SAFETY_ENDPOINT = "<content-safety-endpoint>"
$env:CONTENT_SAFETY_KEY = "<content-safety-key>"
```

Dalam shell POSIX, gunakan `export` sebagai ganti:

```sh
export AZURE_OPENAI_ENDPOINT="https://<resource-name>.openai.azure.com"
export AZURE_OPENAI_API_KEY="<api-key>"
export AZURE_OPENAI_DEPLOYMENT="<deployment-name>"
```

Untuk ciri keselamatan kandungan, tetapkan:
```sh
export CONTENT_SAFETY_ENDPOINT="<your_content_safety_endpoint>"
export CONTENT_SAFETY_KEY="<your_content_safety_key>"
```

Aplikasi memerlukan bukti kelayakan yang sah. Tetapan Content Safety yang tiada
menyebabkan nilai ruang letak digunakan, yang tidak boleh digunakan untuk pengesahan; titik akhir
model yang tiada juga menghalang permulaan. Jangan tampal rahsia ke dalam gesaan atau
kongsi output terminal yang mengandungi rahsia tersebut.

### Mulakan pelayan MCP kalkulator

Dalam terminal berasingan, ikut arahan
[pelayan kalkulator Java](../../../../03-GettingStarted/01-first-server/solution/java/README.md)
untuk membina dan menjalankan pelayan pada localhost:8080. Pastikan pelayan terus berjalan semasa menggunakan
aplikasi. Klien bersambung ke `http://127.0.0.1:8080/mcp` melalui Streamable
HTTP.

## Perihalan projek

Projek ini menunjukkan penyepaduan Model Context Protocol (MCP) dengan LangChain4j untuk memanggil perkhidmatan kalkulator. Ciri utama termasuk:

- Menggunakan MCP untuk menyambung kepada perkhidmatan kalkulator bagi operasi matematik asas
- Semakan keselamatan kandungan dua lapisan pada gesaan pengguna dan respons bot
- Penyepaduan dengan model Microsoft Foundry yang telah digunakan melalui LangChain4j
- Menggunakan pengangkutan Streamable HTTP untuk MCP (LangChain4j `StreamableHttpMcpTransport`)
- Dibina dengan Java 25 LTS, Spring Boot 4.1.2 dan LangChain4j 1.24.1

## Bina dan uji

```powershell
mvn clean verify
```

Jalankan ini daripada `04-PracticalImplementation/samples/java/containerapp` dan
jangkakan Maven memaparkan `BUILD SUCCESS`. Jika Maven atau Java tidak ditemui, semak
versi yang dipasang dan terminal `PATH`; jika muat turun kebergantungan gagal, semak
sambungan kepada repositori dan cuba semula selepas mendiagnosis ralat.

Ujian luar talian memulakan pelayan ujian setempat dan menyemak bahawa klien MCP boleh
menemui, menyenaraikan dan memanggil alat menggunakan versi serta pengepala HTTP yang diperlukan.
Ujian lain menggantikan perkhidmatan model dan Content Safety dengan pengganti ujian,
supaya ujian dapat menyemak penyaringan input dan output tanpa Azure. Senarai alat
kalkulator ditetapkan; klien tidak melanggan perubahan senarai alat.

Microsoft Entra ID ialah perkhidmatan pengurusan identiti dan akses Microsoft.
Panggilan langsung kepada Content Safety dan model Microsoft Foundry, Entra ID serta
penggunaan Azure memerlukan bukti kelayakan berasingan dan mesti disemak secara berasingan.
Aplikasi web mengikat kepada `127.0.0.1` secara lalai; semak pengesahan dan perlindungan
HTTP sebelum mendedahkannya di luar mesin anda.

## Penyepaduan Content Safety

Projek ini menyaring input pengguna dan respons sistem:

1. **Penyaringan Input**: Semua gesaan pengguna dianalisis untuk mengesan kategori kandungan berbahaya seperti ucapan kebencian, keganasan, mencederakan diri dan kandungan seksual sebelum diproses.

2. **Penyaringan Output**: Sistem menyemak respons yang dijana melalui
   penapis keselamatan kandungan yang sama. Analisis memaparkan teks yang disemak,
   termasuk respons yang ditandai.

Penyaringan mengurangkan risiko tetapi tidak menjamin bahawa semua kandungan berbahaya
akan dikesan. Semak kategori dan ambang perkhidmatan mengikut kes penggunaan anda.

## Klien web

Aplikasi ini merangkumi antara muka web mesra pengguna yang membolehkan pengguna berinteraksi dengan sistem Kalkulator Keselamatan Kandungan:

### Ciri antara muka web

- Borang yang ringkas dan intuitif untuk memasukkan gesaan pengiraan
- Pengesahan keselamatan kandungan dua lapisan (input dan output)
- Maklum balas masa nyata tentang keselamatan gesaan dan respons
- Penunjuk keselamatan berkod warna untuk memudahkan tafsiran
- Reka bentuk kemas dan responsif yang berfungsi pada pelbagai peranti
- Contoh gesaan selamat untuk membimbing pengguna

### Gunakan klien web

1. Mulakan aplikasi:
   ```sh
   mvn spring-boot:run
   ```

2. Buka pelayar anda dan pergi ke `http://localhost:8087`

3. Masukkan gesaan pengiraan dalam kawasan teks yang disediakan (cth., "Kira jumlah 24.5 dan 17.3")

4. Klik "Submit" untuk memproses permintaan anda

5. Lihat hasilnya, yang akan merangkumi:
   - Analisis keselamatan kandungan bagi gesaan anda
   - Hasil pengiraan (jika gesaan selamat)
   - Analisis keselamatan kandungan bagi respons bot
   - Sebarang amaran keselamatan jika input atau output ditandai

Untuk contoh di atas, respons yang berjaya sepatutnya memaparkan hasil sebanyak `41.8`
serta kedua-dua analisis keselamatan. Kata-kata model mungkin berbeza. Jika permulaan gagal,
semak pemboleh ubah persekitaran dan pastikan kalkulator sedang mendengar pada
port 8080. Jika penyaringan atau panggilan model gagal, semak titik akhir,
penggunaan, bukti kelayakan dan akses perkhidmatan yang berkaitan; jangan terbitkan bukti kelayakan semasa
berkongsi ralat. Tekan Ctrl+C dalam setiap terminal untuk menghentikan kedua-dua proses setempat.
Padam sebarang sumber awan yang dicipta khusus untuk latihan ini setelah selesai.

## Semak dan teruskan

**Semak:** Adakah lulus penyaringan input bermakna respons yang dijana selamat
atau pengguna diberi kebenaran untuk memanggil alat? Tidak. Aplikasi menyaring
respons secara berasingan, dan penyaringan tidak memberikan kebenaran atau menjamin
keselamatan.

Aplikasi menyaring gesaan, memanggil model dan kalkulator untuk input yang diterima,
kemudian menyaring respons. Contoh ini ialah demonstrasi setempat, bukan
sempadan keselamatan untuk pengeluaran.
Kembali ke [latihan pelajaran](../../../README.md#exercise) atau teruskan ke
[amalan terbaik](../../../../08-BestPractices/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan perkhidmatan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Walaupun kami berusaha untuk ketepatan, sila ambil maklum bahawa terjemahan automatik mungkin mengandungi kesilapan atau ketidaktepatan. Dokumen asal dalam bahasa asalnya harus dianggap sebagai sumber yang sahih. Untuk maklumat penting, terjemahan oleh manusia profesional adalah disyorkan. Kami tidak bertanggungjawab terhadap sebarang salah faham atau salah tafsir yang timbul daripada penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->