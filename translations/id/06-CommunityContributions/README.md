# Komunitas dan kontribusi

Pelajaran ini menargetkan [Spesifikasi MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Tingkat:** Menengah. **Perkiraan waktu:** 20–40 menit, tidak termasuk persiapan.
Latihan opsional [praktik langsung CSV](samples/python/README.md) memerlukan waktu
sekitar 45–90 menit, tidak termasuk persiapan.

**Sebelum memulai:** Selesaikan [topik lanjutan Modul 05](../05-AdvancedTopics/README.md),
atau tinjau kembali pelajarannya sesuai kebutuhan. Anda harus tahu cara klien MCP memanggil
alat server dan merasa nyaman membaca fungsi Python dan JSON. Untuk
latihan opsional, Anda juga memerlukan terminal dan Python; README contoh
menyediakan petunjuk penyiapan.

[![Cara berkontribusi pada MCP: alat, dokumentasi, kode, dan lainnya](../../../translated_images/id/07.1179f6de46ff196e.webp)](https://youtu.be/v1pvCYAWpRE)

Pilih gambar untuk menonton pelajaran. Gunakan sumber dengan versi di bawah ini ketika
video menampilkan sintaks SDK atau prosedur kontribusi yang sudah usang.

## Gambaran Umum

Berkontribusi pada Model Context Protocol (MCP) melalui dokumentasi, laporan
masalah, kit pengembangan perangkat lunak (SDK) beserta perbaikannya, dan server yang dikelola secara independen
Pelajaran ini memadukan panduan komunitas dengan alat yang dapat dijalankan untuk
nilai yang dipisahkan koma (CSV), format teks untuk data tabular.

SDK adalah pustaka yang membantu Anda mengimplementasikan protokol. Contoh ini menggunakan
Python SDK `mcp==2.3.0` dan CPython `3.13.17`. Versi paketnya dan
revisi protokol adalah pengenal yang berbeda.

## Tujuan pembelajaran

Di akhir pelajaran ini, Anda akan mampu:

- Temukan komunitas dan saluran kontribusi MCP yang sesuai.
- Bedakan perubahan spesifikasi dari kontribusi SDK dan server.
- Jalankan dan jelajahi tool MCP khusus.
- Siapkan kontribusi terfokus dengan bukti yang dapat direproduksi.
- Jelaskan cara membagikan server tanpa mengada-adakan API paket tingkat protokol.

## Ekosistem komunitas MCP

Pengelola protokol, pengelola SDK, penulis server, penyedia integrasi,
dan pengguna berkontribusi di repositori yang berbeda. Mulailah dengan panduan kontribusi proyek, alih-alih berasumsi bahwa satu proses berlaku untuk semua.
panduan kontribusi proyek, alih-alih berasumsi bahwa satu proses berlaku untuk semua.
Sebuah **masalah** menjelaskan suatu masalah atau usulan; sebuah **permintaan pull (PR)** mengusulkan
perubahan tertentu untuk ditinjau orang lain. Server menyediakan operasi yang disebut
**alat**, dan klien meminta operasi tersebut atas nama host-nya.

### Kanal dan sumber resmi

- [Organisasi GitHub MCP](https://github.com/modelcontextprotocol)
- [Dokumentasi MCP](https://modelcontextprotocol.io/)
- [Spesifikasi MCP](https://modelcontextprotocol.io/specification/2026-07-28/)
- [Saluran komunikasi MCP](https://modelcontextprotocol.io/community/communication)
- [Kelompok kerja dan kelompok minat](https://modelcontextprotocol.io/community/working-interest-groups)
- [Server referensi](https://github.com/modelcontextprotocol/servers)
- [Ikhtisar SDK resmi](https://modelcontextprotocol.io/docs/sdk)
- [Registry MCP](https://modelcontextprotocol.io/registry/about)

### Sumber daya komunitas

Direktori yang dikelola komunitas seperti
[Awesome MCP Servers](https://github.com/wong2/awesome-mcp-servers) dan
[PulseMCP](https://www.pulsemcp.com/) membantu Anda menemukan proyek. Direktori tersebut bukan
bukti bahwa server aman, dipelihara, atau kompatibel dengan host Anda.
Tinjau kode sumbernya, riwayat rilis, izin yang diminta, dan bukti pengujian.
Gunakan halaman komunikasi resmi untuk menemukan kanal diskusi terkini
alih-alih mengandalkan undangan atau tag yang belum diverifikasi.

## Berkontribusi ke MCP

### Pilih kontribusi yang tepat

Sebuah **skema** mendeskripsikan struktur data. Sebuah **uji regresi** mendeteksi sebuah
masalah yang pernah diamati jika masalah itu muncul kembali.

| Kontribusi | Bukti yang disertakan |
| --- | --- |
| Spesifikasi atau skema | Masalah, revisi, diskusi grup, prototipe |
| Perbaikan bug SDK | Rilis yang tepat, langkah reproduksi, pengujian regresi yang gagal |
| Dokumentasi | Koreksi yang didukung sumber, tautan, contoh yang dapat dijalankan |
| Alat atau server baru | Versi, skema, batasan, pengujian, instalasi |
| Dukungan komunitas | Detail reproduksi tanpa data pribadi |

Gunakan panduan kontribusi spesifikasi untuk perubahan protokol, serta
pelacak masalah SDK yang terdampak untuk bug SDK, dan panduan repositori dokumentasi
untuk perbaikan dokumentasi. Server baru dapat berada di repositori tersendiri.

Dokumentasi, triase masalah, pengujian, pendampingan, dan peningkatan aksesibilitas
juga merupakan kontribusi yang berharga. Ikuti kode etik setiap repositori,
lisensi, persyaratan kontribusi, dan kebijakan pengungkapan bantuan AI.

### Proses kontribusi spesifikasi

Panduan [resmi untuk kontribusi](https://github.com/modelcontextprotocol/modelcontextprotocol/blob/main/CONTRIBUTING.md)
mensyaratkan bukti implementasi konkret dan mengarahkan proposal melalui
[Usulan Peningkatan Spesifikasi (SEP) proses](https://modelcontextprotocol.io/community/sep-guidelines).
Bahas proposal dengan kelompok kerja terkait sebelum menyusunnya, dan
dapatkan sponsor sebelum menandai pull request SEP sebagai siap ditinjau.

Pada tanggal pemeriksaan, hanya anggota organisasi `modelcontextprotocol` GitHub
yang dapat mengajukan pull request ke repositori spesifikasi.
Orang yang bukan anggota sebaiknya menggunakan templat issue atau kelompok kerja untuk meminta agar suatu perubahan
dipertimbangkan. Pembatasan ini bukan aturan umum untuk SDK atau
repositori server independen; baca panduan masing-masing.

### Siapkan repositori target

Untuk pekerjaan spesifikasi, ikuti versi terkini dari
[petunjuk penyiapan](https://github.com/modelcontextprotocol/modelcontextprotocol/blob/main/CONTRIBUTING.md#getting-started).
Gunakan `.nvmrc` (versi Node) dan lockfile (versi dependensi), bukan
persyaratan runtime dari SDK yang tidak terkait. Nama skrip di bawah ini telah diperiksa terhadap
[`package.json` pada `a9a4523`](https://github.com/modelcontextprotocol/modelcontextprotocol/blob/a9a45238191648195b4ebff61afe88d9dfdc0a8b/package.json):

| Tugas | Skrip upstream |
| --- | --- |
| Validasi sumber skema TypeScript | `npm run check:schema:ts` |
| Buat ulang artefak skema | `npm run generate:schema` |
| Periksa dokumentasi | `npm run check:docs` |
| Format kode sumber dan dokumentasi | `npm run format` |
| Pratinjau dokumentasi | `npm run serve:docs` |

Latihan CSV lokal tidak menjalankan perintah upstream ini. Beberapa memerlukan
shell yang kompatibel dengan POSIX, seperti Bash; lihat panduan upstream untuk
lingkungan Anda. Jangan mengedit artefak skema yang dihasilkan secara manual.

## Latihan kontribusi: server CSV lokal

Sebuah alat MCP adalah operasi yang diekspos oleh server, bukan subclass dari
“pustaka standar” yang ditentukan oleh protokol. Sampel yang disusun untuk kurikulum ini menggunakan
SDK Python resmi `MCPServer` dan `@mcp.tool()` API.

Buka [sampel yang dapat dijalankan dan petunjuk penyiapan](samples/python/README.md).
Latihan ini opsional: Anda dapat membaca panduan kontribusi dan melanjutkan
ke Modul 07 tanpa menginstal apa pun. Latihan ini berkomunikasi melalui standar
masukan dan keluaran (stdio), kanal lokal antarproses.
Sumber lengkapnya adalah:

- [Server](../../../06-CommunityContributions/samples/python/csv_server.py): merangkum CSV, memfilter baris berdasarkan sebuah
  substring literal, atau mengubah baris menjadi record yang kompatibel dengan JSON.
- [Klien](../../../06-CommunityContributions/samples/python/client.py): meluncurkan server melalui stdio, mengirim
  permintaan penemuan, mencantumkan tool-nya, dan menguji setiap operasi.
- [Pengujian](../../../06-CommunityContributions/samples/python/test_csv_server.py): memverifikasi perilaku CSV, input yang
  terbatas, kegagalan yang terlihat, dan permintaan protokol yang sebenarnya.

Latihan ini hanya menerima teks CSV. Latihan ini tidak mengambil URL, membaca file lokal,
memuat model, atau memerlukan pandas. Input dibatasi hingga 16.384 byte UTF-8
(pengodean karakter), 100 baris data, dan 32 kolom. Latihan ini menolak
header duplikat atau kosong serta lebar baris yang tidak konsisten. Nilai CSV tetap berupa
string: konversi tidak menyimpulkan
tipe numerik, menjalankan rumus, atau mengubah file.

### Berkontribusi dengan perbaikan bug

Anggap sebuah filter CSV keliru memperlakukan nilai pencarian pengguna sebagai ekspresi reguler. Sebuah literal
kemudian akan cocok dengan hampir setiap baris, bukan sebuah `.` titik. Contoh tersebut
menunjukkan perilaku yang dimaksud
[`test_literal_filter`](../../../06-CommunityContributions/samples/python/test_csv_server.py) melalui pemanggilan alat yang nyata. Ini adalah latihan kurikulum, bukan klaim
bahwa SDK resmi memiliki bug tersebut.
bahwa SDK resmi memiliki bug tersebut.

Untuk berkontribusi pada proyek yang sudah ada:

1. Reproduksi perilaku yang dilaporkan menggunakan rilis yang persis sama.
2. Tambahkan pengujian regresi terarah yang gagal sebelum perbaikan.
3. Buat koreksi sekecil mungkin dan jalankan pemeriksaan yang ditetapkan proyek.
4. Jelaskan penyebab, perilaku yang diharapkan, dan hasil yang diamati dalam PR Anda.

### Perluas alat

Pilih satu peningkatan, seperti memilih subset kolom. Tentukan kontrak
input/output, pertahankan batas yang ada, tolak kolom yang tidak dikenal,
dan tambahkan pengujian klien sungguhan sebelum mengubah implementasi. Jangan berikan
pesan sukses untuk operasi yang belum diimplementasikan.

Server sudah mengimplementasikan ringkasan, pemfilteran, dan konversi. Sebuah transformasi
operasi sengaja tidak ditawarkan; menambahkannya merupakan tugas ekstensi,
bukan jalur yang belum selesai dan tersembunyi di balik respons yang berhasil.

### Memahami perilaku protokol saat ini

MCP `2026-07-28` membawa versi, identitas, dan kapabilitas pada setiap permintaan;
MCP tidak menggunakan jabat tangan inisialisasi atau ID sesi MCP. Lihat
[pembuatan versi dan kompatibilitas](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning).

Klien contoh meminta `server/discover` untuk menanyakan kepada server versi protokol
dan kemampuan yang didukungnya. Klien memvalidasi respons dan memilih
revisi target. Klien Python yang versinya dipatok dapat menggunakan hasil penemuan yang dibuat secara lokal
juga, jadi permintaan eksplisit memeriksa server sebenarnya. Lalu
mencantumkan alat dan melakukan panggilan stdio sungguhan.

SDK menghasilkan dan memvalidasi skema input alat (deskripsi tentang
argumen yang diterima) dari tanda tangan fungsi yang diberi anotasi. Validasi aplikasi
tetap menerapkan batas byte UTF-8 dan jumlah baris.
CSV yang tidak valid menghasilkan hasil alat berupa kesalahan, bukan data rekaan atau respons yang berhasil dan
kosong. Pengujian juga memeriksa penolakan terhadap revisi protokol yang tidak didukung.

## Membuat dan membagikan server MCP

### Gunakan SDK resmi

Halaman [ikhtisar SDK](https://modelcontextprotocol.io/docs/sdk) menautkan bahasa
implementasi dan tingkat dukungannya. Untuk bahasa lain, mulailah dengan
contoh dan manifes paketnya yang terbaru, bukan dengan menerjemahkan
nama kelas Python menjadi API yang ditebak.

Contoh yang dapat dijalankan untuk modul ini menggunakan Python. Untuk bahasa lain, ikuti
panduan kontribusi SDK dan verifikasi rilis yang dipilih sebelum menerbitkannya.

### Bagikan kode dan petunjuk instalasi

Bagikan repositori server dengan lisensi, dependensi yang dipatok, dan kode yang dapat dieksekusi
sumber, pengujian, dan README. Dokumentasikan transportasinya, protokol yang didukung
revisi, skema input/skema output, kasus kesalahan, izin, dan batas sumber daya.
Bedakan proses stdio lokal dari layanan jarak jauh.

Jika mendistribusikan paket Python, ikuti
[Panduan Pengemasan Python](https://packaging.python.org/en/latest/tutorials/packaging-projects/).
Gunakan `pyproject.toml` sebagai alur kerja terkini dan uji instalasi artefak yang telah dibangun
dalam lingkungan yang bersih. Jangan berasumsi bahwa mengimpor paket fiktif
`mcp_tools` atau `mcp_server` paket mengimplementasikan SDK MCP. SDK resmi
dependensi yang digunakan di sini adalah `mcp`.

Latihan ini tidak menerbitkan paket, mengirimkan entri registri, atau men-deploy
layanan jarak jauh. Penerbitan memerlukan identitas paket Anda sendiri, kredensial,
dan peninjauan rilis. Jangan pernah menaruh kredensial dalam kode sumber atau log.

### Gunakan Registri MCP yang sudah ada

Sang [Registry MCP resmi](https://modelcontextprotocol.io/registry/about)
sudah menyediakan penemuan metadata server. Registry ini mengarah ke paket atau server
jarak jauh; ini bukan host paket atau registry untuk panggilan tool individual.
Saat ini didokumentasikan sebagai pratinjau, jadi periksa skema terkini dan
[panduan publikasi](https://modelcontextprotocol.io/registry/quickstart)
sebelum mengirimkan metadata.

Untuk proyek komunitas, pertimbangkan untuk menyempurnakan dokumentasi atau membangun sebuah
direktori hanya-baca berdasarkan API yang didokumentasikan. Jangan menganggap demo CRUD dalam memori
sebagai registri produksi. Publikasi dan penghapusan memerlukan verifikasi identitas
otorisasi, penyimpanan persisten, kontrol penyalahgunaan, dan seorang
penanggung jawab operasional. Daftar registri tidak menggantikan tinjauan server.

### Lab: menemukan bukan berarti memercayai

[Menemukan bukan berarti memercayai](discover-vs-trust/README.md) (45–60 menit,
ditambah satu materi pilihan opsional berdurasi 15 menit) membandingkan entri Registry, sebuah Server
Card, `server/discover`, dan `tools/list`. Anda memvalidasi sebuah lokal `server.json`
terhadap skema yang dikunci dan metadata paketnya, kunci definisi alat sehingga sebuah
deskripsi yang berubah memerlukan persetujuan baru, dan pisahkan penemuan dari
izin. Perbandingan [perbandingan ekstensi](discover-vs-trust/extensions-comparison.md)
memberi label Skills, Server Cards, dan Events sesuai tahap siklus hidup yang dipublikasikan.
Tidak ada apa pun yang dipublikasikan ke registry nyata.

## Praktik terbaik dalam kolaborasi dan berbagi

Jaga agar pull request tetap terfokus dan tanggapi tinjauan dengan konstruktif. Sebuah tinjauan yang bermanfaat
memeriksa:

- **Kejelasan:** dapatkah kontributor lain memasang dan memahami sampel ini?
- **Ketepatan:** apakah pengujian mencakup perilaku protokol yang sebenarnya dan jalur kegagalan?
- **Kompatibilitas:** apakah revisi SDK, runtime, dan protokol dicantumkan dengan jelas?
- **Izin:** apakah akses data, panggilan eksternal, dan efek samping dijelaskan dengan jelas?
- **Kelengkapan:** apakah dependensi, keterbatasan, dan perintah telah didokumentasikan?

Laporkan masalah keamanan secara privat melalui keamanan proyek target
kebijakan. Jangan cantumkan detail yang belum diungkapkan, token, data CSV pribadi, atau informasi sensitif
dalam log reproduksi di issue atau PR publik.

## Poin-poin utama

- Pilih repositori yang tepat dan ikuti proses kontribusinya saat ini.
- Gunakan API SDK resmi dan identifikasi contoh kurikulum secara jujur.
- Uji operasi yang berhasil dan kegagalan melalui transportasi yang sebenarnya.
- Bagikan bukti yang dapat direproduksi, bukan klaim bahwa contoh yang belum dijalankan berfungsi.
- Pisahkan distribusi paket, penemuan server, dan pemanggilan alat.

## Periksa pemahaman Anda

1. Server mengembalikan baris yang salah untuk filter literal. Di mana Anda akan melaporkan
   masalah tersebut, dan bukti apa yang akan membantu pemelihara mereproduksinya?
2. Mengapa daftar registry bukan bukti bahwa server aman dijalankan?
3. Mengapa sampel secara eksplisit meminta `server/discover`?

<details>
<summary>Jawaban yang disarankan</summary>

1. Gunakan pelacak masalah server tersebut dan sertakan versi server, satu contoh kecil yang tidak sensitif
   berupa input, hasil yang diharapkan, hasil aktual, dan langkah-langkah reproduksi.
2. Entri listing menjelaskan sebuah server; entri tersebut tidak secara mandiri memvalidasi kode server,
   izin, pemeliharaan, atau kompatibilitas.
3. Permintaan ini memeriksa versi dan kapabilitas yang diiklankan oleh server sebenarnya,
   alih-alih mengandalkan hasil penemuan yang dibuat secara lokal oleh klien.

</details>

Untuk berlatih, jalankan [latihan CSV opsional](samples/python/README.md), lalu
coba peningkatan di [Perluas alat](#extend-the-tool). Jika Anda membagikan sebuah
perubahan, ikuti kebijakan kontribusi proyek tujuan.

## Sumber daya tambahan

- [Python SDK `v2.3.0` sumber](https://github.com/modelcontextprotocol/python-sdk/tree/v2.3.0)
- [Panduan kontribusi Python SDK](https://github.com/modelcontextprotocol/python-sdk/blob/main/CONTRIBUTING.md)
- [Proyek komunitas MCP](https://github.com/topics/model-context-protocol)

## Apa selanjutnya

Sebelumnya: [Topik lanjutan](../05-AdvancedTopics/README.md) |
Latihan opsional: [Contoh CSV lokal](samples/python/README.md) |
Berikutnya: [Pelajaran dari adopsi awal](../07-LessonsfromEarlyAdoption/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan layanan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Meskipun kami berupaya untuk mencapai akurasi, harap diketahui bahwa terjemahan otomatis mungkin mengandung kesalahan atau ketidakakuratan. Dokumen asli dalam bahasa aslinya harus dianggap sebagai sumber yang sah. Untuk informasi penting, disarankan menggunakan terjemahan profesional oleh manusia. Kami tidak bertanggung jawab atas kesalahpahaman atau penafsiran yang keliru yang timbul dari penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->