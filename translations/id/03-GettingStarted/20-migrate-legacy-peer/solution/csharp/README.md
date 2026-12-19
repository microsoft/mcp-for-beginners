# Migrasikan peer November dengan C# SDK

> Pelajaran ini menargetkan [spesifikasi MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Jalankan peer MCP lama dan baru yang sama-sama dibekukan seperti pada
[solusi Python](../python/README.md) dengan C resmi# SDK,
`ModelContextProtocol` 2.4.1, dan buktikan dari wire revisi mana yang berjalan. Baca
terlebih dahulu [ikhtisar pelajaran](../../README.md) dan [kartu# C](../../cards/csharp.md)
terlebih dahulu.

Uji mandiri menjawab pertanyaan yang sama untuk C# seperti yang dijawab pengujian Python
untuk Python:

- Apakah klien mencapai 2026-07-28 tanpa `initialize` handshake?
- Apakah klien melakukan fallback ke 2025-11-25 hanya jika Anda mengizinkannya?
- Apakah penurunan versi diam-diam gagal dengan jelas?
- Apakah "tidak didukung" dan "gagal" tetap dibedakan?

## Prasyarat

- **.NET SDK 10.0.404.** Proyek ini menargetkan `net10.0`.
- **Python 3.10 atau yang lebih baru** di `PATH` sebagai `python`. CI menggunakan 3.13.17. Peer
  hanya menggunakan pustaka standar Python, jadi tidak ada yang perlu dipasang
  dengan pip. Untuk menggunakan interpreter lain, atur variabel lingkungan `PYTHON` tersebut,
  misalnya `$env:PYTHON = "py"`.

Satu-satunya paket NuGet adalah `ModelContextProtocol` 2.4.1. Setelah `dotnet restore`,
uji mandiri tidak memerlukan jaringan: setiap peer berjalan di mesin Anda, dan peer HTTP
mendengarkan di `127.0.0.1`.

## Isi folder ini

| File | Peran |
| --- | --- |
| `MigrationLab.csproj` | Aplikasi konsol. Memperlakukan peringatan sebagai kesalahan. |
| `Program.cs` | Titik masuk. Menjalankan uji mandiri. `--trace-dir <folder>` juga menulis satu jejak JSON Lines untuk setiap skenario. |
| `SelfTest.cs` | Tujuh pemeriksaan. Mencetak `PASS` atau `FAIL` untuk masing-masing, lalu keluar dengan kode 1 jika ada pemeriksaan yang gagal. |
| `LabPolicy.cs` | Aturan lab di atas SDK: `ProveRevision`, `RequireModern` pelindung jejak, `RefusePermissionDowngrade`, `ConnectAsync`, `TryToolAsync`, `TryResourcesAsync`, dan `outputSchema` pemeriksa kecil. |
| `Wire.cs` | Perekam dan peluncur peer. |

Peer tidak disalin. Uji mandiri memulai peer beku di
[`../python`](../python/README.md) dengan `python`, sehingga setiap bahasa berkomunikasi menggunakan
byte yang sama:

| Peer | Digunakan sebagai |
| --- | --- |
| `auth_error_peer.py` | Peer modern: server 2026-07-28 yang ketat. Dengan `WEATHER_TOKEN=let-me-in`, `get_forecast` berfungsi. Tanpanya, pemanggilan gagal dengan `-32010`. `--guard-discover` juga menolak probe. |
| `legacy_peer.py` | Server 2025-11-25 yang dibekukan. `--discover-error` menentukan cara server menjawab `server/discover`. |
| `broken_peer.py` | Peer mati yang tidak pernah menjawab (`--mode silent`) atau menulis non-JSON (`--mode garbage`). |
| `http_peer.py` | Server Streamable HTTP 2025-11-25 beku yang menjawab `server/discover` dengan 400, 401, atau 403. |

## Jalankan

Dari root repositori:

```powershell
cd 03-GettingStarted\20-migrate-legacy-peer\solution\csharp
dotnet restore
dotnet build --no-restore
dotnet run --no-build
```

Keluaran yang diharapkan. Baris pertama menunjukkan path lengkap di mesin Anda, dan
waktunya bervariasi:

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

Proses berjalan sekitar 10 detik, sebagian besar untuk memulai proses Python. Semua waktu tunggu
dibatasi: peer yang diam mendapat batas waktu probe 0,5 detik, peer mati gagal
dalam 6 detik, dan setiap skenario memiliki tenggat 30 detik.

Untuk menyimpan jejak wire, berikan sebuah folder:

```powershell
dotnet run --no-build -- --trace-dir traces
```

Setiap file berisi satu objek JSON per pesan, dengan `seq`, `dir`
(`client->server` atau `server->client`), status HTTP untuk skenario HTTP,
dan JSON-RPC `message`. Jejak C# tidak disertakan dalam commit, karena setiap proses menjalankan pemeriksaan
fakta yang sama. Hapus folder tersebut setelah selesai.

## Cara wire direkam

SDK tidak mencatat wire untuk Anda, jadi lab merekamnya di bawah klien:

- **stdio.** `RecordingClientTransport` membungkus `StdioClientTransport`. Ini
  merekam setiap pesan `JsonRpcMessage` yang dikirim klien dan setiap pesan yang
  dibaca kembali oleh SDK.
- **HTTP.** `RecordingHandler`, sebuah `DelegatingHandler` pada `HttpClient` yang digunakan, merekam setiap isi permintaan dan
  `HttpClientTransport` status serta isi respons.
  kemudian menentukan eranya hanya dari pesan-pesan tersebut. Keberhasilan

`ProveRevision` membuktikan penggunaan versi lama. Keberhasilan
`initialize` , diikuti hanya oleh `server/discover`permintaan yang memuat
dalam `io.modelcontextprotocol/protocolVersion` membuktikan penggunaan versi modern. Selain itu, hasilnya belum terbukti. `_meta`,
Jejak modern, dipersingkat. Tidak ada

yang dikirim, dan setiap permintaan `initialize` memuat versi:
Jejak fallback terhadap

```text
client->server {"method":"server/discover","params":{"_meta":{"io.modelcontextprotocol/protocolVersion":"2026-07-28",...}},"id":1}
server->client {"result":{"resultType":"complete","supportedVersions":["2026-07-28"],"capabilities":{"tools":{}},...},"id":1}
client->server {"method":"tools/list","params":{"_meta":{"io.modelcontextprotocol/protocolVersion":"2026-07-28",...}},"id":2}
client->server {"method":"tools/call","params":{"name":"get_forecast",...,"_meta":{"io.modelcontextprotocol/protocolVersion":"2026-07-28",...}},"id":3}
server->client {"result":{"resultType":"complete",...,"structuredContent":{"city":"Seattle","temperature_c":21.5,"conditions":"sunny"},"isError":false},"id":3}
```

Fallback `legacy_peer.py --discover-error method-not-found`:

```text
client->server {"method":"server/discover","params":{"_meta":{"io.modelcontextprotocol/protocolVersion":"2026-07-28",...}},"id":1}
server->client {"error":{"code":-32601,"message":"Method not found"},"id":1}
client->server {"method":"initialize","params":{"protocolVersion":"2025-11-25","capabilities":{},"clientInfo":{...}},"id":2}
server->client {"result":{"protocolVersion":"2025-11-25","capabilities":{"tools":{}},"serverInfo":{"name":"legacy-weather","version":"1.4.0"}},"id":2}
```

## Yang dibuktikan setiap pemeriksaan

Aturan dalam **tebal** mengutip spesifikasi. Baris bertanda *praktik* adalah pilihan rekayasa
lab ini, bukan persyaratan spesifikasi.

| Pemeriksaan | Yang dibuktikan | Aturan |
| --- | --- | --- |
| 1. Peer modern, tanpa `initialize` | Dengan `ProtocolVersion` tetap ada `null`, klien menegosiasikan 2026-07-28 dengan `auth_error_peer.py`. Wire-nya persis `server/discover`, `tools/list`, `tools/call`. Setiap permintaan memuat versi dalam `_meta`. `structuredContent` cocok dengan `outputSchema`, dan `RequireModern` berhasil. | Klien yang mendukung kedua era **SEBAIKNYA** melakukan probe dengan `server/discover` sebelum permintaan lainnya ([stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)). |
| 2. Peer lama melakukan fallback | `-32601`, `-32602`, dan `-32000` pada probe masing-masing menyebabkan `initialize`. `NegotiatedProtocolVersion` tetap berfungsi, `2025-11-25`, `get_forecast` menunjukkan versi lama, dan `ProveRevision` melempar `RequireModern` . Hasil discover kosong akan melempar `SilentDowngradeException`dan tidak mengirim `{}` Fallback `JsonException` TIDAK BOLEH `initialize`. | bergantung pada satu kode kesalahan tertentu **stdio** 3. Klien yang dipatok menolak penurunan versi ([Dengan](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)). |
| , klien melempar | "tidak mendukung versi protokol yang diminta '2026-07-28'" `ProtocolVersion = "2026-07-28"`setelah probe dan sebelum `McpException` (. Wire hanya berisi) , sehingga buktinya belum meyakinkan. `initialize`Klien yang hanya mendukung versi modern `server/discover`SEBAIKNYA | melakukan probe terlebih dahulu agar kegagalannya deterministik dan "menampilkan pesan kesalahan yang dapat ditindaklanjuti kepada pengguna" **pembuatan versi** 4. Peer yang diam dan peer mati memiliki batas waktu ([Peer yang mengabaikan probe akan mendapat](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#backward-compatibility-with-initialization-based-versions)). |
| setelah | 0,5 detik `notifications/cancelled` , lalu `DiscoverProbeTimeout`, dan berakhir pada 2025-11-25. Jika dipatok, peer yang sama gagal dengan `initialize`. Peer mati, baik yang diam maupun yang menulis data sampah, gagal dengan `McpException`dalam 6 detik, dan jejaknya tetap belum meyakinkan. `TimeoutException` Server lama menjawab dengan "kesalahan yang ditentukan oleh implementasi, | biasanya (atau `-32601` atau tidak menjawab sama sekali" `-32602`) stdio ([. Batas 6 detik adalah](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility))praktik *5. Autentikasi tidak pernah menentukan era*. |
| Melalui HTTP, 401 dan 403 pada probe melempar | , dan hanya `HttpRequestException`yang dikirim. Respons 400 kosong melakukan fallback ke 2025-11-25, dan klien yang dipatok menolaknya. Melalui stdio, SDK menjawab sebuah `server/discover` probe dengan mengirim `-32010` menghalangi permintaan yang `initialize`. `LabPolicy.ConnectAsync` sebelum mencapai wire, dan tetap memungkinkan peer `initialize` melakukan fallback. `-32601` Klien untuk kedua era | BOLEH **mencoba permintaan modern terlebih dahulu, lalu saat** itu `400 Bad Request` SEBAIKNYA **memeriksa isi respons** Streamable HTTP ([. Respons 401 dan 403 berasal dari](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#backward-compatibility))otorisasi [, bukan pembuatan versi. Menolak fallback setelah](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)merupakan `-32010` praktik *penyimpangan yang disengaja oleh lab ini dari bunyi harfiah spesifikasi.*: 6. Tidak didukung bukan berarti gagal |
| Terhadap peer lama, | tidak didukung karena `resources` merupakan `ServerCapabilities.Resources` , dan tidak ada `null`yang dikirim. `resources/list` tidak didukung karena `get_alerts` tidak menyertakannya, dan tidak ada `tools/list` yang dikirim. Sebuah `tools/call` pemanggilan tanpa token gagal dengan `get_forecast` , dan klien tetap menggunakan 2026-07-28 tanpa `-32010`Praktik `initialize`. | *Tidak didukung berarti pilih jalur lain. Gagal berarti lakukan penyelidikan..* 7. Kasus negatif skema keluaran |
| Dengan | , kedua peer mengembalikan `--bad-output`dan tidak ada `"temperature_c": "warm"` mengembalikan hasil tersebut tanpa kesalahan pada kedua era. `conditions`. `CallToolAsync` memeriksanya terhadap `TryToolAsync` dan melaporkan `outputSchema` Server `failed`. | WAJIB **mengembalikan hasil terstruktur yang sesuai dengan skema keluaran, dan klien** SEBAIKNYA **memvalidasinya** tools ([Setiap pemeriksaan gagal karena alasan yang tepat. Saat pemeriksaan izin di](https://modelcontextprotocol.io/specification/2026-07-28/server/tools)). |

dan pemeriksaan skema dinonaktifkan, pemeriksaan 5 dan 7
`RefusePermissionDowngrade` gagal dan proses berakhir dengan kode 1:
Yang dilakukan SDK 2.4.1

```text
FAIL 5 auth never selects an era: InvalidOperationException: 401: not classified as permission
FAIL 7 output schema negative case: InvalidOperationException: legacy_peer.py: Outcome { Status = ok, ... }
FAIL Migration lab self-test: 5 auth never selects an era, 7 output schema negative case
```

## Perilaku ini terlihat dari proses di atas dan dari

pada v2.4.1
[`McpClientImpl.cs` Uji mandiri memverifikasi setiap perilaku tersebut, sehingga perubahan SDK yang mengubahnya akan membuat](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/src/ModelContextProtocol.Core/Client/McpClientImpl.cs).
proses
gagal.

- **Setiap kesalahan JSON-RPC pada probe menyebabkan fallback,** kecuali `-32020`, `-32021`,
  dan `-32022`
  ([L380-L392](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/src/ModelContextProtocol.Core/Client/McpClientImpl.cs#L380-L392)).
  Termasuk juga `-32010`. SDK tidak memperlakukan kesalahan izin secara khusus,
  itulah sebabnya lab membungkus `ConnectAsync`.
- **HTTP 400 dan 404 menyebabkan fallback. Status lainnya tidak**
  ([L393-L408](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/src/ModelContextProtocol.Core/Client/McpClientImpl.cs#L393-L408)).
  Respons 401 atau 403 ditampilkan sebagai `HttpRequestException`, jadi melalui HTTP SDK
  sudah menolak menganggap kesalahan izin sebagai era.
- **Waktu probe habis menyebabkan fallback**
  ([L409-L414](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/src/ModelContextProtocol.Core/Client/McpClientImpl.cs#L409-L414)).
  Klien juga mengirim `notifications/cancelled` untuk probe.
- **Klien yang dipatok tetap melakukan probe,** lalu melempar `McpException` sebelum
  `initialize`
  ([L437-L449](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/src/ModelContextProtocol.Core/Client/McpClientImpl.cs#L437-L449)).
  Pesannya menyatakan server "tampaknya memerlukan handshake initialize",
  meskipun probe ditolak dengan `-32010`. Periksa jejak untuk menemukan
  penyebab sebenarnya.
- **Hasil discover kosong bukan sinyal untuk fallback.** `{}` melempar
  `JsonException` karena anggota yang wajib `DiscoverResult` tidak ada. Tabel stdio
  pelajaran ini memperlakukan "hasil yang bukan `DiscoverResult`" sebagai
  versi lama, sedangkan lab Python melakukan fallback. Klien C# justru gagal dengan jelas.
- **Klien tidak memvalidasi `structuredContent`.** `CallToolAsync`
  mengembalikan konten yang merusak `outputSchema` tanpa kesalahan. Validasi konten tersebut
  sendiri, seperti yang dilakukan `TryToolAsync` .
- **Pembaca stdio membuang baris yang bukan JSON**
  ([`StreamClientSessionTransport.cs` L166](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/src/ModelContextProtocol.Core/Client/StreamClientSessionTransport.cs#L166)).
  Peer yang menulis data sampah terlihat sama seperti peer yang diam, dan perekam
  tidak dapat melihat baris-baris itu karena berada di atas parser.

`SchemaCheck` di `LabPolicy.cs` hanya mencakup kata kunci yang digunakan skema lab:
`type`, `enum`, `required`, `properties`, `items`, dan skema `false` . Dalam
produksi, gunakan validator JSON Schema 2020-12 yang lengkap.

## BELUM DIVERIFIKASI

Kasus-kasus ini tidak diuji, jadi README ini tidak membuat klaim tentangnya selain
hal yang dinyatakan oleh sumber SDK:

- **`-32022` dengan versi yang sama-sama didukung, atau tanpa versi yang sama-sama didukung.** peer yang dibekukan
  hanya mendukung satu versi modern, jadi tidak dapat memicu jalur
  percobaan ulang SDK
  ([L335-L365](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/src/ModelContextProtocol.Core/Client/McpClientImpl.cs#L335-L365)).
- **`-32020` dan `-32021` pada probe.** Tidak ada peer yang dibekukan yang mengirimkannya. Sumber
  melempar ulang keduanya tanpa fallback
  ([L366-L379](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/src/ModelContextProtocol.Core/Client/McpClientImpl.cs#L366-L379)).
- **HTTP 404, 405, 5xx, pengalihan, dan waktu tunggu HTTP.** `http_peer.py` hanya
  menjawab dengan 400, 401, dan 403.
- **Linux dan macOS.** Uji mandiri hanya berhasil di Windows. CI menjalankannya di
  `ubuntu-24.04`, yang belum pernah diamati untuk proyek ini.
- **Mulai dingin.** Peer yang menjawab mendapat waktu 10 detik
  `DiscoverProbeTimeout`, seperti yang [kartu# C](../../cards/csharp.md) sarankan.
  Uji mandiri belum diukur pada agen build yang sibuk.
- **OAuth dan `subscriptions/listen`.** Lab tidak mencakup keduanya.

Kembali ke [ringkasan pelajaran](../../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan layanan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Meskipun kami berupaya untuk mencapai akurasi, harap diketahui bahwa terjemahan otomatis mungkin mengandung kesalahan atau ketidakakuratan. Dokumen asli dalam bahasa aslinya harus dianggap sebagai sumber yang sah. Untuk informasi penting, disarankan menggunakan terjemahan profesional oleh manusia. Kami tidak bertanggung jawab atas kesalahpahaman atau penafsiran yang keliru yang timbul dari penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->