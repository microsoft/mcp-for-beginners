# Strategi deployment

Pelajaran ini menargetkan [spesifikasi MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Gunakan CPython **3.13.17**, **mcp 2.3.0**, dan Inspector opsional **2.18.0**.
Tahap ini mengemas [aplikasi lokal bersama](../solution/README.md), lalu
menetapkan latihan penerimaan deployment jarak jauh yang terpisah.
Sediakan waktu 45–90 menit, di luar penyiapan dan penyediaan sumber daya. Baca
[pengujian](../08-Testing/README.md) terlebih dahulu. Pembuatan image opsional memerlukan
Docker; akses database sungguhan memerlukan lab 04. Deployment jarak jauh adalah
latihan desain yang memerlukan implementasi tambahan dan sumber daya Azure yang disetujui.

## Tujuan pembelajaran

- Kemas server dengan build kontainer multi-tahap.
- Rencanakan deployment Azure Container Apps dengan jaringan yang aman.
- Konfigurasikan ketersediaan dan pemulihan PostgreSQL.
- Rancang pipeline deployment dan gerbang promosi.
- Lakukan penskalaan berdasarkan batas sumber daya yang terukur.
- Pantau deployment dan praktikkan rollback.

## Kemas aplikasi stdio

Baca [Dockerfile](../../../../11-MCPServerHandsOnLabs/solution/Dockerfile) dan
[.dockerignore](../../../../11-MCPServerHandsOnLabs/solution/.dockerignore). Build ini menggunakan CPython 3.13.17,
memasang dependensi langsung yang versinya dikunci dalam lingkungan virtual tahap build,
dan hanya menyalin kode sumber runtime ke image final non-root. Build ini mengecualikan `.env`,
berkas pengujian, cache, dan lingkungan virtual lokal.

Dari `solution`, pada mesin tempat Anda memilih untuk memasang Docker:

```powershell
docker build --tag zava-mcp:lab .
docker run --rm --interactive --env DATABASE_URL --env ALLOWED_STORES zava-mcp:lab
```

Perintah kedua adalah proses stdio yang menunggu klien MCP. Proses ini tidak
membuka port atau membuat layanan HTTP. Minta host yang kompatibel menjalankannya
`docker run --rm --interactive` dengan penerusan lingkungan, atau kirimkan permintaan kepadanya
melalui klien pengujian. Jangan gunakan pseudo-TTY, karena dapat merusak pembingkaian stdio.

Rute database harus dapat dijangkau **dari kontainer**; kontainer
`localhost` bukan listener PostgreSQL milik host. Gunakan koneksi privat yang disetujui
dan konfigurasi TLS yang tepat. Jangan mengekspos database bersama pada
semua antarmuka hanya agar contoh ini dapat tersambung.

Sales/skema/alat kesehatan tidak memerlukan kredensial penyedia. Pencarian kontainer
juga memerlukan kredensial Entra noninteraktif yang disetujui atau
identitas terkelola pada host yang sesuai. Login Azure CLI di sisi host milik pengembang
tidak otomatis tersedia dalam image. Jangan pernah menyematkan kredensial ke dalam layer.

Bangun, jalankan, dan pindai kontainer di lingkungan Anda. Dockerfile yang valid secara sintaksis
bukan bukti bahwa image dasar, wheel biner, atau jaringan kontainer
berfungsi di semua platform.

## Rancang deployment Container Apps jarak jauh

Azure Container Apps mengharapkan beban kerja listener/ingress; proses stdio
bukan server jaringan. Jangan deploy image ini di balik ingress publik lalu
menyebutnya endpoint MCP yang berfungsi. **Ingress** adalah rute yang dilalui permintaan jaringan untuk
memasuki layanan; sebuah **listener** menerima permintaan tersebut pada sebuah port.

Untuk latihan ekstensi jarak jauh, pertama-tama implementasikan dan uji
[batas otorisasi HTTP](../02-Security/README.md#design-a-remote-http-authorization-boundary).
Gunakan aplikasi Streamable HTTP stateless terkini dari SDK resmi dengan identitas
yang cakupannya per permintaan. Biarkan metadata otorisasi tetap publik sebagaimana diwajibkan, lindungi rute alat,
dan validasi Host/Origin pada lapisan yang sesuai. Jangan gunakan afinitas koneksi, cookie sesi,
atau tenant global instans untuk membawa otoritas.

Dengan alat Azure yang disetujui dan templat infrastruktur yang telah ditinjau:

1. Pilih langganan/grup sumber daya, wilayah, jaringan privat,
   registri, dan anggaran yang dituju. Tinjau perubahan yang diusulkan sebelum membuat sumber daya.
1. Bangun/dan pindai image untuk ekstensi HTTP yang terautentikasi; catat digest image yang tidak berubah,
   resolusi dependensi, revisi sumber, dan bukti protokol.
1. Sediakan PostgreSQL Flexible Server dengan konektivitas privat dan TLS,
   aktifkan versi ekstensi pgvector yang disetujui, dan pisahkan identitas untuk penyediaan,
   ingesti, dan runtime hanya-baca.
1. Konfigurasikan identitas terkelola untuk akses ke Azure OpenAI dan referensi rahasia untuk
   kredensial lain yang masih diperlukan. Jangan simpan string koneksi dalam kontrol sumber.
1. Konfigurasikan listener Container Apps/port target, kebijakan ingress eksplisit,
   batas waktu permintaan, batas sumber daya, dan metadata server otorisasi.
1. Deploy ke lingkungan staging terbatas dan jalankan pengujian protokol, token,
   Origin/Host, isolasi tenant, pembatalan, serta kegagalan dependensi.
1. Lakukan promosi hanya setelah pemeriksaan tersebut lulus; simpan konfigurasi/image sebelumnya
   untuk rollback. Hapus sumber daya latihan yang tidak digunakan melalui proses yang disetujui.

Ini adalah tugas yang dipandu operator, bukan perintah penyediaan yang dijalankan atau
templat infrastruktur siap produksi. Pengujian lab default tidak membuat sumber daya Azure atau
deployment yang menimbulkan biaya.

## Batasi penskalaan dan ketersediaan

Hitung total potensi koneksi sebagai **jumlah replika dikalikan batas maksimum pool**,
dengan menyisakan ruang untuk administrasi, migrasi, dan ingesti. Lakukan penskalaan berdasarkan
pekerjaan serentak yang terukur, waktu tunggu pool, latensi, dan kuota penyedia, bukan
hanya jumlah CPU. Hindari lonjakan percobaan ulang setelah pembatasan laju penyedia atau failover database.

Aktifkan ketersediaan tinggi PostgreSQL yang diwajibkan organisasi (HA),
pemulihan ke titik waktu tertentu,
jendela pemeliharaan, dan retensi cadangan. Uji pemulihan dan failover pada
tingkat layanan yang sebenarnya; ketersediaan HA bukan jaminan kebenaran
aplikasi. Transaksi aplikasi hanya-baca tetap memerlukan kebijakan percobaan ulang dan
pembatalan yang aman.

## Tentukan pipeline deployment

Gunakan CI untuk memasang/dan menguji aplikasi, mengurai konfigurasi/SQL, membangun dan memindai
image, serta menerbitkan artefak yang tidak berubah. Tempatkan deployment dalam tahap terlindungi
dengan persetujuan lingkungan yang eksplisit, identitas terbatas cakupannya, dan kriteria rollback.
Jangan berikan rahasia yang dilindungi kepada tugas yang menjalankan kode tak tepercaya.

Setelah deployment, pantau tingkat kesalahan alat, latensi p95, waktu tunggu pool database,
pembatasan laju penyedia, dan penolakan isolasi penyimpanan. Verifikasi kembali revisi protokol
pada ingress yang sebenarnya; pengujian SDK lokal tidak membuktikan perilaku gateway.

## Latihan

Buat catatan penerimaan untuk deployment staging: revisi sumber, digest image,
pengaturan layanan, penerbit autentikasi/audiens/cakupan, peran database, replika
dan batas koneksi, pengujian negatif yang dijalankan, bukti pemulihan, serta pemilik
rollback. Jangan menyebut deployment siap produksi sampai pemeriksaan yang diwajibkan
selesai dilakukan.

Uji pemahaman Anda: image yang disediakan menggunakan stdio dan tidak memiliki
listener HTTP. Ingress publik saja tidak dapat mengubahnya menjadi server MCP terautentikasi.

## Opsional: jalankan panggilan yang sama pada dua replika nyata

[Jalankan panggilan yang sama pada dua replika nyata](two-replicas/README.md) (45–60 menit)
menjalankan dua proses server terpisah di balik proksi round-robin dengan satu
penyimpanan bersama. Anda mendaur ulang satu replika di tengah urutan, mencoba ulang dengan aman menggunakan
kunci operasi, mengikuti satu jejak W3C di kedua replika, dan mengubah jumlah terukur
menjadi masukan biaya. Templat Azure Container Apps bersifat opsional dan
dibatasi anggaran; pemeriksaan penilaian dijalankan secara lokal.

## Yang telah Anda pelajari

Pengemasan, penyajian jaringan, autentikasi, dan operasi cloud adalah tugas yang
berbeda. [Sebelumnya: integrasi VS Code](../09-VS-Code/README.md) |
[Berikutnya: pemantauan](../11-Monitoring/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan layanan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Meskipun kami berupaya untuk mencapai akurasi, harap diketahui bahwa terjemahan otomatis mungkin mengandung kesalahan atau ketidakakuratan. Dokumen asli dalam bahasa aslinya harus dianggap sebagai sumber yang sah. Untuk informasi penting, disarankan menggunakan terjemahan profesional oleh manusia. Kami tidak bertanggung jawab atas kesalahpahaman atau penafsiran yang keliru yang timbul dari penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->