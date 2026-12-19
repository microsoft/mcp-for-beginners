# Pelayan MCP Cuaca

Pelajari alat, sumber dan prompt bertip.
Pelajaran ini menyasarkan [Spesifikasi MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Gunakan CPython **3.13.17**, MCP SDK **2.3.0**, debugpy pilihan **1.8.22**,
dan Inspector pilihan **2.18.0**. Data cuaca ialah data contoh yang deterministik,
bukan ramalan langsung; akaun cuaca luaran tidak diperlukan.

Ini ialah bahan pendamping yang boleh dijalankan untuk [Makmal 3](../../README.md). Alat melaksanakan
carian cuaca, sumber menerangkan data contoh dan prompt membekalkan
permintaan boleh guna semula kepada model.

## Pasang dan jalankan

Dari direktori ini dalam PowerShell:

```powershell
python -m venv "$env:TEMP\mcp10-weather"
$python = "$env:TEMP\mcp10-weather\Scripts\python.exe"
& $python -m pip install --require-hashes -r requirements.lock
& $python .\src\__init__.py http
```

Biarkan pelayan terus berjalan. Titik akhir ialah `http://127.0.0.1:3001/mcp`.
Sebagai ganti, untuk stdio, jalankan `& $python .\src\__init__.py stdio` melalui klien MCP
; stdout dikhaskan untuk mesej protokol. Hentikan pelayan HTTP dengan
Ctrl+C apabila selesai.

Untuk uv, tetapkan `UV_PROJECT_ENVIRONMENT` kepada laluan khusus yang pendek seperti
`$env:TEMP\mcp10-weather-uv`. Untuk menggunakan penyelesaian transitif yang dikomitkan, jalankan
`uv sync --frozen --extra dev
--python 3.13.17`, kemudian `uv run --frozen python src/__init__.py http`.
Lihat nota persediaan dan platform [modul](../../../README.md#install-and-test-the-complete-module).

## Cuba semua keupayaan

Ikuti persediaan Inspector [yang dikongsi](../../../inspector/README.md) dan bukannya
memasang himpunan kebergantungan Inspector 2.0 yang lama. Ia pilihan dan bukan
sebahagian daripada kebergantungan masa jalan pelayan.

| Operasi | Input | Hasil yang dijangka |
| --- | --- | --- |
| `server/discover` | Tiada argumen | Termasuk `2026-07-28` serta identiti pelayan |
| `tools/list` | Tiada argumen | `get_weather` dengan skema input dan output |
| `tools/call` | `get_weather`, Seattle | `temperature_c: 21`, `condition: Sunny`, dan sumber data sintetik |
| `resources/read` | `weather://guide` | Menerangkan data contoh |
| `prompts/get` | `weather_report`, Seattle | Amaran tentang data sintetik |

Senaraikan sumber dan prompt sebelum membacanya. Lokasi kosong menghasilkan
hasil alat dengan `isError: true`; sumber yang tiada menggunakan ralat JSON-RPC
`-32602`. SDK menyediakan yang diperlukan `resultType`, metadata identiti dan
petunjuk cache tanpa pensirian protokol tersuai.

Untuk Agent Builder, tambahkan titik akhir Streamable HTTP tempatan secara manual dan
pilih deployment yang tersedia untuk anda sendiri. Tiada konfigurasi `.aitk` atau sambungan automatik
disediakan. Ejen yang dihoskan awan tidak dapat mengakses pelayan loopback anda.

## Nyahpepijat dan uji

Hentikan listener sedia ada, pilih persekitaran ini dalam VS Code dan mulakan:

```powershell
& $python -m debugpy --listen 127.0.0.1:5678 --wait-for-client `
    .\src\__init__.py http
```

Lampirkan Python Debugger pada `127.0.0.1:5678`, tetapkan titik henti dalam `get_weather`,
dan sambungkan Inspector secara berasingan. Tiada profil pelancaran gabungan
yang diprakonfigurasi. Untuk pengesahan automatik, pasang persekitaran ujian
[akar modul](../../../README.md#install-and-test-the-complete-module),
kemudian jalankan dari direktori modul:

```powershell
& $python -m pytest -q tests\test_protocol.py tests\test_tools.py
```

Ujian meliputi alat cuaca, sumber dan prompt melalui SDK sebenar.
Penyahpepijatan visual dan sambungan Agent Builder memerlukan pemeriksaan interaktif.

## Konfigurasikan HTTP dengan selamat

Tetapkan `PORT` sebelum memulakan untuk memilih port lain, dan kemas kini URL klien.
Pelayan hanya menerima Host loopback yang sepadan/dan Origin. Ia tidak mempunyai
pengesahan: jangan terbitkannya melalui terowong atau ikatkannya kepada alamat awam.
Untuk kebenaran produksi, TLS, pengasingan dan keizinan setiap pengguna, lihat
sempadan [deployment](../../../README.md#connect-and-deploy-safely).

## Penyelesaian masalah

- Jika listener tidak dapat dimulakan kerana port 3001 sedang digunakan, hentikan
  pelayan lain atau tetapkan `PORT` dan kemas kini URL klien anda.
- Jika Inspector tidak dapat bersambung, pastikan pelayan sedang berjalan dan anda
  memilih HTTP untuk URL loopback atau stdio untuk arahan Python.
- Jika alat melaporkan lokasi tidak sah, berikan rentetan bukan kosong yang panjangnya tidak melebihi
  120 aksara. Sumber yang tiada ialah ralat protokol, bukannya data cuaca.

Kembali ke [Makmal 3](../../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan perkhidmatan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Walaupun kami berusaha untuk ketepatan, sila ambil maklum bahawa terjemahan automatik mungkin mengandungi kesilapan atau ketidaktepatan. Dokumen asal dalam bahasa asalnya harus dianggap sebagai sumber yang sahih. Untuk maklumat penting, terjemahan oleh manusia profesional adalah disyorkan. Kami tidak bertanggungjawab terhadap sebarang salah faham atau salah tafsir yang timbul daripada penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->