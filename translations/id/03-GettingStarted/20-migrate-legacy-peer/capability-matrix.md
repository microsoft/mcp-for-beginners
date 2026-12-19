# Matriks kapabilitas: hal yang dibuktikan oleh setiap bahasa

Pelajaran ini menargetkan [spesifikasi MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Halaman ini menunjukkan perilaku MCP mana yang `2026-07-28` dibuktikan oleh kursus ini di setiap
bahasa, dan bagaimana caranya. Setiap sel berisi salah satu dari berikut:

- **Diuji**: pengujian dalam CI sampel menguji perilaku tersebut dan gagal karena alasan yang
  tepat. Sel mencantumkan nama pengujian.
- **Diperkirakan tidak didukung**: SDK yang dipatok tidak menyediakan fitur tersebut. Ini adalah
  batasan yang diketahui, bukan kegagalan.
- **Belum dibuat**: kursus ini tidak memiliki sampel untuk pasangan ini. Sel memberikan
  alasannya.
- **BELUM TERVERIFIKASI**: ada sampel atau cuplikan, tetapi tidak ada pengujian di repositori ini yang
  menjalankan perilaku tersebut. Sel memberikan alasannya.

Go hanya menjadi kolom referensi. Kursus ini tidak memiliki jalur Go, jadi tidak ada sel Go yang
dinilai. Lihat [catatan referensi Go dan Ruby](cards/reference-go-ruby.md).

Terakhir diperiksa pada 2026-12-05 berdasarkan versi yang dipatok di [AGENTS.md](../../AGENTS.md):
Python `mcp` 2.3.0, TypeScript 2.4.0 dengan adaptor Node 2.1.2, C# 2.4.1, Java
2.2.0, dan Rust `rmcp` 3.12.1. Semua sel “Diuji” lulus dalam proses CI sampel lokal
pada 2026-12-04 dan 2026-12-05.

> [!IMPORTANT]
> Matriks ini tidak menjamin setiap sel. API modern Java 2.2.0 tidak mendukung Tasks
> dan dua endpoint Foundry terhosting tidak mengesahkan revisi protokol, sementara
> kursus ini tidak memiliki modul Go. Tetapkan ulang dasar halaman ini hanya terhadap revisi MCP stabil yang
> ditandai.

## Protokol inti

| Perilaku | Python | TypeScript | C# | Java | Rust | Go (referensi) |
| --- | --- | --- | --- | --- | --- | --- |
| Transkrip wire sembilan langkah bersama: penemuan, `_meta`, `-32022`, `tools/list` sebagai permintaan modern pertama, identitas opsional | Diuji: [`test_transcript.py`](../../../../03-GettingStarted/17-stateless-core/test_transcript.py) terhadap `solution/python` | Diuji: `npm test` dijalankan `test_transcript.py` terhadap `solution/typescript` | Diuji: `test_transcript.py` terhadap `solution/dotnet` | Diuji: `test_transcript.py` terhadap `solution/java` | Diuji: `test_transcript.py` terhadap `solution/rust` | Hanya referensi |
| Handle tanpa status yang terikat pada pemanggil di berbagai replika (M1) | Diuji: [`17 test_protocol.py`](../../../../03-GettingStarted/17-stateless-core/test_protocol.py) `test_http_two_replicas_and_boundaries` | Diuji: skrip yang sama melalui `npm test` | Diuji: skrip yang sama terhadap `solution/dotnet` | Diuji: `StatelessServerTest.handleIsBoundToTheCallerAcrossReplicas` | Diuji: `tests/wire.rs` `http_gateway_spreads_calls_and_binds_handles_to_callers` | Hanya referensi |
| Pemeriksaan versi per permintaan melalui stdio (M2) | Diuji: `17 test_protocol.py` | Diuji, dengan solusi sementara berlabel: SDK 2.4.0 `serveStdio` hanya memeriksa permintaan pertama. Lihat [kartu TypeScript](cards/typescript.md#known-issue-sdk-240-stdio-checks-the-version-only-while-opening). | Diuji: `17 test_protocol.py` | Diuji: `17 test_protocol.py` | Diuji: `17 test_protocol.py` | Hanya referensi |
| Klien SDK mematok revisi (`ProtocolVersion`, keluaran terstruktur yang nullable, konten beranotasi) | Diuji: [`test_migration.py`](../../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/test_migration.py) `test_sdk_pinned_mode_skips_the_probe_so_the_trace_guard_catches_it` | Diuji: [`protocol.test.mjs`](../../../../03-GettingStarted/tests/javascript/protocol.test.mjs) | Diuji: [`SdkContractSmoke.cs`](../../../../03-GettingStarted/tests/dotnet/SdkContractSmoke.cs) `ProtocolVersionPinAsync`, `NullableStructuredOutputAsync`, `AnnotatedContentAsync` | BELUM TERVERIFIKASI: kartu Java menampilkan klien modern, tetapi hanya server dan klien URL yang memiliki pengujian | Diuji: `tests/wire.rs` `stdio_client_discovers_and_completes_the_flow` | Hanya referensi |
| Fallback untuk peer lama, perlindungan downgrade senyap, tidak didukung versus gagal (pelajaran 3.20) | Diuji: [`test_migration.py`](../../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/test_migration.py), 25 pengujian termasuk pemeriksaan bukti jarak jauh bertanggal | Diuji: [`solution/typescript`](solution/typescript/README.md), 30 `node --test` kasus, termasuk kesalahan izin yang tidak pernah melakukan downgrade dan respons buruk `structuredContent` | Diuji: [`solution/csharp`](solution/csharp/README.md) `SelfTest.cs`, 7 pemeriksaan; SDK melakukan fallback saat terjadi kesalahan probe `-32010` stdio, sehingga wrapper lab menolaknya | Diuji: [`solution/java`](solution/java/README.md), 19 pengujian JUnit pada API modern SDK 2.2.0; tidak ada fallback otomatis, sehingga downgrade harus dipilih secara eksplisit dan klien ketat akan gagal dengan jelas | Diuji: [`solution/rust`](solution/rust/README.md), 13 `cargo test` kasus; `Discover` menolak `-32010`, `Auto` melakukan fallback | Hanya referensi |
| Kesesuaian upstream, `0.2.0-alpha.12` pada `c37eec8` | Diuji: 32 skenario klien SDK wajib dan kontrol negatif untuk kedua peran di [`conformance.yml`](../../../../.github/workflows/conformance.yml). Fixture referensi lulus 37/37 skenario server wajib tanpa baseline; ini tidak mensertifikasi server keranjang kanonis, yang mempertahankan 29 pemeriksaan berlabel `not implemented in lesson scope`. [Satu mock harness klien secara eksplisit menggunakan versi lama](../../.github/conformance/README.md#sdk-client-and-negative-client) | Belum dibuat: berdasarkan desain, hanya ada satu bahasa kanonis | Belum dibuat: berdasarkan desain, hanya ada satu bahasa kanonis | Belum dibuat: berdasarkan desain, hanya ada satu bahasa kanonis | Belum dibuat: berdasarkan desain, hanya ada satu bahasa kanonis | Hanya referensi |

## Pola interaksi

| Perilaku | Python | TypeScript | C# | Java | Rust | Go (referensi) |
| --- | --- | --- | --- | --- | --- | --- |
| MRTR `input_required`, ID permintaan baru, status terikat yang opak (M7) | Diuji: [`18 test_protocol.py`](../../../../03-GettingStarted/18-multi-round-trip/test_protocol.py) | Diuji: `npm test` dijalankan `18 test_protocol.py` | Diuji: `18 test_protocol.py` terhadap `solution/dotnet` | Belum dibuat: sampel Java 3.18 hanya berupa klien mode URL | Belum dibuat: tidak ada sampel Rust 3.18; [kartu Rust](cards/rust.md) menyebutkan tipe respons yang kompatibel dengan MRTR | Hanya referensi |
| Tidak diketahui `resultType` ditolak; ketiadaan hanya berarti selesai untuk peer versi lebih lama (M8) | Diuji: [`test_result_type.py`](../../../../03-GettingStarted/18-multi-round-trip/solution/python/test_result_type.py) | Belum dibuat | Belum dibuat | Diuji: [`parity_check.py`](../../../../03-GettingStarted/18-multi-round-trip/solution/java/parity_check.py) menulis ulang satu `resultType` | Belum dibuat | Hanya referensi |
| Elicitation mode URL: tujuan persis, persetujuan, tanpa prefetch, percobaan ulang untuk hasilnya (m11) | Diuji: [`test_url_mode.py`](../../../../03-GettingStarted/18-multi-round-trip/solution/python/test_url_mode.py) | Belum dibuat | Belum dibuat | Diuji (kesetaraan klien): `UrlClientTest` dan `parity_check.py` | Belum dibuat | Hanya referensi |
| `subscriptions/listen`: ack, filter, dengarkan ulang, tanpa pemutaran ulang; progres pada aliran pemanggilan (M4, M9) | Diuji: [`test_subscriptions.py`](../../../../03-GettingStarted/19-subscriptions/solution/python/test_subscriptions.py) | Belum dibuat: ringkasan meminta TS atau Python | Belum dibuat | Belum dibuat | Belum dibuat | Hanya referensi |
| Cache privat lintas konteks otorisasi; `listChanged` membatalkan validasi sekali (m5) | Diuji: [`test_caching.py`](../../../../04-PracticalImplementation/samples/python/tests/test_caching.py) | Diuji: [`cache.test.ts`](../../../../04-PracticalImplementation/caching/typescript/test/cache.test.ts) | Belum dibuat | Belum dibuat | Belum dibuat | Hanya referensi |

## Ekstensi

| Perilaku | Python | TypeScript | C# | Java | Rust | Go (referensi) |
| --- | --- | --- | --- | --- | --- | --- |
| MCP Apps (Stabil) dengan fallback teks | Belum dibuat | Diuji: [`server.test.mjs`](../../../../03-GettingStarted/15-mcp-apps/code/typescript/my-app/server.test.mjs) | Belum dibuat | Belum dibuat | Belum dibuat | Hanya referensi |
| Tasks (Beta): ikut serta secara opsional, polling, `tasks/update`, pembatalan, pengikatan pemanggil, mulai ulang (M6) | Diuji: [`test_tasks.py`](../../../../05-AdvancedTopics/mcp-tasks/solution/python/test_tasks.py) | Belum dibuat | Diuji: [`SelfTest.cs`](../../../../05-AdvancedTopics/mcp-tasks/solution/csharp/SelfTest.cs) dengan `ModelContextProtocol.Extensions.Tasks` | Diperkirakan tidak didukung: API modern SDK Java 2.2.0 tidak memiliki dukungan Tasks | Belum dibuat | Hanya referensi |
| Negosiasi ekstensi dengan dan tanpa ekstensi (m1) | Diuji: `test_tasks.py` `test_without_opt_in_same_call_returns_complete_result_and_creates_no_task`; [`test_events.py`](../../../../05-AdvancedTopics/mcp-beta-extensions/solution/python/test_events.py) `test_core_is_unchanged_when_the_extension_is_not_offered` | Belum dibuat | Diuji: `SelfTest.cs` | Diperkirakan tidak didukung: tidak ada pengujian ekstensi Java | Belum dibuat | Hanya referensi |
| Events (Beta) opsional | Diuji: `test_events.py` | Belum dibuat | Belum dibuat | Belum dibuat | Belum dibuat | Hanya referensi |
| Otorisasi Enterprise-Managed dan kredensial klien (Stabil) | Diuji: [`test_enterprise_auth.py`](../../../../05-AdvancedTopics/mcp-enterprise-auth/solution/python/test_enterprise_auth.py) | Diuji: [`enterprise-auth.test.ts`](../../../../05-AdvancedTopics/mcp-enterprise-auth/solution/typescript/test/enterprise-auth.test.ts), hanya kontrak inti | Belum dibuat | Belum dibuat | Belum dibuat | Hanya referensi |

## Transport, gateway, dan otorisasi

| Perilaku | Python | TypeScript | C# | Java | Rust | Go (referensi) |
| --- | --- | --- | --- | --- | --- | --- |
| `Mcp-Method`, `Mcp-Name`, `Mcp-Param-*` cocokkan dengan isi; `400` dengan `-32020` (m4) | Diuji: [`test_gateway.py`](../../../../05-AdvancedTopics/mcp-gateway-policy/solution/python/test_gateway.py) | Diuji: [`gateway.test.ts`](../../../../05-AdvancedTopics/mcp-gateway-policy/solution/typescript/test/gateway.test.ts) | Belum dibuat | Belum dibuat | Belum dibuat | Hanya referensi |
| Header yang diproyeksikan tidak pernah mengotorisasi; penolakan cakupan dan peningkatan autentikasi | Diuji: `test_gateway.py` | Diuji: `gateway.test.ts` | Belum dibuat | Belum dibuat | Belum dibuat | Hanya referensi |
| Konteks trace W3C melewati hop (m2) | Diuji: `test_gateway.py`; [`test_two_replicas.py`](../../../../11-MCPServerHandsOnLabs/10-Deployment/two-replicas/solution/python/test_two_replicas.py) | Diuji: `gateway.test.ts` | Belum dibuat | Belum dibuat | Belum dibuat | Hanya referensi |
| RFC 9207 `iss` pemeriksaan sebelum permintaan token (m7) | Diuji: `test_gateway.py` pengujian peningkatan autentikasi; `test_enterprise_auth.py` | Diuji: [`flow.test.ts`](../../../../02-Security/samples/cimd-dcr-auth/test/flow.test.ts); `enterprise-auth.test.ts` `rejects an iss mismatch before any token request` | Belum dibuat | Belum dibuat | Belum dibuat | Hanya referensi |
| CIMD terlebih dahulu, DCR sebagai fallback kompatibilitas (D4, m8) | Diuji: `test_enterprise_auth.py` pengujian pendaftaran | Diuji: [`registration.test.ts`](../../../../02-Security/samples/cimd-dcr-auth/test/registration.test.ts), [`dcr.test.ts`](../../../../02-Security/samples/cimd-dcr-auth/test/dcr.test.ts) | Belum dibuat | Belum dibuat | Belum dibuat | Hanya referensi |

## Pengamatan jarak jauh

Pada **2026-12-05 pukul 01:47 UTC**, Python `mcp==2.3.0` mengamati endpoint Microsoft Learn publik. Pengamatan
tersebut. Hasil [tangkapan bertanggal dan reproduksi](remote-observations/README.md)
membedakan probe modern yang gagal dari koneksi lama yang dipilih secara eksplisit.

| Perilaku jarak jauh | Bukti dan status |
| --- | --- |
| Juli `server/discover` | Teramati tidak didukung: HTTP 200 menyertakan `-32601`. Klien ketat menolak downgrade; dukungan Juli belum dipastikan. |
| Inisialisasi lama dan pencantuman katalog | Teramati: koneksi terpisah menegosiasikan **2025-06-18** dan mencantumkan tiga alat publik. Tidak ada alat yang dipanggil. |
| Otorisasi, langganan, ekstensi, dan eksekusi alat | BELUM TERVERIFIKASI: hanya metadata; kapabilitas yang diiklankan tidak diuji. |
| Endpoint terhosting Foundry Toolbox | BELUM TERVERIFIKASI: tidak ada endpoint proyek atau kredensial yang digunakan. [3.16](../16-foundry-toolbox/README.md) dan [Foundry toolbox 5.x](../../05-AdvancedTopics/mcp-foundry-toolbox/README.md) mempertahankan catatan kehati-hatiannya; kliennya menggunakan fixture lokal dalam CI. |
| Inspector, VS Code, dan host interaktif lainnya | BELUM TERVERIFIKASI melalui pengamatan ini: pengamatan menggunakan klien SDK Python, bukan host-host tersebut. |

Pemeriksaan lokal `RemoteObservationTests` memeriksa tangkapan ini tanpa menghubungi
Microsoft Learn, termasuk pernyataan negatif yang tidak membuktikan dukungan Juli
dukungan. Endpoint yang dihosting dapat berubah secara independen dari SDK-nya atau snapshot ini;
jangan mengangkat pengamatan menjadi jaminan protokol.

## Cara memperbarui halaman ini

1. Tambahkan atau ubah sel hanya jika ada pengujian yang dijalankan CI sampel, atau dengan alasan
   BELUM TERVERIFIKASI yang dinyatakan.
2. Catat tanggal dan pin SDK yang Anda periksa.
3. Jika SDK menambahkan fitur yang **Diperkirakan tidak didukung**, ubah sel
   hanya setelah pengujian berhasil.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan layanan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Meskipun kami berupaya untuk mencapai akurasi, harap diketahui bahwa terjemahan otomatis mungkin mengandung kesalahan atau ketidakakuratan. Dokumen asli dalam bahasa aslinya harus dianggap sebagai sumber yang sah. Untuk informasi penting, disarankan menggunakan terjemahan profesional oleh manusia. Kami tidak bertanggung jawab atas kesalahpahaman atau penafsiran yang keliru yang timbul dari penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->