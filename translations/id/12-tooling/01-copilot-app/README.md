# Menggunakan server MCP di aplikasi GitHub Copilot

Pelajaran ini menargetkan [spesifikasi MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Sebelumnya:** [Ikhtisar Modul 12](../README.md)

**Tingkat:** Menengah. **Waktu:** 45–90 menit, tidak termasuk instalasi,
pengunduhan dependensi, dan penyediaan cloud.

Hubungkan server dokumentasi dan kalkulator lokal ke aplikasi
[aplikasi GitHub Copilot](https://docs.github.com/en/copilot/how-tos/github-copilot-app/customize-github-copilot-app).
Aplikasi ini adalah **host**: klien MCP-nya terhubung ke setiap server dan menyediakan
alat bagi agen. Sebuah **alat** adalah operasi yang ditawarkan server, seperti
menambahkan dua angka. Prompt saja tidak membuktikan bahwa alat dijalankan; periksa
pemanggilan alat dan hasilnya.

Latihan menggunakan dua cara untuk berkomunikasi, yang disebut **transport**. HTTP terhubung
ke endpoint jaringan, atau URL. Dengan **stdio**, aplikasi memulai proses server lokal
dan bertukar pesan melalui input dan output standarnya.

## Tujuan pembelajaran

- Temukan dan kelola server MCP di aplikasi.
- Hubungkan server dokumentasi yang di-host dan periksa hasil tool-nya.
- Daftarkan server stdio lokal dengan executable dan argumen.
- Bedakan pengaturan transportasi, autentikasi, dan kompatibilitas protokol.

## Sebelum memulai

Anda memerlukan [aplikasi GitHub Copilot](https://docs.github.com/en/copilot/get-started/quickstart-copilot-app),
akun yang sudah masuk dan diizinkan untuk menggunakannya, serta izin untuk menambahkan server MCP.
Latihan Microsoft Learn memerlukan akses internet. Latihan kalkulator
memerlukan sesi lokal, klon repositori ini, dan CPython 3.13.17.
Sumber daya cloud dan kunci API tidak diperlukan.

Untuk latihan lokal, buat lingkungan virtual dan instal
[dependensi sampel calculator](../../03-GettingStarted/samples/python/README.md).
Aplikasi mungkin tidak mewarisi lingkungan yang diaktifkan di terminal Anda atau direktori
kerja, jadi catat jalur absolut ke executable Python-nya dan ke
`mcp_calculator_server.py`.

Langkah-langkah ini mengikuti [instruksi penyesuaian aplikasi](https://docs.github.com/en/copilot/how-tos/github-copilot-app/customize-github-copilot-app).
Tangkapan layar menampilkan tata letak lama. Antarmuka aplikasi saat ini dan koneksinya
ke server-server ini belum diuji di sini, sehingga label dan perintah mungkin berbeda.
Jika Anda terhalang oleh kebijakan organisasi, mintalah bantuan administrator.

## Langkah 1: Temukan kontrol MCP

1. Di sidebar aplikasi, pilih **Sesuaikan**, lalu **MCP**.
2. Telusuri server yang tersedia atau pilih opsi untuk menambahkan server khusus.
3. Untuk mengelola server yang sudah terpasang, buka **Terpasang**.

Server MCP yang dikonfigurasi melalui repositori dan CLI juga tersedia bagi aplikasi,
sesuai petunjuk resmi. Periksa cakupan konfigurasi sebelum
mengubahnya: instalasi pribadi dan server yang ditentukan repositori bukanlah
pengaturan yang sama. Jangan menyalin pengaturan VS Code ke aplikasi atau berasumsi bahwa setiap klien
menggunakan skema konfigurasi yang sama.

Tinjau penerbit server, sumber, akses yang diminta, dan perintah peluncurannya
sebelum instalasi. Server lokal menjalankan kode di mesin yang meluncurkannya.
Aktifkan hanya alat yang diperlukan untuk latihan dan tinjau izin alat sebelum
mengizinkan eksekusi. Jangan berasumsi bahwa menambahkan server memberikan akses tanpa batas
atau bahwa setiap versi aplikasi memerlukan mulai ulang; periksa statusnya dan instruksi pemuatan ulang apa pun
instruksi.

## Langkah 2: Hubungkan Microsoft Learn

Layanan [Microsoft Learn MCP Server](https://learn.microsoft.com/en-us/training/support/mcp)
mencari dokumentasi resmi dan mengambil artikel serta contoh kode. Server ini
menggunakan endpoint yang dipublikasikan melalui Streamable HTTP dan tidak memerlukan autentikasi.
Streamable HTTP dapat mengembalikan respons sebagai aliran peristiwa. Peristiwa yang dikirim oleh server
(SSE) adalah format yang digunakan untuk aliran seperti itu; transport SSE yang lebih lama merupakan
opsi terpisah.

1. Di **Sesuaikan** > **MCP**, cari Microsoft Learn. Jika tercantum, pilih
   dan tinjau petunjuk instalasi. Jika tidak tercantum, tambahkan server kustom
   server menggunakan nilai berikut:

   | Pengaturan | Nilai |
   | --- | --- |
   | Nama | `Microsoft Learn` |
   | Transport | HTTP (Streamable HTTP), bukan transport SSE lama |
   | URL | `https://learn.microsoft.com/api/mcp` |
   | Autentikasi | Tidak ada; jangan tambahkan kredensial |

2. Konfirmasikan endpoint dan selesaikan instalasi. Di **Terinstal**, periksa
   status koneksi dan kesalahan yang dilaporkan.
3. Dalam chat yang menyediakan server, kirimkan:

   ```text
   Use Microsoft Learn's microsoft_docs_search tool to find the current
   guidance for Azure Blob Storage retries with the .NET SDK.
   Include the documentation links returned by the tool.
   ```

4. Periksa pemanggilan alat, argumennya, dan tautan dokumentasi yang dikembalikan
   Jawaban dari model tanpa hasil alat bukan bukti bahwa koneksi ini berfungsi.
   Jika alat tidak tersedia, periksa status server, pembatasan kebijakan,
   dan kesalahan, alih-alih menganggap jawaban tersebut sebagai keberhasilan.

Endpoint telah mengembalikan hasil menggunakan versi lama `2025-03-26` revisi.
Dukungannya terhadap `2026-07-28` belum dipastikan; pencarian yang berhasil
tidak membuktikan revisi mana yang digunakan aplikasi Anda.

Membuka endpoint di browser bukanlah pengujian MCP. Dokumentasi Learn
mencatat bahwa akses melalui browser dapat mengembalikan HTTP 405. Koneksi yang gagal juga bukan
alasan untuk menonaktifkan verifikasi TLS atau menambahkan kredensial ke endpoint publik ini.

## Langkah 3: Hubungkan server stdio Anda sendiri

Gunakan [kalkulator Python](../../03-GettingStarted/samples/python/README.md).
Ini menyediakan `add`, `subtract`, `multiply`, dan `divide`, dan tidak memerlukan kunci API
atau basis data.

1. Di terminal, pindah ke `03-GettingStarted/samples/python` di klona Anda,
   aktifkan lingkungan virtual yang dijelaskan di README contoh, lalu jalankan:

   ```powershell
   python -m pip install pytest==9.2.0
   python -m pytest -q test_calculator.py
   ```

   Perintah yang sama berfungsi di macOS dan Linux setelah lingkungan diaktifkan.
   Harapkan `1 passed`. Pengujian menjalankan kalkulator dengan `-u` opsi
   untuk keluaran tanpa buffer. Pengujian memeriksa kalkulator melalui stdio, bukan koneksinya
   ke aplikasi. Selesaikan masalah dependensi atau kegagalan pengujian sebelum melanjutkan.
2. Di **Customize** > **MCP**, tambahkan server kustom dengan pengaturan berikut.
   Nama kolom yang persis bergantung pada versi aplikasi; tangkapan layar lama di bawah
   menyebut transport stdio **Lokal**.

   | Pengaturan | Nilai |
   | --- | --- |
   | Nama | `Calculator` |
   | Transport | stdio (Lokal), bukan HTTP atau SSE lama |
   | Perintah | Jalur absolut ke executable Python di lingkungan virtual Anda |
   | Argumen | `-u`, lalu jalur absolut ke `mcp_calculator_server.py`, sebagai dua argumen |
   | Variabel lingkungan | Tidak diperlukan untuk contoh ini |

   Misalnya, di Windows perintahnya mungkin
   `C:\work\mcp-for-beginners\03-GettingStarted\samples\python\.venv\Scripts\python.exe`
   dan argumen skripnya mungkin
   `C:\work\mcp-for-beginners\03-GettingStarted\samples\python\mcp_calculator_server.py`.
   Ganti keduanya dengan jalur Anda yang sebenarnya. Jika jalur berisi spasi, pastikan
   executable terpisah dari argumennya. Masukkan `-u` sebelum jalur skrip,
   dan pertahankan jalur skrip sebagai satu argumen dengan mengikuti aturan pengisian argumen pada formulir.
   Ini mengonfigurasi proses server aplikasi secara terpisah dari pengujian.

   ![Tangkapan layar formulir server kustom versi lama yang menunjukkan transport Lokal, perintah, argumen, dan variabel lingkungan.](../../../../translated_images/id/config-stdio.7f605ca4d41a23a1.webp)

   Placeholder server sistem berkas pada tangkapan layar bukan nilai untuk latihan kalkulator ini.
   Host memulai proses stdio; jangan memulai listener HTTP terpisah atau memasukkan URL.
   Di luar Windows, pilih executable Python dari lingkungan virtual Anda yang sesuai dengan sistem operasi tersebut.
   .

3. Simpan konfigurasi dan periksa status server serta alat yang tersedia.
4. Dalam obrolan tempat server tersedia, kirim:

   ```text
   Use the Calculator server's add tool with a=5 and b=3.
   Show the tool result, not a mental calculation.
   ```

5. Pastikan bahwa `add` pemanggilan tersebut benar-benar dijalankan dengan argumen itu dan
   mengembalikan `8`. Jika mau, ulangi dengan `divide`, menggunakan `a=10` dan `b=0`, untuk
   memeriksa kesalahan alat alih-alih menafsirkannya sebagai hasil yang valid.

Untuk stdio, stdout membawa pesan MCP. Diagnostik server sebaiknya ditulis ke stderr
sebagai gantinya. Proses yang menunggu input MCP di terminal tidak membuktikan kegagalan atau
keberhasilan; gunakan klien MCP untuk memeriksa penemuan, pencantuman, dan pemanggilan.

Koneksi aplikasi ke kalkulator dan penyajian kesalahannya belum
diuji di sini. Pengujian mandiri tidak memastikan revisi mana yang akan digunakan oleh aplikasi
yang terpasang.

## Langkah 4: Konfigurasikan autentikasi dan variabel lingkungan

Untuk server HTTP yang memerlukan autentikasi, ikuti petunjuk
penyedianya. Utamakan alur masuk OAuth yang didukung host saat penyedia
mengharuskan OAuth, protokol untuk memberikan akses terbatas ke suatu layanan. Sebuah OAuth
ID klien mengidentifikasi klien; itu bukan akses
token dan memasukkannya saja tidak menyelesaikan otorisasi.

Jika penyedia secara eksplisit mewajibkan header kunci API, masukkan hanya di
konfigurasi server yang dimaksud dan pastikan bagaimana host menyimpannya. Jangan tempelkan
token ke dalam prompt, tangkapan layar, kode sumber, atau konfigurasi bersama. Gunakan
HTTPS untuk endpoint jarak jauh; pastikan listener HTTP pengembangan terikat ke
loopback pada mesin yang menjalankan klien.

![Tangkapan layar formulir server HTTP versi lama yang menampilkan URL, header, dan kolom ID klien OAuth opsional.](../../../../translated_images/id/config-http.b30537274d2c549a.webp)

Formulir lama ini menunjukkan kolom khusus transportasi, bukan dukungan yang telah diverifikasi
untuk alur OAuth setiap penyedia. Penyimpanan kredensial, pendaftaran OAuth,
penyegaran token, dan koneksi terautentikasi belum diuji di sini.

Untuk stdio, berikan variabel lingkungan yang diperlukan kepada proses anak, alih-alih
menyertakan rahasia dalam argumen perintahnya. Jangan berasumsi bahwa variabel sembarang
dari shell interaktif diwariskan. Kalkulator tidak memerlukan rahasia.
Tinjau izin server meskipun tidak ada kredensial yang diperlukan.

## Periksa kompatibilitas protokol secara terpisah

Dokumen [spesifikasi MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28/)
merupakan dasar, bukan klaim menyeluruh tentang setiap host dan layanan eksternal.

- [Pembuatan versi](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning):
  setiap permintaan modern membawa metadata protokol; tidak ada `initialize`
  jabat tangan. Server mengimplementasikan `server/discover`, yang dapat digunakan klien untuk
  mempelajari versi dan kemampuan yang didukung.
- [Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http):
  permintaan menggunakan POST, header versi dan metode, serta metadata permintaan yang sesuai.
  `tools/call` juga mensyaratkan `Mcp-Name`. Sesi protokol dan aliran SSE GET lama
  dihapus. Respons suatu permintaan tetap dapat berupa aliran SSE.
- [stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio):
  proses anak lokal berkomunikasi melalui stdin dan stdout. Memilih stdio
  tidak dengan sendirinya memilih protokol modern.

Opsi transportasi lama **SSE** tidak sama dengan respons SSE terhadap permintaan
Streamable HTTP. Gunakan hanya ketika sengaja menghubungkan layanan lama
dengan klien yang kompatibel. Catat setiap koneksi lama sebagai koneksi lama,
bukan sebagai bukti kompatibilitas modern.

Pengujian mandiri kalkulator memeriksa penemuan modern dan pemanggilan; pengujian itu tidak
membuktikan revisi mana yang dipilih aplikasi. Untuk koneksi Anda sendiri, catat build host
versi server, transport, revisi protokol yang diamati, argumen alat,
serta hasil atau kesalahan. Versi SDK dan indikator koneksi hijau bukanlah bukti
wire.

## Pemecahan Masalah

| Gejala | Yang perlu diperiksa |
| --- | --- |
| Microsoft Learn tidak tercantum | Tambahkan sebagai server HTTP kustom menggunakan URL di atas; periksa kebijakan organisasi dan akses jaringan Anda. |
| Kalkulator tidak dapat dimulai | Periksa jalur absolut Python dan skrip, transport stdio yang dipilih, serta apakah dependensi telah diinstal di lingkungan Python tersebut. Jalankan kembali perintah pytest. |
| Tes kalkulator mengalami waktu habis pada `server/discover` | Periksa versi Python dan SDK Anda, lalu ulangi tes. Tes menjalankan server dengan `-u`; jika masih gagal, catat kesalahannya alih-alih menganggap koneksi berfungsi. |
| Koneksi kalkulator aplikasi mengalami waktu habis | Pastikan `-u` mendahului jalur skrip dalam argumen server aplikasi. |
| Alat tidak tersedia di chat | Periksa status server dan alat yang diaktifkan di **Terinstal**, lalu tinjau setiap perintah izin atau kesalahan. Pastikan chat menggunakan lingkungan tempat server tersedia. |
| Respons tidak menyertakan pemanggilan alat | Minta secara eksplisit alat yang disebutkan dan periksa pemanggilannya. Jangan menganggap jawaban tanpa bantuan alat sebagai koneksi yang berhasil. |
| Pembagian dengan nol menghasilkan kesalahan | Ini memang diharapkan: contoh ini menolak pembagi bernilai nol. Coba gunakan pembagi bukan nol agar berhasil. |

Jangan nonaktifkan verifikasi TLS atau membagikan kredensial untuk mengatasi kesalahan.

## Ringkasan

Anda telah mempelajari cara mengonfigurasi server HTTP yang dihosting dan server stdio lokal,
lalu membedakan pemanggilan alat yang nyata dari jawaban yang belum terverifikasi. Pastikan
autentikasi, izin alat, dan kompatibilitas protokol diperiksa secara terpisah
saat menghubungkan layanan Anda sendiri.

Sebagai pemeriksaan akhir, jelaskan mengapa hasil yang berhasil `add` tidak membuktikan bahwa aplikasi
menggunakan `2026-07-28`: koneksi lama yang kompatibel dapat menghasilkan hasil yang sama.
Setelah selesai, nonaktifkan atau hapus server kalkulator di **Sesuaikan** >
**Terpasang** jika Anda tidak lagi membutuhkannya.

Kembali ke [ikhtisar modul](../README.md#finish-the-journey) untuk memilih
proyek berikutnya atau membagikan apa yang telah Anda pelajari.

## Sumber daya tambahan

- [Sesuaikan aplikasi GitHub Copilot](https://docs.github.com/en/copilot/how-tos/github-copilot-app/customize-github-copilot-app)
- [Referensi konfigurasi repositori aplikasi](https://docs.github.com/en/copilot/reference/github-copilot-app-reference/repository-configuration)
  Menggunakan `.github/github-app.yml` untuk pengaturan repositori aplikasi; jangan menganggapnya sebagai
  skema konfigurasi server MCP.
- [Microsoft Learn MCP Server](https://learn.microsoft.com/en-us/training/support/mcp)
- [Saluran komunikasi komunitas MCP](https://modelcontextprotocol.io/community/communication)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan layanan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Meskipun kami berupaya untuk mencapai akurasi, harap diketahui bahwa terjemahan otomatis mungkin mengandung kesalahan atau ketidakakuratan. Dokumen asli dalam bahasa aslinya harus dianggap sebagai sumber yang sah. Untuk informasi penting, disarankan menggunakan terjemahan profesional oleh manusia. Kami tidak bertanggung jawab atas kesalahpahaman atau penafsiran yang keliru yang timbul dari penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->