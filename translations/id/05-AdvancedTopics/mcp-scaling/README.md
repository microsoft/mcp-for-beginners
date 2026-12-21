# Perbesar skala aplikasi MCP tanpa status

Pelajaran ini ditujukan untuk [spesifikasi MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Contoh yang dapat dijalankan menggunakan Python **3.13.17**, `mcp` **2.3.0**, dan dependensi modul yang
[dipatok](../../../../05-AdvancedTopics/requirements.txt).

**Tahap 5 · Lanjutan · Perkiraan 60–120 menit**, tidak termasuk penyiapan, unduhan,
dan penyediaan cloud. Selesaikan [Modul 09](../../09-CaseStudy/README.md)
dan siapkan [lingkungan pengujian lokal](../README.md#run-and-validate).
Penskalaan meningkatkan kapasitas dengan menambahkan sumber daya atau salinan layanan (replika).
Misalnya, latensi p95 adalah waktu respons yang tidak melebihi waktu ketika 95% dari
permintaan yang diukur selesai.
Waktu hidup (TTL) adalah interval saat hasil yang di-cache dapat digunakan kembali.
Operasi idempoten dapat diulang tanpa menimbulkan efek tambahan.
Peristiwa yang dikirim server (SSE) membawa peristiwa server melalui HTTP. JSON-RPC adalah
format pesan yang digunakan untuk permintaan dan respons.

## Tujuan pembelajaran

- Skalakan replika tanpa bergantung pada status koneksi MCP.
- Batasi CPU, I/O, konkurensi, dan biaya penyedia.
- Gunakan petunjuk cache tanpa melanggar batas otorisasi.
- Rancang penanganan kegagalan dan ukur throughput serta latensi ekor.

## Mulai dengan protokol yang sebenarnya

Gunakan [http_server.py](../../../../05-AdvancedTopics/samples/http_server.py). Fitur ini menyediakan sebuah alat aritmetika
menggunakan Streamable HTTP, dan
hanya mengikat ke loopback dengan pemeriksaan Host dan Origin.

Dari `05-AdvancedTopics`:

```powershell
python samples\http_server.py
```

Server mendengarkan pada `http://127.0.0.1:8000` dan terus berjalan sampai Anda
menekan Ctrl+C. Proses yang berjalan saja tidak membuktikan adanya penskalaan. Jika
port sedang digunakan, hentikan layanan lokal lain atau pilih port yang kosong di
salinan contoh sebelum mencoba lagi.

Ini adalah fixture lokal dengan data **publik**, bukan deployment terautentikasi.
Untuk beban kerja yang dilindungi, mulailah dari
[contoh OAuth](../mcp-oauth2-demo/README.md) dan
[persyaratan keamanan](../mcp-security/README.md) sebelum mengekspos layanan.

## Penskalaan horizontal dan vertikal

Setiap permintaan saat ini membawa versi protokol dan kapabilitas klien;
tidak ada jabat tangan inisialisasi atau sesi `Mcp-Session-Id`. Tanpa status
replika dapat melayani permintaan secara terpisah. Penemuan tidak membuat sesi
lekat, dan daftar katalog tidak berbeda-beda berdasarkan koneksi.

Simpan status aplikasi dalam layanan bersama yang terotorisasi, dengan rujukan berupa
handle eksplisit yang dibuat server. Fixture
[konteks](../../../../05-AdvancedTopics/samples/advanced_server.py) sengaja menyimpan handle
berumur pendeknya dalam satu proses: ini menunjukkan kepemilikan dan kedaluwarsa,
**bukan** penyimpanan terdistribusi. Memindahkannya ke belakang load balancer tanpa
mengganti penyimpanan tersebut akan membuat handle tidak tersedia di replika lain.

Untuk penskalaan vertikal, gunakan kembali koneksi penyedia, buat I/O sadar pembatalan,
hindari pemblokiran event loop, dan batasi pekerjaan untuk setiap panggilan. Server pencarian
menggunakan kembali satu klien HTTP; `stream_observations` hanya menerima 1-10 catatan.
Gunakan kumpulan worker berbatas untuk pekerjaan yang membebani CPU, alih-alih membuat
tugas tanpa batas.

## Caching

Penemuan, daftar, dan pembacaan sumber daya menyertakan `ttlMs` dan `cacheScope`.
Patuhi TTL nol dan perbedaan antara data cache publik dan privat.
Kunci cache untuk konten yang dilindungi harus menyertakan konteks otorisasi dan
parameter yang relevan; URI bersama saja tidak cukup.

Kembalikan alat dalam urutan yang stabil dan batalkan cache data dengan sengaja.
Jangan pernah menyimpan waktu habis upstream atau kegagalan otorisasi di cache sebagai hasil kosong yang
berhasil. Patuhi ketentuan kesegaran dan lisensi penyedia.

## Keandalan dan observabilitas

Tetapkan tenggat end-to-end dan batas waktu per penyedia. Batasi percobaan ulang, tambahkan jitter
jika sesuai, dan wajibkan idempotensi aplikasi untuk efek samping yang
dicoba ulang. Respons yang terputus bukan bukti bahwa operasi tidak dijalankan.
ID peristiwa SSE dan `Last-Event-ID` pengiriman ulang bukan bagian dari transport saat ini;
kirim ulang permintaan yang sesuai dengan ID JSON-RPC baru.

Ukur laju permintaan, laju kesalahan, kedalaman antrean, penggunaan sumber daya, serta latensi p50,/p95/p99
latensi. Jauhkan token dan data alat privat dari telemetri. Pisahkan
kegagalan penerimaan, kegagalan penyedia, dan kesalahan protokol.

## Uji dan bukti

```powershell
python -m pytest tests\test_advanced.py tests\test_search.py -q
```

Ini adalah pemeriksaan fungsional, bukan tolok ukur kapasitas. Rancang uji beban
dengan beban kerja tetap, batas konkurensi, target latensi, dan anggaran kegagalan.
Jalankan uji tersebut pada dua replika terlindungi dan penyimpanan konteks bersama. Pemeriksaan
lokal tidak membuktikan beban terdistribusi, penskalaan otomatis, atau failover cloud; hal-hal tersebut
memerlukan deployment yang disediakan dan pengukuran.

## Periksa dan rangkum

Dapatkah dua replika berbagi handle konteks fixture ini dengan aman seperti adanya? Tidak.
Handle tersebut tersimpan dalam satu proses. Deployment multi-replika memerlukan
penyimpanan bersama yang terotorisasi, pemeriksaan pada setiap penggunaan, dan kapasitas terukur, bukan
asumsi bahwa pengujian fungsional membuktikan target throughput.

## Selanjutnya

**Sebelumnya:** [memanggil model secara langsung](../mcp-sampling/README.md) ·
**Berikutnya:** [keamanan](../mcp-security/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan layanan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Meskipun kami berupaya untuk mencapai akurasi, harap diketahui bahwa terjemahan otomatis mungkin mengandung kesalahan atau ketidakakuratan. Dokumen asli dalam bahasa aslinya harus dianggap sebagai sumber yang sah. Untuk informasi penting, disarankan menggunakan terjemahan profesional oleh manusia. Kami tidak bertanggung jawab atas kesalahpahaman atau penafsiran yang keliru yang timbul dari penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->