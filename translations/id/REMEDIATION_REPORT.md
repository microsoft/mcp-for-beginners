<!-- markdownlint-configure-file { "MD013": { "tables": false } } -->

# Laporan remediasi kurikulum MCP

## Kesimpulan dan cakupan

**Status diperbarui pada 3 Desember 2026, berdasarkan `main` pada
`5fea3b7f8d0919dd089a52c916daa0c89d44602c`.** PR migrasi yang dijelaskan di bawah
(#1277 hingga #1302) dan PR perjalanan pemula (#1318 hingga #1332) telah
digabungkan ke `main`; tidak ada PR lain yang terbuka saat status ini diperiksa. Contoh pihak pertama menargetkan MCP
menargetkan `2026-07-28`, dengan bukti eksekusi luring native untuk
cakupan di bawah. Ini **bukan izin keamanan atau sertifikasi untuk setiap
SDK, deployment, integrasi eksternal, atau cuplikan dokumentasi**.

Audit asli dimulai dari `216c2875c2d0a25e51d9d7e7b8b3ad262d34559b`.
Revisi validasi sumber gabungan adalah
`a76d99d1aab0efa8b4cfeb7089c8808d2970fd81`. Bukti per modul di bawah
dicatat berdasarkan revisi sebelum penggabungan tersebut dan bersifat **historis**; bukti yang
dihosting saat ini tersedia di [CI, cakupan pembaruan, dan
reproduksi](#ci-update-coverage-and-reproduction). Laporan ini menggantikan
klaim status migrasi dalam [audit historis bertanggal](AUDIT_REPORT.md); laporan ini
tidak mengubah hasil asli audit tersebut.

Modul **00 hingga 12** tercakup. Hasil yang dibuat otomatis `translations/` dan
`translated_images/` tidak diedit maupun dihitung sebagai program pihak pertama.
Ekspor keamanan terautentikasi mentah, daftar peringatan lengkap, bukti keamanan sumber,
dan log perintah terperinci tetap berada dalam artefak sesi terbatas, bukan di
repositori publik ini.

## Baseline resmi

Rilis resmi/Sumber spesifikasi diperiksa pada 2–3 Desember 2026. Riwayat rilis spesifikasi
lengkap tidak memuat revisi stabil yang lebih baru atau
RC yang lebih baru. Versi lama `2026-07-28-RC` bukan revisi final.

| Komponen                            | Target yang diamati                                          | Bukti resmi                                                                          |
| ------------------------------------ | -------------------------------------------------------- | ------------------------------------------------------------------------------------------ |
| MCP                                  | `2026-07-28`, final                                      | [Spesifikasi][spec], [rilis][spec-release], [changelog][spec-changelog]                |
| SDK Python                           | `mcp==2.3.0`                                             | [Rilis][python-release]                                                                  |
| SDK TypeScript                       | Klien modular/server/inti `2.4.0`; adapter Node `2.1.2` | [Rilis][typescript-release]                                                              |
| Paket TypeScript monolitik lama | `@modelcontextprotocol/sdk` rilis `1.32.2`             | [Rilis][legacy-typescript-release]; bukan SDK monolitik `2.4.0`                         |
| SDK# C                               | `ModelContextProtocol` `2.4.0`                           | [Rilis][csharp-release]                                                                  |
| SDK Java / Spring AI                 | `2.2.0` / `2.1.0`                                        | [Java][java-release], [Spring AI][spring-release]                                          |
| SDK Rust                             | `rmcp` `3.12.1`                                          | [Rilis][rust-release]                                                                    |
| Go                                   | Tidak berlaku                                           | Tidak ada sumber Go terlacak atau `go.mod` dalam cakupan                                                  |
| MCP Inspector                        | Rilis sumber resmi `2.17.0`                         | [Rilis][inspector-release]; eksekusi sumber, bukan instalasi artefak npm yang berhasil |
| Keamanan / otorisasi             | Revisi `2026-07-28`                                    | [Panduan keamanan][security-spec], [otorisasi][authorization-spec]                    |

Toolchain yang diuji adalah Node `26.14.0`, CPython `3.13.17`, .NET SDK `10.0.404` /
runtime `10.0.15`, Temurin `25.0.5.1+2`, Maven `3.9.16`, dan Rust `1.100.1`.
Ini adalah **versi yang diuji**, bukan bukti bahwa semua runtime minimum yang dinyatakan
berfungsi. Tool dan lingkungan diisolasi; runtime global, kredensial,
pengaturan keamanan, atau validasi sertifikat tidak diubah.

## Cuplikan historis peringatan keamanan dan penerapan lokal

> **Cuplikan historis, bukan status peringatan saat ini.** Semua yang ada di bagian ini
> dikumpulkan pada 3 Desember 2026, sekitar pukul 02:00 hingga 02:32 UTC, sebelum
> PR migrasi digabungkan. Status peringatan saat ini belum diperiksa ulang untuk
> laporan ini dan tidak dinyatakan di sini. Perubahan yang digabungkan tidak membuktikan bahwa peringatan GitHub mana pun
> telah ditutup. Pengelola yang berwenang harus memeriksa tab Security
> dan menjalankan ulang kueri berpaginasi (lihat [pekerjaan operator
> yang tersisa](#documentation-and-remaining-operator-work)).

Pengumpulan API berpaginasi final pada **3 Desember 2026, sekitar pukul 02:00
UTC**, awalnya mengembalikan ID catatan yang sama, yaitu **185 ID catatan** seperti
pengumpulan awal. Semua halaman telah dikumpulkan. Yang penting, endpoint yang dikueri dengan
`state=open` menyertakan **satu catatan yang sudah ditandai diperbaiki pada 23 Oktober**. Kueri independen
yang diulang mengonfirmasi perbedaan ini. Penghitungan berdasarkan status catatan aktual menghasilkan
jumlah **184 peringatan terbuka**, bukan 185. Ekspor historis disimpan
tanpa menghapus diam-diam catatan yang telah diperbaiki. Kueri final pada **pukul 02:32 UTC**
mengembalikan **182 catatan terbuka ditambah catatan yang sudah diperbaiki tersebut**. Pembacaan API individual secara langsung
mengonfirmasi bahwa dua catatan kritis lainnya yang sudah usang sejak baseline menjadi diperbaiki
pada pukul 02:28 UTC. Penutupan apa pun tidak dikaitkan dengan PR migrasi, yang saat itu masih
belum digabungkan.

| Keparahan  | Terbuka sebelumnya | Terbuka terakhir | Baru berada di luar rentang asli secara lokal | Diperbaiki selama audit, sudah usang sejak baseline | Masih dalam rentang asli secara lokal |
| --------- | -----------: | ---------: | -----------------------------------: | --------------------------------: | ------------------------------: |
| Kritis  |           21 |         19 |                                   19 |                                 2 |                               0 |
| Tinggi      |           45 |         45 |                                   45 |                                 0 |                               0 |
| Sedang    |           96 |         96 |                                   96 |                                 0 |                               0 |
| Rendah       |           22 |         22 |                                   22 |                                 0 |                               0 |
| **Total** |      **184** |    **182** |                              **182** |                             **2** |                           **0** |

Ini adalah **jumlah instans peringatan**, bukan advisori unik atau jalur eksploitasi yang terbukti
Rekonsiliasi membandingkan rentang yang diberikan untuk setiap advisori dengan lockfile integrasi
asli dan yang telah dikomit:

- **75** instans memiliki paket yang berada di luar rentang aslinya.
- **98** instans memiliki paket yang tidak ada dalam pohon dependensi yang dibuat ulang.
- **9** instans terkait manifes dependensi usang yang dibundel dan telah dihapus.
- **2 catatan yang awalnya terbuka** sudah bersih sejak baseline dan
  ditandai diperbaiki oleh GitHub selama pengambilan cuplikan.
- **1 catatan tambahan yang diperbaiki** juga sudah bersih sejak baseline.

Tidak adanya hasil bukanlah hasil pengujian: bukti program pengganti dicatat
secara terpisah. Perbandingan rentang lokal bukan pemindaian ulang semua advisori, pengabaian peringatan,
atau penutupan oleh GitHub. Jumlah banner push sesuai dengan status terbuka aktual,
bukan jumlah baris hasil yang belum difilter.

| Sumber atau pengaturan                  | Hasil yang diamati ((cuplikan))                   | Tindakan yang tersisa                                                                          |
| ---------------------------------- | -------------------------------------------- | ----------------------------------------------------------------------------------------- |
| Dependabot terbuka / diabaikan        | `182` / `0`; satu catatan tambahan yang sudah diperbaiki ikut dikembalikan | Jalankan ulang kueri berpaginasi dan periksa status setelah PR digabungkan                  |
| Peringatan pemindaian kode terbuka          | `0`                                          | Jangan simpulkan konfigurasi pemindai lengkap dari daftar kosong                            |
| Advisori repositori              | `0`                                          | Bukan bukti bahwa tidak ada cacat yang belum diungkapkan                                               |
| Peringatan pemindaian rahasia             | **BELUM DIVERIFIKASI**, HTTP `404`                   | Administrator harus membedakan akses yang tidak tersedia dari pemindaian yang dinonaktifkan                  |
| PR terbuka yang dibuat Dependabot       | `0`                                          | PR remediasi disiapkan secara manual, bukan PR bot                                   |
| Konfigurasi penyiapan default CodeQL | **BELUM DIVERIFIKASI**, HTTP `403`                   | Administrator harus memeriksa pengaturan yang berlaku                                             |
| Pembaruan keamanan / pengaturan peringatan | **BELUM DIVERIFIKASI**, HTTP `404`                   | Tidak ada pengaturan yang diubah                                                                  |
| Pelaporan privat                  | API mengembalikan `enabled: false`                | Ikuti [SECURITY.md](SECURITY.md) dan MSRC; jangan aktifkan alternatif tanpa persetujuan |

Daftar **Register Peringatan 185 baris** privat menyimpan semua 182 catatan yang terbuka pada
cuplikan beserta tiga catatan yang sudah diperbaiki dan usang sejak baseline. Isinya mencakup sumber/ID,
GHSA/CVE, CVSS, paket/ekosistem, manifes dan baris baseline, sampel, rentang terdampak
, versi pertama yang telah diperbaiki, hubungan dependensi, status PR bot, usia UTC,
versi/baseline dan saat ini, status GitHub, grup perbaikan, serta disposisi. Data API
yang hilang secara eksplisit ditandai **BELUM DIVERIFIKASI**. Tiga entri yang sudah usang sejak baseline tidak
dikreditkan pada perubahan ini dan tidak diabaikan. Tidak ada penutupan langsung yang dikreditkan pada
pekerjaan ini.

### Grup remediasi dependensi

Semua delapan PR di bawah digabungkan ke `main` pada 3 Desember 2026.

| Cakupan                     | Instans rentang asli yang baru ditangani | PR keamanan     | Migrasi saat ini |
| ------------------------- | ---------------------------------: | --------------- | ----------------- |
| Modul 02                 |                                 14 | [#1278][pr1278] | [#1284][pr1284]   |
| Modul 03, termasuk Rust |                                156 | [#1279][pr1279] | [#1289][pr1289]   |
| Modul 04                 |                                  3 | [#1282][pr1282] | [#1301][pr1301]   |
| Modul 10                 |                                  9 | [#1277][pr1277] | [#1290][pr1290]   |

Migrasi lengkap Modul 04 (#1301) menggantikan pembaruan dependensi lama yang minimal
tersebut (#1282); keduanya telah digabungkan. Jumlah instans adalah rekonsiliasi rentang asli
yang dicatat dalam cuplikan di atas dan bukan jumlah peringatan saat ini.

## Pelacak migrasi dan eksekusi native

Semua PR dalam tabel ini digabungkan ke `main` (pada 3 Desember 2026). Bukti lokal
dicatat pada sumber masing-masing PR sebelum penggabungan, bukan pada `main`; proses
yang dijalankan di host pada `main` dijelaskan di bagian [CI, cakupan pembaruan, dan
reproduksi](#ci-update-coverage-and-reproduction). **LULUS** berarti pemeriksaan yang disebutkan
lulus secara lokal pada sumber yang dicatat. Mock provider menguji integrasi SDK
tanpa membuktikan akses provider langsung. Suite bersama dan pemeriksaan Inspector
native/yang tumpang tindih tidak boleh dijumlahkan sebagai hitungan aplikasi independen
.

| Modul | Tindakan dan bukti                                                                                                                                                                                                                   | PR yang digabungkan       | Batasan eksplisit                                                                                                             |
| ------ | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | --------------- | ----------------------------------------------------------------------------------------------------------------------------- |
| 00     | Memperbaiki host/klien/peran model, penemuan, MRTR, federasi, dan klaim kontrol data; empat referensi lokal dan pemeriksaan Markdown lint terbatas lulus                                                                                           | [#1293][pr1293] | Tiga diagram ditinjau sumbernya, tidak dirender                                                                                  |
| 01     | Mengganti API empat bahasa usang yang direkayasa; C/kompilasi Java, Python#/pemuatan JS/pemeriksaan sintaks lulus; 36 pertukaran wire nyata dengan batasan; pemeriksaan skema JSON final/Contoh inline diuji secara terpisah; kesesuaian penuh dengan upstream tidak disertifikasi                                                                                | [#1302][pr1302] | Pelajaran keamanan OAuth terkini dan contoh protected dengan SDK resmi; instalasi npm bersih                                                    |
| 02     | OAuth saat ini/pelajaran keamanan dan contoh SDK resmi yang dilindungi; instalasi npm bersih/build, 21 pengujian, daftar Inspector protected terpisah/dua panggilan                                                                                      | [#1284][pr1284] | Browser/provider/CIMD/integrasi cloud dan penyegaran advisori final belum diverifikasi                                          |
| 03     | Semua 14 root npm dipulihkan; 13 build ditambah sintaks JS, enam suite terfokus dan 14 pemeriksaan protokol terpusat; tujuh build .NET/uji smoke bersama; enam root Java/19 pengujian; enam grup native Rust; 46 pemeriksaan Python                              | [#1289][pr1289] | Terjadi satu timeout startup child Python; pengulangan lengkap tanpa perubahan lulus; model langsung/identitas/editor/deployment belum diverifikasi |
| 04     | JS/empat pengujian protokol nyata TS; Python/lima pengujian paginasi dan kedua klien terdokumentasi; uji smoke HTTP mandiri .NET dan yang dikelola Aspire; tiga pengujian Java dan verifikasi bersih; delapan operasi Inspector                                | [#1301][pr1301] | Data penyelesaian disimulasikan secara eksplisit; deployment cloud dan penyegaran audit npm final belum diverifikasi                              |
| 05     | Mengganti backchannel lama dengan alur eksplisit saat ini, panggilan milik provider, dan contoh yang dapat dieksekusi; 31 pemeriksaan Python, empat pengujian Java, pemeriksaan notebook luring, dan lima operasi Inspector                                      | [#1285][pr1285] | Azure langsung/Foundry/search/broker/kualitas dan pemindaian NVD belum diverifikasi                                                             |
| 06     | Mengganti API kontribusi pustaka standar yang direkayasa/dengan server CSV nyata yang dibatasi; enam pengujian, klien terdokumentasi, serta panggilan daftar dan filter Inspector lulus/lulus                                                                                   | [#1296][pr1296] | Akses URL/dan file; penerbitan serta platform lain belum diverifikasi                                                                 |
| 07     | Mengganti API yang tidak didukung/statistik/klaim kepatuhan dengan tiga skenario sintetis yang didasarkan pada sumber; sembilan pengujian, daftar klien dan Inspector/pemanggilan decimal-loss lulus                                                                  | [#1298][pr1298] | Tidak ada validitas klinis atau EHR langsung/keuangan/klaim penyedia; dukungan revisi server eksternal belum diverifikasi                          |
| 08     | Mengganti pseudocode yang tidak lengkap dengan alur kerja pencarian dokumen dan klien terkini; tujuh pengujian baru, enam pengujian SQLite-sidecar yang dipertahankan dan daftar Inspector/pemanggilan pencarian lulus                                                               | [#1297][pr1297] | Sidecar adalah helper Python biasa, bukan endpoint MCP                                                                     |
| 09     | Menghapus penghalang Chainlit/Semantic Kernel `mcp<2` ; stdio lokal terkini/HTTP default dan CLI rencana studi yang dibatasi; 11 pemeriksaan unittest, kompilasi, dan perintah yang didokumentasikan lulus                                                           | [#1286][pr1286] | Endpoint Learn publik menolak discovery modern; interoperabilitas lama eksplisit yang opsional bersifat terpisah                        |
| 10     | Menyatukan lab SDK terkini dan menghapus direktori Inspector usang yang dibundel; 17 pengujian dalam lingkungan pip dengan hash terkunci dan uv yang dibekukan; listener nyata, Chromium, Git sementara, dan peluncuran editor yang direkam; bukti CLI dan GUI Inspector yang sebenarnya | [#1290][pr1290] | Inferensi langsung, Toolkit terautentikasi/UI Copilot, clone eksternal, dan GUI editor yang sebenarnya belum diverifikasi                             |
| 11     | Menambahkan satu database kanonis/aplikasi RAG untuk 13 pelajaran; 39 pengujian lulus, satu pengujian database langsung dilewati; regresi discovery aktual dan pemeriksaan tool Inspector                                                                                 | [#1283][pr1283] | PostgreSQL langsung/RLS, identitas, embedding, deployment, dan beban belum diverifikasi                                                     |
| 12     | Memperbaiki penyiapan tooling dan kompatibilitas/batas keamanan; tujuan lokal dan eksternal lulus; pemeriksaan kalkulator yang ada dan pemeriksaan modern mentah lulus                                                                                   | [#1288][pr1288] | UI aplikasi saat ini/OAuth/langkah cloud tidak dijalankan                                                                                 |

Inventaris terkini yang aksesnya dibatasi melengkapi 77 root kandidat awal
dengan suite bersama dan contoh pengganti yang baru ditambahkan. Inventaris ini mencatat
dependensi yang dideklarasikan secara terpisah dari runtime yang diuji dan
perilaku wire yang diamati. Pelajaran dokumenter, root agregat, notebook, helper, klien, dan
bundel peluncuran yang dihapus tidak dilaporkan sebagai server yang berjalan secara mandiri.
Deklarasi SDK dan lockfile terkini dipertahankan agar dapat direproduksi berdasarkan
bukti native yang dicatat, bukan sebagai jaminan kompatibilitas permanen.
Batasan lama pada default Module 09 `mcp<2` telah dihapus. Tidak ada deklarasi yang dipertahankan
yang menghalangi perbaikan untuk rentang alert awal; kesimpulan itu tidak menggantikan
pemindaian advisory baru yang terhalang. Inventaris keputusan pin privat
membedakan deklarasi SDK yang sebenarnya dari hasil pencarian luas pada nama proyek atau
properti.

## Perubahan protokol dan panduan keamanan

| Persyaratan             | Diimplementasikan atau diuji                                                                                                             | Batasan                                                                                                       |
| ----------------------- | ------------------------------------------------------------------------------------------------------------------------------------ | ----------------------------------------------------------------------------------------------------------- |
| Inti tanpa status          | Discovery nyata; `_meta`permintaan, identitas server, hasil lengkap; tidak ada handshake lama/header sesi pada jalur modern yang diuji        | Bukan suite kesesuaian SDK upstream yang menyeluruh                                                            |
| Transport               | Klien stdio native dan Streamable HTTP/server; perutean HTTP modern/pemeriksaan hasil                                                  | Kebijakan proxy produksi, browser, deployment, dan origin memerlukan validasi khusus lingkungan              |
| MRTR                    | Resolusi input aktual yang dimiliki klien/integrasi penyedia, respons bertipe, dan status terlindungi dalam sampel yang relevan                 | Integritas tidak sama dengan konsumsi sekali pakai atau idempotensi efek; pemutaran ulang terotorisasi yang identik dapat mengulangi efek |
| Bukti discovery      | Klien Python secara eksplisit mengirim discovery, memvalidasi `DiscoverResult`, lalu mengadopsinya                                                   | Mode paksa `discover()` saja dapat mengembalikan data cache sintetis dan bukan bukti wire                       |
| Perilaku hasil/cache   | Pemeriksaan mentah mencakup `resultType`, field cache, identitas server, daftar deterministik, dan input yang tidak valid/tidak ada dalam suite yang disebutkan       | Normalisasi Inspector bukan bukti untuk setiap field mentah                                                 |
| Paginasi              | Katalog 12 resource yang tidak dapat diubah, halaman berisi empat item, validasi cursor, entri yang dapat dibaca, serta kesalahan cursor kedaluwarsa/tidak valid                  | Tidak ada klaim tentang semantik snapshot produksi dengan banyak penulis                                                      |
| Fitur yang tidak digunakan lagi     | Perbedaan Sampling/Roots/Logging, pengganti terkini, langganan opsional/pelabelan progress dan ekstensi Tasks                | Tidak ada klaim bahwa setiap ekstensi opsional telah di-deploy atau diuji                                            |
| OAuth dan otorisasi | Tanggung jawab resource server versus klien/penyedia, pemeriksaan audience/issuer/scope, tanpa token passthrough, panduan CIMD/PKCE/SSRF | Integrasi issuer interaktif dan kontrol multi-tenant produksi belum diverifikasi                              |
| Kepercayaan dan efek samping  | Otorisasi yang terikat pada pemanggil, input yang dibatasi, hak akses minimum, konten tool yang tidak tepercaya, dan panduan rekonsiliasi                      | Tidak ada klaim umum bahwa handle, anotasi, atau filter konten menegakkan otorisasi                         |

Pencarian pola usang pada sumber yang dilacak menghasilkan **19** kecocokan, yang diklasifikasikan alih-alih
dihapus begitu saja: empat pemanggilan stdio-builder C# yang valid, enam asersi bahwa
header sesi tidak ada, satu asersi metode sampling MRTR yang tertanam, satu inisialisasi
generator kunci RSA, dan tujuh penggunaan/pengujian kelas SDK `ClientSession`
. Hal-hal ini tidak membuktikan perilaku wire lama. Perbandingan historis,
mode kompatibilitas eksternal yang eksplisit, alias CLI, dan penjelasan fitur
yang tidak digunakan lagi tetap diberi label secara sengaja.

Peninjauan statis independen yang terfokus terhadap batas kepercayaan produksi yang berubah
melaporkan **tidak ada kerentanan sumber baru dengan tingkat keyakinan tinggi dalam
cakupan yang ditinjau**. Itu bukan penilaian keamanan menyeluruh atas baseline, runtime, dependensi, deployment, atau penilaian formal.
Bukti yang aksesnya dibatasi mencatat keterbatasan kasus khusus SDK; tidak ada
temuan sensitif yang diterbitkan sebagai advisory publik.

## Bukti pemindai dan kesenjangan

| Pemeriksaan                           | Bukti terkini                                                                                                              | Kualifikasi                                                                                                |
| ------------------------------- | ----------------------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------ |
| Rentang alert GitHub awal    | Seluruh 185 ID awal direkonsiliasi pada snapshot 3 Desember: 182 terbuka dan tiga diperbaiki tetapi masih tercatat dalam baseline lama; 182 baru dinyatakan bersih secara lokal       | Bersifat historis, bukan status alert saat ini; bukan cakupan advisory baru atau penutupan langsung yang dikreditkan kepada pekerjaan ini         |
| Audit npm                      | Beberapa audit dengan cakupan terbatas lulus; beberapa pembaruan akhir mengembalikan HTTP `429`; kegagalan TLS endpoint langsung dicatat            | **BELUM DIVERIFIKASI** jika gagal; grafik khusus keamanan sebelumnya bukan hasil audit migrasi modern             |
| NuGet                           | Dua belas pemindaian proyek melaporkan tidak ada kerentanan yang diketahui dalam pemeriksaan pemilik hasil kompilasi                                           | Bukan bukti keamanan seluruh aplikasi                                                                        |
| Cargo                           | Enam audit native lulus setelah remediasi; peringatan pemeliharaan informasional dipertahankan                                       | Kecocokan advisory dan jumlah instans alert GitHub adalah ukuran yang berbeda                                     |
| Dependency-check Java           | Akses database NVD/API tidak lengkap                                                                                            | **BELUM DIVERIFIKASI**, bukan pemindaian bersih                                                                             |
| Python                          | Bukti audit native sebelumnya dipertahankan; lingkungan baru yang versinya dipatok berhasil dipulihkan dan lulus `pip check`                                  | Konsistensi dependensi bukan pemindaian kerentanan; hasil sebelumnya tidak menyertifikasi setiap lingkungan akhir |
| Build sumber opsional Inspector | Override eksplisit Module 10: audit root, web, dan launcher menghasilkan nol; pembaruan subproyek CLI terpisah gagal `429`/TLS | Rilis sumber, publikasi npm, CLI, GUI, dan audit seluruh direktori adalah klaim yang terpisah                           |
| CodeQL                          | Pemeriksaan PR Module 03 lulus lima analisis bahasa; [`main` yang dijalankan pada `5fea3b7`][main-codeql] lulus keenamnya (menambahkan Actions)   | Eksekusi yang diamati bukan bukti konfigurasi seluruh repositori; pengaturan default setup **BELUM DIVERIFIKASI**       |
| Rahasia                         | Pemindaian working tree akhir yang disunting menemukan satu JWT lab kedaluwarsa yang tidak berubah; tidak ada kredensial aktif yang terkonfirmasi; API tidak dapat diakses         | Bukan pemindaian validitas kredensial aktif atau seluruh riwayat; tidak ada rotasi atau penulisan ulang riwayat                      |

Pemeriksaan CLI Inspector menggunakan commit sumber resmi
`2069a1a4d8c777360621f4c90c04017012bd5fae`. Eksekusi versi `2.17.0` dibuktikan
dari sumber tersebut. Kesetaraan dengan publikasi npm tetap tidak dapat dipastikan.
Module 10 mendokumentasikan override tool opsional yang terbatas dan dapat direproduksi serta
bukti GUI terpisah; hasil tersebut tidak menyertifikasi direktori CLI asli yang digunakan di tempat lain.

## CI, cakupan pembaruan, dan reproduksi

[PR #1281][pr1281] menambahkan validasi native yang difilter berdasarkan path, discovery manifest,
relasi dependensi suite bersama, dan cakupan Dependabot. PR ini telah di-merge ke
`main`.

### Bukti hosted terkini pada `main`

Pada `main` commit `5fea3b7f8d0919dd089a52c916daa0c89d44602c`, yang mencakup semua
PR migrasi dan perjalanan pemula:

- Eksekusi [validasi sampel][main-ci] (event push; [definisi
  workflow](.github/workflows/samples-ci.yml)) **berhasil: 29 dari 29 job
  lulus**. Ini mencakup job seleksi ditambah **28 unit eksekusi native**
  (6 Cargo, 8 Maven, 3 npm, 2 NuGet, dan 9 pip). Tidak ada yang dilewati.
- Eksekusi [CodeQL][main-codeql] lulus di seluruh **enam** job analisis: Rust,
  Actions, Python, JavaScript/TypeScript, Java/Kotlin, dan C#. GitHub melaporkan
  event-nya sebagai `dynamic`; konfigurasi default setup yang berlaku tetap
  **BELUM DIVERIFIKASI** (lihat [tabel pengaturan](#historical-security-alert-snapshot-and-local-applicability)).
- Eksekusi ulang lokal pada commit yang sama lulus **50** pengujian regresi infrastruktur
  (snapshot sebelumnya di bawah mencatat 49). Laporan seleksi lengkap kembali
  menemukan **71** entri ekosistem/direktori yang mencakup **99** file manifest dan lock
  yang dilacak, **28** unit yang dapat dieksekusi, dan **43** anggota yang dicakup
  oleh suite bersama.

PR perjalanan pemula yang muncul kemudian sebagian besar berupa dokumentasi, tetapi empat di antaranya
(#1323, #1325, #1329 dan #1332) juga mengubah notebook, kode, atau pengujian, dan
PR #1332 mengubah registry sampel. Perubahan tersebut terjadi setelah bukti pra-merge
pelacak modul; eksekusi hosted yang berhasil pada `main` mencakup perubahan tersebut.
Eksekusi itu tidak membuktikan akses penyedia langsung, perilaku tool grafis atau
teknologi bantu, privasi file token Windows, maupun setiap contoh
dokumentasi inline.
Module 00, 01, dan 12 tidak memiliki unit eksekusi hosted; buktinya adalah
pemeriksaan lokal dan inline sebelumnya yang dicatat di atas, bukan matriks hosted.

### Bukti historis pra-merge

Pada snapshot sumber terintegrasi sebelumnya (`a76d99d1…`):

- **77** kandidat audit awal tetap memiliki klasifikasi eksplisit.
- **71** entri ekosistem/direktori yang ditemukan mencakup **99** file manifest
  dan lock yang dilacak.
- **28** unit eksekusi native mencakup dirinya sendiri dan **43** anggota
  suite bersama; tidak satu pun dari 71 entri tersebut diabaikan secara diam-diam.
- **49** pengujian regresi infrastruktur lulus, termasuk cakupan Dependabot-YAML
  yang sebenarnya, perutean klien mandiri/paginasi/helper, dan path solution
  yang dilacak.
- Inventaris statis yang dibuat ulang menemukan **72** deklarasi dependensi dan
  mem-parsing **96** file Python. Parsing sintaks bukan eksekusi program.

Jumlah tersebut menggunakan penyebut yang berbeda dan eksplisit. Suite bersama tidak diulang
untuk setiap proyek produksi. Contoh Markdown inline tidak semuanya dieksekusi oleh
workflow; bukti empat bahasa terpisah untuk Module 01 tidak boleh
dinyatakan sebagai cakupan matriks hosted.

Array argumen install/build/test yang tepat untuk setiap unit dipelihara dalam
[registry sampel](../../.github/samples.json) dan dijelaskan dalam
[dokumentasi runner](.github/scripts/README.md). Perintah yang hilang,
exit bukan nol, dan discovery pengujian kosong menyebabkan kegagalan, bukan dianggap sebagai pengujian yang dilewati.

```powershell
python -m unittest discover -s .github/scripts -p "test_*.py" -v
python .github/scripts/samples_ci.py --full --report sample-selection.json
python .github/scripts/samples_ci.py --run 03-GettingStarted/tests/python
```

Perintah di atas membuat laporan seleksi lokal; jangan commit log yang dihasilkan
atau ekspor yang terautentikasi. Kompilasi sintaks Python bukan build paket,
dan selector yang berhasil bukan berarti matriks aplikasi berhasil.

Eksekusi [integrasi pertama][initial-ci] gagal karena path solution Module 04 yang salah
dan manifest Module 08/10 sebelumnya yang hilang. Manifest tersebut disediakan oleh
migrasi masing-masing. Eksekusi kedua mengonfirmasi cacat path solution tersebut. Cacat itu
diperbaiki dalam PR #1281, dengan pengujian regresi yang gagal sebelum perbaikan. Eksekusi
kedua lulus pada 28 job lainnya, termasuk pengganti Module 08/10.
Eksekusi [sumber gabungan yang telah diperbaiki][final-ci] memvalidasi revisi pra-merge
`a76d99d1…`: **BERHASIL, 29 dari 29 job lulus**. Ini mencakup job discovery
dan infrastruktur ditambah seluruh **28 unit eksekusi native**. Tidak ada job yang
tertunda, dibatalkan, gagal, atau dilewati saat hasil akhir dibaca. Kasus
pengujian yang didokumentasikan sebagai dilewati, seperti kasus database langsung, tetap berlaku; job yang berhasil
tidak membuktikan cakupan integrasi langsung atau setiap contoh dokumentasi inline.

### Riwayat integrasi

PR modul disiapkan sebagai stack native dan PR independen, lalu di-merge
ke `main` pada 3 Desember 2026. Urutan peninjauan sebelumnya dipertahankan sebagai
referensi:

- Stack native **1287**: [#1278][pr1278] kemudian [#1284][pr1284].
- Stack native **1299**: [#1279][pr1279], [#1289][pr1289], kemudian [#1301][pr1301];
  Suite .NET Module 04 menggunakan helper Module 03.
- Stack native **1300**: [#1277][pr1277] kemudian [#1290][pr1290].
- PR modul lainnya bersifat independen. Pembaruan dokumen historis root
  ada di [#1280][pr1280]; laporan ini dan infrastruktur CI ada di
  [#1281][pr1281].

Basis stack/urutan/head/pengaman antrean diperiksa sebelum pendaftaran dan
kondisi akhir yang tepat diverifikasi setelahnya. Pendaftaran stack **tidak** dengan sendirinya melakukan merge
PR, mengaktifkan auto-merge, menutup alert, melakukan rebase branch milik orang lain, atau mengubah
pengaturan. Penggabungan berikutnya tercatat dalam riwayat PR.

## Dokumentasi dan pekerjaan operator yang tersisa

Referensi lokal yang dipastikan hilang dan tujuan yang sudah tidak digunakan
telah diperbaiki atau dihapus melalui PR modul pemiliknya. Tautan pengganti telah
diperiksa, bukan ditebak. Tujuan yang dibatasi akses dan/bersyarat tetap
secara eksplisit belum diverifikasi. Bukti lint yang cakupannya terbatas bukan klaim bahwa seluruh repositori bersih: temuan pemformatan yang dipertahankan, terutama baris panjang di Modul 01
bukan klaim bahwa seluruh repositori bersih: temuan pemformatan yang dipertahankan, terutama baris panjang di Modul 01/02/04 dan
beberapa materi tingkat lanjut, diungkapkan dalam PR masing-masing. Pemeriksaan tautan Markdown sebelum penggabungan menyelesaikan
Pemeriksaan tautan Markdown sebelum penggabungan menyelesaikan **818 referensi lokal** di **174
dokumen**. Dari **449 target eksternal**, **441** berhasil diakses; delapan tetap
belum diverifikasi karena respons bersyarat yang ditolak,/waktu tunggu jaringan, atau dua
halaman navigasi sosial GitHub yang mengembalikan HTTP 404 untuk pengguna anonim. Jangkar, HTML mentah, URL saat runtime, dan perilaku UI saat masuk tidak disertifikasi. Pemeriksaan lokal terpisah saja
Pemeriksaan lokal terpisah saja
atas dokumen berbahasa Inggris pada penyegaran ini (di luar `translations/` dan
`translated_images/`) menemukan **1.520 referensi file lokal** di **175 dokumen**
dan tidak ada target yang benar-benar hilang; satu-satunya item yang ditandai adalah positif palsu pada pagar kode
positif palsu pada pagar kode di `03-GettingStarted/10-advanced/README.md`. Metode penghitungan yang digunakan berbeda
dari angka historis di atas, sehingga kedua rangkaian tersebut tidak
sebanding, dan pemeriksaan ulang tautan eksternal tidak dilakukan; tautan tersebut tetap **BELUM TERVERIFIKASI**
untuk keadaan setelah penggabungan.

Setiap sumber Markdown berbahasa Inggris yang diubah harus diterjemahkan ulang setelah ditinjau. Setiap
PR modul dan perjalanan pemula mencantumkan jalur sumber yang tepat; PR final yang dibatasi
final `retranslation-paths.json` menyediakan gabungan untuk PR migrasi. Penyegaran ini
juga mengubah `README.md`, `changelog.md` dan `REMEDIATION_REPORT.md`.
Jangan mengedit terjemahan yang dihasilkan secara manual. Pada `main` commit `5fea3b7`, tidak ada commit yang menyentuh
sejak 2 Desember 2026, sehingga salinan terjemahan tertinggal dari `translations/` perubahan bahasa Inggris yang telah digabungkan. Hanya
yang dilacak di bawah `samples-ci.yml` yang dilacak di bawah
`.github/workflows/`; alur kerja penerjemahan yang `AGENTS.md` merujuk
tidak ada dalam checkout ini. Pengelola harus memastikan proses Co-op Translator yang dipelihara, bukan berasumsi bahwa pembuatan ulang telah dijalankan.
tidak ada dalam checkout ini. Pengelola harus memastikan proses Co-op Translator yang dipelihara, bukan berasumsi bahwa pembuatan ulang telah dijalankan.

Tindakan yang tersisa memerlukan pengelola yang berwenang atau lingkungan yang disetujui:

1. Setelah PR digabungkan, jalankan kembali semua ekspor peringatan yang dipaginasi dan pemindaian advisori asli terbaru
   lalu bandingkan hasilnya dengan cuplikan historis di atas.
   Jangan anggap patch yang sudah digabungkan sebagai peringatan yang telah ditutup. Rekonsiliasikan tiga
   catatan usang pada baseline sebelum melakukan pengabaian apa pun.
2. Pastikan pemindaian rahasia, perlindungan push, pengaturan pembaruan keamanan, dan
   cakupan CodeQL yang efektif. Ikuti MSRC untuk pelaporan sensitif.
3. Selesaikan pemeriksaan langsung untuk penerbit/PKCE/CIMD, basis data/RLS, model, cloud/proxy, UI, dan
   deployment dengan sumber daya dan kredensial yang disetujui. Jangan menganggap mock
   atau fixture loopback sebagai integrasi tersebut.
4. Periksa keterbatasan SDK upstream dan bukti pemindai yang terhalang, serta verifikasi
   rangkaian uji kesesuaian lengkap sebelum mengklaim kesesuaian penuh.
5. Buat ulang terjemahan melalui proses yang dipelihara dan pastikan proses itu
   telah dijalankan, karena perubahan bahasa Inggris yang telah digabungkan belum tercermin.

**Kesimpulannya:** perubahan migrasi dan perjalanan pemula telah digabungkan ke
`main`main `5fea3b7`validasi Sample yang dihosting (29 dari 29 tugas) serta CodeQL
(enam dari enam analisis) berhasil, contoh pengajaran pihak pertama kini memiliki pengganti luring yang berfungsi
dan kekurangan yang tersisa telah dicatat. Status tab Keamanan saat ini
belum diperiksa ulang untuk laporan ini: 182 peringatan terbuka
dalam cuplikan historis mendahului penggabungan dan bukan jumlah terkini.
Sertifikasi deployment, pemindai, dan protokol secara lengkap **belum dipastikan**.

[spec]: https://modelcontextprotocol.io/specification/2026-07-28
[spec-release]:
  https://github.com/modelcontextprotocol/modelcontextprotocol/releases/tag/2026-07-28
[spec-changelog]:
  https://modelcontextprotocol.io/specification/2026-07-28/changelog
[python-release]:
  https://github.com/modelcontextprotocol/python-sdk/releases/tag/v2.3.0
[typescript-release]:
  https://github.com/modelcontextprotocol/typescript-sdk/releases/tag/v2.4.0
[legacy-typescript-release]:
  https://github.com/modelcontextprotocol/typescript-sdk/releases/tag/1.32.2
[csharp-release]:
  https://github.com/modelcontextprotocol/csharp-sdk/releases/tag/v2.4.0
[java-release]:
  https://github.com/modelcontextprotocol/java-sdk/releases/tag/v2.2.0
[spring-release]:
  https://github.com/spring-projects/spring-ai/releases/tag/v2.1.0
[rust-release]:
  https://github.com/modelcontextprotocol/rust-sdk/releases/tag/rmcp-v3.12.1
[inspector-release]:
  https://github.com/modelcontextprotocol/inspector/releases/tag/2.17.0
[security-spec]:
  https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices
[authorization-spec]:
  https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization
[initial-ci]:
  https://github.com/microsoft/mcp-for-beginners/actions/runs/47016674150
[final-ci]:
  https://github.com/microsoft/mcp-for-beginners/actions/runs/47019905957
[main-ci]:
  https://github.com/microsoft/mcp-for-beginners/actions/runs/47148374840
[main-codeql]:
  https://github.com/microsoft/mcp-for-beginners/actions/runs/47148371357
[pr1277]: https://github.com/microsoft/mcp-for-beginners/pull/1277
[pr1278]: https://github.com/microsoft/mcp-for-beginners/pull/1278
[pr1279]: https://github.com/microsoft/mcp-for-beginners/pull/1279
[pr1280]: https://github.com/microsoft/mcp-for-beginners/pull/1280
[pr1281]: https://github.com/microsoft/mcp-for-beginners/pull/1281
[pr1282]: https://github.com/microsoft/mcp-for-beginners/pull/1282
[pr1283]: https://github.com/microsoft/mcp-for-beginners/pull/1283
[pr1284]: https://github.com/microsoft/mcp-for-beginners/pull/1284
[pr1285]: https://github.com/microsoft/mcp-for-beginners/pull/1285
[pr1286]: https://github.com/microsoft/mcp-for-beginners/pull/1286
[pr1288]: https://github.com/microsoft/mcp-for-beginners/pull/1288
[pr1289]: https://github.com/microsoft/mcp-for-beginners/pull/1289
[pr1290]: https://github.com/microsoft/mcp-for-beginners/pull/1290
[pr1293]: https://github.com/microsoft/mcp-for-beginners/pull/1293
[pr1296]: https://github.com/microsoft/mcp-for-beginners/pull/1296
[pr1297]: https://github.com/microsoft/mcp-for-beginners/pull/1297
[pr1298]: https://github.com/microsoft/mcp-for-beginners/pull/1298
[pr1301]: https://github.com/microsoft/mcp-for-beginners/pull/1301
[pr1302]: https://github.com/microsoft/mcp-for-beginners/pull/1302

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan layanan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Meskipun kami berupaya untuk mencapai akurasi, harap diketahui bahwa terjemahan otomatis mungkin mengandung kesalahan atau ketidakakuratan. Dokumen asli dalam bahasa aslinya harus dianggap sebagai sumber yang sah. Untuk informasi penting, disarankan menggunakan terjemahan profesional oleh manusia. Kami tidak bertanggung jawab atas kesalahpahaman atau penafsiran yang keliru yang timbul dari penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->