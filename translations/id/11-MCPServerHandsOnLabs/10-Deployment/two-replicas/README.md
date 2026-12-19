# Jalankan panggilan yang sama pada dua replika nyata

> Pelajaran ini menargetkan [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Materi pilihan ini mengembangkan [lab 10, strategi deployment](../README.md). Anda memulai
dua server MCP sebagai proses sistem operasi terpisah, menempatkan proxy round-robin
di depannya, dan memberi keduanya satu penyimpanan bersama. Lalu Anda sengaja membuat salah satunya gagal
dan memastikan pemanggil Anda tidak menyadarinya.

Bayangkan tempat penitipan mantel dengan dua petugas dan satu rak. Nomor tiket Anda ada
di rak, bukan dalam ingatan salah satu petugas, jadi petugas mana pun dapat mengambil
mantel Anda. Petugas tetap memeriksa bahwa tiket itu milik Anda. Jika salah satu petugas
beristirahat, petugas lainnya tetap bekerja menggunakan rak yang sama.

Sediakan waktu 45–60 menit untuk bagian lokal. Bagian Azure bersifat opsional.

## Yang akan Anda pelajari

- Mengapa server 2026-07-28 tidak memerlukan afinitas sesi, dan apa yang menggantikannya.
- Bagaimana handle yang diterbitkan server tetap terikat pada pemanggil yang membuatnya, di
  setiap replika.
- Cara mencoba ulang dengan aman ketika replika mati setelah melakukan commit: sebuah JSON-RPC baru
  `id`, kunci operasi aplikasi yang sama, dan tanpa efek samping duplikat.
- Bagaimana `traceparent` W3C `_meta` memungkinkan Anda menggabungkan span dari berbagai
  replika.
- Cara mengukur latensi saat cold dan warm, panggilan per replika, dan operasi penyimpanan, lalu mengubah jumlahnya menjadi
  perkiraan biaya *perkiraan*.
- Mengapa `subscriptions/listen` aliran panjang dan batas waktu serverless mengarah ke
  arah yang berbeda.

## Prasyarat

- Selesaikan [permintaan stateless dan handle eksplisit](../../../03-GettingStarted/17-stateless-core/README.md).
  Lab ini memindahkan replika dalam prosesnya ke proses nyata.
- Baca [subscription dan peristiwa perubahan](../../../03-GettingStarted/19-subscriptions/README.md)
  untuk melihat tabel perbandingan nanti di lab ini.
- CPython 3.13.17 (target kursus) dan `mcp==2.3.0`. Proses yang direkam
  di bawah menggunakan CPython 3.13.14 di Windows.
- Tidak perlu Docker, akun cloud, API model, atau kredensial untuk bagian lokal.

## Cara kerja fixture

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

| File | Peran |
| --- | --- |
| `server.py` | Satu replika. Streamable HTTP stateless `MCPServer` dengan respons JSON. Tools `create_basket`, `add_item`, dan `view_basket`. Memetakan token bearer ke principal, menambahkan `x-replica` dan `x-replica-pid` header respons, serta menyediakan `/healthz`. |
| `balancer.py` | Proxy terbalik round-robin kecil. Proxy ini tidak pernah mengikat pemanggil ke replika tertentu. Jika tidak dapat terhubung, proxy mencoba replika berikutnya. Jika replika mati setelah permintaan dikirim, proxy mengembalikan `502` dengan `x-upstream-error: after-send`, karena proxy tidak dapat mengetahui apakah tool sudah melakukan commit. |
| `fleet.py` | Menjalankan kedua replika dan load balancer pada port loopback sementara, menunggu `/healthz` dengan batas waktu, dan menghentikan atau memulai ulang replika. |
| `client.py` | Menjalankan skenario, mencatat replika yang menangani setiap permintaan, mencoba ulang dengan aman, dan mencetak pengukuran. |
| `cost_estimate.py` | Mengubah jumlah terukur menjadi perkiraan biaya berlabel. |
| `test_two_replicas.py` | Tujuh pengujian yang membuktikan invariannya. |
| `Dockerfile`, `../infra/` | Deployment opsional ke Azure Container Apps. Tidak dijalankan oleh pembuat kursus. |

Load balancer merupakan proses terpisah, bukan round-robin sisi klien. Sebuah
loop sisi klien dapat memilih replika sendiri, tetapi klien Anda kemudian akan mengetahui
keberadaan replika, padahal itulah yang disembunyikan oleh load balancer sungguhan. Dengan proxy,
klien melihat satu URL, seperti halnya di Azure.

## Jalankan

Dari root repositori:

```powershell
cd 11-MCPServerHandsOnLabs/10-Deployment/two-replicas/solution/python
python -m pip install -r requirements.txt "pytest>=9.2.0,<10"
python client.py --launch
```

Di macOS atau Linux, gunakan `python3` jika `python` tidak ada di PATH Anda.

### Output yang diharapkan

ID proses, port, ID trace, dan durasi berbeda di setiap proses. Urutan replika
dapat dimulai dengan `B`. Ini berasal dari proses yang direkam:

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

Setiap `[A#9:502 -> B#10:200]` catatan memuat replika, JSON-RPC `id`, dan
status HTTP untuk setiap percobaan. Kode keluar Windows untuk proses yang dihentikan adalah
`1`. Kode keluar `70` berasal dari hook pengujian yang membuat replika crash setelah
melakukan commit.

## Mengapa afinitas sesi tidak diperlukan

Spesifikasi menetapkan MCP sebagai protokol stateless. Dalam
[Statelessness](https://modelcontextprotocol.io/specification/2026-07-28/basic#statelessness),
server **SEBAIKNYA TIDAK** mengharuskan klien menggunakan ulang koneksi atau
proses yang sama, dan status yang berlaku lintas permintaan **HARUS** dirujuk dengan sebuah
identifier eksplisit yang dikirimkan klien pada setiap permintaan. Transport
[Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http)
menghapus sesi tingkat protokol, jadi tidak ada `Mcp-Session-Id` yang perlu dijadikan dasar perutean.

Dengan demikian, kode Anda menangani dua hal:

1. **Simpan status di luar proses.** Kedua replika membuka file SQLite yang sama.
   Setiap pemanggilan tool membuka transaksi singkatnya sendiri, dan penulisan menggunakan
   `BEGIN IMMEDIATE`, sehingga kedua proses tidak pernah menyela penulisan yang belum selesai.
2. **Otorisasi setiap penggunaan handle.** `create_basket` mengembalikan sebuah
   yang sulit ditebak `basket_id`, dan penyimpanan mencatat principal pemilik
   handle tersebut. `view_basket` dan `add_item` mencari keranjang *serta* pemiliknya. bob
   mendapatkan `Basket unavailable` jawaban yang sama untuk keranjang milik orang lain maupun
   keranjang yang tidak ada, sehingga kesalahan tersebut tidak mengonfirmasi bahwa handle itu
   benar-benar ada.

Karena kedua tugas ditangani oleh kode dan data, pengaturan Azure Container Apps untuk
[afinitas sesi](https://learn.microsoft.com/azure/container-apps/sticky-sessions)
tetap menggunakan nilai default-nya, `none`.

## Ganti replika dan pertahankan status

`fleet.kill("A")` mengakhiri proses replika A. Upaya koneksi load balancer
gagal, jadi load balancer mengirimkan permintaan ke B, yang membaca keranjang dari penyimpanan.
`fleet.restart("A")` memulai proses baru dengan ID proses baru dan
port baru, lalu load balancer diberi tahu alamat baru tersebut. A yang dimulai ulang kemudian menangani
keranjang yang tidak pernah dilihatnya dibuat. Inilah sifat scale-out: tidak ada replika
yang memiliki apa pun.

## Coba ulang tanpa efek samping duplikat

Kegagalan yang berbahaya terjadi ketika replika melakukan commit lalu mati sebelum
memberikan respons. Hook pengujian melakukan hal itu untuk pemanggilan `cheese` :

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

Dua aturan membuat percobaan ulang aman:

- **JSON-RPC baru `id` untuk setiap percobaan.** Kolom `id` hanya memasangkan respons
  dengan permintaannya. Spesifikasi mengharuskan nilainya berbeda dari permintaan apa pun
  yang masih ditunggu pengirim, tetapi tidak menjelaskan apakah pekerjaan tersebut
  sudah terjadi. SDK membuat `id` baru untuk setiap percobaan, jadi jangan
  gunakan `id` untuk mendeteksi duplikat.
- **Kunci operasi yang sama untuk maksud yang sama.** `add_item` dan
  `create_basket` wajibkan adanya `operation_key`. Penyimpanan menyimpan setiap kunci untuk setiap
  principal, beserta sidik jari argumen dan hasilnya, dalam transaksi yang sama
  dengan perubahan. Pengulangan dengan argumen yang sama mengembalikan
  hasil tersimpan dengan `replayed: true`. Pengulangan dengan *argumen berbeda* akan
  ditolak dengan `Operation key already used for a different request`.

`client.py` hanya mencoba ulang tool hanya-baca atau panggilan yang membawa kunci operasi.
Kunci dan keranjang kedaluwarsa, sehingga ukuran penyimpanan tetap terbatas.

## Korelasikan trace di seluruh replika

Spesifikasi menetapkan `traceparent`, `tracestate`, dan `baggage` kunci
dalam [`_meta`](https://modelcontextprotocol.io/specification/2026-07-28/basic#_meta)
untuk W3C Trace Context. `client.py` mengirimkan satu ID trace untuk seluruh `cheese`
operasi dan ID span baru untuk setiap percobaan:

```python
meta = {"traceparent": f"00-{trace_id}-{span_id}-01"}
```

Load balancer mencatat ID trace yang diteruskannya, dan setiap replika menulis baris log JSON
`tool_call` dengan `trace_id`, `parent_span_id`, `jsonrpc_id`, dan
`operation_key`. Pada output yang diharapkan, replika A mencatat percobaan yang melakukan commit
dan replika B mencatat pemutaran ulang, keduanya dengan trace
`ba68082fee58d280957fa593d06a6a0d`. Cari ID itu dan Anda akan mendapatkan kedua span.
Nilai `traceparent` yang formatnya salah diabaikan, dan replika memulai trace baru.

Lab ini menulis baris log alih-alih mengekspor span OpenTelemetry, sehingga Anda
dapat membacanya tanpa collector. Nama field-nya sesuai dengan yang akan dikirimkan
oleh exporter.

## Ukur latensi, panggilan, dan operasi penyimpanan

Tabel latensi memiliki satu baris untuk setiap *proses replika*, sehingga replika yang dimulai ulang
mendapat baris baru:

- **Waktu startup (ms)**: dari proses dimulai hingga menjadi `/healthz`.
- **Waktu cold (ms)**: permintaan MCP pertama yang ditangani proses tersebut.
- **P50 warm (ms)**: median dari permintaan lainnya.
- **Permintaan** dan **operasi penyimpanan**: yang dihitung oleh klien, oleh setiap
  rute replika, `/stats` serta baris log. Pengujian memeriksa bahwa
  ketiganya cocok.

Ini adalah pengukuran loopback pada satu mesin. Pengukuran ini menunjukkan ke mana waktu digunakan,
seperti untuk startup interpreter, tetapi bukan latensi cloud. Pengujian memeriksa
invarian, bukan ambang waktu: kedua replika menangani permintaan, dan status tetap ada.

## Perkirakan biaya berdasarkan hasil pengukuran

`cost_estimate.py` adalah sebuah **perkiraan**, yang diberi label sebagai praktik rekayasa. Perkiraan ini
bukan tagihan, daftar harga, atau persyaratan protokol:

```text
quantity                = measured count x (target requests / measured requests)
vCPU-seconds            = replica seconds x vCPU per replica
GiB-seconds             = replica seconds x memory GiB per replica
million requests        = requests / 1,000,000
store transactions      = read transactions + write transactions
log GB                  = log bytes / 1,000,000,000
estimate                = sum of (quantity x unit price you supply)
```

Kursus ini tidak menyertakan harga karena harga berubah dan bergantung pada wilayah serta
mata uang. Salin `prices.example.json` ke `prices.json`, isi harga satuan
dari halaman harga Azure yang ditautkan, lalu jalankan:

```powershell
python client.py --launch --usage-out usage.json
python cost_estimate.py usage.json --prices prices.json --target-requests 1000000
```

Perkiraan ini menggunakan ukuran vCPU dan memori yang sesuai dengan `infra/main.bicep`. Perkiraan ini
tidak mengurangi kuota gratis bulanan karena kuota tersebut digunakan bersama oleh setiap
aplikasi dalam langganan Anda. Penskalaan linear melebih-lebihkan komputasi untuk aplikasi yang sibuk dan
meremehkannya ketika `minReplicas` membiarkan replika idle tetap berjalan, jadi bandingkan perkiraan ini
dengan angka nyata jika Anda melakukan deployment.

## Aliran berumur panjang versus batas hosting

Panggilan tool singkat cocok untuk hampir semua host. Sebuah `subscriptions/listen` aliran
berbeda: ini satu permintaan yang responsnya tetap terbuka.

| Pertanyaan | `subscriptions/listen` (protokol) | Azure Container Apps | Azure Functions, pemicu HTTP |
| --- | --- | --- | --- |
| Berapa lama satu permintaan dapat berlangsung? | Tidak ada batas maksimum protokol. Aliran tetap terbuka hingga klien membatalkannya, server mengakhirinya, atau transport ditutup. | Batas waktu permintaan [Ingress adalah 240 detik](https://learn.microsoft.com/azure/container-apps/ingress-overview). Ingress Premium, yang berjalan pada profil workload khusus berbayar, menambahkan [batas waktu permintaan idle selama 4–30 menit](https://learn.microsoft.com/azure/container-apps/ingress-environment-configuration#advanced-ingress-settings) (default 4). | Fungsi dengan pemicu HTTP harus merespons dalam [230 detik](https://learn.microsoft.com/azure/azure-functions/functions-scale#timeout) pada paket apa pun. Setelah itu, pemanggil menerima `502` sementara fungsi terus berjalan. |
| Batas eksekusi terpisah | Tidak ada. | Tidak ada batas per permintaan selain ingress. Replika berjalan hingga diskalakan masuk. | Batas waktu fungsi: Consumption 5 menit secara default, maksimum 10. Flex Consumption, Premium, dan Dedicated: 30 menit secara default. |
| Apa yang terjadi ketika aliran berakhir secara tak terduga? | Transport [ditutup tanpa hasil penyelesaian](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/subscriptions#cancellation). Klien dapat tersambung kembali, harus mengirim `subscriptions/listen` lagi, dan sebaiknya mengambil status terkini karena notifikasi yang terlewat tidak diputar ulang. | Aturan protokolnya sama. Scale-in atau revisi baru juga dapat mengakhiri aliran yang masih terbuka. | Aturan protokolnya sama, tetapi hal ini jauh lebih sering terjadi. |
| Kesesuaian untuk lab ini | Tidak digunakan. Tool di lab ini adalah panggilan singkat. | Cocok untuk panggilan singkat. Aliran panjang memerlukan klien yang tersambung kembali dan mengambil ulang data. | Panggilan singkat cocok. Aliran listen yang berumur panjang tidak sesuai dengan batas HTTP. |

Batas hosting adalah fakta platform. Apakah sering tersambung kembali dapat diterima merupakan
praktik rekayasa, bukan persyaratan protokol. Apakah batas 240 detik
di Container Apps memutus aliran yang terus mengirimkan peristiwa belum diverifikasi
di sini. Uji pada deployment Anda sendiri sebelum mengandalkannya.

## Opsional: lakukan deployment ke Azure Container Apps dengan anggaran terbatas

> [!IMPORTANT]
> **DEPLOYMENT BELUM DIVERIFIKASI.** Pembuat kursus mengompilasi dan menjalankan lint pada
> `infra/main.bicep` dengan Bicep CLI 0.49.2, tetapi tidak membangun image atau
> terapkan. Langkah-langkah ini membuat sumber daya berbayar: registri kontainer Basic
> akun penyimpanan, ruang kerja Log Analytics, dan
> aplikasi kontainer. Anggaran mengirimkan peringatan, tetapi tidak menghentikan pengeluaran, dan data biaya
> dapat terlambat 8–24 jam. Hapus semua sumber daya setelah selesai.

`infra/main.bicep` menjaga deployment tetap kecil:

- `minReplicas: 0` secara default, sehingga aplikasi [diskalakan hingga nol](https://learn.microsoft.com/azure/container-apps/scale-app)
  dan tidak dikenai biaya penggunaan saat tidak aktif.
- `maxReplicas: 2`, batas maksimum yang diizinkan templat.
- Afinitas sesi `none`, mode revisi tunggal, dan 0,25 vCPU dengan 0,5 GiB per
  replika.
- Batas penyerapan harian Log Analytics dan retensi 30 hari.
- Anggaran bulanan dengan peringatan pada 50% dan 90% dari biaya aktual serta 100% dari
  perkiraan biaya.
- Image ditarik menggunakan identitas terkelola, dan token bearer acak diteruskan sebagai
  rahasia. Server menolak untuk memulai jika terikat di luar loopback dengan token
  fixture publik.

> [!WARNING]
> Templat memasang berkas SQLite dari berbagi Azure Files. Ini membuat
> latihan ini hanya memiliki satu komponen yang bergerak, tetapi SQLite melalui sistem berkas jaringan
> hanya aman untuk konkurensi rendah, menurut
> [panduan SQLite sendiri](https://www.sqlite.org/useovernet.html). Untuk
> lalu lintas nyata, gunakan kontrak penyimpanan yang sama di basis data terkelola.

Lakukan deployment dengan PowerShell 7 dan Azure CLI. `az acr build` membangun image di
Azure, jadi Anda tidak memerlukan Docker:

```powershell
cd 11-MCPServerHandsOnLabs/10-Deployment/two-replicas/infra
az login
./deploy.ps1 -ResourceGroup rg-two-replicas -Location <region> -BudgetAmount <amount> -BudgetEmail <you@example.com>
```

Skrip mencetak URL MCP dan mengatur `TWO_REPLICAS_TOKEN` serta
`TWO_REPLICAS_BOB_TOKEN` di sesi PowerShell Anda tanpa mencetak nilainya.

Untuk mengukur dua replika yang sudah aktif, naikkan batas minimum hanya selama pengukuran:

```powershell
az containerapp update --name two-replicas --resource-group rg-two-replicas --min-replicas 2
cd ../solution/python
python client.py --url <mcp-url>
az containerapp update --name two-replicas --resource-group rg-two-replicas --min-replicas 0
```

Untuk mengukur cold start, tunggu hingga aplikasi diskalakan ke nol. Penskalaan masuk
terjadi setelah periode jeda, jadi periksa dengan
`az containerapp replica list --name two-replicas --resource-group rg-two-replicas`.
Lalu jalankan klien lagi. Permintaan pertamanya mencakup waktu startup replika.

Nama replika berasal dari variabel lingkungan `CONTAINER_APP_REPLICA_NAME` .
Operasi penyimpanan dan korelasi trace berasal dari
[log konsol di Log Analytics](https://learn.microsoft.com/azure/container-apps/log-monitoring):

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

Ukur biaya nyata di portal Azure: buka **Manajemen Biaya** > **Biaya
analisis**, atur cakupan ke grup sumber daya Anda, kelompokkan menurut **Meter**, dan gunakan
granularitas harian. Bandingkan dengan output `cost_estimate.py` Anda dan sesuaikan
asumsi Anda. Tunggu sehari hingga data tersedia.

Hapus semua sumber daya:

```powershell
./deploy.ps1 -ResourceGroup rg-two-replicas -Teardown
az group exists --name rg-two-replicas
```

Perintah kedua mencetak `false` setelah penghapusan selesai.

## Verifikasi

Jalankan pengujian dari `solution/python`:

```powershell
python -m pytest -q test_two_replicas.py
```

Hasil yang diharapkan: `7 passed`. Setiap pengujian memulai sepasang replika sendiri, jadi
rangkaian pengujian memerlukan satu atau dua menit. Tambahkan `-s` untuk melihat tabel latensi.

| Kriteria | Pengujian |
| --- | --- |
| Panggilan bergantian antara dua proses, dan handle dari satu replika berfungsi di replika lain tanpa header sesi | `test_calls_alternate_and_handle_works_on_both_replicas` |
| Principal lain ditolak di kedua replika, dan permintaan tanpa token mendapat `401` | `test_other_principal_is_denied_on_either_replica` |
| Hentikan replika yang membuat handle, lanjutkan bekerja di replika lain, mulai ulang replika tersebut, lalu baca status yang sama di keduanya; bob tetap ditolak | `test_recycling_a_replica_preserves_authorized_state` |
| Crash setelah commit dicoba ulang dengan JSON-RPC baru `id` dan kunci operasi yang sama, tanpa item duplikat; penggunaan ulang kunci dengan argumen berbeda ditolak | `test_retry_after_crash_uses_new_jsonrpc_id_and_no_duplicate` |
| Satu ID trace menghubungkan penyeimbang beban dan kedua replika; permintaan yang formatnya salah `traceparent` memulai trace baru | `test_traceparent_correlates_spans_across_replicas` |
| Latensi cold dan warm, permintaan per replika, serta operasi penyimpanan diukur, dihitung dengan tiga cara, dan dimasukkan ke estimasi berlabel | `test_measures_cold_warm_latency_call_counts_and_store_ops` |
| Replika yang terikat di luar loopback menolak token fixture publik | `PublicModeTest.test_public_mode_refuses_fixture_credentials` |

Uji pemahaman Anda:

- Mengapa penyeimbang beban dapat melakukan failover saat terjadi kesalahan koneksi, tetapi tidak setelah ia
  mengirimkan permintaan?
- Apa yang akan bermasalah jika percobaan ulang menggunakan kembali kunci operasi, tetapi mengubah
  itemnya?
- Angka mana di tabel yang akan berubah di Azure, dan mana yang akan tetap
  sama?

## Asal sumber

Spesifikasi (2026-07-28):

- [Statelessness](https://modelcontextprotocol.io/specification/2026-07-28/basic#statelessness)
  dan [`_meta` konteks trace](https://modelcontextprotocol.io/specification/2026-07-28/basic#_meta)
- [Transport HTTP yang dapat dialirkan](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http)
- [Langganan dan pembatalan](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/subscriptions)

SDK Python `mcp==2.3.0`
([rilis](https://github.com/modelcontextprotocol/python-sdk/releases/tag/v2.3.0)):

- `MCPServer(...)`, `tool()`, dan `streamable_http_app()` dengan
  `stateless_http=True` dan `json_response=True`:
  `src/mcp/server/mcpserver/server.py`.
- `Context.request_context.meta` membawa `_meta`klien, termasuk
  `traceparent`: `src/mcp/server/mcpserver/context.py` dan
  `src/mcp/server/context.py`.
- JSON-RPC baru `id` per permintaan: `src/mcp/shared/jsonrpc_dispatcher.py`.
- Sebuah `502` dari penyeimbang beban ditampilkan sebagai `MCPError` dengan kode `-32603`:
  `src/mcp/client/streamable_http.py`.

Azure, di Microsoft Learn:

- [Ikhtisar ingress](https://learn.microsoft.com/azure/container-apps/ingress-overview),
  [afinitas sesi](https://learn.microsoft.com/azure/container-apps/sticky-sessions),
  dan [pengaturan ingress lingkungan](https://learn.microsoft.com/azure/container-apps/ingress-environment-configuration)
- [Aturan penskalaan dan batas replika](https://learn.microsoft.com/azure/container-apps/scale-app),
  [probe kesehatan](https://learn.microsoft.com/azure/container-apps/health-probes),
  dan [mount penyimpanan Azure Files](https://learn.microsoft.com/azure/container-apps/storage-mounts)
- [Penagihan dan kredit gratis](https://learn.microsoft.com/azure/container-apps/billing)
  dan [variabel lingkungan bawaan](https://learn.microsoft.com/azure/container-apps/environment-variables)
- [Batas waktu Azure Functions](https://learn.microsoft.com/azure/azure-functions/functions-scale#timeout)
  dan [batas pemicu HTTP](https://learn.microsoft.com/azure/azure-functions/functions-bindings-http-webhook-trigger)
- [Buat anggaran](https://learn.microsoft.com/azure/cost-management-billing/costs/tutorial-acm-create-budgets)
  dan [batas harian Log Analytics](https://learn.microsoft.com/azure/azure-monitor/logs/daily-cap)
- Harga: [Container Apps](https://azure.microsoft.com/pricing/details/container-apps/),
  [Azure Files](https://azure.microsoft.com/pricing/details/storage/files/), dan
  [Azure Monitor](https://azure.microsoft.com/pricing/details/monitor/)

Penulis kursus mengompilasi dan melakukan lint pada `infra/main.bicep` (Bicep CLI 0.49.2,
tanpa peringatan) dan mem-parse `infra/deploy.ps1` tanpa kesalahan. Yang belum diverifikasi:
deployment templat, pembuatan image, eksekusi skrip deployment,
penguncian SQLite di Azure Files, penghapusan anggaran, kueri KQL, biaya nyata,
dan cara Container Apps atau Functions menangani `subscriptions/listen`
aliran yang panjang.

## Langkah berikutnya

Kembali ke [lab 10, strategi deployment](../README.md), atau baca
[menskalakan aplikasi MCP stateless](../../../05-AdvancedTopics/mcp-scaling/README.md)
untuk pola produksi.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan layanan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Meskipun kami berupaya untuk mencapai akurasi, harap diketahui bahwa terjemahan otomatis mungkin mengandung kesalahan atau ketidakakuratan. Dokumen asli dalam bahasa aslinya harus dianggap sebagai sumber yang sah. Untuk informasi penting, disarankan menggunakan terjemahan profesional oleh manusia. Kami tidak bertanggung jawab atas kesalahpahaman atau penafsiran yang keliru yang timbul dari penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->