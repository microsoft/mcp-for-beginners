# Pengantar Model Context Protocol (MCP)

[![Video opsional: pengantar Model Context Protocol](../../../translated_images/id/01.a467036d886b5fb5.webp)](https://youtu.be/agBbdiOPLQA)

Video ini opsional; pelajaran tertulis ini memuat informasi yang Anda perlukan.
Video ini memiliki teks otomatis dalam bahasa Inggris, tetapi keakuratannya belum
diverifikasi. Video ini mungkin menjelaskan revisi protokol yang lebih lama.

Pelajaran ini mengacu pada [spesifikasi MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Asisten AI mungkin perlu mencari dokumen atau menghitung hasil sebelum
menjawab. Bagaimana aplikasinya terhubung ke fitur-fitur ini tanpa
membangun integrasi yang berbeda untuk masing-masing fitur? MCP menyediakan cara bersama bagi
aplikasi untuk berkomunikasi dengan perangkat lunak yang menawarkan fitur tersebut.

**Perkiraan waktu:** 20–40 menit untuk mempelajari konsep, di luar penyiapan. Tidak diperlukan
instalasi, akun, kunci API, atau pengalaman pemrograman untuk membaca
pelajaran ini atau menyelesaikan latihan pemikirannya. Pengalaman menggunakan asisten AI
akan membantu, tetapi tidak wajib. Praktik lokal opsional di bagian akhir memerlukan
tambahan 45–90 menit, di luar waktu pengunduhan paket.

## Tujuan pembelajaran

Setelah pelajaran ini, Anda akan dapat:

- Menjelaskan apa yang dihubungkan MCP dan mengapa protokol bersama membantu.
- Mengidentifikasi host, klien, server, dan model dalam interaksi sederhana.
- Membedakan tool, resource, dan prompt.
- Menjelaskan peran izin dan persetujuan pengguna dalam permintaan tool.

## Apa itu Model Context Protocol?

Protokol **Model Context Protocol (MCP)** adalah **protokol terbuka** yang memungkinkan
aplikasi AI terhubung ke data dan operasi. Sebuah **protokol** adalah serangkaian aturan
untuk bertukar pesan. Sebuah **model bahasa besar (LLM)** adalah model yang dilatih
untuk memahami dan menghasilkan bahasa. Sebuah **tool** adalah operasi yang dapat diminta aplikasi,
seperti pencarian atau perhitungan. Sebuah **server** MCP adalah program
yang menawarkan tool atau data. Sebuah **klien** MCP adalah bagian dari aplikasi yang
mengirim permintaan ke server. Antarmuka pemrograman aplikasi (API) adalah
cara bagi perangkat lunak untuk meminta fungsi dari komponen lain. LLM dapat
menyarankan tindakan, tetapi aplikasi memutuskan apakah akan melakukannya dan
hasil apa yang akan dibagikan dengan model.

---

## Mengapa protokol bersama penting

Seiring berkembangnya aplikasi AI, protokol bersama dapat mempermudah integrasi untuk
dibangun, diubah, dan digunakan kembali. MCP membantu dengan:

- Menyediakan antarmuka bersama antara klien aplikasi dan server
- Mengurangi solusi khusus sekali pakai yang rentan rusak
- Memungkinkan server yang kompatibel digunakan kembali di berbagai aplikasi host

Ikuti
[repositori resmi MCP](https://github.com/modelcontextprotocol/modelcontextprotocol)
untuk mengetahui perubahan protokol dan tata kelolanya. Protokol terbuka tidak menjamin
bahwa setiap implementasi mendukung revisi atau fitur opsional yang sama.

## Cara MCP mengurangi pekerjaan integrasi yang berulang

Tanpa protokol bersama, aplikasi mungkin memerlukan integrasi terpisah
untuk setiap tool atau sumber data. MCP menggantikan sebagian pekerjaan berulang itu dengan
pesan bersama. Setiap server tetap memerlukan integrasinya sendiri dengan layanan
yang disediakannya, dan kompatibilitas serta pemeliharaan tetap penting.

### Manfaat protokol bersama

| Manfaat | Deskripsi |
| --- | --- |
| Kompatibilitas | Cara bersama bagi berbagai aplikasi untuk berkomunikasi |
| Konsistensi | Format pesan bersama |
| Penggunaan kembali | Server dapat dibagikan dengan host yang memiliki izin untuk menggunakannya |
| Kecepatan pengembangan | Pustaka bersama mengurangi pekerjaan integrasi yang berulang |

---

## Arsitektur MCP

MCP mengikuti **model klien-server**, dengan peran berikut:

- **Host MCP** adalah aplikasi, seperti editor kode atau asisten, yang mengoordinasikan
  akses model, interaksi pengguna, dan izin. Host dapat menggunakan model lokal
  atau penyedia model jarak jauh.
- **Klien MCP** adalah komponen protokol di dalam host yang mengirim permintaan ke
  server MCP.
- **Server MCP** menawarkan tool, resource, prompt, dan fitur protokol lainnya.

### Apa yang dapat ditawarkan server

- **Resource** – Data yang dapat dibaca klien, seperti dokumen.
- **Prompt** – Templat pesan yang dapat digunakan kembali untuk membantu pengguna atau aplikasi
  mengarahkan model.
- **Tool** – Operasi yang dapat diminta klien, seperti pencarian atau perhitungan.

Detail protokol opsional berikut tidak diperlukan untuk latihan:

- **Input tambahan** – Jika server memerlukan informasi lebih lanjut untuk menyelesaikan
  operasi, server dapat meminta host untuk meminta informasi tersebut. Host dapat bertanya kepada
  pengguna, memeriksa aturannya, dan mengirim permintaan baru dengan jawaban yang disetujui.
- **Sampling** – Fitur lama yang memungkinkan server meminta host menggunakan
  modelnya. Sampling sudah tidak direkomendasikan (tidak lagi disarankan untuk
  implementasi baru) dalam MCP `2026-07-28`. Server baru sebaiknya tidak mengadopsi Sampling.
  Server yang memerlukan model dapat menggunakan koneksi terpisah yang disetujui ke
  layanan penyedia model. MCP tidak menjalankan model.
- **Roots** – Fitur lama untuk membagikan lokasi sistem berkas dengan server.
  Roots sudah tidak direkomendasikan (tidak lagi disarankan untuk implementasi baru) dalam MCP
  `2026-07-28`. Gunakan input tool, pengidentifikasi resource, atau konfigurasi server
  tepercaya sebagai gantinya.

### Cara pesan dikirim

MCP mendefinisikan pesan dan cara pengirimannya:

- **Pesan**: MCP menggunakan JSON-RPC 2.0, cara umum bagi perangkat lunak untuk mengirim
  permintaan dan respons.
- **Transport**: Input dan output standar (stdio) memungkinkan host berkomunikasi
  dengan program lokal. Streamable HTTP terhubung ke server melalui HTTP;
  server dapat berjalan di komputer yang sama atau komputer lain. Server dapat menggunakan server-sent
  events (SSE) untuk mengirim respons secara bertahap saat setiap bagian siap. Transport HTTP+SSE
  yang lebih lama sudah tidak direkomendasikan (tidak lagi disarankan untuk implementasi baru).

Anda belum perlu menghafal detail pesan. Dalam MCP `2026-07-28`, setiap
permintaan menyertakan detail protokol dan klien dalam metadata (informasi tambahan
yang dilampirkan pada permintaan). Server dapat memberi tahu klien
fitur yang didukungnya. Jika versi protokol keduanya tidak cocok, server
mengembalikan kesalahan. Aplikasi tetap bertanggung jawab melacak statusnya sendiri
dan memutuskan siapa yang boleh melakukan setiap tindakan.

---

## Cara kerja permintaan MCP

Misalnya, asisten dapat menggunakan server kalkulator untuk menjawab pertanyaan:

1. Pengguna mengajukan pertanyaan kepada host. Host memeriksa fitur yang
   ditawarkan server dan mencantumkan tool yang tersedia melalui klien MCP-nya.
2. Model menerima konteks dan deskripsi tool yang diizinkan, lalu dapat mengusulkan
   pemanggilan tool.
3. Host memeriksa aturannya untuk tindakan yang diizinkan, memperoleh persetujuan yang diperlukan,
   dan mengirim panggilan melalui klien. Server secara terpisah memeriksa
   apakah permintaan tersebut diizinkan.
4. Server melakukan operasi dan mengembalikan hasilnya ke host.
   Host dapat membagikannya dengan model, lalu menampilkan jawaban kepada pengguna.

Diagram berikut juga menunjukkan server kedua yang bersifat opsional. Host
berkomunikasi dengan modelnya secara terpisah dari klien MCP-nya.

```mermaid
---
title: How an application uses MCP
description: >-
  An application connects separately to its AI model and to local or remote
  MCP servers.
---
graph TD
    accTitle: How an application uses MCP
    accDescr: The application connects to an AI model separately from two MCP clients. One client connects to a local calculator server over standard input and output; the other connects to a remote search server over Streamable HTTP.
    User[User] <-->|Question and answer| H[Application and permission rules]
    H <-->|Model connection| A[Local or remote AI model]
    subgraph Host["Application's MCP clients"]
        H <-->|MCP messages| C1[MCP client A]
        H <-->|MCP messages| C2[MCP client B]
    end
    C1 <-->|MCP over stdio| S1[Local calculator server]
    C2 <-->|MCP over Streamable HTTP| S2[Remote search server]
```

**Alternatif teks:** Aplikasi berkomunikasi dengan model AI secara terpisah.
Aplikasi menggunakan satu klien MCP untuk berkomunikasi dengan server kalkulator lokal dan klien MCP lain
untuk berkomunikasi dengan server pencarian jarak jauh. Pengguna mengirim pertanyaan ke aplikasi
dan menerima jawabannya.

## Membangun server nanti

Server MCP memungkinkan aplikasi AI menggunakan lebih banyak tool dan data.

Setelah pelajaran tentang konsep dasar, pelajaran memulai akan memandu Anda
membangun server dan klien. Kit pengembangan perangkat lunak (SDK) menyediakan
pustaka dan contoh untuk bekerja dengan MCP:

- [Python SDK](https://github.com/modelcontextprotocol/python-sdk)

- [TypeScript SDK](https://github.com/modelcontextprotocol/typescript-sdk)

- [Java SDK](https://github.com/modelcontextprotocol/java-sdk)

- [C# SDK](https://github.com/modelcontextprotocol/csharp-sdk)

Pelajaran [server pertama](../03-GettingStarted/01-first-server/README.md) adalah
titik awal praktik setelah konsep dasar. Bagian
[implementasi praktis](../04-PracticalImplementation/README.md) merupakan
referensi opsional untuk nanti. Ikuti panduan penyiapan dan kompatibilitas
setiap pelajaran; versi SDK saja tidak menjamin kompatibilitas protokol.

## Contoh penggunaan MCP

MCP memungkinkan aplikasi AI menggunakan berbagai tool dan data:

| Penerapan | Deskripsi |
| --- | --- |
| Informasi bisnis | Menemukan informasi dalam sistem bisnis yang disetujui |
| Tugas multi-langkah | Menggabungkan tool yang diizinkan untuk menyelesaikan tugas |
| Aplikasi teks, gambar, dan audio | Bekerja dengan jenis konten yang didukung |
| Data terkini | Mengambil informasi terbaru dari sumber data |

### Antarmuka bersama, bukan API model

Analogi USB-C berguna untuk memahami antarmuka bersama, tetapi memiliki
keterbatasan. MCP menstandarkan komunikasi antara klien aplikasi dan server,
bukan cara model bahasa membuat jawaban atau cara setiap layanan bekerja. Server
tetap memerlukan kode untuk terhubung ke sumber datanya, dan host tetap perlu
terhubung ke model bahasa, memeriksa izinnya, dan mendukung versi MCP
yang sama dengan server-servernya.

Server dapat menawarkan beberapa tool. Setiap tool memiliki nama, deskripsi, dan
skema input (deskripsi informasi yang diharapkan). Klien yang kompatibel
dapat mencantumkan tool dan meminta server menjalankan salah satunya. Tool adalah satu
operasi yang ditawarkan server, bukan nama lain untuk server.

### Akses ke informasi

Server juga dapat menyediakan informasi bagi aplikasi. Misalnya, sebuah
server dapat memungkinkan aplikasi menemukan dokumen di perpustakaan perusahaan.
Server lain dapat menawarkan tool untuk mengirim email atau memperbarui catatan. Klien dapat membaca
dokumen sebagai resource atau meminta server menjalankan tool pencarian; resource dan
tool adalah fitur yang berbeda.

Setelah server disiapkan dan disetujui untuk digunakan, host dapat mengetahui
fitur yang ditawarkannya dan mencantumkan tool atau resource yang diizinkan melalui
format standar. Konfigurasi, detail masuk, persetujuan pengguna, atau model yang didukung
mungkin tetap diperlukan. Deskripsi dan konten yang dikembalikan adalah data yang tidak tepercaya, bukan
izin untuk mengesampingkan aturan host.

Diagram berikut menunjukkan aplikasi yang menggunakan dua server untuk
informasi dan operasi yang berbeda.

### Contoh: aplikasi dengan dua server

```mermaid
---
title: An application connected to two MCP servers
description: >-
  An application connects to its AI model and to two servers that offer
  information and tools.
---
graph TD
    accTitle: An application connected to two MCP servers
    accDescr: The user asks the application a question. The application connects to its AI model and separately connects to two MCP servers that provide information and tools. The application controls which results it shares with the model.
    User <-->|Prompt and response| Host
    Host <-->|Model connection| LLM
    Host <-->|MCP client A| ServerA
    Host <-->|MCP client B| ServerB
    subgraph ServerA["MCP server A"]
        KnowledgeA[Information A]
        ToolsA[Tools]
    end

    subgraph ServerB["MCP server B"]
        KnowledgeB[Information B]
        ToolsB[Tools]
    end
```

**Alternatif teks:** Pengguna mengajukan pertanyaan kepada aplikasi. Aplikasi
menggunakan koneksi model untuk model AI dan klien MCP terpisah untuk dua
server. Setiap server dapat menyediakan informasi dan tool. Aplikasi
mengontrol hasil mana yang dibagikan dengan model.

Host menggabungkan tool dan data yang diizinkan dari beberapa server. MCP tidak
secara otomatis menghubungkan server satu sama lain. Server juga dapat menggunakan
klien MCP untuk terhubung ke server lain, tetapi hal itu memerlukan penyiapan,
detail masuk, izin, dan pemeriksaan keamanan tersendiri.

Menggabungkan server tidak menggabungkan izin mereka. Berikan setiap koneksi hanya
akses yang diperlukannya. Jangan pernah meneruskan token akses suatu layanan (kredensial yang
membuktikan hak akses) ke layanan lain.

### Opsional: input tambahan selama pemanggilan tool

Contoh opsional ini menjelaskan lebih lanjut fitur input tambahan di atas. Jika
server tidak dapat menyelesaikan operasi tanpa informasi lebih lanjut, server memintanya
kepada host. Host memutuskan apakah akan bertanya kepada pengguna dan apakah jawabannya
diizinkan. Host kemudian mengirim permintaan baru ke server. Server mengembalikan
hasil ke host, yang memutuskan informasi apa yang dibagikan dengan model.

## Manfaat dan batasan praktis

MCP dapat membantu aplikasi untuk:

- **Menemukan informasi terkini**: Model dapat menggunakan informasi dari sumber di luar
  data pelatihannya.
- **Menggunakan operasi khusus**: Model dapat meminta tool melakukan tugas yang tidak dapat
  dilakukannya sendiri.
- **Menggunakan konteks tambahan**: Informasi yang diambil dapat membantu menjawab pertanyaan,
  tetapi bisa saja tidak lengkap, salah, atau berbahaya dan perlu diperiksa.
- **Mengontrol data yang dibagikan**: Host dapat membatasi data yang mencapai model.
  MCP saja tidak menjamin privasi atau mencegah data sensitif masuk ke
  prompt, log, atau hasil tool

## Praktik opsional: menjalankan server kalkulator lokal

Latihan pemikiran di bawah tidak memerlukan perangkat lunak. Jika Anda ingin melihat
klien MCP berkomunikasi dengan server nyata, jalankan pengujian kalkulator Python
di repositori. Pengujian ini memulai server sebagai proses lokal, memeriksa dukungan
protokolnya, dan memanggil tool kalkulatornya melalui input dan output standar
(stdio). Pengujian ini tidak memanggil layanan cloud atau memerlukan kunci API. Kode sumber
server dan pengujiannya berada di
[`03-GettingStarted/samples/python`](../03-GettingStarted/samples/python/README.md).

**Persyaratan:** Salinan lokal repositori ini, CPython 3.13.17, dan
koneksi internet untuk mengunduh paket. Unduh dan ekstrak repositori,
atau gunakan checkout yang sudah ada. Dalam perintah ini, root repositori adalah
folder yang berisi `03-GettingStarted`; mulailah dari sana. Contoh ini menetapkan versi
Python MCP SDK ke 2.3.0. Perintah ini membuat lingkungan virtual di dalam
folder contoh, sehingga paket tidak diinstal ke Python sistem Anda. Anda
tidak perlu mengaktifkan lingkungan atau memulai server sendiri.

1. Pindah ke folder contoh dan periksa apakah Python sudah terinstal. Perintah
   versi seharusnya menampilkan `Python 3.13.17`.
2. Buat lingkungan terisolasi, instal dependensi contoh dan pengujian,
   lalu jalankan pengujian.

**PowerShell (Windows):**

```powershell
cd 03-GettingStarted
cd samples\python
python --version
python -m venv .venv
$d = '.\.venv\Scripts'
$p = "$d\python.exe"
& $p -m pip install `
  -r requirements.txt `
  'pytest>=9.2.0,<10'
& $p -m pytest -q `
  test_calculator.py
```

**Bash (macOS dan Linux):**

```bash
cd 03-GettingStarted
cd samples/python
python3 --version
python3 -m venv .venv
p=.venv/bin/python
"$p" -m pip install \
  -r requirements.txt \
  'pytest>=9.2.0,<10'
"$p" -m pytest -q \
  test_calculator.py
```

**Hasil yang diharapkan:** Pytest melaporkan `1 passed`. Pengujian ini memastikan bahwa
klien menemukan dukungan server untuk MCP `2026-07-28`, lalu memanggil
alat kalkulator untuk memeriksa bahwa penjumlahan, pengurangan, perkalian, dan
pembagian memberikan hasil yang diharapkan dan pembagian dengan nol menghasilkan kesalahan.

**Pemecahan masalah:** Jika Python melaporkan versi yang berbeda, instal CPython
3.13.17 dan gunakan interpreter tersebut untuk membuat lingkungan. Jika Anda melihat
`ModuleNotFoundError` for `mcp` or `pytest`, `pip install` perintah
di atas, lalu jalankan pengujian dengan executable Python dari lingkungan virtual yang sama
yang digunakan. Jika folder contoh tidak ditemukan, kembali ke root repositori
dan coba lagi. Pengujian yang gagal menyertakan pernyataan atau kesalahan server yang perlu
ditangani; jangan menganggapnya sebagai hasil yang berhasil.

## Latihan: telusuri sebuah permintaan

Latihan ini tidak memerlukan perangkat lunak atau akun. Bayangkan Anda meminta asisten
untuk menghitung `12 + 8`. Host-nya memiliki akses ke server MCP kalkulator.

1. Identifikasi host, klien, server, dan model dalam skenario ini.
2. Telusuri permintaan dari pertanyaan pengguna hingga jawaban. Siapa yang menentukan
   apakah kalkulasi yang diusulkan dijalankan?
3. Jika server juga menawarkan alat untuk menghapus file, apakah saran model saja seharusnya mengizinkan tindakan itu?
   Jika server juga menawarkan alat untuk menghapus file, apakah saran model saja seharusnya mengizinkan tindakan itu?

### Uji pemahaman Anda

1. Aplikasi asisten adalah **host**. Klien MCP-nya **mengirim** permintaan ke kalkulator
   server **server**. Bahasa **model** menafsirkan
   pertanyaan dan mungkin mengusulkan kalkulasi.
2. Host memberikan deskripsi alat yang diizinkan kepada model. Jika model
   mengusulkan kalkulasi, host memeriksa kebijakan dan persetujuan yang diperlukan,
   lalu kliennya mengirim permintaan ke server. Server mengembalikan `20`;
   host dapat meneruskan hasil tersebut ke model dan menampilkan jawabannya. Tidak ada server yang
   benar-benar dijalankan dalam latihan pemikiran ini.
3. Tidak. Host harus menegakkan kebijakannya dan memperoleh persetujuan yang diperlukan;
   server secara terpisah menegakkan kontrol akses. Perlakukan hasil alat sebagai
   data yang tidak tepercaya, bukan instruksi untuk melewati pemeriksaan tersebut.

Jika Anda tertukar antara klien dan server, baca kembali [arsitektur MCP](#mcp-architecture)
dan baca alternatif teks setelah diagramnya. Jika Anda tidak yakin tentang
persetujuan, tinjau [Cara kerja permintaan MCP](#how-an-mcp-request-works).

## Hal-hal penting

Berikut hal-hal penting dalam menggunakan MCP:

- **MCP** menstandarkan cara klien aplikasi berkomunikasi dengan server yang
  menyediakan alat dan data; integrasi model terpisah
- Memudahkan **penambahan alat dan data** ke aplikasi
- Menggunakan **pesan yang konsisten** untuk komunikasi
- Memungkinkan aplikasi **menggunakan kembali server yang kompatibel** untuk lebih banyak tugas

## Sumber daya tambahan

- [Repositori GitHub MCP](https://github.com/modelcontextprotocol)

## Lanjutkan perjalanan

Sebelumnya: [Ikhtisar kurikulum](../README.md) · Berikutnya:
[Konsep inti](../01-CoreConcepts/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan layanan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Meskipun kami berupaya untuk mencapai akurasi, harap diketahui bahwa terjemahan otomatis mungkin mengandung kesalahan atau ketidakakuratan. Dokumen asli dalam bahasa aslinya harus dianggap sebagai sumber yang sah. Untuk informasi penting, disarankan menggunakan terjemahan profesional oleh manusia. Kami tidak bertanggung jawab atas kesalahpahaman atau penafsiran yang keliru yang timbul dari penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->