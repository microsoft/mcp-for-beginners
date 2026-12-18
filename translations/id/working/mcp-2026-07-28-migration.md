# Inventaris migrasi MCP 2026-07-28

Pelajaran ini menargetkan [Spesifikasi MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Tanggal inventaris:** 2026-12-04.
**Baseline:** `752147d06c4577ba597d187625e29159ffa7b783`.
**Status:** inventaris dengan migrasi lapisan 1, penghapusan lapisan 2, dan hasil sampel lapisan 3;
bukan sertifikat penyelesaian seluruh repositori.
Lapisan 1 (migrasi) hasil dicatat dalam
[Hasil lapisan 1](#layer-1-outcomes-migration-pr). Penghapusan aktual dicatat
dalam [buku catatan penghapusan](#removal-ledger) dan
[Hasil lapisan 2](#layer-2-outcomes-removal-pr). Contoh baru yang dapat dijalankan dan
kesenjangan yang tersisa dicatat dalam [Hasil lapisan 3](#layer-3-outcomes-feature-pr).

## Cakupan dan metode

Sebelum file repositori apa pun diedit, semua 13.887 jalur yang dilacak telah didata.
File teks, termasuk setiap terjemahan yang dilacak, ditelusuri untuk pola
versi, siklus hidup, Roots, Sampling, Logging, transport, Tasks, dan progres
yang diminta. Manifes dependensi didata secara terpisah dari hasil pencarian kata kunci.
Inventaris menemukan 77 manifes, 160 entri README sampel pelajaran/berbahasa Inggris atau modul
Markdown, 156 file berbahasa Inggris yang cocok dengan istilah protokol lama atau baru, dan
2.896 file terjemahan yang cocok dalam 55 direktori bahasa.
Ini adalah jumlah file, bukan jumlah sampel yang rusak.

Pencarian mencakup `2025-11-25`, `protocolVersion`, `MCP-Protocol-Version`,
`initialize`, `notifications/initialized`, `Mcp-Session-Id`, penyimpanan sesi,
perutean lekat, `roots/list`, `list_roots`, `listRoots`, callback roots/perubahan
notifikasi, `sampling/createMessage`, `create_message`, `createMessage`,
`sampling_callback`, `logging/setLevel`, `set_logging_level`,
`ctx.log/debug/info/warning/error`, `send_log_message`, `notifications/message`,
`ping`, `send_ping`, langganan resource, `Last-Event-ID`, `tasks/result`,
`tasks/list`, `-32002`, dan progres dari klien ke server.
Kumpulan ekstensi juga mencakup notebook, skrip, manifes, dan file lock.

Sebagian besar sampel telah dipindahkan pada perubahan sebelumnya. Kata yang cocok bukan
bukti perilaku wire lama. Misalnya, pengujian negatif memastikan bahwa sebuah
header yang telah dihapus tidak ada; pelajaran Apps memiliki tool biasa bernama `ping`; dan Java
menggunakan `initialize` untuk generator kunci. Tidak satu pun merupakan keep-alive protokol.

## Sumber otoritatif dan perbedaan dari permintaan

Baca sebelum mengklasifikasikan sampel:

- [Catatan perubahan final](https://modelcontextprotocol.io/specification/2026-07-28/changelog)
- [Registry fitur yang tidak digunakan lagi](https://modelcontextprotocol.io/specification/2026-07-28/deprecated)
- [Blog kandidat rilis](https://blog.modelcontextprotocol.io/posts/2026-07-28-release-candidate/)
- [Penghentian penggunaan Python SDK](https://py.sdk.modelcontextprotocol.io/deprecated/)
- [Pelajaran migrasi yang ada](../01-CoreConcepts/mcp-2026-07-28.md)
- [Aturan versi final](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning)
- [Aturan MRTR final](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/mrtr)
- [Ekstensi Tasks](https://modelcontextprotocol.io/extensions/tasks)

| Kelompok fitur yang diminta | Status terverifikasi dan konsekuensi implementasi |
| --- | --- |
| Handshake, header sesi protokol, keep-alive protokol | Dihapus dari core modern; pertahankan pengujian negatif dan dokumentasi kompatibilitas yang disengaja, bukan penggunaan aktif yang direkomendasikan. |
| Kapabilitas Roots, Sampling, Logging | Tidak digunakan lagi, bukan dihapus; penghapusan paling awal yang memenuhi syarat adalah revisi pada atau setelah 2027-07-28. Jangan perkenalkan fitur ini dalam contoh baru. |
| Pengganti Sampling | Registry normatif merekomendasikan API provider langsung. MRTR mengubah pengiriman payload Sampling yang masih tidak digunakan lagi; MRTR tidak menjadikan Sampling sebagai fitur aktif yang tidak lagi ditandai usang. Utamakan contoh provider langsung yang sudah ada. |
| Elicitation | Gunakan MRTR. Nilai final `inputRequests` berisi `method` dan `params`; jangan salin bentuk usang dari `type`/`schema` blog RC. |
| Pengganti Roots | Gunakan argumen tool eksplisit, URI resource, atau konfigurasi server. Permintaan Roots tertanam adalah dukungan kompatibilitas, bukan desain baru yang diutamakan. |
| Metadata permintaan | Versi protokol dan kapabilitas klien wajib ada; identitas klien dianjurkan, bukan diwajibkan. Sertakan identitas dalam contoh ini. Identitas bukan autentikasi. |
| Penemuan dan perutean HTTP | Terapkan penemuan; samakan metode dan versi protokol pada header HTTP. `Mcp-Name` berlaku untuk operasi bernama, bukan tanpa pandang bulu pada setiap RPC. |
| Hasil dan petunjuk cache | Hasil core biasa menggunakan `complete`; MRTR menggunakan `input_required`. Hasil penemuan/list/dan read yang telah selesai dan dapat di-cache memerlukan `ttlMs` dan `cacheScope`; tidak semua hasil dapat di-cache. |
| Tasks | Ekstensi ini memperkenalkan `resultType: "task"`. Pertahankan ini alih-alih memaksa setiap respons menjadi `complete`get/update/cancel; operasi hasil list yang dihapus/bukan penggantinya. |
| Notifikasi dan streaming | Gunakan langganan perubahan melalui respons POST yang diaktifkan secara eksplisit. Progres berjalan dari server ke klien dan terkait dengan permintaan. Tidak ada GET mandiri atau pemutaran ulang peristiwa/untuk melanjutkan kembali. |
| Log | Utamakan logging bahasa pemrograman ke stderr dan OpenTelemetry. Logging protokol per permintaan tetap merupakan perilaku kompatibilitas yang tidak digunakan lagi, bukan contoh observabilitas baru. |
| Otorisasi dan skema | Validasi issuer yang tersedia sebelum penukaran kode; ikat kredensial ke issuer; utamakan CIMD/daripada praregistrasi DCR. Gunakan dukungan JSON Schema 2020-12 yang sesungguhnya, termasuk referensi lokal dan validasi berbatas. |
| Audit hasil nol secara literal | Tidak kompatibel dengan terjemahan yang dipertahankan, laporan migrasi historis yang diwajibkan/sorotan, pengujian negatif, dan payload kompatibilitas tertanam yang valid. Laporkan kecocokan mentah dan klasifikasikan setiap pengecualian; jangan hapus pengujian yang berguna atau menulis ulang riwayat demi menciptakan hasil nol. |

Pernyataan registry fitur yang tidak digunakan lagi bahwa tidak ada fitur yang dihapus *berdasarkan
kebijakan siklus hidup* tidak meniadakan penghapusan yang merusak kompatibilitas dalam catatan perubahan.
Spesifikasi final, bukan blog kandidat rilis historis, yang menjadi acuan.

## Dukungan SDK

Catatan rilis diperiksa, bukan menyimpulkan dukungan protokol dari versi
mayor. Batas minimum dukungan dan target/yang dipatok dan diuji repositori merupakan hal terpisah.
Pertahankan target saat ini yang diwajibkan oleh [AGENTS.md](../AGENTS.md), alih-alih
menurunkan versi sampel yang sudah dimigrasikan ke rilis pertama yang mendukungnya.
Tidak ada sampel yang berstatus LEGACY hanya karena compiler lokal atau mirror paket tidak tersedia.

| SDK | Dukungan stabil pertama yang dibuktikan oleh catatan rilis | Target repositori saat ini | Catatan |
| --- | --- | --- | --- |
| Python | [2.0.0](https://github.com/modelcontextprotocol/python-sdk/releases/tag/v2.0.0) | 2.3.0 | Gunakan `MCPServer` dan `Client`modern; periksa lalu lintas penemuan yang sebenarnya. |
| TypeScript/SDK modular JavaScript | [core 2.0.0](https://github.com/modelcontextprotocol/typescript-sdk/releases/tag/%40modelcontextprotocol%2Fcore%402.0.0) dan paket modular yang sesuai | 2.4.0; adapter Node 2.1.2 | Monolitik lama/adapter lama bukan targetnya. Paket memiliki versi adapter masing-masing. |
| C# | [2.0.0](https://github.com/modelcontextprotocol/csharp-sdk/releases/tag/v2.0.0) | 2.4.0, net10.0 | Verifikasi penemuan/dan negosiasi per permintaan, bukan hanya referensi paket. |
| Java | [2.2.0](https://github.com/modelcontextprotocol/java-sdk/releases/tag/v2.2.0) | 2.2.0 | Gunakan `io.modelcontextprotocol.modern`. Catatan rilis secara eksplisit menyatakan bahwa ekstensi klien modern belum didukung. |
| Spring AI | [rilis pendukung 2.1.0 yang terverifikasi](https://github.com/spring-projects/spring-ai/releases/tag/v2.1.0) | 2.1.0 | Eksplisit `MODERN` tersedia dalam konfigurasi server. Rilis pendukung paling awal belum diverifikasi secara independen. |
| Rust | [rmcp 3.0.0](https://github.com/modelcontextprotocol/rust-sdk/releases/tag/rmcp-v3.0.0) | 3.12.1 | `serve()` saja masih memilih siklus hidup lama; gunakan siklus hidup penemuan eksplisit. |
| Inspector | [2.17.0 stabil saat ini](https://github.com/modelcontextprotocol/inspector/releases/tag/2.17.0) | 2.17.0 | Rilis ini mencakup perbaikan keamanan. Jangan gunakan default mirror yang lebih lama sebagai pengganti. |

## Inventaris sampel dan keputusan

Jalur dengan kurung kurawal mencantumkan folder-folder sejawat, bukan proyek tambahan yang belum diperiksa.
`ok` berarti tidak ditemukan penggunaan terlarang yang aktif dalam inventaris statis; eksekusi
tetap **BELUM TERVERIFIKASI** sampai dicatat di bawah. Versi SDK yang mendukung bukan
klaim bahwa setiap ekstensi opsional telah diimplementasikan. Manifes pengujian bersama mewarisi
SDK sampel pemiliknya; contoh yang hanya menggunakan SDK cloud bukanlah SDK server MCP.

| file/folder | pelajaran | bahasa/SDK | fitur yang digunakan | status (dihapus/tidak digunakan lagi/ok) | apakah SDK mendukung 2026-07-28? (Y/N + versi) | keputusan (MIGRATE / REMOVE / LEGACY / KEEP) |
| --- | --- | --- | --- | --- | --- | --- |
| `02-Security/samples/cimd-dcr-auth` | Keamanan | SDK modular TypeScript | HTTP modern, CIMD, pemeriksaan issuer, kompatibilitas DCR eksplisit | ok | Y, 2.4.0 | KEEP |
| `03-GettingStarted/01-first-server/solution/{dotnet,java,python,rust,typescript}` | Server pertama | C#, Spring AI, Python, Rust, TypeScript | Penemuan, tools, stdio/HTTP, metadata | ok | Y, 2.4.0 / 2.1.0 dengan Java 2.2.0 / 2.3.0 / 3.12.1 / 2.4.0 | KEEP |
| `03-GettingStarted/02-client/solution/{dotnet,java,python,rust,server,typescript}` | Klien | C#, Java, Python, Rust, TypeScript | Penemuan modern dan pemanggilan kalkulator | ok | Y, 2.4.0 / 2.2.0 / 2.3.0 / 3.12.1 / 2.4.0 | KEEP |
| `03-GettingStarted/02-client/client_example_{csharp.cs,java.java,python.py,typescript.ts}` | Daftar klien | C#, Java, Python, TypeScript | Contoh klien modern yang dicakup oleh rangkaian pengujian | ok | Y, rangkaian pengujian pemilik menetapkan versi | KEEP |
| `03-GettingStarted/02-client/client_example_rust.rs` | Daftar klien yatim | Rust | Lama `serve()` dan jalur kalkulator sejawat yang tidak ada | dihapus | Y, rmcp 3.12.1 mendukung penggantinya | REMOVE: selesai di lapisan 2; duplikat solusi Rust yang dapat dijalankan |
| `03-GettingStarted/03-llm-client/solution/{dotnet,java,python,rust,typescript}` | Klien model | C#, Java, Python, Rust, TypeScript | Integrasi provider langsung dan pengiriman tool | ok | Y, manifes pemilik menggunakan target saat ini | KEEP |
| `03-GettingStarted/04-vscode/solution` | VS Code | Konfigurasi host | Luncurkan kalkulator lokal | ok | Y, server modern yang dirujuk; dukungan host terpisah | KEEP |
| `03-GettingStarted/05-stdio-server/solution/{dotnet,python}` | Stdio | C#, Python | Transport lokal modern | ok | Y, 2.4.0 / 2.3.0 | KEEP |
| `03-GettingStarted/05-stdio-server/solution/typescript` | Stdio | TypeScript | Server modular saat ini, tetapi deskripsi paket sudah usang | ok | Y, 2.4.0 | MIGRATE: perbaiki label spesifikasi dan verifikasi file yang dapat dieksekusi. **Selesai di lapisan 1:** `package.json` deskripsi kini menyebut 2026-07-28; build, wire stdio mentah, dan Inspector 2.17.0 telah diverifikasi (lihat hasil) |
| `03-GettingStarted/06-http-streaming/solution/{dotnet,python}` | HTTP Streamable | C#, Python | Progres per permintaan dan pemanggilan stateless | ok | Y, 2.4.0 / 2.3.0 | KEEP |
| `03-GettingStarted/06-http-streaming/solution/java/{calculator-client,calculator-server}` | HTTP Streamable | Java/Spring AI | Klien modern, server MODERN, progres | ok | Y, 2.2.0 / Spring AI 2.1.0 | KEEP |
| `03-GettingStarted/06-http-streaming/solution/rust/{calculator-httpclient,calculator-httpserver}` | HTTP Streamable | Rust | Penemuan eksplisit, HTTP stateless | ok | Y, 3.12.1 | KEEP |
| `03-GettingStarted/07-aitk/solution` | Tugas toolkit | Daftar Python | Tool akar kuadrat kalkulator | ok | Y, solusi Python 2.3.0 yang dirujuk | KEEP |
| `03-GettingStarted/10-advanced/code/{python,typescript}` | Server lanjutan | Python/TypeScript | Skema dan handler tool tingkat rendah | ok | Y, 2.3.0 / 2.4.0 | KEEP |
| `03-GettingStarted/11-simple-auth/code/basic/{python,typescript}` | Autentikasi bearer lokal | Python/TypeScript | Endpoint modern yang dilindungi | ok | Y, 2.3.0 / 2.4.0 | KEEP |
| `03-GettingStarted/11-simple-auth/code/jwt-lab/{python,typescript}` | Praktikum JWT | Pustaka JWT, tanpa SDK MCP | Latihan verifikasi token | ok | Y melalui sampel autentikasi modern pendamping; tanpa dependensi MCP mandiri | KEEP |
| `03-GettingStarted/11-simple-auth/solution/{python,typescript}` | Autentikasi dengan cakupan | Python/TypeScript | Token akses JWT dan tool modern | ok | Y, 2.3.0 / 2.4.0 | KEEP |
| `03-GettingStarted/14-sampling/code/python` | Permintaan model yang dimiliki klien | Python | MRTR menyematkan Sampling yang tidak digunakan lagi, callback provider, perbandingan LLM langsung | tidak digunakan lagi | Y, 2.3.0; bukan pengecualian SDK yang tidak didukung | REMOVE: selesai di lapisan 2; pengganti provider langsung dan elicitation ditautkan |
| `03-GettingStarted/14-sampling/solution/python` | Penugasan deskripsi produk | Python | Payload Sampling usang yang sama melalui MRTR | usang | Y, 2.3.0 | HAPUS: diselesaikan di lapisan 2; poin pembelajaran berguna dipertahankan dalam catatan pengganti |
| `03-GettingStarted/15-mcp-apps/{assignment/typescript/my-app,code/typescript/my-app,ext-apps/examples/basic-host}` | MCP Apps | TypeScript; ext-apps | Sumber daya UI, host berpasir, pemanggilan alat aplikasi | ok | Y, core 2.4.0; ext-apps 2.0.4 | PERTAHANKAN; bedakan nama alat aplikasi dari RPC core yang dihapus |
| `03-GettingStarted/15-mcp-apps/code/typescript` | Peluncur Apps | Wrapper npm | Luncurkan proyek turunan | ok | Y melalui manifes turunan | PERTAHANKAN |
| `03-GettingStarted/16-foundry-toolbox/python` | Foundry Toolbox | Python/SDK penyedia | Penemuan Toolbox terhadap layanan eksternal | ok | Y, MCP 2.3.0; layanan aktif belum diverifikasi | PERTAHANKAN |
| `03-GettingStarted/samples/{csharp,java/calculator,javascript,python,rust,typescript}` | Kalkulator | Keenam bahasa utama | Alat, penemuan, transport modern | ok | Y, pin target saat ini | PERTAHANKAN |
| `03-GettingStarted/tests/{dotnet,javascript,python}` | Pemeriksaan bersama | C#, Node, Python | Perilaku modern positif dan asersi metode yang dihapus negatif | ok | Y, pin sampel pemilik | MIGRASIKAN hanya pengujian yang terikat pada sampel/yang dihapus; pertahankan asersi negatif |
| `04-PracticalImplementation/samples/csharp/{src/AppHost,src/Calculator,src/ServiceDefaults,tests}` | Penerapan praktis | C#/Aspire | HTTP modern dan default layanan | ok | Y, MCP 2.4.0; proyek infrastruktur tidak memiliki dependensi MCP | PERTAHANKAN |
| `04-PracticalImplementation/samples/java/containerapp` | Keamanan konten | Java/LangChain4j | Pemanggilan alat modern dan penyedia keamanan eksternal | ok | Y, klien modern dikonfigurasi; penyedia memerlukan kredensial | PERTAHANKAN |
| `04-PracticalImplementation/samples/{javascript,typescript,python}` | Server praktis | JavaScript, TypeScript, Python | Alat modern/sumber daya/prompt | ok | Y, 2.4.0 / 2.3.0 | PERTAHANKAN |
| `04-PracticalImplementation/pagination` | Paginasi | Python | Pencantuman terbatas dan kursor | ok | Y, rangkaian Python bersama 2.3.0 | PERTAHANKAN |
| `05-AdvancedTopics/samples` dan requirements root | Rangkaian lanjutan bersama | Python | Handle eksplisit, elisitasi MRTR, progres, penyedia langsung, transport antrean | ok | Y, 2.3.0 | PERTAHANKAN; perluas cakupan bahasa secara terpisah |
| `05-AdvancedTopics/mcp-root-contexts` | Konteks eksplisit | Rangkaian Python bersama | Argumen eksplisit/sumber daya dan handle yang diizinkan, bukan kapabilitas Roots | ok | Y, 2.3.0 | PERTAHANKAN: sudah menjadi pengganti yang berguna |
| `05-AdvancedTopics/mcp-sampling` | Pembuatan melalui penyedia langsung | Rangkaian Python bersama | Responses API penyedia, bukan Sampling protokol | ok | Y, 2.3.0 | PERTAHANKAN: pengganti yang direkomendasikan registri |
| `05-AdvancedTopics/mcp-oauth2-demo` | OAuth | Java/Spring AI | Server modern yang dilindungi | ok | Y, 2.2.0 / 2.1.0 | PERTAHANKAN |
| `05-AdvancedTopics/web-search-mcp` | Pencarian web | Rangkaian Python bersama | Alat pencarian dan pemanggilan penyedia langsung | ok | Y, 2.3.0 | PERTAHANKAN |
| `05-AdvancedTopics/mcp-foundry-agent-integration` | Integrasi agen | Python/notebook | Jembatan MCP lokal dan batas cloud | ok | Y, pin 2.3.0 bersama; layanan aktif belum diverifikasi | PERTAHANKAN |
| `05-AdvancedTopics/mcp-foundry-toolbox/{python,dotnet/Caller,dotnet/HostedAgent,dotnet/tests}` | Agen terhosting | Penyedia/SDK agen | Persetujuan toolbox eksternal dan pencarian alat | ok | Tidak ada SDK server MCP langsung; protokol eksternal belum diverifikasi | PERTAHANKAN, catatan batasan versi layanan harus tetap dicantumkan |
| `06-CommunityContributions/samples/python` | Kontribusi CSV | Python | Alat modern dan masukan CSV terbatas | ok | Y, 2.3.0 | PERTAHANKAN |
| `07-LessonsfromEarlyAdoption/samples/python` | Skenario adopsi awal | Python | Alat modern dan pengujian terisolasi penyedia | ok | Y, 2.3.0 | PERTAHANKAN |
| `08-BestPractices/samples/python` | Praktik terbaik | Python | Validasi alat, perilaku terbatas, metadata modern | ok | Y, 2.3.0 | PERTAHANKAN |
| `08-BestPractices/reliability-sidecars/python` | Sidecar keandalan | Python, tanpa dependensi MCP | Percobaan ulang dan idempotensi tingkat aplikasi | ok | Tanpa SDK wire; dapat digunakan bersama server modern | PERTAHANKAN |
| `09-CaseStudy/docs-mcp/solution/python` | Pengambilan dokumentasi | Python | Alat dokumentasi modern dan rencana belajar | ok | Y, 2.3.0 | PERTAHANKAN |
| `09-CaseStudy/docs-mcp/solution/scenario3` | Dokumentasi editor | Konfigurasi host | Server eksternal di VS Code | ok | Host eksternal/perilaku server belum diverifikasi | PERTAHANKAN |
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/{lab2/code,lab3/code/weather_mcp,lab4/code/github_mcp_server}` dan pyproject root | Lab alur kerja | Python | Browser/cuaca/Alat GitHub, penemuan, persetujuan eksplisit | ok | Y, 2.3.0 | PERTAHANKAN |
| `11-MCPServerHandsOnLabs/solution` dan requirements-test | Basis data/Lab RAG | Python | Alat modern, MRTR, pemanggilan pencatatan protokol yang usang | usang | Y, 2.3.0 | MIGRASIKAN emisi log ke stderr dan perbarui pemeriksaan yang bergantung padanya/dokumen. **Diselesaikan di lapisan 1:** `sales_summary` mencatat ke stderr melalui `logging`; pengujian wire, lima README lab, dan `VALIDATION.md` diperbarui (lihat hasil) |
| `00-Introduction`, `01-CoreConcepts`, `02-Security`, `03-GettingStarted`, `04-PracticalImplementation`, `05-AdvancedTopics`, `06-CommunityContributions`, `07-LessonsfromEarlyAdoption`, `08-BestPractices`, `09-CaseStudy`, `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit`, `11-MCPServerHandsOnLabs`, `12-tooling` Prosa pelajaran berbahasa Inggris | Kurikulum | Dokumentasi dan cuplikan sebaris | Penjelasan saat ini beserta referensi historis/deprekasi | ok | Terapkan tabel SDK pemilik pada cuplikan | MIGRASIKAN rekomendasi yang tersisa/hanya navigasi; pertahankan peringatan yang akurat |
| `01-CoreConcepts/mcp-2026-07-28.md` | Apa yang berubah | Perbandingan historis | Contoh wire sebelum/dan sesudah yang disengaja | ok | Bukan sampel lawas yang dapat dieksekusi | PERTAHANKAN; jangan pernah hapus |
| `AUDIT_REPORT.md`, `REMEDIATION_REPORT.md`, `changelog.md` | Bukti historis | Dokumentasi | Revisi terdahulu dan batasan yang tercatat | ok | Bukan sampel yang dapat dijalankan | PERTAHANKAN riwayat; tambahkan hasil terkini |
| `translations/**`, `translated_images/**` | Kurikulum yang dihasilkan | Salinan yang dihasilkan | Referensi protokol lama, termasuk pelajaran bahasa Inggris yang sudah dihapus | usang/referensi yang dihapus | Jangan menyimpulkan dukungan SDK dari prosa terjemahan | JANGAN UBAH; buat ulang dari sumber bahasa Inggris yang terdampak |

Tidak ada sampel LEGACY dengan SDK yang dipastikan tidak didukung dalam inventaris awal ini.
Jangan menambahkan banner legacy yang keliru pada SDK berkemampuan modern hanya karena eksekusi gagal
di mesin ini. Dukungan fitur yang tidak tersedia dicatat dalam tabel kesenjangan.

## Daftar penghapusan

Lapisan 2 menghapus berkas berikut dari dasar lapisan 1. Jalur di bawah ini adalah
catatan historis, bukan tautan ke berkas yang sudah tidak ada. Pelajaran
apa-yang-berubah yang dilindungi dan terjemahan yang dihasilkan tidak berubah.

| Area yang benar-benar dihapus atau dipertahankan | Alasan | Penggantinya |
| --- | --- | --- |
| HAPUS `03-GettingStarted/02-client/client_example_rust.rs` | Siklus hidup lawas; menduplikasi klien Rust modern yang dapat dijalankan dan tidak memiliki entri pengujian manifes mandiri/; merujuk ke server saudara yang tidak ada | [Solusi Rust modern](../03-GettingStarted/02-client/solution/rust/README.md); pelajaran klien mempertahankan tautan itu dan menambahkan catatan pengganti |
| HAPUS `03-GettingStarted/14-sampling/code/python/{.env.example,README.md,client.py,provider.py,requirements.txt,server.py,server_direct_llm.py}` | Transport MRTR bersifat modern, tetapi Sampling tetap deprecated; perbandingan penyedia langsung menduplikasi pengajaran pembuatan yang sudah ada | [Klien model penyedia langsung](../03-GettingStarted/03-llm-client/README.md), [pembuatan langsung](../05-AdvancedTopics/mcp-sampling/README.md), dan [elisitasi MRTR](../05-AdvancedTopics/mcp-protocol-features/README.md) |
| HAPUS `03-GettingStarted/14-sampling/solution/README.md` dan `solution/python/{.env.example,README.md,client.py,requirements.txt,server.py}` | Penugasan produk mengulang kapabilitas usang yang sama dan bergantung pada helper penyedia yang dihapus | [Catatan pengganti pelajaran](../03-GettingStarted/14-sampling/README.md); tanpa penugasan duplikat atau tautan sampel mendatang yang rusak |
| HAPUS bagian tutorial dan cuplikan dari `03-GettingStarted/14-sampling/README.md` | Teks lama keliru menyajikan MRTR seolah-olah menjadikan Sampling fitur terkini | Catatan pengganti singkat pada rute yang sama, dengan penyedia langsung/elisitasi terkini dan tautan changelog deprekasi normatif/changelog |
| HAPUS `03-GettingStarted/tests/python/test_sampling.py`; ganti hanya pemeriksaan perlindungan yang tidak bergantung pada kapabilitas | Katalog khusus sampel/pemeriksaan penyedia tidak lagi memiliki sampel pemilik; menghapus perlindungan lanjutan yang tidak terkait akan mengurangi cakupan pengujian | [Perlengkapan pengujian elisitasi saja](../../../03-GettingStarted/tests/python/mrtr_fixture.py), [regresi MRTR](../../../03-GettingStarted/tests/python/test_mrtr.py), dan pengujian [penyedia langsung yang sudah ada](../../../03-GettingStarted/tests/python/test_llm.py); `test_auth.py` mempertahankan pengikatan subjek terautentikasi |
| Folder pelajaran Roots/dan Sampling yang berdiri sendiri di Module 05 | Bukan kandidat penghapusan: konten sudah mengajarkan konteks eksplisit/API langsung | Pertahankan pengganti terkini dan perjelas catatan deprekasi |
| Alat aplikasi Apps bernama `ping` | Bukan RPC core yang dihapus; nama biasa `tools/call` ditentukan oleh aplikasi | Pertahankan fungsionalitas Apps; perjelas atau ganti nama hanya jika perlu untuk menghindari kebingungan |

Sebanyak 15 berkas dihapus: daftar Rust, 13 berkas kode pelajaran 14/dan dokumentasi
serta berkas pengujian Sampling. Rute pelajaran tetap menjadi catatan singkat.
Tidak ada versi SDK yang berubah; menghapus dua manifes usang bukanlah peningkatan versi.

Perbaikan navigasi masuk mencakup root `README.md`, `study_guide.md`,
`03-GettingStarted/README.md`, pelajaran klien dan server lanjutan, Apps
navigasi, dokumentasi pengujian Python bersama, dan entri `changelog.md`
saat ini. Penyebutan jalur audit changelog/tetap sebagai riwayat, bukan tautan atau petunjuk
aktif. `.github/samples.json` tidak lagi mendaftarkan sampel yang dihapus
pemeriksaan cuplikan dokumentasi tidak lagi mengharapkan fence Python
dalam catatan pengganti, dan regresi pemilihan CI menolak root yang sudah dihentikan.

Integritas kelanjutan, kedaluwarsa, pengikatan/pemanggil, dan pemutaran ulang identik
tetap tercakup melalui elisitasi SDK nyata. Perlengkapan pengujian saja bukan
sampel kesenjangan baru, sistem persetujuan produksi, atau pengganti lapisan 3.

## Peta kurikulum

Bahasa mengacu pada sumber yang dapat dijalankan atau cuplikan yang didemonstrasikan, bukan terjemahan.
Module 03 biasanya mendukung Python, TypeScript, C#, Java, dan Rust; kalkulator JavaScript
juga merupakan contoh utama. Module 05 sebagian besar menggunakan Python ditambah Java
OAuth dan agen Python/C# terhosting. Tidak dicantumkannya bahasa di bawah bukan berarti SDK gagal.

| Modul/pelajaran | Konsep | Bahasa atau format |
| --- | --- | --- |
| 00 Pengantar; glosarium | Host, klien, server, terminologi | Konseptual |
| 01 Konsep inti; apa yang berubah | Alat/sumber daya/prompt, metadata, penemuan, perbedaan historis | Python, JavaScript, C#, cuplikan Java; diagram migrasi |
| 02 Keamanan; kontrol keamanan; halaman praktik terbaik dan referensi cepat | Batas otorisasi, injeksi prompt, kepercayaan, cakupan | Konsep, sampel CIMD TypeScript |
| 02 Azure Content Safety dan panduan implementasi | Batas keamanan penyedia | Konsep yang terhubung ke sampel praktis |
| 03.01 Server pertama | Alat dan transport | Python, TypeScript, C#, Java, Rust |
| 03.02 Klien | Penemuan, pencantuman alat/pemanggilan | Python, TypeScript, C#, Java, Rust |
| 03.03 Klien LLM | Integrasi penyedia langsung yang dikelola klien | Python, TypeScript, C#, Java, Rust |
| 03.04 VS Code | Konfigurasi host | JSON dan tautan server yang dapat dijalankan |
| 03.05 Stdio | Transport proses lokal, disiplin stderr | Python, TypeScript, C# |
| 03.06 HTTP streaming | HTTP tanpa status, progres dengan cakupan permintaan | Python, C#, Java, Rust |
| 03.07 Toolkit | Eksperimen host/model | Penugasan Python dan panduan host |
| 03.08 Pengujian | Asersi wire dan mock penyedia | Rangkaian pengujian Python, Node, C bersama#, Java, Rust |
| 03.09 Penerapan | Penerapan tanpa status dan otorisasi | Konseptual |
| 03.10 Lanjutan | Alat tingkat rendah dan validasi | Python, TypeScript |
| 03.11 Autentikasi sederhana | Bearer/token akses JWT, cakupan | Python, TypeScript |
| 03.12 Host | Konfigurasi khusus host | JSON dan panduan |
| 03.13 Inspector | Penemuan alat, eksekusi, debugging | Perintah Inspector |
| 03.14 Catatan pengganti Sampling | Rujukan penyedia langsung dan elisitasi; tutorial deprecated dihapus pada lapisan 2 | Hanya referensi; tanpa demo Sampling yang dapat dijalankan |
| 03.15 Apps | Sumber daya UI, alat, host berpasir | TypeScript saja |
| 03.16 Foundry Toolbox | Alat toolbox eksternal | Python; memerlukan cloud |
| 03.17 Core tanpa status | Penemuan, metadata, handle eksplisit, listener round-robin, petunjuk cache privat | Python, TypeScript, C# |
| 03.18 Masukan bolak-balik | Elisitasi, keputusan pengguna, status terlindungi, ID percobaan ulang, batas pemutaran ulang | Python, TypeScript, C# |
| 03 Kalkulator | Implementasi alat, kesalahan, pemeriksaan wire modern | Python, TypeScript, JavaScript, C#, Java, Rust |
| 04 Implementasi praktis; paginasi | Alat/sumber daya/prompt, keamanan konten, penerapan, paginasi | Python, TypeScript, JavaScript, C#, Java; paginasi dalam Python |
| 05.01 Integrasi | Batas penyedia | Python bersama |
| 05.02 Multimodal | Gambar bertipe/audio/konten teks | Python bersama |
| 05.03 OAuth | MCP modern yang dilindungi OAuth | Java/Spring AI |
| 05.04 Konteks eksplisit | Argumen yang diizinkan, URI sumber daya, handle yang kedaluwarsa | Python bersama |
| 05.05 Perutean | Perutean aplikasi; panduan header | Python bersama; tanpa gateway header yang dapat dijalankan |
| 05.06 Pembuatan langsung | API penyedia langsung, anggaran, penanganan kegagalan | Python bersama |
| 05.07 Penskalaan | Replika dan status aplikasi | Konseptual; tidak ada contoh round-robin yang dapat dijalankan |
| 05.08 Keamanan | Otorisasi per operasi | Tautan dan panduan Python |
| 05.09 Pencarian web | Alat yang didukung penyedia | Python |
| 05.10 Streaming waktu nyata | Progres terbatas/pembatalan | Python bersama; tidak ada contoh langganan yang dapat dijalankan |
| 05.11 Pencarian waktu nyata | Kueri yang memahami konteks | Python bersama |
| 05.12 Entra | Identitas dan otorisasi | Panduan; batas cloud |
| 05.13 Integrasi agen Foundry | Jembatan MCP dan isolasi penyedia | Python/notebook |
| 05.14 Rekayasa konteks | Anggaran konteks dan pengambilan | Python bersama |
| 05.15 Transportasi kustom | Antrean dalam proses yang membawa pesan MCP sebenarnya | Python |
| 05.16 Fitur protokol | Penemuan, elisitasi MRTR, progres, petunjuk cache | Python bersama |
| 05.17 Agen adversarial | Alat bersama, peran penalaran yang berlawanan | Python bersama |
| 05.18 Agen yang di-host | Penemuan toolbox, persetujuan, pencarian alat | Python, C#; cloud diperlukan |
| 06 Komunitas | Desain kontribusi dan alat CSV dengan batasan | Python |
| 07 Adopsi awal; server Microsoft | Pertimbangan skenario dan batas layanan host/layanan | Skenario Python dan panduan konseptual |
| 08 Praktik terbaik; sidecar keandalan | Validasi, percobaan ulang, idempotensi, pembatalan | Python |
| 09 Indeks studi kasus | Pola produksi dan catatan kehati-hatian | Konseptual |
| 09 Azure DevOps/YouTube | Otomatisasi eksternal dan persetujuan penulisan | Konseptual/eksternal |
| 09 API Management | Gateway API-ke-alat | Eksternal/panduan cloud |
| 09 Docs MCP, skenario 1-3 | Pengambilan, rencana belajar, integrasi editor | Python dan konfigurasi host |
| 09 Publora | Penerbitan jarak jauh dan otorisasi | Panduan layanan eksternal |
| 09 Agen perjalanan | Orkestrasi agen | Panduan contoh eksternal |
| 10 Lab 1 | Model dan host | Konfigurasi toolkit |
| 10 Lab 2 | Alat browser dan klien model | Python |
| 10 Lab 3 | Server cuaca dan Inspector | Python |
| 10 Lab 4 | GitHub terotorisasi/Otomatisasi VS Code | Python |
| 11.00 Pendahuluan | Integrasi basis data | Solusi retail bersama Python |
| 11.01 Arsitektur | Repositori/batas penyedia | Solusi retail bersama Python |
| 11.02 Keamanan | Otorisasi toko dan multi-tenansi | Solusi retail bersama Python |
| 11.03 Penyiapan | Dependensi dan layanan lokal | Python, SQL, kontainer |
| 11.04 Basis data | Skema, keamanan baris, vektor | SQL |
| 11.05 Server MCP | Siklus hidup modern dan MRTR | Python |
| 11.06 Alat | Kueri retail berbatasan | Python |
| 11.07 Pencarian semantik | Batas embedding dan pengambilan | Python, PostgreSQL/pgvector |
| 11.08 Pengujian | Integrasi protokol dan basis data | Python |
| 11.09 VS Code | Konfigurasi host lokal | JSON |
| 11.10 Penerapan | Batas jarak jauh yang terlindungi | Panduan; contoh lokal menggunakan stdio |
| 11.11 Pemantauan | Log dan metrik aplikasi | Python; pencatatan log protokol perlu dimigrasikan |
| 11.12 Praktik terbaik | Otorisasi, penanganan kegagalan, operasi | Solusi bersama Python |
| 12 Peralatan; 12.01 Aplikasi Copilot | Penyiapan host dan persetujuan alat | Konfigurasi dan panduan |

## Analisis kesenjangan

P1 adalah server inti/ketepatan klien dan penggantian materi pengajaran yang dihapus.
P2 adalah ekstensi opsional, kedalaman operasional, dan kesetaraan tambahan antarbahasa.
P3 adalah materi pedagogi pelengkap. Jalur yang diusulkan bukan tautan sampai tersedia.
Penelusuran sumber di seluruh repositori tidak menemukan contoh yang dapat dijalankan secara eksplisit untuk `subscriptions/listen`,
`tasks/get`, `tasks/update`, `traceparent`, atau JSON Schema `2020-12` .
Dukungan implisit dari SDK tidak sama dengan pelajaran yang mempraktikkan fitur tersebut.

| konsep | sudah tercakup? (di mana) | kesenjangan | contoh yang diusulkan | modul target | bahasa | prioritas (P1/P2/P3) |
| --- | --- | --- | --- | --- | --- | --- |
| Permintaan tanpa status dan handle eksplisit | [03.17](../03-GettingStarted/17-stateless-core/README.md), ditambahkan di layer 3 | Tuntas untuk tiga bahasa; persistensi terdistribusi tetap di luar cakupan | Penyimpanan aplikasi bersama, handle keranjang eksplisit, dua listener, tanpa afinitas | 03 | Python, TypeScript, C# | P1 |
| Penemuan dan pemilihan versi | [03.17](../03-GettingStarted/17-stateless-core/README.md), ditambahkan di layer 3 | Tuntas untuk tiga bahasa; pin Python yang tepat diverifikasi di CI | Penemuan STDIO nyata, kesalahan versi pembukaan yang tidak didukung, pemulihan HTTP, klien SDK modern saja | 03 | Python, TypeScript, C# | P1 |
| Elisitasi MRTR | [03.18](../03-GettingStarted/18-multi-round-trip/README.md), ditambahkan di layer 3 | Tuntas untuk tiga bahasa; pin Python yang tepat diverifikasi di CI | Masukan pengguna non-sensitif, terima/tolak/batalkan, status terlindungi, gema persis dan ID baru | 03 | Python, TypeScript, C# | P1 |
| Pengganti Roots | [03.17](../03-GettingStarted/17-stateless-core/README.md), ditambahkan di layer 3 | Tuntas untuk tiga bahasa | Kunci dokumen yang diizinkan sebagai argumen biasa; tanpa jalur sembarang atau kapabilitas Roots | 03 | Python, TypeScript, C# | P1 |
| Pengganti Sampling | Klien penyedia langsung di 03.03; generasi di 05.06; [catatan pengganti](../03-GettingStarted/14-sampling/README.md) | Tuntas melalui penggunaan ulang dan tautan konteks masukan pengguna lintas bahasa yang baru/konteks | Tidak ada contoh payload Sampling duplikat; MRTR tidak membatalkan penghentian Sampling | 03 dan 05 | Klien Python, TypeScript, C yang sudah ada#, Java, Rust | P1 |
| Langganan perubahan | Prosa di pelajaran protokol/streaming | Tidak ada stream opt-in yang dapat dijalankan, pengakuan, penandaan notifikasi, pembersihan saat terputus | `mcp-subscriptions` | 05 | Python, TypeScript, C# setelah verifikasi sumber | P2 |
| Ekstensi Tasks | Prosa pelajaran konsep inti dan migrasi | Tidak ada siklus hidup tugas persisten yang dapat dijalankan:/dapatkan/perbarui/batalkan | `mcp-tasks` dengan negosiasi ekstensi eksplisit dan kesalahan terminal | 05 | Python, TypeScript, C# setelah verifikasi sumber; kesenjangan ekstensi klien modern Java 2.2 telah dikonfirmasi | P2 |
| MCP Apps | Server TypeScript yang dapat dijalankan/host di 03.15 | Python/C# kesetaraan dan matriks host | Perluas pelajaran yang sudah ada, bukan salinan TypeScript lainnya | 03.15 | Python, C# hanya jika API SDK ekstensi telah diverifikasi | P2 |
| Cakupan cache dan header perutean | [03.17](../03-GettingStarted/17-stateless-core/README.md) pemeriksaan gateway dan wire | Konsistensi header/petunjuk private zero-TTL tercakup; isolasi cache-hit masih ditunda | Tidak ada implementasi cache atau klaim penggunaan ulang cache yang telah diuji | 03/05 | Python, TypeScript, C# | P2 |
| OpenTelemetry dan stderr | Logger stderr dan prosa pemantauan | Tidak ada latihan propagasi trace-context; retail masih mengeluarkan log protokol yang sudah usang | `mcp-observability`, eksplisit `_meta` konteks serta penangkapan stderr | 05 | Python, TypeScript, C# setelah verifikasi sumber | P2 |
| Penguatan otorisasi | Contoh CIMD TypeScript dan pengujian issuer | Kesetaraan bahasa tambahan; layanan autentikasi eksternal tidak dapat diasumsikan telah diuji | Perluas pelajaran autentikasi yang ada, bukan menduplikasinya | 02 | Python, C# setelah dukungan SDK autentikasi diverifikasi | P2 |
| JSON Schema 2020-12 penuh | Skema biasa yang dihasilkan | Tidak ada demonstrasi terfokus untuk `$defs`/`$ref`/komposisi dan keluaran non-objek | `mcp-json-schema` dengan resolusi referensi lokal saja dan batas validasi | 05 | Python, TypeScript, C# setelah verifikasi sumber | P2 |
| Sebelum/setelah migrasi | Pelajaran terlindungi 01 tentang perubahan | Tidak ada perbandingan migrasi berdampingan yang dapat dijalankan | Tambahkan diff beranotasi ke pelajaran yang ada setelah contoh pengganti terbukti | 01 | Python terlebih dahulu; jangan hidupkan kembali rekomendasi lama | P3 |

## Rencana verifikasi dan bukti

**Inventarisasi selesai:** pemindaian penuh berkas terlacak, manifes SDK, peta topik bahasa Inggris,
perbandingan spesifikasi resmi, dan pemeriksaan dukungan catatan rilis.
**Bukti eksekusi layer 1:** dicatat di
[Hasil layer 1](#layer-1-outcomes-migration-pr). Sampel yang tidak diubah oleh layer 1
tidak dijalankan ulang, dan klaim pengujian repositori sebelumnya bukanlah
bukti terbaru.

Penemuan lingkungan awal hanya menemukan peluncur Python Windows Store, tanpa perintah
Node/npm/Java/Maven/Rust di PATH, serta peluncur .NET tanpa
SDK yang terpasang. Upaya inventarisasi Python tidak memulai proses Python dan
dihentikan; inventarisasi yang selesai menggunakan PowerShell/sebagai gantinya.
Coba penyediaan alat terisolasi setelah kegagalan alat yang hilang teridentifikasi secara konkret, tanpa
mengubah pengaturan mesin bersama. Jangan menyalahkan runtime yang tidak tersedia pada
sandbox atau salah melabeli sampel sebagai LEGACY.

Untuk setiap sampel yang diubah/atau baru, catat: SDK/runtime, perintah build/dan pengujian,
kode keluar, kesalahan versi/protokol, metadata permintaan, `resultType`, petunjuk cache,
fitur yang diekspos, dan hasil Inspector 2.17.0. Gagal jika ada peringatan penghentian fitur.
Untuk HTTP mentah, validasi header yang diwajibkan dan tidak adanya status sesi protokol.
Mock batas penyedia hanya dalam pengujian; laporkan pemeriksaan penyedia langsung secara terpisah.
Bersihkan setiap proses yang dimulai untuk verifikasi.

Jalankan validasi target tautan dan fragmen lokal pada bahasa Inggris dan terjemahan,
dengan memisahkan kegagalan terjemahan yang sudah ada dari regresi. Berkas terjemahan
tidak boleh diperbaiki secara manual. Ketersediaan tautan eksternal merupakan pemeriksaan jaringan
terpisah; grep Markdown yang hanya memeriksa sintaks bukanlah pemeriksa tautan.
Jangan mengklaim tidak ada tautan rusak selama masih ada kategori yang belum diperiksa atau gagal.

## Hasil layer 1 (PR migrasi)

Tanggal: 2026-12-04. Cabang `leestott-migrate-samples-mcp-2026-07-28`.

### Perubahan yang dibuat

| Jalur | Perubahan | Alasan |
| --- | --- | --- |
| `11-MCPServerHandsOnLabs/solution/server.py` | `sales_summary` log `sales_summary row_count=<n>` melalui Python `logging` (stderr) alih-alih `ctx.session.send_log_message` | Kapabilitas Logging protokol tidak digunakan lagi pada 2026-07-28; helper SDK memunculkan `MCPDeprecationWarning` (4 peringatan dalam proses baseline) |
| `11-MCPServerHandsOnLabs/solution/tests/stdio_server.py` | Pemanggilan `logging.basicConfig(level=logging.INFO)` di titik masuk server pengujian | Jadikan baris stderr dapat diamati dalam pengujian wire |
| `11-MCPServerHandsOnLabs/solution/tests/test_stdio.py` | `wire` fixture menangkap stderr; `test_wire_mrtr_and_stderr_logging` menegaskan tidak ada `notifications/message` bahkan dengan `io.modelcontextprotocol/logLevel: info`, menegaskan baris stderr, dan memastikan percobaan ulang tidak mengirim notifikasi log | Menggantikan penegasan bahwa notifikasi log protokol diterima |
| `11-MCPServerHandsOnLabs/{README.md,01-Architecture,05-MCP-Server,08-Testing,11-Monitoring}/README.md` | Teks pelajaran kini menyatakan bahwa log operator dikirim ke stderr dan notifikasi log protokol tidak dikirim; `08-Testing` menampilkan perintah `-W error` pytest | Menjaga konsistensi pelajaran bahasa Inggris dengan kode |
| `11-MCPServerHandsOnLabs/solution/VALIDATION.md` | Baris yang diperbarui serta subbagian "validasi ulang 2026-12-04" | Catat penyimpangan dan bukti |
| `03-GettingStarted/05-stdio-server/solution/typescript/package.json` | `description` menyebut 2026-07-28 (seharusnya 2025-11-25) | Label usang; kode sudah menggunakan `serveStdio` dengan `legacy: "reject"` |
| `changelog.md` | Entri baru "4 Desember 2026" | Konvensi repositori untuk perubahan signifikan |

### Pembaruan versi SDK

Tidak ada. Setiap manifes sudah sesuai dengan pin target AGENTS.md (Python `mcp`
2.3.0, TypeScript 2.4.0 dengan adaptor Node 2.1.2, C# 2.4.0 pada net10.0, SDK Java
2.2.0 dengan Spring AI 2.1.0, `rmcp` 3.12.1, Inspector 2.17.0). Batas minimum dukungan dalam
tabel SDK di atas dilaporkan secara terpisah dan tidak ada versi yang diturunkan.

### Titik masuk yang diverifikasi (tinjauan statis, tidak perlu perubahan)

| Area | Bukti | Hasil |
| --- | --- | --- |
| TypeScript/klien JavaScript | `versionNegotiation` dipatok ke 2026-07-28 | Modern; tidak berubah |
| TypeScript/server stdio JavaScript | `serveStdio(..., { legacy: "reject" })` | Modern; tidak berubah |
| TypeScript/server HTTP JavaScript | `createMcpHandler` transportasi per permintaan | Modern; tidak berubah |
| C# | Setiap klien menetapkan `McpClientOptions { ProtocolVersion = "2026-07-28" }`; server HTTP menggunakan `WithHttpTransport(o => o.Stateless = true)` | Modern; tidak berubah |
| Java | Setiap impor adalah `io.modelcontextprotocol.modern.*`; server Spring AI memilih `MODERN` | Modern; tidak berubah |
| Server stdio Rust (`01-first-server/solution/rust`, `samples/rust`) | Mereka memanggil `.serve(stdio())` tetapi mengganti `supported_protocol_versions()` menjadi `[V_2026_07_28]` hanya. Di rmcp 3.12.1 `serve_server_with_ct_inner` jawaban `server/discover`, menerima permintaan pertama dengan inline lengkap `_meta`, dan menolak `initialize` karena `negotiate_protocol_version` tidak menemukan versi yang memiliki handshake. Catatan kehati-hatian inventarisasi tentang `serve()` berlaku pada sisi klien. | Modern berdasarkan pembacaan sumber; **BELUM DIVERIFIKASI lewat eksekusi** (tidak ada toolchain Rust yang disediakan; tidak ada berkas Rust yang diubah) |
| Python `docs_client.py` | Bawaan adalah `PROTOCOL_VERSION` dengan `send_discover`; `--legacy-server` hanya diaktifkan secara eksplisit untuk endpoint eksternal, mencetak pemberitahuan ke stderr, dan ditolak untuk demo yang disertakan | Opsi kompatibilitas yang disengaja; tidak ada perubahan |
| Python `ClientSession(*streams)` di `05-AdvancedTopics/samples/queue_transport.py` | Dijalankan dengan `python -W error`: penemuan mencantumkan 2026-07-28, `tools/list` dan `tools/call` berhasil, keluar dengan kode 0 | Modern; tidak ada perubahan |
| Orphan `client_example_rust.rs`, folder Sampling lesson-14 | Tidak disentuh | Termasuk dalam lapisan penghapusan |

### Bukti validasi

Runtime host disediakan dalam folder sesi terisolasi; tidak ada
lingkungan bersama yang diubah. Python 3.13.17 (paket NuGet resmi), Node 26.14.0
(SHA-256 diverifikasi terhadap versi resmi `SHASUMS256.txt`) dan npm 11.21.3.

| Pemeriksaan | Perintah (dari direktori yang disebutkan) | Hasil |
| --- | --- | --- |
| Baseline Labs sebelum perbaikan | `pytest -q -W error::DeprecationWarning -W error::mcp.MCPDeprecationWarning` di `11-MCPServerHandsOnLabs/solution` | 39 lulus, 1 dilewati, 4 `MCPDeprecationWarning` dari `server.py:99` |
| Filter menangkap kode lama | Perintah yang sama dengan kode lama `server.py` dipulihkan | 4 gagal |
| Labs setelah perbaikan | Perintah yang sama | 39 lulus, 1 dilewati, tanpa peringatan (uji coba terakhir 2026-12-04 16:42 UTC) |
| Instalasi dan kompilasi Labs (`.github/samples.json`) | `pip check`; `python -m compileall -q .` | Tidak ada requirements yang rusak; keluar dengan kode 0 |
| Build stdio TypeScript | `npm ci` lalu `npm run build` di `03-GettingStarted/05-stdio-server/solution/typescript` | Keluar dengan kode 0 |
| Wire stdio TypeScript | JSON-RPC mentah melalui stdio | `server/discover` mengembalikan `resultType: "complete"` dengan `supportedVersions: ["2026-07-28"]`; `tools/list` dan `tools/call` berhasil; `ping` dan `initialize` mengembalikan -32601; stdout berisi JSON-RPC murni |
| Inspector stdio TypeScript | CLI Inspector 2.17.0, `--protocol-era modern`, `tools/list` dan `tools/call` | Berhasil |
| Contoh transport Queue | `python -W error queue_transport.py` di `05-AdvancedTopics/samples` | Keluar dengan kode 0 |
| Lint Markdown | `markdownlint-cli2` pada 7 file Markdown yang diubah, dibandingkan dengan basis | 351 temuan sebelum dan sesudah; tidak ada temuan baru (semuanya sudah ada sebelumnya, terutama MD013/MD022/MD032 pada `changelog.md` entri lama) |
| Tautan dan fragmen lokal | Skrip pada 7 file Markdown yang diubah | 80 tautan lokal diperiksa, 0 hilang, 0 fragmen tidak valid |

### Item UNVERIFIED dan penghambat

- **Pengujian basis data Labs.** Satu pengujian dilewati karena `TEST_DATABASE_URL` belum ditetapkan. PostgreSQL aktif/dengan pgvector tidak tersedia.
- **Lokal `httpx2` pin.** `requirements-test.txt` mengunci versi 2.17.0; satu-satunya indeks yang dapat dijangkau (adalah proksi paket Microsoft yang kedaluwarsa) hanya menyediakan hingga 2.16.2 dan `files.pythonhosted.org` gagal melakukan TLS handshake dari host ini. Suite Labs lokal dijalankan dengan 2.16.2. Tidak ada flag untuk melewati TLS dan tidak ada instalasi global yang digunakan. **Pembaruan CI upstream yang dilaporkan koordinator:** [job Labs Linux layer 1](https://github.com/microsoft/mcp-for-beginners/actions/runs/47380283122/job/145206990877) memasang versi persis `mcp==2.3.0` dan `httpx2==2.17.0`; `python -m pytest -q` mengembalikan `39 passed, 1 skipped in 3.00s` pada `2026-12-04T16:51:34.6614726Z`. Ini menyelesaikan eksekusi Labs offline dengan pin versi persis di CI, bukan keterbatasan mirror lokal.
- **Inspector untuk server Labs.** Tidak dijalankan ulang untuk perubahan ini; proses sebelumnya yang tercatat ada di `VALIDATION.md`. Pengujian wire stdio menguji perilaku yang sama.
- **Mode web Inspector.** Inspector 2.17.0 secara default menggunakan era protokol lama, sehingga eksekusi CLI ad hoc terhadap server yang hanya mendukung versi modern ditolak kecuali `--protocol-era modern` diteruskan. Skrip dan README yang ada `npm run inspector` tidak diubah; pengguna memilih era modern di UI. Hanya dicatat sebagai pengamatan.
- **Penguncian versi stdio TypeScript.** `serveStdio` mengunci koneksi ke versi permintaan pertama. Jika `protocolVersion` menjadi permintaan pertama, hasilnya -32022, tetapi versi berbeda setelah permintaan pertama yang valid tidak ditolak. Ini sesuai dengan catatan migrasi TypeScript SDK 2.4.0 dan bukan cacat pada contoh.
- **Tidak dieksekusi di layer 1:** sampel Java, C# dan Rust (tidak ada JDK/Maven, .NET SDK, atau toolchain Rust yang disediakan, dan tidak ada kode tersebut yang diubah), serta suite sampel yang tidak disentuh layer 1. Jangan menganggap ini sebagai kesenjangan dukungan atau status LEGACY.
- **Baseline tautan repositori (yang dilaporkan koordinator).** 8.375 file Markdown yang dilacak dan 36.470 kandidat target lokal diperiksa, dengan 56 positif palsu inline-code disaring. Target lokal yang hilang: English 0, terjemahan yang dihasilkan 2.413 (misalnya `translations/ar/01-CoreConcepts/README.md:71` ke `./mcp-2026-07-28-release-candidate.md`, dan `translations/ar/02-Security/README.md:492` ke `./mcp-security-best-practices-2025.md`). Semua ini sudah ada sebelum pekerjaan ini dan tidak dapat diedit secara manual. Tautan HTTP eksternal (54.630 kemunculan) dan 973 tautan yang memuat fragmen tidak diperiksa, jadi tidak ada klaim "tidak ada tautan rusak" di seluruh repositori.

### Pengecualian grep yang diklasifikasikan

Grep dengan nol kecocokan secara literal sengaja tidak dibuat. Kecocokan yang tersisa di luar
lesson migrasi yang dilindungi adalah:

- Pernyataan negatif bahwa `Mcp-Session-Id` tidak ada: `03-GettingStarted/tests/*`, `02-Security/samples/cimd-dcr-auth/test/server.test.ts`, `05-AdvancedTopics/tests/test_advanced.py`, `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/.../test_protocol.py`, `09-CaseStudy/docs-mcp/.../test_scenarios.py`, serta pengujian Java dan Rust.
- `05-AdvancedTopics/tests/test_advanced.py:195`, yang menegaskan bahwa `ping` dan `logging/setLevel` ditolak.
- Teks historis atau penjelasan `2025-11-25` dalam `01-CoreConcepts/mcp-2026-07-28.md`, `01-CoreConcepts/README.md`, `08-BestPractices/README.md`, `changelog.md`, `AUDIT_REPORT.md` dan `05-AdvancedTopics/mcp-foundry-toolbox/README.md`.
- Lesson-14 `sampling_callback` serta `03-GettingStarted/tests/python/test_sampling.py` sudah ada pada layer 1; keduanya dihapus pada layer 2.
- Semua `translations/` konten, yang dibuat ulang dan bukan diedit.

### File English yang memerlukan pembuatan ulang terjemahan

Hanya Markdown yang diterjemahkan. `translations/` tidak dimodifikasi.

- `11-MCPServerHandsOnLabs/README.md`
- `11-MCPServerHandsOnLabs/01-Architecture/README.md`
- `11-MCPServerHandsOnLabs/05-MCP-Server/README.md`
- `11-MCPServerHandsOnLabs/08-Testing/README.md`
- `11-MCPServerHandsOnLabs/11-Monitoring/README.md`
- `11-MCPServerHandsOnLabs/solution/VALIDATION.md`
- `changelog.md`

Perubahan non-Markdown (`server.py`, `tests/stdio_server.py`, `tests/test_stdio.py`,
`package.json`) dan laporan kerja ini tidak perlu dibuat ulang.

## Hasil layer 2 (PR penghapusan)

Tanggal: 2026-12-04. Branch `leestott-mcp-invalid-sample-removals`.
Basis: `leestott-migrate-samples-mcp-2026-07-28` pada
`1b97fd49ed6dfffbc6413ac81d1bd95d509f9261`.

Buku besar [penghapusan](#removal-ledger) mencatat setiap penghapusan aktual dan penggantinya
. Tidak ada peningkatan versi SDK, sampel kurikulum baru, atau pengeditan terjemahan manual.

### Bukti validasi penghapusan

Runtime lokal: CPython 3.13.17 terisolasi; MCP 2.3.0, pytest 9.2.0,
PyJWT 2.15.1, python-dotenv 1.2.2, OpenAI **3.60.0**, dan httpx2 **2.16.2**.
Versi penyedia ini merupakan pengganti diagnostik, bukan pin
OpenAI 3.61.0 milik repositori; lihat keterbatasan di bawah. Tidak ada manifest yang diturunkan versinya.
Node 26.14.0 menjalankan launcher Inspector 2.17.0 yang tersimpan dalam cache secara langsung, dengan
`MCP_CATALOG_PATH` cakupan dibatasi pada artefak sesi, bukan direktori home pengguna.
Semua perintah di bawah dijalankan dari root repositori, kecuali disebutkan lain.

| Pemeriksaan | Perintah atau bukti | Hasil |
| --- | --- | --- |
| Kelanjutan terarah/regresi autentikasi | `python -m pytest -q -W error::DeprecationWarning -W error::mcp.MCPDeprecationWarning 03-GettingStarted/tests/python/test_mrtr.py 03-GettingStarted/tests/python/test_auth.py --tb=short` | 11 lulus dalam 4,20 dtk; tanpa peringatan |
| Suite Python Module 03 yang dipertahankan | Flag peringatan yang sama dengan `03-GettingStarted/tests/python 03-GettingStarted/samples/python --tb=short` | 47 lulus dalam 39,72 dtk; stdio SDK nyata/HTTP, batas penyedia langsung dibuat mock, tanpa peringatan |
| Koleksi, dependensi, sintaks | `python -m pytest -q --collect-only 03-GettingStarted/tests/python 03-GettingStarted/samples/python`; `python -m pip check`; `python -m compileall -q 03-GettingStarted` | 47 terkumpul; tidak ada requirements yang rusak; keluar dengan kode 0 |
| Pemilihan suite dan registry | `python -m unittest discover -s .github/scripts -p "test_*.py" -v`; `python .github/scripts/samples_ci.py --full --report <session-artifact>` | 51 lulus; 30 root suite yang dapat dieksekusi dipilih; tidak ada root sampel yang dihentikan |
| Pengganti MRTR terkini yang sudah ada | `python -W error 05-AdvancedTopics/samples/advanced_client.py` | Keluar dengan kode 0; `Protocol: 2026-07-28 complete`, tujuh tool, hasil resource/prompt, `beginner brief about weather`, tiga pengamatan |
| Inspector, fixture khusus pengujian | `node $Inspector --cli --protocol-era modern --transport stdio --method tools/list $Python 03-GettingStarted/tests/python/mrtr_fixture.py`; ulangi dengan `--method tools/call --tool-name list_records` | Mencantumkan `record` dan `list_records`; mengembalikan daftar kosong, `isError: false`; keluar dengan kode 0 |
| Inspector, server MRTR yang dipertahankan | Perintah `tools/list` yang sama dengan `05-AdvancedTopics/samples/advanced_server.py` | Tujuh tool terkini; keluar dengan kode 0. Elicitation interaktif diuji oleh pengujian klien SDK/bukan oleh pemanggilan CLI ini |
| Semua tautan lokal dan anchor English | Hanya-baca `md_link_audit.py --english` dari sesi layer 1, dengan laporan JSON di sesi ini | 177 file Markdown English, 1.696 tautan lokal, 0 target hilang, 0 fragmen tidak valid; 1.061 tautan eksternal tidak diambil |
| Target lokal di seluruh repositori | Audit PowerShell referensi inline milik/koordinator, setelah penghapusan dipentaskan | 8.372 file Markdown, 36.370 kandidat tujuan lokal, English: 0 hilang; terjemahan yang dihasilkan: 2.468 hilang |
| File yang dilindungi dan penghapusan | `git diff --cached --exit-code` untuk terjemahan, gambar terjemahan, lesson what's-changed, dan kedua lesson pengganti Module 05; pemeriksaan keberadaan sistem berkas untuk semua path yang dihapus | Konten terlindungi tidak berubah; target yang dihapus sudah tidak ada |

Cakupan dipertahankan: hasil sementara `input_required` dan hasil akhir, penemuan,
petunjuk cache, kesalahan versi yang tidak didukung, kapabilitas elicitation yang tidak tersedia,
state yang diubah/state kedaluwarsa, argumen yang berubah, penggunaan ulang tool yang salah, pengikatan subjek
terautentikasi, input yang diterima/ditolak/input yang dibatalkan, dan pemutaran ulang identik.
Percobaan ulang otorisasi mentah kini menggunakan ID JSON-RPC baru. Assertion wire negatif yang ada
untuk header yang dihapus/dan metode tetap dipertahankan.

### Batasan yang tersisa untuk penghapusan

- **Lint Markdown belum bersih.** Bawaan `markdownlint-cli2` pada sepuluh file Markdown yang
  diubah melaporkan 757 temuan dibandingkan 747 pada basis layer 1
  Hanya MD013 (panjang baris 80 kolom) yang muncul pada baris tambahan, terutama
  tabel bukti/inventaris yang diwajibkan; tidak ada kegagalan aturan selain panjang baris yang baru.
  Repositori menganjurkan panjang yang wajar, bukan batas keras. Pemformatan
  yang sudah ada tidak ditulis ulang sebagai bagian dari lapisan penghapusan ini.
- **Set dependensi lokal yang persis: UNVERIFIED.** Proksi paket yang dikonfigurasi
  hanya menyediakan OpenAI hingga versi 3.60.0, sehingga instalasi
  `openai==3.61.0` requirement yang tidak diubah gagal. PyPI langsung gagal melakukan TLS handshake ke
  `files.pythonhosted.org`. Uji 47 kasus menggunakan OpenAI 3.60.0 untuk diagnostik;
  uji tersebut tidak membuktikan pin penyedia yang persis. Tidak digunakan override TLS yang tidak aman,
  perubahan pengaturan mesin bersama, atau perubahan pin repositori.
- **Terjemahan yang dihasilkan perlu dibuat ulang.** Sebanyak 2.468
  target lokal yang hilang terdiri atas baseline 2.413 target ditambah **55 tautan kedaluwarsa baru**:
  `translations/<language>/03-GettingStarted/02-client/README.md` masih mengarah
  ke `../../../../03-GettingStarted/02-client/client_example_rust.rs`.
  Sumber klien English kini mengarah ke solusi yang dapat dijalankan. Buat ulang
  semua 55 terjemahan terkait, bukan mengeditnya secara manual atau mempertahankan shim kode yang keliru.
- **Cakupan tautan.** Audit regex seluruh repositori tidak mengambil 54.491 kandidat
  tautan eksternal atau memvalidasi 981 kandidat yang memuat fragmen.
  Audit English terpisah memvalidasi fragmen Markdown lokal, bukan semua
  anchor terjemahan atau situs yang dirender secara keseluruhan. Jumlah kandidat berbeda dari
  audit awal karena positif palsu inline-code disaring lebih awal.
  Ini berarti tidak ada referensi lokal English yang rusak, bukan tidak ada yang rusak di seluruh repositori.
- **Runtime sampel yang tidak berubah.** Rust, Java, dan C# tidak dijalankan secara lokal;
  tidak ada SDK terkait yang terpasang dan kode sumbernya tidak diubah.
  Pemanggilan penyedia aktif dan otorisasi cloud tetap **UNVERIFIED** tanpa
  kredensial. Fixture baru hanya untuk pengujian, bukan lesson baru yang siap diterapkan.
- **Klaim zero-grep secara literal memang sengaja tidak dibuat.** Kata-kata fitur yang dihapus
  masih muncul dalam pengujian negatif, catatan historis, penjelasan penghentian,
  pelajaran what's-changed yang dilindungi, terjemahan yang tidak dapat diubah, dan nama
  alat Apps. Implementasi Sampling lesson-14 yang aktif telah dihapus; nama-namanya
  tidak disamarkan demi membuat jumlahnya nol.

### Sumber bahasa Inggris untuk regenerasi layer 2

Regenerasi sumber bahasa Inggris yang berubah ini dalam bahasa yang dihasilkan dan tercantum
di bawah; jangan mengedit file terjemahan secara manual:

- `README.md`
- `study_guide.md`
- `changelog.md`
- `03-GettingStarted/README.md`
- `03-GettingStarted/02-client/README.md`
- `03-GettingStarted/10-advanced/README.md`
- `03-GettingStarted/14-sampling/README.md`
- `03-GettingStarted/15-mcp-apps/README.md`
- `03-GettingStarted/tests/python/README.md`

Selaraskan atau hapus padanan hasil generasi yang sudah usang dari sumber-sumber yang dihapus ini
melalui alur kerja penerjemahan:

- `03-GettingStarted/14-sampling/code/python/README.md`
- `03-GettingStarted/14-sampling/solution/README.md`
- `03-GettingStarted/14-sampling/solution/python/README.md`

Laporan kerja ini dan file fixture/konfigurasi/pengujian non-Markdown tidak
memerlukan regenerasi terjemahan. Tautan hasil generasi yang sudah ada boleh tetap usang
sampai alur kerja tersebut dijalankan; PR ini tidak menyamarkannya seolah-olah sudah diperbaiki.

### Permintaan pembersihan terjemahan: terhambat

Tindak lanjut meminta penghapusan terjemahan usang. Pemeriksaan jalur terlacak
menemukan **165 file terjemahan yang benar-benar yatim**: ketiga jalur README bahasa Inggris yang dihapus di atas masing-masing memiliki padanan di seluruh 55 bahasa hasil generasi.
README root lesson-14 yang diterjemahkan ke 55 bahasa masih memiliki sumber bahasa Inggris
yang kini (catatan pengganti
; demikian pula 55 lesson klien yang berisi tautan Rust usang.)Ke-110 file ini perlu diregenerasi, bukan dihapus seluruhnya.
Alur kerja Co-op Translator yang didokumentasikan tidak tersedia di branch ini:

hanya berisi
`.github/workflows/` . Daftar `samples-ci.yml`alur kerja aktif repositori juga tidak memiliki alur kerja pembersihan
terjemahan. Akibatnya,/pembersihan otomatis tidak dapat dijalankan. Tidak ada pengeditan file hasil generasi secara manual atau
jalan pintas berupa skrip penghapusan. Pemelihara repositori perlu memulihkan
proses penerjemahan yang disetujui untuk menyelaraskan 165 file yatim dan
meregenerasi sumber yang terdampak; PR ini tidak mengklaim bahwa hal tersebut telah dilakukan.
Hasil layer 3

## PR fitur (Tanggal: 2026-12-04. Sampel baru menggunakan pin target repositori yang sudah ada, bukan)

menurunkannya ke batas minimum versi yang pertama kali didukung. Tidak ada terjemahan hasil generasi yang diedit.
Sampel inti stateless

### Ditambahkan

dengan server Python, [03.17](../03-GettingStarted/17-stateless-core/README.md) TypeScript, dan C
serta klien SDK. Dua listener HTTP independen# berbagi penyimpanan dalam proses yang dibatasi; listener ketiga meneruskan permintaan secara round-robin.
Ini membuktikan handle lintas-listener, bukan penyimpanan tahan lama lintas-proses.
Semua listener hanya menggunakan loopback. Kredensial pengajaran publik bukan
autentikasi sungguhan, dan
tidak pernah memasok pemilik. `clientInfo` Implementasi

| Pin baru | Bukti build | dan eksekusi/Inspector 2.17.0, STDIO modern | Python |
| --- | --- | --- | --- |
| mcp 2.3.0; uvicorn 0.54.0; httpx2 2.17.0 | Lima pengujian lulus pada Python 3.13.17 dengan | ; httpx2 lokal adalah 2.16.2, sehingga validasi HTTP dengan pin persis berstatus `-W error`BELUM DIVERIFIKASI **dan** | `tools/list` lulus di lingkungan diagnostik yang sama `tools/call create_basket` TypeScript |
| klien modular | server/core 2.4.0; node adapter 2.1.2; zod 4.6.7; TypeScript 6.0.3/; lima pengujian lulus pada Node 26.14.0 | `npm run build`dan | `tools/list` lulus `tools/call create_basket` C |
| ModelContextProtocol# | AspNetCore 2.4.0; net10.0 / build SDK 10.0.404: nol peringatan | kesalahan; lima pengujian lulus/dan | `tools/list` lulus `tools/call create_basket` Perintah tersedia di README tiap bahasa. Driver pengujian standar bersama |

menjalankan implementasi SDK sesungguhnya dan mencatat lalu lintas HTTP dari klien SDK sesungguhnya.
Driver ini memverifikasi penemuan, metadata pada setiap permintaan, perutean yang cocok
header,
, petunjuk daftar alat bertayangan nol yang bersifat privat `complete`dan urutan alat yang stabil,/versi yang tidak didukung
, metadata yang hilang (`-32022`), ketidakcocokan (`-32602`)header bernama
, kelanjutan lintas-replika, penolakan pemilik yang salah, (`-32020`)kunci dokumen yang tidak diizinkan, penambahan idempoten, dan penolakan batas HTTP lokal.
Proses STDIO baru menguji penolakan versi pembukaan secara terpisah.
Peninjauan menemukan bug gateway TypeScript yang tertutupi oleh normalisasi header pada pencatat pengujian.

Permintaan chunked langsung mereproduksi HTTP 500 sebelum
perbaikan. Gateway kini menghapus
header `Transfer-Encoding` bersamaan dengan
sebelum meneruskan isi yang telah dibuffer dengan `Content-Length` Pengujian lintas-replika bersama mengirim permintaan pembuatan dan kelanjutan chunked yang sesungguhnya `fetch`.
secara langsung melalui ketiga gateway, tanpa pencatat.
Pemulihan pin persis Python gagal terhadap proxy yang dikonfigurasi karena berhenti

pada httpx2 2.16.2. Percobaan ulang yang aman ke PyPI menemukan 2.17.0, tetapi jabat tangan TLS
ke files.pythonhosted.org gagal. Pin tidak diturunkan dan verifikasi TLS
tidak dinonaktifkan. CI dengan pin persis kemudian lulus, seperti dicatat di bawah. Log shutdown C milik Inspector
mencakup pembatalan langganan otomatisnya; perintah berakhir dengan kode nol.# Ini bukan peringatan penghentian dan bukan pelajaran langganan yang diuji.
Sampel multi-round-trip
Ditambahkan

### dalam tiga

bahasa yang sama dengan pin SDK [03.18](../03-GettingStarted/18-multi-round-trip/README.md) dan runtime yang sama. Alat hanya-baca
meminta pilihan gaya yang tidak sensitif. Python/dan TypeScript menampilkan percobaan ulang secara eksplisit; `preview_note` C
menggunakan handler input SDK. Semua klien menunggu keputusan./Implementasi
Perlindungan status dan penanganan kapabilitas# Bukti build

| dan eksekusi | Inspector 2.17.0 | Python/SDK | , kunci acak, pengikatan permintaan |
| --- | --- | --- | --- |
| pemanggil, TTL sepuluh menit; gerbang kapabilitas formulir eksplisit | Lima pengujian lulus dengan `RequestStateSecurity`; httpx2 lokal 2.16.2 berarti validasi persis 2.17.0 berstatus/BELUM DIVERIFIKASI | Penemuan STDIO modern dan `-W error`lulus **TypeScript** | codec bertanda tangan SDK, kunci acak, pengikatan metode `tools/list` pemanggil, topik alat yang diperiksa, TTL; SDK mengaktifkan gerbang untuk setiap permintaan input baru |
| Build lulus; lima pengujian lulus | Penemuan STDIO modern dan/lulus/C | Perlindungan data sementara berbatas waktu, pengikatan metode | pemanggil, `tools/list` alat, dan topik; pengecualian kapabilitas eksplisit |
| Build: nol peringatan# | kesalahan; lima pengujian lulus/Penemuan STDIO modern dan/lulus/Cakupan mencakup hasil | mentah/dan | , kapabilitas formulir URL-saja yang hilang `tools/list` , pemeriksaan kapabilitas saat meminta ulang, penerimaan |

penolakan `input_required` pembatalan, gaya tidak valid, jawaban yang hilang, status yang diubah, kedaluwarsa, pemanggil berbeda `complete` topik, dan/pemutaran ulang pratinjau hanya-baca yang aman. Klien SDK sesungguhnya diuji melalui
STDIO dan HTTP, termasuk penolakan/pembatalan/input yang tidak dikenali. Lalu lintas HTTP yang dicatat
membuktikan ID percobaan ulang yang baru, gema status yang persis, argumen yang tidak berubah,/kapabilitas formulir, metadata, dan header perutean.
Pengujian Inspector hanya membuktikan penemuan,
bukan/penyelesaian interaktif./Python dan C
menolak kapabilitas formulir yang hilang pada setiap pemanggilan alat. TypeScript
`inputResponses`mengaktifkan gerbang untuk permintaan input baru; hasil lengkap setelah jawaban yang sudah ada tidak
memerlukan pemeriksaan kapabilitas input lagi. Tidak ada bahasa yang memperlakukan integritas status sebagai **pencegahan penggunaan satu kali. Token TypeScript ditandatangani, bukan dienkripsi. Semua kunci** bersifat lokal proses; tidak ada identitas produksi, penyimpanan nonce persisten, layanan kunci terdistribusi,

atau penyedia eksternal yang diklaim telah diuji.# Kesenjangan yang tersisa dan batas validasi
Implementasi P1 dan kesetaraan bahasa utama sudah tersedia. Eksekusi dependensi persis Python
masih terhambat oleh lingkungan lokal, bukan kesenjangan SDK;
CI Linux dengan pin persis untuk kedua sampel Python baru kemudian lulus.
CI Linux layer 2 secara terpisah memasang mcp 2.3.0 dan meluluskan 47 pengujian bersama
yang dijalankan oleh 47383895934

### yang bukan bukti untuk sampel baru ini atau httpx2 2.17.0.

- Langganan P2, Tasks, propagasi OpenTelemetry, pengujian JSON Schema tingkat lanjut,
  isolasi cache-hit, dan kesetaraan bahasa autentikasi Apps tambahan
  ditunda. Contoh Apps TypeScript
  CIMD yang sudah ada tidak diduplikasi.
  ([Keterbatasan ekstensi klien modern Java 2.2 tetap menjadi kesenjangan catatan rilis yang telah](https://github.com/microsoft/mcp-for-beginners/actions/runs/47383895934));
  ditetapkan secara terpisah; tidak ada klaim baru mengenai SDK yang tidak didukung yang disimpulkan.
- Kedua keluarga terdaftar dalam mekanisme CI sampel yang sudah ada. Perubahan driver bersama
  memilih keenam sampel; pengujian khusus lesson memilih tiga varian bahasa yang sesuai./Rangkaian pengujian pemilih meluluskan 53 pengujian.
  Semua delapan README baru lulus markdownlint-cli2 0.24.2 dengan MD013 dinonaktifkan/karena repositori ini tidak menetapkan batas panjang baris yang ketat. Dokumentasi dependensi
  dikecualikan.
  Target lokal berbahasa Inggris dan fragmen heading diperiksa terpisah dari
- URL eksternal dan terjemahan hasil generasi. Audit sumber yang di-stage memeriksa
  185 file bahasa Inggris dan 1.748 tautan lokal: nol target yang hilang dan nol
  fragmen yang salah; 1.087 tautan eksternal tidak diambil. Ketersediaan HTTP eksternal dan
- perbaikan terjemahan hasil generasi tetap berstatus
  BELUM DIVERIFIKASI
  `node_modules` di sini; hambatan pembersihan layer 2 masih berlaku. Tidak ada klaim bahwa seluruh repositori memiliki nol tautan rusak.
- Audit pola file terlacak yang diulang masih menemukan penjelasan historis,
  pengujian negatif, konten kompatibilitas yang sudah ada, dan terjemahan hasil generasi.
  Server baru tidak mengimplementasikan operasi yang dihapus; pernyataan ketiadaan dalam
  driver bersama memang disengaja. Inventaris historis tidak dihapus demi
  membuat hasil pencarian literal menjadi nol. **Tindak lanjut keamanan** Triase isu terbuka tidak menemukan isu terbuka biasa yang melaporkan cacat keamanan.
  Peringatan Dependabot 1599
- 1601 mengidentifikasi
  masalah pada solusi klien model Python
  dan autentikasi berskala. Commit terpisah mematok keduanya ke 1.2.2,
  rilis pertama yang telah ditambal untuk
  GHSA-mf9w-mj56-hr94

### CVE-2026-28684

Enam pengujian terfokus untuk klien model
dan autentikasi lulus dengan peringatan diperlakukan sebagai kesalahan./Sampel ini memuat file dotenv; penggunaan API penulisan ulang yang terdampak dalam advisori `python-dotenv==1.2.1` tidak ditemukan, sehingga tidak ada klaim bahwa sampel dapat dieksploitasi.
Pemeriksaan GitHub langsung melaporkan 1599
1601 masih terbuka sampai perbaikan ini mencapai branch default
[dan dipindai ulang. Peringatan 1602 / 1603 kini telah diperbaiki setelah penghapusan lesson-14](https://github.com/advisories/GHSA-mf9w-mj56-hr94).
masuk ke main; 1310 sudah diperbaiki. Tidak ada peringatan yang ditutup secara manual./Pemulihan npm terakhir juga mengungkap dua advisori transitif
di
kedua file lock TypeScript baru: kritis

GHSA-ghv9-86vm-4v8m/dan tingkat tinggi
GHSA-m6qr-m48x-3xhh/Keduanya berdampak pada versi 7.0.6 yang terpasang dan telah ditambal di 7.1.0. Klien sampel
menjalankan executable yang telah ditetapkan, bukan menerima perintah sembarang; temuan dependensi ini bukan klaim adanya eksploitasi sampel yang terbukti.

Mirror npm yang dikonfigurasi tidak memiliki 7.1.0 dan TLS ke registri npm langsung gagal. `cross-spawn` Mengikuti konvensi lesson-3.05 yang sudah ada, kedua manifest baru kini menimpa
dengan arsip rilis upstream 7.1.0 pada commit yang tidak dapat diubah
[. Tag rilis beranotasi diperiksa](https://github.com/advisories/GHSA-ghv9-86vm-4v8m)
melalui GitHub; tanda tangan GPG tag tersebut belum diverifikasi. npm menghasilkan entri lock dan [nilai integritas SHA-512, lalu](https://github.com/advisories/GHSA-m6qr-m48x-3xhh).
memverifikasi arsip.
hanya melaporkan 7.1.0 di setiap sampel. Kedua build dan kesepuluh pengujian TypeScript
kembali lulus. Pin MCP SDK tidak berubah.

Audit
berikutnya gagal dengan HTTP 429 di proxy audit yang dikonfigurasi.
`cross-spawn` Audit duplikat untuk sampel kedua tidak dicoba setelah batas laju tercapai.
`515dc55a97592a3d96745b8ed47d084baff00f1f`Karena itu, audit npm lengkap yang baru berstatus
BELUM DIVERIFIKASI
dan bukan `npm ci` klaim tanpa kerentanan; rentang advisori spesifik tersebut dan versi upstream yang telah ditambal `npm ls cross-spawn`
diverifikasi secara independen melalui GitHub.
Bukti CI setelah PR fitur dibuka

Run 47389520063 `npm audit --json` berhasil diselesaikan pada revisi
sebelum tindak lanjut cross-spawn yang terpisah. Keenam job sampel baru lulus.
Job Python stateless **memasang**, dan meluluskan
lima pengujian dalam 5.978 dtk; job MRTR
memasang pin persis yang sama dan

### meluluskan lima pengujian dalam 9.536 dtk. Ini menuntaskan eksekusi dengan pin persis untuk sumber Python

[yang tidak berubah tersebut tanpa menyamarkan keterbatasan mirror lokal.](https://github.com/microsoft/mcp-for-beginners/actions/runs/47389520063)
Job Python bersama `271314b463f09e460101b68ab10130c1373491f5`,
memasang dotenv 1.2.2 dan meluluskan 47 pengujian.
Perubahan TypeScript berikutnya yang hanya terkait dependensi dibangun ulang dan diuji ulang `145239511138` secara lokal; proses CI sebelumnya ini bukan bukti untuk file lock finalnya. `httpx2==2.17.0` Sumber bahasa Inggris untuk regenerasi layer 3
Sumber bahasa Inggris untuk regenerasi layer 3 `145239511018` Sumber bahasa Inggris untuk regenerasi layer 3
Sumber bahasa Inggris untuk regenerasi layer 3
Sumber bahasa Inggris untuk regenerasi layer 3
Sumber bahasa Inggris untuk regenerasi layer 3 `145239515462` Sumber bahasa Inggris untuk regenerasi layer 3
Sumber bahasa Inggris untuk regenerasi layer 3
Sumber bahasa Inggris untuk regenerasi layer 3

### Sumber bahasa Inggris untuk regenerasi layer 3

- `README.md`
- `03-GettingStarted/README.md`
- `03-GettingStarted/14-sampling/README.md`
- `03-GettingStarted/17-stateless-core/README.md`
- `03-GettingStarted/17-stateless-core/solution/python/README.md`
- `03-GettingStarted/17-stateless-core/solution/typescript/README.md`
- `03-GettingStarted/17-stateless-core/solution/dotnet/README.md`
- `03-GettingStarted/18-multi-round-trip/README.md`
- `03-GettingStarted/18-multi-round-trip/solution/python/README.md`
- `03-GettingStarted/18-multi-round-trip/solution/typescript/README.md`
- `03-GettingStarted/18-multi-round-trip/solution/dotnet/README.md`
- `study_guide.md`
- `changelog.md`

Laporan kerja dan kode/konfigurasi/file pengujian tidak perlu diterjemahkan.
Lapisan penghapusan sudah digabungkan melalui PR 1353; PR fitur menargetkan main
tanpa melakukan rebase atau menyertakan penghapusan tersebut lagi.

## Pemisahan PR dan pembuatan ulang terjemahan

1. `chore(samples): migrate to MCP spec 2026-07-28`: inventaris ini,
   migrasi tersisa, pengujian yang bergantung/padanya, dokumentasi, dan bukti validasi aktual.
2. `chore(content): remove samples invalid under MCP 2026-07-28`: penghapusan dalam cakupan yang disetujui
   , catatan penggantian, tautan, dan pendaftaran rangkaian pengujian; cantumkan alasannya.
3. `feat(samples): add MCP 2026-07-28 samples`: sampel P1 terlebih dahulu, satu commit untuk setiap
   sampel baru, paritas bahasa yang dapat dijalankan, lalu P2 hanya jika didukung dan terverifikasi.

Setiap PR harus menyertakan tabel yang relevan, perubahan versi aktual (termasuk
"tidak ada" jika pin sudah cocok), bukti eksekusi, celah yang belum terselesaikan, dan
file bahasa Inggris persis yang memerlukan pembuatan ulang terjemahan.
PR berikutnya bergantung pada lapisan sebelumnya; jangan gabungkan konten baru sebelum
lapisan penghapusan ditinjau. Jangan gabungkan PR apa pun secara otomatis.

Daftar sumber bahasa Inggris aktual untuk Lapisan 1 terdapat di
[hasil Lapisan 1](#english-files-needing-translation-regeneration); daftar Lapisan 2 terdapat di
hasil Lapisan 2 [hasil Lapisan 2](#english-sources-for-layer-2-regeneration).
Lapisan 3 harus menambahkan daftarnya sendiri `git diff --name-only` Bahasa hasil pembuatan yang sesuai adalah:
ar, bg, bn, cs, da, de, el, en, es, et, fa, fi, fr, he, hi, hr,
hu, id, it, ja, km, kn, ko, lt, ml, mr, ms, my, ne, nl, no, pa, pcm, pl, pt-BR,
pt-PT, ro, ru, sk, sl, sr, sv, sw, ta, te, th, tl, tr, uk, ur, vi, zh-CN,
zh-HK, zh-MO, zh-TW.

Pembuatan ulang mungkin juga diperlukan untuk migrasi bahasa Inggris yang mendahului snapshot ini:
2.896 terjemahan yang cocok masih memuat terminologi protokol. Angka tersebut merupakan
penanda inventaris, bukan bukti bahwa semua terjemahan tersebut keliru.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan layanan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Meskipun kami berupaya untuk mencapai akurasi, harap diketahui bahwa terjemahan otomatis mungkin mengandung kesalahan atau ketidakakuratan. Dokumen asli dalam bahasa aslinya harus dianggap sebagai sumber yang sah. Untuk informasi penting, disarankan menggunakan terjemahan profesional oleh manusia. Kami tidak bertanggung jawab atas kesalahpahaman atau penafsiran yang keliru yang timbul dari penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->