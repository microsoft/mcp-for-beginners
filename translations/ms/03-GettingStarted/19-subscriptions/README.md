# Langganan dan peristiwa perubahan

Pelajaran ini menyasarkan [spesifikasi MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Belajar untuk mengetahui tentang perubahan dan bukannya mengundinya. Klien membuka satu
`subscriptions/listen` aliran, menyatakan perubahan yang diambil beratnya, dan mengambil semula
data hanya apabila pelayan melaporkan perubahan. Anda juga akan belajar perkara yang perlu dilakukan apabila
aliran tamat, kerana peristiwa yang terlepas tidak akan dihantar semula.

Anggap langganan seperti pemberitahuan penghantaran. Anda tidak perlu sentiasa memeriksa
ambang pintu. Tunggu mesej, kemudian pergi mengambil bungkusan. Jika
telefon anda dimatikan, periksa ambang pintu sekali apabila ia dihidupkan semula.

## Objektif pembelajaran

- Buka satu `subscriptions/listen` aliran dengan penapis pemberitahuan.
- Periksa penapis yang diakui dan ID langganan.
- Ambil semula sumber apabila satu `ResourceUpdated` peristiwa tiba, dan fahami sebab
  SDK mengeluarkan salinan daripada cache terlebih dahulu.
- Bezakan penutupan yang teratur daripada aliran yang terputus.
- Dengar semula dan ambil semula data selepas mana-mana aliran tamat.
- Bezakan aliran pendengaran daripada panggilan berasingan yang melaporkan kemajuan,
  dengan menggunakan jejak wayar yang dirakam.
- Cuba semula penulisan yang balasannya hilang tanpa menggunakannya dua kali, dengan menggunakan
  kunci operasi pada peringkat aplikasi.

## Prasyarat

Lengkapkan [pelajaran klien](../02-client/README.md) dan
[permintaan tanpa keadaan](../17-stateless-core/README.md).
[Makmal cache](../../04-PracticalImplementation/caching/README.md) menerangkan
`ttlMs` dan `cache_mode`, yang digunakan dalam pelajaran ini.

| Bahasa | Persekitaran masa jalan | SDK yang dipinkan | Arahan |
| --- | --- | --- | --- |
| Python | Python 3.13.17 | `mcp==2.3.0` | [Penyelesaian Python](solution/python/README.md) |

Tiada sumber awan atau kelayakan model diperlukan. Makmal ini menggunakan pengangkutan stdio
sahaja. Versi TypeScript dan C# tidak dilaksanakan di sini; ketiadaannya
bukan bukti bahawa SDK mempunyai batasan.

## Cara langganan berfungsi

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

Klien memilih peristiwa yang dikehendakinya melalui medan penapis ini. Semuanya
pilihan; jika sesuatu medan tidak disertakan, anda tidak akan menerima peristiwa itu.

| Medan penapis | Peristiwa yang diterima klien |
| --- | --- |
| `toolsListChanged` | `notifications/tools/list_changed` |
| `promptsListChanged` | `notifications/prompts/list_changed` |
| `resourcesListChanged` | `notifications/resources/list_changed` |
| `resourceSubscriptions` | `notifications/resources/updated` untuk URI yang disenaraikan |

Spesifikasi [langganan](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/subscriptions)
menetapkan peraturan ini:

- Pelayan **tidak boleh** menghantar jenis pemberitahuan yang tidak diminta oleh klien.
- Pelayan **mesti** menghantar `notifications/subscriptions/acknowledged` terlebih dahulu.
  Penapisnya ialah subset yang dipersetujui untuk dipatuhi oleh pelayan. Klien **sepatutnya**
  membandingkannya dengan perkara yang dimintanya.
- Setiap mesej pada aliran membawa
  `io.modelcontextprotocol/subscriptionId` dalam `_meta`. Nilainya ialah
  ID JSON-RPC bagi `subscriptions/listen` permintaan. Melalui stdio, klien
  **mesti** menggunakannya untuk memadankan pemberitahuan dengan langganannya.
- Klien **boleh** mengekalkan beberapa langganan serentak.
- Pelayan yang menamatkan langganan dengan sendirinya **sepatutnya** membalas
  `subscriptions/listen` permintaan asal dengan `complete` hasil. Itulah penutupan
  yang teratur.
- Melalui stdio, selepas sambungan semula, klien **mesti** menghantar
  `subscriptions/listen` semula. Pelayan tidak menyimpan keadaan langganan.

## Jalankan makmal

Ikuti [README penyelesaian Python](solution/python/README.md). Klien
memulakan pelayan sebagai subproses, kemudian:

1. Membaca papan kosong.
2. Mendengar kemas kini pada `board://tasks`.
3. Menambah tugasan, menunggu peristiwa, kemudian membaca papan sekali lagi.
4. Memanggil `import_tasks` dengan panggil balik kemajuan sementara aliran pendengaran kekal
   terbuka. Kemajuan tiba bersama panggilan; satu peristiwa perubahan tiba pada
   aliran pendengaran.
5. Memanggil `drain_subscriptions`, yang menyebabkan pelayan menutup setiap aliran terbuka dengan teratur,
   seperti yang mungkin berlaku semasa pelaksanaan.
6. Menambah satu lagi tugasan semasa tiada sesiapa mendengar.
7. Mendengar semula, kemudian membaca papan dua kali: sekali daripada cachenya dan sekali
   dengan `cache_mode="refresh"`.

Output yang dijangka, dengan ruang putih diringkaskan. Nilai `revision` papan ialah bilangan
tugasannya:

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

| Output | Perkara yang ditunjukkan |
| --- | --- |
| `honored` | Pelayan bersetuju dengan keseluruhan penapis. Bandingkannya dengan permintaan anda. |
| `board_after_event` | Nilai `ttlMs` papan ialah 60 saat, namun bacaan itu memulangkan data terkini. SDK mengeluarkan papan daripada cache sebelum menyerahkan peristiwa kepada anda. |
| `import_progress` | `[done, total]` pasangan daripada `notifications/progress`. Pasangan itu milik `import_tasks` panggilan, bukannya langganan. |
| `import_event` | Kelompok itu menghasilkan satu peristiwa perubahan pada aliran pendengaran. |
| `first_stream_end` | Gelung tamat tanpa ralat, jadi pelayan menutup aliran itu dengan sengaja. |
| `cached_board_revision` | Tugasan keempat ditambah semasa tiada sesiapa mendengar. Tiada peristiwa tiba, jadi cache masih mengandungi semakan 3. |
| `refetched_board` | Pengambilan semula selepas anda mula mendengar semula memulangkan perubahan yang terlepas. |

## Bezakan aliran pendengaran daripada aliran panggilan

Langganan dan panggilan yang melaporkan kemajuan ialah permintaan berasingan, dan setiap satunya
mempunyai mesejnya sendiri. Jangan keliru antara kedua-duanya:

| Perkara yang ingin diketahui | Buat permintaan dengan | Mesej membawa |
| --- | --- | --- |
| "Beritahu saya apabila papan berubah" | `subscriptions/listen` | `_meta["io.modelcontextprotocol/subscriptionId"]`, sama dengan ID permintaan pendengaran |
| "Beritahu saya perkembangan permintaan ini" | Mana-mana permintaan dengan `_meta.progressToken` | `params.progressToken`, sama dengan token yang dihantar oleh permintaan itu |

Rakam trafik sebenar untuk melihatnya. `--record` menjalankan pelayan di sebalik
[`wire_recorder.py`](../../../../03-GettingStarted/19-subscriptions/solution/python/wire_recorder.py), proksi stdio yang
menulis satu objek JSON bagi setiap mesej:

```powershell
python -W error client.py --record trace.jsonl
python -W error wire_recorder.py --check trace.jsonl
```

Petikan daripada rakaman yang dijalankan ini menunjukkan kedua-dua aliran berselang-seli pada satu
sambungan stdio, diringkaskan kepada satu baris bagi setiap mesej:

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

Pemeriksa akan menggagalkan jejak jika permintaan selain `server/discover` tidak mempunyai
versi protokol `2026-07-28`, jika pengakuan tidak mempunyai ID langganan, jika
kemas kini tidak dikaitkan dengan permintaan pendengaran, jika panggilan pelaporan kemajuan
menggunakan semula ID pendengaran, jika kemajuan membawa ID langganan, atau jika
panggilan tidak pernah memulangkan hasil. Baris terakhir jejak penuh selalunya ralat
bagi permintaan `listen-2` yang terbuka, `-32000 Connection closed`: klien menutup
sambungan tanpa menamatkan pendengaran itu terlebih dahulu.

Perakam ini berfungsi dengan mana-mana bahasa. Letakkannya di hadapan arahan pelayan
yang dilancarkan oleh klien anda:

```powershell
python wire_recorder.py --out trace.jsonl -- <your server command>
```

## Cuba semula penulisan yang balasannya hilang tanpa pendua

Pengangkutan 2026-07-28 tidak menyambung semula respons yang hilang. Apabila balasan tidak
tiba, klien hanya boleh menghantar permintaan itu sekali lagi, dan percubaan semula ialah **permintaan
baharu dengan ID JSON-RPC baharu**. Protokol tidak dapat memberitahu klien sama ada
percubaan pertama telah pun dilaksanakan. Bagi bacaan, hal itu tidak berbahaya. Bagi penulisan, perubahan itu boleh
digunakan dua kali.

`add_task` menerima pilihan `operation_key` yang terdiri daripada 8 hingga 128 aksara. Klien
mencipta satu kunci bagi setiap perubahan yang ingin dilakukannya dan menghantar kunci yang sama pada
setiap percubaan semula perubahan itu. Pelayan merekodkan hasil bagi setiap kunci. Pengulangan
memulangkan `Already applied: <original message>` dan tidak menulis atau
menerbitkan semula.

Ujian mensimulasikan balasan yang hilang: geganti rakaman menggugurkan respons pertama,
`add_task` jadi klien tamat masa selepas satu saat dengan
`MCPError(-32001, "Request 'tools/call' timed out")`, lalu SDK menghantar
`notifications/cancelled`. Penulisan itu sebenarnya telah berlaku. Klien kemudian mencuba semula:

| Percubaan semula | Papan selepas itu | Kemas kini pada wayar | Balasan percubaan semula |
| --- | --- | --- | --- |
| Dengan `operation_key` | `["Ship"]` | 1 | `Already applied: Added task 1: Ship` |
| Tanpa kunci | `["Ship", "Ship"]` | 2 | `Added task 2: Ship` |

> [!NOTE]
> SDK Python menggabungkan peristiwa serupa yang belum anda baca, jadi aliran
> pendengaran menghasilkan satu peristiwa dalam **kedua-dua** percubaan, walaupun pelayan menghantar dua peristiwa
> tanpa kunci. Anggap peristiwa sebagai petunjuk untuk mengambil semula data, bukan sebagai log perubahan.
> Kira perubahan daripada data atau daripada wayar, bukan daripada peristiwa yang dihasilkan.

Ini ialah amalan kejuruteraan, bukannya peraturan protokol:

- Cuba semula tamat masa dan sambungan terputus dengan kunci yang sama. Jangan cuba semula kegagalan pengesahan atau kebenaran secara senyap.
  Hasil alat dengan
  `isError: true` bermakna panggilan telah dilaksanakan; jangan cuba semula secara membuta tuli.
- Pembatalan ialah permintaan, bukannya jaminan. Pelayan mungkin menyelesaikan penulisan
  sebelum menerima `notifications/cancelled`.
- Papan ini mempunyai seorang pengguna, jadi kuncinya digunakan pada seluruh papan. Perkhidmatan sebenar mengehadkan skop
  kunci kepada pemanggil dan alat, luputkannya selepas tempoh pengekalan, dan
  menyimpan setiap kunci dalam transaksi yang sama dengan penulisan.

## Kendalikan setiap cara aliran boleh tamat

Peristiwa tidak pernah dihantar semula, jadi setiap jenis penamatan membawa kepada pemulihan yang sama: dengar
semula, kemudian ambil semula apa-apa yang anda perlukan dengan memintas salinan dalam cache. Perbezaannya
hanyalah cara anda mengetahui bahawa aliran telah tamat.

| Cara aliran tamat | Tindakan SDK Python | Tindakan anda |
| --- | --- | --- |
| Penutupan teratur: pelayan menghantar satu `complete` hasil | Gelung `async for` tamat seperti biasa | Dengar semula apabila anda bersedia, kemudian ambil semula data |
| Aliran terputus: sambungan gagal tanpa hasil | Gelung mencetuskan `SubscriptionLost` | Sambung semula jika perlu, dengar semula, kemudian ambil semula data |
| Kod anda keluar daripada blok `async with` blok | SDK membatalkan `subscriptions/listen` permintaan | Tiada apa-apa, melainkan anda masih memerlukan peristiwa |
| Lebih daripada 1,024 peristiwa yang belum dibaca | SDK menamatkan aliran sebagai hilang dan mencetuskan `SubscriptionLost` | Baca peristiwa dengan segera; dengar semula dan ambil semula data |

Jangan berulang kali memanggil `listen()` pada klien yang terputus sambungan. Ujian
[sambungan terputus](../../../../03-GettingStarted/19-subscriptions/solution/python/test_subscriptions.py) menunjukkan
urutan pemulihan:

1. Perhatikan `SubscriptionLost` apabila output pengangkutan pelayan ditutup tanpa
   hasil `subscriptions/listen` akhir.
2. Keluar daripada konteks langganan dan klien lama supaya tugasnya dibersihkan.
3. Buka **pengangkutan dan klien baharu**. Cache respons yang dikongsi masih boleh mengandungi papan yang kelihatan terkini tetapi sudah lapuk; sambungan semula tidak menjadikannya terkini.
   papan yang kelihatan terkini tetapi sudah lapuk; sambungan semula tidak menjadikannya terkini.
4. Hantar `subscriptions/listen` semula dan periksa pengakuan serta penapis baharu.
5. Baca papan dengan `cache_mode="refresh"` untuk menyelaraskan perubahan yang terlepas.
6. Kendalikan peristiwa seterusnya seperti biasa. SDK mengeluarkan entri yang sepadan sebelum
   menyerahkan setiap peristiwa kepada anda, jadi bacaan itu tidak memerlukan `refresh`.

Ujian ini mengekalkan papan dalam memori sambil menggantikan sambungan. Ia menutup
pengangkutan aliran memori SDK untuk menghasilkan EOF, bukannya menyuntik
`SubscriptionLost` atau memanggil alat penutupan teratur pada aliran pertama.
Kemudian ujian membuat perubahan semasa terputus sambungan, membuktikan bahawa tiada peristiwa yang terlepas
dihantar semula, dan menerima kemas kini baharu selepas pemulihan. Ini ialah ujian kehilangan pengangkutan
yang boleh ditentukan, bukannya ujian kegagalan TCP atau mula semula subproses.

Gelung pemulihan untuk persekitaran produksi sepatutnya melaporkan pemutusan sambungan, menggunakan
undur tertangguh terhad dengan kegentaran, dan mematuhi pembatalan. Jangan cuba semula kegagalan pengesahan
atau kebenaran secara senyap. Sahkan semula konteks kebenaran sebelum menggunakan semula
cache yang dikongsi; [pembahagian cache](../../04-PracticalImplementation/caching/README.md#share-a-cache-store-safely)
masih terpakai selepas sambungan semula.

> [!TIP]
> Ambil semula data *selepas* aliran baharu diakui, bukan sebelumnya. Jika tidak, perubahan yang dibuat
> antara pengambilan semula data dengan pengakuan akan terlepas.

## Fahami pelayan

[`server.py`](../../../../03-GettingStarted/19-subscriptions/solution/python/server.py) menggunakan `Server` peringkat rendah supaya ia boleh
menyimpan rujukan kepada pengendali pendengarannya:

- `InMemorySubscriptionBus` membawa peristiwa dalam satu proses. `add_task`
  menerbitkan `ResourceUpdated(uri="board://tasks")` padanya selepas menukar
  papan.
- `ListenHandler(bus)` menyediakan `subscriptions/listen`. Ia menghantar
  pengakuan, menapis peristiwa bagi setiap aliran, dan menandakan setiap bingkai dengan
  ID langganan. `drain_subscriptions` memanggil kaedah `close()` nya, yang
  memulakan penutupan teratur bagi setiap aliran tanpa menunggu sehingga semuanya selesai.
- Hasil papan mempunyai `ttlMs: 60000`. Peristiwa kemas kini yang dihantar mengusir
  salinan sebelum tamat tempoh, tetapi peristiwa yang terlepas tidak berbuat demikian. Muat semula selepas mendengar semula.

`MCPServer` mencipta bus dan pengendali untuk anda. Terbitkan daripada alat dengan
`await ctx.notify_resource_updated(uri)` atau
`await ctx.notify_tools_changed()`. `subscriptions=False` untuk menogol
`subscriptions/listen` kepada keadaan mati.

Papan dan bus berada dalam memori: memulakan semula subproses contoh akan menghilangkan
tugasnya. Gunakan storan aplikasi berterusan jika anda perlu memulihkan keadaan selepas
pelayan dimulakan semula; menyambung semula sahaja tidak menjadikan data kekal.

Bus dalam memori hanya mencapai klien yang disambungkan kepada proses yang sama. Jika anda
menjalankan beberapa replika di belakang pengimbang beban, hantar `MCPServer` atau
`ListenHandler` sebuah `SubscriptionBus` yang disokong oleh perkhidmatan terbit-langgan kongsi
supaya setiap replika menerima setiap peristiwa.

## Sahkan tingkah laku

Daripada [`solution/python`](solution/python/README.md), jalankan 14 ujian dalam
`test_subscriptions.py`. Ujian ini menggunakan klien SDK sebenar dan mengesahkan bahawa:

- Pengesahan membawa ID langganan dan penapis yang diminta.
- Peristiwa kemas kini mengusir papan yang dicache, jadi bacaan seterusnya mencapai pelayan.
- Tanpa langganan, papan yang dicache kekal lapuk sehingga TTL tamat tempoh
  atau anda memuat semula.
- Peristiwa hanya mencapai strim yang penapisnya sepadan dengannya.
- Penutupan dengan lancar menamatkan gelung tanpa ralat; pendengaran kedua mendapat
  ID baharu, dan mendapatkan semula data mengembalikan perubahan yang terlepas.
- EOF pengangkutan mencetuskan `SubscriptionLost`. Klien dan pengangkutan baharu
  mendengar semula dengan ID baharu, memuat semula papan yang masih dicache, tidak menerima main semula
  peristiwa yang terlepas, dan menerima kemas kini seterusnya seperti biasa.
- Kemajuan daripada `import_tasks` membawa token kemajuan panggilan dan tiada
  ID langganan, manakala peristiwa perubahan tiba pada strim pendengaran.
- Percubaan semula selepas balasan hilang menggunakan ID JSON-RPC baharu. Dengan kunci operasi,
  papan menyimpan satu tugas dan rangkaian membawa satu kemas kini. Tanpa kunci,
  papan menyimpan dua tugas dan rangkaian membawa dua kemas kini.
- Pemeriksa surihan menolak kemas kini yang tidak berkorelasi, kemajuan yang membawa
  ID langganan, dan permintaan yang mengisytiharkan `2025-11-25`.
- `add_task` menolak tajuk kosong dan kunci operasi yang kurang daripada lapan
  aksara; `import_tasks` menolak kelompok kosong.
- Klien yang didokumenkan mencetak output yang ditunjukkan sebelum ini, dan surihan
  stdio yang dirakamnya lulus pemeriksaan.

## Perkara yang digantikan

`subscriptions/listen` menggantikan `resources/subscribe`,
`resources/unsubscribe`, serta strim peristiwa GET HTTP kendiri. Melalui HTTP,
setiap permintaan pendengaran mendapat strim responsnya sendiri, dan klien membatalkannya dengan
menutupnya. Pada sambungan yang merundingkan versi protokol terdahulu,
SDK Python mencetuskan `ListenNotSupportedError` dan mengarahkan anda kepada API
`subscribe_resource()` yang lebih lama. Lihat
[log perubahan 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28/changelog)
dan [perubahan dalam 2026-07-28](../../01-CoreConcepts/mcp-2026-07-28.md).

## Asal usul sumber

- `modelcontextprotocol/python-sdk@v2.3.0:src/mcp/server/subscriptions.py`,
  `src/mcp/client/subscriptions.py`, `src/mcp/client/client.py`, dan
  `src/mcp/server/mcpserver/context.py`.
- Lekapan ujian kehilangan pengangkutan menggunakan
  `modelcontextprotocol/python-sdk@v2.3.0:src/mcp/shared/memory.py`.
- [Spesifikasi Langganan](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/subscriptions).

Kembali ke [laluan pembelajaran modul](../README.md#your-learning-path).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan perkhidmatan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Walaupun kami berusaha untuk ketepatan, sila ambil maklum bahawa terjemahan automatik mungkin mengandungi kesilapan atau ketidaktepatan. Dokumen asal dalam bahasa asalnya harus dianggap sebagai sumber yang sahih. Untuk maklumat penting, terjemahan oleh manusia profesional adalah disyorkan. Kami tidak bertanggungjawab terhadap sebarang salah faham atau salah tafsir yang timbul daripada penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->