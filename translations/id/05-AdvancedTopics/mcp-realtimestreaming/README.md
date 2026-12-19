# Memproses data real-time melalui MCP

> Pelajaran ini menargetkan [spesifikasi MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Contoh yang dapat dijalankan menggunakan Python **3.13.17** dan `mcp` **2.3.0** dari
[requirements.txt](../../../../05-AdvancedTopics/requirements.txt).

**Tahap 5 · Lanjutan · Perkiraan 60–120 menit**, tidak termasuk penyiapan, unduhan,
dan penyediaan cloud. Selesaikan [Modul 09](../../09-CaseStudy/README.md)
dan siapkan [lingkungan pengujian lokal](../README.md#run-and-validate).
Broker adalah layanan yang menerima dan mendistribusikan peristiwa antar aplikasi.
Langganan Pulsar menentukan cara konsumen berbagi dan mengakui pesan.
Server-sent events (SSE) adalah cara bagi server untuk mengirim peristiwa melalui HTTP.

## Tujuan pembelajaran

- Membedakan streaming data broker dari streaming respons MCP.
- Memproses kumpulan peristiwa terbatas dengan progres yang terikat pada permintaan.
- Menerapkan kebijakan tekanan balik, pembatalan, pengurutan, dan pemutaran ulang.
- Memilih antara handel tugas, langganan, dan progres permintaan, serta
  memulihkan diri dari kegagalan masing-masing.
- Merancang integrasi Kafka/Pulsar di balik endpoint MCP yang interoperabel.

## Jalankan contoh

Mulailah dengan `stream_observations` di
[advanced_server.py](../../../../05-AdvancedTopics/samples/advanced_server.py). Ini memproses 1–10
observasi sintetis, melaporkan progres setelah setiap observasi, dan mengembalikan
hasil terstruktur akhir. Nilai sintetis tersebut adalah data uji eksplisit, bukan
fallback produksi saat broker gagal.

Dari `05-AdvancedTopics`:

```powershell
python samples\advanced_client.py
python -m pytest tests\test_advanced.py -q
```

Pengujian memanggil melalui SDK resmi, memverifikasi urutan observasi dan
tiga pembaruan progres, serta memeriksa hasil akhir `resultType: "complete"`.
Pada keluaran klien, cari hasil yang berisi tiga observasi dengan nilai
urutan `0`, `1`, dan `2`. Jika impor Python gagal, aktifkan
lingkungan dari [penyiapan modul](../README.md#run-and-validate).
Adaptor [antrean](../../../../05-AdvancedTopics/samples/queue_transport.py) menunjukkan antrean berbatas
satu pesan dan pembersihan transport yang deterministik.

## Tiga aliran yang berbeda

| Aliran | Tujuan | Masa berlaku |
| --- | --- | --- |
| Topik broker | Peristiwa dan titik pemeriksaan yang persisten | Tidak bergantung pada MCP |
| Respons alat/progres | Melaporkan pekerjaan untuk satu operasi | Permintaan itu |
| `subscriptions/listen` | Notifikasi perubahan yang diikutsertakan secara opsional | Satu aliran POST |

Jangan kirim telemetri sembarang sebagai notifikasi perubahan resource MCP atau membiarkan
permintaan alat terbuka selamanya sebagai langganan broker umum. Tampilkan kueri
terbatas, snapshot, atau handel kursor yang dibuat server sesuai dengan
aplikasi. Handel harus kedaluwarsa, dapat dicabut, dan diotorisasi setiap kali digunakan.

MCP tidak memiliki inisialisasi yang berlaku untuk seluruh koneksi atau sesi protokol. Respons yang
alirannya terputus akan kehilangan permintaan yang sedang berlangsung; Streamable HTTP saat ini tidak
melanjutkan melalui ID peristiwa SSE atau `Last-Event-ID`. Kursor aplikasi dapat
mendukung pemutaran ulang yang disengaja, tetapi itu bukan kemampuan melanjutkan transport.

## Tanyakan lagi nanti, beri tahu saya saat berubah, atau beri tahu saya perkembangannya

Saat klien tidak bisa sekadar menunggu balasan, ada tiga
pertanyaan yang mungkin diajukan. MCP 2026-07-28 menjawab masing-masing dengan mekanisme berbeda, dan tiap
mekanisme gagal dengan cara yang berbeda. Pilih berdasarkan pertanyaan yang Anda ajukan, bukan berdasarkan kata
"streaming":

| Pola | Mekanisme MCP | Aliran yang digunakan | Pihak yang memulai | Yang terjadi saat kegagalan | Tindakan klien selanjutnya | Lab |
| --- | --- | --- | --- | --- | --- | --- |
| **Tanyakan lagi nanti** | Ekstensi Tasks, `io.modelcontextprotocol/tasks`. Ini adalah ekstensi Beta yang harus Anda pilih untuk digunakan, bukan protokol inti. Pemanggilan mengembalikan handel tugas; selanjutnya Anda menggunakan `tasks/get`, `tasks/update`, dan `tasks/cancel`. | Tidak ada aliran yang dibiarkan terbuka. Setiap polling adalah permintaan singkat dengan responsnya sendiri. | Klien menyatakan ekstensi tersebut. Server memutuskan, untuk setiap permintaan, apakah akan mengembalikan handel. | Pemanggilan milik pihak lain `tasks/get` mendapatkan `-32602`. Sebuah `tasks/cancel` diakui saat tugas masih `working`. | Simpan ID tugas di penyimpanan persisten, lalu lakukan polling pada `pollIntervalMs` hingga tugas mencapai status terminal. | [Lab Tasks](../mcp-tasks/README.md#run-the-lab) |
| **Beri tahu saya saat katalog berubah** | Inti `subscriptions/listen`, dengan filter seperti `toolsListChanged` atau `resourceSubscriptions`, pengakuan, dan notifikasi yang diberi tag ID langganan. | Aliran respons berumur panjang milik permintaan listen itu sendiri. | Klien, dengan menyebutkan jenis notifikasi yang diinginkannya. | Aliran berakhir tanpa `subscriptions/listen` hasil. Perubahan yang terjadi saat aliran terputus tidak diputar ulang. | Dengarkan lagi dengan ID permintaan baru, tunggu pengakuan baru, lalu baca ulang data yang Anda perlukan. | [Lab Subscriptions](../../03-GettingStarted/19-subscriptions/README.md#handle-every-way-a-stream-ends) |
| **Beri tahu saya perkembangan permintaan ini** | Inti `notifications/progress`, dicocokkan dengan `progressToken` yang dikirim permintaan dalam `_meta`. | Aliran respons untuk satu permintaan tersebut. | Klien, dengan mengirimkan `progressToken`. Server memutuskan apakah akan melaporkan progres. | Balasan hilang setelah progres mencapai 2 dari 2. Tidak ada yang melanjutkan aliran atau mengirimkan ulang balasan. | Baca ulang untuk mengetahui hasilnya, atau kirim permintaan baru dengan ID permintaan baru. Sertakan kunci operasi saat melakukan penulisan. | [Lab Subscriptions, aliran pemanggilan](../../03-GettingStarted/19-subscriptions/README.md#retry-a-lost-write-without-duplicating-it) |

Anda dapat menggunakannya secara bersamaan. Lab subscriptions mempertahankan aliran listen tetap terbuka
saat memanggil alat yang melaporkan progres, dan klien membedakan keduanya
berdasarkan `subscriptionId` dan `progressToken`.

### Rekam dan periksa jejak

Setiap jejak kegagalan di bawah ini berasal dari eksekusi nyata kode server milik lab,
bukan contoh yang ditulis secara manual. [capture_traces.py](../../../../05-AdvancedTopics/mcp-realtimestreaming/traces/capture_traces.py) menjalankan
setiap skenario dalam proses Python terpisah, merekam setiap pesan, dan menyisipkan
satu kegagalan. Dari `05-AdvancedTopics/mcp-realtimestreaming/traces`, jalankan:

```powershell
python -m pip install -r requirements.txt
python -W error capture_traces.py --check
python -W error -m unittest -v test_traces
```

`--check` menjalankan ulang kedua lab dan membandingkan rekaman baru dengan
fixture. Skrip ini mencetak `Checked 3 fixtures: a fresh capture of each lab matches.`
Jalankan skrip tanpa `--check` untuk menulis ulang fixture setelah lab berubah.
[test_traces.py](../../../../05-AdvancedTopics/mcp-realtimestreaming/traces/test_traces.py) hanya membaca fixture yang tersimpan, sehingga
tidak memerlukan jaringan. Skrip berakhir dengan `Ran 19 tests` dan `OK`, dan setiap pengujian
diberi nama sesuai klaim yang diperiksanya, seperti
`test_relisten_uses_a_new_id_and_gets_a_new_acknowledgement`.

Setiap kutipan diringkas menjadi satu baris per pesan:

- `->` adalah klien ke server, `<-` adalah server ke klien, dan `XX` adalah pesan server
  yang dibuang oleh relay pengujian.
- `#` Baris menunjukkan apa yang dilihat aplikasi klien, atau langkah yang dilakukan lab.
- Kutipan tidak menyertakan `jsonrpc`, `_meta` (versi protokol per permintaan,
  info klien, dan kapabilitas), petunjuk cache, TTL, stempel waktu tugas,
  `isError: false`, konten `type`, dan `uri` serta `mimeType` milik suatu resource di
  hasil pembacaan. Kutipan juga tidak menyertakan pertukaran `server/discover` dan `tools/list`
  . Kutipan mempertahankan `progressToken` dan ID langganan. Fixture
  memuat setiap pesan, dan `test_readme_excerpts_come_from_the_fixtures`
  memeriksa setiap baris kutipan terhadapnya.

### Jejak kegagalan: tanyakan lagi nanti

Sumber: [tasks-ask-again-later.json](../../../../05-AdvancedTopics/mcp-realtimestreaming/traces/tasks-ask-again-later.json),
direkam dari [lab Tasks Python](../mcp-tasks/solution/python/README.md)
melalui Streamable HTTP dalam memori. Setiap pasangan `->` dan `<-` terdiri dari satu POST dan respons
HTTP-nya. Alice dan Bob adalah klien terpisah dengan token bearer masing-masing,
sehingga keduanya memulai dari ID permintaan 1 dengan `server/discover`. `<taskId>`
menggantikan ID tugas acak, dan fixture tidak pernah mencatat header `Authorization`
.

```text
alice -> {"id":2,"method":"tools/call","params":{"name":"generate_report","arguments":{"topic":"quarterly incidents"}}}
alice <- {"id":2,"result":{"resultType":"task","taskId":"<taskId>","status":"working","statusMessage":"Gathering sources.","pollIntervalMs":250}}
bob   -> {"id":2,"method":"tasks/get","params":{"taskId":"<taskId>"}}
bob   <- {"id":2,"error":{"code":-32602,"message":"Failed to retrieve task: Task not found"}}
bob   #  HTTP 400
alice -> {"id":3,"method":"tasks/cancel","params":{"taskId":"<taskId>"}}
alice <- {"id":3,"result":{"resultType":"complete"}}
alice -> {"id":4,"method":"tasks/get","params":{"taskId":"<taskId>"}}
alice <- {"id":4,"result":{"resultType":"complete","taskId":"<taskId>","status":"working","statusMessage":"Gathering sources.","pollIntervalMs":250}}
lab   #  advance the fake clock 1000 ms: the worker reaches its next step and sees the cancel
alice -> {"id":5,"method":"tasks/get","params":{"taskId":"<taskId>"}}
alice <- {"id":5,"result":{"resultType":"complete","taskId":"<taskId>","status":"cancelled","statusMessage":"Cancelled at the client's request."}}
```

**Yang ditunjukkannya:** handel tugas bukan kredensial, dan pengakuan pembatalan bukan berarti pekerjaan telah selesai. Bob ditolak, dan tugas Alice
tetap
sampai polling berikutnya menunjukkan `working` Dalam respons `cancelled`.

, `tasks/get` menjelaskan respons itu sendiri, `resultType: "complete"` dan
menjelaskan tugas. Aturan ini berasal dari `status` spesifikasi Tasks
[Pembatalan tugas](https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md):

- ["Jika berhasil, server](https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#task-cancellation):
  HARUS **mengakui permintaan dengan** hasil kosong." Status tugas yang dapat diamati
  BOLEH "**tetap** atau berada dalam status nonterminal lainnya `working` (setelah pengakuan." "Pembatalan bersifat
  kooperatif) Permintaan menandakan niat, dan server memutuskan apakah
  **dan kapan akan memenuhinya."**: Pertimbangan keamanan
  "Server
- [HARUS](https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#security-considerations):
  melakukan pemeriksaan autentikasi dan otorisasi pada setiap **permintaan terkait tugas untuk memastikan klien memiliki izin mengakses** tugas."
  Polling tugas
  "Klien
- [SEBAIKNYA](https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#task-polling):
  menyimpan ID tugas di penyimpanan persisten agar polling dapat **dilanjutkan setelah crash atau mulai ulang."** Untuk "Invalid or nonexistent
  ", bagian

kesalahan protokol `taskId`dalam spesifikasi menyatakan "Server
[HARUS](https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#protocol-errors)
mengembalikan kesalahan ini untuk **", yang berarti** . Spesifikasi `tasks/get`tidak menentukan kesalahan untuk tugas milik pemanggil lain. Mengembalikan `-32602`yang sama
adalah
`-32602` praktik
[lab, sehingga pemanggil tidak dapat](../mcp-tasks/README.md#practice-in-this-lab)mengetahui apakah tugas orang lain ada. Spesifikasi juga mengizinkan klien berhenti
melakukan polling setelah memanggil
. Jika hasilnya penting bagi Anda, terus lakukan `tasks/cancel`polling: pekerjaan masih dapat diselesaikan sebagai
Jejak kegagalan: beri tahu saya saat katalog berubah `completed`.

### Sumber:

subscriptions-catalog-changes.json
[direkam dari](../../../../05-AdvancedTopics/mcp-realtimestreaming/traces/subscriptions-catalog-changes.json),
lab subscriptions [melalui aliran dalam memori SDK resmi, yang membawa pesan yang sama seperti](../../03-GettingStarted/19-subscriptions/README.md)
stdio.
, dan `A`, `writer`adalah tiga koneksi klien ke satu server dan `B` satu papan. ID permintaan adalah milik SDK itu sendiri, dan tidak ada yang disamarkan.
Yang ditunjukkannya

```text
A      -> {"id":"listen-1","method":"subscriptions/listen","params":{"notifications":{"resourceSubscriptions":["board://tasks"]}}}
A      <- {"method":"notifications/subscriptions/acknowledged","params":{"_meta":{"io.modelcontextprotocol/subscriptionId":"listen-1"},"notifications":{"resourceSubscriptions":["board://tasks"]}}}
A      -> {"id":1,"method":"resources/read","params":{"uri":"board://tasks"}}
A      <- {"id":1,"result":{"contents":[{"text":"{\"revision\": 0, \"tasks\": []}"}],"resultType":"complete"}}
A      #  server-to-client stream closed before any subscriptions/listen result
A      #  app sees SubscriptionLost: subscription 'listen-1' ended without the server's graceful close; re-listen and refetch
writer -> {"id":1,"method":"tools/call","params":{"name":"add_task","arguments":{"title":"Missed during disconnect"}}}
writer <- {"id":1,"result":{"content":[{"text":"Added task 1: Missed during disconnect"}],"resultType":"complete"}}
B      -> {"id":"listen-2","method":"subscriptions/listen","params":{"notifications":{"resourceSubscriptions":["board://tasks"]}}}
B      <- {"method":"notifications/subscriptions/acknowledged","params":{"_meta":{"io.modelcontextprotocol/subscriptionId":"listen-2"},"notifications":{"resourceSubscriptions":["board://tasks"]}}}
B      -> {"id":1,"method":"resources/read","params":{"uri":"board://tasks"}}
B      <- {"id":1,"result":{"contents":[{"text":"{\"revision\": 1, \"tasks\": [\"Missed during disconnect\"]}"}],"resultType":"complete"}}
B      -> {"id":2,"method":"tools/call","params":{"name":"drain_subscriptions","arguments":{}}}
B      <- {"id":2,"result":{"content":[{"text":"Asked every open subscription stream to close gracefully"}],"resultType":"complete"}}
B      <- {"id":"listen-2","result":{"_meta":{"io.modelcontextprotocol/subscriptionId":"listen-2"},"resultType":"complete"}}
B      #  app sees no events before the graceful close
```

**aliran listen baru mendapatkan ID baru dan:** pengakuan baru, tetapi bukan perubahan yang terlewat. Klien mengetahui perubahan itu
hanya dengan membaca ulang papan, yang berubah dari
`Missed during disconnect` revisi 0 menjadi revisi 1.
Aturan ini berasal dari halaman

Subscriptions
[:](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/subscriptions)
Pengakuan

- ["Server](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/subscriptions#acknowledgment):
  HARUS **mengirim** sebagai `notifications/subscriptions/acknowledged` pesan pertama yang membawa ID langganan dalam
  di bawah `_meta` Penutupan yang baik
  `io.modelcontextprotocol/subscriptionId`".
- [transport yang ditutup tanpa hasil penyelesaian "menandakan pemutusan koneksi yang](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/subscriptions#graceful-closure):
  tidak terduga, yang BOLEH diperlakukan klien sebagai pemicu untuk
  menyambung kembali." Pada stdio, "klien **HARUS** mengirim ulang
  untuk **membangun kembali langganannya — server tidak menyimpan status langganan** di antara penyambungan kembali." `subscriptions/listen` Tidak ada pesan pada aliran baru yang mengirim ulang perubahan yang terlewat, jadi membaca ulang setelah
  pengakuan baru adalah cara klien mengejar ketertinggalan. Lab berlangganan pada pembaruan satu
  resource. Filter

dan
menggunakan aliran listen, pengakuan, dan
pemulihan yang sama, tetapi jejak ini tidak mengujinya. `toolsListChanged`, `promptsListChanged`Jejak kegagalan: beri tahu saya perkembangan permintaan ini
`resourcesListChanged` Sumber:
progress-request-status.json

### direkam dari alat

dan [lab subscriptions melalui aliran dalam memori yang sama. Koneksi](../../../../05-AdvancedTopics/mcp-realtimestreaming/traces/progress-request-status.json),
sudah memiliki aliran listen yang `import_tasks` terbuka. Relay membuang dua balasan: `add_task` hasil setelah
kedua notifikasi progres, dan balasan untuk permintaan `C` berkunci. Batas waktu SDK selama satu detik kemudian melaporkan
`listen-1` Yang ditunjukkannya `import_tasks` progres mencapai 2 dari 2, tetapi balasan tidak pernah tiba, jadi
Pola kegagalan: beri tahu saya perkembangan permintaan ini `add_task`Sumber:
progress-request-status.json `-32001`.

```text
C -> {"id":1,"method":"tools/call","params":{"name":"import_tasks","arguments":{"titles":["Plan","Build"]},"_meta":{"progressToken":1}}}
C <- {"method":"notifications/progress","params":{"progressToken":1,"progress":1,"total":2,"message":"Imported Plan"}}
C <- {"method":"notifications/progress","params":{"progressToken":1,"progress":2,"total":2,"message":"Imported Build"}}
C <- {"method":"notifications/resources/updated","params":{"_meta":{"io.modelcontextprotocol/subscriptionId":"listen-1"},"uri":"board://tasks"}}
C XX {"id":1,"result":{"content":[{"text":"Imported 2 tasks"}],"resultType":"complete"}}
C #  app sees MCPError -32001: Request 'tools/call' timed out
C -> {"method":"notifications/cancelled","params":{"requestId":1,"reason":"timed out after 1s"}}
C -> {"id":2,"method":"resources/read","params":{"uri":"board://tasks"}}
C <- {"id":2,"result":{"contents":[{"text":"{\"revision\": 2, \"tasks\": [\"Plan\", \"Build\"]}"}],"resultType":"complete"}}
C -> {"id":3,"method":"tools/call","params":{"name":"add_task","arguments":{"title":"Ship","operation_key":"op-ship-0001"}}}
C <- {"method":"notifications/resources/updated","params":{"_meta":{"io.modelcontextprotocol/subscriptionId":"listen-1"},"uri":"board://tasks"}}
C XX {"id":3,"result":{"content":[{"text":"Added task 3: Ship"}],"resultType":"complete"}}
C #  app sees MCPError -32001: Request 'tools/call' timed out
C -> {"method":"notifications/cancelled","params":{"requestId":3,"reason":"timed out after 1s"}}
C -> {"id":4,"method":"tools/call","params":{"name":"add_task","arguments":{"title":"Ship","operation_key":"op-ship-0001"}}}
C <- {"id":4,"result":{"content":[{"text":"Already applied: Added task 3: Ship"}],"resultType":"complete"}}
```

**direkam dari lab subscriptions:** dan alatnya melalui aliran dalam memori yang sama.
progres memberi tahu klien bahwa pekerjaan sedang berlangsung, bukan bagaimana hasilnya. Klien
mengetahui hasil impor dengan membaca, lalu mencoba kembali penulisan sebagai permintaan baru
(ID 4, bukan 3) dengan kunci operasi yang sama, yang tidak diterapkan server
dua kali.

Aturan ini berasal dari spesifikasi:

- [Catatan Perubahan, perubahan besar 4](https://modelcontextprotocol.io/specification/2026-07-28/changelog#major-changes):
  "Notifikasi yang cakupannya terbatas pada permintaan, seperti `notifications/progress` dan
  `notifications/message` terus mengalir melalui aliran respons dari
  permintaan yang terkait dengannya, bukan melalui `subscriptions/listen` aliran tersebut".
- [Catatan Perubahan, perubahan besar 9](https://modelcontextprotocol.io/specification/2026-07-28/changelog#major-changes):
  "Jika aliran respons terputus, permintaan yang sedang berlangsung akan hilang; klien **WAJIB**
  mengirimkannya kembali sebagai permintaan baru dengan ID permintaan baru".
- [Progres](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/progress#implementation-notes):
  "Notifikasi progres **WAJIB** berhenti setelah selesai".
- [Pembatalan](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/cancellation#transport-specific-cancellation):
  pada stdio, "Klien **WAJIB** mengirim `notifications/cancelled`
  notifikasi yang merujuk ke ID permintaan tersebut." Pada Streamable HTTP, "Menutup aliran respons
  SSE adalah sinyal pembatalan."

Pada aliran dalam memori ini, seperti pada stdio, pembaruan listen dan progres
menggunakan satu kanal; `subscriptionId` dan `progressToken` pisahkan keduanya. Pada
Streamable HTTP, progres akan dikirim melalui aliran respons SSE milik `tools/call` POST itu sendiri.
adalah kode batas waktu SDK Python, bukan kesalahan spesifikasi: `-32001` catatan perubahan membiarkan
tetap `-32000` ditentukan oleh `-32019` implementasi. Argumen
`operation_key` adalah praktik rekayasa lab, bukan fitur protokol
; lihat [sidecar keandalan](../../08-BestPractices/reliability-sidecars/README.md).

## Hubungkan Kafka atau Pulsar di balik sebuah tool

Pertahankan server MCP standar sebagai antarmuka publik dan gunakan broker
otorisasi topik/partisi,
kepemilikan grup konsumen, komit offset, dan penanganan duplikat. Untuk Pulsar,
tentukan jenis langganan, acknowledgment, negative acknowledgment, dan
kebijakan pengiriman ulang. Jangan gunakan topik atau langganan yang diberikan model untuk menghindari
daftar yang diizinkan.

Batasi antrean internal dan gunakan backpressure alih-alih memori tanpa batas.
Teruskan tenggat waktu dan pembatalan, serta tutup konsumen dalam pembersihan
siklus hidup. Pisahkan acknowledgment penerimaan dari keberhasilan pemrosesan.
Catat checkpoint yang aman hanya setelah invarian aplikasi Anda terpenuhi.
MCP maupun broker tidak otomatis menjadikan efek samping berjalan tepat satu kali.

Untuk IoT, gunakan waktu kejadian dan toleransi terhadap pembacaan yang terlambat. Untuk keputusan keuangan atau operasional,
jangan samakan latensi rendah dengan kebenaran; tentukan kebijakan untuk data usang dan
data yang tidak berurutan. Untuk analitik, pisahkan beban kerja replay/backfill dari
permintaan interaktif dan lindungi kuota bersama.

## Uji dan buktikan batasan

Ganti produsen observasi sintetis dengan broker yang Anda kendalikan, sambil mempertahankan
antarmuka tool yang dibatasi. Uji kejadian duplikat dan tidak berurutan, kegagalan konsumen,
kursor yang kedaluwarsa, pembatalan, dan antrean internal yang penuh. Ukur
usia kejadian dari awal hingga akhir serta latensi permintaan.

Contoh lokal ini menguji batas MCP; contoh ini tidak membuktikan adanya
Kafka/konektivitas Pulsar, pemutaran ulang yang tahan lama, deployment cloud, throughput, atau
platform pemrosesan kejadian yang lengkap. Uji semua itu dengan broker yang telah disediakan.

Jejak kegagalan menggunakan transport dalam memori dan jam palsu. Jejak tersebut tidak menunjukkan
putusnya jaringan nyata, aliran respons Streamable HTTP yang terputus di tengah
progres, atau# Lab Tasks C.

## Periksa dan rangkum

Apakah aliran progres dari satu pemanggilan tool merupakan langganan broker yang tahan lama?
Tidak. Aliran itu milik permintaan tersebut; pemutaran ulang yang tahan lama dan checkpoint merupakan urusan
aplikasi dan broker yang terpisah. Contoh lokal memproses batch sintetis yang dibatasi,
bukan kejadian langsung.

Server telah mengakui `tasks/cancel`. Apakah pekerjaannya sudah berhenti? Belum
tentu. Pembatalan bersifat kooperatif, jadi terus lakukan polling jika hasilnya
penting. Dan jika aliran listen Anda terputus, listen lagi dan baca ulang: aliran baru
tidak akan memutar ulang hal yang Anda lewatkan.

## Berikutnya

**Sebelumnya:** [pencarian web](../web-search-mcp/README.md) ·
**Berikutnya:** [pencarian web waktu nyata](../mcp-realtimesearch/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan layanan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Meskipun kami berupaya untuk mencapai akurasi, harap diketahui bahwa terjemahan otomatis mungkin mengandung kesalahan atau ketidakakuratan. Dokumen asli dalam bahasa aslinya harus dianggap sebagai sumber yang sah. Untuk informasi penting, disarankan menggunakan terjemahan profesional oleh manusia. Kami tidak bertanggung jawab atas kesalahpahaman atau penafsiran yang keliru yang timbul dari penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->