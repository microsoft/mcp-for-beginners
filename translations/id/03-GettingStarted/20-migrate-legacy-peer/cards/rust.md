# Kartu migrasi Rust

> Pelajaran ini menargetkan [spesifikasi MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Gunakan kartu ini untuk memindahkan peer MCP Rust dari revisi 2025-11-25 ke
2026-07-28 dengan SDK resmi, `rmcp` 3.12.1. Cakupannya meliputi cara klien
memilih revisi, jenis respons yang memahami MRTR, dan lokasi state server
disimpan. Tidak ada latihan ekstensi.

Tautan sumber mengarah ke
[`rmcp-v3.12.1` tag](https://github.com/modelcontextprotocol/rust-sdk/tree/rmcp-v3.12.1/crates/rmcp/src).
Path bersifat relatif terhadap `crates/rmcp/src`.

## Pilih titik masuk

- **Klien.** `ServiceExt::serve` masih menjalankan `initialize`
  handshake (`service/client.rs`, baris 746). Untuk menggunakan 2026-07-28, panggil
  `ClientServiceExt::serve_with_lifecycle` (baris 768) dengan
  `ClientLifecycleMode` (baris 749–762). Catatan rilis
  [rmcp-v3.0.0](https://github.com/modelcontextprotocol/rust-sdk/releases/tag/rmcp-v3.0.0)
  menyebutkan bahwa klien "memilih siklus hidup ini dengan `serve_with_lifecycle` dan
  `ClientLifecycleMode::Discover` atau `Auto`".
- **Server.** Kembalikan versi yang Anda dukung dari
  `ServerHandler::supported_protocol_versions`. Jika daftar tidak memiliki versi
  dengan handshake, rmcp menolak `initialize` dengan `-32022`
  (`service/server.rs`, `negotiate_protocol_version`, baris 478–505). Untuk
  HTTP, gunakan `StreamableHttpServerConfig::with_legacy_session_mode(false)`
  (yang namanya diubah dari `with_stateful_mode` di
  [#999](https://github.com/modelcontextprotocol/rust-sdk/pull/999)).

## Cara Discover dan Auto memilih revisi

Kedua mode mengirim `server/discover` terlebih dahulu, melalui `discover_startup`
(`service/client.rs`, baris 1070–1190):

- Bagian `_meta` permintaan menamai setiap entri dari `preferred_versions` secara berurutan.
  Versi di `ClientConfig::with_protocol_version` tidak digunakan di sini.
- Pada `DiscoverResult`, rmcp memilih versi preferensi pertama yang dicantumkan oleh
  server (`select_protocol_version`, baris 326). Jika tidak ada yang cocok, rmcp
  mengembalikan `NoCompatibleProtocolVersion` (baris 1126). Nilai
  `preferred_versions` kosong mengembalikan `NoPreferredProtocolVersion` (baris 1083).
- Pada `-32022`, rmcp mencoba lagi dengan versi preferensi berikutnya yang dicantumkan oleh
  `data.supported` error, atau mengembalikan `NoCompatibleProtocolVersion`
  (baris 1169).
- Respons sukses yang bukan `DiscoverResult`, misalnya `{}`, mengembalikan
  `ExpectedInitResult` (baris 1143). Kedua mode tidak melakukan fallback.
- Error JSON-RPC berkorelasi lainnya menandai peer sebagai peer lama (baris 1187),
  kecuali `-32021` dan `-32020`, yang merupakan penolakan modern
  (`is_modern_rejection_code`, baris 973). Error transport dikembalikan, bukan
  dianggap sebagai peer lama.
- Pada Streamable HTTP, respons 4xx terhadap `server/discover` menjadi error
  JSON-RPC berkorelasi. rmcp mempertahankan error dari server, atau membuat `-32600`
  untuk body kosong atau teks biasa. Status 401 dan 403 tetap menjadi error transport
  (`transport/streamable_http_client.rs`, `legacy_discover_response`,
  baris 412–454).

Perbedaan mode hanya terletak pada tindakan berikutnya (`service/client.rs`,
baris 886–964):

- **`Initialize`** tidak pernah mengirim `server/discover`. Mode ini menjalankan `initialize`
  handshake dengan versi `ClientConfig` .
- **`Discover { preferred_versions }`** mengembalikan error dari peer lama:
  "Mode Discover tidak melakukan fallback" (baris 902). Mode ini tidak memiliki batas waktu bawaan,
  jadi terus menunggu jika peer tidak merespons.
- **`Auto { preferred_versions, legacy_version }`** menjalankan `initialize` setelah respons peer lama. Jika gagal, mode ini mengembalikan
  dengan kedua `LegacyFallbackFailed` error
  baris 924–937 (. Mode ini juga melakukan fallback jika peer tidak merespons dalam)10 detik
  , baris 764 (`DEFAULT_AUTO_DISCOVER_TIMEOUT`, lalu mengabaikan)respons Discover yang terlambat
  baris 939–951 (. Fallback)menggunakan `initialize` jika nilainya
  `legacy_version` , jika tidak, menggunakan `Some`versi `ClientConfig` baris 926–928 dan 941–943
  (Versi).

secara default adalah `ClientConfig` , yaitu `ProtocolVersion::LATEST`, baris 156–159 dan 176
2026-07-28 (`model.rs`. Revisi tersebut tidak memiliki)handshake, sehingga
fallback yang tidak dipatok mengirim `Auto` dengan `initialize` . Patok dengan
`"protocolVersion": "2026-07-28"`, baris 201
`legacy_version: Some(ProtocolVersion::LATEST_WITH_INITIALIZE)` (2025-11-25,
`model.rs`. Batas waktu 10 detik tidak dapat dikonfigurasi melalui)baris 862
`serve_with_lifecycle` (Pemilihan terukur).

### Kami menjalankan setiap mode terhadap peer pelajaran yang dibekukan, menggunakan

contoh dalam `lifecycle`
solusi inti Rust tanpa state
[Lima baris pertama menggunakan](../../17-stateless-core/solution/rust/README.md).
. Baris HTTP `legacy_peer.py --discover-error <reply>`menggunakan
. Tanggal menunjukkan revisi yang `http_peer.py --discover-status <status>`dilaporkan; nilai lainnya adalah error saat startup.
memberikan hasil yang sama dengan maupun tanpa versi yang dipatok `peer_info().protocol_version` Respons peer
Tidak ada hasil setelah 20 dtk `Auto` 2025-11-25 setelah 10 dtk
`legacy_version`.

| HTTP 400, body kosong | `Initialize` | `Discover` | `Auto` |
| --- | --- | --- | --- |
| `method-not-found` | 2025-11-25 | `-32601` | 2025-11-25 |
| `invalid-params` | 2025-11-25 | `-32602` | 2025-11-25 |
| `implementation-defined` | 2025-11-25 | `-32000` | 2025-11-25 |
| `empty-result` | 2025-11-25 | `ExpectedInitResult` | `ExpectedInitResult` |
| `silent` | 2025-11-25 | HTTP 401 | HTTP 403 |
| Server Rust 17 | 2025-11-25 | `-32600` | 2025-11-25 |
| Pemakuan berpengaruh pada komunikasi di jaringan, bukan pada tabel ini. Saat fallback, | 2025-11-25 | `AuthRequired` | `AuthRequired` |
| yang tidak dipatok mengirim | 2025-11-25 | `InsufficientScope` | `InsufficientScope` |
| `modern_peer.py` | 2025-11-25 | 2026-07-28 | 2026-07-28 |
| dengan | `-32022` | 2026-07-28 | 2026-07-28 |

, sedangkan yang dipatok `Auto`
mengirim 2025-11-25. `initialize` Dampaknya bagi klien Anda: `"protocolVersion": "2026-07-28"`melakukan downgrade pada error apa pun yang tampak seperti error peer lama, termasuk `Auto`
dan

, serta saat peer lambat. Setelah startup, periksa

- `Auto` dan catat atau tolak downgrade. `-32602` tidak melakukan downgrade pada HTTP 401 atau 403, jadi lapisan autentikasi tidak dapat memaksanya
  `-32000`menggunakan handshake lama.
  `peer_info().protocol_version` tidak pernah melakukan downgrade, tetapi tidak mengalami timeout jika peer diam.
- `Auto` Bungkus
  dalam
- `Discover` Klien
  tidak dapat menjangkau server yang hanya mendukung 2026-07-28. `serve_with_lifecycle` Klien HTTP Rust yang sudah ada menggunakan Discover `tokio::time::timeout`.
- di pelajaran 06 memanggil `Initialize` dengan

## melalui

[`calculator-httpclient`](../../../../../03-GettingStarted/06-http-streaming/solution/rust/calculator-httpclient/src/main.rs)
baris 20–27 `serve_with_lifecycle` . Kode ini mencetak revisi yang dipilih dari
`ClientLifecycleMode::Discover { preferred_versions: vec![V_2026_07_28] }`
baris 32 dan 40 `StreamableHttpClientTransport` (. Pemanggilan)di
baris 14–18 `peer_info()` (tidak memengaruhi pemilihan Discover.)Karena tidak memiliki fallback, klien ini gagal terhadap semua peer lama. Terhadap
`with_protocol_version(V_2026_07_28)` , klien keluar dengan (untuk respons 400 kosong,) untuk
401, dan

untuk 403. Uji asapnya memeriksa bahwa permintaan
`http_peer.py`adalah `-32600` , lalu `AuthRequired` , dengan
, per permintaan `InsufficientScope` , dan tanpa
Jenis respons yang memahami MRTR `server/discover`, `tools/list`Server `tools/call`mengembalikan
`Mcp-Method`, `Mcp-Protocol-Version: 2026-07-28`, bukan `_meta`, baris 639
`Mcp-Session-Id`.

## dan

- **mengembalikan.** `ServerHandler::call_tool` serta `CallToolResponse`baris 511 dan 553
  `CallToolResult` (`handler/server.rs`adalah). `get_prompt` , atau
  `read_resource` , baris 105–113 `GetPromptResponse` , dan `ReadResourceResponse`
  (mengonversi dengan). `CallToolResponse` baris 115 `Complete`, `InputRequired`. rmcp hanya mengirim
  `Task` (`model/mrtr.rs`ke peer 2026-07-28), baris 86–113 `CallToolResult` Klien
  `.into()` (menjawab)putaran `input_required` melalui
  (`handler/server.rs`milik Anda, hingga).
- **, lalu.** `RunningService::call_tool` mengembalikan `input_required` final
  , baris 2417; `ClientHandler`, baris 53 `DEFAULT_MRTR_MAX_ROUNDS` (10)mengirim satu putaran dan menganggap respons
  MRTR atau task sebagai respons tak terduga `CallToolResult` (`service/client.rs`baris 1832
  `model/mrtr.rs`. Untuk memeriksa respons mentah, gunakan). `Peer::call_tool` baris 1583
  Server pelajaran 17 hanya mengembalikan hasil (. Server ini tidak menguji)atau
  `call_tool_once` (Simpan state di luar handler per permintaan).

Catatan rilis rmcp-v3.0.0 menyebutkan: "RMCP membuat handler baru untuk setiap `Complete` permintaan, jadi state persisten harus disimpan di luar handler." Dokumentasi
`InputRequired` menambahkan bahwa permintaan 2026-07-28 "selalu `Task`.

## dilayani tanpa state", apa pun pengaturan sesi lama

, baris 227–230
Server pelajaran 17 menyimpan keranjangnya dalam
`StreamableHttpServerConfig` sebuah
dan menggandakannya ke setiap handler dalam factory layanan
(`transport/streamable_http_server/tower.rs`di).

Setiap handle terikat pada pemanggil yang membuatnya, jadi klien yang berpindah `Store` (antar-replika tetap menyimpan keranjangnya dan pemanggil lain tidak dapat menggunakannya.
`Arc<Mutex<HashMap>>`) Tier dan ekstensi
(`replica_app` Rust berada di Tier 1 pada
[`src/lib.rs`](../../../../../03-GettingStarted/17-stateless-core/solution/rust/src/lib.rs)):

```rust
let service = StreamableHttpService::new(
    move || Ok(BasketServer::new(store.clone(), replica)),
    LocalSessionManager::default().into(),
    config,
);
```

daftar SDK
Halaman

## tier SDK

menyebut SDK Tier 1 "mengimplementasikan setiap fitur non-eksperimental" dan menyatakan bahwa ["ekstensi protokol](https://modelcontextprotocol.io/docs/sdk).
seperti Tasks dan MCP Apps [tidak diwajibkan untuk tier mana pun". rmcp 3.12.1 memiliki jenis untuk ekstensi](https://modelcontextprotocol.io/community/sdk-tiers)
, tetapi pelajaran ini tidak mengujinya. Jangan menyatakan bahwa Rust mendukung ekstensi
berdasarkan kartu ini. (Jalankan latihan peer lama) Latihan
peer lama Rust `io.modelcontextprotocol/tasks`
menjalankan pengujian peer lama dan peer modern pelajaran ini terhadap peer Python yang dibekukan. Dari
, jalankan

## dan harapkan 13 pengujian lulus dalam empat biner.

Pengujian mengonfirmasi tabel pemilihan terukur dan menambahkan: [mengembalikan error dari peer lama setelah hanya mengirim](../solution/rust/README.md) , jadi tidak pernah melakukan downgrade secara diam-diam.
Tidak digunakan pada 2026-12-18/Tidak digunakan pada 2026-12-18
`03-GettingStarted\20-migrate-legacy-peer\solution\rust`Tidak digunakan pada 2026-12-18
`cargo test --locked` Tidak digunakan pada 2026-12-18

Tidak digunakan pada 2026-12-18

- **`Discover`** Tidak digunakan pada 2026-12-18
  `server/discover`Tidak digunakan pada 2026-12-18
- **`Auto`** mengirim `initialize` dan memilih 2025-11-25 untuk `-32601`,
  `-32602`, `-32000`, respons HTTP 400 kosong, dan keheningan selama 10 detik. Ini juga
  beralih ke `-32010` dari probe. Terhadap peer modern yang ketat, hal itu
  berakhir `LegacyFallbackFailed` dengan kedua error.
- Setelah `Auto` beralih ke fallback, `initialize` tidak memiliki batas waktu, jadi bungkus startup dengan
  `tokio::time::timeout` dalam kedua mode.
- rmcp tidak memvalidasi `structuredContent` terhadap `outputSchema` pada
  klien, jadi latihan ini `try_tool` melakukannya.

## Jalankan pemeriksaan kesetaraan

Gunakan Rust 1.100.1 dan Python 3.13.17 dengan `mcp==2.3.0`. Dari
`03-GettingStarted\17-stateless-core\solution\rust`:

```powershell
cargo build --locked
cargo test --locked
python -W error ..\..\test_protocol.py -- target\debug\server
python -W error ..\..\test_transcript.py -- target\debug\server
```

Perkirakan:

- **Cargo:** `4 passed` (pengujian unit) dan `2 passed` (`tests/wire.rs`).
- **Pengujian protokol:** `Ran 5 tests` dan `OK`.
- **Pengujian transkrip:** `Ran 1 test` dan `OK`. Pengujian ini memutar ulang kesembilan langkah
  dari transkrip wire bersama.

Untuk mereproduksi satu baris tabel pemilihan, jalankan `lifecycle` contoh dengan
mode (`initialize`, `discover`, `auto`, atau `auto-pinned`) dan sebuah peer:

```powershell
cargo run --locked --quiet --example lifecycle -- auto `
  python ..\..\..\20-migrate-legacy-peer\solution\python\legacy_peer.py `
  --discover-error invalid-params
```

Perkirakan `CONNECTED after 0.2s: protocol 2025-11-25; tools/list -> Ok(1)`. Dengan
`discover`, perkirakan `ERROR after 0.1s: JSON-RPC error: -32602: Invalid request
parameters` dan kode keluar 1. Waktu dapat bervariasi.

Untuk peer HTTP, jalankan `http_peer.py` di satu terminal. Perintah ini mencetak
`Serving http://127.0.0.1:<port>/mcp`. Di terminal kedua, berikan URL tersebut:

```powershell
python ..\..\..\20-migrate-legacy-peer\solution\python\http_peer.py `
  --discover-status 400
```

```powershell
cargo run --locked --quiet --example lifecycle -- auto `
  http http://127.0.0.1:<port>/mcp
```

Untuk menjalankan uji smoke klien lesson 06, dari
`03-GettingStarted\06-http-streaming\solution\rust\calculator-httpclient`:

```powershell
cargo test --locked
```

Perkirakan `1 passed` dari `tests/smoke.rs`.

Pemeriksaan ini mencakup penemuan, envelope per permintaan dan error versi,
petunjuk cache dengan urutan tool tetap, handle yang terikat ke pemanggil di dua
replika, dan pemilihan siklus hidup terhadap peer yang dibekukan. Pemeriksaan ini tidak mencakup
MRTR `input_required` putaran, `subscriptions/listen`, sumber daya, atau ekstensi
apa pun.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan layanan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Meskipun kami berupaya untuk mencapai akurasi, harap diketahui bahwa terjemahan otomatis mungkin mengandung kesalahan atau ketidakakuratan. Dokumen asli dalam bahasa aslinya harus dianggap sebagai sumber yang sah. Untuk informasi penting, disarankan menggunakan terjemahan profesional oleh manusia. Kami tidak bertanggung jawab atas kesalahpahaman atau penafsiran yang keliru yang timbul dari penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->