# Langganan dan peristiwa perubahan

Pelajaran ini ditujukan untuk [spesifikasi MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Pelajari cara menerima pemberitahuan perubahan alih-alih terus melakukan polling. Klien membuka
`subscriptions/listen` aliran, menyatakan perubahan mana yang ingin dipantau, lalu mengambil ulang
data hanya ketika server melaporkan perubahan. Anda juga akan mempelajari tindakan yang perlu dilakukan ketika
aliran berakhir, karena peristiwa yang terlewat tidak pernah diputar ulang.

Anggap langganan seperti pemberitahuan pengiriman. Anda tidak terus-menerus memeriksa
depan pintu. Anda menunggu pesan, lalu mengambil paketnya. Jika
ponsel Anda mati, periksa depan pintu sekali saat ponsel menyala lagi.

## Tujuan pembelajaran

- Membuka `subscriptions/listen` aliran dengan filter notifikasi.
- Memeriksa filter yang disetujui dan ID langganan.
- Mengambil ulang resource ketika `ResourceUpdated` peristiwa tiba, dan memahami alasan
  SDK lebih dulu menghapus salinan yang di-cache.
- Membedakan penutupan yang wajar dari aliran yang terputus.
- Mendengarkan lagi dan mengambil ulang data setelah aliran berakhir.
- Membedakan aliran pendengar dari panggilan terpisah yang melaporkan progres,
  dengan menggunakan rekaman jejak komunikasi.
- Mencoba ulang operasi tulis yang balasannya hilang tanpa menerapkannya dua kali, menggunakan
  kunci operasi tingkat aplikasi.

## Prasyarat

Selesaikan [pelajaran klien](../02-client/README.md) dan
[permintaan tanpa status](../17-stateless-core/README.md).
[Lab caching](../../04-PracticalImplementation/caching/README.md) menjelaskan
`ttlMs` dan `cache_mode`, yang digunakan dalam pelajaran ini.

| Bahasa | Runtime | SDK yang dipatok versinya | Instruksi |
| --- | --- | --- | --- |
| Python | Python 3.13.17 | `mcp==2.3.0` | [Solusi Python](solution/python/README.md) |

Anda tidak memerlukan resource cloud atau kredensial model. Lab ini hanya menggunakan transport
stdio. Versi TypeScript dan C# belum diimplementasikan di sini; ketiadaannya
bukan bukti adanya keterbatasan SDK.

## Cara kerja langganan

```mermaid
sequenceDiagram
    participant C as Client
    participant S as Server
    C->>S: subscriptions/listen (id: listen-1, resourceSubscriptions: [board://tasks])
    S-->>C: notifications/subscriptions/acknowledged (subscriptionId: listen-1)
    C->>S: tools/call add_task
    S-->>C: notifications/resources/updated (subscriptionId: listen-1)
    S-->>C: tools/call result
    C->>S: resources/read board://tasks
    S-->>C: fresh board
    Note over S: Server shuts down or drains
    S-->>C: subscriptions/listen result (resultType: complete)
```

Klien memilih peristiwa yang diinginkan melalui kolom filter berikut. Semuanya
opsional; jika suatu kolom tidak disertakan, Anda tidak akan menerima peristiwa itu.

| Kolom filter | Peristiwa yang diterima klien |
| --- | --- |
| `toolsListChanged` | `notifications/tools/list_changed` |
| `promptsListChanged` | `notifications/prompts/list_changed` |
| `resourcesListChanged` | `notifications/resources/list_changed` |
| `resourceSubscriptions` | `notifications/resources/updated` untuk URI yang tercantum |

Spesifikasi [langganan](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/subscriptions)
menetapkan aturan berikut:

- Server **tidak boleh** mengirim jenis notifikasi yang tidak diminta klien.
- Server **harus** mengirim `notifications/subscriptions/acknowledged` terlebih dahulu.
  Filter tersebut adalah subset yang disetujui server untuk dipenuhi. Klien **sebaiknya**
  membandingkannya dengan permintaannya.
- Setiap pesan pada aliran membawa
  `io.modelcontextprotocol/subscriptionId` di dalam `_meta`. Nilainya adalah
  ID JSON-RPC dari `subscriptions/listen` permintaan. Pada stdio, klien
  **harus** menggunakannya untuk mencocokkan notifikasi dengan langganannya.
- Klien **boleh** memiliki beberapa langganan sekaligus.
- Server yang mengakhiri langganan atas inisiatifnya sendiri **sebaiknya** membalas
  `subscriptions/listen` permintaan awal dengan `complete` hasil. Itulah penutupan yang
  wajar.
- Pada stdio, setelah tersambung kembali, klien **harus** mengirim
  `subscriptions/listen` lagi. Server tidak menyimpan status langganan.

## Jalankan lab

Ikuti [README solusi Python](solution/python/README.md). Klien
menjalankan server sebagai subproses, lalu:

1. Membaca papan kosong.
2. Mendengarkan pembaruan untuk `board://tasks`.
3. Menambahkan tugas, menunggu peristiwa, lalu membaca papan lagi.
4. Memanggil `import_tasks` dengan callback progres sementara aliran pendengar tetap
   terbuka. Progres diterima bersama panggilan; satu peristiwa perubahan diterima pada
   aliran pendengar.
5. Memanggil `drain_subscriptions`, yang membuat server menutup secara wajar semua
   aliran yang terbuka, seperti yang mungkin terjadi saat penerapan.
6. Menambahkan tugas lain saat tidak ada yang mendengarkan.
7. Mendengarkan lagi, lalu membaca papan dua kali: sekali dari cache dan sekali
   dengan `cache_mode="refresh"`.

Keluaran yang diharapkan, dengan spasi diringkas. Nilai `revision` pada papan adalah jumlah
tugasnya:

```json
{
  "initial_board": {"revision": 0, "tasks": []},
  "first_listen": {
    "subscription_id": "listen-1",
    "honored": {"resourceSubscriptions": ["board://tasks"]}
  },
  "event": {"type": "ResourceUpdated", "uri": "board://tasks"},
  "board_after_event": {"revision": 1, "tasks": ["Draft the lesson"]},
  "import_progress": [[1.0, 2.0], [2.0, 2.0]],
  "import_event": {"type": "ResourceUpdated", "uri": "board://tasks"},
  "board_after_import": 3,
  "events_after_close": [],
  "first_stream_end": "graceful",
  "second_listen": {"subscription_id": "listen-2"},
  "cached_board_revision": 3,
  "refetched_board": {
    "revision": 4,
    "tasks": ["Draft the lesson", "Edit", "Publish", "Review the lesson"]
  }
}
```

| Keluaran | Yang ditunjukkan |
| --- | --- |
| `honored` | Server menyetujui seluruh filter. Bandingkan dengan permintaan Anda. |
| `board_after_event` | Nilai `ttlMs` pada papan adalah 60 detik, tetapi pembacaan menghasilkan data terbaru. SDK menghapus papan dari cache sebelum memberikan peristiwa kepada Anda. |
| `import_progress` | `[done, total]` pasangan dari `notifications/progress`. Itu milik `import_tasks` panggilan, bukan langganan. |
| `import_event` | Batch tersebut menghasilkan satu peristiwa perubahan pada aliran pendengar. |
| `first_stream_end` | Perulangan berakhir tanpa kesalahan, jadi server sengaja menutup aliran. |
| `cached_board_revision` | Tugas keempat ditambahkan saat tidak ada yang mendengarkan. Tidak ada peristiwa yang tiba, jadi cache masih menyimpan revisi 3. |
| `refetched_board` | Mengambil ulang data setelah mendengarkan lagi akan mengembalikan perubahan yang terlewat. |

## Bedakan aliran pendengar dari aliran panggilan

Langganan dan panggilan pelaporan progres adalah permintaan terpisah, dan masing-masing
memiliki pesannya sendiri. Jangan sampai tertukar:

| Anda ingin mengetahui | Kirim permintaan dengan | Pesan membawa |
| --- | --- | --- |
| "Beri tahu saya saat papan berubah" | `subscriptions/listen` | `_meta["io.modelcontextprotocol/subscriptionId"]`, sama dengan ID permintaan pendengar |
| "Beri tahu saya perkembangan permintaan ini" | Permintaan apa pun dengan `_meta.progressToken` | `params.progressToken`, sama dengan token yang dikirim permintaan tersebut |

Rekam lalu lintas sebenarnya untuk melihatnya. `--record` menjalankan server di balik
[`wire_recorder.py`](../../../../03-GettingStarted/19-subscriptions/solution/python/wire_recorder.py), proksi stdio yang
menulis satu objek JSON untuk setiap pesan:

```powershell
python -W error client.py --record trace.jsonl
python -W error wire_recorder.py --check trace.jsonl
```

Kutipan dari rekaman proses ini menunjukkan kedua aliran saling berselang-seling pada satu
koneksi stdio, diringkas menjadi satu baris per pesan:

```text
client  id=listen-1  subscriptions/listen                      resourceSubscriptions=[board://tasks]
server               notifications/subscriptions/acknowledged  subscriptionId=listen-1
client  id=3         tools/call add_task
server               notifications/resources/updated           subscriptionId=listen-1
server  id=3         result
client  id=6         tools/call import_tasks                   progressToken=6
server               notifications/progress (1 of 2)           progressToken=6
server               notifications/progress (2 of 2)           progressToken=6
server               notifications/resources/updated           subscriptionId=listen-1
server  id=6         result
```

Pemeriksa akan gagal jika jejak komunikasi menunjukkan permintaan selain `server/discover` tidak memiliki
versi protokol `2026-07-28`, jika pengakuan tidak memiliki ID langganan, jika
pembaruan tidak dikaitkan dengan permintaan pendengar, jika panggilan pelaporan progres
menggunakan ulang ID pendengar, jika progres membawa ID langganan, atau jika
panggilan tidak pernah mengembalikan hasil. Baris terakhir dari jejak lengkap sering kali berupa kesalahan
untuk permintaan `listen-2` yang terbuka, `-32000 Connection closed`: klien menutup
koneksi tanpa lebih dahulu mengakhiri permintaan pendengar tersebut.

Perekam ini berfungsi dengan bahasa apa pun. Letakkan di depan perintah server
yang dijalankan klien Anda:

```powershell
python wire_recorder.py --out trace.jsonl -- <your server command>
```

## Coba ulang operasi tulis yang balasannya hilang tanpa menggandakannya

Transport 2026-07-28 tidak melanjutkan respons yang hilang. Jika balasan tidak pernah
tiba, klien hanya dapat mengirim permintaan itu lagi, dan percobaan ulang adalah **permintaan
baru dengan ID JSON-RPC baru**. Protokol tidak dapat memberi tahu klien apakah
percobaan pertama sudah dijalankan. Untuk pembacaan, hal itu tidak berbahaya. Untuk penulisan, perubahan bisa
diterapkan dua kali.

`add_task` menerima `operation_key` opsional sepanjang 8 hingga 128 karakter. Klien
membuat satu kunci untuk setiap perubahan yang hendak dilakukannya dan mengirim kunci yang sama pada
setiap percobaan ulang perubahan tersebut. Server mencatat hasil untuk setiap kunci. Pengulangan
mengembalikan `Already applied: <original message>` dan tidak menulis atau
menerbitkan lagi.

Pengujian ini menyimulasikan balasan yang hilang: relay perekam membuang respons pertama,
`add_task` sehingga klien mengalami batas waktu setelah satu detik dengan
`MCPError(-32001, "Request 'tools/call' timed out")`, dan SDK mengirim
`notifications/cancelled`. Operasi tulis sudah terjadi. Klien kemudian mencoba lagi:

| Coba ulang | Kondisi papan setelahnya | Pembaruan di jaringan | Balasan percobaan ulang |
| --- | --- | --- | --- |
| Dengan `operation_key` | `["Ship"]` | 1 | `Already applied: Added task 1: Ship` |
| Tanpa kunci | `["Ship", "Ship"]` | 2 | `Added task 2: Ship` |

> [!NOTE]
> SDK Python menggabungkan peristiwa identik yang belum Anda baca, sehingga
> aliran pendengar menghasilkan satu peristiwa pada **kedua** proses, meskipun server mengirim dua peristiwa
> tanpa kunci. Anggap peristiwa sebagai petunjuk untuk mengambil ulang data, bukan sebagai log perubahan.
> Hitung perubahan dari data atau dari lalu lintas jaringan, jangan dari peristiwa yang dihasilkan.

Berikut ini praktik rekayasa, bukan aturan protokol:

- Coba ulang saat batas waktu habis dan koneksi terputus dengan kunci yang sama. Jangan diam-diam
  mencoba ulang kegagalan autentikasi atau otorisasi. Hasil alat dengan
  `isError: true` berarti panggilan telah dijalankan; jangan mencobanya ulang begitu saja.
- Pembatalan adalah permintaan, bukan jaminan. Server mungkin menyelesaikan operasi tulis
  sebelum menerima `notifications/cancelled`.
- Papan ini memiliki satu pengguna, jadi kuncinya berlaku untuk seluruh papan. Layanan nyata membatasi cakupan kunci
  berdasarkan pemanggil dan alat, mengakhirinya setelah masa retensi, dan
  menyimpan setiap kunci dalam transaksi yang sama dengan operasi tulis.

## Tangani semua kemungkinan akhir aliran

Peristiwa tidak pernah diputar ulang, jadi setiap akhir mengarah pada pemulihan yang sama: dengarkan
lagi, lalu ambil ulang apa pun yang Anda andalkan, dengan melewati salinan yang di-cache. Perbedaannya
hanya pada cara Anda mengetahui bahwa aliran telah berakhir.

| Cara aliran berakhir | Tindakan SDK Python | Tindakan Anda |
| --- | --- | --- |
| Penutupan wajar: server mengirim `complete` hasil | Perulangan `async for` berakhir secara normal | Dengarkan lagi saat siap, lalu ambil ulang data |
| Aliran terputus: koneksi gagal tanpa hasil | Perulangan memunculkan `SubscriptionLost` | Sambungkan kembali jika perlu, dengarkan lagi, lalu ambil ulang data |
| Kode Anda keluar dari blok `async with` tersebut | SDK membatalkan `subscriptions/listen` permintaan | Tidak ada, kecuali Anda masih memerlukan peristiwa |
| Lebih dari 1.024 peristiwa yang belum dibaca | SDK mengakhiri aliran sebagai hilang dan memunculkan `SubscriptionLost` | Segera baca peristiwa; dengarkan lagi dan ambil ulang data |

Jangan berulang kali memanggil `listen()` pada klien yang terputus. Pengujian
[koneksi terputus](../../../../03-GettingStarted/19-subscriptions/solution/python/test_subscriptions.py) menunjukkan
urutan pemulihan:

1. Amati `SubscriptionLost` saat keluaran transport server ditutup tanpa
   hasil `subscriptions/listen` akhir.
2. Keluar dari konteks langganan dan klien lama agar tugas-tugasnya dibersihkan.
3. Buka **transport dan klien baru**. Cache respons bersama mungkin masih berisi papan yang tampak baru tetapi sebenarnya sudah usang; menyambungkan kembali tidak membuatnya terkini.
   saat Anda membaca ulang.
4. Kirim `subscriptions/listen` lagi dan periksa pengakuan serta filternya yang baru.
5. Baca papan dengan `cache_mode="refresh"` untuk menyelaraskan perubahan yang terlewat.
6. Tangani peristiwa berikutnya seperti biasa. SDK menghapus entri yang cocok sebelum
   memberikan setiap peristiwa kepada Anda, jadi pembacaan tersebut tidak memerlukan `refresh`.

Pengujian ini menyimpan papan di memori sambil mengganti koneksi. Pengujian menutup
transport aliran memori SDK untuk menghasilkan EOF, alih-alih menyuntikkan
`SubscriptionLost` atau memanggil alat penutupan terkendali pada aliran pertama.
Pengujian lalu membuat perubahan saat koneksi terputus, membuktikan bahwa peristiwa yang terlewat tidak
diputar ulang, dan menerima pembaruan baru setelah pemulihan. Ini adalah pengujian kehilangan
transport yang deterministik, bukan pengujian kegagalan TCP atau mulai ulang subproses.

Perulangan pemulihan produksi sebaiknya melaporkan pemutusan, menerapkan
backoff terbatas dengan jitter, dan mematuhi pembatalan. Jangan diam-diam mencoba ulang kegagalan autentikasi
atau otorisasi. Validasi ulang konteks otorisasi sebelum menggunakan kembali
cache bersama; [partisi cache](../../04-PracticalImplementation/caching/README.md#share-a-cache-store-safely)
tetap berlaku setelah penyambungan kembali.

> [!TIP]
> Ambil ulang data *setelah* aliran baru dikonfirmasi, bukan sebelumnya. Jika tidak, perubahan yang terjadi
> di antara pengambilan ulang dan konfirmasi bisa terlewat.

## Pahami server

[`server.py`](../../../../03-GettingStarted/19-subscriptions/solution/python/server.py) menggunakan `Server` tingkat rendah sehingga dapat
menyimpan referensi ke penangan pendengarnya:

- `InMemorySubscriptionBus` membawa peristiwa di dalam satu proses. `add_task`
  menerbitkan `ResourceUpdated(uri="board://tasks")` ke dalamnya setelah mengubah
  papan.
- `ListenHandler(bus)` menyediakan layanan `subscriptions/listen`. Server mengirim
  pengakuan, memfilter peristiwa untuk setiap aliran, dan memberi tag pada setiap bingkai dengan
  ID langganan. `drain_subscriptions` memanggil metodenya `close()` , yang
  memulai penutupan wajar semua aliran dan tidak menunggu hingga semuanya selesai.
- Hasil papan berisi `ttlMs: 60000`. Peristiwa pembaruan yang terkirim menghapus
  salinan klien sebelum kedaluwarsa, tetapi peristiwa yang terlewat tidak dapat menghapusnya. Segarkan setelah mendengarkan kembali.

`MCPServer` membuat bus dan handler untuk Anda. Publikasikan dari tool dengan
`await ctx.notify_resource_updated(uri)` atau
`await ctx.notify_tools_changed()`. Berikan `subscriptions=False` untuk menonaktifkannya
`subscriptions/listen` .

Papan dan bus berada di memori: memulai ulang subprocess contoh akan menghilangkan
tugasnya. Gunakan penyimpanan aplikasi persisten jika Anda perlu memulihkan status setelah
server dimulai ulang; menyambungkan kembali saja tidak membuat data menjadi persisten.

Bus dalam memori hanya menjangkau klien yang terhubung ke proses yang sama. Jika Anda
menjalankan beberapa replika di belakang load balancer, berikan `MCPServer` atau
`ListenHandler` sebuah `SubscriptionBus` yang didukung oleh layanan publish-subscribe bersama
agar setiap replika melihat setiap peristiwa.

## Verifikasi perilakunya

Dari [`solution/python`](solution/python/README.md), jalankan 14 pengujian di
`test_subscriptions.py`. Pengujian ini menggunakan klien SDK sungguhan dan memverifikasi bahwa:

- Konfirmasi menyertakan ID langganan dan filter yang diminta.
- Peristiwa pembaruan menghapus papan yang di-cache, sehingga pembacaan berikutnya menghubungi server.
- Tanpa langganan, papan yang di-cache tetap usang hingga TTL-nya kedaluwarsa
  atau Anda menyegarkannya.
- Peristiwa hanya mencapai stream yang filternya cocok.
- Penutupan yang anggun mengakhiri loop tanpa kesalahan; pemanggilan listen kedua mendapatkan
  ID baru, dan pengambilan ulang mengembalikan perubahan yang terlewat.
- EOF transport memunculkan `SubscriptionLost`. Klien dan transport baru
  mendengarkan kembali dengan ID baru, menyegarkan papan yang masih di-cache, tidak menerima pemutaran ulang
  peristiwa yang terlewat, dan menerima pembaruan berikutnya seperti biasa.
- Progres dari `import_tasks` membawa token progres pemanggilan dan tidak membawa
  ID langganan, sementara peristiwa perubahannya tiba di stream listen.
- Percobaan ulang setelah balasan hilang menggunakan ID JSON-RPC baru. Dengan kunci operasi,
  papan memuat satu tugas dan wire membawa satu pembaruan. Tanpa kunci,
  papan memuat dua tugas dan wire membawa dua pembaruan.
- Pemeriksa trace menolak pembaruan yang tidak berkorelasi, progres yang membawa
  ID langganan, dan permintaan yang mendeklarasikan `2025-11-25`.
- `add_task` menolak judul kosong dan kunci operasi yang lebih pendek dari delapan
  karakter; `import_tasks` menolak batch kosong.
- Klien yang didokumentasikan mencetak keluaran yang ditampilkan sebelumnya, dan trace
  stdio yang direkamnya lolos pemeriksaan.

## Yang digantikan

`subscriptions/listen` menggantikan `resources/subscribe`,
`resources/unsubscribe`, dan stream peristiwa GET HTTP mandiri. Pada HTTP,
setiap permintaan listen mendapatkan stream responsnya sendiri, dan klien membatalkannya dengan
menutupnya. Pada koneksi yang menegosiasikan versi protokol lebih lama,
SDK Python memunculkan `ListenNotSupportedError` dan mengarahkan Anda ke API lama
`subscribe_resource()` . Lihat
[changelog 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28/changelog)
dan [perubahan pada 2026-07-28](../../01-CoreConcepts/mcp-2026-07-28.md).

## Asal-usul sumber

- `modelcontextprotocol/python-sdk@v2.3.0:src/mcp/server/subscriptions.py`,
  `src/mcp/client/subscriptions.py`, `src/mcp/client/client.py`, dan
  `src/mcp/server/mcpserver/context.py`.
- Fixture kehilangan transport menggunakan
  `modelcontextprotocol/python-sdk@v2.3.0:src/mcp/shared/memory.py`.
- [Spesifikasi Subscriptions](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/subscriptions).

Kembali ke [jalur pembelajaran modul](../README.md#your-learning-path).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan layanan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Meskipun kami berupaya untuk mencapai akurasi, harap diketahui bahwa terjemahan otomatis mungkin mengandung kesalahan atau ketidakakuratan. Dokumen asli dalam bahasa aslinya harus dianggap sebagai sumber yang sah. Untuk informasi penting, disarankan menggunakan terjemahan profesional oleh manusia. Kami tidak bertanggung jawab atas kesalahpahaman atau penafsiran yang keliru yang timbul dari penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->