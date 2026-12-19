# Fitur protokol dalam aplikasi MCP tanpa status

Pelajaran ini menargetkan [spesifikasi MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Semua contoh Python yang dapat dieksekusi menggunakan **3.13.17** dan `mcp` SDK resmi
**2.3.0**. Instal [requirements-test.txt](../../../../05-AdvancedTopics/requirements-test.txt) untuk
`pytest` **9.2.0** serta set dependensi yang dipatok.

**Tahap 5 · Lanjutan · Perkiraan 60–120 menit**, tidak termasuk penyiapan, unduhan,
dan penyediaan cloud. Selesaikan [Modul 09](../../09-CaseStudy/README.md),
lalu siapkan [lingkungan pengujian lokal](../README.md#run-and-validate).
Masa berlaku (TTL) menunjukkan berapa lama hasil yang di-cache dapat digunakan kembali.
JSON-RPC adalah format pesan yang digunakan untuk permintaan, respons, dan kesalahan.
Peristiwa yang dikirim oleh server (SSE) mengirimkan peristiwa server melalui HTTP.

## Tujuan pembelajaran

- Temukan kapabilitas server tanpa jabat tangan inisialisasi.
- Gunakan tools, resources, templat resource, dan prompt.
- Laporkan progres yang cakupannya per permintaan dan bersihkan pekerjaan yang dibatalkan.
- Selesaikan permintaan dengan beberapa perjalanan pulang-pergi (MRTR).
- Bedakan kesalahan protokol dari kegagalan eksekusi tool.
- Terapkan petunjuk cache, aturan logging, dan batas ekstensi terkini.

## Jalankan contoh sebenarnya

Dari `05-AdvancedTopics`:

```powershell
python samples\advanced_client.py
python -m pytest tests\test_advanced.py -q
```

File [server](../../../../05-AdvancedTopics/samples/advanced_server.py) dan
[client](../../../../05-AdvancedTopics/samples/advanced_client.py) adalah sumber yang dapat dieksekusi untuk
pelajaran ini. Client menjalankan subprocess stdio sungguhan dengan `sys.executable`,
menggunakan `Client(..., mode="2026-07-28")`, dan memanggil penemuan, daftar tool,
pembacaan resource, pengambilan prompt, dan tool yang meminta input. Client tidak memanggil
`initialize()` atau mengiklankan Roots, Sampling, atau Logging.

Client mencetak `Protocol: 2026-07-28 complete`, daftar tool, resource,
serta hasil dari tool brief dan observasi. Perintah pengujian melaporkan ringkasan
lulus/gagal. Jika `mcp` impor gagal, aktifkan lingkungan dari
penyiapan [modul](../README.md#run-and-validate) lalu jalankan kembali perintah tersebut.

## Penemuan dan metadata permintaan

`server/discover` mengiklankan versi, kapabilitas, dan identitas server yang didukung
. Setiap permintaan membawa versi dan kapabilitas client-nya sendiri
di `_meta`; identifikasi client disarankan. SDK
mengisi bidang ini secara otomatis. Penemuan bukan sesi terautentikasi atau pemberian izin.
Jangan menganggap metadata identitas client sebagai bukti identitas pemanggil.

Client secara eksplisit memanggil `client.session.send_discover("2026-07-28")`,
memvalidasi hasil yang dikembalikan `DiscoverResult`, lalu menggunakannya. Pada SDK 2.3.0, memaksa
mode modern dapat mengisi penemuan sintetis terlebih dahulu; sekadar memanggil
`session.discover()` setelahnya tidak membuktikan bahwa pemeriksaan melalui wire telah terjadi.
Menggunakan hasil sebenarnya memperbarui metadata lokal tanpa membuat sesi
protokol.

Hasil biasa yang berhasil menyertakan `resultType: "complete"`. Penemuan,
daftar, pembacaan resource, dan daftar templat resource juga menyertakan `ttlMs`
dan `cacheScope`. TTL nol berarti data tidak dapat digunakan kembali berdasarkan kesegarannya. Data cache privat
harus tetap dibatasi pada pemanggil yang berwenang, sekalipun URI resource cocok.
Kembalikan urutan tool yang deterministik; urutannya tidak harus alfabetis.

## MRTR

Tool `prepare_brief` ini memerlukan pilihan audiens yang tidak sensitif:

1. Client memanggil tool dengan sebuah topik.
2. Server memeriksa kapabilitas elicitation client dan mengembalikan sebuah
   `InputRequiredResult` dengan permintaan `elicitation/create` dan skema objek.
3. Client mengumpulkan audiens lalu mencoba kembali tool yang sama dengan
   `inputResponses`, menggunakan ID permintaan JSON-RPC yang baru.
4. Server membaca `ctx.input_responses`, memvalidasi jawaban, lalu mengembalikan
   brief yang telah selesai.

API tingkat tinggi `Client` menangani percobaan ulang melalui callback-nya. Pengujian juga
menggunakan `client.session.call_tool(..., allow_input_required=True)` untuk memeriksa hasil
sementara dan memberikan respons secara eksplisit. Helper back-channel lama SDK 2.3.0 sengaja
`ctx.elicit()` tidak **digunakan oleh server** modern.
Tidak ada pekerjaan yang menimbulkan efek samping sebelum jawaban divalidasi.

Nilai `requestState`yang buram, jika ada, harus dikembalikan tanpa perubahan. Lindungi
status server yang memengaruhi akses atau logika bisnis dengan pengikatan integritas, prinsipal,
parameter permintaan, dan kedaluwarsa. Tindakan satu kali juga memerlukan perlindungan
pemutaran ulang di sisi server. Contoh audiens hanya-baca ini tidak memerlukan status
lanjutan dan tidak menganggap elicitation sebagai autentikasi atau persetujuan tindakan.

## Progres dan pembatalan

`stream_observations` memproses batch sintetis yang dibatasi. Setiap
rekaman yang selesai menghasilkan `ctx.report_progress(...)`; hasilnya dikembalikan hanya setelah
batch selesai. Client menyediakan callback progres untuk menerima notifikasi yang
cakupannya per permintaan ini.

Gunakan await yang mendukung pembatalan, batch terbatas, tenggat waktu, dan `finally`
pembersihan. Jangan menangkap `BaseException` atau menekan pembatalan. Pembatalan sebuah
permintaan MCP tidak membatalkan penulisan ke sistem hilir. Sebelum mencoba ulang
permintaan yang gagal, tentukan apakah aplikasi memerlukan kunci idempotensi.

Notifikasi perubahan yang berlangsung lama termasuk dalam `subscriptions/listen`, aliran respons POST
yang dipilih secara eksplisit, bukan GET mandiri atau kanal SSE yang berlaku untuk seluruh sesi.
Progres untuk satu operasi tetap berada pada aliran respons operasi tersebut.

## Resource, prompt, dan kesalahan

Server menyediakan `lesson://catalog`, templat
`lesson://documents/{document}`, dan `review_evidence`. Parameter dokumen
menggunakan daftar izin, bukan ditafsirkan sebagai jalur sistem berkas. Sebuah prompt
membuat masukan model yang disarankan; prompt bukan kebijakan otorisasi yang dapat dieksekusi.

| Kegagalan | Penanganan terkini |
| --- | --- |
| Versi tidak didukung | JSON-RPC `-32022`, dengan versi yang didukung |
| Ketidakcocokan/header perutean HTTP | JSON-RPC `-32020` |
| Kapabilitas wajib tidak tersedia | JSON-RPC `-32021` |
| Resource tidak ditemukan atau parameter tidak valid | JSON-RPC `-32602` |
| Metode tidak dikenal | JSON-RPC `-32601` |
| Validasi tool/kegagalan penyedia | Hasil tool dengan `isError: true` |

Pada Streamable HTTP, kode status membawa sebagian jawaban:

- Metode yang tidak didukung, seperti `ping`yang telah dihapus, mengembalikan HTTP `404` dengan
  `-32601`. Ini berbeda dari `404` tanpa isi dari endpoint yang sama sekali tidak mendukung
  MCP.
- POST notifikasi yang diterima mengembalikan `202 Accepted` tanpa isi. Core bulan Juli
  tidak mendefinisikan notifikasi client yang perlu dikirim oleh client HTTP; untuk membatalkan
  permintaan HTTP, tutup responsnya.
- Saat panggilan mengirim progres sebelum selesai, server mengirimkan respons
  `text/event-stream` . Server SEBAIKNYA mengirim `X-Accel-Buffering: no` agar
  proksi tidak menampung data, dan komentar SSE berkala menjaganya tetap aktif. Panggilan yang
  tidak mengirim apa pun mengembalikan JSON biasa.

`test_http_request_contract_and_boundary` dan
`test_progress_commits_an_unbuffered_sse_response_and_plain_results_stay_json`
di [test/test_advanced.py](../../../../05-AdvancedTopics/tests/test_advanced.py) memeriksa setiap kasus.

Lemparkan `ToolError` milik SDK untuk kegagalan tool yang diperkirakan; jangan kembalikan
string yang tampak berhasil tetapi diawali dengan "Error". Jangan ungkapkan URL
penyedia yang berisi kunci, token, atau muatan pengecualian mentah.

## Logging dan ekstensi

Tulis log operasional ke stderr untuk stdio, jangan pernah ke stdout. Utamakan
OpenTelemetry untuk telemetri saat diterapkan. Protocol Logging sudah usang; jika
masih digunakan, tetapkan `io.modelcontextprotocol/logLevel` pada **setiap** permintaan yang memintanya
dan jangan keluarkan pesan protokol untuk panggilan yang tidak memintanya. `logging/setLevel`
dan `ping` telah dihapus.

Tasks jangka panjang telah dipindahkan dari core ke
[ekstensi Tasks](https://modelcontextprotocol.io/extensions/tasks).
Negosiasikan dukungan ekstensi secara eksplisit. Jangan menyalin contoh eksperimental lama
`tasks/result` atau `tasks/list` ke dalam implementasi terkini. Contoh core
terbatas ini tidak mengiklankan Tasks.

## Latihan

Periksa hasil MRTR mentah dalam pengujian. Tolak elicitation dan pastikan
brief tidak dikembalikan. Tambahkan pengujian pembatalan di sekitar operasi penyedia
yang Anda kendalikan, termasuk pembersihan resource-nya, alih-alih berasumsi pembatalan
membatalkan tindakan eksternal.

## Periksa dan rangkum

Apakah hasil `input_required` memberi wewenang untuk melakukan efek samping? Tidak. Hasil itu meminta
masukan tambahan; otorisasi dan persetujuan yang diperlukan tetap terpisah.
Penemuan menjelaskan kapabilitas, dan setiap permintaan terkini membawa
metadatanya sendiri alih-alih mengandalkan sesi protokol.

## Referensi

- [Log perubahan revisi](https://modelcontextprotocol.io/specification/2026-07-28/changelog)
- [MRTR](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/mrtr)
- [Kode sumber Python SDK v2.3.0](https://github.com/modelcontextprotocol/python-sdk/tree/v2.3.0)

## Apa selanjutnya

**Sebelumnya:** [transport kustom](../mcp-transport/README.md) ·
**Berikutnya:** [penalaran multi-agen adversarial](../mcp-adversarial-agents/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan layanan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Meskipun kami berupaya untuk mencapai akurasi, harap diketahui bahwa terjemahan otomatis mungkin mengandung kesalahan atau ketidakakuratan. Dokumen asli dalam bahasa aslinya harus dianggap sebagai sumber yang sah. Untuk informasi penting, disarankan menggunakan terjemahan profesional oleh manusia. Kami tidak bertanggung jawab atas kesalahpahaman atau penafsiran yang keliru yang timbul dari penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->