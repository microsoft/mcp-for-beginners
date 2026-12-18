# Pengujian dan debugging

Pelajaran ini menargetkan [spesifikasi MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Gunakan CPython **3.13.17**, **mcp 2.3.0**, dan Inspector opsional **2.18.0**.
Direktori [pengujian](../../../../11-MCPServerHandsOnLabs/solution/tests) adalah kode sumber yang dapat dieksekusi, bukan pseudocode.
Sediakan waktu 45–90 menit, belum termasuk persiapan. Selesaikan
[pengembangan tool](../06-Tools/README.md) dan
[penyiapan luring](../solution/README.md#run-without-external-services).
Pemeriksaan database dan provider langsung memerlukan layanan opsional di lab 04
dan 07; Anda tetap dapat menyelesaikan jalur luring tanpanya.

## Tujuan pembelajaran

- Implementasikan rangkaian pengujian unit dan integrasi.
- Pilih batas pengujian tool/database yang sesuai.
- Debug kegagalan protokol, aplikasi, database, dan provider.
- Validasi performa dengan beban yang realistis.
- Pantau hasil dengan telemetri yang dapat ditindaklanjuti.
- Otomatiskan pemeriksaan deterministik di CI.

## Jalankan rangkaian pengujian luring

Dari `solution`, setelah menginstal `requirements-test.txt`:

```powershell
.\.venv\Scripts\python.exe -m pytest -q
```

| File pengujian | Bukti | Tidak membuktikan |
| --- | --- | --- |
| `test_protocol.py` | Klien resmi yang sesungguhnya/perutean server, semua tool, urutan daftar deterministik, MRTR, validasi, penyimpanan yang ditolak, kesalahan dependensi | Eksekusi kebijakan database |
| `test_stdio.py` | Transport subproses JSON-RPC sesungguhnya, penemuan, `resultType`, kesalahan versi, kesalahan sumber daya yang hilang, MRTR, pencatatan stderr tanpa notifikasi log protokol | Otorisasi HTTP atau interoperabilitas host |
| `test_database.py` | Pengaturan lokal transaksi, pengikatan parameter, rollback/kontrak rilis | Penerapan RLS oleh PostgreSQL |
| `test_embeddings.py` | Klien HTTP sesungguhnya dengan transport yang diinjeksi, deployment/body/kontrak audiens, kesalahan provider | Permintaan Foundry langsung |
| `test_documents.py` | Pernyataan target saat ini, Python/sintaks SQL, bentuk JSON, kutipan sumber, tautan lokal | Perilaku saat runtime konfigurasi/cloud |
| `test_live_database.py` | RLS peran terbatas yang sesungguhnya dan penggunaan ulang pool saat dikonfigurasi | HA cloud atau skala produksi |

Mock pengujian mengimplementasikan antarmuka repositori/provider eksternal. Aplikasi
tidak memiliki mode mock atau flag bypass. Harness wire menjalankan
root komposisi khusus pengujian dengan pendaftaran tool dan SDK yang sama.

## Periksa perilaku beberapa kali bolak-balik

Pengujian MRTR manual memeriksa bagian perantara `InputRequiredResult`, memastikan
metode/bentuk skema, lalu mencoba lagi dengan `ElicitResult`. Pengujian ini juga mencoba respons penyimpanan
yang tidak diotorisasi serta hasil pembatalan/. Pengujian JSON-RPC
mengamati alur yang sama melalui pipe stdio sesungguhnya.

Klien pengujian menggunakan mode saat ini dan secara eksplisit mengirim `server/discover`,
memvalidasi dan menerima respons, serta memeriksa versi protokol yang dipilih.
Pengujian regresi menjalankan titik masuk klien contoh melalui perutean SDK sesungguhnya
dan mewajibkan permintaan penemuan meskipun cache penemuan sintetis milik mode tetap digunakan.
Pengujian ini tidak menginisialisasi sesi lama atau menyimpulkan dukungan protokol hanya dari
versi paket.
`input_required` adalah hasil perantara, bukan laporan akhir yang berhasil.

## Verifikasi PostgreSQL sesungguhnya secara terpisah

Siapkan dan isi database khusus seperti yang dijelaskan di
[lab 04](../04-Database/README.md). Atur `TEST_DATABASE_URL` ke login runtime terbatas,
lalu jalankan:

```powershell
.\.venv\Scripts\python.exe -m pytest -q tests\test_live_database.py
```

Pengujian ini tidak pernah membuat atau menghapus database. Pengujian ini tidak menganggap akun superuser atau
`BYPASSRLS` kredensial sebagai bukti yang valid. Pengujian ini menggunakan pool satu koneksi untuk
menguji penggunaan ulang konteks, memverifikasi total Seattle/dan Redmond yang diketahui, memeriksa penolakan tanpa konteks,
memaksa rollback, dan mencoba penulisan yang dilarang.

Tanpa DSN tersebut, pytest akan melewati pemeriksaan langsung. Rangkaian pengujian lainnya tidak
membuktikan bahwa PostgreSQL menerapkan RLS. Gunakan database sementara yang sudah diisi, bukan
kredensial produksi.

## Debug berdasarkan batas

Mulailah dengan `test_protocol.py` untuk perilaku bisnis, lalu `test_stdio.py` untuk
serialisasi/pembingkaian. Untuk kegagalan langsung, periksa konektivitas database dengan
login terbatas sebelum menjalankan host MCP. Verifikasi konfigurasi provider
secara terpisah menggunakan alat yang disetujui dan log yang sudah disanitasi.

Gunakan breakpoint di `operation`, transaksi repositori, dan adaptor provider
. Catat nama tool, hasil, dan durasi, bukan nilai input atau token akses.
Pastikan stderr terlihat oleh operator; jangan pernah menambahkan pemanggilan diagnostik `print` ke stdout server
stdio.

Server mencatat log melalui modul Python `logging` ke stderr. Pencatatan log protokol MCP tidak digunakan lagi pada 2026-07-28, sehingga contoh ini tidak memanggil
pembantu notifikasi log milik SDK. Pengujian wire memeriksa bahwa permintaan yang menyertakan
kunci metadata
tetap tidak menghasilkan `io.modelcontextprotocol/logLevel` apa pun, bahwa baris log operator muncul di stderr, dan
`notifications/message`bahwa stdout tetap berisi JSON-RPC murni. Pengujian ini tidak memanggil metode
level log persisten yang telah dihapus. Jalankan rangkaian pengujian dengan peringatan sebagai kesalahan untuk membuktikan bahwa aplikasi tidak menggunakan
pembantu SDK yang sudah tidak digunakan lagi:
Jalankan rangkaian pengujian dengan peringatan sebagai kesalahan untuk membuktikan bahwa aplikasi menggunakan

```powershell
.\.venv\Scripts\python.exe -m pytest -q -W error::DeprecationWarning -W error::mcp.MCPDeprecationWarning
```

## Rancang pengujian beban yang bermakna

Latensi adalah waktu yang diperlukan sebuah permintaan. Latensi p95 adalah nilai yang tidak dilampaui oleh
95% latensi permintaan yang diamati. Sebuah tugas integrasi berkelanjutan (CI)
secara otomatis menjalankan pemeriksaan pada perubahan.

Gunakan data sintetis dan identitas beban yang terpisah. Tingkatkan konkurensi secara bertahap,
dengan korpus relevansi kueri/tetap. Ukur latensi p50/p95/p99, tingkat waktu habis
dan tunggu pool, CPU database/I/O, pembatasan laju provider, dan
kebenaran lintas penyimpanan. Sertakan pembatalan, respons provider 429/dan 5xx, cache dingin, serta satu kueri lambat
saat penyimpanan lain sedang aktif.

Nyatakan ukuran set data, batas pool, konfigurasi indeks, perangkat keras/dan tingkat layanan,
campuran permintaan, serta durasi yang diamati. Perulangan tool tiruan singkat adalah
tolok ukur mikro perutean, bukan hasil throughput produksi atau isolasi tenant.

## Kontrak CI

CI harus menggunakan CPython 3.13.17, menginstal `solution/requirements-test.txt`, lalu menjalankan
`python -m pytest -q` dari `solution`. Gagalkan tugas jika kode keluar bukan nol.
Pemeriksaan default tidak memerlukan kredensial langsung. Batasi kredensial integrasi
untuk tugas terlindungi yang dijalankan secara opt-in; jangan paparkan kepada kode yang tidak tepercaya.

Build container, deployment cloud, dan interaksi UI adalah pemeriksaan terpisah,
bukan asumsi yang melekat pada pengujian unit yang berhasil.

## Uji

Masukkan penyimpanan yang salah ke dalam permintaan khusus pengujian dan respons provider yang cacat
ke transport mock. Pastikan masing-masing gagal pada batas yang diharapkan.
Kemudian hapus perubahan tersebut dan jalankan ulang. Catat bukti apa yang diperlukan
untuk memeriksa setiap dependensi eksternal di lingkungan nyata.

Uji pemahaman Anda: hasil lulus dari `test_database.py` menunjukkan kontrak transaksi
tiruan, bukan penerapan RLS yang sesungguhnya. Pengujian database langsung yang dikonfigurasi
diperlukan untuk memeriksa kebijakannya sendiri.

## Hal yang telah Anda pelajari

Pengujian hanya membuktikan properti pada batas yang dijalankannya.
[Sebelumnya: pencarian semantik](../07-Semantic-Search/README.md) |
[Berikutnya: integrasi VS Code](../09-VS-Code/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan layanan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Meskipun kami berupaya untuk mencapai akurasi, harap diketahui bahwa terjemahan otomatis mungkin mengandung kesalahan atau ketidakakuratan. Dokumen asli dalam bahasa aslinya harus dianggap sebagai sumber yang sah. Untuk informasi penting, disarankan menggunakan terjemahan profesional oleh manusia. Kami tidak bertanggung jawab atas kesalahpahaman atau penafsiran yang keliru yang timbul dari penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->