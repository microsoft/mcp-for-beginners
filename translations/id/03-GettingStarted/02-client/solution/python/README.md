# Klien MCP Python

Pelajaran ini menargetkan [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Jalankan klien yang memulai dan berkomunikasi dengan server MCP lokal.

## Yang Akan Anda Pelajari

Temukan kemampuan server, baca sumber daya, dan panggil alat.

## Prasyarat

Gunakan CPython **3.13.17** dan **mcp==2.3.0**.

## Siapkan dan jalankan

Dari direktori ini:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python client.py
```

Di macOS atau Linux, aktifkan dengan `source .venv/bin/activate`.
Klien diluncurkan `server.py` melalui stdio dengan `sys.executable`, menemukan
server, mencantumkan alat dan sumber daya, membaca `greeting://World`, dan memanggil
`add(1, 7)`. Hasil alat adalah `{"result": 8}`.
Stdio berarti proses bertukar pesan melalui input dan output standar;
`sys.executable` mengidentifikasi interpreter Python yang menjalankan klien.

## Apa yang Anda pelajari

`Client(..., mode="2026-07-28")` mencegah fallback otomatis ke versi lawas dari
handshake (pertukaran negosiasi protokol awal). Mode yang dipatok menyimpan sebuah
hasil penemuan sintetis: nilai yang dihasilkan
secara lokal, bukan diterima dari server. Akibatnya,
`session.discover()` dapat memberikan hasil tanpa menghubungi server. Klien
secara eksplisit menggunakan `send_discover("2026-07-28")`, memvalidasi `DiscoverResult`, dan
menggunakan hasil yang dikembalikan untuk permintaan berikutnya.
Objek hasil bertipe menyediakan `.tools`, `.resources`, dan `.resource_templates`;
objek tersebut bukan daftar biasa.

Dari root repositori, jalankan
[pengujian Python bersama](../../../tests/python/README.md).
Pengujian tersebut juga menjalankan klien dari direktori kerja yang berbeda.

Untuk latihan pencarian kode lokal opsional, lihat
[pencarian kode melalui stdio](./code-lookup/README.md). Ini mengeksplorasi perbedaan
antara memilih folder, izin proses, dan paparan data model.

Pola sumber: [transport klien SDK resmi](https://py.sdk.modelcontextprotocol.io/client/transports/).

## Pemecahan Masalah

Jika klien tidak dapat mengimpor `mcp`, aktifkan lingkungan tempat Anda memasang
persyaratan. Jika penemuan gagal, periksa keluaran kesalahan dan pastikan
file klien dan server ada di direktori solusi ini.

## Periksa pemahaman Anda

Mengapa klien ini mengirim permintaan discovery secara eksplisit? Mode pinned saja dapat
mengembalikan hasil sintetis yang di-cache alih-alih menghubungi server.

## Ringkasan

Klien memulai server, menemukan kapabilitasnya, dan memanggil sebuah alat.

## Apa selanjutnya

Lanjutkan dengan [pelajaran klien LLM](../../../03-llm-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan layanan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Meskipun kami berupaya untuk mencapai akurasi, harap diketahui bahwa terjemahan otomatis mungkin mengandung kesalahan atau ketidakakuratan. Dokumen asli dalam bahasa aslinya harus dianggap sebagai sumber yang sah. Untuk informasi penting, disarankan menggunakan terjemahan profesional oleh manusia. Kami tidak bertanggung jawab atas kesalahpahaman atau penafsiran yang keliru yang timbul dari penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->