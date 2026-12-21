# Contoh MCP kalkulator Python

Pelajaran ini mengacu pada [Spesifikasi MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Gunakan CPython **3.13.17** dan **mcp==2.3.0**.

Contoh opsional ini menyertai [server pertama Anda](../../01-first-server/README.md).
Contoh ini menyediakan empat alat aritmetika melalui koneksi stdio lokal; contoh ini tidak
memerlukan layanan AI atau kunci API.

## Yang akan Anda pelajari

Jalankan kalkulator lokal dan cari tahu cara kalkulator tersebut melaporkan pembagian yang tidak valid.

## Prasyarat

Tinjau pelajaran server pertama di atas dan gunakan CPython 3.13.17 dengan MCP
Python SDK.

## Penyiapan dan menjalankan

Dari direktori ini:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python mcp_calculator_server.py
```

Di macOS atau Linux, aktifkan dengan `source .venv/bin/activate`.
Server menunggu JSON-RPC melalui stdin. Konfigurasikan host MCP modern dengan
eksekutor Python dari lingkungan ini dan jalur absolut ke skrip.
Proses yang menunggu klien alih-alih menampilkan halaman web adalah hal yang wajar.
Tekan Ctrl+C untuk menghentikannya.

## Yang dipelajari dan diverifikasi

SDK menghasilkan skema untuk `add`, `subtract`, `multiply`, dan `divide`.
Setiap skema menjelaskan masukan yang diharapkan oleh alat tersebut. Stdio berarti klien dan
server berkomunikasi melalui masukan dan keluaran standar.
Pembagian dengan nol menghasilkan `isError: true`; hasilnya bukan string yang tampak seperti keberhasilan.
Contoh ini menggunakan penemuan dan metadata bawaan SDK, bukan pembungkus aliran khusus
yang menyisipkan versi atau menulis ulang respons kesalahan.

Dari root repositori:

```powershell
python -m pip install -r 03-GettingStarted/tests/python/requirements.txt
python -m pytest -q 03-GettingStarted/tests/python 03-GettingStarted/samples/python
```

Lihat [matriks pengujian bersama](../../tests/python/README.md) untuk cakupan protokol
dan keterbatasannya. `test_calculator.py` juga dapat dijalankan secara mandiri dengan pytest.

## Pemecahan masalah

Jika Python tidak dapat mengimpor `mcp`, aktifkan lingkungan virtual dan instal
`requirements.txt` dari direktori contoh ini. Jika `pytest` tidak tersedia, instal
persyaratan pengujian yang ditampilkan di atas. Host sebaiknya memulai server sebagai proses turunan stdio
alih-alih terhubung ke port HTTP.

Pola sumber: [alat SDK resmi](https://py.sdk.modelcontextprotocol.io/servers/tools/).

## Uji pemahaman Anda

Apa yang terjadi jika pembaginya nol? Alat tersebut mengembalikan hasil berupa kesalahan.

## Ringkasan

Server lokal menyediakan empat alat aritmetika dan menolak pembagian dengan nol.

## Langkah selanjutnya

Lanjutkan ke [klien pertama Anda](../../02-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan layanan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Meskipun kami berupaya untuk mencapai akurasi, harap diketahui bahwa terjemahan otomatis mungkin mengandung kesalahan atau ketidakakuratan. Dokumen asli dalam bahasa aslinya harus dianggap sebagai sumber yang sah. Untuk informasi penting, disarankan menggunakan terjemahan profesional oleh manusia. Kami tidak bertanggung jawab atas kesalahpahaman atau penafsiran yang keliru yang timbul dari penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->