# Pencarian dokumentasi dan rencana belajar dengan MCP

Gunakan SDK Python MCP resmi untuk menelusuri dokumentasi dan menyusun sebuah
rencana belajar minggu demi minggu. Kedua skenario baris perintah dijalankan terhadap server MCP lokal sungguhan
secara default, tanpa kredensial atau akses jaringan setelah instalasi.
Klien yang sama mendukung endpoint Streamable HTTP jarak jauh.

Pelajaran ini menargetkan [Spesifikasi MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Solusi ini mendukung [kasus dokumentasi](../../README.md), sebuah
latihan tingkat menengah yang diperkirakan memerlukan 45–90 menit, tidak termasuk penyiapan. Selesaikan
pengenalan [klien](../../../../03-GettingStarted/02-client/README.md)
terlebih dahulu. Klien meminta pencarian; server lokal menyediakan sekumpulan kecil,
referensi terkurasi. Panduan di bawah ini terhubung ke server lokal
melalui Streamable HTTP menggunakan `--server`. Tanpa `--server` (atau dengan
`--server demo`), klien memulai server lokal dan berkomunikasi melalui
masukan dan keluaran standar (stdio) sebagai gantinya.

## Prasyarat dan instalasi

Gunakan Python 3.10 atau yang lebih baru. Contoh ini diuji dengan Python 3.13.17 serta
`mcp==2.3.0`. Dari direktori ini:

```shell
python -m venv .venv
```

Aktifkan lingkungan:

```powershell
# Windows PowerShell
.\.venv\Scripts\Activate.ps1
```

```bash
# macOS or Linux
source .venv/bin/activate
```

```shell
python -m pip install -r requirements.txt
python -m pip check
```

Model Azure OpenAI, kredensial Azure, atau deployment berbayar tidak diperlukan.

## Mulai server offline

Dari direktori ini, jalankan demo di loopback melalui terminal yang sudah diaktifkan:

```shell
python -c "from demo_server import server; server.run(transport='streamable-http', host='127.0.0.1', port=8000)"
```

Biarkan tetap berjalan selama latihan, dan jalankan perintah klien di bawah ini di sebuah
terminal kedua yang telah diaktifkan di direktori yang sama. Hentikan server dengan Ctrl+C
setelah selesai. Loopback hanya menerima koneksi dari mesin Anda; demo ini
tidak memiliki autentikasi dan bukan deployment produksi.

## Skenario 1: Mencari dokumentasi

Jalankan pencarian interaktif:

```shell
python scenario1.py --server http://127.0.0.1:8000/mcp
```

Masukkan `Azure Functions`, `Key Vault`, atau `MCP`; masukkan `exit` atau `quit` untuk berhenti.
Untuk satu kueri yang dapat direproduksi:

```shell
python scenario1.py --server http://127.0.0.1:8000/mcp --query "Azure Functions"
```

Server `demo_server.py` menyediakan server `microsoft_docs_search` alat menggunakan
`MCPServer`. Alat ini menelusuri sekumpulan kecil referensi pilihan dan memberi label pada
setiap respons `OFFLINE DEMO`; alat ini tidak berpura-pura mengambil konten Learn secara langsung.
Topik yang tidak cocok menghasilkan pesan eksplisit "Tidak ada referensi lokal yang cocok".
Untuk perintah kueri tunggal, harapkan `MCP 2026-07-28: server discovery verified.`
dan sebuah `OFFLINE DEMO` hasil yang berisi URL ikhtisar Azure Functions.

## Skenario 2: Buat rencana belajar

```shell
python scenario2.py --server http://127.0.0.1:8000/mcp --topic "Azure Functions" --weeks 4
```

Abaikan argumen untuk memasukkan topik dan durasi secara interaktif. Durasinya
dibatasi hingga 1–12 minggu untuk membatasi permintaan jarak jauh. Klien mencari
dasar-dasar pada minggu pertama, tutorial pada minggu-minggu menengah, dan sebuah proyek/tinjauan pada
minggu terakhir. Rencana satu minggu dimulai dengan dasar-dasar.

Output mencakup satu bagian untuk setiap minggu dan konten dokumentasi alat,
termasuk URL sumber apa pun. Ini adalah rencana berbasis pencarian yang deterministik, **bukan**
jawaban yang dihasilkan LLM atau silabus sertifikasi yang terverifikasi. Hasil dapat tumpang tindih
antar minggu; demo offline sengaja hanya memiliki sedikit referensi. Tinjau
sumber dan sesuaikan latihan dengan tujuan belajar Anda.
Untuk perintah di atas, periksa `# Study plan: Azure Functions` dan bagian
`## Week 1` hingga `## Week 4`. Nilai nol minggu ditolak sebelum terhubung.

## Pemecahan Masalah

- **`No module named mcp`:** Aktifkan lingkungan virtual dan jalankan ulang
  perintah instalasi di atas menggunakan `python` file executable yang sama.
- **Aktivasi diblokir di PowerShell:** Jalankan
  interpreter lingkungan virtual secara langsung dengan `-m pip` untuk instalasi dan untuk kedua perintah server
  dan klien di atas, ganti `python` dengan `.\.venv\Scripts\python.exe`.
- **Tidak ada referensi lokal yang cocok:** Coba `Azure Functions`, `Key Vault`, atau `MCP`.
  Demo luring tidak menelusuri topik sembarang.
- **Penemuan jarak jauh gagal:** Periksa URL dan revisi yang didukung penyedia.
  Hanya gunakan `--legacy-server` secara sengaja untuk endpoint lama; itu tidak
  membuktikan dukungan protokol saat ini.
- **Alat pencarian tidak tersedia:** Pastikan server yang dipilih menyediakan
  `microsoft_docs_search`; tidak semua server MCP menyediakan alat tersebut.
- **Penemuan stdio lokal mengalami timeout:** Di Windows dengan Python 3.13.14 dan
  `mcp==2.3.0`demo default mengalami timeout saat `server/discover` dalam satu
  lingkungan. Mengatur `$env:PYTHONUNBUFFERED = "1"` di PowerShell memungkinkan
  sejumlah pemanggilan stdio berhasil di lingkungan tersebut, tetapi tidak menghilangkan semua
  timeout. Gunakan [server HTTP loopback](#start-the-offline-server) sebagai gantinya
  jika suatu pemanggilan masih gagal. Hasilnya dapat berbeda pada konfigurasi lain.

## Server jarak jauh modern

Pilih endpoint modern Anda sendiri dengan `--server`:

```shell
python scenario1.py --server http://127.0.0.1:8000/mcp --query "MCP"
```

Server [offline](#start-the-offline-server) di atas adalah salah satu contoh. Pastikan tetap
terikat ke loopback; server tersebut tidak memiliki autentikasi.

Klien menggunakan **MCP 2026-07-28** secara eksplisit. Klien mengirimkan `server/discover`,
memvalidasi milik server `supportedVersions`, menggunakan hasil tersebut, mencantumkan alat, dan
lalu memanggil `microsoft_docs_search`. Mode tanggal SDK saja dapat memulai penemuan
secara lokal, jadi nilai eksplisit `send_discover` penting saat memeriksa server.
Tidak ada mekanisme modern `initialize` untuk handshake. SDK menyediakan metadata per permintaan
serta header perutean HTTP, termasuk `Mcp-Method` dan `Mcp-Name` untuk pemanggilan alat.

Discovery yang ditolak gagal dengan kode keluar proses bukan nol. Klien tidak pernah
melakukan downgrade otomatis. Konten teks tidak diasumsikan sebagai JSON; hanya hasil terstruktur
yang diserialisasi, dan kesalahan alat, hasil kosong, serta konten non-teks yang tidak didukung
gagal secara eksplisit, alih-alih menjadi rencana studi yang berhasil.

## Microsoft Learn: Interoperabilitas eksplisit dengan sistem lama

Pada **3 Desember 2026**, permintaan SDK nyata ke
`https://learn.microsoft.com/api/mcp` mengembalikan
`Method 'server/discover' is not available.` Pencarian langsung dan paket dua minggu
hanya berhasil dengan interoperabilitas lama yang dinyatakan secara eksplisit, dengan bernegosiasi pada **2025-06-18**.
Itu bukan bukti bahwa layanan eksternal mendukung MCP 2026-07-28.

Pengamatan [wire tanggal 5 Desember](../../../../03-GettingStarted/20-migrate-legacy-peer/remote-observations/README.md)
mempertahankan kesalahan penemuan modern dan entri terpisah untuk jabat tangan lama/katalog
daftar. Mereka kembali mengamati 2025-06-18, tanpa menggunakan alat apa pun. Tangkapan bertanggal ini
melengkapi, bukan menggantikan, pengamatan tanggal 3 Desember.

```shell
python scenario1.py --server https://learn.microsoft.com/api/mcp --legacy-server --query "Azure Functions best practices"
python scenario2.py --server https://learn.microsoft.com/api/mcp --legacy-server --topic "Azure Functions" --weeks 2
```

Ini adalah panggilan jaringan hanya-baca. `--legacy-server` mencetak revisi yang benar-benar dinegosiasikan
ke stderr dan memerlukan endpoint yang dipilih secara eksplisit. Gunakan ini hanya saat
Anda bermaksud menguji server eksternal versi lama, bukan memastikan dukungan modern.
Saat penyedia melakukan upgrade, hapus flag tersebut dan jalankan ulang pemeriksaan penemuan ketat.
Kueri Learn ini tidak memerlukan kunci API atau akun Azure.

## Validasi offline yang dapat direproduksi

Dari direktori root repositori, setelah menginstal dependensi sampel ini:

```shell
python -m unittest discover -s 09-CaseStudy/docs-mcp/solution/python -p "test_*.py" -v
python -m compileall -q 09-CaseStudy/docs-mcp/solution/python
```

Pengujian memulai `MCPServer` instance nyata, menggunakan yang telah terpasang `Client`, dan
hanya menyuntikkan keluaran penyedia dokumentasi. Pengujian HTTP memeriksa permintaan yang benar-benar
dikirim melalui loopback: penemuan, daftar/pemanggilan alat, metadata versi,
`Mcp-Method`, `Mcp-Name`, serta tidak adanya jabat tangan inisialisasi atau sesi
header. Pengujian juga menjalankan subprocess CLI, default stdio, mingguan
konten, batas input, dan propagasi kesalahan. Pengujian tidak menghubungi layanan cloud.

Pengujian offline tidak membuktikan bahwa VS Code, penyedia yang terautentikasi, atau
deployment cloud pihak ketiga mendukung revisi target.

## Skenario 3: Dokumentasi di dalam editor

Untuk penyiapan Copilot native, lihat `mcpServers` contoh dalam
[panduan dalam editor](../scenario3/README.md). File pendamping
[file konfigurasi](../../../../../../09-CaseStudy/docs-mcp/solution/scenario3/mcp.json) menggunakan yang dikelola editor `servers`
format hanya untuk kompatibilitas harness Local yang sudah ada; jangan gunakan sebagai
workspace-root `.mcp.json`.
VS Code menangani kompatibilitas protokolnya sendiri, jadi

## Sumber

- [SDK Python Resmi versi v2.3.0](https://github.com/modelcontextprotocol/python-sdk/tree/v2.3.0)
- [Implementasi klien](https://github.com/modelcontextprotocol/python-sdk/blob/v2.3.0/src/mcp/client/client.py)
- [Implementasi penemuan sesi](https://github.com/modelcontextprotocol/python-sdk/blob/v2.3.0/src/mcp/client/session.py)
- [Pembuatan versi MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning)
- [Server MCP Microsoft Learn](https://github.com/MicrosoftDocs/mcp)

## Apa selanjutnya

Kembali ke [studi kasus](../../README.md#check-your-understanding) untuk membandingkan
pencarian lokal dan jarak jauh, atau coba opsi [cabang VS Code](../scenario3/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan layanan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Meskipun kami berupaya untuk mencapai akurasi, harap diketahui bahwa terjemahan otomatis mungkin mengandung kesalahan atau ketidakakuratan. Dokumen asli dalam bahasa aslinya harus dianggap sebagai sumber yang sah. Untuk informasi penting, disarankan menggunakan terjemahan profesional oleh manusia. Kami tidak bertanggung jawab atas kesalahpahaman atau penafsiran yang keliru yang timbul dari penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->