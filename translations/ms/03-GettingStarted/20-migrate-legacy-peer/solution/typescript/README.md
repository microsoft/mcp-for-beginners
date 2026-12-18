# Latihan rakan lama dalam TypeScript

> Pelajaran ini menyasarkan [spesifikasi MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Ini ialah versi TypeScript bagi latihan rakan lama/rakan moden dalam pelajaran ini.
Anda menyambungkan klien TypeScript rasmi kepada rakan beku yang sama seperti yang
[penyelesaian Python](../../../../../../03-GettingStarted/20-migrate-legacy-peer/solution/python) gunakan, kemudian buktikan melalui komunikasi rangkaian semakan protokol yang
dijalankan. Ujian menunjukkan keadaan SDK 2.4.0 berundur kepada 2025-11-25, keadaan
ia menolak, dan cara menjadikan penurunan taraf senyap gagal.

Baca [pelajaran](../../README.md) dan
[kad migrasi TypeScript](../../cards/typescript.md) dahulu. Kedua-duanya menerangkan
peraturan yang disemak oleh suite ini.

## Keperluan

- Node.js 26.14.0.
- Python 3.10 atau lebih baharu pada `PATH` as `python`. Rakan hanya menggunakan
  pustaka standard Python, jadi anda tidak perlu memasang apa-apa untuknya. Jika
  pentafsir `python3`, tetapkan `PYTHON=python3` sebelum menjalankan
  ujian.

Klien `@modelcontextprotocol/client` dikunci pada 2.4.0. TypeScript
dikunci pada 6.0.3 dan `@types/node` pada 26.0.0. Penggantian `cross-spawn` mengunci
komit keluaran huluan 7.1.1 mengikut `f408280b07671b1c24d22c7282259016da80403a`,
konvensyen repositori yang sama seperti yang digunakan oleh [penyelesaian teras tanpa keadaan](../../../17-stateless-core/solution/typescript/README.md)
. npm menyemak integriti arkib dalam fail kunci.

## Jalankan ujian

Daripada folder ini:

```powershell
npm ci
npm run build
npm test
```

Jangkakan `tests 30`, `pass 30` dan `fail 0` dalam masa kurang daripada 15 saat. Setiap ujian
memulakan proses rakan tersendiri dan menghentikannya apabila ujian tamat.

## Cara suite ini berfungsi

Ujian ini tidak menyertakan pelayan MCP. Ujian memulakan rakan Python daripada
`../python` dengan `python <peer>.py`:

| Rakan | Fungsinya |
| --- | --- |
| `auth_error_peer.py` | Pelayan stdio 2026-07-28 yang ketat. `get_forecast` memerlukan `WEATHER_TOKEN=let-me-in`, atau ia mengembalikan `-32010`. Ia menjawab `initialize` dengan `-32022`. |
| `legacy_peer.py` | Pelayan stdio 2025-11-25 yang dibekukan. `--discover-error` menentukan cara ia menjawab `server/discover`. |
| `broken_peer.py` | Rakan mati yang senyap atau menulis data yang tidak sah. |
| `http_peer.py` | Pelayan HTTP Streamable 2025-11-25 yang dibekukan dan menjawab `server/discover` dengan 400, 401 atau 403. |

Pembantu dalam `src` menguruskan kerja makmal:

- `trace.ts` merekod setiap mesej JSON-RPC, melalui stdio (`recordTransport`) atau
  HTTP (`recordingFetch`). `proveRevision()` menentukan daripada jejak sahaja
  semakan yang dijalankan. `requireModern()` membuat `SilentDowngradeError` melainkan
  jejak menunjukkan `server/discover` yang berjaya dan setiap permintaan kemudian
  membawa `2026-07-28` dalam `_meta`. Gunakannya sebagai pengawal CI.
- `peers.ts` memulakan rakan. `InPlaceStdioClientTransport` ialah
  subkelas kosong bagi `StdioClientTransport`. SDK 2.4.0 menjalankan probe stdio dalam proses saudara yang
  berjangka pendek hanya untuk kelas asas, jadi subkelas mengekalkan
  probe dalam proses sesi, tempat jejak dapat melihatnya.
- `outcomes.ts` melaporkan `unsupported` apabila rakan tidak mengiklankan
  keupayaan atau menyenaraikan alat, tanpa menghantar permintaan. Ia melaporkan
  `failed` apabila permintaan dihantar dan gagal.
- `policy.ts` mengandungi peraturan kebenaran makmal, yang diterangkan dalam
  [Tingkah laku SDK yang diperhatikan](#observed-sdk-behavior).

## Perkara yang dibuktikan oleh setiap ujian

Nama ujian dipaparkan sebagai `suite > test`.

| Ujian | Perkara yang dibuktikan | Peraturan |
| --- | --- | --- |
| rakan 2026-07-28 dalam mod automatik > mengesan 2026-07-28, tidak pernah menghantar initialize, dan menerima kandungan berstruktur yang sah mengikut skema | `mode: 'auto'` memberikan `getProtocolEra() === 'modern'` dan `2026-07-28`. Jejak itu `server/discover`, `tools/list`, `tools/call`, setiap permintaan membawa `2026-07-28` dalam `_meta`, dan `requireModern()` berjaya. | stdio: klien dwi-era "**PATUT** membuat probe dengan `server/discover` sebelum menghantar sebarang permintaan lain" ([stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)) |
| rakan 2026-07-28 dalam mod automatik > membuat probe dalam proses saudara dengan StdioClientTransport asas, jadi jejak sesi tidak dapat membuktikan era tersebut | Dengan `StdioClientTransport`asas, jejak sesi bermula pada `tools/list`, jadi `proveRevision()` menyatakan `unproven` dan `requireModern()` membuat lontaran ralat, walaupun `getProtocolEra()` menyatakan `modern`. | Amalan: buktikan era daripada komunikasi rangkaian yang anda rakam |
| rakan 2025-11-25 dalam mod automatik > berundur kepada initialize apabila server/discover mengembalikan method-not-found, invalid-params, ralat yang ditentukan pelaksanaan atau hasil kosong (4 ujian) | `-32601`, `-32602`, `-32000` dan hasil kosong semuanya berundur kepada `initialize` pada `2025-11-25`. Panggilan itu masih berfungsi, dan `requireModern()` membuat lontaran ralat. | stdio: "Sandaran **TIDAK BOLEH** bergantung pada satu kod ralat tertentu sahaja" |
| rakan 2025-11-25 dalam mod automatik > menunjukkan initialize tetapi bukan probe apabila StdioClientTransport asas membuat probe dalam proses saudara | Dengan probe saudara, jejak sesi menunjukkan `initialize` dan `notifications/initialized` serta tiada `server/discover`. | Amalan, seperti di atas |
| penurunan taraf senyap gagal > mod pin menolak rakan 2025-11-25 sebelum initialize | `{ pin: '2026-07-28' }` menolak dengan `SdkError` kod `EraNegotiationFailed`. Hanya `server/discover` dihantar. | [Pemberian versi](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#compatibility-matrix): klien moden berhadapan pelayan legasi: "Pada stdio, klien **PATUT** menghantar `server/discover` dahulu supaya kegagalan berlaku secara deterministik" |
| penurunan taraf senyap gagal > mod pin dengan probe saudara tidak pernah memulakan proses sesi sendiri | Dengan probe saudara, mod pin gagal sebelum proses sesi menghantar apa-apa. | Pemberian versi, seperti di atas |
| penurunan taraf senyap gagal > mod lalai menggunakan 2025-11-25 tanpa probe, dan pengawal jejak mengesannya | Mod lalai (`'legacy'`) menghantar `initialize` dahulu, bersambung pada `2025-11-25`, dan panggilan itu berfungsi. Hanya `requireModern()` menyedarinya. | Amalan: pengawal jejak makmal |
| penurunan taraf senyap gagal > mod lalai gagal dengan jelas apabila berhadapan rakan yang hanya menyokong 2026-07-28 | Rakan ketat menolak `initialize` dengan `UnsupportedProtocolVersionError` (`-32022`) dan `supported: ['2026-07-28']`, jadi `connect()` menolak. | [Pemberian versi](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#compatibility-matrix): klien legasi berhadapan pelayan moden gagal, dan kod ralat ditentukan oleh pelaksanaan. Pelayan moden sahaja "**PATUT** menyatakan versi protokol yang disokongnya dalam sebarang ralat yang dikembalikannya kepada permintaan `initialize` " |
| rakan yang tidak pernah menjawab probe > dianggap legasi pada stdio selepas tamat masa probe 500 ms dalam mod automatik | Tiada balasan dalam tempoh `probe.timeoutMs` berundur kepada `initialize`. | stdio: "tidak memberi respons dalam tempoh tamat masa yang munasabah: pelayan ialah legasi" |
| rakan yang tidak pernah menjawab probe > gagal dalam mod pin dan bukannya berundur | Kesenyapan yang sama ditolak dengan `EraNegotiationFailed` dalam mod pin. | Pemberian versi, seperti di atas: gagal secara deterministik |
| rakan yang tidak pernah menjawab probe > gagal dalam had masa apabila rakan mati (senyap, data tidak sah) | Rakan mati ditolak dengan `SdkError` kod `RequestTimeout` dalam tempoh tamat masa probe dan permintaan. Jejak kekal `unproven`. | Amalan: hadkan setiap penantian |
| pengesahan tidak pernah menentukan era melalui HTTP Streamable > 401 pada probe menolak sambungan() dan tidak pernah menghantar initialize | 401 ditolak dengan `SdkHttpError` kod `ClientHttpAuthentication`, status 401. Satu-satunya pertukaran HTTP ialah probe. | Amalan: 401 dan 403 datang daripada [keizinan](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization), bukan pemberian versi |
| pengesahan tidak pernah menentukan era melalui HTTP Streamable > 403 dengan insufficient_scope dilontarkan sebagai InsufficientScopeError dan tidak pernah menghantar initialize | 403 dengan `WWW-Authenticate: Bearer error="insufficient_scope"` ditolak dengan `InsufficientScopeError`, yang bukan `SdkError`. Tiada `initialize`. | Sama seperti di atas |
| pengesahan tidak pernah menentukan era melalui HTTP Streamable > 403 tanpa kandungan tambahan pada probe ditolak dengan ClientHttpForbidden | 403 tanpa pengepala itu ditolak dengan `SdkHttpError` kod `ClientHttpForbidden`. Ujian menjawab probe menggunakan `fetch` stub setempat. | Sama seperti di atas |
| gangguan bukan bukti era melalui HTTP Streamable > 500 pada probe ditolak dengan EraNegotiationFailed | 500 ditolak dengan `SdkHttpError` kod `EraNegotiationFailed`, status 500. Menggunakan stub. | Amalan: gangguan bukan bukti era |
| gangguan bukan bukti era melalui HTTP Streamable > tiada jawapan dalam tempoh tamat masa probe menyebabkan penolakan dengan RequestTimeout | Probe yang tergantung ditolak dengan `SdkError` kod `RequestTimeout` melalui HTTP. Ia tidak berundur. Menggunakan stub. | Sama seperti di atas |
| 400 kosong pada probe > berundur kepada 2025-11-25 dalam mod automatik | 400 kosong berundur kepada `initialize`, kemudian `tools/list` dan `tools/call` berfungsi. | HTTP Streamable: bagi 400, klien "**PATUT** memeriksa isi respons"; isi kosong bermaksud "undur kepada `initialize`" ([HTTP Streamable](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#backward-compatibility)) |
| 400 kosong pada probe > gagal dalam mod pin dan bukannya berundur | 400 yang sama ditolak dengan `EraNegotiationFailed` dalam mod pin. | Sama seperti di atas |
| tidak disokong bukan bermaksud gagal > melaporkan keupayaan yang tiada dan alat yang tiada sebagai tidak disokong tanpa menghantarnya | `resources` dan `get_alerts` adalah `unsupported`. Kedua-duanya tidak `resources/list` mahupun `tools/call` dihantar. | Amalan: keadaan tidak disokong dan gagal memerlukan pembaikan yang berbeza |
| ralat kebenaran ialah kegagalan, bukan penurunan taraf > panggilan tools yang dinafikan/gagal, dan sesi kekal pada 2026-07-28 | `-32010` pada `tools/call` ialah `failed`, era kekal `modern`, dan tiada `initialize` dihantar. Dengan token, panggilan itu `ok`. | Amalan: baiki kelayakan, jangan turunkan taraf |
| ralat kebenaran ialah kegagalan, bukan penurunan taraf > mod automatik SDK 2.4.0 menganggap probe stdio yang dinafikan sebagai legasi lalu menghantar initialize | Dengan `--guard-discover`, probe menerima `-32010`, dan `'auto'` menghantar `initialize` juga. Merekod tingkah laku SDK. | stdio, mengikut teksnya: "sebarang ralat lain ... pelayan ialah legasi" |
| ralat kebenaran ialah kegagalan, bukan penurunan taraf > pengawal makmal menghentikan probe stdio yang dinafikan sebelum initialize | `refusePermissionFallback()` menolak `connect()` dengan `PermissionDeniedError` sebelum `initialize` dihantar. | Amalan: penyimpangan sengaja makmal daripada teksnya |
| ralat kebenaran ialah kegagalan, bukan penurunan taraf > mod pin juga menghentikan probe stdio yang dinafikan sebelum initialize | Mod pin menolak dengan `EraNegotiationFailed`, dan hanya `server/discover` dihantar. | Pemberian versi, seperti di atas: gagal secara deterministik |
| kandungan berstruktur yang melanggar skema output > ditolak oleh klien dan dilaporkan sebagai gagal (moden, legasi) | Dengan `--bad-output`, `callTool()` mengeluarkan ralat `ProtocolError` `-32602` "Structured content does not match the tool's output schema", dalam kedua-dua era. Kandungan yang tidak sah itu dihantar melalui wayar, jadi alat itu memang dijalankan. | [Alat](https://modelcontextprotocol.io/specification/2026-07-28/server/tools#output-schema): "Pelayan **MESTI** menyediakan hasil berstruktur yang mematuhi skema ini" dan "Klien **SEPATUTNYA** mengesahkan hasil berstruktur terhadap skema ini" |
| kandungan berstruktur yang melanggar skema output > tidak diperiksa oleh SDK 2.4.0 apabila callTool() dijalankan sebelum listTools() | Tanpa `listTools()`, `callTool()` yang lebih awal, ia memulangkan kandungan yang tidak sah tanpa ralat. Merekodkan tingkah laku SDK. | Sama seperti di atas |

## Tingkah laku SDK yang diperhatikan

Ini diperoleh daripada ujian yang dijalankan pada 2026-12-05 dengan SDK 2.4.0, Node.js 26.14.0
dan Python 3.13.14 pada Windows.

- **Probe stdio dijalankan dalam proses yang berasingan.** Probe asas
  `StdioClientTransport` berjalan dalam proses kedua yang berjangka pendek, jadi
  jejak sesi anda tidak pernah memaparkan `server/discover`. Gunakan subkelas, seperti
  `InPlaceStdioClientTransport`, jika anda memerlukan probe itu dalam jejak yang sama.
- **Pengesahan pada HTTP tidak pernah memilih era.** Ralat 401 memberikan
  `SdkHttpError(ClientHttpAuthentication)` dan ralat 403 tanpa maklumat tambahan memberikan
  `SdkHttpError(ClientHttpForbidden)`. Ralat 403 dengan
  `error="insufficient_scope"` memberikan `InsufficientScopeError` sebaliknya: laluan peningkatan skop pengangkutan akan mengeluarkannya apabila anda belum mengkonfigurasi penyedia
  OAuth, dan ralat itu sampai kepada
  tanpa perubahan. Kendalikan kedua-duanya jika `connect()` anda mengendalikan ralat 403. SDK Python 2.3.0 beralih kepada mod sandaran apabila menerima ralat 401 tanpa maklumat tambahan; SDK TypeScript
  2.4.0 tidak berbuat demikian.
  Ralat kebenaran pada probe stdio memang memilih era
- **menganggap.** `'auto'`
  seperti ralat lain yang tidak dikenali lalu menghantar `-32010` Ini mematuhi peraturan stdio secara harfiah, tetapi menyembunyikan masalah sebenar. `initialize`.
  Gunakan mod pin, atau pengawal seperti
  Pengesahan output memerlukan cache yang telah dipanaskan `refusePermissionFallback()`.
- **menyemak.** `callTool()` terhadap
  `structuredContent` yang dicache oleh panggilan `outputSchema` yang terdahulu, dalam kedua-dua era. Tanpa panggilan itu, pengesahan tidak dilakukan. Itulah
  `listTools()`sebabnya
  menyenaraikan alat terlebih dahulu. `tryTool()` Rakan stdio yang terputus mencapai
- **Tiada respons pada probe stdio `initialize`.** bererti legasi, jadi
  menghantar `'auto'` lalu tamat masa dengan `initialize` . Hantar
  `RequestTimeout`kepada `{ timeout }` untuk mengehadkan tempoh menunggu itu. `connect()` Tidak diliputi

## BELUM DISAHKAN

**Linux dan macOS:**

- **Suite ini hanya dijalankan pada Windows. Contoh CI menjalankannya pada.** Linux, dan tiada larian CI yang melaksanakannya setakat ini.
  Cubaan semula pembetulan
- **Suite Python menyemak bahawa klien `-32022` mencuba semula sekali dengan versi yang dipersetujui bersama selepas.** . Port ini tidak berbuat demikian kerana
  ia memerlukan klien yang terlebih dahulu menawarkan versi yang tidak diketahui. Pilihan SDK `-32022`mungkin membenarkannya, tetapi perkara itu tidak diuji.
  dan
  `supportedProtocolVersions` pada probe
- **`-32020` Tiada rakan yang dibekukan menghantarnya, jadi `-32021` pengendalian SDK terhadapnya tidak diuji..** Awam
  Fail lock merekodkan proksi npm dalaman yang digunakan oleh fail lock lain yang dikomitkan.
- **daripada pendaftaran awam tidak `npm ci`.** dijalankan.
  (daripada pendaftaran awam) `npm ci` tidak
  dijalankan.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan perkhidmatan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Walaupun kami berusaha untuk ketepatan, sila ambil maklum bahawa terjemahan automatik mungkin mengandungi kesilapan atau ketidaktepatan. Dokumen asal dalam bahasa asalnya harus dianggap sebagai sumber yang sahih. Untuk maklumat penting, terjemahan oleh manusia profesional adalah disyorkan. Kami tidak bertanggungjawab terhadap sebarang salah faham atau salah tafsir yang timbul daripada penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->