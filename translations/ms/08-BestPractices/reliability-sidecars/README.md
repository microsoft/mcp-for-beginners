# Percubaan semula selamat untuk alat MCP: Corak sidecar kebolehpercayaan

Ketiadaan respons tidak bermakna tindakan itu tidak berlaku. Alat tiket sokongan
mungkin mencipta tiket `T-0001` kemudian terputus sambungan sebelum klien melihat
hasilnya. Jika klien mencuba semula secara membuta tuli, ia mungkin mencipta `T-0002`.

Pelajaran ini menunjukkan cara mengenali hasil yang tidak pasti itu, mengekalkan satu
identiti yang stabil untuk tindakan yang dimaksudkan, dan menyemak sistem tiket sebelum mencuba
semula. Latihan Python yang disertakan dijalankan secara setempat menggunakan pustaka standard
dan SQLite.

> Pelajaran ini menyasarkan [Spesifikasi MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Tahap:** Pertengahan. **Masa:** 60–120 minit, tidak termasuk persediaan dan muat turun.
Cabang pilihan ini mengikuti [Amalan terbaik pembangunan MCP](../README.md);
selesaikan carian dokumennya terlebih dahulu. Anda sepatutnya selesa membaca Python,
menjalankan arahan dan mengenali alat MCP serta objek JSON. Akaun awan
atau kunci API model tidak diperlukan.

## Objektif pembelajaran

Selepas pelajaran ini, anda akan dapat:

- Menerangkan sebab respons yang hilang tidak membuktikan bahawa operasi tulis gagal.
- Membezakan kunci operasi daripada ID permintaan, tugasan atau tiket.
- Menggunakan ujian yang disediakan untuk membandingkan percubaan semula secara membuta tuli dengan percubaan semula berpagar.
- Menentukan masa untuk menyelaraskan hasil dan masa untuk berhenti dan bukannya mencuba semula.
- Membezakan pemulihan protokol untuk tugasan, langganan dan kemajuan daripada
  pemulihan sidecar anda sendiri.

## Mengapa tamat masa bermakna "hasil tidak diketahui"

Katakan klien memanggil `create_support_ticket` dengan kunci operasi
`op-login-ticket-0001`. Kunci operasi ialah pengecam stabil bagi satu
tindakan yang dimaksudkan, digunakan semula jika tindakan itu perlu dicuba semula:

```mermaid
sequenceDiagram
    participant Client
    participant Tool as MCP tool
    participant Store as Operation store
    participant Tickets as Ticket system

    Client->>Tool: Create (op-login-ticket-0001)
    Tool->>Store: Claim key
    Store-->>Tool: Claimed
    Tool->>Tickets: Create ticket
    Tickets-->>Tool: Committed T-0001
    Tool--xClient: Reply lost
    Client->>Tool: Retry same key
    Tool->>Store: Read claim
    Tool->>Tickets: Find by key
    Tickets-->>Tool: Found T-0001
    Tool->>Store: Save verified result
    Tool-->>Client: Return T-0001
```

Sambungan gagal selepas tiket disimpan, tetapi sebelum hasil diterima.
Klien hanya tahu bahawa balasan tiada. Ia tidak tahu sama ada
tiket itu tiada. Menggunakan semula kunci operasi membolehkan alat mencari dan memulangkan
`T-0001` hasil dan bukannya mencipta `T-0002`.

## Fungsi sidecar kebolehpercayaan

Sidecar kebolehpercayaan ialah kod aplikasi yang mengekalkan keadaan pemulihan di sekeliling
alat. Ia mungkin pustaka, perisian tengah, perkhidmatan berasaskan pangkalan data atau sekadar
sebahagian daripada pelaksanaan alat. Ia tidak semestinya proses yang berasingan,
dan bukan ciri protokol MCP.

Sidecar mempunyai empat tugas:

1. simpan tindakan yang dimaksudkan sebelum memanggil sistem luaran;
2. benarkan hanya seorang pekerja menuntut tindakan itu;
3. ingat keadaan yang mencukupi untuk pulih selepas ranap; dan
4. semak sistem luaran apabila hasilnya tidak pasti.

Dalam MCP `2026-07-28`, MCP tidak mempunyai
sesi pada peringkat protokol, jadi kunci operasi ialah argumen alat biasa
yang disokong oleh keadaan aplikasi yang tahan lama. Corak yang sama juga berfungsi dengan versi
MCP terdahulu.

## Empat ID yang menyelesaikan masalah berbeza

Pengecam ini berkaitan, tetapi tidak boleh saling menggantikan:

| Pengecam | Perkara yang dikenal pasti | Kekal selepas percubaan semula? |
| --- | --- | --- |
| ID JSON-RPC | Satu permintaan dan respons | Tidak; gunakan ID permintaan baharu |
| ID Tugasan MCP | Satu tugasan yang berjalan lama | Ya; kekalkan untuk pengundian |
| Kunci operasi | Satu tindakan yang dimaksudkan | Ya; gunakan semula untuk tindakan itu |
| ID tiket | Hasil yang disimpan | Ya; pulangkan selepas pengesahan |

Pemberitahuan kemajuan dan konteks jejak membantu anda memerhatikan permintaan.
Pembatalan meminta kerja dihentikan. Tiada satu pun daripadanya menghalang tiket pendua.

## Bina pengawal

Cipta kunci operasi sebelum panggilan alat pertama dan simpan bersama
aliran kerja. Setiap percubaan untuk mencipta tiket yang sama menggunakan kunci yang sama:

```json
{
  "operation_key": "op-login-ticket-0001",
  "title": "Cannot sign in"
}
```

Tiket lain yang dimaksudkan mendapat kunci baharu. Dalam pengeluaran, jana nilai yang legap dan
sukar diteka dan bukannya memasukkan data pelanggan ke dalam kunci.

Berikut ialah takrif alat MCP yang dicadangkan untuk penyesuai di sekeliling pembantu.
Latihan di bawah memanggil kaedah Python biasa: ia tidak mendaftarkan takrif ini,
mengesahkan skema ini atau mendedahkan titik akhir wayar MCP.

```json
{
  "name": "create_support_ticket",
  "title": "Create support ticket",
  "description": "Creates or recovers one support ticket for an operation key.",
  "inputSchema": {
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "type": "object",
    "properties": {
      "operation_key": {
        "type": "string",
        "minLength": 16,
        "maxLength": 128,
        "description": "Stable key reused for the same intended action."
      },
      "title": {
        "type": "string",
        "minLength": 1,
        "maxLength": 200
      }
    },
    "required": ["operation_key", "title"],
    "additionalProperties": false
  },
  "outputSchema": {
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "type": "object",
    "properties": {
      "ticket_id": {
        "type": "string"
      },
      "operation_key": {
        "type": "string"
      },
      "status": {
        "type": "string",
        "const": "verified"
      }
    },
    "required": ["ticket_id", "operation_key", "status"],
    "additionalProperties": false
  }
}
```

Identiti pemanggil yang disahkan diperoleh daripada konteks pelayan, bukan daripada
input alat yang dibekalkan model. Hadkan setiap operasi yang disimpan kepada:

- pemanggil, penyewa atau akaun perkhidmatan itu;
- nama dan versi alat; dan
- cincangan input yang dinormalkan yang mentakrifkan tindakan luaran.

Cincangan input menjawab soalan mudah: "Adakah percubaan semula ini meminta
tiket yang sama?" Jika kunci itu sudah terikat pada tajuk lain, tolak panggilan tersebut.
Memulangkan hasil terdahulu untuk input yang berubah akan menyembunyikan ralat kontrak.

Simpan tuntutan itu dengan satu operasi pangkalan data atomik. "Atomik" bermaksud dua pekerja
tidak boleh kedua-duanya melihat rekod kosong dan menjadi pemilik. Kunci setempat proses
tidak mencukupi apabila tika pelayan lain boleh menerima percubaan semula.

Aliran kerja mencipta kunci apabila tindakan itu `planned`berlangsung. Contoh ini kemudian
mengekalkan keadaan berikut:

- `claimed`: seorang pekerja telah menempah operasi itu;
- `completed`: sistem tiket memulangkan hasil; dan
- `verified`: bacaan daripada sistem tiket mengesahkan hasil itu.

Ranap boleh menyebabkan keadaan yang disimpan kekal pada `claimed` walaupun tiket itu telah
dicipta. Anggap setiap tuntutan yang bukan terminal sebagai tidak pasti sehingga bukti luaran
menyelesaikannya. Jangan anggap bahawa `claimed` bermakna "tiada apa-apa berlaku."

## Pulih sebelum mencuba semula

Apabila panggilan alat gagal, tentukan perkara yang diketahui sebelum menghantar satu lagi operasi tulis
luaran:

```mermaid
flowchart TD
    A[Tool call failed] --> B{Before the external call?}
    B -- Yes --> C[Fix the cause; retry only when appropriate]
    B -- No or unsure --> D[Check the ticket system]
    D --> E{What was found?}
    E -- One match --> F[Verify and return it]
    E -- Proven absent --> G{Is another attempt safe?}
    G -- Yes --> H[Retry with the same key]
    G -- No --> I[Stop for review]
    E -- Unknown/conflict --> I
```

Pengesahan yang gagal sebelum API tiket dipanggil ialah kegagalan yang diketahui.
Jangan cuba semula input tidak sah yang sama: betulkannya dahulu. Jika pembetulan itu mengubah
tiket yang dimaksudkan, cipta kunci baharu untuk tindakan baharu itu.

Jika permintaan mungkin telah sampai ke sistem tiket, selaraskannya terlebih dahulu.
Penyelarasan bermaksud membandingkan tuntutan yang disimpan dengan rekod tiket
berautoriti. Pulangkan tiket sedia ada apabila tepat satu rekod sepadan ditemui.
Cuba semula hanya apabila ketiadaan tiket dapat dipastikan dan kontrak sistem hiliran
menjadikan percubaan lain selamat.

"Tidak ditemui" tidak semestinya muktamad. Penyedia dengan carian yang konsisten akhirnya
mungkin memerlukan penantian terhad dan satu lagi semakan. Jika sistem tidak dapat
dicari, memberikan hasil yang bercanggah atau tidak dapat menyahgandakan percubaan lain dengan selamat,
berhenti dan laporkan `outcome unknown`. Berhenti di sini kadangkala dipanggil
"gagal secara tertutup": aliran kerja enggan membuat tekaan.

## Bukti, Tugasan dan pembatalan

Respons alat menyatakan perkara yang dilaporkan oleh alat. Titik semak yang disimpan menyatakan perkara yang
direkodkan oleh aliran kerja. Bukti paling kukuh datang daripada sistem yang memiliki
hasil tersebut: dalam contoh ini, bacaan daripada sistem tiket yang menemui tepat satu
tiket yang sepadan.

Sesuaikan bukti dengan risiko. ID mesej penyedia mungkin memadai untuk
pemberitahuan berisiko rendah. Pembayaran, penggunaan dan tindakan yang memusnahkan data mungkin
memerlukan status penyedia, lejar atau bukti semakan manual.

Sambungan MCP Tasks melengkapi corak ini untuk kerja yang berjalan lama. ID Tugasan
membolehkan klien menyambung semula pengundian selepas terputus sambungan, tetapi ia tidak mengenal pasti
atau menyahgandakan tiket itu sendiri. Apabila Tasks digunakan, identitinya bersambung
seperti berikut:

```text
operation key -> Task ID -> ticket ID -> verification evidence
```

Pembatalan ialah kerjasama, bukan pengembalian. Tiket mungkin masih dicipta
selepas pembatalan diakui, jadi hasil yang tidak pasti masih perlu
diselaraskan.

## Pulih daripada setiap cara menunggu

Sidecar menjawab satu soalan: adakah operasi tulis saya berlaku? MCP 2026-07-28 memberi
klien tiga cara lain untuk menunggu kerja, dan setiap satunya gagal dengan cara berbeza. Tiada
satu pun menjawab soalan itu bagi pihak anda:

| Corak | Mekanisme MCP | Strim yang digunakannya | Pihak yang memulakannya | Perkara yang berlaku apabila gagal | Perkara yang dilakukan klien seterusnya | Makmal |
| --- | --- | --- | --- | --- | --- | --- |
| **Tanya lagi kemudian** | Sambungan Tasks, `io.modelcontextprotocol/tasks`: sambungan Beta yang anda pilih untuk digunakan, bukan protokol teras. Panggilan memulangkan ID tugasan untuk diundi dengan `tasks/get`. | Tiada strim yang dikekalkan terbuka. Setiap undian ialah permintaan tersendiri. | Klien mengisytiharkan sambungan itu. Pelayan menentukan, bagi setiap permintaan, sama ada hendak memulangkan tugasan. | Penulisan `tasks/cancel` diakui ketika tugasan masih `working`. | Kekalkan ID tugasan bersama kunci operasi. Selepas pembatalan, selaraskan sebelum menulis lagi. | [Makmal Tasks](../../05-AdvancedTopics/mcp-tasks/README.md#run-the-lab) |
| **Beritahu saya apabila katalog berubah** | Teras `subscriptions/listen`. | Strim respons jangka panjang bagi permintaan listen. | Klien, dengan menamakan jenis pemberitahuan yang dikehendakinya. | Strim berakhir tanpa hasil. Perubahan yang berlaku ketika strim terputus tidak dihantar semula. | Dengar sekali lagi dengan ID permintaan baharu, kemudian baca semula rekod yang anda perlukan. | [Makmal langganan](../../03-GettingStarted/19-subscriptions/README.md#handle-every-way-a-stream-ends) |
| **Beritahu saya perkembangan permintaan ini** | Teras `notifications/progress` bagi permintaan `progressToken`. | Strim respons permintaan itu. | Klien, dengan menghantar `progressToken`. Pelayan memilih sama ada hendak melaporkan. | Balasan hilang selepas operasi tulis dijalankan. | Hantar permintaan baharu dengan ID permintaan baharu dan **kunci operasi** yang sama. | [Makmal langganan](../../03-GettingStarted/19-subscriptions/README.md#retry-a-lost-write-without-duplicating-it) |

Asingkan kedua-dua lapisan:

- **Mekanisme protokol** menentukan permintaan, strim atau pemegang yang anda gunakan seterusnya.
  Balasan yang hilang tidak boleh disambung semula: "Strim respons yang terputus menyebabkan permintaan dalam penerbangan hilang; klien
  MESTI **menghantarnya semula** sebagai permintaan baharu dengan ID permintaan baharu
  " ([log perubahan](https://modelcontextprotocol.io/specification/2026-07-28/changelog#major-changes)).
  Untuk terus menerima perubahan selepas strim listen terputus, anda membuka strim baharu,
  dan ID tugasan membolehkan anda mengundi sekali lagi.
- **Pemulihan sidecar setempat** ialah amalan kejuruteraan: kunci operasi,
  tuntutan atomik, penyelarasan dengan sistem rekod dan berhenti apabila
  hasilnya tidak diketahui. Hanya lapisan ini menghalang percubaan semula daripada mencipta
  `T-0002`. Ia berjalan dalam kod anda, tanpa mengira tindakan protokol.

Jejak di bawah datang daripada pelaksanaan sebenar makmal melalui pengangkutan dalam memori, jadi
ia tidak menunjukkan gangguan rangkaian sebenar. Pelajaran penstriman masa nyata
[menunjukkan setiap satunya secara lengkap, bersama arahan untuk merakam dan menyemaknya.](../../05-AdvancedTopics/mcp-realtimestreaming/README.md#ask-again-later-tell-me-when-it-changes-or-tell-me-how-its-going)
Setiap petikan menunjukkan satu baris bagi setiap mesej, dengan
untuk klien ke pelayan, `->` untuk pelayan ke klien, `<-`
untuk balasan yang digugurkan oleh geganti ujian, dan `XX` untuk perkara yang `#` dilihat oleh aplikasi klien. Petikan ini mengetepikan
, metadata permintaan dan `jsonrpc`beberapa medan hasil; pelajaran itu menyenaraikan setiap perkara yang ditinggalkan.
Pengakuan pembatalan bukan pengembalian

### Daripada

tasks-ask-again-later.json [yang](../../../../05-AdvancedTopics/mcp-realtimestreaming/traces/tasks-ask-again-later.json),
menyembunyikan ID rawak: `<taskId>` Perkara yang ditunjukkannya

```text
alice -> {"id":3,"method":"tasks/cancel","params":{"taskId":"<taskId>"}}
alice <- {"id":3,"result":{"resultType":"complete"}}
alice -> {"id":4,"method":"tasks/get","params":{"taskId":"<taskId>"}}
alice <- {"id":4,"result":{"resultType":"complete","taskId":"<taskId>","status":"working","statusMessage":"Gathering sources.","pollIntervalMs":250}}
```

**pelayan mengakui pembatalan, dan undian seterusnya masih:** menunjukkan
. Spesifikasi `working`Tasks
[menyatakan status](https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#task-cancellation)
BOLEH "**kekal** atau menjadi status bukan terminal yang lain `working` (selepas pengakuan, dan)
BOLEH **akhirnya mencapai status terminal selain** jika kerja selesai sebelum pembatalan berkuat kuasa." Jika
`cancelled` kerja itu ialah penulisan tiket, anda masih perlu menyelaraskannya.
Perubahan yang terlepas tidak dihantar semula

### Daripada

subscriptions-catalog-changes.json [selepas strim listen](../../../../05-AdvancedTopics/mcp-realtimestreaming/traces/subscriptions-catalog-changes.json),
sambungan `A`terputus: `listen-1` Perkara yang ditunjukkannya

```text
writer -> {"id":1,"method":"tools/call","params":{"name":"add_task","arguments":{"title":"Missed during disconnect"}}}
B      -> {"id":"listen-2","method":"subscriptions/listen","params":{"notifications":{"resourceSubscriptions":["board://tasks"]}}}
B      <- {"method":"notifications/subscriptions/acknowledged","params":{"_meta":{"io.modelcontextprotocol/subscriptionId":"listen-2"},"notifications":{"resourceSubscriptions":["board://tasks"]}}}
B      -> {"id":1,"method":"resources/read","params":{"uri":"board://tasks"}}
B      <- {"id":1,"result":{"contents":[{"text":"{\"revision\": 1, \"tasks\": [\"Missed during disconnect\"]}"}],"resultType":"complete"}}
B      #  app sees no events before the graceful close
```

**strim baharu mempunyai ID dan pengakuan baharu, tetapi:** operasi tulis yang berlaku ketika tiada strim terbuka hanya muncul melalui bacaan.
Anggap pemberitahuan sebagai petunjuk untuk membaca sistem rekod, bukan sebagai log
perubahan.
Balasan yang hilang memerlukan kunci operasi yang sama

### Daripada

progress-request-status.json [apabila geganti ujian menggugurkan balasan kepada permintaan berkunci](../../../../05-AdvancedTopics/mcp-realtimestreaming/traces/progress-request-status.json),
Perkara yang ditunjukkannya `add_task`:

```text
C -> {"id":3,"method":"tools/call","params":{"name":"add_task","arguments":{"title":"Ship","operation_key":"op-ship-0001"}}}
C <- {"method":"notifications/resources/updated","params":{"_meta":{"io.modelcontextprotocol/subscriptionId":"listen-1"},"uri":"board://tasks"}}
C XX {"id":3,"result":{"content":[{"text":"Added task 3: Ship"}],"resultType":"complete"}}
C #  app sees MCPError -32001: Request 'tools/call' timed out
C -> {"method":"notifications/cancelled","params":{"requestId":3,"reason":"timed out after 1s"}}
C -> {"id":4,"method":"tools/call","params":{"name":"add_task","arguments":{"title":"Ship","operation_key":"op-ship-0001"}}}
C <- {"id":4,"result":{"content":[{"text":"Already applied: Added task 3: Ship"}],"resultType":"complete"}}
```

**inilah:** kisahnya dalam mesej MCP sebenar. Operasi tulis `T-0001` berjalan sebelum balasan hilang. Percubaan semula ialah permintaan baharu
ID 4 (dengan kunci) operasi yang sama, jadi pelayan memulangkan hasil asal dan bukannya menambah
tugasan kedua.
ialah kod tamat masa milik SDK Python sendiri, bukannya ralat spesifikasi. `-32001` Jalankan latihan suntikan kegagalan

## Contoh ini menggunakan dua fail SQLite: satu mewakili stor operasi dan satu lagi

mewakili sistem tiket luaran. Tiada transaksi yang merentasi
kedua-dua fail ini. Kegagalan disuntik selepas tiket disimpan tetapi sebelum
sidecar merekodkan penyelesaian.
Kaedah Python secara langsung menerima

sebagai pengganti bagi konteks pelayan yang disahkan. `caller_id` Jangan tambah
kepada skema input MCP yang dikawal model. `caller_id` Ramalkan hasilnya sebelum menjalankan ujian:
Laluan

Hasil selepas percubaan semula

| Bilangan tiket | Percubaan semula membuta tuli | Mencipta |
| --- | --- | --- |
| selepas kehilangan respons bagi | 1 `T-0002` tiket `T-0001` | 2 |
| Percubaan semula terkawal | Mencari dan memulangkan `T-0001` | 1 |

Pasang Python 3.13 dengan modul `sqlite3` standardnya. Dari akar repositori
jalankan:

```bash
cd 08-BestPractices/reliability-sidecars/python
python -m unittest discover -p "test_*.py" -v
```

Pada Windows, arahan yang sama berfungsi dalam PowerShell; jika perlu, gantikan
`python` dengan `py -3.13`. Arahan ini berakhir dengan `Ran 6 tests` dan `OK`.
Arahan ini mencipta fail SQLite sementara dan memadamkannya selepas ujian.

Jika Python tidak ditemui, pasang Python 3.13 dan buka semula terminal. Jika arahan
melaporkan `No module named 'sqlite3'`, gunakan pemasangan Python yang
menyertakan SQLite. Jika tiada ujian ditemui, pastikan direktori semasa anda ialah
`08-BestPractices/reliability-sidecars/python` dan jalankan semula arahan itu.

Enam ujian menunjukkan bahawa:

1. percubaan semula tanpa pengesahan menghasilkan pendua;
2. kehilangan respons diikuti dengan mula semula memulihkan satu tiket daripada tuntutan yang tahan lama;
3. percubaan semula yang disahkan menggunakan semula hasil yang disimpan;
4. input yang berubah atau bukti luaran yang bercanggah ditolak;
5. tuntutan sedia ada tanpa bukti luaran dihentikan dengan selamat; dan
6. tuntutan serentak membenarkan seorang pemilik tanpa mengundurkan hasil yang telah disahkan.

Buka contoh:

- [Pelaksanaan Python](../../../../08-BestPractices/reliability-sidecars/python/reliability_sidecar.py)
- [Ujian deterministik](../../../../08-BestPractices/reliability-sidecars/python/test_reliability_sidecar.py)

Jejaki `test_guarded_retry_reconciles_after_response_loss` dalam fail ujian:
kenal pasti tempat panggilan pertama kehilangan responsnya, tempat sidecar yang dimulakan semula
menggunakan semula kunci, serta penegasan untuk bilangan tiket dan keadaan akhir. Bandingkan
dengan `test_naive_retry_repeats_a_committed_effect`. Kemudian terangkan sebab kunci
baharu untuk tindakan yang sama akan menggagalkan perlindungan itu.

Semak penjelasan anda: panggilan pertama meninggalkan rekod `claimed` yang tahan lama
selepas tiket dicipta. Sidecar yang dimulakan semula mencari tiket menggunakan
kunci yang sama, memulangkan `T-0001`, dan merekodkan `verified`; bilangan tiket kekal
satu. Kunci baharu menandakan operasi yang berbeza dan tidak dapat memulihkan tuntutan itu.

Sekarang jejaki `test_existing_claim_without_evidence_does_not_repeat_effect` dan
`test_same_key_with_different_input_is_rejected`. Bagi setiap satu, catatkan
keadaan yang disimpan atau input yang berubah, pengecualian yang dicetuskan, dan sama ada tiket kedua
dicipta. Bandingkan catatan anda dengan penegasan: tuntutan yang tidak pasti
mencetuskan `OperationInProgress`, input yang berubah mencetuskan `OperationKeyConflict`,
dan kedua-dua kes tidak membenarkan penciptaan tiket lain. Ujian konflik juga
memastikan bahawa bukti luaran yang tidak sepadan mencetuskan `ReconciliationConflict`.

Akhir sekali, lakarkan cara operasi tulis anda sendiri boleh mencari rekod
destinasi menggunakan kunci operasi. Jika destinasi tidak dapat memastikan sama ada ia
telah melaksanakan tindakan itu, terangkan cara anda akan memaklumkan hasil yang tidak pasti kepada
operator dan bukannya membuat tekaan.

Contoh ini sengaja tidak menyertakan pajakan tuntutan lapuk. Dasar pengambilalihan
untuk persekitaran produksi memerlukan pajakan terhad, pemindahan pemilikan secara atomik dan satu lagi semakan luaran
sebelum pelaksanaan.

## Pelaksanaan komuniti pilihan

Agent Enhancer Utilities ialah salah satu pelaksanaan komuniti bagi corak
peringkat aplikasi ini. Perancangnya memilih pendekatan pemulihan, manakala
titik semaknya merekodkan keadaan tuntutan dan hasil yang tidak pasti. Alat domain atau pelayan MCP
tetap melaksanakan dan mengesahkan tindakan sebenar. Perkhidmatan ini bukan sebahagian
daripada spesifikasi MCP dan tidak diperlukan untuk pelajaran ini.

| Konsep pelajaran | Komponen Agent Enhancer | Had penting |
| --- | --- | --- |
| Pelan pemulihan | `workflow-guard-planner` | Tidak memanggil alat domain |
| Tuntutan dan pemulihan | `workflow-checkpoint` | `external_proof` kekal `false` |
| Ulangan tepat sidecar | `lab.invoke_tool` | Menggunakan kunci idempotensi yang berasingan |
| Sahkan tindakan sebenar | Carian destinasi/bacaan semula | Dikendalikan oleh MCP domain |

Untuk percubaan semula tepat bagi satu panggilan sidecar, `lab.invoke_tool` menerima kunci luaran
`idempotency_key`. Kunci itu mengenal pasti pemanggilan sidecar; ia bukan
kunci perniagaan `operation_key` yang digunakan untuk tiket.

Kontrak awam bertanda dan contoh rangkaian pilihan tersedia
di sini:

- [Kontrak Reliability Sidecar v1](https://github.com/artiehinz/Agent-Enhancer-Utilities/blob/v1.6.0/docs/RELIABILITY_SIDECAR_CONTRACT_V1.md)
- [Contoh perancang dan domain olok-olok](https://github.com/artiehinz/Agent-Enhancer-Utilities/tree/v1.6.0/examples/reliability-sidecar)

Pautan ini menggambarkan corak aplikasi. Pautan ini tidak mendakwa bahawa
perkhidmatan terhos mematuhi MCP `2026-07-28`, dan keadaan titik semak tidak pernah dikira
sebagai bukti luaran bagi tiket.

## Senarai semak produksi

- [ ] Cipta dan simpan kunci operasi sebelum percubaan luaran pertama.
- [ ] Ikat kunci itu pada pemanggil, versi alat dan cincangan input yang dinormalkan.
- [ ] Tolak input yang berubah di bawah kunci sedia ada.
- [ ] Benarkan seorang pemilik melalui operasi stor bersama yang atomik.
- [ ] Majukan kunci itu kepada penyedia hiliran apabila penyedia menyokong idempotensi.
- [ ] Selaraskan hasil yang tidak pasti sebelum melakukan penulisan lain.
- [ ] Simpan hasil yang disahkan dan bukti sepanjang tempoh percubaan semula.
- [ ] Hentikan proses untuk semakan apabila hasil luaran tidak dapat dipastikan dengan selamat.

## Ringkasan dan langkah seterusnya

Tamat masa menyebabkan hasil penulisan tidak diketahui. Kekalkan kunci operasi yang sama,
sahkan rekod destinasi dan hentikan proses jika bukti tiada atau
bercanggah. Contoh setempat ini menunjukkan pemulihan aplikasi, bukan titik akhir MCP
atau pelaksanaan produksi yang lengkap.

Sebelumnya: [Amalan terbaik pembangunan MCP](../README.md).
Seterusnya: [Kajian kes](../../09-CaseStudy/README.md).

## Rujukan

- [Spesifikasi MCP `2026-07-28`](https://modelcontextprotocol.io/specification/2026-07-28)
- [MCP `2026-07-28` panduan alat](https://modelcontextprotocol.io/specification/2026-07-28/server/tools)
- [Sambungan MCP Tasks](https://modelcontextprotocol.io/extensions/tasks/overview)
- [MCP `2026-07-28` langganan](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/subscriptions)
- [MCP `2026-07-28` pembatalan](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/cancellation)
- [MCP `2026-07-28` log perubahan](https://modelcontextprotocol.io/specification/2026-07-28/changelog)
- [Spesifikasi JSON-RPC 2.0](https://www.jsonrpc.org/specification)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan perkhidmatan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Walaupun kami berusaha untuk ketepatan, sila ambil maklum bahawa terjemahan automatik mungkin mengandungi kesilapan atau ketidaktepatan. Dokumen asal dalam bahasa asalnya harus dianggap sebagai sumber yang sahih. Untuk maklumat penting, terjemahan oleh manusia profesional adalah disyorkan. Kami tidak bertanggungjawab terhadap sebarang salah faham atau salah tafsir yang timbul daripada penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->