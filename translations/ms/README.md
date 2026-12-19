# Protokol Konteks Model (MCP) untuk pemula

![MCP-untuk-pemula](../../translated_images/ms/mcp-beginners.2ce2b317996369ff.webp) 

[![Penyumbang GitHub](https://img.shields.io/github/contributors/microsoft/mcp-for-beginners.svg)](https://GitHub.com/microsoft/mcp-for-beginners/graphs/contributors)
[![Isu GitHub](https://img.shields.io/github/issues/microsoft/mcp-for-beginners.svg)](https://GitHub.com/microsoft/mcp-for-beginners/issues)
[![Permintaan tarik GitHub](https://img.shields.io/github/issues-pr/microsoft/mcp-for-beginners.svg)](https://GitHub.com/microsoft/mcp-for-beginners/pulls)
[![Sumbangan PR dialu-alukan](https://img.shields.io/badge/PRs-welcome-brightgreen.svg?style=flat-square)](http://makeapullrequest.com)
[![Senarai Teratas MCP](https://mcptoplist.com/badge/mcp.so%2Fmcp-for-beginners%2Fmicrosoft.svg)](https://mcptoplist.com/server/mcp.so%2Fmcp-for-beginners%2Fmicrosoft)

[![Pemerhati GitHub](https://img.shields.io/github/watchers/microsoft/mcp-for-beginners.svg?style=social&label=Watch)](https://github.com/microsoft/mcp-for-beginners)
[![Fork GitHub](https://img.shields.io/github/forks/microsoft/mcp-for-beginners.svg?style=social&label=Fork)](https://GitHub.com/microsoft/mcp-for-beginners/fork)
[![Bintang GitHub](https://img.shields.io/github/stars/microsoft/mcp-for-beginners?style=social&label=Star)](https://github.com/microsoft/mcp-for-beginners)


[![Discord Microsoft Foundry](https://dcbadge.limes.pink/api/server/nTYy5BXMWG)](https://discord.gg/nTYy5BXMWG)

Kurikulum sumber terbuka ini memperkenalkan asas Protokol Konteks Model (MCP) melalui contoh dunia sebenar merentas bahasa dalam .NET (C#), Java, TypeScript, JavaScript, Rust dan Python. Kurikulum ini direka untuk pembangun dan menumpukan pada teknik praktikal untuk membina aliran kerja AI yang modular, boleh diskala dan selamat, daripada pelayan pertama berasaskan permintaan anda hingga penemuan, kebenaran, pengujian, penggunaan, penghalaan dan penskalaan.

## Perkara yang akan anda pelajari

- Terangkan hos, klien, pelayan MCP dan keupayaannya.
- Terangkan cara model MCP tanpa keadaan dan berasaskan permintaan berfungsi: tiada sesi yang perlu disediakan, pelayan menerangkan dirinya menggunakan `server/discover`, dan setiap permintaan membawa metadatanya sendiri.
- Bina dan uji pelayan MCP serta sambungkan klien.
- Gunakan amalan keselamatan untuk aplikasi MCP.
- Gunakan MCP dalam projek praktikal dan terokai corak lanjutan.

## Mula dengan pantas

Anda memerlukan pengetahuan asas pengaturcaraan, [Git](https://git-scm.com/downloads), [Visual Studio Code](https://code.visualstudio.com/), dan [Node.js 26.14.0 LTS](https://nodejs.org/dist/v26.14.0/), yang merangkumi npm.

1. Klon repositori dan buka dalam VS Code:

   ```bash
   git clone https://github.com/microsoft/mcp-for-beginners.git
   cd mcp-for-beginners
   code .
   ```

   Untuk memuat turun tanpa terjemahan, gunakan arahan sparse-checkout dalam [Sokongan berbilang bahasa](#multi-language-support).
2. Pasang dan bina [sampel pelayan pertama TypeScript](./03-GettingStarted/01-first-server/solution/typescript/README.md):

   ```bash
   cd 03-GettingStarted/01-first-server/solution/typescript
   npm ci
   npm run build
   ```

3. Jalankan `npm run inspector` seperti yang diterangkan dalam sampel. Gunakan keluaran Inspector 2.18.0 yang telah ditampal, pilih protokol moden, sambungkan dan panggil `add` dengan `1` dan `2`; hasilnya sepatutnya `3`. Panduan [Inspector](./03-GettingStarted/13-mcp-inspector/README.md) menerangkan alat itu dan nasihat keselamatan 2.17.0.

   Jika pakej Inspector tidak tersedia daripada pendaftaran anda, ikut [arahan binaan daripada sumber](./10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/inspector/README.md), kemudian jalankan arahan ini dari direktori sampel dengan menggantikan `<inspector-cli-path>` dengan laluan CLI yang telah dibina:

   ```bash
   node "<inspector-cli-path>" node build/index.js stdio --method tools/call --tool-name add --tool-arg a=1 b=2 --protocol-era modern
   ```
4. Teruskan dengan [pelajaran pelayan pertama](./03-GettingStarted/01-first-server/README.md) dan [perjalanan pembelajaran](#your-learning-journey). Untuk menggunakan bahasa lain, pilih [sampel kalkulator](#basic-mcp-calculator-samples), seperti [kalkulator Python](./03-GettingStarted/samples/python/README.md).

## Versi MCP

Kurikulum ini menyasarkan [spesifikasi MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28). MCP menggunakan versi protokol berasaskan tarikh; lihat [pengversian spesifikasi](https://modelcontextprotocol.io/specification/versioning) dan [Perubahan dalam MCP](./01-CoreConcepts/mcp-2026-07-28.md) untuk mendapatkan butiran.

Versi `2026-07-28` menghapuskan `initialize` jabat tangan dan `Mcp-Session-Id` sesi protokol. Anda tidak perlu membuka sesi sebelum memanggil alat: setiap permintaan menyertakan versi protokol dan keupayaan klien, dan klien boleh memanggil `server/discover` terlebih dahulu untuk mengetahui perkara yang disokong oleh pelayan. Aplikasi masih boleh mengekalkan keadaan masing-masing; MCP cuma tidak mewajibkan protokol membawanya. Pelajaran yang sengaja mengekalkan tingkah laku lama akan melabelkannya sebagai legasi.

## Status semasa

Setakat 4 Disember 2026, pelajaran dan sampel pihak pertama dalam modul 00-12 menyasarkan MCP `2026-07-28`. Pelayan, hos dan penyedia luaran yang disebut dalam pelajaran mungkin menyokong semakan lain.

- **Semakan automatik:** Aliran kerja pengesahan [sampel](https://github.com/microsoft/mcp-for-beginners/actions/runs/48531343374) ([takrif](../../.github/workflows/samples-ci.yml)) lulus 60 tugasan pada `main` pada komit `7977ad14`; satu tugasan bersyarat dilangkau. Ia merangkumi Rust, Java, JavaScript dan TypeScript, .NET serta Python. Sesetengah tugasan ialah suite ujian bersama yang meliputi beberapa sampel. Perubahan seterusnya disahkan dalam permintaan tarik masing-masing.
- **Perkara yang tidak dibuktikan oleh semakan:** Semakan menjalankan binaan dan ujian luar talian. Semakan tidak menjalankan setiap cebisan kod dalam pelajaran dan tidak menguji penyedia model atau awan langsung, aliran log masuk atau alat grafik. Semak prasyarat setiap pelajaran untuk langkah yang memerlukan akaun atau sumber anda sendiri.
- **Butiran dan sejarah:** Log perubahan [menyenaraikan perubahan kurikulum mengikut tarikh. Laporan](./changelog.md) pemulihan [merekodkan skop pengesahan dan jurang yang masih ada, manakala](./REMEDIATION_REPORT.md) laporan audit [ialah garis dasar sejarah bertarikh 2 Disember.](./AUDIT_REPORT.md) ialah garis dasar sejarah bertarikh 2 Disember.
- **Terjemahan:** Hanya fail bahasa Inggeris dikemas kini secara manual. Salinan terjemahan dijana dan mungkin ketinggalan berbanding perubahan bahasa Inggeris terkini.

## Perjalanan pembelajaran anda

Ikuti peringkat ini mengikut turutan, atau gunakan jadual kurikulum untuk memilih topik.

1. **Fahami:** Mulakan dengan [pengenalan](./00-Introduction/README.md) dan [konsep teras](./01-CoreConcepts/README.md).
2. **Bina:** Cipta [pelayan pertama](./03-GettingStarted/01-first-server/README.md), [klien](./03-GettingStarted/02-client/README.md), dan [klien LLM](./03-GettingStarted/03-llm-client/README.md). Kemudian terokai [VS Code](./03-GettingStarted/04-vscode/README.md), [stdio](./03-GettingStarted/05-stdio-server/README.md), [HTTP boleh strim](./03-GettingStarted/06-http-streaming/README.md), dan [Inspector](./03-GettingStarted/13-mcp-inspector/README.md). Sebagai pilihan, cuba [Foundry Toolkit](./03-GettingStarted/07-aitk/README.md) dan [hos MCP lain](./03-GettingStarted/12-mcp-hosts/README.md).
3. **Lindungi:** Kaji [keselamatan](./02-Security/README.md), [pengesahan ringkas](./03-GettingStarted/11-simple-auth/README.md), [OAuth](./05-AdvancedTopics/mcp-oauth2-demo/README.md), dan [Microsoft Entra ID](./05-AdvancedTopics/mcp-security-entra/README.md).
4. **Gunakan:** Terokai [pengujian](./03-GettingStarted/08-testing/README.md), [penggunaan](./03-GettingStarted/09-deployment/README.md), [pelaksanaan praktikal](./04-PracticalImplementation/README.md), [amalan terbaik](./08-BestPractices/README.md), dan [kajian kes](./09-CaseStudy/README.md).
5. **Teroka lebih lanjut:** Pilih daripada [topik lanjutan](./05-AdvancedTopics/README.md), [sumbangan komuniti](./06-CommunityContributions/README.md), [pelajaran penggunaan awal](./07-LessonsfromEarlyAdoption/README.md), [bengkel](./10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/README.md), [makmal pangkalan data](./11-MCPServerHandsOnLabs/README.md), dan [alat](./12-tooling/README.md). Sebagai pilihan, terokai [penggunaan pelayan lanjutan](./03-GettingStarted/10-advanced/README.md), [pencetusan MRTR](./05-AdvancedTopics/mcp-protocol-features/README.md), dan [Aplikasi MCP](./03-GettingStarted/15-mcp-apps/README.md).

## Kurikulum lengkap

Masa ialah anggaran perancangan, bukan tempoh yang diukur, dan tidak termasuk persediaan, muat turun serta penyediaan awan. Indeks adalah untuk navigasi, bukannya pelajaran tambahan yang diperuntukkan masa. **Pemula** mengandaikan tiada pengalaman dengan MCP; **pertengahan** mengandaikan anda boleh membina alat setempat; **lanjutan** mengandaikan anda boleh mengamankan dan mengujinya. Setiap pelajaran terpaut menyatakan prasyaratnya sendiri.

| Modul | Topik | Penerangan | Pautan | Tahap | Anggaran masa |
|--------|-------|-------------|------|-------|----------------|
| 00 | Pengenalan kepada MCP | Gambaran keseluruhan Protokol Konteks Model dan kepentingannya dalam saluran paip AI | [Baca selanjutnya](./00-Introduction/README.md) | Pemula | 20–40 min |
| 0.1 | Glosari MCP | Takrif dalam bahasa mudah bagi hos, klien, pelayan, penemuan, kebenaran dan istilah teras lain | [Glosari](./00-Introduction/glossary.md) | Pemula | Rujukan |
| 01 | Konsep Teras Diterangkan | Penerokaan mendalam tentang konsep teras MCP | [Baca selanjutnya](./01-CoreConcepts/README.md) | Pemula | 20–40 min |
| 1.1 | Perubahan dalam MCP (2026-07-28) | Protokol tanpa keadaan, rangka kerja Extensions dan penamatan ciri dalam spesifikasi semasa | [Panduan](./01-CoreConcepts/mcp-2026-07-28.md) | Pemula | 20–40 min |
| 02 | Keselamatan dalam MCP | Ancaman keselamatan dan amalan terbaik; senarai semak perusahaan adalah pilihan | [Baca selanjutnya](./02-Security/README.md) | Pemula | 20–40 min |
| 2.1 | Kebenaran CIMD dan DCR | Bandingkan pendaftaran CIMD yang disyorkan dengan sandaran DCR yang telah ditamatkan menggunakan pelayan MCP yang dilindungi | [Sampel](./02-Security/samples/cimd-dcr-auth/README.md) | Lanjutan | 60–120 min |
| 03 | Bermula dengan MCP | Persediaan persekitaran, pelayan asas/klien, penyepaduan | [Baca selanjutnya](./03-GettingStarted/README.md) | Pemula | Navigasi |
| 3.1 | Pelayan Pertama | Cipta pelayan MCP pertama anda | [Panduan](./03-GettingStarted/01-first-server/README.md) | Pemula | 45–90 min |
| 3.2 | Klien Pertama | Bangunkan klien MCP asas | [Panduan](./03-GettingStarted/02-client/README.md) | Pemula | 45–90 min |
| 3.3 | Klien dengan LLM | Sepadukan model bahasa besar | [Panduan](./03-GettingStarted/03-llm-client/README.md) | Pemula | 45–90 min |
| 3.4 | Penyepaduan VS Code | Gunakan pelayan MCP dalam VS Code | [Panduan](./03-GettingStarted/04-vscode/README.md) | Pemula | 45–90 min |
| 3.5 | Pelayan stdio | Cipta pelayan menggunakan pengangkutan stdio | [Panduan](./03-GettingStarted/05-stdio-server/README.md) | Pemula | 45–90 min |
| 3.6 | Penstriman HTTP | Laksanakan penstriman HTTP dalam MCP | [Panduan](./03-GettingStarted/06-http-streaming/README.md) | Pemula | 45–90 min |
| 3.7 | Microsoft Foundry Toolkit | Gunakan Microsoft Foundry Toolkit dengan MCP | [Panduan](./03-GettingStarted/07-aitk/README.md) | Pemula | 45–90 min |
| 3.8 | Pengujian | Uji pelaksanaan pelayan MCP anda | [Panduan](./03-GettingStarted/08-testing/README.md) | Pertengahan | 45–90 min |
| 3.9 | Penggunaan | Gunakan pelayan MCP dalam persekitaran produksi | [Panduan](./03-GettingStarted/09-deployment/README.md) | Pertengahan | 60–120 min |
| 3.10 | Penggunaan pelayan lanjutan | Gunakan pelayan lanjutan untuk menggunakan ciri lanjutan dan menambah baik seni bina | [Panduan](./03-GettingStarted/10-advanced/README.md) | Lanjutan | 60–120 min |
| 3.11 | Pengesahan ringkas | Bab yang menunjukkan cara menggunakan pengesahan dari awal serta RBAC | [Panduan](./03-GettingStarted/11-simple-auth/README.md) | Pertengahan | 60–120 min |
| 3.12 | Hos MCP | Konfigurasikan Claude Desktop, Cursor, Cline dan hos MCP lain | [Panduan](./03-GettingStarted/12-mcp-hosts/README.md) | Pemula | 45–90 min |
| 3.13 | MCP Inspector | Nyahpepijat dan uji pelayan MCP dengan alat Inspector | [Panduan](./03-GettingStarted/13-mcp-inspector/README.md) | Pemula | 30–45 min |
| 3.14 | Tanya pengguna atau model (dipindahkan) | Dikekalkan untuk penanda halaman lama: tanya pengguna dalam 3.18, tanya model dalam 5.6 atau 3.3 | [Langkah seterusnya](./03-GettingStarted/14-sampling/README.md) | Rujukan | 5 min |
| 3.15 | Aplikasi MCP | Bina Aplikasi MCP | [Panduan](./03-GettingStarted/15-mcp-apps/README.md) | Lanjutan | 60–120 min |
| 3.16 | Apakah itu Foundry Toolbox? | **Pilihan – memerlukan awan.** Senaraikan alat dalam kotak alat Microsoft Foundry dengan MCP Inspector dan Python; memerlukan Azure (sumber berbayar) | [Panduan](./03-GettingStarted/16-foundry-toolbox/README.md) | Pertengahan | 30–45 min |
| 3.17 | Permintaan tanpa keadaan dan pemegang eksplisit | Penemuan, metadata, bakul terikat pemanggil dan dua replika di sebalik penghalaan round-robin; Python, TypeScript, C#serta port Java dan Rust bagi pertukaran teras | [Panduan](./03-GettingStarted/17-stateless-core/README.md) | Pertengahan | 45–60 min |
| 3.18 | Input pengguna berbilang pusingan | Elicitation, persetujuan eksplisit, keadaan sambungan yang dilindungi dan percubaan semula yang selamat; mod URL meminta input dalam pelayar tanpa mendedahkan bukti kelayakan; Python, TypeScript, C#serta klien pariti mod URL Java | [Panduan](./03-GettingStarted/18-multi-round-trip/README.md) | Pertengahan | 45–60 min |
| 3.19 | Langganan dan peristiwa perubahan | Dengar perubahan, sahkan penerimaan, tapis, dengar semula selepas aliran terputus dan deduplikasi percubaan semula menggunakan kunci operasi; Python | [Panduan](./03-GettingStarted/19-subscriptions/README.md) | Pertengahan | 30–45 min |
| 3.20 | Pindahkan rakan setara November | Uji rakan setara lama dan baharu, kembali kepada pilihan lama hanya apabila dibenarkan dan jangan sekali-kali apabila berlaku ralat kebenaran, serta buktikan semakan yang dijalankan menggunakan jejak wayar; makmal Python dengan kad migrasi untuk Python, TypeScript, C#Java dan Rust | [Panduan](./03-GettingStarted/20-migrate-legacy-peer/README.md) | Lanjutan | 60–75 min |
| 04 | Pelaksanaan Praktikal | SDK, penyahpepijatan, pengujian, templat gesaan boleh guna semula | [Baca selanjutnya](./04-PracticalImplementation/README.md) | Pertengahan | 60–120 min |
| 4.1 | Penomboran halaman | Kendalikan set hasil yang besar dengan penomboran halaman berasaskan kursor | [Panduan](./04-PracticalImplementation/pagination/README.md) | Pertengahan | 45–90 min |
| 4.2 | Penyimpanan cache | Simpan katalog dalam cache tanpa berkongsi data penyewa: `ttlMs`, `cacheScope`cache peribadi bagi setiap konteks kebenaran dan pembatalan cache apabila berlaku perubahan | [Panduan](./04-PracticalImplementation/caching/README.md) | Pertengahan | 30–45 min |
| 05 | Topik Lanjutan dalam MCP | AI multimodal, penskalaan, penggunaan perusahaan | [Baca selanjutnya](./05-AdvancedTopics/README.md) | Lanjutan | Navigasi |
| 5.1 | Integrasi Azure | Integrasi MCP dengan Azure | [Panduan](./05-AdvancedTopics/mcp-integration/README.md) | Lanjutan | 60–120 min |
| 5.2 | Multimodaliti | Bekerja dengan pelbagai modaliti | [Panduan](./05-AdvancedTopics/mcp-multi-modality/README.md) | Lanjutan | 60–120 min |
| 5.3 | Demo OAuth2 | Laksanakan pengesahan OAuth2 | [Panduan](./05-AdvancedTopics/mcp-oauth2-demo/README.md) | Pertengahan | 60–120 min |
| 5.4 | Konteks eksplisit | Gunakan argumen, URI sumber dan pemegang yang dikeluarkan oleh pelayan; Roots legasi telah ditamatkan dalam MCP `2026-07-28` | [Panduan](./05-AdvancedTopics/mcp-root-contexts/README.md) | Lanjutan | 60–120 min |
| 5.5 | Penghalaan | Strategi penghalaan MCP | [Panduan](./05-AdvancedTopics/mcp-routing/README.md) | Lanjutan | 60–120 min |
| 5.6 | Panggil model secara langsung | Jana dengan penyedia model secara langsung, dengan had kos dan persetujuan berasingan; Sampling legasi telah ditamatkan dalam MCP `2026-07-28` | [Panduan](./05-AdvancedTopics/mcp-sampling/README.md) | Lanjutan | 60–120 min |
| 5.7 | Penskalaan | Skalakan pelaksanaan MCP | [Panduan](./05-AdvancedTopics/mcp-scaling/README.md) | Lanjutan | 60–120 min |
| 5.8 | Keselamatan | Pertimbangan keselamatan lanjutan | [Panduan](./05-AdvancedTopics/mcp-security/README.md) | Lanjutan | 60–120 min |
| 5.9 | Carian Web | Laksanakan keupayaan carian web | [Panduan](./05-AdvancedTopics/web-search-mcp/README.md) | Lanjutan | 60–120 min |
| 5.10 | Penstriman Masa Nyata | Bina fungsi penstriman masa nyata | [Panduan](./05-AdvancedTopics/mcp-realtimestreaming/README.md) | Lanjutan | 60–120 min |
| 5.11 | Carian Masa Nyata | Laksanakan carian masa nyata | [Panduan](./05-AdvancedTopics/mcp-realtimesearch/README.md) | Lanjutan | 60–120 min |
| 5.12 | Pengesahan Entra ID | Pengesahan dengan Microsoft Entra ID | [Panduan](./05-AdvancedTopics/mcp-security-entra/README.md) | Pertengahan | 60–120 min |
| 5.13 | Integrasi Foundry | Integrasikan dengan Microsoft Foundry | [Panduan](./05-AdvancedTopics/mcp-foundry-agent-integration/README.md) | Lanjutan | 60–120 min |
| 5.14 | Kejuruteraan Konteks | Teknik untuk kejuruteraan konteks yang berkesan | [Panduan](./05-AdvancedTopics/mcp-contextengineering/README.md) | Lanjutan | 60–120 min |
| 5.15 | Pengangkutan Tersuai MCP | Pelaksanaan Pengangkutan Tersuai | [Panduan](./05-AdvancedTopics/mcp-transport/README.md) | Lanjutan | 60–120 min |
| 5.16 | Ciri Protokol | Pemberitahuan kemajuan, pembatalan, templat sumber | [Panduan](./05-AdvancedTopics/mcp-protocol-features/README.md) | Lanjutan | 60–120 min |
| 5.17 | Penaakulan Berbilang Ejen Adversarial | Dua ejen berhujah untuk sisi yang bertentangan menggunakan alat MCP yang dikongsi, dinilai oleh ejen pengadil | [Panduan](./05-AdvancedTopics/mcp-adversarial-agents/README.md) | Lanjutan | 60–120 min |
| 5.18 | Ejen Dihoskan dengan Foundry Toolbox | **Pilihan – memerlukan awan.** Ejen dihoskan Python atau .NET yang menggunakan kotak alat Foundry, dengan semakan kelulusan di pihak pemanggil, pemautan versi dan carian alat; memerlukan Azure (sumber berbayar) | [Panduan](./05-AdvancedTopics/mcp-foundry-toolbox/README.md) | Lanjutan | 60–90 min |
| 5.19 | Sambungan beta | **Elektif.** Bandingkan Skills, Server Cards dan Events mengikut peringkat kitar hayat; jalankan fixture Events mod pengundian setempat | [Panduan](./05-AdvancedTopics/mcp-beta-extensions/README.md) | Lanjutan | 45–60 min |
| 5.20 | Sambungan Tasks | Pulangkan tugasan, bukan janji: pilih untuk ikut serta, undi status, berikan input, batalkan dan sambung semula selepas dimulakan semula (Sambungan beta); Python, C# | [Panduan](./05-AdvancedTopics/mcp-tasks/README.md) | Lanjutan | 60–75 min |
| 5.21 | Dasar get laluan | Benarkan permintaan yang benar-benar diteruskan oleh get laluan: semak penghalaan dan `Mcp-Param-*` pengepala berbanding isi, benarkan berdasarkan token, tingkatkan skop, sebarkan konteks jejak W3C dan cuba semula penulisan yang hilang dengan selamat; Python, TypeScript; dasar APIM pilihan | [Panduan](./05-AdvancedTopics/mcp-gateway-policy/README.md) | Lanjutan | 75–90 min |
| 5.22 | Pengesahan perusahaan (elektif) | Siapa yang mengeluarkan token ini, dan untuk siapa? Bandingkan delegasi pengguna, kelayakan klien (M2M) dan pertukaran ID-JAG Kebenaran Terurus Perusahaan mengikut penerbit dan khalayak, dengan penerbit setempat sahaja; Python, TypeScript | [Panduan](./05-AdvancedTopics/mcp-enterprise-auth/README.md) | Lanjutan | 60–90 min |
| 06 | Sumbangan Komuniti | Cara menyumbang kepada ekosistem MCP | [Panduan](./06-CommunityContributions/README.md) | Pertengahan | 20–40 min |
| 6.1 | Penemuan tidak sama dengan kepercayaan | Sahkan penyenaraian daftar, tetapkan definisi alat dan asingkan penemuan daripada kebenaran | [Panduan](./06-CommunityContributions/discover-vs-trust/README.md) | Pertengahan | 45–60 min |
| 07 | Pandangan daripada Penggunaan Awal | Kisah pelaksanaan dalam dunia sebenar | [Panduan](./07-LessonsfromEarlyAdoption/README.md) | Pertengahan | 20–40 min |
| 7.1 | Pelayan MCP Microsoft | Terokai contoh pelayan MCP Microsoft | [Panduan](./07-LessonsfromEarlyAdoption/microsoft-mcp-servers.md) | Pertengahan | 20–40 min |
| 08 | Amalan Terbaik untuk MCP | Prestasi, toleransi terhadap kerosakan, daya tahan | [Panduan](./08-BestPractices/README.md) | Pertengahan | 20–40 min |
| 8.1 | Sidecar kebolehpercayaan | Terokai corak kebolehpercayaan | [Panduan](./08-BestPractices/reliability-sidecars/README.md) | Pertengahan | 60–120 min |
| 8.2 | Reka bentuk alat | Reka alat yang boleh dipilih oleh model dan dipercayai oleh klien: hasil berstruktur, had skema, definisi yang dipinkan | [Panduan](./08-BestPractices/tool-design/README.md) | Pertengahan | 60–90 min |
| 09 | Kajian Kes MCP | Contoh pelaksanaan praktikal | [Panduan](./09-CaseStudy/README.md) | Pertengahan | 20–40 min |
| 9.1 | Kajian kes MCP dokumentasi | Terokai senario pelayan dokumentasi | [Panduan](./09-CaseStudy/docs-mcp/README.md) | Pertengahan | 45–90 min |
| 10 | Bengkel Amali | Membina Pelayan MCP dengan Microsoft Foundry Toolkit | [Bengkel](./10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/README.md) | Pertengahan | Navigasi |
| 10.1 | Model dan ejen | Terokai model dan ejen | [Makmal 1](./10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab1/README.md) | Pertengahan | 45–90 min |
| 10.2 | Ejen pelayar | Sambungkan ejen pelayar | [Makmal 2](./10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab2/README.md) | Pertengahan | 45–90 min |
| 10.3 | Pelayan cuaca | Bina pelayan cuaca | [Makmal 3](./10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab3/README.md) | Pertengahan | 45–90 min |
| 10.4 | Aliran kerja pembangunan | Automatikkan aliran kerja Git dan editor | [Makmal 4](./10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab4/README.md) | Pertengahan | 45–90 min |
| 11 | Integrasi Pangkalan Data Pelayan MCP | Laluan pembelajaran amali menyeluruh dengan 13 makmal untuk integrasi PostgreSQL | [Makmal](./11-MCPServerHandsOnLabs/README.md) | Lanjutan | Navigasi |
| 11.1 | Pengenalan | Gambaran keseluruhan MCP dengan integrasi pangkalan data dan kes penggunaan analitik peruncitan | [Makmal 00](./11-MCPServerHandsOnLabs/00-Introduction/README.md) | Lanjutan | 45–90 min setiap satu |
| 11.2 | Seni Bina Teras | Memahami seni bina pelayan MCP, lapisan pangkalan data dan corak keselamatan | [Makmal 01](./11-MCPServerHandsOnLabs/01-Architecture/README.md) | Lanjutan | 45–90 min setiap satu |
| 11.3 | Keselamatan & Berbilang Penyewa | Keselamatan Tahap Baris, pengesahan dan akses data berbilang penyewa | [Makmal 02](./11-MCPServerHandsOnLabs/02-Security/README.md) | Lanjutan | 45–90 min setiap satu |
| 11.4 | Persediaan Persekitaran | Menyediakan persekitaran pembangunan, Docker dan sumber Azure | [Makmal 03](./11-MCPServerHandsOnLabs/03-Setup/README.md) | Lanjutan | 45–90 min setiap satu |
| 11.5 | Reka Bentuk Pangkalan Data | Persediaan PostgreSQL, reka bentuk skema peruncitan dan data sampel | [Makmal 04](./11-MCPServerHandsOnLabs/04-Database/README.md) | Lanjutan | 45–90 min setiap satu |
| 11.6 | Pelaksanaan Pelayan MCP | Membina pelayan dengan integrasi pangkalan data | [Makmal 05](./11-MCPServerHandsOnLabs/05-MCP-Server/README.md) | Lanjutan | 45–90 min setiap satu |
| 11.7 | Pembangunan Alat | Mencipta alat pertanyaan pangkalan data dan introspeksi skema | [Makmal 06](./11-MCPServerHandsOnLabs/06-Tools/README.md) | Lanjutan | 45–90 min setiap satu |
| 11.8 | Carian Semantik | Melaksanakan benaman vektor dengan Azure OpenAI dan pgvector | [Makmal 07](./11-MCPServerHandsOnLabs/07-Semantic-Search/README.md) | Lanjutan | 45–90 min setiap satu |
| 11.9 | Pengujian & Penyahpepijatan | Strategi pengujian, alat penyahpepijatan dan pendekatan pengesahan | [Makmal 08](./11-MCPServerHandsOnLabs/08-Testing/README.md) | Lanjutan | 45–90 min setiap satu |
| 11.10 | Integrasi VS Code | Mengkonfigurasi integrasi MCP VS Code dan penggunaan AI Chat | [Makmal 09](./11-MCPServerHandsOnLabs/09-VS-Code/README.md) | Lanjutan | 45–90 min setiap satu |
| 11.11 | Strategi Penerapan | Penerapan Docker, Azure Container Apps dan pertimbangan penskalaan | [Makmal 10](./11-MCPServerHandsOnLabs/10-Deployment/README.md) | Lanjutan | 45–90 min setiap satu |
| 11.11a | Dua replika sebenar | **Elektif.** Jalankan panggilan yang sama pada dua proses replika dengan stor kongsi, mulakan semula salah satu, cuba semula dengan selamat dan kaitkan jejak; templat Azure dengan had belanjawan tersedia sebagai pilihan | [Panduan](./11-MCPServerHandsOnLabs/10-Deployment/two-replicas/README.md) | Lanjutan | 45–60 min |
| 11.12 | Pemantauan | Application Insights, pengelogan, pemantauan prestasi | [Makmal 11](./11-MCPServerHandsOnLabs/11-Monitoring/README.md) | Lanjutan | 45–90 min setiap satu |
| 11.13 | Amalan Terbaik | Pengoptimuman prestasi, pengukuhan keselamatan dan petua untuk produksi | [Makmal 12](./11-MCPServerHandsOnLabs/12-Best-Practices/README.md) | Lanjutan | 45–90 min setiap satu |
| 12 | Alatan | Sambungkan pelayan MCP kepada aplikasi hos | [Panduan](./12-tooling/README.md) | Pertengahan | 20–40 min |
| 12.1 | Aplikasi Copilot | Gunakan pelayan MCP dalam aplikasi Copilot | [Panduan](./12-tooling/01-copilot-app/README.md) | Pertengahan | 45–90 min |

## Projek kod sampel

Pilih sampel kalkulator untuk bermula, kemudian terokai pelaksanaan praktikal.

### Sampel kalkulator MCP asas

| Bahasa | Penerangan | Pautan |
|----------|-------------|------|
| C# | Contoh Pelayan MCP | [Lihat Kod](./03-GettingStarted/samples/csharp/README.md) |
| Java | Kalkulator MCP | [Lihat Kod](./03-GettingStarted/samples/java/calculator/README.md) |
| JavaScript | Demo MCP | [Lihat Kod](./03-GettingStarted/samples/javascript/README.md) |
| Python | Pelayan MCP | [Lihat Kod](./03-GettingStarted/samples/python/README.md) |
| TypeScript | Contoh MCP | [Lihat Kod](./03-GettingStarted/samples/typescript/README.md) |
| Rust | Contoh MCP | [Lihat Kod](./03-GettingStarted/samples/rust/README.md) |

### Pelaksanaan MCP lanjutan

| Bahasa | Penerangan | Pautan |
|----------|-------------|------|
| C# | Contoh Lanjutan | [Lihat Kod](./04-PracticalImplementation/samples/csharp/README.md) |
| Java dengan Spring | Contoh Aplikasi Kontena | [Lihat Kod](./04-PracticalImplementation/samples/java/containerapp/README.md) |
| JavaScript | Contoh Lanjutan | [Lihat Kod](./04-PracticalImplementation/samples/javascript/README.md) |
| Python | Pelaksanaan Kompleks | [Lihat Kod](./04-PracticalImplementation/samples/python/README.md) |
| TypeScript | Contoh Kontena | [Lihat Kod](./04-PracticalImplementation/samples/typescript/README.md) |

## Latar belakang penting

MCP ialah protokol: satu set peraturan bersama untuk bertukar maklumat. MCP **hos** ialah aplikasi yang mengurus interaksi dengan model dan mencipta **klien** MCP bagi setiap **pelayan** yang disambungkannya. Setiap klien berkomunikasi dengan tepat satu pelayan. Pelayan mendedahkan keupayaan seperti alat, sumber dan gesaan. Model itu sendiri bukan klien MCP.

## Bantuan dan sumber

- Gunakan [panduan pembelajaran](./study_guide.md) untuk melihat peta visual dan laluan pembelajaran yang disyorkan, [glosari](./00-Introduction/glossary.md) untuk istilah yang kurang biasa, dan [log perubahan](./changelog.md) untuk kemas kini kurikulum.
- Sertai [Discord Microsoft Foundry](https://discord.gg/nTYy5BXMWG) untuk membincangkan MCP, atau kunjungi [Forum Pembangun Microsoft Foundry](https://aka.ms/foundry/forum) untuk maklum balas produk dan melaporkan ralat.
- Terokai [dokumentasi MCP](https://modelcontextprotocol.io/) dan [komuniti MCP](https://modelcontextprotocol.io/community/communication).

### Sokongan berbilang bahasa

#### Terjemahan diselenggarakan dengan [Co-op Translator](https://github.com/Azure/co-op-translator)

<!-- CO-OP TRANSLATOR LANGUAGES TABLE START -->
[Arab](../ar/README.md) | [Benggali](../bn/README.md) | [Bulgaria](../bg/README.md) | [Burma (Myanmar)](../my/README.md) | [Cina (Ringkas)](../zh-CN/README.md) | [Cina (Tradisional, Hong Kong)](../zh-HK/README.md) | [Cina (Tradisional, Macau)](../zh-MO/README.md) | [Cina (Tradisional, Taiwan)](../zh-TW/README.md) | [Croatia](../hr/README.md) | [Czech](../cs/README.md) | [Denmark](../da/README.md) | [Belanda](../nl/README.md) | [Estonia](../et/README.md) | [Finland](../fi/README.md) | [Perancis](../fr/README.md) | [Jerman](../de/README.md) | [Yunani](../el/README.md) | [Ibrani](../he/README.md) | [Hindi](../hi/README.md) | [Hungary](../hu/README.md) | [Indonesia](../id/README.md) | [Itali](../it/README.md) | [Jepun](../ja/README.md) | [Kannada](../kn/README.md) | [Khmer](../km/README.md) | [Korea](../ko/README.md) | [Lithuania](../lt/README.md) | [Melayu](./README.md) | [Malayalam](../ml/README.md) | [Marathi](../mr/README.md) | [Nepal](../ne/README.md) | [Pidgin Nigeria](../pcm/README.md) | [Norway](../no/README.md) | [Parsi (Farsi)](../fa/README.md) | [Poland](../pl/README.md) | [Portugis (Brazil)](../pt-BR/README.md) | [Portugis (Portugal)](../pt-PT/README.md) | [Punjabi (Gurmukhi)](../pa/README.md) | [Romania](../ro/README.md) | [Rusia](../ru/README.md) | [Serbia (Cyrillic)](../sr/README.md) | [Slovak](../sk/README.md) | [Slovenia](../sl/README.md) | [Sepanyol](../es/README.md) | [Swahili](../sw/README.md) | [Sweden](../sv/README.md) | [Tagalog (Filipina)](../tl/README.md) | [Tamil](../ta/README.md) | [Telugu](../te/README.md) | [Thai](../th/README.md) | [Turki](../tr/README.md) | [Ukraine](../uk/README.md) | [Urdu](../ur/README.md) | [Vietnam](../vi/README.md)

> **Lebih suka mengklon secara setempat??**
>
> Repositori ini merangkumi lebih daripada 50 terjemahan bahasa yang meningkatkan saiz muat turun dengan ketara. Untuk mengklon tanpa terjemahan, gunakan sparse checkout:
>
> **Bash / macOS / Linux:**
> ```bash
> git clone --filter=blob:none --sparse https://github.com/microsoft/mcp-for-beginners.git
> cd mcp-for-beginners
> git sparse-checkout set --no-cone '/*' '!translations' '!translated_images'
> ```
>
> **CMD (Windows):**
> ```cmd
> git clone --filter=blob:none --sparse https://github.com/microsoft/mcp-for-beginners.git
> cd mcp-for-beginners
> git sparse-checkout set --no-cone "/*" "!translations" "!translated_images"
> ```
>
> Dengan cara ini, anda mendapat semua yang diperlukan untuk menamatkan kursus dengan muat turun yang jauh lebih pantas.
<!-- CO-OP TRANSLATOR LANGUAGES TABLE END -->

## 🤝 Menyumbang kepada Komuniti Pembelajaran

Kurikulum ini menjadi lebih mantap dengan sumbangan daripada pelajar seperti anda! Sama ada anda membetulkan kesilapan taip, mencadangkan penerangan yang lebih jelas atau menambah contoh baharu, sumbangan anda membantu pemula lain berjaya.

Terima kasih kepada Microsoft Valued Professional [Shivam Goyal](https://www.linkedin.com/in/shivam2003/) kerana menyumbang contoh kod.

Proses sumbangan direka agar mesra dan menyokong semua penyumbang. Kebanyakan sumbangan memerlukan Perjanjian Lesen Penyumbang (CLA), tetapi alat automatik akan membimbing anda melalui proses ini dengan lancar.

## 📜 Pembelajaran Sumber Terbuka

Seluruh kurikulum ini tersedia di bawah lesen MIT [LESEN](../../LICENSE), yang bermaksud anda boleh menggunakannya, mengubah suainya dan berkongsinya secara bebas. Hal ini menyokong misi kami untuk menjadikan pengetahuan MCP mudah diakses oleh pembangun di mana-mana sahaja.
## 🤝 Garis Panduan Sumbangan

Projek ini mengalu-alukan sumbangan dan cadangan. Kebanyakan sumbangan memerlukan anda bersetuju dengan
Perjanjian Lesen Penyumbang (CLA) yang mengisytiharkan bahawa anda berhak untuk memberikan, dan benar-benar memberikan, kepada kami
hak untuk menggunakan sumbangan anda. Untuk maklumat lanjut, lawati <https://cla.opensource.microsoft.com>.

Apabila anda menyerahkan permintaan tarik, bot CLA akan menentukan secara automatik sama ada anda perlu memberikan
CLA dan menandakan PR sewajarnya (contohnya, semakan status, komen). Ikuti sahaja arahan
yang diberikan oleh bot. Anda hanya perlu melakukan ini sekali sahaja untuk semua repositori yang menggunakan CLA kami.

Projek ini telah menerima pakai [Tatakelakuan Sumber Terbuka Microsoft](https://opensource.microsoft.com/codeofconduct/).
Untuk maklumat lanjut, lihat [Soalan Lazim Tatakelakuan](https://opensource.microsoft.com/codeofconduct/faq/) atau
hubungi [opencode@microsoft.com](mailto:opencode@microsoft.com) jika anda mempunyai soalan atau komen tambahan.

---

*Bersedia untuk memulakan perjalanan MCP anda? Mulakan dengan [Modul 00 - Pengenalan kepada MCP](./00-Introduction/README.md) dan mulakan langkah pertama anda dalam dunia pembangunan Model Context Protocol!*



## 🎒 Kursus Lain
Pasukan kami menghasilkan kursus lain! Lihat:

<!-- CO-OP TRANSLATOR OTHER COURSES START -->
### LangChain
[![LangChain4j untuk Pemula](https://img.shields.io/badge/LangChain4j%20for%20Beginners-22C55E?style=for-the-badge&&labelColor=E5E7EB&color=0553D6)](https://aka.ms/langchain4j-for-beginners)
[![LangChain.js untuk Pemula](https://img.shields.io/badge/LangChain.js%20for%20Beginners-22C55E?style=for-the-badge&labelColor=E5E7EB&color=0553D6)](https://aka.ms/langchainjs-for-beginners?WT.mc_id=m365-94501-dwahlin)
[![LangChain untuk Pemula](https://img.shields.io/badge/LangChain%20for%20Beginners-22C55E?style=for-the-badge&labelColor=E5E7EB&color=0553D6)](https://github.com/microsoft/langchain-for-beginners?WT.mc_id=m365-94501-dwahlin)
---

### Azure / Edge / MCP / Ejen
[![AZD untuk Pemula](https://img.shields.io/badge/AZD%20for%20Beginners-0078D4?style=for-the-badge&labelColor=E5E7EB&color=0078D4)](https://github.com/microsoft/AZD-for-beginners?WT.mc_id=academic-105485-koreyst)
[![Edge AI untuk Pemula](https://img.shields.io/badge/Edge%20AI%20for%20Beginners-00B8E4?style=for-the-badge&labelColor=E5E7EB&color=00B8E4)](https://github.com/microsoft/edgeai-for-beginners?WT.mc_id=academic-105485-koreyst)
[![MCP untuk Pemula](https://img.shields.io/badge/MCP%20for%20Beginners-009688?style=for-the-badge&labelColor=E5E7EB&color=009688)](https://github.com/microsoft/mcp-for-beginners?WT.mc_id=academic-105485-koreyst)
[![Ejen AI untuk Pemula](https://img.shields.io/badge/AI%20Agents%20for%20Beginners-00C49A?style=for-the-badge&labelColor=E5E7EB&color=00C49A)](https://github.com/microsoft/ai-agents-for-beginners?WT.mc_id=academic-105485-koreyst)

---
 
### Siri AI Generatif
[![AI Generatif untuk Pemula](https://img.shields.io/badge/Generative%20AI%20for%20Beginners-8B5CF6?style=for-the-badge&labelColor=E5E7EB&color=8B5CF6)](https://github.com/microsoft/generative-ai-for-beginners?WT.mc_id=academic-105485-koreyst)
[![AI Generatif (.NET)](https://img.shields.io/badge/Generative%20AI%20(.NET)-9333EA?style=for-the-badge&labelColor=E5E7EB&color=9333EA)](https://github.com/microsoft/Generative-AI-for-beginners-dotnet?WT.mc_id=academic-105485-koreyst)
[![AI Generatif (Java)](https://img.shields.io/badge/Generative%20AI%20(Java)-C084FC?style=for-the-badge&labelColor=E5E7EB&color=C084FC)](https://github.com/microsoft/generative-ai-for-beginners-java?WT.mc_id=academic-105485-koreyst)
[![AI Generatif (JavaScript)](https://img.shields.io/badge/Generative%20AI%20(JavaScript)-E879F9?style=for-the-badge&labelColor=E5E7EB&color=E879F9)](https://github.com/microsoft/generative-ai-with-javascript?WT.mc_id=academic-105485-koreyst)

---
 
### Pembelajaran Teras
[![ML untuk Pemula](https://img.shields.io/badge/ML%20for%20Beginners-22C55E?style=for-the-badge&labelColor=E5E7EB&color=22C55E)](https://aka.ms/ml-beginners?WT.mc_id=academic-105485-koreyst)
[![Sains Data untuk Pemula](https://img.shields.io/badge/Data%20Science%20for%20Beginners-84CC16?style=for-the-badge&labelColor=E5E7EB&color=84CC16)](https://aka.ms/datascience-beginners?WT.mc_id=academic-105485-koreyst)
[![AI untuk Pemula](https://img.shields.io/badge/AI%20for%20Beginners-A3E635?style=for-the-badge&labelColor=E5E7EB&color=A3E635)](https://aka.ms/ai-beginners?WT.mc_id=academic-105485-koreyst)
[![Keselamatan Siber untuk Pemula](https://img.shields.io/badge/Cybersecurity%20for%20Beginners-F97316?style=for-the-badge&labelColor=E5E7EB&color=F97316)](https://github.com/microsoft/Security-101?WT.mc_id=academic-96948-sayoung)
[![Pembangunan Web untuk Pemula](https://img.shields.io/badge/Web%20Dev%20for%20Beginners-EC4899?style=for-the-badge&labelColor=E5E7EB&color=EC4899)](https://aka.ms/webdev-beginners?WT.mc_id=academic-105485-koreyst)
[![IoT untuk Pemula](https://img.shields.io/badge/IoT%20for%20Beginners-14B8A6?style=for-the-badge&labelColor=E5E7EB&color=14B8A6)](https://aka.ms/iot-beginners?WT.mc_id=academic-105485-koreyst)
[![Pembangunan XR untuk Pemula](https://img.shields.io/badge/XR%20Development%20for%20Beginners-38BDF8?style=for-the-badge&labelColor=E5E7EB&color=38BDF8)](https://github.com/microsoft/xr-development-for-beginners?WT.mc_id=academic-105485-koreyst)

---
 
### Siri Copilot
[![Copilot untuk Pengaturcaraan Berpasangan AI](https://img.shields.io/badge/Copilot%20for%20AI%20Paired%20Programming-FACC15?style=for-the-badge&labelColor=E5E7EB&color=FACC15)](https://aka.ms/GitHubCopilotAI?WT.mc_id=academic-105485-koreyst)
[![Copilot untuk C#/.NET](https://img.shields.io/badge/Copilot%20for%20C%23/.NET-FBBF24?style=for-the-badge&labelColor=E5E7EB&color=FBBF24)](https://github.com/microsoft/mastering-github-copilot-for-dotnet-csharp-developers?WT.mc_id=academic-105485-koreyst)
[![Pengembaraan Copilot](https://img.shields.io/badge/Copilot%20Adventure-FDE68A?style=for-the-badge&labelColor=E5E7EB&color=FDE68A)](https://github.com/microsoft/CopilotAdventures?WT.mc_id=academic-105485-koreyst)
<!-- CO-OP TRANSLATOR OTHER COURSES END -->

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan perkhidmatan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Walaupun kami berusaha untuk ketepatan, sila ambil maklum bahawa terjemahan automatik mungkin mengandungi kesilapan atau ketidaktepatan. Dokumen asal dalam bahasa asalnya harus dianggap sebagai sumber yang sahih. Untuk maklumat penting, terjemahan oleh manusia profesional adalah disyorkan. Kami tidak bertanggungjawab terhadap sebarang salah faham atau salah tafsir yang timbul daripada penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->