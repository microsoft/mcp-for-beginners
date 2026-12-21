# Panduan belajar MCP untuk Pemula

Ikuti lima tahap untuk memahami MCP, lalu membangun, mengamankan, dan menerapkan
integrasi Anda sendiri. Mulailah dari [README utama](./README.md), gunakan
peta
[glosarium](./00-Introduction/glossary.md) di dekat sini untuk istilah yang belum dikenal.

Pelajaran ini menargetkan [spesifikasi MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Spesifikasi dan titik masuk kurikulum yang ditautkan diperiksa pada
3 Desember 2026. Revisi target suatu pelajaran bukan jaminan bahwa setiap
host atau layanan eksternal mendukungnya; ikuti catatan kompatibilitas pelajaran tersebut.

## Pilih jalur Anda

- **Baru mengenal MCP:** Mulai dari [Memahami](#stage-1-understand), lalu selesaikan
  [Membangun](#stage-2-build), [Mengamankan](#stage-3-secure), dan
  [Menerapkan](#stage-4-apply) sebelum memilih topik [Pendalaman](#stage-5-go-further) .
- **Jalur cepat opsional:** [00](./00-Introduction/README.md) ->
  [01](./01-CoreConcepts/README.md) ->
  [03.01](./03-GettingStarted/01-first-server/README.md) ->
  [03.02](./03-GettingStarted/02-client/README.md) ->
  [03.13](./03-GettingStarted/13-mcp-inspector/README.md) ->
  [02](./02-Security/README.md).
  **Perkiraan 180-345 menit (sekitar 3-6 jam), belum termasuk penyiapan.** Jalur ini
  melewati pelajaran Membangun; pelajari kembali dari [Tahap 2](#stage-2-build) sebelum
  mengandalkan klien LLM, integrasi host, atau transport jarak jauh.
- **Sudah membuat server lokal:** Periksa pencapaian Memahami dan Membangun,
  lalu mulai dari Mengamankan. Pilih satu bahasa, bukan setiap implementasi.
- **Belajar tanpa akses cloud:** Ikuti Memahami dan latihan
  server/serta klien lokal di Membangun. Latihan penyedia model, penyedia identitas, dan
  deployment memiliki prasyarat terpisah; jangan menyediakan layanan
  hanya untuk membaca kurikulum.

## Sebelum memulai

Memahami tidak memerlukan pengalaman MCP atau akun cloud. Untuk Membangun, Anda harus terbiasa
mengedit file dan menjalankan perintah terminal dalam salah satu bahasa yang didukung.
Gunakan [Panduan memulai](./03-GettingStarted/README.md) untuk menyiapkan
runtime, pengelola paket, dan editor bahasa tersebut. Setiap README contoh menyediakan
dependensi dan perintahnya sendiri.

Sebuah [host](./00-Introduction/glossary.md#host) mengelola akses dan izin model;
kliennya [berkomunikasi](./00-Introduction/glossary.md#client) dengan
[server](./00-Introduction/glossary.md#server). Model dapat mengusulkan pemanggilan
[tool](./00-Introduction/glossary.md#tool) , tetapi bukan klien MCP.
Mulailah dengan kalkulator lokal sebelum menghubungkan data nyata atau tool yang dapat menulis.

**Tingkat menjelaskan keterampilan awal:** Pemula berarti belum pernah bekerja dengan MCP;
menengah berarti Anda dapat membangun dan memeriksa tool lokal; tingkat lanjut berarti Anda
juga dapat mengujinya dan menjelaskan batas otorisasinya.

**Semua durasi adalah perkiraan perencanaan, bukan waktu penyelesaian yang terukur.** Alokasikan
20-40 menit untuk membaca konsep atau studi kasus, 45-90 menit untuk pelajaran praktik biasa,
dan 60-120 menit untuk integrasi tingkat lanjut. Pengecualian
dicantumkan di bawah. Durasi tidak mencakup pemasangan runtime, unduhan, penyediaan cloud,
dan pemecahan masalah. Indeks navigasi dan solusi bahasa alternatif
bukan pelajaran tambahan yang memerlukan waktu.

## Jalur pembelajaran lima tahap

| Tahap | Tujuan | Siap melanjutkan ketika Anda dapat... |
| --- | --- | --- |
| [1. Memahami](#stage-1-understand) | Menjelaskan protokol dan batas-batasnya | Membedakan host, klien, server, tool, resource, dan prompt. |
| [2. Membangun](#stage-2-build) | Menjalankan dan memeriksa server dan klien lokal | Memanggil tool, memeriksa argumen dan hasilnya, serta menjelaskan transportnya. |
| [3. Mengamankan](#stage-3-secure) | Melindungi akses sebelum membagikan integrasi | Membedakan autentikasi dari otorisasi dan menolak operasi yang tidak diotorisasi. |
| [4. Menerapkan](#stage-4-apply) | Menguji dan menggunakan integrasi dalam skenario nyata | Menunjukkan pengujian yang berhasil, menjelaskan kegagalan, dan membenarkan kontrol deployment. |
| [5. Pendalaman](#stage-5-go-further) | Memilih spesialisasi atau berkontribusi | Menyelesaikan cabang yang dipilih dan mendokumentasikan asumsi serta batasannya. |

Setiap pelajaran memiliki satu **tahap utama** di bawah ini. Nomor folder tetap stabil:
urutan pembelajaran tidak selalu sama dengan urutan direktori. README pendukung untuk contoh dan solusi
termasuk dalam tahap yang sama dengan pelajaran induknya. Referensi dan
glosarium dapat digunakan kembali pada tahap apa pun.

## Tahap 1: Memahami

**Prasyarat:** Tidak memerlukan pengalaman MCP. **Tingkat:** Pemula.
Baca dengan urutan ini; gunakan glosarium sebagai referensi, bukan untuk dihafalkan.

| Urutan | Pelajaran | Perkiraan waktu |
| --- | --- | --- |
| 1 | [00 Pengantar](./00-Introduction/README.md) | 20-40 menit |
| 2 | [01 Konsep inti](./01-CoreConcepts/README.md) | 20-40 menit |
| 3 | [Spesifikasi 2026-07-28](./01-CoreConcepts/mcp-2026-07-28.md) | 20-40 menit |

**Pemeriksaan:** Jelaskan cara host menggunakan klien untuk memanggil server, dan berikan
masing-masing satu contoh [resource](./00-Introduction/glossary.md#resource),
[prompt](./00-Introduction/glossary.md#prompt), dan tool. Jelaskan mengapa deskripsi tool
tidak memberikan izin untuk menjalankannya. Lanjutkan ke Membangun.

## Tahap 2: Membangun

**Prasyarat:** Lulus pemeriksaan Memahami dan memiliki satu lingkungan pemrograman yang telah dikonfigurasi.
**Tingkat:** Pemula. Mulailah dengan
[penyiapan lingkungan](./03-GettingStarted/README.md), lalu ikuti urutan inti.
Klien LLM memerlukan konfigurasi penyedia yang dijelaskan dalam pelajaran tersebut;
jangan menyimpan kredensial dalam file sumber.

| Urutan | Pelajaran | Perkiraan waktu |
| --- | --- | --- |
| 1 | [03.01 Server pertama Anda](./03-GettingStarted/01-first-server/README.md) | 45-90 menit |
| 2 | [03.02 Klien](./03-GettingStarted/02-client/README.md) | 45-90 menit |
| 3 | [03.03 Klien dengan LLM](./03-GettingStarted/03-llm-client/README.md) | 45-90 menit |
| 4 | [03.04 Integrasi VS Code](./03-GettingStarted/04-vscode/README.md) | 45-90 menit |
| 5 | [03.05 Transport stdio](./03-GettingStarted/05-stdio-server/README.md) | 45-90 menit |
| 6 | [03.06 Streamable HTTP](./03-GettingStarted/06-http-streaming/README.md) | 45-90 menit |
| 7 | [03.13 MCP Inspector](./03-GettingStarted/13-mcp-inspector/README.md) | 30-45 menit |
| Opsional | [03.07 Microsoft Foundry Toolkit](./03-GettingStarted/07-aitk/README.md) | 45-90 menit |
| Opsional | [03.12 Konfigurasi host MCP](./03-GettingStarted/12-mcp-hosts/README.md) | 45-90 menit |
| Opsional – perlu cloud | [03.16 Apa itu Foundry Toolbox?](./03-GettingStarted/16-foundry-toolbox/README.md) (Azure, sumber daya berbayar) | 30-45 menit |

Untuk 03.02, [contoh klien lengkap](./03-GettingStarted/02-client/complete_examples.md)
adalah materi pendukung opsional, bukan langkah inti lain yang memerlukan waktu.

Pelajaran opsional adalah latihan alternatif menggunakan/tool host, bukan prasyarat
untuk setiap pelajaran selanjutnya. Ikuti persyaratan editor dan akun yang dicantumkan.
Jika Anda tidak memiliki akun penyedia model, selesaikan pekerjaan server lokal/dan klien
serta transport terlebih dahulu, lalu kerjakan latihan LLM nanti.

Untuk Inspector, gunakan rilis 2.18.0 yang telah diperbaiki dan pilih protokol modern.
Jika registri Anda tidak memiliki versi tersebut,
[panduan Inspector](./03-GettingStarted/13-mcp-inspector/README.md) menautkan ke
alternatif CLI yang dibangun dari sumber. Jangan menggantinya dengan rilis 2.17.0 yang terdampak.

**Pemeriksaan:** Lakukan pemanggilan kalkulator melalui klien Anda, periksa hasilnya,
dan jelaskan [stdio](./00-Introduction/glossary.md#stdio) dibandingkan dengan
[Streamable HTTP](./00-Introduction/glossary.md#streamable-http).
Jika bermanfaat, praktikkan sekarang pemeriksaan lokal dari [03.08 Pengujian](./03-GettingStarted/08-testing/README.md)
; tahap utamanya adalah Menerapkan. Gunakan contoh tanpa autentikasi hanya secara lokal,
lalu lanjutkan ke Mengamankan sebelum menggunakan data sensitif atau membagikan server.

## Tahap 3: Mengamankan

**Prasyarat:** Lulus pemeriksaan Membangun. **Tingkat:** Menengah untuk praktik langsung;
gambaran umum keamanan dapat diikuti pemula. Bacaan pendukung memiliki
tingkatnya masing-masing di bawah ini.
Baca gambaran umum sebelum menambahkan kredensial ke aplikasi Anda.

| Urutan | Pelajaran | Perkiraan waktu |
| --- | --- | --- |
| 1 | [02 Gambaran umum keamanan](./02-Security/README.md) | 20-40 menit |
| 2 | [03.11 Autentikasi sederhana](./03-GettingStarted/11-simple-auth/README.md) | 60-120 menit |
| 3 | [05 Otorisasi OAuth](./05-AdvancedTopics/mcp-oauth2-demo/README.md) | 60-120 menit |
| 4 | [05 Microsoft Entra ID](./05-AdvancedTopics/mcp-security-entra/README.md) | 60-120 menit |

Latihan Entra memerlukan konfigurasi aplikasi/tenant yang dijelaskan dalam
README-nya. Pelajari desainnya tanpa menyiapkan apa pun jika Anda tidak memiliki akses tersebut.
Autentikasi dasar atau demonstrasi
[JWT](./00-Introduction/glossary.md#json-web-token-jwt) mandiri bukanlah pengganti
aliran otorisasi HTTP MCP.

Gunakan bacaan pendukung ini sesuai kebutuhan; semuanya termasuk dalam tahap Mengamankan. Daftar periksa
perusahaan adalah referensi opsional, bukan prasyarat untuk server lokal pertama.

| Bacaan atau latihan | Tingkat | Perkiraan waktu |
| --- | --- | --- |
| [Praktik terbaik keamanan](./02-Security/mcp-security-best-practices.md) | Menengah hingga tingkat lanjut | 30 menit |
| [Kontrol keamanan](./02-Security/mcp-security-controls.md) | Tingkat lanjut | 40 menit |
| [Referensi cepat praktik terbaik](./02-Security/mcp-best-practices.md) | Menengah | 30 menit |
| [Konsep Azure Content Safety](./02-Security/azure-content-safety.md) | Pemula hingga menengah | 20 menit |
| [Implementasi Azure Content Safety](./02-Security/azure-content-safety-implementation.md) (referensi desain) | Menengah | 20 menit |
| [Perbandingan CIMD dan DCR lama](./02-Security/samples/cimd-dcr-auth/README.md) | Tingkat lanjut | 60-120 menit |

[CIMD](./00-Introduction/glossary.md#client-id-metadata-document-cimd) menjelaskan
metadata klien; [DCR](./00-Introduction/glossary.md#dynamic-client-registration-dcr)
adalah alternatif pendaftaran yang sudah usang.

**Pemeriksaan:** Jelaskan [autentikasi](./00-Introduction/glossary.md#authentication)
dibandingkan dengan [otorisasi](./00-Introduction/glossary.md#authorization), identifikasi
layanan yang dituju oleh token akses, dan tunjukkan penolakan permintaan
yang tidak diotorisasi dalam latihan lokal Anda. Pelajaran OAuth dan Entra ada
di sini meskipun disimpan dalam modul 05. Pelajari kembali sebelum pelajaran
deployment dan integrasi Pendalaman apa pun yang bergantung pada identitas.

## Tahap 4: Menerapkan

**Prasyarat:** Lulus pemeriksaan Mengamankan. **Tingkat:** Menengah.
Kembali ke modul 03 untuk pengujian dan deployment, lalu terapkan keterampilan itu di
modul 04, tinjau keandalan di 08, dan pilih studi kasus dari 09.
Deployment memerlukan prasyarat khusus platform yang dijelaskan dalam pelajarannya dan dapat
menimbulkan biaya; desain deployment bukan bukti bahwa suatu lingkungan siap digunakan.

| Urutan | Pelajaran | Perkiraan waktu |
| --- | --- | --- |
| 1 | [03.08 Pengujian](./03-GettingStarted/08-testing/README.md) | 45-90 menit |
| 2 | [03.09 Deployment](./03-GettingStarted/09-deployment/README.md) | 60-120 menit |
| 3 | [04 Implementasi praktis](./04-PracticalImplementation/README.md) | 60-120 menit |
| 4 | [04 Paginasi](./04-PracticalImplementation/pagination/README.md) | 45-90 menit |
| Latihan opsional | [04 Caching](./04-PracticalImplementation/caching/README.md) | 30-45 menit |
| 5 | [08 Praktik terbaik](./08-BestPractices/README.md) | 20-40 menit |
| Latihan opsional | [08 Sidecar keandalan](./08-BestPractices/reliability-sidecars/README.md) | 60-120 menit |
| Latihan opsional | [08 Desain tool](./08-BestPractices/tool-design/README.md) | 60-90 menit |
| 6 | [09 Gambaran umum studi kasus](./09-CaseStudy/README.md) | 20-40 menit |

Pilih studi kasus setelah latihan inti. Studi kasus ini merupakan pilihan alternatif, bukan
kewajiban untuk men-deploy setiap layanan yang dirujuk:

| Studi kasus | Perkiraan waktu |
| --- | --- |
| [Agen perjalanan](./09-CaseStudy/travelagentsample.md) | 20-40 menit |
| [Azure DevOps dan YouTube](./09-CaseStudy/UpdateADOItemsFromYT.md) | 20-40 menit |
| [Pengambilan dokumentasi, rencana belajar, dan integrasi editor](./09-CaseStudy/docs-mcp/README.md) | 45-90 menit |
| [Azure API Management](./09-CaseStudy/apimsample.md) | 20–40 menit |
| [GitHub MCP Registry](./09-CaseStudy/README.md#7-github-mcp-registry--accelerating-agentic-integration) | 20–40 menit |
| [Publikasi sosial](./09-CaseStudy/publora-social-publishing.md) | 20–40 menit |

**Pemeriksaan:** Jalankan pemeriksaan untuk sampel yang Anda pilih, jelaskan satu kegagalan yang diperkirakan
dan identifikasi persyaratan layanan eksternal serta izinnya.
Sebelum membagikannya, kembali ke Secure dan ulangi Testing setelah perubahan konfigurasi
Lanjutkan ke cabang Pelajari lebih lanjut; Anda tidak perlu menyelesaikan semua cabang.

## Tahap 5: Pelajari lebih lanjut

**Persyaratan awal:** Terapkan pemeriksaan, ditambah prasyarat cabang di bawah ini.
Pilih topik yang mendukung tujuan Anda, alih-alih membaca semua pelajaran lanjutan
sesuai urutan direktori. Indeks [topik lanjutan](./05-AdvancedTopics/README.md)
dan [indeks sampel](./05-AdvancedTopics/samples/README.md) menghubungkan bacaan dengan
implementasinya. OAuth dan Entra tetap ditetapkan di Secure.

### Kembangkan implementasi Anda

**Tingkat:** Lanjutan. Gunakan server lokal yang telah diuji sebagai titik awal.
Topik yang menggunakan penyedia memerlukan kredensial dan sumber daya yang disebutkan dalam setiap
pelajaran; pembuatan langsung oleh penyedia bukanlah fitur MCP Sampling yang sudah usang.
Untuk latihan pembuatan langsung, pilih deployment yang didukung dan kompatibel
dengan Responses API dan pengaturan upaya penalaran. Periksa prasyarat dan biaya
pelajaran; pengujian lokal tidak memerlukan akun cloud.

| Pelajaran | Prasyarat tambahan atau fokus | Perkiraan waktu |
| --- | --- | --- |
| [03.10 Penggunaan server tingkat lanjut](./03-GettingStarted/10-advanced/README.md) | Tools, sumber daya, dan prompt | 60–120 menit |
| [03.14 Meminta masukan pengguna atau model (dipindahkan)](./03-GettingStarted/14-sampling/README.md) | Dipertahankan untuk bookmark lama; mengarah ke 3.18 (meminta masukan pengguna) dan 5.6 atau 3.3 (meminta masukan model) | 5 menit |
| [03.15 MCP Apps](./03-GettingStarted/15-mcp-apps/README.md) | Host kompatibel dengan dukungan Apps | 60–120 menit |
| [03.16 Apa itu Foundry Toolbox?](./03-GettingStarted/16-foundry-toolbox/README.md) (opsional – memerlukan cloud) | Langganan Azure dan proyek Foundry dengan toolbox (sumber daya berbayar) | 30–45 menit |
| [03.17 Permintaan tanpa status dan handle eksplisit](./03-GettingStarted/17-stateless-core/README.md) | Pelajaran server/dan klien pertama; Python, TypeScript, atau C# (Port Java dan Rust hanya mencakup pertukaran inti); tidak bergantung pada cloud | 45–60 menit |
| [03.18 Masukan pengguna multi-perjalanan](./03-GettingStarted/18-multi-round-trip/README.md) | Permintaan tanpa status; Python, TypeScript, atau C#; masukan lokal yang tidak sensitif; mode URL di Python, dengan klien paritas mode URL Java | 45–60 menit |
| [03.19 Langganan dan peristiwa perubahan](./03-GettingStarted/19-subscriptions/README.md) | Permintaan tanpa status dan lab caching; hanya Python; tidak bergantung pada cloud | 30–45 menit |
| [03.20 Migrasikan peer November dan buktikan protokol yang dijalankan](./03-GettingStarted/20-migrate-legacy-peer/README.md) | Permintaan tanpa status; lab Python, dengan kartu migrasi untuk Python, TypeScript, C#, Java, dan Rust; tidak bergantung pada cloud | 60–75 menit |
| [05 Integrasi Azure](./05-AdvancedTopics/mcp-integration/README.md) | Konfigurasi Azure untuk pekerjaan langsung | 60–120 menit |
| [05 Multimodalitas](./05-AdvancedTopics/mcp-multi-modality/README.md) | Dukungan penyedia/model untuk media yang dipilih | 60–120 menit |
| [05 Lampiran desain deployment OAuth](./05-AdvancedTopics/mcp-oauth2-demo/apimoauth.md) (opsional) | [Pelajaran OAuth lokal](./05-AdvancedTopics/mcp-oauth2-demo/README.md) dan [studi kasus](./09-CaseStudy/README.md) | 60–120 menit |
| [05 Konteks eksplisit](./05-AdvancedTopics/mcp-root-contexts/README.md) | URI sumber daya dan otorisasi | 60–120 menit |
| [05 Perutean](./05-AdvancedTopics/mcp-routing/README.md) | Penanganan permintaan dan skema tool | 60–120 menit |
| [05 Memanggil model secara langsung](./05-AdvancedTopics/mcp-sampling/README.md) | Konfigurasi penyedia model eksplisit, batas biaya, dan persetujuan | 60–120 menit |
| [05 Penskalaan](./05-AdvancedTopics/mcp-scaling/README.md) | Terapkan pelajaran keandalan dan deployment | 60–120 menit |
| [05 Penguatan keamanan](./05-AdvancedTopics/mcp-security/README.md) | Tinjau Secure terlebih dahulu | 60–120 menit |
| [05 Sampel tool pencarian web](./05-AdvancedTopics/web-search-mcp/README.md) | Kredensial SerpAPI untuk pencarian langsung | 60–120 menit |
| [05 Streaming waktu nyata](./05-AdvancedTopics/mcp-realtimestreaming/README.md) | HTTP yang dapat dialirkan dan pembatalan | 60–120 menit |
| [05 Pencarian waktu nyata](./05-AdvancedTopics/mcp-realtimesearch/README.md) | Alur kerja pencarian dan penanganan hasil | 60–120 menit |
| [05 Integrasi agen Foundry](./05-AdvancedTopics/mcp-foundry-agent-integration/README.md) | Konfigurasi Foundry untuk integrasi langsung | 60–120 menit |
| [05 Rekayasa konteks](./05-AdvancedTopics/mcp-contextengineering/README.md) | Konteks eksplisit dan hasil tool | 60–120 menit |
| [05 Transport kustom](./05-AdvancedTopics/mcp-transport/README.md) | Transport standar dan JSON-RPC | 60–120 menit |
| [05 Fitur protokol](./05-AdvancedTopics/mcp-protocol-features/README.md) | Penemuan, metadata, dan kesalahan | 60–120 menit |
| [05 Penalaran multi-agen adversarial](./05-AdvancedTopics/mcp-adversarial-agents/README.md) | Orkestrasi agen dan akses tool yang dibatasi | 60–120 menit |
| [05.18 Agen ter-host dengan Foundry Toolbox](./05-AdvancedTopics/mcp-foundry-toolbox/README.md) (opsional – memerlukan cloud) | Pelajaran 03.16; langganan Azure, proyek Foundry dengan toolbox, dan model yang di-deploy (sumber daya berbayar); hanya Python atau .NET | 60–90 menit |
| [05.19 Ekstensi beta: Skills, Server Cards, dan Events](./05-AdvancedTopics/mcp-beta-extensions/README.md) (pilihan) | Fitur protokol; hanya Python; fixture Events mode polling lokal | 45–60 menit |
| [05.20 Ekstensi Tasks: kembalikan tugas, bukan janji](./05-AdvancedTopics/mcp-tasks/README.md) | Fitur protokol; Python atau C#; penyimpanan tugas lokal | 60–75 menit |
| [05.21 Kebijakan gateway: otorisasi permintaan yang benar-benar diteruskan gateway](./05-AdvancedTopics/mcp-gateway-policy/README.md) | Permintaan tanpa status dan dasar-dasar OAuth; Python atau TypeScript; penerbit lokal; kebijakan APIM opsional tidak diterapkan | 75–90 menit |
| [05.22 Autentikasi perusahaan: siapa yang menerbitkan token ini, dan untuk siapa?](./05-AdvancedTopics/mcp-enterprise-auth/README.md) | Dasar-dasar OAuth dan [pelajaran keamanan](./02-Security/README.md); Python atau TypeScript; hanya penerbit lokal, tanpa tenant Entra atau Okta | 60–90 menit |

### Belajar dari komunitas

**Tingkat:** Menengah. Bawa pertanyaan konkret atau perubahan kecil untuk didiskusikan.
Baca 06, lalu 07; gunakan panduan server sebagai referensi, bukan dukungan
atas setiap integrasi yang tercantum.

| Pelajaran | Perkiraan waktu |
| --- | --- |
| [06 Kontribusi komunitas](./06-CommunityContributions/README.md) | 20–40 menit |
| [06 Menemukan tidak sama dengan mempercayai](./06-CommunityContributions/discover-vs-trust/README.md) | 45–60 menit |
| [07 Pelajaran dari adopsi awal](./07-LessonsfromEarlyAdoption/README.md) | 20–40 menit |
| [07 Panduan server MCP Microsoft](./07-LessonsfromEarlyAdoption/microsoft-mcp-servers.md) | 20–40 menit |

### Bangun alur kerja lengkap

**Tingkat:** Menengah. Ikuti
[prasyarat modul 10](./10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/README.md)
untuk Python, Git, editor, dan browser yang dipilih/untuk latihan model.
Selesaikan lab ini secara berurutan:

| Lab | Perkiraan waktu |
| --- | --- |
| [10.1 Jelajahi model dan agen](./10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab1/README.md) | 45–90 menit |
| [10.2 Hubungkan agen browser](./10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab2/README.md) | 45–90 menit |
| [10.3 Bangun server cuaca](./10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab3/README.md) | 45–90 menit |
| [10.4 Otomatiskan alur kerja pengembangan](./10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab4/README.md) | 45–90 menit |

### Tambahkan pengambilan data dari database

**Tingkat:** Lanjutan. Gunakan
[ikhtisar lab database dan RAG](./11-MCPServerHandsOnLabs/README.md)
untuk memilih latihan offline atau PostgreSQL yang dikonfigurasi/untuk pekerjaan Azure.
Pelajari [RAG](./00-Introduction/glossary.md#retrieval-augmented-generation-rag)
dan [embedding](./00-Introduction/glossary.md#embedding) sebagai konsep aplikasi,
bukan primitif MCP tambahan. Ikuti lab secara berurutan; semuanya membangun satu aplikasi.

| Lab | Perkiraan waktu |
| --- | --- |
| [11.00 Pendahuluan](./11-MCPServerHandsOnLabs/00-Introduction/README.md) | 45–90 menit |
| [11.01 Arsitektur](./11-MCPServerHandsOnLabs/01-Architecture/README.md) | 45–90 menit |
| [11.02 Keamanan](./11-MCPServerHandsOnLabs/02-Security/README.md) | 45–90 menit |
| [11.03 Penyiapan](./11-MCPServerHandsOnLabs/03-Setup/README.md) | 45–90 menit |
| [11.04 Database](./11-MCPServerHandsOnLabs/04-Database/README.md) | 45–90 menit |
| [11.05 Server MCP](./11-MCPServerHandsOnLabs/05-MCP-Server/README.md) | 45–90 menit |
| [11.06 Tools](./11-MCPServerHandsOnLabs/06-Tools/README.md) | 45–90 menit |
| [11.07 Pencarian semantik](./11-MCPServerHandsOnLabs/07-Semantic-Search/README.md) | 45–90 menit |
| [11.08 Pengujian](./11-MCPServerHandsOnLabs/08-Testing/README.md) | 45–90 menit |
| [11.09 VS Code](./11-MCPServerHandsOnLabs/09-VS-Code/README.md) | 45–90 menit |
| [11.10 Deployment](./11-MCPServerHandsOnLabs/10-Deployment/README.md) | 45–90 menit |
| [11.10 Pilihan: dua replika nyata](./11-MCPServerHandsOnLabs/10-Deployment/two-replicas/README.md) | 45–60 menit |
| [11.11 Pemantauan](./11-MCPServerHandsOnLabs/11-Monitoring/README.md) | 45–90 menit |
| [11.12 Praktik terbaik](./11-MCPServerHandsOnLabs/12-Best-Practices/README.md) | 45–90 menit |

### Jelajahi host lain

**Tingkat:** Menengah. Gunakan
[ikhtisar perkakas](./12-tooling/README.md) dan periksa revisi protokol serta model izinnya yang didukung host
sebelum menghubungkan server.

| Pelajaran | Perkiraan waktu |
| --- | --- |
| [12.01 MCP di aplikasi GitHub Copilot](./12-tooling/01-copilot-app/README.md) | 45–90 menit |

**Pemeriksaan:** Jelaskan tambahan yang diberikan cabang pilihan Anda, ulangi latihan
lokalnya jika tersedia, dan bedakan fixture lokal dari perilaku penyedia
langsung. Kembali ke Testing dan Secure setiap kali Anda mengubah transport,
kredensial, akses data, atau efek samping.

## Terus belajar

Gunakan [glosarium](./00-Introduction/glossary.md) untuk definisi,
[dokumentasi resmi MCP](https://modelcontextprotocol.io/) untuk panduan protokol,
dan [organisasi GitHub MCP](https://github.com/modelcontextprotocol)
untuk pengembangan SDK dan spesifikasi.

Untuk berkontribusi dalam perbaikan kecil, ikuti
[Kontribusi komunitas](./06-CommunityContributions/README.md).
Kurikulum ini mencakup sampel khusus bahasa, ilustrasi sumber, dan
terjemahan yang dibuat secara otomatis; gunakan pelajaran bahasa Inggris dan README
sampelnya sebagai titik awal untuk perubahan sumber.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan layanan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Meskipun kami berupaya untuk mencapai akurasi, harap diketahui bahwa terjemahan otomatis mungkin mengandung kesalahan atau ketidakakuratan. Dokumen asli dalam bahasa aslinya harus dianggap sebagai sumber yang sah. Untuk informasi penting, disarankan menggunakan terjemahan profesional oleh manusia. Kami tidak bertanggung jawab atas kesalahpahaman atau penafsiran yang keliru yang timbul dari penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->