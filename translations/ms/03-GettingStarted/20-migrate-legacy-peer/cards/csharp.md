# C# kad migrasi

> Pelajaran ini menyasarkan [spesifikasi MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Gunakan kad ini untuk menaik taraf rakan setara C# MCP daripada semakan 2025-11-25 kepada
2026-07-28 dengan C rasmi# SDK 2.4.1. Kad ini merangkumi tampalan daripada 2.4.0 kepada 2.4.1
HTTP tanpa keadaan, klien yang mengutamakan penemuan, API yang telah ditamatkan dan lokasi sambungan
Tasks.

## Pilih pustaka

- **SDK rasmi.** Gunakan C# SDK 2.4.1 pada .NET SDK 10.0.404 (runtime 10.0.15),
  menyasarkan `net10.0`. C# berada pada Tahap 1 dalam
  [senarai SDK](https://modelcontextprotocol.io/docs/sdk).
  - `ModelContextProtocol` 2.4.1: pengehosan, suntikan kebergantungan dan stdio.
  - `ModelContextProtocol.AspNetCore` 2.4.1: pelayan HTTP boleh strim
    (`WithHttpTransport` dan `MapMcp`).
  - `ModelContextProtocol.Core` 2.4.1 disertakan dalam kedua-dua pakej.
- **Satu pakej, kedua-dua semakan.** Tidak seperti Java, tiada pakej "moden"
  yang berasingan. Anda memilih semakan dengan `ProtocolVersion` pada pelayan dan
  pilihan klien.

## Daripada 2.4.0 kepada 2.4.1

[Versi 2.4.1](https://github.com/modelcontextprotocol/csharp-sdk/releases/tag/v2.4.1)
dikeluarkan pada 2026-12-04. Ini ialah tampalan pensirian, bukan perubahan protokol. Paparan
[perbandingan](https://github.com/modelcontextprotocol/csharp-sdk/compare/v2.4.0...v2.4.1)
tidak menyentuh kod penemuan atau rundingan klien. Tiga perubahan itu:

- **Kandungan beranotasi
  ([#2039](https://github.com/modelcontextprotocol/csharp-sdk/pull/2039)).**
  Dalam 2.4.0, kandungan dengan `annotations` dan pautan sumber dengan `icons`
  gagal disirikan. Klien menerima `-32603` "Ralat berlaku." 2.4.1
  membaikinya.
- **Sifat null
  ([#2067](https://github.com/modelcontextprotocol/csharp-sdk/pull/2067)).**
  Pilihan pensiri lalai kini menulis `null` sifat yang ditakrifkan pengguna,
  dalam `structuredContent` dan dalam argumen alat yang dihantar oleh klien. Jenis
  protokol masih menggugurkan ahli null. Pelayan Tasks kini sentiasa menulis `ttlMs`
  (`null` bermaksud tanpa had), dan klien Tasks 2.4.0 tidak dapat membaca
  `"ttlMs": null`. Naik taraf klien Tasks dahulu, atau berikan nilai terhingga kepada stor
  `DefaultTimeToLive`.
- **Media pensampelan
  ([#2034](https://github.com/modelcontextprotocol/csharp-sdk/pull/2034)).**
  Data imej dan audio pensampelan tidak lagi dikodkan base64 dua kali.

Tiada perubahan ini menjejaskan panggilan yang dibuat oleh sampel dalam pelajaran ini. Setiap sampel C# sampel
dibina dengan `0 Warning(s)` dan `0 Error(s)` serta lulus suite ujiannya pada kedua-dua
versi. Semakan kontrak dalam
[`SdkContractSmoke.cs`](../../../../../03-GettingStarted/tests/dotnet/SdkContractSmoke.cs) membuktikan kedua-dua
pembaikan itu. Pada 2.4.0, semakan tersebut gagal atas sebab yang betul:

```text
FAIL contract nullable structured output: ...$.note: required property missing in {"id":"a1"}
FAIL contract annotated content: McpProtocolException: Request failed (remote): An error occurred.
```

## Pelayan: HTTP tanpa keadaan ialah lalai

`HttpServerTransportOptions.SessionMode` secara lalai kepada
`HttpServerSessionMode.Stateless` setakat 2026-07-28 (SEP-2567). `Stateless` ialah
sifat kemudahan di atas `SessionMode`: `Stateless = true` memilih
`HttpServerSessionMode.Stateless`. Sampel pelajaran menetapkannya secara jelas supaya
tujuannya jelas:

```csharp
builder.Services.AddMcpServer(o => o.ProtocolVersion = "2026-07-28")
    .WithHttpTransport(o => o.Stateless = true)
    .WithTools<BasketTools>();
// ...
app.MapMcp("/mcp");
```

| `SessionMode` | permintaan 2026-07-28 | `initialize` klien |
| --- | --- | --- |
| `Stateless` (lalai) | Disediakan bagi setiap permintaan. Tiada `Mcp-Session-Id`; GET, DELETE dan `/sse` dimatikan. | Tiada sesi; setiap permintaan berdiri sendiri. |
| `Stateful` | Ditolak dengan `-32022`, jadi klien dua laluan akan berundur kepada laluan alternatif. | Dapatkan sesi. |
| `StatefulForInitializeClients` | Disediakan bagi setiap permintaan pada titik akhir yang sama. | Dapatkan sesi. Gunakan ini untuk memindahkan klien secara beransur-ansur. |

Mod tanpa keadaan tidak boleh menghantar permintaan pelayan-ke-klien. Sebaliknya, gunakan permintaan
berbilang pusingan (`input_required`) ; lihat
[pelajaran 18](../../18-multi-round-trip/README.md). Pilihan yang hanya
sesuai untuk sesi, seperti `IdleTimeout`, `MaxIdleSessionCount`dan
`EventStreamStore`, sudah lapuk di bawah `MCP9006`.

`McpServerOptions.ProtocolVersion` menentukan perkara yang diterima oleh pelayan:

- `null`: kesemua lima semakan. `initialize` klien memperoleh versi yang diminta
  atau `2025-11-25`. Klien penemuan memperoleh `2026-07-28`.
- `"2026-07-28"`: pelayan menolak `initialize`.
- Nilai yang lebih awal: pelayan menolak metadata 2026-07-28 bagi setiap permintaan.

## Klien: utamakan penemuan, kemudian gunakan sandaran

`McpClientOptions.ProtocolVersion` mengawal rundingan:

- **`null` (lalai).** Klien mengutamakan 2026-07-28 dan menguji dengan
  `server/discover`. Jika ujian itu menghasilkan ralat atau tamat masa, klien berundur kepada
  `initialize` jabat tangan dan menurunkan versi kepada versi yang ditawarkan oleh pelayan.
- **`"2026-07-28"`.** Ini ialah versi yang diminta dan juga versi minimum.
  Klien tidak pernah berundur kepada versi lain; sebaliknya, klien melontarkan `McpException` . Setiap
  permintaan membawa `io.modelcontextprotocol/protocolVersion` dalam `_meta`.
- **Versi lebih awal, seperti `"2025-11-25"`.** Klien melangkau ujian
  dan menggunakan `initialize`.

Ujian menunggu selama `DiscoverProbeTimeout`, 5 saat secara lalai. Proses anak
stdio yang bermula sejuk, seperti `dotnet` memuatkan DLL pada ejen binaan yang sibuk, mungkin terlepas
ujian itu. Klien yang dipinkan kemudian melontarkan "Pelayan tidak menyokong
versi protokol yang diminta '2026-07-28'", manakala klien yang tidak dipinkan berundur secara senyap kepada
`initialize`. Tingkatkan tamat masa untuk rakan setara yang bermula sejuk:

```csharp
await using var client = await McpClient.CreateAsync(transport, new()
{
    ProtocolVersion = "2026-07-28",
    DiscoverProbeTimeout = TimeSpan.FromSeconds(30),
});
```

Perkara ini berlaku semasa mengesahkan 2.4.1. Apabila beberapa suite berjalan serentak,
ujian klien SDK stdio dalam pelajaran 17 dan 18 gagal dengan ralat itu. Jalankan
secara berasingan, kedua-dua suite lulus dua kali.

## API yang ditamatkan mengeluarkan amaran semasa kompilasi

Roots, sampling dan logging berkongsi `MCP9005`diagnostik. Setiap mesej berbunyi
"Ciri *ini* telah ditamatkan sejak versi spesifikasi 2026-07-28
dan mungkin dialih keluar dalam versi akan datang. Lihat SEP-2577 untuk mendapatkan maklumat lanjut."
Ahli yang terjejas:

- Roots: `McpClientHandlers.RootsHandler` dan `McpServer.RequestRootsAsync`.
- Sampling: `McpClientHandlers.SamplingHandler`, kedua-dua `McpServer.SampleAsync`
  lebihan beban, `McpServer.AsSamplingChatClient`dan
  `McpServerOptions.MaxSamplingOutputTokens`.
- Logging: `McpServer.AsClientLoggerProvider`.

Anggap setiap amaran sebagai tugas migrasi. Alihkan permintaan pelayan-ke-klien kepada
permintaan berbilang pusingan dan bukannya menyekat amaran. Jika anda perlu
mengekalkan panggilan untuk rakan setara yang lebih lama, sekat `MCP9005` di sekitar panggilan itu sahaja. API
lapuk lain yang perlu dicari: `MCP9004` (SSE legasi), `MCP9006` (HTTP khusus sesi
pilihan), dan `MCP9007` (`AuthorizationRedirectDelegate`; gunakan
`AuthorizationCallbackHandler`). Lihat
[senarai diagnostik](https://github.com/modelcontextprotocol/csharp-sdk/blob/main/docs/list-of-diagnostics.md#obsolete-apis).
Sampel C# dalam repositori ini dibina tanpa amaran, jadi tiada satu pun daripadanya
memanggil API ini.

## Tasks ialah pakej yang berasingan

Sambungan Tasks dikeluarkan sebagai
[`ModelContextProtocol.Extensions.Tasks` 2.4.1](https://www.nuget.org/packages/ModelContextProtocol.Extensions.Tasks/2.4.1).
Kebergantungan pakejnya tepat pada `ModelContextProtocol [2.4.1]`, jadi naik taraf kedua-duanya
serentak. Sambungan ini tidak ditandakan sebagai percubaan.

- Pelayan: `WithTasks(store)` mengiklankan `io.modelcontextprotocol/tasks` dan
  menyediakan `tasks/get`, `tasks/update`, dan `tasks/cancel`.
- Klien: `CallToolAsTaskAsync`, `GetTaskAsync`, `CancelTaskAsync`, dan
  `CallToolWithPollingAsync`.

Dua jurang yang perlu anda atasi sendiri:

- `InMemoryMcpTaskStore` tidak mengikat tugas kepada pemanggilnya.
- Pengendali `tasks/cancel` mengakui permintaan itu walaupun stor
  menolaknya. Untuk menolak pembatalan, stor mesti melontarkan pengecualian.

Sampel [C# Tasks](../../../05-AdvancedTopics/mcp-tasks/solution/csharp/README.md)
menunjukkan pilihan ikut serta, pengundian, pembatalan dan stor yang mengikat setiap tugas kepada pemanggilnya.

## Jalankannya

Gunakan .NET SDK 10.0.404 dan Python 3.13.17. Ujian Python hanya menggunakan
pustaka standard. Setiap blok bermula dari akar repositori.

Teras tanpa keadaan
([pelajaran 17](../../17-stateless-core/solution/dotnet/README.md)):

```powershell
cd 03-GettingStarted\17-stateless-core\solution\dotnet
dotnet restore
dotnet build --no-restore
python -W error ..\..\test_protocol.py -- dotnet bin\Debug\net10.0\Stateless.dll
python -W error ..\..\test_transcript.py -- dotnet bin\Debug\net10.0\Stateless.dll
```

Berbilang pusingan
([pelajaran 18](../../18-multi-round-trip/solution/dotnet/README.md)):

```powershell
cd 03-GettingStarted\18-multi-round-trip\solution\dotnet
dotnet restore
dotnet build --no-restore
python -W error ..\..\test_protocol.py -- dotnet bin\Debug\net10.0\MultiRoundTrip.dll
```

Ujian asap Modul 03 dan semakan kontrak SDK: bina tujuh projek yang disenaraikan
dalam [panduan ujian .NET](../../tests/dotnet/README.md), kemudian jalankan:

```powershell
dotnet run --project 03-GettingStarted/tests/dotnet/SmokeTests.csproj
```

Tasks:

```powershell
cd 05-AdvancedTopics\mcp-tasks\solution\csharp
dotnet run -- --self-test
```

Jangkakan hasil berikut pada 2.4.1:

- **Dibina:** `0 Warning(s)` dan `0 Error(s)` bagi setiap projek.
- **Ujian protokol Pelajaran 17:** `Ran 5 tests` dan `OK`.
- **ujian transkrip Pelajaran 17:** `Ran 1 test` dan `OK`. Ujian ini memainkan semula kesemua
  sembilan langkah transkrip wayar yang dikongsi, daripada
  `first-request-without-discovery` hingga `missing-envelope`.
- **Ujian protokol Pelajaran 18:** `Ran 5 tests` dan `OK`.
- **Ujian asap:** tiga `PASS contract` baris (pin protokol, output berstruktur nullable
  dan kandungan beranotasi), kemudian
  `PASS Module 03: calculator units and five MCP servers, protocol 2026-07-28.`
- **Tasks:** lima `PASS` semakan, kemudian
  `PASS Tasks self-test: 5 checks, protocol 2026-07-28, ModelContextProtocol.Extensions.Tasks 2.4.1.`

Semakan ini meliputi penemuan, sampul bagi setiap permintaan dan ralat versi,
petunjuk cache, pemegang terikat pemanggil, permintaan berbilang pusingan dan sambungan Tasks
. Semakan ini tidak meliputi `subscriptions/listen` atau kebenaran.

## Jalankan ujian dengan rakan setara lama

Ujian kendiri migrasi [C# migrasi](../solution/csharp/README.md) menjalankan rakan setara Python yang dibekukan dalam
Python dalam [`solution/python`](../solution/python/README.md) dengan SDK
2.4.1. Ujian ini merekodkan wayar dan membuktikan semakan yang dijalankan. Anda memerlukan Python
3.10 atau lebih baharu pada `PATH`.

```powershell
cd 03-GettingStarted\20-migrate-legacy-peer\solution\csharp
dotnet restore
dotnet build --no-restore
dotnet run --no-build
```

Jangkakan tujuh `PASS` semakan, kemudian
`PASS Migration lab self-test: 7 checks in ...s, protocol 2026-07-28, ModelContextProtocol 2.4.1.`

Larian ini mengesahkan tingkah laku klien yang diterangkan di atas dan menunjukkan butiran yang tidak diliputi oleh
kad ini:

- **Setiap ralat JSON-RPC semasa ujian menyebabkan klien berundur kepada versi lain,** termasuk `-32601`,
  `-32602`, `-32000`, dan ralat kebenaran `-32010`. Melalui stdio, klien yang tidak dipinkan menghantar
  selepas `initialize` a `-32010`. Pembalut makmal
  `ConnectAsync` menghentikan tindakan itu `initialize` sebelum ia sampai ke wayar.
- **HTTP 401 dan 403 tidak menyebabkan klien berundur kepada versi lain.** Ralat tersebut dipaparkan sebagai
  `HttpRequestException`, dan hanya `server/discover` dihantar. HTTP 400 yang kosong menyebabkan klien berundur kepada versi lain.
  HTTP 400 yang kosong menyebabkan klien berundur kepada versi lain.
- **Tamat masa ujian menghantar `notifications/cancelled`,** kemudian `initialize`.
- **Klien yang dipinkan masih menjalankan ujian,** kemudian melontarkan `McpException` sebelum
  `initialize`. Selepas `-32010`, mesej masih menyatakan bahawa pelayan "nampaknya
  memerlukan jabat tangan initialize", jadi semak jejak untuk mengetahui punca sebenar.
- **Hasil penemuan `{}` yang kosong melontarkan ralat `JsonException`** dan bukannya berundur
  kepada versi lain.
- **Klien tidak mengesahkan `structuredContent` terhadap `outputSchema`.**
  Sahkan sendiri.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan perkhidmatan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Walaupun kami berusaha untuk ketepatan, sila ambil maklum bahawa terjemahan automatik mungkin mengandungi kesilapan atau ketidaktepatan. Dokumen asal dalam bahasa asalnya harus dianggap sebagai sumber yang sahih. Untuk maklumat penting, terjemahan oleh manusia profesional adalah disyorkan. Kami tidak bertanggungjawab terhadap sebarang salah faham atau salah tafsir yang timbul daripada penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->