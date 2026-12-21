# Latihan rakan setara lama dalam Rust

> Pelajaran ini menyasarkan [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Projek Cargo ini menjalankan latihan rakan setara lama dalam pelajaran ini/latihan rakan setara moden dengan
SDK Rust rasmi, `rmcp` 3.12.1. Ujian memulakan rakan setara Python yang dibekukan dalam
[`../python`](../../../../../../03-GettingStarted/20-migrate-legacy-peer/solution/python), menyambung dengan setiap mod kitar hayat rmcp, dan merekodkan
setiap mesej JSON-RPC. Ujian ini membuktikan semakan mana yang dijalankan, gagal jika berlaku
penurunan taraf secara senyap, dan melaporkan ciri yang tidak disokong secara berbeza daripada ciri yang gagal.
Baca [pelajaran](../../README.md) dan
[kad migrasi Rust](../../cards/rust.md) dahulu.

## Prasyarat

- Rust 1.100.1 (edisi 2024, `rust-version = "1.100"`). Crate ini menetapkan versi
  `rmcp = "=3.12.1"`, dan `Cargo.lock` telah dikomitkan, jadi sentiasa hantarkan
  `--locked`.
- Python 3.13 pada `PATH` sebagai `python`. Rakan setara hanya menggunakan pustaka standard,
  jadi tiada apa-apa yang perlu dipasang. Untuk menggunakan penterjemah lain, tetapkan pemboleh ubah `PYTHON`
  persekitaran kepada laluannya.

Ujian HTTP menggunakan pengangkutan reqwest rmcp tanpa TLS, jadi binaan tidak
memerlukan pengkompil C. Pada toolchain Windows GNU, ikuti
[nota toolchain Windows GNU](../../../17-stateless-core/solution/rust/README.md#windows-gnu-toolchain-notes)
daripada pelajaran 17.

## Jalankan ujian

Dari folder ini:

```powershell
cargo test --locked
```

Jangkakan empat baris keputusan, satu bagi setiap perduaan ujian:

```text
test result: ok. 2 passed; 0 failed; ... (src\lib.rs unit tests)
test result: ok. 2 passed; 0 failed; ... (tests\http.rs)
test result: ok. 4 passed; 0 failed; ... (tests\outcomes.rs)
test result: ok. 5 passed; 0 failed; ... (tests\selection.rs)
```

`tests\selection.rs` mengambil masa kira-kira 13 saat kerana `Auto` menunggu 10 saat
untuk rakan setara yang senyap sebelum beralih kepada pilihan sandaran. Setiap permulaan dijalankan dalam had masa,
jadi rakan setara yang rosak akan menyebabkan ujian gagal dan bukannya tergantung.

## Kandungan projek

- [`src/lib.rs`](../../../../../../03-GettingStarted/20-migrate-legacy-peer/solution/rust/src/lib.rs) mengandungi pembantu. Ia mencerminkan
  [`probe_client.py`](../../../../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/probe_client.py):
  - `Recording` membalut sebarang pengangkutan klien rmcp dan menulis setiap mesej ke
    `Trace`, dalam `{"dir", "message"}` bentuk yang sama seperti jejak Python.
  - `connect` memanggil `serve_with_lifecycle` di dalam `tokio::time::timeout`.
  - `refuse_downgrade` gagal melainkan rmcp memilih 2026-07-28.
  - `prove_revision` dan `require_modern` menentukan daripada jejak sahaja semakan mana yang
    dijalankan.
  - `try_tool` dan `try_resources` mengembalikan `ok`, `unsupported`, atau `failed`.
  - `check_output` menyemak `structuredContent` terhadap
    `outputSchema`alat tersebut. Ia merangkumi `type`, `properties`, `required`, dan `items`,
    yang memadai untuk alat dalam pelajaran ini. Gunakan pengesah Skema JSON penuh
    dalam persekitaran produksi.
- [`tests/selection.rs`](../../../../../../03-GettingStarted/20-migrate-legacy-peer/solution/rust/tests/selection.rs) merangkumi cara `Discover` dan `Auto`
  memilih semakan.
- [`tests/http.rs`](../../../../../../03-GettingStarted/20-migrate-legacy-peer/solution/rust/tests/http.rs) merangkumi balasan Streamable HTTP.
- [`tests/outcomes.rs`](../../../../../../03-GettingStarted/20-migrate-legacy-peer/solution/rust/tests/outcomes.rs) merangkumi hasil yang tidak disokong dan gagal
  serta skema output.

Rakan setaranya ialah:

| Rakan setara | Tingkah laku |
| --- | --- |
| `auth_error_peer.py` dengan `WEATHER_TOKEN=let-me-in` | Pelayan 2026-07-28 yang ketat. Pelayan ini menolak `initialize` dengan `-32022`. Tanpa token itu, `get_forecast` mengembalikan `-32010`. |
| `legacy_peer.py --discover-error <reply>` | Pelayan 2025-11-25 yang dibekukan dengan hanya keupayaan `tools` . `<reply>` menentukan cara pelayan menjawab `server/discover`. |
| `broken_peer.py --mode silent` | Membaca permintaan dan tidak pernah menjawab. |
| `http_peer.py --discover-status <status>` | Pelayan Streamable HTTP 2025-11-25 yang dibekukan, yang menjawab `server/discover` dengan `<status>`. |

## Perkara yang dibuktikan oleh setiap ujian

| Ujian | Perkara yang dibuktikan | Peraturan spesifikasi |
| --- | --- | --- |
| `discover_runs_2026_07_28_against_a_modern_peer` | `Discover` memilih 2026-07-28. Pada wayar, mesejnya ialah `server/discover`, `tools/list`, `tools/call`, tanpa `initialize`. `get_forecast` mengembalikan `structuredContent` yang sepadan dengan `outputSchema`, dan `require_modern` menerima jejak tersebut. | Klien dua era "**SEPATUTNYA** menguji dengan `server/discover` sebelum menghantar sebarang permintaan lain" ([stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)). |
| `auto_falls_back_where_discover_fails_loudly` | Terhadap `-32601`, `-32602`, dan `-32000`, `Discover` mengembalikan ralat rakan setara selepas hanya menghantar `server/discover`. `Auto` menghantar `initialize` pada 2025-11-25 dan memilih 2025-11-25, serta `refuse_downgrade` menangkapnya. Keputusan `{}` menghentikan kedua-dua mod dengan `ExpectedInitResult`. Terhadap rakan setara moden, `Auto` juga memilih 2026-07-28. | "Pilihan sandaran **TIDAK BOLEH** bergantung pada satu kod ralat tertentu" ([stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)). Klien yang hanya menyokong versi moden gagal apabila berhadapan dengan pelayan legasi: "Pada stdio, klien **SEPATUTNYA** menghantar `server/discover` terlebih dahulu untuk gagal secara deterministik; klien kemudian memaparkan ralat yang boleh ditindaklanjuti kepada pengguna" ([penseversian](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#backward-compatibility-with-initialization-based-versions)). |
| `unpinned_auto_asks_initialize_for_2026_07_28` | Tanpa `legacy_version`, pilihan sandaran `initialize` meminta 2026-07-28, iaitu `ClientConfig` versi tersebut. Rakan setara legasi masih menjawab dengan 2025-11-25. | tingkah laku SDK. Lihat [kad](../../cards/rust.md#how-discover-and-auto-select-a-revision). |
| `require_modern_rejects_a_legacy_trace` | Pengawal jejak menolak jejak 2025-11-25 walaupun panggilan alat berjaya. Panggilan yang gagal `Discover` meninggalkan jejak yang belum dibuktikan, yang turut ditolak oleh pengawal. | Peraturan penseversian yang sama: paparkan ralat yang boleh ditindaklanjuti, jangan teruskan secara senyap. |
| `silent_peers_are_bounded` | `Auto` beralih kepada pilihan sandaran selepas 10 saat tanpa respons. `Discover` tidak pernah kembali dengan sendirinya, jadi had pemanggil (3 saat di sini) menghentikannya. Selepas `Auto` beralih kepada pilihan sandaran, ia menunggu pada `initialize` tanpa had masa sendiri, jadi rakan setara yang tidak responsif hanya dihentikan oleh had pemanggil (13 saat di sini). | Rakan setara yang "tidak memberi respons dalam tempoh tamat masa yang munasabah" ialah legasi ([stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)). |
| `http_401_and_403_stop_both_modes_without_a_fallback` | 401 atau 403 pada `server/discover` menghentikan kedua-dua mod, dengan `WWW-Authenticate` cabaran daripada `auth_challenge()`. Kedua-duanya tidak menghantar `initialize`. | 401 dan 403 berpunca daripada [keizinan](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization), bukan penseversian, jadi ia bukan bukti era (dasar pelajaran). |
| `http_empty_400_fails_discover_and_lets_auto_fall_back` | rmcp menukar respons 400 yang kosong kepada `-32600`. `Discover` mengembalikannya; `Auto` beralih kepada 2025-11-25. | Klien dua era "**BOLEH** mengesan era yang dilaksanakan oleh pelayan dengan mencuba permintaan moden terlebih dahulu. Pada `400 Bad Request`, klien **SEPATUTNYA** memeriksa isi respons sebelum beralih kepada pilihan sandaran" ([Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#backward-compatibility)). |
| `missing_features_are_unsupported_and_never_sent` | Rakan setara legasi tiada keupayaan `resources` dan tiada alat `get_alerts` . Kedua-duanya `unsupported`, dan mesej pada wayar tidak mengandungi `resources/list` serta hanya satu `tools/call`, untuk `get_forecast`. | Kedua-dua pihak **MESTI** "Hanya gunakan keupayaan yang berjaya dirundingkan" ([kitar hayat 2025-11-25](https://modelcontextprotocol.io/specification/2025-11-25/basic/lifecycle#operation)). |
| `a_call_error_is_a_failure_not_a_downgrade` | Tanpa token itu, `get_forecast` mengembalikan `-32010`. Hasilnya ialah `failed`, klien kekal pada 2026-07-28, dan tiada apa-apa yang menghantar `initialize`, dalam kedua-dua mod. | Hanya probe yang menentukan era. Panggilan yang gagal bermaksud penyiasatan tidak berjaya (dasar pelajaran). |
| `a_guarded_discover_fails_both_modes` | Apabila rakan setara menolak `server/discover` dengan `-32010`, `Discover` mengembalikan `-32010`. `Auto` menganggapnya sebagai legasi, menghantar `initialize`, dan mengembalikan `LegacyFallbackFailed` dengan `-32010` serta `-32022`. | Apa-apa selain ralat moden yang dikenal pasti "menandakan pelayan legasi" ([penseversian](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#backward-compatibility-with-initialization-based-versions)). Dasar pelajaran tidak beralih kepada pilihan sandaran apabila berlaku ralat keizinan; dalam Rust, gunakan `Discover` untuk kes itu. |
| `output_that_breaks_the_schema_is_a_failure` | Dengan `--bad-output`, kaedah `call_tool` rmcp mengembalikan nilai `structuredContent` yang tidak sah itu sebagai kejayaan. `try_tool` melaporkan `failed`, dalam kedua-dua era. | "Pelayan **MESTI** menyediakan hasil berstruktur yang mematuhi skema ini. Klien **SEPATUTNYA** mengesahkan hasil berstruktur terhadap skema ini" ([alat](https://modelcontextprotocol.io/specification/2026-07-28/server/tools)). |

Dua ujian unit dalam `src/lib.rs` menyemak `check_output` dan bahawa
`prove_revision` menandakan permintaan tanpa versi 2026-07-28 `_meta` .

## Perkara yang dilakukan dan tidak dilakukan oleh rmcp

Kami memerhatikan tingkah laku ini dalam rmcp 3.12.1. Baris sumber terdapat dalam
[kad migrasi Rust](../../cards/rust.md).

- `Discover` tidak pernah beralih kepada pilihan sandaran. Ia mengembalikan ralat rakan setara dan tidak mempunyai
  had masa sendiri.
- `Auto` beralih kepada pilihan sandaran apabila berlaku sebarang ralat JSON-RPC pada probe, kecuali ralat moden
  dan `-32022`, `-32021`, serta `-32020`. Ujian menunjukkan tingkah laku ini untuk `-32601`,
  `-32602`, `-32000`, `-32600` (HTTP), dan `-32010`. Ia juga beralih kepada pilihan sandaran selepas
  10 saat tanpa respons. Had masa ini tidak boleh dikonfigurasi.
- Selepas `Auto` beralih kepada pilihan sandaran, permintaan `initialize` tidak mempunyai had masa. Balutkan
  permulaan dengan `tokio::time::timeout` dalam kedua-dua mod.
- Respons berjaya yang bukan `DiscoverResult`, seperti `{}`, menghentikan kedua-dua mod
  dengan `ExpectedInitResult`. Jadual stdio dalam pelajaran mengelaskan respons itu sebagai legasi, jadi
  tidak beralih kepada pilihan sandaran seperti yang dibenarkan oleh pelajaran. `Auto` tidak beralih kepada pilihan sandaran apabila pelajaran menyatakan bahawa ia boleh berbuat demikian.
- Melalui HTTP, 401 atau 403 kekal sebagai ralat pengangkutan, jadi `Auto` tidak
  menurunkan taraf. `auth_challenge()` mengembalikan nilai `WWW-Authenticate` untuk kedua-duanya,
  tetapi `is_authorization_required()` hanya `true` untuk 401.
- rmcp tidak menyemak `structuredContent` terhadap `outputSchema` pada klien
  . Sahkan sendiri, seperti yang `try_tool` dilakukan.

## BELUM DISAHKAN

- **Platform lain.** Kami hanya menjalankan ujian pada Windows dengan
  `x86_64-pc-windows-gnu` toolchain. Binaan Linux, macOS dan MSVC tidak
  dijalankan.
- **Pemformatan dan lint.** `rustfmt` serta `clippy` tidak dipasang dalam
  toolchain pengesahan, jadi `cargo fmt --check` dan `cargo clippy` tidak
  dijalankan.
- **Tidak diliputi.** Ujian tidak menguji `-32022` percubaan semula,
  `-32020` atau `-32021` pada probe, pusingan MRTR `input_required` atau sambungan Tasks. Tiada rakan setara beku dalam pelajaran ini yang menghasilkan respons tersebut.
  Sambungan Tasks.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan perkhidmatan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Walaupun kami berusaha untuk ketepatan, sila ambil maklum bahawa terjemahan automatik mungkin mengandungi kesilapan atau ketidaktepatan. Dokumen asal dalam bahasa asalnya harus dianggap sebagai sumber yang sahih. Untuk maklumat penting, terjemahan oleh manusia profesional adalah disyorkan. Kami tidak bertanggungjawab terhadap sebarang salah faham atau salah tafsir yang timbul daripada penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->