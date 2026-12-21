# Cache katalog tanpa berkongsi data penyewa

Pelajaran ini menyasarkan [spesifikasi MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Tahap:** Pertengahan. **Anggaran masa:** 45–60 minit, tidak termasuk persediaan
dan muat turun. Gunakan CPython `3.13.17` dan `mcp` SDK rasmi `2.3.0`.

Sebelum bermula, selesaikan [pelajaran penomboran halaman](../pagination/README.md).
Pelajaran ini menggunakan idea katalog dan arahan yang sama.

Ketahui cara pelayan memberitahu klien berapa lama sesuatu hasil kekal segar dan pihak yang boleh
menggunakannya semula. Kemudian lihat klien SDK menyajikan bacaan berulang daripada cache. Fail
pelayan [yang boleh dijalankan](../../../../04-PracticalImplementation/caching/server.py) dan [klien](../../../../04-PracticalImplementation/caching/client.py) menggunakan SDK rasmi.
Port [TypeScript](typescript/README.md) menjalankan senario yang sama menggunakan
SDK TypeScript.

## Objektif pembelajaran

- Tetapkan `ttlMs` dan `cacheScope` pada hasil, atau isikannya daripada petunjuk seluruh pelayan.
- Ramalkan panggilan klien yang sampai ke pelayan dan yang disajikan daripada cache,
  kemudian buktikannya dengan mengira permintaan.
- Pilih nilai `cache_mode` untuk satu panggilan: `use`, `refresh`, atau `bypass`.
- Kekalkan hasil peribadi dalam satu konteks kebenaran apabila stor cache
  dikongsi.
- Batalkan entri yang masih segar apabila pemberitahuan perubahan tiba, dan jangan sekali-kali cache
  percubaan semula (MRTR) berbilang perjalanan pergi balik.
- Ukur kestabilan awalan gesaan secara berasingan daripada kadar cache hit katalog.

## Mengapa perlu cache?

Klien sering meminta senarai atau sumber yang sama berkali-kali: sebelum setiap
giliran model, selepas sambungan semula atau apabila pengguna membuka panel. Jika jawapan
tidak berubah, setiap permintaan membazirkan masa dan kapasiti pelayan. Spesifikasi
[caching](https://modelcontextprotocol.io/specification/2026-07-28/server/utilities/caching)
(SEP-2549) membolehkan pelayan melampirkan dua petunjuk pada hasil lengkap:

| Medan | Maksud | Contoh dalam pelajaran ini |
| --- | --- | --- |
| `ttlMs` | Tempoh dalam milisaat klien boleh menganggap hasil itu masih segar. `0` bermaksud terus lapuk. | Senarai katalog: `60000`. Status langsung: `0`. |
| `cacheScope` | `"public"` jika hasil itu tidak mengandungi data khusus pengguna, `"private"` jika sebaliknya. | Item katalog: `public`. Profil: `private`. |

Pelayan **mesti** menyertakan petunjuk ini pada hasil lengkap daripada
`server/discover`, empat kaedah senarai dan `resources/read`. Sesuatu hasil
`input_required` daripada pertukaran
[berbilang perjalanan pergi balik](../../03-GettingStarted/18-multi-round-trip/README.md)
tidak boleh dicache.

### TTL bukan sela pengundian

Anggap `ttlMs` sebagai tarikh guna sebelum, bukannya jam penggera. Klien menyemak
kesegaran apabila memerlukan data dan mengambilnya semula hanya jika salinan itu lapuk.
Spesifikasi menyatakan bahawa klien **TIDAK SEPATUTNYA** menganggap TTL sebagai sela pengundian
yang mencetuskan pengambilan semula automatik di latar belakang. Pelaksanaan yang memilih
untuk mengundi **MESTI** menggunakan jitter dan backoff.

Ujian sejuk, suam dan luput menyemak perkara ini: apabila entri luput, bilangan
permintaan tidak berubah sehingga kod anda membaca entri itu semula.

## Jalankan contoh lengkap

Dari direktori ini, gunakan Python `3.13.17`:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r ..\samples\python\requirements-test.txt
python client.py
python -m pytest -q ..\samples\python\tests
```

Klien memulakan pelayan sebagai subproses, membaca beberapa sumber lebih daripada
sekali dan mencetak hasil yang diterima. Setiap respons pelayan membawa nombor yang
bertambah dengan setiap bacaan yang sampai ke pelayan. Nombor yang berulang bermaksud
klien menyajikan bacaan itu daripada cachenya:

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

Output sebenar diinden merentasi lebih banyak baris. Fahami seperti ini:

- Bacaan item kedua ialah cache hit, jadi nombor respons 1 muncul semula.
- Status langsung mempunyai `ttlMs: 0`, jadi kedua-dua bacaan sampai ke pelayan.
- Bacaan profil ketiga menggunakan `cache_mode="refresh"`. Ia mengambil respons 5
  dan menyimpannya, jadi bacaan keempat menggunakan semula respons 5.

Jika PowerShell menyekat pengaktifan, jalankan `.\.venv\Scripts\python.exe` sebagai ganti
bagi `python` setiap arahan.

## Fahami pelayan

[server.py](../../../../04-PracticalImplementation/caching/server.py) menggunakan SDK aras rendah `Server` dan menetapkan petunjuk dalam dua
cara:

- **Petunjuk seluruh pelayan.** `cache_hints={"resources/list": CacheHint(ttl_ms=60000, scope="public")}`
  mengisi kedua-dua medan pada setiap `resources/list` halaman. Spesifikasi menghendaki
  setiap halaman bagi satu senarai menggunakan `cacheScope`nilai yang sama, dan petunjuk seluruh pelayan
  memastikan perkara itu.
- **Nilai setiap hasil.** Pengendali `resources/read` mengembalikan `ttl_ms` dan
  `cache_scope` pada setiap `ReadResourceResult`, kerana setiap URI memerlukan
  nilai yang berbeza. Medan yang ditetapkan oleh pengendali sentiasa mengatasi
  petunjuk seluruh pelayan.

| Sumber | `ttlMs` | `cacheScope` | Sebab |
| --- | --- | --- | --- |
| `catalog://items/001`–`003` | `300000` | `public` | Sama untuk semua orang dan jarang berubah. |
| `account://profile` | `30000` | `private` | Kandungan bergantung pada pihak yang meminta. |
| `status://live` | `0` | `private` | Berubah pada setiap bacaan. |
| `report://export` | `30000` | `private` | Meminta format melalui pertukaran berbilang perjalanan pergi balik terlebih dahulu. Klien tidak pernah cachekannya, apa jua petunjuk yang diberikan. |

`resources/list` mengembalikan enam sumber ini dalam kelompok tiga, jadi sumber kedua
halaman mempunyai kursor `catalog-v1:3`. Teks profil dan laporan menyebut
pemanggil yang `build_server(caller=...)` menerima. Argumen itu mewakili
identiti yang ditentukan oleh perisian tengah pengesahan anda; nilai lalainya ialah "pengguna
yang telah log masuk".

Pilih `public` hanya apabila hasil tidak mengandungi apa-apa yang khusus kepada pemanggil.
Gerbang atau proksi yang dikongsi boleh menyajikan hasil awam kepada mana-mana pengguna, walaupun
permintaan asal telah disahkan.

## Fahami klien

SDK `Client` menyimpan cache secara lalai. `Client(server, mode="2026-07-28")` menggunakan stor dalam memori
peribadi untuk klien itu dan mematuhi petunjuk pelayan. Kekalkan
konteks kebenarannya sepanjang hayat klien, walaupun tanpa stor yang dikongsi.
Hantar `cache=None` untuk mematikan caching.

Klien hanya menyimpan cache bagi:

- Halaman **pertama** bagi `tools/list`, `prompts/list`, `resources/list`, dan
  `resources/templates/list`. Halaman sambungan dengan kursor sentiasa sampai
  ke pelayan. Kursor rentetan kosong dikira sebagai kursor, bukannya halaman
  pertama.
- `resources/read` hasil, yang dikunci mengikut URI.

Panggilan yang menghantar `meta` sentiasa sampai ke pelayan, kemudian menggantikan entri
dalam cache.

### Jangan sekali-kali cache percubaan semula MRTR

Pertukaran [berbilang perjalanan pergi balik](../../03-GettingStarted/18-multi-round-trip/README.md)
menjawab permintaan dengan `resultType: "input_required"`, kemudian klien mencuba semula
dengan `inputResponses` dan `requestState`. Spesifikasi menyatakan bahawa hasil
perantaraan dengan `resultType: "input_required"` tidak boleh dicache dan tidak membawa petunjuk caching. Spesifikasi juga menyatakan bahawa hasil yang diperoleh dengan mencuba semula permintaan melalui
mekanisme permintaan berbilang perjalanan pergi balik—iaitu, permintaan yang membawa
atau
`inputResponses` — `requestState`—**TIDAK BOLEH** dicache kerana hasil tersebut bergantung pada
input yang bukan sebahagian daripada kunci cache.

`report://export` menunjukkan sebabnya. Hasil akhirnya membawa `ttlMs: 30000` dan
`cacheScope: "private"`, tetapi teksnya bergantung pada format yang dipilih pengguna.
Jika klien mencachekannya menggunakan URI sahaja, bacaan seterusnya akan menggunakan semula
jawapan terdahulu tanpa meminta semula.

Klien SDK Python mematuhi peraturan ini untuk anda. Klien itu tidak pernah cache hasil
yang diperoleh melalui `input_required`, dan panggilan yang anda mulakan dengan
`input_responses` atau `request_state` sentiasa sampai ke pelayan tanpa
membaca atau menulis cache. Setiap pusingan dikira sebagai permintaan sebenar: dua
bacaan bagi `report://export` sampai ke pelayan sebanyak empat kali.

### Pilih mod cache

Setiap panggilan yang boleh dicache menerima `cache_mode`:

| `cache_mode` | Baca cache? | Tulis cache? | Gunakannya apabila |
| --- | --- | --- | --- |
| `"use"` (lalai) | Ya | Ya | Bacaan biasa. |
| `"refresh"` | Tidak | Ya | Anda tahu data telah berubah, contohnya selepas penulisan anda sendiri. |
| `"bypass"` | Tidak | Tidak | Anda memerlukan jawapan baharu sekali sahaja tanpa mengganggu cache. |

### Apabila entri disingkirkan

TTL bukan satu-satunya sebab entri menjadi lapuk. Klien juga menyingkirkan:

- Halaman pertama senarai apabila kursor sambungan mengembalikan `-32602`
  (`Invalid Params`). Spesifikasi menyatakan bahawa jika kursor menjadi
  tidak sah, klien **SEPATUTNYA** membuang semua halaman yang dicache dan mengambilnya semula dari
  awal.
- Senarai atau sumber apabila peristiwa perubahan yang sepadan tiba melalui
  `subscriptions/listen` strim. Pelajaran
  [langganan](../../03-GettingStarted/19-subscriptions/README.md)
  menerangkan strim itu sendiri.

### Batalkan kesahan apabila pemberitahuan perubahan tiba

Spesifikasi menyatakan bahawa apabila pemberitahuan yang berkaitan diterima sementara respons yang
dicache masih segar, pemberitahuan itu **membatalkan kesahan** respons yang dicache
dan respons itu patut dianggap terus lapuk. Dalam `2026-07-28`, pemberitahuan perubahan tiba melalui
strim, jadi anda hanya menerimanya `subscriptions/listen` semasa
blok `client.listen(...)` sedang terbuka.

Dalam SDK Python, pembatalan kesahan ini berlaku **secara automatik**. Anda tidak perlu menulis sebarang kod
untuk penyingkiran. Semasa strim pendengaran terbuka, klien menyingkirkan entri yang sepadan sebelum gelung anda menerima peristiwa itu:
Entri yang disingkirkan oleh SDK

| Peristiwa | Entri yang disingkirkan oleh SDK |
| --- | --- |
| Senarai alat berubah | Halaman pertama `tools/list` yang dicache. |
| Senarai gesaan berubah | Halaman pertama `prompts/list` yang dicache. |
| Senarai sumber berubah | Halaman pertama `resources/list` yang dicache dan `resources/templates/list` halaman pertama. Perubahan senarai tidak menyingkirkan entri `resources/read` . |
| Sumber dikemas kini | Entri yang dicache `resources/read` untuk URI itu sahaja. |

Jadi bacaan seterusnya selepas peristiwa itu sampai ke pelayan tepat sekali, dan
bacaan selepas itu kembali menjadi suam. Jika anda mengetahui tentang perubahan melalui cara lain,
seperti webhook, hantar `cache_mode="refresh"` pada bacaan seterusnya sendiri.

`build_server(bus=...)` menyambungkan `subscriptions/listen` pengendali kepada bas peristiwa
dalam memori, supaya ujian boleh menerbitkan perubahan sementara entri
masih segar.

## Kongsi stor cache dengan selamat

Gerbang atau hos berbilang pengguna yang berkongsi stor mesti mengasingkan **konteks
kebenaran**, bukan sekadar pengguna. Subjek yang sama mungkin mempunyai skop, penyewa,
kelayakan atau kebenaran berkesan yang berbeza. Spesifikasi menyatakan bahawa cache peribadi
tidak **boleh** dikongsi merentas konteks kebenaran, termasuk
token akses yang berbeza.

Pembantu `AuthorizationContext` dalam [client.py](../../../../04-PracticalImplementation/caching/client.py) membina sekatan
daripada penerbit, subjek, penyewa, khalayak, skop berkesan, identiti
kelayakan dan semakan dasar kebenaran. Ia mengisih skop sebelum mencincang
medan, supaya susunan skop tidak mengubah sekatan.

Contoh konfigurasi yang boleh dijalankan ini menggunakan **data ujian**, dan bukannya pengesahan
sebenar. Dalam aplikasi, isikan setiap medan daripada perisian tengah pengesahan
dan kebenaran yang dipercayai selepas ia mengesahkan kelayakan
dan menentukan kebenaran berkesan:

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

- `partition` diperlukan dengan stor tersuai. Jangan sekali-kali menggunakan ID prinsipal
  sahaja, atau mempercayai `clientInfo`, argumen alat atau tuntutan token yang belum disahkan untuk
  memilihnya. Pencincangan medan tidak mengesahkan kelayakan atau memberikan kebenaran.
- `credential_id` ialah pengecam legap yang diberikan oleh perisian tengah yang dipercayai kepada
  satu kelayakan yang telah disahkan. Tukarkannya apabila token diputarkan, walaupun subjek
  dan skop tidak berubah. Jangan letakkan token pembawa dalam kunci cache atau log.
- `policy_revision` berubah apabila kebenaran berkesan berubah, seperti apabila
  kebenaran dibatalkan tanpa token baharu. Contoh ini menggunakan dasar berasaskan
  skop; sertakan sebarang peranan atau tuntutan tambahan yang menjadi sandaran dasar anda, atau
  matikan penggunaan semula cache jika anda tidak dapat mengenal pasti konteks setara dengan andal.
- Bina `Client` yang baharu dengan sekatan baharu setiap kali **mana-mana** daripada medan konteks ini
  berubah, termasuk skop yang dikurangkan bagi subjek yang sama.
  Jangan gunakan semula klien lama selepas perubahan kebenaran.
- `target_id` mengenal pasti pelayan. Ia diperlukan dengan stor tersuai apabila
  pelayan bukan URL, contohnya subproses stdio.

Sahkan identiti dan beri kebenaran sebelum mencari data peribadi yang dicache. TTL
tidak memanjangkan tempoh sah kelayakan, dan `cacheScope` tidak menggantikan
kawalan akses bagi setiap sumber. Teks profil dan nilai konteks makmal ini ialah
data ujian; makmal ini tidak melaksanakan pengesah token atau perkhidmatan kebenaran.

> [!WARNING]
> `share_public=True` menyediakan entri yang ditandakan oleh pelayan sebagai `"public"` kepada setiap
> partisi yang turut mendayakannya. Dayakan ciri ini hanya untuk pelayan yang anda percayai untuk
> melabelkan hasilnya dengan betul. Hasil peribadi yang tersalah label akan bocor
> antara pengguna. Entri peribadi tidak pernah dikongsi, walau apa pun tetapan ini.

## Kira permintaan yang sampai ke pelayan

Ujian cache yang hanya memeriksa keadaan klien boleh lulus walaupun klien masih
memanggil pelayan, atau menyediakan data seorang pemanggil kepada pemanggil lain. Pelayan makmal ini
merekodkan setiap permintaan yang diterima pengendalinya sebagai `(method, cursor or
URI)` pasangan dalam `Counters.requests`. Port TypeScript mengekalkan rekod yang sama
dalam `RequestLog`. Setiap ujian membuat penegasan terhadap rekod itu dan menggunakan jam ujian
daripada menunggu TTL tamat.

| Senario | Permintaan yang sampai ke pelayan | Ujian Python | Ujian TypeScript |
| --- | --- | --- | --- |
| Bacaan tanpa cache | 1 | `test_cold_warm_and_expired_reads_count_server_requests` | `cold, warm and expired reads count server requests` |
| Bacaan hangat dalam tempoh TTL | 0 lagi | Ujian yang sama | Ujian yang sama |
| Bacaan selepas tamat tempoh | 1 lagi pada bacaan seterusnya. Tamat tempoh sahaja tidak menghantar apa-apa. | Ujian yang sama | Ujian yang sama |
| Kursor berbeza | 1 untuk halaman pertama, kemudian 1 bagi setiap panggilan sambungan, walaupun kursor diulang | `test_each_distinct_cursor_reaches_the_server` | `the first-page walk is cached and each explicit cursor reaches the server` |
| Kursor kosong `""` | 1, dihantar sebagai kursor. Halaman pertama yang dicache tidak disediakan. | Ujian Python yang sama, dan [test_pagination.py](../../../../04-PracticalImplementation/samples/python/tests/test_pagination.py) | `an empty cursor reaches the server and a refresh restarts from the first page` |
| Pertukaran pemanggil pada stor kongsi | 1 bagi setiap konteks kebenaran untuk profil peribadi, jadi 2 untuk dua pemanggil. Kedua-dua pemanggil tidak akan melihat entri milik pemanggil yang lain. | `test_caller_switch_never_serves_another_contexts_private_entry` | `a caller switch never serves another context's private entry` |
| Senarai sumber berubah semasa senarai masih baharu | 1 lagi, sekali sahaja. Bacaan seterusnya kembali hangat dan entri bacaan kekal dicache. | `test_list_changed_invalidates_a_fresh_entry_once` | `a list change invalidates a fresh list entry once` |
| Sumber dikemas kini | 1 lagi untuk URI itu sahaja | `test_resource_updated_invalidates_only_that_uri` | `a resource update invalidates only that URI` |
| Pertukaran MRTR atau percubaan semula yang disemai | Setiap pusingan, setiap kali: 2 bagi setiap bacaan yang selesai, 1 bagi setiap percubaan semula yang disemai | `test_mrtr_results_and_seeded_retries_are_never_cached` | `MRTR rounds and seeded retries are never cached` |

Port [TypeScript](typescript/README.md) mempunyai beberapa perbezaan yang boleh anda
lihat pada bilangannya. Kliennya menelusuri setiap halaman pada
`listResources()` panggilan tanpa kursor dan mencache senarai gabungan itu, jadi senarai tanpa cache menghantar dua
permintaan di sini. Ia tidak mengeluarkan halaman yang dicache apabila `-32602`berlaku, jadi makmal menyegarkannya
sendiri. Ia juga `readResource()` mencache hasil yang diperoleh melalui
`input_required`, jadi makmal TypeScript menjalankan pusingan MRTR di luar cache.

### Ukur kestabilan awalan prompt secara berasingan

Cache katalog mengurangkan permintaan MCP. Cache prompt penyedia model
menjimatkan perkara lain: ia menggunakan semula kerja hanya apabila permulaan prompt itu
sama tepat bait demi bait seperti kali sebelumnya. Ini dua nombor yang berbeza, jadi
ukurnya secara berasingan.

[client.py](../../../../04-PracticalImplementation/caching/client.py) memaparkan katalog untuk prompt model dengan
`catalog_prompt_prefix()`. Ia mengekalkan susunan pelayan dan mengetepikan
apa-apa yang berubah pada setiap pengambilan. Dalam lima giliran model (sejuk, hangat, tamat tempoh,
selepas perubahan senarai, kemudian hangat semula),
`test_prompt_prefix_stability_is_measured_separately_from_cache_hits`
ia merekodkan kedua-dua nombor:

| Ukuran | Hasil sepanjang lima giliran | Sebab |
| --- | --- | --- |
| Kadar cache katalog | 2 daripada 5 bacaan halaman pertama | Tamat tempoh dan perubahan senarai kedua-duanya memaksa pengambilan semula. |
| Awalan prompt yang stabil | 1 awalan berbeza | Kandungan katalog tidak berubah, jadi pengambilan semula memaparkan bait yang sama. |
| Awalan dengan cap masa pengambilan | 5 awalan berbeza | Satu nilai berubah-ubah menghalang penggunaan semula cache prompt, walaupun cache hit. |

Kadar cache hit katalog yang rendah tidak semestinya menjejaskan penggunaan semula cache prompt, dan
kadar cache hit yang tinggi tidak menjaminnya. Latihan: jana teks untuk model daripada
kandungan katalog sahaja, dalam susunan yang stabil, dan jangan masukkan cap masa serta ID permintaan
ke dalam awalan prompt. Cache prompt dimiliki penyedia model,
bukan MCP, dan makmal ini tidak memanggil model atau mengukur cache penyedia.

### Buktikan ujian pengasingan boleh gagal

Latihan: selepas menulis ujian pengasingan, rosakkan kod yang dilindunginya dan
pastikan ujian gagal atas sebab yang anda jangkakan. Dalam
[client.py](../../../../04-PracticalImplementation/caching/client.py), jadikan `cache_partition()` mengembalikan rentetan yang sama untuk
setiap konteks, kemudian jalankan:

```powershell
python -m pytest -q -p no:cacheprovider `
  ..\samples\python\tests\test_caching.py -k caller_switch
```

Kini Bob menerima profil Alice yang dicache, lalu ujian gagal. Output
termasuk:

```text
AssertionError: assert 'Profile for ... (response 1)' == 'Profile for bob (response 2)'
  - Profile for bob (response 2)
  + Profile for alice (response 1)
```

Batalkan perubahan itu dan jalankan ujian sekali lagi sebelum meneruskan. Ujian yang masih
lulus dengan partisi tetap tidak membuktikan bahawa pemanggil diasingkan.

## Sahkan tingkah laku

Ujian [cache](../../../../04-PracticalImplementation/samples/python/tests/test_caching.py) menggunakan klien SDK sebenar
terhadap pelayan ini. Ujian menggunakan jam ujian dan bukannya menunggu. Ujian
mengesahkan bahawa:

- Petunjuk senarai dipatuhi sehingga tepat `ttlMs` berlalu, kemudian senarai diambil semula.
- Halaman sambungan sentiasa sampai ke pelayan, dan kursor lapuk mengeluarkan
  halaman pertama daripada cache.
- `ttlMs: 0`, `refresh`, dan `bypass` berfungsi seperti yang diterangkan dalam jadual di atas.
- Dalam stor kongsi, prinsipal kedua mengambil semula hasil peribadi. Dengan
  `share_public` didayakan pada kedua-dua klien, hasil awam digunakan semula tetapi
  hasil peribadi tidak.
- Subjek yang sama menggunakan semula entri peribadi hanya dengan konteks kebenaran yang sama.
  Skop yang dikurangkan, kelayakan yang diputarkan, semakan dasar yang berubah
  atau penyewa yang berbeza masing-masing memaksa bacaan baharu, walaupun `share_public=True`.
- Bacaan sejuk, hangat dan tamat tempoh, kursor berbeza, pertukaran pemanggil, perubahan senarai,
  kemas kini sumber dan pusingan MRTR menghantar tepat bilangan permintaan yang ditunjukkan dalam
  [jadual kiraan permintaan](#count-the-requests-that-reach-the-server).
- Kestabilan awalan prompt diukur secara berasingan daripada kadar cache hit
  katalog: satu awalan sepanjang lima giliran, sedangkan hanya dua daripadanya memperoleh cache hit.
- Klien yang didokumenkan memaparkan output yang ditunjukkan sebelum ini.

Ujian [paginasi](../../../../04-PracticalImplementation/samples/python/tests/test_pagination.py) menyemak bahawa
kursor kosong dan kursor yang tidak disertakan dikendalikan secara berasingan.

Jalankan suite Python dari direktori ini:

```powershell
python -m pytest -q -p no:cacheprovider ..\samples\python\tests
```

Untuk menjalankan senario yang sama dalam TypeScript, ikuti
[port TypeScript](typescript/README.md).

## Teruskan pembelajaran

**Semak:** Pelayan mengembalikan `ttlMs: 300000` untuk `tools/list`. Patutkah
klien anda memanggil `tools/list` setiap lima minit? Tidak. TTL memberitahu klien berapa
lama salinannya kekal baharu. Ambil semula senarai apabila anda memerlukannya lagi dan salinan itu sudah lapuk.
salinan itu sudah lapuk.

Seterusnya, ketahui cara peristiwa perubahan menggantikan pengundian dalam
[pelajaran langganan](../../03-GettingStarted/19-subscriptions/README.md), atau
kembali ke [pelaksanaan praktikal](../README.md).

## Asal-usul sumber

- `modelcontextprotocol/python-sdk@v2.3.0:src/mcp/client/caching.py`,
  `src/mcp/client/client.py`, dan `src/mcp/server/caching.py`.
- `@modelcontextprotocol/client@2.4.0` dan `@modelcontextprotocol/server@2.4.0`
  untuk [port TypeScript](typescript/README.md).
- [Spesifikasi cache](https://modelcontextprotocol.io/specification/2026-07-28/server/utilities/caching)
  dan [log perubahan 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28/changelog).
- [Spesifikasi paginasi](https://modelcontextprotocol.io/specification/2026-07-28/server/utilities/pagination).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan perkhidmatan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Walaupun kami berusaha untuk ketepatan, sila ambil maklum bahawa terjemahan automatik mungkin mengandungi kesilapan atau ketidaktepatan. Dokumen asal dalam bahasa asalnya harus dianggap sebagai sumber yang sahih. Untuk maklumat penting, terjemahan oleh manusia profesional adalah disyorkan. Kami tidak bertanggungjawab terhadap sebarang salah faham atau salah tafsir yang timbul daripada penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->