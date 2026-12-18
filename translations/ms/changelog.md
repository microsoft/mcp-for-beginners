# Log perubahan: Kurikulum MCP untuk Pemula

Dokumen ini merekodkan semua perubahan penting yang dibuat pada Protokol Konteks Model (MCP) untuk kurikulum Pemula. Perubahan didokumenkan mengikut susunan kronologi terbalik (perubahan terbaharu dahulu).

## 10 Disember 2026

### Kemas kini perkakasan, contoh model dan kebergantungan

- Menambahkan latihan pilihan [pencarian kod setempat](./03-GettingStarted/02-client/solution/python/code-lookup/README.md)
  menggunakan repositori sementara serta klien dan pelayan stdio Python. Ia
  menerangkan kebenaran proses, cache setempat dan pendedahan data model.
- Mengemas kini panduan Inspector semasa dan arahan yang boleh dijalankan kepada
  [Inspector 2.18.0](./03-GettingStarted/13-mcp-inspector/README.md).
  Keluaran 2.17.0 yang terdahulu terjejas oleh
  [nasihat keselamatan huluan](https://github.com/modelcontextprotocol/inspector/security/advisories/GHSA-2mr9-588x-f57x).
  Rekod pengesahan sejarah mengekalkan versi yang diuji.
- Menggantikan contoh model yang tidak digunakan lagi dalam konfigurasi Foundry Toolbox
  dan [pelajaran penjanaan terus](./05-AdvancedTopics/mcp-sampling/README.md)
  dengan `gpt-5.6-sol`. Contoh penjanaan menggunakan penaakulan Responses API
  bukannya suhu dan menerangkan had token output.
- Mengemas kini kebergantungan OpenAI, httpx2 dan Azure Identity dalam sampel yang terjejas.
  Modul 10 kini menyemak konsistensi fail kunci dan mengesahkan pemasangan `uv` serta
  yang disemak cincang `pip` dalam CI.
- Mematok `httpx2` kepada `2.17.1`, serasi dengan persekitaran masa jalan Python 3.13 yang didokumenkan
  dan menambahkan `aiohttp`, yang diperlukan oleh Azure Identity tak segerak.
- Membaiki pautan dalam [C# pelajaran klien kepada](./03-GettingStarted/02-client/README.md)
  contoh gesaan dan sumber rasmi.

## 5 Disember 2026

### Menangani penemuan kesiapsiagaan awam

- Mengemas kini `cross-spawn` yang tidak berubah kepada keluaran huluan 7.1.1
  dan menyegarkan fail kunci npm yang terjejas untuk
  [GHSA-w3gc-668g-rf8f](https://github.com/advisories/GHSA-w3gc-668g-rf8f).
  Ini menggantikan mitigasi 7.1.0 terdahulu bagi nasihat yang baru diterbitkan;
  rekod migrasi bertarikh kekal tidak berubah.
- Membuang sifat bagasi yang tidak diluluskan sebelum memajukan permintaan penyedia,
  serta menolak berbilang kaedah pengesahan klien pada kedua-dua titik akhir
  token setempat. Kes regresi Python dan TypeScript meliputi pembaikan ini.
- Menyegarkan templat pelaporan keselamatan Microsoft dan mengabaikan variasi
  persekitaran setempat, output binaan bersarang dan cache pytest sambil mengekalkan
  templat persekitaran.
- Mengalih keluar tiga fail MCP Apps terjana daripada kawalan sumber. Arahan
  sampel kini membina himpunan UI sebelum permulaan; binaan bersih dan
  ujian sumber yang disokong SDK menjana semula output yang diperlukan.
- Membetulkan ringkasan pematuhan semasa, menyegarkan bukti CI sampel dalam README
  kepada 37/37 larian cawangan utama terkini, dan menggantikan dua destinasi lencana Watch
  dan Star yang rosak. Keputusan audit bertarikh terdahulu kekal tidak berubah.

### Lengkapkan gerbang pematuhan klien/pelayan

- Menambahkan pemacu SDK Python yang terhad kepada gelung balik untuk kesemua 32 senario klien huluan yang diwajibkan,
  tanpa garis dasar kegagalan, dan mengekalkan rekod wayar bagi setiap senario.
- Menambahkan klien negatif yang mesti gagal pada semakan metadata yang tiada.
  Ujian pelaksana menolak bukti yang tiada, kejayaan yang tidak dijangka dan kegagalan yang tidak berkaitan.
- Membaiki get laluan Python kanonik supaya menimbal balasan langganan dan menambahkan
  metadata identiti replika. Empat semakan kini lulus, mengurangkan garis dasarnya daripada
  34 kepada 30; jurang yang tinggal dinyatakan secara jelas, bukannya dakwaan pematuhan bersih.
- Pembaikan Origin gelung balik yang menyusul mengurangkan garis dasar itu kepada 29 semakan,
  setiap satunya dilabel `not implemented in lesson scope`. Lekapan rujukan yang berasingan
  lulus 37/37 senario pelayan wajib tanpa garis dasar; keputusannya
  tidak mengesahkan sampel pelajaran bakul.
- Mengemas kini [dokumentasi gerbang](./.github/conformance/README.md), ujian
  pelajaran, matriks keupayaan dan laporan pelaksanaan. Ini menggantikan dakwaan gerbang pelayan sahaja
  yang terdahulu; keputusan sejarah kekal dalam sejarah Git.

### Kekalkan bukti kesalingkendalian jauh bertarikh

- Menambahkan [pemerhatian wayar Microsoft Learn](./03-GettingStarted/20-migrate-legacy-peer/remote-observations/README.md):
  cubaan penemuan pada bulan Julai yang ditolak dan sambungan legasi berasingan yang jelas
  yang merundingkan 2025-06-18 dan menyenaraikan alat. Tiada panggilan alat atau kelayakan.
- Menambahkan pemerhati pilihan serta lima ujian luar talian yang menolak penurunan taraf senyap,
  membezakan kegagalan kebenaran, dan menghalang katalog legasi daripada
  digambarkan sebagai bukti bulan Julai. CI sampel juga menjalankannya semula apabila tangkapan berubah.
- Mengemas kini matriks keupayaan dan laporan pelaksanaan sambil mengekalkan
  peringatan tentang titik akhir terhos Foundry dan pemerhatian 3 Disember.

## 4 Disember 2026

### Tutup jurang pengeluaran dalam ringkasan keputusan

- Menambahkan makmal amali, setiap satunya dengan lekapan setempat dan ujian negatif:
  - [Tugas Tahan Lama](./05-AdvancedTopics/mcp-tasks/README.md): pilihan,
    pemegang yang dikekalkan, `tasks/update` input, niat pembatalan dan
    pemanggil lain ditolak.
  - [Dasar get laluan](./05-AdvancedTopics/mcp-gateway-policy/README.md):
    penghalaan dan `Mcp-Param-*` pengepala yang disemak berbanding isi, peningkatan skop,
    dan konteks surih W3C.
  - [Pilihan pengesahan perusahaan](./05-AdvancedTopics/mcp-enterprise-auth/README.md):
    delegasi pengguna, kelayakan klien dan pertukaran EMA ID-JAG, dengan
    tiga khalayak berbeza.
  - [Penemuan bukan kepercayaan](./06-CommunityContributions/discover-vs-trust/README.md):
    pengesahan `server.json` setempat, sambungan Beta dilabel mengikut peringkat, dan
    pilihan Kemahiran yang membandingkan kemahiran dipercayai dengan yang diubah.
  - [Migrasikan rakan setara November](./03-GettingStarted/20-migrate-legacy-peer/README.md):
    surih lama dan baharu, kegagalan akibat penurunan taraf senyap, serta kad migrasi
    bagi setiap bahasa. Penyelesaian Python, TypeScript, C#, Rust dan Java mengendalikan rakan setara beku yang sama dengan SDK masing-masing, dan setiap satunya membuktikan bahawa ralat
    kebenaran tidak pernah memilih semakan lama.
    Dua replika sebenar
  - [dan](./11-MCPServerHandsOnLabs/10-Deployment/two-replicas/README.md)
    reka bentuk alat [Diperluas pelajaran sedia ada:](./08-BestPractices/tool-design/README.md).
- 3.18 menambahkan aliran persetujuan mod URL.
  - 3.19 menambahkan deduplikasi pada peringkat aplikasi dan perakam wayar.
  - 5.4 kini mengutamakan argumen yang jelas, URI sumber dan kebenaran.
  - 5.6 dinamakan semula kepada "Panggil model secara terus".
  - Ayat kitar hayat 3.2 dan 3.13 tidak lagi mendakwa permintaan pertama sentiasa
  - berlaku secara universal.
    Memindahkan pelajaran teras tanpa keadaan ke Java dan Rust, serta pelajaran berbilang perjalanan pergi balik
- ke Java. Kelima-lima bahasa kini memainkan semula satu transkrip wayar yang dikongsi dalam
  CI sampel.
  Mendapati bahawa
- TypeScript SDK 2.4.0 `serveStdio` berhenti menyemak versi protokol
  selepas permintaan moden pertama. Sampel teras TypeScript tanpa keadaan
  menambahkan semakan berlabel bagi setiap permintaan yang memulangkan `-32022`, dan
  [kad migrasi TypeScript](./03-GettingStarted/20-migrate-legacy-peer/cards/typescript.md)
  menerangkan sebabnya.
- Mengemas kini sampel dan ujian# C `ModelContextProtocol` daripada 2.4.0 kepada 2.4.1.
- Menambahkan aliran kerja pematuhan huluan yang dipatok kepada
  `@modelcontextprotocol/conformance@0.2.0-alpha.12`. Aliran ini menjalankan pelayan pelajaran 3.17
  berbanding garis dasar kegagalan yang diketahui dan direkodkan, mewajibkan pelayan lekapan
  lulus setiap senario wajib, dan mewajibkan pelayan yang sengaja dirosakkan
  gagal dalam semakan versi.
- Mengemas kini `AGENTS.md`: skop 00–12, matriks SDK bertarikh dan
  perbezaan antara Inspector, pemulihan pakej dan keputusan pematuhan.
- Menambahkan pemindahan TypeScript bagi
  [makmal pencachean](./04-PracticalImplementation/caching/typescript/README.md),
  makmal dasar get laluan [dan](./05-AdvancedTopics/mcp-gateway-policy/README.md),
  kontrak teras bagi
  [pilihan pengesahan perusahaan](./05-AdvancedTopics/mcp-enterprise-auth/solution/typescript/README.md).
  Setiap satunya berjalan dalam CI sampel.
- Menambahkan surih yang dirakam kepada [penstriman masa nyata](./05-AdvancedTopics/mcp-realtimestreaming/README.md)
  dan [sampingan kebolehpercayaan](./08-BestPractices/reliability-sidecars/README.md):
  "tanya lagi kemudian", "beritahu saya apabila katalog berubah" dan "beritahu saya perkembangan
  permintaan ini", secara bersebelahan, dengan satu surih kegagalan bagi setiap satunya.
- Menambahkan [matriks keupayaan](./03-GettingStarted/20-migrate-legacy-peer/capability-matrix.md)
  yang menyatakan bukti, atau sebab TIDAK DISAHKAN, bagi setiap sel bahasa.

### Menambahkan makmal langganan dan pencachean

- Menambahkan [pelajaran 3.19](./03-GettingStarted/19-subscriptions/README.md) dalam
  Python: satu `subscriptions/listen` strim dengan penapis sumber,
  penapis yang disahkan dan ID langganan, pengusiran cache apabila `ResourceUpdated`,
  pelayan ditutup dengan tertib, serta mendengar semula dengan ambil semula kerana peristiwa terlepas
  tidak dimainkan semula. Lapan ujian SDK dijalankan dalam CI, termasuk EOF pengangkutan yang mendadak, sambungan baharu, penyelarasan cache lapuk dan kemas kini selepas pemulihan.
  Menambahkan
- makmal pencachean [kepada](./04-PracticalImplementation/caching/README.md) modul 4:
  dan `ttlMs` petunjuk, `cacheScope` mod cache, `use`/`refresh`/`bypass` pengusiran kursor lapuk dan stor kongsi berpartisi. Partisi cache persendirian
  merangkumi kelayakan yang disahkan dan konteks kebenaran berkesan,
  bukan sekadar ID pengguna. Regresi meliputi skop yang dikurangkan, penggiliran token,
  perubahan dasar dan perubahan penyewa bagi subjek yang sama.
  Membetulkan log mesej Inspector
- contoh yang mengutamakan penemuan, bukannya (jabat tangan wajib
  ,)serta nota penemuan dalam pelajaran klien, `ping` keperluan dan perkara pengukuhan OAuth dalam
  pelajaran keselamatan, serta `_meta` penerangan pemulihan langganan dan peringkat sambungan dalam panduan 2026-07-28.
  Amalan terbaik kini menyenaraikan
  jenis hasil daripada sambungan Tasks. `task` Majukan permintaan berketul melalui get laluan baharu

### Membaiki get laluan TypeScript pelajaran 3.17 yang memulangkan HTTP 500 untuk permintaan berketul yang sah

- dengan membuang pengepala transfer-encoding masuk sebelum memajukan
  isi yang telah ditimbal. Ujian merentas replika kini menghantar permintaan berketul terus
  melalui get laluan setiap bahasa, tanpa perakam ujian.
  Menampal kebergantungan penciptaan proses bagi sampel baharu

### Mematok kebergantungan transitif kedua-dua sampel TypeScript baharu

- kepada `cross-spawn` komit keluaran huluan 7.1.0 yang disahkan, sepadan dengan sampel sedia ada.
  Ini membaiki
  suntikan arahan fail kelompok Windows [dan](https://github.com/advisories/GHSA-ghv9-86vm-4v8m)
  suntikan argumen Windows [tanpa mengubah patokan MCP SDK.](https://github.com/advisories/GHSA-m6qr-m48x-3xhh)
  Menambahkan sampel pemerolehan berbilang perjalanan pergi balik

### Menambahkan

- pelajaran 3.18 [dalam](./03-GettingStarted/18-multi-round-trip/README.md) Python, TypeScript dan C
  : pemilihan gaya tidak sensitif dengan keputusan pengguna yang jelas,#keadaan terlindung, ID percubaan semula baharu dan gema keadaan yang tepat.
  Menambahkan semakan keupayaan, terima
- tolak/batal, input cacat, pengusikan, luput,/pengikatan argumen
  pemanggil/dan main semula terhadap pelayan dan klien SDK sebenar. Pratonton bersifat baca sahaja; perlindungan keadaan bukan penguatkuasaan penggunaan sekali sahaja.
  Memautkan pelajaran pemerolehan baharu dan konteks jelas daripada
- nota penggantian Sampling
  [Contoh penyedia terus kekal sebagai penggantian penjanaan yang disyorkan.](./03-GettingStarted/14-sampling/README.md).
  Menambahkan sampel moden tanpa keadaan

### Menambahkan

- pelajaran 3.17 [dalam Python,](./03-GettingStarted/17-stateless-core/README.md) TypeScript dan C
  : penemuan sebenar, metadata permintaan bebas, pemegang bakul yang#terikat kepada pemanggil secara jelas, dokumen yang dibenarkan dan dua pendengar SDK
  di belakang get laluan giliran bulat.
  Menambahkan ujian klien wayar dan SDK untuk kesinambungan merentas replika, pemilikan,
- konsistensi pengepala, ralat versi dan petunjuk cache persendirian. Contoh ini menggunakan
  identiti pengajaran gelung balik dan storan kongsi dalam proses, bukan pengesahan
  pengeluaran atau penyimpanan berterusan teragih.
  Menampal kebergantungan dotenv yang terdedah

### Mengemas kini penyelesaian klien model Python dan pengesahan berskop daripada

- kepada
  `python-dotenv==1.2.1` , keluaran tampalan pertama bagi `1.2.2`CVE-2026-28684
  [Nasihat ini berkaitan dengan tindakan mengikuti pautan simbolik semasa](https://github.com/advisories/GHSA-mf9w-mj56-hr94).
  penulisan semula; sampel ini `.env` memuatkan fail persekitaran dan bukannya memanggil API penulisan yang terjejas.
  Dua makluman dotenv yang lain merujuk manifes pelajaran 3.14 yang dipadamkan dalam
- lapisan pengalihan keluar. GitHub kini melaporkan makluman 1602
  dan 1603 telah diperbaiki selepas pengalihan keluar/sampai ke cawangan lalai; makluman itu tidak ditolak secara manual.
  Mengalih keluar sampel MCP kendiri yang tidak sah

### Mengalih keluar penyenaraian klien Rust yatim: kitar hayat legasi dan laluan

- adik yang tidak wujud digantikan dengan klien Rust moden yang boleh dijalankan
  Mengalih keluar kod Sampling kendiri, tugasan produk dan
  [perbandingan penyedia terus pendua daripada pelajaran 3.14. Sampling kekal tidak digunakan lagi walaupun](./03-GettingStarted/02-client/solution/rust/README.md).
- dalam MRTR;
  penggantiannya
  memaut kepada klien penyedia terus, penjanaan terus dan pemerolehan semasa. [pautan](./03-GettingStarted/14-sampling/README.md)
  kepada klien penyedia terus, penjanaan terus dan pemerolehan semasa.
- Navigasi dan keahlian suite sampel dikemas kini. Integriti kesinambungan,
  tamat tempoh, permintaan/pengikatan pemanggil dan pemeriksaan ulangan kekal dalam
  fixture ujian khusus elisitasi; tiada payload Sampling yang telah ditamatkan diperlukan.
- Mengekalkan [pelajaran tentang perkara yang berubah](./01-CoreConcepts/mcp-2026-07-28.md),
  pelajaran konteks eksplisit dan penjanaan langsung Modul 05, serta entri
  sejarah di bawah. Tiada versi SDK berubah dan tiada sampel kurikulum baharu ditambah.
- Fail terjemahan tidak disunting. Pembuangan tepat, pautan pengganti,
  batasan pengesahan dan sumber penjanaan direkodkan dalam
  [lejar migrasi](./working/mcp-2026-07-28-migration.md#removal-ledger).

### Audit migrasi sampel MCP 2026-07-28

Audit terhadap setiap sampel berdasarkan [spesifikasi MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28)
mendapati repositori sudah menggunakan SDK sasaran, jadi migrasinya kecil. Inventori
penuh dan hasilnya terdapat dalam
[fail kerja/mcp-2026-07-28-migration.md](./working/mcp-2026-07-28-migration.md).

- **Pelayan makmal pangkalan data (`11-MCPServerHandsOnLabs/solution`)** tidak lagi memanggil
  pembantu log protokol SDK yang telah ditamatkan. Alat laporan merekodkan
  bilangan baris yang telah disanitasi ke stderr melalui Python `logging` modulnya, kerana keupayaan Logging
  telah ditamatkan dalam 2026-07-28. Ujian wayar dan teks makmal bahasa Inggeris
  dikemas kini agar sepadan, dan suite kini lulus dengan amaran
  penamatan dianggap sebagai ralat.
- **Pelayan stdio TypeScript (`03-GettingStarted/05-stdio-server/solution/typescript`)**
  perihalan pakej kini menyebut spesifikasi 2026-07-28 dan bukannya 2025-11-25.
  Kod itu sudah menggunakan titik masuk `serveStdio` moden.
- Tiada versi SDK berubah; pin sedia ada sudah sepadan dengan sasaran semasa.

## 3 Disember 2026

Entri untuk tarikh ini disenaraikan daripada yang paling baharu.

### Liputan Microsoft Foundry Toolbox (fasa 1–3)

Digabungkan pada 3 Disember 2026 sebagai tiga PR berturutan:
[#1335](https://github.com/microsoft/mcp-for-beginners/pull/1335) (fasa 1),
[#1336](https://github.com/microsoft/mcp-for-beginners/pull/1336) (fasa 2) dan
[#1337](https://github.com/microsoft/mcp-for-beginners/pull/1337) (fasa 3),
setiap satunya dibina berdasarkan fasa sebelumnya.

- **Menerangkan Foundry Toolkit berbanding Toolbox dan jambatan MCP** dalam pelajaran 3.7 dan
  pelajaran 5.13. Menambah entri glosari bersilang pautan untuk Foundry Toolkit, Foundry
  Toolbox dan jambatan MCP, menjadikan
  [glosari itu](./00-Introduction/glossary.md) mengandungi 45 istilah (#1335).
- **Menambah pelajaran pilihan 3.16,
  [Apakah Foundry Toolbox?](./03-GettingStarted/16-foundry-toolbox/README.md)**,
  dilabelkan sebagai *Pilihan – memerlukan awan*. Ia menyenaraikan alat dalam toolbox menggunakan MCP
  Inspector dan klien Python, menerangkan bahawa `require_approval=always`
  tidak menghalang panggilan pada titik akhir, dan menyertakan langkah pembersihan. Ujian luar talian
  terdapat dalam `03-GettingStarted/tests/python/test_toolbox.py`; larian langsung
  dengan toolbox sebenar tidak dijalankan (#1336).
- **Menambah pelajaran pilihan 5.18,
  [Ejen terhos dengan Foundry Toolbox](./05-AdvancedTopics/mcp-foundry-toolbox/README.md)**,
  dilabelkan sebagai *Pilihan – memerlukan awan*, dengan sampel Python dan .NET sahaja. Pemanggil
  meminta kelulusan pengguna sebelum menggunakan sebarang alat yang memerlukannya dan menolak jika tiada
  sesiapa yang boleh menjawab. Pelajaran ini turut merangkumi pin versi, carian alat dan
  log masuk bagi pihak pengguna, melabelkan ciri Pratonton, serta menyertakan
  langkah pembersihan. Ujian kelulusan luar talian dijalankan dalam CI (pytest untuk Python dan
  pelaksana ujian ringkas .NET); larian langsung dengan toolbox sebenar tidak dijalankan
  (#1337).
- **Menyenaraikan kedua-dua pelajaran sebagai *Pilihan – memerlukan awan*** dalam README akar,
  panduan belajar serta senarai pelajaran Modul 03 dan Modul 05. Setiap penyenaraian
  menyatakan bahawa pelajaran itu memerlukan sumber Azure (berbayar). Daftar pengesahan sampel
  (`.github/samples.json`) kini merangkumi sampel Python pelajaran 3.16 dan
  projek .NET pelajaran 5.18, dan Dependabot menyemak pakej NuGet di bawah
  `05-AdvancedTopics`.
- **Pengesahan cawangan utama:** Pada `main` komit `8c13e61`, larian
  [Pengesahan sampel](https://github.com/microsoft/mcp-for-beginners/actions/runs/47199705659)
  lulus kesemua 31 tugas (satu tugas pemilihan dan 30 tugas projek sampel). Ini
  termasuk ujian Python Modul 03, yang meliputi pelajaran 3.16, serta tugas Python dan .NET
  untuk pelajaran 5.18. Larian
  [CodeQL](https://github.com/microsoft/mcp-for-beginners/actions/runs/47199704093)
  lulus kesemua enam analisis bahasa. Larian pengesahan sampel untuk dua komit
  cantuman terdahulu dibatalkan kerana aliran kerja membatalkan larian yang sedang berlangsung
  apabila tolakan baharu tiba. Ujian sampel dijalankan di luar talian; tiada satu pun menggunakan toolbox langsung,
  sumber Azure atau model yang digunakan.
- Keserasian Toolbox dengan MCP `2026-07-28` belum diuji dalam
  kursus ini. Isu penjejakan,
  [#1334](https://github.com/microsoft/mcp-for-beginners/issues/1334), telah
  ditutup dengan catatan bahawa pengesahan sedang disusuli bersama pasukan Toolbox
  . Tiada hasil ujian keserasian direkodkan di sini.
- Perubahan sumber bahasa Inggeris memerlukan terjemahan semula automatik, termasuk README pelajaran dan
  sampel yang baharu. Terjemahan yang dijana dan imej terjemahan
  tidak disunting.

### Laluan pembelajaran pemula dan status semasa

Digabungkan dalam PR [#1318](https://github.com/microsoft/mcp-for-beginners/pull/1318)
hingga [#1332](https://github.com/microsoft/mcp-for-beginners/pull/1332), satu
PR bagi setiap bidang. Kebanyakannya perubahan dokumentasi, tetapi empat PR turut
mengubah kod, buku nota atau ujian (yang disenaraikan di bawah).

- **Memfokuskan semula README akar** pada permulaan pantas, matlamat pembelajaran, laluan pembelajaran lima peringkat,
  anggaran tahap dan masa, serta pengetahuan asas yang diperlukan.
  Bahan status penyelenggara dialihkan daripada teks pelajar ke dalam
  log perubahan ini dan [laporan pemulihan](./REMEDIATION_REPORT.md).
- **Menambah glosari** yang mengandungi 42 istilah teras dalam
  [`00-Introduction/glossary.md`](./00-Introduction/glossary.md) serta mengemas kini
  bahagian [panduan belajar](./study_guide.md) dengan laluan pembelajaran, termasuk laluan
  pantas (00, 01, 03.01, 03.02, 03.13, kemudian 02) berserta anggaran masa.
- **Menyemak semula kesemua 13 modul (00-12)** untuk pemula, dengan matlamat,
  prasyarat dan langkah seterusnya yang lebih jelas. PR setiap modul menyenaraikan sumber bahasa Inggeris
  yang diubah.
- **Mengubah kod dan ujian bersama-sama dengan pelajaran:**
  - Panggilan alat yang dicadangkan model kini memerlukan kelulusan dalam penyelesaian klien LLM
    untuk kelima-lima bahasa, dan pelajaran MCP Apps melabelkan kawalannya
    (#1332).
  - Penyelesaian TypeScript simple-auth mengendalikan fail token dalam
    modul khusus dan mempunyai ujian token (#1332).
  - Menambah ujian kalkulator Python
    (`03-GettingStarted/samples/python/test_calculator.py`, #1325) dan
    ujian dokumen makmal pangkalan data
    (`11-MCPServerHandsOnLabs/solution/tests/test_documents.py`, #1329).
  - Menyemak semula dua buku nota Modul 05 (#1323) serta mengemas kini daftar pengesahan sampel
    dan (`.github/samples.json`) ujiannya (#1332).
- **Pengesahan cawangan utama:** Pada `main` komit `5fea3b7`, larian
  [Pengesahan sampel](https://github.com/microsoft/mcp-for-beginners/actions/runs/47148374840)
  lulus kesemua 29 tugas (satu tugas pemilihan dan 28 tugas projek sampel), dan larian
  [CodeQL](https://github.com/microsoft/mcp-for-beginners/actions/runs/47148371357)
  lulus kesemua enam analisis bahasa. Jumlah ini hanya meliputi aliran kerja tersebut.
  Ia bukan bukti bahawa setiap cebisan kod pelajaran berjalan, dan tidak meliputi penyedia langsung,
  alat grafik atau teknologi bantuan, privasi fail token Windows,
  atau penutupan sebarang amaran keselamatan.
- Perubahan sumber bahasa Inggeris memerlukan terjemahan semula automatik. Tiada perubahan terjemahan
  digabungkan sejak 2 Disember, maka salinan terjemahan mungkin ketinggalan berbanding kemas kini ini.
  Terjemahan yang dijana dan imej terjemahan tidak disunting.

### Migrasi MCP 2026-07-28, liputan CI dan kemas kini kebergantungan

Digabungkan pada 3 Disember 2026 dalam PR
[#1277](https://github.com/microsoft/mcp-for-beginners/pull/1277) hingga
[#1302](https://github.com/microsoft/mcp-for-beginners/pull/1302).

- **Memigrasikan pelajaran dan sampel pihak pertama dalam modul 00-12** kepada MCP
  `2026-07-28`: permintaan tanpa keadaan, `server/discover`, metadata permintaan,
  `resultType`, serta panduan kebenaran dan keselamatan yang disemak semula. PR
  modul: [#1293](https://github.com/microsoft/mcp-for-beginners/pull/1293) (00),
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
  [#1283](https://github.com/microsoft/mcp-for-beginners/pull/1283) (11), dan
  [#1288](https://github.com/microsoft/mcp-for-beginners/pull/1288) (12).
- **Menggantikan contoh yang lapuk atau tidak disokong** (API rekaan, saluran sisi warisan,
  serta dakwaan statistik dan pematuhan yang tidak disokong) dengan contoh
  semasa yang boleh dilaksanakan.
- **Menggabungkan kemas kini kebergantungan mengikut modul** untuk modul 02, 03, 04 dan
  10 ([#1278](https://github.com/microsoft/mcp-for-beginners/pull/1278),
  [#1279](https://github.com/microsoft/mcp-for-beginners/pull/1279),
  [#1282](https://github.com/microsoft/mcp-for-beginners/pull/1282), serta
  [#1277](https://github.com/microsoft/mcp-for-beginners/pull/1277)). Migrasi lengkap Modul 04 dalam
  PR #1301 menggantikan kemas kini minimum #1282.
- **Menambah pengesahan sampel dan liputan kemas kini** dalam
  [PR #1281](https://github.com/microsoft/mcp-for-beginners/pull/1281): daftar sampel, pengesahan natif yang ditapis mengikut laluan, penemuan manifes dan
  liputan Dependabot. Ia turut menambah
  laporan pemulihan [.](./REMEDIATION_REPORT.md).
  Arahan yang tiada, kod keluar bukan sifar dan penemuan ujian kosong menyebabkan kegagalan, bukannya
  dilangkau.
- **Menggabungkan kemas kini dokumen sejarah** dalam
  [PR #1280](https://github.com/microsoft/mcp-for-beginners/pull/1280).
- **Menggabungkan kemas kini kebergantungan rutin:** `@modelcontextprotocol/node` 2.1.0 dalam
  sampel pengesahan DCR/CIMD (#1304), Spring Boot starter parent 4.2.0 (#1313),
  serta pydantic, httpx dan python-dotenv (#1314 hingga #1317).
- Tampalan yang digabungkan tidak membuktikan bahawa amaran keselamatan GitHub telah ditutup.
  Penyelenggara harus mengesahkan status amaran, pengimbasan rahsia dan tetapan
  CodeQL yang berkuat kuasa dengan akses tab Security yang dibenarkan. Butiran tidak dimasukkan dalam fail awam ini.
  Butiran tidak dimasukkan dalam fail awam ini.

### Asas sejarah dan navigasi pemulihan

- Menandakan [laporan audit](./AUDIT_REPORT.md) sebagai garis dasar sejarah bertarikh 2 Disember
  tanpa mengubah kiraan asal atau hasil sampelnya.
- Memautkan [laporan pemulihan](./REMEDIATION_REPORT.md) untuk perubahan seterusnya,
  liputan pengesahan semasa dan halangan yang masih ada. Dokumen
  iringan ini digabungkan dalam
  [PR #1281](https://github.com/microsoft/mcp-for-beginners/pull/1281).
- Menjelaskan tanggungjawab hos, klien, pelayan dan model dalam README akar
  serta panduan belajar. Versi SDK sahaja tidak membuktikan pematuhan.
- Merekodkan petikan amaran Dependabot berpaginasi dari awal 3 Disember (185
  yang memulangkan rekod, salah satunya sudah diperbaiki) sebagai data sejarah, bukan status amaran semasa. Tampalan terbuka bukan penutupan langsung; tetapan pengimbasan rahsia
  dan keselamatan yang tidak dapat diakses masih belum disahkan.
  dan tetapan keselamatan masih belum disahkan.

## 2 Disember 2026

### Audit pengesahan dan penjelasan protokol

- Menambah [laporan audit](./AUDIT_REPORT.md) bertarikh dengan garis dasar sumber rasmi,
  inventori sampel, hasil arahan yang diperhatikan, jurang liputan dan
  tindakan susulan berkeutamaan. Ini audit separa, bukannya pelepasan keselamatan
  atau dakwaan bahawa setiap sampel berfungsi.
- Membetulkan contoh `2026-07-28` MRTR, medan hasil dan cache yang diwajibkan,
  pembuangan pengangkutan, keperluan penemuan dan semakan penerbit respons kebenaran
  Serta menjelaskan perlindungan integriti dan pengikatan pemanggil untuk keadaan yang dipulangkan semula.
- Membezakan contoh SDK warisan yang sengaja dikekalkan daripada ketersediaan SDK semasa
  serta membetulkan label Tasks dan SSE dalam panduan belajar.
- Menyediakan pembaikan kebergantungan dan kalkulator berasingan mengikut skop modul; status
  pengesahan dan penggabungan direkodkan dalam laporan audit dan, bagi
  migrasi kemudian, dalam [laporan pemulihan](./REMEDIATION_REPORT.md).
- Turut digabungkan pada 2 Disember: klien Python kini mengikuti
  penomboran halaman katalog alat ([#1270](https://github.com/microsoft/mcp-for-beginners/pull/1270)),
  pautan sumber advanced-security yang rosak telah dibaiki
  ([#1271](https://github.com/microsoft/mcp-for-beginners/pull/1271)), contoh Python
  telah diselaraskan dengan versi MCP SDK yang disokong
  ([#1272](https://github.com/microsoft/mcp-for-beginners/pull/1272)), dan
  kemas kini kebergantungan rutin telah digabungkan (#1257 hingga #1269 dan #1273 hingga
  #1276).
- Perubahan sumber bahasa Inggeris memerlukan terjemahan semula automatik. Terjemahan yang dijana
  dan imej terjemahan tidak diedit.

## 9 September 2026

### Penyelarasan Spesifikasi Akhir MCP 2026-07-28

Mengemas kini kurikulum bahasa Inggeris daripada panduan calon keluaran dan `2025-11-25`
panduan asas kepada spesifikasi MCP `2026-07-28` akhir.

- **Dikemas kini**: Rujukan versi semasa, pautan spesifikasi, panduan permintaan tanpa keadaan
  dan `server/discover`pengepala Streamable HTTP, serta kitar hayat sambungan Tasks merentas 38 fail dokumentasi bahasa Inggeris.
  Dikemas kini
- **Dibetulkan**: Elicitation kini menggunakan `elicitation/create`, Sampling menggunakan
  `sampling/createMessage`, dan `InputRequiredResult.resultType` menggunakan
  `"input_required"`.
- **Digantikan**: Pelajaran keadaan perbualan Root Context yang tidak tepat dengan
  pelajaran Roots yang tepat dari segi protokol, meliputi petunjuk sistem fail bermaklumat,
  aliran berbilang perjalanan semasa, sempadan keselamatan dan pilihan migrasi.
- **Dijelaskan**: Roots, Sampling, Logging dan Dynamic Client Registration telah
  ditamatkan penggunaan dalam `2026-07-28`, dengan penggantian yang disyorkan serta tarikh paling awal untuk
  dialih keluar didokumenkan.
- **Dilabelkan**: Sampel yang masih bergantung pada MCP `2025-11-25`, HTTP+SSE,
  jabat tangan pemulaan atau sesi protokol dikekalkan sebagai contoh keserasian
  warisan, bukannya dikemukakan sebagai pelaksanaan semasa.
- **Panduan keselamatan**: Mengemas kini panduan keselamatan kendiri supaya menggunakan
  keizinan bagi setiap permintaan dan pengendali keadaan aplikasi yang jelas, bukannya
  ID sesi protokol yang telah dialih keluar. Dokumen Metadata ID Klien kini merupakan
  laluan pendaftaran pilihan, dengan DCR didokumenkan sebagai pilihan keserasian sahaja.
- **Bahan sokongan**: Mengemas kini panduan kajian, senarai semak penyumbang,
  kajian kes Publora dan kajian kes APIM. Panduan APIM kini mengesyorkan
  titik akhir Streamable HTTP semasanya `/mcp` dan bukannya titik akhir yang telah ditamatkan penggunaan `/sse`.
- **Pautan kanonik**: Menggantikan URL spesifikasi yang telah ditamatkan dan URL draf dalam Markdown sumber
  bahasa Inggeris dengan pautan berversi, sambil mengekalkan pautan `2026-07-28` yang jelas
  kepada versi warisan apabila sampel masih dikunci pada alatan lama.
- **Nama fail stabil**: Menamakan semula panduan spesifikasi akhir dan dua panduan keselamatan
  untuk membuang akhiran calon keluaran dan tahun, kemudian mengemas kini semua
  hiperpautan bahasa Inggeris kepada laluan stabilnya.
- **Sampel keizinan baharu**: Menambah pelayan sumber
  [MCP TypeScript `2026-07-28` yang telah diuji](./02-Security/samples/cimd-dcr-auth/README.md)
  yang membandingkan Dokumen Metadata ID Klien pilihan dengan sandaran Dynamic
  Client Registration yang telah ditamatkan. Sampel ini merangkumi penemuan RFC 9728, pengesahan JWKS
  skop bagi setiap alat, dua belas ujian dan panduan persediaan Auth0.
- **Skop terjemahan**: Hanya fail sumber bahasa Inggeris diedit; terjemahan yang dijana
  dan imej terjemahan kekal tidak berubah kerana semuanya diterjemahkan secara automatik.

## 29 Julai 2026

### Bahan iringan Modul 08 baharu: Sidecar Kebolehpercayaan dan Percubaan Semula Selamat

Menambah pelajaran iringan yang neutral vendor untuk alat MCP yang menghasilkan
kesan dunia sebenar, selaras dengan `2026-07-28` spesifikasi akhir.

- **Baharu**: Pelajaran iringan [sidecar kebolehpercayaan][reliability-sidecar]
  menggunakan satu kisah tiket sokongan, dua rajah Mermaid dan aliran keputusan percubaan semula
  untuk menerangkan kunci operasi stabil, penerimaan pendua atomik,
  rekonsiliasi, bukti dan sempadan sambungan Tasks.
- **Baharu**: Latihan suntikan kegagalan Python dan SQLite pustaka standard
  menggunakan stor operasi dan tiket yang berasingan untuk menunjukkan respons yang hilang
  selepas kesan luaran dikomit. Enam ujian deterministik merangkumi penduaan
  naif, pemulihan mula semula terkawal, konflik muatan, hasil cache,
  tuntutan aktif dan penerimaan pendua serentak.
- **Dikemas kini**: Modul 08 kini memautkan pelajaran iringan, mengenal pasti
  model permintaan tanpa keadaan `2026-07-28` akhir, membezakan kebolehcerapan OpenTelemetry
  daripada ciri pengelogan MCP yang telah ditamatkan, dan mengehadkan contoh
  percubaan semula generiknya kepada operasi baca sahaja.
- **Pilihan**: Pelajaran ini memadankan konsep mudah alihnya dengan satu pelaksanaan komuniti
  bertanda, tanpa menjadikan perkhidmatan dihoskan atau panggilan rangkaian sebahagian daripada
  latihan.

[reliability-sidecar]: ./08-BestPractices/reliability-sidecars/README.md

## 2 Julai 2026

### Pelajaran Baharu: Calon Keluaran Spesifikasi MCP 2026-07-28

Menambah liputan calon keluaran spesifikasi `2026-07-28` MCP yang akan datang (diumumkan pada 21 Mei 2026; keluaran akhir dijadualkan pada 28 Julai 2026), diringkaskan daripada [catatan blog pengumuman rasmi](https://blog.modelcontextprotocol.io/posts/2026-07-28-release-candidate/). Asas kurikulum kekal pada **Spesifikasi MCP 2025-11-25** sehingga versi baharu dikeluarkan, jadi perkara ini dikemukakan sebagai panduan untuk masa hadapan dan bukannya penulisan semula pelajaran sedia ada.

- **Baharu**: [01-CoreConcepts/mcp-2026-07-28.md](./01-CoreConcepts/mcp-2026-07-28.md) — pelajaran lengkap yang merangkumi teras protokol tanpa keadaan (penyingkiran `initialize` jabat tangan dan `Mcp-Session-Id`), pengepala penghalaan `Mcp-Method`/`Mcp-Name` yang baharu, `ttlMs`/`cacheScope` metadata cache, W3C Trace Context dalam `_meta`, rangka kerja Extensions rasmi (MCP Apps dan sambungan Tasks baharu), enam SEP pengukuhan keizinan, penamatan penggunaan Roots/Sampling/Logging, dan peralihan kepada JSON Schema 2020-12 penuh untuk skema alat.
- **Dikemas kini** dengan seruan untuk panduan masa hadapan yang memaut kepada pelajaran baharu:
  - [01-CoreConcepts/README.md](./01-CoreConcepts/README.md): nota versi protokol, bahagian Sampling/Roots/Logging/Tasks dan "What's next"
  - [02-Security/README.md](./02-Security/README.md): seruan pengukuhan keizinan
  - [03-GettingStarted/06-http-streaming/README.md](./03-GettingStarted/06-http-streaming/README.md): seruan pengangkutan tanpa keadaan
  - [03-GettingStarted/14-sampling/README.md](./03-GettingStarted/14-sampling/README.md): seruan penamatan penggunaan Sampling
  - [05-AdvancedTopics/mcp-protocol-features/README.md](./05-AdvancedTopics/mcp-protocol-features/README.md): seruan penamatan penggunaan Logging dan sambungan Tasks
  - [05-AdvancedTopics/mcp-transport/README.md](./05-AdvancedTopics/mcp-transport/README.md): seruan penghalaan sesi/tanpa keadaan
  - [README.md](./README.md): nota "Looking ahead" dalam bahagian spesifikasi dan entri baharu `1.1` dalam jadual modul kurikulum
  - [study_guide.md](./study_guide.md): poin senarai berpandangan ke hadapan di bawah gambaran keseluruhan Core Concepts dan nota tambahan bertarikh
  - [03-GettingStarted/11-simple-auth/README.md](./03-GettingStarted/11-simple-auth/README.md): seruan pada peta `mcp-session-id` pengangkutan sebelum model permintaan tanpa keadaan
  - [05-AdvancedTopics/README.md](./05-AdvancedTopics/README.md): seruan gambaran keseluruhan modul tentang Root Contexts/penamatan penggunaan Sampling dan sambungan Tasks
  - [05-AdvancedTopics/mcp-security/README.md](./05-AdvancedTopics/mcp-security/README.md): seruan pengukuhan keizinan

## 24 Jun 2026

### Pelajaran Baharu: Menggunakan MCP dalam aplikasi Copilot

- [Bahagian Alatan](./12-tooling/README.md) Bahagian alatan ditambahkan.
- [MCP dalam aplikasi Copilot](./12-tooling/01-copilot-app/README.md)

## 16 Jun 2026

### Penyelarasan Spesifikasi MCP dan Pengesahan Sampel

Mengesahkan kurikulum berdasarkan **Spesifikasi MCP 2025-11-25** semasa dan SDK rasmi terkini, kemudian membetulkan rujukan spesifikasi lapuk yang masih ada serta mengesahkan bahawa sampel teras masih boleh dibina dan dijalankan.

#### Pembetulan Versi Spesifikasi (2025-06-18 / 2025-03-26 → 2025-11-25)

Mengemas kini kandungan bahasa Inggeris yang masih menyatakan semakan spesifikasi lama sebagai *piawaian/semasa* terkini, dan menghalakan semula pautan kepada laluan spesifikasi kanonik: `modelcontextprotocol.io` laluan spesifikasi:
- **05-AdvancedTopics/mcp-security/README.md**: Mengemas kini sepanduk "Piawaian Semasa", pengenalan, tajuk prinsip teras keselamatan, tajuk keperluan mandatori, bahagian Microsoft Entra ID, pautan Rujukan & Sumber dan notis keselamatan penutup (8 rujukan) kepada 2025-11-25
- **05-AdvancedTopics/mcp-transport/README.md**: Mengemas kini pautan spesifikasi Sumber Tambahan dan sepanduk "Piawaian Semasa" kepada 2025-11-25
- **05-AdvancedTopics/mcp-realtimesearch/README.md**: Menggantikan pautan `2025-03-26` security-and-trust yang lapuk dengan halaman amalan terbaik keselamatan 2025-11-25 semasa
- **03-GettingStarted/14-sampling/README.md**: Mengemas kini pautan dokumentasi rasmi sampling kepada 2025-11-25
- **03-GettingStarted/05-stdio-server/README.md**: Mengemas kini rujukan "spesifikasi MCP semasa" dalam bentuk masa kini dan pautan spesifikasi Sumber Tambahan kepada 2025-11-25 (Nota sejarah tentang penamatan SSE dikekalkan demi ketepatan)

#### Pengesahan Sampel dengan SDK Semasa

- **TypeScript (03-GettingStarted/01-first-server/solution/typescript)**: `npm install` diselesaikan `@modelcontextprotocol/sdk@1.29.0`; `tsc --noEmit` lulus tanpa ralat jenis — API sedia ada `McpServer`/`StdioServerTransport` kekal sah
- **Python (03-GettingStarted/01-first-server/solution/python)**: Disahkan dalam persekitaran `.venv` terasing dengan `mcp[cli]` (1.27.2); `py_compile` lulus dan `FastMCP.list_tools()` mengembalikan nilai `add` serta `subtract` alat dengan betul
- Mengesahkan bahawa semua julat versi sampel `@modelcontextprotocol/sdk` diselesaikan (`>=1.26.0` / `^1.26.0` / `^1.27.0`) dengan lancar kepada `1.29.0` semasa tanpa perubahan API yang memecahkan keserasian

#### Penyelarasan Pin Kebergantungan (menutup jurang versi)

Menaik taraf pin SDK yang lapuk supaya setiap sampel menjejaki keluaran MCP semasa, selaras dengan konvensyen seluruh repositori:
- **03-GettingStarted/05-stdio-server/solution/typescript/package.json**: Menaik taraf `@modelcontextprotocol/sdk` daripada `^1.8.0` → `>=1.26.0` dan mengemas kini keterangan pakej lapuk kepada `"updated for MCP 2025-06-18"` perihalan pakej kepada `"aligned with MCP Specification 2025-11-25"`
- **10-StreamliningAIWorkflows.../lab3/code/weather_mcp/pyproject.toml** dan **lab4/code/github_mcp_server/pyproject.toml**: Menaik taraf pin tepat `mcp==1.23.0` → `mcp>=1.26.0`; menjana semula kedua-dua `uv.lock` fail (`uv lock`) supaya fail kunci diselesaikan kepada versi semasa `mcp 1.27.2` dan kekal segerak dengan manifes

#### Analisis Jurang Kurikulum — Liputan Ciri Spesifikasi Terkini

Mengesahkan bahawa kurikulum sudah merangkumi semua primitif yang diperkenalkan/dan dikembangkan dalam MCP 2025-11-25, jadi tiada jurang kandungan yang tinggal:
- **Sampling**: Pelajaran 03-GettingStarted/14-sampling serta 05-AdvancedTopics/mcp-sampling
- **Elicitation (termasuk mod URL)**: Didokumenkan dalam 01-CoreConcepts dan 05-AdvancedTopics/mcp-protocol-features
- **Roots**: Didokumenkan dalam 00-Introduction, 01-CoreConcepts dan 05-AdvancedTopics/mcp-root-contexts
- **Tasks (operasi percubaan yang berjalan lama)**: Didokumenkan dalam 01-CoreConcepts dan 05-AdvancedTopics/mcp-protocol-features
- **Anotasi Alat** (`readOnlyHint` / `destructiveHint`): Didokumenkan dalam 01-CoreConcepts dan 05-AdvancedTopics/mcp-protocol-features

### Pengukuhan Keselamatan dan Pemulihan Kerentanan Kebergantungan

Menjalankan pemeriksaan keselamatan penuh terhadap setiap manifes kebergantungan dan kod sumber sampel, kemudian memulihkan semua nasihat npm yang dilaporkan serta satu penemuan pada peringkat kod. Selepas pemulihan, `npm audit` laporan menunjukkan **0 kerentanan** dalam setiap direktori yang diaudit.

#### Kerentanan Kebergantungan npm (transitif) — Dibetulkan

Mengaudit kesemua 15 `package-lock.json` fail yang dikomit. Kerentanan terhad kepada kebergantungan transitif yang dibawa masuk oleh alat pembangunan MCP Inspector, klien OpenAI dan MCP SDK; semuanya kini telah diselesaikan tanpa menjejaskan sampel:
- **10-StreamliningAIWorkflows.../lab4/code/github_mcp_server/inspector** dan **lab3/code/weather_mcp/inspector**: Dinaik taraf `@modelcontextprotocol/inspector` (`0.16.6` / `0.14.1` → `0.22.0`), yang mengosongkan `ajv`, `brace-expansion`, `diff`, `path-to-regexp` dan `ws` amaran. Menambah `overrides` yang memaksa versi yang telah ditampal bagi `shell-quote@1.8.4` untuk menghapuskan amaran kritikal selebihnya yang dibawa oleh `concurrently`; menjana semula kedua-dua fail kunci (kini 0 kerentanan)
- **03-GettingStarted/samples/typescript**: `npm audit fix` transitif yang `qs` (sederhana) kepada keluaran yang telah ditampal
- **03-GettingStarted/samples/javascript**: `npm audit fix` transitif yang `hono` (sederhana) kepada keluaran yang telah ditampal
- **03-GettingStarted/03-llm-client/solution/typescript**: `npm audit fix` transitif yang `form-data` (tinggi) kepada keluaran yang telah ditampal
- **03-GettingStarted/11-simple-auth/solution/typescript**: Menjana `package-lock.json` supaya projek boleh dihasilkan semula dan diaudit (0 kerentanan)

#### Pembaikan Keselamatan pada Peringkat Kod (OWASP A03: Suntikan)

- **10-StreamliningAIWorkflows.../lab4/code/github_mcp_server/src/server.py**: Mengalih keluar `shell=True` daripada `open_in_vscode` alat `subprocess.run(["start", "", vscode_path, folder_path], shell=True)` yang sebelumnya membenarkan aksara meta shell dalam laluan folder ditafsirkan oleh `cmd.exe` (vektor suntikan perintah). Kini ia melancarkan `Code.exe` terus dengan folder sebagai argumen — tanpa shell — yang setara dari segi fungsi dan selamat

#### Audit Kebergantungan Python

- Mengaudit setiap set keperluan Python menggunakan `pip-audit`. `05-AdvancedTopics` dan `03-GettingStarted/samples/python` melaporkan **tiada kerentanan yang diketahui** (julat `mcp` / `httpx` / `pydantic` / `python-dotenv` diselesaikan kepada keluaran tampalan semasa)
- **09-CaseStudy/docs-mcp/solution/python/requirements.txt**: `pip-audit` menandakan kebergantungan transitif **`werkzeug` 3.1.1** dengan tiga amaran DoS nama peranti Windows — `safe_join` — `CVE-2025-66221`, `CVE-2026-21860`, dan `CVE-2026-27199` (semuanya telah dibaiki dalam 3.1.6). Menambah pin keselamatan yang jelas `werkzeug>=3.1.6` supaya keluaran yang telah ditampal digunakan; mengesahkan kekangan itu diselesaikan dengan bersih menggunakan `chainlit` / `mcp` / `semantic-kernel` tindanan

### Penjenamaan Semula Nama Produk

Mengemas kini semua kandungan kurikulum agar mencerminkan penjenamaan semula produk Microsoft:

#### Azure AI Foundry → Microsoft Foundry
- **SUPPORT.md**: Mengemas kini pautan komuniti Discord
- **AGENTS.md**: Mengemas kini rujukan pelayan Discord
- **README.md**: Mengemas kini rujukan ekosistem teknologi
- **study_guide.md**: Mengemas kini rujukan kajian kes
- **05-AdvancedTopics/README.md**: Mengemas kini tajuk dan perihalan Modul 5.13
- **05-AdvancedTopics/mcp-integration/README.md**: Mengemas kini pengepala bahagian dan perihalan
- **05-AdvancedTopics/mcp-foundry-agent-integration/README.md**: Mengemas kini tajuk penuh modul dan kandungan
- **05-AdvancedTopics/mcp-security-entra/README.md**: Mengemas kini pautan rujuk silang
- **07-LessonsfromEarlyAdoption/README.md**: Mengemas kini rujukan kajian kes
- **07-LessonsfromEarlyAdoption/microsoft-mcp-servers.md**: Mengemas kini pengepala, lencana dan keupayaan Bahagian 9
- **08-BestPractices/README.md**: Mengemas kini pautan komuniti Discord
- **09-CaseStudy/docs-mcp/solution/scenario3/README.md**: Mengemas kini rujukan saluran Discord
- **09-CaseStudy/docs-mcp/solution/python/README.md**: Mengemas kini rujukan penggunaan model
- **11-MCPServerHandsOnLabs/00-Introduction/README.md**: Mengemas kini jadual Perkhidmatan AI
- **11-MCPServerHandsOnLabs/03-Setup/README.md**: Mengemas kini rujukan sumber

#### AI Toolkit / AITK → Sambungan Microsoft Foundry Toolkit untuk VS Code
- **README.md**: Mengemas kini rujukan kurikulum utama
- **10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/README.md**: Mengemas kini tajuk modul, gambaran keseluruhan dan semua pengepala modul
- **10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab1/README.md**: Mengemas kini tajuk, objektif pembelajaran, arahan persediaan dan sumber
- **10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab2/README.md**: Mengemas kini tajuk, objektif pembelajaran, jadual hos MCP dan rujuk silang
- **10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab3/README.md**: Mengemas kini tajuk, lencana, prasyarat dan sumber
- **10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab3/code/weather_mcp/README.md**: Mengemas kini rujukan Agent Builder dan pautan maklum balas
- **10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab4/README.md**: Mengemas kini prasyarat dan rujukan sambungan

---

## 11 April 2026

### Pelajaran Baharu, Pembaikan Dokumentasi dan Kemas Kini Kebergantungan

#### Kandungan Kurikulum Baharu Ditambah

**Modul 05 - Topik Lanjutan**
- **Pelajaran 5.17: Penaakulan Berbilang Ejen Adversarial dengan MCP** (`05-AdvancedTopics/mcp-adversarial-agents/README.md`): Panduan komprehensif baharu yang merangkumi corak perdebatan adversarial untuk sistem berbilang ejen
  - Rajah seni bina Mermaid: dua ejen → pelayan MCP kongsi → transkrip perdebatan → pengadil → keputusan
  - Pelayan alat MCP kongsi (`web_search` + `run_python`) dilaksanakan dalam Python dan TypeScript
  - Arahan sistem yang bertentangan (MENYOKONG / MENENTANG / Pengadil) dengan keperluan penggunaan alat yang jelas
  - Penyelaras perdebatan dalam Python, TypeScript dan C# mengurus pusingan dan menghala hujah
  - Pendawaian `ClientSession` untuk penyelaras kepada panggilan alat sebenar
  - Jadual kes penggunaan (pengesanan halusinasi, pemodelan ancaman, semakan reka bentuk API, pengesahan fakta, pemilihan teknologi)
  - Pertimbangan keselamatan: pelaksanaan dalam kotak pasir, pengesahan panggilan alat, pengehadan kadar, pengelogan audit
  - Latihan berstruktur dengan tiga senario praktikal (semakan kod, keputusan seni bina, penyederhanaan kandungan)

#### Pembaikan Dokumentasi

**Modul 03 - Bermula**
- **05-stdio-server/README.md**: Membaiki contoh pelayan stdio TypeScript yang tidak lengkap — menambah instansiasi pengangkutan yang hilang (`new StdioServerTransport()`) serta `server.connect(transport)` panggilan agar sepadan dengan contoh Python dan .NET dalam bahagian yang sama
- **14-sampling/README.md**: Membaiki kesilapan taip — membetulkan `"Sampling is an davanced features"` → `"Sampling is an advanced feature"`

#### Kemas Kini Kurikulum

**README.md Utama**
- Menambah entri 5.17 (Penaakulan Berbilang Ejen Adversarial dengan MCP) pada jadual kurikulum dengan pautan terus ke pelajaran baharu

**05-AdvancedTopics/README.md**
- Menambah baris Pelajaran 5.17 pada jadual pelajaran

**study_guide.md**
- Menambah topik Penaakulan Berbilang Ejen Adversarial pada peta minda dan huraian teks Topik Lanjutan

#### Pembaikan Kod dan Keselamatan

**Modul 05 - Ejen Adversarial (`mcp-adversarial-agents`)**
- **Pembaikan keselamatan — suntikan perintah**: Menggantikan `execSync` interpolasi shell dengan `execFile` + `promisify` dalam alat TypeScript `run_python` sekali gus menghapuskan permukaan suntikan perintah (Kod yang dikawal LLM kini dihantar sebagai elemen argv literal tanpa melibatkan shell)
- **Pendawaian gelung alat MCP**: Mengemas kini penyelaras perdebatan Python supaya menggunakan `AsyncAnthropic` klien (menggantikan penyegerakan yang menyekat `Anthropic`), menghantar `ClientSession` secara langsung kepada setiap giliran ejen, mendapatkan definisi alat melalui `session.list_tools()` setiap giliran dan menghantar `tool_use` blok melalui `session.call_tool()` dalam satu gelung sehingga model mengeluarkan respons teks akhir

#### Kemas Kini Kebergantungan

- Menaik taraf `hono` kepada 4.12.12 merentas berbilang pakej (03-GettingStarted, 04-PracticalImplementation, 10-StreamliningAIWorkflows)
- Menaik taraf `@hono/node-server` daripada 1.19.11 kepada 1.19.13 dalam pakej TypeScript
- Menaik taraf `cryptography` daripada 46.0.5 kepada 46.0.7 dalam pakej Python (makmal 3 dan 4 dalam 10-StreamliningAIWorkflows)
- Menaik taraf `lodash` daripada 4.17.23 kepada 4.18.1 dalam pemeriksa 10-StreamliningAIWorkflows

#### Terjemahan

- Menyegerakkan terjemahan untuk lebih 48 bahasa dengan perubahan sumber terkini (kemas kini i18n)

---

## 5 Februari 2026

### Pengesahan Seluruh Repositori dan Penambahbaikan Navigasi

#### Kandungan Kurikulum Baharu Ditambah

**Modul 03 - Bermula**
- **12-mcp-hosts/README.md**: Panduan komprehensif baharu untuk menyediakan hos MCP
  - Contoh konfigurasi Claude Desktop, VS Code, Cursor, Cline, Windsurf
  - Templat konfigurasi JSON untuk semua hos utama
  - Jadual perbandingan jenis pengangkutan (stdio, SSE/HTTP, WebSocket)
  - Menyelesaikan masalah sambungan yang lazim
  - Amalan terbaik keselamatan untuk konfigurasi hos

- **13-mcp-inspector/README.md**: Panduan penyahpepijatan baharu untuk MCP Inspector
  - Kaedah pemasangan (npx, npm global, daripada sumber)
  - Menyambung ke pelayan melalui stdio dan HTTP/SSE
  - Menguji aliran kerja alat, sumber dan gesaan
  - Penyepaduan VS Code dengan MCP Inspector
  - Senario penyahpepijatan lazim berserta penyelesaian

**Modul 04 - Pelaksanaan Praktikal**
- **pagination/README.md**: Panduan pelaksanaan penomboran halaman baharu
  - Corak penomboran halaman berasaskan kursor dalam Python, TypeScript, Java
  - Pengendalian penomboran halaman di pihak klien
  - Strategi reka bentuk kursor (legap berbanding berstruktur)
  - Syor pengoptimuman prestasi

**Modul 05 - Topik Lanjutan**
- **mcp-protocol-features/README.md**: Kupasan mendalam ciri protokol baharu
  - Pelaksanaan pemberitahuan kemajuan
  - Corak pembatalan permintaan
  - Templat sumber dengan corak URI
  - Pengurusan kitar hayat pelayan
  - Kawalan aras pengelogan
  - Corak pengendalian ralat dengan kod JSON-RPC

#### Pembaikan Navigasi (Lebih 24 fail dikemas kini)

**README Modul Utama**
 Kini memautkan kepada pelajaran pertama DAN modul seterusnya

**Fail Sokongan 02-Security**
- Kelima-lima dokumen keselamatan tambahan kini mempunyai navigasi "Seterusnya":

**Fail 09-CaseStudy**
- Semua fail kajian kes kini mempunyai navigasi berurutan:

**Makmal 10-StreamliningAI**
Menambah bahagian What's Next pada gambaran keseluruhan Modul 10 dan Modul 11

#### Pembaikan Kod dan Kandungan

**Kemas Kini SDK dan Kebergantungan**
Membaiki versi openai yang kosong kepada `^4.95.0`
Mengemas kini SDK daripada `^1.8.0` kepada `>=1.26.0`
Mengemas kini pin versi mcp kepada `>=1.26.0`

**Pembaikan Kod**
Membaiki model yang tidak sah `gpt-4o-mini` kepada `gpt-4.1-mini`

**Pembaikan Kandungan**
Membaiki pautan yang rosak `READMEmd` → `README.md`, membaiki pengepala kurikulum `Module 1-3` → `Module 0-3`, membaiki laluan peka huruf besar-kecil
Mengalih keluar kandungan Kajian Kes 5 pendua yang rosak

**Penambahbaikan Panduan untuk Pemula**
Menambah pengenalan, objektif pembelajaran dan prasyarat yang sesuai untuk pemula

#### Kemas Kini Kurikulum

**README.md Utama**
- Menambah entri 3.12 (Hos MCP), 3.13 (MCP Inspector), 4.1 (Penomboran halaman), 5.16 (Ciri Protokol) pada jadual kurikulum

**README Modul**
Menambah pelajaran 12 dan 13 pada senarai pelajaran
Menambah bahagian Panduan Praktikal dengan pautan penomboran halaman
Menambah pelajaran 5.15 (Pengangkutan Tersuai) dan 5.16 (Ciri Protokol)

**study_guide.md**
- Mengemas kini peta minda dengan semua topik baharu: Persediaan Hos MCP, MCP Inspector, Strategi Penomboran Halaman, Kupasan Mendalam Ciri Protokol

## 28 Jan 2026

### Semakan Pematuhan Spesifikasi MCP 2025-11-25

#### Penambahbaikan Konsep Teras (01-CoreConcepts/)
- **Primitif Klien Baharu - Roots**: Menambah dokumentasi komprehensif tentang primitif klien Roots, yang membolehkan pelayan memahami sempadan sistem fail dan kebenaran akses
- **Anotasi Alat**: Menambah dokumentasi tentang anotasi tingkah laku alat (`readOnlyHint`, `destructiveHint`) untuk membuat keputusan pelaksanaan alat yang lebih baik
- **Panggilan Alat dalam Sampling**: Mengemas kini dokumentasi Sampling supaya merangkumi `tools` dan `toolChoice` parameter untuk pemanggilan alat dipacu model semasa permintaan pensampelan
- **Elicitation Mod URL**: Menambah dokumentasi tentang elicitation berasaskan URL untuk interaksi web luaran yang dimulakan pelayan
- **Tugas (Eksperimental)**: Menambahkan bahagian baharu yang mendokumentasikan ciri Tasks eksperimental untuk pembungkus pelaksanaan tahan lama dan pengambilan hasil tertangguh
- **Sokongan Ikon**: Memaklumkan bahawa alat, sumber, templat sumber dan gesaan kini boleh menyertakan ikon sebagai metadata tambahan

#### Kemas Kini Dokumentasi
- **README.md**: Menambahkan rujukan versi MCP Specification 2025-11-25 dan penjelasan tentang pemversian berdasarkan tarikh
- **study_guide.md**: Mengemas kini peta kurikulum untuk menyertakan Tasks dan Tool Annotations dalam bahagian Konsep Teras; mengemas kini cap masa dokumen

#### Pengesahan Pematuhan Spesifikasi
- **Versi Protokol**: Mengesahkan bahawa semua rujukan dokumentasi merujuk MCP Specification 2025-11-25 yang terkini
- **Penjajaran Seni Bina**: Mengesahkan seni bina dua lapisan (Lapisan Data + Lapisan Pengangkutan) ketepatan dokumentasi
- **Dokumentasi Primitif**: Mengesahkan primitif pelayan (Sumber, Gesaan, Alat) serta primitif klien (Pensampelan, Pencetusan, Pengelogan, Roots)
- **Mekanisme Pengangkutan**: Mengesahkan ketepatan dokumentasi pengangkutan STDIO dan Streamable HTTP
- **Panduan Keselamatan**: Mengesahkan penjajaran dengan dokumentasi Amalan Terbaik Keselamatan MCP terkini

#### Ciri Utama MCP 2025-11-25 yang Didokumentasikan
- **Penemuan OpenID Connect**: Penemuan pelayan pengesahan melalui OIDC
- **Dokumen Metadata ID Klien OAuth**: Mekanisme pendaftaran klien yang disyorkan
- **JSON Schema 2020-12**: Dialek lalai untuk takrif skema MCP
- **Sistem Peringkat SDK**: Memformalkan keperluan bagi sokongan dan penyelenggaraan ciri SDK
- **Struktur Tadbir Urus**: Memformalkan Kumpulan Kerja dan Kumpulan Minat dalam tadbir urus MCP

### Kemas Kini Utama Dokumentasi Keselamatan (02-Security/)

#### Bengkel Sidang Kemuncak Keselamatan MCP (Sherpa) Integrasi
- **Sumber Latihan Amali Baharu**: Menambahkan integrasi menyeluruh dengan [Bengkel Sidang Kemuncak Keselamatan MCP (Sherpa)](https://azure-samples.github.io/sherpa/) di seluruh dokumentasi keselamatan
- **Liputan Laluan Ekspedisi**: Mendokumentasikan kemajuan lengkap dari kem ke kem, dari Base Camp hingga Summit
- **Penjajaran OWASP**: Semua panduan keselamatan kini dipadankan dengan risiko dalam OWASP MCP Azure Security Guide

#### Integrasi OWASP MCP Top 10
- **Bahagian Baharu**: Menambahkan jadual Risiko Keselamatan OWASP MCP Top 10 berserta mitigasi Azure ke README Keselamatan utama
- **Dokumentasi Berasaskan Risiko**: Mengemas kini mcp-security-controls-2025.md dengan rujukan risiko OWASP MCP bagi setiap domain keselamatan
- **Seni Bina Rujukan**: Memautkan seni bina rujukan dan corak pelaksanaan OWASP MCP Azure Security Guide

#### Fail Keselamatan yang Dikemas Kini
- **README.md**: Menambahkan gambaran keseluruhan Bengkel Sherpa, jadual laluan ekspedisi, ringkasan risiko OWASP MCP Top 10 dan bahagian latihan amali
- **mcp-security-controls-2025.md**: Mengemas kini pengepala kepada Februari 2026, menambahkan rujukan risiko OWASP (MCP01-MCP08), membetulkan ketidakselarasan versi spesifikasi
- **mcp-security-best-practices-2025.md**: Menambahkan bahagian sumber Sherpa dan OWASP, mengemas kini cap masa
- **mcp-best-practices.md**: Menambahkan bahagian latihan amali dengan pautan Sherpa dan OWASP
- **azure-content-safety-implementation.md**: Menambahkan rujukan OWASP MCP06, penjajaran Sherpa Camp 3 dan bahagian sumber tambahan

#### Pautan Sumber Baharu Ditambahkan
- [Bengkel Sidang Kemuncak Keselamatan MCP (Sherpa)](https://azure-samples.github.io/sherpa/)
- [OWASP MCP Azure Security Guide](https://microsoft.github.io/mcp-azure-security-guide/)
- [OWASP MCP Top 10](https://owasp.org/www-project-mcp-top-10/)
- Halaman risiko OWASP MCP individu (MCP01-MCP10)

### Penjajaran MCP Specification 2025-11-25 di Seluruh Kurikulum

#### Modul 03 - Bermula
- **Dokumentasi SDK**: Menambahkan Go SDK ke senarai SDK rasmi; mengemas kini semua rujukan SDK agar sejajar dengan MCP Specification 2025-11-25
- **Penjelasan Pengangkutan**: Mengemas kini penerangan pengangkutan STDIO dan HTTP Streaming dengan rujukan spesifikasi yang jelas

#### Modul 04 - Pelaksanaan Praktikal
- **Kemas Kini SDK**: Menambahkan Go SDK; mengemas kini senarai SDK dengan rujukan versi spesifikasi
- **Spesifikasi Pengesahan**: Mengemas kini pautan spesifikasi Pengesahan MCP kepada versi 2025-11-25 yang terkini

#### Modul 05 - Topik Lanjutan
- **Ciri Baharu**: Menambahkan nota tentang ciri baharu MCP Specification 2025-11-25 (Tasks, Tool Annotations, Pencetusan URL Mode, Roots)
- **Sumber Keselamatan**: Menambahkan pautan OWASP MCP Top 10 dan bengkel Sherpa pada rujukan tambahan

#### Modul 06 - Sumbangan Komuniti
- **Senarai SDK**: Menambahkan Swift dan Rust SDK; mengemas kini pautan spesifikasi kepada 2025-11-25
- **Rujukan Spesifikasi**: Mengemas kini pautan MCP Specification kepada URL spesifikasi langsung

#### Modul 07 - Pengajaran daripada Penerimaan Awal
- **Kemas Kini Sumber**: Menambahkan pautan MCP Specification 2025-11-25 dan OWASP MCP Top 10 pada sumber tambahan

#### Modul 08 - Amalan Terbaik
- **Versi Spesifikasi**: Mengemas kini rujukan MCP Specification kepada 2025-11-25
- **Sumber Keselamatan**: Menambahkan OWASP MCP Top 10 dan bengkel Sherpa pada rujukan tambahan

#### Modul 10 - Memperkemas Aliran Kerja AI
- **Kemas Kini Lencana**: Menukar lencana versi MCP daripada versi SDK (1.9.3) kepada versi spesifikasi (2025-11-25)
- **Pautan Sumber**: Mengemas kini pautan MCP Specification; menambahkan OWASP MCP Top 10

#### Modul 11 - Makmal Amali Pelayan MCP
- **Rujukan Spesifikasi**: Mengemas kini pautan MCP Specification kepada versi 2025-11-25
- **Sumber Keselamatan**: Menambahkan OWASP MCP Top 10 pada sumber rasmi

## 18 Disember 2025

### Kemas Kini Dokumentasi Keselamatan - MCP Specification 2025-11-25

#### Amalan Terbaik Keselamatan MCP (02-Security/mcp-best-practices.md) - Kemas Kini Versi Spesifikasi
- **Kemas Kini Versi Protokol**: Dikemas kini untuk merujuk MCP Specification 2025-11-25 yang terkini (dikeluarkan pada 25 November 2025)
  - Mengemas kini semua rujukan versi spesifikasi daripada 2025-06-18 kepada 2025-11-25
  - Mengemas kini rujukan tarikh dokumen daripada 18 Ogos 2025 kepada 18 Disember 2025
  - Mengesahkan semua URL spesifikasi menuju ke dokumentasi semasa
- **Pengesahan Kandungan**: Pengesahan menyeluruh amalan terbaik keselamatan berdasarkan piawaian terkini
  - **Penyelesaian Keselamatan Microsoft**: Mengesahkan istilah dan pautan semasa untuk Prompt Shields (sebelum ini "Pengesanan risiko jailbreak"), Azure Content Safety, Microsoft Entra ID dan Azure Key Vault
  - **Keselamatan OAuth 2.1**: Mengesahkan penjajaran dengan amalan terbaik keselamatan OAuth terkini
  - **Piawaian OWASP**: Mengesahkan rujukan OWASP Top 10 for LLMs masih terkini
  - **Perkhidmatan Azure**: Mengesahkan semua pautan dokumentasi Microsoft Azure dan amalan terbaik
- **Penjajaran Piawaian**: Mengesahkan semua piawaian keselamatan yang dirujuk adalah terkini
  - Rangka Kerja Pengurusan Risiko AI NIST
  - ISO 27001:2022
  - Amalan Terbaik Keselamatan OAuth 2.1
  - Rangka kerja keselamatan dan pematuhan Azure
- **Sumber Pelaksanaan**: Mengesahkan semua pautan dan sumber panduan pelaksanaan
  - Corak pengesahan Azure API Management
  - Panduan integrasi Microsoft Entra ID
  - Pengurusan rahsia Azure Key Vault
  - Saluran paip dan penyelesaian pemantauan DevSecOps

### Jaminan Kualiti Dokumentasi
- **Pematuhan Spesifikasi**: Memastikan semua keperluan keselamatan MCP mandatori (MESTI/TIDAK BOLEH) selaras dengan spesifikasi terkini
- **Kekinian Sumber**: Mengesahkan semua pautan luaran ke dokumentasi Microsoft, piawaian keselamatan dan panduan pelaksanaan
- **Liputan Amalan Terbaik**: Mengesahkan liputan menyeluruh pengesahan, kebenaran, ancaman khusus AI, keselamatan rantaian bekalan dan corak perusahaan

## 6 Oktober 2025

### Pengembangan Bahagian Bermula – Penggunaan Pelayan Lanjutan & Pengesahan Ringkas

#### Penggunaan Pelayan Lanjutan (03-GettingStarted/10-advanced)
- **Bab Baharu Ditambahkan**: Memperkenalkan panduan menyeluruh tentang penggunaan pelayan MCP lanjutan, merangkumi seni bina pelayan biasa dan aras rendah.
  - **Pelayan Biasa berbanding Aras Rendah**: Perbandingan terperinci dan contoh kod dalam Python dan TypeScript untuk kedua-dua pendekatan.
  - **Reka Bentuk Berasaskan Pengendali**: Penerangan tentang alat berasaskan pengendali/sumber/pengurusan gesaan untuk pelaksanaan pelayan yang boleh diskala dan fleksibel.
  - **Corak Praktikal**: Senario dunia sebenar yang menunjukkan manfaat corak pelayan aras rendah untuk ciri dan seni bina lanjutan.

#### Pengesahan Ringkas (03-GettingStarted/11-simple-auth)
- **Bab Baharu Ditambahkan**: Panduan langkah demi langkah untuk melaksanakan pengesahan ringkas dalam pelayan MCP.
  - **Konsep Pengesahan**: Penerangan jelas tentang perbezaan pengesahan dengan kebenaran serta pengendalian kelayakan.
  - **Pelaksanaan Pengesahan Asas**: Corak pengesahan berasaskan perisian perantara dalam Python (Starlette) dan TypeScript (Express), berserta contoh kod.
  - **Peralihan kepada Keselamatan Lanjutan**: Panduan untuk bermula dengan pengesahan ringkas dan beralih kepada OAuth 2.1 dan RBAC, berserta rujukan kepada modul keselamatan lanjutan.

Penambahan ini menyediakan panduan praktikal dan amali untuk membina pelaksanaan pelayan MCP yang lebih mantap, selamat dan fleksibel, serta menghubungkan konsep asas dengan corak pengeluaran lanjutan.

## 29 September 2025

### Makmal Integrasi Pangkalan Data Pelayan MCP - Laluan Pembelajaran Amali Menyeluruh

#### 11-MCPServerHandsOnLabs - Kurikulum Integrasi Pangkalan Data Lengkap Baharu
- **Laluan Pembelajaran Lengkap 13 Makmal**: Menambahkan kurikulum amali menyeluruh untuk membina pelayan MCP sedia pengeluaran dengan integrasi pangkalan data PostgreSQL
  - **Pelaksanaan Dunia Sebenar**: Kes penggunaan analitik Zava Retail yang menunjukkan corak bertaraf perusahaan
  - **Kemajuan Pembelajaran Berstruktur**:
    - **Makmal 00-03: Asas** - Pengenalan, Seni Bina Teras, Keselamatan & Berbilang Penyewa, Persediaan Persekitaran
    - **Makmal 04-06: Membina Pelayan MCP** - Reka Bentuk & Skema Pangkalan Data, Pelaksanaan Pelayan MCP, Pembangunan Alat  
    - **Makmal 07-09: Ciri Lanjutan** - Integrasi Carian Semantik, Pengujian & Penyahpepijatan, Integrasi VS Code
    - **Makmal 10-12: Pengeluaran & Amalan Terbaik** - Strategi Pelaksanaan, Pemantauan & Kebolehcerapan, Amalan Terbaik & Pengoptimuman
  - **Teknologi Perusahaan**: Rangka kerja FastMCP, PostgreSQL dengan pgvector, benaman Azure OpenAI, Azure Container Apps, Application Insights
  - **Ciri Lanjutan**: Keselamatan Peringkat Baris (RLS), carian semantik, akses data berbilang penyewa, benaman vektor, pemantauan masa nyata

#### Pemiawaian Istilah - Penukaran Modul kepada Makmal
- **Kemas Kini Dokumentasi Menyeluruh**: Mengemas kini semua fail README dalam 11-MCPServerHandsOnLabs secara sistematik supaya menggunakan istilah "Makmal" dan bukannya "Modul"
  - **Pengepala Bahagian**: Mengemas kini "Perkara yang Diliputi Modul Ini" kepada "Perkara yang Diliputi Makmal Ini" di kesemua 13 makmal
  - **Penerangan Kandungan**: Menukar "Modul ini menyediakan..." kepada "Makmal ini menyediakan..." di seluruh dokumentasi
  - **Objektif Pembelajaran**: Mengemas kini "Pada akhir modul ini..." kepada "Pada akhir makmal ini..." 
  - **Pautan Navigasi**: Menukar semua rujukan "Modul XX:" kepada "Makmal XX:" dalam rujukan silang dan navigasi
  - **Penjejakan Penyelesaian**: Mengemas kini "Selepas melengkapkan modul ini..." kepada "Selepas melengkapkan makmal ini..."
  - **Mengekalkan Rujukan Teknikal**: Mengekalkan rujukan modul Python dalam fail konfigurasi (contohnya, `"module": "mcp_server.main"`)

#### Penambahbaikan Panduan Belajar (study_guide.md)
- **Peta Kurikulum Visual**: Menambahkan bahagian "11. Makmal Integrasi Pangkalan Data" yang baharu dengan visualisasi struktur makmal yang menyeluruh
- **Struktur Repositori**: Dikemas kini daripada sepuluh kepada sebelas bahagian utama dengan penerangan terperinci 11-MCPServerHandsOnLabs
- **Panduan Laluan Pembelajaran**: Arahan navigasi dipertingkatkan untuk merangkumi bahagian 00-11
- **Liputan Teknologi**: Menambahkan butiran integrasi FastMCP, PostgreSQL dan perkhidmatan Azure
- **Hasil Pembelajaran**: Menekankan pembangunan pelayan sedia pengeluaran, corak integrasi pangkalan data dan keselamatan perusahaan

#### Penambahbaikan Struktur README Utama
- **Istilah Berasaskan Makmal**: Mengemas kini README.md utama dalam 11-MCPServerHandsOnLabs supaya menggunakan struktur "Makmal" secara konsisten
- **Penyusunan Laluan Pembelajaran**: Kemajuan yang jelas daripada konsep asas, melalui pelaksanaan lanjutan, hingga pelaksanaan pengeluaran
- **Fokus Dunia Sebenar**: Penekanan pada pembelajaran praktikal dan amali dengan corak serta teknologi bertaraf perusahaan

### Penambahbaikan Kualiti & Konsistensi Dokumentasi
- **Penekanan pada Pembelajaran Amali**: Memperkukuh pendekatan praktikal berasaskan makmal di seluruh dokumentasi
- **Fokus pada Corak Perusahaan**: Menonjolkan pelaksanaan sedia pengeluaran dan pertimbangan keselamatan perusahaan
- **Integrasi Teknologi**: Liputan menyeluruh perkhidmatan Azure moden dan corak integrasi AI
- **Kemajuan Pembelajaran**: Laluan yang jelas dan berstruktur daripada konsep asas hingga pelaksanaan pengeluaran

## 26 September 2025

### Penambahbaikan Kajian Kes - Integrasi GitHub MCP Registry

#### Kajian Kes (09-CaseStudy/) - Fokus Pembangunan Ekosistem
- **README.md**: Pengembangan besar dengan kajian kes GitHub MCP Registry yang menyeluruh
  - **Kajian Kes GitHub MCP Registry**: Kajian kes baharu yang menyeluruh tentang pelancaran GitHub MCP Registry pada September 2025
    - **Analisis Masalah**: Pemeriksaan terperinci tentang cabaran penemuan dan pelaksanaan pelayan MCP yang berpecah-pecah
    - **Seni B bina Penyelesaian**: Pendekatan pendaftaran berpusat GitHub dengan pemasangan VS Code sekali klik
    - **Impak Perniagaan**: Penambahbaikan yang boleh diukur dalam penerimaan pembangun dan produktiviti
    - **Nilai Strategik**: Fokus pada pelaksanaan ejen modular dan kebolehoperasian merentas alat
    - **Pembangunan Ekosistem**: Meletakkan platform ini sebagai asas untuk integrasi beragensi
  - **Struktur Kajian Kes Dipertingkatkan**: Mengemas kini ketujuh-tujuh kajian kes dengan pemformatan konsisten dan penerangan menyeluruh
    - Ejen Perjalanan Azure AI: Penekanan pada orkestrasi berbilang ejen
    - Integrasi Azure DevOps: Fokus automasi aliran kerja
    - Pengambilan Dokumentasi Masa Nyata: Pelaksanaan klien konsol Python
    - Penjana Pelan Pengajian Interaktif: Aplikasi web perbualan Chainlit
    - In-Editor Documentation: VS Code and GitHub Copilot integration
    - Azure API Management: Enterprise API integration patterns
    - GitHub MCP Registry: Ecosystem development and community platform
  - **Kesimpulan Menyeluruh**: Bahagian kesimpulan yang ditulis semula, menonjolkan tujuh kajian kes merangkumi pelbagai dimensi pelaksanaan MCP
    - Integrasi Perusahaan, Orkestrasi Berbilang Ejen, Produktiviti Pembangun
    - Pembangunan Ekosistem, Pengkategorian Aplikasi Pendidikan
    - Wawasan yang dipertingkat tentang corak seni bina, strategi pelaksanaan dan amalan terbaik
    - Penekanan pada MCP sebagai protokol matang yang sedia untuk pengeluaran

#### Kemas Kini Panduan Kajian (study_guide.md)
- **Peta Kurikulum Visual**: Peta minda dikemas kini untuk memasukkan GitHub MCP Registry dalam bahagian Kajian Kes
- **Penerangan Kajian Kes**: Daripada penerangan umum, dipertingkat menjadi pecahan terperinci bagi tujuh kajian kes menyeluruh
- **Struktur Repositori**: Bahagian 10 dikemas kini untuk mencerminkan liputan kajian kes menyeluruh berserta butiran pelaksanaan khusus
- **Integrasi Log Perubahan**: Entri bertarikh 26 September 2025 ditambahkan untuk mendokumentasikan penambahan GitHub MCP Registry dan penambahbaikan kajian kes
- **Kemas Kini Tarikh**: Cap masa pengaki dikemas kini untuk mencerminkan semakan terkini (26 September 2025)

### Penambahbaikan Kualiti Dokumentasi
- **Penambahbaikan Ketekalan**: Pemformatan dan struktur kajian kes diseragamkan merentas ketujuh-tujuh contoh
- **Liputan Menyeluruh**: Kajian kes kini merangkumi senario perusahaan, produktiviti pembangun dan pembangunan ekosistem
- **Penentuan Kedudukan Strategik**: Fokus dipertingkat pada MCP sebagai platform asas untuk penggunaan sistem beragen
- **Integrasi Sumber**: Sumber tambahan dikemas kini untuk memasukkan pautan GitHub MCP Registry

## 15 September 2025

### Pengembangan Topik Lanjutan - Pengangkutan Tersuai & Kejuruteraan Konteks

#### Pengangkutan Tersuai MCP (05-AdvancedTopics/mcp-transport/) - Panduan Pelaksanaan Lanjutan Baharu
- **README.md**: Panduan pelaksanaan lengkap untuk mekanisme pengangkutan MCP tersuai
  - **Pengangkutan Azure Event Grid**: Pelaksanaan pengangkutan dipacu peristiwa tanpa pelayan yang menyeluruh
    - Contoh#, TypeScript dan Python dengan integrasi Azure Functions
    - Corak seni bina dipacu peristiwa untuk penyelesaian MCP yang boleh diskalakan
    - Penerima webhook dan pengendalian mesej berasaskan tolakan
  - **Pengangkutan Azure Event Hubs**: Pelaksanaan pengangkutan penstriman berdaya pemprosesan tinggi
    - Keupayaan penstriman masa nyata untuk senario kependaman rendah
    - Strategi pembahagian dan pengurusan checkpoint
    - Pengelompokan mesej dan pengoptimuman prestasi
  - **Corak Integrasi Perusahaan**: Contoh seni bina sedia untuk pengeluaran
    - Pemprosesan MCP teragih merentas berbilang Azure Functions
    - Seni bina pengangkutan hibrid yang menggabungkan berbilang jenis pengangkutan
    - Ketahanan mesej, kebolehpercayaan dan strategi pengendalian ralat
  - **Keselamatan & Pemantauan**: Corak integrasi Azure Key Vault dan kebolehcerapan
    - Pengesahan identiti terurus dan akses berkeistimewaan minimum
    - Telemetri Application Insights dan pemantauan prestasi
    - Pemutus litar dan corak toleransi kesalahan
  - **Rangka Kerja Pengujian**: Strategi pengujian menyeluruh untuk pengangkutan tersuai
    - Pengujian unit dengan objek ujian pengganti dan rangka kerja simulasi
    - Pengujian integrasi dengan Azure Test Containers
    - Pertimbangan pengujian prestasi dan beban

#### Kejuruteraan Konteks (05-AdvancedTopics/mcp-contextengineering/) - Disiplin AI yang Sedang Muncul
- **README.md**: Penerokaan menyeluruh kejuruteraan konteks sebagai bidang yang sedang muncul
  - **Prinsip Teras**: Perkongsian konteks menyeluruh, kesedaran keputusan tindakan dan pengurusan tetingkap konteks
  - **Keselarasan Protokol MCP**: Cara reka bentuk MCP menangani cabaran kejuruteraan konteks
    - Had tetingkap konteks dan strategi pemuatan progresif
    - Penentuan kerelevanan dan pengambilan konteks dinamik
    - Pengendalian konteks multimodal dan pertimbangan keselamatan
  - **Pendekatan Pelaksanaan**: Seni bina satu bebenang berbanding berbilang ejen
    - Teknik pembahagian dan pengutamaan konteks
    - Strategi pemuatan dan pemampatan konteks progresif
    - Pendekatan konteks berlapis dan pengoptimuman pengambilan
  - **Rangka Kerja Pengukuran**: Metrik yang sedang muncul untuk menilai keberkesanan konteks
    - Kecekapan input, prestasi, kualiti dan pertimbangan pengalaman pengguna
    - Pendekatan eksperimen untuk pengoptimuman konteks
    - Analisis kegagalan dan metodologi penambahbaikan

#### Kemas Kini Navigasi Kurikulum (README.md)
- **Struktur Modul Dipertingkat**: Jadual kurikulum dikemas kini untuk memasukkan topik lanjutan baharu
  - Kejuruteraan Konteks Ditambahkan (5.14) dan Pengangkutan Tersuai (5.15) entri
  - Pemformatan dan pautan navigasi yang konsisten merentas semua modul
  - Penerangan dikemas kini untuk mencerminkan skop kandungan semasa

### Penambahbaikan Struktur Direktori
- **Penyeragaman Penamaan**: "mcp transport" dinamakan semula kepada "mcp-transport" agar konsisten dengan folder topik lanjutan yang lain
- **Penyusunan Kandungan**: Semua folder 05-AdvancedTopics kini mengikut corak penamaan yang konsisten (mcp-[topic])

### Penambahbaikan Kualiti Dokumentasi
- **Keselarasan Spesifikasi MCP**: Semua kandungan baharu merujuk Spesifikasi MCP semasa 2025-06-18
- **Contoh Berbilang Bahasa**: Contoh kod menyeluruh dalam C#, TypeScript dan Python
- **Fokus Perusahaan**: Corak sedia untuk pengeluaran dan integrasi awan Azure di seluruh kandungan
- **Dokumentasi Visual**: Rajah Mermaid untuk visualisasi seni bina dan aliran

## 18 Ogos 2025

### Kemas Kini Menyeluruh Dokumentasi - Piawaian MCP 2025-06-18

#### Amalan Terbaik Keselamatan MCP (02-Security/) - Pemodenan Menyeluruh
- **MCP-SECURITY-BEST-PRACTICES-2025.md**: Penulisan semula menyeluruh yang sejajar dengan Spesifikasi MCP 2025-06-18
  - **Keperluan Mandatori**: Keperluan MUST yang jelas ditambahkan/MUST NOT daripada spesifikasi rasmi berserta petunjuk visual yang jelas
  - **12 Amalan Teras Keselamatan**: Disusun semula daripada senarai 15 item kepada domain keselamatan yang menyeluruh
    - Keselamatan Token & Pengesahan dengan integrasi penyedia identiti luaran
    - Pengurusan Sesi & Keselamatan Pengangkutan dengan keperluan kriptografi
    - Perlindungan Ancaman Khusus AI dengan integrasi Microsoft Prompt Shields
    - Kawalan Akses & Keizinan dengan prinsip keistimewaan minimum
    - Keselamatan Kandungan & Pemantauan dengan integrasi Azure Content Safety
    - Keselamatan Rantaian Bekalan dengan pengesahan komponen yang menyeluruh
    - Keselamatan OAuth & Pencegahan Timbalan yang Keliru dengan pelaksanaan PKCE
    - Tindak Balas Insiden & Pemulihan dengan keupayaan automatik
    - Pematuhan & Tadbir Urus dengan penjajaran kawal selia
    - Kawalan Keselamatan Lanjutan dengan seni bina sifar amanah
    - Integrasi Ekosistem Keselamatan Microsoft dengan penyelesaian menyeluruh
    - Evolusi Keselamatan Berterusan dengan amalan adaptif
  - **Penyelesaian Keselamatan Microsoft**: Panduan integrasi dipertingkat untuk Prompt Shields, Azure Content Safety, Entra ID dan GitHub Advanced Security
  - **Sumber Pelaksanaan**: Pautan sumber menyeluruh dikategorikan mengikut Dokumentasi Rasmi MCP, Penyelesaian Keselamatan Microsoft, Piawaian Keselamatan dan Panduan Pelaksanaan

#### Kawalan Keselamatan Lanjutan (02-Security/) - Pelaksanaan Perusahaan
- **MCP-SECURITY-CONTROLS-2025.md**: Penambahbaikan menyeluruh dengan rangka kerja keselamatan bertaraf perusahaan
  - **9 Domain Keselamatan Menyeluruh**: Diperluas daripada kawalan asas kepada rangka kerja perusahaan terperinci
    - Pengesahan & Keizinan Lanjutan dengan integrasi Microsoft Entra ID
    - Keselamatan Token & Kawalan Anti-Pemajuan dengan pengesahan menyeluruh
    - Kawalan Keselamatan Sesi dengan pencegahan rampasan
    - Kawalan Keselamatan Khusus AI dengan pencegahan suntikan prompt dan peracunan alat
    - Pencegahan Serangan Timbalan yang Keliru dengan keselamatan proksi OAuth
    - Keselamatan Pelaksanaan Alat dengan pengkotakan pasir dan pengasingan
    - Kawalan Keselamatan Rantaian Bekalan dengan pengesahan kebergantungan
    - Kawalan Pemantauan & Pengesanan dengan integrasi SIEM
    - Tindak Balas Insiden & Pemulihan dengan keupayaan automatik
  - **Contoh Pelaksanaan**: Blok konfigurasi YAML terperinci dan contoh kod ditambahkan
  - **Integrasi Penyelesaian Microsoft**: Liputan menyeluruh perkhidmatan keselamatan Azure, GitHub Advanced Security dan pengurusan identiti perusahaan

#### Keselamatan Topik Lanjutan (05-AdvancedTopics/mcp-security/) - Pelaksanaan Sedia untuk Pengeluaran
- **README.md**: Penulisan semula menyeluruh untuk pelaksanaan keselamatan perusahaan
  - **Keselarasan dengan Spesifikasi Semasa**: Dikemas kini kepada Spesifikasi MCP 2025-06-18 dengan keperluan keselamatan mandatori
  - **Pengesahan Dipertingkat**: Integrasi Microsoft Entra ID dengan contoh keselamatan .NET dan Java Spring yang menyeluruh
  - **Integrasi Keselamatan AI**: Pelaksanaan Microsoft Prompt Shields dan Azure Content Safety dengan contoh Python terperinci
  - **Mitigasi Ancaman Lanjutan**: Contoh pelaksanaan menyeluruh untuk
    - Pencegahan Serangan Timbalan yang Keliru dengan PKCE dan pengesahan persetujuan pengguna
    - Pencegahan Pemajuan Token dengan pengesahan audiens dan pengurusan token yang selamat
    - Pencegahan Rampasan Sesi dengan pengikatan kriptografi dan analisis tingkah laku
  - **Integrasi Keselamatan Perusahaan**: Pemantauan Azure Application Insights, saluran paip pengesanan ancaman dan keselamatan rantaian bekalan
  - **Senarai Semak Pelaksanaan**: Kawalan keselamatan mandatori berbanding yang disyorkan dengan manfaat ekosistem keselamatan Microsoft yang jelas

### Penjajaran Kualiti & Piawaian Dokumentasi
- **Rujukan Spesifikasi**: Semua rujukan dikemas kini kepada Spesifikasi MCP semasa 2025-06-18
- **Ekosistem Keselamatan Microsoft**: Panduan integrasi dipertingkat di seluruh dokumentasi keselamatan
- **Pelaksanaan Praktikal**: Contoh kod terperinci dalam .NET, Java dan Python dengan corak perusahaan ditambahkan
- **Penyusunan Sumber**: Pengkategorian menyeluruh dokumentasi rasmi, piawaian keselamatan dan panduan pelaksanaan
- **Petunjuk Visual**: Penandaan jelas bagi keperluan mandatori berbanding amalan yang disyorkan


#### Konsep Teras (01-CoreConcepts/) - Pemodenan Menyeluruh
- **Kemas Kini Versi Protokol**: Dikemas kini untuk merujuk Spesifikasi MCP semasa 2025-06-18 dengan penentuan versi berasaskan tarikh (format YYYY-MM-DD)
- **Penambahbaikan Seni Bina**: Penerangan tentang Hos, Klien dan Pelayan dipertingkat untuk mencerminkan corak seni bina MCP semasa
  - Hos kini ditakrifkan dengan jelas sebagai aplikasi AI yang menyelaraskan berbilang sambungan klien MCP
  - Klien diterangkan sebagai penyambung protokol yang mengekalkan hubungan satu-dengan-satu dengan pelayan
  - Pelayan dipertingkat dengan senario pelaksanaan setempat berbanding jauh
- **Penstrukturan Semula Primitif**: Penambahbaikan menyeluruh pada primitif pelayan dan klien
  - Primitif Pelayan: Sumber (sumber data), Prompt (templat), Alat (fungsi boleh laksana) dengan penerangan dan contoh terperinci
  - Primitif Klien: Persampelan (pelengkapan LLM), Elicitation (input pengguna), Pengelogan (penyahpepijatan/pemantauan)
  - Dikemas kini dengan penemuan semasa (`*/list`), pengambilan (`*/get`), dan pelaksanaan (`*/call`) corak kaedah
- **Seni Bina Protokol**: Model seni bina dua lapisan diperkenalkan
  - Lapisan Data: Asas JSON-RPC 2.0 dengan pengurusan kitar hayat dan primitif
  - Lapisan Pengangkutan: STDIO (setempat) dan Streamable HTTP dengan SSE (jauh) mekanisme pengangkutan
- **Rangka Kerja Keselamatan**: Prinsip keselamatan menyeluruh termasuk persetujuan pengguna yang jelas, perlindungan privasi data, keselamatan pelaksanaan alat dan keselamatan lapisan pengangkutan
- **Corak Komunikasi**: Mesej protokol dikemas kini untuk menunjukkan aliran pemulaan, penemuan, pelaksanaan dan pemberitahuan
- **Contoh Kod**: Contoh berbilang bahasa dikemas kini (.NET, Java, Python, JavaScript) untuk mencerminkan corak MCP SDK semasa

#### Keselamatan (02-Security/) - Penambahbaikan Keselamatan Menyeluruh  
- **Penjajaran Piawaian**: Penjajaran penuh dengan keperluan keselamatan Spesifikasi MCP 2025-06-18
- **Evolusi Pengesahan**: Evolusi daripada pelayan OAuth tersuai kepada pewakilan penyedia identiti luaran didokumentasikan (Microsoft Entra ID)
- **Analisis Ancaman Khusus AI**: Liputan vektor serangan AI moden dipertingkat
  - Senario serangan suntikan prompt terperinci dengan contoh dunia sebenar
  - Mekanisme peracunan alat dan corak serangan "tarik balik"
  - Serangan peracunan tetingkap konteks dan kekeliruan model
- **Penyelesaian Keselamatan AI Microsoft**: Liputan menyeluruh ekosistem keselamatan Microsoft
  - AI Prompt Shields dengan teknik pengesanan, penyorotan dan pembatas lanjutan
  - Corak integrasi Azure Content Safety
  - GitHub Advanced Security untuk perlindungan rantaian bekalan
- **Mitigasi Ancaman Lanjutan**: Kawalan keselamatan terperinci untuk
  - Rampasan sesi dengan senario serangan khusus MCP dan keperluan ID sesi kriptografi
  - Masalah timbalan yang keliru dalam senario proksi MCP dengan keperluan persetujuan yang jelas
  - Kerentanan pemajuan token dengan kawalan pengesahan mandatori
- **Keselamatan Rantaian Bekalan**: Liputan rantaian bekalan AI diperluas termasuk model asas, perkhidmatan pembenaman, penyedia konteks dan API pihak ketiga
- **Keselamatan Asas**: Integrasi dipertingkat dengan corak keselamatan perusahaan termasuk seni bina sifar amanah dan ekosistem keselamatan Microsoft
- **Penyusunan Sumber**: Pautan sumber menyeluruh dikategorikan mengikut jenis (Dokumen Rasmi, Piawaian, Penyelidikan, Penyelesaian Microsoft, Panduan Pelaksanaan)

### Penambahbaikan Kualiti Dokumentasi
- **Objektif Pembelajaran Berstruktur**: Objektif pembelajaran dipertingkat dengan hasil yang khusus dan boleh dilaksanakan 
- **Rujukan Silang**: Pautan antara topik keselamatan dan konsep teras yang berkaitan ditambahkan
- **Maklumat Semasa**: Semua rujukan tarikh dan pautan spesifikasi dikemas kini kepada piawaian semasa
- **Panduan Pelaksanaan**: Garis panduan pelaksanaan yang khusus dan boleh dilaksanakan ditambahkan di seluruh kedua-dua bahagian

## 16 Julai 2025

### Penambahbaikan README dan Navigasi
- Navigasi kurikulum dalam README.md direka semula sepenuhnya
- Digantikan `<details>` tag dengan format berasaskan jadual yang lebih mudah diakses
- Pilihan susun atur alternatif dicipta dalam folder baharu "alternative_layouts"
- Contoh navigasi berasaskan kad, gaya tab dan gaya akordion ditambahkan
- Bahagian struktur repositori dikemas kini untuk memasukkan semua fail terkini
- Bahagian "Cara Menggunakan Kurikulum Ini" dipertingkat dengan cadangan yang jelas
- Pautan spesifikasi MCP dikemas kini supaya menghala ke URL yang betul
- Bahagian Kejuruteraan Konteks ditambahkan (5.14) kepada struktur kurikulum

### Kemas Kini Panduan Kajian
- Panduan kajian disemak sepenuhnya agar sejajar dengan struktur repositori semasa
- Bahagian baharu untuk Klien dan Alat MCP serta Pelayan MCP Popular ditambahkan
- Peta Kurikulum Visual dikemas kini agar mencerminkan semua topik dengan tepat
- Penerangan Topik Lanjutan dipertingkat untuk merangkumi semua bidang khusus
- Bahagian Kajian Kes dikemas kini agar mencerminkan contoh sebenar
- Log perubahan menyeluruh ini ditambahkan

### Sumbangan Komuniti (06-CommunityContributions/)
- Maklumat terperinci tentang pelayan MCP untuk penjanaan imej ditambahkan
- Bahagian menyeluruh tentang penggunaan Claude dalam VSCode ditambahkan
- Arahan persediaan dan penggunaan klien terminal Cline ditambahkan
- Bahagian klien MCP dikemas kini untuk memasukkan semua pilihan klien popular
- Contoh sumbangan dipertingkat dengan sampel kod yang lebih tepat

### Topik Lanjutan (05-AdvancedTopics/)
- Semua folder topik khusus disusun dengan penamaan yang konsisten
- Bahan dan contoh kejuruteraan konteks ditambahkan
- Dokumentasi integrasi ejen Foundry ditambahkan
- Dokumentasi integrasi keselamatan Entra ID dipertingkat

## 11 Jun 2025

### Penciptaan Awal
- Mengeluarkan versi pertama kurikulum MCP for Beginners
- Mencipta struktur asas untuk kesemua 10 bahagian utama
- Melaksanakan Peta Kurikulum Visual untuk navigasi
- Menambahkan projek contoh awal dalam pelbagai bahasa pengaturcaraan

### Bermula (03-GettingStarted/)
- Mencipta contoh pelaksanaan pelayan pertama
- Menambahkan panduan pembangunan klien
- Menyertakan arahan penyepaduan klien LLM
- Menambahkan dokumentasi penyepaduan VS Code
- Melaksanakan (SSE) contoh pelayan

### Konsep Teras (01-CoreConcepts/)
- Menambahkan penjelasan terperinci tentang seni bina klien-pelayan
- Mencipta dokumentasi tentang komponen protokol utama
- Mendokumentasikan corak pemesejan dalam MCP

## 23 Mei 2025

### Struktur Repositori
- Memulakan repositori dengan struktur folder asas
- Mencipta fail README untuk setiap bahagian utama
- Menyediakan infrastruktur penterjemahan
- Menambahkan aset imej dan rajah

### Dokumentasi
- Mencipta README.md awal yang memberikan gambaran keseluruhan kurikulum
- Menambahkan CODE_OF_CONDUCT.md dan SECURITY.md
- Menyediakan SUPPORT.md dengan panduan untuk mendapatkan bantuan
- Mencipta struktur awal panduan pembelajaran

## 15 April 2025

### Perancangan dan Rangka Kerja
- Perancangan awal untuk kurikulum MCP for Beginners
- Menentukan objektif pembelajaran dan khalayak sasaran
- Menggariskan struktur kurikulum 10 bahagian
- Membangunkan rangka kerja konseptual untuk contoh dan kajian kes
- Mencipta prototaip awal untuk konsep utama

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan perkhidmatan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Walaupun kami berusaha untuk ketepatan, sila ambil maklum bahawa terjemahan automatik mungkin mengandungi kesilapan atau ketidaktepatan. Dokumen asal dalam bahasa asalnya harus dianggap sebagai sumber yang sahih. Untuk maklumat penting, terjemahan oleh manusia profesional adalah disyorkan. Kami tidak bertanggungjawab terhadap sebarang salah faham atau salah tafsir yang timbul daripada penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->