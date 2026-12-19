# Migrasikan rakan setara November dengan C# SDK

> Pelajaran ini menyasarkan [spesifikasi MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Jalankan rakan setara MCP lama dan baharu yang sama dan dibekukan seperti
[penyelesaian Python](../python/README.md) dengan C rasmi# SDK,
`ModelContextProtocol` 2.4.1, dan buktikan melalui wayar semakan yang dijalankan. Baca
gambaran keseluruhan [pelajaran](../../README.md) dan [kad# C](../../cards/csharp.md)
dahulu.

Ujian kendiri menjawab soalan yang sama untuk C# seperti yang dijawab oleh ujian Python
untuk Python:

- Adakah klien mencapai 2026-07-28 tanpa `initialize` jabat tangan?
- Adakah ia berundur kepada 2025-11-25 hanya apabila anda membenarkannya?
- Adakah penurunan taraf senyap gagal dengan jelas?
- Adakah "tidak disokong" dan "gagal" dibezakan?

## Prasyarat

- **.NET SDK 10.0.404.** Projek ini menyasarkan `net10.0`.
- **Python 3.10 atau lebih baharu** pada `PATH` sebagai `python`. CI menggunakan 3.13.17. Rakan setara hanya menggunakan pustaka standard Python, jadi tiada apa-apa yang perlu dipasang
  dengan pip. Untuk menggunakan pentafsir lain, tetapkan
  pemboleh ubah persekitaran, `PYTHON` contohnya
  Satu-satunya pakej NuGet ialah `$env:PYTHON = "py"`.

2.4.1. Selepas `ModelContextProtocol` ujian kendiri tidak memerlukan rangkaian: setiap rakan setara berjalan pada mesin anda, dan rakan setara HTTP `dotnet restore`,
mendengar pada
Kandungan folder ini `127.0.0.1`.

## Fail

| Peranan | Aplikasi konsol. Menganggap amaran sebagai ralat. |
| --- | --- |
| `MigrationLab.csproj` | Titik masuk. Menjalankan ujian kendiri. |
| `Program.cs` | juga menulis satu jejak JSON Lines bagi setiap senario. `--trace-dir <folder>` Tujuh semakan. Memaparkan |
| `SelfTest.cs` | atau `PASS` bagi setiap semakan dan keluar dengan kod 1 jika mana-mana semakan gagal. `FAIL` Peraturan makmal di atas SDK: |
| `LabPolicy.cs` | , pengawal jejak, `ProveRevision`, dan `RequireModern` penyemak kecil. `RefusePermissionDowngrade`, `ConnectAsync`, `TryToolAsync`, `TryResourcesAsync`Perakam dan pelancar rakan setara. `outputSchema` Rakan setara tidak disalin. Ujian kendiri memulakan rakan setara yang dibekukan dalam |
| `Wire.cs` | dengan |

, jadi setiap bahasa berkomunikasi dengan
[`../python`](../python/README.md) bait yang sama: `python`Rakan setara
Digunakan sebagai

| Rakan setara moden: pelayan 2026-07-28 yang ketat. Dengan | berfungsi. Tanpanya, panggilan gagal dengan |
| --- | --- |
| `auth_error_peer.py` | juga menolak prob. `WEATHER_TOKEN=let-me-in`, `get_forecast` Pelayan 2025-11-25 yang dibekukan. `-32010`. `--guard-discover` menentukan cara ia menjawab |
| `legacy_peer.py` | Rakan setara mati yang tidak pernah menjawab `--discover-error` atau menulis bukan JSON `server/discover`. |
| `broken_peer.py` | Pelayan Streamable HTTP 2025-11-25 yang dibekukan dan menjawab (`--mode silent`) dengan 400, 401 atau 403. (`--mode garbage`). |
| `http_peer.py` | Jalankan `server/discover` Dari akar repositori: |

## Output yang dijangka. Baris pertama menunjukkan laluan penuh pada mesin anda, dan

masa berbeza-beza:

```powershell
cd 03-GettingStarted\20-migrate-legacy-peer\solution\csharp
dotnet restore
dotnet build --no-restore
dotnet run --no-build
```

Pelaksanaan mengambil masa kira-kira 10 saat, kebanyakannya untuk memulakan proses Python. Setiap penantian
mempunyai had: prob rakan setara senyap tamat masa selepas 0.5 saat, rakan setara mati gagal

```text
Peers: ...\03-GettingStarted\20-migrate-legacy-peer\solution\python (Python: python)
PASS 1 modern peer, no initialize: modern 2026-07-28; sent server/discover, tools/list, tools/call; structuredContent matches outputSchema
PASS 2 old peer falls back: method-not-found (-32601), invalid-params (-32602), implementation-defined (-32000) -> 2025-11-25, call works, trace guard flags it; empty-result fails loudly (JsonException, no initialize)
PASS 3 pinned client refuses downgrade: McpException before initialize; sent server/discover; proof unproven
PASS 4 silent and dead peers are bounded: silent discover -> cancelled, 2025-11-25 in 0.5s; pinned refuses in 0.5s (McpException); dead silent fails in 1.5s (TimeoutException, unproven); dead garbage fails in 1.5s (TimeoutException, unproven)
PASS 5 auth never selects an era: HTTP 401 -> HttpRequestException, no initialize; HTTP 403 -> HttpRequestException, no initialize; HTTP 400 -> 2025-11-25 (pinned refuses); stdio -32010 -> SDK sends initialize, peer answers -32022 (UnsupportedProtocolVersionException); lab wrapper stops it before initialize (PermissionDeniedException) but lets -32601 fall back; pinned SDK sends no initialize but reports a version mismatch, so the trace classifies -32010
PASS 6 unsupported is not failed: resources unsupported, get_alerts unsupported (no request sent); get_forecast without token failed (-32010), still 2026-07-28
PASS 7 output schema negative case: legacy_peer.py (2025-11-25): SDK accepted it, helper failed it; auth_error_peer.py (2026-07-28): SDK accepted it, helper failed it -> $.temperature_c: expected number; 'conditions' is missing
PASS Migration lab self-test: 7 checks in 9.6s, protocol 2026-07-28, ModelContextProtocol 2.4.1.
```

dalam masa 6 saat, dan setiap senario mempunyai had masa 30 saat.
Untuk menyimpan jejak wayar, berikan folder:
Setiap fail mengandungi satu objek JSON bagi setiap mesej, dengan

atau

```powershell
dotnet run --no-build -- --trace-dir traces
```

, status HTTP bagi senario HTTP, `seq`, `dir`
(`client->server` dan JSON-RPC `server->client`). Jejak C
tidak dimasukkan ke dalam repositori, kerana setiap pelaksanaan `message`menyemak fakta yang sama. Padam folder itu apabila anda selesai.# Cara wayar direkodkan
SDK tidak merekodkan wayar untuk anda, jadi makmal merekodkannya di bawah klien:

## stdio

membalut

- **. Ia.** `RecordingClientTransport` merekodkan setiap `StdioClientTransport`yang dihantar oleh klien dan setiap mesej yang
  dibaca semula oleh SDK. `JsonRpcMessage` HTTP
  , sebuah
- **pada.** `RecordingHandler`yang `DelegatingHandler` digunakan, merekodkan setiap isi permintaan dan status serta isi `HttpClient` respons.
  `HttpClientTransport` kemudian menentukan eranya berdasarkan mesej tersebut sahaja. Yang berjaya
  membuktikan era lama. Yang berjaya

`ProveRevision` , diikuti hanya oleh
`initialize` permintaan yang membawa `server/discover`dalam
membuktikan era moden. Selain itu, keputusannya tidak dapat dibuktikan. `io.modelcontextprotocol/protocolVersion` Jejak moden, dipendekkan. Tiada `_meta`,
dihantar, dan setiap permintaan

membawa versi: `initialize` Jejak sandaran terhadap
Perkara yang dibuktikan oleh setiap semakan

```text
client->server {"method":"server/discover","params":{"_meta":{"io.modelcontextprotocol/protocolVersion":"2026-07-28",...}},"id":1}
server->client {"result":{"resultType":"complete","supportedVersions":["2026-07-28"],"capabilities":{"tools":{}},...},"id":1}
client->server {"method":"tools/list","params":{"_meta":{"io.modelcontextprotocol/protocolVersion":"2026-07-28",...}},"id":2}
client->server {"method":"tools/call","params":{"name":"get_forecast",...,"_meta":{"io.modelcontextprotocol/protocolVersion":"2026-07-28",...}},"id":3}
server->client {"result":{"resultType":"complete",...,"structuredContent":{"city":"Seattle","temperature_c":21.5,"conditions":"sunny"},"isError":false},"id":3}
```

Peraturan dalam `legacy_peer.py --discover-error method-not-found`:

```text
client->server {"method":"server/discover","params":{"_meta":{"io.modelcontextprotocol/protocolVersion":"2026-07-28",...}},"id":1}
server->client {"error":{"code":-32601,"message":"Method not found"},"id":1}
client->server {"method":"initialize","params":{"protocolVersion":"2025-11-25","capabilities":{},"clientInfo":{...}},"id":2}
server->client {"result":{"protocolVersion":"2025-11-25","capabilities":{"tools":{}},"serverInfo":{"name":"legacy-weather","version":"1.4.0"}},"id":2}
```

## tebal

memetik spesifikasi. Baris berlabel **amalan** ialah pilihan kejuruteraan makmal ini, bukannya keperluan spesifikasi. *Semakan* Perkara yang dibuktikan
Peraturan

| 1. Rakan setara moden, tanpa | Dengan | dikekalkan |
| --- | --- | --- |
| , klien merundingkan 2026-07-28 dengan `initialize` | . Wayarnya tepat `ProtocolVersion` . Setiap permintaan membawa versi dalam `null`sepadan dengan `auth_error_peer.py`, dan `server/discover`, `tools/list`, `tools/call`berjaya. `_meta`. `structuredContent` Klien yang menyokong kedua-dua era `outputSchema`SEPATUTNYA `RequireModern` membuat prob dengan | sebelum sebarang permintaan lain **stdio** 2. Rakan setara lama berundur `server/discover` , dan ([pada prob kedua-duanya membawa kepada](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)). |
| masih berfungsi, | `-32601`, `-32602`menandakan era lama, dan `-32000` mengeluarkan `initialize`. `NegotiatedProtocolVersion` . Hasil discover kosong mengeluarkan `2025-11-25`, `get_forecast` dan tidak menghantar sebarang `ProveRevision` Sandaran `RequireModern` TIDAK BOLEH `SilentDowngradeException`bergantung pada satu kod ralat tertentu `{}` stdio `JsonException` 3. Klien yang dipinkan menolak penurunan taraf `initialize`. | Dengan **, klien mengeluarkan** "tidak menyokong versi protokol yang diminta '2026-07-28'" ([selepas prob dan sebelum](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)). |
| . Wayar hanya mengandungi | , dan bukti tidak dapat dipastikan. `ProtocolVersion = "2026-07-28"`Klien moden sahaja `McpException` (SEPATUTNYA) membuat prob dahulu supaya kegagalannya pasti dan "memaparkan ralat yang boleh diambil tindakan kepada pengguna" `initialize`versi `server/discover`4. Rakan setara senyap dan mati mempunyai had masa | Rakan setara yang mengabaikan prob mendapat **selepas** 0.5 saat tamat masa, kemudian ([, dan berakhir pada 2025-11-25. Jika dipinkan, rakan setara yang sama gagal dengan](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#backward-compatibility-with-initialization-based-versions)). |
| . Rakan setara mati, sama ada senyap atau menulis data sampah, gagal | dalam masa 6 saat, dan jejaknya kekal tidak dapat dibuktikan. `notifications/cancelled` Pelayan lama menjawab dengan "ralat yang ditakrifkan pelaksanaan, `DiscoverProbeTimeout`lazimnya `initialize`atau `McpException`atau langsung tidak menjawab" `TimeoutException` stdio | . Had 6 saat ialah (amalan `-32601` 5. Pengesahan tidak menentukan era `-32602`) Melalui HTTP, 401 dan 403 pada prob mengeluarkan ([, dan hanya](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility))dihantar. 400 kosong berundur kepada 2025-11-25, manakala klien yang dipinkan menolaknya. Melalui stdio, SDK menjawab prob *dengan menghantar*. |
| menghalang perkara itu daripada | sampai ke wayar, namun masih membenarkan rakan setara `HttpRequestException`berundur. `server/discover` Klien dua era `-32010` BOLEH `initialize`. `LabPolicy.ConnectAsync` mencuba permintaan moden dahulu, dan jika `initialize` ia `-32601` SEPATUTNYA | memeriksa isi **Streamable HTTP** . 401 dan 403 berpunca daripada `400 Bad Request` keizinan **, bukannya pemversian. Keengganan untuk berundur selepas** ialah ([amalan](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#backward-compatibility))penyimpangan yang disengajakan oleh makmal ini daripada tafsiran harfiah spesifikasi. [6. Tidak disokong bukan bermaksud gagal](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)Terhadap rakan setara lama, `-32010` tidak disokong kerana *ialah*: , dan tiada |
| dihantar. | tidak disokong kerana `resources` tidak menyertakannya, dan tiada `ServerCapabilities.Resources` dihantar. Panggilan `null`tanpa token gagal dengan `resources/list` , dan klien kekal pada 2026-07-28 tanpa `get_alerts` Amalan `tools/list` Tidak disokong bermaksud pilih laluan lain. Gagal bermaksud siasat. `tools/call` 7. Kes negatif skema output `get_forecast` Dengan `-32010`, kedua-dua rakan setara memulangkan `initialize`. | *dan tiada.* memulangkan hasil itu tanpa ralat dalam kedua-dua era. |
| menyemaknya berbanding | dan melaporkan `--bad-output`Pelayan `"temperature_c": "warm"` MESTI `conditions`. `CallToolAsync` memulangkan hasil berstruktur yang mematuhi skema output, dan klien `TryToolAsync` SEPATUTNYA `outputSchema` mengesahkannya `failed`. | tools **Setiap semakan gagal atas sebab yang betul. Apabila semakan keizinan dalam** dan semakan skema dilumpuhkan, semakan 5 dan 7 **gagal dan pelaksanaan keluar dengan kod 1:** Perilaku SDK 2.4.1 ([Perilaku ini diperoleh daripada pelaksanaan di atas dan daripada](https://modelcontextprotocol.io/specification/2026-07-28/server/tools)). |

pada v2.4.1
`RefusePermissionDowngrade` Ujian kendiri mengesahkan setiap satunya, jadi perubahan SDK yang mengubahnya menyebabkan
pelaksanaan

```text
FAIL 5 auth never selects an era: InvalidOperationException: 401: not classified as permission
FAIL 7 output schema negative case: InvalidOperationException: legacy_peer.py: Outcome { Status = ok, ... }
FAIL Migration lab self-test: 5 auth never selects an era, 7 output schema negative case
```

## gagal.

Sebarang ralat JSON-RPC pada prob menyebabkan sandaran
[`McpClientImpl.cs` kecuali](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/src/ModelContextProtocol.Core/Client/McpClientImpl.cs).
dan
L380-L392

- **Itu termasuk,** . SDK tidak menganggap ralat keizinan sebagai sesuatu yang istimewa, `-32020`, `-32021`,
  sebab itulah makmal membalut `-32022`
  ([HTTP 400 dan 404 menyebabkan sandaran. Status lain tidak](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/src/ModelContextProtocol.Core/Client/McpClientImpl.cs#L380-L392)).
  L393-L408 `-32010`401 atau 403 dipaparkan sebagai
  , jadi melalui HTTP SDK `ConnectAsync`.
- **sedia menolak untuk membaca ralat keizinan sebagai era.**
  ([Tamat masa prob menyebabkan sandaran](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/src/ModelContextProtocol.Core/Client/McpClientImpl.cs#L393-L408)).
  L409-L414 `HttpRequestException`Klien juga menghantar
  untuk prob.
- **Klien yang dipinkan tetap membuat prob**
  ([kemudian mengeluarkan](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/src/ModelContextProtocol.Core/Client/McpClientImpl.cs#L409-L414)).
  sebelum `notifications/cancelled` L437-L449
- **Mesej itu menyatakan pelayan "nampaknya memerlukan jabat tangan initialize",,** walaupun prob ditolak dengan `McpException` . Baca jejak untuk mencari
  `initialize`
  ([punca sebenar.](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/src/ModelContextProtocol.Core/Client/McpClientImpl.cs#L437-L449)).
  Hasil discover kosong bukan petunjuk untuk membuat sandaran
  mengeluarkan `-32010`kerana ahli yang diperlukan tiada. Jadual stdio dalam
  pelajaran menganggap "hasil yang bukan
- **" sebagai.** `{}` era lama, dan makmal Python berundur. Klien C
  `JsonException` sebaliknya gagal dengan jelas. `DiscoverResult` MESTI
  SEPATUTNYA `DiscoverResult`SEPATUTNYA
  alat# C
- **Pelanggan tidak mengesahkan `structuredContent`.** `CallToolAsync`
  mengembalikan kandungan yang melanggar `outputSchema` tanpa ralat. Sahkan kandungan itu
  sendiri, seperti yang `TryToolAsync` lakukan.
- **Pembaca stdio menggugurkan baris yang bukan JSON**
  ([`StreamClientSessionTransport.cs` L166](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/src/ModelContextProtocol.Core/Client/StreamClientSessionTransport.cs#L166)).
  Rakan setara yang menulis data sampah kelihatan sama seperti rakan yang senyap, dan perakam
  tidak dapat melihat baris tersebut kerana ia berada di atas penghurai.

`SchemaCheck` dalam `LabPolicy.cs` meliputi hanya kata kunci yang digunakan oleh skema makmal:
`type`, `enum`, `required`, `properties`, `items`, dan `false` skema. Dalam
persekitaran produksi, gunakan pengesah JSON Schema 2020-12 yang lengkap.

## BELUM DISAHKAN

Kes-kes ini tidak diuji, jadi README ini tidak membuat sebarang dakwaan mengenainya selain daripada
apa yang dinyatakan oleh kod sumber SDK:

- **`-32022` dengan versi yang sepadan, atau tanpa versi yang sepadan.** Rakan setara statik
  hanya menyokong satu versi moden, jadi tidak dapat mencetuskan laluan
  percubaan semula SDK
  ([L335-L365](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/src/ModelContextProtocol.Core/Client/McpClientImpl.cs#L335-L365)).
- **`-32020` dan `-32021` pada probe.** Tiada rakan setara statik menghantarnya. Kod sumber
  melemparkan semula kedua-duanya tanpa sandaran
  ([L366-L379](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/src/ModelContextProtocol.Core/Client/McpClientImpl.cs#L366-L379)).
- **HTTP 404, 405, 5xx, ubah hala dan tamat masa HTTP.** `http_peer.py` sahaja
  menjawab 400, 401 dan 403.
- **Linux dan macOS.** Ujian kendiri hanya lulus pada Windows. CI menjalankannya pada
  `ubuntu-24.04`, yang belum pernah diperhatikan untuk projek ini.
- **Permulaan sejuk.** Rakan setara yang menjawab mendapat tempoh 10 saat
  `DiscoverProbeTimeout`, seperti yang [kad# kad](../../cards/csharp.md) cadangkan.
  Ujian kendiri belum diukur pada ejen binaan yang sibuk.
- **OAuth dan `subscriptions/listen`.** Makmal ini tidak meliputi mana-mana satu pun.

Kembali ke [gambaran keseluruhan pelajaran](../../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan perkhidmatan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Walaupun kami berusaha untuk ketepatan, sila ambil maklum bahawa terjemahan automatik mungkin mengandungi kesilapan atau ketidaktepatan. Dokumen asal dalam bahasa asalnya harus dianggap sebagai sumber yang sahih. Untuk maklumat penting, terjemahan oleh manusia profesional adalah disyorkan. Kami tidak bertanggungjawab terhadap sebarang salah faham atau salah tafsir yang timbul daripada penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->