# Audit validasi kurikulum MCP

> **Baseline historis, 2 Desember 2026:** Laporan parsial ini mempertahankan
> snapshot audit asli dan hasil sampel; ini bukan laporan status migrasi terkini
> atau izin keamanan. Lihat
> [laporan remediasi](./REMEDIATION_REPORT.md) untuk perubahan selanjutnya, cakupan verifikasi terkini, dan penghambat yang tersisa. Dokumen pendamping tersebut sedang
> disiapkan
> untuk dikirim secara terpisah dalam [PR #1281](https://github.com/microsoft/mcp-for-beginners/pull/1281);
> tautan relatifnya memerlukan PR tersebut untuk digabungkan.
>
> **Koreksi, 3 Desember 2026:** Pemeriksaan audit koordinator terhadap
> keadaan aktual setiap catatan menemukan bahwa kedua ekspor berisi 185 catatan
> **184 peringatan terbuka** (21 kritis, 45 tinggi, 96 sedang, 22 rendah) serta satu peringatan sedang
> yang telah diperbaiki pada 23 Oktober, sebelum audit ini. Kueri berpaginasi independen
> mengonfirmasi keadaan tersebut. Banner push yang menunjukkan 184 benar;
> 185 catatan yang dikembalikan bukan berarti 185 peringatan terbuka. Tidak ada penutupan aktif
> yang dikreditkan kepada patch yang diusulkan. Jumlah asli di bawah dipertahankan
> sebagai pelaporan historis, bukan total keadaan terkini yang dikoreksi; lihat
> [laporan remediasi](./REMEDIATION_REPORT.md) untuk rekonsiliasi akhir.
> Peringatan Dependabot yang ditutup
> peringatan code-scanning yang terbuka, dan advisori repositori masing-masing menghasilkan
> nol; jumlah ini tidak membuktikan cakupan pemindai. Pemindaian rahasia
> menghasilkan HTTP 404, dan pengaturan keamanan menghasilkan HTTP 403/404, sehingga hal-hal tersebut
> tetap **BELUM TERVERIFIKASI**. Patch dalam PR terbuka bukan penutupan peringatan aktif.

## Ringkasan eksekutif

**Status: parsial; bukan izin keamanan.** Audit ini dimulai dari
`main` pada `216c2875c2d0a25e51d9d7e7b8b3ad262d34559b` pada 2 Desember,
2026. Terjemahan yang dibuat dan gambar terjemahan dikecualikan.
Deskripsi perbaikan merujuk pada pull request yang disiapkan, bukan perubahan yang sudah
digabungkan ke `main`.

Spesifikasi terkini masih bertanggal **2026-07-28**. Beberapa contoh yang diuji
menggunakan revisi tersebut; delapan server JavaScript/TypeScript yang diuji masih menegosiasikan
2025-11-25. Itu adalah contoh kompatibilitas lama, bukan implementasi protokol terkini.
implementasi.

Kedua snapshot GitHub berpaginasi berisi **185 peringatan Dependabot terbuka**.
Tidak ada peringatan yang ditutup, pull request yang digabungkan, atau rahasia yang
dirotasi. Pemindaian rahasia tidak dapat diakses; respons peringatan code-scanning yang kosong
tidak membuktikan bahwa CodeQL mencakup repositori.

| Tingkat keparahan | Aktif sebelum | Aktif sesudah | Baru di luar rentang asli secara lokal | Sudah bersih di main yang diaudit | Masih terdampak atau belum ditingkatkan secara lokal |
|---|---:|---:|---:|---:|---:|
| Kritis | 21 | 21 | 4 | 2 | 15 |
| Tinggi | 45 | 45 | 36 | 0 | 9 |
| Sedang | 97 | 97 | 89 | 1 | 7 |
| Rendah | 22 | 22 | 20 | 0 | 2 |
| Total | 185 | 185 | 149 | 3 | 33 |

Ini adalah **jumlah instans peringatan**, bukan kerentanan unik. Perbandingan rentang lokal
bukan penyelesaian oleh GitHub, pemindaian advisori komprehensif yang baru,
atau bukti dapat dieksploitasi. Jumlah GitHub tidak berubah sampai
pemelihara menggabungkan perubahan yang berlaku dan GitHub menghitung ulang peringatan.

Laporan pendamping terbatas berisi Register Peringatan 185 baris, perbandingan versi asli
dan akhir, pengenal advisori, kelompok perbaikan, penghambat individual, serta inventaris
lengkap. Ekspor peringatan terautentikasi mentah dan kandidat pemindaian rahasia yang
telah disunting sengaja tidak **dikomit ke repositori
publik ini**, sesuai dengan [SECURITY.md](./SECURITY.md).
Dokumen pendamping dan bukti perintah disimpan bersama sesi audit.

## Baseline

Sumber resmi diperiksa pada **2026-12-02 UTC**. Versi paket bukanlah versi
protokol, dan pengumuman rilis tidak membuktikan bahwa sampel berhasil dibangun.

| Komponen | Rilis stabil terbaru yang diamati | Sumber dan kualifikasi |
|---|---|---|
| Spesifikasi MCP | 2026-07-28 | [Spesifikasi](https://modelcontextprotocol.io/specification), [rilis](https://github.com/modelcontextprotocol/modelcontextprotocol/releases/tag/2026-07-28), [changelog](https://modelcontextprotocol.io/specification/2026-07-28/changelog). Riwayat rilis berpaginasi lengkap tidak memuat rilis atau RC yang lebih baru; 2026-07-28-RC mendahului rilis final. |
| Python `mcp` | 2.3.0 | [Rilis resmi](https://github.com/modelcontextprotocol/python-sdk/releases/tag/v2.3.0); Python 3.10 atau yang lebih baru. |
| SDK TypeScript terpisah | 2.4.0 | [Rilis resmi](https://github.com/modelcontextprotocol/typescript-sdk/releases/tag/v2.4.0); client, server, core, dan server-legacy adalah paket terpisah. Rilis adaptor Node adalah 2.1.2. |
| SDK TypeScript monolitik `@modelcontextprotocol/sdk` | 1.32.2 | [Rilis resmi](https://github.com/modelcontextprotocol/typescript-sdk/releases/tag/1.32.2). Jangan memasang SDK monolitik 2.4.0 yang tidak ada. |
| C# `ModelContextProtocol` | 2.4.0 | [Rilis resmi](https://github.com/modelcontextprotocol/csharp-sdk/releases/tag/v2.4.0). Eksekusi runtime masih belum terverifikasi di sini. |
| SDK Java | 2.2.0 | [Rilis resmi](https://github.com/modelcontextprotocol/java-sdk/releases/tag/v2.2.0). |
| Spring AI | 2.1.0 | [Rilis resmi](https://github.com/spring-projects/spring-ai/releases/tag/v2.1.0). Spring AI dan SDK Java yang mendasarinya memiliki nomor versi berbeda. |
| Rust `rmcp` | 3.12.1 | [Rilis resmi](https://github.com/modelcontextprotocol/rust-sdk/releases/tag/rmcp-v3.12.1). |
| Go | Tidak ditemukan | Tidak ditemukan manifes dependensi Go yang dilacak pada modul bahasa Inggris yang diaudit. |
| MCP Inspector | Rilis 2.17.0 | [Rilis resmi](https://github.com/modelcontextprotocol/inspector/releases/tag/2.17.0). Mirror npm yang dikonfigurasi melaporkan 2.16.0; kesetaraan publikasi dan eksekusi Inspector 2.17.0 **BELUM TERVERIFIKASI**. |
| Otorisasi | 2026-07-28 | [Persyaratan otorisasi resmi](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization). |
| Praktik terbaik keamanan | 2026-07-28 | [Panduan keamanan resmi](https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices). |

## Register Peringatan

Register terbatas memiliki satu baris untuk setiap peringatan aktif, termasuk sumber,
nomor, GHSA/CVE, tingkat keparahan dan skor CVSS yang disediakan, paket, ekosistem, manifes,
modul, rentang terdampak, versi yang telah ditambal, hubungan dan cakupan dependensi,
PR Dependabot, usia dalam hari UTC, versi baseline, versi akhir, dan disposisi.
Kolom yang tidak tersedia diberi label **BELUM TERVERIFIKASI**, bukan disimpulkan.

Ekspor mencakup semua halaman peringatan Dependabot terbuka dan ditutup, peringatan
code-scanning terbuka, serta advisori repositori. Kedua snapshot menghasilkan:

| Sumber | Hasil yang diamati |
|---|---|
| Peringatan Dependabot terbuka | 185: 179 npm, 2 pip, 4 Rust |
| Peringatan Dependabot yang ditutup | 0 |
| Peringatan code-scanning terbuka | 0; status aktivasi pemindai dan cakupan bahasa belum terverifikasi |
| Peringatan pemindaian rahasia terbuka | **BELUM TERVERIFIKASI: HTTP 404**, dinonaktifkan atau tidak dapat diakses |
| Advisori keamanan repositori | 0 |
| PR Dependabot terbuka | 0; tidak ada PR Dependabot untuk ditinjau atau digabungkan |

Tiga peringatan aktif sudah kedaluwarsa dibandingkan dengan `main` lockfile yang diaudit. Lampiran
terbatas mencatat bukti persis dan merekomendasikan penghitungan ulang sebelum
mempertimbangkan `inaccurate` penutupan. Peringatan tersebut tidak dihitung sebagai hasil perbaikan ini.
Kelompok lain yang belum terselesaikan memiliki peran pemilik yang disebutkan, penghambat eksplisit, dan
mitigasi sementara; repositori belum menetapkan pemilik individual.

### Pull request yang disiapkan

| Cakupan | Pull request | Instans peringatan asli yang baru ditangani | Batasan |
|---|---|---:|---|
| npm Modul 02 | [#1278](https://github.com/microsoft/mcp-for-beginners/pull/1278) | 13 | Semua 12 pengujian autentikasi lulus; ini bukan klaim bahwa npm-audit bersih. |
| npm Modul 03 dan kalkulator | [#1279](https://github.com/microsoft/mcp-for-beginners/pull/1279) | 129 | Dua perintah pengujian placeholder gagal; instalasi bersih basic-host terhambat; migrasi SDK lama belum lengkap. |
| Lock lab Modul 10 | [#1277](https://github.com/microsoft/mcp-for-beginners/pull/1277) | 7 | Dua entri lock yatim yang sudah ditambal juga dihapus; tindakan eksternal Git/desktop tidak dijalankan. |

Resolusi pengelola paket native digunakan. Nilai integritas SHA512 yang ada
dipertahankan untuk artefak npm yang tidak berubah. Lock Python mempertahankan URL dan hash
artefak publik aslinya; grafik dependensinya sesuai dengan `uv`
regenerasi native. URL registri khusus mirror tidak sengaja ditambahkan.
Modul 04 tidak mengalami perubahan dependensi bersih: upaya pembaruan tidak menyelesaikan
peringatannya yang masih tersisa.

## Inventaris

Inventaris statis memuat **77 kandidat akar sampel/lab** dan **46
manifes dependensi** di seluruh modul 00 sampai 12. Sebagian akar merupakan pelajaran payung
atau lab kode tertanam; ini bukan klaim bahwa ada 77 aplikasi yang dapat dijalankan secara independen
atau bahwa setiap cuplikan berpagar telah didata secara menyeluruh.

<!-- audit:inventory-summary -->

| Jenis terdeteksi | Akar kandidat |
|---|---|
| C# | 10 |
| C#, Java, Python, Rust, TypeScript | 1 |
| Java | 8 |
| JavaScript | 2 |
| Markdown/cuplikan tertanam | 16 |
| Notebook | 1 |
| Python | 19 |
| Rust | 6 |
| TypeScript | 14 |

<!-- /audit:inventory-summary -->

Inventaris terbatas menyediakan kolom yang diminta untuk setiap akar: modul, jalur,
bahasa, runtime yang dideklarasikan, deklarasi SDK MCP dan versi teresolusi jika
tersedia, versi protokol yang disebutkan dan diamati, sinyal transportasi, status
tinjauan autentikasi, deteksi pengujian, status tinjauan langkah menjalankan README/dan jumlah peringatan berdasarkan tingkat keparahan.
Kecocokan kata kunci secara eksplisit bukan bukti otorisasi atau perilaku transportasi yang benar.
atau perilaku transportasi.

### Pin dan keputusan kompatibilitas

- Paket TypeScript modular terkini pada sampel autentikasi teresolusi ke SDK 2.4.0;
  rentang di manifesnya kompatibel dengan lini stabil tersebut.
- Contoh SDK monolitik 1.x yang diuji tetap merupakan versi lama. Pertahankan labelnya sampai
  impor, API, manifes, client, dan pemeriksaan protokol dimigrasikan bersama; build TypeScript
  yang berhasil saja tidak cukup.
- Batas versi Python studi kasus `<2` melindungi kompatibilitas Chainlit/Semantic Kernel
  Resolusi baru dengan batasan lolos `pip-audit`. Menghapus
  batas tersebut tanpa menguji integrasi berstatus **BELUM TERVERIFIKASI**.
- Rust `rmcp` Deklarasi 2.1.0 tertinggal dari versi stabil 3.12.1. Contoh Java yang menggunakan Spring
  AI 2.0.2 tertinggal dari 2.1.0. Kompatibilitas dan remediasi dengan batasan tersebut
  memerlukan toolchain yang tidak tersedia; tidak ada peningkatan mayor yang belum diuji.
- Deklarasi C# pada 2.4.0 sesuai dengan baseline SDK yang diamati, tetapi pemulihan paket,
  build, pengujian, dan eksekusi protokol tetap **BELUM TERVERIFIKASI**.
- Dependensi Inspector mencakup komponen SDK yang lebih lama dan prarilis. Perbedaan
  mirror menghalangi pernyataan bahwa Inspector terbaru telah dipasang.

Lampiran terbatas mencakup indeks pin baris sumber dan keputusan.
Penyebutan dalam prosa tidak otomatis dianggap sebagai batas dependensi yang diberlakukan.

## Kesesuaian spesifikasi

Status di bawah berlaku untuk **bukti yang dikutip**, bukan setiap kemunculan di
repositori. Dokumentasi yang benar berbeda dari kesesuaian runtime.

<!-- audit:conformance -->

| Persyaratan | Penilaian | Bukti berkas/baris | Kualifikasi |
|---|---|---|---|
| Inti stateless dan metadata permintaan | Benar dalam panduan; kode lama masih ada | `01-CoreConcepts/mcp-2026-07-28.md:73` | Tujuh pemeriksaan penemuan Python modern lulus; delapan target JS/TS yang diuji masih menggunakan handshake lama. |
| Kesalahan penemuan dan versi | Benar dalam panduan dan subset modern yang diuji | `01-CoreConcepts/mcp-2026-07-28.md:73` | Tujuh target menolak versi yang tidak didukung dengan -32022. |
| Header perutean dan GET yang dihapus/dukungan melanjutkan | Benar dalam panduan; sampel HTTP lainnya BELUM TERVERIFIKASI | `01-CoreConcepts/mcp-2026-07-28.md:59`; `01-CoreConcepts/mcp-2026-07-28.md:147` | Pengujian HTTP autentikasi lulus; tidak ada pernyataan kesesuaian HTTP di seluruh repositori. |
| Permintaan dan respons input MRTR | Contoh yang keliru telah diperbaiki | `01-CoreConcepts/mcp-2026-07-28.md:106` | Contoh kini menggunakan metode/params dan skema objek; InputRequiredResult divalidasi terhadap tipe MCP 2.3.0. |
| resultType wajib | Penjelasan yang hilang telah ditambahkan; subset yang diuji benar | `01-CoreConcepts/mcp-2026-07-28.md:135` | Semua respons smoke modern yang diamati menyertakan complete. |
| Ping dan setLevel logging yang dihapus/setLevel | Penjelasan yang hilang telah ditambahkan | `01-CoreConcepts/mcp-2026-07-28.md:151` | Tingkat log per permintaan didokumentasikan; ketiadaan metode ini tidak diuji secara menyeluruh. |
| Tasks dan ekstensi | Benar dalam panduan; label panduan studi telah diperbaiki | `01-CoreConcepts/mcp-2026-07-28.md:170` | Integrasi Tasks eksperimental tidak dijalankan sepenuhnya. |
| Kolom cache dan daftar deterministik | Penjelasan yang tidak lengkap telah diperbaiki; subset yang diuji teramati | `01-CoreConcepts/mcp-2026-07-28.md:144` | Respons smoke modern yang dapat di-cache diperiksa; daftar alat berulang mempertahankan urutan dalam setiap proses. |
| Kesalahan sumber daya tidak ditemukan -32602 | Benar dalam panduan; cakupan kesalahan runtime BELUM TERVERIFIKASI | `01-CoreConcepts/mcp-2026-07-28.md:225` | Tidak ada klaim bahwa cabang sumber daya tidak ditemukan pada setiap server telah diuji. |
| 3.14 Pengambilan Sampel | Pemberitahuan deprekasi dan pengganti sudah benar | `03-GettingStarted/14-sampling/README.md:4` | Panggilan pengganti berbasis provider berstatus UNVERIFIED tanpa kredensial. |
| 5.4 Akar | Pemberitahuan deprekasi dan pengganti sudah benar | `05-AdvancedTopics/mcp-root-contexts/README.md:4` | Akar secara eksplisit bukan mekanisme kontrol akses. |
| 5.6 Pengambilan Sampel | Pemberitahuan deprekasi dan pengganti sudah benar | `05-AdvancedTopics/mcp-sampling/README.md:4` | Penyetelan/contoh provider belum diuji secara menyeluruh. |
| Handle lintas panggilan yang eksplisit | Sudah benar dalam panduan; klarifikasi otorisasi ditambahkan | `01-CoreConcepts/mcp-2026-07-28.md:93` | Pengikatan pemanggil, otorisasi per operasi, masa berlaku, dan pencabutan telah didokumentasikan. |
| Host/klien/server/terminologi model | Benar dalam definisi inti yang disampel; tinjauan global UNVERIFIED | `01-CoreConcepts/README.md:91`; `01-CoreConcepts/README.md:109` | Host membuat komponen klien; maksud model itu sendiri bukanlah implementasi transport MCP. |

<!-- /audit:conformance -->

Tujuh target Python menerima discovery 2026-07-28 dan menolak
versi yang tidak didukung dengan `-32022`; delapan target JavaScript/TypeScript menegosiasikan versi lama
yang setara. Permintaan berulang `tools/list` memiliki urutan yang stabil dalam
setiap proses yang diuji. Ini tidak membuktikan urutan lintas instans atau semua
skenario rangkaian uji kesesuaian.

## Hasil sampel

**LULUS** di bawah berarti pemeriksaan yang disebutkan berhasil, bukan bahwa setiap skenario
ujung-ke-ujung yang diminta berhasil. **DIPERBAIKI** menandai cacat yang berhasil direproduksi dan
diperbaiki. **GAGAL** berarti pemeriksaan yang dijalankan gagal. **TERHALANG** berarti cakupan yang diperlukan
belum lengkap. Matriks lengkap per akar disajikan berikut ini.

<!-- audit:sample-results -->

| Akar | Pemeriksaan yang dijalankan | Status | Kualifikasi |
|---|---|---|---|
| `02-Security/samples/cimd-dcr-auth` | Berkas bundle npm LULUS | TERHALANG | Pemeriksaan build/dan instalasi berhasil; cakupan integrasi/sampel penuh masih belum lengkap |
| `03-GettingStarted/01-first-server/solution/dotnet` | Runtime UNVERIFIED; hanya inventaris statis | TERHALANG | Penyiapan bersih hanya dengan README, runtime,/panggilan alat, atau integrasi yang diwajibkan belum diuji sepenuhnya |
| `03-GettingStarted/01-first-server/solution/java` | Runtime UNVERIFIED; hanya inventaris statis | TERHALANG | Penyiapan bersih hanya dengan README, runtime,/panggilan alat, atau integrasi yang diwajibkan belum diuji sepenuhnya |
| `03-GettingStarted/01-first-server/solution/python` | stdio LULUS (2026-07-28) | TERHALANG | Uji smoke stdio berhasil; bukan validasi/cloud/HTTP README penuh |
| `03-GettingStarted/01-first-server/solution/rust` | Runtime UNVERIFIED; hanya inventaris statis | TERHALANG | Penyiapan bersih hanya dengan README, runtime,/panggilan alat, atau integrasi yang diwajibkan belum diuji sepenuhnya |
| `03-GettingStarted/01-first-server/solution/typescript` | Berkas bundle npm LULUS; stdio LULUS (2025-11-25) | TERHALANG | Uji smoke stdio berhasil; bukan validasi/cloud/HTTP README penuh |
| `03-GettingStarted/02-client` | Runtime UNVERIFIED; hanya inventaris statis | TERHALANG | Penyiapan bersih hanya dengan README, runtime,/panggilan alat, atau integrasi yang diwajibkan belum diuji sepenuhnya |
| `03-GettingStarted/02-client/solution/dotnet` | Runtime UNVERIFIED; hanya inventaris statis | TERHALANG | Penyiapan bersih hanya dengan README, runtime,/panggilan alat, atau integrasi yang diwajibkan belum diuji sepenuhnya |
| `03-GettingStarted/02-client/solution/java` | Runtime UNVERIFIED; hanya inventaris statis | TERHALANG | Penyiapan bersih hanya dengan README, runtime,/panggilan alat, atau integrasi yang diwajibkan belum diuji sepenuhnya |
| `03-GettingStarted/02-client/solution/python` | Runtime UNVERIFIED; hanya inventaris statis | TERHALANG | Penyiapan bersih hanya dengan README, runtime,/panggilan alat, atau integrasi yang diwajibkan belum diuji sepenuhnya |
| `03-GettingStarted/02-client/solution/rust` | Runtime UNVERIFIED; hanya inventaris statis | TERHALANG | Penyiapan bersih hanya dengan README, runtime,/panggilan alat, atau integrasi yang diwajibkan belum diuji sepenuhnya |
| `03-GettingStarted/02-client/solution/server` | Runtime UNVERIFIED; hanya inventaris statis | TERHALANG | Penyiapan bersih hanya dengan README, runtime,/panggilan alat, atau integrasi yang diwajibkan belum diuji sepenuhnya |
| `03-GettingStarted/02-client/solution/typescript` | Berkas bundle npm LULUS; stdio LULUS (2025-11-25) | TERHALANG | Uji smoke stdio berhasil; bukan validasi/cloud/HTTP README penuh |
| `03-GettingStarted/03-llm-client/solution/dotnet` | Runtime UNVERIFIED; hanya inventaris statis | TERHALANG | Penyiapan bersih hanya dengan README, runtime,/panggilan alat, atau integrasi yang diwajibkan belum diuji sepenuhnya |
| `03-GettingStarted/03-llm-client/solution/java` | Runtime UNVERIFIED; hanya inventaris statis | TERHALANG | Penyiapan bersih hanya dengan README, runtime,/panggilan alat, atau integrasi yang diwajibkan belum diuji sepenuhnya |
| `03-GettingStarted/03-llm-client/solution/python` | Runtime UNVERIFIED; hanya inventaris statis | TERHALANG | Penyiapan bersih hanya dengan README, runtime,/panggilan alat, atau integrasi yang diwajibkan belum diuji sepenuhnya |
| `03-GettingStarted/03-llm-client/solution/rust` | Runtime UNVERIFIED; hanya inventaris statis | TERHALANG | Penyiapan bersih hanya dengan README, runtime,/panggilan alat, atau integrasi yang diwajibkan belum diuji sepenuhnya |
| `03-GettingStarted/03-llm-client/solution/typescript` | Berkas bundle npm LULUS; stdio LULUS (2025-11-25) | TERHALANG | Uji smoke stdio berhasil; bukan validasi/cloud/HTTP README penuh |
| `03-GettingStarted/05-stdio-server/solution/dotnet` | Runtime UNVERIFIED; hanya inventaris statis | TERHALANG | Penyiapan bersih hanya dengan README, runtime,/panggilan alat, atau integrasi yang diwajibkan belum diuji sepenuhnya |
| `03-GettingStarted/05-stdio-server/solution/python` | stdio LULUS (2026-07-28) | TERHALANG | Uji smoke stdio berhasil; bukan validasi/cloud/HTTP README penuh |
| `03-GettingStarted/05-stdio-server/solution/typescript` | Berkas bundle npm LULUS; stdio LULUS (2025-11-25) | TERHALANG | Uji smoke stdio berhasil; bukan validasi/cloud/HTTP README penuh |
| `03-GettingStarted/06-http-streaming/solution/dotnet` | Runtime UNVERIFIED; hanya inventaris statis | TERHALANG | Penyiapan bersih hanya dengan README, runtime,/panggilan alat, atau integrasi yang diwajibkan belum diuji sepenuhnya |
| `03-GettingStarted/06-http-streaming/solution/java/calculator-client` | Runtime UNVERIFIED; hanya inventaris statis | TERHALANG | Penyiapan bersih hanya dengan README, runtime,/panggilan alat, atau integrasi yang diwajibkan belum diuji sepenuhnya |
| `03-GettingStarted/06-http-streaming/solution/java/calculator-server` | Runtime UNVERIFIED; hanya inventaris statis | TERHALANG | Penyiapan bersih hanya dengan README, runtime,/panggilan alat, atau integrasi yang diwajibkan belum diuji sepenuhnya |
| `03-GettingStarted/06-http-streaming/solution/python` | Runtime UNVERIFIED; hanya inventaris statis | TERHALANG | Penyiapan bersih hanya dengan README, runtime,/panggilan alat, atau integrasi yang diwajibkan belum diuji sepenuhnya |
| `03-GettingStarted/06-http-streaming/solution/rust/calculator-httpclient` | Runtime UNVERIFIED; hanya inventaris statis | TERHALANG | Penyiapan bersih hanya dengan README, runtime,/panggilan alat, atau integrasi yang diwajibkan belum diuji sepenuhnya |
| `03-GettingStarted/06-http-streaming/solution/rust/calculator-httpserver` | Runtime UNVERIFIED; hanya inventaris statis | TERHALANG | Penyiapan bersih hanya dengan README, runtime,/panggilan alat, atau integrasi yang diwajibkan belum diuji sepenuhnya |
| `03-GettingStarted/10-advanced/code/python` | stdio LULUS (2026-07-28) | TERHALANG | Uji smoke stdio berhasil; bukan validasi/cloud/HTTP README penuh |
| `03-GettingStarted/10-advanced/code/typescript` | Berkas bundle npm GAGAL | GAGAL | Build berhasil; pengujian yang dinyatakan hanyalah placeholder yang gagal |
| `03-GettingStarted/11-simple-auth/code/basic/python` | Runtime UNVERIFIED; hanya inventaris statis | TERHALANG | Penyiapan bersih hanya dengan README, runtime,/panggilan alat, atau integrasi yang diwajibkan belum diuji sepenuhnya |
| `03-GettingStarted/11-simple-auth/code/basic/typescript` | Berkas bundle npm LULUS | TERHALANG | Pemeriksaan build/dan instalasi berhasil; cakupan integrasi/sampel penuh masih belum lengkap |
| `03-GettingStarted/11-simple-auth/code/jwt-lab/python` | Runtime UNVERIFIED; hanya inventaris statis | TERHALANG | Penyiapan bersih hanya dengan README, runtime,/panggilan alat, atau integrasi yang diwajibkan belum diuji sepenuhnya |
| `03-GettingStarted/11-simple-auth/code/jwt-lab/typescript` | Berkas bundle npm LULUS | TERHALANG | Pemeriksaan build/dan instalasi berhasil; cakupan integrasi/sampel penuh masih belum lengkap |
| `03-GettingStarted/11-simple-auth/solution/python` | Runtime UNVERIFIED; hanya inventaris statis | TERHALANG | Penyiapan bersih hanya dengan README, runtime,/panggilan alat, atau integrasi yang diwajibkan belum diuji sepenuhnya |
| `03-GettingStarted/11-simple-auth/solution/typescript` | Berkas bundle npm LULUS | TERHALANG | Pemeriksaan build/dan instalasi berhasil; cakupan integrasi/sampel penuh masih belum lengkap |
| `03-GettingStarted/14-sampling/code/python` | Runtime UNVERIFIED; hanya inventaris statis | TERHALANG | Penyiapan bersih hanya dengan README, runtime,/panggilan alat, atau integrasi yang diwajibkan belum diuji sepenuhnya |
| `03-GettingStarted/14-sampling/solution/python` | Runtime UNVERIFIED; hanya inventaris statis | TERHALANG | Penyiapan bersih hanya dengan README, runtime,/panggilan alat, atau integrasi yang diwajibkan belum diuji sepenuhnya |
| `03-GettingStarted/15-mcp-apps/assignment/typescript` | Runtime UNVERIFIED; hanya inventaris statis | TERHALANG | Penyiapan bersih hanya dengan README, runtime,/panggilan alat, atau integrasi yang diwajibkan belum diuji sepenuhnya |
| `03-GettingStarted/15-mcp-apps/code/typescript/my-app` | Berkas bundle npm GAGAL | GAGAL | Build berhasil; pengujian yang dinyatakan hanyalah placeholder yang gagal |
| `03-GettingStarted/15-mcp-apps/ext-apps/examples/basic-host` | Berkas bundle npm GAGAL | TERHALANG | Instalasi bersih terhalang karena artefak mirror yang diwajibkan tidak tersedia |
| `03-GettingStarted/samples/csharp/src` | Runtime UNVERIFIED; hanya inventaris statis | TERHALANG | Penyiapan bersih hanya dengan README, runtime,/panggilan alat, atau integrasi yang diwajibkan belum diuji sepenuhnya |
| `03-GettingStarted/samples/java/calculator` | Runtime UNVERIFIED; hanya inventaris statis | TERHALANG | Penyiapan bersih hanya dengan README, runtime,/panggilan alat, atau integrasi yang diwajibkan belum diuji sepenuhnya |
| `03-GettingStarted/samples/javascript` | Berkas bundle npm LULUS; stdio LULUS (2025-11-25) | DIPERBAIKI | Kegagalan protokol stdout berhasil direproduksi dan diperbaiki; regresi aritmetika dan pembagian dengan nol berhasil |
| `03-GettingStarted/samples/python` | stdio LULUS (2026-07-28); 2 pengujian pytest dan pemeriksaan langsung fungsi/protokol LULUS | LULUS | Pemeriksaan stdio kalkulator berhasil; bukan sertifikasi kesesuaian umum |
| `03-GettingStarted/samples/rust` | Runtime UNVERIFIED; hanya inventaris statis | TERHALANG | Penyiapan bersih hanya dengan README, runtime,/panggilan alat, atau integrasi yang diwajibkan belum diuji sepenuhnya |
| `03-GettingStarted/samples/typescript` | Berkas bundle npm LULUS; stdio LULUS (2025-11-25) | DIPERBAIKI | Kegagalan protokol stdout berhasil direproduksi dan diperbaiki; regresi aritmetika dan pembagian dengan nol berhasil |
| `04-PracticalImplementation/samples/csharp/src/AppHost` | Runtime UNVERIFIED; hanya inventaris statis | TERHALANG | Penyiapan bersih hanya dengan README, runtime,/panggilan alat, atau integrasi yang diwajibkan belum diuji sepenuhnya |
| `04-PracticalImplementation/samples/csharp/src/Calculator` | Runtime UNVERIFIED; hanya inventaris statis | TERHALANG | Penyiapan bersih hanya dengan README, runtime,/panggilan alat, atau integrasi yang diwajibkan belum diuji sepenuhnya |
| `04-PracticalImplementation/samples/csharp/src/ServiceDefaults` | Runtime UNVERIFIED; hanya inventaris statis | TERHALANG | Penyiapan bersih hanya dengan README, runtime,/panggilan alat, atau integrasi yang diwajibkan belum diuji sepenuhnya |
| `04-PracticalImplementation/samples/java/containerapp` | Runtime UNVERIFIED; hanya inventaris statis | TERHALANG | Penyiapan bersih hanya dengan README, runtime,/panggilan alat, atau integrasi yang diwajibkan belum diuji sepenuhnya |
| `04-PracticalImplementation/samples/javascript` | Berkas bundle npm LULUS; stdio LULUS (2025-11-25) | TERHALANG | Uji smoke stdio berhasil; bukan validasi/cloud/HTTP README penuh |
| `04-PracticalImplementation/samples/python` | stdio LULUS (2026-07-28) | TERHALANG | Uji smoke stdio berhasil; bukan validasi/cloud/HTTP README penuh |
| `04-PracticalImplementation/samples/typescript` | Berkas bundle npm LULUS; stdio LULUS (2025-11-25) | TERHALANG | Uji smoke stdio berhasil; bukan validasi/cloud/HTTP README penuh |
| `05-AdvancedTopics` | Runtime UNVERIFIED; hanya inventaris statis | TERHALANG | Penyiapan bersih hanya dengan README, runtime,/panggilan alat, atau integrasi yang diwajibkan belum diuji sepenuhnya |
| `05-AdvancedTopics/mcp-foundry-agent-integration` | Runtime UNVERIFIED; hanya inventaris statis | TERHALANG | Penyiapan bersih hanya dengan README, runtime,/panggilan alat, atau integrasi yang diwajibkan belum diuji sepenuhnya |
| `05-AdvancedTopics/mcp-oauth2-demo` | Runtime UNVERIFIED; hanya inventaris statis | TERHALANG | Penyiapan bersih hanya dengan README, runtime,/panggilan alat, atau integrasi yang diwajibkan belum diuji sepenuhnya |
| `05-AdvancedTopics/web-search-mcp` | Runtime UNVERIFIED; hanya inventaris statis | TERHALANG | Penyiapan bersih hanya dengan README, runtime,/panggilan alat, atau integrasi yang diwajibkan belum diuji sepenuhnya |
| `08-BestPractices/reliability-sidecars/python` | 6 kasus unittest LULUS | LULUS | Latihan keandalan lokal yang didokumentasikan telah diuji; tidak ada klaim integrasi layanan terhosting |
| `09-CaseStudy/docs-mcp/solution/python` | Runtime UNVERIFIED; hanya inventaris statis | TERHALANG | Penyiapan bersih hanya dengan README, runtime,/panggilan alat, atau integrasi yang diwajibkan belum diuji sepenuhnya |
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab2/code` | Runtime UNVERIFIED; hanya inventaris statis | TERHALANG | Penyiapan bersih hanya dengan README, runtime,/panggilan alat, atau integrasi yang diwajibkan belum diuji sepenuhnya |
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab3/code/weather_mcp` | stdio LULUS (2026-07-28) | TERHALANG | Uji smoke stdio berhasil; bukan validasi/cloud/HTTP README penuh |
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab3/code/weather_mcp/inspector` | Berkas bundle npm LULUS | TERHALANG | Pemeriksaan build/dan instalasi berhasil; cakupan integrasi/sampel penuh masih belum lengkap |
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab4/code/github_mcp_server` | stdio TERHALANG (2026-07-28) | TERHALANG | Discovery/cuaca mock berhasil; alat Git dan VS Code eksternal sengaja tidak dijalankan |
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab4/code/github_mcp_server/inspector` | Berkas bundle npm LULUS | TERHALANG | Pemeriksaan build/dan instalasi berhasil; cakupan integrasi/sampel penuh masih belum lengkap |
| `11-MCPServerHandsOnLabs/00-Introduction` | Runtime UNVERIFIED; hanya inventaris statis | TERHALANG | Penyiapan bersih hanya dengan README, runtime,/panggilan alat, atau integrasi yang diwajibkan belum diuji sepenuhnya |
| `11-MCPServerHandsOnLabs/01-Architecture` | Runtime UNVERIFIED; hanya inventaris statis | TERHALANG | Penyiapan bersih hanya dengan README, runtime,/panggilan alat, atau integrasi yang diwajibkan belum diuji sepenuhnya |
| `11-MCPServerHandsOnLabs/02-Security` | Runtime UNVERIFIED; hanya inventaris statis | TERHALANG | Penyiapan bersih hanya dengan README, runtime,/panggilan alat, atau integrasi yang diwajibkan belum diuji sepenuhnya |
| `11-MCPServerHandsOnLabs/03-Setup` | Runtime UNVERIFIED; hanya inventaris statis | TERHALANG | Penyiapan bersih hanya dengan README, runtime,/panggilan alat, atau integrasi yang diwajibkan belum diuji sepenuhnya |
| `11-MCPServerHandsOnLabs/04-Database` | Runtime UNVERIFIED; hanya inventaris statis | TERHALANG | Penyiapan bersih hanya dengan README, runtime,/panggilan alat, atau integrasi yang diwajibkan belum diuji sepenuhnya |
| `11-MCPServerHandsOnLabs/05-MCP-Server` | Runtime UNVERIFIED; hanya inventaris statis | TERHALANG | Penyiapan bersih hanya dengan README, runtime,/panggilan alat, atau integrasi yang diwajibkan belum diuji sepenuhnya |
| `11-MCPServerHandsOnLabs/06-Tools` | Runtime BELUM DIVERIFIKASI; hanya inventaris statis | TERHALANG | Penyiapan hanya README yang bersih, runtime yang diwajibkan/pemanggilan alat, atau integrasi belum sepenuhnya diuji |
| `11-MCPServerHandsOnLabs/07-Semantic-Search` | Runtime BELUM DIVERIFIKASI; hanya inventaris statis | TERHALANG | Penyiapan hanya README yang bersih, runtime yang diwajibkan/pemanggilan alat, atau integrasi belum sepenuhnya diuji |
| `11-MCPServerHandsOnLabs/08-Testing` | Runtime BELUM DIVERIFIKASI; hanya inventaris statis | TERHALANG | Penyiapan hanya README yang bersih, runtime yang diwajibkan/pemanggilan alat, atau integrasi belum sepenuhnya diuji |
| `11-MCPServerHandsOnLabs/09-VS-Code` | Runtime BELUM DIVERIFIKASI; hanya inventaris statis | TERHALANG | Penyiapan hanya README yang bersih, runtime yang diwajibkan/pemanggilan alat, atau integrasi belum sepenuhnya diuji |
| `11-MCPServerHandsOnLabs/10-Deployment` | Runtime BELUM DIVERIFIKASI; hanya inventaris statis | TERHALANG | Penyiapan hanya README yang bersih, runtime yang diwajibkan/pemanggilan alat, atau integrasi belum sepenuhnya diuji |
| `11-MCPServerHandsOnLabs/11-Monitoring` | Runtime BELUM DIVERIFIKASI; hanya inventaris statis | TERHALANG | Penyiapan hanya README yang bersih, runtime yang diwajibkan/pemanggilan alat, atau integrasi belum sepenuhnya diuji |
| `11-MCPServerHandsOnLabs/12-Best-Practices` | Runtime BELUM DIVERIFIKASI; hanya inventaris statis | TERHALANG | Penyiapan hanya README yang bersih, runtime yang diwajibkan/pemanggilan alat, atau integrasi belum sepenuhnya diuji |

<!-- /audit:sample-results -->

### Perintah dan output yang diamati

| Pemeriksaan | Perintah | Bukti yang diamati |
|---|---|---|
| Pemeriksaan proyek npm | Di masing-masing dari 17 proyek: `npm ci --ignore-scripts --no-audit --no-fund`, build yang dideklarasikan, tes yang dideklarasikan jika tersedia | 14 rangkaian perintah berhasil, 3 gagal. Sebagian besar proyek tidak memiliki tes. Skrip siklus hidup sengaja dinonaktifkan, sehingga ini bukan pelaksanaan harfiah dari setiap prosedur penyiapan README. |
| Regresi kalkulator | JavaScript `npm test`; TypeScript `npm test` build, lalu menjalankan tes bersama | Keduanya berhasil. Sebelum perbaikan, teks startup pada stdout menyebabkan penguraian JSON gagal. Keempat alat aritmetika dan pembagian dengan nol diperiksa. |
| Autentikasi TypeScript | `npm run build` dan `npm test` | Build dan 12 tes berhasil. Proses masuk melalui penyedia otorisasi eksternal tidak diuji. |
| Kalkulator Python | `python -m pytest -q`; yang sudah ada `test_calculator.py` | Dua tes pytest dan pemeriksaan langsung fungsi protokol/berhasil. |
| Sidecar keandalan | `python -m unittest discover` di direktori contohnya | Enam tes berhasil, termasuk kasus kegagalan/restart/dan konkurensi. |
| Uji asap protokol Stdio | Lokal sesi `smoke-stdio.py` memulai setiap server dan mengirim JSON-RPC | 14 BERHASIL, 1 TERHALANG. Penemuan atau inisialisasi lama, daftar alat berulang, pemanggilan alat aman yang ditinjau, sumber daya yang diekspos/templat dan prompt diuji. Kolom modern yang diwajibkan `resultType` dan cache diperiksa. |
| Sintaks Python | Parse semua file Python berbahasa Inggris yang dilacak dengan `ast.parse` | 39 file berhasil di-parse. Ini tidak membuktikan kebenaran runtime. |
| Pemulihan kunci lab | `python -m uv sync --project <lab> --frozen --offline --no-dev --python <audit-python>` | Kedua kunci kanonis final dipulihkan; masing-masing berisi 38 paket. Pemeriksaan asap menggunakan lingkungan lab yang persis sama. |

Proyek TypeScript lanjutan dan MCP Apps my-app berhasil di-build, tetapi skrip
tes yang dideklarasikan hanyalah placeholder yang gagal. Basic-host tidak dapat menyelesaikan instalasi bersih
karena mirror yang dikonfigurasi mengembalikan 404 untuk artefak yang diwajibkan.
Jangan diam-diam menghapus kegagalan ini atau menyebut sampel telah diuji sepenuhnya.

Node 24.23.0 dan Python 3.13.14 digunakan dalam alat audit terisolasi. Host
memiliki runtime .NET tetapi tidak memiliki SDK .NET, serta tidak memiliki toolchain Java/Maven atau Rust/Cargo.
Build, tes, pemindai native, dan pemeriksaan protokol langsung tersebut **BELUM DIVERIFIKASI**.
Tidak ada perubahan runtime global yang dilakukan pada mesin bersama.

Kode yang terhubung ke cloud, penghentian model/ketersediaan deployment, Azure
konfigurasi, alur penyedia OAuth langsung, isolasi RLS basis data, interaksi VS Code
dan perilaku HTTP di luar tes autentikasi masih **BELUM DIVERIFIKASI**.
Tidak ada kredensial yang diberikan. Alias deployment tidak boleh diasumsikan sebagai
ID model kanonis. Tidak semua cuplikan README dikompilasi atau dibandingkan dengan
implementasinya, dan tes asap yang tidak ada tidak ditambahkan ke semua lab.

## Temuan keamanan

### Tinjauan konten

Panduan keamanan [sumber](./02-Security/mcp-security-best-practices.md)
sudah mencakup validasi audiens token, tanpa penerusan, handle yang terikat pada pemanggil,
hak akses minimal, batas input, perubahan definisi alat, dan persetujuan proxy.
Contoh [autentikasi](./02-Security/samples/cimd-dcr-auth/README.md) membedakan
validasi server sumber daya dari tanggung jawab server/otorisasi,
mengutamakan CIMD, mendokumentasikan kontrol PKCE dan SSRF, serta telah menjalani tes JWT dan
cakupan. Pengamatan ini bukan tinjauan lengkap atas setiap cuplikan keamanan.

<!-- audit:security-coverage -->

| Topik | Penilaian | Bukti file/dan baris |
|---|---|---|
| OAuth 2.1 / PKCE | Ada dalam penyiapan autentikasi; alur penyedia langsung BELUM DIVERIFIKASI | `02-Security/samples/cimd-dcr-auth/README.md:88` |
| Metadata sumber daya terlindungi dan indikator sumber daya | Ada dalam panduan autentikasi; interoperabilitas lintas penyedia BELUM DIVERIFIKASI | `02-Security/samples/cimd-dcr-auth/README.md:25`; `02-Security/samples/cimd-dcr-auth/README.md:160` |
| Validasi audiens / tanpa penerusan | Ada; tes JWT/cakupan berhasil pada contoh autentikasi | `02-Security/mcp-security-best-practices.md:42` |
| Validasi penerbit RFC 9207 | Aturan penerbit yang tidak ada secara kondisional telah diperbaiki; alur browser klien BELUM DIVERIFIKASI | `01-CoreConcepts/mcp-2026-07-28.md:184` |
| CIMD diutamakan / DCR tidak lagi disarankan | Ada; klasifikasi mekanisme diuji | `02-Security/samples/cimd-dcr-auth/README.md:7` |
| Deputi yang keliru | Ada; implementasi proxy lengkap BELUM DIVERIFIKASI | `02-Security/mcp-security-best-practices.md:124` |
| SSRF | Didokumentasikan sebagai tanggung jawab server otorisasi; cakupan implementasi BELUM DIVERIFIKASI | `02-Security/samples/cimd-dcr-auth/README.md:263` |
| Pembajakan sesi dan handle | Ada untuk handle; semua sesi lama yang dipertahankan BELUM DIVERIFIKASI | `02-Security/mcp-security-best-practices.md:56` |
| Injeksi prompt, peracunan, dan rug pull | Batasan/kontrol perubahan metadata tersedia; efektivitas BELUM DIVERIFIKASI | `02-Security/mcp-security-best-practices.md:76` |
| Hak akses minimal dan validasi input | Ada; bukan bukti bahwa setiap contoh tersemat menerapkannya | `02-Security/mcp-security-best-practices.md:83` |
| Loopback / Origin / DNS rebinding | BELUM DIVERIFIKASI di seluruh contoh HTTP | `03-GettingStarted/11-simple-auth/README.md:235` |
| Penanganan rahasia dan token/pencatatan PII | Cakupan pemindai parsial; riwayat dan semua jalur pencatatan BELUM DIVERIFIKASI | `02-Security/mcp-security-best-practices.md:45` |
| Entra ID dan RLS basis data | Teks terpilih diperiksa; isolasi tenant dan alur identitas langsung BELUM DIVERIFIKASI | `05-AdvancedTopics/mcp-security-entra/README.md:85`; `11-MCPServerHandsOnLabs/02-Security/README.md:80` |

<!-- /audit:security-coverage -->

Teks panduan yang diperbaiki menjelaskan penolakan penerbit yang tidak ada secara kondisional`iss` integritas,
status MRTR yang dilindungi dan otorisasi pada setiap operasi handle.
Contoh basis data, OAuth lanjutan, Entra ID, serta contoh besar tersemat lainnya
masih memerlukan tinjauan runtime dan semantik baris demi baris. Tidak ada klaim bahwa
semua penanganan otorisasi, shell, SQL, jalur file, Origin, pencatatan token, atau PII
aman.

### Cakupan tinjauan kode

Pembantu tinjauan keamanan yang tersedia di lingkungan ini hanya menerima file yang berubah
dan menolak meninjau baseline ketika diff awal kosong. Karena itu,
respons diff kosongnya **bukan** penilaian kerentanan baseline.
Tidak ada kerentanan sumber baseline baru yang dikonfirmasi secara independen dan dinyatakan di sini.

| # | Tingkat keparahan | File | Baris | Kerentanan | Keyakinan |
|---|----------|------|-------|---------------|------------|

Tabel kosong mencatat **tinjauan baseline yang belum lengkap,**, bukan berarti risiko repositori nol.
Peringatan dependensi yang diketahui tercantum lengkap dalam Register Peringatan terbatas.
Temuan sumber yang berpotensi sensitif harus mengikuti MSRC, bukan isu publik.

### Pemindai dependensi dan rahasia

| Pemindai | Hasil | Batasan cakupan |
|---|---|---|
| `npm audit --package-lock-only --json` | Dicoba untuk semua 17 manifes npm; sebagian besar terhalang oleh HTTP 429 dari layanan audit yang dikonfigurasi | Audit proyek autentikasi yang kemudian berhasil tetap melaporkan advisori yang diketahui dan belum terselesaikan. Akses langsung ke registry gagal karena TLS. Kegagalan bukan berarti tidak ada kerentanan; cakupan advisori baru masih belum diverifikasi. |
| `pip-audit` | Tidak ada kerentanan yang diketahui pada kelima target resolusi/manifes Python yang ditinjau | Lingkungan kalkulator, requirements lanjutan, requirements studi kasus terbatas, dan kedua lingkungan lab beku yang persis sama. Versi pip tooling yang awalnya kedaluwarsa ditingkatkan di dalam lingkungan terisolasi lalu diaudit ulang. Ini adalah resolusi baru atau pemeriksaan lingkungan yang persis sama sebagaimana diidentifikasi, bukan pemindaian semua lockfile historis. |
| Pemindaian native NuGet | **BELUM DIVERIFIKASI** | `dotnet list package --vulnerable --include-transitive` memerlukan SDK yang tidak tersedia. |
| OWASP dependency-check | **BELUM DIVERIFIKASI** | Java/tooling Maven tidak tersedia. |
| `cargo audit` | **BELUM DIVERIFIKASI** | Rust/tooling Cargo tidak tersedia. Empat peringatan Rust tetap didokumentasikan. |
| `govulncheck` | Tidak berlaku | Tidak ditemukan manifes Go. |
| Gitleaks 8.30.1 | Tiga kandidat di working tree yang disamarkan | Triase privat mengidentifikasi satu substitusi shell yang bukan rahasia dan dua JWT dokumentasi yang kedaluwarsa. Validitas tanda tangan dan penerimaan token tersebut saat ini masih belum diverifikasi; tidak satu pun dipastikan sebagai kredensial aktif. Terjemahan yang dihasilkan, dependensi, dan build dikecualikan. Riwayat Git tidak dipindai. |

Tidak ada advisori aplikasi baru yang dikonfirmasi selain yang ada dalam register aktif
oleh pemindaian tambahan yang telah diselesaikan. Pemindaian native yang tidak lengkap berarti hal ini bukan
bukti bahwa GitHub menemukan semua masalah. Jika suatu kandidat adalah kredensial sungguhan, anggaplah
telah bocor: pemilik harus segera menggantinya dan memutuskan apakah akan menulis ulang
riwayat. Jangan salin nilai token ke isu, PR, atau laporan ini.

### Pengaturan keamanan repositori

Pengaturan hanya diperiksa; tidak ada yang diubah.

| Pengaturan | Pengamatan | Tindakan yang disarankan |
|---|---|---|
| Peringatan Dependabot | Akses baca berfungsi untuk 185 peringatan aktif; endpoint pengaturan HTTP 404 | Administrator harus mengonfirmasi pengaturan dan mengizinkan penghitungan ulang setelah merge. |
| Pembaruan keamanan | **BELUM DIVERIFIKASI: HTTP 404** | Perlu verifikasi administrator; tidak adanya PR Dependabot terbuka bukan bukti bahwa pembaruan dinonaktifkan. |
| Pembaruan versi | Tidak ditemukan yang dilacak `.github/dependabot.yml` atau `.yaml` tersedia | Tambahkan cakupan untuk setiap direktori manifes dan ekosistem setelah ditinjau oleh pemelihara. |
| Penyiapan default CodeQL/bahasa | **BELUM DIVERIFIKASI: HTTP 403**, memerlukan otorisasi admin; tidak ditemukan alur kerja CodeQL yang dilacak | Konfirmasikan konfigurasi aktual dan cakupan untuk bahasa yang tersedia. |
| Pemindaian rahasia/perlindungan push | **BELUM DIVERIFIKASI**: endpoint peringatan 404, pengaturan keamanan repositori tidak ada dalam respons | Administrator harus membedakan fitur yang dinonaktifkan dari akses yang tidak memadai. |
| Pelaporan kerentanan privat | API secara eksplisit mengembalikan `enabled: false` | Konfirmasikan kebijakan dengan pemelihara; MSRC adalah jalur pelaporan yang didokumentasikan. Jangan aktifkan jalur pelaporan lain yang bersaing tanpa persetujuan. |

## Masalah dokumentasi

Pemeriksa tautan mengurai **158 file Markdown berbahasa Inggris**, dan menemukan **599 kemunculan tautan lokal
serta** 601 target eksternal unik **sebelum laporan baru.** Ia menemukan 583 jalur lokal yang ada dan 16 kemunculan jalur yang tidak ditemukan. Hasil eksternal
mencakup 530 tautan yang dapat dijangkau, 34 HTTP 404
410 kandidat dikonfirmasi dengan GET,/27 respons HTTP yang belum diverifikasi, 9 kegagalan jaringan, dan 1 contoh yang dilewati
URL lokal./404 yang memerlukan autentikasi atau bergantung pada konteks belum tentu menunjukkan bahwa sumber daya telah dihentikan.
Sumber

<!-- audit:links -->

| Target | Temuan | Jalur tidak ditemukan |
|---|---|---|
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab3/code/weather_mcp/README.md` | `.vscode/tasks.json` | 4 kemunculan (Jalur tidak ditemukan) |
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab3/code/weather_mcp/README.md` | `.vscode/launch.json` | 2 kemunculan (Jalur tidak ditemukan) |
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab3/code/weather_mcp/README.md` | `.aitk/mcp.json` | 2 kemunculan (Jalur tidak ditemukan) |
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab4/code/github_mcp_server/README.md` | `.vscode/tasks.json` | 4 kemunculan (Jalur tidak ditemukan) |
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab4/code/github_mcp_server/README.md` | `.vscode/launch.json` | 2 kemunculan (Jalur tidak ditemukan) |
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab4/code/github_mcp_server/README.md` | `.aitk/mcp.json` | 2 kemunculan (GET 404; pengganti BELUM DIVERIFIKASI) |
| `02-Security/azure-content-safety.md` | https://learn.microsoft.com/azure/ai-services/content-safety/concepts/prompt-shield | GET 404; pengganti BELUM DIVERIFIKASI |
| `02-Security/azure-content-safety.md` | https://learn.microsoft.com/rest/api/contentsafety/ | GET 404; pengganti BELUM DIVERIFIKASI |
| `02-Security/azure-content-safety.md` | https://learn.microsoft.com/azure/ai-services/content-safety/quickstart-csharp | GET 404; pengganti BELUM DIVERIFIKASI |
| `02-Security/azure-content-safety.md` | https://learn.microsoft.com/azure/ai-services/content-safety/quickstart-client-libraries-rest-api | GET 404; pengganti BELUM DIVERIFIKASI |
| `02-Security/azure-content-safety.md` | https://learn.microsoft.com/azure/ai-services/content-safety/concepts/best-practices | GET 404; pengganti BELUM DIVERIFIKASI |
| `02-Security/mcp-best-practices.md` | https://learn.microsoft.com/azure/architecture/example-scenario/confidential/end-to-end-encryption | GET 404; pengganti BELUM DIVERIFIKASI |
| `02-Security/mcp-best-practices.md` | https://learn.microsoft.com/azure/architecture/guide/responsible-ai/responsible-ai-overview | GET 404; pengganti BELUM DIVERIFIKASI |
| `02-Security/mcp-best-practices.md` | https://learn.microsoft.com/security/engineering/devsecops | GET 404; pengganti BELUM DIVERIFIKASI |
| `02-Security/mcp-best-practices.md` | https://learn.microsoft.com/security/engineering/infrastructure-security | GET 404; pengganti BELUM DIVERIFIKASI |
| `03-GettingStarted/01-first-server/README.md`; `03-GettingStarted/README.md` | https://learn.microsoft.com/samples/azure-samples/mcp-container-ts/mcp-container-ts/ | GET 404; pengganti BELUM DIVERIFIKASI |
| `03-GettingStarted/01-first-server/README.md`; `03-GettingStarted/README.md` | https://learn.microsoft.com/samples/azure-samples/openai-mcp-agent-dotnet/openai-mcp-agent-dotnet/ | GET 404; pengganti BELUM DIVERIFIKASI |
| `03-GettingStarted/02-client/README.md` | https://github.com/modelcontextprotocol/csharp-sdk/blob/main/src/ModelContextProtocol/Client/ | GET 404; pengganti BELUM DIVERIFIKASI |
| `03-GettingStarted/03-llm-client/README.md` | https://platform.openai.com/docs/libraries/rust#rust | GET 404; pengganti BELUM DIVERIFIKASI |
| `04-PracticalImplementation/README.md` | https://github.com/orgs/modelcontextprotocol/discussions/246 | GET 404; pengganti BELUM DIVERIFIKASI |
| `05-AdvancedTopics/README.md` | https://learn.microsoft.com/en-us/ai-services/ | GET 404; pengganti BELUM DIVERIFIKASI |
| `05-AdvancedTopics/mcp-contextengineering/README.md` | https://learn.microsoft.com/en-us/azure/ai-services/openai/concepts/context-window | GET 404; pengganti BELUM DIVERIFIKASI |
| `05-AdvancedTopics/mcp-contextengineering/README.md` | https://www.microsoft.com/en-us/research/blog/retrieval-augmented-generation-rag-and-frontier-models/ | GET 404; pengganti BELUM DIVERIFIKASI |
| `06-CommunityContributions/README.md`; `11-MCPServerHandsOnLabs/README.md`; `11-MCPServerHandsOnLabs/README.md`; `12-tooling/README.md`; `12-tooling/README.md`; `README.md` | https://github.com/orgs/modelcontextprotocol/discussions | GET 404; pengganti BELUM DIVERIFIKASI |
| `07-LessonsfromEarlyAdoption/README.md`; `07-LessonsfromEarlyAdoption/README.md`; `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab2/README.md` | https://github.com/microsoft/files-mcp-server | GET 404; pengganti BELUM DIVERIFIKASI |
| `07-LessonsfromEarlyAdoption/microsoft-mcp-servers.md`; `07-LessonsfromEarlyAdoption/microsoft-mcp-servers.md` | https://code.visualstudio.com/docs/copilot/copilot-mcp | GET 404; pengganti BELUM DIVERIFIKASI |
| `07-LessonsfromEarlyAdoption/microsoft-mcp-servers.md` | https://devblogs.microsoft.com/azure-sql/introducing-mssql-mcp-server/ | GET 404; pengganti BELUM DIVERIFIKASI |
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/README.md`; `11-MCPServerHandsOnLabs/09-VS-Code/README.md` | https://modelcontextprotocol.io/docs/best-practices | GET 404; pengganti BELUM DIVERIFIKASI |
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab3/README.md` | https://modelcontextprotocol.io/docs/sdk/python | GET 404; pengganti BELUM DIVERIFIKASI |
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab3/README.md` | https://code.visualstudio.com/docs/ai/ai-toolkit | GET 404; pengganti BELUM DIVERIFIKASI |
| `11-MCPServerHandsOnLabs/02-Security/README.md`; `11-MCPServerHandsOnLabs/04-Database/README.md`; `11-MCPServerHandsOnLabs/06-Tools/README.md` | https://www.postgresql.org/docs/current/security.html | GET 404; pengganti BELUM DIVERIFIKASI |
| `11-MCPServerHandsOnLabs/02-Security/README.md`; `11-MCPServerHandsOnLabs/04-Database/README.md` | https://docs.microsoft.com/azure/architecture/patterns/multitenancy | GET 404; pengganti BELUM DIVERIFIKASI |
| `11-MCPServerHandsOnLabs/07-Semantic-Search/README.md` | https://platform.openai.com/docs/guides/embeddings/what-are-embeddings | GET 404; pengganti BELUM DIVERIFIKASI |
| `11-MCPServerHandsOnLabs/07-Semantic-Search/README.md` | https://www.pinecone.io/learn/vector-search-optimization/ | GET 404; pengganti BELUM DIVERIFIKASI |
| `11-MCPServerHandsOnLabs/07-Semantic-Search/README.md` | https://weaviate.io/blog/vector-search-best-practices | GET 404; pengganti BELUM DIVERIFIKASI |
| `11-MCPServerHandsOnLabs/07-Semantic-Search/README.md` | https://blog.vespa.ai/hybrid-search/ | GET 404; pengganti BELUM DIVERIFIKASI |
| `11-MCPServerHandsOnLabs/11-Monitoring/README.md` | https://cloud.google.com/architecture/framework/reliability/monitoring-alerting-logging | GET 404; pengganti BELUM DIVERIFIKASI |
| `11-MCPServerHandsOnLabs/12-Best-Practices/README.md`; `12-tooling/01-copilot-app/README.md` | https://github.com/microsoft/MCP-Server-and-PostgreSQL-Sample-Retail/discussions | GET 404; pengganti BELUM DIVERIFIKASI |
| `README.md` | https://GitHub.com/microsoft/mcp-for-beginners/watchers | GET 404; pengganti BELUM DIVERIFIKASI |
| `README.md` | https://GitHub.com/microsoft/mcp-for-beginners/stargazers | GET 404; pengganti BELUM DIVERIFIKASI |

<!-- /audit:links -->

Tautan HTML mentah, jangkar heading, URL yang dibuat secara dinamis, dan URL di dalam
contoh berpagar belum diperiksa secara menyeluruh. Bukti yang dibatasi tetap menyertakan
semua pemetaan sumber URL/. Tidak ada URL pengganti yang ditebak hanya untuk mengabaikan suatu
pemeriksaan.

README root dan panduan studi kini menautkan audit ini serta membedakan sampel lama
dari ketersediaan SDK saat ini. Changelog mencatat koreksi ini.
Kedua README kalkulator mendokumentasikan protokol lama, pengujian, dan persyaratan stderr yang sebenarnya.
Cuplikan lainnya dan seluruh tabel kurikulum belum
dicocokkan secara menyeluruh dengan setiap dependensi yang berubah.

PR #1279 menaikkan persyaratan minimum TypeScript untuk README server pertama, klien, dan klien LLM
menjadi Node.js 20, sesuai dengan adapter Hono yang terkunci, alih-alih menjanjikan
kompatibilitas dengan Node.js 18. Semua rentang engine Node yang terkunci di proyek-proyek tersebut
menerima 20.0.0; ini adalah pemeriksaan metadata, bukan eksekusi di Node.js 20.

## Remediasi yang diprioritaskan

| Prioritas | Tindakan | Modul pemilik/peran | Upaya |
|---|---|---|---|
| Kritis | Tinjau dan gabungkan ketiga PR yang cakupannya terbatas, lalu periksa kembali alert; jangan berasumsi alert akan tertutup otomatis | Pemelihara Modul 02, 03, 10 | M |
| Kritis | Tuntaskan kelompok advisori yang tersisa dan validasi setiap jalur terdampak; penghambat tercantum dalam register terbatas | Pemelihara Modul 03, 04, 10 dan sampel Rust | L |
| Tinggi | Triage kandidat rahasia dan alert pemindaian rahasia yang tidak dapat diakses secara privat; lakukan rotasi hanya jika kredensial sungguhan teridentifikasi | Penanggung jawab keamanan repositori, pemilik kredensial | M |
| Tinggi | Selesaikan tinjauan keamanan sumber dasar, pemindaian ekosistem native, pemeriksaan HTTP, pemeriksaan cloud/dan basis data, serta instalasi bersih yang hanya menggunakan README | Semua pemilik sampel | L |
| Tinggi | Migrasikan sampel SDK lama dengan pengujian regresi tingkat protokol; pertahankan label lama yang eksplisit sampai terverifikasi | Modul 03, 04, 09, 10 | L |
| Sedang | Ganti pengujian placeholder yang gagal dan tambahkan uji smoke yang belum tersedia; lengkapi bukti eksekusi per sampel | Modul 03 dan lab lainnya | L |
| Sedang | Cocokkan tiga alert usang dengan grafik dependensi cabang default sebelum melakukan pengabaian yang dapat dibenarkan | Administrator keamanan repositori | S |
| Sedang | Konfirmasikan pengaturan keamanan dan tambahkan cakupan pembaruan versi dengan tinjauan pemelihara | Administrator repositori | M |
| Rendah | Perbaiki tautan lokal yang dipastikan rusak dan verifikasi pengganti untuk kandidat 404 eksternal | Modul 02 sampai 12 dan navigasi root | M |
| Rendah | Buat ulang terjemahan setelah perubahan sumber bahasa Inggris yang disetujui digabungkan | Pemilik otomasi terjemahan | S |

## Keputusan manusia

- Tetapkan penanggung jawab untuk kelompok alert yang belum terselesaikan dan sampel yang eksekusinya belum
  lengkap; peran pemilik dalam laporan ini bukan penugasan kepada orang tertentu.
- Putuskan apakah pelajaran lama akan dipertahankan atau migrasi SDK yang tervalidasi sepenuhnya akan didanai.
- Pulihkan akses ke artefak berpembaruan keamanan yang tidak tersedia, atau pilih pengganti yang didukung
  setelah tinjauan kompatibilitas. Jangan melewati pemeriksaan sertifikat.
- Putuskan pengabaian alert hanya setelah memeriksa bukti penerapan yang dibatasi
  ; tidak ada pengabaian yang dilakukan di sini.
- Jika ada kandidat rahasia yang asli, rotasikan rahasia tersebut dan putuskan apakah riwayat perlu
  ditulis ulang. Tidak ada rotasi kredensial atau operasi riwayat yang merusak yang dicoba.
- Minta administrator memverifikasi pengaturan pemindai yang tidak dapat diakses dan memutuskan apakah
  pelaporan privat yang dinonaktifkan memang disengaja berdasarkan kebijakan MSRC.
- Sediakan lingkungan pengujian cloud/dan basis data yang disetujui beserta kredensial melalui
  saluran aman untuk validasi langsung yang tersisa.

## Bukti dan kesimpulan

Sesi audit menyimpan ekspor alert sebelum dan/sesudah yang diberi stempel waktu, kesalahan API,
metadata rilis resmi, inventaris dan JSON pin, log perintah npm,
`pip-audit` keluaran, hasil pemeriksaan permintaan stdio yang persis, hasil tautan, dan
laporan Gitleaks yang telah disamarkan. Dokumen pendamping terbatas merujuk artefak ini
tanpa melakukan commit kredensial atau catatan keamanan mentah yang terautentikasi.

**Sesuai dengan spesifikasi MCP terbaru: sebagian. Semua sampel berfungsi:
belum dapat dipastikan. Keamanan: belum dapat dipastikan.** Kondisi dasar sudah diperbarui dan
masalah spesifik pada materi pengajaran dan kalkulator telah diperbaiki, tetapi delapan
server yang diamati masih menggunakan protokol lama dan cakupan eksekusi/keamanan yang substansial
belum diverifikasi. Kueri langsung terakhir masih menunjukkan **185 alert Dependabot terbuka:
21 kritis, 45 tinggi, 97 sedang, dan 22 rendah**. Tiga PR yang baru dibuat memindahkan 149 instans alert awal
ke luar rentang yang dilaporkan secara lokal; tiga alert langsung lainnya
sudah bersih di main yang diaudit, dan 33 masih terdampak atau belum ditangani
secara lokal. Jumlah hasil pemindaian rahasia tidak diketahui, bukan nol.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan layanan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Meskipun kami berupaya untuk mencapai akurasi, harap diketahui bahwa terjemahan otomatis mungkin mengandung kesalahan atau ketidakakuratan. Dokumen asli dalam bahasa aslinya harus dianggap sebagai sumber yang sah. Untuk informasi penting, disarankan menggunakan terjemahan profesional oleh manusia. Kami tidak bertanggung jawab atas kesalahpahaman atau penafsiran yang keliru yang timbul dari penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->