# Sambungan Tasks: pulangkan tugas, bukan janji

Pelajaran ini menyasarkan [Spesifikasi MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Sesetengah panggilan alat mengambil masa lebih lama daripada yang patut ditunggu oleh klien. Dengan
sambungan ini, pelayan boleh menjawab `tools/call` dengan pemegang tugas dan bukannya
hasil. Klien anda menyimpan pemegang itu, memutuskan sambungan dan bertanya semula kemudian.
Ia masih boleh bertanya selepas dimulakan semula.

Anggap tugas seperti tiket tuntutan kot. Anda menyerahkan kot dan menerima
tiket, bukannya menunggu di kaunter. Anda boleh pergi, kembali dengan
tiket sahaja dan bertanya sama ada kot anda sudah siap. Namun, tiket itu tidak membuktikan bahawa
kot itu milik anda, jadi petugas masih memeriksa identiti anda.

> [!IMPORTANT]
> Tasks ialah **sambungan**, rasmi MCP, bukan sebahagian daripada protokol teras. Gambaran keseluruhan
> [sambungan](https://modelcontextprotocol.io/extensions/overview)
> menyenaraikannya sebagai **Beta**, dalam perjalanan ke Teras (disemak pada 2026-12-04; halaman itu
> tidak memberikan tarikh bagi peringkat). Klien dan pelayan hanya menggunakannya selepas
> mereka merundingkannya. Python SDK 2.3.0 tidak mempunyai pelaksanaan Tasks terbina dalam.
> Jenis tugasnya hanyalah jenis eksperimen lama 2025-11-25. Makmal ini
> melaksanakan kontrak wayar sambungan itu sendiri dengan menggunakan cangkuk
> sambungan SDK: `Extension` dan `MethodBinding` pada pelayan, serta `ClientExtension`
> dan `ResultClaim` pada klien.

## Objektif pembelajaran

- Ikut serta dalam `io.modelcontextprotocol/tasks` bagi setiap permintaan, dan tunjukkan bahawa
  pelayan tidak pernah menggunakan Tasks untuk klien yang tidak ikut serta.
- Kendalikan kedua-dua bentuk hasil daripada satu alat: `CallToolResult` serta
  dan `CreateTaskResult` dengan `resultType: "task"`.
- Simpan pemegang tugas, mulakan semula klien dan pelayan, kemudian undi pemegang yang sama sehingga selesai dengan
  pengundian `tasks/get`.
- Patuhi cadangan pelayan tentang `pollIntervalMs`, dan gunakan sela tunggu eksponen dengan rawakan
  jika pelayan tidak memberikan cadangan.
- Jawab permintaan input semasa tugas sedang berjalan dengan `tasks/update`.
- Baca hasil dan ralat terminal, serta anggap `tasks/cancel` sebagai permintaan
  bukannya jaminan.
- Tolak pemegang tugas kepada pemanggil yang berlainan.
- Gunakan peraturan umum rundingan sambungan daripada SEP-2133 untuk apa-apa
  sambungan, bukan Tasks sahaja.

## Prasyarat

Selesaikan [permintaan tanpa keadaan](../../03-GettingStarted/17-stateless-core/README.md),
[permintaan berulang-alik](../../03-GettingStarted/18-multi-round-trip/README.md),
dan [ciri protokol lanjutan](../mcp-protocol-features/README.md). Pelajaran
permintaan berulang-alik menerangkan `inputRequests` dan `inputResponses`, yang digunakan semula oleh
Tasks.

| Bahasa | Persekitaran masa jalan | SDK yang dikunci versinya | Arahan |
| --- | --- | --- | --- |
| Python | Python 3.13.17 | `mcp==2.3.0` | [Penyelesaian Python](solution/python/README.md) |

Sumber awan atau kelayakan model tidak diperlukan. Demo ini menggunakan
pengangkutan stdio. Ujian juga menjalankan pelayan melalui Streamable HTTP, dalam
memori, dengan dua pemanggil demo. Peruntukkan kira-kira 60 hingga 75 minit.

## Ketahui bila perlu menggunakan tugas

Beberapa ciri MCP menangani perkara seperti "ini mengambil masa yang lama." Ciri-ciri tersebut menjawab
soalan yang berlainan.

| Mekanisme | Soalan yang dijawab | Tempoh |
| --- | --- | --- |
| Pemberitahuan kemajuan | "Bagaimanakah perkembangan permintaan ini?" | Hanya selagi strim respons permintaan masih terbuka. Lihat [ciri protokol lanjutan](../mcp-protocol-features/README.md#progress-and-cancellation). |
| Langganan | "Beritahu saya apabila katalog berubah." | Hanya selagi sesuatu `subscriptions/listen` strim terbuka. Lihat [langganan](../../03-GettingStarted/19-subscriptions/README.md). |
| Tasks | "Saya akan bertanya lagi kemudian." | Pelayan menyimpan keadaan tugas, jadi tugas kekal selepas sambungan terputus, sehingga TTL-nya tamat. |
| Kunci idempotensi atau kunci operasi | "Adakah anda sudah melakukannya?" | Selagi aplikasi anda menyimpannya. Ini pilihan reka bentuk aplikasi, bukannya ciri MCP. |

Kunci idempotensi menghalang panggilan yang dicuba semula daripada mengulangi kesan sampingan. ID kerja
yang dipulangkan oleh alat sebagai teks hanyalah kandungan dalam hasil biasa. Dalam kedua-dua
kes, klien MCP generik tidak boleh mengundi hasilnya, dan pelayan tidak pernah
memulangkan `resultType: "task"`. Dengan Tasks, protokol itu sendiri mentakrifkan
pemegang, kaedah pengundian, pertukaran input dan keadaan terminal, jadi
mana-mana klien yang menyokong sambungan ini boleh mengikuti tugas tersebut.

## Rundingkan sambungan

Sambungan mematuhi peraturan yang sama tanpa mengira sambungan yang digunakan. Halaman
[pengversian](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#extension-negotiation)
menyatakan:

- Pengecam sambungan **MESTI** mematuhi peraturan penamaan `_meta` kunci, dengan awalan
  wajib. Pengecam seperti `tasks` sahaja tidak sah.
- Jika satu pihak menyokong sambungan dan pihak yang satu lagi tidak, pihak yang menyokong
  MESTI **sama ada** kembali kepada tingkah laku protokol teras atau menolak
  permintaan dengan ralat yang sesuai.
- Sambungan **SEPATUTNYA** mendokumenkan tingkah laku sandaran yang dijangkakan.

[SEP-2133](https://modelcontextprotocol.io/seps/2133-extensions) menambah bahawa
awalan vendor **SEPATUTNYA** berupa nama domain terbalik, seperti
`io.modelcontextprotocol` atau `com.example`. Sambungan rasmi menggunakan
`io.modelcontextprotocol` awalan.

Dalam 2026-07-28 tiada jabat tangan, jadi rundingan berlaku pada setiap permintaan.
Klien mengisytiharkan sambungan itu dalam `_meta`:

```json
"_meta": {
  "io.modelcontextprotocol/protocolVersion": "2026-07-28",
  "io.modelcontextprotocol/clientCapabilities": {
    "extensions": { "io.modelcontextprotocol/tasks": {} }
  }
}
```

Pelayan mengiklankan pengecam yang sama di bawah `capabilities.extensions` dalam
hasil `server/discover` nya. Nilai `{}` bermaksud "disokong, tanpa tetapan."

Makmal ini mendokumenkan tingkah laku sandarannya seperti berikut:

| Klien tidak mengisytiharkan Tasks lalu memanggil... | Pelayan... | Sebab |
| --- | --- | --- |
| `generate_report` | Menjalankan laporan secara segerak dan memulangkan hasil lengkap biasa. | Kembali kepada tingkah laku teras berfungsi, jadi pelayan merendahkan fungsinya dengan baik. |
| `generate_report` dengan `require_approval: true` | Memulangkan ralat `-32021` dengan `data.requiredCapabilities.extensions`. | Kelulusan semasa tugas berjalan memerlukan tugas, jadi pelayan mesti menolak permintaan itu. |
| `tasks/get`, `tasks/update`, atau `tasks/cancel` | Memulangkan ralat `-32021`. | Spesifikasi Tasks mewajibkan hal ini bagi klien yang tidak mengisytiharkan sambungan tersebut. |

SDK juga menguatkuasakan peraturan awalan. Mentakrifkan `Extension` subkelas
dengan pengecam tanpa awalan akan menimbulkan `TypeError` sebaik sahaja Python membaca
kelas itu.

## Cara tugas berfungsi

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

Tugas sentiasa berada dalam salah satu daripada lima keadaan.

| Status | Terminal | Perkara yang `tasks/get` disertakan |
| --- | --- | --- |
| `working` | Tidak | `pollIntervalMs` apabila pelayan mencadangkannya |
| `input_required` | Tidak | `inputRequests`, yang menyimpan setiap permintaan tertunggak |
| `completed` | Ya | `result`, hasil permintaan asal, walaupun ia mempunyai `isError: true` |
| `failed` | Ya | `error`, ralat JSON-RPC yang menamatkan tugas |
| `cancelled` | Ya | Tiada tambahan |

## Jalankan makmal

Sediakan [penyelesaian Python](solution/python/README.md), kemudian jalankan ini dari
`solution/python`:

```powershell
python -W error client.py
```

Klien memulakan tiga proses pelayan berasingan melalui stdio. Ketiga-tiganya menggunakan
fail SQLite yang sama. Anda akan melihat output seperti ini:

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

| Output | Perkara yang ditunjukkan |
| --- | --- |
| `protocolVersion` | Klien dan pelayan menggunakan 2026-07-28. |
| `withoutExtension` | Tanpa ikut serta, alat yang sama memulangkan hasil biasa. Tiada tugas dicipta. |
| `approvalWithoutExtension` | Panggilan yang tidak dapat diselesaikan tanpa tugas ditolak dengan `-32021`. |
| `handle` | Selepas ikut serta, pelayan memulangkan pemegang tugas. Klien menyimpannya lalu memutuskan sambungan. |
| `input requested` | Klien baharu yang berhubung dengan proses pelayan baharu mengundi pemegang yang disimpan dan mendapati bahawa tugas itu memerlukan kelulusan. |
| `resumed` | Selepas kelulusan, tugas selesai dengan teks laporan yang sama. |

### Baca jejak wayar

Satu larian melalui Streamable HTTP disimpan dalam
[`fixtures/wire-trace-2026-07-28.json`](../../../../05-AdvancedTopics/mcp-tasks/solution/python/fixtures/wire-trace-2026-07-28.json).
Ia menunjukkan lapan pertukaran: `server/discover`, iaitu `tools/call` yang memulangkan
tugas, empat `tasks/get` pengundian, satu `tasks/update`, dan `tasks/get`.
Setiap permintaan membawa `io.modelcontextprotocol/protocolVersion: 2026-07-28`
dalam `_meta`. ID tugas digantikan dengan `<taskId>`. Berikut ialah undian yang menemui
tugas yang sedang menunggu input:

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

Petikan ini tidak menyertakan beberapa medan, seperti `createdAt`, `ttlMs`, medan
elicitation `requestedSchema`nya, dan medan pelayan `_meta`. Perhatikan bahawa
`tasks/get` hasil menggunakan `resultType: "complete"`. Hanya `CreateTaskResult`
daripada `tools/call` menggunakan `"task"`.

Untuk menyemak jejak yang dikomit, jalankan `python -W error wire_trace.py --check`
daripada `solution/python`.

## Ketahui peraturannya

Peraturan ini datang daripada
[spesifikasi Tasks](https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md)
kecuali jika jadual menyatakan sebaliknya. Kata kuncinya sepadan tepat dengan spesifikasi.

| Peraturan | Kata kunci | Lokasi dalam makmal | Sumber |
| --- | --- | --- | --- |
| Pelayan memulangkan `CreateTaskResult` kepada klien yang tidak menyertakan sambungan itu dalam permintaan tersebut | **TIDAK BOLEH** | `intercept_tool_call` terlebih dahulu menyemak sambungan yang diisytiharkan dalam permintaan. | [Rundingan keupayaan][spec-negotiation] |
| Pelayan memulangkan `CreateTaskResult` atas budi bicaranya sendiri, bagi setiap permintaan | **BOLEH** | `word_count` sentiasa menjawab dengan serta-merta. `generate_report` memulangkan tugas. | [Rundingan keupayaan][spec-negotiation] |
| Klien yang mengisytiharkan sambungan bersedia mengendalikan sama ada `CallToolResult` atau `CreateTaskResult` | **MESTI** | `TasksClientExtension` menyatakan `resultType: "task"`. | [Rundingan keupayaan][spec-negotiation] |
| Pelayan yang tidak dapat melayani klien yang tidak mengisytiharkan sambungan tanpa tugas memulangkan `-32021` dan menamakan sambungan itu | **MESTI** | `require_approval` tanpa ikut serta | [Rundingan keupayaan][spec-negotiation] |
| `resultType` ialah `"task"` pada `CreateTaskResult` dan tidak sekali-kali pada hasil lain | **MESTI**, **TIDAK BOLEH** | Pemegang menggunakan `"task"`. `tasks/*` hasil menggunakan `"complete"`. | [Hasil polimorfik][spec-polymorphic] |
| Pelayan memulangkan `CreateTaskResult` hanya selepas tugas dicipta secara kekal | **TIDAK BOLEH** | Transaksi sisipan SQLite dikomit sebelum pemegang dipulangkan. | [Penciptaan tugas][spec-creation] |
| Klien menghormati `pollIntervalMs`, yang boleh berubah semasa tugas berlangsung | **SEPATUTNYA**, **BOLEH** | `TaskClient.wait` menggunakan selang terkini: 250 ms semasa berfungsi, 1000 ms semasa menunggu input. | [Pengundian tugas][spec-polling] |
| Klien menyimpan ID tugas supaya pengundian boleh disambung semula selepas dimulakan semula | **SEPATUTNYA** | `save_handle` dan `load_handle` | [Pengundian tugas][spec-polling] |
| Bagi `input_required`, `inputRequests` mengandungi setiap permintaan tertunggak | **MESTI** | `tasks/get` memulangkan `approval-1` sehingga dijawab. | [Pengundian tugas][spec-polling] |
| Klien menganggap setiap entri `inputRequests` seperti permintaan kendiri yang setara | **MESTI** | Dasar jawapan lalai, `decline_all`, menolak apa-apa yang belum disemak oleh seseorang. | [Permintaan kemas kini tugas][spec-update] |
| Setiap kunci `inputRequests` adalah unik sepanjang hayat tugas | **MESTI** | `approval-1` dikeluarkan sekali. Klien menjawab setiap kunci sekali. | [Permintaan kemas kini tugas][spec-update] |
| Pelayan mengakui `tasks/update` dengan hasil kosong, dan mengabaikan kunci yang bukan kunci tertunggak | **MUST**, **SHOULD** | Kunci yang tidak diketahui dan berulang diakui tetapi tidak memberi kesan. | [Permintaan kemas kini tugas][spec-update] |
| Pembatalan menggunakan `tasks/cancel`..., bukan `notifications/cancelled` | **MUST NOT** | `TaskClient.cancel` | [Pembatalan tugas][spec-cancel] |
| Selepas pengakuan pembatalan, status boleh kekal `working` dan boleh berakhir dalam keadaan selain `cancelled` | **MAY** | Tugas yang sedang berjalan berhenti pada langkah seterusnya. Tugas yang selesai kekal `completed`. | [Pembatalan tugas][spec-cancel] |
| `failed` tidak pernah digunakan untuk hasil alat dengan `isError: true`. Tugas yang gagal merangkumi `error`, dan sepatutnya merangkumi `statusMessage` | **MUST NOT**, **MUST**, **SHOULD** | Kelulusan yang ditolak ialah `completed` dengan `isError`. Kegagalan pemapar ialah `failed` dengan `-32603`. | [Ralat pelaksanaan tugas][spec-exec-errors] |
| Pada HTTP Streamable, klien menetapkan `Mcp-Name` kepada `params.taskId` untuk `tasks/get`, `tasks/update`, dan `tasks/cancel` | **MUST** | Model permintaan menetapkan `name_param = "taskId"`, maka SDK mengisi pengepala itu. | [Pengepala penghalaan][spec-routing] |
| yang tidak sah atau tidak diketahui `taskId` mengembalikan `-32602` | **MUST** untuk `tasks/get`, **SHOULD** untuk kemas kini dan pembatalan | Ketiga-tiga kaedah mengembalikan `-32602` "Gagal mendapatkan tugas: Tugas tidak ditemukan". | [Ralat protokol][spec-protocol-errors] |
| Klien yang tidak mengisytiharkan sambungan tetapi menghantar `tasks/get`, `tasks/update`, atau `tasks/cancel` menerima `-32021` | **MUST** | `_load` memanggil `require_client_extension`. | [Ralat protokol][spec-protocol-errors] |
| ID tugas mempunyai entropi yang mencukupi supaya pihak ketiga tidak dapat menekanya | **MUST** | `secrets.token_urlsafe(32)` | [Pertimbangan keselamatan][spec-security] |
| Pelayan mengesahkan dan membenarkan setiap permintaan tugas | **MUST** | Setiap tugas disimpan bersama pemiliknya dan dimuatkan hanya untuk pemilik tersebut. | [Pertimbangan keselamatan][spec-security] |
| Selepas TTL, pelayan boleh menandakan tugas sebagai `failed` dan memadamkannya | **MAY** | Makmal memadamkan tugas yang telah tamat tempoh dan mengembalikan `-32602` "Tugas telah tamat tempoh". | [Pengundian tugas][spec-polling] |
| Pada HTTP, pelayan menolak pengepala `Mcp-Name` yang tidak sepadan dengan isi kandungan, dengan HTTP 400 dan `-32020` | **MUST** (teras) | `check_routing_header` | [Pengesahan pelayan HTTP Streamable](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#server-validation) |

### Amali dalam makmal ini

Pilihan ini bukan keperluan spesifikasi. Ini amalan kejuruteraan yang
menjadikan makmal lebih selamat atau lebih mudah diikuti.

- **Ralat yang sama untuk tugas pemanggil lain.** Spesifikasi menghendaki
  pemeriksaan kebenaran pada setiap permintaan tugas tetapi tidak menetapkan ralat untuk pemanggil
  yang salah. Makmal mengembalikan ralat `-32602` "Tugas tidak ditemukan" yang sama seperti
  bagi tugas yang tiada, supaya pemanggil tidak dapat mengetahui sama ada tugas orang lain
  wujud.
- **Penangguhan dengan jitter.** Apabila pelayan mencadangkan selang masa, klien
  menunggu selama itu serta jitter rawak sehingga 10%, yang menyebarkan permintaan ramai
  klien. Tanpa cadangan, klien meningkatkan penangguhan daripada 1 saat hingga maksimum 30
  saat.
- **`Mcp-Name` pengesahan untuk `tasks/*`.** Jadual pengepala teras menyenaraikan
  `Mcp-Name` hanya untuk `tools/call`, `resources/read`, dan `prompts/get`, dan
  SDK hanya menyemak kaedah tersebut. Oleh sebab spesifikasi Tasks menghendaki klien
  menghantar `Mcp-Name` untuk penghalaan, makmal menggunakan peraturan Pengesahan Pelayan teras
  pada `tasks/*` juga, supaya penghala dan pelayan tidak pernah bercanggah tentang
  tugas yang dimaksudkan oleh sesuatu permintaan.
- **Pekerja malas.** Laporan simulasi bergerak maju satu langkah setiap kali
  tugas dimuatkan, berdasarkan jam. Ini memastikan ujian bersifat deterministik.
  Pelayan sebenar menjalankan kerja di latar belakang atau dalam baris gilir.
- **Storan SQLite.** SQLite sudah memadai untuk membuktikan bahawa tugas kekal selepas
  mula semula. Pelaksanaan dengan beberapa tika pelayan memerlukan storan kongsi,
  atau penghalaan berdasarkan `Mcp-Name` ke tika yang menyimpan tugas tersebut.
- **Prinsipal setempat pada stdio.** Stdio tidak mempunyai pengesahan, jadi setiap
  tugas stdio dimiliki oleh pengguna setempat. Melalui HTTP, tugas dimiliki oleh
  pemanggil yang telah disahkan.
- **Token demo tetap.** Ujian HTTP menerima `alice-token` dan
  `bob-token`. Pelayan sebenar mengesahkan token yang
  dikeluarkan oleh pelayan kebenaran.

> [!WARNING]
> ID tugas bukan bukti bahawa pemanggil dibenarkan melihat tugas tersebut. Spesifikasi
> membenarkan pelayan menganggap ID tugas sebagai token pembawa bagi keadaan tersimpannya sendiri, tetapi
> pelayan tetap perlu mengesahkan dan membenarkan setiap permintaan tugas.
> Ikat setiap tugas kepada pemanggil yang menciptanya.

## Memahami pelayan

[`server.py`](../../../../05-AdvancedTopics/mcp-tasks/solution/python/server.py) mentakrifkan satu kelas sambungan.
`intercept_tool_call` berjalan sebelum pengendalian alat biasa SDK, jadi ia boleh
memilih bentuk hasil:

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
`MethodBinding` objek yang disediakan oleh SDK hanya pada versi protokol
2026-07-28. Setiap kaedah tugas memuatkan tugas dengan cara yang sama, mengikut urutan ini:

1. Pastikan `Mcp-Name` sepadan dengan `params.taskId` pada HTTP.
2. Pastikan permintaan ini mengisytiharkan sambungan tersebut.
3. Muatkan tugas hanya untuk pemanggil yang memilikinya.
4. Padamkan tugas dan kembalikan ralat jika TTL-nya telah tamat.
5. Majukan kerja simulasi ke masa semasa.

`tasks/cancel` hanya merekodkan niat. Tugas yang sedang berjalan berhenti pada sempadan
langkah seterusnya. Tugas yang menunggu input tidak mempunyai kerja yang sedang berlangsung, jadi tugas itu
dibatalkan serta-merta. Tugas yang telah tamat mengekalkan keadaan terminalnya.

Makmal ini tidak melaksanakan `tasks/result` atau `tasks/list`. Kedua-duanya tergolong dalam API tugas percubaan
yang lebih lama dan tidak wujud dalam sambungan ini.

## Memahami klien

[`client.py`](../../../../05-AdvancedTopics/mcp-tasks/solution/python/client.py) memberikan anda dua cara untuk menggunakan tugas.

- **Telus.** `TasksClientExtension` mengisytiharkan sambungan dan menuntut
  hasil dengan `resultType: "task"`. `Client.call_tool` kemudian mengundi tugas tersebut
  untuk anda dan mengembalikan hasil `CallToolResult`akhir, jadi kod anda kelihatan sama
  seperti panggilan yang tidak menggunakan tugas.
- **Eksplisit.** `session.call_tool(..., allow_claimed=True)` mengembalikan
  pemegang mentah. Simpannya, kemudian hantarkannya kepada `TaskClient.wait`kemudian mengundi, menjawab
  setiap permintaan input sekali, dan mengembalikan keadaan terminal.

```python
handle = await first.session.call_tool("generate_report", arguments, allow_claimed=True)
save_handle(handle_file, handle)
# ...later, in a new process...
saved = load_handle(handle_file)
state = await TaskClient(second.session, answer=approve_and_show).wait(saved)
```

`final_result` menukarkan tugas terminal kepada perkara yang `tools/call` akan
dikembalikan. Ia mencetuskan `MCPError` untuk `failed` dan `TaskCancelledError` untuk
`cancelled`.

> [!NOTE]
> Demo ini meluluskan permintaan input secara automatik supaya ia boleh berjalan tanpa
> anda. Dalam hos sebenar, paparkan permintaan tersebut kepada seseorang, seperti yang anda lakukan untuk
> permintaan `elicitation/create` langsung. Tugas bukan saluran yang mempunyai tahap kepercayaan lebih tinggi.

## Mengesahkan tingkah laku

Dari [`solution/python`](solution/python/README.md), jalankan 21 ujian dalam
`test_tasks.py`:

```powershell
python -W error -m unittest -v test_tasks
```

Kebanyakan ujian turut memeriksa kes negatif, jadi ujian akan gagal atas sebab yang betul jika
tingkah laku itu rosak.

| Ujian | Perkara yang dibuktikan |
| --- | --- |
| `test_without_opt_in_same_call_returns_complete_result_and_creates_no_task` | Tanpa persetujuan, panggilan itu mengembalikan hasil lengkap dan stor tugas kekal kosong. Panggilan yang sama dengan persetujuan akan mencipta satu tugas. |
| `test_tasks_methods_without_negotiation_are_rejected_with_32021` | `tasks/get`, `tasks/update`, dan `tasks/cancel` daripada klien yang tidak mengisytiharkan sambungan mengembalikan `-32021` dan menamakan sambungan tersebut. Pembatalan yang ditolak tidak memberi kesan. |
| `test_call_that_needs_a_task_is_rejected_with_32021_without_opt_in` | Panggilan yang tidak boleh dijalankan tanpa tugas ditolak, dan tiada tugas dicipta. |
| `test_server_advertises_tasks_and_identifiers_need_a_vendor_prefix` | `server/discover` mengiklankan sambungan pada 2026-07-28. Pengecam tanpa awalan ditolak. |
| `test_opted_in_client_gets_immediate_result_for_fast_tool_and_task_for_long_tool` | Klien yang memberikan persetujuan mendapat hasil serta-merta daripada `word_count` dan tugas daripada `generate_report`. Argumen tidak sah mengembalikan ralat alat, bukan tugas. |
| `test_call_tool_resolves_a_task_transparently` | `Client.call_tool` mengembalikan hasil akhir tugas. |
| `test_task_survives_client_and_server_restart` | Pelayan baharu dan klien baharu pada fail SQLite yang sama menyambung semula pemegang yang disimpan hingga selesai. Pemegang yang disimpan tidak menyimpan pemilik. Storan kosong mengembalikan "Tugas tidak ditemukan". |
| `test_poll_loop_honours_suggested_interval_and_sends_task_id_in_mcp_name` | Dengan jitter dimatikan dan jam palsu, klien menunggu tepat mengikut selang yang dicadangkan (250 ms, kemudian 1000 ms semasa menunggu input). Setiap `tasks/*` permintaan membawa ID tugasnya dalam `Mcp-Name`. |
| `test_poll_delay_adds_bounded_jitter_and_backs_off_without_a_suggestion` | Amalan: jitter hanya menambah masa dan kekal di bawah 10%. Tanpa cadangan, sela masa berganda sehingga 30 saat. |
| `test_tasks_request_with_wrong_mcp_name_is_rejected_with_32020` | Pengepala `Mcp-Name` yang salah atau tiada mengembalikan HTTP 400 dan `-32020`. Pengepala yang betul mengembalikan tugas. |
| `test_tasks_update_supplies_requested_input_and_task_resumes` | `tasks/update` menjawab `approval-1`, lalu tugas disambung semula dan selesai. Kunci yang tidak diketahui dan berulang diabaikan. |
| `test_declined_input_completes_with_tool_error_not_failed` | Kelulusan yang ditolak berakhir sebagai `completed` dengan `isError: true`, bukannya `failed`. |
| `test_completed_task_carries_the_tool_result` | Tugas yang selesai membawa hasil alat. Tugas yang sedang berjalan belum mempunyai hasil. |
| `test_failed_task_carries_the_json_rpc_error` | Tugas yang gagal membawa `-32603` dan mesej status. `final_result` mencetuskannya. |
| `test_cancel_is_intent_and_task_stops_at_next_step` | Selepas pengakuan pembatalan, tugas masih `working`. Tugas itu hanya `cancelled` selepas langkah seterusnya. |
| `test_cancel_after_completion_keeps_completed_and_waiting_task_cancels_at_once` | Pembatalan tugas yang telah selesai membiarkannya `completed`. Tugas yang menunggu input dibatalkan serta-merta. |
| `test_different_principal_is_denied_the_handle` | Pemanggil lain yang mempunyai ID tugas yang betul menerima "Tugas tidak ditemukan" daripada ketiga-tiga kaedah tugas. Tugas pemiliknya tetap selesai. |
| `test_unknown_and_expired_task_ids_are_invalid_params` | ID tugas yang tidak diketahui dan tamat tempoh mengembalikan `-32602`, dan tugas yang tamat tempoh dipadamkan. |
| `test_committed_trace_proves_a_2026_07_28_tasks_run` | Jejak yang dikomit menghantar 2026-07-28 pada setiap permintaan. Versi yang diturunkan tarafnya atau `Mcp-Name` yang tiada dapat dikesan. |
| `test_fresh_capture_matches_the_committed_trace` | Tangkapan baharu sepadan dengan jejak yang dikomit. |
| `test_documented_client_resumes_in_new_processes` | `client.py` berjalan dalam subproses sebenar, mencetak laporan yang ditunjukkan sebelum ini, dan membuang direktori keadaannya. |

## Penyelesaian masalah

| Gejala | Punca dan penyelesaian |
| --- | --- |
| `-32021` "Klien tidak mengisytiharkan sambungan yang diperlukan" | Permintaan itu tidak mengisytiharkan `io.modelcontextprotocol/tasks`. Hantar `extensions=[TasksClientExtension()]` kepada `Client`. Pengisytiharan dibuat bagi setiap permintaan, jadi setiap permintaan tugas mesti menyertakannya. |
| `-32602` "Gagal mendapatkan tugas: Tugas tidak ditemukan" | ID itu salah, tugas tersebut milik pemanggil lain, atau pelayan dimulakan dengan fail `--db` yang berbeza. |
| `-32602` "Gagal mendapatkan tugas: Tugas telah tamat tempoh" | TTL tugas selama 15 minit telah berlalu. Mulakan tugas baharu. |
| HTTP 400 dengan `-32020` | `Mcp-Name` tidak sepadan dengan `params.taskId`. Hantar model permintaan tugas daripada `client.py`, yang menetapkan pengepala untuk anda. |
| `UnexpectedClaimedResult` | Anda memanggil `session.call_tool` pada hasil tugas tanpa `allow_claimed=True`. Gunakan `Client.call_tool`, atau hantarkan `allow_claimed=True` dan kendalikan pemegang itu sendiri. |
| `test_fresh_capture_matches_the_committed_trace` gagal selepas peningkatan SDK | Jejak merekodkan nama dan versi klien SDK. Jana semula dengan `python -W error wire_trace.py` dan semak perbezaannya. |

## Perkara yang digantikan

Spesifikasi 2025-11-25 mempunyai
[utiliti tugas](https://modelcontextprotocol.io/specification/2025-11-25/basic/utilities/tasks)
dalam protokol teras. Ia menggunakan `task` parameter pada permintaan, kaedah menyekat
`tasks/result` kaedah `tasks/list`.
[SEP-2663](https://modelcontextprotocol.io/seps/2663-tasks-extension) memindahkan
tugas ke dalam sambungan ini dan mengubah reka bentuknya:

- Pelayan menentukan, bagi setiap permintaan, sama ada hendak memulangkan tugas. Klien hanya
  menyatakan bahawa ia boleh mengendalikan tugas.
- `tasks/get` memulangkan hasil akhir secara terus, jadi tiada `tasks/result`.
- Tiada `tasks/list`tasks
  tugas.
- Input semasa pelaksanaan menggunakan `inputRequests` dan `tasks/update`bentuk yang sama
  seperti permintaan berbilang pergi balik.

Sambungan ini tidak serasi pada peringkat wayar dengan versi percubaan. Jangan
salin versi lama `tasks/result` atau `tasks/list` contoh ke dalam pelaksanaan semasa. Pelayan makmal ini menjawab kedua-dua kaedah dengan
Kaedah `-32601` Method
tidak ditemui.

Makmal ini ialah susulan amali kepada perenggan Tasks dalam
[ciri protokol lanjutan](../mcp-protocol-features/README.md#logging-and-extensions),
yang sengaja tidak mengiklankan Tasks. Untuk sambungan Beta yang lain, lihat
[sambungan Beta](../mcp-beta-extensions/README.md).

## Had

Bahagian ini tidak diuji. Anggap ia sebagai **BELUM DISAHKAN**.

- Bahasa lain. Hanya penyelesaian Python didokumenkan di sini.
- OAuth, TLS dan pendengar rangkaian sebenar. Ujian HTTP menggunakan
  pengangkutan ASGI dalam memori dan token demo tetap.
- `notifications/tasks` melalui `subscriptions/listen`. Pelayan **BOLEH** menghantar status tugas dengan cara ini, tetapi makmal ini hanya melakukan pengundian.
  status tugas dengan cara ini, tetapi makmal ini hanya melakukan pengundian.
- Pengehadan kadar pada bahagian pelayan untuk klien yang mengundi lebih kerap daripada
  `pollIntervalMs`.
- Penghalaan berdasarkan `Mcp-Name` merentasi beberapa tika pelayan.
- Respons `-32601` untuk `tasks/result` dan `tasks/list` telah diperiksa
  dengan permintaan manual, bukan melalui ujian.

## Asal usul sumber

- [Gambaran keseluruhan sambungan Tasks](https://modelcontextprotocol.io/extensions/tasks/overview)
  dan [gambaran keseluruhan sambungan](https://modelcontextprotocol.io/extensions/overview),
  yang menerangkan peringkat Beta. Peringkat ditakrifkan oleh
  [SEP-3392](https://modelcontextprotocol.io/seps/3392-extension-lifecycle).
- Spesifikasi dan skema Tasks, ditetapkan pada `modelcontextprotocol/ext-tasks`
  komit `cc9aaac1047a9440b07486e38f37060bbebeef4c`:
  [`specification/2026-07-28/tasks.md`](https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md)
  dan
  [`schema/2026-07-28/schema.ts`](https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/schema/2026-07-28/schema.ts).
- [SEP-2663: Sambungan Tasks](https://modelcontextprotocol.io/seps/2663-tasks-extension)
  dan [SEP-2133: Sambungan](https://modelcontextprotocol.io/seps/2133-extensions).
- Halaman Core bertarikh 2026-07-28:
  [rundingan sambungan](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#extension-negotiation),
  [kod ralat](https://modelcontextprotocol.io/specification/2026-07-28/basic/index),
  dan [pengesahan pelayan Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#server-validation).
- `mcp==2.3.0` (wheel yang dipasang): `mcp/server/extension.py` (`MethodBinding`,
  `Extension`, `intercept_tool_call`), `mcp/client/extension.py`
  (`ResultClaim`, `ClientExtension`), `mcp/server/mcpserver/server.py`
  (`require_client_extension`), `mcp/shared/inbound.py` (`Mcp-Name` pengendalian),
  `mcp/server/request_state.py` (`authenticated_principal`)dan
  `mcp_types/_types.py` (jenis tugas khusus untuk 2025-11-25 sahaja).

Kembali ke [laluan pembelajaran modul](../README.md#lessons-and-sample-projects).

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
Dokumen ini telah diterjemahkan menggunakan perkhidmatan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Walaupun kami berusaha untuk ketepatan, sila ambil maklum bahawa terjemahan automatik mungkin mengandungi kesilapan atau ketidaktepatan. Dokumen asal dalam bahasa asalnya harus dianggap sebagai sumber yang sahih. Untuk maklumat penting, terjemahan oleh manusia profesional adalah disyorkan. Kami tidak bertanggungjawab terhadap sebarang salah faham atau salah tafsir yang timbul daripada penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->