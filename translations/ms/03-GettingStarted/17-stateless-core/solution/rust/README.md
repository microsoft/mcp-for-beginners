# Teras tanpa keadaan dalam Rust

> Pelajaran ini menyasarkan [spesifikasi MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Pelajari penemuan, metadata bagi setiap panggilan, pemegang eksplisit dan kebenaran merentas replika
dengan SDK Rust rasmi (`rmcp`). Baca
[pelajaran dan amaran identiti untuk penggunaan setempat sahaja](../../README.md) sebelum menjalankan mod HTTP
. Port ini mempunyai alat, tingkah laku wayar dan ujian yang sama seperti versi Python,
TypeScript dan C# .

## Prasyarat dan persediaan

Gunakan Rust 1.100.1 (edisi 2024, `rust-version = "1.100"`). Crate ini mengunci
`rmcp = "=3.12.1"`; `Cargo.lock` telah dikomitkan, jadi sentiasa berikan `--locked`. Dalam
direktori ini:

```powershell
cargo build --locked
```

Bina sebelum menjalankan klien: ia memulakan fail binari saudara `server` daripada
folder yang sama `target` . Python 3.13.17 dengan `mcp==2.3.0` hanya diperlukan untuk
ujian protokol bersama dalam [Sahkan](#verify).

## Jalankan

```powershell
cargo run --locked --quiet --bin client
```

Output yang dijangka:

```text
Selected 2026-07-28 with server/discover
Unsupported version rejected: -32022
Discovered 2026-07-28: complete
Cache hints: ttlMs=0, cacheScope=private
Created on stdio; continued on stdio
Documents: guide
```

Untuk HTTP, biarkan pelayan ini berjalan. Ia mencetak
`{"url":"http://127.0.0.1:8017/mcp"}`; berikan `--port 0` untuk port sementara.

```powershell
cargo run --locked --quiet --bin server -- --http
```

Dalam terminal lain:

```powershell
cargo run --locked --quiet --bin client -- --url http://127.0.0.1:8017/mcp
```

Jangkakan baris yang sama, kecuali `Created on A; continued on B` (susunannya boleh
terbalik). Hentikan pelayan dengan Ctrl+C.

## Sahkan

Jalankan dari folder ini selepas `cargo build --locked`. Pada macOS atau Linux,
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

Jangkakan `4 passed` (ujian unit) dan `2 passed` (`tests/wire.rs`) daripada Cargo, lima
ujian protokol lulus, satu ujian transkrip lulus (sembilan langkah wayar), dan dua
alat yang disenaraikan. Hasil `tools/call` mengandungi `basket_id` dan
`"replica": "stdio"`.

Tujukan harness Python kepada fail binari yang telah dibina, bukan `cargo run`. Setiap harness
menunggu 15 saat bagi setiap balasan, dan kompilasi `cargo run` sejuk dikira dalam tempoh
menunggu itu.

## Perkara yang rmcp lakukan dan tidak lakukan di sini

rmcp 3.12.1 menyediakan perkara berikut tanpa kod tambahan dalam sampel ini:

- `server/discover` dan pemeriksaan bagi setiap permintaan `_meta` . Versi yang tidak disokong
  mengembalikan `-32022`; metadata yang tiada mengembalikan `-32602`
  (`crates/rmcp/src/handler/server.rs`, `validate_request_meta`).
- `resultType: "complete"`, medan petunjuk cache dan `Mcp-Method`/`Mcp-Name`
  pengesahan pengepala (`-32020`).
- Kitar hayat klien, metadata bagi setiap permintaan, pusingan MRTR dalam
  `RunningService::call_tool`, dan pengepala HTTP standard.
- Gelung balik `Host` dan pemeriksaan `Origin` ; hanya `localhost` dan asal `127.0.0.1` yang menggunakan HTTP
  diterima.

Sampel ini melaksanakan:

- **Susunan alat.** `ToolRouter::list_all()` menyusun alat mengikut nama
  (`handler/server/router/tool.rs`), jadi `list_tools` ditulis secara manual untuk memastikan
  `create_basket` mendahului `add_document`. Ia menetapkan `ttlMs: 0` dan
  `cacheScope: "private"`.
- **Usaha `1900-01-01` pengesahan sengaja.** Melalui STDIO, klien mengatasi
  `_meta` untuk satu permintaan dengan `PeerRequestOptions::with_meta`. Melalui HTTP, ia
  menghantar POST mentah: pengangkutan SDK menambah `Mcp-Method` hanya untuk
  2026-07-28 atau yang lebih baharu (`transport/streamable_http_client.rs`,
  `build_request_headers`).
- **Identiti, replika dan get laluan.** Perisian tengah axum menguatkuasakan
  token pengajaran dan hanya menerima Origin gelung balik. rmcp menyalin permintaan HTTP
  `Parts` ke dalam konteks permintaan, iaitu cara pengendali membaca pemanggil.
  Kedua-dua replika dan get laluan round-robin menggunakan axum, bukan rmcp.
- **Pemegang.** Stor, pemegang rawak 24 bait, tempoh luput lima minit dan
  had 100 bakul berada dalam `Store`, dikongsi melalui `Arc`.

Sampel ini tidak mendedahkan sumber, jadi ia tidak menyemak sama ada `resources/read`
mengembalikan `-32602` untuk sumber yang tiada. Ia juga tidak menguji hasil MRTR
`input_required` , `subscriptions/listen`, atau sambungan Tasks. rmcp
mempunyai jenis untuk semuanya, tetapi pelajaran ini tidak mengesahkannya.

### Nota toolchain Windows GNU

Kami mengesahkan menggunakan `x86_64-pc-windows-gnu`, kerana toolchain MSVC memerlukan
Visual Studio Build Tools. Dengan toolchain GNU:

- Kebergantungan `windows-link` memerlukan `dlltool`, yang memerlukan pemasang
  (`as.exe`) yang tidak disertakan bersama toolchain GNU Rust. Toolchain ini
  `dlltool` menjalankan `as` daripada foldernya sendiri, bukan daripada `PATH`, jadi salin
  binutils `as.exe` (MinGW-w64 dan DLL bersamanya) ke dalam
  `<toolchain>\lib\rustlib\x86_64-pc-windows-gnu\bin\self-contained`. Percubaan semula
  yang meletakkan `as.exe` hanya pada `PATH` gagal dengan `CreateProcess`.
- MinGW `dlltool` gagal untuk laluan yang lebih panjang daripada 260 aksara. Jika binaan
  melaporkan `Can't open def file`, tetapkan `CARGO_TARGET_DIR`yang pendek, seperti
  `C:\t`. Fail binari kemudiannya berada di situ dan bukannya dalam `target\debug`.

Langkah ini hanya terpakai pada toolchain Windows GNU. Binaan Linux, macOS dan MSVC
tidak dijalankan untuk sampel ini.

## Perbezaan migrasi

Berikut ialah perubahan daripada pelayan dan klien rmcp 2.x era 2025-11-25 kepada sampel
2026-07-28 ini. rmcp 3.0.0 ialah keluaran pertama yang menyokong 2026-07-28.

- **Permulaan klien.** Dalam rmcp 2.x, `client_config.serve(transport)` menjalankan
  `initialize`, kemudian `notifications/initialized`. Klien ini memanggil
  `serve_with_lifecycle` dengan
  `ClientLifecycleMode::Discover { preferred_versions: vec![V_2026_07_28] }`.
  Ia menghantar `server/discover` dan memilih versi pilihan pertama yang disenaraikan oleh
  pelayan.
- **Jabat tangan.** Sesi 2025-11-25 dirundingkan sekali. 2026-07-28 tidak mempunyai
  jabat tangan. Pelayan ini hanya menyenaraikan 2026-07-28, jadi rmcp menolak
  `initialize` warisan dengan `-32022`.
- **Metadata permintaan.** Dalam 2025-11-25, sesi membawa versi dan
  keupayaan. Kini setiap permintaan membawa `_meta` bersama versi protokol,
  maklumat klien dan keupayaan klien. Pelayan menolak
  versi (`-32022`) yang tidak disokong atau medan yang tiada (`-32602`).
- **HTTP.** Pelayan 2025-11-25 menggunakan `Mcp-Session-Id`, strim GET dan
  `with_stateful_mode`. Pelayan ini tidak menghantar pengepala sesi. Ia menggunakan
  `with_legacy_session_mode(false)` (yang dinamakan semula daripada `with_stateful_mode`) dan
  `with_stateless_protocol_metadata_required(true)`.
- **Keadaan pelayan.** Keadaan pengendali dahulu kekal sepanjang sesi. Bagi HTTP, rmcp
  kini membina pengendali baharu bagi setiap permintaan, jadi stor bakul berada di luar
  pengendali itu.
- **Hasil alat.** `call_tool` dahulunya mengembalikan `CallToolResult`. Kini ia
  mengembalikan hasil yang menyokong MRTR `CallToolResponse`; `.into()` menukar
  `CallToolResult`.
- **Dasar versi.** Versi dahulu tersirat. Kini
  `supported_protocol_versions()` dan `get_info().with_protocol_version(...)`
  menyatakan 2026-07-28. Klien menggunakan `Discover`, bukan `Auto`, jadi rakan setara warisan
  mengakibatkan ralat, bukannya penurunan taraf secara senyap.

Untuk mengetahui cara `Discover` dan `Auto` memilih protokol, lihat
[kad migrasi Rust](../../../20-migrate-legacy-peer/cards/rust.md). Untuk
membandingkan sendiri mod-mod tersebut, jalankan `lifecycle` contoh terhadap rakan setara:

```powershell
cargo run --locked --quiet --example lifecycle -- discover target\debug\server
```

Jangkakan `CONNECTED after ...: protocol 2026-07-28; tools/list -> Ok(2)`. Mod
yang tersedia ialah `initialize`, `discover`, `auto`, dan `auto-pinned`. Bagi rakan setara HTTP,
berikan `http <url>` dan bukannya arahan.

Sumber:

- [nota keluaran rmcp-v3.0.0](https://github.com/modelcontextprotocol/rust-sdk/releases/tag/rmcp-v3.0.0)
  dan [Panduan migrasi RMCP 3.0](https://github.com/modelcontextprotocol/rust-sdk/discussions/969)
- [keluaran rmcp-v3.12.1](https://github.com/modelcontextprotocol/rust-sdk/releases/tag/rmcp-v3.12.1)
  dan [log perubahannya](https://github.com/modelcontextprotocol/rust-sdk/blob/rmcp-v3.12.1/crates/rmcp/CHANGELOG.md)
- Log perubahan spesifikasi [spesifikasi](https://modelcontextprotocol.io/specification/2026-07-28/changelog),
  [kitar hayat](https://modelcontextprotocol.io/specification/2026-07-28/basic/lifecycle),
  dan [pengangkutan Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan perkhidmatan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Walaupun kami berusaha untuk ketepatan, sila ambil maklum bahawa terjemahan automatik mungkin mengandungi kesilapan atau ketidaktepatan. Dokumen asal dalam bahasa asalnya harus dianggap sebagai sumber yang sahih. Untuk maklumat penting, terjemahan oleh manusia profesional adalah disyorkan. Kami tidak bertanggungjawab terhadap sebarang salah faham atau salah tafsir yang timbul daripada penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->