# Audit pengesahan kurikulum MCP

> **Garis dasar sejarah, 2 Disember 2026:** Laporan separa ini mengekalkan
> petikan audit asal dan hasil sampel; ini bukan laporan status migrasi
> atau pelepasan keselamatan semasa. Lihat
> [laporan pemulihan](./REMEDIATION_REPORT.md) untuk perubahan seterusnya, liputan
> pengesahan semasa dan halangan yang masih belum diselesaikan. Dokumen iringan itu sedang
> disampaikan secara berasingan dalam [PR #1281](https://github.com/microsoft/mcp-for-beginners/pull/1281);
> pautan relatifnya memerlukan PR itu digabungkan.
>
> **Pembetulan, 3 Disember 2026:** Pemeriksaan audit penyelarasan terhadap
> keadaan sebenar setiap rekod mendapati bahawa kedua-dua eksport 185 rekod mengandungi
> **184 amaran terbuka** (21 kritikal, 45 tinggi, 96 sederhana, 22 rendah) dan satu amaran sederhana
> yang telah pun dibetulkan pada 23 Oktober, sebelum audit ini. Pertanyaan berpaginasi yang bebas
> mengesahkan keadaan ini. Sepanduk push dengan kiraan 184 itu
> betul; 185 rekod yang dipulangkan tidak bermaksud 185 amaran terbuka. Tiada penutupan langsung
> dikreditkan kepada tampalan yang dicadangkan. Kiraan asal di bawah dikekalkan
> sebagai laporan sejarah, bukan jumlah keadaan semasa yang dibetulkan; lihat
> [laporan pemulihan](./REMEDIATION_REPORT.md) untuk penyelarasan akhir.
> Amaran Dependabot yang diketepikan
> amaran pengimbasan kod yang terbuka dan nasihat repositori masing-masing memulangkan
> sifar; kiraan ini tidak membuktikan liputan pengimbas. Pengimbasan rahsia
> memulangkan HTTP 404, dan tetapan keselamatan memulangkan HTTP 403/404, jadi semua itu
> kekal **BELUM DISAHKAN**. Tampalan dalam PR terbuka bukan penutupan amaran langsung.

## Ringkasan eksekutif

**Status: separa; bukan pelepasan keselamatan.** Audit ini bermula daripada
`main` pada `216c2875c2d0a25e51d9d7e7b8b3ad262d34559b` pada 2 Disember,
2026. Terjemahan yang dijana dan imej terjemahan dikecualikan.
Penerangan pembaikan merujuk kepada permintaan tarik yang disediakan, bukannya perubahan yang telah
digabungkan ke dalam `main`.

Spesifikasi semasa masih **2026-07-28**. Beberapa contoh yang diuji
menggunakan semakan itu; lapan pelayan JavaScript/TypeScript yang diuji masih merundingkan
2025-11-25. Semua itu ialah contoh keserasian legasi, bukannya pelaksanaan protokol
semasa.

Kedua-dua petikan GitHub berpaginasi mengandungi **185 amaran Dependabot terbuka**.
Tiada amaran diketepikan, tiada permintaan tarik digabungkan dan tiada rahsia
diputar. Pengimbasan rahsia tidak dapat dicapai; respons amaran pengimbasan kod yang kosong
tidak membuktikan CodeQL meliputi repositori.

| Tahap keterukan | Langsung sebelum | Langsung selepas | Baharu di luar julat asal secara setempat | Sudah jelas dalam main yang diaudit | Masih terjejas atau belum dinaik taraf secara setempat |
|---|---:|---:|---:|---:|---:|
| Kritikal | 21 | 21 | 4 | 2 | 15 |
| Tinggi | 45 | 45 | 36 | 0 | 9 |
| Sederhana | 97 | 97 | 89 | 1 | 7 |
| Rendah | 22 | 22 | 20 | 0 | 2 |
| Jumlah | 185 | 185 | 149 | 3 | 33 |

Ini ialah **kiraan kejadian amaran**, bukan kelemahan unik. Perbandingan
julat setempat bukan penyelesaian GitHub, imbasan nasihat menyeluruh yang baharu
atau bukti kebolehekspoitan. Kiraan GitHub kekal tidak berubah sehingga
penyelenggara menggabungkan perubahan yang berkenaan dan GitHub mengira semula amaran.

Laporan iringan terhad mengandungi Daftar Amaran 185 baris, perbandingan versi asal
dan akhir, pengecam nasihat, kumpulan pembaikan, halangan individu
serta inventori lengkap. Eksport amaran mentah yang disahkan dan
calon hasil imbasan rahsia yang disunting sengaja tidak **dikomitkan ke repositori
awam ini**, selaras dengan [SECURITY.md](./SECURITY.md).
Dokumen iringan dan bukti arahan disimpan bersama sesi audit.

## Garis dasar

Sumber rasmi disemak pada **2026-12-02 UTC**. Versi pakej bukan
versi protokol, dan pengumuman keluaran tidak membuktikan sampel berjaya dibina.

| Komponen | Keluaran stabil terkini yang diperhatikan | Sumber dan kelayakan |
|---|---|---|
| Spesifikasi MCP | 2026-07-28 | [Spesifikasi](https://modelcontextprotocol.io/specification), [keluaran](https://github.com/modelcontextprotocol/modelcontextprotocol/releases/tag/2026-07-28), [log perubahan](https://modelcontextprotocol.io/specification/2026-07-28/changelog). Sejarah keluaran berpaginasi yang lengkap tidak mengandungi keluaran atau RC yang lebih baharu; 2026-07-28-RC mendahului keluaran akhir. |
| Python `mcp` | 2.3.0 | [Keluaran rasmi](https://github.com/modelcontextprotocol/python-sdk/releases/tag/v2.3.0); Python 3.10 atau lebih baharu. |
| SDK TypeScript berpecah | 2.4.0 | [Keluaran rasmi](https://github.com/modelcontextprotocol/typescript-sdk/releases/tag/v2.4.0); client, server, core dan server-legacy ialah pakej berasingan. Keluaran penyesuai Node ialah 2.1.2. |
| SDK TypeScript monolitik `@modelcontextprotocol/sdk` | 1.32.2 | [Keluaran rasmi](https://github.com/modelcontextprotocol/typescript-sdk/releases/tag/1.32.2). Jangan pasang SDK monolitik 2.4.0 yang tidak wujud. |
| C# `ModelContextProtocol` | 2.4.0 | [Keluaran rasmi](https://github.com/modelcontextprotocol/csharp-sdk/releases/tag/v2.4.0). Pelaksanaan masa jalan masih belum disahkan di sini. |
| SDK Java | 2.2.0 | [Keluaran rasmi](https://github.com/modelcontextprotocol/java-sdk/releases/tag/v2.2.0). |
| Spring AI | 2.1.0 | [Keluaran rasmi](https://github.com/spring-projects/spring-ai/releases/tag/v2.1.0). Spring AI dan SDK Java yang mendasarinya mempunyai nombor versi yang berbeza. |
| Rust `rmcp` | 3.12.1 | [Keluaran rasmi](https://github.com/modelcontextprotocol/rust-sdk/releases/tag/rmcp-v3.12.1). |
| Go | Tiada | Tiada manifes kebergantungan Go yang dijejaki ditemui dalam modul bahasa Inggeris yang diaudit. |
| MCP Inspector | Keluaran 2.17.0 | [Keluaran rasmi](https://github.com/modelcontextprotocol/inspector/releases/tag/2.17.0). Cermin npm yang dikonfigurasikan melaporkan 2.16.0; kesetaraan penerbitan dan pelaksanaan Inspector 2.17.0 **BELUM DISAHKAN**. |
| Pengesahan | 2026-07-28 | [Keperluan pengesahan rasmi](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization). |
| Amalan terbaik keselamatan | 2026-07-28 | [Panduan keselamatan rasmi](https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices). |

## Daftar Amaran

Daftar terhad mempunyai satu baris bagi setiap amaran langsung, termasuk sumber,
nombor, GHSA/CVE, tahap keterukan dan skor CVSS yang dibekalkan, pakej, ekosistem, manifes,
modul, julat terjejas, versi bertampal, hubungan dan skop kebergantungan,
PR Dependabot, umur dalam hari UTC, versi garis dasar, versi akhir dan pelupusan.
Medan yang tiada dilabel sebagai **BELUM DISAHKAN**, dan tidak dibuat inferens.

Eksport ini merangkumi semua halaman amaran Dependabot terbuka dan diketepikan, amaran pengimbasan kod terbuka
serta nasihat repositori. Kedua-dua petikan memulangkan:

| Sumber | Hasil yang diperhatikan |
|---|---|
| Amaran Dependabot terbuka | 185: 179 npm, 2 pip, 4 Rust |
| Amaran Dependabot yang diketepikan | 0 |
| Amaran pengimbasan kod terbuka | 0; pengaktifan pengimbas dan liputan bahasa belum disahkan |
| Amaran pengimbasan rahsia terbuka | **BELUM DISAHKAN: HTTP 404**, dilumpuhkan atau tidak dapat dicapai |
| Nasihat keselamatan repositori | 0 |
| PR Dependabot terbuka | 0; tiada PR Dependabot untuk disemak atau digabungkan |

Tiga amaran langsung sudah lapuk berbanding fail kunci `main` yang diaudit. Lampiran
terhad merekodkan bukti tepat dan mengesyorkan pengiraan semula sebelum
mempertimbangkan tindakan `inaccurate` mengetepikan. Amaran tersebut tidak dikreditkan sebagai pembaikan ini.
Kumpulan lain yang belum diselesaikan mempunyai peranan pemilik yang dinamakan, halangan yang jelas dan
mitigasi sementara; repositori belum menetapkan pemilik individu.

### Permintaan tarik yang disediakan

| Skop | Permintaan tarik | Kejadian amaran asal yang baharu ditangani | Had |
|---|---|---:|---|
| Modul 02 npm | [#1278](https://github.com/microsoft/mcp-for-beginners/pull/1278) | 13 | Semua 12 ujian auth lulus; ini bukan dakwaan audit npm yang bersih. |
| Modul 03 npm dan kalkulator | [#1279](https://github.com/microsoft/mcp-for-beginners/pull/1279) | 129 | Dua arahan ujian pemegang tempat gagal; pemasangan bersih basic-host terhalang; migrasi SDK legasi belum lengkap. |
| Kunci makmal Modul 10 | [#1277](https://github.com/microsoft/mcp-for-beginners/pull/1277) | 7 | Dua entri kunci yatim yang telah ditampal turut dialih keluar; tindakan luaran Git/desktop tidak dilaksanakan. |

Penyelesaian pengurus pakej asli digunakan. Nilai integriti SHA512 sedia ada
dikekalkan bagi artifak npm yang tidak berubah. Kunci Python mengekalkan URL artifak awam
dan cincangan asalnya; graf kebergantungannya sepadan dengan `uv`
penjanaan semula asli. URL pendaftaran khusus cermin tidak diperkenalkan dengan sengaja.
Modul 04 tiada perubahan kebergantungan bersih: kemas kini yang dicuba tidak menyelesaikan
amaran yang masih berbaki.

## Inventori

Inventori statik mengandungi **77 akar sampel calon/makmal** dan **46
manifes kebergantungan** merentas modul 00 hingga 12. Sesetengah akar ialah pelajaran payung
atau makmal kod terbenam; ini bukan dakwaan bahawa terdapat 77 aplikasi yang boleh dijalankan secara berasingan
atau penyenaraian menyeluruh setiap cebisan kod berpagar.

<!-- audit:inventory-summary -->

| Jenis yang dikesan | Akar calon |
|---|---|
| C# | 10 |
| C#, Java, Python, Rust, TypeScript | 1 |
| Java | 8 |
| JavaScript | 2 |
| Markdown/cebisan terbenam | 16 |
| Notebook | 1 |
| Python | 19 |
| Rust | 6 |
| TypeScript | 14 |

<!-- /audit:inventory-summary -->

Inventori terhad menyediakan medan setiap akar yang diminta: modul, laluan,
bahasa, masa jalan yang diisytiharkan, pengisytiharan SDK MCP dan versi yang diselesaikan jika
tersedia, versi protokol yang disebut dan diperhatikan, petunjuk pengangkutan, status semakan
auth, pengesanan ujian, semakan langkah/jalankan README dan kiraan amaran mengikut tahap keterukan
Keyword yang sepadan dinyatakan secara jelas bukan bukti kebenaran pengesahan atau
tingkah laku pengangkutan yang betul.

### Pin dan keputusan keserasian

- Pakej TypeScript modular semasa dalam sampel auth diselesaikan kepada SDK 2.4.0;
  julat manifesnya serasi dengan baris stabil itu.
- Contoh SDK monolitik 1.x yang diuji kekal legasi. Kekalkan labelnya sehingga
  import, API, manifes, client dan semakan protokol dimigrasikan bersama; binaan TypeScript yang
  lulus sahaja tidak mencukupi.
- Python kajian kes `<2` mengehadkan Chainlit untuk melindungi/keserasian Semantic Kernel.
  Penyelesaian terkekang baharu lulus `pip-audit`. Mengalih keluar
  had itu tanpa menguji integrasi ialah **BELUM DISAHKAN**.
- Rust `rmcp` pengisytiharan 2.1.0 ketinggalan berbanding 3.12.1 stabil. Contoh Java yang menggunakan Spring
  AI 2.0.2 ketinggalan berbanding 2.1.0. Keserasian dan pemulihan di bawah kekangan tersebut
  memerlukan rantai alat yang tiada; tiada naik taraf utama yang belum diuji dilaksanakan.
- Pengisytiharan C# pada 2.4.0 sepadan dengan garis dasar SDK yang diperhatikan, tetapi pemulihan pakej,
  binaan, ujian dan pelaksanaan protokol kekal **BELUM DISAHKAN**.
- Kebergantungan Inspector merangkumi komponen SDK yang lebih lama dan prakeluaran. Percanggahan
  cermin menghalang pengesahan bahawa Inspector terkini telah dipasang.

Lampiran terhad merangkumi indeks pin baris sumber dan keputusan.
Sebutan dalam prosa tidak secara automatik dianggap sebagai had kebergantungan yang dikuatkuasakan.

## Pematuhan spesifikasi

Status di bawah terpakai pada **bukti yang dipetik**, bukan setiap kejadian dalam
repositori. Dokumentasi yang betul berbeza daripada pematuhan masa jalan.

<!-- audit:conformance -->

| Keperluan | Penilaian | Fail/bukti baris | Kelayakan |
|---|---|---|---|
| Teras tanpa keadaan dan metadata permintaan | Betul dalam panduan; kod legasi masih ada | `01-CoreConcepts/mcp-2026-07-28.md:73` | Tujuh semakan penemuan Python moden lulus; lapan sasaran JS/TS yang diuji masih menggunakan jabat tangan legasi. |
| Penemuan dan ralat versi | Betul dalam panduan dan subset moden yang diuji | `01-CoreConcepts/mcp-2026-07-28.md:73` | Tujuh sasaran menolak versi yang tidak disokong dengan -32022. |
| Pengepala penghalaan dan GET yang dibuang/kebolehsambungan semula | Betul dalam panduan; sampel HTTP lain BELUM DISAHKAN | `01-CoreConcepts/mcp-2026-07-28.md:59`; `01-CoreConcepts/mcp-2026-07-28.md:147` | Ujian HTTP auth lulus; tiada pengesahan pematuhan HTTP seluruh repositori. |
| Permintaan dan respons input MRTR | Contoh yang salah telah dibetulkan | `01-CoreConcepts/mcp-2026-07-28.md:106` | Contoh kini menggunakan kaedah/params dan skema objek; InputRequiredResult disahkan berdasarkan jenis MCP 2.3.0. |
| resultType wajib | Penerangan yang tiada telah ditambah; subset yang diuji betul | `01-CoreConcepts/mcp-2026-07-28.md:135` | Semua respons smoke moden yang berjaya diperhatikan mengandungi complete. |
| Ping dan logging yang dibuang/setLevel | Penerangan yang tiada telah ditambah | `01-CoreConcepts/mcp-2026-07-28.md:151` | Tahap log bagi setiap permintaan didokumenkan; ketiadaan kaedah ini tidak diuji secara menyeluruh. |
| Tugas dan sambungan | Betul dalam panduan; label panduan kajian dibetulkan | `01-CoreConcepts/mcp-2026-07-28.md:170` | Integrasi Tasks percubaan tidak dilaksanakan sepenuhnya. |
| Medan cache dan senarai deterministik | Penerangan tidak lengkap telah dibetulkan; subset yang diuji diperhatikan | `01-CoreConcepts/mcp-2026-07-28.md:144` | Respons smoke moden yang boleh dicache diperiksa; senarai alat berulang mengekalkan tertib dalam setiap proses. |
| Ralat sumber tiada -32602 | Betul dalam panduan; liputan ralat masa jalan BELUM DISAHKAN | `01-CoreConcepts/mcp-2026-07-28.md:225` | Tiada dakwaan bahawa cabang sumber tiada pada setiap pelayan telah diuji. |
| Pensampelan 3.14 | Notis penyusutan dan penggantian yang betul | `03-GettingStarted/14-sampling/README.md:4` | Panggilan penggantian berasaskan penyedia BELUM DISAHKAN tanpa kelayakan. |
| Akar 5.4 | Notis penyusutan dan penggantian yang betul | `05-AdvancedTopics/mcp-root-contexts/README.md:4` | Akar dinyatakan dengan jelas bukan mekanisme kawalan akses. |
| Pensampelan 5.6 | Notis penyusutan dan penggantian yang betul | `05-AdvancedTopics/mcp-sampling/README.md:4` | Pelarasan/contoh penyedia tidak dilaksanakan secara menyeluruh. |
| Pemegang rentas panggilan yang jelas | Betul dalam panduan; penjelasan kebenaran ditambahkan | `01-CoreConcepts/mcp-2026-07-28.md:93` | Pengikatan pemanggil, kebenaran bagi setiap operasi, tempoh sah dan pembatalan didokumenkan. |
| Hos/klien/pelayan/istilah model | Betul dalam definisi teras yang disampel; semakan global BELUM DISAHKAN | `01-CoreConcepts/README.md:91`; `01-CoreConcepts/README.md:109` | Hos mencipta komponen klien; niat model itu sendiri tidak membentuk pelaksanaan pengangkutan MCP. |

<!-- /audit:conformance -->

Tujuh sasaran Python menerima penemuan bertarikh 2026-07-28 dan menolak versi yang tidak disokong
dengan `-32022`sasaran JavaScript/TypeScript juga merundingkan
setara lama. Permintaan berulang `tools/list` mempunyai susunan stabil dalam
setiap proses yang diuji. Ini tidak membuktikan susunan merentas tika atau semua
senario suite pematuhan.

## Keputusan sampel

**LULUS** di bawah bermaksud semakan yang dinamakan lulus, bukan setiap senario
hujung ke hujung yang diminta lulus. **DIBETULKAN** menunjukkan kecacatan yang dihasilkan semula dan dibetulkan
. **GAGAL** bermaksud semakan yang dilaksanakan gagal. **DIHALANGI** bermaksud liputan yang diperlukan
tidak lengkap. Matriks lengkap mengikut akar ditunjukkan di bawah.

<!-- audit:sample-results -->

| Akar | Semakan yang dilaksanakan | Status | Kelayakan |
|---|---|---|---|
| `02-Security/samples/cimd-dcr-auth` | HIMPUNAN npm LULUS | DIHALANGI | Semakan binaan/pemasangan lulus; sampel penuh/liputan integrasi masih tidak lengkap |
| `03-GettingStarted/01-first-server/solution/dotnet` | Tika BELUM DISAHKAN; inventori statik sahaja | DIHALANGI | Persediaan bersih README sahaja, tika yang diperlukan,/panggilan alat atau integrasi belum diuji sepenuhnya |
| `03-GettingStarted/01-first-server/solution/java` | Tika BELUM DISAHKAN; inventori statik sahaja | DIHALANGI | Persediaan bersih README sahaja, tika yang diperlukan,/panggilan alat atau integrasi belum diuji sepenuhnya |
| `03-GettingStarted/01-first-server/solution/python` | stdio LULUS (2026-07-28) | DIHALANGI | Ujian asap stdio lulus; bukan README penuh/awan/pengesahan HTTP |
| `03-GettingStarted/01-first-server/solution/rust` | Tika BELUM DISAHKAN; inventori statik sahaja | DIHALANGI | Persediaan bersih README sahaja, tika yang diperlukan,/panggilan alat atau integrasi belum diuji sepenuhnya |
| `03-GettingStarted/01-first-server/solution/typescript` | HIMPUNAN npm LULUS; stdio LULUS (2025-11-25) | DIHALANGI | Ujian asap stdio lulus; bukan README penuh/awan/pengesahan HTTP |
| `03-GettingStarted/02-client` | Tika BELUM DISAHKAN; inventori statik sahaja | DIHALANGI | Persediaan bersih README sahaja, tika yang diperlukan,/panggilan alat atau integrasi belum diuji sepenuhnya |
| `03-GettingStarted/02-client/solution/dotnet` | Tika BELUM DISAHKAN; inventori statik sahaja | DIHALANGI | Persediaan bersih README sahaja, tika yang diperlukan,/panggilan alat atau integrasi belum diuji sepenuhnya |
| `03-GettingStarted/02-client/solution/java` | Tika BELUM DISAHKAN; inventori statik sahaja | DIHALANGI | Persediaan bersih README sahaja, tika yang diperlukan,/panggilan alat atau integrasi belum diuji sepenuhnya |
| `03-GettingStarted/02-client/solution/python` | Tika BELUM DISAHKAN; inventori statik sahaja | DIHALANGI | Persediaan bersih README sahaja, tika yang diperlukan,/panggilan alat atau integrasi belum diuji sepenuhnya |
| `03-GettingStarted/02-client/solution/rust` | Tika BELUM DISAHKAN; inventori statik sahaja | DIHALANGI | Persediaan bersih README sahaja, tika yang diperlukan,/panggilan alat atau integrasi belum diuji sepenuhnya |
| `03-GettingStarted/02-client/solution/server` | Tika BELUM DISAHKAN; inventori statik sahaja | DIHALANGI | Persediaan bersih README sahaja, tika yang diperlukan,/panggilan alat atau integrasi belum diuji sepenuhnya |
| `03-GettingStarted/02-client/solution/typescript` | HIMPUNAN npm LULUS; stdio LULUS (2025-11-25) | DIHALANGI | Ujian asap stdio lulus; bukan README penuh/awan/pengesahan HTTP |
| `03-GettingStarted/03-llm-client/solution/dotnet` | Tika BELUM DISAHKAN; inventori statik sahaja | DIHALANGI | Persediaan bersih README sahaja, tika yang diperlukan,/panggilan alat atau integrasi belum diuji sepenuhnya |
| `03-GettingStarted/03-llm-client/solution/java` | Tika BELUM DISAHKAN; inventori statik sahaja | DIHALANGI | Persediaan bersih README sahaja, tika yang diperlukan,/panggilan alat atau integrasi belum diuji sepenuhnya |
| `03-GettingStarted/03-llm-client/solution/python` | Tika BELUM DISAHKAN; inventori statik sahaja | DIHALANGI | Persediaan bersih README sahaja, tika yang diperlukan,/panggilan alat atau integrasi belum diuji sepenuhnya |
| `03-GettingStarted/03-llm-client/solution/rust` | Tika BELUM DISAHKAN; inventori statik sahaja | DIHALANGI | Persediaan bersih README sahaja, tika yang diperlukan,/panggilan alat atau integrasi belum diuji sepenuhnya |
| `03-GettingStarted/03-llm-client/solution/typescript` | HIMPUNAN npm LULUS; stdio LULUS (2025-11-25) | DIHALANGI | Ujian asap stdio lulus; bukan README penuh/awan/pengesahan HTTP |
| `03-GettingStarted/05-stdio-server/solution/dotnet` | Tika BELUM DISAHKAN; inventori statik sahaja | DIHALANGI | Persediaan bersih README sahaja, tika yang diperlukan,/panggilan alat atau integrasi belum diuji sepenuhnya |
| `03-GettingStarted/05-stdio-server/solution/python` | stdio LULUS (2026-07-28) | DIHALANGI | Ujian asap stdio lulus; bukan README penuh/awan/pengesahan HTTP |
| `03-GettingStarted/05-stdio-server/solution/typescript` | HIMPUNAN npm LULUS; stdio LULUS (2025-11-25) | DIHALANGI | Ujian asap stdio lulus; bukan README penuh/awan/pengesahan HTTP |
| `03-GettingStarted/06-http-streaming/solution/dotnet` | Tika BELUM DISAHKAN; inventori statik sahaja | DIHALANGI | Persediaan bersih README sahaja, tika yang diperlukan,/panggilan alat atau integrasi belum diuji sepenuhnya |
| `03-GettingStarted/06-http-streaming/solution/java/calculator-client` | Tika BELUM DISAHKAN; inventori statik sahaja | DIHALANGI | Persediaan bersih README sahaja, tika yang diperlukan,/panggilan alat atau integrasi belum diuji sepenuhnya |
| `03-GettingStarted/06-http-streaming/solution/java/calculator-server` | Tika BELUM DISAHKAN; inventori statik sahaja | DIHALANGI | Persediaan bersih README sahaja, tika yang diperlukan,/panggilan alat atau integrasi belum diuji sepenuhnya |
| `03-GettingStarted/06-http-streaming/solution/python` | Tika BELUM DISAHKAN; inventori statik sahaja | DIHALANGI | Persediaan bersih README sahaja, tika yang diperlukan,/panggilan alat atau integrasi belum diuji sepenuhnya |
| `03-GettingStarted/06-http-streaming/solution/rust/calculator-httpclient` | Tika BELUM DISAHKAN; inventori statik sahaja | DIHALANGI | Persediaan bersih README sahaja, tika yang diperlukan,/panggilan alat atau integrasi belum diuji sepenuhnya |
| `03-GettingStarted/06-http-streaming/solution/rust/calculator-httpserver` | Tika BELUM DISAHKAN; inventori statik sahaja | DIHALANGI | Persediaan bersih README sahaja, tika yang diperlukan,/panggilan alat atau integrasi belum diuji sepenuhnya |
| `03-GettingStarted/10-advanced/code/python` | stdio LULUS (2026-07-28) | DIHALANGI | Ujian asap stdio lulus; bukan README penuh/awan/pengesahan HTTP |
| `03-GettingStarted/10-advanced/code/typescript` | HIMPUNAN npm GAGAL | GAGAL | Binaan lulus; ujian yang diisytiharkan ialah pemegang tempat yang gagal |
| `03-GettingStarted/11-simple-auth/code/basic/python` | Tika BELUM DISAHKAN; inventori statik sahaja | DIHALANGI | Persediaan bersih README sahaja, tika yang diperlukan,/panggilan alat atau integrasi belum diuji sepenuhnya |
| `03-GettingStarted/11-simple-auth/code/basic/typescript` | HIMPUNAN npm LULUS | DIHALANGI | Semakan binaan/pemasangan lulus; sampel penuh/liputan integrasi masih tidak lengkap |
| `03-GettingStarted/11-simple-auth/code/jwt-lab/python` | Tika BELUM DISAHKAN; inventori statik sahaja | DIHALANGI | Persediaan bersih README sahaja, tika yang diperlukan,/panggilan alat atau integrasi belum diuji sepenuhnya |
| `03-GettingStarted/11-simple-auth/code/jwt-lab/typescript` | HIMPUNAN npm LULUS | DIHALANGI | Semakan binaan/pemasangan lulus; sampel penuh/liputan integrasi masih tidak lengkap |
| `03-GettingStarted/11-simple-auth/solution/python` | Tika BELUM DISAHKAN; inventori statik sahaja | DIHALANGI | Persediaan bersih README sahaja, tika yang diperlukan,/panggilan alat atau integrasi belum diuji sepenuhnya |
| `03-GettingStarted/11-simple-auth/solution/typescript` | HIMPUNAN npm LULUS | DIHALANGI | Semakan binaan/pemasangan lulus; sampel penuh/liputan integrasi masih tidak lengkap |
| `03-GettingStarted/14-sampling/code/python` | Tika BELUM DISAHKAN; inventori statik sahaja | DIHALANGI | Persediaan bersih README sahaja, tika yang diperlukan,/panggilan alat atau integrasi belum diuji sepenuhnya |
| `03-GettingStarted/14-sampling/solution/python` | Tika BELUM DISAHKAN; inventori statik sahaja | DIHALANGI | Persediaan bersih README sahaja, tika yang diperlukan,/panggilan alat atau integrasi belum diuji sepenuhnya |
| `03-GettingStarted/15-mcp-apps/assignment/typescript` | Tika BELUM DISAHKAN; inventori statik sahaja | DIHALANGI | Persediaan bersih README sahaja, tika yang diperlukan,/panggilan alat atau integrasi belum diuji sepenuhnya |
| `03-GettingStarted/15-mcp-apps/code/typescript/my-app` | HIMPUNAN npm GAGAL | GAGAL | Binaan lulus; ujian yang diisytiharkan ialah pemegang tempat yang gagal |
| `03-GettingStarted/15-mcp-apps/ext-apps/examples/basic-host` | HIMPUNAN npm GAGAL | DIHALANGI | Pemasangan bersih dihalang kerana artifak cermin yang diperlukan tidak tersedia |
| `03-GettingStarted/samples/csharp/src` | Tika BELUM DISAHKAN; inventori statik sahaja | DIHALANGI | Persediaan bersih README sahaja, tika yang diperlukan,/panggilan alat atau integrasi belum diuji sepenuhnya |
| `03-GettingStarted/samples/java/calculator` | Tika BELUM DISAHKAN; inventori statik sahaja | DIHALANGI | Persediaan bersih README sahaja, tika yang diperlukan,/panggilan alat atau integrasi belum diuji sepenuhnya |
| `03-GettingStarted/samples/javascript` | HIMPUNAN npm LULUS; stdio LULUS (2025-11-25) | DIBETULKAN | Kegagalan protokol stdout yang dihasilkan semula telah dibetulkan; ujian regresi aritmetik dan pembahagian dengan sifar lulus |
| `03-GettingStarted/samples/python` | stdio LULUS (2026-07-28); 2 ujian pytest dan semakan terus fungsi protokol/LULUS | LULUS | Semakan stdio Kalkulator lulus; bukan pensijilan pematuhan umum |
| `03-GettingStarted/samples/rust` | Tika BELUM DISAHKAN; inventori statik sahaja | DIHALANGI | Persediaan bersih README sahaja, tika yang diperlukan,/panggilan alat atau integrasi belum diuji sepenuhnya |
| `03-GettingStarted/samples/typescript` | HIMPUNAN npm LULUS; stdio LULUS (2025-11-25) | DIBETULKAN | Kegagalan protokol stdout yang dihasilkan semula telah dibetulkan; ujian regresi aritmetik dan pembahagian dengan sifar lulus |
| `04-PracticalImplementation/samples/csharp/src/AppHost` | Tika BELUM DISAHKAN; inventori statik sahaja | DIHALANGI | Persediaan bersih README sahaja, tika yang diperlukan,/panggilan alat atau integrasi belum diuji sepenuhnya |
| `04-PracticalImplementation/samples/csharp/src/Calculator` | Tika BELUM DISAHKAN; inventori statik sahaja | DIHALANGI | Persediaan bersih README sahaja, tika yang diperlukan,/panggilan alat atau integrasi belum diuji sepenuhnya |
| `04-PracticalImplementation/samples/csharp/src/ServiceDefaults` | Tika BELUM DISAHKAN; inventori statik sahaja | DIHALANGI | Persediaan bersih README sahaja, tika yang diperlukan,/panggilan alat atau integrasi belum diuji sepenuhnya |
| `04-PracticalImplementation/samples/java/containerapp` | Tika BELUM DISAHKAN; inventori statik sahaja | DIHALANGI | Persediaan bersih README sahaja, tika yang diperlukan,/panggilan alat atau integrasi belum diuji sepenuhnya |
| `04-PracticalImplementation/samples/javascript` | HIMPUNAN npm LULUS; stdio LULUS (2025-11-25) | DIHALANGI | Ujian asap stdio lulus; bukan README penuh/awan/pengesahan HTTP |
| `04-PracticalImplementation/samples/python` | stdio LULUS (2026-07-28) | DIHALANGI | Ujian asap stdio lulus; bukan README penuh/awan/pengesahan HTTP |
| `04-PracticalImplementation/samples/typescript` | HIMPUNAN npm LULUS; stdio LULUS (2025-11-25) | DIHALANGI | Ujian asap stdio lulus; bukan README penuh/awan/pengesahan HTTP |
| `05-AdvancedTopics` | Tika BELUM DISAHKAN; inventori statik sahaja | DIHALANGI | Persediaan bersih README sahaja, tika yang diperlukan,/panggilan alat atau integrasi belum diuji sepenuhnya |
| `05-AdvancedTopics/mcp-foundry-agent-integration` | Tika BELUM DISAHKAN; inventori statik sahaja | DIHALANGI | Persediaan bersih README sahaja, tika yang diperlukan,/panggilan alat atau integrasi belum diuji sepenuhnya |
| `05-AdvancedTopics/mcp-oauth2-demo` | Tika BELUM DISAHKAN; inventori statik sahaja | DIHALANGI | Persediaan bersih README sahaja, tika yang diperlukan,/panggilan alat atau integrasi belum diuji sepenuhnya |
| `05-AdvancedTopics/web-search-mcp` | Tika BELUM DISAHKAN; inventori statik sahaja | DIHALANGI | Persediaan bersih README sahaja, tika yang diperlukan,/panggilan alat atau integrasi belum diuji sepenuhnya |
| `08-BestPractices/reliability-sidecars/python` | 6 kes unittest LULUS | LULUS | Latihan kebolehpercayaan setempat yang didokumenkan telah diuji; tiada integrasi perkhidmatan hos didakwa |
| `09-CaseStudy/docs-mcp/solution/python` | Tika BELUM DISAHKAN; inventori statik sahaja | DIHALANGI | Persediaan bersih README sahaja, tika yang diperlukan,/panggilan alat atau integrasi belum diuji sepenuhnya |
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab2/code` | Tika BELUM DISAHKAN; inventori statik sahaja | DIHALANGI | Persediaan bersih README sahaja, tika yang diperlukan,/panggilan alat atau integrasi belum diuji sepenuhnya |
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab3/code/weather_mcp` | stdio LULUS (2026-07-28) | DIHALANGI | Ujian asap stdio lulus; bukan README penuh/awan/pengesahan HTTP |
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab3/code/weather_mcp/inspector` | HIMPUNAN npm LULUS | DIHALANGI | Semakan binaan/pemasangan lulus; sampel penuh/liputan integrasi masih tidak lengkap |
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab4/code/github_mcp_server` | stdio DIHALANGI (2026-07-28) | DIHALANGI | Penemuan/cuaca olok-olok lulus; alat Git dan VS Code luaran sengaja tidak dipanggil |
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab4/code/github_mcp_server/inspector` | HIMPUNAN npm LULUS | DIHALANGI | Semakan binaan/pemasangan lulus; sampel penuh/liputan integrasi masih tidak lengkap |
| `11-MCPServerHandsOnLabs/00-Introduction` | Tika BELUM DISAHKAN; inventori statik sahaja | DIHALANGI | Persediaan bersih README sahaja, tika yang diperlukan,/panggilan alat atau integrasi belum diuji sepenuhnya |
| `11-MCPServerHandsOnLabs/01-Architecture` | Tika BELUM DISAHKAN; inventori statik sahaja | DIHALANGI | Persediaan bersih README sahaja, tika yang diperlukan,/panggilan alat atau integrasi belum diuji sepenuhnya |
| `11-MCPServerHandsOnLabs/02-Security` | Tika BELUM DISAHKAN; inventori statik sahaja | DIHALANGI | Persediaan bersih README sahaja, tika yang diperlukan,/panggilan alat atau integrasi belum diuji sepenuhnya |
| `11-MCPServerHandsOnLabs/03-Setup` | Tika BELUM DISAHKAN; inventori statik sahaja | DIHALANGI | Persediaan bersih README sahaja, tika yang diperlukan,/panggilan alat atau integrasi belum diuji sepenuhnya |
| `11-MCPServerHandsOnLabs/04-Database` | Tika BELUM DISAHKAN; inventori statik sahaja | DIHALANGI | Persediaan bersih README sahaja, tika yang diperlukan,/panggilan alat atau integrasi belum diuji sepenuhnya |
| `11-MCPServerHandsOnLabs/05-MCP-Server` | Tika BELUM DISAHKAN; inventori statik sahaja | DIHALANGI | Persediaan bersih README sahaja, tika yang diperlukan,/panggilan alat atau integrasi belum diuji sepenuhnya |
| `11-MCPServerHandsOnLabs/06-Tools` | Runtime BELUM DISAHKAN; inventori statik sahaja | DISEKAT | Persediaan README sahaja yang bersih, runtime/panggilan alat atau integrasi wajib tidak diuji sepenuhnya |
| `11-MCPServerHandsOnLabs/07-Semantic-Search` | Runtime BELUM DISAHKAN; inventori statik sahaja | DISEKAT | Persediaan README sahaja yang bersih, runtime/panggilan alat atau integrasi wajib tidak diuji sepenuhnya |
| `11-MCPServerHandsOnLabs/08-Testing` | Runtime BELUM DISAHKAN; inventori statik sahaja | DISEKAT | Persediaan README sahaja yang bersih, runtime/panggilan alat atau integrasi wajib tidak diuji sepenuhnya |
| `11-MCPServerHandsOnLabs/09-VS-Code` | Runtime BELUM DISAHKAN; inventori statik sahaja | DISEKAT | Persediaan README sahaja yang bersih, runtime/panggilan alat atau integrasi wajib tidak diuji sepenuhnya |
| `11-MCPServerHandsOnLabs/10-Deployment` | Runtime BELUM DISAHKAN; inventori statik sahaja | DISEKAT | Persediaan README sahaja yang bersih, runtime/panggilan alat atau integrasi wajib tidak diuji sepenuhnya |
| `11-MCPServerHandsOnLabs/11-Monitoring` | Runtime BELUM DISAHKAN; inventori statik sahaja | DISEKAT | Persediaan README sahaja yang bersih, runtime/panggilan alat atau integrasi wajib tidak diuji sepenuhnya |
| `11-MCPServerHandsOnLabs/12-Best-Practices` | Runtime BELUM DISAHKAN; inventori statik sahaja | DISEKAT | Persediaan README sahaja yang bersih, runtime/panggilan alat atau integrasi wajib tidak diuji sepenuhnya |

<!-- /audit:sample-results -->

### Perintah dan output yang diperhatikan

| Pemeriksaan | Perintah | Bukti yang diperhatikan |
|---|---|---|
| Pemeriksaan projek npm | Dalam setiap satu daripada 17 projek: `npm ci --ignore-scripts --no-audit --no-fund`, binaan yang diisytiharkan, ujian yang diisytiharkan jika ada | 14 himpunan perintah lulus, 3 gagal. Kebanyakan projek tidak mempunyai ujian. Skrip kitar hayat sengaja dinyahaktifkan, jadi ini bukan pelaksanaan literal bagi setiap prosedur persediaan README. |
| Regresi kalkulator | JavaScript `npm test`; TypeScript `npm test` membina kemudian menjalankan ujian kongsi | Kedua-duanya lulus. Sebelum pembaikan, teks permulaan stdout menyebabkan penghuraian JSON gagal. Keempat-empat alat aritmetik dan pembahagian dengan sifar telah diperiksa. |
| Pengesahan TypeScript | `npm run build` dan `npm test` | Binaan dan 12 ujian lulus. Log masuk melalui penyedia kebenaran luaran tidak diuji. |
| Kalkulator Python | `python -m pytest -q`; sedia ada `test_calculator.py` | Dua ujian pytest dan semakan terus fungsi/protokol lulus. |
| Sidecar kebolehpercayaan | `python -m unittest discover` dalam direktori contohnya | Enam ujian lulus, termasuk kes kegagalan/mula semula/serentak. |
| Ujian ringkas protokol Stdio | Setempat sesi `smoke-stdio.py` memulakan setiap pelayan dan menghantar JSON-RPC | 14 LULUS, 1 DISEKAT. Penemuan atau pemulaan legasi, penyenaraian alat berulang, panggilan alat selamat yang disemak, sumber terdedah/templat dan gesaan telah diuji. Medan moden yang wajib `resultType` dan cache telah diperiksa. |
| Sintaks Python | Huraikan semua fail Python bahasa Inggeris yang dijejak dengan `ast.parse` | 39 fail berjaya dihuraikan. Ini tidak membuktikan ketepatan runtime. |
| Pemulihan kunci makmal | `python -m uv sync --project <lab> --frozen --offline --no-dev --python <audit-python>` | Kedua-dua fail kunci kanonik akhir dipulihkan; 38 pakej setiap satu. Pemeriksaan ringkas menggunakan persekitaran makmal yang tepat ini. |

Projek TypeScript lanjutan dan MCP Apps my-app berjaya dibina, tetapi skrip
ujiannya yang diisytiharkan ialah ruang letak yang gagal. Basic-host tidak dapat menyelesaikan pemasangan
bersih kerana cermin yang dikonfigurasikan memulangkan 404 untuk artifak yang diperlukan.
Jangan senyap-senyap membuang kegagalan ini atau menganggap sampel telah diuji sepenuhnya.

Node 24.23.0 dan Python 3.13.14 digunakan dalam alat audit terpencil. Hos tersebut
mempunyai runtime .NET tetapi tiada SDK .NET, dan tiada toolchain Java/Maven atau Rust/Cargo.
Binaan, ujian, pengimbas asli dan pemeriksaan protokol langsung tersebut **BELUM DISAHKAN**.
Tiada perubahan runtime global dibuat pada mesin kongsi.

Kod berasaskan awan, persaraan model/ketersediaan penggunaan, Azure
konfigurasi, aliran penyedia OAuth langsung, pengasingan RLS pangkalan data,
interaksi VS Code dan tingkah laku HTTP di luar ujian pengesahan kekal **BELUM DISAHKAN**.
Tiada bukti kelayakan diberikan. Alias penggunaan tidak boleh dianggap sebagai
ID model kanonik. Tidak semua petikan README disusun atau dibandingkan dengan
pelaksanaannya, dan ujian ringkas yang tiada tidak ditambah merentas semua makmal.

## Penemuan keselamatan

### Semakan kandungan

Panduan keselamatan sumber [panduan keselamatan sumber](./02-Security/mcp-security-best-practices.md)
sedia ada telah merangkumi pengesahan khalayak token, tiada pasang terus, pemegang terikat pemanggil,
keistimewaan minimum, sempadan input, perubahan takrifan alat dan persetujuan proksi.
Sampel [sampel pengesahan](./02-Security/samples/cimd-dcr-auth/README.md) membezakan
pengesahan pelayan sumber daripada tanggungjawab pelayan/kebenaran klien,
mengutamakan CIMD, mendokumenkan kawalan PKCE dan SSRF, serta telah menguji JWT dan
ujian skop. Pemerhatian ini bukan semakan menyeluruh bagi setiap petikan keselamatan.

<!-- audit:security-coverage -->

| Topik | Penilaian | Bukti fail/baris |
|---|---|---|
| OAuth 2.1 / PKCE | Terdapat dalam persediaan pengesahan; aliran penyedia langsung BELUM DISAHKAN | `02-Security/samples/cimd-dcr-auth/README.md:88` |
| Metadata sumber terlindung dan penunjuk sumber | Terdapat dalam panduan pengesahan; kesalingoperasian merentas penyedia BELUM DISAHKAN | `02-Security/samples/cimd-dcr-auth/README.md:25`; `02-Security/samples/cimd-dcr-auth/README.md:160` |
| Pengesahan khalayak / tiada pasang terus | Terdapat; JWT/ujian skop lulus dalam sampel pengesahan | `02-Security/mcp-security-best-practices.md:42` |
| Pengesahan penerbit RFC 9207 | Peraturan penerbit tiada secara bersyarat telah dibetulkan; aliran pelayar klien BELUM DISAHKAN | `01-CoreConcepts/mcp-2026-07-28.md:184` |
| CIMD diutamakan / DCR tidak lagi disyorkan | Terdapat; pengelasan mekanisme diuji | `02-Security/samples/cimd-dcr-auth/README.md:7` |
| Wakil keliru | Terdapat; pelaksanaan proksi lengkap BELUM DISAHKAN | `02-Security/mcp-security-best-practices.md:124` |
| SSRF | Didokumenkan sebagai tanggungjawab pelayan kebenaran; keluasan pelaksanaan BELUM DISAHKAN | `02-Security/samples/cimd-dcr-auth/README.md:263` |
| Rampasan sesi dan pemegang | Terdapat untuk pemegang; semua sesi legasi yang dikekalkan BELUM DISAHKAN | `02-Security/mcp-security-best-practices.md:56` |
| Suntikan gesaan, keracunan dan rug pull | Sempadan/kawalan perubahan metadata tersedia; keberkesanan BELUM DISAHKAN | `02-Security/mcp-security-best-practices.md:76` |
| Keistimewaan minimum dan pengesahan input | Terdapat; bukan bukti bahawa setiap contoh terbenam menguatkuasakannya | `02-Security/mcp-security-best-practices.md:83` |
| Gelung balik / Asal / Pengikatan semula DNS | BELUM DISAHKAN merentas semua contoh HTTP | `03-GettingStarted/11-simple-auth/README.md:235` |
| Pengendalian rahsia dan token/Pengelogan PII | Liputan pengimbas separa; sejarah dan semua laluan pengelogan BELUM DISAHKAN | `02-Security/mcp-security-best-practices.md:45` |
| Entra ID dan RLS pangkalan data | Teks terpilih diperiksa; pengasingan penyewa dan aliran identiti langsung BELUM DISAHKAN | `05-AdvancedTopics/mcp-security-entra/README.md:85`; `11-MCPServerHandsOnLabs/02-Security/README.md:80` |

<!-- /audit:security-coverage -->

Teks pengajaran yang dibetulkan menerangkan penolakan`iss` penerbit yang tiada secara bersyarat,
keadaan MRTR yang dilindungi integriti, dan kebenaran pada setiap operasi pemegang.
Pangkalan data, OAuth lanjutan, Entra ID dan contoh terbenam besar yang lain
masih memerlukan semakan runtime dan semakan semantik baris demi baris. Tiada dakwaan dibuat bahawa
semua pengendalian kebenaran, shell, SQL, laluan fail, Origin, pengelogan token atau PII
adalah selamat.

### Liputan semakan kod

Pembantu semakan keselamatan yang tersedia dalam persekitaran ini hanya menerima fail yang berubah
dan menolak semakan garis dasar apabila diff awal kosong. Oleh itu,
respons diff kosongnya **bukan** penilaian kerentanan garis dasar.
Tiada kerentanan sumber garis dasar baharu yang disahkan secara bebas didakwa di sini.

| # | Keterukan | Fail | Baris | Kerentanan | Keyakinan |
|---|----------|------|-------|---------------|------------|

Jadual kosong merekodkan **semakan garis dasar yang tidak lengkap,**, bukannya risiko repositori sifar.
Amaran kebergantungan yang diketahui disenaraikan sepenuhnya dalam Daftar Amaran terhad.
Penemuan sumber yang mungkin sensitif mesti dikendalikan mengikut MSRC, bukan isu awam.

### Pengimbas kebergantungan dan rahsia

| Pengimbas | Keputusan | Had liputan |
|---|---|---|
| `npm audit --package-lock-only --json` | Dicuba untuk semua 17 manifes npm; sebahagian besarnya disekat oleh HTTP 429 pada perkhidmatan audit yang dikonfigurasikan | Audit projek pengesahan yang berjaya kemudian masih melaporkan nasihat diketahui yang belum diselesaikan. Akses terus kepada pendaftaran gagal akibat TLS. Kegagalan bukan keputusan kerentanan sifar; liputan nasihat baharu masih belum disahkan. |
| `pip-audit` | Tiada kerentanan diketahui dalam kelima-lima sasaran resolusi manifes Python/yang disemak | Persekitaran Kalkulator, keperluan lanjutan, keperluan kajian kes terkekang dan kedua-dua persekitaran makmal beku yang tepat. pip alat yang pada mulanya lapuk telah dinaik taraf dalam persekitaran terpencil dan diaudit semula. Ini ialah resolusi baharu atau pemeriksaan persekitaran tepat seperti yang dikenal pasti, bukannya imbasan semua fail kunci sejarah. |
| Imbasan asli NuGet | **BELUM DISAHKAN** | `dotnet list package --vulnerable --include-transitive` memerlukan SDK yang tiada. |
| OWASP dependency-check | **BELUM DISAHKAN** | Java/Alat Maven tiada. |
| `cargo audit` | **BELUM DISAHKAN** | Rust/Alat Cargo tiada. Empat amaran Rust kekal didokumenkan. |
| `govulncheck` | Tidak berkenaan | Tiada manifes Go dikesan. |
| Gitleaks 8.30.1 | Tiga calon pepohon kerja yang disunting | Triage persendirian mengenal pasti satu penggantian shell yang bukan rahsia dan dua JWT dokumentasi yang telah luput. Kesahan tandatangan dan penerimaan semasa token tersebut masih belum disahkan; tiada satu pun disahkan sebagai bukti kelayakan aktif. Terjemahan yang dijana, kebergantungan dan binaan dikecualikan. Sejarah Git tidak diimbas. |

Tiada nasihat aplikasi baharu yang disahkan dikenal pasti selain daftar aktif
melalui imbasan tambahan yang telah selesai. Imbasan asli yang tidak lengkap bermakna ini bukan
bukti bahawa GitHub menemui setiap isu. Jika calon itu ialah bukti kelayakan sebenar, anggap
ia telah terjejas: pemilik mesti memutarnya serta-merta dan memutuskan tentang penulisan semula
sejarah. Jangan salin nilai token ke dalam isu, PR atau laporan ini.

### Tetapan keselamatan repositori

Tetapan hanya diperiksa; tiada yang diubah.

| Tetapan | Pemerhatian | Tindakan yang disyorkan |
|---|---|---|
| Amaran Dependabot | Akses baca berfungsi kepada 185 amaran langsung; titik akhir tetapan HTTP 404 | Pentadbir harus mengesahkan tetapan dan membenarkan pengiraan semula selepas cantuman. |
| Kemas kini keselamatan | **BELUM DISAHKAN: HTTP 404** | Pengesahan pentadbir diperlukan; ketiadaan PR Dependabot terbuka bukan bukti bahawa kemas kini dinyahdayakan. |
| Kemas kini versi | Tiada yang dijejak `.github/dependabot.yml` atau `.yaml` ditemui | Tambahkan liputan bagi setiap direktori manifes dan ekosistem selepas semakan penyelenggara. |
| Persediaan lalai CodeQL/bahasa | **BELUM DISAHKAN: HTTP 403**, keizinan pentadbir diperlukan; tiada aliran kerja CodeQL dijejak ditemukan | Sahkan konfigurasi sebenar dan liputan bagi bahasa yang tersedia. |
| Pengimbasan rahsia/perlindungan tolakan | **BELUM DISAHKAN**: titik akhir amaran 404, tetapan keselamatan repositori tiada dalam respons | Pentadbir mesti membezakan ciri yang dinyahdayakan daripada akses yang tidak mencukupi. |
| Pelaporan kerentanan persendirian | API memulangkan secara jelas `enabled: false` | Sahkan dasar dengan penyelenggara; MSRC ialah saluran pelaporan yang didokumenkan. Jangan dayakan saluran pelaporan pesaing tanpa kelulusan. |

## Isu dokumentasi

Pemeriksa pautan menghuraikan **158 fail Markdown bahasa Inggeris**, dan menemukan **599 pautan tempatan
serta** 601 sasaran luaran unik **sebelum laporan baharu.** sebelum laporan baharu.
Ia menemukan 583 laluan tempatan sedia ada dan 16 kejadian laluan tiada. Keputusan luaran
ialah 530 boleh dicapai, 34 HTTP 404/410 calon disahkan dengan GET,
27 respons HTTP yang belum disahkan, 9 kegagalan rangkaian dan 1 contoh URL tempatan/yang dilangkau.
404 yang memerlukan pengesahan atau bergantung pada konteks mungkin tidak menunjukkan sumber telah ditamatkan.

<!-- audit:links -->

| Sumber | Sasaran | Penemuan |
|---|---|---|
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab3/code/weather_mcp/README.md` | `.vscode/tasks.json` | Laluan tiada (4 kejadian) |
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab3/code/weather_mcp/README.md` | `.vscode/launch.json` | Laluan tiada (2 kejadian) |
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab3/code/weather_mcp/README.md` | `.aitk/mcp.json` | Laluan tiada (2 kejadian) |
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab4/code/github_mcp_server/README.md` | `.vscode/tasks.json` | Laluan tiada (4 kejadian) |
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab4/code/github_mcp_server/README.md` | `.vscode/launch.json` | Laluan tiada (2 kejadian) |
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab4/code/github_mcp_server/README.md` | `.aitk/mcp.json` | Laluan tiada (2 kejadian) |
| `02-Security/azure-content-safety.md` | https://learn.microsoft.com/azure/ai-services/content-safety/concepts/prompt-shield | GET 404; pengganti BELUM DISAHKAN |
| `02-Security/azure-content-safety.md` | https://learn.microsoft.com/rest/api/contentsafety/ | GET 404; pengganti BELUM DISAHKAN |
| `02-Security/azure-content-safety.md` | https://learn.microsoft.com/azure/ai-services/content-safety/quickstart-csharp | GET 404; pengganti BELUM DISAHKAN |
| `02-Security/azure-content-safety.md` | https://learn.microsoft.com/azure/ai-services/content-safety/quickstart-client-libraries-rest-api | GET 404; pengganti BELUM DISAHKAN |
| `02-Security/azure-content-safety.md` | https://learn.microsoft.com/azure/ai-services/content-safety/concepts/best-practices | GET 404; pengganti BELUM DISAHKAN |
| `02-Security/mcp-best-practices.md` | https://learn.microsoft.com/azure/architecture/example-scenario/confidential/end-to-end-encryption | GET 404; pengganti BELUM DISAHKAN |
| `02-Security/mcp-best-practices.md` | https://learn.microsoft.com/azure/architecture/guide/responsible-ai/responsible-ai-overview | GET 404; pengganti BELUM DISAHKAN |
| `02-Security/mcp-best-practices.md` | https://learn.microsoft.com/security/engineering/devsecops | GET 404; pengganti BELUM DISAHKAN |
| `02-Security/mcp-best-practices.md` | https://learn.microsoft.com/security/engineering/infrastructure-security | GET 404; pengganti BELUM DISAHKAN |
| `03-GettingStarted/01-first-server/README.md`; `03-GettingStarted/README.md` | https://learn.microsoft.com/samples/azure-samples/mcp-container-ts/mcp-container-ts/ | GET 404; pengganti BELUM DISAHKAN |
| `03-GettingStarted/01-first-server/README.md`; `03-GettingStarted/README.md` | https://learn.microsoft.com/samples/azure-samples/openai-mcp-agent-dotnet/openai-mcp-agent-dotnet/ | GET 404; pengganti BELUM DISAHKAN |
| `03-GettingStarted/02-client/README.md` | https://github.com/modelcontextprotocol/csharp-sdk/blob/main/src/ModelContextProtocol/Client/ | GET 404; pengganti BELUM DISAHKAN |
| `03-GettingStarted/03-llm-client/README.md` | https://platform.openai.com/docs/libraries/rust#rust | GET 404; pengganti BELUM DISAHKAN |
| `04-PracticalImplementation/README.md` | https://github.com/orgs/modelcontextprotocol/discussions/246 | GET 404; pengganti BELUM DISAHKAN |
| `05-AdvancedTopics/README.md` | https://learn.microsoft.com/en-us/ai-services/ | GET 404; pengganti BELUM DISAHKAN |
| `05-AdvancedTopics/mcp-contextengineering/README.md` | https://learn.microsoft.com/en-us/azure/ai-services/openai/concepts/context-window | GET 404; pengganti BELUM DISAHKAN |
| `05-AdvancedTopics/mcp-contextengineering/README.md` | https://www.microsoft.com/en-us/research/blog/retrieval-augmented-generation-rag-and-frontier-models/ | GET 404; pengganti BELUM DISAHKAN |
| `06-CommunityContributions/README.md`; `11-MCPServerHandsOnLabs/README.md`; `11-MCPServerHandsOnLabs/README.md`; `12-tooling/README.md`; `12-tooling/README.md`; `README.md` | https://github.com/orgs/modelcontextprotocol/discussions | GET 404; pengganti BELUM DISAHKAN |
| `07-LessonsfromEarlyAdoption/README.md`; `07-LessonsfromEarlyAdoption/README.md`; `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab2/README.md` | https://github.com/microsoft/files-mcp-server | GET 404; pengganti BELUM DISAHKAN |
| `07-LessonsfromEarlyAdoption/microsoft-mcp-servers.md`; `07-LessonsfromEarlyAdoption/microsoft-mcp-servers.md` | https://code.visualstudio.com/docs/copilot/copilot-mcp | GET 404; pengganti BELUM DISAHKAN |
| `07-LessonsfromEarlyAdoption/microsoft-mcp-servers.md` | https://devblogs.microsoft.com/azure-sql/introducing-mssql-mcp-server/ | GET 404; pengganti BELUM DISAHKAN |
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/README.md`; `11-MCPServerHandsOnLabs/09-VS-Code/README.md` | https://modelcontextprotocol.io/docs/best-practices | GET 404; pengganti BELUM DISAHKAN |
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab3/README.md` | https://modelcontextprotocol.io/docs/sdk/python | GET 404; pengganti BELUM DISAHKAN |
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab3/README.md` | https://code.visualstudio.com/docs/ai/ai-toolkit | GET 404; pengganti BELUM DISAHKAN |
| `11-MCPServerHandsOnLabs/02-Security/README.md`; `11-MCPServerHandsOnLabs/04-Database/README.md`; `11-MCPServerHandsOnLabs/06-Tools/README.md` | https://www.postgresql.org/docs/current/security.html | GET 404; pengganti BELUM DISAHKAN |
| `11-MCPServerHandsOnLabs/02-Security/README.md`; `11-MCPServerHandsOnLabs/04-Database/README.md` | https://docs.microsoft.com/azure/architecture/patterns/multitenancy | GET 404; pengganti BELUM DISAHKAN |
| `11-MCPServerHandsOnLabs/07-Semantic-Search/README.md` | https://platform.openai.com/docs/guides/embeddings/what-are-embeddings | GET 404; pengganti BELUM DISAHKAN |
| `11-MCPServerHandsOnLabs/07-Semantic-Search/README.md` | https://www.pinecone.io/learn/vector-search-optimization/ | GET 404; pengganti BELUM DISAHKAN |
| `11-MCPServerHandsOnLabs/07-Semantic-Search/README.md` | https://weaviate.io/blog/vector-search-best-practices | GET 404; pengganti BELUM DISAHKAN |
| `11-MCPServerHandsOnLabs/07-Semantic-Search/README.md` | https://blog.vespa.ai/hybrid-search/ | GET 404; pengganti BELUM DISAHKAN |
| `11-MCPServerHandsOnLabs/11-Monitoring/README.md` | https://cloud.google.com/architecture/framework/reliability/monitoring-alerting-logging | GET 404; pengganti BELUM DISAHKAN |
| `11-MCPServerHandsOnLabs/12-Best-Practices/README.md`; `12-tooling/01-copilot-app/README.md` | https://github.com/microsoft/MCP-Server-and-PostgreSQL-Sample-Retail/discussions | GET 404; pengganti BELUM DISAHKAN |
| `README.md` | https://GitHub.com/microsoft/mcp-for-beginners/watchers | GET 404; pengganti BELUM DISAHKAN |
| `README.md` | https://GitHub.com/microsoft/mcp-for-beginners/stargazers | GET 404; pengganti BELUM DISAHKAN |

<!-- /audit:links -->

Pautan HTML mentah, sauh tajuk, URL yang dijana secara dinamik dan URL di dalam
contoh berpagar tidak diperiksa secara menyeluruh. Bukti terhad mengekalkan
semua pemetaan sumber/URL. Tiada URL pengganti diteka semata-mata untuk memuaskan
semakan.

README root dan panduan pembelajaran kini memautkan audit ini dan membezakan sampel
warisan daripada ketersediaan SDK semasa. Changelog merekodkan pembetulan ini.
README kedua-dua kalkulator mendokumentasikan protokol warisan, ujian dan keperluan
stderr sebenar mereka. Snippet lain dan keseluruhan jadual kurikulum belum
dipadankan secara menyeluruh dengan setiap kebergantungan yang berubah.

PR #1279 menaikkan keperluan minimum TypeScript README untuk pelayan pertama, klien dan klien LLM
kepada Node.js 20, selaras dengan adapter Hono yang dikunci dan bukannya menjanjikan
keserasian Node.js 18. Semua julat enjin Node yang dikunci dalam projek tersebut
menerima 20.0.0; ini ialah semakan metadata, bukannya pelaksanaan pada Node.js 20.

## Pemulihan mengikut keutamaan

| Keutamaan | Tindakan | Modul pemilik/peranan | Usaha |
|---|---|---|---|
| Kritikal | Semak dan gabungkan tiga PR yang skopnya ditetapkan, kemudian semak amaran sekali lagi; jangan anggap amaran ditutup secara automatik | Penyelenggara Modul 02, 03, 10 | S |
| Kritikal | Selesaikan kumpulan nasihat yang masih ada dan sahkan setiap laluan yang terjejas; halangan disenaraikan dalam daftar terhad | Penyelenggara Modul 03, 04, 10 dan sampel Rust | B |
| Tinggi | Triage calon rahsia secara tertutup dan amaran pengimbasan rahsia yang tidak boleh diakses; lakukan penggiliran hanya apabila kelayakan sebenar dikenal pasti | Pemilik keselamatan repositori, pemilik kelayakan | S |
| Tinggi | Lengkapkan semakan keselamatan sumber asas, imbasan ekosistem asli, semakan HTTP, semakan awan/dan pangkalan data, serta pemasangan bersih yang hanya berdasarkan README | Semua pemilik sampel | B |
| Tinggi | Pindahkan sampel SDK warisan dengan ujian regresi pada aras protokol; kekalkan label warisan yang jelas sehingga disahkan | Modul 03, 04, 09, 10 | B |
| Sederhana | Gantikan ujian ruang letak yang gagal dan tambah ujian asap yang tiada; lengkapkan bukti pelaksanaan bagi setiap sampel | Modul 03 dan makmal yang selebihnya | B |
| Sederhana | Padankan tiga amaran lapuk dengan graf kebergantungan cawangan lalai sebelum sebarang penolakan yang berasas | Pentadbir keselamatan repositori | R |
| Sederhana | Sahkan tetapan keselamatan dan tambah liputan kemas kini versi di bawah semakan penyelenggara | Pentadbir repositori | S |
| Rendah | Baiki pautan setempat yang disahkan dan sahkan pengganti bagi calon ralat 404 luaran | Modul 02 hingga 12 dan navigasi root | S |
| Rendah | Jana semula terjemahan selepas perubahan sumber bahasa Inggeris yang diluluskan digabungkan | Pemilik automasi terjemahan | R |

## Keputusan manusia

- Tetapkan pemilik yang bertanggungjawab untuk kumpulan amaran yang belum diselesaikan dan pelaksanaan sampel yang belum lengkap
  ; peranan pemilik dalam laporan ini bukan penugasan kepada individu yang dinamakan.
- Tentukan sama ada pelajaran warisan perlu dikekalkan atau migrasi SDK yang disahkan sepenuhnya perlu dibiayai.
- Pulihkan akses kepada artifak bertampalan yang tidak tersedia, atau pilih pengganti yang disokong
  selepas semakan keserasian. Jangan pintas semakan sijil.
- Tentukan sama ada amaran patut ditolak hanya selepas meneliti bukti kebolehgunaan terhad
  ; tiada penolakan dilakukan di sini.
- Jika mana-mana calon rahsia itu benar, putarkannya dan tentukan sama ada sejarah perlu
  ditulis semula. Tiada penggiliran kelayakan atau operasi sejarah yang memusnahkan data dicuba.
- Minta pentadbir mengesahkan tetapan pengimbas yang tidak boleh diakses dan menentukan sama ada
  pelaporan peribadi yang dinyahdayakan disengajakan di bawah dasar MSRC.
- Sediakan persekitaran ujian awan/dan pangkalan data yang diluluskan serta kelayakan melalui
  saluran selamat untuk pengesahan langsung yang masih belum selesai.

## Bukti dan keputusan

Sesi audit menyimpan eksport amaran sebelum dan/selepas yang bertanda masa, ralat API,
metadata keluaran rasmi, inventori dan JSON pin, log arahan npm,
`pip-audit` output, hasil semakan permintaan stdio yang tepat, hasil pautan dan
laporan Gitleaks yang telah disunting. Rujukan pendamping terhad merujuk artifak ini
tanpa melakukan commit kelayakan atau rekod keselamatan mentah yang disahkan.

**Terkini mengikut spesifikasi MCP terkini: sebahagian. Semua sampel berfungsi:
belum dipastikan. Selamat: belum dipastikan.** Asasnya terkini dan
kecacatan pengajaran dan kalkulator tertentu telah dibetulkan, tetapi lapan
pelayan yang diperhatikan masih menggunakan protokol warisan dan liputan keselamatan pelaksanaan yang ketara/belum disahkan.
Pertanyaan langsung terakhir masih menunjukkan **185 amaran Dependabot terbuka:
21 kritikal, 45 tinggi, 97 sederhana dan 22 rendah**. Tiga PR baharu mengeluarkan 149 kejadian amaran asal
daripada julat yang dilaporkan pada sistem setempat; tiga amaran langsung lain
telah pun selesai dalam main yang diaudit, dan 33 masih terjejas atau belum dipulihkan
secara setempat. Bilangan pengimbasan rahsia tidak diketahui, bukannya sifar.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan perkhidmatan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Walaupun kami berusaha untuk ketepatan, sila ambil maklum bahawa terjemahan automatik mungkin mengandungi kesilapan atau ketidaktepatan. Dokumen asal dalam bahasa asalnya harus dianggap sebagai sumber yang sahih. Untuk maklumat penting, terjemahan oleh manusia profesional adalah disyorkan. Kami tidak bertanggungjawab terhadap sebarang salah faham atau salah tafsir yang timbul daripada penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->