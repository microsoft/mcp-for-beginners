# Penomboran halaman dan set hasil yang besar

Pelajaran ini menyasarkan [spesifikasi MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Tahap:** Pertengahan. **Anggaran masa:** 45–90 minit, tidak termasuk persediaan
dan muat turun. Gunakan CPython `3.13.17` dan `mcp` SDK `2.3.0`.

Sebelum bermula, selesaikan [pelaksanaan praktikal](../README.md) atau
selesa menjalankan klien dan pelayan Python melalui input standard/output standard
(`stdio`). Kursor ialah penanda halaman yang disediakan oleh pelayan untuk halaman seterusnya; kursor
legap ialah kursor yang dianggap oleh klien sebagai nilai yang tidak ditafsirkan.

Pelajari cara mengembalikan halaman terhad, membawa kursor legap, mengekalkan susunan yang stabil,
dan menolak kursor yang tidak sah. Contoh yang boleh dijalankan
[pelayan](../../../../04-PracticalImplementation/pagination/server.py) dan [klien](../../../../04-PracticalImplementation/pagination/client.py) menggunakan SDK rasmi.

## Mengapa perlu menomborkan halaman?

Mengembalikan seluruh pangkalan data atau direktori boleh menghabiskan memori, melambatkan respons
berguna yang pertama, dan melebihi had konteks atau permintaan klien. Ambil dan
proses satu halaman terhad pada satu masa.

MCP menyokong penomboran halaman dengan kursor pada `tools/list`, `resources/list`,
`prompts/list`, dan `resources/templates/list`. Satu halaman mengandungi entri dan,
apabila terdapat halaman seterusnya, `nextCursor`. Klien menghantar nilai tepat itu sebagai
`cursor` dalam permintaan seterusnya. Kursor yang tiada atau bernilai null `nextCursor` menamatkan penjelajahan.

```mermaid
sequenceDiagram
    participant Client
    participant Server
    Client->>Server: resources/list, no cursor
    Server-->>Client: Items 001-004, nextCursor
    Client->>Server: resources/list, cursor from previous page
    Server-->>Client: Items 005-008, nextCursor
    Client->>Server: resources/list, cursor from previous page
    Server-->>Client: Items 009-012, no nextCursor
```

## Jalankan contoh lengkap

Dari direktori ini, gunakan Python `3.13.17`:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r ..\samples\python\requirements-test.txt
python client.py
python -m pytest -q ..\samples\python\tests
```

Klien memulakan subprosesnya sendiri dan mencetak nama kesemua dua belas item dalam JSON.
Suite ujian meliputi katalog ini, lekapan kursor kosong, makmal caching
dan sampel Python praktikal.
Cari `"items": ["Item 001", ... "Item 012"]` dan
`"supported_versions"` yang mengandungi `2026-07-28`. JSON tepat dicetak pada
satu baris. Untuk berhenti awal, tekan Ctrl+C.

Jika PowerShell menyekat pengaktifan, gunakan penterjemah secara langsung:
`.\.venv\Scripts\python.exe -m pip install -r ..\samples\python\requirements-test.txt`,
kemudian `.\.venv\Scripts\python.exe client.py` dan
`.\.venv\Scripts\python.exe -m pytest -q ..\samples\python\tests` selepas
pemasangan. Jika import gagal, pastikan arahan pemasangan berjaya
dalam persekitaran aktif.

**Penyelesaian masalah Windows:** Penemuan boleh tamat masa walaupun dengan
`PYTHONUNBUFFERED=1`. Jika klien atau ujian tamat masa semasa menunggu
`server/discover`, semak versi Python dan `mcp` , catat ralat tersebut,
dan jangan anggap katalog telah dijelajahi.

Katalog ini terbuka, tidak berubah dan sengaja kecil: dua belas sumber
disediakan dalam halaman yang mengandungi empat item. Ia tidak menunjukkan prestasi pangkalan data atau
kebenaran akses. Kedua-dua titik akhir ialah proses stdio setempat, bukan perkhidmatan jauh.

## Fahami pelaksanaannya

### Fungsi panggil balik pelayan

[server.py](../../../../04-PracticalImplementation/pagination/server.py) menggunakan `on_list_resources` fungsi panggil balik
SDK aras rendah kerana ia perlu mengawal penomboran halaman secara jelas. Fungsi panggil balik ialah fungsi yang
dipanggil oleh SDK apabila permintaan diterima. Fungsi ini menerima parameter
penomboran halaman dan mengembalikan `ListResourcesResult`. SDK menambah butiran
pelayan dan petunjuk cache: private bermaksud hasil itu bukan untuk cache kongsi,
manakala jangka hayat sifar bermaksud hasil itu tidak patut digunakan semula sebagai hasil baharu.

Pelayan hanya mengenali penanda halaman tepat yang boleh dikeluarkannya untuk versi
katalog `v1`. Ia tidak menukar input sewenang-wenangnya menjadi ofset senarai tanpa pengesahan.
Kursor kosong, cacat, di luar julat atau lapuk mengembalikan `-32602`
(`Invalid Params`), bukannya memulakan semula halaman pertama secara senyap. Pelayan ini
tidak pernah mengeluarkan `""`, jadi di sini kursor kosong hanyalah kursor yang tidak dikeluarkannya.
Pelayan lain mungkin mengeluarkan `""` sebagai kursor sebenar; lihat
[Bezakan kursor kosong daripada kursor yang tiada](#tell-an-empty-cursor-from-an-omitted-one).
`resources/read` hanya menyelesaikan URI yang terdapat dalam katalog yang sama; URI yang tidak diketahui
juga mengembalikan `-32602`.

Perwakilan rentetan penanda halaman ini bukan API klien. Klien
tidak boleh menghuraikannya, menambah nilainya atau mereka penanda halaman sendiri.

### Penjelajahan oleh klien

[client.py](../../../../04-PracticalImplementation/pagination/client.py) memilih protokol semasa dan menghantar
`server/discover` untuk bertanya tentang keupayaan yang disokong oleh pelayan. SDK juga menyimpan hasil penemuan
yang telah diisi terlebih dahulu apabila versi dipilih. Hasil setempat itu sahaja
tidak membuktikan bahawa pelayan menerima permintaan, jadi klien menyemak dan
menggunakan respons sebenar.

Penjelajahan kemudian:

1. Meminta halaman pertama tanpa kursor.
2. Memproses entri yang dikembalikan dan membaca sumbernya.
3. Menghantar `next_cursor` semula tanpa perubahan.
4. Berhenti hanya apabila tiada kursor seterusnya. Semakannya ialah `cursor is None`, jadi
   kursor rentetan kosong meneruskan penjelajahan.
5. Menolak kursor berulang dan bukannya berputar tanpa henti.

Pembantu `iter_pages(client)` dalam [client.py](../../../../04-PracticalImplementation/pagination/client.py) melaksanakan langkah 1,
3, 4 dan 5 serta menghasilkan satu halaman pada satu masa.

Demonstrasi kecil ini mengumpulkan nama dua belas item supaya hasilnya mudah dibaca.
Untuk set data besar, proses atau hasilkan setiap halaman di dalam gelung dan bukannya
menyimpan semua entri. Hadkan juga jumlah halaman, masa berlalu dan bacaan sumber
seterusnya mengikut bajet aplikasi anda.

## Bezakan kursor kosong daripada kursor yang tiada

Permintaan tanpa `cursor` meminta halaman pertama. Permintaan dengan
`cursor: ""` meminta halaman yang ditentukan oleh pelayan menggunakan rentetan kosong.
Ini ialah permintaan yang berbeza, jadi kendalikannya secara berbeza.

Spesifikasi [penomboran halaman](https://modelcontextprotocol.io/specification/2026-07-28/server/utilities/pagination)
menyatakan:

- Klien **MESTI** menganggap kursor sebagai token legap.
- Rentetan kosong ialah kursor yang sah, maka ia **TIDAK BOLEH** dianggap sebagai
  penghujung hasil.
- Klien **SEPATUTNYA** menganggap kursor yang tiada `nextCursor` sebagai penghujung hasil.
- Kursor tidak sah **SEPATUTNYA** menghasilkan ralat dengan kod `-32602`.
- Klien **TIDAK BOLEH** menganggap saiz halaman tetap.

Spesifikasi [caching](https://modelcontextprotocol.io/specification/2026-07-28/server/utilities/caching)
menambah bahawa pelayan **MESTI** menggunakan nilai `cacheScope` yang sama untuk semua halaman respons
bagi permintaan senarai tertentu.

Latihan: dalam Python, bandingkan kursor dengan `None`. `if not cursor` dan
`if cursor:` kedua-duanya menganggap `""` sebagai “tiada halaman lagi”, jadi penjelajahan berhenti awal
dan menggugurkan baki senarai secara senyap. Dalam TypeScript, bandingkan dengan
`undefined` dan bukannya menguji nilai truthy.

Ujian [penomboran halaman](../../../../04-PracticalImplementation/samples/python/tests/test_pagination.py) menggunakan pelayan lekapan kecil yang
halaman pertamanya mempunyai `nextCursor` nilai `""`. Ujian menyemak setiap kes
secara berasingan:

| Ujian | Permintaan | Perkara yang dibuktikan |
| --- | --- | --- |
| `test_omitted_cursor_requests_the_first_page` | Tiada kursor | Pelayan mengembalikan halaman pertama dan nilai `nextCursor` nya ialah `""`, yang bermaksud terdapat lagi hasil. |
| `test_empty_cursor_requests_the_page_it_names` | `cursor: ""` | Pelayan mengembalikan halaman kedua, bukan halaman pertama. |
| `test_traversal_continues_past_an_empty_cursor` | `iter_pages` | Penjelajahan menghantar permintaan tanpa kursor, kemudian `""`, kemudian `page-3`, mengembalikan kelima-lima item dan setiap halaman mempunyai nilai `ttlMs` yang sama serta `cacheScope`. |
| `test_empty_cursor_is_never_served_the_cached_first_page` | Halaman pertama dicache, kemudian `cursor: ""` | Klien SDK hanya mencache halaman tanpa kursor. Permintaan `""` tetap sampai kepada pelayan. |

Untuk menyemak sendiri ujian, ubah `if cursor is None` dalam `iter_pages` kepada
`if not cursor` dan jalankannya. Ujian penjelajahan gagal kerana hanya halaman pertama
diambil. Kembalikan perubahan itu selepasnya.

## Pilih strategi kursor

| Data | Pendekatan yang sesuai | Batasan penting |
| --- | --- | --- |
| Katalog tidak berubah | Penanda halaman berversi yang tepat | Tolak versi lapuk |
| Jadual yang berubah | Kunci stabil berserta pemecah seri | Tentukan tingkah laku penyisipan/dan pemadaman |
| Laporan petikan, ditetapkan pada satu masa tertentu | ID petikan dan kunci terakhir | Luputkan petikan yang disimpan |
| Pertanyaan peribadi | Keadaan dilindungi dan terikat pada pemanggil | Sahkan kebenaran semula pada setiap halaman |

Apabila baris berkongsi nilai isihan, pemecah seri ialah nilai unik tambahan,
seperti ID item, yang memberikan susunan konsisten.

Legap tidak bermaksud disulitkan atau sukar diteka. Kursor bukan pengesahan
atau kebenaran untuk membaca item. Base64 mewakili data sebagai teks dan mudah
dinyahkod; ia bukan penyulitan. Base64 sahaja tidak memberikan integriti mahupun
kerahsiaan. Untuk data sensitif, ikat keadaan kursor pada pemanggil yang telah disahkan,
pertanyaan, susunan isihan, versi set data dan tarikh luput. Tolak keadaan yang diusik atau
telah luput dan elakkan meletakkan rahsia dalam kursor.

Untuk pangkalan data, gunakan pengisihan, penapisan dan had halaman pada sumber data.
Memuatkan setiap baris kemudian menghirisnya tidak mengurangkan tekanan memori.
Jangan anggap susunan lelaran direktori kekal stabil merentas permintaan halaman.

## Sahkan tingkah laku

Ujian [protokol](../../../../04-PracticalImplementation/samples/python/tests/test_protocol.py) menggunakan klien SDK sebenar
dan subproses. Ujian ini mengesahkan:

- Ketiga-tiga halaman dihadkan, tersusun, lengkap dan tidak bertindih.
- Halaman terakhir tiada kursor sambungan.
- Permintaan halaman pertama yang berulang menghasilkan keputusan yang sama.
- Kursor tidak sah dan lapuk gagal dan bukannya mengembalikan halaman yang kelihatan berjaya.
- Sumber yang disenaraikan boleh dibaca; sumber yang tidak diketahui gagal.
- Jenis hasil semasa dan medan cache tersedia.

Ujian [penomboran halaman](../../../../04-PracticalImplementation/samples/python/tests/test_pagination.py) menyemak
kursor yang tiada dan kursor rentetan kosong secara berasingan, seperti yang diterangkan dalam
[Bezakan kursor kosong daripada kursor yang tiada](#tell-an-empty-cursor-from-an-omitted-one).
Dari direktori ini, jalankan kedua-dua fail:

```powershell
python -m pytest -q -p no:cacheprovider `
  ..\samples\python\tests\test_protocol.py ..\samples\python\tests\test_pagination.py
```

Dengan [persediaan Inspector CLI](../README.md#inspector-cli-setup), jalankan:

```powershell
node $env:INSPECTOR_CLI python server.py `
  --method resources/list --protocol-era modern --connect-timeout 15000
node $env:INSPECTOR_CLI python server.py `
  --method resources/read --uri catalog://items/012 --protocol-era modern
```

Arahan senarai Inspector boleh mengikuti kursor secara automatik dan memaparkan kesemua
dua belas entri. Gunakan ujian SDK untuk memeriksa halaman individu yang mengandungi empat entri.

## Teruskan pembelajaran

**Semak:** Mengapakah klien mesti menghantar `nextCursor` semula tanpa perubahan? Pelayan
menentukan maksud penanda halaman; membina atau mengubahnya boleh memilih
halaman yang salah atau menghasilkan ralat kursor tidak sah.

Anda telah mengikuti tiga halaman terhad dan mempelajari bahawa kursor bukan
pemberian kebenaran. Kembali kepada [pelaksanaan praktikal](../README.md), atau
teruskan ke [amalan terbaik](../../08-BestPractices/README.md) dan
[kajian kes](../../09-CaseStudy/README.md). Untuk konteks pengurusan konteks yang lebih mendalam,
lihat pelajaran [kejuruteraan konteks](../../05-AdvancedTopics/mcp-contextengineering/README.md) pilihan.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan perkhidmatan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Walaupun kami berusaha untuk ketepatan, sila ambil maklum bahawa terjemahan automatik mungkin mengandungi kesilapan atau ketidaktepatan. Dokumen asal dalam bahasa asalnya harus dianggap sebagai sumber yang sahih. Untuk maklumat penting, terjemahan oleh manusia profesional adalah disyorkan. Kami tidak bertanggungjawab terhadap sebarang salah faham atau salah tafsir yang timbul daripada penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->