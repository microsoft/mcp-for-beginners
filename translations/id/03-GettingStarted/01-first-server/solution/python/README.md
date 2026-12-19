# Server MCP pertama dengan Python

Pelajaran ini menargetkan [Spesifikasi MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Buat server lokal yang menyediakan alat aritmetika dan sumber daya sapaan.
Server menggunakan input dan output standar (stdio) untuk bertukar pesan
JSON-RPC dengan klien.

## Yang akan Anda pelajari

Jalankan server stdio dan hubungkan klien ke alat serta sumber dayanya.

## Prasyarat

Gunakan CPython **3.13.17** dan SDK resmi Python **mcp==2.3.0**.

## Penyiapan dan menjalankan

Dari direktori ini, buat dan aktifkan lingkungan virtual:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python server.py
```

Di macOS atau Linux, aktifkan dengan `source .venv/bin/activate` sebagai gantinya.
Server menunggu JSON-RPC melalui stdin; terminal yang tidak melakukan apa-apa memang diharapkan.
Tekan Ctrl+C untuk menghentikannya. Untuk mencoba klien contoh, buka terminal kedua,
aktifkan lingkungan virtual yang sama, lalu jalankan dari direktori ini:

```sh
python ../../../02-client/client_example_python.py
```

Klien memulai servernya sendiri, menemukannya, memanggil `add` dan `subtract`,
serta membaca `greeting://World`. Hasilnya mencakup keluaran `8` dan `6` serta
sapaan `Hello, World!`. Jalur server ditentukan secara terpisah dari
direktori kerja Anda. Hentikan server pertama secara terpisah setelah selesai.

## Yang Anda pelajari

`MCPServer` menurunkan skema alat dari petunjuk tipe dan mendaftarkan template sumber daya dinamis
Template sumber daya. Skema menjelaskan masukan yang diharapkan oleh sebuah alat; template sumber daya
menyertakan variabel, seperti `{name}` di `greeting://{name}`. Petunjuk tipe
seperti `a: int`, menyatakan tipe nilai Python yang diharapkan. SDK menangani
penemuan, metadata permintaan (informasi yang menyertai permintaan), dan kesalahan.
Tidak diperlukan adaptor aliran protokol khusus atau jabat tangan inisialisasi.

Dari root repositori, ikuti
[petunjuk pengujian Python bersama](../../../tests/python/README.md).
Petunjuk tersebut menguji server stdio yang sebenarnya, kedua alat, template sumber daya,
argumen tidak valid, daftar deterministik, petunjuk cache, dan versi yang tidak didukung.

Pola sumber: [langkah awal SDK resmi](https://py.sdk.modelcontextprotocol.io/get-started/first-steps/).

## Pemecahan masalah

Jika klien tidak dapat mengimpor `mcp`, aktifkan lingkungan tempat Anda memasang
persyaratan. Jika server tampak tidak aktif, itu memang diharapkan sampai klien
mengirim permintaan melalui stdio.

## Uji pemahaman Anda

Apakah klien contoh memerlukan server yang Anda jalankan di terminal pertama?
Tidak. Klien memulai proses servernya sendiri.

## Ringkasan

Server menyediakan alat aritmetika dan sumber daya sapaan melalui stdio.

## Selanjutnya

Lanjutkan dengan [klien pertama Anda](../../../02-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan layanan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Meskipun kami berupaya untuk mencapai akurasi, harap diketahui bahwa terjemahan otomatis mungkin mengandung kesalahan atau ketidakakuratan. Dokumen asli dalam bahasa aslinya harus dianggap sebagai sumber yang sah. Untuk informasi penting, disarankan menggunakan terjemahan profesional oleh manusia. Kami tidak bertanggung jawab atas kesalahpahaman atau penafsiran yang keliru yang timbul dari penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->