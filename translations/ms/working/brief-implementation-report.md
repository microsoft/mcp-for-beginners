# Ringkasan jurang pengeluaran: laporan pelaksanaan

Pelajaran ini menyasarkan [Spesifikasi MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Tarikh laporan:** 2026-12-05.
**Ringkasan:** "MCP untuk Pemula: perkara yang belum dibincangkan oleh kursus semasa tentang pengeluaran",
diaudit pada `063e064` berdasarkan semakan stabil 2026-07-28.
**Asas cabang:** `063e06425d9eebc2074ab2c85810ecd13ea32140`.
**Skop:** Sumber bahasa Inggeris dalam modul 00–12, dokumen akar dan CI. Tiada fail di bawah
`translations/` atau `translated_images/` telah disunting.

> [!NOTE]
> Laporan ini menggantikan pernyataan jurang terbuka dalam
> [inventori migrasi 2026-07-28](mcp-2026-07-28-migration.md) apabila kedua-duanya
> bercanggah. Inventori itu dikekalkan tanpa perubahan sebagai rekod audit bertarikh.

## Cara membaca hasil

**Gerbang klien/pelayan kini telah dilaksanakan.** Penyelarasan pelan
pada 5 Disember mendapati bahawa gerbang asal hanya menguji pelayan. Susulan
menambah kesemua 32 senario klien huluan yang diwajibkan serta klien negatif, dengan
bukti yang dikekalkan. Kesemua 36 baris matriks berstatus OK mengikut kriteria/fixture
pengajaran di bawah, bukannya pensijilan kesediaan pengeluaran. Lima kegagalan
pelayan kanonik telah dibaiki; **29 kekal dinyatakan secara jelas sebagai belum
dilaksanakan dalam skop pelajaran**.

- **Diuji** bermaksud ujian yang disertakan menguji tingkah laku tersebut dan lulus dalam
  persekitaran di bawah.
- **Diajar** bermaksud pelajaran menerangkan peraturan itu, tetapi tiada contoh kursus yang mempunyai
  permukaan boleh laksana untuknya. Sebabnya dinyatakan.
- **BELUM DISAHKAN** bermaksud semakan yang tidak dijalankan, berserta sebabnya.
- Status OK dalam matriks jurang bermaksud tindakan yang disyorkan dalam ringkasan telah
  dilaksanakan dan fixture atau ujiannya lulus. Ini bukan pensijilan bagi setiap
  pelaksanaan dalam kursus.

## Persekitaran

| Alat | Versi yang digunakan | Sasaran repositori |
| --- | --- | --- |
| Python | 3.13.14 | 3.13.17 (tidak tersedia pada mesin binaan; BELUM DISAHKAN pada tampalan tepat) |
| `mcp` (SDK Python) | 2.3.0 | 2.3.0 |
| pytest | 9.2.0 | 9.2.0 |
| Node.js | 26.14.0 | 26.14.0 |
| SDK .NET | 10.0.404 | 10.0.404 |
| `ModelContextProtocol` (C#) | 2.4.1 | 2.4.1 |
| Java (Temurin) / Maven | 25.0.5.1 / 3.9.11 | 25.0.5.1+2 |
| Rust (`rustc`, `cargo`) / `rmcp` | 1.100.1 / 3.12.1 | 1.100.1 / 3.12.1 |
| Pematuhan huluan | `@modelcontextprotocol/conformance@0.2.0-alpha.12` pada `c37eec8` | Lihat [pin pematuhan](#open-decisions-and-defaults) |

Semua larian setempat dilakukan pada Windows 11. Pemulihan pakej menggunakan cermin dalaman, maka
pemulihan npm atau PyPI awam BELUM DISAHKAN.

Persekitaran setempat di atas berbeza daripada
[larian GitHub Actions yang diperhatikan](#observed-github-actions).
[Pemerhatian jauh bertarikh](../03-GettingStarted/20-migrate-legacy-peer/remote-observations/README.md)
menggunakan klien Python yang sama, tanpa kelayakan atau panggilan alat.

## Penghasilan semula Seksyen 10

| Perintah | Hasil |
| --- | --- |
| `python ./03-GettingStarted/17-stateless-core/test_protocol.py -- python ./03-GettingStarted/17-stateless-core/solution/python/server.py` | 5 ujian OK, termasuk penerimaan Origin localhost/127.0.0.1 dan penolakan Origin luaran |
| `python ./03-GettingStarted/18-multi-round-trip/test_protocol.py -- python ./03-GettingStarted/18-multi-round-trip/solution/python/server.py` | 5 ujian OK |
| `python -m pytest -q -p no:cacheprovider ./03-GettingStarted/samples/python/test_calculator.py ./03-GettingStarted/tests/python/test_mrtr.py` | 8 lulus |
| `python -m pytest -q -p no:cacheprovider ./03-GettingStarted/tests/python/test_protocol.py` | 18 lulus |
| `python -m pytest -q -p no:cacheprovider ./06-CommunityContributions/samples/python/test_csv_server.py` | 6 lulus |

Kelima-lima perintah dijalankan semula pada 5 Disember selepas perubahan pemerhatian jauh.
Selepas perubahan Origin gelung balik, ujian protokol 3.17 dan kedua-dua
larian pelayan huluan dijalankan semula: pelayan pelajaran mempunyai 29 kegagalan diketahui, 0 luar jangka dan 0 lapuk dalam garis dasar,
manakala fixture rujukan lulus kesemua 37 senario yang diwajibkan tanpa garis dasar. Suite migrasi lanjutan juga lulus secara berasingan
sebanyak **25 ujian,
21 subujian**; ; lima ujian pemerhatiannya hanya menggunakan gelung balik atau bingkai beku.

Probe kesediaan HTTP 3.18 tidak lagi tamat masa pada larian pertama yang bermula tanpa cache. Pembaikan
terdapat dalam [`readiness.py`](../../../03-GettingStarted/18-multi-round-trip/readiness.py);
tiada penegasan yang dilonggarkan.

### Suite CI sampel dan bahasa

Pelaksana sampel ialah [`samples_ci.py`](../../../.github/scripts/samples_ci.py), dipacu
oleh [`samples.json`](../../../.github/samples.json). Ujian unitnya sendiri lulus (55 OK,
termasuk pemilihan suite migrasi luar talian apabila tangkapan jauh berubah).
Ini ialah hasil bagi setiap suite, bukannya kadar lulus seluruh kursus.

| Ekosistem | Hasil | Tidak dijalankan, dan sebabnya |
| --- | --- | --- |
| npm (TypeScript) | Lulus | Tiada |
| pip (Python) | Lulus | `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit` BELUM DISAHKAN (memerlukan hos AI Toolkit). Perintah suite Modul 05 lulus (33 lulus), tetapi pemasangan CI BELUM DISAHKAN kerana cermin ketinggalan `openai==3.61.0`, pin Dependabot huluan |
| NuGet (.NET) | Lulus | Tiada |
| Maven (Java) | Lulus | Tiada |
| Cargo (Rust) | Lulus | `03-llm-client` dan `06-http-streaming` pelayan HTTP memerlukan pengkompil C untuk `ring`/`aws-lc-sys`; BELUM DISAHKAN pada mesin ini |
| Pematuhan huluan | Larian susulan setempat: 32 senario klien yang diwajibkan lulus (402 semakan); 37 senario pelayan fixture yang diwajibkan lulus; kedua-dua kawalan negatif gagal tepat seperti yang dijangka; pelayan kanonik mempunyai 29 kegagalan diketahui, 0 luar jangka, 0 kegagalan lapuk | GitHub Actions terdahulu pada `def2bac38` hanya merangkumi pelayan dan 34 kegagalan kanonik; ia tidak mengesahkan susulan |

Perintah `pytest` dalam `05-AdvancedTopics` dahulunya mengumpulkan folder makmal
secara rekursif, yang menyebabkan `client.py` dan `server.py` nama bertindih.
[`05-AdvancedTopics/pytest.ini`](../../../05-AdvancedTopics/pytest.ini) kini mengehadkannya
kepada suite modul, sejajar dengan perintah CI. Makmal mengekalkan perintahnya sendiri.
`unittest` perintah.

### GitHub Actions yang diperhatikan

Larian [pematuhan](https://github.com/microsoft/mcp-for-beginners/actions/runs/47464520711)
berjaya diselesaikan pada **2026-12-05 pada 01:58:02 UTC** untuk
`def2bac38bfe60a1c4e59e6d28f708eaef134846`. Lognya menunjukkan:

- Pelayan kanonik: 34 kegagalan diketahui dalam garis dasar, 0 luar jangka, 0 lapuk.
- Pelayan fixture: tiada semakan wajib yang gagal.
- Fixture negatif: kod keluar 1 tepat pada tiga semakan versi yang dijangka.

Larian [CI sampel](https://github.com/microsoft/mcp-for-beginners/actions/runs/47464520813)
bagi semakan yang sama berjaya diselesaikan pada **2026-12-05 pada 02:08:12 UTC**:
kesemua **58 kerja** berjaya (pemilihan serta 57 kerja sampel). Ini merangkumi
ujian pengesahan TypeScript, pemacu wire, Python/kontrak .NET dan suite Java/Rust.
Aliran kerja berjalan pada `ubuntu-24.04`; lima kerja bahasa pelajaran 3.20, termasuk
ujian pemerhatian jauh luar talian yang baharu, lulus. Ini ialah hasil kerja aliran kerja,
bukannya kadar lulus kes ujian seluruh kursus.

Larian ini menggantikan bukti terdahulu pada `da9ffd081`, termasuk catatan laporan
terdahulu tentang pengesahan Linux yang belum selesai. Ia hanya mengesahkan semakan yang dinyatakan;
kerja yang beratur atau kelulusan semakan terdahulu tidak mengesahkan komit yang lebih baharu.

### Susulan pematuhan, 5 Disember

Gerbang klien [yang baharu](../.github/conformance/README.md#sdk-client-and-negative-client)
tidak mempunyai garis dasar kegagalan. Kesemua 32 senario yang diwajibkan lulus, termasuk kes negatif penerbit,
peningkatan skop, metadata, pencerminan pengepala dan MRTR.
Tujuh senario maklumat tambahan dinyatakan secara jelas sebagai tidak disokong oleh pemacu ini,
dan kegagalan hulunya dikekalkan secara berasingan.

Klien metadata tiada hanya gagal pada
`request-metadata:sep-2575-client-populates-meta`. Tujuh ujian pelaksana meliputi
hasil yang tiada, kelulusan luar jangka dan kegagalan yang salah. Dua ujian gerbang sebenar
meliputi aliran langganan yang dibaiki dan metadata identiti. Kesemua lima perintah §10
mengekalkan bilangan lulus yang direkodkan selepas perubahan.

Garis dasar kanonik berkurang daripada 34 kepada 29 selepas membaiki respons listen
berbuffer, menambah metadata versi replika dan membenarkan Origin gelung balik sahaja
dalam port bahasa HTTP 3.17.
Setiap entri yang tinggal dilabelkan `not implemented in lesson scope`;
contoh bakul dua alat tidak mendedahkan keupayaan fixture huluan tersebut.
Secara berasingan, fixture rujukan penuh lulus kesemua 37 senario pelayan yang diwajibkan
tanpa garis dasar. Hasil fixture itu bukan pensijilan bagi sampel pelajaran.

Mock klien yang dipinkan `json-schema-ref-no-deref` memerlukan kitar hayat lama dipilih secara
jelas. Kelulusannya membuktikan pengendalian yang selamat, `$ref` bukan sokongan wire Julai. Pemacu merekodkan pengecualian itu bersama bukti wire yang lain.
Pemacu merekodkan pengecualian itu bersama bukti wire yang lain.

## Matriks jurang yang dikemas kini

Setiap baris mengekalkan perkataan ringkasan bagi kawasan tersebut. Nombor baris dalam ringkasan merujuk
kepada komit yang diaudit.

| Kawasan spesifikasi | Dahulu | Kini | Bukti | Baki atau penghalang |
| --- | --- | --- | --- | --- |
| Sampul permintaan moden dan ralat versi | OK | OK | Sampul beranotasi dalam [pelayan pertama](../03-GettingStarted/01-first-server/README.md); [`test_protocol.py`](../../../03-GettingStarted/17-stateless-core/test_protocol.py) semakan `-32022` dengan `supported`/`requested` | Tiada |
| Perlukah klien membuat penemuan dahulu? | TIDAK BETUL | OK | [Inspector](../03-GettingStarted/13-mcp-inspector/README.md) kini menyatakan "klien ini membuat penemuan dahulu" dan menunjukkan dua permintaan pertama yang sah; [`test_transcript.py`](../../../03-GettingStarted/17-stateless-core/test_transcript.py) menghantar `tools/list` sebagai permintaan moden pertama dalam lima bahasa | Tiada |
| Medan identiti berbanding pengesahan | TIDAK KONSISTEN | OK | [Keselamatan](../02-Security/README.md) dan [Konsep Teras](../01-CoreConcepts/README.md) bersetuju: identiti ialah SHOULD dan konvensyen sampel. [`test_gateway.py`](../../../05-AdvancedTopics/mcp-gateway-policy/solution/python/test_gateway.py) `test_identity_comes_from_token_not_client_info_or_headers` | Tiada |
| Keserasian stdio dan sandaran | CETEK | OK | Rakan setara beku dalam [pelajaran 3.20](../03-GettingStarted/20-migrate-legacy-peer/README.md); [`test_migration.py`](../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/test_migration.py) (25 ujian, termasuk perlindungan pemerhatian jauh) serta port TypeScript, C#, Rust dan Java. Ralat kebenaran diasingkan daripada sandaran | Pemerhatian jauh tidak mengesahkan sokongan hos pada bulan Julai |
| Tiada sesi; pemegang yang dikeluarkan pelayan | OK | OK | Ungkapan "tiket tuntutan" dalam [3.17](../03-GettingStarted/17-stateless-core/README.md); pemegang pemanggil A ditolak untuk pemanggil B dalam [`test_advanced.py`](../../../05-AdvancedTopics/tests/test_advanced.py) | Tiada |
| Pengepala HTTP wajib dan GET usang | OK | OK | Kes pengepala negatif digunakan semula dalam [`test_gateway.py`](../../../05-AdvancedTopics/mcp-gateway-policy/solution/python/test_gateway.py), termasuk `test_tools_list_without_mcp_name_passes` | Tiada |
| Pencerminan parameter tersuai dan dasar gerbang | CETEK | OK | [Makmal gerbang](../05-AdvancedTopics/mcp-gateway-policy/README.md): beranotasi tanpa rahsia `region`, sah/anotasi tidak sah, badan tidak sepadan; Python (44 ujian) dan [TypeScript](../../../05-AdvancedTopics/mcp-gateway-policy/solution/typescript/test/gateway.test.ts) (27) | Dasar APIM pilihan tidak digunakan pada gerbang langsung (BELUM DISAHKAN; tiada sumber berbayar) |
| Respons SSE digugurkan, percubaan semula | CETEK | OK | Ujian respons yang digugurkan oleh gerbang (ID permintaan baharu tidak mengulangi penulisan); [`test_subscriptions.py`](../../../03-GettingStarted/19-subscriptions/solution/python/test_subscriptions.py); [jejak masa nyata](../../../05-AdvancedTopics/mcp-realtimestreaming/traces/test_traces.py) | Jejak masa nyata menggunakan pengangkutan dalam memori |
| Langganan berbanding pemberitahuan permintaan | CETEK | OK | [Pelajaran 3.19](../03-GettingStarted/19-subscriptions/README.md): pengakuan, penapis, ID langganan, putuskan dan dengar semula, `test_graceful_close_then_relisten_and_refetch`; [perakam wire](../../../03-GettingStarted/19-subscriptions/solution/python/wire_recorder.py) | Python sahaja |
| Medan cache dan susunan alat yang stabil | OK | OK | semakan 3.17; [`test_tool_design.py`](../../../08-BestPractices/tool-design/solution/python/test_tool_design.py) | Tiada |
| Cache peribadi, penomboran, ekonomi cache prompt | CETEK | OK | [Makmal caching](../04-PracticalImplementation/caching/README.md); [`test_caching.py`](../../../04-PracticalImplementation/samples/python/tests/test_caching.py) (13: kiraan sejuk/panas/luput, kursor berbeza, pertukaran pemanggil, satu `listChanged` pembatalan cache, MRTR tidak pernah dicache, kestabilan awalan prompt diukur secara berasingan); [Port TypeScript](../../../04-PracticalImplementation/caching/typescript/test/cache.test.ts) (8) | Kestabilan awalan prompt diukur dalam bait, bukan cache hit penyedia |
| Ralat sumber dan julat terpelihara | OK | OK | Rujukan pantas ralat dalam [panduan 2026-07-28](../01-CoreConcepts/mcp-2026-07-28.md) merangkumi `-32021`, pelayan lama `-32002` dan julat terpelihara | Tiada |
| Kaedah yang dialih keluar dan Logging yang tidak digunakan lagi | OK | OK | Nota aras log pada kad rujukan; `ping` dan `logging/setLevel` pulangan `404` dengan `-32601` dalam [`test_advanced.py`](../../../05-AdvancedTopics/tests/test_advanced.py) | Tiada |
| Perambatan surihan pada hop MCP | CETEK | OK | W3C `traceparent`/`tracestate`/`baggage` penegasan dalam ujian get laluan; surihan berkorelasi merentasi dua proses dalam [`test_two_replicas.py`](../../../11-MCPServerHandsOnLabs/10-Deployment/two-replicas/solution/python/test_two_replicas.py) | Tiada bahagian belakang pengeksport dijalankan |
| MRTR dan `resultType` | OK | OK | [`test_result_type.py`](../../../03-GettingStarted/18-multi-round-trip/solution/python/test_result_type.py) menolak nilai yang tidak diketahui dan mengehadkan "tiada bermaksud lengkap" kepada rakan terdahulu | Tiada |
| Pencetusan mod URL | CETEK | OK | [`test_url_mode.py`](../../../03-GettingStarted/18-multi-round-trip/solution/python/test_url_mode.py) (22): destinasi tepat, persetujuan, tiada pramuat, tiada rahsia dalam bingkai, cuba semula untuk hasil, tiada `elicitation/complete`; kesetaraan Java [`UrlClientTest`](../../../03-GettingStarted/18-multi-round-trip/solution/java/src/test/java/com/microsoft/mcp/sample/mrtr/UrlClientTest.java) | Tiada pelayar dilancarkan; destinasi ialah lekapan gelung balik |
| Roots/Sampling sebagai konsep keserasian | OK | OK | [3.14](../03-GettingStarted/14-sampling/README.md) mengekalkan URL dan ubah hala; [5.4](../05-AdvancedTopics/mcp-root-contexts/README.md) mendahulukan argumen yang dinyatakan secara jelas; [5.6](../05-AdvancedTopics/mcp-sampling/README.md) ialah "Panggil model secara langsung" | Tiada |
| Rundingan sambungan generik | CETEK | OK | Permintaan yang sama dengan dan tanpa sambungan dalam [`test_tasks.py`](../../../05-AdvancedTopics/mcp-tasks/solution/python/test_tasks.py) dan [`test_events.py`](../../../05-AdvancedTopics/mcp-beta-extensions/solution/python/test_events.py); sandaran ketidakupayaan EMA | Tiada |
| Dasar keluaran sambungan | LAPUK | OK | Eksperimental, Beta dan Stabil, serta sokongan pakej berbanding wayar berbanding hos, dalam [panduan 2026-07-28](../01-CoreConcepts/mcp-2026-07-28.md) | Tiada |
| Async Tasks | CETEK | OK | [makmal Tasks](../05-AdvancedTopics/mcp-tasks/README.md): pilihan ikut serta, tugas serta-merta berbanding tugas, mula semula, pengundian dengan jitter, `tasks/update`, hasil terminal, niat pembatalan, pemanggil yang salah; Python (21 ujian) dan C# [`SelfTest.cs`](../../../05-AdvancedTopics/mcp-tasks/solution/csharp/SelfTest.cs) | Spesifikasi Tasks dipinkan pada `ext-tasks@cc9aaac`; tiada makmal Tasks TypeScript atau Rust |
| MCP Apps | OK | OK | Perbandingan hos tanpa UI dalam [3.15](../03-GettingStarted/15-mcp-apps/README.md) | Tiada |
| Pengesahan terurus perusahaan dan sambungan M2M | TIADA | OK | [pilihan elektif perusahaan](../05-AdvancedTopics/mcp-enterprise-auth/README.md): tujuh transkrip HTTP, Python (33 ujian) dan TypeScript (13); tiga khalayak berbeza, penolakan khalayak yang salah dan sandaran ketidakupayaan | Penerbit setempat sahaja: Entra dan Okta sebenar, penegasan SAML dan lekapan `server/discover` TIDAK DISAHKAN |
| Skills, Server Cards, Events | TIADA | OK | [Halaman perbandingan](../06-CommunityContributions/discover-vs-trust/extensions-comparison.md) dengan peringkat dan tarikh; satu pilihan elektif terkawal dalam [`mcp-beta-extensions`](../05-AdvancedTopics/mcp-beta-extensions/README.md) (17 ujian); semakan kad dan kemahiran dalam [`test_discover_vs_trust.py`](../../../06-CommunityContributions/discover-vs-trust/solution/python/test_discover_vs_trust.py) | Skills diuji pada bahagian hos sahaja |
| OAuth, metadata sumber, CIMD/DCR | OK | OK | Urutan pendaftaran dinyatakan dalam [Keselamatan](../02-Security/README.md); ujian sandaran DCR dikekalkan | Tiada |
| Semakan kekeliruan RFC 9207 | OK | OK | Pelajaran ini memautkan `flow.test.ts` kes dan menamakan tiga penerbit | Tiada |
| Skop dan peningkatan tahap | CETEK | OK | Gabungan skop, percubaan semula terkawal, penolakan mengekalkan akses sedia ada: ujian peningkatan tahap get laluan | Tiada aliran pelayar PKCE (TIDAK DISAHKAN) |
| Token muat terus dan penemuan penerbit berasaskan laluan | CETEK | OK | Urutan penemuan penerbit berlaluan dan token segar semula yang ditolak dalam ujian perusahaan; kedua-duanya tidak meluaskan akses | Tiada |
| Laluan terus token, wakil, SSRF, pencurian pemegang | OK | OK | "Rampasan pemegang keadaan" untuk titik akhir moden dalam [Keselamatan](../02-Security/README.md) | Tiada |
| Keracunan alat, output alat yang disuntik, rantaian bekalan | CETEK | OK | Pintu pagar luar talian dalam [discover-vs-trust](../06-CommunityContributions/discover-vs-trust/README.md): perihalan yang berubah memerlukan kelulusan baharu, output kekal sebagai data; semakan reka bentuk alat | Tiada |
| Pendaftaran/penemuan/penerbitan | CETEK | OK | Setempat `server.json` disahkan berbanding skema yang dipinkan; identiti pakej dan ruang nama diselaraskan; tiada penyerahan awam | Tiada |
| Inspector, kontrak dan regresi | CETEK | OK | [`conformance.yml`](../../../.github/workflows/conformance.yml) kini merangkumi 32 senario klien SDK wajib dan 37 senario pelayan lekapan wajib, rekod wayar yang dikekalkan dan kawalan negatif kegagalan tepat bagi kedua-dua peranan; [hasil susulan](#conformance-follow-up-december-5) | Pelayan kanonik mengekalkan 29 semakan berlabel `not implemented in lesson scope`; keputusan bersih lekapan tidak mengesahkannya. Satu mock klien huluan dinyatakan secara jelas sebagai legasi; tujuh senario maklumat tidak disokong oleh pemacu ini. Inspector 2.17.0 kekal TIDAK DISAHKAN |
| Penskalaan keluar, tanpa pelayan dan kos/latensi | CETEK | OK | [Makmal dua replika](../11-MCPServerHandsOnLabs/10-Deployment/two-replicas/README.md): proses berasingan, storan kongsi, replika yang dikitar semula, latensi dan surihan berkorelasi (7 ujian) | Penggunaan ACA ialah pilihan elektif, tidak dijalankan (TIDAK DISAHKAN; berbayar) |
| Reka bentuk alat dan hasil berstruktur | CETEK | OK | [Reka bentuk alat](../08-BestPractices/tool-design/README.md) (37 ujian): output tatasusunan dan skalar, kegagalan skema, komposisi terkawal, setempat sahaja `$ref` | Pilihan alat model menggunakan stub deterministik, bukan model langsung |
| Kursor penomboran halaman kosong | OK | OK | Kursor kosong dan kursor yang digugurkan diuji secara berasingan dalam [`test_pagination.py`](../../../04-PracticalImplementation/samples/python/tests/test_pagination.py) | Tiada |
| Migrasi merentas bahasa | TIDAK KONSISTEN | OK | Satu [transkrip wayar kongsi](../../../03-GettingStarted/17-stateless-core/wire-transcript.json); [kad](../../../03-GettingStarted/20-migrate-legacy-peer/cards) bagi setiap bahasa; [matriks keupayaan](../03-GettingStarted/20-migrate-legacy-peer/capability-matrix.md) dengan [tangkapan Learn bertarikh](../03-GettingStarted/20-migrate-legacy-peer/remote-observations/README.md) dan prob moden yang dijangka tidak disokong | Go dan Ruby hanyalah nota rujukan; semakan Foundry terhos kekal TIDAK DISAHKAN |
| Panduan penyumbang dan kesegaran bukti | LAPUK | OK | [AGENTS.md](../AGENTS.md) menggunakan 00–12, baris C# 2.4.1 dan peraturan penggantian yang jelas | Tiada |

## Liputan senarai semak normatif

| Item senarai semak | Pelajaran | Ujian | Keputusan |
| --- | --- | --- | --- |
| M1 Tiada sesi; pemegang bukan kebenaran | [3.17](../03-GettingStarted/17-stateless-core/README.md), [Keselamatan](../02-Security/README.md) | [`test_advanced.py`](../../../05-AdvancedTopics/tests/test_advanced.py) (pemanggil B dinafikan pemegang pemanggil A); [`test_protocol.py`](../../../03-GettingStarted/17-stateless-core/test_protocol.py) | Diuji |
| M2 Tiada initialize; setiap permintaan `_meta`; `-32022` | [3.17](../03-GettingStarted/17-stateless-core/README.md), [pelayan pertama](../03-GettingStarted/01-first-server/README.md) | [`test_protocol.py`](../../../03-GettingStarted/17-stateless-core/test_protocol.py); [`test_transcript.py`](../../../03-GettingStarted/17-stateless-core/test_transcript.py) | Diuji |
| M3 `server/discover`; peraturan prob stdio | [3.20](../03-GettingStarted/20-migrate-legacy-peer/README.md), [3.13](../03-GettingStarted/13-mcp-inspector/README.md) | [`test_migration.py`](../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/test_migration.py) dan port | Diuji |
| M4 `subscriptions/listen` | [3.19](../03-GettingStarted/19-subscriptions/README.md) | [`test_subscriptions.py`](../../../03-GettingStarted/19-subscriptions/solution/python/test_subscriptions.py) | Diuji (Python) |
| M5 Tiada `ping`/`logging/setLevel`; setiap permintaan `logLevel` | [panduan 2026-07-28](../01-CoreConcepts/mcp-2026-07-28.md) | [`test_advanced.py`](../../../05-AdvancedTopics/tests/test_advanced.py); [`test_protocol.py`](../../../03-GettingStarted/tests/python/test_protocol.py) | Diuji |
| M6 Tasks ikut serta; dapatkan/kemas kini/batal | [makmal Tasks](../05-AdvancedTopics/mcp-tasks/README.md) | [`test_tasks.py`](../../../05-AdvancedTopics/mcp-tasks/solution/python/test_tasks.py); [`SelfTest.cs`](../../../05-AdvancedTopics/mcp-tasks/solution/csharp/SelfTest.cs) | Diuji |
| M7 MRTR `input_required`, ID baharu, keadaan terikat legap | [3.18](../03-GettingStarted/18-multi-round-trip/README.md) | [`test_protocol.py`](../../../03-GettingStarted/18-multi-round-trip/test_protocol.py); [`test_mrtr.py`](../../../03-GettingStarted/tests/python/test_mrtr.py) | Diuji |
| M8 `resultType`; yang tidak diketahui ditolak; ketiadaan hanya untuk rakan lama | [3.18](../03-GettingStarted/18-multi-round-trip/README.md) | [`test_result_type.py`](../../../03-GettingStarted/18-multi-round-trip/solution/python/test_result_type.py) | Diuji |
| M9 Tiada penyambungan semula SSE; ID baharu; keselamatan main semula pada aras aplikasi | [makmal get laluan](../05-AdvancedTopics/mcp-gateway-policy/README.md), [sidecar](../08-BestPractices/reliability-sidecars/README.md) | [`test_gateway.py`](../../../05-AdvancedTopics/mcp-gateway-policy/solution/python/test_gateway.py); [`test_subscriptions.py`](../../../03-GettingStarted/19-subscriptions/solution/python/test_subscriptions.py) | Diuji |
| m1 Rundingan sambungan | [makmal Tasks](../05-AdvancedTopics/mcp-tasks/README.md), [pilihan elektif Beta](../05-AdvancedTopics/mcp-beta-extensions/README.md) | [`test_tasks.py`](../../../05-AdvancedTopics/mcp-tasks/solution/python/test_tasks.py); [`test_events.py`](../../../05-AdvancedTopics/mcp-beta-extensions/solution/python/test_events.py) | Diuji |
| m2 Kunci surihan W3C dalam `_meta` | [makmal get laluan](../05-AdvancedTopics/mcp-gateway-policy/README.md), [dua replika](../11-MCPServerHandsOnLabs/10-Deployment/two-replicas/README.md) | [`test_gateway.py`](../../../05-AdvancedTopics/mcp-gateway-policy/solution/python/test_gateway.py); [`test_two_replicas.py`](../../../11-MCPServerHandsOnLabs/10-Deployment/two-replicas/solution/python/test_two_replicas.py) | Diuji |
| m3 Deterministik `tools/list` urutan | [3.17](../03-GettingStarted/17-stateless-core/README.md) | [`test_protocol.py`](../../../03-GettingStarted/17-stateless-core/test_protocol.py) | Diuji |
| m4 `Mcp-Method`, `Mcp-Name`, `Mcp-Param-*`; `400`/`-32020`; bukan kelayakan | [makmal get laluan](../05-AdvancedTopics/mcp-gateway-policy/README.md) | [`test_gateway.py`](../../../05-AdvancedTopics/mcp-gateway-policy/solution/python/test_gateway.py); [`gateway.test.ts`](../../../05-AdvancedTopics/mcp-gateway-policy/solution/typescript/test/gateway.test.ts) | Diuji |
| m5 `ttlMs`/`cacheScope`; cache peribadi; TTL bukan pengundian | [makmal caching](../04-PracticalImplementation/caching/README.md) | [`test_caching.py`](../../../04-PracticalImplementation/samples/python/tests/test_caching.py); [`cache.test.ts`](../../../04-PracticalImplementation/caching/typescript/test/cache.test.ts) | Diuji |
| m6 Sumber tiada `-32602`; terima yang lama `-32002` | [panduan 2026-07-28](../01-CoreConcepts/mcp-2026-07-28.md) | [`test_protocol.py`](../../../03-GettingStarted/tests/python/test_protocol.py); [`test_migration.py`](../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/test_migration.py) | `-32602` diuji; menerima `-32002` diajar (tiada lekapan pelayan sumber lama) |
| m7 RFC 9207 `iss` | [Keselamatan](../02-Security/README.md) | `02-Security/samples/cimd-dcr-auth/test/flow.test.ts`; ujian perusahaan | Diuji |
| m8 DCR `application_type` | [Keselamatan](../02-Security/README.md), [transkrip perusahaan 07](../05-AdvancedTopics/mcp-enterprise-auth/transcripts/07-client-registration.md) | `cimd-dcr-auth` Ujian DCR; [`test_enterprise_auth.py`](../../../05-AdvancedTopics/mcp-enterprise-auth/solution/python/test_enterprise_auth.py) | Diuji |
| m9 Kelayakan dikunci mengikut penerbit | [Keselamatan](../02-Security/README.md) | `flow.test.ts`; ujian Python dan TypeScript perusahaan | Diuji |
| m10 JSON Schema 2020-12; sebarang nilai JSON; tiada rangkaian `$ref`; komposisi terhad | [Reka bentuk alat](../08-BestPractices/tool-design/README.md) | [`test_tool_design.py`](../../../08-BestPractices/tool-design/solution/python/test_tool_design.py); ujian skema output 3.20 | Diuji |
| m11 Tidak `elicitation/complete`; mod URL untuk input sensitif | [3.18](../03-GettingStarted/18-multi-round-trip/README.md) | [`test_url_mode.py`](../../../03-GettingStarted/18-multi-round-trip/solution/python/test_url_mode.py) | Diuji |
| m12 Peruntukan ralat | [panduan 2026-07-28](../01-CoreConcepts/mcp-2026-07-28.md) | `-32020` gerbang, `-32021` Tugas, `-32022` 3.17 | Diuji; "jangan sekali-kali keluarkan `-32002` atau `-32042`" diajar |
| D1 Akar, Pensampelan, Pengelogan protokol | [3.14](../03-GettingStarted/14-sampling/README.md), [5.4](../05-AdvancedTopics/mcp-root-contexts/README.md), [5.6](../05-AdvancedTopics/mcp-sampling/README.md) | Penggantian diuji: penolakan pemegang secara jelas dalam `test_advanced.py`; bagi setiap permintaan `logLevel` dalam [`test_protocol.py`](../../../03-GettingStarted/tests/python/test_protocol.py) | Penggantian diuji; tarikh kelayakan 2027-07-28 diajar, bukan janji penghapusan |
| D2 HTTP+SSE lama | [panduan 2026-07-28](../01-CoreConcepts/mcp-2026-07-28.md) | bare warisan `404` dalam `05-AdvancedTopics/tests/conftest.py` | Diuji |
| D3 Pensampelan `includeContext` | [5.6](../05-AdvancedTopics/mcp-sampling/README.md) | Tiada | Diajar: tiada sampel semasa menghantar Sampling |
| D4 Keserasian DCR sahaja | [Keselamatan](../02-Security/README.md) | Ujian sandaran DCR dikekalkan | Diuji |
| Had angka PR 2710 | [panduan 2026-07-28](../01-CoreConcepts/mcp-2026-07-28.md) | Tiada | Diajar: pembaikan penjana skema tanpa permukaan masa jalan |
| Kitar hayat SEP-2596, proses SEP-1850 | [panduan 2026-07-28](../01-CoreConcepts/mcp-2026-07-28.md) | Tiada | Diajar sebagai proses, bukan RPC |
| Token muat semula SEP-2207 | [Pilihan perusahaan](../05-AdvancedTopics/mcp-enterprise-auth/README.md) | Ujian token muat semula ditolak | Diuji |
| Pengumpulan skop SEP-2350 | [Makmal gateway](../05-AdvancedTopics/mcp-gateway-policy/README.md) | Ujian peningkatan tahap | Diuji |
| Urutan metadata AS SEP-2351 | [Pilihan perusahaan](../05-AdvancedTopics/mcp-enterprise-auth/README.md) | Ujian pengeluar dengan laluan | Diuji |
| Senarai PR 2463 = set yang dibenarkan, boleh jadi kosong | [panduan 2026-07-28](../01-CoreConcepts/mcp-2026-07-28.md), [makmal caching](../04-PracticalImplementation/caching/README.md) | Pertukaran pemanggil dalam `test_caching.py` | Diajar; senarai bagi setiap pemanggil diuji, tetapi senarai kosong yang dibenarkan tidak diuji |
| Penomboran halaman: kursor kosong, satu skop, jitter/undur semula | [Penomboran halaman](../04-PracticalImplementation/pagination/README.md) | [`test_pagination.py`](../../../04-PracticalImplementation/samples/python/tests/test_pagination.py); `test_poll_delay_adds_bounded_jitter_and_backs_off_without_a_suggestion` | Diuji |
| Pembatalan dan pembingkaian HTTP | [Ciri protokol](../05-AdvancedTopics/mcp-protocol-features/README.md) | `test_http_request_contract_and_boundary` (`404` + `-32601`, `202` kosong) | Diuji |
| Kekal aktif SSE, `X-Accel-Buffering: no` | [Ciri protokol](../05-AdvancedTopics/mcp-protocol-features/README.md) | `test_progress_commits_an_unbuffered_sse_response_and_plain_results_stay_json` | Diuji |
| Jangka hayat stdio, penutupan, keunikan ID permintaan | [3.18](../03-GettingStarted/18-multi-round-trip/README.md), [masa nyata](../05-AdvancedTopics/mcp-realtimestreaming/README.md) | ujian penutupan stdin; ujian ID permintaan dalam [`test_traces.py`](../../../05-AdvancedTopics/mcp-realtimestreaming/traces/test_traces.py) | Diuji |
| Tiada rahsia dalam borang; Roots tidak menguatkuasakan; pelengkapan dihadkan kepada 100 | [3.18](../03-GettingStarted/18-multi-round-trip/README.md), [5.4](../05-AdvancedTopics/mcp-root-contexts/README.md) | Ujian rahsia dalam bingkai dalam `test_url_mode.py` | Borang diuji; had 100 diajar (tiada sampel kursus melaksanakan pelengkapan) |
| SEP-2484 ialah gerbang SEP | [README Pematuhan](../.github/conformance/README.md) | Tiada | Diajar |
| Sambungan: Apps (Stabil) | [3.15](../03-GettingStarted/15-mcp-apps/README.md) | Projek hos Apps sedia ada | Diajar dengan perbandingan hos tanpa UI |
| Sambungan: EMA, Kelayakan Klien (Stabil) | [Pilihan perusahaan](../05-AdvancedTopics/mcp-enterprise-auth/README.md) | [`test_enterprise_auth.py`](../../../05-AdvancedTopics/mcp-enterprise-auth/solution/python/test_enterprise_auth.py) | Diuji (pengeluar setempat) |
| Sambungan: Tasks (Beta) | [Makmal Tasks](../05-AdvancedTopics/mcp-tasks/README.md) | `Mcp-Name` ialah ID tugas; pembatalan bukan penyempurnaan | Diuji |
| Sambungan: Skills, Server Cards, Events (Beta) | [Halaman perbandingan](../06-CommunityContributions/discover-vs-trust/extensions-comparison.md) | `test_discover_vs_trust.py`; `test_events.py` | Diuji (pilihan) |
| Sambungan: Eksperimen | [Halaman perbandingan](../06-CommunityContributions/discover-vs-trust/extensions-comparison.md) | Tiada | Diajar: kunci semakan, pilihan sahaja |

## Ringkasan perubahan

| Bahagian ringkas | Item | Perubahan | Fail | Ujian | Hasil |
| --- | --- | --- | --- | --- | --- |
| §1, §6.1 | Jurang 1: caching peribadi | Klien cache dua prinsipal; satu `listChanged` pembatalan; MRTR tidak pernah dicache | [`caching/`](../04-PracticalImplementation/caching/README.md) | `test_caching.py` (13), `cache.test.ts` (8) | Lulus |
| §1, §6.2 | Jurang 2: dengar dan pulihkan | Pelajaran 3.19 dengan dua strim yang dirakam, dengar semula dan kunci operasi | [`19-subscriptions/`](../03-GettingStarted/19-subscriptions/README.md) | `test_subscriptions.py` (14) | Lulus |
| §1, §6.3 | Jurang 3: Tasks berkekalan | Makmal Tasks dalam Python dan C# (Pakej Tasks 2.4.1) | [`mcp-tasks/`](../05-AdvancedTopics/mcp-tasks/README.md) | `test_tasks.py` (21), `SelfTest.cs` | Lulus |
| §1, §6.5 | Jurang 4: gateway | `x-mcp-header` pencerminan, dasar yang disahkan, peningkatan tahap dan jejak W3C | [`mcp-gateway-policy/`](../05-AdvancedTopics/mcp-gateway-policy/README.md) | Python 44, TypeScript 27 | Lulus |
| §1, §6.7 | Jurang 5: gerbang migrasi | Pelajaran 3.20 dengan rakan setara beku dalam lima bahasa | [`20-migrate-legacy-peer/`](../03-GettingStarted/20-migrate-legacy-peer/README.md) | Python 25; TypeScript 30; C# 7; Rust 13; Java 19 | Lulus |
| §2 | Kad migrasi SDK | Kad TypeScript, Python, C#, Rust dan Java; Go/nota rujukan Ruby; nota peringkat dan perkakasan | [`cards/`](../../../03-GettingStarted/20-migrate-legacy-peer/cards) | Suit pelajaran 3.20 | Lulus |
| §2, §4 | C# 2.4.1 | Pin dialihkan daripada 2.4.0 selepas larian regresi; pakej Tasks ditambah | `.csproj` fail di bawah modul 03–05 | Suit NuGet | Lulus |
| §3 | Baris matriks jurang | Kesemua 36 baris kini OK dengan nota baki | Lihat [matriks jurang](#updated-gap-matrix) | Seperti disenaraikan | Lulus |
| §4 | Pemeriksaan kesediaan 3.18 | Pemeriksaan menunggu respons sebenar; tiada penegasan dilonggarkan | [`readiness.py`](../../../03-GettingStarted/18-multi-round-trip/readiness.py) | larian §10 | Lulus |
| §4 | Kesetaraan Java dan Rust | Java 3.17 teras sahaja/fixture 3.18 dan port rakan setara lama Java 3.20; Rust 3.17 dengan pilihan Discover | `17-stateless-core/solution/{java,rust}`, `18-multi-round-trip/solution/java`, `20-migrate-legacy-peer/solution/java` | Suit Maven dan Cargo | Lulus |
| §4 | Peringatan tentang hos | Halaman Foundry menyatakan bahawa semakan titik akhir yang dihoskan tidak disahkan | [`16-foundry-toolbox`](../03-GettingStarted/16-foundry-toolbox/README.md), [`mcp-foundry-toolbox`](../05-AdvancedTopics/mcp-foundry-toolbox/README.md) | Tiada (prosa) | Selesai |
| §5 | 3.14, 5.4, 5.6, 3.2, 3.13 | Label navigasi lama dihentikan, URL dikekalkan; ayat kitar hayat ditulis semula | README pelajaran | Tiada (prosa) | Selesai |
| §5 | Masa nyata dan proses sampingan | "Tanya lagi kemudian", "beritahu saya apabila berubah", "beritahu saya perkembangannya" secara bersebelahan, satu jejak kegagalan bagi setiap satu | [`traces/`](../../../05-AdvancedTopics/mcp-realtimestreaming/traces/test_traces.py) | `test_traces.py` (20) | Lulus |
| §6.4 | Persetujuan mod URL | Mod borang berbanding URL, destinasi tepat, persetujuan, tiada pramuat, cuba semula untuk hasil | `18-multi-round-trip/solution/{python,java}` | `test_url_mode.py` (22), `UrlClientTest` | Lulus |
| §6.6 | Discover bukan kepercayaan | Registry, Server Cards, `server/discover` dan `tools/list` dibandingkan; setempat `server.json` | [`discover-vs-trust/`](../06-CommunityContributions/discover-vs-trust/README.md) | `test_discover_vs_trust.py` (37) | Lulus |
| §6.8 | Pilihan perusahaan | Delegasi pengguna, M2M, EMA ID-JAG, tiga khalayak, sandaran | [`mcp-enterprise-auth/`](../05-AdvancedTopics/mcp-enterprise-auth/README.md) | Python 33, TypeScript 13 | Lulus |
| §6.9 | Dua replika | Proses berasingan, stor kongsi, replika kitar semula, kependaman dan jejak | [`two-replicas/`](../11-MCPServerHandsOnLabs/10-Deployment/two-replicas/README.md) | `test_two_replicas.py` (7) | Lulus; ACA TIDAK DISAHKAN |
| §3 | Reka bentuk alat | Hasil berstruktur dan keselamatan skema | [`tool-design/`](../08-BestPractices/tool-design/README.md) | `test_tool_design.py` (37) | Lulus |
| §3 | Sambungan beta | Perbandingan berlabel peringkat dan satu pilihan Events | [`mcp-beta-extensions/`](../05-AdvancedTopics/mcp-beta-extensions/README.md) | `test_events.py` (17) | Lulus |
| §3, §7 | Gerbang pematuhan | Suit klien dan pelayan yang dipinkan; kawalan negatif; penstriman/identiti/pembaikan asal dalam pelayan kanonik | [`conformance.yml`](../../../.github/workflows/conformance.yml), [`client.py`](../../../.github/conformance/client.py), [gateway](../../../03-GettingStarted/17-stateless-core/solution/python/server.py) | 32 senario klien, 37 senario pelayan fixture, kedua-dua kawalan negatif dan ujian regresi gateway | Fixture lulus dengan baik; sampel pelajaran mengekalkan 29 pemeriksaan asas dengan skop yang dinyatakan secara jelas |
| §7 Kemudian | Pemerhatian jauh bertarikh | Merakam pemeriksaan discovery bulan Julai yang ditolak dan sambungan warisan yang dipilih secara berasingan, yang merundingkan 2025-06-18; tiada kelayakan atau panggilan alat | [`remote-observations/`](../03-GettingStarted/20-migrate-legacy-peer/remote-observations/README.md), [`observe_learn.py`](../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/observe_learn.py) | Lima `RemoteObservationTests` dalam suit migrasi 25 ujian; rakan setara setempat dan bingkai yang dikekalkan sahaja | Lulus; tiada dakwaan sokongan jauh pada bulan Julai |
| §8 | Liputan | Setiap item senarai semak dipetakan | Lihat [liputan](#coverage-of-the-normative-checklist) | Seperti disenaraikan | Selesai |
| §0.7 | Panduan penyumbang | Skop 00–12, jadual SDK bertarikh, peraturan penggantian | [AGENTS.md](../AGENTS.md), [changelog](../changelog.md) | Tiada (prosa) | Selesai |
| §10 | Pembaikan koleksi | Bare `pytest` dalam modul 05 hanya menjalankan suit modul | [`pytest.ini`](../../../05-AdvancedTopics/pytest.ini) | 33 lulus | Lulus |

## Takrif siap pelan hala tuju

| Fasa | Takrif siap | Status |
| --- | --- | --- |
| Kini | Tiada dakwaan jabat tangan universal atau panggilan pertama pada laluan pembelajar | Dipenuhi: pelajaran Inspector dan klien ditulis semula; transkrip kongsi menghantar `tools/list` pertama |
| Kini | Ujian cache gagal jika kunci merentas prinsipal | Dipenuhi: `test_caching.py` ujian pemisahan dan pertukaran pemanggil |
| Kini | CI menamakan versi huluan, semakan dan senario yang tepat; fixture negatif menyebabkan tugas gagal | Dipenuhi: `conformance.yml` mem-pin versi, semakan dan set keperluan; `broken_server.py` gagal `sep-2575`. [Bukti GitHub Actions](#observed-github-actions) pada semakan yang dinyatakan |
| Sekarang | Tampalan .NET dinilai | Dipenuhi: 2.4.1 disemak dan pin dikemas kini |
| Seterusnya | Dua strim berasingan dirakam | Dipenuhi: perakam wayar 3.19 |
| Seterusnya | Tugas kekal selepas klien dimulakan semula; Tugas tidak digunakan tanpa persetujuan | Dipenuhi: `test_tasks.py` |
| Seterusnya | Pengepala/konsistensi isi dan identiti disahkan | Dipenuhi: ujian get laluan |
| Seterusnya | Tiada ujian yang memerlukan kelayakan pengeluaran | Penerbit setempat, rakan gelung balik dan data beku sahaja |
| Kemudian | Matriks keupayaan dengan bukti atau sebab TIDAK DISAHKAN bagi setiap sel | Dipenuhi: [matriks keupayaan](../03-GettingStarted/20-migrate-legacy-peer/capability-matrix.md) |
| Kemudian | Pemerhatian jauh bertarikh | Dipenuhi untuk titik akhir Learn awam: [bingkai bertarikh UTC dan penghasilan semula](../03-GettingStarted/20-migrate-legacy-peer/remote-observations/README.md) memisahkan prob Julai yang dijangka tidak disokong daripada katalog 2025-06-18. Foundry dan hos interaktif kekal TIDAK DISAHKAN |
| Kemudian | Semak semula sambungan Beta dan sasaran Mac 2027 selepas penerbitan | Ditangguhkan sehingga semakan stabil bertag tersedia, seperti yang dikehendaki dalam taklimat |

### Penerimaan pelaksanaan yang diselaraskan

Pintu pagar asap pelayan fasa Sekarang bukan keseluruhan saranan §3. Susulan ini
menyediakan klien SDK yang peka senario, kesemua 32 senario klien yang
diperlukan, tugas CI klien yang berasingan dan hasil yang dikekalkan. Batasan
[pematuhan](../.github/conformance/README.md#read-the-results-with-care)
masih memisahkan liputan lekapan penuh daripada pelayan bakul kanonik, dan
senario bermaklumat yang tidak disokong daripada kegagalan yang diwajibkan.

Entri pelaksanaan yang sebelum ini terbuka telah diselaraskan dengan komit dan
bukti pelaksanaan masing-masing. Penjejakan terjemahan dikecualikan atas permintaan pengguna
kerana terjemahan dijana secara automatik.

## Keputusan terbuka dan tetapan lalai

Penyelenggara harus mengesahkan tetapan lalai ini.

1. **Pintu pagar kebolehoperasian yang diwajibkan:** Python serta TypeScript. Sasaran
   pematuhan kanonik ialah pelayan Python pelajaran 3.17.
2. **Sambungan yang dijamin:** Aplikasi (Stabil) dan Tasks (Beta). Segala yang lain ialah
   pilihan elektif.
3. **Penggunaan awan berbayar:** pilihan elektif, bukan hasil yang dinilai.
4. **Tiada jaminan untuk setiap sel:** Had sambungan Java, dua
   kaveat hos dan modul Go yang tiada dinyatakan dalam matriks keupayaan.
5. **Pin pematuhan:** taklimat menyebut v0.1.16, yang mendahului set keperluan
   Julai. Pintu pagar mempin `0.2.0-alpha.12` pada `c37eec8` dengan
   `--requirements 2026-07-28`. Gantikannya dengan keluaran stabil pertama yang
   menyertakan set Julai.

### Nota penyelenggara

- TypeScript, C# dan Rust `Auto` kembali kepada `initialize` selepas stdio
  `-32010`. Makmal mengawal kemerosotan itu; kawalan ini ialah amalan, bukan peraturan
  spesifikasi. Tiada isu huluan difailkan setakat ini.
- Proksi npm dalaman muncul dalam URL beberapa fail kunci. `resolved` URL.
- Sampel Aspire dan Foundry masih menarik pakej MCP yang lebih lama secara transitif.
- `openai==3.61.0` (pin Dependabot huluan) tiada pada mesin binaan
  cerminnya; pemasangan CI modul 05 tidak dapat dihasilkan semula secara setempat.
- markdownlint (peraturan lalai) tidak menunjukkan padanan peraturan baharu berbanding garis dasar
  komit kecuali panjang baris (MD013, garis dasar sedia ada) dan satu MD034 dalam
  `08-BestPractices/tool-design/README.md`. E-mel tanpa kurungan itu dikekalkan dengan sengaja:
  `test_lesson_readme_lists_every_fixture_request` memeriksa bahawa README
  mengandungi setiap permintaan lekapan secara verbatim.

## Item TIDAK DISAHKAN

| Item | Sebab |
| --- | --- |
| Pelaksanaan Windows setempat pada Python 3.13.17 | Hanya 3.13.14 tersedia secara setempat; aliran kerja Linux yang diperhatikan dikonfigurasikan untuk 3.13.17 |
| Pemulihan npm dan PyPI awam | Pemulihan menggunakan cermin dalaman |
| Senario bermaklumat pintu pagar klien | Tujuh sambungan yang belum dilaksanakan/kes pascakeluaran dikekalkan sebagai tidak disokong, bukan dinilai untuk Julai. Senario yang diwajibkan diuji |
| Inspector 2.17.0 | Memerlukan sesi pelayar interaktif |
| Dasar APIM | Tidak digunakan; memerlukan get laluan berbayar |
| Penggunaan ACA dua replika | Pilihan elektif berbayar |
| Aliran pelayar Entra atau Okta sebenar, SAML, PKCE | Penerbit setempat sahaja, mengikut reka bentuk |
| Sampel Rust Windows setempat yang memerlukan pengkompil C | Tiada pengkompil pada mesin setempat; tugas CI sampelnya lulus pada Linux pada semakan yang dinyatakan |
| Penyepaduan hos AI Toolkit modul 10 | Tugas CI sampel luar taliannya lulus; itu tidak menguji hos AI Toolkit sebenar |
| Semakan hos Foundry dan kebolehoperasian hos interaktif | Pemerhatian jauh bertarikh hanya meliputi titik akhir Learn awam dan klien SDK Python; tiada titik akhir penyewa, kelayakan sebenar, Inspector atau VS Code digunakan |
| Java 3.20: Spring AI `protocol: MODERN`; `-32022`, `-32020`, `-32021` daripada rakan sebenar | Suite ini menggunakan SDK secara langsung; tiada rakan beku yang menghantar ralat tersebut, jadi pengangkutan stub meliputinya |
| Spesifikasi Tasks melebihi `ext-tasks@cc9aaac` | Sambungan Beta mungkin berubah |
| Tasks TypeScript atau Rust; Rust 3.18; langganan bukan Python | Di luar bahasa yang diwajibkan dalam taklimat |

## Susulan terjemahan

Dikecualikan atas permintaan pengguna: terjemahan dijana secara automatik.
Tiada fail terjemahan atau konfigurasi terjemahan yang diubah.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan perkhidmatan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Walaupun kami berusaha untuk ketepatan, sila ambil maklum bahawa terjemahan automatik mungkin mengandungi kesilapan atau ketidaktepatan. Dokumen asal dalam bahasa asalnya harus dianggap sebagai sumber yang sahih. Untuk maklumat penting, terjemahan oleh manusia profesional adalah disyorkan. Kami tidak bertanggungjawab terhadap sebarang salah faham atau salah tafsir yang timbul daripada penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->