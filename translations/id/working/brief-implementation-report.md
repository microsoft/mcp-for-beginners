# Ringkasan kesenjangan produksi: laporan implementasi

Pelajaran ini mengacu pada [spesifikasi MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Tanggal laporan:** 2026-12-05.
**Ringkasan:** "MCP untuk Pemula: bagian kursus saat ini yang belum memenuhi kebutuhan produksi",
diaudit pada `063e064` terhadap revisi stabil 2026-07-28.
**Basis cabang:** `063e06425d9eebc2074ab2c85810ecd13ea32140`.
**Cakupan:** Sumber berbahasa Inggris dalam modul 00–12, dokumen root, dan CI. Tidak ada file di bawah
`translations/` atau `translated_images/` yang diedit.

> [!NOTE]
> Laporan ini menggantikan pernyataan kesenjangan yang masih terbuka dalam
> [inventaris migrasi 2026-07-28](mcp-2026-07-28-migration.md) jika keduanya
> berbeda. Inventaris tersebut dibiarkan tetap sebagai riwayat audit bertanggal.

## Cara membaca hasil

**Gate client/server yang sebelumnya belum ada kini telah diimplementasikan.** Rekonsiliasi rencana
pada 5 Desember menemukan bahwa gate awal hanya menguji server. Tindak lanjutnya
menambahkan semua 32 skenario client upstream yang diwajibkan dan client negatif, dengan
bukti yang disimpan. Ke-36 baris matriks berstatus OK berdasarkan kriteria pengajaran/fixture
di bawah ini, bukan sertifikasi kesiapan produksi. Lima kegagalan server kanonis
telah diperbaiki; **29 lainnya secara eksplisit tetap dicatat dalam baseline sebagai belum
diimplementasikan dalam cakupan pelajaran**.

- **Diuji** berarti perilaku tersebut dijalankan oleh pengujian yang disimpan dalam repositori dan lulus di
  lingkungan di bawah ini.
- **Diajarkan** berarti suatu pelajaran menjelaskan aturannya, tetapi tidak ada contoh kursus yang memiliki
  antarmuka yang dapat dieksekusi untuk itu. Alasannya disebutkan.
- **BELUM DIVERIFIKASI** berarti pemeriksaan yang tidak dijalankan, disertai alasannya.
- Status OK dalam matriks kesenjangan berarti tindakan yang direkomendasikan ringkasan
  telah dilakukan dan fixture atau pengujiannya lulus. Status ini tidak mensertifikasi setiap
  implementasi dalam kursus.

## Lingkungan

| Alat | Versi yang digunakan | Target repositori |
| --- | --- | --- |
| Python | 3.13.14 | 3.13.17 (tidak tersedia di mesin build; BELUM DIVERIFIKASI pada patch yang tepat) |
| `mcp` (Python SDK) | 2.3.0 | 2.3.0 |
| pytest | 9.2.0 | 9.2.0 |
| Node.js | 26.14.0 | 26.14.0 |
| .NET SDK | 10.0.404 | 10.0.404 |
| `ModelContextProtocol` (C#) | 2.4.1 | 2.4.1 |
| Java (Temurin) / Maven | 25.0.5.1 / 3.9.11 | 25.0.5.1+2 |
| Rust (`rustc`, `cargo`) / `rmcp` | 1.100.1 / 3.12.1 | 1.100.1 / 3.12.1 |
| Konformansi upstream | `@modelcontextprotocol/conformance@0.2.0-alpha.12` pada `c37eec8` | Lihat [pin konformansi](#open-decisions-and-defaults) |

Semua pengujian lokal dijalankan di Windows 11. Pemulihan paket menggunakan mirror internal, sehingga
pemulihan dari npm atau PyPI publik BELUM DIVERIFIKASI.

Lingkungan lokal di atas berbeda dari
[pengujian GitHub Actions yang diamati](#observed-github-actions).
[Pengamatan jarak jauh bertanggal](../03-GettingStarted/20-migrate-legacy-peer/remote-observations/README.md)
menggunakan client Python yang sama, tanpa kredensial atau pemanggilan tool.

## Reproduksi bagian 10

| Perintah | Hasil |
| --- | --- |
| `python ./03-GettingStarted/17-stateless-core/test_protocol.py -- python ./03-GettingStarted/17-stateless-core/solution/python/server.py` | 5 pengujian OK, termasuk penerimaan Origin localhost/127.0.0.1 dan penolakan Origin eksternal |
| `python ./03-GettingStarted/18-multi-round-trip/test_protocol.py -- python ./03-GettingStarted/18-multi-round-trip/solution/python/server.py` | 5 pengujian OK |
| `python -m pytest -q -p no:cacheprovider ./03-GettingStarted/samples/python/test_calculator.py ./03-GettingStarted/tests/python/test_mrtr.py` | 8 lulus |
| `python -m pytest -q -p no:cacheprovider ./03-GettingStarted/tests/python/test_protocol.py` | 18 lulus |
| `python -m pytest -q -p no:cacheprovider ./06-CommunityContributions/samples/python/test_csv_server.py` | 6 lulus |

Kelima perintah dijalankan ulang pada 5 Desember setelah perubahan pengamatan jarak jauh.
Setelah perubahan Origin loopback, pengujian protokol 3.17 dan kedua pengujian
server upstream dijalankan ulang: server pelajaran memiliki 29 pemeriksaan baseline yang diketahui, 0 yang tak terduga, dan 0 yang usang,
dan fixture referensi lulus semua 37 skenario wajib
tanpa baseline. Suite migrasi yang diperluas secara terpisah lulus **25 pengujian,
21 subpengujian**; kelima pengujian pengamatannya hanya menggunakan loopback atau frame beku.

Probe kesiapan HTTP 3.18 tidak lagi mengalami timeout pada pengujian pertama saat sistem belum siap. Perbaikannya
ada di [`readiness.py`](../../../03-GettingStarted/18-multi-round-trip/readiness.py);
tidak ada asersi yang diperlemah.

### CI contoh dan suite bahasa

Runner contoh adalah [`samples_ci.py`](../../../.github/scripts/samples_ci.py), yang dijalankan
oleh [`samples.json`](../../../.github/samples.json). Pengujian unitnya sendiri lulus (55 OK,
termasuk pemilihan suite migrasi offline saat tangkapan jarak jauh berubah).
Ini adalah hasil per suite, bukan tingkat kelulusan seluruh kursus.

| Ekosistem | Hasil | Tidak dijalankan dan alasannya |
| --- | --- | --- |
| npm (TypeScript) | Lulus | Tidak ada |
| pip (Python) | Lulus | `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit` BELUM DIVERIFIKASI (memerlukan host AI Toolkit). Perintah suite Modul 05 lulus (33 lulus), tetapi instalasi CI-nya BELUM DIVERIFIKASI karena mirror tertinggal dari `openai==3.61.0`, sebuah pin Dependabot upstream |
| NuGet (.NET) | Lulus | Tidak ada |
| Maven (Java) | Lulus | Tidak ada |
| Cargo (Rust) | Lulus | `03-llm-client` dan server HTTP `06-http-streaming` memerlukan compiler C untuk `ring`/`aws-lc-sys`; BELUM DIVERIFIKASI pada mesin ini |
| Konformansi upstream | Pengujian lokal lanjutan: 32 skenario client wajib lulus (402 pemeriksaan); 37 skenario fixture server wajib lulus; kedua kontrol negatif gagal persis seperti yang diharapkan; server kanonis memiliki 29 kegagalan yang diketahui, 0 yang tak terduga, dan 0 yang usang | GitHub Actions sebelumnya di `def2bac38` hanya mencakup server dan 34 kegagalan kanonis; pengujian itu tidak membuktikan tindak lanjutnya |

Perintah `pytest` tanpa batasan di `05-AdvancedTopics` sebelumnya mengumpulkan folder lab
secara rekursif, sehingga nama `client.py` dan `server.py` berbenturan.
[`05-AdvancedTopics/pytest.ini`](../../../05-AdvancedTopics/pytest.ini) kini membatasinya
pada suite modul, sesuai dengan perintah CI. Lab tetap memiliki perintah
`unittest` masing-masing.

### GitHub Actions yang diamati

Pengujian [konformansi](https://github.com/microsoft/mcp-for-beginners/actions/runs/47464520711)
berhasil diselesaikan pada **2026-12-05 pukul 01:58:02 UTC** untuk
`def2bac38bfe60a1c4e59e6d28f708eaef134846`. Log-nya menunjukkan:

- Server kanonis: 34 kegagalan diketahui dalam baseline, 0 tak terduga, 0 usang.
- Fixture server: tidak ada pemeriksaan wajib yang gagal.
- Fixture negatif: exit 1 pada tepat tiga pemeriksaan versi yang diharapkan.

Pengujian [CI contoh](https://github.com/microsoft/mcp-for-beginners/actions/runs/47464520813)
untuk revisi yang sama berhasil diselesaikan pada **2026-12-05 pukul 02:08:12 UTC**:
seluruh **58 job** berhasil (seleksi ditambah 57 job contoh). Ini mencakup
pengujian autentikasi TypeScript, driver wire, kontrak Python/.NET, dan suite Java/Rust.
Workflow dijalankan di `ubuntu-24.04`; lima job bahasa pelajaran 3.20, termasuk
pengujian pengamatan jarak jauh offline yang baru, lulus. Ini adalah hasil job workflow,
bukan tingkat kelulusan kasus uji seluruh kursus.

Pengujian ini menggantikan bukti sebelumnya di `da9ffd081`, termasuk catatan
laporan sebelumnya tentang verifikasi Linux yang tertunda. Hasil ini hanya membuktikan revisi yang disebutkan;
job yang masih dalam antrean maupun kelulusan revisi sebelumnya tidak mensertifikasi commit yang lebih baru.

### Tindak lanjut konformansi, 5 Desember

Gate [client](../.github/conformance/README.md#sdk-client-and-negative-client)
yang baru tidak memiliki baseline kegagalan. Semua 32 skenario wajib lulus, termasuk
kasus issuer negatif, peningkatan scope, metadata, pencerminan header, dan MRTR.
Tujuh skenario informasional tambahan secara eksplisit tidak didukung oleh
driver ini, dengan kegagalan upstream-nya disimpan secara terpisah.

Client dengan metadata yang hilang hanya gagal pada
`request-metadata:sep-2575-client-populates-meta`. Tujuh pengujian runner mencakup
hasil yang hilang, kelulusan tak terduga, dan kegagalan yang salah. Dua pengujian gateway nyata
mencakup stream subscription dan metadata identitas yang diperbaiki. Kelima perintah §10
mempertahankan jumlah kelulusan yang tercatat setelah perubahan.

Baseline kanonis berkurang dari 34 menjadi 29 setelah memperbaiki respons listen
yang di-buffer, menambahkan metadata versi replika, dan mengizinkan Origin khusus loopback
di port bahasa HTTP 3.17.
Setiap entri yang tersisa diberi label `not implemented in lesson scope`;
contoh keranjang dua tool tidak menyediakan kemampuan fixture upstream tersebut.
Secara terpisah, fixture referensi lengkap lulus semua 37 skenario server wajib
tanpa baseline. Hasil fixture tersebut tidak mensertifikasi contoh pelajaran.

Mock client `json-schema-ref-no-deref` yang dipin memerlukan lifecycle lama
yang dipilih secara eksplisit. Kelulusannya membuktikan penanganan `$ref` yang aman, bukan dukungan wire Juli.
Driver mencatat pengecualian tersebut bersama bukti wire lainnya.

## Matriks kesenjangan yang diperbarui

Setiap baris mempertahankan rumusan ringkasan untuk area tersebut. Nomor baris dalam ringkasan merujuk
pada commit yang diaudit.

| Area spesifikasi | Sebelumnya | Sekarang | Bukti | Sisa atau penghalang |
| --- | --- | --- | --- | --- |
| Envelope permintaan modern dan kesalahan versi | OK | OK | Envelope beranotasi di [server pertama](../03-GettingStarted/01-first-server/README.md); [`test_protocol.py`](../../../03-GettingStarted/17-stateless-core/test_protocol.py) memeriksa `-32022` dengan `supported`/`requested` | Tidak ada |
| Haruskah client melakukan discovery terlebih dahulu? | KELIRU | OK | [Inspector](../03-GettingStarted/13-mcp-inspector/README.md) kini menyatakan "client ini melakukan discovery terlebih dahulu" dan menunjukkan dua permintaan pertama yang valid; [`test_transcript.py`](../../../03-GettingStarted/17-stateless-core/test_transcript.py) mengirim `tools/list` sebagai permintaan modern pertama dalam lima bahasa | Tidak ada |
| Field identitas versus autentikasi | TIDAK KONSISTEN | OK | [Security](../02-Security/README.md) dan [Core Concepts](../01-CoreConcepts/README.md) sepakat: identitas adalah SHOULD dan konvensi contoh. [`test_gateway.py`](../../../05-AdvancedTopics/mcp-gateway-policy/solution/python/test_gateway.py) `test_identity_comes_from_token_not_client_info_or_headers` | Tidak ada |
| Kompatibilitas dan fallback stdio | DANGKAL | OK | Peer beku di [pelajaran 3.20](../03-GettingStarted/20-migrate-legacy-peer/README.md); [`test_migration.py`](../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/test_migration.py) (25 pengujian, termasuk pengamanan pengamatan jarak jauh) ditambah port TypeScript, C#, Rust, dan Java. Kesalahan izin dipisahkan dari fallback | Pengamatan jarak jauh tidak mensertifikasi dukungan Juli pada layanan yang di-host |
| Tanpa sesi; handle yang diterbitkan server | OK | OK | Rumusan "tiket klaim" di [3.17](../03-GettingStarted/17-stateless-core/README.md); handle pemanggil A ditolak untuk pemanggil B di [`test_advanced.py`](../../../05-AdvancedTopics/tests/test_advanced.py) | Tidak ada |
| Header HTTP wajib dan GET yang usang | OK | OK | Kasus header negatif digunakan kembali di [`test_gateway.py`](../../../05-AdvancedTopics/mcp-gateway-policy/solution/python/test_gateway.py), termasuk `test_tools_list_without_mcp_name_passes` | Tidak ada |
| Pencerminan parameter kustom dan kebijakan gateway | DANGKAL | OK | [Lab gateway](../05-AdvancedTopics/mcp-gateway-policy/README.md): `region`nonrahasia yang dianotasi, anotasi valid/tidak valid, body tidak cocok; Python (44 pengujian) dan [TypeScript](../../../05-AdvancedTopics/mcp-gateway-policy/solution/typescript/test/gateway.test.ts) (27) | Kebijakan APIM opsional tidak diterapkan pada gateway langsung (BELUM DIVERIFIKASI; tidak ada sumber daya berbayar) |
| Respons SSE terputus, percobaan ulang | DANGKAL | OK | Pengujian respons gateway yang terputus (ID permintaan baru tidak mengulangi penulisan); [`test_subscriptions.py`](../../../03-GettingStarted/19-subscriptions/solution/python/test_subscriptions.py); [jejak realtime](../../../05-AdvancedTopics/mcp-realtimestreaming/traces/test_traces.py) | Jejak realtime menggunakan transport dalam memori |
| Subscription versus notifikasi permintaan | DANGKAL | OK | [Pelajaran 3.19](../03-GettingStarted/19-subscriptions/README.md): ack, filter, ID subscription, pemutusan dan mendengarkan kembali, `test_graceful_close_then_relisten_and_refetch`; [perekam wire](../../../03-GettingStarted/19-subscriptions/solution/python/wire_recorder.py) | Hanya Python |
| Field cache dan urutan tool yang stabil | OK | OK | Pemeriksaan 3.17; [`test_tool_design.py`](../../../08-BestPractices/tool-design/solution/python/test_tool_design.py) | Tidak ada |
| Cache privat, paginasi, ekonomi cache prompt | DANGKAL | OK | [Lab caching](../04-PracticalImplementation/caching/README.md); [`test_caching.py`](../../../04-PracticalImplementation/samples/python/tests/test_caching.py) (13: jumlah cold/warm/expired, cursor berbeda, pergantian pemanggil, satu invalidasi `listChanged` ; MRTR tidak pernah di-cache, stabilitas prefiks prompt diukur secara terpisah); [Port TypeScript](../../../04-PracticalImplementation/caching/typescript/test/cache.test.ts) (8) | Stabilitas prefiks prompt diukur dalam byte, bukan cache hit penyedia |
| Kesalahan resource dan reserved | OK | OK | Referensi cepat kesalahan di [panduan 2026-07-28](../01-CoreConcepts/mcp-2026-07-28.md) mencakup `-32021`, server lama `-32002` dan rentang reserved | Tidak ada |
| Metode yang dihapus dan Logging yang deprecated | OK | OK | Catatan tingkat log pada kartu referensi; `ping` dan `logging/setLevel` mengembalikan `404` dengan `-32601` di [`test_advanced.py`](../../../05-AdvancedTopics/tests/test_advanced.py) | Tidak ada |
| Propagasi trace pada hop MCP | MINIM | OK | W3C `traceparent`/`tracestate`/`baggage` asersi dalam pengujian gateway; trace berkorelasi di dua proses dalam [`test_two_replicas.py`](../../../11-MCPServerHandsOnLabs/10-Deployment/two-replicas/solution/python/test_two_replicas.py) | Tidak ada backend exporter yang dijalankan |
| MRTR dan `resultType` | OK | OK | [`test_result_type.py`](../../../03-GettingStarted/18-multi-round-trip/solution/python/test_result_type.py) menolak nilai yang tidak dikenal dan membatasi “absen berarti lengkap” pada peer terdahulu | Tidak ada |
| Elicitation mode URL | MINIM | OK | [`test_url_mode.py`](../../../03-GettingStarted/18-multi-round-trip/solution/python/test_url_mode.py) (22): tujuan yang tepat, persetujuan, tanpa prefetch, tanpa rahasia dalam frame, percobaan ulang untuk hasilnya, tanpa `elicitation/complete`; paritas Java [`UrlClientTest`](../../../03-GettingStarted/18-multi-round-trip/solution/java/src/test/java/com/microsoft/mcp/sample/mrtr/UrlClientTest.java) | Tidak ada browser yang diluncurkan; tujuannya adalah fixture loopback |
| Roots/Sampling sebagai konsep kompatibilitas | OK | OK | [3.14](../03-GettingStarted/14-sampling/README.md) mempertahankan URL dan pengalihannya; [5.4](../05-AdvancedTopics/mcp-root-contexts/README.md) mengutamakan argumen eksplisit; [5.6](../05-AdvancedTopics/mcp-sampling/README.md) adalah “Panggil model secara langsung” | Tidak ada |
| Negosiasi ekstensi generik | MINIM | OK | Permintaan yang sama dengan dan tanpa ekstensi di [`test_tasks.py`](../../../05-AdvancedTopics/mcp-tasks/solution/python/test_tasks.py) dan [`test_events.py`](../../../05-AdvancedTopics/mcp-beta-extensions/solution/python/test_events.py); fallback ketidakdukungan EMA | Tidak ada |
| Kebijakan rilis ekstensi | KEDALUWARSA | OK | Experimental, Beta, dan Stable, serta dukungan paket vs wire vs host, di [panduan 2026-07-28](../01-CoreConcepts/mcp-2026-07-28.md) | Tidak ada |
| Async Tasks | MINIM | OK | [lab Tasks](../05-AdvancedTopics/mcp-tasks/README.md): opt-in, langsung vs task, restart, polling dengan jitter, `tasks/update`, hasil terminal, niat pembatalan, pemanggil yang salah; Python (21 pengujian) dan C# [`SelfTest.cs`](../../../05-AdvancedTopics/mcp-tasks/solution/csharp/SelfTest.cs) | Spesifikasi Tasks dipatok pada `ext-tasks@cc9aaac`; tidak ada lab Tasks TypeScript atau Rust |
| MCP Apps | OK | OK | Perbandingan host tanpa UI di [3.15](../03-GettingStarted/15-mcp-apps/README.md) | Tidak ada |
| Autentikasi terkelola enterprise dan ekstensi M2M | TIDAK ADA | OK | [opsional untuk enterprise](../05-AdvancedTopics/mcp-enterprise-auth/README.md): tujuh transkrip HTTP, Python (33 pengujian) dan TypeScript (13); tiga audiens yang berbeda, penolakan audiens yang salah, dan fallback ketidakdukungan | Hanya penerbit lokal: Entra dan Okta sungguhan, asersi SAML, serta fixture `server/discover` BELUM DIVERIFIKASI |
| Skills, Server Cards, Events | TIDAK ADA | OK | [Halaman perbandingan](../06-CommunityContributions/discover-vs-trust/extensions-comparison.md) dengan tahap dan tanggal; satu opsi terbatas di [`mcp-beta-extensions`](../05-AdvancedTopics/mcp-beta-extensions/README.md) (17 pengujian); pemeriksaan card dan skill di [`test_discover_vs_trust.py`](../../../06-CommunityContributions/discover-vs-trust/solution/python/test_discover_vs_trust.py) | Skills hanya diuji di sisi host |
| OAuth, metadata resource, CIMD/DCR | OK | OK | Urutan registrasi dinyatakan dalam [Keamanan](../02-Security/README.md); pengujian fallback DCR tetap dipertahankan | Tidak ada |
| Pemeriksaan mix-up RFC 9207 | OK | OK | Pelajaran ini menautkan `flow.test.ts` kasus dan menyebutkan tiga penerbit | Tidak ada |
| Cakupan dan step-up | MINIM | OK | Gabungan cakupan, percobaan ulang terbatas, penolakan mempertahankan akses yang ada: pengujian step-up gateway | Tidak ada alur browser PKCE (BELUM DIVERIFIKASI) |
| Token refresh dan penemuan penerbit berbasis path | MINIM | OK | Urutan penemuan penerbit berbasis path dan token refresh yang ditolak dalam pengujian enterprise; keduanya tidak memperluas akses | Tidak ada |
| Penerusan token, deputy, SSRF, pencurian handle | OK | OK | “Pembajakan state-handle” untuk endpoint modern di [Keamanan](../02-Security/README.md) | Tidak ada |
| Peracunan tool, keluaran tool yang disusupi, rantai pasokan | MINIM | OK | Gerbang offline di [discover-vs-trust](../06-CommunityContributions/discover-vs-trust/README.md): deskripsi yang diubah memerlukan persetujuan baru, keluaran tetap berupa data; pemeriksaan desain tool | Tidak ada |
| Registry/penemuan/penerbitan | MINIM | OK | Lokal `server.json` divalidasi terhadap skema yang dipatok; identitas paket dan namespace dicocokkan; tidak ada pengajuan publik | Tidak ada |
| Inspector, kontrak, dan regresi | MINIM | OK | [`conformance.yml`](../../../.github/workflows/conformance.yml) kini mencakup 32 skenario klien SDK wajib dan 37 skenario server fixture wajib, rekaman wire yang dipertahankan, serta kontrol negatif kegagalan yang tepat untuk kedua peran; [hasil tindak lanjut](#conformance-follow-up-december-5) | Server kanonis mempertahankan 29 pemeriksaan berlabel `not implemented in lesson scope`; hasil bersih fixture tidak mensertifikasinya. Satu mock klien upstream secara eksplisit merupakan versi lama; tujuh skenario informasional tidak didukung oleh driver ini. Inspector 2.17.0 tetap BELUM DIVERIFIKASI |
| Penskalaan, serverless, dan biaya/latensi | MINIM | OK | [Lab dua replika](../11-MCPServerHandsOnLabs/10-Deployment/two-replicas/README.md): proses terpisah, penyimpanan bersama, replika yang didaur ulang, latensi, dan trace berkorelasi (7 pengujian) | Deployment ACA merupakan opsi elektif, tidak dijalankan (BELUM DIVERIFIKASI; berbayar) |
| Desain tool dan hasil terstruktur | MINIM | OK | [Desain tool](../08-BestPractices/tool-design/README.md) (37 pengujian): keluaran array dan skalar, kegagalan skema, komposisi terbatas, hanya lokal `$ref` | Pemilihan tool model menggunakan stub deterministik, bukan model langsung |
| Kursor paginasi kosong | OK | OK | Kursor kosong dan yang dihilangkan diuji secara terpisah di [`test_pagination.py`](../../../04-PracticalImplementation/samples/python/tests/test_pagination.py) | Tidak ada |
| Migrasi lintas bahasa | TIDAK KONSISTEN | OK | Satu [transkrip wire bersama](../../../03-GettingStarted/17-stateless-core/wire-transcript.json); [kartu](../../../03-GettingStarted/20-migrate-legacy-peer/cards) per bahasa; [matriks kapabilitas](../03-GettingStarted/20-migrate-legacy-peer/capability-matrix.md) dengan [rekaman Learn bertanggal](../03-GettingStarted/20-migrate-legacy-peer/remote-observations/README.md) dan probe modern yang diperkirakan tidak didukung | Go dan Ruby hanya berupa catatan referensi; revisi Foundry hosted tetap BELUM DIVERIFIKASI |
| Panduan kontributor dan kesegaran bukti | KEDALUWARSA | OK | [AGENTS.md](../AGENTS.md) menggunakan 00–12, baris C# 2.4.1 dan aturan supersesi yang eksplisit | Tidak ada |

## Cakupan daftar periksa normatif

| Butir daftar periksa | Pelajaran | Pengujian | Hasil |
| --- | --- | --- | --- |
| M1 Tidak ada sesi; handle bukan otorisasi | [3.17](../03-GettingStarted/17-stateless-core/README.md), [Keamanan](../02-Security/README.md) | [`test_advanced.py`](../../../05-AdvancedTopics/tests/test_advanced.py) (pemanggil B ditolak saat menggunakan handle pemanggil A); [`test_protocol.py`](../../../03-GettingStarted/17-stateless-core/test_protocol.py) | Diuji |
| M2 Tanpa initialize; per permintaan `_meta`; `-32022` | [3.17](../03-GettingStarted/17-stateless-core/README.md), [server pertama](../03-GettingStarted/01-first-server/README.md) | [`test_protocol.py`](../../../03-GettingStarted/17-stateless-core/test_protocol.py); [`test_transcript.py`](../../../03-GettingStarted/17-stateless-core/test_transcript.py) | Diuji |
| M3 `server/discover`; aturan probe stdio | [3.20](../03-GettingStarted/20-migrate-legacy-peer/README.md), [3.13](../03-GettingStarted/13-mcp-inspector/README.md) | [`test_migration.py`](../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/test_migration.py) dan port | Diuji |
| M4 `subscriptions/listen` | [3.19](../03-GettingStarted/19-subscriptions/README.md) | [`test_subscriptions.py`](../../../03-GettingStarted/19-subscriptions/solution/python/test_subscriptions.py) | Diuji (Python) |
| M5 Tanpa `ping`/`logging/setLevel`; per permintaan `logLevel` | [panduan 2026-07-28](../01-CoreConcepts/mcp-2026-07-28.md) | [`test_advanced.py`](../../../05-AdvancedTopics/tests/test_advanced.py); [`test_protocol.py`](../../../03-GettingStarted/tests/python/test_protocol.py) | Diuji |
| M6 Tasks opt-in; get/update/cancel | [lab Tasks](../05-AdvancedTopics/mcp-tasks/README.md) | [`test_tasks.py`](../../../05-AdvancedTopics/mcp-tasks/solution/python/test_tasks.py); [`SelfTest.cs`](../../../05-AdvancedTopics/mcp-tasks/solution/csharp/SelfTest.cs) | Diuji |
| M7 MRTR `input_required`, ID baru, state terikat yang opak | [3.18](../03-GettingStarted/18-multi-round-trip/README.md) | [`test_protocol.py`](../../../03-GettingStarted/18-multi-round-trip/test_protocol.py); [`test_mrtr.py`](../../../03-GettingStarted/tests/python/test_mrtr.py) | Diuji |
| M8 `resultType`; yang tidak dikenal ditolak; absen hanya untuk peer lama | [3.18](../03-GettingStarted/18-multi-round-trip/README.md) | [`test_result_type.py`](../../../03-GettingStarted/18-multi-round-trip/solution/python/test_result_type.py) | Diuji |
| M9 Tanpa resume SSE; ID baru; keamanan replay di tingkat aplikasi | [lab Gateway](../05-AdvancedTopics/mcp-gateway-policy/README.md), [sidecar](../08-BestPractices/reliability-sidecars/README.md) | [`test_gateway.py`](../../../05-AdvancedTopics/mcp-gateway-policy/solution/python/test_gateway.py); [`test_subscriptions.py`](../../../03-GettingStarted/19-subscriptions/solution/python/test_subscriptions.py) | Diuji |
| m1 Negosiasi ekstensi | [lab Tasks](../05-AdvancedTopics/mcp-tasks/README.md), [opsi Beta](../05-AdvancedTopics/mcp-beta-extensions/README.md) | [`test_tasks.py`](../../../05-AdvancedTopics/mcp-tasks/solution/python/test_tasks.py); [`test_events.py`](../../../05-AdvancedTopics/mcp-beta-extensions/solution/python/test_events.py) | Diuji |
| m2 Kunci trace W3C di `_meta` | [lab Gateway](../05-AdvancedTopics/mcp-gateway-policy/README.md), [dua replika](../11-MCPServerHandsOnLabs/10-Deployment/two-replicas/README.md) | [`test_gateway.py`](../../../05-AdvancedTopics/mcp-gateway-policy/solution/python/test_gateway.py); [`test_two_replicas.py`](../../../11-MCPServerHandsOnLabs/10-Deployment/two-replicas/solution/python/test_two_replicas.py) | Diuji |
| m3 Deterministik `tools/list` urutan | [3.17](../03-GettingStarted/17-stateless-core/README.md) | [`test_protocol.py`](../../../03-GettingStarted/17-stateless-core/test_protocol.py) | Diuji |
| m4 `Mcp-Method`, `Mcp-Name`, `Mcp-Param-*`; `400`/`-32020`; bukan kredensial | [lab Gateway](../05-AdvancedTopics/mcp-gateway-policy/README.md) | [`test_gateway.py`](../../../05-AdvancedTopics/mcp-gateway-policy/solution/python/test_gateway.py); [`gateway.test.ts`](../../../05-AdvancedTopics/mcp-gateway-policy/solution/typescript/test/gateway.test.ts) | Diuji |
| m5 `ttlMs`/`cacheScope`; cache privat; TTL bukan polling | [lab Caching](../04-PracticalImplementation/caching/README.md) | [`test_caching.py`](../../../04-PracticalImplementation/samples/python/tests/test_caching.py); [`cache.test.ts`](../../../04-PracticalImplementation/caching/typescript/test/cache.test.ts) | Diuji |
| m6 Resource yang tidak ada `-32602`; terima versi lama `-32002` | [panduan 2026-07-28](../01-CoreConcepts/mcp-2026-07-28.md) | [`test_protocol.py`](../../../03-GettingStarted/tests/python/test_protocol.py); [`test_migration.py`](../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/test_migration.py) | `-32602` diuji; menerima `-32002` diajarkan (tidak ada fixture server resource lama) |
| m7 RFC 9207 `iss` | [Keamanan](../02-Security/README.md) | `02-Security/samples/cimd-dcr-auth/test/flow.test.ts`; pengujian enterprise | Diuji |
| m8 DCR `application_type` | [Keamanan](../02-Security/README.md), [transkrip enterprise 07](../05-AdvancedTopics/mcp-enterprise-auth/transcripts/07-client-registration.md) | `cimd-dcr-auth` pengujian DCR; [`test_enterprise_auth.py`](../../../05-AdvancedTopics/mcp-enterprise-auth/solution/python/test_enterprise_auth.py) | Diuji |
| m9 Kredensial dikunci berdasarkan penerbit | [Keamanan](../02-Security/README.md) | `flow.test.ts`; pengujian Python dan TypeScript enterprise | Diuji |
| m10 JSON Schema 2020-12; nilai JSON apa pun; tanpa jaringan `$ref`; komposisi terbatas | [Desain alat](../08-BestPractices/tool-design/README.md) | [`test_tool_design.py`](../../../08-BestPractices/tool-design/solution/python/test_tool_design.py); pengujian skema keluaran 3.20 | Diuji |
| m11 Tidak `elicitation/complete`; mode URL untuk input sensitif | [3.18](../03-GettingStarted/18-multi-round-trip/README.md) | [`test_url_mode.py`](../../../03-GettingStarted/18-multi-round-trip/solution/python/test_url_mode.py) | Diuji |
| m12 Alokasi kesalahan | [panduan 2026-07-28](../01-CoreConcepts/mcp-2026-07-28.md) | `-32020` gateway, `-32021` Tasks, `-32022` 3.17 | Diuji; "jangan pernah mengeluarkan `-32002` atau `-32042`" diajarkan |
| D1 Roots, Sampling, pencatatan protokol | [3.14](../03-GettingStarted/14-sampling/README.md), [5.4](../05-AdvancedTopics/mcp-root-contexts/README.md), [5.6](../05-AdvancedTopics/mcp-sampling/README.md) | Penggantian diuji: penolakan handle secara eksplisit di `test_advanced.py`; per permintaan `logLevel` di [`test_protocol.py`](../../../03-GettingStarted/tests/python/test_protocol.py) | Penggantian diuji; tanggal kelayakan 2027-07-28 diajarkan, bukan janji penghapusan |
| D2 HTTP+SSE lama | [panduan 2026-07-28](../01-CoreConcepts/mcp-2026-07-28.md) | Legacy tanpa pembungkus `404` di `05-AdvancedTopics/tests/conftest.py` | Diuji |
| D3 Sampling `includeContext` | [5.6](../05-AdvancedTopics/mcp-sampling/README.md) | Tidak ada | Diajarkan: tidak ada sampel saat ini yang mengirim Sampling |
| D4 Kompatibilitas DCR saja | [Keamanan](../02-Security/README.md) | Pengujian fallback DCR dipertahankan | Diuji |
| Batas numerik PR 2710 | [panduan 2026-07-28](../01-CoreConcepts/mcp-2026-07-28.md) | Tidak ada | Diajarkan: perbaikan generator skema tanpa permukaan runtime |
| Siklus hidup SEP-2596, proses SEP-1850 | [panduan 2026-07-28](../01-CoreConcepts/mcp-2026-07-28.md) | Tidak ada | Diajarkan sebagai proses, bukan RPC |
| Token penyegaran SEP-2207 | [Pilihan elektif Enterprise](../05-AdvancedTopics/mcp-enterprise-auth/README.md) | Pengujian token penyegaran ditolak | Diuji |
| Akumulasi cakupan SEP-2350 | [Lab gateway](../05-AdvancedTopics/mcp-gateway-policy/README.md) | Pengujian peningkatan autentikasi | Diuji |
| Urutan metadata AS SEP-2351 | [Pilihan elektif Enterprise](../05-AdvancedTopics/mcp-enterprise-auth/README.md) | Pengujian penerbit berbasis jalur | Diuji |
| PR 2463 daftar = kumpulan yang diizinkan, boleh kosong | [panduan 2026-07-28](../01-CoreConcepts/mcp-2026-07-28.md), [lab caching](../04-PracticalImplementation/caching/README.md) | Pergantian pemanggil di `test_caching.py` | Diajarkan; daftar per pemanggil diuji, daftar diizinkan yang kosong tidak |
| Paginasi: kursor kosong, satu cakupan, jeda acak/jeda bertahap | [Paginasi](../04-PracticalImplementation/pagination/README.md) | [`test_pagination.py`](../../../04-PracticalImplementation/samples/python/tests/test_pagination.py); `test_poll_delay_adds_bounded_jitter_and_backs_off_without_a_suggestion` | Diuji |
| Pembatalan dan pembingkaian HTTP | [Fitur protokol](../05-AdvancedTopics/mcp-protocol-features/README.md) | `test_http_request_contract_and_boundary` (`404` + `-32601`, `202` kosong) | Diuji |
| SSE keep-alive, `X-Accel-Buffering: no` | [Fitur protokol](../05-AdvancedTopics/mcp-protocol-features/README.md) | `test_progress_commits_an_unbuffered_sse_response_and_plain_results_stay_json` | Diuji |
| masa aktif stdio, penghentian, keunikan ID permintaan | [3.18](../03-GettingStarted/18-multi-round-trip/README.md), [waktu nyata](../05-AdvancedTopics/mcp-realtimestreaming/README.md) | pengujian penutupan stdin; pengujian ID permintaan di [`test_traces.py`](../../../05-AdvancedTopics/mcp-realtimestreaming/traces/test_traces.py) | Diuji |
| Tidak ada rahasia dalam formulir; Roots tidak menegakkan; completion dibatasi hingga 100 | [3.18](../03-GettingStarted/18-multi-round-trip/README.md), [5.4](../05-AdvancedTopics/mcp-root-contexts/README.md) | Pengujian rahasia-dalam-frame di `test_url_mode.py` | Formulir diuji; batas 100 diajarkan (tidak ada contoh kursus yang mengimplementasikan completion) |
| SEP-2484 adalah gerbang SEP | [README kesesuaian](../.github/conformance/README.md) | Tidak ada | Diajarkan |
| Ekstensi: Apps (Stabil) | [3.15](../03-GettingStarted/15-mcp-apps/README.md) | Proyek host Apps yang sudah ada | Diajarkan dengan perbandingan host tanpa UI |
| Ekstensi: EMA, Kredensial Klien (Stabil) | [Pilihan elektif Enterprise](../05-AdvancedTopics/mcp-enterprise-auth/README.md) | [`test_enterprise_auth.py`](../../../05-AdvancedTopics/mcp-enterprise-auth/solution/python/test_enterprise_auth.py) | Diuji (penerbit lokal) |
| Ekstensi: Tasks (Beta) | [Lab Tasks](../05-AdvancedTopics/mcp-tasks/README.md) | `Mcp-Name` adalah ID tugas; pembatalan bukan penyelesaian | Diuji |
| Ekstensi: Skills, Kartu Server, Events (Beta) | [Halaman perbandingan](../06-CommunityContributions/discover-vs-trust/extensions-comparison.md) | `test_discover_vs_trust.py`; `test_events.py` | Diuji (pilihan elektif) |
| Ekstensi: Eksperimental | [Halaman perbandingan](../06-CommunityContributions/discover-vs-trust/extensions-comparison.md) | Tidak ada | Diajarkan: tetapkan revisi, hanya pilihan elektif |

## Ringkasan perubahan

| Bagian singkat | Item | Perubahan | File | Pengujian | Hasil |
| --- | --- | --- | --- | --- | --- |
| §1, §6.1 | Celah 1: caching privat | Klien cache dua prinsipal; satu `listChanged` invalidasi; MRTR tidak pernah di-cache | [`caching/`](../04-PracticalImplementation/caching/README.md) | `test_caching.py` (13), `cache.test.ts` (8) | Lulus |
| §1, §6.2 | Celah 2: mendengarkan dan memulihkan | Pelajaran 3.19 dengan dua stream yang direkam, mendengarkan ulang, dan kunci operasi | [`19-subscriptions/`](../03-GettingStarted/19-subscriptions/README.md) | `test_subscriptions.py` (14) | Lulus |
| §1, §6.3 | Celah 3: Tasks persisten | Lab Tasks dalam Python dan C# (Paket Tasks 2.4.1) | [`mcp-tasks/`](../05-AdvancedTopics/mcp-tasks/README.md) | `test_tasks.py` (21), `SelfTest.cs` | Lulus |
| §1, §6.5 | Celah 4: gateway | `x-mcp-header` pencerminan, kebijakan terautentikasi, peningkatan autentikasi, dan jejak W3C | [`mcp-gateway-policy/`](../05-AdvancedTopics/mcp-gateway-policy/README.md) | Python 44, TypeScript 27 | Lulus |
| §1, §6.7 | Celah 5: gerbang migrasi | Pelajaran 3.20 dengan peer yang dibekukan dalam lima bahasa | [`20-migrate-legacy-peer/`](../03-GettingStarted/20-migrate-legacy-peer/README.md) | Python 25; TypeScript 30; C# 7; Rust 13; Java 19 | Lulus |
| §2 | Kartu migrasi SDK | Kartu TypeScript, Python, C#, Rust dan Java; Go/catatan referensi Ruby; catatan tingkat dan tooling | [`cards/`](../../../03-GettingStarted/20-migrate-legacy-peer/cards) | Suite pelajaran 3.20 | Lulus |
| §2, §4 | C# 2.4.1 | Pin dipindahkan dari 2.4.0 setelah pengujian regresi; paket Tasks ditambahkan | `.csproj` file di bawah modul 03–05 | Suite NuGet | Lulus |
| §3 | Baris matriks celah | Semua 36 baris kini OK dengan catatan yang tersisa | Lihat [matriks celah](#updated-gap-matrix) | Seperti tercantum | Lulus |
| §4 | Probe kesiapan 3.18 | Probe menunggu respons nyata; tidak ada assertion yang dilonggarkan | [`readiness.py`](../../../03-GettingStarted/18-multi-round-trip/readiness.py) | uji coba §10 | Lulus |
| §4 | Paritas Java dan Rust | Java 3.17 khusus Core/fixture 3.18 dan port Java 3.20 untuk peer lama; Rust 3.17 dengan pilihan Discover | `17-stateless-core/solution/{java,rust}`, `18-multi-round-trip/solution/java`, `20-migrate-legacy-peer/solution/java` | Suite Maven dan Cargo | Lulus |
| §4 | Catatan kehati-hatian layanan ter-host | Halaman Foundry menyatakan bahwa revisi endpoint ter-host tidak dibuktikan | [`16-foundry-toolbox`](../03-GettingStarted/16-foundry-toolbox/README.md), [`mcp-foundry-toolbox`](../05-AdvancedTopics/mcp-foundry-toolbox/README.md) | Tidak ada (prosa) | Selesai |
| §5 | 3.14, 5.4, 5.6, 3.2, 3.13 | Label navigasi lama dihentikan, URL dipertahankan; kalimat siklus hidup ditulis ulang | README pelajaran | Tidak ada (prosa) | Selesai |
| §5 | Waktu nyata dan sidecar | "Tanya lagi nanti", "beri tahu saya saat berubah", "beri tahu saya perkembangannya" secara berdampingan, masing-masing dengan satu jejak kegagalan | [`traces/`](../../../05-AdvancedTopics/mcp-realtimestreaming/traces/test_traces.py) | `test_traces.py` (20) | Lulus |
| §6.4 | Persetujuan mode URL | Mode formulir vs URL, tujuan persis, persetujuan, tanpa prefetch, coba lagi untuk hasil | `18-multi-round-trip/solution/{python,java}` | `test_url_mode.py` (22), `UrlClientTest` | Lulus |
| §6.6 | Discover bukanlah kepercayaan | Registry, Kartu Server, `server/discover` dan `tools/list` dibandingkan; lokal `server.json` | [`discover-vs-trust/`](../06-CommunityContributions/discover-vs-trust/README.md) | `test_discover_vs_trust.py` (37) | Lulus |
| §6.8 | Pilihan elektif Enterprise | Delegasi pengguna, M2M, EMA ID-JAG, tiga audiens, fallback | [`mcp-enterprise-auth/`](../05-AdvancedTopics/mcp-enterprise-auth/README.md) | Python 33, TypeScript 13 | Lulus |
| §6.9 | Dua replika | Proses terpisah, penyimpanan bersama, replika yang didaur ulang, latensi, dan jejak | [`two-replicas/`](../11-MCPServerHandsOnLabs/10-Deployment/two-replicas/README.md) | `test_two_replicas.py` (7) | Lulus; ACA BELUM TERVERIFIKASI |
| §3 | Desain alat | Hasil terstruktur dan keamanan skema | [`tool-design/`](../08-BestPractices/tool-design/README.md) | `test_tool_design.py` (37) | Lulus |
| §3 | Ekstensi beta | Perbandingan berlabel tahap dan satu pilihan elektif Events | [`mcp-beta-extensions/`](../05-AdvancedTopics/mcp-beta-extensions/README.md) | `test_events.py` (17) | Lulus |
| §3, §7 | Gerbang kesesuaian | Suite klien dan server yang dipatok; kontrol negatif; streaming/identitas/perbaikan asal di server kanonis | [`conformance.yml`](../../../.github/workflows/conformance.yml), [`client.py`](../../../.github/conformance/client.py), [gateway](../../../03-GettingStarted/17-stateless-core/solution/python/server.py) | 32 skenario klien, 37 skenario server fixture, kedua kontrol negatif, dan pengujian regresi gateway | Fixture lulus tanpa masalah; contoh pelajaran mempertahankan 29 pemeriksaan dasar dengan cakupan eksplisit |
| §7 Mendatang | Pengamatan jarak jauh bertanggal | Merekam probe discovery bulan Juli yang ditolak dan koneksi lama yang dipilih secara independen, yang menegosiasikan 2025-06-18; tanpa kredensial atau pemanggilan alat | [`remote-observations/`](../03-GettingStarted/20-migrate-legacy-peer/remote-observations/README.md), [`observe_learn.py`](../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/observe_learn.py) | Lima `RemoteObservationTests` dalam suite migrasi 25 pengujian; hanya peer lokal dan frame yang dipertahankan | Lulus; tidak ada pernyataan tentang dukungan jarak jauh bulan Juli |
| §8 | Cakupan | Setiap item daftar periksa dipetakan | Lihat [cakupan](#coverage-of-the-normative-checklist) | Seperti tercantum | Selesai |
| §0.7 | Panduan kontributor | Cakupan 00–12, tabel SDK bertanggal, aturan penggantian | [AGENTS.md](../AGENTS.md), [changelog](../changelog.md) | Tidak ada (prosa) | Selesai |
| §10 | Perbaikan koleksi | Tanpa pembungkus `pytest` di modul 05 hanya menjalankan suite modul | [`pytest.ini`](../../../05-AdvancedTopics/pytest.ini) | 33 lulus | Lulus |

## Definisi roadmap tentang selesai

| Fase | Definisi selesai | Status |
| --- | --- | --- |
| Sekarang | Tidak ada klaim handshake universal atau pemanggilan pertama pada jalur pembelajar | Terpenuhi: pelajaran Inspector dan klien ditulis ulang; transkrip bersama mengirim `tools/list` pertama |
| Sekarang | Pengujian cache gagal jika kunci digunakan lintas prinsipal | Terpenuhi: `test_caching.py` pengujian partisi dan pergantian pemanggil |
| Sekarang | CI mencantumkan versi upstream, revisi, dan skenario yang tepat; fixture negatif membuat job gagal | Terpenuhi: `conformance.yml` mematok versi, revisi, dan kumpulan persyaratan; `broken_server.py` gagal `sep-2575`. [bukti GitHub Actions](#observed-github-actions) pada revisi yang dinyatakan |
| Sekarang | Patch .NET dievaluasi | Terpenuhi: 2.4.1 ditinjau dan pin diperbarui |
| Selanjutnya | Dua alur terpisah direkam | Terpenuhi: perekam wire 3.19 |
| Selanjutnya | Sebuah tugas tetap ada setelah klien dimulai ulang; Tasks tidak digunakan tanpa opt-in | Terpenuhi: `test_tasks.py` |
| Selanjutnya | Header/konsistensi body dan identitas diverifikasi | Terpenuhi: pengujian gateway |
| Selanjutnya | Tidak ada pengujian yang memerlukan kredensial produksi | Terpenuhi: hanya penerbit lokal, peer loopback, dan data beku |
| Nanti | Matriks kapabilitas dengan bukti atau alasan BELUM DIVERIFIKASI untuk setiap sel | Terpenuhi: [matriks kapabilitas](../03-GettingStarted/20-migrate-legacy-peer/capability-matrix.md) |
| Nanti | Observasi jarak jauh bertanggal | Terpenuhi untuk endpoint Learn publik: [frame bertanggal UTC dan reproduksi](../03-GettingStarted/20-migrate-legacy-peer/remote-observations/README.md) pisahkan probe Juli yang diperkirakan tidak didukung dari katalog 2025-06-18. Foundry dan host interaktif tetap BELUM DIVERIFIKASI |
| Nanti | Periksa kembali ekstensi Beta dan target Maret 2027 setelah publikasi | Ditunda sampai ada revisi stabil yang diberi tag, sesuai persyaratan brief |

### Penerimaan implementasi yang telah direkonsiliasi

Gerbang smoke server fase Sekarang bukan keseluruhan rekomendasi §3. Tindak lanjut
menyediakan klien SDK yang menyadari skenario, semua 32 skenario klien yang diwajibkan,
pekerjaan CI klien terpisah, dan hasil yang disimpan. Keterbatasan kesesuaian
[kesesuaian](../.github/conformance/README.md#read-the-results-with-care)
masih memisahkan cakupan fixture lengkap dari server keranjang kanonis, serta
skenario informasional yang tidak didukung dari kegagalan yang diwajibkan.

Entri implementasi yang sebelumnya terbuka direkonsiliasi dengan commit-nya
dan bukti eksekusi. Pelacakan terjemahan dikecualikan atas permintaan pengguna
karena terjemahan dibuat secara otomatis.

## Keputusan dan default yang masih terbuka

Para pemelihara harus mengonfirmasi default ini.

1. **Gerbang interoperabilitas wajib:** Python plus TypeScript. Target kesesuaian kanonis
   adalah server Python pelajaran 3.17.
2. **Ekstensi yang dijamin:** Apps (Stabil) dan Tasks (Beta). Selebihnya bersifat
   opsional.
3. **Deployment cloud berbayar:** opsional, bukan hasil yang dinilai.
4. **Tidak ada jaminan untuk setiap sel:** Batas ekstensi Java, dua catatan
   tentang host, dan modul Go yang belum ada disebutkan dalam matriks kapabilitas.
5. **Pin kesesuaian:** brief menyebut v0.1.16, yang mendahului rangkaian persyaratan Juli. Gerbang ini mem-pin
   pada `0.2.0-alpha.12` di `c37eec8` dengan
   `--requirements 2026-07-28`. Ganti dengan rilis stabil pertama yang
   memuat rangkaian Juli.

### Catatan pemelihara

- TypeScript, C# dan Rust `Auto` kembali ke `initialize` setelah stdio
  `-32010`. Lab mengantisipasi penurunan tersebut; penjagaan ini adalah praktik, bukan aturan
  spesifikasi. Belum ada issue yang diajukan ke upstream.
- Proxy npm internal muncul di `resolved` URL beberapa berkas lock.
- Contoh Aspire dan Foundry masih menarik paket MCP lama secara transitif.
- `openai==3.61.0` (pin Dependabot upstream) tidak ada di
  mirror mesin build; instalasi CI modul 05 tidak dapat direproduksi secara lokal.
- markdownlint (aturan default) tidak menunjukkan pelanggaran aturan baru dibandingkan dengan commit dasar
  kecuali panjang baris (MD013, yang merupakan baseline lama) dan satu MD034 di
  `08-BestPractices/tool-design/README.md`. Email tanpa tanda kurung itu memang sengaja dipertahankan:
  `test_lesson_readme_lists_every_fixture_request` memeriksa bahwa README
  memuat setiap permintaan fixture secara verbatim.

## Item BELUM DIVERIFIKASI

| Item | Alasan |
| --- | --- |
| Eksekusi lokal Windows pada Python 3.13.17 | Hanya 3.13.14 yang tersedia secara lokal; alur kerja Linux yang diamati dikonfigurasi untuk 3.13.17 |
| Pemulihan dari npm dan PyPI publik | Pemulihan menggunakan mirror internal |
| Skenario informasional gerbang klien | Tujuh ekstensi yang belum diimplementasikan/kasus pascarilis dipertahankan sebagai tidak didukung, bukan dinilai untuk Juli. Skenario wajib diuji |
| Inspector 2.17.0 | Memerlukan sesi browser interaktif |
| Kebijakan APIM | Tidak diterapkan; memerlukan gateway berbayar |
| Deployment ACA dua replika | Opsional dan berbayar |
| Entra atau Okta sungguhan, SAML, alur browser PKCE | Hanya penerbit lokal, sesuai rancangan |
| Contoh Rust Windows lokal yang memerlukan kompiler C | Tidak ada kompiler di mesin lokal; pekerjaan CI contohnya lolos di Linux pada revisi yang disebutkan |
| Integrasi host AI Toolkit modul 10 | Pekerjaan CI contoh offline-nya lolos; itu tidak menguji host AI Toolkit yang sebenarnya |
| Revisi host Foundry dan interoperabilitas host interaktif | Observasi jarak jauh bertanggal hanya mencakup endpoint Learn publik dan klien SDK Python; tidak ada endpoint tenant, kredensial sungguhan, Inspector, atau VS Code yang digunakan |
| Java 3.20: Spring AI `protocol: MODERN`; `-32022`, `-32020`, `-32021` dari peer sungguhan | Suite ini menggunakan SDK secara langsung; tidak ada peer beku yang mengirimkan kesalahan tersebut, jadi transport stub digunakan untuk mencakupnya |
| Spesifikasi Tasks di luar `ext-tasks@cc9aaac` | Ekstensi Beta dapat berubah |
| Tasks TypeScript atau Rust; Rust 3.18; langganan non-Python | Di luar bahasa yang diwajibkan dalam brief |

## Tindak lanjut terjemahan

Dikecualikan atas permintaan pengguna: terjemahan dibuat secara otomatis.
Tidak ada berkas terjemahan atau konfigurasi terjemahan yang diubah.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan layanan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Meskipun kami berupaya untuk mencapai akurasi, harap diketahui bahwa terjemahan otomatis mungkin mengandung kesalahan atau ketidakakuratan. Dokumen asli dalam bahasa aslinya harus dianggap sebagai sumber yang sah. Untuk informasi penting, disarankan menggunakan terjemahan profesional oleh manusia. Kami tidak bertanggung jawab atas kesalahpahaman atau penafsiran yang keliru yang timbul dari penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->