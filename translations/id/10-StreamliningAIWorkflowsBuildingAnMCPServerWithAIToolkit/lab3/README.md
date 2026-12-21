# Lab 3: Bangun dan debug server cuaca

Publikasikan tool cuaca, resource, dan prompt bertipe dengan MCP SDK **2.3.0**,
lalu periksa perilakunya melalui stdio dan Streamable HTTP.
Pelajaran ini menargetkan [Spesifikasi MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
**Tingkat:** Menengah. **Durasi:** 45–90 menit, tidak termasuk penyiapan, pengunduhan,
dan penyediaan cloud.

## Tujuan pembelajaran

- Mendeklarasikan batasan input dan output tool terstruktur.
- Membedakan kesalahan eksekusi tool dari kesalahan protokol JSON-RPC.
- Mengekspos resource dan prompt bersama tool.
- Men-debug server dengan protokol terkini tanpa handshake lama.
- Menghubungkan host desktop yang kompatibel tanpa mengasumsikan adanya file Toolkit yang dihasilkan.

## Prasyarat

Selesaikan [Lab 2](../lab2/README.md). Gunakan CPython **3.13.17**, opsional
debugpy **1.8.22**, dan Inspector opsional **2.18.0** dengan Node.js **26.14.0 LTS**.
Semua perintah instalasi//jalankan tersedia di [README sampel cuaca](code/weather_mcp/README.md).

## Periksa server

Sebuah **tool MCP** menjalankan operasi, sebuah **resource** menyediakan data yang diidentifikasi oleh
URI, dan sebuah **prompt** adalah templat pesan yang dapat digunakan kembali. Skema menjelaskan
bidang dan batasan yang dapat diperiksa klien sebelum memanggil tool.

Buka [src/server.py](../../../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab3/code/weather_mcp/src/server.py).
`MCPServer` adalah kelas server tingkat tinggi di SDK 2.x; kelas ini menggantikan nama di 1.x
`FastMCP` nama. Fungsi `get_weather` menerima lokasi yang tidak kosong dan memiliki batasan panjang
serta mengembalikan model Pydantic. SDK `Weather` menghasilkan skema input dan output sekaligus, serta menghasilkan
skema output dan menghasilkan `structuredContent`.

Tool ini mengembalikan data pengajaran deterministik, bukan prakiraan acak.
Kolom `source` menyatakan bahwa hasilnya bukan cuaca terkini. Lokasi kosong atau hanya berisi spasi
menimbulkan kesalahan; kesalahan tidak dikembalikan sebagai string yang berhasil.

Resource `weather://guide` mendokumentasikan batasan ini. Prompt `weather_report`
meminta model untuk mengungkapkan batasan tersebut. Daftarkan dan panggil ketiga jenis kapabilitas
dengan Inspector; jangan samakan templat prompt dengan instruksi untuk menjalankan
tool secara otomatis.

## Jalankan dan hubungkan

Ikuti [penyiapan sampel](code/weather_mcp/README.md#install-and-run).
Titik masuk mendukung `stdio`, `http`dan `streamable-http` alias.
HTTP mendengarkan di `http://127.0.0.1:3001/mcp`dengan pemeriksaan Host eksplisit/Origin,
respons JSON, dan permintaan tanpa status.

Di Toolkit Agent Builder dengan protokol terkini, tambahkan endpoint ini sebagai server MCP Streamable HTTP khusus
dan pilih deployment model yang tersedia. Tanyakan:
`What does the Seattle weather fixture say, and is it a live forecast?`
Pastikan jawabannya mengungkapkan bahwa datanya sintetis.

Jika Anda tidak memiliki deployment yang disetujui, lewati Agent Builder dan gunakan
Inspector atau pengujian otomatis di bawah ini. Sampel ini tidak menyediakan
profil peluncuran Agent Builder otomatis.

## Debug dan verifikasi

Gunakan [penyiapan sumber Inspector dan perintah CLI](../inspector/README.md).
Temukan server, daftarkan tool/resource/dan prompt, panggil `get_weather`baca
`weather://guide`dan ambil `weather_report` dengan argumen lokasi.
Periksa konten tool terstruktur dan petunjuk cache yang tersedia. CLI Inspector
mungkin tidak menyertakan amplop wire `resultType: "complete"`.
Untuk Seattle, harapkan `temperature_c` 21, `condition` `Sunny`dan sebuah `source`
yang menunjukkan bahwa hasil tersebut adalah data contoh untuk pengajaran. Nilai yang sama bukan
prakiraan untuk kota mana pun.

Petunjuk [debug sampel](code/weather_mcp/README.md#debug-and-test)
menjalankan debugpy hanya di loopback. Tetapkan breakpoint di `get_weather`lalu hubungkan
VS Code dan panggil melalui klien Anda. Proses debugger yang dimulai bukan
bukti bahwa host visual telah terhubung.

Dari lingkungan validasi di root modul, jalankan:

```powershell
& $python -m pytest -q tests\test_protocol.py tests\test_tools.py
```

Ini adalah rute SDK yang sesungguhnya, bukan sekadar pemanggilan fungsi Python. Pengujian mencakup
metadata terkini dan header perutean, resource/prompt, input tidak valid,
kesalahan resource yang tidak ditemukan `-32602`serta permintaan HTTP independen tanpa
inisialisasi atau ID sesi.

## Periksa dan atasi masalah

Mengapa mengekspos tool sekaligus resource? Tool mengembalikan pengamatan terstruktur
untuk suatu lokasi; resource menjelaskan cara menafsirkannya. Prompt
adalah templat dan tidak memanggil tool dengan sendirinya. Lokasi kosong adalah
kesalahan, bukan prakiraan.

Jika port HTTP sedang digunakan atau Inspector tidak dapat terhubung, hentikan listener lain
dan periksa URL serta transport di
[panduan pemecahan masalah sampel](code/weather_mcp/README.md#troubleshooting).

Anda telah menjelajahi ketiga jenis kapabilitas beserta batasannya. Kembali ke
[pelajaran sebelumnya: Lab 2](../lab2/README.md), atau lanjutkan ke
[Lab 4: Otomatiskan alur kerja pengembangan](../lab4/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan layanan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Meskipun kami berupaya untuk mencapai akurasi, harap diketahui bahwa terjemahan otomatis mungkin mengandung kesalahan atau ketidakakuratan. Dokumen asli dalam bahasa aslinya harus dianggap sebagai sumber yang sah. Untuk informasi penting, disarankan menggunakan terjemahan profesional oleh manusia. Kami tidak bertanggung jawab atas kesalahpahaman atau penafsiran yang keliru yang timbul dari penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->