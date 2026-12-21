# Streaming progres MCP melalui HTTP

Pelajaran ini ditujukan untuk [Spesifikasi MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Jalankan server dan klien HTTP lokal yang melaporkan progres selama pemanggilan alat.

## Yang akan Anda pelajari

Menerima notifikasi progres yang cakupannya per permintaan melalui Streamable HTTP.
Notifikasi ini terkait dengan permintaan alat yang memicunya.

## Prasyarat

Gunakan CPython **3.13.17** dan **mcp==2.3.0**.

## Siapkan dan jalankan

Dari direktori ini:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python server.py
```

Di macOS atau Linux, aktifkan dengan `source .venv/bin/activate`.
Di terminal kedua dengan lingkungan yang sama, jalankan `python client.py`.
Endpoint-nya adalah `http://127.0.0.1:8000/mcp`.
Harapkan laporan progres yang terus meningkat `1.0/3.0`, `2.0/3.0`, `3.0/3.0`, diikuti
nama file yang diproses dan pesan `hello`.

## Yang Anda pelajari

`process_files` mensimulasikan pekerjaan; kode ini tidak membaca file dari disk.
`ctx.report_progress` mengirim notifikasi sebagai Server-Sent Events (SSE) dalam
respons HTTP POST. Rute FastAPI biasa `/stream` bukan
implementasi MCP dan tidak digunakan di sini. Yang lama `welcome.html` tidak disajikan oleh
contoh ini.

Server ini bersifat stateless: setiap permintaan membawa konteks protokolnya sendiri. Server ini
hanya mengikat ke loopback (mesin lokal) serta memvalidasi header Host dan Origin
untuk membatasi alamat dan origin browser yang diterimanya.
Klien menggunakan discovery modern dan metadata per permintaan. Klien tidak mengirim
`initialize`, menggunakan header sesi, atau membuka aliran GET mandiri.
Jangan aktifkan `json_response=True` jika Anda memerlukan progres yang dialirkan.
Pelajaran lokal tanpa autentikasi ini bukan deployment internet; lanjutkan ke
pelajaran otorisasi sebelum mengekspos endpoint kepada pengguna lain.

Jalankan [pengujian Python bersama](../../../tests/python/README.md) dari
akar repositori. Pengujian ini memverifikasi progres HTTP nyata, header perutean, kesalahan
versi, dan nilai Host/Origin yang ditolak.

Pola sumber: [progres SDK](https://py.sdk.modelcontextprotocol.io/handlers/progress/)
dan [Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http).

## Pemecahan masalah

Jika klien tidak dapat terhubung, pastikan server masih berjalan di
terminal pertama dan port 8000 belum digunakan. Jika impor gagal,
aktifkan lingkungan tempat Anda memasang persyaratan.

## Periksa pemahaman Anda

Apakah `process_files` membaca file dari disk? Tidak. Kode ini menyimulasikan pekerjaan dan melaporkan
progres untuk nama yang diberikan.

## Ringkasan

Klien menerima progres yang cakupannya per permintaan saat server HTTP lokal berjalan.

## Apa selanjutnya

Lanjutkan dengan [MCP Inspector](../../../13-mcp-inspector/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan layanan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Meskipun kami berupaya untuk mencapai akurasi, harap diketahui bahwa terjemahan otomatis mungkin mengandung kesalahan atau ketidakakuratan. Dokumen asli dalam bahasa aslinya harus dianggap sebagai sumber yang sah. Untuk informasi penting, disarankan menggunakan terjemahan profesional oleh manusia. Kami tidak bertanggung jawab atas kesalahpahaman atau penafsiran yang keliru yang timbul dari penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->