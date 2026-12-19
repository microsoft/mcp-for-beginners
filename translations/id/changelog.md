# Catatan perubahan: Kurikulum MCP untuk Pemula

Dokumen ini berfungsi sebagai catatan semua perubahan signifikan yang dibuat pada Model Context Protocol (MCP) kurikulum untuk Pemula. Perubahan didokumentasikan dalam urutan kronologis terbalik (perubahan terbaru terlebih dahulu).

## 10 Desember 2026

### Memperbarui tooling, contoh model, dan dependensi

- Menambahkan latihan opsional [pencarian kode lokal](./03-GettingStarted/02-client/solution/python/code-lookup/README.md)
  dengan menggunakan repositori sekali pakai serta klien dan server stdio Python. Latihan ini
  menjelaskan izin proses, cache lokal, dan paparan data model.
- Memperbarui panduan Inspector saat ini dan perintah yang dapat dijalankan ke versi yang telah ditambal
  [Inspector 2.18.0](./03-GettingStarted/13-mcp-inspector/README.md).
  Rilis 2.17.0 sebelumnya terdampak oleh
  [advisori upstream](https://github.com/modelcontextprotocol/inspector/security/advisories/GHSA-2mr9-588x-f57x).
  Catatan validasi historis tetap menggunakan versi yang diuji.
- Mengganti contoh model yang sudah usang dalam konfigurasi Foundry Toolbox
  dan [pelajaran pembuatan langsung](./05-AdvancedTopics/mcp-sampling/README.md)
  dengan `gpt-5.6-sol`. Contoh pembuatan menggunakan reasoning effort Responses API
  alih-alih temperature dan menjelaskan batas token keluaran.
- Memperbarui dependensi OpenAI, httpx2, dan Azure Identity pada contoh yang terdampak.
  Modul 10 kini memeriksa konsistensi lockfile dan memvalidasi instalasi `uv` serta
  yang hash-nya diperiksa `pip` dalam CI.
- Mengunci versi `httpx2` Modul 11 ke `2.17.1`, yang kompatibel dengan runtime
  Python 3.13 yang didokumentasikan, dan menambahkan `aiohttp`, yang diperlukan oleh Azure Identity asinkron.
- Memperbaiki tautan pada [C# pelajaran klien](./03-GettingStarted/02-client/README.md)
  ke contoh prompt dan resource resmi.

## 5 Desember 2026

### Menangani temuan kesiapan publik

- Memperbarui `cross-spawn` override yang tidak dapat diubah ke rilis upstream 7.1.1
  commit dan memperbarui lockfile npm yang terdampak untuk
  [GHSA-w3gc-668g-rf8f](https://github.com/advisories/GHSA-w3gc-668g-rf8f).
  Ini menggantikan mitigasi 7.1.0 sebelumnya untuk advisori yang baru diterbitkan;
  catatan migrasi bertanggal tetap tidak berubah.
- Menghapus properti bagasi yang tidak disetujui sebelum meneruskan permintaan penyedia,
  serta menolak beberapa metode autentikasi klien pada kedua endpoint token lokal. Kasus regresi Python dan TypeScript mencakup perbaikan tersebut.
  Kasus regresi Python dan TypeScript mencakup perbaikan tersebut.
- Memperbarui templat pelaporan keamanan Microsoft dan mengabaikan varian lingkungan
  lokal, keluaran build bertingkat, serta cache pytest, sambil tetap mempertahankan
  templat lingkungan.
- Menghapus tiga file MCP Apps hasil generasi dari kontrol sumber. Petunjuk
  sampel kini membangun bundel UI sebelum startup; build bersih dan
  pengujian resource berbasis SDK menghasilkan kembali keluaran yang diperlukan.
- Memperbaiki ringkasan konformansi terkini, memperbarui bukti CI sampel di README
  ke 37/37 run cabang utama terbaru, dan mengganti dua tujuan badge Watch
  dan Star yang rusak. Hasil audit bertanggal sebelumnya tetap tidak berubah.

### Selesaikan gerbang konformansi/klien-server

- Menambahkan driver SDK Python yang hanya menggunakan loopback untuk seluruh 32 skenario klien upstream wajib, tanpa baseline kegagalan, serta mempertahankan catatan wire per skenario.
  Menambahkan klien negatif yang harus gagal pada pemeriksaan metadata yang persis tidak ada.
- Pengujian runner menolak bukti yang hilang, kelulusan tak terduga, dan kegagalan yang tidak terkait.
  Memperbaiki gateway Python kanonis agar melakukan buffering balasan subscription dan menambahkan metadata identitas replika.
- Empat pemeriksaan kini lulus, menurunkan baseline dari
  34 menjadi 30; celah yang tersisa dinyatakan secara eksplisit, bukan klaim konformansi bersih.
  Perbaikan Origin loopback berikutnya menurunkan baseline menjadi 29 pemeriksaan,
- masing-masing diberi label
  . Fixture referensi terpisah `not implemented in lesson scope`lulus 37
  37 skenario server wajib tanpa baseline; hasilnya/tidak menyatakan bahwa sampel pelajaran basket telah tersertifikasi.
  Memperbarui
- dokumentasi gerbang [, serta menguji](./.github/conformance/README.md)pelajaran, matriks kapabilitas, dan laporan implementasi. Ini menggantikan klaim gerbang server saja yang sebelumnya; hasil historis tetap ada di riwayat Git.
  pelajaran, matriks kapabilitas, dan laporan implementasi. Ini menggantikan klaim gerbang server saja yang sebelumnya; hasil historis tetap ada di riwayat Git.
  hasil historis tetap ada di riwayat Git.

### Mempertahankan bukti interoperabilitas jarak jauh bertanggal

- Menambahkan [observasi wire Microsoft Learn](./03-GettingStarted/20-migrate-legacy-peer/remote-observations/README.md):
  probe penemuan bulan Juli yang ditolak serta koneksi legacy terpisah dan eksplisit
  yang menegosiasikan 2025-06-18 dan mencantumkan tools. Tidak ada pemanggilan tool atau kredensial.
- Menambahkan observer yang dapat diaktifkan secara opsional dan lima pengujian offline yang menolak downgrade diam-diam,
  memisahkan kegagalan otorisasi, dan mencegah katalog legacy
  disebut sebagai bukti bulan Juli. CI sampel juga menjalankan ulang pengujian tersebut saat rekaman berubah.
- Memperbarui matriks kapabilitas dan laporan implementasi sambil mempertahankan
  catatan tentang endpoint ter-host Foundry dan observasi 3 Desember.

## 4 Desember 2026

### Menutup celah produksi dalam ringkasan keputusan

- Menambahkan lab praktik, masing-masing dengan fixture lokal dan pengujian negatif:
  - [Durable Tasks](./05-AdvancedTopics/mcp-tasks/README.md): opsional,
    handle tersimpan, `tasks/update` input, maksud pembatalan, dan
    pemanggil lain ditolak.
  - [Kebijakan gateway](./05-AdvancedTopics/mcp-gateway-policy/README.md):
    perutean dan `Mcp-Param-*` header diperiksa terhadap body, peningkatan cakupan,
    dan konteks trace W3C.
  - [Pilihan autentikasi enterprise](./05-AdvancedTopics/mcp-enterprise-auth/README.md):
    delegasi pengguna, kredensial klien, dan pertukaran EMA ID-JAG, dengan
    tiga audiens yang berbeda.
  - [Discover bukan berarti tepercaya](./06-CommunityContributions/discover-vs-trust/README.md):
    validasi `server.json` lokal, ekstensi Beta diberi label berdasarkan tahap, dan pilihan
    Skills yang membandingkan skill tepercaya dengan versi yang diubah.
  - [Migrasikan rekan bulan November](./03-GettingStarted/20-migrate-legacy-peer/README.md):
    trace lama dan baru, kegagalan pada downgrade diam-diam, serta kartu migrasi
    per bahasa. Solusi Python, TypeScript, C#, Rust, dan Java menggerakkan rekan beku yang sama dengan SDK masing-masing, dan setiap solusi membuktikan bahwa kesalahan izin
    tidak pernah memilih revisi yang lebih lama.
    Dua replika nyata
  - [dan](./11-MCPServerHandsOnLabs/10-Deployment/two-replicas/README.md)
    desain tool [Memperluas pelajaran yang sudah ada:](./08-BestPractices/tool-design/README.md).
- 3.18 menambahkan alur persetujuan mode URL.
  - 3.19 menambahkan deduplikasi tingkat aplikasi dan perekam wire.
  - 5.4 kini mengutamakan argumen eksplisit, URI resource, dan otorisasi.
  - 5.6 berganti judul menjadi "Panggil model secara langsung".
  - Kalimat siklus hidup 3.2 dan 3.13 tidak lagi mengklaim adanya permintaan pertama yang universal.
  - Kalimat siklus hidup 3.2 dan 3.13 tidak lagi mengklaim adanya permintaan pertama yang universal.
    Mem-porting pelajaran inti stateless ke Java dan Rust, serta pelajaran multi-round-trip ke Java. Kelima bahasa kini memutar ulang satu transkrip wire bersama dalam
- CI sampel.
  CI sampel.
  Menemukan bahwa
- TypeScript SDK 2.4.0 berhenti memeriksa versi protokol `serveStdio` setelah permintaan modern pertama. Contoh inti stateless TypeScript
  menambahkan pemeriksaan per permintaan berlabel yang mengembalikan
  , dan `-32022`kartu migrasi TypeScript
  [menjelaskan alasannya.](./03-GettingStarted/20-migrate-legacy-peer/cards/typescript.md)
  Memperbarui
- sampel dan pengujian C dari# 2.4.0 ke 2.4.1. `ModelContextProtocol` Menambahkan alur kerja konformansi upstream yang versinya dikunci ke
- . Alur ini menjalankan server pelajaran 3.17
  `@modelcontextprotocol/conformance@0.2.0-alpha.12`terhadap baseline kegagalan yang diketahui dan terekam, mewajibkan server fixture
  lulus setiap skenario wajib, dan mewajibkan server yang sengaja dirusak
  gagal pada pemeriksaan versi.
  Memperbarui
- : cakupan 00–12, matriks SDK bertanggal, dan `AGENTS.md`pembedaan antara hasil Inspector, pemulihan paket, dan konformansi.
  Menambahkan port TypeScript untuk
- lab caching
  [lab kebijakan gateway](./04-PracticalImplementation/caching/typescript/README.md),
  lab [dan kontrak inti dari](./05-AdvancedTopics/mcp-gateway-policy/README.md),
  pilihan autentikasi enterprise
  [Masing-masing dijalankan dalam CI sampel.](./05-AdvancedTopics/mcp-enterprise-auth/solution/typescript/README.md).
  Menambahkan trace yang direkam ke
- streaming waktu nyata [dan](./05-AdvancedTopics/mcp-realtimestreaming/README.md)
  sidecar keandalan ["tanya lagi nanti", "beri tahu saya saat katalog berubah", dan "beri tahu saya bagaimana](./08-BestPractices/reliability-sidecars/README.md):
  permintaan ini berjalan", berdampingan, masing-masing dengan satu trace kegagalan.
  Menambahkan
- matriks kapabilitas [yang menyebutkan bukti, atau alasan BELUM TERVERIFIKASI, untuk setiap sel bahasa.](./03-GettingStarted/20-migrate-legacy-peer/capability-matrix.md)
  Menambahkan lab subscription dan caching

### Menambahkan

- pelajaran 3.19 [dalam](./03-GettingStarted/19-subscriptions/README.md) Python: sebuah
  stream dengan filter resource, filter yang `subscriptions/listen` diakui dan ID subscription, pengusiran cache saat
  server ditutup dengan baik, serta mulai mendengarkan kembali dengan pengambilan ulang karena event yang terlewat `ResourceUpdated`,
  tidak diputar ulang. Delapan pengujian SDK dijalankan di CI, termasuk EOF transport yang mendadak, koneksi baru, rekonsiliasi cache kedaluwarsa, dan pembaruan setelah pemulihan.
  tidak diputar ulang. Delapan pengujian SDK dijalankan di CI, termasuk EOF transport yang mendadak, koneksi baru, rekonsiliasi cache kedaluwarsa, dan pembaruan setelah pemulihan.
  Menambahkan
- lab caching [ke](./04-PracticalImplementation/caching/README.md) modul 4:
  dan `ttlMs` petunjuk, `cacheScope` mode `use`/`refresh`/`bypass` cache
  pengusiran kursor kedaluwarsa, dan penyimpanan bersama yang dipartisi. Partisi cache privat
  mencakup kredensial yang divalidasi dan konteks otorisasi efektif,
  bukan hanya ID pengguna. Regresi mencakup cakupan yang dikurangi, rotasi token,
  perubahan kebijakan, dan perubahan tenant untuk subjek yang sama.
- Memperbaiki log pesan Inspector (contoh yang mengutamakan discovery, bukan
  handshake wajib), serta catatan klien tentang `ping` dan discovery,
  persyaratan pelajaran keamanan `_meta` dan butir penguatan OAuth, serta
  redaksi pemulihan subscription dan tahapan ekstensi dalam panduan 2026-07-28.
  Praktik terbaik kini mencantumkan tipe hasil `task` dari ekstensi Tasks.

### Meneruskan permintaan terpotong melalui gateway baru

- Memperbaiki gateway TypeScript pelajaran 3.17 yang mengembalikan HTTP 500 untuk permintaan terpotong yang valid
  dengan menghapus header transfer-encoding yang masuk sebelum meneruskan
  body yang telah di-buffer. Pengujian lintas replika kini mengirim permintaan terpotong langsung
  melalui gateway setiap bahasa, tanpa perekam pengujian.

### Menambal dependensi yang membuat proses sampel baru

- Mengunci dependensi transitif `cross-spawn` kedua sampel TypeScript baru ke
  commit rilis upstream 7.1.0 yang telah diverifikasi, sesuai dengan sampel yang ada.
  Ini memperbaiki [injeksi perintah file batch Windows](https://github.com/advisories/GHSA-ghv9-86vm-4v8m)
  dan [injeksi argumen Windows](https://github.com/advisories/GHSA-m6qr-m48x-3xhh)
  tanpa mengubah pin MCP SDK.

### Menambahkan sampel elicitation multi-round-trip

- Menambahkan [pelajaran 3.18](./03-GettingStarted/18-multi-round-trip/README.md) dalam
  Python, TypeScript, dan C#: pemilihan gaya yang tidak sensitif dengan keputusan pengguna yang eksplisit,
  status terlindungi, ID percobaan ulang baru, dan gema status yang persis.
- Menambahkan pemeriksaan kapabilitas, penerimaan/penolakan/pembatalan, input malformed, manipulasi, kedaluwarsa,
  pemanggil/pengikatan argumen, dan pemutaran ulang terhadap server dan klien SDK sebenarnya. Pratinjau hanya-baca; perlindungan status bukan penegakan penggunaan satu kali.
  Pratinjau hanya-baca; perlindungan status bukan penegakan penggunaan satu kali.
- Menautkan pelajaran elicitation baru dan konteks eksplisit dari
  [Catatan penggantian Sampling](./03-GettingStarted/14-sampling/README.md).
  Contoh penyedia langsung tetap menjadi pengganti pembuatan yang direkomendasikan.

### Menambahkan sampel stateless modern

- Menambahkan [pelajaran 3.17](./03-GettingStarted/17-stateless-core/README.md) dalam Python,
  TypeScript, dan C#: discovery nyata, metadata permintaan independen, handle basket yang terikat pada pemanggil secara eksplisit, dokumen yang masuk daftar izin, dan dua listener SDK
  di balik gateway round-robin.
  Menambahkan pengujian wire dan klien SDK untuk kelanjutan lintas replika, kepemilikan,
- konsistensi header, kesalahan versi, dan petunjuk cache privat. Contoh ini menggunakan
  identitas pengajaran loopback dan penyimpanan bersama dalam proses, bukan
  autentikasi produksi atau persistensi terdistribusi.
  Menambal dependensi dotenv yang rentan

### Memperbarui solusi klien model Python dan autentikasi terbatas dari

- ke
  `python-dotenv==1.2.1` , rilis pertama yang telah ditambal untuk `1.2.2`CVE-2026-28684
  [Advisori ini membahas penelusuran symlink saat](https://github.com/advisories/GHSA-mf9w-mj56-hr94).
  penulisan ulang; sampel ini `.env` memuat file lingkungan alih-alih memanggil API penulisan yang terdampak.
  Dua peringatan dotenv lainnya merujuk pada manifes pelajaran 3.14 yang dihapus pada
- lapisan penghapusan. GitHub kini melaporkan peringatan 1602
  1603 telah diperbaiki setelah penghapusan/masuk ke cabang default; peringatan tersebut tidak ditutup secara manual.
  Menghapus sampel MCP mandiri yang tidak valid

### Menghapus daftar klien Rust yatim: siklus hidup legacy dan jalur saudara yang tidak ada

- digantikan oleh
  klien Rust modern
  [Menghapus kode Sampling mandiri, tugas produk, dan perbandingan penyedia langsung duplikat dari pelajaran 3.14.](./03-GettingStarted/02-client/solution/rust/README.md).
- Sampling tetap usang bahkan
  di dalam MRTR;
  penggantinya [menautkan ke klien penyedia langsung, pembuatan langsung, dan elicitation terkini.](./03-GettingStarted/14-sampling/README.md)
  menautkan ke klien penyedia langsung, pembuatan langsung, dan elicitation terkini.
- Navigasi dan keanggotaan rangkaian contoh diperbarui. Integritas kelanjutan,
  kedaluwarsa, permintaan/pengikatan pemanggil, dan pemeriksaan pemutaran ulang tetap berada dalam
  fixture pengujian khusus elicitation; payload Sampling yang sudah usang tidak diperlukan.
- Mempertahankan [pelajaran what's-changed](./01-CoreConcepts/mcp-2026-07-28.md),
  pelajaran konteks eksplisit dan generasi langsung Modul 05, serta entri
  historis di bawah ini. Tidak ada versi SDK yang berubah dan tidak ada contoh kurikulum baru yang ditambahkan.
- File terjemahan tidak diedit. Penghapusan persis, tautan pengganti,
  batas validasi, dan sumber regenerasi dicatat dalam
  [catatan migrasi](./working/mcp-2026-07-28-migration.md#removal-ledger).

### Audit migrasi contoh MCP 2026-07-28

Audit terhadap setiap contoh berdasarkan [spesifikasi MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28)
menemukan bahwa repositori sudah menggunakan SDK target, sehingga migrasinya kecil. Inventaris
lengkap dan hasilnya tersedia di
[dokumen kerja/mcp-2026-07-28-migration.md](./working/mcp-2026-07-28-migration.md).

- **Server lab basis data (`11-MCPServerHandsOnLabs/solution`)** tidak lagi memanggil
  helper log protokol SDK yang sudah usang. Alat laporan mencatat jumlah
  baris yang telah disanitasi ke stderr melalui modul Python `logging` karena kemampuan Logging
  sudah usang pada 2026-07-28. Pengujian wire dan teks lab berbahasa Inggris
  diperbarui agar sesuai, dan rangkaian pengujian kini lulus dengan peringatan
  depresiasi diperlakukan sebagai kesalahan.
- **Server stdio TypeScript (`03-GettingStarted/05-stdio-server/solution/typescript`)**
  deskripsi paket kini menyebut spesifikasi 2026-07-28, bukan 2025-11-25.
  Kode tersebut sudah menggunakan `serveStdio` titik masuk modern.
- Tidak ada versi SDK yang berubah; pin yang sudah ada sesuai dengan target saat ini.

## 3 Desember 2026

Entri untuk tanggal ini dicantumkan dari yang terbaru terlebih dahulu.

### Cakupan Foundry Toolbox Microsoft (fase 1–3)

Digabung pada 3 Desember 2026 sebagai tiga PR bertumpuk:
[#1335](https://github.com/microsoft/mcp-for-beginners/pull/1335) (fase 1),
[#1336](https://github.com/microsoft/mcp-for-beginners/pull/1336) (fase 2) dan
[#1337](https://github.com/microsoft/mcp-for-beginners/pull/1337) (fase 3),
masing-masing dibangun di atas fase sebelumnya.

- **Menjelaskan Foundry Toolkit vs Toolbox vs jembatan MCP** dalam pelajaran 3.7 dan
  pelajaran 5.13. Menambahkan entri glosarium yang saling tertaut untuk Foundry Toolkit, Foundry
  Toolbox, dan jembatan MCP, sehingga jumlah
  [glosarium](./00-Introduction/glossary.md) menjadi 45 istilah (#1335).
- **Menambahkan pelajaran opsional 3.16,
  [Apa itu Foundry Toolbox?](./03-GettingStarted/16-foundry-toolbox/README.md)**,
  dengan label *Opsional – memerlukan cloud*. Pelajaran ini mencantumkan alat-alat dalam toolbox menggunakan MCP
  Inspector dan klien Python, menjelaskan bahwa `require_approval=always`
  tidak memblokir pemanggilan di endpoint, serta menyertakan langkah pembersihan. Pengujian
  offline tersedia di `03-GettingStarted/tests/python/test_toolbox.py`; pengujian langsung
  terhadap toolbox sungguhan tidak dilakukan (#1336).
- **Menambahkan pelajaran opsional 5.18,
  [Agen yang dihosting dengan Foundry Toolbox](./05-AdvancedTopics/mcp-foundry-toolbox/README.md)**,
  dengan label *Opsional – memerlukan cloud*, dan hanya menyertakan contoh Python dan .NET. Pemanggil
  meminta persetujuan pengguna sebelum menggunakan alat apa pun yang memerlukannya, dan menolak jika tidak ada
  yang dapat menjawab. Pelajaran ini juga membahas pin versi, pencarian alat dan
  masuk atas nama pengguna, memberi label fitur Pratinjau, serta menyertakan
  langkah pembersihan. Pengujian persetujuan offline dijalankan di CI (pytest untuk Python dan
  runner smoke test .NET); pengujian langsung terhadap toolbox sungguhan tidak dilakukan
  (#1337).
- **Mencantumkan kedua pelajaran sebagai *Opsional – memerlukan cloud*** di README akar,
  panduan belajar, serta daftar pelajaran Modul 03 dan Modul 05. Setiap daftar
  menyatakan bahwa pelajaran memerlukan sumber daya Azure (berbayar). Registri validasi contoh
  (`.github/samples.json`) kini mencakup contoh Python pelajaran 3.16 dan
  proyek .NET pelajaran 5.18, dan Dependabot memeriksa paket NuGet di bawah
  `05-AdvancedTopics`.
- **Validasi cabang Main:** Pada `main` commit `8c13e61`,
  [proses validasi contoh](https://github.com/microsoft/mcp-for-beginners/actions/runs/47199705659)
  meluluskan semua 31 tugas (satu tugas pemilihan dan 30 tugas proyek contoh). Ini
  mencakup pengujian Python Modul 03 yang mencakup pelajaran 3.16, serta tugas
  Python dan .NET untuk pelajaran 5.18. Proses
  [CodeQL](https://github.com/microsoft/mcp-for-beginners/actions/runs/47199704093)
  meluluskan keenam analisis bahasa. Proses validasi contoh untuk dua
  commit penggabungan sebelumnya dibatalkan karena alur kerja membatalkan proses yang sedang berjalan
  ketika push yang lebih baru tiba. Pengujian contoh berjalan secara offline; tidak satu pun menggunakan
  toolbox langsung, sumber daya Azure, atau model yang diterapkan.
- Kompatibilitas Toolbox dengan MCP `2026-07-28` belum diuji dalam
  kursus ini. Isu pelacakan,
  [#1334](https://github.com/microsoft/mcp-for-beginners/issues/1334),
  ditutup dengan catatan bahwa validasi sedang ditindaklanjuti bersama tim Toolbox
  . Tidak ada hasil pengujian kompatibilitas yang dicatat di sini.
- Perubahan sumber berbahasa Inggris perlu diterjemahkan ulang secara otomatis, termasuk
  README pelajaran dan contoh yang baru. Terjemahan hasil generasi dan gambar
  terjemahan tidak diedit.

### Perjalanan belajar pemula dan status terkini

Digabung dalam PR [#1318](https://github.com/microsoft/mcp-for-beginners/pull/1318)
hingga [#1332](https://github.com/microsoft/mcp-for-beginners/pull/1332), satu
PR untuk setiap area. Sebagian besar merupakan perubahan dokumentasi, tetapi empat PR juga
mengubah kode, notebook, atau pengujian (yang tercantum di bawah).

- **Memfokuskan ulang README akar** pada panduan mulai cepat, tujuan pembelajaran, perjalanan belajar lima tahap,
  perkiraan tingkat dan waktu, serta pengetahuan dasar yang diperlukan.
  Materi status pemelihara dipindahkan dari teks pembelajar ke dalam
  catatan perubahan ini dan [laporan remediasi](./REMEDIATION_REPORT.md).
- **Menambahkan glosarium** berisi 42 istilah inti di
  [`00-Introduction/glossary.md`](./00-Introduction/glossary.md) dan memperbarui
  panduan belajar [dengan jalur pembelajaran, termasuk](./study_guide.md) jalur cepat
  00, 01, 03.01, 03.02, 03.13, lalu 02 (beserta perkiraan waktu.) Merevisi seluruh 13 modul
- **untuk pemula, dengan tujuan, (00-12)** prasyarat, dan langkah selanjutnya yang lebih jelas. PR setiap modul mencantumkan sumber berbahasa Inggris
  yang diubah.
  Mengubah kode dan pengujian bersama pelajaran
- **Pemanggilan alat yang disarankan model kini memerlukan persetujuan dalam solusi klien LLM:**
  - untuk kelima bahasa, dan pelajaran MCP Apps memberi label pada kontrolnya
    Solusi simple-auth TypeScript menangani berkas token dalam modul khusus
    (#1332).
  - dan memiliki pengujian token
    Menambahkan pengujian kalkulator Python (#1332).
  - serta
    (`03-GettingStarted/samples/python/test_calculator.py`, #1325) pengujian dokumen lab basis data
    Merevisi dua notebook Modul 05
    (`11-MCPServerHandsOnLabs/solution/tests/test_documents.py`, #1329).
  - dan memperbarui registri validasi contoh (#1323) serta pengujiannya
    Validasi cabang Main (`.github/samples.json`) Pada (#1332).
- **commit:** , proses `main` validasi contoh `5fea3b7`meluluskan semua 29 tugas
  [satu tugas pemilihan dan 28 tugas proyek contoh](https://github.com/microsoft/mcp-for-beginners/actions/runs/47148374840)
  , dan proses (CodeQL)meluluskan keenam analisis bahasa. Jumlah ini hanya mencakup alur kerja tersebut.
  [Jumlah ini bukan bukti bahwa setiap cuplikan pelajaran berjalan, dan tidak mencakup penyedia](https://github.com/microsoft/mcp-for-beginners/actions/runs/47148371357)
  langsung, alat grafis atau teknologi bantu, privasi berkas token Windows,
  ataupun penutupan peringatan keamanan apa pun.
  Perubahan sumber berbahasa Inggris perlu diterjemahkan ulang secara otomatis. Belum ada perubahan terjemahan
  yang digabung sejak 2 Desember, jadi salinan terjemahan mungkin belum mencakup pembaruan ini. Terjemahan hasil generasi dan gambar terjemahan tidak diedit.
- Migrasi MCP 2026-07-28, cakupan CI, dan pembaruan dependensi
  Digabung pada 3 Desember 2026 dalam PR
  hingga

### Memigrasikan pelajaran dan contoh pihak pertama pada modul 00-12

ke MCP
[#1277](https://github.com/microsoft/mcp-for-beginners/pull/1277) : permintaan stateless,
[#1302](https://github.com/microsoft/mcp-for-beginners/pull/1302).

- **, metadata permintaan,** , serta panduan otorisasi dan keamanan yang direvisi. PR
  `2026-07-28`modul: `server/discover`, dan
  `resultType`Mengganti contoh usang atau yang tidak didukung
  API rekaan, kanal samping lama, serta klaim statistik dan kepatuhan yang tidak didukung [#1293](https://github.com/microsoft/mcp-for-beginners/pull/1293) (00),
  [#1302](https://github.com/microsoft/mcp-for-beginners/pull/1302) (01),
  [#1284](https://github.com/microsoft/mcp-for-beginners/pull/1284) (02),
  [#1289](https://github.com/microsoft/mcp-for-beginners/pull/1289) (03),
  [#1301](https://github.com/microsoft/mcp-for-beginners/pull/1301) (04),
  [#1285](https://github.com/microsoft/mcp-for-beginners/pull/1285) (05),
  [#1296](https://github.com/microsoft/mcp-for-beginners/pull/1296) (06),
  [#1298](https://github.com/microsoft/mcp-for-beginners/pull/1298) (07),
  [#1297](https://github.com/microsoft/mcp-for-beginners/pull/1297) (08),
  [#1286](https://github.com/microsoft/mcp-for-beginners/pull/1286) (09),
  [#1290](https://github.com/microsoft/mcp-for-beginners/pull/1290) (10),
  [#1283](https://github.com/microsoft/mcp-for-beginners/pull/1283) (11)dengan contoh terkini yang dapat dijalankan.
  [#1288](https://github.com/microsoft/mcp-for-beginners/pull/1288) (12).
- **Menggabungkan pembaruan dependensi yang cakupannya per modul** (untuk modul 02, 03, 04, dan
  , serta) . Migrasi lengkap Modul 04 di
  1301 menggantikan pembaruan minimal
- **1282.** Menambahkan validasi contoh dan cakupan pembaruan
  10 ([#1278](https://github.com/microsoft/mcp-for-beginners/pull/1278),
  [#1279](https://github.com/microsoft/mcp-for-beginners/pull/1279),
  [#1282](https://github.com/microsoft/mcp-for-beginners/pull/1282)dalam
  [#1277](https://github.com/microsoft/mcp-for-beginners/pull/1277))PR
  : registri contoh, validasi native yang difilter berdasarkan jalur, penemuan manifes, dan #cakupan Dependabot. Laporan ini juga menambahkan #laporan remediasi
- **Perintah yang tidak ditemukan, kode keluar bukan nol, dan penemuan pengujian kosong menyebabkan kegagalan, bukan dilewati.** Menggabungkan pembaruan dokumen historis
  [dalam #1281](https://github.com/microsoft/mcp-for-beginners/pull/1281)PR
  Menggabungkan pembaruan dependensi rutin
  2.1.0 di [contoh autentikasi DCR CIMD](./REMEDIATION_REPORT.md).
  , parent starter Spring Boot 4.2.0
  serta pydantic, httpx, dan python-dotenv
- **1314 hingga** Patch yang digabung tidak membuktikan bahwa peringatan keamanan GitHub telah ditutup.
  [Pemelihara harus mengonfirmasi status peringatan, pemindaian rahasia, dan pengaturan CodeQL #1280](https://github.com/microsoft/mcp-for-beginners/pull/1280).
- **yang berlaku dengan akses resmi ke tab Security. Detail tidak dicantumkan dalam berkas publik ini.:** `@modelcontextprotocol/node` Baseline historis dan navigasi remediasi
  Menandai/laporan audit (#1304)sebagai baseline historis per 2 Desember tanpa mengubah jumlah atau hasil contoh aslinya. (#1313),
  Menautkan (#laporan remediasi #1317).
- untuk perubahan selanjutnya, cakupan verifikasi saat ini, dan penghambat yang masih ada. Dokumen pendamping ini
  digabung dalam
  PR
  Memperjelas tanggung jawab host, klien, server, dan model dalam README akar

### serta panduan belajar. Versi SDK saja tidak membuktikan kesesuaian.

- Mencatat cuplikan paginasi peringatan Dependabot dari awal 3 Desember [yang mengembalikan rekaman, salah satunya sudah diperbaiki](./AUDIT_REPORT.md) sebagai data historis, bukan status peringatan saat ini. Patch yang masih terbuka bukan berarti penutupan telah berlaku; pengaturan pemindaian rahasia
  dan keamanan yang tidak dapat diakses tetap belum terverifikasi.
- 2 Desember 2026 [Audit validasi dan klarifikasi protokol](./REMEDIATION_REPORT.md) Menambahkan
  laporan audit
  bertanggal, dengan baseline dari sumber resmi, inventaris contoh, hasil perintah yang diamati, kesenjangan cakupan, dan
  [pekerjaan tindak lanjut yang diprioritaskan. Ini adalah audit parsial, bukan pengesahan keamanan #1281](https://github.com/microsoft/mcp-for-beginners/pull/1281).
- atau klaim bahwa setiap contoh berfungsi.
  Memperbaiki contoh
- MRTR, mewajibkan kolom hasil dan cache, (185
  penghapusan transport, persyaratan penemuan, dan pemeriksaan penerbit respons otorisasi) . Memperjelas perlindungan integritas dan pengikatan pemanggil untuk status yang dipantulkan.
  Membedakan contoh SDK lama yang sengaja dipertahankan dari ketersediaan SDK saat ini, serta memperbaiki label Tasks dan SSE di panduan belajar.
  Navigasi audit validasi dan klarifikasi protokol

## 2 Desember 2026

### Audit validasi dan klarifikasi protokol

- Menambahkan [laporan audit](./AUDIT_REPORT.md) bertanggal dengan baseline dari sumber resmi, inventaris contoh, hasil perintah yang diamati, kesenjangan cakupan, dan
  pekerjaan tindak lanjut yang diprioritaskan. Ini adalah audit parsial, bukan pengesahan keamanan
  atau klaim bahwa setiap contoh berfungsi.
  Memperbaiki contoh
- MRTR, mewajibkan kolom hasil dan cache, `2026-07-28` penghapusan transport, persyaratan penemuan, dan pemeriksaan penerbit respons otorisasi
  . Memperjelas perlindungan integritas dan pengikatan pemanggil untuk status yang dipantulkan.
  Membedakan contoh SDK lama yang sengaja dipertahankan dari ketersediaan SDK saat ini
- serta memperbaiki label Tasks dan SSE di panduan belajar.
  Membedakan contoh SDK lama yang sengaja dipertahankan dari ketersediaan SDK saat ini dan memperbaiki label Tasks dan SSE di panduan belajar.
- Menyiapkan perbaikan dependensi dan kalkulator yang terpisah untuk tiap modul; status
  verifikasi dan penggabungannya dicatat dalam laporan audit dan, untuk
  migrasi selanjutnya, dalam [laporan remediasi](./REMEDIATION_REPORT.md).
- Juga digabungkan pada 2 Desember: klien Python kini mengikuti
  paginasi katalog alat ([#1270](https://github.com/microsoft/mcp-for-beginners/pull/1270)),
  tautan sumber daya advanced-security yang rusak telah diperbaiki
  ([#1271](https://github.com/microsoft/mcp-for-beginners/pull/1271)), contoh Python
  diselaraskan dengan versi MCP SDK yang didukung
  ([#1272](https://github.com/microsoft/mcp-for-beginners/pull/1272)), dan
  pembaruan dependensi rutin diterapkan (#1257 hingga #1269 dan #1273 hingga
  #1276).
- Perubahan sumber berbahasa Inggris perlu diterjemahkan ulang secara otomatis. Terjemahan yang dihasilkan
  dan gambar terjemahan tidak diedit.

## 9 September 2026

### Penyelarasan dengan Spesifikasi Final MCP 2026-07-28

Memperbarui kurikulum bahasa Inggris dari panduan kandidat rilis dan `2025-11-25`
panduan dasar ke spesifikasi MCP `2026-07-28` final.

- **Diperbarui**: Referensi versi terkini, tautan spesifikasi, panduan permintaan stateless,
  panduan permintaan, `server/discover`header Streamable HTTP, dan siklus hidup ekstensi Tasks di
  38 berkas dokumentasi berbahasa Inggris.
- **Diperbaiki**: Elicitation kini menggunakan `elicitation/create`, Sampling menggunakan
  `sampling/createMessage`, dan `InputRequiredResult.resultType` menggunakan
  `"input_required"`.
- **Diganti**: Pelajaran status percakapan Root Context yang tidak akurat dengan
  pelajaran Roots yang sesuai protokol, mencakup petunjuk sistem berkas informasional,
  alur beberapa putaran saat ini, batas keamanan, dan opsi migrasi.
- **Diperjelas**: Roots, Sampling, Logging, dan Dynamic Client Registration
  sudah tidak digunakan di `2026-07-28`, beserta penggantian yang disarankan dan tanggal paling awal
  penghapusannya didokumentasikan.
- **Diberi label**: Contoh yang masih bergantung pada MCP `2025-11-25`, HTTP+SSE,
  jabat tangan inisialisasi, atau sesi protokol tetap dipertahankan sebagai contoh kompatibilitas
  lama, bukan disajikan sebagai implementasi terkini.
- **Panduan keamanan**: Panduan keamanan mandiri diperbarui agar menggunakan
  otorisasi per permintaan dan penangan status aplikasi yang eksplisit, bukan
  ID sesi protokol yang telah dihapus. Client ID Metadata Documents kini menjadi
  jalur pendaftaran yang diutamakan, sementara DCR didokumentasikan hanya untuk kompatibilitas.
- **Materi pendukung**: Panduan belajar, daftar periksa kontributor,
  studi kasus Publora, dan studi kasus APIM diperbarui. Panduan APIM kini menyarankan
  endpoint Streamable HTTP saat ini, `/mcp` bukan endpoint yang sudah tidak digunakan `/sse`.
- **Tautan kanonis**: URL spesifikasi yang sudah tidak berlaku dan draf dalam Markdown sumber
  berbahasa Inggris diganti dengan tautan `2026-07-28` berversi, sambil mempertahankan tautan
  eksplisit ke versi lama bila contoh masih terpaku pada perkakas lama.
- **Nama berkas stabil**: Panduan spesifikasi final dan dua panduan keamanan diganti namanya untuk menghapus akhiran kandidat rilis dan tahun, lalu
  semua hyperlink bahasa Inggris diperbarui
  ke jalur stabilnya.
- **Contoh otorisasi baru**: Menambahkan server sumber daya
  [MCP TypeScript `2026-07-28` yang telah diuji](./02-Security/samples/cimd-dcr-auth/README.md)
  yang membandingkan Client ID Metadata Documents yang diutamakan dengan fallback Dynamic Client Registration yang sudah tidak digunakan.
  Contoh ini mencakup penemuan RFC 9728, validasi JWKS, cakupan per alat,
  dua belas pengujian, dan panduan penyiapan Auth0.
- **Cakupan terjemahan**: Hanya berkas sumber bahasa Inggris yang diedit;
  terjemahan yang dihasilkan dan gambar terjemahan tetap tidak berubah karena diterjemahkan otomatis.

## 29 Juli 2026

### Pendamping Baru Modul 08: Sidecar Keandalan dan Percobaan Ulang yang Aman

Menambahkan pelajaran pendamping netral vendor untuk alat MCP yang menimbulkan
dampak di dunia nyata, selaras dengan `2026-07-28` spesifikasi final.

- **Baru**: Pelajaran pendamping [sidecar keandalan][reliability-sidecar]
  menggunakan satu cerita tiket dukungan, dua diagram Mermaid, dan alur keputusan percobaan ulang
  untuk menjelaskan kunci operasi stabil, penerimaan duplikat secara atomik,
  rekonsiliasi, bukti, dan batas ekstensi Tasks.
- **Baru**: Latihan injeksi kegagalan menggunakan Python pustaka standar dan SQLite
  memakai penyimpanan operasi dan tiket yang terpisah untuk menunjukkan respons yang hilang
  setelah efek eksternal diterapkan. Enam pengujian deterministik mencakup duplikasi naif,
  pemulihan mulai ulang yang terlindungi, konflik payload, hasil yang di-cache,
  klaim aktif, dan penerimaan duplikat bersamaan.
- **Diperbarui**: Modul 08 kini menautkan ke pelajaran pendamping, mengidentifikasi model
  permintaan `2026-07-28` stateless final, membedakan observabilitas OpenTelemetry
  dari fitur logging MCP yang sudah tidak digunakan, serta membatasi contoh percobaan ulang
  generik hanya untuk operasi baca-saja.
- **Opsional**: Pelajaran ini memetakan konsep portabelnya ke satu implementasi komunitas
  berlabel, tanpa menjadikan layanan yang dihosting atau panggilan jaringan sebagai bagian
  dari latihan.

[reliability-sidecar]: ./08-BestPractices/reliability-sidecars/README.md

## 2 Juli 2026

### Pelajaran Baru: Kandidat Rilis Spesifikasi MCP 2026-07-28

Menambahkan pembahasan kandidat rilis spesifikasi MCP `2026-07-28` yang akan datang (diumumkan pada 21 Mei 2026; rilis final dijadwalkan pada 28 Juli 2026), dirangkum dari [artikel blog pengumuman resmi](https://blog.modelcontextprotocol.io/posts/2026-07-28-release-candidate/). Dasar kurikulum tetap **Spesifikasi MCP 2025-11-25** hingga versi baru dirilis, sehingga materi ini disajikan sebagai panduan untuk masa mendatang, bukan sebagai penulisan ulang pelajaran yang ada.

- **Baru**: [01-CoreConcepts/mcp-2026-07-28.md](./01-CoreConcepts/mcp-2026-07-28.md) — pelajaran lengkap yang membahas inti protokol stateless (penghapusan `initialize` jabat tangan dan `Mcp-Session-Id`), header perutean baru, `Mcp-Method`/`Mcp-Name` metadata caching, W3C Trace Context di `ttlMs`/`cacheScope` , kerangka Extensions formal `_meta`MCP Apps dan ekstensi Tasks baru (, enam SEP penguatan otorisasi, penghentian Roots)Sampling/Logging, serta peralihan ke JSON Schema 2020-12 penuh untuk skema alat./Diperbarui
- **dengan sorotan yang berorientasi ke masa depan dan menautkan ke pelajaran baru:** 01-CoreConcepts
  - [README.md/: catatan versi protokol, bagian Sampling](./01-CoreConcepts/README.md)Roots/Logging/Tasks, dan "What's next"/02-Security
  - [README.md/: sorotan penguatan otorisasi](./02-Security/README.md)03-GettingStarted
  - [06-http-streaming/README.md/: sorotan transport stateless](./03-GettingStarted/06-http-streaming/README.md)03-GettingStarted
  - [14-sampling/README.md/: sorotan penghentian Sampling](./03-GettingStarted/14-sampling/README.md)05-AdvancedTopics
  - [mcp-protocol-features/README.md/: sorotan penghentian Logging dan ekstensi Tasks](./05-AdvancedTopics/mcp-protocol-features/README.md)05-AdvancedTopics
  - [mcp-transport/README.md/: sorotan perutean sesi stateless](./05-AdvancedTopics/mcp-transport/README.md)README.md/: catatan "Looking ahead" di bagian spesifikasi dan entri baru
  - [dalam tabel modul kurikulum](./README.md).md `1.1` : butir berorientasi ke masa depan di bawah ikhtisar Core Concepts dan catatan tambahan bertanggal
  - [study_guide03-GettingStarted](./study_guide.md)11-simple-auth
  - [README.md/: sorotan pada peta/transport sebelum model permintaan stateless](./03-GettingStarted/11-simple-auth/README.md)05-AdvancedTopics `mcp-session-id` README.md
  - [: sorotan ikhtisar modul tentang Root Contexts/penghentian Sampling dan ekstensi Tasks](./05-AdvancedTopics/README.md)05-AdvancedTopics/mcp-security
  - [README.md/: sorotan penguatan otorisasi/24 Juni 2026](./05-AdvancedTopics/mcp-security/README.md)Pelajaran Baru: Menggunakan MCP di aplikasi Copilot

## Bagian Tooling

### Menambahkan bagian tooling.

- [MCP di aplikasi Copilot](./12-tooling/README.md) 16 Juni 2026
- [Penyelarasan Spesifikasi MCP & Validasi Contoh](./12-tooling/01-copilot-app/README.md)

## Memvalidasi kurikulum berdasarkan

### Spesifikasi MCP 2025-11-25

terkini dan SDK resmi terbaru, lalu memperbaiki referensi spesifikasi usang yang tersisa dan mengonfirmasi bahwa contoh inti masih dapat dibangun dan dijalankan. **Koreksi Versi Spesifikasi** Memperbarui konten bahasa Inggris yang masih menyebut revisi spesifikasi lama sebagai standar

#### terkini (2025-06-18 / 2025-03-26 → 2025-11-25)

paling baru *, serta mengarahkan ulang tautan ke jalur spesifikasi/kanonis:* 05-AdvancedTopics `modelcontextprotocol.io` mcp-security
- **README.md/Memperbarui banner "Current Standard", pendahuluan, judul prinsip inti keamanan, judul persyaratan wajib, bagian Microsoft Entra ID, tautan References & Resources, dan pemberitahuan keamanan penutup/8 referensi**: ke 2025-11-25 (05-AdvancedTopics) mcp-transport
- **README.md/Memperbarui tautan spesifikasi Additional Resources dan banner "Current Standard" ke 2025-11-25/05-AdvancedTopics**: mcp-realtimesearch
- **README.md/Mengganti tautan/security-and-trust yang usang dengan halaman praktik terbaik keamanan 2025-11-25 saat ini**: 03-GettingStarted `2025-03-26` 14-sampling
- **README.md/Memperbarui tautan dokumentasi sampling resmi ke 2025-11-25/03-GettingStarted**: 05-stdio-server
- **README.md/Memperbarui referensi kala kini "current MCP specification" dan tautan spesifikasi Additional Resources ke 2025-11-25/catatan historis penghentian SSE tetap dipertahankan demi akurasi**: Validasi Contoh dengan SDK Terkini (TypeScript)

#### 03-GettingStarted

- **01-first-server (solution/typescript/berhasil di-resolve/lulus tanpa kesalahan tipe — API yang ada)**: `npm install` tetap valid `@modelcontextprotocol/sdk@1.29.0`; `tsc --noEmit` Python `McpServer`/`StdioServerTransport` 03-GettingStarted
- **01-first-server (solution/python/Divalidasi dalam lingkungan terisolasi/dengan)**: lulus dan `.venv` mengembalikan dengan benar `mcp[cli]` (1.27.2); `py_compile` serta `FastMCP.list_tools()` alat `add` Memastikan semua versi `subtract` contoh
- ter-resolve dengan baik ke `@modelcontextprotocol/sdk` yang terkini (`>=1.26.0` / `^1.26.0` / `^1.27.0`) tanpa perubahan API yang merusak kompatibilitas `1.29.0` Penyelarasan Pin Dependensi

#### menutup kesenjangan versi (Memperbarui pin SDK yang usang agar setiap contoh menggunakan rilis MCP saat ini, sesuai konvensi di seluruh repositori:)

03-GettingStarted
- **05-stdio-server/solution/typescript/package.json/Menaikkan versi**: dari `@modelcontextprotocol/sdk` dan memperbarui deskripsi paket yang usang menjadi `^1.8.0` → `>=1.26.0` 10-StreamliningAIWorkflows... `"updated for MCP 2025-06-18"` lab3 `"aligned with MCP Specification 2025-11-25"`
- **code/pyproject.toml/serta/weather_mcp/lab4** code **pyproject.toml/Menaikkan pin versi yang spesifik/github_mcp_server/; membuat ulang kedua**: berkas `mcp==1.23.0` → `mcp>=1.26.0`agar lockfile ter-resolve ke `uv.lock` yang terkini (`uv lock`) dan tetap selaras dengan manifest `mcp 1.27.2` Analisis Kesenjangan Kurikulum — Cakupan Fitur Spesifikasi Terbaru

#### Memverifikasi bahwa kurikulum telah mencakup semua primitif yang diperkenalkan

atau diperluas di MCP 2025-11-25, sehingga tidak ada lagi kesenjangan konten:/Sampling
- **Pelajaran 03-GettingStarted**: 14-sampling ditambah 05-AdvancedTopics/mcp-sampling/Elicitation
- **termasuk mode URL (Didokumentasikan di 01-CoreConcepts dan 05-AdvancedTopics)**: mcp-protocol-features/Roots
- **Didokumentasikan di 00-Introduction, 01-CoreConcepts, dan 05-AdvancedTopics**: mcp-root-contexts/Tasks
- **operasi eksperimental yang berjalan lama (Didokumentasikan di 01-CoreConcepts dan 05-AdvancedTopics)**: mcp-protocol-features/Anotasi Alat
- **: Didokumentasikan di 01-CoreConcepts dan 05-AdvancedTopics** (`readOnlyHint` / `destructiveHint`)mcp-protocol-features/Penguatan Keamanan & Remediasi Kerentanan Dependensi

### Melakukan pemeriksaan keamanan menyeluruh pada setiap manifest dependensi dan kode sumber contoh, lalu memulihkan semua advisori npm yang dilaporkan serta satu temuan pada tingkat kode. Setelah remediasi,

laporan menunjukkan `npm audit` 0 kerentanan **di setiap direktori yang diaudit.** Kerentanan Dependensi npm

#### transitif (— Diperbaiki) Mengaudit seluruh 15 berkas yang di-commit. Kerentanan terbatas pada dependensi transitif yang ditarik oleh alat pengembangan MCP Inspector, klien OpenAI, dan MCP SDK; semuanya kini telah diatasi tanpa merusak contoh:

Semua `package-lock.json` berkas
- **10-StreamliningAIWorkflows.../lab4/code/github_mcp_server/inspector** dan **lab3/code/weather_mcp/inspector**: Menaikkan versi `@modelcontextprotocol/inspector` (`0.16.6` / `0.14.1` → `0.22.0`), yang menghapus `ajv`, `brace-expansion`, `diff`, `path-to-regexp` dan `ws` entri npm `overrides` yang dipatch `shell-quote@1.8.4` untuk menghilangkan advisori kritis yang tersisa pada `concurrently`; kedua berkas lock dibuat ulang (kini 0 kerentanan)
- **03-GettingStarted/samples/typescript**: `npm audit fix` dependensi transitif `qs` (sedang) ke rilis yang telah dipatch
- **03-GettingStarted/samples/javascript**: `npm audit fix` dependensi transitif `hono` (sedang) ke rilis yang telah dipatch
- **03-GettingStarted/03-llm-client/solution/typescript**: `npm audit fix` dependensi transitif `form-data` (tinggi) ke rilis yang telah dipatch
- **03-GettingStarted/11-simple-auth/solution/typescript**: Membuat `package-lock.json` yang hilang agar proyek dapat direproduksi dan diaudit (0 kerentanan)

#### Perbaikan Keamanan Tingkat Kode (OWASP A03: Injection)

- **10-StreamliningAIWorkflows.../lab4/code/github_mcp_server/src/server.py**: Menghapus `shell=True` dari `open_in_vscode` alat. Sebelumnya `subprocess.run(["start", "", vscode_path, folder_path], shell=True)` memungkinkan metakarakter shell dalam jalur folder ditafsirkan oleh `cmd.exe` (vektor injeksi perintah). Kini alat tersebut menjalankan `Code.exe` yang telah di-resolve secara langsung dengan folder sebagai argumen — tanpa shell — sehingga setara secara fungsional dan aman

#### Audit Dependensi Python

- Mengaudit semua kumpulan requirements Python menggunakan `pip-audit`. `05-AdvancedTopics` dan `03-GettingStarted/samples/python` melaporkan **tidak ada kerentanan yang diketahui** (rentang versinya `mcp` / `httpx` / `pydantic` / `python-dotenv` mengarah ke rilis terbaru yang telah dipatch)
- **09-CaseStudy/docs-mcp/solution/python/requirements.txt**: `pip-audit` menandai dependensi transitif **`werkzeug` 3.1.1** dengan tiga advisori DoS `safe_join` pada nama perangkat Windows — `CVE-2025-66221`, `CVE-2026-21860`, dan `CVE-2026-27199` (semuanya diperbaiki di 3.1.6). Menambahkan pin keamanan eksplisit `werkzeug>=3.1.6` agar rilis yang telah dipatch digunakan; memverifikasi bahwa batasan versi terselesaikan dengan baik menggunakan `chainlit` / `mcp` / `semantic-kernel` stack

### Pembaruan Merek Produk

Memperbarui seluruh konten kurikulum agar mencerminkan perubahan merek produk Microsoft:

#### Azure AI Foundry → Microsoft Foundry
- **SUPPORT.md**: Memperbarui tautan komunitas Discord
- **AGENTS.md**: Memperbarui referensi server Discord
- **README.md**: Memperbarui referensi ekosistem teknologi
- **study_guide.md**: Memperbarui referensi studi kasus
- **05-AdvancedTopics/README.md**: Memperbarui judul dan deskripsi Modul 5.13
- **05-AdvancedTopics/mcp-integration/README.md**: Memperbarui tajuk bagian dan deskripsi
- **05-AdvancedTopics/mcp-foundry-agent-integration/README.md**: Memperbarui judul modul dan seluruh kontennya
- **05-AdvancedTopics/mcp-security-entra/README.md**: Memperbarui tautan referensi silang
- **07-LessonsfromEarlyAdoption/README.md**: Memperbarui referensi studi kasus
- **07-LessonsfromEarlyAdoption/microsoft-mcp-servers.md**: Memperbarui tajuk, lencana, dan kapabilitas Bagian 9
- **08-BestPractices/README.md**: Memperbarui tautan komunitas Discord
- **09-CaseStudy/docs-mcp/solution/scenario3/README.md**: Memperbarui referensi kanal Discord
- **09-CaseStudy/docs-mcp/solution/python/README.md**: Memperbarui referensi deployment model
- **11-MCPServerHandsOnLabs/00-Introduction/README.md**: Memperbarui tabel AI Services
- **11-MCPServerHandsOnLabs/03-Setup/README.md**: Memperbarui referensi sumber daya

#### AI Toolkit / AITK → Ekstensi Microsoft Foundry Toolkit untuk VS Code
- **README.md**: Memperbarui referensi kurikulum utama
- **10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/README.md**: Memperbarui judul modul, ikhtisar, dan semua tajuk modul
- **10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab1/README.md**: Memperbarui judul, tujuan pembelajaran, petunjuk penyiapan, dan sumber daya
- **10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab2/README.md**: Memperbarui judul, tujuan pembelajaran, tabel host MCP, dan referensi silang
- **10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab3/README.md**: Memperbarui judul, lencana, prasyarat, dan sumber daya
- **10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab3/code/weather_mcp/README.md**: Memperbarui referensi Agent Builder dan tautan masukan
- **10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab4/README.md**: Memperbarui prasyarat dan referensi ekstensi

---

## 11 April 2026

### Pelajaran Baru, Perbaikan Dokumentasi, dan Pembaruan Dependensi

#### Konten Kurikulum Baru Ditambahkan

**Modul 05 - Topik Lanjutan**
- **Pelajaran 5.17: Penalaran Adversarial Multi-Agen dengan MCP** (`05-AdvancedTopics/mcp-adversarial-agents/README.md`): Panduan komprehensif baru yang membahas pola debat adversarial untuk sistem multi-agen
  - Diagram arsitektur Mermaid: dua agen → server MCP bersama → transkrip debat → juri → putusan
  - Server alat MCP bersama (`web_search` + `run_python`) yang diimplementasikan dalam Python dan TypeScript
  - Prompt sistem yang berlawanan (DUKUNG / TOLAK / Juri) dengan persyaratan penggunaan alat yang eksplisit
  - Orkestrator debat dalam Python, TypeScript, dan C# untuk mengelola ronde dan meneruskan argumen
  - Pengkabelan `ClientSession` MCP bagi orkestrator ke pemanggilan alat nyata
  - Tabel kasus penggunaan (deteksi halusinasi, pemodelan ancaman, tinjauan desain API, verifikasi fakta, pemilihan teknologi)
  - Pertimbangan keamanan: eksekusi terisolasi, validasi pemanggilan alat, pembatasan laju, pencatatan audit
  - Latihan terstruktur dengan tiga skenario praktis (tinjauan kode, keputusan arsitektur, moderasi konten)

#### Perbaikan Dokumentasi

**Modul 03 - Memulai**
- **05-stdio-server/README.md**: Memperbaiki contoh server stdio TypeScript yang tidak lengkap — menambahkan instansiasi transport yang hilang (`new StdioServerTransport()`) dan `server.connect(transport)` pemanggilan agar sesuai dengan contoh Python dan .NET di bagian yang sama
- **14-sampling/README.md**: Memperbaiki salah ketik — membetulkan `"Sampling is an davanced features"` → `"Sampling is an advanced feature"`

#### Pembaruan Kurikulum

**README.md Utama**
- Menambahkan entri 5.17 (Penalaran Adversarial Multi-Agen dengan MCP) ke tabel kurikulum dengan tautan langsung ke pelajaran baru

**05-AdvancedTopics/README.md**
- Menambahkan baris Pelajaran 5.17 ke tabel pelajaran

**study_guide.md**
- Menambahkan topik Penalaran Adversarial Multi-Agen ke peta pikiran dan deskripsi prosa Topik Lanjutan

#### Perbaikan Kode dan Keamanan

**Modul 05 - Agen Adversarial (`mcp-adversarial-agents`)**
- **Perbaikan keamanan — injeksi perintah**: Mengganti `execSync` interpolasi shell dengan `execFile` + `promisify` dalam alat TypeScript `run_python` sehingga menghilangkan celah injeksi perintah (Kode yang dikendalikan LLM kini diteruskan sebagai elemen argv literal tanpa melibatkan shell)
- **Pengkabelan loop alat MCP**: Memperbarui orkestrator debat Python agar menggunakan `AsyncAnthropic` client (sebagai pengganti pemanggilan sinkron yang memblokir `Anthropic`), meneruskan `ClientSession` secara langsung ke setiap giliran agen, mengambil definisi alat melalui `session.list_tools()` setiap giliran, dan menjalankan `tool_use` blok melalui `session.call_tool()` dalam satu loop hingga model menghasilkan respons teks final

#### Pembaruan Dependensi

- Menaikkan versi `hono` ke 4.12.12 di beberapa paket (03-GettingStarted, 04-PracticalImplementation, 10-StreamliningAIWorkflows)
- Menaikkan versi `@hono/node-server` dari 1.19.11 ke 1.19.13 dalam paket TypeScript
- Menaikkan versi `cryptography` dari 46.0.5 ke 46.0.7 dalam paket Python (lab 3 dan 4 di 10-StreamliningAIWorkflows)
- Menaikkan versi `lodash` dari 4.17.23 ke 4.18.1 pada inspector 10-StreamliningAIWorkflows

#### Terjemahan

- Menyelaraskan terjemahan untuk lebih dari 48 bahasa dengan perubahan sumber terbaru (pembaruan i18n)

---

## 5 Februari 2026

### Validasi Seluruh Repositori dan Peningkatan Navigasi

#### Konten Kurikulum Baru Ditambahkan

**Modul 03 - Memulai**
- **12-mcp-hosts/README.md**: Panduan komprehensif baru untuk menyiapkan host MCP
  - Contoh konfigurasi Claude Desktop, VS Code, Cursor, Cline, Windsurf
  - Templat konfigurasi JSON untuk semua host utama
  - Tabel perbandingan jenis transport (stdio, SSE/HTTP, WebSocket)
  - Pemecahan masalah koneksi yang umum
  - Praktik terbaik keamanan untuk konfigurasi host

- **13-mcp-inspector/README.md**: Panduan debugging baru untuk MCP Inspector
  - Metode instalasi (npx, npm global, dari sumber)
  - Menghubungkan ke server melalui stdio dan HTTP/SSE
  - Alur kerja untuk menguji alat, sumber daya, dan prompt
  - Integrasi VS Code dengan MCP Inspector
  - Skenario debugging umum beserta solusinya

**Modul 04 - Implementasi Praktis**
- **pagination/README.md**: Panduan implementasi pagination baru
  - Pola pagination berbasis kursor dalam Python, TypeScript, Java
  - Penanganan pagination di sisi klien
  - Strategi desain kursor (opak vs. terstruktur)
  - Rekomendasi pengoptimalan performa

**Modul 05 - Topik Lanjutan**
- **mcp-protocol-features/README.md**: Pembahasan mendalam fitur protokol baru
  - Implementasi notifikasi progres
  - Pola pembatalan permintaan
  - Templat sumber daya dengan pola URI
  - Manajemen siklus hidup server
  - Kontrol tingkat pencatatan
  - Pola penanganan kesalahan dengan kode JSON-RPC

#### Perbaikan Navigasi (Lebih dari 24 berkas diperbarui)

**README Modul Utama**
 Kini menautkan ke pelajaran pertama DAN modul berikutnya

**Subberkas 02-Security**
- Kelima dokumen keamanan tambahan kini memiliki navigasi "Berikutnya":

**Berkas 09-CaseStudy**
- Semua berkas studi kasus kini memiliki navigasi berurutan:

**Lab 10-StreamliningAI**
Menambahkan bagian Berikutnya ke ikhtisar Modul 10 dan Modul 11

#### Perbaikan Kode dan Konten

**Pembaruan SDK dan Dependensi**
Memperbaiki versi openai yang kosong menjadi `^4.95.0`
Memperbarui SDK dari `^1.8.0` menjadi `>=1.26.0`
Memperbarui pin versi mcp menjadi `>=1.26.0`

**Perbaikan Kode**
Memperbaiki model yang tidak valid `gpt-4o-mini` menjadi `gpt-4.1-mini`

**Perbaikan Konten**
Memperbaiki tautan yang rusak `READMEmd` → `README.md`, memperbaiki tajuk kurikulum `Module 1-3` → `Module 0-3`, memperbaiki jalur yang peka huruf besar-kecil
Menghapus konten Studi Kasus 5 duplikat yang rusak

**Peningkatan Panduan Pemula**
Menambahkan pengantar, tujuan pembelajaran, dan prasyarat yang sesuai bagi pemula

#### Pembaruan Kurikulum

**README.md Utama**
- Menambahkan entri 3.12 (Host MCP), 3.13 (MCP Inspector), 4.1 (Pagination), 5.16 (Fitur Protokol) ke tabel kurikulum

**README Modul**
Menambahkan pelajaran 12 dan 13 ke daftar pelajaran
Menambahkan bagian Panduan Praktis dengan tautan pagination
Menambahkan pelajaran 5.15 (Transport Khusus) dan 5.16 (Fitur Protokol)

**study_guide.md**
- Memperbarui peta pikiran dengan semua topik baru: Penyiapan Host MCP, MCP Inspector, Strategi Pagination, Pembahasan Mendalam Fitur Protokol

## 28 Januari 2026

### Tinjauan Kepatuhan Spesifikasi MCP 2025-11-25

#### Penyempurnaan Konsep Inti (01-CoreConcepts/)
- **Primitif Klien Baru - Roots**: Menambahkan dokumentasi komprehensif tentang primitif klien Roots, yang memungkinkan server memahami batas sistem berkas dan izin akses
- **Anotasi Alat**: Menambahkan dokumentasi tentang anotasi perilaku alat (`readOnlyHint`, `destructiveHint`) untuk membantu pengambilan keputusan eksekusi alat
- **Pemanggilan Alat dalam Sampling**: Memperbarui dokumentasi Sampling agar mencakup `tools` dan `toolChoice` parameter untuk pemanggilan alat yang diarahkan model selama permintaan sampling
- **Elicitasi Mode URL**: Menambahkan dokumentasi tentang elisitasi berbasis URL untuk interaksi web eksternal yang dimulai server
- **Tugas (Eksperimental)**: Menambahkan bagian baru yang mendokumentasikan fitur Tugas eksperimental untuk wrapper eksekusi yang tahan lama dan pengambilan hasil yang ditangguhkan
- **Dukungan Ikon**: Mencatat bahwa alat, sumber daya, templat sumber daya, dan prompt kini dapat menyertakan ikon sebagai metadata tambahan

#### Pembaruan Dokumentasi
- **README.md**: Menambahkan referensi versi Spesifikasi MCP 2025-11-25 dan penjelasan tentang pemberian versi berdasarkan tanggal
- **study_guide.md**: Memperbarui peta kurikulum untuk menyertakan Tugas dan Anotasi Alat di bagian Konsep Inti; memperbarui stempel waktu dokumen

#### Verifikasi Kepatuhan terhadap Spesifikasi
- **Versi Protokol**: Memverifikasi bahwa semua referensi dokumentasi mengarah ke Spesifikasi MCP 2025-11-25 saat ini
- **Keselarasan Arsitektur**: Mengonfirmasi arsitektur dua lapis (Lapisan Data + Lapisan Transport) akurasi dokumentasi
- **Dokumentasi Primitif**: Memvalidasi primitif server (Sumber Daya, Prompt, Alat) dan primitif klien (Sampling, Elicitation, Logging, Roots)
- **Mekanisme Transport**: Memverifikasi keakuratan dokumentasi transport STDIO dan Streamable HTTP
- **Panduan Keamanan**: Mengonfirmasi keselarasan dengan dokumentasi Praktik Terbaik Keamanan MCP terkini

#### Fitur Utama MCP 2025-11-25 yang Didokumentasikan
- **Penemuan OpenID Connect**: Penemuan server autentikasi melalui OIDC
- **Dokumen Metadata ID Klien OAuth**: Mekanisme pendaftaran klien yang direkomendasikan
- **JSON Schema 2020-12**: Dialek default untuk definisi skema MCP
- **Sistem Tingkatan SDK**: Memformalkan persyaratan dukungan dan pemeliharaan fitur SDK
- **Struktur Tata Kelola**: Memformalkan Kelompok Kerja dan Kelompok Minat dalam tata kelola MCP

### Pembaruan Besar Dokumentasi Keamanan (02-Security/)

#### Lokakarya MCP Security Summit (Sherpa) Integrasi
- **Sumber Pelatihan Praktis Baru**: Menambahkan integrasi komprehensif dengan [Lokakarya MCP Security Summit (Sherpa)](https://azure-samples.github.io/sherpa/) di seluruh dokumentasi keamanan
- **Cakupan Rute Ekspedisi**: Mendokumentasikan perjalanan lengkap antarkemah dari Base Camp hingga Summit
- **Keselarasan dengan OWASP**: Semua panduan keamanan kini memetakan risiko ke OWASP MCP Azure Security Guide

#### Integrasi OWASP MCP Top 10
- **Bagian Baru**: Menambahkan tabel Risiko Keamanan OWASP MCP Top 10 beserta mitigasi Azure ke README Keamanan utama
- **Dokumentasi Berbasis Risiko**: Memperbarui mcp-security-controls-2025.md dengan referensi risiko OWASP MCP untuk setiap domain keamanan
- **Arsitektur Referensi**: Menautkan ke arsitektur referensi dan pola implementasi OWASP MCP Azure Security Guide

#### File Keamanan yang Diperbarui
- **README.md**: Menambahkan ikhtisar Lokakarya Sherpa, tabel rute ekspedisi, ringkasan risiko OWASP MCP Top 10, dan bagian pelatihan praktis
- **mcp-security-controls-2025.md**: Memperbarui judul ke Februari 2026, menambahkan referensi risiko OWASP (MCP01-MCP08), memperbaiki ketidakkonsistenan versi spesifikasi
- **mcp-security-best-practices-2025.md**: Menambahkan bagian sumber daya Sherpa dan OWASP, memperbarui stempel waktu
- **mcp-best-practices.md**: Menambahkan bagian pelatihan praktis dengan tautan Sherpa dan OWASP
- **azure-content-safety-implementation.md**: Menambahkan referensi OWASP MCP06, keselarasan dengan Sherpa Camp 3, dan bagian sumber daya tambahan

#### Tautan Sumber Daya Baru yang Ditambahkan
- [Lokakarya MCP Security Summit (Sherpa)](https://azure-samples.github.io/sherpa/)
- [OWASP MCP Azure Security Guide](https://microsoft.github.io/mcp-azure-security-guide/)
- [OWASP MCP Top 10](https://owasp.org/www-project-mcp-top-10/)
- Halaman risiko OWASP MCP satu per satu (MCP01-MCP10)

### Penyelarasan Spesifikasi MCP 2025-11-25 di Seluruh Kurikulum

#### Modul 03 - Memulai
- **Dokumentasi SDK**: Menambahkan Go SDK ke daftar SDK resmi; memperbarui semua referensi SDK agar selaras dengan Spesifikasi MCP 2025-11-25
- **Klarifikasi Transport**: Memperbarui deskripsi transport STDIO dan HTTP Streaming dengan referensi spesifikasi yang eksplisit

#### Modul 04 - Implementasi Praktis
- **Pembaruan SDK**: Menambahkan Go SDK; memperbarui daftar SDK dengan referensi versi spesifikasi
- **Spesifikasi Otorisasi**: Memperbarui tautan spesifikasi Otorisasi MCP ke versi 2025-11-25 terkini

#### Modul 05 - Topik Lanjutan
- **Fitur Baru**: Menambahkan catatan tentang fitur baru Spesifikasi MCP 2025-11-25 (Tugas, Anotasi Alat, Elicitation Mode URL, Roots)
- **Sumber Daya Keamanan**: Menambahkan tautan OWASP MCP Top 10 dan lokakarya Sherpa ke referensi tambahan

#### Modul 06 - Kontribusi Komunitas
- **Daftar SDK**: Menambahkan Swift dan Rust SDK; memperbarui tautan spesifikasi ke 2025-11-25
- **Referensi Spesifikasi**: Memperbarui tautan Spesifikasi MCP ke URL spesifikasi langsung

#### Modul 07 - Pembelajaran dari Adopsi Awal
- **Pembaruan Sumber Daya**: Menambahkan tautan Spesifikasi MCP 2025-11-25 dan OWASP MCP Top 10 ke sumber daya tambahan

#### Modul 08 - Praktik Terbaik
- **Versi Spesifikasi**: Memperbarui referensi Spesifikasi MCP ke 2025-11-25
- **Sumber Daya Keamanan**: Menambahkan OWASP MCP Top 10 dan lokakarya Sherpa ke referensi tambahan

#### Modul 10 - Menyederhanakan Alur Kerja AI
- **Pembaruan Badge**: Mengubah badge versi MCP dari versi SDK (1.9.3) menjadi versi spesifikasi (2025-11-25)
- **Tautan Sumber Daya**: Memperbarui tautan Spesifikasi MCP; menambahkan OWASP MCP Top 10

#### Modul 11 - Lab Praktik Server MCP
- **Referensi Spesifikasi**: Memperbarui tautan Spesifikasi MCP ke versi 2025-11-25
- **Sumber Daya Keamanan**: Menambahkan OWASP MCP Top 10 ke sumber daya resmi

## 18 Desember 2025

### Pembaruan Dokumentasi Keamanan - Spesifikasi MCP 2025-11-25

#### Praktik Terbaik Keamanan MCP (02-Security/mcp-best-practices.md) - Pembaruan Versi Spesifikasi
- **Pembaruan Versi Protokol**: Diperbarui agar merujuk ke Spesifikasi MCP 2025-11-25 terbaru (dirilis pada 25 November 2025)
  - Memperbarui semua referensi versi spesifikasi dari 2025-06-18 menjadi 2025-11-25
  - Memperbarui referensi tanggal dokumen dari 18 Agustus 2025 menjadi 18 Desember 2025
  - Memverifikasi bahwa semua URL spesifikasi mengarah ke dokumentasi terkini
- **Validasi Konten**: Validasi komprehensif praktik terbaik keamanan berdasarkan standar terbaru
  - **Solusi Keamanan Microsoft**: Memverifikasi terminologi dan tautan terkini untuk Prompt Shields (sebelumnya "Deteksi risiko jailbreak"), Azure Content Safety, Microsoft Entra ID, dan Azure Key Vault
  - **Keamanan OAuth 2.1**: Mengonfirmasi keselarasan dengan praktik terbaik keamanan OAuth terbaru
  - **Standar OWASP**: Memvalidasi bahwa referensi OWASP Top 10 for LLMs masih terkini
  - **Layanan Azure**: Memverifikasi semua tautan dokumentasi dan praktik terbaik Microsoft Azure
- **Keselarasan Standar**: Mengonfirmasi bahwa semua standar keamanan yang dirujuk masih berlaku
  - Kerangka Kerja Manajemen Risiko AI NIST
  - ISO 27001:2022
  - Praktik Terbaik Keamanan OAuth 2.1
  - Kerangka kerja keamanan dan kepatuhan Azure
- **Sumber Daya Implementasi**: Memvalidasi semua tautan dan sumber daya panduan implementasi
  - Pola autentikasi Azure API Management
  - Panduan integrasi Microsoft Entra ID
  - Pengelolaan rahasia Azure Key Vault
  - Pipeline DevSecOps dan solusi pemantauan

### Penjaminan Mutu Dokumentasi
- **Kepatuhan terhadap Spesifikasi**: Memastikan semua persyaratan keamanan MCP yang wajib (WAJIB/TIDAK BOLEH) selaras dengan spesifikasi terbaru
- **Kemutakhiran Sumber Daya**: Memverifikasi semua tautan eksternal ke dokumentasi Microsoft, standar keamanan, dan panduan implementasi
- **Cakupan Praktik Terbaik**: Mengonfirmasi cakupan komprehensif autentikasi, otorisasi, ancaman khusus AI, keamanan rantai pasokan, dan pola perusahaan

## 6 Oktober 2025

### Perluasan Bagian Memulai – Penggunaan Server Lanjutan & Autentikasi Sederhana

#### Penggunaan Server Lanjutan (03-GettingStarted/10-advanced)
- **Bab Baru Ditambahkan**: Memperkenalkan panduan komprehensif tentang penggunaan server MCP tingkat lanjut, yang mencakup arsitektur server reguler maupun tingkat rendah.
  - **Server Reguler vs. Tingkat Rendah**: Perbandingan terperinci dan contoh kode dalam Python dan TypeScript untuk kedua pendekatan.
  - **Desain Berbasis Handler**: Penjelasan tentang pengelolaan alat berbasis handler/sumber daya/dan prompt untuk implementasi server yang skalabel dan fleksibel.
  - **Pola Praktis**: Skenario dunia nyata yang menunjukkan manfaat pola server tingkat rendah untuk fitur dan arsitektur tingkat lanjut.

#### Autentikasi Sederhana (03-GettingStarted/11-simple-auth)
- **Bab Baru Ditambahkan**: Panduan langkah demi langkah untuk menerapkan autentikasi sederhana di server MCP.
  - **Konsep Autentikasi**: Penjelasan yang jelas tentang perbedaan autentikasi dan otorisasi, serta penanganan kredensial.
  - **Implementasi Autentikasi Dasar**: Pola autentikasi berbasis middleware dalam Python (Starlette) dan TypeScript (Express), beserta contoh kode.
  - **Beralih ke Keamanan Tingkat Lanjut**: Panduan untuk memulai dengan autentikasi sederhana lalu beralih ke OAuth 2.1 dan RBAC, dengan referensi ke modul keamanan tingkat lanjut.

Penambahan ini memberikan panduan praktis langsung untuk membangun implementasi server MCP yang lebih tangguh, aman, dan fleksibel, sekaligus menjembatani konsep dasar dengan pola produksi tingkat lanjut.

## 29 September 2025

### Lab Integrasi Database Server MCP - Jalur Pembelajaran Praktis yang Komprehensif

#### 11-MCPServerHandsOnLabs - Kurikulum Integrasi Database Baru yang Lengkap
- **Jalur Pembelajaran 13 Lab yang Lengkap**: Menambahkan kurikulum praktis komprehensif untuk membangun server MCP siap produksi dengan integrasi database PostgreSQL
  - **Implementasi Dunia Nyata**: Kasus penggunaan analitik Zava Retail yang menunjukkan pola berstandar perusahaan
  - **Progresi Pembelajaran Terstruktur**:
    - **Lab 00-03: Dasar-Dasar** - Pengantar, Arsitektur Inti, Keamanan & Multi-Tenansi, Penyiapan Lingkungan
    - **Lab 04-06: Membangun Server MCP** - Desain Database & Skema, Implementasi Server MCP, Pengembangan Alat  
    - **Lab 07-09: Fitur Lanjutan** - Integrasi Pencarian Semantik, Pengujian & Debugging, Integrasi VS Code
    - **Lab 10-12: Produksi & Praktik Terbaik** - Strategi Deployment, Pemantauan & Observabilitas, Praktik Terbaik & Optimisasi
  - **Teknologi Perusahaan**: Framework FastMCP, PostgreSQL dengan pgvector, embedding Azure OpenAI, Azure Container Apps, Application Insights
  - **Fitur Lanjutan**: Keamanan Tingkat Baris (RLS), pencarian semantik, akses data multi-tenant, embedding vektor, pemantauan waktu nyata

#### Standardisasi Terminologi - Konversi Modul menjadi Lab
- **Pembaruan Dokumentasi Komprehensif**: Memperbarui semua file README di 11-MCPServerHandsOnLabs secara sistematis agar menggunakan istilah "Lab", bukan "Modul"
  - **Judul Bagian**: Mengubah "Cakupan Modul Ini" menjadi "Cakupan Lab Ini" di semua 13 lab
  - **Deskripsi Konten**: Mengubah "Modul ini menyediakan..." menjadi "Lab ini menyediakan..." di seluruh dokumentasi
  - **Tujuan Pembelajaran**: Memperbarui "Di akhir modul ini..." menjadi "Di akhir lab ini..." 
  - **Tautan Navigasi**: Mengubah semua referensi "Modul XX:" menjadi "Lab XX:" dalam referensi silang dan navigasi
  - **Pelacakan Penyelesaian**: Memperbarui "Setelah menyelesaikan modul ini..." menjadi "Setelah menyelesaikan lab ini..."
  - **Mempertahankan Referensi Teknis**: Mempertahankan referensi modul Python dalam file konfigurasi (misalnya, `"module": "mcp_server.main"`)

#### Penyempurnaan Panduan Belajar (study_guide.md)
- **Peta Kurikulum Visual**: Menambahkan bagian baru "11. Lab Integrasi Database" dengan visualisasi struktur lab yang komprehensif
- **Struktur Repositori**: Memperbarui jumlah bagian utama dari sepuluh menjadi sebelas, dengan deskripsi terperinci 11-MCPServerHandsOnLabs
- **Panduan Jalur Pembelajaran**: Menyempurnakan petunjuk navigasi agar mencakup bagian 00-11
- **Cakupan Teknologi**: Menambahkan detail integrasi FastMCP, PostgreSQL, dan layanan Azure
- **Hasil Pembelajaran**: Menekankan pengembangan server siap produksi, pola integrasi database, dan keamanan perusahaan

#### Penyempurnaan Struktur README Utama
- **Terminologi Berbasis Lab**: Memperbarui README.md utama di 11-MCPServerHandsOnLabs agar konsisten menggunakan struktur "Lab"
- **Pengaturan Jalur Pembelajaran**: Progresi yang jelas dari konsep dasar, melalui implementasi tingkat lanjut, hingga deployment produksi
- **Fokus pada Dunia Nyata**: Menekankan pembelajaran praktis langsung dengan pola dan teknologi berstandar perusahaan

### Peningkatan Kualitas & Konsistensi Dokumentasi
- **Penekanan pada Pembelajaran Praktis**: Memperkuat pendekatan praktis berbasis lab di seluruh dokumentasi
- **Fokus pada Pola Perusahaan**: Menyoroti implementasi siap produksi dan pertimbangan keamanan perusahaan
- **Integrasi Teknologi**: Cakupan komprehensif layanan Azure modern dan pola integrasi AI
- **Progresi Pembelajaran**: Jalur terstruktur yang jelas dari konsep dasar hingga deployment produksi

## 26 September 2025

### Penyempurnaan Studi Kasus - Integrasi GitHub MCP Registry

#### Studi Kasus (09-CaseStudy/) - Fokus pada Pengembangan Ekosistem
- **README.md**: Perluasan besar dengan studi kasus GitHub MCP Registry yang komprehensif
  - **Studi Kasus GitHub MCP Registry**: Studi kasus komprehensif baru yang mengulas peluncuran MCP Registry oleh GitHub pada September 2025
    - **Analisis Masalah**: Ulasan terperinci mengenai tantangan penemuan dan deployment server MCP yang terfragmentasi
    - **Arsitektur Solusi**: Pendekatan registry terpusat GitHub dengan instalasi VS Code sekali klik
    - **Dampak Bisnis**: Peningkatan terukur dalam orientasi dan produktivitas pengembang
    - **Nilai Strategis**: Berfokus pada deployment agen modular dan interoperabilitas lintas alat
    - **Pengembangan Ekosistem**: Memposisikannya sebagai platform dasar untuk integrasi agentik
  - **Struktur Studi Kasus yang Disempurnakan**: Memperbarui ketujuh studi kasus dengan format yang konsisten dan deskripsi komprehensif
    - Azure AI Travel Agents: Penekanan pada orkestrasi multi-agen
    - Integrasi Azure DevOps: Fokus pada otomatisasi alur kerja
    - Pengambilan Dokumentasi Waktu Nyata: Implementasi klien konsol Python
    - Generator Rencana Belajar Interaktif: Aplikasi web percakapan Chainlit
    - In-Editor Documentation: VS Code and GitHub Copilot integration
    - Azure API Management: Enterprise API integration patterns
    - GitHub MCP Registry: Ecosystem development and community platform
  - **Kesimpulan Komprehensif**: Bagian kesimpulan yang ditulis ulang, menyoroti tujuh studi kasus yang mencakup berbagai dimensi implementasi MCP
    - Integrasi Perusahaan, Orkestrasi Multi-Agen, Produktivitas Pengembang
    - Pengembangan Ekosistem, kategorisasi Aplikasi Pendidikan
    - Wawasan yang lebih mendalam tentang pola arsitektur, strategi implementasi, dan praktik terbaik
    - Penekanan pada MCP sebagai protokol matang yang siap untuk produksi

#### Pembaruan Panduan Belajar (study_guide.md)
- **Peta Kurikulum Visual**: Peta pikiran diperbarui untuk menyertakan GitHub MCP Registry di bagian Studi Kasus
- **Deskripsi Studi Kasus**: Deskripsi umum disempurnakan menjadi uraian terperinci tentang tujuh studi kasus komprehensif
- **Struktur Repositori**: Bagian 10 diperbarui agar mencerminkan cakupan studi kasus komprehensif dengan detail implementasi khusus
- **Integrasi Catatan Perubahan**: Menambahkan entri 26 September 2025 yang mendokumentasikan penambahan GitHub MCP Registry dan penyempurnaan studi kasus
- **Pembaruan Tanggal**: Stempel waktu footer diperbarui agar mencerminkan revisi terbaru (26 September 2025)

### Peningkatan Kualitas Dokumentasi
- **Penyempurnaan Konsistensi**: Format dan struktur studi kasus distandardisasi di seluruh tujuh contoh
- **Cakupan Komprehensif**: Studi kasus kini mencakup skenario perusahaan, produktivitas pengembang, dan pengembangan ekosistem
- **Penempatan Strategis**: Fokus yang diperkuat pada MCP sebagai platform dasar untuk penerapan sistem agentik
- **Integrasi Sumber Daya**: Sumber daya tambahan diperbarui untuk menyertakan tautan GitHub MCP Registry

## 15 September 2025

### Perluasan Topik Lanjutan - Transport Kustom & Rekayasa Konteks

#### Transport Kustom MCP (05-AdvancedTopics/mcp-transport/) - Panduan Implementasi Baru
- **README.md**: Panduan implementasi lengkap untuk mekanisme transport MCP kustom
  - **Transport Azure Event Grid**: Implementasi transport berbasis peristiwa serverless yang komprehensif
    - C#, contoh TypeScript dan Python dengan integrasi Azure Functions
    - Pola arsitektur berbasis peristiwa untuk solusi MCP yang skalabel
    - Penerima webhook dan penanganan pesan berbasis push
  - **Transport Azure Event Hubs**: Implementasi transport streaming berthroughput tinggi
    - Kemampuan streaming real-time untuk skenario berlatensi rendah
    - Strategi pemartisian dan pengelolaan checkpoint
    - Pengelompokan pesan dan optimasi performa
  - **Pola Integrasi Perusahaan**: Contoh arsitektur siap produksi
    - Pemrosesan MCP terdistribusi di beberapa Azure Functions
    - Arsitektur transport hibrida yang menggabungkan berbagai jenis transport
    - Strategi persistensi pesan, keandalan, dan penanganan kesalahan
  - **Keamanan & Pemantauan**: Pola integrasi Azure Key Vault dan observabilitas
    - Autentikasi identitas terkelola dan akses dengan hak istimewa minimum
    - Telemetri Application Insights dan pemantauan performa
    - Pemutus sirkuit dan pola toleransi kesalahan
  - **Kerangka Kerja Pengujian**: Strategi pengujian komprehensif untuk transport kustom
    - Pengujian unit dengan test double dan kerangka kerja mocking
    - Pengujian integrasi dengan Azure Test Containers
    - Pertimbangan pengujian performa dan beban

#### Rekayasa Konteks (05-AdvancedTopics/mcp-contextengineering/) - Disiplin AI yang Sedang Berkembang
- **README.md**: Eksplorasi komprehensif rekayasa konteks sebagai bidang yang sedang berkembang
  - **Prinsip Inti**: Berbagi konteks secara menyeluruh, kesadaran dalam pengambilan keputusan tindakan, dan pengelolaan jendela konteks
  - **Keselarasan Protokol MCP**: Cara desain MCP mengatasi tantangan rekayasa konteks
    - Batasan jendela konteks dan strategi pemuatan bertahap
    - Penentuan relevansi dan pengambilan konteks dinamis
    - Penanganan konteks multimodal dan pertimbangan keamanan
  - **Pendekatan Implementasi**: Arsitektur satu utas vs. multi-agen
    - Teknik pemecahan konteks menjadi bagian dan penentuan prioritas
    - Strategi pemuatan dan kompresi konteks bertahap
    - Pendekatan konteks berlapis dan optimasi pengambilan
  - **Kerangka Pengukuran**: Metrik yang sedang berkembang untuk mengevaluasi efektivitas konteks
    - Pertimbangan efisiensi input, performa, kualitas, dan pengalaman pengguna
    - Pendekatan eksperimental untuk optimasi konteks
    - Analisis kegagalan dan metodologi peningkatan

#### Pembaruan Navigasi Kurikulum (README.md)
- **Struktur Modul yang Disempurnakan**: Tabel kurikulum diperbarui untuk menyertakan topik lanjutan baru
  - Menambahkan Rekayasa Konteks (5.14) dan Transport Kustom (5.15) ke dalam daftar
  - Format dan tautan navigasi yang konsisten di seluruh modul
  - Deskripsi diperbarui agar mencerminkan cakupan konten terkini

### Peningkatan Struktur Direktori
- **Standardisasi Penamaan**: "mcp transport" diubah namanya menjadi "mcp-transport" agar konsisten dengan folder topik lanjutan lainnya
- **Pengorganisasian Konten**: Semua folder 05-AdvancedTopics kini mengikuti pola penamaan yang konsisten (mcp-[topic])

### Peningkatan Kualitas Dokumentasi
- **Keselarasan dengan Spesifikasi MCP**: Semua konten baru merujuk pada MCP Specification 2025-06-18 terkini
- **Contoh Multibahasa**: Contoh kode komprehensif dalam C#, TypeScript, dan Python
- **Fokus Perusahaan**: Pola siap produksi dan integrasi cloud Azure di seluruh materi
- **Dokumentasi Visual**: Diagram Mermaid untuk visualisasi arsitektur dan alur

## 18 Agustus 2025

### Pembaruan Dokumentasi Komprehensif - Standar MCP 2025-06-18

#### Praktik Terbaik Keamanan MCP (02-Security/) - Modernisasi Menyeluruh
- **MCP-SECURITY-BEST-PRACTICES-2025.md**: Penulisan ulang menyeluruh yang selaras dengan MCP Specification 2025-06-18
  - **Persyaratan Wajib**: Menambahkan persyaratan eksplisit MUST/dan MUST NOT dari spesifikasi resmi dengan penanda visual yang jelas
  - **12 Praktik Keamanan Inti**: Daftar 15 butir disusun ulang menjadi domain keamanan yang komprehensif
    - Keamanan Token & Autentikasi dengan integrasi penyedia identitas eksternal
    - Manajemen Sesi & Keamanan Transport dengan persyaratan kriptografi
    - Perlindungan Ancaman Khusus AI dengan integrasi Microsoft Prompt Shields
    - Kontrol Akses & Izin dengan prinsip hak istimewa minimum
    - Keamanan Konten & Pemantauan dengan integrasi Azure Content Safety
    - Keamanan Rantai Pasokan dengan verifikasi komponen yang komprehensif
    - Keamanan OAuth & Pencegahan Confused Deputy dengan implementasi PKCE
    - Respons Insiden & Pemulihan dengan kemampuan otomatis
    - Kepatuhan & Tata Kelola dengan keselarasan terhadap peraturan
    - Kontrol Keamanan Lanjutan dengan arsitektur zero trust
    - Integrasi Ekosistem Keamanan Microsoft dengan solusi komprehensif
    - Evolusi Keamanan Berkelanjutan dengan praktik adaptif
  - **Solusi Keamanan Microsoft**: Panduan integrasi yang disempurnakan untuk Prompt Shields, Azure Content Safety, Entra ID, dan GitHub Advanced Security
  - **Sumber Daya Implementasi**: Tautan sumber daya komprehensif yang dikelompokkan berdasarkan Dokumentasi Resmi MCP, Solusi Keamanan Microsoft, Standar Keamanan, dan Panduan Implementasi

#### Kontrol Keamanan Lanjutan (02-Security/) - Implementasi Perusahaan
- **MCP-SECURITY-CONTROLS-2025.md**: Perombakan menyeluruh dengan kerangka keamanan tingkat perusahaan
  - **9 Domain Keamanan Komprehensif**: Diperluas dari kontrol dasar menjadi kerangka kerja perusahaan yang terperinci
    - Autentikasi & Otorisasi Lanjutan dengan integrasi Microsoft Entra ID
    - Keamanan Token & Kontrol Anti-Passthrough dengan validasi komprehensif
    - Kontrol Keamanan Sesi dengan pencegahan pembajakan
    - Kontrol Keamanan Khusus AI dengan pencegahan injeksi prompt dan peracunan tool
    - Pencegahan Serangan Confused Deputy dengan keamanan proxy OAuth
    - Keamanan Eksekusi Tool dengan sandboxing dan isolasi
    - Kontrol Keamanan Rantai Pasokan dengan verifikasi dependensi
    - Kontrol Pemantauan & Deteksi dengan integrasi SIEM
    - Respons Insiden & Pemulihan dengan kemampuan otomatis
  - **Contoh Implementasi**: Menambahkan blok konfigurasi YAML terperinci dan contoh kode
  - **Integrasi Solusi Microsoft**: Cakupan komprehensif layanan keamanan Azure, GitHub Advanced Security, dan manajemen identitas perusahaan

#### Keamanan Topik Lanjutan (05-AdvancedTopics/mcp-security/) - Implementasi Siap Produksi
- **README.md**: Penulisan ulang menyeluruh untuk implementasi keamanan perusahaan
  - **Keselarasan dengan Spesifikasi Terkini**: Diperbarui ke MCP Specification 2025-06-18 dengan persyaratan keamanan wajib
  - **Autentikasi yang Disempurnakan**: Integrasi Microsoft Entra ID dengan contoh .NET dan Java Spring Security yang komprehensif
  - **Integrasi Keamanan AI**: Implementasi Microsoft Prompt Shields dan Azure Content Safety dengan contoh Python terperinci
  - **Mitigasi Ancaman Lanjutan**: Contoh implementasi komprehensif untuk
    - Pencegahan Serangan Confused Deputy dengan PKCE dan validasi persetujuan pengguna
    - Pencegahan Token Passthrough dengan validasi audiens dan manajemen token yang aman
    - Pencegahan Pembajakan Sesi dengan pengikatan kriptografis dan analisis perilaku
  - **Integrasi Keamanan Perusahaan**: Pemantauan Azure Application Insights, pipeline deteksi ancaman, dan keamanan rantai pasokan
  - **Daftar Periksa Implementasi**: Pembedaan yang jelas antara kontrol keamanan wajib dan yang direkomendasikan beserta manfaat ekosistem keamanan Microsoft

### Kualitas Dokumentasi & Keselarasan Standar
- **Referensi Spesifikasi**: Semua referensi diperbarui ke MCP Specification 2025-06-18 terkini
- **Ekosistem Keamanan Microsoft**: Panduan integrasi disempurnakan di seluruh dokumentasi keamanan
- **Implementasi Praktis**: Menambahkan contoh kode terperinci dalam .NET, Java, dan Python dengan pola perusahaan
- **Pengorganisasian Sumber Daya**: Pengelompokan komprehensif dokumentasi resmi, standar keamanan, dan panduan implementasi
- **Penanda Visual**: Penandaan yang jelas untuk membedakan persyaratan wajib dari praktik yang direkomendasikan


#### Konsep Inti (01-CoreConcepts/) - Modernisasi Menyeluruh
- **Pembaruan Versi Protokol**: Diperbarui agar merujuk pada MCP Specification 2025-06-18 terkini dengan pembuatan versi berbasis tanggal (format YYYY-MM-DD)
- **Penyempurnaan Arsitektur**: Deskripsi Host, Client, dan Server disempurnakan agar mencerminkan pola arsitektur MCP terkini
  - Host kini didefinisikan dengan jelas sebagai aplikasi AI yang mengoordinasikan beberapa koneksi client MCP
  - Client dijelaskan sebagai konektor protokol yang mempertahankan relasi satu-ke-satu dengan server
  - Server disempurnakan dengan skenario penerapan lokal dan jarak jauh
- **Penataan Ulang Primitif**: Perombakan menyeluruh terhadap primitif server dan client
  - Primitif Server: Resource (sumber data), Prompt (templat), Tool (fungsi yang dapat dieksekusi) dengan penjelasan dan contoh terperinci
  - Primitif Client: Sampling (pelengkapan LLM), Elicitation (input pengguna), Logging (debugging/pemantauan)
  - Diperbarui dengan pola penemuan (`*/list`), pengambilan (`*/get`), dan eksekusi (`*/call`) terkini
- **Arsitektur Protokol**: Memperkenalkan model arsitektur dua lapis
  - Lapisan Data: Fondasi JSON-RPC 2.0 dengan pengelolaan siklus hidup dan primitif
  - Lapisan Transport: STDIO (lokal) dan Streamable HTTP dengan SSE (jarak jauh) sebagai mekanisme transport
- **Kerangka Keamanan**: Prinsip keamanan komprehensif, termasuk persetujuan pengguna yang eksplisit, perlindungan privasi data, keamanan eksekusi tool, dan keamanan lapisan transport
- **Pola Komunikasi**: Pesan protokol diperbarui untuk menampilkan alur inisialisasi, penemuan, eksekusi, dan notifikasi
- **Contoh Kode**: Contoh multibahasa diperbarui (.NET, Java, Python, JavaScript) agar mencerminkan pola MCP SDK terkini

#### Keamanan (02-Security/) - Perombakan Keamanan Komprehensif  
- **Keselarasan Standar**: Sepenuhnya selaras dengan persyaratan keamanan MCP Specification 2025-06-18
- **Evolusi Autentikasi**: Mendokumentasikan evolusi dari server OAuth kustom ke delegasi penyedia identitas eksternal (Microsoft Entra ID)
- **Analisis Ancaman Khusus AI**: Cakupan vektor serangan AI modern diperluas
  - Skenario serangan injeksi prompt terperinci dengan contoh nyata
  - Mekanisme peracunan tool dan pola serangan "rug pull"
  - Serangan peracunan jendela konteks dan kebingungan model
- **Solusi Keamanan AI Microsoft**: Cakupan komprehensif ekosistem keamanan Microsoft
  - AI Prompt Shields dengan teknik deteksi, penyorotan, dan pembatas tingkat lanjut
  - Pola integrasi Azure Content Safety
  - GitHub Advanced Security untuk perlindungan rantai pasokan
- **Mitigasi Ancaman Lanjutan**: Kontrol keamanan terperinci untuk
  - Pembajakan sesi dengan skenario serangan khusus MCP dan persyaratan ID sesi kriptografis
  - Masalah confused deputy dalam skenario proxy MCP dengan persyaratan persetujuan eksplisit
  - Kerentanan token passthrough dengan kontrol validasi wajib
- **Keamanan Rantai Pasokan**: Cakupan rantai pasokan AI diperluas, termasuk model fondasi, layanan embedding, penyedia konteks, dan API pihak ketiga
- **Keamanan Fondasi**: Integrasi yang disempurnakan dengan pola keamanan perusahaan, termasuk arsitektur zero trust dan ekosistem keamanan Microsoft
- **Pengorganisasian Sumber Daya**: Tautan sumber daya komprehensif dikelompokkan berdasarkan jenis (Dokumentasi Resmi, Standar, Riset, Solusi Microsoft, Panduan Implementasi)

### Peningkatan Kualitas Dokumentasi
- **Tujuan Pembelajaran Terstruktur**: Tujuan pembelajaran disempurnakan dengan hasil yang spesifik dan dapat ditindaklanjuti 
- **Referensi Silang**: Menambahkan tautan antar topik keamanan dan konsep inti yang berkaitan
- **Informasi Terkini**: Semua referensi tanggal dan tautan spesifikasi diperbarui agar sesuai dengan standar terkini
- **Panduan Implementasi**: Pedoman implementasi yang spesifik dan dapat ditindaklanjuti ditambahkan di kedua bagian

## 16 Juli 2025

### Peningkatan README dan Navigasi
- Navigasi kurikulum di README.md didesain ulang sepenuhnya
- Mengganti `<details>` tag dengan format berbasis tabel yang lebih mudah diakses
- Membuat opsi tata letak alternatif di folder baru "alternative_layouts"
- Menambahkan contoh navigasi berbasis kartu, bergaya tab, dan bergaya akordeon
- Memperbarui bagian struktur repositori agar mencakup semua file terbaru
- Menyempurnakan bagian "Cara Menggunakan Kurikulum Ini" dengan rekomendasi yang jelas
- Memperbarui tautan spesifikasi MCP agar mengarah ke URL yang benar
- Menambahkan bagian Rekayasa Konteks (5.14) ke struktur kurikulum

### Pembaruan Panduan Belajar
- Panduan belajar direvisi sepenuhnya agar selaras dengan struktur repositori terkini
- Menambahkan bagian baru untuk MCP Clients dan Tools, serta Popular MCP Servers
- Memperbarui Peta Kurikulum Visual agar mencerminkan semua topik secara akurat
- Menyempurnakan deskripsi Topik Lanjutan agar mencakup semua bidang khusus
- Memperbarui bagian Studi Kasus agar mencerminkan contoh yang sebenarnya
- Menambahkan catatan perubahan komprehensif ini

### Kontribusi Komunitas (06-CommunityContributions/)
- Menambahkan informasi terperinci tentang server MCP untuk pembuatan gambar
- Menambahkan bagian komprehensif tentang penggunaan Claude di VSCode
- Menambahkan petunjuk penyiapan dan penggunaan client terminal Cline
- Memperbarui bagian client MCP agar mencakup semua opsi client populer
- Menyempurnakan contoh kontribusi dengan sampel kode yang lebih akurat

### Topik Lanjutan (05-AdvancedTopics/)
- Mengatur semua folder topik khusus dengan penamaan yang konsisten
- Menambahkan materi dan contoh rekayasa konteks
- Menambahkan dokumentasi integrasi agen Foundry
- Menyempurnakan dokumentasi integrasi keamanan Entra ID

## 11 Juni 2025

### Pembuatan Awal
- Merilis versi pertama kurikulum MCP untuk Pemula
- Membuat struktur dasar untuk semua 10 bagian utama
- Menerapkan Peta Kurikulum Visual untuk navigasi
- Menambahkan proyek contoh awal dalam berbagai bahasa pemrograman

### Memulai (03-GettingStarted/)
- Membuat contoh implementasi server pertama
- Menambahkan panduan pengembangan klien
- Menyertakan petunjuk integrasi klien LLM
- Menambahkan dokumentasi integrasi VS Code
- Menerapkan Peristiwa yang Dikirim Server (SSE) contoh server

### Konsep Inti (01-CoreConcepts/)
- Menambahkan penjelasan terperinci tentang arsitektur klien-server
- Membuat dokumentasi tentang komponen protokol utama
- Mendokumentasikan pola pengiriman pesan di MCP

## 23 Mei 2025

### Struktur Repositori
- Menginisialisasi repositori dengan struktur folder dasar
- Membuat file README untuk setiap bagian utama
- Menyiapkan infrastruktur penerjemahan
- Menambahkan aset gambar dan diagram

### Dokumentasi
- Membuat README.md awal yang berisi ikhtisar kurikulum
- Menambahkan CODE_OF_CONDUCT.md dan SECURITY.md
- Menyiapkan SUPPORT.md dengan panduan untuk mendapatkan bantuan
- Membuat struktur panduan belajar awal

## 15 April 2025

### Perencanaan dan Kerangka Kerja
- Perencanaan awal kurikulum MCP untuk Pemula
- Menentukan tujuan pembelajaran dan audiens sasaran
- Menguraikan struktur kurikulum 10 bagian
- Mengembangkan kerangka konseptual untuk contoh dan studi kasus
- Membuat prototipe contoh awal untuk konsep-konsep utama

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan layanan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Meskipun kami berupaya untuk mencapai akurasi, harap diketahui bahwa terjemahan otomatis mungkin mengandung kesalahan atau ketidakakuratan. Dokumen asli dalam bahasa aslinya harus dianggap sebagai sumber yang sah. Untuk informasi penting, disarankan menggunakan terjemahan profesional oleh manusia. Kami tidak bertanggung jawab atas kesalahpahaman atau penafsiran yang keliru yang timbul dari penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->