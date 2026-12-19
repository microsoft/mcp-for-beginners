# Contoh kontribusi CSV lokal

Pelajaran ini menargetkan [Spesifikasi MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Tingkat:** Menengah. **Perkiraan waktu:** 45–90 menit, tidak termasuk penyiapan dan
pengunduhan dependensi.

Server yang ditulis untuk kurikulum ini menggunakan SDK Python resmi untuk menunjukkan
kontribusi yang bermanfaat tanpa basis data, model, kunci API, atau layanan jaringan.
Server ini menggunakan `mcp==2.3.0` dan CPython `3.13.17`. Versi minimum Python untuk SDK
adalah 3.10; runtime lain belum sepenuhnya divalidasi untuk contoh ini.

## Yang akan Anda lakukan

Jalankan klien yang memulai server lokal, menemukan tool-nya, lalu memintanya untuk
merangkum, memfilter, dan mengonversi CSV (nilai yang dipisahkan koma) teks. Kemudian ubah
filter klien dan prediksi hasilnya. Anda memerlukan pengetahuan dasar tentang Python, JSON,
terminal, dan pemanggilan tool MCP dari
[pelajaran komunitas](../../README.md).

Anda memerlukan salinan lokal repositori ini, CPython `3.13.17`, terminal,
serta akses jaringan untuk memasang paket yang versinya telah ditetapkan. Anda tidak
memerlukan akun atau kunci API. Gunakan data sintetis: jangan memasukkan data CSV pribadi atau rahasia ke dalam
kode contoh, issue publik, atau log.

## Menyiapkan dan menjalankan

Dari direktori root repositori, masuk ke direktori contoh dan buat lingkungan
Python terisolasi. Pemasangan paket memerlukan akses jaringan; menjalankan
contoh tidak memerlukannya.

Di Windows PowerShell, dengan CPython yang dipilih pada `PATH`:

```powershell
Set-Location 06-CommunityContributions\samples\python
python --version
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements-test.txt
.\.venv\Scripts\python.exe -m pytest -q
.\.venv\Scripts\python.exe client.py
```

Di macOS atau Linux:

```bash
cd 06-CommunityContributions/samples/python
python3.13 --version
python3.13 -m venv .venv
.venv/bin/python -m pip install -r requirements-test.txt
.venv/bin/python -m pytest -q
.venv/bin/python client.py
```

Periksa keluaran versi sebelum melanjutkan. Pengujian dan klien telah dijalankan di
Linux dengan CPython `3.13.17`. Langkah persis untuk membuat lingkungan virtual baru dan menggunakan
CPython `3.13.17` di macOS dan Windows **BELUM DIVERIFIKASI** karena belum pernah
dijalankan. Di Windows dengan CPython `3.13.14`, terkadang terjadi timeout saat penemuan dan
penghentian; hal ini belum tentu menunjukkan kesalahan penyiapan.
Untuk penggunaan runtime saja, pasang `requirements.txt` sebagai gantinya; perintah pengujian
memerlukan `requirements-test.txt`.

Klien meluncurkan `csv_server.py` dengan interpreter yang sama, mengirim
`server/discover`yang sebenarnya, memeriksa dan menggunakan hasilnya, mencantumkan tool, serta memanggil ketiga
operasi. Klien menetapkan revisi modern; klien tidak beralih ke handshake inisialisasi
lama. Kegagalan diteruskan alih-alih dicetak sebagai hasil yang
berhasil. Server hanya menulis pesan protokol ke stdout;
diagnostik SDK dikirim ke stderr.

Keluaran JSON mencakup `protocol: "2026-07-28"`, tool bernama
`csv_processor`, ringkasan dengan `rowCount: 2`, filter yang mengembalikan Grace di
New York, dan dua rekaman yang dikonversi. `supported_versions` adalah daftar yang benar-benar
diiklankan server, bukan ekspektasi hardcode bahwa server hanya mendukung
satu revisi.

## Coba filter lain

1. Buka `client.py` di editor teks. Temukan `filter_value="York"` dan ubah
   `York` menjadi `London`. Simpan file.
2. Dari direktori contoh, jalankan kembali klien menggunakan interpreter yang sama:
   `.\.venv\Scripts\python.exe client.py` di PowerShell, atau
   `.venv/bin/python client.py` di macOS/Linux.
3. Di `results.filter`, perkirakan `filteredRowCount` menjadi `1` dan `data` menjadi
   memuat Ada di London, bukan Grace di New York. Ringkasan dan
   konversi tetap memuat kedua rekaman.
4. Ubah `London` kembali menjadi `York` dan simpan. Jalankan kembali klien dan pengujian untuk
   memulihkan dan memverifikasi contoh semula.

Mengapa filter mencocokkan London? Filter memeriksa apakah nilai filter muncul
sebagai substring literal yang peka huruf besar/kecil dalam kolom `city` .

## Pemecahan masalah

- **Versi Python berbeda atau perintah tidak ditemukan:** pasang CPython
  `3.13.17` dan pastikan interpreter dengan versi yang ditentukan ada di path terminal Anda.
  Buat ulang lingkungan virtual dengan interpreter tersebut.
- **Pemasangan paket gagal:** periksa akses jaringan dan jalankan ulang perintah pemasangan
  dari direktori ini. Persyaratan pengujian juga memasang SDK.
- **`No module named mcp` atau `pytest`:** gunakan Python dari lingkungan virtual
  yang ditampilkan di atas dan pasang `requirements-test.txt` ke lingkungan tersebut.
- **`server/discover` mengalami timeout:** pastikan lingkungan virtual menggunakan
  versi Python dan dependensi yang didokumentasikan, lalu coba lagi. Klien menunggu
  sepuluh detik untuk respons; startup server yang lambat dapat melampaui batas tersebut.
- **Terjadi kesalahan tentang header CSV atau lebar baris:** berikan header yang unik dan tidak kosong
  serta jumlah kolom yang sama di setiap baris. Lihat batasan di bawah.
- **Klien atau pengujian gagal setelah percobaan filter:** pulihkan `York` di
  `client.py`; pengujian klien yang didokumentasikan mengharapkan contoh semula.

## Kontrak tool

Semua pemanggilan memerlukan `csv_data` (teks CSV) dan `operation`.

| Operasi | Argumen tambahan | Hasil terstruktur |
| --- | --- | --- |
| `summary` | Tidak ada | Kolom, jumlah, lima baris sampel pertama |
| `filter` | `filter_column`, `filter_value` | Jumlah dan rekaman yang cocok |
| `convert` | Tidak ada | `columns`, `rowCount`, semua baris di `data` |

Kolom ringkasan adalah `columns`, `columnCount`, `rowCount`, dan `sampleRows`.
Kolom filter adalah `originalRowCount`, `filteredRowCount`, dan `data`.

Pemfilteran mencocokkan **substring literal** yang peka huruf besar/kecil, bukan ekspresi reguler
. Nilai filter kosong cocok dengan setiap baris. Argumen filter pada operasi lain akan dianggap sebagai kesalahan. Konversi mempertahankan nilai sebagai string,
termasuk pengenal seperti
. CSV yang hanya berisi header valid dan mengembalikan `"001"`tanpa baris data.
Server menerima paling banyak 16.384 byte UTF-8, 100 baris data, dan 32 kolom.

Header harus tidak kosong dan unik, dan setiap rekaman harus memiliki lebar yang sama dengan header.
Koma dan baris baru dalam tanda kutip didukung. Rekaman kosong tanpa kolom
ditolak karena lebar tidak cocok. Input yang hilang, operasi yang tidak didukung,
CSV yang formatnya tidak valid, dan batas yang terlampaui menghasilkan hasil tool berupa kesalahan yang terlihat.
Server tidak menerima URL, membuka file, mengevaluasi rumus, atau menyimpulkan

tipe data numerik. Konversi menghasilkan rekaman yang kompatibel dengan JSON; konversi tidak
mengekspor spreadsheet. Ini adalah batasan tingkat aplikasi, bukan batasan ukuran pesan atau laju
di tingkat transport. Host tetap harus membatasi pesan masuk,
konkurensi, dan total sumber daya proses. Latihan lokal ini tidak
menunjukkan deployment HTTP jarak jauh, autentikasi, publikasi ke registry,
atau integrasi UI host.
Pengujian

## menguji SDK resmi yang terpasang menggunakan subprocess

`python -m pytest -q` stdio sungguhan, bukan transport tiruan. Pengujian ini mencakup penemuan, skema input
yang dihasilkan, ketiga operasi, pemfilteran literal, kolom bertanda kutip, nilai
string yang dipertahankan, hasil kosong, input yang tidak valid, batas persis dan pelanggaran
batas, serta klien yang didokumentasikan. Pengujian raw-wire memverifikasi
metadata modern, amplop hasil lengkap, dan penolakan versi yang tidak didukung
tanpa mengirim
Tidak ada langkah kompilasi `initialize`.

atau build untuk file sumber Python ini. Pemasangan,/impor, pengujian, dan menjalankan klien dari awal hingga akhir adalah pemeriksaan
yang relevan dan dapat dieksekusi; ini bukan build distribusi paket.
Referensi

## Perilaku CSV ini merupakan kode kurikulum, bukan pustaka standar bawaan MCP.

Untuk mempelajari API SDK yang digunakan di sini, lihat:
, skema yang diturunkan dari tipe, dan nama paket resmi.

- [`README.md`](https://github.com/modelcontextprotocol/python-sdk/blob/v2.3.0/README.md):
  `MCPServer`, `@mcp.tool()`pendaftaran tool dan penyajian stdio.
- [`src/mcp/server/mcpserver/server.py`](https://github.com/modelcontextprotocol/python-sdk/blob/v2.3.0/src/mcp/server/mcpserver/server.py):
  untuk kegagalan aplikasi yang terlihat.
- [`src/mcp/server/mcpserver/exceptions.py`](https://github.com/modelcontextprotocol/python-sdk/blob/v2.3.0/src/mcp/server/mcpserver/exceptions.py):
  `ToolError` mode klien yang versinya ditetapkan dan penemuan bertipe
- [`src/mcp/client/client.py`](https://github.com/modelcontextprotocol/python-sdk/blob/v2.3.0/src/mcp/client/client.py):
  hasil daftar/dan pemanggilan./serta
- [`src/mcp/client/session.py`](https://github.com/modelcontextprotocol/python-sdk/blob/v2.3.0/src/mcp/client/session.py):
  `send_discover` dan `adopt`.

Referensi protokol:
[Pembuatan versi dan kompatibilitas MCP](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning).

## Inti pelajaran

Klien menemukan tool lokal dan memanggilnya dengan teks CSV. Server
mengembalikan hasil terstruktur, mempertahankan string, dan menolak input yang tidak valid.

## Selanjutnya

Kembali ke [pelajaran komunitas](../../README.md), atau lanjutkan ke
[Pelajaran dari adopsi awal](../../../07-LessonsfromEarlyAdoption/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan layanan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Meskipun kami berupaya untuk mencapai akurasi, harap diketahui bahwa terjemahan otomatis mungkin mengandung kesalahan atau ketidakakuratan. Dokumen asli dalam bahasa aslinya harus dianggap sebagai sumber yang sah. Untuk informasi penting, disarankan menggunakan terjemahan profesional oleh manusia. Kami tidak bertanggung jawab atas kesalahpahaman atau penafsiran yang keliru yang timbul dari penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->