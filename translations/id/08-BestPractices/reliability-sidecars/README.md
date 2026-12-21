# Percobaan ulang yang aman untuk alat MCP: Pola sidecar keandalan

Respons yang tidak diterima bukan berarti tindakan tidak terjadi. Sebuah alat tiket dukungan
dapat membuat tiket `T-0001` lalu kehilangan koneksi sebelum klien menerima
hasilnya. Jika klien mencoba lagi tanpa pemeriksaan, alat itu mungkin membuat `T-0002`.

Pelajaran ini menunjukkan cara mengenali hasil yang tidak pasti tersebut, mempertahankan satu
identitas stabil untuk tindakan yang dimaksud, dan memeriksa sistem tiket sebelum mencoba
lagi. Latihan Python yang menyertai pelajaran ini berjalan secara lokal dengan pustaka standar
dan SQLite.

> Pelajaran ini mengacu pada [spesifikasi MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Tingkat:** Menengah. **Durasi:** 60–120 menit, tidak termasuk penyiapan dan unduhan.
Cabang opsional ini mengikuti [praktik terbaik pengembangan MCP](../README.md);
menyelesaikan pencarian dokumennya terlebih dahulu. Anda sebaiknya terbiasa membaca Python,
menjalankan perintah, serta mengenali alat MCP dan objek JSON. Anda tidak memerlukan akun cloud
atau kunci API model.

## Tujuan pembelajaran

Setelah pelajaran ini, Anda akan mampu:

- Menjelaskan mengapa respons yang hilang tidak membuktikan bahwa operasi tulis gagal.
- Membedakan kunci operasi dari ID permintaan, tugas, atau tiket.
- Menggunakan pengujian yang disediakan untuk membandingkan percobaan ulang tanpa pemeriksaan dengan percobaan ulang yang terlindungi.
- Memutuskan kapan harus mencocokkan hasil dan kapan harus berhenti alih-alih mencoba lagi.
- Membedakan pemulihan protokol untuk tugas, langganan, dan progres dari
  pemulihan sidecar Anda sendiri.

## Mengapa waktu tunggu habis berarti "hasil tidak diketahui"

Misalkan klien memanggil `create_support_ticket` dengan kunci operasi
`op-login-ticket-0001`. Kunci operasi adalah pengenal stabil untuk satu
tindakan yang dimaksud, digunakan kembali jika tindakan tersebut harus dicoba lagi:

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

Koneksi gagal setelah tiket disimpan, tetapi sebelum hasilnya diterima.
Klien hanya tahu bahwa balasannya tidak diterima. Klien tidak tahu apakah
tiketnya tidak ada. Dengan menggunakan kembali kunci operasi, alat dapat menemukan dan mengembalikan
`T-0001` alih-alih membuat `T-0002`.

## Fungsi sidecar keandalan

Sidecar keandalan adalah kode aplikasi yang menyimpan status pemulihan di sekitar
alat. Sidecar bisa berupa pustaka, middleware, layanan berbasis basis data, atau sekadar
bagian dari implementasi alat. Sidecar tidak harus berupa proses terpisah,
dan bukan fitur protokol MCP.

Sidecar memiliki empat tugas:

1. menyimpan tindakan yang dimaksud sebelum memanggil sistem eksternal;
2. mengizinkan hanya satu pekerja untuk mengklaim tindakan tersebut;
3. mengingat status yang cukup untuk pulih setelah terjadi kerusakan; dan
4. memeriksa sistem eksternal saat hasilnya tidak pasti.

Di MCP `2026-07-28`, MCP tidak memiliki sesi pada
tingkat protokol, jadi kunci operasi adalah argumen alat biasa yang didukung oleh status aplikasi persisten. Pola yang sama juga berfungsi dengan versi
MCP yang lebih lama.
Empat ID untuk masalah yang berbeda

## Empat ID untuk masalah yang berbeda

Pengenal-pengenal ini berkaitan, tetapi tidak dapat saling menggantikan:

| Pengenal | Yang diidentifikasi | Tetap berlaku saat mencoba lagi? |
| --- | --- | --- |
| ID JSON-RPC | Satu permintaan dan respons | Tidak; gunakan ID permintaan baru |
| ID Tugas MCP | Satu tugas yang berjalan lama | Ya; gunakan untuk polling |
| Kunci operasi | Satu tindakan yang dimaksud | Ya; gunakan kembali untuk tindakan itu |
| ID tiket | Hasil yang disimpan | Ya; kembalikan setelah diverifikasi |

Notifikasi progres dan konteks pelacakan membantu Anda mengamati permintaan.
Pembatalan meminta pekerjaan untuk berhenti. Tak satu pun mencegah tiket duplikat.

## Bangun mekanisme pengaman

Buat kunci operasi sebelum pemanggilan alat pertama dan simpan bersama
alur kerja. Setiap upaya membuat tiket yang sama menggunakan kunci yang sama:

```json
{
  "operation_key": "op-login-ticket-0001",
  "title": "Cannot sign in"
}
```

Tiket lain yang dimaksudkan mendapat kunci baru. Dalam produksi, buat nilai buram
yang sulit ditebak, alih-alih memasukkan data pelanggan ke dalam kunci.

Berikut definisi alat MCP yang diusulkan untuk adaptor di sekitar helper.
Latihan di bawah ini memanggil metode Python biasa: latihan ini tidak mendaftarkan definisi ini,
memvalidasi skema tersebut, atau menyediakan endpoint wire MCP.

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

Identitas pemanggil yang diautentikasi berasal dari konteks server, bukan dari
masukan alat yang diberikan model. Cakup setiap operasi tersimpan untuk:

- pemanggil, tenant, atau akun layanan tersebut;
- nama dan versi alat; dan
- hash masukan yang dinormalisasi dan menentukan tindakan eksternal.

Hash masukan menjawab pertanyaan sederhana: "Apakah percobaan ulang ini meminta
tiket yang sama?" Jika kunci tersebut sudah terkait dengan judul lain, tolak pemanggilan.
Mengembalikan hasil sebelumnya untuk masukan yang berubah akan menyembunyikan kesalahan kontrak.

Simpan klaim dengan satu operasi basis data atomik. "Atomik" berarti dua pekerja
tidak dapat sama-sama melihat rekaman kosong lalu menjadi pemiliknya. Kunci lokal proses
tidak cukup ketika instans server lain dapat menerima percobaan ulang.

Alur kerja membuat kunci saat tindakan `planned`tersebut sedang
dilakukan. Contoh ini kemudian

- `claimed`menyimpan status berikut:
- `completed`: satu pekerja telah mencadangkan operasi;
- `verified`: sistem tiket mengembalikan hasil; dan

: pembacaan dari sistem tiket mengonfirmasi hasil tersebut. `claimed` Kerusakan dapat membuat status tersimpan tetap pada
meskipun tiket sudah
dibuat. Perlakukan setiap klaim nonterminal sebagai tidak pasti sampai ada bukti eksternal `claimed` yang memastikan hasilnya. Jangan berasumsi bahwa

## berarti "tidak terjadi apa-apa."

Pulihkan sebelum mencoba lagi
Saat pemanggilan alat gagal, tentukan apa yang diketahui sebelum mengirim operasi tulis eksternal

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

lain:
Validasi yang gagal sebelum API tiket dipanggil adalah kegagalan yang sudah diketahui.
Jangan coba lagi dengan masukan tidak valid yang sama: perbaiki dahulu. Jika perbaikan mengubah

tiket yang dimaksud, buat kunci baru untuk tindakan baru tersebut.
Jika permintaan mungkin telah mencapai sistem tiket, cocokkan hasilnya terlebih dahulu.
Pencocokan berarti membandingkan klaim tersimpan dengan rekaman tiket
otoritatif. Kembalikan tiket yang sudah ada jika ditemukan tepat satu rekaman yang cocok.
Coba lagi hanya jika tiket dipastikan tidak ada dan kontrak sistem hilir

menjadikan upaya lain aman.
"Tidak ditemukan" tidak selalu memastikan tiket memang tidak ada. Penyedia dengan pencarian yang konsistensinya eventual
mungkin memerlukan waktu tunggu terbatas dan pemeriksaan ulang. Jika sistem tidak dapat
dicari, memberikan hasil yang bertentangan, atau tidak dapat mendeduplikasi upaya lain dengan aman, `outcome unknown`berhenti dan laporkan
. Berhenti di sini terkadang disebut

## "gagal secara tertutup": alur kerja menolak untuk menebak.

Bukti, Tugas, dan pembatalan
Respons alat menyatakan apa yang dilaporkan alat. Titik pemeriksaan tersimpan menyatakan apa yang
dicatat alur kerja. Bukti terkuat berasal dari sistem yang memiliki
hasil tersebut: dalam contoh ini, pembacaan dari sistem tiket yang menemukan tepat satu

tiket yang cocok.
Sesuaikan bukti dengan risikonya. ID pesan penyedia mungkin cukup untuk
notifikasi berisiko rendah. Pembayaran, deployment, dan tindakan destruktif mungkin

memerlukan status penyedia, buku besar, atau bukti peninjauan manual.
Ekstensi MCP Tasks melengkapi pola ini untuk pekerjaan yang berjalan lama. ID
Tugas memungkinkan klien melanjutkan polling setelah koneksi terputus, tetapi tidak mengidentifikasi
atau mendeduplikasi tiket itu sendiri. Jika Tasks digunakan, identitasnya terhubung

```text
operation key -> Task ID -> ticket ID -> verification evidence
```

seperti ini:
Pembatalan bersifat kooperatif, bukan pengembalian keadaan. Tiket mungkin tetap dibuat
setelah pembatalan dikonfirmasi, jadi hasil yang tidak pasti tetap perlu

## dicocokkan.

Pulih dari setiap cara menunggu
Sidecar menjawab satu pertanyaan: apakah operasi tulis saya terjadi? MCP 2026-07-28 memberi
klien tiga cara lain untuk menunggu pekerjaan, dan masing-masing gagal dengan cara berbeda. Tak satu pun

| menjawab pertanyaan itu untuk Anda: | Pola | Mekanisme MCP | Aliran yang digunakan | Pihak yang memulai | Yang terjadi saat gagal | Tindakan klien selanjutnya |
| --- | --- | --- | --- | --- | --- | --- |
| **Praktik** | Minta lagi nanti `io.modelcontextprotocol/tasks`Ekstensi Tasks, `tasks/get`. | : ekstensi Beta yang Anda pilih untuk digunakan, bukan protokol inti. Pemanggilan mengembalikan ID tugas untuk dipoll dengan | Tidak ada aliran yang dibiarkan terbuka. Setiap polling adalah permintaan tersendiri. | Klien menyatakan ekstensi tersebut. Server memutuskan, untuk setiap permintaan, apakah akan mengembalikan tugas. `tasks/cancel` Sebuah `working`. | diakui saat tugas masih | [Simpan ID tugas bersama kunci operasi. Setelah pembatalan, cocokkan hasilnya sebelum melakukan operasi tulis lagi.](../../05-AdvancedTopics/mcp-tasks/README.md#run-the-lab) |
| **Praktik Tasks** | Beri tahu saya saat katalog berubah `subscriptions/listen`. | Inti | Aliran respons berumur panjang dari permintaan listen. | Klien, dengan menyebutkan jenis notifikasi yang diinginkan. | Aliran berakhir tanpa hasil. Perubahan yang terjadi saat aliran terputus tidak diputar ulang. | [Listen lagi dengan ID permintaan baru, lalu baca ulang rekaman yang menjadi acuan Anda.](../../03-GettingStarted/19-subscriptions/README.md#handle-every-way-a-stream-ends) |
| **Praktik langganan** | Beri tahu saya progres permintaan ini `notifications/progress` Inti `progressToken`. | untuk permintaan tersebut | Aliran respons permintaan tersebut. `progressToken`Klien, dengan mengirimkan | . Server memilih apakah akan melaporkan. | Balasan hilang setelah operasi tulis dijalankan. **Kirim permintaan baru dengan ID permintaan baru dan** kunci operasi yang | [sama.](../../03-GettingStarted/19-subscriptions/README.md#retry-a-lost-write-without-duplicating-it) |

Praktik langganan

- **Pisahkan kedua lapisan ini:** Mekanisme protokol
  menentukan permintaan, aliran, atau pegangan yang digunakan berikutnya.
  Balasan yang hilang tidak dapat dilanjutkan: "Aliran respons yang terputus menghilangkan **permintaan yang sedang berlangsung; klien** WAJIB
  mengirimkannya kembali sebagai permintaan baru dengan ID permintaan baru" ([catatan perubahan](https://modelcontextprotocol.io/specification/2026-07-28/changelog#major-changes)).
  Untuk terus menerima perubahan setelah aliran listen terputus, Anda membuka aliran baru,
  dan ID tugas memungkinkan Anda melakukan polling lagi.
- **Pemulihan sidecar lokal** adalah praktik rekayasa: kunci operasi,
  klaim atomik, pencocokan dengan sistem pencatat resmi, dan berhenti saat
  hasilnya tidak diketahui. Hanya lapisan ini yang mencegah percobaan ulang membuat
  `T-0002`. Lapisan ini berjalan di kode Anda, apa pun yang dilakukan protokol.

Jejak di bawah ini berasal dari pelaksanaan nyata praktik lab melalui transport dalam memori, jadi
jejak tersebut tidak menunjukkan koneksi jaringan yang benar-benar terputus. Pelajaran tentang
[streaming waktu nyata](../../05-AdvancedTopics/mcp-realtimestreaming/README.md#ask-again-later-tell-me-when-it-changes-or-tell-me-how-its-going)
menampilkan masing-masing jejak secara lengkap, beserta perintah untuk merekam dan memeriksanya.
Setiap cuplikan menampilkan satu baris per pesan, dengan `->` untuk arah klien ke server, `<-`
untuk arah server ke klien, `XX` untuk balasan yang dibuang oleh relai pengujian, dan `#` untuk hal yang
dilihat aplikasi klien. Cuplikan tidak menyertakan `jsonrpc`, metadata permintaan, dan
beberapa kolom hasil; pelajaran tersebut mencantumkan semua yang dihilangkan.

### Konfirmasi pembatalan bukanlah pengembalian keadaan

Dari [tasks-ask-again-later.json](../../../../05-AdvancedTopics/mcp-realtimestreaming/traces/tasks-ask-again-later.json),
yang `<taskId>` menyamarkan ID acak:

```text
alice -> {"id":3,"method":"tasks/cancel","params":{"taskId":"<taskId>"}}
alice <- {"id":3,"result":{"resultType":"complete"}}
alice -> {"id":4,"method":"tasks/get","params":{"taskId":"<taskId>"}}
alice <- {"id":4,"result":{"resultType":"complete","taskId":"<taskId>","status":"working","statusMessage":"Gathering sources.","pollIntervalMs":250}}
```

**Yang ditunjukkan:** server mengonfirmasi pembatalan, tetapi polling berikutnya tetap
menampilkan `working`. Spesifikasi
[Tasks](https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#task-cancellation)
menyatakan bahwa status "**DAPAT** tetap `working` (atau berupa status nonterminal lainnya)
setelah konfirmasi, dan **DAPAT** pada akhirnya mencapai status terminal selain
`cancelled` jika pekerjaan selesai sebelum pembatalan berlaku." Jika
pekerjaan tersebut berupa penulisan tiket, Anda tetap perlu mencocokkan hasilnya.

### Perubahan yang terlewat tidak diputar ulang

Dari [subscriptions-catalog-changes.json](../../../../05-AdvancedTopics/mcp-realtimestreaming/traces/subscriptions-catalog-changes.json),
setelah koneksi `A`aliran listen `listen-1` terputus:

```text
writer -> {"id":1,"method":"tools/call","params":{"name":"add_task","arguments":{"title":"Missed during disconnect"}}}
B      -> {"id":"listen-2","method":"subscriptions/listen","params":{"notifications":{"resourceSubscriptions":["board://tasks"]}}}
B      <- {"method":"notifications/subscriptions/acknowledged","params":{"_meta":{"io.modelcontextprotocol/subscriptionId":"listen-2"},"notifications":{"resourceSubscriptions":["board://tasks"]}}}
B      -> {"id":1,"method":"resources/read","params":{"uri":"board://tasks"}}
B      <- {"id":1,"result":{"contents":[{"text":"{\"revision\": 1, \"tasks\": [\"Missed during disconnect\"]}"}],"resultType":"complete"}}
B      #  app sees no events before the graceful close
```

**Yang ditunjukkan:** aliran baru memiliki ID baru dan konfirmasi baru, tetapi
operasi tulis yang terjadi saat tidak ada aliran terbuka hanya diketahui melalui pembacaan.
Perlakukan notifikasi sebagai petunjuk untuk membaca sistem pencatat resmi, bukan sebagai
log perubahan.

### Balasan yang hilang memerlukan kunci operasi yang sama

Dari [progress-request-status.json](../../../../05-AdvancedTopics/mcp-realtimestreaming/traces/progress-request-status.json),
saat relai pengujian membuang balasan untuk permintaan berkunci `add_task`:

```text
C -> {"id":3,"method":"tools/call","params":{"name":"add_task","arguments":{"title":"Ship","operation_key":"op-ship-0001"}}}
C <- {"method":"notifications/resources/updated","params":{"_meta":{"io.modelcontextprotocol/subscriptionId":"listen-1"},"uri":"board://tasks"}}
C XX {"id":3,"result":{"content":[{"text":"Added task 3: Ship"}],"resultType":"complete"}}
C #  app sees MCPError -32001: Request 'tools/call' timed out
C -> {"method":"notifications/cancelled","params":{"requestId":3,"reason":"timed out after 1s"}}
C -> {"id":4,"method":"tools/call","params":{"name":"add_task","arguments":{"title":"Ship","operation_key":"op-ship-0001"}}}
C <- {"id":4,"result":{"content":[{"text":"Already applied: Added task 3: Ship"}],"resultType":"complete"}}
```

**Yang ditunjukkan:** ini adalah cerita `T-0001` dalam pesan MCP nyata. Operasi tulis
dijalankan sebelum balasannya hilang. Percobaan ulang adalah permintaan baru dengan (ID) 4
serta kunci operasi yang sama, sehingga server mengembalikan hasil awal alih-alih menambahkan
tugas kedua. `-32001` adalah kode waktu habis milik Python SDK sendiri, bukan kesalahan spesifikasi.

## Jalankan latihan injeksi kegagalan

Contoh ini menggunakan dua berkas SQLite: satu mewakili penyimpanan operasi dan
yang lain mewakili sistem tiket eksternal. Tidak ada transaksi yang mencakup
kedua berkas. Kegagalan disuntikkan setelah tiket tersimpan, tetapi sebelum
sidecar mencatat penyelesaian.

Metode Python langsung menerima `caller_id` sebagai pengganti konteks server yang diautentikasi. Jangan tambahkan
ke dalam skema masukan MCP yang dikendalikan model `caller_id` .
Prediksi hasilnya sebelum menjalankan pengujian:

Jalur

| Hasil setelah mencoba lagi | Jumlah tiket | Percobaan ulang tanpa pemeriksaan |
| --- | --- | --- |
| Membuat | setelah kehilangan respons untuk `T-0002` setelah respons hilang untuk `T-0001` | 2 |
| Percobaan ulang terlindungi | Menemukan dan mengembalikan `T-0001` | 1 |

Instal Python 3.13 dengan `sqlite3` modul standarnya. Dari
direktori root repositori, jalankan:

```bash
cd 08-BestPractices/reliability-sidecars/python
python -m unittest discover -p "test_*.py" -v
```

Di Windows, perintah yang sama dapat dijalankan di PowerShell; jika perlu, ganti
`python` dengan `py -3.13`. Perintah ini berakhir dengan `Ran 6 tests` dan `OK`.
Perintah ini membuat file SQLite sementara dan menghapusnya setelah pengujian.

Jika Python tidak ditemukan, instal Python 3.13 lalu buka kembali terminal. Jika perintah
melaporkan `No module named 'sqlite3'`, gunakan instalasi Python yang
menyertakan SQLite. Jika tidak ada pengujian yang ditemukan, periksa apakah direktori saat ini adalah
`08-BestPractices/reliability-sidecars/python` dan jalankan kembali perintah.

Enam pengujian menunjukkan bahwa:

1. percobaan ulang tanpa pemeriksaan membuat duplikat;
2. kehilangan respons ditambah restart memulihkan satu tiket dari klaim yang persisten;
3. percobaan ulang yang terverifikasi menggunakan kembali hasil yang tersimpan;
4. masukan yang berubah atau bukti eksternal yang bertentangan ditolak;
5. klaim yang sudah ada tanpa bukti eksternal dihentikan dengan aman; dan
6. klaim serentak hanya mengizinkan satu pemilik tanpa memundurkan hasil yang telah diverifikasi.

Buka contoh:

- [Implementasi Python](../../../../08-BestPractices/reliability-sidecars/python/reliability_sidecar.py)
- [Pengujian deterministik](../../../../08-BestPractices/reliability-sidecars/python/test_reliability_sidecar.py)

Telusuri `test_guarded_retry_reconciles_after_response_loss` di file pengujian:
identifikasi bagian saat panggilan pertama kehilangan responsnya, bagian saat sidecar yang dijalankan ulang
menggunakan kembali kuncinya, serta pernyataan untuk jumlah tiket dan status akhir. Bandingkan
dengan `test_naive_retry_repeats_a_committed_effect`. Lalu jelaskan mengapa kunci baru
untuk tindakan yang sama akan menggagalkan perlindungan tersebut.

Periksa penjelasan Anda: panggilan pertama meninggalkan catatan `claimed` yang persisten
setelah tiket dibuat. Sidecar yang dijalankan ulang menemukan tiket menggunakan
kunci yang sama, mengembalikan `T-0001`, dan mencatat `verified`; jumlah tiket tetap
satu. Kunci baru mengidentifikasi operasi yang berbeda dan tidak dapat memulihkan klaim tersebut.

Sekarang telusuri `test_existing_claim_without_evidence_does_not_repeat_effect` dan
`test_same_key_with_different_input_is_rejected`. Untuk masing-masing, catat
status tersimpan atau masukan yang berubah, pengecualian yang muncul, dan apakah tiket kedua
dibuat. Bandingkan catatan Anda dengan pernyataannya: klaim yang tidak pasti
memunculkan `OperationInProgress`, masukan yang berubah memunculkan `OperationKeyConflict`,
dan tidak satu pun dari kedua kasus tersebut membenarkan pembuatan tiket lain. Pengujian konflik juga
memastikan bahwa bukti eksternal yang tidak cocok memunculkan `ReconciliationConflict`.

Terakhir, buat sketsa tentang bagaimana operasi tulis Anda sendiri dapat mencari catatan
tujuan berdasarkan kunci operasi. Jika tujuan tidak dapat memastikan apakah tindakan telah
dilakukan, jelaskan bagaimana Anda akan menyampaikan hasil yang tidak pasti kepada
operator, alih-alih menebak.

Contoh ini sengaja tidak menyertakan lease untuk klaim yang kedaluwarsa. Kebijakan pengambilalihan
untuk produksi memerlukan lease dengan batas waktu, transfer kepemilikan atomik, dan pemeriksaan eksternal
lain sebelum eksekusi.

## Implementasi komunitas opsional

Agent Enhancer Utilities adalah salah satu implementasi komunitas dari pola
tingkat aplikasi ini. Perencananya memilih pendekatan pemulihan, sedangkan checkpoint-nya mencatat status klaim dan hasil yang tidak pasti. Alat domain atau server MCP
tetap melakukan dan memverifikasi tindakan yang sebenarnya. Layanan ini bukan bagian
dari spesifikasi MCP dan tidak diperlukan untuk pelajaran ini.
Pola ini bukan bagian dari spesifikasi MCP dan tidak diperlukan untuk pelajaran ini.

| Konsep pelajaran | Komponen Agent Enhancer | Batasan penting |
| --- | --- | --- |
| Rencana pemulihan | `workflow-guard-planner` | Tidak memanggil alat domain |
| Klaim dan pemulihan | `workflow-checkpoint` | `external_proof` tetap `false` |
| Pemutaran ulang sidecar secara persis | `lab.invoke_tool` | Menggunakan kunci idempotensi yang terpisah |
| Verifikasi tindakan yang sebenarnya | pencarian di tujuan/pembacaan ulang | Dikelola oleh MCP domain |

Untuk percobaan ulang persis atas satu panggilan sidecar, `lab.invoke_tool` menerima kunci luar
`idempotency_key`. Kunci tersebut mengidentifikasi pemanggilan sidecar; kunci itu bukan
kunci idempotensi bisnis `operation_key` yang digunakan untuk tiket.

Kontrak publik yang diberi tag dan contoh jaringan opsional tersedia
di sini:

- [Kontrak Reliability Sidecar v1](https://github.com/artiehinz/Agent-Enhancer-Utilities/blob/v1.6.0/docs/RELIABILITY_SIDECAR_CONTRACT_V1.md)
- [Contoh planner dan domain tiruan](https://github.com/artiehinz/Agent-Enhancer-Utilities/tree/v1.6.0/examples/reliability-sidecar)

Tautan ini menggambarkan pola aplikasi. Tautan tersebut tidak menyatakan bahwa
layanan yang dihosting sesuai dengan MCP `2026-07-28`, dan status checkpoint tidak pernah dianggap
sebagai bukti eksternal atas tiket.

## Daftar periksa produksi

- [ ] Buat dan simpan kunci operasi sebelum percobaan eksternal pertama.
- [ ] Ikat kunci dengan pemanggil, versi alat, dan hash masukan yang dinormalisasi.
- [ ] Tolak masukan yang berubah jika menggunakan kunci yang sudah ada.
- [ ] Tetapkan satu pemilik melalui operasi penyimpanan bersama yang atomik.
- [ ] Teruskan kunci ke penyedia hilir jika penyedia tersebut mendukung idempotensi.
- [ ] Rekonsiliasi hasil yang tidak pasti sebelum melakukan penulisan lain.
- [ ] Simpan hasil terverifikasi dan bukti selama seluruh jangka waktu percobaan ulang.
- [ ] Hentikan proses untuk ditinjau jika hasil eksternal tidak dapat dipastikan dengan aman.

## Ringkasan dan langkah selanjutnya

Batas waktu habis membuat hasil penulisan tidak diketahui. Pertahankan kunci operasi yang sama,
verifikasi catatan tujuan, dan hentikan proses jika bukti tidak ada atau
bertentangan. Contoh lokal menunjukkan pemulihan di tingkat aplikasi, bukan endpoint MCP
atau implementasi produksi yang lengkap.

Sebelumnya: [Praktik terbaik pengembangan MCP](../README.md).
Berikutnya: [Studi kasus](../../09-CaseStudy/README.md).

## Referensi

- [Spesifikasi MCP `2026-07-28`](https://modelcontextprotocol.io/specification/2026-07-28)
- [Panduan `2026-07-28` alat MCP](https://modelcontextprotocol.io/specification/2026-07-28/server/tools)
- [Ekstensi MCP Tasks](https://modelcontextprotocol.io/extensions/tasks/overview)
- [Langganan `2026-07-28` MCP](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/subscriptions)
- [Pembatalan `2026-07-28` MCP](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/cancellation)
- [Catatan perubahan `2026-07-28` MCP](https://modelcontextprotocol.io/specification/2026-07-28/changelog)
- [Spesifikasi JSON-RPC 2.0](https://www.jsonrpc.org/specification)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan layanan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Meskipun kami berupaya untuk mencapai akurasi, harap diketahui bahwa terjemahan otomatis mungkin mengandung kesalahan atau ketidakakuratan. Dokumen asli dalam bahasa aslinya harus dianggap sebagai sumber yang sah. Untuk informasi penting, disarankan menggunakan terjemahan profesional oleh manusia. Kami tidak bertanggung jawab atas kesalahpahaman atau penafsiran yang keliru yang timbul dari penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->