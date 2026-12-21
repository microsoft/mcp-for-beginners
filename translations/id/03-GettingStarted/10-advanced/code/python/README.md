# Daftarkan alat Python dengan skema

Pelajaran ini mengikuti [spesifikasi MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Jalankan server Python tingkat rendah yang menjelaskan dan memvalidasi argumen alat.
Skema menjelaskan nama dan tipe argumen yang diharapkan.

## Yang akan dipelajari

Daftarkan alat dengan skema dan panggil alat tersebut dari klien MCP.

## Prasyarat

Gunakan CPython **3.13.17** dan **mcp==2.3.0**.

## Penyiapan dan menjalankan

Dari direktori ini:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python client.py
```

Di macOS atau Linux, aktifkan dengan `source .venv/bin/activate`.
Klien menjalankan server stdio tingkat rendah dan memanggil `add(5, 3)`.
Output mencantumkan `add` alat dan konten hasil berisi `8.0`.

## Yang dipelajari

`tools/schema.py` menentukan model input menggunakan Pydantic, sebuah pustaka
validasi data Python;
`tools/add.py` memasangkan skema dengan penanganannya. Server mengiklankan skema
lengkap `model_json_schema()` alih-alih menyusun ulang skema yang kehilangan informasi secara manual.
Ini mendaftarkan handler SDK `on_*` dan mengembalikan kesalahan alat untuk input yang tidak valid.

Jalankan [pengujian Python bersama](../../../tests/python/README.md) dari
akar repositori. Pengujian ini memverifikasi penemuan, pemanggilan yang valid dan tidak valid, kestabilan daftar
serta eksekusi klien di luar direktori ini.

Pola sumber: [panduan server tingkat rendah resmi](https://py.sdk.modelcontextprotocol.io/advanced/low-level-server/).

## Pemecahan masalah

Jika Python tidak dapat mengimpor `mcp` atau `pydantic`, aktifkan lingkungan virtual dan
jalankan ulang `python -m pip install -r requirements.txt` dari direktori ini.

## Uji pemahaman Anda

Mengapa menyediakan skema input lengkap? Skema ini memberi tahu klien argumen apa yang dapat diterima alat
dan mendukung validasi.

## Ringkasan

Server memvalidasi argumen alat berdasarkan skema dan menangani setiap pemanggilan.

## Berikutnya

Kembali ke [pelajaran server tingkat lanjut](../../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan layanan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Meskipun kami berupaya untuk mencapai akurasi, harap diketahui bahwa terjemahan otomatis mungkin mengandung kesalahan atau ketidakakuratan. Dokumen asli dalam bahasa aslinya harus dianggap sebagai sumber yang sah. Untuk informasi penting, disarankan menggunakan terjemahan profesional oleh manusia. Kami tidak bertanggung jawab atas kesalahpahaman atau penafsiran yang keliru yang timbul dari penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->