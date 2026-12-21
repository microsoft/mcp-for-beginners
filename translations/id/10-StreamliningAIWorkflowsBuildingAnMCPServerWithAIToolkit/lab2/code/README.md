# Contoh agen browser

Gunakan CPython **3.13.17**, MCP SDK **2.3.0**, Playwright **1.65.2**,
OpenAI SDK **3.59.0**, dan debugpy opsional **1.8.22**.
Pelajaran ini menargetkan [spesifikasi MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Server membungkus Playwright secara langsung, alih-alih menjalankan
server MCP eksternal yang versinya tidak dipatok.

Ini adalah pendamping yang dapat dijalankan untuk [Lab 2](../README.md). Ini menjalankan
server MCP untuk halaman yang disertakan dan klien yang memanggil satu-satunya alatnya yang hanya dapat membaca.
Instal Python 3.13.17 sebelum menjalankan perintah di bawah.

## Instal dan jalankan

Dari direktori ini di PowerShell:

```powershell
python -m venv "$env:TEMP\mcp10-browser"
$python = "$env:TEMP\mcp10-browser\Scripts\python.exe"
& $python -m pip install --require-hashes -r requirements.lock
& $python -m playwright install chromium
& $python .\agent.py
```

Pengaturan default tanpa kredensial menggunakan stdio. Pengaturan ini secara eksplisit menemukan server,
mencetak versi protokol `2026-07-28`, dan mengembalikan ringkasan halaman beserta judul
`MCP browser lesson` dan tiga tajuk. Chromium membuka
`https://lesson.invalid/`, tetapi Playwright memenuhi permintaan itu dari
`lesson.html`; semua permintaan jaringan lainnya dibatalkan.

Untuk uv, atur `UV_PROJECT_ENVIRONMENT` ke jalur khusus yang pendek
`$env:TEMP\mcp10-browser-uv` sebelum menyinkronkan. Jalankan perintah berikut:

```powershell
$env:UV_PROJECT_ENVIRONMENT = "$env:TEMP\mcp10-browser-uv"
uv sync --frozen --extra dev --python 3.13.17
uv run --frozen python -m playwright install chromium
uv run --frozen python agent.py
```

Lihat catatan penyiapan dan platform untuk
[modul](../../README.md#install-and-test-the-complete-module).

## Gunakan Streamable HTTP

Di satu terminal, kembali ke direktori contoh ini dan atur `$python` ke
interpreter untuk lingkungan yang Anda buat. Untuk pip:

```powershell
$python = "$env:TEMP\mcp10-browser\Scripts\python.exe"
```

Untuk uv, atur lingkungan proyek ke jalur yang sama dengan yang Anda gunakan untuk `uv sync`:

```powershell
$env:UV_PROJECT_ENVIRONMENT = "$env:TEMP\mcp10-browser-uv"
$python = "$env:UV_PROJECT_ENVIRONMENT\Scripts\python.exe"
```

Jalankan server:

```powershell
& $python .\browser_server.py http
```

Di terminal kedua, kembali ke direktori contoh ini dan atur `$python` ke
interpreter untuk lingkungan yang Anda buat. Untuk pip:

```powershell
$python = "$env:TEMP\mcp10-browser\Scripts\python.exe"
```

Untuk uv, atur lingkungan proyek ke jalur yang sama dengan yang Anda gunakan untuk `uv sync`:

```powershell
$env:UV_PROJECT_ENVIRONMENT = "$env:TEMP\mcp10-browser-uv"
$python = "$env:UV_PROJECT_ENVIRONMENT\Scripts\python.exe"
```

Lalu jalankan klien dengan salah satu lingkungan:

```powershell
& $python .\agent.py --url http://127.0.0.1:3001/mcp
```

`PORT` mengubah listener dan daftar izin Host/Origin secara bersamaan. Perbarui juga URL
klien. Server hanya mengikat ke loopback; jangan publikasikan server pengajaran ini yang tidak memiliki autentikasi.
Hentikan dengan Ctrl+C setelah selesai.

## Inferensi Microsoft Foundry opsional

Gunakan deployment yang sudah ada dan mendukung alat. Endpoint harus berupa URL dasar sumber daya HTTPS,
bukan URL proyek atau URL yang sudah diakhiri dengan `/openai/v1/`.
Atur kredensial di terminal atau pengelola rahasia yang disetujui, jangan di kode sumber
kontrol. Contohnya:

```powershell
$env:AZURE_OPENAI_ENDPOINT = "https://YOUR-RESOURCE.openai.azure.com"
$env:AZURE_OPENAI_DEPLOYMENT = "YOUR-DEPLOYMENT-NAME"
# Set AZURE_OPENAI_API_KEY through your approved secret-injection mechanism.
$question = "Inspect the lesson page and summarize its headings."
& $python .\agent.py --model --question $question
```

Ini mengaktifkan inferensi berbayar. Klien memanggil
[API chat-completions v1](https://learn.microsoft.com/azure/foundry/openai/api-version-lifecycle)
dengan nama deployment Anda, panggilan asinkron, tanpa percobaan ulang inferensi otomatis,
dan loop alat yang dibatasi. Ini tidak menggunakan MCP Sampling atau endpoint GitHub Models
yang sudah dihentikan. Laporkan kesalahan penyedia, alih-alih mengganti kredensial yang tidak ada
atau deployment yang tidak tersedia dengan model yang dikodekan secara permanen.

## Periksa, debug, dan uji

Gunakan [petunjuk Inspector bersama](../../inspector/README.md) dengan
`browser_server.py stdio` atau endpoint HTTP. Panggil `inspect_lesson_page`
dengan `{}`. Jika Chromium tidak ada, alat akan menghasilkan kesalahan: jalankan perintah instalasi browser
alih-alih menganggap browser sistem kompatibel.

Untuk breakpoint Python, pilih lingkungan virtual ini di VS Code dan
jalankan skrip melalui Python Debugger, atau jalankan:

```powershell
& $python -m debugpy --listen 127.0.0.1:5678 --wait-for-client `
    .\browser_server.py http
```

Sambungkan debugger ke port 5678 dan hubungkan klien secara terpisah.
Tidak ada profil debug Toolkit yang telah dikonfigurasi sebelumnya.

Untuk semua pengujian, buat [lingkungan validasi di akar modul](../../README.md#install-and-test-the-complete-module),
lalu jalankan dari direktori modul:

```powershell
& $python -m pytest -q tests
```

Ini mencakup eksekusi browser sungguhan, discovery stdio modern/HTTP dan metadata wire
pesan alat penyedia bertipe, serta panggilan penyedia yang tidak valid. Inferensi Foundry langsung dan host visual memerlukan validasi interaktif terpisah.
Inferensi Foundry langsung dan host visual memerlukan validasi interaktif terpisah.

## Pemecahan masalah

- Jika alat browser melaporkan Chromium tidak ada, jalankan
  `& $python -m playwright install chromium` di lingkungan yang sama.
- Jika HTTP gagal tersambung, jalankan server terlebih dahulu, periksa URL dan port,
  dan hentikan server lain yang menggunakan port tersebut.
- Jika `server/discover` kehabisan waktu, periksa versi Python yang dipilih dan lingkungan
  serta cari kesalahan server. Kehabisan waktu berarti discovery tidak
  selesai; jangan menganggapnya sebagai proses yang berhasil atau diam-diam menggunakan protokol yang lebih lama.
  Jika stdio tetap tidak tersedia, coba langkah
  [Streamable HTTP lokal](#use-streamable-http) sebagai gantinya.
- Jika `--model` melaporkan variabel lingkungan yang tidak ada, atur ketiga
  `AZURE_OPENAI_...` nilai yang dijelaskan di atas. Periksa akses deployment dan
  detail kesalahan penyedia, alih-alih menaruh kredensial di file kode sumber.

Kembali ke [Lab 2](../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan layanan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Meskipun kami berupaya untuk mencapai akurasi, harap diketahui bahwa terjemahan otomatis mungkin mengandung kesalahan atau ketidakakuratan. Dokumen asli dalam bahasa aslinya harus dianggap sebagai sumber yang sah. Untuk informasi penting, disarankan menggunakan terjemahan profesional oleh manusia. Kami tidak bertanggung jawab atas kesalahpahaman atau penafsiran yang keliru yang timbul dari penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->