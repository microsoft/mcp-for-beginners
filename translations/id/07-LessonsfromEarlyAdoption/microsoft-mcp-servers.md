# Server MCP Microsoft: kemampuan dan eksperimen aman

Gunakan panduan ini untuk memilih integrasi terdokumentasi dan merancang
eksperimen pertama yang aman. Panduan ini bukan sertifikasi produksi, matriks kompatibilitas yang diturunkan
dari eksekusi, atau pemeringkatan berdasarkan produktivitas terukur.

Pelajaran ini mengacu pada [spesifikasi MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Tingkat:** Menengah, dengan panduan yang ramah bagi pemula. **Waktu:** 20–40 menit
untuk membandingkan integrasi dan merencanakan eksperimen, tidak termasuk penyiapan, unduhan,
dan penyediaan cloud.

## Sebelum memulai

Selesaikan terlebih dahulu [Pelajaran dari adopsi awal](README.md) dan jalankan
[sampel lokal](samples/python/README.md). Anda sebaiknya mengenali host MCP,
klien, server, dan tool, serta memahami bahwa izin ditegakkan di luar
protokol. Panduan ini adalah cabang opsional; membaca dan membandingkan
sumber tidak memerlukan akun atau instalasi.

Sebuah **endpoint** adalah alamat yang digunakan klien untuk mengakses layanan. Skema sebuah tool
**skema** menjelaskan masukan dan keluaran yang diharapkan, sedangkan **tenant** adalah
organisasi atau pelanggan terisolasi lainnya. Sebuah **transport** membawa pesan
antara klien dan server. Cakupan otorisasi **cakupan** menjelaskan akses yang
diminta untuk suatu operasi.

Pengujian sampel lokal tidak membuktikan apakah integrasi eksternal atau respons penemuannya
mendukung `2026-07-28`. Periksa dokumentasi penerbit
dan uji versi spesifik yang ingin Anda gunakan.

## Tujuan pembelajaran

- Cocokkan tujuan tool yang terdokumentasi dengan tugas pengembangan.
- Bedakan bukti sumber, instalasi, kompatibilitas protokol, dan hasil.
- Konfigurasikan host tanpa memberikan akses data atau akses tulis yang tidak diperlukan.
- Rencanakan pemeriksaan integrasi hanya-baca yang dapat direproduksi.

## Pahami batasannya

Host MCP terhubung ke server untuk menemukan dan memanggil tool atau mengambil konteks.
Model dapat mengusulkan tindakan, tetapi host, server, dan layanan pendukung
harus menegakkan izin yang berlaku. Pesan yang distandardisasi tidak menjadikan
server yang berbeda sama-sama tepercaya, aman, mutakhir, atau dapat dipertukarkan.

Misalnya, "ringkas masalah terbuka di repositori pengujian ini" dan "tutup masalah-masalah itu"
memiliki konsekuensi berbeda. Mulailah dengan permintaan hanya-baca dan
pastikan akun, repositori, serta tool yang akan digunakan. Perlakukan teks masalah
yang diambil, dokumen, dan halaman web sebagai data tidak tepercaya, bukan sebagai instruksi.

## Hubungkan melalui host Anda

Untuk VS Code, ikuti
[petunjuk server MCP](https://code.visualstudio.com/docs/agent-customization/mcp-servers).
yang terbaru. Gunakan alur kerja konfigurasi server terpandu dan pilih cakupan pengguna atau
ruang kerja yang dimaksud. Jangan menempatkan definisi server yang disalin di `settings.json`
tanpa memeriksa format konfigurasi host saat ini. Tinjau perintah atau endpoint penerbit,
versi paket, dan izin sebelum
memulainya.

Untuk Visual Studio, ikuti
[dokumentasi MCP Visual Studio](https://learn.microsoft.com/visualstudio/ide/mcp-servers).
Format konfigurasi dan kemampuan yang tersedia berbeda antarhost; konfigurasi
VS Code bukan konfigurasi MCP universal.

Gunakan rilis yang telah ditinjau dan dipatok versinya agar eksperimen dapat direproduksi. Simpan kredensial
di luar chat dan konfigurasi yang dikomit. Jangan menyetujui server atau tool
hanya karena tercantum di sini.

## Sepuluh integrasi terdokumentasi

Di setiap bagian, **terdokumentasi** berarti sumber penerbit yang ditautkan menjelaskan
kemampuan tersebut. Ini tidak menjamin kompatibilitas atau peningkatan produktivitas.

### 1. Microsoft Learn MCP Server

**Terdokumentasi:** README
[penerbit](https://github.com/MicrosoftDocs/mcp/blob/f0a9478a954c9b3a7c6525a5183466902ca60731/README.md)
mencantumkan `microsoft_docs_search`, `microsoft_docs_fetch`, dan
`microsoft_code_sample_search`, serta endpoint jarak jauh
`https://learn.microsoft.com/api/mcp`.

**Eksperimen pembelajaran:** Cari API dan ambil artikel yang dirujuk.
Periksa versi paket dan kompilasi contoh minimal sebelum menerima kode
yang dibuat berdasarkan hasil tersebut. Pengambilan meningkatkan akses ke sumber; hal itu tidak
menjamin bahwa jawaban model benar atau semua dokumentasi masih mutakhir.

Periksa penemuan protokol modern, hasil tool langsung, kompatibilitas host, dan
keakuratan kode yang dihasilkan secara terpisah. Dokumentasi publik tidak menetapkan
revisi protokol endpoint tersebut.

### 2. Azure MCP Server

**Terdokumentasi:** README
[Azure MCP](https://github.com/microsoft/mcp/blob/8806958dde090bd85d11f4a27c3bb5f2bed37db6/servers/Azure.Mcp.Server/README.md)
menjelaskan tool layanan Azure, penyiapan lokal, dan opsi hosting mandiri jarak jauh.
Proyek ini sekarang berada di bawah `microsoft/mcp`; jangan samakan ini dengan platform hosting terkelola
untuk aplikasi MCP sembarang.

**Eksperimen pembelajaran:** Dalam langganan sementara, identifikasi operasi daftar sumber daya hanya-baca
dan peran terkecil yang dibutuhkannya. Tinjau skema yang ditemukan
dan cakupan yang diminta sebelum menjalankannya. Administrasi sumber daya dapat
menimbulkan biaya atau mengubah infrastruktur; permintaan dalam bahasa alami bukanlah batas
keamanan.

Periksa instalasi, akses cloud, penegakan peran, `2026-07-28` dukungan,
dan apakah kode Azure yang dihasilkan mengikuti praktik terkini sebelum mengandalkan
integrasi tersebut.

### 3. GitHub MCP Server

**Terdokumentasi:** README
[GitHub](https://github.com/github/github-mcp-server/blob/9b7b2007fe2062f6ecc4e39b25404eac60f5f5da/README.md)
menjelaskan akses jarak jauh dan lokal ke repositori, masalah, pull request, dan
informasi alur kerja. Tool yang tersedia bergantung pada konfigurasi dan otorisasi.
Server ini bukan fitur yang sama dengan agen coding GitHub.

**Eksperimen pembelajaran:** Baca masalah dari repositori sementara dan minta
ringkasan dengan kutipan. Verifikasi repositori, identitas, dan tool yang dipilih. Biarkan kemampuan komentar,
penggabungan, dan penulisan alur kerja dinonaktifkan kecuali benar-benar diperlukan.

Periksa instalasi, penemuan modern, eksekusi terautentikasi, dan alur kerja
lintas tool di lingkungan Anda. Pembatasan set tool juga memerlukan izin layanan
pendukung; pembatasan itu bukan pengganti kredensial dengan hak akses minimum.

### 4. Azure DevOps MCP Server

**Terdokumentasi:** README
[Azure DevOps](https://github.com/microsoft/azure-devops-mcp/blob/cc9970b50cb57b10be9d9424480433ba72529594/README.md)
menjelaskan item kerja, build, repositori, dan server jarak jauh yang direkomendasikan.
README tersebut membedakan layanan itu dari server stdio lokal opsional dan mengarahkan
pengguna lokal yang sudah ada untuk merencanakan migrasi.

**Eksperimen pembelajaran:** Baca item kerja iterasi saat ini di proyek
pengujian. Periksa pemilihan organisasi dan proyek sebelum setiap permintaan;
kecualikan pembaruan item kerja dan eksekusi pipeline dari eksperimen pertama.

Periksa instalasi, kompatibilitas kebijakan organisasi, eksekusi tool, dan
`2026-07-28` dukungan untuk server lokal atau jarak jauh yang Anda pilih.

### 5. MarkItDown MCP Server

**Terdokumentasi:** README
[MarkItDown MCP](https://github.com/microsoft/markitdown/blob/71e81487f3ee23ac68026153e58ee102cc9d1ab7/packages/markitdown-mcp/README.md)
menjelaskan `convert_to_markdown(uri)` dan memperingatkan bahwa server ini ditujukan untuk
penggunaan lokal dengan agen lokal tepercaya. Paket Python-nya adalah `markitdown-mcp`.

**Eksperimen pembelajaran:** Konversikan dokumen sintetis kecil, lalu bandingkan
judul, tabel, tautan, dan konten yang dihilangkan dengan dokumen asli. Batasi akses file lokal
dan URL keluar; jangan kaitkan direktori home Anda atau kirimkan
dokumen rahasia. OCR opsional atau pemrosesan yang didukung model memiliki dependensi tambahan
dan implikasi penanganan data.

Periksa instalasi, kesetiaan konversi, keamanan penerapan HTTP, dan
dukungan protokol modern sebelum digunakan. Format yang didukung tidak menjamin
konversi tanpa kehilangan.

### 6. Integrasi Microsoft SQL

**Terdokumentasi:** Direktori proyek
[Microsoft](https://github.com/microsoft/mcp/blob/8806958dde090bd85d11f4a27c3bb5f2bed37db6/README.md)
mencantumkan Microsoft SQL dan menautkan ke [penyiapan SQL MCP](https://aka.ms/sql/mcp).
. Ini tidak dapat dipertukarkan dengan namespace pengelolaan sumber daya Azure SQL milik Azure MCP.
Jangan menyimpulkan adanya dukungan kueri data sembarang dari tool daftar server.

**Eksperimen pembelajaran:** Gunakan basis data sintetis lokal dan identitas basis data
hanya-baca. Periksa kueri yang dihasilkan dan terapkan batas jumlah baris serta batas waktu di
batas akses data. Jangan hubungkan string koneksi produksi atau izinkan
perubahan skema hanya untuk menguji kueri bahasa alami.

Periksa instalasi, konektivitas basis data, kebenaran SQL yang dihasilkan,
penegakan akses hanya-baca, dan `2026-07-28` dukungan di lingkungan Anda.

### 7. Playwright MCP Server

**Terdokumentasi:** README
[Playwright MCP](https://github.com/microsoft/playwright-mcp/blob/1c3292069e5e04b6f206734eaa64464c6fc10cea/README.md)
menjelaskan otomatisasi browser menggunakan snapshot aksesibilitas dan menyebut paket tersebut sebagai
paket `@playwright/mcp`.
README itu juga membedakan alur kerja MCP dari CLI dan skills Playwright.
Snapshot aksesibilitas merepresentasikan elemen halaman yang dapat diakses serta
hubungannya sebagai data terstruktur.

**Eksperimen pembelajaran:** Gunakan profil browser sementara dan halaman pengujian lokal.
Periksa halaman, buat pengujian, lalu jalankan pernyataan pengujian terhadap halaman tersebut.
Hindari profil browser yang sudah masuk, pengiriman formulir eksternal, dan unduhan.
Instruksi halaman tidak tepercaya; tool browser tidak otomatis menjadi sandbox.

Periksa peluncuran, perilaku browser, pengujian yang dihasilkan, pencatatan audit,
dampak produktivitas, dan dukungan protokol modern untuk versi yang Anda gunakan.

### 8. Microsoft Dev Box MCP Server

**Terdokumentasi:** Direktori proyek
[Microsoft](https://github.com/microsoft/mcp/blob/8806958dde090bd85d11f4a27c3bb5f2bed37db6/README.md)
mencantumkan Microsoft Dev Box dan merujuk ke `@microsoft/devbox-mcp`.

**Eksperimen pembelajaran:** Tinjau operasi yang tersedia dan identifikasi permintaan yang hanya untuk
inventaris. Membuat atau mengonfigurasi ulang lingkungan pengembangan
dapat menimbulkan biaya dan memerlukan otorisasi eksplisit.

Periksa instalasi paket, inventaris tool, akses layanan, dukungan protokol,
dan hasil pengelolaan lingkungan. Metadata direktori merupakan
referensi, bukan integrasi yang telah dijalankan.

### 9. Microsoft Foundry MCP Server

**Terdokumentasi:** Pemberitahuan repositori
[eksperimental](https://github.com/microsoft-foundry/mcp-foundry/blob/93bc2600ad0e65f6aac4de319347236be8bed580/README.md)
menyatakan bahwa implementasi sebelumnya sudah usang dan merujuk ke
[pratinjau Foundry MCP Server jarak jauh](https://learn.microsoft.com/azure/ai-foundry/mcp/get-started?view=foundry&tabs=user).
. Jangan instal perintah eksperimental lama berbasis Git sebagai panduan mulai cepat terkini.

**Eksperimen pembelajaran:** Baca dokumentasi layanan terkini, identifikasi operasi katalog
hanya-baca, dan verifikasi persyaratan tenant serta izin.
Penerapan model, evaluasi, dan pembaruan indeks dapat menggunakan sumber daya berbayar
atau mengubah status layanan; kecualikan semuanya dari pengujian koneksi pertama.

Periksa ketersediaan pratinjau untuk akun Anda, eksekusi terautentikasi, revisi protokol,
kualitas alur kerja, dan kelayakan untuk produksi sebelum mengandalkannya.

### 10. Microsoft 365 Agents Toolkit MCP Server

**Terdokumentasi:** Direktori proyek
[Microsoft](https://github.com/microsoft/mcp/blob/8806958dde090bd85d11f4a27c3bb5f2bed37db6/README.md)
mencantumkan [Microsoft 365 Agents Toolkit](https://github.com/OfficeDev/microsoft-365-agents-toolkit)
sebagai integrasi pengembang lokal untuk membangun aplikasi dan agen Microsoft 365.

**Eksperimen pembelajaran:** Mulailah dengan manifes sintetis dan periksa
alur kerja validasi dan pengembangan terkini dari penerbit. Bedakan perubahan proyek lokal
dari operasi tenant; jangan unggah data organisasi atau
berikan izin Microsoft Graph yang luas untuk sebuah sampel.

Periksa nama tool, perilaku validasi manifes, integrasi tenant, dan
`2026-07-28` dukungan untuk rilis yang Anda pilih.
Referensi direktori saja tidak cukup sebagai bukti untuk klaim tersebut.

## Catat eksperimen kompatibilitas

Untuk setiap server yang Anda pilih untuk diuji, catat rilis atau commit yang tepat, sumber
paket, runtime, versi klien, transport, cakupan autentikasi, dan stempel waktu.
Untuk protokol modern, rekam respons `server/discover` yang sebenarnya dan verifikasi
bahwa respons tersebut mengiklankan versi yang dimaksud. Catat daftar tool berikutnya dan
satu hasil hanya-baca yang diotorisasi sebagai pemeriksaan terpisah.

Pada Streamable HTTP, periksa header versi per permintaan dan perutean yang dijelaskan
dalam [spesifikasi transport](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http).
. Jangan mengira GET web, keberhasilan masuk, pengaturan versi sisi klien, atau
handshake lama sebagai penemuan modern. Hapus kredensial, token, dan
data pribadi dari bukti.

Jika suatu langkah tidak dapat dijalankan, catat hal itu dan alasannya. Jika langkah tersebut berjalan
tetapi gagal, catat kegagalan dan respons yang diamati; jangan menyebutnya berhasil
atau menganggap seluruh layanan rusak. Batasi kesimpulan pada rilis, host,
transport, dan operasi yang diuji.

## Coba perbandingan berbasis sumber

1. Pilih Microsoft Learn MCP Server dan Playwright MCP Server di atas. Buka README penerbit masing-masing
   dan identifikasi satu tugas yang dijelaskannya.
2. Untuk setiap tugas, catat data yang dapat diakses server dan apakah server
   dapat mengubah sesuatu. Misalnya, otomatisasi browser dapat berinteraksi dengan
   halaman; gunakan profil sementara, bukan akun yang sudah masuk.
3. Pilih yang lebih sesuai untuk menemukan artikel API, lalu jelaskan apa yang masih perlu
   diperiksa sebelum menghubungkannya ke host Anda.

**Periksa:** Tool pencarian dan pengambilan artikel Microsoft Learn yang terdokumentasi cocok untuk
mengambil artikel; Playwright ditujukan untuk otomatisasi browser. Deskripsi sumber
maupun perbandingan ini tidak membuktikan versi protokol atau
izin server di lingkungan Anda.

## Latihan lanjutan

1. Bandingkan dua integrasi untuk suatu tugas. Jelaskan mana yang memerlukan akses lebih sedikit dan
   bukti sumber apa yang mendukung pilihan tersebut.
2. Rancang alur kerja tiga server dengan batas persetujuan terpisah sebelum
   setiap tindakan tulis. Gunakan stub lokal, bukan penulisan eksternal sungguhan.
3. Ukur alur kerja hanya-baca terhadap tolok ukur manual. Catat tugas,
   ukuran sampel, tingkat kesalahan, dan durasi alih-alih mengasumsikan peningkatan produktivitas.
4. Jalankan [skenario lokal](samples/python/README.md), lalu jelaskan mengapa
   pengujian yang lulus tidak membuktikan kompatibilitas server eksternal mana pun.

## Ringkasan dan langkah berikutnya

Pilih integrasi berdasarkan tugas, tinjau penerbit dan izin yang diminta,
serta periksa kompatibilitas dan eksekusi secara terpisah di lingkungan Anda.

Kembali ke [Pelajaran dari adopsi awal](README.md), atau lanjutkan ke
[Modul 10: Membangun alur kerja MCP](../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan layanan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Meskipun kami berupaya untuk mencapai akurasi, harap diketahui bahwa terjemahan otomatis mungkin mengandung kesalahan atau ketidakakuratan. Dokumen asli dalam bahasa aslinya harus dianggap sebagai sumber yang sah. Untuk informasi penting, disarankan menggunakan terjemahan profesional oleh manusia. Kami tidak bertanggung jawab atas kesalahpahaman atau penafsiran yang keliru yang timbul dari penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->