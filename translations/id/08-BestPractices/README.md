# Praktik terbaik pengembangan MCP

[![video pelajaran praktik terbaik pengembangan MCP](../../../translated_images/id/09.d0f6d86c9d72134c.webp)](https://youtu.be/W56H9W7x-ao)

Video ini bersifat pelengkap. Gunakan panduan berversi dan contoh yang dapat dijalankan
di bawah ini untuk protokol terkini.

## Ikhtisar

Bangun alat Model Context Protocol yang andal (MCP) dengan memeriksa tiga hal:
pesan antara klien dan server, perilaku aplikasi, serta
layanan eksternal yang dipanggilnya. Lulus satu pengujian unit saja tidak membuktikan bahwa
klien dan server dapat berkomunikasi atau bahwa deployment siap untuk produksi.

Pelajaran ini ditujukan untuk [spesifikasi MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Pelajaran ini mencakup server dan klien MCP Python lokal, serta latihan
keandalan SQLite opsional. Contoh-contohnya menggunakan data fiktif dan tidak memerlukan
akun cloud atau kunci API model.

**Tingkat:** Menengah. **Waktu:** 20–40 menit, tidak termasuk penyiapan dan unduhan.

## Sebelum memulai

Selesaikan [Implementasi praktis](../04-PracticalImplementation/README.md)
atau latihan server dan klien MCP pertama yang setara. Anda sebaiknya memahami
fungsi Python, objek JSON, alat baris perintah, dan istilah MCP
*klien*, *server*, dan *alat*. Anda tidak memerlukan pengalaman deployment produksi.

Mulailah dengan pencarian dokumen di bawah ini, lalu gunakan pengujiannya untuk mengaitkan setiap
praktik dengan hasil yang dapat diamati. Setelah pemeriksaan pengetahuan, pilih
pelajaran keandalan opsional atau lanjutkan ke studi kasus.

## Tujuan pembelajaran

Di akhir pelajaran ini, Anda akan mampu:

- Merancang alat yang berfokus dengan masukan terbatas dan keluaran terstruktur.
- Membedakan kesalahan protokol dari kegagalan eksekusi alat.
- Menggabungkan alat tanpa menyembunyikan kegagalan atau mengulangi penulisan yang hasilnya tidak pasti.
- Menguji perilaku aplikasi, komunikasi klien-server, dan pesan mentah
  secara terpisah.
- Merencanakan kontrol akses, pemantauan, caching, dan pengujian kinerja tanpa
  menganggap latihan sebagai deployment produksi.

## Prinsip inti MCP

MCP menggunakan JSON-RPC 2.0 (permintaan mengidentifikasi metode dan memiliki ID untuk mencocokkan
respons), bukan kumpulan rute REST standar seperti
`GET /tools` atau `POST /mcp/execute`. Untuk Streamable HTTP, kirim metode JSON-RPC
ke endpoint POST MCP server. Untuk stdio, pertukarkan pesan yang dipisahkan baris baru
dengan proses server melalui aliran masukan dan keluaran standarnya.

SDK (kit pengembangan perangkat lunak) menyediakan kode untuk mengimplementasikan klien atau
server. Skema menjelaskan bentuk dan batas masukan atau keluaran.
Otorisasi menentukan apakah pemanggil yang teridentifikasi boleh melakukan suatu tindakan.
Operasi disebut *idempoten* jika pengulangannya tidak mengulangi efeknya.

### Mulai dengan penemuan dan pemanggilan alat

Contoh lokal di bagian berikutnya dalam pelajaran ini mengikuti langkah-langkah berikut:

1. Klien menanyakan kepada server versi protokol dan kapabilitas yang
   ditawarkannya. Langkah ini disebut *penemuan* dan menggunakan `server/discover`.
2. Klien memeriksa apakah server menawarkan `2026-07-28` dan memanggil
   `search_documents`. Pengujian juga memeriksa alat yang tersedia.
3. Server mengembalikan hasil; klien memeriksa apakah ada kesalahan alat dan
   memvalidasi hasil sebelum menggunakannya.

Setiap permintaan menyertakan versi protokol, identitas klien, dan kapabilitas
klien dalam objek metadata bernama `_meta`. Metadata ini bukan bukti
identitas: operasi yang dilindungi tetap memerlukan autentikasi dan otorisasi.
Dalam revisi ini, permintaan tidak bergantung pada jabat tangan MCP atau sesi protokol.

Untuk Streamable HTTP, kirim header `MCP-Protocol-Version` dan `Mcp-Method` .
Sertakan juga `Mcp-Name` untuk `tools/call`, `resources/read`, serta `prompts/get`.
Nilai setiap header harus cocok dengan kolom terkait dalam isi permintaan.
Latihan lokal menggunakan stdio, jadi header HTTP ini tidak diuji.

### Fitur yang perlu diperiksa saat dibutuhkan

Contoh ini menggunakan sebagian kecil fitur MCP. Saat aplikasi Anda menambahkan fitur
lain, ujilah secara terpisah:

| Jika aplikasi Anda memerlukan... | Periksa perilaku ini |
| --- | --- |
| Hasil atau respons yang dapat digunakan kembali | `resultType` adalah `"complete"` atau `"input_required"`, atau `"task"` jika ekstensi Tasks telah dinegosiasikan. Tolak nilai yang tidak dikenali. Penemuan, daftar, dan pembacaan sumber daya menyertakan petunjuk cache: `ttlMs` menjelaskan berapa lama respons dapat digunakan kembali, sedangkan `cacheScope` menjelaskan di mana respons dapat digunakan kembali. |
| Notifikasi perubahan | Aktifkan dengan `subscriptions/listen`. Notifikasi perubahan terpisah dari pembaruan progres untuk permintaan individual. |
| Lebih dari satu pertukaran untuk menyelesaikan permintaan | Permintaan multi-perjalanan pulang-pergi (MRTR) dilanjutkan dengan `requestState` yang sama dan ID JSON-RPC baru. Sebelum memercayai status tersebut, server memverifikasi integritas, pemanggil, permintaan asal, dan masa berlakunya. |
| Pekerjaan yang berjalan lama | Gunakan ekstensi Tasks opsional, bukan Tasks API eksperimental dari `2025-11-25`. ID Task tidak mencegah penulisan duplikat. |

Gunakan SDK yang mengimplementasikan revisi yang dipilih, lalu uji pesan yang dikirim
melalui transport sebenarnya. Impor yang berhasil atau pengaturan versi saja
tidak membuktikan kompatibilitas. Dukungan untuk klien yang lebih lama merupakan pilihan
terpisah yang memerlukan pengujiannya sendiri. Detailnya tersedia dalam [aturan pembuatan versi][versioning],
[pengikatan transport][http], dan [catatan perubahan][changelog] .

## Praktik terbaik resmi MCP

### Kontrol pengguna dan otorisasi

Spesifikasi [tools][tools] menyarankan adanya manusia dalam proses, aktivitas alat yang
terlihat, dan permintaan konfirmasi, terutama untuk operasi sensitif. Spesifikasi ini
memang **tidak** mewajibkan antarmuka pengguna tertentu atau dialog konfirmasi baru
sebelum setiap pemanggilan alat. Pilih kebijakan persetujuan aplikasi yang
mencerminkan risiko operasi; jangan pernah menjadikan persetujuan sebagai pengganti otorisasi
server.

Validasi identitas dan izin pada setiap permintaan yang dilindungi. Ambil
prinsipal dari konteks transport atau server tepercaya, bukan dari
`caller_id`peran atau tenant yang diberikan model. ID dokumen atau pengenal alur kerja yang dikembalikan menunjukkan
status; itu tidak memberikan akses ke status tersebut.

Untuk deployment HTTP jarak jauh, ikuti [spesifikasi otorisasi][auth]
dan persyaratan transport, termasuk validasi Origin, autentikasi yang sesuai,
batas laju, dan ukuran permintaan yang dibatasi. Batasi kredensial
pada penerbit dan audiens yang dituju. Jangan teruskan token hulu sebagai
kredensial serbaguna.

### Batas masukan, keluaran, dan fitur

Jelaskan masukan dengan JSON Schema dan terapkan batasan yang sama saat eksekusi.
Gunakan operasi terbatas seperti `search_documents(category, limit)` alih-alih
alat eksekusi SQL serbaguna. Ikat nilai basis data dengan placeholder;
jangan menyusun SQL dengan menggabungkan argumen atau mengandalkan penyaringan kata kunci.

Kembalikan hanya kolom yang diperlukan pemanggil. Jika alat menyatakan `outputSchema`,
maka `structuredContent` harus sesuai. Perlakukan deskripsi alat, anotasi,
teks sumber daya, dan konten hilir sebagai data, bukan instruksi atau otoritas.

Jangan menambahkan dependensi baru pada Roots, Sampling, Logging, atau Dynamic Client Registration yang sudah tidak digunakan lagi.
Registry fitur [yang tidak digunakan lagi][deprecated] menjelaskan
jalur migrasi dan jangka waktu kompatibilitasnya.

## Contoh implementasi praktis

### Jalankan pencarian dokumen

Persyaratan: **Python 3.13**, termasuk `sqlite3`, dan akses internet untuk
memasang dependensi yang versinya dipatok. Dari direktori root repositori, buat lingkungan virtual
dan aktifkan:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

Di macOS atau Linux, gunakan `python3 -m venv .venv` dan
`source .venv/bin/activate` sebagai gantinya. Lalu jalankan perintah berikut dari direktori
root repositori. Variabel lingkungan ini membuat aliran standar Python tidak menggunakan buffer untuk
klien dan subproses servernya:

```powershell
$env:PYTHONUNBUFFERED = "1"
python -m pip install -r 08-BestPractices\samples\python\requirements.txt
python 08-BestPractices\samples\python\client.py
python -m unittest discover -s 08-BestPractices\samples\python -p "test_*.py" -v
```

Di macOS atau Linux, atur `export PYTHONUNBUFFERED=1` sebagai gantinya dan gunakan garis miring
pada jalurnya.

Klien memulai dan menghentikan server stdio-nya sendiri. JSON pada keluaran standar berisi dua panduan dan satu
referensi:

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

Perintah pengujian berakhir dengan `Ran 7 tests` dan `OK`. Untuk memeriksa satu batas,
buka `test_practices.py` dan cari
`test_workflow_does_not_report_partial_success`: pencarian wajib yang gagal harus
menggagalkan alur kerja, bukan mengembalikan daftar bacaan yang tidak lengkap.

Jika `python` tidak ditemukan, pasang Python 3.13 dan buka kembali terminal. Jika
`No module named 'mcp'` muncul, aktifkan lingkungan virtual yang sama dengan yang digunakan
untuk instalasi, lalu jalankan kembali perintah `pip install` . Jika `server/discover`
kehabisan waktu, pastikan bahwa `PYTHONUNBUFFERED` telah diatur di terminal yang menjalankan
klien. Pada Windows, waktu habis masih dapat terjadi dengan pengaturan ini. Jika waktu habis
terus terjadi, jalankan kembali perintah dan periksa kesalahannya. Anda dapat melanjutkan dengan
[materi pendamping keandalan](./reliability-sidecars/README.md)
sambil menyelidikinya. Jika pengujian gagal, pastikan pengujian dijalankan dari direktori root repositori
dengan dependensi yang versinya dipatok; jangan anggap hasil parsial sebagai keberhasilan.

Buka sumber lengkap alih-alih menyusun ulang SDK dari fragmen:

- [Operasi server dan basis data](../../../08-BestPractices/samples/python/server.py)
- [Klien SDK dan alur kerja terbatas](../../../08-BestPractices/samples/python/client.py)
- [Pengujian aplikasi, SDK, dan protokol](../../../08-BestPractices/samples/python/test_practices.py)
- [Dependensi yang versinya dipatok](../../../08-BestPractices/samples/python/requirements.txt)

> [!IMPORTANT]
> Ini adalah latihan stdio lokal dengan identitas demonstrasi tetap dan
> basis data sementara. Ini bukan layanan jarak jauh, terautentikasi, dan multi-pengguna.
> Filter pemilik menunjukkan bagaimana identitas tepercaya membatasi kueri; filter ini
> tidak mengimplementasikan autentikasi atau pembatas laju produksi.

### Fokuskan alat

`search_documents` menerima kategori dan batas. Anotasi tipe Python
serta batasan Pydantic menghasilkan skema masukan SDK: kategori adalah
enumerasi dan batas merupakan bilangan bulat ketat dari 1 hingga 20. Model tidak dapat memilih
jalur basis data atau pemanggil melalui argumen yang dinyatakan alat.

Handler mendelegasikan ke `query_documents`, yang secara terpisah memeriksa masukan
aplikasinya. Dengan demikian, pemanggilan langsung dapat diuji tanpa menjalankan server
MCP. Handler membuka basis data yang dikonfigurasi dalam mode hanya-baca dan memilih
kolom eksplisit, dengan urutan deterministik dan batas yang terikat:

```python
rows = connection.execute(
    "SELECT id, title FROM documents "
    "WHERE owner_id = ? AND category = ? ORDER BY id LIMIT ?",
    (caller_id, category, limit),
).fetchall()
```

Ini adalah kutipan dari `query_documents`, bukan program mandiri.
Lihat panduan [pengikatan parameter SQLite][sqlite] untuk API yang mendasarinya.
Dalam layanan yang di-deploy, dapatkan `caller_id` dari konteks permintaan terverifikasi dan
gunakan akun basis data dengan izin minimum yang diperlukan.

### Tegaskan kontrak hasil dan kesalahan

`SearchResult` mendefinisikan `matches` dan `returned_count`. SDK menghasilkan
skema keluarannya dan mengeluarkan konten terstruktur serta blok konten teks
JSON. `returned_count` adalah panjang halaman terbatas ini, bukan perkiraan jumlah
semua kecocokan.

Hasil kosong adalah kueri berhasil tanpa rekaman yang cocok. Kegagalan basis data
bukan hasil kosong: handler mencatat pengecualian pada `stderr`
dan memunculkan `ToolError` SDK dengan pesan yang terkendali dan dapat ditindaklanjuti. Handler
tidak mengembalikan jalur basis data atau teks pengecualian kepada klien.

Kontrak kesalahan [alat][tools] membedakan kesalahan protokol (permintaan
tidak dapat diproses sebagai pesan MCP) dari kesalahan alat (operasi yang diminta
gagal):

| Kegagalan | Penanganan yang diharapkan |
| --- | --- |
| JSON-RPC tidak valid atau metode tidak dikenal | Kesalahan protokol; periksa kodenya. |
| Versi protokol tidak didukung | Pilih versi yang didukung bersama atau hentikan. |
| Validasi alat atau kegagalan eksekusi | Hasil alat dengan `isError: true`. |
| Sumber daya tidak dikenal | Params Tidak Valid (`-32602`), bukan `-32002`. |
| terputus setelah mengirim penulisan | Hasil tidak diketahui; rekonsiliasi terlebih dahulu. |

Versi yang tidak didukung menghasilkan `UnsupportedProtocolVersionError` (`-32022`).
Jangan pernah menganggap hasil alat yang berisi kesalahan sebagai keluaran bisnis yang berhasil.

Klien memeriksa `is_error` dan memvalidasi `structured_content` terhadap
`SearchResult` sebelum menggunakannya. Jangan menyimpulkan keberhasilan alat hanya dari HTTP 200.

## Praktik terbaik pengujian

### Pengujian aplikasi

Pengujian contoh `QueryTests` memverifikasi hasil yang dibatasi pemilik, urutan deterministik,
batas, halaman kosong yang valid, masukan tidak valid, nilai bertanda kutip, dan perilaku
basis data yang hilang. Fixture sementara mengisolasi pengujian dan dihapus setelah setiap proses.
Pengujian ini tidak memerlukan akun cloud atau LLM.

Ganti layanan eksternal dengan tiruan pengujian hanya jika Anda perlu mengisolasinya.
Misalnya, klien MCP tiruan dapat menguji penanganan kesalahan alur kerja, tetapi
tidak dapat membuktikan bahwa pesan nyata, penemuan, skema, atau transport berfungsi.

### Pengujian SDK dan protokol

`ProtocolTests` memulai proses server sebenarnya dan menggunakan klien MCP
yang terpasang. Pengujian mengirim `server/discover`, memeriksa revisi yang ditawarkan, dan menggunakan
respons sebelum mencantumkan dan memanggil alat. Ini penting karena SDK yang diuji
dapat mengisi cache penemuannya dari `Client(..., mode="2026-07-28")` tanpa
meminta informasi dari server. Pengaturan versi saja bukan bukti dukungan server.

Pengujian SDK memeriksa skema alat, hasil terstruktur dan teks JSON, serta
pemanggilan tidak valid. Pengujian stdio mentah yang terpisah memeriksa pesan itu sendiri,
termasuk metadata permintaan, `resultType`, petunjuk cache, identitas server, dan
kesalahan versi yang tidak didukung. Hal ini dapat mengungkap perbedaan yang disembunyikan SDK.

Pengujian subprocess menjalankan perintah klien yang didokumentasikan dan mengurai keluarannya.
Pengujian kegagalan alur kerja memeriksa bahwa pencarian wajib yang gagal tidak berubah menjadi
daftar bacaan parsial yang dianggap berhasil.

Ini adalah pengujian regresi terfokus, **bukan rangkaian pengujian kesesuaian MCP yang lengkap**.
Pengujian ini tidak mencakup header HTTP, pemeriksaan Origin, OAuth, langganan, MRTR,
Tasks, atau beban produksi. Tambahkan pengujian untuk fitur dan deployment yang Anda gunakan
sebelum menyatakan dukungan.

### Otomatisasi pengujian

Jalankan `unittest` perintah yang didokumentasikan di CI dengan dependensi yang telah dipatok
terpasang. Biarkan kode keluar bukan nol menggagalkan tugas, dan simpan versi runtime,
versi dependensi, perintah, serta keluaran sebagai bukti.

Pisahkan tiga jenis bukti:

1. Pengujian aplikasi membuktikan perilaku bisnis dan penanganan kegagalan.
2. Pengujian protokol membuktikan perilaku transport dan fitur yang diuji.
3. Pengujian deployment membuktikan perilaku dengan proksi, penyedia identitas,
   basis data, batas sumber daya, dan konfigurasi observabilitas Anda.

Pengujian ujung-ke-ujung yang digerakkan model menambah bukti tentang pemilihan alat,
pengalaman persetujuan, dan penyajian hasil. Pengujian ini tidak menggantikan
pengujian protokol yang dapat diulang.
Gunakan data uji fiktif dan identitas pengujian dengan hak akses minimal, bukan
token bearer yang ditanam langsung dalam kode.

## Pola desain alur kerja MCP

### Rantai dan komposisi

Gunakan [klien `reading_list`](../../../08-BestPractices/samples/python/client.py) sebagai contoh komposisi sederhana. Contoh ini melakukan dua pencarian independen, memvalidasi kedua
hasil, lalu menyusun satu keluaran yang dikelompokkan berdasarkan kategori. Alur kerja memiliki
batas waktu 10 detik dan membuat tepat dua tugas anak.
10 detik dan membuat tepat dua tugas anak.

Misalnya, mengulangi pembuatan tiket yang idempoten seharusnya tidak membuat tiket kedua.
Pencarian hanya-baca lebih sederhana, tetapi tetap memerlukan batas waktu dan penanganan
kesalahan.

Untuk rantai pemrosesan dokumen, buat setiap transisi menjadi eksplisit:

| Tahap | Kontrak yang harus divalidasi sebelum tahap berikutnya |
| --- | --- |
| Ambil | ID dokumen yang diizinkan, jumlah byte yang dibatasi, dan jenis media yang didukung. |
| Ekstrak | Teks beserta status ekstraksi; jangan membuat ringkasan jika ekstraksi gagal. |
| Klasifikasikan | Nilai dari kumpulan kategori yang terdokumentasi, beserta asal-usulnya. |
| Ringkas | Ringkasan yang ditautkan ke ID sumber dan versi konten. |

Teruskan hanya kolom yang diperlukan, bukan seluruh hasil alat sebelumnya. Simpan
status lintas-panggilan dengan handle eksplisit bila perlu, dan otorisasi setiap penggunaan
handle tersebut. Jangan mengandalkan koneksi untuk mengingat panggilan sebelumnya.

### Dispečer dan pemrosesan paralel

Jika dispečer memilih di antara ekstraktor, gunakan pemetaan format-ke-penangan yang diizinkan
secara eksplisit. Tolak format yang tidak didukung alih-alih mengimpor kode secara dinamis atau
membuat nama alat dari masukan sembarang. Periksa kembali izin di
tujuan; perutean tidak mendelegasikan kewenangan.

Paralelkan hanya pekerjaan yang independen. Contoh `TaskGroup` membatalkan pekerjaan
cabang lain saat cabang wajib gagal dan tidak melaporkan keberhasilan sampai kedua
cabang selesai. Untuk fan-out yang ukurannya bergantung pada masukan, gunakan antrean dan jumlah pekerja
yang dibatasi, alih-alih membuat satu tugas per dokumen. Tentukan apakah hasil parsial
diizinkan dan nyatakan secara eksplisit.

### Pemulihan kesalahan dan percobaan ulang yang aman

Coba ulang dependensi hanya-baca hanya untuk kegagalan sementara yang terdokumentasi, dengan
jumlah percobaan terbatas, batas waktu keseluruhan, jeda bertahap, jitter, dan panduan yang berlaku.
`Retry-After` Jangan mencoba ulang kegagalan validasi atau izin.
Cantumkan sumber dan kesegaran data pada alternatif yang disetujui, alih-alih diam-diam
mengganti dengan data yang memiliki semantik berbeda.

Untuk operasi tulis, batas waktu habis atau pembatalan bukan bukti bahwa tindakan tidak
dilakukan. Gunakan kunci operasi stabil yang sama, ikat ke pemanggil, versi alat,
dan masukan yang menentukan efek, lalu rekonsiliasikan status otoritatif sebelum percobaan
lain. Kelanjutan MRTR juga tidak menjadikan efek samping idempoten.
Lindungi integritas kelanjutan dan terapkan penggunaan satu kali di sisi server atau
deduplikasi bila diperlukan oleh aplikasi.

## Materi pendamping tentang desain alat

[Rancang alat yang dapat dipilih model dan dipercaya klien](./tool-design/README.md)
membahas lebih mendalam hasil terstruktur, batasan JSON Schema 2020-12, pelanggaran skema keluaran,
aturan nama alat, urutan yang stabil, `tools/list` serta pematokan
definisi yang telah ditinjau agar deskripsi yang berubah ditolak sebelum digunakan. Pengujiannya berjalan
secara offline dengan klien dalam proses:

```powershell
Push-Location 08-BestPractices\tool-design\solution\python
python -m unittest test_tool_design -v
Pop-Location
```

## Materi pendamping tentang keandalan

[Percobaan ulang yang aman untuk alat MCP: pola sidecar keandalan][sidecar] mencakup
enam pengujian injeksi kegagalan deterministik yang meliputi respons hilang, pemulihan
setelah mulai ulang, masukan yang berubah, klaim yang tidak pasti, dan penerimaan bersamaan.

Dari direktori akar repositori, jalankan:

```powershell
Push-Location 08-BestPractices\reliability-sidecars\python
python -m unittest discover -p "test_*.py" -v
Pop-Location
```

Helper ini hanya menggunakan Python dan SQLite. Helper tersebut adalah **kode aplikasi biasa,
bukan endpoint wire MCP**. Pengujian yang lulus membuktikan algoritme pemulihan,
bukan kesesuaian protokol. Definisi alat yang diusulkan dalam materi pendamping
mengilustrasikan kontrak adaptor; helper ini tidak mendaftarkan atau memvalidasinya.

Checkpoint operasi adalah bukti tentang apa yang dicatat aplikasi Anda.
Pembacaan ulang otoritatif dari tujuan membuktikan efek eksternal.
Jika bukti tersebut tidak ada atau bertentangan, berhentilah alih-alih menebak bahwa
percobaan ulang aman.

## Optimasi kinerja

### Caching dan batas sumber daya

Lakukan pengukuran sebelum melakukan caching. Contoh dokumen mengembalikan paling banyak 20 rekaman kecil,
tidak menyimpan cache hasil, dan menggunakan batas waktu tunggu kunci SQLite. Batas waktu
tersebut **bukan** batas waktu eksekusi kueri umum. Batas waktu alur kerja klien
membatasi waktu tunggunya; pembatalan tidak menjamin bahwa pekerjaan basis data yang memblokir
langsung berhenti.

Untuk cache hasil produksi, sertakan cakupan otorisasi, argumen yang dinormalisasi,
versi skema, dan versi data yang relevan dalam kunci cache.
Otorisasi ulang akses cache, batasi masa penyimpanan, dan batalkan validasi setelah perubahan.
Jangan pernah menggunakan ulang hasil cache milik satu tenant untuk tenant lain.

Petunjuk cache protokol adalah kontrak yang berbeda. Patuhi `ttlMs` dan
`cacheScope` untuk penemuan, daftar, dan sumber daya; hal-hal tersebut tidak otomatis
membuat hasil alat sembarang dapat di-cache. Kembalikan daftar alat dalam urutan deterministik.

Batasi konkurensi, panjang antrean, ukuran payload, pool koneksi, dan batas waktu
sistem hilir. Gunakan pembatas laju atomik pada batas deployment yang sesuai;
penghitung lokal proses bukan kuota bersama untuk beberapa replika.

### Observabilitas dan pengujian beban

Pertahankan stdio `stdout` khusus untuk pesan MCP. Kirim diagnostik ke `stderr`
dan gunakan OpenTelemetry untuk pelacakan terstruktur. Jangan mencatat token, isi dokumen,
atau pengenal pengguna mentah. Gunakan label dengan kardinalitas terbatas seperti nama alat
dan hasil, bukan ID permintaan sebagai label metrik.

Catat distribusi latensi (misalnya p50, p95, dan p99), throughput, tingkat kesalahan,
waktu antre, memori, CPU, dan kejenuhan sistem hilir. Bedakan kesalahan aplikasi
dari kegagalan transport. Tetapkan ambang penerimaan berdasarkan
beban kerja dan sasaran layanan yang dinyatakan, bukan rata-rata tanpa penjelasan.

Uji beban transport sebenarnya dengan permintaan MCP yang valid dan data uji yang realistis.
Sertakan pemanasan, peningkatan beban, beban stabil, dan periode pemulihan. Pastikan
hasil tetap benar saat terjadi konkurensi, pembatasan laju, dan kegagalan yang disuntikkan.
Pengujian HTTP umum terhadap `/execute` rute kustom tidak membuktikan interoperabilitas MCP
atau kapasitas.

## Implementasi SDK dengan tautan ke kode sumber

Gunakan proyek lengkap di [Modul 04](../04-PracticalImplementation/README.md)
saat membandingkan pendaftaran SDK dan penyiapan transport lintas bahasa:

- [server Python](../../../04-PracticalImplementation/samples/python/server.py)
  dan [klien](../../../04-PracticalImplementation/samples/python/client.py).
- [server TypeScript](../../../04-PracticalImplementation/samples/typescript/src/index.ts).
- [server JavaScript](../../../04-PracticalImplementation/samples/javascript/index.js).
- [aplikasi C# alat](../../../04-PracticalImplementation/samples/csharp/src/Calculator/Tools/CalculatorTool.cs)
  dan [host](../../../04-PracticalImplementation/samples/csharp/src/Calculator/Program.cs).
- [aplikasi Java](../04-PracticalImplementation/samples/java/containerapp/README.md).

Proyek-proyek tersebut memiliki dependensi dan persyaratan validasi masing-masing.
Pengujian Modul 08 tidak membangun atau menyertifikasi proyek-proyek tersebut. Periksa README
setiap proyek untuk revisi sasaran dan penyiapannya sebelum menjalankannya.

Contoh Python lokal menggunakan `MCPServer`, `@server.tool()`,
`Client`yang sama, dan `StdioServerParameters` API seperti proyek Python. Contoh ini tidak
memperkenalkan antarmuka pengganti, `ITool` kelas respons alat rekaan, atau
endpoint REST kustom seolah-olah merupakan API SDK MCP.

## Latihan

Pertama, gunakan pengujian yang ada untuk menjawab pertanyaan berikut:

1. Apa yang terjadi jika salah satu pencarian wajib gagal?
2. Mengapa pengujian lokal yang berhasil tidak membuktikan bahwa pengguna jarak jauh memiliki otorisasi?
3. Jika respons pembuatan tiket hilang, apakah aman untuk membuat tiket itu lagi?

Periksa jawaban Anda: alur kerja gagal; contoh menggunakan identitas demonstrasi tetap
alih-alih autentikasi jarak jauh; dan hasil operasi tulis tidak diketahui,
jadi lakukan rekonsiliasi sebelum mencoba lagi.

Untuk pengembangan opsional, perluas alur kerja dokumen agar menerima TXT, PDF,
dan DOCX melalui referensi dokumen yang eksplisit dan
diotorisasi. Implementasikan satu format terlebih dahulu, lalu tambahkan:

1. Skema dengan masukan terbatas, keluaran terdokumentasi, dan kesalahan untuk format yang tidak didukung.
2. Pengujian unit untuk ekstraksi dan klasifikasi dengan data uji fiktif.
3. Pengujian integrasi SDK yang memeriksa penemuan aktual dan hasil terstruktur.
4. Pengujian kegagalan yang mencegah peringkasan setelah ekstraksi gagal.
5. Pemrosesan batch paralel yang dibatasi, dengan kebijakan eksplisit untuk kegagalan parsial.
6. Desain idempotensi dan rekonsiliasi terpisah sebelum menambahkan operasi tulis apa pun.

Catat perintah yang tepat dan hasil yang diamati. Bedakan hal yang telah Anda uji dari
hal yang belum diuji. Data uji lokal tidak membuktikan autentikasi produksi,
kinerja, atau deployment cloud.

## Ringkasan

Alat yang terfokus dan terbatas serta kesalahan yang eksplisit membuat alur kerja lebih mudah diuji.
Uji perilaku aplikasi, pesan MCP yang sebenarnya, dan kontrol deployment
secara terpisah. Untuk operasi tulis yang hasilnya tidak pasti, periksa tujuan sebelum mencoba lagi.

## Referensi tambahan

- [Spesifikasi `2026-07-28` MCP][spec]
- [Pembuatan versi dan kompatibilitas][versioning]
- [Alat, skema, hasil, dan kesalahan][tools]
- [HTTP yang dapat dialirkan][http]
- [Permintaan multi-putaran][mrtr]
- [Ekstensi Tasks](https://modelcontextprotocol.io/extensions/tasks/overview)
- [Fitur yang tidak digunakan lagi][deprecated]
- [SDK Python](https://github.com/modelcontextprotocol/python-sdk)
- [Komunitas pengembang Microsoft Foundry](https://aka.ms/foundrydevs)

## Selanjutnya

Sebelumnya: [Implementasi praktis](../04-PracticalImplementation/README.md).
Opsional: [Percobaan ulang yang aman dan sidecar keandalan][sidecar] membahas kasus
operasi tulis yang hasilnya tidak pasti secara lebih mendalam dan kembali ke pelajaran ini.
Berikutnya: [Studi kasus](../09-CaseStudy/README.md).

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
Dokumen ini telah diterjemahkan menggunakan layanan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Meskipun kami berupaya untuk mencapai akurasi, harap diketahui bahwa terjemahan otomatis mungkin mengandung kesalahan atau ketidakakuratan. Dokumen asli dalam bahasa aslinya harus dianggap sebagai sumber yang sah. Untuk informasi penting, disarankan menggunakan terjemahan profesional oleh manusia. Kami tidak bertanggung jawab atas kesalahpahaman atau penafsiran yang keliru yang timbul dari penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->