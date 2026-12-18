# Latihan peer lama di Rust

> Pelajaran ini menargetkan [spesifikasi MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Proyek Cargo ini menjalankan latihan peer lama/peer modern dengan
SDK Rust resmi, `rmcp` 3.12.1. Pengujian memulai peer Python yang dibekukan di
[`../python`](../../../../../../03-GettingStarted/20-migrate-legacy-peer/solution/python), terhubung menggunakan setiap mode siklus hidup rmcp, dan mencatat
setiap pesan JSON-RPC. Pengujian membuktikan revisi yang dijalankan, gagal jika terjadi
penurunan versi tanpa pemberitahuan, dan membedakan fitur yang tidak didukung dari fitur yang gagal.
Baca [pelajaran](../../README.md) dan
[kartu migrasi Rust](../../cards/rust.md) terlebih dahulu.

## Prasyarat

- Rust 1.100.1 (edisi 2024, `rust-version = "1.100"`). Crate ini menetapkan
  `rmcp = "=3.12.1"`, dan `Cargo.lock` disertakan dalam commit, jadi selalu teruskan
  `--locked`.
- Python 3.13 di `PATH` sebagai `python`. Peer hanya menggunakan pustaka standar,
  jadi tidak ada yang perlu dipasang. Untuk menggunakan interpreter lain, tetapkan variabel lingkungan `PYTHON`
  ke jalurnya.

Pengujian HTTP menggunakan transport reqwest rmcp tanpa TLS, jadi build tidak
memerlukan kompiler C. Pada toolchain Windows GNU, ikuti
[catatan toolchain Windows GNU](../../../17-stateless-core/solution/rust/README.md#windows-gnu-toolchain-notes)
dari pelajaran 17.

## Jalankan pengujian

Dari folder ini:

```powershell
cargo test --locked
```

Harapkan empat baris hasil, satu untuk setiap biner pengujian:

```text
test result: ok. 2 passed; 0 failed; ... (src\lib.rs unit tests)
test result: ok. 2 passed; 0 failed; ... (tests\http.rs)
test result: ok. 4 passed; 0 failed; ... (tests\outcomes.rs)
test result: ok. 5 passed; 0 failed; ... (tests\selection.rs)
```

`tests\selection.rs` memerlukan sekitar 13 detik, karena `Auto` menunggu 10 detik
untuk peer yang tidak merespons sebelum beralih kembali. Setiap startup dijalankan dengan batas waktu,
jadi peer yang bermasalah akan membuat pengujian gagal, bukan macet.

## Isi proyek

- [`src/lib.rs`](../../../../../../03-GettingStarted/20-migrate-legacy-peer/solution/rust/src/lib.rs) berisi helper. Helper tersebut meniru
  [`probe_client.py`](../../../../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/probe_client.py):
  - `Recording` membungkus transport klien rmcp apa pun dan menulis setiap pesan ke
    `Trace`, dengan bentuk yang sama `{"dir", "message"}` seperti rekaman jejak Python.
  - `connect` memanggil `serve_with_lifecycle` di dalam `tokio::time::timeout`.
  - `refuse_downgrade` gagal kecuali rmcp memilih 2026-07-28.
  - `prove_revision` dan `require_modern` menentukan hanya dari rekaman jejak
    revisi yang dijalankan.
  - `try_tool` dan `try_resources` mengembalikan `ok`, `unsupported`, atau `failed`.
  - `check_output` memeriksa `structuredContent` terhadap
    `outputSchema`milik alat tersebut. Cakupannya meliputi `type`, `properties`, `required`, dan `items`,
    yang cukup untuk alat dalam pelajaran ini. Gunakan validator JSON Schema lengkap
    di lingkungan produksi.
- [`tests/selection.rs`](../../../../../../03-GettingStarted/20-migrate-legacy-peer/solution/rust/tests/selection.rs) mencakup cara `Discover` dan `Auto`
  memilih revisi.
- [`tests/http.rs`](../../../../../../03-GettingStarted/20-migrate-legacy-peer/solution/rust/tests/http.rs) mencakup balasan Streamable HTTP.
- [`tests/outcomes.rs`](../../../../../../03-GettingStarted/20-migrate-legacy-peer/solution/rust/tests/outcomes.rs) mencakup hasil yang tidak didukung dan gagal
  serta skema output.

Peer-nya adalah:

| Peer | Perilaku |
| --- | --- |
| `auth_error_peer.py` dengan `WEATHER_TOKEN=let-me-in` | Server 2026-07-28 yang ketat. Server menolak `initialize` dengan `-32022`. Tanpa token tersebut, `get_forecast` mengembalikan `-32010`. |
| `legacy_peer.py --discover-error <reply>` | Server 2025-11-25 yang dibekukan, dengan hanya kemampuan `tools` . `<reply>` menentukan cara server menjawab `server/discover`. |
| `broken_peer.py --mode silent` | Membaca permintaan dan tidak pernah menjawab. |
| `http_peer.py --discover-status <status>` | Server Streamable HTTP 2025-11-25 yang dibekukan dan menjawab `server/discover` dengan `<status>`. |

## Hal yang dibuktikan setiap pengujian

| Pengujian | Hal yang dibuktikan | Aturan spesifikasi |
| --- | --- | --- |
| `discover_runs_2026_07_28_against_a_modern_peer` | `Discover` memilih 2026-07-28. Data di kabel berbentuk `server/discover`, `tools/list`, `tools/call`, tanpa `initialize`. `get_forecast` mengembalikan `structuredContent` yang cocok dengan `outputSchema`, dan `require_modern` menerima rekaman jejak tersebut. | Klien dua era "**SEBAIKNYA** melakukan probe dengan `server/discover` sebelum mengirim permintaan lain apa pun" ([stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)). |
| `auto_falls_back_where_discover_fails_loudly` | Terhadap `-32601`, `-32602`, dan `-32000`, `Discover` mengembalikan kesalahan peer setelah hanya mengirim `server/discover`. `Auto` mengirim `initialize` pada 2025-11-25 dan memilih 2025-11-25, serta `refuse_downgrade` menangkapnya. Hasil `{}` menghentikan kedua mode dengan `ExpectedInitResult`. Terhadap peer modern, `Auto` juga memilih 2026-07-28. | "Fallback **TIDAK BOLEH** bergantung pada satu kode kesalahan tertentu" ([stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)). Klien yang hanya mendukung versi modern terhadap server lama akan gagal: "Pada stdio, klien **SEBAIKNYA** mengirim `server/discover` terlebih dahulu agar gagal secara deterministik; kemudian klien menampilkan kesalahan yang dapat ditindaklanjuti kepada pengguna" ([versioning](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#backward-compatibility-with-initialization-based-versions)). |
| `unpinned_auto_asks_initialize_for_2026_07_28` | Tanpa `legacy_version`, fallback `initialize` meminta 2026-07-28, yaitu versi `ClientConfig` . Peer lama tetap menjawab 2025-11-25. | Perilaku SDK. Lihat [kartunya](../../cards/rust.md#how-discover-and-auto-select-a-revision). |
| `require_modern_rejects_a_legacy_trace` | Pemeriksa rekaman jejak menolak rekaman jejak 2025-11-25 meskipun pemanggilan alat berhasil. Pemanggilan yang gagal `Discover` menyisakan rekaman jejak yang belum terbukti, yang juga ditolak oleh pemeriksa. | Aturan versioning yang sama: tampilkan kesalahan yang dapat ditindaklanjuti, jangan diam-diam menjalankan program. |
| `silent_peers_are_bounded` | `Auto` beralih kembali setelah 10 detik tanpa respons. `Discover` tidak pernah mengembalikan hasil dengan sendirinya, jadi batas waktu pemanggil (3 detik di sini) menghentikannya. Setelah `Auto` beralih kembali, ia menunggu pada `initialize` tanpa batas waktunya sendiri, jadi peer yang macet hanya dihentikan oleh batas waktu pemanggil (13 detik di sini). | Peer yang "tidak merespons dalam batas waktu yang wajar" adalah peer lama ([stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)). |
| `http_401_and_403_stop_both_modes_without_a_fallback` | Status 401 atau 403 pada `server/discover` menghentikan kedua mode, dengan `WWW-Authenticate` tantangan dari `auth_challenge()`. Tidak satu pun mengirim `initialize`. | Status 401 dan 403 berasal dari [otorisasi](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization), bukan versioning, jadi bukan bukti era (kebijakan pelajaran). |
| `http_empty_400_fails_discover_and_lets_auto_fall_back` | rmcp mengubah status 400 kosong menjadi `-32600`. `Discover` mengembalikannya; `Auto` beralih kembali ke 2025-11-25. | Klien dua era "**BOLEH** mendeteksi era yang diterapkan server dengan mencoba permintaan modern terlebih dahulu. Pada `400 Bad Request`, klien **SEBAIKNYA** memeriksa isi respons sebelum beralih kembali" ([Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#backward-compatibility)). |
| `missing_features_are_unsupported_and_never_sent` | Peer lama tidak memiliki kemampuan `resources` dan tidak memiliki alat `get_alerts` . Keduanya `unsupported`, dan data di kabel tidak memiliki `resources/list` dan hanya memiliki satu `tools/call`, untuk `get_forecast`. | Kedua pihak **WAJIB** "Hanya gunakan kemampuan yang berhasil dinegosiasikan" ([siklus hidup 2025-11-25](https://modelcontextprotocol.io/specification/2025-11-25/basic/lifecycle#operation)). |
| `a_call_error_is_a_failure_not_a_downgrade` | Tanpa token tersebut, `get_forecast` mengembalikan `-32010`. Hasilnya `failed`, klien tetap menggunakan 2026-07-28, dan tidak ada yang mengirim `initialize`, pada kedua mode. | Hanya probe yang menentukan era. Pemanggilan yang gagal merupakan kegagalan untuk menyelidiki (kebijakan pelajaran). |
| `a_guarded_discover_fails_both_modes` | Saat peer menolak `server/discover` dengan `-32010`, `Discover` mengembalikan `-32010`. `Auto` menganggapnya sebagai peer lama, mengirim `initialize`, dan mengembalikan `LegacyFallbackFailed` dengan `-32010` serta peer ketat `-32022`. | Apa pun selain kesalahan modern yang dikenali "menunjukkan bahwa server adalah server lama" ([versioning](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#backward-compatibility-with-initialization-based-versions)). Kebijakan pelajaran tidak beralih kembali saat terjadi kesalahan izin; di Rust, gunakan `Discover` untuk itu. |
| `output_that_breaks_the_schema_is_a_failure` | Dengan `--bad-output`, `call_tool` mengembalikan `structuredContent` yang buruk sebagai keberhasilan. `try_tool` melaporkan `failed`, pada kedua era. | "Server **WAJIB** memberikan hasil terstruktur yang sesuai dengan skema ini. Klien **SEBAIKNYA** memvalidasi hasil terstruktur terhadap skema ini" ([tools](https://modelcontextprotocol.io/specification/2026-07-28/server/tools)). |

Kedua pengujian unit di `src/lib.rs` memeriksa `check_output` dan bahwa
`prove_revision` menandai permintaan tanpa versi 2026-07-28 `_meta` .

## Hal yang dilakukan dan tidak dilakukan rmcp

Kami mengamati perilaku berikut di rmcp 3.12.1. Baris sumber tersedia di
[kartu migrasi Rust](../../cards/rust.md).

- `Discover` tidak pernah beralih kembali. Ia mengembalikan kesalahan peer, dan tidak memiliki
  batas waktu sendiri.
- `Auto` beralih kembali pada kesalahan JSON-RPC apa pun terhadap probe, kecuali kesalahan modern
  , dan `-32022`, `-32021`. Pengujian menunjukkannya untuk `-32020`HTTP `-32601`,
  `-32602`, `-32000`, `-32600` (, serta). Ia juga beralih kembali setelah `-32010`10 detik tanpa respons. Batas waktu ini tidak dapat dikonfigurasi.
  Setelah
- beralih kembali, permintaan `Auto` tidak memiliki batas waktu. Bungkus `initialize` startup dalam
  pada kedua mode. `tokio::time::timeout` Keberhasilan yang bukan
- , misalnya `DiscoverResult`, menghentikan kedua mode `{}`dengan
  . Tabel stdio dalam pelajaran menganggap balasan itu sebagai balasan peer `ExpectedInitResult`lama, jadi
  tidak beralih kembali saat pelajaran menyatakan bahwa ia boleh melakukannya. `Auto` Melalui HTTP, status 401 atau 403 tetap menjadi kesalahan transport, jadi
- tidak `Auto` menurunkan versi.
  mengembalikan nilai `auth_challenge()` untuk keduanya, `WWW-Authenticate` tetapi
  hanya untuk 401. `is_authorization_required()` rmcp tidak memeriksa `true` terhadap
- pada klien. Validasi sendiri, seperti yang dilakukan `structuredContent` . `outputSchema` BELUM TERVERIFIKASI
  Platform lain `try_tool` Kami hanya menjalankan pengujian di Windows dengan toolchain

## . Build Linux, macOS, dan MSVC tidak

- **dijalankan..** Pemformatan dan lint
  `x86_64-pc-windows-gnu` serta
  tidak dipasang di toolchain validasi, jadi
- **dan.** `rustfmt` tidak `clippy` dijalankan.
  Tidak tercakup `cargo fmt --check` Pengujian tidak menjalankan `cargo clippy` percobaan ulang,
  atau
- **pada probe, ronde MRTR.** , atau ekstensi Tasks. Tidak ada peer beku dalam pelajaran ini yang menghasilkan balasan tersebut. `-32022` Platform lain
  `-32020` Kami hanya menjalankan pengujian pada Windows dengan toolchain `-32021` . Build Linux, macOS, dan MSVC tidak `input_required` dijalankan.
  Pemformatan dan lint tidak tercakup.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan layanan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Meskipun kami berupaya untuk mencapai akurasi, harap diketahui bahwa terjemahan otomatis mungkin mengandung kesalahan atau ketidakakuratan. Dokumen asli dalam bahasa aslinya harus dianggap sebagai sumber yang sah. Untuk informasi penting, disarankan menggunakan terjemahan profesional oleh manusia. Kami tidak bertanggung jawab atas kesalahpahaman atau penafsiran yang keliru yang timbul dari penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->