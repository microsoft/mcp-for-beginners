# Sesuaikan transportasi tanpa mengubah MCP

Pelajaran ini menargetkan [spesifikasi MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Gunakan Python **3.13.17** dan SDK resmi `mcp` SDK **2.3.0**, yang versinya dikunci di
[requirements.txt](../../../../05-AdvancedTopics/requirements.txt).

**Tahap 5 · Lanjutan · Perkiraan 60–120 menit**, tidak termasuk penyiapan, unduhan,
dan penyediaan cloud. Selesaikan [Modul 09](../../09-CaseStudy/README.md)
dan siapkan [lingkungan pengujian lokal](../README.md#run-and-validate).
Transportasi membawa pesan MCP antara klien dan server.
Pesan beracun berulang kali gagal diproses dan memerlukan kebijakan
penanganan yang disengaja, bukan percobaan ulang tanpa henti.
Operasi idempoten dapat diulangi tanpa menimbulkan efek tambahan.
Server-sent events (SSE) adalah cara bagi server untuk mengirim peristiwa melalui HTTP.
JSON-RPC adalah format pesan yang digunakan untuk permintaan dan respons.
Permintaan dengan beberapa putaran bolak-balik (MRTR) memungkinkan server meminta masukan sebelum klien
mencoba kembali operasi dengan respons.

## Tujuan pembelajaran

- Pisahkan/semantik MCP JSON-RPC dari mekanisme pengiriman suatu transportasi.
- Terapkan antrean berbatas, korelasi respons, dan pembersihan pembatalan.
- Pertahankan metadata per permintaan dan perilaku penemuan saat ini.
- Evaluasi desain Event Grid/dan Event Hubs tanpa mengada-adakan antarmuka SDK.
- Utamakan transportasi standar ketika klien yang interoperabel perlu terhubung.

## Jalankan contoh

Transportasi [antrean](../../../../05-AdvancedTopics/samples/queue_transport.py) menunjukkan
batas adapter. Transportasi ini menggunakan `Server` callback tingkat rendah publik,
aliran memori SDK resmi, dan `ClientSession`.

Dari `05-AdvancedTopics`:

```powershell
python samples\queue_transport.py
python -m pytest tests\test_advanced.py -q
```

Contoh antrean menampilkan sebuah `echo` tool dan mencetak `Bounded queue transport`.
Tes menampilkan ringkasan/lulus dan gagal. Jika `mcp` tidak dapat diimpor, aktifkan
lingkungan dari penyiapan [modul](../README.md#run-and-validate).

Dua antrean berbatas dengan satu pesan membawa `SessionMessage` objek di antara
klien dan server. SDK menangani ID permintaan, penemuan, metadata versi,
skema, dan amplop respons. Adapter menjalankan server dalam grup
tugas dan membatalkannya, lalu/menunggunya hingga selesai saat koneksi ditutup. Validasi muatan
membatasi masukan gema hingga 1.000 karakter.

Ini adalah transportasi **edukatif dalam proses**, bukan format wire broker,
antrean persisten, atau mekanisme otorisasi terdistribusi. Transportasi ini tidak mengklaim mendukung
konektivitas Event Grid, Event Hubs, Kafka, atau Pulsar. Adapter jaringan nyata
harus membuat serialisasi dan memvalidasi frame serta mengautentikasi peer-nya secara terpisah.

## Pertahankan kontrak saat ini

Setiap permintaan berdiri sendiri; penemuan tidak membuat sesi.
Gunakan `server/discover`, versi dan kapabilitas klien per permintaan, serta
`resultType` pada hasil. Daftar stabil mencakup petunjuk cache saat ini. Bedakan
identitas pesan transportasi dari ID permintaan JSON-RPC.

Kirim notifikasi progres dan diagnostik yang cakupannya per permintaan bersama
operasi asalnya. Kembalikan hasil MRTR `input_required` dan proses percobaan ulang oleh
klien, alih-alih membuat RPC balik tanpa diminta. Validasi setiap
status kelanjutan dan jangan menyimpulkan otorisasi dari partisi antrean.

Pengiriman setidaknya sekali dari broker persisten tidak membuat tool yang menimbulkan efek samping menjadi
tepat sekali. Tetapkan idempotensi aplikasi, penekanan duplikat, retensi berbatas,
tenggat waktu, pembatalan, dan penanganan pesan beracun. Pengiriman ulang
setelah hasil yang tidak pasti tidak boleh diam-diam menjalankan operasi berbayar dua kali.

## Alternatif HTTP standar

Contoh [HTTP](../../../../05-AdvancedTopics/samples/http_server.py) menggunakan transportasi Streamable HTTP resmi dan pemeriksaan
Host dan/Origin loopback. Jalankan dari direktori modul:

```powershell
python samples\http_server.py
```

Permintaan POST saat ini membawa `Mcp-Method` dan `Mcp-Name` jika diwajibkan.
`MCP-Protocol-Version` Metadata dan isi permintaan harus cocok. Aliran GET, ID peristiwa SSE,
pengiriman ulang, `Last-Event-ID` dan header sesi protokol tidak termasuk dalam
transportasi saat ini. Notifikasi perubahan yang berlangsung lama menggunakan aliran
`subscriptions/listen` POST yang diaktifkan secara eksplisit.

Server aritmetika lokal sengaja tidak diautentikasi dan tidak berisi data
yang dilindungi. Gunakan contoh [OAuth](../mcp-oauth2-demo/README.md) sebelum
merancang penerapan jarak jauh yang dilindungi.

## Latihan desain Event Grid dan Event Hubs

Pertahankan endpoint MCP standar di sisi luar dan gunakan broker di balik tool,
kecuali klien dan server sama-sama sengaja menerapkan transportasi kustom yang
sama. Ini mempertahankan interoperabilitas klien dan memisahkan semantik
pengiriman broker dari perilaku protokol.

Untuk Event Grid, tentukan cara webhook mengakui penerimaan secara terpisah dari
penyelesaian tool, cara mendeteksi peristiwa duplikat, dan lokasi untuk
mengambil balasan. Untuk Event Hubs, tentukan kunci partisi, checkpoint konsumen,
pengurutan, dan retensi. Pada kedua desain, gunakan kredensial terkelola, hak
akses minimum, enkripsi, telemetri yang aman, dan otorisasi per operasi.

Uji pengiriman yang tidak berurutan, pengiriman duplikat, pesan berukuran terlalu besar,
pembatalan, permintaan kedaluwarsa, dan balasan yang hilang. Ukur latensi dan kedalaman antrean
dalam beban kerja berbatas. Tes contoh antrean tidak membuktikan pengiriman broker Azure secara langsung,
penerapan, atau kinerja; semua itu memerlukan sumber daya yang disediakan
dan tes terpisah.

## Pemeriksaan dan rangkuman

Apakah contoh antrean dalam proses menyediakan pengiriman persisten? Tidak. Antrean berbatasnya
mendemonstrasikan pertukaran pesan dan pembersihan dalam satu proses. Adapter terdistribusi
memerlukan autentikasi, pengiriman, dan perilaku pemutaran ulang yang diverifikasi secara terpisah,
dengan tetap mempertahankan kontrak permintaan dan respons MCP.

## Referensi

- [Persyaratan transportasi](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports)
- [Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http)
- [Python SDK v2.3.0](https://github.com/modelcontextprotocol/python-sdk/tree/v2.3.0)

## Berikutnya

**Sebelumnya:** [rekayasa konteks](../mcp-contextengineering/README.md) ·
**Berikutnya:** [fitur protokol](../mcp-protocol-features/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan layanan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Meskipun kami berupaya untuk mencapai akurasi, harap diketahui bahwa terjemahan otomatis mungkin mengandung kesalahan atau ketidakakuratan. Dokumen asli dalam bahasa aslinya harus dianggap sebagai sumber yang sah. Untuk informasi penting, disarankan menggunakan terjemahan profesional oleh manusia. Kami tidak bertanggung jawab atas kesalahpahaman atau penafsiran yang keliru yang timbul dari penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->