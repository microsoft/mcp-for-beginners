# Proses data masa nyata melalui MCP

> Pelajaran ini menyasarkan [spesifikasi MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Contoh yang boleh dijalankan menggunakan Python **3.13.17** dan `mcp` **2.3.0** daripada
[requirements.txt](../../../../05-AdvancedTopics/requirements.txt).

**Tahap 5 · Lanjutan · Anggaran 60–120 minit**, tidak termasuk persediaan, muat turun,
dan peruntukan awan. Lengkapkan [Modul 09](../../09-CaseStudy/README.md)
dan sediakan [persekitaran ujian setempat](../README.md#run-and-validate).
Broker ialah perkhidmatan yang menerima dan mengedarkan peristiwa antara aplikasi.
Langganan Pulsar mentakrifkan cara pengguna berkongsi dan mengakui mesej.
Peristiwa dihantar oleh pelayan (SSE) ialah cara pelayan menghantar peristiwa melalui HTTP.

## Objektif pembelajaran

- Bezakan penstriman data broker daripada penstriman respons MCP.
- Proses kelompok peristiwa terhad dengan kemajuan yang terikat pada permintaan.
- Gunakan dasar tekanan balik, pembatalan, penyusunan dan main semula.
- Pilih antara pemegang tugas, langganan dan kemajuan permintaan, serta
  pulihkan keadaan daripada kegagalan setiap satunya.
- Reka bentuk integrasi Kafka/Pulsar di sebalik titik akhir MCP yang saling kendali.

## Jalankan contoh

Mulakan dengan `stream_observations` dalam
[advanced_server.py](../../../../05-AdvancedTopics/samples/advanced_server.py). Ia memproses 1-10
pemerhatian sintetik, melaporkan kemajuan selepas setiap satu dan memulangkan
hasil berstruktur yang muktamad. Nilai sintetik ini ialah data ujian yang jelas, bukannya
sandaran pengeluaran apabila broker gagal.

Daripada `05-AdvancedTopics`:

```powershell
python samples\advanced_client.py
python -m pytest tests\test_advanced.py -q
```

Ujian memanggil melalui SDK rasmi, mengesahkan susunan pemerhatian dan
tiga kemas kini kemajuan, serta menyemak `resultType: "complete"`.
Dalam output klien, cari hasil yang mengandungi tiga pemerhatian dengan nilai
jujukan `0`, `1`, dan `2`. Jika import Python gagal, aktifkan
persekitaran daripada [persediaan modul](../README.md#run-and-validate).
Penyesuai [baris gilir](../../../../05-AdvancedTopics/samples/queue_transport.py) menunjukkan baris gilir terhad yang memuatkan
satu mesej serta pembersihan pengangkutan yang deterministik.

## Tiga jenis strim yang berbeza

| Strim | Tujuan | Jangka hayat |
| --- | --- | --- |
| Topik broker | Peristiwa dan titik semak yang kekal | Bebas daripada MCP |
| Respons alat/kemajuan | Laporkan kerja untuk satu operasi | Permintaan itu |
| `subscriptions/listen` | Pemberitahuan perubahan yang dipilih | Satu strim POST |

Jangan hantar telemetri sewenang-wenangnya sebagai pemberitahuan perubahan sumber MCP atau biarkan
permintaan alat terbuka selama-lamanya sebagai langganan broker generik. Dedahkan
pertanyaan, petikan keadaan atau pemegang kursor yang dikeluarkan oleh pelayan, sesuai untuk
aplikasi. Pemegang mesti luput, boleh dibatalkan dan diberi kuasa pada setiap penggunaan.

MCP tidak mempunyai pemulaan seluruh sambungan atau sesi protokol. Strim
respons yang terputus menyebabkan permintaan dalam penerbangan hilang; Streamable HTTP semasa tidak
menyambung semula melalui ID peristiwa SSE atau `Last-Event-ID`. Kursor aplikasi boleh
menyokong main semula yang disengajakan, tetapi itu bukan kebolehsambungan semula pengangkutan.

## Tanya lagi kemudian, beritahu saya apabila ia berubah, atau beritahu saya perkembangannya

Apabila klien tidak boleh sekadar menunggu balasan, ia mengajukan salah satu daripada tiga
soalan. MCP 2026-07-28 menjawab setiap soalan dengan mekanisme yang berbeza, dan setiap
mekanisme gagal dengan cara yang berbeza. Pilih berdasarkan soalan yang anda ajukan, bukan berdasarkan perkataan
"penstriman":

| Corak | Mekanisme MCP | Strim yang digunakan | Pihak yang memulakannya | Perkara yang berlaku apabila gagal | Tindakan seterusnya klien | Makmal |
| --- | --- | --- | --- | --- | --- | --- |
| **Tanya lagi kemudian** | Sambungan Tasks, `io.modelcontextprotocol/tasks`. Ini ialah sambungan Beta yang anda pilih untuk digunakan, bukan protokol teras. Panggilan memulangkan pemegang tugas; kemudian anda menggunakan `tasks/get`, `tasks/update`, dan `tasks/cancel`. | Tiada strim yang dibiarkan terbuka. Setiap tinjauan ialah permintaan ringkas dengan responsnya sendiri. | Klien mengisytiharkan sambungan itu. Pelayan menentukan, bagi setiap permintaan, sama ada hendak memulangkan pemegang. | Panggilan pihak lain kepada `tasks/get` menerima `-32602`. Satu `tasks/cancel` diakui sementara tugas masih `working`. | Simpan ID tugas dalam storan kekal dan lakukan tinjauan pada `pollIntervalMs` sehingga tugas mencapai status terminal. | [Makmal Tasks](../mcp-tasks/README.md#run-the-lab) |
| **Beritahu saya apabila katalog berubah** | Teras `subscriptions/listen`, dengan penapis seperti `toolsListChanged` atau `resourceSubscriptions`, pengakuan dan pemberitahuan yang ditandakan dengan ID langganan. | Strim respons jangka panjang bagi permintaan mendengar itu sendiri. | Klien, dengan menyatakan jenis pemberitahuan yang dikehendakinya. | Strim tamat tanpa `subscriptions/listen` hasil. Perubahan yang berlaku semasa strim terputus tidak dimainkan semula. | Dengar semula dengan ID permintaan baharu, tunggu pengakuan baharu, kemudian baca semula perkara yang anda perlukan. | [Makmal langganan](../../03-GettingStarted/19-subscriptions/README.md#handle-every-way-a-stream-ends) |
| **Beritahu saya perkembangan permintaan ini** | Teras `notifications/progress`, dipadankan dengan `progressToken` yang dihantar oleh permintaan itu dalam `_meta`. | Strim respons bagi satu permintaan itu. | Klien, dengan menghantar `progressToken`. Pelayan memilih sama ada hendak melaporkan. | Balasan hilang selepas kemajuan mencapai 2 daripada 2. Tiada apa-apa yang menyambung semula strim atau menghantar semula balasan. | Baca semula untuk mengetahui hasilnya, atau hantar permintaan baharu dengan ID permintaan baharu. Sertakan kunci operasi apabila membuat penulisan. | [Makmal langganan, strim panggilan](../../03-GettingStarted/19-subscriptions/README.md#retry-a-lost-write-without-duplicating-it) |

Anda boleh menggunakannya bersama-sama. Makmal langganan membiarkan strim mendengar terbuka
sementara ia memanggil alat yang melaporkan kemajuan, dan klien membezakan kedua-duanya
dengan `subscriptionId` dan `progressToken`.

### Rakam dan semak jejak

Setiap jejak kegagalan di bawah datang daripada pelaksanaan sebenar kod pelayan makmal itu sendiri,
bukannya contoh yang ditulis secara manual. [capture_traces.py](../../../../05-AdvancedTopics/mcp-realtimestreaming/traces/capture_traces.py) menjalankan
setiap senario dalam proses Python yang berasingan, merekodkan setiap mesej dan menyuntik
satu kegagalan. Dari `05-AdvancedTopics/mcp-realtimestreaming/traces`, jalankan:

```powershell
python -m pip install -r requirements.txt
python -W error capture_traces.py --check
python -W error -m unittest -v test_traces
```

`--check` menjalankan semula kedua-dua makmal dan membandingkan tangkapan baharu dengan
data ujian yang disimpan. Ia mencetak `Checked 3 fixtures: a fresh capture of each lab matches.`
Jalankan skrip tanpa `--check` untuk menulis semula data ujian selepas perubahan pada makmal.
[test_traces.py](../../../../05-AdvancedTopics/mcp-realtimestreaming/traces/test_traces.py) hanya membaca data ujian yang disimpan, jadi ia
tidak memerlukan rangkaian. Ia berakhir dengan `Ran 19 tests` dan `OK`, dan setiap ujian
dinamakan berdasarkan dakwaan yang disemaknya, seperti
`test_relisten_uses_a_new_id_and_gets_a_new_acknowledgement`.

Setiap petikan diringkaskan kepada satu baris bagi setiap mesej:

- `->` ialah klien kepada pelayan, `<-` ialah pelayan kepada klien, dan `XX` ialah mesej pelayan
  yang digugurkan oleh geganti ujian.
- `#` baris menunjukkan perkara yang dilihat oleh aplikasi klien atau langkah yang diambil oleh makmal.
- Petikan tidak menyertakan `jsonrpc`, iaitu versi protokol bagi setiap permintaan, `_meta` (maklumat klien dan keupayaan
  klien), petunjuk cache, TTL, cap masa tugas,
  `isError: false`, kandungan `type`dan `uri` sumber `mimeType` dalam
  hasil bacaan. Petikan itu juga tidak menyertakan pertukaran `server/discover` dan `tools/list`
  . Petikan mengekalkan `progressToken` dan ID langganan. Data ujian mengandungi
  setiap mesej, dan `test_readme_excerpts_come_from_the_fixtures`
  menyemak setiap baris petikan berbanding data ujian tersebut.

### Jejak kegagalan: tanya lagi kemudian

Sumber: [tasks-ask-again-later.json](../../../../05-AdvancedTopics/mcp-realtimestreaming/traces/tasks-ask-again-later.json),
dirakam daripada [Makmal Tasks Python](../mcp-tasks/solution/python/README.md)
melalui Streamable HTTP dalam memori. Setiap pasangan `->` dan `<-` ialah satu POST dan respons HTTPnya. Alice dan Bob ialah klien berasingan dengan token pembawa masing-masing,
jadi setiap seorang bermula pada ID permintaan 1 dengan
menggantikan ID tugas rawak, dan data ujian tidak pernah merekodkan pengepala `server/discover`. `<taskId>`
. `Authorization`
Pengepala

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

**Perkara yang ditunjukkan:** pemegang tugas bukan bukti kelayakan, dan pengakuan pembatalan
bukan penamat kerja. Permintaan Bob ditolak, manakala tugas Alice kekal
pada status `working` sehingga tinjauan kemudian menunjukkan `cancelled`.

Dalam balasan `tasks/get` jenis `resultType: "complete"` menerangkan balasan itu sendiri,
manakala `status` menerangkan tugas. Peraturan ini datang daripada
[spesifikasi Tasks](https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md):

- [Pembatalan tugas](https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#task-cancellation):
  "Apabila berjaya, pelayan **MESTI** mengakui permintaan dengan
  hasil kosong." Status tugas yang boleh diperhatikan "**BOLEH** kekal `working` (atau berada pada beberapa
  status bukan terminal yang lain) selepas pengakuan itu." "Pembatalan bersifat
  **kerjasama**: Permintaan itu menyatakan hasrat, dan pelayan menentukan sama ada
  serta bila hendak mematuhinya."
- [Pertimbangan keselamatan](https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#security-considerations):
  "Pelayan **MESTI** melakukan pemeriksaan pengesahan dan kebenaran pada setiap permintaan
  berkaitan tugas untuk memastikan klien mempunyai kebenaran mengakses
  sesuatu tugas."
- [Tinjauan tugas](https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#task-polling):
  "Klien **SEPATUTNYA** menyimpan ID tugas dalam storan kekal supaya tinjauan boleh
  disambung semula selepas ranap atau dimulakan semula."

Bagi "Tidak sah atau tidak wujud `taskId`", bahagian spesifikasi tentang
[ralat protokol](https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#protocol-errors)
menyatakan "Pelayan **MESTI** memulangkan ralat ini untuk `tasks/get`", yang bermaksud `-32602`. Spesifikasi
tidak mentakrifkan ralat bagi tugas milik pemanggil lain. Memulangkan
`-32602` ralat yang sama ialah amalan
[makmal](../mcp-tasks/README.md#practice-in-this-lab), supaya pemanggil tidak dapat
mengetahui sama ada tugas orang lain wujud. Spesifikasi juga membenarkan klien berhenti
membuat tinjauan sebaik sahaja ia memanggil `tasks/cancel`. Jika hasilnya penting bagi anda, teruskan
membuat tinjauan: kerja itu masih boleh selesai sebagai `completed`.

### Jejak kegagalan: beritahu saya apabila katalog berubah

Sumber:
[subscriptions-catalog-changes.json](../../../../05-AdvancedTopics/mcp-realtimestreaming/traces/subscriptions-catalog-changes.json),
dirakam daripada [makmal langganan](../../03-GettingStarted/19-subscriptions/README.md)
melalui strim dalam memori SDK rasmi, yang membawa mesej yang sama seperti
stdio. `A`, `writer`, dan `B` ialah tiga sambungan klien kepada satu pelayan dan
satu papan. ID permintaan ialah ID milik SDK sendiri dan tiada apa-apa yang disamarkan.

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

**Perkara yang ditunjukkan:** strim mendengar baharu mendapat ID baharu dan pengakuan baharu, tetapi bukan perubahan yang terlepas. Klien mengetahui tentang
perubahan itu
`Missed during disconnect` hanya dengan membaca semula papan, yang berubah daripada
semakan 0 kepada semakan 1.

Peraturan ini datang daripada halaman
[Langganan](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/subscriptions)
:

- [Pengakuan](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/subscriptions#acknowledgment):
  "Pelayan **MESTI** menghantar `notifications/subscriptions/acknowledged` sebagai
  mesej pertama yang membawa ID langganan dalam `_meta` di bawah
  `io.modelcontextprotocol/subscriptionId`".
- [Penutupan tertib](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/subscriptions#graceful-closure):
  pengangkutan yang ditutup tanpa hasil pelengkapan "menunjukkan
  pemutusan sambungan yang tidak dijangka, yang klien **BOLEH** anggap sebagai pencetus untuk
  menyambung semula." Pada stdio, "klien **MESTI** menghantar semula `subscriptions/listen` untuk
  mewujudkan semula langganannya — pelayan tidak menyimpan keadaan langganan
  merentasi sambungan semula."

Tiada apa-apa pada strim baharu menghantar semula perubahan yang terlepas, jadi membaca semula selepas
pengakuan baharu ialah cara klien mengejar perubahan terkini. Makmal melanggan kemas kini bagi satu
sumber. Penapis `toolsListChanged`, `promptsListChanged`, dan
`resourcesListChanged` menggunakan strim mendengar, pengakuan dan
pemulihan yang sama, tetapi jejak ini tidak mengujinya.

### Jejak kegagalan: beritahu saya perkembangan permintaan ini

Sumber: [progress-request-status.json](../../../../05-AdvancedTopics/mcp-realtimestreaming/traces/progress-request-status.json),
dirakam daripada makmal langganan bagi `import_tasks` dan `add_task` alat melalui
strim dalam memori yang sama. Sambungan `C` sudah mempunyai strim mendengar
`listen-1` yang terbuka. Geganti menggugurkan dua balasan: `import_tasks` hasil selepas
kedua-dua pemberitahuan kemajuan, serta balasan kepada panggilan berkunci `add_task`. Had masa tamat SDK selama
satu saat kemudian melaporkan `-32001`.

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

**Perkara yang ditunjukkan:** kemajuan mencapai 2 daripada 2, tetapi balasan tidak pernah tiba, jadi
kemajuan memaklumkan klien bahawa kerja sedang berlangsung, bukan bagaimana ia berakhir. Klien
mengetahui hasil import dengan membaca, lalu mencuba semula penulisan itu sebagai permintaan baharu
(ID 4, bukan 3) dengan kunci operasi yang sama, yang tidak akan digunakan oleh pelayan
dua kali.

Peraturan ini datang daripada spesifikasi:

- [Log perubahan, perubahan utama 4](https://modelcontextprotocol.io/specification/2026-07-28/changelog#major-changes):
  "Pemberitahuan berskop permintaan seperti `notifications/progress` dan
  `notifications/message` terus dihantar melalui strim respons bagi
  permintaan yang berkaitan dengannya, bukan melalui `subscriptions/listen` strim".
- [Log perubahan, perubahan utama 9](https://modelcontextprotocol.io/specification/2026-07-28/changelog#major-changes):
  "Strim respons yang terputus menyebabkan permintaan yang sedang berlangsung hilang; klien **MESTI**
  menghantarnya semula sebagai permintaan baharu dengan ID permintaan baharu".
- [Kemajuan](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/progress#implementation-notes):
  "Pemberitahuan kemajuan **MESTI** dihentikan selepas selesai".
- [Pembatalan](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/cancellation#transport-specific-cancellation):
  pada stdio, "Klien **MESTI** menghantar pemberitahuan yang merujuk kepada ID permintaan." Pada Streamable HTTP, "Menutup strim respons `notifications/cancelled`
  SSE ialah isyarat pembatalan."
  Strim respons SSE ialah isyarat pembatalan."

Dalam strim dalam memori ini, seperti pada stdio, kemas kini listen dan kemajuan
berkongsi satu saluran; `subscriptionId` dan `progressToken` pastikan kedua-duanya berasingan. Pada
Streamable HTTP, kemajuan akan dihantar melalui strim SSE bagi `tools/call` POST itu sendiri.
strim respons. `-32001` ialah kod tamat masa SDK Python, bukan ralat spesifikasi:
log perubahan membiarkan `-32000` hingga `-32019` ditentukan oleh pelaksanaan. Hujah
`operation_key` ialah amalan kejuruteraan makmal, bukan ciri
protokol; lihat [komponen sampingan kebolehpercayaan](../../08-BestPractices/reliability-sidecars/README.md).

## Sambungkan Kafka atau Pulsar di belakang alat

Kekalkan pelayan MCP standard sebagai antara muka awam dan gunakan pengguna
secara dalaman. Untuk Kafka, tetapkan kebenaran topik/dan partition, pemilikan kumpulan pengguna, komit ofset dan pengendalian pendua. Untuk Pulsar,
tetapkan jenis langganan, pengakuan, pengakuan negatif dan
dasar penghantaran semula. Jangan gunakan topik atau langganan yang dibekalkan model untuk melepasi
senarai izin.
senarai izin.

Hadkan baris gilir dalaman dan gunakan kawalan aliran balik, bukannya memori tanpa had.
Sebarkan tarikh akhir dan pembatalan, dan tutup pengguna semasa pembersihan
kitar hayat. Asingkan pengakuan penerimaan daripada pemprosesan yang berjaya.
Rekodkan titik semak yang selamat hanya selepas invarian aplikasi anda dipenuhi.
MCP mahupun broker tidak secara automatik menjadikan kesan sampingan berlaku tepat sekali.

Untuk IoT, gunakan masa peristiwa dan terima bacaan lewat. Bagi keputusan kewangan atau operasi,
jangan samakan kependaman rendah dengan ketepatan; tetapkan dasar untuk data lapuk dan
data tidak mengikut tertib. Untuk analitik, asingkan beban kerja main semula/dan pengisian semula daripada
permintaan interaktif, serta lindungi kuota yang dikongsi.

## Uji dan buktikan had

Gantikan pengeluar pemerhatian sintetik dengan broker yang anda kawal, sambil mengekalkan
antara muka alat yang terhad. Uji peristiwa pendua dan tidak mengikut tertib, kegagalan pengguna,
kursor yang telah luput, pembatalan dan baris gilir dalaman yang penuh. Ukur
umur peristiwa dari hujung ke hujung serta kependaman permintaan.

Contoh setempat ini menguji sempadan MCP; ia tidak membuktikan sambungan langsung
Kafka/atau Pulsar, main semula tahan lama, pelaksanaan awan, daya pemprosesan atau
platform pemprosesan peristiwa yang lengkap. Uji semua itu dengan broker yang disediakan.

Jejak kegagalan menggunakan pengangkutan dalam memori dan jam palsu. Jejak itu tidak menunjukkan
gangguan rangkaian sebenar, strim respons Streamable HTTP yang terputus di tengah-tengah
kemajuan atau makmal C# Tasks.

## Semak dan rumuskan

Adakah strim kemajuan daripada satu panggilan alat merupakan langganan broker yang tahan lama?
Tidak. Strim itu milik permintaan tersebut; main semula tahan lama dan titik semak ialah perkara berasingan yang melibatkan
aplikasi dan broker. Contoh setempat memproses kelompok sintetik yang terhad,
bukan peristiwa langsung.

Pelayan telah mengakui `tasks/cancel`anda. Adakah kerja itu telah berhenti? Belum
tentu. Pembatalan dilakukan secara kerjasama, jadi teruskan semakan jika hasilnya
penting. Dan jika strim listen anda terputus, sambung semula listen dan baca semula: strim baharu itu
tidak akan memainkan semula perkara yang terlepas.

## Langkah seterusnya

**Sebelumnya:** [carian web](../web-search-mcp/README.md) ·
**Seterusnya:** [carian web masa nyata](../mcp-realtimesearch/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan perkhidmatan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Walaupun kami berusaha untuk ketepatan, sila ambil maklum bahawa terjemahan automatik mungkin mengandungi kesilapan atau ketidaktepatan. Dokumen asal dalam bahasa asalnya harus dianggap sebagai sumber yang sahih. Untuk maklumat penting, terjemahan oleh manusia profesional adalah disyorkan. Kami tidak bertanggungjawab terhadap sebarang salah faham atau salah tafsir yang timbul daripada penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->