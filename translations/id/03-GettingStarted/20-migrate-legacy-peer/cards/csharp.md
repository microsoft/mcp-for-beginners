# C# kartu migrasi

> Pelajaran ini menargetkan [spesifikasi MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Gunakan kartu ini untuk memindahkan peer MCP C# dari revisi 2025-11-25 ke
2026-07-28 dengan SDK C resmi# 2.4.1. Cakupannya meliputi patch 2.4.0 ke 2.4.1, HTTP stateless, klien yang mendahulukan discovery, API yang tidak digunakan lagi, dan lokasi
ekstensi Tasks.
Tugas

## Pilih pustaka

- **SDK resmi.** Gunakan C# SDK 2.4.1 pada .NET SDK 10.0.404 (runtime 10.0.15),
  dengan target `net10.0`. C# berada di Tier 1 dalam
  [daftar SDK](https://modelcontextprotocol.io/docs/sdk).
  - `ModelContextProtocol` 2.4.1: hosting, dependency injection, dan stdio.
  - `ModelContextProtocol.AspNetCore` 2.4.1: server Streamable HTTP
    (`WithHttpTransport` dan `MapMcp`).
  - `ModelContextProtocol.Core` 2.4.1 disertakan melalui kedua paket.
- **Satu paket, kedua revisi.** Tidak seperti Java, tidak ada paket "modern" yang terpisah.
  Pilih revisi dengan `ProtocolVersion` di server dan
  opsi klien.

## Dari 2.4.0 ke 2.4.1

[Versi 2.4.1](https://github.com/modelcontextprotocol/csharp-sdk/releases/tag/v2.4.1)
dirilis pada 2026-12-04. Ini adalah patch serialisasi, bukan perubahan protokol. Tampilan
[perbandingan](https://github.com/modelcontextprotocol/csharp-sdk/compare/v2.4.0...v2.4.1)
tidak mengubah kode discovery atau negosiasi klien. Tiga perubahannya:

- **Konten beranotasi
  ([#2039](https://github.com/modelcontextprotocol/csharp-sdk/pull/2039)).**
  Di 2.4.0, konten dengan `annotations` dan tautan sumber daya dengan `icons`
  gagal diserialisasi. Klien menerima `-32603` "Terjadi kesalahan." 2.4.1
  memperbaikinya.
- **Properti null
  ([#2067](https://github.com/modelcontextprotocol/csharp-sdk/pull/2067)).**
  Opsi serializer bawaan kini menulis `null` properti yang ditentukan pengguna,
  di `structuredContent` dan dalam argumen tool yang dikirim klien. Tipe
  protokol tetap menghilangkan anggota null. Server Tasks kini selalu menulis `ttlMs`
  (`null` berarti tidak terbatas), dan klien Tasks 2.4.0 tidak dapat membaca
  `"ttlMs": null`. Tingkatkan klien Tasks terlebih dahulu, atau tetapkan nilai
  `DefaultTimeToLive`.
- **Media sampling
  ([#2034](https://github.com/modelcontextprotocol/csharp-sdk/pull/2034)).**
  Data gambar dan audio untuk sampling tidak lagi dikodekan base64 dua kali.

Tidak satu pun perubahan ini memengaruhi pemanggilan yang dicontohkan dalam pelajaran. Setiap sampel C# sampel
dibangun dengan `0 Warning(s)` dan `0 Error(s)` serta lulus pengujiannya pada kedua
versi. Pemeriksaan kontrak di
[`SdkContractSmoke.cs`](../../../../../03-GettingStarted/tests/dotnet/SdkContractSmoke.cs) membuktikan kedua
perbaikan tersebut. Pada 2.4.0, pengujian gagal dengan alasan yang tepat:

```text
FAIL contract nullable structured output: ...$.note: required property missing in {"id":"a1"}
FAIL contract annotated content: McpProtocolException: Request failed (remote): An error occurred.
```

## Server: HTTP stateless adalah bawaan

`HttpServerTransportOptions.SessionMode` secara bawaan menggunakan
`HttpServerSessionMode.Stateless` sejak 2026-07-28 (SEP-2567). `Stateless` merupakan
properti praktis untuk `SessionMode`: `Stateless = true` memilih
`HttpServerSessionMode.Stateless`. Sampel pelajaran menetapkannya secara eksplisit agar
maksudnya terlihat:

```csharp
builder.Services.AddMcpServer(o => o.ProtocolVersion = "2026-07-28")
    .WithHttpTransport(o => o.Stateless = true)
    .WithTools<BasketTools>();
// ...
app.MapMcp("/mcp");
```

| `SessionMode` | permintaan 2026-07-28 | `initialize` klien |
| --- | --- | --- |
| `Stateless` (bawaan) | Dilayani per permintaan. Tanpa `Mcp-Session-Id`; GET, DELETE, dan `/sse` dinonaktifkan. | Tanpa sesi; setiap permintaan berdiri sendiri. |
| `Stateful` | Ditolak dengan `-32022`, sehingga klien dua jalur beralih ke versi lebih rendah. | Mendapatkan sesi. |
| `StatefulForInitializeClients` | Dilayani per permintaan pada endpoint yang sama. | Mendapatkan sesi. Gunakan ini untuk memigrasikan klien secara bertahap. |

Mode stateless tidak dapat mengirim permintaan dari server ke klien. Sebagai gantinya, gunakan permintaan
multi-round-trip (`input_required`) ; lihat
[pelajaran 18](../../18-multi-round-trip/README.md). Opsi yang hanya
masuk akal untuk sesi, seperti `IdleTimeout`, `MaxIdleSessionCount`, dan
`EventStreamStore`, sudah usang ketika `MCP9006`.

`McpServerOptions.ProtocolVersion` menentukan hal yang diterima server:

- `null`: kelima revisi. `initialize` klien mendapatkan versi yang diminta
  , atau `2025-11-25`. Klien discovery mendapatkan `2026-07-28`.
- `"2026-07-28"`: server menolak `initialize`.
- Nilai yang lebih lama: server menolak metadata per permintaan 2026-07-28.

## Klien: discovery dahulu, lalu fallback

`McpClientOptions.ProtocolVersion` mengendalikan negosiasi:

- **`null` (bawaan).** Klien memilih 2026-07-28 dan melakukan probe dengan
  `server/discover`. Jika probe menghasilkan error atau kehabisan waktu, klien melakukan fallback ke
  `initialize` handshake dan beralih ke versi yang ditawarkan server.
- **`"2026-07-28"`.** Ini adalah versi yang diminta sekaligus versi minimum.
  Klien tidak pernah melakukan fallback; klien melempar `McpException` sebagai gantinya. Setiap
  permintaan menyertakan `io.modelcontextprotocol/protocolVersion` di `_meta`.
- **Versi yang lebih lama, seperti `"2025-11-25"`.** Klien melewatkan probe
  dan menggunakan `initialize`.

Probe menunggu `DiscoverProbeTimeout`, dengan bawaan 5 detik. Proses anak stdio yang baru dimulai, seperti
seperti `dotnet` memuat DLL pada agen build yang sibuk, dapat melewatkan
probe. Klien yang versinya dipatok kemudian melempar "Server tidak mendukung versi
protokol yang diminta '2026-07-28'", sedangkan klien yang tidak dipatok diam-diam beralih ke
`initialize`. Tingkatkan batas waktu untuk peer yang baru dimulai:

```csharp
await using var client = await McpClient.CreateAsync(transport, new()
{
    ProtocolVersion = "2026-07-28",
    DiscoverProbeTimeout = TimeSpan.FromSeconds(30),
});
```

Hal ini terjadi saat memvalidasi 2.4.1. Ketika beberapa rangkaian pengujian berjalan bersamaan,
pengujian klien SDK stdio di pelajaran 17 dan 18 gagal dengan error tersebut. Jalankan
secara terpisah, kedua rangkaian pengujian lulus dua kali.

## API yang tidak digunakan lagi memberikan peringatan saat kompilasi

Roots, sampling, dan logging menggunakan `MCP9005`diagnostik yang sama. Setiap pesan berbunyi
"Fitur *ini* tidak digunakan lagi sejak versi spesifikasi 2026-07-28
dan mungkin dihapus pada versi mendatang. Lihat SEP-2577 untuk informasi lebih lanjut."
Anggota yang terdampak:

- Roots: `McpClientHandlers.RootsHandler` dan `McpServer.RequestRootsAsync`.
- Sampling: `McpClientHandlers.SamplingHandler`, keduanya `McpServer.SampleAsync`
  overload, `McpServer.AsSamplingChatClient`, dan
  `McpServerOptions.MaxSamplingOutputTokens`.
- Logging: `McpServer.AsClientLoggerProvider`.

Perlakukan setiap peringatan sebagai tugas migrasi. Alihkan permintaan dari server ke klien ke
permintaan multi-round-trip, bukan dengan mengabaikan peringatannya. Jika Anda harus
mempertahankan pemanggilan untuk peer lama, abaikan peringatan `MCP9005` hanya di sekitar pemanggilan itu. API usang lainnya yang perlu dicari:
API usang lain yang perlu dicari: `MCP9004` (SSE lama), `MCP9006` (khusus sesi
opsi HTTP), dan `MCP9007` (`AuthorizationRedirectDelegate`; gunakan
`AuthorizationCallbackHandler`). Lihat
[daftar diagnostik](https://github.com/modelcontextprotocol/csharp-sdk/blob/main/docs/list-of-diagnostics.md#obsolete-apis).
Sampel C# dalam repositori ini dibangun tanpa peringatan, jadi tidak ada yang
memanggil API tersebut.

## Tasks adalah paket terpisah

Ekstensi Tasks tersedia sebagai
[`ModelContextProtocol.Extensions.Tasks` 2.4.1](https://www.nuget.org/packages/ModelContextProtocol.Extensions.Tasks/2.4.1).
Paketnya bergantung tepat pada `ModelContextProtocol [2.4.1]`, jadi tingkatkan keduanya
secara bersamaan. Ekstensi ini tidak ditandai sebagai eksperimental.

- Server: `WithTasks(store)` mengiklankan `io.modelcontextprotocol/tasks` dan
  melayani `tasks/get`, `tasks/update`, dan `tasks/cancel`.
- Klien: `CallToolAsTaskAsync`, `GetTaskAsync`, `CancelTaskAsync`, dan
  `CallToolWithPollingAsync`.

Ada dua kekurangan yang perlu Anda atasi sendiri:

- `InMemoryMcpTaskStore` tidak mengikat tugas ke pemanggilnya.
- Handler `tasks/cancel` mengakui permintaan meskipun penyimpanan
  menolaknya. Untuk menolak pembatalan, penyimpanan harus melempar exception.

Sampel [Tasks C# sampel Tasks](../../../05-AdvancedTopics/mcp-tasks/solution/csharp/README.md)
menunjukkan opt-in, polling, pembatalan, dan penyimpanan yang mengikat setiap tugas ke pemanggilnya.

## Jalankan

Gunakan .NET SDK 10.0.404 dan Python 3.13.17. Pengujian Python hanya menggunakan
pustaka standar. Mulai setiap blok dari root repositori.

Inti stateless
([pelajaran 17](../../17-stateless-core/solution/dotnet/README.md)):

```powershell
cd 03-GettingStarted\17-stateless-core\solution\dotnet
dotnet restore
dotnet build --no-restore
python -W error ..\..\test_protocol.py -- dotnet bin\Debug\net10.0\Stateless.dll
python -W error ..\..\test_transcript.py -- dotnet bin\Debug\net10.0\Stateless.dll
```

Multi-round-trip
([pelajaran 18](../../18-multi-round-trip/solution/dotnet/README.md)):

```powershell
cd 03-GettingStarted\18-multi-round-trip\solution\dotnet
dotnet restore
dotnet build --no-restore
python -W error ..\..\test_protocol.py -- dotnet bin\Debug\net10.0\MultiRoundTrip.dll
```

Pengujian smoke Module 03 dan pemeriksaan kontrak SDK: bangun tujuh proyek yang tercantum
dalam [panduan pengujian .NET](../../tests/dotnet/README.md), lalu jalankan:

```powershell
dotnet run --project 03-GettingStarted/tests/dotnet/SmokeTests.csproj
```

Tasks:

```powershell
cd 05-AdvancedTopics\mcp-tasks\solution\csharp
dotnet run -- --self-test
```

Hasil yang diharapkan pada 2.4.1:

- **Build:** `0 Warning(s)` dan `0 Error(s)` untuk setiap proyek.
- **Pengujian protokol pelajaran 17:** `Ran 5 tests` dan `OK`.
- **pengujian transkrip pelajaran 17:** `Ran 1 test` dan `OK`. Pengujian ini memutar ulang seluruh
  sembilan langkah transkrip wire bersama, dari
  `first-request-without-discovery` hingga `missing-envelope`.
- **Pengujian protokol pelajaran 18:** `Ran 5 tests` dan `OK`.
- **Pengujian smoke:** tiga `PASS contract` baris (patokan protokol, output terstruktur nullable
  dan konten beranotasi), lalu
  `PASS Module 03: calculator units and five MCP servers, protocol 2026-07-28.`
- **Tasks:** lima `PASS` pemeriksaan, lalu
  `PASS Tasks self-test: 5 checks, protocol 2026-07-28, ModelContextProtocol.Extensions.Tasks 2.4.1.`

Pemeriksaan ini mencakup discovery, envelope per permintaan dan error versi,
petunjuk cache, handle yang terikat ke pemanggil, permintaan multi-round-trip, dan ekstensi
Tasks. Pemeriksaan ini tidak mencakup `subscriptions/listen` atau otorisasi.

## Jalankan pengujian dengan peer lama

Pengujian mandiri migrasi [C# migrasi](../solution/csharp/README.md) menjalankan peer Python yang dibekukan di
peer Python dalam [`solution/python`](../solution/python/README.md) dengan SDK
2.4.1. Pengujian ini mencatat wire dan membuktikan revisi yang dijalankan. Anda memerlukan Python
3.10 atau yang lebih baru di `PATH`.

```powershell
cd 03-GettingStarted\20-migrate-legacy-peer\solution\csharp
dotnet restore
dotnet build --no-restore
dotnet run --no-build
```

Hasil yang diharapkan: tujuh `PASS` pemeriksaan, lalu
`PASS Migration lab self-test: 7 checks in ...s, protocol 2026-07-28, ModelContextProtocol 2.4.1.`

Pengujian ini mengonfirmasi perilaku klien yang dijelaskan di atas, serta menunjukkan detail yang tidak dibahas di bagian lain kartu
ini:

- **Semua error JSON-RPC pada probe memicu fallback,** termasuk `-32601`,
  `-32602`, `-32000`, dan error izin `-32010`. Melalui stdio, klien yang tidak dipatok mengirim
  setelah `initialize` setelah sebuah `-32010`. Wrapper lab menghentikan
  `ConnectAsync` pembungkus lab menghentikannya `initialize` sebelum mencapai wire.
- **HTTP 401 dan 403 tidak memicu fallback.** Error tersebut diteruskan sebagai
  `HttpRequestException`, dan hanya `server/discover` yang dikirim. HTTP 400 kosong memicu fallback.
  HTTP 400 kosong memicu fallback.
- **Timeout probe mengirim `notifications/cancelled`,** lalu `initialize`.
- **Klien yang dipatok tetap melakukan probe,** lalu melempar `McpException` sebelum
  `initialize`. Setelah `-32010`, pesannya tetap menyatakan bahwa server "tampaknya mengharuskan handshake initialize", jadi periksa trace untuk mengetahui penyebab sebenarnya.
  untuk mengharuskan handshake initialize", jadi periksa trace untuk mengetahui penyebab sebenarnya.
- **Hasil discovery `{}` yang kosong melempar error `JsonException`** alih-alih melakukan fallback
  .
- **Klien tidak memvalidasi `structuredContent` terhadap `outputSchema`.**
  Validasi sendiri.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan layanan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Meskipun kami berupaya untuk mencapai akurasi, harap diketahui bahwa terjemahan otomatis mungkin mengandung kesalahan atau ketidakakuratan. Dokumen asli dalam bahasa aslinya harus dianggap sebagai sumber yang sah. Untuk informasi penting, disarankan menggunakan terjemahan profesional oleh manusia. Kami tidak bertanggung jawab atas kesalahpahaman atau penafsiran yang keliru yang timbul dari penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->