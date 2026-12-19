# Jalankan skenario ilustratif

Aplikasi lokal ini menguji pengambilan referensi dukungan pelanggan,
pengambilan kasus pelatihan layanan kesehatan, dan aritmetika keuangan melalui
MCP Python SDK resmi. Semua data contoh dibuat-buat. Aplikasi ini tidak memanggil model,
mengirim tiket, mengakses rekam medis elektronik (EHR), membuat keputusan keuangan
atau menggunakan layanan eksternal.

Pelajaran ini menargetkan [spesifikasi MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Ini adalah latihan lokal untuk [Pelajaran dari adopsi awal](../../README.md).
Luangkan waktu 10–15 menit untuk menjalankan dan memeriksanya, belum termasuk instalasi Python dan
pengunduhan dependensi.

Pelajaran induk menjelaskan stdio, JSON-RPC, skema, dan istilah MCP lainnya.
Di Python, dekorator mendaftarkan fungsi ke server, dan model Pydantic
menjelaskan serta memvalidasi data terstruktur.

## Tujuan pembelajaran

- Jalankan klien dan kenali hasil dari tiga alat sintetisnya.
- Jelaskan mengapa prompt yang diambil tidak dengan sendirinya mewajibkan peninjauan manusia.

## Persyaratan

- Python 3.10 atau lebih baru; versi dasar contoh ini adalah CPython `3.13.17`.
- `mcp==2.3.0`, dikunci versinya di `requirements.txt`.
- `pytest==9.2.0` untuk pengujian, dikunci versinya di `requirements-test.txt`.

Versi SDK dan protokol terpisah.

## Instalasi dan menjalankan

Buka terminal di direktori akar repositori, lalu pindah ke direktori contoh:

```powershell
cd 07-LessonsfromEarlyAdoption\samples\python
```

Di PowerShell pada Windows:

```powershell
python -m venv .venv
$env:PYTHONUNBUFFERED = "1"
.\.venv\Scripts\python.exe -m pip install -r requirements-test.txt
.\.venv\Scripts\python.exe client.py
.\.venv\Scripts\python.exe -m pytest tests -q
```

Di macOS atau Linux, pindah ke `07-LessonsfromEarlyAdoption/samples/python`,
gunakan `python3` untuk membuat lingkungan, jalankan `export PYTHONUNBUFFERED=1`, lalu
ganti `.\.venv\Scripts\python.exe` dengan `./.venv/bin/python`.
Kredensial tidak diperlukan. Klien meluncurkan dan menutup proses turunan stdio; klien
tidak menjalankan layanan jaringan yang terus mendengarkan.

Jika berhasil dijalankan, klien mengeluarkan JSON yang berisi nilai-nilai berikut, di antara
kolom lainnya:

| Kolom | Nilai yang diharapkan |
| --- | --- |
| `protocol_version` | `"2026-07-28"` |
| `support.article_id` | `"KB-DEMO-001"` |
| `healthcare.case_id` | `"DEMO-001"` |
| `healthcare.synthetic` | `true` |
| `finance.expected_loss_usd` | `"12.00"` |
| `catalog.external_systems` | `[]` |

Perintah pengujian seharusnya selesai dengan sejumlah tes yang lulus dan tanpa
kegagalan. Dalam satu kali proses, klien memanggil ketiga alat, membaca sumber daya, dan mengambil
prompt peninjauan; klien tidak menjalankan model.

Jalankan `server.py` secara langsung hanya saat menghubungkan klien MCP stdio. Program ini menunggu
JSON-RPC melalui stdin; ini bukan aplikasi terminal interaktif. Jangan pernah mencetak
diagnostik ke stdout karena aliran tersebut membawa pesan protokol.

## Pemecahan masalah

- **Python tidak ditemukan:** Instal Python lalu buka kembali terminal; gunakan
  `python --version` (atau `python3 --version` di macOS/dan Linux) untuk memeriksanya.
- **Dependensi tidak dapat diinstal:** Periksa akses jaringan dan ketersediaan
  paket, lalu jalankan kembali perintah instalasi di direktori contoh. Berkas
  requirements mengunci dependensi langsung, tetapi tidak semua paket transitif.
- **Modul tidak ditemukan:** Jalankan perintah instalasi dan klien dengan
  Python dari lingkungan virtual, bukan interpreter sistem.
- **Server tampak menunggu:** Hentikan `server.py` yang diluncurkan secara langsung dengan
  Ctrl+C lalu jalankan `client.py` sebagai gantinya. Server mengharapkan pesan protokol melalui
  stdin, bukan perintah yang diketik.
- **`server/discover` mengalami waktu habis:** Pastikan `PYTHONUNBUFFERED=1` telah ditetapkan di
  terminal, lalu coba lagi menjalankan klien. Belum diketahui apakah ini membantu: SDK tidak
  meneruskan variabel tersebut ke proses turunan server, dan waktu habis tetap terjadi meskipun
  variabel itu ditetapkan. Jika masalah berlanjut, catat pesan kesalahan lengkap, versi Python,
  dan versi paket yang terinstal. Dependensi transitif yang tidak dikunci versinya dapat berbeda
  antarinstalasi.
- **Pengujian gagal atau hasilnya berbeda:** Periksa versi Python dan SDK yang terinstal,
  lalu baca pesan kesalahan yang dilaporkan.

## Baca implementasinya

[server.py](../../../../../07-LessonsfromEarlyAdoption/samples/python/server.py) mendaftarkan alat, sumber daya, dan prompt menggunakan
`MCPServer` dekorator. Model Pydantic menghasilkan skema keluaran alat yang terstruktur.
Tipe `Literal` Python membatasi masukan dukungan dan layanan kesehatan ke nilai tertentu; skema
string desimal membatasi masukan keuangan. Server mengembalikan
kesalahan alat secara eksplisit untuk masukan yang tidak valid. Anotasi alat menjelaskan perilaku,
tetapi tidak memberikan atau menegakkan izin.

[client.py](../../../../../07-LessonsfromEarlyAdoption/samples/python/client.py) menggunakan `sys.executable` milik lingkungannya sendiri untuk proses
turunan. Dalam SDK ini, hanya mode klien yang dikunci versinya yang menyediakan penemuan sintetis,
sehingga klien secara eksplisit mengirim `server/discover`, memvalidasi versi yang dikembalikan,
dan menggunakan hasil sebenarnya. Penemuan yang di-cache tidak diterima sebagai bukti.

[berkas/test_scenarios.py](../../../../../07-LessonsfromEarlyAdoption/samples/python/tests/test_scenarios.py) mencakup kedua topik dukungan,
kasus layanan kesehatan, semua primitif yang diumumkan, batas kehilangan dan pembulatan yang tepat,
argumen tidak valid, sumber daya yang tidak ditemukan `-32602`, klien yang didokumentasikan
, metadata hasil modern mentah, serta versi yang tidak didukung `-32022`.

## Asal-usul dan batasan

Pendaftaran mengikuti sumber resmi di
`modelcontextprotocol/python-sdk@2118f14f8a19bc158d8a1cf90af58d85d187f849`:

- [Contoh alat dan sumber daya](https://github.com/modelcontextprotocol/python-sdk/blob/2118f14f8a19bc158d8a1cf90af58d85d187f849/docs_src/index/tutorial001.py).
- [Contoh prompt](https://github.com/modelcontextprotocol/python-sdk/blob/2118f14f8a19bc158d8a1cf90af58d85d187f849/docs_src/prompts/tutorial001.py).
- [Implementasi klien](https://github.com/modelcontextprotocol/python-sdk/blob/2118f14f8a19bc158d8a1cf90af58d85d187f849/src/mcp/client/client.py).
- [Implementasi penemuan dan penggunaan](https://github.com/modelcontextprotocol/python-sdk/blob/2118f14f8a19bc158d8a1cf90af58d85d187f849/src/mcp/client/session.py).

Data domain dan aritmetika merupakan contoh orisinal untuk pembelajaran, bukan salinan dari
implementasi pelanggan atau model klinis maupun/keuangan. Hanya stdio lokal yang
diuji. HTTP, autentikasi, deployment, perutean model, kepatuhan, server eksternal,
dan eksekusi non-Windows tidak diuji. Kompatibilitas SDK dengan versi lama
tidak dinonaktifkan atau dicakup oleh pengujian ini.

## Ringkasan dan langkah selanjutnya

Kembali ke [tiga skenario](../../README.md#three-illustrative-scenarios)
dan bandingkan deskripsinya dengan hasilnya. Contoh ini mengambil data sintetis
dan prompt peninjauan; contoh ini tidak mewajibkan persetujuan atau memanggil model. Lalu
coba kuis pemahaman di pelajaran induk.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan layanan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Meskipun kami berupaya untuk mencapai akurasi, harap diketahui bahwa terjemahan otomatis mungkin mengandung kesalahan atau ketidakakuratan. Dokumen asli dalam bahasa aslinya harus dianggap sebagai sumber yang sah. Untuk informasi penting, disarankan menggunakan terjemahan profesional oleh manusia. Kami tidak bertanggung jawab atas kesalahpahaman atau penafsiran yang keliru yang timbul dari penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->