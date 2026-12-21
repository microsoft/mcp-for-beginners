# Penyelesaian pangkalan data dan dapatan semula untuk runcit

Pelajaran ini menyasarkan [Spesifikasi MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Gunakan **CPython 3.13.17**, **mcp 2.3.0**, dan pilihan **Inspector 2.18.0**.
Ini ialah aplikasi boleh jalan yang dikongsi untuk
[semua 13 makmal modul 11](../README.md). Mulakan dengan
[pengenalan](../00-Introduction/README.md), kemudian gunakan panduan ini untuk persediaan.
Setiap makmal mengambil masa 45–90 minit, tidak termasuk persediaan, muat turun dan penyediaan.

## Perkara yang akan anda bina

Aplikasi ini mendedahkan kesihatan baca sahaja, skema, ringkasan jualan, semantik/carian hibrid,
dan alat pengesyoran. Pelayan menggunakan `MCPServer` penghala rasmi.
Klien menemui secara eksplisit dengan `mode="2026-07-28"`. Pemilihan stor yang tiada
menggunakan permintaan berbilang perjalanan pergi balik (MRTR): pelayan meminta input dan klien
mencuba semula dengan respons. Ujian memeriksa hasil yang selesai dan yang memerlukan input
pada wayar stdio sebenar.

Persekitaran pengeluaran menggunakan PostgreSQL/pgvector dan Azure OpenAI dalam Microsoft Foundry.
Ujian hanya menggantikan sempadan luaran tersebut melalui suntikan pembina.
Tiada suis mock pengeluaran, sandaran vektor palsu, alat SQL sewenang-wenangnya,
atau pendengar HTTP tanpa pengesahan.

## Jalankan tanpa perkhidmatan luaran

Dari akar repositori dalam PowerShell:

```powershell
Set-Location 11-MCPServerHandsOnLabs\solution
python --version
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements-test.txt
.\.venv\Scripts\python.exe -m pytest -q
```

Sahkan bahawa Python melaporkan `3.13.17`. Pada macOS/dan
`.venv/bin/python` sintaks shell yang sepadan.

Keperluan ujian merangkumi keperluan masa jalan. Semua versi masa jalan langsung
dikunci dalam [requirements.txt](../../../../11-MCPServerHandsOnLabs/solution/requirements.txt). Keperluan ujian
juga memasang penghurai PostgreSQL untuk semakan sintaks SQL. Log masuk awan,
pangkalan data, daemon Docker, perkhidmatan berbayar atau hos desktop tidak diperlukan.

Ketiadaan `TEST_DATABASE_URL` menghasilkan satu langkauan pangkalan data langsung yang dinyatakan dengan jelas. Pelaksanaan luar talian yang
berjaya tiada ujian gagal; langkauan itu tidak mengesahkan RLS.
Mock luar talian ialah kod khusus ujian dalam `tests/fakes.py` dan
`tests/stdio_server.py`; jangan lancarkan semua ini sebagai pelayan pengeluaran anda.

## Konfigurasikan aplikasi sebenar

Semak [.env.example](../../../../11-MCPServerHandsOnLabs/solution/.env.example). Salin ke lokasi setempat jika berguna, tetapi ambil perhatian bahawa
Python tidak memuatkan `.env` secara automatik. Bekalkan nilai melalui shell
atau hos anda. Jangan sekali-kali komit rentetan sambungan atau token yang telah diisi.

| Tetapan | Maksud |
| --- | --- |
| `DATABASE_URL` | DSN PostgreSQL asyncpg terhad dan dilindungi kata laluan; bukan log masuk pengguna super/untuk penyediaan |
| `ALLOWED_STORES` | ID stor dipisahkan koma yang dipilih oleh operator setempat yang dipercayai, contohnya `seattle` |
| `AZURE_OPENAI_ENDPOINT` | Pilihan sehingga carian/penyerapan: titik akhir sumber HTTPS tanpa laluan projek |
| `AZURE_OPENAI_EMBEDDING_DEPLOYMENT` | Nama penggunaan embedding serasi sebenar anda |
| `EMBEDDING_DIMENSIONS` | `1536`, yang sepadan dengan skema dan penyesuai |
| `INGEST_DATABASE_URL` | DSN penyerapan khusus operator sahaja; jangan sekali-kali dibekalkan kepada hos MCP |
| `TEST_DATABASE_URL` | Pangkalan data boleh guna yang diisi awal, secara pilihan, menggunakan log masuk masa jalan terhad |

Ini ialah **sempadan kepercayaan stdio setempat**. Jangan terima `ALLOWED_STORES` daripada
pemanggil alat, metadata klien atau pengepala HTTP yang tidak disahkan. Untuk/khidmat
berbilang pengguna jauh, lengkapkan [reka bentuk kebenaran tambahan](../02-Security/README.md)
sebelum mendedahkan pendengar.

## Sediakan PostgreSQL

Gunakan pangkalan data baharu khusus yang boleh guna, dengan pgvector tersedia serta konfigurasi
kata laluan/TLS/dan rangkaian yang sesuai. Sebagai operator penyediaan, gunakan
[schema.sql](../../../../11-MCPServerHandsOnLabs/solution/schema.sql) sekali, kemudian [seed.sql](../../../../11-MCPServerHandsOnLabs/solution/seed.sql).
Ikuti [makmal pangkalan data](../04-Database/README.md) untuk langkah/kata laluan peranan.

Skema ini mencipta peranan yang hanya boleh SELECT `mcp_reader` dan memaksa RLS pada semua jadual penyewa. Berikan aplikasi log masuk berasingan bukan pemilik yang mewarisi peranan ini. Jangan sekali-kali
berikannya peranan pengguna super,
kebenaran menulis `BYPASSRLS`, atau kebenaran mencipta skema sewenang-wenangnya.
Permulaan menolak peranan pintasan yang jelas; pemberian kebenaran pangkalan data/dan pemilikan masih memerlukan
semakan operator dan pengesahan langsung.

Data benih adalah sintetik dan mempunyai jumlah yang diketahui: hasil jualan jaket hujan Seattle ialah
`"160.00"` untuk dua unit; hasil jualan sarung tangan taman Redmond ialah `"36.00"` untuk tiga unit.
Tiada embedding direka-reka dalam skrip benih.

## Jalankan dengan kebergantungan sebenar

Dengan `DATABASE_URL` dan `ALLOWED_STORES=seattle` dibekalkan, jalankan:

```powershell
$dsn = Read-Host "Restricted PostgreSQL DSN" -AsSecureString
$env:DATABASE_URL = [System.Net.NetworkCredential]::new('', $dsn).Password
Remove-Variable dsn
$env:ALLOWED_STORES = 'seattle'
.\.venv\Scripts\python.exe client.py
```

Masukkan DSN masa jalan penuh pada gesaan bertopeng, contohnya
`postgresql://zava_app:<password>@<host>:5432/zava_lab` menggunakan kata laluan dan hos sebenar anda
. Pengekodkan aksara terpelihara dalam kata laluan sebagai peratus
seperti yang diperlukan oleh URI sambungan PostgreSQL. Jangan tampal kelayakan ke dalam fail yang dijejak
atau isu.
Pemboleh ubah persekitaran yang terhasil boleh dibaca oleh proses ini dan proses anaknya;
gunakan terminal yang dipercayai dan padamkannya setelah selesai dengan
`Remove-Item Env:DATABASE_URL`.

Klien menggunakan Python persekitaran ini untuk melancarkan `server.py`, menemui secara eksplisit,
dan meminta laporan jualan Seattle. Arahan hos untuk
pelayan itu sendiri ialah `python server.py` menggunakan persekitaran maya ini.
Ia menunggu input stdio MCP; ini bukan URL pelayar.

Hanya carian dan penyerapan memerlukan konfigurasi Foundry. Gunakan
[makmal carian](../07-Semantic-Search/README.md) untuk memberikan akses kepada
identiti penyedia yang berasingan, menjana vektor sebenar dengan `python ingest.py`, dan membandingkan
hasil semantik/hibrid/serta pengesyoran. Perubahan model memerlukan
penyerapan semula yang serasi, bukannya mencampurkan ruang vektor.

## Sahkan pengasingan PostgreSQL sebenar

Tetapkan `TEST_DATABASE_URL` kepada log masuk masa jalan terhad untuk pangkalan data khusus yang telah diisi benih
. Kemudian jalankan dari `solution`:

```powershell
$env:TEST_DATABASE_URL = $env:DATABASE_URL
.\.venv\Scripts\python.exe -m pytest -q tests\test_live_database.py
Remove-Item Env:TEST_DATABASE_URL
```

Mula-mula tetapkan `DATABASE_URL` menggunakan gesaan bertopeng di atas. Ujian langsung memerlukan
kebenaran untuk mengakses kedua-dua stor berbenih, jadi gunakan log masuk pangkalan data terhad
daripada makmal 04, bukan log masuk penyediaan. Padam kedua-dua pemboleh ubah persekitaran setelah
anda selesai dengan latihan langsung.

Ujian ini tidak menyediakan/atau menggugurkan pangkalan data, mencipta peranan atau menggunakan apa-apa.
Ujian ini menyemak penolakan RLS sebenar tanpa konteks, kedua-dua stor pada sambungan yang digunakan semula,
operasi serentak, pembersihan rollback dan penolakan penulisan. Tanpa DSN,
pytest melangkau semakan ini; mock tidak membuktikan tingkah laku RLS sebenar.

## Perkara yang telah anda pelajari

Satu aplikasi yang koheren boleh mengajarkan penghalaan protokol, akses pangkalan data yang selamat, dapatan semula
dan sempadan operasi tanpa menggandakan cebisan kod yang tidak lengkap.
Kembali ke [peta pelajaran](../README.md) atau mulakan
[pengenalan](../00-Introduction/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan perkhidmatan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Walaupun kami berusaha untuk ketepatan, sila ambil maklum bahawa terjemahan automatik mungkin mengandungi kesilapan atau ketidaktepatan. Dokumen asal dalam bahasa asalnya harus dianggap sebagai sumber yang sahih. Untuk maklumat penting, terjemahan oleh manusia profesional adalah disyorkan. Kami tidak bertanggungjawab terhadap sebarang salah faham atau salah tafsir yang timbul daripada penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->