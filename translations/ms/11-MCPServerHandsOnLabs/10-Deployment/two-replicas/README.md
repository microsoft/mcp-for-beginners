# Jalankan panggilan yang sama pada dua replika sebenar

> Pelajaran ini menyasarkan [spesifikasi MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Modul elektif ini melanjutkan [makmal 10, strategi penggunaan](../README.md). Anda memulakan
dua pelayan MCP sebagai proses sistem pengendalian yang berasingan, meletakkan proksi round-robin
di hadapannya dan memberikan kedua-duanya satu stor kongsi. Kemudian anda sengaja
merosakkan salah satu daripadanya dan memastikan pemanggil anda tidak menyedarinya.

Bayangkan tempat simpan kot dengan dua penjaga dan satu rak. Nombor tiket anda ada
pada rak, bukan dalam ingatan penjaga, jadi mana-mana penjaga boleh mengambil
kot anda. Penjaga itu tetap memeriksa bahawa tiket itu milik anda. Jika seorang penjaga
berehat, seorang lagi terus bekerja menggunakan rak yang sama.

Peruntukkan 45–60 minit untuk bahagian setempat. Bahagian Azure adalah pilihan.

## Perkara yang akan anda pelajari

- Mengapa pelayan 2026-07-28 tidak memerlukan afiniti sesi dan perkara yang menggantikannya.
- Cara pemegang yang dikeluarkan pelayan kekal terikat kepada pemanggil yang menciptanya pada
  setiap replika.
- Cara membuat percubaan semula dengan selamat apabila replika mati selepas membuat komit: satu
  `id`, kunci operasi aplikasi yang sama dan tiada kesan sampingan pendua.
- Cara `traceparent` W3C `_meta` membolehkan anda menggabungkan span daripada
  replika yang berbeza.
- Cara mengukur kependaman sejuk dan panas, panggilan bagi setiap replika dan operasi
  stor, kemudian menukar bilangannya menjadi anggaran *kos*.
- Mengapa `subscriptions/listen` strim yang panjang dan had masa tanpa pelayan membawa kepada hala tuju yang
  berbeza.

## Prasyarat

- Selesaikan [permintaan tanpa keadaan dan pemegang eksplisit](../../../03-GettingStarted/17-stateless-core/README.md).
  Makmal ini memindahkan replika dalam prosesnya ke dalam proses sebenar.
- Baca [langganan dan peristiwa perubahan](../../../03-GettingStarted/19-subscriptions/README.md)
  untuk melihat jadual perbandingan kemudian dalam makmal ini.
- CPython 3.13.17 (sasaran kursus) dan `mcp==2.3.0`. Larian yang direkodkan
  di bawah menggunakan CPython 3.13.14 pada Windows.
- Tiada Docker, akaun awan, API model atau bukti kelayakan diperlukan untuk bahagian setempat.

## Cara lekapan ujian ini berfungsi bersama

```mermaid
flowchart LR
    alice["client.py<br/>alice and bob"] -->|"POST /mcp<br/>Bearer token"| lb["balancer.py<br/>round robin, no affinity"]
    lb --> a["server.py replica A<br/>OS process"]
    lb --> b["server.py replica B<br/>OS process"]
    a --> store[("baskets.sqlite3<br/>shared store")]
    b --> store
    fleet["fleet.py<br/>start, kill, restart"] -.-> a
    fleet -.-> b
```

| Fail | Peranan |
| --- | --- |
| `server.py` | Satu replika. HTTP Streamable tanpa keadaan `MCPServer` dengan respons JSON. Alat `create_basket`, `add_item`, dan `view_basket`. Memetakan token bearer kepada prinsipal, menambah `x-replica` dan `x-replica-pid` pengepala respons serta mendedahkan `/healthz`. |
| `balancer.py` | Proksi songsang round-robin yang kecil. Proksi ini tidak pernah mengikat pemanggil kepada replika tertentu. Jika tidak dapat menyambung, proksi mencuba replika seterusnya. Jika replika mati selepas permintaan dihantar, proksi mengembalikan `502` dengan `x-upstream-error: after-send`, kerana proksi tidak dapat mengetahui sama ada alat itu telah membuat komit. |
| `fleet.py` | Memulakan kedua-dua replika dan pengimbang pada port gelung balik sementara, menunggu `/healthz` dengan had masa, serta mematikan atau memulakan semula replika. |
| `client.py` | Menjalankan senario, merekodkan replika yang mengendalikan setiap permintaan, mencuba semula dengan selamat dan mencetak ukuran. |
| `cost_estimate.py` | Menukarkan bilangan yang diukur menjadi anggaran kos berlabel. |
| `test_two_replicas.py` | Tujuh ujian yang membuktikan invarian. |
| `Dockerfile`, `../infra/` | Penggunaan Azure Container Apps secara pilihan. Tidak dijalankan oleh penulis kursus. |

Pengimbang ialah proses berasingan, bukannya round-robin di pihak klien. Gelung
di pihak klien boleh memilih replika sendiri, tetapi klien anda kemudiannya akan mengetahui
tentang replika, sedangkan itulah yang disembunyikan oleh pengimbang beban sebenar. Dengan proksi,
klien melihat satu URL, seperti yang akan dilihatnya di Azure.

## Jalankannya

Dari akar repositori:

```powershell
cd 11-MCPServerHandsOnLabs/10-Deployment/two-replicas/solution/python
python -m pip install -r requirements.txt "pytest>=9.2.0,<10"
python client.py --launch
```

Pada macOS atau Linux, gunakan `python3` jika `python` tiada dalam laluan anda.

### Output yang dijangka

ID proses, port, ID jejak dan pemasaan berbeza setiap kali dijalankan. Turutan replika
mungkin bermula dengan `B`. Ini daripada satu larian yang direkodkan:

```text
Started replicas A (pid 26416) and B (pid 175632) sharing baskets.sqlite3; balancer at http://127.0.0.1:61606/mcp
alice create_basket                ok          [A#3:200] items=[]
alice add apple                    ok          [B#4:200] items=['apple']
bob view alice's basket            denied      [A#3:200] Error executing tool view_basket: Basket unavailable
bob view alice's basket            denied      [B#4:200] Error executing tool view_basket: Basket unavailable
Recycled A: killed pid 26416 (exit 1)
alice add bread while A is down    ok          [B#5:200] items=['apple', 'bread']
alice add milk while A is down     ok          [B#6:200] items=['apple', 'bread', 'milk']
Restarted A as pid 216096 on a new port
alice view after restart           ok          [A#7:200] items=['apple', 'bread', 'milk']
alice view after restart           ok          [B#8:200] items=['apple', 'bread', 'milk']
alice add cheese (crash, retry)    ok replayed [A#9:502 -> B#10:200] items=['apple', 'bread', 'milk', 'cheese']
Replica A exited with code 70 after committing; the retry was replayed by B
Trace ba68082fee58d280957fa593d06a6a0d in replica logs: [('A', '9', '9b1919ba2d5d9396', 'ok'), ('B', '10', 'bd3d586b22bc2e4e', 'replayed')]
Final items: ['apple', 'bread', 'milk', 'cheese']

Per replica process (local loopback measurement, not a cloud latency):
replica      pid requests startup ms  cold ms warm p50 ms  cold request
A          26416        4       5800     42.5        27.4  server/discover
B         175632       18       5232      5.8         6.9  tools/list
A         216096        1       3707      7.2           -  tools/call
A         211564       11       2864     93.0         6.5  tools/call
MCP requests per replica (both callers): {'A': 16, 'B': 18}
Store operations per replica: {'A': {'tool_calls': 15, 'read_tx': 13, 'write_tx': 2, 'statements': 40}, 'B': {'tool_calls': 16, 'read_tx': 12, 'write_tx': 4, 'statements': 52}}

COST ESTIMATE (x1 of the measured run; not a bill)
meter                                        quantity   unit price         cost
Container Apps vCPU-seconds                   9.15944      not set            -
Container Apps GiB-seconds                    18.3189      not set            -
Container Apps requests (millions)            3.5e-05      not set            -
Store transactions (SQL)                           31      not set            -
Log ingestion (GB)                          1.252e-05      not set            -
total: prices not supplied for Container Apps vCPU-seconds, ...
```

Setiap `[A#9:502 -> B#10:200]` jejak menyenaraikan replika, `id`JSON-RPC
dan status HTTP bagi setiap percubaan. Kod keluar Windows bagi proses yang dimatikan ialah
`1`. Kod keluar `70` datang daripada cangkuk ujian yang merosakkan replika selepas replika itu membuat
komit.

## Mengapa afiniti sesi tidak diperlukan

Spesifikasi menjadikan MCP protokol tanpa keadaan. Dalam
[Tanpa keadaan](https://modelcontextprotocol.io/specification/2026-07-28/basic#statelessness),
pelayan **TIDAK SEPATUTNYA** memerlukan klien menggunakan semula sambungan atau
proses yang sama, dan keadaan yang merentasi permintaan **MESTI** dirujuk menggunakan
pengecam eksplisit yang dihantar oleh klien pada setiap permintaan. Pengangkutan
[HTTP Streamable](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http)
mengalih keluar sesi pada peringkat protokol, jadi tiada `Mcp-Session-Id` untuk dijadikan asas penghalaan.

Dengan itu, kod anda mempunyai dua tugas:

1. **Simpan keadaan di luar proses.** Kedua-dua replika membuka fail SQLite yang sama.
   Setiap panggilan alat membuka transaksi ringkasnya sendiri, dan penulisan menggunakan
   `BEGIN IMMEDIATE`, supaya kedua-dua proses tidak menyelang-seli penulisan separa.
2. **Sahkan kebenaran bagi setiap penggunaan pemegang.** `create_basket` mengembalikan
   yang sukar diramal `basket_id`, dan stor merekodkan prinsipal yang memilikinya
   . `view_basket` dan `add_item` mencari bakul *serta* pemiliknya. bob
   mendapat `Basket unavailable` jawapan yang sama bagi bakul orang lain seperti bagi bakul yang
   tidak wujud, jadi ralat itu tidak mengesahkan bahawa sesuatu pemegang itu
   benar-benar wujud.

Oleh sebab kedua-dua tugas dilaksanakan dalam kod dan data, tetapan Azure Container Apps untuk
[afiniti sesi](https://learn.microsoft.com/azure/container-apps/sticky-sessions)
kekal pada nilai lalainya, `none`.

## Mulakan semula replika dan kekalkan keadaan

`fleet.kill("A")` menamatkan proses replika A. Percubaan sambungan pengimbang
gagal, jadi pengimbang menghantar permintaan kepada B, yang membaca bakul daripada stor.
`fleet.restart("A")` memulakan proses baharu dengan ID proses baharu dan
port baharu, lalu pengimbang diberikan alamat baharu. A yang dimulakan semula kemudiannya mengendalikan
bakul yang tidak pernah dilihatnya dicipta. Itulah sifat penskalaan keluar: tiada replika
memiliki apa-apa.

## Cuba semula tanpa kesan sampingan pendua

Kegagalan yang berbahaya ialah apabila replika membuat komit lalu mati sebelum
memberikan respons. Cangkuk ujian melakukan perkara itu tepat-tepat untuk panggilan `cheese` :

```mermaid
sequenceDiagram
    participant C as client.py
    participant L as balancer.py
    participant A as replica A
    participant B as replica B
    participant S as shared store
    C->>L: tools/call add_item (id 9, key K)
    L->>A: forward
    A->>S: insert item, remember key K
    A--xL: process exits before replying
    L-->>C: 502, x-upstream-error: after-send
    C->>L: tools/call add_item (id 10, same key K)
    L->>B: forward
    B->>S: key K already used for this request
    B-->>C: stored result, replayed: true
```

Dua peraturan menjadikan percubaan semula selamat:

- **ID JSON-RPC yang baharu `id` bagi setiap percubaan.** ID `id` sahaja memadankan respons
  dengan permintaannya. Spesifikasi mewajibkan ID itu berbeza daripada mana-mana permintaan
  yang masih ditunggu oleh pengirim, dan tidak menyatakan sama ada kerja itu
  telah dilakukan. SDK memperuntukkan ID `id` baharu bagi setiap percubaan, jadi jangan
  gunakan ID `id` untuk mengesan pendua.
- **Kunci operasi yang sama untuk niat yang sama.** `add_item` serta
  `create_basket` wajibkan satu `operation_key`. Stor menyimpan setiap kunci, bagi setiap
  prinsipal, bersama cap jari argumen dan hasil, dalam transaksi yang sama
  dengan perubahan itu. Pengulangan dengan argumen yang sama mengembalikan
  hasil tersimpan dengan `replayed: true`. Pengulangan dengan *argumen yang* berbeza akan
  ditolak dengan `Operation key already used for a different request`.

`client.py` percubaan semula hanya untuk alat baca sahaja atau panggilan yang membawa kunci operasi.
Kunci dan bakul tamat tempoh, jadi saiz stor kekal terkawal.

## Kaitkan jejak merentasi replika

Spesifikasi memperuntukkan `traceparent`, `tracestate`, dan `baggage` kunci
dalam [`_meta`](https://modelcontextprotocol.io/specification/2026-07-28/basic#_meta)
untuk W3C Trace Context. `client.py` menghantar satu ID jejak untuk keseluruhan `cheese`
operasi dan ID span baharu bagi setiap percubaan:

```python
meta = {"traceparent": f"00-{trace_id}-{span_id}-01"}
```

Pengimbang merekodkan ID jejak yang dimajukannya, dan setiap replika menulis satu baris
`tool_call` log JSON dengan `trace_id`, `parent_span_id`, `jsonrpc_id`, dan
`operation_key`. Dalam output yang dijangka, replika A merekodkan percubaan yang membuat komit
dan replika B merekodkan ulangan, kedua-duanya di bawah jejak
`ba68082fee58d280957fa593d06a6a0d`. Cari ID itu dan anda akan mendapat kedua-dua span.
Yang tidak sah `traceparent` diabaikan, lalu replika memulakan jejak baharu.

Makmal ini menulis baris log dan bukannya mengeksport span OpenTelemetry, jadi anda
boleh membacanya tanpa pengumpul. Nama medan sepadan dengan perkara yang akan
dihantar oleh pengeksport.

## Ukur kependaman, panggilan dan operasi stor

Jadual kependaman mempunyai satu baris bagi setiap proses *replika*, jadi replika yang dimulakan semula
mendapat baris baharu:

- **Permulaan (ms)**: daripada melancarkan proses hingga `/healthz`.
- **Penyejukan (ms)**: permintaan MCP pertama yang dikendalikan oleh proses itu.
- **Panas p50 (ms)**: median bagi permintaan selebihnya.
- **Permintaan** dan **operasi stor**: yang dikira oleh klien, oleh setiap
  laluan `/stats` replika dan melalui baris log. Ujian memeriksa bahawa
  ketiga-tiganya sepadan.

Ini ialah ukuran gelung balik pada satu mesin. Ukuran ini menunjukkan ke mana masa digunakan,
seperti permulaan pentafsir, tetapi bukan kependaman awan. Ujian memeriksa
invarian, bukannya ambang pemasaan: kedua-dua replika mengendalikan permintaan dan keadaan kekal.

## Anggarkan kos berdasarkan ukuran anda

`cost_estimate.py` ialah satu **anggaran**, yang dilabel sebagai amalan kejuruteraan. Anggaran ini
bukan bil, senarai harga atau keperluan protokol:

```text
quantity                = measured count x (target requests / measured requests)
vCPU-seconds            = replica seconds x vCPU per replica
GiB-seconds             = replica seconds x memory GiB per replica
million requests        = requests / 1,000,000
store transactions      = read transactions + write transactions
log GB                  = log bytes / 1,000,000,000
estimate                = sum of (quantity x unit price you supply)
```

Kursus ini tidak menyertakan harga kerana harga berubah dan bergantung pada rantau serta
mata wang. Salin `prices.example.json` ke `prices.json`, isikan harga unit
daripada halaman harga Azure yang dipautkan, kemudian jalankan:

```powershell
python client.py --launch --usage-out usage.json
python cost_estimate.py usage.json --prices prices.json --target-requests 1000000
```

Anggaran ini menggunakan saiz vCPU dan memori yang sepadan dengan `infra/main.bicep`. Anggaran ini
tidak menolak geran percuma bulanan kerana geran itu dikongsi oleh setiap
aplikasi dalam langganan anda. Penskalaan linear melebihanggarkan pengkomputeran bagi aplikasi yang sibuk dan
menganggarkannya terlalu rendah apabila `minReplicas` mengekalkan replika melahu tetap berjalan, jadi bandingkan anggaran itu
dengan nombor sebenar jika anda membuat penggunaan.

## Strim berjangka panjang berbanding had pengehosan

Panggilan alat yang pendek sesuai dengan hampir mana-mana hos. Satu `subscriptions/listen` strim pula
berbeza: ia satu permintaan yang responsnya kekal terbuka.

| Soalan | `subscriptions/listen` (protokol) | Azure Container Apps | Azure Functions, pencetus HTTP |
| --- | --- | --- | --- |
| Berapa lama satu permintaan boleh berlangsung? | Tiada had maksimum protokol. Strim kekal terbuka sehingga klien membatalkannya, pelayan menamatkannya atau pengangkutan ditutup. | Pintu masuk [had masa permintaan ialah 240 saat](https://learn.microsoft.com/azure/container-apps/ingress-overview). Pintu masuk Premium, yang berjalan pada profil beban kerja khusus berbayar, menambah [had masa melahu permintaan selama 4–30 minit](https://learn.microsoft.com/azure/container-apps/ingress-environment-configuration#advanced-ingress-settings) (lalai 4). | Fungsi yang dicetuskan HTTP mesti memberikan respons dalam [230 saat](https://learn.microsoft.com/azure/azure-functions/functions-scale#timeout) bagi setiap pelan. Selepas itu pemanggil menerima `502` sementara fungsi terus berjalan. |
| Had pelaksanaan berasingan | Tiada. | Tiada bagi setiap permintaan selain had pintu masuk. Replika berjalan sehingga dikecilkan. | Had masa fungsi: Consumption, 5 minit secara lalai dan maksimum 10 minit. Flex Consumption, Premium dan Dedicated: 30 minit secara lalai. |
| Apa yang berlaku apabila strim tamat tanpa dijangka? | Pengangkutan [ditutup tanpa hasil penyelesaian](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/subscriptions#cancellation). Klien boleh menyambung semula, mesti menghantar `subscriptions/listen` sekali lagi dan sepatutnya mengambil keadaan semasa kerana pemberitahuan yang terlepas tidak dimainkan semula. | Peraturan protokol yang sama. Pengecilan skala atau semakan baharu juga boleh menamatkan strim terbuka. | Peraturan protokol yang sama, tetapi keadaan ini lebih kerap berlaku. |
| Kesesuaian untuk makmal ini | Tidak digunakan. Alat makmal ini ialah panggilan pendek. | Sesuai untuk panggilan pendek. Strim panjang memerlukan klien yang menyambung semula dan mengambil semula data. | Panggilan pendek sesuai. Strim dengar yang berjangka panjang tidak sesuai dengan had HTTP. |

Had pengehosan ialah fakta platform. Sama ada kerap menyambung semula boleh diterima ialah
amalan kejuruteraan, bukannya keperluan protokol. Sama ada had Container Apps selama 240 saat
memutuskan strim yang terus menghantar peristiwa belum disahkan
di sini. Ujinya pada penggunaan anda sendiri sebelum bergantung padanya.

## Pilihan: gunakan Azure Container Apps dengan bajet terhad

> [!IMPORTANT]
> **PENGGUNAAN BELUM DISAHKAN.** Penulis kursus menyusun dan menjalankan lint pada
> `infra/main.bicep` dengan Bicep CLI 0.49.2, tetapi tidak membina imej atau
> laksanakannya. Langkah-langkah ini mewujudkan sumber yang dikenakan bayaran: pendaftaran
> kontena Basic, akaun storan, ruang kerja Log Analytics dan aplikasi
> kontena. Belanjawan menghantar amaran tetapi tidak menghentikan perbelanjaan, dan data kos
> mungkin lewat 8–24 jam. Hapuskan semua sumber apabila anda selesai.

`infra/main.bicep` memastikan penggunaan sumber kecil:

- `minReplicas: 0` secara lalai, supaya aplikasi [berskala turun kepada sifar](https://learn.microsoft.com/azure/container-apps/scale-app)
  dan tidak dikenakan caj penggunaan semasa melahu.
- `maxReplicas: 2`, nilai maksimum yang dibenarkan templat.
- Afiniti sesi `none`, mod semakan tunggal dan 0.25 vCPU dengan 0.5 GiB bagi setiap
  replika.
- Had pengingesan harian Log Analytics dan pengekalan selama 30 hari.
- Belanjawan bulanan dengan amaran pada 50% dan 90% daripada kos sebenar serta pada 100% daripada
  kos ramalan.
- Imej ditarik menggunakan identiti terurus, dan token pembawa rawak dihantar sebagai
  rahsia. Pelayan enggan bermula selain daripada loopback dengan token
  fixture awam.

> [!WARNING]
> Templat melekapkan fail SQLite daripada perkongsian Azure Files. Ini mengehadkan
> latihan ini kepada satu komponen yang berubah-ubah, tetapi SQLite melalui sistem fail rangkaian
> hanya selamat untuk keserentakan rendah, menurut
> [panduan SQLite sendiri](https://www.sqlite.org/useovernet.html). Untuk trafik
> sebenar, letakkan kontrak stor yang sama dalam pangkalan data terurus.

Laksanakan dengan PowerShell 7 dan Azure CLI. `az acr build` membina imej di
Azure, jadi anda tidak memerlukan Docker:

```powershell
cd 11-MCPServerHandsOnLabs/10-Deployment/two-replicas/infra
az login
./deploy.ps1 -ResourceGroup rg-two-replicas -Location <region> -BudgetAmount <amount> -BudgetEmail <you@example.com>
```

Skrip ini mencetak URL MCP dan menetapkan `TWO_REPLICAS_TOKEN` serta
`TWO_REPLICAS_BOB_TOKEN` dalam sesi PowerShell anda tanpa mencetaknya.

Untuk mengukur dua replika yang telah dipanaskan, naikkan had minimum hanya semasa pengukuran:

```powershell
az containerapp update --name two-replicas --resource-group rg-two-replicas --min-replicas 2
cd ../solution/python
python client.py --url <mcp-url>
az containerapp update --name two-replicas --resource-group rg-two-replicas --min-replicas 0
```

Untuk mengukur permulaan sejuk, tunggu sehingga aplikasi berskala turun kepada sifar. Pengecilan skala
berlaku selepas tempoh bertenang, jadi semak dengan
`az containerapp replica list --name two-replicas --resource-group rg-two-replicas`.
Kemudian jalankan klien sekali lagi. Permintaan pertamanya merangkumi permulaan replika.

Nama replika diperoleh daripada pemboleh ubah `CONTAINER_APP_REPLICA_NAME` persekitaran.
Operasi stor dan korelasi surihan diperoleh daripada
[log konsol dalam Log Analytics](https://learn.microsoft.com/azure/container-apps/log-monitoring):

```kusto
ContainerAppConsoleLogs_CL
| where ContainerAppName_s == "two-replicas"
| extend e = parse_json(Log_s)
| where tostring(e.event) == "tool_call"
| summarize calls = count(), read_tx = sum(toint(e.store_read_tx)),
    write_tx = sum(toint(e.store_write_tx)) by replica = tostring(e.replica)
```

```kusto
ContainerAppConsoleLogs_CL
| extend e = parse_json(Log_s)
| where tostring(e.trace_id) == "<trace-id>"
| project TimeGenerated, replica = tostring(e.replica), jsonrpc_id = tostring(e.jsonrpc_id),
    parent_span_id = tostring(e.parent_span_id), outcome = tostring(e.outcome)
```

Ukur kos sebenar dalam portal Azure: buka **Pengurusan Kos** > **Analisis
kos**, tetapkan skop kepada kumpulan sumber anda, kumpulkan mengikut **meter**, dan gunakan
butiran harian. Bandingkannya dengan `cost_estimate.py` output anda dan laraskan
andaian anda. Berikan masa sehari untuk data tiba.

Hapuskan semua sumber:

```powershell
./deploy.ps1 -ResourceGroup rg-two-replicas -Teardown
az group exists --name rg-two-replicas
```

Arahan kedua mencetak `false` apabila pemadaman selesai.

## Pengesahan

Jalankan ujian daripada `solution/python`:

```powershell
python -m pytest -q test_two_replicas.py
```

Hasil yang dijangka: `7 passed`. Setiap ujian memulakan pasangan replika sendiri, jadi
suite mengambil masa seminit atau dua. Tambahkan `-s` untuk melihat jadual kependaman.

| Kriteria | Ujian |
| --- | --- |
| Panggilan berselang-seli antara dua proses, dan pemegang daripada satu replika berfungsi pada replika yang lain tanpa pengepala sesi | `test_calls_alternate_and_handle_works_on_both_replicas` |
| Prinsipal lain ditolak pada kedua-dua replika, dan permintaan tanpa token menerima `401` | `test_other_principal_is_denied_on_either_replica` |
| Matikan replika yang mencipta pemegang, teruskan kerja pada replika yang satu lagi, mulakannya semula dan baca keadaan yang sama pada kedua-duanya; bob masih ditolak | `test_recycling_a_replica_preserves_authorized_state` |
| Kerosakan selepas komit dicuba semula dengan JSON-RPC baharu `id` dan kunci operasi yang sama, tanpa item pendua; penggunaan semula kunci dengan argumen berbeza ditolak | `test_retry_after_crash_uses_new_jsonrpc_id_and_no_duplicate` |
| Satu ID surihan menghubungkan pengimbang dan kedua-dua replika; permintaan yang cacat `traceparent` memulakan surihan baharu | `test_traceparent_correlates_spans_across_replicas` |
| Kependaman sejuk dan panas, permintaan bagi setiap replika dan operasi stor diukur, dikira dengan tiga cara dan dimasukkan ke dalam anggaran berlabel | `test_measures_cold_warm_latency_call_counts_and_store_ops` |
| Replika yang diikat selain daripada loopback menolak token fixture awam | `PublicModeTest.test_public_mode_refuses_fixture_credentials` |

Uji pemahaman anda:

- Mengapa pengimbang boleh beralih kepada replika lain apabila berlaku ralat sambungan tetapi tidak selepas ia
  menghantar permintaan?
- Apakah masalah yang akan timbul jika percubaan semula menggunakan kunci operasi yang sama tetapi menukar
  item?
- Nombor yang manakah dalam jadual akan berubah di Azure, dan yang manakah akan kekal
  sama?

## Asal usul sumber

Spesifikasi (2026-07-28):

- [Sifat tanpa keadaan](https://modelcontextprotocol.io/specification/2026-07-28/basic#statelessness)
  dan [`_meta` konteks surihan](https://modelcontextprotocol.io/specification/2026-07-28/basic#_meta)
- [Pengangkutan HTTP boleh distrim](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http)
- [Langganan dan pembatalan](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/subscriptions)

SDK Python `mcp==2.3.0`
([keluaran](https://github.com/modelcontextprotocol/python-sdk/releases/tag/v2.3.0)):

- `MCPServer(...)`, `tool()`, dan `streamable_http_app()` dengan
  `stateless_http=True` dan `json_response=True`:
  `src/mcp/server/mcpserver/server.py`.
- `Context.request_context.meta` membawa `_meta`, termasuk
  `traceparent`: `src/mcp/server/mcpserver/context.py` dan
  `src/mcp/server/context.py`.
- JSON-RPC baharu `id` bagi setiap permintaan: `src/mcp/shared/jsonrpc_dispatcher.py`.
- Ralat `502` daripada pengimbang dipaparkan sebagai `MCPError` dengan kod `-32603`:
  `src/mcp/client/streamable_http.py`.

Azure, di Microsoft Learn:

- [Gambaran keseluruhan ingress](https://learn.microsoft.com/azure/container-apps/ingress-overview),
  [afiniti sesi](https://learn.microsoft.com/azure/container-apps/sticky-sessions),
  dan [tetapan ingress persekitaran](https://learn.microsoft.com/azure/container-apps/ingress-environment-configuration)
- [Peraturan penskalaan dan had replika](https://learn.microsoft.com/azure/container-apps/scale-app),
  [probe kesihatan](https://learn.microsoft.com/azure/container-apps/health-probes),
  dan [lekap storan Azure Files](https://learn.microsoft.com/azure/container-apps/storage-mounts)
- [Pengebilan dan geran percuma](https://learn.microsoft.com/azure/container-apps/billing)
  dan [pemboleh ubah persekitaran terbina dalam](https://learn.microsoft.com/azure/container-apps/environment-variables)
- [Had masa Azure Functions](https://learn.microsoft.com/azure/azure-functions/functions-scale#timeout)
  dan [had pencetus HTTP](https://learn.microsoft.com/azure/azure-functions/functions-bindings-http-webhook-trigger)
- [Cipta belanjawan](https://learn.microsoft.com/azure/cost-management-billing/costs/tutorial-acm-create-budgets)
  dan [had harian Log Analytics](https://learn.microsoft.com/azure/azure-monitor/logs/daily-cap)
- Harga: [Container Apps](https://azure.microsoft.com/pricing/details/container-apps/),
  [Azure Files](https://azure.microsoft.com/pricing/details/storage/files/), dan
  [Azure Monitor](https://azure.microsoft.com/pricing/details/monitor/)

Pengarang kursus menyusun dan menjalankan lint pada `infra/main.bicep` (Bicep CLI 0.49.2,
tiada amaran) serta menghuraikan `infra/deploy.ps1` tanpa ralat. Perkara yang belum disahkan:
pelaksanaan templat, pembinaan imej, pelaksanaan skrip penggunaan,
penguncian SQLite pada Azure Files, pemadaman belanjawan, pertanyaan KQL, kos sebenar,
dan cara Container Apps atau Functions mengendalikan `subscriptions/listen`
strim yang panjang.

## Langkah seterusnya

Kembali ke [makmal 10, strategi penggunaan](../README.md), atau baca
[menskalakan aplikasi MCP tanpa keadaan](../../../05-AdvancedTopics/mcp-scaling/README.md)
untuk corak penggunaan produksi.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan perkhidmatan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Walaupun kami berusaha untuk ketepatan, sila ambil maklum bahawa terjemahan automatik mungkin mengandungi kesilapan atau ketidaktepatan. Dokumen asal dalam bahasa asalnya harus dianggap sebagai sumber yang sahih. Untuk maklumat penting, terjemahan oleh manusia profesional adalah disyorkan. Kami tidak bertanggungjawab terhadap sebarang salah faham atau salah tafsir yang timbul daripada penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->