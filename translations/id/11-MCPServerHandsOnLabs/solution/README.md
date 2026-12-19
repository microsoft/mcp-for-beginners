# Solusi basis data ritel dan pengambilan informasi

Pelajaran ini menargetkan [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Gunakan **CPython 3.13.17**, **mcp 2.3.0**, dan opsional **Inspector 2.18.0**.
Ini adalah aplikasi bersama yang dapat dijalankan untuk
[semua 13 lab modul 11](../README.md)Mulailah dengan
[pendahuluan](../00-Introduction/README.md), lalu gunakan panduan ini untuk penyiapan.
Setiap lab memerlukan waktu 45–90 menit, tidak termasuk penyiapan, unduhan, dan provisi.

## Yang akan Anda bangun

Aplikasi ini menyediakan alat health, skema, ringkasan penjualan, semantic/pencarian hibrida,
dan alat rekomendasi. Server menggunakan `MCPServer` router.
Klien secara eksplisit melakukan discovery dengan `mode="2026-07-28"`. Jika pilihan toko tidak ada
permintaan multi-putaran (MRTR): server meminta masukan dan klien
mencoba lagi dengan respons tersebut. Pengujian memeriksa hasil yang selesai dan yang memerlukan masukan
pada jalur stdio yang sebenarnya.

Produksi menggunakan PostgreSQL/pgvector dan Azure OpenAI di Microsoft Foundry.
Pengujian hanya mengganti batas eksternal tersebut melalui injeksi konstruktor.
Tidak ada sakelar mock produksi, fallback vektor palsu, alat SQL sembarang,
atau listener HTTP tanpa autentikasi.

## Jalankan tanpa layanan eksternal

Dari root repositori di PowerShell:

```powershell
Set-Location 11-MCPServerHandsOnLabs\solution
python --version
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements-test.txt
.\.venv\Scripts\python.exe -m pytest -q
```

Pastikan Python melaporkan `3.13.17`. Di macOS/Linux, ganti dengan
`.venv/bin/python` dan sintaks shell yang sesuai.

Persyaratan pengujian mencakup persyaratan runtime. Semua versi runtime langsung
dikunci di [requirements.txt](../../../../11-MCPServerHandsOnLabs/solution/requirements.txt). Persyaratan pengujian
juga memasang parser PostgreSQL untuk pemeriksaan sintaks SQL. Tidak diperlukan login cloud,
basis data, daemon Docker, layanan berbayar, atau host desktop.

Jika tidak tersedia, `TEST_DATABASE_URL` akan ada satu skip database langsung yang dinyatakan secara eksplisit. Proses offline yang berhasil
tidak memiliki pengujian gagal; skip tersebut tidak memverifikasi RLS.
Mock offline adalah kode khusus pengujian di `tests/fakes.py` dan
`tests/stdio_server.py`; jangan jalankan keduanya sebagai server produksi.

## Konfigurasikan aplikasi sebenarnya

Tinjau [.env.example](../../../../11-MCPServerHandsOnLabs/solution/.env.example). Salin secara lokal jika berguna, tetapi perhatikan bahwa
Python tidak memuatnya `.env` secara otomatis. Berikan nilainya melalui shell Anda
atau host. Jangan pernah commit string koneksi atau token yang telah diisi.

| Pengaturan | Makna |
| --- | --- |
| `DATABASE_URL` | DSN PostgreSQL asyncpg terbatas dan dilindungi kata sandi; bukan login/superuser untuk provisi |
| `ALLOWED_STORES` | ID toko yang dipisahkan koma dan dipilih oleh operator lokal tepercaya, misalnya `seattle` |
| `AZURE_OPENAI_ENDPOINT` | Opsional hingga ingest/pencarian: endpoint resource HTTPS tanpa jalur proyek |
| `AZURE_OPENAI_EMBEDDING_DEPLOYMENT` | Nama deployment embedding kompatibel yang sebenarnya |
| `EMBEDDING_DIMENSIONS` | `1536`, sesuai dengan skema dan adapter |
| `INGEST_DATABASE_URL` | DSN ingest khusus operator; jangan pernah diberikan ke host MCP |
| `TEST_DATABASE_URL` | Basis data sekali pakai berisi seed yang bersifat opt-in, dengan login runtime terbatas |

Ini adalah **batas kepercayaan stdio lokal**. Jangan menerima `ALLOWED_STORES` dari
pemanggil alat, metadata klien, atau header HTTP yang belum diverifikasi. Untuk layanan/multi-pengguna
, selesaikan [desain otorisasi tambahan](../02-Security/README.md)
sebelum mengekspos listener.

## Provisikan PostgreSQL

Gunakan basis data sekali pakai khusus yang baru, dengan pgvector tersedia serta konfigurasi
kata sandi/TLS/dan jaringan yang sesuai. Sebagai operator provisi, terapkan
[schema.sql](../../../../11-MCPServerHandsOnLabs/solution/schema.sql) sekali, lalu [seed.sql](../../../../11-MCPServerHandsOnLabs/solution/seed.sql).
Ikuti [lab basis data](../04-Database/README.md) untuk langkah-langkah/kata sandi peran.

Skema membuat peran yang hanya memiliki izin SELECT `mcp_reader` dan menerapkan RLS pada semua tabel tenant.
Berikan aplikasi login non-pemilik terpisah yang mewarisi peran ini. Jangan pernah
memberinya izin superuser, `BYPASSRLS`, izin tulis, atau pembuatan skema sembarang.
Saat startup, aplikasi menolak peran bypass yang jelas; hak akses database dan/kepemilikan tetap perlu
ditinjau oleh operator dan diverifikasi secara langsung.

Data seed bersifat sintetis dan memiliki total yang diketahui: pendapatan jaket hujan Seattle adalah
`"160.00"` untuk dua unit; pendapatan sarung tangan kebun Redmond adalah `"36.00"` untuk tiga.
Tidak ada embedding yang dibuat-buat dalam skrip seed.

## Jalankan dengan dependensi nyata

Dengan `DATABASE_URL` dan `ALLOWED_STORES=seattle` tersedia, jalankan:

```powershell
$dsn = Read-Host "Restricted PostgreSQL DSN" -AsSecureString
$env:DATABASE_URL = [System.Net.NetworkCredential]::new('', $dsn).Password
Remove-Variable dsn
$env:ALLOWED_STORES = 'seattle'
.\.venv\Scripts\python.exe client.py
```

Masukkan DSN runtime lengkap pada prompt tersamarkan, misalnya
`postgresql://zava_app:<password>@<host>:5432/zava_lab` dengan
kata sandi dan host Anda yang sebenarnya. Encode karakter khusus dalam kata sandi dengan persen
sesuai persyaratan URI koneksi PostgreSQL. Jangan tempel kredensial ke berkas yang
dilacak atau issue.
Variabel lingkungan yang dihasilkan dapat dibaca oleh proses ini dan
proses turunannya; gunakan terminal tepercaya dan hapus variabel tersebut setelah selesai dengan
`Remove-Item Env:DATABASE_URL`.

Klien menggunakan Python dari lingkungan ini untuk menjalankan `server.py`, melakukan discovery secara eksplisit,
dan meminta laporan penjualan Seattle. Perintah host untuk
server itu sendiri adalah `python server.py` dengan virtual environment ini.
Proses ini menunggu input MCP stdio; ini bukan URL browser.

Hanya pencarian dan ingest yang memerlukan konfigurasi Foundry. Gunakan
[lab pencarian](../07-Semantic-Search/README.md) untuk memberikan akses ke penyedia kepada
identitas, membuat vektor nyata dengan `python ingest.py`, dan membandingkan hasil
semantik/hibrida/serta rekomendasi. Perubahan model memerlukan
ingest ulang, bukan mencampur ruang vektor.

## Verifikasi isolasi PostgreSQL nyata

Atur `TEST_DATABASE_URL` ke login runtime terbatas untuk basis data khusus yang sudah diisi seed.
Kemudian jalankan dari `solution`:

```powershell
$env:TEST_DATABASE_URL = $env:DATABASE_URL
.\.venv\Scripts\python.exe -m pytest -q tests\test_live_database.py
Remove-Item Env:TEST_DATABASE_URL
```

Pertama, atur `DATABASE_URL` menggunakan prompt tersamarkan di atas. Pengujian langsung memerlukan
izin untuk mengakses kedua toko yang telah diisi seed, jadi gunakan login database terbatas
dari lab 04, bukan login provisi. Hapus kedua variabel lingkungan setelah
Anda menyelesaikan latihan langsung.

Pengujian ini tidak memprovisikan,/menghapus basis data, membuat peran, atau menerapkan apa pun.
Pengujian ini memeriksa penolakan RLS nyata tanpa konteks, kedua toko pada koneksi yang digunakan ulang,
operasi serentak, pembersihan rollback, dan penolakan penulisan. Tanpa DSN,
pytest melewati pemeriksaan ini; mock tidak membuktikan perilaku RLS yang nyata.

## Yang telah Anda pelajari

Satu aplikasi terpadu dapat mengajarkan perutean protokol, akses basis data yang aman, pengambilan informasi,
dan batas operasional tanpa menggandakan cuplikan yang tidak lengkap.
Kembali ke [peta pelajaran](../README.md) atau mulai
[pendahuluan](../00-Introduction/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan layanan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Meskipun kami berupaya untuk mencapai akurasi, harap diketahui bahwa terjemahan otomatis mungkin mengandung kesalahan atau ketidakakuratan. Dokumen asli dalam bahasa aslinya harus dianggap sebagai sumber yang sah. Untuk informasi penting, disarankan menggunakan terjemahan profesional oleh manusia. Kami tidak bertanggung jawab atas kesalahpahaman atau penafsiran yang keliru yang timbul dari penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->