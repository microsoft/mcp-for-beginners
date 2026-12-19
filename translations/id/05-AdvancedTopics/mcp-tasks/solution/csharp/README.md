# Tasks di C# (.NET)

Pelajaran ini ditujukan untuk [spesifikasi MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Varian ini menggunakan paket resmi
[`ModelContextProtocol.Extensions.Tasks`](https://www.nuget.org/packages/ModelContextProtocol.Extensions.Tasks/2.4.1)
alih-alih menulis ekstensi sendiri. Baca
[ikhtisar pelajaran](../../README.md) terlebih dahulu. [Solusi Python](../python/README.md)
adalah lab lengkapnya. Yang ini adalah contoh yang lebih kecil. Contoh ini menunjukkan cara mengaktifkan task, handle
task, polling, pembatalan, dan cara mengikat setiap task ke pemanggil yang
membuatnya.

## Prasyarat

| Alat atau paket | Versi |
| --- | --- |
| .NET SDK | 10.0.404 (target `net10.0`) |
| `ModelContextProtocol` | 2.4.1 |
| `ModelContextProtocol.Extensions.Tasks` | 2.4.1 |
| `Microsoft.Extensions.Hosting` | 10.0.15 |

Tasks adalah ekstensi, sehingga tersedia dalam paketnya sendiri. Paket inti
`ModelContextProtocol` tidak menyertakannya.

## File

| File | Fungsi |
| --- | --- |
| `TasksReport.csproj` | Proyek dan versi paket yang dikunci. |
| `ReportTools.cs` | Tool `generate_report` yang lambat. Tool ini tidak mengetahui tentang task. |
| `OwnedTaskStore.cs` | Wrapper `IMcpTaskStore` yang mengikat setiap task ke pemanggil yang membuatnya. |
| `Program.cs` | Server stdio. `AddReportServer` mendaftarkan tool dan memanggil `WithTasks(store)`. |
| `SelfTest.cs` | Lima pemeriksaan penerimaan terhadap SDK sebenarnya, dijalankan dengan `--self-test`. |

## Jalankan pengujian mandiri

Di direktori ini:

```powershell
dotnet run -- --self-test
```

Kode keluar adalah `0` hanya jika setiap pemeriksaan lolos. Output yang diharapkan adalah sebagai berikut. ID task
berbeda pada setiap eksekusi.

```text
PASS opt-in required: server advertises the extension, but a request without it gets resultType 'complete' inline and no task
PASS task handle and polling: resultType 'task' handle 122b7836…; tasks/get saw Working -> Completed; result matches the inline report
PASS cancel intent: tasks/cancel acknowledged, status reached cancelled, the tool saw its token fire; a completed task stays completed
PASS different caller denied: Bob's tasks/get and tasks/cancel got -32602 'Request failed (remote): Unknown task: '9760939e3786400d922175c6712c0bce'', same as a missing ID; Alice's task still completed
PASS stdio server: a separate server process created, polled and completed a task; an unknown ID gave -32602
PASS Tasks self-test: 5 checks, protocol 2026-07-28, ModelContextProtocol.Extensions.Tasks 2.4.1.
```

Empat pemeriksaan pertama menghubungkan dua pemanggil, Alice dan Bob, melalui stream
dalam memori. Setiap pemanggil mendapat instance server sendiri, tetapi keduanya berbagi satu
penyimpanan task, seperti dua pengguna yang masuk ke satu deployment. Pemeriksaan terakhir menjalankan
program ini sebagai server stdio dalam proses anak.

Setiap klien mengunci `McpClientOptions.ProtocolVersion` ke `2026-07-28`, sehingga
server yang hanya mendukung revisi lama akan menggagalkan eksekusi. Klien tidak
beralih ke versi yang lebih lama.

## Jalankan server

Tanpa `--self-test`, program ini adalah server MCP stdio. Arahkan host MCP
ke server tersebut:

```powershell
dotnet run --project 05-AdvancedTopics/mcp-tasks/solution/csharp
```

Log dikirim ke stderr karena stdout membawa pesan JSON-RPC.

## Cara kerja

Server mengaktifkannya sekali:

```csharp
services.AddMcpServer()
    .WithTools<ReportTools>()
    .WithTasks(store);
```

`WithTasks` mengumumkan ekstensi `io.modelcontextprotocol/tasks` dan
melayani `tasks/get`, `tasks/update`, dan `tasks/cancel`. Secara default, setiap tool
dapat dijalankan sebagai task. Panggilan menjadi task hanya jika permintaan mengaktifkannya:

- `CallToolAsync` tidak mengaktifkannya, sehingga hasil dikembalikan langsung bersama
  `resultType: "complete"`.
- `CallToolAsTaskAsync` menambahkan ekstensi ke permintaan. Server mengembalikan
  sebuah `CreateTaskResult` dengan `resultType: "task"`, ID task, dan interval
  polling, lalu menjalankan tool di latar belakang.
- `GetTaskAsync(taskId)` mengembalikan `working` hingga task mencapai
  `completed`, `failed`, atau `cancelled`. Tunggu `PollIntervalMs` di antara panggilan.
- `CancelTaskAsync(taskId)` hanya menyatakan bahwa Anda ingin task dihentikan. Terus lakukan
  polling untuk melihat status akhir. Task yang sudah selesai mempertahankan
  statusnya.

## Ikat task ke pemanggil

`InMemoryMcpTaskStore` tidak melacak siapa yang membuat task. Tanpa mekanisme tambahan, setiap
klien yang mengetahui ID task dapat membaca atau membatalkan task tersebut. `OwnedTaskStore`
membungkus penyimpanan bersama sekali untuk setiap pemanggil:

- `CreateTaskAsync` mencatat pemanggil sebagai pemilik.
- `GetTaskAsync` mengembalikan `null` untuk task milik pemanggil lain. SDK kemudian
  merespons dengan `-32602 Unknown task`, error yang sama seperti untuk ID yang tidak ada, sehingga
  tidak seorang pun dapat menyelidiki ID task pemanggil lain.
- `SetCancelledAsync` dan `ResolveInputRequestsAsync` melempar error yang sama
  untuk task milik pemanggil lain.

Penolakan pembatalan harus **melempar error**. Dalam SDK 2.4.1, handler `tasks/cancel` mengabaikan
nilai `bool` yang dikembalikan oleh `SetCancelledAsync` . Handler kemudian membatalkan
pekerjaan yang sedang berjalan jika pekerjaan tersebut berada pada instance server yang sama, dan selalu
memberikan pengakuan. Pemeriksaan `different caller denied` gagal jika penyimpanan mengabaikan
pemanggil atau mengembalikan `false` alih-alih melempar error.

## Keterbatasan

- **Penyimpanan dalam memori.** Task tidak bertahan setelah server dimulai ulang.
  [Solusi Python](../python/README.md) menunjukkan penyimpanan SQLite persisten yang
  melanjutkan task dari proses baru.
- **Identitas pemanggil adalah string tetap.** stdio memiliki satu pengguna lokal, sehingga
  server menggunakan `local:stdio`. Melalui HTTP, dapatkan identitas pemanggil dari principal
  yang terautentikasi. Pengikatan HTTP tersebut **BELUM DIVERIFIKASI**: contoh ini
  tidak mengimplementasikan maupun mengujinya.
- **Tingkatkan kedua paket secara bersamaan.** `ModelContextProtocol.Extensions.Tasks`
  2.4.1 bergantung tepat pada `ModelContextProtocol` 2.4.1 (`[2.4.1]`), jadi kunci
  keduanya ke versi yang sama. Baca
  [catatan rilis](https://github.com/modelcontextprotocol/csharp-sdk/releases/tag/v2.4.1)
  sebelum meningkatkan versi.
- **Tingkatkan versi klien terlebih dahulu.** Mulai dari 2.4.1, hasil Tasks selalu menyertakan
  `ttlMs`, dan masa berlaku tanpa batas dikirim sebagai `"ttlMs": null`. Klien Tasks
  versi 2.4.0 tidak dapat membaca `null`
  ([#2067](https://github.com/modelcontextprotocol/csharp-sdk/pull/2067)).
  Server ini menetapkan `DefaultTimeToLive` ke 15 menit, sehingga mengirimkan angka.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan layanan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Meskipun kami berupaya untuk mencapai akurasi, harap diketahui bahwa terjemahan otomatis mungkin mengandung kesalahan atau ketidakakuratan. Dokumen asli dalam bahasa aslinya harus dianggap sebagai sumber yang sah. Untuk informasi penting, disarankan menggunakan terjemahan profesional oleh manusia. Kami tidak bertanggung jawab atas kesalahpahaman atau penafsiran yang keliru yang timbul dari penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->