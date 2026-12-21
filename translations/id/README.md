# Protokol Konteks Model (MCP) untuk pemula

![MCP-for-beginners](../../translated_images/id/mcp-beginners.2ce2b317996369ff.webp) 

[![Kontributor GitHub](https://img.shields.io/github/contributors/microsoft/mcp-for-beginners.svg)](https://GitHub.com/microsoft/mcp-for-beginners/graphs/contributors)
[![Issue GitHub](https://img.shields.io/github/issues/microsoft/mcp-for-beginners.svg)](https://GitHub.com/microsoft/mcp-for-beginners/issues)
[![Pull request GitHub](https://img.shields.io/github/issues-pr/microsoft/mcp-for-beginners.svg)](https://GitHub.com/microsoft/mcp-for-beginners/pulls)
[![PR dipersilakan](https://img.shields.io/badge/PRs-welcome-brightgreen.svg?style=flat-square)](http://makeapullrequest.com)
[![MCP Toplist](https://mcptoplist.com/badge/mcp.so%2Fmcp-for-beginners%2Fmicrosoft.svg)](https://mcptoplist.com/server/mcp.so%2Fmcp-for-beginners%2Fmicrosoft)

[![Pengamat GitHub](https://img.shields.io/github/watchers/microsoft/mcp-for-beginners.svg?style=social&label=Watch)](https://github.com/microsoft/mcp-for-beginners)
[![Fork GitHub](https://img.shields.io/github/forks/microsoft/mcp-for-beginners.svg?style=social&label=Fork)](https://GitHub.com/microsoft/mcp-for-beginners/fork)
[![Bintang GitHub](https://img.shields.io/github/stars/microsoft/mcp-for-beginners?style=social&label=Star)](https://github.com/microsoft/mcp-for-beginners)


[![Discord Microsoft Foundry](https://dcbadge.limes.pink/api/server/nTYy5BXMWG)](https://discord.gg/nTYy5BXMWG)

Kurikulum sumber terbuka ini memperkenalkan dasar-dasar Protokol Konteks Model (MCP) melalui contoh lintas bahasa di dunia nyata dalam .NET (C#), Java, TypeScript, JavaScript, Rust, dan Python. Kurikulum ini dirancang untuk pengembang dan berfokus pada teknik praktis untuk membangun alur kerja AI yang modular, dapat diskalakan, dan aman, mulai dari server pertama berbasis permintaan hingga penemuan, otorisasi, pengujian, penerapan, perutean, dan penskalaan.

## Yang akan Anda pelajari

- Jelaskan host, klien, server MCP, dan kemampuannya.
- Jelaskan cara kerja model MCP tanpa status dan berbasis permintaan: tidak ada sesi yang perlu disiapkan, server mendeskripsikan dirinya dengan `server/discover`, dan setiap permintaan membawa metadatanya sendiri.
- Bangun dan uji server MCP, lalu hubungkan klien.
- Terapkan praktik keamanan pada aplikasi MCP.
- Gunakan MCP dalam proyek praktis dan jelajahi pola lanjutan.

## Mulai cepat

Anda memerlukan pengetahuan pemrograman dasar, [Git](https://git-scm.com/downloads), [Visual Studio Code](https://code.visualstudio.com/), dan [Node.js 26.14.0 LTS](https://nodejs.org/dist/v26.14.0/), yang mencakup npm.

1. Klon repositori dan buka di VS Code:

   ```bash
   git clone https://github.com/microsoft/mcp-for-beginners.git
   cd mcp-for-beginners
   code .
   ```

   Untuk mengunduh tanpa terjemahan, gunakan petunjuk sparse-checkout di [Dukungan multibahasa](#multi-language-support).
2. Instal dan bangun [contoh first-server TypeScript](./03-GettingStarted/01-first-server/solution/typescript/README.md):

   ```bash
   cd 03-GettingStarted/01-first-server/solution/typescript
   npm ci
   npm run build
   ```

3. Jalankan `npm run inspector` sesuai penjelasan dalam contoh. Gunakan rilis Inspector 2.18.0 yang telah ditambal, pilih protokol modern, hubungkan, lalu panggil `add` dengan `1` dan `2`; hasilnya seharusnya `3`. [Panduan Inspector](./03-GettingStarted/13-mcp-inspector/README.md) menjelaskan alat tersebut dan saran keamanan 2.17.0.

   Jika paket Inspector tidak tersedia di registry Anda, ikuti [petunjuk untuk membangun dari sumber](./10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/inspector/README.md), lalu jalankan perintah ini dari direktori contoh, dengan mengganti `<inspector-cli-path>` dengan jalur CLI yang telah dibangun:

   ```bash
   node "<inspector-cli-path>" node build/index.js stdio --method tools/call --tool-name add --tool-arg a=1 b=2 --protocol-era modern
   ```
4. Lanjutkan dengan [pelajaran first-server](./03-GettingStarted/01-first-server/README.md) dan [perjalanan belajar](#your-learning-journey). Untuk menggunakan bahasa lain, pilih [contoh kalkulator](#basic-mcp-calculator-samples), seperti [kalkulator Python](./03-GettingStarted/samples/python/README.md).

## Versi MCP

Kurikulum ini menargetkan [spesifikasi MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28). MCP menggunakan versi protokol berbasis tanggal; lihat [pembuatan versi spesifikasi](https://modelcontextprotocol.io/specification/versioning) dan [Yang berubah di MCP](./01-CoreConcepts/mcp-2026-07-28.md) untuk detailnya.

Versi `2026-07-28` menghapus `initialize` jabat tangan dan `Mcp-Session-Id` sesi protokol. Anda tidak perlu membuka sesi sebelum memanggil alat: setiap permintaan menyertakan versi protokol dan kemampuan klien, dan klien dapat terlebih dahulu memanggil `server/discover` untuk mengetahui dukungan server. Aplikasi tetap dapat menyimpan statusnya sendiri; MCP hanya tidak mewajibkan protokol untuk membawanya. Pelajaran yang sengaja mempertahankan perilaku lama menandainya sebagai warisan.

## Status terkini

Per 4 Desember 2026, pelajaran dan contoh pihak pertama dalam modul 00-12 menargetkan MCP `2026-07-28`. Server, host, dan penyedia eksternal yang disebutkan dalam pelajaran mungkin mendukung revisi lain.

- **Pemeriksaan otomatis:** Alur kerja [validasi contoh](https://github.com/microsoft/mcp-for-beginners/actions/runs/48531343374) ([definisi](../../.github/workflows/samples-ci.yml)) lulus dengan 60 pekerjaan pada `main` di commit `7977ad14`; satu pekerjaan kondisional dilewati. Ini mencakup Rust, Java, JavaScript dan TypeScript, .NET, serta Python. Beberapa pekerjaan merupakan rangkaian pengujian bersama yang mencakup beberapa contoh. Perubahan berikutnya divalidasi dalam pull request masing-masing.
- **Hal yang tidak dibuktikan oleh pemeriksaan:** Pemeriksaan menjalankan build dan pengujian secara luring. Pemeriksaan tidak menjalankan setiap cuplikan kode dalam pelajaran dan tidak menguji penyedia model atau cloud langsung, alur masuk, maupun alat grafis. Periksa prasyarat setiap pelajaran untuk mengetahui langkah yang memerlukan akun atau sumber daya Anda sendiri.
- **Detail dan riwayat:** Log perubahan [mencantumkan perubahan kurikulum berdasarkan tanggal. Laporan](./changelog.md) remediasi [mencatat cakupan verifikasi dan kekurangan yang tersisa, sedangkan](./REMEDIATION_REPORT.md) laporan audit [merupakan tolok ukur historis pada 2 Desember.](./AUDIT_REPORT.md) Terjemahan
- **Hanya berkas berbahasa Inggris yang diperbarui secara manual. Salinan terjemahan dibuat secara otomatis dan mungkin tertinggal dari perubahan terbaru pada versi bahasa Inggris.:** Perjalanan belajar Anda

## Ikuti tahapan ini secara berurutan, atau gunakan tabel kurikulum untuk memilih topik.

Pahami

1. **Mulailah dengan:** pengantar [dan](./00-Introduction/README.md) konsep inti [Bangun](./01-CoreConcepts/README.md).
2. **Buat:** server pertama [klien](./03-GettingStarted/01-first-server/README.md), [, dan](./03-GettingStarted/02-client/README.md)klien LLM [. Selanjutnya, pelajari](./03-GettingStarted/03-llm-client/README.md)VS Code [stdio](./03-GettingStarted/04-vscode/README.md), [HTTP yang Dapat Dialirkan](./03-GettingStarted/05-stdio-server/README.md), [, dan](./03-GettingStarted/06-http-streaming/README.md)Inspector [. Opsional, coba](./03-GettingStarted/13-mcp-inspector/README.md)Foundry Toolkit [dan](./03-GettingStarted/07-aitk/README.md) host MCP lainnya [Amankan](./03-GettingStarted/12-mcp-hosts/README.md).
3. **Pelajari:** keamanan [autentikasi sederhana](./02-Security/README.md), [OAuth](./03-GettingStarted/11-simple-auth/README.md), [, dan](./05-AdvancedTopics/mcp-oauth2-demo/README.md)Microsoft Entra ID [Terapkan](./05-AdvancedTopics/mcp-security-entra/README.md).
4. **Jelajahi:** pengujian [penerapan](./03-GettingStarted/08-testing/README.md), [implementasi praktis](./03-GettingStarted/09-deployment/README.md), [praktik terbaik](./04-PracticalImplementation/README.md), [, dan](./08-BestPractices/README.md)studi kasus [Lanjutkan lebih jauh](./09-CaseStudy/README.md).
5. **Pilih dari:** topik lanjutan [kontribusi komunitas](./05-AdvancedTopics/README.md), [pelajaran adopsi awal](./06-CommunityContributions/README.md), [lokakarya](./07-LessonsfromEarlyAdoption/README.md), [lab basis data](./10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/README.md), [, dan](./11-MCPServerHandsOnLabs/README.md)peralatan [. Opsional, jelajahi](./12-tooling/README.md)penggunaan server tingkat lanjut [elisitasi MRTR](./03-GettingStarted/10-advanced/README.md), [, dan](./05-AdvancedTopics/mcp-protocol-features/README.md)MCP Apps [Kurikulum lengkap](./03-GettingStarted/15-mcp-apps/README.md).

## Durasi adalah perkiraan perencanaan, bukan hasil pengukuran, dan tidak mencakup penyiapan, pengunduhan, serta penyediaan cloud. Indeks digunakan untuk navigasi, bukan sebagai pelajaran tambahan yang memerlukan waktu.

Pemula **tidak memerlukan pengalaman MCP;** menengah **mengasumsikan Anda dapat membangun alat lokal;** lanjutan **mengasumsikan Anda dapat mengamankan dan mengujinya. Setiap pelajaran yang ditautkan mencantumkan prasyaratnya sendiri.** Modul

| Topik | Deskripsi | Tautan | Tingkat | Perkiraan waktu | Pengantar MCP |
|--------|-------|-------------|------|-------|----------------|
| 00 | Ikhtisar Protokol Konteks Model dan signifikansinya dalam alur kerja AI | Baca selengkapnya | [Pemula](./00-Introduction/README.md) | 20–40 menit | Glosarium MCP |
| 0.1 | Definisi sederhana tentang host, klien, server, penemuan, otorisasi, dan istilah inti lainnya | Glosarium | [Pemula](./00-Introduction/glossary.md) | Referensi | Penjelasan Konsep Inti |
| 01 | Pembahasan mendalam tentang konsep inti MCP | Baca selengkapnya | [Pemula](./01-CoreConcepts/README.md) | 20–40 menit | Yang Berubah di MCP |
| 1.1 | Protokol tanpa status, kerangka kerja Extensions, dan fitur yang dihapus dalam spesifikasi terkini (2026-07-28) | Panduan | [Pemula](./01-CoreConcepts/mcp-2026-07-28.md) | 20–40 menit | Keamanan di MCP |
| 02 | Ancaman keamanan dan praktik terbaik; daftar periksa perusahaan bersifat opsional | Baca selengkapnya | [Pemula](./02-Security/README.md) | 20–40 menit | Otorisasi CIMD dan DCR |
| 2.1 | Bandingkan pendaftaran CIMD yang diutamakan dengan fallback DCR yang sudah usang menggunakan server MCP yang dilindungi | Contoh | [Lanjutan](./02-Security/samples/cimd-dcr-auth/README.md) | 60–120 menit | Memulai dengan MCP |
| 03 | Penyiapan lingkungan, server dasar | klien, integrasi/Baca selengkapnya | [Pemula](./03-GettingStarted/README.md) | Navigasi | Server Pertama |
| 3.1 | Buat server MCP pertama Anda | Panduan | [Pemula](./03-GettingStarted/01-first-server/README.md) | 45–90 menit | Klien Pertama |
| 3.2 | Kembangkan klien MCP dasar | Panduan | [Pemula](./03-GettingStarted/02-client/README.md) | 45–90 menit | Klien dengan LLM |
| 3.3 | Integrasikan model bahasa besar | Panduan | [Pemula](./03-GettingStarted/03-llm-client/README.md) | 45–90 menit | Integrasi VS Code |
| 3.4 | Gunakan server MCP di VS Code | Panduan | [Pemula](./03-GettingStarted/04-vscode/README.md) | 45–90 menit | Server stdio |
| 3.5 | Buat server menggunakan transport stdio | Panduan | [Pemula](./03-GettingStarted/05-stdio-server/README.md) | 45–90 menit | Streaming HTTP |
| 3.6 | Implementasikan streaming HTTP di MCP | Panduan | [Pemula](./03-GettingStarted/06-http-streaming/README.md) | 45–90 menit | Microsoft Foundry Toolkit |
| 3.7 | Gunakan Microsoft Foundry Toolkit dengan MCP | Panduan | [Pemula](./03-GettingStarted/07-aitk/README.md) | 45–90 menit | Pengujian |
| 3.8 | Uji implementasi server MCP Anda | Panduan | [Menengah](./03-GettingStarted/08-testing/README.md) | 45–90 menit | Penerapan |
| 3.9 | Terapkan server MCP ke lingkungan produksi | Panduan | [Menengah](./03-GettingStarted/09-deployment/README.md) | 60–120 menit | Penggunaan server tingkat lanjut |
| 3.10 | Gunakan server tingkat lanjut untuk memanfaatkan fitur lanjutan dan meningkatkan arsitektur | Panduan | [Lanjutan](./03-GettingStarted/10-advanced/README.md) | 60–120 menit | Autentikasi sederhana |
| 3.11 | Bab yang menunjukkan autentikasi sejak awal dan RBAC | Panduan | [Menengah](./03-GettingStarted/11-simple-auth/README.md) | 60–120 menit | Host MCP |
| 3.12 | Konfigurasikan Claude Desktop, Cursor, Cline, dan host MCP lainnya | Panduan | [Pemula](./03-GettingStarted/12-mcp-hosts/README.md) | 45–90 menit | MCP Inspector |
| 3.13 | Debug dan uji server MCP dengan alat Inspector | Panduan | [Pemula](./03-GettingStarted/13-mcp-inspector/README.md) | 30–45 menit | Tanyakan kepada pengguna atau model |
| 3.14 | dipindahkan (Dipertahankan untuk penanda halaman lama: tanyakan kepada pengguna di 3.18, tanyakan kepada model di 5.6 atau 3.3) | Ke mana selanjutnya | [Referensi](./03-GettingStarted/14-sampling/README.md) | 5 menit | MCP Apps |
| 3.15 | Bangun MCP Apps | Panduan | [Lanjutan](./03-GettingStarted/15-mcp-apps/README.md) | 60–120 menit | Apa itu Foundry Toolbox? |
| 3.16 | Opsional – memerlukan cloud | **Cantumkan alat dalam Microsoft Foundry toolbox menggunakan MCP Inspector dan Python; memerlukan Azure.** sumber daya berbayar (Panduan) | [Menengah](./03-GettingStarted/16-foundry-toolbox/README.md) | 30–45 menit | 30–45 menit |
| 3.17 | Permintaan tanpa status dan handle eksplisit | Penemuan, metadata, keranjang yang terikat pada pemanggil, dan dua replika di balik perutean round-robin; Python, TypeScript, C#, serta port Java dan Rust untuk pertukaran inti | [Panduan](./03-GettingStarted/17-stateless-core/README.md) | Menengah | 45–60 menit |
| 3.18 | Input pengguna multi-perjalanan | Elicitasi, persetujuan eksplisit, status kelanjutan terlindungi, dan percobaan ulang yang aman; mode URL meminta input di browser tanpa mengekspos kredensial; Python, TypeScript, C#, serta klien paritas mode URL Java | [Panduan](./03-GettingStarted/18-multi-round-trip/README.md) | Menengah | 45–60 menit |
| 3.19 | Langganan dan peristiwa perubahan | Pantau perubahan, akui, filter, berlangganan ulang setelah aliran terputus, dan deduplikasi percobaan ulang dengan kunci operasi; Python | [Panduan](./03-GettingStarted/19-subscriptions/README.md) | Menengah | 30–45 menit |
| 3.20 | Migrasikan peer November | Periksa peer lama dan baru, lakukan fallback hanya jika diizinkan dan jangan pernah melakukannya saat terjadi kesalahan otorisasi, lalu buktikan revisi mana yang berjalan dengan jejak wire; lab Python dengan kartu migrasi untuk Python, TypeScript, C#, Java, dan Rust | [Panduan](./03-GettingStarted/20-migrate-legacy-peer/README.md) | Lanjutan | 60–75 menit |
| 04 | Implementasi Praktis | SDK, debugging, pengujian, templat prompt yang dapat digunakan kembali | [Baca selengkapnya](./04-PracticalImplementation/README.md) | Menengah | 60–120 menit |
| 4.1 | Paginasi | Tangani kumpulan hasil berukuran besar dengan paginasi berbasis kursor | [Panduan](./04-PracticalImplementation/pagination/README.md) | Menengah | 45–90 menit |
| 4.2 | Caching | Cache katalog tanpa membagikan data penyewa: `ttlMs`, `cacheScope`, cache privat untuk setiap konteks otorisasi, dan invalidasi saat terjadi perubahan | [Panduan](./04-PracticalImplementation/caching/README.md) | Menengah | 30–45 menit |
| 05 | Topik Lanjutan MCP | AI multimodal, penskalaan, penggunaan di perusahaan | [Baca selengkapnya](./05-AdvancedTopics/README.md) | Lanjutan | Navigasi |
| 5.1 | Integrasi Azure | Integrasi MCP dengan Azure | [Panduan](./05-AdvancedTopics/mcp-integration/README.md) | Lanjutan | 60–120 menit |
| 5.2 | Multimodalitas | Bekerja dengan berbagai modalitas | [Panduan](./05-AdvancedTopics/mcp-multi-modality/README.md) | Lanjutan | 60–120 menit |
| 5.3 | Demo OAuth2 | Implementasikan autentikasi OAuth2 | [Panduan](./05-AdvancedTopics/mcp-oauth2-demo/README.md) | Menengah | 60–120 menit |
| 5.4 | Konteks eksplisit | Gunakan argumen, URI resource, dan handle yang diterbitkan server; Roots lama tidak lagi digunakan di MCP `2026-07-28` | [Panduan](./05-AdvancedTopics/mcp-root-contexts/README.md) | Lanjutan | 60–120 menit |
| 5.5 | Perutean | Strategi perutean MCP | [Panduan](./05-AdvancedTopics/mcp-routing/README.md) | Lanjutan | 60–120 menit |
| 5.6 | Panggil model secara langsung | Lakukan generasi langsung dengan penyedia model, dengan batas biaya dan persetujuan terpisah; Sampling lama tidak lagi digunakan di MCP `2026-07-28` | [Panduan](./05-AdvancedTopics/mcp-sampling/README.md) | Lanjutan | 60–120 menit |
| 5.7 | Penskalaan | Skalakan implementasi MCP | [Panduan](./05-AdvancedTopics/mcp-scaling/README.md) | Lanjutan | 60–120 menit |
| 5.8 | Keamanan | Pertimbangan keamanan tingkat lanjut | [Panduan](./05-AdvancedTopics/mcp-security/README.md) | Lanjutan | 60–120 menit |
| 5.9 | Pencarian Web | Implementasikan kemampuan pencarian web | [Panduan](./05-AdvancedTopics/web-search-mcp/README.md) | Lanjutan | 60–120 menit |
| 5.10 | Streaming Real-Time | Bangun fungsionalitas streaming real-time | [Panduan](./05-AdvancedTopics/mcp-realtimestreaming/README.md) | Lanjutan | 60–120 menit |
| 5.11 | Pencarian Real-Time | Implementasikan pencarian real-time | [Panduan](./05-AdvancedTopics/mcp-realtimesearch/README.md) | Lanjutan | 60–120 menit |
| 5.12 | Autentikasi Entra ID | Autentikasi dengan Microsoft Entra ID | [Panduan](./05-AdvancedTopics/mcp-security-entra/README.md) | Menengah | 60–120 menit |
| 5.13 | Integrasi Foundry | Integrasikan dengan Microsoft Foundry | [Panduan](./05-AdvancedTopics/mcp-foundry-agent-integration/README.md) | Lanjutan | 60–120 menit |
| 5.14 | Rekayasa Konteks | Teknik untuk rekayasa konteks yang efektif | [Panduan](./05-AdvancedTopics/mcp-contextengineering/README.md) | Lanjutan | 60–120 menit |
| 5.15 | Transport Kustom MCP | Implementasi Transport Kustom | [Panduan](./05-AdvancedTopics/mcp-transport/README.md) | Lanjutan | 60–120 menit |
| 5.16 | Fitur Protokol | Notifikasi progres, pembatalan, templat resource | [Panduan](./05-AdvancedTopics/mcp-protocol-features/README.md) | Lanjutan | 60–120 menit |
| 5.17 | Penalaran Multi-Agen Adversarial | Dua agen memperdebatkan sisi yang berlawanan menggunakan alat MCP bersama, lalu dievaluasi oleh agen juri | [Panduan](./05-AdvancedTopics/mcp-adversarial-agents/README.md) | Lanjutan | 60–120 menit |
| 5.18 | Agen Terhosting dengan Foundry Toolbox | **Opsional – memerlukan cloud.** Agen terhosting Python atau .NET yang menggunakan Foundry toolbox, dengan pemeriksaan persetujuan di sisi pemanggil, penguncian versi, dan pencarian alat; memerlukan Azure (resource berbayar) | [Panduan](./05-AdvancedTopics/mcp-foundry-toolbox/README.md) | Lanjutan | 60–90 menit |
| 5.19 | Ekstensi Beta | **Pilihan.** Bandingkan Skills, Server Cards, dan Events berdasarkan tahap siklus hidup; jalankan fixture Events lokal dalam mode polling | [Panduan](./05-AdvancedTopics/mcp-beta-extensions/README.md) | Lanjutan | 45–60 menit |
| 5.20 | Ekstensi Tasks | Kembalikan task, bukan janji: ikut serta, lakukan polling, berikan input, batalkan, dan lanjutkan setelah restart (Ekstensi beta); Python, C# | [Panduan](./05-AdvancedTopics/mcp-tasks/README.md) | Lanjutan | 60–75 menit |
| 5.21 | Kebijakan Gateway | Otorisasi permintaan yang benar-benar diteruskan oleh gateway: periksa perutean dan `Mcp-Param-*` header terhadap body, lakukan otorisasi berdasarkan token, tingkatkan cakupan, teruskan konteks trace W3C, dan coba ulang penulisan yang hilang dengan aman; Python, TypeScript; kebijakan APIM opsional | [Panduan](./05-AdvancedTopics/mcp-gateway-policy/README.md) | Lanjutan | 75–90 menit |
| 5.22 | Autentikasi Perusahaan (pilihan) | Siapa yang menerbitkan token ini, dan untuk siapa? Bandingkan delegasi pengguna, kredensial klien (M2M) dan pertukaran Enterprise-Managed Authorization ID-JAG berdasarkan penerbit dan audiens, hanya dengan penerbit lokal; Python, TypeScript | [Panduan](./05-AdvancedTopics/mcp-enterprise-auth/README.md) | Lanjutan | 60–90 menit |
| 06 | Kontribusi Komunitas | Cara berkontribusi pada ekosistem MCP | [Panduan](./06-CommunityContributions/README.md) | Menengah | 20–40 menit |
| 6.1 | Discovery tidak sama dengan kepercayaan | Validasi daftar di registry, kunci definisi alat, dan pisahkan discovery dari izin | [Panduan](./06-CommunityContributions/discover-vs-trust/README.md) | Menengah | 45–60 menit |
| 07 | Wawasan dari Adopsi Awal | Kisah implementasi di dunia nyata | [Panduan](./07-LessonsfromEarlyAdoption/README.md) | Menengah | 20–40 menit |
| 7.1 | Server MCP Microsoft | Jelajahi contoh server MCP Microsoft | [Panduan](./07-LessonsfromEarlyAdoption/microsoft-mcp-servers.md) | Menengah | 20–40 menit |
| 08 | Praktik Terbaik untuk MCP | Performa, toleransi kesalahan, ketahanan | [Panduan](./08-BestPractices/README.md) | Menengah | 20–40 menit |
| 8.1 | Sidecar keandalan | Jelajahi pola keandalan | [Panduan](./08-BestPractices/reliability-sidecars/README.md) | Menengah | 60–120 menit |
| 8.2 | Desain alat | Rancang alat yang dapat dipilih model dan dipercaya klien: hasil terstruktur, batasan skema, definisi yang dikunci | [Panduan](./08-BestPractices/tool-design/README.md) | Menengah | 60–90 menit |
| 09 | Studi Kasus MCP | Contoh implementasi praktis | [Panduan](./09-CaseStudy/README.md) | Menengah | 20–40 menit |
| 9.1 | Studi kasus MCP untuk dokumentasi | Jelajahi skenario server dokumentasi | [Panduan](./09-CaseStudy/docs-mcp/README.md) | Menengah | 45–90 menit |
| 10 | Lokakarya Praktik Langsung | Membangun Server MCP dengan Microsoft Foundry Toolkit | [Lokakarya](./10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/README.md) | Menengah | Navigasi |
| 10.1 | Model dan agen | Jelajahi model dan agen | [Lab 1](./10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab1/README.md) | Menengah | 45–90 menit |
| 10.2 | Agen browser | Hubungkan agen browser | [Lab 2](./10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab2/README.md) | Menengah | 45–90 menit |
| 10.3 | Server cuaca | Bangun server cuaca | [Lab 3](./10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab3/README.md) | Menengah | 45–90 menit |
| 10.4 | Alur kerja pengembangan | Otomatiskan alur kerja Git dan editor | [Lab 4](./10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab4/README.md) | Menengah | 45–90 menit |
| 11 | Integrasi Database Server MCP | Jalur pembelajaran praktik langsung yang komprehensif dengan 13 lab untuk integrasi PostgreSQL | [Lab](./11-MCPServerHandsOnLabs/README.md) | Lanjutan | Navigasi |
| 11.1 | Pendahuluan | Gambaran umum MCP dengan integrasi database dan kasus penggunaan analitik ritel | [Lab 00](./11-MCPServerHandsOnLabs/00-Introduction/README.md) | Lanjutan | 45–90 menit per lab |
| 11.2 | Arsitektur Inti | Memahami arsitektur server MCP, lapisan database, dan pola keamanan | [Lab 01](./11-MCPServerHandsOnLabs/01-Architecture/README.md) | Lanjutan | 45–90 menit per lab |
| 11.3 | Keamanan & Multi-Tenansi | Keamanan Tingkat Baris, autentikasi, dan akses data multi-penyewa | [Lab 02](./11-MCPServerHandsOnLabs/02-Security/README.md) | Lanjutan | 45–90 menit per lab |
| 11.4 | Penyiapan Lingkungan | Menyiapkan lingkungan pengembangan, Docker, dan resource Azure | [Lab 03](./11-MCPServerHandsOnLabs/03-Setup/README.md) | Lanjutan | 45–90 menit per lab |
| 11.5 | Desain Database | Penyiapan PostgreSQL, desain skema ritel, dan data contoh | [Lab 04](./11-MCPServerHandsOnLabs/04-Database/README.md) | Lanjutan | 45–90 menit per lab |
| 11.6 | Implementasi Server MCP | Membangun server dengan integrasi database | [Lab 05](./11-MCPServerHandsOnLabs/05-MCP-Server/README.md) | Lanjutan | 45–90 menit per lab |
| 11.7 | Pengembangan Alat | Membuat alat kueri database dan introspeksi skema | [Lab 06](./11-MCPServerHandsOnLabs/06-Tools/README.md) | Lanjutan | 45–90 menit per lab |
| 11.8 | Pencarian Semantik | Mengimplementasikan embedding vektor dengan Azure OpenAI dan pgvector | [Lab 07](./11-MCPServerHandsOnLabs/07-Semantic-Search/README.md) | Lanjutan | 45–90 menit per lab |
| 11.9 | Pengujian & Debugging | Strategi pengujian, alat debugging, dan pendekatan validasi | [Lab 08](./11-MCPServerHandsOnLabs/08-Testing/README.md) | Lanjutan | 45–90 menit per lab |
| 11.10 | Integrasi VS Code | Mengonfigurasi integrasi MCP VS Code dan penggunaan AI Chat | [Lab 09](./11-MCPServerHandsOnLabs/09-VS-Code/README.md) | Lanjutan | 45–90 menit per lab |
| 11.11 | Strategi Deployment | Deployment Docker, Azure Container Apps, dan pertimbangan penskalaan | [Lab 10](./11-MCPServerHandsOnLabs/10-Deployment/README.md) | Lanjutan | 45–90 menit per lab |
| 11.11a | Dua replika nyata | **Pilihan.** Jalankan panggilan yang sama pada dua proses replika dengan penyimpanan bersama, mulai ulang salah satunya, coba ulang dengan aman, dan korelasikan trace; templat Azure opsional dengan batas anggaran | [Panduan](./11-MCPServerHandsOnLabs/10-Deployment/two-replicas/README.md) | Lanjutan | 45–60 menit |
| 11.12 | Pemantauan | Application Insights, pencatatan log, pemantauan performa | [Lab 11](./11-MCPServerHandsOnLabs/11-Monitoring/README.md) | Lanjutan | 45–90 menit per lab |
| 11.13 | Praktik Terbaik | Pengoptimalan performa, penguatan keamanan, dan kiat produksi | [Lab 12](./11-MCPServerHandsOnLabs/12-Best-Practices/README.md) | Lanjutan | 45–90 menit per lab |
| 12 | Peralatan | Hubungkan server MCP ke aplikasi host | [Panduan](./12-tooling/README.md) | Menengah | 20–40 menit |
| 12.1 | Aplikasi Copilot | Gunakan server MCP di aplikasi Copilot | [Panduan](./12-tooling/01-copilot-app/README.md) | Menengah | 45–90 menit |

## Proyek kode contoh

Pilih contoh kalkulator untuk memulai, lalu jelajahi implementasi praktis.

### Contoh dasar kalkulator MCP

| Bahasa | Deskripsi | Tautan |
|----------|-------------|------|
| C# | Contoh Server MCP | [Lihat Kode](./03-GettingStarted/samples/csharp/README.md) |
| Java | Kalkulator MCP | [Lihat Kode](./03-GettingStarted/samples/java/calculator/README.md) |
| JavaScript | Demo MCP | [Lihat Kode](./03-GettingStarted/samples/javascript/README.md) |
| Python | Server MCP | [Lihat Kode](./03-GettingStarted/samples/python/README.md) |
| TypeScript | Contoh MCP | [Lihat Kode](./03-GettingStarted/samples/typescript/README.md) |
| Rust | Contoh MCP | [Lihat Kode](./03-GettingStarted/samples/rust/README.md) |

### Implementasi MCP tingkat lanjut

| Bahasa | Deskripsi | Tautan |
|----------|-------------|------|
| C# | Contoh Tingkat Lanjut | [Lihat Kode](./04-PracticalImplementation/samples/csharp/README.md) |
| Java dengan Spring | Contoh Aplikasi Container | [Lihat Kode](./04-PracticalImplementation/samples/java/containerapp/README.md) |
| JavaScript | Contoh Tingkat Lanjut | [Lihat Kode](./04-PracticalImplementation/samples/javascript/README.md) |
| Python | Implementasi Kompleks | [Lihat Kode](./04-PracticalImplementation/samples/python/README.md) |
| TypeScript | Contoh Container | [Lihat Kode](./04-PracticalImplementation/samples/typescript/README.md) |

## Latar belakang penting

MCP adalah protokol: sekumpulan aturan bersama untuk bertukar informasi. Sebuah MCP **host** adalah aplikasi yang mengelola interaksi dengan model dan membuat MCP **klien** untuk setiap MCP **server** yang dihubungkannya. Setiap klien berkomunikasi hanya dengan satu server. Server menyediakan kemampuan seperti alat, sumber daya, dan prompt. Model itu sendiri bukan klien MCP.

## Bantuan dan sumber daya

- Gunakan [panduan belajar](./study_guide.md) untuk melihat peta visual dan jalur pembelajaran yang disarankan, [glosarium](./00-Introduction/glossary.md) untuk istilah yang belum dikenal, dan [catatan perubahan](./changelog.md) untuk pembaruan kurikulum.
- Bergabunglah dengan [Discord Microsoft Foundry](https://discord.gg/nTYy5BXMWG) untuk berdiskusi tentang MCP, atau kunjungi [Forum Pengembang Microsoft Foundry](https://aka.ms/foundry/forum) untuk memberikan masukan produk dan melaporkan kesalahan.
- Jelajahi [dokumentasi MCP](https://modelcontextprotocol.io/) dan [komunitas MCP](https://modelcontextprotocol.io/community/communication).

### Dukungan multibahasa

#### Terjemahan dikelola dengan [Co-op Translator](https://github.com/Azure/co-op-translator)

<!-- CO-OP TRANSLATOR LANGUAGES TABLE START -->
[Arab](../ar/README.md) | [Bengali](../bn/README.md) | [Bulgaria](../bg/README.md) | [Burma (Myanmar)](../my/README.md) | [Tionghoa (Sederhana)](../zh-CN/README.md) | [Tionghoa (Tradisional, Hong Kong)](../zh-HK/README.md) | [Tionghoa (Tradisional, Makau)](../zh-MO/README.md) | [Tionghoa (Tradisional, Taiwan)](../zh-TW/README.md) | [Kroasia](../hr/README.md) | [Ceko](../cs/README.md) | [Denmark](../da/README.md) | [Belanda](../nl/README.md) | [Estonia](../et/README.md) | [Finlandia](../fi/README.md) | [Prancis](../fr/README.md) | [Jerman](../de/README.md) | [Yunani](../el/README.md) | [Ibrani](../he/README.md) | [Hindi](../hi/README.md) | [Hungaria](../hu/README.md) | [Indonesia](./README.md) | [Italia](../it/README.md) | [Jepang](../ja/README.md) | [Kannada](../kn/README.md) | [Khmer](../km/README.md) | [Korea](../ko/README.md) | [Lituania](../lt/README.md) | [Melayu](../ms/README.md) | [Malayalam](../ml/README.md) | [Marathi](../mr/README.md) | [Nepal](../ne/README.md) | [Pidgin Nigeria](../pcm/README.md) | [Norwegia](../no/README.md) | [Persia (Farsi)](../fa/README.md) | [Polandia](../pl/README.md) | [Portugis (Brasil)](../pt-BR/README.md) | [Portugis (Portugal)](../pt-PT/README.md) | [Punjabi (Gurmukhi)](../pa/README.md) | [Rumania](../ro/README.md) | [Rusia](../ru/README.md) | [Serbia (Sirilik)](../sr/README.md) | [Slovakia](../sk/README.md) | [Slovenia](../sl/README.md) | [Spanyol](../es/README.md) | [Swahili](../sw/README.md) | [Swedia](../sv/README.md) | [Tagalog (Filipino)](../tl/README.md) | [Tamil](../ta/README.md) | [Telugu](../te/README.md) | [Thai](../th/README.md) | [Turki](../tr/README.md) | [Ukraina](../uk/README.md) | [Urdu](../ur/README.md) | [Vietnam](../vi/README.md)

> **Lebih memilih untuk mengkloning secara lokal?**
>
> Repositori ini menyertakan terjemahan dalam lebih dari 50 bahasa, sehingga ukuran unduhannya menjadi jauh lebih besar. Untuk mengkloning tanpa terjemahan, gunakan sparse checkout:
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
> Dengan demikian, Anda mendapatkan semua yang diperlukan untuk menyelesaikan kursus dengan proses pengunduhan yang jauh lebih cepat.
<!-- CO-OP TRANSLATOR LANGUAGES TABLE END -->

## 🤝 Berkontribusi pada Komunitas Pembelajaran

Kurikulum ini menjadi lebih baik berkat kontribusi dari para pelajar seperti Anda! Baik Anda memperbaiki kesalahan ketik, menyarankan penjelasan yang lebih jelas, atau menambahkan contoh baru, kontribusi Anda membantu pemula lain meraih keberhasilan.

Terima kasih kepada Microsoft Valued Professional [Shivam Goyal](https://www.linkedin.com/in/shivam2003/) atas kontribusinya berupa contoh kode.

Proses kontribusi dirancang agar ramah dan mendukung. Sebagian besar kontribusi memerlukan Contributor License Agreement (CLA), tetapi alat otomatis akan memandu Anda menjalani prosesnya dengan lancar.

## 📜 Pembelajaran Sumber Terbuka

Seluruh kurikulum ini tersedia di bawah lisensi MIT [LISENSI](../../LICENSE), artinya Anda dapat menggunakannya, memodifikasinya, dan membagikannya secara bebas. Hal ini mendukung misi kami untuk membuat pengetahuan MCP dapat diakses oleh para pengembang di mana pun.
## 🤝 Pedoman Kontribusi

Proyek ini menerima kontribusi dan saran. Sebagian besar kontribusi mengharuskan Anda menyetujui
Contributor License Agreement (CLA) yang menyatakan bahwa Anda berhak memberikan, dan benar-benar memberikan, kepada kami
hak untuk menggunakan kontribusi Anda. Untuk detailnya, kunjungi <https://cla.opensource.microsoft.com>.

Saat mengirimkan pull request, bot CLA akan secara otomatis menentukan apakah Anda perlu memberikan
CLA dan menandai PR dengan sesuai (misalnya, pemeriksaan status, komentar). Cukup ikuti petunjuk
yang diberikan oleh bot. Anda hanya perlu melakukannya sekali untuk semua repositori yang menggunakan CLA kami.

Proyek ini telah mengadopsi [Kode Etik Sumber Terbuka Microsoft](https://opensource.microsoft.com/codeofconduct/).
Untuk informasi lebih lanjut, lihat [Tanya Jawab Kode Etik](https://opensource.microsoft.com/codeofconduct/faq/) atau
hubungi [opencode@microsoft.com](mailto:opencode@microsoft.com) jika ada pertanyaan atau komentar tambahan.

---

*Siap memulai perjalanan MCP Anda? Mulailah dengan [Modul 00 - Pengenalan MCP](./00-Introduction/README.md) dan ambil langkah pertama Anda dalam dunia pengembangan Model Context Protocol!*



## 🎒 Kursus Lainnya
Tim kami membuat kursus-kursus lainnya! Lihat:

<!-- CO-OP TRANSLATOR OTHER COURSES START -->
### LangChain
[![LangChain4j untuk Pemula](https://img.shields.io/badge/LangChain4j%20for%20Beginners-22C55E?style=for-the-badge&&labelColor=E5E7EB&color=0553D6)](https://aka.ms/langchain4j-for-beginners)
[![LangChain.js untuk Pemula](https://img.shields.io/badge/LangChain.js%20for%20Beginners-22C55E?style=for-the-badge&labelColor=E5E7EB&color=0553D6)](https://aka.ms/langchainjs-for-beginners?WT.mc_id=m365-94501-dwahlin)
[![LangChain untuk Pemula](https://img.shields.io/badge/LangChain%20for%20Beginners-22C55E?style=for-the-badge&labelColor=E5E7EB&color=0553D6)](https://github.com/microsoft/langchain-for-beginners?WT.mc_id=m365-94501-dwahlin)
---

### Azure / Edge / MCP / Agen
[![AZD untuk Pemula](https://img.shields.io/badge/AZD%20for%20Beginners-0078D4?style=for-the-badge&labelColor=E5E7EB&color=0078D4)](https://github.com/microsoft/AZD-for-beginners?WT.mc_id=academic-105485-koreyst)
[![Edge AI untuk Pemula](https://img.shields.io/badge/Edge%20AI%20for%20Beginners-00B8E4?style=for-the-badge&labelColor=E5E7EB&color=00B8E4)](https://github.com/microsoft/edgeai-for-beginners?WT.mc_id=academic-105485-koreyst)
[![MCP untuk Pemula](https://img.shields.io/badge/MCP%20for%20Beginners-009688?style=for-the-badge&labelColor=E5E7EB&color=009688)](https://github.com/microsoft/mcp-for-beginners?WT.mc_id=academic-105485-koreyst)
[![Agen AI untuk Pemula](https://img.shields.io/badge/AI%20Agents%20for%20Beginners-00C49A?style=for-the-badge&labelColor=E5E7EB&color=00C49A)](https://github.com/microsoft/ai-agents-for-beginners?WT.mc_id=academic-105485-koreyst)

---
 
### Seri AI Generatif
[![AI Generatif untuk Pemula](https://img.shields.io/badge/Generative%20AI%20for%20Beginners-8B5CF6?style=for-the-badge&labelColor=E5E7EB&color=8B5CF6)](https://github.com/microsoft/generative-ai-for-beginners?WT.mc_id=academic-105485-koreyst)
[![AI Generatif (.NET)](https://img.shields.io/badge/Generative%20AI%20(.NET)-9333EA?style=for-the-badge&labelColor=E5E7EB&color=9333EA)](https://github.com/microsoft/Generative-AI-for-beginners-dotnet?WT.mc_id=academic-105485-koreyst)
[![AI Generatif (Java)](https://img.shields.io/badge/Generative%20AI%20(Java)-C084FC?style=for-the-badge&labelColor=E5E7EB&color=C084FC)](https://github.com/microsoft/generative-ai-for-beginners-java?WT.mc_id=academic-105485-koreyst)
[![AI Generatif (JavaScript)](https://img.shields.io/badge/Generative%20AI%20(JavaScript)-E879F9?style=for-the-badge&labelColor=E5E7EB&color=E879F9)](https://github.com/microsoft/generative-ai-with-javascript?WT.mc_id=academic-105485-koreyst)

---
 
### Pembelajaran Inti
[![ML untuk Pemula](https://img.shields.io/badge/ML%20for%20Beginners-22C55E?style=for-the-badge&labelColor=E5E7EB&color=22C55E)](https://aka.ms/ml-beginners?WT.mc_id=academic-105485-koreyst)
[![Ilmu Data untuk Pemula](https://img.shields.io/badge/Data%20Science%20for%20Beginners-84CC16?style=for-the-badge&labelColor=E5E7EB&color=84CC16)](https://aka.ms/datascience-beginners?WT.mc_id=academic-105485-koreyst)
[![AI untuk Pemula](https://img.shields.io/badge/AI%20for%20Beginners-A3E635?style=for-the-badge&labelColor=E5E7EB&color=A3E635)](https://aka.ms/ai-beginners?WT.mc_id=academic-105485-koreyst)
[![Keamanan Siber untuk Pemula](https://img.shields.io/badge/Cybersecurity%20for%20Beginners-F97316?style=for-the-badge&labelColor=E5E7EB&color=F97316)](https://github.com/microsoft/Security-101?WT.mc_id=academic-96948-sayoung)
[![Pengembangan Web untuk Pemula](https://img.shields.io/badge/Web%20Dev%20for%20Beginners-EC4899?style=for-the-badge&labelColor=E5E7EB&color=EC4899)](https://aka.ms/webdev-beginners?WT.mc_id=academic-105485-koreyst)
[![IoT untuk Pemula](https://img.shields.io/badge/IoT%20for%20Beginners-14B8A6?style=for-the-badge&labelColor=E5E7EB&color=14B8A6)](https://aka.ms/iot-beginners?WT.mc_id=academic-105485-koreyst)
[![Pengembangan XR untuk Pemula](https://img.shields.io/badge/XR%20Development%20for%20Beginners-38BDF8?style=for-the-badge&labelColor=E5E7EB&color=38BDF8)](https://github.com/microsoft/xr-development-for-beginners?WT.mc_id=academic-105485-koreyst)

---
 
### Seri Copilot
[![Copilot untuk Pemrograman Berpasangan dengan AI](https://img.shields.io/badge/Copilot%20for%20AI%20Paired%20Programming-FACC15?style=for-the-badge&labelColor=E5E7EB&color=FACC15)](https://aka.ms/GitHubCopilotAI?WT.mc_id=academic-105485-koreyst)
[![Copilot untuk C#/.NET](https://img.shields.io/badge/Copilot%20for%20C%23/.NET-FBBF24?style=for-the-badge&labelColor=E5E7EB&color=FBBF24)](https://github.com/microsoft/mastering-github-copilot-for-dotnet-csharp-developers?WT.mc_id=academic-105485-koreyst)
[![Petualangan Copilot](https://img.shields.io/badge/Copilot%20Adventure-FDE68A?style=for-the-badge&labelColor=E5E7EB&color=FDE68A)](https://github.com/microsoft/CopilotAdventures?WT.mc_id=academic-105485-koreyst)
<!-- CO-OP TRANSLATOR OTHER COURSES END -->

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan layanan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Meskipun kami berupaya untuk mencapai akurasi, harap diketahui bahwa terjemahan otomatis mungkin mengandung kesalahan atau ketidakakuratan. Dokumen asli dalam bahasa aslinya harus dianggap sebagai sumber yang sah. Untuk informasi penting, disarankan menggunakan terjemahan profesional oleh manusia. Kami tidak bertanggung jawab atas kesalahpahaman atau penafsiran yang keliru yang timbul dari penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->