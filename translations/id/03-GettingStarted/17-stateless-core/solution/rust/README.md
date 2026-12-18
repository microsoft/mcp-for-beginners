# Inti tanpa status di Rust

> Pelajaran ini menargetkan [spesifikasi MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Pelajari discovery, metadata per panggilan, handle eksplisit, dan
otorisasi lintas replika dengan SDK resmi Rust (`rmcp`). Baca
[pelajaran dan peringatan identitas khusus lokal](../../README.md) sebelum menjalankan mode
. Port ini memiliki alat, perilaku wire, dan pengujian yang sama dengan versi Python,
TypeScript, dan C# solusi.

## Prasyarat dan penyiapan

Gunakan Rust 1.100.1 (edisi 2024, `rust-version = "1.100"`). Crate ini mengunci
`rmcp = "=3.12.1"`; `Cargo.lock` telah di-commit, jadi selalu teruskan `--locked`. Di
direktori ini:

```powershell
cargo build --locked
```

Build sebelum menjalankan klien: klien ini menjalankan program saudara `server` biner dari
folder yang sama. Python 3.13.17 dengan `target` hanya diperlukan untuk `mcp==2.3.0` pengujian protokol bersama di
dalam [Verifikasi](#verify).

## Jalankan

```powershell
cargo run --locked --quiet --bin client
```

Keluaran yang diharapkan:

```text
Selected 2026-07-28 with server/discover
Unsupported version rejected: -32022
Discovered 2026-07-28: complete
Cache hints: ttlMs=0, cacheScope=private
Created on stdio; continued on stdio
Documents: guide
```

Untuk HTTP, biarkan server ini tetap berjalan. Server akan mencetak
`{"url":"http://127.0.0.1:8017/mcp"}`; teruskan `--port 0` untuk port sementara.

```powershell
cargo run --locked --quiet --bin server -- --http
```

Di terminal lain:

```powershell
cargo run --locked --quiet --bin client -- --url http://127.0.0.1:8017/mcp
```

Harapkan baris yang sama, kecuali `Created on A; continued on B` (urutannya dapat
dibalik). Hentikan server dengan Ctrl+C.

## Verifikasi

Jalankan perintah ini dari folder ini setelah `cargo build --locked`. Di macOS atau Linux,
gunakan `target/debug/server`.

```powershell
cargo test --locked
python -W error ..\..\test_protocol.py -- target\debug\server
python -W error ..\..\test_transcript.py -- target\debug\server
npx --yes @modelcontextprotocol/inspector@2.18.0 --cli --protocol-era modern `
  --transport stdio --method tools/list target\debug\server
npx --yes @modelcontextprotocol/inspector@2.18.0 --cli --protocol-era modern `
  --transport stdio --method tools/call --tool-name create_basket `
  target\debug\server
```

Harapkan `4 passed` (unit) dan `2 passed` (`tests/wire.rs`) dari Cargo, lima
pengujian protokol yang lulus, satu pengujian transkrip yang lulus (sembilan langkah wire), dan dua
alat yang tercantum. Hasilnya `tools/call` memuat sebuah `basket_id` dan
`"replica": "stdio"`.

Arahkan harness Python ke biner yang telah dibangun, bukan ke `cargo run`. Setiap harness
menunggu 15 detik untuk setiap balasan, dan proses `cargo run` kompilasi awal turut dihitung dalam
waktu tunggu itu.

## Hal yang dilakukan dan tidak dilakukan rmcp di sini

rmcp 3.12.1 menyediakan hal-hal berikut tanpa kode tambahan dalam contoh ini:

- `server/discover` dan pemeriksaan per permintaan. Versi yang tidak didukung `_meta` akan mengembalikan
  ; metadata yang hilang mengembalikan `-32022`, bidang petunjuk cache, dan `-32602`
  (`crates/rmcp/src/handler/server.rs`, `validate_request_meta`).
- `resultType: "complete"`validasi header `Mcp-Method`/`Mcp-Name`
  . Siklus hidup klien, metadata per permintaan, putaran MRTR di (`-32020`).
- , dan header HTTP standar.
  `RunningService::call_tool`Loopback
- dan `Host` pemeriksaan; hanya `Origin` dan `localhost` origin `127.0.0.1` yang menggunakan HTTP diterima.
  Contoh ini menerapkan:

Urutan alat

- **mengurutkan alat berdasarkan nama.** `ToolRouter::list_all()` , sehingga
  (`handler/server/router/tool.rs`)ditulis manual agar `list_tools` berada sebelum
  `create_basket` . Ini menetapkan `add_document`dan `ttlMs: 0` Probe
  `cacheScope: "private"`.
- **yang disengaja `1900-01-01` probe.** Melalui STDIO, klien mengganti
  `_meta` untuk satu permintaan dengan `PeerRequestOptions::with_meta`. Melalui HTTP, klien
  mengirim POST mentah: transport SDK menambahkan `Mcp-Method` hanya untuk
  2026-07-28 atau yang lebih baru (`transport/streamable_http_client.rs`,
  `build_request_headers`).
- **Identitas, replika, dan gateway.** Middleware axum memberlakukan
  token pengajaran dan hanya menerima Origin loopback. rmcp menyalin permintaan HTTP
  `Parts` ke dalam konteks permintaan, sehingga handler dapat membaca pemanggil.
  Kedua replika dan gateway round-robin menggunakan axum, bukan rmcp.
- **Handle.** Store, handle acak 24 byte, kedaluwarsa lima menit, dan
  batas 100 keranjang berada di `Store`, yang dibagikan melalui sebuah `Arc`.

Contoh ini tidak mengekspos resource, jadi tidak memeriksa apakah `resources/read`
mengembalikan `-32602` untuk resource yang tidak ditemukan. Contoh ini juga tidak menguji hasil MRTR
`input_required` , `subscriptions/listen`, atau ekstensi Tasks. rmcp
memiliki tipe untuk semuanya, tetapi pelajaran ini tidak memverifikasinya.

### Catatan toolchain GNU Windows

Kami memvalidasi dengan `x86_64-pc-windows-gnu`, karena toolchain MSVC memerlukan
Visual Studio Build Tools. Dengan toolchain GNU:

- Dependensi `windows-link` memerlukan `dlltool`, yang memerlukan assembler
  (`as.exe`) yang tidak disertakan dalam toolchain GNU Rust. Toolchain tersebut
  `dlltool` menjalankan `as` dari foldernya sendiri, bukan dari `PATH`, jadi salin
  binutils MinGW-w64 `as.exe` (beserta DLL ke sebelahnya) ke dalam
  `<toolchain>\lib\rustlib\x86_64-pc-windows-gnu\bin\self-contained`. Percobaan ulang
  yang menaruh `as.exe` hanya di `PATH` gagal dengan `CreateProcess`.
- MinGW gagal untuk jalur yang lebih panjang dari 260 karakter. Jika build `dlltool` melaporkan
  , tetapkan `Can't open def file`yang pendek, seperti `CARGO_TARGET_DIR`. Biner kemudian berada di sana, bukan di
  `C:\t`. Langkah-langkah ini hanya berlaku untuk toolchain GNU Windows. Build Linux, macOS, dan MSVC `target\debug`.

tidak dijalankan untuk contoh ini.
Delta migrasi

## Berikut perubahan dari server dan klien rmcp 2.x era 2025-11-25 ke contoh

2026-07-28 ini. rmcp 3.0.0 adalah rilis pertama yang mendukung 2026-07-28.
Permulaan klien

- **Di rmcp 2.x,.** menjalankan `client_config.serve(transport)` , lalu
  `initialize`. Klien ini memanggil `notifications/initialized`dengan
  `serve_with_lifecycle` . Klien mengirim
  `ClientLifecycleMode::Discover { preferred_versions: vec![V_2026_07_28] }`.
  dan memilih versi pilihan pertama yang `server/discover` dicantumkan oleh server.
  Handshake
- **Sesi 2025-11-25 dinegosiasikan satu kali. 2026-07-28 tidak memiliki.** . Server ini hanya mencantumkan 2026-07-28, jadi rmcp menolak
  versi lama dengan
  `initialize` Metadata permintaan `-32022`.
- **Di 2025-11-25, sesi membawa versi dan.** kapabilitas. Kini setiap permintaan membawa
  bersama versi protokol, `_meta` info klien, dan kapabilitas klien. Server menolak
  versi
  yang tidak didukung (`-32022`) atau bidang yang hilang (`-32602`).
- **HTTP.** Server 2025-11-25 menggunakan `Mcp-Session-Id`, aliran GET, dan
  `with_stateful_mode`. Server ini tidak mengirim header sesi. Server ini menggunakan
  `with_legacy_session_mode(false)` (yang berganti nama dari `with_stateful_mode`) dan
  `with_stateless_protocol_metadata_required(true)`.
- **Status server.** Dahulu, status handler bertahan selama satu sesi. Untuk HTTP, rmcp
  kini membuat handler baru untuk setiap permintaan, sehingga store keranjang berada di luar
  handler tersebut.
- **Hasil alat.** `call_tool` dahulu mengembalikan `CallToolResult`. Kini, hasil tersebut
  mengembalikan hasil yang mendukung MRTR `CallToolResponse`; `.into()` mengonversi sebuah
  `CallToolResult`.
- **Kebijakan versi.** Versi sebelumnya bersifat implisit. Kini,
  `supported_protocol_versions()` dan `get_info().with_protocol_version(...)`
  menyatakan 2026-07-28. Klien menggunakan `Discover`, bukan `Auto`, sehingga peer versi lama
  menjadi kesalahan, bukan penurunan versi secara diam-diam.

Untuk mengetahui cara `Discover` dan `Auto` memilih protokol, lihat
[kartu migrasi Rust](../../../20-migrate-legacy-peer/cards/rust.md). Untuk
membandingkan sendiri kedua mode tersebut, jalankan `lifecycle` contoh terhadap sebuah peer:

```powershell
cargo run --locked --quiet --example lifecycle -- discover target\debug\server
```

Harapkan `CONNECTED after ...: protocol 2026-07-28; tools/list -> Ok(2)`. Mode
yang tersedia adalah `initialize`, `discover`, `auto`, dan `auto-pinned`. Untuk peer
HTTP, teruskan `http <url>` sebagai pengganti perintah.

Sumber:

- [catatan rilis rmcp-v3.0.0](https://github.com/modelcontextprotocol/rust-sdk/releases/tag/rmcp-v3.0.0)
  dan [panduan migrasi RMCP 3.0](https://github.com/modelcontextprotocol/rust-sdk/discussions/969)
- [rilis rmcp-v3.12.1](https://github.com/modelcontextprotocol/rust-sdk/releases/tag/rmcp-v3.12.1)
  dan [log perubahannya](https://github.com/modelcontextprotocol/rust-sdk/blob/rmcp-v3.12.1/crates/rmcp/CHANGELOG.md)
- Log perubahan [spesifikasi](https://modelcontextprotocol.io/specification/2026-07-28/changelog),
  [siklus hidup](https://modelcontextprotocol.io/specification/2026-07-28/basic/lifecycle),
  dan [transport Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan layanan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Meskipun kami berupaya untuk mencapai akurasi, harap diketahui bahwa terjemahan otomatis mungkin mengandung kesalahan atau ketidakakuratan. Dokumen asli dalam bahasa aslinya harus dianggap sebagai sumber yang sah. Untuk informasi penting, disarankan menggunakan terjemahan profesional oleh manusia. Kami tidak bertanggung jawab atas kesalahpahaman atau penafsiran yang keliru yang timbul dari penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->