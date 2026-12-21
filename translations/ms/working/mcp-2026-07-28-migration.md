# Inventori migrasi MCP 2026-07-28

Pelajaran ini menyasarkan [Spesifikasi MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Tarikh inventori:** 2026-12-04.
**Asas:** `752147d06c4577ba597d187625e29159ffa7b783`.
**Status:** inventori dengan migrasi lapisan 1, pengalihan keluar lapisan 2 dan hasil sampel lapisan 3;
bukan sijil penyiapan seluruh repositori.
Lapisan 1 (migrasi) hasil direkodkan dalam
[Hasil lapisan 1](#layer-1-outcomes-migration-pr). Pemadaman sebenar direkodkan
dalam [lejar pengalihan keluar](#removal-ledger) dan
[Hasil lapisan 2](#layer-2-outcomes-removal-pr). Contoh baharu yang boleh dijalankan dan
jurang yang masih ada direkodkan dalam [Hasil lapisan 3](#layer-3-outcomes-feature-pr).

## Skop dan kaedah

Sebelum sebarang fail repositori disunting, kesemua 13,887 laluan terlacak telah disenaraikan.
Fail teks, termasuk setiap terjemahan terlacak, telah dicari untuk corak
versi, kitar hayat, Roots, Sampling, Logging, pengangkutan, Tasks dan kemajuan yang diminta
Manifest kebergantungan telah diinventori secara berasingan daripada padanan kata kunci.
Inventori menemui 77 manifest, 160 README sampel pelajaran bahasa Inggeris atau/sampel modul
entri Markdown, 156 fail bahasa Inggeris yang sepadan dengan istilah protokol lama atau baharu, dan
2,896 fail terjemahan sepadan dalam 55 direktori bahasa.
Ini ialah bilangan fail, bukan bilangan sampel yang rosak.

Carian tersebut merangkumi `2025-11-25`, `protocolVersion`, `MCP-Protocol-Version`,
`initialize`, `notifications/initialized`, `Mcp-Session-Id`, stor sesi,
penghalaan melekit, `roots/list`, `list_roots`, `listRoots`, panggilan balik roots/perubahan
pemberitahuan, `sampling/createMessage`, `create_message`, `createMessage`,
`sampling_callback`, `logging/setLevel`, `set_logging_level`,
`ctx.log/debug/info/warning/error`, `send_log_message`, `notifications/message`,
`ping`, `send_ping`, langganan sumber, `Last-Event-ID`, `tasks/result`,
`tasks/list`, `-32002`, dan kemajuan klien-ke-pelayan.
Set sambungan turut merangkumi buku nota, skrip, manifest dan fail kunci.

Kebanyakan sampel telah dipindahkan dalam perubahan terdahulu. Perkataan yang sepadan bukan
bukti tingkah laku wayar legasi. Contohnya, ujian negatif memastikan bahawa
pengepala yang telah dialih keluar tiada; pelajaran Apps mempunyai alat biasa bernama `ping`; dan Java
menggunakan `initialize` untuk penjana kunci. Tiada satu pun ialah mekanisme kekal hidup protokol.

## Sumber berautoriti dan perbezaan daripada permintaan

Baca sebelum mengelaskan sampel:

- [Log perubahan akhir](https://modelcontextprotocol.io/specification/2026-07-28/changelog)
- [Daftar ciri yang ditamatkan](https://modelcontextprotocol.io/specification/2026-07-28/deprecated)
- [Blog calon keluaran](https://blog.modelcontextprotocol.io/posts/2026-07-28-release-candidate/)
- [Penamatan SDK Python](https://py.sdk.modelcontextprotocol.io/deprecated/)
- [Pelajaran migrasi sedia ada](../01-CoreConcepts/mcp-2026-07-28.md)
- [Peraturan pemversian akhir](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning)
- [Peraturan MRTR akhir](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/mrtr)
- [Sambungan Tasks](https://modelcontextprotocol.io/extensions/tasks)

| Kumpulan ciri yang diminta | Status yang disahkan dan akibat pelaksanaan |
| --- | --- |
| Jabat tangan, pengepala sesi protokol, mekanisme kekal hidup protokol | Dialih keluar daripada teras moden; kekalkan ujian negatif dan dokumentasi keserasian yang disengajakan, bukan penggunaan aktif yang disyorkan. |
| Keupayaan Roots, Sampling, Logging | Ditamatkan, bukan dialih keluar; pengalihan keluar terawal yang layak ialah semakan pada atau selepas 2027-07-28. Jangan perkenalkannya dalam contoh baharu. |
| Pengganti Sampling | Daftar normatif mengesyorkan API pembekal secara langsung. MRTR mengubah penghantaran muatan Sampling yang masih ditamatkan; ia tidak menjadikan Sampling ciri aktif yang tidak ditamatkan. Utamakan contoh pembekal langsung sedia ada. |
| Elicitation | Gunakan MRTR. Nilai akhir `inputRequests` mengandungi `method` dan `params`; jangan salin bentuk `type`/`schema` usang dalam blog RC. |
| Pengganti Roots | Gunakan argumen alat yang jelas, URI sumber atau konfigurasi pelayan. Permintaan Roots terbenam ialah sokongan keserasian, bukan reka bentuk baharu yang diutamakan. |
| Metadata permintaan | Versi protokol dan keupayaan klien diperlukan; identiti klien disyorkan, bukan diwajibkan. Sertakan identiti dalam contoh ini. Ia bukan pengesahan. |
| Penemuan dan penghalaan HTTP | Laksanakan penemuan; cerminkan kaedah dan versi protokol dalam pengepala HTTP. `Mcp-Name` terpakai pada operasi bernama, bukan secara menyeluruh kepada setiap RPC. |
| Hasil dan petunjuk cache | Hasil teras biasa menggunakan `complete`; MRTR menggunakan `input_required`. Penemuan selesai yang boleh dicache/senarai/hasil baca memerlukan `ttlMs` dan `cacheScope`; bukan setiap hasil boleh dicache. |
| Tasks | Sambungan ini memperkenalkan `resultType: "task"`. Kekalkannya dan bukannya memaksa setiap respons menggunakan `complete`dapatkan/kemas kini/batal; operasi hasil senarai yang dialih keluar/bukan pengganti. |
| Pemberitahuan dan penstriman | Gunakan langganan respons POST yang dipilih untuk perubahan. Kemajuan bergerak dari pelayan ke klien dan khusus kepada permintaan. Tiada GET kendiri atau main semula peristiwa/sambungan semula. |
| Log | Utamakan pengelogan bahasa ke stderr dan OpenTelemetry. Pengelogan protokol bagi setiap permintaan kekal sebagai tingkah laku keserasian yang ditamatkan, bukan contoh kebolehcerapan baharu. |
| Keizinan dan skema | Sahkan penerbit yang diberikan sebelum penebusan kod; ikat kelayakan kepada penerbit; utamakan CIMD/prapendaftaran berbanding DCR. Gunakan sokongan JSON Schema 2020-12 sebenar, termasuk rujukan setempat dan pengesahan terhad. |
| Audit padanan sifar secara literal | Tidak serasi dengan terjemahan yang dikekalkan, laporan migrasi sejarah yang diperlukan/seruan tindakan, ujian negatif dan muatan keserasian terbenam yang sah. Laporkan padanan mentah dan kelaskan setiap pengecualian; jangan padam ujian berguna atau menulis semula sejarah demi menghasilkan sifar. |

Pernyataan daftar yang ditamatkan bahawa tiada ciri yang telah dialih keluar *di bawah
dasar kitar hayat* tidak menafikan pengalihan keluar yang memecahkan keserasian dalam log perubahan.
Spesifikasi akhir, bukannya blog calon keluaran sejarah, menjadi rujukan utama.

## Sokongan SDK

Nota keluaran disemak dan bukannya membuat kesimpulan tentang sokongan protokol berdasarkan versi utama
Versi minimum sokongan dan sasaran/dipinkan yang diuji oleh repositori adalah berasingan.
Kekalkan sasaran semasa yang diwajibkan oleh [AGENTS.md](../AGENTS.md), bukannya
menurunkan taraf sampel yang telah dimigrasikan kepada keluaran sokongan pertama.
Tiada sampel berstatus LEGACY hanya kerana pengkompil setempat atau cermin pakej tiada.

| SDK | Sokongan stabil pertama yang dibuktikan oleh keluaran | Sasaran repositori sedia ada | Peringatan |
| --- | --- | --- | --- |
| Python | [2.0.0](https://github.com/modelcontextprotocol/python-sdk/releases/tag/v2.0.0) | 2.3.0 | Gunakan `MCPServer` dan pakej moden `Client`; periksa trafik penemuan sebenar. |
| TypeScript/SDK modular JavaScript | [teras 2.0.0](https://github.com/modelcontextprotocol/typescript-sdk/releases/tag/%40modelcontextprotocol%2Fcore%402.0.0) serta pakej modular yang sepadan | 2.4.0; penyesuai Node 2.1.2 | Monolitik lama/penyesuai legasi bukan sasaran. Pakej mempunyai versi penyesuai masing-masing. |
| C# | [2.0.0](https://github.com/modelcontextprotocol/csharp-sdk/releases/tag/v2.0.0) | 2.4.0, net10.0 | Sahkan penemuan/dan rundingan bagi setiap permintaan, bukan sekadar rujukan pakej. |
| Java | [2.2.0](https://github.com/modelcontextprotocol/java-sdk/releases/tag/v2.2.0) | 2.2.0 | Gunakan `io.modelcontextprotocol.modern`. Nota keluaran menyatakan secara jelas bahawa sambungan klien moden belum disokong. |
| Spring AI | [keluaran sokongan 2.1.0 yang disahkan](https://github.com/spring-projects/spring-ai/releases/tag/v2.1.0) | 2.1.0 | Eksplisit `MODERN` tersedia dalam konfigurasi pelayan. Keluaran sokongan terawal belum ditetapkan secara bebas. |
| Rust | [rmcp 3.0.0](https://github.com/modelcontextprotocol/rust-sdk/releases/tag/rmcp-v3.0.0) | 3.12.1 | `serve()` sahaja masih memilih kitar hayat legasi; gunakan kitar hayat penemuan yang jelas. |
| Inspector | [2.17.0 stabil semasa](https://github.com/modelcontextprotocol/inspector/releases/tag/2.17.0) | 2.17.0 | Keluaran ini merangkumi pembaikan keselamatan. Jangan gantikannya dengan tetapan lalai cermin yang lebih lama. |

## Inventori sampel dan keputusan

Laluan dengan kurungan berkerinting menyenaraikan folder adik-beradik, bukannya projek tambahan yang belum diperiksa.
`ok` bermaksud tiada penggunaan terlarang aktif dikenal pasti dalam inventori statik; pelaksanaan
kekal **BELUM DISAHKAN** sehingga direkodkan di bawah. Versi SDK yang menyokong bukan
dakwaan bahawa setiap sambungan pilihan telah dilaksanakan. Manifest ujian kongsi mewarisi
SDK sampel pemiliknya; contoh yang hanya menggunakan SDK awan bukanlah SDK pelayan MCP.

| fail/folder | pelajaran | bahasa/SDK | ciri yang digunakan | status (dialih keluar/ditamatkan/ok) | adakah SDK menyokong 2026-07-28? (Y/N + versi) | keputusan (MIGRATE / REMOVE / LEGACY / KEEP) |
| --- | --- | --- | --- | --- | --- | --- |
| `02-Security/samples/cimd-dcr-auth` | Keselamatan | SDK modular TypeScript | HTTP moden, CIMD, pemeriksaan penerbit, keserasian DCR yang jelas | ok | Y, 2.4.0 | KEEP |
| `03-GettingStarted/01-first-server/solution/{dotnet,java,python,rust,typescript}` | Pelayan pertama | C#, Spring AI, Python, Rust, TypeScript | Penemuan, alat, stdio/HTTP, metadata | ok | Y, 2.4.0 / 2.1.0 dengan Java 2.2.0 / 2.3.0 / 3.12.1 / 2.4.0 | KEEP |
| `03-GettingStarted/02-client/solution/{dotnet,java,python,rust,server,typescript}` | Klien | C#, Java, Python, Rust, TypeScript | Panggilan kalkulator dan penemuan moden | ok | Y, 2.4.0 / 2.2.0 / 2.3.0 / 3.12.1 / 2.4.0 | KEEP |
| `03-GettingStarted/02-client/client_example_{csharp.cs,java.java,python.py,typescript.ts}` | Penyenaraian klien | C#, Java, Python, TypeScript | Contoh klien moden diliputi oleh suite | ok | Y, suite pemilik dipinkan | KEEP |
| `03-GettingStarted/02-client/client_example_rust.rs` | Penyenaraian klien yatim | Rust | Legasi `serve()` dan laluan kalkulator adik-beradik yang tidak wujud | dialih keluar | Y, rmcp 3.12.1 menyokong pengganti | REMOVE: selesai dalam lapisan 2; pendua penyelesaian Rust yang boleh dijalankan |
| `03-GettingStarted/03-llm-client/solution/{dotnet,java,python,rust,typescript}` | Klien model | C#, Java, Python, Rust, TypeScript | Integrasi pembekal langsung dan penghantaran alat | ok | Y, manifest pemilik menggunakan sasaran semasa | KEEP |
| `03-GettingStarted/04-vscode/solution` | VS Code | Konfigurasi hos | Lancarkan kalkulator setempat | ok | Y, pelayan moden yang dirujuk; sokongan hos berasingan | KEEP |
| `03-GettingStarted/05-stdio-server/solution/{dotnet,python}` | Stdio | C#, Python | Pengangkutan setempat moden | ok | Y, 2.4.0 / 2.3.0 | KEEP |
| `03-GettingStarted/05-stdio-server/solution/typescript` | Stdio | TypeScript | Pelayan modular semasa tetapi perihalan pakej sudah lapuk | ok | Y, 2.4.0 | MIGRATE: betulkan label spesifikasi dan sahkan fail boleh laksana. **Selesai dalam lapisan 1:** `package.json` perihalan kini menyatakan 2026-07-28; binaan, wayar stdio mentah dan Inspector 2.17.0 telah disahkan (lihat hasil) |
| `03-GettingStarted/06-http-streaming/solution/{dotnet,python}` | HTTP boleh distrim | C#, Python | Kemajuan khusus permintaan dan panggilan tanpa keadaan | ok | Y, 2.4.0 / 2.3.0 | KEEP |
| `03-GettingStarted/06-http-streaming/solution/java/{calculator-client,calculator-server}` | HTTP boleh distrim | Java/Spring AI | Klien moden, pelayan MODEN, kemajuan | ok | Y, 2.2.0 / Spring AI 2.1.0 | KEEP |
| `03-GettingStarted/06-http-streaming/solution/rust/{calculator-httpclient,calculator-httpserver}` | HTTP boleh distrim | Rust | Penemuan jelas, HTTP tanpa keadaan | ok | Y, 3.12.1 | KEEP |
| `03-GettingStarted/07-aitk/solution` | Tugasan kit alat | Penyenaraian Python | Alat punca kuasa dua kalkulator | ok | Y, penyelesaian Python 2.3.0 yang dirujuk | KEEP |
| `03-GettingStarted/10-advanced/code/{python,typescript}` | Pelayan lanjutan | Python/TypeScript | Skema dan pengendali alat aras rendah | ok | Y, 2.3.0 / 2.4.0 | KEEP |
| `03-GettingStarted/11-simple-auth/code/basic/{python,typescript}` | Pengesahan bearer setempat | Python/TypeScript | Titik akhir moden yang dilindungi | ok | Y, 2.3.0 / 2.4.0 | KEEP |
| `03-GettingStarted/11-simple-auth/code/jwt-lab/{python,typescript}` | Makmal JWT | Pustaka JWT, tiada SDK MCP | Latihan pengesahan token | ok | Y melalui sampel pengesahan moden yang disertakan; tiada kebergantungan MCP kendiri | KEEP |
| `03-GettingStarted/11-simple-auth/solution/{python,typescript}` | Pengesahan berskop | Python/TypeScript | Token akses JWT dan alat moden | ok | Y, 2.3.0 / 2.4.0 | KEEP |
| `03-GettingStarted/14-sampling/code/python` | Permintaan model milik klien | Python | MRTR membenamkan Sampling yang ditamatkan, panggilan balik pembekal, perbandingan LLM langsung | ditamatkan | Y, 2.3.0; bukan pengecualian SDK yang tidak disokong | REMOVE: selesai dalam lapisan 2; pengganti pembekal langsung dan elicitation dipautkan |
| `03-GettingStarted/14-sampling/solution/python` | Penetapan penerangan produk | Python | Muatan Sampling yang sama dan tidak digunakan lagi melalui MRTR | tidak digunakan lagi | Y, 2.3.0 | BUANG: selesai dalam lapisan 2; perkara pembelajaran yang berguna dikekalkan dalam nota pengganti |
| `03-GettingStarted/15-mcp-apps/{assignment/typescript/my-app,code/typescript/my-app,ext-apps/examples/basic-host}` | Apl MCP | TypeScript; ext-apps | Sumber UI, hos berkotak pasir, panggilan alat aplikasi | ok | Y, teras 2.4.0; ext-apps 2.0.4 | KEKALKAN; bezakan nama alat aplikasi daripada RPC teras yang dibuang |
| `03-GettingStarted/15-mcp-apps/code/typescript` | Pelancar Apps | Pembungkus npm | Lancarkan projek anak | ok | Y melalui manifes anak | KEKALKAN |
| `03-GettingStarted/16-foundry-toolbox/python` | Foundry Toolbox | Python/SDK penyedia | Penemuan Toolbox terhadap perkhidmatan luaran | ok | Y, MCP 2.3.0; perkhidmatan langsung belum disahkan | KEKALKAN |
| `03-GettingStarted/samples/{csharp,java/calculator,javascript,python,rust,typescript}` | Kalkulator | Kesemua enam bahasa utama | Alat, penemuan, pengangkutan moden | ok | Y, pin sasaran semasa | KEKALKAN |
| `03-GettingStarted/tests/{dotnet,javascript,python}` | Semakan dikongsi | C#, Node, Python | Tingkah laku moden positif dan penegasan kaedah yang telah dibuang secara negatif | ok | Y, pin sampel pemilik | PINDAHKAN hanya ujian yang terikat pada sampel yang berubah/yang dibuang; kekalkan penegasan negatif |
| `04-PracticalImplementation/samples/csharp/{src/AppHost,src/Calculator,src/ServiceDefaults,tests}` | Penggunaan praktikal | C#/Aspire | HTTP moden dan lalai perkhidmatan | ok | Y, MCP 2.4.0; projek infrastruktur tiada kebergantungan pada MCP | KEKALKAN |
| `04-PracticalImplementation/samples/java/containerapp` | Keselamatan kandungan | Java/LangChain4j | Panggilan alat moden dan penyedia keselamatan luaran | ok | Y, klien moden dikonfigurasikan; penyedia memerlukan kelayakan | KEKALKAN |
| `04-PracticalImplementation/samples/{javascript,typescript,python}` | Pelayan praktikal | JavaScript, TypeScript, Python | Alat moden/sumber/gesaan | ok | Y, 2.4.0 / 2.3.0 | KEKALKAN |
| `04-PracticalImplementation/pagination` | Pemaginan | Python | Penyenaraian terhad dan kursor | ok | Y, suite Python 2.3.0 dikongsi | KEKALKAN |
| `05-AdvancedTopics/samples` dan requirements akar | Suite lanjutan dikongsi | Python | Pemegang eksplisit, pencetusan MRTR, kemajuan, penyedia langsung, pengangkutan baris gilir | ok | Y, 2.3.0 | KEKALKAN; luaskan liputan bahasa secara berasingan |
| `05-AdvancedTopics/mcp-root-contexts` | Konteks eksplisit | Suite Python dikongsi | Argumen eksplisit/sumber dan pemegang yang dibenarkan, bukan keupayaan Roots | ok | Y, 2.3.0 | KEKALKAN: sudah menjadi pengganti yang berguna |
| `05-AdvancedTopics/mcp-sampling` | Penjanaan penyedia langsung | Suite Python dikongsi | API Responses penyedia, bukan Sampling protokol | ok | Y, 2.3.0 | KEKALKAN: pengganti yang disyorkan oleh pendaftaran |
| `05-AdvancedTopics/mcp-oauth2-demo` | OAuth | Java/Spring AI | Pelayan terlindung MODEN | ok | Y, 2.2.0 / 2.1.0 | KEKALKAN |
| `05-AdvancedTopics/web-search-mcp` | Carian web | Suite Python dikongsi | Alat carian dan panggilan penyedia langsung | ok | Y, 2.3.0 | KEKALKAN |
| `05-AdvancedTopics/mcp-foundry-agent-integration` | Penyepaduan ejen | Python/notebook | Jambatan MCP setempat dan sempadan awan | ok | Y, pin 2.3.0 dikongsi; perkhidmatan langsung belum disahkan | KEKALKAN |
| `05-AdvancedTopics/mcp-foundry-toolbox/{python,dotnet/Caller,dotnet/HostedAgent,dotnet/tests}` | Ejen dihoskan | Penyedia/SDK ejen | Kelulusan toolbox luaran dan carian alat | ok | Tiada SDK pelayan MCP langsung; protokol luaran belum disahkan | KEKALKAN, kekalkan catatan tentang versi perkhidmatan secara jelas |
| `06-CommunityContributions/samples/python` | Sumbangan CSV | Python | Alat moden dan input CSV terhad | ok | Y, 2.3.0 | KEKALKAN |
| `07-LessonsfromEarlyAdoption/samples/python` | Senario penerimaan awal | Python | Alat moden dan ujian terasing penyedia | ok | Y, 2.3.0 | KEKALKAN |
| `08-BestPractices/samples/python` | Amalan terbaik | Python | Pengesahan alat, tingkah laku terhad, metadata moden | ok | Y, 2.3.0 | KEKALKAN |
| `08-BestPractices/reliability-sidecars/python` | Sidecar kebolehpercayaan | Python, tiada kebergantungan pada MCP | Percubaan semula dan idempotensi peringkat aplikasi | ok | Tiada SDK wayar; boleh digunakan bersama pelayan moden | KEKALKAN |
| `09-CaseStudy/docs-mcp/solution/python` | Pengambilan dokumentasi | Python | Alat dokumentasi moden dan pelan pembelajaran | ok | Y, 2.3.0 | KEKALKAN |
| `09-CaseStudy/docs-mcp/solution/scenario3` | Dokumen editor | Konfigurasi hos | Pelayan luaran dalam VS Code | ok | Hos luaran/tingkah laku pelayan belum disahkan | KEKALKAN |
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/{lab2/code,lab3/code/weather_mcp,lab4/code/github_mcp_server}` dan pyproject akar | Makmal aliran kerja | Python | Pelayar/cuaca/Alat GitHub, penemuan, kelulusan eksplisit | ok | Y, 2.3.0 | KEKALKAN |
| `11-MCPServerHandsOnLabs/solution` dan requirements-test | Pangkalan data/Makmal RAG | Python | Alat moden, MRTR, panggilan pengelogan protokol yang tidak digunakan lagi | tidak digunakan lagi | Y, 2.3.0 | PINDAHKAN pengeluaran log ke stderr dan kemas kini semakan berkaitan/dokumen. **Selesai dalam lapisan 1:** `sales_summary` log ke stderr melalui `logging`; ujian wayar, lima README makmal dan `VALIDATION.md` dikemas kini (lihat hasil) |
| `00-Introduction`, `01-CoreConcepts`, `02-Security`, `03-GettingStarted`, `04-PracticalImplementation`, `05-AdvancedTopics`, `06-CommunityContributions`, `07-LessonsfromEarlyAdoption`, `08-BestPractices`, `09-CaseStudy`, `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit`, `11-MCPServerHandsOnLabs`, `12-tooling` Prosa pengajaran bahasa Inggeris | Kurikulum | Dokumentasi dan cebisan kod sebaris | Penerangan semasa berserta rujukan sejarah/tentang penamatan penggunaan | ok | Gunakan jadual SDK pemilik untuk cebisan kod | PINDAHKAN cadangan yang masih berbaki/navigasi sahaja; kekalkan amaran yang tepat |
| `01-CoreConcepts/mcp-2026-07-28.md` | Perubahan yang berlaku | Perbandingan sejarah | Sebelum yang disengajakan/selepas contoh wayar | ok | Bukan sampel legasi yang boleh dilaksanakan | KEKALKAN; jangan sekali-kali padam |
| `AUDIT_REPORT.md`, `REMEDIATION_REPORT.md`, `changelog.md` | Bukti sejarah | Dokumentasi | Semakan terdahulu dan batasan yang direkodkan | ok | Bukan sampel yang boleh dijalankan | KEKALKAN sejarah; tambahkan hasil semasa |
| `translations/**`, `translated_images/**` | Kurikulum terjana | Salinan terjana | Rujukan protokol lama, termasuk pelajaran bahasa Inggeris yang telah dibuang | tidak digunakan lagi/rujukan yang dibuang | Jangan membuat kesimpulan tentang sokongan SDK berdasarkan prosa terjemahan | KEKALKAN tanpa perubahan; jana semula daripada sumber bahasa Inggeris yang terjejas |

Tiada sampel LEGASI SDK yang disahkan tidak disokong dalam inventori awal ini.
Jangan tambah sepanduk legasi yang mengelirukan pada SDK yang menyokong moden hanya kerana pelaksanaan gagal
pada mesin ini. Sokongan ciri yang tiada patut disenaraikan dalam jadual jurang.

## Daftar pemadaman

Lapisan 2 memadam fail berikut daripada asas lapisan 1. Laluan di bawah ialah
rekod sejarah, bukan pautan kepada fail yang sudah tiada. Pelajaran terlindung
tentang perubahan dan terjemahan terjana tidak berubah.

| Kawasan yang benar-benar dipadam atau dikekalkan | Sebab | Penggantinya |
| --- | --- | --- |
| PADAM `03-GettingStarted/02-client/client_example_rust.rs` | Kitar hayat legasi; menduplikasi klien Rust moden yang boleh dijalankan dan tiada entri ujian manifes tersendiri/; merujuk pelayan sekeluarga yang tidak wujud | [Penyelesaian Rust moden](../03-GettingStarted/02-client/solution/rust/README.md); pelajaran klien mengekalkan pautan itu dan menambah nota pengganti |
| PADAM `03-GettingStarted/14-sampling/code/python/{.env.example,README.md,client.py,provider.py,requirements.txt,server.py,server_direct_llm.py}` | Pengangkutan MRTR moden tetapi Sampling masih tidak digunakan lagi; perbandingan penyedia langsung menduplikasi pengajaran penjanaan sedia ada | [Klien model penyedia langsung](../03-GettingStarted/03-llm-client/README.md), [penjanaan langsung](../05-AdvancedTopics/mcp-sampling/README.md), dan [pencetusan MRTR](../05-AdvancedTopics/mcp-protocol-features/README.md) |
| PADAM `03-GettingStarted/14-sampling/solution/README.md` dan `solution/python/{.env.example,README.md,client.py,requirements.txt,server.py}` | Tugasan produk mengulangi keupayaan sama yang tidak digunakan lagi dan bergantung pada pembantu penyedia yang dipadam | [Nota pengganti pelajaran](../03-GettingStarted/14-sampling/README.md); tiada tugasan pendua atau pautan sampel masa hadapan yang rosak |
| BUANG bahagian tutorial dan cebisan kod daripada `03-GettingStarted/14-sampling/README.md` | Teks lama tersilap menyatakan bahawa MRTR menjadikan Sampling penggunaan semasa | Nota pengganti ringkas pada laluan sedia ada, dengan pautan kepada penyedia langsung/pencetusan semasa dan penamatan penggunaan normatif/pautan changelog |
| PADAM `03-GettingStarted/tests/python/test_sampling.py`; gantikan hanya semakan perlindungan yang tidak bergantung pada keupayaan | Katalog khusus sampel/semakan penyedia tidak lagi mempunyai sampel pemilik; pemadaman perlindungan sambungan yang tidak berkaitan akan mengurangkan liputan | [Lekapan ujian sahaja untuk pencetusan](../../../03-GettingStarted/tests/python/mrtr_fixture.py), [Regresi MRTR](../../../03-GettingStarted/tests/python/test_mrtr.py), serta ujian sedia ada bagi [penyedia langsung](../../../03-GettingStarted/tests/python/test_llm.py); `test_auth.py` mengekalkan pengikatan subjek yang disahkan |
| Roots tersendiri/Nama folder pelajaran Sampling dalam Modul 05 | Bukan calon pemadaman: kandungan sudah mengajar konteks eksplisit/API langsung | Kekalkan pengganti semasa dan jelaskan nota penamatan penggunaan |
| Alat aplikasi Apps bernama `ping` | Bukan RPC teras yang dibuang; nama biasa `tools/call` ditentukan oleh aplikasi | Kekalkan fungsi Apps; jelaskan atau namakan semula hanya jika perlu untuk mengelakkan kekeliruan |

Sebanyak 15 fail dipadam: penyenaraian Rust, 13 fail kod/dokumentasi
pelajaran 14, dan fail ujian Sampling. Laluan pelajaran kekal sebagai nota ringkas.
Tiada versi SDK berubah; pemadaman dua manifes usang bukan peningkatan versi.

Pembaikan navigasi masuk meliputi akar `README.md`, `study_guide.md`,
`03-GettingStarted/README.md`, pelajaran klien dan pelayan lanjutan, Apps
navigasi, dokumentasi ujian Python dikongsi, dan entri semasa `changelog.md`
audit. Sebutan laluan changelog/kekal sebagai sejarah, bukan
pautan atau arahan aktif. `.github/samples.json` tidak lagi mendaftarkan mana-mana sampel yang dipadam
semakan cebisan dokumentasi tidak lagi menjangkakan pagar kod Python
dalam nota pengganti, dan regresi pemilihan CI menolak akar yang telah ditamatkan.

Integriti sambungan, tamat tempoh, pengikatan pemanggil permintaan/dan main semula yang serupa
kekal diliputi melalui pencetusan SDK sebenar. Lekapan ujian sahaja bukan sampel jurang baharu, sistem kelulusan produksi, atau pengganti untuk lapisan 3.
bukan jurang baharu, sistem kelulusan produksi, atau pengganti untuk lapisan 3.

## Peta kurikulum

Bahasa merujuk kepada sumber yang boleh dijalankan atau cebisan yang ditunjukkan, bukan terjemahan.
Modul 03 biasanya menyokong Python, TypeScript, C#, Java dan Rust; kalkulator JavaScript
juga merupakan contoh utama. Modul 05 kebanyakannya Python serta Java
OAuth dan ejen dihoskan Python/C# Ketiadaan bahasa di bawah bukan kegagalan SDK.

| Modul/pelajaran | Konsep | Bahasa atau bentuk |
| --- | --- | --- |
| 00 Pengenalan; glosari | Hos, klien, pelayan, istilah | Konseptual |
| 01 Konsep teras; perubahan yang berlaku | Alat/sumber/gesaan, metadata, penemuan, perbezaan sejarah | Python, JavaScript, C#, cebisan Java; rajah migrasi |
| 02 Keselamatan; kawalan keselamatan; halaman amalan terbaik dan rujukan pantas | Sempadan kebenaran, suntikan gesaan, kepercayaan, skop | Konsep, sampel CIMD TypeScript |
| 02 Azure Content Safety dan panduan pelaksanaan | Sempadan keselamatan penyedia | Konsep yang dipautkan kepada sampel praktikal |
| 03.01 Pelayan pertama | Alat dan pengangkutan | Python, TypeScript, C#, Java, Rust |
| 03.02 Klien | Penemuan, penyenaraian alat/pemanggilan | Python, TypeScript, C#, Java, Rust |
| 03.03 Klien LLM | Penyepaduan penyedia langsung yang dimiliki klien | Python, TypeScript, C#, Java, Rust |
| 03.04 VS Code | Konfigurasi hos | JSON dan pautan pelayan boleh dijalankan |
| 03.05 Stdio | Pengangkutan proses setempat, disiplin stderr | Python, TypeScript, C# |
| 03.06 HTTP penstriman | HTTP tanpa keadaan, kemajuan mengikut skop permintaan | Python, C#, Java, Rust |
| 03.07 Toolkit | Hos/eksperimen model | Tugasan Python dan panduan hos |
| 03.08 Pengujian | Penegasan wayar dan mock penyedia | Suite Python, Node, C dikongsi#, Java, Rust |
| 03.09 Penggunaan | Penggunaan tanpa keadaan dan kebenaran | Konseptual |
| 03.10 Lanjutan | Alat tahap rendah dan pengesahan | Python, TypeScript |
| 03.11 Pengesahan ringkas | Bearer/token akses JWT, skop | Python, TypeScript |
| 03.12 Hos | Konfigurasi khusus hos | JSON dan panduan |
| 03.13 Inspector | Penemuan alat, pelaksanaan, penyahpepijatan | Arahan Inspector |
| 03.14 Nota pengganti Sampling | Petunjuk kepada penyedia langsung dan pencetusan; tutorial yang tidak digunakan lagi dibuang dalam lapisan 2 | Rujukan sahaja; tiada demo Sampling boleh dijalankan |
| 03.15 Apps | Sumber UI, alat, hos berkotak pasir | TypeScript sahaja |
| 03.16 Foundry Toolbox | Alat toolbox luaran | Python; memerlukan awan |
| 03.17 Teras tanpa keadaan | Penemuan, metadata, pemegang eksplisit, pendengar round-robin, petunjuk cache peribadi | Python, TypeScript, C# |
| 03.18 Input berbilang perjalanan pergi balik | Pencetusan, keputusan pengguna, keadaan terlindung, ID percubaan semula, had main semula | Python, TypeScript, C# |
| 03 Kalkulator | Pelaksanaan alat, ralat, semakan wayar moden | Python, TypeScript, JavaScript, C#, Java, Rust |
| 04 Pelaksanaan praktikal; pemaginan | Alat/sumber/gesaan, keselamatan kandungan, penggunaan, pemaginan | Python, TypeScript, JavaScript, C#, Java; pemaginan dalam Python |
| 05.01 Penyepaduan | Sempadan penyedia | Python dikongsi |
| 05.02 Multimodal | Imej bertip/audio/kandungan teks | Python dikongsi |
| 05.03 OAuth | MCP moden yang dilindungi OAuth | Java/Spring AI |
| 05.04 Konteks eksplisit | Argumen senarai izin, URI sumber, pemegang yang luput | Python dikongsi |
| 05.05 Penghalaan | Penghalaan aplikasi; panduan pengepala | Python dikongsi; tiada get laluan pengepala boleh dijalankan |
| 05.06 Penjanaan langsung | API penyedia langsung, belanjawan, pengendalian kegagalan | Python dikongsi |
| 05.07 Penskalaan | Replika dan keadaan aplikasi | Konseptual; tiada contoh round-robin yang boleh dijalankan |
| 05.08 Keselamatan | Keizinan bagi setiap operasi | Pautan dan panduan Python |
| 05.09 Carian web | Alat berasaskan penyedia | Python |
| 05.10 Penstriman masa nyata | Kemajuan terhad/pembatalan | Python dikongsi; tiada contoh langganan yang boleh dijalankan |
| 05.11 Carian masa nyata | Pertanyaan yang peka konteks | Python dikongsi |
| 05.12 Entra | Identiti dan keizinan | Panduan; sempadan awan |
| 05.13 Penyepaduan ejen Foundry | Jambatan MCP dan pengasingan penyedia | Python/notebook |
| 05.14 Kejuruteraan konteks | Belanjawan konteks dan pemerolehan | Python dikongsi |
| 05.15 Pengangkutan tersuai | Baris gilir dalam proses yang membawa mesej MCP sebenar | Python |
| 05.16 Ciri protokol | Penemuan, pencetusan MRTR, kemajuan, petunjuk cache | Python dikongsi |
| 05.17 Ejen adversarial | Alat dikongsi, peranan penaakulan yang bertentangan | Python dikongsi |
| 05.18 Ejen terhos | Penemuan kotak alat, kelulusan, carian alat | Python, C#; awan diperlukan |
| 06 Komuniti | Reka bentuk sumbangan dan alat CSV terhad | Python |
| 07 Penerimagunaan awal; pelayan Microsoft | Pertukaran senario dan sempadan/perkhidmatan hos | Senario Python dan panduan konseptual |
| 08 Amalan terbaik; sidecar kebolehpercayaan | Pengesahan, percubaan semula, idempotensi, pembatalan | Python |
| 09 Indeks kajian kes | Corak pengeluaran dan perkara yang perlu diberi perhatian | Konseptual |
| 09 Azure DevOps/YouTube | Automasi luaran dan kelulusan penulisan | Konseptual/luaran |
| 09 API Management | Gerbang API kepada alat | Luaran/panduan awan |
| 09 Docs MCP, senario 1-3 | Pemerolehan, rancangan pembelajaran, penyepaduan editor | Konfigurasi Python dan hos |
| 09 Publora | Penerbitan jauh dan keizinan | Panduan perkhidmatan luaran |
| 09 Ejen perjalanan | Orkestrasi ejen | Panduan sampel luaran |
| 10 Makmal 1 | Model dan hos | Konfigurasi kit alat |
| 10 Makmal 2 | Alat pelayar dan klien model | Python |
| 10 Makmal 3 | Pelayan cuaca dan Inspector | Python |
| 10 Makmal 4 | GitHub yang dibenarkan/Automasi VS Code | Python |
| 11.00 Pengenalan | Penyepaduan pangkalan data | Penyelesaian runcit kongsi Python |
| 11.01 Seni bina | Repositori/sempadan penyedia | Penyelesaian runcit kongsi Python |
| 11.02 Keselamatan | Keizinan kedai dan penyewaan | Penyelesaian runcit kongsi Python |
| 11.03 Persediaan | Kebergantungan dan perkhidmatan setempat | Python, SQL, bekas |
| 11.04 Pangkalan data | Skema, keselamatan baris, vektor | SQL |
| 11.05 Pelayan MCP | Kitar hayat moden dan MRTR | Python |
| 11.06 Alat | Pertanyaan runcit terhad | Python |
| 11.07 Carian semantik | Sempadan pembenaman dan pemerolehan | Python, PostgreSQL/pgvector |
| 11.08 Pengujian | Penyepaduan protokol dan pangkalan data | Python |
| 11.09 VS Code | Konfigurasi hos setempat | JSON |
| 11.10 Penggunaan | Sempadan jauh yang dilindungi | Panduan; sampel setempat menggunakan stdio |
| 11.11 Pemantauan | Log dan metrik aplikasi | Python; pengelogan protokol memerlukan migrasi |
| 11.12 Amalan terbaik | Keizinan, pengendalian kegagalan, operasi | Penyelesaian kongsi Python |
| 12 Peralatan; 12.01 Aplikasi Copilot | Persediaan hos dan kelulusan alat | Konfigurasi dan panduan |

## Analisis jurang

P1 ialah pelayan teras/ketepatan klien dan penggantian bahan pengajaran yang telah dibuang.
P2 ialah sambungan pilihan, kedalaman operasi dan kesetaraan bahasa tambahan.
P3 ialah pedagogi tambahan. Laluan yang dicadangkan bukan pautan sehingga wujud.
Carian sumber di seluruh repositori tidak menemui sebarang contoh boleh jalan yang eksplisit untuk `subscriptions/listen`,
`tasks/get`, `tasks/update`, `traceparent`, atau Skema JSON `2020-12` latihan.
Sokongan SDK tersirat tidak sama dengan pelajaran yang mempraktikkan ciri tersebut.

| konsep | diliputi pada masa ini? (di mana) | jurang | sampel yang dicadangkan | modul sasaran | bahasa | keutamaan (P1/P2/P3) |
| --- | --- | --- | --- | --- | --- | --- |
| Permintaan tanpa keadaan dan pemegang eksplisit | [03.17](../03-GettingStarted/17-stateless-core/README.md), ditambah dalam lapisan 3 | Selesai untuk tiga bahasa; ketekalan teragih di luar skop | Storan aplikasi dikongsi, pemegang bakul eksplisit, dua pendengar, tiada kelekatan | 03 | Python, TypeScript, C# | P1 |
| Penemuan dan pemilihan versi | [03.17](../03-GettingStarted/17-stateless-core/README.md), ditambah dalam lapisan 3 | Selesai untuk tiga bahasa; pin tepat Python disahkan dalam CI | Penemuan STDIO sebenar, ralat versi pembukaan yang tidak disokong, pemulihan HTTP, klien SDK moden sahaja | 03 | Python, TypeScript, C# | P1 |
| Pencetusan MRTR | [03.18](../03-GettingStarted/18-multi-round-trip/README.md), ditambah dalam lapisan 3 | Selesai untuk tiga bahasa; pin tepat Python disahkan dalam CI | Input pengguna tidak sensitif, terima/tolak/batal, keadaan terlindung, gema tepat dan ID baharu | 03 | Python, TypeScript, C# | P1 |
| Penggantian Roots | [03.17](../03-GettingStarted/17-stateless-core/README.md), ditambah dalam lapisan 3 | Selesai untuk tiga bahasa | Kunci dokumen yang dibenarkan sebagai argumen biasa; tiada laluan sewenang-wenangnya atau keupayaan Roots | 03 | Python, TypeScript, C# | P1 |
| Penggantian Sampling | Klien penyedia terus dalam 03.03; penjanaan dalam 05.06; [nota penggantian](../03-GettingStarted/14-sampling/README.md) | Selesai melalui penggunaan semula dan konteks input pengguna berbilang bahasa yang baharu/pautan konteks | Tiada sampel muatan Sampling pendua; MRTR tidak membatalkan penyusutan nilai Sampling | 03 dan 05 | Klien Python, TypeScript, C sedia ada#, klien Java, Rust | P1 |
| Langganan perubahan | Prosa dalam pelajaran protokol/penstriman | Tiada strim pilihan yang boleh dijalankan, pengakuan, penandaan pemberitahuan atau pembersihan pemutusan sambungan | `mcp-subscriptions` | 05 | Python, TypeScript, C# selepas pengesahan sumber | P2 |
| Sambungan Tasks | Prosa pelajaran konsep teras dan migrasi | Tiada tugas tahan lama yang boleh dijalankan/dapatkan/kemas kini/kitar hayat pembatalan | `mcp-tasks` dengan rundingan sambungan eksplisit dan ralat terminal | 05 | Python, TypeScript, C# selepas pengesahan sumber; jurang sambungan klien moden Java 2.2 disahkan | P2 |
| Aplikasi MCP | Pelayan TypeScript yang boleh dijalankan/hos dalam 03.15 | Python/C# kesetaraan dan matriks hos | Perluas pelajaran sedia ada, bukan salinan TypeScript yang lain | 03.15 | Python, C# hanya jika API SDK sambungan disahkan | P2 |
| Skop cache dan pengepala penghalaan | [03.17](../03-GettingStarted/17-stateless-core/README.md) pemeriksaan gerbang dan wayar | Ketekalan pengepala/petunjuk peribadi sifar TTL diliputi; pengasingan cache-hit masih ditangguhkan | Tiada pelaksanaan cache atau dakwaan penggunaan semula cache yang telah diuji | 03/05 | Python, TypeScript, C# | P2 |
| OpenTelemetry dan stderr | Pencatat stderr dan prosa pemantauan | Tiada latihan penyebaran konteks surih; runcit masih mengeluarkan log protokol yang tidak digunakan lagi | `mcp-observability`, eksplisit `_meta` konteks serta tangkapan stderr | 05 | Python, TypeScript, C# selepas pengesahan sumber | P2 |
| Pengerasan keizinan | Sampel CIMD TypeScript dan ujian penerbit | Kesetaraan bahasa tambahan; perkhidmatan pengesahan luaran tidak boleh dianggap telah diuji | Perluas pelajaran pengesahan sedia ada dan bukannya menduplikasikannya | 02 | Python, C# selepas sokongan SDK pengesahan disahkan | P2 |
| Skema JSON 2020-12 penuh | Skema terjana biasa | Tiada demonstrasi terfokus tentang `$defs`/`$ref`/komposisi dan output bukan objek | `mcp-json-schema` dengan penyelesaian rujukan setempat sahaja dan had pengesahan | 05 | Python, TypeScript, C# selepas pengesahan sumber | P2 |
| Sebelum/selepas migrasi | Pelajaran 01 tentang perubahan yang dilindungi | Tiada perbezaan migrasi bersebelahan yang boleh dijalankan | Tambah perbezaan beranotasi pada pelajaran sedia ada selepas contoh penggantian dibuktikan | 01 | Python dahulu; jangan hidupkan semula saranan legasi | P3 |

## Pelan pengesahan dan bukti

**Inventori selesai:** imbasan penuh fail terlacak, manifes SDK, peta topik bahasa Inggeris,
perbandingan spesifikasi rasmi dan semakan sokongan nota keluaran.
**Bukti pelaksanaan Lapisan 1:** direkodkan dalam
[Hasil Lapisan 1](#layer-1-outcomes-migration-pr). Sampel yang tidak
diubah oleh lapisan 1 tidak dijalankan semula, dan dakwaan ujian repositori terdahulu bukanlah
bukti terkini.

Penerokaan persekitaran awal hanya menemui pelancar Python Windows Store, tanpa arahan
Node/npm/Java/Maven/Rust dalam PATH, serta pelancar .NET tanpa
SDK terpasang yang dilaporkan. Percubaan inventori Python tidak memulakan proses Python dan
dihentikan; inventori yang selesai menggunakan PowerShell/.NET sebaliknya.
Cuba peruntukan alat terasing selepas kegagalan alat yang tiada dikenal pasti secara konkrit, tanpa
mengubah tetapan mesin kongsi. Jangan salahkan persekitaran ujian atas masa jalan yang tiada atau
melabel sampel sebagai LEGACY secara salah.

Bagi setiap sampel yang diubah/atau baharu, rekodkan: SDK tepat/masa jalan, arahan binaan/dan ujian,
kod keluar, ralat versi protokol, metadata permintaan,/petunjuk cache, `resultType`, ciri yang didedahkannya,
serta hasil Inspector 2.17.0. Anggap amaran penyusutan nilai sebagai kegagalan.
Bagi HTTP mentah, sahkan pengepala yang diwajibkan dan ketiadaan keadaan sesi protokol.
Mock sempadan penyedia hanya dalam ujian; laporkan pemeriksaan penyedia langsung secara berasingan.
Bersihkan setiap proses yang dimulakan untuk pengesahan.

Jalankan pengesahan sasaran pautan setempat dan fragmen merentas bahasa Inggeris dan terjemahan,
dengan mengasingkan kegagalan terjemahan sedia ada daripada regresi. Fail terjemahan
tidak boleh dibaiki secara manual. Ketersediaan pautan luaran ialah semakan rangkaian yang berasingan
; grep Markdown yang hanya menyemak sintaks bukanlah penyemak pautan.
Jangan dakwa tiada pautan rosak selagi mana-mana kategori belum disemak atau masih gagal.

## Hasil Lapisan 1 (PR migrasi)

Tarikh: 2026-12-04. Cawangan `leestott-migrate-samples-mcp-2026-07-28`.

### Perubahan yang dibuat

| Laluan | Perubahan | Sebab |
| --- | --- | --- |
| `11-MCPServerHandsOnLabs/solution/server.py` | `sales_summary` logs `sales_summary row_count=<n>` melalui Python `logging` (stderr) bukannya `ctx.session.send_log_message` | Keupayaan Logging protokol tidak lagi digunakan mulai 2026-07-28; pembantu SDK menghasilkan `MCPDeprecationWarning` (4 amaran dalam larian asas) |
| `11-MCPServerHandsOnLabs/solution/tests/stdio_server.py` | Panggilan `logging.basicConfig(level=logging.INFO)` dalam titik masuk pelayan ujian | Jadikan baris stderr dapat diperhatikan dalam ujian wire |
| `11-MCPServerHandsOnLabs/solution/tests/test_stdio.py` | `wire` fixture menangkap stderr; `test_wire_mrtr_and_stderr_logging` mengesahkan tiada `notifications/message` walaupun terdapat `io.modelcontextprotocol/logLevel: info`, mengesahkan baris stderr, dan mengesahkan percubaan semula tidak menghantar pemberitahuan log | Menggantikan penegasan bahawa pemberitahuan log protokol diterima |
| `11-MCPServerHandsOnLabs/{README.md,01-Architecture,05-MCP-Server,08-Testing,11-Monitoring}/README.md` | Teks pelajaran kini menyatakan bahawa log operator dihantar ke stderr dan pemberitahuan log protokol tidak dikeluarkan; `08-Testing` menunjukkan arahan `-W error` pytest | Pastikan pelajaran bahasa Inggeris selaras dengan kod |
| `11-MCPServerHandsOnLabs/solution/VALIDATION.md` | Baris yang dikemas kini serta subseksyen "pengesahan semula 2026-12-04" | Rekodkan penyimpangan dan bukti |
| `03-GettingStarted/05-stdio-server/solution/typescript/package.json` | `description` menyatakan 2026-07-28 (sepatutnya 2025-11-25) | Label lapuk; kod sudah menggunakan `serveStdio` dengan `legacy: "reject"` |
| `changelog.md` | Entri baharu "4 Disember 2026" | Konvensyen repositori untuk perubahan penting |

### Kenaikan versi SDK

Tiada. Setiap manifes sudah sepadan dengan pin sasaran AGENTS.md (Python `mcp`
2.3.0, TypeScript 2.4.0 dengan penyesuai Node 2.1.2, C# 2.4.0 pada net10.0, SDK Java
2.2.0 dengan Spring AI 2.1.0, `rmcp` 3.12.1, Inspector 2.17.0). Tahap sokongan minimum dalam
jadual SDK di atas dilaporkan secara berasingan dan tiada apa-apa yang diturunkan versinya.

### Titik masuk yang disahkan (semakan statik, tiada perubahan diperlukan)

| Kawasan | Bukti | Hasil |
| --- | --- | --- |
| TypeScript/klien JavaScript | `versionNegotiation` dipinkan pada 2026-07-28 | Moden; tiada perubahan |
| TypeScript/pelayan stdio JavaScript | `serveStdio(..., { legacy: "reject" })` | Moden; tiada perubahan |
| TypeScript/pelayan HTTP JavaScript | `createMcpHandler` pengangkutan bagi setiap permintaan | Moden; tiada perubahan |
| C# | Setiap klien menetapkan `McpClientOptions { ProtocolVersion = "2026-07-28" }`; pelayan HTTP menggunakan `WithHttpTransport(o => o.Stateless = true)` | Moden; tiada perubahan |
| Java | Setiap import ialah `io.modelcontextprotocol.modern.*`; pelayan Spring AI memilih `MODERN` | Moden; tiada perubahan |
| Pelayan stdio Rust (`01-first-server/solution/rust`, `samples/rust`) | Pelayan memanggil `.serve(stdio())` tetapi mengatasi `supported_protocol_versions()` kepada `[V_2026_07_28]` sahaja. Dalam rmcp 3.12.1, `serve_server_with_ct_inner` jawapan `server/discover`, menerima permintaan pertama dengan `_meta`, dan menolak `initialize` kerana `negotiate_protocol_version` tidak menemui versi yang mempunyai jabat tangan. Peringatan inventori tentang `serve()` terpakai pada bahagian klien. | Moden berdasarkan pembacaan sumber; **BELUM DISAHKAN melalui pelaksanaan** (tiada rantai alat Rust diperuntukkan; tiada fail Rust diubah) |
| Python `docs_client.py` | Lalai ialah `PROTOCOL_VERSION` dengan yang sebenar `send_discover`; `--legacy-server` hanya diaktifkan secara pilihan untuk titik akhir luaran yang dinyatakan secara jelas, memaparkan notis stderr dan ditolak untuk demo terbina dalam | Pilihan keserasian yang disengajakan; tiada perubahan |
| Python `ClientSession(*streams)` dalam `05-AdvancedTopics/samples/queue_transport.py` | Dijalankan dengan `python -W error`: penemuan menyenaraikan 2026-07-28, `tools/list` dan `tools/call` berjaya, kod keluar 0 | Moden; tiada perubahan |
| Terasing `client_example_rust.rs`, folder pensampelan lesson-14 | Tidak disentuh | Termasuk dalam lapisan pengalihan keluar |

### Bukti pengesahan

Runtime hos disediakan dalam folder sesi terpencil; tiada persekitaran kongsi
diubah. Python 3.13.17 (pakej NuGet rasmi), Node 26.14.0
(SHA-256 disahkan berbanding yang rasmi `SHASUMS256.txt`) dan npm 11.21.3.

| Pemeriksaan | Perintah (dari direktori yang dinyatakan) | Hasil |
| --- | --- | --- |
| Asas Labs sebelum pembaikan | `pytest -q -W error::DeprecationWarning -W error::mcp.MCPDeprecationWarning` dalam `11-MCPServerHandsOnLabs/solution` | 39 lulus, 1 dilangkau, 4 `MCPDeprecationWarning` daripada `server.py:99` |
| Penapis mengesan kod lama | Perintah yang sama dengan kod lama `server.py` dipulihkan | 4 gagal |
| Labs selepas pembaikan | Perintah yang sama | 39 lulus, 1 dilangkau, tiada amaran (jalan akhir 2026-12-04 16:42 UTC) |
| Pemasangan dan kompilasi Labs (`.github/samples.json`) | `pip check`; `python -m compileall -q .` | Tiada keperluan rosak; kod keluar 0 |
| Binaan stdio TypeScript | `npm ci` kemudian `npm run build` dalam `03-GettingStarted/05-stdio-server/solution/typescript` | Kod keluar 0 |
| Wire stdio TypeScript | JSON-RPC mentah melalui stdio | `server/discover` mengembalikan `resultType: "complete"` dengan `supportedVersions: ["2026-07-28"]`; `tools/list` dan `tools/call` berjaya; `ping` dan `initialize` mengembalikan -32601; stdout mengandungi JSON-RPC sahaja |
| Inspector stdio TypeScript | CLI Inspector 2.17.0, `--protocol-era modern`, `tools/list` dan `tools/call` | Berjaya |
| Sampel pengangkutan baris gilir | `python -W error queue_transport.py` dalam `05-AdvancedTopics/samples` | Kod keluar 0 |
| Lint Markdown | `markdownlint-cli2` pada 7 fail Markdown yang diubah, berbanding dengan asas | 351 dapatan sebelum dan selepas; tiada dapatan baharu (semuanya telah sedia ada, terutamanya MD013/MD022/MD032 dalam `changelog.md` entri lama) |
| Pautan dan fragmen setempat | Skrip pada 7 fail Markdown yang diubah | 80 pautan setempat diperiksa, 0 tiada, 0 fragmen tidak sah |

### Item BELUM DISAHKAN dan penghalang

- **Ujian pangkalan data Labs.** Satu ujian dilangkau kerana `TEST_DATABASE_URL` tidak ditetapkan. Tiada PostgreSQL langsung/atau pgvector tersedia.
- **Setempat `httpx2` pin.** `requirements-test.txt` meminkan 2.17.0; satu-satunya indeks yang boleh dicapai (ialah proksi pakej Microsoft yang lapuk) hanya mencapai 2.16.2 dan `files.pythonhosted.org` gagal melakukan jabat tangan TLS daripada hos ini. Suite Labs setempat dijalankan dengan 2.16.2. Tiada bendera pintasan TLS atau pemasangan global digunakan. **Kemas kini CI huluan yang dilaporkan oleh penyelaras:** [tugas Labs Linux lapisan 1](https://github.com/microsoft/mcp-for-beginners/actions/runs/47380283122/job/145206990877) memasang versi tepat `mcp==2.3.0` dan `httpx2==2.17.0`; `python -m pytest -q` mengembalikan `39 passed, 1 skipped in 3.00s` pada `2026-12-04T16:51:34.6614726Z`. Ini menyelesaikan pelaksanaan Labs luar talian dengan pin tepat dalam CI, bukan batasan cermin setempat.
- **Inspector untuk pelayan Labs.** Tidak dijalankan semula untuk perubahan ini; rekod jalan terdahulu berada dalam `VALIDATION.md`. Ujian wire stdio menguji tingkah laku yang sama.
- **Mod web Inspector.** Inspector 2.17.0 lalai kepada era protokol legasi, jadi pelaksanaan CLI ad hoc terhadap pelayan moden sahaja ditolak melainkan `--protocol-era modern` dihantar. Skrip dan `npm run inspector` README sedia ada tidak diubah; pengguna memilih era moden dalam UI. Direkodkan sebagai pemerhatian sahaja.
- **Pemincangan versi stdio TypeScript.** `serveStdio` meminkan sambungan kepada versi permintaan pertama. Permintaan pertama yang tidak sah `protocolVersion` mengembalikan -32022, tetapi versi lain selepas permintaan pertama yang sah tidak ditolak. Ini sepadan dengan nota migrasi TypeScript SDK 2.4.0 dan bukan kecacatan dalam sampel.
- **Tidak dilaksanakan dalam lapisan 1:** Sampel Java, C# dan Rust (tiada JDK/Maven, .NET SDK atau toolchain Rust disediakan, dan tiada kod tersebut yang berubah), serta suite sampel yang tidak disentuh oleh lapisan 1. Jangan anggap ini sebagai jurang sokongan atau status LEGACY.
- **Garis dasar pautan repositori (dilaporkan oleh penyelaras).** 8,375 fail Markdown yang dijejak dan 36,470 calon sasaran setempat diperiksa, dengan 56 positif palsu kod sebaris ditapis. Sasaran setempat yang tiada: Bahasa Inggeris 0, terjemahan terjana 2,413 (contohnya `translations/ar/01-CoreConcepts/README.md:71` kepada `./mcp-2026-07-28-release-candidate.md`, dan `translations/ar/02-Security/README.md:492` kepada `./mcp-security-best-practices-2025.md`). Semua ini mendahului kerja ini dan tidak boleh disunting secara manual. Pautan HTTP luaran (54,630 kejadian) dan 973 pautan yang mengandungi fragmen tidak diperiksa, jadi dakwaan seluruh repositori "tiada pautan rosak" tidak dibuat.

### Pengecualian grep yang diklasifikasikan

Grep yang menghasilkan sifar padanan secara literal sengaja tidak dibuat. Baki padanan di luar
pelajaran migrasi yang dilindungi ialah:

- Penegasan negatif bahawa `Mcp-Session-Id` tiada: `03-GettingStarted/tests/*`, `02-Security/samples/cimd-dcr-auth/test/server.test.ts`, `05-AdvancedTopics/tests/test_advanced.py`, `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/.../test_protocol.py`, `09-CaseStudy/docs-mcp/.../test_scenarios.py`, serta ujian Java dan Rust.
- `05-AdvancedTopics/tests/test_advanced.py:195`, yang menegaskan bahawa `ping` dan `logging/setLevel` ditolak.
- Teks sejarah atau penerangan `2025-11-25` dalam `01-CoreConcepts/mcp-2026-07-28.md`, `01-CoreConcepts/README.md`, `08-BestPractices/README.md`, `changelog.md`, `AUDIT_REPORT.md` dan `05-AdvancedTopics/mcp-foundry-toolbox/README.md`.
- Lesson-14 `sampling_callback` dan `03-GettingStarted/tests/python/test_sampling.py` wujud dalam lapisan 1; kedua-duanya dialih keluar dalam lapisan 2.
- Semua `translations/` kandungan, yang dijana semula dan bukannya disunting.

### Fail Bahasa Inggeris yang memerlukan penjanaan semula terjemahan

Markdown sahaja yang diterjemahkan. `translations/` tidak diubah suai.

- `11-MCPServerHandsOnLabs/README.md`
- `11-MCPServerHandsOnLabs/01-Architecture/README.md`
- `11-MCPServerHandsOnLabs/05-MCP-Server/README.md`
- `11-MCPServerHandsOnLabs/08-Testing/README.md`
- `11-MCPServerHandsOnLabs/11-Monitoring/README.md`
- `11-MCPServerHandsOnLabs/solution/VALIDATION.md`
- `changelog.md`

Perubahan bukan Markdown (`server.py`, `tests/stdio_server.py`, `tests/test_stdio.py`,
`package.json`) dan laporan kerja ini tidak memerlukan penjanaan semula.

## Hasil lapisan 2 (PR pengalihan keluar)

Tarikh: 2026-12-04. Cawangan `leestott-mcp-invalid-sample-removals`.
Asas: `leestott-migrate-samples-mcp-2026-07-28` pada
`1b97fd49ed6dfffbc6413ac81d1bd95d509f9261`.

Yang [lejar pengalihan keluar](#removal-ledger) merekodkan setiap pemadaman sebenar dan penggantinya.
Tiada peningkatan SDK, sampel kurikulum baharu atau suntingan terjemahan manual.

### Bukti pengesahan untuk pengalihan keluar

Runtime setempat: CPython 3.13.17 terpencil; MCP 2.3.0, pytest 9.2.0,
PyJWT 2.15.1, python-dotenv 1.2.2, OpenAI **3.60.0**, dan httpx2 **2.16.2**.
Versi penyedia ini ialah pengganti diagnostik, bukan pin repositori
OpenAI 3.61.0; lihat batasan di bawah. Tiada manifes diturunkan versinya.
Node 26.14.0 menjalankan pelancar Inspector 2.17.0 cache secara terus, dengan
`MCP_CATALOG_PATH` dihadkan kepada artifak sesi dan bukannya direktori rumah pengguna.
Semua perintah di bawah dijalankan dari akar repositori melainkan dinyatakan sebaliknya.

| Pemeriksaan | Perintah atau bukti | Hasil |
| --- | --- | --- |
| Sambungan tersasar/regresi pengesahan | `python -m pytest -q -W error::DeprecationWarning -W error::mcp.MCPDeprecationWarning 03-GettingStarted/tests/python/test_mrtr.py 03-GettingStarted/tests/python/test_auth.py --tb=short` | 11 lulus dalam 4.20s; tiada amaran |
| Suite Python Modul 03 yang dikekalkan | Bendera amaran yang sama dengan `03-GettingStarted/tests/python 03-GettingStarted/samples/python --tb=short` | 47 lulus dalam 39.72s; stdio SDK sebenar/HTTP, sempadan penyedia langsung dipalsukan, tiada amaran |
| Pengumpulan, kebergantungan, sintaks | `python -m pytest -q --collect-only 03-GettingStarted/tests/python 03-GettingStarted/samples/python`; `python -m pip check`; `python -m compileall -q 03-GettingStarted` | 47 dikumpulkan; tiada keperluan rosak; kod keluar 0 |
| Pemilihan suite dan pendaftaran | `python -m unittest discover -s .github/scripts -p "test_*.py" -v`; `python .github/scripts/samples_ci.py --full --report <session-artifact>` | 51 lulus; 30 akar suite boleh dilaksanakan dipilih; tiada akar sampel yang telah dihentikan |
| Penggantian MRTR semasa yang sedia ada | `python -W error 05-AdvancedTopics/samples/advanced_client.py` | Kod keluar 0; `Protocol: 2026-07-28 complete`, tujuh alat, sumber/hasil gesaan, `beginner brief about weather`, tiga pemerhatian |
| Inspector, lekapan ujian sahaja | `node $Inspector --cli --protocol-era modern --transport stdio --method tools/list $Python 03-GettingStarted/tests/python/mrtr_fixture.py`; ulangi dengan `--method tools/call --tool-name list_records` | Menyenaraikan `record` dan `list_records`; mengembalikan senarai kosong, `isError: false`; kod keluar 0 |
| Inspector, pelayan MRTR yang dikekalkan | Perintah yang sama `tools/list` dengan `05-AdvancedTopics/samples/advanced_server.py` | Tujuh alat semasa; kod keluar 0. Pencetusan interaktif diuji oleh ujian klien SDK/bukan panggilan CLI ini |
| Semua pautan dan sauh setempat Bahasa Inggeris | Baca sahaja `md_link_audit.py --english` daripada sesi lapisan 1, dengan laporan JSON dalam sesi ini | 177 fail Markdown Bahasa Inggeris, 1,696 pautan setempat, 0 sasaran tiada, 0 fragmen tidak sah; 1,061 pautan luaran tidak diambil |
| Sasaran setempat seluruh repositori | Dalam baris penyelaras/audit PowerShell rujukan, selepas pementasan pemadaman | 8,372 fail Markdown, 36,370 calon destinasi setempat, Bahasa Inggeris 0 tiada; terjemahan terjana 2,468 tiada |
| Fail yang dilindungi dan pemadaman | `git diff --cached --exit-code` untuk terjemahan, imej terjemahan, pelajaran perkara yang berubah dan kedua-dua pelajaran penggantian Modul 05; pemeriksaan kewujudan sistem fail bagi semua laluan yang dipadam | Kandungan terlindung tidak berubah; sasaran yang dipadam tiada |

Liputan dikekalkan: hasil sementara `input_required` dan hasil lengkap, penemuan,
petunjuk cache, ralat versi tidak disokong, keupayaan pencetusan yang tiada,
diusik/keadaan tamat tempoh, argumen berubah, penggunaan semula alat yang salah, pengikatan subjek yang disahkan
input diterima/ditolak/input dibatalkan dan main semula yang serupa.
Percubaan semula kebenaran mentah kini menggunakan ID JSON-RPC baharu. Penegasan wire negatif sedia ada
untuk pengepala yang dialih keluar/kekal utuh.

### Batasan yang masih ada bagi pengalihan keluar

- **Lint Markdown tidak bersih.** Lalai `markdownlint-cli2` pada sepuluh
  fail Markdown yang diubah melaporkan 757 dapatan berbanding 747 pada
  asas lapisan 1. Hanya MD013 (panjang baris 80 lajur) muncul pada baris yang ditambah, terutamanya
  jadual bukti/inventori wajib; tiada kegagalan peraturan bukan panjang yang baharu.
  Repositori mengesyorkan panjang yang munasabah, bukan had tegar. Pemformatan sedia ada
  tidak ditulis semula sebagai sebahagian daripada lapisan pengalihan keluar ini.
- **Set kebergantungan setempat yang tepat: BELUM DISAHKAN.** Proksi pakej yang dikonfigurasi
  hanya menyediakan OpenAI sehingga 3.60.0, jadi pemasangan keperluan yang tidak berubah itu
  `openai==3.61.0` gagal. PyPI langsung gagal melakukan jabat tangan TLS ke
  `files.pythonhosted.org`. Jalan ujian 47 menggunakan OpenAI 3.60.0 untuk diagnostik;
  ia tidak mengesahkan pin penyedia yang tepat. Tiada penggantian TLS yang tidak selamat,
  perubahan tetapan mesin kongsi atau perubahan pin repositori digunakan.
- **Terjemahan terjana perlu dijana semula.** 2,468 sasaran setempat yang tiada
  terdiri daripada garis dasar 2,413 sasaran ditambah **55 pautan lapuk baharu**:
  `translations/<language>/03-GettingStarted/02-client/README.md` masih memaut ke
  kepada `../../../../03-GettingStarted/02-client/client_example_rust.rs`.
  Sumber klien Bahasa Inggeris kini menunjuk kepada penyelesaian yang boleh dijalankan. Jana semula
  kesemua 55 padanan dan bukannya menyuntingnya secara manual atau mengekalkan shim kod palsu.
- **Skop pautan.** Audit regex seluruh repositori tidak mengambil 54,491
  calon pautan luaran atau mengesahkan 981 calon yang mengandungi fragmen.
  Audit Bahasa Inggeris yang berasingan mengesahkan fragmen Markdown setempat, bukan semua
  sauh terjemahan atau tapak terpapar sepenuhnya. Bilangan calon berbeza daripada
  audit awal kerana positif palsu kod sebaris ditapis lebih awal.
  Ini bermaksud tiada rujukan setempat Bahasa Inggeris yang rosak, bukannya tiada pautan rosak di seluruh repositori.
- **Runtime sampel yang tidak berubah.** Rust, Java dan C# tidak dijalankan secara setempat;
  SDK yang sepadan tidak dipasang dan sumbernya tidak diubah.
  Panggilan penyedia langsung dan kebenaran awan kekal **BELUM DISAHKAN** tanpa
  kelayakan. Lekapan baharu ini untuk ujian sahaja, bukannya pelajaran baharu yang boleh digunakan.
- **Dakwaan sifar padanan grep literal sengaja tidak dibuat.** Perkataan ciri yang telah dialih keluar
  masih terdapat dalam ujian negatif, rekod sejarah, penjelasan penamatan sokongan,
  pelajaran what's-changed yang dilindungi, terjemahan tidak berubah dan nama
  alat Apps. Pelaksanaan pensampelan aktif pelajaran-14 telah dipadam; nama
  tidak dikaburkan untuk menghasilkan kiraan sifar.

### Sumber bahasa Inggeris untuk penjanaan semula lapisan 2

Jana semula sumber bahasa Inggeris yang diubah ini dalam bahasa terjana yang disenaraikan
di bawah; jangan sunting fail terjemahan secara manual:

- `README.md`
- `study_guide.md`
- `changelog.md`
- `03-GettingStarted/README.md`
- `03-GettingStarted/02-client/README.md`
- `03-GettingStarted/10-advanced/README.md`
- `03-GettingStarted/14-sampling/README.md`
- `03-GettingStarted/15-mcp-apps/README.md`
- `03-GettingStarted/tests/python/README.md`

Selaraskan atau buang salinan terjana lapuk bagi sumber yang dipadam ini
melalui aliran kerja terjemahan:

- `03-GettingStarted/14-sampling/code/python/README.md`
- `03-GettingStarted/14-sampling/solution/README.md`
- `03-GettingStarted/14-sampling/solution/python/README.md`

Laporan kerja ini dan fail konfigurasi/konfigurasi/ujian bukan Markdown tidak
memerlukan penjanaan semula terjemahan. Pautan terjana sedia ada boleh kekal lapuk
sehingga aliran kerja itu dijalankan; PR ini tidak berpura-pura bahawa perkara itu telah diperbetulkan.

### Permintaan pembersihan terjemahan: tersekat

Tindakan susulan meminta pemadaman terjemahan lapuk. Semakan laluan terlacak
menemui **165 fail terjemahan yang benar-benar yatim**: tiga laluan README bahasa Inggeris yang dipadam di atas masing-masing
mempunyai salinan dalam kesemua 55 bahasa terjana.
55 README akar terjemahan pelajaran-14 masih mempunyai sumber bahasa Inggeris (kini
nota pengganti), begitu juga 55 pelajaran klien yang mengandungi pautan Rust
lapuk. 110 fail ini perlu dijana semula, bukannya dipadam seluruhnya.

Aliran kerja Co-op Translator yang didokumenkan tiada dalam cabang ini:
`.github/workflows/` hanya mengandungi `samples-ci.yml`. Senarai aliran kerja aktif repositori
juga tidak mempunyai aliran kerja pembersihan terjemahan. Oleh itu,/pembersihan automatik tidak dapat dijalankan. Tiada suntingan fail terjana secara manual atau
jalan penyelesaian melalui skrip pemadaman digunakan. Penyelenggara repositori perlu memulihkan
proses terjemahan yang diluluskan untuk menyelaraskan 165 fail yatim dan
menjana semula sumber yang terjejas; PR ini tidak mendakwa bahawa perkara itu telah dilakukan.
lapisan 3

## Hasil lapisan 3 (PR ciri)

Tarikh: 2026-12-04. Sampel baharu menggunakan pin sasaran repositori sedia ada dan bukannya
menurunkan versi kepada aras minimum sokongan awal. Tiada terjemahan terjana disunting.

### Sampel teras tanpa keadaan

Ditambah [03.17](../03-GettingStarted/17-stateless-core/README.md) dengan pelayan dan klien SDK Python,
TypeScript dan C. Dua pendengar HTTP bebas# berkongsi stor dalam proses yang terhad; pendengar ketiga memajukan permintaan secara round-robin.
Ini membuktikan pemegang merentas pendengar, bukannya storan tahan lama proses berasingan.
Semua pendengar terhad kepada gelung balik. Kredensial pengajaran awam bukan
pengesahan sebenar, dan
tidak pernah membekalkan pemilik. `clientInfo` tidak pernah membekalkan pemilik.

| Pelaksanaan | Pin baharu | Bukti binaan/dan pelaksanaan | Inspector 2.17.0, STDIO moden |
| --- | --- | --- | --- |
| Python | mcp 2.3.0; uvicorn 0.54.0; httpx2 2.17.0 | Lima ujian lulus pada Python 3.13.17 dengan `-W error`; httpx2 setempat ialah 2.16.2, jadi pengesahan HTTP dengan pin tepat **BELUM DISAHKAN** | `tools/list` dan `tools/call create_basket` lulus dalam persekitaran diagnostik yang sama |
| TypeScript | klien modular/pelayan/teras 2.4.0; penyesuai node 2.1.2; zod 4.6.7; TypeScript 6.0.3 | `npm run build`; lima ujian lulus pada Node 26.14.0 | `tools/list` dan `tools/call create_basket` lulus |
| C# | ModelContextProtocol / AspNetCore 2.4.0; net10.0 | binaan SDK 10.0.404: sifar amaran/ralat; lima ujian lulus | `tools/list` dan `tools/call create_basket` lulus |

Arahan terdapat dalam README setiap bahasa. Pemacu ujian pustaka standard bersama
melaksanakan pelaksanaan SDK sebenar dan merekod trafik HTTP klien SDK sebenar.
Ia mengesahkan penemuan, metadata pada setiap permintaan, pengepala penghalaan yang sepadan
, `complete`, petunjuk senarai alat/TTL sifar yang peribadi, susunan alat yang stabil,
versi tidak disokong (`-32022`), metadata tiada (`-32602`), pengepala bernama
tidak sepadan (`-32020`), sambungan replika silang, penolakan pemilik yang salah, kunci dokumen
yang tidak dibenarkan, penambahan idempoten dan penolakan sempadan HTTP setempat.
Proses STDIO baharu menguji penolakan versi pembukaan secara berasingan.

Semakan mengenal pasti pepijat gerbang TypeScript yang terlindung oleh
penormalan pengepala perakam ujian. Permintaan berketul langsung menghasilkan HTTP 500 sebelum
pembaikan. Gerbang kini membuang pengepala `Transfer-Encoding` masuk
bersama-sama `Content-Length` sebelum memajukan isi yang telah dibuffer dengan `fetch`.
Ujian replika silang bersama menghantar permintaan penciptaan dan sambungan berketul sebenar
secara terus melalui ketiga-tiga gerbang, tanpa perakam.

Pemulihan pin tepat Python gagal terhadap proksi yang dikonfigurasi kerana ia berhenti
pada httpx2 2.16.2. Percubaan semula selamat terhadap PyPI menemui 2.17.0 tetapi jabat tangan TLS
ke files.pythonhosted.org gagal. Pin tidak diturunkan dan pengesahan TLS
tidak dinyahdayakan. CI dengan pin tepat kemudiannya lulus, seperti yang direkodkan di bawah. Log penutupan C Inspector# log penutupan
merangkumi pembatalan langganan automatiknya; arahan keluar dengan kod sifar.
Ini bukan amaran penamatan sokongan atau pelajaran langganan yang telah diuji.

### Sampel berbilang perjalanan pergi balik

Ditambah [03.18](../03-GettingStarted/18-multi-round-trip/README.md) dalam tiga bahasa yang sama
dengan pin SDK/dan masa jalan yang sama. Alat baca sahaja `preview_note` alat
meminta pilihan gaya yang tidak sensitif. Python dan/TypeScript menunjukkan percubaan semula secara jelas;
C# menggunakan pengendali input SDK. Semua klien menunggu keputusan.

| Pelaksanaan | Perlindungan keadaan dan pengendalian keupayaan | Bukti binaan/dan pelaksanaan | Inspector 2.17.0 |
| --- | --- | --- | --- |
| Python | SDK `RequestStateSecurity`, kunci rawak, pemanggil/pengikatan permintaan, TTL sepuluh minit; gerbang keupayaan borang yang jelas | Lima ujian lulus dengan `-W error`; httpx2 2.16.2 setempat bermakna pengesahan tepat 2.17.0 **BELUM DISAHKAN** | Penemuan STDIO moden dan `tools/list` lulus |
| TypeScript | pengekod bertandatangan SDK, kunci rawak, pemanggil/pengikatan kaedah, alat yang disemak/topik, TTL; SDK mengawal setiap permintaan input baharu | Binaan lulus; lima ujian lulus | Penemuan STDIO moden dan `tools/list` lulus |
| C# | Perlindungan data sementara terhad masa, pemanggil/kaedah/alat/pengikatan topik; pengecualian keupayaan yang jelas | Binaan: sifar amaran/ralat; lima ujian lulus | Penemuan STDIO moden dan `tools/list` lulus |

Liputan merangkumi hasil mentah `input_required` dan `complete` keputusan, ketiadaan/berasaskan URL sahaja
keupayaan borang, semakan keupayaan semasa meminta semula, terima/tolak/batal,
gaya tidak sah, jawapan tiada, keadaan diubah suai, tamat tempoh, topik pemanggil berbeza dan/main semula yang
selamat bagi pratonton baca sahaja. Klien SDK sebenar diuji melalui
STDIO dan HTTP, termasuk tolak/batal/input tidak dikenali. Trafik HTTP yang direkodkan
membuktikan ID percubaan semula yang baharu, gema keadaan yang tepat, argumen yang tidak berubah,
`inputResponses`keupayaan borang, metadata dan pengepala penghalaan.
Pelaksanaan Inspector hanya membuktikan penemuan, **bukan** penyelesaian interaktif.

Python dan C# menolak ketiadaan keupayaan borang pada setiap panggilan alat. TypeScript
mengawal permintaan input baharu; hasil lengkap selepas jawapan sedia ada tidak
memerlukan semakan keupayaan input yang lain. Tiada bahasa menganggap integriti keadaan sebagai
penguatkuasaan penggunaan sekali sahaja. Token TypeScript ditandatangani, bukan disulitkan. Semua kunci
setempat kepada proses; tiada identiti produksi, stor nonce tahan lama, perkhidmatan kunci teragih
atau pembekal luaran yang didakwa telah diuji.

### Jurang yang masih ada dan sempadan pengesahan

- Pelaksanaan P1 dan kesetaraan bahasa utama tersedia. Pelaksanaan kebergantungan tepat Python
  kekal sebagai halangan persekitaran setempat, bukannya jurang SDK;
  CI Linux dengan pin tepat untuk kedua-dua sampel Python baharu kemudiannya lulus.
  CI Linux lapisan 2 memasang mcp 2.3.0 secara berasingan dan meluluskan 47 ujian bersama
  ([jalankan 47383895934](https://github.com/microsoft/mcp-for-beginners/actions/runs/47383895934));
  yang bukan bukti bagi sampel baharu ini atau httpx2 2.17.0.
- P2: langganan, Tasks, propagasi OpenTelemetry, latihan JSON Schema lanjutan,
  pengasingan cache-hit dan bahasa pengesahan Apps tambahan/ditangguhkan. Contoh Apps TypeScript sedia ada
  tidak diduplikasi./tidak diduplikasi.
  Had sambungan klien moden Java 2.2 kekal sebagai jurang nota keluaran yang
  telah dikenal pasti secara berasingan; tiada dakwaan SDK tidak disokong yang baharu dibuat kesimpulannya.
- Kedua-dua keluarga didaftarkan dalam mekanisme CI sampel sedia ada. Perubahan
  pemacu bersama memilih kesemua enam sampel; ujian khusus pelajaran memilih
  tiga varian bahasa yang sepadan. Suit pemilih lulus 53 ujian.
- Kesemua lapan README baharu lulus markdownlint-cli2 0.24.2 dengan MD013 dilumpuhkan
  kerana repositori ini tidak menetapkan had baris yang ketat. Dokumentasi kebergantungan
  `node_modules` dikecualikan.
- Sasaran setempat bahasa Inggeris dan fragmen tajuk disemak secara berasingan daripada
  URL luaran dan terjemahan terjana. Audit sumber berperingkat menyemak
  185 fail bahasa Inggeris dan 1,748 pautan setempat: sifar sasaran hilang dan sifar
  fragmen tidak sah; 1,087 pautan luaran tidak diambil. Ketersediaan HTTP luaran dan
  pembaikan terjemahan terjana kekal **BELUM DISAHKAN** di sini; halangan pembersihan lapisan 2
  masih terpakai. Tiada dakwaan bahawa seluruh repositori mempunyai sifar pautan rosak dibuat.
- Audit corak fail terlacak yang diulang masih menemui penjelasan sejarah,
  ujian negatif, kandungan keserasian sedia ada dan terjemahan terjana.
  Pelayan baharu tidak melaksanakan operasi yang telah dibuang; pengesahan ketiadaan dalam
  pemacu bersama adalah disengajakan. Inventori sejarah tidak dipadam untuk
  menghasilkan keputusan padanan sifar secara literal.

### Tindakan susulan keselamatan

Triage isu terbuka tidak menemui sebarang isu terbuka biasa yang melaporkan kecacatan keselamatan.
Amaran Dependabot 1599/1601 mengenal pasti `python-dotenv==1.2.1` dalam penyelesaian klien model Python
dan pengesahan berskop. Komit berasingan mempin kedua-duanya kepada 1.2.2,
keluaran tampalan pertama bagi
[GHSA-mf9w-mj56-hr94 / CVE-2026-28684](https://github.com/advisories/GHSA-mf9w-mj56-hr94).
Enam ujian terfokus bagi klien model dan/pengesahan lulus dengan amaran dianggap sebagai ralat.
Sampel ini memuatkan fail dotenv; penggunaan API penulisan semula yang terjejas dalam nasihat
tidak ditemui, jadi keboleheksploitan sampel tidak didakwa.

Semakan langsung GitHub melaporkan 1599/1601 masih terbuka sehingga pembaikan ini sampai ke cabang lalai
dan diimbas semula. Amaran 1602/1603 kini telah diperbaiki selepas pemadaman pelajaran-14
sampai ke main; 1310 sudah diperbaiki. Tiada amaran ditolak secara manual.

Pemulihan npm terakhir turut mendedahkan dua nasihat transitif `cross-spawn` dalam
kedua-dua fail kunci TypeScript baharu: kritikal
[GHSA-ghv9-86vm-4v8m](https://github.com/advisories/GHSA-ghv9-86vm-4v8m)
dan tinggi [GHSA-m6qr-m48x-3xhh](https://github.com/advisories/GHSA-m6qr-m48x-3xhh).
Kedua-duanya menjejaskan versi 7.0.6 yang diselesaikan dan ditampal dalam 7.1.0. Klien sampel
melancarkan boleh laku yang ditetapkan dan bukannya menerima arahan sewenang-wenangnya; dapatan
kebergantungan ini bukan dakwaan tentang eksploitasi sampel yang terbukti.

Cermin npm yang dikonfigurasi tidak mempunyai 7.1.0 dan TLS terus kepada pendaftar npm gagal.
Mengikut konvensyen lesson-3.05 sedia ada, kedua-dua manifes baharu kini menggantikan
`cross-spawn` dengan arkib keluaran huluan 7.1.0 pada komit tidak berubah
`515dc55a97592a3d96745b8ed47d084baff00f1f`. Tag keluaran beranotasi disemak
melalui GitHub; tag itu tidak disahkan GPG. npm menjana entri kunci dan
nilai integriti SHA-512, dan `npm ci` mengesahkan arkib tersebut. `npm ls cross-spawn`
hanya melaporkan 7.1.0 dalam setiap sampel. Kedua-dua binaan dan kesemua sepuluh ujian TypeScript
lulus sekali lagi. Pin SDK MCP tidak berubah.

Audit npm `npm audit --json` seterusnya gagal dengan HTTP 429 pada proksi audit yang dikonfigurasi
had kadar. Audit pendua bagi sampel kedua tidak dicuba selepas had kadar
itu. Oleh itu, audit npm penuh yang baharu **BELUM DISAHKAN**, bukan dakwaan sifar kelemahan
; julat dua nasihat khusus dan versi huluan bertampal telah
disahkan secara berasingan dengan GitHub.

### Bukti CI selepas membuka PR ciri

[Jalankan 47389520063](https://github.com/microsoft/mcp-for-beginners/actions/runs/47389520063)
berjaya diselesaikan pada revisi `271314b463f09e460101b68ab10130c1373491f5`,
sebelum tindakan susulan cross-spawn yang berasingan. Keenam-enam tugas sampel baharu lulus.
Tugas stateless Python `145239511138` memasang `httpx2==2.17.0` dan meluluskan
lima ujian dalam 5.978s; tugas MRTR `145239511018` memasang pin tepat yang sama dan
meluluskan lima ujian dalam 9.536s. Ini menyelesaikan pelaksanaan dengan pin tepat bagi sumber Python
yang tidak berubah itu tanpa menyembunyikan had cermin setempat.
Tugas Python bersama `145239515462` memasang dotenv 1.2.2 dan meluluskan 47 ujian.
Perubahan TypeScript seterusnya yang hanya melibatkan kebergantungan dibina semula dan diuji semula
secara setempat; pelaksanaan CI yang lebih awal ini bukan bukti bagi fail kunci akhir mereka.

### Sumber bahasa Inggeris untuk penjanaan semula lapisan 3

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

Laporan kerja dan kod/konfigurasi/fail ujian tidak memerlukan terjemahan.
Lapisan penyingkiran telah digabungkan melalui PR 1353; PR ciri menyasarkan main
tanpa melakukan rebase atau memasukkan semula pemadaman tersebut.

## Pengasingan PR dan penjanaan semula terjemahan

1. `chore(samples): migrate to MCP spec 2026-07-28`: inventori ini, baki
   migrasi, ujian yang bergantung padanya/dokumen dan bukti pengesahan sebenar.
2. `chore(content): remove samples invalid under MCP 2026-07-28`: skop yang diluluskan
   penyingkiran, nota penggantian, pautan dan pendaftaran suite; senaraikan sebabnya.
3. `feat(samples): add MCP 2026-07-28 samples`: sampel P1 dahulu, satu komit bagi setiap
   sampel baharu, kesetaraan bahasa yang boleh dijalankan, kemudian P2 hanya jika disokong dan disahkan.

Setiap PR mesti menyertakan jadual yang berkaitan, perubahan versi sebenar (termasuk
"none" jika pin sudah sepadan), bukti pelaksanaan, jurang yang belum diselesaikan dan
fail bahasa Inggeris yang tepat yang memerlukan penjanaan semula terjemahan.
PR kemudian bergantung pada lapisan sebelumnya; jangan masukkan kandungan baharu sebelum
lapisan penyingkiran disemak. Jangan gabungkan mana-mana PR secara automatik.

Senarai sumber bahasa Inggeris sebenar bagi Lapisan 1 terdapat di bawah
[Hasil Lapisan 1](#english-files-needing-translation-regeneration); bagi Lapisan 2
senarainya terdapat di bawah [Hasil Lapisan 2](#english-sources-for-layer-2-regeneration).
Lapisan 3 mesti menambah `git diff --name-only` senarainya sendiri. Bahasa yang terjana dan sepadan ialah:
ar, bg, bn, cs, da, de, el, en, es, et, fa, fi, fr, he, hi, hr,
hu, id, it, ja, km, kn, ko, lt, ml, mr, ms, my, ne, nl, no, pa, pcm, pl, pt-BR,
pt-PT, ro, ru, sk, sl, sr, sv, sw, ta, te, th, tl, tr, uk, ur, vi, zh-CN,
zh-HK, zh-MO, zh-TW.

Penjanaan semula mungkin juga diperlukan untuk migrasi bahasa Inggeris yang mendahului petikan ini:
2,896 terjemahan sepadan masih mengandungi istilah protokol. Angka itu ialah
penanda inventori, bukan bukti bahawa semua terjemahan tersebut salah.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan perkhidmatan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Walaupun kami berusaha untuk ketepatan, sila ambil maklum bahawa terjemahan automatik mungkin mengandungi kesilapan atau ketidaktepatan. Dokumen asal dalam bahasa asalnya harus dianggap sebagai sumber yang sahih. Untuk maklumat penting, terjemahan oleh manusia profesional adalah disyorkan. Kami tidak bertanggungjawab terhadap sebarang salah faham atau salah tafsir yang timbul daripada penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->