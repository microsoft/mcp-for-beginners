# Panduan belajar MCP untuk pemula

Ikuti lima peringkat untuk memahami MCP, membina, mengamankan dan mengaplikasikannya
integrasi anda sendiri. Mulakan dengan [README utama](./README.md), gunakan
peta pelajaran di bawah untuk merancang pembelajaran anda, dan rujuk
[glosari](./00-Introduction/glossary.md) jika terdapat istilah yang tidak dikenali.

Pelajaran ini menyasarkan [spesifikasi MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Spesifikasi dan titik masuk kurikulum yang dipautkan telah disemak pada
3 Disember 2026. Semakan sasaran sesuatu pelajaran bukan jaminan bahawa setiap
hos atau perkhidmatan luaran menyokongnya; ikuti nota keserasian pelajaran tersebut.

## Pilih laluan anda

- **Baharu kepada MCP:** Mulakan dengan [Fahami](#stage-1-understand), kemudian lengkapkan
  [Bina](#stage-2-build), [Amankan](#stage-3-secure)dan
  [Aplikasikan](#stage-4-apply) sebelum memilih topik [Teroka lebih lanjut](#stage-5-go-further) .
- **Laluan pantas pilihan:** [00](./00-Introduction/README.md) ->
  [01](./01-CoreConcepts/README.md) ->
  [03.01](./03-GettingStarted/01-first-server/README.md) ->
  [03.02](./03-GettingStarted/02-client/README.md) ->
  [03.13](./03-GettingStarted/13-mcp-inspector/README.md) ->
  [02](./02-Security/README.md).
  **Anggaran 180-345 minit (kira-kira 3-6 jam), tidak termasuk persediaan.** Laluan ini
  melangkau pelajaran Bina; kembali kepadanya daripada [Peringkat 2](#stage-2-build) sebelum
  bergantung pada klien LLM, integrasi hos atau pengangkutan jauh.
- **Sudah membina pelayan setempat:** Semak pencapaian Fahami dan Bina,
  kemudian mulakan dengan Amankan. Pilih satu bahasa, bukan semua pelaksanaan.
- **Meneroka tanpa akses awan:** Ikuti Fahami dan latihan pelayan
  dan/klien setempat dalam Bina. Latihan penyedia model, penyedia identiti dan
  penggunaan mempunyai prasyarat berasingan; jangan sediakan perkhidmatan
  semata-mata untuk membaca kurikulum.

## Sebelum anda bermula

Fahami tidak memerlukan pengalaman MCP atau akaun awan. Untuk Bina, anda perlu mahir
mengedit fail dan menjalankan arahan terminal dalam satu bahasa yang disokong.
Gunakan [Bermula](./03-GettingStarted/README.md) untuk menyediakan
persekitaran masa jalan, pengurus pakej dan penyunting bagi bahasa tersebut. README setiap sampel menyediakan
kebergantungan dan arahannya sendiri.

Sesuatu [hos](./00-Introduction/glossary.md#host) mengurus akses model dan keizinan;
kliennya [berkomunikasi dengan](./00-Introduction/glossary.md#client) pelayan
[MCP](./00-Introduction/glossary.md#server). Model boleh mencadangkan
[panggilan alat](./00-Introduction/glossary.md#tool) , tetapi model itu bukan klien MCP.
Mulakan dengan kalkulator setempat sebelum menyambungkan data sebenar atau alat yang boleh menulis.

**Tahap menerangkan kemahiran permulaan:** Pemula bermaksud tiada pengalaman MCP terdahulu;
pertengahan bermaksud anda boleh membina dan memeriksa alat setempat; lanjutan bermaksud anda
juga boleh mengujinya dan menerangkan sempadan keizinannya.

**Semua tempoh ialah anggaran perancangan, bukan masa penyelesaian yang diukur.** Peruntukkan
20-40 minit untuk membaca konsep atau kajian kes, 45-90 minit untuk pelajaran amali biasa
dan 60-120 minit untuk integrasi lanjutan. Pengecualian
ditunjukkan di bawah. Tempoh tidak termasuk pemasangan persekitaran masa jalan, muat turun, penyediaan awan
dan penyelesaian masalah. Indeks navigasi dan penyelesaian bahasa alternatif
bukan pelajaran tambahan yang dikira masanya.

## Laluan pembelajaran lima peringkat

| Peringkat | Matlamat | Anda bersedia untuk meneruskan apabila boleh... |
| --- | --- | --- |
| [1. Fahami](#stage-1-understand) | Menerangkan protokol dan batasannya | Membezakan hos, klien, pelayan, alat, sumber dan gesaan. |
| [2. Bina](#stage-2-build) | Menjalankan dan memeriksa pelayan serta klien setempat | Memanggil alat, memeriksa argumen dan hasilnya serta menerangkan pengangkutan. |
| [3. Amankan](#stage-3-secure) | Melindungi akses sebelum berkongsi integrasi | Membezakan pengesahan daripada kebenaran dan menolak operasi tanpa kebenaran. |
| [4. Aplikasikan](#stage-4-apply) | Menguji dan menggunakan integrasi dalam senario sebenar | Menunjukkan ujian yang lulus, menerangkan kegagalan dan memberikan justifikasi bagi kawalan penggunaan. |
| [5. Teroka lebih lanjut](#stage-5-go-further) | Memilih pengkhususan atau menyumbang | Melengkapkan cabang yang dipilih serta mendokumenkan andaian dan batasannya. |

Setiap pelajaran mempunyai satu **peringkat utama** di bawah. Nombor folder kekal stabil:
susunan pembelajaran tidak semestinya mengikut susunan direktori. README sampel sokongan dan penyelesaian
tergolong dalam peringkat yang sama dengan pelajaran induknya. Rujukan dan
glosari boleh dirujuk semula pada mana-mana peringkat.

## Peringkat 1: Fahami

**Kelayakan masuk:** Tiada pengalaman MCP diperlukan. **Tahap:** Pemula.
Baca mengikut susunan ini; gunakan glosari sebagai rujukan, bukan untuk dihafal.

| Susunan | Pelajaran | Anggaran masa |
| --- | --- | --- |
| 1 | [00 Pengenalan](./00-Introduction/README.md) | 20-40 min |
| 2 | [01 Konsep teras](./01-CoreConcepts/README.md) | 20-40 min |
| 3 | [Spesifikasi 2026-07-28](./01-CoreConcepts/mcp-2026-07-28.md) | 20-40 min |

**Pencapaian:** Huraikan cara hos menggunakan klien untuk memanggil pelayan, dan berikan
satu contoh bagi setiap [sumber](./00-Introduction/glossary.md#resource),
[gesaan](./00-Introduction/glossary.md#prompt)dan alat. Terangkan sebab
huraian alat tidak memberikan kebenaran untuk melaksanakannya. Teruskan ke Bina.

## Peringkat 2: Bina

**Kelayakan masuk:** Pencapaian Fahami dan satu persekitaran pengaturcaraan yang telah dikonfigurasi.
**Tahap:** Pemula. Mulakan dengan
[persediaan persekitaran](./03-GettingStarted/README.md), kemudian ikuti susunan teras.
Klien LLM memerlukan konfigurasi penyedia yang diterangkan dalam pelajaran itu;
jangan letakkan bukti kelayakan dalam fail kod sumber.

| Susunan | Pelajaran | Anggaran masa |
| --- | --- | --- |
| 1 | [03.01 Pelayan pertama anda](./03-GettingStarted/01-first-server/README.md) | 45-90 min |
| 2 | [03.02 Klien](./03-GettingStarted/02-client/README.md) | 45-90 min |
| 3 | [03.03 Klien dengan LLM](./03-GettingStarted/03-llm-client/README.md) | 45-90 min |
| 4 | [03.04 Integrasi VS Code](./03-GettingStarted/04-vscode/README.md) | 45-90 min |
| 5 | [03.05 Pengangkutan stdio](./03-GettingStarted/05-stdio-server/README.md) | 45-90 min |
| 6 | [03.06 Streamable HTTP](./03-GettingStarted/06-http-streaming/README.md) | 45-90 min |
| 7 | [03.13 MCP Inspector](./03-GettingStarted/13-mcp-inspector/README.md) | 30-45 min |
| Pilihan | [03.07 Microsoft Foundry Toolkit](./03-GettingStarted/07-aitk/README.md) | 45-90 min |
| Pilihan | [03.12 Konfigurasi hos MCP](./03-GettingStarted/12-mcp-hosts/README.md) | 45-90 min |
| Pilihan – memerlukan awan | [03.16 Apakah Foundry Toolbox?](./03-GettingStarted/16-foundry-toolbox/README.md) (Azure, sumber berbayar) | 30-45 min |

Untuk 03.02, [contoh klien lengkap](./03-GettingStarted/02-client/complete_examples.md)
ialah bahan sokongan pilihan, bukan satu lagi langkah teras yang dikira masanya.

Pelajaran pilihan ialah latihan alternatif menggunakan alat/hos, bukan prasyarat
untuk setiap pelajaran seterusnya. Semak keperluan penyunting dan akaun yang disenaraikan.
Jika anda tiada akaun penyedia model, lengkapkan kerja pelayan setempat/dan klien
serta pengangkutan dahulu, kemudian kembali kepada latihan LLM nanti.

Untuk Inspector, gunakan keluaran 2.18.0 yang telah ditampal dan pilih protokol moden.
Jika pendaftaran pakej anda tidak mempunyai versi itu,
[panduan Inspector](./03-GettingStarted/13-mcp-inspector/README.md) memautkan kepada alternatif CLI yang dibina daripada
kod sumber. Jangan gantikannya dengan keluaran 2.17.0 yang terjejas.

**Pencapaian:** Buat panggilan kalkulator melalui klien anda, periksa hasilnya,
dan terangkan [stdio](./00-Introduction/glossary.md#stdio) berbanding
[Streamable HTTP](./00-Introduction/glossary.md#streamable-http).
Jika membantu, amalkan semakan setempat daripada [03.08 Pengujian](./03-GettingStarted/08-testing/README.md)
sekarang; peringkat utamanya ialah Aplikasikan. Pastikan contoh tanpa pengesahan kekal setempat,
kemudian teruskan ke Amankan sebelum menggunakan data sensitif atau berkongsi pelayan.

## Peringkat 3: Amankan

**Kelayakan masuk:** Pencapaian Bina. **Tahap:** Pertengahan untuk kerja amali;
gambaran keselamatan sesuai untuk pemula. Bacaan sokongan mempunyai
tahap masing-masing yang disenaraikan di bawah.
Baca gambaran keseluruhan sebelum menambah bukti kelayakan pada aplikasi anda.

| Susunan | Pelajaran | Anggaran masa |
| --- | --- | --- |
| 1 | [02 Gambaran keselamatan](./02-Security/README.md) | 20-40 min |
| 2 | [03.11 Pengesahan ringkas](./03-GettingStarted/11-simple-auth/README.md) | 60-120 min |
| 3 | [05 Kebenaran OAuth](./05-AdvancedTopics/mcp-oauth2-demo/README.md) | 60-120 min |
| 4 | [05 Microsoft Entra ID](./05-AdvancedTopics/mcp-security-entra/README.md) | 60-120 min |

Latihan Entra memerlukan konfigurasi aplikasi/penyewa yang diterangkan dalam
README-nya. Baca reka bentuknya tanpa menyediakan sumber jika anda tiada akses tersebut.
Pengesahan asas atau demonstrasi
[JWT](./00-Introduction/glossary.md#json-web-token-jwt) secara kendiri bukan pengganti
aliran kebenaran HTTP MCP.

Gunakan bacaan sokongan ini mengikut keperluan; semuanya tergolong dalam Amankan. Senarai semak perusahaan
ialah rujukan pilihan, bukan prasyarat untuk pelayan setempat yang pertama.

| Bacaan atau latihan | Tahap | Anggaran masa |
| --- | --- | --- |
| [Amalan terbaik keselamatan](./02-Security/mcp-security-best-practices.md) | Pertengahan hingga lanjutan | 30 min |
| [Kawalan keselamatan](./02-Security/mcp-security-controls.md) | Lanjutan | 40 min |
| [Rujukan ringkas amalan terbaik](./02-Security/mcp-best-practices.md) | Pertengahan | 30 min |
| [Konsep Azure Content Safety](./02-Security/azure-content-safety.md) | Pemula hingga pertengahan | 20 min |
| [Pelaksanaan Azure Content Safety](./02-Security/azure-content-safety-implementation.md) (rujukan reka bentuk) | Pertengahan | 20 min |
| [Perbandingan CIMD dan DCR lama](./02-Security/samples/cimd-dcr-auth/README.md) | Lanjutan | 60-120 min |

[CIMD](./00-Introduction/glossary.md#client-id-metadata-document-cimd) menerangkan
metadata klien; [DCR](./00-Introduction/glossary.md#dynamic-client-registration-dcr)
ialah alternatif pendaftaran yang telah ditamatkan.

**Pencapaian:** Terangkan [pengesahan](./00-Introduction/glossary.md#authentication)
berbanding [kebenaran](./00-Introduction/glossary.md#authorization), kenal pasti
perkhidmatan yang dituju oleh token akses, dan tunjukkan penolakan permintaan
tanpa kebenaran dalam latihan setempat anda. Pelajaran OAuth dan Entra berada
di sini walaupun disimpan dalam modul 05. Ulang kajinya sebelum pelajaran
penggunaan dan sebarang integrasi Teroka lebih lanjut yang bergantung pada identiti.

## Peringkat 4: Aplikasikan

**Kelayakan masuk:** Pencapaian Amankan. **Tahap:** Pertengahan.
Kembali ke modul 03 untuk pengujian dan penggunaan, kemudian gunakan kemahiran tersebut dalam
modul 04, kaji kebolehpercayaan dalam 08 dan pilih kajian kes daripada 09.
Penggunaan memerlukan prasyarat khusus platform dalam pelajarannya dan boleh
menyebabkan caj; reka bentuk penggunaan bukan bukti bahawa persekitaran sudah sedia.

| Susunan | Pelajaran | Anggaran masa |
| --- | --- | --- |
| 1 | [03.08 Pengujian](./03-GettingStarted/08-testing/README.md) | 45-90 min |
| 2 | [03.09 Penggunaan](./03-GettingStarted/09-deployment/README.md) | 60-120 min |
| 3 | [04 Pelaksanaan praktikal](./04-PracticalImplementation/README.md) | 60-120 min |
| 4 | [04 Penomboran halaman](./04-PracticalImplementation/pagination/README.md) | 45-90 min |
| Latihan pilihan | [04 Caching](./04-PracticalImplementation/caching/README.md) | 30-45 min |
| 5 | [08 Amalan terbaik](./08-BestPractices/README.md) | 20-40 min |
| Latihan pilihan | [08 Sidecar kebolehpercayaan](./08-BestPractices/reliability-sidecars/README.md) | 60-120 min |
| Latihan pilihan | [08 Reka bentuk alat](./08-BestPractices/tool-design/README.md) | 60-90 min |
| 6 | [09 Gambaran kajian kes](./09-CaseStudy/README.md) | 20-40 min |

Pilih kajian kes selepas latihan teras. Ini ialah pilihan alternatif, bukan
keperluan untuk menggunakan setiap perkhidmatan yang dirujuk:

| Kajian kes | Anggaran masa |
| --- | --- |
| [Ejen pelancongan](./09-CaseStudy/travelagentsample.md) | 20-40 min |
| [Azure DevOps dan YouTube](./09-CaseStudy/UpdateADOItemsFromYT.md) | 20-40 min |
| [Pengambilan dokumentasi, pelan pembelajaran dan integrasi penyunting](./09-CaseStudy/docs-mcp/README.md) | 45-90 min |
| [Pengurusan API Azure](./09-CaseStudy/apimsample.md) | 20–40 min |
| [GitHub MCP Registry](./09-CaseStudy/README.md#7-github-mcp-registry--accelerating-agentic-integration) | 20–40 min |
| [Penerbitan sosial](./09-CaseStudy/publora-social-publishing.md) | 20–40 min |

**Pusat pemeriksaan:** Jalankan semakan untuk sampel yang anda pilih, terangkan satu kegagalan yang dijangka
dan kenal pasti keperluan perkhidmatan luaran serta kebenarannya.
Sebelum berkongsi, kembali ke Secure dan ulang Testing selepas perubahan
konfigurasi. Teruskan ke cabang Go further; anda tidak perlu melengkapkan setiap cabang.

## Peringkat 5: Teroka lebih lanjut

**Tahap permulaan:** Gunakan pusat pemeriksaan, serta prasyarat cabang di bawah.
Pilih topik yang menyokong matlamat anda dan bukannya membaca semua pelajaran lanjutan
mengikut susunan direktori. [Indeks topik lanjutan](./05-AdvancedTopics/README.md)
dan [indeks sampel](./05-AdvancedTopics/samples/README.md) menghubungkan bahan bacaan dengan
pelaksanaannya. OAuth dan Entra kekal sebagai tugasan dalam Secure.

### Kembangkan pelaksanaan anda

**Tahap:** Lanjutan. Gunakan pelayan setempat yang telah diuji sebagai titik permulaan.
Topik yang disokong penyedia memerlukan kelayakan dan sumber yang dinyatakan dalam setiap
pelajaran; penjanaan penyedia secara langsung bukan ciri MCP Sampling yang telah ditamatkan.
Untuk latihan penjanaan langsung, pilih penggunaan yang disokong dan serasi
dengan API Responses serta tetapan usaha penaakulan. Semak prasyarat dan kos
pelajaran; ujian setempat tidak memerlukan akaun awan.

| Pelajaran | Prasyarat atau fokus tambahan | Anggaran masa |
| --- | --- | --- |
| [03.10 Penggunaan pelayan lanjutan](./03-GettingStarted/10-advanced/README.md) | Alat, sumber dan gesaan | 60–120 min |
| [03.14 Tanya pengguna atau model (dipindahkan)](./03-GettingStarted/14-sampling/README.md) | Dikekalkan untuk penanda halaman lama; menuju ke 3.18 (tanya pengguna) dan 5.6 atau 3.3 (tanya model) | 5 min |
| [03.15 Aplikasi MCP](./03-GettingStarted/15-mcp-apps/README.md) | Hos serasi yang menyokong Apps | 60–120 min |
| [03.16 Apakah Foundry Toolbox?](./03-GettingStarted/16-foundry-toolbox/README.md) (pilihan – awan diperlukan) | Langganan Azure dan projek Foundry dengan toolbox (sumber berbayar) | 30–45 min |
| [03.17 Permintaan tanpa keadaan dan pemegang eksplisit](./03-GettingStarted/17-stateless-core/README.md) | Pelajaran pelayan/dan klien pertama; Python, TypeScript atau C# (Port Java dan Rust hanya merangkumi pertukaran teras); tiada kebergantungan awan | 45–60 min |
| [03.18 Input pengguna berbilang pusingan](./03-GettingStarted/18-multi-round-trip/README.md) | Permintaan tanpa keadaan; Python, TypeScript atau C#; input setempat yang tidak sensitif; mod URL dalam Python, dengan klien kesetaraan mod URL Java | 45–60 min |
| [03.19 Langganan dan peristiwa perubahan](./03-GettingStarted/19-subscriptions/README.md) | Permintaan tanpa keadaan dan makmal caching; Python sahaja; tiada kebergantungan awan | 30–45 min |
| [03.20 Pindahkan peer November dan buktikan protokol yang dijalankan](./03-GettingStarted/20-migrate-legacy-peer/README.md) | Permintaan tanpa keadaan; makmal Python, dengan kad pemindahan untuk Python, TypeScript, C#, Java dan Rust; tiada kebergantungan awan | 60–75 min |
| [05 Penyepaduan Azure](./05-AdvancedTopics/mcp-integration/README.md) | Konfigurasi Azure untuk kerja langsung | 60–120 min |
| [05 Multimodaliti](./05-AdvancedTopics/mcp-multi-modality/README.md) | Sokongan/penyedia model untuk media yang dipilih | 60–120 min |
| [05 Lampiran reka bentuk penggunaan OAuth](./05-AdvancedTopics/mcp-oauth2-demo/apimoauth.md) (pilihan) | [Pelajaran OAuth setempat](./05-AdvancedTopics/mcp-oauth2-demo/README.md) dan [kajian kes](./09-CaseStudy/README.md) | 60–120 min |
| [05 Konteks eksplisit](./05-AdvancedTopics/mcp-root-contexts/README.md) | URI sumber dan kebenaran | 60–120 min |
| [05 Penghalaan](./05-AdvancedTopics/mcp-routing/README.md) | Pengendalian permintaan dan skema alat | 60–120 min |
| [05 Panggil model secara langsung](./05-AdvancedTopics/mcp-sampling/README.md) | Konfigurasi penyedia model yang eksplisit, had kos dan persetujuan | 60–120 min |
| [05 Penskalaan](./05-AdvancedTopics/mcp-scaling/README.md) | Gunakan pelajaran tentang kebolehpercayaan dan penggunaan | 60–120 min |
| [05 Pengerasan keselamatan](./05-AdvancedTopics/mcp-security/README.md) | Semak Secure dahulu | 60–120 min |
| [05 Sampel alat carian web](./05-AdvancedTopics/web-search-mcp/README.md) | Kelayakan SerpAPI untuk carian langsung | 60–120 min |
| [05 Penstriman masa nyata](./05-AdvancedTopics/mcp-realtimestreaming/README.md) | HTTP boleh distrim dan pembatalan | 60–120 min |
| [05 Carian masa nyata](./05-AdvancedTopics/mcp-realtimesearch/README.md) | Aliran kerja carian dan pengendalian hasil | 60–120 min |
| [05 Penyepaduan ejen Foundry](./05-AdvancedTopics/mcp-foundry-agent-integration/README.md) | Konfigurasi Foundry untuk penyepaduan langsung | 60–120 min |
| [05 Kejuruteraan konteks](./05-AdvancedTopics/mcp-contextengineering/README.md) | Konteks eksplisit dan hasil alat | 60–120 min |
| [05 Pengangkutan tersuai](./05-AdvancedTopics/mcp-transport/README.md) | Pengangkutan standard dan JSON-RPC | 60–120 min |
| [05 Ciri protokol](./05-AdvancedTopics/mcp-protocol-features/README.md) | Penemuan, metadata dan ralat | 60–120 min |
| [05 Penaakulan berbilang ejen adversarial](./05-AdvancedTopics/mcp-adversarial-agents/README.md) | Orkestrasi ejen dan akses alat terkawal | 60–120 min |
| [05.18 Ejen terhos dengan Foundry Toolbox](./05-AdvancedTopics/mcp-foundry-toolbox/README.md) (pilihan – awan diperlukan) | Pelajaran 03.16; langganan Azure, projek Foundry dengan toolbox dan model yang telah digunakan (sumber berbayar); Python atau .NET sahaja | 60–90 min |
| [05.19 Sambungan beta: Skills, Server Cards dan Events](./05-AdvancedTopics/mcp-beta-extensions/README.md) (pilihan) | Ciri protokol; Python sahaja; lekapan Events mod tinjauan setempat | 45–60 min |
| [05.20 Sambungan Tasks: pulangkan tugasan, bukan janji](./05-AdvancedTopics/mcp-tasks/README.md) | Ciri protokol; Python atau C#; stor tugasan setempat | 60–75 min |
| [05.21 Dasar get laluan: benarkan permintaan yang benar-benar diteruskan oleh get laluan](./05-AdvancedTopics/mcp-gateway-policy/README.md) | Permintaan tanpa keadaan dan asas OAuth; Python atau TypeScript; pengeluar setempat; dasar APIM pilihan tidak digunakan | 75–90 min |
| [05.22 Pengesahan perusahaan: siapa yang mengeluarkan token ini, dan untuk siapa?](./05-AdvancedTopics/mcp-enterprise-auth/README.md) | Asas OAuth dan [pelajaran keselamatan](./02-Security/README.md); Python atau TypeScript; pengeluar setempat sahaja, tanpa penyewa Entra atau Okta | 60–90 min |

### Belajar daripada komuniti

**Tahap:** Pertengahan. Bawa soalan konkrit atau perubahan kecil untuk dibincangkan.
Baca 06, kemudian 07; gunakan panduan pelayan sebagai rujukan dan bukannya pengesahan
terhadap setiap penyepaduan yang disenaraikan.

| Pelajaran | Anggaran masa |
| --- | --- |
| [06 Sumbangan komuniti](./06-CommunityContributions/README.md) | 20–40 min |
| [06 Menemui bukan bermakna mempercayai](./06-CommunityContributions/discover-vs-trust/README.md) | 45–60 min |
| [07 Pengajaran daripada penggunaan awal](./07-LessonsfromEarlyAdoption/README.md) | 20–40 min |
| [07 Panduan pelayan Microsoft MCP](./07-LessonsfromEarlyAdoption/microsoft-mcp-servers.md) | 20–40 min |

### Bina aliran kerja lengkap

**Tahap:** Pertengahan. Ikuti
[prasyarat modul 10](./10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/README.md)
untuk Python, Git, editor dan latihan model pelayar yang dipilih/untuk latihan model.
Lengkapkan makmal ini mengikut turutan:

| Makmal | Anggaran masa |
| --- | --- |
| [10.1 Teroka model dan ejen](./10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab1/README.md) | 45–90 min |
| [10.2 Sambungkan ejen pelayar](./10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab2/README.md) | 45–90 min |
| [10.3 Bina pelayan cuaca](./10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab3/README.md) | 45–90 min |
| [10.4 Automatikkan aliran kerja pembangunan](./10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab4/README.md) | 45–90 min |

### Tambah dapatan semula pangkalan data

**Tahap:** Lanjutan. Gunakan
[gambaran keseluruhan makmal pangkalan data dan RAG](./11-MCPServerHandsOnLabs/README.md)
untuk memilih latihan luar talian atau kerja PostgreSQL Azure/yang dikonfigurasikan.
Pelajari [RAG](./00-Introduction/glossary.md#retrieval-augmented-generation-rag)
dan [embeddings](./00-Introduction/glossary.md#embedding) sebagai konsep aplikasi,
bukan primitif MCP tambahan. Ikuti makmal mengikut turutan; semuanya membina satu aplikasi.

| Makmal | Anggaran masa |
| --- | --- |
| [11.00 Pengenalan](./11-MCPServerHandsOnLabs/00-Introduction/README.md) | 45–90 min |
| [11.01 Seni bina](./11-MCPServerHandsOnLabs/01-Architecture/README.md) | 45–90 min |
| [11.02 Keselamatan](./11-MCPServerHandsOnLabs/02-Security/README.md) | 45–90 min |
| [11.03 Persediaan](./11-MCPServerHandsOnLabs/03-Setup/README.md) | 45–90 min |
| [11.04 Pangkalan data](./11-MCPServerHandsOnLabs/04-Database/README.md) | 45–90 min |
| [11.05 Pelayan MCP](./11-MCPServerHandsOnLabs/05-MCP-Server/README.md) | 45–90 min |
| [11.06 Alat](./11-MCPServerHandsOnLabs/06-Tools/README.md) | 45–90 min |
| [11.07 Carian semantik](./11-MCPServerHandsOnLabs/07-Semantic-Search/README.md) | 45–90 min |
| [11.08 Pengujian](./11-MCPServerHandsOnLabs/08-Testing/README.md) | 45–90 min |
| [11.09 VS Code](./11-MCPServerHandsOnLabs/09-VS-Code/README.md) | 45–90 min |
| [11.10 Penggunaan](./11-MCPServerHandsOnLabs/10-Deployment/README.md) | 45–90 min |
| [11.10 Pilihan: dua replika sebenar](./11-MCPServerHandsOnLabs/10-Deployment/two-replicas/README.md) | 45–60 min |
| [11.11 Pemantauan](./11-MCPServerHandsOnLabs/11-Monitoring/README.md) | 45–90 min |
| [11.12 Amalan terbaik](./11-MCPServerHandsOnLabs/12-Best-Practices/README.md) | 45–90 min |

### Teroka hos lain

**Tahap:** Pertengahan. Gunakan
[gambaran keseluruhan perkakasan](./12-tooling/README.md) dan semak semakan protokol serta model kebenaran yang disokong hos
sebelum menyambungkan pelayan.

| Pelajaran | Anggaran masa |
| --- | --- |
| [12.01 MCP dalam aplikasi GitHub Copilot](./12-tooling/01-copilot-app/README.md) | 45–90 min |

**Pusat pemeriksaan:** Terangkan perkara yang ditambah oleh cabang pilihan anda, ulang latihan setempatnya
jika tersedia, dan bezakan lekapan setempat daripada tingkah laku penyedia
langsung. Kembali ke Testing dan Secure apabila anda mengubah pengangkutan,
kelayakan, akses data atau kesan sampingan.

## Teruskan pembelajaran

Gunakan [glosari](./00-Introduction/glossary.md) untuk definisi,
[dokumentasi rasmi MCP](https://modelcontextprotocol.io/) untuk panduan protokol
dan [organisasi GitHub MCP](https://github.com/modelcontextprotocol)
untuk pembangunan SDK dan spesifikasi.

Untuk menyumbang penambahbaikan kecil, ikuti
[Sumbangan komuniti](./06-CommunityContributions/README.md).
Kurikulum ini merangkumi sampel khusus bahasa, ilustrasi sumber dan
terjemahan yang dijana secara automatik; gunakan pelajaran bahasa Inggeris dan README sampelnya
sebagai titik permulaan untuk perubahan sumber.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan perkhidmatan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Walaupun kami berusaha untuk ketepatan, sila ambil maklum bahawa terjemahan automatik mungkin mengandungi kesilapan atau ketidaktepatan. Dokumen asal dalam bahasa asalnya harus dianggap sebagai sumber yang sahih. Untuk maklumat penting, terjemahan oleh manusia profesional adalah disyorkan. Kami tidak bertanggungjawab terhadap sebarang salah faham atau salah tafsir yang timbul daripada penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->