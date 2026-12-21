# Server MCP alur kerja GitHub

Pelajari otorisasi eksplisit untuk kloning Git dan peluncuran editor.
Pelajaran ini ditujukan untuk [Spesifikasi MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Gunakan CPython **3.13.17**, MCP SDK **2.3.0**, debugpy opsional **1.8.22**,
dan Inspector opsional **2.18.0**. Alat bantu pengajaran lokal ini bukan
layanan produksi terautentikasi.

Ini adalah pendamping yang dapat dijalankan untuk [Lab 4](../../README.md). Server menyediakan
dua alat, tetapi operator harus secara eksplisit mengotorisasi efek sampingnya.
Daftar izin adalah kumpulan URL repositori yang diizinkan operator.

## Instal dan jalankan

Dari direktori ini di PowerShell:

```powershell
python -m venv "$env:TEMP\mcp10-github"
$python = "$env:TEMP\mcp10-github\Scripts\python.exe"
& $python -m pip install --require-hashes -r requirements.lock
& $python .\src\__init__.py http
```

Endpoint-nya adalah `http://127.0.0.1:3001/mcp`. Untuk klien stdio, gunakan
interpreter yang sama dengan `src\__init__.py stdio`. Kedua alat langsung tercantum,
tetapi efek samping ditolak sampai operator mengonfigurasi izin.
Hentikan server HTTP dengan Ctrl+C setelah selesai.

Untuk uv, tetapkan `UV_PROJECT_ENVIRONMENT` ke jalur khusus yang singkat seperti
`$env:TEMP\mcp10-github-uv`. Untuk resolusi transitif yang sudah dikomit, jalankan
`uv sync --frozen --extra dev
--python 3.13.17`, lalu `uv run --frozen python src/__init__.py http`.
Lihat catatan penyiapan dan platform untuk [modul](../../../README.md#install-and-test-the-complete-module).

## Otorisasi alur kerja tertentu

Hentikan listener sebelum mengubah lingkungannya. Di terminal Anda sendiri,
pilih ruang kerja khusus yang sudah ada dan bukan checkout kurikulum.
Gunakan repositori GitHub HTTPS yang Anda berwenang baca:

```powershell
$env:MCP_WORKSPACE = "C:\mcp-workshop"
$env:MCP_ALLOWED_REPOSITORIES = "https://github.com/YOUR-OWNER/YOUR-REPOSITORY"
# Optional, only after approving desktop launches:
$env:MCP_ALLOW_EDITOR = "1"
$env:MCP_VSCODE_EXE = "C:\PATH-TO-TRUSTED-VSCODE\Code.exe"
& $python .\src\__init__.py http
```

Buat `C:\mcp-workshop` sendiri terlebih dahulu; server tidak akan memilih ruang kerja
untuk Anda. Di macOS//Linux, gunakan jalur absolut executable VS Code asli, bukan
pembungkus shell. Insiders menggunakan `MCP_VSCODE_INSIDERS_EXE` dan argumen
`use_insiders: true` alat.

| Alat | Argumen | Hasil terstruktur yang berhasil |
| --- | --- | --- |
| `git_clone_repo` | `repo_url`, `target_folder` | Folder dan URL |
| `open_in_vscode` | `folder_path`, `use_insiders` | Folder dan editor |

Gunakan URL yang persis tercantum dalam daftar izin dan folder target relatif baru untuk kloning.
Peluncuran editor menerima folder relatif yang sudah ada dan opsional `use_insiders`.
Beberapa URL repositori yang disetujui dapat dipisahkan dengan koma. Wildcard,
kredensial dalam URL, URL Git lokal, atau host sembarang tidak diterima.
Submodul tidak dikloning secara rekursif. Argumen folder harus mengarah sepenuhnya
di dalam ruang kerja. Jangan berikan akses tulis kepada pengguna lokal yang tidak tepercaya ke
ruang kerja tersebut: pemeriksaan jalur bukan sandbox terhadap perubahan sistem file secara bersamaan.

Uji penemuan dan perilaku penolakan terlebih dahulu dengan
[petunjuk Inspector bersama](../../../inspector/README.md). Kloning nyata
memerlukan persetujuan operator dan akses jaringan. Hasil alat yang mengonfirmasi peluncuran editor
tidak membuktikan bahwa GUI-nya dirender atau proyek tersebut tepercaya.
Tinjau kode yang dikloning dan gunakan Kepercayaan Ruang Kerja VS Code sebelum mengaktifkan ekstensi,
tugas, atau skrip proyek.

## Debug dan uji

Hentikan listener lalu jalankan di bawah debugpy:

```powershell
& $python -m debugpy --listen 127.0.0.1:5678 --wait-for-client `
    .\src\__init__.py http
```

Di VS Code, pilih lingkungan lalu sambungkan Python Debugger ke port 5678.
Hubungkan klien MCP secara terpisah; tidak ada profil peluncuran Toolkit otomatis.

Untuk menguji alat tanpa tindakan GitHub eksternal atau desktop, gunakan
[lingkungan validasi akar modul](../../../README.md#install-and-test-the-complete-module).
Dari direktori modul:

```powershell
& $python -m pytest -q tests\test_tools.py tests\test_protocol.py
```

Pengujian menggunakan repositori Git sementara, proses editor yang ditangkap, dan dispatch alat MCP
yang nyata. Pengujian tidak mengklon dari GitHub, mengubah checkout kurikulum,
atau meluncurkan editor sungguhan.

## Batas penerapan

HTTP mengikat ke loopback dengan Host yang persis/dan daftar izin Origin. Tetapkan `PORT` untuk mengubah
ini dan perbarui semua URL klien. Jangan publikasikan listener tanpa autentikasi.
Utamakan stdio untuk aplikasi desktop. Penggunaan produksi memerlukan kontrol
[otorisasi dan isolasi](../../../README.md#connect-and-deploy-safely)
yang dijelaskan dalam ikhtisar modul.

## Pemecahan masalah

- Jika kloning ditolak, periksa apakah URL persis cocok dengan entri di
  `MCP_ALLOWED_REPOSITORIES`, dan apakah `MCP_WORKSPACE` tersedia. Mulai ulang
  server setelah mengubah variabel lingkungan.
- Jika target sudah ada, pilih folder relatif lain. Setelah
  waktu habis, periksa target parsial sebelum mencoba lagi.
- Jika peluncuran editor ditolak, pastikan persetujuan Anda, `MCP_ALLOW_EDITOR`,
  jalur executable asli, dan folder yang sudah ada. Percobaan peluncuran
  bukan bukti bahwa jendela editor terbuka.
- Jika port 3001 sedang digunakan, hentikan listener lain atau tetapkan `PORT` dan perbarui
  URL klien.

Kembali ke [Lab 4](../../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan layanan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Meskipun kami berupaya untuk mencapai akurasi, harap diketahui bahwa terjemahan otomatis mungkin mengandung kesalahan atau ketidakakuratan. Dokumen asli dalam bahasa aslinya harus dianggap sebagai sumber yang sah. Untuk informasi penting, disarankan menggunakan terjemahan profesional oleh manusia. Kami tidak bertanggung jawab atas kesalahpahaman atau penafsiran yang keliru yang timbul dari penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->