# Server MCP Weather

Pelajari alat, sumber daya, dan prompt bertipe.
Pelajaran ini menargetkan [spesifikasi MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Gunakan CPython **3.13.17**, SDK MCP **2.3.0**, debugpy opsional **1.8.22**,
dan Inspector opsional **2.18.0**. Data cuaca merupakan fixture deterministik,
bukan prakiraan langsung; akun cuaca eksternal tidak diperlukan.

Ini adalah pendamping yang dapat dijalankan untuk [Lab 3](../../README.md). Sebuah alat menjalankan
pencarian cuaca, sebuah sumber daya menjelaskan fixture, dan sebuah prompt menyediakan
permintaan yang dapat digunakan kembali untuk model.

## Instal dan jalankan

Dari direktori ini di PowerShell:

```powershell
python -m venv "$env:TEMP\mcp10-weather"
$python = "$env:TEMP\mcp10-weather\Scripts\python.exe"
& $python -m pip install --require-hashes -r requirements.lock
& $python .\src\__init__.py http
```

Biarkan server tetap berjalan. Endpoint-nya adalah `http://127.0.0.1:3001/mcp`.
Untuk menggunakan stdio, jalankan `& $python .\src\__init__.py stdio` melalui klien MCP; stdout hanya digunakan untuk pesan protokol. Hentikan
server HTTP dengan
Ctrl+C setelah selesai.

Untuk uv, atur `UV_PROJECT_ENVIRONMENT` ke jalur khusus yang pendek seperti
`$env:TEMP\mcp10-weather-uv`. Untuk menggunakan resolusi dependensi transitif yang disertakan, jalankan
`uv sync --frozen --extra dev
--python 3.13.17`, lalu `uv run --frozen python src/__init__.py http`.
Lihat [catatan penyiapan dan platform modul](../../../README.md#install-and-test-the-complete-module).

## Gunakan semua kapabilitas

Ikuti [penyiapan Inspector bersama](../../../inspector/README.md) alih-alih
menginstal bundel dependensi Inspector 2.0 yang lama. Inspector bersifat opsional dan bukan
bagian dari dependensi runtime server.

| Operasi | Input | Hasil yang diharapkan |
| --- | --- | --- |
| `server/discover` | Tanpa argumen | Menyertakan `2026-07-28` dan identitas server |
| `tools/list` | Tanpa argumen | `get_weather` dengan skema input dan output |
| `tools/call` | `get_weather`, Seattle | `temperature_c: 21`, `condition: Sunny`, dan sumber data sintetis |
| `resources/read` | `weather://guide` | Menjelaskan data fixture |
| `prompts/get` | `weather_report`, Seattle | Peringatan tentang data sintetis |

Daftarkan sumber daya dan prompt sebelum membacanya. Lokasi kosong menghasilkan
hasil alat dengan `isError: true`; sumber daya yang tidak ditemukan menggunakan kesalahan JSON-RPC
`-32602`. SDK menyediakan `resultType`yang diwajibkan, metadata identitas, dan
petunjuk cache tanpa serialisasi protokol khusus.

Untuk Agent Builder, tambahkan endpoint HTTP Streamable lokal secara manual dan
pilih deployment yang tersedia milik Anda sendiri. Tidak ada `.aitk` konfigurasi atau koneksi otomatis yang
disediakan. Agen yang dihosting di cloud tidak dapat mengakses server loopback Anda.

## Debug dan uji

Hentikan listener yang ada, pilih lingkungan ini di VS Code, lalu mulai:

```powershell
& $python -m debugpy --listen 127.0.0.1:5678 --wait-for-client `
    .\src\__init__.py http
```

Lampirkan Python Debugger ke `127.0.0.1:5678`, atur breakpoint di `get_weather`,
dan hubungkan Inspector secara terpisah. Tidak ada profil peluncuran gabungan
yang telah dikonfigurasi sebelumnya. Untuk validasi otomatis, instal lingkungan pengujian
[di akar modul](../../../README.md#install-and-test-the-complete-module),
lalu jalankan dari direktori modul:

```powershell
& $python -m pytest -q tests\test_protocol.py tests\test_tools.py
```

Pengujian mencakup alat cuaca, sumber daya, dan prompt melalui SDK yang sebenarnya.
Debug visual dan koneksi Agent Builder memerlukan pemeriksaan interaktif.

## Konfigurasikan HTTP dengan aman

Atur `PORT` sebelum startup untuk memilih port lain, lalu perbarui URL klien.
Server hanya menerima Host loopback yang sesuai/dan Origin. Server ini tidak memiliki
autentikasi: jangan publikasikan melalui tunnel atau ikat ke alamat publik.
Untuk otorisasi, TLS, isolasi, dan izin per pengguna di lingkungan produksi, lihat
batasan [deployment](../../../README.md#connect-and-deploy-safely).

## Pemecahan masalah

- Jika listener tidak dapat dimulai karena port 3001 sedang digunakan, hentikan
  server lain atau atur `PORT` dan perbarui URL klien Anda.
- Jika Inspector tidak dapat terhubung, periksa apakah server berjalan dan apakah Anda
  memilih HTTP untuk URL loopback atau stdio untuk perintah Python.
- Jika alat melaporkan lokasi yang tidak valid, berikan string yang tidak kosong dengan panjang paling banyak
  120 karakter. Sumber daya yang tidak ditemukan adalah kesalahan protokol, bukan data cuaca.

Kembali ke [Lab 3](../../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan layanan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Meskipun kami berupaya untuk mencapai akurasi, harap diketahui bahwa terjemahan otomatis mungkin mengandung kesalahan atau ketidakakuratan. Dokumen asli dalam bahasa aslinya harus dianggap sebagai sumber yang sah. Untuk informasi penting, disarankan menggunakan terjemahan profesional oleh manusia. Kami tidak bertanggung jawab atas kesalahpahaman atau penafsiran yang keliru yang timbul dari penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->