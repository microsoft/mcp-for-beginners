# Matriks keupayaan: perkara yang dibuktikan oleh setiap bahasa

Pelajaran ini menyasarkan [Spesifikasi MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Halaman ini menunjukkan tingkah laku MCP yang `2026-07-28` dibuktikan oleh kursus ini dalam setiap
bahasa, dan caranya. Setiap sel ialah salah satu daripada:

- **Diuji**: ujian dalam CI sampel menjalankan tingkah laku tersebut dan gagal atas
  sebab yang betul. Sel menamakan ujian itu.
- **Tidak disokong seperti yang dijangka**: SDK yang dipinkan tidak menawarkan ciri itu. Ini ialah
  had yang diketahui, bukannya kegagalan.
- **Belum dibina**: kursus ini tidak mempunyai sampel untuk pasangan ini. Sel memberikan
  sebabnya.
- **BELUM DISAHKAN**: terdapat sampel atau petikan, tetapi tiada ujian dalam repositori ini
  menjalankan tingkah laku tersebut. Sel memberikan sebabnya.

Go hanyalah lajur rujukan. Kursus ini tiada laluan Go, jadi tiada sel Go yang
dinilai. Lihat [nota rujukan Go dan Ruby](cards/reference-go-ruby.md).

Semakan terakhir pada 2026-12-05 berdasarkan pin dalam [AGENTS.md](../../AGENTS.md):
Python `mcp` 2.3.0, TypeScript 2.4.0 dengan penyesuai Node 2.1.2, C# 2.4.1, Java
2.2.0, dan Rust `rmcp` 3.12.1. Semua sel “Diuji” lulus dalam larian CI sampel tempatan
pada 2026-12-04 dan 2026-12-05.

> [!IMPORTANT]
> Matriks ini tidak menjamin setiap sel. API moden Java 2.2.0 tidak menyokong Tasks
> dan dua endpoint Foundry yang dihoskan tidak mengesahkan revisi wayar; kursus ini
> juga tiada modul Go. Tetapkan semula garis asas halaman ini hanya berdasarkan
> revisi MCP stabil yang bertag.

## Protokol teras

| Tingkah laku | Python | TypeScript | C# | Java | Rust | Go (rujukan) |
| --- | --- | --- | --- | --- | --- | --- |
| Transkrip wayar sembilan langkah yang dikongsi: penemuan, `_meta`, `-32022`, `tools/list` sebagai permintaan moden pertama, identiti pilihan | Diuji: [`test_transcript.py`](../../../../03-GettingStarted/17-stateless-core/test_transcript.py) berdasarkan `solution/python` | Diuji: `npm test` dijalankan `test_transcript.py` berdasarkan `solution/typescript` | Diuji: `test_transcript.py` berdasarkan `solution/dotnet` | Diuji: `test_transcript.py` berdasarkan `solution/java` | Diuji: `test_transcript.py` berdasarkan `solution/rust` | Rujukan sahaja |
| Pemegang tanpa keadaan yang terikat kepada pemanggil merentas replika (M1) | Diuji: [`17 test_protocol.py`](../../../../03-GettingStarted/17-stateless-core/test_protocol.py) `test_http_two_replicas_and_boundaries` | Diuji: skrip yang sama melalui `npm test` | Diuji: skrip yang sama terhadap `solution/dotnet` | Diuji: `StatelessServerTest.handleIsBoundToTheCallerAcrossReplicas` | Diuji: `tests/wire.rs` `http_gateway_spreads_calls_and_binds_handles_to_callers` | Rujukan sahaja |
| Semakan versi bagi setiap permintaan melalui stdio (M2) | Diuji: `17 test_protocol.py` | Diuji, dengan penyelesaian sementara berlabel: SDK 2.4.0 `serveStdio` hanya menyemak permintaan pertama. Lihat [kad TypeScript](cards/typescript.md#known-issue-sdk-240-stdio-checks-the-version-only-while-opening). | Diuji: `17 test_protocol.py` | Diuji: `17 test_protocol.py` | Diuji: `17 test_protocol.py` | Rujukan sahaja |
| Klien SDK meminkan revisi (`ProtocolVersion`, output berstruktur boleh nol, kandungan beranotasi) | Diuji: [`test_migration.py`](../../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/test_migration.py) `test_sdk_pinned_mode_skips_the_probe_so_the_trace_guard_catches_it` | Diuji: [`protocol.test.mjs`](../../../../03-GettingStarted/tests/javascript/protocol.test.mjs) | Diuji: [`SdkContractSmoke.cs`](../../../../03-GettingStarted/tests/dotnet/SdkContractSmoke.cs) `ProtocolVersionPinAsync`, `NullableStructuredOutputAsync`, `AnnotatedContentAsync` | BELUM DISAHKAN: kad Java menunjukkan klien moden, tetapi hanya pelayan dan klien URL mempunyai ujian | Diuji: `tests/wire.rs` `stdio_client_discovers_and_completes_the_flow` | Rujukan sahaja |
| Sandaran untuk rakan lama, perlindungan penurunan taraf senyap, tidak disokong berbanding gagal (pelajaran 3.20) | Diuji: [`test_migration.py`](../../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/test_migration.py), 25 ujian termasuk semakan bukti jauh bertarikh | Diuji: [`solution/typescript`](solution/typescript/README.md), 30 `node --test` kes, termasuk ralat kebenaran yang tidak pernah menyebabkan penurunan taraf dan respons buruk `structuredContent` | Diuji: [`solution/csharp`](solution/csharp/README.md) `SelfTest.cs`, 7 semakan; SDK membuat sandaran apabila ralat prob stdio berlaku `-32010` jadi pembalut makmal menolaknya | Diuji: [`solution/java`](solution/java/README.md), 19 ujian JUnit pada API moden SDK 2.2.0; tiada sandaran automatik, jadi penurunan taraf memerlukan pilihan ikut serta secara jelas dan klien ketat akan gagal dengan nyata | Diuji: [`solution/rust`](solution/rust/README.md), 13 `cargo test` kes; `Discover` menolak `-32010`, `Auto` membuat sandaran | Rujukan sahaja |
| Pematuhan huluan, `0.2.0-alpha.12` pada `c37eec8` | Diuji: 32 senario klien SDK wajib dan kawalan negatif bagi kedua-dua peranan dalam [`conformance.yml`](../../../../.github/workflows/conformance.yml). Lekapan rujukan lulus 37/37 senario pelayan wajib tanpa garis asas; ini tidak mengesahkan pelayan bakul kanonik, yang masih mempunyai 29 semakan berlabel `not implemented in lesson scope`. [Satu olokan abah-abah klien ditandakan secara jelas sebagai legasi](../../.github/conformance/README.md#sdk-client-and-negative-client) | Belum dibina: satu bahasa kanonik mengikut reka bentuk | Belum dibina: satu bahasa kanonik mengikut reka bentuk | Belum dibina: satu bahasa kanonik mengikut reka bentuk | Belum dibina: satu bahasa kanonik mengikut reka bentuk | Rujukan sahaja |

## Corak interaksi

| Tingkah laku | Python | TypeScript | C# | Java | Rust | Go (rujukan) |
| --- | --- | --- | --- | --- | --- | --- |
| MRTR `input_required`, ID permintaan baharu, keadaan terikat legap (M7) | Diuji: [`18 test_protocol.py`](../../../../03-GettingStarted/18-multi-round-trip/test_protocol.py) | Diuji: `npm test` dijalankan `18 test_protocol.py` | Diuji: `18 test_protocol.py` terhadap `solution/dotnet` | Belum dibina: sampel Java 3.18 hanya klien mod URL | Belum dibina: tiada sampel Rust 3.18; [kad Rust](cards/rust.md) menamakan jenis respons yang menyokong MRTR | Rujukan sahaja |
| Tidak diketahui `resultType` ditolak; ketiadaan bermakna lengkap hanya bagi rakan terdahulu (M8) | Diuji: [`test_result_type.py`](../../../../03-GettingStarted/18-multi-round-trip/solution/python/test_result_type.py) | Belum dibina | Belum dibina | Diuji: [`parity_check.py`](../../../../03-GettingStarted/18-multi-round-trip/solution/java/parity_check.py) menulis semula satu `resultType` | Belum dibina | Rujukan sahaja |
| Elicitasi mod URL: destinasi tepat, persetujuan, tiada pramuat, cuba semula untuk mendapatkan hasil (m11) | Diuji: [`test_url_mode.py`](../../../../03-GettingStarted/18-multi-round-trip/solution/python/test_url_mode.py) | Belum dibina | Belum dibina | Diuji (kesetaraan klien): `UrlClientTest` dan `parity_check.py` | Belum dibina | Rujukan sahaja |
| `subscriptions/listen`: akui, tapis, dengar semula, tiada main semula; kemajuan pada strim panggilan (M4, M9) | Diuji: [`test_subscriptions.py`](../../../../03-GettingStarted/19-subscriptions/solution/python/test_subscriptions.py) | Belum dibina: arahan ringkas meminta TS atau Python | Belum dibina | Belum dibina | Belum dibina | Rujukan sahaja |
| Cache peribadi merentas konteks kebenaran; `listChanged` dibatalkan sekali (m5) | Diuji: [`test_caching.py`](../../../../04-PracticalImplementation/samples/python/tests/test_caching.py) | Diuji: [`cache.test.ts`](../../../../04-PracticalImplementation/caching/typescript/test/cache.test.ts) | Belum dibina | Belum dibina | Belum dibina | Rujukan sahaja |

## Sambungan

| Tingkah laku | Python | TypeScript | C# | Java | Rust | Go (rujukan) |
| --- | --- | --- | --- | --- | --- | --- |
| MCP Apps (Stabil) dengan sandaran teks | Belum dibina | Diuji: [`server.test.mjs`](../../../../03-GettingStarted/15-mcp-apps/code/typescript/my-app/server.test.mjs) | Belum dibina | Belum dibina | Belum dibina | Rujukan sahaja |
| Tasks (Beta): ikut serta, tinjau, `tasks/update`, batalkan, ikatan pemanggil, mulakan semula (M6) | Diuji: [`test_tasks.py`](../../../../05-AdvancedTopics/mcp-tasks/solution/python/test_tasks.py) | Belum dibina | Diuji: [`SelfTest.cs`](../../../../05-AdvancedTopics/mcp-tasks/solution/csharp/SelfTest.cs) dengan `ModelContextProtocol.Extensions.Tasks` | Tidak disokong seperti yang dijangka: API moden SDK Java 2.2.0 tidak mempunyai Tasks | Belum dibina | Rujukan sahaja |
| Rundingan sambungan dengan dan tanpa sambungan itu (m1) | Diuji: `test_tasks.py` `test_without_opt_in_same_call_returns_complete_result_and_creates_no_task`; [`test_events.py`](../../../../05-AdvancedTopics/mcp-beta-extensions/solution/python/test_events.py) `test_core_is_unchanged_when_the_extension_is_not_offered` | Belum dibina | Diuji: `SelfTest.cs` | Tidak disokong seperti yang dijangka: tiada ujian sambungan Java | Belum dibina | Rujukan sahaja |
| Peristiwa (Beta) pilihan | Diuji: `test_events.py` | Belum dibina | Belum dibina | Belum dibina | Belum dibina | Rujukan sahaja |
| Kebenaran Terurus Perusahaan dan kelayakan klien (Stabil) | Diuji: [`test_enterprise_auth.py`](../../../../05-AdvancedTopics/mcp-enterprise-auth/solution/python/test_enterprise_auth.py) | Diuji: [`enterprise-auth.test.ts`](../../../../05-AdvancedTopics/mcp-enterprise-auth/solution/typescript/test/enterprise-auth.test.ts), kontrak teras sahaja | Belum dibina | Belum dibina | Belum dibina | Rujukan sahaja |

## Pengangkutan, gerbang dan kebenaran

| Tingkah laku | Python | TypeScript | C# | Java | Rust | Go (rujukan) |
| --- | --- | --- | --- | --- | --- | --- |
| `Mcp-Method`, `Mcp-Name`, `Mcp-Param-*` sepadankan isi; `400` dengan `-32020` (m4) | Diuji: [`test_gateway.py`](../../../../05-AdvancedTopics/mcp-gateway-policy/solution/python/test_gateway.py) | Diuji: [`gateway.test.ts`](../../../../05-AdvancedTopics/mcp-gateway-policy/solution/typescript/test/gateway.test.ts) | Belum dibina | Belum dibina | Belum dibina | Rujukan sahaja |
| Pengepala terunjur tidak pernah memberikan kebenaran; penolakan skop dan peningkatan tahap | Diuji: `test_gateway.py` | Diuji: `gateway.test.ts` | Belum dibina | Belum dibina | Belum dibina | Rujukan sahaja |
| Konteks jejak W3C merentasi lompatan (m2) | Diuji: `test_gateway.py`; [`test_two_replicas.py`](../../../../11-MCPServerHandsOnLabs/10-Deployment/two-replicas/solution/python/test_two_replicas.py) | Diuji: `gateway.test.ts` | Belum dibina | Belum dibina | Belum dibina | Rujukan sahaja |
| RFC 9207 `iss` semakan sebelum permintaan token (m7) | Diuji: `test_gateway.py` ujian peningkatan tahap; `test_enterprise_auth.py` | Diuji: [`flow.test.ts`](../../../../02-Security/samples/cimd-dcr-auth/test/flow.test.ts); `enterprise-auth.test.ts` `rejects an iss mismatch before any token request` | Belum dibina | Belum dibina | Belum dibina | Rujukan sahaja |
| CIMD dahulu, DCR sebagai sandaran keserasian (D4, m8) | Diuji: `test_enterprise_auth.py` ujian pendaftaran | Diuji: [`registration.test.ts`](../../../../02-Security/samples/cimd-dcr-auth/test/registration.test.ts), [`dcr.test.ts`](../../../../02-Security/samples/cimd-dcr-auth/test/dcr.test.ts) | Belum dibina | Belum dibina | Belum dibina | Rujukan sahaja |

## Pemerhatian jauh

Pada **2026-12-05 pada 01:47 UTC**, Python `mcp==2.3.0` memerhatikan endpoint Microsoft Learn awam.
Tangkapan bertarikh dan [penghasilan semula](remote-observations/README.md)
membezakan prob moden yang gagal daripada sambungan legasi yang dipilih secara jelas.

| Tingkah laku jauh | Bukti dan status |
| --- | --- |
| Julai `server/discover` | Diperhatikan tidak disokong: HTTP 200 membawa `-32601`. Klien ketat menolak penurunan taraf; sokongan pada bulan Julai tidak dipastikan. |
| Permulaan legasi dan penyenaraian katalog | Diperhatikan: sambungan berasingan merundingkan **2025-06-18** dan menyenaraikan tiga alat awam. Tiada alat dipanggil. |
| Kebenaran, langganan, sambungan dan pelaksanaan alat | BELUM DISAHKAN: metadata sahaja; keupayaan yang diiklankan tidak diuji. |
| Endpoint hos Foundry Toolbox | BELUM DISAHKAN: tiada endpoint projek atau kelayakan digunakan. [3.16](../16-foundry-toolbox/README.md) dan [Foundry toolbox 5.x](../../05-AdvancedTopics/mcp-foundry-toolbox/README.md) mengekalkan batasannya; kliennya menggunakan lekapan tempatan dalam CI. |
| Inspector, VS Code dan hos interaktif lain | BELUM DISAHKAN melalui pemerhatian ini: ia menggunakan klien SDK Python, bukan hos tersebut. |

Semakan tempatan `RemoteObservationTests` mengesahkan tangkapan ini tanpa menghubungi
Microsoft Learn, termasuk penegasan negatif yang tidak membuktikan sokongan pada bulan Julai
Endpoint yang dihoskan boleh berubah secara berasingan daripada SDK atau snapshot ini; jangan jadikan pemerhatian sebagai jaminan protokol.
Endpoint yang dihoskan boleh berubah secara berasingan daripada SDK atau snapshot ini; jangan jadikan pemerhatian sebagai jaminan protokol.

## Cara mengemas kini halaman ini

1. Tambah atau ubah sel hanya dengan ujian yang dijalankan oleh CI sampel, atau dengan alasan
   TIDAK DISAHKAN yang dinyatakan.
2. Catat tarikh dan pin SDK yang anda semak.
3. Jika SDK menambah ciri yang **Dijangka tidak disokong**, ubah sel
   hanya selepas ujian lulus.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan perkhidmatan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Walaupun kami berusaha untuk ketepatan, sila ambil maklum bahawa terjemahan automatik mungkin mengandungi kesilapan atau ketidaktepatan. Dokumen asal dalam bahasa asalnya harus dianggap sebagai sumber yang sahih. Untuk maklumat penting, terjemahan oleh manusia profesional adalah disyorkan. Kami tidak bertanggungjawab terhadap sebarang salah faham atau salah tafsir yang timbul daripada penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->