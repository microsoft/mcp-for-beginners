# Implementasi server MCP

Pelajaran ini menargetkan [Spesifikasi MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Gunakan CPython **3.13.17**, **mcp 2.3.0**, dan Inspector opsional **2.18.0**.
Sumber [bersama](../../../../11-MCPServerHandsOnLabs/solution/server.py) menggunakan SDK resmi dengan
tingkat tinggi `MCPServer` kelas
Luangkan waktu 45–90 menit, di luar penyiapan. Selesaikan [lab 04](../04-Database/README.md)
dan konfigurasikan login database terbatas untuk menjalankan klien nyata. Pengujian protokol
offline hanya memerlukan [penyiapan lokal](../solution/README.md#run-without-external-services).

## Tujuan pembelajaran

- Bangun server MCP yang tertata dengan SDK resmi terkini.
- Integrasikan pengumpulan koneksi dan penanganan kesalahan yang eksplisit.
- Buat alat introspeksi skema dan eksekusi kueri.
- Batasi konteks RLS ke satu operasi.
- Tambahkan pemeriksaan kesehatan dan observabilitas.
- Uji secara lokal dan hubungkan host VS Code yang kompatibel.

## Pahami struktur komposisinya

Factory [server](../../../../11-MCPServerHandsOnLabs/solution/server.py) menerima `Repository`, sebuah
`Embedder`, dan sebuah `Principal`. Fungsi ini mendaftarkan lima alat dalam urutan yang konsisten.
kode produksi `main` membangun dependensi tersebut dalam lifespan SDK;
pengujian menyuntikkan batas eksternal tetapi tetap menggunakan router SDK yang sebenarnya.

Dua impor utama, disalin dari sumber yang telah diuji, adalah:

```python
from mcp import types
from mcp.server.mcpserver import Context, MCPServer
```

`Context` bersifat spesifik untuk permintaan. Ini menyediakan metadata protokol saat ini dan respons masukan MRTR
pilihan penyimpanan pengguna/panggilan
2026-07-28; catat melalui
modul `logging` sebagai gantinya.

`dependencies` di [retail.py](../../../../11-MCPServerHandsOnLabs/solution/retail.py) membuka dan menutup
peran runtime. Ikuti
`BYPASSRLS` peran [lab 04](../04-Database/README.md) untuk memastikan
peran tersebut juga bukan pemilik dan hanya memiliki hibah yang dimaksud.

## Temukan sebelum memanggil alat

Jalankan [client.py](../../../../11-MCPServerHandsOnLabs/solution/client.py), bukan urutan inisialisasi lama.
Ini menggunakan `Client(..., mode="2026-07-28")` dan secara eksplisit mengirimkan
`client.session.send_discover("2026-07-28")` sebelum `client.call_tool`.
Ini memvalidasi respons dengan `types.DiscoverResult.model_validate`, menggunakan
hasil itu, dan memeriksa `client.session.protocol_version` adalah `2026-07-28`.
Dalam SDK 2.3.0, mode fixed memuat penemuan sintetis terlebih dahulu: memanggil
`client.session.discover()` saja dapat mengembalikan cache tersebut tanpa menghubungi
server. Mengirim permintaan secara eksplisit memastikan dukungan server yang sebenarnya.

SDK membuat metadata khusus per permintaan dan menserialisasi field Python
snake_case menjadi nama protokol. Respons wire yang berhasil berisi
`resultType: "complete"`; respons MRTR berisi `resultType: "input_required"`.
Versi yang tidak didukung gagal dengan `-32022`, seperti yang diamati oleh pengujian wire.

Jangan tambahkan opsi inisialisasi/sesi koneksi. Argumen store dan tanggal
menjadi bagian dari setiap permintaan. Aplikasi sengaja menggunakan stdio untuk latihan lokal;
HTTP Streamable jarak jauh memerlukan batas
[otorisasi](../02-Security/README.md#design-a-remote-http-authorization-boundary).

## Jalankan aplikasi

Selesaikan [penyiapan](../solution/README.md) dan siapkan database terlebih dahulu.
Dari `solution`, dengan nilai lingkungan tepercaya yang disediakan:

```powershell
.\.venv\Scripts\python.exe client.py
```

Ini meluncurkan server sebagai proses anak, menemukannya, lalu meminta laporan
Seattle untuk `[2026-01-01, 2027-01-01)`. Dengan data seed sintetis,
laporan tersebut memuat Rain jacket, dua unit, pendapatan `"160.00"`. Kesalahan menyebabkan
klien gagal, alih-alih mencetak hasil kosong yang tampak "berhasil".

Agar host lain dapat meluncurkan proses tersebut, konfigurasikan host untuk menjalankannya `server.py`
dengan lingkungan virtual yang sama. Jangan mencetak banner atau data diagnostik secara manual
ke stdout; transport stdio mengelola stdout. Logging menggunakan stderr.

## Periksa kesehatan dan kegagalan

`health(store_id)` mengotorisasi store dan memeriksa database menggunakan jalur dengan cakupan transaksi yang sama dengan
alat data. Ini bukan endpoint administrasi publik tanpa autentikasi
. `schema(store_id)` mengembalikan metadata tabel/kolom
yang terlihat oleh peran terbatas, bukan isi catatan pelanggan.

Jalankan pengujian protokol offline sebelum menghubungkan layanan eksternal:

```powershell
.\.venv\Scripts\python.exe -m pytest -q tests\test_protocol.py tests\test_stdio.py
```

Pengujian menjalankan setiap alat melalui perutean SDK resmi dan memeriksa protokol
stdio mentah secara terpisah. Pengujian ini tidak memastikan kesiapan database langsung.

## Berlatih

Telusuri `sales_summary` dekorator, skema, validasi argumen, pemeriksaan principal
pemanggilan repository, dan hasil serialisasi. Dari `solution`, jalankan
pengujian permintaan tidak valid yang sudah ada:

```powershell
.\.venv\Scripts\python.exe -m pytest -q tests\test_protocol.py -k invalid_or_unauthorized
```

Periksa kasus rentang tanggalnya dan pastikan pengujian memverifikasi bahwa tidak ada pemanggilan dependensi.
Bandingkan kesalahan alat dengan kesalahan protokol untuk revisi yang tidak didukung.

Uji pemahaman Anda: rentang tanggal yang tidak valid adalah kesalahan alat; versi protokol yang tidak didukung
ditolak pada batas protokol dengan `-32022`.

## Hal yang Anda pelajari

SDK menyediakan mekanisme protokol; kode aplikasi menyediakan operasi terbatas
dan otorisasi. [Sebelumnya: desain database](../04-Database/README.md) |
[Berikutnya: pengembangan alat](../06-Tools/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan layanan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Meskipun kami berupaya untuk mencapai akurasi, harap diketahui bahwa terjemahan otomatis mungkin mengandung kesalahan atau ketidakakuratan. Dokumen asli dalam bahasa aslinya harus dianggap sebagai sumber yang sah. Untuk informasi penting, disarankan menggunakan terjemahan profesional oleh manusia. Kami tidak bertanggung jawab atas kesalahpahaman atau penafsiran yang keliru yang timbul dari penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->