# Kad migrasi Rust

> Pelajaran ini menyasarkan [spesifikasi MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Gunakan kad ini untuk memindahkan rakan setara MCP Rust daripada semakan 2025-11-25 kepada
2026-07-28 dengan SDK rasmi, `rmcp` 3.12.1. Kad ini merangkumi cara klien
memilih semakan, jenis respons yang peka terhadap MRTR dan tempat keadaan pelayan
disimpan. Kad ini tidak mempunyai latihan sambungan.

Pautan sumber merujuk kepada
[`rmcp-v3.12.1` tag](https://github.com/modelcontextprotocol/rust-sdk/tree/rmcp-v3.12.1/crates/rmcp/src).
Laluan adalah relatif kepada `crates/rmcp/src`.

## Pilih titik masuk

- **Klien.** `ServiceExt::serve` masih menjalankan `initialize`
  jabat tangan (`service/client.rs`, baris 746). Untuk menggunakan 2026-07-28, panggil
  `ClientServiceExt::serve_with_lifecycle` (baris 768) dengan
  `ClientLifecycleMode` (baris 749–762). Nota
  [rmcp-v3.0.0](https://github.com/modelcontextprotocol/rust-sdk/releases/tag/rmcp-v3.0.0)
  menyatakan bahawa klien "memilih untuk menggunakan kitar hayat ini dengan `serve_with_lifecycle` dan
  `ClientLifecycleMode::Discover` atau `Auto`".
- **Pelayan.** Pulangkan versi yang anda sokong daripada
  `ServerHandler::supported_protocol_versions`. Jika senarai itu tiada versi
  dalam jabat tangan, rmcp menolak `initialize` dengan `-32022`
  (`service/server.rs`, `negotiate_protocol_version`, baris 478–505). Untuk
  HTTP, gunakan `StreamableHttpServerConfig::with_legacy_session_mode(false)`
  (yang dinamakan semula daripada `with_stateful_mode` dalam
  [#999](https://github.com/modelcontextprotocol/rust-sdk/pull/999)).

## Cara Discover dan Auto memilih semakan

Kedua-dua mod menghantar `server/discover` terlebih dahulu, melalui `discover_startup`
(`service/client.rs`, baris 1070–1190):

- Permintaan `_meta` menamakan setiap entri dalam `preferred_versions` secara bergilir-gilir.
  Versi dalam `ClientConfig::with_protocol_version` tidak digunakan di sini.
- Dalam `DiscoverResult`, rmcp memilih versi pilihan pertama yang disenaraikan oleh
  pelayan (`select_protocol_version`, baris 326). Jika tiada yang sepadan, ia
  memulangkan `NoCompatibleProtocolVersion` (baris 1126). Nilai kosong
  `preferred_versions` memulangkan `NoPreferredProtocolVersion` (baris 1083).
- Dalam `-32022`, rmcp mencuba semula dengan versi pilihan seterusnya yang disenaraikan oleh
  `data.supported` ralat itu, atau memulangkan `NoCompatibleProtocolVersion`
  (baris 1169).
- Kejayaan yang bukan `DiscoverResult`, seperti `{}`, memulangkan
  `ExpectedInitResult` (baris 1143). Kedua-dua mod tidak beralih kepada versi terdahulu.
- Sebarang ralat JSON-RPC berkaitan yang lain menandakan rakan setara itu sebagai legasi (baris 1187),
  kecuali `-32021` dan `-32020`, yang merupakan penolakan moden
  (`is_modern_rejection_code`, baris 973). Ralat pengangkutan dipulangkan, bukan
  dianggap sebagai legasi.
- Melalui Streamable HTTP, balasan 4xx kepada `server/discover` menjadi ralat JSON-RPC berkaitan. rmcp mengekalkan ralat pelayan itu sendiri atau menjana
  untuk isi kosong atau teks biasa. Kod 401 dan 403 kekal sebagai ralat pengangkutan `-32600`
  baris 412–454
  (`transport/streamable_http_client.rs`, `legacy_discover_response`,
  Kedua-dua mod hanya berbeza dari segi tindakan seterusnya).

baris 886–964 (`service/client.rs`,
tidak pernah menghantar):

- **`Initialize`** . Ia menjalankan `server/discover`jabat tangan dengan versi `initialize`
  versi. `ClientConfig` memulangkan ralat rakan setara legasi:
- **`Discover { preferred_versions }`** "Mod Discover tidak beralih kepada versi terdahulu"
  baris 902 (. Ia tidak mempunyai tamat masa terbina dalam,)jadi ia terus menunggu rakan setara yang senyap.
  menjalankan
- **`Auto { preferred_versions, legacy_version }`** selepas balasan `initialize` legasi. Jika gagal, ia memulangkan
  dengan kedua-dua `LegacyFallbackFailed` ralat
  baris 924–937 (. Ia juga beralih kepada versi terdahulu jika rakan setara tidak membalas dalam)10 saat
  , baris 764 (`DEFAULT_AUTO_DISCOVER_TIMEOUT`, kemudian mengabaikan balasan Discover yang)lewat
  baris 939–951 (. Pilihan kembali)menggunakan `initialize` jika ia
  `legacy_version` , jika tidak, menggunakan `Some`versi `ClientConfig` baris 926–928 dan 941–943
  (Versi).

ditetapkan secara lalai kepada `ClientConfig` , iaitu `ProtocolVersion::LATEST`, baris 156–159 dan 176
2026-07-28 (`model.rs`. Semakan itu tiada)jabat tangan, jadi pilihan kembali yang tidak dipinkan
menghantar `Auto` dengan `initialize` . Pin dengan
`"protocolVersion": "2026-07-28"`, baris 201
`legacy_version: Some(ProtocolVersion::LATEST_WITH_INITIALIZE)` (2025-11-25,
`model.rs`. Tamat masa 10 saat tidak boleh dikonfigurasikan melalui)baris 862
`serve_with_lifecycle` (Pemilihan yang diukur).

### Kami menjalankan setiap mod terhadap rakan setara beku dalam pelajaran ini menggunakan

contoh dalam `lifecycle`
penyelesaian teras tanpa keadaan Rust
[Lima baris pertama menggunakan](../../17-stateless-core/solution/rust/README.md).
. Baris HTTP `legacy_peer.py --discover-error <reply>`menggunakan
. Tarikh ialah semakan yang `http_peer.py --discover-status <status>`dilaporkan; apa-apa yang lain ialah ralat permulaan.
memberikan hasil yang sama dengan dan tanpa versi yang dipinkan `peer_info().protocol_version` Balasan rakan setara
Tiada hasil selepas 20 saat `Auto` HTTP 400, isi kosong
`legacy_version`.

| HTTP 401 | `Initialize` | `Discover` | `Auto` |
| --- | --- | --- | --- |
| `method-not-found` | 2025-11-25 | `-32601` | 2025-11-25 |
| `invalid-params` | 2025-11-25 | `-32602` | 2025-11-25 |
| `implementation-defined` | 2025-11-25 | `-32000` | 2025-11-25 |
| `empty-result` | 2025-11-25 | `ExpectedInitResult` | `ExpectedInitResult` |
| `silent` | 2025-11-25 | HTTP 403 | Pelayan Rust 17 |
| Meminkan versi penting pada wayar, bukan dalam jadual ini. Apabila menggunakan pilihan kembali, versi yang tidak dipinkan | 2025-11-25 | `-32600` | 2025-11-25 |
| menghantar | 2025-11-25 | `AuthRequired` | `AuthRequired` |
| dengan | 2025-11-25 | `InsufficientScope` | `InsufficientScope` |
| `modern_peer.py` | 2025-11-25 | 2026-07-28 | 2026-07-28 |
| , manakala versi yang dipinkan | `-32022` | 2026-07-28 | 2026-07-28 |

menghantar 2025-11-25. `Auto`
Maksudnya untuk klien anda: `initialize` beralih kepada versi terdahulu apabila berlaku sebarang ralat yang kelihatan seperti ralat legasi, termasuk `"protocolVersion": "2026-07-28"`dan `Auto`
, serta apabila rakan setara lambat. Selepas permulaan, semak

dan catatkan atau tolak penurunan versi.

- `Auto` tidak menurunkan versi apabila menerima HTTP 401 atau 403, jadi proksi pengesahan tidak boleh memaksanya `-32602` menggunakan jabat tangan legasi.
  `-32000`tidak pernah menurunkan versi, tetapi tidak tamat masa apabila rakan setara senyap.
  `peer_info().protocol_version` Balut
- `Auto` dalam
  Klien
- `Discover` tidak dapat mencapai pelayan yang hanya menyokong 2026-07-28.
  Klien HTTP Rust sedia ada menggunakan Discover `serve_with_lifecycle` dalam pelajaran 06 memanggil `tokio::time::timeout`.
- dengan `Initialize` melalui

## baris 20–27

[`calculator-httpclient`](../../../../../03-GettingStarted/06-http-streaming/solution/rust/calculator-httpclient/src/main.rs)
. Ia mencetak `serve_with_lifecycle` semakan yang dipilih daripada
`ClientLifecycleMode::Discover { preferred_versions: vec![V_2026_07_28] }`
baris 32 dan 40 `StreamableHttpClientTransport` (. Panggilan)nya
baris 14–18 `peer_info()` (tidak mempengaruhi)pemilihan Discover.
`with_protocol_version(V_2026_07_28)` Oleh sebab tiada pilihan kembali, klien ini gagal dengan setiap rakan setara legasi. Dengan (, klien ini keluar dengan) bagi 400 kosong,
bagi

401 dan
`http_peer.py`bagi 403. Ujian asapnya menyemak bahawa permintaan `-32600` adalah `AuthRequired` , kemudian
, dengan `InsufficientScope` , untuk setiap permintaan
dan tanpa `server/discover`, `tools/list`Jenis respons peka-MRTR `tools/call`Pelayan
`Mcp-Method`, `Mcp-Protocol-Version: 2026-07-28`memulangkan `_meta`, bukan
`Mcp-Session-Id`.

## , baris 639

- **dan.** `ServerHandler::call_tool` memulangkan `CallToolResponse`serta
  `CallToolResult` (`handler/server.rs`baris 511 dan 553). `get_prompt` ialah
  `read_resource` , atau `GetPromptResponse` , baris 105–113 `ReadResourceResponse`
  (, dan). `CallToolResponse` menukar dengan `Complete`, `InputRequired`baris 115
  `Task` (`model/mrtr.rs`. rmcp menghantar)hanya kepada rakan setara 2026-07-28 `CallToolResult` , baris 86–113
  `.into()` (Klien)menjawab `input_required` pusingan
  (`handler/server.rs`melalui).
- **anda, sehingga.** `RunningService::call_tool` , dan `input_required` memulangkan
  akhir `ClientHandler`, baris 2417; `DEFAULT_MRTR_MAX_ROUNDS` (10), baris 53
  menghantar satu pusingan dan menganggap balasan MRTR atau tugasan sebagai tidak dijangka `CallToolResult` (`service/client.rs`baris 1832
  `model/mrtr.rs`. Untuk memeriksa balasan mentah, gunakan). `Peer::call_tool` baris 1583
  Pelayan pelajaran 17 hanya memulangkan hasil. Pelayan ini tidak menguji (atau)Simpan keadaan di luar pengendali bagi setiap permintaan
  `call_tool_once` (Nota keluaran rmcp-v3.0.0 menyatakan: "RMCP mencipta pengendali baharu bagi setiap).

permintaan, jadi keadaan berterusan mesti disimpan di luar pengendali." Dokumentasi `Complete` menambah bahawa permintaan 2026-07-28 "sentiasa
`InputRequired` dihidangkan tanpa keadaan" tanpa mengira tetapan sesi legasi `Task`.

## , baris 227–230

Pelayan pelajaran 17 menyimpan bakulnya dalam
sebuah
`StreamableHttpServerConfig` dan mengklonkannya ke dalam setiap pengendali dalam kilang perkhidmatan
dalam
(`transport/streamable_http_server/tower.rs`Setiap pemegang terikat kepada pemanggil yang menciptanya, jadi klien yang berpindah).

antara replika akan mengekalkan bakulnya dan pemanggil lain tidak boleh menggunakannya. `Store` (Tahap dan sambungan
`Arc<Mutex<HashMap>>`) Rust ialah Tahap 1 dalam
(`replica_app` senarai SDK
[`src/lib.rs`](../../../../../03-GettingStarted/17-stateless-core/solution/rust/src/lib.rs)):

```rust
let service = StreamableHttpService::new(
    move || Ok(BasketServer::new(store.clone(), replica)),
    LocalSessionManager::default().into(),
    config,
);
```

Halaman
tahap SDK

## menyatakan bahawa SDK Tahap 1 "melaksanakan setiap ciri bukan percubaan" dan bahawa

"sambungan protokol [seperti Tasks dan MCP Apps](https://modelcontextprotocol.io/docs/sdk).
tidak diwajibkan untuk mana-mana [tahap". rmcp 3.12.1 mempunyai jenis untuk sambungan](https://modelcontextprotocol.io/community/sdk-tiers)
itu, tetapi pelajaran ini tidak mengujinya. Jangan dakwa sokongan sambungan Rust
berdasarkan kad ini. (Jalankan latihan rakan setara lama) Latihan rakan setara lama Rust
menjalankan ujian rakan setara lama dan moden dalam pelajaran ini terhadap rakan setara Python beku. Dari `io.modelcontextprotocol/tasks`
, jalankan
dan jangkakan 13 ujian lulus dalam empat perduaan.

## Ujian ini mengesahkan jadual pemilihan yang diukur dan turut membuktikan bahawa:

memulangkan ralat rakan setara legasi selepas hanya menghantar [, jadi ia tidak pernah menurunkan versi secara senyap.](../solution/rust/README.md) Laluan adalah relatif kepada
Pilihan kembali/menggunakan
`03-GettingStarted\20-migrate-legacy-peer\solution\rust`tanpa
`cargo test --locked` Klien yang tidak meminkan versi tidak

menurunkan versi apabila menerima HTTP 401 atau 403, jadi proksi pengesahan tidak boleh memaksanya

- **`Discover`** Semakan
  `server/discover`yang
- **`Auto`** menghantar `initialize` dan memilih 2025-11-25 untuk `-32601`,
  `-32602`, `-32000`, respons HTTP 400 kosong dan 10 saat senyap. Ia juga
  menggunakan `-32010` daripada probe. Berhadapan dengan rakan setara moden yang ketat, tindakan itu
  berakhir dengan `LegacyFallbackFailed` dengan kedua-dua ralat.
- Selepas `Auto` beralih kepada pilihan sandaran, `initialize` tidak mempunyai tamat masa, jadi bungkus proses permulaan dengan
  `tokio::time::timeout` dalam kedua-dua mod.
- rmcp tidak mengesahkan `structuredContent` terhadap `outputSchema` pada
  klien, jadi latihan ini `try_tool` melakukannya.

## Jalankan semakan kesetaraan

Gunakan Rust 1.100.1 dan Python 3.13.17 dengan `mcp==2.3.0`. Dari
`03-GettingStarted\17-stateless-core\solution\rust`:

```powershell
cargo build --locked
cargo test --locked
python -W error ..\..\test_protocol.py -- target\debug\server
python -W error ..\..\test_transcript.py -- target\debug\server
```

Jangkakan:

- **Cargo:** `4 passed` (ujian unit) dan `2 passed` (`tests/wire.rs`).
- **Ujian protokol:** `Ran 5 tests` dan `OK`.
- **Ujian transkrip:** `Ran 1 test` dan `OK`. Ujian ini memainkan semula kesemua sembilan langkah
  daripada transkrip wayar yang dikongsi.

Untuk menghasilkan semula satu baris dalam jadual pemilihan, jalankan `lifecycle` contoh dengan mod
mod (`initialize`, `discover`, `auto`, atau `auto-pinned`) dan rakan setara:

```powershell
cargo run --locked --quiet --example lifecycle -- auto `
  python ..\..\..\20-migrate-legacy-peer\solution\python\legacy_peer.py `
  --discover-error invalid-params
```

Jangkakan `CONNECTED after 0.2s: protocol 2025-11-25; tools/list -> Ok(1)`. Dengan
`discover`, jangkakan `ERROR after 0.1s: JSON-RPC error: -32602: Invalid request
parameters` dan kod keluar 1. Tempoh masa berbeza-beza.

Untuk rakan setara HTTP, mulakan `http_peer.py` dalam satu terminal. Ia mencetak
`Serving http://127.0.0.1:<port>/mcp`. Dalam terminal kedua, berikan URL itu:

```powershell
python ..\..\..\20-migrate-legacy-peer\solution\python\http_peer.py `
  --discover-status 400
```

```powershell
cargo run --locked --quiet --example lifecycle -- auto `
  http http://127.0.0.1:<port>/mcp
```

Untuk menjalankan ujian asap klien pelajaran 06, dari
`03-GettingStarted\06-http-streaming\solution\rust\calculator-httpclient`:

```powershell
cargo test --locked
```

Jangkakan `1 passed` daripada `tests/smoke.rs`.

Semakan ini meliputi penemuan, sampul bagi setiap permintaan dan ralat versi,
petunjuk cache dengan susunan alat yang tetap, pemegang yang terikat kepada pemanggil merentasi dua
replika, dan pemilihan kitar hayat terhadap rakan setara yang dibekukan. Semakan ini tidak meliputi
MRTR `input_required` pusingan, `subscriptions/listen`, sumber atau sebarang
sambungan.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan perkhidmatan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Walaupun kami berusaha untuk ketepatan, sila ambil maklum bahawa terjemahan automatik mungkin mengandungi kesilapan atau ketidaktepatan. Dokumen asal dalam bahasa asalnya harus dianggap sebagai sumber yang sahih. Untuk maklumat penting, terjemahan oleh manusia profesional adalah disyorkan. Kami tidak bertanggungjawab terhadap sebarang salah faham atau salah tafsir yang timbul daripada penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->