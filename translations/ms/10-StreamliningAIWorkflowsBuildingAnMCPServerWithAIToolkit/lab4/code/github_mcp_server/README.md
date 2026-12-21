# Pelayan MCP aliran kerja GitHub

Pelajari kebenaran eksplisit untuk pengklonan Git dan pelancaran editor.
Pelajaran ini menyasarkan [spesifikasi MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Gunakan CPython **3.13.17**, MCP SDK **2.3.0**, debugpy pilihan **1.8.22**,
dan Inspector pilihan **2.18.0**. Alat pengajaran setempat ini bukan
perkhidmatan produksi yang disahkan.

Ini ialah bahan pendamping yang boleh dijalankan untuk [Lab 4](../../README.md). Pelayan ini menyediakan
dua alat, tetapi pengendali mesti memberikan kebenaran secara eksplisit untuk kesan sampingannya.
Senarai benarkan ialah himpunan URL repositori yang dibenarkan oleh pengendali.

## Pasang dan jalankan

Dari direktori ini dalam PowerShell:

```powershell
python -m venv "$env:TEMP\mcp10-github"
$python = "$env:TEMP\mcp10-github\Scripts\python.exe"
& $python -m pip install --require-hashes -r requirements.lock
& $python .\src\__init__.py http
```

Titik akhir ialah `http://127.0.0.1:3001/mcp`. Untuk klien stdio, gunakan
pentafsir yang sama dengan `src\__init__.py stdio`. Kedua-dua alat disenaraikan serta-merta,
tetapi kesan sampingan ditolak sehingga pengendali mengkonfigurasikan kebenaran.
Hentikan pelayan HTTP dengan Ctrl+C apabila selesai.

Untuk uv, tetapkan `UV_PROJECT_ENVIRONMENT` kepada laluan khusus yang pendek seperti
`$env:TEMP\mcp10-github-uv`. Untuk menggunakan penyelesaian transitif yang dikomitkan, jalankan
`uv sync --frozen --extra dev
--python 3.13.17`, kemudian `uv run --frozen python src/__init__.py http`.
Lihat nota persediaan dan platform untuk [modul](../../../README.md#install-and-test-the-complete-module).

## Benarkan aliran kerja tertentu

Hentikan listener sebelum menukar persekitarannya. Dalam terminal anda sendiri,
pilih ruang kerja khusus yang sedia ada dan bukan daftar keluar kurikulum.
Gunakan repositori GitHub HTTPS yang anda dibenarkan untuk membacanya:

```powershell
$env:MCP_WORKSPACE = "C:\mcp-workshop"
$env:MCP_ALLOWED_REPOSITORIES = "https://github.com/YOUR-OWNER/YOUR-REPOSITORY"
# Optional, only after approving desktop launches:
$env:MCP_ALLOW_EDITOR = "1"
$env:MCP_VSCODE_EXE = "C:\PATH-TO-TRUSTED-VSCODE\Code.exe"
& $python .\src\__init__.py http
```

Cipta `C:\mcp-workshop` sendiri terlebih dahulu; pelayan tidak akan memilih ruang kerja
untuk anda. Pada macOS/Linux, gunakan laluan mutlak asli ke boleh laku VS Code, bukan
pembalut shell. Insiders menggunakan `MCP_VSCODE_INSIDERS_EXE` dan
`use_insiders: true` argumen alat.

| Alat | Argumen | Hasil berstruktur yang berjaya |
| --- | --- | --- |
| `git_clone_repo` | `repo_url`, `target_folder` | Folder dan URL |
| `open_in_vscode` | `folder_path`, `use_insiders` | Folder dan editor |

Gunakan URL tepat yang tersenarai dalam senarai benarkan dan folder sasaran relatif yang baharu untuk pengklonan.
Pelancaran editor menerima folder relatif sedia ada dan pilihan `use_insiders`.
Beberapa URL repositori yang diluluskan boleh dipisahkan dengan koma. Kad bebas,
kelayakan dalam URL, URL Git setempat atau hos sewenang-wenangnya tidak diterima.
Submodul tidak diklon secara rekursif. Argumen folder mesti diselesaikan sepenuhnya
di dalam ruang kerja. Jangan berikan akses tulis kepada ruang kerja itu kepada pengguna setempat yang tidak dipercayai:
semakan laluan bukanlah kotak pasir untuk melindungi daripada perubahan sistem fail serentak.

Uji penemuan alat dan tingkah laku penolakan terlebih dahulu dengan
[arahan Inspector yang dikongsi](../../../inspector/README.md). Pengklonan sebenar
memerlukan kelulusan pengendali dan akses rangkaian. Hasil alat yang mengesahkan pelancaran editor
tidak membuktikan bahawa antara muka grafiknya dipaparkan atau projek itu boleh dipercayai.
Semak kod yang diklon dan gunakan Kepercayaan Ruang Kerja VS Code sebelum mendayakan sambungan,
tugas atau skrip projek.

## Nyahpepijat dan uji

Hentikan listener dan mulakannya di bawah debugpy:

```powershell
& $python -m debugpy --listen 127.0.0.1:5678 --wait-for-client `
    .\src\__init__.py http
```

Dalam VS Code, pilih persekitaran dan lampirkan Python Debugger pada port 5678.
Sambungkan klien MCP secara berasingan; tiada profil pelancaran Toolkit automatik.

Untuk menguji alat tanpa tindakan GitHub luaran atau tindakan desktop, gunakan
[persekitaran pengesahan akar modul](../../../README.md#install-and-test-the-complete-module).
Dari direktori modul:

```powershell
& $python -m pytest -q tests\test_tools.py tests\test_protocol.py
```

Ujian menggunakan repositori Git sementara, proses editor yang ditangkap dan penghantaran
alat MCP sebenar. Ujian ini tidak mengklon daripada GitHub, mengubah daftar keluar kurikulum
atau melancarkan editor sebenar.

## Sempadan penggunaan

HTTP terikat pada loopback dengan senarai benarkan Host yang tepat/dan Origin. Tetapkan `PORT` untuk menukarnya
dan kemas kini semua URL klien. Jangan terbitkan listener tanpa pengesahan.
Utamakan stdio untuk aplikasi desktop. Penggunaan produksi memerlukan kawalan
[kebenaran dan pengasingan](../../../README.md#connect-and-deploy-safely)
yang diterangkan dalam gambaran keseluruhan modul.

## Penyelesaian masalah

- Jika pengklonan ditolak, pastikan URL itu sepadan tepat dengan entri dalam
  `MCP_ALLOWED_REPOSITORIES`, dan bahawa `MCP_WORKSPACE` wujud. Mulakan semula
  pelayan selepas menukar pemboleh ubah persekitaran.
- Jika sasaran sudah wujud, pilih folder relatif yang lain. Selepas
  had masa tamat, periksa sasaran separa sebelum mencuba lagi.
- Jika pelancaran editor ditolak, sahkan kelulusan anda, `MCP_ALLOW_EDITOR`,
  laluan boleh laku asli dan folder sedia ada. Percubaan pelancaran
  tidak membuktikan bahawa tetingkap editor telah dibuka.
- Jika port 3001 sedang digunakan, hentikan listener yang lain atau tetapkan `PORT` dan kemas kini URL
  klien.

Kembali ke [Lab 4](../../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan perkhidmatan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Walaupun kami berusaha untuk ketepatan, sila ambil maklum bahawa terjemahan automatik mungkin mengandungi kesilapan atau ketidaktepatan. Dokumen asal dalam bahasa asalnya harus dianggap sebagai sumber yang sahih. Untuk maklumat penting, terjemahan oleh manusia profesional adalah disyorkan. Kami tidak bertanggungjawab terhadap sebarang salah faham atau salah tafsir yang timbul daripada penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->