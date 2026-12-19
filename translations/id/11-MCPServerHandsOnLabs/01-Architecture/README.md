# Konsep inti arsitektur

Pelajaran ini menargetkan [spesifikasi MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Gunakan CPython **3.13.17**, **mcp 2.3.0**, dan Inspector opsional **2.18.0**.
Ini adalah pelajaran arsitektur untuk [aplikasi bersama](../solution/README.md),
bukan server mandiri kedua.
Luangkan 45–90 menit, tidak termasuk penyiapan dan unduhan. Baca
[pendahuluan](../00-Introduction/README.md) terlebih dahulu; latihan luring
juga memerlukan [penyiapan solusi](../solution/README.md#run-without-external-services).

## Tujuan pembelajaran

- Analisis lapisan protokol, bisnis, data, dan infrastruktur.
- Jelaskan tanggung jawab setiap komponen.
- Rancang skema relasional multi-tenant.
- Terapkan pengelolaan pooling dan masa hidup sumber daya.
- Terapkan pola penanganan kesalahan dan pencatatan log.
- Evaluasi kompromi arsitektur.

## Ikuti grafik dependensi

| File | Tanggung jawab | Baca untuk |
| --- | --- | --- |
| [server.py](../../../../11-MCPServerHandsOnLabs/solution/server.py) | `MCPServer`, tools, pemeriksaan principal, MRTR | Batas permintaan |
| [retail.py](../../../../11-MCPServerHandsOnLabs/solution/retail.py) | Pengaturan, protokol repositori dan embedder, adaptor nyata | Masa hidup sumber daya dan SQL |
| [schema.sql](../../../../11-MCPServerHandsOnLabs/solution/schema.sql) | Tabel retail, kunci, RLS, dan indeks | Integritas data |
| [client.py](../../../../11-MCPServerHandsOnLabs/solution/client.py) | Klien resmi, penemuan dan pemanggilan eksplisit | Alur protokol sisi host |
| [ingest.py](../../../../11-MCPServerHandsOnLabs/solution/ingest.py) | Penyerapan embedding khusus operator | Pemisahan kewenangan baca dan tulis |

`create_server(repository, embedder, principal)` merangkai SDK resmi dengan
dependensi eksternal yang diinjeksi. Produksi membuat adaptor nyata di
`dependencies`; pengujian membuat objek palsu di paket pengujian. Tidak ada variabel lingkungan produksi
yang menonaktifkan keamanan atau mengganti basis data dengan data palsu.

Lifespan produksi membuka pool dan klien HTTP satu kali, lalu menutupnya saat
shutdown. Setiap operasi basis data memperoleh koneksi dan transaksi sendiri.
Jangan menyimpan koneksi yang sedang dipinjam, pilihan toko, atau token bearer pada
objek "pengguna saat ini" global proses.

## Pisahkan masa hidup transportasi dari kewenangan

Permintaan MCP 2026-07-28 bersifat mandiri. Menggunakan kembali koneksi HTTP atau pipe stdio
tidak mengautentikasi operasi baru. Principal proses lokal
ditetapkan oleh operator tepercaya, sedangkan setiap pemanggilan tool menyertakan toko dan
parameter kueri.

Untuk operasi multi-pengguna jarak jauh, turunkan principal dari token yang divalidasi pada
**setiap permintaan HTTP**, lalu gunakan principal yang cakupannya terbatas pada permintaan tersebut di batas layanan yang sama
Jangan jadikan `ALLOWED_STORES` sesuatu yang dikendalikan klien atau gunakan header yang diteruskan
sebagai identitas tanpa kontrak gateway yang terlindungi dan terautentikasi.

Tidak diperlukan handle aplikasi lintas-pemanggilan untuk kueri terbatas ini. Jika Anda
menambahkan paginasi atau tugas laporan, buat handle itu eksplisit, opak, berumur pendek,
dapat dicabut, dan terikat pada pemanggil terautentikasi, tenant, operasi, serta
argumen yang dinormalisasi. Lakukan otorisasi ulang pada setiap pencarian. Handle bukan
kredensial bearer atau izin untuk mengubah toko.

## Rancang lapisan basis data

Setiap tabel yang dimiliki tenant menyertakan `store_id`. Kunci asing komposit mencegah
baris item dalam satu toko menunjuk ke produk atau penjualan milik toko lain.
Kueri menyertakan predikat toko yang eksplisit **dan** menggunakan RLS sebagai pertahanan berlapis.

`PostgresRepository.connection` membuka `transaction(readonly=True)` dan memanggil
`set_config('app.store_id', $1, true)`. Bagian akhir `true` membuat konteks
berlaku hanya selama transaksi. Commit, rollback, dan pembatalan semuanya harus melepaskan
koneksi tanpa membiarkan toko pemanggil berikutnya tetap terpasang.

Peran runtime bukan pemilik tabel, superuser, atau `BYPASSRLS` peran. Peran ini hanya memiliki hak istimewa
SELECT. Pool membatasi koneksi serentak hingga lima dan
menerapkan batas waktu perintah/sepuluh detik. Ini adalah batas contoh,
bukan saran ukuran yang berlaku universal.

## Pilih kesalahan dan telemetri yang berguna

Kegagalan input, otorisasi, dan dependensi yang diperkirakan menjadi kesalahan tool,
bukan laporan berhasil yang kosong. Detail/penyedia basis data hanya muncul dalam diagnostik operator
sebagai jenis kegagalan yang telah disanitasi. Nama tool dan waktu yang berlalu adalah
label operasional yang aman; prompt mentah, nilai SQL, token, dan baris pelanggan
tidak aman.

Tool laporan menulis jumlah baris yang telah disanitasi ke stderr melalui modul
`logging` Python. Tool ini tidak mengirim notifikasi log MCP: pencatatan log protokol
(`logging/setLevel`, `notifications/message`) sudah usang di 2026-07-28, jadi
contoh ini tidak bergantung pada helper log SDK yang sudah usang. Permintaan yang
menyertakan kunci metadata `io.modelcontextprotocol/logLevel` tetap tidak menerima notifikasi log
protokol. Log operator tetap ditulis ke stderr agar stdout tetap berisi MCP
JSON-RPC.

## Latihan

Jalankan [rangkaian pengujian luring](../solution/README.md#run-without-external-services).
Telusuri satu laporan yang berhasil dan satu kegagalan basis data melalui kode sumber dan
pengujian. Lalu gambarkan batas lapisan Anda sendiri untuk principal jarak jauh yang
diautentikasi dengan token, tanpa mengubah antarmuka repositori.

Bandingkan desain RLS dengan skema bersama dan basis data terpisah per tenant. Bahas
jumlah koneksi, migrasi, pemulihan cadangan, kesalahan operator, dan radius
dampak. Jelaskan mengapa memaksakan pemindaian indeks atau memperbesar pool tanpa pengukuran
dapat memperburuk kinerja.

Periksa jawaban Anda: pengaturan toko yang berlaku selama transaksi berakhir bersama transaksi,
sedangkan pool dapat menggunakan kembali koneksi. Basis data terpisah per tenant menyediakan
batas isolasi yang berbeda, tetapi menambah pekerjaan penyediaan dan migrasi.

## Hal yang Anda pelajari

Bagikan infrastruktur, bukan kewenangan pengguna yang tersirat.
[Sebelumnya: pendahuluan](../00-Introduction/README.md) |
[Berikutnya: keamanan dan multi-tenancy](../02-Security/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan layanan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Meskipun kami berupaya untuk mencapai akurasi, harap diketahui bahwa terjemahan otomatis mungkin mengandung kesalahan atau ketidakakuratan. Dokumen asli dalam bahasa aslinya harus dianggap sebagai sumber yang sah. Untuk informasi penting, disarankan menggunakan terjemahan profesional oleh manusia. Kami tidak bertanggung jawab atas kesalahpahaman atau penafsiran yang keliru yang timbul dari penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->