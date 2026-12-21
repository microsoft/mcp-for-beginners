# Amalan terbaik pembangunan MCP

[![Video pelajaran amalan terbaik pembangunan MCP](../../../translated_images/ms/09.d0f6d86c9d72134c.webp)](https://youtu.be/W56H9W7x-ao)

Video ini ialah bahan tambahan. Gunakan panduan berversi dan contoh boleh laksana
di bawah untuk protokol semasa.

## Gambaran keseluruhan

Bina alat Model Context Protocol (MCP) yang boleh dipercayai dengan menyemak tiga perkara:
mesej antara klien dengan pelayan, tingkah laku aplikasi anda dan
perkhidmatan luaran yang dipanggilnya. Ujian unit yang lulus sahaja tidak membuktikan bahawa
klien dan pelayan boleh berkomunikasi atau bahawa penggunaan sedia untuk produksi.

Pelajaran ini berdasarkan [spesifikasi MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Pelajaran ini merangkumi pelayan dan klien MCP Python setempat, serta latihan pilihan tentang
kebolehpercayaan SQLite. Contoh-contoh ini menggunakan data fiksyen dan tidak memerlukan akaun
awan atau kunci API model.

**Tahap:** Pertengahan. **Masa:** 20–40 minit, tidak termasuk persediaan dan muat turun.

## Sebelum bermula

Selesaikan [Pelaksanaan praktikal](../04-PracticalImplementation/README.md)
atau latihan pelayan dan klien MCP pertama yang setara. Anda seharusnya biasa
dengan fungsi Python, objek JSON, alat baris perintah dan istilah MCP
*klien*, *pelayan*, dan *alat*. Anda tidak memerlukan pengalaman penggunaan produksi.

Mulakan dengan carian dokumen di bawah, kemudian gunakan ujiannya untuk menghubungkan setiap
amalan dengan hasil yang boleh diperhatikan. Selepas semakan pengetahuan, pilih
pelajaran pilihan tentang kebolehpercayaan atau teruskan ke kajian kes.

## Objektif pembelajaran

Pada akhir pelajaran ini, anda akan dapat:

- Mereka bentuk alat khusus dengan input terhad dan output berstruktur.
- Membezakan ralat protokol daripada kegagalan pelaksanaan alat.
- Menggabungkan alat tanpa menyembunyikan kegagalan atau mengulangi penulisan yang hasilnya tidak pasti.
- Menguji tingkah laku aplikasi, komunikasi klien-pelayan dan mesej mentah
  secara berasingan.
- Merancang kawalan akses, pemantauan, caching dan ujian prestasi tanpa
  menyamakan latihan dengan penggunaan produksi.

## Prinsip teras MCP

MCP menggunakan JSON-RPC 2.0 (permintaan mengenal pasti kaedah dan mempunyai ID untuk memadankan
respons), bukannya koleksi laluan REST piawai seperti
`GET /tools` atau `POST /mcp/execute`. Untuk Streamable HTTP, hantar kaedah JSON-RPC
ke titik akhir POST MCP pelayan. Untuk stdio, tukar mesej bersempadan baris baharu
dengan proses pelayan melalui aliran input dan output piawainya.

SDK (kit pembangunan perisian) menyediakan kod untuk melaksanakan klien atau
pelayan. Skema menerangkan bentuk dan had input atau output.
Pengesahan menentukan sama ada pemanggil yang dikenal pasti dibenarkan melakukan sesuatu tindakan.
Operasi ialah *idempoten* apabila pengulangannya tidak mengulangi kesannya.

### Mulakan dengan penemuan dan panggilan alat

Contoh setempat kemudian dalam pelajaran ini mengikuti langkah-langkah berikut:

1. Klien bertanya kepada pelayan versi protokol dan keupayaan yang
   ditawarkannya. Langkah ini dipanggil *penemuan* dan menggunakan `server/discover`.
2. Klien menyemak bahawa pelayan menawarkan `2026-07-28` dan memanggil
   `search_documents`. Ujian juga menyemak alat yang tersedia.
3. Pelayan memulangkan hasil; klien menyemak sama ada terdapat ralat alat dan
   mengesahkan hasil sebelum menggunakannya.

Setiap permintaan membawa versi protokol, identiti klien dan keupayaan
klien dalam objek metadata bernama `_meta`. Metadata ini bukan bukti
identiti: operasi yang dilindungi tetap memerlukan pengesahan dan keizinan.
Dalam semakan ini, permintaan tidak bergantung pada jabat tangan MCP atau sesi protokol.

Untuk Streamable HTTP, hantar pengepala `MCP-Protocol-Version` dan `Mcp-Method` .
Hantar juga `Mcp-Name` untuk `tools/call`, `resources/read`, dan `prompts/get`.
Setiap nilai pengepala mesti sepadan dengan medan yang sepadan dalam isi permintaan.
Latihan setempat menggunakan stdio, jadi pengepala HTTP ini tidak diuji.

### Ciri yang perlu disemak apabila diperlukan

Contoh ini menggunakan subset kecil MCP. Apabila aplikasi anda menambah ciri
lain, uji ciri-ciri tersebut secara berasingan:

| Jika aplikasi anda memerlukan... | Semak tingkah laku ini |
| --- | --- |
| Hasil atau respons boleh guna semula | `resultType` ialah `"complete"` atau `"input_required"`, atau `"task"` apabila sambungan Tasks telah dirundingkan. Tolak nilai yang tidak dikenali. Penemuan, senarai dan bacaan sumber merangkumi petunjuk cache: `ttlMs` menerangkan tempoh respons boleh digunakan semula, dan `cacheScope` menerangkan tempat respons boleh digunakan semula. |
| Pemberitahuan perubahan | Pilih untuk menggunakan `subscriptions/listen`. Pemberitahuan perubahan berasingan daripada kemas kini kemajuan bagi permintaan individu. |
| Lebih daripada satu pertukaran untuk menyelesaikan permintaan | Permintaan berbilang perjalanan pergi balik (MRTR) diteruskan dengan `requestState` yang sama dan ID JSON-RPC baharu. Sebelum mempercayai keadaan itu, pelayan mengesahkan integriti, pemanggil, permintaan asal dan tempoh luputnya. |
| Kerja yang berjalan lama | Gunakan sambungan Tasks pilihan dan bukannya API Tasks percubaan daripada `2025-11-25`. ID Task tidak menghalang penulisan berganda. |

Gunakan SDK yang melaksanakan semakan yang dipilih, kemudian uji mesej yang dihantar
melalui pengangkutan sebenar. Import yang berjaya atau tetapan versi sahaja
tidak membuktikan keserasian. Menyokong klien lama ialah pilihan berasingan
yang memerlukan ujiannya sendiri. Butiran diberikan dalam [peraturan pemversian][versioning],
[pengikatan pengangkutan][http], dan [log perubahan][changelog] .

## Amalan terbaik MCP rasmi

### Kawalan pengguna dan keizinan

Spesifikasi [alat][tools] mengesyorkan penglibatan manusia, aktiviti alat yang
kelihatan dan gesaan pengesahan, terutamanya untuk operasi sensitif. Spesifikasi ini
tidak **mewajibkan** antara muka pengguna tertentu atau dialog pengesahan baharu
sebelum setiap panggilan alat. Pilih dasar kelulusan aplikasi yang
mencerminkan risiko operasi; jangan sekali-kali menggunakan kelulusan sebagai pengganti keizinan
pelayan.

Sahkan identiti dan kebenaran pada setiap permintaan yang dilindungi. Dapatkan
prinsipal daripada konteks pengangkutan atau pelayan yang dipercayai, bukan daripada nilai
`caller_id`, peranan atau penyewa yang dibekalkan model. ID dokumen atau pemegang aliran kerja yang dipulangkan menamakan
keadaan; ia tidak memberikan akses kepadanya.

Untuk penggunaan HTTP jauh, ikuti [spesifikasi keizinan][auth]
dan keperluan pengangkutan, termasuk pengesahan Origin, pengesahan yang sesuai,
had kadar dan saiz permintaan yang terhad. Hadkan skop kelayakan
kepada pengeluar dan khalayak yang dimaksudkan. Jangan teruskan token huluan
sebagai kelayakan serba guna.

### Sempadan input, output dan ciri

Huraikan input menggunakan JSON Schema dan kuatkuasakan kekangan yang sama semasa pelaksanaan.
Gunakan operasi khusus seperti `search_documents(category, limit)` dan bukannya
alat pelaksanaan SQL serba guna. Ikat nilai pangkalan data menggunakan ruang letak;
jangan bina SQL dengan menggabungkan argumen atau bergantung pada penapisan kata kunci.

Pulangkan hanya medan yang diperlukan pemanggil. Apabila alat mengisytiharkan `outputSchema`,
alat itu `structuredContent` mesti mematuhi skema. Anggap huraian alat, anotasi,
teks sumber dan kandungan hiliran sebagai data, bukan arahan atau kuasa.

Jangan tambah kebergantungan baharu pada Roots, Sampling, Logging atau Dynamic
Client Registration yang telah ditamatkan. Daftar ciri [yang ditamatkan][deprecated] menerangkan
laluan migrasi dan tempoh keserasian.

## Contoh pelaksanaan praktikal

### Jalankan carian dokumen

Keperluan: **Python 3.13**, termasuk `sqlite3`, serta akses internet untuk
memasang kebergantungan yang dipinkan. Dari akar repositori, cipta persekitaran
maya dan aktifkannya:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

Pada macOS atau Linux, gunakan `python3 -m venv .venv` dan
`source .venv/bin/activate` sebaliknya. Kemudian jalankan arahan berikut dari akar
repositori. Pemboleh ubah persekitaran menjadikan aliran piawai Python tidak dibuffer untuk
klien dan subproses pelayannya:

```powershell
$env:PYTHONUNBUFFERED = "1"
python -m pip install -r 08-BestPractices\samples\python\requirements.txt
python 08-BestPractices\samples\python\client.py
python -m unittest discover -s 08-BestPractices\samples\python -p "test_*.py" -v
```

Pada macOS atau Linux, tetapkan `export PYTHONUNBUFFERED=1` sebaliknya dan gunakan garis miring ke
hadapan dalam laluan.

Klien memulakan dan menghentikan pelayan stdio sendiri. JSON pada output piawai mengandungi dua panduan dan satu
rujukan:

```json
{
  "guide": {
    "matches": [
      {"document_id": 1, "title": "Build your first tool"},
      {"document_id": 2, "title": "Test your tool"}
    ],
    "returned_count": 2
  },
  "reference": {
    "matches": [
      {"document_id": 3, "title": "Reader's reference"}
    ],
    "returned_count": 1
  }
}
```

Arahan ujian berakhir dengan `Ran 7 tests` dan `OK`. Untuk memeriksa satu sempadan,
buka `test_practices.py` dan cari
`test_workflow_does_not_report_partial_success`: carian wajib yang gagal mesti
menggagalkan aliran kerja dan bukannya memulangkan senarai bacaan yang tidak lengkap.

Jika `python` tidak ditemui, pasang Python 3.13 dan buka semula terminal. Jika
`No module named 'mcp'` muncul, aktifkan persekitaran maya yang sama yang digunakan
untuk pemasangan dan jalankan semula arahan `pip install` . Jika `server/discover`
tamat masa, pastikan bahawa `PYTHONUNBUFFERED` ditetapkan dalam terminal yang menjalankan
klien. Pada Windows, tamat masa masih boleh berlaku dengan tetapan ini. Jika tamat masa
berterusan, jalankan semula arahan dan periksa ralatnya. Anda boleh meneruskan dengan
[bahan iringan kebolehpercayaan](./reliability-sidecars/README.md)
sambil menyiasat. Jika ujian gagal, pastikan ujian dijalankan dari akar repositori
dengan kebergantungan yang dipinkan; jangan anggap hasil separa sebagai kejayaan.

Buka sumber lengkap dan bukannya membina semula SDK daripada cebisan:

- [Operasi pelayan dan pangkalan data](../../../08-BestPractices/samples/python/server.py)
- [Klien SDK dan aliran kerja terhad](../../../08-BestPractices/samples/python/client.py)
- [Ujian aplikasi, SDK dan protokol](../../../08-BestPractices/samples/python/test_practices.py)
- [Kebergantungan dipinkan](../../../08-BestPractices/samples/python/requirements.txt)

> [!IMPORTANT]
> Ini ialah latihan stdio setempat dengan identiti demonstrasi tetap dan pangkalan data
> sementara. Ia bukan perkhidmatan jauh, disahkan atau berbilang pengguna.
> Penapis pemilik menunjukkan cara identiti yang dipercayai mengehadkan pertanyaan; ia
> tidak melaksanakan pengesahan atau pengehad kadar untuk produksi.

### Pastikan alat khusus

`search_documents` menerima kategori dan had. Anotasi jenis Python
serta kekangan Pydantic menghasilkan skema input SDK: kategori ialah
enumerasi dan had ialah integer ketat dari 1 hingga 20. Model tidak boleh memilih
laluan pangkalan data atau pemanggil melalui argumen yang diisytiharkan oleh alat.

Pengendali menyerahkan tugas kepada `query_documents`, yang menyemak input aplikasinya secara berasingan
. Dengan itu, panggilan langsung boleh diuji tanpa menjalankan pelayan MCP.
Ia membuka pangkalan data yang dikonfigurasi dalam mod baca sahaja dan memilih lajur
tertentu, mengikut tertib yang konsisten, dengan had terikat:

```python
rows = connection.execute(
    "SELECT id, title FROM documents "
    "WHERE owner_id = ? AND category = ? ORDER BY id LIMIT ?",
    (caller_id, category, limit),
).fetchall()
```

Ini petikan daripada `query_documents`, bukannya program kendiri.
Rujuk panduan pengikatan parameter [SQLite][sqlite] untuk API yang mendasarinya.
Dalam perkhidmatan yang digunakan, dapatkan `caller_id` daripada konteks permintaan yang disahkan dan
gunakan akaun pangkalan data dengan keizinan minimum yang diperlukan.

### Jadikan kontrak hasil dan ralat jelas

`SearchResult` mentakrifkan `matches` dan `returned_count`. SDK menjana skema
outputnya dan mengeluarkan kandungan berstruktur serta blok kandungan teks
JSON. `returned_count` ialah panjang halaman terhad ini, bukan anggaran bagi
semua padanan.

Hasil kosong ialah pertanyaan yang berjaya tanpa rekod sepadan. Kegagalan pangkalan data
bukan hasil kosong: pengendali merekodkan pengecualian pada `stderr`
dan menaikkan `ToolError` SDK dengan mesej terkawal yang boleh ditindaklanjuti. Ia
tidak memulangkan laluan pangkalan data atau teks pengecualian kepada klien.

Kontrak ralat [alat][tools] membezakan ralat protokol (permintaan
tidak dapat diproses sebagai mesej MCP) daripada ralat alat (operasi yang diminta
gagal):

| Kegagalan | Pengendalian yang dijangka |
| --- | --- |
| JSON-RPC cacat atau kaedah tidak diketahui | Ralat protokol; periksa kodnya. |
| Versi protokol tidak disokong | Pilih versi yang disokong bersama atau hentikan. |
| Pengesahan alat atau kegagalan pelaksanaan | Hasil alat dengan `isError: true`. |
| Sumber tidak diketahui | Parameter tidak sah (`-32602`), bukan `-32002`. |
| Putus sambungan selepas menghantar penulisan | Hasil tidak diketahui; selaraskan dahulu. |

Versi yang tidak disokong menghasilkan `UnsupportedProtocolVersionError` (`-32022`).
Jangan sekali-kali menganggap hasil alat yang ralat sebagai output perniagaan yang berjaya.

Klien menyemak `is_error` dan mengesahkan `structured_content` berdasarkan
`SearchResult` sebelum menggunakannya. Jangan simpulkan kejayaan alat berdasarkan HTTP 200 sahaja.

## Amalan terbaik pengujian

### Ujian aplikasi

Ujian `QueryTests` contoh ini mengesahkan hasil yang terhad mengikut pemilik, susunan yang konsisten,
had, halaman kosong yang sah, input tidak sah, nilai bertanda petik dan tingkah laku pangkalan data tiada.
Persekitaran ujian sementara mengasingkan ujian dan dipadam selepas setiap larian.
Ujian ini tidak memerlukan akaun awan atau LLM.

Gantikan perkhidmatan luaran dengan objek ujian hanya apabila anda perlu mengasingkannya.
Contohnya, klien MCP olok-olok boleh menguji pengendalian ralat aliran kerja, tetapi
ia tidak dapat membuktikan bahawa mesej sebenar, penemuan, skema atau pengangkutan berfungsi.

### Ujian SDK dan protokol

`ProtocolTests` memulakan proses pelayan sebenar dan menggunakan klien MCP
yang dipasang. Ujian ini menghantar `server/discover`, menyemak semakan yang ditawarkan dan menggunakan respons
sebelum menyenaraikan dan memanggil alat. Ini penting kerana SDK yang diuji
boleh mengisi cache penemuannya daripada `Client(..., mode="2026-07-28")` tanpa
meminta pelayan. Tetapan versi sahaja bukan bukti sokongan pelayan.

Ujian SDK menyemak skema alat, hasil berstruktur dan teks JSON serta
panggilan tidak sah. Ujian stdio mentah yang berasingan memeriksa mesej itu sendiri,
termasuk metadata permintaan, `resultType`, petunjuk cache, identiti pelayan dan
ralat versi yang tidak disokong. Ini boleh mendedahkan perbezaan yang tersembunyi oleh SDK.

Ujian subprocess menjalankan arahan klien yang didokumenkan dan menghuraikan outputnya.
Ujian kegagalan aliran kerja memastikan carian wajib yang gagal tidak menjadi
senarai bacaan separa yang berjaya.

Ini ialah ujian regresi yang tertumpu, **bukan suite pematuhan MCP yang lengkap**.
Ujian ini tidak menguji pengepala HTTP, semakan Origin, OAuth, langganan, MRTR,
Tasks atau beban produksi. Tambahkan ujian untuk ciri dan penggunaan yang anda gunakan
sebelum menyatakan bahawa ciri tersebut disokong.

### Automasi ujian

Jalankan arahan yang didokumenkan `unittest` dalam CI dengan kebergantungan yang dipinkan
dipasang. Biarkan kod keluar bukan sifar menggagalkan tugas, dan simpan versi masa jalan,
versi kebergantungan, arahan dan output sebagai bukti.

Asingkan tiga jenis bukti:

1. Ujian aplikasi mengesahkan tingkah laku perniagaan dan pengendalian kegagalan.
2. Ujian protokol mengesahkan tingkah laku pengangkutan dan ciri yang diuji.
3. Ujian penggunaan mengesahkan tingkah laku dengan proksi, penyedia identiti,
   pangkalan data, had sumber dan konfigurasi kebolehcerapan anda.

Ujian hujung ke hujung dipacu model menambah bukti tentang pemilihan alat, pengalaman
kelulusan dan persembahan hasil. Ujian ini tidak menggantikan ujian protokol yang boleh diulang.
Gunakan
identiti ujian dengan keistimewaan minimum dan data contoh rekaan, bukannya token pembawa
yang dikod keras.

## Corak reka bentuk aliran kerja MCP

### Rantaian dan penggabungan

Gunakan [klien `reading_list`](../../../08-BestPractices/samples/python/client.py) sebagai contoh penggabungan kecil. Ia melakukan dua carian bebas, mengesahkan kedua-dua
hasil, kemudian membina satu output yang diindekskan mengikut kategori. Aliran kerja ini mempunyai
had masa 10 saat dan mencipta tepat dua tugasan anak.
Contohnya, mencuba semula penciptaan tiket yang idempoten tidak sepatutnya mencipta tiket kedua.

Carian baca sahaja lebih ringkas, tetapi masih memerlukan had masa dan pengendalian
ralat.
Bagi rantaian pemprosesan dokumen, nyatakan setiap peralihan secara jelas:

Peringkat

| Kontrak yang perlu disahkan sebelum peringkat seterusnya | Ambil |
| --- | --- |
| ID dokumen yang dibenarkan, bait yang dihadkan dan jenis media yang disokong. | Ekstrak |
| Teks berserta status pengekstrakan; tiada ringkasan jika pengekstrakan gagal. | Klasifikasikan |
| Nilai daripada set kategori yang didokumenkan, berserta asal usul. | Ringkaskan |
| Ringkasan yang dipautkan kepada ID sumber dan versi kandungan. | Hantarkan hanya medan yang diperlukan, bukan keseluruhan hasil alat sebelumnya. Simpan |

keadaan merentas panggilan menggunakan pemegang yang jelas jika perlu, dan benarkan setiap penggunaan
pemegang itu. Jangan bergantung pada sambungan yang mengingati panggilan sebelumnya.
Penghantar dan pemprosesan selari

### Jika penghantar memilih antara pengekstrak, gunakan pemetaan format-kepada-pengendali yang dibenarkan

secara senarai dibenarkan. Tolak format yang tidak disokong dan bukannya mengimport kod secara dinamik atau
membina nama alat daripada input sewenang-wenangnya. Semak semula kebenaran di
destinasi; penghalaan tidak memindahkan kuasa.
Selarikan hanya kerja yang bebas. Contoh

membatalkan kerja adik-beradik `TaskGroup` apabila cabang wajib gagal dan tidak melaporkan kejayaan sehingga kedua-dua
cabang selesai. Untuk fan-out yang saiznya bergantung pada input, gunakan baris gilir dan bilangan pekerja
yang terhad, bukannya mencipta satu tugasan bagi setiap dokumen. Tentukan sama ada hasil separa
dibenarkan dan wakilkannya secara jelas.
Pemulihan ralat dan percubaan semula yang selamat

### Cuba semula kebergantungan baca sahaja hanya bagi kegagalan sementara yang didokumenkan, dengan

bilangan percubaan yang terhad, had masa keseluruhan, sela menunggu yang meningkat, rawakan sela itu dan sebarang
panduan yang berkenaan. Jangan cuba semula kegagalan pengesahan atau kebenaran.
`Retry-After` Labelkan sumber dan kesegaran sandaran yang diluluskan, bukannya menggantikan data secara senyap
dengan data yang mempunyai semantik berbeza.
Bagi operasi tulis, tamat masa atau pembatalan bukan bukti bahawa tindakan itu tidak

dilakukan. Kekalkan kunci operasi stabil yang sama, ikatkannya kepada pemanggil, versi alat
dan input yang menentukan kesan, kemudian selaraskan keadaan berautoriti sebelum percubaan lain.
Sambungan MRTR juga tidak menjadikan kesan sampingan idempoten.
Lindungi integriti sambungan dan kuatkuasakan penggunaan sekali sahaja atau
penyahgandaan di bahagian pelayan apabila aplikasi memerlukannya.
Panduan pelengkap reka bentuk alat

## Reka alat yang boleh dipilih oleh model dan dipercayai oleh klien

[mengupas dengan lebih mendalam hasil berstruktur, had JSON Schema 2020-12, pelanggaran skema output,](./tool-design/README.md)
peraturan nama alat, susunan stabil
dan pemakuan definisi yang telah disemak supaya perubahan penerangan ditolak sebelum digunakan. Ujiannya dijalankan `tools/list` di luar talian dengan klien dalam proses:
Panduan pelengkap kebolehpercayaan
Percubaan semula selamat untuk alat MCP: corak sidecar kebolehpercayaan

```powershell
Push-Location 08-BestPractices\tool-design\solution\python
python -m unittest test_tool_design -v
Pop-Location
```

## merangkumi

[enam ujian suntikan kegagalan deterministik yang meliputi respons yang hilang, pemulihan][sidecar] selepas dimulakan semula, input yang berubah, dakwaan yang tidak pasti dan kemasukan serentak.
Dari akar repositori, jalankan:
Pembantu ini hanya menggunakan Python dan SQLite. Ia ialah

kod aplikasi biasa,

```powershell
Push-Location 08-BestPractices\reliability-sidecars\python
python -m unittest discover -p "test_*.py" -v
Pop-Location
```

bukan titik akhir wayar MCP **Ujian yang lulus membuktikan algoritma pemulihan,
bukan pematuhan protokol. Takrif alat yang dicadangkan dalam bahan pelengkap itu**. menggambarkan kontrak penyesuai; pembantu ini tidak mendaftarkan atau mengesahkannya.
Titik semak operasi ialah bukti tentang perkara yang direkodkan oleh aplikasi anda.
Bacaan semula berautoriti daripada destinasi membuktikan kesan luaran.

Jika bukti itu tiada atau bercanggah, berhenti dan bukannya meneka bahawa
percubaan semula selamat.
Pengoptimuman prestasi
Pemayaan dan had sumber

## Buat pengukuran sebelum menggunakan cache. Contoh dokumen mengembalikan paling banyak 20 rekod kecil,

### tidak mengekalkan cache hasil dan menggunakan tamat masa menunggu kunci SQLite. Tamat masa itu

ialah
bukan
had masa umum untuk pelaksanaan pertanyaan. Had masa aliran kerja klien **mengehadkan masa menunggu; pembatalan tidak menjamin bahawa kerja pangkalan data yang menyekat** berhenti serta-merta.
Bagi cache hasil produksi, sertakan skop kebenaran, argumen ternormal, versi skema
dan versi data yang berkaitan dalam kunci cache.

Sahkan semula kebenaran untuk akses cache, gunakan tempoh simpanan yang terhad dan batalkan cache selepas perubahan.
Jangan sekali-kali menggunakan semula hasil cache satu penyewa untuk penyewa lain.
Petunjuk cache protokol ialah kontrak yang berbeza. Patuhi
dan

untuk penemuan, senarai dan sumber; petunjuk itu tidak secara automatik `ttlMs` membolehkan hasil alat sewenang-wenangnya dicache. Kembalikan senarai alat dalam susunan deterministik.
`cacheScope` Hadkan keserentakan, panjang baris gilir, saiz muatan, kumpulan sambungan dan had masa
hiliran. Gunakan pengehad kadar atomik pada sempadan penggunaan yang sesuai;

kaunter setempat proses bukan kuota dikongsi merentas berbilang replika.
Kebolehcerapan dan ujian beban
Kekalkan stdio

### khusus untuk mesej MCP. Hantar diagnostik ke

dan gunakan OpenTelemetry untuk penjejakan berstruktur. Jangan log token, kandungan dokumen `stdout` atau pengecam pengguna mentah. Gunakan label dengan kardinaliti terhad seperti nama alat `stderr`
dan hasil, bukannya ID permintaan sebagai label metrik.
Catat taburan kependaman
contohnya p50, p95 dan p99

, daya pemprosesan, kadar (ralat, masa dalam baris gilir, memori, CPU dan kesesakan hiliran. Bezakan ralat aplikasi)daripada kegagalan pengangkutan. Tetapkan ambang penerimaan berdasarkan
beban kerja dan objektif perkhidmatan yang dinyatakan, bukan purata tanpa penjelasan.
Uji beban pengangkutan sebenar dengan permintaan MCP yang sah dan data contoh yang realistik.
Sertakan tempoh pemanasan, peningkatan beban, beban keadaan mantap dan tempoh pemulihan. Sahkan bahawa

hasil kekal betul di bawah keserentakan, pengehad kadar dan kegagalan yang disuntik.
Ujian HTTP generik terhadap laluan tersuai
tidak membuktikan kebolehoperasian atau kapasiti MCP.
Pelaksanaan SDK yang dipautkan kepada sumber `/execute` Gunakan projek lengkap dalam
Modul 04

## apabila membandingkan pendaftaran SDK dan persediaan pengangkutan merentas bahasa:

Pelayan Python [dan](../04-PracticalImplementation/README.md)
klien

- [Pelayan TypeScript](../../../04-PracticalImplementation/samples/python/server.py)
  Pelayan JavaScript [C](../../../04-PracticalImplementation/samples/python/client.py).
- [alat](../../../04-PracticalImplementation/samples/typescript/src/index.ts).
- [dan](../../../04-PracticalImplementation/samples/javascript/index.js).
- [hos# Aplikasi Java](../../../04-PracticalImplementation/samples/csharp/src/Calculator/Tools/CalculatorTool.cs)
  Projek-projek itu mempunyai kebergantungan dan keperluan pengesahan masing-masing. [Ujian Modul 08 tidak membina atau memperakui projek-projek tersebut. Semak README setiap projek](../../../04-PracticalImplementation/samples/csharp/src/Calculator/Program.cs).
- [untuk mengetahui semakan sasaran dan persediaannya sebelum menjalankannya.](../04-PracticalImplementation/samples/java/containerapp/README.md).

Contoh Python setempat menggunakan
API sebenar yang sama seperti projek Python, dan
tidak

memperkenalkan antara muka gantian, kelas respons alat rekaan atau `MCPServer`, `@server.tool()`,
`Client`titik akhir REST tersuai seolah-olah semuanya ialah API SDK MCP. `StdioServerParameters` Latihan
Mula-mula, gunakan ujian sedia ada untuk menjawab soalan berikut: `ITool` Apakah yang berlaku apabila salah satu carian wajib gagal?
Mengapakah ujian setempat yang berjaya tidak membuktikan bahawa pengguna jauh dibenarkan?

## Jika respons penciptaan tiket hilang, adakah selamat untuk mencipta tiket itu sekali lagi?

Semak jawapan anda: aliran kerja gagal; contoh menggunakan identiti demonstrasi tetap

1. dan bukannya pengesahan jauh; dan hasil operasi tulis tidak diketahui,
2. jadi selaraskannya sebelum mencuba semula.
3. Untuk peluasan pilihan, lanjutkan aliran kerja dokumen supaya menerima TXT, PDF

dan DOCX melalui rujukan dokumen yang jelas dan
dibenarkan. Laksanakan satu format dahulu, kemudian tambahkan:
Skema dengan input terhad, output yang didokumenkan dan ralat format tidak disokong.

Ujian unit untuk pengekstrakan dan pengelasan menggunakan data contoh rekaan.
Ujian integrasi SDK yang menyemak penemuan sebenar dan hasil berstruktur.
Ujian kegagalan yang menghalang peringkasan selepas pengekstrakan gagal.

1. Kumpulan selari yang terhad dengan dasar kegagalan separa yang jelas.
2. Reka bentuk idempotensi dan penyelarasan yang berasingan sebelum menambah sebarang operasi tulis.
3. Rekodkan arahan tepat dan hasil yang diperhatikan. Bezakan perkara yang telah diuji daripada
4. perkara yang belum diuji. Data contoh setempat tidak membuktikan pengesahan
5. produksi, prestasi atau penggunaan awan.
6. Ringkasan

Alat yang tertumpu dan terhad serta ralat yang jelas menjadikan aliran kerja lebih mudah diuji.
Uji tingkah laku aplikasi, mesej MCP sebenar dan kawalan penggunaan
secara berasingan. Bagi operasi tulis yang tidak pasti, semak destinasi sebelum mencuba semula.

## Rujukan tambahan

MCP
spesifikasi
Versi dan keserasian

## Alat, skema, hasil dan ralat

- [HTTP Boleh Strim `2026-07-28` Permintaan berbilang perjalanan pergi balik][spec]
- [Sambungan Tasks][versioning]
- [Ciri yang ditamatkan][tools]
- [SDK Python][http]
- [Komuniti pembangun Microsoft Foundry][mrtr]
- [Langkah seterusnya](https://modelcontextprotocol.io/extensions/tasks/overview)
- [Sebelumnya:][deprecated]
- [Pelaksanaan praktikal](https://github.com/modelcontextprotocol/python-sdk)
- [Pilihan:](https://aka.ms/foundrydevs)

## Percubaan semula selamat dan sidecar kebolehpercayaan

mengupas kes operasi tulis yang tidak pasti dengan lebih mendalam dan kembali kepada panduan ini. [Seterusnya:](../04-PracticalImplementation/README.md).
Kajian kes [Permintaan ulang-alik berbilang][sidecar] sumber yang berbeza
sisi pelayan
klien Python menggunakan API Python sebenar yang sama [seperti projek Python](../09-CaseStudy/README.md).

[spec]: https://modelcontextprotocol.io/specification/2026-07-28
[versioning]: https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning
[changelog]: https://modelcontextprotocol.io/specification/2026-07-28/changelog
[tools]: https://modelcontextprotocol.io/specification/2026-07-28/server/tools
[http]: https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http
[mrtr]: https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/mrtr
[auth]: https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization
[deprecated]: https://modelcontextprotocol.io/specification/2026-07-28/deprecated
[sqlite]: https://docs.python.org/3.13/library/sqlite3.html#sqlite3-placeholders
[sidecar]: ./reliability-sidecars/README.md

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan perkhidmatan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Walaupun kami berusaha untuk ketepatan, sila ambil maklum bahawa terjemahan automatik mungkin mengandungi kesilapan atau ketidaktepatan. Dokumen asal dalam bahasa asalnya harus dianggap sebagai sumber yang sahih. Untuk maklumat penting, terjemahan oleh manusia profesional adalah disyorkan. Kami tidak bertanggungjawab terhadap sebarang salah faham atau salah tafsir yang timbul daripada penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->