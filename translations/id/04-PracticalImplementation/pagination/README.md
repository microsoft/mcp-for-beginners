# Paginasi dan kumpulan hasil besar

Pelajaran ini ditujukan untuk [spesifikasi MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Tingkat:** Menengah. **Perkiraan waktu:** 45–90 menit, tidak termasuk penyiapan
dan unduhan. Gunakan CPython `3.13.17` dan `mcp` SDK resmi `2.3.0`.

Sebelum memulai, selesaikan [implementasi praktis](../README.md) atau
nyaman menjalankan klien dan server Python melalui input standar/output
(`stdio`). Kursor adalah penanda halaman berikutnya yang diberikan server; kursor
opak adalah nilai yang diperlakukan klien sebagai nilai tanpa interpretasi.

Pelajari cara mengembalikan halaman terbatas, membawa kursor opak, mempertahankan urutan yang stabil,
dan menolak kursor yang tidak valid. Contoh yang dapat dijalankan
[server](../../../../04-PracticalImplementation/pagination/server.py) dan [klien](../../../../04-PracticalImplementation/pagination/client.py) menggunakan SDK resmi.

## Mengapa perlu melakukan paginasi?

Mengembalikan seluruh basis data atau direktori dapat menghabiskan memori, menunda respons
berguna pertama, dan melampaui batas konteks atau permintaan klien. Ambil dan
proses satu halaman terbatas setiap kali.

MCP mendukung paginasi berbasis kursor pada `tools/list`, `resources/list`,
`prompts/list`, dan `resources/templates/list`. Sebuah halaman berisi entri dan,
jika ada halaman berikutnya, `nextCursor`. Klien mengirim nilai yang sama persis sebagai
`cursor` dalam permintaan berikutnya. Kursor yang tidak ada atau bernilai null `nextCursor` mengakhiri penelusuran.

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

Klien memulai subprosesnya sendiri dan mencetak nama kedua belas item dalam JSON.
Rangkaian pengujian mencakup katalog ini, fixture kursor kosong, lab caching,
dan contoh Python implementasi praktis.
Cari `"items": ["Item 001", ... "Item 012"]` dan
`"supported_versions"` yang berisi `2026-07-28`. JSON yang persis akan dicetak pada
satu baris. Untuk berhenti lebih awal, tekan Ctrl+C.

Jika PowerShell memblokir aktivasi, gunakan interpreter secara langsung:
`.\.venv\Scripts\python.exe -m pip install -r ..\samples\python\requirements-test.txt`,
lalu `.\.venv\Scripts\python.exe client.py` dan
`.\.venv\Scripts\python.exe -m pytest -q ..\samples\python\tests` setelah
instalasi. Jika impor gagal, pastikan perintah instalasi berhasil
di lingkungan aktif.

**Pemecahan masalah Windows:** Penemuan dapat mengalami timeout meskipun
`PYTHONUNBUFFERED=1`. Jika klien atau pengujian mengalami timeout saat menunggu
`server/discover`, periksa versi Python dan `mcp` Anda, catat kesalahannya,
dan jangan berasumsi katalog telah ditelusuri.

Katalog ini bersifat publik, tidak dapat diubah, dan sengaja dibuat kecil: dua belas resource
yang disajikan dalam halaman berisi empat item. Ini tidak menunjukkan kinerja basis data atau
otorisasi. Kedua endpoint adalah proses stdio lokal, bukan layanan jarak jauh.

## Pahami implementasinya

### Callback server

[server.py](../../../../04-PracticalImplementation/pagination/server.py) menggunakan `on_list_resources` callback
SDK tingkat rendah karena perlu mengendalikan paginasi secara eksplisit. Callback adalah fungsi yang
dipanggil SDK saat permintaan masuk. Callback ini menerima parameter
paginasi dan mengembalikan sebuah `ListResourcesResult`. SDK menambahkan detail
server dan petunjuk cache: private berarti hasilnya bukan untuk cache bersama,
dan masa berlaku nol berarti hasil tersebut tidak boleh digunakan kembali sebagai hasil baru.

Server hanya mengenali penanda halaman persis yang dapat diterbitkannya untuk versi
katalog `v1`. Server tidak mengubah masukan sembarang menjadi offset daftar tanpa pemeriksaan.
Kursor kosong, berformat tidak benar, di luar rentang, atau kedaluwarsa akan mengembalikan `-32602`
(`Invalid Params`), bukan diam-diam memulai ulang dari halaman pertama. Server ini
tidak pernah menerbitkan `""`, jadi di sini kursor kosong hanyalah kursor yang tidak
diterbitkannya. Server lain mungkin menerbitkan `""` sebagai kursor sungguhan; lihat
[Bedakan kursor kosong dari kursor yang tidak disertakan](#tell-an-empty-cursor-from-an-omitted-one).
`resources/read` hanya menyelesaikan URI yang ada dalam katalog yang sama; item yang tidak dikenal
juga mengembalikan `-32602`.

Representasi string dari penanda halaman ini bukan API untuk klien. Klien
tidak boleh menguraikan, menambah, atau membuat sendiri penanda halaman.

### Penelusuran klien

[client.py](../../../../04-PracticalImplementation/pagination/client.py) memilih protokol saat ini dan mengirim
`server/discover` untuk menanyakan dukungan server. SDK juga menyimpan hasil penemuan yang
telah diisi sebelumnya saat versi dipilih. Hasil lokal itu saja tidak membuktikan
bahwa server menerima permintaan, jadi klien memeriksa dan
menggunakan respons sebenarnya.

Selanjutnya, penelusuran akan:

1. Meminta halaman pertama tanpa kursor.
2. Memproses entri yang dikembalikan dan membaca resource-nya.
3. Meneruskan `next_cursor` tanpa perubahan.
4. Berhenti hanya jika tidak ada kursor berikutnya. Pemeriksaannya menggunakan `cursor is None`, sehingga
   kursor string kosong melanjutkan penelusuran.
5. Menolak kursor berulang agar tidak terjebak dalam perulangan tanpa akhir.

Helper `iter_pages(client)` di [client.py](../../../../04-PracticalImplementation/pagination/client.py) menerapkan langkah 1,
3, 4, dan 5 serta menghasilkan satu halaman setiap kali.

Demonstrasi kecil ini mengumpulkan nama kedua belas item agar keluarannya mudah dibaca.
Untuk kumpulan data besar, proses atau hasilkan setiap halaman di dalam perulangan, alih-alih
menyimpan semua entri. Batasi juga jumlah halaman, waktu yang berlalu, dan pembacaan
resource hilir sesuai anggaran aplikasi Anda.

## Bedakan kursor kosong dari kursor yang tidak disertakan

Permintaan tanpa `cursor` meminta halaman pertama. Permintaan dengan
`cursor: ""` meminta halaman mana pun yang ditunjuk server dengan string kosong.
Ini adalah permintaan yang berbeda, jadi perlakukan secara berbeda.

Spesifikasi [paginasi](https://modelcontextprotocol.io/specification/2026-07-28/server/utilities/pagination)
menyatakan:

- Klien **WAJIB** memperlakukan kursor sebagai token opak.
- String kosong adalah kursor yang valid sehingga **TIDAK BOLEH** diperlakukan sebagai
  akhir hasil.
- Klien **SEBAIKNYA** memperlakukan `nextCursor` yang tidak ada sebagai akhir hasil.
- Kursor tidak valid **SEBAIKNYA** menghasilkan kesalahan dengan kode `-32602`.
- Klien **TIDAK BOLEH** mengasumsikan ukuran halaman tetap.

Spesifikasi [caching](https://modelcontextprotocol.io/specification/2026-07-28/server/utilities/caching)
menambahkan bahwa server **WAJIB** menerapkan `cacheScope` yang sama pada semua halaman respons
untuk permintaan daftar tertentu.

Latihan: di Python, bandingkan kursor dengan `None`. `if not cursor` dan
`if cursor:` keduanya memperlakukan `""` sebagai "tidak ada halaman lagi", sehingga penelusuran berhenti lebih awal
dan diam-diam menghilangkan sisa daftar. Di TypeScript, bandingkan dengan
`undefined` alih-alih menguji nilai truthy.

Pengujian [paginasi](../../../../04-PracticalImplementation/samples/python/tests/test_pagination.py) menggunakan server fixture kecil yang respons
pertamanya `nextCursor` adalah `""`. Setiap kasus diperiksa
secara terpisah:

| Pengujian | Permintaan | Hal yang dibuktikan |
| --- | --- | --- |
| `test_omitted_cursor_requests_the_first_page` | Tanpa kursor | Server mengembalikan halaman pertama, dan `nextCursor` -nya bernilai `""`, yang berarti masih ada hasil berikutnya. |
| `test_empty_cursor_requests_the_page_it_names` | `cursor: ""` | Server mengembalikan halaman kedua, bukan halaman pertama. |
| `test_traversal_continues_past_an_empty_cursor` | `iter_pages` | Penelusuran mengirim tanpa kursor, lalu `""`, kemudian `page-3`, mengembalikan kelima item, dan setiap halaman memiliki `ttlMs` serta `cacheScope`. |
| `test_empty_cursor_is_never_served_the_cached_first_page` | Halaman pertama yang dicache, lalu `cursor: ""` | Klien SDK hanya mencache halaman tanpa kursor. Permintaan `""` tetap diterima server. |

Untuk memeriksa pengujian sendiri, ubah `if cursor is None` di `iter_pages` menjadi
`if not cursor` lalu jalankan pengujian. Pengujian penelusuran gagal karena hanya halaman
pertama yang diambil. Kembalikan perubahan setelahnya.

## Pilih strategi kursor

| Data | Pendekatan yang sesuai | Batasan penting |
| --- | --- | --- |
| Katalog yang tidak dapat diubah | Penanda halaman berversi yang persis | Tolak versi yang kedaluwarsa |
| Tabel yang berubah | Kunci stabil ditambah pemecah seri | Tentukan perilaku penyisipan/dan penghapusan |
| Laporan snapshot, ditetapkan pada satu waktu tertentu | ID snapshot dan kunci terakhir | Kedaluwarsakan snapshot yang disimpan |
| Kueri privat | Status dilindungi dan dikaitkan dengan pemanggil | Otorisasi ulang setiap halaman |

Jika beberapa baris memiliki nilai pengurutan yang sama, pemecah seri adalah nilai unik tambahan,
seperti ID item, yang memberi urutan konsisten.

Opak bukan berarti terenkripsi atau sulit ditebak. Kursor bukan autentikasi
atau izin untuk membaca item. Base64 merepresentasikan data sebagai teks dan mudah
didekode; ini bukan enkripsi. Base64 saja tidak memberikan integritas maupun
kerahasiaan. Untuk data sensitif, ikat status kursor apa pun ke pemanggil terverifikasi,
kueri, urutan pengurutan, versi kumpulan data, dan masa berlaku. Tolak status yang diubah atau
kedaluwarsa dan hindari menyimpan rahasia di dalam kursor.

Untuk basis data, terapkan pengurutan, pemfilteran, dan batas halaman pada sumber data.
Memuat semua baris lalu memotongnya tidak mengatasi tekanan memori.
Jangan berasumsi urutan iterasi direktori akan tetap stabil di seluruh permintaan halaman.

## Validasi perilaku

Pengujian [protokol](../../../../04-PracticalImplementation/samples/python/tests/test_protocol.py) menggunakan klien SDK
dan subproses sungguhan. Pengujian ini memverifikasi:

- Ketiga halaman memiliki batas, berurutan, lengkap, dan tidak tumpang tindih.
- Halaman terakhir tidak memiliki kursor lanjutan.
- Permintaan halaman pertama yang diulang selalu memberikan hasil yang sama.
- Kursor tidak valid dan kedaluwarsa gagal, alih-alih mengembalikan halaman yang tampak berhasil.
- Resource yang terdaftar dapat dibaca; resource yang tidak dikenal gagal.
- Tipe hasil dan kolom cache terkini tersedia.

Pengujian [paginasi](../../../../04-PracticalImplementation/samples/python/tests/test_pagination.py) memeriksa
kursor yang tidak disertakan dan kursor string kosong secara terpisah, seperti dijelaskan dalam
[Bedakan kursor kosong dari kursor yang tidak disertakan](#tell-an-empty-cursor-from-an-omitted-one).
Jalankan kedua berkas dari direktori ini:

```powershell
python -m pytest -q -p no:cacheprovider `
  ..\samples\python\tests\test_protocol.py ..\samples\python\tests\test_pagination.py
```

Dengan [penyiapan CLI Inspector](../README.md#inspector-cli-setup), jalankan:

```powershell
node $env:INSPECTOR_CLI python server.py `
  --method resources/list --protocol-era modern --connect-timeout 15000
node $env:INSPECTOR_CLI python server.py `
  --method resources/read --uri catalog://items/012 --protocol-era modern
```

Perintah list milik Inspector dapat mengikuti kursor secara otomatis dan menampilkan seluruh
dua belas entri. Gunakan pengujian SDK untuk memeriksa tiap halaman berisi empat entri.

## Lanjutkan pembelajaran

**Periksa:** Mengapa klien harus meneruskan `nextCursor` tanpa perubahan? Makna penanda halaman ditentukan oleh server; membuat atau mengubahnya dapat memilih
halaman yang salah atau menghasilkan kesalahan kursor tidak valid.
halaman yang salah atau menghasilkan kesalahan kursor tidak valid.

Anda telah menelusuri tiga halaman terbatas dan mempelajari bahwa kursor bukan
pemberian otorisasi. Kembali ke [implementasi praktis](../README.md), atau
lanjutkan ke [praktik terbaik](../../08-BestPractices/README.md) dan
[studi kasus](../../09-CaseStudy/README.md). Untuk konteks pengelolaan konteks yang lebih mendalam,
lihat pelajaran [rekayasa konteks](../../05-AdvancedTopics/mcp-contextengineering/README.md) opsional.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan layanan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Meskipun kami berupaya untuk mencapai akurasi, harap diketahui bahwa terjemahan otomatis mungkin mengandung kesalahan atau ketidakakuratan. Dokumen asli dalam bahasa aslinya harus dianggap sebagai sumber yang sah. Untuk informasi penting, disarankan menggunakan terjemahan profesional oleh manusia. Kami tidak bertanggung jawab atas kesalahpahaman atau penafsiran yang keliru yang timbul dari penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->