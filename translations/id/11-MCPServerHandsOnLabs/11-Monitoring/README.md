# Pemantauan dan observabilitas

Pelajaran ini menargetkan [spesifikasi MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Gunakan CPython **3.13.17**, **mcp 2.3.0**, dan Inspector opsional **2.18.0**.
Mulailah dengan telemetri yang sudah dihasilkan oleh
[server.py](../../../../11-MCPServerHandsOnLabs/solution/server.py) dan [retail.py](../../../../11-MCPServerHandsOnLabs/solution/retail.py).
Luangkan waktu 45–90 menit, tidak termasuk penyiapan dan penyediaan sumber daya. Selesaikan
[pengujian](../08-Testing/README.md); latihan cloud opsional juga memerlukan
sumber daya Azure Monitor yang disetujui dan exporter yang dikonfigurasi secara terpisah.

## Tujuan pembelajaran

- Rencanakan integrasi Application Insights.
- Rancang log terstruktur yang memperhatikan privasi.
- Kumpulkan metrik kinerja yang bermakna.
- Konfigurasikan peringatan yang dapat ditindaklanjuti.
- Buat dasbor operasional.
- Susun runbook pemecahan masalah insiden.

## Amati jalur lokal yang telah diimplementasikan

Pembungkus operasi alat mengukur waktu yang berlalu menggunakan jam monotonik dan
mencatat nama alat yang stabil beserta durasinya ke stderr. Kegagalan yang diperkirakan mencatat jenis
kegagalan; adaptor/penyedia basis data menyamarkan detail respons privat dari
kesalahan yang ditampilkan kepada alat. Proses tidak pernah mencetak diagnostik ke saluran stdout MCP
.

`tool_finished` berarti operasi telah berakhir, **bukan** bahwa operasi berhasil. Korelasikan
dengan `tool_failed` dan hasil alat; jangan gunakan jumlah peristiwa yang selesai
sebagai metrik keberhasilan. Exporter produksi harus mencatat label hasil yang dibatasi secara eksplisit
serta korelasi permintaan dalam satu peristiwa/span.

Alat laporan juga menulis jumlah baris yang telah disanitasi (`sales_summary row_count=N`)
ke stderr melalui logger operator yang sama. Alat ini tidak mengirim notifikasi log protokol
karena kapabilitas pencatatan MCP sudah tidak digunakan lagi pada 2026-07-28.
Permintaan yang menyertakan kunci `io.modelcontextprotocol/logLevel` metadata
tetap tidak menerima apa pun, dan tidak ada perubahan pada pencatatan operator atau penetapan
status pencatatan yang persisten.

Jalankan pengujian wire untuk mengamati perilaku tersebut. Pengujian ini menangkap stderr server
dan memeriksa bahwa stdout hanya memuat JSON-RPC:

```powershell
.\.venv\Scripts\python.exe -m pytest -q tests\test_stdio.py
```

Ini adalah sinyal operasional, bukan penyimpanan peristiwa persisten berstandar audit atau
bukti independen bahwa otorisasi telah dilakukan. Jangan pernah menyertakan nilai SQL, prompt mentah,
vektor, token, DSN, data pelanggan, atau hasil alat yang sensitif dalam telemetri.

## Tambahkan Application Insights sebagai latihan eksplisit

Sebuah **exporter** mengirim telemetri dari aplikasi ke layanan observabilitas.
Application Insights adalah layanan Azure yang digunakan untuk latihan opsional ini.
Sebuah **histogram** mengelompokkan pengukuran ke dalam rentang, sehingga membantu menampilkan distribusinya.

Untuk lingkungan Azure yang disetujui, ikuti panduan terkini
[Azure Monitor OpenTelemetry Python](https://learn.microsoft.com/azure/azure-monitor/app/opentelemetry-enable?tabs=python).
Pilih dan tetapkan versi distribusi Azure Monitor yang kompatibel dalam perubahan dependensi terpisah yang telah ditinjau
lalu konfigurasikan sekali saat proses dimulai. Aplikasi lokal ini
tidak memasang exporter cloud atau berpura-pura telah mengirim telemetri.

1. Identifikasi sumber daya Application Insights yang disetujui dan kebijakan akses/retensinya
   . Sediakan konfigurasi exporter melalui pengaturan proses yang dilindungi.
1. Instrumentasikan masuknya alat/keluar, akuisisi pool, eksekusi SQL, dan
   panggilan penyedia dengan span induk/dan span anak. Jangan catat pernyataan basis data atau isi permintaan
   yang memuat nilai sensitif.
1. Petakan peristiwa hasil lokal/dan durasi ke penghitung serta histogram dengan label
   alat/dan status yang dibatasi. Jauhkan/ID pelanggan/dan produk penyimpanan dari label metrik.
1. Verifikasi propagasi konteks pada permintaan bersamaan dan pembatalan; jangan biarkan konteks pengguna
   atau penyewa tetap terikat pada koneksi yang digunakan kembali/atau tugas.
1. Buat kasus sintetis untuk keberhasilan, penyimpanan yang ditolak, waktu habis, dan kegagalan penyedia.
   Konfirmasikan penerimaan, penyamaran, pengambilan sampel, dan perilaku/flush saat penghentian.

Latihan ini mengharuskan Anda memasang dan mengonfigurasi exporter serta memastikan
bahwa Application Insights menerima peristiwa. Ikuti API terkini dari
exporter/SDK yang terpasang, bukan menyalin instrumentasi spekulatif.

## Pilih metrik yang menjawab pertanyaan operasional

| Pertanyaan | Sinyal | Periksa sebelum membuat peringatan |
| --- | --- | --- |
| Apakah pengguna berhasil mendapatkan laporan? | Panggilan berdasarkan alat/hasil dan rasio kesalahan | Jumlah minimum permintaan dan telemetri yang tidak ada |
| Apakah basis data mengalami kelebihan beban? | Waktu tunggu pool dan durasi perintah | Jumlah replika, batas maksimum pool, dan batas koneksi DB |
| Apakah pencarian melambat? | Latensi penyedia/429 dan durasi kueri | Kuota, ukuran korpus vektor, dan rencana indeks |
| Apakah suatu batas sedang diselidiki? | Peristiwa penyimpanan yang ditolak/token/dan asal | Korelasi dan positif palsu tanpa memaparkan rahasia |
| Apakah rilis menyebabkan kemunduran? | Latensi/dan perbandingan kesalahan berdasarkan revisi | Campuran permintaan, rentang waktu, dan ukuran sampel yang serupa |

Dasbor harus menampilkan volume permintaan, kesalahan, persentil latensi, waktu tunggu
basis data, pembatasan laju penyedia, dan revisi penerapan. Bedakan aktivitas bernilai nol
dari telemetri yang tidak ada. Gunakan baseline terukur dan sasaran tingkat layanan,
bukan ambang persentase/latensi rekaan yang disalin dari contoh.

## Buat runbook yang dapat ditindaklanjuti

Untuk setiap peringatan, catat layanan terdampak, tingkat keparahan, pemilik, kueri triase,
mitigasi yang aman, jalur eskalasi, dan verifikasi pemulihan.

Untuk kesalahan alat yang meningkat, bandingkan hasil alat dengan kegagalan/pool dan penyedia.
Untuk respons yang lambat, pisahkan akuisisi pool, waktu basis data, waktu embedding,
dan waktu gateway/host. Untuk masalah isolasi, batasi akses melalui proses yang
disetujui dan simpan bukti yang telah disanitasi; jangan pernah menonaktifkan RLS untuk memulihkan
ketersediaan.

Kegagalan exporter tidak boleh diam-diam terlihat seperti tidak ada aktivitas yang sehat. Pantau
kegagalan/flush exporter secara terpisah dan tetapkan kebijakan penghapusan buffer/yang terbatas.
Kredensial audit dan pemantauan harus memiliki hak akses minimum dan retensi terbatas.

## Latihan

Rekam laporan lokal yang berhasil, penyimpanan yang ditolak, dan kegagalan dependensi
tanpa mencatat argumen privat. Buat draf dasbor dan aturan peringatan berdasarkan
kolom-kolom peristiwa tersebut. Untuk latihan cloud, amati kasus sintetis yang sama
di sumber daya yang dituju.

Periksa pemahaman Anda: `tool_finished` mencakup operasi yang berhasil maupun gagal
. Dengan sendirinya, hal ini tidak dapat berfungsi sebagai penghitung keberhasilan.

## Hal yang telah Anda pelajari

Telemetri berguna jika mempertahankan batas permintaan, privasi, dan makna
hasil. [Sebelumnya: penerapan](../10-Deployment/README.md) |
[Berikutnya: praktik terbaik](../12-Best-Practices/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan layanan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Meskipun kami berupaya untuk mencapai akurasi, harap diketahui bahwa terjemahan otomatis mungkin mengandung kesalahan atau ketidakakuratan. Dokumen asli dalam bahasa aslinya harus dianggap sebagai sumber yang sah. Untuk informasi penting, disarankan menggunakan terjemahan profesional oleh manusia. Kami tidak bertanggung jawab atas kesalahpahaman atau penafsiran yang keliru yang timbul dari penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->