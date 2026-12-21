# Server stdio Python tingkat rendah

Pelajaran ini menargetkan [spesifikasi MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Pelajari server yang menangani permintaan tool MCP melalui input dan output standar.
Host menjalankan server sebagai subproses dan bertukar pesan JSON-RPC
(permintaan dan respons terstruktur) melalui aliran tersebut.

## Yang akan Anda pelajari

Gunakan handler tingkat rendah untuk mencantumkan tool dan memvalidasi pemanggilan.

## Prasyarat

Gunakan CPython **3.13.17** dan **mcp==2.3.0**.

## Menyiapkan dan menjalankan

Dari direktori ini:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python server.py
```

Di macOS atau Linux, aktifkan dengan `source .venv/bin/activate`.
Server menunggu di stdin. Hubungkan host MCP modern menggunakan
executable Python dari lingkungan ini dan jalur absolut ke `server.py`.
Simpan keluaran diagnostik di stderr: stdout hanya berisi JSON-RPC.
Server mencatat nama dan angka yang diberikan ke stderr. Gunakan nilai contoh yang tidak sensitif
dan tinjau log sebelum membagikannya.

## Yang akan Anda pelajari

API tingkat rendah `Server` menerima `on_list_tools` dan `on_call_tool` handler,
bukan dekorator lama. API ini menyediakan `add`, `multiply`, `get_greeting`, dan
`get_server_info`Tidak seperti `MCPServer`, handler tingkat rendah harus memvalidasi
argumen; contoh ini memvalidasi setiap pemanggilan terhadap JSON Schema yang diiklankan.
Skema tersebut menjelaskan nama dan tipe argumen yang diharapkan.
Argumen yang tidak valid dan tool yang tidak dikenal menghasilkan hasil kesalahan yang eksplisit.
Misalnya, memanggil `add` dengan `{"a": 5, "b": 3}` menghasilkan teks `8`.

Jalankan [pengujian Python bersama](../../../tests/python/README.md) dari
root repositori. Pengujian tersebut menemukan subproses yang sebenarnya, memanggil setiap tool, dan
memeriksa metadata hasil modern serta kesalahan versi yang tidak didukung.

Pola sumber: [panduan server tingkat rendah resmi](https://py.sdk.modelcontextprotocol.io/advanced/low-level-server/).

## Coba server

Setelah menginstal persyaratan pengujian bersama, jalankan ini dari root
repositori dalam lingkungan Python yang sama:

```sh
python -m pytest -q 03-GettingStarted/tests/python/test_protocol.py -k 05-stdio-server
```

Pengujian yang dipilih seharusnya lulus. Pengujian tersebut menjalankan subproses servernya sendiri, jadi
hentikan server di terminal pertama setelah selesai.

## Pemecahan masalah

Jika impor gagal, aktifkan lingkungan yang berisi contoh dan persyaratan
pengujian bersama. Jika penemuan waktu habis di Windows, coba atur
`PYTHONUNBUFFERED=1` di terminal pengujian sebelum menjalankan ulang perintah.
Di PowerShell, atur dengan `$env:PYTHONUNBUFFERED = "1"`.

## Periksa pemahaman Anda

Apa yang harus dilakukan handler tingkat rendah ini terhadap argumen tool? Validasi argumen terhadap
skema yang diiklankan sebelum menjalankan tool.

## Ringkasan

Server memvalidasi masukan tool dan bertukar pesan MCP melalui stdio.

## Berikutnya

Lanjutkan dengan [Streamable HTTP](../../../06-http-streaming/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan layanan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Meskipun kami berupaya untuk mencapai akurasi, harap diketahui bahwa terjemahan otomatis mungkin mengandung kesalahan atau ketidakakuratan. Dokumen asli dalam bahasa aslinya harus dianggap sebagai sumber yang sah. Untuk informasi penting, disarankan menggunakan terjemahan profesional oleh manusia. Kami tidak bertanggung jawab atas kesalahpahaman atau penafsiran yang keliru yang timbul dari penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->