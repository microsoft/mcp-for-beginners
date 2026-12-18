# Tugas dalam C# (.NET)

Pelajaran ini menyasarkan [Spesifikasi MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Varian ini menggunakan
[`ModelContextProtocol.Extensions.Tasks`](https://www.nuget.org/packages/ModelContextProtocol.Extensions.Tasks/2.4.1)
pakej rasmi dan bukannya menulis sambungan itu secara manual. Baca
[gambaran keseluruhan pelajaran](../../README.md) dahulu. Penyelesaian [Python](../python/README.md)
ialah makmal penuh. Contoh ini lebih kecil. Contoh ini menunjukkan pilihan untuk ikut serta,
pemegang tugas, pengundian status, pembatalan dan cara mengikat setiap tugas kepada pemanggil yang
menciptanya.

## Prasyarat

| Alat atau pakej | Versi |
| --- | --- |
| SDK .NET | 10.0.404 (sasaran `net10.0`) |
| `ModelContextProtocol` | 2.4.1 |
| `ModelContextProtocol.Extensions.Tasks` | 2.4.1 |
| `Microsoft.Extensions.Hosting` | 10.0.15 |

Tasks ialah sambungan, jadi ia disertakan dalam pakejnya sendiri. Pakej teras
`ModelContextProtocol` tidak menyertakannya.

## Fail

| Fail | Fungsinya |
| --- | --- |
| `TasksReport.csproj` | Projek dan pin pakejnya. |
| `ReportTools.cs` | Alat `generate_report` yang lambat. Alat ini tidak mengetahui tentang tugas. |
| `OwnedTaskStore.cs` | Pembalut `IMcpTaskStore` yang mengikat setiap tugas kepada pemanggil yang menciptanya. |
| `Program.cs` | Pelayan stdio. `AddReportServer` mendaftarkan alat dan memanggil `WithTasks(store)`. |
| `SelfTest.cs` | Lima pemeriksaan penerimaan menggunakan SDK sebenar, dijalankan dengan `--self-test`. |

## Jalankan ujian kendiri

Dalam direktori ini:

```powershell
dotnet run -- --self-test
```

Kod keluar ialah `0` hanya apabila semua pemeriksaan lulus. Jangkakan output ini. ID tugas
berbeza bagi setiap pelaksanaan.

```text
PASS opt-in required: server advertises the extension, but a request without it gets resultType 'complete' inline and no task
PASS task handle and polling: resultType 'task' handle 122b7836…; tasks/get saw Working -> Completed; result matches the inline report
PASS cancel intent: tasks/cancel acknowledged, status reached cancelled, the tool saw its token fire; a completed task stays completed
PASS different caller denied: Bob's tasks/get and tasks/cancel got -32602 'Request failed (remote): Unknown task: '9760939e3786400d922175c6712c0bce'', same as a missing ID; Alice's task still completed
PASS stdio server: a separate server process created, polled and completed a task; an unknown ID gave -32602
PASS Tasks self-test: 5 checks, protocol 2026-07-28, ModelContextProtocol.Extensions.Tasks 2.4.1.
```

Empat pemeriksaan pertama menyambungkan dua pemanggil, Alice dan Bob, melalui strim
dalam memori. Setiap pemanggil mendapat tika pelayannya sendiri, tetapi kedua-duanya berkongsi satu stor tugas,
seperti dua pengguna yang telah log masuk ke satu pelaksanaan. Pemeriksaan terakhir memulakan program ini sebagai
pelayan stdio dalam proses anak.

Setiap klien menetapkan `McpClientOptions.ProtocolVersion` kepada `2026-07-28`, jadi
pelayan yang hanya menyokong semakan lebih lama akan menyebabkan pelaksanaan gagal. Pelayan itu tidak akan kembali
kepada versi yang lebih lama.

## Jalankan pelayan

Tanpa `--self-test`, program ini ialah pelayan MCP stdio. Halakan hos MCP
kepadanya:

```powershell
dotnet run --project 05-AdvancedTopics/mcp-tasks/solution/csharp
```

Log ditulis ke stderr kerana stdout membawa mesej JSON-RPC.

## Cara ia berfungsi

Pelayan memilih untuk ikut serta sekali:

```csharp
services.AddMcpServer()
    .WithTools<ReportTools>()
    .WithTasks(store);
```

`WithTasks` mengiklankan sambungan `io.modelcontextprotocol/tasks` dan
menyediakan `tasks/get`, `tasks/update`, serta `tasks/cancel`. Secara lalai, setiap alat
boleh dijalankan sebagai tugas. Panggilan hanya menjadi tugas apabila permintaan memilih untuk ikut serta:

- `CallToolAsync` tidak memilih untuk ikut serta, jadi hasilnya dipulangkan sebaris bersama
  `resultType: "complete"`.
- `CallToolAsTaskAsync` menambahkan sambungan itu pada permintaan. Pelayan memulangkan
  status `CreateTaskResult` bersama `resultType: "task"`, ID tugas dan sela pengundian, kemudian menjalankan alat itu di latar belakang.
  kemudian menjalankan alat itu di latar belakang.
- `GetTaskAsync(taskId)` memulangkan `working` sehingga tugas mencapai
  `completed`, `failed`, atau `cancelled`. Tunggu `PollIntervalMs` antara panggilan.
- `CancelTaskAsync(taskId)` hanya menyatakan bahawa anda mahu tugas itu dihentikan. Teruskan
  mengundi status untuk melihat status akhir. Tugas yang sudah selesai mengekalkan statusnya.
  statusnya.

## Ikat tugas kepada pemanggil

`InMemoryMcpTaskStore` tidak menjejak siapa yang mencipta sesuatu tugas. Jika digunakan sendirian, mana-mana
klien yang mengetahui ID tugas boleh membaca atau membatalkan tugas itu. `OwnedTaskStore`
membalut stor kongsi sekali bagi setiap pemanggil:

- `CreateTaskAsync` merekodkan pemanggil sebagai pemilik.
- `GetTaskAsync` memulangkan `null` untuk tugas pemanggil lain. SDK kemudian
  memberikan jawapan `-32602 Unknown task`, iaitu ralat yang sama seperti untuk ID yang tiada, supaya
  tiada sesiapa dapat menyiasat ID tugas pemanggil lain.
- `SetCancelledAsync` dan `ResolveInputRequestsAsync` mengeluarkan ralat yang sama
  untuk tugas pemanggil lain.

Penolakan pembatalan mesti **mengeluarkan ralat**. Dalam SDK 2.4.1, pengendali `tasks/cancel` mengabaikan
yang `bool` dipulangkan. Pengendali itu kemudian membatalkan `SetCancelledAsync` kerja yang sedang berjalan jika kerja itu berada pada tika pelayan yang sama, dan sentiasa
memberikan pengakuan. Pemeriksaan
memberikan pengakuan. Pemeriksaan `different caller denied` gagal jika stor mengabaikan
pemanggil atau memulangkan `false` dan bukannya mengeluarkan ralat.

## Had

- **Stor dalam memori.** Tugas tidak kekal selepas dimulakan semula. Penyelesaian
  [Python](../python/README.md) menunjukkan stor SQLite kekal yang
  menyambung semula tugas daripada proses baharu.
- **Identiti pemanggil ialah rentetan tetap.** stdio mempunyai seorang pengguna setempat, jadi
  pelayan menggunakan `local:stdio`. Melalui HTTP, dapatkan pemanggil daripada prinsipal
  yang disahkan. Pengikatan HTTP itu **BELUM DISAHKAN**: sampel ini
  tidak melaksanakan mahupun mengujinya.
- **Naik taraf kedua-dua pakej serentak.** `ModelContextProtocol.Extensions.Tasks`
  2.4.1 bergantung tepat pada `ModelContextProtocol` 2.4.1 (`[2.4.1]`), jadi tetapkan pin
  kedua-duanya kepada versi yang sama. Baca
  [nota keluaran](https://github.com/modelcontextprotocol/csharp-sdk/releases/tag/v2.4.1)
  sebelum menaik taraf.
- **Naik taraf klien dahulu.** Mulai 2.4.1, hasil Tasks sentiasa menyertakan
  `ttlMs`, dan jangka hayat tanpa had dihantar sebagai `"ttlMs": null`. Klien Tasks
  pada versi 2.4.0 tidak dapat membaca nilai itu `null`
  ([#2067](https://github.com/modelcontextprotocol/csharp-sdk/pull/2067)).
  Pelayan ini menetapkan `DefaultTimeToLive` kepada 15 minit, jadi ia menghantar nombor.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan perkhidmatan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Walaupun kami berusaha untuk ketepatan, sila ambil maklum bahawa terjemahan automatik mungkin mengandungi kesilapan atau ketidaktepatan. Dokumen asal dalam bahasa asalnya harus dianggap sebagai sumber yang sahih. Untuk maklumat penting, terjemahan oleh manusia profesional adalah disyorkan. Kami tidak bertanggungjawab terhadap sebarang salah faham atau salah tafsir yang timbul daripada penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->