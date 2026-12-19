# Simpan katalog dalam cache tanpa membagikan data tenant

Pelajaran ini ditujukan untuk [spesifikasi MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Tingkat:** Menengah. **Perkiraan waktu:** 45–60 menit, tidak termasuk penyiapan
dan pengunduhan. Gunakan CPython `3.13.17` dan `mcp` SDK resmi `2.3.0`.

Sebelum memulai, selesaikan [pelajaran paginasi](../pagination/README.md).
Pelajaran ini menggunakan ide katalog dan perintah yang sama.

Pelajari cara server memberi tahu klien berapa lama hasil tetap segar dan siapa yang boleh
menggunakannya kembali. Lalu lihat klien SDK menyajikan pembacaan berulang dari cache-nya. Contoh
server [yang dapat dijalankan](../../../../04-PracticalImplementation/caching/server.py) dan [klien](../../../../04-PracticalImplementation/caching/client.py) menggunakan SDK resmi.
Port [TypeScript](typescript/README.md) menjalankan skenario yang sama dengan
SDK TypeScript.

## Tujuan pembelajaran

- Tetapkan `ttlMs` dan `cacheScope` pada hasil, atau isi nilainya dari petunjuk yang berlaku untuk seluruh server.
- Perkirakan panggilan klien mana yang mencapai server dan mana yang dilayani dari cache,
  lalu buktikan dengan menghitung permintaan.
- Pilih nilai `cache_mode` untuk satu panggilan: `use`, `refresh`, atau `bypass`.
- Simpan hasil privat dalam satu konteks otorisasi ketika penyimpanan cache
  digunakan bersama.
- Batalkan validitas entri yang masih segar saat notifikasi perubahan tiba, dan jangan pernah menyimpan dalam cache
  percobaan ulang (MRTR) yang memerlukan beberapa perjalanan bolak-balik.
- Ukur kestabilan awalan prompt secara terpisah dari rasio cache hit katalog.

## Mengapa menggunakan cache?

Klien sering meminta daftar atau sumber daya yang sama berkali-kali: sebelum setiap
giliran model, setelah tersambung kembali, atau saat pengguna membuka panel. Jika jawabannya
belum berubah, setiap permintaan membuang waktu dan kapasitas server. Spesifikasi
[caching](https://modelcontextprotocol.io/specification/2026-07-28/server/utilities/caching)
(SEP-2549) memungkinkan server menyertakan dua petunjuk pada hasil yang lengkap:

| Kolom | Arti | Contoh dalam pelajaran ini |
| --- | --- | --- |
| `ttlMs` | Berapa milidetik klien boleh menganggap hasil masih segar. `0` berarti langsung kedaluwarsa. | Daftar katalog: `60000`. Status langsung: `0`. |
| `cacheScope` | `"public"` jika hasil tidak memuat data khusus pengguna, `"private"` jika hasil memuatnya. | Item katalog: `public`. Profil: `private`. |

Server **harus** menyertakan petunjuk ini pada hasil lengkap dari
`server/discover`, empat metode daftar, dan `resources/read`. Hasil
`input_required` dari pertukaran
[yang memerlukan beberapa perjalanan bolak-balik](../../03-GettingStarted/18-multi-round-trip/README.md)
tidak dapat disimpan dalam cache.

### TTL bukan interval polling

Anggap `ttlMs` sebagai tanggal batas konsumsi, bukan alarm. Klien memeriksa
kesegaran saat membutuhkan data dan mengambil ulang hanya jika salinannya kedaluwarsa.
Spesifikasi menyatakan bahwa klien **SEBAIKNYA TIDAK** memperlakukan TTL sebagai interval polling
yang memicu pengambilan ulang otomatis di latar belakang. Implementasi yang memilih
untuk melakukan polling **HARUS** menerapkan jitter dan backoff.

Pengujian dingin, hangat, dan kedaluwarsa memeriksa hal ini: saat entri kedaluwarsa,
jumlah permintaan tidak berubah sampai kode Anda membaca entri itu lagi.

## Jalankan contoh lengkap

Dari direktori ini, gunakan Python `3.13.17`:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r ..\samples\python\requirements-test.txt
python client.py
python -m pytest -q ..\samples\python\tests
```

Klien menjalankan server sebagai subproses, membaca beberapa sumber daya lebih dari
sekali, lalu mencetak hasilnya. Setiap respons server menyertakan angka yang
bertambah setiap kali pembacaan mencapai server. Angka yang berulang berarti
klien menyajikan pembacaan itu dari cache-nya:

```json
{
  "supported_versions": ["2026-07-28"],
  "catalog": {"ttl_ms": 60000, "cache_scope": "public"},
  "item_reads": ["Item 001 (response 1)", "Item 001 (response 1)"],
  "live_reads": ["Live status (response 2)", "Live status (response 3)"],
  "profile_reads": [
    "Profile for the signed-in user (response 4)",
    "Profile for the signed-in user (response 4)",
    "Profile for the signed-in user (response 5)",
    "Profile for the signed-in user (response 5)"
  ]
}
```

Keluaran sebenarnya tersebar dalam lebih banyak baris. Bacalah seperti ini:

- Pembacaan item kedua adalah cache hit, jadi nomor responsnya tetap 1.
- Status langsung memiliki `ttlMs: 0`, jadi kedua pembacaan mencapai server.
- Pembacaan profil ketiga menggunakan `cache_mode="refresh"`. Pembacaan itu mengambil respons 5
  dan menyimpannya, sehingga pembacaan keempat menggunakan kembali respons 5.

Jika PowerShell memblokir aktivasi, jalankan `.\.venv\Scripts\python.exe` sebagai pengganti
untuk setiap perintah. `python` untuk setiap perintah.

## Pahami server

[server.py](../../../../04-PracticalImplementation/caching/server.py) menggunakan SDK level rendah `Server` dan menetapkan petunjuk dengan dua
cara:

- **Petunjuk untuk seluruh server.** `cache_hints={"resources/list": CacheHint(ttl_ms=60000, scope="public")}`
  mengisi kedua kolom pada setiap `resources/list` halaman. Spesifikasi mewajibkan
  setiap halaman dalam satu daftar menggunakan nilai `cacheScope`yang sama, dan petunjuk untuk seluruh server
  memastikan hal itu.
- **Nilai per hasil.** Handler `resources/read` mengembalikan `ttl_ms` dan
  `cache_scope` pada setiap `ReadResourceResult`, karena setiap URI memerlukan nilai
  yang berbeda. Kolom yang ditetapkan handler selalu mengungguli petunjuk
  untuk seluruh server.

| Sumber daya | `ttlMs` | `cacheScope` | Alasan |
| --- | --- | --- | --- |
| `catalog://items/001`–`003` | `300000` | `public` | Sama untuk semua orang dan jarang berubah. |
| `account://profile` | `30000` | `private` | Kontennya bergantung pada siapa yang meminta. |
| `status://live` | `0` | `private` | Berubah pada setiap pembacaan. |
| `report://export` | `30000` | `private` | Meminta format melalui pertukaran yang memerlukan beberapa perjalanan bolak-balik terlebih dahulu. Klien tidak pernah menyimpannya dalam cache, apa pun petunjuknya. |

`resources/list` mengembalikan enam sumber daya ini, tiga sekaligus, sehingga
halaman kedua memiliki kursor `catalog-v1:3`. Teks profil dan laporan menyebutkan
pemanggil yang `build_server(caller=...)` menerimanya. Argumen itu mewakili
identitas yang ditentukan middleware autentikasi Anda; nilai bawaannya adalah "pengguna
yang sudah masuk".

Pilih `public` hanya jika hasil tidak memuat apa pun yang khusus bagi pemanggil.
Gateway atau proksi bersama dapat menyajikan hasil publik kepada pengguna mana pun, meskipun
permintaan awal diautentikasi.

## Pahami klien

SDK `Client` menyimpan dalam cache secara default. `Client(server, mode="2026-07-28")` menggunakan penyimpanan dalam memori privat untuk klien tersebut dan mematuhi petunjuk server. Pertahankan
konteks otorisasinya agar tetap sama selama masa pakai klien, bahkan tanpa
penyimpanan bersama. Berikan
untuk menonaktifkan caching. `cache=None` untuk menonaktifkan caching.

Klien hanya menyimpan dalam cache:

- Halaman **pertama** dari `tools/list`, `prompts/list`, `resources/list`, serta
  `resources/templates/list`. Halaman lanjutan yang memiliki kursor selalu mencapai
  server. Kursor berupa string kosong tetap dihitung sebagai kursor, bukan sebagai
  halaman pertama.
- `resources/read` hasil, dengan URI sebagai kuncinya.

Panggilan yang meneruskan `meta` selalu mencapai server, lalu mengganti entri
yang tersimpan dalam cache.

### Jangan pernah menyimpan percobaan ulang MRTR dalam cache

Pertukaran [yang memerlukan beberapa perjalanan bolak-balik](../../03-GettingStarted/18-multi-round-trip/README.md)
menjawab permintaan dengan `resultType: "input_required"`, lalu klien mencoba lagi
dengan `inputResponses` dan `requestState`. Spesifikasi menyatakan bahwa hasil sementara
dengan `resultType: "input_required"` tidak dapat disimpan dalam cache dan tidak membawa petunjuk
caching. Spesifikasi juga menyatakan bahwa hasil dari percobaan ulang permintaan melalui mekanisme
permintaan multi-round-trip—yaitu, permintaan yang membawa
`inputResponses` atau `requestState`—**TIDAK BOLEH** disimpan dalam cache karena hasilnya bergantung pada
masukan yang bukan bagian dari kunci cache.

`report://export` menunjukkan alasannya. Hasil akhirnya membawa `ttlMs: 30000` dan
`cacheScope: "private"`, tetapi teksnya bergantung pada format yang dipilih pengguna.
Jika klien menyimpannya dalam cache hanya berdasarkan URI, pembacaan berikutnya akan menggunakan kembali
jawaban sebelumnya tanpa meminta lagi.

Klien SDK Python mematuhi aturan ini untuk Anda. Klien itu tidak pernah menyimpan hasil
yang diperoleh melalui `input_required`, dan panggilan yang Anda awali dengan
`input_responses` atau `request_state` selalu mencapai server tanpa
membaca atau menulis cache. Setiap putaran dihitung sebagai permintaan nyata: dua
pembacaan atas `report://export` mencapai server sebanyak empat kali.

### Pilih mode cache

Setiap panggilan yang dapat disimpan dalam cache menerima sebuah `cache_mode`:

| `cache_mode` | Membaca cache? | Menulis ke cache? | Gunakan saat |
| --- | --- | --- | --- |
| `"use"` (default) | Ya | Ya | Pembacaan biasa. |
| `"refresh"` | Tidak | Ya | Anda tahu datanya berubah, misalnya setelah melakukan penulisan sendiri. |
| `"bypass"` | Tidak | Tidak | Anda memerlukan jawaban segar sekali saja tanpa mengusik cache. |

### Saat entri dikeluarkan

TTL bukan satu-satunya hal yang membuat entri kedaluwarsa. Klien juga mengeluarkan:

- Halaman pertama daftar saat kursor lanjutan mengembalikan `-32602`
  (`Invalid Params`). Spesifikasi menyatakan bahwa jika kursor menjadi
  tidak valid, klien **SEBAIKNYA** membuang semua halaman yang tersimpan dalam cache dan mengambil ulang dari
  awal.
- Daftar atau sumber daya saat peristiwa perubahan yang cocok tiba melalui
  `subscriptions/listen` aliran. Pelajaran tentang
  [langganan](../../03-GettingStarted/19-subscriptions/README.md)
  menunjukkan alirannya.

### Batalkan validitas saat notifikasi perubahan diterima

Spesifikasi menyatakan bahwa ketika notifikasi yang relevan diterima sementara
respons yang tersimpan dalam cache masih segar, notifikasi tersebut **membatalkan validitas** respons yang tersimpan dalam cache
sehingga harus dianggap langsung kedaluwarsa. Di `2026-07-28`, notifikasi perubahan
tiba melalui sebuah `subscriptions/listen` aliran, jadi Anda hanya menerimanya
selama suatu `client.listen(...)` blok terbuka.

Dalam SDK Python, pembatalan validitas ini dilakukan **secara otomatis**. Anda tidak perlu menulis kode
untuk mengeluarkan entri. Saat aliran listen terbuka, klien mengeluarkan entri yang cocok
sebelum loop Anda menerima peristiwa tersebut:

| Peristiwa | Entri yang dikeluarkan SDK |
| --- | --- |
| Daftar tool berubah | Halaman pertama `tools/list` yang tersimpan dalam cache. |
| Daftar prompt berubah | Halaman pertama `prompts/list` yang tersimpan dalam cache. |
| Daftar sumber daya berubah | Halaman `resources/list` pertama dan `resources/templates/list` pertama yang tersimpan dalam cache. Perubahan daftar tidak mengeluarkan `resources/read` entri. |
| Sumber daya diperbarui | Entri `resources/read` yang tersimpan dalam cache hanya untuk URI tersebut. |

Jadi, pembacaan berikutnya setelah peristiwa itu mencapai server tepat satu kali, dan
pembacaan setelahnya kembali menjadi pembacaan hangat. Jika Anda mengetahui perubahan lewat cara lain,
seperti webhook, teruskan `cache_mode="refresh"` pada pembacaan berikutnya secara manual.

`build_server(bus=...)` menghubungkan sebuah `subscriptions/listen` handler ke bus peristiwa
dalam memori, sehingga pengujian dapat menerbitkan perubahan saat sebuah entri
masih segar.

## Bagikan penyimpanan cache dengan aman

Gateway atau host multi-pengguna yang berbagi penyimpanan harus memisahkan **konteks
otorisasi**, bukan hanya pengguna. Subjek yang sama dapat memiliki cakupan,
tenant, kredensial, atau izin efektif yang berbeda. Spesifikasi menyatakan bahwa cache privat
tidak **boleh** dibagikan lintas konteks otorisasi, termasuk
token akses yang berbeda.

Helper `AuthorizationContext` di [client.py](../../../../04-PracticalImplementation/caching/client.py) membuat partisi
dari penerbit, subjek, tenant, audiens, cakupan efektif, identitas kredensial,
dan revisi kebijakan otorisasi. Helper ini mengurutkan cakupan sebelum melakukan hash pada
kolom, sehingga urutan cakupan tidak mengubah partisi.

Contoh konfigurasi yang dapat dijalankan ini menggunakan **perlengkapan pengujian**, bukan autentikasi
sungguhan. Dalam aplikasi, isi setiap kolom dari middleware autentikasi dan
otorisasi tepercaya setelah memvalidasi kredensial
dan menentukan izin efektif:

```python
from mcp.client.caching import CacheConfig, InMemoryResponseCacheStore
from client import AuthorizationContext

context = AuthorizationContext(
    issuer="https://issuer.example",
    subject="alice",
    tenant="team-a",
    audience="https://contoso.example/mcp",
    scopes=frozenset({"profile:read"}),
    credential_id="fixture-credential-1",
    policy_revision="fixture-policy-1",
)
store = InMemoryResponseCacheStore()
cache = CacheConfig(
    store=store,
    partition=context.cache_partition(),
    target_id="https://contoso.example/mcp",
)
```

- `partition` wajib digunakan dengan penyimpanan khusus. Jangan pernah hanya menggunakan ID
  prinsipal, atau memercayai `clientInfo`, argumen tool, atau klaim token yang belum divalidasi untuk
  memilihnya. Melakukan hash pada kolom tidak memvalidasi kredensial atau memberikan izin.
- `credential_id` adalah pengenal buram yang ditetapkan middleware tepercaya untuk
  satu kredensial yang telah divalidasi. Ubah nilainya saat token dirotasi, meskipun subjek
  dan cakupannya tidak berubah. Jangan masukkan token bearer ke dalam kunci cache atau log.
- `policy_revision` berubah saat otorisasi efektif berubah, misalnya ketika
  izin dicabut tanpa token baru. Contoh ini menggunakan kebijakan berbasis cakupan;
  sertakan peran atau klaim tambahan apa pun yang menjadi dasar kebijakan Anda, atau
  nonaktifkan penggunaan ulang cache jika Anda tidak dapat mengidentifikasi konteks yang setara dengan andal.
- Buat `Client` yang baru dengan partisi baru setiap kali **salah satu** dari
  kolom konteks ini berubah, termasuk ketika cakupan untuk subjek yang sama dikurangi.
  Jangan gunakan kembali klien lama setelah perubahan otorisasi.
- `target_id` mengidentifikasi server. Ini wajib digunakan dengan store kustom saat
  server bukan URL, misalnya subprocess stdio.

Lakukan autentikasi dan otorisasi sebelum mencari data privat yang di-cache. TTL
tidak memperpanjang masa berlaku kredensial, dan `cacheScope` tidak menggantikan
kontrol akses per sumber daya. Teks profil dan nilai konteks lab ini adalah
fixture; lab ini tidak mengimplementasikan validator token atau layanan izin.

> [!WARNING]
> `share_public=True` menyajikan entri yang ditandai server sebagai `"public"` kepada setiap
> partisi yang juga mengaktifkannya. Aktifkan hanya untuk server yang Anda percayai untuk
> memberi label hasilnya dengan benar. Hasil privat yang salah label akan bocor
> antar pengguna. Entri privat tidak pernah dibagikan, apa pun pengaturan ini.

## Hitung permintaan yang mencapai server

Pengujian cache yang hanya memeriksa status klien bisa berhasil, meskipun klien tetap
memanggil server, atau menyajikan data milik satu pemanggil kepada pemanggil lain. Server lab
mencatat setiap permintaan yang diterima handler-nya sebagai `(method, cursor or
URI)` pasangan di `Counters.requests`. Port TypeScript menyimpan catatan yang sama
di `RequestLog`. Setiap pengujian memeriksa catatan tersebut dan menggunakan jam pengujian
alih-alih menunggu hingga TTL habis.

| Skenario | Permintaan yang mencapai server | Pengujian Python | Pengujian TypeScript |
| --- | --- | --- | --- |
| Pembacaan dingin | 1 | `test_cold_warm_and_expired_reads_count_server_requests` | `cold, warm and expired reads count server requests` |
| Pembacaan hangat sebelum TTL habis | 0 tambahan | Pengujian yang sama | Pengujian yang sama |
| Pembacaan setelah kedaluwarsa | 1 tambahan pada pembacaan berikutnya. Kedaluwarsa itu sendiri tidak mengirim apa pun. | Pengujian yang sama | Pengujian yang sama |
| Kursor berbeda | 1 untuk halaman pertama, lalu 1 untuk setiap pemanggilan lanjutan, bahkan jika kursornya berulang | `test_each_distinct_cursor_reaches_the_server` | `the first-page walk is cached and each explicit cursor reaches the server` |
| Kursor kosong `""` | 1, dikirim sebagai kursor. Halaman pertama yang di-cache tidak disajikan. | Pengujian Python yang sama, dan [test_pagination.py](../../../../04-PracticalImplementation/samples/python/tests/test_pagination.py) | `an empty cursor reaches the server and a refresh restarts from the first page` |
| Pergantian pemanggil pada store bersama | 1 per konteks otorisasi untuk profil privat, jadi 2 untuk dua pemanggil. Keduanya tidak pernah melihat entri milik pemanggil lain. | `test_caller_switch_never_serves_another_contexts_private_entry` | `a caller switch never serves another context's private entry` |
| Daftar sumber daya berubah saat daftar masih segar | 1 tambahan, sekali. Pembacaan berikutnya kembali hangat, dan entri pembacaan tetap di-cache. | `test_list_changed_invalidates_a_fresh_entry_once` | `a list change invalidates a fresh list entry once` |
| Sumber daya diperbarui | 1 tambahan hanya untuk URI tersebut | `test_resource_updated_invalidates_only_that_uri` | `a resource update invalidates only that URI` |
| Pertukaran MRTR atau percobaan ulang yang ditanam | Setiap putaran, setiap kali: 2 per pembacaan yang selesai, 1 per percobaan ulang yang ditanam | `test_mrtr_results_and_seeded_retries_are_never_cached` | `MRTR rounds and seeded retries are never cached` |

Port [TypeScript](typescript/README.md) memiliki beberapa perbedaan yang dapat Anda
lihat pada jumlahnya. Kliennya menelusuri setiap halaman saat kursor tidak disertakan
`listResources()` dan meng-cache daftar gabungan, sehingga daftar dingin mengirim dua
permintaan di sini. Klien tidak mengeluarkan halaman yang di-cache saat `-32602`, sehingga lab menyegarkannya
sendiri. Kliennya `readResource()` juga meng-cache hasil yang diperoleh melalui
`input_required`, sehingga lab TypeScript menjalankan putaran MRTR di luar cache.

### Ukur kestabilan awalan prompt secara terpisah

Cache katalog yang terkena hit menghemat permintaan MCP. Cache prompt penyedia model
menghemat hal lain: cache ini menggunakan kembali pekerjaan hanya jika awal prompt
sama persis byte demi byte dengan sebelumnya. Keduanya adalah angka berbeda, jadi
ukurlah secara terpisah.

[client.py](../../../../04-PracticalImplementation/caching/client.py) merender katalog untuk prompt model dengan
`catalog_prompt_prefix()`. Kode ini mempertahankan urutan server dan tidak menyertakan
apa pun yang berubah pada setiap pengambilan. Selama lima giliran model (dingin, hangat, kedaluwarsa,
setelah daftar berubah, lalu hangat lagi),
`test_prompt_prefix_stability_is_measured_separately_from_cache_hits`
mencatat kedua angka:

| Pengukuran | Hasil selama lima giliran | Alasan |
| --- | --- | --- |
| Tingkat hit cache katalog | 2 dari 5 pembacaan halaman pertama | Kedaluwarsa dan perubahan daftar sama-sama memaksa pengambilan ulang. |
| Awalan prompt yang stabil | 1 awalan berbeda | Konten katalog tidak berubah, sehingga pengambilan ulang merender byte yang sama. |
| Awalan dengan cap waktu pengambilan | 5 awalan berbeda | Satu nilai yang berubah-ubah menghalangi penggunaan ulang cache prompt, bahkan saat cache terkena hit. |

Tingkat hit katalog yang rendah tidak harus mengorbankan penggunaan ulang cache prompt, dan
tingkat hit yang tinggi tidak menjaminnya. Praktiknya: render teks untuk model dari
konten katalog saja, dengan urutan yang stabil, dan jangan sertakan cap waktu serta ID permintaan
dalam awalan prompt. Caching prompt merupakan tanggung jawab penyedia model,
bukan MCP, dan lab ini tidak memanggil model atau mengukur cache penyedia.

### Buktikan bahwa pengujian isolasi dapat gagal

Praktik: setelah menulis pengujian isolasi, rusaklah kode yang dilindunginya dan
pastikan pengujian gagal karena alasan yang Anda harapkan. Di
[client.py](../../../../04-PracticalImplementation/caching/client.py), ubah `cache_partition()` agar mengembalikan string yang sama untuk
setiap konteks, lalu jalankan:

```powershell
python -m pytest -q -p no:cacheprovider `
  ..\samples\python\tests\test_caching.py -k caller_switch
```

Kini Bob menerima profil Alice yang di-cache, dan pengujian gagal. Keluarannya
mencakup:

```text
AssertionError: assert 'Profile for ... (response 1)' == 'Profile for bob (response 2)'
  - Profile for bob (response 2)
  + Profile for alice (response 1)
```

Batalkan perubahan tersebut dan jalankan kembali pengujian sebelum melanjutkan. Pengujian yang tetap
berhasil dengan partisi konstan tidak membuktikan bahwa para pemanggil dipisahkan.

## Validasi perilaku

Pengujian [caching](../../../../04-PracticalImplementation/samples/python/tests/test_caching.py) menjalankan klien SDK sungguhan
terhadap server ini. Pengujian menggunakan jam pengujian alih-alih menunggu. Pengujian
memverifikasi bahwa:

- Petunjuk daftar dipatuhi hingga tepat `ttlMs` berlalu, lalu daftar diambil ulang.
- Halaman lanjutan selalu mencapai server, dan kursor usang mengeluarkan
  halaman pertama dari cache.
- `ttlMs: 0`, `refresh`, dan `bypass` berperilaku seperti yang dijelaskan tabel di atas.
- Dalam store bersama, prinsipal kedua mengambil ulang hasil privat. Jika
  `share_public` diaktifkan pada kedua klien, hasil publik digunakan kembali, tetapi
  hasil privat tidak.
- Subjek yang sama menggunakan kembali entri privat hanya dengan konteks otorisasi yang sama.
  Cakupan yang dipersempit, kredensial yang dirotasi, revisi kebijakan yang berubah
  atau tenant yang berbeda masing-masing memaksa pembacaan baru, bahkan dengan `share_public=True`.
- Pembacaan dingin, hangat, dan kedaluwarsa, kursor berbeda, pergantian pemanggil, perubahan daftar,
  pembaruan sumber daya, dan putaran MRTR mengirim tepat sejumlah permintaan seperti pada
  [tabel jumlah permintaan](#count-the-requests-that-reach-the-server).
- Kestabilan awalan prompt diukur secara terpisah dari tingkat hit cache katalog:
  satu awalan selama lima giliran, sementara hanya dua di antaranya terkena hit cache.
- Klien yang didokumentasikan mencetak keluaran yang ditampilkan sebelumnya.

Pengujian [paginasi](../../../../04-PracticalImplementation/samples/python/tests/test_pagination.py) memeriksa bahwa
kursor kosong dan kursor yang tidak disertakan ditangani secara terpisah.

Dari direktori ini, jalankan rangkaian pengujian Python:

```powershell
python -m pytest -q -p no:cacheprovider ..\samples\python\tests
```

Untuk menjalankan skenario yang sama dalam TypeScript, ikuti
[port TypeScript](typescript/README.md).

## Lanjutkan belajar

**Periksa:** Sebuah server mengembalikan `ttlMs: 300000` selama `tools/list`. Haruskah
klien Anda memanggilnya `tools/list` setiap lima menit? Tidak. TTL memberi tahu klien berapa
lama salinannya tetap segar. Ambil lagi saat Anda memerlukan daftar dan
salinannya sudah kedaluwarsa.

Selanjutnya, pelajari cara peristiwa perubahan menggantikan polling dalam
[pelajaran subscriptions](../../03-GettingStarted/19-subscriptions/README.md), atau
kembali ke [implementasi praktis](../README.md).

## Asal-usul sumber

- `modelcontextprotocol/python-sdk@v2.3.0:src/mcp/client/caching.py`,
  `src/mcp/client/client.py`, dan `src/mcp/server/caching.py`.
- `@modelcontextprotocol/client@2.4.0` dan `@modelcontextprotocol/server@2.4.0`
  untuk [port TypeScript](typescript/README.md).
- [Spesifikasi caching](https://modelcontextprotocol.io/specification/2026-07-28/server/utilities/caching)
  dan [log perubahan 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28/changelog).
- [Spesifikasi paginasi](https://modelcontextprotocol.io/specification/2026-07-28/server/utilities/pagination).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan layanan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Meskipun kami berupaya untuk mencapai akurasi, harap diketahui bahwa terjemahan otomatis mungkin mengandung kesalahan atau ketidakakuratan. Dokumen asli dalam bahasa aslinya harus dianggap sebagai sumber yang sah. Untuk informasi penting, disarankan menggunakan terjemahan profesional oleh manusia. Kami tidak bertanggung jawab atas kesalahpahaman atau penafsiran yang keliru yang timbul dari penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->