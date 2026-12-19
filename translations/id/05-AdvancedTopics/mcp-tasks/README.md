# Ekstensi Tasks: kembalikan task, bukan promise

Pelajaran ini menargetkan [Spesifikasi MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Beberapa pemanggilan tool memerlukan waktu lebih lama daripada yang sebaiknya ditunggu klien. Dengan ekstensi Tasks
server dapat menjawab dengan `tools/call` handle task, bukan
hasil. Klien menyimpan handle tersebut, memutus koneksi, lalu bertanya lagi nanti.
Klien juga dapat bertanya setelah dimulai ulang.

Anggap task seperti tiket penitipan barang. Anda menyerahkan mantel dan menerima
tiket, alih-alih menunggu di loket. Anda bisa pergi, kembali hanya dengan membawa
tiket, lalu bertanya apakah mantel Anda sudah siap. Namun, tiket itu tidak membuktikan bahwa
mantel tersebut milik Anda, jadi petugas tetap memeriksa identitas Anda.

> [!IMPORTANT]
> Tasks adalah sebuah **ekstensi**, resmi MCP, bukan bagian dari protokol inti. Halaman
> [ikhtisar ekstensi](https://modelcontextprotocol.io/extensions/overview)
> mencantumkannya sebagai **Beta**, dalam perjalanan menuju Core (diperiksa pada 2026-12-04; halaman tersebut
> tidak mencantumkan tanggal untuk tahap itu). Klien dan server hanya menggunakannya setelah
> menegosiasikannya. Python SDK 2.3.0 tidak memiliki implementasi Tasks bawaan.
> Jenis task yang dimilikinya hanya jenis eksperimental lama dari 2025-11-25. Lab ini
> mengimplementasikan sendiri kontrak wire ekstensi tersebut, menggunakan hook ekstensi SDK:
> dan `Extension` serta `MethodBinding` di sisi server, dan `ClientExtension`
> serta `ResultClaim` di sisi klien.

## Tujuan pembelajaran

- Ikut serta dalam `io.modelcontextprotocol/tasks` untuk setiap permintaan, dan tunjukkan bahwa
  server tidak pernah menggunakan Tasks untuk klien yang tidak ikut serta.
- Tangani kedua bentuk hasil dari satu tool: hasil `CallToolResult` langsung
  dan `CreateTaskResult` hasil berupa task dengan `resultType: "task"`.
- Simpan handle task, mulai ulang klien dan server, lalu polling handle yang sama hingga selesai menggunakan
  Hormati saran server mengenai `tasks/get`.
- , dan gunakan jeda bertambah sebagai fallback `pollIntervalMs`dengan jitter jika server tidak memberikan saran.
  Jawab permintaan masukan task di tengah proses menggunakan
- Baca hasil dan error terminal, serta perlakukan `tasks/update`.
- sebagai permintaan `tasks/cancel` bukan jaminan.
  Tolak handle task untuk pemanggil lain.
- Terapkan aturan umum negosiasi ekstensi dari SEP-2133 pada ekstensi apa pun,
- bukan hanya Tasks.
  Prasyarat

## Selesaikan

permintaan tanpa status [permintaan beberapa kali bolak-balik](../../03-GettingStarted/17-stateless-core/README.md),
[dan](../../03-GettingStarted/18-multi-round-trip/README.md),
fitur protokol lanjutan [. Pelajaran tentang](../mcp-protocol-features/README.md)permintaan beberapa kali bolak-balik menjelaskan
dan `inputRequests` , yang digunakan kembali oleh `inputResponses`Tasks.
Bahasa

| Runtime | SDK yang dipatok versinya | Petunjuk | Python |
| --- | --- | --- | --- |
| Python 3.13.17 | Solusi Python | `mcp==2.3.0` | [Solusi Python](solution/python/README.md) |

Tidak diperlukan sumber daya cloud atau kredensial model. Demo ini menggunakan transport
stdio. Pengujian juga menjalankan server melalui Streamable HTTP, di
memori, dengan dua pemanggil demo. Sediakan waktu sekitar 60 hingga 75 menit.

## Ketahui kapan harus menggunakan task

Beberapa fitur MCP menangani situasi "ini membutuhkan waktu." Masing-masing menjawab
pertanyaan yang berbeda.

| Mekanisme | Pertanyaan yang dijawab | Lama berlangsungnya |
| --- | --- | --- |
| Notifikasi progres | "Bagaimana perkembangan permintaan ini?" | Hanya selama aliran respons permintaan masih terbuka. Lihat [fitur protokol lanjutan](../mcp-protocol-features/README.md#progress-and-cancellation). |
| Langganan | "Beri tahu saya saat katalog berubah." | Hanya selama sebuah `subscriptions/listen` aliran masih terbuka. Lihat [langganan](../../03-GettingStarted/19-subscriptions/README.md). |
| Tasks | "Nanti saya akan bertanya lagi." | Server menyimpan status task, sehingga statusnya bertahan setelah koneksi terputus, sampai TTL-nya berakhir. |
| Kunci idempotensi atau kunci operasi | "Apakah ini sudah dilakukan?" | Selama aplikasi Anda menyimpannya. Ini adalah pilihan desain aplikasi, bukan fitur MCP. |

Kunci idempotensi mencegah pemanggilan ulang mengulangi efek samping. ID
pekerjaan yang dikembalikan tool sebagai teks hanyalah konten dalam hasil biasa. Dalam kedua
kasus tersebut, klien MCP generik tidak dapat melakukan polling untuk mengetahui hasilnya, dan server tidak pernah
mengembalikan `resultType: "task"`. Dengan Tasks, protokol itu sendiri mendefinisikan
handle, metode polling, pertukaran masukan, dan status terminal, sehingga
klien mana pun yang mendukung ekstensi ini dapat mengikuti task tersebut.

## Negosiasikan ekstensi

Aturan ekstensi sama, apa pun ekstensi yang digunakan. Halaman
[pembuatan versi](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#extension-negotiation)
menyatakan:

- Pengenal ekstensi **WAJIB** mengikuti `_meta` aturan penamaan kunci, dengan
  prefiks wajib. Pengenal seperti `tasks` saja tidak valid.
- Jika satu pihak mendukung ekstensi dan pihak lainnya tidak, pihak yang mendukung
  ekstensi **WAJIB** kembali ke perilaku protokol inti atau menolak
  permintaan dengan error yang sesuai.
- Ekstensi **SEBAIKNYA** mendokumentasikan perilaku fallback yang diharapkan.

[SEP-2133](https://modelcontextprotocol.io/seps/2133-extensions) menambahkan bahwa
prefiks vendor **SEBAIKNYA** berupa nama domain terbalik, seperti
`io.modelcontextprotocol` atau `com.example`. Ekstensi resmi menggunakan prefiks
`io.modelcontextprotocol` .

Pada 2026-07-28 tidak ada jabat tangan, jadi negosiasi dilakukan pada setiap permintaan.
Klien menyatakan ekstensi dalam `_meta`:

```json
"_meta": {
  "io.modelcontextprotocol/protocolVersion": "2026-07-28",
  "io.modelcontextprotocol/clientCapabilities": {
    "extensions": { "io.modelcontextprotocol/tasks": {} }
  }
}
```

Server mengiklankan pengenal yang sama di bawah `capabilities.extensions` dalam
hasilnya `server/discover` . Nilai `{}` berarti "didukung, tanpa pengaturan."

Lab ini mendokumentasikan fallback-nya sebagai berikut:

| Klien tidak menyatakan Tasks dan memanggil... | Server... | Alasan |
| --- | --- | --- |
| `generate_report` | Menjalankan laporan secara sinkron dan mengembalikan hasil lengkap biasa. | Kembali ke perilaku inti dapat dilakukan, sehingga server beradaptasi dengan baik. |
| `generate_report` dengan `require_approval: true` | Mengembalikan error `-32021` dengan `data.requiredCapabilities.extensions`. | Persetujuan di tengah proses memerlukan task, jadi server harus menolak permintaan tersebut. |
| `tasks/get`, `tasks/update`, atau `tasks/cancel` | Mengembalikan error `-32021`. | Spesifikasi Tasks mewajibkan hal ini untuk klien yang tidak menyatakan ekstensi tersebut. |

SDK juga menerapkan aturan prefiks. Mendefinisikan `Extension` subkelas
dengan pengenal tanpa prefiks akan memunculkan `TypeError` segera setelah Python membaca
kelas tersebut.

## Cara kerja task

```mermaid
sequenceDiagram
    autonumber
    participant C1 as Client, first run
    participant S as Server
    participant DB as SQLite task store
    participant C2 as Client, after restart

    C1->>S: tools/call generate_report, _meta declares io.modelcontextprotocol/tasks
    S->>DB: Insert the task and its owner, then commit
    S-->>C1: resultType task, taskId, status working, pollIntervalMs 250
    C1->>C1: Save handle.json and exit
    C2->>S: tasks/get with taskId, Mcp-Name header set to taskId
    S->>DB: Load the task for this caller only
    S-->>C2: status input_required, inputRequests approval-1
    C2->>S: tasks/update with inputResponses approval-1
    S-->>C2: Empty acknowledgment
    C2->>S: tasks/get with taskId
    S-->>C2: status completed, result holds the CallToolResult
```

Task selalu berada dalam salah satu dari lima status.

| Status | Terminal | Yang `tasks/get` termasuk |
| --- | --- | --- |
| `working` | Tidak | `pollIntervalMs` saat server menyarankannya |
| `input_required` | Tidak | `inputRequests`, yang menyimpan setiap permintaan yang belum selesai |
| `completed` | Ya | `result`, hasil permintaan asli, termasuk ketika hasil tersebut memiliki `isError: true` |
| `failed` | Ya | `error`, error JSON-RPC yang mengakhiri task |
| `cancelled` | Ya | Tidak ada tambahan |

## Jalankan lab

Siapkan [solusi Python](solution/python/README.md), lalu jalankan perintah ini dari
`solution/python`:

```powershell
python -W error client.py
```

Klien menjalankan tiga proses server terpisah melalui stdio. Ketiganya menggunakan
file SQLite yang sama. Anda akan melihat keluaran seperti ini:

```text
1. Call without opting in to Tasks
2. Call with Tasks, save the handle, and disconnect
3. New client and new server process resume from the saved handle
  input requested (approval-1): Publish the report on 'quarterly incidents'? -> approve
{
  "protocolVersion": "2026-07-28",
  "withoutExtension": {
    "resultType": "complete",
    "text": "Report on quarterly incidents: 3 findings, 0 blockers."
  },
  "approvalWithoutExtension": {
    "code": -32021,
    "message": "Client did not declare required extension 'io.modelcontextprotocol/tasks'"
  },
  "handle": {
    "resultType": "task",
    "status": "working"
  },
  "resumed": {
    "status": "completed",
    "text": "Report on quarterly incidents: 3 findings, 0 blockers."
  }
}
```

| Keluaran | Yang ditunjukkan |
| --- | --- |
| `protocolVersion` | Klien dan server menggunakan 2026-07-28. |
| `withoutExtension` | Tanpa ikut serta, tool yang sama mengembalikan hasil biasa. Tidak ada task yang dibuat. |
| `approvalWithoutExtension` | Pemanggilan yang tidak dapat diselesaikan tanpa task ditolak dengan `-32021`. |
| `handle` | Setelah ikut serta, server mengembalikan handle task. Klien menyimpannya lalu memutus koneksi. |
| `input requested` | Klien baru yang berkomunikasi dengan proses server baru melakukan polling terhadap handle yang disimpan dan mendapati bahwa task memerlukan persetujuan. |
| `resumed` | Setelah persetujuan diberikan, task selesai dengan teks laporan yang sama. |

### Baca jejak wire

Proses yang dijalankan melalui Streamable HTTP disimpan di
[`fixtures/wire-trace-2026-07-28.json`](../../../../05-AdvancedTopics/mcp-tasks/solution/python/fixtures/wire-trace-2026-07-28.json).
Jejak ini menunjukkan delapan pertukaran: `server/discover`, yaitu `tools/call` yang mengembalikan sebuah
task, empat `tasks/get` polling, sebuah `tasks/update`, dan `tasks/get`.
Setiap permintaan memuat `io.modelcontextprotocol/protocolVersion: 2026-07-28`
di dalam `_meta`. ID task diganti dengan `<taskId>`. Berikut polling yang menemukan
task sedang menunggu masukan:

```json
{
  "request": {
    "headers": {
      "mcp-protocol-version": "2026-07-28",
      "mcp-method": "tasks/get",
      "mcp-name": "<taskId>"
    },
    "body": {
      "jsonrpc": "2.0",
      "id": 6,
      "method": "tasks/get",
      "params": {
        "taskId": "<taskId>",
        "_meta": {
          "io.modelcontextprotocol/protocolVersion": "2026-07-28",
          "io.modelcontextprotocol/clientInfo": { "name": "mcp", "version": "0.1.0" },
          "io.modelcontextprotocol/clientCapabilities": {
            "extensions": { "io.modelcontextprotocol/tasks": {} }
          }
        }
      }
    }
  },
  "response": {
    "status": 200,
    "body": {
      "jsonrpc": "2.0",
      "id": 6,
      "result": {
        "resultType": "complete",
        "taskId": "<taskId>",
        "status": "input_required",
        "statusMessage": "Waiting for approval to publish.",
        "pollIntervalMs": 1000,
        "inputRequests": {
          "approval-1": {
            "method": "elicitation/create",
            "params": { "mode": "form", "message": "Publish the report on 'quarterly incidents'?" }
          }
        }
      }
    }
  }
}
```

Cuplikan ini tidak menyertakan beberapa bidang, seperti `createdAt`, `ttlMs`,
milik elicitation, `requestedSchema`dan `_meta`milik server. Perhatikan bahwa
`tasks/get` hasilnya menggunakan `resultType: "complete"`. Hanya `CreateTaskResult`
dari `tools/call` yang menggunakan `"task"`.

Untuk memeriksa jejak yang di-commit, jalankan `python -W error wire_trace.py --check`
dari `solution/python`.

## Ketahui aturannya

Aturan ini berasal dari
[Spesifikasi Tasks](https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md)
kecuali jika tabel menyatakan sebaliknya. Kata kuncinya sama persis dengan yang ada di spesifikasi.

| Aturan | Kata kunci | Lokasi dalam lab | Sumber |
| --- | --- | --- | --- |
| Server mengembalikan `CreateTaskResult` kepada klien yang tidak menyertakan ekstensi dalam permintaan tersebut | **TIDAK BOLEH** | `intercept_tool_call` memeriksa ekstensi yang dinyatakan dalam permintaan terlebih dahulu. | [Negosiasi kapabilitas][spec-negotiation] |
| Server mengembalikan `CreateTaskResult` berdasarkan kebijakannya sendiri, untuk setiap permintaan | **BOLEH** | `word_count` selalu menjawab seketika. `generate_report` mengembalikan task. | [Negosiasi kapabilitas][spec-negotiation] |
| Klien yang menyatakan ekstensi siap menangani `CallToolResult` maupun `CreateTaskResult` | **WAJIB** | `TasksClientExtension` menyatakan `resultType: "task"`. | [Negosiasi kapabilitas][spec-negotiation] |
| Server yang tidak dapat melayani klien yang tidak menyatakan ekstensi tanpa task mengembalikan `-32021` dan mencantumkan nama ekstensi | **WAJIB** | `require_approval` tanpa ikut serta | [Negosiasi kapabilitas][spec-negotiation] |
| `resultType` berlaku `"task"` pada `CreateTaskResult` dan tidak pernah pada hasil lainnya | **WAJIB**, **TIDAK BOLEH** | Handle menggunakan `"task"`. `tasks/*` hasil menggunakan `"complete"`. | [Hasil polimorfik][spec-polymorphic] |
| Server mengembalikan `CreateTaskResult` hanya setelah task dibuat secara persisten | **TIDAK BOLEH** | Transaksi penyisipan SQLite di-commit sebelum handle dikembalikan. | [Pembuatan task][spec-creation] |
| Klien mematuhi `pollIntervalMs`, yang dapat berubah selama task berlangsung | **SEBAIKNYA**, **BOLEH** | `TaskClient.wait` menggunakan interval terbaru: 250 ms saat bekerja, 1000 ms saat menunggu masukan. | [Polling task][spec-polling] |
| Klien menyimpan ID task agar polling dapat dilanjutkan setelah dimulai ulang | **SEBAIKNYA** | `save_handle` dan `load_handle` | [Polling task][spec-polling] |
| Untuk `input_required`, `inputRequests` memuat setiap permintaan yang belum selesai | **WAJIB** | `tasks/get` mengembalikan `approval-1` sampai dijawab. | [Polling task][spec-polling] |
| Klien memperlakukan setiap entri `inputRequests` seperti permintaan mandiri yang setara | **WAJIB** | Kebijakan jawaban default, `decline_all`, menolak apa pun yang belum ditinjau oleh seseorang. | [Permintaan pembaruan task][spec-update] |
| Setiap kunci `inputRequests` bersifat unik selama masa hidup task | **WAJIB** | `approval-1` diterbitkan satu kali. Klien menjawab setiap kunci satu kali. | [Permintaan pembaruan task][spec-update] |
| Server mengakui `tasks/update` dengan hasil kosong, dan mengabaikan kunci yang tidak sedang menunggu | **WAJIB**, **SEBAIKNYA** | Kunci yang tidak dikenal dan berulang diakui, tetapi tidak berpengaruh. | [permintaan pembaruan tugas][spec-update] |
| Pembatalan menggunakan `tasks/cancel`, bukan `notifications/cancelled` | **DILARANG** | `TaskClient.cancel` | [pembatalan tugas][spec-cancel] |
| Setelah pengakuan pembatalan, status dapat tetap `working` dan dapat berakhir dalam status selain `cancelled` | **BOLEH** | Tugas yang sedang berjalan berhenti pada langkah berikutnya. Tugas yang selesai tetap `completed`. | [pembatalan tugas][spec-cancel] |
| `failed` tidak pernah digunakan untuk hasil alat dengan `isError: true`. Tugas yang gagal menyertakan `error`, dan sebaiknya menyertakan `statusMessage` | **DILARANG**, **WAJIB**, **SEBAIKNYA** | Persetujuan yang ditolak berstatus `completed` dengan `isError`. Kesalahan renderer berstatus `failed` dengan `-32603`. | [kesalahan eksekusi tugas][spec-exec-errors] |
| Dengan Streamable HTTP, klien menetapkan `Mcp-Name` menjadi `params.taskId` untuk `tasks/get`, `tasks/update`, dan `tasks/cancel` | **WAJIB** | Model permintaan menetapkan `name_param = "taskId"`, sehingga SDK mengisi header tersebut. | [header perutean][spec-routing] |
| Nilai `taskId` yang tidak valid atau tidak dikenal menghasilkan `-32602` | **WAJIB** untuk `tasks/get`, **SEBAIKNYA** untuk pembaruan dan pembatalan | Ketiga metode mengembalikan `-32602` "Failed to retrieve task: Task not found". | [kesalahan protokol][spec-protocol-errors] |
| Klien yang tidak mendeklarasikan ekstensi tetapi mengirim `tasks/get`, `tasks/update`, atau `tasks/cancel` mendapatkan `-32021` | **WAJIB** | `_load` memanggil SDK `require_client_extension`. | [kesalahan protokol][spec-protocol-errors] |
| ID tugas memiliki entropi yang cukup sehingga pihak ketiga tidak dapat menebaknya | **WAJIB** | `secrets.token_urlsafe(32)` | [pertimbangan keamanan][spec-security] |
| Server mengautentikasi dan mengotorisasi setiap permintaan tugas | **WAJIB** | Setiap tugas disimpan bersama pemiliknya dan hanya dimuat untuk pemilik tersebut. | [pertimbangan keamanan][spec-security] |
| Setelah TTL, server dapat menandai tugas sebagai `failed` dan menghapusnya | **BOLEH** | Lab menghapus tugas yang kedaluwarsa dan mengembalikan `-32602` "Task has expired". | [polling tugas][spec-polling] |
| Melalui HTTP, server menolak `Mcp-Name` header yang tidak cocok dengan isi permintaan, dengan HTTP 400 dan `-32020` | **WAJIB** (inti) | `check_routing_header` | [validasi server Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#server-validation) |

### Praktik dalam lab ini

Pilihan-pilihan ini bukan persyaratan spesifikasi. Ini adalah praktik rekayasa yang
membuat lab lebih aman atau lebih mudah diikuti.

- **Kesalahan yang sama untuk tugas milik pemanggil lain.** Spesifikasi mewajibkan pemeriksaan
  otorisasi pada setiap permintaan tugas, tetapi tidak menentukan kesalahan untuk
  pemanggil yang keliru. Lab mengembalikan kesalahan `-32602` "Task not found" yang sama seperti
  untuk tugas yang tidak ditemukan, sehingga pemanggil tidak dapat mengetahui apakah tugas milik orang lain
  ada.
- **Jeda dengan jitter.** Saat server menyarankan interval, klien
  menunggu selama itu ditambah jitter acak hingga 10%, yang menyebarkan beban di antara banyak
  klien. Tanpa saran, jeda meningkat mulai dari 1 detik hingga maksimal 30
  detik.
- **`Mcp-Name` validasi untuk `tasks/*`.** Tabel header inti mencantumkan
  `Mcp-Name` hanya untuk `tools/call`, `resources/read`, dan `prompts/get`, dan
  SDK hanya memeriksa metode-metode tersebut. Karena spesifikasi Tasks mengharuskan klien
  mengirim `Mcp-Name` untuk perutean, lab menerapkan aturan Validasi Server inti
  juga pada `tasks/*` , agar router dan server tidak pernah berbeda pendapat tentang
  tugas yang dimaksud oleh suatu permintaan.
- **Pekerja malas.** Laporan simulasi maju satu langkah setiap kali
  tugas dimuat, berdasarkan waktu. Ini membuat pengujian deterministik.
  Server sungguhan menjalankan pekerjaan di latar belakang atau dalam antrean.
- **Penyimpanan SQLite.** SQLite cukup untuk membuktikan bahwa tugas tetap ada setelah
  server dimulai ulang. Deployment dengan beberapa instans server memerlukan penyimpanan bersama,
  atau perutean berdasarkan `Mcp-Name` ke instans yang menyimpan tugas tersebut.
- **Prinsipal lokal pada stdio.** Stdio tidak memiliki autentikasi, jadi setiap tugas
  stdio menjadi milik pengguna lokal. Melalui HTTP, tugas menjadi milik
  pemanggil yang terautentikasi.
- **Token demo tetap.** Pengujian HTTP menerima `alice-token` dan
  `bob-token`. Server sungguhan memvalidasi token yang diterbitkan oleh server
  otorisasi.

> [!WARNING]
> ID tugas bukan bukti bahwa pemanggil diizinkan melihat tugas tersebut. Spesifikasi
> mengizinkan server memperlakukan ID tugas sebagai token bearer untuk status tersimpan miliknya, tetapi
> tetap mewajibkan pemeriksaan autentikasi dan otorisasi pada setiap
> permintaan. Kaitkan setiap tugas dengan pemanggil yang membuatnya.

## Memahami server

[`server.py`](../../../../05-AdvancedTopics/mcp-tasks/solution/python/server.py) mendefinisikan satu kelas ekstensi.
`intercept_tool_call` dijalankan sebelum penanganan alat normal SDK, sehingga dapat
menentukan bentuk hasilnya:

```python
if not client_declared_tasks(ctx):
    if arguments.require_approval:
        # Mid-flight approval needs a task, so reject with -32021.
        require_client_extension(ctx, TASKS_EXTENSION)
    # Graceful degradation: run synchronously and return a core result.
    return await call_next(ctx)
record = self._create(principal_of(ctx), arguments)
return {"resultType": "task", **self._task_view(record)}
```

`methods()` mendaftarkan `tasks/get`, `tasks/update`, dan `tasks/cancel` sebagai
`MethodBinding` objek yang hanya disediakan SDK pada versi protokol
2026-07-28. Setiap metode tugas memuat tugas dengan cara yang sama, dalam urutan berikut:

1. Pastikan `Mcp-Name` cocok dengan `params.taskId` pada HTTP.
2. Pastikan permintaan ini mendeklarasikan ekstensi.
3. Muat tugas hanya untuk pemanggil pemiliknya.
4. Hapus tugas dan kembalikan kesalahan jika TTL-nya telah berlalu.
5. Majukan pekerjaan simulasi hingga waktu saat ini.

`tasks/cancel` hanya mencatat maksud. Tugas yang sedang berjalan berhenti pada batas
langkah berikutnya. Tugas yang menunggu masukan tidak memiliki pekerjaan yang sedang berlangsung, jadi tugas itu
langsung dibatalkan. Tugas yang sudah berakhir mempertahankan status terminalnya.

Lab ini tidak mengimplementasikan `tasks/result` atau `tasks/list`. Keduanya termasuk dalam
API tugas eksperimental yang lebih lama dan tidak ada dalam ekstensi ini.

## Memahami klien

[`client.py`](../../../../05-AdvancedTopics/mcp-tasks/solution/python/client.py) memberi Anda dua cara untuk menggunakan tugas.

- **Transparan.** `TasksClientExtension` mendeklarasikan ekstensi dan mengklaim
  hasil dengan `resultType: "task"`. `Client.call_tool` lalu melakukan polling tugas
  untuk Anda dan mengembalikan hasil akhir `CallToolResult`, sehingga kode Anda tampak sama
  seperti pemanggilan yang tidak menggunakan tugas.
- **Eksplisit.** `session.call_tool(..., allow_claimed=True)` mengembalikan
  handle mentah. Simpan handle itu, lalu berikan nanti ke `TaskClient.wait`, yang melakukan polling, menjawab
  setiap permintaan masukan satu kali, dan mengembalikan status terminal.

```python
handle = await first.session.call_tool("generate_report", arguments, allow_claimed=True)
save_handle(handle_file, handle)
# ...later, in a new process...
saved = load_handle(handle_file)
state = await TaskClient(second.session, answer=approve_and_show).wait(saved)
```

`final_result` mengubah tugas terminal menjadi sesuatu yang `tools/call` akan
kembalikan. Ini memunculkan `MCPError` untuk `failed` dan `TaskCancelledError` untuk
`cancelled`.

> [!NOTE]
> Demo menyetujui permintaan masukan secara otomatis agar dapat berjalan tanpa
> Anda. Pada host sungguhan, tampilkan elisitasi kepada seseorang, seperti yang akan Anda lakukan untuk
> permintaan `elicitation/create` langsung. Tugas bukan kanal dengan tingkat kepercayaan lebih tinggi.

## Memverifikasi perilaku

Dari [`solution/python`](solution/python/README.md), jalankan 21 pengujian di
`test_tasks.py`:

```powershell
python -W error -m unittest -v test_tasks
```

Sebagian besar pengujian juga memeriksa kasus negatif, sehingga gagal dengan alasan yang tepat jika
perilakunya rusak.

| Pengujian | Hal yang dibuktikan |
| --- | --- |
| `test_without_opt_in_same_call_returns_complete_result_and_creates_no_task` | Tanpa opt-in, pemanggilan mengembalikan hasil lengkap dan penyimpanan tugas tetap kosong. Pemanggilan yang sama dengan opt-in membuat satu tugas. |
| `test_tasks_methods_without_negotiation_are_rejected_with_32021` | `tasks/get`, `tasks/update`, dan `tasks/cancel` dari klien yang tidak mendeklarasikan ekstensi menghasilkan `-32021` dan menyebutkan ekstensi tersebut. Pembatalan yang ditolak tidak berpengaruh. |
| `test_call_that_needs_a_task_is_rejected_with_32021_without_opt_in` | Pemanggilan yang tidak dapat berjalan tanpa tugas ditolak, dan tidak ada tugas yang dibuat. |
| `test_server_advertises_tasks_and_identifiers_need_a_vendor_prefix` | `server/discover` mengiklankan ekstensi pada 2026-07-28. Pengidentifikasi tanpa awalan ditolak. |
| `test_opted_in_client_gets_immediate_result_for_fast_tool_and_task_for_long_tool` | Klien yang memilih ikut serta mendapatkan hasil langsung dari `word_count` dan tugas dari `generate_report`. Argumen yang tidak valid menghasilkan kesalahan alat, bukan tugas. |
| `test_call_tool_resolves_a_task_transparently` | `Client.call_tool` mengembalikan hasil akhir suatu tugas. |
| `test_task_survives_client_and_server_restart` | Server baru dan klien baru pada berkas SQLite yang sama melanjutkan handle tersimpan hingga selesai. Handle tersimpan tidak menyimpan pemilik. Penyimpanan kosong menghasilkan "Task not found". |
| `test_poll_loop_honours_suggested_interval_and_sends_task_id_in_mcp_name` | Dengan jitter dinonaktifkan dan jam palsu, klien menunggu tepat selama interval yang disarankan (250 ms, lalu 1000 ms saat menunggu masukan). Setiap `tasks/*` permintaan membawa ID tugasnya dalam `Mcp-Name`. |
| `test_poll_delay_adds_bounded_jitter_and_backs_off_without_a_suggestion` | Praktik: jitter hanya menambah waktu dan tetap di bawah 10%. Tanpa saran, jeda berlipat ganda hingga 30 detik. |
| `test_tasks_request_with_wrong_mcp_name_is_rejected_with_32020` | Header `Mcp-Name` yang salah atau tidak ada menghasilkan HTTP 400 dan `-32020`. Header yang benar mengembalikan tugas tersebut. |
| `test_tasks_update_supplies_requested_input_and_task_resumes` | `tasks/update` menjawab `approval-1`, lalu tugas dilanjutkan dan diselesaikan. Kunci yang tidak dikenal dan berulang diabaikan. |
| `test_declined_input_completes_with_tool_error_not_failed` | Persetujuan yang ditolak berakhir sebagai `completed` dengan `isError: true`, bukan `failed`. |
| `test_completed_task_carries_the_tool_result` | Tugas yang selesai membawa hasil alat. Tugas yang sedang berjalan belum memiliki hasil. |
| `test_failed_task_carries_the_json_rpc_error` | Tugas yang gagal membawa `-32603` dan pesan status. `final_result` memunculkannya. |
| `test_cancel_is_intent_and_task_stops_at_next_step` | Setelah pengakuan pembatalan, tugas masih `working`. Tugas itu baru `cancelled` setelah langkah berikutnya. |
| `test_cancel_after_completion_keeps_completed_and_waiting_task_cancels_at_once` | Membatalkan tugas yang sudah selesai membuat statusnya tetap `completed`. Tugas yang menunggu masukan langsung dibatalkan. |
| `test_different_principal_is_denied_the_handle` | Pemanggil lain dengan ID tugas yang benar mendapatkan "Task not found" dari ketiga metode tugas. Tugas pemiliknya tetap selesai. |
| `test_unknown_and_expired_task_ids_are_invalid_params` | ID tugas yang tidak dikenal atau kedaluwarsa menghasilkan `-32602`, dan tugas yang kedaluwarsa dihapus. |
| `test_committed_trace_proves_a_2026_07_28_tasks_run` | Jejak yang dikomit mengirim 2026-07-28 pada setiap permintaan. Versi yang diturunkan atau `Mcp-Name` yang hilang terdeteksi. |
| `test_fresh_capture_matches_the_committed_trace` | Hasil tangkapan baru cocok dengan jejak yang dikomit. |
| `test_documented_client_resumes_in_new_processes` | `client.py` berjalan dalam subprocess sungguhan, mencetak laporan yang ditampilkan sebelumnya, dan menghapus direktori statusnya. |

## Pemecahan masalah

| Gejala | Penyebab dan solusi |
| --- | --- |
| `-32021` "Client did not declare required extension" | Permintaan tidak mendeklarasikan `io.modelcontextprotocol/tasks`. Berikan `extensions=[TasksClientExtension()]` kepada `Client`. Deklarasi berlaku per permintaan, jadi setiap permintaan tugas harus menyertakannya. |
| `-32602` "Failed to retrieve task: Task not found" | ID-nya salah, tugas tersebut milik pemanggil lain, atau server dijalankan dengan berkas `--db` yang berbeda. |
| `-32602` "Failed to retrieve task: Task has expired" | TTL tugas selama 15 menit telah berlalu. Mulai tugas baru. |
| HTTP 400 dengan `-32020` | `Mcp-Name` tidak cocok dengan `params.taskId`. Kirim model permintaan tugas dari `client.py`, yang menetapkan header untuk Anda. |
| `UnexpectedClaimedResult` | Anda memanggil `session.call_tool` pada hasil tugas tanpa `allow_claimed=True`. Gunakan `Client.call_tool`, atau berikan `allow_claimed=True` dan tangani handle itu sendiri. |
| `test_fresh_capture_matches_the_committed_trace` gagal setelah peningkatan SDK | Jejak mencatat nama dan versi klien SDK. Buat ulang dengan `python -W error wire_trace.py` dan tinjau diff. |

## Apa yang digantikan

Spesifikasi 2025-11-25 memiliki versi eksperimental
[utilitas tasks](https://modelcontextprotocol.io/specification/2025-11-25/basic/utilities/tasks)
dalam protokol inti. Utilitas ini menggunakan `task` parameter pada permintaan, sebuah metode yang memblokir
`tasks/result` metode, dan `tasks/list`.
[SEP-2663](https://modelcontextprotocol.io/seps/2663-tasks-extension) memindahkan
tasks ke ekstensi ini dan mengubah desainnya:

- Server menentukan, untuk setiap permintaan, apakah akan mengembalikan task. Klien hanya
  menyatakan bahwa klien dapat menanganinya.
- `tasks/get` mengembalikan hasil akhir secara langsung, jadi tidak ada `tasks/result`.
- Tidak ada `tasks/list`, sehingga satu pemanggil tidak dapat menemukan
  task milik pemanggil lain.
- Input saat proses berlangsung menggunakan `inputRequests` dan `tasks/update`, bentuk yang sama
  seperti permintaan multi-putaran.

Ekstensi ini tidak kompatibel pada tingkat wire dengan versi eksperimental. Jangan
menyalin contoh lama `tasks/result` atau `tasks/list` ke implementasi saat ini. Server lab ini menjawab kedua metode dengan
Metode `-32601` tidak ditemukan
.

Lab ini merupakan tindak lanjut praktik untuk paragraf Tasks dalam
[fitur protokol tingkat lanjut](../mcp-protocol-features/README.md#logging-and-extensions),
yang sengaja tidak mengiklankan Tasks. Untuk ekstensi Beta lainnya, lihat
[Ekstensi Beta](../mcp-beta-extensions/README.md).

## Keterbatasan

Bagian-bagian ini tidak diuji. Anggap sebagai **BELUM DIVERIFIKASI**.

- Bahasa lain. Hanya solusi Python yang didokumentasikan di sini.
- OAuth, TLS, dan listener jaringan sungguhan. Pengujian HTTP menggunakan
  transport ASGI dalam memori dan token demo tetap.
- `notifications/tasks` melalui `subscriptions/listen`. Server **DAPAT** mengirimkan
  status task dengan cara ini, tetapi lab ini hanya melakukan polling.
- Pembatasan laju di sisi server terhadap klien yang melakukan polling lebih cepat daripada
  `pollIntervalMs`.
- Perutean berdasarkan `Mcp-Name` di beberapa instans server.
- Respons `-32601` untuk `tasks/result` dan `tasks/list` telah diperiksa
  melalui permintaan manual, bukan pengujian.

## Asal sumber

- [Ikhtisar ekstensi Tasks](https://modelcontextprotocol.io/extensions/tasks/overview)
  dan [ikhtisar ekstensi](https://modelcontextprotocol.io/extensions/overview),
  yang menjelaskan tahap Beta. Tahapan didefinisikan oleh
  [SEP-3392](https://modelcontextprotocol.io/seps/3392-extension-lifecycle).
- Spesifikasi dan skema Tasks, dipatok pada `modelcontextprotocol/ext-tasks`
  commit `cc9aaac1047a9440b07486e38f37060bbebeef4c`:
  [`specification/2026-07-28/tasks.md`](https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md)
  dan
  [`schema/2026-07-28/schema.ts`](https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/schema/2026-07-28/schema.ts).
- [SEP-2663: ekstensi Tasks](https://modelcontextprotocol.io/seps/2663-tasks-extension)
  dan [SEP-2133: Ekstensi](https://modelcontextprotocol.io/seps/2133-extensions).
- Halaman Core 2026-07-28:
  [negosiasi ekstensi](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#extension-negotiation),
  [kode kesalahan](https://modelcontextprotocol.io/specification/2026-07-28/basic/index),
  dan [validasi server Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#server-validation).
- `mcp==2.3.0` (wheel yang terpasang): `mcp/server/extension.py` (`MethodBinding`,
  `Extension`, `intercept_tool_call`), `mcp/client/extension.py`
  (`ResultClaim`, `ClientExtension`), `mcp/server/mcpserver/server.py`
  (`require_client_extension`), `mcp/shared/inbound.py` (`Mcp-Name` penanganan),
  `mcp/server/request_state.py` (`authenticated_principal`), dan
  `mcp_types/_types.py` (jenis task yang hanya ada pada 2025-11-25).

Kembali ke [jalur pembelajaran modul](../README.md#lessons-and-sample-projects).

[spec-negotiation]: https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#capability-negotiation
[spec-polymorphic]: https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#polymorphic-results
[spec-creation]: https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#task-creation
[spec-polling]: https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#task-polling
[spec-update]: https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#task-update-requests
[spec-cancel]: https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#task-cancellation
[spec-exec-errors]: https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#task-execution-errors
[spec-routing]: https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#streamable-http-routing-headers
[spec-protocol-errors]: https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#protocol-errors
[spec-security]: https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#security-considerations

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan layanan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Meskipun kami berupaya untuk mencapai akurasi, harap diketahui bahwa terjemahan otomatis mungkin mengandung kesalahan atau ketidakakuratan. Dokumen asli dalam bahasa aslinya harus dianggap sebagai sumber yang sah. Untuk informasi penting, disarankan menggunakan terjemahan profesional oleh manusia. Kami tidak bertanggung jawab atas kesalahpahaman atau penafsiran yang keliru yang timbul dari penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->