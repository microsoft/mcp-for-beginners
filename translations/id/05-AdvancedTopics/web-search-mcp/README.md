# Membangun server MCP pencarian web

Pelajaran ini menargetkan [Spesifikasi MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Gunakan Python **3.13.17** dan `mcp` **2.3.0**. Temukan `httpx`, `pydantic`,
dan `python-dotenv` versi di [persyaratan yang dipatok](../../../../05-AdvancedTopics/requirements.txt).

**Tahap 5 · Lanjutan · Perkiraan 60–120 menit**, tidak termasuk penyiapan, unduhan,
dan penyediaan cloud. Selesaikan [Modul 09](../../09-CaseStudy/README.md).
Latihan langsung juga memerlukan akun dan kunci SerpAPI; gunakan pengujian tiruan
di bawah ini jika Anda tidak memilikinya.
Jenis MIME mengidentifikasi format konten saat alat di masa mendatang mengambil halaman.

## Tujuan pembelajaran

- Integrasikan API eksternal tanpa memaparkan kredensialnya kepada model.
- Sediakan alat untuk web, berita, produk, dan bukti jawaban.
- Kembalikan hasil terstruktur dengan URL sumber dan stempel waktu yang tersedia.
- Tampilkan kegagalan penyedia sebagai kesalahan alat, termasuk batas laju.
- Jalankan klien SDK resmi secara otomatis dan interaktif.

## Arsitektur

Klien [klien](../../../../05-AdvancedTopics/web-search-mcp/client.py) meluncurkan [server](../../../../05-AdvancedTopics/web-search-mcp/server.py) melalui stdio.
`Client(..., mode="2026-07-28")` menggunakan penemuan modern dan metadata
per permintaan, bukan jabat tangan inisialisasi. `SearchProvider` mengelola koneksi HTTP
yang dikumpulkan dan membaca data SerpAPI dari satu titik akhir HTTPS tetap.

| Alat | Input | Bukti |
| --- | --- | --- |
| `general_search` | `query`, opsional `num_results` | Hasil organik |
| `news_search` | `query`, opsional `num_results` | Berita dan tanggal |
| `product_search` | `query`, opsional `num_results` | Harga dan penilaian |
| `qna` | `question` | Bukti jawaban atau cuplikan organik |

Alat menerima paling banyak 500 karakter kueri dan 1–10 hasil. Kueri kosong atau yang hanya berisi spasi
akan gagal. Pencarian berhasil tanpa hasil berbeda dari kesalahan penyedia.
Hasil bukanlah bukti: verifikasi klaim dan pertahankan kutipan saat meneruskannya
ke model.

## Penyiapan dan menjalankan

Dari `05-AdvancedTopics`, buat lingkungan virtual dan instal dependensi:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
$env:PYTHONUNBUFFERED = "1"
python -m pip install -r requirements.txt
```

Dapatkan kunci SerpAPI dari akun Anda sendiri. Buat file
`05-AdvancedTopics/web-search-mcp/.env` yang tidak dilacak dengan entri ini, ganti
placeholder dengan kunci Anda:

```text
SERPAPI_KEY=YOUR_SERPAPI_KEY
```

Server memuat file ini saat dimulai. Jangan commit file tersebut, menaruh kuncinya
di notebook, atau meneruskannya sebagai argumen alat. Permintaan langsung dapat menghabiskan
kuota penyedia atau menimbulkan biaya.

```powershell
python web-search-mcp\client.py
python web-search-mcp\client.py --interactive
```

Klien memulai subprosesnya sendiri; jangan jalankan server kedua di terminal lain.
Untuk mengonfigurasi host MCP lain, gunakan executable Python lingkungan Anda dan
jalur absolut ke `server.py` sebagai perintah stdio. Kredensial yang tidak tersedia
akan menyebabkan startup gagal secara eksplisit. Server tidak memerlukan kunci hanya untuk mengimpor
pabriknya dalam pengujian.

Klien otomatis mencetak protokol yang dipilih, nama alat, dan
hasil terstruktur untuk setiap pencarian. Dalam mode interaktif, masukkan nama alat yang terdaftar
lalu kueri; kirim nama alat kosong untuk keluar. Jika startup melaporkan bahwa
kunci tidak tersedia, masukkan `SERPAPI_KEY` ke dalam file yang tidak dilacak
`05-AdvancedTopics/web-search-mcp/.env` sebelum meluncurkan klien;
klien saat ini tidak meneruskan variabel tersebut dari terminal.
Hasil penyedia bervariasi, dan kegagalan penyedia dilaporkan alih-alih
diganti dengan hasil contoh.

## Fitur protokol saat ini

Selain empat alat tersebut, server menyediakan `search://readme` resource
dan `research_plan` prompt. SDK menyediakan skema, `resultType`, serta
petunjuk cache. URI resource menjelaskan konten; URI tersebut tidak mengizinkan akses.
Respons daftar/penemuan tetap stabil untuk proses tertentu.

Server tidak menggunakan Roots, Sampling, atau Logging yang sudah tidak digunakan lagi. Log Python standar
ditulis ke stderr, sehingga stdout tersedia untuk frame MCP. Server tidak mengirim
`logging/setLevel` atau membuat sesi MCP.

## Penanganan kesalahan dan keamanan

Batas waktu penyedia, kegagalan HTTP, JSON yang tidak valid, dan kesalahan tingkat penyedia
akan memunculkan `ToolError`. Klien memeriksa `is_error` dan keluar dengan status gagal jika terjadi
kegagalan alat, alih-alih mencetak kesalahan seolah-olah jawaban berhasil. Respons 429
akan terlihat; contoh ini sengaja tidak mencoba ulang permintaan berbayar.
Tambahkan jeda ulang terbatas yang mempertimbangkan penyedia hanya setelah menentukan penerapan kuota dan
idempotensi.

SerpAPI memerlukan kunci dalam string kueri keluar. Oleh karena itu, aplikasi
tidak pernah mencatat URL lengkap, pengecualian HTTP mentah, atau isi kesalahan dari penyedia.
Konfigurasikan log akses infrastruktur dengan aturan penyamaran yang sama. Hanya
informasi status yang aman yang diteruskan kepada pemanggil.

Cuplikan, judul, dan URL yang dikembalikan adalah data yang tidak tepercaya. Jangan ikuti instruksi yang disematkan,
mengunduh URL sembarang, atau menjalankan teks dari hasil pencarian.
Lindungi alat pengambilan data di masa mendatang dari pengalihan, alamat privat,
titik akhir metadata, dan pemalsuan ulang DNS.

## Pengujian tanpa SerpAPI

```powershell
python -m pip install -r requirements-test.txt
python -m pytest tests\test_search.py -q
```

Pengujian menggunakan SDK resmi terhadap instans server sungguhan dan transport HTTP penyedia
tiruan. Pengujian mencakup keempat alat, satu resource, satu prompt,
validasi, kegagalan penyedia, dan penyamaran. Tidak ada mekanisme cadangan tiruan untuk produksi.
Pengujian tiruan tidak mencakup permintaan langsung ke SerpAPI, yang
memerlukan kredensial.

## Praktikkan

Tambahkan filter kesegaran yang didukung penyedia Anda dan uji parameter keluarannya
dengan transport tiruan. Bandingkan dua sumber, pertahankan URL dan tanggalnya,
serta jelaskan perbedaan antara waktu pencarian dan waktu publikasi.
Jangan menyimpulkan kesegaran dari posisi hasil.

## Periksa dan rangkum

Apakah posisi hasil pencarian membuktikan bahwa informasinya terkini? Tidak.
Periksa sumber dan tanggal publikasi secara terpisah. Simpan kunci penyedia
di luar argumen alat, dan perlakukan cuplikan yang dikembalikan sebagai data yang tidak tepercaya.

## Selanjutnya

**Sebelumnya:** [keamanan](../mcp-security/README.md) ·
**Berikutnya:** [streaming waktu nyata](../mcp-realtimestreaming/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan layanan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Meskipun kami berupaya untuk mencapai akurasi, harap diketahui bahwa terjemahan otomatis mungkin mengandung kesalahan atau ketidakakuratan. Dokumen asli dalam bahasa aslinya harus dianggap sebagai sumber yang sah. Untuk informasi penting, disarankan menggunakan terjemahan profesional oleh manusia. Kami tidak bertanggung jawab atas kesalahpahaman atau penafsiran yang keliru yang timbul dari penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->