# Contoh ejen pelayar

Gunakan CPython **3.13.17**, MCP SDK **2.3.0**, Playwright **1.65.2**,
OpenAI SDK **3.59.0**, dan debugpy secara pilihan **1.8.22**.
Pengajaran ini menyasarkan [Spesifikasi MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Pelayan membungkus Playwright secara langsung dan bukannya memulakan pelayan luaran yang tidak dipinkan
MCP.

Ini ialah bahan iringan yang boleh dijalankan untuk [Makmal 2](../README.md). Ia memulakan pelayan MCP
untuk halaman yang disertakan dan klien yang memanggil satu-satunya alat baca sahaja.
Pasang Python 3.13.17 sebelum menjalankan arahan di bawah.

## Pasang dan jalankan

Dari direktori ini dalam PowerShell:

```powershell
python -m venv "$env:TEMP\mcp10-browser"
$python = "$env:TEMP\mcp10-browser\Scripts\python.exe"
& $python -m pip install --require-hashes -r requirements.lock
& $python -m playwright install chromium
& $python .\agent.py
```

Tetapan lalai tanpa kelayakan menggunakan stdio. Ia secara jelas menemui pelayan,
mencetak protokol `2026-07-28`, dan memulangkan ringkasan halaman yang mengandungi tajuk
`MCP browser lesson` serta tiga tajuk bahagian. Chromium menavigasi
`https://lesson.invalid/`, tetapi Playwright memenuhi permintaan itu daripada
`lesson.html`; semua permintaan rangkaian yang lain dibatalkan.

Untuk uv, tetapkan `UV_PROJECT_ENVIRONMENT` kepada laluan khusus yang lebih pendek
`$env:TEMP\mcp10-browser-uv` sebelum penyegerakan. Jalankan arahan ini:

```powershell
$env:UV_PROJECT_ENVIRONMENT = "$env:TEMP\mcp10-browser-uv"
uv sync --frozen --extra dev --python 3.13.17
uv run --frozen python -m playwright install chromium
uv run --frozen python agent.py
```

Lihat
[nota persediaan dan platform modul](../../README.md#install-and-test-the-complete-module).

## Gunakan Streamable HTTP

Dalam satu terminal, kembali ke direktori contoh ini dan tetapkan `$python` kepada
pentafsir bagi persekitaran yang anda cipta. Untuk pip:

```powershell
$python = "$env:TEMP\mcp10-browser\Scripts\python.exe"
```

Untuk uv, tetapkan persekitaran projek kepada laluan yang sama seperti yang anda gunakan untuk `uv sync`:

```powershell
$env:UV_PROJECT_ENVIRONMENT = "$env:TEMP\mcp10-browser-uv"
$python = "$env:UV_PROJECT_ENVIRONMENT\Scripts\python.exe"
```

Mulakan pelayan:

```powershell
& $python .\browser_server.py http
```

Dalam terminal kedua, kembali ke direktori contoh ini dan tetapkan `$python` kepada
pentafsir bagi persekitaran yang anda cipta. Untuk pip:

```powershell
$python = "$env:TEMP\mcp10-browser\Scripts\python.exe"
```

Untuk uv, tetapkan persekitaran projek kepada laluan yang sama seperti yang anda gunakan untuk `uv sync`:

```powershell
$env:UV_PROJECT_ENVIRONMENT = "$env:TEMP\mcp10-browser-uv"
$python = "$env:UV_PROJECT_ENVIRONMENT\Scripts\python.exe"
```

Kemudian mulakan klien dengan salah satu persekitaran:

```powershell
& $python .\agent.py --url http://127.0.0.1:3001/mcp
```

`PORT` mengubah pendengar dan senarai dibenarkan Host/serta Origin secara serentak. Kemas kini
URL klien juga. Pelayan hanya mengikat pada gelung balik; jangan dedahkan pelayan pengajaran ini yang tidak memerlukan pengesahan kepada umum.
Hentikannya dengan Ctrl+C apabila selesai.

## Inferens Microsoft Foundry pilihan

Gunakan deployment sedia ada yang menyokong alat. Titik akhir mestilah URL asas sumber HTTPS,
bukannya URL projek atau URL yang sudah berakhir dengan `/openai/v1/`.
Tetapkan kelayakan dalam terminal anda atau pengurus rahsia yang diluluskan, jangan sekali-kali dalam kod sumber
kawalan. Contohnya:

```powershell
$env:AZURE_OPENAI_ENDPOINT = "https://YOUR-RESOURCE.openai.azure.com"
$env:AZURE_OPENAI_DEPLOYMENT = "YOUR-DEPLOYMENT-NAME"
# Set AZURE_OPENAI_API_KEY through your approved secret-injection mechanism.
$question = "Inspect the lesson page and summarize its headings."
& $python .\agent.py --model --question $question
```

Ini mengaktifkan inferens berbayar. Klien memanggil API
[v1 chat-completions](https://learn.microsoft.com/azure/foundry/openai/api-version-lifecycle)
dengan nama deployment anda, panggilan tak segerak, tanpa percubaan semula inferens automatik,
dan gelung alat yang terhad. Ia tidak menggunakan MCP Sampling atau titik akhir GitHub Models yang telah ditamatkan
. Laporkan ralat penyedia dan bukannya menggantikan kelayakan yang tiada
atau deployment yang tidak tersedia dengan model yang dikodkan keras.

## Periksa, nyahpepijat dan uji

Gunakan [arahan Inspector yang dikongsi](../../inspector/README.md) dengan
`browser_server.py stdio` atau titik akhir HTTP. Panggil `inspect_lesson_page`
dengan `{}`. Chromium yang tiada akan menghasilkan ralat alat: jalankan arahan pemasangan pelayar
dan bukannya menganggap pelayar sistem serasi.

Untuk titik henti Python, pilih persekitaran maya ini dalam VS Code dan
lancarkan skrip melalui Python Debugger, atau jalankan:

```powershell
& $python -m debugpy --listen 127.0.0.1:5678 --wait-for-client `
    .\browser_server.py http
```

Sambungkan penyahpepijat ke port 5678 dan sambungkan klien secara berasingan.
Tiada profil nyahpepijat Toolkit yang diprakonfigurasi disertakan.

Untuk semua ujian, cipta [persekitaran pengesahan akar modul](../../README.md#install-and-test-the-complete-module),
kemudian jalankan dari direktori modul:

```powershell
& $python -m pytest -q tests
```

Ini merangkumi pelaksanaan pelayar sebenar, penemuan stdio moden/serta HTTP dan metadata wayar
, mesej alat penyedia bertip, dan panggilan penyedia yang tidak sah. Inferens Foundry langsung
dan hos visual memerlukan pengesahan interaktif yang berasingan.

## Penyelesaian masalah

- Jika alat pelayar melaporkan bahawa Chromium tiada, jalankan
  `& $python -m playwright install chromium` dalam persekitaran yang sama.
- Jika HTTP gagal disambungkan, mulakan pelayan dahulu, periksa URL dan port,
  dan hentikan mana-mana pelayan lain yang menggunakan port itu.
- Jika `server/discover` tamat masa, periksa versi Python yang dipilih dan
  persekitaran, serta semak ralat pelayan. Tamat masa bermakna penemuan belum
  selesai; jangan anggap ia sebagai pelaksanaan yang berjaya atau gunakan protokol
  lama secara senyap. Jika stdio masih tidak tersedia, cuba langkah
  [Streamable HTTP setempat](#use-streamable-http) sebagai ganti.
- Jika `--model` melaporkan pemboleh ubah persekitaran yang tiada, tetapkan tiga
  `AZURE_OPENAI_...` nilai yang diterangkan di atas. Semak akses deployment dan
  butiran ralat penyedia, bukannya meletakkan kelayakan dalam fail kod sumber.

Kembali ke [Makmal 2](../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan perkhidmatan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Walaupun kami berusaha untuk ketepatan, sila ambil maklum bahawa terjemahan automatik mungkin mengandungi kesilapan atau ketidaktepatan. Dokumen asal dalam bahasa asalnya harus dianggap sebagai sumber yang sahih. Untuk maklumat penting, terjemahan oleh manusia profesional adalah disyorkan. Kami tidak bertanggungjawab terhadap sebarang salah faham atau salah tafsir yang timbul daripada penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->